# Task013 — Backup slide: the Helmholtz-energy equation of state (HEOS)

Vault task: `PhD/Defense/tasks/013-heos-backup.md`

Six standalone backup slides, `backup-heos.pptx`, on SMU's template, for D3 and X4 in `prep/committee-questions.md`. Slides 1–3: what an HEOS is, how a state follows from $T$ and $p$, and how the dissertation uses it. Slides 4–6: a proposed solver that combines an HEOS, the MD resistance matrix and the vapor energy balance (future research). The author inserts them into the defense deck by hand (PowerPoint: Home › New Slide › Reuse Slides, keep source formatting). In scope: this folder, `deck/decks/backup_heos.py`, the figure copies `deck/assets/figures/sch_heos_*.pdf`, D3 and X4, and the pointer in `AGENTS.md`. Out of scope: the main deck and the dissertation.

Author's decisions (2026-12-02): (1) the slides and notes carry only dissertation content and cited literature; a new check of a Lennard-Jones HEOS against the stored MD results was offered and left out. (2) The first version, one slide, was too dense: expand the mathematics, and add the solver with schematics, with the liquid side known from its thermal state and the vapor side from the incoming flow or a point in the conductive region. The first version is `deck/build/snapshots/backup-heos_v01.pptx`.

The number 013 is shared with `task013-fit-constraints-slides`, which another session created the same morning.

## The solver, and two corrections to the first idea

Given $T_l$, $p$ and $T_\infty$; unknown $T_v$, $J_m$, $J_q^L$. Three equations: the two rows of the interfacial matrix and $J_q^L=J_m(h_\infty-h_l)$. In the far-field convention they reduce to one equation for $T_v$: $X_q/R_{q\mu}^{int}=X_\mu^\infty/R_{\mu\mu}^{int}$. With $T_b$ known at $x_b$ instead, $T_\infty$ is a fourth unknown and the exponential vapor profile the fourth equation.

1. **$T_l=110$ K is not the saturation temperature at $p$ in the driven cases.** $T_l$ fixes $p_{sat}(T_l)$; with net condensation $p$ is higher. MD: $T_l$ within 1 K of 110 K in the thermally non-equilibrium cases (Chapter 4), while the bulk pressure rises from about 1 MPa at equilibrium to between 1.4 and 1.5 MPa at 18 nW (read from Fig. `fig:pressure_profiles_all_cases`). So $T_l$ and $p$ are two inputs.
2. **The interfacial matrix must be an input.** $r_{qq}$ contains $J_q$; computed from the solver's own profile, the thermal row is an identity and $J_m$ is not determined. Beyond $x_v$, Fourier's law gives $r_{qq}=1/(\lambda T^2)$, so that part follows from properties.

New here, not in the dissertation: the assembled algorithm, the count of unknowns and equations, the one-equation form, the split of $R(x_f)$ with $1/(\lambda T^2)$ from $x_v$ on (Chapter 4 states the far-field value $1/(\lambda T_\infty^2)$), and correction 2. The slides are titled "Proposed solver" and the notes say it is a proposal without results.

## Where each claim comes from

| On the slide or in its notes | Source |
| --- | --- |
| $a=a^0+a^r$, and all other properties by differentiation | Standard; Hitz et al. 2021, Eqs. 10–16: "EOS in the form of Eq. (10) yield all other thermodynamic quantities, such as pressure or internal energy, via differentiation only" |
| Real argon: $c_p$ 0.4–3.1 % above $c_p^{\mathrm{MD}}$, $\lambda$ 5.4–13.3 % above $\lambda^{\mathrm{LJ}}$, $\ell^{\mathrm{HEOS}}$ within 10 % of $\ell$; comparison only; evaluated over 60–300 Å | Chapter 4, text around Fig. `fig:transport_pins`; Appendix A, Vapor Heat Capacity and Vapor Thermal Conductivity |
| Undefined near equilibrium | Chapter 4: "This reference is undefined in the near-equilibrium cases, whose vapor states lie in the two-phase region of real argon" |
| $X_q$, $X_\mu^L$, the matrix and its inverse | Chapter 4, Eqs. `eq:intro_thermal_force`, `eq:intro_chemical_force`, `eq:intro_onsager_matrix`, `eq:intro_onsager_matrix_inverse` |
| Both forces are needed for the fluxes; in reverse, an EOS of the simulated fluid gives $T_l$ and $T_u$ | Chapter 4, Force–Flux Consistency |
| Solver with an equation of state consistent with the simulated fluid | Chapter 5, Future Research |
| 3σ cut-off; $\rho_v^{\mathrm{sat}}=49.44$ kg/m³ at 110 K | Chapter 2 |
| Slide 1: reduced form, 41 terms, four Gaussian | Standard (Bell et al. 2014); formulas checked against CoolProp, terms counted in its argon file of Tegeler et al. 1999 |
| $c_p^{\mathrm{HEOS}}$ equation | Appendix A, Eq. `eq:si_cp_heos` |
| Vapor energy balance, $J_q^\infty=0$, $X_q=R_{q\mu}J_m$ and $X_\mu^\infty=R_{\mu\mu}J_m$ | Chapter 4, Eq. `eq:theory_far_field_energy_balance` and Far-Field Heat-Flux Convention |
| Change of convention with $D=h_\infty-h_l$ | Appendix A, Eq. `eq:si_liquid_reference_transformation`, inverted |
| Exponential vapor profile and $\ell$; LEB parameters | Appendix A, Constraints on the Vapor Profiles; Chapter 4, LEB model |
| Lennard-Jones HEOS and Onsager matrix in a sharp-interface solver | Jöns & Munz 2023, Appl. Math. Comput. 440, 127624 (arXiv 2207.02067): PeTS EOS of Heier et al., Onsager coefficients from kinetic theory (Cipolla et al.) with a condensation coefficient; "a good agreement between sharp-interface method and molecular dynamics data was achieved"; "Remaining differences in the vapor temperature near the interface can be attributed to an imperfect model of the Onsager coefficients" |
| HEOS of the full Lennard-Jones fluid; of the fluid cut and shifted at 2.5σ | Thol et al. 2016, J. Phys. Chem. Ref. Data 45, 023101 (abstract read); Heier et al. 2018, Mol. Phys. 116, 2083 (title) |
| Cost; tabulation | Föll et al. 2019, Shock Waves 29, 769 (abstract): "limited due to their expensive evaluation. Tabulation methods help to overcome this limitation" |
| IAPWS-95 describes real water | Wagner & Pruß 2002, J. Phys. Chem. Ref. Data 31, 387 (title) |

None of the solver or Lennard-Jones EOS papers is in the Literature library. The two arXiv papers were read as author versions.

## Separate slide: the conductivity from Chapman–Enskog theory

`backup-chapman-enskog.pptx`, one slide in its own file (author's request, 2026-12-02): the part that an HEOS does not give. Deck script `deck/decks/backup_chapman_enskog.py`; figure `plot_chapman_enskog.py` → `figures/chapman_enskog.{pdf,png}`, copied to `deck/assets/figures/bk_chapman_enskog.pdf`.

- Formula, inputs, reduced density range, values and the 5.4–13.3 %: Appendix A, Vapor Thermal Conductivity (Eq. `eq:si_lambda_lj`, Table `tab:si_k_routes`).
- Collision integral: the coefficients are those of the code behind the dissertation (`omega22` in test-04 `task42-k-md-vs-heos-vs-lj/k_routes.py`, Neufeld et al. 1972). The slide leaves out the sine term, which changes $\Omega$ by at most 0.06 % here; the calculation includes it.
- The points are at the mean temperature of the 60–300 Å bins; the script recomputes all seven $\lambda^{\mathrm{LJ}}$ values from the bin temperatures and they equal the table.
- Not in the dissertation: the hard-sphere curve, the range of $\Omega$ (1.66 to 1.22), the split of the prefactor (textbook kinetic theory) and the 150 K example in the notes.

## Files

- `deck/decks/backup_heos.py` — the deck script; `make DECK=backup_heos` in `deck/`.
- `plot_heos_schematics.py` — the three schematics in `figures/heos_*.{pdf,png}`, copied to `deck/assets/figures/sch_heos_*.pdf`. No data, no numbers on the axes. The isotherms are van der Waals curves; the profile is the LEB with a shortened $\ell$.
- `check_solver_algebra.py` — checks the equations on the slides; prints only.
- `backup-heos.pptx` (42 MB, git-ignored), `backup-heos.pdf` (LibreOffice render), `figures/slide-0N.png` — the build of 2026-12-02.

Run both scripts with `/projects/abeskok/SMUNano/ataersoy_storage/aersoy/AliLAB/.venv/bin/python -I`.

## Checks (2026-12-02)

- `check_solver_algebra.py`: the HEOS formulas equal CoolProp's argon values; the change of convention reproduces the Appendix A tables to 0.03 %; the solver returns the fluxes of a manufactured state, with $T_\infty$ given and with $T_b$ given; $\int_{x_v}^{x_f}dx/(\lambda T^2)$ is within 0.7 % of the tabulated vapor part of $R_{qq}(x_f)$ at 12–18 nW.
- `make check`: 0 errors. The warnings are content laid over its tinted card and tight equation heights. All six slides were reviewed in the render.
- Not checkable here: the native equations and the line breaks in PowerPoint.

## Status

Built and checked. Waiting for the author's review in PowerPoint and insertion into the deck.
