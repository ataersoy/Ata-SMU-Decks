"""Standalone backup slide: how kinetic-theory models couple heat and mass at the interface.

    make DECK=backup_kinetic_coupling          (from deck/)

One Q&A backup slide as a file of its own. The same slide is in the main deck's backup section; both come from
defense_parts/kinetic_coupling.py. Built for tasks/task011-kinetic-heat-mass-coupling.
"""

from deckbuild.paths import BUILD
from deckbuild.slides import Deck

from .defense_parts.kinetic_coupling import coupling_slide


def build():
    deck = Deck(title="Backup: coupling heat and mass in kinetic-theory models", author="Ahmet Ata Ersoy")
    coupling_slide(deck)
    return deck


def main():
    target = BUILD / "backup-kinetic-coupling.pptx"
    build().save(target)
    print(f"Built {target}")


if __name__ == "__main__":
    main()
