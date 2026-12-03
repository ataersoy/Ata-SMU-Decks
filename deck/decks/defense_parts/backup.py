"""Backup slides, after "Thank you": a linked index, then four sections with a divider each.

1. The MD system: MD against continuum solvers (task010), the steady nanopump (task012).
2. Study 2: the derivations and the Homes table that tasks/task008-study2-restructure moved out
   of the talk. They follow the dissertation's Secs. "Entropy Production and Driving Forces",
   "Interfacial Resistance Closure", "Far-Field Heat-Flux Convention" and "Chemical-Potential
   Reconstruction" (coupled-resistivities.tex). Added since: the kinetic-theory coupling
   (task011), the inputs of the fit (task014, and Chapman-Enskog from task013-heos-backup), the
   far-field relations (task016) and the dependence on x_f and x_v (task009; question X1 / K3).
3. The Helmholtz-energy equation of state and a proposed solver (task013-heos-backup).
4. Beyond the dissertation: transition state theory against atom tracking (task005).

The slides with a module of their own (decks/backup_*.py, kinetic_coupling.py) also build as
standalone files. Their code exists once; this module only calls it. tasks/task017-merge-backup-slides
put them in this order (the author's decisions are in its README). A new backup slide needs an
entry() call after it, which puts it on the index and gives it the link back.
"""

from ..backup_chapman_enskog import slide as conductivity_slide
from ..backup_heos import domain_slide, loop_slide, resistance_slide, state_slide, theory_slide, use_slide
from ..backup_leb_geometry import geometry_slide
from ..backup_md_continuum import methods_slide, same_problem_slide
from ..backup_nanopump_steady import steady_slide
from ..backup_tst import argon_slide, field_slide, systems_slide, water_slide
from .common import BLUE, FIG, GREY, INK, bullets, caption, cite, divider, label, link, table
from .kinetic_coupling import coupling_slide

E_JE = r"J_e = J_q(x) + J_m\,h(x)"
E_BAL = (
    r"J_m h_l + J_q^L = J_m h_v + J_q^V \quad\Rightarrow\quad "
    r"J_q^L - J_q^V = J_m\left(h_v - h_l\right) = J_m\,\Delta h_{vap}"
)
E_FAR = r"J_m h_\infty = J_m h_l + J_q^L \quad\Rightarrow\quad J_q^L = J_m\left(h_\infty - h_l\right)"
E_SIG = (
    r"\sigma(x) = J_q(x)\,\frac{\partial}{\partial x}\left(\frac{1}{T(x)}\right) \ge 0, \qquad "
    r"\dot{\sigma}^s = \int_{x_l}^{x_u} J_q(x)\,\frac{\partial}{\partial x}\left(\frac{1}{T(x)}\right)\mathrm{d}x"
)
E_GDF = r"\mathrm{d}\left(\frac{\mu}{T}\right) = \frac{v}{T}\,\mathrm{d}P + h\,\mathrm{d}\left(\frac{1}{T}\right)"
E_GD = r"\frac{\partial}{\partial x}\left(\frac{\mu(x)}{T(x)}\right) = h(x)\,\frac{\partial}{\partial x}\left(\frac{1}{T(x)}\right)"
E_SIGE = (
    r"\dot{\sigma}^s = J_e\left(\frac{1}{T_u} - \frac{1}{T_l}\right) + "
    r"J_m\left(\frac{\mu_l}{T_l} - \frac{\mu_u}{T_u}\right)"
)
E_SIGQ = (
    r"\dot{\sigma}^s = J_q(x)\left(\frac{1}{T_u} - \frac{1}{T_l}\right) + "
    r"J_m\left[\frac{\mu_l}{T_l} - \frac{\mu_u}{T_u} + h(x)\left(\frac{1}{T_u} - \frac{1}{T_l}\right)\right]"
)
E_CONV = r"J_q^\alpha = J_e - J_m h_\alpha"
E_BIL = r"\dot{\sigma}^s = J_q^\alpha X_q + J_m X_\mu^\alpha \ge 0"
E_X = (
    r"X_q = \frac{1}{T_u} - \frac{1}{T_l}, \qquad "
    r"X_\mu^\alpha = \frac{\mu_l}{T_l} - \frac{\mu_u}{T_u} + h_\alpha\left(\frac{1}{T_u} - \frac{1}{T_l}\right)"
)
E_2ND = (
    r"R^\alpha_{\mu\mu} > 0,\quad R_{qq} > 0,\quad R^\alpha_{\mu\mu}R_{qq} - \left(R^\alpha_{q\mu}\right)^2 > 0, "
    r"\qquad R^\alpha_{q\mu} = R^\alpha_{\mu q}"
)
E_INV = (
    r"\begin{bmatrix} J_m \\ J_q^\alpha \end{bmatrix} = "
    r"\frac{1}{R^\alpha_{\mu\mu}R_{qq} - \left(R^\alpha_{q\mu}\right)^2}"
    r"\begin{bmatrix} R_{qq} & -R^\alpha_{q\mu} \\ -R^\alpha_{q\mu} & R^\alpha_{\mu\mu} \end{bmatrix}"
    r"\begin{bmatrix} X_\mu^\alpha \\ X_q \end{bmatrix}"
)
E_MU = (
    r"\frac{\mu_l}{T_l} - \frac{\mu_u}{T_u} = "
    r"\int_{x_u}^{x_l} h(x)\,\frac{\partial}{\partial x}\left(\frac{1}{T(x)}\right)\mathrm{d}x"
)
E_FARFIELD = r"J_q^\infty = 0:\quad X_q = R_{q\mu}J_m, \quad \dot{\sigma}^s = R_{\mu\mu}J_m^2"
E_FF_REF = (
    r"h_\infty = \frac{J_e}{J_m} \quad\Rightarrow\quad J_q^\infty = J_e - J_m h_\infty = 0, \qquad "
    r"J_q(x) = J_m\left[h_\infty - h(x)\right] = J_m\,\Delta h_\infty(x)"
)
E_FF_X1 = r"\frac{\partial}{\partial x}\left(\frac{1}{T}\right) = r_{qq}\,J_q"
E_FF_X2 = r"r_{qq}\,J_q = r_{qq}\,\Delta h_\infty\,J_m = r_{q\mu}\,J_m"
E_FF_X3 = r"X_q = \frac{1}{T_u} - \frac{1}{T_l} = J_m\int_{x_l}^{x_u} r_{q\mu}\,\mathrm{d}x = R_{q\mu}\,J_m"
E_FF_S1 = r"\sigma = J_q\,\frac{\partial}{\partial x}\left(\frac{1}{T}\right) = r_{qq}\,J_q^2"
E_FF_S2 = r"r_{qq}\,J_q^2 = r_{qq}\left(\Delta h_\infty\right)^2 J_m^2 = r_{\mu\mu}\,J_m^2"
E_FF_S3 = r"\dot{\sigma}^s = \int_{x_l}^{x_u} \sigma\,\mathrm{d}x = J_m^2\int_{x_l}^{x_u} r_{\mu\mu}\,\mathrm{d}x = R_{\mu\mu}\,J_m^2"
E_FF_MX = r"X_q = R_{q\mu}\,J_m + R_{qq}\,J_q^\infty = R_{q\mu}\,J_m"
E_FF_MS = r"\dot{\sigma}^s = J_q^\infty X_q + J_m X_\mu^\infty = R_{\mu\mu}\,J_m^2"
E_XMUI = (
    r"X_\mu^\alpha(x_u) = \int_{x_u}^{x_l} h(x)\,\frac{\partial}{\partial x}\left(\frac{1}{T(x)}\right)\mathrm{d}x "
    r"+ h_\alpha\left(\frac{1}{T_u} - \frac{1}{T_l}\right)"
)


def add(deck):
    index = deck.slide(
        "Title Only",
        title="Backup slides",
        notes="""
The backup slides by topic, for the question period. In the slide show, click a line to jump to its slide; "Index" at the bottom left of each backup slide comes back here.
""",
    )
    sections = []

    def section(heading):
        sections.append((heading, []))

    def entry(text):
        """List the slide that was added last on the index, under the current section."""
        sections[-1][1].append((text, deck._builders[-1]))

    section("The MD system")
    _md_system(deck, entry)
    section("Study 2")
    _study2(deck, entry)
    section("Equation of state, proposed solver")
    _equation_of_state(deck, entry)
    section("Beyond the dissertation (unpublished)")
    _beyond(deck, entry)
    _fill_index(index, sections)


def _fill_index(index, sections):
    """Two columns of links: Study 2 on the right, the other sections on the left."""
    md, study2, eos, beyond = sections
    row = 0.345
    for left, column in ((0.5, (md, eos, beyond)), (6.9, (study2,))):
        top = 0.92
        for heading, entries in column:
            label(index, heading, box=(left, top, 6.0, 0.38), size=18)
            top += row + 0.02
            for text, target in entries:
                line = index.textbox(text, box=(left + 0.2, top, 5.8, 0.38), size=18, color=INK, name="Index entry")
                link(line, target)
                back = target.textbox("Index", box=(0.12, 6.78, 0.85, 0.3), size=12, color=BLUE, name="Caption index link")
                link(back, index)
                top += row
            top += 0.14


def _md_system(deck, entry):
    divider(
        deck,
        "Backup: the MD system",
        "How MD differs from a continuum solver, and why the nanopump runs steadily",
        "Chapters 2 and 3",
        notes="""
Two slides on molecular dynamics and continuum solvers: the same nanochannel as each method sees it, and published work by Chandra and co-workers that solved one argon nanochannel with both. Then one slide on why the nanopump reaches a steady state with a stationary interface; its interface positions are a new analysis of the stored runs, not in the dissertation.
""",
    )
    methods_slide(deck)
    entry("MD against a continuum solver")
    same_problem_slide(deck)
    entry("One channel, both methods (Chandra 2021)")
    steady_slide(deck)
    entry("Why the nanopump is steady (movie)")


def _equation_of_state(deck, entry):
    divider(
        deck,
        "Backup: HEOS and a proposed solver",
        "The Helmholtz-energy equation of state (HEOS), and a solver built on it",
        "Chapter 4 and Appendix A · The solver is future research",
        notes="""
Three slides on the Helmholtz-energy equation of state, HEOS: the theory, how a state follows from temperature and pressure, and how the dissertation uses it, which is only to compare the simulated vapor with real argon. Then three slides on a solver that would combine an HEOS of the simulated fluid, the resistance matrix from MD and the vapor energy balance. The solver is a proposal for future research; the dissertation has the relations, not the assembled algorithm, and there is no solver result.
""",
    )
    theory_slide(deck)
    entry("HEOS: the theory")
    state_slide(deck)
    entry("HEOS: a state from T and p")
    use_slide(deck)
    entry("Real argon against the MD vapor")
    domain_slide(deck)
    entry("Solver: givens and unknowns")
    resistance_slide(deck)
    entry("Solver: where the resistances come from")
    loop_slide(deck)
    entry("Solver: the algorithm")


def _beyond(deck, entry):
    divider(
        deck,
        "Backup: beyond the dissertation",
        "Does transition state theory (TST) predict the atom-tracking coefficient?",
        "Unpublished work · Argon on platinum, water on silicon",
        notes="""
None of this is in the dissertation, and it is not published. It is relevant if the question is about other temperatures, water, or predicting the coefficient without counting. Atom tracking is the reference, and transition state theory is the prediction under test.

If asked how the argon values relate to the coefficient of about 0.47 at equilibrium in Study 1: these are different simulations, liquid films on a platinum wall instead of the nanochannel. The comparison table has no 110 kelvin value; its counted condensation coefficients are 0.55 at 105 kelvin and 0.49 at 115 kelvin, so the nanochannel value at 110 kelvin is lower than both. I have not traced the difference.
""",
    )
    systems_slide(deck)
    entry("The argon and water films")
    argon_slide(deck)
    entry("Argon: TST against atom tracking")
    water_slide(deck)
    entry("Water: TST against atom tracking")
    field_slide(deck)
    entry("Water: effect of an electric field")


def _study2(deck, entry):
    divider(
        deck,
        "Backup: Study 2",
        "Derivations, earlier MD work, inputs of the fit, and the boundaries x_{v} and x_{f}",
        "Chapter 4",
        notes="""
Backup slides for the question period: how kinetic-theory models couple heat and mass, the energy-flux split, the derivation of the driving forces from the entropy production, the second-law conditions and the inverse matrix, the chemical driving force from the profiles, the comparison with the limiting scenarios of Homes and co-workers, how the interface center and width of the fit were set, the vapor conductivity from Chapman–Enskog theory, the thermal force and the entropy production in the far-field convention, and two slides on how much the results depend on the far-field boundary x f and the vapor boundary x v.
""",
    )

    # ── B0 Heat and mass in kinetic-theory models (task011) ─────────────────
    coupling_slide(deck)
    entry("Kinetic theory: coupling heat and mass")

    # ── B1 Energy-flux decomposition (the talk's slide before task008) ──────
    s = deck.slide(
        "Title Only",
        title="Splitting the energy flux into heat and enthalpy",
        notes="""
At steady state the total energy flux J e and the mass flux J m are spatially constant, while the conductive heat flux and the specific enthalpy vary through the interface and the conductive vapor region. So the energy flux splits into conduction plus the enthalpy carried by the net mass flux.

Evaluated at the liquid and vapor boundaries, this gives the interfacial energy balance: the change in conductive heat flux across the interface balances the latent heat carried by condensation, the Stefan condition. Evaluated between the liquid boundary and the far field, where the conductive heat flux vanishes and convection alone carries the energy, it gives the liquid-side heat flux in terms of the far-field enthalpy.
""",
    )
    label(s, "Steady state: conduction plus the enthalpy carried by the net mass flux", box=(0.6, 0.85, 12.1, 0.42), size=18)
    s.equation(E_JE, box=(0.6, 1.3, 12.1, 0.75), size=28)
    label(s, "Interfacial energy balance across the interface: the Stefan condition", box=(0.6, 2.2, 12.1, 0.42), size=18)
    s.equation(E_BAL, box=(0.6, 2.65, 12.1, 0.75), size=24)
    label(s, "Liquid boundary to the far field, where the conductive heat flux vanishes", box=(0.6, 3.55, 12.1, 0.42), size=18)
    s.equation(E_FAR, box=(0.6, 4.0, 12.1, 0.75), size=24)
    bullets(s, [
        "J_{e} and J_{m} are spatially constant; J_{q}(x) and h(x) vary through the interface and the conductive vapor region",
        "Far field: the enthalpy plateaus and convection alone carries J_{e}",
    ], box=(0.6, 4.95, 12.1, 1.5), size=20)
    cite(s, "Stefan, 1891, Ann. Phys.; Schrage, 1953")
    entry("Splitting the energy flux")

    # ── B2 Entropy production over the control volume ───────────────────────
    s = deck.slide(
        "Title Only",
        title="Entropy production across the control volume",
        notes="""
For a one-component system at steady state, the local entropy production is the conductive heat flux times the gradient of inverse temperature, and the second law requires it to be non-negative. Integrating over the control volume from x l to x u gives the surface entropy production.

The chemical potential is related to the enthalpy, the temperature and the pressure through the Gibbs–Duhem relation in the middle. Under the present near-isobaric conditions, which the pressure profiles confirm, the pressure term is negligible, which leaves the identity on the right: the gradient of mu over T is the enthalpy times the gradient of inverse temperature.

Substituting the energy-flux split, J q equals J e minus J m h, into the integral, and integrating the enthalpy term with that identity, gives the last line: the energy flux times the difference of inverse temperatures, plus the mass flux times the difference of mu over T. Both fluxes there are spatially constant, but the energy flux still contains the enthalpy convected by the mass flux. The next slide removes it.
""",
    )
    label(s, "Local entropy production and its integral over the control volume", box=(0.6, 0.82, 12.1, 0.42), size=18)
    s.equation(E_SIG, box=(0.4, 1.25, 12.5, 1.1), size=22)
    label(s, "Gibbs–Duhem relation; near-isobaric, the pressure term is negligible", box=(0.6, 2.5, 12.1, 0.42), size=18)
    s.equation(E_GDF, box=(0.4, 2.93, 6.0, 1.0), size=22)
    s.equation(E_GD, box=(6.7, 2.93, 6.2, 1.0), size=22)
    label(s, "Substituting the energy-flux split and integrating the enthalpy term", box=(0.6, 4.1, 12.1, 0.42), size=18)
    s.equation(E_SIGE, box=(0.6, 4.53, 12.1, 1.05), size=22)
    s.textbox(
        "Both fluxes are spatially constant, but J_{e} still contains the enthalpy convected by J_{m}",
        box=(0.6, 5.75, 12.1, 0.5), size=18, color=GREY, align="center",
    )
    cite(s, "Kjelstrup & Bedeaux, 2008; Johannessen & Bedeaux, 2006, Physica A")
    entry("Entropy production")

    # ── B3 From entropy production to the forces ────────────────────────────
    s = deck.slide(
        "Title Only",
        title="From entropy production to the driving forces",
        notes="""
Substituting the energy-flux split once more gives the entropy production with the conductive heat flux instead of the total energy flux. It holds at every position, because the energy flux is spatially constant, although the conductive heat flux and the enthalpy vary with position.

A spatially constant heat flux therefore needs a choice of evaluation position, and with it a reference enthalpy, and that choice is not unique. The heat-flux convention alpha labels it: L, V and infinity evaluate the split at the liquid boundary, at the vapor boundary and in the far field, and set the reference enthalpy to h l, h v and h infinity. The liquid-side and vapor-side conventions recover the measurable heat fluxes on the two sides.

With a convention chosen, the entropy production is a sum of fluxes times conjugate forces: the heat flux times the thermal driving force, plus the mass flux times the chemical driving force. The entropy production and the thermal force do not depend on the convention; the chemical force does.
""",
    )
    label(s, "With the conductive heat flux instead of the energy flux; it holds at every position", box=(0.6, 0.82, 12.1, 0.42), size=18)
    s.equation(E_SIGQ, box=(0.4, 1.25, 12.5, 1.05), size=20)
    label(s, "Heat-flux convention α: where the heat flux and its reference enthalpy are taken", box=(0.6, 2.42, 12.1, 0.42), size=18)
    s.equation(E_CONV, box=(0.6, 2.85, 4.6, 0.62), size=22)
    s.textbox(
        "α = L, V, ∞: h_{α} = h_{l}, h_{v}, h_{∞} (liquid side, vapor side, far field)",
        box=(5.4, 2.93, 7.4, 0.5), size=18,
    )
    label(s, "Fluxes times conjugate forces", box=(0.6, 3.62, 12.1, 0.42), size=18)
    s.equation(E_BIL, box=(0.6, 4.05, 12.1, 0.62), size=22)
    s.equation(E_X, box=(0.6, 4.72, 12.1, 1.05), size=22)
    s.textbox(
        "X_{q} and the entropy production do not depend on α; X_{μ} does",
        box=(0.6, 5.88, 12.1, 0.5), size=18, color=GREY, align="center",
    )
    cite(s, "Kjelstrup & Bedeaux, 2008; Johannessen & Bedeaux, 2006, Physica A; Glavatskiy & Bedeaux, 2010, J. Chem. Phys.")
    entry("Driving forces")

    # ── B4 Second law, reciprocity, inverse matrix, conventions ─────────────
    s = deck.slide(
        "Title Only",
        title="Second law, reciprocity and the inverse matrix",
        notes="""
The second law requires the diagonal entries and the determinant of the resistance matrix to be positive, and Onsager reciprocity makes the cross-coupling entries equal, which leaves three independent coefficients. The matrix can be inverted to recover the fluxes from the forces. When the mass flux vanishes, the thermal row reduces to a contact-resistance relation; if the cross-coupling is neglected, the closure reduces to a scalar mass-transfer relation.

The heat-flux conventions L, V and infinity take the reference enthalpy at the liquid boundary, the vapor boundary or the far field. The thermal resistance, the thermal force and the entropy production do not depend on the convention. I report the coefficients in the far-field convention. There the reference enthalpy is the enthalpy at which convection alone carries the energy flux, J e over J m, so the far-field heat flux vanishes identically, and the conductive heat flux at any position is the mass flux times the local enthalpy deficit. The force–flux consistency check uses the liquid-side convention, with the measured liquid-side heat flux.
""",
    )
    s.equation(E_2ND, box=(0.6, 0.9, 12.1, 0.88), size=22)
    label(s, "The inverse returns the fluxes from the forces", box=(0.6, 1.9, 12.1, 0.42), size=18)
    s.equation(E_INV, box=(0.6, 2.33, 12.1, 1.45), size=22)
    bullets(s, [
        "Second law and Onsager reciprocity leave three independent coefficients",
        "With J_{m} = 0 the thermal row is a contact resistance; without cross-coupling the closure is a scalar mass-transfer relation",
        "R_{qq}, X_{q} and the entropy production do not depend on α; the reported coefficients use α = ∞",
        "Far-field convention: h_{∞} = J_{e}/J_{m}, so J_{q}^{∞} = 0 and J_{q}(x) = J_{m}Δh_{∞}(x)",
    ], box=(0.6, 3.9, 12.1, 2.75), size=20)
    cite(s, "Johannessen & Bedeaux, 2006, Physica A; Glavatskiy & Bedeaux, 2010, J. Chem. Phys.; Homes & Vrabec, 2024, Phys. Fluids")
    entry("Second law, reciprocity, inverse matrix")

    # ── B5 Chemical driving force from the profiles ─────────────────────────
    s = deck.slide(
        "Title Only",
        title="Chemical driving force from the profiles",
        notes="""
The chemical potential is not sampled directly in the simulations. Integrating the near-isobaric Gibbs–Duhem identity between the two boundaries gives the difference of mu over T as an integral of the enthalpy times the gradient of inverse temperature. Substituting that into the definition of the chemical driving force gives the second line, which needs only the enthalpy and temperature profiles and the reference enthalpy of the chosen convention.

The interfacial driving forces are obtained with the upper boundary at the vapor boundary x v. The total driving forces are the converged values as the upper boundary goes to infinity. The thermal force does not depend on the heat-flux convention.
""",
    )
    label(s, "The chemical potential is not sampled: integrate the near-isobaric Gibbs–Duhem identity", box=(0.6, 0.85, 12.1, 0.42), size=18)
    s.equation(E_MU, box=(0.6, 1.3, 12.1, 1.15), size=24)
    label(s, "Chemical driving force for heat-flux convention α", box=(0.6, 2.65, 12.1, 0.42), size=18)
    s.equation(E_XMUI, box=(0.6, 3.1, 12.1, 1.15), size=24)
    bullets(s, [
        "Interfacial forces: x_{u} = x_{v}; total forces: the converged values for x_{u} → ∞",
        "Only h(x), T(x) and the reference enthalpy h_{α} are needed",
    ], box=(0.6, 4.5, 12.1, 1.6), size=20)
    cite(s, "Kjelstrup & Bedeaux, 2008; Johannessen & Bedeaux, 2006, Physica A")
    entry("Chemical driving force from the profiles")

    # ── B6 Homes' limiting scenarios (task007; the talk's slide before task008) ──
    s = deck.slide(
        "Title Only",
        title="Earlier MD studies set one flux to zero",
        notes="""
Homes and Vrabec obtained the interfacial resistivities from molecular dynamics in two limiting scenarios, and a follow-up by Homes and co-workers used the same two scenarios to compare MD with Enskog–Vlasov DSMC. In the evaporation scenario the vapor-side heat flux is zero, so the vapor temperature is constant; in the heat-flux scenario there is no net particle flux. Their direct method needs one flux to vanish: each run then gives two of the four resistivities, so the two cross coefficients come from different runs, and they report that reciprocity cannot be fully confirmed, but also not refuted. Their integral relations, which use the local temperature, enthalpy and heat-flux profiles, need a constant pressure, and they state that this held only in the heat-flux scenario, so their local route was used only with zero particle flux. Even with one flux zero the coupling remains: a conductive heat flux without net mass flux still produces a chemical-potential difference across the interface.

Our condensing system has both fluxes at once. The vapor-side conductive heat flux is about 2 percent of the total energy flux near equilibrium and 13 to 39 percent in the thermally non-equilibrium cases, and the conditions are near-isobaric, so the local resistivities can be resolved across the interface and into the adjacent vapor. Having both fluxes is not new in itself: Røsjorde and co-workers had both in steady condensation in 2001, as the slide on the earlier MD studies says. What the limiting scenarios leave out is a vapor heat flux together with a mass flux, and that is where Study 2 finds, at the higher heating and cooling rates, most of the thermal resistance up to the far-field boundary: in the vapor next to the interface.
""",
    )
    table(s, [
        ["", "Homes: evaporation", "Homes: heat flux", "This work: condensation"],
        ["Mass flux", "j_{p} ≠ 0", "j_{p} = 0", "J_{m} ≠ 0"],
        ["Vapor-side heat flux", "q_{v} = 0", "q_{v} ≠ 0", "J_{q}^{V}: about 2 % of J_{e} near equilibrium, 13–39 % away from it"],
        ["Resistivities from local profiles", "Not used: pressure gradient", "All four, from one run", "Near-isobaric; resolved across the interface and into the vapor"],
    ], box=(0.5, 1.0, 12.3, 3.7), col_widths=(2.7, 2.6, 2.6, 4.4), size=18, first_col_left=True)
    label(
        s,
        "Neither limiting scenario has a vapor heat flux together with a mass flux. Here both are present, and the local resistivities are resolved into the adjacent vapor.",
        box=(0.5, 4.95, 12.3, 1.1), size=20,
    )
    cite(s, "Homes & Vrabec, 2024, Phys. Fluids; Homes et al., 2025, IJHMT")
    entry("Earlier MD studies: one flux set to zero")

    # ── Inputs of the fit (task014, task013-heos-backup) ────────────────────
    geometry_slide(deck)
    entry("Fit: interface center and width")
    conductivity_slide(deck)
    entry("Fit: vapor conductivity (Chapman–Enskog)")

    # ── B6b The far-field relations (task016) ───────────────────────────────
    s = deck.slide(
        "Title Only",
        title="X_{q} and entropy in the far-field convention",
        notes="""
This slide derives the two relations that the next slide starts from: in the far-field convention the thermal driving force is R q mu times J m, and the entropy production is R mu mu times J m squared.

The starting point is the reference enthalpy. The far-field convention takes it as J e over J m, the enthalpy at which convection alone carries the energy flux. The reference heat flux J q infinity is then zero by construction. The local conductive heat flux is not zero: it is the mass flux times the local enthalpy deficit, h infinity minus h of x.

On the left, the thermal force. The definition of the local thermal resistivity says that the gradient of inverse temperature is r q q times J q. Insert the heat flux: r q q times the enthalpy deficit is the local cross-coupling resistivity, so the gradient is r q mu times J m. The mass flux is spatially constant, so it comes out of the integral from x l to x u, and what remains is the integrated cross-coupling resistance.

On the right, the entropy production. Locally it is the heat flux times the same gradient, so r q q times J q squared. Inserting the heat flux twice gives r q q times the enthalpy deficit squared, which is the local mass-transfer resistivity, times J m squared. Integrating gives R mu mu times J m squared.

The last row is the same result read from the resistance matrix. With J q infinity zero, the thermal row keeps only its cross-coupling term, and the entropy production keeps only the mass flux times the chemical driving force, which is R mu mu times J m.

If asked whether the thermal resistance has vanished from the physics: no. The integrated R q q drops out, but the local r q q is inside both r q mu and r mu mu, weighted by the enthalpy deficit and by its square. The deficit vanishes in the far field, so these two integrals converge, while R q q, which has no such weight, keeps growing. That is the next slide.

If asked whether this depends on the convention: the two values do not. In the liquid-side or vapor-side convention the reference heat flux is in general not zero, so the R q q terms stay in the expressions, but the thermal force and the entropy production are the same numbers.
""",
    )
    label(s, "Far-field convention: the enthalpy at which convection alone carries the energy flux", box=(0.6, 0.82, 12.1, 0.42), size=18)
    s.equation(E_FF_REF, box=(0.4, 1.22, 12.5, 0.9), size=20)
    columns = [
        (0.4, "Thermal driving force", (E_FF_X1, E_FF_X2, E_FF_X3)),
        (6.75, "Entropy production", (E_FF_S1, E_FF_S2, E_FF_S3)),
    ]
    for left, heading, (local, inserted, integrated) in columns:
        label(s, heading, box=(left, 2.2, 6.15, 0.42), size=18, align="center")
        s.equation(local, box=(left, 2.6, 6.15, 0.85), size=20)
        s.equation(inserted, box=(left, 3.47, 6.15, 0.5), size=20)
        s.equation(integrated, box=(left, 4.02, 6.15, 0.95), size=20)
    label(s, "The same from the resistance matrix: the reference heat flux is zero", box=(0.6, 5.07, 12.1, 0.42), size=18)
    s.equation(E_FF_MX, box=(0.4, 5.47, 6.15, 0.5), size=20)
    s.equation(E_FF_MS, box=(6.75, 5.47, 6.15, 0.5), size=20)
    s.textbox(
        "Only the reference flux J_{q}^{∞} is zero, not J_{q}(x); both relations hold at any x_{u}",
        box=(0.6, 6.1, 12.1, 0.45), size=18, color=GREY, align="center",
    )
    cite(s, "Chapter 4, Far-Field Heat-Flux Convention; Johannessen & Bedeaux, 2006, Physica A")
    entry("Far-field convention: X_{q} and entropy")

    # ── B7 What changes beyond x_f (task009) ────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Beyond x_{f} only the thermal resistance grows",
        notes="""
If asked how much the results depend on where the far-field boundary is placed: this is the 15 nanowatt reconstruction from Chapter 4, with the conductive share of the energy flux on top and, below, the accumulated fractions of three quantities from the liquid boundary outward. The shaded region is beyond the 300 angstrom MD sampling window, where the curves follow the LEB reconstruction, whose vapor length ell is set by transport properties, not fitted.

The conductive heat flux decays through the conductive vapor region and has nearly vanished at x f. By x f, 99 percent of the thermal driving force has accumulated, more than 99.98 percent of the entropy production, and the mass-transfer resistance is within 0.011 percent of its total. Only the thermal resistance keeps rising, because the local resistivity tends to the Fourier value of the bulk vapor, one over lambda T infinity squared.

In the far-field heat-flux convention, the one of the reported matrix, the reference conductive heat flux is zero, so the thermal driving force is R q mu times J m and the entropy production is R mu mu times J m squared; the effective thermal resistance enters neither. Moving x f further out only adds bulk-vapor Fourier resistance, which a continuum model that starts at x f resolves itself. So R q q effective depends on the 99 percent threshold by design, while the forces, the entropy production and the total cross-coupling and mass-transfer resistances do not.
""",
    )
    s.figure(
        FIG / "bk_beyond_xf_nw15.pdf", box=(0.35, 0.82, 6.35, 5.35),
        alt="At 15 nW: (a) the conductive share of the energy flux decays from about 28 percent at x_v to nearly zero at x_f; (b) the accumulated thermal driving force and entropy production reach 1 by x_f, while R_qq(x)/R_qq(x_f) passes 1 at x_f and keeps rising linearly.",
    )
    caption(s, "15 nW; shaded: beyond the MD sampling window", box=(0.35, 6.2, 6.35, 0.42), size=14)
    s.equation(E_FARFIELD, box=(6.95, 0.9, 6.0, 0.6), size=20, align="left")
    bullets(s, [
        "(a) J_{q} decays through the conductive vapor region and has nearly vanished at x_{f}",
        "(b) By x_{f}: 99 % of X_{q}, more than 99.98 % of σ; R_{μμ} within 0.011 % of its total",
        "Beyond x_{f}, r_{qq} → 1/(λT_{∞}^{2}): only bulk-vapor Fourier resistance is added, which a continuum model resolves itself",
        "R_{qq}^{eff} **depends on the 99 % threshold by design;** X_{q}, σ, R_{qμ}^{tot} and R_{μμ}^{tot} **do not**",
    ], box=(7.05, 1.6, 5.9, 5.0), size=18)
    cite(s, "Far-field heat-flux convention; Chapter 4, Effective Thermal Resistance and Entropy Production")
    entry("Beyond x_{f}: what still changes")

    # ── B8 The vapor boundary x_v (task009) ─────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="The vapor boundary x_{v} and its sensitivity",
        notes="""
If asked why the vapor boundary sits 35 angstroms beyond the liquid boundary: in the equilibrium case the vapor density departs from the saturation value by 1.2 percent at about 35 angstroms from the interface, and that distance is adopted in every case for consistency. The liquid boundary is where the density first deviates from the linear bulk-liquid fit by more than 15 kilograms per cubic meter, about 1.2 percent of the equilibrium liquid density; the figure shows both for 15 nanowatts.

The vapor boundary is not meant to mark the edge of the Knudsen layer. That layer, 1.0 to 2.4 mean free paths thick, ends near x v, so the interfacial resistivities retain most of it, and the thermal-resistivity peak, 24 to 27 angstroms beyond x l, lies inside the interface.

With the adopted boundaries the interface produces 79 to 96 percent of the entropy in the thermally non-equilibrium cases; across the sensitivity scenarios that vary the interface boundaries and the reconstruction closure, 63.9 to 97.6 percent. In Study 1, both boundaries were shifted by plus or minus 2.5 angstroms, about 7 percent of the interface thickness, and the effect was propagated into the coefficients' error bars.

(Author: the dissertation states the 63.9 to 97.6 percent range but does not describe the scenarios or give the matrix for another x v. Be ready to say what was varied.)
""",
    )
    s.figure(
        FIG / "boundary_detection_method_4.png", box=(0.4, 1.0, 6.0, 3.6),
        alt="Density profile at the condensing interface for the 15 nW case, with the liquid and vapor boundaries as dashed lines and an inset showing the linear fit to the bulk liquid density used to find the liquid boundary.",
    )
    caption(s, "Boundary identification, 15 nW H/C rate", box=(0.4, 4.75, 6.0, 0.42), size=14)
    bullets(s, [
        "x_{v} = x_{l} + 35 Å: where the EMD vapor density departs from ρ_{v}^{sat} by 1.2 %; one rule for all cases",
        "Not the Knudsen-layer edge: that layer (1.0–2.4 mean free paths) ends near x_{v}, and the r_{qq} peak lies inside the interface",
        "**Interface share of σ: 79–96 % with the adopted boundaries; 63.9–97.6 % across the sensitivity scenarios**",
        "Study 1: x_{l} and x_{v} shifted by ±2.5 Å, propagated into the coefficients",
    ], box=(6.7, 0.95, 6.25, 5.6), size=18)
    cite(s, "Chapter 2, Identification of the Interface Boundaries; Chapter 4; Appendix A")
    entry("Vapor boundary x_{v} and its sensitivity")
