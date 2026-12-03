# Defense deck outline

The specification for the defense deck script (`deck/decks/<name>.py`). Agreed with the author on 2026-11-30. It is built from the dissertation (`PhD/Ata-PhD-Dissertation`), the literature library and an independent fact check of every number against the dissertation source. No slides have been built from it yet.

## Rules

- **Size.** 45 main slides (ceiling 50), about 1 minute per slide, a talk of about 47.5 minutes within the planned 45–50. Backup slides come after slide 45. Supplementary slides (the water work from ITherm 2025) are deferred until the main deck is final.
- **Time split.** Study 2 gets more time than Study 1: about 18 minutes against 10.5.
- **Derivations.** Chapter 3's kinetic-theory derivation is shown on slides 15–16, and Chapter 4's derivations on slides 27–30.
- **Limitations.** The Limitations slide keeps the dissertation's stated limits. Imposed Onsager reciprocity and the per-heating-rate linear closure are answered from backup, not shown in the main talk.
- **Study 2's claim.** It uses the dissertation's wording: "no assumed accommodation coefficient" and "internal force–flux consistency of the model". Prediction at new conditions belongs to Future Research (the continuum solver).
- **Numbers.** Every number comes from the dissertation unchanged, including its units. Slide text claims no more than the dissertation says, including what it says about cited works.
- **Literature beyond the dissertation.** Facts quoted from the cited papers themselves (checked against their `paper.md` in the library) go only in speaker notes or Q&A backup slides, marked as that paper's own statement.
- **On-slide citations.** First author, year and journal, with no title: "Chen, 2024, IJHMT" for one author, "Marek & Straub, 2001, IJHMT" for two, "Ozsipahi et al., 2021, J. Phys. Chem. Lett." for three or more. Paper 2 is "Ersoy et al., under review, Phys. Fluids". Full entries are listed under References below.
- **Out of scope.** "What changed since the proposal" is not part of this deck for now.

Figure paths: `figures/…` means `Ata-PhD-Dissertation/figures/`. `Literature/…` means `aersoy/Literature/`. Copy each figure into `deck/assets/figures/` before use, as `AGENTS.md` requires.

## Time budget

| Part | Slides | Minutes |
|---|---|---|
| Opening | 1–2 | 1.5 |
| Background and motivation (Ch. 1) | 3–10 | 8.5 |
| Simulation methodology (Ch. 2) | 11–13 | 4 |
| Study 1: kinetic theory (Ch. 3) | 14–24 | 10.5 |
| Study 2: coupled resistivities (Ch. 4) | 25–40 | 18 |
| Closing (Ch. 5) | 41–45 | 5 |
| Total | 45 | about 47.5 |

## Opening

| # | Title | Content | Visual |
|---|---|---|---|
| 1 | Molecular Heat and Mass Transport at Condensing Liquid–Vapor Interfaces | Name, defense date, committee | Title layout, drafted in `decks/test_run.py` |
| 2 | Two questions, one steady condensing system | Q1: how well do the HK and HKS relations describe interfacial mass transport when the evaporating, condensing and reflected fluxes are measured directly? Q2: how are the coupled heat and mass resistances distributed between the diffuse interface and the adjacent vapor, and which boundary conditions follow for continuum models? The five parts of the talk | `test_run.py` drafts of "Two questions" and "Outline", merged |

## Part 1: Background and motivation (Chapter 1; rubric item 1)

| # | Title | Content | Visual | Citations |
|---|---|---|---|---|
| 3 | Interfacial phase change in heat-transfer technology | Thermal management, refrigeration, desalination, solar-thermal conversion. Interfacial transport matters more as devices shrink to the micro- and nanoscale. Vapor that arrives hotter than the liquid it condenses on, so sensible and latent heat cross with the condensing mass | ASTFE 2026 slide 2 or MNHMT 2024 slide 2 (has a video) | Mudawar, 2001, IEEE Trans. Compon. Packag. Technol.; Celata et al., 1987, IJHMT; Sparrow & Eckert, 1961, AIChE J. |
| 4 | Continuum models need interfacial closures | A continuum model treats the interface as a surface of zero thickness in local equilibrium and needs boundary conditions relating the interfacial mass and energy fluxes to the states of the adjacent phases. MD resolves a diffuse layer of finite thickness | `figures/LiquidVaporSchematic_Akkus.png`; `Literature/interfacial-resistivities/stierle-2020-on-the-selection-of-boundary-conditions-for-droplet-evaporation/figures/fig-05.jpg` (jump projected onto a sharp interface) | Stierle et al., 2020, IJHMT; Chandra et al., 2021, Int. J. Multiphase Flow |
| 5 | Kinetic theory closes the mass flux, not the heat flux | HK gives the flux from the equilibrium distribution; Schrage adds the drift velocity. Both introduce evaporation and condensation coefficients. Neither closes the heat flux | Two short flux forms; title and layout drafted in `test_run.py` | Hertz, 1882, Ann. Phys.; Knudsen, 1950; Schrage, 1953 |
| 6 | Accommodation coefficients are the weak link | Cannot be measured directly, so they are often fitted. Discrepancies in both their definition and their reported values. Reported values span orders of magnitude across methods and conditions. Not a material constant: they depend on impact energy and local state. Often taken as equal, but NEMD shows the two become unequal away from equilibrium | `Literature/kinetic-theory/marek-2001-analysis-of-the-evaporation-coefficient-and-the-condensation/figures/fig-03.jpg` (water evaporation coefficient vs. pressure) | Marek & Straub, 2001, IJHMT; Persad & Ward, 2016, Chem. Rev.; Meland et al., 2004, Phys. Fluids; Zhou & Li, 2022, AIP Adv. |
| 7 | Temperature jumps call for a heat closure | Interfacial temperature discontinuities are recognized, and measured jumps vary by nearly two orders of magnitude. The HK and HKS relations close only the mass flux. Chen's kinetic analyses show coupled heat and mass conditions are required, but they rely on prescribed coefficients. Notes only: Bedeaux & Kjelstrup 1999 report kinetic-theory transfer coefficients 30–100 times the experimental ones, with the liquid colder than the vapor | `Literature/kinetic-theory/chen-2024-interfacial-cooling-and-heating-temperature-discontinuity/figures/fig-09.jpg` or `Literature/kinetic-theory/chen-2022-on-the-molecular-picture-and-interfacial-temperature-discontinuity/figures/fig-03-b.jpg` | Chen, 2024, IJHMT; Chen, 2022, IJHMT |
| 8 | Irreversible thermodynamics: forces and resistances | During net phase change the phases differ in $T$ and $\mu$. In LIT these differences enter the forces conjugate to $J_q$ and $J_m$. The resistivity matrix relates forces to fluxes, and its off-diagonal entries couple heat and mass. A closure consistent with the second law | Simple matrix equation (LaTeX picture) | Bedeaux & Kjelstrup, 1999, Physica A; Kjelstrup & Bedeaux, 2008 |
| 9 | Resistivities from MD and the integration domain | Local equilibrium under gradients of order 0.1 K/nm (Røsjorde 2000). The full matrix including coupling, from heat exchange plus particle relocation (Røsjorde 2001). Onsager reciprocity tested (Xu 2006). Integral relations verified (Johannessen 2006; Ge 2007; Glavatskiy 2010). Two limiting scenarios, each with one flux set to zero (Homes 2024, 2025). Integrated values depend on the domain (Stierle 2020). Gap: local resistivities resolved across the interface and into the adjacent vapor | `Literature/interfacial-resistivities/stierle-2020-…/figures/fig-03.jpg` (local resistivity, diffuse $R$ vs. sharp $\bar R$) | Røsjorde et al., 2000 and 2001, J. Colloid Interface Sci.; Xu et al., 2006, J. Colloid Interface Sci.; Johannessen & Bedeaux, 2006, Physica A; Ge et al., 2007, Phys. Rev. E; Glavatskiy & Bedeaux, 2010, J. Chem. Phys.; Homes & Vrabec, 2024, Phys. Fluids; Homes et al., 2025, IJHMT; Stierle et al., 2020, IJHMT |
| 10 | Objectives and contributions | Q1 and Q2 in the first person. Contributions: (1) atom tracking decomposes steady net condensation into evaporation, condensation and reflection and gives both coefficients without fitting; (2) the local thermal-resistivity peak of a condensing interface reconstructed as a continuous profile from NEMD fields, kept with Chapter 4's "to our knowledge, this is the first" wording; (3) resistance matrices for continuum models that resolve the adjacent vapor and for models that omit it. Chapter map | New | — |

## Part 2: Simulation methodology (Chapter 2)

| # | Title | Content | Visual | Citations |
|---|---|---|---|---|
| 11 | A phase-change-driven nanopump | Heating and cooling of wall sections drive continuous evaporation and condensation. A flat condensing interface forms away from the walls. Equilibrium case vs. 15 nW | `figures/p2_system_snapshot.pdf`; optional MD video from the proposal deck (to be chosen); `Literature/group-nanochannel-md/akkus-2019-molecular-diffusion-replaces-capillary-pumping-in-phase-change-driven/figures/fig-01.jpg` | Akkus & Beskok, 2019, Microfluid. Nanofluid. |
| 12 | Domain, potentials, procedure and cases | Domain $1258.4\times92.1\times39.2$ Å, periodic boundaries; $H=7.84$ nm, $L=31.4$ nm, $L_h=L_c=7.86$ nm. Pt by EAM (12,800 atoms); 26,082 Ar atoms; LJ 12-6, $r_c=3\sigma$; $\varepsilon_{Ar-Pt}=0.0279$ eV, a hydrophilic wall. Timeline: NVT 10 ns at 110 K, NVE 10 ns, NEMD 50 ns, 20 ns sampling (time step 5 fs, then 1 fs). Ten heating/cooling rates, 3–18 nW, plus the equilibrium case. Near-equilibrium $\le9$ nW (pinned meniscus) vs. thermally non-equilibrium $\ge12$ nW (receding meniscus, vapor temperature gradient). Which cases each chapter uses. Notes: 0.0279 eV is five times the Lorentz–Berthelot value of Ozsipahi et al. 2021 | New timeline and case strip | Ozsipahi et al., 2021, J. Phys. Chem. Lett. |
| 13 | Equilibrium state and interface boundaries | $\rho_v^{sat}=49.44\pm0.33$ kg/m³ at 110 K. $x_l$: absolute deviation above 15 kg/m³ (about 1.2 %) from the linear fit of the liquid density. $x_v=x_l+35$ Å, where the equilibrium vapor density departs from saturation by 1.2 % | `figures/density_profile_saturation.png`, `figures/boundary_detection_method_4.png` | — |

## Part 3: Study 1, kinetic theory of interfacial mass transport (Chapter 3)

| # | Title | Content | Visual | Citations |
|---|---|---|---|---|
| 14 | Study 1: kinetic theory of interfacial mass transport | Divider with Q1 | — | — |
| 15 | Flux terms at the vapor boundary | Derivation: the Maxwellian distribution at $x_v$, split into incident ($v_x<0$) and outgoing ($v_x>0$) fluxes, giving $J_{out}$ and $J_{inc}$, then the net flux with $\alpha_e$ and $\alpha_c$ | Equations; `figures/LiquidVaporSchematic_Akkus.png` | Hertz, 1882; Knudsen, 1950 |
| 16 | Schrage's drift correction | Drift-shifted distribution, $J_{inc}^{HKS}$ with $\Gamma(a)$, the normalized drift velocity, the HKS net flux | Equations | Schrage, 1953 |
| 17 | Atom tracking: evaporation, condensation, reflection | Each atom is followed between $x_l$ and $x_v$ and classified by the boundaries it crosses. $\tilde\alpha_c=\tilde J_{con}/\tilde J_{inc}$ and $\tilde\alpha_e=\tilde J_{eva}/\tilde J_{out}$. The 15 nW event counts stay off this slide until reconciled (check 2) | `figures/MicroscopicMotion.png` | — |
| 18 | From molecular events to flow rates | Net flow decomposed into evaporation and condensation components. The sampling duration exceeds $t_{0.99}$ | `figures/MacroscopicSchematic3.png` (with `figures/Results_probabilisticPositionofAtoms_v3.png` if it fits) | — |
| 19 | Heat paths and the thermal circuit | Irving–Kirkwood $\mathbf{J}_e$. About 30 % of the heat goes through the bulk vapor and 70 % through the bulk liquid. Only the vapor path crosses the condensing interface | `figures/Results_ChannelTemperatureField_heatTransfer.png`, `figures/Results_QinterfaceQchannel_PLUS_ThermalCircuit.png` | Kirkwood, 1946, J. Chem. Phys. |
| 20 | The temperature jump grows with heating rate | $\Delta T$: 4.4 K at 3 nW, 7.0 K at 9 nW, 14.7 K at 12 nW, 22.6 K at 15 nW, 34.1 K at 18 nW. $G_{th}$ peaks at 10.86 MW/m²K at 9 nW and falls to 4.71 MW/m²K at 18 nW, after the meniscus recedes. Energy-based interface positions align with the onset of the jump (Chapter 3 Conclusions wording) | `figures/Fig3_1.png` plus a trimmed thermal-performance table (NEMD rows only, check 1) | Ozsipahi et al., 2021 |
| 21 | Meniscus regimes and the mass-flow plateau | Meniscus pinned at 3–9 nW and receding at 12–18 nW; the net mass flow rate plateaus | `figures/massflowrate_and_evaporating_menisci_regimes.png` | Ozsipahi et al., 2022, Int. Commun. Heat Mass Transf. |
| 22 | Velocity distributions at the phase boundaries | The measured velocity distributions that the HK and HKS relations are tested against | `figures/Fig5_ValidationOfSchrage.png` | — |
| 23 | HKS captures the condensation flux; HK deviates | HKS describes the condensing flux accurately. HK deviates under non-equilibrium conditions but stays reasonably close in the cases nearer equilibrium. Both describe the evaporation flux, with slight mismatches. $v_R$ from $-0.1$ to $-19.4$ m/s; $\Gamma(a)$ from 1.00 to 1.15 | New chart from the kinetic-theory vs. atom-tracking flow-rate table, numbers unchanged (check 4) | — |
| 24 | Evaporation and condensation coefficients differ | Both approximately 0.47 at equilibrium. $\tilde\alpha_c$ ranges 0.47–0.55; $\tilde\alpha_e$ ranges 0.35–0.47 and is consistently lower. A single coefficient gives values above 1 from HK (non-physical) and 0.70–0.75 from HKS | `figures/Results_AccommodationCoefficients_5th.png` | Zhou & Li, 2022, AIP Adv. |

## Part 4: Study 2, coupled heat and mass resistivities (Chapter 4)

| # | Title | Content | Visual | Citations |
|---|---|---|---|---|
| 25 | Study 2: coupled heat and mass resistivities | Bridge from Study 1: HKS closes the mass flux with two coefficients that differ away from equilibrium, while the jump grows and no heat condition exists. Then Q2 | — | — |
| 26 | The interface and its adjacent vapor region | $T_\infty>T_l$: the incoming vapor cools by conduction in the conductive vapor transport region. Boundaries $x_l$, $x_v$, $x_f$. A continuum model replaces $[x_l,x_u]$ by a boundary condition and resolves the region beyond $x_u$ | `figures/p2_interface_control_volume_xf.pdf` | — |
| 27 | Splitting the energy flux into heat and enthalpy | Derivation: $J_e=J_q(x)+J_m h(x)$; $J_q^L-J_q^V=J_m\Delta h_{vap}$; $J_q^L=J_m(h_\infty-h_l)$ | Equations | Stefan, 1891, Ann. Phys.; Schrage, 1953 |
| 28 | Entropy production defines the driving forces | Derivation: $\sigma=J_q\,\partial_x(1/T)\ge0$, integrated over the control volume; near-isobaric Gibbs–Duhem $\partial_x(\mu/T)=h\,\partial_x(1/T)$; $\dot\sigma^s=J_q^\alpha X_q+J_m X_\mu^\alpha$, with $X_q$ and $X_\mu^\alpha$ | Equations (pressure check in backup) | Kjelstrup & Bedeaux, 2008; Johannessen & Bedeaux, 2006 |
| 29 | The resistance matrix and heat-flux conventions | $[X_\mu^\alpha;X_q]=R\,[J_m;J_q^\alpha]$. Second-law conditions and reciprocity $R_{q\mu}=R_{\mu q}$, which leave three independent coefficients. Conventions $\alpha=L,V,\infty$: $R_{qq}$, $X_q$ and $\dot\sigma^s$ do not depend on $\alpha$. The inverse returns the fluxes | Equations | Glavatskiy & Bedeaux, 2010; Homes & Vrabec, 2024 |
| 30 | From local resistivities to resistances | $r_{qq}=J_q^{-1}\partial_x(1/T)$, $\sigma=r_{qq}J_q^2$, $r_{q\mu}=r_{qq}\Delta h_\alpha$, $r_{\mu\mu}=r_{qq}\Delta h_\alpha^2$, integrated to $x_u$. This needs $J_q(x)$ and $\partial_x(1/T)$ everywhere | Equations | Johannessen & Bedeaux, 2006; Glavatskiy & Bedeaux, 2010 |
| 31 | Why reconstruct the profiles: the LEB model | Smooth analytical profiles avoid differentiating noisy MD data. Linear liquid branch, exponential vapor branch, tanh switch. $\ell=\lambda/(\lvert J_m\rvert c_p)$, a ratio of two transport quantities rather than a fitted shape parameter. Constant vapor branch in the near-equilibrium cases | `figures/p2si_leb_parameter_schematic.pdf` | Chen, 2022; Plesset, 1952; Koffman et al., 1984 |
| 32 | Constraints from energy balance and transport data | Enthalpy and temperature are reconstructed as coupled fields, not independent fits, constrained by the energy balance, the measured caloric response and transport properties. $c_p^{MD}$ from the slope of vapor $T$ against $J_q$ with the measured $J_m$. $\lambda$ is the Chapman–Enskog value for the LJ model, not adjusted to the profiles; real argon is 5.4–13.3 % above it. One interface geometry for all cases, calibrated from free fits. Still fitted: the liquid branches and $a_V^h$ | `figures/p2_T_vs_Jq_all_nw_v2.pdf`, `figures/p2_transport_pins.pdf` | — |
| 33 | Reconstructed temperature, enthalpy and heat flux | MD bins against the LEB curves. In the thermally non-equilibrium cases $J_q$ still carries 13–39 % of $J_e$ at $x_v$ and decays as $J_m h$ takes over | `figures/p2_h_profiles_x300_v2.pdf`, `figures/p2_T_profiles_x300_v2.pdf`, `figures/p2_Jq_profiles_x200_nw9_nw15.pdf` | — |
| 34 | The temperature jump as a resistivity peak | A continuous $r_{qq}$ peak 24–27 Å beyond $x_l$, at the vapor edge of the interface, not a discontinuity. Notes: compare Stierle Fig. 3 | `figures/p2_local_rqq_nw12.pdf`, `…nw15.pdf`, `…nw18.pdf` | — |
| 35 | The resistivity peak lies in the Knudsen layer | $T_\perp\ne T_\parallel$; the anisotropy peaks 21–29 Å beyond $x_l$, close to the $r_{qq}$ peak. The Knudsen layer extends 1.0 to 2.4 mean free paths; $\ell$ is 4.0 to 8.0 mean free paths, so the conductive region's relaxation is a continuum transport scale | `figures/p2si_knudsen_anisotropy_profiles.pdf` | Sibold & Urbassek, 1993, Phys. Fluids A; Kalempa & Graur, 2024, Phys. Fluids |
| 36 | Where the thermal resistance accumulates | At 9 nW the interfacial peak holds nearly all of $R_{qq}$. At 15 nW, $r_{qq}$ approaches the constant Fourier value, so $R_{qq}$ has no finite limit. It is reported at $x_f$, where 99 % of the total thermal driving force has accumulated ($n_f$ = 3.51–3.82), and it depends on that threshold. $R_{qq}(x_f)$ is 6.4–12.1 times $R_{qq}^{int}$. The interface holds 8–16 % (thermally non-equilibrium cases, adopted boundaries) | `figures/p2_rqq_cumulative_xf_nw9_nw15.pdf` | — |
| 37 | Entropy production and converging resistances | $\sigma=r_{qq}J_q^2$: the vapor region holds a smaller fraction of the total entropy production than of $R_{qq}(x_f)$. The interface produces 79–96 % of the entropy. $n_\sigma=1.16\pm0.25$ against $n_f=3.64\pm0.11$; more than 99.98 % of the entropy production has accumulated by $x_f$. $R_{q\mu}$ and $R_{\mu\mu}$ converge | `figures/p2_rmumu_entropy_convergence_nw15.pdf`, `figures/p2_rqmu_convergence_nw12_15_18.pdf` | — |
| 38 | Driving forces and resistance matrices | Interfacial and total forces nearly coincide near equilibrium and separate beyond it. Extending the control volume raises the thermal driving force by a factor of 1.7–2.2. $R_{q\mu}^{tot}$ and $R_{\mu\mu}^{tot}$ exceed the interfacial values by factors of 1.7–2.2 and 1.04–1.27. Condensed resistance table at 3, 12, 15 and 18 nW | `figures/p2_Xq_vs_nW.pdf`, `figures/p2_Xmu_inf_vs_nW.pdf`, condensed resistance table | — |
| 39 | The interfacial matrix returns the measured fluxes | Internal force–flux consistency of the model. Inversion returns the measured $J_m$ and $J_q^L$, exactly in the thermally non-equilibrium cases and within 0.05 % near equilibrium. With $T_l$ supplied, the reverse reading returns $\Delta T^{int}$. In the thermally non-equilibrium cases the vapor contributes substantially to the overall $\Delta T$. No assumed accommodation coefficient | `figures/p2_fig01_flux_vs_qin_barsC.pdf`, `figures/p2_fig02_dT_vs_qin.pdf` | — |
| 40 | Two closures for two kinds of continuum model | The interfacial matrix at $x_v$ serves a model that resolves the conductive vapor region. The matrix at $x_f$ serves a model that includes that region in an effective boundary condition | Slide 26's schematic, annotated | — |

## Part 5: Closing (Chapter 5; rubric items 3 and 4)

| # | Title | Content |
|---|---|---|
| 41 | Summary: answers to the two questions | Two columns, Study 1 and Study 2, in the wording of Chapter 5 |
| 42 | Limitations and open questions | Steady, planar, near-isobaric argon condensation; affine-caloric vapor far field; results tied to the adopted interface boundaries. Curved interfaces, other fluids and stronger departures from equilibrium require separate assessment |
| 43 | Future research | Polyatomic fluids and water: the evaporation and condensation coefficients, and how the resistance is shared between the interface and the vapor. Resistance matrices as boundary conditions in a continuum solver with an equation of state consistent with the simulated fluid, compared with MD at conditions not used to obtain them, for argon and water |
| 44 | Publications and presentations | Ersoy et al., 2026, IJHMT 254, 127558 (Ch. 3); Ersoy et al., under review, Phys. Fluids (Ch. 4). Talks: ASME 2024, ICHMT 2024, MNHMT 2024, ITherm 2025, ASTFE 2026; poster: GRC 2025. The list comes from `catalog.yaml` at the repository root; the author confirms it against the CV |
| 45 | Acknowledgments | Prof. Beskok; the committee (Ajaev, Dogru, Karbasian, Willis); family (the author decides whether to name the other person thanked in the dissertation's acknowledgments); NSF Grant No. CBET 2042239; high-performance computing facilities of the Center of Scientific Computation at SMU. Ends with "Thank you – questions" |

## Backup slides (after slide 45)

Q&A slides, ordered by the committee question each one answers. Literature values are marked as the cited paper's own statement.

- **Q1, "why 0.47?"** Definitions and values side by side: Røsjorde 2001, about 0.82; Zhakhovsky 2019, both coefficients close to 1 from fitting the Boltzmann equation to MD; Chen 2022, $\alpha$ fitted close to 1; Zhou & Li 2022, the two coefficients counted separately. The counting-versus-fitting explanation goes in the notes.
- **Q2, coefficients above 1.** Our coefficients are fractions of counted events and so are bounded by construction. Persad & Ward's statistical-rate-theory coefficients are "not bounded by unity" (notes).
- **Q3, size of the scatter.** Marek & Straub Fig. 4 (condensation coefficient, `…/marek-2001-…/figures/fig-04.jpg`). Their text says "more than two decades"; Persad & Ward say 3 orders; their Fig. 3 spans about $2\times10^{-4}$ to 1 (check 5).
- **Q4, Onsager reciprocity.** Imposed from theory: Chapter 4's reciprocity condition leaves three independent coefficients. Literature: Xu 2006 tested it by NEMD; Homes & Vrabec 2024 say it "cannot be fully confirmed, but also not refuted"; Røsjorde 2001 did not verify it.
- **Q5, linearity.** One linear closure per heating rate, and the coefficients change with heating rate. $R_{\mu\mu}^{int}$ is $2.7916\times10^{-2}$ at 3 nW and $20.3535\times10^{-2}$ at 18 nW, with its minimum, $2.6744\times10^{-2}$, at 9 nW. Literature: Struchtrup & Öttinger 2023 (resistivities depend on the fluxes; library only, not in the dissertation); Homes & Vrabec 2024 (they depend only on the interface temperature).
- **Q6, boundary choice.** Appendix A.8 regularization: the near-equilibrium $r_{qq}$ is set to zero from its first sign change, at 35–42 Å. The checkpoint table at the 300 Å sampling limit. The interface's entropy share ranges from 63.9 to 97.6 % across the interface-boundary and reconstruction-closure variants.
- **Q7, which temperature.** The kinetic-temperature components and anisotropy definitions (Chapter 4, Knudsen section), the Knudsen-length table, `figures/p2si_knudsen_lengths_in_mfp_sat.pdf`. Notes: Kalempa & Graur's linearized jump coefficients against large jumps.
- **Methods.**
  - Full HK/HKS derivation (proposal slides 42–44).
  - The $t_{0.99}$ figure; the 15 nW event counts, once reconciled (check 2); measured vs. calculated flow rates (Lagrangian table); the full flow-rate table.
  - Uncertainty analysis (Appendix A.11).
  - Steady state and energy balance (`figures/p2si_wall_temperatures.pdf`, `figures/p2si_heat_flux_vapor_liquid.png`, `figures/SI_temperatureProfile.png`).
  - Pressure profiles supporting the near-isobaric assumption (`figures/p2si_pressure_profiles_boundaries.pdf`).
  - LEB parameters and constraints (`figures/p2si_x0_vs_nW.pdf`, `figures/p2si_w_vs_nW.pdf`, `figures/p2si_leb_parameter_schematic_neareq.pdf`, the constraints table).
  - $c_p$ and $\lambda$ routes; reconstruction RMSE; standard errors.
  - Heat-flux convention transformation table.
  - Normalized accumulation distances (`figures/p2_normalized_length_comparison.pdf`).
  - Zhou & Li Fig. 21 (`Literature/md-phase-change/zhou-2022-molecular-dynamics-simulation-of-kinetic-boundary-conditions/figures/fig-21.jpg`), for comparison with slide 24.

## Checks for the author before the defense

These are inconsistencies inside the dissertation (the Paper 1 chapter and the Introduction) that the planned slides could expose. They are open with the author and not fixed here. Paper 1's published numbers are not changed (dissertation `AGENTS.md`). None of them is listed in the dissertation's `REVIEW_NOTES.md`.

1. **Equilibrium temperature jump.** The thermal-performance table gives $\Delta T=1.0\pm0.03$ K for the equilibrium case, but the text (`src/molecular-transport.tex`, line 311) says "the EMD case does not exhibit any temperature jump". Slide 20 shows the NEMD rows only; prepare an answer.
2. **Event counts vs. flow rates.** At 15 nW, the counts of 28,640 condensation and 16,717 evaporation events divided by 20 ns give 1432 and 836 Ar/ns. The Lagrangian table gives $\tilde J_{con}=1241.5$ and $\tilde J_{eva}=648.9$ Ar/ns. The net flows agree (596 vs. 592.6). Find the reason (counting window or definition) before the counts go on any slide.
3. **Equilibrium coefficient.** The table's equilibrium ratios give $774.2/1602.3=0.483$, but the text says "approximately 0.47". The slides keep the text's 0.47.
4. **What the slide 23 chart will show.** At 3 nW, HK is closer to the measured incident flux than HKS ($-1.5$ % vs. $+4.2$ %). $J_{out}^{HKS}$ is 9.5 % below the measured outgoing flux at 9 nW, which the text calls accurate "with slight mismatches". Prepare answers.
5. **"Four orders of magnitude".** The Introduction cites Marek & Straub for water coefficients that "span four orders of magnitude". Their text says "more than two decades", though their Fig. 3 spans about $2\times10^{-4}$ to 1.

## References

Short on-slide forms and full entries. All are in the dissertation's `references.bib` except Struchtrup & Öttinger 2023 (backup only).

| Short form | Full entry |
|---|---|
| Akkus & Beskok, 2019 | Microfluid. Nanofluid. 23 (2019) |
| Bedeaux & Kjelstrup, 1999 | Physica A 270, 413–426 (1999) |
| Celata et al., 1987 | Int. J. Heat Mass Transf. 30, 449–458 (1987) |
| Chandra et al., 2021 | Int. J. Multiphase Flow 137, 103508 (2021) |
| Chen, 2022 | Int. J. Heat Mass Transf. 191, 122845 (2022) |
| Chen, 2024 | Int. J. Heat Mass Transf. 218, 124762 (2024) |
| Ersoy et al., 2026 | Int. J. Heat Mass Transf. 254, 127558 (2026) |
| Ersoy et al., under review | Phys. Fluids (Chapter 4 manuscript) |
| Ge et al., 2007 | Phys. Rev. E 75, 061604 (2007) |
| Glavatskiy & Bedeaux, 2010 | J. Chem. Phys. 133, 144709 (2010) |
| Hertz, 1882 | Ann. Phys. 253, 177–193 (1882) |
| Homes & Vrabec, 2024 | Phys. Fluids 36, 022122 (2024) |
| Homes et al., 2025 | Int. J. Heat Mass Transf. 239, 126828 (2025) |
| Johannessen & Bedeaux, 2006 | Physica A 370, 258–274 (2006) |
| Kalempa & Graur, 2024 | Phys. Fluids 36, 083622 (2024) |
| Kirkwood, 1946 | J. Chem. Phys. 14, 180–201 (1946) |
| Kjelstrup & Bedeaux, 2008 | Non-Equilibrium Thermodynamics of Heterogeneous Systems, World Scientific (2008) |
| Knudsen, 1950 | The Kinetic Theory of Gases, Methuen (1950) |
| Koffman et al., 1984 | Phys. Fluids 27, 876–880 (1984) |
| Marek & Straub, 2001 | Int. J. Heat Mass Transf. 44, 39–53 (2001) |
| Meland et al., 2004 | Phys. Fluids 16, 223–243 (2004) |
| Mudawar, 2001 | IEEE Trans. Compon. Packag. Technol. 24, 122–141 (2001) |
| Ozsipahi et al., 2021 | J. Phys. Chem. Lett. 12, 8397–8403 (2021) |
| Ozsipahi et al., 2022 | Int. Commun. Heat Mass Transf. 136, 106166 (2022) |
| Persad & Ward, 2016 | Chem. Rev. 116, 7727–7767 (2016) |
| Plesset, 1952 | J. Chem. Phys. 20, 790–793 (1952) |
| Røsjorde et al., 2000 | J. Colloid Interface Sci. 232, 178–185 (2000) |
| Røsjorde et al., 2001 | J. Colloid Interface Sci. 240, 355–364 (2001) |
| Schrage, 1953 | A Theoretical Study of Interphase Mass Transfer, Columbia University Press (1953) |
| Sibold & Urbassek, 1993 | Phys. Fluids A 5, 243–256 (1993) |
| Sparrow & Eckert, 1961 | AIChE J. 7, 473–477 (1961) |
| Stefan, 1891 | Ann. Phys. 278, 269–286 (1891) |
| Stierle et al., 2020 | Int. J. Heat Mass Transf. 151, 119450 (2020) |
| Struchtrup & Öttinger, 2023 | Phys. Rev. E 108, 064801 (2023), library only |
| Xu et al., 2006 | J. Colloid Interface Sci. 299, 452–463 (2006) |
| Zhakhovsky et al., 2019 | Proc. Natl. Acad. Sci. USA 116, 18209–18217 (2019) |
| Zhou & Li, 2022 | AIP Adv. 12, 055010 (2022) |
