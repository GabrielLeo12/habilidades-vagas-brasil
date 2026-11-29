"""Gráficos do projeto 5 (1080 × 1350 px), na identidade visual dos projetos anteriores."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap

from src import config

if any("Inter" in f.name for f in font_manager.fontManager.ttflist):
    plt.rcParams["font.family"] = "Inter"

PASTA = Path("outputs/graficos")
FUNDO, TINTA, TINTA_2, TINTA_FRACA, TRILHO = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#ecebe6"
AZUL = "#2a78d6"
RODAPE = f"Fonte: vagas públicas do Indeed Brasil · Análise: {config.AUTOR}"
AZUIS = LinearSegmentedColormap.from_list("azuis", ["#f4f7fb", "#cfe0f5", "#7fb0e8", "#2a78d6", "#123e7a"])


def _fig(titulo, subtitulo, w=10.8, h=13.5):
    fig = plt.figure(figsize=(w, h), dpi=100)
    fig.patch.set_facecolor(FUNDO)
    fig.text(0.06, 0.955, titulo, fontsize=26, fontweight="bold", color=TINTA, va="top")
    fig.text(0.06, 0.912, subtitulo, fontsize=13.5, color=TINTA_2, va="top")
    fig.text(0.06, 0.02, RODAPE, fontsize=10.5, color=TINTA_FRACA)
    return fig


def _salvar(fig, nome):
    PASTA.mkdir(parents=True, exist_ok=True)
    fig.savefig(PASTA / nome, facecolor=FUNDO)
    plt.close(fig)
    print(f"🖼️  {PASTA / nome}")


def mapa_transversal(mapa: pd.DataFrame, n_area: pd.Series):
    """Mapa de calor: habilidades transversais × áreas."""
    areas = [a for a in config.AREAS if a in mapa.columns]
    m = mapa[areas]
    fig = _fig("O que cada área pede", "% das vagas de cada área que citam a habilidade", w=13.5, h=10.8)
    ax = fig.add_axes([0.2, 0.1, 0.77, 0.7])
    ax.imshow(m.values, cmap=AZUIS, vmin=0, vmax=80, aspect="auto")
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = m.values[i, j]
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=11,
                    color="white" if v >= 45 else TINTA, fontweight="bold" if v >= 30 else "normal")
    ax.set_yticks(range(m.shape[0]), m.index, fontsize=12, color=TINTA)
    ax.set_xticks(range(len(areas)), [f"{a}\n({n_area.get(a, 0)})" for a in areas], fontsize=10, color=TINTA,
                  rotation=0)
    ax.xaxis.tick_top()
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    _salvar(fig, "mapa_transversal.png")


def top_areas(top: pd.DataFrame, n_area: pd.Series):
    """Top 10 por área, em dois painéis de 5 áreas."""
    areas = [a for a in config.AREAS if a in set(top["area"])]
    for parte, grupo in enumerate([areas[:5], areas[5:]], start=1):
        if not grupo:
            continue
        fig = _fig(f"Top 10 habilidades por área ({parte}/2)", "% das vagas da área que citam a habilidade")
        for k, area in enumerate(grupo):
            t = top[top["area"] == area].sort_values("posicao")
            ax = fig.add_axes([0.06 + (k % 2) * 0.47, 0.66 - (k // 2) * 0.29, 0.41, 0.22])
            ax.set_title(f"{area}  ·  {n_area.get(area, 0)} vagas", loc="left", fontsize=14, fontweight="bold",
                         color=TINTA)
            y = np.arange(len(t))[::-1]
            ax.barh(y, 100, color=TRILHO, height=0.7)
            ax.barh(y, t["pct"], color=AZUL, height=0.7)
            for yy, (s, v) in zip(y, zip(t["habilidade"], t["pct"])):
                ax.text(1, yy, s, va="center", fontsize=9.5, color=TINTA if v < 30 else "white", fontweight="bold")
                ax.text(v + 1, yy, f"{v:.0f}%", va="center", fontsize=9.5, color=TINTA)
            ax.set_xlim(0, 110)
            ax.axis("off")
        _salvar(fig, f"top10_areas_{parte}.png")


def ia_areas(ia: pd.DataFrame):
    t = ia[ia["area"] != "Todas"].sort_values("pct_pede_ia")
    tot = ia[ia["area"] == "Todas"].iloc[0]
    fig = _fig("Onde a IA já chegou", f"% das vagas que pedem conhecimento em IA · média geral: {tot['pct_pede_ia']:.0f}%")
    ax = fig.add_axes([0.3, 0.08, 0.62, 0.76])
    y = np.arange(len(t))
    ax.barh(y, 100, color=TRILHO, height=0.6)
    ax.barh(y, t["pct_pede_ia"], color=AZUL, height=0.6)
    for yy, (a, v, n) in zip(y, zip(t["area"], t["pct_pede_ia"], t["vagas"])):
        ax.text(v + 1, yy, f"{v:.0f}%", va="center", fontsize=15, fontweight="bold", color=TINTA)
        ax.text(-2, yy, f"{a}\n{n} vagas", ha="right", va="center", fontsize=12.5, color=TINTA)
    ax.set_xlim(0, max(60, t["pct_pede_ia"].max() + 10))
    ax.axis("off")
    _salvar(fig, "ia_por_area.png")
