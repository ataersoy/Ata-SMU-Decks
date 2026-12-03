"""Schematic of the local thermal resistivity r_qq(x) and its two integration domains.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_rqq_domain_schematic.py

Writes figures/rqq_domain_schematic.{pdf,png} (the slide figure) and figures/shape_check.png
(the schematic against the 15 nW profile, both normalized by their peak). The curve is an
analytic shape fitted to the 15 nW profile from the liquid through the peak; only its slow
vapor tail is compressed so that x_f fits on the axis. Axes carry no numbers: x is in units of
the interface width x_v - x_l and r_qq in units of its peak. The 15 nW profile is read, not
changed.
"""

import csv
import hashlib
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.legend_handler import HandlerTuple  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

PROFILE = Path(
    "/projects/abeskok/SMUNano/ataersoy_storage/aersoy/paper2-ata-interface-vapor/tasks/"
    "task049-p33-unheld-vapor-branch-preview/figs/figures/local_rqq/local_rqq_nw15.csv"
)
OUT = Path(__file__).resolve().parent / "figures"

BLUE, RED, TEAL, GREY = "#354CA1", "#CC0035", "#59C3C3", "#4C4842"

# Interface width = 1 (x_l = 0, x_v = 1; 35 Angstrom in the dissertation).
X_L, X_V, X_F = 0.0, 1.0, 3.6  # x_f is not to scale (587 Angstrom = 16.8 widths at 15 nW)
R_B = 0.184  # far-field r_qq / peak at 15 nW (3.29e-3 / 1.79e-2)

# Fit to the normalized 15 nW profile on -0.54 <= x <= 2.8 (rms 0.0034 of the peak).
FIT = dict(r_l=0.0493, x_s=0.7494, w_s=0.0266, a=1.7437, x_r=0.665, w_r=0.0663, l_1=0.1491, b=0.103, l_2=4.6797)
# The schematic keeps the fit and shortens only the slow vapor decay l_2.
SCHEMATIC = dict(FIT, l_2=0.75)


def sigmoid(u):
    return 1.0 / (1.0 + np.exp(-u))


def r_qq(x, p):
    """Liquid level -> far-field level step, a skewed peak, and a slow vapor-side excess."""
    rise = sigmoid((x - p["x_r"]) / p["w_r"])
    step = (R_B - p["r_l"]) * sigmoid((x - p["x_s"]) / p["w_s"])
    peak = p["a"] * rise * np.exp(-(x - p["x_r"]) / p["l_1"])
    tail = p["b"] * rise * np.exp(-(x - p["x_r"]) / p["l_2"])
    return p["r_l"] + step + peak + tail


def style():
    plt.rcParams.update({
        "font.family": "STIXGeneral",
        "mathtext.fontset": "stix",
        "font.size": 14,
        "hatch.linewidth": 1.1,
        "pdf.fonttype": 42,
    })


def schematic():
    x = np.linspace(-0.75, 4.25, 2001)
    r = r_qq(x, SCHEMATIC)
    r = r / r.max()

    fig, ax = plt.subplots(figsize=(4.8, 4.3))
    fig.subplots_adjust(left=0.07, right=0.97, bottom=0.11, top=0.88)
    ax.set_xlim(-0.8, 4.45)
    ax.set_ylim(-0.02, 1.12)
    ax.axis("off")

    inside = (x >= X_L) & (x <= X_V)
    vapor = (x >= X_V) & (x <= X_F)
    ax.fill_between(x[inside], 0, r[inside], facecolor=BLUE, alpha=0.38, linewidth=0)
    ax.fill_between(x[vapor], 0, r[vapor], facecolor=TEAL, alpha=0.30, edgecolor=TEAL, hatch="...", linewidth=0)
    ax.plot(x, r, color=RED, lw=2.2, solid_capstyle="round", zorder=4)

    # Far-field level r_b.
    ax.plot([X_F - 0.35, 4.25], [R_B, R_B], color=GREY, lw=1.0, ls=(0, (4, 3)), zorder=3)
    ax.text(4.28, R_B, r"$r_b$", va="center", ha="left", fontsize=15)

    # Boundaries and their labels under the axis.
    for xb, name in ((X_L, r"$x_l$"), (X_V, r"$x_v$"), (X_F, r"$x_f$")):
        ax.plot([xb, xb], [0, 1.02], color=GREY, lw=0.9, ls=(0, (5, 3)), zorder=2)
        ax.text(xb, -0.045, name, ha="center", va="top", fontsize=16)

    # Region names above the plot.
    top = 1.045
    for xc, name in (
        (-0.40, "bulk\nliquid"),
        (0.5, "interface"),
        ((X_V + X_F) / 2, "conductive\nvapor"),
        (4.03, "far-field\nvapor"),
    ):
        ax.text(xc, top, name, ha="center", va="bottom", fontsize=14, color=GREY, linespacing=0.95)

    # Axes as arrows, without numbers.
    arrow = dict(arrowstyle="-|>", color="black", lw=1.1, mutation_scale=12)
    ax.annotate("", xy=(4.45, 0), xytext=(-0.8, 0), arrowprops=arrow, annotation_clip=False)
    ax.annotate("", xy=(-0.8, 1.0), xytext=(-0.8, 0), arrowprops=arrow, annotation_clip=False)
    ax.text(4.42, -0.045, r"$x$", ha="right", va="top", fontsize=16)
    ax.text(-0.72, 0.97, r"$r_{qq}(x)$", ha="left", va="top", fontsize=16)

    handles = [Patch(facecolor=BLUE, alpha=0.38, linewidth=0),
               (Patch(facecolor=BLUE, alpha=0.38, linewidth=0),
                Patch(facecolor=TEAL, alpha=0.30, edgecolor=TEAL, hatch="...", linewidth=0))]
    labels = [r"$R_{qq}^{\mathrm{int}}$", r"$R_{qq}^{\mathrm{eff}} = R_{qq}(x_f)$"]
    ax.legend(handles, labels, handler_map={tuple: HandlerTuple(ndivide=None, pad=0)},
              loc="upper right", bbox_to_anchor=((X_F - 0.08 + 0.8) / 5.25, 0.80), frameon=True,
              fancybox=False, framealpha=1.0, edgecolor=GREY, fontsize=15, handlelength=2.0,
              handleheight=1.0, borderpad=0.5)

    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"rqq_domain_schematic.{ext}", dpi=300, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)


def shape_check():
    xs, rs = [], []
    with PROFILE.open() as handle:
        for row in csv.DictReader(handle):
            xs.append(float(row["x_A"]) / 35.0)
            rs.append(float(row["rqq_m_s_J-1_K-1"]))
    xd, rd = np.array(xs), np.array(rs)
    rd = rd / rd.max()
    x = np.linspace(-0.55, 2.86, 1000)

    fig, ax = plt.subplots(figsize=(6.0, 3.8))
    ax.plot(xd, rd, "o", ms=3.5, color=GREY, label="15 nW profile (Paper 2 / dissertation)")
    ax.plot(x, r_qq(x, FIT) / r_qq(x, FIT).max(), color=BLUE, lw=1.4, label="analytic fit")
    ax.plot(x, r_qq(x, SCHEMATIC) / r_qq(x, SCHEMATIC).max(), color=RED, lw=1.8, label=r"schematic ($\ell_2$ shortened)")
    for xb in (X_L, X_V):
        ax.axvline(xb, color=GREY, lw=0.8, ls="--")
    ax.axhline(R_B, color=GREY, lw=0.8, ls=":")
    ax.set_xlabel(r"$(x - x_l)\,/\,35\ \mathrm{\AA}$")
    ax.set_ylabel(r"$r_{qq}\,/\,r_{qq}^{\max}$")
    ax.legend(fontsize=11, frameon=False)
    sha = hashlib.sha256(PROFILE.read_bytes()).hexdigest()[:12]
    ax.set_title(f"Shape check (profile sha256 {sha}…)", fontsize=11)
    fig.tight_layout()
    fig.savefig(OUT / "shape_check.png", dpi=200)
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    style()
    schematic()
    shape_check()
    x = np.linspace(-0.75, 4.25, 20001)
    r = r_qq(x, SCHEMATIC)
    r = r / r.max()
    print(f"schematic peak at x = {x[r.argmax()]:.3f} x_v; r(x_v) = {np.interp(X_V, x, r):.3f}; "
          f"r(x_f) - r_b = {np.interp(X_F, x, r) - R_B:.4f}")


if __name__ == "__main__":
    main()
