# Task015 — Slide-size resistance figures

Vault task: `PhD/Defense/tasks/015-resistance-figures-slide-size.md`

Redraw the figures of slides 37 ("Where the thermal resistance accumulates") and 38 ("Entropy production and converging resistances") of the defense deck at slide size, because their text was too small to read (about 11 pt on slide 37, 7–8 pt on slide 38). In scope: this folder, two new figures in `deck/assets/figures/`, the two slides and their notes in `deck/decks/defense_parts/part_c.py`, the rebuild and the checks. Out of scope: the other slides, the dissertation and the Paper 2 workspaces (read only).

## Author's decisions (2026-12-02)

1. Slide 37: the 9 and 15 nW panels side by side, the text below.
2. Slide 38: one slide with two panels, both at 15 nW. The 12 and 18 nW cross-coupling panels leave the talk; the notes mention them as an "if asked".

## Figures

`plot_resistances.py` (run with `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_resistances.py`) draws both figures at their size on the slide, 12.4 in wide, with axis text at 16–17 pt and labels at 18 pt; subscripts and superscripts are smaller. It reads the files behind the dissertation's figures, names them and prints their sha256.

| Deck asset | Redraws | Differences from the dissertation's version |
| --- | --- | --- |
| `p2_rqq_cumulative_row.pdf` | `fig:rqq_cumulative_99` | Panels side by side; both $R_{qq}$ axes in $10^{-11}$ units, so the panels can be compared; circles mark $R_{qq}^{int}$ and $R_{qq}^{eff}$ |
| `p2_convergence_nw15_row.pdf` | `fig:rmumu_convergence` and panel (b) of `fig:rqmu_convergence` | One figure; $x_\sigma$ named and drawn solid, like $x_f$; circles at $x_v$ and $x_f$ in (b) |

In both, the powers of ten moved from the axis corners into the axis labels, and the zeros of the left and right axes are at the same height. The ranges of the distance axes are the dissertation's.

## Checks (2026-12-02)

- Script gate: the plotted curves and marks at 15 nW agree with the dissertation's Table `tab:resistivity_matrix`. At 9 nW, $R_{qq}(x_v)$ on the curve is 0.5 % below the table, because the table's value comes from another integration grid; the dissertation's figure has the same curve.
- `make DECK=defense`: 0 errors, 20 warnings, the same count as `defense_v08`.
- The other 56 slides render pixel for pixel as before and keep their titles and notes.
- Snapshot: `deck/build/snapshots/defense_v09.pptx`. Renders: `results/`. The code, deck and renders before the change: `baseline/`.

## Left in place

`deck/assets/figures/p2_rqq_cumulative_xf_nw9_nw15.pdf`, `p2_rmumu_entropy_convergence_nw15.pdf` and `p2_rqmu_convergence_nw12_15_18.pdf` are no longer used by the deck.

## Status

Built and checked. Waiting for the author's review in PowerPoint.
