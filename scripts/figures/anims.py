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
    u = np.linspace(0, 2 * np.pi, 32)
    v = np.linspace(0, 2 * np.pi, 20)
    U, V = np.meshgrid(u, v)

    R_maj, r_min = 1.95, 0.72
    X2 = (R_maj + r_min * np.cos(V)) * np.cos(U)
    Y2 = (R_maj + r_min * np.cos(V)) * np.sin(U)
    Z2 = r_min * np.sin(V)

    # 1. Ring nodes (C=1)
    th1 = np.linspace(0, 2 * np.pi, 12, endpoint=False)
    rx1, ry1, rz1 = 2.0 * np.cos(th1), 2.0 * np.sin(th1), np.zeros_like(th1)
    rc_th = np.linspace(0, 2 * np.pi, 100)

    # 3. Complete Clique (10 nodes on 3D Fibonacci sphere)
    n_clq = 10
    golden = np.pi * (3.0 - np.sqrt(5.0))
    clq_pts = []
    for i in range(n_clq):
        y_p = 1.0 - (i / float(n_clq - 1)) * 2.0
        rad = np.sqrt(max(0.0, 1.0 - y_p * y_p))
        theta = golden * i
        clq_pts.append((1.95 * np.cos(theta) * rad, 1.95 * np.sin(theta) * rad, 1.85 * y_p))
    clq_pts = np.array(clq_pts)

    # 4a. 3D Hypercube Q3 (Cube vertices & edges)
    cube_verts = np.array([[x, y, z] for x in (-1.35, 1.35) for y in (-1.35, 1.35) for z in (-1.35, 1.35)])
    cube_edges = [(i, j) for i in range(8) for j in range(i + 1, 8)
                  if np.sum(np.abs(cube_verts[i] - cube_verts[j]) > 0.1) == 1]

    # 4b. Exponential Graph (n=16, edges i +/- 2^k)
    n_exp = 16
    exp_th = np.linspace(0, 2 * np.pi, n_exp, endpoint=False)
    exp_edges = set()
    for i in range(n_exp):
        for k_pow in (1, 2, 4, 8):
            j = (i + k_pow) % n_exp
            exp_edges.add((min(i, j), max(i, j)))
    exp_edges = sorted(exp_edges)

    import matplotlib.patches as mpatches

    fig = plt.figure(figsize=(W_IN, H_IN), dpi=DPI, facecolor=PAPER)
    # Background canvas for the bottom Expanders highlight box
    ax_bg = fig.add_axes([0.0, 0.0, 1.0, 1.0], facecolor="none")
    ax_bg.set_xlim(0, 1); ax_bg.set_ylim(0, 1); ax_bg.axis("off")

    # Top row: 3D Ring, 3D 2-Torus, 3D Complete Clique (generous headroom, no suptitle overlap)
    ax1 = fig.add_axes([0.02, 0.52, 0.30, 0.38], projection='3d', facecolor=PAPER)
    ax2 = fig.add_axes([0.35, 0.52, 0.30, 0.38], projection='3d', facecolor=PAPER)
    ax3 = fig.add_axes([0.68, 0.52, 0.30, 0.38], projection='3d', facecolor=PAPER)

    # Bottom row inside Expander box: 3D Hypercube Q3 (left) & Rotating Exponential Graph (right)
    ax4 = fig.add_axes([0.08, 0.10, 0.38, 0.30], projection='3d', facecolor="#E6F5F3")
    ax5 = fig.add_axes([0.54, 0.10, 0.38, 0.30], facecolor="#E6F5F3")

    for k in range(n_frames):
        azim = (k / n_frames) * 360.0
        elev = 26 + 9 * np.sin(2 * np.pi * k / n_frames)
        rot = (k / n_frames) * 2 * np.pi

        ax_bg.cla()
        ax_bg.set_xlim(0, 1); ax_bg.set_ylim(0, 1); ax_bg.axis("off")
        ax_bg.add_patch(mpatches.FancyBboxPatch((0.03, 0.025), 0.94, 0.46,
                                                boxstyle="round,pad=0.01,rounding_size=0.025",
                                                fc="#E6F5F3", ec=TEAL, lw=2.2))
        ax_bg.text(0.50, 0.452,
                   r"4. Expanders (SWEET SPOT):  $d = \mathcal{O}(\log n),\; \lambda_W = \Theta(1)\;\Rightarrow\;\mathrm{Central\ DP}\ (1/n^2)$",
                   ha="center", va="center", fontsize=11.0, fontweight="bold", color=TEAL)
        ax_bg.text(0.27, 0.062, r"3D Hypercube ($Q_3$, Cube) · $d = \log_2 n$",
                   ha="center", va="center", fontsize=9.8, fontweight="bold", color=BLUE_D)
        ax_bg.text(0.73, 0.062, r"Exponential Graph ($i \pm 2^k$) · $d = \mathcal{O}(\log n)$",
                   ha="center", va="center", fontsize=9.8, fontweight="bold", color=BLUE_D)

        for ax in (ax1, ax2, ax3, ax4):
            ax.cla()
            ax.set_xlim(-2.5, 2.5); ax.set_ylim(-2.5, 2.5); ax.set_zlim(-2.1, 2.1)
            ax.axis('off')
            ax.view_init(elev=elev, azim=azim)

        # Panel 1: Ring (C=1)
        ax1.plot(2.0 * np.cos(rc_th), 2.0 * np.sin(rc_th), np.zeros_like(rc_th), color=CORAL, lw=2.8)
        ax1.scatter(rx1, ry1, rz1, color=CORAL, s=55, edgecolors=INK, lw=0.9, depthshade=False)
        ax1.set_title(r"1. Ring ($C=1$)" + "\n" + r"$d=2 \;\;|\;\; \mathrm{Error} \sim 1/n$",
                      fontsize=10.5, fontweight='bold', color=CORAL, pad=4)

        # Panel 2: 2-Torus (Donut, C=2)
        ax2.plot_surface(X2, Y2, Z2, color=BLUE_L, alpha=0.24, edgecolor=BLUE, lw=0.35)
        ax2.plot((R_maj + r_min * np.cos(0)) * np.cos(u), (R_maj + r_min * np.cos(0)) * np.sin(u),
                 np.zeros_like(u), color=TEAL, lw=2.4)
        ax2.plot((R_maj + r_min * np.cos(v)) * np.cos(0), np.zeros_like(v), r_min * np.sin(v),
                 color=CORAL, lw=2.4)
        ax2.set_title(r"2. 2-Torus (Donut, $C=2$)" + "\n" + r"$d=4 \;\;|\;\; \mathrm{Error} \sim 1/n^{1.5}$",
                      fontsize=10.5, fontweight='bold', color=BLUE, pad=4)

        # Panel 3: Complete Clique
        for i in range(n_clq):
            for j in range(i + 1, n_clq):
                ax3.plot([clq_pts[i, 0], clq_pts[j, 0]],
                         [clq_pts[i, 1], clq_pts[j, 1]],
                         [clq_pts[i, 2], clq_pts[j, 2]],
                         color=GREY_L, lw=0.75, alpha=0.55)
        ax3.scatter(clq_pts[:, 0], clq_pts[:, 1], clq_pts[:, 2],
                    color=GREY, s=55, edgecolors=INK, lw=0.9, depthshade=False)
        ax3.set_title(r"3. Complete (Clique)" + "\n" + r"$d=n-1 \;\;|\;\; \lambda_W=1$ (no scale)",
                      fontsize=10.5, fontweight='bold', color=GREY, pad=4)

        # Panel 4a: 3D Hypercube Q3 (Cube)
        ax4.set_facecolor("#E6F5F3")
        ax4.view_init(elev=24 + 8 * np.sin(rot), azim=azim * 1.0 + 35)
        for i, j in cube_edges:
            ax4.plot([cube_verts[i, 0], cube_verts[j, 0]],
                     [cube_verts[i, 1], cube_verts[j, 1]],
                     [cube_verts[i, 2], cube_verts[j, 2]],
                     color=TEAL, lw=2.8, alpha=0.92)
        ax4.scatter(cube_verts[:, 0], cube_verts[:, 1], cube_verts[:, 2],
                    color=BLUE, s=80, edgecolors=INK, lw=1.1, depthshade=False)

        # Panel 4b: Rotating Exponential Graph (i +/- 2^k)
        ax5.cla()
        ax5.set_facecolor("#E6F5F3")
        ex_x = np.cos(exp_th + rot)
        ex_y = np.sin(exp_th + rot)
        for i, j in exp_edges:
            diff = min((j - i) % n_exp, (i - j) % n_exp)
            col_e = TEAL if diff == 1 else (BLUE if diff == 2 else (VIOLET if diff == 4 else CORAL))
            alp_e = 0.85 if diff == 1 else 0.55
            ax5.plot([ex_x[i], ex_x[j]], [ex_y[i], ex_y[j]], color=col_e, lw=1.25, alpha=alp_e)
        ax5.scatter(ex_x, ex_y, s=55, color=TEAL, edgecolors=INK, lw=0.9, zorder=5)
        ax5.set_xlim(-1.25, 1.25); ax5.set_ylim(-1.25, 1.25)
        ax5.set_aspect("equal"); ax5.axis("off")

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

# -------------------------------------------------------------------------
# 5. ANIM_MUFFLIATO_INTRO : Act II (3D Ring + 1 Token) -> Act III (Parallel Gossip [0,1])
# -------------------------------------------------------------------------
def anim_muffliato_intro() -> None:
    print("Rendering anim_muffliato_intro...")
    rng = np.random.default_rng(17)
    n = 14
    G_base = nx.watts_strogatz_graph(n, 4, 0.38, seed=7)
    pos = nx.spring_layout(G_base, seed=7, k=0.90, iterations=180)
    all_edges = list(G_base.edges())

    x0 = np.array([0.04, 0.96, 0.12, 0.88, 0.18, 0.82, 0.25, 0.75, 0.32, 0.68, 0.08, 0.92, 0.42, 0.58])
    rng.shuffle(x0)
    mean_val = float(np.mean(x0))

    n_rounds = 14
    states = [x0.copy()]
    active_edges_per_round = []
    cur = x0.copy()
    for r in range(n_rounds):
        k_act = max(5, int(len(all_edges) * 0.45))
        idx = rng.choice(len(all_edges), size=k_act, replace=False)
        act_edges = [all_edges[i] for i in idx]
        active_edges_per_round.append(act_edges)

        W = np.eye(n)
        deg = np.zeros(n)
        for u, v in act_edges:
            deg[u] += 1
            deg[v] += 1
        d_max = max(1.0, float(np.max(deg)))
        weight = 0.72 / (d_max + 1.0)
        for u, v in act_edges:
            W[u, v] = weight
            W[v, u] = weight
            W[u, u] -= weight
            W[v, v] -= weight
        cur = W @ cur
        states.append(cur.copy())

    # 3D Ring geometry for Act II (12 nodes + 1 moving sequential token)
    n_ring = 12
    th_r = np.linspace(0, 2 * np.pi, n_ring, endpoint=False)
    rx, ry, rz = 2.0 * np.cos(th_r), 2.0 * np.sin(th_r), np.zeros_like(th_r)
    rc_th = np.linspace(0, 2 * np.pi, 100)

    cmap = plt.cm.RdYlBu_r
    norm = plt.Normalize(0.0, 1.0)

    # Wide 2-panel bridge canvas (8.6 x 6.2 in @ 150 DPI = 1290 x 930, even dims for H.264)
    fig = plt.figure(figsize=(8.6, 6.2), dpi=150, facecolor=PAPER)
    ax_bg = fig.add_axes([0.0, 0.0, 1.0, 1.0], facecolor="none")
    ax_bg.set_xlim(0, 1); ax_bg.set_ylim(0, 1); ax_bg.axis("off")

    ax_l = fig.add_axes([0.01, 0.22, 0.38, 0.62], projection='3d', facecolor=PAPER)
    ax_r = fig.add_axes([0.46, 0.165, 0.52, 0.72], facecolor=PAPER)
    cax = fig.add_axes([0.54, 0.095, 0.36, 0.026])

    frames = []
    frames_per_round = 7
    total_seq = [("hold_start", 0, 0.0)] * 10
    for r in range(n_rounds):
        for f in range(frames_per_round):
            total_seq.append(("step", r, f / frames_per_round))
    total_seq += [("hold_end", n_rounds - 1, 1.0)] * 14
    n_tot = len(total_seq)

    for k_idx, (mode, r, a) in enumerate(total_seq):
        ax_bg.cla(); ax_l.cla(); ax_r.cla(); cax.cla()
        ax_bg.set_xlim(0, 1); ax_bg.set_ylim(0, 1); ax_bg.axis("off")

        # Center bridge arrow (Act II -> Act III)
        ax_bg.annotate("", xy=(0.455, 0.52), xytext=(0.395, 0.52),
                       arrowprops=dict(arrowstyle="->,head_width=0.45,head_length=0.45",
                                       color=BLUE, lw=3.0))
        ax_bg.text(0.425, 0.575, "Sequential\n→ Parallel", ha="center", va="bottom",
                   fontsize=8.2, fontweight="bold", color=BLUE_D)

        # Left Panel: 3D Ring + 1 Sequential Token (Act II · AISTATS 2022)
        azim = (k_idx / n_tot) * 360.0
        elev = 28 + 8 * np.sin(2 * np.pi * k_idx / n_tot)
        ax_l.set_xlim(-2.6, 2.6); ax_l.set_ylim(-2.6, 2.6); ax_l.set_zlim(-2.0, 2.0)
        ax_l.axis("off")
        ax_l.view_init(elev=elev, azim=azim)
        ax_l.plot(2.0 * np.cos(rc_th), 2.0 * np.sin(rc_th), np.zeros_like(rc_th),
                  color=GREY_L, lw=2.4)
        ax_l.scatter(rx, ry, rz, color=BLUE_P, s=55, edgecolors=GREY, lw=1.0, depthshade=False)

        # Single glowing token stepping sequentially around the ring
        tok_angle = (k_idx / n_tot) * 4.0 * np.pi  # 2 full loops
        tx, ty = 2.0 * np.cos(tok_angle), 2.0 * np.sin(tok_angle)
        ax_l.scatter([tx], [ty], [0.0], color=AMBER, s=260, alpha=0.35, depthshade=False)
        ax_l.scatter([tx], [ty], [0.0], color=CORAL, s=110, edgecolors=INK, lw=1.2, depthshade=False)
        ax_l.set_title("Act II (AISTATS 2022)\n1 Token · Ring / Clique",
                       fontsize=10.2, fontweight="bold", color=AMBER, pad=4)

        # Right Panel: Muffliato Parallel Time-Varying Gossip [0, 1]
        if mode == "hold_start":
            vals = states[0]; act_edges = []; t_disp = 0.0
        elif mode == "hold_end":
            vals = states[-1]; act_edges = []; t_disp = float(n_rounds)
        else:
            vals = (1.0 - a) * states[r] + a * states[r + 1]
            act_edges = active_edges_per_round[r]
            t_disp = r + a

        nx.draw_networkx_edges(G_base, pos, ax=ax_r, edge_color=GREY_P, width=1.1, alpha=0.45)
        if act_edges:
            nx.draw_networkx_edges(G_base, pos, edgelist=act_edges, ax=ax_r,
                                   edge_color=TEAL, width=2.6, alpha=0.85)
            px, py = [], []
            for u, v in act_edges:
                x1, y1 = pos[u]; x2, y2 = pos[v]
                px.append((1.0 - a) * x1 + a * x2); py.append((1.0 - a) * y1 + a * y2)
                px.append(a * x1 + (1.0 - a) * x2); py.append(a * y1 + (1.0 - a) * y2)
            ax_r.scatter(px, py, s=22, color=BLUE_D, zorder=6, alpha=0.9)

        node_cols = [cmap(norm(val)) for val in vals]
        nx.draw_networkx_nodes(G_base, pos, ax=ax_r, node_color=node_cols,
                               edgecolors=INK, linewidths=1.4, node_size=560)
        for i in range(n):
            xi, yi = pos[i]
            v_i = vals[i]
            txt_col = "white" if (v_i < 0.24 or v_i > 0.78) else INK
            ax_r.text(xi, yi, f"{v_i:.2f}", ha="center", va="center",
                      fontsize=7.2, fontweight="bold", color=txt_col, zorder=7)

        ax_r.axis("off")
        spread = float(np.std(vals))
        ax_r.set_title(
            f"Act III (Muffliato) · Round t = {t_disp:4.1f}\n"
            + rf"Parallel Gossip $\to\ \bar{{x}} = {mean_val:.2f}$ ($\mathrm{{std}} = {spread:.2f}$)",
            fontsize=10.2, fontweight="bold", color=BLUE_D, pad=6
        )

        sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
        sm.set_array([])
        cb = fig.colorbar(sm, cax=cax, orientation="horizontal")
        cb.set_ticks([0.0, 0.5, 1.0])
        cb.ax.tick_params(labelsize=7.8)
        cb.set_label("Node Value (0.0 → 1.0)", fontsize=8.0, fontweight="bold", color=INK)

        frames.append(render_frame(fig))

    plt.close(fig)
    save_movie("anim_muffliato_intro", frames, fps=24)


if __name__ == "__main__":
    anim_muffliato_intro()
    anim_torus_3d()
    anim_gossip_matrix()
    anim_chebyshev_race()
    anim_erdos_renyi()
    print("All 5 MP4 looping animations rendered successfully!")
