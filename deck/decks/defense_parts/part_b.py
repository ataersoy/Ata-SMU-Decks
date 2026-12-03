"""Slides 15–23: Study 1, kinetic theory of interfacial mass transport (Chapter 3).

The divider is followed by Study 1's background slide (background.py), moved here from
the opening by tasks/task003-intro-restructure/plan.md. The heat paths, temperature jump and
meniscus regimes of Chapter 3 are in system.py, the "MD system and its response" section before Study 1.
The equilibrium state and interface boundaries slide (Chapter 2) sits just before the atom-tracking
slide, whose boundaries it defines (author's request, 2026-12-01).
"""

from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_MARKER_STYLE
from pptx.util import Inches, Pt

from .common import BLUE, FIG, GREY, INK, RED, bullets, caption, cite, divider, label, table
from .background import accommodation_coefficients
from .part_a import HKS_NET

EQ_F = (
    r"f = \rho\left(\frac{M}{2\pi k_B T}\right)^{3/2}"
    r"\exp\left(-\frac{M\,(v_x^2+v_y^2+v_z^2)}{2k_BT}\right)"
)
EQ_OUT = r"m''_{out} = \int_{v_x>0} f\,v_x\,\mathrm{d}^3v = \rho_v^{sat}(T_L)\sqrt{\frac{k_BT_L}{2\pi M}}"
EQ_INC = r"m''_{inc} = \int_{v_x<0} f\,|v_x|\,\mathrm{d}^3v = \rho_v\sqrt{\frac{k_BT_V}{2\pi M}}"
EQ_NET = r"m''_{net} = \alpha_e\, m''_{out} - \alpha_c\, m''_{inc}"
EQ_FD = (
    r"f_d = \rho\left(\frac{M}{2\pi k_B T}\right)^{3/2}"
    r"\exp\left(-\frac{M\,\left((v_x-v_R)^2+v_y^2+v_z^2\right)}{2k_BT}\right)"
)
EQ_INC_S = r"m''_{inc} = \int_{v_x<0} f_d\,|v_x|\,\mathrm{d}^3v = \rho_v\,\Gamma(a)\sqrt{\frac{k_BT_V}{2\pi M}}"
EQ_A = r"a = \frac{v_R}{\sqrt{2k_BT_V/M}}, \qquad \Gamma(a) = e^{-a^2} - a\sqrt{\pi}\,\left[1-\mathrm{erf}(a)\right]"
EQ_ALPHA = (
    r"\tilde{\alpha}_c = \frac{\tilde{J}_{con}}{\tilde{J}_{con}+\tilde{J}_{ref}} = \frac{\tilde{J}_{con}}{\tilde{J}_{inc}},"
    r"\qquad \tilde{\alpha}_e = \frac{\tilde{J}_{eva}}{\tilde{J}_{eva}+\tilde{J}_{ref}} = \frac{\tilde{J}_{eva}}{\tilde{J}_{out}}"
)
EQ_FLOWS = (
    r"\tilde{J}_{inc} = \tilde{J}_{con}+\tilde{J}_{ref}, \qquad \tilde{J}_{out} = \tilde{J}_{eva}+\tilde{J}_{ref}"
)
EQ_NETFLOW = r"\tilde{J}_{net} = \tilde{J}_{inc}-\tilde{J}_{out} = \tilde{J}_{con}-\tilde{J}_{eva}"

# Chapter 3, table "Kinetic-theory and atom-tracking flow rates" (Ar/ns), central values.
RATES = ["0", "3", "6", "9", "12", "15", "18"]
J_INC_HK = [1650.1, 1807.9, 1965.6, 2171.8, 2107.8, 2137.9, 2078.3]
J_INC_HKS = [1651.6, 1913.6, 2172.4, 2494.2, 2429.5, 2444.8, 2383.8]
J_INC_AT = [1602.3, 1836.1, 2078.6, 2397.1, 2311.8, 2374.2, 2286.2]
J_OUT_HKS = [1628.0, 1621.8, 1625.8, 1629.6, 1616.6, 1625.5, 1626.2]
J_OUT_AT = [1600.8, 1634.1, 1685.5, 1801.2, 1690.9, 1781.6, 1730.7]


def flow_chart(s, box, title, series, axis=None, major_unit=None):
    data = CategoryChartData()
    data.categories = RATES
    for name, values, _ in series:
        data.add_series(name, values)
    frame = s.slide.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, *(Inches(v) for v in box), data)
    frame.name = f"Chart: {title}"
    chart = frame.chart
    chart.has_title = True
    chart.chart_title.text_frame.text = title
    chart.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(16)
    chart.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    chart.legend.font.size = Pt(14)
    chart.category_axis.tick_labels.font.size = Pt(14)
    chart.category_axis.has_title = True
    chart.category_axis.axis_title.text_frame.text = "H/C rate (nW)"
    chart.category_axis.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
    chart.value_axis.tick_labels.font.size = Pt(14)
    chart.value_axis.has_title = True
    chart.value_axis.axis_title.text_frame.text = "Flow rate (Ar/ns)"
    chart.value_axis.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
    if axis:
        chart.value_axis.minimum_scale, chart.value_axis.maximum_scale = axis
    if major_unit:
        chart.value_axis.major_unit = major_unit
    chart.value_axis.has_major_gridlines = True
    chart.value_axis.major_gridlines.format.line.color.rgb = RGBColor.from_string("D9D9D9")
    for plot_series, (_, _, colour) in zip(chart.plots[0].series, series):
        plot_series.smooth = False
        plot_series.format.line.color.rgb = RGBColor.from_string(colour)
        plot_series.format.line.width = Pt(2)
        plot_series.marker.style = XL_MARKER_STYLE.CIRCLE
        plot_series.marker.size = 7
        plot_series.marker.format.fill.solid()
        plot_series.marker.format.fill.fore_color.rgb = RGBColor.from_string(colour)
        plot_series.marker.format.line.color.rgb = RGBColor.from_string(colour)
    return frame


def add(deck):
    # 15 ── Divider ─────────────────────────────────────────────────────────
    divider(
        deck,
        "Study 1: kinetic theory of interfacial mass transport",
        "How well do the HK and HKS relations describe interfacial mass transport when the evaporating, condensing and reflected fluxes are measured directly?",
        "Chapter 3 · Ersoy et al., 2026, IJHMT",
        notes="""
The first study tests the kinetic-theory relations for interfacial mass transport. The steady condensing interface lets me count the molecules that evaporate, condense or are reflected, and compare the measured fluxes and coefficients with the Hertz–Knudsen and Hertz–Knudsen–Schrage relations, without fitting any coefficient. This study is published in the International Journal of Heat and Mass Transfer.
""",
    )

    # 16 ── Background: accommodation coefficients ──────────────────────────
    accommodation_coefficients(deck)

    # 17 ── Flux terms at the vapor boundary ────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Flux terms at the vapor boundary",
        notes="""
Both relations describe the flux at the vapor boundary of the interface. Kinetic theory takes the Maxwellian velocity distribution there. Integrating it over the atoms moving away from the interface gives the outgoing flux, set by the saturation vapor density at the liquid temperature; integrating over the atoms moving toward it gives the incident flux, set by the vapor density and vapor temperature.

This formulation ignores the collisions, the reflections, inside the finite interface, so these are theoretical maximum fluxes, into and from vacuum. The Hertz–Knudsen relation introduces the evaporation and condensation coefficients to bridge these maxima to the measured fluxes, and the net flux is their difference.
""",
    )
    s.figure(
        FIG / "LiquidVaporSchematic_Akkus.png", box=(0.4, 1.0, 4.3, 4.1),
        alt="Schematic density profile across a flat liquid–vapor interface with the incident and outgoing mass fluxes at the vapor boundary.",
    )
    s.textbox(
        "Maximum fluxes into and from vacuum: reflections inside the interface are ignored; α_{e} and α_{c} bridge them to measured fluxes",
        box=(0.4, 5.15, 4.4, 1.45), size=18, color=GREY,
    )
    label(s, "Maxwellian distribution at the vapor boundary", box=(5.0, 0.82, 7.9, 0.42), size=18)
    s.equation(EQ_F, box=(5.0, 1.24, 7.9, 1.15), size=22)
    label(s, "Outgoing and incident fluxes", box=(5.0, 2.42, 7.9, 0.42), size=18)
    s.equation(EQ_OUT, box=(5.0, 2.84, 7.9, 1.05), size=22)
    s.equation(EQ_INC, box=(5.0, 3.9, 7.9, 1.05), size=22)
    label(s, "Hertz–Knudsen net flux", box=(5.0, 5.0, 7.9, 0.42), size=18)
    s.equation(EQ_NET, box=(5.0, 5.42, 7.9, 0.75), size=22)
    cite(s, "Hertz, 1882, Ann. Phys.; Knudsen, 1950")

    # 18 ── Schrage ─────────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Schrage's drift correction",
        notes="""
Under net evaporation or condensation, the vapor molecules arriving at the interface carry a nonzero mean velocity, the macroscopic drift velocity v sub R. Schrage represents them with a shifted Maxwellian. This changes only the incident, condensing term: it gains the factor Gamma of a, where a is the drift velocity over the mean thermal velocity of the vapor. The outgoing term is the same for HK and HKS, so the two differ only in the condensation flux.

For our condensing interface the drift velocity is negative, toward the liquid, from minus 0.1 meters per second at equilibrium to minus 19.4 at 18 nanowatts, and Gamma of a ranges from 1.00 to 1.15.

Both relations are built on the velocity distribution at the boundaries, and MD gives it directly. At 15 nanowatts the vapor-boundary atoms show an apparent bulk, macroscopic velocity toward the liquid, the drift velocity. The liquid-boundary atoms carry the same mass flow rate, but because of the high density their net macroscopic velocity is negligible. The vapor-boundary distribution is described by the shifted Maxwellian, which supports Schrage's adjustment of the Hertz–Knudsen model.
""",
    )
    label(s, "Shifted Maxwellian with the drift velocity", box=(0.4, 0.82, 7.3, 0.42), size=18)
    s.equation(EQ_FD, box=(0.4, 1.24, 7.3, 1.42), size=20)
    label(s, "Incident (condensing) flux", box=(0.4, 2.7, 7.3, 0.42), size=18)
    s.equation(EQ_INC_S, box=(0.4, 3.12, 7.3, 0.98), size=20)
    s.equation(EQ_A, box=(0.4, 4.1, 7.3, 0.85), size=20)
    label(s, "Hertz–Knudsen–Schrage net flux", box=(0.4, 4.98, 7.3, 0.42), size=18)
    s.equation(HKS_NET, box=(0.4, 5.4, 7.3, 0.98), size=20)
    label(s, "MD: velocity distributions at 15 nW", box=(7.95, 0.82, 5.0, 0.42), size=18)
    s.figure(
        FIG / "Fig5_ValidationOfSchrage.png", box=(7.95, 1.3, 5.0, 2.75),
        alt="Normalized velocity distributions of argon atoms at the liquid boundary (blue circles) and the vapor boundary (red squares) at 15 nW.",
    )
    caption(s, "Liquid boundary (blue): negligible net velocity. Vapor boundary (red): drift toward the liquid, following the shifted Maxwellian", box=(7.95, 4.1, 5.0, 0.95))
    bullets(s, [
        "Only the condensing term changes; the outgoing term is the same as in HK",
    ], box=(7.95, 5.25, 5.0, 1.1), size=18)
    cite(s, "Schrage, 1953")

    # 19a ── Equilibrium state and boundaries ───────────────────────────────
    # Moved here from system.py (author's request, 2026-12-01): it defines the liquid and vapor
    # boundaries that atom tracking, the next slide, counts crossings of.
    s = deck.slide(
        "Title Only",
        title="Equilibrium state and interface boundaries",
        notes="""
Atom tracking, on the next slide, counts crossings of two boundaries of the finite interface, so first how those boundaries are found.

At equilibrium, at 110 K, flat interfaces form at both ends of the channel, far from the walls, and the saturation vapor density is 49.44 plus or minus 0.33 kilograms per cubic meter, from the bulk vapor plateau on the left.

The interface is bounded by a liquid boundary and a vapor boundary found from the density profile. In the NEMD cases the bulk densities change at a constant rate because of the temperature gradients. The liquid boundary is where the density first deviates from the linear fit of the bulk liquid by more than 15 kilograms per cubic meter, about 1.2 percent of the equilibrium liquid density, shown on the right for 15 nW. The vapor boundary is placed 35 angstroms beyond it, the distance at which the equilibrium vapor density departs from saturation by 1.2 percent. The same 35 angstroms is used for every case.
""",
    )
    bullets(s, [
        "Saturation vapor density at 110 K: ρ_{v}^{sat} = 49.44 ± 0.33 kg/m^{3}",
        "Liquid boundary x_{l}: deviation above 15 kg/m^{3} (about 1.2 %) from the linear fit of the bulk liquid density",
        "Vapor boundary x_{v} = x_{l} + 35 Å, where the EMD vapor density departs from saturation by 1.2 %",
    ], box=(0.5, 0.9, 12.3, 2.15), size=20)
    s.figure(
        FIG / "density_profile_saturation.png", box=(0.5, 3.1, 6.4, 3.0),
        alt="Time-averaged equilibrium density profile along the channel, with the saturation liquid and vapor densities marked by dashed lines.",
    )
    caption(s, "Equilibrium density profile and saturation densities", box=(0.5, 6.12, 6.4, 0.4))
    s.figure(
        FIG / "boundary_detection_method_4.png", box=(7.3, 3.1, 5.5, 3.0),
        alt="Density profile at the condensing interface for the 15 nW case, with the liquid and vapor boundaries as dashed lines and an inset showing the linear fit to the bulk liquid density used to find the liquid boundary.",
    )
    caption(s, "Boundary identification, 15 nW H/C rate", box=(7.3, 6.12, 5.5, 0.4))

    # 19 ── Atom tracking ───────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Atom tracking: evaporation, condensation, reflection",
        notes="""
Atom tracking follows each atom through the finite interface, between the liquid boundary and the vapor boundary, and classifies its passage by the boundaries it enters and leaves: an atom entering from the vapor and leaving into the liquid condenses, one going from the liquid to the vapor evaporates, and one entering and leaving through the vapor boundary is reflected.

Counting these events over the sampling time gives the flow rates of each mode. The measured coefficients are then fractions of counted events: the condensation coefficient is the share of incident atoms that condense, and the evaporation coefficient is the share of outgoing atoms that come from evaporation rather than reflection. No coefficient is prescribed or fitted.
""",
    )
    s.figure(
        FIG / "MicroscopicMotion.png", box=(0.6, 0.85, 12.1, 3.3),
        alt="Schematic of three microscopic transport modes at the finite interface: (a) condensation, (b) reflection and (c) evaporation, with the liquid and vapor boundaries as dashed lines and the density profile as a black line.",
    )
    caption(s, "(a) condensation, (b) reflection, (c) evaporation between the liquid (left) and vapor (right) boundaries", box=(0.6, 4.15, 12.1, 0.4))
    label(s, "Flow rates from counted events over the sampling time, and the measured coefficients", box=(0.6, 4.65, 12.1, 0.45), size=18)
    s.equation(EQ_ALPHA, box=(0.9, 5.15, 11.5, 1.1), size=22)

    # 20 ── From events to flow rates ───────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="From molecular events to flow rates",
        notes="""
At steady state there is no accumulation of mass in the interface, so the flows across the vapor boundary close. The incident flow rate is condensation plus reflection, the outgoing flow rate is evaporation plus reflection, and the net condensation rate is incident minus outgoing, which equals condensation minus evaporation.

The right panel shows how long the events take at 15 nanowatts. The dashed line marks t sub 0.99, the time within which 99 percent of all condensation and evaporation events are completed. If the sampling duration exceeds this time scale, atom tracking measures the coefficients and flow rates accurately; our sampling window is 20 nanoseconds.
""",
    )
    s.figure(
        FIG / "MacroscopicSchematic3.png", box=(0.4, 0.95, 5.4, 4.0),
        alt="Schematic of the macroscopic mass flow rates across the vapor boundary: evaporation, condensation and reflection, with the outgoing flow the sum of evaporation and reflection and the incident flow the sum of condensation and reflection.",
    )
    caption(s, "Macroscopic flows across the vapor boundary", box=(0.4, 4.95, 5.4, 0.4))
    s.figure(
        FIG / "Results_probabilisticPositionofAtoms_v3.png", box=(6.1, 0.95, 6.8, 3.4),
        alt="Probability density of condensation, evaporation and reflection event durations in picoseconds at 15 nW, with a dashed line where the cumulative probability reaches 0.99.",
    )
    caption(s, "Event durations at 15 nW; dashed line: t_{0.99}", box=(6.1, 4.35, 6.8, 0.4))
    s.equation(EQ_FLOWS, box=(6.1, 4.85, 6.8, 0.6), size=20)
    s.equation(EQ_NETFLOW, box=(6.1, 5.5, 6.8, 0.6), size=20)
    s.textbox(
        "99 % of condensation and evaporation events finish within t_{0.99}; the 20 ns sampling exceeds it",
        box=(0.4, 5.5, 5.5, 0.95), size=18, color=GREY,
    )

    # 21 ── HK vs HKS ───────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="HKS captures the condensation flux; HK deviates",
        notes="""
These are the incident and outgoing flow rates from the two relations against the atom-tracking measurements, from the table in Chapter 3. On the left, the incident, condensing flow: the HKS relation is highly accurate. The HK relation is generally less accurate under non-equilibrium conditions, though it still gives reasonably close predictions in the cases nearer equilibrium. On the right, the outgoing, evaporating flow, which HK and HKS share: the measured rates agree well with the prediction, which remains accurate with slight mismatches even under the large temperature discontinuities.

(If asked: at 3 nW HK is closer than HKS, about −1.5 % vs. +4.2 %; at 9 nW the predicted outgoing rate is about 9.5 % below the measured one. See issue 001.)
""",
    )
    flow_chart(s, (0.4, 0.85, 6.3, 4.1), "Incident (condensing) flow rate", [
        ("HK", J_INC_HK, RED), ("HKS", J_INC_HKS, BLUE), ("Atom tracking", J_INC_AT, INK),
    ], axis=(0, 2600), major_unit=500)
    flow_chart(s, (6.65, 0.85, 6.3, 4.1), "Outgoing (evaporating) flow rate", [
        ("HK and HKS", J_OUT_HKS, BLUE), ("Atom tracking", J_OUT_AT, INK),
    ], axis=(0, 2000), major_unit=500)
    bullets(s, [
        "Incident flow: HKS is highly accurate; HK is less accurate away from equilibrium, reasonably close near it",
        "Outgoing flow: the shared HK/HKS expression agrees well with atom tracking, with slight mismatches",
    ], box=(0.5, 5.05, 12.3, 1.3), size=18)
    cite(s, "Central values from the Chapter 3 flow-rate table; 0 nW is the equilibrium case.", top=6.5)

    # 22 ── Coefficients ────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Evaporation and condensation coefficients differ",
        notes="""
Panel (a) shows the coefficients measured by atom tracking. At thermal equilibrium the evaporation and condensation coefficients are equal, both approximately 0.47. As the heating/cooling rate increases, the evaporation coefficient first drops, diverging from the condensation coefficient, then stabilizes and increases modestly; the condensation coefficient stays mostly stable with a slight upward trend. Over all cases the condensation coefficient ranges from 0.47 to 0.55 and the evaporation coefficient from 0.35 to 0.47, consistently lower.

Panel (c) shows what happens with a single coefficient: HK gives values that exceed unity, which is physically unrealistic, since the surface would absorb more atoms than are incident on it, while HKS gives values between 0.70 and 0.75. A single-coefficient closure is inadequate away from thermal equilibrium.
""",
    )
    bullets(s, [
        "At equilibrium α̃_{e} and α̃_{c} are equal, approximately 0.47",
        "α̃_{c}: 0.47 to 0.55, mostly stable with a slight upward trend",
        "α̃_{e}: 0.35 to 0.47, consistently lower; it first drops, then stabilizes and rises modestly",
        "A single coefficient: above 1 from HK (non-physical), 0.70 to 0.75 from HKS",
        "**A single-coefficient closure is inadequate away from equilibrium**",
    ], box=(0.5, 0.95, 6.7, 5.6), size=20)
    s.figure(
        FIG / "Results_AccommodationCoefficients_5th.png", box=(7.35, 0.85, 5.6, 5.8),
        alt="(a) Evaporation and condensation coefficients measured by atom tracking against heating/cooling rate; (b) coefficients from the kinetic-theory relations; (c) single coefficients from HK and HKS, with a red dashed line at the physical limit of 1.",
    )
    cite(s, "Unequal coefficients in NEMD: Meland et al., 2004, Phys. Fluids; Zhou & Li, 2022, AIP Adv.")
