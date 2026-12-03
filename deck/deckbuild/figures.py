"""Figures: fit a picture into a box, and turn PDF figures into PNGs.

Boxes are (left, top, width, height) in inches.
"""

import hashlib
from pathlib import Path

import pymupdf
from PIL import Image

from .paths import CACHE

TARGET_DPI = 300  # pixels per inch of the placed picture
MAX_PIXELS = 4800  # longest side of a rasterized PDF figure


def aspect(path: Path) -> float:
    """Width divided by height."""
    if path.suffix.lower() == ".pdf":
        with pymupdf.open(path) as doc:
            rect = doc[0].rect
            return rect.width / rect.height
    with Image.open(path) as im:
        return im.width / im.height


def fit(box, ratio: float, align: str = "center", valign: str = "middle"):
    """Largest box with the given aspect ratio inside `box`."""
    left, top, width, height = box
    if width / height > ratio:
        new_w, new_h = height * ratio, height
    else:
        new_w, new_h = width, width / ratio
    new_left = {"left": left, "right": left + width - new_w}.get(align, left + (width - new_w) / 2)
    new_top = {"top": top, "bottom": top + height - new_h}.get(valign, top + (height - new_h) / 2)
    return new_left, new_top, new_w, new_h


def flattened(path: Path, background: str) -> Path:
    """The image on a solid background, if it has transparency; otherwise the image itself.

    LibreOffice draws faint seams through transparent PNGs, so pictures that sit on a
    plain slide background are flattened onto that colour.
    """
    with Image.open(path) as im:
        if im.mode not in ("RGBA", "LA", "P") or "A" not in im.convert("RGBA").getbands():
            return path
        rgba = im.convert("RGBA")
        if rgba.getextrema()[3][0] == 255:
            return path
        key = hashlib.sha1(path.read_bytes() + background.encode()).hexdigest()[:12]
        out = CACHE / "figures" / f"{path.stem}-flat-{key}.png"
        if not out.exists():
            out.parent.mkdir(parents=True, exist_ok=True)
            canvas = Image.new("RGBA", rgba.size, "#" + background)
            Image.alpha_composite(canvas, rgba).convert("RGB").save(out)
    return out


def as_image(path: Path, placed_width_in: float, flatten: str = None) -> Path:
    """A PNG or JPEG ready to insert. PDF figures are rasterized for the placed size."""
    if path.suffix.lower() != ".pdf":
        return flattened(path, flatten) if flatten else path
    with pymupdf.open(path) as doc:
        page = doc[0]
        zoom = placed_width_in * TARGET_DPI / page.rect.width
        zoom = min(zoom, MAX_PIXELS / max(page.rect.width, page.rect.height))
        key = hashlib.sha1(path.read_bytes() + f"{zoom:.4f}".encode()).hexdigest()[:12]
        out = CACHE / "figures" / f"{path.stem}-{key}.png"
        if not out.exists():
            out.parent.mkdir(parents=True, exist_ok=True)
            page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False).save(out)
    return out
