"""
Etapa 3: amostras para conferir à mão.

outputs/validacao/
  amostras_areas.md   -> 15 títulos por área (a área está certa?) + 30 títulos que ficaram de fora
  amostras_skills.md  -> para as habilidades principais, 5 trechos que fizeram a vaga contar

Rode sozinho com:  python -m src.validacao
"""

import re
from pathlib import Path

import pandas as pd

from src import config

ARQUIVO = Path("data/processed/vagas_limpas.csv")
PASTA = Path("outputs/validacao")
SKILLS_CONFERIR = ["Excel", "Pacote Office", "Inglês", "Power BI", "SQL", "Python", "CNH", "SAP", "Totvs / Protheus",
                   "Salesforce", "HubSpot", "RD Station", "Gupy", "Cursor / Copilot", "Go", "Automação (n8n, Zapier, Make, Power Automate)"]


def gerar(semente: int = 42) -> None:
    from src.limpeza import normalizar
    df = pd.read_csv(ARQUIVO, encoding="utf-8-sig", low_memory=False)
    PASTA.mkdir(parents=True, exist_ok=True)

    partes = ["# Amostras de títulos por área\n"]
    for area in config.AREAS:
        d = df[df["area"] == area]
        partes.append(f"\n## {area} ({len(d)} vagas)\n")
        partes += [f"- {t}" for t in d["title"].sample(min(15, len(d)), random_state=semente)]
    (PASTA / "amostras_areas.md").write_text("\n".join(partes), encoding="utf-8")

    partes = ["# Amostras de trechos por habilidade\n"]
    for s in SKILLS_CONFERIR:
        col = f"sk_{s}"
        if col not in df:
            continue
        rx = re.compile(config.SKILLS[s][1])
        d = df[df[col]].sample(min(5, int(df[col].sum())), random_state=semente)
        partes.append(f"\n## {s} ({int(df[col].sum())} vagas)\n")
        for _, r in d.iterrows():
            texto = normalizar(f"{r['title']} {r['description']}")
            m = rx.search(texto)
            trecho = texto[max(0, m.start() - 70): m.end() + 70] if m else ""
            partes.append(f"- **{r['area']}** — {r['title']}\n  > …{trecho}…")
    (PASTA / "amostras_skills.md").write_text("\n".join(partes), encoding="utf-8")
    print(f"📝 {PASTA}/amostras_areas.md e amostras_skills.md")


if __name__ == "__main__":
    gerar()
