"""Standalone backup slide: why the phase-change-driven nanopump is steady and its interface stationary.

    make DECK=backup_nanopump_steady          (from deck/)

One Q&A backup slide as a file of its own.
Built for tasks/task012-nanopump-steady-state-backup, whose README lists every source. The interface
positions in the figure are measured from the stored runs for this task and are not in the dissertation;
the mass fluxes and the net flow rate are the dissertation's. The movie is movies/README.md's md-evap-closeup.

The defense deck calls the same slide functions (defense_parts/backup.py), so edit a slide only here.
"""

from deckbuild.paths import BUILD
from deckbuild.slides import Deck

from .defense_parts.common import BLUE, FIG, LIGHT_BLUE, LIGHT_RED, MEDIA, RED, arrow, caption, cite

VAPOR = "B85C12"  # the movie's vapor orange, darkened for text

NOTES = """
Short answer: it is a closed loop that regulates itself. Steady means that the fluxes and the profiles do not change in time. Stationary means that the interfaces do not move. The pump is both, but it is not in equilibrium: heat and mass flow through it all the time.

The movie is the evaporating meniscus at 15 nanowatts, right after data acquisition ended. (Click to play.) Atoms leave the liquid all the time, but the meniscus stays where it is, because liquid arrives from the right as fast as it evaporates. The movie covers only 286 picoseconds, so the proof over 20 nanoseconds is the plot, panel (a).

Why it is steady. I add heat at one wall section and remove the same amount at the other, so there is no net heating. The box is closed and periodic: the number of argon atoms is fixed, and what evaporates on one side travels through the vapor, condenses on the other side and flows back through the channel. I do not insert, delete or relocate atoms, and I do not move the frame.

Why it is stationary. The meniscus regulates itself. If evaporation is faster than the return flow, the meniscus loses liquid, so it curves more or recedes into the channel until the two rates match. If evaporation is slower, it moves back out. So its position is a result of the simulation, not something I impose. The condensing interface follows: the amount of liquid is fixed, so when the meniscus recedes, the flat interface moves outward, and when the meniscus stops, it stops too. The hydrophilic walls hold the liquid in the channel.

Panel (a), the evidence. Most of the motion is over after 15 to 20 nanoseconds; from then to 50 nanoseconds the interfaces still creep by about 1 nanometer. I sample from 50 to 70 nanoseconds, the grey band. The net flow rate is 590.75 atoms per nanosecond, so in those 20 nanoseconds about 11,800 atoms go around the loop, as many as 49 percent of the liquid. If nothing flowed back, the condensing interface would advance by 16 nanometers and the meniscus would recede by 19. Instead, they fluctuate by 0.3 nanometers, one standard deviation.

Why the mass flux levels off, panels (b) and (c). Up to 9 nanowatts the meniscus is pinned at the channel entrance, and more heat gives more evaporation. From 12 nanowatts it has receded, and on the channel axis it lies past the end of the heated wall. Two things then limit evaporation. The vapor has to escape from deeper in a narrow channel, so fewer molecules get out. And the heated wall is covered only by a thin adsorbed layer, which does evaporate but limits the total. So more heat pushes the meniscus deeper instead of driving more mass. At steady state the same mass flow passes every part of the loop, so this limit at the evaporator also sets the mass flux at the condensing interface. The extra heat goes into temperature: from 9 to 18 nanowatts the heat rate through the vapor roughly doubles and the temperature jump grows from 7.0 to 34.1 K, while the net flow rate goes from 621 to 584 atoms per nanosecond.

What is from the dissertation: the closed setup with equal heating and cooling, the net flow rate, the mass fluxes in panel (b), the pinned and receded regimes, and the two reasons for the plateau (Chapter 3, citing Lu et al. 2015 and Ozsipahi et al. 2022). What is not: the interface positions in panels (a) and (c), the 16 and 19 nanometers and the percentage. I measured them later from the same stored runs.

If asked how I know that the return flow exists: I measured it at 15 nanowatts. The net flow through the liquid in the channel is 596 plus or minus 76 atoms per nanosecond, and through the vapor 603 plus or minus 10 (standard errors), in the same direction around the loop. (Measured for this slide.)

If asked what drives the liquid back: Akkus and Beskok (2019) showed two mechanisms, the capillary pressure of the curved meniscus and, when the channel is too narrow for a meniscus, a liquid density gradient from the condenser to the evaporator. I did not separate the two in my channel.

If asked whether it holds at the other rates: at all ten rates the positions fluctuate by at most 0.5 nanometers, and the mean of the last 5 nanoseconds differs from that of the first 5 by at most 0.8 nanometers, at 3 nanowatts, where both interfaces shifted together. So it is statistically stationary, not frozen. (Measured for this slide.)

If asked about the heated wall, which still seems to rise at 15 nanowatts in the appendix: during sampling it does not keep rising. It averages 180 K and fluctuates by about 5 K, together with the meniscus: when the meniscus is deeper, the wall is hotter. The correlation is 0.8. That is the self-regulation at work. (Measured for this slide.)

If asked about energy conservation: in 20 nanoseconds 15 nanowatts carry about 1,870 electronvolts through the system, and its total energy stays constant within 0.15 electronvolts. The heat is added and removed with the LAMMPS command fix ehex, and no thermostat acts on the argon. (From the run input and log, not in the dissertation.)

If asked how others keep an interface stationary: Heinen et al. (2019) describe the conventional way, which removes particles that reach the far vapor and inserts them back into the liquid; their own method feeds liquid from a moving reservoir. Ozsipahi et al. (2022) point out that deleting the evaporating atoms gives higher mass flow rates than expected. The nanopump needs neither.
"""


def steady_slide(deck):
    s = deck.slide("Title Only", title="Steady and stationary: a self-regulating closed loop", notes=NOTES)

    # Left: the movie, and the two flows it shows.
    x, w = 0.4, 6.3
    top, height = 1.0, 6.3 * 788 / 1968
    s.movie(
        MEDIA / "md-evap-closeup.mp4", box=(x, top, w, height),
        alt="Close-up molecular dynamics movie of the evaporating meniscus at the 15 nW heating/cooling rate: vapor argon atoms (orange) on the left, the heated platinum walls (red) at top and bottom, and the liquid argon (blue) on the right. Atoms leave the curved liquid surface while the surface stays in place.",
    )
    y = top + height + 0.22
    for left, width, text, colour in ((0.07, 2.45, "**Vapor to the condenser**", VAPOR), (3.0, 2.85, "**Liquid from the condenser**", BLUE)):
        arrow(s, (x + left + 0.5, y), (x + left, y), colour)
        s.caption(text, box=(x + left + 0.5, y - 0.19, width, 0.38), size=14, color=colour)
    caption(s, "Evaporating meniscus, 15 nW H/C rate, 286 ps. Click to play.", box=(x, y + 0.15, w, 0.36))

    # Right: the evidence.
    s.figure(
        FIG / "bk_nanopump_steady.pdf", box=(6.8, 0.88, 6.2, 3.3),
        alt="(a) Positions of the condensing interface and the evaporating meniscus at 15 nW against time: both move for about 15 to 20 ns after heating starts and then stay constant up to 70 ns. (b) Mass flux against heating/cooling rate: it rises up to 9 nW and is nearly constant from 12 to 18 nW. (c) Depth of the meniscus in the channel: near the entrance up to 9 nW and past the end of the heated wall from 12 nW.",
    )

    # Below: one statement each.
    card_w, gap, card_top, card_h = 4.08, 0.13, 4.25, 1.92
    cards = [
        ("Steady: a closed loop", "Heat in equals heat out, and no atoms are added or removed: what evaporates condenses and flows back.", LIGHT_BLUE, BLUE),
        ("Stationary: self-regulation", "If evaporation outruns the return flow, the meniscus recedes until they match. Its position is a result, not an input.", LIGHT_BLUE, BLUE),
        ("Receded: the flux levels off", "Vapor escapes less easily from deeper in, and an adsorbed layer limits evaporation. Extra heat raises *T*, not *J*_{m}.", LIGHT_RED, RED),
    ]
    for i, (heading, body, fill, colour) in enumerate(cards):
        card = s.card((x + i * (card_w + gap), card_top, card_w, card_h), heading, body, fill=fill, heading_color=colour, heading_size=20, body_size=18)
        frame = card.text_frame
        frame.margin_left = frame.margin_right = 150000
        frame.margin_top = frame.margin_bottom = 90000
    s.textbox(
        "**At 15 nW, 49 % of the liquid circulates in 20 ns, yet both interfaces fluctuate by only 0.3 nm**",
        box=(x, 6.2, 12.5, 0.42), size=18, color=BLUE, align="center",
    )
    cite(
        s,
        "Nanopump: Akkus & Beskok, 2019, Microfluid. Nanofluid. · Self-regulation, plateau: Lu et al., 2015, Langmuir; Ozsipahi et al., 2022, Int. Commun. Heat Mass Transf. · (a), (c): new analysis of the stored runs; (b): Chapter 4",
        top=6.68, height=0.5,
    )
    return s


def build():
    deck = Deck(title="Backup: why the nanopump is steady and stationary", author="Ahmet Ata Ersoy")
    steady_slide(deck)
    return deck


def main():
    target = BUILD / "backup-nanopump-steady.pptx"
    build().save(target)
    print(f"Built {target}")


if __name__ == "__main__":
    main()
