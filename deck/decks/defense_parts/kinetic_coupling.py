"""Backup slide: the two ways kinetic-theory models couple heat and mass at the interface.

One slide, used in two places (tasks/task011-kinetic-heat-mass-coupling): the main deck's
backup section (backup.py) and the standalone file decks/backup_kinetic_coupling.py. It copies
the two-card layout of slide 6 (part_a.py). Notation is the dissertation's: fluxes are positive
from liquid to vapor, and the matrix is written in the vapor-side heat-flux convention (V).
"""

from .common import BLUE, LIGHT_BLUE, LIGHT_RED, RED, bullets, cite

E_MASS = r"J_m = \alpha_e\, m''_{out} - \alpha_c\, m''_{inc}"
E_STEFAN = r"J_q^L - J_q^V = J_m\,\Delta h_{vap}"
E_MATRIX = (
    r"\begin{bmatrix} X_\mu^V \\ X_q \end{bmatrix} = "
    r"\begin{bmatrix} R^V_{\mu\mu} & R^V_{\mu q} \\ R^V_{q\mu} & R_{qq} \end{bmatrix}"
    r"\begin{bmatrix} J_m \\ J_q^V \end{bmatrix}"
)


def coupling_slide(deck):
    s = deck.slide(
        "Title Only",
        title="Coupling heat and mass in kinetic-theory models",
        notes="""
Short answer: there are two common ways. Most models take the mass flux from Hertz–Knudsen or Schrage and let the energy balance at the interface turn it into heat: the jump in conductive heat flux across the interface is the mass flux times the latent heat. The two are linked through the liquid temperature, because it sets the saturation vapor density, and with it the evaporating flux. The second way is to linearize near equilibrium. That gives a symmetric resistance matrix, with cross terms that couple heat and mass. Kinetic theory fills that matrix from an assumed accommodation coefficient; Study 2 fills it from MD.

What the first way leaves open: there is one energy balance and two conductive heat fluxes, one on each side. The usual simplifications are to neglect the vapor-side flux, so that all the heat is latent heat, and to set the vapor temperature equal to the liquid temperature. In our thermally non-equilibrium cases the conductive heat flux at the vapor boundary still carries 13 to 39 percent of the total energy flux, and the interface has a temperature jump.

If pressed on how Schrage's relation leads to the matrix: linearize it for one accommodation coefficient and an ideal vapor. The mass flux becomes a coefficient times the chemical driving force minus one half k B T l over M times the thermal driving force. So a temperature difference already drives mass, and reciprocity gives the matching term in the heat row. The thermal entry does not come from the mass relation. It needs the energy flux of the same velocity distribution, as in the work of Chen and of Struchtrup.

What the dissertation does and does not do: Study 1 tests the Hertz–Knudsen and Schrage mass fluxes against MD. I did not test a kinetic-theory heat-flux condition, and I did not compare the MD matrix with a kinetic-theory one. Røsjorde and co-workers made that comparison in 2001 for an argon-like fluid, and found that the heat resistivity and the coupling agree with kinetic theory from the triple point to about halfway to the critical point.
""",
    )
    columns = [
        (0.5, "1 · Mass relation + energy balance", [(E_MASS, 1.6, 0.62), (E_STEFAN, 2.22, 0.62)], [
            "Most common: HK or HKS gives J_{m}, and the energy balance gives the heat",
            "Linked through T_{l}, which sets ρ_{v}^{sat} and so J_{m}",
            "Often assumed: J_{q}^{V} ≈ 0 and T_{v} = T_{l}",
            "In our MD, J_{q} at x_{v} is 13–39\u00a0% of J_{e} in the thermally non-equilibrium cases",
        ], LIGHT_BLUE, BLUE),
        (6.8, "2 · Linearized: the Onsager form", [(E_MATRIX, 1.55, 1.34)], [
            "Near equilibrium, the driving forces are linear in the fluxes",
            "Cross terms couple heat and mass; by reciprocity, R_{qμ}^{V} = R_{μq}^{V}",
            "Kinetic theory sets the entries from an assumed accommodation coefficient",
        ], LIGHT_RED, RED),
    ]
    for left, heading, equations, items, fill, color in columns:
        s.card((left, 0.9, 6.05, 4.95), heading, "", fill=fill, heading_color=color)
        for tex, top, height in equations:
            s.equation(tex, box=(left + 0.15, top, 5.75, height), size=22)
        bullets(s, items, box=(left + 0.25, 3.0, 5.6, 2.75), size=18)
    s.textbox(
        "**Both need an assumed accommodation coefficient; Study 2 takes the matrix from MD**",
        box=(0.5, 5.98, 12.35, 0.5), size=20, color=BLUE, align="center",
    )
    cite(s, "Schrage, 1953; Røsjorde et al., 2001, J. Colloid Interface Sci.; Chandra et al., 2021, Int. J. Multiphase Flow; Struchtrup & Öttinger, 2023, Phys. Rev. E; Chen, 2024, IJHMT", top=6.6, height=0.5)
    return s
