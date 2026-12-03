# Task012 — Backup slide: why the nanopump is steady and its interface stationary

Vault task: `PhD/Defense/tasks/012-nanopump-steady-state-backup.md`

One standalone backup slide, `backup-nanopump-steady.pptx`, on SMU's template, for two linked questions (X20 in `prep/committee-questions.md`): how does the phase-change-driven nanopump stay at steady state with a stationary interface, and why does the mass flux become nearly constant once the meniscus has receded? It shows the close-up movie of the evaporating meniscus (`md-evap-closeup`). The author inserts it into the defense deck by hand (PowerPoint: Home › New Slide › Reuse Slides, keep source formatting). In scope: this folder, the deck script `deck/decks/backup_nanopump_steady.py`, the figure copy in `deck/assets/figures/`, and X20. Out of scope: the main deck, the dissertation and the simulation folders (read only; no new simulation).

Author's requests (2026-12-02): a standalone backup slide with the evaporating-meniscus movie; the answer may also explain why the mass flux levels off after the meniscus has receded.

## The argument

1. **Steady.** Equal heat is added and removed, and the box is closed and periodic: what evaporates crosses the vapor, condenses and flows back through the channel. No atoms are inserted, deleted or relocated.
2. **Stationary.** The meniscus regulates itself: if evaporation outruns the return flow, it curves more or recedes until they match. The condensing interface follows, because the amount of liquid is fixed.
3. **Evidence.** The dissertation says "minimal motion" and "stable position" but shows no position against time. Measured here from the stored runs: at 15 nW both interfaces fluctuate by 0.3 nm (one standard deviation) during the 20 ns of sampling, while a net 49 % of the liquid count goes around the loop. Without return flow they would move 16 and 19 nm.
4. **Plateau.** From 12 nW the meniscus lies past the end of the heated wall. Vapor escapes less easily from deeper in the channel, and the adsorbed layer left on the heated wall limits evaporation (Chapter 3's two reasons). The evaporator then sets the mass flux of the whole loop, and extra heat raises the temperature.

## Where each claim comes from

| On the slide or in its notes | Source |
| --- | --- |
| Equal heating and cooling, periodic box, 50 ns to steady state, 20 ns of sampling, pinned (3–9 nW) and receding (12–18 nW) regimes | Dissertation Chapter 2, Equilibration, Heating and Cooling, and Simulated Cases |
| "statistically stationary", "no net accumulation or depletion of mass" | Chapter 3, Detection of mass accommodation coefficients |
| Net flow rate 590.75 Ar/ns (15 nW), 620.76 (9 nW), 583.67 (18 nW); $\Delta T$ 7.0 and 34.1 K | Chapter 3, Tables `tab:Lagrangian-Framework-Table` and `tab:thermal-performance` |
| Panel (b), $\lvert J_m\rvert$ at the ten rates | Appendix A, Table `tab:production_parameters` (plotted in Chapter 4, Fig. `fig:flux_vs_nw`a) |
| Two reasons for the plateau | Chapter 3, text after Fig. `fig:massflowrate_and_evaporating_menisci_regimes`, citing Lu et al. 2015 and Ozsipahi et al. 2022 |
| The evaporator limits the condensing interface | Chapter 4, Force–Flux Consistency: recession "limits the evaporation supplying the condensing interface" |
| Self-regulation of the meniscus | Lu et al. 2015, abstract (MIT DSpace 1721.1/111179): "the self-regulation of the shape and position of the liquid–vapor interface in response to different operating conditions"; Ozsipahi et al. 2022 (Literature library): "the meniscus shifts from the pinned region to the receding regime … in order to compensate for the pressure drop inside the nanochannel", and "the transmission probability of Ar vapor from the interface to the channel outlet decreases" |
| What drives the liquid back | Akkus & Beskok 2019 (library, arXiv version): capillary pressure, and a liquid density gradient when the meniscus vanishes |
| How others hold an interface | Heinen et al. 2019, introduction and method; Ozsipahi et al. 2022: "deleting the evaporating atoms results in higher mass flow rates than expected" |
| Panels (a) and (c), the 16 and 19 nm without return flow (notes only; the author removed their dashed lines from panel (a), 2026-12-02), 49 %, 0.3 nm, flow in the liquid and the vapor, wall temperatures during sampling, total energy | This task, below; **not in the dissertation** |

Only the abstract of Lu et al. 2015 could be read; the escape-probability argument is quoted as Chapter 3 makes it and is also in Ozsipahi et al. 2022.

## New measurements (stored runs, read only)

Runs are in `Paper1/Revision_4/`. For each rate, the 50 ns heating run and the 20 ns data-acquisition run are one simulation: the script checks that the restart file that ends the first is byte-identical to the one that starts the second. The data-acquisition runs of 13, 14, 16 and 17 nW are `run_349884–349887`, the ones behind the Paper 2 data. Values are over the 20 ns of sampling.

| Rate (nW) | Meniscus depth (nm) | s.d. (nm) | Condensing interface (nm) | s.d. (nm) | Heated wall (K) |
| --- | --- | --- | --- | --- | --- |
| 3 | -0.9 | 0.42 | 39.5 | 0.34 | 115 |
| 6 | 0.1 | 0.37 | 39.6 | 0.21 | 119 |
| 9 | 1.7 | 0.51 | 39.8 | 0.18 | 123 |
| 12 | 8.2 | 0.41 | 43.6 | 0.32 | 135 |
| 13 | 9.8 | 0.42 | 45.3 | 0.29 | 155 |
| 14 | 10.5 | 0.36 | 45.8 | 0.25 | 169 |
| 15 | 10.8 | 0.34 | 46.1 | 0.26 | 180 |
| 16 | 11.6 | 0.29 | 46.8 | 0.25 | 204 |
| 17 | 12.3 | 0.29 | 47.6 | 0.19 | 232 |
| 18 | 12.3 | 0.32 | 47.4 | 0.22 | 239 |

Positions are measured along the channel from the start of the heated wall (raw $x=156.3$ Å); the heated section is 7.86 nm long. The meniscus position is where the density on the channel axis (central 20 Å) is halfway between liquid and vapor, and the condensing interface is the same for the whole cross-section. At 15 nW it agrees with task010's value ($x=617.4$ Å, here 617.1 Å), and the liquid count of the last frame (23,939) is the one recorded for the dissertation's domain figure.

- **Not frozen, statistically stationary.** Over the ten rates, the mean position of the last 5 ns differs from that of the first 5 ns by at most 0.76 nm (3 nW, both interfaces together). At 15 nW the interfaces still creep by about 1 nm between 20 and 50 ns, before sampling.
- **Closed loop, measured.** At 15 nW the net flow is $596\pm76$ Ar/ns through the liquid in the channel and $603\pm10$ through the vapor (standard errors from 1 ns blocks), in the same direction around the loop. The dissertation's value, from its own vapor window, is $590.75\pm4.34$.
- **Coupling.** At 15 nW the meniscus depth and the heated-wall temperature fluctuate together (correlation 0.79 of 1 ns means, 20–70 ns). The wall averages 180 K during sampling, below the roughly 190 K it reaches at 50 ns in the appendix figure.
- **Energy.** The total energy at 15 nW has a standard deviation of 0.15 eV over the sampling, in which about 1,870 eV passes through.

## Files

- `measure_histories.py` — interface positions, liquid count and wall temperatures against time; `python3.10 measure_histories.py 0 3 6 9 12 13 14 15 16 17 18` takes about 1 minute per rate. Writes `results/histories_*.csv`, `walls_*.csv`, `summary_*.json`.
- `measure_flow.py` — net flow along the loop at 15 nW from the stored velocity profiles (5.3 GB, about 10 minutes). Writes `results/flow_15nW.{csv,json}`.
- `plot_steady.py` — `figures/nanopump_steady.{pdf,png}` and `results/derived.json`, the numbers quoted on the slide and in the notes.
- `deck/decks/backup_nanopump_steady.py` — the deck script; `make DECK=backup_nanopump_steady` in `deck/`. It uses `deck/assets/figures/bk_nanopump_steady.pdf` (copy) and `deck/assets/media/md-evap-closeup.mp4`.
- `backup-nanopump-steady.pptx` (85.9 MB, git-ignored), `backup-nanopump-steady.pdf` (LibreOffice render, without the movie), `figures/slide-01.png` — the build of 2026-12-02.

## Checks (2026-12-02)

- `make check`: 0 errors, 0 warnings. The slide was reviewed in the render.
- Not checkable here: whether the movie plays, and line breaks, in PowerPoint.

## For the author

- **Panels (a) and (c) are new results.** Decide whether you are comfortable showing them; the slide says "new analysis of the stored runs" and the notes say what is not in the dissertation.
- **Two vapor heat rates in the dissertation.** Chapter 3 (Table `tab:thermal-performance`) gives $\dot Q_{\mathrm{vap}}=4.66$ nW at 15 nW and 5.81 nW at 18 nW, about 30 % of the applied rate. Appendix A, Fig. `fig:heat` shows about 3.2 and 4.1 nW, which is $J_eA_{\mathrm{cs}}$ of Chapter 4 ($J_m h_\infty A_{\mathrm{cs}}=3.24$ and 4.10 nW), about 22 %. The ratio is 1.4–1.5 at every rate. The cause was not investigated. The notes therefore say only that the rate "roughly doubles" from 9 to 18 nW, which holds for both.
- **Legend of Fig. `fig:heat`, right panel.** The panel has six curves and the legend seven rates, so by colour the equilibrium case carries about 2.4 nW. Read as 3, 6, 9, 12, 15 and 18 nW from the bottom, the curves add up with the left panel to the applied rate within about 0.3 nW, so the colours of the lower curves look shifted by one case.

## Status

Built and checked. Waiting for the author's review in PowerPoint and insertion into the deck.
