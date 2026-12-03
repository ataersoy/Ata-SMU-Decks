"""Slide-size versions of the dissertation's fig:rqq_cumulative_99, fig:rmumu_convergence and fig:rqmu_convergence.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_resistances.py

Writes figures/rqq_cumulative_row.{pdf,png} (local and cumulative thermal resistance at 9 and 15 nW,
side by side) and figures/convergence_nw15_row.{pdf,png} (entropy production and cross-coupling
resistance at 15 nW, side by side). Both are drawn at the size they have on the slide, so a font
size here is the size on the slide. The data are the files behind the dissertation's figures; they
are read, not changed. Before drawing, the script compares them with the dissertation's
Table tab:resistivity_matrix and stops if they differ.
"""

import csv
import hashlib
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

FIGS = Path(
    "/projects/abeskok/SMUNano/ataersoy_storage/aersoy/paper2-ata-interface-vapor/"
    "tasks/task049-p33-unheld-vapor-branch-preview/figs/figures"
)
RQQ = FIGS / "rqq_cumulative/rqq_cumulative_xf_nw9_nw15.csv"
RQQ_VALUES = FIGS / "rqq_cumulative/rqq_cumulative_xf_nw9_nw15_values.csv"
RMUMU = FIGS / "rmumu_entropy/rmumu_entropy_convergence_nw15.csv"
RMUMU_VALUES = FIGS / "rmumu_entropy/rmumu_entropy_convergence_nw15_values.csv"
RQMU = FIGS / "rqmu_convergence/rqmu_convergence_nw12_15_18.csv"
RQMU_VALUES = FIGS / "rqmu_convergence/rqmu_convergence_nw12_15_18_values.csv"
CHAPTER = Path("/projects/abeskok/SMUNano/ataersoy_storage/aersoy/PhD/Ata-PhD-Dissertation/src/coupled-resistivities.tex")
OUT = Path(__file__).resolve().parent / "figures"

X_V = 35.0  # vapor boundary, A from x_l
RATES = [3, 6, 9, 12, 13, 14, 15, 16, 17, 18]  # columns of the table
INK, GREY, GREEN, RED = "black", "#5A5A5A", "#1B7F2A", "#C0281F"
SIZE = (12.4, 3.85)  # inches, as placed on the slide
FONT = 17


def rows(path, **match):
    with path.open() as handle:
        return [r for r in csv.DictReader(handle) if all(r[k] == v for k, v in match.items())]


def columns(path, names, **match):
    found = rows(path, **match)
    return [np.array([float(r[n]) for r in found]) for n in names]


def load():
    qq = ("x_A", "r_qq_m_s_J-1_K-1", "A_m2_s_J-1_K-1")
    return {
        "qq9": columns(RQQ, qq, nW="9"),
        "qq15": columns(RQQ, qq, nW="15"),
        "mm": columns(RMUMU, ("x_minus_x_l_A", "r_mumu_J_m_s_kg-2_K-1", "R_mumu_over_R_mumu_tot")),
        "qm": columns(RQMU, ("x_minus_x_l_A", "r_qmu_m_s_kg-1_K-1", "R_qmu_m2_s_kg-1_K-1"), Q_in_nW="15"),
        "v_qq15": {k: float(v) for k, v in rows(RQQ_VALUES, nW="15")[0].items() if v and k != "panel"},
        "v_mm": {k: float(v) for k, v in rows(RMUMU_VALUES)[0].items()},
        "v_qm": {k: float(v) for k, v in rows(RQMU_VALUES, Q_in_nW="15")[0].items() if v and k != "panel"},
    }


def table(label):
    """One row of the dissertation's Table tab:resistivity_matrix as {rate: value}, without its power of ten."""
    text = CHAPTER.read_text()
    text = text[text.index(r"\label{tab:resistivity_matrix}"):]
    line = next(l for l in text.splitlines() if label in l and "&" in l)
    cells = [re.findall(r"\d+\.\d+", c) for c in line.split("&")[1:]]
    return {n: float(c[0]) for n, c in zip(RATES, cells, strict=True) if c}


def gate(d):
    at = lambda curve, x: float(np.interp(x, curve[0], curve[2]))  # noqa: E731
    x_f, n_f = table(r"\quad $x_f$"), table(r"\quad $n_f$")
    r_int, r_eff = table(r"R_{qq}^{\mathrm{int}}"), table(r"R_{qq}^{\mathrm{eff}}")
    checks = [
        ("R_qq(x_v), 15 nW", at(d["qq15"], X_V), r_int[15] * 1e-11, 1e-3),
        ("R_qq(x_f), 15 nW", at(d["qq15"], x_f[15]), r_eff[15] * 1e-10, 1e-3),
        # The table's 9 nW value comes from the production grid, the curve from a continuous evaluation
        # (a few 1e-3 apart, recorded by the dissertation figure's own script).
        ("R_qq(x_v), 9 nW", at(d["qq9"], X_V), r_int[9] * 1e-11, 6e-3),
        ("x_f, 15 nW", d["v_qm"]["x_f_A"], x_f[15], 1e-4),
        ("n_f, 15 nW", d["v_qm"]["n_B"], n_f[15], 1e-3),
        ("R_qmu^int, 15 nW", at(d["qm"], X_V), table(r"R_{q\mu}^{\mathrm{int}}")[15] * 1e-6, 1e-3),
        ("R_qmu^tot, 15 nW", d["v_qm"]["R_qmu_tot"], table(r"R_{q\mu}^{\mathrm{tot}}")[15] * 1e-6, 1e-4),
        ("R_qmu(x_f)/R_qmu^tot", at(d["qm"], x_f[15]) / d["v_qm"]["R_qmu_tot"], 0.99, 1e-3),
        ("R_mumu^tot, 15 nW", d["v_mm"]["R_mumu_tot"], table(r"R_{\mu\mu}^{\mathrm{tot}}")[15] * 1e-2, 1e-4),
        ("entropy share at x_v", at(d["mm"], X_V),
         table(r"R_{\mu\mu}^{\mathrm{int}}")[15] / table(r"R_{\mu\mu}^{\mathrm{tot}}")[15], 1e-3),
        ("entropy share at x_sigma", at(d["mm"], d["v_mm"]["x_S99"]), 0.99, 1e-4),
    ]
    for name, got, want, tol in checks:
        rel = abs(got / want - 1)
        print(f"gate {name:26s} {got:.5e}  dissertation {want:.5e}  rel {rel:.1e} (tolerance {tol:.0e})")
        if rel > tol:
            raise SystemExit(f"{name} differs from the dissertation")


def style():
    plt.rcParams.update({
        "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": FONT, "axes.linewidth": 1.0,
        "xtick.direction": "in", "ytick.direction": "in", "xtick.major.size": 5, "ytick.major.size": 5,
        "pdf.fonttype": 42,
    })


def panel(ax, title, xlim, xticks, left, right, color):
    """One panel with a black left axis and a coloured right axis whose zeros lie at the same height.

    `left` and `right` are (x, y, label, top, ticks), already scaled to the units in their labels.
    """
    twin = ax.twinx()
    for axis, (x, y, text, top, ticks), c, lw in ((ax, left, INK, 2.6), (twin, right, color, 2.6)):
        axis.plot(x, y, color=c, lw=lw, zorder=4)
        axis.set_ylim(-0.03 * top, top)
        axis.set_yticks(ticks, [f"{t:g}" for t in ticks])
        axis.set_ylabel(text, color=c, labelpad=7)
        axis.tick_params(axis="y", colors=c, pad=5)
    twin.spines["right"].set_color(color)
    ax.set_zorder(twin.get_zorder() + 1)  # black curve and labels over the coloured curve
    ax.patch.set_visible(False)
    ax.axvline(X_V, color=GREY, lw=1.4, ls=(0, (5, 3)), zorder=2)
    ax.set_xlim(*xlim)
    ax.set_xticks(xticks)
    ax.tick_params(axis="x", pad=6)
    ax.set_xlabel(r"distance from the liquid boundary, $x-x_l$   (Å)", labelpad=3)
    ax.text(0.0, 1.125, title, transform=ax.transAxes, ha="left", va="bottom", fontsize=FONT + 1, weight="bold")
    return twin


def mark(ax, x, text, y, color=INK, ha="left", dx=6):
    """A label beside a vertical line, at the height y (fraction of the axis)."""
    ax.annotate(text, (x, y), xycoords=("data", "axes fraction"), xytext=(dx if ha == "left" else -dx, 0),
                textcoords="offset points", ha=ha, va="center", color=color, fontsize=FONT + 1, zorder=6)


def lengths_axis(ax, ell, ticks):
    """Ticks on the upper edge at whole convection-diffusion lengths beyond x_v."""
    top = ax.secondary_xaxis("top", functions=(lambda x: (x - X_V) / ell, lambda n: X_V + n * ell))
    top.set_xticks(ticks)
    top.tick_params(labelsize=FONT - 1, pad=3)
    ax.text(1.0, 1.125, r"$(x-x_v)/\ell$", transform=ax.transAxes, ha="right", va="bottom", fontsize=FONT)


def row():
    fig, axes = plt.subplots(1, 2, figsize=SIZE)
    fig.subplots_adjust(left=0.066, right=0.938, bottom=0.178, top=0.845, wspace=0.42)
    return fig, axes


def draw_rqq(d):
    fig, (a, b) = row()
    r_unit = r"$r_{qq}$   ($10^{-2}$ m s J$^{-1}$ K$^{-1}$)"
    R_unit = r"$R_{qq}$   ($10^{-11}$ m$^2$ s J$^{-1}$ K$^{-1}$)"
    x, r, R = d["qq9"]
    panel(a, "(a)  9 nW", (0, 100), range(0, 101, 20), (x, r * 1e2, r_unit, 2.1, [0, 0.5, 1, 1.5, 2]),
          (x, R * 1e11, R_unit, 1.575, [0, 0.5, 1, 1.5]), GREEN)
    mark(a, X_V, r"$x_v$", 0.30, GREY)

    x, r, R = d["qq15"]
    v = d["v_qq15"]
    twin = panel(b, "(b)  15 nW", (0, 1000), range(0, 1001, 200), (x, r * 1e2, r_unit, 2.1, [0, 0.5, 1, 1.5, 2]),
                 (x, R * 1e11, R_unit, 42, [0, 10, 20, 30, 40]), GREEN)
    b.axvline(v["x_f_A"], color=INK, lw=1.8, zorder=3)
    mark(b, X_V, r"$x_v$", 0.93, GREY)
    mark(b, v["x_f_A"], r"$x_f$", 0.93, ha="right")
    twin.axhline(v["R_qq_int"] * 1e11, color=GREEN, lw=1.5, ls=(0, (1, 2)), zorder=2)
    # The two values the slide compares, on the cumulative curve. Drawn on the front axes, in its units.
    to_left = lambda R: R * 2.1 / 42  # noqa: E731  (both axes have their zero at the same height)
    r_int, r_eff = to_left(v["R_qq_int"] * 1e11), to_left(v["R_qq_xf"] * 1e11)
    b.plot([X_V, v["x_f_A"]], [r_int, r_eff], "o", ms=8, mfc="white", mec=GREEN, mew=1.8, zorder=6)
    b.annotate(r"$R_{qq}^{\,\mathrm{int}}$", (X_V, r_int), xytext=(165, 1.02), color=GREEN, ha="center", va="center",
               fontsize=FONT + 1, zorder=6, arrowprops={"arrowstyle": "-", "color": GREEN, "lw": 1.2, "shrinkA": 1, "shrinkB": 5})
    b.text(v["x_f_A"] + 22, r_eff - 0.06, r"$R_{qq}^{\,\mathrm{eff}}=R_{qq}(x_f)$", color=GREEN, ha="left", va="top", fontsize=FONT + 1, zorder=6)
    lengths_axis(b, v["ell_A"], [0, 1, 2, 3, 4, 5, 6])
    return fig


def draw_convergence(d):
    fig, (a, b) = row()
    x, r, share = d["mm"]
    v = d["v_mm"]
    x_s = v["x_S99"]
    panel(a, "(a)  Entropy production, 15 nW", (0, 300), range(0, 301, 100),
          (x, share, r"$R_{\mu\mu}(x)\,/\,R_{\mu\mu}^{\,\mathrm{tot}}$", 1.15, [0, 0.5, 1]),
          (x, r * 1e-7, r"$r_{\mu\mu}$   ($10^{7}$ J m s kg$^{-2}$ K$^{-1}$)", 5.75, [0, 1, 2, 3, 4, 5]), RED)
    a.axhline(1, color=GREY, lw=1.3, ls=(0, (1, 2)), zorder=1)
    a.axvline(x_s, color=INK, lw=1.8, zorder=3)
    a.plot([X_V, x_s], [np.interp(X_V, x, share), np.interp(x_s, x, share)], "o", ms=8, mfc="white", mec=INK, mew=1.6, zorder=5)
    mark(a, X_V, r"$x_v$", 0.35, GREY)
    mark(a, x_s, r"$x_\sigma$:  99 %", 0.5)
    lengths_axis(a, v["ell"], [0, 1])

    x, r, R = d["qm"]
    v = d["v_qm"]
    panel(b, "(b)  Cross-coupling, 15 nW", (0, 900), range(0, 901, 300),
          (x, R * 1e6, r"$R_{q\mu}$   ($10^{-6}$ m$^2$ s kg$^{-1}$ K$^{-1}$)", 1.15 * v["R_qmu_tot"] * 1e6, [0, 1, 2, 3]),
          (x, r * 1e-2, r"$r_{q\mu}$   ($10^{2}$ m s kg$^{-1}$ K$^{-1}$)", 8.75, [0, 2, 4, 6, 8]), RED)
    b.axhline(v["R_qmu_tot"] * 1e6, color=GREY, lw=1.3, ls=(0, (1, 2)), zorder=1)
    b.axvline(v["x_f_A"], color=INK, lw=1.8, zorder=3)
    b.plot([X_V, v["x_f_A"]], [np.interp(X_V, x, R * 1e6), np.interp(v["x_f_A"], x, R * 1e6)], "o", ms=8, mfc="white", mec=INK, mew=1.6, zorder=5)
    mark(b, X_V, r"$x_v$", 0.28, GREY)
    mark(b, v["x_f_A"], r"$x_f$:  99 %", 0.5)
    lengths_axis(b, v["ell_A"], [0, 1, 2, 3, 4, 5])
    return fig


def main():
    style()
    d = load()
    gate(d)
    OUT.mkdir(exist_ok=True)
    for name, fig in (("rqq_cumulative_row", draw_rqq(d)), ("convergence_nw15_row", draw_convergence(d))):
        for suffix, options in ((".pdf", {"metadata": {"CreationDate": None}}), (".png", {"dpi": 130})):
            fig.savefig(OUT / f"{name}{suffix}", **options)
    for path in (RQQ, RQQ_VALUES, RMUMU, RMUMU_VALUES, RQMU, RQMU_VALUES, CHAPTER):
        print(hashlib.sha256(path.read_bytes()).hexdigest(), path)


if __name__ == "__main__":
    main()
