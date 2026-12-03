# Plan: restructure the introduction (Proposal A)

Status: approved by the author and built, 2026-12-01 (snapshot `deck/build/snapshots/defense_v02.pptx`). See "Outcome" at the end for what differs from this plan.

## Author's decisions (2026-12-01)

1. Proposal A: a short shared opening, with each study's background moved to the start of that study.
2. Slide 3 uses option 1 only: Badam et al. 2007's measured profiles beside the Chapter 3 temperature profiles. No inset of the control-volume schematic.
3. The application slide stays exactly as it is: the four text boxes and the red callout, with no pictures.
4. No first-page thumbnails on the Study 1 and Study 2 dividers.
5. The work happens in this task, tracked in the vault; the deck script stays the source of truth.

## New sequence

Numbers in parentheses are the current slide numbers in `baseline/defense_before.pptx`.

| New | Slide | Source | Change |
|---|---|---|---|
| 1 | Title | (1) | none |
| 2 | Interfacial phase change in heat-transfer technology | (3) | none |
| 3 | Temperature jump slide (title below) | new | new slide |
| 4 | Continuum models need interfacial closures | (4) | none |
| 5 | Two closures slide (title below) | new | condenses (5)–(9) |
| 6 | Map slide (title below) | new | merges (2) and (10) |
| 7–9 | Nanopump; domain and cases; equilibrium and boundaries | (11)–(13) | none |
| 10 | Study 1 divider | (14) | none |
| 11 | Accommodation coefficients are the weak link | (6) | moved |
| 12–21 | Study 1 | (15)–(24) | none |
| 22 | Study 2 divider and bridge | (25) | none |
| 23 | Temperature jumps call for a heat closure | (7) | moved; first bullet trimmed (now on slide 3) |
| 24 | Irreversible thermodynamics: forces and resistances | (8) | moved |
| 25 | Resistivities from MD and the integration domain | (9) | moved |
| 26–45 | Study 2 and closing | (26)–(45) | none |

Removed as separate slides: (2) "Two questions, one steady condensing system" and (10) "Objectives and contributions", whose content goes to slide 6; and (5) "Kinetic theory closes the mass flux, not the heat flux", whose point and HKS equation go to slide 5. The full HK and HKS derivation stays on slides 15–16 of the current deck (new 13–14). The deck keeps 45 main slides.

## Time budget (about 1 minute per slide)

| Part | New slides | Minutes |
|---|---|---|
| Opening | 1–6 | 6.5 |
| Simulation methodology | 7–9 | 4 |
| Study 1, with its background | 10–21 | 11.5 |
| Study 2, with its background | 22–40 | 20.5 |
| Closing | 41–45 | 5 |
| Total | 45 | about 47.5 |

## Slide 3: the temperature jump, measured and simulated

- Title (one line, at most 55 characters), to choose: "Temperature jumps at interfaces under phase change" (50) or "Interfacial temperature jumps, measured and simulated" (53).
- Left: Badam et al.'s measured temperature profiles (`figures/astfe26-s02-image12.jpeg`, copied to `deck/assets/figures/lit_badam2007_temperature_jump.jpeg` at build). Caption: "Measured during evaporation of water (Badam et al., 2007, Exp. Therm. Fluid Sci.)". The caption must say evaporation: the experiment is not a condensing interface.
- Right: panel (b) of `Fig3_1.png` (temperature profiles across the condensing interface, 0, 12, 15 and 18 nW), cropped from the dissertation figure and enlarged. Caption: "NEMD, condensing argon interface (Ersoy et al., 2026, IJHMT)".
- One or two lines of text, in the dissertation's words: interfacial temperature discontinuities are recognized and documented experimentally, and measured jumps vary by nearly two orders of magnitude across studies (Ch. 1, citing Chen 2024); in our simulations the equilibrium case shows no jump, the NEMD cases a jump of up to approximately 35 K, growing with the heating and cooling rate (Ch. 3).
- Notes: the system itself is introduced on slide 7; here it is only "our simulations". Dissertation check 1 of the task001 outline still applies (the table's 1.0 K for the equilibrium case against the text's "no temperature jump"); the slide uses the text's wording.

## Slide 5: two closures, two open problems

- Title, to choose: "Two candidate closures, each with an open problem" (49) or "Two routes to an interfacial closure" (35).
- Two columns in the Study colours (blue left, red right), like the current Summary slide.
- Left, "Kinetic theory (HK, HKS)": the `HKS_NET` equation; closes the mass flux of a sharp interface; needs evaporation and condensation coefficients, which cannot be measured directly, are often fitted, and whose reported values scatter widely; gives no condition for the heat flux. Bottom line: Q1 in short form, "How well do HK and HKS describe the measured fluxes?"
- Right, "Irreversible thermodynamics": the `LIT_MATRIX` equation; driving forces from the differences in temperature and chemical potential; a resistivity matrix couples heat and mass, consistent with the second law; needs the resistivities of the interface and of the adjacent vapor. Bottom line: Q2 in short form, "How are the resistances shared between the interface and the vapor?"
- Citations: Hertz 1882; Knudsen 1950; Schrage 1953; Kjelstrup & Bedeaux 2008. The literature detail stays on the moved slides (new 11 and 23–25).

## Slide 6: questions, studies and contributions

- Title, to choose: "Two questions, two studies, three contributions" (47) or "Objectives and contributions" (kept from the current slide 10).
- Drawn as a tree, like the reference defense's overview: at the top, one sentence from the abstract ("molecular dynamics simulations to examine two such closures at a steady, planar condensing argon interface"); two branches, each with the full question in the first person, the study, its chapter and paper, and its contributions; at the base, Chapter 2, the shared simulations.
- Branch 1: Q1; Study 1, Chapter 3, Ersoy et al., 2026, IJHMT; contribution 1 (atom tracking decomposes steady net condensation into evaporation, condensation and reflection, and gives both coefficients without fitting).
- Branch 2: Q2; Study 2, Chapter 4, Ersoy et al., under review, Phys. Fluids; contributions 2 (the local thermal-resistivity peak reconstructed as a continuous profile, with Chapter 4's "to our knowledge, this is the first" wording kept in the notes) and 3 (resistance matrices for continuum models that resolve the adjacent vapor and for models that include it in an effective boundary condition).
- Text from the current slides (2) and (10), which passed the task001 fact check; no new claims.
- Notes: the roadmap of the talk (methods, Study 1, Study 2, summary), which replaces the five numbered parts of slide (2).

## Moved slides

- (6) goes after the Study 1 divider unchanged; its notes gain one opening line that ties it to Q1.
- (7), (8), (9) go after the Study 2 divider and bridge (25). The first bullet of (7) (jumps recognized, nearly two orders of magnitude) is dropped because slide 3 now says it; its Chen figure and the heat-closure bullets stay. The bridge's notes are checked so that they do not repeat (7).

## Script changes (after approval)

- `part_a.py`: slides 1–9 in the new order; the new slides 3, 5 and 6; slides (2), (5) and (10) removed; (6)–(9) moved out.
- `part_b.py`: slide (6) after the Study 1 divider.
- `part_c.py`: slides (7)–(9) after the bridge, with (7) trimmed.
- `defense.py`: the docstring's slide ranges (part_a 1–9, part_b 10–21, part_c 22–40, part_d 41–45) and a pointer to this plan.
- `deck/assets/figures/`: add the Badam figure and the cropped panel (b) of `Fig3_1.png`.

## Acceptance checks

1. `make DECK=defense` builds; `make check` reports 0 errors (titles fit on one line, fonts, equations, alt text, notes on every slide).
2. The PNGs of every new or moved slide (new 3, 5, 6, 11, 23–25), and of their neighbours, are read for overflow, crowding and layout.
3. 45 main slides; every title at most 55 characters; every number on the new slides found in the dissertation source unchanged.
4. A before/after contact sheet in this folder (`baseline/contact-sheet_before.png` against the new build).

## Outcome (2026-12-01)

Built as planned, with 45 main slides; `make check` reports 0 errors (14 warnings, all text laid over cards by design, as on the existing slides). The renders of slides 2–7, 10–12 and 21–26 were read. Titles chosen by Claude because the author approved without picking: "Interfacial temperature jumps, measured and simulated", "Two candidate closures, each with an open problem", "Two questions, two studies, three contributions".

Differences from the plan:

- Slide 3: Badam et al.'s figure exists only at 500 px (ASTFE 2026 deck; no larger copy in any deck, and the paper is not in the Literature library), so it is placed 3.3 in wide to stay at the check's 150 dpi, smaller than the NEMD panel beside it. A sharper but different Badam figure (one heating case, 626 px) is on MNHMT 2024 slide 2.
- Slide 5: the left column shows the general kinetic-theory form $m''_{net}=\alpha_e m''_{out}-\alpha_c m''_{inc}$ (`KT_NET`, the same LaTeX as Study 1's Hertz–Knudsen net-flux line) instead of the full HKS relation, which did not fit half the slide at a readable size. The HKS relation stays on its Study 1 slide.
- Slide 6: the top of the tree is "One MD system: a steady, planar condensing argon interface (Chapter 2)" instead of the abstract sentence, and the separate base strip (Chapters 2 and 5) was dropped, so that the question cards fit; the notes still give the abstract's framing and the roadmap. Contribution 3 reads "Resistance matrices: closures for two kinds of continuum model" (slide 40's wording); the notes keep the full sentence.
- Code: the four moved slides live in `deck/decks/defense_parts/background.py`; `part_b` and `part_c` call them after their dividers. `HK_NET`, used only by the removed slide, was deleted.

Evidence: `results/opening_before_after.png` (v01 slides 1–14 against v02 slides 1–11 and 22–25) and `results/contact-sheet_after.png`.
