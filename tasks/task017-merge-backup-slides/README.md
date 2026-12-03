# Task017 — Merge all standalone backup slides into the defense deck

Vault task: `PhD/Defense/tasks/017-merge-backup-slides.md`

Put the 15 backup slides that existed only as standalone files into `deck/build/defense.pptx`, in topic order, with dividers and a linked index. In scope: `deck/decks/defense_parts/backup.py` and `common.py`, a refactor of `deck/decks/backup_tst.py`, the records in `AGENTS.md` and `prep/committee-questions.md`, this folder. Out of scope: the talk (slides 1–48), the content of the backup slides, the figures, the dissertation, the other tasks' folders and vault notes.

## Author's decisions (2026-12-02)

1. An index slide with clickable links after "Thank you", and a link back on each backup slide.
2. The four transition-state-theory (TST) slides go at the very end, in their own section "Beyond the dissertation".

## The backup part, slides 49–78

| Slides | Section | Content | Source |
| --- | --- | --- | --- |
| 49 | Index | 25 links by topic, without slide numbers | `backup.py` |
| 50–53 | The MD system | MD against a continuum solver (2), the steady nanopump | task010, task012 |
| 54–66 | Study 2 | Closure and derivations (55–61), inputs of the fit (62–63), far-field convention and boundaries (64–66) | task008, 009, 011, 014, 013-heos, 016 |
| 67–73 | HEOS and a proposed solver | HEOS (68–70), solver (71–73) | task013-heos |
| 74–78 | Beyond the dissertation | Films, argon, water, electric field | task005 |

## How it is built

The slides keep one source each. `backup.py` calls the slide functions of `decks/backup_*.py` and `kinetic_coupling.py`, so a change there reaches both the defense deck and the standalone file after a rebuild of each. In `backup_tst.py`, three slides written inside `build()` became functions. `entry()` in `backup.py` lists the slide added last on the index and gives it the "Index" link; `common.link()` makes the click action.

If a backup slide is deleted by hand in PowerPoint, its line on slide 49 must be deleted too.

## Checks (2026-12-02)

- `make DECK=defense`: 0 errors, 54 warnings: the 20 of `defense_v10`, the 32 of `backup_heos` and the 2 of `backup_chapman_enskog`. All are text or equations placed on cards on purpose, boxes of neighboring equations that touch, or one equation box 0.01 in short.
- `check_merge.py` (output in `results/check_merge.txt`): no slide is missing; slides 1–48 are unchanged; all merged slides keep their notes, alt text and look, apart from the slide number and the "Index" link. It lists slides 76 and 78, where LibreOffice smooths a few letters differently; their shapes are identical in the files. The Study 2 divider changed on purpose. Every backup slide is on the index once, every link points to the right slide, and every slide links back.
- The standalone decks build as before and are unchanged.
- Snapshot: `deck/build/snapshots/defense_v11.pptx`, 175.5 MB (`defense_v10`: 124.1 MB); the difference is mostly the nanopump movie, 42.6 MB. Renders of the new slides: `results/`. The sources before the change: `baseline/`.

## For the author

- In PowerPoint, test: the links on slide 49 and the "Index" link at the bottom left of slides 51–78 (in the slide show), the movie on slide 53, and the native equations.
- Coefficients of argon: slide 76 counts 0.55 at 105 K and 0.49 at 115 K, while Study 1 gives about 0.47 at 110 K. The simulations differ (films on a wall against the nanochannel); the reason for the difference was not traced. The notes of slide 74 say so.

## Status

Built and checked. Waiting for the author's review in PowerPoint.
