"""Schematic of the interface as the resistance matrix sees it, for a condensing interface.

    /projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_interface_matrix_schematic.py

Writes figures/interface_matrix_schematic.{pdf,png}. Liquid on the left, vapor on the right,
and between them the interface, bounded by x_l and x_v. The temperature line jumps from T_l to
T_v across the interface; the mass flux and the conductive heat fluxes on the two sides point
toward the liquid (net condensation); the three independent resistances sit in the interface.
A drawing with no data and no numbers, after the layout of Figure 1 of Homes & Vrabec (2024)
as used in the ASTFE 2026 talk, redrawn in the dissertation's notation.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parent / "figures"

RED, TEAL, INK, GREY = "#CC0035", "#2E9E9E", "#262626", "#4C4842"

X_0, X_L, X_V, X_1 = 0.5, 4.1, 5.9, 9.5  # left end, liquid boundary, vapor boundary, right end
Y_0, Y_1 = 0.55, 4.45  # bottom and top of the boundary lines
Y_FLUX = 2.3


def style():
    plt.rcParams.update({
        "font.family": "STIXGeneral",
        "mathtext.fontset": "stix",
        "font.size": 17,
        "pdf.fonttype": 42,
    })


def flux_arrow(ax, x_tail, x_head):
    ax.annotate(
        "", xy=(x_head, Y_FLUX), xytext=(x_tail, Y_FLUX),
        arrowprops=dict(arrowstyle="-|>,head_width=0.38,head_length=0.75", color=INK, lw=3.2, shrinkA=0, shrinkB=0),
    )


def schematic():
    fig, ax = plt.subplots(figsize=(6.0, 3.55))
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.45, 5.1)
    ax.axis("off")

    for x in (X_0, X_L, X_V, X_1):
        ax.plot([x, x], [Y_0, Y_1], color=INK, lw=1.6, solid_capstyle="butt")

    # Temperature: a gentle rise in the liquid, the jump across the interface, a steeper rise in the vapor.
    t_l, t_v = 1.25, 3.2
    ax.plot([X_0, X_L], [0.9, t_l], color=TEAL, lw=2.4)
    ax.plot([X_V, X_1], [t_v, 4.2], color=TEAL, lw=2.4)
    ax.plot([X_L, X_V], [t_l, t_v], ls="none", marker="o", ms=6.5, color=TEAL)
    ax.text(1.35, 1.2, r"$T(x)$", color=TEAL, ha="center", va="bottom")

    ax.text((X_0 + X_L) / 2, 4.62, "Liquid", ha="center", va="bottom")
    ax.text((X_L + X_V) / 2, 4.62, "Interface", ha="center", va="bottom")
    ax.text((X_V + X_1) / 2, 4.62, "Vapor", ha="center", va="bottom")

    ax.text(X_L, 0.42, r"$x_l$", ha="center", va="top")
    ax.text(X_V, 0.42, r"$x_v$", ha="center", va="top")
    # The states at the two boundaries (the dots on the temperature line), named under the boundaries.
    ax.text(X_L - 0.25, -0.02, r"$T_l,\ \mu_l$", ha="center", va="top")
    ax.text(X_V + 0.25, -0.02, r"$T_v,\ \mu_v$", ha="center", va="top")

    # Net condensation: both fluxes point from the vapor toward the liquid.
    flux_arrow(ax, X_L - 0.15, X_L - 1.25)
    flux_arrow(ax, X_V + 1.25, X_V + 0.15)
    ax.text(X_L - 0.7, Y_FLUX + 0.3, r"$J_q^L$", color=RED, ha="center", va="bottom")
    ax.text(X_L - 0.7, Y_FLUX - 0.3, r"$J_m$", color=RED, ha="center", va="top")
    ax.text(X_V + 0.7, Y_FLUX + 0.3, r"$J_q^V$", color=RED, ha="center", va="bottom")
    ax.text(X_V + 0.7, Y_FLUX - 0.3, r"$J_m$", color=RED, ha="center", va="top")

    for y, name in ((3.75, r"$R_{qq}$"), (2.95, r"$R_{q\mu}$"), (2.15, r"$R_{\mu\mu}$")):
        ax.text((X_L + X_V) / 2, y, name, color=RED, ha="center", va="center")

    ax.annotate("", xy=(1.45, 0.2), xytext=(X_0, 0.2), arrowprops=dict(arrowstyle="->", color=INK, lw=1.3))
    ax.text(1.6, 0.2, r"$x$", ha="left", va="center")

    fig.subplots_adjust(left=0.0, right=1.0, bottom=0.0, top=1.0)
    return fig


def main():
    style()
    OUT.mkdir(exist_ok=True)
    fig = schematic()
    for suffix, options in ((".pdf", {}), (".png", {"dpi": 220})):
        fig.savefig(OUT / f"interface_matrix_schematic{suffix}", **options)


if __name__ == "__main__":
    main()
