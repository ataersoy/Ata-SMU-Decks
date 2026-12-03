"""A starting point for a new deck: eight slides that use each kind of content once.

    cp decks/starter.py decks/my_talk.py      (from deck/; a name with underscores)
    make DECK=my_talk                         (builds, renders and checks build/my-talk.pptx)

Change the title and author in build(), then replace the slides and this docstring. The wording
on the slides explains how they are made. Not shown: a movie (s.movie(MEDIA / "clip.mp4", box=...,
alt=...); see defense_parts/system.py) and a linked index of backup slides (defense_parts/backup.py).
A long deck is easier to handle in parts, one module each; decks/defense.py shows how.
"""

import math
from pathlib import Path

from deckbuild.parts import BLUE, FIG, GREY, RED, arrow, bullets, caption, cite, divider, label, link, panel, table, xy_chart
from deckbuild.paths import BUILD
from deckbuild.slides import Deck

HEAT = r"\rho c_p \frac{\partial T}{\partial t} = \nabla\cdot\left(k\,\nabla T\right) + \dot{q}"
COOLING = r"\frac{T - T_\infty}{T_0 - T_\infty} = e^{-t/\tau}, \qquad \tau = \frac{\rho c_p V}{h A}"


def build():
    deck = Deck(title="Title of the talk", author="Name of the speaker")

    # 1 ── Title ────────────────────────────────────────────────────────────
    # White text on the photo reads only over the dark sky, so keep the lines short.
    s = deck.slide("1_Title Slide Full Image", notes="Who you are and what the talk is about, in two sentences.")
    s.title("Title of the talk", size=36)
    s.text(1, "Name of the speaker")
    s.text(10, ["Name of the event", "Month day, year"], space_after=0)

    # 2 ── Text and a figure ────────────────────────────────────────────────
    s = deck.slide(
        "Two Content",
        title="The title states the message of the slide",
        notes="Speaker notes hold what you say. Every slide needs them; the check reports a slide without notes.",
    )
    s.text(1, [
        "The text goes into the layout's own placeholder, so it takes the template's font, size and color",
        "Four short points fit at 22 pt",
        (1, "A sub-point is a pair: its level and its text"),
        "Inline markup: **bold**, *italic*, T_{L} and 10^{−9} m",
    ], size=22)
    left, top, width, height = s.box(10)
    s.remove(10)
    s.figure(
        FIG / "LiquidVaporSchematic_Akkus.png", box=(left + 0.3, top + 0.15, width - 0.6, 5.0),
        alt="Example figure: schematic density profile across a flat liquid–vapor interface, from the bulk liquid to the bulk vapor.",
    )
    caption(s, "A caption says what the figure shows", box=(left + 0.3, top + 5.2, width - 0.6, 0.4))

    # 3 ── Equations ────────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Equations are written in LaTeX",
        notes="PowerPoint shows these as native, editable equations. The render shows the LaTeX version of the same equation.",
    )
    label(s, "Heat equation", box=(0.7, 1.05, 11.9, 0.42))
    s.equation(HEAT, box=(0.7, 1.5, 11.9, 1.25), size=28)
    label(s, "Cooling of a body at uniform temperature", box=(0.7, 2.95, 11.9, 0.42))
    s.equation(COOLING, box=(0.7, 3.4, 11.9, 1.25), size=28)
    bullets(s, [
        "The box must be 15 % wider than the equation, because PowerPoint's math font runs wider",
        "The check reads every equation back and compares it with its LaTeX",
    ], box=(0.7, 4.95, 11.9, 1.4))

    # 4 ── Table ────────────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="A table has few columns and 18 pt text",
        notes="Walk through the rows that matter; do not read the table aloud.",
    )
    table(s, [
        ["Element", "Size", "Reported by the check"],
        ["Slide title", "32 pt, one line", "if it does not fit"],
        ["Body text", "20 pt or larger", "below 18 pt"],
        ["Captions and citations", "12 to 14 pt", "below 12 pt"],
        ["Pictures", "300 dpi as placed", "below 150 dpi"],
    ], box=(0.9, 1.3, 11.5, 3.6), col_widths=[4.1, 3.6, 3.8], first_col_left=True)
    cite(s, "Citations, in short form: A. Author et al., Journal, 2026")

    # 5 ── Native chart ─────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="A native chart stays editable in PowerPoint",
        notes="The curves are the cooling law of slide 3, evaluated for two time constants.",
    )
    minutes = [m / 2 for m in range(61)]
    xy_chart(
        s, (0.6, 1.0, 7.6, 5.4), "Cooling of a body", [
            ("τ = 5 min", minutes, [round(math.exp(-m / 5), 4) for m in minutes], BLUE, "line"),
            ("τ = 10 min", minutes, [round(math.exp(-m / 10), 4) for m in minutes], RED, "line"),
        ],
        "Time *t* (min)", "(*T* − *T*_{∞}) / (*T*_{0} − *T*_{∞})", x_axis=(0, 30), y_axis=(0, 1), x_unit=5, y_unit=0.2,
        alt="Two curves that fall from 1 toward 0 over 30 minutes; the one with the shorter time constant falls faster.",
    )
    bullets(s, [
        "Use a native chart for curves or points on plain axes",
        "Use a figure file (PDF or PNG) for error bars, log axes or several panels",
        "Draw that figure at the size it has on the slide, so that its text stays readable",
    ], box=(8.6, 1.5, 4.2, 4.2))

    # 6 ── Cards ────────────────────────────────────────────────────────────
    s = deck.slide(
        "Title Only",
        title="Cards compare two or three things",
        notes="The overlap warnings for text laid over a card are expected; the render shows whether it looks right.",
    )
    panel(s, (0.7, 1.5, 5.5, 2.5), "Before the handoff", [
        "The Python script is the source",
        "Change it and run make again",
        "Never edit the built file by hand",
    ])
    arrow(s, (6.3, 2.75), (7.0, 2.75))
    panel(s, (7.1, 1.5, 5.5, 2.5), "After the handoff", [
        "The PowerPoint file is the source",
        "Small edits on a copy only",
        "Never rebuild over it",
    ], fill="FBEEF1", heading_color=RED)
    s.textbox("The handoff is the moment you start editing the deck in PowerPoint.", box=(0.7, 4.5, 11.9, 0.5), size=20, color=GREY, align="center")

    # 7 ── Section divider ──────────────────────────────────────────────────
    divider(deck, "Title of a section", "The question this section answers", "Where it comes from", notes="One sentence that leads into the section.")

    # 8 ── Closing ──────────────────────────────────────────────────────────
    s = deck.slide("Blue Title", title="Summary", notes="End on the messages, not on a list of topics. The line at the bottom jumps to slide 3 in the slide show.")
    s.textbox([
        "The first thing the audience should remember",
        "The second thing",
        "What comes next",
    ], box=(1.2, 1.5, 11.0, 2.6), size=28, color="FFFFFF", bullets=True)
    back = s.textbox("Back to the equations", box=(1.2, 5.4, 4.0, 0.5), size=18, color="FFFFFF", name="Link")
    link(back, deck.slides[2])

    return deck


def main():
    target = BUILD / f"{Path(__file__).stem.replace('_', '-')}.pptx"  # the name the Makefile expects
    build().save(target)
    print(f"Built {target}")


if __name__ == "__main__":
    main()
