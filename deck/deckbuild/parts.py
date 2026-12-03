"""Ready-made parts for slides, on top of the slide API in slides.py.

    from deckbuild.parts import BLUE, FIG, bullets, cite, label, line_chart, table

Each function takes the slide builder `s` that deck.slide() returns. Boxes are (left, top,
width, height) in inches on a 13.33 x 7.5 in slide; text accepts **bold**, *italic*, _{sub}
and ^{super}, which do not nest. decks/starter.py uses most of them once.
"""

import json

from pptx.chart.data import CategoryChartData, XyChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_MARKER_STYLE
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

from . import figures
from .paths import ASSETS
from .slides import write_runs

FIG = ASSETS / "figures"
MEDIA = ASSETS / "media"

BLUE, RED, YELLOW, TEAL = "354CA1", "CC0035", "F9C80E", "59C3C3"  # SMU's colors, as in the template
GREY, INK = "4C4842", "262626"
LIGHT_BLUE, LIGHT_RED, LIGHT_TEAL = "EEF1F9", "FBEEF1", "EAF7F7"


def cite(s, text, top=6.72, height=0.42):
    """Short-form citations at the foot of the slide, clear of the slide number and logo."""
    return s.textbox(text, box=(1.15, top, 10.2, height), size=12, color=GREY, name="Caption citation")


def bullets(s, items, box, size=20, color=None):
    """Bullet points in a free text box. To fill a layout's placeholder, use s.text(idx, items)."""
    return s.textbox(items, box=box, size=size, color=color, bullets=True)


def label(s, text, box, size=20, color=BLUE, align="left"):
    """A bold heading for part of a slide."""
    return s.textbox(text, box=box, size=size, color=color, align=align, bold=True)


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

    `anchors` is a JSON file of fractions (x from the left, y from the top), for example
    {"dims": {"L": {"p0": [0.1, 0.9], "p1": [0.8, 0.9], "label": [0.45, 0.95]}},
     "arrows": {"q": {"lines": [[[0.2, 0.1], [0.2, 0.3]]], "label": [0.2, 0.05]}}}.

    `dims` lists (anchor name, label text, colour[, label colour]): a dimension line with
    arrowheads at both ends and its label; a separate label colour (e.g. white over a dark
    picture) also makes the label bold. `arrows` lists (anchor name, label text, colour): its
    arrows, pointing from the first point to the second, and its label. `texts` lists free
    labels as (text, (fx, fy), colour, bold). Grouped, the labels move and scale with the
    picture in PowerPoint, and the deck check sees one shape instead of many overlaps.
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


def divider(deck, title, subtitle, source, notes):
    """Section divider: a title, the question or message of the section, and a small line below (a chapter, a paper)."""
    s = deck.slide("Section Break or Speaker Blue", notes=notes)
    s.title(title)
    s.text(1, subtitle, size=22)
    s.text(12, source, size=18)
    return s


def describe(shape, alt):
    """Give a chart, group or other shape its alt text. Pictures and movies take theirs as `alt=`."""
    next(shape._element.iter(qn("p:cNvPr"))).set("descr", alt)
    return shape


def link(shape, target):
    """Make a click on the shape jump to the target slide in the slide show."""
    shape.click_action.target_slide = target.slide
    return shape


def line_chart(s, box, title, categories, series, x_title, y_title, axis=None, major_unit=None, alt=None):
    """A native line chart over a few categories (text labels at equal distances), editable in PowerPoint.

    `series` lists (name, values, colour). `axis` is (minimum, maximum) of the value axis.
    For numbers on the horizontal axis, use xy_chart.
    """
    data = CategoryChartData()
    data.categories = categories
    for name, values, _ in series:
        data.add_series(name, values)
    frame = s.slide.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, *(Inches(v) for v in box), data)
    frame.name = f"Chart: {title}"
    chart = frame.chart
    chart.has_title = True
    chart.chart_title.text_frame.text = title
    chart.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(16)
    chart.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    chart.legend.font.size = Pt(14)
    chart.category_axis.tick_labels.font.size = Pt(14)
    chart.category_axis.has_title = True
    chart.category_axis.axis_title.text_frame.text = x_title
    chart.category_axis.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
    chart.value_axis.tick_labels.font.size = Pt(14)
    chart.value_axis.has_title = True
    chart.value_axis.axis_title.text_frame.text = y_title
    chart.value_axis.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
    if axis:
        chart.value_axis.minimum_scale, chart.value_axis.maximum_scale = axis
    if major_unit:
        chart.value_axis.major_unit = major_unit
    chart.value_axis.has_major_gridlines = True
    chart.value_axis.major_gridlines.format.line.color.rgb = RGBColor.from_string("D9D9D9")
    for plot_series, (_, _, colour) in zip(chart.plots[0].series, series):
        plot_series.smooth = False
        plot_series.format.line.color.rgb = RGBColor.from_string(colour)
        plot_series.format.line.width = Pt(2)
        plot_series.marker.style = XL_MARKER_STYLE.CIRCLE
        plot_series.marker.size = 7
        plot_series.marker.format.fill.solid()
        plot_series.marker.format.fill.fore_color.rgb = RGBColor.from_string(colour)
        plot_series.marker.format.line.color.rgb = RGBColor.from_string(colour)
    if alt:
        describe(frame, alt)
    return frame


def xy_chart(s, box, title, series, x_title, y_title, x_axis=None, y_axis=None, x_unit=None, y_unit=None, size=16, alt=None):
    """A native chart of y against x, both numbers, editable in PowerPoint.

    `series` lists (name, x values, y values, colour, style), with the style "line", "markers" or
    "both". `x_axis` and `y_axis` are (minimum, maximum); `x_unit` and `y_unit` are the distance
    between ticks. Titles accept the inline markup. The legend appears with two or more series.
    For error bars, log axes or many points, place a figure file instead (deck/README.md, "Plots").
    """
    data = XyChartData()
    for name, xs, ys, _, _ in series:
        points = data.add_series(name)
        for x, y in zip(xs, ys, strict=True):
            points.add_data_point(x, y)
    frame = s.slide.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES, *(Inches(v) for v in box), data)
    frame.name = f"Chart: {title or y_title}"
    chart = frame.chart
    chart.font.size = Pt(size)
    for node in chart._chartSpace.iter(qn("c:axId"), qn("c:crossAx")):
        node.set("val", node.get("val").lstrip("-"))  # python-pptx writes negative ids, which the schema forbids
    chart.has_title = bool(title)
    if title:
        write_runs(chart.chart_title.text_frame.paragraphs[0], title, size=size, bold=True)
    chart.has_legend = len(series) > 1
    if chart.has_legend:
        chart.legend.position = XL_LEGEND_POSITION.BOTTOM
        chart.legend.include_in_layout = False
    for axis, axis_title, limits, unit in ((chart.category_axis, x_title, x_axis, x_unit), (chart.value_axis, y_title, y_axis, y_unit)):
        axis.has_title = True
        write_runs(axis.axis_title.text_frame.paragraphs[0], axis_title, size=size)
        if limits:
            axis.minimum_scale, axis.maximum_scale = limits
        if unit:
            axis.major_unit = unit
        axis.has_major_gridlines = True
        axis.major_gridlines.format.line.color.rgb = RGBColor.from_string("D9D9D9")
    for plot_series, (_, _, _, colour, style) in zip(chart.plots[0].series, series):
        rgb = RGBColor.from_string(colour)
        plot_series.smooth = False
        if style == "markers":
            plot_series.format.line.fill.background()
        else:
            plot_series.format.line.color.rgb = rgb
            plot_series.format.line.width = Pt(2.5)
        if style == "line":
            plot_series.marker.style = XL_MARKER_STYLE.NONE
        else:
            plot_series.marker.style = XL_MARKER_STYLE.CIRCLE
            plot_series.marker.size = 8
            plot_series.marker.format.fill.solid()
            plot_series.marker.format.fill.fore_color.rgb = rgb
            plot_series.marker.format.line.color.rgb = rgb
    if alt:
        describe(frame, alt)
    return frame
