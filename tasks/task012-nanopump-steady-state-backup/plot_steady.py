"""The figure of the slide: interface positions against time, and mass flux and meniscus depth against rate.

    python3.10 plot_steady.py

Reads results/ (made by measure_histories.py) and writes figures/nanopump_steady.{pdf,png}:
  (a) 15 nW: where the two interfaces are from the start of heating to the end of data acquisition;
  (b) the mass flux |J_m| of the ten rates, from the dissertation's table tab:production_parameters;
  (c) the mean depth of the evaporating meniscus in the channel during data acquisition.
Positions are distances along the channel from the start of the heated wall section (raw x = 156.3 Å).

It also writes results/derived.json, the numbers the slide and its notes quote. Among them is
how far each interface would move in the 20 ns of sampling if no liquid flowed back (the dissertation's net
flow rate over the measured liquid atoms per length); it is not drawn (author, 2026-12-02).
"""

import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
RESULTS, OUT = HERE / "results", HERE / "figures"
WALL_START = 156.30  # raw x, Å
L_WALL, L_SECTION = 31.4, 7.86  # nm, dissertation Chapter 2
J_NET_15 = 590.75  # Ar/ns, dissertation Table tab:Lagrangian-Framework-Table
J_M = {3: 0.3668, 6: 0.7205, 9: 1.1127, 12: 1.1312, 13: 1.0715, 14: 1.0747, 15: 1.0966, 16: 1.0636, 17: 1.0060, 18: 1.0344}  # 1e3 kg/m2s

BLUE, RED, TEAL, ORANGE, GREY = "#354CA1", "#CC0035", "#59C3C3", "#D9731A", "#5A5A5A"


def nm(x):
    return (np.asarray(x, float) - WALL_START) / 10.0


def block_means(t, y, lo, hi):
    return np.array([y[(t >= k) & (t < k + 1)].mean() for k in range(lo, hi)])


def derived(t, rows, summary):
    """Numbers for the slide and the notes, from results/ and the dissertation's 15 nW net flow rate."""
    s15 = summary[15]
    walls = np.genfromtxt(RESULTS / "walls_15nW.csv", delimiter=",", names=True)
    x_evap = np.array([float(r["x_evap_A"]) for r in rows])
    flow = json.loads((RESULTS / "flow_15nW.json").read_text())
    moved = {f"{k}_{r}": abs(v[k]["last_5ns"] - v[k]["first_5ns"]) / 10 for r, v in summary.items() for k in ("x_evap_A", "x_cond_A")}
    record = {
        "net atoms in 20 ns at 15 nW": J_NET_15 * 20,
        "share of the liquid": J_NET_15 * 20 / s15["n_liquid"]["mean"],
        "condensing interface would advance (nm)": J_NET_15 * 20 / s15["per_A_beyond"]["mean"] / 10,
        "meniscus would recede (nm)": J_NET_15 * 20 / s15["per_A_channel"]["mean"] / 10,
        "s.d. of positions at 15 nW (nm)": {k: s15[k]["std_frames"] / 10 for k in ("x_evap_A", "x_cond_A")},
        "largest s.d. over the ten rates (nm)": max(v[k]["std_frames"] for v in summary.values() for k in ("x_evap_A", "x_cond_A")) / 10,
        "largest |last 5 ns - first 5 ns| over the ten rates (nm)": max(moved.items(), key=lambda kv: kv[1]),
        "heat passed in 20 ns at 15 nW (eV)": 15 * 0.0062415 * 20000,
        "total energy s.d. at 15 nW (eV)": s15["total_energy_eV"]["std"],
        "heated wall (K)": {r: round(v["hot_wall_K"]["mean"], 1) for r, v in summary.items()},
        "correlation of meniscus depth and heated-wall temperature, 1 ns means, 20-70 ns": float(
            np.corrcoef(block_means(t, x_evap, 20, 70), block_means(walls["t_ns"], walls["hot_wall_K"], 20, 70))[0, 1]),
        "net flow at 15 nW (Ar/ns, standard error)": flow,
    }
    (RESULTS / "derived.json").write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(record, indent=1, ensure_ascii=False))


def main():
    plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 13, "axes.linewidth": 0.9, "pdf.fonttype": 42})
    with (RESULTS / "histories_15nW.csv").open() as handle:
        rows = list(csv.DictReader(handle))
    t = np.array([float(r["t_ns"]) for r in rows])
    evap, cond = (nm([r[k] for r in rows]) for k in ("x_evap_A", "x_cond_A"))
    summary = {rate: json.loads((RESULTS / f"summary_{rate}nW.json").read_text()) for rate in J_M}

    fig = plt.figure(figsize=(6.3, 3.3))
    grid = fig.add_gridspec(2, 2, width_ratios=[1.35, 1.0], hspace=0.12, wspace=0.36)
    a, b, c = fig.add_subplot(grid[:, 0]), fig.add_subplot(grid[0, 1]), fig.add_subplot(grid[1, 1])

    # (a) positions against time
    a.axvspan(50, 70, color="#EDEDED", lw=0, zorder=0)
    for line, colour in ((cond, BLUE), (evap, RED)):
        a.plot(t, line, color=colour, lw=1.8)
    a.text(29, 42.6, "condensing interface", color=BLUE, ha="center", va="top", fontsize=12)
    a.text(29, 7.0, "evaporating meniscus", color=RED, ha="center", va="top", fontsize=12)
    a.text(60, -6.3, "sampling", color=GREY, ha="center", va="bottom", fontsize=12)
    a.set_xlim(0, 70)
    a.set_ylim(-8, 58)
    a.set_xlabel("time from the start of heating (ns)")
    a.set_ylabel("position along the channel (nm)")
    a.text(0.03, 0.97, "(a) 15 nW", transform=a.transAxes, ha="left", va="top")

    # (b) mass flux, (c) meniscus depth
    rates = np.array(sorted(J_M))
    depth = np.array([nm(summary[r]["x_evap_A"]["mean"]) for r in rates])
    spread = np.array([summary[r]["x_evap_A"]["std_frames"] / 10 for r in rates])
    pinned = rates <= 9
    c.axhspan(0, L_SECTION, color=RED, alpha=0.16, lw=0)
    c.text(17.7, 0.6, "heated wall", color=RED, ha="right", va="bottom", fontsize=12)
    for ax, y, err in ((b, np.array([J_M[r] for r in rates]), None), (c, depth, spread)):
        for mask, face in ((pinned, "white"), (~pinned, BLUE)):
            ax.errorbar(rates[mask], y[mask], yerr=None if err is None else err[mask], fmt="o", ms=6, mfc=face, mec=BLUE, ecolor=BLUE, elinewidth=1.0, zorder=3)
        ax.set_xlim(1.8, 19.2)
        ax.set_xticks([3, 6, 9, 12, 15, 18])
    b.set_ylim(0, 1.45)
    b.set_yticks([0, 0.5, 1.0])
    b.tick_params(labelbottom=False)
    b.set_ylabel("$|J_m|$\n($10^3$ kg m$^{-2}$ s$^{-1}$)", fontsize=12)
    b.text(6.2, 0.18, "pinned", color=GREY, fontsize=12, ha="left")
    b.text(15, 0.72, "receded", color=GREY, fontsize=12, ha="center")
    c.set_ylim(-3, 15.5)
    c.set_yticks([0, 5, 10])
    c.set_ylabel("meniscus\ndepth (nm)", fontsize=12)
    c.set_xlabel("H/C rate (nW)")
    b.text(0.04, 0.94, "(b)", transform=b.transAxes, ha="left", va="top")
    c.text(0.04, 0.94, "(c)", transform=c.transAxes, ha="left", va="top")
    for ax in (a, b, c):
        ax.tick_params(direction="in", top=True, right=True)
    OUT.mkdir(exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"nanopump_steady.{ext}", bbox_inches="tight", pad_inches=0.03, dpi=300)
    derived(t, rows, summary)
    print("depth (nm):", dict(zip(rates.tolist(), depth.round(2).tolist())))
    print("spread (nm):", dict(zip(rates.tolist(), spread.round(2).tolist())))


if __name__ == "__main__":
    main()
