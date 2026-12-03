"""Compare the merged defense deck with its sources and check the index links (task017).

Run from deck/: ~/.local/share/defense-deck/venv/bin/python -I ../tasks/task017-merge-backup-slides/check_merge.py <before>

<before> holds the builds from before the merge: <name>.pptx and the folder <name>/ of renders, for
the defense deck (defense_v10) and the standalone decks. Slides are paired by title. A pair must have
the same notes and alt text, and the same render outside the slide number and the "Index" link.
"""

import sys
from pathlib import Path

import numpy as np
from PIL import Image
from pptx import Presentation
from pptx.oxml.ns import qn

before, build = Path(sys.argv[1]), Path("build")
STANDALONE = ["backup-md-continuum", "backup-nanopump-steady", "backup-leb-geometry", "backup-chapman-enskog", "backup-heos", "backup-tst"]


def read(pptx, renders):
    out = []
    for i, slide in enumerate(Presentation(str(pptx)).slides, 1):
        title = slide.shapes.title.text_frame.text if slide.shapes.title else ""
        alt = sorted(e.get("descr") for e in slide._element.iter(qn("p:cNvPr")) if e.get("descr"))
        out.append({"n": i, "title": title, "notes": slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else "",
                    "alt": alt, "png": renders / f"slide-{i:02d}.png", "slide": slide})
    return out


def differs(a, b):
    """The box of differing pixels outside the bottom-left corner (slide number, Index link), or None."""
    p, q = (np.asarray(Image.open(v["png"]).convert("RGB")).astype(int) for v in (a, b))
    d = np.abs(p - q).max(axis=2) > 8
    h, w = d.shape
    d[int(h * 0.9):, : int(w * 0.075)] = False
    ys, xs = np.nonzero(d)
    return (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else None


new = read(build / "defense.pptx", build / "defense")
sources = {}
for name in ["defense", *STANDALONE]:
    for s in read(before / f"{name}.pptx", before / name):
        assert s["title"] not in sources, s["title"]
        sources[s["title"]] = (name, s)
problems, fresh = [], []
for s in new:
    if s["title"] not in sources:
        fresh.append((s["n"], s["title"]))
        continue
    name, old = sources.pop(s["title"])
    if s["n"] <= 48 and (name, old["n"]) != ("defense", s["n"]):
        problems.append(f"slide {s['n']} moved")
    for key in ("notes", "alt"):
        if s[key] != old[key]:
            problems.append(f"slide {s['n']} {s['title']!r}: {key} differ")
    box = differs(old, s)
    if box:
        problems.append(f"slide {s['n']} {s['title']!r}: render differs at {box}")
print(len(new), "slides; new:", fresh)
print("sources missing from the merged deck:", list(sources))
print("differences:", *(problems or ["none"]), sep="\n  ")

number = {s["slide"].part.partname: s for s in new}
index = next(s for s in new if s["title"] == "Backup slides")
linked = []
print("index links:")
for shape in index["slide"].shapes:
    if shape.name == "Index entry":
        target = number[shape.click_action.target_slide.part.partname]
        linked.append(target["n"])
        print(f"  {shape.text_frame.text:46s} -> {target['n']}  {target['title']}")
content = [s["n"] for s in new if s["n"] > index["n"] and s["slide"].slide_layout.name == "Title Only"]
assert sorted(linked) == content, (sorted(linked), content)
for n in content:
    back = [x for x in new[n - 1]["slide"].shapes if x.name == "Caption index link"]
    assert len(back) == 1 and back[0].click_action.target_slide.part.partname == index["slide"].part.partname, n
print(f"every one of the {len(content)} backup slides is on the index once and links back to it")

for name in STANDALONE:
    a, b = read(before / f"{name}.pptx", before / name), read(build / f"{name}.pptx", build / name)
    same = len(a) == len(b) and all(x["title"] == y["title"] and x["notes"] == y["notes"] and differs(x, y) is None for x, y in zip(a, b))
    print(f"standalone {name}: {'unchanged' if same else 'CHANGED'}")
