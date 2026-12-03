# Task014 — Backup slide: how the LEB interface center and width were set

Vault task: `PhD/Defense/tasks/014-leb-geometry-calibration.md`

One standalone backup slide, `backup-leb-geometry.pptx`, on SMU's template: the fits to the MD profiles behind $x_0^T=x_0^h+6$ Å, $w^T=w^h$, $x_0^h=15.80$ Å and $w^h=7.99$ Å. It answers K1 in `prep/committee-questions.md` and backs up slide 31 of the defense deck. The author inserts it by hand (PowerPoint: Home › New Slide › Reuse Slides, keep source formatting). In scope: this folder, the deck script, its figure, K1 and the pointer in `AGENTS.md`. Out of scope: the main deck, the dissertation and the Paper 2 workspaces (read only).

## Author's decision (2026-12-02)

Slide and notes follow the dissertation's account. A stored recheck of the offset and the width ratio with the exponential vapor profile (`tasks/task37-offset-recalibrated-geometry` in the folder of the free-fit data) is left out of both.

## Sources

| On the slide or in its notes | Source |
| --- | --- |
| (a), (b): free-fit centers and widths with standard errors, 12–18 nW | `geometry_vs_nw.csv`, the file behind the dissertation's Fig. `fig:free_fit_geometry` |
| (c): case-by-case fits with the 6 Å offset and the common width imposed | `archive_p3_task43_model_params.csv`, the seven fits whose equal-weight means are the shared values (`P31-PROVENANCE.md` beside it). Appendix A gives only the averages |
| The reasons for the offset, the common width and taking the geometry from $h$ | Appendix A, "Interface Center and Width Constraints" (`sec:leb_geometry`) |
| $w$ is not the density-bounded interval; RMSE ranges | Appendix A, `sec:leb_reconstruction` and Table `tab:reconstruction_rmse` |
| Ranges of the separation, of $w^T$ and of the step-2 values; mean separation 6.08 Å before rounding (notes) | Computed from the two files; not in the text of the dissertation |

`plot_geometry.py` holds the full paths and prints the files' sha256.

## Files

- `plot_geometry.py` → `figures/leb_geometry.{pdf,png}`; the deck's copy is `deck/assets/figures/bk_leb_geometry.pdf`.
- `deck/decks/backup_leb_geometry.py` — the deck script; `make DECK=backup_leb_geometry` in `deck/`.
- `backup-leb-geometry.pptx` (git-ignored), `backup-leb-geometry.pdf` (LibreOffice render), `figures/slide-01.png` — the build of 2026-12-02.

## Checks (2026-12-02)

- Data gate in the script: the ranges of the free-fit centers, the mean separation and the two averages equal the numbers printed in Appendix A.
- `make check`: 0 errors, 0 warnings. The slide was reviewed in the render.

## Open item for the author

Appendix A calls step 1 "a free LEB fit". The stored code (`fit_tanh_two_step`) used a straight-line vapor profile, not the exponential one, over $x\in[-20,100]$ Å. The slide says "free fits".

## Status

Built and checked. Waiting for the author's review in PowerPoint and insertion into the deck.
