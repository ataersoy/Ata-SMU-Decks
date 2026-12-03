"""Schematics for the HEOS backup slides. Drawings without data: no numbers on any axis.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_heos_schematics.py

Writes figures/heos_{isotherms,solver_domain,resistance_split}.{pdf,png}.

- isotherms: two van der Waals isotherms (reduced temperatures 0.85 and 0.95) stand in for the
  HEOS; they have the same roots and the same equal-area saturation line.
- solver_domain: the linear-exponential blend with the dissertation's interface center and width
  and a shortened convection-diffusion length, so that the far field fits on the axis.
- resistance_split: r_qq(x) of that same profile, from its definition, and the property form
  1/(lambda T^2) beyond x_v.

Colours carry the same meaning on every slide: blue, given; teal, from the HEOS; red, solved for;
orange, from MD.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy.integrate import quad  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

OUT = Path(__file__).resolve().parent / "figures"
BLUE, RED, TEAL, ORANGE = "#354CA1", "#CC0035", "#1F8A8A", "#B85C00"
INK, GREY = "#262626", "#6B6660"
LIQUID, INTERFACE, VAPOR = "#DCE3F4", "#F9E3D0", "#E3F3F3"


def style():
    plt.rcParams.update({
        "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 17,
        "axes.linewidth": 1.2, "pdf.fonttype": 42,
    })


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / f"{name}.pdf")
    fig.savefig(OUT / f"{name}.png", dpi=160)
    plt.close(fig)


# -- isotherms -----------------------------------------------------------------

def vdw(rho, t):
    return 8 * t * rho / (3 - rho) - 3 * rho**2


def roots(p, t):
    grid = np.linspace(1e-3, 2.9, 4000)
    v = vdw(grid, t) - p
    return [brentq(lambda r: vdw(r, t) - p, a, b) for a, b, x, y in zip(grid[:-1], grid[1:], v[:-1], v[1:]) if x * y < 0]


def saturation(t):
    def area(p):
        r = roots(p, t)
        return quad(lambda x: (vdw(x, t) - p) / x**2, r[0], r[-1])[0]
    grid = np.linspace(1e-4, 2.6, 4000)
    v = vdw(grid, t)
    turns = [v[i] for i in range(1, len(v) - 1) if (v[i] - v[i - 1]) * (v[i + 1] - v[i]) < 0]
    return brentq(area, max(min(turns), 0) + 1e-3, max(turns) - 1e-3)


def isotherms():
    t_l, t_v, p = 0.85, 0.95, 0.66
    p_sat = saturation(t_l)
    assert p_sat < p < saturation(t_v)
    sat, liquid, vapor = roots(p_sat, t_l), roots(p, t_l)[-1], roots(p, t_v)[0]
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    rho = np.geomspace(0.06, 2.4, 900)
    for t, color in ((t_l, BLUE), (t_v, RED)):
        ax.plot(rho, vdw(rho, t), color=color, lw=2.6)
    ax.axhline(p, color=INK, lw=1.6)
    ax.plot([sat[0], sat[-1]], [p_sat, p_sat], color=BLUE, lw=1.6, ls=(0, (5, 3)))
    ax.plot([sat[0], sat[-1]], [p_sat, p_sat], "o", color="white", mec=BLUE, mew=2, ms=9)
    ax.plot(liquid, p, "o", color=BLUE, ms=12)
    ax.plot(vapor, p, "o", color=RED, ms=12)
    ax.set_xscale("log")
    ax.set_xlim(0.06, 2.6)
    ax.set_ylim(0.0, 1.12)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.minorticks_off()
    ax.set_xlabel(r"density $\rho$ (log scale)")
    ax.set_ylabel(r"pressure")
    ax.text(0.066, p + 0.02, r"given $p$", ha="left", va="bottom")
    ax.text(0.30, p_sat - 0.025, r"$p_{\rm sat}(T_l)$", color=BLUE, ha="left", va="top")
    ax.annotate(r"liquid at $(T_l,\,p)$", xy=(liquid, p), xytext=(1.46, 0.94), color=BLUE, ha="right", va="center",
                arrowprops=dict(arrowstyle="-", color=BLUE, lw=1.2, shrinkB=7))
    ax.annotate(r"vapor at $(T_v,\,p)$", xy=(vapor, p), xytext=(0.085, 0.94), color=RED, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=RED, lw=1.2, shrinkB=7))
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.12, top=0.98)
    save(fig, "heos_isotherms")


# -- the profile ---------------------------------------------------------------

X_V, X_0H, DELTA, W, ELL = 35.0, 15.80, 6.0, 7.99, 48.0
T_L, B_T, T_AV, T_INF = 110.0, 0.10, 128.0, 170.0
H_L, B_H, H_INF, CP = -81.0, 0.39, 82.0, 0.635  # kJ/kg


def blend(x, left, right, x0):
    chi = 0.5 * (1 + np.tanh((x - x0) / W))
    return (1 - chi) * left + chi * right


def temperature(x):
    return blend(x, T_L + B_T * x, T_INF + (T_AV - T_INF) * np.exp(-(x - X_0H - DELTA) / ELL), X_0H + DELTA)


def enthalpy(x):
    a_v = H_INF - CP * (T_INF - T_AV) * np.exp(DELTA / ELL)
    return blend(x, H_L + B_H * x, H_INF + (a_v - H_INF) * np.exp(-(x - X_0H) / ELL), X_0H)


def solver_domain():
    x_f, x_b, x0, x1 = 222.0, 120.0, -52.0, 262.0
    fig, ax = plt.subplots(figsize=(12.4, 3.75))
    ax.set_xlim(x0, x1)
    ax.set_ylim(84, 197)
    ax.axis("off")
    for a, b, fill in ((x0, 0, LIQUID), (0, X_V, INTERFACE), (X_V, x_f, VAPOR)):
        ax.axvspan(a, b, 0.115, 1.0, color=fill, lw=0)
    for x, name in ((0, r"$x_l$"), (X_V, r"$x_v$"), (x_f, r"$x_f$")):
        ax.plot([x, x], [97, 197], color=INK, lw=1.3, ls=(0, (4, 3)))
        ax.text(x, 94.5, name, ha="center", va="top")
    for x, name, color in (((x0) / 2, "Liquid", BLUE), (X_V / 2, "Interface", ORANGE),
                           ((X_V + x_f) / 2, "Conductive vapor region", TEAL), ((x_f + x1) / 2, "Far field", INK)):
        ax.text(x, 190, name, color=color, ha="center", va="center", fontweight="bold")
    x = np.linspace(x0, x1, 900)
    ax.plot(x, temperature(x), color=INK, lw=2.8)
    ax.text(158, temperature(158) + 3.5, r"$T(x)$", ha="right", va="bottom")

    ax.plot(0, temperature(0.0), "o", color=BLUE, ms=13, zorder=5)
    ax.plot(X_V, temperature(X_V), "o", color=RED, ms=13, zorder=5)
    ax.plot(x_b, temperature(x_b), "o", mfc="white", mec=BLUE, mew=2.4, ms=12, zorder=5)
    ax.plot(x_f, temperature(x_f), "o", color=BLUE, ms=13, zorder=5)
    ax.text(-4, 128, r"$T_l,\ p$", color=BLUE, ha="right", va="center", fontsize=20)
    ax.text(-4, 117.5, r"$h_l,\ \mu_l$", color=TEAL, ha="right", va="center", fontsize=20)
    ax.text(X_V + 5, 127.5, r"$T_v$", color=RED, ha="left", va="center", fontsize=20)
    ax.text(X_V + 17, 127.5, r"$h_v,\ \mu_v$", color=TEAL, ha="left", va="center", fontsize=20)
    ax.text(x_b + 3, temperature(x_b) - 5, r"or $T_b$ at $x_b$", color=BLUE, ha="left", va="top", fontsize=20)
    ax.text(x_f + 4, 158, r"$T_\infty$", color=BLUE, ha="left", va="center", fontsize=20)
    ax.text(x_f + 4, 147, r"$h_\infty$", color=TEAL, ha="left", va="center", fontsize=20)
    ax.text(x_f + 4, 135.5, r"$J_q^\infty=0$", color=INK, ha="left", va="center", fontsize=20)

    def flux(tail, head, y, text, dx=0):
        ax.annotate("", xy=(head, y), xytext=(tail, y),
                    arrowprops=dict(arrowstyle="-|>,head_width=0.4,head_length=0.8", color=RED, lw=3, shrinkA=0, shrinkB=0))
        ax.text(max(tail, head) + 2.5 + dx, y, text, color=RED, ha="left", va="center", fontsize=20)

    flux(-20, -45, 170, r"$J_q^L$")
    flux(-20, -45, 154, r"$J_m$")
    flux(X_V + 148, X_V + 108, 108, r"$J_m$")
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    save(fig, "heos_solver_domain")


def resistance_split():
    j_m, x_f = -1096.6, 222.0
    x = np.linspace(-14, 262, 3000)
    t = temperature(x)
    j_q = j_m * (H_INF - enthalpy(x)) * 1e3
    r = np.gradient(1 / t, x * 1e-10) / j_q
    lam = ELL * 1e-10 * abs(j_m) * CP * 1e3
    prop = 1 / (lam * t**2)
    beyond = x > X_V + 20
    print("r_qq definition / property form beyond x_v + 20 A:", np.round((r / prop)[beyond & (x < x_f)].min(), 3), np.round((r / prop)[beyond & (x < x_f)].max(), 3))
    peak = r.max()
    fig, ax = plt.subplots(figsize=(6.2, 3.5))
    inside, vapor = (x >= 0) & (x <= X_V), (x >= X_V) & (x <= x_f)
    ax.fill_between(x[inside], 0, r[inside] / peak, color="#F3C59B", lw=0)
    ax.fill_between(x[vapor], 0, r[vapor] / peak, color="#B9E0E0", lw=0)
    ax.plot(x, r / peak, color=INK, lw=2.6)
    for pos, name in ((0, r"$x_l$"), (X_V, r"$x_v$"), (x_f, r"$x_f$")):
        ax.plot([pos, pos], [0, 1.06], color=INK, lw=1.2, ls=(0, (4, 3)))
        ax.text(pos, -0.045, name, ha="center", va="top")
    ax.text(X_V + 7, 0.93, "Interface: from MD", color=ORANGE, ha="left", va="center", fontweight="bold")
    ax.text(X_V + 60, 0.74, "Vapor: from properties", color=TEAL, ha="left", va="center", fontweight="bold")
    ax.text(X_V + 60, 0.60, r"$r_{qq}=1/(\lambda T^2)$", color=TEAL, ha="left", va="center")
    ax.set_xlim(-14, 262)
    ax.set_ylim(0, 1.1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_ylabel(r"$r_{qq}(x)$")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.subplots_adjust(left=0.075, right=0.99, bottom=0.11, top=0.99)
    save(fig, "heos_resistance_split")


if __name__ == "__main__":
    style()
    isotherms()
    solver_domain()
    resistance_split()
