# Deck workspace: agent instructions

## What this workspace is

This repository holds Ahmet Ata Ersoy's slide decks on SMU's official PowerPoint template, and the tools that build them. A Python script describes a deck; the tools turn it into a real `.pptx`, render it to images and check it. It contains the complete PhD defense deck (`deck/decks/defense.py`, defense on 2026-12-03) and a starter for new decks (`deck/decks/starter.py`).

| Read this | For |
| --- | --- |
| `deck/README.md` | How slides are written, what each tool does, what the checks cover, LaTeX that converts cleanly |
| `smu-rules/SMU-defense-rules.md` | SMU's brand facts (colors, fonts, logo), and the defense's rules and dates |
| `tasks/README.md` | How larger pieces of work are recorded, and what the old records are |
| `README.md` | Setting up a new machine |

## Read-only material

- `smu-rules/` and `reference/` are source material. Never modify, rename or re-save anything in them. In particular, never write to `smu-rules/SMU-2025-Template.pptx`: the builder opens it and saves the result elsewhere.
- `tools/pptx-skill/` is an unmodified copy of a third-party skill. Use its scripts; do not edit them.
- To reuse a figure, copy it into `deck/assets/figures/` and use the copy. To reuse a movie from an old deck in `reference/`, use `media.from_deck(<catalog id>, <slide>)`, which reads the deck without changing it.

## Toolchain

`bash tools/setup_env.sh` installs everything without root under `~/.local/share/smu-deck/` and is safe to rerun; `bash tools/setup_env.sh --test` checks an existing install by building, rendering and checking a small deck. The pieces are a Python 3.12 environment (`python-pptx`, PyMuPDF, matplotlib, and ffmpeg from `imageio-ffmpeg`), LibreOffice, the Gelasio fonts with a private fontconfig file, pandoc, and a small TeX Live if the machine has no suitable LaTeX. There is no `ffprobe`; `deckbuild/media.py` reads what `ffmpeg -i` prints.

- Run the tools with `~/.local/share/smu-deck/venv/bin/python` from `deck/`, or through `make`.
- Run LibreOffice only through `~/.local/share/smu-deck/bin/soffice`. It sets the private font configuration, keeps the LibreOffice profile on local disk and applies a timeout.
- LaTeX and LibreOffice work in `/tmp/<user>-smu-deck/`. Two builds at the same time, also from two sessions, must not share it: start the second with `SMU_DECK_WORK=/tmp/<another folder> make ...`.
- Do not install anything system-wide or into the user-wide font configuration.

## Building and checking

From `deck/`: `make DECK=<module>` builds `build/<name>.pptx` from `decks/<module>.py`, renders it and checks it (`<name>` is the module's name with hyphens). Without `DECK` it builds the starter. `make gallery` renders all 40 template layouts with their placeholder numbers. `make snapshot` keeps the current build, and `make compare` lists the slides that changed since the last snapshot.

After every change to a deck:

1. Run `make DECK=<module>`. The check must report 0 errors. Warnings about text laid over a card or a colored box are expected; look at the others.
2. Read every changed slide's PNG in `deck/build/<name>/`. The checks cannot see text that overflows a placeholder, a table or a group, nor crowding or an ugly layout; only the render can.
3. Fix what you find and repeat.
4. For a small change to a long deck, run `make compare DECK=<module>` and confirm that only the slides you meant to change did.

What the render can and cannot tell you: it comes from LibreOffice, not PowerPoint. Arial is drawn with Liberation Sans and Georgia with Gelasio, which have the same character widths, so layout, overlap, overflow and missing pictures are trustworthy. Native PowerPoint equations, movie playback, animations and the exact position of line breaks are not: LibreOffice shows a native equation's fallback picture (its LaTeX version) and a movie's poster frame. It also wraps titles that PowerPoint will not wrap; the check catches those. Say so when you report on a deck that uses them.

## Starting a new deck

1. Agree on the story before building: the audience, the length of the talk, and an outline with one message per slide. Write the outline to a task folder if the deck is more than a few slides.
2. In `deck/`, run `cp decks/starter.py decks/<module>.py` (lowercase, underscores). Set the title and author in `build()`.
3. Pick layouts from `make gallery`, and parts from the table in `deck/README.md`. Look at the defense deck for worked examples.
4. Build in sections of a few slides, checking and looking each time. For a long deck, use one module per section, as `decks/defense_parts/` does.
5. Add the deck to "Handoff state" below.

If two decks share a slide, keep its code once, as a function that adds the slide, and call it from both.

## Slide rules

- Build on the template's layouts and fill their placeholders, so that text inherits the template's fonts (Georgia titles, Arial body), sizes and colors. Use free text boxes only for what no placeholder covers, for example on "Title Only" when the content needs another split than the halves of "Two Content".
- A content-slide title has one line at 32 pt, about 55 characters, and states the slide's message. The check fails a title that does not fit.
- Body text is 20 pt or larger where possible and never below 18 pt; captions are never below 12 pt. Every picture, movie and chart has alt text and every slide has speaker notes.
- Keep clear of the SMU logo at the bottom right (bottom left on the "Left Half" layouts) and of the slide number at the bottom left.
- **Equations are native PowerPoint equations** (the author's decision, 2026-11-30): write them in LaTeX with `equation()`, which converts them and keeps the LaTeX picture as the fallback the render shows. The check reads each one back into LaTeX and compares, and requires a box 15 % wider than the LaTeX picture (and warns if it is not 15 % taller), because PowerPoint's Cambria Math runs larger. If it reports a difference, first rewrite the LaTeX (`deck/README.md` lists what converts cleanly). Use a picture (`equation(..., native=False)`) only for an equation that still fails, and tell the author which one.
- **Movies are embedded H.264 MP4, played on click** (the author's decision, 2026-11-30): place them with `movie()`, which converts AVI, MOV, older MPEG-4 and animated GIF first. Never place an animated GIF as a picture. Do not build autoplay or looping; the author sets those in PowerPoint if wanted. `python -m deckbuild.media frames <file>` shows what a movie contains on a single image: look at that, not at the movie. Only the author can confirm in PowerPoint that a movie plays; say so when you add one.
- Use the template's colors, named in `deckbuild/parts.py`: blue `354CA1`, red `CC0035`, yellow `F9C80E`, teal `59C3C3`.
- Slide text and notes must not claim more than their source does. Numbers come from the source unchanged, and a figure or number from someone else's work is cited on the slide in short form (first author et al., journal, year).
- A plot for a slide is drawn at the size it has on the slide, so that a font size in the plot is the font size the audience sees (`deck/README.md`, "Plots").

## Edit model

The author chose "script, then handoff" on 2026-11-29.

- **Before handoff**, the deck script in `deck/decks/` is the source of truth. Change the script and rebuild; never edit a built `.pptx` by hand.
- **Handoff** happens when the author says so: from then on the author edits the deck in PowerPoint. Copy the built deck to `deck/final/` and record the date and file name under "Handoff state".
- **After handoff**, the `.pptx` in `deck/final/` is the source of truth and the script is history. Make only targeted edits, on a copy, with the unpack-edit-zip workflow in `tools/pptx-skill/SKILL.md` ("Editing existing decks and templates"), then validate against the handed-off file and render. Never rebuild over the author's file. Git ignores the decks in `deck/final/`, because GitHub refuses files over 100 MB: tell the author that they need a backup elsewhere.

### Handoff state

- `starter`: the example to copy. Keep it neutral.
- `defense`: the PhD defense deck, 78 slides: the talk (1–48), a linked index of the backup slides (49) and four backup sections (50–78). Last built from the script on 2026-12-02. Any change made in PowerPoint before the defense on 2026-12-03 is not in the script; ask the author for the presented file before treating the script as final.
- `backup_heos`, `backup_tst`, `backup_md_continuum`, `backup_nanopump_steady`, `backup_leb_geometry`, `backup_chapman_enskog`, `backup_kinetic_coupling`: backup slides of the defense that also build as files of their own. Each slide has one source, called by `defense_parts/backup.py` or `defense_parts/kinetic_coupling.py`; change it there and rebuild both decks. A new backup slide needs an `entry()` call in `backup.py`, which lists it on the index and gives it the link back.

## The defense deck's source

The content of the `defense` and `backup_*` decks comes from the dissertation, the repository `Ata-PhD-Dissertation`, expected as a sibling folder of this one (`../Ata-PhD-Dissertation`). Read it before changing a claim or a number in those decks, and never edit it from a session started here. If it is not there, ask the author for it instead of working from memory. The docstrings and `tasks/` say where each slide came from. The movies in `deck/assets/media/` and most figures cannot be remade here; their simulation data are not part of this repository.

## Working with the author

- Never hard-wrap prose in Markdown, notes or instruction files: one paragraph, one line.
- Write math in replies as LaTeX.
- Commit and push only when the author asks. The repository is private: it holds SMU's template, unpublished results and figures from published papers. Never make it public, and do not upload a deck or its content anywhere else without being asked.
- Figures, scripts, movies under 50 MB and Markdown belong in git. Build output, handed-off decks and old decks do not.
