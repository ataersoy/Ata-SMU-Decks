# Task009 — Boundary dependence: x_v and x_f

Prepare the defense for committee question X1 / K3 in `prep/committee-questions.md` ("How much do your results depend on where you put $x_v$ and $x_f$?"). The main deck gets edits so that the talk itself carries the answer for $x_f$: beyond $x_f$ the conductive heat flux has nearly vanished, so the growth of $R_{qq}$ no longer changes the forces or the entropy production. Two backup slides cover $x_f$ and $x_v$. In scope: the plot script and figure here, the copy in `deck/assets/figures/`, the slides and notes in `deck/decks/defense_parts/` (`part_c.py`, `part_d.py`, `backup.py`), the rebuild and the checks. Out of scope: the dissertation and the Paper 2 workspaces (read only), and `prep/committee-questions.md`.

Not tracked in the vault: `vault-track claim` found no vault note for this directory (exit 1), so the work is detached. Create the note only on the author's word.

## Author's decisions (2026-12-01)

- The deck may state that in the far-field heat-flux convention $R_{qq}$ drops out of $X_q$ and $\dot\sigma^s$. This follows from the dissertation's equations ($J_q^\infty \equiv 0$ under $h_\infty = h_{\mathrm{crit}}$; `eq:results_thermal_force_accumulation` $X_q(x_u) = R_{q\mu}(x_u)J_m$; `eq:results_entropy_accumulation` $\dot\sigma^s(x_u) = R_{\mu\mu}(x_u)J_m^2$), though the text never says it in those words.
- "Do the proposal": main-deck edits to slides 35, 36 and 42, and a backup slide with a new cumulative plot.

Choices made without asking, for the author to confirm:
- The backup is two slides instead of one two-column slide: one on $x_f$ with the new figure, one on $x_v$ with the Chapter 2 boundary-detection figure.
- The new figure is drawn from the dissertation's own 15 nW reconstruction (the Paper 2 figure data behind `fig:rqq_cumulative_99`, `fig:rmumu_convergence`, `fig:rqmu_convergence` and `fig:jq_profiles_x200`). It shows no number on the slide that the dissertation does not state.
- "Effective" is never explained on the slides as "the term has no effect". The dissertation defines $R_{qq}^{\mathrm{eff}} \equiv R_{qq}(x_f)$ because $R_{qq}$ has no far-field limit; the slides say instead that its growth beyond $x_f$ multiplies a vanishing $J_q$.

## Sources (read only; nothing was written there)

All under `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/paper2-ata-interface-vapor/tasks/task049-p33-unheld-vapor-branch-preview/figs/figures/`.

| Use | File | sha256 |
| --- | --- | --- |
| $r_{qq}(x)$, $R_{qq}(x)$ to 1000 Å | `rqq_cumulative/rqq_cumulative_xf_nw9_nw15.csv` | `5d6609e6283aea9213fb3f14c77886dde20ecc6a1b609fdce29f45cdb2cad0fa` |
| $r_{q\mu}(x)$, $R_{q\mu}(x)$ to 900 Å | `rqmu_convergence/rqmu_convergence_nw12_15_18.csv` | `666a523d28827097f9d0fa4be0ccfa3e10e6dc60b59bd3127a2e108e527315bc` |
| $R_{q\mu}/R_{q\mu}^{\mathrm{tot}}$, $R_{\mu\mu}/R_{\mu\mu}^{\mathrm{tot}}$ to 1020 Å | `rqmu_convergence/profiles.csv` | `511efb79116fe5f287e090bd037dc9a2bad8db4a5782b48e6f4eb5cfa0e2b4e1` |
| $J_e$, $J_m$ and LEB $J_q$ to 200 Å | `jq_profiles/Jq_profiles_x200_nw9_nw15.csv` | `18934df6dc6fb7014761ebe9c5ab67503de2af1040bec0f8b6827862ef765dea` |

## The figure

`plot_beyond_xf.py` writes `figures/beyond_xf_nw15.{pdf,png}` for 15 nW: (a) $|J_q(x)|/|J_e|$ beyond $x_v$, with $J_q = J_m r_{q\mu}/r_{qq}$ (far-field convention); (b) $X_q(x)/X_q(\infty) = R_{q\mu}/R_{q\mu}^{\mathrm{tot}}$, $\dot\sigma^s(x)/\dot\sigma^s(\infty) = R_{\mu\mu}/R_{\mu\mu}^{\mathrm{tot}}$ and $R_{qq}(x)/R_{qq}(x_f)$. Shaded: beyond the 300 Å MD sampling window. Panel (a) starts at $x_v$ because inside the interface $|J_q|$ carries the latent heat and reaches about twice $|J_e|$. Run with `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_beyond_xf.py`.

The script stops unless the inputs reproduce the dissertation. Results of the gate:

| Quantity | From the inputs | Dissertation |
| --- | --- | --- |
| $R_{qq}^{\mathrm{int}}$ | $2.85396\times10^{-11}$ | $2.8540\times10^{-11}$ |
| $R_{qq}^{\mathrm{eff}} = R_{qq}(587.3\ \text{Å})$ | $2.35394\times10^{-10}$ | $2.3540\times10^{-10}$ |
| $R_{qq}(300\ \text{Å})$ | $1.37739\times10^{-10}$ | $1.3774\times10^{-10}$ |
| $R_{q\mu}^{\mathrm{tot}}$ | $2.86018\times10^{-6}$ | $2.8602\times10^{-6}$ |
| $X_q$ fraction at $x_f$ | $0.99000$ | 99 % |
| $\dot\sigma^s$ fraction at $x_f$ | $0.999932$ | more than 99.98 % |
| $J_q$ at 35, 100, 200 Å vs. the LEB curve of `fig:jq_profiles_x200` | relative difference below $10^{-6}$ | — |

Beyond the dissertation, for the author's oral answers only, not on any slide: at 15 nW, $|J_q|/|J_e|$ is 0.284 at $x_v$, 0.047 at 300 Å and 0.007 at $x_f$, and $R_{qq}(900\ \text{Å})/R_{qq}(x_f) = 1.44$.

`deck/assets/figures/bk_beyond_xf_nw15.pdf` is the copy the backup slide uses (sha256 `648c69ae3e5a43d1d1a48e9484c78229ea8fe52ac21d720726b22edb567d7fcc`, identical to `figures/beyond_xf_nw15.pdf`).

## Changes in the deck (`deck/build/defense.pptx`, now 55 slides)

| Slide | Title | Change |
| --- | --- | --- |
| 35 | Where the thermal resistance accumulates | Bullets 2–3: "$J_q$ decays while $r_{qq}$ tends to the bulk Fourier value …, so $R_{qq}$ keeps growing" and "$R_{qq}^{\mathrm{eff}} = R_{qq}(x_f)$, at 99 % of $X_q$ …: beyond $x_f$, $R_{qq}$ multiplies a vanishing $J_q$", replacing "no finite limit" and "it depends on that threshold". Notes: new middle paragraph with the argument. |
| 36 | Entropy production and converging resistances | New native equation at the top, $J_q^\infty = 0:\ X_q = R_{q\mu}J_m,\ \dot\sigma^s = R_{\mu\mu}J_m^2$; first bullet "$R_{qq}^{\mathrm{eff}}$ enters neither; $R_{q\mu}$ and $R_{\mu\mu}$ converge to their totals" (replaces the old last bullet). Notes: new first paragraph. |
| 42 | Limitations and open questions | Bullet 3: "$R_{qq}^{\mathrm{eff}}$ is a value at the 99 % threshold, while $X_q$, $\sigma$, $R_{q\mu}^{\mathrm{tot}}$ and $R_{\mu\mu}^{\mathrm{tot}}$ are converged". Notes to match. |
| 47 | Backup: Study 2 (divider) | Subtitle and notes mention the two new slides. |
| 54 | Beyond $x_f$ only the thermal resistance grows | New backup: the figure, the far-field equation, four bullets, full oral answer in the notes. |
| 55 | The vapor boundary $x_v$ and its sensitivity | New backup: Chapter 2 boundary-detection figure, the $x_v$ criterion, the Knudsen layer, 79–96 % against 63.9–97.6 %, the ±2.5 Å shift of Study 1. The notes flag the open item below. |

Before and after renders: `baseline/slide-{35,36,42,53}.png` (before; 53 was the last slide), `after/slide-{35,36,42,47,54,55}.png`.

## Checks (2026-12-01)

- `make DECK=defense`: 0 errors, 12 warnings. All 12 are the intentional card overlaps on slides 6, 7, 41 and 43 that were there before. The native equations on slides 36 and 54 read back to their LaTeX.
- Read the renders of slides 35, 36, 42, 47, 54 and 55: no overflow, nothing near the logo or slide number, captions on one line. Line breaks will differ in PowerPoint.
- Snapshot `deck/build/snapshots/defense_v06.pptx` with its PDF.

## Open

- **Sensitivity scenarios.** The dissertation and the Paper 2 manuscript state the 63.9–97.6 % range "across the declared sensitivity scenarios that vary the interface boundaries and reconstruction closure" but describe neither the scenarios nor the matrix for another $x_v$. Slide 55's notes ask the author to be ready to say what was varied.
- The author's review of slides 35, 36, 42, 54 and 55 in PowerPoint.
