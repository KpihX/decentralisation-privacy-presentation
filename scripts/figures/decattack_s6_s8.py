"""Visual layers for Act I Slides 6, 7, and 8 (Takeaways, Local DP experiment, Defense Bridge)."""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import *  # noqa: E402, F403
from decattack_graph import ATTACKERS, EDGES, LAYOUT_REL, N_NODES  # noqa: E402
from decattack_figs import FIG_H, FIG_W, _new_canvas  # noqa: E402

ASSETS_DEC = ROOT / "assets" / "decattack"

GREEN = "#2A9D5C"
GREEN_P = "#E6F6EC"


# =========================================================================
# SLIDE 6 (02bf_decattack_takeaways): Big Result + Legitimate Questions Mindmap
# =========================================================================
def build_slide6() -> None:
    for step in (1, 2, 3, 4, 5):
        fig, ax = _new_canvas(dpi=200, transparent=False)

        # Big Result Rectangle at Top
        ax.add_patch(mpatches.FancyBboxPatch(
            (0.18, 2.98), 8.80, 0.96,
            boxstyle="round,pad=0.03,rounding_size=0.12",
            fc="#FFF3F4", ec=CORAL, lw=2.1, zorder=3,
        ))
        ax.text(4.58, 3.72, "Key Result · Decentralization ≠ Confidentiality",
                ha="center", va="center", fontsize=11.4, fontweight="bold",
                fontfamily=HEAD, color=CORAL, zorder=4)
        ax.text(0.44, 3.30,
                "• Even a single attacker reconstructs many nodes, including nodes several hops away\n"
                "• Possible to predict which nodes will leak before running the algorithm",
                ha="left", va="center", fontsize=8.8, fontweight="bold",
                fontfamily=BODY, color=INK, linespacing=1.42, zorder=4)

        # Center Mindmap Hub: "Legitimate questions"
        hx, hy, hw, hh = 3.58, 1.94, 2.00, 0.70
        ax.add_patch(mpatches.FancyBboxPatch(
            (hx, hy), hw, hh,
            boxstyle="round,pad=0.03,rounding_size=0.14",
            fc=BLUE_P, ec=BLUE, lw=2.0, zorder=4,
        ))
        ax.text(hx + hw / 2, hy + hh / 2, "Legitimate\nquestions",
                ha="center", va="center", fontsize=10.3, fontweight="bold",
                fontfamily=HEAD, color=BLUE_D, linespacing=1.18, zorder=5)

        arrow_kw = dict(
            arrowstyle="-|>,head_length=0.48,head_width=0.30",
            mutation_scale=15, lw=2.3, color=BLUE, zorder=5,
        )

        # Branch 1 (Click 1): Graph topology
        if step >= 2:
            bx, by, bw, bh = 0.22, 1.48, 2.74, 1.14
            ax.add_patch(mpatches.FancyArrowPatch(
                (hx - 0.04, hy + hh * 0.55), (bx + bw + 0.05, by + bh * 0.62),
                **arrow_kw,
            ))
            ax.add_patch(mpatches.FancyBboxPatch(
                (bx, by), bw, bh,
                boxstyle="round,pad=0.03,rounding_size=0.12",
                fc=WASH, ec=BLUE, lw=1.6, zorder=3,
            ))
            ax.text(bx + bw / 2, by + bh - 0.24, "1. Graph topology",
                    ha="center", va="center", fontsize=9.8, fontweight="bold",
                    fontfamily=HEAD, color=BLUE_D, zorder=4)
            ax.plot([bx + 0.16, bx + bw - 0.16], [by + bh - 0.44, by + bh - 0.44],
                    color=BLUE, lw=0.9, alpha=0.35, zorder=4)
            ax.text(bx + 0.16, by + 0.34, "• High connectivity helps\n  reconstruction",
                    ha="left", va="center", fontsize=8.5, color=INK,
                    fontfamily=BODY, linespacing=1.35, zorder=4)

        # Branch 2 (Click 2): Number of attackers
        if step >= 3:
            bx, by, bw, bh = 3.12, 0.72, 2.92, 0.90
            ax.add_patch(mpatches.FancyArrowPatch(
                (hx + hw / 2, hy - 0.04), (bx + bw / 2, by + bh + 0.05),
                **arrow_kw,
            ))
            ax.add_patch(mpatches.FancyBboxPatch(
                (bx, by), bw, bh,
                boxstyle="round,pad=0.03,rounding_size=0.12",
                fc="#FFF8EB", ec=AMBER, lw=1.7, zorder=3,
            ))
            ax.text(bx + bw / 2, by + bh - 0.22, "2. Number of attackers",
                    ha="center", va="center", fontsize=9.8, fontweight="bold",
                    fontfamily=HEAD, color=INK, zorder=4)
            ax.plot([bx + 0.16, bx + bw - 0.16], [by + bh - 0.40, by + bh - 0.40],
                    color=AMBER, lw=0.9, alpha=0.5, zorder=4)
            ax.text(bx + 0.16, by + 0.24, "• More attackers $\\Rightarrow$ stronger attack",
                    ha="left", va="center", fontsize=8.5, color=INK,
                    fontfamily=BODY, zorder=4)

        # Branch 3 (Click 3): Attackers' position
        if step >= 4:
            bx, by, bw, bh = 6.20, 1.48, 2.74, 1.14
            ax.add_patch(mpatches.FancyArrowPatch(
                (hx + hw + 0.04, hy + hh * 0.55), (bx - 0.05, by + bh * 0.62),
                **arrow_kw,
            ))
            ax.add_patch(mpatches.FancyBboxPatch(
                (bx, by), bw, bh,
                boxstyle="round,pad=0.03,rounding_size=0.12",
                fc="#E6F5F3", ec=TEAL, lw=1.6, zorder=3,
            ))
            ax.text(bx + bw / 2, by + bh - 0.24, "3. Attackers' position",
                    ha="center", va="center", fontsize=9.8, fontweight="bold",
                    fontfamily=HEAD, color=TEAL, zorder=4)
            ax.plot([bx + 0.16, bx + bw - 0.16], [by + bh - 0.44, by + bh - 0.44],
                    color=TEAL, lw=0.9, alpha=0.4, zorder=4)
            ax.text(bx + 0.16, by + 0.34, "• Central nodes generally\n  more efficient",
                    ha="left", va="center", fontsize=8.5, color=INK,
                    fontfamily=BODY, linespacing=1.35, zorder=4)

        # Opening Question Banner (Click 4)
        if step >= 5:
            ax.add_patch(mpatches.FancyBboxPatch(
                (0.18, 0.08), 8.80, 0.48,
                boxstyle="round,pad=0.02,rounding_size=0.10",
                fc="#F3F0FA", ec=VIOLET, lw=1.7, zorder=3,
            ))
            ax.text(4.58, 0.32,
                    "Open question:  Full characterization of reconstructible nodes from graph structure?",
                    ha="center", va="center", fontsize=9.2, fontweight="bold",
                    fontfamily=HEAD, color=VIOLET, zorder=4)

        fig.savefig(FIGS / f"s02bf_{step}.png", dpi=200, facecolor=PAPER)
        plt.close(fig)


# =========================================================================
# SLIDE 7 (02bg_decattack_localdp): How to Protect? Local DP Experiment
# =========================================================================
def _draw_s7_screenshot_card(
    ax,
    ox: float,
    oy: float,
    img_path: Path,
    title: str,
    consensus_val: str,
    consensus_note: str,
    bullets: str,
    *,
    ec_card: str,
    fc_card: str,
    crop_vertical: tuple[int, int] | None = None,
) -> None:
    cw, ch = 4.30, 2.86
    ax.add_patch(mpatches.FancyBboxPatch(
        (ox, oy), cw, ch,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        fc=PAPER, ec=ec_card, lw=1.7, zorder=1,
    ))
    ax.text(ox + cw / 2, oy + ch - 0.19, title, ha="center", va="center",
            fontsize=9.9, fontweight="bold", fontfamily=HEAD,
            color=ec_card if ec_card != GREY_L else INK, zorder=4)

    # Fit user's authentic experiment screenshot on the left of the card
    arr = mpimg.imread(str(img_path))
    ih, iw = arr.shape[:2]
    if crop_vertical is not None:
        crop_top, crop_bottom = crop_vertical
        arr = arr[crop_top:ih - crop_bottom, :, ...]
        ih = arr.shape[0]
    box_x, box_y, box_w, box_h = ox + 0.12, oy + 0.12, 2.46, 2.34
    scale = min(box_w / iw, box_h / ih)
    dw, dh = iw * scale, ih * scale
    x0 = box_x + (box_w - dw) / 2
    y0 = box_y + (box_h - dh) / 2
    ax.imshow(arr, extent=(x0, x0 + dw, y0, y0 + dh), zorder=3)
    ax.add_patch(mpatches.Rectangle(
        (x0, y0), dw, dh, fill=False, ec=GREY_P, lw=1.0, zorder=4,
    ))

    # Results box on the right of the card
    rx, ry, rw, rh = ox + 2.66, oy + 0.14, 1.52, 2.30
    ax.add_patch(mpatches.FancyBboxPatch(
        (rx, ry), rw, rh,
        boxstyle="round,pad=0.02,rounding_size=0.09",
        fc=fc_card, ec=ec_card, lw=1.2, zorder=3,
    ))
    ax.text(rx + rw / 2, ry + rh - 0.24, "Consensus (100 iters)",
            ha="center", va="center", fontsize=7.6, fontweight="bold",
            fontfamily=HEAD, color=GREY, zorder=4)
    ax.text(rx + rw / 2, ry + rh - 0.56, consensus_val,
            ha="center", va="center", fontsize=13.0, fontweight="bold",
            fontfamily=HEAD, color=INK, zorder=4)
    ax.text(rx + rw / 2, ry + rh - 0.80, consensus_note,
            ha="center", va="center", fontsize=7.4, fontweight="bold",
            fontfamily=BODY, color=ec_card, zorder=4)
    ax.plot([rx + 0.12, rx + rw - 0.12], [ry + rh - 0.98, ry + rh - 0.98],
            color=ec_card, lw=0.9, alpha=0.45, zorder=4)
    ax.text(rx + 0.10, ry + 0.66, bullets, ha="left", va="center",
            fontsize=7.3, color=INK, fontfamily=BODY, linespacing=1.42, zorder=4)


def build_slide7() -> None:
    img_clean = ASSETS_DEC / "exp_no_noise.png"
    img_noisy = ASSETS_DEC / "exp_with_noise.png"

    for step in (1, 2, 3):
        fig, ax = _new_canvas(dpi=200, transparent=False)

        # Top Idea Banner
        ax.add_patch(mpatches.FancyBboxPatch(
            (0.18, 3.50), 8.80, 0.42,
            boxstyle="round,pad=0.02,rounding_size=0.10",
            fc=WASH, ec=BLUE, lw=1.6, zorder=2,
        ))
        ax.text(4.58, 3.71,
                "Idea:  adding noise to initial values (Local DP)  ·  same 8-node protocol (100 iterations)",
                ha="center", va="center", fontsize=9.3, fontweight="bold",
                fontfamily=HEAD, color=BLUE_D, zorder=3)

        # Left Panel (always visible): Without Noise (authentic screenshot)
        _draw_s7_screenshot_card(
            ax, 0.18, 0.56, img_clean,
            title="Without Noise (Baseline)",
            consensus_val="4.6250",
            consensus_note="(exact mean)",
            bullets="• Reconstructed:\n  [1.0, 2.0, 5.0, 4.0,\n   6.0, 9.0, nc, nc]\n• Exact leak on 2..5",
            ec_card=CORAL, fc_card="#FFF5F5",
        )

        # Right Panel (Click 1): With Noise (authentic screenshot)
        if step >= 2:
            _draw_s7_screenshot_card(
                ax, 4.68, 0.56, img_noisy,
                title="With Local DP Noise (attacker noise removed)",
                consensus_val="4.8324",
                consensus_note="(vs. 4.6250)",
                bullets="• Reconstructed:\n  [1.0, 2.0, 5.45, 4.38,\n   6.15, 8.65, nc, nc]\n• Noisy estimates only",
                ec_card=TEAL, fc_card="#E6F5F3",
                crop_vertical=(29, 38),
            )

        # Bottom Takeaway (Click 2)
        if step >= 3:
            ax.add_patch(mpatches.FancyBboxPatch(
                (0.18, 0.06), 8.80, 0.42,
                boxstyle="round,pad=0.02,rounding_size=0.10",
                fc="#FFF8EB", ec=AMBER, lw=1.8, zorder=3,
            ))
            ax.text(4.58, 0.27,
                    "• Exact initial values preserved (protected by noise), but consensus mean is shifted (4.8324 vs. 4.6250)",
                    ha="center", va="center", fontsize=8.8, fontweight="bold",
                    fontfamily=HEAD, color=INK, zorder=4)

        fig.savefig(FIGS / f"s02bg_{step}.png", dpi=200, facecolor=PAPER)
        plt.close(fig)


# =========================================================================
# SLIDE 8 (02bh_decattack_bridge): Defense Mechanisms -> Local DP vs Network DP
# =========================================================================
def build_slide8() -> None:
    for step in (1, 2, 3):
        fig, ax = _new_canvas(dpi=200, transparent=False)

        # Top Opening Statement
        ax.add_patch(mpatches.FancyBboxPatch(
            (1.18, 3.06), 6.80, 0.84,
            boxstyle="round,pad=0.03,rounding_size=0.14",
            fc="#FFF3F4", ec=CORAL, lw=2.0, zorder=3,
        ))
        ax.text(4.58, 3.60, "Need to add defense mechanisms",
                ha="center", va="center", fontsize=13.5, fontweight="bold",
                fontfamily=HEAD, color=CORAL, zorder=4)
        ax.text(4.58, 3.25, "• Decentralization alone cannot guarantee data privacy",
                ha="center", va="center", fontsize=9.2, color=INK, fontfamily=BODY, zorder=4)

        arrow_kw = dict(
            arrowstyle="-|>,head_length=0.52,head_width=0.34",
            mutation_scale=17, lw=2.6, color=BLUE, zorder=5,
        )
        ax.add_patch(mpatches.FancyArrowPatch((4.58, 3.02), (4.58, 2.52), **arrow_kw))

        # Center Hub: "Ideas"
        ix, iy, iw, ih = 3.58, 1.88, 2.00, 0.58
        ax.add_patch(mpatches.FancyBboxPatch(
            (ix, iy), iw, ih,
            boxstyle="round,pad=0.03,rounding_size=0.12",
            fc=BLUE_P, ec=BLUE, lw=2.0, zorder=4,
        ))
        ax.text(ix + iw / 2, iy + ih / 2, "Ideas",
                ha="center", va="center", fontsize=12.5, fontweight="bold",
                fontfamily=HEAD, color=BLUE_D, zorder=5)

        # Left Arrow + Box (Click 1): Local DP
        if step >= 2:
            lx, ly, lw, lh = 0.42, 0.18, 3.84, 1.18
            ax.add_patch(mpatches.FancyArrowPatch(
                (ix + 0.45, iy - 0.04), (lx + lw * 0.55, ly + lh + 0.06),
                connectionstyle="arc3,rad=0.10", **arrow_kw,
            ))
            ax.add_patch(mpatches.FancyBboxPatch(
                (lx, ly), lw, lh,
                boxstyle="round,pad=0.03,rounding_size=0.12",
                fc=WASH, ec=BLUE, lw=1.8, zorder=3,
            ))
            ax.text(lx + lw / 2, ly + lh - 0.28, "Local DP",
                    ha="center", va="center", fontsize=12.0, fontweight="bold",
                    fontfamily=HEAD, color=BLUE_D, zorder=4)
            ax.text(lx + 0.22, ly + 0.42,
                    "• Independent local noise per node\n• Protects inputs, degrades mean utility",
                    ha="left", va="center", fontsize=8.6, color=INK,
                    fontfamily=BODY, linespacing=1.42, zorder=4)

        # Right Arrow + Box (Click 2): Network DP : Now
        if step >= 3:
            rx, ry, rw, rh = 4.90, 0.18, 3.84, 1.18
            ax.add_patch(mpatches.FancyArrowPatch(
                (ix + iw - 0.45, iy - 0.04), (rx + rw * 0.45, ry + rh + 0.06),
                connectionstyle="arc3,rad=-0.10",
                arrowstyle="-|>,head_length=0.52,head_width=0.34",
                mutation_scale=17, lw=2.8, color=TEAL, zorder=5,
            ))
            ax.add_patch(mpatches.FancyBboxPatch(
                (rx, ry), rw, rh,
                boxstyle="round,pad=0.03,rounding_size=0.12",
                fc="#E6F5F3", ec=TEAL, lw=2.2, zorder=3,
            ))
            ax.text(rx + rw / 2, ry + rh - 0.28, "Network DP : Now!",
                    ha="center", va="center", fontsize=12.2, fontweight="bold",
                    fontfamily=HEAD, color=TEAL, zorder=4)
            ax.text(rx + 0.22, ry + 0.42,
                    "• Leverage network topology for privacy\n• Better privacy-utility trade-off (Act II)",
                    ha="left", va="center", fontsize=8.6, color=INK,
                    fontfamily=BODY, linespacing=1.42, zorder=4)

        fig.savefig(FIGS / f"s02bh_{step}.png", dpi=200, facecolor=PAPER)
        plt.close(fig)
