# Defense deck

The deck is built as a real PowerPoint file on SMU's official template, `../smu-rules/SMU-2025-Template.pptx`. A Python script describes the slides; the tools here build the `.pptx`, render it to images for review, and check it.

## Quick start

```bash
bash ../tools/setup_env.sh    # once: installs the toolchain under ~/.local/share/defense-deck
make                          # build, render and check decks/test_run.py
make DECK=media_trial         # the same for decks/media_trial.py
```

| Output | What it is |
| --- | --- |
| `build/test-run.pptx` | The deck. Open it in PowerPoint. About 41 MB, because the template carries its photos. |
| `build/test-run.pdf` | The LibreOffice render of the deck. |
| `build/test-run/contact-sheet.png` | All slides on one image. |
| `build/test-run/slide-NN.png` | One image per slide, 1600 px wide. |
| `build/layout-gallery/contact-sheet.png` | All 40 template layouts with their placeholder numbers (`make gallery`). |
| `build/media/<movie>-frames.png` | Six frames across a movie on one image (`python -m deckbuild.media frames`). |

`make snapshot` keeps the current build as `build/snapshots/test-run_vNN.pptx` with its PDF.

## Folders

| Path | Contents |
| --- | --- |
| `decks/` | One Python module per deck. `test_run.py` is the 5-slide trial; `media_trial.py` is a 2-slide movie playback trial. |
| `deckbuild/` | The builder: `slides.py` (slide API), `equations.py`, `media.py`, `figures.py`, `render.py`, `check.py`, `gallery.py`, `paths.py`. |
| `assets/figures/` | Figures copied from the dissertation. |
| `assets/media/` | Movies that are in no old deck, if any. Ignored by git: movies are large. Movies from the old decks are read from them directly (`media.from_deck`). |
| `build/` | Everything generated. Ignored by git; safe to delete. |
| `final/` | Decks handed off to the author. From then on the `.pptx` there is the source of truth. |

## Writing slides

```python
from deckbuild import media
from deckbuild.slides import Deck

deck = Deck(title="...", author="...")
s = deck.slide("Two Content", title="One-line headline", notes="What to say.")
s.text(1, ["A point", (1, "A sub-point"), "With **bold**, *italic*, T_{L} and m^{2}"])
s.figure("assets/figures/x.png", placeholder=10, alt="What the figure shows")
s.equation(r"q = -k \nabla T", box=(6.3, 1.4, 6.6, 1.0), size=22)
s.movie(media.from_deck("proposal25", 11), box=(0.6, 1.0, 12.1, 2.2), alt="What the movie shows")
deck.save("build/example.pptx")
```

- A layout is chosen by its name in the template. `make gallery` shows all of them and the number of each placeholder.
- `text(idx, items)` fills a placeholder, so the text takes the template's font, size and colour. `textbox()`, `card()` and `caption()` add free shapes; boxes are `(left, top, width, height)` in inches on a 13.33 × 7.5 in slide.
- `figure()` accepts PNG, JPEG and PDF. A PDF figure is turned into a PNG at 300 dpi of its placed size.
- `equation()` turns LaTeX into a native PowerPoint equation, editable in PowerPoint, in Cambria Math. Its fallback, which LibreOffice and so the render show, is the same LaTeX typeset by the dissertation's TeX Live. Cambria Math runs up to about 15 % wider than LaTeX, so give the box that much room; `make check` enforces it. `equation(..., native=False)` places only the LaTeX picture.
- `movie()` embeds a movie that plays when clicked in the slide show. AVI, MOV, older MPEG-4 video and animated GIFs are converted to H.264 MP4 first (about 10 to 25 s each, cached in `build/cache/media/`). The poster frame, shown before it plays and in the render, is the frame at `poster_at` seconds (default 0).
- `python -m deckbuild.media list [id]` lists the movies and GIFs in the catalogued decks, with `--probe` for codecs. `python -m deckbuild.media frames <id> <slide>` writes six frames across one movie to a single image, the cheap way to see what it shows.
- Empty placeholders are removed and the layout's slide number is added when the deck is saved.

## What the checks cover

`make check` runs six things and exits with an error if any of them except the third finds one:

1. The pptx skill's `validate.py`, baselined against the template: schema, relationships and content types.
2. A search for leftover template prompt text.
3. `openxml-audit`, as a second opinion. It is advisory. It reports the run properties inside native equations as errors although PowerPoint writes exactly that, so those findings are set aside.
4. A lint: a title too long for its box, or one that PowerPoint will not wrap; a shape past the slide edge; body text under 18 pt or caption text under 12 pt; a picture under 150 dpi at its placed size; a picture or movie without alt text; a slide without notes. Overlapping shapes are reported as warnings.
5. Native equations. Each is read back into LaTeX by pandoc and compared with its source: both are typeset and their pictures overlaid, and their symbols are counted, so a dropped part or one wrong symbol is reported. Upright and italic letters are not compared. Each box must also be 15 % wider than the LaTeX picture.
6. Movies. Each must be H.264 MP4 with AAC or no audio, and embedded, not linked. An animated GIF is an error. The check lists every movie with its size and the slides whose playback the author has to try in PowerPoint.

The checks do not see text overflow inside a box, crowding or a poor layout. Look at the rendered slides for those.

## Limits of the render

The images come from LibreOffice, not PowerPoint. Arial is drawn with Liberation Sans and Georgia with Gelasio, which have the same character widths, so layout, overflow, overlap and missing pictures can be trusted. These cannot be judged from the render and need a look in PowerPoint:

- Native PowerPoint equations. LibreOffice shows the fallback, the LaTeX version, instead; check 5 compares the two.
- Whether movies play, and animations. LibreOffice shows a movie's poster frame.
- The exact place where a line of text breaks. LibreOffice also wraps titles that PowerPoint, following the template, would not; check 4 catches those.
