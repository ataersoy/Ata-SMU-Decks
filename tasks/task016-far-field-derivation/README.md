# Task016 — Backup slide: X_q and σ̇ˢ in the far-field convention

Vault task: `PhD/Defense/tasks/016-far-field-derivation.md`

Derive, on one backup slide just before "Beyond x_f only the thermal resistance grows", the line that slide opens with: $J_q^\infty = 0$: $X_q = R_{q\mu}J_m$, $\dot\sigma^s = R_{\mu\mu}J_m^2$. In scope: this folder, the new slide in `deck/decks/defense_parts/backup.py`, the rebuild and the checks. Out of scope: the other slides' content, the standalone backup files and the dissertation (read only).

The screenshot named in the request did not arrive; the target line was inferred from slide 57 of `defense_v09`.

## The slide

Slide 57 of the main deck, "X_q and entropy in the far-field convention". The old slides 57 and 58 are now 58 and 59. The divider's notes (slide 49) name the new slide.

| On the slide | Dissertation, `coupled-resistivities.tex` |
| --- | --- |
| $h_\infty = J_e/J_m$, $J_q^\infty = 0$ | Sec. `sec:theory_far_field_reference` ($h_\infty = h_{\mathrm{crit}}$), `eq:heat_flux_convention` |
| $J_q(x) = J_m\Delta h_\infty(x)$ | `eq:theory_far_field_local_heat_flux` |
| $\partial(1/T)/\partial x = r_{qq}J_q$, $\sigma = r_{qq}J_q^2$ | `eq:theory_local_rqq`, `eq:results_local_entropy_rqq` |
| $r_{q\mu} = r_{qq}\Delta h_\infty$, $r_{\mu\mu} = r_{qq}(\Delta h_\infty)^2$ | `eq:theory_local_rqmu`, `eq:theory_local_rmumu`, `eq:theory_far_field_local_entropy` |
| $X_q = R_{q\mu}J_m$, $\dot\sigma^s = R_{\mu\mu}J_m^2$ | `eq:results_thermal_force_accumulation`, `eq:results_entropy_accumulation` |
| The same from the matrix | `eq:intro_onsager_matrix`, `eq:sigma_bilinear` with $J_q^\infty = 0$ |

## Checks (2026-12-02)

- `check_derivation.py`: on an invented analytic profile (not the dissertation's data), the directly integrated $X_q$ and $\dot\sigma^s$ equal the resistance forms at four upper boundaries, and the liquid-side and vapor-side conventions give the same two values.
- `make DECK=defense`: 0 errors, 20 warnings, the same count as `defense_v09`; none is on slide 57. The nine native equations read back to their LaTeX.
- The other 58 slides render pixel for pixel as before, apart from the slide numbers of 58 and 59.
- Snapshot: `deck/build/snapshots/defense_v10.pptx`. Render: `figures/defense-slide-57.png`. The code and renders before the change: `baseline/`.

## Status

Built and checked. Waiting for the author's review in PowerPoint, where the native equations must be looked at: the render shows only their LaTeX fallback.
