"""Visual layers & animations for Act I (decAttack): Slides 5, 7, and 9
(plus entrypoint invoking Slides 6, 8, 10, 11, 12 builders).
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import *  # noqa: E402, F403
from decattack_graph import (  # noqa: E402
    ATTACKERS,
    EDGES,
    FAR_NODE,
    LAYOUT_REL,
    N_NODES,
)

FIG_W, FIG_H = 9.16, 4.02
OX, OY = 0.28, 1.48
POS = {k: (x + OX, y + OY) for k, (x, y) in LAYOUT_REL.items()}
NODE_R = 0.205


def _new_canvas(dpi: int = 200, transparent: bool = False):
    fc = "none" if transparent else PAPER
    fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=dpi, facecolor=fc)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0], facecolor=fc)
    ax.set_xlim(0.0, FIG_W)
    ax.set_ylim(0.0, FIG_H)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def _save_gif(frames_rgb: list[np.ndarray], target: Path, *, fps: int, loop: int | None) -> None:
    pil_frames = [
        Image.fromarray(f).quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
        for f in frames_rgb
    ]
    kw = dict(
        save_all=True,
        append_images=pil_frames[1:],
        duration=int(round(1000.0 / fps)),
        optimize=False,
    )
    if loop is not None:
        kw["loop"] = loop
    pil_frames[0].save(target, **kw)
    pil_frames[-1].convert("RGB").save(target.with_suffix(".png"))
    mode = "once" if loop is None else f"loop={loop}"
    print(f"  [GIF] {target.name} ({len(frames_rgb)} frames, {len(frames_rgb)/fps:.1f}s, {mode}, {target.stat().st_size//1024} KB)")


# =========================================================================
# SLIDE 5 (02ba_decattack_question): Question + 6 Slow Iterations + No + Arrows
# =========================================================================
def _draw_s1_graph(ax, *, highlight_far: bool = False) -> None:
    """Draw the 8-node graph with ALL edges identical."""
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.54, 1.68), 0.78, 1.94,
        boxstyle="round,pad=0.04,rounding_size=0.14",
        fc="#FFF5F5", ec=CORAL, lw=1.35, ls=(0, (4, 3)), zorder=1,
    ))
    ax.text(0.93, 3.74, "Attackers", ha="center", va="center",
            fontsize=9.2, fontweight="bold", fontfamily=HEAD, color=CORAL, zorder=6)

    for u, v in EDGES:
        x1, y1 = POS[u]
        x2, y2 = POS[v]
        ax.plot([x1, x2], [y1, y2], color="#B8C2CC", lw=2.3, solid_capstyle="round", zorder=2)

    for i in range(N_NODES):
        x, y = POS[i]
        if i in ATTACKERS:
            fc, ec, tc = CORAL, "#9B222C", PAPER
        elif highlight_far and i == FAR_NODE:
            fc, ec, tc = "#FFF3D6", AMBER, INK
        else:
            fc, ec, tc = "#EEF3F9", INK, INK

        ax.add_patch(mpatches.Circle((x, y), NODE_R, fc=fc, ec=ec, lw=2.0, zorder=4))
        ax.text(x, y - 0.005, str(i), ha="center", va="center",
                fontsize=11.0, fontweight="bold", fontfamily=HEAD, color=tc, zorder=5)


def build_slide1() -> None:
    # Layer 1: Base graph
    fig, ax = _new_canvas(dpi=200, transparent=False)
    _draw_s1_graph(ax, highlight_far=False)
    x5, y5 = POS[FAR_NODE]
    ax.text(x5, y5 - 0.34, "node 5 (3 hops)", ha="center", va="center",
            fontsize=8.2, color=GREY, fontfamily=BODY)
    fig.savefig(FIGS / "s02ba_1_graph.png", dpi=200, facecolor=PAPER)
    plt.close(fig)

    # Layer 2: 6 slow iterations of peer-to-peer bubbles along EVERY edge + "x_5 = ?" above attackers
    n_iters = 6
    frames_per_iter = 36
    fps = 12  # 3.0s per iteration, 18.0s total across 6 iterations
    frames = []
    fig, ax = _new_canvas(dpi=150, transparent=False)

    for it in range(1, n_iters + 1):
        for f in range(frames_per_iter):
            phi = f / float(frames_per_iter)
            t = 0.5 * (1.0 - np.cos(np.pi * phi))
            alpha = float(np.sin(np.pi * phi) ** 0.45)

            ax.cla()
            ax.set_xlim(0.0, FIG_W)
            ax.set_ylim(0.0, FIG_H)
            ax.set_aspect("equal")
            ax.axis("off")

            _draw_s1_graph(ax, highlight_far=True)

            # Every node sends an information bubble to each neighbor
            bx_list, by_list = [], []
            for u, v in EDGES:
                x1, y1 = POS[u]
                x2, y2 = POS[v]
                bx_list.append((1.0 - t) * x1 + t * x2)
                by_list.append((1.0 - t) * y1 + t * y2)
                bx_list.append((1.0 - t) * x2 + t * x1)
                by_list.append((1.0 - t) * y2 + t * y1)

            ax.scatter(bx_list, by_list, s=72, color=BLUE, edgecolors=PAPER, lw=1.1,
                       alpha=max(0.18, alpha), zorder=3.3)

            # Question bubble just above the attackers: x_5 = ?
            ax.add_patch(mpatches.Circle((1.22, 3.47), 0.030, fc="#FFF5F5", ec=CORAL, lw=1.2, zorder=6))
            ax.add_patch(mpatches.Circle((1.35, 3.55), 0.044, fc="#FFF5F5", ec=CORAL, lw=1.2, zorder=6))
            qx, qy, qw, qh = 1.46, 3.50, 1.32, 0.36
            ax.add_patch(mpatches.FancyBboxPatch(
                (qx, qy), qw, qh,
                boxstyle="round,pad=0.02,rounding_size=0.13",
                fc="#FFF5F5", ec=CORAL, lw=1.6, zorder=6,
            ))
            ax.text(qx + qw / 2, qy + qh / 2, r"$x_5 = \; ?$", ha="center", va="center",
                    fontsize=11.2, fontweight="bold", color=CORAL, zorder=7)

            ax.text(POS[FAR_NODE][0], POS[FAR_NODE][1] - 0.34, "node 5 (target)",
                    ha="center", va="center", fontsize=8.3, fontweight="bold",
                    color=AMBER, fontfamily=HEAD)

            fig.canvas.draw()
            frames.append(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy())

    plt.close(fig)
    _save_gif(frames, ANIM / "s02ba_2_wonder.gif", fps=fps, loop=None)

    # Layer 3: "No." card (bullet points only)
    fig, ax = _new_canvas(dpi=200, transparent=True)
    cx, cy, cw, ch = 6.56, 1.82, 2.40, 1.76
    ax.add_patch(mpatches.FancyBboxPatch(
        (cx, cy), cw, ch,
        boxstyle="round,pad=0.04,rounding_size=0.14",
        fc="#FFF3F4", ec=CORAL, lw=2.3, zorder=4,
    ))
    ax.text(cx + cw / 2, cy + 1.26, "No", ha="center", va="center",
            fontsize=32, fontweight="bold", fontfamily=HEAD, color=CORAL, zorder=5)
    ax.plot([cx + 0.28, cx + cw - 0.28], [cy + 0.90, cy + 0.90],
            color="#F2B8BE", lw=1.4, zorder=5)
    ax.text(cx + cw / 2, cy + 0.58, "Distant values can leak",
            ha="center", va="center", fontsize=9.6, fontweight="bold",
            fontfamily=HEAD, color=INK, zorder=5)
    fig.savefig(FIGS / "s02ba_3_no.png", dpi=200, transparent=True)
    plt.close(fig)

    # Layer 4: Two arrows under the graph -> just the titles, nothing under
    fig, ax = _new_canvas(dpi=200, transparent=True)
    lx, ly, lw, lh = 0.34, 0.14, 4.04, 0.72
    ax.add_patch(mpatches.FancyBboxPatch(
        (lx, ly), lw, lh,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        fc=WASH, ec=BLUE, lw=1.8, zorder=4,
    ))
    ax.text(lx + lw / 2, ly + lh / 2, "Gossip averaging",
            ha="center", va="center", fontsize=13.0, fontweight="bold",
            fontfamily=HEAD, color=BLUE_D, zorder=5)

    rx, ry, rw, rh = 4.78, 0.14, 4.04, 0.72
    ax.add_patch(mpatches.FancyBboxPatch(
        (rx, ry), rw, rh,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        fc=WASH, ec=BLUE, lw=1.8, zorder=4,
    ))
    ax.text(rx + rw / 2, ry + rh / 2, "Decentralized Gradient Descent",
            ha="center", va="center", fontsize=13.0, fontweight="bold",
            fontfamily=HEAD, color=BLUE_D, zorder=5)

    arrow_kw = dict(
        arrowstyle="-|>,head_length=0.55,head_width=0.35",
        mutation_scale=18, lw=2.8, color=BLUE, zorder=5,
    )
    ax.add_patch(mpatches.FancyArrowPatch(
        (3.15, 1.50), (lx + lw * 0.52, ly + lh + 0.06),
        connectionstyle="arc3,rad=0.08", **arrow_kw,
    ))
    ax.add_patch(mpatches.FancyArrowPatch(
        (3.75, 1.50), (rx + rw * 0.46, ry + rh + 0.06),
        connectionstyle="arc3,rad=-0.08", **arrow_kw,
    ))
    fig.savefig(FIGS / "s02ba_4_arrows.png", dpi=200, transparent=True)
    plt.close(fig)


# =========================================================================
# SLIDE 7 (02bc_decattack_gossip_math): Reproduce Drawing (Dynamic / Linear System / RREF)
# =========================================================================
def build_slide3() -> None:
    arr_anno = dict(
        arrowstyle="-|>,head_length=0.38,head_width=0.22",
        mutation_scale=12, lw=1.6, color=GREY, zorder=5,
    )
    arr_box = dict(
        arrowstyle="-|>,head_length=0.45,head_width=0.28",
        mutation_scale=15, lw=2.2, color=BLUE, zorder=5,
    )

    for step in (1, 2, 3):
        fig, ax = _new_canvas(dpi=200, transparent=False)

        # Box 1 (Click 0): Dynamic
        bx1, by, bw1, bh = 0.16, 0.36, 2.82, 3.32
        ax.add_patch(mpatches.FancyBboxPatch(
            (bx1, by), bw1, bh,
            boxstyle="round,pad=0.04,rounding_size=0.14",
            fc=WASH, ec=BLUE, lw=1.9, zorder=3,
        ))
        ax.text(bx1 + bw1 / 2, by + bh - 0.34, "Dynamic",
                ha="center", va="center", fontsize=12.0, fontweight="bold",
                fontfamily=HEAD, color=BLUE_D, zorder=4)
        ax.plot([bx1 + 0.22, bx1 + bw1 - 0.22], [by + bh - 0.60, by + bh - 0.60],
                color=BLUE, lw=1.0, alpha=0.4, zorder=4)

        # Equation: theta^{t+1} = W theta^t
        eq1_y = by + 2.15
        ax.text(bx1 + bw1 / 2, eq1_y, r"$\theta^{t+1} = W \theta^t$",
                ha="center", va="center", fontsize=15.5, fontweight="bold", color=INK, zorder=4)
        # Arrow to theta^{t+1}
        ax.add_patch(mpatches.FancyArrowPatch(
            (bx1 + 0.72, by + 1.48), (bx1 + 1.00, eq1_y - 0.18),
            connectionstyle="arc3,rad=-0.12", **arr_anno,
        ))
        ax.text(bx1 + 0.18, by + 1.12,
                "current updated\nvalues of the mean\nregarding each node",
                ha="left", va="center", fontsize=8.4, fontweight="bold", color=INK,
                fontfamily=BODY, linespacing=1.32, zorder=4)
        # Arrow to W
        ax.add_patch(mpatches.FancyArrowPatch(
            (bx1 + 2.02, by + 1.48), (bx1 + 1.72, eq1_y - 0.18),
            connectionstyle="arc3,rad=0.12", **arr_anno,
        ))
        ax.text(bx1 + 2.12, by + 1.12, "gossip\nmatrix",
                ha="center", va="center", fontsize=8.6, fontweight="bold",
                color=BLUE_D, fontfamily=HEAD, linespacing=1.25, zorder=4)

        # Box 2 (Click 1): Linear system
        if step >= 2:
            bx2, bw2 = 3.22, 2.74
            ax.add_patch(mpatches.FancyArrowPatch(
                (bx1 + bw1 + 0.04, by + bh / 2), (bx2 - 0.04, by + bh / 2), **arr_box,
            ))
            ax.add_patch(mpatches.FancyBboxPatch(
                (bx2, by), bw2, bh,
                boxstyle="round,pad=0.04,rounding_size=0.14",
                fc="#FFF8EB", ec=AMBER, lw=1.9, zorder=3,
            ))
            ax.text(bx2 + bw2 / 2, by + bh - 0.34, "Linear system",
                    ha="center", va="center", fontsize=12.0, fontweight="bold",
                    fontfamily=HEAD, color=INK, zorder=4)
            ax.plot([bx2 + 0.22, bx2 + bw2 - 0.22], [by + bh - 0.60, by + bh - 0.60],
                    color=AMBER, lw=1.0, alpha=0.5, zorder=4)

            eq2_y = by + 2.15
            ax.text(bx2 + bw2 / 2, eq2_y, r"$K_T X = Y_T$",
                    ha="center", va="center", fontsize=15.5, fontweight="bold", color=INK, zorder=4)
            # Arrow to K_T
            ax.add_patch(mpatches.FancyArrowPatch(
                (bx2 + 0.74, by + 1.44), (bx2 + 0.96, eq2_y - 0.18),
                connectionstyle="arc3,rad=-0.10", **arr_anno,
            ))
            ax.text(bx2 + 0.72, by + 1.18, "knowledge\nmatrix",
                    ha="center", va="center", fontsize=8.6, fontweight="bold",
                    color=INK, fontfamily=HEAD, linespacing=1.25, zorder=4)
            # Arrow to Y_T
            ax.add_patch(mpatches.FancyArrowPatch(
                (bx2 + 2.02, by + 1.44), (bx2 + 1.78, eq2_y - 0.18),
                connectionstyle="arc3,rad=0.10", **arr_anno,
            ))
            ax.text(bx2 + 2.04, by + 1.18, "observed\nvalues",
                    ha="center", va="center", fontsize=8.6, fontweight="bold",
                    color=INK, fontfamily=HEAD, linespacing=1.25, zorder=4)

        # Box 3 (Click 2): RREF resolution
        if step >= 3:
            bx3, bw3 = 6.20, 2.80
            ax.add_patch(mpatches.FancyArrowPatch(
                (3.22 + 2.74 + 0.04, by + bh / 2), (bx3 - 0.04, by + bh / 2), **arr_box,
            ))
            ax.add_patch(mpatches.FancyBboxPatch(
                (bx3, by), bw3, bh,
                boxstyle="round,pad=0.04,rounding_size=0.14",
                fc="#E6F5F3", ec=TEAL, lw=1.9, zorder=3,
            ))
            ax.text(bx3 + bw3 / 2, by + bh - 0.34, "RREF resolution",
                    ha="center", va="center", fontsize=12.0, fontweight="bold",
                    fontfamily=HEAD, color=TEAL, zorder=4)
            ax.plot([bx3 + 0.22, bx3 + bw3 - 0.22], [by + bh - 0.60, by + bh - 0.60],
                    color=TEAL, lw=1.0, alpha=0.45, zorder=4)

            eq3_y = by + 2.15
            ax.text(bx3 + bw3 / 2, eq3_y, r"$K_T = L^{-1} U \;\Rightarrow\; U X = L Y_T$",
                    ha="center", va="center", fontsize=12.5, fontweight="bold", color=INK, zorder=4)
            # Arrow to U
            ax.add_patch(mpatches.FancyArrowPatch(
                (bx3 + 1.50, by + 1.48), (bx3 + 1.66, eq3_y - 0.10),
                connectionstyle="arc3,rad=-0.10", **arr_anno,
            ))
            ax.text(bx3 + 0.22, by + 1.08,
                    "• Block of $U$ for reconstructible\n  nodes is identity $I$",
                    ha="left", va="center", fontsize=8.2, color=INK,
                    fontfamily=BODY, linespacing=1.35, zorder=4)
            ax.text(bx3 + 0.22, by + 0.50,
                    r"$\Rightarrow$ easy to read leaked nodes",
                    ha="left", va="center", fontsize=8.6, fontweight="bold",
                    color=TEAL, fontfamily=HEAD, zorder=4)

        fig.savefig(FIGS / f"s02bc_{step}.png", dpi=200, facecolor=PAPER)
        plt.close(fig)


# =========================================================================
# SLIDE 9 (02be_decattack_dgd_math): Reproduce Drawing + Small Subtle Remark
# =========================================================================
def build_slide5() -> None:
    arr_box = dict(
        arrowstyle="-|>,head_length=0.45,head_width=0.28",
        mutation_scale=15, lw=2.2, color=BLUE, zorder=5,
    )

    for step in (1, 2, 3):
        fig, ax = _new_canvas(dpi=200, transparent=False)

        # Top Assumption line (above the 3 boxes, matching drawing)
        ax.text(4.58, 3.74,
                r"$\mathbf{Assumption:}$  gradient similarity   $g_v^t = g_v + N_v^t$",
                ha="center", va="center", fontsize=11.0, color=INK, zorder=4)

        by, bh = 0.88, 2.52

        # Box 1 (Click 0): Dynamic
        bx1, bw1 = 0.16, 2.66
        ax.add_patch(mpatches.FancyBboxPatch(
            (bx1, by), bw1, bh,
            boxstyle="round,pad=0.04,rounding_size=0.14",
            fc=WASH, ec=BLUE, lw=1.8, zorder=3,
        ))
        ax.text(bx1 + bw1 / 2, by + bh - 0.34, "Dynamic",
                ha="center", va="center", fontsize=11.5, fontweight="bold",
                fontfamily=HEAD, color=BLUE_D, zorder=4)
        ax.plot([bx1 + 0.20, bx1 + bw1 - 0.20], [by + bh - 0.58, by + bh - 0.58],
                color=BLUE, lw=1.0, alpha=0.4, zorder=4)
        ax.text(bx1 + bw1 / 2, by + 1.15, r"$\theta^{t+1} = W(\theta^t + g^t)$",
                ha="center", va="center", fontsize=13.5, fontweight="bold", color=INK, zorder=4)
        ax.text(bx1 + bw1 / 2, by + 0.52,
                r"$\theta^t$: current state  ·  $W$: gossip matrix" "\n"
                r"$g^t$: local gradient  ·  $\theta^{t+1}$: updated state",
                ha="center", va="center", fontsize=6.4, color=INK,
                fontfamily=BODY, linespacing=1.35, zorder=4)

        # Box 2 (Click 1): Linear system
        if step >= 2:
            bx2, bw2 = 3.06, 2.62
            ax.add_patch(mpatches.FancyArrowPatch(
                (bx1 + bw1 + 0.03, by + bh / 2), (bx2 - 0.03, by + bh / 2), **arr_box,
            ))
            ax.add_patch(mpatches.FancyBboxPatch(
                (bx2, by), bw2, bh,
                boxstyle="round,pad=0.04,rounding_size=0.14",
                fc="#FFF8EB", ec=AMBER, lw=1.8, zorder=3,
            ))
            ax.text(bx2 + bw2 / 2, by + bh - 0.34, "Linear system",
                    ha="center", va="center", fontsize=11.5, fontweight="bold",
                    fontfamily=HEAD, color=INK, zorder=4)
            ax.plot([bx2 + 0.20, bx2 + bw2 - 0.20], [by + bh - 0.58, by + bh - 0.58],
                    color=AMBER, lw=1.0, alpha=0.5, zorder=4)
            ax.text(bx2 + bw2 / 2, by + 1.15, r"$K_T g + \varepsilon_T = \hat{Y}_T$",
                    ha="center", va="center", fontsize=13.8, fontweight="bold", color=INK, zorder=4)
            ax.text(bx2 + bw2 / 2, by + 0.52,
                    r"$K_T$: knowledge matrix  ·  $g$: local gradients" "\n"
                    r"$\varepsilon_T$: observation noise  ·  $\hat{Y}_T$: observed values",
                    ha="center", va="center", fontsize=6.4, color=INK,
                    fontfamily=BODY, linespacing=1.35, zorder=4)

        # Box 3 (Click 2): GLS (Generalized Least Squares) + small subtle Remark box
        if step >= 3:
            bx3, bw3 = 5.92, 3.08
            ax.add_patch(mpatches.FancyArrowPatch(
                (3.06 + 2.62 + 0.03, by + bh / 2), (bx3 - 0.03, by + bh / 2), **arr_box,
            ))
            ax.add_patch(mpatches.FancyBboxPatch(
                (bx3, by), bw3, bh,
                boxstyle="round,pad=0.04,rounding_size=0.14",
                fc="#E6F5F3", ec=TEAL, lw=1.8, zorder=3,
            ))
            ax.text(bx3 + bw3 / 2, by + bh - 0.26, "GLS",
                    ha="center", va="center", fontsize=11.5, fontweight="bold",
                    fontfamily=HEAD, color=TEAL, zorder=4)
            ax.text(bx3 + bw3 / 2, by + bh - 0.49, "(Generalized Least Squares)",
                    ha="center", va="center", fontsize=8.3, color=GREY, fontfamily=BODY, zorder=4)
            ax.plot([bx3 + 0.20, bx3 + bw3 - 0.20], [by + bh - 0.66, by + bh - 0.66],
                    color=TEAL, lw=1.0, alpha=0.45, zorder=4)

            eq3_y = by + 1.30
            ax.text(bx3 + bw3 / 2, eq3_y,
                    r"$\hat{g} = (K_T^\top \Sigma_T^{-1} K_T)^{-1} K_T^\top \Sigma_T^{-1} \hat{Y}_T$",
                    ha="center", va="center", fontsize=11.2, fontweight="bold", color=INK, zorder=4)
            ax.text(bx3 + bw3 / 2, by + 0.52,
                    r"$\hat{g}$: estimated gradient  ·  $K_T$: knowledge matrix" "\n"
                    r"$\Sigma_T$: covariance matrix  ·  $\hat{Y}_T$: observed values",
                    ha="center", va="center", fontsize=6.4, color=INK,
                    fontfamily=BODY, linespacing=1.35, zorder=4)

            # Small, subtle Remark box at bottom (understated)
            ax.add_patch(mpatches.FancyBboxPatch(
                (0.95, 0.12), 7.26, 0.48,
                boxstyle="round,pad=0.02,rounding_size=0.08",
                fc="#F7F8FA", ec=GREY_L, lw=1.0, zorder=3,
            ))
            ax.text(4.58, 0.36,
                    "Remark:  black-box gradient inversion (Zhu et al. 2019; Geiping et al. 2020) recovers private data $x_v$ from $\\hat{g}_v$.",
                    ha="center", va="center", fontsize=8.0, color=GREY, fontfamily=BODY, zorder=4)

        fig.savefig(FIGS / f"s02be_{step}.png", dpi=200, facecolor=PAPER)
        plt.close(fig)


def main() -> None:
    print("Building Act I Slide 5, 7, 9 layers...")
    build_slide1()
    build_slide3()
    build_slide5()
    from decattack_s2_s4 import build_slide2, build_slide4
    build_slide2()
    build_slide4()
    from decattack_s6_s8 import build_slide6, build_slide7, build_slide8
    build_slide6()
    build_slide7()
    build_slide8()
    print("All Act I figures & animations ready!")


if __name__ == "__main__":
    main()
