"""Check a built deck. Exit code 0 means no errors; warnings do not fail the check.

    python -m deckbuild.check build/defense.pptx

1. File structure: validate.py from tools/pptx-skill, baselined against the template.
2. Leftover template text: the output of slide_text.py (same folder), searched for prompts.
3. Second opinion: openxml-audit (advisory; findings PowerPoint itself produces are set aside).
4. Lint: shapes off the slide, small text, low-resolution or undescribed pictures and
   movies, missing notes, titles too long for their box, text too tall for a free text
   box, markup that was not converted, overlapping shapes.
5. Native equations: each is read back into LaTeX and compared with its source, and its
   box must leave room for Cambria Math (see equations.py).
6. Movies: each must be H.264 MP4 with AAC or no audio, and embedded, not linked; an
   animated GIF is an error (the author chose MP4). Playback is checked in PowerPoint only.

None of this replaces looking at the rendered slides (python -m deckbuild.render).
"""

import argparse
import io
import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageFont
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE, PP_PLACEHOLDER
from pptx.oxml.ns import qn

from . import equations, media
from .paths import PREFIX, SKILL_SCRIPTS, TEMPLATE, WORK
from .slides import MARKUP

XML_NS = {
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "a14": "http://schemas.microsoft.com/office/drawing/2010/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
}

PYTHON = PREFIX / "venv" / "bin" / "python"
EMU = 914400
MIN_BODY_PT = 18
MIN_CAPTION_PT = 12
MIN_PICTURE_DPI = 150
LEFTOVER = re.compile(r"\bx{3,}\b|lorem|ipsum|\bTODO|\[insert|click to (add|edit)|edit master", re.I)
TITLE_TYPES = (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE)


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def error(self, message):
        self.errors.append(message)
        print(f"  ERROR    {message}")

    def warn(self, message):
        self.warnings.append(message)
        print(f"  warning  {message}")

    def ok(self, message):
        print(f"  ok       {message}")


def run(command, timeout=300):
    return subprocess.run([str(c) for c in command], capture_output=True, text=True, timeout=timeout)


def check_structure(deck, report):
    print("File structure (validate.py --original template)")
    result = run([PYTHON, SKILL_SCRIPTS / "office" / "validate.py", deck, "--original", TEMPLATE])
    if result.returncode == 0:
        report.ok(result.stdout.strip().splitlines()[-1] if result.stdout.strip() else "passed")
    else:
        report.error("validate.py failed:\n" + (result.stdout + result.stderr).strip())


def check_leftovers(deck, report):
    print("Leftover template text")
    result = run([PYTHON, SKILL_SCRIPTS / "slide_text.py", deck])
    if result.returncode != 0:
        report.error("slide_text.py failed: " + result.stderr.strip()[-400:])
        return
    hits = [line for line in result.stdout.splitlines() if LEFTOVER.search(line)]
    if hits:
        report.error("placeholder text left in the deck: " + " | ".join(hits[:5]))
    else:
        report.ok("none found")


def check_audit(deck, report):
    print("openxml-audit (advisory)")
    result = run([PREFIX / "venv" / "bin" / "openxml-audit", "-f", "microsoft365", "-o", "json", deck])
    try:
        findings = json.loads(result.stdout)[0]["errors"]
    except (json.JSONDecodeError, IndexError, KeyError):
        report.warn("openxml-audit gave no readable output")
        return
    # PowerPoint itself writes <a:rPr> inside <m:r> for its native equations (seen in all 88
    # equations of a deck made in PowerPoint); the validator's schema does not allow it.
    known = [f for f in findings if f.get("node") == "rPr" and "/oMath" in f.get("path", "")]
    rest = [f for f in findings if f not in known]
    if known:
        report.ok(f"{len(known)} finding(s) set aside: run properties inside native equations, as PowerPoint writes them")
    for finding in rest[:10]:
        report.warn(f"{finding['description']} at {finding['part_uri']} {finding.get('path', '')}")
    if not rest:
        report.ok("no other findings")


def _title_size_pt(slide):
    """Font size of the slide's title: slide runs, then layout, then master."""
    title = slide.shapes.title
    if title is None:
        return None
    sizes = [run.font.size.pt for p in title.text_frame.paragraphs for run in p.runs if run.font.size]
    if sizes:
        return max(sizes)
    layout = slide.slide_layout
    for shape in layout.placeholders:
        if shape.placeholder_format.type in TITLE_TYPES:
            found = shape._element.xpath(".//a:lvl1pPr/a:defRPr/@sz | .//a:rPr/@sz | .//a:endParaRPr/@sz")
            if found:
                return int(found[0]) / 100
    found = layout.slide_master._element.xpath(".//p:titleStyle/a:lvl1pPr/a:defRPr/@sz")
    return int(found[0]) / 100 if found else None


def body_attr(shape, name, default):
    """A text-body setting as PowerPoint resolves it: the shape's own, else its layout's, else its master's."""
    node = shape
    while node is not None:
        found = node._element.xpath(f"./p:txBody/a:bodyPr/@{name}")
        if found:
            return found[0]
        try:
            node = node._base_placeholder if node.is_placeholder else None
        except (NotImplementedError, AttributeError):
            node = None
    return default


def effective_wrap(shape):
    return body_attr(shape, "wrap", "square")


def _inherited_bold(shape):
    """True if the shape's runs, or its layout placeholder's defaults, are bold."""
    if any(run.font.bold for p in shape.text_frame.paragraphs for run in p.runs):
        return True
    try:
        base = shape._base_placeholder
    except (NotImplementedError, AttributeError):
        return False
    return base is not None and "1" in base._element.xpath(".//a:lvl1pPr/a:defRPr/@b | .//a:pPr/a:defRPr/@b")


def _check_title_fit(number, slide, report, font_files):
    title = slide.shapes.title
    size = _title_size_pt(slide)
    if title is None or not size or title.width is None:
        return
    font = ImageFont.truetype(str(font_files["bold" if _inherited_bold(title) else "regular"]), 200)
    text = title.text_frame.text
    width_in = font.getlength(text) / 200 * size / 72
    box_w = (title.width - int(body_attr(title, "lIns", 91440)) - int(body_attr(title, "rIns", 91440))) / EMU
    max_lines = max(1, int((title.height / EMU) / (size * 1.2 / 72) + 0.15))
    if effective_wrap(title) == "none":
        if width_in > box_w:
            report.error(
                f"slide {number}: title does not wrap in PowerPoint (wrap=none, inherited from the "
                f"template) and is {width_in:.1f} in wide in a {box_w:.1f} in box: {text!r}. "
                "LibreOffice wraps it anyway, so the render will not show this."
            )
        return
    # Wrapping wastes some of each line, so allow 92 % of the nominal capacity.
    if width_in > box_w * max_lines * (0.92 if max_lines > 1 else 1.0):
        report.error(
            f"slide {number}: title needs about {width_in / box_w:.1f} lines at {size:g} pt, "
            f"but its box holds {max_lines}: {text!r}"
        )


def _text_height_in(shape, fonts):
    """Rough height of a free text shape's text, wrapped at the shape's width, in inches."""
    frame = shape.text_frame
    margins = [m / EMU if m is not None else d for m, d in (
        (frame.margin_left, 0.1), (frame.margin_right, 0.1), (frame.margin_top, 0.05), (frame.margin_bottom, 0.05))]
    width = shape.width / EMU - margins[0] - margins[1]
    total = margins[2] + margins[3]
    paragraphs = list(frame.paragraphs)
    for paragraph in paragraphs:
        sizes = [run.font.size.pt for run in paragraph.runs if run.font.size]
        if not sizes:
            return None  # inherited size: cannot estimate
        size = max(sizes)
        indent = int(paragraph._p.get_or_add_pPr().get("marL", "0")) / EMU
        line, lines = 0.0, 1
        for run in paragraph.runs:
            font = fonts["bold" if run.font.bold else "regular"]
            scale = (run.font.size.pt if run.font.size else size) / 200 / 72
            for word in re.findall(r"\S+\s*", run.text):
                advance = font.getlength(word) * scale
                if line + font.getlength(word.rstrip()) * scale > width - indent and line > 0:
                    lines, line = lines + 1, 0.0
                line += advance
        spacing = paragraph.line_spacing if isinstance(paragraph.line_spacing, float) else 1.0
        total += lines * size * 1.17 * spacing / 72
        if paragraph.space_after and paragraph is not paragraphs[-1]:
            total += paragraph.space_after.pt / 72
    return total


def native_equations(slide):
    """Each native equation on the slide: name, box and inner size (EMU), LaTeX picture size, source, math."""
    found = []
    for block in slide._element.iter(f"{{{XML_NS['mc']}}}AlternateContent"):
        math = block.find(".//a14:m/m:oMathPara", XML_NS)
        shape = block.find("mc:Choice/p:sp", XML_NS)
        if math is None or shape is None:
            continue
        off = shape.find("p:spPr/a:xfrm/a:off", XML_NS)
        ext = shape.find("p:spPr/a:xfrm/a:ext", XML_NS)
        body = shape.find("p:txBody/a:bodyPr", XML_NS)
        x, y, cx, cy = (int(v) for v in (off.get("x"), off.get("y"), ext.get("cx"), ext.get("cy")))
        inner_w = cx - int(body.get("lIns", 91440)) - int(body.get("rIns", 91440))
        inner_h = cy - int(body.get("tIns", 45720)) - int(body.get("bIns", 45720))
        picture = block.find("mc:Fallback/p:pic", XML_NS)
        latex_size, tex = None, None
        if picture is not None:
            pic_ext = picture.find("p:spPr/a:xfrm/a:ext", XML_NS)
            latex_size = (int(pic_ext.get("cx")), int(pic_ext.get("cy")))
            descr = picture.find("p:nvPicPr/p:cNvPr", XML_NS).get("descr", "")
            if descr.startswith(equations.SOURCE_PREFIX):
                tex = descr[len(equations.SOURCE_PREFIX):]
        name = shape.find("p:nvSpPr/p:cNvPr", XML_NS).get("name", "Equation")
        found.append({"name": name, "box": (x, y, cx, cy), "inner": (inner_w, inner_h),
                      "latex_size": latex_size, "tex": tex, "math": math})
    return found


def check_equations(deck, report):
    print("Native equations (read back into LaTeX; room for Cambria Math)")
    prs = Presentation(str(deck))
    count = 0
    for number, slide in enumerate(prs.slides, start=1):
        for eq in native_equations(slide):
            count += 1
            label = f"slide {number}: {eq['name']!r}"
            if eq["latex_size"]:
                need_w, need_h = (v * equations.SLACK / EMU for v in eq["latex_size"])
                inner_w, inner_h = (v / EMU for v in eq["inner"])
                if need_w > inner_w:
                    report.error(
                        f"{label} box is {inner_w:.2f} in wide, but PowerPoint's Cambria Math may need "
                        f"{need_w:.2f} in (the LaTeX width plus 15 %), and would break the equation. "
                        "Widen the box or lower the size."
                    )
                if need_h > inner_h:
                    report.warn(f"{label} box is {inner_h:.2f} in tall; the equation may need {need_h:.2f} in")
            if not eq["tex"]:
                report.warn(f"{label}: no LaTeX source recorded, so it cannot be compared; check it in PowerPoint")
                continue
            try:
                back, overlap, width, missing, extra, matches = equations.roundtrip(eq["tex"], eq["math"])
            except (RuntimeError, subprocess.SubprocessError) as error:
                report.error(f"{label}: could not be read back into LaTeX: {str(error)[:300]}")
                continue
            if matches:
                report.ok(f"{label} matches its LaTeX (overlap {overlap:.2f}, width difference {width:.0%}, same symbols)")
            else:
                symbols = "".join(
                    f"; {what}: {' '.join(sorted(found.elements()))}" for what, found in (("missing", missing), ("extra", extra)) if found
                )
                report.error(
                    f"{label} differs from its LaTeX source (overlap {overlap:.2f}, width difference {width:.0%}{symbols}).\n"
                    f"             source:        {eq['tex']}\n"
                    f"             in PowerPoint: {back}\n"
                    "             Fix the LaTeX, or place this one as a picture with equation(..., native=False)."
                )
    if not count:
        report.ok("none")


def check_media(deck, report):
    print("Movies (H.264 MP4, embedded)")
    prs = Presentation(str(deck))
    seen, total, where = set(), 0, []
    scratch = WORK / "check-media"
    for number, slide in enumerate(prs.slides, start=1):
        parts = {}
        for rel in slide.part.rels.values():
            if rel.reltype.endswith(media.MOVIE_RELS):
                if rel.is_external:
                    report.error(f"slide {number}: a movie is linked to {rel.target_ref}, not embedded, so it will not travel with the deck")
                else:
                    parts[str(rel.target_part.partname)] = rel.target_part
            elif rel.reltype.endswith("/image") and not rel.is_external and rel.target_part.content_type == "image/gif":
                with Image.open(io.BytesIO(rel.target_part.blob)) as im:
                    if getattr(im, "n_frames", 1) > 1:
                        report.error(
                            f"slide {number}: animated GIF {rel.target_part.partname}. The author chose MP4 for "
                            "movies: place it with movie(), which converts it."
                        )
        for partname, part in parts.items():
            where.append(number)
            if partname in seen:
                continue
            seen.add(partname)
            scratch.mkdir(parents=True, exist_ok=True)
            copy = scratch / Path(partname).name
            copy.write_bytes(part.blob)
            info = media.probe(copy)
            copy.unlink()
            total += len(part.blob)
            issues = media.problems(info)
            line = f"slide {number}: {Path(partname).name}, {media.describe(info)}, {len(part.blob) / 1e6:.1f} MB"
            if issues:
                report.error(f"{line}: PowerPoint may not play it ({'; '.join(issues)})")
            else:
                report.ok(line)
    if where:
        slides = ", ".join(str(n) for n in sorted(set(where)))
        report.ok(f"{len(seen)} movie(s), {total / 1e6:.1f} MB. Whether they play can be checked only in PowerPoint: slide(s) {slides}")
    else:
        report.ok("none")


def check_lint(deck, report):
    print("Lint")
    prs = Presentation(str(deck))
    slide_w, slide_h = prs.slide_width, prs.slide_height
    fonts = PREFIX / "fonts"
    font_files = {"regular": fonts / "Gelasio-Regular.ttf", "bold": fonts / "Gelasio-Bold.ttf"}
    sans = next((PREFIX / "libreoffice").rglob("LiberationSans-Regular.ttf")).parent
    body_fonts = {
        "regular": ImageFont.truetype(str(sans / "LiberationSans-Regular.ttf"), 200),
        "bold": ImageFont.truetype(str(sans / "LiberationSans-Bold.ttf"), 200),
    }
    tolerance = int(0.02 * EMU)
    for number, slide in enumerate(prs.slides, start=1):
        if not (slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip()):
            report.error(f"slide {number}: no speaker notes")
        _check_title_fit(number, slide, report, font_files)
        for node in slide._element.iter(qn("a:t")):
            if MARKUP.search(node.text or ""):
                report.error(f"slide {number}: markup shows as plain text, probably because it was nested: {node.text[:60]!r}")
        boxes = []
        for shape in slide.shapes:
            if shape.left is None or shape.width is None:
                continue
            if (shape.left < -tolerance or shape.top < -tolerance
                    or shape.left + shape.width > slide_w + tolerance
                    or shape.top + shape.height > slide_h + tolerance):
                report.error(f"slide {number}: {shape.name!r} extends past the slide edge")
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                props = shape._element.find(qn("p:nvPicPr")).find(qn("p:cNvPr"))
                alt = (props.get("descr") or "").strip()
                if not alt or re.fullmatch(r"[^ ]+\.(png|jpe?g|gif|pdf)", alt, re.I):
                    report.error(f"slide {number}: picture {shape.name!r} has no alt text")
                with Image.open(io.BytesIO(shape.image.blob)) as im:
                    dpi = im.width / (shape.width / EMU)
                if dpi < MIN_PICTURE_DPI:
                    report.error(f"slide {number}: picture {shape.name!r} is only {dpi:.0f} dpi at its placed size")
            elif shape.shape_type == MSO_SHAPE_TYPE.MEDIA:
                props = shape._element.find(qn("p:nvPicPr")).find(qn("p:cNvPr"))
                alt = (props.get("descr") or "").strip()
                if not alt or re.fullmatch(r"[^ ]+\.(mp4|mov|avi|gif|m4v)", alt, re.I):
                    report.error(f"slide {number}: movie {shape.name!r} has no alt text")
            if shape.has_text_frame and not shape.is_placeholder and shape.text_frame.text.strip():
                needed = _text_height_in(shape, body_fonts)
                if needed and needed > shape.height / EMU + 0.05:
                    report.error(
                        f"slide {number}: text in {shape.name!r} needs about {needed:.2f} in "
                        f"but the shape is {shape.height / EMU:.2f} in tall: {shape.text_frame.text[:40]!r}"
                    )
            if shape.has_text_frame:
                floor = MIN_CAPTION_PT if shape.name.startswith("Caption") else MIN_BODY_PT
                is_number = shape.is_placeholder and shape.placeholder_format.type == PP_PLACEHOLDER.SLIDE_NUMBER
                for paragraph in shape.text_frame.paragraphs:
                    for run in paragraph.runs:
                        if run.font.size and run.font.size.pt < floor and not is_number:
                            report.error(f"slide {number}: {run.font.size.pt:g} pt text in {shape.name!r} (floor {floor} pt): {run.text[:40]!r}")
            is_frame = shape.is_placeholder and shape.placeholder_format.type == PP_PLACEHOLDER.SLIDE_NUMBER
            if not is_frame:
                boxes.append((shape.name, shape.left, shape.top, shape.left + shape.width, shape.top + shape.height))
        # python-pptx does not list native equations among the shapes.
        for eq in native_equations(slide):
            x, y, cx, cy = eq["box"]
            if x < -tolerance or y < -tolerance or x + cx > slide_w + tolerance or y + cy > slide_h + tolerance:
                report.error(f"slide {number}: {eq['name']!r} extends past the slide edge")
            boxes.append((eq["name"], x, y, x + cx, y + cy))
        for i, a in enumerate(boxes):
            for b in boxes[i + 1:]:
                overlap_w = min(a[3], b[3]) - max(a[1], b[1])
                overlap_h = min(a[4], b[4]) - max(a[2], b[2])
                if overlap_w > 0.1 * EMU and overlap_h > 0.1 * EMU:
                    report.warn(
                        f"slide {number}: {a[0]!r} and {b[0]!r} overlap by "
                        f"{overlap_w / EMU:.2f} x {overlap_h / EMU:.2f} in (check the render)"
                    )
    layouts = [slide.slide_layout.name for slide in prs.slides]
    report.ok(f"{len(layouts)} slides; layouts: " + "; ".join(f"{i}: {name}" for i, name in enumerate(layouts, start=1)))


def run_checks(deck: Path) -> Report:
    report = Report()
    for check in (check_structure, check_leftovers, check_audit, check_lint, check_equations, check_media):
        check(deck, report)
    print(f"\nDeck size {deck.stat().st_size / 1e6:.1f} MB")
    print(f"{len(report.errors)} error(s), {len(report.warnings)} warning(s)")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("deck", type=Path)
    return 1 if run_checks(parser.parse_args().deck).errors else 0


if __name__ == "__main__":
    sys.exit(main())
