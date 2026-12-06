# Performative

Area `PaperLib.Optimization.Performative` of DeepMind's PaperLib: 8 modules, 273 public theorems, 27 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Clipped` | 41 | Clipped Performative Gradient Operators, Total-Variation Sensitivity, and Step-Size Recurrences |
| `Equilibrium` | 45 | Function-Gap Sensitivity and Composite Performative Equilibrium |
| `LinearDualExistence` | 37 | Linear-Constraint KKT Existence and Canonical Constrained Minimizers |
| `LinearDualSensitivity` | 57 | Linear-Constraint RHS Sensitivity and Lagrange Dual Regularity |
| `PrimalDualContraction` | 13 | Primal–Dual Performative Contraction Dynamics and Stochastic Convergence |
| `SaddlePoint` | 19 | Performative Saddle-Point Equilibria on Product Hilbert Spaces |
| `Sensitivity` | 30 | Performative Distribution Sensitivity and Parametric Minimizer Stability |
| `Stability` | 31 | Performative Risk, Performative Stability, and Repeated Risk Minimization Contraction |

### Clipped Performative Gradient Operators, Total-Variation Sensitivity, and Step-Size Recurrences

`PaperLib.Optimization.Performative.Clipped` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Performative/Clipped.lean) · 41 public theorems · 3 definitions · 868 lines

Flags: 1 formalization caveat

Reusable infrastructure for clipped stochastic and performative optimization on real normed and inner product spaces, total-variation distribution sensitivity, performative stability, smoothness descent, and time-varying contraction step-size recurrences:

1. **Normed-space gradient clipping (`Performative.clipVec`)**: radius-`c` norm-projection `min 1 (c / ‖v‖) • v`, with complete `_def`, `@[simp, grind =]` boundary values, norm and clipping-error bounds, real scalar clamping equivalence, continuity, Borel measurability, Bochner integrability preservation, and expected clipping bias under a.e. norm bounds.
2. **Performative stability and stationary stability (`Performative.IsPerformativeStableOn`, `Performative.IsStationaryPerformativeStable`)**: stationary fixed-point definitions, bridges to `Performative.IsFirstOrderOptimalOn`, projected-gradient fixed points via `Optimization.metricProj`, unconstrained stationarity, and uniqueness under `β * L < μ`.
3. **Smoothness descent, strong-convexity monotonicity, and joint performative gradient continuity**: quadratic tangent upper bound (`smooth_quadratic_upper_bound`), strong-convexity gradient inner-product monotonicity (`strongConvexOn_grad_inner_le`), and joint parameter-plus- distribution Lipschitzness of expected gradients (`norm_expectedGrad_sub_le`, `norm_expectedGrad_diag_sub_le`).
4. **Total-variation distribution sensitivity (`Performative.IsTVSensitive`)**: sensitivity in half of Mathlib's `MeasureTheory.tvDist`, monotonicity, constant maps, and bounded-expectation perturbation bounds via `ProbabilityTheory.abs_integral_sub_integral_le_mul_tvDist`.
5. **Contraction step-size recurrences and separation witnesses**: unrolled linear recurrences, telescoping step-size weights (`mul_sum_mul_prod_one_sub_eq`, `sum_mul_prod_one_sub_le`), weighted power-sum contraction bounds (`sum_pow_mul_prod_one_sub_le`), sharpness counterexample for `γ ^ p` ratios (`exists_sum_pow_mul_prod_violation_of_pow_ratio`), and positive/negative witnesses (`exists_clipVec_strict_bias`, `exists_isTVSensitive_and_not`).

**Main declarations**

- `Performative.clipVec`, `Performative.clipVec_def`, `Performative.clipVec_zero`, `Performative.clipVec_zero_threshold`, `Performative.clipVec_eq_self_of_norm_le`, `Performative.clipVec_eq_smul_of_le_norm`, `Performative.norm_clipVec_eq_min`, `Performative.norm_clipVec_le`, `Performative.norm_clipVec_le_norm`, `Performative.norm_clipVec_sub_self`, `Performative.norm_clipVec_sub_self_le`, `Performative.clipVec_real_eq`, `Performative.continuous_clipVec`, `Performative.measurable_clipVec`, `Performative.integrable_clipVec`, `Performative.norm_integral_clipVec_sub_le`.
- `Performative.IsStationaryPerformativeStable`, `Performative.isStationaryPerformativeStable_def`, `Performative.isStationaryPerformativeStable_iff`, `Performative.IsPerformativeStableOn.isFirstOrderOptimalOn`, `Performative.IsPerformativeStableOn.metricProj_sub_smul_eq_self`, `Performative.IsPerformativeStableOn.isStationaryPerformativeStable_of_univ`, `Performative.IsPerformativeStableOn.unique`.
- `Performative.smooth_quadratic_upper_bound`, `Performative.strongConvexOn_grad_inner_le`, `Performative.norm_expectedGrad_sub_le`, `Performative.norm_expectedGrad_diag_sub_le`.
- `Performative.IsTVSensitive`, `Performative.isTVSensitive_def`, `Performative.isTVSensitive_iff`, `Performative.IsTVSensitive.nonneg`, `Performative.IsTVSensitive.half_tvDist_le`, `Performative.IsTVSensitive.tvDist_le`, `Performative.isTVSensitive_const`, `Performative.IsTVSensitive.mono`, `Performative.abs_integral_sub_integral_le_of_isTVSensitive`.
- `Performative.unroll_linear_recurrence`, `Performative.unroll_linear_recurrence_Icc`, `Performative.mul_sum_mul_prod_one_sub_eq`, `Performative.sum_mul_prod_one_sub_le`, `Performative.sum_pow_mul_prod_one_sub_le`, `Performative.exists_sum_pow_mul_prod_violation_of_pow_ratio`, `Performative.exists_clipVec_strict_bias`, `Performative.exists_isTVSensitive_and_not`.

**Sources**: [Nohadani & Sharma 2018](https://doi.org/10.1137/17m1110560), *Optimization under Decision-Dependent Uncertainty*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*


### Function-Gap Sensitivity and Composite Performative Equilibrium

`PaperLib.Optimization.Performative.Equilibrium` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Performative/Equilibrium.lean) · 45 public theorems · 2 definitions · 1,287 lines

Flags: 1 formalization caveat

This module develops reusable infrastructure for performative optimization equilibria and function-gap sensitivity across shifting probability distributions and composite objectives `f x y + r y` on real inner product, Hilbert, and finite-dimensional normed spaces:

- **Function-gap sensitivity**: mean-value bounds on `|(f₁ y - f₁ x) - (f₂ y - f₂ x)|` under segmentwise gradient bounds (`abs_sub_sub_sub_le_of_hasFDerivAt`), together with `1`-Wasserstein and `ε`-sensitive distribution specializations (`abs_integral_sub_sub_integral_sub_le_of_wassersteinEDist_le`, `abs_integral_sub_sub_integral_sub_le_of_isEpsilonSensitive`).
- **Composite performative equilibrium & stability**: `Performative.IsCompositeEquilibrium`, Fermat necessary optimality without convexity of the smooth term (`neg_mem_subdifferential_of_forall_erealCompositeObj_le`), composite quadratic growth, and composite minimizer perturbation without convexity of `f₂` (`norm_sub_le_of_forall_erealCompositeObj_le`).
- **Banach contraction existence & linear convergence**: the best-response map `compositeBestResp`, `ContractingWith` of `TauCeti.proxGradStep` and `compositeBestResp`, global existence and uniqueness of composite performative equilibria under `M < α` and `β * ε < α`, and linear convergence of repeated minimization iterates at rate `(M / α) ^ t` (and `(β * ε / α) ^ t`).
- **Compact convex existence via Kakutani**: equilibrium existence for jointly continuous fiberwise-convex objectives on nonempty compact convex sets (`exists_isMinOn_of_continuousOn_convexOn`) and its expected-loss specializations using `ε`-sensitivity.
- **Nontrivial separation & sharpness witnesses**: positive quadratic equilibrium witness on `ℝ`, nonexistence sharpness witness at `ε * β / α = 1`, and compact non-lsc counterexample.

**Main declarations**

- `Performative.abs_sub_sub_sub_le_of_hasFDerivAt`, `Performative.abs_integral_sub_sub_integral_sub_le_of_wassersteinEDist_le`, `Performative.abs_integral_sub_sub_integral_sub_le_of_isEpsilonSensitive`.
- `Performative.IsCompositeEquilibrium`, `Performative.isCompositeEquilibrium_def`, `Performative.isCompositeEquilibrium_iff`, `Performative.IsCompositeEquilibrium.ne_bot`, `Performative.IsCompositeEquilibrium.ne_top`, `Performative.IsCompositeEquilibrium.le`, `Performative.isCompositeEquilibrium_zero_right_iff`, `Performative.isCompositeEquilibrium_ite_iff`.
- `Performative.neg_mem_subdifferential_of_forall_erealCompositeObj_le`, `Performative.compositeObj_add_half_mul_norm_sq_le`, `Performative.eq_of_forall_erealCompositeObj_le_of_strongConvexOn`, `Performative.norm_sub_le_of_forall_erealCompositeObj_le`.
- `Performative.compositeBestResp`, `Performative.compositeBestResp_def`, `Performative.contractingWith_proxGradStep`, `Performative.existsUnique_forall_erealCompositeObj_le`, `Performative.isCompositeEquilibrium_iff_compositeBestResp_eq`, `Performative.contractingWith_compositeBestResp`, `Performative.existsUnique_isCompositeEquilibrium`, `Performative.dist_iterate_compositeBestResp_le`, `Performative.tendsto_iterate_compositeBestResp`, `Performative.contractingWith_compositeBestResp_expected_loss`, `Performative.existsUnique_isCompositeEquilibrium_expected_loss`, `Performative.dist_iterate_compositeBestResp_expected_loss_le`, `Performative.tendsto_iterate_compositeBestResp_expected_loss`.
- `Performative.exists_isMinOn_of_continuousOn_convexOn`, `Performative.continuousOn_uncurry_integral_of_isEpsilonSensitive`, `Performative.exists_isMinOn_expected_loss_of_continuousOn`, `Performative.exists_isMinOn_expected_loss_of_isEpsilonSensitive`.
- `Performative.exists_isCompositeEquilibrium_real_quadratic`, `Performative.not_exists_isCompositeEquilibrium_dirac_shift`, `Performative.not_exists_isCompositeEquilibrium_non_lsc_compact`, `Performative.exists_nontrivial_isCompositeEquilibrium_and_not`.

**Sources**: [Nohadani & Sharma 2018](https://doi.org/10.1137/17m1110560), *Optimization under Decision-Dependent Uncertainty*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Linear-Constraint KKT Existence and Canonical Constrained Minimizers

`PaperLib.Optimization.Performative.LinearDualExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Performative/LinearDualExistence.lean) · 37 public theorems · 2 definitions · 786 lines

Unconditional primal-dual existence, Slater feasibility, and selector-free parametric stability for linearly constrained strongly convex optimization `min { f x | G x ≤ v }` on a real Hilbert space `E`, where `G : E →L[ℝ] EuclideanSpace ℝ (Fin m)` satisfies `Performative.IsCoerciveRowRank G w`.

**Main declarations**

- `Performative.strongConvexOn_linearLagrangian`, `Performative.existsUnique_isMinOn_linearLagrangian_of_lsc`, `Performative.existsUnique_isMinOn_linearLagrangian`, `Performative.lagrangianMin`, `Performative.lagrangianMin_def`, `Performative.isMinOn_lagrangianMin_of_lsc`, `Performative.isMinOn_lagrangianMin`, `Performative.eq_lagrangianMin_of_isMinOn`, `Performative.lagrangianMin_eq_of_isMinOn`, `Performative.grad_add_adjoint_eq_zero_of_isMinOn_linearLagrangian`: unconstrained strongly convex Lagrangian attainment and canonical minimizer `lagrangianMin`.
- `Performative.lagrangeDualFun_eq_linearLagrangian_lagrangianMin`, `Performative.norm_lagrangianMin_sub_lagrangianMin_le`, `Performative.norm_lagrangeDualGrad_lagrangianMin_sub_le`, `Performative.hasFDerivAt_lagrangeDualFun_lagrangianMin`, `Performative.continuous_lagrangeDualFun`, `Performative.strongConvexOn_neg_lagrangeDualFun_of_strongConvex`, `Performative.lagrangeDualFun_le_tangent_sub_sq_lagrangianMin`: selector-free Lagrange dual Danskin differentiability, smoothness, and strong concavity.
- `Performative.IsCoerciveRowRank.nontrivial`, `Performative.IsCoerciveRowRank.surjective`, `Performative.exists_strict_mem_linearIneqSet_of_isCoerciveRowRank`, `Performative.linearIneqSet_nonempty_of_isCoerciveRowRank`, `Performative.exists_isLinearKKTPair_of_strongConvexOn`, `Performative.existsUnique_isLinearKKTPair_of_strongConvexOn`, `Performative.existsUnique_dual_isLinearKKTPair_of_isMinOn`: surjectivity, strict Slater points, and unconditional KKT primal-dual existence and uniqueness without gradient Lipschitzness.
- `Performative.existsUnique_isMinOn_linearIneqSet_of_lsc`, `Performative.existsUnique_isMinOn_linearIneqSet`, `Performative.linearConstrainedMin`, `Performative.linearConstrainedMin_def`, `Performative.linearConstrainedMin_mem`, `Performative.isMinOn_linearConstrainedMin`, `Performative.eq_linearConstrainedMin_of_isMinOn`, `Performative.linearConstrainedMin_eq_of_isMinOn`, `Performative.existsUnique_isLinearKKTPair_linearConstrainedMin`, `Performative.norm_linearConstrainedMin_sub_le`, `Performative.continuous_linearConstrainedMin`, `Performative.opNorm_fderiv_linearConstrainedMin_le`: canonical linearly constrained minimizer and selector-free RHS sensitivity.
- `Performative.exists_empty_linearIneqSet_of_not_isCoerciveRowRank`, `Performative.exists_unboundedBelow_linearLagrangian_of_not_strongConvex`, `Performative.exists_nonunique_dual_of_not_isCoerciveRowRank`: sharpness and failure witnesses when coercivity or strong convexity is omitted.

**Sources**: [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*


### Linear-Constraint RHS Sensitivity and Lagrange Dual Regularity

`PaperLib.Optimization.Performative.LinearDualSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Performative/LinearDualSensitivity.lean) · 57 public theorems · 9 definitions · 981 lines

Flags: 1 formalization caveat

Convex optimization sensitivity for linear inequality constraints `G x ≤ v` on a real Hilbert space `E`, where `G : E →L[ℝ] EuclideanSpace ℝ (Fin m)` has Hilbert adjoint `G.adjoint : EuclideanSpace ℝ (Fin m) →L[ℝ] E`. Develops linear inequality feasible sets, nonnegative-orthant projections, full-row-rank coercivity with real matrix Gram bridges, KKT characterizations and LICQ dual uniqueness, quantitative RHS primal–dual sensitivity with a 2D proper-subspace counterexample, and Lagrange dual Fenchel-conjugate representation, Danskin differentiability, smoothness, strong concavity, and weak/strong duality.

**Main declarations**

- `Performative.linearIneqSet`, `Performative.nonnegOrthant`, `Performative.posPartProj`: feasible sets, nonnegative orthant, and `1`-Lipschitz positive-part projection API.
- `Performative.IsCoerciveRowRank`, `Performative.matrixToEuclideanCLM`, `Performative.IsCoerciveRowRank.of_matrix_gram_bound`, `Performative.IsCoerciveRowRank.exists_of_posDef_gram`: coercive row rank and matrix Gram bridges.
- `Performative.IsLinearKKTPair`, `Performative.IsLinearKKTPair.isMinOn`, `Performative.IsLinearKKTPair.isMinOn_lagrangian`, `Performative.IsLinearKKTPair.unique_dual`, `Performative.IsLinearKKTPair.posPartProj_fixedPoint_iff`: linear KKT pairs, optimality, LICQ dual uniqueness, and orthant fixed-point equivalence.
- `Performative.norm_dual_sub_le_of_isLinearKKTPair_rhs`, `Performative.norm_primal_sub_le_of_isLinearKKTPair_rhs`, `Performative.opNorm_fderiv_le_of_lipschitz`, `Performative.exists_properSubspace_rhsSensitivity_violation`: quantitative RHS primal–dual sensitivity and 2D proper-subspace sharpness counterexample.
- `Performative.linearLagrangian`, `Performative.lagrangeDualFun`, `Performative.lagrangeDualGrad`, `Performative.lagrangeDualFun_eq_neg_fenchelConjugate`, `Performative.neg_adjoint_mem_subdifferential_iff_isMinOn_lagrangian`, `Performative.norm_lagrangianMin_sub_le`, `Performative.hasFDerivAt_lagrangeDualFun`, `Performative.norm_lagrangeDualGrad_sub_le`, `Performative.strongConvexOn_neg_lagrangeDualFun`, `Performative.lagrangeDualFun_le_tangent_sub_sq`, `Performative.lagrangeDualFun_le_of_mem_linearIneqSet`, `Performative.lagrangeDualFun_eq_of_isLinearKKTPair`, `Performative.exists_isCoerciveRowRank_and_not`: Lagrange dual regularity, Fenchel/subdifferential bridges, duality, and separation witnesses.

**Sources**: [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Danskin 1966](https://doi.org/10.1137/0114053), *The Theory of Max-Min, with Applications*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Primal–Dual Performative Contraction Dynamics and Stochastic Convergence

`PaperLib.Optimization.Performative.PrimalDualContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Performative/PrimalDualContraction.lean) · 13 public theorems · 1 definitions · 622 lines

Develops projected primal–dual gradient contraction in performative saddle-point optimization, building on `PaperLib.Optimization.Performative.SaddlePoint`:

- **Arbitrary-stepsize projected contraction**: `norm_hilbertProjection_sub_smul_le_of_stepsize`, the performative contraction factor `performativeContractionFactor`, the strict-contraction stepsize threshold `performativeContractionFactor_lt_one`, and deterministic/misspecified step bounds (`norm_hilbertProjection_sub_smul_vector_le`, `norm_projectedPerformativeStep_sub_le`).
- **Perturbed geometric recurrences and stochastic convergence**: explicit bounds, `BddAbove`, and `Filter.limsup` convergence for perturbed contraction sequences (`perturbedContraction_le_of_recurrence`, `bddAbove_range_of_perturbedContraction`, `limsup_le_of_perturbedContraction`), bridged to stochastic iterates via regular conditional distributions `ProbabilityTheory.condDistrib` (`integral_norm_succ_sub_le_of_condDistrib`, `limsup_integral_norm_le_of_condDistrib`).
- **Non-vacuity and sharpness witnesses**: concrete quadratic-bilinear Dirac performative saddle games on `WithLp 2 (ℝ × ℝ)` witnessing strict contraction (`ε > 0`, `ε * L < μ`, `ϱ < 1`) and boundary failure at `ε * L = μ`.

**Main declarations**

- `Performative.norm_hilbertProjection_sub_smul_le_of_stepsize`, `Performative.performativeContractionFactor`, `Performative.performativeContractionFactor_def`, `Performative.performativeContractionFactor_nonneg`, `Performative.performativeContractionFactor_lt_one`, `Performative.norm_hilbertProjection_sub_smul_vector_le`, `Performative.norm_projectedPerformativeStep_sub_le`.
- `Performative.perturbedContraction_le_of_recurrence`, `Performative.bddAbove_range_of_perturbedContraction`, `Performative.limsup_le_of_perturbedContraction`, `Performative.integral_norm_succ_sub_le_of_condDistrib`, `Performative.limsup_integral_norm_le_of_condDistrib`.
- `Performative.exists_performativeSaddle_contraction_witness`, `Performative.exists_performativeSaddle_nonunique_threshold_witness`.

**Sources**: [Nohadani & Sharma 2018](https://doi.org/10.1137/17m1110560), *Optimization under Decision-Dependent Uncertainty*; [Qu & Li 2018](https://doi.org/10.1109/lcsys.2018.2851375), *On the Exponential Stability of Primal-Dual Gradient Dynamics*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


### Performative Saddle-Point Equilibria on Product Hilbert Spaces

`PaperLib.Optimization.Performative.SaddlePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Performative/SaddlePoint.lean) · 19 public theorems · 1 definitions · 930 lines

Develops performative saddle-point equilibria on `L²`-product Hilbert spaces `WithLp 2 (E₁ × E₂)`, building on the canonical product feasible set `Optimization.prodSetLp` and saddle-gradient operator `Optimization.saddleGradOp` (`PaperLib.Optimization.Minimax.SaddleOperator` and `PaperLib.Optimization.Compression.Cocoercive`). Covers compactness and squared difference extensions, strong monotonicity and expectation sensitivity of `Optimization.saddleGradOp`, variational/fixed-point equivalences, $W_1$-continuous compact-convex existence, and Wood–Dall'Anese uniqueness theorems. For contraction rates, perturbed geometric recurrences, stochastic disintegration convergence, and concrete witnesses, see `PaperLib.Optimization.Performative.PrimalDualContraction`.

**Main declarations**

- **Extensions for canonical `Optimization` carriers**: `Optimization.isCompact_prodSetLp`, `Optimization.norm_saddleGradOp_sub_sq`.
- **Strong monotonicity and expectations of `Optimization.saddleGradOp`**: `Performative.isStronglyMonotoneOperatorOn_saddleGradOp`, `Performative.integrable_toLp_prod`, `Performative.integral_toLp_prod`, `Performative.integral_saddleGradOp_eq`, `Performative.isStronglyMonotoneOperatorOn_integral`, `Performative.isStronglyMonotoneOperatorOn_integral_saddleGradOp`, `Performative.norm_integral_saddleGradOp_sub_le_of_pointwise`, `Performative.norm_integral_saddleGradOp_sub_le_of_isEpsilonSensitive`, `Performative.continuousOn_integral_of_wassersteinEDist_continuous`.
- **Saddle equilibria**: `Performative.IsPerformativeSaddleEquilibrium`, `Performative.isPerformativeSaddleEquilibrium_def`, `Performative.isPerformativeSaddleEquilibrium_iff`, `Performative.isPerformativeSaddleEquilibrium_iff_isSaddlePointOn`, `Performative.isPerformativeSaddleEquilibrium_iff_vi`, `Performative.isPerformativeSaddleEquilibrium_iff_hilbertProjection_eq`, `Performative.isPerformativeSaddleEquilibrium_iff_vi_of_stronglyMonotone`, `Performative.existsUnique_isPerformativeSaddleEquilibrium_of_stronglyMonotone`, `Performative.exists_isPerformativeSaddleEquilibrium_of_compact_convex`.

**Sources**: [Nohadani & Sharma 2018](https://doi.org/10.1137/17m1110560), *Optimization under Decision-Dependent Uncertainty*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Performative Distribution Sensitivity and Parametric Minimizer Stability

`PaperLib.Optimization.Performative.Sensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Performative/Sensitivity.lean) · 30 public theorems · 3 definitions · 636 lines

This module establishes performative distribution sensitivity directly on `TauCeti`'s canonical coupling-based `1`-Wasserstein extended distance `TauCeti.wassersteinEDist 1`, derives scalar and inner-product-valued Kantorovich–Rubinstein expectation and mean-vector shift bounds, shows that integration against probability measures preserves strong convexity and gradient Lipschitzness, and proves first-order variational optimality on convex sets together with fixed-constraint parametric minimizer sensitivity under strong convexity.

**Main declarations**

- `Performative.IsEpsilonSensitive`: `ε`-sensitivity of a measure-valued map `D : X → Measure Z` with respect to `TauCeti.wassersteinEDist 1`, together with `isEpsilonSensitive_def`, `isEpsilonSensitive_iff`, `IsEpsilonSensitive.nonneg`, `IsEpsilonSensitive.wassersteinEDist_le`, `isEpsilonSensitive_const`, `IsEpsilonSensitive.mono`, `isEpsilonSensitive_dirac_of_lipschitzWith`, `isEpsilonSensitive_dirac_iff`, and `isEpsilonSensitive_map_of_lipschitzWith`.
- `Performative.abs_integral_sub_integral_le_of_lipschitz`, `Performative.abs_integral_sub_integral_le_of_isEpsilonSensitive`: scalar Kantorovich–Rubinstein expectation sensitivity bounds for `L`-Lipschitz real functions (`0 ≤ L`, including `L = 0`).
- `Performative.norm_integral_sub_integral_le_of_wassersteinEDist_le`, `Performative.norm_integral_sub_integral_le_of_isEpsilonSensitive`: real inner-product-space Bochner expectation sensitivity bounds via unit-vector testing and Cauchy–Schwarz.
- `Performative.meanVec`: Bochner mean vector `∫ z, z ∂μ` on a real normed space, with `meanVec_def`, `meanVec_dirac`, `norm_meanVec_sub_le_of_wassersteinEDist_le`, and `norm_meanVec_sub_le_of_isEpsilonSensitive`.
- `Performative.strongConvexOn_integral`, `Performative.norm_integral_sub_integral_le_of_pointwise`, `Performative.norm_integral_grad_sub_le_of_isEpsilonSensitive`: preservation of strong convexity and gradient Lipschitzness under probability-measure expectations and distribution shifts.
- `Performative.IsFirstOrderOptimalOn`: first-order variational optimality on a set `s` for a gradient field `g : E → E`, with `isFirstOrderOptimalOn_def`, `isFirstOrderOptimalOn_iff`, `isFirstOrderOptimalOn_of_isMinOn`, `quadratic_growth_of_isFirstOrderOptimalOn`, `isMinOn_of_isFirstOrderOptimalOn`, and `eq_of_isMinOn_of_strongConvexOn`.
- `Performative.norm_sub_le_of_isFirstOrderOptimalOn_strongConvex`, `Performative.norm_sub_le_of_isMinOn_expected_loss`: fixed-constraint parametric minimizer sensitivity under strong convexity and its performative expected-loss specialization.
- `Performative.exists_isEpsilonSensitive_and_not`, `Performative.exists_isFirstOrderOptimalOn_and_not_isMinOn`: nontrivial positive and negative separation witnesses.

**Sources**: [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Nohadani & Sharma 2018](https://doi.org/10.1137/17m1110560), *Optimization under Decision-Dependent Uncertainty*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*


### Performative Risk, Performative Stability, and Repeated Risk Minimization Contraction

`PaperLib.Optimization.Performative.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Performative/Stability.lean) · 31 public theorems · 6 definitions · 670 lines

Flags: 1 formalization caveat

This module develops the foundational fixed-point theory of performative prediction on general complete real inner product spaces:

1. **Performative risk, decoupled risk, and decoupled expected gradient** (`Performative.performativeRisk`, `Performative.decoupledRisk`, `Performative.decoupledGrad`): the decision-dependent expected loss $V(\theta) = \int_Z \ell(\theta, z) \, \mathrm{d}(D(\theta))(z)$, the decoupled objective $f(\theta_1, \theta_2) = \int_Z \ell(\theta_1, z) \, \mathrm{d}(D(\theta_2))(z)$, and its expected parameter gradient $\nabla_1 f(\theta_1, \theta_2) = \int_Z g(\theta_1, z) \, \mathrm{d}(D(\theta_2))(z)$.
2. **Performative stable points** (`Performative.IsPerformativeStableOn`, `Performative.IsPerformativeStable`): fixed points $\theta_{\mathrm{PS}}$ minimizing the decoupled risk $\theta \mapsto f(\theta, \theta_{\mathrm{PS}})$ against the frozen induced distribution $D(\theta_{\mathrm{PS}})$, together with their first-order characterization $\nabla_1 f(\theta_{\mathrm{PS}}, \theta_{\mathrm{PS}}) = 0$.
3. **Smoothness and strong monotonicity of decoupled expectations** (`Performative.hasFDerivAt_integral_of_hasLipschitzGrad`, `Performative.hasLipschitzGrad_decoupledRisk`, `Performative.strong_monotone_decoupledGrad`): differentiation under the integral sign for losses with $L$-Lipschitz parameter gradients against any probability measure, strong monotonicity of `decoupledGrad` in its first argument, and $L\varepsilon$-Lipschitz distribution shift sensitivity in its second argument.
4. **Unconstrained Hilbert minimizers and Perdomo–Zrnic–Mendler-Dünner–Hardt stability** (`Performative.existsUnique_isMinOn_univ_of_strongConvexOn_hasLipschitzGrad`, `Performative.repeatedRiskMap`, `Performative.lipschitzWith_repeatedRiskMap`, `Performative.existsUnique_isPerformativeStable`): existence and uniqueness of global minimizers for unconstrained $\mu$-strongly convex $L$-smooth functionals on arbitrary complete real inner product spaces, $(L\varepsilon / \mu)$-Lipschitz continuity of repeated risk minimization, and existence and uniqueness of the performative stable point under standard Lean axioms whenever $\varepsilon L < \mu$, paired with a sharpness witness at the critical threshold $\varepsilon L = \mu$.

**Main declarations**

- `Performative.performativeRisk`, `Performative.decoupledRisk`, `Performative.decoupledGrad`: performative risk, decoupled expected loss, and decoupled expected gradient.
- `Performative.IsPerformativeStableOn`, `Performative.IsPerformativeStable`: constrained and unconstrained performative stability predicates.
- `Performative.hasFDerivAt_integral_of_hasLipschitzGrad`, `Performative.hasLipschitzGrad_decoupledRisk`, `Performative.isPerformativeStable_iff_decoupledGrad_eq_zero`, `Performative.strong_monotone_decoupledGrad`: calculus and first-order optimality of decoupled expected risk.
- `Performative.existsUnique_isMinOn_univ_of_strongConvexOn_hasLipschitzGrad`: unique global minimizer of an unconstrained strongly convex smooth objective on a complete real inner product space.
- `Performative.repeatedRiskMap`, `Performative.lipschitzWith_repeatedRiskMap`, `Performative.existsUnique_isPerformativeStable`, `Performative.existsUnique_isPerformativeStable_of_lt_div`: contraction of repeated risk minimization and unique performative stable point when $\varepsilon L < \mu$.
- `Performative.isPerformativeStable_quadratic_dirac`, `Performative.not_exists_isPerformativeStable_critical`: positive closed-form witness and critical-threshold non-existence sharpness witness.

**Sources**: [Nohadani & Sharma 2018](https://doi.org/10.1137/17m1110560), *Optimization under Decision-Dependent Uncertainty*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*


