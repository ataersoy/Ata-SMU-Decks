"""Slides 8–14: the MD system and its response (Chapters 2 and 3).

One section for the simulated system that both studies analyze: the phase-change-driven nanopump,
its domain and potentials, the procedure and the simulated cases (Chapter 2), then how the system responds to the heating/cooling rate: the
heat paths, the interfacial temperature jump and the meniscus regimes (Chapter 3, subsection
"Heat transfer and interfacial temperature jump"). Reorganized on the author's request
(2026-12-01): the setup slides came from part_a.py, the response slides from Study 1, and the
old "Domain, potentials, procedure and cases" slide was split in two around a labelled
perspective view of the real runs (movies/domain_figure.py).
"""

from .common import (
    BLUE, FIG, GREY, INK, LIGHT_BLUE, LIGHT_RED, MEDIA, RED,
    annotated_figure, arrow, bullets, caption, cite, divider, label, table,
)
from .part_a import connector

EQ_IK = (
    r"\mathbf{J}_e = \frac{1}{V_{bin}}\left\langle \sum_i e_i\mathbf{v}_i - \sum_i \mathbf{S}_i\cdot\mathbf{v}_i \right\rangle"
)


def add(deck):
    # 8 ── Divider ──────────────────────────────────────────────────────────
    divider(
        deck,
        "The MD system and its response",
        "The phase-change-driven nanopump: its domain and procedure, and how it responds to the heating/cooling rate",
        "Chapters 2 and 3",
        notes="""
Both studies analyze one simulated system. This section describes it, the phase-change-driven nanopump with its domain, potentials and procedure, and then how it responds to the heating/cooling rate: the heat paths, the interfacial temperature jump and the two regimes of the evaporating meniscus. These are the conditions under which both studies analyze the condensing interface.
""",
    )

    # 9 ── Nanopump ────────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="A phase-change-driven nanopump",
        notes="""
Both studies analyze one MD system: argon in a platinum nanochannel, a phase-change-driven nanopump. Heating one wall section and cooling the other drives continuous evaporation and condensation. An evaporating meniscus sits at the heating section, and on the condensing side a flat, net-condensing interface forms away from the walls.

The movie shows the equilibrium case on top and the 15 nanowatt case below, the same 20 nanoseconds of each run. Because the interface is stationary and the condensation is steady, we can sample interfacial events and profiles for a long time. (Click the movie to play it.)
""",
    )
    bullets(s, [
        "Heating and cooling of opposite wall sections drive continuous evaporation and condensation",
        "A flat net-condensing interface forms away from the walls; the evaporating meniscus sits at the heating section",
        "A stationary interface allows long sampling of interfacial events and profiles",
    ], box=(0.6, 0.9, 12.1, 1.9), size=20)
    s.movie(
        MEDIA / "md-two-panel.mp4", box=(0.6, 2.95, 12.1, 3.0),
        alt="Two molecular dynamics movies stacked, in step: (a) the equilibrium case and (b) the 15 nW heating/cooling rate. In (b) the meniscus at the heating section is pulled into the channel, while in (a) both interfaces stay flat.",
    )
    caption(s, "(a) EMD case, (b) 15 nW H/C rate, 20 ns. Liquid Ar blue, vapor Ar orange, Pt grey, heating section red, cooling section teal. Click to play.", box=(0.6, 6.0, 12.1, 0.55))
    cite(s, "Akkus & Beskok, 2019, Microfluid. Nanofluid.", top=6.75)

    # 10 ── Domain and potentials ──────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Simulation domain and potentials",
        notes="""
The picture shows the simulated box in perspective at the end of data acquisition, the equilibrium case on top and the 15 nanowatt case below. Heat is added at the red heating section and removed at the teal cooling section of the walls.

The domain is 1258.4 by 92.1 by 39.2 angstroms, periodic in all three directions. Two platinum walls, four atomic layers each, 7.84 nanometers apart and 31.4 nanometers long, with heating and cooling sections of 7.86 nanometers at opposite ends. 12,800 platinum atoms, modeled with the embedded atom method, and 26,082 argon atoms. Argon–argon and argon–platinum interactions are Lennard-Jones 12-6 with a cut-off of three sigma; the argon–platinum well depth, 0.0279 eV, gives a hydrophilic wall that stabilizes the interfaces. LAMMPS is the solver.

(If asked: 0.0279 eV is five times the Lorentz–Berthelot value used as the base case by Ozsipahi et al. 2021, from that paper.)
""",
    )
    anchors = FIG / "md_domain_persp_anchors.json"
    width = 8.4
    annotated_figure(
        s, FIG / "md_domain_persp_0nW.png", anchors, box=(0.35, 0.85, width, 2.4),
        alt="Perspective view of the simulation box for the equilibrium case: liquid argon (blue) fills the platinum channel and extends past both ends of it, with vapor argon (orange) beyond; the heating section of the walls is red and the cooling section teal. Labels mark the heating and cooling section lengths L_h and L_c, the wall length L and the wall separation H.",
        dims=[("L_h", "*L*_{h}", RED), ("L_c", "*L*_{c}", BLUE), ("L", "*L*", INK), ("H", "*H*", INK, "FFFFFF")],
        texts=[("**(a)** EMD case", (1.45 / width, 0.1), INK, False)],
    )
    annotated_figure(
        s, FIG / "md_domain_persp_15nW.png", anchors, box=(0.35, 3.27, width, 2.4),
        alt="Perspective view of the simulation box at the 15 nW heating/cooling rate: the evaporating meniscus has receded into the heated end of the channel, and the liquid ends at a flat condensing interface beyond the cooled end. Arrows mark the heat added at the heating section and removed at the cooling section; labels mark the box dimensions L_x, L_y and L_z.",
        dims=[("L_x", "*L*_{x}", INK), ("L_y", "*L*_{y}", INK), ("L_z", "*L*_{z}", INK)],
        arrows=[("Q_in", "*Q̇*_{in}", RED), ("Q_out", "*Q̇*_{out}", BLUE)],
        texts=[("**(b)** 15 nW H/C rate", (1.45 / width, 0.1), INK, False)],
    )
    caption(s, "Perspective view at the end of data acquisition. Liquid Ar blue, vapor Ar orange, Pt grey; heating section red, cooling section teal.", box=(0.35, 5.72, width, 0.7))
    bullets(s, [
        "1258.4 × 92.1 × 39.2 Å (*L*_{x} × *L*_{y} × *L*_{z}), periodic in x, y, z",
        "Pt walls *H* = 7.84 nm apart, *L* = 31.4 nm long; *L*_{h} = *L*_{c} = 7.86 nm",
        "12,800 Pt atoms (EAM), 26,082 Ar atoms",
        "LJ 12-6, r_{c} = 3σ_{Ar}; ε_{Ar–Pt} = 0.0279 eV (hydrophilic)",
        "Solver: LAMMPS",
    ], box=(9.0, 0.95, 3.95, 5.5), size=18)

    # 11 ── Procedure and cases ─────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Procedure and simulated cases",
        notes="""
The procedure: 10 ns NVT at 110 K, 10 ns NVE with the platinum held at 110 K, then 50 ns of equilibrium or non-equilibrium MD to reach steady state, and 20 ns of data acquisition at a 1 fs time step. Ten heating/cooling rates from 3 to 18 nW, plus the equilibrium case. Up to 9 nW the vapor has no sustained temperature gradient and the evaporating meniscus stays pinned: the near-equilibrium cases. From 12 nW the vapor keeps a temperature gradient and the meniscus recedes: the thermally non-equilibrium cases.
""",
    )
    stages = [
        ("NVT · 10 ns", "110 K, Nosé–Hoover thermostat"),
        ("NVE · 10 ns", "Ar in NVE, Pt held at 110 K; mid-wall Pt frozen against axial conduction"),
        ("EMD or NEMD · 50 ns", "NEMD: Q̇_{in} = Q̇_{out} at the heating and cooling sections; run to steady state"),
        ("Data acquisition · 20 ns", "Time step 1 fs (5 fs in the earlier stages)"),
    ]
    card_w, gap, card_top, card_h = 2.8, 0.35, 1.5, 2.45
    for i, (heading, body) in enumerate(stages):
        x = 0.5 + i * (card_w + gap)
        fill, colour = (LIGHT_BLUE, BLUE) if i < 2 else (LIGHT_RED, RED)
        s.card((x, card_top, card_w, card_h), heading, body, fill=fill, heading_color=colour, heading_size=18, body_size=18)
        if i < len(stages) - 1:
            arrow(s, (x + card_w + 0.04, card_top + card_h / 2), (x + card_w + gap - 0.04, card_top + card_h / 2), GREY)
    for first, text, colour in ((0, "Equilibration at 110 K", BLUE), (2, "Steady state, then sampling", RED)):
        x0 = 0.5 + first * (card_w + gap)
        x1 = x0 + 2 * card_w + gap
        label(s, text, box=(x0, 0.88, x1 - x0, 0.42), size=18, color=colour, align="center")
        connector(s, x0, 1.36, x1, 1.36, colour)
    label(s, "Simulated cases", box=(0.5, 4.2, 12.3, 0.42), size=18, color=INK)
    s.card(
        (0.5, 4.8, 2.6, 1.7), "EMD", "0 nW, equilibrium reference",
        fill="F4F5FA", heading_size=18, body_size=18,
    )
    s.card(
        (3.25, 4.8, 4.2, 1.7), "Near-equilibrium", "3, 6, 9 nW: pinned meniscus, no sustained vapor temperature gradient",
        heading_size=18, body_size=18,
    )
    s.card(
        (7.6, 4.8, 5.2, 1.7), "Thermally non-equilibrium", "12–18 nW (7 cases): receding meniscus, vapor temperature gradient",
        fill=LIGHT_RED, heading_color=RED, heading_size=18, body_size=18,
    )
    cite(s, "Ch. 3 uses EMD, 3, 6, 9, 12, 15, 18 nW; Ch. 4 uses all ten NEMD cases. Ozsipahi et al., 2021, J. Phys. Chem. Lett.", top=6.6)

    # (The "Equilibrium state and interface boundaries" slide moved to part_b.py, just before
    # the atom-tracking slide, on the author's request, 2026-12-01.)

    # 13 ── Heat paths ──────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Heat paths and the thermal circuit",
        notes="""
The energy flux is computed with the Irving–Kirkwood expression from the per-atom energies, velocities and stresses. Because axial conduction through the walls is prevented, the imposed power takes two paths: through the liquid confined in the channel, and through the vapor connecting the evaporating and condensing menisci. Only the vapor path crosses the condensing interface, so Q-dot vap is the interfacial heat transfer rate.

About 30 percent of the heat goes through the bulk vapor and the remaining 70 percent through the bulk liquid, a ratio that stays constant across the heating/cooling rates; both rates grow linearly, which suggests a constant ratio of the two thermal resistances, as in the circuit on the left.
""",
    )
    s.figure(
        FIG / "Results_ChannelTemperatureField_heatTransfer.png", box=(0.4, 0.85, 12.5, 1.85),
        alt="Temperature contours from 100 K to 150 K along the channel at 15 nW, with the evaporating meniscus and the flat condensing interface, and arrows for the heat through the bulk vapor and through the confined liquid.",
    )
    s.figure(
        FIG / "Results_QinterfaceQchannel_PLUS_ThermalCircuit.png", box=(0.4, 2.85, 7.7, 2.6),
        alt="(a) Thermal circuit with the total heating/cooling rate split into the vapor and liquid heat transfer rates and their resistances; (b) measured vapor and liquid heat transfer rates against heating/cooling rate.",
    )
    caption(s, "Temperature field at 15 nW (top); thermal circuit and measured heat rates (bottom)", box=(0.4, 5.5, 7.7, 0.4))
    s.equation(EQ_IK, box=(8.3, 2.8, 4.6, 1.1), size=20)
    bullets(s, [
        "Q̇_{vap} from the Irving–Kirkwood energy flux along the bulk vapor",
        "About 30 % of the heat through the bulk vapor, 70 % through the bulk liquid",
        "Only the vapor path crosses the condensing interface",
    ], box=(8.3, 3.95, 4.6, 2.65), size=18)
    cite(s, "Kirkwood, 1946, J. Chem. Phys.; interface positions: Ozsipahi & Beskok, 2023, Langmuir")

    # 14 ── Temperature jump ────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="The temperature jump grows with heating rate",
        notes="""
Panel (a) shows the condensing interfaces found with the energy-based detection method, and panel (b) the temperature profiles measured from the liquid boundary. Net condensation is a non-equilibrium process and produces a temperature jump across the finite interface, which grows with the heating/cooling rate: 4.4 K at 3 nanowatts, 7.0 at 9, 14.7 at 12, 22.6 at 15 and 34.1 K at 18 nanowatts. The interface positions from the energy-based method align with the onset of the temperature discontinuity.

(If asked: the Chapter 3 interfacial thermal conductance rises to 10.86 MW/m²K at 9 nW and falls to 4.71 at 18 nW; see question X14 in prep/committee-questions.md.)
""",
    )
    s.figure(
        FIG / "Fig3_1.png", box=(0.5, 0.82, 12.3, 3.05),
        alt="(a) Condensing interfaces from the energy-based detection method for the equilibrium case and 6 to 18 nW; (b) temperature profiles across the interface for the equilibrium and non-equilibrium cases, with the liquid and vapor boundaries as dashed lines and the start of the temperature discontinuity marked.",
    )
    table(s, [
        ["Q̇ (nW)", "Q̇_{vap} (nW)", "T_{L} (K)", "T_{V} (K)", "ΔT (K)"],
        ["3", "0.92 ± 0.11", "109.6 ± 0.00", "114.1 ± 0.02", "4.4 ± 0.02"],
        ["6", "1.78 ± 0.11", "110.1 ± 0.05", "115.4 ± 0.01", "5.3 ± 0.05"],
        ["9", "2.77 ± 0.12", "110.6 ± 0.08", "117.7 ± 0.01", "7.0 ± 0.08"],
        ["12", "3.52 ± 0.13", "108.9 ± 0.08", "123.6 ± 0.05", "14.7 ± 0.09"],
        ["15", "4.66 ± 0.19", "110.1 ± 0.09", "132.7 ± 0.16", "22.6 ± 0.18"],
        ["18", "5.81 ± 0.19", "110.2 ± 0.09", "144.3 ± 0.19", "34.1 ± 0.21"],
    ], box=(1.0, 3.95, 11.3, 2.45), col_widths=[1.7, 2.4, 2.4, 2.4, 2.4], size=18)
    cite(s, "NEMD cases. Interfaces (a): energy-based detection, Ozsipahi et al., 2021, J. Phys. Chem. Lett.", top=6.5)

    # 15 ── Meniscus regimes ────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Meniscus regimes and the mass-flow plateau",
        notes="""
Both the net mass flow rate and the temperature difference change slope with the interfacial heat transfer rate, and the change corresponds to a transition between two evaporation regimes, shown in panel (c). From 3 to 9 nanowatts the evaporating meniscus stays pinned at the platinum walls, and the net flow rate and the temperature difference rise roughly linearly. From 12 to 18 nanowatts the meniscus recedes, and the net mass flow rate reaches a plateau, consistent with other nanoscale evaporation studies: a receded meniscus raises the vapor transport resistance and leaves an adsorbed layer that limits net evaporation. Meanwhile the rate of increase of the temperature difference rises sharply.
""",
    )
    s.figure(
        FIG / "massflowrate_and_evaporating_menisci_regimes.png", box=(0.4, 0.85, 7.4, 5.75),
        alt="(a) Net mass flow rate and (b) temperature difference against the interfacial heat transfer rate, red for pinned and blue for receding meniscus cases; (c) meniscus profiles across the channel for the heating/cooling rates, with the heated wall sections shaded red.",
    )
    bullets(s, [
        "3–9 nW: the evaporating meniscus stays pinned at the Pt walls",
        "12–18 nW: the meniscus recedes",
        "Once it recedes, the net mass flow rate reaches a plateau",
        "The rise of ΔT with Q̇_{vap} steepens sharply",
    ], box=(8.0, 1.0, 4.9, 5.3), size=20)
    cite(s, "Ozsipahi et al., 2022, Int. Commun. Heat Mass Transf.")
