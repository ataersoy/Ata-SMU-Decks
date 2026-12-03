"""Slide-size versions of the dissertation's fig:T_vs_Jq and fig:transport_pins.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_constraints.py

Writes figures/T_vs_Jq.{pdf,png} (raw-bin vapor temperature against conductive heat flux, with
the regression lines continued, dashed, to J_q = 0 where they read T_infinity, and a slope triangle) and
figures/transport_pins_row.{pdf,png} (conductivity, heat capacity and convection-diffusion length
in one row). The data are the files behind the dissertation's figures; they are read, not
changed. Before drawing, the script refits the bins and compares the slopes and intercepts, and
every plotted property, with the tables in the dissertation's Appendix A; it stops if they differ.
"""

import csv
import hashlib
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch, Rectangle  # noqa: E402

P2 = Path("/projects/abeskok/SMUNano/ataersoy_storage/aersoy/paper2-ata-interface-vapor")
BINS = P2 / "Figures/test-04/task16-T-vs-Jq-affine-eos/T_vs_Jq_all_nw-v2.csv"
PINS = P2 / "figure-tasks/tasks/task023-p33-adopted-figures/transport_pins/p33"
PROPS, BARS = PINS / "fig03_transport_pins.csv", PINS / "fig03_transport_pins_values.csv"
APPENDIX = Path("/projects/abeskok/SMUNano/ataersoy_storage/aersoy/PhD/Ata-PhD-Dissertation/src/supporting-information.tex")
OUT = Path(__file__).resolve().parent / "figures"

NEAR, NON = [3, 6, 9], [12, 13, 14, 15, 16, 17, 18]
RATES = NEAR + NON
INK, GREY, ORANGE, GREEN = "#262626", "#4C4842", "#D95F02", "#1B9E77"
R_IDEAL = 520.3  # 5/2 R_s in J/(kg K), Appendix A


def colours():
    """The dissertation figure's palette: viridis from 12 to 18 nW, three warm tones below."""
    cmap = matplotlib.colormaps["viridis"]
    out = dict(zip(NEAR, ("#d95f02", "#e7298a", "#7570b3")))
    out.update({n: cmap(i / (len(NON) - 1)) for i, n in enumerate(NON)})
    return out


def rows(path):
    with path.open() as handle:
        return list(csv.DictReader(handle))


def read():
    bins = {n: np.array([(float(r["Jq_MW_m2"]), float(r["T_K"])) for r in rows(BINS) if int(r["nW"]) == n]).T for n in RATES}
    number = lambda v: float(v) if v else np.nan  # noqa: E731
    props = {int(r["nW"]): {k: number(v) for k, v in r.items() if k not in ("nW", "branch")} for r in rows(PROPS)}
    for r in rows(BARS):
        props[int(r["nW"])].update({k: number(v) for k, v in r.items() if k != "nW"})
    fits = {n: np.polyfit(*bins[n], 1) for n in RATES}  # slope in K/(MW/m2), intercept in K
    return bins, props, fits


def table_row(text, label, start):
    """The numbers of one table row of the appendix, found after its table's \\label."""
    line = next(l for l in text[text.index(start):].splitlines() if l.strip().startswith(label))
    return [float(v) for v in re.findall(r"-?\d+\.\d+", line[len(label):].replace("$", ""))][-7:]


def gate(bins, props, fits):
    """Plotted values against the appendix tables, to the tables' last digit (7 cases, 12-18 nW)."""
    text = APPENDIX.read_text()
    cp = {n: 1e6 / (props[n]["Jm_kg_m2_s"] * fits[n][0]) for n in RATES}
    checks = [
        ("c_p^MD, refitted", r"$c_p^{\mathrm{MD}}$", "tab:si_cp_routes", lambda n: cp[n], 0.06),
        ("c_p^MD, plotted", r"$c_p^{\mathrm{MD}}$", "tab:si_cp_routes", lambda n: props[n]["cp_raw_J_kgK"], 0.06),
        ("c_p^HEOS", r"$c_p^{\mathrm{HEOS}}$", "tab:si_cp_routes", lambda n: props[n]["cp_HEOS_J_kg_K"], 0.06),
        ("T_inf, refitted", r"$\phi_\infty^{T}$ (K)", "tab:production_parameters", lambda n: fits[n][1], 0.011),
        ("lambda^LJ", r"$\lambda^{\mathrm{LJ}}$", "tab:si_k_routes", lambda n: props[n]["lambda_LJ_mW_m_K"], 0.0061),
        ("lambda^HEOS", r"$\bar{\lambda}^{\mathrm{HEOS}}$", "tab:si_k_routes", lambda n: props[n]["lambda_HEOS_mW_m_K"], 0.0061),
        ("ell", r"$\hat{\ell}$", "tab:production_parameters", lambda n: props[n]["l_A"], 0.06),
    ]
    for name, label, start, value, tol in checks:
        published = table_row(text, label, r"\label{" + start + "}")
        worst = max(abs(value(n) - p) for n, p in zip(NON, published, strict=True))
        print(f"gate {name:18s} max difference {worst:.4f} (tolerance {tol})")
        if worst > tol:
            raise SystemExit(f"{name} differs from the appendix: {published}")
    for n in RATES:  # the three near-equilibrium c_p are plotted in the dissertation but not tabulated
        assert abs(cp[n] - props[n]["cp_raw_J_kgK"]) < 0.06, n
    deviation = [100 * (props[n]["lambda_HEOS_mW_m_K"] / props[n]["lambda_LJ_mW_m_K"] - 1) for n in NON]
    print(f"lambda: real argon above LJ by {min(deviation):.1f}-{max(deviation):.1f} %")
    heos = [100 * (props[n]["l_scale_HEOS_A"] / props[n]["l_A"] - 1) for n in NON]
    raw = {n: round(100 * (props[n]["ell_raw_A"] / props[n]["l_A"] - 1), 1) for n in NON}
    print(f"ell^HEOS against ell: {min(heos):.1f} to {max(heos):.1f} %; ell^MD against ell, by case: {raw} %")


def style():
    plt.rcParams.update({
        "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 16, "axes.linewidth": 0.9,
        "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True, "ytick.right": True, "pdf.fonttype": 42,
    })


def draw_regression(bins, fits):
    palette = colours()
    fig, ax = plt.subplots(figsize=(7.0, 5.7))

    def series(axis, n, size, lw):
        jq, temp = bins[n]
        axis.scatter(jq, temp, s=size, color=palette[n], alpha=0.45, linewidths=0, zorder=2)
        ends = np.array([jq.min(), jq.max()])
        axis.plot(ends, np.polyval(fits[n], ends), color=palette[n], lw=lw, zorder=3)

    for n in RATES:
        series(ax, n, 9, 2.0)
    for n in NON:  # continued to J_q = 0, where the regression reads the far-field temperature
        ends = np.array([bins[n][0].max(), 0.0])
        ax.plot(ends, np.polyval(fits[n], ends), color=palette[n], lw=1.5, ls=(0, (3, 2)), zorder=3)
        ax.plot(0, fits[n][1], "o", ms=7.5, mfc="white", mec=INK, mew=1.4, zorder=5)
        left = bins[n][0].min()
        dy = {18: 4.0, 17: -4.5}.get(n, 0.0)
        ax.text(left - 0.9, np.polyval(fits[n], left) + dy, f"{n}" + (" nW" if n == 18 else ""), ha="right", va="center", color=INK)
    ax.axvline(0, color=GREY, lw=0.9, ls=(0, (1, 2)), zorder=1)
    ax.annotate(r"$T_\infty$", (0.35, fits[17][1] - 0.2), xytext=(5.0, 206), ha="center", va="center", fontsize=19, color=INK,
                arrowprops={"arrowstyle": "-", "color": GREY, "lw": 0.9, "shrinkA": 1, "shrinkB": 4})
    corner = np.polyval(fits[17], [-28.0, -20.0])  # slope triangle under the 17 nW line
    ax.plot([-28, -20, -20], [corner[0], corner[0], corner[1]], color=INK, lw=1.2, zorder=4)
    ax.text(-19.4, corner.mean() - 1.0, "slope $b$", ha="left", va="center", color=INK)
    ax.set_xlim(-48, 8)
    ax.set_ylim(98, 238)
    ax.set_xlabel(r"$J_q$   (MW m$^{-2}$)")
    ax.set_ylabel(r"$T$   (K)")
    ax.set_yticks(range(100, 240, 20))

    window = (-0.95, 2.25), (108.6, 118.3)
    (x0, x1), (y0, y1) = window
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=GREY, lw=1.0, ls=(0, (4, 2)), zorder=5))
    inset = ax.inset_axes((0.085, 0.655, 0.33, 0.315))
    for n in NEAR:
        series(inset, n, 6, 1.6)
    inset.set_xlim(*window[0])
    inset.set_ylim(*window[1])
    inset.set_xticks([0, 1, 2])
    inset.set_yticks([110, 114, 118])
    inset.tick_params(labelsize=13, pad=2)
    for n, at in {3: (-0.52, 112.6), 6: (1.2, 112.4), 9: (0.35, 116.6)}.items():
        inset.text(*at, f"{n}" + (" nW" if n == 9 else ""), ha="center", va="center", fontsize=14, color=INK)
    fig.subplots_adjust(left=0.115, right=0.985, bottom=0.12, top=0.985)
    return fig


def draw_pins(props):
    fig, axes = plt.subplots(1, 3, figsize=(12.35, 3.85))
    pos = {n: i for i, n in enumerate(RATES)}
    take = lambda key, cases: np.array([props[n][key] for n in cases])  # noqa: E731
    black = {"color": "black", "marker": "s", "ms": 7.5, "lw": 2.6}
    heos = {"color": ORANGE, "marker": "^", "ms": 8, "lw": 2.0, "ls": (0, (4, 2))}
    bar = {"fmt": "none", "elinewidth": 1.3, "capsize": 3.5, "zorder": 4}

    for ax, adopted, real, ylabel in (
        (axes[0], "lambda_LJ_mW_m_K", "lambda_HEOS_mW_m_K", r"$\lambda$   (mW m$^{-1}$ K$^{-1}$)"),
        (axes[1], "cp_raw_J_kgK", "cp_HEOS_J_kg_K", r"$c_p$   (J kg$^{-1}$ K$^{-1}$)"),
    ):
        ax.plot([pos[n] for n in NEAR], take(adopted, NEAR), **black, mfc="white", mew=1.6)
        ax.plot([pos[n] for n in NON], take(real, NON), **heos)
        ax.plot([pos[n] for n in NON], take(adopted, NON), **black)
        ax.axvline(2.5, color=GREY, lw=1.0, ls=(0, (5, 3)))
        ax.set_xticks(range(len(RATES)), RATES)
        ax.set_xlim(-0.5, 9.5)
        ax.set_ylabel(ylabel)
    axes[0].set_ylim(6.6, 13.2)
    axes[1].errorbar([pos[n] for n in RATES], take("cp_raw_J_kgK", RATES), take("cp_raw_se", RATES), ecolor="black", **bar)
    axes[1].axhline(R_IDEAL, color=GREY, lw=1.4, ls=(0, (1, 2)))
    axes[1].text(2.75, R_IDEAL + 5, r"$\frac{5}{2}R_s$, ideal gas", fontsize=15, color=GREY, va="bottom")
    axes[1].set_ylim(495, 870)

    ax, x = axes[2], np.arange(len(NON))
    ell = take("l_A", NON)
    ax.fill_between(x, 0.9 * ell, 1.1 * ell, color="#DEDEDE", lw=0, zorder=1)
    ax.plot(x, take("l_scale_HEOS_A", NON), **heos, zorder=2)
    ax.plot(x, ell, **black, zorder=3)
    ax.errorbar(x, ell, take("l_se", NON), ecolor="black", **bar)
    ax.errorbar(x, take("ell_raw_A", NON), take("ell_raw_se", NON), ecolor=GREEN, **bar)
    ax.plot(x, take("ell_raw_A", NON), "o", ms=8, mfc=GREEN, mec="white", mew=1.0, zorder=5)
    ax.set_xticks(x, NON)
    ax.set_xlim(-0.5, 6.5)
    ax.set_ylim(0, 250)
    ax.set_ylabel(r"$\ell$   ($\mathrm{\AA}$)")

    key_black, key_heos = Line2D([], [], **black), Line2D([], [], **heos)
    key = {"frameon": False, "fontsize": 15, "handlelength": 1.9, "labelspacing": 0.3, "borderaxespad": 0.3}
    axes[0].legend([key_black, key_heos], [r"$\lambda^{\mathrm{LJ}}$", r"$\bar{\lambda}^{\mathrm{HEOS}}$"], loc="lower right", **key)
    axes[1].legend([key_black, key_heos], [r"$c_p^{\mathrm{MD}}$", r"$c_p^{\mathrm{HEOS}}$"], loc="upper right", **key)
    axes[2].legend(
        [key_black, key_heos, Line2D([], [], color=GREEN, marker="o", ms=8, ls="none"), Patch(color="#DEDEDE")],
        [r"$\ell$", r"$\ell^{\mathrm{HEOS}}$", r"$\ell^{\mathrm{MD}}$", r"$\pm10\,\%$ about $\ell$"],
        loc="lower right", **key,
    )
    for ax, tag in zip(axes, "abc"):
        ax.set_xlabel(r"$\dot{Q}_{\mathrm{in}}$   (nW)")
        ax.set_title(f"({tag})", loc="left", fontsize=17, weight="bold", pad=5)
    fig.subplots_adjust(left=0.058, right=0.995, bottom=0.175, top=0.91, wspace=0.27)
    return fig


def main():
    style()
    bins, props, fits = read()
    gate(bins, props, fits)
    OUT.mkdir(exist_ok=True)
    for name, fig in (("T_vs_Jq", draw_regression(bins, fits)), ("transport_pins_row", draw_pins(props))):
        for suffix, options in ((".pdf", {"metadata": {"CreationDate": None}}), (".png", {"dpi": 200})):
            fig.savefig(OUT / f"{name}{suffix}", **options)
    for path in (BINS, PROPS, BARS, APPENDIX):
        print(hashlib.sha256(path.read_bytes()).hexdigest(), path)


if __name__ == "__main__":
    main()
