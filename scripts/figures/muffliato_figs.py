"""Progressive multi-layer 3B1B-style visual figures for the Muffliato PPTX (7+5 edition).
Every 'build' slide generates step-by-step PNG layers at exact identical canvas dimensions
(9.16 x 4.20 in @ 200 DPI) for zero-jitter OOXML on-click reveals.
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

FIG_W, FIG_H = 9.16, 4.20


def save_fig(fig, name: str):
    fig.savefig(FIGS / f"{name}.png", dpi=200, facecolor=PAPER)
    plt.close(fig)


# =========================================================================
# S04 : The Factor-n Chasm & Pairwise Network DP (3 progressive clicks)
# =========================================================================
def build_s04_pndp():
    n_vals = np.logspace(1, 4, 200)
    err_central = 1.0 / (n_vals ** 2)
    err_ldp = 1.0 / n_vals
    err_muff = 2.4 / (n_vals ** 2)

    G = nx.cycle_graph(6)
    pos = nx.circular_layout(G)

    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)

        # Left panel: Factor-n Chasm
        ax1 = fig.add_axes([0.075, 0.14, 0.41, 0.76])
        ax1.plot(n_vals, err_central, color=TEAL, lw=2.8, label=r"Central DP: $\sim 1/n^2$")
        ax1.fill_between(n_vals, err_central * 0.45, err_central, color=TEAL, alpha=0.08)
        ax1.plot(n_vals, err_ldp, color=CORAL, lw=2.8, label=r"Local DP: $\sim 1/n$")
        ax1.annotate("", xy=(1000, 1e-6), xytext=(1000, 1e-3),
                     arrowprops=dict(arrowstyle="<->", color=INK, lw=1.8))
        ax1.text(1220, 3.2e-5, "Factor n\nchasm!", fontsize=8.5, fontweight="bold",
                 color=CORAL, ha="left", va="center")

        if step >= 2:
            ax1.plot(n_vals, err_muff, color=BLUE, lw=2.4, ls="--", label=r"Muffliato Goal: $\tilde{\mathcal{O}}(1/n^2)$")

        ax1.set_xscale("log")
        ax1.set_yscale("log")
        ax1.set_xlim(10, 1e4)
        ax1.set_ylim(5e-9, 0.25)
        ax1.set_xlabel("Number of Users n", fontsize=9.5, fontweight="bold", color=INK)
        ax1.set_ylabel("Mean Squared Error (log)", fontsize=9.5, fontweight="bold", color=INK)
        ax1.set_title("Privacy-Utility Chasm (Central vs. Local)", fontsize=10.0, fontweight="bold", color=INK, pad=8)
        ax1.grid(True, which="both", ls=":", alpha=0.4)
        ax1.legend(loc="lower left", frameon=True, facecolor=PAPER, edgecolor=GREY_P, fontsize=8.2)

        # Right panel: LDP Myth -> Local View O_v -> PNDP Formalism
        if step == 1:
            ax2 = fig.add_axes([0.53, 0.10, 0.45, 0.80])
            nx.draw_networkx_edges(G, pos, ax=ax2, edge_color=GREY_L, width=2.0)
            nx.draw_networkx_nodes(G, pos, ax=ax2, node_color=BLUE_P, edgecolors=BLUE, linewidths=2.0, node_size=750)
            nx.draw_networkx_labels(G, pos, labels={i: f"u{i}" for i in range(6)}, ax=ax2,
                                    font_size=8.8, font_weight="bold", font_color=INK)
            ax2.scatter([0], [0], s=1100, color=CORAL, alpha=0.16)
            ax2.scatter([0], [0], s=500, color=CORAL)
            ax2.text(0, 0, "SPY", fontsize=8.5, fontweight="bold", color="white", ha="center", va="center")
            for u in G.nodes():
                ax2.annotate("", xy=(0, 0), xytext=pos[u],
                             arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.3, ls="--", alpha=0.75))
            ax2.set_title("Local DP Illusion: Omniscient Spy\nSees EVERY wire → noise degrades by n",
                          fontsize=9.8, fontweight="bold", color=CORAL, pad=6)
            ax2.set_xlim(-1.5, 1.5)
            ax2.set_ylim(-1.35, 1.35)
            ax2.axis("off")

        else:
            # Top-right: Network Reality (Local View O_v)
            y_top = 0.42 if step == 3 else 0.10
            h_top = 0.50 if step == 3 else 0.80
            ax2 = fig.add_axes([0.52, y_top, 0.46, h_top])
            nx.draw_networkx_edges(G, pos, ax=ax2, edge_color=GREY_P, width=1.8)
            nx.draw_networkx_edges(G, pos, edgelist=[(2, 3), (3, 4)], ax=ax2, edge_color=TEAL, width=3.8)
            cols = [BLUE if i == 0 else (CORAL if i == 3 else (TEAL if i in (2, 4) else GREY_P)) for i in range(6)]
            nx.draw_networkx_nodes(G, pos, ax=ax2, node_color=cols, edgecolors=INK, linewidths=1.7, node_size=620)
            lbl2 = {0: "u", 3: "v", 2: r"$w_1$", 4: r"$w_2$", 1: "·", 5: "·"}
            nx.draw_networkx_labels(G, pos, labels=lbl2, ax=ax2, font_size=9.2, font_weight="bold", font_color="white")
            for t_obj in ax2.texts:
                if t_obj.get_text() == "·":
                    t_obj.set_color(INK)
            ax2.text(pos[0][0] + 0.25, pos[0][1], "Source u\n(x_u + η_u)", ha="left", va="center",
                     fontsize=8.2, fontweight="bold", color=BLUE)
            ax2.text(pos[3][0] - 0.25, pos[3][1], "Observer v\n(View O_v)", ha="right", va="center",
                     fontsize=8.2, fontweight="bold", color=CORAL)
            ax2.set_title("Network Reality: Local View O_v (Direct Neighbors Only)",
                          fontsize=9.6, fontweight="bold", color=TEAL, pad=4)
            ax2.set_xlim(-1.95, 1.95)
            ax2.set_ylim(-1.35, 1.35)
            ax2.axis("off")

            if step >= 3:
                # Bottom-right: PNDP Formalism Card
                ax3 = fig.add_axes([0.52, 0.04, 0.46, 0.35])
                ax3.axis("off")
                ax3.set_xlim(0, 10)
                ax3.set_ylim(0, 5)
                ax3.add_patch(mpatches.FancyBboxPatch((0.15, 0.25), 9.7, 4.5,
                                                      boxstyle="round,pad=0.12", fc=BLUE_P, ec=BLUE, lw=1.6))
                ax3.text(5.0, 4.05, "Def. 5 · Pairwise Network Rényi DP (PNDP)",
                         ha="center", va="center", fontsize=9.4, fontweight="bold", color=BLUE_D)
                ax3.text(5.0, 2.70,
                         r"$D_\alpha\!\left(\mathcal{O}_v(\mathcal{A}(D)) \;\|\; \mathcal{O}_v(\mathcal{A}(D'))\right) \;\leq\; \varepsilon_{u \to v}(\alpha)$",
                         ha="center", va="center", fontsize=10.8, fontweight="bold", color=INK)
                ax3.text(5.0, 1.15,
                         r"Node-mean $\bar{\varepsilon}_v = \frac{1}{n-1}\sum_{u\ne v}\varepsilon_{u\to v}$   |   Optimal $\alpha > 1 \to (\varepsilon,\delta)$-DP (Annex A5)",
                         ha="center", va="center", fontsize=8.0, color=GREY)

        save_fig(fig, f"s04_pndp_{step}")


# =========================================================================
# S05 : Gossip Diffusion W^t & Theorem 1 SNR (3 progressive clicks)
# =========================================================================
def build_s05_thm1():
    # 6-node path gossip matrix W
    n = 6
    W = np.zeros((n, n))
    for i in range(n):
        nbrs = [j for j in (i - 1, i + 1) if 0 <= j < n]
        W[i, i] = 0.5
        for j in nbrs:
            W[i, j] = 0.5 / len(nbrs)

    W0 = np.eye(n)
    W3 = np.linalg.matrix_power(W, 3)
    W18 = np.linalg.matrix_power(W, 18)

    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)

        # Left column: Matrix diffusion evolution W^0 -> W^3 -> W^18
        mats = [(W0, "t = 0 (Secret localized)"), (W3, "t = 3 (Diffusing)"), (W18, "t = 18 (Mixed ≈ 1/n)")]
        for idx, (M, title) in enumerate(mats):
            y0 = 0.68 - idx * 0.31
            axm = fig.add_axes([0.04, y0, 0.24, 0.25])
            axm.imshow(M, cmap="Blues", vmin=0, vmax=0.75, aspect="auto")
            axm.set_title(title, fontsize=8.3, fontweight="bold", color=BLUE_D if idx < 2 else TEAL, pad=3)
            axm.set_xticks([])
            axm.set_yticks([])
            for r in range(n):
                for c in range(n):
                    val = M[r, c]
                    if val >= 0.08:
                        axm.text(c, r, f"{val:.2f}", ha="center", va="center", fontsize=6.2,
                                 color="white" if val > 0.42 else INK, fontweight="bold")

        # Arrow annotation between matrices and right panel
        ax_lbl = fig.add_axes([0.03, 0.01, 0.26, 0.05])
        ax_lbl.axis("off")
        ax_lbl.text(0.5, 0.5, r"Muffliato: $x^0 = x + \eta,\; x^{t+1} = W x^t$",
                    ha="center", va="center", fontsize=8.3, fontweight="bold", color=INK)

        # Right side
        if step == 1:
            # Visual intuition of 6-node path diffusion
            axr = fig.add_axes([0.33, 0.14, 0.64, 0.76])
            x_idx = np.arange(n)
            w_bar = 0.26
            axr.bar(x_idx - w_bar, W0[0], width=w_bar, color=CORAL, alpha=0.85, label="t = 0 (all signal at u=0)")
            axr.bar(x_idx, W3[0], width=w_bar, color=BLUE, alpha=0.85, label="t = 3 (partial dilution)")
            axr.bar(x_idx + w_bar, W18[0], width=w_bar, color=TEAL, alpha=0.90, label="t = 18 (uniform 1/n = 0.17)")
            axr.axhline(1 / n, color=TEAL, ls="--", lw=1.4, alpha=0.7)
            axr.set_xticks(x_idx)
            axr.set_xticklabels([f"Node {i}\n(u)" if i == 0 else (f"Node {i}\n(v)" if i == 5 else f"Node {i}") for i in range(n)],
                                fontsize=8.5, fontweight="bold")
            axr.set_ylabel("Weight of Source u's Secret", fontsize=9.2, fontweight="bold", color=INK)
            axr.set_title("Inside the Black Box: Signal Dilutes to 1/n While Noise Piles Up",
                          fontsize=10.2, fontweight="bold", color=INK, pad=8)
            axr.set_ylim(0, 1.08)
            axr.grid(True, axis="y", ls=":", alpha=0.4)
            axr.legend(loc="upper right", frameon=True, facecolor=PAPER, edgecolor=GREY_P, fontsize=8.5)

        else:
            # Top-right: Theorem 1 equation box
            ax_eq = fig.add_axes([0.32, 0.66, 0.65, 0.29])
            ax_eq.axis("off")
            ax_eq.set_xlim(0, 10)
            ax_eq.set_ylim(0, 4)
            ax_eq.add_patch(mpatches.FancyBboxPatch((0.1, 0.2), 9.8, 3.6,
                                                    boxstyle="round,pad=0.1", fc=WASH, ec=BLUE, lw=1.6))
            ax_eq.text(5.0, 3.15, "Theorem 1 (Eq. 6) · Pairwise Privacy Loss Over Arbitrary Gossip W_{0:t}",
                       ha="center", va="center", fontsize=9.3, fontweight="bold", color=BLUE_D)
            ax_eq.text(5.0, 1.45,
                       r"$\varepsilon_{u \to v}^T(\alpha) \;=\; \frac{\alpha \Delta^2}{2 \sigma^2} \sum_{w \in \mathcal{N}(v)} \sum_{t \in \mathcal{P}_{\{v,w\}}^T} \frac{(W_{0:t})_{u,w}^2}{\|(W_{0:t})_w\|_2^2}$",
                       ha="center", va="center", fontsize=12.5, fontweight="bold", color=INK)

            # Middle-right: SNR bar chart for relay w
            y_bar = 0.28 if step == 3 else 0.14
            h_bar = 0.33 if step == 3 else 0.45
            ax_snr = fig.add_axes([0.38, y_bar, 0.56, h_bar])
            col_w = W3[:, 2] ** 2
            bar_cols = [BLUE if i == 0 else AMBER for i in range(n)]
            ax_snr.bar(np.arange(n), col_w, color=bar_cols, edgecolor=INK, lw=0.8)
            ax_snr.set_xticks(np.arange(n))
            ax_snr.set_xticklabels([f"u (Signal)" if i == 0 else f"k={i}" for i in range(n)], fontsize=8.2, fontweight="bold")
            ax_snr.set_ylabel("Squared Weight", fontsize=8.5, fontweight="bold")
            ax_snr.set_title("One Term at Relay w:  Blue = u's Signal  /  All Bars = Accumulated Noise Variance",
                             fontsize=8.6, fontweight="bold", color=INK, pad=4)
            ax_snr.grid(True, axis="y", ls=":", alpha=0.35)

            if step >= 3:
                # Bottom-right: Eq. 7 Mean Privacy Loss banner
                ax_m = fig.add_axes([0.32, 0.03, 0.65, 0.19])
                ax_m.axis("off")
                ax_m.set_xlim(0, 10)
                ax_m.set_ylim(0, 3)
                ax_m.add_patch(mpatches.FancyBboxPatch((0.1, 0.15), 9.8, 2.7,
                                                       boxstyle="round,pad=0.08", fc="#E6F5F3", ec=TEAL, lw=1.8))
                ax_m.text(5.0, 1.55,
                          r"Mean Loss (Eq. 7):   $\bar{\varepsilon}_v \;=\; \frac{\alpha \Delta^2 T_v}{2 n \sigma^2}$   $\Longrightarrow$   Factor $n / T_v$ amplification over LDP!",
                          ha="center", va="center", fontsize=10.2, fontweight="bold", color=TEAL)

        save_fig(fig, f"s05_thm1_{step}")


# =========================================================================
# S07 : Spectral Gap & Order-2 Chebyshev Acceleration (3 progressive clicks)
# =========================================================================
def build_s07_cheb():
    # Real 24-node Ring simulation: standard gossip vs Chebyshev
    n = 24
    W = np.zeros((n, n))
    for i in range(n):
        W[i, i] = 0.5
        W[i, (i - 1) % n] = 0.25
        W[i, (i + 1) % n] = 0.25
    eigvals = np.sort(np.abs(np.linalg.eigvalsh(W)))
    lam2 = eigvals[-2]
    lam_w = 1.0 - lam2
    gamma = 2.0 * (1.0 - np.sqrt(lam_w * (1.0 - lam_w / 4.0))) / ((1.0 - lam_w / 2.0) ** 2)

    x0 = np.zeros(n)
    x0[0] = 1.0
    target = np.ones(n) / n
    T = 60

    err_std = []
    x = x0.copy()
    for _ in range(T):
        err_std.append(np.linalg.norm(x - target))
        x = W @ x

    err_cheb = []
    x_prev = x0.copy()
    x_curr = W @ x0
    err_cheb.append(np.linalg.norm(x_prev - target))
    for _ in range(1, T):
        err_cheb.append(np.linalg.norm(x_curr - target))
        x_next = gamma * (W @ x_curr) + (1.0 - gamma) * x_prev
        x_prev, x_curr = x_curr, x_next

    ts = np.arange(T)

    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)

        # Left panel: Spectral Gap & Relaxation Time
        ax1 = fig.add_axes([0.075, 0.14, 0.40, 0.76])
        t_curve = np.linspace(0, 40, 200)
        ax1.plot(t_curve, np.exp(-0.04 * t_curve), color=CORAL, lw=2.8, label=r"Ring: $\lambda_W = \Theta(1/n^2)$ (slow)")
        ax1.plot(t_curve, np.exp(-0.18 * t_curve), color=AMBER, lw=2.6, label=r"2D Torus: $\lambda_W = \Theta(1/n)$")
        ax1.plot(t_curve, np.exp(-0.65 * t_curve), color=TEAL, lw=2.8, label=r"Expander: $\lambda_W = \Theta(1)$ (fast!)")
        ax1.set_yscale("log")
        ax1.set_ylim(1e-4, 1.3)
        ax1.set_xlim(0, 40)
        ax1.set_xlabel("Gossip Rounds t", fontsize=9.2, fontweight="bold", color=INK)
        ax1.set_ylabel(r"Mixing Error $(1 - \lambda_W)^t$", fontsize=9.2, fontweight="bold", color=INK)
        ax1.set_title(r"Spectral Gap $\lambda_W = 1 - |\lambda_2|$ Governs Mixing",
                      fontsize=9.8, fontweight="bold", color=INK, pad=8)
        ax1.grid(True, which="both", ls=":", alpha=0.4)
        ax1.legend(loc="lower left", frameon=True, facecolor=PAPER, edgecolor=GREY_P, fontsize=8.0)

        ax1.text(28.5, 0.045, r"$t_{\mathrm{rel}} = 1 / \lambda_W$" + "\n(Corollary 1:\nrandom-walk time)",
                 fontsize=8.2, fontweight="bold", color=BLUE_D, ha="center",
                 bbox=dict(boxstyle="round,pad=0.35", fc=BLUE_P, ec=BLUE, lw=1.1))

        # Right panel: Chebyshev recursion + Convergence race
        if step >= 2:
            ax_eq = fig.add_axes([0.52, 0.62, 0.45, 0.31])
            ax_eq.axis("off")
            ax_eq.set_xlim(0, 10)
            ax_eq.set_ylim(0, 4)
            ax_eq.add_patch(mpatches.FancyBboxPatch((0.1, 0.15), 9.8, 3.7,
                                                    boxstyle="round,pad=0.1", fc="#F3EFFA", ec=VIOLET, lw=1.6))
            ax_eq.text(5.0, 3.20, "Order-2 Chebyshev Gossip (Algorithm 1)",
                       ha="center", va="center", fontsize=9.4, fontweight="bold", color=VIOLET)
            ax_eq.text(5.0, 1.95,
                       r"$x^{t+1} \;=\; \gamma\, W x^t \;+\; (1 - \gamma)\, x^{t-1}, \quad \gamma(\lambda_W) \in (1, 2)$",
                       ha="center", va="center", fontsize=10.2, fontweight="bold", color=INK)
            ax_eq.text(5.0, 0.72,
                       "Deterministic post-processing → Theorem 1 privacy preserved! (Proof: Annex A2)",
                       ha="center", va="center", fontsize=7.8, fontweight="bold", color=TEAL)

        if step >= 3:
            ax2 = fig.add_axes([0.58, 0.13, 0.38, 0.42])
            ax2.plot(ts, err_std, color=CORAL, lw=2.5, label=r"Standard: $e^{-t\lambda_W}$")
            ax2.plot(ts, err_cheb, color=TEAL, lw=2.8, label=r"Chebyshev: $2 e^{-t\sqrt{2\lambda_W}}$")
            ax2.set_yscale("log")
            ax2.set_ylim(1e-3, 1.2)
            ax2.set_xlim(0, T - 1)
            ax2.set_xlabel("Rounds t (24-Node Ring)", fontsize=8.8, fontweight="bold")
            ax2.set_ylabel("Consensus Error", fontsize=8.8, fontweight="bold")
            ax2.set_title(r"Theorem 2: $T^{\mathrm{stop}} = \tilde{\mathcal{O}}(1/\sqrt{\lambda_W})$ Speedup",
                          fontsize=9.3, fontweight="bold", color=INK, pad=4)
            ax2.grid(True, which="both", ls=":", alpha=0.4)
            ax2.legend(loc="lower left", frameon=True, facecolor=PAPER, edgecolor=GREY_P, fontsize=7.8)
            ax2.annotate(r"$\mathcal{O}(n^2) \to \mathcal{O}(n)$!", xy=(26, err_cheb[26]), xytext=(33, 0.08),
                         arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.6),
                         fontsize=8.5, fontweight="bold", color=TEAL)

        save_fig(fig, f"s07_cheb_{step}")


# =========================================================================
# S08 : Which Graphs Win? 4 Topologies, Table 1 & Dynamic Expanders (3 clicks)
# =========================================================================
def build_s08_topo():
    # Build 4 small graphs for Step 1
    G_ring = nx.cycle_graph(10)
    pos_ring = nx.circular_layout(G_ring)

    G_torus = nx.grid_2d_graph(4, 4, periodic=True)
    pos_torus = {(i, j): (i, j) for i in range(4) for j in range(4)}

    G_clique = nx.complete_graph(8)
    pos_clique = nx.circular_layout(G_clique)

    G_exp = nx.hypercube_graph(4)
    pos_exp = {nd: np.array([nd[0] * 2 + nd[2] * 0.72 - nd[3] * 0.36,
                             nd[1] * 2 + nd[2] * 0.72 + nd[3] * 0.36]) for nd in G_exp.nodes()}

    cards = [
        ("1. Ring (C=1)", CORAL, G_ring, pos_ring, "d = 2\nλ_W = Θ(1/n²)\nLDP floor (1/n)"),
        ("2. 2D Torus (C=2)", AMBER, G_torus, pos_torus, "d = 4\nλ_W = Θ(1/n)\n" + r"Algo 1: $1/n^{1.5}$"),
        ("3. Complete Clique", GREY, G_clique, pos_clique, "d = n - 1\nλ_W = 1\nDoesn't scale"),
        ("4. Expanders", TEAL, G_exp, pos_exp, "d = O(log n)\nλ_W = Θ(1)\nCentral DP (1/n²)!"),
    ]

    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)

        if step == 1:
            # Full-height 4 topology cards
            for idx, (title, col, Gx, posx, desc) in enumerate(cards):
                x0 = 0.025 + idx * 0.242
                axc = fig.add_axes([x0, 0.08, 0.225, 0.84])
                axc.axis("off")
                bg = "#E6F5F3" if idx == 3 else "#FFFFFF"
                axc.add_patch(mpatches.FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.05",
                                                      fc=bg, ec=col, lw=2.0 if idx == 3 else 1.4,
                                                      transform=axc.transAxes))
                axc.text(0.5, 0.91, title, ha="center", va="center", fontsize=9.6, fontweight="bold",
                         color=col, transform=axc.transAxes)
                axc.text(0.5, 0.16, desc, ha="center", va="center", fontsize=8.6, fontweight="bold",
                         color=INK, linespacing=1.35, transform=axc.transAxes)

                axg = fig.add_axes([x0 + 0.02, 0.35, 0.185, 0.43])
                nx.draw_networkx_edges(Gx, posx, ax=axg, edge_color=col, width=1.1, alpha=0.55)
                nx.draw_networkx_nodes(Gx, posx, ax=axg, node_color=col, edgecolors=INK, linewidths=0.7, node_size=65)
                axg.axis("off")

        else:
            # Left: Compact Table 1
            y_bot = 0.23 if step == 3 else 0.08
            h_pan = 0.72 if step == 3 else 0.84
            ax_t = fig.add_axes([0.02, y_bot, 0.54, h_pan])
            ax_t.axis("off")
            cols = ["Topology", "Algo 1 (Sync)", "Algo 2 (Rand)"]
            rows = [
                ["Arbitrary", r"$\tilde{\mathcal{O}}(\frac{d}{n^2\sqrt{\lambda_W}})$", r"$\tilde{\mathcal{O}}(\frac{1}{n^2\lambda_W})$"],
                ["Expander", r"$\tilde{\mathcal{O}}(1/n^2)$", r"$\tilde{\mathcal{O}}(1/n^2)$"],
                ["2D Torus", r"$\tilde{\mathcal{O}}(1/n^{1.5})$", r"$\tilde{\mathcal{O}}(1/n)$"],
                ["Complete", r"$\tilde{\mathcal{O}}(1/n)$", r"$\tilde{\mathcal{O}}(1/n^2)$"],
                ["Ring (C=1)", r"$\tilde{\mathcal{O}}(1/n)$", r"$\tilde{\mathcal{O}}(1/n)$*"],
            ]
            tbl = ax_t.table(cellText=rows, colLabels=cols, loc="center", cellLoc="center",
                             colColours=[BLUE_P] * 3, colWidths=[0.30, 0.35, 0.35])
            tbl.auto_set_font_size(False)
            tbl.set_fontsize(8.8)
            tbl.scale(1.0, 2.05 if step == 3 else 2.35)
            for (r, c), cell in tbl.get_celld().items():
                cell.set_edgecolor(GREY_L)
                if r == 0:
                    cell.set_text_props(weight="bold", color=BLUE_D)
                if r == 2:
                    cell.set_facecolor("#E6F5F3")
                    cell.set_text_props(weight="bold", color=TEAL)
            ax_t.set_title("Table 1 · Error Scaling (× αΔ²/ε)", fontsize=9.8, fontweight="bold", color=INK, pad=4)

            # Right: Sweet Spot Scatter
            ax_s = fig.add_axes([0.63, y_bot + 0.14 if step == 3 else y_bot + 0.08, 0.35, h_pan - (0.20 if step == 3 else 0.14)])
            topos = [
                ("Ring", 2, 1.0, CORAL, 2.2, 0.03, "left"),
                ("2D Torus", 4, 1.5, AMBER, 2.2, 0.0, "left"),
                ("Expanders\n(SWEET SPOT)", 10, 1.96, TEAL, 3.0, -0.08, "left"),
                ("Clique", 50, 2.0, GREY, -2.0, -0.18, "right"),
            ]
            for name, d, exp, col, dx, dy, ha in topos:
                ax_s.scatter([d], [exp], s=210, color=col, edgecolors=INK, lw=1.3, zorder=5)
                ax_s.text(d + dx, exp + dy, name, ha=ha, va="center", fontweight="bold", fontsize=8.3, color=col)
            ax_s.axhline(2.0, color=TEAL, ls=":", alpha=0.6)
            ax_s.axhline(1.0, color=CORAL, ls=":", alpha=0.6)
            ax_s.set_xlim(0, 56)
            ax_s.set_ylim(0.82, 2.22)
            ax_s.set_xlabel("Degree d (Comm. Cost)", fontsize=8.8, fontweight="bold")
            ax_s.set_ylabel(r"Exponent $\beta$ ($1/n^\beta$)", fontsize=8.8, fontweight="bold")
            ax_s.set_title(r"Sweet Spot: Large $\sqrt{\lambda_W}/d$", fontsize=9.5, fontweight="bold", color=INK, pad=5)
            ax_s.grid(True, ls=":", alpha=0.4)

            if step >= 3:
                # Bottom banner: Dynamic Erdős-Rényi fix for static direct neighbors
                ax_b = fig.add_axes([0.02, 0.03, 0.96, 0.17])
                ax_b.axis("off")
                ax_b.set_xlim(-0.15, 10.15)
                ax_b.set_ylim(-0.15, 3.15)
                ax_b.add_patch(mpatches.FancyBboxPatch((0.08, 0.18), 9.84, 2.64,
                                                       boxstyle="round,pad=0.08", fc=BLUE_P, ec=BLUE, lw=1.6))
                ax_b.text(5.0, 1.95,
                          r"Theorem 4 (Fixing Static Direct Neighbors):  Resample $G_t \sim \mathcal{G}(n, q)$ via shared seed with $q = c\ln(n)/n$",
                          ha="center", va="center", fontsize=9.3, fontweight="bold", color=BLUE_D)
                ax_b.text(5.0, 0.85,
                          "Prob q → direct neighbor (LDP)   |   Prob (1-q) → distant on an Expander (Central DP)   |   Live animation in Annex A3",
                          ha="center", va="center", fontsize=8.4, fontweight="bold", color=INK)

        save_fig(fig, f"s08_topo_{step}")


# =========================================================================
# S09 : Experiments I — Synthetic Graphs Gallery + Real code_fig1a (2 clicks)
# =========================================================================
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
        (0.02, 0.51, 0.22, 0.43, "Exponential (Hypercube)", CORAL, G_hc, pos_hc, 52, 1.0),
        (0.26, 0.51, 0.22, 0.43, "Erdős-Rényi G(n, q)", VIOLET, G_er, pos_er, 48, 0.85),
        (0.02, 0.04, 0.22, 0.43, "Random Geometric (r)", AMBER, G_geo, pos_geo, 30, 0.75),
        (0.26, 0.04, 0.22, 0.43, "2D Grid (Lattice)", BLUE, G_grd, pos_grd, 40, 1.0),
    ]

    for step in (1, 2):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        for x0, y0, w, h, title, col, Gx, posx, nsz, ew in mini_boxes:
            axf = fig.add_axes([x0, y0, w, h])
            axf.axis("off")
            axf.add_patch(mpatches.FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.05",
                                                  fc="#FFFFFF", ec=GREY_P, lw=1.2, transform=axf.transAxes))
            axf.text(0.5, 0.90, title, ha="center", va="center", fontsize=8.0, fontweight="bold",
                     color=col, transform=axf.transAxes)
            axg = fig.add_axes([x0 + 0.012, y0 + 0.02, w - 0.024, h - 0.09])
            nx.draw_networkx_edges(Gx, posx, ax=axg, edge_color=col, width=ew, alpha=0.55)
            nx.draw_networkx_nodes(Gx, posx, ax=axg, node_color=col, edgecolors=INK, linewidths=0.6, node_size=nsz)
            axg.axis("off")

        axr = fig.add_axes([0.50, 0.03, 0.48, 0.94])
        axr.axis("off")
        if step >= 2:
            axr.imshow(img_1a)
        else:
            axr.text(0.5, 0.5, "Next: Fig. 1(a) Privacy Loss vs. Distance\nReproduced live from muffliato.py (n = 1024)",
                     ha="center", va="center", fontsize=10.8, fontweight="bold", color=GREY_L,
                     transform=axr.transAxes)

        save_fig(fig, f"s09_exp_syn_{step}")


# =========================================================================
# S10 : Experiments II & Muffliato-SGD (Real Facebook + UCI Housing) (2 clicks)
# =========================================================================
def build_s10_exp_real():
    img_1b = mpimg.imread(ROOT / "assets/paper_figs/code_fig1b.png")
    img_1c = mpimg.imread(ROOT / "assets/paper_figs/code_fig1c.png")

    for step in (1, 2):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)

        # Left: Facebook Ego SNAP (figb.py)
        ax1 = fig.add_axes([0.015, 0.04, 0.46, 0.92])
        ax1.axis("off")
        ax1.imshow(img_1b)

        # Right: Muffliato-SGD banner + UCI Housing (gd.py/private.py)
        if step >= 2:
            ax_b = fig.add_axes([0.495, 0.77, 0.49, 0.19])
            ax_b.axis("off")
            ax_b.set_xlim(-0.18, 10.18)
            ax_b.set_ylim(-0.15, 3.15)
            ax_b.add_patch(mpatches.FancyBboxPatch((0.08, 0.15), 9.84, 2.70,
                                                   boxstyle="round,pad=0.08", fc="#F3EFFA", ec=VIOLET, lw=1.5))
            ax_b.text(5.0, 2.15, "Muffliato-SGD (Algo 3 · Thm 5–6): 1 Local Noisy SGD + K Chebyshev",
                      ha="center", va="center", fontsize=8.3, fontweight="bold", color=VIOLET)
            ax_b.text(5.0, 0.90,
                      r"Excess Risk $\leq \tilde{\mathcal{O}}\!\left(\frac{\alpha D \Delta_\phi^2 d}{\mu n^2 \varepsilon \sqrt{\lambda_W}} + \frac{\bar{\rho}^2}{n L}\right)$  (Proof: Annex A4)",
                      ha="center", va="center", fontsize=8.5, fontweight="bold", color=INK)

            ax2 = fig.add_axes([0.495, 0.03, 0.49, 0.73])
            ax2.axis("off")
            ax2.imshow(img_1c)
        else:
            ax2 = fig.add_axes([0.495, 0.04, 0.49, 0.92])
            ax2.axis("off")
            ax2.text(0.5, 0.5, "Next: Muffliato-SGD (Algo 3) & UCI Housing\nLive reproduction via gd.py + scikit-learn shims",
                     ha="center", va="center", fontsize=10.5, fontweight="bold", color=GREY_L,
                     transform=ax2.transAxes)

        save_fig(fig, f"s10_exp_real_{step}")


# =========================================================================
# 5 COMPACT, ULTRA-HIGH-LEVEL ANNEXES (A1, A2, A4, A5; A3 is MP4 Movie)
# =========================================================================
def build_annexes():
    # A1: Theorem 1 Proof Sketch + Corollary 1 Random Walks (2-panel)
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)

    ax1 = fig.add_axes([0.02, 0.05, 0.47, 0.90])
    ax1.axis("off")
    ax1.set_xlim(-0.2, 10.2)
    ax1.set_ylim(-0.2, 10.2)
    ax1.add_patch(mpatches.FancyBboxPatch((0.15, 0.2), 9.7, 9.6, boxstyle="round,pad=0.12", fc=WASH, ec=BLUE, lw=1.4))
    t1_lines = [
        ("Theorem 1 Proof Sketch (Appendix B)", BLUE_D, 10.0, True, 9.1),
        (r"1. Message at relay $w$, step $t$:", INK, 8.8, True, 8.0),
        (r"$x_w^t = (W_{0:t})_{u,w} x_u + \sum_{k\ne u}(W_{0:t})_{k,w}x_k + \sum_k(W_{0:t})_{k,w}\eta_k$", INK, 8.4, False, 7.0),
        (r"2. Sensitivity wrt $x_u \to x'_u$ ($\|x_u-x'_u\|\leq \Delta$):", BLUE, 8.8, True, 5.8),
        (r"$\Delta_{u,w}^t = |(W_{0:t})_{u,w}|\cdot \Delta$", INK, 9.2, False, 4.8),
        (r"3. Accumulated independent Gaussian variance:", TEAL, 8.8, True, 3.65),
        (r"$\mathrm{Var}(\text{noise at } w) = \sigma^2 \|(W_{0:t})_w\|_2^2$", INK, 9.2, False, 2.7),
        (r"4. Gaussian RDP + composition + post-processing:", VIOLET, 8.6, True, 1.65),
        (r"$\varepsilon_{u\to v}^T = \frac{\alpha\Delta^2}{2\sigma^2}\sum_{w,t}\frac{(W_{0:t})_{u,w}^2}{\|(W_{0:t})_w\|_2^2}$", BLUE_D, 9.4, True, 0.85),
    ]
    for txt, col, sz, bld, y in t1_lines:
        ax1.text(0.45, y, txt, fontsize=sz, color=col, fontweight="bold" if bld else "normal", va="center")

    ax2 = fig.add_axes([0.51, 0.05, 0.47, 0.90])
    ax2.axis("off")
    ax2.set_xlim(-0.2, 10.2)
    ax2.set_ylim(-0.2, 10.2)
    ax2.add_patch(mpatches.FancyBboxPatch((0.15, 0.2), 9.7, 9.6, boxstyle="round,pad=0.12", fc="#F5FAF9", ec=TEAL, lw=1.4))
    c1_lines = [
        ("Corollary 1: Matrix → Random Walks", TEAL, 10.0, True, 9.1),
        ("1. Doubly-stochastic entry = walk probability:", INK, 8.8, True, 8.0),
        (r"$(W^t)_{u,w} = \mathbb{P}(X^t = w \mid X^0 = u)$", BLUE, 9.2, True, 7.0),
        ("2. Cauchy-Schwarz lower bound on noise:", INK, 8.8, True, 5.8),
        (r"$\|(W^t)_w\|_2^2 \geq \frac{1}{n}\!\left(\sum_k (W^t)_{k,w}\right)^2 = \frac{1}{n}$", TEAL, 9.2, True, 4.75),
        ("3. Neighbor weighting collapses to v:", INK, 8.8, True, 3.65),
        (r"$\sum_{w\in\mathcal{N}(v)} W_{v,w}(W^t)_{u,w} = (W^{t+1})_{u,v}$", INK, 9.0, False, 2.7),
        ("4. Pairwise leakage bound (zero for t < dist(u,v)):", VIOLET, 8.4, True, 1.65),
        (r"$\varepsilon_{u\to v}^T \leq \frac{\alpha\Delta^2 n}{2\sigma^2} \max W_{v,w}^{-2} \sum_{t=1}^T \mathbb{P}(X^t=v|X^0=u)^2$", BLUE_D, 8.5, True, 0.85),
    ]
    for txt, col, sz, bld, y in c1_lines:
        ax2.text(0.45, y, txt, fontsize=sz, color=col, fontweight="bold" if bld else "normal", va="center")

    save_fig(fig, "a01_thm1_cor1")

    # A2: Chebyshev gamma Derivation + Randomized Algo 2 & C=1 Paradox (2-panel)
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)

    ax1 = fig.add_axes([0.02, 0.05, 0.47, 0.90])
    ax1.axis("off")
    ax1.set_xlim(-0.2, 10.2)
    ax1.set_ylim(-0.2, 10.2)
    ax1.add_patch(mpatches.FancyBboxPatch((0.15, 0.2), 9.7, 9.6, boxstyle="round,pad=0.12", fc="#F3EFFA", ec=VIOLET, lw=1.4))
    ch_lines = [
        ("Chebyshev Critical Damping γ(λ_W)", VIOLET, 10.0, True, 9.1),
        ("1. Minimax polynomial on [-1+λ_W, 1-λ_W]:", INK, 8.8, True, 8.0),
        (r"$P_{t+1}(\lambda) = \gamma\lambda P_t(\lambda) + (1-\gamma)P_{t-1}(\lambda),\; P_t(1)=1$", INK, 8.6, False, 7.0),
        ("2. Characteristic equation:", BLUE_D, 8.8, True, 5.8),
        (r"$r^2 - (\gamma\lambda)r - (1-\gamma) = 0$", INK, 9.5, False, 4.9),
        ("3. Zero discriminant at λ_max = 1 - λ_W:", TEAL, 8.8, True, 3.7),
        (r"$\gamma = 2\frac{1 - \sqrt{\lambda_W(1-\lambda_W/4)}}{(1-\lambda_W/2)^2} \in (1, 2)$", BLUE_D, 10.0, True, 2.4),
        ("4. Resulting contraction rate:", INK, 8.8, True, 1.25),
        (r"$|r| = \sqrt{\gamma - 1} \approx e^{-\sqrt{2\lambda_W}}$  (vs. $e^{-\lambda_W}$)", TEAL, 9.2, True, 0.55),
    ]
    for txt, col, sz, bld, y in ch_lines:
        ax1.text(0.45, y, txt, fontsize=sz, color=col, fontweight="bold" if bld else "normal", va="center")

    ax2 = fig.add_axes([0.51, 0.05, 0.47, 0.90])
    ax2.axis("off")
    ax2.set_xlim(-0.2, 10.2)
    ax2.set_ylim(-0.2, 10.2)
    ax2.add_patch(mpatches.FancyBboxPatch((0.15, 0.2), 9.7, 9.6, boxstyle="round,pad=0.12", fc="#FFF8F0", ec=AMBER, lw=1.4))
    rd_lines = [
        ("Algo 2 (Randomized) & C=1 Paradox", CORAL, 10.0, True, 9.1),
        ("1. Asynchronous edge gossip (Theorem 3):", INK, 8.8, True, 8.0),
        (r"Pick 1 edge $\{v_t,w_t\}$ with $p_{u,v} = 2W_{u,v}/n \Rightarrow \mathbb{E}[W^{(t)}]=W$", INK, 8.4, False, 7.0),
        ("2. Trade-off vs. Algo 1:", BLUE_D, 8.8, True, 5.8),
        (r"Removes degree $d$, but loses $\sqrt{\lambda_W} \to \lambda_W$ (no Cheb.)", INK, 8.5, False, 4.9),
        ("3. Why Table 1 C-Torus n^{2-2/C} → n⁰ at C=1:", CORAL, 8.8, True, 3.7),
        (r"On 1D Ring, random gossip needs $\mathcal{O}(n^3)$ steps: 0 gain!", INK, 8.5, False, 2.8),
        ("4. Physical LDP Safety Floor:", TEAL, 8.8, True, 1.7),
        (r"Initial noise $\eta_v \sim \mathcal{N}(0,\sigma^2)$ always guarantees $\sigma^2/n \sim 1/n$", TEAL, 8.5, True, 0.8),
    ]
    for txt, col, sz, bld, y in rd_lines:
        ax2.text(0.45, y, txt, fontsize=sz, color=col, fontweight="bold" if bld else "normal", va="center")

    save_fig(fig, "a02_cheb_rand")

    # A4: Muffliato-SGD (Algo 3) & Theorems 5-6 Excess Risk Proof
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
    ax = fig.add_axes([0.02, 0.04, 0.96, 0.92])
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)

    # Top: Algo 3 pipeline
    boxes = [
        (0.2, 3.75, 2.9, 1.05, BLUE_P, BLUE, "1. Local SGD Step\n" + r"$\hat{\theta}_v^t = \theta_v^t - \nu\nabla\ell_v(\theta_v^t)$"),
        (3.55, 3.75, 2.9, 1.05, "#FEF3C7", AMBER, "2. Local Gaussian Noise\n" + r"$+\, \mathcal{N}(0, \nu^2\sigma^2 I_D)$"),
        (6.9, 3.75, 2.9, 1.05, "#E6F5F3", TEAL, "3. K Chebyshev Rounds\n" + r"$K = \tilde{\mathcal{O}}(1/\sqrt{\lambda_W})$"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        ax.add_patch(mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.07", fc=fc, ec=ec, lw=1.6))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=9.2, fontweight="bold", color=INK)
    ax.annotate("", xy=(3.50, 4.27), xytext=(3.15, 4.27), arrowprops=dict(arrowstyle="->", color=INK, lw=2.0))
    ax.annotate("", xy=(6.85, 4.27), xytext=(6.50, 4.27), arrowprops=dict(arrowstyle="->", color=INK, lw=2.0))

    # Bottom: Theorems 5 & 6 Proof Sketch box
    ax.add_patch(mpatches.FancyBboxPatch((0.2, 0.18), 9.6, 3.30, boxstyle="round,pad=0.1", fc=WASH, ec=VIOLET, lw=1.6))
    p_lines = [
        ("Theorems 5 & 6 Proof Sketch (μ-strongly convex, L-smooth, κ = L/μ, drift ζ_v², SGD noise ρ_v²):", VIOLET, 9.5, True, 3.12),
        (r"1. After $T^{\mathrm{stop}} = \tilde{\mathcal{O}}(\kappa)$ outer rounds with $K = \tilde{\mathcal{O}}(1/\sqrt{\lambda_W})$ inner gossip steps, consensus error < noise:", INK, 9.0, False, 2.55),
        (r"   $\mathbb{E}[\phi(\tilde{\theta}_{\mathrm{out}}) - \phi(\theta^\star)] = \tilde{\mathcal{O}}\!\left(\frac{D\sigma^2 + \bar{\rho}^2}{\mu n T^{\mathrm{stop}}}\right) = \tilde{\mathcal{O}}\!\left(\frac{D\sigma^2}{\mu n T^{\mathrm{stop}}} + \frac{\bar{\rho}^2}{n L}\right)$   (using $\kappa = L/\mu$).", BLUE_D, 9.5, True, 1.98),
        (r"2. Enforcing mean privacy $\bar{\varepsilon}_v \leq \varepsilon$ across $T^{\mathrm{stop}}K$ rounds (Theorem 6) sets  $\sigma^2 \propto \frac{\alpha \Delta_\phi^2 T^{\mathrm{stop}} d}{n \varepsilon \sqrt{\lambda_W}}$.", TEAL, 9.2, True, 1.25),
        (r"3. Substituting $\sigma^2$ cancels $T^{\mathrm{stop}}$ and yields $n \times n = n^2$:   $\tilde{\mathcal{O}}\!\left(\frac{\alpha D \Delta_\phi^2 d}{\mu n^2 \varepsilon \sqrt{\lambda_W}} + \frac{\bar{\rho}^2}{n L}\right)$  (Central DP privacy term!)", BLUE_D, 9.6, True, 0.55),
    ]
    for txt, col, sz, bld, y in p_lines:
        ax.text(0.45, y, txt, fontsize=sz, color=col, fontweight="bold" if bld else "normal", va="center")

    save_fig(fig, "a04_dsgd_proof")

    # A5: Rényi DP -> (eps, delta) Markov Proof + Compact Notation & Code Reproduction Table
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)

    # Top panel: Rényi DP -> (eps, delta) Markov Proof
    ax1 = fig.add_axes([0.02, 0.62, 0.96, 0.34])
    ax1.axis("off")
    ax1.set_xlim(-0.18, 10.18)
    ax1.set_ylim(-0.18, 4.18)
    ax1.add_patch(mpatches.FancyBboxPatch((0.08, 0.15), 9.84, 3.7, boxstyle="round,pad=0.1", fc=WASH, ec=BLUE, lw=1.5))
    ax1.text(0.35, 3.25, "Rényi DP → (ε, δ)-DP Conversion (Mironov 2017 · Markov Inequality):",
             fontsize=9.4, fontweight="bold", color=BLUE_D, va="center")
    ax1.text(0.35, 2.15,
             r"Limit $\alpha \to 1$ recovers $D_{\mathrm{KL}}(P\|Q)$ (L'Hôpital).  For $L(z)=\ln\frac{p(z)}{q(z)}$:  $\mathbb{P}(L > \varepsilon') = \mathbb{P}(e^{(\alpha-1)L} > e^{(\alpha-1)\varepsilon'}) \leq e^{(\alpha-1)(D_\alpha - \varepsilon')} = \delta$",
             fontsize=8.7, color=INK, va="center")
    ax1.text(0.35, 0.90,
             r"$\Longrightarrow\quad \varepsilon^*(\delta) \;=\; \min_{\alpha > 1}\!\left(D_\alpha + \frac{\ln(1/\delta)}{\alpha - 1}\right)$   |   Our Reproduction: figa.py (n=1024), figb.py (SNAP n=744), gd.py (UCI + sklearn shims)",
             fontsize=8.6, fontweight="bold", color=TEAL, va="center")

    # Bottom panel: Compact Notation Cheat Sheet
    ax2 = fig.add_axes([0.02, 0.03, 0.96, 0.56])
    ax2.axis("off")
    cols = ["Symbol", "Meaning", "Role in Muffliato"]
    rows = [
        [r"$\alpha > 1,\; \delta$", "Rényi order & tail prob.", "Free α optimized for tightest (ε, δ)-DP"],
        [r"$\varepsilon_{u\to v}^T,\; \bar{\varepsilon}_v$", "Pairwise & node-mean loss", "Distance-aware privacy under local view O_v"],
        [r"$\lambda_W = 1 - |\lambda_2|$", "Spectral gap of W", "Mixing speed; relaxation time t_rel = 1/λ_W"],
        [r"$\gamma(\lambda_W) \in (1,2)$", "Chebyshev momentum", "Critical damping: 1/λ_W → 1/√λ_W speedup"],
        [r"$q = c\ln(n)/n$", "Erdős-Rényi edge prob.", "Resampled per round to smooth neighbor leakage"],
        [r"$\mu, L, \zeta_v^2, \rho_v^2$", "Opt. & variance params", "Strong convexity, smoothness, drift & SGD noise"],
    ]
    tbl = ax2.table(cellText=rows, colLabels=cols, loc="center", cellLoc="left",
                    colColours=[BLUE_P] * 3, colWidths=[0.20, 0.28, 0.52])
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8.6)
    tbl.scale(1.0, 1.55)
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor(GREY_L)
        if r == 0:
            cell.set_text_props(weight="bold", color=BLUE_D)
        if c == 0 and r > 0:
            cell.set_text_props(weight="bold", color=INK)

    save_fig(fig, "a05_rdp_cheatsheet")


if __name__ == "__main__":
    build_s04_pndp()
    build_s05_thm1()
    build_s07_cheb()
    build_s08_topo()
    build_s09_exp_syn()
    build_s10_exp_real()
    build_annexes()
    print("ALL 16 progressive visual layers + 4 proof annex figures generated cleanly!")
