"""Compare two builds of a deck: which slides are new, gone or changed, and in what way.

    python -m deckbuild.compare build/snapshots/defense_v11.pptx build/defense.pptx

Slides are paired by title, in order. For each pair the layout, text, notes, alt text, pictures
and movies, links and the rest of the slide's XML (positions, sizes, formatting) are compared.
If both decks have a PDF next to them (`make render`), the rendered pages are compared too.
Exit code 0 means no differences.
"""

import argparse
import difflib
import hashlib
import re
import sys
from pathlib import Path

import pymupdf
from lxml import etree
from PIL import Image, ImageChops
from pptx import Presentation
from pptx.oxml.ns import qn

GUID = re.compile(r"\{[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}\}")
R_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
RENDER_WIDTH = 1000
RENDER_TOLERANCE = 24  # out of 255; below it, anti-aliasing


def _target(rel, numbers):
    """What a relationship points to, independent of part names and relationship ids."""
    if rel.is_external:
        return f"external {rel.target_ref}"
    part = rel.target_part
    if part.partname in numbers:
        return f"slide titled {numbers[part.partname]!r}"
    if rel.reltype.endswith("/chart"):
        return "chart " + hashlib.sha1(re.sub(rb'r:id="[^"]*"', b"", etree.tostring(part._element, method="c14n"))).hexdigest()
    return f"{rel.reltype.rsplit('/', 1)[-1]} {hashlib.sha1(part.blob).hexdigest()}"


def _title(slide):
    shape = slide.shapes.title
    return " ".join(shape.text_frame.text.split()) if shape is not None else ""


def read(deck: Path):
    """One dictionary per slide: its title and each aspect that is compared."""
    prs = Presentation(str(deck))
    titles = {slide.part.partname: _title(slide) for slide in prs.slides}
    out = []
    for number, slide in enumerate(prs.slides, start=1):
        root = etree.fromstring(etree.tostring(slide._element))
        rels = {rel_id: _target(rel, titles) for rel_id, rel in slide.part.rels.items()}
        used = []
        for node in root.iter():
            for key, value in node.attrib.items():
                if key.startswith(R_NS) and value in rels:
                    used.append(rels[value])
                    node.set(key, rels[value])
        xml = GUID.sub("{}", etree.tostring(root, method="c14n").decode())
        out.append({
            "number": number,
            "title": titles[slide.part.partname],
            "layout": slide.slide_layout.name,
            "text": [t.text for t in root.iter(qn("a:t"))],
            "notes": slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else "",
            "alt text": [e.get("descr") for e in root.iter(qn("p:cNvPr")) if e.get("descr")],
            "pictures, movies or charts": sorted(u for u in used if not u.startswith("slide titled")),
            "links": [u for u in used if u.startswith("slide titled")],
            "positions or formatting": xml,
        })
    return out


def pair(old, new):
    """(old slide or None, new slide or None) in the order of the new deck."""
    matcher = difflib.SequenceMatcher(None, [s["title"] for s in old], [s["title"] for s in new], autojunk=False)
    pairs = []
    for kind, i1, i2, j1, j2 in matcher.get_opcodes():
        if kind == "equal" or (kind == "replace" and i2 - i1 == j2 - j1):
            pairs += zip(old[i1:i2], new[j1:j2])
        else:
            pairs += [(s, None) for s in old[i1:i2]] + [(None, s) for s in new[j1:j2]]
    return pairs


def _page(doc, number):
    page = doc[number - 1]
    zoom = RENDER_WIDTH / page.rect.width
    pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def render_difference(old_doc, new_doc, a, b):
    """Where two pages differ, as fractions of the slide, or None. The slide number is ignored if the slide moved."""
    p, q = _page(old_doc, a["number"]), _page(new_doc, b["number"])
    if p.size != q.size:
        return "the pages have different sizes"
    diff = ImageChops.difference(p, q).convert("L").point(lambda v: 255 if v > RENDER_TOLERANCE else 0)
    if a["number"] != b["number"]:
        diff.paste(0, (0, int(diff.height * 0.9), int(diff.width * 0.08), diff.height))
    box = diff.getbbox()
    if not box:
        return None
    share = diff.histogram()[255] / (diff.width * diff.height)
    x0, y0, x1, y1 = box[0] / diff.width, box[1] / diff.height, box[2] / diff.width, box[3] / diff.height
    return f"{share:.2%} of the pixels, between x {x0:.2f}-{x1:.2f} and y {y0:.2f}-{y1:.2f} of the slide"


def compare(old_deck: Path, new_deck: Path) -> int:
    old, new = read(old_deck), read(new_deck)
    docs = None
    if old_deck.with_suffix(".pdf").exists() and new_deck.with_suffix(".pdf").exists():
        docs = pymupdf.open(old_deck.with_suffix(".pdf")), pymupdf.open(new_deck.with_suffix(".pdf"))
        pymupdf.TOOLS.mupdf_display_errors(False)
    found = 0
    for a, b in pair(old, new):
        if a is None or b is None:
            slide, word = (b, "new") if a is None else (a, "gone")
            found += 1
            print(f"slide {slide['number']} {slide['title']!r}: {word}")
            continue
        changed = [key for key in a if key not in ("number", "title") and a[key] != b[key]]
        if a["title"] != b["title"]:
            changed.insert(0, f"title (was {a['title']!r})")
        if len(changed) > 1 and "positions or formatting" in changed:
            changed.remove("positions or formatting")  # the XML also holds the text, pictures and links
        if docs:
            where = render_difference(*docs, a, b)
            if where:
                changed.append(f"render ({where})")
        moved = f" (was slide {a['number']})" if a["number"] != b["number"] else ""
        if changed:
            found += 1
            print(f"slide {b['number']}{moved} {b['title']!r}: {', '.join(changed)}")
    print(f"{len(old)} slides before, {len(new)} now; {found} with differences; renders {'compared' if docs else 'not compared (a PDF is missing)'}")
    return 1 if found else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("old", type=Path)
    parser.add_argument("new", type=Path)
    args = parser.parse_args()
    return compare(args.old, args.new)


if __name__ == "__main__":
    sys.exit(main())
