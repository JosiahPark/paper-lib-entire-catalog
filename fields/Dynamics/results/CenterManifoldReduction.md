# Center Manifold Reduction

Area `PaperLib.Dynamics.CenterManifoldReduction` of DeepMind's PaperLib: 14 modules, 423 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Attraction` | 24 | Transverse Slaving Equation and Exponential Attraction to Invariant Center Graphs |
| `Evolutionary` | 82 | Evolutionary Slow-Manifold Systems, Sectorial Resolvent Bridges, and Reduction Predicates |
| `Homological` | 29 | Evolutionary Homological Iteration, Extended Tangent Dimension, and Trajectory Tracking |
| `JetApproximation` | 4 | Carr's Jet Approximation Theorem and Local Polynomial Error Bounds |
| `LocalCenterManifold` | 1 | Lyapunov--Perron Center Manifolds, Local Radial Cutoff, and Scalar Heteroclinic Orbits |
| `Localization` | 11 | Cubic-Hermite Radial Cutoff and Hilbert-Space Local `C¹` Center Manifolds |
| `LyapunovPerron` | 22 | Vanderbauwhede--Iooss Center Manifold Existence, Flow Invariance, and Origin Tangency |
| `Smoothness` | 4 | Two-Scale `C¹` Regularity and Global Invariance PDE for Center Manifolds |
| `SpectralSplitting` | 65 | Spectral Trichotomy, Coupled Vector Fields, and Graph Invariance Calculus |
| `WeightedSpace/Basic` | 52 | Two-Sided Exponentially Weighted Curve Spaces |
| `WeightedSpace/CenterDuhamel` | 21 | Center Duhamel and Homogeneous Flow Operators on Exponentially Weighted Spaces |
| `WeightedSpace/HyperbolicGreen` | 20 | Two-Sided Hyperbolic Green's Operator on Exponentially Weighted Spaces |
| `Witnesses/BaseCase` | 42 | Concrete Positive Base-Case Witnesses for Parabolic Slow-Manifold Reduction |
| `Witnesses/Sharpness` | 46 | Sharpness Counterexamples and Auxiliary Predicate Witnesses for Parabolic Slow-Manifold Reduction |

### Transverse Slaving Equation and Exponential Attraction to Invariant Center Graphs

`PaperLib.Dynamics.CenterManifoldReduction.Attraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/Attraction.lean) · 24 public theorems · 1 definitions · 782 lines

Transverse displacement calculus, finite-horizon Duhamel representation, and local/global exponential attraction estimates for trajectories of coupled semilinear differential equations $z' = V(z) = (A_c u + f_c(u, v), A_h v + f_h(u, v))$ near an invariant graph $v = h(u)$ with exponentially decaying hyperbolic linear flow $\|e^{t A_h}\| \le K_h e^{-\alpha t}$.

**Main declarations**

- `Dynamics.transverseSlavingForcing`, `Dynamics.transverseSlavingForcing_def`, `Dynamics.transverseSlavingForcing_apply`, `Dynamics.norm_transverseSlavingForcing_le`: the transverse slaving forcing term driving $w(t) = v(t) - h(u(t))$ and its Lipschitz norm estimate $\|g_w(t)\| \le (L_h + \ell_h L_c) \|w(t)\|$.
- `Dynamics.eq_exp_smul_add_integral_of_hasDerivWithinAt`, `Dynamics.norm_le_mul_exp_of_hasDerivWithinAt_add`: finite-horizon Duhamel identity and integral-Grönwall exponential estimate on $[0, T]$ for inhomogeneous linear differential equations $w' = A_h w + g$ with $\|g(t)\| \le M \|w(t)\|$.
- `Dynamics.hasDerivWithinAt_sub_comp_coupledVectorField`, `Dynamics.hasDerivAt_sub_comp_coupledVectorField`: transverse slaving differential equation $w'(t) = A_h w(t) + g_w(t)$ along trajectories of `Dynamics.coupledVectorField` whenever `Dynamics.invarianceDefect` vanishes.
- `Dynamics.sub_comp_eq_exp_smul_add_integral_transverseSlavingForcing`, `Dynamics.norm_sub_comp_le_exp_of_hasDerivWithinAt`, `Dynamics.eq_comp_of_hasDerivWithinAt_of_eq_zero`, `Dynamics.norm_snd_le_of_coupledVectorField`: local Duhamel representation, local exponential attraction bound $\|v(t) - h(u(t))\| \le K_h e^{-\beta t} \|v(0) - h(u(0))\|$ with $\beta = \alpha - K_h (L_h + \ell_h L_c)$, local positive graph invariance, and vertical confinement estimate on $[0, T]$.
- `Dynamics.norm_sub_comp_le_exp_of_isIntegralCurveOn`, `Dynamics.norm_sub_comp_le_exp_of_hasDerivAt_Icc`, `Dynamics.norm_sub_comp_le_exp_global_Icc`, `Dynamics.norm_sub_comp_le_exp_of_hasDerivWithinAt_Ici`, `Dynamics.norm_sub_comp_le_exp_of_isIntegralCurve`, `Dynamics.tendsto_sub_comp_zero_of_isIntegralCurveOn_Ici`: `IsIntegralCurveOn`, `HasDerivAt`, `LipschitzWith`, global forward-time, and $t \to \infty$ attraction corollaries.
- `Dynamics.planarQuadratic_attraction_of_hasDerivWithinAt`, `Dynamics.planarQuadratic_exists_trajectory_and_attraction`, `Dynamics.coupledLinear_global_attraction`, `Dynamics.planarZero_not_invarianceDefect_and_not_attraction`: positive and negative non-vacuity witnesses on $\mathbb{R} \times \mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for transverse slaving equations, finite-horizon Duhamel representations, and exponential attraction to invariant center graphs. (11 declarations; Chow & Lu 1988)
- *theorem, close match* — Dynamical theorems and characterizations for transverse slaving equations, finite-horizon Duhamel representations, and exponential attraction to invariant center graphs. (11 declarations; Henry 1981)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*; [Chow & Lu 1988](https://doi.org/10.1016/0022-0396(88)90007-1), *Invariant manifolds for flows in Banach spaces*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*


### Evolutionary Slow-Manifold Systems, Sectorial Resolvent Bridges, and Reduction Predicates

`PaperLib.Dynamics.CenterManifoldReduction.Evolutionary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/Evolutionary.lean) · 82 public theorems · 15 definitions · 1,264 lines

Canonical unbundled Banach-space foundations for evolutionary slow-manifold systems $\partial_t j(v) = \mathcal{F}(v, p)$, $\mathcal{B}(v, p) = 0$ over open $U_{\mathrm{adm}} \subseteq U$: parameter-slice neighborhoods, equilibrium regularity and semilinear splitting, dissipative and sectorial slow systems (with $W$-factoring amplitude gauges and elliptic boundary-lifting resolvent smoothing), a (under standard Lean axioms) bridge from bounded `Dynamics.HasFastSpectralGap` to `Dynamics.IsSectorialSlowSystem`, and evolutionary residuals, invariant charts, trajectories, and reduction predicates.

**Main declarations**

- `Dynamics.parameterSliceSet`, `Dynamics.admissibleEquilSet`, `Dynamics.IsSmoothNearEquilSet`, `Dynamics.IsSemilinearNearEquilSet`, `Dynamics.IsSemilinearNearEquilSet.isSmoothNearEquilSet`, `Dynamics.isSemilinearNearEquilSet_of_id_zero`, `Dynamics.IsDissipativeSlowSystem`, `Dynamics.IsSectorialSlowSystem`, `Dynamics.IsDissipativeSlowSystem.exists_resolvent_norm_bound`, `Dynamics.IsDissipativeSlowSystem.not_complex_eigenpair`, `Dynamics.IsSectorialSlowSystem.existsUnique_bordered_resolvent`, `Dynamics.IsSectorialSlowSystem.exists_ampGauge_factor`, `Dynamics.IsSectorialSlowSystem.exists_boundaryLifting_bound`, `Dynamics.isDissipativeSlowSystem_of_hasFastSpectralGap`, `Dynamics.isSectorialSlowSystem_of_hasFastSpectralGap`.
- `Dynamics.evolutionaryTangencyResidual`, `Dynamics.evolutionaryBoundaryResidual`, `Dynamics.IsInvariantEvolutionaryChartOn`, `Dynamics.IsAdmissibleEvolutionaryTrajectory`, `Dynamics.IsAsymptoticSlowChartApprox`, `Dynamics.HasUniformResidualErrorTransfer`, `Dynamics.HasSlowManifoldEmergence`, `Dynamics.HasSlowManifoldResidualApprox`, `Dynamics.IsSlowManifoldReductionChart`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for sectorial evolutionary slow-manifold systems, resolvent bridges, and infinite-dimensional reduction predicates. (12 declarations; Carr & Muncaster 1983)
- *theorem, close match* — Dynamical theorems and characterizations for sectorial evolutionary slow-manifold systems, resolvent bridges, and infinite-dimensional reduction predicates. (12 declarations; Vanderbauwhede & Iooss 1992)
- *theorem, close match* — Dynamical theorems and characterizations for sectorial evolutionary slow-manifold systems, resolvent bridges, and infinite-dimensional reduction predicates. (12 declarations; Carr 1981)

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Carr & Muncaster 1983](https://doi.org/10.1016/0022-0396(83)90078-5), *The application of centre manifolds to amplitude expansions. II. Infinite dimensional problems*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*; [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*


### Evolutionary Homological Iteration, Extended Tangent Dimension, and Trajectory Tracking

`PaperLib.Dynamics.CenterManifoldReduction.Homological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/Homological.lean) · 29 public theorems · 4 definitions · 711 lines

Algebraic and analytic machinery accompanying infinite-dimensional parabolic slow-manifold reduction: extended state-parameter embeddings, equilibrium-locus coverage, extended tangent-space dimension counting, the evolutionary homological operator and nonlinear remainder, exact residual cancellation, adjoint solvability, bordered uniqueness on dissipative slow systems, unique bordered solvability on sectorial slow systems, locally uniform asymptotic order-$k$ lifting, uniform parameter-evaluation bounds, and combined emergence-plus-Grönwall finite-horizon trajectory tracking. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.Dynamics.extendedChartMap`, `PaperLib.Dynamics.admissibleEquilSet_subset_image_extendedChartMap`, `PaperLib.Dynamics.finrank_range_fderiv_extendedChartMap`: extended state-parameter embedding, equilibrium coverage, and extended tangent-space dimension.
- `PaperLib.Dynamics.evolutionaryHomologicalOp`, `PaperLib.Dynamics.SolvesEvolutionaryHomologicalEq`, `PaperLib.Dynamics.evolutionaryHomologicalRemainder`, `PaperLib.Dynamics.evolutionaryTangencyResidual_add_decomposition`, `PaperLib.Dynamics.evolutionaryTangencyResidual_add_eq_remainder`, `PaperLib.Dynamics.SolvesEvolutionaryHomologicalEq.reducedField_eq_of_adjoint`, `PaperLib.Dynamics.IsDissipativeSlowSystem.solvesHomologicalEq_reducedField_eq`, `PaperLib.Dynamics.solvesEvolutionaryHomologicalEq_reducedField_eq`, `PaperLib.Dynamics.solvesEvolutionaryHomologicalEq_chartMap_eq`, `PaperLib.Dynamics.IsSectorialSlowSystem.existsUnique_homological_solution`, `PaperLib.Dynamics.IsSectorialSlowSystem.homological_solution_snd_eq`, `PaperLib.Dynamics.isBigO_evolutionaryTangencyResidual_add`, `PaperLib.Dynamics.isAsymptoticSlowChartApprox_add`: evolutionary homological operator, bordered uniqueness and solvability, and asymptotic order-$k$ lifting.
- `PaperLib.Dynamics.norm_param_sub_le_of_norm_le_one`, `PaperLib.Dynamics.norm_param_sub_le_of_norm_eq_one`, `PaperLib.Dynamics.norm_reduced_approx_trajectory_sub_le`, `PaperLib.Dynamics.norm_trajectory_approx_reduced_le`: uniform parameter-evaluation bounds and Grönwall-plus-emergence finite-horizon trajectory tracking.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for evolutionary homological iteration, extended state-parameter tangent spaces, and slow-manifold trajectory tracking. (6 declarations; Carr & Muncaster 1983)
- *theorem, close match* — Dynamical theorems and characterizations for evolutionary homological iteration, extended state-parameter tangent spaces, and slow-manifold trajectory tracking. (8 declarations; Carr & Muncaster 1983)
- *theorem, close match* — Dynamical theorems and characterizations for evolutionary homological iteration, extended state-parameter tangent spaces, and slow-manifold trajectory tracking. (8 declarations; Vanderbauwhede & Iooss 1992)

**Sources**: [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*; [Carr & Muncaster 1983](https://doi.org/10.1016/0022-0396(83)90077-3), *The application of centre manifolds to amplitude expansions. I. Ordinary differential equations*; [Carr & Muncaster 1983](https://doi.org/10.1016/0022-0396(83)90078-5), *The application of centre manifolds to amplitude expansions. II. Infinite dimensional problems*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*


### Carr's Jet Approximation Theorem and Local Polynomial Error Bounds

`PaperLib.Dynamics.CenterManifoldReduction.JetApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/JetApproximation.lean) · 4 public theorems · 1 definitions · 811 lines

Global jet approximation theorem (`Dynamics.norm_centerManifoldGraph_sub_le_of_invarianceDefect_le`) for the Lyapunov--Perron center manifold graph map `h : Ec → Eh`, together with its contraction hypothesis corollary (`Dynamics.norm_centerManifoldGraph_sub_le_of_invarianceDefect_le_of_le_half`) and local Hilbert-space cubic-Hermite cutoff specializations (`Dynamics.exists_local_c1_centerManifold_jet` and `Dynamics.exists_local_c1_centerManifold_approx`).

**Main declarations**

- `Dynamics.norm_centerManifoldGraph_sub_le_of_invarianceDefect_le`: Carr's jet approximation theorem on real Banach spaces: if `‖u_ξ^*(t)‖ ≤ 2 * Kc * ‖ξ‖ * e^{ν |t|}` and a globally `C¹`, `lφ`-Lipschitz map `φ` with `φ 0 = 0` has `‖invarianceDefect ... φ (fderiv ℝ φ x) x‖` bounded by `M * ‖x‖^q` on `‖x‖ ≤ r₀` and `M₁ * ‖x‖` globally with `ϑq < 1`, then `‖h ξ - φ ξ‖ ≤ Cq * ‖ξ‖^q` and `‖reducedVectorField Ac fc h ξ - reducedVectorField Ac fc φ ξ‖ ≤` `Lc * Cq * ‖ξ‖^q` for all `ξ : Ec`.
- `Dynamics.norm_centerManifoldGraph_sub_le_of_invarianceDefect_le_of_le_half`: specialization where `θ_ν ≤ 1 / 2` supplies the trajectory growth bound `2 * Kc * ‖ξ‖ * e^{ν |t|}` automatically.
- `Dynamics.exists_local_c1_centerManifold_jet`: local Hilbert-space existence of a single `C¹` local center manifold `h` satisfying Carr's `O(‖x‖^q)` bound simultaneously against every local `C¹` approximation `φ₀` with `φ₀ 0 = 0`, `HasFDerivAt φ₀ 0 0`, and `O(‖x‖^q)` defect.
- `Dynamics.exists_local_c1_centerManifold_approx`: local Hilbert-space existence and `O(‖x‖^q)` error bound for an arbitrary local `C¹` approximation `φ₀` with `φ₀ 0 = 0`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for Carr's jet approximation theorem and polynomial invariance-defect error bounds for Lyapunov–Perron center manifold graphs. (2 declarations; Carr 1981)
- *theorem, close match* — Dynamical theorems and characterizations for Carr's jet approximation theorem and polynomial invariance-defect error bounds for Lyapunov–Perron center manifold graphs. (2 declarations; Carr & Muncaster 1983)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*; [Carr & Muncaster 1983](https://doi.org/10.1016/0022-0396(83)90077-3), *The application of centre manifolds to amplitude expansions. I. Ordinary differential equations*


### Lyapunov--Perron Center Manifolds, Local Radial Cutoff, and Scalar Heteroclinic Orbits

`PaperLib.Dynamics.CenterManifoldReduction.LocalCenterManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/LocalCenterManifold.lean) · 1 public theorems · 4 definitions · 835 lines

Global and local Lipschitz center manifold reduction on Banach spaces `Ec × Eh` under standard Lean axioms, together with scalar autonomous heteroclinic connections and witnesses.

**Main declarations**

- `Dynamics.MemExpWeighted.of_bounded`, `Dynamics.ExpWeightedMap.compLipschitz'`, `Dynamics.ExpWeightedMap.lipschitzWith_compLipschitz`: bounded curves and Nemytskii lift.
- `Dynamics.lyapunovPerronCenterMap`, `Dynamics.contractingWith_lyapunovPerronCenterMap`, `Dynamics.globalCenterOrbit`, `Dynamics.globalCenterOrbit_def`, `Dynamics.globalCenterGraphMap`, `Dynamics.globalCenterGraphMap_def`, `Dynamics.hasDerivAt_coupledVectorField_iff_eq_globalCenterOrbit`, `Dynamics.hasDerivAt_coupledVectorField_of_hasDerivAt_reducedVectorField`, `Dynamics.hasFDerivAt_globalCenterGraphMap_zero`: global center manifold, lifting, and tangency.
- `Dynamics.exists_localCenterManifold`: local Lipschitz tangent center manifold via cutoff.
- `Dynamics.exists_heteroclinic_of_pos_on_Ioo`, `Dynamics.exists_heteroclinic_of_neg_on_Ioo`, `Dynamics.exists_planar_center_heteroclinic`, `Dynamics.not_exists_heteroclinic_of_eq_zero_mem_Ioo`: heteroclinic connections and witnesses.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for local and global Lipschitz center manifold reduction via radial cutoff on Banach spaces and scalar heteroclinic orbits. (13 declarations; Vanderbauwhede & Iooss 1992)
- *theorem, close match* — Dynamical theorems and characterizations for local and global Lipschitz center manifold reduction via radial cutoff on Banach spaces and scalar heteroclinic orbits. (14 declarations; Chow & Lu 1988)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*; [Chow & Lu 1988](https://doi.org/10.1016/0022-0396(88)90007-1), *Invariant manifolds for flows in Banach spaces*


### Cubic-Hermite Radial Cutoff and Hilbert-Space Local `C¹` Center Manifolds

`PaperLib.Dynamics.CenterManifoldReduction.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/Localization.lean) · 11 public theorems · 2 definitions · 554 lines

Scalar cubic-Hermite radial cutoff `Dynamics.cubicHermiteCutoff` (`∈ C¹(ℝ, ℝ)`) and local `C¹` center manifold existence on real Hilbert spaces `Ec × Eh` via smooth radial localization and two-scale Lyapunov--Perron theory.

**Main declarations**

- `Dynamics.cubicHermiteCutoff`, `Dynamics.cubicHermiteCutoff_def`, `Dynamics.cubicHermiteCutoff_of_le_one`, `Dynamics.cubicHermiteCutoff_of_four_le`, `Dynamics.cubicHermiteCutoff_of_mem_Icc`, `Dynamics.cubicHermiteCutoff_nonneg`, `Dynamics.cubicHermiteCutoff_le_one`, `Dynamics.hasDerivAt_cubicHermiteCutoff`, `Dynamics.abs_deriv_cubicHermiteCutoff_le`, `Dynamics.contDiff_cubicHermiteCutoff`: scalar cubic-Hermite cutoff `χ₁ : ℝ → ℝ` equal to `1` on `(-∞, 1]` and `0` on `[4, ∞)`, with global derivative bound `|χ₁'| ≤ 1 / 2` and `C¹` regularity.
- `Dynamics.exists_local_c1_centerManifold_on_scales`, `Dynamics.exists_local_c1_centerManifold`: local `C¹` center manifold existence on real Hilbert spaces via cubic-Hermite radial cutoff at prescribed weights `γ < ν < η' < α` (with auxiliary scale allowance `Cextra : ℝ`), producing `r > 0`, globally `C¹` cutoff nonlinearities agreeing with `(fc, fh)` on `{z | ‖z.1‖² + ‖z.2‖² ≤ r²}`, a globally `C¹` graph map `h : Ec → Eh` with `h 0 = 0` and `HasFDerivAt h 0 0`, and an open neighborhood `U` of `0` on which `invarianceDefect Ac Ah fc fh h (fderiv ℝ h x) x = 0`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for smooth cubic-Hermite radial localization and local C¹ center manifold existence on real Hilbert spaces. (5 declarations; Vanderbauwhede & Iooss 1992)
- *theorem, close match* — Dynamical theorems and characterizations for smooth cubic-Hermite radial localization and local C¹ center manifold existence on real Hilbert spaces. (5 declarations; Chow & Lu 1988)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*; [Chow & Lu 1988](https://doi.org/10.1016/0022-0396(88)90007-1), *Invariant manifolds for flows in Banach spaces*


### Vanderbauwhede--Iooss Center Manifold Existence, Flow Invariance, and Origin Tangency

`PaperLib.Dynamics.CenterManifoldReduction.LyapunovPerron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/LyapunovPerron.lean) · 22 public theorems · 4 definitions · 667 lines

Global Lipschitz center manifold existence, complete exponentially bounded trajectory characterization, global flow invariance, equilibrium pinning, and origin tangency via the two-sided exponentially weighted Lyapunov--Perron contraction operator.

**Main declarations**

- `Dynamics.ExpWeightedMap.compLipschitz`, `Dynamics.lipschitzWith_of_contDiff_one_norm_fderiv_le`: weighted composition with Lipschitz maps and `C¹` derivative-bound Lipschitz criterion.
- `Dynamics.lyapunovPerronOp`, `Dynamics.contractingWith_lyapunovPerronOp`, `Dynamics.centerManifoldTrajectory`, `Dynamics.centerManifoldGraph`: the center Lyapunov--Perron operator on `Dynamics.ExpWeightedMap η (Ec × Eh)`, its contraction property with spectral-gap constant `max (Kc * Lc / (η - γ)) (2 * Kh * Lh / (α - η)) < 1`, the unique fixed-point trajectory family `z_ξ^*`, and the center manifold graph map `h ξ := (z_ξ^* 0).2`.
- `Dynamics.norm_centerManifoldTrajectory_sub_le`, `Dynamics.norm_centerManifoldGraph_sub_le`, `Dynamics.hasDerivAt_centerManifoldTrajectory`, `Dynamics.centerManifoldTrajectory_apply_zero`, `Dynamics.eq_centerManifoldTrajectory_iff`, `Dynamics.timeShift_centerManifoldTrajectory`, `Dynamics.centerManifoldTrajectory_mem_centerGraph`, `Dynamics.hasDerivAt_centerManifoldTrajectory_fst`, `Dynamics.centerManifoldTrajectory_zero`, `Dynamics.centerManifoldGraph_zero`, `Dynamics.hasFDerivAt_centerManifoldGraph_zero`: quantitative Lipschitz bounds, global ODE satisfaction, complete `ExpWeightedMap` trajectory characterization, global flow invariance, equilibrium pinning, and origin tangency.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for Vanderbauwhede–Iooss global center manifold existence, flow invariance, and origin tangency via Lyapunov–Perron contractions. (8 declarations; Vanderbauwhede & Iooss 1992)
- *theorem, close match* — Dynamical theorems and characterizations for Vanderbauwhede–Iooss global center manifold existence, flow invariance, and origin tangency via Lyapunov–Perron contractions. (8 declarations; Chow & Lu 1988)

**Sources**: [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*; [Chow & Lu 1988](https://doi.org/10.1016/0022-0396(88)90007-1), *Invariant manifolds for flows in Banach spaces*


### Two-Scale `C¹` Regularity and Global Invariance PDE for Center Manifolds

`PaperLib.Dynamics.CenterManifoldReduction.Smoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/Smoothness.lean) · 4 public theorems · 6 definitions · 1,168 lines

Two-scale `C¹` Fréchet regularity of the Lyapunov--Perron fixed-point trajectory family `ξ ↦ z_ξ^*` into `ExpWeightedMap η' (Ec × Eh)` via the Neumann series `(1 - L_ξ)⁻¹`, scale consistency across `η < η'`, global `C¹` regularity of the center manifold graph map `h : Ec → Eh`, and exact satisfaction of the global invariance PDE `invarianceDefect Ac Ah fc fh h (fderiv ℝ h x) x = 0`.

**Main declarations**

- `Dynamics.castLE_centerManifoldTrajectory`: scale consistency of the fixed-point trajectory family under the weight inclusion `ExpWeightedMap.castLE` for `γ < η < η' < α`.
- `Dynamics.contDiff_centerManifoldTrajectory`: two-scale `C¹` Fréchet regularity of `ξ ↦ z_ξ^*` into `ExpWeightedMap η' (Ec × Eh)`.
- `Dynamics.contDiff_centerManifoldGraph`: global `C¹` regularity of the center manifold graph map `h : Ec → Eh`.
- `Dynamics.invarianceDefect_centerManifoldGraph_eq_zero`: exact global invariance PDE `invarianceDefect Ac Ah fc fh h (fderiv ℝ h x) x = 0` for all `x : Ec`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for two-scale C¹ Fréchet regularity of Lyapunov–Perron fixed points and the global invariance PDE for center manifold graphs. (2 declarations; Vanderbauwhede & Iooss 1992)
- *theorem, close match* — Dynamical theorems and characterizations for two-scale C¹ Fréchet regularity of Lyapunov–Perron fixed points and the global invariance PDE for center manifold graphs. (2 declarations; Chow & Lu 1988)

**Sources**: [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*; [Chow & Lu 1988](https://doi.org/10.1016/0022-0396(88)90007-1), *Invariant manifolds for flows in Banach spaces*


### Spectral Trichotomy, Coupled Vector Fields, and Graph Invariance Calculus

`PaperLib.Dynamics.CenterManifoldReduction.SpectralSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/SpectralSplitting.lean) · 65 public theorems · 8 definitions · 916 lines

Linear spectral trichotomy and nonlinear graph-invariance foundations of center manifold reduction: pairwise coprime factorization $p = p_c p_s p_u$ of nonzero real polynomials across the imaginary axis and open half-planes with three-factor Bézout cofactors, subexponential bounds $\|\exp(t A_c)\| \le K_c e^{\gamma |t|}$ on imaginary-axis spectral subspaces, unconditional finite-dimensional `Dynamics.HasExponentialTrichotomy`, and coupled/reduced vector-field invariance calculus on product spaces $E_c \times E_h$.

**Main declarations**

- `Polynomial.exists_trichotomy_mul_eq`, `Polynomial.exists_bezout_three`, `Polynomial.exists_trichotomy_bezout`: polynomial trichotomy and three-factor Bézout identity.
- `ContinuousLinearMap.exists_norm_exp_smul_le_of_aeval_re_eq_zero`, `ContinuousLinearMap.exists_norm_exp_smul_apply_le_of_aeval_mul_re_eq_zero`: subexponential two-sided norm estimates on imaginary-axis spectral subspaces.
- `Dynamics.HasExponentialTrichotomy`, `Dynamics.HasExponentialTrichotomy.neg`, `Dynamics.HasExponentialTrichotomy.prodMap`, `Dynamics.exists_hasExponentialTrichotomy`: exponential trichotomy predicate, permanence laws, and finite-dimensional existence.
- `Dynamics.coupledVectorField`, `Dynamics.centerGraph`, `Dynamics.localCenterGraph`, `Dynamics.centerGraphHomeomorph`, `Dynamics.centerStraighteningHomeomorph`, `Dynamics.reducedVectorField`, `Dynamics.hasFDerivAt_reducedVectorField_zero`, `Dynamics.invarianceDefect`: coupled/reduced vector fields, graphs, and invariance PDE defect.
- `Dynamics.isIntegralCurveOn_coupledVectorField_of_invarianceDefect_eq_zero`, `Dynamics.isIntegralCurveOn_reducedVectorField_of_mem_centerGraph`, `Dynamics.invarianceDefect_eq_zero_of_hasDerivAt_mem_centerGraph`: lifting, projection, and pointwise PDE necessity for integral curves.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for linear spectral trichotomy across the imaginary axis, coupled center-hyperbolic vector fields, and graph invariance calculus. (12 declarations; Haragus & Iooss 2010)
- *theorem, close match* — Dynamical theorems and characterizations for linear spectral trichotomy across the imaginary axis, coupled center-hyperbolic vector fields, and graph invariance calculus. (12 declarations; Vanderbauwhede & Iooss 1992)
- *theorem, close match* — Dynamical theorems and characterizations for linear spectral trichotomy across the imaginary axis, coupled center-hyperbolic vector fields, and graph invariance calculus. (12 declarations; Henry 1981)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*


### Two-Sided Exponentially Weighted Curve Spaces

`PaperLib.Dynamics.CenterManifoldReduction.WeightedSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/WeightedSpace/Basic.lean) · 52 public theorems · 8 definitions · 562 lines

Two-sided exponentially weighted Banach spaces `C_η(ℝ, X)` (`Dynamics.ExpWeightedMap`) of continuous curves with growth rate `η ∈ ℝ`, equipped with the weighted supremum norm `‖γ‖ = sup_{t ∈ ℝ} e^{-η |t|} ‖γ t‖`, together with their linear isometric equivalences, structural continuous linear maps, and strict scale separation.

**Main declarations**

- `Dynamics.MemExpWeighted`, `Dynamics.exists_memExpWeighted_and_not_memExpWeighted`: predicate for continuous curves `γ : ℝ → X` with bounded `e^{-η |t|} ‖γ t‖`, closure properties, monotonicity in `η`, and strict scale separation on nontrivial normed spaces.
- `Dynamics.ExpWeightedMap`, `Dynamics.ExpWeightedMap.mkOfBound`: bundled space `C_η(ℝ, X)` with weighted supremum norm `‖γ‖ = sup_{t ∈ ℝ} e^{-η |t|} ‖γ t‖` and Banach space instances.
- `Dynamics.ExpWeightedMap.toWeightedBCF`, `Dynamics.ExpWeightedMap.prodLinearIsometryEquiv`, `Dynamics.ExpWeightedMap.evalZeroCLM`, `Dynamics.ExpWeightedMap.castLE`, `Dynamics.ExpWeightedMap.timeShift`: linear isometric equivalences and structural CLMs.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for two-sided exponentially weighted Banach curve spaces C_η(ℝ, X), weighted supremum norms, and Nemytskii Lipschitz operators. (18 declarations; Vanderbauwhede & Iooss 1992)
- *theorem, close match* — Dynamical theorems and characterizations for two-sided exponentially weighted Banach curve spaces C_η(ℝ, X), weighted supremum norms, and Nemytskii Lipschitz operators. (18 declarations; Chow & Lu 1988)

**Sources**: [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*; [Chow & Lu 1988](https://doi.org/10.1016/0022-0396(88)90007-1), *Invariant manifolds for flows in Banach spaces*


### Center Duhamel and Homogeneous Flow Operators on Exponentially Weighted Spaces

`PaperLib.Dynamics.CenterManifoldReduction.WeightedSpace.CenterDuhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/WeightedSpace/CenterDuhamel.lean) · 21 public theorems · 3 definitions · 349 lines

The center Duhamel integral (`Dynamics.centerDuhamelIntegral`), the homogeneous flow operator (`Dynamics.centerHomogeneousCLM`), and the center Duhamel operator (`Dynamics.centerDuhamelCLM`) on exponentially weighted Banach curve spaces `C_η(ℝ, E_c)` (`Dynamics.ExpWeightedMap`), together with the sharp `K_c / (η - γ)` weighted operator norm bound, everywhere ODE differentiability `u' = A_c u + f`, and the variation-of-constants characterization in `C_η(ℝ, E_c)` for `γ < η`.

**Main declarations**

- `Dynamics.centerDuhamelIntegral`, `Dynamics.norm_centerDuhamelIntegral_le`, `Dynamics.exp_neg_mul_norm_centerDuhamelIntegral_le`, `Dynamics.hasDerivAt_centerDuhamelIntegral`, `Dynamics.continuous_centerDuhamelIntegral`: center Duhamel integral, sharp `K_c / (η - γ)` weighted estimate, ODE differentiability, and continuity.
- `Dynamics.centerHomogeneousCLM`, `Dynamics.norm_centerHomogeneousCLM_le`, `Dynamics.hasDerivAt_centerHomogeneousCLM`: homogeneous center evolution operator `E_c →L[ℝ] C_η(ℝ, E_c)` with norm bound `K_c` for `γ ≤ η`.
- `Dynamics.centerDuhamelCLM`, `Dynamics.norm_centerDuhamelCLM_le`, `Dynamics.hasDerivAt_centerDuhamelCLM`, `Dynamics.eq_centerHomogeneousCLM_add_centerDuhamelCLM_iff`: center Duhamel operator on `C_η(ℝ, E_c)` with operator norm bound `K_c / (η - γ)` and variation-of-constants characterization for `γ < η`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for center Duhamel integrals and homogeneous flow operators on two-sided exponentially weighted Banach curve spaces. (9 declarations; Vanderbauwhede & Iooss 1992)
- *theorem, close match* — Dynamical theorems and characterizations for center Duhamel integrals and homogeneous flow operators on two-sided exponentially weighted Banach curve spaces. (9 declarations; Chow & Lu 1988)

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*; [Chow & Lu 1988](https://doi.org/10.1016/0022-0396(88)90007-1), *Invariant manifolds for flows in Banach spaces*


### Two-Sided Hyperbolic Green's Operator on Exponentially Weighted Spaces

`PaperLib.Dynamics.CenterManifoldReduction.WeightedSpace.HyperbolicGreen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/WeightedSpace/HyperbolicGreen.lean) · 20 public theorems · 2 definitions · 533 lines

The two-sided hyperbolic Green's integral (`Dynamics.hyperbolicGreenIntegral`) and continuous linear operator (`Dynamics.hyperbolicGreenCLM`) on exponentially weighted Banach curve spaces `C_η(ℝ, E_h)` (`Dynamics.ExpWeightedMap`), together with stable/unstable Bochner integrability, the sharp `2 K_h / (α - η)` weighted operator norm bound, everywhere ODE differentiability `v' = A_h v + g`, and unique solvability in `C_η(ℝ, E_h)` for `0 ≤ η < α`.

**Main declarations**

- `Dynamics.hyperbolicGreenIntegral`, `Dynamics.apply_hyperbolicGreenIntegral`: two-sided hyperbolic Green's integral and spectral projection identity under an idempotent commuting projection `Ps`.
- `Dynamics.integrableOn_hyperbolicGreen_stable`, `Dynamics.integrableOn_hyperbolicGreen_unstable`, `Dynamics.norm_setIntegral_hyperbolicGreen_stable_le`, `Dynamics.norm_setIntegral_hyperbolicGreen_unstable_le`, `Dynamics.norm_hyperbolicGreenIntegral_le`, `Dynamics.exp_neg_mul_norm_hyperbolicGreenIntegral_le`: stable and unstable Bochner integrability and sharp `2 K_h / (α - η)` weighted estimates for `0 ≤ η < α`.
- `Dynamics.hasDerivAt_hyperbolicGreenIntegral`, `Dynamics.continuous_hyperbolicGreenIntegral`: everywhere ODE differentiability and continuity of the Green's integral.
- `Dynamics.hyperbolicGreenCLM`, `Dynamics.norm_hyperbolicGreenCLM_le`, `Dynamics.hasDerivAt_hyperbolicGreenCLM`: continuous linear Green's operator on `C_η(ℝ, E_h)` with operator norm bound `2 K_h / (α - η)`.
- `Dynamics.eq_zero_of_exp_smul_mem_expWeighted`, `Dynamics.eq_hyperbolicGreenCLM_iff`: triviality of two-sided exponentially bounded homogeneous orbits and unique solvability of `v' = A_h v + g` in `C_η(ℝ, E_h)`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for two-sided hyperbolic Green's integrals and bounded linear Green's operators on exponentially weighted curve spaces. (9 declarations; Vanderbauwhede & Iooss 1992)
- *theorem, close match* — Dynamical theorems and characterizations for two-sided hyperbolic Green's integrals and bounded linear Green's operators on exponentially weighted curve spaces. (9 declarations; Chow & Lu 1988)

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*; [Chow & Lu 1988](https://doi.org/10.1016/0022-0396(88)90007-1), *Invariant manifolds for flows in Banach spaces*


### Concrete Positive Base-Case Witnesses for Parabolic Slow-Manifold Reduction

`PaperLib.Dynamics.CenterManifoldReduction.Witnesses.BaseCase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/Witnesses/BaseCase.lean) · 42 public theorems · 14 definitions · 840 lines

Base-case (under standard Lean axioms) witnesses for sectorial evolutionary slow-manifold reduction:

- Unconditional $C^m$ slow-manifold reduction charts on a nonlinear boundary-coupled sectorial system ($j(u, (y, z)) = (u, y)$, $\Phi(u, p) = (u, (p u^2, 2 p u^2))$).
- Unconditional $C^m$ slow-manifold reduction charts on a nonzero-slow-drift bounded sectorial system ($\dot u = p$, $\dot y = -y$, $g(u, p) = p \ne 0$).

**Main declarations**

- Boundary-coupled witness: `Dynamics.coupledSlowDomainEmbed`, `Dynamics.coupledSlowEvolutionOp`, `Dynamics.coupledSlowBoundaryOp`, `Dynamics.coupledSlowAmpGauge`, `Dynamics.coupledSlowSpectralProj`, `Dynamics.coupledSlowEquilEmbed`, `Dynamics.coupledSlowLinearOp`, `Dynamics.coupledSlowChartMap`, `Dynamics.coupledSlowReducedField`, `Dynamics.isSectorialSlowSystem_coupledSlow`, `Dynamics.isSmoothNearEquilSet_coupledSlow`, `Dynamics.isSemilinearNearEquilSet_coupledSlow`, `Dynamics.isInvariantEvolutionaryChartOn_coupledSlow`, `Dynamics.hasSlowManifoldEmergence_coupledSlow`, `Dynamics.hasSlowManifoldResidualApprox_coupledSlow`, `Dynamics.isSlowManifoldReductionChart_coupledSlow`.
- Nonzero-slow-drift witness: `Dynamics.driftSlowEvolutionOp`, `Dynamics.driftSlowLinearOp`, `Dynamics.driftSlowChartMap`, `Dynamics.driftSlowReducedField`, `Dynamics.driftSlowReducedField_ne_zero`, `Dynamics.hasFastSpectralGap_driftSlow`, `Dynamics.isSectorialSlowSystem_driftSlow`, `Dynamics.isSmoothNearEquilSet_driftSlow`, `Dynamics.isSemilinearNearEquilSet_driftSlow`, `Dynamics.isInvariantEvolutionaryChartOn_driftSlow`, `Dynamics.hasSlowManifoldEmergence_driftSlow`, `Dynamics.hasSlowManifoldResidualApprox_driftSlow`, `Dynamics.isSlowManifoldReductionChart_driftSlow`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for concrete boundary-coupled sectorial parabolic slow-manifold reduction charts and base-case witnesses. (8 declarations; Carr & Muncaster 1983)
- *theorem, close match* — Dynamical theorems and characterizations for concrete boundary-coupled sectorial parabolic slow-manifold reduction charts and base-case witnesses. (8 declarations; Vanderbauwhede & Iooss 1992)

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Haragus & Iooss 2010](https://doi.org/10.1007/978-0-85729-112-7), *Local Bifurcations, Center Manifolds, and Normal Forms in Infinite-Dimensional Dynamical Systems*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-0557-5), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Carr & Muncaster 1983](https://doi.org/10.1016/0022-0396(83)90078-5), *The application of centre manifolds to amplitude expansions. II. Infinite dimensional problems*; [Vanderbauwhede & Iooss 1992](https://doi.org/10.1007/978-3-642-61243-5_4), *Center Manifold Theory in Infinite Dimensions*


### Sharpness Counterexamples and Auxiliary Predicate Witnesses for Parabolic Slow-Manifold Reduction

`PaperLib.Dynamics.CenterManifoldReduction.Witnesses.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CenterManifoldReduction/Witnesses/Sharpness.lean) · 46 public theorems · 7 definitions · 631 lines

Under standard Lean axioms, hypothesis-sharpness counterexamples and auxiliary predicate separation witnesses for sectorial evolutionary slow-manifold reduction:

- Five sharpness counterexamples: zero fast dissipation, spiral/oscillatory fast modes ($\pm i$, $1 \pm 2 i$), discontinuous forcing on a sectorial system, overdetermined boundary $\mathcal{B}((u, y), p) = p$, and underdetermined domain embedding $j(v) = (v, 0)$.
- Six separating witnesses for chart invariance, admissible trajectories, order-$1$ vs. order-$2$ residual accuracy and uniform transfer, homological solvability, and tilted gauges.

**Main declarations**

- Sharpness counterexamples: `Dynamics.not_isDissipativeSlowSystem_degenFast`, `Dynamics.not_isSectorialSlowSystem_degenFast`, `Dynamics.spiralFastEvolutionOp`, `Dynamics.spiralFastLinearOp`, `Dynamics.not_isDissipativeSlowSystem_spiralFast`, `Dynamics.not_isDissipativeSlowSystem_oscillatoryCenter`, `Dynamics.existsUnique_oscillatoryCenter_fast`, `Dynamics.not_isDissipativeSlowSystem_unstableSpiral`, `Dynamics.nonsmoothSlowEvolutionOp`, `Dynamics.isSectorialSlowSystem_nonsmoothSlow`, `Dynamics.not_isSmoothNearEquilSet_nonsmoothSlow`, `Dynamics.not_exists_continuous_invariantChart_nonsmoothSlow`, `Dynamics.isDissipativeSlowSystem_incompBoundary`, `Dynamics.isSmoothNearEquilSet_incompBoundary`, `Dynamics.not_isSectorialSlowSystem_incompBoundary`, `Dynamics.not_exists_invariantChart_incompBoundary`, `Dynamics.isDissipativeSlowSystem_underdeterminedDomain`, `Dynamics.isSmoothNearEquilSet_underdeterminedDomain`, `Dynamics.not_isSectorialSlowSystem_underdeterminedDomain`, `Dynamics.not_exists_invariantChart_underdeterminedDomain`.
- Auxiliary witnesses: `Dynamics.flatEquilChartMap`, `Dynamics.not_isInvariantEvolutionaryChartOn_flatEquilChart`, `Dynamics.not_hasSlowManifoldEmergence_flatEquilChart`, `Dynamics.not_hasSlowManifoldResidualApprox_flatEquilChart`, `Dynamics.not_isSlowManifoldReductionChart_flatEquilChart`, `Dynamics.coupledSlowRelaxingTrajectory`, `Dynamics.isAdmissibleEvolutionaryTrajectory_coupledSlowRelaxing`, `Dynamics.not_isAdmissibleEvolutionaryTrajectory_flatConst`, `Dynamics.isAsymptoticSlowChartApprox_flatEquilChart_one`, `Dynamics.not_isAsymptoticSlowChartApprox_flatEquilChart_two`, `Dynamics.hasUniformResidualErrorTransfer_coupledSlow_flatEquil_one`, `Dynamics.not_hasUniformResidualErrorTransfer_flatEquil_coupledSlow_two`, `Dynamics.firstOrderCoupledCorrMap`, `Dynamics.solvesEvolutionaryHomologicalEq_firstOrderCoupled`, `Dynamics.not_solvesEvolutionaryHomologicalEq_zero_coupledSlow`, `Dynamics.tiltedGaugeAmpGauge`, `Dynamics.isSectorialSlowSystem_tiltedGauge`, `Dynamics.tiltedGaugeAmpGauge_fastVec_eq_zero`, `Dynamics.tiltedGaugeAmpGauge_linearOp_fastVec_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for hypothesis-sharpness counterexamples and spectral-gap separation witnesses for parabolic slow-manifold reduction. (16 declarations; Carr & Muncaster 1983)
- *theorem, close match* — Dynamical theorems and characterizations for hypothesis-sharpness counterexamples and spectral-gap separation witnesses for parabolic slow-manifold reduction. (16 declarations; Bates, Lu & Zeng 1998)

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Carr 1981](https://doi.org/10.1007/978-1-4612-5929-9), *Applications of Centre Manifold Theory*; [Carr & Muncaster 1983](https://doi.org/10.1016/0022-0396(83)90078-5), *The application of centre manifolds to amplitude expansions. II. Infinite dimensional problems*; [Bates, Lu & Zeng 1998](https://doi.org/10.1090/memo/0645), *Existence and persistence of invariant manifolds for semiflows in Banach space*


