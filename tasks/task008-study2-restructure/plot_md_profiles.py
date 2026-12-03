"""MD bin averages across the condensing interface for the ten heating/cooling rates.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_md_profiles.py

Writes figures/md_profiles_all_nw.{pdf,png}: (a) temperature T(x), (b) specific enthalpy h(x)
and (c) the conductive heat-flux magnitude |J_q(x)| = |J_e - J_m h(x)|, all from raw MD bins,
with no model curve. The inputs are the Paper 2 analysis files below; they are read, not
changed. Before drawing, the script recomputes |J_q| at 9 and 15 nW and compares it with the
raw-MD rows behind the dissertation's fig:jq_profiles_x200; it stops if they differ.
"""

import csv
import hashlib
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

P2 = Path("/projects/abeskok/SMUNano/ataersoy_storage/aersoy/paper2-ata-interface-vapor")
BINS = P2 / "tasks/task007-constrained-full-domain-response/inputs/sampled-exact.csv"
FLUXES = (
    P2 / "tasks/task049-p33-unheld-vapor-branch-preview/figs/pipelines/jq_profiles/p33/p31-fixed-geometry/"
    "scratch-p31/aersoy/AliLAB/Paper1/DataProcessing_2/Figure_Generation/interface_resistivities/noq_versions/"
    "two_step/test-04/Paper-figures/task22-energy-flux-split-farfield/energy_split_values.csv"
)
JQ_REFERENCE = Path(
    "/work/projects/abeskok/SMUNano/ataersoy_storage/aersoy/PhD/Ata---Paper-2---Latent-Sensible-Heat/Figures/"
    "test-04/task28-jq-profiles-two-regimes/Jq_profiles_x200_nw9_nw15.csv"
)
OUT = Path(__file__).resolve().parent / "figures"

X_L, X_V = 0.0, 35.0  # liquid and vapor boundaries of the interface (Angstrom from x_l)
X_RANGE = (-20.0, 300.0)
GATE_TOL = 1e-4  # MW m^-2
TAG_AT = {"temperature": (0.3, 0.9), "enthalpy": (0.965, 0.07), "heat flux": (0.965, 0.9)}  # clear of the curves

# Colours follow the dissertation's fig:T_vs_Jq: warm tones near equilibrium, viridis beyond.
NEAR_EQ = {3: "#E66101", 6: "#E7298A", 9: "#8E7CC3"}
NON_EQ = [12, 13, 14, 15, 16, 17, 18]


def colours():
    cmap = matplotlib.colormaps["viridis"]
    out = dict(NEAR_EQ)
    for i, rate in enumerate(NON_EQ):
        out[rate] = cmap(i / (len(NON_EQ) - 1))
    return out


def read_bins():
    """{rate: {"temperature": (x, T in K), "enthalpy": (x, h in kJ/kg)}} from the raw column."""
    rows = defaultdict(lambda: defaultdict(list))
    with BINS.open() as handle:
        for row in csv.DictReader(handle):
            rows[int(row["nW"])][row["quantity"]].append((float(row["x_A"]), float(row["raw"])))
    return {rate: {q: tuple(np.array(v).T) for q, v in fields.items()} for rate, fields in rows.items()}


def read_fluxes():
    """{rate: (J_e in W/m^2, J_m in kg/(m^2 s))}, the measured, spatially constant fluxes."""
    with FLUXES.open() as handle:
        return {int(r["nW"]): (float(r["Je_W_m2"]), float(r["Jm_kg_m2_s"])) for r in csv.DictReader(handle)}


def heat_flux(h_kj_kg, j_e, j_m):
    """|J_q| in MW/m^2 from J_e = J_q + J_m h."""
    return np.abs(j_e - j_m * h_kj_kg * 1e3) / 1e6


def gate(bins, fluxes):
    """The recomputed raw |J_q| must equal the rows behind the dissertation's J_q figure."""
    reference = defaultdict(dict)
    with JQ_REFERENCE.open() as handle:
        for row in csv.DictReader(handle):
            if row["series"] == "raw_MD":
                reference[int(row["Qin_nW"])][float(row["x_A"])] = float(row["abs_Jq_MW_m2"])
    report = {}
    for rate, ref in reference.items():
        x, h = bins[rate]["enthalpy"]
        mine = dict(zip(x, heat_flux(h, *fluxes[rate])))
        common = sorted(set(ref) & set(mine))
        worst = max(abs(mine[v] - ref[v]) for v in common)
        report[rate] = (len(common), worst)
        if len(common) < 200 or worst > GATE_TOL:
            raise SystemExit(f"J_q gate failed at {rate} nW: {len(common)} bins, max difference {worst:.3g} MW/m^2")
    return report


def style():
    plt.rcParams.update({
        "font.family": "STIXGeneral",
        "mathtext.fontset": "stix",
        "font.size": 15,
        "axes.linewidth": 0.9,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.top": True,
        "ytick.right": True,
        "pdf.fonttype": 42,
    })


def draw(bins, fluxes):
    palette = colours()
    rates = sorted(bins)
    fig, axes = plt.subplots(1, 3, figsize=(12.3, 3.75))
    panels = [
        ("temperature", r"$T$   (K)", "(a)"),
        ("enthalpy", r"$h$   (kJ kg$^{-1}$)", "(b)"),
        ("heat flux", r"$|J_q|$   (MW m$^{-2}$)", "(c)"),
    ]
    for ax, (quantity, ylabel, tag) in zip(axes, panels):
        for rate in rates:
            if quantity == "heat flux":
                x, h = bins[rate]["enthalpy"]
                y = heat_flux(h, *fluxes[rate])
            else:
                x, y = bins[rate][quantity]
            ax.plot(x, y, color=palette[rate], lw=1.1)
        for boundary in (X_L, X_V):
            ax.axvline(boundary, color="#262626", lw=0.9, ls=(0, (4, 3)))
        ax.set_xlim(*X_RANGE)
        ax.set_xticks([0, 100, 200, 300])
        ax.set_xlabel(r"$x$   ($\mathrm{\AA}$)")
        ax.set_ylabel(ylabel)
        ax.text(*TAG_AT[quantity], tag, transform=ax.transAxes, ha="right", weight="bold")
    top = axes[0].get_ylim()[1]
    axes[0].text(X_L - 3, top, r"$x_l$", ha="right", va="bottom", fontsize=14)
    axes[0].text(X_V + 3, top, r"$x_v$", ha="left", va="bottom", fontsize=14)
    handles = [Line2D([], [], color=palette[r], lw=2.2) for r in rates]
    fig.legend(
        handles, [f"{r}" for r in rates], title=r"$\dot{Q}_{\mathrm{in}}$ (nW)", loc="center right",
        bbox_to_anchor=(1.0, 0.54), frameon=False, fontsize=14, title_fontsize=14, handlelength=1.3, labelspacing=0.28,
    )
    fig.subplots_adjust(left=0.062, right=0.9, bottom=0.185, top=0.93, wspace=0.34)
    return fig


def main():
    style()
    bins, fluxes = read_bins(), read_fluxes()
    for rate, (count, worst) in sorted(gate(bins, fluxes).items()):
        print(f"J_q gate {rate} nW: {count} bins, max difference {worst:.2e} MW/m^2")
    OUT.mkdir(exist_ok=True)
    fig = draw(bins, fluxes)
    for suffix, options in ((".pdf", {}), (".png", {"dpi": 200})):
        fig.savefig(OUT / f"md_profiles_all_nw{suffix}", **options)
    for path in (BINS, FLUXES, JQ_REFERENCE):
        print(hashlib.sha256(path.read_bytes()).hexdigest(), path)
    print("rates:", sorted(bins))


if __name__ == "__main__":
    main()
