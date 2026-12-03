"""The defense deck, built from tasks/task001-deck-outline/outline.md, with the opening
and the study backgrounds rearranged by tasks/task003-intro-restructure/plan.md, the
diffuse-interface slide added by tasks/task004-diffuse-interface-opening, and Study 2
rebuilt by tasks/task008-study2-restructure.

    make DECK=defense            (from deck/)

Each part adds its slides in order: part_a (the opening), system (the MD system and its
response to the heating/cooling rate), part_b (Study 1), part_c (Study 2), part_d (summary
to "Thank you") and backup (Study 2's derivations and the Homes comparison, after "Thank
you"). background.py holds the study-specific background slides that part_b and part_c
place after their dividers.
"""

from deckbuild.paths import BUILD
from deckbuild.slides import Deck

from .defense_parts import backup, part_a, part_b, part_c, part_d, system

PARTS = [part_a, system, part_b, part_c, part_d, backup]


def build():
    deck = Deck(
        title="Molecular Heat and Mass Transport at Condensing Liquid–Vapor Interfaces",
        author="Ahmet Ata Ersoy",
    )
    for part in PARTS:
        part.add(deck)
    return deck


def main():
    target = BUILD / "defense.pptx"
    build().save(target)
    print(f"Built {target}")


if __name__ == "__main__":
    main()
