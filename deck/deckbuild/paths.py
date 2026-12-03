"""Locations of the template, the toolchain and the working directories."""

import getpass
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # Ata-PhD-Defense
DECK = ROOT / "deck"
BUILD = DECK / "build"
CACHE = BUILD / "cache"
ASSETS = DECK / "assets"
TEMPLATE = ROOT / "smu-rules" / "SMU-2025-Template.pptx"

PREFIX = Path(os.environ.get("DEFENSE_DECK_PREFIX", Path.home() / ".local/share/defense-deck"))
SOFFICE = PREFIX / "bin" / "soffice"
PANDOC = PREFIX / "bin" / "pandoc"
TEXBIN = Path(
    os.environ.get(
        "DEFENSE_DECK_TEXBIN",
        "/work/projects/abeskok/SMUNano/ataersoy_storage/aersoy/texlive/bin/x86_64-linux",
    )
)

# LaTeX and LibreOffice run here: local disk, not Lustre.
WORK = Path(os.environ.get("DEFENSE_DECK_WORK", f"/tmp/{getpass.getuser()}-defense-work"))


def skill_scripts() -> Path:
    """The pptx skill's scripts folder (slide_text.py, office/validate.py, ...)."""
    hits = sorted(Path.home().glob(".claude/skills/synced/*/pptx/scripts"))
    if not hits:
        raise FileNotFoundError("pptx skill scripts not found under ~/.claude/skills/synced")
    return hits[-1]
