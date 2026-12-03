# Task005 — Backup slides: TST vs atom tracking

Vault task: `PhD/Defense/tasks/005-backup-tst-atom-tracking.md`

A standalone 4-slide backup file, `backup-tst.pptx`, on SMU's template, for the author to insert into the defense deck by hand (PowerPoint: Home › New Slide › Reuse Slides, keep source formatting). It answers how well transition state theory (TST) predicts the condensation coefficient that atom tracking (AT) counts. AT is the ground truth; TST is the prediction under test. None of this work is in the dissertation, and every slide carries the tag "Beyond the dissertation · unpublished work". It supports question X8 in `prep/committee-questions.md` (what changes for water).

## Decisions (author, 2026-12-01)

- Frame every slide as "does TST capture AT?", not the reverse.
- Argon and water, with a separate slide for the electric-field effect: 3 slides.
- Regenerate the argon figure from its CSV, values unchanged; reuse the water figures of Project_4 as they are.
- Label the slides as beyond the dissertation.
- Add a first slide with rendered pictures of the two systems: still images, not a movie; one per system; a side strip of the wall and both films (author, 2026-12-01).

## Slides

0. **Argon and water films behind the TST comparison.** OVITO stills `figures/argon_film_100K.png` (argon on platinum, 100 K, run_316015, frame 699 = 39 ns) and `figures/water_film_450K.png` (SPC/E water on Stillinger–Weber silicon, 450 K, no field, run_338690, frame 500 = 61 ns), each a 30 nm window around the wall at the same scale, with a 5 nm bar. Made by `movies/render_films.py` (`movies/README.md`, "Film systems").
1. **Argon: TST matches atom tracking from 100 to 115 K.** Figure `figures/argon_tst_vs_at.pdf`; the TST expression as native equations, $\alpha_c^{TST}=(1-A)\exp[-A/(2(1-A))]$ with $A=(\rho_v/\rho_l)^{1/3}$.
2. **Water: TST follows atom tracking from 400 to 500 K.** Project_4 `alpha-parity.pdf`.
3. **An electric field lowers α more than TST predicts.** Project_4 `alpha-tst-vs-at.pdf` and the table of $\alpha(T,E_{max})/\alpha(T,0)$.

## Sources (read only; nothing was written there)

| Use | File | sha256 |
| --- | --- | --- |
| Argon values | `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/Paper2/transition_state_theory_comparison_with_errors.csv` (each row repeated; one row per run kept) | `d657a6ad05ed864da3ec4fdcb5ea4413b0464de3ce83f3e48429a4a37799731f` |
| Water values | `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/Project_4/DataProcessing/Figure_Generation/mass_accommodation_coef/alpha_comparison.csv` | `75616ecc84f2cc704cff56df1646f762228a28010200940dab3f081993dd0e59` |
| Water statistics and caveats | same folder, `README.md` (2026-09-08) | `6af02d9a60e9e846b793fadab351e2c52807b4a2a21a0d658972b3e42f4bc1c1` |
| Water parity figure | same folder, `images/alpha-parity.pdf` | `5afda1d2dafa98c44b549afbae1c8403dcf13956a7bf844409b420b848eb774b` |
| Argon film still | `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/water-MD/1D-WaterSimulations/1D-v6/1D-ArPt-cases/Batch_2/run_316015/platinumargon_nve.lammpstrj` | — |
| Water film still | `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/water-MD/1D-WaterSimulations/1D-v6/4th_Batch/run_338690/siliconwater_efield.lammpstrj` | — |
| Water α vs E figure | same folder, `images/alpha-tst-vs-at.pdf` | `94e039db15d1643544cf7a64e1a7f2cec60b02ee6a31393d951fee953be30f48` |

Vault background: `Inbox/project_4/atom-tracking-mac-and-tst.md` (2026-08-01; its table predates the canonical CSV and differs from it, e.g. 350K_000E AT 0.979 there vs 0.929 in the CSV; the CSV is used) and `_temporary/Project_4/tasks/005-alpha-tst-vs-atom-tracking.md`.

## Files

- `plot_argon_tst.py` — regenerates `figures/argon_tst_vs_at.{pdf,png}` and `figures/argon_tst_vs_at.csv` (the plotted, deduplicated values). Run with `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python plot_argon_tst.py`; the deck venv has no matplotlib.
- `deck/decks/backup_tst.py` — the deck script; `make DECK=backup_tst` in `deck/` builds `deck/build/backup-tst.pptx`, renders and checks it.
- `deck/assets/figures/bk_argon_tst_vs_at.pdf`, `bk_water_alpha_parity.pdf`, `bk_water_alpha_vs_E.pdf`, `bk_argon_film.png`, `bk_water_film.png` (with their `.json` records) — the copies the slides use.
- `figures/argon_film_100K.{png,json}`, `figures/water_film_450K.{png,json}` — the stills and their records (frame, time, liquid/vapor counts, px per Å).
- `backup-tst.pptx` (45.0 MB, git-ignored), `backup-tst.pdf` (LibreOffice render), `figures/contact-sheet.png` — the build of 2026-12-01.

## Checks (2026-12-01)

- `make check`: 0 errors, 0 warnings (4 slides). Both native equations read back to their LaTeX.
- Stills: argon 3,561 liquid + 619 vapor = 4,180 Ar in two liquid clusters, 2,178 Pt; water 3,801 liquid + 67 vapor = 3,868 molecules in two liquid clusters, 1,666 Si.
- All three slides reviewed in the render.
- Numbers checked against the sources: argon mean $|\alpha_c-\alpha_e| = 0.0046$ (7 runs); TST below AT by 0.095 (80 K) and 0.080 (85 K); at 100, 105 and 115 K the TST–AT gap (0.011, 0.005, 0.010) is smaller than the AT standard deviation. Water statistics ($r=0.969$, bias +0.037, RMS 0.052, max 0.103 at 400K_075E, 11 of 14 above 1:1) and the strongest-field ratios are those of the Project_4 README.

## Caveats carried in the speaker notes

- Argon: these are argon–platinum simulations (`water-MD/1D-WaterSimulations/1D-v6/1D-ArPt-cases`), not the dissertation's nanochannel. The comparison table has no 110 K row and no NIST value at 80 K. There is no written report for this set; the notebook `AliLAB/Paper2/PostProcess/saturation_Densities.ipynb` is the only analysis.
- Water: 350 K is not a measurement (0–11 reflections in 9 ns). The +0.04 offset is systematic; the project's own reading (35 Å slab vs ~8–10 Å interface) is untested. The 350 K row is not in the slide 3 table.
- Slide 3's "TST sees the field only through ρ_v/ρ_l" follows from the TST expression; the notes' inference that the field changes the interface beyond the density ratio is marked as the author's reading.

## For the author

- The water wall is crystalline silicon with a Stillinger–Weber potential (`Si.sw` in the input); Paper 3's schematics call it "silica". Slide 0 says silicon.

- Check the two native equations on slide 1 in PowerPoint; the render shows their LaTeX fallback.
- The file carries the template's photos (45.0 MB); Reuse Slides copies only the three slides.

## Status

Built and checked. Waiting for the author to insert the slides.
