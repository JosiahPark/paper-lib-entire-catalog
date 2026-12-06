# Bifurcation

Area `PaperLib.Dynamics.Bifurcation` of DeepMind's PaperLib: 16 modules, 453 public theorems, 125 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Core/FoldTranscriticalPitchfork` | 24 | Local One-Dimensional Bifurcations: Saddle-Node, Transcritical, Pitchfork, and Period-Doubling |
| `LienardDulacHopf/BendixsonDulacAnnulus` | 12 | Weighted Bendixson–Dulac Divergence Criteria on Jordan-Filled Domains and Planar Annuli |
| `LienardDulacHopf/LienardEnergyFlow` | 51 | Planar Liénard Vector Fields, Filippov Energy, Global Forward Flow, and Poincaré Return Map |
| `LienardDulacHopf/LienardLimitCycle` | 3 | Liénard–Filippov Limit-Cycle Existence, Uniqueness, and Global Orbital Attraction |
| `LienardDulacHopf/LienardPoincareBounds` | 7 | Poincaré Half-Return Monotonicity and Energy-Decrement Bounds for Liénard Systems |
| `LienardDulacHopf/PlanarHopfLyapunov` | 18 | Planar Hopf First Lyapunov Coefficient and Normal-Form Limit Cycle Theory |
| `NeimarkSacker/InvariantCircle` | 35 | Invariant Closed Curves and the Polar Graph Transform |
| `NeimarkSacker/NormalForm` | 61 | Complex Cubic Normal Form and First Lyapunov Coefficient for Neimark–Sacker Bifurcation |
| `NeimarkSacker/PolarNormalForm` | 8 | Polar Modulus and Phase-Ratio Asymptotics of the Truncated Cubic Normal Form |
| `NeimarkSacker/Stability` | 36 | Planar Nonhyperbolic Stability Criteria and Discrete LaSalle Invariance |
| `Planar/GraphTransform` | 49 | Invariant Circle Persistence via the Graph Transform |
| `Planar/NeimarkSacker` | 12 | Planar Neimark–Sacker Invariant Circle Bifurcation |
| `Planar/NormalForm` | 62 | First Lyapunov Coefficient and Planar Normal Form Reduction |
| `Planar/NormalFormConjugacy` | 6 | Quantitative Local Normal-Form Conjugacy and Circle Pushforward |
| `Planar/PolarRescaling` | 8 | Polar Rescaling in Cubic Normal-Form Coordinates |
| `Planar/QuadraticRoots` | 61 | Jury–Cheng Quadratic Root Classification and Planar Discrete Linear Stability |

### Local One-Dimensional Bifurcations: Saddle-Node, Transcritical, Pitchfork, and Period-Doubling

`PaperLib.Dynamics.Bifurcation.Core.FoldTranscriticalPitchfork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/Core/FoldTranscriticalPitchfork.lean) · 24 public theorems · 4 definitions · 1,483 lines

This module develops the classical codimension-one local bifurcation theory for smooth one-parameter families of scalar vector fields `f : ℝ × ℝ → ℝ` (with state `x` first and parameter `μ` second) and scalar discrete maps `g : ℝ × ℝ → ℝ`, including persistence of hyperbolic equilibria, saddle-node (fold), transcritical (exchange of stability), `ℤ₂`-symmetric pitchfork (supercritical and subcritical), and period-doubling (flip) bifurcations, together with concrete non-vacuity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsHyperbolicEquilibrium`, `IsLinearlyStable`, `IsLinearlyUnstable`, `schwarzianNondegCoeff`, `isHyperbolicEquilibrium_def`, `isHyperbolicEquilibrium_iff`, `isLinearlyStable_def`, `isLinearlyStable_iff`, `isLinearlyUnstable_def`, `isLinearlyUnstable_iff`, `schwarzianNondegCoeff_def`, `schwarzianNondegCoeff_apply`, `IsLinearlyStable.isHyperbolicEquilibrium`, `IsLinearlyUnstable.isHyperbolicEquilibrium`, `isHyperbolicEquilibrium_iff_stable_or_unstable`, `not_isLinearlyStable_and_unstable`, `implicitFunction_nonhyperbolic_persistence`, `not_isBifurcationPointAlong_of_hyperbolic`, `saddleNode_bifurcation_branches`, `transcritical_stabilityExchange_branches`, `pitchfork_symmetryBreaking_branches`, `periodDoubling_flip_branches`, `witness_hyperbolic_persistence`, `witness_saddleNode_cubic`, `witness_transcritical_quadratic`, `witness_pitchfork_supercritical`, `witness_pitchfork_subcritical`, `witness_logistic_periodDoubling`

**Literature-linked results**

- *theorem, exact match* — Proves hyperbolic equilibrium persistence and local branch theorems for saddle-node (fold), transcritical, and pitchfork bifurcations. (20 declarations; Kuznetsov 2004; Guckenheimer & Holmes 1983; Crandall & Rabinowitz 1971)
- *theorem, exact match* — Proves the period-doubling (flip) bifurcation theorem, Schwarzian cubic nondegeneracy properties, and the logistic-map witness. (4 declarations; Kuznetsov 2004; Guckenheimer & Holmes 1983)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*


### Weighted Bendixson–Dulac Divergence Criteria on Jordan-Filled Domains and Planar Annuli

`PaperLib.Dynamics.Bifurcation.LienardDulacHopf.BendixsonDulacAnnulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/LienardDulacHopf/BendixsonDulacAnnulus.lean) · 12 public theorems · 2 definitions · 1,122 lines

This module formalizes weighted Bendixson–Dulac nonexistence and uniqueness criteria for periodic orbits of $C^1$ planar vector fields under standard Lean axioms:

- `Analysis.DelayKrasovskiiLienard.planarWeightedDiv`: weighted planar divergence $\mathrm{div}(\rho V)$ together with definitional (`_def`, `_apply`), weight-negation, and product-rule identities.
- `Analysis.DelayKrasovskiiLienard.IsJordanFilled`: planar domains closed under taking filled hulls of compact subsets, with `StarConvex.isJordanFilled` and `Convex.isJordanFilled`.
- `Analysis.DelayKrasovskiiLienard.bendixsonDulac_noPeriodicOrbit_simplyConnected`: nonexistence of nonconstant periodic orbits on any Jordan-filled planar domain when $\mathrm{div}(\rho V)$ has constant sign and is nonzero on a dense subset.
- `Analysis.DelayKrasovskiiLienard.bendixsonDulac_atMostOnePeriodicOrbit_annulus`: uniqueness (at most one nonconstant periodic orbit up to image equality) on a planar annulus $\{x \in \mathbb{R}^2 : r_1 < \|x\| < r_2\}$ when $\mathrm{div}(\rho V)$ is strictly negative or strictly positive.
- `Analysis.DelayKrasovskiiLienard.bendixsonDulac_disk_witness` and `Analysis.DelayKrasovskiiLienard.bendixsonDulac_annulus_witness`: concrete disk and annulus non-vacuity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`planarWeightedDiv`, `planarWeightedDiv_def`, `planarWeightedDiv_apply`, `planarWeightedDiv_neg_weight`, `planarWeightedDiv_eq_of_differentiableAt`, `IsJordanFilled`, `isJordanFilled_def`, `isJordanFilled_iff`, `StarConvex.isJordanFilled`, `Convex.isJordanFilled`, `bendixsonDulac_noPeriodicOrbit_simplyConnected`, `bendixsonDulac_atMostOnePeriodicOrbit_annulus`, `bendixsonDulac_disk_witness`, `bendixsonDulac_annulus_witness`

**Literature-linked results**

- *theorem, exact match* — Proves weighted Bendixson–Dulac nonexistence of periodic orbits on Jordan-filled domains and at-most-one-cycle bounds on planar annuli. (12 declarations; Perko 2001; Chicone & Shafer 1983; Il'yashenko 1985)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Chicone & Shafer 1983](https://doi.org/10.1090/s0002-9947-1983-0701513-x), *Separatrix and Limit Cycles of Quadratic Systems and Dulac's Theorem*; [Il'yashenko 1985](https://doi.org/10.1070/rm1985v040n06abeh003701), *Dulac's memoir "On limit cycles" and related problems of the local theory of differential equations*


### Planar Liénard Vector Fields, Filippov Energy, Global Forward Flow, and Poincaré Return Map

`PaperLib.Dynamics.Bifurcation.LienardDulacHopf.LienardEnergyFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/LienardDulacHopf/LienardEnergyFlow.lean) · 51 public theorems · 7 definitions · 1,237 lines

Flags: 3 formalization caveats

This module develops the foundational analytic theory for $C^1$ planar Liénard systems $\dot{x} = y - F(x)$, $\dot{y} = -g(x)$ on $\mathbb{R} \times \mathbb{R}$ under standard Lean axioms:

1. **Vector field and Filippov energy**: `Analysis.DelayKrasovskiiLienard.lienardPlaneVectorField`, `Analysis.DelayKrasovskiiLienard.lienardFilippovEnergy`, smoothness, Fréchet derivative, odd symmetry, energy dissipation $\frac{d}{dt} E(\gamma(t)) = -g(x(t)) F(x(t))$, and compactness of energy sublevels (`isCompact_sublevel_lienardFilippovEnergy`).
2. **Liénard–Filippov system hypotheses and bridges**: `Analysis.DelayKrasovskiiLienard.IsLienardLimitCycleSystem`, projection and equivalence APIs, `Analysis.DelayKrasovskiiLienard.IsLienardLimitCycleSystem.of_damping_potential`, `Analysis.DelayKrasovskiiLienard.isLienardLimitCycleSystem_vanDerPol`, and `Analysis.DelayKrasovskiiLienard.IsLienardLimitCycleSystem.existsUnique_dampingZero`.
3. **Global forward flow**: `Analysis.DelayKrasovskiiLienard.lienardFlowMap`, semigroup cocycle, odd symmetry, origin invariance, forward/backward uniqueness, and joint continuity (`continuousOn_lienardFlowMap`).
4. **Half-return crossing times and Poincaré half-return map**: `Analysis.DelayKrasovskiiLienard.lienardHalfReturnTime`, `Analysis.DelayKrasovskiiLienard.lienardPoincareReturn`, `Analysis.DelayKrasovskiiLienard.lienardHalfReturnMaxX`, orbital half-return specification (`lienardHalfReturn_spec`), positivity, and continuity on $(0, \infty)$, together with the concrete Van der Pol flow witness `lienardEnergyFlow_vanDerPol_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`lienardPlaneVectorField`, `lienardPlaneVectorField_def`, `lienardPlaneVectorField_apply`, `lienardPlaneVectorField_zero`, `lienardPlaneVectorField_neg`, `contDiff_lienardPlaneVectorField`, `hasFDerivAt_lienardPlaneVectorField`, `lienardFilippovEnergy`, `lienardFilippovEnergy_def`, `lienardFilippovEnergy_apply`, `lienardFilippovEnergy_zero`, `lienardFilippovEnergy_nonneg`, `hasDerivAt_lienardFilippovEnergy`, `isCompact_sublevel_lienardFilippovEnergy`, `IsLienardLimitCycleSystem`, `isLienardLimitCycleSystem_def`, `isLienardLimitCycleSystem_iff`, `IsLienardLimitCycleSystem.contDiff_F`, `IsLienardLimitCycleSystem.odd_F`, `IsLienardLimitCycleSystem.contDiff_g`, `IsLienardLimitCycleSystem.odd_g`, `IsLienardLimitCycleSystem.g_pos`, `IsLienardLimitCycleSystem.tendsto_potential_atTop`, `IsLienardLimitCycleSystem.exists_damping_zero`, `IsLienardLimitCycleSystem.tendsto_F_atTop`, `IsLienardLimitCycleSystem.f_zero`, `IsLienardLimitCycleSystem.g_zero`, `IsLienardLimitCycleSystem.dampingZero_val`, `IsLienardLimitCycleSystem.existsUnique_dampingZero`, `IsLienardLimitCycleSystem.dampingZero_eq_of_spec`, `IsLienardLimitCycleSystem.of_damping_potential`, `isLienardLimitCycleSystem_vanDerPol`, `lienardFlowMap`, `lienardFlowMap_zero`, `hasDerivWithinAt_lienardFlowMap`, `hasDerivAt_lienardFlowMap`, `lienardFlowMap_eqOn_of_hasDerivWithinAt_right`, `eqOn_lienardFlowMap_of_hasDerivWithinAt`, `lienardFlowMap_add`, `lienardFlowMap_neg_state` …

**Literature-linked results**

- *theorem, close match* — Proves global forward existence, odd symmetry, energy dissipation, compact energy sublevels, and existence of the vertical-axis Poincaré half-return map. (51 declarations; Levinson & Smith 1942; Dumortier & Li 1996; Perko 2001)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Levinson & Smith 1942](https://doi.org/10.1215/s0012-7094-42-00928-1), *A general equation for relaxation oscillations*; [Dumortier & Li 1996](https://doi.org/10.1088/0951-7715/9/6/006), *On the uniqueness of limit cycles surrounding one or more singularities for Liénard equations*


### Liénard–Filippov Limit-Cycle Existence, Uniqueness, and Global Orbital Attraction

`PaperLib.Dynamics.Bifurcation.LienardDulacHopf.LienardLimitCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/LienardDulacHopf/LienardLimitCycle.lean) · 3 public theorems · 0 definitions · 827 lines

This module proves the Liénard–Filippov limit-cycle existence, orbit-image uniqueness, and global orbital attraction theorems on `ℝ × ℝ`, together with the Van der Pol specialization and Bendixson–Dulac exclusion under strictly monotone damping, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.Dynamics.Bifurcation.lienardSystem_filippovEnergy_uniqueLimitCycle`: Levinson–Smith trapping interval, nonconstant periodic orbit `γ_star` with half-period odd symmetry, uniqueness `Set.range γ = Set.range γ_star` among all nonconstant periodic orbits, and global orbital attraction for every initial state `p₀ ≠ (0, 0)`.
- `PaperLib.Dynamics.Bifurcation.vanDerPol_uniqueLimitCycle`: specialization to the Van der Pol oscillator $\dot{x} = y - \mu(x^3 / 3 - x)$, $\dot{y} = -x$ for every `μ > 0`.
- `PaperLib.Dynamics.Bifurcation.lienard_noPeriodicOrbit_of_damping_mono_pos`: Bendixson–Dulac nonexistence of periodic orbits on open convex planar domains when `F` is strictly monotone or strictly antitone.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Chicone 2006](https://doi.org/10.1007/0-387-35794-7), *Ordinary Differential Equations with Applications*


### Poincaré Half-Return Monotonicity and Energy-Decrement Bounds for Liénard Systems

`PaperLib.Dynamics.Bifurcation.LienardDulacHopf.LienardPoincareBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/LienardDulacHopf/LienardPoincareBounds.lean) · 7 public theorems · 2 definitions · 1,010 lines

This module establishes the monotonicity, inner expansion, Filippov energy-decrement monotonicity, and outer contraction bounds for the Poincaré half-return map `lienardPoincareReturn F g` of a Liénard system satisfying `IsLienardLimitCycleSystem F g`, under standard Lean axioms:

- `Analysis.DelayKrasovskiiLienard.lt_lienardPoincareReturn_of_maxX_le` and `Analysis.DelayKrasovskiiLienard.lt_lienardPoincareReturn_of_lt_sqrt`: inner expansion $y_0 < P(y_0)$ when $x_{\max}(y_0) \le a$ or $0 < y_0 < \sqrt{2 \int_0^a g(s)\,ds}$.
- `Analysis.DelayKrasovskiiLienard.strictMonoOn_lienardPoincareReturn` and `Analysis.DelayKrasovskiiLienard.strictMonoOn_lienardHalfReturnMaxX`: strict monotonicity of $P$ and $x_{\max}$ on $(0, \infty)$.
- `Analysis.DelayKrasovskiiLienard.lienardPoincareReturn_energyDecrement_strictAnti`: Liénard–Filippov energy-decrement monotonicity ($P(y)^2 - y^2$ strictly decreasing once $x_{\max}(y_1) > a$).
- `Analysis.DelayKrasovskiiLienard.lienardPoincareReturn_lt_of_large`: outer contraction $P(y_0) < y_0$ for sufficiently large $y_0 > 0$.
- `Analysis.DelayKrasovskiiLienard.vanDerPol_poincareBounds_witness`: concrete Van der Pol non-vacuity witness ($\mu = 1$).

**Public declarations** (extracted from source; the module docstring lists none)

`lt_lienardPoincareReturn_of_maxX_le`, `lt_lienardPoincareReturn_of_lt_sqrt`, `strictMonoOn_lienardPoincareReturn`, `strictMonoOn_lienardHalfReturnMaxX`, `lienardPoincareReturn_energyDecrement_strictAnti`, `lienardPoincareReturn_lt_of_large`, `vanDerPol_poincareBounds_witness`

**Literature-linked results**

- *theorem, close match* — Proves inner expansion, strict monotonicity of the Poincaré half-return map, Filippov energy-decrement monotonicity, and outer contraction bounds. (7 declarations; Levinson & Smith 1942; Dumortier & Li 1996; Perko 2001)

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Levinson & Smith 1942](https://doi.org/10.1215/s0012-7094-42-00928-1), *A general equation for relaxation oscillations*; [Dumortier & Li 1996](https://doi.org/10.1088/0951-7715/9/6/006), *On the uniqueness of limit cycles surrounding one or more singularities for Liénard equations*


### Planar Hopf First Lyapunov Coefficient and Normal-Form Limit Cycle Theory

`PaperLib.Dynamics.Bifurcation.LienardDulacHopf.PlanarHopfLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/LienardDulacHopf/PlanarHopfLyapunov.lean) · 18 public theorems · 6 definitions · 1,243 lines

This module develops the planar Hopf first Lyapunov coefficient (Guckenheimer–Holmes / Kuznetsov formula), the four-parameter planar Hopf normal-form vector field, its exact first Lyapunov coefficient, supercritical Hopf bifurcation, limit-cycle existence and uniqueness, global forward orbital convergence, an implicit-transversality supercritical Hopf criterion, and concrete linear center, Van der Pol, and normal-form verifications, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.Bifurcation.firstLyapunovCoefficient`: the first Lyapunov coefficient (first focal value) of a planar vector field at a point in `ℝ × ℝ`.
- `PaperLib.Dynamics.Bifurcation.hopfNormalFormVectorField`: the four-parameter planar Hopf normal-form vector field `V_{μ,ω,ℓ₁,β}`.

**Main results**

- `PaperLib.Dynamics.Bifurcation.firstLyapunovCoefficient_eq_hopfNormalNonlinear`, `PaperLib.Dynamics.Bifurcation.firstLyapunovCoefficient_eq_of_third_deriv_zero`, `PaperLib.Dynamics.Bifurcation.firstLyapunovCoefficient_eq_guckenheimerHolmes`: expressions for the first Lyapunov coefficient in canonical Hopf normal coordinates, for vanishing third derivative, and via the Guckenheimer–Holmes partial-derivative formula.
- `PaperLib.Dynamics.Bifurcation.hopfNormalFormVectorField_zero`, `PaperLib.Dynamics.Bifurcation.hopfNormalFormVectorField_eq_lambdaOmegaField`, `PaperLib.Dynamics.Bifurcation.contDiff_hopfNormalFormVectorField`, `PaperLib.Dynamics.Bifurcation.hasFDerivAt_hopfNormalFormVectorField`, `PaperLib.Dynamics.Bifurcation.firstLyapunovCoefficient_hopfNormalFormVectorField`: equilibrium, polar `λ–ω` identification, smoothness, Fréchet derivative, and exact identity `ℓ₁(V_{0,ω,ℓ₁,β}, (0, 0)) = ℓ₁`.
- `PaperLib.Dynamics.Bifurcation.isSupercriticalHopfPoint_hopfNormalFormVectorField`, `PaperLib.Dynamics.Bifurcation.hopfNormalFormVectorField_noPeriodicOrbit_of_nonpos`, `PaperLib.Dynamics.Bifurcation.exists_forwardSolution_hopfNormalFormVectorField`, `PaperLib.Dynamics.Bifurcation.hopfNormalFormVectorField_limitCycle_of_pos`, `PaperLib.Dynamics.Bifurcation.hopfNormalFormVectorField_orbitalConvergence_of_pos`, `PaperLib.Dynamics.Bifurcation.firstLyapunovCoefficient_supercriticalHopf`: supercritical Hopf bifurcation dichotomy, nonexistence of periodic orbits for `μ ≤ 0`, global forward trajectories, limit-cycle existence and uniqueness, and global orbital convergence for `μ > 0`.
- `PaperLib.Dynamics.Bifurcation.isSupercriticalHopfPoint_of_implicit_transversality`, `PaperLib.Dynamics.Bifurcation.linearCenter_firstLyapunovCoefficient_zero`: implicit-function transversality criterion for supercritical Hopf points and vanishing first Lyapunov coefficient of a linear center.

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


### Invariant Closed Curves and the Polar Graph Transform

`PaperLib.Dynamics.Bifurcation.NeimarkSacker.InvariantCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/NeimarkSacker/InvariantCircle.lean) · 35 public theorems · 7 definitions · 1,014 lines

Topological definitions of invariant closed curves and attracting or repelling invariant closed curves in $\mathbb{R} \times \mathbb{R}$ (built on `TopologicalSpace.IsSimpleClosedCurve`), local homeomorphic conjugacy transfer theorems, polar graphs, and the polar graph transform fixed-point and annular attraction theorems proved via Banach's contraction principle.

**Main declarations**

- `PaperLib.Dynamics.NeimarkSacker.IsInvariantClosedCurve`, `PaperLib.Dynamics.NeimarkSacker.IsAttractingInvariantClosedCurve`, `PaperLib.Dynamics.NeimarkSacker.IsRepellingInvariantClosedCurve`: topological definitions of invariant closed curves and their attracting/repelling basins in $\mathbb{R} \times \mathbb{R}$.
- `PaperLib.Dynamics.NeimarkSacker.IsRepellingInvariantClosedCurve.of_local_inv`, `PaperLib.Dynamics.NeimarkSacker.isAttractingInvariantClosedCurve_of_conj_on`, `PaperLib.Dynamics.NeimarkSacker.isRepellingInvariantClosedCurve_of_conj_on`, `PaperLib.Dynamics.NeimarkSacker.IsAttractingInvariantClosedCurve.of_homeomorph`, `PaperLib.Dynamics.NeimarkSacker.IsRepellingInvariantClosedCurve.of_homeomorph`: local inverse and topological conjugacy transfer theorems.
- `PaperLib.Dynamics.NeimarkSacker.polarToCart`, `PaperLib.Dynamics.NeimarkSacker.polarGraph`, `PaperLib.Dynamics.NeimarkSacker.openAnnulus`, `PaperLib.Dynamics.NeimarkSacker.isSimpleClosedCurve_polarGraph`, `PaperLib.Dynamics.NeimarkSacker.isCompact_polarGraph`: polar graph curves and open annuli.
- `PaperLib.Dynamics.NeimarkSacker.periodicLipGraphSet`, `PaperLib.Dynamics.NeimarkSacker.exists_invariant_polarGraph_of_graphTransform`, `PaperLib.Dynamics.NeimarkSacker.exists_polarGraph_attracting_openAnnulus`, `PaperLib.Dynamics.NeimarkSacker.exists_isAttractingInvariantClosedCurve_of_polarMap`, `PaperLib.Dynamics.NeimarkSacker.isAttractingInvariantClosedCurve_modelPolar`: polar graph transform fixed-point theorem, geometric annular attraction theorem, and concrete witness.

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Hirsch, Pugh & Shub 1977](https://doi.org/10.1007/bfb0092042), *Invariant Manifolds*; [Iooss 1979](https://doi.org/10.1016/s0304-0208(08)x7076-8), *Bifurcation of Maps and Applications*; [Marsden & McCracken 1976](https://doi.org/10.1007/978-1-4612-6374-6), *The Hopf Bifurcation and Its Applications*; [Sacker 1965](https://doi.org/10.1002/cpa.3160180409), *A new approach to the perturbation theory of invariant surfaces*; [Ruelle & Takens 1971](https://doi.org/10.1007/bf01646553), *On the Nature of Turbulence*


### Complex Cubic Normal Form and First Lyapunov Coefficient for Neimark–Sacker Bifurcation

`PaperLib.Dynamics.Bifurcation.NeimarkSacker.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/NeimarkSacker/NormalForm.lean) · 61 public theorems · 30 definitions · 1,356 lines

Flags: 7 formalization caveats

In Lean with standard axioms, the algebraic and local analytic normal-form machinery for planar maps near a fixed point with complex-conjugate eigenvalues: conversion between real 2D partial derivatives up to order $3$ and the complex jet $z \mapsto \mu z + \sum_{2 \le p+q \le 3} L_{pq} z^p \bar{z}^q$, the strong-resonance exclusion condition $\mu^k \ne 1$ for $k \in \{1, 2, 3, 4\}$ with non-vanishing of all six homological denominators, the explicit quadratic-cubic Poincaré–Birkhoff normal-form coordinate change $\Phi$, the Kuznetsov–Guckenheimer first Lyapunov coefficient $\mathcal{L}$, exact degree-$\le 3$ conjugacy cancellation with explicit $O(r^4)$ value and $O(r^3)$ Lipschitz remainder bounds, and local bilipschitz homeomorphism properties of $\Phi$.

**Main declarations**

- `PaperLib.Dynamics.NeimarkSacker.coeffL20`, `PaperLib.Dynamics.NeimarkSacker.coeffL11`, `PaperLib.Dynamics.NeimarkSacker.coeffL02`, `PaperLib.Dynamics.NeimarkSacker.coeffL30`, `PaperLib.Dynamics.NeimarkSacker.coeffL21`, `PaperLib.Dynamics.NeimarkSacker.coeffL12`, `PaperLib.Dynamics.NeimarkSacker.coeffL03`, `PaperLib.Dynamics.NeimarkSacker.complexCubicJet`, `PaperLib.Dynamics.NeimarkSacker.realCubicJet_eq_complexCubicJet`: complex cubic jet coefficients from real 2D partial derivatives and exact equality with the real Taylor cubic jet.
- `PaperLib.Dynamics.NeimarkSacker.NonResonant4`, `PaperLib.Dynamics.NeimarkSacker.nonResonant4_of_pos_re`, `PaperLib.Dynamics.NeimarkSacker.nonResonant4_of_half_lt_re`, `PaperLib.Dynamics.NeimarkSacker.HomologicalDenomsNeZero`, `PaperLib.Dynamics.NeimarkSacker.homologicalDenomsNeZero_of_norm_eq_one`, `PaperLib.Dynamics.NeimarkSacker.unitCircle_homological_denoms_ne_zero`: strong-resonance exclusion $\mu^k \ne 1$ ($1 \le k \le 4$) and non-vanishing of the six homological denominators.
- `PaperLib.Dynamics.NeimarkSacker.firstLyapunovCoeff`, `PaperLib.Dynamics.NeimarkSacker.nfH20`, `PaperLib.Dynamics.NeimarkSacker.nfH11`, `PaperLib.Dynamics.NeimarkSacker.nfH02`, `PaperLib.Dynamics.NeimarkSacker.nfC30`, `PaperLib.Dynamics.NeimarkSacker.nfC21`, `PaperLib.Dynamics.NeimarkSacker.nfC12`, `PaperLib.Dynamics.NeimarkSacker.nfC03`, `PaperLib.Dynamics.NeimarkSacker.nfH30`, `PaperLib.Dynamics.NeimarkSacker.nfH12`, `PaperLib.Dynamics.NeimarkSacker.nfH03`, `PaperLib.Dynamics.NeimarkSacker.normalFormChange`, `PaperLib.Dynamics.NeimarkSacker.re_conj_mul_nfC21_eq_firstLyapunovCoeff`: first Lyapunov coefficient and explicit Poincaré–Birkhoff normal-form coordinate transformation.
- `PaperLib.Dynamics.NeimarkSacker.normalFormRemainder`, `PaperLib.Dynamics.NeimarkSacker.normalFormRemainderBound`, `PaperLib.Dynamics.NeimarkSacker.norm_normalFormRemainder_le`, `PaperLib.Dynamics.NeimarkSacker.norm_normalFormRemainder_sub_le`, `PaperLib.Dynamics.NeimarkSacker.norm_normalFormRemainder_sub_le_max`: exact degree-$\le 3$ cancellation in $P(\Phi(w)) - \Phi(\mu w + c_{21} w^2 \bar{w})$ with explicit $O(r^4)$ value and $O(r^3)$ Lipschitz bounds on the unit disk.
- `PaperLib.Dynamics.NeimarkSacker.hasFDerivAt_normalFormChange_zero`, `PaperLib.Dynamics.NeimarkSacker.normalFormQuadNorm`, `PaperLib.Dynamics.NeimarkSacker.normalFormCubicNorm`, `PaperLib.Dynamics.NeimarkSacker.normalFormNonlinBound`, `PaperLib.Dynamics.NeimarkSacker.norm_normalFormChange_sub_id_le`, `PaperLib.Dynamics.NeimarkSacker.norm_normalFormChange_sub_id_lipschitz`, `PaperLib.Dynamics.NeimarkSacker.normalFormChange_bilipschitz`, `PaperLib.Dynamics.NeimarkSacker.approximatesLinearOn_normalFormChange`, `PaperLib.Dynamics.NeimarkSacker.normalFormChangeOpenPartialHomeomorph`, `PaperLib.Dynamics.NeimarkSacker.closedBall_subset_target_normalFormChange`: Fréchet derivative $\mathrm{id}$ at $0$, quadratic closeness to the identity, and local bilipschitz open partial homeomorphism onto a ball around $0$.

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Iooss 1979](https://doi.org/10.1016/s0304-0208(08)x7076-8), *Bifurcation of Maps and Applications*; [Ruelle & Takens 1971](https://doi.org/10.1007/bf01646553), *On the Nature of Turbulence*


### Polar Modulus and Phase-Ratio Asymptotics of the Truncated Cubic Normal Form

`PaperLib.Dynamics.Bifurcation.NeimarkSacker.PolarNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/NeimarkSacker/PolarNormalForm.lean) · 8 public theorems · 1 definitions · 224 lines

Polar modulus and complex argument asymptotics for the truncated cubic normal-form map $N_{\mu, c_1}(w) = \mu w + c_1 w^2 \bar{w}$ in the small-amplitude regime $\|c_1\| \|w\|^2 \le \|\mu\| / 2$, used to verify the radial contraction and angular twist conditions of the polar graph transform near a Neimark–Sacker bifurcation.

**Main declarations**

- `PaperLib.Dynamics.NeimarkSacker.cubicNormalForm`, `PaperLib.Dynamics.NeimarkSacker.cubicNormalForm_def`, `PaperLib.Dynamics.NeimarkSacker.cubicNormalForm_zero`: truncated cubic normal-form map $w \mapsto \mu w + c_1 w^2 \bar{w}$.
- `PaperLib.Dynamics.NeimarkSacker.cubicNormalForm_eq_mul_one_add`, `PaperLib.Dynamics.NeimarkSacker.cubicNormalForm_div_mul_eq`, `PaperLib.Dynamics.NeimarkSacker.norm_cubicNormalForm_phaseRatio_sub_one`: factorization $\mu w (1 + (c_1 / \mu) \|w\|^2)$ and phase-ratio distance estimate.
- `PaperLib.Dynamics.NeimarkSacker.abs_norm_cubicNormalForm_sub_le`: fifth-order polar modulus expansion $\bigl|\|\mu w + c_1 w^2 \bar{w}\| - (\|\mu\| \|w\| + \mathrm{Re}(\frac{\bar{\mu}}{\|\mu\|} c_1) \|w\|^3)\bigr| \le \frac{\|c_1\|^2}{\|\mu\|} \|w\|^5$.
- `PaperLib.Dynamics.NeimarkSacker.abs_arg_cubicNormalForm_phaseRatio_le`, `PaperLib.Dynamics.NeimarkSacker.abs_arg_cubicNormalForm_phaseRatio_sub_le`: second- and fourth-order complex argument bounds for the phase ratio $N_{\mu, c_1}(w) / (\mu w)$.

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Wiggins 1990](https://doi.org/10.1007/978-1-4757-4067-7), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Iooss 1979](https://doi.org/10.1016/s0304-0208(08)x7076-8), *Bifurcation of Maps and Applications*; [Marsden & McCracken 1976](https://doi.org/10.1007/978-1-4612-6374-6), *The Hopf Bifurcation and Its Applications*; [Sacker 1965](https://doi.org/10.1002/cpa.3160180409), *A new approach to the perturbation theory of invariant surfaces*; [Ruelle & Takens 1971](https://doi.org/10.1007/bf01646553), *On the Nature of Turbulence*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### Planar Nonhyperbolic Stability Criteria and Discrete LaSalle Invariance

`PaperLib.Dynamics.Bifurcation.NeimarkSacker.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/NeimarkSacker/Stability.lean) · 36 public theorems · 2 definitions · 659 lines

Reusable discrete-time stability infrastructure built on `PaperLib.Dynamics.FixedPoint.MonotoneMap.QuadraticJury`:

1. **Planar nonhyperbolic fixed points and Schur–Jury / triangular criteria** in `PaperLib.Dynamics`: introduces `PaperLib.Dynamics.IsPlanarNonhyperbolicFixedPt` (guarded by `Function.IsFixedPt` and `DifferentiableAt`), establishes mutual exclusivity and exhaustiveness alongside `PaperLib.Dynamics.IsPlanar{Attracting,Repelling,Saddle}FixedPt`, proves trace–determinant and triangular Jacobian characterizations, and provides concrete positive and negative witnesses.
2. **Discrete-time LaSalle invariance principle** in `PaperLib.Dynamics.NeimarkSacker`: on compact forward-invariant subsets of a Hausdorff space, yields monotonic Lyapunov convergence, invariance of cluster points on constant Lyapunov level sets, and convergence to a unique cluster point.

**Main declarations**

- `PaperLib.Dynamics.IsPlanarNonhyperbolicFixedPt`, `PaperLib.Dynamics.isPlanarNonhyperbolicFixedPt_def`, `PaperLib.Dynamics.isPlanarNonhyperbolicFixedPt_iff`, `PaperLib.Dynamics.isPlanarNonhyperbolicFixedPt_iff_not_isPlanarHyperbolicFixedPt`, `PaperLib.Dynamics.isPlanarAttracting_or_repelling_or_saddle_or_nonhyperbolic`: differentiability-guarded nonhyperbolic fixed points, mutual-exclusion lemmas, and exhaustiveness.
- `PaperLib.Dynamics.monicQuadraticEval_planarCharPoly_one`, `PaperLib.Dynamics.monicQuadraticEval_planarCharPoly_neg_one`, `PaperLib.Dynamics.isPlanarAttractingFixedPt_iff_trace_det`, `PaperLib.Dynamics.isPlanarRepellingFixedPt_iff_trace_det`, `PaperLib.Dynamics.isPlanarRepellingFixedPt_iff_trace_det_of_pos`, `PaperLib.Dynamics.isPlanarRepellingFixedPt_iff_trace_det_of_neg`, `PaperLib.Dynamics.isPlanarSaddleFixedPt_iff_trace_det`, `PaperLib.Dynamics.isPlanarNonhyperbolicFixedPt_iff_trace_det`: trace–determinant stability criteria for `PaperLib.Dynamics.planarJacobianMatrix`.
- `PaperLib.Dynamics.isQuadraticRootPair_diag_of_triangular`, `PaperLib.Dynamics.isPlanarAttractingFixedPt_iff_of_triangular`, `PaperLib.Dynamics.isPlanarRepellingFixedPt_iff_of_triangular`, `PaperLib.Dynamics.isPlanarSaddleFixedPt_iff_of_triangular`, `PaperLib.Dynamics.isPlanarNonhyperbolicFixedPt_iff_of_triangular`: eigenvalue-modulus criteria for triangular planar Jacobians.
- `PaperLib.Dynamics.isPlanarNonhyperbolicFixedPt_linear_rotQuarter`, `PaperLib.Dynamics.not_isPlanarAttractingFixedPt_discontinuous`: nonhyperbolic rotation witness and differentiability-guard witness.
- `PaperLib.Dynamics.NeimarkSacker.antitone_lyapunov_iterate`, `PaperLib.Dynamics.NeimarkSacker.exists_tendsto_lyapunov_iterate`, `PaperLib.Dynamics.NeimarkSacker.discrete_lasalle_clusterPt`, `PaperLib.Dynamics.NeimarkSacker.discrete_lasalle_clusterPt_iterate`, `PaperLib.Dynamics.NeimarkSacker.tendsto_iterate_of_unique_clusterPt`: discrete-time LaSalle invariance principle on compact forward-invariant subsets.

**Sources**: [LaSalle 1976](https://doi.org/10.1137/1.9781611970432), *The Stability of Dynamical Systems*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Wiggins 2003](https://doi.org/10.1007/b97481), *Introduction to Applied Nonlinear Dynamical Systems and Chaos*; [Vieira & Kailath 1977](https://doi.org/10.1109/tcs.1977.1084319), *On another approach to the Schur-Cohn criterion*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### Invariant Circle Persistence via the Graph Transform

`PaperLib.Dynamics.Bifurcation.Planar.GraphTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/Planar/GraphTransform.lean) · 49 public theorems · 11 definitions · 1,234 lines

Complete metric space structure on `2π`-periodic `L`-Lipschitz radial graphs, compact embedded polar curves homeomorphic to `Circle`, bi-Lipschitz inversion of `2π`-equivariant uniformly monotone circle lifts, and the Graph Transform contraction theorem establishing existence, uniqueness, surjectivity, and exponential annular attraction of invariant curves for perturbed planar polar maps.

**Main declarations**

- `Dynamics.PeriodicLipGraph`: bundled `2π`-periodic `L`-Lipschitz radial graphs taking values in `[a, b]`, with `FunLike`, `MetricSpace`, and `CompleteSpace` instances, pointwise distance bounds (`Dynamics.PeriodicLipGraph.dist_apply_le`, `Dynamics.PeriodicLipGraph.dist_le_of_forall`), and constant-graph inhabitation.
- `Dynamics.polarCurve`, `Dynamics.zero_not_mem_polarCurve`, `Dynamics.isCompact_polarCurve`, `Dynamics.circleHomeomorphPolarCurve`, `Dynamics.nonempty_circle_homeomorph_polarCurve`: embedded polar curve in `ℂ`, origin avoidance, compactness, and topological equivalence with `Circle`.
- `Dynamics.strictMono_of_uniformMono`, `Dynamics.surjective_of_uniformMono`, `Dynamics.bijective_of_uniformMono`, `Dynamics.uniformMonoEquiv`, `Dynamics.uniformMonoEquiv_symm_add_two_pi`, `Dynamics.abs_uniformMonoEquiv_symm_sub_le`: bi-Lipschitz inversion of `2π`-equivariant uniformly monotone lifts on `ℝ`.
- `Dynamics.graphTransform`, `Dynamics.graphTransform_apply`, `Dynamics.graphTransform_isFixedPt_iff`, `Dynamics.contractingWith_graphTransform`, `Dynamics.invariantPeriodicLipGraph`, `Dynamics.invariantPeriodicLipGraph_spec`, `Dynamics.invariantPeriodicLipGraph_eq`, `Dynamics.exists_invariant_periodicLipGraph`, `Dynamics.invariantPeriodicLipGraph_iterate_radial_le`, `Dynamics.exists_attracting_invariant_circle_of_polar`: Graph Transform contraction, unique invariant `PeriodicLipGraph`, one-step and iterated radial contraction, and attracting invariant circle in `ℂ`.
- `Dynamics.perturbedRotationRadius`, `Dynamics.perturbedRotationAngle`, `Dynamics.perturbedRotationComplex`, `Dynamics.exists_attracting_circle_perturbedRotation`, `Dynamics.zero_not_mem_polarCurve_half_three_halves`, `Dynamics.zero_mem_polarCurve_zero`: concrete coupled polar contraction and rotation witness on `[1/2, 3/2]` together with origin-exclusion and sharpness checks.

**Literature-linked results**

- *theorem, exact match* — Proves completeness of the radial graph space, Banach contraction of the graph transform, and existence, uniqueness, and exponential attraction of invariant circles. (49 declarations; Hirsch, Pugh & Shub 1977; Sacker 1965; Ruelle & Takens 1971)

**Sources**: [Hirsch, Pugh & Shub 1977](https://doi.org/10.1007/bfb0092042), *Invariant Manifolds*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Sacker 1965](https://doi.org/10.1002/cpa.3160180409), *A new approach to the perturbation theory of invariant surfaces*; [Ruelle & Takens 1971](https://doi.org/10.1007/bf01646553), *On the Nature of Turbulence*


### Planar Neimark–Sacker Invariant Circle Bifurcation

`PaperLib.Dynamics.Bifurcation.Planar.NeimarkSacker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/Planar/NeimarkSacker.lean) · 12 public theorems · 7 definitions · 1,424 lines

Supercritical and subcritical planar Neimark–Sacker invariant circle bifurcation theorems with explicit closed-form threshold bounds, homeomorphism to $S^1$, strict set invariance, and quantitative local exponential attraction. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Dynamics.neimarkSackerThreshold`: explicit closed-form supercritical bifurcation threshold $\delta_0$.
- `PaperLib.Dynamics.invNormalFormRadius`, `PaperLib.Dynamics.invNormalFormConst`: explicit closed-form local-inverse normal-form radius $r_2$ and remainder constant $C_{4,\mathrm{inv}}$.
- `PaperLib.Dynamics.neimarkSackerSubcriticalThreshold`: explicit closed-form subcritical bifurcation threshold $\delta_{0,\mathrm{sub}}$.

**Main results**

- `PaperLib.Dynamics.neimarkSackerThreshold_def`, `PaperLib.Dynamics.neimarkSackerThreshold_nonneg`, `PaperLib.Dynamics.neimarkSackerThreshold_pos`: unfolding, non-negativity, and strict positivity of the supercritical threshold.
- `PaperLib.Dynamics.exists_neimarkSacker_invariantCircle_supercritical`: supercritical planar Neimark–Sacker invariant circle theorem with quantitative exponential attraction.
- `PaperLib.Dynamics.invNormalFormRadius_def`, `PaperLib.Dynamics.invNormalFormRadius_pos`, `PaperLib.Dynamics.invNormalFormConst_def`, `PaperLib.Dynamics.invNormalFormConst_nonneg`, `PaperLib.Dynamics.neimarkSackerSubcriticalThreshold_def`, `PaperLib.Dynamics.neimarkSackerSubcriticalThreshold_nonneg`, `PaperLib.Dynamics.neimarkSackerSubcriticalThreshold_pos`: unfolding, non-negativity, and strict positivity of the inverse normal-form bounds and subcritical threshold.
- `PaperLib.Dynamics.exists_neimarkSacker_invariantCircle_subcritical`: subcritical planar Neimark–Sacker invariant circle theorem with quantitative exponential attraction for $F^{-1}$.

**Literature-linked results**

- *theorem, exact match* — Proves positivity of bifurcation thresholds and supercritical and subcritical planar Neimark–Sacker invariant circle bifurcation theorems with homeomorphism to S¹ and quantitative exponential attraction. (12 declarations; Sacker 1965; Ruelle & Takens 1971; Kuznetsov 2004; Haragus & Iooss 2010)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Sacker 1965](https://doi.org/10.1002/cpa.3160180409), *A new approach to the perturbation theory of invariant surfaces*; [Ruelle & Takens 1971](https://doi.org/10.1007/bf01646553), *On the Nature of Turbulence*


### First Lyapunov Coefficient and Planar Normal Form Reduction

`PaperLib.Dynamics.Bifurcation.Planar.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/Planar/NormalForm.lean) · 62 public theorems · 30 definitions · 1,148 lines

Complex and real-coordinate formulas for the first Lyapunov coefficient at a planar Neimark–Sacker bifurcation point, quadratic and cubic near-identity normal-form conjugacies removing all non-resonant terms of degrees $2$ and $3$, the algebraic identity $\mathrm{Re}(\bar{\lambda}_0 c_1) = \mathcal{L}$, uniform $O(\|w\|^4)$ value and $O(\|w\|^3)$ derivative remainder estimates for the polynomial normal-form conjugacy, and concrete non-resonance and Lyapunov witnesses.

**Main declarations**

- **First Lyapunov coefficient & real-complex conversion**: `Dynamics.firstLyapunovCoeff`, `Dynamics.firstLyapunovCoeff_def`, `Dynamics.firstLyapunovCoeff_zero`, `Dynamics.re_conj_inv_neg_conj_sq_mul`, `Dynamics.complexCoeff20`, `Dynamics.complexCoeff11`, `Dynamics.complexCoeff02`, `Dynamics.complexCoeff30`, `Dynamics.complexCoeff21`, `Dynamics.complexCoeff12`, `Dynamics.complexCoeff03`, `Dynamics.complexCubicPoly`, `Dynamics.realCubicPoly_eq_complexCubicPoly_nl`, `Dynamics.realCubicPoly_eq_complexCubicPoly`.
- **Normal-form conjugacy & Lyapunov identity**: `Dynamics.nfH20`, `Dynamics.nfH11`, `Dynamics.nfH02`, `Dynamics.nfC30`, `Dynamics.nfC21`, `Dynamics.nfC12`, `Dynamics.nfC03`, `Dynamics.nfH30`, `Dynamics.nfH12`, `Dynamics.nfH03`, `Dynamics.nfNormalForm`, `Dynamics.nfConjugacy`, `Dynamics.IsNonresonantNormalForm`, `Dynamics.isNonresonantNormalForm_of_norm_eq_one`, `Dynamics.eventually_isNonresonantNormalForm`, `Dynamics.nfC21_re_eq_firstLyapunovCoeff`, `Dynamics.nfC21_div_re_eq_firstLyapunovCoeff`.
- **Residual estimates & differentiability**: `Dynamics.nfNormSum`, `Dynamics.nfResidualBound`, `Dynamics.nfResidualBound_def`, `Dynamics.nfResidualBound_nonneg`, `Dynamics.nfConjugacy_residual_O4`, `Dynamics.differentiable_nfConjugacy`, `Dynamics.differentiable_complexCubicPoly`, `Dynamics.differentiable_nfNormalForm`.
- **Concrete witnesses**: `Dynamics.pythagoreanUnit`, `Dynamics.pythagoreanUnit_def`, `Dynamics.isNonresonantNormalForm_pythagorean`, `Dynamics.firstLyapunovCoeff_pythagorean_neg`, `Dynamics.not_isNonresonantNormalForm_I`.

**Literature-linked results**

- *theorem, exact match* — Proves non-resonant degree-2/3 normal-form cancellation, the Lyapunov identity Re(λ̄₀ c₁) = L, and O(‖w‖⁴) polynomial normal-form remainder bounds. (62 declarations; Kuznetsov 2004; Haragus & Iooss 2010; Guckenheimer & Holmes 1983)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### Quantitative Local Normal-Form Conjugacy and Circle Pushforward

`PaperLib.Dynamics.Bifurcation.Planar.NormalFormConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/Planar/NormalFormConjugacy.lean) · 6 public theorems · 3 definitions · 961 lines

Quantitative local inversion of the cubic normal-form conjugacy $\Phi$, uniform $O(\|w\|^4)$ value and $O(\|w\|^3)$ derivative remainder estimates for $\widetilde{G} = \Phi^{-1} \circ G \circ \Phi$, $C^4$ Taylor remainder extraction, and bi-Lipschitz pushforward of attracting invariant topological circles.

**Main declarations**

- **Local normal-form conjugacy & remainder extraction**: `Dynamics.nfConjugacy_localInverse_estimates`, `Dynamics.nfConjugacyRadius`, `Dynamics.nfConjugacyConst`, `Dynamics.exists_normalForm_conjugacy_estimates`, `Dynamics.cubicTaylor_remainder_of_contDiffAt`, `Dynamics.pushforward_attracting_circle`.

**Literature-linked results**

- *theorem, close match* — Proves bi-Lipschitz local inversion of the cubic normal-form conjugacy, C⁴ Taylor remainder bounds, and pushforward of attracting invariant circles. (6 declarations; Kuznetsov 2004; Haragus & Iooss 2010; Ruelle & Takens 1971)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Ruelle & Takens 1971](https://doi.org/10.1007/bf01646553), *On the Nature of Turbulence*


### Polar Rescaling in Cubic Normal-Form Coordinates

`PaperLib.Dynamics.Bifurcation.Planar.PolarRescaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/Planar/PolarRescaling.lean) · 8 public theorems · 7 definitions · 1,469 lines

Radial bifurcation rescaling $w = s R e^{i\theta}$ on the annulus $[3/4, 5/4] \times \mathbb{R}$ for a planar map $\widetilde{G}(w) = \lambda w + c_{21} w^2 \bar{w} + \widetilde{R}_4(w)$ in cubic normal form with $|\lambda| = 1 + \delta$ ($\delta > 0$ small) and $\mathrm{Re}(c_{21}/\lambda) \le -L_0 < 0$. Establishes uniform annular trapping, radial contraction, angular monotonicity, cross-Lipschitz bounds, Graph Transform dominance inequalities with $L = \sqrt{\sqrt{\delta}}$, and quantitative cubic normal-form inversion for subcritical systems.

**Main declarations**

- **Polar rescaling definitions & simp API**: `Dynamics.nsRadialScale`, `Dynamics.nsRescaledMap`, `Dynamics.nsPerturbationFactor`, `Dynamics.nsPolarRadius`, `Dynamics.nsPolarAngle`, `Dynamics.nsRescaledMap_zero`, `Dynamics.nsRescaledMap_one`, `Dynamics.nsPolarRadius_zero_radius`, `Dynamics.nsPolarAngle_zero_scale`.
- **Graph Transform dominance & normal-form inversion**: `Dynamics.nsPolar_graphTransform_hypotheses`, `Dynamics.isNonresonantNormalForm_inv`, `Dynamics.exists_inv_normalForm_estimates`.

**Literature-linked results**

- *theorem, close match* — Proves annular trapping, radial contraction, angular monotonicity, and graph-transform dominance inequalities after polar rescaling. (8 declarations; Kuznetsov 2004; Sacker 1965; Ruelle & Takens 1971)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Sacker 1965](https://doi.org/10.1002/cpa.3160180409), *A new approach to the perturbation theory of invariant surfaces*; [Ruelle & Takens 1971](https://doi.org/10.1007/bf01646553), *On the Nature of Turbulence*


### Jury–Cheng Quadratic Root Classification and Planar Discrete Linear Stability

`PaperLib.Dynamics.Bifurcation.Planar.QuadraticRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Bifurcation/Planar/QuadraticRoots.lean) · 61 public theorems · 6 definitions · 1,238 lines

This module develops the Jury–Cheng unit-circle root classification for real monic quadratic polynomials $F(\lambda) = \lambda^2 + B\lambda + C$, the eigenvalue-modulus stability classification for $2 \times 2$ real matrices, and local asymptotic stability of attracting hyperbolic fixed points of Fréchet differentiable planar maps $\mathbb{R}^2 \to \mathbb{R}^2$ using the canonical stability predicates from `PaperLib.Dynamics.DifferenceEquation.Stability`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Dynamics.IsRealQuadRoots`: Vieta characterization of a complex root pair of a real monic quadratic polynomial $\lambda^2 + B\lambda + C$.
- `Dynamics.IsMatrixAttracting`, `Dynamics.IsMatrixRepelling`, `Dynamics.IsMatrixSaddle`, `Dynamics.IsMatrixNonhyperbolic`: eigenvalue-modulus stability classes for $2 \times 2$ real matrices.
- `Dynamics.finTwoMatrixCLM`: continuous linear map on `ℝ × ℝ` induced by a $2 \times 2$ real matrix.

**Main results**

- `Dynamics.exists_isRealQuadRoots`, `Dynamics.isRealQuadRoots_iff_factor`, `Dynamics.IsRealQuadRoots.one_sub_mul_one_sub`, `Dynamics.IsRealQuadRoots.one_add_mul_one_add`: existence, factorization, and boundary evaluations at $\pm 1$.
- `Dynamics.isRealQuadRoots_norm_lt_one_iff`, `Dynamics.isRealQuadRoots_eq_neg_one_and_ne_iff`, `Dynamics.isRealQuadRoots_saddle_iff`, `Dynamics.isRealQuadRoots_one_lt_norm_iff`, `Dynamics.isRealQuadRoots_conj_norm_one_iff`, `Dynamics.isRealQuadRoots_both_neg_one_iff`, `Dynamics.isRealQuadRoots_root_one_other`, `Dynamics.isRealQuadRoots_norm_snd_lt_one_iff`, `Dynamics.isRealQuadRoots_norm_snd_eq_one_iff`, `Dynamics.isRealQuadRoots_one_lt_norm_snd_iff`, `Dynamics.isRealQuadRoots_of_eval_one_neg`: complete Jury–Cheng unit-circle root classification.
- `Dynamics.isMatrixAttracting_iff`, `Dynamics.isMatrixRepelling_iff`, `Dynamics.isMatrixSaddle_iff`, `Dynamics.isMatrixNonhyperbolic_iff`, `Dynamics.isMatrix_classification_exhaustive`, `Dynamics.isRealQuadRoots_iff_aeval_charpoly`: trace–determinant criteria, exhaustive pairwise-disjoint classification, and characteristic polynomial bridge.
- `Dynamics.isDiscreteLocallyAsymptoticallyStable_of_hasFDerivAt_isMatrixAttracting`, `Dynamics.isDiscreteLocallyAsymptoticallyStable_finTwoMatrixCLM_of_isMatrixAttracting`: linearized local asymptotic stability of attracting planar fixed points.

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


