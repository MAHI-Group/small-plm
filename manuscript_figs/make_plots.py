"""Draw the results summary and the localisation controls figures from the values reported in the paper."""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D

OUT = Path(__file__).resolve().parent

for f in Path("/usr/share/fonts/truetype/liberation").glob("LiberationSans-*.ttf"):
    font_manager.fontManager.addfont(str(f))

plt.rcParams.update({
    "font.family": "Liberation Sans",
    "font.size": 7.5,
    "axes.titlesize": 7.5,
    "axes.labelsize": 7.5,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "axes.linewidth": 0.6,
    "axes.edgecolor": "#6B6B6B",
    "xtick.color": "#444444",
    "ytick.color": "#444444",
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "pdf.fonttype": 42,
})

INK = "#222222"
GRID = "#E6E6E6"
ESM = "#0072B2"
KMER = "#56B4E9"
RULE = "#D55E00"
CM = 1 / 2.54


def half_range(sd):
    """For two runs, the sample SD is |a - b| / sqrt(2), so the runs lie at mean +/- SD / sqrt(2)."""
    return sd / math.sqrt(2)


def style_axis(ax):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.yaxis.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)


def results_figure():
    """Four tasks, two encoders. Panel (a) carries a fourth configuration."""
    panels = [
        ("(a) Localisation", "Weighted F1 score (%)", (70, 100),
         ["Seq.", "+GO", "Full", "Full\u2212SL"],
         {"ESM-2": [(92.46, 0.38), (92.27, 0.06), (96.85, 0.43), (91.83, 0.50)],
          "k-mer": [(78.26, 0.49), (75.90, 0.64), (98.80, 0.19), (87.69, 0.73)]}),
        ("(b) EC numbers", "Micro-averaged AUPRC", (0.0, 0.72),
         ["Seq.", "+GO", "Full"],
         {"ESM-2": [(0.624, 0.015), (0.626, 0.019), (0.636, 0.016)],
          "k-mer": [(0.046, 0.006), (0.169, 0.009), (0.172, 0.009)]}),
        ("(c) Abundance", "Spearman's \u03c1, clustered split", (0.50, 0.70),
         ["Seq.", "+GO", "Full"],
         {"ESM-2": [(0.645, 0.007), (0.644, 0.017), (0.639, 0.018)],
          "k-mer": [(0.525, 0.003), (0.540, 0.003), (0.541, 0.006)]}),
        ("(d) Secondary structure", "Accuracy on CB513 (%)", (54, 80),
         ["Seq.", "+GO", "Full"],
         {"ESM-2": [(76.98, 0.31), (77.02, 0.27), (76.88, 0.33)],
          "k-mer": [(56.19, 0.09), (56.78, 0.08), (57.28, 0.19)]}),
    ]
    style = {"ESM-2": dict(color=ESM, marker="o", ms=4.6, dx=-0.07),
             "k-mer": dict(color=KMER, marker="D", ms=4.0, dx=0.07)}

    fig, axes = plt.subplots(1, 4, figsize=(16.5 * CM, 5.6 * CM))
    for ax, (title, ylabel, ylim, cats, series) in zip(axes, panels):
        per_seed = False
        for name, values in series.items():
            st = style[name]
            xs, means = [], []
            for i, v in enumerate(values):
                x = i + st["dx"]
                if per_seed:
                    lo, hi = min(v), max(v)
                    mean = sum(v) / 2
                else:
                    mean, sd = v
                    half = half_range(sd) if sd else 0.0
                    lo, hi = mean - half, mean + half
                if hi > lo:
                    ax.plot([x, x], [lo, hi], color=st["color"], lw=1.4,
                            solid_capstyle="round", zorder=2)
                ax.plot(x, mean, marker=st["marker"], ms=st["ms"], mec="white", mew=0.9,
                        mfc=st["color"], ls="none", zorder=3)
                xs.append(x)
                means.append(mean)
            # the fourth point is a removal, not a further addition: dash that link
            if len(xs) == 4:
                ax.plot(xs[:3], means[:3], color=st["color"], lw=0.9, alpha=0.55, zorder=1)
                ax.plot(xs[2:], means[2:], color=st["color"], lw=0.9, alpha=0.55,
                        ls=(0, (2.5, 1.6)), zorder=1)
            else:
                ax.plot(xs, means, color=st["color"], lw=0.9, alpha=0.55, zorder=1)
        ax.set_xticks(range(len(cats)))
        ax.set_xticklabels(cats)
        ax.set_xlim(-0.45, len(cats) - 0.55)
        ax.set_ylim(*ylim)
        ax.set_title(title, loc="left", color=INK, pad=4)
        ax.set_ylabel(ylabel, color=INK)
        style_axis(ax)
        ax.tick_params(axis="x", length=0)
    axes[0].axhline(92.46, color=ESM, lw=0.6, ls=(0, (1.2, 1.6)), alpha=0.8, zorder=0)

    handles = [
        Line2D([], [], color=ESM, marker="o", ms=4.6, mec="white", mew=0.9, lw=0.9,
               label="ESM-2 (8M)"),
        Line2D([], [], color=KMER, marker="D", ms=4.0, mec="white", mew=0.9, lw=0.9,
               label="k-mer encoder"),
        Line2D([], [], color="#6B6B6B", lw=0.9, ls=(0, (2.5, 1.6)),
               label="Full\u2212SL: subcellular location removed"),
    ]
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False,
               bbox_to_anchor=(0.5, 1.03), handletextpad=0.4, columnspacing=1.6)
    fig.tight_layout(rect=(0, 0, 1, 0.9), w_pad=1.2)
    fig.savefig(OUT / "fig_results.pdf")
    fig.savefig(OUT / "fig_results_preview.png", dpi=200)
    plt.close(fig)


def controls_figure():
    rows = [
        ("Knowledge only, no sequence", None),
        ("Transmembrane rule, no training", ("rule", 91.32, None)),
        ("Transmembrane or signal-peptide rule", ("rule", 70.41, None)),
        ("UniProt numeric features, random forest", ("rule", 62.64, 0.20)),
        ("ESM-2 encoder", None),
        ("ESM", ("esm", 92.50, 0.39)),
        ("ESM+GO+Bio (no UniProt branch)", ("esm", 92.19, 0.09)),
        ("Full", ("esm", 96.86, 0.42)),
        ("Full, subcellular location removed", ("esm", 91.89, 0.48)),
        ("Full, TM features removed\u2020", ("esm1", 97.52, None)),
        ("Full, TM and SP features removed\u2020", ("esm1", 97.02, None)),
        ("k-mer encoder", None),
        ("K-mer", ("kmer", 78.39, 0.62)),
        ("K-mer Full", ("kmer", 98.80, 0.19)),
        ("K-mer Full, subcellular location removed", ("kmer", 87.70, 0.74)),
    ]
    look = {"rule": (RULE, "s", 4.4), "esm": (ESM, "o", 4.8),
            "esm1": (ESM, "o", 4.8), "kmer": (KMER, "D", 4.2)}

    fig, ax = plt.subplots(figsize=(13.0 * CM, 8.2 * CM))
    y = 0
    ticks, labels = [], []
    for label, spec in rows:
        if spec is None:
            y -= 0.35 if y < 0 else 0
            ax.text(55.5, y, label, ha="left", va="center", fontsize=7,
                    color="#6B6B6B", fontweight="bold")
            y -= 0.9
            continue
        kind, val, sd = spec
        colour, marker, ms = look[kind]
        if sd is not None:
            h = half_range(sd)
            ax.plot([val - h, val + h], [y, y], color=colour, lw=1.4,
                    solid_capstyle="round", zorder=2)
        hollow = kind == "esm1"
        ax.plot(val, y, marker=marker, ms=ms, mfc="white" if hollow else colour,
                mec=colour if hollow else "white", mew=1.0 if hollow else 0.9,
                ls="none", zorder=3)
        ax.text(val + 0.9, y, f"{val:.2f}", ha="left", va="center", fontsize=6.8, color=INK)
        ticks.append(y)
        labels.append(label)
        y -= 1
    ax.axvline(92.50, color=ESM, lw=0.7, ls=(0, (1.2, 1.6)), alpha=0.75, zorder=0)
    ax.text(92.50, 0.95, "ESM, sequence only", ha="center", va="bottom",
            fontsize=6.4, color=ESM)
    ax.set_yticks(ticks)
    ax.set_yticklabels(labels)
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(55, 103)
    ax.set_ylim(y + 0.4, 1.6)
    ax.set_xlabel("Test accuracy (%)", color=INK)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.xaxis.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(OUT / "fig_controls.pdf")
    fig.savefig(OUT / "fig_controls_preview.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    results_figure()
    controls_figure()
