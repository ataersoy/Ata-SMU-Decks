"""Study-specific background slides, placed at the start of the study they motivate.

tasks/task003-intro-restructure/plan.md moved the background out of the opening: the
accommodation-coefficient slide opens Study 1 (part_b). tasks/task008-study2-restructure
rebuilt Study 2's background on the arc of the ASTFE 2026 talk: the resistance-matrix slide
(forces, named entries, assumptions and a schematic on one slide) and a slim slide on the
earlier MD studies. Study 2's derivations and the Homes comparison are backup slides
(backup.py).
"""

from .common import FIG, GREY, bullets, caption, cite, label

# The dissertation's closure (coupled-resistivities.tex, eq:intro_onsager_matrix) and its forces
# (eq:intro_thermal_force, eq:intro_chemical_force) at the upper boundary x_u = x_v, the vapor
# edge of the interface.
E_R = (
    r"\begin{bmatrix} X_\mu^\alpha \\ X_q \end{bmatrix} = "
    r"\begin{bmatrix} R^\alpha_{\mu\mu} & R^\alpha_{\mu q} \\ R^\alpha_{q\mu} & R_{qq} \end{bmatrix}"
    r"\begin{bmatrix} J_m \\ J_q^\alpha \end{bmatrix}"
)
E_ROW_MU = r"X_\mu^\alpha = R^\alpha_{\mu\mu}\,J_m + R^\alpha_{\mu q}\,J_q^\alpha"
E_ROW_Q = r"X_q = R^\alpha_{q\mu}\,J_m + R_{qq}\,J_q^\alpha"
E_XQ_V = r"X_q = \frac{1}{T_v} - \frac{1}{T_l}"
E_XMU_V = r"X_\mu^\alpha = \frac{\mu_l}{T_l} - \frac{\mu_v}{T_v} + h_\alpha\left(\frac{1}{T_v} - \frac{1}{T_l}\right)"


def accommodation_coefficients(deck):
    """Study 1 background (task001 outline slide 6)."""
    s = deck.slide(
        "Title Only",
        title="Accommodation coefficients are the weak link",
        notes="""
This is why the first question matters. The accommodation coefficients are a major source of uncertainty in the kinetic-theory closures. They cannot be measured directly in experiments, so they are often treated as fitting parameters, and there are discrepancies in both their definition and their reported values. Reported values span orders of magnitude across methods and operating conditions; the figure from Marek and Straub shows the measured evaporation coefficient of water against pressure.

Kinetic-theory and molecular simulation studies show the coefficient is not a material constant: it depends on the impact energy of the incoming molecules and on the local interfacial state. Finally, the two coefficients are often taken as equal. That holds at equilibrium, where the evaporating and condensing fluxes balance, but non-equilibrium MD has shown that they can become unequal away from equilibrium.
""",
    )
    bullets(s, [
        "Cannot be measured directly, so they are often treated as fitting parameters",
        "Discrepancies in both their definition and their reported values",
        "Reported values span orders of magnitude across methods and conditions",
        "Not a material constant: they depend on impact energy and the local interfacial state",
        "Often taken as equal; NEMD shows they can become unequal away from equilibrium",
    ], box=(0.5, 0.95, 6.2, 5.6), size=20)
    s.figure(
        FIG / "lit_marek2001_fig03.jpg", box=(6.95, 0.95, 5.95, 4.9),
        alt="Figure 3 of Marek and Straub 2001: measured evaporation coefficients of water from about thirty studies plotted against pressure on logarithmic axes, scattered over several orders of magnitude.",
    )
    caption(s, "Evaporation coefficient of water against pressure, about 30 data sets (Marek & Straub, 2001)", box=(6.95, 5.9, 5.95, 0.6))
    cite(s, "Marek & Straub, 2001, IJHMT; Persad & Ward, 2016, Chem. Rev.; Meland et al., 2004, Phys. Fluids; Zhou & Li, 2022, AIP Adv.")


def resistance_matrix(deck):
    """Study 2 (task008): the closure on one slide, after slide 5 of the ASTFE 2026 talk."""
    s = deck.slide(
        "Title Only",
        title="Onsager resistance matrix of the interface",
        notes="""
Heat transport across the interface calls for a framework that treats the heat and mass fluxes together and expresses them through thermodynamic driving forces rather than fitted accommodation coefficients. That framework is linear irreversible thermodynamics.

Near equilibrium the driving forces are linear in the mass flux and the conductive heat flux, and the coefficients of that relation form the resistance matrix. R q q is the thermal resistance. R mu mu is the mass-transfer resistance. The off-diagonal entries are the cross-coupling resistances, which Onsager reciprocity makes equal; together with the second law that leaves three independent coefficients. On the right, the same relation is written row by row.

The two driving forces are at the bottom left. The thermal driving force is the difference of inverse temperatures between the liquid boundary x l and the vapor boundary x v. The chemical driving force is the difference of chemical potential over temperature between the same two boundaries, plus a reference enthalpy times the thermal difference. That last term appears because the matrix is written with the conductive heat flux, which changes across the interface; the heat-flux convention alpha fixes where that flux and its reference enthalpy are taken: the liquid side, the vapor side or the far field. The thermal resistance, the thermal force and the entropy production do not depend on alpha. At equilibrium the temperatures and chemical potentials are equal and both forces vanish.

The schematic shows what the closure sees for our condensing system: the liquid, the interface between x l and x v, and the vapor. The temperature jumps from T l to T v across the interface, the fluxes point from the vapor toward the liquid, and the three resistances belong to the interface. The conclusions hold for steady, planar, near-isobaric condensation. In Study 2 the upper boundary can also be moved further into the vapor; on this slide it is the vapor boundary.
""",
    )
    s.textbox(
        "Near equilibrium the driving forces are linear in the fluxes; the coefficients form the resistance matrix",
        box=(0.5, 0.9, 6.1, 0.8), size=18,
    )
    s.equation(E_R, box=(0.5, 1.62, 6.1, 1.2), size=24)
    bullets(s, [
        "R_{qq}: thermal resistance",
        "R_{μμ}: mass-transfer resistance",
        "R_{qμ} = R_{μq}: cross-coupling resistances (Onsager reciprocity)",
    ], box=(0.5, 2.9, 6.1, 1.7), size=18)
    label(s, "Driving forces", box=(0.5, 4.62, 6.1, 0.4), size=18)
    s.equation(E_XQ_V, box=(0.5, 5.0, 6.1, 0.78), size=20)
    s.equation(E_XMU_V, box=(0.5, 5.78, 6.1, 0.86), size=20)

    s.textbox(
        "**Valid for:** steady state, planar interface, near-isobaric conditions",
        box=(6.9, 0.9, 5.95, 0.75), size=18,
    )
    s.textbox("(1)", box=(6.9, 1.8, 0.6, 0.45), size=18, color=GREY)
    s.equation(E_ROW_MU, box=(7.5, 1.7, 5.35, 0.62), size=22)
    s.textbox("(2)", box=(6.9, 2.42, 0.6, 0.45), size=18, color=GREY)
    s.equation(E_ROW_Q, box=(7.5, 2.32, 5.35, 0.62), size=22)
    s.textbox("α: heat-flux convention (L, V or ∞)", box=(6.9, 2.98, 5.95, 0.42), size=18, color=GREY, align="center")
    s.figure(
        FIG / "sch_interface_matrix.pdf", box=(6.9, 3.42, 5.95, 3.2),
        alt="Schematic of a condensing liquid–vapor interface as the resistance matrix sees it: liquid on the left, vapor on the right, and the interface between the liquid boundary x_l and the vapor boundary x_v. The temperature line rises gently in the liquid, jumps from T_l to T_v across the interface and rises in the vapor. Arrows show the mass flux J_m and the conductive heat fluxes J_q^L and J_q^V pointing from the vapor toward the liquid. The resistances R_qq, R_qμ and R_μμ are written in the interface.",
    )
    cite(s, "Bedeaux & Kjelstrup, 1999, Physica A; Kjelstrup & Bedeaux, 2008; schematic after Homes & Vrabec, 2024, Phys. Fluids")


def earlier_md_studies(deck):
    """Study 2 (task008): the earlier MD work on one slim slide, with the gap (task007's framing)."""
    s = deck.slide(
        "Title Only",
        title="Earlier MD studies of interfacial resistivities",
        notes="""
Molecular dynamics is well suited to evaluating interfacial resistivities, because it resolves the temperature, density and enthalpy fields without prescribed accommodation coefficients. Røsjorde and co-workers validated the local-equilibrium assumption at the interface under gradients of order 0.1 kelvin per nanometer, and obtained the full transfer-coefficient matrix from steady condensation, using heat exchange and particle relocation. Onsager reciprocity was tested by NEMD, and the integral relations linking the matrix to local profiles were verified.

More recently, Homes and Vrabec obtained the interfacial resistivities in two limiting scenarios, and a follow-up by Homes and co-workers used the same two scenarios to compare MD with Enskog–Vlasov DSMC. In the evaporation scenario the vapor-side heat flux is zero; in the heat-flux scenario there is no net particle flux. (If asked, from their paper: their direct method gives two of the four resistivities per run, and their integral relations need a constant pressure, which they state held only in the heat-flux scenario. The backup slide compares the scenarios with this work.)

Our condensing system has both fluxes at once. Having both is not new in itself: Røsjorde and co-workers had both in 2001. What the limiting scenarios leave out is a vapor heat flux together with a mass flux. And for a continuum model the resistivities are integrated over a chosen domain, and their values depend on it. So what is needed are local resistivities, resolved across the interface and into the adjacent vapor.
""",
    )
    bullets(s, [
        "Local equilibrium holds at the interface under gradients of order 0.1 K/nm (Røsjorde 2000)",
        "Full matrix from steady condensation, with heat exchange and particle relocation (Røsjorde 2001)",
        "Onsager reciprocity tested (Xu 2006); integral relations verified (Johannessen 2006, Ge 2007, Glavatskiy 2010)",
        "Two limiting scenarios, without a vapor heat flux or without a particle flux (Homes 2024, 2025)",
        "Integrated values depend on the chosen domain",
        "**Needed: local resistivities across the interface and into the adjacent vapor**",
    ], box=(0.6, 1.0, 12.1, 5.2), size=20)
    cite(
        s,
        "Røsjorde et al., 2000, 2001, J. Colloid Interface Sci.; Xu et al., 2006, J. Colloid Interface Sci.; Johannessen & Bedeaux, 2006, Physica A; Ge et al., 2007, Phys. Rev. E; Glavatskiy & Bedeaux, 2010, J. Chem. Phys.; Homes & Vrabec, 2024, Phys. Fluids; Homes et al., 2025, IJHMT",
        top=6.5, height=0.75,
    )
