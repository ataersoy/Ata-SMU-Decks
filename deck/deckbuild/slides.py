"""A small API for building slides on the SMU template.

    deck = Deck()
    s = deck.slide("Two Content", title="...", notes="...")
    s.text(1, ["first point", (1, "a sub-point")])
    s.figure(path, placeholder=10, alt="...")
    s.equation(r"q = -k \\nabla T", box=(...))           # native PowerPoint equation
    s.movie("clip.avi", box=(...), alt="...")            # click to play
    deck.save(path)

Text goes into the layout's own placeholders, so it inherits the template's fonts,
sizes and colours. Boxes are (left, top, width, height) in inches.

Inline markup in any text: **bold**, *italic*, _{subscript}, ^{superscript}. It does not nest:
for bold text with a subscript, write the text without ** and pass bold=True.
"""

import re
import uuid
from html import escape
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, PP_PLACEHOLDER
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

from . import equations, figures, media
from .paths import TEMPLATE

NS = (
    'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
)
MARKUP = re.compile(r"(\*\*.+?\*\*|\*.+?\*|_\{.+?\}|\^\{.+?\})")
FRAME_TYPES = (PP_PLACEHOLDER.SLIDE_NUMBER, PP_PLACEHOLDER.DATE, PP_PLACEHOLDER.FOOTER)
ALIGN = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}


def _tokens(text):
    """Yield (text, bold, italic, baseline) for each run of marked-up text."""
    for part in MARKUP.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            yield part[2:-2], True, False, None
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            yield part[1:-1], False, True, None
        elif part.startswith("_{"):
            yield part[2:-1], False, False, "-25000"
        elif part.startswith("^{"):
            yield part[2:-1], False, False, "30000"
        else:
            yield part, False, False, None


def write_runs(paragraph, text, size=None, color=None, bold=None, font=None):
    """Write marked-up text into an empty paragraph."""
    for chunk, is_bold, is_italic, baseline in _tokens(text):
        run = paragraph.add_run()
        run.text = chunk
        if is_bold or bold:
            run.font.bold = True
        if is_italic:
            run.font.italic = True
        if size:
            run.font.size = Pt(size)
        if color:
            run.font.color.rgb = RGBColor.from_string(color)
        if font:
            run.font.name = font
        if baseline:
            run._r.get_or_add_rPr().set("baseline", baseline)


def write_paragraphs(text_frame, items, size=None, color=None, font=None, bold=None):
    """items: strings, or (level, string) pairs for indented points."""
    first = True
    for item in items:
        level, text = item if isinstance(item, tuple) else (0, item)
        paragraph = text_frame.paragraphs[0] if first else text_frame.add_paragraph()
        first = False
        if level:
            paragraph.level = level
        write_runs(paragraph, text, size=size, color=color, font=font, bold=bold)


def add_bullet(paragraph, size):
    """Give a text-box paragraph the template's own bullet: indent, line and paragraph spacing."""
    paragraph.line_spacing = 0.95
    paragraph.space_after = Pt(size * 0.74)
    props = paragraph._p.get_or_add_pPr()
    props.set("marL", "168275")
    props.set("indent", "-168275")
    etree.SubElement(props, qn("a:buFont")).set("typeface", "Arial")
    etree.SubElement(props, qn("a:buChar")).set("char", "•")


class Deck:
    def __init__(self, template: Path = TEMPLATE, title: str = "", author: str = ""):
        self.prs = Presentation(str(template))
        self._drop_template_slides()
        self.width = self.prs.slide_width / 914400
        self.height = self.prs.slide_height / 914400
        self.layouts = {layout.name: layout for layout in self.prs.slide_layouts}
        self.slides = []
        self.prs.core_properties.title = title
        self.prs.core_properties.author = author

    def _drop_template_slides(self):
        id_list = self.prs.slides._sldIdLst
        for slide_id in list(id_list):
            self.prs.part.drop_rel(slide_id.rId)
            id_list.remove(slide_id)

    def slide(self, layout: str, title: str = None, notes: str = None) -> "SlideBuilder":
        if layout not in self.layouts:
            raise KeyError(f"No layout named {layout!r}. Available: {sorted(self.layouts)}")
        slide = self.prs.slides.add_slide(self.layouts[layout])
        builder = SlideBuilder(self, slide)
        if title is not None:
            builder.title(title)
        if notes:
            slide.notes_slide.notes_text_frame.text = notes.strip()
        self.slides.append(builder)
        return builder

    def save(self, path: Path):
        for builder in self.slides:
            builder.finish()
        path.parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(str(path))


class SlideBuilder:
    def __init__(self, deck: Deck, slide):
        self.deck = deck
        self.slide = slide
        self._finished = False

    # -- placeholders -------------------------------------------------------

    def placeholder(self, idx: int):
        for shape in self.slide.placeholders:
            if shape.placeholder_format.idx == idx:
                return shape
        have = [(p.placeholder_format.idx, p.name) for p in self.slide.placeholders]
        raise KeyError(f"Layout {self.slide.slide_layout.name!r} has no placeholder {idx}; it has {have}")

    def box(self, idx: int):
        """The placeholder's position and size, in inches."""
        shape = self.placeholder(idx)
        return tuple(v / 914400 for v in (shape.left, shape.top, shape.width, shape.height))

    def remove(self, idx: int):
        shape = self.placeholder(idx)
        shape._element.getparent().remove(shape._element)

    def title(self, text: str, size=None):
        frame = self.slide.shapes.title.text_frame
        # SMU's master sets titles to wrap="none". PowerPoint honours it and runs a long
        # title off the slide; LibreOffice wraps anyway, so the render would not show it.
        frame.word_wrap = True
        write_runs(frame.paragraphs[0], text, size=size)

    def text(self, idx: int, items, size=None, space_after=None):
        """Fill a placeholder with one paragraph per item. space_after (pt) overrides the template's gap."""
        if isinstance(items, str):
            items = [items]
        frame = self.placeholder(idx).text_frame
        frame.word_wrap = True  # never inherit wrap="none" (see title())
        write_paragraphs(frame, items, size=size)
        if space_after is not None:
            for paragraph in frame.paragraphs:
                paragraph.space_after = Pt(space_after)

    bullets = text

    # -- free shapes --------------------------------------------------------

    def textbox(self, items, box, size=16, color=None, align="left", anchor="top", name=None, font=None, bullets=False, bold=None):
        if isinstance(items, str):
            items = [items]
        shape = self.slide.shapes.add_textbox(*(Inches(v) for v in box))
        frame = shape.text_frame
        frame.word_wrap = True
        frame.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE, "bottom": MSO_ANCHOR.BOTTOM}[anchor]
        write_paragraphs(frame, items, size=size, color=color, font=font, bold=bold)
        for paragraph in frame.paragraphs:
            paragraph.alignment = ALIGN[align]
            if bullets:
                add_bullet(paragraph, size)
        if name:
            shape.name = name
        return shape

    def card(self, box, heading, body, fill="EEF1F9", heading_color="354CA1", heading_size=20, body_size=18):
        """A tinted rounded panel with a bold heading and body text."""
        shape = self.slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, *(Inches(v) for v in box))
        shape.adjustments[0] = 0.08
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor.from_string(fill)
        shape.line.fill.background()
        shape.shadow.inherit = False
        shape.name = "Card"
        frame = shape.text_frame
        frame.word_wrap = True
        frame.vertical_anchor = MSO_ANCHOR.TOP
        for side, margin in (("margin_left", 0.28), ("margin_right", 0.28), ("margin_top", 0.22), ("margin_bottom", 0.2)):
            setattr(frame, side, Inches(margin))
        write_runs(frame.paragraphs[0], heading, size=heading_size, color=heading_color, bold=True)
        frame.paragraphs[0].space_after = Pt(6)
        paragraph = frame.add_paragraph()
        write_runs(paragraph, body, size=body_size, color="000000")
        for paragraph in frame.paragraphs:
            paragraph.alignment = PP_ALIGN.LEFT
        return shape

    def caption(self, text, box, size=12, color="4C4842", align="left"):
        return self.textbox(text, box, size=size, color=color, align=align, name="Caption")

    def figure(self, source, box=None, placeholder=None, alt="", align="center", valign="middle", flatten="FFFFFF"):
        """Place a picture (PNG, JPEG or PDF) as large as fits the box, keeping its shape.

        A transparent picture is flattened onto `flatten` (a hex colour); pass None on
        a coloured or photo background to keep its transparency.
        """
        source = Path(source)
        if placeholder is not None:
            box = self.box(placeholder)
            self.remove(placeholder)
        left, top, width, height = figures.fit(box, figures.aspect(source), align, valign)
        image = figures.as_image(source, width, flatten)
        picture = self.slide.shapes.add_picture(str(image), Inches(left), Inches(top), Inches(width), Inches(height))
        self._describe(picture, alt, f"Figure: {source.stem}")
        return picture

    def equation(self, tex, box, size=24, color="000000", align="center", native=True):
        """An equation from LaTeX source, at `size` pt, inside the box.

        native=True (the default): an editable PowerPoint equation, converted from the
        LaTeX by pandoc. LibreOffice cannot draw PowerPoint equations and shows the
        fallback, the same equation typeset by LaTeX, so the render shows the LaTeX look.
        `make check` reads each native equation back into LaTeX and compares the two,
        and checks that the box is 15 % wider than the LaTeX picture, because PowerPoint's
        Cambria Math runs wider than LaTeX's fonts.

        native=False: only the LaTeX picture, for an equation pandoc cannot convert.
        """
        image, width_pt, height_pt = equations.latex_picture(tex, color)
        scale = size / equations.BASE_PT
        if not native:
            width, height = width_pt * scale / 72, height_pt * scale / 72
            left, top, box_w, box_h = box
            if width > box_w or height > box_h:
                left, top, width, height = figures.fit(box, width / height, align)
            else:
                left = {"left": left, "right": left + box_w - width}.get(align, left + (box_w - width) / 2)
                top = top + (box_h - height) / 2
            picture = self.slide.shapes.add_picture(str(image), Inches(left), Inches(top), Inches(width), Inches(height))
            self._describe(picture, equations.SOURCE_PREFIX + tex, "Equation")
            return picture

        math = equations.native_omml(tex)
        justify = {"left": "left", "right": "right"}.get(align, "centerGroup")  # as PowerPoint writes it
        math = re.sub(r'<m:jc m:val="[^"]*"\s*/>', f'<m:jc m:val="{justify}"/>', math)
        fill = f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>' if color else ""
        run_props = (
            f'<a:rPr lang="en-US" sz="{int(size * 100)}" i="1">{fill}'
            '<a:latin typeface="Cambria Math" panose="02040503050406030204" pitchFamily="18" charset="0"/>'
            "</a:rPr>"
        )
        math = re.sub(r"(<m:r>)(<m:rPr>.*?</m:rPr>)?", lambda m: m.group(1) + (m.group(2) or "") + run_props, math, flags=re.S)
        paragraph_props = {"left": '<a:pPr algn="l"/>', "right": '<a:pPr algn="r"/>'}.get(align, "")
        _, rel_id = self.slide.part.get_or_add_image_part(str(image))
        pic_w, pic_h = int(Inches(width_pt * scale / 72)), int(Inches(height_pt * scale / 72))
        shape_id = self.slide.shapes._next_shape_id
        left, top, width, height = (int(Inches(v)) for v in box)
        pic_left = {"left": left, "right": left + width - pic_w}.get(align, left + (width - pic_w) // 2)
        name = f"Equation {shape_id}"
        xml = (
            f'<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" {NS}>'
            '<mc:Choice xmlns:a14="http://schemas.microsoft.com/office/drawing/2010/main" Requires="a14">'
            f'<p:sp><p:nvSpPr><p:cNvPr id="{shape_id}" name="{name}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{left}" y="{top}"/><a:ext cx="{width}" cy="{height}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
            '<p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" rtlCol="0" anchor="ctr"><a:noAutofit/></a:bodyPr>'
            f"<a:lstStyle/><a:p>{paragraph_props}{math}</a:p></p:txBody></p:sp>"
            "</mc:Choice><mc:Fallback>"
            f'<p:pic><p:nvPicPr><p:cNvPr id="{shape_id}" name="{name}" descr="{escape(equations.SOURCE_PREFIX + tex, quote=True)}"/>'
            "<p:cNvPicPr/><p:nvPr/></p:nvPicPr>"
            f'<p:blipFill><a:blip r:embed="{rel_id}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
            f'<p:spPr><a:xfrm><a:off x="{pic_left}" y="{top + (height - pic_h) // 2}"/>'
            f'<a:ext cx="{pic_w}" cy="{pic_h}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>'
            "</mc:Fallback></mc:AlternateContent>"
        )
        self.slide.shapes._spTree.append(parse_xml(xml))

    def movie(self, source, box, alt, poster_at=0.0, align="center", valign="middle"):
        """A movie that plays when clicked in the slide show, as large as fits the box.

        `source` is a movie or GIF file, for example MEDIA / "clip.mp4" or media.from_deck("my-talk", 11).
        Anything that is not already H.264/AAC MP4 is converted first (media.prepare).
        The poster frame, shown before the movie plays and in the render, is the frame
        at `poster_at` seconds. Whether it plays can only be checked in PowerPoint.
        """
        clip = media.prepare(source)
        video = media.probe(clip)["video"]
        left, top, width, height = figures.fit(box, video["width"] / video["height"], align, valign)
        still = media.poster(clip, poster_at)
        movie = self.slide.shapes.add_movie(
            str(clip), Inches(left), Inches(top), Inches(width), Inches(height),
            poster_frame_image=str(still), mime_type="video/mp4",
        )
        self._describe(movie, alt, f"Movie: {Path(source).stem}")
        return movie

    # -- finishing ----------------------------------------------------------

    @staticmethod
    def _describe(picture, alt, name):
        props = picture._element.find(qn("p:nvPicPr")).find(qn("p:cNvPr"))
        props.set("descr", alt)
        props.set("name", name)

    def _add_slide_number(self):
        def is_number(shape):
            return shape.placeholder_format.type == PP_PLACEHOLDER.SLIDE_NUMBER

        if any(is_number(p) for p in self.slide.placeholders):
            return
        source = next((p for p in self.slide.slide_layout.placeholders if is_number(p)), None)
        if source is None:
            return
        ph = source._element.find(".//" + qn("p:ph"))
        attrs = " ".join(f'{key}="{value}"' for key, value in ph.attrib.items())
        shape_id = self.slide.shapes._next_shape_id
        field_id = "{" + str(uuid.uuid4()).upper() + "}"
        xml = (
            f"<p:sp {NS}><p:nvSpPr>"
            f'<p:cNvPr id="{shape_id}" name="Slide Number Placeholder {shape_id - 1}"/>'
            '<p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
            f"<p:nvPr><p:ph {attrs}/></p:nvPr></p:nvSpPr><p:spPr/>"
            "<p:txBody><a:bodyPr/><a:lstStyle/><a:p>"
            f'<a:fld id="{field_id}" type="slidenum"><a:rPr lang="en-US"/><a:t>‹#›</a:t></a:fld>'
            '<a:endParaRPr lang="en-US"/></a:p></p:txBody></p:sp>'
        )
        self.slide.shapes._spTree.append(parse_xml(xml))

    def finish(self):
        """Remove placeholders left empty and add the layout's slide number."""
        if self._finished:
            return
        self._finished = True
        for shape in list(self.slide.placeholders):
            if shape.placeholder_format.type in FRAME_TYPES:
                continue
            if shape.has_text_frame and not shape.text_frame.text.strip():
                shape._element.getparent().remove(shape._element)
        self._add_slide_number()
