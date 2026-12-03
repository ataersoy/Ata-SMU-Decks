# Task004 — Open with the diffuse interface

Vault task: `PhD/Defense/tasks/004-diffuse-interface-opening.md`

Add a slide that introduces the diffuse liquid–vapor interface before the temperature jump. The slide shows a close-up movie of the condensing interface, on the timescale of `md-evap-closeup`, next to the Akkus density schematic captioned "Molecular view: an interface of finite thickness". The temperature jump becomes slide 4, and the closures slide becomes slide 5 without the Stierle figure. In scope: the new movie `md-cond-closeup` (from the existing continuation dump; no new simulation), the opening slides in `deck/decks/defense_parts/part_a.py`, the rebuild and the checks, and a short literature-map addition. Out of scope: every other slide. The deck is not handed off, so the script stays the source of truth.

## Author's decisions (2026-12-01)

- Colour the movie by local density if that takes at most 1.5 h in total; otherwise use the look of the evaporation close-up.
- Remove the "Sharp-interface view" (Stierle et al.) figure from the closures slide.
- The slide count is not a constraint for now; the deck is trimmed later (recorded in `AGENTS.md`).

## Contents

- `baseline/defense_before.pptx`: copy of `deck/build/defense.pptx` before this task (ignored by git).
- `results/cond-cluster_f0000.png`: the condensing window in the evaporation close-up's look (cluster colouring), for comparison.
- `results/cond-density_f0000.png`, `cond-density_f2000.png`: the density-shading prototype stills, as rendered in the movie.
- `results/md-cond-closeup-frames.png`: frame sheet of the finished movie.
- `results/opening_before_after.png`: slides 2–5 before (snapshot v02) and slides 2–6 after (v03). `results/contact-sheet_after.png`: the whole deck after.

## Outcome (2026-12-01)

- The movie: `deck/assets/media/md-cond-closeup.mp4` (H.264, 1114×788, 23.9 s, 716 frames 0.4 ps apart, 26.8 MB). The 15 nW continuation dump, `cond-density` view in `movies/render.py`, settings in `movies/style.py` (`DENSITY`). Each Ar atom is shaded by its Ar neighbour count within 5.1075 Å, averaged once over its neighbours, from 1 (vapor orange) to 10 (liquid blue). It was rendered in two GPU jobs of about 15 min and joined by `movies/merge_frames.py`, and recorded in `movies/README.md`. The density look took about 20 minutes from prototype to finished movie, well inside the 1.5 h budget.
- The deck: 46 slides. Slide 3 is new ("A liquid–vapor interface of finite thickness": movie and Akkus schematic). Slide 4 is the temperature jump; its notes now start from the finite layer and refer to the motivation slide. Slide 5 is the closures slide, without figures, with its third bullet reworded and only the Chandra citation left. Parts B–D shift by one slide. `make check`: 0 errors and 14 warnings, all of them the intentional card overlaps that were there before. Snapshot `deck/build/snapshots/defense_v03.pptx`.
- `prep/literature-map.md`: Struchtrup & Öttinger 2023 and Homes & Vrabec 2024 added for the diffuse-interface slide. The Zhou/Ying citation question is listed under "Citation details to verify".

Open: the author's review in PowerPoint (the movie plays, the density look, slide 5 now text only). The slide 3 citation "Zhou & Li, 2022" assumes that the dissertation's bib entry has the names reversed.
