# Defense deck agent instructions

## What this workspace is

This workspace holds the material for Ahmet Ata Ersoy's PhD dissertation defense at SMU on Thu 2026-12-03 (a 45-minute talk), and the tools that build the defense deck as a PowerPoint file on SMU's official template. `README.md` describes the source material and how to search it. `deck/README.md` describes how the deck is built, rendered and checked. `smu-rules/SMU-defense-rules.md` holds the rules, the rubric the committee scores and the brand facts.

The dissertation itself is the sibling folder `../Ata-PhD-Dissertation`, with its own `AGENTS.md`. It is the source of the deck's content. Read from it; never edit it from a session started here.

## Read-only material

- `smu-rules/`, `talks/`, `proposal/`, `posters/` and `reference/` are source material. Never modify, rename or re-save anything in them. In particular, never write to `smu-rules/SMU-2025-Template.pptx`: the builder opens it and saves the result elsewhere.
- To reuse a figure, copy it into `deck/assets/figures/` and use the copy. To reuse a movie from an old deck, use `media.from_deck(<catalog id>, <slide>)`, which reads the deck without changing it.

## Toolchain

Everything the deck tools need is installed without root under `~/.local/share/defense-deck/` by `bash tools/setup_env.sh`, which is safe to rerun. `bash tools/setup_env.sh --test` checks an existing install. The pieces are a Python 3.12 environment (`python-pptx`, PyMuPDF, and ffmpeg from the `imageio-ffmpeg` package), LibreOffice 26.8, the Gelasio fonts with a private fontconfig file, and pandoc. LaTeX comes from the author's TeX Live under `aersoy/texlive`. There is no `ffprobe`; `deckbuild/media.py` reads what `ffmpeg -i` prints.

- Run LibreOffice only through `~/.local/share/defense-deck/bin/soffice`. It sets the private font configuration, keeps the LibreOffice profile on local disk and applies a timeout.
- LaTeX and LibreOffice work in `/tmp/$USER-defense-work/`, not on `/work`, because Lustre stalls on small files.
- Do not install anything system-wide or into the user-wide font configuration.

## Building and checking

From `deck/`: `make` builds `build/<name>.pptx` from `decks/<name>.py`, renders it and checks it. `make DECK=<module>` picks another deck. `make gallery` renders all 40 template layouts with their placeholder numbers.

After every change to a deck:

1. Run `make`. `make check` must report 0 errors.
2. Read every changed slide's PNG in `deck/build/<name>/`. The checks cannot see overflow, crowding or an ugly layout; only the render can.
3. Fix what you find and repeat.

What the render can and cannot tell you: it comes from LibreOffice, not PowerPoint. Arial is drawn with Liberation Sans and Georgia with Gelasio, which have the same character widths, so layout, overlap, overflow and missing pictures are trustworthy. Native PowerPoint equations, movie playback, animations and the exact position of line breaks are not: LibreOffice shows a native equation's fallback picture (its LaTeX version) and a movie's poster frame. It also wraps titles that PowerPoint will not wrap; `make check` catches those. Say so when you report on a deck that uses them.

## Slide rules

- Slide count is not a constraint for now (author, 2026-12-01): add the slides the story needs; the deck is trimmed later.
- Build on the template's layouts and fill their placeholders, so that text inherits the template's fonts (Georgia titles, Arial body), sizes and colours. Use free text boxes only for what no placeholder covers.
- A content-slide title has one line at 32 pt, about 55 characters. `make check` fails a title that does not fit.
- Body text is 20 pt or larger where possible and never below 18 pt; captions are never below 12 pt. Every picture has alt text and every slide has speaker notes.
- Keep clear of the SMU logo at the bottom right (bottom left on the "Left Half" layouts) and of the slide number at the bottom left.
- **Equations are native PowerPoint equations** (the author's decision, 2026-11-30): write them in LaTeX with `equation()`, which converts them and keeps the LaTeX picture as the fallback the render shows. `make check` reads each one back into LaTeX and compares, and requires a box 15 % wider than the LaTeX picture, because PowerPoint's Cambria Math runs wider. Use a picture (`equation(..., native=False)`) only for an equation that still fails after its LaTeX is fixed, and tell the author which one.
- **Movies are embedded H.264 MP4, played on click** (the author's decision, 2026-11-30): place them with `movie()`, which converts AVI, MOV, older MPEG-4 and animated GIF first. Never place an animated GIF as a picture. Do not build autoplay or looping; the author sets those in PowerPoint if wanted. `python -m deckbuild.media list` finds the movies in the old decks, and `python -m deckbuild.media frames <id> <slide>` shows what one contains on a single image: look at that, not at the movie. Only the author can confirm in PowerPoint that a movie plays; say so when you add one.
- Use the template's colours: blue `354CA1`, red `CC0035`, yellow `F9C80E`, teal `59C3C3`.
- Slide text and notes must not claim more than the dissertation does. Numbers come from the dissertation unchanged.
- Never hard-wrap prose in Markdown or notes: one paragraph, one line.

## Edit model

The author chose "script, then handoff" on 2026-11-29.

- **Before handoff**, the deck script in `deck/decks/` is the source of truth. Change the script and rebuild; never edit a built `.pptx` by hand.
- **Handoff** happens when the author says so. Copy the built deck to `deck/final/` and record the date and file name under "Handoff state" below.
- **After handoff**, the `.pptx` in `deck/final/` is the source of truth and the script is history. Make only targeted edits, on a copy, with the pptx skill's unpack-edit-zip workflow, then validate against the handed-off file and render. Never rebuild over the author's file.

### Handoff state

- `test_run`: not handed off. It is a 5-slide trial of the toolchain, built 2026-11-29.
- `media_trial`: not part of the defense. A 2-slide trial, built 2026-11-30, for the author to confirm on the Mac that converted movies play; not yet confirmed.
- `defense`: the defense deck, not handed off. 78 slides: the talk (1–48), a linked index of the backup slides (49) and four backup sections (50–78), merged on 2026-12-02 for `tasks/task017-merge-backup-slides/`. Backup slides that also build as standalone files have one source, `deck/decks/backup_*.py`, which `defense_parts/backup.py` calls; change a slide there and rebuild both. A new backup slide needs an `entry()` call in `backup.py`, which lists it on the index and gives it the link back.
- `backup_tst`: standalone 4-slide backup file (rendered stills of the argon and water film systems, then TST vs atom tracking for argon and water; beyond the dissertation), built 2026-12-01 for `tasks/task005-backup-tst-atom-tracking/`; not handed off. Merged into `defense` on 2026-12-02 as slides 75–78.
- `backup_md_continuum`: standalone 2-slide backup file (MD against continuum solvers: the same nanochannel seen by each method, then Chandra et al. 2021, who solved one argon nanochannel with both), built 2026-12-02 for `tasks/task010-md-vs-continuum-backup/`; not handed off. Merged into `defense` on 2026-12-02 as slides 51–52.
- `backup_kinetic_coupling`: standalone 1-slide backup file (the two ways kinetic-theory models couple heat and mass), built 2026-12-02 for `tasks/task011-kinetic-heat-mass-coupling/`; not handed off. The same slide is slide 55 of `defense`; both come from `defense_parts/kinetic_coupling.py`.
- `backup_nanopump_steady`: standalone 1-slide backup file (why the nanopump is steady and its interface stationary, and why the mass flux levels off; with the evaporating-meniscus movie; its interface positions are a new analysis beyond the dissertation), built 2026-12-02 for `tasks/task012-nanopump-steady-state-backup/`; not handed off. Merged into `defense` on 2026-12-02 as slide 53.
- `backup_heos`: standalone 6-slide backup file (the Helmholtz-energy equation of state: theory, states from T and p, use in the dissertation as a real-argon comparison; then a proposed solver that combines an HEOS, the MD resistance matrix and the vapor energy balance, which is beyond the dissertation), built 2026-12-02 for `tasks/task013-heos-backup/`; not handed off. Merged into `defense` on 2026-12-02 as slides 68–73.
- `backup_leb_geometry`: standalone 1-slide backup file (the fits that set the LEB model's interface center and width), built 2026-12-02 for `tasks/task014-leb-geometry-calibration/`; not handed off. Merged into `defense` on 2026-12-02 as slide 62.
- `backup_chapman_enskog`: standalone 1-slide backup file (the vapor conductivity from Chapman–Enskog theory), built 2026-12-02; sources in `tasks/task013-heos-backup/`; not handed off. Merged into `defense` on 2026-12-02 as slide 63.
- `md_movies`: not part of the defense. A 5-slide review, built 2026-11-30, of the regenerated molecular dynamics movies (`movies/`), one per slide; awaiting the author's review in PowerPoint.

## Molecular dynamics movies (`movies/`)

The movies of the simulations are regenerated from the Paper 1 runs in `aersoy/Paper1/Revision_4/`, in the colours of the dissertation's domain figure (Chapter 2, `fig:system_snapshot`); `movies/README.md` gives each movie's source, recipe and calibration, and `movies/style.py` holds every visual setting. The run folders are read only: never write, compile or run anything in them. The one new simulation is the 15 nW continuation in `movies/continuation/` (at most 20 minutes, the author's limit, 2026-11-30); run nothing more without the author. Rendered frames, stills and the finished MP4s are ignored by git and can be remade with the commands in `movies/README.md`.

## Defense preparation (`prep/`)

`prep/` holds the preparation for the question period and the evidence behind the background slides. Read it before writing slides that cite the literature or answer a likely question.

- `prep/committee-questions.md` is the question bank: likely questions by committee member (A, W, D, K), cross-cutting (X) and rubric (R), each with where the dissertation answers it, an answer sketch, literature evidence, gaps and whether it deserves a backup slide; then a backup-slide shortlist and open items for the author.
- `prep/literature-map.md` maps the papers of the Literature library to the parts of the talk: short citation, folder, the claim each supports, and the figure worth showing.

Rules for both files:

- Every question is an inference about what a member might ask, never knowledge of their views. Keep that label.
- Answer sketches use only the dissertation, with its numbers unchanged. A sketch that adds arithmetic or a reading the text does not state says so.
- **Literature** bullets are external evidence. Quote them from the paper's `paper.md`, cite them in the slide form (first author et al., year, journal), and never let them stand in for a dissertation claim.
- Find papers by asking the `librarian` subagent; do not browse the Literature folder.
- Add to these files when a new question or paper turns up; do not rewrite or renumber what is there. Edit one section at a time, because other sessions work in this folder too.

## Version control

Git tracks the sources only: the scripts, the deck modules, the small assets and the Markdown files. The old decks, the template, movies and everything under `deck/build/` are ignored. Commit only when the author asks.
