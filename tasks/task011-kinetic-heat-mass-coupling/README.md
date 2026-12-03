# Task011 — Backup slide: coupling heat and mass in kinetic-theory models

Vault task: `PhD/Defense/tasks/011-kinetic-heat-mass-coupling.md`

One backup slide for the question "how do people couple heat and mass transfer when they use kinetic-theory models?". It exists in two places, built from one function: slide 48 of the main deck (first slide after the "Backup: Study 2" divider) and the standalone file `backup-kinetic-coupling.pptx`, for inserting by hand (PowerPoint: Home › New Slide › Reuse Slides, keep source formatting). In scope: this folder, the slide code, the call in `backup.py`, question X19 in `prep/committee-questions.md`. Out of scope: the rest of the talk, the dissertation and the Literature library (read only).

## Decisions (author, 2026-12-02)

- Two modes only: (1) mass relation plus energy balance, (2) linearized near equilibrium, the Onsager form. A third mode, the kinetic-theory heat-flux condition of Chen, is in the notes only.
- One new slide, in the main deck and as a standalone file.
- Mode 2 shows the matrix only; the step from HKS to the matrix is in the notes.
- The talk's wording on the heat-flux condition stays as it is (slide 6 and the Study 2 divider notes): it refers to the HK and HKS relations.

## Where each claim comes from

| On the slide | Source |
| --- | --- |
| $J_m = \alpha_e m''_{out} - \alpha_c m''_{inc}$ | Chapter 3, Eq. `eq:net-flux-superposition`, with $J_m$ for $m''_{net}$ |
| $J_q^L - J_q^V = J_m\Delta h_{vap}$ | Chapter 4, Eq. `eq:theory_stefan_condition` |
| $J_q^V \approx 0$ often assumed | Chen 2024, Sec. 2.2: "the wall heat flux is typically set to equal to the latent heat of the evaporated mass, i.e., q = 0" |
| $T_v = T_l$ often assumed | Chandra 2021, introduction: "Majority of continuum numerical methods … assume continuity of temperature at phase interfaces" |
| 13–39 % of $J_e$ at $x_v$ | Chapter 4: "In the thermally non-equilibrium cases, $J_q$ still carries 13–39 % of $J_e$ at $x_v$" |
| The matrix and reciprocity | Chapter 4, Eqs. `eq:intro_onsager_matrix` and `eq:intro_reciprocity`, vapor-side convention ($\alpha = V$) |
| Kinetic theory sets the entries from the coefficient | Struchtrup & Öttinger 2023: resistivities "are expressed through" condensation and accommodation coefficients, and Eq. (A7); Røsjorde 2001, Eq. [18] |
| Study 2 takes the matrix from MD | Chapter 4, Force–Flux Consistency: no "assumed accommodation or condensation coefficient" is needed |

The notes' last paragraph quotes the result of Røsjorde 2001 (heat resistivity and coupling agree with kinetic theory "from the triple point to about halfway to the critical point").

## Files

- `deck/decks/defense_parts/kinetic_coupling.py` — the slide and its notes; `deck/decks/defense_parts/backup.py` calls it.
- `deck/decks/backup_kinetic_coupling.py` — the standalone deck; `make DECK=backup_kinetic_coupling` in `deck/`.
- `backup-kinetic-coupling.pptx` (41.6 MB, git-ignored) and `backup-kinetic-coupling.pdf` — the build of 2026-12-02.
- `figures/slide-01.png`, `figures/defense-slide-48.png` — the renders.
- `check_algebra.py` — numerical check of the relations in the notes.

## Checks (2026-12-02)

- `make DECK=backup_kinetic_coupling`: 0 errors, 5 warnings. `make DECK=defense`: 0 errors, 17 warnings on 56 slides: the 12 of `defense_v06` and these 5. All are text or equations placed on cards on purpose, as on slide 6.
- The three native equations read back to their LaTeX.
- The other 55 slides of the main deck render pixel for pixel as in `defense_v06`, apart from the shifted slide numbers. Old backup slides 48–55 are now 49–56. Snapshot: `deck/build/snapshots/defense_v07.pptx`.
- `check_algebra.py`: the Chen 2024 and Struchtrup & Öttinger 2023 flux pairs are the same relations (ideal vapor, $\gamma = 0$); linearized, they give a symmetric matrix equal to Eq. (A7); the linearized HKS mass flux alone is $J_m = L_{\mu\mu}(X_\mu^V - \tfrac12 (k_BT_l/M)X_q)$.

## For the author

- Look at the three native equations in PowerPoint; the render shows only their LaTeX fallback, where the matrix rows sit close together.
- For oral use only, beyond the dissertation: a rough estimate with kinetic-theory coefficients for an ideal vapor (Cipolla et al., as quoted in Struchtrup & Öttinger's Eq. (A9)) at 110 K and 49.44 kg/m³ gives $R_{qq}^{int}$ at about 0.3–0.7 and $R_{q\mu}^V(x_v)$ at about 0.9–2.5 times the kinetic value, with the same signs. It ignores the non-ideal vapor and the different interface boundaries. Do not quote it as a result.
- Chapter 1 cites Chen's 2022 analysis for three boundary conditions. Chen 2024 writes that the third, the density relation, "is not needed" because it over-constrains the problem.

## Status

Built and checked. Waiting for the author's review in PowerPoint.
