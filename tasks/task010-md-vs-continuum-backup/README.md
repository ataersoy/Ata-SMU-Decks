# Task010 — Backup slides: MD and continuum solvers

Vault task: `PhD/Defense/tasks/010-md-vs-continuum-backup.md`

A standalone 2-slide backup file, `backup-md-continuum.pptx`, on SMU's template, for the question "how do your MD simulations work, and how do they differ from a continuum (CFD) solver for the same problem?" (X18 in `prep/committee-questions.md`). The author inserts it into the defense deck by hand (PowerPoint: Home › New Slide › Reuse Slides, keep source formatting). In scope: this folder, the deck script `deck/decks/backup_md_continuum.py` and the copies in `deck/assets/figures/`. Out of scope: the main deck, the dissertation and the simulation folders (read only).

Author's decision (2026-12-02): as many slides as needed, but not more than 2.

## Slides

1. **MD computes what a continuum solver must be given.** The same window of the nanochannel (the condensing end) as each method sees it, the governing equations, and a comparison: unknowns, what is given, the interface, how fields are obtained, reach. The notes hold the full oral answer (how the MD works in this case) and the follow-ups: is the continuum valid here, what MD assumes, how heat is applied, cost.
2. **With the right closures, continuum follows MD.** External evidence: Chandra et al. (2021) solved one argon nanochannel with both methods. Their Figs. 1 and 2, the errors of their Table 2, and what this work adds.

## Sources (read only; nothing was written there)

| Use | Source |
| --- | --- |
| MD facts on slide 1 and in its notes | Dissertation Ch. 2 (domain, potentials, procedure, time steps, sampling, Irving–Kirkwood), Ch. 3 (atom tracking), Ch. 4, Knudsen Layer and Mean Free Path ($\ell_{\mathrm{mfp}}=26.0$ Å, $1.34$, $1.0$–$2.4$ and $4.0$–$8.0\,\ell_{\mathrm{mfp}}$) |
| Continuum side of slide 1 | Dissertation Ch. 1, second paragraph and the paragraph on closures (zero-thickness surface, closures); Chandra et al., 2021, Sec. 2 (conservation laws, $\mathbf q=-\lambda\nabla T$, interface conditions) |
| MD panel | `Paper1/Revision_4/Batch_5/run_286742/NEMD_argon.xyz`, frame 400 (the 15 nW run and frame of the deck's other MD pictures) |
| `fix ehex` and the cost (notes only, not in the dissertation) | same folder, `input_NEMD_dataAcquisition` (sha256 `a741b3e3…30e8`) and `log.lammps` (sha256 `28d5567e…5a`): 20,000,000 steps, 1 MPI task, one GPU, wall time 20:46:00 |
| Slide 2 | `Literature/md-phase-change/chandra-2021-on-the-applicability-of-continuum-scale-models-for-ultrafast/` (`paper.md`, `figures/fig-01.jpg`, `fig-02.jpg`), doi 10.1016/j.ijmultiphaseflow.2020.103508. Table 2 errors are rounded to one decimal: 20.70, 49.97, 6.02, 15.72, 6.54, 8.33 % |
| Adsorbed-layer remark in the notes of slide 2 | Ozsipahi & Beskok, 2023, Langmuir, abstract (`Literature/group-nanochannel-md/ozsipahi-2023-…/paper.md`) |

## Files

- `render_md_panel.py` — renders `figures/md_window.png` with OVITO through `movies/render.py`, unchanged, and measures the half-density position of the interface (raw $x = 617.4$ Å, mean of 20 stored frames of the last 10 ns), recorded in `figures/md_window.json`. Run as its docstring says (about 1 minute on the login node).
- `plot_panels.py` — draws `figures/panel_continuum.png` and `figures/panel_md.png`. The continuum panel is a schematic with an illustrative mesh, not a simulation; its sharp interface sits at the measured half-density position.
- `deck/decks/backup_md_continuum.py` — the deck script; `make DECK=backup_md_continuum` in `deck/`.
- `deck/assets/figures/bk_panel_continuum.png`, `bk_panel_md.png`, `lit_chandra2021_fig01.jpg`, `lit_chandra2021_fig02.jpg` — the copies the slides use.
- `backup-md-continuum.pptx` (44.0 MB, git-ignored), `backup-md-continuum.pdf` (LibreOffice render), `figures/contact-sheet.png` — the build of 2026-12-02.

## Checks (2026-12-02)

- `make check`: 0 errors, 0 warnings. Both native equations read back to their LaTeX.
- Both slides reviewed in the render.
- Not checkable here: the native equations and line breaks in PowerPoint.

## For the author

- **Pt atom count.** The dissertation (Ch. 2) and main-deck slide 10 say 12,800 Pt atoms; the stored trajectory and log of the 15 nW run have 12,880 (26,082 Ar + 12,880 Pt = 38,962). The backup slides give no Pt count.
- **Bin size.** Ch. 2 says $\sigma_{Ar}/7$ (0.486 Å) bins; the input of this run bins at 0.392 Å. Post-processing may re-bin; not checked. The backup slides give no bin size.
- **APS DFD 2023 talk.** Only the title, authors and first words of the abstract of Ajaev, Ozsipahi and Beskok's continuum-versus-NEMD comparison could be read. The notes name the talk and state none of its findings.

## Status

Built and checked. Waiting for the author's review in PowerPoint and insertion into the deck.
