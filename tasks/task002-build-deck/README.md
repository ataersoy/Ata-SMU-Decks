# Task002 — Build the defense deck

Vault task: `PhD/Defense/tasks/002-build-deck.md`

Build the 45 main slides of the defense deck from the task001 outline (`tasks/task001-deck-outline/outline.md`) as a checked deck script on SMU's template. Backup slides and the supplementary water slides are deferred to later tasks. The deck is not handed off: until the author says "hand off", the script is the source of truth (`AGENTS.md`, Edit model).

## Files

- `deck/decks/defense.py` — assembles the deck from four parts; `make DECK=defense` in `deck/` builds, renders and checks it.
- `deck/decks/defense_parts/common.py` — shared helpers: citations, bullets, tables, panels, section dividers.
- `deck/decks/defense_parts/part_a.py` (slides 1–13), `part_b.py` (14–24), `part_c.py` (25–40), `part_d.py` (41–45).
- `deck/assets/figures/` — the dissertation figures and five literature figures (`lit_*.jpg`) the slides use.
- Build output: `deck/build/defense.pptx` (about 94 MB, mostly the movie and the template's photos), `deck/build/defense.pdf`, slide PNGs and the contact sheet in `deck/build/defense/`. First snapshot: `deck/build/snapshots/defense_v01.pptx`.

## Checks (2026-11-30)

- `make check`: 0 errors. The 9 warnings are the intended overlaps of text laid over tinted cards (slides 10, 12, 41, 43).
- Every slide was reviewed in the render.
- Every decimal number in the slide text and notes occurs in the dissertation source.
- Native equations are read back into LaTeX and compared by `make check`.

## Departures from the outline

- Slide 1: the committee is not on the title photo (no room on the dark sky); it is named on slide 45.
- Slide 3: no picture yet; four application cards and the superheated-vapor case instead. A motivation image or the MNHMT 2024 video can be added.
- Slide 11: the movie `md-two-panel` (EMD and 15 nW, the Chapter 2 domain figure in motion) replaces the static snapshot; the Akkus schematic is not placed.
- Slide 12: the procedure is a list panel, not a timeline.
- Slide 17: the 15 nW event counts are left off until issue 001 (check 2) is resolved.
- Slide 18: the event-duration figure with $t_{0.99}$ is on the main slide.
- Slides 20 and 38: the tables use 16 pt text so the dissertation's numbers fit unchanged; slide 20 shows the NEMD rows only (issue 001, check 1).
- Slide 23: a native PowerPoint chart of the central values from the Chapter 3 flow-rate table, without error bars.
- Slide 45: acknowledgments and "Thank you – questions" on one slide; the other person thanked in the dissertation is left for the author to add.

## For the author

- Play the slide 11 movie in PowerPoint and confirm it.
- Check the native equations (slides 5, 8, 15–19, 27–31, 36) and the slide 23 charts in PowerPoint; the render shows only their LaTeX fallback.
- Confirm the publications and presentations on slide 44 against the CV.
- Decide on a picture for slide 3.
- Resolve the five checks of `PhD/Defense/issues/001-dissertation-inconsistencies-for-defense`, which slides 17, 20, 23 and 24 touch.

## Status

Complete for the 45 main slides. Backup slides (per the task001 outline) and supplementary water slides are separate, later tasks.
