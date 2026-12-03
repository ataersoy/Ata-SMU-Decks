"""Slides 43–48: summary, limitations, future research, publications and recognition, acknowledgments, thank you (Chapter 5)."""

from .common import BLUE, FIG, GREY, LIGHT_RED, RED, bullets, label, panel


def add(deck):
    # 42 ── Summary ─────────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Summary: answers to the two questions",
        notes="""
To summarize. In the system response, the temperature jumps grew with the heat transfer rate; at the higher rates the evaporating meniscus receded and the net mass flow rate reached a plateau.

In the first study, a phase-change-driven nanopump sustained continuous condensation at a stationary, flat interface, so the atoms crossing it could be tracked long enough to split the net transport into evaporation and condensation. Schrage's correction described the condensation flux accurately where Hertz–Knudsen deviated, and both described the evaporation flux. The evaporation and condensation coefficients were equal at equilibrium and differed once the interface departed from it, and a single coefficient led to non-physical results.

In the second study, the energy flux was separated into conductive heat and convective enthalpy, and the fields were reconstructed with an analytical model constrained by the energy balance, the caloric response and independent transport properties. The interfacial temperature jump appears as a localized peak of the thermal resistivity. Where a temperature gradient persists in the vapor, most of the thermal resistance up to the far-field boundary lies in the adjacent vapor, while the interface generates most of the entropy production. The resistance matrices relate the fluxes to the driving forces without an assumed accommodation coefficient, and carry the MD-resolved transport into boundary conditions for continuum models.
""",
    )
    s.textbox(
        "**System response:** temperature jumps grew with the heat transfer rate; at high rates the meniscus receded and the mass flow plateaued",
        box=(0.5, 0.85, 12.35, 0.8), size=18,
    )
    panel(s, (0.5, 1.75, 6.05, 4.85), "Study 1 · Kinetic-theory relations", [
        "Atom tracking split steady net condensation into evaporation and condensation",
        "Schrage's correction described the condensation flux where Hertz–Knudsen deviated; both described evaporation",
        "The two coefficients were equal at equilibrium and differed away from it; a single coefficient was non-physical",
    ])
    panel(s, (6.8, 1.75, 6.05, 4.85), "Study 2 · Coupled resistivities", [
        "Energy flux split into conduction and enthalpy; fields reconstructed with a constrained analytical model",
        "The interfacial temperature jump appears as a localized thermal-resistivity peak",
        "With a vapor temperature gradient, most thermal resistance lies in the adjacent vapor; most entropy is produced at the interface",
        "Resistance matrices: boundary conditions for continuum models, without an assumed accommodation coefficient",
    ], fill=LIGHT_RED, heading_color=RED)

    # 43 ── Limitations ─────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Limitations and open questions",
        notes="""
These conclusions have limits. They hold for steady, planar, near-isobaric condensation of argon, and Study 2 relies on affine-caloric assumptions for the far-field behavior of the vapor. The resistances depend on the adopted interface boundaries. The effective thermal resistance is a value at the 99 percent far-field threshold, by design; the total driving forces, the entropy production and the total cross-coupling and mass-transfer resistances are converged and do not depend on it. Curved interfaces, other fluids, and stronger departures from equilibrium require separate assessment.
""",
    )
    bullets(s, [
        "Steady, planar, near-isobaric condensation of argon",
        "Affine-caloric assumptions for the far-field behavior of the vapor",
        "Results tied to the adopted interface boundaries; R_{qq}^{eff} is a value at the 99 % threshold, while X_{q}, σ, R_{qμ}^{tot} and R_{μμ}^{tot} are converged",
        "**Curved interfaces, other fluids and stronger departures from equilibrium require separate assessment**",
    ], box=(0.8, 1.2, 11.7, 4.9), size=24)

    # 44 ── Future research ─────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Future research",
        notes="""
Future research will extend this work in two connected directions. First, the atom-tracking and resistivity analyses will be extended to polyatomic fluids, and to water in particular, to examine how molecular structure affects the evaporation and condensation coefficients and the distribution of resistance between the interface and the adjacent vapor; water is the working fluid of many of the applications that motivate this work.

Second, the resistance matrices will be implemented as boundary conditions in a continuum solver, with an equation of state consistent with the simulated fluid, and the interfacial matrix applied with the solver resolving the adjacent vapor. The predicted fluxes and temperature fields will be compared with MD at conditions not used to obtain the matrices, for argon and water. Agreement would show that the matrices supply molecularly informed closures for continuum phase-change models.
""",
    )
    panel(s, (0.5, 0.95, 6.05, 4.6), "1 · Polyatomic fluids and water", [
        "Extend atom tracking and the resistivity analysis to polyatomic fluids, water in particular",
        "How molecular structure affects the two coefficients and the split of resistance between interface and vapor",
        "Water is the working fluid of many motivating applications",
    ])
    panel(s, (6.8, 0.95, 6.05, 4.6), "2 · Matrices in a continuum solver", [
        "Resistance matrices as boundary conditions, with an equation of state consistent with the simulated fluid",
        "Compare predicted fluxes and temperature fields with MD at conditions not used to obtain the matrices, for argon and water",
    ], fill=LIGHT_RED, heading_color=RED)
    s.textbox(
        "Agreement would show that the matrices supply molecularly informed closures for continuum phase-change models",
        box=(0.5, 5.75, 12.35, 0.8), size=20, color=BLUE, align="center",
    )

    # 44 ── Publications and recognition ─────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Publications and recognition",
        notes="""
The work produced two journal articles and a conference paper. The first study is published in the International Journal of Heat and Mass Transfer, and the second is under review in Physics of Fluids. The ITherm 2025 paper applies the simulations to water; it is outside the dissertation. The work was also presented at the conferences listed, and in 2025–2026 I was an O'Donnell Data Science Institute Graduate Research Fellow at SMU.

(Author: confirm the conference list against the CV.)
""",
    )
    label(s, "Journal articles", box=(0.7, 0.95, 11.9, 0.45))
    s.textbox([
        "A. A. Ersoy, M. Ozsipahi, A. Beskok, “Molecular transport across a steady-state net condensing surface,” *International Journal of Heat and Mass Transfer* 254 (2026) 127558. (Chapter 3)",
        "A. A. Ersoy, M. Ozsipahi, A. Beskok, “A molecular dynamics study of coupled heat and mass resistivities during condensation,” under review, *Physics of Fluids*. (Chapter 4)",
    ], box=(0.7, 1.4, 11.9, 1.75), size=18, bullets=True)
    label(s, "Conference paper", box=(0.7, 3.2, 11.9, 0.45))
    s.textbox([
        "A. A. Ersoy, M. Ozsipahi, A. Wilson, A. Beskok, “Molecular dynamics simulations of water evaporation in nanochannels,” *ITherm 2025*, Dallas, TX, pp. 1–4. (Water; outside the dissertation)",
    ], box=(0.7, 3.65, 11.9, 0.85), size=18, bullets=True)
    label(s, "Conference presentations", box=(0.7, 4.7, 5.9, 0.45))
    s.textbox([
        "ASME 2024 · ICHMT 2024",
        "ITherm 2025 · ASTFE 2026",
        "Poster: Gordon Research Conference 2025",
    ], box=(0.7, 5.15, 5.9, 1.3), size=18, bullets=True)
    label(s, "Award", box=(6.9, 4.7, 5.9, 0.45))
    s.textbox([
        "O’Donnell Data Science Institute Graduate Research Fellow, Southern Methodist University, 2025–2026",
    ], box=(6.9, 5.15, 5.9, 1.0), size=18, bullets=True)

    # 45 ── Acknowledgments ──────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Acknowledgments",
        notes="""
I thank my advisor, Professor Ali Beskok, for his guidance, encouragement and support throughout my doctoral studies; the members of my committee, Professors Vladimir Ajaev, Ali Dogru, Hamidreza Karbasian and David Willis, for their time and feedback; and Dr. Mustafa Ozsipahi, my co-author on these papers. I also thank my friends and colleagues, Farzad Talabazar, Ashish Gandhi, Merve Baykal, Ying-Chu Chen, Michael Guerrero and Mert Aybar, and my family for their love, patience and encouragement. The research in Chapters 3 and 4 was supported by the National Science Foundation, and the calculations used the high-performance computing facilities of SMU's Center of Scientific Computation.
""",
    )
    s.figure(FIG / "ack_beskok.jpg", box=(0.8, 1.15, 2.8, 2.8), alt="Portrait of Prof. Ali Beskok")
    s.textbox("**Prof. Ali Beskok**", box=(0.5, 4.05, 3.4, 0.45), size=20, align="center")
    s.textbox("Advisor", box=(0.5, 4.5, 3.4, 0.4), size=18, color=GREY, align="center")

    label(s, "Committee", box=(4.3, 1.0, 8.5, 0.45))
    s.textbox("Profs. Vladimir Ajaev, Ali H. Dogru, Hamidreza Karbasian and David A. Willis",
              box=(4.3, 1.42, 8.5, 0.85), size=20)
    label(s, "Collaborator", box=(4.3, 2.35, 8.5, 0.45))
    s.textbox("Dr. Mustafa Ozsipahi", box=(4.3, 2.77, 8.5, 0.45), size=20)
    label(s, "Friends and colleagues", box=(4.3, 3.35, 8.5, 0.45))
    s.textbox(["Farzad Talabazar", "Ashish Gandhi", "Merve Baykal"], box=(4.3, 3.77, 4.1, 1.15), size=20)
    s.textbox(["Ying-Chu Chen", "Michael Guerrero", "Mert Aybar"], box=(8.5, 3.77, 4.1, 1.15), size=20)
    s.textbox("**My family**, for their love, patience and encouragement", box=(4.3, 5.0, 8.5, 0.45), size=20)

    s.figure(FIG / "ack_nsf_logo.jpg", box=(0.8, 5.7, 0.85, 0.85), alt="National Science Foundation logo")
    s.textbox(["National Science Foundation", "Grant No. CBET 2042239"], box=(1.8, 5.7, 4.6, 0.85), size=18, anchor="middle")
    s.textbox(["High-performance computing", "Center of Scientific Computation, SMU"],
              box=(6.7, 5.7, 5.0, 0.85), size=18, anchor="middle")

    # 46 ── Thank you ────────────────────────────────────────────────────────
    s = deck.slide(
        "1_Blue Title and Content",
        title="Thank you",
        notes="""
Thank you. I am happy to take your questions.
""",
    )
    s.textbox("Questions?", box=(0.5, 2.9, 12.3, 1.3), size=44, color="FFFFFF", align="center", anchor="middle")
