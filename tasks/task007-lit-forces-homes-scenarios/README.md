# Task007 — Driving-force definitions and the Homes limiting scenarios

Vault task: not created. Tracking is detached: `vault-track create` was blocked by the permission classifier on 2026-12-01.

Add Study 2 background slides that define the thermal and chemical driving forces in the dissertation's form, using Figure 1 of Homes & Vrabec (2024), and contrast the two limiting MD scenarios of Homes et al. (2024, 2025) with this work. In scope: the figure copy in `deck/assets/figures/`, the slides and notes in `deck/decks/defense_parts/background.py` and their order in `part_c.py`, the rebuild and the checks, and an appended row in `prep/literature-map.md`. Out of scope: the dissertation (read only), the Literature library (read only) and `prep/committee-questions.md`.

## Author's decisions (2026-12-01)

- Use the dissertation's definitions (`eq:intro_thermal_force`, `eq:intro_chemical_force`, `src/coupled-resistivities.tex`) at $x_u = x_v$, with the $h_\alpha$ term and the label "α: heat-flux convention, introduced in Study 2". Not Homes' Eq. (3), which belongs to the energy-flux form.
- Use Homes 2024 Fig. 1 as is (it shows evaporation; the caption says so).
- Two or more slides, layout left to the agent.
- Gap framing: not "MD-driven matrix" (Homes also derived theirs from MD) and not "first with both fluxes" (Røsjorde et al. 2001 had both). The slide contrasts with Homes only: neither limiting scenario has a vapor-side conductive heat flux together with a mass flux; here both are present, and the local resistivities are resolved into the adjacent vapor.

## Slides

1. "Irreversible thermodynamics: forces and resistances" (existing): grey one-line gloss of $X_q$, $X_\mu$ removed.
2. New, "Driving forces are set at the interface edges": Homes 2024 Fig. 1 and the two definitions.
3. New, "Earlier MD studies set one flux to zero": table of Homes' evaporation and heat-flux scenarios against this work.
4. "Resistivities from MD and the integration domain" (existing): the Homes bullet, note sentence and citations removed, since slide 3 covers them.

## Sources (read only)

| Use | Where |
| --- | --- |
| Definitions of $X_q$, $X_\mu^\alpha$ | dissertation `src/coupled-resistivities.tex` lines 102–115 |
| $J_q^V$ about 2 % of $J_e$ near equilibrium, 13–39 % in the thermally non-equilibrium regime | same file, line 567 (Force–Flux Consistency) |
| Local resistivities from the reconstructed fields; near-isobaric conditions | same file, lines 72–77, 167–191; summary chapter line 12–14 |
| Homes' scenarios ($q_v = 0$; $j_p = 0$), direct method gives two of four resistivities per run, integral relations need constant pressure and held only in the heat-flux scenario | Homes & Vrabec 2024 `paper.md` lines 49, 136, 193 |
| Same two scenarios for MD vs Enskog–Vlasov DSMC | Homes et al. 2025 `paper.md` line 81 |
| Fig. 1 (copied to `deck/assets/figures/lit_homes2024_fig01.png`, cropped at 400 dpi from page 3 of `paper.pdf` because the library JPEG is 656 px wide (149 dpi on the slide), sha256 `21169868…890a`) | `Literature/interfacial-resistivities/homes-2024-resistivities-across-the-vapor-liquid-interface-of-a-simple-fluid/paper.pdf`, page 3, clip (319, 98, 555, 271.5) pt |

## Status (2026-12-01)

Built into `deck/build/defense.pptx` as slides 26–29; `make DECK=defense` reports 0 errors and 12 warnings, all on slides 6, 7, 45 and 47, which this task did not touch. The renders of slides 26–29 were read: no overflow or overlap. The two new equations on slide 27 read back to their LaTeX; the render shows their LaTeX fallback pictures, and only PowerPoint shows the native Cambria Math versions. `prep/literature-map.md` has a new row under the Homes 2025 row in the Study 2 section. Awaiting the author's review in PowerPoint.
