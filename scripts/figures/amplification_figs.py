"""Click-by-click layers for Act II (Privacy Amplification by Decentralization,
Cyffers & Bellet, AISTATS 2022).

Every slide is a ``kind: build`` slide: layer k is a full opaque redraw that
contains layers 1..k, so stacking them in PowerPoint reveals one step per click.

    s02c2_*  token model            (slides/02c2_amp_02_token_model.md)
    s02c4_*  ring                   (slides/02c4_amp_04_ring.md)
    s02c5_*  collusion on the ring  (slides/02c5_amp_05_collusion.md)
    s02c6_*  complete graph         (slides/02c6_amp_06_complete_graph.md)
    s02c8_*  paper Figure 1         (slides/02c8_amp_08_fig1_summation.md)
    s02c9_*  paper Figure 2         (slides/02c9_amp_09_fig2_sgd.md)

The two paper figures are crops of the published PDF kept in
``assets/amplification/``.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import *  # noqa: E402, F403

ASSETS = ROOT / "assets" / "amplification"
FIG_W, FIG_H = 9.16, 4.02
PANEL = "#F2F6FB"
NODE_R = 0.19
HEADF = [HEAD, FALLBACK]  # Maven Pro has no Greek letters


# -------------------------------------------------------------------------
# Drawing primitives (inch coordinates, origin bottom-left)
# -------------------------------------------------------------------------
def canvas():
    fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=200, facecolor=PAPER)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0], facecolor=PAPER)
    ax.set_xlim(0.0, FIG_W)
    ax.set_ylim(0.0, FIG_H)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def save(fig, name: str) -> None:
    target = FIGS / f"{name}.png"
    fig.savefig(target, dpi=200, facecolor=PAPER)
    plt.close(fig)
    print(f"  [PNG] {target.name}")


def card(ax, x, y, w, h, title, body="", colour=BLUE, eq=None, eq_size=13,
         title_size=11.5, body_size=9.6, fill=PANEL):
    """A panel in the deck's intro style: pale fill, coloured left rule."""
    ax.add_patch(mpatches.Rectangle((x, y), w, h, fc=fill, ec="none", zorder=1))
    ax.add_patch(mpatches.Rectangle((x, y), 0.045, h, fc=colour, ec="none", zorder=2))
    ax.text(x + 0.16, y + h - 0.13, title, ha="left", va="top", fontsize=title_size,
            fontfamily=HEADF, fontweight="bold", color=colour, zorder=3)
    if body:
        ax.text(x + 0.16, y + h - 0.42, body, ha="left", va="top", fontsize=body_size,
                color=INK, linespacing=1.32, zorder=3)
    if eq:
        ax.text(x + w / 2 + 0.02, y + 0.10, eq, ha="center", va="bottom",
                fontsize=eq_size, color=INK, zorder=3)


def node(ax, x, y, label, edge=BLUE, face=PAPER, text=INK, r=NODE_R, lw=1.8, size=9.5):
    ax.add_patch(mpatches.Circle((x, y), r, fc=face, ec=edge, lw=lw, zorder=5))
    ax.text(x, y, label, ha="center", va="center", fontsize=size, color=text,
            fontfamily=HEADF, fontweight="bold", zorder=6)


def halo(ax, x, y, colour=AMBER, r=0.33):
    ax.add_patch(mpatches.Circle((x, y), r, fc=colour, ec="none", alpha=0.25, zorder=4))


def token(ax, x, y, r=0.14):
    ax.add_patch(mpatches.Circle((x, y), r, fc=BLUE_D, ec=PAPER, lw=1.2, zorder=8))
    ax.text(x, y - 0.005, r"$\tau$", ha="center", va="center", fontsize=10.5,
            color=PAPER, zorder=9)


def arrow(ax, p, q, colour=GREY_L, lw=1.5, rad=0.0, ls="-", shrink=15, alpha=1.0, z=3):
    ax.annotate("", xy=q, xytext=p, zorder=z,
                arrowprops=dict(arrowstyle="-|>", color=colour, lw=lw, ls=ls, alpha=alpha,
                                shrinkA=shrink, shrinkB=shrink, mutation_scale=11,
                                connectionstyle=f"arc3,rad={rad}"))


def circle_layout(n, cx, cy, radius, start=90.0):
    return [(cx + radius * math.cos(math.radians(start - 360.0 * k / n)),
             cy + radius * math.sin(math.radians(start - 360.0 * k / n))) for k in range(n)]


def label(ax, x, y, s, colour=INK, size=9.5, ha="center", bold=False, **kw):
    ax.text(x, y, s, ha=ha, va="center", fontsize=size, color=colour,
            fontweight="bold" if bold else "normal", zorder=7, **kw)


# -------------------------------------------------------------------------
# 02c2 · Token model
# -------------------------------------------------------------------------
TOKEN_POS = {1: (0.75, 2.95), 2: (1.85, 3.35), 3: (2.95, 2.75), 4: (3.75, 1.75),
             5: (2.25, 1.35), 6: (0.95, 1.30)}
TOKEN_EDGES = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (2, 5), (3, 5), (1, 5)]


def token_model(stage: int):
    fig, ax = canvas()
    for a, b in TOKEN_EDGES:
        (x1, y1), (x2, y2) = TOKEN_POS[a], TOKEN_POS[b]
        ax.plot([x1, x2], [y1, y2], color="#C9D1D9", lw=1.6, zorder=2, solid_capstyle="round")
    for k, (x, y) in TOKEN_POS.items():
        node(ax, x, y, str(k))
        ax.add_patch(mpatches.FancyBboxPatch((x + 0.17, y - 0.42), 0.40, 0.22,
                     boxstyle="round,pad=0.02,rounding_size=0.05", fc="#E3F4F1", ec=TEAL,
                     lw=0.9, zorder=4))
        ax.text(x + 0.37, y - 0.31, rf"$D_{k}$", ha="center", va="center", fontsize=9.5,
                color=TEAL, zorder=6)

    if stage >= 2:
        for a, b in [(1, 2), (2, 3)]:
            arrow(ax, TOKEN_POS[a], TOKEN_POS[b], colour=BLUE, lw=2.2)
        x, y = TOKEN_POS[3]
        token(ax, x + 0.10, y + 0.33)
        label(ax, 1.30, 3.72, "token path", colour=BLUE, size=9, style="italic")
    if stage >= 3:
        x, y = TOKEN_POS[3]
        halo(ax, x, y, AMBER, 0.31)
        ax.add_patch(mpatches.FancyBboxPatch((x + 0.36, y + 0.20), 0.92, 0.36,
                     boxstyle="round,pad=0.02,rounding_size=0.08", fc="#FDF1DE", ec=AMBER,
                     lw=1.0, zorder=7))
        ax.text(x + 0.82, y + 0.38, r"$+\,x_3^{k}$", ha="center", va="center",
                fontsize=12, color=INK, zorder=8)
        arrow(ax, TOKEN_POS[3], TOKEN_POS[4], colour=GREY_L, lw=1.6, ls="--")
        label(ax, 3.95, 2.40, "next", colour=GREY, size=8.5, style="italic")

    x0, w = 4.75, 4.33
    if stage >= 1:
        card(ax, x0, 2.92, w, 1.02, "1 · Every user holds private data",
             r"User $u$ keeps its dataset $D_u$. Raw data" "\n"
             "never leaves the user.", colour=TEAL)
    if stage >= 2:
        card(ax, x0, 1.82, w, 1.02, "2 · A token walks along the edges",
             r"A single message $\tau$ is passed from user to user." "\n"
             "Only the current holder sees its value.", colour=BLUE)
    if stage >= 3:
        card(ax, x0, 0.08, w, 1.66, "3 · The holder adds a random contribution",
             r"$x_u^k$ depends on $D_u$, on the current $\tau$ and on the" "\n"
             r"visit count $k$. It is randomized on purpose.",
             colour=AMBER, eq=r"$\tau \;\leftarrow\; \tau + x_u^k,\qquad x_u^k = g^k(\tau;\,D_u)$",
             eq_size=14)
    return fig


# -------------------------------------------------------------------------
# 02c4 · Ring
# -------------------------------------------------------------------------
RING_N = 8
RING = circle_layout(RING_N, 2.15, 1.92, 1.45)
RING_LABELS = ["1", "2", "3", "4", "5", "6", "7", "n"]


def ring_base(ax, colours=None):
    colours = colours or {}
    for k in range(RING_N):
        arrow(ax, RING[k], RING[(k + 1) % RING_N], colour=colours.get(k, "#B8C2CC"),
              lw=2.4 if k in colours else 1.6, rad=-0.18, shrink=14)
    for k, (x, y) in enumerate(RING):
        node(ax, x, y, RING_LABELS[k])


def ring(stage: int):
    fig, ax = canvas()
    leak = CORAL if stage == 1 else TEAL
    ring_base(ax, {0: leak})
    x1, y1 = RING[0]
    token(ax, x1 - 0.62, y1 + 0.02)
    label(ax, x1 - 1.12, y1 + 0.02, r"$\tau=0$", colour=BLUE_D, size=11)
    x2, y2 = RING[1]
    if stage == 1:
        label(ax, x2 + 0.18, y2 + 0.50, r"user 2 reads $x_1$", colour=CORAL, size=10, bold=True)
    else:
        label(ax, x2 + 0.28, y2 + 0.50, r"user 2 sees $x_1+$ noise", colour=TEAL, size=10, bold=True)
    if stage >= 2:
        halo(ax, x1, y1)
        label(ax, x1, y1 - 0.52, r"$+\,\mathcal{N}(0,\sigma^2)$", colour=AMBER, size=11.5)
    if stage >= 3:
        xn, yn = RING[-1]
        halo(ax, xn, yn)
        label(ax, xn + 0.15, yn - 0.52, r"$+\,\mathcal{N}(0,\sigma^2)$", colour=AMBER, size=11.5)
        label(ax, 2.15, 1.80, "noise every\n" r"$n-1$ hops", colour=AMBER, size=10, bold=True)

    x0, w = 4.75, 4.33
    card(ax, x0, 3.08, w, 0.86, "Problem · the token starts at 0",
         "Without noise, user 2 reads the first contribution.", colour=CORAL)
    if stage >= 2:
        card(ax, x0, 2.14, w, 0.86, "Fix · add noise of std σ at the start",
             "The first contribution is hidden from everyone.", colour=AMBER)
    if stage >= 3:
        card(ax, x0, 1.20, w, 0.86, "Repeat · before user 1 gets the token back",
             "Every user sees at least one fresh noise between\ntwo of its visits.",
             colour=AMBER)
    if stage >= 4:
        ax.add_patch(mpatches.Rectangle((x0, 0.06), w, 1.06, fc=BLUE_P, ec="none", zorder=1))
        ax.text(x0 + 0.16, 0.93, "Total noise after K turns", ha="left", va="top",
                fontsize=11, fontfamily=HEADF, fontweight="bold", color=BLUE_D, zorder=3)
        ax.text(x0 + 0.16, 0.50, r"Ring: $\sqrt{\lfloor Kn/(n-1)\rfloor}\,\sigma\approx\sqrt{K}\,\sigma$",
                ha="left", va="center", fontsize=12, color=TEAL, zorder=3)
        ax.text(x0 + 0.16, 0.20, r"Local DP: $\sqrt{Kn}\,\sigma$", ha="left", va="center",
                fontsize=12, color=CORAL, zorder=3)
        ax.text(x0 + w - 0.12, 0.35, "√n less noise\n= Central DP", ha="right", va="center",
                fontsize=11, fontfamily=HEADF, fontweight="bold", color=BLUE_D, zorder=3,
                linespacing=1.2)
    return fig


# -------------------------------------------------------------------------
# 02c5 · Collusion on the ring
# -------------------------------------------------------------------------
COL_X = [0.45, 1.40, 2.35, 3.30, 4.25]
COL_Y = [2.30, 2.62, 2.74, 2.62, 2.30]
COL_LAB = ["", r"$u{-}1$", r"$u$", r"$u{+}1$", ""]


def collusion(stage: int):
    fig, ax = canvas()
    pts = list(zip(COL_X, COL_Y))
    for k in range(4):
        arrow(ax, pts[k], pts[k + 1], colour="#B8C2CC", lw=1.8, rad=-0.08)
    label(ax, 0.20, 2.10, "…", colour=GREY_L, size=14)
    label(ax, 4.50, 2.10, "…", colour=GREY_L, size=14)
    for k, (x, y) in enumerate(pts):
        if k in (1, 3):
            node(ax, x, y, "", edge=CORAL, face="#FBE3E5", r=0.24)
            label(ax, x, y, COL_LAB[k], colour=CORAL, size=11)
        elif k == 2:
            node(ax, x, y, "", edge=BLUE, r=0.24)
            label(ax, x, y, COL_LAB[k], colour=BLUE_D, size=12)
        else:
            node(ax, x, y, "", edge=GREY_L)
    # coalition link
    ax.annotate("", xy=(3.30, 2.95), xytext=(1.40, 2.95),
                arrowprops=dict(arrowstyle="<|-|>", color=CORAL, lw=1.4, ls="--",
                                mutation_scale=10, connectionstyle="arc3,rad=-0.45"))
    label(ax, 2.35, 3.72, "colluders share their views", colour=CORAL, size=9.5, bold=True)
    label(ax, 1.40, 2.15, r"sees $\tau_{\rm in}$", colour=CORAL, size=9.5)
    label(ax, 3.30, 2.15, r"sees $\tau_{\rm out}$", colour=CORAL, size=9.5)

    if stage == 1:
        label(ax, 2.35, 1.30, r"$\tau_{\rm out}-\tau_{\rm in}=x_u$", colour=CORAL, size=17)
        label(ax, 2.35, 0.80, "exact leak", colour=CORAL, size=10, bold=True)
    if stage >= 2:
        halo(ax, 2.35, 2.74, AMBER, 0.38)
        label(ax, 2.35, 2.20, r"$+\,\mathcal{N}(0,\sigma^2/n)$", colour=AMBER, size=11)
        label(ax, 2.35, 1.30, r"$\tau_{\rm out}-\tau_{\rm in}=x_u+\mathcal{N}(0,\sigma^2/n)$",
              colour=INK, size=14)
        label(ax, 2.35, 0.80, r"$u$ is hidden by std $\sigma/\sqrt{n}$ only", colour=CORAL,
              size=10.5, bold=True)
    if stage >= 3:
        label(ax, 2.35, 0.38, r"safe only with $\sigma$ at every user $=$ Local DP",
              colour=GREY, size=10, style="italic")

    x0, w = 4.85, 4.23
    card(ax, x0, 3.02, w, 0.92, "Collusion · neighbours team up",
         "The users around u see the token just before\nand just after it.", colour=CORAL)
    if stage >= 2:
        card(ax, x0, 1.96, w, 0.98, "Spread the noise? Not enough",
             r"$n$ shares of std $\sigma/\sqrt{n}$ sum to $\sigma$, but $u$ only" "\n"
             "keeps its own share.", colour=AMBER)
    if stage >= 3:
        card(ax, x0, 0.08, w, 1.80, "Goal · (c, ε, δ)-network DP",
             r"Protect $u$ against any coalition $V'$ of at most $c$" "\n"
             r"users, with the joint view $O_{V'}=\cup_{v\in V'}\,O_v$.",
             colour=TEAL,
             eq=r"$P\left(O_{V'}(\mathcal{A}(D))\right)\leq e^{\varepsilon}\,P\left(O_{V'}(\mathcal{A}(D'))\right)+\delta$",
             eq_size=12.5)
    return fig


# -------------------------------------------------------------------------
# 02c6 · Complete graph
# -------------------------------------------------------------------------
K_N = 8
KPOS = circle_layout(K_N, 2.15, 2.02, 1.52, start=112.5)
V_IDX, U_IDX = 0, 3
CYCLE = [0, 2, 3, 6, 5, 0]
COLLUDERS = [1, 7]


def complete(stage: int):
    fig, ax = canvas()
    for i in range(K_N):
        for j in range(i + 1, K_N):
            (x1, y1), (x2, y2) = KPOS[i], KPOS[j]
            ax.plot([x1, x2], [y1, y2], color="#DDE3E9", lw=0.9, zorder=1)

    if stage == 1:
        holder = 4
        for j in range(K_N):
            if j != holder:
                arrow(ax, KPOS[holder], KPOS[j], colour=AMBER, lw=1.1, ls="--", alpha=0.85,
                      shrink=13)
        xh, yh = KPOS[holder]
        token(ax, xh + 0.30, yh - 0.22)
        label(ax, 2.15, 0.22, "next holder drawn uniformly · probability 1/n each",
              colour=AMBER, size=9.5, bold=True)
    if stage >= 2:
        for a, b in zip(CYCLE[:-1], CYCLE[1:]):
            arrow(ax, KPOS[a], KPOS[b], colour=BLUE_L, lw=2.0, rad=0.12, shrink=13)
        label(ax, 2.15, 0.22, "v only sees τ when it comes back", colour=BLUE, size=9.5,
              bold=True)

    for k, (x, y) in enumerate(KPOS):
        if k == V_IDX:
            node(ax, x, y, "v", edge=BLUE, face=BLUE_P, text=BLUE_D)
        elif k == U_IDX:
            node(ax, x, y, "u", edge=TEAL, text=TEAL)
        elif stage >= 3 and k in COLLUDERS:
            node(ax, x, y, "", edge=CORAL, face="#FBE3E5")
        elif stage >= 2 and k in CYCLE:
            node(ax, x, y, "?", edge=GREY_L, text=GREY_L)
        else:
            node(ax, x, y, "", edge=GREY_L)
    if stage >= 3:
        xs = [KPOS[k][0] for k in COLLUDERS + [V_IDX]]
        ys = [KPOS[k][1] for k in COLLUDERS + [V_IDX]]
        ax.add_patch(mpatches.FancyBboxPatch((min(xs) - 0.32, min(ys) - 0.30),
                     max(xs) - min(xs) + 0.64, max(ys) - min(ys) + 0.62,
                     boxstyle="round,pad=0.02,rounding_size=0.25", fc="none", ec=CORAL,
                     lw=1.4, ls=(0, (4, 3)), zorder=4))
        label(ax, 2.15, 3.95, r"$c$ colluders act as one node: visited w.p. $c/n$",
              colour=CORAL, size=9.5, bold=True)

    x0, w = 4.75, 4.33
    card(ax, x0, 3.05, w, 0.89, "Random walk · hidden path",
         "Each holder adds Local DP noise, then sends τ to a\n"
         "uniformly random user. Nobody knows who came before.",
         colour=AMBER, body_size=9.2)
    if stage >= 2:
        card(ax, x0, 2.10, w, 0.89, "What v sees · one value per visit",
             "Between two visits, about n noisy contributions are\n"
             "mixed, and v cannot tell whether u took part.", colour=BLUE, body_size=9.2)
    if stage >= 3:
        card(ax, x0, 1.15, w, 0.89, "Collusions · built-in robustness",
             r"Same guarantee as with $n/c$ honest users," "\n"
             "even if colluders bias their choice of the next user.",
             colour=CORAL, body_size=9.2)
    if stage >= 4:
        ax.add_patch(mpatches.Rectangle((x0, 0.06), w, 1.02, fc=BLUE_P, ec="none", zorder=1))
        ax.text(x0 + 0.16, 0.92, "Theorem 3 · real summation", ha="left", va="top",
                fontsize=11, fontfamily=HEADF, fontweight="bold", color=BLUE_D, zorder=3)
        ax.text(x0 + 0.16, 0.48,
                r"$\varepsilon'=O\!\left(\sqrt{N_v\ln(1/\delta')}\;\varepsilon/\sqrt{n}\right)$",
                ha="left", va="center", fontsize=12.5, color=TEAL, zorder=3)
        ax.text(x0 + 0.16, 0.18, r"Local DP: $O\!\left(\sqrt{N_v\ln(1/\delta')}\;\varepsilon\right)$",
                ha="left", va="center", fontsize=10.5, color=CORAL, zorder=3)
        ax.text(x0 + w - 0.12, 0.33, "same noise,\nε ÷ √n", ha="right", va="center",
                fontsize=11, fontfamily=HEADF, fontweight="bold", color=BLUE_D, zorder=3,
                linespacing=1.2)
    return fig


# -------------------------------------------------------------------------
# 02c8 / 02c9 · Paper figures with annotations
# -------------------------------------------------------------------------
def paste(ax, path: Path, x, y, h):
    img = Image.open(path)
    w = h * img.width / img.height
    ax.imshow(img, extent=(x, x + w, y, y + h), zorder=2, interpolation="lanczos")
    return w


def fig1(stage: int):
    fig, ax = canvas()
    w = paste(ax, ASSETS / "paper_fig1.png", 0.02, 0.18, 3.70)
    label(ax, 0.02 + w / 2, 0.06, "Cyffers & Bellet 2022, Figure 1 · real summation, T = 100n",
          colour=GREY_L, size=8)
    x0 = 0.02 + w + 0.15
    cw = FIG_W - x0 - 0.06
    card(ax, x0, 2.95, cw, 0.99, "Privacy loss of one user vs n",
         "Green: Network DP. Blue: Local DP.\nSame local noise ε₀ in both. Lower is better.",
         colour=BLUE, body_size=9.2)
    if stage >= 2:
        card(ax, x0, 1.70, cw, 1.17, "(a) Our bound",
             "Network DP wins as soon as n ≥ 20,\n"
             "and the gap keeps growing with n.\n"
             "Dashed: a tighter count of visits would help.",
             colour=TEAL, body_size=9.2)
    if stage >= 3:
        card(ax, x0, 0.08, cw, 1.54, "(b) Measured on real walks",
             "Loss computed on sampled walks:\n"
             "far below the bound. At n = 400,\n"
             "about 60× smaller than Local DP\n"
             "(ε₀ = 0.1).",
             colour=AMBER, body_size=9.2)
    return fig


def fig2(stage: int):
    fig, ax = canvas()
    paste(ax, ASSETS / "paper_fig2.png", 0.05, 1.44, 2.38)
    label(ax, 2.30, 3.92, "ε = 10  (weak privacy)", colour=GREY, size=9.5, bold=True)
    label(ax, 6.85, 3.92, "ε = 1  (strong privacy)", colour=GREY, size=9.5, bold=True)
    ax.plot([4.58, 4.58], [1.55, 3.90], color=GREY_P, lw=1.2, zorder=3)
    cw = 2.94
    card(ax, 0.05, 0.06, cw, 1.30, "Setup · logistic regression",
         "UCI Housing, n = 2000 users,\n8 points each, T = 20 000 steps,\nδ = 10⁻⁶. Red: trusted curator.",
         colour=GREY, body_size=9.0)
    if stage >= 2:
        card(ax, 0.05 + cw + 0.06, 0.06, cw, 1.30, "Network ≈ Centralized",
             "Green stays close to red for both ε.\n"
             "At ε = 1, Local DP-SGD (blue)\n"
             "diverges: accuracy stuck near 0.5.",
             colour=TEAL, body_size=9.0)
    if stage >= 3:
        card(ax, 0.05 + 2 * (cw + 0.06), 0.06, cw, 1.30, "Why SGD is a separate case",
             "τ is the model, so each step depends\n"
             "on τ: no longer a sum. Proof uses\n"
             r"amplification by iteration: $O(\ln n/\sqrt{n})$.",
             colour=VIOLET, body_size=9.0)
    return fig


BUILDS = {
    "s02c2": (token_model, 3),
    "s02c4": (ring, 4),
    "s02c5": (collusion, 3),
    "s02c6": (complete, 4),
    "s02c8": (fig1, 3),
    "s02c9": (fig2, 3),
}


def main() -> None:
    print("Rendering Act II (amplification) layers...")
    for prefix, (draw, steps) in BUILDS.items():
        for stage in range(1, steps + 1):
            save(draw(stage), f"{prefix}_{stage}")


if __name__ == "__main__":
    main()
