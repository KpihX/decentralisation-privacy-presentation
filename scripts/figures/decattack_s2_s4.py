"""Visual layers & on-click animations for Act I Slide 2 (Setting) and Slide 4 (Step-by-step Gossip)."""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import *  # noqa: E402, F403
from decattack_graph import (  # noqa: E402
    ATTACKERS,
    EDGES,
    LAYOUT_REL,
    NEIGHBORS,
    NODE_COLORS,
    N_NODES,
    PROTECTED,
    X_TRUE,
    build_knowledge_rows,
    gossip_matrix,
    simulate_gossip,
)
from decattack_figs import FIG_H, FIG_W, _new_canvas, _save_gif  # noqa: E402

GREEN = "#2A9D5C"
GREEN_P = "#E6F6EC"


# =========================================================================
# SLIDE 6 (02bb_decattack_setting): Color-coded Graph + W + Protocol & Threat Model
# =========================================================================
def _s2_graph_pos() -> dict[int, tuple[float, float]]:
    # Fit cleanly inside x in [0.16, 5.02], y in [1.94, 3.92]
    sx, sy = 0.78, 0.70
    ox, oy = 0.22, 1.96
    return {k: (x * sx + ox, y * sy + oy) for k, (x, y) in LAYOUT_REL.items()}


def _draw_s2_static_panels(ax, W: np.ndarray) -> None:
    """Draw combined Protocol + Threat Model card (bottom-left) and Gossip Matrix W only (right)."""
    # Bottom-left: Combined Protocol + Threat Model Bullet Points
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.16, 0.08), 4.86, 1.76,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        fc="#FFF8F8", ec=CORAL, lw=1.7, zorder=2,
    ))
    ax.text(0.30, 1.69, "Protocol", ha="left", va="center",
            fontsize=9.1, fontweight="bold", fontfamily=HEAD, color=CORAL, zorder=3)
    proto_bullets = (
        "• Synchronous gossip-based algorithms\n"
        r"• Each node $\to$ weighted average with neighbors (Gossip Matrix)"
    )
    ax.text(0.30, 1.38, proto_bullets, ha="left", va="center",
            fontsize=7.8, color=INK, fontfamily=BODY, linespacing=1.32, zorder=3)

    ax.plot([0.30, 4.88], [1.10, 1.10], color="#F2B8BE", lw=1.0, zorder=3)

    ax.text(0.30, 0.94, "Threat Model Hypotheses  (A = attackers)", ha="left", va="center",
            fontsize=9.1, fontweight="bold", fontfamily=HEAD, color=CORAL, zorder=3)
    bullets = (
        "• Honest-but-curious attackers (A): infer from observations\n"
        "• Collusion (|A| > 1): knowledge shared even without edges\n"
        "• Public topology & W: graph G and gossip matrix known to A"
    )
    ax.text(0.30, 0.56, bullets, ha="left", va="center",
            fontsize=7.8, color=INK, fontfamily=BODY, linespacing=1.35, zorder=3)

    # Right: Color-coded 8x8 Gossip Matrix W (ONLY the matrix, no equations under it)
    mx, my, mw, mh = 5.20, 0.08, 3.82, 3.84
    ax.add_patch(mpatches.FancyBboxPatch(
        (mx, my), mw, mh,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        fc="#FAFBFD", ec=BLUE, lw=1.7, zorder=2,
    ))
    ax.text(mx + mw / 2, my + mh - 0.22, "Gossip Matrix $W$",
            ha="center", va="center", fontsize=10.5, fontweight="bold",
            fontfamily=HEAD, color=BLUE_D, zorder=3)

    grid_x0, grid_y0 = mx + 0.62, my + 0.30
    cell = 0.355
    # Column & row colored node badges
    for idx in range(N_NODES):
        col_c = NODE_COLORS[idx]
        cx = grid_x0 + (idx + 0.5) * cell
        cy_top = grid_y0 + N_NODES * cell + 0.17
        ax.add_patch(mpatches.Circle((cx, cy_top), 0.11, fc=col_c, ec=INK, lw=0.9, zorder=4))
        ax.text(cx, cy_top, str(idx), ha="center", va="center", fontsize=7.2,
                fontweight="bold", color=PAPER, fontfamily=HEAD, zorder=5)
        rx = grid_x0 - 0.22
        ry = grid_y0 + (N_NODES - 1 - idx + 0.5) * cell
        ax.add_patch(mpatches.Circle((rx, ry), 0.11, fc=col_c, ec=INK, lw=0.9, zorder=4))
        ax.text(rx, ry, str(idx), ha="center", va="center", fontsize=7.2,
                fontweight="bold", color=PAPER, fontfamily=HEAD, zorder=5)

    for r in range(N_NODES):
        for c in range(N_NODES):
            val = W[r, c]
            x0 = grid_x0 + c * cell
            y0 = grid_y0 + (N_NODES - 1 - r) * cell
            if val > 1e-9:
                ax.add_patch(mpatches.Rectangle(
                    (x0, y0), cell, cell,
                    fc=NODE_COLORS[r], alpha=0.16 if r != c else 0.28,
                    ec="#D5DCE4", lw=0.7, zorder=3,
                ))
                ax.text(x0 + cell / 2, y0 + cell / 2, f"{val:.1f}",
                        ha="center", va="center", fontsize=7.7,
                        fontweight="bold" if r == c else "normal",
                        color=INK, fontfamily=BODY, zorder=4)
            else:
                ax.add_patch(mpatches.Rectangle(
                    (x0, y0), cell, cell,
                    fc=PAPER, ec="#E6EBF0", lw=0.6, zorder=3,
                ))
                ax.text(x0 + cell / 2, y0 + cell / 2, "·",
                        ha="center", va="center", fontsize=8.5, color=GREY_L, zorder=4)


def _draw_s2_graph(ax, pos: dict[int, tuple[float, float]], vals: np.ndarray, *,
                   t_label: str, edge_glow: float = 0.0, bubble_t: float | None = None) -> None:
    """Draw color-coded graph with current node values and optional edge-cycle highlight."""
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.16, 1.94), 4.86, 1.98,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        fc=PAPER, ec=GREY_P, lw=1.3, zorder=1,
    ))
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.26, 3.58), 1.32, 0.26,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        fc=BLUE_P if edge_glow > 0 else "#EEF3F9",
        ec=BLUE if edge_glow > 0 else GREY_L, lw=1.2, zorder=5,
    ))
    ax.text(0.92, 3.71, t_label, ha="center", va="center",
            fontsize=8.3, fontweight="bold", fontfamily=HEAD,
            color=BLUE_D if edge_glow > 0 else INK, zorder=6)

    # Dashed attackers bracket
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.44, 2.16), 0.56, 1.24,
        boxstyle="round,pad=0.03,rounding_size=0.10",
        fc="#FFF5F5", ec=CORAL, lw=1.2, ls=(0, (4, 3)), zorder=1.5,
    ))

    for u, v in EDGES:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        if edge_glow > 0.02:
            ax.plot([x1, x2], [y1, y2], color=AMBER, lw=5.2 * edge_glow,
                    alpha=0.45 * edge_glow, solid_capstyle="round", zorder=2.2)
            ax.plot([x1, x2], [y1, y2], color=BLUE, lw=2.6,
                    alpha=0.55 + 0.45 * edge_glow, solid_capstyle="round", zorder=2.4)
        else:
            ax.plot([x1, x2], [y1, y2], color="#B8C2CC", lw=1.9, solid_capstyle="round", zorder=2)

    if bubble_t is not None:
        bx, by = [], []
        for u, v in EDGES:
            x1, y1 = pos[u]; x2, y2 = pos[v]
            bx.append((1.0 - bubble_t) * x1 + bubble_t * x2)
            by.append((1.0 - bubble_t) * y1 + bubble_t * y2)
            bx.append((1.0 - bubble_t) * x2 + bubble_t * x1)
            by.append((1.0 - bubble_t) * y2 + bubble_t * y1)
        ax.scatter(bx, by, s=42, color=AMBER, edgecolors=INK, lw=0.8, zorder=3.2)

    r_node = 0.155
    for i in range(N_NODES):
        x, y = pos[i]
        ec = "#6E131B" if i in ATTACKERS else INK
        lw = 2.0 if i in ATTACKERS else 1.5
        ax.add_patch(mpatches.Circle((x, y), r_node, fc=NODE_COLORS[i], ec=ec, lw=lw, zorder=4))
        ax.text(x, y - 0.004, str(i), ha="center", va="center",
                fontsize=8.6, fontweight="bold", fontfamily=HEAD, color=PAPER, zorder=5)

        dy = -0.245 if i in (1, 3, 7) else 0.245
        ax.add_patch(mpatches.FancyBboxPatch(
            (x - 0.23, y + dy - 0.082), 0.46, 0.164,
            boxstyle="round,pad=0.01,rounding_size=0.05",
            fc=PAPER, ec=NODE_COLORS[i], lw=0.95, zorder=5,
        ))
        ax.text(x, y + dy, f"{vals[i]:.2f}".rstrip("0").rstrip(".") if abs(vals[i] - round(vals[i])) < 1e-6 else f"{vals[i]:.2f}",
                ha="center", va="center", fontsize=6.7, fontweight="bold",
                color=INK, fontfamily=BODY, zorder=6)


def build_slide2() -> None:
    W = gossip_matrix()
    states = simulate_gossip(steps=6)
    pos = _s2_graph_pos()

    # Click 0: t = 0 static
    fig, ax = _new_canvas(dpi=200, transparent=False)
    _draw_s2_static_panels(ax, W)
    _draw_s2_graph(ax, pos, states[0], t_label="Init  t = 0", edge_glow=0.0, bubble_t=None)
    fig.savefig(FIGS / "s02bb_1_t0.png", dpi=200, facecolor=PAPER)
    plt.close(fig)

    # Clicks 1-6: on-click play-once clock cycles
    n_frames = 24
    fps = 12  # 2.0s per click step
    for step_idx in range(1, 7):
        v_start = states[step_idx - 1]
        v_end = states[step_idx]
        frames = []
        fig, ax = _new_canvas(dpi=150, transparent=False)

        for k in range(n_frames):
            ax.cla()
            ax.set_xlim(0.0, FIG_W)
            ax.set_ylim(0.0, FIG_H)
            ax.set_aspect("equal")
            ax.axis("off")

            _draw_s2_static_panels(ax, W)
            if k < 18:
                phi = k / 17.0
                glow = float(np.sin(np.pi * phi))
                bt = 0.5 * (1.0 - np.cos(np.pi * phi))
                vals = (1.0 - bt) * v_start + bt * v_end
                lbl = f"Clock  t = {step_idx}  (sync)"
                _draw_s2_graph(ax, pos, vals, t_label=lbl, edge_glow=max(0.25, glow), bubble_t=bt)
            else:
                # Settled final state on click
                _draw_s2_graph(ax, pos, v_end, t_label=f"Clock  t = {step_idx}", edge_glow=0.0, bubble_t=None)

            fig.canvas.draw()
            frames.append(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy())

        plt.close(fig)
        _save_gif(frames, ANIM / f"s02bb_{step_idx + 1}_t{step_idx}.gif", fps=fps, loop=None)


# =========================================================================
# SLIDE 4 (02bd_decattack_gossip_steps): Step-by-Step Init..Iter3 + RREF + Final
# =========================================================================
def _s4_graph_pos() -> dict[int, tuple[float, float]]:
    # Left panel x in [0.14, 4.30], y in [0.76, 3.88]
    sx, sy = 0.67, 0.96
    ox, oy = 0.16, 1.02
    return {k: (x * sx + ox, y * sy + oy) for k, (x, y) in LAYOUT_REL.items()}


def _draw_s4_graph(
    ax,
    pos: dict[int, tuple[float, float]],
    leaked: set[int],
    *,
    saved: set[int] = frozenset(),
    flow_edges: list[tuple[int, int]] = (),
    flow_t: float | None = None,
    stage_title: str = "",
    theta_values: np.ndarray | None = None,
    theta_t: int = 0,
) -> None:
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.14, 0.72), 4.12, 3.18,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        fc=PAPER, ec=GREY_P, lw=1.3, zorder=1,
    ))
    ax.text(0.28, 3.72, stage_title, ha="left", va="center",
            fontsize=9.4, fontweight="bold", fontfamily=HEAD, color=INK, zorder=5)

    # Edges
    flow_set = {tuple(sorted(e)) for e in flow_edges}
    for u, v in EDGES:
        x1, y1 = pos[u]; x2, y2 = pos[v]
        if tuple(sorted((u, v))) in flow_set:
            ax.plot([x1, x2], [y1, y2], color=AMBER, lw=4.8, alpha=0.35, solid_capstyle="round", zorder=2.2)
            ax.plot([x1, x2], [y1, y2], color=CORAL, lw=2.3, solid_capstyle="round", zorder=2.4)
        else:
            ax.plot([x1, x2], [y1, y2], color="#B8C2CC", lw=1.9, solid_capstyle="round", zorder=2)

    # Flowing info packets along directed flow_edges
    if flow_t is not None and flow_edges:
        px, py = [], []
        for u, v in flow_edges:
            x1, y1 = pos[u]; x2, y2 = pos[v]
            px.append((1.0 - flow_t) * x1 + flow_t * x2)
            py.append((1.0 - flow_t) * y1 + flow_t * y2)
        ax.scatter(px, py, s=55, color=CORAL, edgecolors=PAPER, lw=1.0, zorder=3.3)

    # Nodes
    r_node = 0.165
    for i in range(N_NODES):
        x, y = pos[i]
        if i in ATTACKERS:
            fc, ec, tc = CORAL, "#9B222C", PAPER
        elif i in leaked:
            fc, ec, tc = GREEN, "#1A6B3C", PAPER
        elif i in saved:
            fc, ec, tc = BLUE_P, BLUE, BLUE_D
        else:
            fc, ec, tc = "#EEF3F9", INK, INK
        ax.add_patch(mpatches.Circle((x, y), r_node, fc=fc, ec=ec, lw=2.0, zorder=4))
        ax.text(x, y - 0.005, str(i), ha="center", va="center",
                fontsize=9.2, fontweight="bold", fontfamily=HEAD, color=tc, zorder=5)

    if theta_values is not None:
        for i, value in enumerate(theta_values):
            x, y = pos[i]
            if i in ATTACKERS:
                ec = "#9B222C"
            elif i in leaked:
                ec = "#1A6B3C"
            elif i in saved:
                ec = BLUE
            else:
                ec = INK
            ax.add_patch(mpatches.FancyBboxPatch(
                (x - 0.45, y + 0.18), 0.90, 0.20,
                boxstyle="round,pad=0.01,rounding_size=0.045",
                fc=PAPER, ec=ec, lw=0.9, zorder=6,
            ))
            ax.text(x, y + 0.28, f"$\\theta_{{{i}}}^{{{theta_t}}}={value:.2f}$",
                    ha="center", va="center", fontsize=6.8, fontweight="bold",
                    color=INK, zorder=7)

    # Legend strip at bottom-left
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.14, 0.12), 4.12, 0.48,
        boxstyle="round,pad=0.02,rounding_size=0.09",
        fc="#FAFBFD", ec=GREY_P, lw=1.1, zorder=2,
    ))
    items = [
        (0.32, CORAL, "#9B222C", "Attacker"),
        (1.38, GREEN, "#1A6B3C", "Leaked"),
        (2.38, "#EEF3F9", INK, "Unknown"),
    ]
    if saved:
        items.append((3.42, BLUE_P, BLUE, "Saved"))
    for ix, ifc, iec, ilbl in items:
        ax.add_patch(mpatches.Circle((ix, 0.36), 0.075, fc=ifc, ec=iec, lw=1.3, zorder=4))
        ax.text(ix + 0.12, 0.36, ilbl, ha="left", va="center",
                fontsize=8.0, fontweight="bold", fontfamily=HEAD, color=INK, zorder=4)


def _draw_s4_matrix_panel(
    ax,
    K: np.ndarray,
    Y: np.ndarray,
    *,
    title: str,
    highlight_rows: set[int] = frozenset(),
    row_tags: list[str] = (),
    rank_txt: str = "",
    note_bullets: str = "",
) -> None:
    mx, my, mw, mh = 4.40, 0.12, 4.62, 3.78
    ax.add_patch(mpatches.FancyBboxPatch(
        (mx, my), mw, mh,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        fc="#FAFBFD", ec=BLUE, lw=1.6, zorder=2,
    ))
    ax.text(mx + 0.16, my + mh - 0.22, title, ha="left", va="center",
            fontsize=9.6, fontweight="bold", fontfamily=HEAD, color=BLUE_D, zorder=3)
    if rank_txt:
        ax.text(mx + mw - 0.16, my + mh - 0.22, rank_txt, ha="right", va="center",
                fontsize=8.6, fontweight="bold", fontfamily=HEAD, color=GREEN if "7/8" in rank_txt else GREY, zorder=3)

    # Top bullet insight
    if note_bullets:
        ax.text(mx + 0.16, my + mh - 0.56, note_bullets, ha="left", va="center",
                fontsize=7.9, color=INK, fontfamily=BODY, linespacing=1.32, zorder=3)

    # Matrix K_T (max 8 rows) + Y_T column
    n_rows = K.shape[0]
    cw, ch = 0.340, 0.275
    kx0 = mx + 1.18
    ky_top = my + mh - 1.06

    # Column indices 0..7 + Y_T
    for c in range(N_NODES):
        col_c = CORAL if c in ATTACKERS else INK
        ax.text(kx0 + (c + 0.5) * cw, ky_top + 0.13, f"x{c}", ha="center", va="center",
                fontsize=7.1, fontweight="bold", color=col_c, fontfamily=HEAD, zorder=4)
    yx0 = kx0 + N_NODES * cw + 0.16
    ax.text(yx0 + 0.29, ky_top + 0.13, r"$Y_T$", ha="center", va="center",
            fontsize=8.2, fontweight="bold", color=BLUE_D, zorder=4)

    for r in range(8):
        y0 = ky_top - (r + 1) * ch
        if r < len(row_tags) and row_tags[r]:
            ax.text(kx0 - 0.07, y0 + ch / 2, row_tags[r], ha="right", va="center",
                    fontsize=6.6, fontweight="bold",
                    color=CORAL if r < 2 else (GREEN if r in highlight_rows else GREY),
                    fontfamily=HEAD, zorder=4)
        for c in range(N_NODES):
            x0 = kx0 + c * cw
            if r < n_rows:
                val = K[r, c]
                is_hi = r in highlight_rows
                bg = GREEN_P if (is_hi and val > 1e-9) else (("#FFF5F5" if r < 2 else PAPER) if val > 1e-9 else "#F5F7FA")
                ax.add_patch(mpatches.Rectangle((x0, y0), cw, ch, fc=bg, ec="#D8E0E8", lw=0.6, zorder=3))
                if abs(val) > 1e-9:
                    txt = f"{val:.2f}".rstrip("0").rstrip(".")
                    ax.text(x0 + cw / 2, y0 + ch / 2, txt, ha="center", va="center",
                            fontsize=6.7, fontweight="bold" if is_hi else "normal", color=INK, zorder=4)
                else:
                    ax.text(x0 + cw / 2, y0 + ch / 2, "0", ha="center", va="center",
                            fontsize=6.4, color=GREY_L, zorder=4)
            else:
                ax.add_patch(mpatches.Rectangle((x0, y0), cw, ch, fc="#F8FAFC", ec="#ECEFF3", lw=0.5, ls=":", zorder=3))

        # Y_T cell
        if r < n_rows:
            is_hi = r in highlight_rows
            bg_y = "#FFF8EB" if is_hi else PAPER
            ax.add_patch(mpatches.Rectangle((yx0, y0), 0.58, ch, fc=bg_y, ec="#C8D4E3", lw=0.7, zorder=3))
            ytxt = f"{Y[r]:.2f}".rstrip("0").rstrip(".")
            ax.text(yx0 + 0.29, y0 + ch / 2, ytxt, ha="center", va="center",
                    fontsize=7.2, fontweight="bold", color=BLUE_D if is_hi else INK, zorder=4)
        else:
            ax.add_patch(mpatches.Rectangle((yx0, y0), 0.58, ch, fc="#F8FAFC", ec="#ECEFF3", lw=0.5, ls=":", zorder=3))

    # Footer equation note
    ax.text(mx + mw / 2, my + 0.24, r"System:  $K_T X = Y_T$   (each round adds rows from neighbors 2 & 3)",
            ha="center", va="center", fontsize=7.6, color=GREY, zorder=4)


def build_slide4() -> None:
    import sympy as sp

    pos = _s4_graph_pos()
    states = simulate_gossip(steps=3)
    row_tags = [
        "Init · node 0", "Init · node 1",
        "Iter 1 · node 2", "Iter 1 · node 3",
        "Iter 2 · node 2", "Iter 2 · node 3",
        "Iter 3 · node 2", "Iter 3 · node 3",
    ]

    # Step 0: Init (0 nodes leaked)
    K0, Y0 = build_knowledge_rows(0)
    fig, ax = _new_canvas(dpi=200, transparent=False)
    _draw_s4_graph(
        ax, pos, leaked=set(), stage_title="Init: Attackers only (0 leaked)",
        theta_values=states[0], theta_t=0,
    )
    _draw_s4_matrix_panel(
        ax, K0, Y0,
        title="Knowledge Matrix $K_0$ & $Y_0$",
        rank_txt="rank 2/8",
        note_bullets="• Attackers {0,1} insert own inputs $x_0=1,\\; x_1=2$\n• No neighbor messages received yet",
    )
    fig.savefig(FIGS / "s02bd_1_init.png", dpi=200, facecolor=PAPER)
    plt.close(fig)

    # Steps 1, 2, 3: Iterative on-click play-once animations
    iter_specs = [
        dict(
            T=1, leaked_prev=set(), leaked_now={2, 3}, hi={2, 3},
            flow=[(2, 0), (3, 1)],
            gtitle="Iter 1: Neighbors {2, 3} leak!",
            mtitle="Iter 1: Observe $\\theta^{(0)} = x$",
            rank="rank 4/8",
            note="• Receive $\\theta_2^{(0)}=5,\\; \\theta_3^{(0)}=4$ from direct neighbors\n• Append $W^0[2,:],\\; W^0[3,:]$ $\\Rightarrow$ nodes 2, 3 turn green",
        ),
        dict(
            T=2, leaked_prev={2, 3}, leaked_now={2, 3, 4}, hi={4, 5},
            flow=[(4, 2), (2, 0), (6, 3), (7, 3), (3, 1)],
            gtitle="Iter 2: 2-hop node 4 leaks!",
            mtitle="Iter 2: Observe $\\theta^{(1)} = W x$",
            rank="rank 6/8",
            note="• Neighbors mix 2-hop inputs: $\\theta_2^{(1)}=4.2,\\; \\theta_3^{(1)}=4.2$\n• Append $W^1[2,:],\\; W^1[3,:]$ $\\Rightarrow$ node 4 turns green",
        ),
        dict(
            T=3, leaked_prev={2, 3, 4}, leaked_now={2, 3, 4, 5}, hi={6, 7},
            flow=[(5, 4), (4, 2), (2, 0)],
            gtitle="Iter 3: Distant node 5 leaks!",
            mtitle="Iter 3: Observe $\\theta^{(2)} = W^2 x$",
            rank="rank 7/8",
            note="• 3-hop signal reaches 2: $\\theta_2^{(2)}=4.16,\\; \\theta_3^{(2)}=4.08$\n• Append $W^2[2,:],\\; W^2[3,:]$ $\\Rightarrow$ node 5 turns green!",
        ),
    ]

    for spec in iter_specs:
        K, Y = build_knowledge_rows(spec["T"])
        frames = []
        fig, ax = _new_canvas(dpi=150, transparent=False)
        n_fr = 22
        for k in range(n_fr):
            ax.cla()
            ax.set_xlim(0.0, FIG_W); ax.set_ylim(0.0, FIG_H); ax.set_aspect("equal"); ax.axis("off")
            if k < 15:
                ft = 0.5 * (1.0 - np.cos(np.pi * (k / 14.0)))
                lk = spec["leaked_prev"] if k < 10 else spec["leaked_now"]
                _draw_s4_graph(ax, pos, leaked=lk, flow_edges=spec["flow"], flow_t=ft,
                               stage_title=spec["gtitle"], theta_values=states[spec["T"]],
                               theta_t=spec["T"])
            else:
                _draw_s4_graph(ax, pos, leaked=spec["leaked_now"], flow_edges=[], flow_t=None,
                               stage_title=spec["gtitle"], theta_values=states[spec["T"]],
                               theta_t=spec["T"])
            _draw_s4_matrix_panel(
                ax, K, Y,
                title=spec["mtitle"], highlight_rows=spec["hi"],
                row_tags=row_tags[: 2 + 2 * spec["T"]],
                rank_txt=spec["rank"], note_bullets=spec["note"],
            )
            fig.canvas.draw()
            frames.append(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy())
        plt.close(fig)
        _save_gif(frames, ANIM / f"s02bd_{spec['T'] + 1}_iter{spec['T']}.gif", fps=12, loop=None)

    # Step 4 (Click 4): Apply RREF animation (K_3 | Y_3  -->  U | L Y_3)
    K3, Y3 = build_knowledge_rows(3)
    M_aug = sp.Matrix.hstack(sp.Matrix(np.round(K3 * 25).astype(int)) / 25,
                             sp.Matrix(np.round(Y3 * 25).astype(int)) / 25)
    U_aug, _ = M_aug.rref()
    U_num = np.array(U_aug[:, :N_NODES].tolist(), dtype=float)
    LY_num = np.array(U_aug[:, N_NODES].tolist(), dtype=float).ravel()

    frames_rref = []
    fig, ax = _new_canvas(dpi=150, transparent=False)
    rref_tags = ["x0", "x1", "x2", "x3", "x4", "x5", "x6+x7", "0 = 0"]
    for k in range(28):
        ax.cla()
        ax.set_xlim(0.0, FIG_W); ax.set_ylim(0.0, FIG_H); ax.set_aspect("equal"); ax.axis("off")

        if k < 14:
            # Sweep Gauss-Jordan highlight across K_3
            prog = k / 13.0
            _draw_s4_graph(
                ax, pos, leaked={2, 3, 4, 5}, stage_title="Applying RREF (Gauss-Jordan)...",
                theta_values=states[3], theta_t=3,
            )
            _draw_s4_matrix_panel(
                ax, K3, Y3,
                title=r"Applying RREF: $K_3 X = Y_3 \longrightarrow U X = L Y_3$",
                highlight_rows={min(7, int(prog * 8))},
                row_tags=row_tags, rank_txt="Eliminating...",
                note_bullets="• Row-reduce $K_3$ to Reduced Row Echelon Form $U$\n• Pivot columns isolate individual private values",
            )
            # Sweeping vertical beam across matrix
            beam_x = 5.44 + prog * 2.84
            ax.add_patch(mpatches.Rectangle((beam_x, 0.72), 0.24, 2.24, fc=AMBER, alpha=0.28, lw=0, zorder=6))
        else:
            # Resolved U X = L Y_3
            _draw_s4_graph(ax, pos, leaked={2, 3, 4, 5}, saved={6, 7},
                           stage_title="After RREF: 4 leaked, 2 saved!",
                           theta_values=states[3], theta_t=3)
            _draw_s4_matrix_panel(
                ax, U_num, LY_num,
                title=r"RREF Result: $U X = L Y_3$",
                highlight_rows={2, 3, 4, 5},
                row_tags=rref_tags, rank_txt="rank 7/8",
                note_bullets="• Rows 0–5: single 1 $\\Rightarrow$ exact $x_2=5, x_3=4, x_4=6, x_5=9$\n• Row 6: coupled $x_6 + x_7 = 10$ $\\Rightarrow$ {6, 7} saved!",
            )
            # Highlight the coupled (6, 7) cells in blue
            y_row6 = 0.12 + 3.78 - 1.06 - 7 * 0.275
            kx0 = 4.40 + 1.18
            for c in (6, 7):
                ax.add_patch(mpatches.Rectangle(
                    (kx0 + c * 0.340, y_row6), 0.340, 0.275,
                    fc=BLUE_P, ec=BLUE, lw=1.2, zorder=5,
                ))
                ax.text(kx0 + (c + 0.5) * 0.340, y_row6 + 0.137, "1",
                        ha="center", va="center", fontsize=7.2, fontweight="bold", color=BLUE_D, zorder=6)

        fig.canvas.draw()
        frames_rref.append(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy())
    plt.close(fig)
    _save_gif(frames_rref, ANIM / "s02bd_5_rref.gif", fps=12, loop=None)

    # Step 5 (Click 5): Clean Final Graph + Outcome Summary
    fig, ax = _new_canvas(dpi=200, transparent=False)
    _draw_s4_graph(
        ax, pos, leaked={2, 3, 4, 5}, saved={6, 7},
        stage_title="Final Graph after T = 3 Iterations",
        theta_values=states[3], theta_t=3,
    )

    # Right summary card (bullets only)
    sx, sy, sw, sh = 4.42, 0.12, 4.60, 3.78
    ax.add_patch(mpatches.FancyBboxPatch(
        (sx, sy), sw, sh,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        fc=PAPER, ec=BLUE, lw=1.7, zorder=2,
    ))
    ax.text(sx + sw / 2, sy + sh - 0.24, "Final Outcome ($T = 3$ rounds)",
            ha="center", va="center", fontsize=10.8, fontweight="bold",
            fontfamily=HEAD, color=BLUE_D, zorder=3)

    cards_sum = [
        (sy + 2.34, "#FFF5F5", CORAL, "Attackers {0, 1} · Red",
         r"• Own inputs known: $x_0 = 1,\; x_1 = 2$"),
        (sy + 1.26, GREEN_P, GREEN, "Data Leaked {2, 3, 4, 5} · Green",
         "• Direct neighbors: $x_2=5,\\; x_3=4$\n• Distant nodes (up to 3 hops): $x_4=6,\\; x_5=9$"),
        (sy + 0.18, BLUE_P, BLUE, "Saved Nodes {6, 7} · Blue",
         "• Symmetric twins: only $x_6 + x_7 = 10$ known\n• Individual private values never guessed"),
    ]
    for cy_, cfc, cec, ctitle, cbody in cards_sum:
        ax.add_patch(mpatches.FancyBboxPatch(
            (sx + 0.18, cy_), sw - 0.36, 0.90,
            boxstyle="round,pad=0.02,rounding_size=0.10",
            fc=cfc, ec=cec, lw=1.4, zorder=3,
        ))
        ax.text(sx + 0.32, cy_ + 0.68, ctitle, ha="left", va="center",
                fontsize=9.1, fontweight="bold", fontfamily=HEAD, color=cec, zorder=4)
        ax.text(sx + 0.32, cy_ + 0.30, cbody, ha="left", va="center",
                fontsize=8.0, color=INK, fontfamily=BODY, linespacing=1.34, zorder=4)

    fig.savefig(FIGS / "s02bd_6_final.png", dpi=200, facecolor=PAPER)
    plt.close(fig)
