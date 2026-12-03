"""Standalone backup slides: how well transition state theory captures the atom-tracking coefficient.

    make DECK=backup_tst          (from deck/)

Four Q&A backup slides (the two systems, then argon, water and the field effect) as a file of their own. Built for tasks/task005-backup-tst-atom-tracking.

This work is NOT in the dissertation. Every slide says so. The numbers come unchanged from:
- argon: AliLAB/Paper2/transition_state_theory_comparison_with_errors.csv (one row per run,
  as plotted by tasks/task005-backup-tst-atom-tracking/plot_argon_tst.py);
- water: AliLAB/Project_4/DataProcessing/Figure_Generation/mass_accommodation_coef/
  (alpha_comparison.csv and README.md, 2026-09-08).
Atom tracking is the ground truth; TST is the prediction under test.

The defense deck calls the same slide functions (defense_parts/backup.py), so edit a slide only here.
"""

import json

from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches

from deckbuild.paths import BUILD
from deckbuild.slides import Deck

from .defense_parts.common import BLUE, FIG, INK, RED, bullets, caption, cite, label, table

TAG = "Beyond the dissertation · unpublished work"

EQ_TST = r"\alpha_c^{TST} = (1-A)\,\exp\left[-\frac{A}{2(1-A)}\right]"
EQ_A = r"A = \left(\frac{\rho_v}{\rho_l}\right)^{1/3}"


def tag(s):
    """The beyond-the-dissertation marker under the title."""
    return s.textbox(f"*{TAG}*", box=(0.6, 0.98, 7.0, 0.36), size=14, color=RED, name="Caption tag")


def scale_bar(s, left, top, length, text):
    """A thin black bar with its length written under it."""
    bar = s.slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(length), Inches(0.05))
    bar.name = "Scale bar"
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor.from_string(INK)
    bar.line.fill.background()
    return s.caption(text, box=(left - 0.3, top + 0.07, length + 0.6, 0.35), size=14, align="center")


def systems_slide(deck):
    """B0: rendered stills of the two film systems (movies/render_films.py)."""
    argon = json.loads((FIG / "bk_argon_film.json").read_text())
    water = json.loads((FIG / "bk_water_film.json").read_text())
    s = deck.slide(
        "Title Only",
        title="Argon and water films behind the TST comparison",
        notes=f"""
These are the two systems behind the comparisons that follow, both beyond the dissertation. Each is a solid wall in the middle of a tall periodic box, with a liquid film on each side and its vapor out to the periodic boundary. The pictures show a 30 nanometre window around the wall; the boxes are 94.1 and 54.3 nanometres long, so most of the vapor is out of the frame. Liquid is blue, vapor orange and the wall grey; liquid means a molecule in one of the two large clusters, vapor everything else.

Panel (a) is argon on platinum at 100 kelvin: 4,180 argon atoms and 2,178 platinum atoms, argon–argon and argon–platinum Lennard-Jones with sigma 3.405 angstrom for argon, and an EAM potential for platinum. The picture is the last stored frame, at {argon['time_ps'] / 1000:g} nanoseconds.

Panel (b) is SPC/E water on a Stillinger–Weber silicon wall at 450 kelvin without a field: 3,868 water molecules and 1,666 silicon atoms, with SHAKE-constrained water and PPPM long-range electrostatics. The picture is at {water['time_ps'] / 1000:g} nanoseconds. In the runs with a field, 0.075 to 0.150 volts per angstrom is applied along the film normal.

These are the closed-system runs from which the TST densities come. The atom-tracking coefficients for water come from open-system continuations of the same runs.
""",
    )
    tag(s)
    left, width = 0.67, 12.0
    s.textbox("**(a)** Argon on platinum, 100 K: 4,180 Ar, 2,178 Pt", box=(left, 1.38, width, 0.4), size=18)
    a_height = width * argon["size_px"][1] / argon["size_px"][0]
    s.figure(
        FIG / "bk_argon_film.png",
        box=(left, 1.8, width, a_height),
        alt="Rendered side view of the argon system at 100 K: a grey platinum wall in the middle, a blue liquid argon film on each side, and scattered orange vapor atoms beyond both films.",
    )
    b_top = 1.8 + a_height + 0.12
    s.textbox("**(b)** SPC/E water on silicon, 450 K, no field: 3,868 molecules, 1,666 Si", box=(left, b_top, width, 0.4), size=18)
    b_height = width * water["size_px"][1] / water["size_px"][0]
    s.figure(
        FIG / "bk_water_film.png",
        box=(left, b_top + 0.42, width, b_height),
        alt="Rendered side view of the water system at 450 K without a field: a grey silicon wall in the middle, a blue liquid water film on each side drawn as oxygen and lighter hydrogen atoms, and a few orange vapor molecules beyond both films.",
    )
    # 5 nm at the stills' scale: the strip spans size_px[0] / px_per_A Å over `width` inches.
    span_A = argon["size_px"][0] / argon["px_per_A"]
    bar_top = b_top + 0.42 + b_height + 0.18
    scale_bar(s, left + width - 2.4, bar_top, width * 50.0 / span_A, "5 nm")
    caption(s, "Liquid blue · vapor orange · wall grey; a 30 nm window around the wall of each box",
            box=(left, bar_top - 0.05, width - 3.0, 0.4), size=14, align="left")
    return s


def argon_slide(deck):
    """B1: argon, the coefficient against temperature."""
    s = deck.slide(
        "Title Only",
        title="Argon: TST matches atom tracking from 100 to 115 K",
        notes="""
This is work beyond the dissertation: argon on platinum simulations at 80 to 115 kelvin, analysed with the same atom-tracking idea. Atom tracking is the reference here: it counts the condensation coefficient as the fraction of arriving vapor atoms that condense, and the evaporation coefficient from the outgoing events. Transition state theory, in the form of Nagayama and Tsuruta, predicts the condensation coefficient from the vapor-to-liquid density ratio alone, through the parameter A.

The red line uses the densities measured in our simulations; the teal line uses NIST densities. With the simulation densities, TST falls within the atom-tracking error bars from 100 to 115 kelvin. At 80 and 85 kelvin it is 0.08 to 0.10 below atom tracking. The two counted coefficients agree with each other at every temperature: the mean difference between alpha c and alpha e is 0.0046.

Caveats: these are not the nanochannel simulations of the dissertation. The comparison table has no 110 K row and no NIST value at 80 K. Values are from AliLAB/Paper2, transition_state_theory_comparison_with_errors.csv; there is no written report for this set.
""",
    )
    tag(s)
    s.figure(
        FIG / "bk_argon_tst_vs_at.pdf",
        box=(0.45, 1.4, 6.7, 5.2),
        alt="Argon accommodation coefficient against temperature, 80 to 115 K. Atom-tracking condensation and evaporation coefficients with error bars fall from about 0.88 to 0.49. TST with simulation densities runs below them at 80 to 95 K and through their error bars from 100 to 115 K; TST with NIST densities lies above it.",
    )
    label(s, "Transition state theory", box=(7.5, 1.4, 5.3, 0.45))
    s.equation(EQ_TST, box=(7.5, 1.83, 5.3, 0.95), size=22)
    s.equation(EQ_A, box=(7.5, 2.8, 5.3, 1.0), size=22)
    bullets(s, [
        "TST predicts α_{c} from ρ_{v}/ρ_{l} alone",
        "100–115 K: within the atom-tracking error bars",
        "80–85 K: TST is 0.08–0.10 too low",
        "Counted α_{c} ≈ α_{e}: mean difference 0.0046",
    ], box=(7.5, 3.85, 5.3, 2.8), size=20)
    cite(s, "TST: Nagayama & Tsuruta, 2003, J. Chem. Phys. · Argon–platinum simulations, 80–115 K (not the dissertation's nanochannel)")
    return s


def water_slide(deck):
    """B2: water, atom tracking against TST."""
    s = deck.slide(
        "Title Only",
        title="Water: TST follows atom tracking from 400 to 500 K",
        notes="""
Also beyond the dissertation, and in preparation as a separate paper: 19 SPC/E water films between 350 and 500 kelvin, with applied electric fields up to 0.150 volts per angstrom. The condensation coefficient is obtained two independent ways that share only the density profile: TST from the density ratio, and atom tracking as condensed over condensed plus reflected molecules, with a Wilson 95 percent interval.

Over the 14 resolved conditions, at and above 400 kelvin, the correlation is 0.969. TST sits below atom tracking by 0.037 on average, and 11 of the 14 points lie above the 1:1 line; the root-mean-square difference is 0.052 and the largest is 0.103, at 400 kelvin and 0.075 volts per angstrom.

The offset is systematic, not noise. The project's own reading is that the 35 angstrom tracking slab is wider than the real interface, about 8 to 10 angstrom, so a molecule has longer to thermalize before it is counted as absorbed; this has not been tested by changing the slab width. The 350 kelvin points are grey because they are not a measurement: only 0 to 11 reflections occur in 9 nanoseconds.
""",
    )
    tag(s)
    s.figure(
        FIG / "bk_water_alpha_parity.pdf",
        box=(0.6, 1.4, 5.5, 4.85),
        alt="Parity plot of the atom-tracking condensation coefficient against the TST value for 19 water conditions, coloured by temperature from 350 to 500 K, with a 1:1 line and a band of plus or minus 0.05. Most points lie inside the band, slightly above the line; 350 K points are grey.",
    )
    caption(s, "Atom tracking against TST; band ±0.05 about 1:1", box=(0.6, 6.25, 5.5, 0.4), size=14)
    bullets(s, [
        "19 SPC/E water films, 350–500 K, fields up to 0.150 V/Å",
        "14 resolved conditions (T ≥ 400 K): r = 0.969",
        "TST is below atom tracking by 0.037 on average; 11 of 14 points lie above 1:1",
        "RMS difference 0.052; largest 0.103 (400 K, 0.075 V/Å)",
        "350 K (grey): 0–11 reflections in 9 ns, too few to measure",
    ], box=(6.6, 1.5, 6.2, 5.0), size=20)
    cite(s, "TST: Nagayama & Tsuruta, 2003, J. Chem. Phys. · Event classifier after Tsuruta & Nagayama, 2004; Meland et al., 2004")
    return s


def field_slide(deck):
    """B3: water, the effect of an electric field."""
    s = deck.slide(
        "Title Only",
        title="An electric field lowers α more than TST predicts",
        notes="""
The same water data, now as a function of the applied field. Solid lines are TST, dashed lines atom tracking, one colour per substrate temperature. Both coefficients fall with temperature and with field.

The table gives the coefficient at the strongest field of each isotherm divided by its zero-field value. TST predicts the direction of the change, but atom tracking drops further at every temperature: at 450 kelvin, for example, 0.908 from TST against 0.781 from atom tracking. TST sees the field only through the density ratio, so this says the field changes the interface in a way the density ratio does not capture.

That last sentence is my reading, not a tested result. The grid is ragged: only 350 kelvin reaches 0.150 volts per angstrom, and 475 and 500 kelvin stop at 0.100. The 350 kelvin row is left out of the table because it is not resolved.
""",
    )
    tag(s)
    s.figure(
        FIG / "bk_water_alpha_vs_E.pdf",
        box=(0.45, 1.4, 6.3, 5.25),
        alt="Condensation coefficient of water against electric field for five temperatures, 350 to 500 K. Solid lines with filled circles are TST, dashed lines with open squares are atom tracking. Both fall with field and temperature; atom tracking falls more steeply at the strongest fields.",
    )
    s.textbox("α(T, E_{max}) / α(T, 0) at the strongest field", box=(7.1, 1.45, 5.7, 0.45), size=20, color=BLUE)
    table(s, [
        ["T (K)", "E_{max} (V/Å)", "TST", "Atom tracking"],
        ["400", "0.125", "0.953", "0.931"],
        ["450", "0.125", "0.908", "0.781"],
        ["475", "0.100", "0.919", "0.854"],
        ["500", "0.100", "0.848", "0.754"],
    ], box=(7.1, 1.95, 5.7, 2.3), col_widths=[1.0, 1.6, 1.2, 1.9], size=18)
    bullets(s, [
        "Both coefficients fall with temperature and with field",
        "TST gets the direction; atom tracking drops further at every temperature",
        "TST sees the field only through ρ_{v}/ρ_{l}",
    ], box=(7.1, 4.45, 5.7, 2.2), size=20)
    cite(s, "TST: Nagayama & Tsuruta, 2003, J. Chem. Phys. · SPC/E water films under an applied electric field")
    return s


def build():
    deck = Deck(title="Backup: transition state theory and atom tracking", author="Ahmet Ata Ersoy")
    for slide in (systems_slide, argon_slide, water_slide, field_slide):
        slide(deck)
    return deck


def main():
    target = BUILD / "backup-tst.pptx"
    build().save(target)
    print(f"Built {target}")


if __name__ == "__main__":
    main()
