"""Figure: which input branch each task's model leans on.

All four panels come from the K-mer Full models, the only configuration for which the
explanation analyses were run, and from the version that still receives the curated
subcellular location.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

OUT = Path(__file__).resolve().parent
for f in Path("/usr/share/fonts/truetype/liberation").glob("LiberationSans-*.ttf"):
    font_manager.fontManager.addfont(str(f))

plt.rcParams.update({
    "font.family": "Liberation Sans", "font.size": 7.5,
    "axes.titlesize": 7.5, "axes.labelsize": 7.5,
    "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.6, "axes.edgecolor": "#6B6B6B",
    "xtick.color": "#444444", "ytick.color": "#444444",
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 0,
    "pdf.fonttype": 42,
})

INK, GRID = "#222222", "#E6E6E6"
SEQ, GO, TEXT, NUM, FLAG = "#0072B2", "#009E73", "#E69F00", "#CC79A7", "#D55E00"
CM = 1 / 2.54


def hbars(ax, labels, values, colours, xlabel, title, xlim=None, fmt="{:.3f}", pad=None):
    y = range(len(labels))
    ax.barh(list(y), values, color=colours, height=0.62, zorder=2)
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels)
    ax.invert_yaxis()
    ax.set_xlabel(xlabel, color=INK)
    ax.set_title(title, loc="left", color=INK, pad=5)
    if xlim:
        ax.set_xlim(*xlim)
    span = ax.get_xlim()[1] - ax.get_xlim()[0]
    off = pad if pad is not None else span * 0.015
    for yi, v in zip(y, values):
        ax.text(v + off, yi, fmt.format(v), va="center", ha="left",
                fontsize=6.6, color=INK)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.xaxis.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)


fig, axes = plt.subplots(2, 2, figsize=(16.5 * CM, 10.4 * CM))

# (a) Localisation: which branch the prediction depends on.
hbars(axes[0][0],
      ["UniProt text", "Sequence", "UniProt numeric", "GO graph"],
      [0.297, 0.019, 0.007, 0.005],
      [TEXT, SEQ, NUM, GO],
      "Mean absolute change in predicted probability",
      "(a) Localisation: branch removed", xlim=(0, 0.36))

# (b) Localisation: which text field, one at a time.
fields = ["Subcellular location", "Domain names", "Lipidation types", "TM ranges",
          "Signal range", "Topological domain", "Transit range"]
acc = [78.04, 98.82, 98.64, 98.64, 98.64, 98.64, 98.64]
hbars(axes[0][1], fields, acc,
      [FLAG] + [TEXT] * 6,
      "Test accuracy after removing the field (%)",
      "(b) Localisation: one text field removed",
      xlim=(70, 103), fmt="{:.2f}", pad=0.6)
axes[0][1].axvline(98.64, color="#6B6B6B", lw=0.7, ls=(0, (1.5, 1.5)), zorder=3)
axes[0][1].text(98.3, -0.62, "no removal", ha="right", va="center",
                fontsize=6.3, color="#6B6B6B")

# (c) EC numbers: branch removed, threshold-free.
hbars(axes[1][0],
      ["None (full model)", "GO graph", "Sequence", "UniProt text", "UniProt numeric"],
      [0.1399, 0.0478, 0.1210, 0.1383, 0.1385],
      ["#6B6B6B", GO, SEQ, TEXT, NUM],
      "AUPRC on the test set",
      "(c) EC numbers: branch removed", xlim=(0, 0.175))

# (d) Secondary structure: GO occlusion, by structural class.
hbars(axes[1][1], ["Strand", "Helix", "Coil"], [21.67, 8.39, 4.65],
      [GO, GO, GO],
      "Residues whose predicted class changes (%)",
      "(d) Secondary structure: GO branch occluded",
      xlim=(0, 26), fmt="{:.2f}", pad=0.45)

fig.tight_layout(w_pad=2.2, h_pad=2.0)
fig.savefig(OUT / "fig_explain.pdf")
fig.savefig(OUT / "fig_explain_preview.png", dpi=200)
print("drawn")