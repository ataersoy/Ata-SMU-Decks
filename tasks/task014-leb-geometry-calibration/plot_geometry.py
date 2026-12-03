"""The fits behind the LEB model's interface center and width, at slide size.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_geometry.py

Writes figures/leb_geometry.{pdf,png}: (a, b) the free-fit centers and widths of the dissertation's
fig:free_fit_geometry, (c) the second-step fits whose averages are the shared values. The data files
are read, not changed. The script first compares them with the numbers printed in Appendix A and
stops if they differ.
"""

import csv
import hashlib
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

P31 = Path("/work/projects/abeskok/SMUNano/ataersoy_storage/aersoy/paper2-ata-backup-2026-10-08.verification/p31-fixed-geometry")
TEST04 = P31 / "scratch-p31/aersoy/AliLAB/Paper1/DataProcessing_2/Figure_Generation/interface_resistivities/noq_versions/two_step/test-04"
FREE = TEST04 / "Paper-figures/task23-tanh-geometry-calibration/geometry-vs-nw/geometry_vs_nw.csv"
STEP2 = P31 / "archive_p3_task43_model_params.csv"
APPENDIX = Path("/projects/abeskok/SMUNano/ataersoy_storage/aersoy/PhD/Ata-PhD-Dissertation/src/supporting-information.tex")
OUT = Path(__file__).resolve().parent / "figures"

RATES = np.arange(12, 19)
BLUE, RED, INK, GREY = "#354CA1", "#CC0035", "#262626", "#4C4842"


def read(path):
    with path.open() as handle:
        rows = [r for r in csv.DictReader(handle) if int(r["nW"]) >= 12]
    assert [int(r["nW"]) for r in rows] == list(RATES), path
    print(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path}")
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}


def gate(free, step2):
    """Each number on the left is computed from the data; the string is how Appendix A prints it."""
    text = APPENDIX.read_text()
    checks = [
        (free["x0_h"].min(), 2, "between $14.96$ and $16.91"),
        (free["x0_h"].max(), 2, "between $14.96$ and $16.91"),
        (free["x0_T"].min(), 2, "between $20.72$ and $22.93"),
        (free["x0_T"].max(), 2, "between $20.72$ and $22.93"),
        ((free["x0_T"] - free["x0_h"]).mean(), 0, r"mean separation of $6\,"),
        (step2["x0_h_A"].mean(), 2, r"$x_0^{h}=15.80\,"),
        (step2["w_h_A"].mean(), 2, r"$w^{h}=7.99\,"),
    ]
    for value, digits, published in checks:
        ok = published in text and f"{value:.{digits}f}" in published
        print(f"gate {value:8.4f} in '{published}': {'ok' if ok else 'DIFFERS'}")
        if not ok:
            raise SystemExit("data and Appendix A differ")
    # The second step imposed the two relations.
    assert np.allclose(step2["x0_T_A"] - step2["x0_h_A"], 6.0) and np.allclose(step2["w_T_A"], step2["w_h_A"])
    d = free["x0_T"] - free["x0_h"]
    print(f"separation: mean {d.mean():.2f}, range {d.min():.2f}-{d.max():.2f} A")
    for k in ("w_h", "w_T"):
        print(f"{k}: mean {free[k].mean():.2f}, range {free[k].min():.2f}-{free[k].max():.2f}, standard errors {free['se_' + k].min():.2f}-{free['se_' + k].max():.2f} A")
    for k in ("x0_h_A", "w_h_A"):
        print(f"step 2 {k}: range {step2[k].min():.2f}-{step2[k].max():.2f} A")


def draw(free, step2):
    plt.rcParams.update({
        "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 17, "axes.linewidth": 0.9,
        "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True, "ytick.right": True, "pdf.fonttype": 42,
    })
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(12.5, 3.7))

    def series(ax, y, color, marker, err=None, mean=True):
        ax.errorbar(RATES, y, yerr=err, fmt=marker, color=color, ms=8, elinewidth=1.4, capsize=3.5, zorder=3)
        if mean:
            ax.axhline(y.mean(), color=color, lw=1.5, ls=(0, (5, 3)), zorder=1)

    for key, color, marker in (("h", BLUE, "s"), ("T", RED, "o")):
        series(a, free[f"x0_{key}"], color, marker, free[f"se_x0_{key}"])
        series(b, free[f"w_{key}"], color, marker, free[f"se_w_{key}"], mean=False)
    a.annotate("", (12.5, free["x0_T"].mean()), xytext=(12.5, free["x0_h"].mean()),
               arrowprops={"arrowstyle": "<->", "color": INK, "lw": 1.6, "shrinkA": 0, "shrinkB": 0})
    a.text(12.7, 18.8, r"mean separation 6 Å", va="center", color=INK)
    a.text(18.2, 24.0, r"temperature $x_0^T$", color=RED, ha="right", va="center")
    a.text(18.2, 13.7, r"enthalpy $x_0^h$", color=BLUE, ha="right", va="center")
    a.set(ylim=(12.5, 25), ylabel="Center (Å)", yticks=[14, 16, 18, 20, 22, 24])
    b.text(12.1, 11.2, r"temperature $w^T$", color=RED, va="center")
    b.text(18.2, 5.2, r"enthalpy $w^h$", color=BLUE, ha="right", va="center")
    b.set(ylim=(4.5, 12), ylabel="Width (Å)", yticks=[5, 6, 7, 8, 9, 10, 11])

    series(c, step2["x0_h_A"], BLUE, "s")
    series(c, step2["w_h_A"], BLUE, "D")
    c.text(18.2, 18.3, r"center $x_0^h$: average 15.80 Å", color=BLUE, ha="right", va="center")
    c.text(18.2, 10.2, r"width $w^h$: average 7.99 Å", color=BLUE, ha="right", va="center")
    c.set(ylim=(4.5, 20.5), ylabel="Center, width (Å)", yticks=[6, 9, 12, 15, 18])

    titles = ("(a) Step 1, free fits: centers", "(b) Step 1, free fits: widths", "(c) Step 2, constrained fits")
    for ax, title in zip((a, b, c), titles, strict=True):
        ax.set(xlim=(11.5, 18.5), xticks=RATES, xlabel="Heating/cooling rate (nW)")
        ax.set_title(title, loc="left", fontsize=17, fontweight="bold", pad=6)
    fig.subplots_adjust(left=0.05, right=0.995, bottom=0.175, top=0.91, wspace=0.2)
    OUT.mkdir(exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"leb_geometry.{ext}", dpi=200)


if __name__ == "__main__":
    free, step2 = read(FREE), read(STEP2)
    gate(free, step2)
    draw(free, step2)
