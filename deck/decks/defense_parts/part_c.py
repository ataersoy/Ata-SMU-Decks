"""Study 2, coupled heat and mass resistivities (Chapter 4).

tasks/task008-study2-restructure rebuilt this part on the arc of the ASTFE 2026 talk: the
divider, the control volumes, the resistance matrix and the earlier MD studies
(background.py), the local resistivities, the MD profiles, the analytic fit and its
constraints, the results, the two closures and the study's conclusions. The derivations
(energy-flux split, entropy production, second law and conventions) and the comparison
with Homes' scenarios are backup slides (backup.py).
tasks/task013-fit-constraints-slides then split the slide on the fit's constraints into three:
how each parameter is set, the regression of T on J_q, and the transport properties.
tasks/task015-resistance-figures-slide-size redrew the figures of the two slides on the accumulation
of the thermal resistance and of the entropy production at slide size.
"""

from .background import earlier_md_studies, resistance_matrix
from .common import FIG, GREY, LIGHT_RED, LIGHT_TEAL, RED, bullets, caption, cite, divider, label, panel, table

E_JE = r"J_e = J_q(x) + J_m\,h(x)"
E_RQQ = r"r_{qq}(x) = \frac{1}{J_q(x)}\,\frac{\partial}{\partial x}\left(\frac{1}{T(x)}\right)"
E_SIGR = r"\sigma(x) = r_{qq}(x)\,J_q^2(x)"
E_RQMU = r"r^\alpha_{q\mu}(x) = r_{qq}(x)\,\Delta h_\alpha(x)"
E_RMUMU = r"r^\alpha_{\mu\mu}(x) = r_{qq}(x)\,\left[\Delta h_\alpha(x)\right]^2"
E_DH = r"\Delta h_\alpha(x) = h_\alpha - h(x)"
E_RINT = r"R_{ij}(x_u) = \int_{x_l}^{x_u} r_{ij}(x)\,\mathrm{d}x"
E_LEB1 = r"\phi_L(x) = a_L + b_L x, \qquad \phi_V(x) = \phi_\infty + \left(a_V - \phi_\infty\right)\exp\left[-\frac{x - x_0}{\ell}\right]"
E_LEB2 = r"\phi(x) = \left[1-\chi(x)\right]\phi_L(x) + \chi(x)\,\phi_V(x), \qquad \chi(x) = \frac{1}{2}\left[1 + \tanh\left(\frac{x-x_0}{w}\right)\right]"
E_JQH = r"J_q(x) = J_m\left[h_\infty - h(x)\right]"
E_CAL = r"h(x) - h_\infty = c_p\left[T(x) - T_\infty\right]"
E_TJQ = r"T(x) = T_\infty + \frac{J_q(x)}{|J_m|\,c_p}"
E_CPMD = r"c_p^{MD} = \frac{1}{|J_m|\,b}"
E_ELL = r"\ell = \frac{\lambda}{|J_m|\,c_p}"
E_XF = r"x_f = x_v + n_f\,\ell"
E_FARFIELD = r"J_q^\infty = 0:\quad X_q = R_{q\mu}J_m, \quad \dot{\sigma}^s = R_{\mu\mu}J_m^2"

PEAK_CASES = [("p2_local_rqq_nw12.pdf", "12 nW"), ("p2_local_rqq_nw15.pdf", "15 nW"), ("p2_local_rqq_nw18.pdf", "18 nW")]


def add(deck):
    # ── Divider ─────────────────────────────────────────────────────────
    divider(
        deck,
        "Study 2: coupled heat and mass resistivities",
        "How are the coupled heat and mass resistances distributed between the diffuse interface and the adjacent vapor, and which boundary conditions follow for continuum models?",
        "Chapter 4 · Ersoy et al., under review, Phys. Fluids",
        notes="""
Study 1 left us here: the Schrage relation closes the mass flux, but with two coefficients that differ away from equilibrium; and, as the system response showed, the temperature jump grows with the heat transfer rate while kinetic theory gives no heat-flux condition. Kinetic analyses that do couple heat and mass, such as Chen's, rely on prescribed accommodation coefficients. The second study therefore treats heat and mass transfer together, in linear irreversible thermodynamics, for the same condensing system, now using all ten heating/cooling rates. This study is under review in Physics of Fluids.
""",
    )

    # ── Control volumes ─────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="The interface and its adjacent vapor region",
        notes="""
Here the vapor is supplied by a hotter evaporating surface, so the far-field vapor temperature T infinity is higher than the liquid temperature. Ahead of the interface, in what we call the conductive vapor transport region, the incoming vapor cools by conduction; the conductive heat flux grows at the expense of the convective enthalpy flux. The remaining temperature difference is removed across the diffuse interface, between the liquid boundary x l and the vapor boundary x v, where the phase change takes place. The far-field boundary x f separates the conductive region from the far-field bulk vapor.

A continuum model that uses a closure replaces the region between x l and an upper boundary x u by a boundary condition, and resolves the transport beyond x u. So the choice of x u decides which continuum model the closure serves.
""",
    )
    s.figure(
        FIG / "p2_interface_control_volume_xf.pdf", box=(1.4, 0.85, 10.5, 4.45),
        alt="Schematic temperature profile at a net condensing interface with the liquid boundary, vapor boundary and far-field boundary, separating the liquid, the diffuse interface, the conductive vapor transport region and the far-field bulk vapor.",
    )
    bullets(s, [
        "T_{∞} > T_{l}: the vapor cools by conduction in the conductive vapor transport region, x_{v} < x < x_{f}; the interface removes the remaining difference",
        "A continuum model replaces [x_{l}, x_{u}] by a boundary condition and resolves the transport beyond x_{u}",
    ], box=(0.6, 5.4, 12.1, 1.25), size=18)

    # ── Background: the resistance matrix and the earlier MD studies ─────────
    resistance_matrix(deck)
    earlier_md_studies(deck)

    # ── Local resistivities ─────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="From local resistivities to resistances",
        notes="""
The resistance coefficients follow from the local thermal resistivity, which relates the gradient of inverse temperature to the conductive heat flux at each position. With it, the local entropy production is r q q times J q squared. The local cross-coupling and mass-transfer resistivities are r q q times the local enthalpy deficit and its square, relative to the reference enthalpy of the chosen convention. Integrating over the control volume gives the integrated resistances.

The schematic on the left shows what that integration means. Integrated over the interface alone, from x l to x v, the local resistivity gives the interfacial resistance R q q int; carried on through the conductive vapor region to x f, it gives the effective resistance R q q eff. A closure for the interface alone serves a continuum model that resolves the adjacent vapor; a closure that includes the vapor serves one that does not.

So everything depends on two fields: the conductive heat flux, and the derivative of the inverse temperature, resolved across the interface and into the adjacent vapor. The next slides show where they come from.
""",
    )
    label(s, "Local resistivity and entropy production", box=(0.5, 0.85, 5.9, 0.42), size=18)
    s.equation(E_RQQ, box=(0.5, 1.28, 5.9, 0.95), size=22)
    s.equation(E_SIGR, box=(0.5, 2.22, 5.9, 0.55), size=22)
    s.figure(
        FIG / "sch_rqq_integration_domains.pdf", box=(0.5, 2.85, 5.9, 3.25),
        alt="Schematic of the local thermal resistivity r_qq across the liquid–vapor interface: low in the bulk liquid, peaking near the vapor edge of the interface, and decaying through the conductive vapor region to the far-field value r_b. The area from x_l to x_v is R_qq^int; the area from x_l to x_f is R_qq^eff = R_qq(x_f).",
    )
    caption(s, "Schematic, not to scale: R_{qq}^{int} up to x_{v}, R_{qq}^{eff} up to x_{f}", box=(0.5, 6.12, 5.9, 0.45))
    label(s, "Cross-coupling and mass-transfer resistivities", box=(6.8, 0.85, 6.05, 0.42), size=18)
    s.equation(E_RQMU, box=(6.8, 1.28, 6.05, 0.6), size=22)
    s.equation(E_RMUMU, box=(6.8, 1.88, 6.05, 0.65), size=22)
    s.equation(E_DH, box=(6.8, 2.55, 6.05, 0.55), size=22)
    label(s, "Integrated over the control volume", box=(6.8, 3.3, 6.05, 0.42), size=18)
    s.equation(E_RINT, box=(6.8, 3.72, 6.05, 1.05), size=24)
    s.textbox(
        "Needed everywhere: J_{q}(x) and the derivative of 1/T(x), across the interface and into the vapor",
        box=(6.8, 4.95, 6.05, 1.5), size=20, color=RED, align="center",
    )
    cite(s, "Johannessen & Bedeaux, 2006, Physica A; Glavatskiy & Bedeaux, 2010, J. Chem. Phys.")

    # ── MD profiles ─────────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="MD profiles across the liquid–vapor interface",
        notes="""
These are the fields the simulations give us, as bin averages, before any model. Each colour is one of the ten heating/cooling rates, and the dashed lines mark the liquid boundary x l and the vapor boundary x v of the interface. The temperature in each bin comes from the kinetic energy per atom, and the enthalpy from the energy per atom, the pressure and the density.

At steady state the total energy flux J e, from the Irving–Kirkwood expression, and the mass flux J m are spatially constant, while the conductive heat flux and the enthalpy vary. So the energy flux splits into conduction plus the enthalpy carried by the net mass flux, and the conductive heat flux on the right follows from the measured J e and J m and the enthalpy bins.

The main changes in temperature and enthalpy occur within the interface. In the near-equilibrium cases, 3, 6 and 9 nanowatts, both are nearly uniform beyond the vapor boundary, and the conductive heat flux falls to nearly zero near the interface. In the thermally non-equilibrium cases, 12 to 18 nanowatts, temperature and enthalpy keep rising beyond x v, through the conductive transport region, and the conductive heat flux keeps decreasing there as the convective enthalpy flux takes over.
""",
    )
    label(s, "Steady state: conduction plus the enthalpy carried by the net mass flux", box=(0.6, 0.85, 12.1, 0.42), size=18)
    s.equation(E_JE, box=(0.6, 1.27, 12.1, 0.62), size=26)
    s.figure(
        FIG / "p2_md_profiles_all_nw.pdf", box=(0.5, 1.95, 12.35, 3.75),
        alt="MD bin averages across the liquid–vapor interface for the ten heating/cooling rates from 3 to 18 nW, against distance from the liquid boundary, with the liquid and vapor boundaries dashed: (a) temperature, nearly uniform in the vapor at 3 to 9 nW and rising into the vapor at 12 to 18 nW; (b) specific enthalpy, rising sharply across the interface; (c) conductive heat-flux magnitude, falling across the interface, to nearly zero at 3 to 9 nW and decaying slowly in the vapor at 12 to 18 nW.",
    )
    bullets(s, [
        "MD bin averages for the ten heating/cooling rates; dashed lines: x_{l} and x_{v}",
        "J_{e} and J_{m} are measured and spatially constant, so J_{q}(x) = J_{e} − J_{m}h(x) follows from the enthalpy",
    ], box=(0.6, 5.78, 12.1, 0.95), size=18)

    # ── LEB model ───────────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Analytic fit of interfacial thermodynamic properties",
        notes="""
The local resistivities need the conductive heat flux and the derivative of the inverse temperature, and differentiating noisy MD data directly does not work. So I represent the MD temperature and enthalpy by smooth analytical profiles: the linear-exponential blend model, LEB. The symbol phi stands for either field.

The model joins a linear liquid profile to an exponential vapor profile through a smooth tanh switch across the diffuse interface. The parameters are in the table. The liquid profile has an intercept a L, its value at the liquid boundary, and a gradient b L. The vapor profile relaxes from its value a V at the interface center x zero to its far-field value phi infinity, over the convection–diffusion length ell. The switch function chi has a center x zero, where the two profiles are weighted equally, and a width w.

The exponential form comes from Fourier's law and the steady energy balance in the vapor, which make temperature and enthalpy relax exponentially toward their far-field values. In the near-equilibrium cases the vapor profile is constant. The same representation continues the profiles beyond the sampled vapor to the far field. How each parameter is set is on the next slide: the fit is constrained, and the conductive heat flux then follows from the reconstructed enthalpy and the temperature gradient is differentiated analytically.
""",
    )
    s.figure(
        FIG / "p2si_leb_parameter_schematic.pdf", box=(0.4, 0.85, 6.3, 3.15),
        alt="Schematic of the linear-exponential blend profile and its parameters: the linear liquid branch, the exponential vapor branch, the interface centre and width, and the blending weights, with the interface band shaded.",
    )
    table(s, [
        ["Parameter", "Name"],
        ["φ", "Temperature T or enthalpy h"],
        ["a_{L}, b_{L}", "Liquid intercept (value at x_{l}) and gradient"],
        ["a_{V}", "Value of the vapor profile at x_{0}"],
        ["φ_{∞}", "Far-field value"],
        ["ℓ", "Convection–diffusion length"],
        ["x_{0}, w", "Interface center and width"],
        ["χ", "Switch function"],
    ], box=(6.9, 0.9, 6.0, 3.1), col_widths=(1.35, 4.65), size=18)
    s.equation(E_LEB1, box=(0.4, 4.1, 12.5, 0.82), size=22)
    s.equation(E_LEB2, box=(0.4, 4.92, 12.5, 0.88), size=22)
    s.textbox(
        "Smooth analytical profiles avoid differentiating noisy MD data. Near equilibrium the vapor profile is constant, a_{V} = φ_{∞}.",
        box=(0.6, 5.85, 12.1, 0.8), size=18, color=GREY, align="center",
    )
    cite(s, "Exponential vapor relaxation: Chen, 2022, IJHMT", top=6.75)

    # ── How the parameters are set (task013: the constraints over three slides) ──
    s = deck.slide(
        "Title Only",
        title="How each parameter of the fit is set",
        notes="""
This is the same schematic, now with how each parameter is set, from the liquid on the left to the vapor on the right. The reconstruction treats enthalpy and temperature as coupled fields rather than independent fits: it is constrained by the energy balance, the measured caloric response and independently determined transport properties. What I describe here is for the thermally non-equilibrium cases.

In the liquid, the intercept and the gradient of each field are fitted over the 20 angstroms before the liquid boundary, and then held. The interface center and width are shared by all ten cases: they were calibrated once from free fits, and the temperature center sits 6 angstroms toward the vapor from the enthalpy center, with equal widths.

In the vapor, the far-field enthalpy is fixed by the measured energy and mass fluxes. The far-field temperature and the heat capacity come from a regression of the raw vapor temperature on the conductive heat flux, which is the next slide. Conductivity, heat capacity and mass flux set the convection–diffusion length ell, which is the slide after that.

That leaves one coefficient to estimate after the liquid profiles: the value of the vapor enthalpy profile at the interface center. The value for temperature follows from it through the heat capacity. In the near-equilibrium cases the vapor profiles are constant, so ell plays no role there.
""",
    )
    s.figure(
        FIG / "p2si_leb_parameter_schematic.pdf", box=(0.4, 0.82, 6.9, 3.12),
        alt="Schematic of the linear-exponential blend profile and its parameters: the linear liquid branch, the exponential vapor branch, the interface centre and width, and the blending weights, with the interface band shaded.",
    )
    bullets(s, [
        "Enthalpy and temperature are coupled fields, not independent fits",
        "Below, thermally non-equilibrium cases: **one coefficient is fitted after the liquid profiles,** a_{V}^{h}",
        "Near equilibrium the vapor profile is constant, a_{V} = φ_{∞}, and ℓ does not enter",
    ], box=(7.6, 0.9, 5.3, 3.0), size=20)
    panel(s, (0.4, 4.0, 3.35, 2.75), "Liquid, φ_{L}", [
        "a_{L}, b_{L}: **fitted**",
        "Window: −20 to 0 Å",
        "For h and T, then held",
    ])
    panel(s, (3.95, 4.0, 3.75, 2.75), "Interface, χ", [
        "One set for all ten cases",
        "x_{0}^{h} = 15.80 Å, w^{h} = 7.99 Å",
        "x_{0}^{T} = x_{0}^{h} + 6 Å, w^{T} = w^{h}",
    ], fill="F1F1F0", heading_color=GREY)
    panel(s, (7.9, 4.0, 5.0, 2.75), "Vapor, φ_{V}", [
        "h_{∞} = J_{e}/J_{m}, from measured fluxes",
        "T_{∞}, c_{p}: regression of T on J_{q}",
        "ℓ: from λ, c_{p} and the measured J_{m}",
        "a_{V}^{h}: **fitted**; a_{V}^{T} follows through c_{p}",
    ], fill=LIGHT_TEAL, heading_color="1F7A7A")

    # ── Heat capacity and far-field temperature ─────────────────────────
    s = deck.slide(
        "Title Only",
        title="Heat capacity and far-field temperature from MD",
        notes="""
This plot supplies two of the vapor parameters. The energy balance gives the conductive heat flux as the mass flux times the local enthalpy deficit. In the sampled vapor the enthalpy varies approximately linearly with temperature, with the heat capacity as the slope. Put together, the vapor temperature is linear in the conductive heat flux.

That is what the raw data show. Each colour is one heating/cooling rate, and each point is one bin of the vapor between 60 and 300 angstroms from the liquid boundary; no profile has been fitted yet. The heat flux is negative because it points toward the liquid. The slope, combined with the measured mass flux, gives the heat capacity. The intercept, where the conductive heat flux vanishes, is the far-field temperature: the open circles, for the thermally non-equilibrium cases, from 131 kelvin at 12 nanowatts to 218 kelvin at 18.

The inset enlarges the three near-equilibrium cases. Their vapor is nearly uniform, so the points cover only a few kelvin. There the far-field temperature is fitted with the profile, and the heat capacity does not enter the reconstruction.
""",
    )
    s.figure(
        FIG / "p2_T_vs_Jq_slide.pdf", box=(0.35, 0.85, 7.15, 5.8),
        alt="Raw-bin vapor temperature against conductive heat flux for the ten heating/cooling rates, with a linear regression for each. For 12 to 18 nW the lines are continued, dashed, to zero heat flux, where open circles mark the far-field temperature, rising from 131 K to 218 K. A triangle marks the slope b. An inset enlarges the near-equilibrium cases, 3, 6 and 9 nW.",
    )
    label(s, "Energy balance and caloric response", box=(7.75, 0.9, 5.15, 0.42), size=18)
    s.equation(E_JQH, box=(7.75, 1.32, 5.15, 0.58), size=22)
    s.equation(E_CAL, box=(7.75, 1.9, 5.15, 0.58), size=22)
    label(s, "Vapor T is linear in the heat flux", box=(7.75, 2.65, 5.15, 0.42), size=18)
    s.equation(E_TJQ, box=(7.75, 3.07, 2.95, 1.0), size=20)
    s.equation(E_CPMD, box=(10.8, 3.07, 2.1, 1.0), size=20)
    bullets(s, [
        "Raw MD bins, 60–300 Å beyond x_{l}; one regression per heating/cooling rate, before any profile is fitted",
        "Slope b, with the measured J_{m}: c_{p}^{MD}",
        "Intercept at J_{q} = 0: T_{∞} (circles, thermally non-equilibrium cases)",
    ], box=(7.75, 4.25, 5.15, 2.4), size=18)

    # ── Convection–diffusion length ─────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Convection–diffusion length from transport data",
        notes="""
With the heat capacity known, the convection–diffusion length ell follows from transport data. Black is what the model uses; orange is real argon, from reference correlations, as a comparison only. Open symbols are the near-equilibrium cases.

Panel a is the thermal conductivity. I use the dilute-gas Chapman–Enskog value for the Lennard-Jones model of the simulations, from the interaction parameters, not adjusted to the profiles. Real argon lies 5.4 to 13.3 percent above it and follows the same trend. Panel b is the heat capacity from the slopes on the previous slide. It falls with the heating/cooling rate and stays above the monatomic ideal-gas value; real argon is slightly higher, within about 3 percent.

Panel c is the length. Higher conductivity spreads the temperature disturbance farther into the vapor; higher heat capacity or mass flux strengthens convection and shortens it. So ell is a ratio of transport quantities, not a fitted shape parameter, and it is known before the profiles are reconstructed. The length calculated with the real-argon properties agrees within 10 percent. The green points are a direct check on the raw profiles: a joint fit of enthalpy and temperature in which only ell is released.

(If asked: the green point at 18 nanowatts lies below the 10 percent band by more than its standard error. At 12 and 14 nanowatts the points are also outside the band, one below and one just above, but their error bars are large. The dissertation shows these points and does not discuss them one by one.)

(If asked: panel a averages the conductivity from 60 to 300 angstroms, to compare both curves on the same bins. The conductivity inside ell is averaged over all the vapor bins of each case, so it is slightly higher.)
""",
    )
    s.figure(
        FIG / "p2_transport_pins_row.pdf", box=(0.45, 0.85, 12.4, 3.87),
        alt="Vapor transport properties against heating/cooling rate. (a) Thermal conductivity rises with the rate; the real-argon values lie above the Lennard-Jones values. (b) Specific heat capacity falls with the rate and stays above the dotted monatomic ideal-gas value; real argon is slightly higher. (c) Convection–diffusion length rises from 104 to 208 angstroms between 12 and 18 nW; the length from real-argon properties stays within the shaded 10 percent band, and the lengths fitted to the raw profiles scatter about it, with 18 nW below the band.",
    )
    bullets(s, [
        "λ^{LJ}: Chapman–Enskog value for the LJ model, not adjusted to the profiles",
        "5.4–13.3\u00a0% higher for real argon (HEOS)",
    ], box=(0.85, 4.8, 3.9, 1.85), size=18)
    bullets(s, [
        "c_{p}^{MD}: from the slopes of T against J_{q}",
        "Slightly higher for real argon (HEOS), within about 3\u00a0%",
    ], box=(5.05, 4.8, 3.75, 1.85), size=18)
    s.equation(E_ELL, box=(9.2, 4.75, 1.8, 0.9), size=22, align="left")
    s.textbox("Not a fitted parameter", box=(11.0, 4.83, 2.0, 0.8), size=18, color=RED)
    bullets(s, [
        "ℓ^{HEOS}: within 10\u00a0% of ℓ",
        "ℓ^{MD}: fit with only ℓ released",
    ], box=(9.1, 5.75, 3.8, 0.95), size=18)
    cite(s, "ℓ: Plesset, 1952, J. Chem. Phys.; Koffman et al., 1984, Phys. Fluids")

    # ── Reconstructed profiles ──────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Reconstructed temperature, enthalpy and heat flux",
        notes="""
These are the reconstructed fields. On the left, enthalpy and temperature across the interface for the different heating/cooling rates: open symbols are MD bin averages, curves are the LEB model. On the right, the conductive heat flux at 9 and 15 nanowatts, from the raw enthalpy bins and from the reconstruction, both through the energy-flux split.

In the thermally non-equilibrium cases the conductive heat flux is still significant at the vapor boundary, 13 to 39 percent of the total energy flux, and it decays across the conductive transport region as the convective enthalpy flux takes over.
""",
    )
    s.figure(
        FIG / "p2_h_profiles_x300_v2.pdf", box=(0.4, 0.85, 6.4, 2.75),
        alt="Enthalpy profiles across the liquid–vapor interface for the heating/cooling rates: MD bin averages as open symbols and LEB curves, with the liquid and vapor boundaries dashed.",
    )
    s.figure(
        FIG / "p2_T_profiles_x300_v2.pdf", box=(0.4, 3.65, 6.4, 2.75),
        alt="Temperature profiles across the liquid–vapor interface for the heating/cooling rates: MD bin averages as open symbols and LEB curves, with the liquid and vapor boundaries dashed.",
    )
    s.figure(
        FIG / "p2_Jq_profiles_x200_nw9_nw15.pdf", box=(7.0, 0.85, 5.9, 2.6),
        alt="Conductive heat-flux magnitude at 9 nW and 15 nW from raw MD enthalpy bins (open symbols) and from the LEB reconstruction (curves), with the interface boundaries dashed.",
    )
    bullets(s, [
        "Open symbols: MD bins; curves: LEB model",
        "Thermally non-equilibrium cases: J_{q} still carries 13–39 % of J_{e} at x_{v}",
        "J_{q} decays across the conductive region as J_{m}h takes over",
    ], box=(7.0, 3.6, 5.9, 2.9), size=18)

    # ── Resistivity peak ────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="The temperature jump as a resistivity peak",
        notes="""
This is the reconstructed local thermal resistivity for 12, 15 and 18 nanowatts. The interfacial temperature jump does not appear as a discontinuity but as a localized, continuous peak of r q q, 24 to 27 angstroms beyond the liquid boundary, at the vapor edge of the liquid–vapor interface. The area under the curve within the shaded interface band gives the interfacial thermal resistance. To our knowledge, this is the first reconstruction of the local thermal-resistivity peak of a condensing liquid–vapor interface as a continuous profile from NEMD fields under combined-flux conditions.
""",
    )
    for index, (name, rate) in enumerate(PEAK_CASES):
        x = 0.35 + index * 4.25
        s.figure(
            FIG / name, box=(x, 0.9, 4.1, 3.1),
            alt=f"Reconstructed local thermal resistivity across the interface at {rate}: a rise, a peak at the vapor edge of the interface and a vapor-side decay, with the interface band shaded.",
        )
    bullets(s, [
        "The interfacial temperature jump appears as a localized, continuous r_{qq} peak, 24–27 Å beyond x_{l}, at the vapor edge of the interface",
        "The area under the peak within the interface band gives R_{qq}^{int}",
        "To our knowledge, the first reconstruction of this peak at a condensing interface as a continuous profile from NEMD fields under combined-flux conditions",
    ], box=(0.6, 4.5, 12.1, 2.1), size=20)

    # ── Knudsen layer ───────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="The resistivity peak lies in the Knudsen layer",
        notes="""
Where does the peak sit physically? Next to the interface the kinetic temperature normal to it and the one parallel to it are unequal, because the molecules emitted from the liquid and those incident from the vapor have not yet been mixed by collisions. That split is the signature of the Knudsen layer. The anisotropy peaks 21 to 29 angstroms beyond the liquid boundary, close to the reconstructed resistivity maximum.

Measured with the anisotropy criterion of Sibold and Urbassek, the Knudsen layer extends 1.0 to 2.4 mean free paths of the saturated vapor, consistent with the usual description. The convection–diffusion length is 4.0 to 8.0 mean free paths, so the conductive transport region spans several mean free paths and its relaxation is a continuum transport scale, not a kinetic one.
""",
    )
    s.figure(
        FIG / "p2si_knudsen_anisotropy_profiles.pdf", box=(0.4, 0.85, 5.8, 5.8),
        alt="Kinetic-temperature anisotropy next to the interface for the thermally non-equilibrium cases, darkest at 12 nW to lightest at 18 nW, with the equilibrium case dashed, a noise band, and the vapor boundary as a dashed line.",
    )
    bullets(s, [
        "Normal and tangential kinetic temperatures differ next to the interface: emitted and incident molecules are not yet mixed by collisions",
        "The anisotropy peaks 21–29 Å beyond x_{l}, close to the r_{qq} peak",
        "Knudsen layer: 1.0 to 2.4 mean free paths of the saturated vapor",
        "ℓ: 4.0 to 8.0 mean free paths, so the conductive region relaxes on a continuum transport scale",
    ], box=(6.5, 0.95, 6.4, 5.6), size=20)
    cite(s, "Knudsen-layer criterion: Sibold & Urbassek, 1993, Phys. Fluids A; mean free path: Kalempa & Graur, 2024, Phys. Fluids")

    # ── Thermal resistance accumulation ─────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Where the thermal resistance accumulates",
        notes="""
This compares the local resistivity, in black, with its running integral, in green. In the near-equilibrium case at 9 nanowatts, on the left, the interfacial peak accounts for nearly all of the thermal resistance. In the thermally non-equilibrium case at 15 nanowatts, on the right, the conductive heat flux decays through the vapor while the local resistivity approaches the positive, constant Fourier value of the bulk vapor, one over lambda T infinity squared, so the cumulative thermal resistance keeps growing with integration distance and has no finite limit.

That growth does not change the physics. The far-field boundary x f is where 99 percent of the total thermal driving force has accumulated, 3.51 to 3.82 convection–diffusion lengths beyond the vapor boundary. Beyond it the resistivity multiplies a conductive heat flux that has nearly vanished, so further integration adds less than one percent to the thermal driving force and, as the next slide shows, almost nothing to the entropy production. What keeps accumulating is the ordinary Fourier resistance of the bulk vapor, which a continuum model resolves itself. That is why the thermal resistance is reported as an effective value at x f: the number depends on the 99 percent threshold, the forces and the entropy production do not.

The resulting effective resistance is 6.4 to 12.1 times the interfacial one. With the adopted interface boundaries, the interface accounts for only 8 to 16 percent of the thermal resistance up to x f in the thermally non-equilibrium cases.
""",
    )
    s.figure(
        FIG / "p2_rqq_cumulative_row.pdf", box=(0.45, 0.85, 12.4, 3.85),
        alt="Local thermal resistivity (black) and its cumulative integral (green) against distance from the liquid boundary. (a) At 9 nW the resistivity peaks inside the interface and the cumulative resistance is flat beyond the vapor boundary. (b) At 15 nW the resistivity peaks inside the interface and then levels off at a positive value, and the cumulative resistance keeps rising, through the interfacial value at the vapor boundary and the effective value at the far-field boundary.",
    )
    bullets(s, [
        "9 nW: the interfacial peak holds nearly all of R_{qq}",
        "Thermally non-equilibrium cases: R_{qq}^{eff} = 6.4–12.1 × R_{qq}^{int}, so **the interface holds 8–16\u00a0% of it** (adopted boundaries)",
    ], box=(0.85, 4.8, 6.0, 1.85), size=18)
    bullets(s, [
        "15 nW: J_{q} decays while r_{qq} tends to the bulk Fourier value 1/(λT_{∞}^{2}), so R_{qq} keeps growing",
        "Beyond x_{f}, R_{qq} multiplies a vanishing J_{q}",
    ], box=(7.15, 4.8, 5.75, 1.35), size=18)
    s.equation(E_XF, box=(7.4, 6.2, 2.2, 0.45), size=20, align="left")
    s.textbox("99\u00a0% of X_{q}; n_{f} = 3.51–3.82", box=(9.55, 6.2, 3.4, 0.45), size=18)

    # ── Entropy production ──────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Entropy production and converging resistances",
        notes="""
This is why the growth of the thermal resistance beyond x f does not matter. In the far-field heat-flux convention, the one of the reported matrix, the reference conductive heat flux J q infinity is zero. The thermal driving force is then R q mu times J m, and the entropy production is R mu mu times J m squared: the effective thermal resistance enters neither, and both coefficients converge.

Panel a is the entropy production at 15 nanowatts: in black the accumulated fraction, in red the local mass-transfer resistivity, which has the same shape as the local entropy production. The contrast with the thermal resistance comes from the conductive transport region. The local entropy production is r q q times J q squared. Across that region the conductive heat flux decays while the convective enthalpy flux takes over, so the region contributes a smaller fraction of the total entropy production than of the thermal resistance. With the adopted boundaries, the interface generates 79 to 96 percent of the total entropy production in the thermally non-equilibrium cases.

The point x sigma is where 99 percent of the entropy production has accumulated, as x f is for the thermal driving force. Entropy production accumulates over a shorter distance than the thermal driving force: 1.16 against 3.64 convection–diffusion lengths on average, and by x f more than 99.98 percent of it has accumulated. Unlike the thermal resistance, the cross-coupling and mass-transfer resistances converge, because the enthalpy deficit vanishes in the far field. Panel b shows the cross-coupling resistance at 15 nanowatts reaching its total, the dotted line.

(If asked: the panels have different distance scales, 300 angstroms in a and 900 in b; the upper axes give both in convection–diffusion lengths beyond x v. Chapter 4 shows the cross-coupling resistance at 12 and 18 nanowatts as well; it converges in the same way.)
""",
    )
    s.figure(
        FIG / "p2_convergence_nw15_row.pdf", box=(0.45, 0.85, 12.4, 3.85),
        alt="Accumulation at 15 nW against distance from the liquid boundary. (a) The cumulative fraction of the entropy production (black) has most of its total by the vapor boundary and reaches 99 percent soon after; the local mass-transfer resistivity (red) peaks inside the interface. (b) The cumulative cross-coupling resistance (black) reaches 99 percent of its total at the far-field boundary; the local cross-coupling resistivity (red) peaks inside the interface and decays to zero.",
    )
    bullets(s, [
        "**The interface produces 79–96\u00a0% of the entropy** (thermally non-equilibrium cases, adopted boundaries)",
        "σ = r_{qq}J_{q}^{2}: J_{q} decays, so the vapor region holds a smaller share of entropy production than of R_{qq}(x_{f})",
    ], box=(0.85, 4.75, 6.05, 2.0), size=18)
    s.equation(E_FARFIELD, box=(7.35, 4.75, 5.5, 0.55), size=20, align="left")
    bullets(s, [
        "R_{qq}^{eff} enters neither; R_{qμ} and R_{μμ} converge",
        "n_{σ} = 1.16 ± 0.25 vs. n_{f} = 3.64 ± 0.11; by x_{f} more than 99.98\u00a0% of the entropy has been produced",
    ], box=(7.15, 5.35, 5.8, 1.42), size=18)

    # ── Forces and matrices ─────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Driving forces and resistance matrices",
        notes="""
On the left are the thermal and chemical driving forces, for the interface alone in red and for the total in black. They nearly coincide in the near-equilibrium regime and separate in the thermally non-equilibrium regime: extending the control volume adds a vapor contribution and raises the thermal driving force by a factor of 1.7 to 2.2.

The table gives the resistance coefficients in the far-field heat-flux convention for four of the ten cases. The interfacial thermal resistance changes little from case to case, while the effective resistance at x f is much larger and decreases with heating rate. The total cross-coupling and mass-transfer resistances exceed their interfacial values by factors of 1.7 to 2.2 and 1.04 to 1.27. Near equilibrium, x f equals x v, so interfacial and total values coincide.
""",
    )
    s.figure(
        FIG / "p2_Xq_vs_nW.pdf", box=(0.4, 0.85, 3.0, 3.0),
        alt="Thermal driving force magnitude against heating/cooling rate for the interface and the total.",
    )
    s.figure(
        FIG / "p2_Xmu_inf_vs_nW.pdf", box=(3.5, 0.85, 3.0, 3.0),
        alt="Chemical driving force magnitude in the far-field convention against heating/cooling rate for the interface and the total.",
    )
    bullets(s, [
        "Interfacial (red) and total (black) forces nearly coincide near equilibrium and separate beyond it",
        "Extending the control volume raises X_{q} by 1.7–2.2×",
        "R_{qμ}^{tot} and R_{μμ}^{tot} exceed the interfacial values by 1.7–2.2× and 1.04–1.27×",
    ], box=(6.75, 0.9, 6.2, 3.0), size=18)
    table(s, [
        ["Q̇_{in} (nW)", "R_{qq}^{int} (10^{-11})", "R_{qq}^{eff} (10^{-10})", "R_{qμ}^{int} (10^{-6})", "R_{qμ}^{tot} (10^{-6})", "R_{μμ}^{int} (10^{-2})", "R_{μμ}^{tot} (10^{-2})", "x_{f} (Å)"],
        ["3", "1.6199", "0.1620", "0.4039", "0.4039", "2.7916", "2.7916", "—"],
        ["12", "2.7444", "2.9652", "0.8147", "1.3477", "4.9743", "5.1646", "407.9"],
        ["15", "2.8540", "2.3540", "1.4388", "2.8602", "10.2630", "11.9999", "587.3"],
        ["18", "2.8329", "1.8002", "2.1686", "4.3463", "20.3535", "25.5737", "765.0"],
    ], box=(0.4, 4.0, 12.5, 2.3), col_widths=[1.3, 1.65, 1.65, 1.6, 1.6, 1.6, 1.6, 1.5], size=16)
    cite(s, "Far-field heat-flux convention. Units: R_{qq} m^{2}s/(J K); R_{qμ} m^{2}s/(kg K); R_{μμ} J m^{2}s/(kg^{2} K). Near equilibrium x_{f} = x_{v}.", top=6.38)

    # ── Force–flux consistency ──────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="The interfacial matrix returns the measured fluxes",
        notes="""
Finally, the internal force–flux consistency of the model. Inverting the interfacial resistance matrix with its driving forces returns the measured mass flux and the liquid-side heat flux, shown on the left; the recovered values coincide with the symbols. The recovery is exact in the thermally non-equilibrium cases, and within 0.05 percent near equilibrium, where the residual comes from the regularized near-equilibrium profiles.

Read in reverse, the same closure returns a temperature difference from the fluxes: given J m and J q L, and with the liquid temperature supplied, it gives the interfacial temperature difference, on the right. In the thermally non-equilibrium cases the vapor contributes substantially to the overall temperature difference. Neither direction requires an assumed accommodation or condensation coefficient. Because the matrix and the forces come from the same reconstructed profiles, this is a consistency check of the model, not an independent prediction; testing predictions at new conditions is future work.
""",
    )
    s.figure(
        FIG / "p2_fig01_flux_vs_qin_barsC.pdf", box=(0.4, 0.85, 8.3, 3.15),
        alt="Measured mass flux, liquid-side conductive heat flux and vapor-side conductive heat flux against heating/cooling rate; the fluxes recovered by inverting the interfacial resistance matrix coincide with the symbols.",
    )
    s.figure(
        FIG / "p2_fig02_dT_vs_qin.pdf", box=(8.9, 0.85, 4.0, 2.95),
        alt="Interfacial, sampled-window and total temperature differences against heating/cooling rate; the differences returned by the interfacial resistance matrix coincide with the interfacial points.",
    )
    caption(s, "Fluxes against H/C rate (left); temperature differences (right). Matrix results coincide with the symbols.", box=(0.4, 4.0, 12.5, 0.4))
    bullets(s, [
        "Internal force–flux consistency: inversion returns the measured J_{m} and J_{q}^{L}, exactly in the thermally non-equilibrium cases, within 0.05 % near equilibrium",
        "With T_{l} supplied, the reverse reading returns ΔT^{int}; in the thermally non-equilibrium cases the vapor contributes substantially to the overall ΔT",
        "**Neither direction needs an assumed accommodation coefficient**",
    ], box=(0.5, 4.45, 12.3, 2.15), size=18)

    # ── Two closures ────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Two closures for two kinds of continuum model",
        notes="""
This is the outcome of Study 2: two closures for two kinds of continuum model. The interfacial matrix, evaluated at the vapor boundary, serves a continuum model that resolves the conductive vapor transport region itself. The matrix at the far-field boundary serves a model that includes that region in an effective boundary condition and resolves only the transport beyond x f. Both carry the coupled heat and mass transport resolved by MD into a boundary condition for a surface of zero thickness.
""",
    )
    s.figure(
        FIG / "p2_interface_control_volume_xf.pdf", box=(2.8, 0.85, 7.7, 3.35),
        alt="Schematic temperature profile at a net condensing interface with the liquid, vapor and far-field boundaries.",
    )
    s.card(
        (0.6, 4.35, 5.95, 2.2), "Interfacial matrix, x_{u} = x_{v}",
        "For continuum models that resolve the conductive vapor transport region",
    )
    s.card(
        (6.8, 4.35, 5.95, 2.2), "Matrix at the far-field boundary, x_{u} = x_{f}",
        "For continuum models that include that region in an effective boundary condition and resolve only the transport beyond x_{f}",
        fill=LIGHT_RED, heading_color=RED,
    )

    # ── Study 2 conclusions ─────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Study 2: conclusions",
        notes="""
To conclude the second study. It separates the coupled heat- and mass-transfer resistance of the diffuse liquid–vapor interface from that of the adjacent conductive transport region during steady argon condensation.

The results rest on the LEB model, which reconstructs enthalpy and temperature as coupled fields rather than as independent fits; the energy balance, the measured caloric response and independently determined transport properties constrain the vapor solution, and one interface geometry is shared by all cases. Analytical differentiation then connects the profiles to the local and integrated resistivities. The reconstructed local thermal resistivity has a distinct peak at the vapor edge of the diffuse density transition, and that peak spatially overlaps the maximum of the kinetic-temperature anisotropy.

In the thermally non-equilibrium cases, most of the thermal resistance up to the far-field boundary accumulates in the conductive transport region, while the interface generates most of the entropy production: with the adopted boundaries, 8 to 16 percent of the thermal resistance but 79 to 96 percent of the entropy production. The interfacial resistance matrix and driving forces return the measured mass flux and liquid-side conductive heat flux, which demonstrates the internal force–flux consistency of the model. And the two matrices supply closures for the two kinds of continuum model. These conclusions are limited to steady, planar, near-isobaric argon condensation.
""",
    )
    bullets(s, [
        "**Reconstructed** temperature and enthalpy as coupled fields with the LEB model, constrained by the energy balance, the caloric response and transport properties",
        "**Resolved** the interfacial temperature jump as a continuous r_{qq} peak at the vapor edge of the interface, overlapping the maximum of the kinetic-temperature anisotropy",
        "**Separated** the interface from the adjacent vapor: the interface holds 8–16 % of R_{qq}(x_{f}) but generates 79–96 % of the entropy production (thermally non-equilibrium cases, adopted boundaries)",
        "**Checked** the internal force–flux consistency: the interfacial matrix and forces return the measured J_{m} and J_{q}^{L}",
        "**Supplied** two closures: the interfacial matrix for continuum models that resolve the conductive vapor region, the matrix at x_{f} for models that include it in the boundary condition",
    ], box=(0.6, 0.95, 12.1, 5.0), size=20)
    s.textbox(
        "Limited to steady, planar, near-isobaric argon condensation",
        box=(0.6, 6.05, 12.1, 0.5), size=18, color=GREY, align="center",
    )
