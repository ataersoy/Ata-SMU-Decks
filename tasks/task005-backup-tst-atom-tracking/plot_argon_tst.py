"""Argon condensation coefficient: atom tracking (ground truth) against transition state theory.

    <AliLAB venv>/bin/python plot_argon_tst.py

Reads the argon comparison table of AliLAB/Paper2 without changing it, keeps one row per
simulation (the file repeats each row), and writes figures/argon_tst_vs_at.{pdf,png} and
figures/argon_tst_vs_at.csv (the deduplicated values that were plotted). Values are unchanged.
"""

import csv
import hashlib
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

SOURCE = Path(
    "/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/Paper2/"
    "transition_state_theory_comparison_with_errors.csv"
)
OUT = Path(__file__).resolve().parent / "figures"

BLUE, RED, TEAL, GREY = "#354CA1", "#CC0035", "#59C3C3", "#4C4842"


def num(text):
    return float(text) if text.strip() else None


def load():
    rows, seen = [], set()
    with SOURCE.open() as handle:
        for row in csv.DictReader(handle):
            if row["sim_ID"] in seen:
                continue
            seen.add(row["sim_ID"])
            rows.append(row)
    rows.sort(key=lambda r: float(r["temperature"]))
    return rows


def main():
    rows = load()
    OUT.mkdir(exist_ok=True)
    keep = [
        "sim_ID", "temperature", "alpha_c_transition_theory", "std_alpha_c_transition_theory",
        "alpha_c_transition_theory_nist", "alpha_Condensation", "std_alpha_Condensation",
        "alpha_Evaporation", "std_alpha_Evaporation",
    ]
    with (OUT / "argon_tst_vs_at.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=keep)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row[k] for k in keep})

    T = [float(r["temperature"]) for r in rows]
    ac = [num(r["alpha_Condensation"]) for r in rows]
    ac_sd = [num(r["std_alpha_Condensation"]) for r in rows]
    ae = [num(r["alpha_Evaporation"]) for r in rows]
    ae_sd = [num(r["std_alpha_Evaporation"]) for r in rows]
    tst = [num(r["alpha_c_transition_theory"]) for r in rows]
    nist = [(t, num(r["alpha_c_transition_theory_nist"])) for t, r in zip(T, rows)]
    nist = [(t, v) for t, v in nist if v is not None]

    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
        "font.size": 15,
        "axes.linewidth": 1.1,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.top": True,
        "ytick.right": True,
    })
    fig, ax = plt.subplots(figsize=(6.4, 5.0))
    ax.plot(T, tst, "-s", color=RED, ms=7, lw=2, label=r"TST, simulation densities", zorder=3)
    ax.plot([t for t, _ in nist], [v for _, v in nist], "--D", color=TEAL, ms=6, lw=1.8,
            mfc="white", mew=1.6, label=r"TST, NIST densities", zorder=2)
    ax.errorbar([t - 0.5 for t in T], ac, yerr=ac_sd, fmt="o", color=BLUE, ms=8, capsize=4,
                lw=1.6, label=r"Atom tracking, $\alpha_c$", zorder=4)
    ax.errorbar([t + 0.5 for t in T], ae, yerr=ae_sd, fmt="^", color=GREY, mfc="white", ms=7,
                mew=1.5, capsize=4, lw=1.4, label=r"Atom tracking, $\alpha_e$", zorder=4)
    ax.set_xlabel("Temperature (K)")
    ax.set_ylabel("Accommodation coefficient")
    ax.set_xlim(77, 118)
    ax.set_ylim(0.45, 0.95)
    ax.legend(frameon=False, fontsize=13, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / "argon_tst_vs_at.pdf")
    fig.savefig(OUT / "argon_tst_vs_at.png", dpi=300)

    digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    print(f"source sha256 {digest}")
    for row in rows:
        print(row["sim_ID"], row["alpha_c_transition_theory"][:6], row["alpha_c_transition_theory_nist"][:6],
              row["alpha_Condensation"][:6], row["std_alpha_Condensation"][:6], row["alpha_Evaporation"][:6])


if __name__ == "__main__":
    main()
