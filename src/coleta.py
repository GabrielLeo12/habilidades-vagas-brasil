"""
Etapa 1: coleta no Indeed Brasil, 10 áreas, 5 termos de busca por área.

    python -m src.coleta                      # todas as áreas
    python -m src.coleta --area "Marketing"   # só uma (útil para completar uma área)

Saída: data/raw/vagas_areas_AAAA-MM-DD.csv (uma linha por vaga encontrada em cada busca)
"""

import argparse
import time
from datetime import date
from pathlib import Path

import pandas as pd
from jobspy import scrape_jobs

from src import config

PASTA_RAW = Path("data/raw")


def coletar_termo(area: str, termo: str) -> pd.DataFrame:
    print(f"\n🔎 [{area}] '{termo}' ...")
    try:
        df = scrape_jobs(
            site_name=["indeed"],
            search_term=termo,
            location=config.LOCAL,
            country_indeed=config.COUNTRY_INDEED,
            results_wanted=config.VAGAS_POR_TERMO,
            hours_old=config.DIAS_ATRAS * 24,
            description_format="markdown",
            verbose=0,
        )
    except Exception as erro:
        print(f"   ⚠️  Erro: {erro}")
        return pd.DataFrame()
    df["area_busca"] = area
    df["termo_busca"] = termo
    df["data_coleta"] = date.today().isoformat()
    print(f"   ✅ {len(df)} vagas")
    return df


def coletar(areas: list[str] | None = None) -> Path | None:
    PASTA_RAW.mkdir(parents=True, exist_ok=True)
    areas = areas or config.AREAS
    buscas = [(a, t) for a in areas for t in config.TERMOS_POR_AREA[a]]
    print(f"Serão {len(buscas)} buscas em {len(areas)} área(s). Leva de 1 a 2 horas; pode deixar rodando.")

    sufixo = "" if areas == config.AREAS else "_" + "-".join(a.split()[0].lower() for a in areas)
    arquivo = PASTA_RAW / f"vagas_areas{sufixo}_{date.today().isoformat()}.csv"
    resultados = []
    for i, (area, termo) in enumerate(buscas):
        resultados.append(coletar_termo(area, termo))
        # salva a cada busca: se a coleta parar no meio, nada se perde
        parcial = pd.concat(resultados, ignore_index=True)
        if not parcial.empty:
            parcial.to_csv(arquivo, index=False, encoding="utf-8-sig")
        if i < len(buscas) - 1:
            time.sleep(config.PAUSA_ENTRE_BUSCAS)

    vagas = pd.concat(resultados, ignore_index=True)
    if vagas.empty:
        print("\n⚠️  Nenhuma vaga coletada.")
        return None
    print(f"\n📦 {len(vagas)} vagas brutas")
    print(vagas.groupby("area_busca").size().to_string())
    print(f"💾 Salvo em: {arquivo}")
    return arquivo


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--area", choices=config.AREAS, help="coleta só uma área")
    args = parser.parse_args()
    coletar([args.area] if args.area else None)
