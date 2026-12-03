"""Shared helpers for the defense deck (decks/defense.py).

The content of every slide follows tasks/task001-deck-outline/outline.md. Numbers and
wording come from the dissertation; external works are cited on the slide in short form.
"""

import json

from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

from deckbuild import figures
from deckbuild.paths import ASSETS
from deckbuild.slides import write_runs

FIG = ASSETS / "figures"
MEDIA = ASSETS / "media"

BLUE, RED, YELLOW, TEAL = "354CA1", "CC0035", "F9C80E", "59C3C3"
GREY, INK = "4C4842", "262626"
LIGHT_BLUE, LIGHT_RED, LIGHT_TEAL = "EEF1F9", "FBEEF1", "EAF7F7"


def cite(s, text, top=6.72, height=0.42):
    """Short-form citations at the foot of the slide, clear of the slide number and logo."""
    return s.textbox(text, box=(1.15, top, 10.2, height), size=12, color=GREY, name="Caption citation")


def bullets(s, items, box, size=20, color=None):
    return s.textbox(items, box=box, size=size, color=color, bullets=True)


def label(s, text, box, size=20, color=BLUE, align="left"):
    return s.textbox(f"**{text}**", box=box, size=size, color=color, align=align)


def caption(s, text, box, size=14, align="center"):
    return s.caption(text, box=box, size=size, align=align)


def table(s, rows, box, col_widths=None, size=18, header_fill=BLUE, first_col_left=False):
    """A plain table: a coloured header row, then white rows. Cell text accepts the slide markup."""
    n_rows, n_cols = len(rows), len(rows[0])
    shape = s.slide.shapes.add_table(n_rows, n_cols, *(Inches(v) for v in box))
    shape.name = "Table"
    tbl = shape.table
    tbl.first_row = True
    if col_widths:
        for i, width in enumerate(col_widths):
            tbl.columns[i].width = Inches(width)
    for r in range(n_rows):
        tbl.rows[r].height = Inches(box[3] / n_rows)
        for c in range(n_cols):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.05)
            cell.margin_top = cell.margin_bottom = Inches(0.02)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            paragraph = cell.text_frame.paragraphs[0]
            header = r == 0
            write_runs(paragraph, str(rows[r][c]), size=size, color="FFFFFF" if header else "000000", bold=header or None)
            paragraph.alignment = PP_ALIGN.LEFT if (first_col_left and c == 0 and not header) else PP_ALIGN.CENTER
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor.from_string(header_fill if header else ("FFFFFF" if r % 2 else "F4F5FA"))
    return shape


def panel(s, box, heading, items, fill=LIGHT_BLUE, heading_color=BLUE, size=18, heading_size=20):
    """A tinted card with a heading, and bullet points laid over it in a text box."""
    s.card(box, heading, "", fill=fill, heading_color=heading_color, heading_size=heading_size, body_size=size)
    left, top, width, height = box
    return s.textbox(items, box=(left + 0.25, top + 0.62, width - 0.45, height - 0.75), size=size, bullets=True)


def _arrow_line(shapes, p0, p1, color, width_pt, head=False, tail=True, name="Arrow"):
    """A straight line from p0 to p1 (inches), with arrowheads at its start (head) and end (tail)."""
    line = shapes.add_connector(MSO_CONNECTOR.STRAIGHT, *(Inches(v) for v in (*p0, *p1)))
    line.line.color.rgb = RGBColor.from_string(color)
    line.line.width = Pt(width_pt)
    ln = line.line._get_or_add_ln()
    for end, on in (("headEnd", head), ("tailEnd", tail)):
        if on:
            ln.append(parse_xml(f'<a:{end} {nsdecls("a")} type="triangle" w="med" len="med"/>'))
    line.name = name
    return line


def _point_label(shapes, text, centre, size, color, bold=False, box=(0.9, 0.36), name="Label"):
    """A borderless text box centred on a point (inches)."""
    w, h = box
    shape = shapes.add_textbox(Inches(centre[0] - w / 2), Inches(centre[1] - h / 2), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.word_wrap = False
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(frame, side, 0)
    paragraph = frame.paragraphs[0]
    write_runs(paragraph, text, size=size, color=color, bold=bold or None)
    paragraph.alignment = PP_ALIGN.CENTER
    shape.name = name
    return shape


def arrow(s, p0, p1, color=GREY, width_pt=2.5):
    """A single arrow on the slide, from p0 to p1 (inches)."""
    return _arrow_line(s.slide.shapes, p0, p1, color, width_pt, name="Arrow")


def annotated_figure(s, source, anchors, box, alt, dims=(), arrows=(), texts=(), size=18):
    """A picture and its labels as one group, the labels placed by fractions of the picture.

    `anchors` is a JSON file of fractions (x from the left, y from the top) written with the
    picture, e.g. by movies/domain_figure.py. `dims` lists (anchor name, label text, colour[,
    label colour]): a dimension line with arrowheads at both ends and its label; a separate label
    colour (e.g. white over atoms) also makes the label bold. `arrows` lists (anchor name,
    label text, colour): its arrows, pointing from the first point to the second, and its label.
    `texts` lists free labels as (text, (fx, fy), colour, bold). Grouped, the labels move and scale
    with the picture in PowerPoint, and the deck check sees one shape instead of many overlaps.
    """
    data = json.loads(anchors.read_text())
    left, top, width, height = figures.fit(box, figures.aspect(source), "center", "top")
    group = s.slide.shapes.add_group_shape()
    picture = group.shapes.add_picture(str(figures.as_image(source, width)), Inches(left), Inches(top), Inches(width), Inches(height))
    props = picture._element.find(qn("p:nvPicPr")).find(qn("p:cNvPr"))
    props.set("descr", alt)
    props.set("name", f"Figure: {source.stem}")

    def at(fxy):
        return left + fxy[0] * width, top + fxy[1] * height

    for name, text, color, *label_color in dims:
        d = data["dims"][name]
        _arrow_line(group.shapes, at(d["p0"]), at(d["p1"]), color, 1.5, head=True, tail=True, name=f"Dimension {name}")
        _point_label(group.shapes, text, at(d["label"]), size, label_color[0] if label_color else color,
                     bold=bool(label_color), name=f"Label {name}")
    for name, text, color in arrows:
        a = data["arrows"][name]
        for p0, p1 in a["lines"]:
            _arrow_line(group.shapes, at(p0), at(p1), color, 2.5, name=f"Arrow {name}")
        _point_label(group.shapes, text, at(a["label"]), size, color, bold=True, name=f"Label {name}")
    for text, fxy, color, bold in texts:
        _point_label(group.shapes, text, at(fxy), size, color, bold=bold, box=(2.6, 0.36), name="Label")
    group.name = f"Annotated figure: {source.stem}"
    return group, (left, top, width, height)


def divider(deck, title, question, chapter, notes):
    """Section divider: the study's title, its question and the chapter it comes from."""
    s = deck.slide("Section Break or Speaker Blue", notes=notes)
    s.title(title)
    s.text(1, question, size=22)
    s.text(12, chapter, size=18)
    return s


def link(shape, target):
    """Make a click on the shape jump to the target slide in the slide show."""
    shape.click_action.target_slide = target.slide
    return shape
