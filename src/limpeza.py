"""
Etapa 2: limpeza, classificação e marcação de habilidades.

1. Junta as coletas deste projeto (e, se existirem, as vagas brasileiras dos projetos 2 e 3)
2. Remove repetidas: mesmo link, ou mesmo título + empresa
3. Classifica a ÁREA pelo título (regras em config.REGRAS_AREA)
4. Exige descrição e mantém só vagas publicadas nos últimos DIAS_ATRAS dias da coleta
5. Senioridade e modelo de trabalho
6. Marca cada habilidade (config.SKILLS) e se a vaga pede conhecimento em IA (src/ia.py)

Rode sozinho com:  python -m src.limpeza
Saídas: data/processed/vagas_limpas.csv, outputs/tabelas/funil.csv
"""

import re
import unicodedata
from pathlib import Path

import pandas as pd

from src import config
from src.ia import detectar

PASTA_RAW = Path("data/raw")
EXTRAS = [  # outras coletas do Indeed Brasil (opcional): reforçam a área de Dados
    ("../ia-vagas-dados/data/raw", "vagas_ia_brasil_*.csv"),
    ("../skills-cargos-dados/data/raw", "*.csv"),
]
ARQUIVO_SAIDA = Path("data/processed/vagas_limpas.csv")
PASTA_TABELAS = Path("outputs/tabelas")


def normalizar(texto) -> str:
    if not isinstance(texto, str):
        return ""
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c)).lower()
    texto = re.sub(r"[*_#`>\[\]\\]", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


_REGRAS = [(area, re.compile(p)) for area, p in config.REGRAS_AREA]
_FORA = re.compile(config.TITULO_FORA)


def classificar_area(titulo: str) -> str:
    # tira o que está entre parênteses: no Indeed costuma ser a empresa ou a consultoria
    # ("Gerente de Produção (Navi RH)" não é vaga de RH)
    sem_parenteses = re.sub(r"\([^)]*\)", " ", titulo).strip()
    titulo = sem_parenteses or titulo
    if _FORA.search(titulo):
        return "Fora das 10 áreas"
    for area, rx in _REGRAS:
        if rx.search(titulo):
            return area
    return "Fora das 10 áreas"


def classificar_senioridade(t: str) -> str:
    for nivel, padrao in config.SENIORIDADE:
        if re.search(padrao, t):
            return nivel
    return config.SEM_SENIORIDADE


def classificar_modelo(titulo_norm: str, local) -> str:
    texto = f"{titulo_norm} {normalizar(local)}"
    for nome, padrao in config.MODELO_TRABALHO:
        if re.search(padrao, texto):
            return nome
    return "Não informado"


_SKILLS = {nome: re.compile(p) for nome, (_, p) in config.SKILLS.items()}


def marcar_skills(texto_norm: str) -> dict:
    return {f"sk_{nome}": bool(rx.search(texto_norm)) for nome, rx in _SKILLS.items()}


def carregar_brutos() -> pd.DataFrame:
    partes = []
    for arq in sorted(PASTA_RAW.glob("vagas_areas*.csv")):
        d = pd.read_csv(arq, encoding="utf-8-sig", low_memory=False)
        d["origem"] = "projeto5"
        partes.append(d)
    n5 = len(partes)
    for pasta, padrao in EXTRAS:
        for arq in sorted(Path(pasta).glob(padrao)) if Path(pasta).exists() else []:
            d = pd.read_csv(arq, encoding="utf-8-sig", low_memory=False)
            if "pais" in d:
                d = d[d["pais"] == "Brasil"]
            d["origem"] = "outros projetos"
            d["area_busca"] = "Dados"
            if "data_coleta" not in d:
                d["data_coleta"] = arq.stem.split("_")[-1]
            partes.append(d)
    if not n5:
        raise SystemExit("Nenhuma coleta deste projeto em data/raw/. Rode: python -m src.coleta")
    print(f"📂 {n5} coleta(s) deste projeto + {len(partes) - n5} de outros projetos")
    return pd.concat(partes, ignore_index=True)


def limpar() -> pd.DataFrame:
    PASTA_TABELAS.mkdir(parents=True, exist_ok=True)
    df = carregar_brutos()
    funil = [("Vagas coletadas (com repetidas)", len(df))]

    df = df.sort_values(["data_coleta", "origem"], ascending=[False, False])   # versão mais nova fica
    df["titulo_norm"] = df["title"].map(normalizar)
    df["empresa_norm"] = df["company"].map(normalizar)
    df = df.drop_duplicates(subset=["job_url"]).drop_duplicates(subset=["titulo_norm", "empresa_norm"])
    funil.append(("Sem repetidas", len(df)))

    df["area"] = df["titulo_norm"].map(classificar_area)
    # confere: de qual busca veio cada vaga x área que o título indica
    pd.crosstab(df["area_busca"], df["area"]).to_csv(PASTA_TABELAS / "area_busca_x_area_titulo.csv", encoding="utf-8-sig")
    df = df[df["area"].isin(config.AREAS)].copy()
    funil.append(("Das 10 áreas (pelo título)", len(df)))

    df["texto_norm"] = (df["title"].fillna("") + " " + df["description"].fillna("")).map(normalizar)
    df = df[df["description"].map(normalizar).str.len() >= 200]
    funil.append(("Com descrição", len(df)))

    publicada = pd.to_datetime(df["date_posted"], errors="coerce")
    coleta = pd.to_datetime(df["data_coleta"], errors="coerce")
    df = df[publicada.isna() | (publicada >= coleta - pd.Timedelta(days=config.DIAS_ATRAS))].copy()
    funil.append((f"Publicadas até {config.DIAS_ATRAS} dias antes da coleta", len(df)))

    df["senioridade"] = df["titulo_norm"].map(classificar_senioridade)
    df["modelo_trabalho"] = [classificar_modelo(t, l) for t, l in zip(df["titulo_norm"], df["location"])]

    print("🧩 Marcando habilidades...")
    sk = pd.DataFrame([marcar_skills(t) for t in df["texto_norm"]], index=df.index)
    print("🤖 Detectando pedidos de IA...")
    ia = pd.DataFrame([detectar(t, d) for t, d in zip(df["title"], df["description"])], index=df.index)
    df = pd.concat([df, sk, ia[["pede_ia", "nivel_ia", "tipos_ia", "trecho_ia", "menciona_ia"]]], axis=1)
    df["sk_IA"] = df["pede_ia"]

    ARQUIVO_SAIDA.parent.mkdir(parents=True, exist_ok=True)
    PASTA_TABELAS.mkdir(parents=True, exist_ok=True)
    base = ["area", "area_busca", "senioridade", "modelo_trabalho", "title", "company", "location", "date_posted",
            "data_coleta", "origem", "job_url", "pede_ia", "nivel_ia", "tipos_ia", "trecho_ia", "menciona_ia"]
    colunas = base + [c for c in df.columns if c.startswith("sk_")] + ["description"]
    df[colunas].to_csv(ARQUIVO_SAIDA, index=False, encoding="utf-8-sig")
    pd.DataFrame(funil, columns=["etapa", "vagas"]).to_csv(PASTA_TABELAS / "funil.csv", index=False, encoding="utf-8-sig")

    print("\n🧹 Funil:")
    for etapa, n in funil:
        print(f"   {etapa:<45} {n:>7,}".replace(",", "."))
    print("\n📊 Vagas por área:")
    print(df["area"].value_counts().reindex(config.AREAS).to_string())
    print(f"\n💾 {ARQUIVO_SAIDA}")
    return df


if __name__ == "__main__":
    limpar()
