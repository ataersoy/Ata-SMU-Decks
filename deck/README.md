# The deck tools

A deck is built as a real PowerPoint file on SMU's official template, `../smu-rules/SMU-2025-Template.pptx`. A Python script describes the slides; the tools here build the `.pptx`, render it to images for review, and check it.

## Commands

Run them in this folder. `DECK` is the name of a module in `decks/`; without it, the starter is built.

```bash
make DECK=defense            # build, render and check
make build DECK=defense      # one step only; also: render, check
make gallery                 # render all 40 template layouts with their placeholder numbers
make snapshot DECK=defense   # keep the current build as build/snapshots/defense_vNN.pptx, with its PDF
make compare DECK=defense    # which slides changed since the last snapshot, and how
```

| Output | What it is |
| --- | --- |
| `build/defense.pptx` | The deck. Open it in PowerPoint. Every deck is at least 41 MB, because the template carries its photos. |
| `build/defense.pdf` | The LibreOffice render of the deck. |
| `build/defense/contact-sheet.png` | All slides on one image. |
| `build/defense/slide-NN.png` | One image per slide, 1600 px wide. |
| `build/layout-gallery/contact-sheet.png` | The template's layouts (`make gallery`). |
| `build/media/<movie>-frames.png` | Six frames across a movie on one image (`python -m deckbuild.media frames`). |

`python` is `~/.local/share/smu-deck/venv/bin/python`.

## Folders

| Path | Contents |
| --- | --- |
| `decks/` | One Python module per deck. `starter.py` is the one to copy. `defense.py` shows a long deck split into parts. |
| `deckbuild/` | The tools: `slides.py` (slide API), `parts.py` (table, chart, panel, citation, divider and so on), `equations.py`, `figures.py`, `media.py`, `render.py`, `check.py`, `compare.py`, `gallery.py`, `selftest.py`, `paths.py`. |
| `assets/figures/`, `assets/media/` | Figures and movies the decks use. Keep a movie under 50 MB: GitHub warns above that and refuses files over 100 MB. |
| `build/` | Everything generated. Ignored by git; safe to delete, except `build/snapshots/` if you still want those. |
| `final/` | Decks handed off to the author. From then on the `.pptx` there is the source of truth. Ignored by git because of its size. |

## Writing slides

```python
from deckbuild.parts import FIG, MEDIA, bullets, cite, label, table
from deckbuild.paths import BUILD
from deckbuild.slides import Deck

deck = Deck(title="...", author="...")
s = deck.slide("Two Content", title="One-line headline", notes="What to say.")
s.text(1, ["A point", (1, "A sub-point"), "With **bold**, *italic*, T_{L} and m^{2}"])
s.figure(FIG / "x.png", placeholder=10, alt="What the figure shows")

s = deck.slide("Title Only", title="Another headline", notes="What to say.")
s.equation(r"q = -k \nabla T", box=(6.3, 1.4, 6.6, 1.0), size=22)
s.movie(MEDIA / "clip.mp4", box=(0.6, 3.0, 12.1, 2.2), alt="What the movie shows")
cite(s, "A. Author et al., Journal, 2026")
deck.save(BUILD / "example.pptx")
```

- A layout is chosen by its name in the template. `make gallery` shows all of them and the number of each placeholder.
- `text(idx, items)` fills a placeholder, so the text takes the template's font, size and color. `textbox()`, `card()` and `caption()` add free shapes; boxes are `(left, top, width, height)` in inches on a 13.33 × 7.5 in slide.
- `figure()` accepts PNG, JPEG and PDF. A PDF figure is turned into a PNG at 300 dpi of its placed size.
- `equation()` turns LaTeX into a native PowerPoint equation, editable in PowerPoint, in Cambria Math. Its fallback, which LibreOffice and so the render show, is the same LaTeX typeset by pdfLaTeX. Cambria Math runs up to about 15 % wider than LaTeX, so give the box that much room; the check enforces it. `equation(..., native=False)` places only the LaTeX picture.
- `movie()` embeds a movie that plays when clicked in the slide show. AVI, MOV, older MPEG-4 video and animated GIFs are converted to H.264 MP4 first (cached in `build/cache/media/`). The poster frame, shown before it plays and in the render, is the frame at `poster_at` seconds (default 0).
- Empty placeholders are removed and the layout's slide number is added when the deck is saved.
- `deck.slides` lists the slides added so far; `parts.link(shape, slide)` makes a click on a shape jump to one of them.

### LaTeX that converts cleanly

Fractions, sums, integrals, roots, matrices, `aligned`, accents, `\text`, `\mathrm` (units too), `\mathbf`, `\mathbb`, `\mathcal`, `\lVert … \rVert`, `\left … \right` and the usual symbols come through unchanged. These do not, and the check reports them:

| Instead of | Write |
| --- | --- |
| `\bm{q}`, `\boldsymbol{q}` (they become upright bold) | `\mathbf{q}` |
| `\dfrac`, `\tfrac` | `\frac` |
| `\begin{cases} … \end{cases}` | `\left\{\begin{matrix} … \end{matrix}\right.` |
| `\underbrace{a+b}_{c}` | `\underset{c}{\underbrace{a+b}}` |
| `\| y \|` | `\lVert y \rVert` |
| `\color{red} x` | a separate equation with `color="CC0035"` |

## What the checks cover

`make check` runs six things and exits with an error if any of them except the third finds one:

1. `validate.py` from `../tools/pptx-skill`, baselined against the template: schema, relationships and content types.
2. A search for leftover template prompt text.
3. `openxml-audit`, as a second opinion. It is advisory. It reports the run properties inside native equations as errors although PowerPoint writes exactly that, so those findings are set aside.
4. A lint: a title too long for its box, or one that PowerPoint will not wrap; a shape past the slide edge; body text under 18 pt or caption text under 12 pt; a picture under 150 dpi at its placed size; a picture or movie without alt text; a slide without notes. Overlapping shapes are reported as warnings.
5. Native equations. Each is read back into LaTeX by pandoc and compared with its source: both are typeset and their pictures overlaid, and their symbols are counted, so a dropped part or one wrong symbol is reported. Upright and italic letters are not compared. Each box must also be 15 % wider than the LaTeX picture.
6. Movies. Each must be H.264 MP4 with AAC or no audio, and embedded, not linked. An animated GIF is an error. The check lists every movie with its size and the slides whose playback the author has to try in PowerPoint.

The checks do not see text overflow inside a placeholder, crowding or a poor layout. Look at the rendered slides for those.

## Limits of the render

The images come from LibreOffice, not PowerPoint. Arial is drawn with Liberation Sans and Georgia with Gelasio, which have the same character widths, so layout, overflow, overlap and missing pictures can be trusted. These cannot be judged from the render and need a look in PowerPoint:

- Native PowerPoint equations. LibreOffice shows the fallback, the LaTeX version, instead; check 5 compares the two.
- Whether movies play, and animations. LibreOffice shows a movie's poster frame.
- The exact place where a line of text breaks. LibreOffice also wraps titles that PowerPoint, following the template, would not; check 4 catches those.
