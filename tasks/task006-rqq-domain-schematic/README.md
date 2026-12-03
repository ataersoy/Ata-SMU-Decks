# Task006 — Own r_qq(x) schematic for the integration-domain slide

Vault task: `PhD/Defense/tasks/006-rqq-domain-schematic.md`

Replace Figure 3 of Stierle et al. 2020 on the slide "Resistivities from MD and the integration domain" (`md_resistivities` in `deck/decks/defense_parts/background.py`, slide 25) with the author's own schematic of the local thermal resistivity $r_{qq}(x)$ across the liquid–vapor interface, shading the dissertation's two integration domains ($R_{qq}^{\mathrm{int}}$ over $[x_l, x_v]$ and $R_{qq}^{\mathrm{eff}} = R_{qq}(x_f)$ over $[x_l, x_f]$), and remove every Stierle citation from the slide text and the deck notes. In scope: the plot script and figure here, the copy in `deck/assets/figures/`, the slide and notes in `deck/decks/defense_parts/`, the rebuild and the checks, and an appended note in `prep/literature-map.md`. Out of scope: the dissertation, the Paper 2 workspace (read only), and `prep/committee-questions.md`.

## Author's decisions (2026-12-01)

- Shade the dissertation's two domains, $R_{qq}^{\mathrm{int}}$ and $R_{qq}^{\mathrm{eff}} = R_{qq}(x_f)$, not Stierle's diffuse-vs-sharp (excess) split, which the dissertation does not define.
- No Knudsen layer in the schematic.
- The curve need not be the measured profile: a schematic. It is an analytic shape fitted to the 15 nW profile, with only the slow vapor tail compressed so that $x_f$ fits on the axis; no numbers on the axes.
- Remove Stierle from the slide (bullet, caption, alt text, citation line, notes) and from the Part C notes.

## Sources (read only; nothing was written there)

| Use | File | sha256 |
| --- | --- | --- |
| 15 nW local $r_{qq}(x)$ (shape fit and check) | `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/paper2-ata-interface-vapor/tasks/task049-p33-unheld-vapor-branch-preview/figs/figures/local_rqq/local_rqq_nw15.csv` | `b2a2b852720f667d34066144a997122ffbc20236281b62bbbc5b07a9c9ef39e3` |
| Far-field $r_b$ = 3.29e-3 and $x_f$ = 587 Å at 15 nW | same task, `figs/figures/rqq_cumulative/rqq_cumulative_xf_nw9_nw15_values.csv` | — |
| Definitions, regions and shape | dissertation `src/coupled-resistivities.tex`: `eq:theory_local_rqq`, `eq:theory_resistance_integrals`, line 204 ($R^{\mathrm{eff}}_{qq}\equiv R_{qq}(x_f)$), line 261 (regions), lines 367–373 (peak 24–27 Å beyond $x_l$) | — |

## The schematic

- $x$ in units of the interface width ($x_l = 0$, $x_v = 1$, i.e. 35 Å); $r_{qq}$ in units of its peak. $x_f$ is drawn at $3.6\,x_v$ (at 15 nW it is $16.8\,x_v$): not to scale.
- Shape: a liquid level, a skewed peak and a slow vapor-side excess, $r = r_l + (r_b - r_l)\,\sigma_s + \sigma_r\,[a\,e^{-(x-x_r)/\ell_1} + b\,e^{-(x-x_r)/\ell_2}]$. Fitted to the normalized 15 nW profile on $-0.54 \le x \le 2.8$ with rms 0.0034 of the peak (parameters `FIT` in the script). The schematic keeps the fit and shortens $\ell_2$ from $4.68$ to $0.75$ (`SCHEMATIC`), so the tail reaches $r_b$ by $x_f$.
- Result: peak at $0.697\,x_v$ (24.4 Å), $r(x_v) = 0.43$ of the peak (0.46 in the profile), $r(x_f) - r_b = 0.003$ of the peak. `figures/shape_check.png` overlays the profile, the fit and the schematic.
- Colours: curve red `CC0035`, $[x_l, x_v]$ blue `354CA1`, $[x_v, x_f]$ teal `59C3C3` with dots; STIX serif text as in the dissertation figures.

## Files

- `plot_rqq_domain_schematic.py` — writes `figures/rqq_domain_schematic.{pdf,png}` and `figures/shape_check.png`. Run with `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I plot_rqq_domain_schematic.py`; the deck venv has no matplotlib.
- `deck/assets/figures/sch_rqq_integration_domains.pdf` — the copy the slide uses (sha256 `06d9dc1e8497c9657672191f90014574e6b251abba0447425b8b39f99bab42e7`, identical to `figures/rqq_domain_schematic.pdf`).
- `figures/slide-25_after.png` — the render of the changed slide.

## Changes outside this folder

- `deck/decks/defense_parts/background.py` (`md_resistivities`): new figure at `box=(7.7, 1.0, 5.25, 4.5)`, new alt text, caption "Schematic, not to scale: R_{qq}^{int} up to x_{v}, R_{qq}^{eff} up to x_{f}", bullet without "(Stierle 2020)", Stierle dropped from the citation line, and the notes now explain the two areas instead of crediting Stierle.
- `deck/decks/defense_parts/part_c.py` (slide 34, "The temperature jump as a resistivity peak"): the notes' "(If asked: the schematic in Stierle et al. 2020 …)" line removed.
- `prep/literature-map.md`: the Stierle row notes that neither of its figures is on the slides any more.
- `deck/assets/figures/lit_stierle2020_fig03.jpg` and `lit_stierle2020_fig05.jpg` are left in place, unreferenced (untracked; delete only on the author's word).

## Checks (2026-12-01)

- `grep -rni stierle deck/decks/`: no hits.
- `make DECK=defense`: 0 errors, 14 warnings, all the intentional card overlaps on slides 6, 7, 9, 41 and 43 that were there before.
- Render read: slide 25 (figure fills the right column, caption on one line, clear of the bullets, the citation line and the SMU logo) and slide 34 (unchanged on screen). In the LibreOffice render the teal area's dots are lost at 1600 px; they are in the 300 dpi picture PowerPoint shows.
- Snapshot `deck/build/snapshots/defense_v04.pptx` with its PDF.

Open: the author's review of the schematic in PowerPoint.
