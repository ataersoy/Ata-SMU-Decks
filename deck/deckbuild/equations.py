"""Equations from LaTeX source.

native_omml    LaTeX -> pandoc -> a native PowerPoint equation (OMML), editable in
               PowerPoint. The default since the author's decision of 2026-11-30.
latex_picture  LaTeX -> pdflatex (standalone) -> transparent PNG. Used as the native
               equation's fallback, which is what LibreOffice and so the render show,
               and on its own for an equation pandoc cannot convert.
roundtrip      The check that a native equation says what its LaTeX says: the OMML is
               read back into LaTeX by pandoc (through a Word file). Both versions are
               typeset and the pictures compared, which catches dropped or regrouped
               parts; and their symbols are counted, which catches one wrong symbol in a
               long equation that the pictures alone would let through. Upright and
               italic letters are not compared: pandoc's Word reader drops the upright style.
"""

import collections
import copy
import hashlib
import os
import re
import subprocess
import zipfile
from pathlib import Path

import pymupdf
from lxml import etree
from PIL import Image, ImageChops

from .paths import CACHE, PANDOC, WORK, texbin

PNG_DPI = 600
BASE_PT = 10.0  # font size of the standalone document
SOURCE_PREFIX = "Equation (LaTeX): "  # alt text of the fallback picture; the check reads the source from it
SLACK = 1.15  # Cambria Math in PowerPoint runs up to about 15 % wider than the LaTeX picture
MATCH_OVERLAP = 0.85  # round trip: share of ink the two pictures have in common
MATCH_WIDTH = 0.05  # round trip: largest relative difference in width
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
STYLE = re.compile(r"\\(?:mathrm|textrm|text|operatorname|mathit|mathnormal|mathup)\s*\{((?:[^{}]|\{[^{}]*\})*)\}")
# Symbol count: what pandoc may write differently without changing the equation.
EQUIVALENT = {
    r"\lvert": "|", r"\rvert": "|", r"\vert": "|", r"\lVert": r"\|", r"\rVert": r"\|", r"\lbrack": "[", r"\rbrack": "]",
    r"\lbrace": r"\{", r"\rbrace": r"\}", r"\to": r"\rightarrow", r"\le": r"\leq", r"\ge": r"\geq",
    r"\ne": r"\neq", r"\dots": r"\ldots", r"\prime": "'",
}
IGNORED = {
    "{", "}", "^", "_", "&", r"\left", r"\right", r"\big", r"\Big", r"\bigg", r"\Bigg",
    r"\,", r"\;", r"\:", r"\!", r"\ ", r"\quad", r"\qquad", r"\displaystyle", r"\limits", r"\nolimits",
}

PREAMBLE = r"""\documentclass[border=1pt]{standalone}
\usepackage{amsmath,amssymb,bm}
\usepackage{newtxtext,newtxmath}
\usepackage{xcolor}
"""


def latex_picture(tex: str, color: str = "000000"):
    """Return (png_path, width_pt, height_pt) of the equation at 10 pt."""
    source = (
        PREAMBLE
        + "\\begin{document}\n"
        + f"\\color[HTML]{{{color}}}$\\displaystyle {tex}$\n"
        + "\\end{document}\n"
    )
    key = hashlib.sha1(source.encode()).hexdigest()[:12]
    out = CACHE / "equations" / f"eq-{key}.png"
    pdf = CACHE / "equations" / f"eq-{key}.pdf"
    if not (out.exists() and pdf.exists()):
        work = WORK / "equations" / key
        work.mkdir(parents=True, exist_ok=True)
        (work / "eq.tex").write_text(source, encoding="utf-8")
        env = dict(os.environ, PATH=f"{texbin()}:{os.environ['PATH']}")
        run = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "eq.tex"],
            cwd=work, env=env, capture_output=True, text=True, timeout=120,
        )
        if run.returncode != 0 or not (work / "eq.pdf").exists():
            raise RuntimeError(f"LaTeX failed for equation: {tex}\n{run.stdout[-1500:]}")
        out.parent.mkdir(parents=True, exist_ok=True)
        pdf.write_bytes((work / "eq.pdf").read_bytes())
        with pymupdf.open(pdf) as doc:
            doc[0].get_pixmap(dpi=PNG_DPI, alpha=True).save(out)
    with pymupdf.open(pdf) as doc:
        rect = doc[0].rect
        return out, rect.width, rect.height


def native_omml(tex: str) -> str:
    """Return the <a14:m>...</a14:m> XML of a PowerPoint equation for this LaTeX."""
    key = hashlib.sha1(tex.encode()).hexdigest()[:12]
    cached = CACHE / "equations" / f"omml-{key}.xml"
    if cached.exists():
        return cached.read_text(encoding="utf-8")
    work = WORK / "equations" / f"omml-{key}"
    work.mkdir(parents=True, exist_ok=True)
    (work / "eq.md").write_text(f"# x\n\n$$ {tex} $$\n", encoding="utf-8")
    subprocess.run([str(PANDOC), "eq.md", "-o", "eq.pptx"], cwd=work, check=True, timeout=120)
    with zipfile.ZipFile(work / "eq.pptx") as z:
        slides = sorted(n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n))
        xml = z.read(slides[-1]).decode("utf-8")
    match = re.search(r"<a14:m>.*?</a14:m>", xml, re.S)
    if not match:
        raise RuntimeError(f"pandoc produced no native equation for: {tex}")
    cached.parent.mkdir(parents=True, exist_ok=True)
    cached.write_text(match.group(0), encoding="utf-8")
    return match.group(0)


# -- round trip ------------------------------------------------------------------


def _seed_docx() -> Path:
    """A one-equation Word file made by pandoc, into which an equation is put to read it back."""
    seed = CACHE / "equations" / "seed.docx"
    if not seed.exists():
        work = WORK / "equations" / "seed"
        work.mkdir(parents=True, exist_ok=True)
        (work / "seed.md").write_text("$$x$$\n", encoding="utf-8")
        subprocess.run([str(PANDOC), "seed.md", "-o", "seed.docx"], cwd=work, check=True, timeout=120)
        seed.parent.mkdir(parents=True, exist_ok=True)
        seed.write_bytes((work / "seed.docx").read_bytes())
    return seed


def omml_to_latex(math_para) -> str:
    """The LaTeX pandoc reads back from an <m:oMathPara> element (PowerPoint's run properties removed)."""
    math_para = copy.deepcopy(math_para)
    for node in list(math_para.iter(f"{{{A_NS}}}rPr")):
        node.getparent().remove(node)
    etree.cleanup_namespaces(math_para)
    xml = etree.tostring(math_para, encoding="unicode")
    with zipfile.ZipFile(_seed_docx()) as z:
        parts = {name: z.read(name) for name in z.namelist()}
    document = parts["word/document.xml"].decode("utf-8")
    parts["word/document.xml"] = re.sub(r"<m:oMathPara\b.*?</m:oMathPara>", lambda _: xml, document, count=1, flags=re.S).encode("utf-8")
    work = WORK / "equations" / ("roundtrip-" + hashlib.sha1(xml.encode()).hexdigest()[:12])
    work.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(work / "eq.docx", "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in parts.items():
            z.writestr(name, data)
    result = subprocess.run([str(PANDOC), "eq.docx", "-t", "latex"], cwd=work, capture_output=True, text=True, check=True, timeout=120)
    back = re.sub(r"^\\\[|\\\]$", "", result.stdout.strip())
    return back.removesuffix("\\ ").strip()  # pandoc ends cases with "\ ", which strip() would cut to "\"


def plain(tex: str) -> str:
    """The LaTeX with \\mathrm{...}, \\text{...} and similar unwrapped."""
    while True:
        unwrapped = STYLE.sub(r" \1", tex)  # the space keeps \quad\text{for} from becoming \quadfor
        if unwrapped == tex:
            return tex
        tex = unwrapped


def _ink(tex):
    png, _, _ = latex_picture(tex)
    with Image.open(png) as im:
        return im.getchannel("A").point(lambda v: 255 if v > 60 else 0).convert("1")


def similarity(tex_a: str, tex_b: str):
    """(overlap, width difference) of two equations typeset by LaTeX, upright/italic ignored."""
    a, b = _ink(plain(tex_a)), _ink(plain(tex_b))
    width, height = min(a.width, b.width), min(a.height, b.height)
    a_crop, b_crop = a.crop((0, 0, width, height)), b.crop((0, 0, width, height))
    common = ImageChops.logical_and(a_crop, b_crop).histogram()[255]
    either = ImageChops.logical_or(a_crop, b_crop).histogram()[255]
    return common / max(either, 1), abs(a.width - b.width) / a.width


def symbols(tex: str) -> collections.Counter:
    """How often each symbol occurs, ignoring order, grouping, spacing and upright/italic."""
    found = collections.Counter()
    for token in re.findall(r"\\[A-Za-z]+|\\.|\S", plain(tex)):
        token = EQUIVALENT.get(token, token)
        if token not in IGNORED:
            found[token] += 1
    return found


def roundtrip(tex: str, math_para):
    """For a native equation and its LaTeX source: (LaTeX read back, overlap, width
    difference, symbols missing from the equation, symbols extra in it, matches)."""
    back = omml_to_latex(math_para)
    overlap, width = similarity(tex, back)
    source, native = symbols(tex), symbols(back)
    missing, extra = source - native, native - source
    matches = overlap >= MATCH_OVERLAP and width <= MATCH_WIDTH and not missing and not extra
    return back, overlap, width, missing, extra, matches
