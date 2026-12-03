# Task013 — Split the "Constraints" slide of Study 2

Vault task: `PhD/Defense/tasks/013-fit-constraints-slides.md`

Split slide 31 of the defense deck, "Constraints from energy balance and transport data", into three talk slides after slide 30, "Analytic fit of interfacial thermodynamic properties", and redraw its two figures at slide size. In scope: this folder, two new figures in `deck/assets/figures/`, the slides and notes in `deck/decks/defense_parts/part_c.py`, the rebuild and the checks, and the slide-number pointers in `AGENTS.md` and `prep/committee-questions.md`. Out of scope: the other slides, the dissertation and the Paper 2 workspaces (read only).

## Author's decisions (2026-12-02)

1. The "how it is set" list becomes a talk slide of its own, restructured around slide 30's schematic, right after slide 30. The first request was to move it to backup; the author changed it the same day.
2. The plot of vapor temperature against $J_q$ is one slide; the three-panel transport figure is another.

## Result: slides 31–33 in `deck/build/defense.pptx` (58 slides)

| Slide | Title | Content |
| --- | --- | --- |
| 31 | How each parameter of the fit is set | Slide 30's schematic; the old table regrouped as liquid, interface and vapor cards |
| 32 | Heat capacity and far-field temperature from MD | The regression plot; the two relations behind it; slope gives $c_p^{MD}$, intercept gives $T_\infty$ |
| 33 | Convection–diffusion length from transport data | The three panels in one row; the $\ell$ equation |

The old slides 32–56 are now 34–58.

## Figures

`plot_constraints.py` (run with `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_constraints.py`) redraws two dissertation figures at slide size from the data files behind them. The script names the files and prints their sha256.

| Deck asset | Redraws | Differences from the dissertation's version |
| --- | --- | --- |
| `p2_T_vs_Jq_slide.pdf` | `fig:T_vs_Jq` | Cases labelled at the lines instead of a legend; added: the regression lines continued (dashed) to $J_q = 0$, circles at $T_\infty$ for 12–18 nW, a slope triangle |
| `p2_transport_pins_row.pdf` | `fig:transport_pins` | One row instead of two; legends clear of the data; the error bars in (b) are no longer cut off |

The dissertation's `p2_T_vs_Jq_all_nw_v2.pdf` has no "3" in its legend: the entry for 3 nW is blank, and the text is absent from the PDF. Not changed here; the dissertation is read only from this workspace.

## Sources for the slide text

`Ata-PhD-Dissertation/src/`: `supporting-information.tex`, Secs. `sec:leb_reconstruction` to `sec:k_closure` (Table `tab:leb_parameter_constraints`, Eqs. `eq:si_far_field_enthalpy`, `eq:si_geometry_lock`, `eq:si_l_pin`, `eq:si_amplitude_pin`, `eq:si_cp_raw`); `coupled-resistivities.tex`, Secs. `sec:leb_model` and "Profile Reconstruction". The first relation on slide 32 is Eq. `eq:si_far_field_enthalpy` with $\Delta h_\infty = h_\infty - h(x)$ written out.

Two "if asked" notes on slide 33 go beyond the dissertation's prose. (1) $\ell^{MD}$ lies outside the ±10 % band at 12, 14 and 18 nW, by −25, +14 and −16 % against $\ell$; only at 18 nW is the difference well beyond the standard error. (2) $\lambda^{LJ}$ in panel (a) is averaged over 60–300 Å, while the one in $\ell$ is averaged over all vapor bins (Appendix A says so), so panel (a) and (b) do not reproduce panel (c) exactly.

## Checks (2026-12-02)

- Script gate: refitted slopes and intercepts, and the plotted $\lambda^{LJ}$, $\bar\lambda^{HEOS}$, $c_p^{MD}$, $c_p^{HEOS}$ and $\ell$, equal the Appendix A tables to their last digit for 12–18 nW. The near-equilibrium $c_p^{MD}$ values, which are not tabulated, equal the refitted ones. The $\ell^{MD}$ values and the error bars are not tabulated either; they come from the file behind the dissertation's figure.
- `make DECK=defense`: 0 errors, 20 warnings: the 17 of `defense_v07` and 3 for the text on slide 31's cards.
- The other 55 slides have the same titles and notes as before and render the same, apart from the slide numbers.
- Snapshot: `deck/build/snapshots/defense_v08.pptx`. Renders: `results/`. The code and deck before the change: `baseline/`.

## Left in place

`deck/assets/figures/p2_T_vs_Jq_all_nw_v2.pdf` and `p2_transport_pins.pdf` are no longer used by the deck.

## Status

Built and checked. Waiting for the author's review in PowerPoint, where the new native equations on slides 32 and 33 should be looked at.
