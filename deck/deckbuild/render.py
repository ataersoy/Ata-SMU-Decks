"""Render a deck with LibreOffice: PDF, one PNG per slide, and a contact sheet.

    python -m deckbuild.render build/defense.pptx [--width 1600] [--cols 3]

Output goes next to the deck: build/defense.pdf and build/defense/.
The render is LibreOffice's, not PowerPoint's. Arial is drawn with Liberation Sans
and Georgia with Gelasio, which have the same character widths.
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw, ImageFont

from .paths import PREFIX, SOFFICE, WORK

# LibreOffice exports a movie as a PDF media annotation over its poster frame; MuPDF
# cannot draw the annotation, says so on every page, and draws the poster frame anyway.
pymupdf.TOOLS.mupdf_display_errors(False)


def render(deck: Path, width: int = 1600, cols: int = 3) -> Path:
    deck = deck.resolve()
    work = WORK / "render" / deck.stem
    work.mkdir(parents=True, exist_ok=True)
    local = work / deck.name
    shutil.copyfile(deck, local)
    pdf = work / f"{deck.stem}.pdf"
    pdf.unlink(missing_ok=True)
    env = {"SMU_DECK_LO_PROFILE": str(WORK / "lo-profile"), **os.environ}
    run = subprocess.run(
        [str(SOFFICE), "--headless", "--convert-to", "pdf", "--outdir", str(work), str(local)],
        capture_output=True, text=True, timeout=1000, env=env,
    )
    if not pdf.exists():
        raise RuntimeError(f"LibreOffice produced no PDF (exit {run.returncode}):\n{run.stdout}\n{run.stderr}")

    out = deck.parent / deck.stem
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("slide-*.png"):
        old.unlink()
    pages, fonts = [], set()
    with pymupdf.open(pdf) as doc:
        for number, page in enumerate(doc, start=1):
            zoom = width / page.rect.width
            target = out / f"slide-{number:02d}.png"
            page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False).save(target)
            pages.append(target)
            fonts.update(font[3].split("+")[-1] for font in page.get_fonts())
    shutil.copyfile(pdf, deck.with_suffix(".pdf"))
    sheet = contact_sheet(pages, out / "contact-sheet.png", cols)
    print(f"{len(pages)} slides rendered -> {out}/")
    print(f"PDF: {deck.with_suffix('.pdf')}")
    print(f"Contact sheet: {sheet}")
    print(f"Fonts in the render: {', '.join(sorted(fonts)) or 'none'}")
    return out


def contact_sheet(pages, target: Path, cols: int = 3, thumb_width: int = 640) -> Path:
    label_font = ImageFont.truetype(str(next((PREFIX / "libreoffice").rglob("LiberationSans-Bold.ttf"))), 22)
    thumbs = []
    for page in pages:
        with Image.open(page) as im:
            height = round(im.height * thumb_width / im.width)
            thumbs.append(im.convert("RGB").resize((thumb_width, height), Image.LANCZOS))
    pad, label = 16, 34
    cell_h = max(t.height for t in thumbs) + label
    rows = -(-len(thumbs) // cols)
    sheet = Image.new("RGB", (cols * (thumb_width + pad) + pad, rows * (cell_h + pad) + pad), "white")
    draw = ImageDraw.Draw(sheet)
    for index, thumb in enumerate(thumbs):
        x = pad + (index % cols) * (thumb_width + pad)
        y = pad + (index // cols) * (cell_h + pad)
        draw.text((x, y), f"Slide {index + 1}", fill="black", font=label_font)
        sheet.paste(thumb, (x, y + label))
        draw.rectangle([x, y + label, x + thumb_width - 1, y + label + thumb.height - 1], outline="#888888")
    sheet.save(target)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("deck", type=Path)
    parser.add_argument("--width", type=int, default=1600)
    parser.add_argument("--cols", type=int, default=3)
    args = parser.parse_args()
    render(args.deck, args.width, args.cols)


if __name__ == "__main__":
    sys.exit(main())
