"""Locations of the template, the toolchain and the working directories.

The defaults fit what tools/setup_env.sh installs. To move something, set its variable:

    SMU_DECK_PREFIX   the toolchain (default ~/.local/share/smu-deck)
    SMU_DECK_TEXBIN   the folder that holds pdflatex
    SMU_DECK_WORK     scratch space for LaTeX and LibreOffice (default /tmp/<user>-smu-deck)
"""

import getpass
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the repository
DECK = ROOT / "deck"
BUILD = DECK / "build"
CACHE = BUILD / "cache"
ASSETS = DECK / "assets"
TEMPLATE = ROOT / "smu-rules" / "SMU-2025-Template.pptx"
SKILL_SCRIPTS = ROOT / "tools" / "pptx-skill" / "scripts"  # slide_text.py, office/validate.py, ...

PREFIX = Path(os.environ.get("SMU_DECK_PREFIX", Path.home() / ".local/share/smu-deck"))
SOFFICE = PREFIX / "bin" / "soffice"
PANDOC = PREFIX / "bin" / "pandoc"

# LaTeX and LibreOffice run here. Keep it on a local disk: they write many small files.
WORK = Path(os.environ.get("SMU_DECK_WORK", f"/tmp/{getpass.getuser()}-smu-deck"))


def texbin() -> Path:
    """The folder that holds pdflatex: the variable, else the one setup_env.sh installed, else the one on PATH."""
    if os.environ.get("SMU_DECK_TEXBIN"):
        return Path(os.environ["SMU_DECK_TEXBIN"])
    installed = PREFIX / "texlive" / "bin" / "x86_64-linux"
    if (installed / "pdflatex").exists():
        return installed
    found = shutil.which("pdflatex")
    if not found:
        raise FileNotFoundError("pdflatex not found. Run: bash tools/setup_env.sh")
    return Path(found).parent
