"""
Etapa 4: análise. Quais habilidades as vagas pedem em cada área?

1. Top 10 habilidades por área
2. O que todas as áreas pedem: Excel, Pacote Office, inglês, IA, SQL, Power BI, CNH... (mapa de calor)
3. Onde a IA já chegou: % de vagas que pedem conhecimento em IA, por área
4. Sistemas do Brasil: SAP × Totvs; Salesforce × HubSpot × RD Station
5. Surpresas: habilidades que aparecem muito fora da área "de origem"

Rode sozinho com:  python -m src.analise
"""

import math
from pathlib import Path

import pandas as pd

from src import config, graficos

ARQUIVO = Path("data/processed/vagas_limpas.csv")
PASTA = Path("outputs/tabelas")


def wilson(k: int, n: int) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    z, p = 1.96, k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return round(100 * (c - m), 1), round(100 * (c + m), 1)


def perfil(df: pd.DataFrame) -> pd.DataFrame:
    """% das vagas de cada área que citam cada habilidade (linhas = habilidades)."""
    cols = [c for c in df.columns if c.startswith("sk_")]
    t = df.groupby("area")[cols].mean().mul(100).round(1).T
    t.index = [c[3:] for c in t.index]
    t = t[[a for a in config.AREAS if a in t.columns]]
    t["Todas"] = df[cols].mean().mul(100).round(1).values
    grupos = {**{k: g for k, (g, _) in config.SKILLS.items()}, "IA": "Transversal"}
    t.insert(0, "grupo", [grupos.get(s, "") for s in t.index])
    return t


def top_por_area(p: pd.DataFrame) -> pd.DataFrame:
    ignorar = {"Comunicação", "Excel avançado"}  # comportamental (regex frouxa) ou duplicado do Excel
    linhas = []
    for area in config.AREAS:
        if area not in p:
            continue
        top = p.loc[~p.index.isin(ignorar), area].sort_values(ascending=False).head(config.TOP_POR_AREA)
        linhas += [{"area": area, "posicao": i + 1, "habilidade": s, "pct": v} for i, (s, v) in enumerate(top.items())]
    return pd.DataFrame(linhas)


def ia_por_area(df: pd.DataFrame) -> pd.DataFrame:
    linhas = []
    for area, g in list(df.groupby("area")) + [("Todas", df)]:
        k, n = int(g["pede_ia"].sum()), len(g)
        lo, hi = wilson(k, n)
        linhas.append({"area": area, "vagas": n, "pct_pede_ia": round(100 * k / n, 1), "ic95_min": lo, "ic95_max": hi,
                       "pct_obrigatorio": round(100 * g["nivel_ia"].isin(["Requisito", "Tarefa"]).mean(), 1)})
    return pd.DataFrame(linhas).sort_values("pct_pede_ia", ascending=False)


def surpresas(p: pd.DataFrame) -> pd.DataFrame:
    """Habilidade 'de uma área' muito citada em outra (ex.: Salesforce fora de Vendas)."""
    casa = {"Dados": "Dados", "Tecnologia": "Tecnologia", "Marketing": "Marketing", "RH": "RH", "Finanças": "Finanças",
            "Operações": "Operações e logística", "Produto": "Produto e design", "CRM": "Vendas", "ERP": "Finanças"}
    linhas = []
    for s, row in p.iterrows():
        area_casa = casa.get(row["grupo"])
        if not area_casa:
            continue
        for area in config.AREAS:
            if area in p and area != area_casa and row[area] >= 10:
                linhas.append({"habilidade": s, "area_de_origem": area_casa, "area": area, "pct": row[area],
                               "pct_na_origem": row.get(area_casa)})
    return pd.DataFrame(linhas).sort_values("pct", ascending=False)


def analisar() -> None:
    df = pd.read_csv(ARQUIVO, encoding="utf-8-sig", low_memory=False)
    PASTA.mkdir(parents=True, exist_ok=True)
    n_area = df["area"].value_counts().reindex(config.AREAS).fillna(0).astype(int)
    p = perfil(df)
    top = top_por_area(p)
    ia = ia_por_area(df)
    sur = surpresas(p)
    mapa = p.loc[[s for s in config.TRANSVERSAIS_MAPA if s in p.index], config.AREAS + ["Todas"]]

    for nome, t, idx in [("vagas_por_area", n_area.rename("vagas"), True), ("perfil_areas", p, True),
                         ("top10_por_area", top, False), ("ia_por_area", ia, False),
                         ("transversais", mapa, True), ("surpresas", sur, False)]:
        t.to_csv(PASTA / f"{nome}.csv", index=idx, encoding="utf-8-sig")

    datas = pd.to_datetime(df["date_posted"], errors="coerce")
    resumo = [
        "# Resumo — habilidades mais pedidas em 10 áreas (Indeed Brasil)\n",
        f"Vagas analisadas: {len(df):,}. Publicadas entre {datas.min():%d/%m/%Y} e {datas.max():%d/%m/%Y}.\n".replace(",", "."),
        "## Vagas por área\n", n_area.to_frame("vagas").to_markdown(),
        "\n\n## O que todas as áreas pedem (% das vagas)\n", mapa.to_markdown(),
        "\n\n## Top 10 por área\n", top.pivot(index="posicao", columns="area", values="habilidade").to_markdown(),
        "\n\n## IA por área\n", ia.to_markdown(index=False),
        "\n\n## Surpresas (habilidade fora da área de origem, 10%+)\n", sur.head(25).to_markdown(index=False),
    ]
    (PASTA / "resumo.md").write_text("\n".join(resumo), encoding="utf-8")

    graficos.mapa_transversal(mapa, n_area)
    graficos.top_areas(top, n_area)
    graficos.ia_areas(ia)

    print("\n📊 Vagas por área:\n" + n_area.to_string())
    print("\n🧩 O que todas as áreas pedem (%):\n" + mapa.to_string())
    print("\n🤖 IA por área:\n" + ia[["area", "vagas", "pct_pede_ia"]].to_string(index=False))
    print(f"\n💾 Tabelas em {PASTA}/  |  gráficos em outputs/graficos/")


if __name__ == "__main__":
    analisar()
