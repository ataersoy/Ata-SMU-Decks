"""Test the toolchain: build, render and check a small deck with empty caches.

    python -m deckbuild.selftest            the whole chain (about a minute)
    python -m deckbuild.selftest --latex    only LaTeX: can it typeset an equation?

tools/setup_env.sh runs both. Everything is written to a temporary folder.
"""

import subprocess
import sys
import tempfile
from pathlib import Path

from . import equations, figures, media
from .paths import texbin

EQUATION = r"\mathbf{q} = -k\,\nabla T + \sum_{i=1}^{N} \frac{\rho_i}{\sqrt{2\pi}}\,\mathrm{d}x \quad\text{for } x \in \mathbb{R}"


def latex(folder: Path):
    """Typeset the equation in an empty cache, so that an old result cannot hide a broken LaTeX."""
    for module in (equations, figures, media):
        module.CACHE = folder / "cache"
        module.WORK = folder / "work"
    equations.latex_picture(EQUATION)
    print(f"pdflatex in {texbin()}")


def whole_chain(folder: Path) -> int:
    from .check import run_checks
    from .render import render
    from .slides import Deck

    clip = folder / "clip.avi"  # not MP4, so that it has to be converted
    subprocess.run(
        [media.FFMPEG, "-loglevel", "error", "-f", "lavfi", "-i", "testsrc=size=640x360:rate=10:duration=1", "-c:v", "mpeg4", str(clip)],
        check=True,
    )
    deck = Deck(title="Self-test", author="")
    s = deck.slide("Title Only", title="Self-test of the toolchain", notes="Built by deckbuild.selftest.")
    s.equation(EQUATION, box=(0.6, 1.1, 12.0, 1.5), size=24)
    s.movie(clip, box=(0.6, 2.8, 6.0, 3.4), alt="A test pattern")
    s.textbox(["A bullet with **bold**, *italic* and T_{L}"], box=(7.0, 2.8, 5.8, 1.2), size=20, bullets=True)
    target = folder / "self-test.pptx"
    deck.save(target)
    render(target)
    report = run_checks(target)
    if report.errors:
        print("Self-test FAILED")
        return 1
    print("Self-test passed")
    return 0


def main():
    with tempfile.TemporaryDirectory(prefix="smu-deck-selftest-") as name:
        folder = Path(name)
        latex(folder)
        return 0 if "--latex" in sys.argv[1:] else whole_chain(folder)


if __name__ == "__main__":
    sys.exit(main())
