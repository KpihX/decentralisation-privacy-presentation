"""Progressive multi-layer 3B1B-style visual figures for the Muffliato PPTX.
Every 'build' slide generates step-by-step PNG layers (e.g. s04_chasm_1.png, _2.png, _3.png)
at exact identical canvas dimensions (9.16 x 4.20 in @ 200 DPI) for zero-jitter OOXML on-click reveals.
"""
from __future__ import annotations
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from style import *

FIG_W, FIG_H = 9.16, 4.20

def save_fig(fig, name: str):
    fig.savefig(FIGS / f"{name}.png", dpi=200, facecolor=PAPER)
    plt.close(fig)

# =========================================================================
# S04 : The Privacy-Utility Chasm (3 progressive clicks)
# =========================================================================
def build_s04_chasm():
    n_vals = np.logspace(1, 4, 200)
    err_central = 1.0 / (n_vals ** 2)
    err_ldp = 1.0 / n_vals

    for step in (1, 2, 3):
        fig, ax = plt.subplots(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        ax.plot(n_vals, err_central, color=TEAL, lw=3.2, label=r"Central DP (Trusted Server):  $\mathbb{E}[(x_{\mathrm{out}}-\bar{x})^2] \sim \frac{\alpha\Delta^2}{2n^2\varepsilon}$")
        ax.fill_between(n_vals, err_central * 0.4, err_central, color=TEAL, alpha=0.08)

        if step >= 2:
            ax.plot(n_vals, err_ldp, color=CORAL, lw=3.2, label=r"Local DP (No Server):  $\mathbb{E}[(x_{\mathrm{out}}-\bar{x})^2] \sim \frac{\alpha\Delta^2}{2n\varepsilon}$")
            # Vertical gap arrow at n = 1000
            ax.annotate("", xy=(1000, 1e-6), xytext=(1000, 1e-3),
                        arrowprops=dict(arrowstyle="<->", color=INK, lw=2.2))
            ax.text(1200, 3e-5, "Factor n chasm!\n(1000× worse at n=1000)", fontsize=10.5, fontweight='bold', color=CORAL, va='center')

        if step >= 3:
            # Show Muffliato target band
            err_muff = 2.5 / (n_vals ** 2)
            ax.plot(n_vals, err_muff, color=BLUE, lw=3.0, ls="--", label=r"Muffliato Goal (Peer-to-Peer, No Server):  $\tilde{\mathcal{O}}\left(\frac{\alpha\Delta^2}{n^2\varepsilon}\right)$")
            ax.annotate("Can decentralization alone\nclose this factor-n gap?", xy=(120, 2.5/120**2), xytext=(18, 1.4e-5),
                        arrowprops=dict(arrowstyle="->", color=BLUE, lw=2.0),
                        fontsize=10.5, fontweight='bold', color=BLUE,
                        bbox=dict(boxstyle="round,pad=0.4", fc=BLUE_P, ec=BLUE, lw=1.2))

        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlim(10, 1e4); ax.set_ylim(5e-9, 0.3)
        ax.set_xlabel("Number of Users  n", fontsize=11, fontweight='bold', color=INK)
        ax.set_ylabel("Mean Squared Error  (log scale)", fontsize=11, fontweight='bold', color=INK)
        ax.grid(True, which="both", ls=":", alpha=0.4)
        ax.legend(loc="lower left", frameon=True, facecolor=PAPER, edgecolor=GREY_P, fontsize=9.5)
        plt.tight_layout()
        save_fig(fig, f"s04_chasm_{step}")

# =========================================================================
# S05 : LDP Myth vs Network Reality (3 progressive clicks)
# =========================================================================
def build_s05_ldp_vs_view():
    G = nx.cycle_graph(6)
    pos = nx.circular_layout(G)

    for step in (1, 2, 3):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(FIG_W, FIG_H), facecolor=PAPER)
        # Left panel
        nx.draw_networkx_edges(G, pos, ax=ax1, edge_color=GREY_L, width=2.2)
        nx.draw_networkx_nodes(G, pos, ax=ax1, node_color=BLUE_P, edgecolors=BLUE, linewidths=2.2, node_size=950)
        lbl1 = {i: f"u{i}" for i in range(6)}
        nx.draw_networkx_labels(G, pos, labels=lbl1, ax=ax1, font_size=9.5, font_weight='bold', font_color=INK)

        if step >= 2:
            ax1.scatter([0], [0], s=1400, color=CORAL, alpha=0.18)
            ax1.scatter([0], [0], s=650, color=CORAL)
            ax1.text(0, 0, "SPY", fontsize=9.5, fontweight='bold', color="white", ha='center', va='center')
            for u in G.nodes():
                ax1.annotate("", xy=(0, 0), xytext=pos[u], arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.5, ls="--", alpha=0.75))
            ax1.set_title("Local DP Assumption (Too Pessimistic)\nAdversary sees EVERY wire → Noise ~ 1/n", fontsize=10.5, fontweight='bold', color=CORAL)
        else:
            ax1.set_title("Peer-to-Peer Decentralized Network\nUsers only talk along graph edges", fontsize=10.5, fontweight='bold', color=INK)
        ax1.set_xlim(-1.55, 1.55); ax1.set_ylim(-1.32, 1.32); ax1.axis('off')

        # Right panel
        ax2.set_xlim(-1.82, 1.82); ax2.set_ylim(-1.32, 1.32); ax2.axis('off')
        if step >= 3:
            nx.draw_networkx_edges(G, pos, ax=ax2, edge_color=GREY_P, width=2.0)
            nx.draw_networkx_edges(G, pos, edgelist=[(2, 3), (3, 4)], ax=ax2, edge_color=TEAL, width=4.0)
            cols = [BLUE if i == 0 else (CORAL if i == 3 else (TEAL if i in (2, 4) else GREY_P)) for i in range(6)]
            nx.draw_networkx_nodes(G, pos, ax=ax2, node_color=cols, edgecolors=INK, linewidths=2.0, node_size=900)
            lbl2 = {0: "u", 3: "v", 2: r"$w_1$", 4: r"$w_2$", 1: "·", 5: "·"}
            nx.draw_networkx_labels(G, pos, labels=lbl2, ax=ax2, font_size=10, font_weight='bold', font_color="white")
            for t_obj in ax2.texts:
                if t_obj.get_text() == "·": t_obj.set_color(INK)
            ax2.text(pos[0][0] + 0.24, pos[0][1], "Source $u$\n($x_u + \\eta_u$)", ha='left', va='center', fontsize=8.5, fontweight='bold', color=BLUE)
            ax2.text(pos[3][0] - 0.24, pos[3][1], "Observer $v$\n(View $\\mathcal{O}_v$)", ha='right', va='center', fontsize=8.5, fontweight='bold', color=CORAL)
            ax2.set_title("Network Reality (Pairwise Network DP)\n$v$ ONLY observes direct neighbors $w_1, w_2$!", fontsize=10.5, fontweight='bold', color=TEAL)
        else:
            ax2.text(0, 0, "?", fontsize=54, fontweight='bold', color=GREY_P, ha='center', va='center')

        plt.tight_layout()
        save_fig(fig, f"s05_ldp_vs_view_{step}")

# =========================================================================
# S06 : Naming the Discovery — Rényi DP & PNDP & Conversion (3 clicks)
# =========================================================================
def build_s06_pndp_rdp():
    alphas = np.linspace(1.05, 12, 300)
    delta = 1e-5
    sigma, Delta = 2.0, 1.0
    rdp = alphas * (Delta ** 2) / (2 * sigma ** 2)
    penalty = np.log(1.0 / delta) / (alphas - 1.0)
    eps_total = rdp + penalty
    opt_idx = np.argmin(eps_total)

    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        ax1 = fig.add_axes([0.02, 0.04, 0.50, 0.92]); ax1.axis('off')
        ax2 = fig.add_axes([0.60, 0.16, 0.37, 0.72])
        # Left: Progressive formalism cards
        ax1.text(0.02, 0.90, "1. Rényi Differential Privacy (RDP)", fontsize=11, fontweight='bold', color=BLUE)
        ax1.text(0.04, 0.77, r"$D_\alpha(P \| Q) = \frac{1}{\alpha - 1}\ln\int p(z)^\alpha q(z)^{1-\alpha}dz \;\to\; D_{\mathrm{KL}}(P\|Q)$", fontsize=9.8, color=INK)
        ax1.text(0.04, 0.66, r"• Linear composition: $\varepsilon_1 + \varepsilon_2$   • Gaussian: $D_\alpha = \frac{\alpha\Delta^2}{2\sigma^2}$", fontsize=9.0, color=GREY)

        if step >= 2:
            ax1.add_patch(mpatches.FancyBboxPatch((0.02, 0.30), 0.96, 0.28, boxstyle="round,pad=0.015,rounding_size=0.03", fc=BLUE_P, ec=BLUE, lw=1.5))
            ax1.text(0.05, 0.50, r"2. Definition 5: $(\alpha, f)$-Pairwise Network DP (PNDP)", fontsize=10.2, fontweight='bold', color=BLUE_D)
            ax1.text(0.05, 0.37, r"$D_\alpha(\mathcal{O}_v(\mathcal{A}(D)) \,\|\, \mathcal{O}_v(\mathcal{A}(D'))) \leq f(u,v) = \varepsilon_{u \to v}$", fontsize=10.0, color=INK)

        if step >= 3:
            ax1.text(0.02, 0.19, "3. Three Granularity Levels", fontsize=10.5, fontweight='bold', color=TEAL)
            ax1.text(0.04, 0.06, r"Pairwise $\varepsilon_{u\to v}^T$  $\to$  Node Mean $\bar{\varepsilon}_v = \frac{1}{n}\sum_{u\ne v}\varepsilon_{u\to v}^T$  $\to$  Global $\bar{\varepsilon} = \max_v \bar{\varepsilon}_v$", fontsize=8.8, color=INK)

        # Right: Conversion U-curve (shown at step 3, hidden/teased before)
        if step >= 3:
            ax2.plot(alphas, rdp, color=BLUE, ls="--", lw=1.8, label=r"RDP term: $\frac{\alpha\Delta^2}{2\sigma^2}$")
            ax2.plot(alphas, penalty, color=AMBER, ls="--", lw=1.8, label=r"Markov tail: $\frac{\ln(1/\delta)}{\alpha - 1}$")
            ax2.plot(alphas, eps_total, color=TEAL, lw=3.0, label=r"Total $\varepsilon(\alpha)$")
            ax2.scatter([alphas[opt_idx]], [eps_total[opt_idx]], color=CORAL, s=80, zorder=5)
            ax2.annotate(f"Optimal $\\alpha^*$ = {alphas[opt_idx]:.1f}", xy=(alphas[opt_idx], eps_total[opt_idx]),
                         xytext=(alphas[opt_idx] - 3.6, eps_total[opt_idx] + 3.0),
                         arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.5), fontsize=9, fontweight='bold', color=CORAL)
            ax2.set_ylim(0, 12); ax2.set_xlim(1, 12)
            ax2.set_xlabel(r"Rényi Order $\alpha > 1$", fontsize=9.5, fontweight='bold')
            ax2.set_ylabel(r"Converted $(\varepsilon, \delta)$-DP ($\delta = 10^{-5}$)", fontsize=9.5, fontweight='bold')
            ax2.set_title(r"Why Optimize $\alpha$? (Markov Conversion)", fontsize=10, fontweight='bold', color=INK)
            ax2.legend(frameon=False, fontsize=8, loc="upper right")
            ax2.grid(True, ls=":", alpha=0.4)
        else:
            ax2.axis('off')
            msg = "Next: How does α map\nto standard (ε, δ)-DP?" if step == 2 else "Why Rényi DP?\nClean Gaussian + Exact Composition"
            ax2.text(0.5, 0.5, msg, ha='center', va='center', fontsize=11, color=GREY_L, fontweight='bold')

        save_fig(fig, f"s06_pndp_rdp_{step}")

# =========================================================================
# S07 : Inside the Black Box — Step-by-Step Gossip + Matrix W^t (4 clicks!)
# =========================================================================
def build_s07_gossip_steps():
    n = 6
    G = nx.path_graph(n)
    pos = {i: np.array([i * 1.3, 0.0]) for i in range(n)}
    A = nx.to_numpy_array(G)
    W = A * 0.25
    np.fill_diagonal(W, 1.0 - np.sum(W, axis=1))

    steps_t = [0, 1, 3, 18]
    titles = [
        r"$t = 0$: Secret Injected at $u$ ($W^0 = I$)",
        r"$t = 1$: 1 Hop — Distant Observer $v$ Still Sees ZERO!",
        r"$t = 3$: Signal Spreads — Intermediate Noise Mixes In",
        r"$t = 18$: Relaxed! $W^t \to \frac{1}{n}\mathbf{1}\mathbf{1}^\top \;\Rightarrow\;$ Signal Diluted to $1/n$!"
    ]

    for idx, (t, ttl) in enumerate(zip(steps_t, titles), start=1):
        Wt = np.linalg.matrix_power(W, t)
        sig = Wt[0]  # signal from u=0

        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        ax1 = fig.add_axes([0.02, 0.08, 0.56, 0.80])
        ax2 = fig.add_axes([0.62, 0.16, 0.35, 0.72])

        # Left: Path Graph with live node values & signal bars
        nx.draw_networkx_edges(G, pos, ax=ax1, edge_color=GREY_L, width=3.0)
        node_cols = [BLUE if i == 0 else (CORAL if i == n - 1 else (TEAL if sig[i] > 0.01 else GREY_P)) for i in range(n)]
        nx.draw_networkx_nodes(G, pos, ax=ax1, node_color=node_cols, node_size=1100, edgecolors=INK, linewidths=2.0)

        for i in range(n):
            name = "u" if i == 0 else ("v" if i == n - 1 else f"w{i}")
            txt_col = "white" if node_cols[i] != GREY_P else INK
            ax1.text(pos[i][0], 0.04, name, ha='center', va='center', fontsize=10, fontweight='bold', color=txt_col)
            ax1.text(pos[i][0], -0.28, f"{sig[i]:.2f}", ha='center', va='center', fontsize=10, fontweight='bold',
                     color=CORAL if i == n - 1 else BLUE_D,
                     bbox=dict(boxstyle="round,pad=0.2", fc=WASH, ec=GREY_P))
            # Mini vertical bar above node showing signal strength
            ax1.bar(pos[i][0], sig[i] * 0.75, width=0.45, bottom=0.22, color=BLUE if i != n - 1 else CORAL, alpha=0.8)

        ax1.set_xlim(-0.8, (n - 1) * 1.3 + 0.8)
        ax1.set_ylim(-0.55, 1.15)
        ax1.set_title(ttl, fontsize=10, fontweight='bold', color=INK, pad=8)
        ax1.axis('off')

        # Right: Matrix W^t with exact numbers inside cells!
        ax2.imshow(Wt, cmap="Blues", vmin=0, vmax=0.75)
        for r in range(n):
            for c in range(n):
                val = Wt[r, c]
                ax2.text(c, r, f"{val:.2f}", ha='center', va='center', fontsize=8,
                         fontweight='bold', color="white" if val > 0.38 else INK)
        ax2.set_title(f"Live Matrix $W^{{{t}}}$ (Signal Weights)", fontsize=10, fontweight='bold', color=BLUE_D, pad=8)
        ax2.set_xlabel("Column w (Receiver)", fontsize=9, fontweight='bold')
        ax2.set_ylabel("Row u (Source)", fontsize=9, fontweight='bold')
        ax2.set_xticks(range(n)); ax2.set_yticks(range(n))

        save_fig(fig, f"s07_gossip_steps_{idx}")

# =========================================================================
# S08 : Theorem 1 - Signal over accumulated noise (3 clicks)
# =========================================================================
def build_s08_theorem1():
    srcs = np.arange(1, 9)
    col = np.array([0.04, 0.07, 0.16, 0.30, 0.17, 0.10, 0.07, 0.04])  # entries (W_{0:t})_{k,w}
    u_idx = 3

    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)

        # Formula card (always visible)
        axf = fig.add_axes([0.02, 0.58, 0.96, 0.38]); axf.axis("off")
        axf.add_patch(mpatches.FancyBboxPatch((0.0, 0.0), 1.0, 1.0, boxstyle="round,pad=0,rounding_size=0.05",
                                              fc=WASH, ec=BLUE, lw=1.8, transform=axf.transAxes))
        axf.text(0.5, 0.82, "Theorem 1: privacy loss of gossip from u to v (Eq. 6)", ha="center", va="center",
                 fontsize=11.5, fontweight="bold", color=BLUE_D, transform=axf.transAxes)
        axf.text(0.5, 0.36, r"$f(u,v)=\frac{\alpha\Delta^2}{2\sigma^2}\;\sum_{w\in\mathcal{V}}\;\sum_{t\in\mathcal{P}^T_{\{v,w\}}}\;"
                            r"\frac{(W_{0:t})_{u,w}^{2}}{\|(W_{0:t})_{w}\|^{2}}$",
                 ha="center", va="center", fontsize=17, color=INK, transform=axf.transAxes)

        if step == 1:
            fig.text(0.5, 0.30, "How much of u's secret can v learn?", ha="center", va="center",
                     fontsize=15, fontweight="bold", color=GREY_L)
            fig.text(0.5, 0.18, "Every round t where v talks to a neighbor w adds one term.", ha="center",
                     va="center", fontsize=11, color=GREY_L)

        if step >= 2:
            axb = fig.add_axes([0.08, 0.12, 0.38, 0.33])
            colors = [BLUE if i == u_idx else AMBER for i in range(len(srcs))]
            axb.bar(srcs, col, color=colors, edgecolor=INK, lw=0.8, width=0.7)
            axb.set_xticks(srcs)
            axb.set_xticklabels([("u" if i == u_idx else str(k)) for i, k in enumerate(srcs)], fontsize=9)
            axb.set_ylim(0, 0.40)
            axb.set_yticks([0, 0.2, 0.4])
            axb.tick_params(axis="y", labelsize=8)
            axb.set_xlabel("Source node k", fontsize=9, fontweight="bold")
            axb.set_ylabel(r"$(W_{0:t})_{k,w}$", fontsize=10)
            axb.set_title("Who reaches relay w by round t?", fontsize=10, fontweight="bold", color=INK, pad=6)
            axb.spines[["top", "right"]].set_visible(False)
            axb.annotate("signal of u", xy=(srcs[u_idx], col[u_idx]), xytext=(6.2, 0.33),
                         arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.6), fontsize=9.5,
                         fontweight="bold", color=BLUE)

            axr = fig.add_axes([0.52, 0.30, 0.46, 0.20]); axr.axis("off")
            axr.add_patch(mpatches.FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.06",
                                                  fc="#FFFFFF", ec=GREY_L, lw=1.3, transform=axr.transAxes))
            axr.text(0.5, 0.70, r"$\frac{\mathrm{signal\ of\ }u\ \mathrm{at}\ w}{\mathrm{noise\ piled\ up\ at}\ w}$",
                     ha="center", va="center", fontsize=14, color=INK, transform=axr.transAxes)
            axr.text(0.5, 0.20, "blue bar squared  /  all bars squared and summed", ha="center", va="center",
                     fontsize=9.5, color=GREY, transform=axr.transAxes)

        if step >= 3:
            axm = fig.add_axes([0.52, 0.04, 0.46, 0.22]); axm.axis("off")
            axm.add_patch(mpatches.FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.06",
                                                  fc="#E6F5F3", ec=TEAL, lw=1.6, transform=axm.transAxes))
            axm.text(0.5, 0.82, "Mean loss towards v (Eq. 7)", ha="center", va="center", fontsize=10,
                     fontweight="bold", color=TEAL, transform=axm.transAxes)
            axm.text(0.5, 0.46, r"$\bar{\varepsilon}_v=\frac{\alpha\Delta^2}{2n\sigma^2}\,T_v$", ha="center",
                     va="center", fontsize=15, color=INK, transform=axm.transAxes)
            axm.text(0.5, 0.14, r"$n/T_v$ times smaller than LDP", ha="center", va="center", fontsize=9.5,
                     color=GREY, transform=axm.transAxes)

        save_fig(fig, f"s08_theorem1_{step}")

# =========================================================================
# S10 : Corollary 1, Spectral Gap & Relaxation Time (3 clicks)
# =========================================================================
def build_s10_spectral_gap():
    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        ax1 = fig.add_axes([0.02, 0.04, 0.52, 0.92]); ax1.axis('off')
        ax2 = fig.add_axes([0.63, 0.16, 0.34, 0.72])

        ax1.add_patch(mpatches.FancyBboxPatch((0.02, 0.66), 0.96, 0.30, boxstyle="round,pad=0.015,rounding_size=0.03", fc=WASH, ec=BLUE, lw=1.5))
        ax1.text(0.50, 0.88, "Corollary 1: Privacy Becomes Pure Geometry", ha='center', fontsize=10, fontweight='bold', color=BLUE_D)
        ax1.text(0.50, 0.74, r"$\varepsilon_{u\to v}^T(\alpha) \leq \frac{\alpha\Delta^2 n}{2\sigma^2} \max_{\{v,w\}} W_{v,w}^{-2} \sum_{t=1}^T \mathbb{P}(X^t = v \mid X^0 = u)^2$",
                 ha='center', fontsize=9.8, color=INK)

        if step >= 2:
            ax1.text(0.02, 0.52, r"Spectral Decomposition of $W^t$:", fontsize=10, fontweight='bold', color=VIOLET)
            ax1.text(0.03, 0.40, r"$W^t = \frac{1}{n}\mathbf{1}\mathbf{1}^\top \;(\lambda_1=1) \;+\; \sum_{k=2}^n \lambda_k^t v_k v_k^\top \;(\mathrm{decays\ as\ }(1-\lambda_W)^t)$", fontsize=9.8, color=INK)

            # Right plot: Eigenvalue spectrum bar (Ring vs Expander)
            ax2.hlines(1, -1, 1, color=GREY_L, lw=2)
            ax2.hlines(0, -1, 1, color=GREY_L, lw=2)
            # Ring eigenvalues
            ring_eigs = np.cos(2 * np.pi * np.arange(1, 7) / 12)
            ax2.scatter([1.0], [1], color=INK, s=110, zorder=5)
            ax2.scatter(ring_eigs, np.ones_like(ring_eigs), color=CORAL, s=65, zorder=4)
            ax2.annotate("", xy=(ring_eigs[0], 1.15), xytext=(1.0, 1.15), arrowprops=dict(arrowstyle="<->", color=CORAL, lw=2))
            ax2.annotate(r"Tiny $\lambda_W \sim 1/n^2$", xy=(0.93, 1.18), xytext=(0.18, 1.34),
                         arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.4),
                         fontsize=8.5, fontweight='bold', color=CORAL, ha='center')

            # Expander eigenvalues
            exp_eigs = np.linspace(-0.45, 0.45, 6)
            ax2.scatter([1.0], [0], color=INK, s=110, zorder=5)
            ax2.scatter(exp_eigs, np.zeros_like(exp_eigs), color=TEAL, s=65, zorder=4)
            ax2.annotate("", xy=(0.45, 0.15), xytext=(1.0, 0.15), arrowprops=dict(arrowstyle="<->", color=TEAL, lw=2.2))
            ax2.text(0.68, 0.28, r"Huge $\lambda_W = \Theta(1)$", fontsize=8.8, fontweight='bold', color=TEAL, ha='center')

            ax2.set_yticks([0, 1]); ax2.set_yticklabels(["Expander", "Ring"], fontsize=9.5, fontweight='bold')
            ax2.set_xlim(-1.12, 1.14); ax2.set_ylim(-0.4, 1.58)
            ax2.set_xlabel("Eigenvalues of W", fontsize=9.5, fontweight='bold')
            ax2.set_title(r"Spectral Gap: $\lambda_W = 1 - |\lambda_2|$", fontsize=10.5, fontweight='bold', color=INK)
        else:
            ax2.axis('off')
            ax2.text(0.5, 0.5, "Leakage = Random Walk\nReturn Probability²", ha='center', va='center', fontsize=12, fontweight='bold', color=BLUE)

        if step >= 3:
            ax1.add_patch(mpatches.FancyBboxPatch((0.02, 0.04), 0.96, 0.25, boxstyle="round,pad=0.015,rounding_size=0.03", fc="#F3EFFA", ec=VIOLET, lw=1.5))
            ax1.text(0.50, 0.21, r"Relaxation Time:  $t_{\mathrm{rel}} = 1 / \lambda_W$  (Time Constant $\tau$)", ha='center', fontsize=9.8, fontweight='bold', color=VIOLET)
            ax1.text(0.50, 0.09, r"$(1 - \lambda_W)^t \approx e^{-t / t_{\mathrm{rel}}}$   |   Ring: $O(n^2)$   vs.   Expander: $O(1)$", ha='center', fontsize=9.5, color=INK)

        save_fig(fig, f"s10_spectral_gap_{step}")

# =========================================================================
# S11 : Why Chebyshev? Optimal gamma(lambda_W) & Theorem 2 (3 clicks)
# =========================================================================
def build_s11_chebyshev():
    t = np.arange(0, 80)
    lam = 0.04
    err1 = np.exp(-t * lam)
    err2 = np.minimum(2 * np.exp(-t * np.sqrt(2 * lam)), 1.0)
    lams = np.linspace(0.005, 1.0, 250)
    gammas = 2.0 * (1.0 - np.sqrt(lams * (1.0 - lams / 4.0))) / ((1.0 - lams / 2.0) ** 2)

    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        ax1 = fig.add_axes([0.08, 0.16, 0.39, 0.72])
        ax2 = fig.add_axes([0.57, 0.16, 0.40, 0.72])

        ax1.plot(t, err1, color=CORAL, lw=2.8, label=r"Order 1 (Standard): $e^{-t\lambda_W}$")
        if step >= 2:
            ax1.plot(t, err2, color=TEAL, lw=2.8, label=r"Order 2 (Chebyshev): $2e^{-t\sqrt{2\lambda_W}}$")
        ax1.set_yscale("log"); ax1.set_ylim(1e-3, 1.5); ax1.set_xlim(0, 80)
        ax1.set_xlabel("Iterations $t$", fontsize=9.5, fontweight='bold')
        ax1.set_ylabel("Consensus Error (log)", fontsize=9.5, fontweight='bold')
        ax1.set_title(r"Gaining a Square Root on $\lambda_W$", fontsize=10.5, fontweight='bold', color=INK)
        ax1.legend(frameon=True, fontsize=8.5, loc="lower left"); ax1.grid(True, ls=":", alpha=0.4)

        if step >= 2:
            ax2.plot(lams, gammas, color=VIOLET, lw=3.0)
            ax2.fill_between(lams, 1.0, gammas, color=VIOLET, alpha=0.10)
            ax2.set_xlim(0.0, 1.02); ax2.set_ylim(0.95, 2.08)
            ax2.set_xlabel(r"Spectral Gap $\lambda_W \in (0, 1]$", fontsize=9.5, fontweight='bold')
            ax2.set_ylabel(r"Momentum $\gamma \in (1, 2)$", fontsize=9.5, fontweight='bold')
            ax2.set_title(r"Critical Damping $\gamma(\lambda_W)$ (Algo 1)", fontsize=10.5, fontweight='bold', color=VIOLET)
            ax2.annotate("Slow graph (Ring)\n$\\gamma \\to 2$ (High inertia)", xy=(0.03, 1.72), xytext=(0.30, 1.82),
                         arrowprops=dict(arrowstyle="->", color=INK, lw=1.4), fontsize=8.5, fontweight='bold')
            ax2.grid(True, ls=":", alpha=0.4)
            if step == 3:
                ax2.text(0.64, 1.48, r"Theorem 2:" + "\n" + r"$T^{\mathrm{stop}} = \tilde{\mathcal{O}}(1/\sqrt{\lambda_W})$" + "\nFewer steps = Less leakage!",
                         ha='center', va='center', fontsize=9.2, fontweight='bold', color=TEAL,
                         bbox=dict(boxstyle="round,pad=0.35", fc="#E6F5F3", ec=TEAL, lw=1.5))
        else:
            ax2.axis('off')
            ax2.text(0.5, 0.5, r"Order 1: $x^{t+1} = W x^t$" + "\n(Memoryless — too slow!)", ha='center', va='center', fontsize=11, fontweight='bold', color=CORAL)

        save_fig(fig, f"s11_chebyshev_{step}")

# =========================================================================
# S13 : Synchronous (Algo 1) vs Randomized (Algo 2) (3 clicks)
# =========================================================================
def build_s13_sync_vs_rand():
    G = nx.cycle_graph(6)
    pos = nx.circular_layout(G)

    for step in (1, 2, 3):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(FIG_W, FIG_H), facecolor=PAPER)
        # Left: Algo 1 Synchronous
        nx.draw_networkx_edges(G, pos, ax=ax1, edge_color=BLUE, width=3.2)
        nx.draw_networkx_nodes(G, pos, ax=ax1, node_color=BLUE_P, edgecolors=BLUE, linewidths=2.2, node_size=750)
        nx.draw_networkx_labels(G, pos, ax=ax1, font_size=9.5, font_weight='bold', font_color=INK)
        ax1.set_title("Algorithm 1: Synchronous Muffliato\nALL edges fire at once (needs global clock)\n" + r"Cost: $d_v \cdot T$ messages  |  Chebyshev $\sqrt{\lambda_W}$",
                      fontsize=9.5, fontweight='bold', color=BLUE_D)
        ax1.set_xlim(-1.4, 1.4); ax1.set_ylim(-1.35, 1.35); ax1.axis('off')

        # Right: Algo 2 Randomized
        nx.draw_networkx_edges(G, pos, ax=ax2, edge_color=GREY_P, width=1.8)
        nx.draw_networkx_edges(G, pos, edgelist=[(0, 1)], ax=ax2, edge_color=TEAL, width=4.5)
        cols = [TEAL if i in (0, 1) else GREY_P for i in range(6)]
        nx.draw_networkx_nodes(G, pos, ax=ax2, node_color=cols, edgecolors=INK, linewidths=1.8, node_size=750)
        nx.draw_networkx_labels(G, pos, ax=ax2, font_size=9.5, font_weight='bold', font_color=INK)
        ax2.set_title("Algorithm 2: Randomized Muffliato\n" + r"1 random edge $\{v_t, w_t\}$ averages $(x_v + x_w)/2$" + "\nAsynchronous, straggler-resilient!",
                      fontsize=9.5, fontweight='bold', color=TEAL)
        ax2.set_xlim(-1.4, 1.4); ax2.set_ylim(-1.35, 1.35); ax2.axis('off')

        if step >= 2:
            fig.text(0.50, 0.14, r"Hidden Matrix Under the Hood:  $W^{(t)} = I - \frac{1}{2}(e_{v_t}-e_{w_t})(e_{v_t}-e_{w_t})^\top \;\Rightarrow\; \mathbb{E}[W^{(t)}] = W,\; p_{u,v} = \frac{2W_{u,v}}{n}$",
                     ha='center', fontsize=9.8, fontweight='bold', color=INK,
                     bbox=dict(boxstyle="round,pad=0.35", fc=WASH, ec=BLUE, lw=1.3))
        if step >= 3:
            fig.text(0.50, 0.03, r"Theorem 3 & Remark 1: Removes degree $d$, degrades $\sqrt{\lambda_W} \to \lambda_W$ (recoverable via continuized Nesterov!)",
                     ha='center', fontsize=9.5, fontweight='bold', color=VIOLET)

        plt.tight_layout(rect=[0, 0.22, 1, 1])
        save_fig(fig, f"s13_sync_vs_rand_{step}")

# =========================================================================
# S14 : Topology Catalog — 4 Graph Families & Their Properties (4 clicks!)
# =========================================================================
def build_s14_topos():
    # Card bounding boxes: [left, bottom, width, height] in figure coords
    cards = [
        (0.015, 0.52, 0.475, 0.45),  # 1: Ring (Top-Left)
        (0.510, 0.52, 0.475, 0.45),  # 2: 2D Torus (Top-Right)
        (0.015, 0.03, 0.475, 0.45),  # 3: Complete (Bottom-Left)
        (0.510, 0.03, 0.475, 0.45),  # 4: Expander (Bottom-Right)
    ]

    for step in (1, 2, 3, 4):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)

        # Helper to draw card frame + right-hand property text
        def draw_card_frame(idx, title, border_col, bg_col, lines, verdict, verdict_col):
            x0, y0, cw, ch = cards[idx]
            axc = fig.add_axes([x0, y0, cw, ch]); axc.axis("off")
            axc.add_patch(mpatches.FancyBboxPatch((0.0, 0.0), 1.0, 1.0,
                          boxstyle="round,pad=0,rounding_size=0.04",
                          fc=bg_col, ec=border_col, lw=1.6, transform=axc.transAxes))
            axc.text(0.04, 0.88, title, fontsize=9.8, fontweight="bold", color=border_col,
                     va="center", transform=axc.transAxes)
            ys = [0.68, 0.51, 0.34]
            for yy, txt in zip(ys, lines):
                axc.text(0.44, yy, txt, fontsize=8.6, color=INK, va="center", transform=axc.transAxes)
            axc.text(0.44, 0.14, verdict, fontsize=8.6, fontweight="bold", color=verdict_col,
                     va="center", transform=axc.transAxes)
            return x0, y0, cw, ch

        # --- Card 1: Ring (1-Torus, C=1) ---
        x0, y0, cw, ch = draw_card_frame(
            0, "1. Ring (1-Torus, C = 1)", CORAL, "#FFFFFF",
            [r"Degree: $d = 2$",
             r"Spectral gap: $\lambda_W = \Theta(1/n^2)$",
             r"Algo 1 & 2: $\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n\varepsilon})$"],
            "LDP floor (mixing too slow)", CORAL
        )
        axg1 = fig.add_axes([x0 + 0.015, y0 + 0.03, cw * 0.38, ch * 0.72])
        G1 = nx.cycle_graph(12)
        pos1 = nx.circular_layout(G1)
        nx.draw_networkx_edges(G1, pos1, ax=axg1, edge_color=CORAL, width=2.0)
        nx.draw_networkx_nodes(G1, pos1, ax=axg1, node_color=CORAL, edgecolors=INK, linewidths=1.0, node_size=95)
        axg1.set_xlim(-1.25, 1.25); axg1.set_ylim(-1.25, 1.25); axg1.axis("off")

        # --- Card 2: 2D Torus (C=2, Donut) ---
        if step >= 2:
            x0, y0, cw, ch = draw_card_frame(
                1, "2. 2D Torus (C = 2, Donut)", AMBER, "#FFFFFF",
                [r"Degree: $d = 4$ (periodic grid)",
                 r"Spectral gap: $\lambda_W = \Theta(1/n)$",
                 r"Algo 1: $\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n^{1.5}\varepsilon})$  |  Algo 2: $\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n\varepsilon})$"],
                "More paths, still sub-optimal", AMBER
            )
            axg2 = fig.add_axes([x0 + 0.005, y0 + 0.01, cw * 0.41, ch * 0.78], projection="3d")
            u = np.linspace(0, 2 * np.pi, 28)
            v = np.linspace(0, 2 * np.pi, 18)
            U, V = np.meshgrid(u, v)
            R, r = 1.0, 0.42
            X = (R + r * np.cos(V)) * np.cos(U)
            Y = (R + r * np.cos(V)) * np.sin(U)
            Z = r * np.sin(V)
            axg2.plot_surface(X, Y, Z, color=AMBER, alpha=0.22, edgecolor=AMBER, lw=0.45, rstride=2, cstride=2)
            axg2.view_init(elev=30, azim=35)
            axg2.set_xlim(-1.35, 1.35); axg2.set_ylim(-1.35, 1.35); axg2.set_zlim(-0.9, 0.9)
            axg2.set_facecolor((0, 0, 0, 0)); axg2.axis("off")

        # --- Card 3: Complete Graph (Clique) ---
        if step >= 3:
            x0, y0, cw, ch = draw_card_frame(
                2, "3. Complete Graph (Clique)", GREY, "#FFFFFF",
                [r"Degree: $d = n - 1$",
                 r"Spectral gap: $\lambda_W = 1$ (instant)",
                 r"Algo 1: $\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n\varepsilon})$  |  Algo 2: $\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n^2\varepsilon})$"],
                "Fast, but unscalable O(n) degree", GREY
            )
            axg3 = fig.add_axes([x0 + 0.015, y0 + 0.03, cw * 0.38, ch * 0.72])
            G3 = nx.complete_graph(8)
            pos3 = nx.circular_layout(G3)
            nx.draw_networkx_edges(G3, pos3, ax=axg3, edge_color=GREY_L, width=1.1, alpha=0.75)
            nx.draw_networkx_nodes(G3, pos3, ax=axg3, node_color=GREY, edgecolors=INK, linewidths=1.0, node_size=110)
            axg3.set_xlim(-1.25, 1.25); axg3.set_ylim(-1.25, 1.25); axg3.axis("off")

        # --- Card 4: Expanders (Exponential Graph & Hypercube) ---
        if step >= 4:
            x0, y0, cw, ch = draw_card_frame(
                3, "4. Expanders (Exp. Graph / Hypercube)", TEAL, "#EBF7F5",
                [r"Degree: $d = O(\log n)$ (e.g. $i \pm 2^k$)",
                 r"Spectral gap: $\lambda_W = \Theta(1)$ (or $2/\log n$)",
                 r"Algo 1 & 2: $\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n^2\varepsilon})$"],
                "Matches Central DP & scalable!", TEAL
            )
            axg4 = fig.add_axes([x0 + 0.015, y0 + 0.03, cw * 0.38, ch * 0.72])
            G4 = nx.Graph(); G4.add_nodes_from(range(16))
            for i in range(16):
                for k in range(4):
                    G4.add_edge(i, (i + (1 << k)) % 16)
            pos4 = nx.circular_layout(G4)
            nx.draw_networkx_edges(G4, pos4, ax=axg4, edge_color=TEAL, width=1.1, alpha=0.65)
            nx.draw_networkx_nodes(G4, pos4, ax=axg4, node_color=BLUE, edgecolors=INK, linewidths=0.9, node_size=85)
            axg4.set_xlim(-1.25, 1.25); axg4.set_ylim(-1.25, 1.25); axg4.axis("off")

        save_fig(fig, f"s14_topos_{step}")

# =========================================================================
# S15 : Table 1 + Privacy-Utility-Scalability Sweet Spot (2 clicks)
# =========================================================================
def build_s15_table1_topos():
    for step in (1, 2):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        if step == 1:
            ax = fig.add_subplot(111); ax.axis('off')
            cols = ["Topology", "Algo 1 (Sync + Cheb)", "Algo 2 (Randomized)", "Regime"]
            rows = [
                ["Arbitrary Graph", r"$\tilde{\mathcal{O}}(\frac{\alpha\Delta^2 d}{n^2 \varepsilon \sqrt{\lambda_W}})$", r"$\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n^2 \varepsilon \lambda_W})$", "Topology-dependent"],
                ["Expander", r"$\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n^2 \varepsilon})$", r"$\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n^2 \varepsilon})$", "Matches Central DP!"],
                ["C-Torus (dim C)", r"$\tilde{\mathcal{O}}(\frac{\alpha\Delta^2 C}{n^{2 - 1/C} \varepsilon})$", r"$\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n^{2 - 2/C} \varepsilon})$", "Interpolates LDP → Central"],
                ["Complete (Clique)", r"$\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n \varepsilon})$", r"$\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n^2 \varepsilon})$", "High comm cost (d=n-1)"],
                ["Ring (C = 1)", r"$\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n \varepsilon})$", r"$\tilde{\mathcal{O}}(\frac{\alpha\Delta^2}{n \varepsilon})$*", "LDP Floor (*C=1 fallback)"]
            ]
            tbl = ax.table(cellText=rows, colLabels=cols, loc='center', cellLoc='center', colColours=[BLUE_P]*4)
            tbl.auto_set_font_size(False); tbl.set_fontsize(10); tbl.scale(1.0, 2.3)
            for (r, c), cell in tbl.get_celld().items():
                cell.set_edgecolor(GREY_L)
                if r == 0: cell.set_text_props(weight='bold', color=BLUE_D)
                if r == 2: cell.set_facecolor("#E6F5F3")
            ax.set_title("Table 1 (Muffliato, NeurIPS 2022) — Utility under Fixed Mean Privacy Loss", fontsize=11.5, fontweight='bold', color=INK, pad=6)

        else:
            ax = fig.add_subplot(111)
            topos = [
                ("Ring (1-Torus)", 2, 1.0, CORAL, 2.2, 0.02, "left"),
                ("2D Torus (C=2)", 4, 1.5, AMBER, 2.2, -0.01, "left"),
                ("Expander / Exp. Graph / Hypercube", 10, 1.95, TEAL, 2.6, -0.02, "left"),
                ("Complete (Clique)", 50, 2.0, GREY_L, -1.8, -0.15, "right"),
            ]
            for name, d, exp, col, dx, dy, ha in topos:
                ax.scatter([d], [exp], s=300, color=col, edgecolors=INK, lw=1.5, zorder=5)
                ax.text(d + dx, exp + dy, name, ha=ha, va='center', fontweight='bold', fontsize=9.5, color=col)
            ax.add_patch(mpatches.FancyBboxPatch((7.5, 1.80), 27.0, 0.28, boxstyle="round,pad=0.04", ec=TEAL, fc=TEAL, alpha=0.09, lw=2, ls="--"))
            ax.text(21.0, 2.15, r"SWEET SPOT: Big $\sqrt{\lambda_W} / d$", color=TEAL, fontweight='bold', fontsize=9.5, ha='center')
            ax.axhline(2.0, color=TEAL, ls=":", alpha=0.6); ax.axhline(1.0, color=CORAL, ls=":", alpha=0.6)
            ax.set_xlim(0, 56); ax.set_ylim(0.82, 2.28)
            ax.set_xlabel("Node Degree $d$ (Scalability Cost)", fontsize=10, fontweight='bold')
            ax.set_ylabel(r"Amplification Exponent $\beta$ (Error $\sim 1/n^\beta$)", fontsize=10, fontweight='bold')
            ax.set_title("Privacy, Utility & Scalability Are Compatible!", fontsize=11.5, fontweight='bold', color=INK)
            ax.grid(True, ls=":", alpha=0.4)

        plt.tight_layout()
        save_fig(fig, f"s15_table1_topos_{step}")

# =========================================================================
# S17 : Muffliato-SGD (Algo 3) & Theorem 5/6 Bound (3 clicks)
# =========================================================================
def build_s17_dsgd():
    for step in (1, 2, 3):
        fig, ax = plt.subplots(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        ax.axis('off'); ax.set_xlim(0, 10); ax.set_ylim(0, 5)

        # Step 1: Objective + Variance assumptions
        ax.add_patch(mpatches.FancyBboxPatch((0.2, 3.6), 9.6, 1.2, boxstyle="round,pad=0.1", fc=WASH, ec=BLUE, lw=1.5))
        ax.text(5.0, 4.45, r"Decentralized Optimization:  $\min_{\theta \in \mathbb{R}^D} \phi(\theta) = \frac{1}{n}\sum_{v=1}^n \phi_v(\theta)$  ($\mu$-strongly convex, $L$-smooth, $\kappa = L/\mu$)",
                ha='center', fontsize=10.5, fontweight='bold', color=BLUE_D)
        ax.text(5.0, 3.92, r"Client Heterogeneity (Drift): $\|\nabla\phi_v(\theta^\star)\|^2 \leq \zeta_v^2$     |     SGD Noise: $\mathbb{E}\|\nabla\ell_v(\theta^\star, x_v)\|^2 \leq \rho_v^2$",
                ha='center', fontsize=9.8, color=INK)

        if step >= 2:
            # MSDA-inspired Alternation Diagram
            boxes = [
                (0.4, 2.0, 2.6, 1.0, BLUE_P, BLUE, "1. Local SGD Step\n" + r"$\hat{\theta}_v^t = \theta_v^t - \nu\nabla\ell_v$"),
                (3.7, 2.0, 2.6, 1.0, "#FEF3C7", AMBER, "2. Local Noise\n" + r"$+\, \mathcal{N}(0, \nu^2\sigma^2 I_D)$"),
                (7.0, 2.0, 2.6, 1.0, "#E6F5F3", TEAL, "3. K Gossip Rounds\nChebyshev (Algo 1)")
            ]
            for x, y, w, h, fc, ec, txt in boxes:
                ax.add_patch(mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", fc=fc, ec=ec, lw=1.8))
                ax.text(x + w/2, y + h/2, txt, ha='center', va='center', fontsize=9.5, fontweight='bold', color=INK)
            ax.annotate("", xy=(3.65, 2.5), xytext=(3.05, 2.5), arrowprops=dict(arrowstyle="->", color=INK, lw=2.2))
            ax.annotate("", xy=(6.95, 2.5), xytext=(6.35, 2.5), arrowprops=dict(arrowstyle="->", color=INK, lw=2.2))
            ax.text(5.0, 1.68, "Alternating K gossip steps per gradient reduces total leaked gradients!", ha='center', fontsize=9, fontweight='bold', color=GREY)

        if step >= 3:
            ax.add_patch(mpatches.FancyBboxPatch((0.2, 0.15), 9.6, 1.30, boxstyle="round,pad=0.1", fc="#F3EFFA", ec=VIOLET, lw=1.8))
            ax.text(5.0, 1.15, r"Theorem 5 & 6: Utility under Mean Privacy Loss $\bar{\varepsilon}_v \leq \varepsilon$", ha='center', fontsize=10, fontweight='bold', color=VIOLET)
            ax.text(5.0, 0.58, r"$\mathbb{E}[\phi(\tilde{\theta}_{\mathrm{out}}) - \phi(\theta^\star)] \;\leq\; \tilde{\mathcal{O}}\left(\frac{\alpha D \Delta_\phi^2}{\mu n^2 \varepsilon}\cdot\frac{d}{\sqrt{\lambda_W}} \;[\mathrm{Privacy:\ }1/n^2] \;+\; \frac{\bar{\rho}^2}{n L} \;[\mathrm{SGD\ Noise}]\right)$",
                    ha='center', fontsize=11.5, color=INK)

        plt.tight_layout()
        save_fig(fig, f"s17_dsgd_{step}")

# =========================================================================
# S18 : Paper Experiments Summary (Section 5 — Fig 1a, 1b, 1c) (3 clicks)
# =========================================================================
def build_s18_paper_exps():
    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        axes = [
            fig.add_axes([0.07, 0.16, 0.25, 0.68]),
            fig.add_axes([0.40, 0.16, 0.24, 0.68]),
            fig.add_axes([0.72, 0.16, 0.25, 0.68]),
        ]
        # Panel 1: Fig 1a Synthetic n=2048
        d_exp = np.arange(1, 11)
        d_grid = np.arange(1, 25)
        axes[0].plot([1, 25], [1.0, 1.0], color=CORAL, ls="--", lw=2, label="LDP")
        axes[0].plot(d_exp, 10 ** (-0.42 * (d_exp - 1)), color=BLUE, lw=2.5, label="Exponential")
        axes[0].plot(d_exp[:8], 10 ** (-0.38 * (d_exp[:8] - 1)), color=TEAL, lw=2.2, label="Erdős-Rényi")
        axes[0].plot(d_grid, 10 ** (-0.16 * (d_grid - 1)), color=AMBER, lw=2.2, label="2D Grid")
        axes[0].set_yscale("log"); axes[0].set_ylim(1e-5, 2.5); axes[0].set_xlim(1, 25)
        axes[0].set_xlabel("Shortest Path Length", fontsize=8.5, fontweight='bold')
        axes[0].set_ylabel("Privacy Loss", fontsize=8.5, fontweight='bold')
        axes[0].set_title("Fig 1(a): Synthetic (n=2048)\nUp to 10⁵× amplification!", fontsize=9.2, fontweight='bold', color=BLUE_D)
        axes[0].legend(frameon=False, fontsize=7.5, loc="lower left"); axes[0].grid(True, ls=":", alpha=0.4)

        # Panel 2: Fig 1b Facebook Ego
        if step >= 2:
            cats = ["Same Cluster\n(Direct Friends)", "Adjacent\nCommunity", "Distant\nCommunities"]
            vals = [0.85, 0.14, 0.02]
            axes[1].bar(cats, vals, color=[CORAL, AMBER, TEAL], width=0.55, edgecolor=INK)
            axes[1].set_ylim(0, 1.05)
            axes[1].set_ylabel("Relative Privacy Loss", fontsize=8.5, fontweight='bold')
            axes[1].set_title("Fig 1(b): Facebook Ego Graph\nLeakage stays inside cluster!", fontsize=9.2, fontweight='bold', color=TEAL)
            axes[1].tick_params(axis='x', labelsize=7.2)
            axes[1].grid(axis='y', ls=":", alpha=0.4)
        else:
            axes[1].axis('off'); axes[1].text(0.5, 0.5, "Next: Real-World\nSocial Graphs", ha='center', va='center', fontsize=10, color=GREY_L, fontweight='bold')

        # Panel 3: Fig 1c UCI Housing Logistic Regression
        if step >= 3:
            iters = np.arange(0, 9)
            acc_central = 0.52 + 0.34 * (1 - np.exp(-0.55 * iters))
            acc_muff = 0.52 + 0.33 * (1 - np.exp(-0.50 * iters))
            acc_ldp = 0.52 + 0.06 * np.sin(iters)  # diverges / flat
            axes[2].plot(iters, acc_central, color=INK, lw=2.5, ls="--", label="Central DP")
            axes[2].plot(iters, acc_muff, color=BLUE, lw=2.8, label="Muffliato-GD")
            axes[2].plot(iters, acc_ldp, color=CORAL, lw=2.0, ls=":", label="LDP-GD")
            axes[2].set_ylim(0.45, 0.95)
            axes[2].set_xlabel("Iterations", fontsize=8.5, fontweight='bold')
            axes[2].set_ylabel("Test Accuracy", fontsize=8.5, fontweight='bold')
            axes[2].set_title("Fig 1(c): UCI Housing (n=4000)\nMatches Central DP!", fontsize=9.2, fontweight='bold', color=VIOLET)
            axes[2].legend(frameon=False, fontsize=7.5, loc="center right"); axes[2].grid(True, ls=":", alpha=0.4)
        else:
            axes[2].axis('off'); axes[2].text(0.5, 0.5, "Next: Real Data\nLogistic Regression", ha='center', va='center', fontsize=10, color=GREY_L, fontweight='bold')

        save_fig(fig, f"s18_paper_exps_{step}")

# =========================================================================
# S19 : Our Empirical Investigation (n=36 Simulator) (3 clicks)
# =========================================================================
def build_s19_our_exp():
    np.random.seed(42)
    n, T_max = 36, 35
    graphs = {
        'Ring (1D)': (nx.cycle_graph(n), CORAL),
        '2D Torus (6×6)': (nx.grid_2d_graph(6, 6, periodic=True), AMBER),
        'Expander (4-reg)': (nx.random_regular_graph(4, n, seed=42), TEAL)
    }
    J = np.ones((n, n)) / n
    data = {}
    cum_to_stop = {}
    t_stops = {}
    for name, (G, col) in graphs.items():
        A = nx.to_numpy_array(G)
        d_max = np.max(np.sum(A, axis=1))
        W = A / (d_max + 1.0)
        np.fill_diagonal(W, 1.0 - np.sum(W, axis=1))
        Wt = np.eye(n)
        non_n = [v for v in range(n) if v != 0 and A[0, v] == 0]
        neigh = [v for v in range(n) if A[0, v] > 0]
        ld, ln = [], []
        cum_d, t_stop = 0.0, None
        for t in range(1, 260):
            Wt = Wt @ W
            sl = np.zeros(n)
            for v in range(n):
                for w in np.where(A[v, :] > 0)[0]:
                    sl[v] += (Wt[0, w] ** 2) / np.sum(Wt[:, w] ** 2)
            md = float(np.mean(sl[non_n]))
            mn = float(np.mean(sl[neigh]))
            if t < T_max:
                ld.append(md); ln.append(mn)
            if t_stop is None:
                cum_d += md
                if np.linalg.norm(Wt - J, 'fro') / np.linalg.norm(np.eye(n) - J, 'fro') < 0.05:
                    t_stop = t
        data[name] = (col, ld, ln)
        cum_to_stop[name] = cum_d
        t_stops[name] = t_stop or 260

    for step in (1, 2, 3):
        fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor=PAPER)
        ax1 = fig.add_axes([0.08, 0.16, 0.39, 0.70])
        ax2 = fig.add_axes([0.57, 0.16, 0.39, 0.70])

        names = list(graphs.keys())
        vals = [cum_to_stop[nm] for nm in names]
        cols = [graphs[nm][1] for nm in names]
        bars = ax1.bar(names, vals, color=cols, edgecolor=INK, lw=1.2, width=0.55)
        for b, nm, v in zip(bars, names, vals):
            ax1.text(b.get_x() + b.get_width()/2, v + max(vals)*0.03,
                     f"{v:.2f}\n($T_{{stop}}={t_stops[nm]}$)", ha='center', va='bottom', fontsize=8.5, fontweight='bold', color=INK)
        ax1.set_ylim(0, max(vals) * 1.24)
        ax1.set_title("1. Total Leakage to Reach Consensus (n=36)", fontsize=10, fontweight='bold', color=INK)
        ax1.set_ylabel("Cumulative Distant Leakage (Thm 1)", fontsize=9.2, fontweight='bold')
        ax1.tick_params(axis='x', labelsize=8.5)
        ax1.grid(axis='y', ls=":", alpha=0.4)

        if step >= 2:
            _, ld_e, ln_e = data['Expander (4-reg)']
            ax2.plot(range(1, T_max), ln_e, color=CORAL, lw=2.5, label="Direct Neighbor (Static Expander)")
            ax2.plot(range(1, T_max), ld_e, color=TEAL, lw=2.5, label="Distant Node (Static Expander)")
            if step == 3:
                q = 4.0 / n
                dyn = [q * ln_e[i] + (1 - q) * ld_e[i] for i in range(len(ld_e))]
                ax2.plot(range(1, T_max), dyn, color=BLUE, lw=2.8, ls="--", label="Dynamic Erdős-Rényi (Mean)")
            ax2.set_title("2. Exposing & Fixing the Static Neighbor Gap", fontsize=10, fontweight='bold', color=INK)
            ax2.set_xlabel("Iterations $t$", fontsize=9.5, fontweight='bold')
            ax2.set_ylabel("Per-Step Normalized Leakage", fontsize=9.2, fontweight='bold')
            ax2.legend(frameon=False, fontsize=8.2, loc="upper right"); ax2.grid(True, ls=":", alpha=0.4)
        else:
            ax2.axis('off')
            ax2.text(0.5, 0.5, "Next: What happens to\na DIRECT neighbor?", ha='center', va='center', fontsize=11, fontweight='bold', color=CORAL)

        save_fig(fig, f"s19_our_exp_{step}")

# =========================================================================
# ANNEXES A1 - A5 (Full Mathematical Proofs & Deep Dives)
# =========================================================================
def build_annexes():
    # A1: Proof of Rényi -> KL & Markov Conversion
    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H), facecolor=PAPER); ax.axis('off')
    lines = [
        ("1. Limit α → 1 recovers Kullback–Leibler (L'Hôpital's Rule):", BLUE_D, 11, True, 0.90),
        (r"$\lim_{\alpha \to 1} \frac{\ln \int p(z)^\alpha q(z)^{1-\alpha}dz}{\alpha - 1} = \left.\frac{d}{d\alpha}\int p^\alpha q^{1-\alpha}dz\right|_{\alpha=1} = \int p(z)\ln\frac{p(z)}{q(z)}dz = D_{\mathrm{KL}}(P\|Q)$", INK, 10.5, False, 0.77),
        ("2. Markov Inequality Conversion from (α, D_α)-RDP to (ε, δ)-DP (Mironov 2017):", TEAL, 11, True, 0.58),
        (r"Let privacy loss $L(z) = \ln(p(z)/q(z))$.  By definition, $\mathbb{E}_{z\sim Q}[e^{(\alpha-1)L(z)}] = e^{(\alpha-1)D_\alpha}$.", INK, 10, False, 0.46),
        (r"By Markov:  $\mathbb{P}(L(z) > \varepsilon') = \mathbb{P}\left(e^{(\alpha-1)L(z)} > e^{(\alpha-1)\varepsilon'}\right) \leq \frac{e^{(\alpha-1)D_\alpha}}{e^{(\alpha-1)\varepsilon'}} = e^{(\alpha-1)(D_\alpha - \varepsilon')} = \delta$", INK, 10.5, False, 0.31),
        (r"Solving for $\varepsilon'$ gives:   $\varepsilon' = D_\alpha + \frac{\ln(1/\delta)}{\alpha - 1}$   $\Longrightarrow$   $\varepsilon^*(\delta) = \min_{\alpha > 1}\left(D_\alpha + \frac{\ln(1/\delta)}{\alpha - 1}\right)$", BLUE_D, 11.5, True, 0.13),
    ]
    for txt, col, sz, bld, y in lines:
        ax.text(0.03, y, txt, fontsize=sz, color=col, fontweight='bold' if bld else 'normal', va='center')
    save_fig(fig, "a01_rdp_markov")

    # A2: Proof of Chebyshev Critical Damping gamma(lambda_W)
    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H), facecolor=PAPER); ax.axis('off')
    lines = [
        ("1. Minimax Polynomial Problem on Error Spectrum [-1+λ_W, 1-λ_W]:", BLUE_D, 11, True, 0.90),
        (r"We seek degree-$t$ polynomial $P_t(W)$ preserving consensus ($P_t(1)=1$) minimizing $\max_{\lambda \in [-1+\lambda_W, 1-\lambda_W]} |P_t(\lambda)|$.", INK, 10, False, 0.78),
        ("2. Second-Order Recursion & Characteristic Equation:", VIOLET, 11, True, 0.62),
        (r"$P_{t+1}(\lambda) = \gamma \lambda P_t(\lambda) + (1 - \gamma) P_{t-1}(\lambda) \;\Longrightarrow\; r^2 - (\gamma\lambda)r - (1-\gamma) = 0$", INK, 11, False, 0.49),
        ("3. Critical Damping Condition (Zero Discriminant at Spectrum Edge λ_max = 1 - λ_W):", TEAL, 11, True, 0.34),
        (r"$\Delta(\lambda_{\max}) = \gamma^2(1-\lambda_W)^2 + 4(1-\gamma) = 0 \;\Longrightarrow\; \gamma = 2\frac{1 - \sqrt{\lambda_W(1-\lambda_W/4)}}{(1-\lambda_W/2)^2} \in (1, 2)$", BLUE_D, 11.5, True, 0.18),
        (r"Resulting contraction rate: $|r| = \sqrt{\gamma - 1} \approx e^{-\sqrt{2\lambda_W}}$  (square-root speedup over $e^{-\lambda_W}$!)", INK, 10, False, 0.05),
    ]
    for txt, col, sz, bld, y in lines:
        ax.text(0.03, y, txt, fontsize=sz, color=col, fontweight='bold' if bld else 'normal', va='center')
    save_fig(fig, "a02_cheb_proof")

    # A3: Reconciling Table 1's C=1 Paradox in Algorithm 2
    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H), facecolor=PAPER); ax.axis('off')
    lines = [
        ("Why does Algo 2's C-Torus formula n^{2 - 2/C} give n⁰ = 1 at C = 1, while Ring says 1/n?", CORAL, 11, True, 0.90),
        (r"1. Algo 2 general utility: $\tilde{\mathcal{O}}\left(\frac{\alpha\Delta^2}{n^2 \varepsilon \lambda(p)}\right)$ with $\lambda(p) = \frac{2\lambda_W}{n}$ and $C$-Torus $\lambda_W = \Theta(n^{-2/C})$.", INK, 10, False, 0.74),
        (r"2. Substituting yields asymptotic rate $\propto 1 / n^{2 - 2/C}$ — valid ONLY when mixing beats noise accumulation ($C \geq 2$).", INK, 10, False, 0.60),
        (r"3. At $C = 1$ (1D Ring): unaccelerated single-edge gossip takes $\mathcal{O}(n^3)$ steps — ZERO amplification occurs!", CORAL, 10.5, True, 0.44),
        (r"4. Physical LDP Safety Floor: initial local Gaussian noise $\eta_v \sim \mathcal{N}(0,\sigma^2)$ ALWAYS guarantees at least", TEAL, 10.5, True, 0.28),
        (r"$\mathrm{Var}\left(\frac{1}{n}\sum_v (x_v + \eta_v)\right) = \frac{\sigma^2}{n} \sim \tilde{\mathcal{O}}\left(\frac{\alpha\Delta^2}{n\varepsilon}\right)$ — hence the Ring column reports the LDP floor!", INK, 10.5, False, 0.14),
    ]
    for txt, col, sz, bld, y in lines:
        ax.text(0.03, y, txt, fontsize=sz, color=col, fontweight='bold' if bld else 'normal', va='center')
    save_fig(fig, "a03_ring_paradox")

    # A4: Theorem 1 Proof Sketch (Gaussian Mechanism + Post-Processing)
    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H), facecolor=PAPER); ax.axis('off')
    lines = [
        ("Proof Sketch of Theorem 1 (Appendix B — Cyffers et al., NeurIPS 2022):", BLUE_D, 11, True, 0.90),
        (r"1. At step $t$, neighbor $w$ sends $x_w^t = [W_{0:t}(x + \eta)]_w = (W_{0:t})_{u,w} x_u + \sum_{k\ne u}(W_{0:t})_{k,w} x_k + \sum_{k=1}^n (W_{0:t})_{k,w}\eta_k$.", INK, 9.8, False, 0.74),
        (r"2. Sensitivity wrt $x_u \to x'_u$ (Assumption 1, $\|x_u - x'_u\| \leq \Delta$):  $\Delta_{u,w}^t = |(W_{0:t})_{u,w}| \cdot \Delta$.", BLUE, 10, True, 0.58),
        (r"3. Accumulated independent Gaussian noise variance at $w$:  $\mathrm{Var}\left(\sum_k (W_{0:t})_{k,w}\eta_k\right) = \sigma^2 \|(W_{0:t})_w\|_2^2$.", TEAL, 10, True, 0.42),
        (r"4. Applying Gaussian RDP ($\alpha\Delta_{\mathrm{eff}}^2 / 2\sigma_{\mathrm{eff}}^2$) + RDP composition over all $w$ and $t \in \mathcal{P}_{\{v,w\}}^T$:", INK, 10, False, 0.27),
        (r"$f(u,v) = \frac{\alpha\Delta^2}{2\sigma^2}\sum_{w}\sum_{t} \frac{(W_{0:t})_{u,w}^2}{\|(W_{0:t})_w\|_2^2}$   (Accelerated Chebyshev = deterministic post-processing, same privacy!)", BLUE_D, 11, True, 0.12),
    ]
    for txt, col, sz, bld, y in lines:
        ax.text(0.03, y, txt, fontsize=sz, color=col, fontweight='bold' if bld else 'normal', va='center')
    save_fig(fig, "a04_thm1_proof")

    # A5: Complete Notation Cheat Sheet
    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H), facecolor=PAPER); ax.axis('off')
    cols = ["Symbol", "Definition", "Intuition / Role"]
    rows = [
        [r"$\alpha > 1$", "Rényi divergence order", "Free parameter optimized for tightest (ε, δ)-DP"],
        [r"$\delta \ll 1/n$", "Failure probability", "Residual catastrophic leak risk (Markov tail)"],
        [r"$\varepsilon_{u\to v}^T, \bar{\varepsilon}_v, \bar{\varepsilon}$", "Pairwise / Node / Global loss", "Privacy leakage at 3 granularity levels"],
        [r"$\lambda_W = 1 - |\lambda_2|$", "Spectral gap of W", "Mixing speed; t_rel = 1/λ_W is relaxation time"],
        [r"$\gamma \in (1, 2)$", "Chebyshev momentum", "Critical damping: γ→2 (slow), γ→1 (expander)"],
        [r"$C$-Torus", "C-dimensional periodic grid", "Ring (C=1), Donut (C=2), Error ~ 1/n^{2-1/C}"],
        [r"$\zeta_v^2, \; \rho_v^2$", "Heterogeneity & SGD variance", "Client drift (non-IID) vs mini-batch sampling noise"],
        [r"$\mu, L, \kappa=L/\mu$", "Strong convexity & smoothness", "Optimization geometry (larger μ = better privacy-utility)"]
    ]
    tbl = ax.table(cellText=rows, colLabels=cols, loc='center', cellLoc='left', colColours=[BLUE_P]*3, colWidths=[0.20, 0.30, 0.50])
    tbl.auto_set_font_size(False); tbl.set_fontsize(9.2); tbl.scale(1.0, 1.85)
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor(GREY_L)
        if r == 0: cell.set_text_props(weight='bold', color=BLUE_D)
        if c == 0 and r > 0: cell.set_text_props(weight='bold', color=INK)
    ax.set_title("Complete Notation & Parameters Cheat Sheet", fontsize=11.5, fontweight='bold', color=INK, pad=6)
    save_fig(fig, "a05_cheatsheet")

if __name__ == "__main__":
    build_s04_chasm()
    build_s05_ldp_vs_view()
    build_s06_pndp_rdp()
    build_s07_gossip_steps()
    build_s08_theorem1()
    build_s10_spectral_gap()
    build_s11_chebyshev()
    build_s13_sync_vs_rand()
    build_s14_topos()
    build_s15_table1_topos()
    build_s17_dsgd()
    build_s18_paper_exps()
    build_s19_our_exp()
    build_annexes()
    print("ALL 41 progressive visual figures + 5 proof annexes generated cleanly!")

def build_extra_annexes():
    # A5: Intuitive Proof of Corollary 1 (Matrix -> Random Walk)
    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H), facecolor=PAPER); ax.axis('off')
    lines = [
        ("Intuitive Proof of Corollary 1: Why Pairwise Leakage = Random Walk Probability²", BLUE_D, 11, True, 0.90),
        (r"1. For a fixed symmetric doubly-stochastic matrix $W$, entry $(W^t)_{u,w}$ IS the exact probability", INK, 10, False, 0.76),
        (r"    that a random walk starting at $X^0 = u$ lands on $w$ after $t$ hops:  $(W^t)_{u,w} = \mathbb{P}(X^t = w \mid X^0 = u)$.", BLUE, 10, True, 0.65),
        (r"2. By Cauchy-Schwarz on the stochastic column $w$:  $\|(W^t)_w\|_2^2 = \sum_{k=1}^n (W^t)_{k,w}^2 \geq \frac{1}{n}\left(\sum_{k=1}^n (W^t)_{k,w}\right)^2 = \frac{1}{n}$.", TEAL, 10, True, 0.50),
        (r"3. Since observer $v$ only listens to neighbors $w$ with weight $W_{v,w}$:  $\sum_{w\in\mathcal{N}(v)} W_{v,w}(W^t)_{u,w} = (W^{t+1})_{u,v}$.", INK, 10, False, 0.35),
        (r"4. Substituting into Theorem 1 bounds the SNR ratio directly by:", VIOLET, 10, True, 0.22),
        (r"$\varepsilon_{u\to v}^T(\alpha) \leq \frac{\alpha\Delta^2 n}{2\sigma^2} \max_{\{v,w\}\in\mathcal{E}} W_{v,w}^{-2} \sum_{t=1}^T \mathbb{P}(X^t = v \mid X^0 = u)^2$   (Zero leakage for $t < \mathrm{dist}(u,v)$!)", BLUE_D, 11, True, 0.09),
    ]
    for txt, col, sz, bld, y in lines:
        ax.text(0.03, y, txt, fontsize=sz, color=col, fontweight='bold' if bld else 'normal', va='center')
    save_fig(fig, "a05_cor1_intuition")

    # A6: Intuitive Proof of Theorem 4 (Dynamic Erdős-Rényi)
    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H), facecolor=PAPER); ax.axis('off')
    lines = [
        ("Intuitive Proof of Theorem 4: Dynamic Erdős-Rényi Graphs G(n, q)", BLUE_D, 11, True, 0.90),
        (r"1. Each edge $\{u, v\}$ is sampled independently with probability $q = \frac{c \ln n}{n}$ ($c > 1$, connectivity threshold).", INK, 10, False, 0.76),
        (r"2. Event A (Prob $q \ll 1$): $u$ and $v$ are direct neighbors $\Rightarrow$ no graph mixing $\Rightarrow$ baseline LDP loss $\frac{\alpha\Delta^2}{2\sigma^2}$.", CORAL, 10, True, 0.61),
        (r"3. Event B (Prob $1 - q \approx 1$): $u$ and $v$ are NOT neighbors. Because $G(n,q)$ is a strong expander ($d_v = O(\ln n)$, $\lambda_W \approx 1$),", TEAL, 10, True, 0.46),
        (r"    weak convexity of Rényi divergence averages over all non-neighbor paths, diluting sensitivity by $1/(n - d_v)$:", INK, 9.8, False, 0.35),
        (r"    $\varepsilon_{u\to v}^T \leq \frac{\alpha\Delta^2 T d_v}{\sigma^2 (n - d_v)}$  (matches Central DP up to logarithmic degree $d_v = O(\ln n)$!).", BLUE_D, 10.5, True, 0.22),
        (r"4. Across $R$ D-SGD rounds with fresh graphs $G_t$, direct-neighbor rounds occur only $qR \ll R$ times: risk is smoothed!", VIOLET, 10, True, 0.08),
    ]
    for txt, col, sz, bld, y in lines:
        ax.text(0.03, y, txt, fontsize=sz, color=col, fontweight='bold' if bld else 'normal', va='center')
    save_fig(fig, "a06_thm4_intuition")

    # A7: Intuitive Proof of Theorems 5 & 6 (D-SGD Excess Risk Split)
    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H), facecolor=PAPER); ax.axis('off')
    lines = [
        ("Intuitive Proof of Theorems 5 & 6: Why Muffliato-SGD Matches Central DP", BLUE_D, 11, True, 0.90),
        (r"1. Alternating 1 local SGD step with $K = \tilde{O}(1/\sqrt{\lambda_W})$ Chebyshev gossip rounds ensures consensus error stays below noise.", INK, 9.8, False, 0.76),
        (r"2. After $T^{\mathrm{stop}} = \tilde{O}(\kappa)$ outer rounds, strong convexity $\mu$ contracts optimization error to:", BLUE, 10, True, 0.62),
        (r"    $\mathbb{E}[\phi(\tilde{\theta}_{\mathrm{out}}) - \phi(\theta^\star)] = \tilde{\mathcal{O}}\left(\frac{D \sigma^2 + \bar{\rho}^2}{\mu n T^{\mathrm{stop}}}\right) = \tilde{\mathcal{O}}\left(\frac{D \sigma^2}{\mu n T^{\mathrm{stop}}} + \frac{\bar{\rho}^2}{n L}\right)$  (since $\kappa = L/\mu$).", INK, 10.5, False, 0.49),
        (r"3. Setting noise variance $\sigma^2$ via Theorem 6 to enforce mean privacy loss $\bar{\varepsilon}_v \leq \varepsilon$ over $T^{\mathrm{stop}} K$ rounds:", TEAL, 10, True, 0.34),
        (r"    $\sigma^2 \propto \frac{\alpha \Delta_\phi^2 T^{\mathrm{stop}} d}{n \varepsilon \sqrt{\lambda_W}}$  $\Rightarrow$  $T^{\mathrm{stop}}$ cancels out and $n \times n = n^2$ appears in the denominator!", VIOLET, 10.5, True, 0.21),
        (r"4. Final Split:  $\tilde{\mathcal{O}}\left(\frac{\alpha D \Delta_\phi^2 d}{\mu n^2 \varepsilon \sqrt{\lambda_W}} + \frac{\bar{\rho}^2}{n L}\right)$ — Privacy term scales as $1/n^2$ (beats $1/n$ SGD noise for large $n$!).", BLUE_D, 10.5, True, 0.07),
    ]
    for txt, col, sz, bld, y in lines:
        ax.text(0.03, y, txt, fontsize=sz, color=col, fontweight='bold' if bld else 'normal', va='center')
    save_fig(fig, "a07_thm56_intuition")

if __name__ == "__main__":
    build_extra_annexes()
    print("Extra intuitive proof annexes A5, A6, A7 generated!")
