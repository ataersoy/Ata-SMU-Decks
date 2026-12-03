# Task008 — Restructure Study 2 of the defense deck

Vault task: `PhD/Defense/tasks/008-study2-restructure.md`

Rebuild Study 2 of the defense deck on the arc of the author's ASTFE 2026 talk (`talks/2026-03_ASTFE2026/0301_2026_MD_ASTFE_Pres_Final.pptx`, slides 4–12): control volume, matrix, local resistivities, MD profiles, analytic fit, results, conclusions; and move the derivations to backup slides. In scope: the two new figures and their scripts here, their copies in `deck/assets/figures/`, the slides and notes in `deck/decks/defense_parts/` (`background.py`, `part_c.py`, new `backup.py`) and `deck/decks/defense.py`, the rebuild and the checks, and an appended note in `prep/literature-map.md`. Out of scope: the dissertation, the Paper 2 workspaces and the old talks (all read only), `prep/committee-questions.md`, and the other parts of the deck.

## Author's decisions (2026-12-01)

1. Analytic-fit slide title: "Analytic fit of interfacial thermodynamic properties".
2. Matrix slide title: "Onsager resistance matrix of the interface", laid out like slide 5 of the old talk, with a schematic like that slide's.
3. The derivation slides move to backup, where the derivations may be expanded.
4. Earlier MD work: one slim slide after the matrix.
5. MD profiles: a new figure, in the manner of the old talk's slide 7.
6. "Two closures for two kinds of continuum model" stays, before the new conclusions slide.
7. "Temperature jumps call for a heat closure" and "Earlier MD studies set one flux to zero" leave the talk.

Taken from the old talk: layout and order only. Not taken: its notation ($X_q$ first, "resistivity" for the integrated $R$, the $h_l$ convention), its two "1st application" claims (Røsjorde et al. 2001 had both fluxes in condensation; task007), "verified" (the dissertation says internal force–flux consistency), and its plots (an earlier analysis with tanh fits, about 200 dpi).

Choices made without asking, for the author to confirm: the Homes table is kept as a backup slide instead of deleted; panel (b) of the new figure is $h(x)$, not $J_m h(x)$, to match the dissertation's quantities and avoid the arbitrary enthalpy zero; the figure shows the ten rates of Chapter 4, without 0 nW; a sixth backup slide, "Chemical driving force from the profiles", was added.

## Result: Study 2 in `deck/build/defense.pptx` (53 slides)

| Slide | Title | Change |
| --- | --- | --- |
| 24 | Study 2: coupled heat and mass resistivities | notes: one sentence added (kinetic coupled conditions rely on prescribed coefficients) |
| 25 | The interface and its adjacent vapor region | unchanged, moved up from 30 |
| 26 | Onsager resistance matrix of the interface | new; replaces 26, 27 and 33 |
| 27 | Earlier MD studies of interfacial resistivities | new, slim; the bullets of the old 29 and one Homes bullet |
| 28 | From local resistivities to resistances | re-laid out; carries the $r_{qq}(x)$ schematic of the old 29 |
| 29 | MD profiles across the liquid–vapor interface | new |
| 30 | Analytic fit of interfacial thermodynamic properties | the old 35, with a table naming every parameter |
| 31 | Constraints from energy balance and transport data | the old 36, with a table "how it is set" and the $\ell$ equation |
| 32 | Reconstructed temperature, enthalpy and heat flux | unchanged |
| 33 | The temperature jump as a resistivity peak | wording fix (below) |
| 34–39 | Results and "Two closures" | unchanged |
| 40 | Study 2: conclusions | new |
| 47 | Backup: Study 2 | new divider, after "Thank you" (46) |
| 48 | Splitting the energy flux into heat and enthalpy | unchanged, moved from 31 |
| 49–50 | Entropy production across the control volume; From entropy production to the driving forces | the old 32 over two slides, with the dissertation's intermediate steps |
| 51 | Second law, reciprocity and the inverse matrix | from the old 33, plus the inverse matrix and the far-field convention |
| 52 | Chemical driving force from the profiles | new |
| 53 | Earlier MD studies set one flux to zero | moved from 28; one note phrase changed ("as the slide on the earlier MD studies says") |

Removed outright: "Temperature jumps call for a heat closure" (old 25). Wording fix on slide 33: the bullet and the notes now carry the dissertation's qualifier, "at a condensing interface … under combined-flux conditions" (`coupled-resistivities.tex` line 373).

## Figures

`plot_md_profiles.py` writes `figures/md_profiles_all_nw.{pdf,png}`: MD bin averages of (a) $T(x)$, (b) $h(x)$ and (c) $|J_q(x)| = |J_e - J_m h(x)|$ for the ten rates, with $x_l$ and $x_v$ dashed and no model curve. This figure is not in the dissertation; it draws the dissertation's raw bins for all ten rates where the dissertation's figures show four ($T$, $h$) and two ($J_q$). Colours follow the dissertation's `fig:T_vs_Jq`, matched by eye.

`plot_interface_matrix_schematic.py` writes `figures/interface_matrix_schematic.{pdf,png}`: a drawing with no data, after the layout of Homes & Vrabec's Fig. 1 as used in the old talk, in the dissertation's notation and for condensation (fluxes toward the liquid).

Both run with `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I <script>` (the deck venv has no matplotlib).

| Deck asset | sha256 (first 16) | Same as |
| --- | --- | --- |
| `deck/assets/figures/p2_md_profiles_all_nw.pdf` | `99b2dd7761604db4` | `figures/md_profiles_all_nw.pdf` |
| `deck/assets/figures/sch_interface_matrix.pdf` | `3aa60e5298060366` | `figures/interface_matrix_schematic.pdf` |

## Sources (read only; nothing was written there)

| Use | File | sha256 |
| --- | --- | --- |
| Raw bins of $T(x)$ and $h(x)$, ten rates, column `raw` | `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/paper2-ata-interface-vapor/tasks/task007-constrained-full-domain-response/inputs/sampled-exact.csv` | `8239e2c321bad757b7f01b897970d991858d30fbe56dbefd2564e0ae66071acf` |
| $J_e$ and $J_m$ per rate | `…/paper2-ata-interface-vapor/tasks/task049-p33-unheld-vapor-branch-preview/figs/pipelines/jq_profiles/p33/p31-fixed-geometry/scratch-p31/aersoy/AliLAB/Paper1/DataProcessing_2/Figure_Generation/interface_resistivities/noq_versions/two_step/test-04/Paper-figures/task22-energy-flux-split-farfield/energy_split_values.csv` | `1395ba4b7673fbc5b9c15e3a3f9ced1ac67f0fa325c3684dafd25d181e86b97d` |
| Gate: the raw-MD rows behind the dissertation's `fig:jq_profiles_x200` | `/work/projects/abeskok/SMUNano/ataersoy_storage/aersoy/PhD/Ata---Paper-2---Latent-Sensible-Heat/Figures/test-04/task28-jq-profiles-two-regimes/Jq_profiles_x200_nw9_nw15.csv` | `21b5b8bb1fee4b6db76b110b76790be96aeccc58229289abc432e39d795c524e` |

Dissertation passages behind the new slide text (`Ata-PhD-Dissertation/src/`):

| On the slides | Where |
| --- | --- |
| Matrix, entry names, second law, reciprocity, inverse, limits | `coupled-resistivities.tex`, Sec. "Interfacial Resistance Closure" (lines 117–166) |
| Forces, heat-flux conventions, the derivation on slides 49–50 | same file, Sec. "Entropy Production and Driving Forces" (lines 58–116) |
| Local resistivities and integrals; far-field convention; chemical-potential reconstruction | same file, lines 167–236 |
| Temperature and enthalpy-flux definitions; near-equilibrium and thermally non-equilibrium behaviour of the profiles | same file, lines 243–256 and 301–330 |
| LEB model and parameter names | same file, Sec. "Linear-Exponential Blend Model"; `supporting-information.tex`, `tab:leb_parameter_constraints` |
| How each parameter is set: 15.80 Å, 7.99 Å, $\Delta = 6$ Å, fit windows $[-20, 0]$ and $[60, 300]$ Å, $h_\infty = J_e/J_m$, $a_V^h$ the one remaining coefficient | `supporting-information.tex`, lines 42–49 and 102–142 |
| Conclusions: 8–16 %, 79–96 %, force–flux consistency, the two closures, the limits | `coupled-resistivities.tex`, "Chapter Conclusions" (lines 593–601) |
| "steady, planar, near-isobaric" | same, line 601 |

## Checks (2026-12-01)

- `plot_md_profiles.py` gate: the recomputed raw $|J_q|$ equals the rows behind the dissertation's $J_q$ figure over 220 bins, to $3.0\times10^{-5}$ MW m⁻² at 9 nW and $4.3\times10^{-5}$ MW m⁻² at 15 nW (tolerance $10^{-4}$).
- `make DECK=defense`: 0 errors, 12 warnings, all the intentional card overlaps on slides 6, 7, 41 and 43 (the summary and future-research cards, renumbered from 45 and 47). Every native equation, including the new ones on slides 26, 28 and 48–52, reads back to its LaTeX.
- Text, tables, alt text and notes of every slide compared with `baseline/defense_before.pptx` by title: 38 slides identical; the differences are exactly the slides listed above.
- `grep` of `deck/decks/`: no "heat closure"; "set one flux to zero" only in `backup.py`; "combined-flux" on the peak slide (bullet and notes).
- Renders read: slides 24–31, 33, 40, 41 and 47–53 (slide 32 and the other results slides are unchanged in text and layout and were not re-read). First build had three overfull text boxes (slides 26 and 28) and a table taller than its box (slide 31); all fixed. `results/` holds the final renders of slides 26–31 and 40 and the contact sheet.
- Snapshot: `deck/build/snapshots/defense_v05.pptx` with its PDF.

What the render cannot show: the native equations appear as their LaTeX fallback pictures; only PowerPoint shows the Cambria Math versions, and tables may grow by a line there.

## Left in place

`deck/assets/figures/lit_chen2024_fig09.jpg` and `lit_homes2024_fig01.png` are no longer referenced by the deck (untracked; delete only on the author's word). `baseline/defense_before.pptx` is ignored by git.

## Open

The author's review in PowerPoint: the new slides 26–31 and 40, the backup slides 47–53, and the choices listed under "Choices made without asking".
