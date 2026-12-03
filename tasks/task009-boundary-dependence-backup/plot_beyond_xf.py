"""What changes beyond the far-field boundary x_f, at 15 nW.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_beyond_xf.py

Writes figures/beyond_xf_nw15.{pdf,png}:
  (a) the conductive share of the energy flux beyond x_v, |J_q(x)|/|J_e|, with J_q = J_m r_qmu / r_qq
      (far-field convention: r_qmu = r_qq Dh_inf and J_q = J_m Dh_inf);
  (b) the accumulated fractions of the thermal driving force, X_q(x)/X_q(inf) = R_qmu/R_qmu^tot,
      and of the entropy production, sigma(x)/sigma(inf) = R_mumu/R_mumu^tot, against
      R_qq(x)/R_qq(x_f), which passes 1 at x_f and keeps rising.

Every curve is the dissertation's 15 nW LEB reconstruction, read from the Paper 2 figure data
below (read only). Before drawing, the script checks the inputs against the dissertation's
numbers (Table tab:resistivity_matrix, Table tab:sampled_domain_checkpoint, Sec. "Effective
Thermal Resistance and Entropy Production") and stops if they differ.
"""

import csv
import hashlib
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

FIGS = Path(
    "/projects/abeskok/SMUNano/ataersoy_storage/aersoy/paper2-ata-interface-vapor/"
    "tasks/task049-p33-unheld-vapor-branch-preview/figs/figures"
)
RQQ = FIGS / "rqq_cumulative/rqq_cumulative_xf_nw9_nw15.csv"          # r_qq, R_qq to 1000 A
RQMU = FIGS / "rqmu_convergence/rqmu_convergence_nw12_15_18.csv"      # r_qmu, R_qmu to 900 A
FRAC = FIGS / "rqmu_convergence/profiles.csv"                          # R_qmu/R_tot, R_mumu/R_tot to 1020 A
JQ = FIGS / "jq_profiles/Jq_profiles_x200_nw9_nw15.csv"                # J_e, J_m and LEB J_q to 200 A
OUT = Path(__file__).resolve().parent / "figures"

RATE = 15
X_V, X_F, X_MD = 35.0, 587.3, 300.0  # A from x_l: vapor boundary, far-field boundary, end of MD sampling
X_MAX = 900.0

# Dissertation values the inputs must reproduce (coupled-resistivities.tex, supporting-information.tex).
CHECKS = {
    "R_qq^int (x_v)": (2.8540e-11, 1e-3),
    "R_qq^eff (x_f)": (2.3540e-10, 1e-3),
    "R_qq (300 A)": (1.3774e-10, 1e-3),
    "R_qmu^tot": (2.8602e-6, 1e-3),
}

BLUE, RED, TEAL, GREY = "#354CA1", "#CC0035", "#59C3C3", "#5A5A5A"


def rows(path, keep):
    with path.open() as handle:
        return [r for r in csv.DictReader(handle) if keep(r)]


def load():
    rqq = rows(RQQ, lambda r: r["panel"] == "b" and int(r["nW"]) == RATE)
    x_qq = np.array([float(r["x_A"]) for r in rqq])
    r_qq = np.array([float(r["r_qq_m_s_J-1_K-1"]) for r in rqq])
    R_qq = np.array([float(r["A_m2_s_J-1_K-1"]) for r in rqq])

    rqmu = rows(RQMU, lambda r: int(r["Q_in_nW"]) == RATE)
    x_qm = np.array([float(r["x_minus_x_l_A"]) for r in rqmu])
    r_qm = np.array([float(r["r_qmu_m_s_kg-1_K-1"]) for r in rqmu])
    R_qm = np.array([float(r["R_qmu_m2_s_kg-1_K-1"]) for r in rqmu])

    frac = rows(FRAC, lambda r: int(r["nW"]) == RATE)
    x_fr = np.array([float(r["x_A"]) for r in frac])
    f_xq = np.array([float(r["B_over_Binf"]) for r in frac])     # R_qmu/R_qmu^tot = X_q/X_q(inf)
    f_sig = np.array([float(r["C_over_Cinf"]) for r in frac])    # R_mumu/R_mumu^tot = sigma/sigma(inf)

    jq = rows(JQ, lambda r: int(r["Qin_nW"]) == RATE and r["series"] == "LEB")
    j_e = float(jq[0]["Je_W_m2"])
    j_m = float(jq[0]["Jm_kg_m2_s"])
    jq_leb = {float(r["x_A"]): float(r["Jq_signed_W_m2"]) for r in jq}
    return dict(x_qq=x_qq, r_qq=r_qq, R_qq=R_qq, x_qm=x_qm, r_qm=r_qm, R_qm=R_qm,
                x_fr=x_fr, f_xq=f_xq, f_sig=f_sig, j_e=j_e, j_m=j_m, jq_leb=jq_leb)


def gate(d):
    """Stop unless the inputs reproduce the dissertation's numbers."""
    at = lambda x, xs, ys: float(np.interp(x, xs, ys))  # noqa: E731
    got = {
        "R_qq^int (x_v)": at(X_V, d["x_qq"], d["R_qq"]),
        "R_qq^eff (x_f)": at(X_F, d["x_qq"], d["R_qq"]),
        "R_qq (300 A)": at(X_MD, d["x_qq"], d["R_qq"]),
        "R_qmu^tot": d["R_qm"][-1] / at(X_MAX, d["x_fr"], d["f_xq"]),
    }
    for key, (want, tol) in CHECKS.items():
        rel = abs(got[key] / want - 1)
        print(f"  {key:16s} {got[key]:.5e}  dissertation {want:.4e}  rel {rel:.1e}")
        assert rel < tol, key
    xq_xf, sig_xf = at(X_F, d["x_fr"], d["f_xq"]), at(X_F, d["x_fr"], d["f_sig"])
    print(f"  X_q fraction at x_f {xq_xf:.5f} (dissertation 0.99); sigma fraction {sig_xf:.6f} (> 0.9998)")
    assert abs(xq_xf - 0.99) < 2e-3 and sig_xf > 0.9998
    # J_q = J_m r_qmu / r_qq against the LEB J_q of fig:jq_profiles_x200.
    for x in (35.0, 100.0, 200.0):
        mine = d["j_m"] * at(x, d["x_qm"], d["r_qm"]) / at(x, d["x_qq"], d["r_qq"])
        ref = d["jq_leb"][x]
        print(f"  J_q({x:.0f} A) {mine:.4e} vs LEB {ref:.4e}  rel {abs(mine / ref - 1):.1e}")
        assert abs(mine / ref - 1) < 1e-2


def style():
    plt.rcParams.update({
        "font.family": "STIXGeneral",
        "mathtext.fontset": "stix",
        "font.size": 15,
        "axes.linewidth": 0.9,
        "pdf.fonttype": 42,
    })


def marks(ax, labels):
    ax.axvspan(X_MD, X_MAX, color="#EDEDED", zorder=0, lw=0)
    ax.axvline(X_V, color=GREY, ls="--", lw=1.0)
    ax.axvline(X_F, color="black", ls="-", lw=1.2)
    if labels:
        ax.text(X_V + 8, 1.58, r"$x_v$", va="top", ha="left", color=GREY)
        ax.text(X_F + 8, 1.58, r"$x_f$", va="top", ha="left")


def draw(d):
    x = np.linspace(0.0, X_MAX, 1801)
    at = lambda xs, ys: np.interp(x, xs, ys)  # noqa: E731
    jq_share = np.abs(d["j_m"] * at(d["x_qm"], d["r_qm"]) / at(d["x_qq"], d["r_qq"])) / abs(d["j_e"])
    rqq_rel = at(d["x_qq"], d["R_qq"]) / float(np.interp(X_F, d["x_qq"], d["R_qq"]))

    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(6.6, 5.6),
                                   gridspec_kw={"height_ratios": [1.0, 1.7], "hspace": 0.08})
    vap = x >= X_V  # inside the interface |J_q| carries the latent heat and exceeds |J_e|; panel (a) starts at x_v
    ax1.plot(x[vap], 100 * jq_share[vap], color=TEAL, lw=2.2)
    ax1.set_ylim(0, 32)
    ax1.set_ylabel(r"$|J_q|/|J_e|$ (%)")
    marks(ax1, labels=False)
    ax1.text(X_MD + 10, 0.6 * ax1.get_ylim()[1], "LEB beyond\nMD sampling", va="center", ha="left",
             color=GREY, fontsize=13)
    ax1.text(0.985, 0.9, "(a)", transform=ax1.transAxes, ha="right", va="top")

    ax2.plot(x, rqq_rel, color="black", lw=2.2, label=r"$R_{qq}(x)\,/\,R_{qq}(x_f)$")
    ax2.plot(x, at(d["x_fr"], d["f_xq"]), color=BLUE, lw=2.2, label=r"$X_q(x)\,/\,X_q(\infty)$")
    ax2.plot(x, at(d["x_fr"], d["f_sig"]), color=RED, lw=2.2, ls=(0, (5, 2)),
             label=r"$\dot{\sigma}^s(x)\,/\,\dot{\sigma}^s(\infty)$")
    ax2.axhline(1.0, color=GREY, lw=0.8, ls=":")
    ax2.set_ylim(0, 1.65)
    ax2.set_xlim(0, X_MAX)
    ax2.set_ylabel("accumulated fraction")
    ax2.set_xlabel(r"distance from the liquid boundary, $x-x_l$ (Å)")
    marks(ax2, labels=True)
    ax2.legend(loc="lower right", frameon=True, framealpha=1.0, edgecolor="none", fontsize=14)
    ax2.text(0.985, 0.955, "(b)", transform=ax2.transAxes, ha="right", va="top")
    for ax in (ax1, ax2):
        ax.tick_params(direction="in", top=True, right=True)
    OUT.mkdir(exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"beyond_xf_nw{RATE}.{ext}", bbox_inches="tight", dpi=300)
    print("  share of J_e carried by J_q: x_v %.3f, 300 A %.3f, x_f %.3f" % tuple(
        float(np.interp(v, x, jq_share)) for v in (X_V, X_MD, X_F)))
    print("  R_qq(900 A)/R_qq(x_f) %.3f" % rqq_rel[-1])


def main():
    for path in (RQQ, RQMU, FRAC, JQ):
        print(hashlib.sha256(path.read_bytes()).hexdigest(), path)
    data = load()
    gate(data)
    style()
    draw(data)


if __name__ == "__main__":
    main()
