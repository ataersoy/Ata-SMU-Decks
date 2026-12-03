"""Figure for the Chapman-Enskog backup slide: lambda^LJ against temperature.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_chapman_enskog.py

Writes figures/chapman_enskog.{pdf,png}. The curve is the dissertation's Eq. si_lambda_lj with the
collision integral of Neufeld et al. (1972); the dashed curve is the same expression for hard
spheres (collision integral 1). The points are the averages over the MD bins of 60-300 A for the
thermally non-equilibrium cases, at the mean temperature of those bins. The script recomputes them
from the bin temperatures and stops if they differ from Table si_k_routes.
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

OUT = Path(__file__).resolve().parent / "figures"
BINS = Path(
    "/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/Paper1/DataProcessing_2/Figure_Generation/"
    "interface_resistivities/noq_versions/two_step/test-05/data/native_observations.csv"
)
KB, SIGMA, EPS_K, MASS = 1.380649e-23, 3.405e-10, 0.0104232 * 1.602176634e-19 / 1.380649e-23, 39.948 * 1.66053907e-27
TABLE = {12: 8.36, 13: 9.02, 14: 9.46, 15: 10.05, 16: 10.67, 17: 11.44, 18: 11.71}  # mW/(m K), tab:si_k_routes
BLUE, INK, GREY = "#354CA1", "#262626", "#6B6660"


def omega(t, sine=True):
    value = 1.16145 * t**-0.14874 + 0.52487 * np.exp(-0.77320 * t) + 2.16178 * np.exp(-2.43787 * t)
    return value - (6.435e-4 * t**0.14874 * np.sin(18.0323 * t**-0.76830 - 7.27371) if sine else 0)


def conductivity(temp, om=None):
    om = omega(temp / EPS_K) if om is None else om
    return 75 / 64 * KB / (SIGMA**2 * om) * np.sqrt(KB * temp / (np.pi * MASS)) * 1e3


def main():
    bins = {n: [] for n in TABLE}
    with BINS.open() as handle:
        for row in csv.DictReader(handle):
            if row["field"] == "temperature" and int(row["nW"]) in bins and 60 <= float(row["x_A"]) <= 300:
                bins[int(row["nW"])].append(float(row["value"]))
    points = {}
    for n, values in bins.items():
        temps = np.array(values)
        mean = conductivity(temps).mean()
        points[n] = (temps.mean(), mean)
        print(f"{n} nW: {len(temps)} bins, mean T {temps.mean():.1f} K, lambda {mean:.3f}, table {TABLE[n]}")
        assert abs(mean - TABLE[n]) < 0.0061
    span = np.linspace(0.92, 1.81, 500)
    print("Omega over T* = 0.92-1.81:", omega(span).max().round(3), omega(span).min().round(3))
    print("largest effect of the sine term:", np.abs(omega(span, False) / omega(span) - 1).max())
    print("prefactor 75/64 = (15/4)(5/16):", 75 / 64 == 15 / 4 * 5 / 16)
    t = 150.0
    print(f"worked example {t:.0f} K: T* {t/EPS_K:.3f}, Omega {omega(t/EPS_K):.3f}, lambda {conductivity(t):.2f} mW/(m K)")

    plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 17, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(6.2, 4.5))
    temp = np.linspace(95, 235, 300)
    ax.axvspan(0.92 * EPS_K, 1.81 * EPS_K, color="#EEF1F9", lw=0)
    ax.text(0.5 * (0.92 + 1.81) * EPS_K, 4.4, "MD vapor bins", color=GREY, ha="center", va="bottom")
    ax.plot(temp, conductivity(temp, 1.0), color=GREY, lw=2, ls=(0, (5, 3)))
    ax.plot(temp, conductivity(temp), color=BLUE, lw=2.8)
    ax.plot(*zip(*points.values()), "o", color=INK, ms=8, zorder=4)
    for n, dx, dy in ((12, 4, -1.1), (15, 4, -1.1), (18, 4, -1.2)):
        ax.text(points[n][0] + dx, points[n][1] + dy, f"{n} nW", ha="left", va="center")
    ax.text(99, 14.2, r"Hard spheres, $\Omega=1$", color=GREY, ha="left", va="bottom")
    ax.text(0.985, 0.30, r"Lennard-Jones, $\Omega^{(2,2)*}(T^*)$", color=BLUE, ha="right", va="top", transform=ax.transAxes)
    ax.set_xlim(95, 235)
    ax.set_ylim(4, 19)
    ax.set_xlabel(r"$T$  (K)")
    ax.set_ylabel(r"$\lambda$  (mW m$^{-1}$ K$^{-1}$)")
    ax.tick_params(direction="in", top=True, right=True)
    fig.subplots_adjust(left=0.13, right=0.98, bottom=0.145, top=0.98)
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / "chapman_enskog.pdf")
    fig.savefig(OUT / "chapman_enskog.png", dpi=130)


if __name__ == "__main__":
    main()
