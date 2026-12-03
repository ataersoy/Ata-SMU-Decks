"""Standalone backup slide: the fits that set the LEB model's interface center and width.

    make DECK=backup_leb_geometry          (from deck/)

One Q&A backup slide as a file of its own.
Built for tasks/task014-leb-geometry-calibration, whose README lists every source. The slide and its
notes follow Appendix A, "Interface Center and Width Constraints"; the points in panel (c) are the
case-by-case fits whose averages the appendix reports.

The defense deck calls the same slide functions (defense_parts/backup.py), so edit a slide only here.
"""

from deckbuild.paths import BUILD
from deckbuild.slides import Deck

from .defense_parts.common import BLUE, FIG, GREY, LIGHT_BLUE, LIGHT_RED, RED, cite

NOTES = """
Short answer: the interface center and width come from fits to the MD profiles, in two steps, and then one set of values is held in all ten cases.

Step 1, free fits, panels (a) and (b). In the seven thermally non-equilibrium cases, 12 to 18 nanowatts, I fitted the center and the width of the enthalpy profile and of the temperature profile independently. The liquid and vapor profiles were fitted first in their bulk windows and held. Nothing linked the two fields in this step.

Panel (a), the centers. In every case the temperature center lies on the vapor side of the enthalpy center. The enthalpy center is between 14.96 and 16.91 angstroms from the liquid boundary, and the temperature center between 20.72 and 22.93. Their mean separation is 6 angstroms, and I adopted that as the offset delta.

Panel (b), the widths. The two widths are of comparable magnitude, and the temperature width is the less precisely determined: its error bars are larger and it scatters more from case to case. So I adopted one common width, which reduces the number of fitted parameters. This is a modeling choice. It is not evidence that the two interfaces have identical shapes.

Step 2, panel (c). With the 6 angstrom offset and the common width imposed, I fitted the enthalpy center and width again, case by case from 12 to 18 nanowatts, and averaged them. The averages are 15.80 angstroms for the center and 7.99 angstroms for the width. The temperature center is then 21.80 angstroms.

Why the geometry comes from enthalpy. In the near-equilibrium cases, 3, 6 and 9 nanowatts, the temperature is nearly uniform, so it does not locate an interface center, but the enthalpy profile still does. Enthalpy also carries the latent heat across the interface and enters the conductive heat flux directly through the energy balance.

If asked how much the cases differ: in step 2 the center ranges from 15.06 to 16.88 angstroms and the width from 7.55 to 8.30. In step 1 the separation of the centers ranges from 4.20 to 7.46 angstroms, with a mean of 6.08 before rounding, and the temperature width from 6.46 to 9.74. (These per-case values are the plotted points; the appendix text gives the ranges of the centers and the averages.)

If asked whether the width is the thickness of the interface: no. The width w is the parameter of the tanh switch function. It differs from the interval between the liquid and vapor boundaries, which comes from the density.

If asked how well the profiles fit with the shared values: in the thermally non-equilibrium cases the root mean square error is 1.08 to 1.88 kilojoules per kilogram for enthalpy and 0.80 to 2.60 kelvin for temperature, over minus 20 to 300 angstroms.
"""


def geometry_slide(deck):
    s = deck.slide("Title Only", title="How the interface center and width were set", notes=NOTES)
    s.figure(
        FIG / "bk_leb_geometry.pdf", box=(0.4, 0.85, 12.5, 3.7),
        alt="Interface parameters fitted to the MD profiles at heating/cooling rates of 12 to 18 nW. (a) Free-fit centers: the temperature center lies between 20.7 and 22.9 Å and the enthalpy center between 15.0 and 16.9 Å, with a mean separation of 6 Å. (b) Free-fit widths: the enthalpy width stays near 8 Å, the temperature width scatters between 6.5 and 9.7 Å with larger error bars. (c) Enthalpy center and width refitted with the constraints imposed, with averages of 15.80 Å and 7.99 Å.",
    )
    x, card_w, gap, top, height = 0.4, 4.08, 0.13, 4.65, 1.5
    cards = [
        ("x_{0}^{T} = x_{0}^{h} + 6 Å", "In all seven cases, x_{0}^{T} lies closer to the vapor than x_{0}^{h}.", LIGHT_RED, RED),
        ("w^{T} = w^{h}", "Comparable, but w^{T} is less precise: one shared width.", LIGHT_RED, RED),
        ("x_{0}^{h} = 15.80 Å, w^{h} = 7.99 Å", "Averages of the seven fits, then held in all ten cases.", LIGHT_BLUE, BLUE),
    ]
    for i, (heading, body, fill, colour) in enumerate(cards):
        card = s.card((x + i * (card_w + gap), top, card_w, height), heading, body, fill=fill, heading_color=colour, heading_size=20, body_size=18)
        frame = card.text_frame
        frame.margin_left = frame.margin_right = 150000
        frame.margin_top = frame.margin_bottom = 80000
    s.textbox(
        "Near equilibrium, only the enthalpy profile locates a center: **the shared values come from h**",
        box=(0.4, 6.22, 12.5, 0.42), size=18, color=GREY, align="center",
    )
    cite(s, "Centers measured from x_{l}; error bars: standard error of each fit. Appendix A; (c): the fits behind its averages", top=6.75)
    return s


def build():
    deck = Deck(title="Backup: how the LEB interface center and width were set", author="Ahmet Ata Ersoy")
    geometry_slide(deck)
    return deck


def main():
    target = BUILD / "backup-leb-geometry.pptx"
    build().save(target)
    print(f"Built {target}")


if __name__ == "__main__":
    main()
