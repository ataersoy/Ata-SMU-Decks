"""Standalone backup slides: the Helmholtz-energy equation of state (HEOS), and a solver built on it.

    make DECK=backup_heos          (from deck/)

Six Q&A backup slides as a file of their own. Slides 1-3: the theory, how a state follows from T and p, and the
dissertation's use (real argon, a comparison only). Slides 4-6: how an HEOS, the MD resistance
matrix and the vapor energy balance would close a solver (future research, a proposal). Built for
tasks/task013-heos-backup, whose README lists every source; its check_solver_algebra.py checks the
equations. Notation is the dissertation's. Coefficients without a superscript are in the far-field
heat-flux convention, L marks the liquid side. Colours: blue, given; teal, from the HEOS; red,
solved for; orange, from MD.

The defense deck calls the same slide functions (defense_parts/backup.py), so edit a slide only here.
"""

from pptx.util import Inches, Pt

from deckbuild.paths import BUILD
from deckbuild.slides import Deck, write_runs

from .defense_parts.common import BLUE, FIG, GREY, INK, LIGHT_BLUE, LIGHT_RED, LIGHT_TEAL, RED, _arrow_line, arrow, bullets, caption, cite, label, table

TEAL, ORANGE, LIGHT_ORANGE = "1F8A8A", "B85C00", "FDF1E6"

# Slide 1
E_SPLIT = r"a(T,\rho) = a^{0}(T,\rho) + a^{r}(T,\rho)"
E_DA = r"da = -s\,dT + \frac{p}{\rho^{2}}\,d\rho"
E_FIRST = r"p = \rho^{2}\left(\frac{\partial a}{\partial \rho}\right)_{T}, \quad s = -\left(\frac{\partial a}{\partial T}\right)_{\rho}"
E_REST = r"h = a + Ts + \frac{p}{\rho}, \quad \mu = a + \frac{p}{\rho}"
E_ALPHA = r"\frac{a}{R_s T} = \alpha^{0}(\delta,\tau) + \alpha^{r}(\delta,\tau), \quad \delta = \frac{\rho}{\rho_c}, \quad \tau = \frac{T_c}{T}"
E_P = r"\frac{p}{\rho R_s T} = 1 + \delta\,\alpha^{r}_{\delta}"
E_H = r"\frac{h}{R_s T} = 1 + \tau\left(\alpha^{0}_{\tau} + \alpha^{r}_{\tau}\right) + \delta\,\alpha^{r}_{\delta}"
E_MU = r"\frac{\mu}{R_s T} = 1 + \alpha^{0} + \alpha^{r} + \delta\,\alpha^{r}_{\delta}"
E_TERMS = r"\alpha^{r} = \sum_{i=1}^{K} n_i\,\delta^{d_i}\,\tau^{t_i}\,\exp\left(-\delta^{c_i}\right)"

# Slide 2
E_ROOT = r"p(T,\rho) = p \quad \Rightarrow \quad \rho"
E_SAT = r"p(T,\rho_l) = p(T,\rho_v), \quad \mu(T,\rho_l) = \mu(T,\rho_v)"

# Slide 3
E_CP = (
    r"c_p^{HEOS} = \frac{1}{N}\sum_{i=1}^{N}\left[\left(\frac{\partial h}{\partial T}\right)_{\rho}"
    r" + \left(\frac{\partial h}{\partial \rho}\right)_{T}\frac{d\rho}{dT}\right]_{i}"
)
E_ELLH = r"\ell^{HEOS} = \frac{\bar{\lambda}^{HEOS}}{|J_m|\,c_p^{HEOS}}"

# Slide 4
E_XQ = r"X_q = \frac{1}{T_v} - \frac{1}{T_l}"
E_XMU = r"X_\mu^L = \frac{\mu_l}{T_l} - \frac{\mu_v}{T_v} + h_l\,X_q"
E_ROWQ = r"X_q = R^L_{q\mu}\,J_m + R_{qq}\,J_q^L"
E_ROWMU = r"X_\mu^L = R^L_{\mu\mu}\,J_m + R^L_{\mu q}\,J_q^L"
E_BAL = r"J_q^L = J_m\left(h_\infty - h_l\right)"
E_TB = r"T_b = T_\infty - \left(T_\infty - T_v\right)e^{-(x_b - x_v)/\ell}, \quad \ell = \frac{\lambda}{|J_m|\,c_p}"

# Slide 5
E_RQQ = r"r_{qq}(x) = \frac{1}{J_q(x)}\,\frac{\partial}{\partial x}\left(\frac{1}{T(x)}\right)"
E_FOURIER = r"J_q = -\lambda\,\frac{\partial T}{\partial x} \quad \Rightarrow \quad r_{qq} = \frac{1}{\lambda T^{2}}"
E_PARTS = (
    r"R_{qq}(x_f) = R_{qq}^{int} + \int_{x_v}^{x_f}\frac{dx}{\lambda T^{2}}, \quad "
    r"R_{q\mu}(x_f) = R_{q\mu}^{int} + \int_{x_v}^{x_f}\frac{h_\infty - h}{\lambda T^{2}}\,dx"
)

# Slide 6
E_D = r"D = h_\infty - h_l"
E_SHIFT1 = r"R_{q\mu} = R^L_{q\mu} + D\,R_{qq}"
E_SHIFT2 = r"R_{\mu\mu} = R^L_{\mu\mu} + 2D\,R^L_{q\mu} + D^{2}R_{qq}"
E_XMUI = r"X_\mu^\infty = \frac{\mu_l}{T_l} - \frac{\mu_v}{T_v} + h_\infty\,X_q"
E_JM = r"\frac{X_q}{R_{q\mu}} = J_m = \frac{X_\mu^\infty}{R_{\mu\mu}}"


def heading_card(s, box, heading, **colours):
    """A tinted card whose heading sits close to the top, to leave room for the content laid over it."""
    card = s.card(box, heading, "", **colours)
    card.text_frame.margin_top = Inches(0.1)
    card.text_frame.margin_left = card.text_frame.margin_right = Inches(0.2)
    return card


def tight_bullets(s, items, box, gap=5):
    shape = bullets(s, items, box=box, size=18)
    for paragraph in shape.text_frame.paragraphs:
        paragraph.space_after = Pt(gap)
    return shape


def theory_slide(deck):
    s = deck.slide(
        "Title Only",
        title="HEOS: every property from one function",
        notes="""
HEOS stands for Helmholtz-energy equation of state. It is one function: the Helmholtz energy per unit mass, a, of temperature and density.

Step 1. The function has two parts. The ideal-gas part is known from statistical mechanics; for argon, a monatomic gas, it is only translation. The residual part carries the interactions between the atoms, and it is the part that is fitted.

Step 2. The differential of a defines entropy and pressure: minus s dT plus p over rho squared d rho. So the entropy is minus the temperature derivative at constant density, and the pressure is rho squared times the density derivative at constant temperature.

Step 3. The other properties are combinations: enthalpy is a plus T s plus p over rho, and the chemical potential per unit mass is a plus p over rho. Heat capacities are second derivatives. Nothing new is fitted at this step.

On the right is the form used in practice. The energy is divided by R s T, with R s the specific gas constant, density is divided by its critical value, and the temperature enters as critical over actual temperature. Subscripts delta and tau are partial derivatives. The residual part is a sum of simple terms; for argon it has 41 fitted terms: polynomial and exponential terms, and four Gaussian terms near the critical point. Each derivative is known analytically, so there is no numerical differentiation.

Why this matters for my work: all properties come from the same function, so they satisfy the thermodynamic relations exactly. One of them is the Gibbs–Duhem relation at constant pressure, d of mu over T equals h d of one over T, which Chapter 4 uses to obtain the chemical driving force from the enthalpy profile.

What an HEOS does not give: transport properties. The thermal conductivity needs its own correlation. It also says nothing about the interface itself: it describes homogeneous phases in local equilibrium.

If asked about accuracy: the argon equation of Tegeler, Span and Wagner covers the fluid from the melting line to 700 kelvin and up to 1000 megapascals.
""",
    )
    x, w = 0.4, 6.1
    heading_card(s, (x, 0.88, w, 4.95), "Helmholtz-energy equation of state")
    y = 1.38
    for text, tex, height, size in (
        ("**1** · Ideal gas, plus a fitted residual part", [(E_SPLIT, 0.5)], 0.5, 20),
        ("**2** · The differential of *a* gives *p* and *s*", [(E_DA, 0.74), (E_FIRST, 0.86)], 1.6, 19),
        ("**3** · The rest are combinations", [(E_REST, 0.72)], 0.72, 19),
    ):
        s.textbox(text, box=(x + 0.12, y, w - 0.24, 0.4), size=18)
        y += 0.4
        for equation, h in tex:
            s.equation(equation, box=(x + 0.2, y, w - 0.4, h), size=size)
            y += h
        y += 0.1
    x, w = 6.75, 6.15
    heading_card(s, (x, 0.88, w, 4.95), "As evaluated (α_{δ}, α_{τ}: derivatives)", fill=LIGHT_TEAL, heading_color=TEAL)
    s.equation(E_ALPHA, box=(x + 0.1, 1.38, w - 0.2, 0.74), size=17)
    s.equation(E_P, box=(x + 0.2, 2.16, w - 0.4, 0.74), size=18)
    s.equation(E_H, box=(x + 0.2, 2.9, w - 0.4, 0.74), size=18)
    s.equation(E_MU, box=(x + 0.2, 3.64, w - 0.4, 0.74), size=18)
    s.equation(E_TERMS, box=(x + 0.1, 4.42, w - 0.2, 0.82), size=16)
    s.textbox("41 fitted terms for argon, four of them Gaussian", box=(x + 0.12, 5.32, w - 0.24, 0.4), size=18)
    s.textbox(
        "**All properties agree with each other; conductivity λ is not included**",
        box=(0.4, 5.98, 12.5, 0.45), size=20, color=BLUE, align="center",
    )
    cite(s, "Argon: Tegeler et al., 1999, J. Phys. Chem. Ref. Data · CoolProp: Bell et al., 2014, Ind. Eng. Chem. Res.")
    return s


def state_slide(deck):
    s = deck.slide(
        "Title Only",
        title="From T and p to a liquid or vapor state",
        notes="""
An HEOS takes temperature and density. A boundary condition is usually a temperature and a pressure, so the density has to be found first.

The plot is a schematic: pressure against density along two isotherms, the colder one at the liquid temperature in blue and the warmer one at the vapor temperature in red. The curves are drawn with a van der Waals fluid, which has the same kind of loop. The horizontal line is the given pressure.

Step 1: find the density at which the isotherm reaches the given pressure. Step 2: if there is more than one root, choose the phase: the dense root is the liquid, the dilute one the vapor. The middle part of the loop, where pressure falls with density, is unstable. Step 3: with temperature and density known, every property follows: enthalpy, chemical potential, heat capacity.

Saturation is a special case. At one temperature, the liquid and the vapor coexist at the pressure where both the pressure and the chemical potential are equal in the two phases. These are the open circles.

The important point for a solver: a pure fluid at saturation has one free variable. The liquid temperature fixes the saturation pressure. With net condensation, the pressure is above that value, so the liquid at the interface is slightly subcooled, and this excess is part of what drives the condensation. In my simulations the liquid boundary stays within 1 kelvin of 110 kelvin in the thermally non-equilibrium cases, while the pressure rises with the heating/cooling rate, from about 1 megapascal at equilibrium to between 1.4 and 1.5 at 18 nanowatts. Those pressures are read from the profiles in Appendix A. So 110 kelvin is the saturation temperature only at equilibrium, and the liquid side needs two numbers: the liquid temperature and the pressure.

If asked why not simply set the liquid to the saturation temperature at the actual pressure: that is the usual equilibrium assumption. It would put the liquid boundary above the temperature the simulations show and remove part of the driving force.

If asked about the pressure across the interface: for a planar interface it is the same in both bulk phases. Appendix A shows this for every case.
""",
    )
    s.figure(
        FIG / "sch_heos_isotherms.pdf", box=(0.4, 0.95, 6.5, 4.85),
        alt="Schematic of pressure against density for two isotherms. The given pressure is a horizontal line. It meets the warmer isotherm, at T_v, at a low vapor density, and the colder isotherm, at T_l, at a high liquid density. A dashed line below it marks the saturation pressure at T_l, which joins a vapor state and a liquid state on the colder isotherm.",
    )
    caption(s, "Schematic (van der Waals isotherms)", box=(0.4, 5.8, 6.5, 0.36))
    x, w = 7.15, 5.75
    heading_card(s, (x, 0.88, w, 2.2), "Any state", fill=LIGHT_TEAL, heading_color=TEAL)
    s.textbox("**1** · Solve for the density", box=(x + 0.12, 1.36, 2.95, 0.4), size=18)
    s.equation(E_ROOT, box=(x + 2.95, 1.34, 2.7, 0.44), size=18)
    s.textbox([
        "**2** · Choose the root: liquid or vapor",
        "**3** · Evaluate *h*, μ, *c*_{p} at *T* and ρ",
    ], box=(x + 0.12, 1.86, w - 0.24, 1.15), size=18).text_frame.paragraphs[0].space_after = Pt(6)
    heading_card(s, (x, 3.25, w, 1.2), "Saturation: equal pressure and equal μ")
    s.equation(E_SAT, box=(x + 0.1, 3.8, w - 0.2, 0.5), size=17)
    heading_card(s, (x, 4.62, w, 1.95), "Net condensation: p > p_{sat}(T_{l})", fill=LIGHT_RED, heading_color=RED)
    tight_bullets(s, [
        "In MD, *T*_{l} stays near 110 K while *p* rises with the rate",
        "**The liquid side needs both** *T*_{l} **and** *p*",
    ], box=(x + 0.12, 5.14, w - 0.24, 1.35))
    cite(s, "MD: Appendix A, pressure profiles; Chapter 4, liquid boundary temperature")
    return s


def flow_box(s, box, heading, body, fill, color, size=18):
    """A step of a flow: a tinted card with a heading and short text lines."""
    card = heading_card(s, box, heading, fill=fill, heading_color=color, heading_size=size)
    if body:
        frame = card.text_frame
        frame.paragraphs[0].space_after = Pt(3)
        write_runs(frame.paragraphs[1], body, size=18, color=INK)
    return card


def use_slide(deck):
    s = deck.slide(
        "Title Only",
        title="This work: real argon at the MD vapor states",
        notes="""
This is how the dissertation uses an HEOS. The question it answers is whether the heat capacity and the length scale that I obtain from MD are reasonable for argon. It is a comparison. No value on this slide enters the reconstruction.

Follow the flow. The input is the MD vapor itself: the temperature and density of every bin between 60 and 300 angstroms from the liquid boundary. I evaluate the argon equation of Tegeler, Span and Wagner, through CoolProp, at each of those pairs, and take the enthalpy and its two partial derivatives.

The equation is the heat capacity from Appendix A. The MD heat capacity is the change of enthalpy with temperature along the sampled vapor profile, and the density also changes along that profile. So the HEOS value is the derivative along the same path: the temperature derivative at constant density, plus the density derivative times d rho d T. The slope d rho d T comes from a quadratic fit of the sampled density against temperature. The result is averaged over the bins.

The conductivity is not part of the HEOS. It comes from the correlation of Lemmon and Jacobsen, evaluated at the same states through the same library. With the measured mass flux, the two give the length ell of real argon.

The results, for the seven thermally non-equilibrium cases, 12 to 18 nanowatts: the heat capacity of real argon is 0.4 to 3.1 percent above the MD value. The conductivity is 5.4 to 13.3 percent above the Chapman–Enskog value of the Lennard-Jones model. The length agrees within 10 percent.

In the near-equilibrium cases the comparison is undefined, because the sampled vapor states lie in the two-phase region of real argon. The simulated fluid and real argon are close as a vapor, but they do not saturate at the same state. This is why a solver that is compared with my MD needs an HEOS of the simulated fluid.

If asked why the HEOS heat capacity is not simply the tabulated c p: at constant pressure the path derivative is the same thing. Using the sampled density keeps the comparison on exactly the states that MD visited.
""",
    )
    top, h, w, gap = 0.95, 1.5, 2.8, 0.43
    steps = [
        ("MD vapor bins", "*T*_{i} and ρ_{i}, from 60 to 300 Å", LIGHT_ORANGE, ORANGE),
        ("HEOS of argon", "*h* and its two partial derivatives", LIGHT_TEAL, TEAL),
        ("Average", "*c*_{p} along the MD profile", LIGHT_TEAL, TEAL),
        ("Add λ and J_{m}", "ℓ of real argon", LIGHT_BLUE, BLUE),
    ]
    for i, (heading, body, fill, color) in enumerate(steps):
        x = 0.4 + i * (w + gap)
        flow_box(s, (x, top, w, h), heading, body, fill, color, size=20)
        if i:
            arrow(s, (x - gap + 0.04, top + h / 2), (x - 0.04, top + h / 2), GREY)
    s.equation(E_CP, box=(0.4, 2.65, 7.3, 1.1), size=20)
    s.equation(E_ELLH, box=(8.3, 2.65, 4.6, 1.1), size=20)
    tight_bullets(s, [
        "Derivative along the profile: the density changes with the temperature, as in the MD slope",
        "λ: a separate correlation, at the same states",
        "**Never an input to the model**",
    ], box=(0.4, 3.95, 5.6, 2.1), gap=8)
    table(s, [
        ["Vapor, 12–18 nW", "Adopted value", "Real argon"],
        ["Heat capacity *c*_{p}", "MD slope", "0.4–3.1 % higher"],
        ["Conductivity λ", "Chapman–Enskog", "5.4–13.3 % higher"],
        ["Length ℓ", "λ/(|*J*_{m}|*c*_{p})", "Within 10 %"],
    ], box=(6.3, 4.0, 6.6, 1.6), col_widths=[2.1, 2.3, 2.2], size=18, first_col_left=True)
    s.textbox(
        "**Undefined near equilibrium: the MD vapor states lie in real argon's two-phase region**",
        box=(0.4, 6.1, 12.5, 0.45), size=20, color=RED, align="center",
    )
    cite(s, "Tegeler et al., 1999, J. Phys. Chem. Ref. Data · Lemmon & Jacobsen, 2004, Int. J. Thermophys. · CoolProp: Bell et al., 2014, Ind. Eng. Chem. Res.", top=6.68, height=0.5)
    return s


def domain_slide(deck):
    s = deck.slide(
        "Title Only",
        title="Proposed solver: what is given, what is solved for",
        notes="""
This is how I would build the solver in the second direction of my future research. It is a proposal. The relations are those of Chapter 4; putting them together in this way is not in the dissertation, and I have no solver result to show.

The picture is the condensing interface: liquid on the left, the interface between x l and x v, the conductive vapor region, and the far field. The color says where each quantity comes from. Blue is given. Teal comes from the HEOS. Red is solved for.

What is given. On the liquid side, the temperature and the pressure; the HEOS then gives the liquid enthalpy and chemical potential. On the vapor side, the temperature of the incoming vapor in the far field. The pressure is uniform, so the HEOS gives its enthalpy.

What is solved for: the vapor temperature at the interface, the mass flux and the liquid-side heat flux. Three unknowns.

Three equations. The first two are the rows of the interfacial resistance matrix from MD: the thermal force and the chemical force, each written with the two fluxes. The forces on the left contain only temperatures and HEOS properties. The third is the energy balance of the vapor: in the far field there is no conduction, so the total energy flux is the mass flux times the far-field enthalpy, and the liquid-side heat flux is the mass flux times the enthalpy difference between the far field and the liquid. So the problem is closed, without an accommodation coefficient.

If the known vapor state is not the far field but a point x b inside the conductive region, the far-field temperature becomes a fourth unknown. The fourth equation is the exponential profile of the vapor, which follows from the energy balance, Fourier's law and a constant heat capacity. The length ell contains the mass flux, so this equation is solved together with the others.

If asked what the solver does not need: the interface position, the temperature jump, or an evaporation or condensation coefficient.

If asked about the liquid: its temperature at x l is given here. In a full solver the liquid is resolved too, and the heat flux at x l is the boundary condition for its conduction equation.

If asked about evaporation: the decaying far-field profile exists for condensation, where the mass flux points toward the liquid. Evaporation needs a given point at a finite distance.
""",
    )
    s.figure(
        FIG / "sch_heos_solver_domain.pdf", box=(0.4, 0.88, 12.5, 3.75),
        alt="Schematic of the solver domain with the temperature profile. Liquid boundary x_l: T_l and p are given, h_l and mu_l come from the HEOS. Vapor boundary x_v: T_v is solved for, h_v and mu_v come from the HEOS. Conductive vapor region: optionally T_b at x_b is given. Far field: T_infinity is given, h_infinity comes from the HEOS and the conductive heat flux is zero. The mass flux J_m and the liquid-side heat flux J_q^L point toward the liquid and are solved for.",
    )
    y = 4.72
    s.textbox("**Given:** *T*_{l}, *p*, *T*_{∞}", box=(0.4, y, 3.0, 0.4), size=18, color=BLUE)
    s.textbox("**From the HEOS:** *h*, μ", box=(0.4, y + 0.4, 3.0, 0.4), size=18, color=TEAL)
    s.textbox("**Unknown:** *T*_{v}, *J*_{m}, *J*_{q}^{L}", box=(0.4, y + 0.8, 3.0, 0.4), size=18, color=RED)
    for left, width, heading, tex, color in (
        (3.45, 3.1, "Thermal row (MD)", E_ROWQ, ORANGE),
        (6.6, 3.2, "Chemical row (MD)", E_ROWMU, ORANGE),
        (9.95, 2.95, "Vapor energy balance", E_BAL, INK),
    ):
        label(s, heading, box=(left, y, width, 0.4), size=18, color=color, align="center")
        s.equation(tex, box=(left, y + 0.42, width, 0.5), size=17)
    s.equation(E_XQ, box=(3.45, y + 0.92, 3.1, 0.66), size=16)
    s.equation(E_XMU, box=(6.6, y + 0.92, 3.2, 0.66), size=16)
    s.textbox("**Or given** *T*_{b} **at** *x*_{b}**:** *T*_{∞} is a fourth unknown", box=(0.4, 6.32, 5.5, 0.4), size=18, color=BLUE)
    s.equation(E_TB, box=(5.9, 6.16, 6.2, 0.68), size=16)
    cite(s, "Future research; the relations are those of Chapter 4. Exponential vapor profile: Plesset, 1952, J. Chem. Phys.", top=6.88, height=0.36)
    return s


def resistance_slide(deck):
    s = deck.slide(
        "Title Only",
        title="Proposed solver: where the resistances come from",
        notes="""
The resistances follow from the temperature and enthalpy profiles, so they are functions of the parameters of the linear-exponential blend. The table sorts those parameters by where a solver would get them.

The liquid values of temperature and enthalpy are the liquid boundary state: temperature and pressure, and the HEOS. The far-field values are the incoming vapor and the HEOS. The length ell is a transport quantity: conductivity over mass flux times heat capacity. The vapor temperature at the interface is part of the solution. What is left is the center and the width of the interface, and the offset between the temperature and the enthalpy profile. Those come only from MD.

This suggests splitting the resistance at the vapor boundary x v. In the vapor, Fourier's law gives the local thermal resistivity directly: one over lambda T squared. It contains no flux and nothing from MD. So the part of the resistance between x v and x f follows from properties: the conductivity, the temperature profile and, for the cross-coupling, the enthalpy from the HEOS. The mass-transfer resistance has the same form, with the enthalpy difference squared. Between x l and x v, the resistivity has the peak that carries the temperature jump. No property model gives that peak. It comes from MD.

The warning at the bottom is important. The definition of the local resistivity contains the heat flux. If the solver computed the interfacial resistance from its own profile, the thermal row would be satisfied by any mass flux, because the resistance would simply be the force divided by the flux. The mass flux would not be determined. So the interfacial matrix has to be an input that is known before the solution.

It is an input that depends on the state. In my cases the interfacial thermal resistance changes little among the thermally non-equilibrium cases, 2.39 to 2.85 times ten to the minus 11, while the other two entries in the far-field convention change more, because the reference enthalpy changes. A solver needs the matrix as a function of the state, from the MD cases.

If asked whether the property form agrees with the dissertation: Chapter 4 states that the local resistivity approaches one over lambda T infinity squared in the far field. Using one over lambda T squared from x v on is the same law at the local temperature. Just beyond x v the blend has not fully reached the vapor profile, so the two differ slightly there.

If asked which closure this is: with the matrix at x v, the solver resolves the conductive region, and the integrals are not needed. With the matrix at x f, the integrals fold that region into the boundary condition.
""",
    )
    table(s, [
        ["Parameter of the fit", "Source in a solver"],
        ["Liquid *a*_{L}^{T}, *a*_{L}^{h}", "*T*_{l}, *p* and HEOS"],
        ["Far field *T*_{∞}, *h*_{∞}", "Given; *p* and HEOS"],
        ["Length ℓ", "λ, *c*_{p} and *J*_{m}"],
        ["Vapor value *a*_{V}^{T}", "Solution (*T*_{v})"],
        ["**Interface:** *x*_{0}, *w* and offset Δ", "**MD only**"],
    ], box=(0.4, 0.98, 6.5, 2.3), col_widths=[3.7, 2.8], size=18, first_col_left=True)
    s.equation(E_RQQ, box=(0.4, 3.42, 3.3, 0.82), size=17)
    s.equation(E_FOURIER, box=(3.65, 3.42, 3.6, 0.82), size=17)
    s.figure(
        FIG / "sch_heos_resistance_split.pdf", box=(7.2, 0.92, 5.75, 3.3),
        alt="Schematic of the local thermal resistivity against position. Between x_l and x_v it has a sharp peak, shaded orange and labelled interface, from MD. Between x_v and x_f it decays slowly, shaded teal and labelled vapor, from properties, with r_qq equal to one over lambda T squared.",
    )
    heading_card(s, (0.4, 4.36, 12.5, 1.28), "Interface from MD, vapor from properties", fill=LIGHT_TEAL, heading_color=TEAL)
    s.equation(E_PARTS, box=(0.6, 4.8, 12.1, 0.8), size=18)
    heading_card(s, (0.4, 5.74, 12.5, 0.92), "", fill=LIGHT_RED, heading_color=RED)
    s.textbox(
        "*R*^{int} **must be an input.** *r*_{qq} contains *J*_{q}: computed from the solver's own profile, it would satisfy the thermal row for any *J*_{m}",
        box=(0.5, 5.82, 12.3, 0.75), size=18, anchor="middle",
    )
    cite(s, "Future research; definitions: Chapter 4; linear-exponential blend (LEB) and its parameters: Chapter 4 and Appendix A")
    return s


def loop_slide(deck):
    s = deck.slide(
        "Title Only",
        title="Proposed solver: one equation for the vapor temperature",
        notes="""
This is the algorithm. It is a proposal for future research, not a result.

Start at the top left with what is given: the liquid temperature, the pressure and the far-field temperature. The HEOS of the simulated fluid gives the liquid enthalpy and chemical potential and the far-field enthalpy.

The interfacial matrix comes from MD, in the liquid-side convention. The solver changes it to the far-field convention with the enthalpy difference D, using the transformation of Appendix A. In that convention the far-field heat flux is zero, so each force is one resistance times the mass flux: the thermal force is R q mu times J m, and the chemical force is R mu mu times J m. This is the same system as on the domain slide, with the heat flux eliminated.

Now the loop. Guess the vapor temperature T v. The HEOS gives the chemical potential of the vapor. The two forces follow. Each force divided by its resistance gives a mass flux. If the two values are not equal, change T v and repeat. One equation, one unknown: a standard root search.

When they agree, everything else follows directly: the heat fluxes on both sides, the length ell, and the temperature and heat-flux profiles in the vapor.

If the given vapor state is a point inside the conductive region, an outer loop updates the far-field temperature until the profile passes through that point.

What is still needed. First, an HEOS of the simulated fluid: Lennard-Jones argon with a cut-off at 3 sigma. Thol and co-workers (2016) published one for the full Lennard-Jones fluid, and Heier and co-workers (2018) one for the fluid truncated and shifted at 2.5 sigma. Mine is cut at 3 sigma, and the cut-off changes the saturation state, so it has to be checked against MD first, for example against the saturated vapor density of my equilibrium run, 49.44 kilograms per cubic meter at 110 kelvin. Second, the matrix as a function of the state, from the ten MD cases. Third, the test that Chapter 5 asks for: compare the fluxes and the temperature field with MD at conditions that were not used to obtain the matrix, first for argon, then for water.

If asked whether the near-equilibrium cases work: there both forces are small and T v is close to the far-field temperature, so the two estimates of the mass flux are sensitive to small errors in the HEOS. I propose it for thermally non-equilibrium condensation first.

If asked whether something like this exists: Jöns and Munz (2023) put Onsager coefficients and a Helmholtz-energy equation of state of a Lennard-Jones fluid into a sharp-interface solver and compared it with MD of evaporation. They report good agreement, and attribute the remaining differences in the vapor temperature near the interface to an imperfect model of the Onsager coefficients, which they took from kinetic theory. Mine come from MD. That my matrices could improve this is my reading, not their statement.

If asked about the cost in a large solver: multiparameter equations are expensive to evaluate, and Föll and co-workers (2019) tabulate them beforehand.

If asked about water: the reference equation of state, IAPWS-95, describes real water, not the water model of a simulation. The same check is needed.
""",
    )
    # Row 1: what is fixed before the loop.
    top, h = 0.92, 1.72
    flow_box(s, (0.4, top, 2.75, h), "Given", "*T*_{l}, *p* and *T*_{∞}", LIGHT_BLUE, BLUE, size=20)
    arrow(s, (3.18, top + h / 2), (3.52, top + h / 2))
    flow_box(s, (3.55, top, 2.75, h), "HEOS", "of the simulated fluid: *h*_{l}, μ_{l} and *h*_{∞}", LIGHT_TEAL, TEAL, size=20)
    arrow(s, (6.33, top + h / 2), (6.67, top + h / 2))
    heading_card(s, (6.7, top, 6.2, h), "Interfacial matrix from MD, shifted by D", fill=LIGHT_ORANGE, heading_color=ORANGE)
    s.equation(E_D, box=(6.85, top + 0.52, 2.2, 0.5), size=17)
    s.equation(E_SHIFT1, box=(9.1, top + 0.52, 3.7, 0.5), size=17)
    s.equation(E_SHIFT2, box=(6.85, top + 1.08, 5.95, 0.5), size=17)

    # Row 2: the loop.
    top2, h2 = 3.02, 1.62
    for x in (1.78, 4.92, 10.6):
        arrow(s, (x, top + h + 0.03), (x, top2 - 0.03))
    flow_box(s, (0.4, top2, 2.75, h2), "Guess T_{v}", "HEOS gives μ_{v}", LIGHT_RED, RED, size=20)
    arrow(s, (3.18, top2 + h2 / 2), (3.52, top2 + h2 / 2))
    heading_card(s, (3.55, top2, 4.35, h2), "Driving forces", fill=LIGHT_TEAL, heading_color=TEAL)
    s.equation(E_XQ, box=(3.65, top2 + 0.42, 4.15, 0.58), size=15)
    s.equation(E_XMUI, box=(3.65, top2 + 1.0, 4.15, 0.58), size=15)
    arrow(s, (7.93, top2 + h2 / 2), (8.27, top2 + h2 / 2))
    heading_card(s, (8.3, top2, 4.6, h2), "Mass flux from each row", fill=LIGHT_RED, heading_color=RED)
    s.equation(E_JM, box=(8.4, top2 + 0.55, 4.4, 0.85), size=17)

    # The return arrow: down from the last box, left, and up into the guess.
    y = top2 + h2 + 0.3
    for p0, p1, head in (((10.0, top2 + h2 + 0.02), (10.0, y), False), ((10.0, y), (1.78, y), False), ((1.78, y), (1.78, top2 + h2 + 0.02), True)):
        _arrow_line(s.slide.shapes, p0, p1, RED, 2.5, tail=head, name="Return arrow")
    s.textbox("**Not equal:** change *T*_{v}", box=(4.2, y + 0.01, 3.4, 0.38), size=18, color=RED, align="center")
    arrow(s, (11.9, top2 + h2 + 0.03), (11.9, 5.36))
    s.textbox("**Equal**", box=(10.75, y + 0.01, 1.1, 0.38), size=18, color=BLUE, align="right")

    # Row 3: what comes out, and what is missing.
    heading_card(s, (0.4, 5.4, 6.0, 1.26), "Still needed", fill="F3F2F1", heading_color=GREY)
    s.textbox("HEOS of the 3σ fluid; matrix as a function of state; test against MD cases not used for the matrix", box=(0.5, 5.86, 5.8, 0.72), size=18)
    heading_card(s, (6.7, 5.4, 6.2, 1.26), "Result")
    s.textbox("*J*_{m}, *J*_{q}^{L}, *J*_{q}^{V}, *T*_{v}, then ℓ, *T*(*x*) and *J*_{q}(*x*) in the vapor", box=(6.8, 5.86, 6.0, 0.72), size=18)
    cite(s, "Future research · LJ HEOS and Onsager matrix in a solver: Jöns & Munz, 2023, Appl. Math. Comput. · LJ HEOS: Thol et al., 2016, J. Phys. Chem. Ref. Data; Heier et al., 2018, Mol. Phys.", top=6.7, height=0.5)
    return s


def build():
    deck = Deck(title="Backup: the Helmholtz-energy equation of state and a solver", author="Ahmet Ata Ersoy")
    for slide in (theory_slide, state_slide, use_slide, domain_slide, resistance_slide, loop_slide):
        slide(deck)
    return deck


def main():
    target = BUILD / "backup-heos.pptx"
    build().save(target)
    print(f"Built {target}")


if __name__ == "__main__":
    main()
