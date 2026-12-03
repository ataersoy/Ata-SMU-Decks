# Task003 — Restructure the defense introduction

Vault task: `PhD/Defense/tasks/003-intro-restructure.md`

Shorten the defense deck's introduction to a five-slide opening after the title, and move each study's background slides to the start of that study ("Proposal A", chosen by the author on 2026-12-01). The slide count stays at 45. In scope: the plan, then the changes to the deck script (`deck/decks/defense.py` and `defense_parts/part_a.py`, `part_b.py`, `part_c.py`), the rebuild and the checks. Out of scope: backup slides, the closing part (slides 41–45) and any slide whose content does not move. The deck is not handed off, so the script stays the source of truth (`AGENTS.md`, Edit model); the baseline copy below is for comparison only and is never edited.

## Contents

- `plan.md`: the new slide sequence, the content of the three new slides, what moves where, the author's decisions and the acceptance checks. It supersedes the Opening and Part 1 tables of `tasks/task001-deck-outline/outline.md` (a completed task, left unchanged); the rest of that outline still holds.
- `baseline/defense_before.pptx`: copy of `deck/build/defense.pptx` as built on 2026-11-30, before this task (ignored by git). `baseline/contact-sheet_before.png` is its contact sheet.
- `figures/`: the material behind the decisions.
  - `kararsiz-opening-and-section-breaks.png`: the opening, section breaks and closing of the reference defense `reference/peer-ME-defense/Defense_Gokhan_Kararsiz.pptx` (slides 1–12, 28, 35, 44, 56, 57).
  - `opening-candidates.png`: dissertation figures and movie stills considered for slide 3 (labels A–P).
  - `olddeck-intro-slides.png`: the introduction slides of the earlier talks and Prof. Beskok's talks.
  - `our-dividers.png`: the current Study 1 and Study 2 dividers and the Summary slide.
  - `astfe26-s02-image12.jpeg`: Badam et al. 2007's measured temperature profiles, taken from ASTFE 2026 slide 2 (`talks/2026-03_ASTFE2026/0301_2026_MD_ASTFE_Pres_Final.pptx`, read only). `astfe26-s02-image13.png` and `-image14.png` are the other pictures on that slide.

## Background

- The reference defense was studied for how it handles its introduction; its catalog entry is `ref-kararsiz-defense` in `catalog.yaml`.
- General advice gathered from the web (Columbia's defense hints, Matt Might's defense tips, MIT BE Communication Lab, LSE on the "golden thread" of a thesis by publication): state the problem, why it matters and the contributions early; keep related work brief; tie the papers together with one thread. No advice specific to engineering defenses was found.
- The rubric's outcome 1 ("expert knowledge of the literature") is scored partly on the talk, so no citation is dropped: the literature moves to where it motivates a study.

## Status (2026-12-01)

Built and checked: `deck/build/defense.pptx`, snapshot `deck/build/snapshots/defense_v02.pptx` (v01 is the "before"). `make check` 0 errors; new and moved slides read in the render. What differs from the plan is under "Outcome" in `plan.md`. Evidence: `results/opening_before_after.png`, `results/contact-sheet_after.png`. Open: the author's review of the new opening in PowerPoint.
