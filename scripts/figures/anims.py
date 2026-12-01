"""Perpetual looping MP4 animations embedded directly into the Muffliato PPTX.
Follows culling-presentation's anims.py architecture: 1280x720, 24fps, crisp light editorial palette.
"""
from __future__ import annotations
import sys
from pathlib import Path
import imageio.v2 as imageio
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import *

W_IN, H_IN, DPI = 10.24, 5.76, 125  # 1280 x 720 exact

def render_frame(fig) -> np.ndarray:
    fig.canvas.draw()
    rgba = np.asarray(fig.canvas.buffer_rgba())
    return rgba[..., :3].copy()

def save_movie(name: str, frames: list[np.ndarray], fps: int = 24) -> None:
    target = ANIM / f"{name}.mp4"
    with imageio.get_writer(target, fps=fps, codec="libx264", quality=8,
                            macro_block_size=1, pixelformat="yuv420p") as out:
        for frame in frames:
            out.append_data(frame)
    # Save crisp poster frame from middle
    Image.fromarray(frames[len(frames) // 2]).save(ANIM / f"{name}.png")
    print(f"  [MP4] {target.name} ({len(frames)} frames, {len(frames)/fps:.1f}s)")

# -------------------------------------------------------------------------
# 1. ANIM_TORUS_3D : Perpetual 3D Rotating C=1 Ring, C=2 Donut, C=3 Nested
# -------------------------------------------------------------------------
def anim_torus_3d() -> None:
    print("Rendering anim_torus_3d...")
    frames = []
    n_frames = 96  # 4 seconds seamless 360-deg loop
    u = np.linspace(0, 2 * np.pi, 36)
    v = np.linspace(0, 2 * np.pi, 24)
    U, V = np.meshgrid(u, v)

    R_maj, r_min = 2.0, 0.72
    X2 = (R_maj + r_min * np.cos(V)) * np.cos(U)
    Y2 = (R_maj + r_min * np.cos(V)) * np.sin(U)
    Z2 = r_min * np.sin(V)

    # Ring nodes (C=1)
    th1 = np.linspace(0, 2 * np.pi, 12, endpoint=False)
    rx1, ry1, rz1 = 2.0 * np.cos(th1), 2.0 * np.sin(th1), np.zeros_like(th1)
    rc_th = np.linspace(0, 2 * np.pi, 100)

    fig = plt.figure(figsize=(W_IN, H_IN), dpi=DPI, facecolor=PAPER)
    ax1 = fig.add_subplot(1, 3, 1, projection='3d', facecolor=PAPER)
    ax2 = fig.add_subplot(1, 3, 2, projection='3d', facecolor=PAPER)
    ax3 = fig.add_subplot(1, 3, 3, projection='3d', facecolor=PAPER)

    for k in range(n_frames):
        azim = (k / n_frames) * 360.0
        elev = 28 + 10 * np.sin(2 * np.pi * k / n_frames)

        for ax in (ax1, ax2, ax3):
            ax.cla()
            ax.set_xlim(-2.8, 2.8)
            ax.set_ylim(-2.8, 2.8)
            ax.set_zlim(-2.2, 2.2)
            ax.axis('off')
            ax.view_init(elev=elev, azim=azim)

        # Panel 1: C = 1 (Ring)
        ax1.plot(2.0 * np.cos(rc_th), 2.0 * np.sin(rc_th), np.zeros_like(rc_th), color=CORAL, lw=3.0)
        ax1.scatter(rx1, ry1, rz1, color=BLUE, s=65, edgecolors=INK, lw=1.0, depthshade=False)
        ax1.set_title("C = 1 : Ring (1-Torus)\nd = 2  |  Error ~ 1 / n", fontsize=11, fontweight='bold', color=CORAL, pad=4)

        # Panel 2: C = 2 (Donut)
        ax2.plot_surface(X2, Y2, Z2, color=BLUE_L, alpha=0.22, edgecolor=BLUE, lw=0.4)
        # Highlight 2 orthogonal loops
        ax2.plot((R_maj + r_min * np.cos(0)) * np.cos(u), (R_maj + r_min * np.cos(0)) * np.sin(u), np.zeros_like(u), color=TEAL, lw=2.5)
        ax2.plot((R_maj + r_min * np.cos(v)) * np.cos(0), np.zeros_like(v), r_min * np.sin(v), color=CORAL, lw=2.5)
        ax2.set_title(r"$C = 2$ : 2-Torus (Donut)" + "\n" + r"$d = 4 \;\;|\;\; \mathrm{Error} \sim 1/n^{1.5}$", fontsize=11, fontweight='bold', color=BLUE, pad=4)

        # Panel 3: C = 3 (Nested 3-Torus)
        for r_sub, col, alp in [(0.38, TEAL, 0.45), (0.72, VIOLET, 0.25), (1.05, AMBER, 0.14)]:
            Xs = (R_maj + r_sub * np.cos(V)) * np.cos(U)
            Ys = (R_maj + r_sub * np.cos(V)) * np.sin(U)
            Zs = r_sub * np.sin(V)
            ax3.plot_wireframe(Xs, Ys, Zs, color=col, alpha=alp, rstride=4, cstride=4, lw=0.8)
        ax3.set_title(r"$C = 3$ : 3-Torus (Nested)" + "\n" + r"$d = 6 \;\;|\;\; \mathrm{Error} \sim 1/n^{1.67}$", fontsize=11, fontweight='bold', color=VIOLET, pad=4)

        fig.suptitle(r"Manifold Geometry of the $C$-Torus:  $\mathrm{Error} = \tilde{\mathcal{O}}\!\left(\alpha \Delta^2 / (n^{2 - 1/C}\,\varepsilon)\right)$",
                     fontsize=13, fontweight='bold', color=INK, y=0.96)
        plt.tight_layout(rect=[0, 0.02, 1, 0.90])
        frames.append(render_frame(fig))

    plt.close(fig)
    save_movie("anim_torus_3d", frames, fps=24)

# -------------------------------------------------------------------------
# 2. ANIM_GOSSIP_MATRIX : Live Ink-Drop Diffusion & Matrix W^t (Ring vs Expander)
# -------------------------------------------------------------------------
def anim_gossip_matrix() -> None:
    print("Rendering anim_gossip_matrix...")
    n = 10
    G_ring = nx.cycle_graph(n)
    G_exp = nx.random_regular_graph(4, n, seed=7)

    def make_W(G):
        A = nx.to_numpy_array(G)
        d = int(np.max(np.sum(A, axis=1)))
        W = A / (d + 1.0)
        np.fill_diagonal(W, 1.0 - np.sum(W, axis=1))
        return W

    W_r = make_W(G_ring)
    W_e = make_W(G_exp)
    pos = nx.circular_layout(G_ring)

    T_steps = 16
    frames_per_step = 6  # smooth interpolation
    frames = []

    fig, axes = plt.subplots(2, 2, figsize=(W_IN, H_IN), dpi=DPI, facecolor=PAPER,
                             gridspec_kw={"width_ratios": [1.15, 1.0], "height_ratios": [1, 1]})

    Wr_list = [np.linalg.matrix_power(W_r, t) for t in range(T_steps + 1)]
    We_list = [np.linalg.matrix_power(W_e, t) for t in range(T_steps + 1)]

    for t in range(T_steps):
        for f in range(frames_per_step):
            a = f / frames_per_step
            Wr_cur = (1 - a) * Wr_list[t] + a * Wr_list[t + 1]
            We_cur = (1 - a) * We_list[t] + a * We_list[t + 1]

            for ax in axes.ravel():
                ax.cla()

            # Row 0: Ring
            sr = Wr_cur[0]  # signal from node 0
            nx.draw_networkx_edges(G_ring, pos, ax=axes[0, 0], edge_color=GREY_L, width=1.8)
            cols_r = [plt.cm.Blues(0.15 + 0.85 * min(1.0, val * 2.5)) for val in sr]
            nx.draw_networkx_nodes(G_ring, pos, ax=axes[0, 0], node_color=cols_r, node_size=420, edgecolors=INK, linewidths=1.2)
            lbl_r = {i: f"{sr[i]:.2f}" for i in range(n)}
            nx.draw_networkx_labels(G_ring, pos, labels=lbl_r, ax=axes[0, 0], font_size=7.5, font_weight='bold', font_color=INK)
            axes[0, 0].set_title(f"Ring (d=2, Slow Mixing) | Step t = {t + a:.1f}", fontsize=10.5, fontweight='bold', color=CORAL)
            axes[0, 0].axis('off')

            axes[0, 1].imshow(Wr_cur, cmap="Blues", vmin=0, vmax=0.45, aspect="auto")
            axes[0, 1].set_title(r"Ring Matrix $W^t$ (Concentrated on Diagonal)", fontsize=10, fontweight='bold', color=CORAL)
            axes[0, 1].set_xticks([]); axes[0, 1].set_yticks([])

            # Row 1: Expander
            se = We_cur[0]
            nx.draw_networkx_edges(G_exp, pos, ax=axes[1, 0], edge_color=GREY_L, width=1.4, alpha=0.7)
            cols_e = [plt.cm.YlGn(0.15 + 0.85 * min(1.0, val * 2.5)) for val in se]
            nx.draw_networkx_nodes(G_exp, pos, ax=axes[1, 0], node_color=cols_e, node_size=420, edgecolors=INK, linewidths=1.2)
            lbl_e = {i: f"{se[i]:.2f}" for i in range(n)}
            nx.draw_networkx_labels(G_exp, pos, labels=lbl_e, ax=axes[1, 0], font_size=7.5, font_weight='bold', font_color=INK)
            axes[1, 0].set_title(f"Expander (d=4, Fast Mixing) | Uniform 1/n = {1/n:.2f}", fontsize=10.5, fontweight='bold', color=TEAL)
            axes[1, 0].axis('off')

            axes[1, 1].imshow(We_cur, cmap="YlGn", vmin=0, vmax=0.45, aspect="auto")
            axes[1, 1].set_title(r"Expander Matrix $W^t$ (Rapidly Flattens to $1/n$)", fontsize=10, fontweight='bold', color=TEAL)
            axes[1, 1].set_xticks([]); axes[1, 1].set_yticks([])

            fig.suptitle(r"Live Ink-Drop Diffusion: Node Values & Matrix $W^t$ Evolving Together", fontsize=12.5, fontweight='bold', color=INK, y=0.98)
            plt.tight_layout(rect=[0, 0, 1, 0.94])
            frames.append(render_frame(fig))

    plt.close(fig)
    save_movie("anim_gossip_matrix", frames, fps=24)

# -------------------------------------------------------------------------
# 3. ANIM_CHEBYSHEV_RACE : Live Race Standard vs Chebyshev Acceleration
# -------------------------------------------------------------------------
def anim_chebyshev_race() -> None:
    print("Rendering anim_chebyshev_race...")
    n = 24
    G = nx.cycle_graph(n)
    A = nx.to_numpy_array(G)
    W = np.eye(n) * 0.5 + A * 0.25
    eigs = np.sort(np.abs(np.linalg.eigvals(W)))[::-1]
    lam_W = 1.0 - eigs[1]
    gamma = 2.0 * (1.0 - np.sqrt(lam_W * (1.0 - lam_W / 4.0))) / ((1.0 - lam_W / 2.0) ** 2)

    x0 = np.zeros(n); x0[0] = 1.0
    mean_x = np.mean(x0)

    T = 80
    xs_std = [x0.copy()]
    xs_cheb = [x0.copy(), W @ x0]

    for t in range(1, T + 1):
        xs_std.append(W @ xs_std[-1])
        if t >= 2:
            xs_cheb.append(gamma * (W @ xs_cheb[-1]) + (1.0 - gamma) * xs_cheb[-2])

    err_std = [np.linalg.norm(x - mean_x) for x in xs_std]
    err_cheb = [np.linalg.norm(x - mean_x) for x in xs_cheb]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(W_IN, H_IN), dpi=DPI, facecolor=PAPER, gridspec_kw={"width_ratios": [1.1, 1.2]})
    frames = []

    for t in range(1, T + 1):
        ax1.cla(); ax2.cla()
        # Left: Spatial Profile around Ring
        idx = np.arange(n)
        ax1.bar(idx - 0.18, xs_std[t], width=0.35, color=CORAL, alpha=0.8, label="Standard (Order 1)")
        ax1.bar(idx + 0.18, xs_cheb[t], width=0.35, color=TEAL, alpha=0.85, label="Chebyshev (Order 2)")
        ax1.axhline(mean_x, color=INK, ls="--", lw=1.2, label=f"Target 1/n = {mean_x:.3f}")
        ax1.set_ylim(-0.08, 0.55)
        ax1.set_xlabel("Node Index on Ring (n = 24)", fontsize=9.5)
        ax1.set_ylabel("Local Value x_v^t", fontsize=9.5)
        ax1.set_title(f"Spatial Mixing Profile at t = {t}", fontsize=11, fontweight='bold', color=INK)
        ax1.legend(loc="upper right", frameon=True, fontsize=8.5)
        ax1.grid(True, ls=":", alpha=0.4)

        # Right: Consensus Error Log Race
        ax2.plot(range(t + 1), err_std[:t + 1], color=CORAL, lw=2.8, label=r"Standard: $e^{-t\lambda_W}$")
        ax2.plot(range(t + 1), err_cheb[:t + 1], color=TEAL, lw=2.8, label=r"Chebyshev: $2e^{-t\sqrt{2\lambda_W}}$")
        ax2.scatter([t], [err_std[t]], color=CORAL, s=60, zorder=5)
        ax2.scatter([t], [err_cheb[t]], color=TEAL, s=60, zorder=5)
        ax2.set_yscale("log")
        ax2.set_xlim(0, T)
        ax2.set_ylim(1e-3, 1.5)
        ax2.set_xlabel("Communication Iterations t", fontsize=9.5)
        ax2.set_ylabel("Consensus Error ||x^t - mean||", fontsize=9.5)
        ax2.set_title(rf"Convergence Race ($\gamma = {gamma:.3f},\; \lambda_W = {lam_W:.3f}$)", fontsize=11, fontweight='bold', color=INK)
        ax2.legend(loc="lower left", frameon=True, fontsize=9)
        ax2.grid(True, which="both", ls=":", alpha=0.4)

        fig.suptitle("Why Chebyshev Wins: Momentum Reaches Consensus Faster → Fewer Leaked Messages", fontsize=12.5, fontweight='bold', color=INK, y=0.97)
        plt.tight_layout(rect=[0, 0, 1, 0.92])
        frames.append(render_frame(fig))

    # Hold last frame briefly
    frames.extend([frames[-1]] * 16)
    plt.close(fig)
    save_movie("anim_chebyshev_race", frames, fps=24)

# -------------------------------------------------------------------------
# 4. ANIM_ERDOS_RENYI : Dynamic Graph Rewiring in D-SGD Rounds
# -------------------------------------------------------------------------
def anim_erdos_renyi() -> None:
    print("Rendering anim_erdos_renyi...")
    n = 12
    pos = nx.circular_layout(nx.cycle_graph(n))
    rng = np.random.default_rng(42)

    n_rounds = 12
    hold_frames = 10
    cum_leak = np.zeros(n)
    cum_leak_static = np.zeros(n)

    # Static neighbors of node 0
    static_G = nx.erdos_renyi_graph(n, 0.30, seed=42)
    static_neigh = set(static_G.neighbors(0))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(W_IN, H_IN), dpi=DPI, facecolor=PAPER, gridspec_kw={"width_ratios": [1.1, 1.2]})
    frames = []

    for r in range(1, n_rounds + 1):
        G_t = nx.erdos_renyi_graph(n, 0.30, seed=100 + r)
        neigh_0 = set(G_t.neighbors(0))

        for v in range(1, n):
            cum_leak[v] += 1.0 if v in neigh_0 else 0.08
            cum_leak_static[v] += 1.0 if v in static_neigh else 0.08

        ax1.cla(); ax2.cla()
        # Left: Dynamic Graph at Round r
        edge_cols = [CORAL if (u == 0 or v == 0) else GREY_L for u, v in G_t.edges()]
        edge_w = [2.8 if (u == 0 or v == 0) else 1.2 for u, v in G_t.edges()]
        node_cols = [BLUE if v == 0 else (CORAL if v in neigh_0 else TEAL) for v in range(n)]
        nx.draw_networkx_edges(G_t, pos, ax=ax1, edge_color=edge_cols, width=edge_w, alpha=0.85)
        nx.draw_networkx_nodes(G_t, pos, ax=ax1, node_color=node_cols, node_size=480, edgecolors=INK, linewidths=1.5)
        lbls = {v: ("u" if v == 0 else str(v)) for v in range(n)}
        nx.draw_networkx_labels(G_t, pos, labels=lbls, ax=ax1, font_size=9, font_weight='bold', font_color="white")
        ax1.set_title(rf"Dynamic Erdős-Rényi Graph $G_{{{r}}} \sim \mathcal{{G}}(n, q)$" + "\nRed = Direct Neighbors (Prob q) | Teal = Amplified (1 - q)", fontsize=10, fontweight='bold', color=INK)
        ax1.axis('off')

        # Right: Cumulative Privacy Loss across nodes v = 1..11
        nodes_x = np.arange(1, n)
        ax2.bar(nodes_x - 0.18, cum_leak_static[1:] / r, width=0.35, color=CORAL, alpha=0.65, label="Static Graph (Neighbors exposed 100%)")
        ax2.bar(nodes_x + 0.18, cum_leak[1:] / r, width=0.35, color=BLUE, alpha=0.9, label="Dynamic Erdős–Rényi (Smoothed!)")
        ax2.axhline(1.0, color=CORAL, ls=":", lw=1.2)
        ax2.set_ylim(0, 1.15)
        ax2.set_xticks(nodes_x)
        ax2.set_xlabel("Observer Node v", fontsize=9.5)
        ax2.set_ylabel("Mean Privacy Loss / Round (Normalized to LDP=1)", fontsize=9.5)
        ax2.set_title(f"Average Leakage After {r} D-SGD Rounds", fontsize=10.5, fontweight='bold', color=INK)
        ax2.legend(loc="upper right", frameon=True, fontsize=8.5)
        ax2.grid(axis='y', ls=":", alpha=0.4)

        fig.suptitle("Breaking the Static Neighbor Vulnerability via Time-Varying Erdős–Rényi Graphs", fontsize=12.5, fontweight='bold', color=INK, y=0.97)
        plt.tight_layout(rect=[0, 0, 1, 0.92])
        fr = render_frame(fig)
        frames.extend([fr] * hold_frames)

    plt.close(fig)
    save_movie("anim_erdos_renyi", frames, fps=24)

if __name__ == "__main__":
    anim_torus_3d()
    anim_gossip_matrix()
    anim_chebyshev_race()
    anim_erdos_renyi()
    print("All 4 MP4 looping animations rendered successfully!")
