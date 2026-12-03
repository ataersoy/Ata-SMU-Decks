"""Slides 1–7: the opening (Chapter 1). The simulation methodology (Chapter 2) is in system.py.

The opening follows tasks/task003-intro-restructure/plan.md, with the diffuse interface placed
before the temperature jump by tasks/task004-diffuse-interface-opening: application, diffuse
interface, temperature jump, closures, the two candidate closures and the map of questions, studies and contributions.
The study-specific background is in background.py, placed at the start of each study.
"""

from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.util import Inches, Pt

from .common import (
    BLUE, FIG, GREY, INK, LIGHT_BLUE, LIGHT_RED, MEDIA, RED,
    bullets, caption, cite, panel,
)

HKS_NET = (
    r"m''_{net} = \sqrt{\frac{k_B}{2\pi M}}"
    r"\left( \alpha_e\, \rho_{v}^{sat}(T_L)\sqrt{T_L} - \alpha_c\, \rho_{v}\,\Gamma(a)\sqrt{T_V} \right)"
)
# The general kinetic-theory form; Study 1 derives HK and HKS from it (part_b).
KT_NET = r"m''_{net} = \alpha_e\, m''_{out} - \alpha_c\, m''_{inc}"
LIT_MATRIX = (
    r"\begin{bmatrix} X_{\mu} \\ X_q \end{bmatrix} = "
    r"\begin{bmatrix} R_{\mu\mu} & R_{\mu q} \\ R_{q\mu} & R_{qq} \end{bmatrix}"
    r"\begin{bmatrix} J_m \\ J_q \end{bmatrix}"
)


def connector(s, x1, y1, x2, y2, color=GREY):
    """A plain grey line, for the branches of the map slide."""
    line = s.slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    line.line.color.rgb = RGBColor.from_string(color)
    line.line.width = Pt(2)
    line.name = "Connector"
    return line


def add(deck):
    # 1 ── Title ────────────────────────────────────────────────────────────
    # The template's first page: Dallas Hall, full bleed, white text in the top band.
    # White text reads only over the dark sky, so the detail lines stay short; the
    # committee is named on the acknowledgments slide.
    s = deck.slide(
        "1_Title Slide Full Image",
        notes="""
Thank you all for being here. My dissertation is on molecular heat and mass transport at condensing liquid–vapor interfaces. I will motivate the problem, describe the simulations both studies share, present the two studies, and close with a summary and future research.
""",
    )
    s.title("Molecular Heat and Mass Transport at Condensing Liquid–Vapor Interfaces", size=36)
    s.text(1, "Ahmet Ata Ersoy")
    s.text(10, ["Ph.D. Dissertation Defense", "December 3, 2026"], space_after=0)

    # 2 ── Motivation ───────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Interfacial phase change in heat-transfer technology",
        notes="""
Evaporation and condensation at liquid–vapor interfaces govern many heat-transfer technologies: thermal management, refrigeration, water desalination and solar-thermal energy conversion. In each, latent heat is exchanged and mass crosses between the phases at the interface, and understanding interfacial transport becomes more important as device length scales shrink to the micro- and nanoscale.

A recurring case is vapor that arrives hotter than the liquid it condenses on: superheated steam injected into subcooled water, as in reactor suppression pools and direct-contact condensers, and condensers fed with superheated vapor. There, sensible and latent heat cross the interface together with the condensing mass. That is the situation simulated in this dissertation.
""",
    )
    apps = [
        ("Thermal management", "Two-phase cooling of electronics"),
        ("Refrigeration", "Evaporators and condensers"),
        ("Water desalination", "Evaporation-driven separation"),
        ("Solar-thermal conversion", "Solar steam generation"),
    ]
    for index, (heading, body) in enumerate(apps):
        x = 0.7 + index * 3.02
        s.card((x, 1.0, 2.85, 1.75), heading, body, heading_size=20, body_size=18)
    bullets(s, [
        "Latent heat is exchanged and mass crosses between the phases at the interface",
        "Interfacial transport matters more as devices shrink to the micro- and nanoscale",
    ], box=(0.7, 3.0, 11.9, 1.2), size=20)
    s.card(
        (0.7, 4.3, 11.9, 1.95),
        "A recurring case: vapor hotter than the liquid it condenses on",
        "Superheated steam injected into subcooled water (suppression pools, direct-contact condensers) and condensers fed with superheated vapor: sensible and latent heat cross the interface together with the condensing mass.",
        fill=LIGHT_RED, heading_color=RED,
    )
    cite(s, "Mudawar, 2001, IEEE Trans. Compon. Packag. Technol.; Celata et al., 1987, IJHMT; Sparrow & Eckert, 1961, AIChE J.")

    # 3 ── The diffuse interface ──────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="A liquid–vapor interface of finite thickness",
        notes="""
Before the questions, the object at their center: the liquid–vapor interface itself. In a continuum picture it is a sharp boundary. At the molecular scale it is not: the density changes from the liquid to the vapor over a finite distance, a diffuse layer between bulk liquid and bulk vapor.

The movie is a close-up of the condensing interface in my simulations, at the 15 nanowatt heating/cooling rate: bulk liquid argon on the left, vapor on the right. Each atom is shaded by its local density, the number of argon neighbors within one and a half molecular diameters: blue where it is liquid-like, orange where it is vapor-like, and pale in between. The pale atoms mark the layer of finite thickness, and its edge changes from frame to frame. Vapor atoms arrive, and some join the liquid. Molecules cross this layer: they condense into the liquid, evaporate from it, or are reflected back into the vapor. The frames are 0.4 picoseconds apart. (Click the movie to play it.)

The schematic on the right is the same picture as a density profile: bulk liquid, an interface of finite thickness, bulk vapor, with the temperatures and densities of the two phases and the incident and outgoing fluxes. This layer is the control volume of both studies. Next: what happens to the temperature across it.
""",
    )
    bullets(s, [
        "At the molecular scale the density changes from liquid to vapor over a finite distance, not at a sharp boundary",
        "Molecules cross this layer: they condense into the liquid, evaporate from it, or are reflected back into the vapor",
    ], box=(0.6, 0.9, 12.1, 1.55), size=20)
    s.movie(
        MEDIA / "md-cond-closeup.mp4", box=(0.6, 2.45, 6.2, 3.55),
        alt="Close-up molecular dynamics movie of the condensing interface at the 15 nW heating/cooling rate: bulk liquid argon on the left and vapor argon on the right, each atom shaded by its local density from blue (liquid-like) through pale to orange (vapor-like); the pale atoms form a layer of finite thickness between the phases.",
    )
    caption(s, "Condensing interface, 15 nW H/C rate, every 0.4 ps; atoms shaded by local density (blue liquid-like, orange vapor-like). Click to play.", box=(0.6, 6.05, 6.2, 0.62), size=14)
    s.figure(
        FIG / "LiquidVaporSchematic_Akkus.png", box=(7.4, 2.55, 4.9, 3.5),
        alt="Schematic density profile across a flat liquid–vapor interface: bulk liquid, an interface of finite thickness, and bulk vapor, with liquid and vapor temperatures and densities and the incident and outgoing mass fluxes.",
    )
    caption(s, "Molecular view: an interface of finite thickness", box=(7.1, 6.05, 5.5, 0.5))
    cite(s, "Zhou & Li, 2022, IJHMT; Tabe et al., 2022, IJHMT", top=6.75)

    # 4 ── The temperature jump, measured and simulated ────────────────────
    s = deck.slide(
        "Title Only",
        title="Interfacial temperature jumps, measured and simulated",
        notes="""
Across this layer of finite thickness, during net evaporation or condensation, the temperature is not continuous: it jumps between the liquid and the vapor. Interfacial temperature discontinuities are recognized in the literature, and the measured jumps vary by nearly two orders of magnitude across studies.

On the left are the measurements of Badam and co-workers during evaporation of water: the temperature profiles below and above the interface, with the jump marked for each heating condition. On the right are my simulations of a condensing argon interface, the case from the motivation slide, with the vapor hotter than the liquid it condenses on. The black dashed lines mark the liquid and vapor boundaries of the finite interface. The equilibrium case shows no jump; the non-equilibrium cases show a jump of up to approximately 35 kelvin, which grows with the heating and cooling rate.

I introduce the simulated system itself in a few minutes. For now the point is that the jump is real, and a continuum model has to account for it.
""",
    )
    bullets(s, [
        "Interfacial temperature discontinuities are recognized; measured jumps vary by nearly two orders of magnitude across studies",
        "In our NEMD the equilibrium case shows no jump; the jump grows with the heating/cooling rate, up to approximately 35 K",
    ], box=(0.6, 0.9, 12.1, 1.85), size=20)
    s.figure(
        FIG / "lit_badam2007_temperature_jump.jpeg", box=(1.9, 2.85, 3.3, 3.2),  # 500 px source: 3.3 in keeps 150 dpi
        alt="Measured temperature against height across an evaporating water surface from Badam et al. 2007, for no heating and heating at 30, 50 and 80 °C: the liquid and vapor profiles do not meet at the interface, and the temperature jump is marked for each case.",
    )
    caption(s, "Measured during evaporation of water (Badam et al., 2007)", box=(0.6, 6.1, 5.9, 0.5))
    s.figure(
        FIG / "Fig3_1b_temperature_profiles.png", box=(7.0, 2.85, 5.3, 3.2),
        alt="Temperature profiles across the condensing argon interface from NEMD at 0, 12, 15 and 18 nW, with the liquid and vapor boundaries as dashed lines: flat at equilibrium, rising across the interface by more as the heating/cooling rate grows.",
    )
    caption(s, "NEMD, condensing argon interface, 0–18 nW", box=(6.75, 6.1, 5.8, 0.5))
    cite(s, "Badam et al., 2007, Exp. Therm. Fluid Sci.; Chen, 2024, IJHMT; Ersoy et al., 2026, IJHMT")

    # 5 ── Continuum closures ───────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Continuum models need interfacial closures",
        notes="""
Many continuum models of these systems do not resolve the interface. They treat it as a surface of zero thickness in local thermodynamic equilibrium with the adjacent phases, and they need boundary conditions that relate the interfacial mass and energy fluxes to the states of the adjacent liquid and vapor. The predictive value of such a model depends on these closures.

Molecular dynamics resolves the interface as the diffuse layer of finite thickness we just saw, together with the adjacent liquid and vapor. Such a continuum model does not resolve this layer; it represents it by an interfacial closure. This dissertation examines two such closures with molecular dynamics.
""",
    )
    bullets(s, [
        "Continuum models treat the interface as a surface of zero thickness in local equilibrium with the adjacent phases",
        "They need boundary conditions relating the interfacial mass and energy fluxes to the states of the adjacent liquid and vapor",
        "Such a model does not resolve the diffuse layer; it represents it by an interfacial closure",
    ], box=(0.6, 0.95, 12.1, 4.6), size=24)
    cite(s, "Chandra et al., 2021, Int. J. Multiphase Flow", top=6.75)

    # 6 ── Two closures, two open problems ──────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Two candidate closures, each with an open problem",
        notes="""
There are two routes to such a closure, and each leaves an open problem; the two studies answer them.

The first is kinetic theory. The Hertz–Knudsen relation estimates the evaporating and condensing fluxes from the equilibrium velocity distribution, and Schrage's version adds the drift velocity of the vapor. Both weight the outgoing and incident fluxes with an evaporation and a condensation coefficient. These coefficients cannot be measured directly, are often fitted, and their reported values scatter widely. And the relations close only the mass flux: they give no condition for the heat flux. So the first question is how well HK and HKS describe the fluxes when they are measured directly.

The second is linear irreversible thermodynamics. During net phase change the phases differ in temperature and chemical potential; these differences are the driving forces, and a resistivity matrix relates them to the heat and mass fluxes, with off-diagonal entries that couple the two, consistent with the second law. What it needs are the resistivities, of the interface and of the adjacent vapor. So the second question is how the resistances are distributed between the two.

I come back to the literature on each route at the start of each study.
""",
    )
    columns = [
        (0.5, "Kinetic theory (HK, HKS)", KT_NET, 24, [
            "Closes the mass flux of a sharp interface",
            "Needs evaporation and condensation coefficients: not measurable directly, often fitted, reported values scatter widely",
            "No condition for the heat flux",
        ], "Q1 · How well do HK and HKS describe the measured fluxes?", LIGHT_BLUE, BLUE),
        (6.8, "Irreversible thermodynamics", LIT_MATRIX, 20, [
            "Driving forces from differences in temperature and chemical potential",
            "A resistivity matrix couples heat and mass, consistent with the second law",
            "Needs the resistivities of the interface and of the adjacent vapor",
        ], "Q2 · How are the resistances distributed between interface and vapor?", LIGHT_RED, RED),
    ]
    for left, heading, tex, eq_size, items, question, fill, color in columns:
        s.card((left, 0.9, 6.05, 5.65), heading, "", fill=fill, heading_color=color)
        s.equation(tex, box=(left + 0.15, 1.5, 5.75, 1.05), size=eq_size)
        bullets(s, items, box=(left + 0.25, 2.65, 5.6, 2.85), size=18)
        s.textbox(f"**{question}**", box=(left + 0.25, 5.55, 5.6, 0.9), size=18, color=color)
    cite(s, "Hertz, 1882, Ann. Phys.; Knudsen, 1950; Schrage, 1953; Bedeaux & Kjelstrup, 1999, Physica A; Kjelstrup & Bedeaux, 2008")

    # 7 ── Questions, studies and contributions ─────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Two questions, two studies, three contributions",
        notes="""
So this dissertation uses molecular dynamics simulations to examine these two closures at a steady, planar condensing argon interface.

First: how well do the Hertz–Knudsen and Hertz–Knudsen–Schrage relations describe interfacial mass transport when the evaporating, condensing and reflected molecular fluxes are measured directly? That is Study 1, Chapter 3, published in the International Journal of Heat and Mass Transfer. My contribution there: I used atom tracking in a configuration that sustains steady net condensation, to split the net mass transport into evaporation, condensation and reflection events and measure both coefficients directly, without fitting.

Second: how are the coupled heat and mass transfer resistances distributed between the diffuse interface and the adjacent vapor, and what boundary conditions follow for continuum models? That is Study 2, Chapter 4, under review in Physics of Fluids. Two contributions: I reconstructed the local thermal-resistivity peak of a condensing interface as a continuous profile from NEMD fields, to our knowledge the first such reconstruction; and I obtained resistance matrices that serve as closures for continuum models that either resolve the adjacent vapor or include it in an effective boundary condition.

Both studies share one simulated system, which I describe next, together with how it responds to the heating/cooling rate. Then the two studies, and the summary and future research.
""",
    )
    s.textbox(
        "**One MD system: a steady, planar condensing argon interface (Chapter 2)**",
        box=(0.6, 0.85, 12.1, 0.5), size=20, color=INK, align="center",
    )
    branches = [
        (0.6, "Question 1 · Study 1 (Chapter 3)",
         "How well do the HK and HKS relations describe interfacial mass transport when the evaporating, condensing and reflected fluxes are measured directly?",
         "Contribution 1", [
             "Atom tracking splits steady net condensation into evaporation, condensation and reflection",
             "Both coefficients measured without fitting",
         ], LIGHT_BLUE, BLUE),
        (6.75, "Question 2 · Study 2 (Chapter 4)",
         "How are the coupled heat and mass resistances distributed between the diffuse interface and the adjacent vapor, and which boundary conditions follow for continuum models?",
         "Contributions 2 and 3", [
             "Local thermal-resistivity peak, reconstructed as a continuous profile from NEMD fields",
             "Resistance matrices: closures for two kinds of continuum model",
         ], LIGHT_RED, RED),
    ]
    for left, heading, question, contrib, items, fill, color in branches:
        connector(s, left + 2.98, 1.35, left + 2.98, 1.5)
        s.card((left, 1.5, 5.95, 2.4), heading, question, fill=fill, heading_color=color, heading_size=18, body_size=18)
        connector(s, left + 2.98, 3.9, left + 2.98, 4.0)
        panel(s, (left, 4.0, 5.95, 2.4), contrib, items, fill=fill, heading_color=color, size=18, heading_size=18)
    cite(s, "Study 1: Ersoy et al., 2026, IJHMT · Study 2: Ersoy et al., under review, Phys. Fluids")
