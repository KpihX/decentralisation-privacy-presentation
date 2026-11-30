"""Shared visual identity for Muffliato — 3B1B / Culling-Presentation standard.
Palette:
  BLUE #0055B8 (Primary Signal), TEAL #0E9384 (Privacy / Safety), CORAL #D64550 (Leak / Attack)
  AMBER #E8A33D (Noise / Warning), VIOLET #7A5EA8 (Spectral / Topology)
  PAPER #FFFFFF (Clean ground), INK #1B1F24 (Crisp contrast), GREY #58595B
"""
from __future__ import annotations
import glob
import sys
from pathlib import Path
import matplotlib as mpl
import numpy as np
from matplotlib import font_manager as fm

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / "build"
FIGS = BUILD / "figs"
ANIM = BUILD / "anim"
for _d in (FIGS, ANIM):
    _d.mkdir(parents=True, exist_ok=True)

if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from slides import heads as _slide_heads

for _f in sorted(glob.glob(str(ROOT / "fonts" / "*-*.ttf"))):
    fm.fontManager.addfont(_f)

BLUE = "#0055B8"
BLUE_D = "#00397D"
BLUE_L = "#5B9BD9"
BLUE_P = "#D6E4F5"
INK = "#1B1F24"
GREY = "#58595B"
GREY_L = "#9AA0A6"
GREY_P = "#E8EBEE"
PAPER = "#FFFFFF"
WASH = "#F4F7FA"
CORAL = "#D64550"
AMBER = "#E8A33D"
TEAL = "#0E9384"
VIOLET = "#7A5EA8"

HEAD = "Maven Pro"
BODY = "Roboto"
FALLBACK = "DejaVu Sans"
MEDIUM = ["Roboto Medium", FALLBACK]
HEAD_MEDIUM = ["Maven Pro Medium", FALLBACK]
REGULAR = [BODY, FALLBACK]

mpl.rcParams.update({
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
    "savefig.facecolor": PAPER,
    "savefig.dpi": 200,
    "savefig.bbox": "standard",
    "savefig.pad_inches": 0.06,
    "font.family": REGULAR,
    "font.size": 11,
    "axes.edgecolor": GREY_L,
    "axes.linewidth": 0.8,
    "mathtext.fontset": "cm",
})

def slide_canvas(figsize=(9.16, 4.55)):
    fig = mpl.pyplot.figure(figsize=figsize, facecolor=PAPER, dpi=200)
    return fig
