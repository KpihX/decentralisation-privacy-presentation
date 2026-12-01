"""Progressive multi-layer 3B1B-style visual figures for the Muffliato PPTX (7+5 Cinematic Edition).
- Full-canvas 'build' layers: 9.16 x 4.02 in @ 200 DPI
- Right-panel 'video_build' layers: 3.50 x 4.04 in @ 200 DPI (paired with live 16:9 MP4 on the left!)
- 100% real LaTeX mathtext ($...$) everywhere: ZERO raw underscores or carets.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import *  # noqa: E402, F403

FIG_W, FIG_H = 9.16, 4.02
SIDE_W, SIDE_H = 3.50, 4.04


def save_fig(fig, name: str):
    fig.savefig(FIGS / f"{name}.png", dpi=200, facecolor=PAPER)
    plt.close(fig)


def draw_card(ax, y0: float, h: float, fc: str, ec: str, lw: float = 1.5):
    ax.add_patch(mpatches.FancyBboxPatch((0.22, y0), 9.56, h,
                                         boxstyle="round,pad=0.14", fc=fc, ec=ec, lw=lw))


def build_s04_pndp():
    n_vals = np.logspace(1, 4, 200)
    err_central = 1.0 / (n_vals ** 2)
    err_ldp = 1.0 / n_vals
    err_muff = 2.4 / (n_vals ** 2)

    G = nx.cycle_graph(6)
    pos = nx.circular_layout(G)

    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        ax1 = fig.add_axes([0.075, 0.14, 0.41, 0.75])
        ax1.plot(n_vals, err_central, color=TEAL, lw=2.8, label=r"Central DP: $\sim 1/n^2$")
        ax1.fill_between(n_vals, err_central * 0.45, err_central, color=TEAL, alpha=0.08)
        ax1.plot(n_vals, err_ldp, color=CORAL, lw=2.8, label=r"Local DP: $\sim 1/n$")
        ax1.annotate("", xy=(1000, 1e-6), xytext=(1000, 1e-3),
                     arrowprops=dict(arrowstyle="<->", color=INK, lw=1.8))
        ax1.text(1220, 3.2e-5, r"Factor $n$" + "\nchasm!", fontsize=8.6, fontweight="bold",
                 color=CORAL, ha="left", va="center")
        if step >= 2:
            ax1.plot(n_vals, err_muff, color=BLUE, lw=2.4, ls="--",
                     label=r"Muffliato Goal: $\tilde{\mathcal{O}}(1/n^2)$")
        ax1.set_xscale("log")
        ax1.set_yscale("log")
        ax1.set_xlim(10, 1e4)
        ax1.set_ylim(5e-9, 0.25)
        ax1.set_xlabel(r"Number of Users $n$", fontsize=9.5, fontweight="bold", color=INK)
        ax1.set_ylabel("Mean Squared Error (log)", fontsize=9.5, fontweight="bold", color=INK)
        ax1.set_title("Privacy-Utility Chasm (Central vs. Local)", fontsize=10.0, fontweight="bold", color=INK, pad=8)
        ax1.grid(True, which="both", ls=":", alpha=0.4)
        ax1.legend(loc="lower left", frameon=True, facecolor=PAPER, edgecolor=GREY_P, fontsize=8.2)

        if step == 1:
            ax2 = fig.add_axes([0.52, 0.08, 0.46, 0.80])
            ax2.axis("off")
            ax2.set_xlim(-0.18, 10.18)
            ax2.set_ylim(-0.18, 10.18)
            ax2.add_patch(mpatches.FancyBboxPatch((0.15, 5.45), 9.70, 4.30,
                                                  boxstyle="round,pad=0.14", fc="#FFF8F0", ec=AMBER, lw=1.6))
            ax2.text(5.0, 9.00, "Act II (AISTATS 2022): Uniform Network DP",
                     ha="center", va="center", fontsize=9.6, fontweight="bold", color=AMBER)
            ax2.text(5.0, 7.60, r"Same $(\varepsilon, \delta)$ for ALL pairs $(u, v)$",
                     ha="center", va="center", fontsize=9.8, fontweight="bold", color=INK)
            ax2.text(5.0, 6.25, "1 sequential token · Ring or Clique only",
                     ha="center", va="center", fontsize=8.8, color=GREY)

            ax2.add_patch(mpatches.FancyBboxPatch((0.15, 0.35), 9.70, 4.30,
                                                  boxstyle="round,pad=0.14", fc="#FFF5F5", ec=CORAL, lw=1.6))
            ax2.text(5.0, 3.90, "Why Uniform Bound Breaks on Arbitrary Graphs",
                     ha="center", va="center", fontsize=9.5, fontweight="bold", color=CORAL)
            ax2.text(5.0, 2.40,
                     "On sparse parallel gossip graphs:\ndirect neighbors see raw messages,\nwhile distant nodes are strongly protected!",
                     ha="center", va="center", fontsize=8.8, color=INK, linespacing=1.42)
        else:
            y_top = 0.43 if step == 3 else 0.10
            h_top = 0.49 if step == 3 else 0.78
            ax2 = fig.add_axes([0.52, y_top, 0.46, h_top])
            nx.draw_networkx_edges(G, pos, ax=ax2, edge_color=GREY_P, width=1.8)
            nx.draw_networkx_edges(G, pos, edgelist=[(2, 3), (3, 4)], ax=ax2, edge_color=TEAL, width=3.8)
            cols = [BLUE if i == 0 else (CORAL if i == 3 else (TEAL if i in (2, 4) else GREY_P)) for i in range(6)]
            nx.draw_networkx_nodes(G, pos, ax=ax2, node_color=cols, edgecolors=INK, linewidths=1.7, node_size=590)
            lbl2 = {0: r"$u$", 3: r"$v$", 2: r"$w_1$", 4: r"$w_2$", 1: "·", 5: "·"}
            nx.draw_networkx_labels(G, pos, labels=lbl2, ax=ax2, font_size=9.5, font_weight="bold", font_color="white")
            for t_obj in ax2.texts:
                if t_obj.get_text() == "·":
                    t_obj.set_color(INK)
            ax2.text(pos[0][0] + 0.25, pos[0][1], r"Distant $u$" + "\n(amplified)",
                     ha="left", va="center", fontsize=8.5, fontweight="bold", color=BLUE)
            ax2.text(pos[3][0] - 0.25, pos[3][1], r"Observer $v$" + "\n" + r"(View $\mathcal{O}_v$)",
                     ha="right", va="center", fontsize=8.5, fontweight="bold", color=CORAL)
            ax2.set_title(r"Distance-Aware View $\mathcal{O}_v$ (Close vs. Distant Nodes)",
                          fontsize=9.4, fontweight="bold", color=TEAL, pad=4)
            ax2.set_xlim(-2.02, 2.02)
            ax2.set_ylim(-1.35, 1.35)
            ax2.axis("off")

            if step >= 3:
                ax3 = fig.add_axes([0.515, 0.03, 0.47, 0.36])
                ax3.axis("off")
                ax3.set_xlim(-0.18, 10.18)
                ax3.set_ylim(-0.18, 5.18)
                ax3.add_patch(mpatches.FancyBboxPatch((0.12, 0.20), 9.76, 4.60,
                                                      boxstyle="round,pad=0.12", fc=BLUE_P, ec=BLUE, lw=1.6))
                ax3.text(5.0, 4.05, "Def. 5 · Pairwise Network Rényi DP (PNDP)",
                         ha="center", va="center", fontsize=9.3, fontweight="bold", color=BLUE_D)
                ax3.text(5.0, 2.65,
                         r"$D_\alpha\!\left(\mathcal{O}_v(\mathcal{A}(D)) \;\|\; \mathcal{O}_v(\mathcal{A}(D'))\right) \;\leq\; \varepsilon_{u \to v}(\alpha)$",
                         ha="center", va="center", fontsize=10.6, fontweight="bold", color=INK)
                ax3.text(5.0, 1.05,
                         r"Mean $\bar{\varepsilon}_v = \frac{1}{n-1}\sum_{u\ne v}\varepsilon_{u\to v}$   |   Optimal $\alpha > 1 \to (\varepsilon,\delta)$-DP (Annex A5)",
                         ha="center", va="center", fontsize=7.9, color=GREY)

        save_fig(fig, f"s04_pndp_{step}")


def build_s05_video_cards():
    for step in (1, 2, 3):
        fig = plt.figure(figsize=(SIDE_W, SIDE_H), facecolor=PAPER)
        ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
        ax.axis("off")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        draw_card(ax, 7.25, 2.40, WASH, BLUE, lw=1.5)
        ax.text(5.0, 9.15, "1. Muffliato Gossip Protocol", ha="center", va="center",
                fontsize=9.3, fontweight="bold", color=BLUE_D)
        ax.text(5.0, 8.35, r"$x^0 = x + \eta, \quad x^{t+1} = W x^t$", ha="center", va="center",
                fontsize=10.2, fontweight="bold", color=INK)
        ax.text(5.0, 7.62, r"Secret dilutes as $W^t \to \frac{1}{n}\mathbf{1}\mathbf{1}^\top$",
                ha="center", va="center", fontsize=8.3, color=GREY)
        if step >= 2:
            draw_card(ax, 3.25, 3.55, "#FFFFFF", BLUE_D, lw=1.6)
            ax.text(5.0, 6.32, "2. Theorem 1 · Spectral SNR (Eq. 6)", ha="center", va="center",
                    fontsize=9.1, fontweight="bold", color=BLUE_D)
            ax.text(5.0, 5.05,
                    r"$\varepsilon_{u \to v}^T = \frac{\alpha\Delta^2}{2\sigma^2} \sum_{w, t} \frac{(W_{0:t})_{u,w}^2}{\|(W_{0:t})_w\|_2^2}$",
                    ha="center", va="center", fontsize=11.0, fontweight="bold", color=INK)
            ax.text(5.0, 3.82,
                    r"Numerator: $u$'s diluted signal" + "\n" + r"Denominator: all relays' noise variance",
                    ha="center", va="center", fontsize=8.1, color=GREY, linespacing=1.35)
        if step >= 3:
            draw_card(ax, 0.35, 2.45, "#E6F5F3", TEAL, lw=1.8)
            ax.text(5.0, 2.32, "3. Mean Privacy Loss (Eq. 7)", ha="center", va="center",
                    fontsize=9.2, fontweight="bold", color=TEAL)
            ax.text(5.0, 1.48, r"$\bar{\varepsilon}_v \;=\; \frac{\alpha \Delta^2 T_v}{2 n \sigma^2}$",
                    ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK)
            ax.text(5.0, 0.68, r"Factor $n / T_v$ gain over LDP (when $T_v = o(n)$)!",
                    ha="center", va="center", fontsize=8.2, fontweight="bold", color=TEAL)
        save_fig(fig, f"s05_vb_{step}")


def build_s06_video_cards():
    for step in (1, 2, 3):
        fig = plt.figure(figsize=(SIDE_W, SIDE_H), facecolor=PAPER)
        ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
        ax.axis("off")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        draw_card(ax, 7.05, 2.60, "#FFF5F5", CORAL, lw=1.5)
        ax.text(5.0, 9.15, "1. Why Standard Gossip Lags", ha="center", va="center",
                fontsize=9.2, fontweight="bold", color=CORAL)
        ax.text(5.0, 8.32, r"Spectral gap $\lambda_W = 1 - |\lambda_2|$", ha="center", va="center",
                fontsize=9.6, fontweight="bold", color=INK)
        ax.text(5.0, 7.52, r"Error $\sim e^{-t\lambda_W}$,  $t_{\mathrm{rel}} = 1/\lambda_W$" + "\n" + r"(Ring: $\mathcal{O}(n^2)$ vs. Expander: $\mathcal{O}(1)$)",
                ha="center", va="center", fontsize=8.0, color=GREY, linespacing=1.3)
        if step >= 2:
            draw_card(ax, 3.45, 3.15, "#F3EFFA", VIOLET, lw=1.6)
            ax.text(5.0, 6.12, "2. Order-2 Chebyshev (Algo 1)", ha="center", va="center",
                    fontsize=9.2, fontweight="bold", color=VIOLET)
            ax.text(5.0, 5.15, r"$x^{t+1} = \gamma W x^t + (1 - \gamma) x^{t-1}$",
                    ha="center", va="center", fontsize=9.8, fontweight="bold", color=INK)
            ax.text(5.0, 4.10, r"Critical damping $\gamma(\lambda_W) \in (1, 2)$" + "\n" + "Deterministic post-processing → same privacy!",
                    ha="center", va="center", fontsize=7.9, fontweight="bold", color=TEAL, linespacing=1.35)
        if step >= 3:
            draw_card(ax, 0.35, 2.65, "#E6F5F3", TEAL, lw=1.8)
            ax.text(5.0, 2.50, "3. Theorem 2 · Quadratic Speedup", ha="center", va="center",
                    fontsize=9.2, fontweight="bold", color=TEAL)
            ax.text(5.0, 1.62, r"$T^{\mathrm{stop}} \;=\; \tilde{\mathcal{O}}\!\left(1 / \sqrt{\lambda_W}\right)$",
                    ha="center", va="center", fontsize=11.0, fontweight="bold", color=INK)
            ax.text(5.0, 0.78, r"Ring: $\mathcal{O}(n^2) \to \mathcal{O}(n)$  |  Proof: Annex A2",
                    ha="center", va="center", fontsize=8.1, fontweight="bold", color=BLUE_D)
        save_fig(fig, f"s06_vb_{step}")


def build_s07_video_cards():
    for step in (1, 2, 3):
        fig = plt.figure(figsize=(SIDE_W, SIDE_H), facecolor=PAPER)
        ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
        ax.axis("off")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        draw_card(ax, 6.85, 2.80, WASH, BLUE, lw=1.5)
        ax.text(5.0, 9.15, "1. Four Topology Families", ha="center", va="center",
                fontsize=9.2, fontweight="bold", color=BLUE_D)
        ax.text(5.0, 8.18, r"Ring ($C=1$): $d=2 \;\Rightarrow\; 1/n$ (LDP)" + "\n" + r"2-Torus ($C=2$): $d=4 \;\Rightarrow\; 1/n^{1.5}$" + "\n" + r"Clique: $d=n-1$ (unscalable)",
                ha="center", va="center", fontsize=8.2, color=INK, linespacing=1.42)
        if step >= 2:
            draw_card(ax, 3.10, 3.30, "#FFFFFF", GREY_L, lw=1.4)
            ax.text(5.0, 5.95, "2. Table 1 · Error Scaling", ha="center", va="center",
                    fontsize=9.1, fontweight="bold", color=INK)
            rows = [
                ("Ring (C=1)", r"$1/n$", r"$1/n$*", CORAL),
                (r"$C$-Torus", r"$1/n^{2-1/C}$", r"$1/n^{2-2/C}$", AMBER),
                ("Clique", r"$1/n$", r"$1/n^2$ ($d=n$)", GREY),
                ("Expander", r"$1/n^2$", r"$1/n^2$", TEAL),
            ]
            ax.text(2.1, 5.32, "Graph", ha="center", fontsize=7.6, fontweight="bold", color=BLUE_D)
            ax.text(5.3, 5.32, "Algo 1", ha="center", fontsize=7.6, fontweight="bold", color=BLUE_D)
            ax.text(8.1, 5.32, "Algo 2", ha="center", fontsize=7.6, fontweight="bold", color=BLUE_D)
            ax.plot([0.5, 9.5], [5.08, 5.08], color=GREY_P, lw=1.0)
            for idx, (g, a1, a2, col) in enumerate(rows):
                yy = 4.65 - idx * 0.45
                if idx == 3:
                    ax.add_patch(mpatches.Rectangle((0.45, yy - 0.19), 9.1, 0.38, fc="#E6F5F3", ec="none"))
                ax.text(2.1, yy, g, ha="center", va="center", fontsize=7.8, fontweight="bold", color=col)
                ax.text(5.3, yy, a1, ha="center", va="center", fontsize=7.8, fontweight="bold" if idx == 3 else "normal", color=col if idx == 3 else INK)
                ax.text(8.1, yy, a2, ha="center", va="center", fontsize=7.8, fontweight="bold" if idx == 3 else "normal", color=col if idx == 3 else INK)
        if step >= 3:
            draw_card(ax, 0.35, 2.30, "#E6F5F3", TEAL, lw=1.8)
            ax.text(5.0, 2.15, "3. Sweet Spot: Expanders!", ha="center", va="center",
                    fontsize=9.4, fontweight="bold", color=TEAL)
            ax.text(5.0, 1.35, r"Hypercube / Exp. Graph: $d = \mathcal{O}(\log n)$", ha="center", va="center",
                    fontsize=8.5, fontweight="bold", color=INK)
            ax.text(5.0, 0.70, r"Matches Central DP ($1/n^2$)!  (Full plot: Annex A3)",
                    ha="center", va="center", fontsize=8.0, fontweight="bold", color=BLUE_D)
        save_fig(fig, f"s07_vb_{step}")


def build_s08_video_cards():
    for step in (1, 2):
        fig = plt.figure(figsize=(SIDE_W, SIDE_H), facecolor=PAPER)
        ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
        ax.axis("off")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        draw_card(ax, 5.55, 4.10, "#FFF5F5", CORAL, lw=1.6)
        ax.text(5.0, 9.05, "1. One Remaining Weakness", ha="center", va="center",
                fontsize=9.5, fontweight="bold", color=CORAL)
        ax.text(5.0, 7.80, "On ANY static graph\n(even an Expander):",
                ha="center", va="center", fontsize=9.0, fontweight="bold", color=INK, linespacing=1.35)
        ax.text(5.0, 6.35, "Direct neighbors observe\nyour messages at 100% of rounds\n→ Red spikes = LDP floor!",
                ha="center", va="center", fontsize=8.3, color=GREY, linespacing=1.40)
        if step >= 2:
            draw_card(ax, 0.45, 4.55, "#E6F5F3", TEAL, lw=1.8)
            ax.text(5.0, 4.40, "2. Theorem 4 · Dynamic Fix", ha="center", va="center",
                    fontsize=9.5, fontweight="bold", color=TEAL)
            ax.text(5.0, 3.45, r"Resample $G_t \sim \mathcal{G}(n, q)$ per round",
                    ha="center", va="center", fontsize=9.0, fontweight="bold", color=INK)
            ax.text(5.0, 2.55, r"Shared seed,  $q = \frac{c\ln n}{n}$  (no server!)",
                    ha="center", va="center", fontsize=8.8, fontweight="bold", color=BLUE_D)
            ax.text(5.0, 1.25,
                    r"• Prob $q \ll 1$: direct neighbor (LDP)" + "\n" + r"• Prob $1 - q$: Expander (Central DP)" + "\n" + "→ Uniform blue bars across network!",
                    ha="center", va="center", fontsize=8.1, color=INK, linespacing=1.42)
        save_fig(fig, f"s08_vb_{step}")


def build_s09_exp_syn():
    img_1a = mpimg.imread(ROOT / "assets/paper_figs/code_fig1a.png")
    G_hc = nx.hypercube_graph(4)
    pos_hc = {nd: np.array([nd[0] * 2 + nd[2] * 0.75 - nd[3] * 0.38,
                            nd[1] * 2 + nd[2] * 0.75 + nd[3] * 0.38]) for nd in G_hc.nodes()}
    G_er = nx.gnp_random_graph(20, 0.24, seed=7)
    pos_er = nx.spring_layout(G_er, seed=7)
    rng = np.random.default_rng(42)
    pos_geo = {i: (rng.random(), rng.random()) for i in range(40)}
    G_geo = nx.random_geometric_graph(40, 0.28, pos=pos_geo)
    G_grd = nx.grid_2d_graph(5, 5)
    pos_grd = {nd: (nd[0], nd[1]) for nd in G_grd.nodes()}
    mini_boxes = [
        (0.02, 0.51, 0.22, 0.43, "Exponential (Hypercube)", CORAL, G_hc, pos_hc, 50, 1.0),
        (0.26, 0.51, 0.22, 0.43, r"Erdős-Rényi $\mathcal{G}(n, q)$", VIOLET, G_er, pos_er, 46, 0.85),
        (0.02, 0.04, 0.22, 0.43, r"Random Geometric ($r$)", AMBER, G_geo, pos_geo, 28, 0.75),
        (0.26, 0.04, 0.22, 0.43, "2D Grid (Lattice)", BLUE, G_grd, pos_grd, 38, 1.0),
    ]
    for step in (1, 2):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        for x0, y0, w, h, title, col, Gx, posx, nsz, ew in mini_boxes:
            axf = fig.add_axes([x0, y0, w, h])
            axf.axis("off")
            axf.add_patch(mpatches.FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0,rounding_size=0.05",
                                                  fc="#FFFFFF", ec=GREY_P, lw=1.2, transform=axf.transAxes))
            axf.text(0.5, 0.90, title, ha="center", va="center", fontsize=8.0, fontweight="bold",
                     color=col, transform=axf.transAxes)
            axg = fig.add_axes([x0 + 0.015, y0 + 0.025, w - 0.03, h - 0.095])
            nx.draw_networkx_edges(Gx, posx, ax=axg, edge_color=col, width=ew, alpha=0.55)
            nx.draw_networkx_nodes(Gx, posx, ax=axg, node_color=col, edgecolors=INK, linewidths=0.6, node_size=nsz)
            axg.axis("off")
        axr = fig.add_axes([0.50, 0.03, 0.48, 0.94])
        axr.axis("off")
        if step >= 2:
            axr.imshow(img_1a)
        else:
            axr.text(0.5, 0.5, "Next: Fig. 1(a) Privacy Loss vs. Distance\n" + r"Reproduced live from muffliato.py ($n = 1024$)",
                     ha="center", va="center", fontsize=10.5, fontweight="bold", color=GREY_L,
                     transform=axr.transAxes)
        save_fig(fig, f"s09_exp_syn_{step}")


def build_s10_exp_real():
    img_1b = mpimg.imread(ROOT / "assets/paper_figs/code_fig1b.png")
    img_1c = mpimg.imread(ROOT / "assets/paper_figs/code_fig1c.png")
    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        ax1 = fig.add_axes([0.015, 0.04, 0.46, 0.92])
        ax1.axis("off")
        ax1.imshow(img_1b)
        if step >= 2:
            ax_b = fig.add_axes([0.495, 0.77, 0.49, 0.19])
            ax_b.axis("off")
            ax_b.set_xlim(-0.18, 10.18)
            ax_b.set_ylim(-0.18, 3.18)
            ax_b.add_patch(mpatches.FancyBboxPatch((0.08, 0.15), 9.84, 2.70,
                                                   boxstyle="round,pad=0.08", fc="#F3EFFA", ec=VIOLET, lw=1.5))
            ax_b.text(5.0, 2.15, r"Muffliato-SGD (Algo 3 · Thm 5-6): 1 Local Noisy SGD + $K$ Chebyshev",
                      ha="center", va="center", fontsize=8.2, fontweight="bold", color=VIOLET)
            ax_b.text(5.0, 0.88,
                      r"Excess Risk $\leq \tilde{\mathcal{O}}\!\left(\frac{\alpha D \Delta_\phi^2 d}{\mu n^2 \varepsilon \sqrt{\lambda_W}} + \frac{\bar{\rho}^2}{n L}\right)$  (Proof: Annex A4)",
                      ha="center", va="center", fontsize=8.4, fontweight="bold", color=INK)
        ax2 = fig.add_axes([0.495, 0.03, 0.49, 0.73])
        ax2.axis("off")
        if step >= 3:
            ax2.imshow(img_1c)
        elif step == 2:
            ax2.text(0.5, 0.5, "Next: UCI Housing Logistic Regression\n(Reproduced live via gd.py + scikit-learn shims)",
                     ha="center", va="center", fontsize=10.0, fontweight="bold", color=GREY_L,
                     transform=ax2.transAxes)
        else:
            ax2.text(0.5, 0.55, "Next: From Averaging to Learning\nMuffliato-SGD (Algo 3) & UCI Housing",
                     ha="center", va="center", fontsize=10.5, fontweight="bold", color=GREY_L,
                     transform=ax2.transAxes)
        save_fig(fig, f"s10_exp_real_{step}")


def build_annexes():
    # A1
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
    ax1 = fig.add_axes([0.02, 0.04, 0.47, 0.92]); ax1.axis("off"); ax1.set_xlim(-0.2, 10.2); ax1.set_ylim(-0.2, 10.2)
    ax1.add_patch(mpatches.FancyBboxPatch((0.15, 0.2), 9.7, 9.6, boxstyle="round,pad=0.12", fc=WASH, ec=BLUE, lw=1.4))
    for txt, col, sz, bld, y in [
        ("Theorem 1 Proof Sketch (Appendix B)", BLUE_D, 10.0, True, 9.1),
        (r"1. Message at relay $w$, step $t$:", INK, 8.8, True, 8.0),
        (r"$x_w^t = (W_{0:t})_{u,w} x_u + \sum_{k\ne u}(W_{0:t})_{k,w}x_k + \sum_k(W_{0:t})_{k,w}\eta_k$", INK, 8.3, False, 7.0),
        (r"2. Sensitivity wrt $x_u \to x'_u$ ($\|x_u-x'_u\|\leq \Delta$):", BLUE, 8.8, True, 5.8),
        (r"$\Delta_{u,w}^t = |(W_{0:t})_{u,w}|\cdot \Delta$", INK, 9.2, False, 4.8),
        ("3. Accumulated independent Gaussian variance:", TEAL, 8.8, True, 3.65),
        (r"$\mathrm{Var}(\text{noise at } w) = \sigma^2 \|(W_{0:t})_w\|_2^2$", INK, 9.2, False, 2.7),
        ("4. Gaussian RDP + composition + post-processing:", VIOLET, 8.6, True, 1.65),
        (r"$\varepsilon_{u\to v}^T = \frac{\alpha\Delta^2}{2\sigma^2}\sum_{w,t}\frac{(W_{0:t})_{u,w}^2}{\|(W_{0:t})_w\|_2^2}$", BLUE_D, 9.3, True, 0.85),
    ]:
        ax1.text(0.45, y, txt, fontsize=sz, color=col, fontweight="bold" if bld else "normal", va="center")
    ax2 = fig.add_axes([0.51, 0.04, 0.47, 0.92]); ax2.axis("off"); ax2.set_xlim(-0.2, 10.2); ax2.set_ylim(-0.2, 10.2)
    ax2.add_patch(mpatches.FancyBboxPatch((0.15, 0.2), 9.7, 9.6, boxstyle="round,pad=0.12", fc="#F5FAF9", ec=TEAL, lw=1.4))
    for txt, col, sz, bld, y in [
        ("Corollary 1: Matrix → Random Walks", TEAL, 10.0, True, 9.1),
        ("1. Doubly-stochastic entry = walk probability:", INK, 8.8, True, 8.0),
        (r"$(W^t)_{u,w} = \mathbb{P}(X^t = w \mid X^0 = u)$", BLUE, 9.2, True, 7.0),
        ("2. Cauchy-Schwarz lower bound on noise:", INK, 8.8, True, 5.8),
        (r"$\|(W^t)_w\|_2^2 \geq \frac{1}{n}\!\left(\sum_k (W^t)_{k,w}\right)^2 = \frac{1}{n}$", TEAL, 9.2, True, 4.75),
        (r"3. Neighbor weighting collapses to $v$:", INK, 8.8, True, 3.65),
        (r"$\sum_{w\in\mathcal{N}(v)} W_{v,w}(W^t)_{u,w} = (W^{t+1})_{u,v}$", INK, 9.0, False, 2.7),
        (r"4. Pairwise leakage bound (zero for $t < \mathrm{dist}(u,v)$):", VIOLET, 8.4, True, 1.65),
        (r"$\varepsilon_{u\to v}^T \leq \frac{\alpha\Delta^2 n}{2\sigma^2} \max W_{v,w}^{-2} \sum_{t=1}^T \mathbb{P}(X^t=v|X^0=u)^2$", BLUE_D, 8.4, True, 0.85),
    ]:
        ax2.text(0.45, y, txt, fontsize=sz, color=col, fontweight="bold" if bld else "normal", va="center")
    save_fig(fig, "a01_thm1_cor1")

    # A2
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
    ax1 = fig.add_axes([0.02, 0.04, 0.47, 0.92]); ax1.axis("off"); ax1.set_xlim(-0.2, 10.2); ax1.set_ylim(-0.2, 10.2)
    ax1.add_patch(mpatches.FancyBboxPatch((0.15, 0.2), 9.7, 9.6, boxstyle="round,pad=0.12", fc="#F3EFFA", ec=VIOLET, lw=1.4))
    for txt, col, sz, bld, y in [
        (r"Chebyshev Critical Damping $\gamma(\lambda_W)$", VIOLET, 10.0, True, 9.1),
        (r"1. Minimax polynomial on $[-1+\lambda_W,\; 1-\lambda_W]$:", INK, 8.7, True, 8.0),
        (r"$P_{t+1}(\lambda) = \gamma\lambda P_t(\lambda) + (1-\gamma)P_{t-1}(\lambda),\; P_t(1)=1$", INK, 8.5, False, 7.0),
        ("2. Characteristic equation:", BLUE_D, 8.8, True, 5.8),
        (r"$r^2 - (\gamma\lambda)r - (1-\gamma) = 0$", INK, 9.5, False, 4.9),
        (r"3. Zero discriminant at $\lambda_{\max} = 1 - \lambda_W$:", TEAL, 8.8, True, 3.7),
        (r"$\gamma = 2\frac{1 - \sqrt{\lambda_W(1-\lambda_W/4)}}{(1-\lambda_W/2)^2} \in (1, 2)$", BLUE_D, 10.0, True, 2.4),
        ("4. Resulting contraction rate:", INK, 8.8, True, 1.35),
        (r"$|r| = \sqrt{\gamma - 1} \approx e^{-\sqrt{2\lambda_W}}$  (vs. $e^{-\lambda_W}$)", TEAL, 9.2, True, 0.65),
    ]:
        ax1.text(0.45, y, txt, fontsize=sz, color=col, fontweight="bold" if bld else "normal", va="center")
    ax2 = fig.add_axes([0.51, 0.04, 0.47, 0.92]); ax2.axis("off"); ax2.set_xlim(-0.2, 10.2); ax2.set_ylim(-0.2, 10.2)
    ax2.add_patch(mpatches.FancyBboxPatch((0.15, 0.2), 9.7, 9.6, boxstyle="round,pad=0.12", fc="#FFF8F0", ec=AMBER, lw=1.4))
    for txt, col, sz, bld, y in [
        (r"Algo 2 (Randomized) & $C = 1$ Paradox", CORAL, 10.0, True, 9.1),
        ("1. Asynchronous edge gossip (Theorem 3):", INK, 8.8, True, 8.0),
        (r"Pick 1 edge $\{v_t,w_t\}$ with $p_{u,v} = 2W_{u,v}/n \Rightarrow \mathbb{E}[W^{(t)}]=W$", INK, 8.3, False, 7.0),
        ("2. Trade-off vs. Algo 1:", BLUE_D, 8.8, True, 5.8),
        (r"Removes degree $d$, but loses $\sqrt{\lambda_W} \to \lambda_W$ (no Cheb.)", INK, 8.5, False, 4.9),
        (r"3. Why Table 1 $C$-Torus $n^{2-2/C} \to n^0$ at $C=1$:", CORAL, 8.7, True, 3.7),
        (r"On 1D Ring, random gossip needs $\mathcal{O}(n^3)$ steps: 0 gain!", INK, 8.5, False, 2.8),
        ("4. Physical LDP Safety Floor:", TEAL, 8.8, True, 1.75),
        (r"Initial noise $\eta_v \sim \mathcal{N}(0,\sigma^2)$ always guarantees $\sigma^2/n \sim 1/n$", TEAL, 8.5, True, 0.85),
    ]:
        ax2.text(0.45, y, txt, fontsize=sz, color=col, fontweight="bold" if bld else "normal", va="center")
    save_fig(fig, "a02_cheb_rand")

    # A3
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
    ax_t = fig.add_axes([0.02, 0.08, 0.54, 0.84]); ax_t.axis("off")
    cols = ["Topology", "Algo 1 (Sync)", "Algo 2 (Rand)"]
    rows = [
        ["Arbitrary", r"$\tilde{\mathcal{O}}(\frac{d}{n^2\sqrt{\lambda_W}})$", r"$\tilde{\mathcal{O}}(\frac{1}{n^2\lambda_W})$"],
        ["Expander", r"$\tilde{\mathcal{O}}(1/n^2)$", r"$\tilde{\mathcal{O}}(1/n^2)$"],
        [r"$C$-Torus", r"$\tilde{\mathcal{O}}(C/n^{2-1/C})$", r"$\tilde{\mathcal{O}}(1/n^{2-2/C})$"],
        ["Complete", r"$\tilde{\mathcal{O}}(1/n)$", r"$\tilde{\mathcal{O}}(1/n^2)$"],
        [r"Ring ($C=1$)", r"$\tilde{\mathcal{O}}(1/n)$", r"$\tilde{\mathcal{O}}(1/n)$*"],
    ]
    tbl = ax_t.table(cellText=rows, colLabels=cols, loc="center", cellLoc="center",
                     colColours=[BLUE_P] * 3, colWidths=[0.30, 0.35, 0.35])
    tbl.auto_set_font_size(False); tbl.set_fontsize(8.8); tbl.scale(1.0, 2.35)
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor(GREY_L)
        if r == 0: cell.set_text_props(weight="bold", color=BLUE_D)
        if r == 2: cell.set_facecolor("#E6F5F3"); cell.set_text_props(weight="bold", color=TEAL)
    ax_t.set_title(r"Table 1 (Muffliato) · Error Scaling ($\times\;\alpha\Delta^2/\varepsilon$)",
                   fontsize=9.8, fontweight="bold", color=INK, pad=6)
    ax_s = fig.add_axes([0.63, 0.16, 0.34, 0.72])
    for name, d, exp, col, dx, dy, ha in [
        ("Ring", 2, 1.0, CORAL, 2.2, 0.03, "left"),
        ("2D Torus", 4, 1.5, AMBER, 2.2, 0.0, "left"),
        ("Expanders\n(SWEET SPOT)", 10, 1.96, TEAL, 3.0, -0.08, "left"),
        ("Clique", 50, 2.0, GREY, -2.0, -0.18, "right"),
    ]:
        ax_s.scatter([d], [exp], s=210, color=col, edgecolors=INK, lw=1.3, zorder=5)
        ax_s.text(d + dx, exp + dy, name, ha=ha, va="center", fontweight="bold", fontsize=8.3, color=col)
    ax_s.axhline(2.0, color=TEAL, ls=":", alpha=0.6); ax_s.axhline(1.0, color=CORAL, ls=":", alpha=0.6)
    ax_s.set_xlim(0, 56); ax_s.set_ylim(0.82, 2.22)
    ax_s.set_xlabel(r"Node Degree $d$ (Scalability Cost)", fontsize=8.8, fontweight="bold")
    ax_s.set_ylabel(r"Amplification $\beta$ ($1/n^\beta$)", fontsize=8.8, fontweight="bold")
    ax_s.set_title(r"Sweet Spot: Large $\sqrt{\lambda_W}/d$", fontsize=9.5, fontweight="bold", color=INK, pad=6)
    ax_s.grid(True, ls=":", alpha=0.4)
    save_fig(fig, "a03_table1_sweetspot")

    # A4
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
    ax = fig.add_axes([0.02, 0.04, 0.96, 0.92]); ax.axis("off"); ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.1, 5.1)
    for x, y, w, h, fc, ec, txt in [
        (0.2, 3.75, 2.9, 1.05, BLUE_P, BLUE, "1. Local SGD Step\n" + r"$\hat{\theta}_v^t = \theta_v^t - \nu\nabla\ell_v(\theta_v^t)$"),
        (3.55, 3.75, 2.9, 1.05, "#FEF3C7", AMBER, "2. Local Gaussian Noise\n" + r"$+\, \mathcal{N}(0, \nu^2\sigma^2 I_D)$"),
        (6.9, 3.75, 2.9, 1.05, "#E6F5F3", TEAL, r"3. $K$ Chebyshev Rounds" + "\n" + r"$K = \tilde{\mathcal{O}}(1/\sqrt{\lambda_W})$"),
    ]:
        ax.add_patch(mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.07", fc=fc, ec=ec, lw=1.6))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=9.2, fontweight="bold", color=INK)
    ax.annotate("", xy=(3.50, 4.27), xytext=(3.15, 4.27), arrowprops=dict(arrowstyle="->", color=INK, lw=2.0))
    ax.annotate("", xy=(6.85, 4.27), xytext=(6.50, 4.27), arrowprops=dict(arrowstyle="->", color=INK, lw=2.0))
    ax.add_patch(mpatches.FancyBboxPatch((0.2, 0.18), 9.6, 3.30, boxstyle="round,pad=0.1", fc=WASH, ec=VIOLET, lw=1.6))
    for txt, col, sz, bld, y in [
        (r"Theorems 5-6 Proof Sketch ($\mu$-strongly convex, $L$-smooth, $\kappa = L/\mu$, drift $\zeta_v^2$, SGD noise $\rho_v^2$):", VIOLET, 9.3, True, 3.12),
        (r"1. After $T^{\mathrm{stop}} = \tilde{\mathcal{O}}(\kappa)$ outer rounds with $K = \tilde{\mathcal{O}}(1/\sqrt{\lambda_W})$ inner gossip steps, consensus error < noise:", INK, 8.9, False, 2.55),
        (r"   $\mathbb{E}[\phi(\tilde{\theta}_{\mathrm{out}}) - \phi(\theta^\star)] = \tilde{\mathcal{O}}\!\left(\frac{D\sigma^2 + \bar{\rho}^2}{\mu n T^{\mathrm{stop}}}\right) = \tilde{\mathcal{O}}\!\left(\frac{D\sigma^2}{\mu n T^{\mathrm{stop}}} + \frac{\bar{\rho}^2}{n L}\right)$   (using $\kappa = L/\mu$).", BLUE_D, 9.4, True, 1.98),
        (r"2. Enforcing mean privacy $\bar{\varepsilon}_v \leq \varepsilon$ across $T^{\mathrm{stop}}K$ rounds (Theorem 6) sets  $\sigma^2 \propto \frac{\alpha \Delta_\phi^2 T^{\mathrm{stop}} d}{n \varepsilon \sqrt{\lambda_W}}$.", TEAL, 9.1, True, 1.25),
        (r"3. Substituting $\sigma^2$ cancels $T^{\mathrm{stop}}$ and yields $n \times n = n^2$:   $\tilde{\mathcal{O}}\!\left(\frac{\alpha D \Delta_\phi^2 d}{\mu n^2 \varepsilon \sqrt{\lambda_W}} + \frac{\bar{\rho}^2}{n L}\right)$  (Central DP privacy term!)", BLUE_D, 9.5, True, 0.55),
    ]:
        ax.text(0.45, y, txt, fontsize=sz, color=col, fontweight="bold" if bld else "normal", va="center")
    save_fig(fig, "a04_dsgd_proof")

    # A5
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
    ax1 = fig.add_axes([0.02, 0.62, 0.96, 0.34]); ax1.axis("off"); ax1.set_xlim(-0.18, 10.18); ax1.set_ylim(-0.18, 4.18)
    ax1.add_patch(mpatches.FancyBboxPatch((0.08, 0.15), 9.84, 3.7, boxstyle="round,pad=0.1", fc=WASH, ec=BLUE, lw=1.5))
    ax1.text(0.35, 3.25, r"Rényi DP $\rightarrow$ $(\varepsilon, \delta)$-DP Conversion (Mironov 2017 · Markov Inequality):",
             fontsize=9.4, fontweight="bold", color=BLUE_D, va="center")
    ax1.text(0.35, 2.15,
             r"Limit $\alpha \to 1$ recovers $D_{\mathrm{KL}}(P\|Q)$ (L'Hôpital).  For $L(z)=\ln\frac{p(z)}{q(z)}$:  $\mathbb{P}(L > \varepsilon') = \mathbb{P}(e^{(\alpha-1)L} > e^{(\alpha-1)\varepsilon'}) \leq e^{(\alpha-1)(D_\alpha - \varepsilon')} = \delta$",
             fontsize=8.6, color=INK, va="center")
    ax1.text(0.35, 0.90,
             r"$\Longrightarrow\quad \varepsilon^*(\delta) \;=\; \min_{\alpha > 1}\!\left(D_\alpha + \frac{\ln(1/\delta)}{\alpha - 1}\right)$   |   Our Reproduction: figa.py (n=1024), figb.py (SNAP n=744), gd.py (UCI + shims)",
             fontsize=8.5, fontweight="bold", color=TEAL, va="center")
    ax2 = fig.add_axes([0.02, 0.03, 0.96, 0.56]); ax2.axis("off")
    cols = ["Symbol", "Meaning", "Role in Muffliato"]
    rows = [
        [r"$\alpha > 1,\; \delta$", "Rényi order & tail prob.", r"Free $\alpha$ optimized for tightest $(\varepsilon, \delta)$-DP"],
        [r"$\varepsilon_{u\to v}^T,\; \bar{\varepsilon}_v$", "Pairwise & node-mean loss", r"Distance-aware privacy under local view $\mathcal{O}_v$"],
        [r"$\lambda_W = 1 - |\lambda_2|$", r"Spectral gap of $W$", r"Mixing speed; relaxation time $t_{\mathrm{rel}} = 1/\lambda_W$"],
        [r"$\gamma(\lambda_W) \in (1,2)$", "Chebyshev momentum", r"Critical damping: $1/\lambda_W \to 1/\sqrt{\lambda_W}$ speedup"],
        [r"$q = c\ln(n)/n$", "Erdős-Rényi edge prob.", "Resampled per round to smooth neighbor leakage"],
        [r"$\mu, L, \zeta_v^2, \rho_v^2$", "Opt. & variance params", "Strong convexity, smoothness, drift & SGD noise"],
    ]
    tbl = ax2.table(cellText=rows, colLabels=cols, loc="center", cellLoc="left",
                    colColours=[BLUE_P] * 3, colWidths=[0.20, 0.28, 0.52])
    tbl.auto_set_font_size(False); tbl.set_fontsize(8.6); tbl.scale(1.0, 1.55)
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor(GREY_L)
        if r == 0: cell.set_text_props(weight="bold", color=BLUE_D)
        if c == 0 and r > 0: cell.set_text_props(weight="bold", color=INK)
    save_fig(fig, "a05_rdp_cheatsheet")


if __name__ == "__main__":
    build_s04_pndp()
    build_s05_video_cards()
    build_s06_video_cards()
    build_s07_video_cards()
    build_s08_video_cards()
    build_s09_exp_syn()
    build_s10_exp_real()
    build_annexes()
    print("ALL 19 progressive visual layers + 5 proof annex figures generated cleanly!")
