"""
Quais habilidades as vagas pedem em 10 áreas? (Indeed Brasil)

    python main.py                         # coleta + tudo (1 a 2 horas na coleta)
    python main.py --pular-coleta          # refaz a análise com os CSVs que já estão em data/raw/
    python main.py --area "Marketing"      # coleta só uma área e refaz tudo
"""

import argparse

from src import config
from src.analise import analisar
from src.limpeza import limpar
from src.validacao import gerar as gerar_amostras

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Habilidades mais pedidas em 10 áreas")
    parser.add_argument("--pular-coleta", action="store_true")
    parser.add_argument("--area", choices=config.AREAS)
    args = parser.parse_args()

    if not args.pular_coleta:
        from src.coleta import coletar
        print("=== 1/4 COLETA ===")
        coletar([args.area] if args.area else None)
    print("\n=== 2/4 LIMPEZA, ÁREAS E HABILIDADES ===")
    limpar()
    print("\n=== 3/4 AMOSTRAS PARA VALIDAÇÃO ===")
    gerar_amostras()
    print("\n=== 4/4 ANÁLISE ===")
    analisar()
    print("\n🎉 Pronto! Veja outputs/")
