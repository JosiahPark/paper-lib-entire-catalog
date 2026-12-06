# Self Concordant

Area `PaperLib.Optimization.SelfConcordant` of DeepMind's PaperLib: 14 modules, 390 public theorems, 86 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BarrierMetric` | 95 | Self-Concordant Barriers, Hessian Metrics, Dikin Ellipsoids, and Dikin-Amenability |
| `Defs` | 86 | Self-Concordant and Strongly Self-Concordant Functions: Local Norms and Newton Steps |
| `LewisBarrierBounds` | 11 | $\ell_p$ Lewis-Weight Potential: Loewner Sandwich, Barrier Properties, and Base Cases |
| `LewisBarrierEstimators` | 3 | Perturbation Bounds for Approximate $\ell_p$ Lewis-Weight Barrier Estimators |
| `LewisPotential` | 18 | $\ell_p$ Lewis-Weight Potential: Regularity, Estimators, and Exact Derivatives |
| `LewisWeightBarrier` | 3 | Lee–Sidford Third-Derivative Bound and $\tilde{O}(n)$ Lewis-Weight Barrier |
| `LewisWeights` | 28 | Multiplicative Approximation and $\ell_p$ Lewis Weights |
| `LowerBound` | 15 | Global Nesterov Lower Bounds and Conic Closure for Self-Concordant Functions |
| `MatrixBounds` | 17 | Loewner Order Interval Integrals and Positive-Definite Quadratic-Form Sandwiches |
| `Nesterov` | 23 | Nesterov's Self-Concordant Dikin Bounds, Damped Decrease, and Pure Newton Convergence |
| `PolytopeBarrier` | 12 | Self-Concordant Barriers and the Logarithmic Barrier on Polyhedra |
| `Strong` | 34 | Strongly Self-Concordant Functions: Closure, Rodomanov–Nesterov Sandwiches, and $C^2$ Decrease |
| `Suboptimality` | 19 | Self-Concordant Functional Suboptimality and Gradient-Difference Bounds |
| `Trilinear` | 26 | Symmetric Trilinear Polarization for Self-Concordant Functions |

### Self-Concordant Barriers, Hessian Metrics, Dikin Ellipsoids, and Dikin-Amenability

`PaperLib.Optimization.SelfConcordant.BarrierMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/BarrierMetric.lean) · 95 public theorems · 26 definitions · 1,032 lines

Flags: 2 formalization caveats

Paper-independent, universe-polymorphic theory of local Riemannian/Hessian metrics, Dikin ellipsoids, local symmetrizations, Loewner equivalence, relative convexity/smoothness, matrix directional derivatives, and the hierarchy of self-concordance and Dikin-amenability conditions on convex subsets of `EuclideanSpace ℝ ι`, proven under standard Lean axioms:

1. **Local geometry, Dikin ellipsoids, local symmetrization, and Loewner equivalence**: `Optimization.localInner`, `Optimization.localNorm`, `Optimization.dikinEllipsoid`, `Optimization.localSymmetrization`, `Optimization.dikinProposal`, `Optimization.IsLoewnerEquivOn`, `Optimization.AreLoewnerEquivOn`, and `Optimization.IsRelativelyConvexSmoothOn`, with Cauchy–Schwarz, triangle inequality, convexity and scaling of Dikin ellipsoids, involution symmetry of local symmetrization, and equivalence laws for Loewner equivalence.
2. **Matrix directional derivatives and Frobenius norm**: `Optimization.matDeriv`, `Optimization.matSecondDeriv`, `Optimization.frobeniusSq`, and `Optimization.frobeniusNormMat`, with the entrywise sum-of-squares identity and nonnegativity.
3. **Self-concordance hierarchy and Dikin-amenability**: `Optimization.IsBoundaryBlowUp`, `Optimization.IsSelfConcordantBarrier`, `Optimization.IsNuSelfConcordantBarrier`, `Optimization.IsSelfConcordantMetric`, `Optimization.IsNuSelfConcordantMetric`, `Optimization.IsHighlySelfConcordantBarrier`, `Optimization.IsStrongSCMetric`, `Optimization.IsLowerTraceSCMetric`, `Optimization.IsStrongLowerTraceSCMetric`, `Optimization.IsAverageSCMetric`, `Optimization.IsStrongAverageSCMetric`, `Optimization.IsNuBarSymmetric`, `Optimization.IsDikinAmenable`, and `Optimization.IsNuDikinAmenable`, together with the barrier-parameter dual-norm equivalence, strong-to-standard metric implications, symmetry monotonicity, and the one-dimensional logarithmic barrier witness on the nonnegative half-line.

**Main declarations**

- `Optimization.localInner`, `Optimization.localNorm`, `Optimization.dikinEllipsoid`, `Optimization.localSymmetrization`, `Optimization.dikinProposal`, `Optimization.IsLoewnerEquivOn`, `Optimization.AreLoewnerEquivOn`, `Optimization.IsRelativelyConvexSmoothOn`.
- `Optimization.matDeriv`, `Optimization.matSecondDeriv`, `Optimization.frobeniusSq`, `Optimization.frobeniusNormMat`, `Optimization.frobeniusSq_eq_sum_sq`.
- `Optimization.IsBoundaryBlowUp`, `Optimization.IsSelfConcordantBarrier`, `Optimization.IsNuSelfConcordantBarrier`, `Optimization.IsSelfConcordantMetric`, `Optimization.IsNuSelfConcordantMetric`, `Optimization.IsHighlySelfConcordantBarrier`, `Optimization.IsStrongSCMetric`, `Optimization.IsLowerTraceSCMetric`, `Optimization.IsStrongLowerTraceSCMetric`, `Optimization.IsAverageSCMetric`, `Optimization.IsStrongAverageSCMetric`, `Optimization.IsNuBarSymmetric`, `Optimization.IsDikinAmenable`, `Optimization.IsNuDikinAmenable`.
- `Optimization.localInner_le_mul_localNorm_of_posSemidef`, `Optimization.localNorm_add_le_of_posSemidef`, `Optimization.localNorm_hessianMat_eq_hessianLocalNorm`, `Optimization.convex_dikinEllipsoid_of_posSemidef`, `Optimization.dikinEllipsoid_smul`, `Optimization.barrierParam_iff_dualNorm_sq`, `Optimization.IsStrongLowerTraceSCMetric.isLowerTraceSCMetric`, `Optimization.IsStrongAverageSCMetric.isAverageSCMetric`, `Optimization.IsNuBarSymmetric.mono`, `Optimization.isNuSelfConcordantBarrier_negLog_halfLine`, `Optimization.isNuBarSymmetric_hessianMat_negLog_halfLine`.

**Sources**: [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Renegar 2001](https://doi.org/10.1137/1.9780898718812), *A Mathematical View of Interior-Point Methods in Convex Optimization*; [Nesterov & Todd 2002](https://doi.org/10.1007/s102080010032), *On the Riemannian Geometry Defined by Self-Concordant Barriers and Interior-Point Methods*; [Laddha, Lee & Vempala 2020](https://doi.org/10.1145/3357713.3384272), *Strong self-concordance and sampling*


### Self-Concordant and Strongly Self-Concordant Functions: Local Norms and Newton Steps

`PaperLib.Optimization.SelfConcordant.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/Defs.lean) · 86 public theorems · 12 definitions · 823 lines

Flags: 4 formalization caveats

Foundational definitions and second-order calculus API for self-concordant and strongly self-concordant minimization on `EuclideanSpace ℝ ι`:

1. **Standard-basis Hessian matrix, local/dual norms, Newton decrement, and Newton steps**: `Optimization.hessianMat` (built on `TauCeti.hessianMatrix` in `EuclideanSpace.basisFun ι ℝ`), `Optimization.hessianLocalNorm`, `Optimization.hessianDualNorm`, `Optimization.newtonDecrement`, `Optimization.dampedNewtonDir`, `Optimization.dampedNewtonStep`, `Optimization.pureNewtonStep`, and segment-averaged Hessian `Optimization.averageHessianMat`.
2. **Self-concordance and strong self-concordance predicates**: `Optimization.IsSelfConcordant` (Nesterov–Nemirovski third-derivative bound) and `Optimization.IsStronglySelfConcordant` (Rodomanov–Nesterov four-point Loewner bound), together with quadratic-form/operator bridges, symmetry, continuity, positive semidefiniteness under convexity, and the local-norm reformulation `Optimization.isSelfConcordant_iff_hessianLocalNorm`.
3. **Positive-definite Newton step identities and gradient Taylor integral formulas**: definiteness of local/dual norms and Newton decrement, step-length and directional-derivative identities, segment-averaged Hessian entry/quadratic-form integral formulas, and exact gradient linearization along arbitrary displacements and damped Newton steps.
4. **Equivalence between strict convexity and positive-definite Hessians**: `Optimization.strictConvexOn_univ_of_posDef_hessianMat` and the converse `Optimization.IsStronglySelfConcordant.posDef_hessianMat` under strong self-concordance, plus two-dimensional quadratic and constant benchmark witnesses demonstrating non-vacuity and hypothesis sharpness.

**Main declarations**

- `Optimization.hessianMat`, `Optimization.hessianLocalNorm`, `Optimization.hessianDualNorm`, `Optimization.newtonDecrement`, `Optimization.dampedNewtonDir`, `Optimization.dampedNewtonStep`, `Optimization.pureNewtonStep`, `Optimization.averageHessianMat`.
- `Optimization.IsSelfConcordant`, `Optimization.IsStronglySelfConcordant`, `Optimization.isSelfConcordant_iff_hessianLocalNorm`.
- `Optimization.hessianMat_mulVec`, `Optimization.dotProduct_hessianMat_mulVec`, `Optimization.dotProduct_hessianMat_mulVec_eq_inner_hessianOperator`, `Optimization.isSymm_hessianMat`, `Optimization.isHermitian_hessianMat`, `Optimization.continuous_hessianMat`, `Optimization.posSemidef_hessianMat`.
- `Optimization.hessianLocalNorm_eq_zero_iff`, `Optimization.hessianDualNorm_eq_zero_iff`, `Optimization.newtonDecrement_eq_zero_iff`, `Optimization.hessianLocalNorm_dampedNewtonDir`, `Optimization.hessianLocalNorm_dampedNewtonStep_sub`, `Optimization.hessianLocalNorm_pureNewtonStep_sub`, `Optimization.inner_gradient_dampedNewtonDir`.
- `Optimization.averageHessianMat_apply`, `Optimization.dotProduct_averageHessianMat_mulVec`, `Optimization.gradient_ofLp_eq_add_averageHessianMat_mulVec`, `Optimization.gradient_dampedNewtonStep_ofLp`.
- `Optimization.strictConvexOn_univ_of_posDef_hessianMat`, `Optimization.IsStronglySelfConcordant.posDef_hessianMat`.
- `Optimization.halfNormSq2D`, `Optimization.hessianMat_halfNormSq2D`, `Optimization.hessianLocalNorm_halfNormSq2D`, `Optimization.newtonDecrement_halfNormSq2D`, `Optimization.pureNewtonStep_halfNormSq2D`, `Optimization.isSelfConcordant_halfNormSq2D`, `Optimization.isStronglySelfConcordant_halfNormSq2D`, `Optimization.isStronglySelfConcordant_const_zero_fin_two`, `Optimization.not_posDef_hessianMat_const_zero_fin_two`.

**Sources**: [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Todd 2002](https://doi.org/10.1007/s102080010032), *On the Riemannian Geometry Defined by Self-Concordant Barriers and Interior-Point Methods*; [Rodomanov & Nesterov 2021](https://doi.org/10.1137/20m1320651), *Greedy Quasi-Newton Methods with Explicit Superlinear Convergence*; [Bach 2010](https://doi.org/10.1214/09-ejs521), *Self-concordant analysis for logistic regression*


### $\ell_p$ Lewis-Weight Potential: Loewner Sandwich, Barrier Properties, and Base Cases

`PaperLib.Optimization.SelfConcordant.LewisBarrierBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/LewisBarrierBounds.lean) · 11 public theorems · 4 definitions · 981 lines

For the concrete $\ell_p$ Lewis-weight potential $\phi_p$ and rescaled barrier $\psi = c \phi_p$ defined in `PaperLib.Optimization.SelfConcordant.LewisPotential`, this module establishes under standard Lean axioms:

1. **Barrier scaling derivatives and Hessian Loewner sandwich (`2 < p`)**: $\nabla (c \phi_p)(x) = c \nabla \phi_p(x)$, $\nabla^2 (c \phi_p)(x) = c \nabla^2 \phi_p(x)$, and $A_x^\top \mathrm{diag}(u(A_x, p)) A_x \preceq \nabla^2 \phi_p(x) \preceq (p + 3) A_x^\top \mathrm{diag}(u(A_x, p)) A_x$.
2. **Self-concordant barrier prerequisites (`2 < p`)**: positive definiteness of $\nabla^2 \phi_p$, convexity on the open polyhedron $P$, the dimension Newton-decrement bound $\nabla \phi_p(x)^\top \nabla^2 \phi_p(x)^{-1} \nabla \phi_p(x) \le n$, boundary blow-up along $\partial P$, and the scaling bridge from a third-derivative constant $M > 0$ to an $((M^2 / 4) n)$-self-concordant barrier.
3. **One-dimensional interval base case and zero-row sharpness**: unconditional third-derivative factor $3 + 9 p$ and self-concordant barrier on $(-1, 1)$ for all $p \ge 4$, together with a $3 \times 1$ zero-row counterexample demonstrating necessity of the nonzero-row hypothesis.

**Main declarations**

- `Optimization.gradient_lewisWeightBarrier`, `Optimization.hessianMat_lewisWeightBarrier`.
- `Optimization.hessianMat_lewisPotential_loewner_sandwich`, `Optimization.posDef_hessianMat_lewisPotential`, `Optimization.convexOn_lewisPotential`, `Optimization.newtonDecrement_sq_lewisPotential_le`, `Optimization.tendsto_frontier_lewisPotential`, `Optimization.isSelfConcordantBarrierOn_lewisWeightBarrier_of_thirdDeriv_bound`.
- `Optimization.lewisPotential_thirdDeriv_bound_finOne_interval`, `Optimization.isSelfConcordantBarrierOn_lewisWeightBarrier_finOne_interval`, `Optimization.gradient_lewisPotential_ne_of_zero_row`.

**Sources**: [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Renegar 2001](https://doi.org/10.1137/1.9780898718812), *A Mathematical View of Interior-Point Methods in Convex Optimization*; [Lee & Sidford 2014](https://doi.org/10.1109/focs.2014.52), *Path Finding Methods for Linear Programming: Solving Linear Programs in O(sqrt(rank)) Iterations and Faster Algorithms for Maximum Flow*; [Lewis 1978](https://doi.org/10.4064/sm-63-2-207-212), *Finite dimensional subspaces of L_p*


### Perturbation Bounds for Approximate $\ell_p$ Lewis-Weight Barrier Estimators

`PaperLib.Optimization.SelfConcordant.LewisBarrierEstimators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/LewisBarrierEstimators.lean) · 3 public theorems · 2 definitions · 753 lines

Explicit error bounds for the approximate gradient estimator (`approxLewisBarrierGrad`), the coarse $O(p)$-accurate Hessian estimator (`approxLewisBarrierHessLog`), and the high-precision $(1 \pm \varepsilon)$-accurate Hessian estimator (`approxLewisBarrierHessHigh`) computed from any multiplicatively $(1 \pm \delta)$-accurate Lewis-weight vector `u_hat`.

**Main declarations**

- `Optimization.approxLewisBarrierGrad_err_le`: dual local-norm error bound `‖g - ∇ψ(x)‖_{∇²ψ(x)⁻¹}^2 ≤ 4 c δ² n` for `2 < p` and `0 ≤ δ ≤ 1 / 2`.
- `Optimization.approxLewisBarrierHessLog_loewner_sandwich`: symmetry and `∇²ψ(x) ≤ H_log ≤ 4(p + 3) ∇²ψ(x)` for `4 ≤ p` and `0 ≤ δ ≤ 1 / 2`.
- `Optimization.approxLewisBarrierHessHigh_loewner_sandwich`: symmetry and `(1 - ε) ∇²ψ(x) ≤ H_high ≤ (1 + ε) ∇²ψ(x)` for `4 ≤ p`, `0 < ε`, and `0 ≤ δ ≤ min ε (1 / 2) / (1000 (m + 1) p²)`.

**Sources**: [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Lee & Sidford 2014](https://doi.org/10.1109/focs.2014.52), *Path Finding Methods for Linear Programming: Solving Linear Programs in O(sqrt(rank)) Iterations and Faster Algorithms for Maximum Flow*


### $\ell_p$ Lewis-Weight Potential: Regularity, Estimators, and Exact Derivatives

`PaperLib.Optimization.SelfConcordant.LewisPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/LewisPotential.lean) · 18 public theorems · 18 definitions · 955 lines

Flags: 1 formalization caveat

This module constructs the concrete $\ell_p$ Lewis-weight potential $\phi_p$ and rescaled barrier $\psi = c \phi_p$ on open polyhedra $P = \{x \in \mathbb{R}^n \mid (Ax)_i > b_i\}$, together with explicit approximate gradient and Hessian estimators depending solely on $(A, b, p, c, x)$ and an approximate $\ell_p$ Lewis-weight vector $\hat{u}$.

**Main declarations**

- `Optimization.polytopeSlackMatrix`, `Optimization.injective_mulVec_polytopeSlackMatrix`, `Optimization.row_ne_zero_polytopeSlackMatrix`.
- `Optimization.lewisPotential`, `Optimization.lewisPotential_def`, `Optimization.lewisPotential_apply_of_mem`, `Optimization.lewisWeightBarrier`.
- `Optimization.approxLewisBarrierGrad`, `Optimization.approxLewisBarrierHessLog`, `Optimization.approxLewisBarrierHessHigh`.
- `Optimization.contDiffOn_lewisPotential`, `Optimization.hasFDerivAt_log_lpLewisWeight_polytopeSlackMatrix`, `Optimization.gradient_lewisPotential`, `Optimization.hessianMat_lewisPotential`.

**Sources**: [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Renegar 2001](https://doi.org/10.1137/1.9780898718812), *A Mathematical View of Interior-Point Methods in Convex Optimization*; [Lee & Sidford 2014](https://doi.org/10.1109/focs.2014.52), *Path Finding Methods for Linear Programming: Solving Linear Programs in O(sqrt(rank)) Iterations and Faster Algorithms for Maximum Flow*; [Lewis 1978](https://doi.org/10.4064/sm-63-2-207-212), *Finite dimensional subspaces of L_p*


### Lee–Sidford Third-Derivative Bound and $\tilde{O}(n)$ Lewis-Weight Barrier

`PaperLib.Optimization.SelfConcordant.LewisWeightBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/LewisWeightBarrier.lean) · 3 public theorems · 2 definitions · 1,479 lines

Combining the implicit-function calculus of `PaperLib.Optimization.SelfConcordant.LewisPotential` with the Hessian Loewner sandwich, scaling bridge, and estimator perturbation bounds of `PaperLib.Optimization.SelfConcordant.LewisBarrierBounds` and `PaperLib.Optimization.SelfConcordant.LewisBarrierEstimators`, this module proves the Lee–Sidford third-derivative estimate for `lewisPotential` at `p = 4 + 4 * Real.log m` under standard Lean axioms alone, deduces the explicit $O(n \log^5 m)$-self-concordant barrier and estimator accuracy corollary on nonempty bounded open polyhedra, and records the one-dimensional half-line sharpness counterexample showing necessity of `2 ≤ m`.

**Main declarations**

- `Optimization.lee_sidford_lewisPotential_thirdDeriv_bound`: elementary third-derivative bound `|D³ϕ_p(x)[u, u, u]| ≤ 100000 * (Real.log m)^(5/2) * (uᵀ ∇²ϕ_p(x) u)^(3/2)` for `2 ≤ m` and `p = 4 + 4 * Real.log m`.
- `Optimization.exists_lee_sidford_lewisWeightBarrier`: explicit `(C_ν n log^5 m)`-self-concordant barrier on every nonempty bounded open polyhedron (`1 ≤ n`) together with polynomial-tolerance accuracy guarantees for `approxLewisBarrierGrad`, `approxLewisBarrierHessLog`, and `approxLewisBarrierHessHigh`.
- `Optimization.not_lee_sidford_thirdDeriv_bound_finOne_halfLine`: `m = 1` half-line counterexample showing necessity of `2 ≤ m` in `lee_sidford_lewisPotential_thirdDeriv_bound`.

**Sources**: [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Renegar 2001](https://doi.org/10.1137/1.9780898718812), *A Mathematical View of Interior-Point Methods in Convex Optimization*; [Lee & Sidford 2014](https://doi.org/10.1109/focs.2014.52), *Path Finding Methods for Linear Programming: Solving Linear Programs in O(sqrt(rank)) Iterations and Faster Algorithms for Maximum Flow*


### Multiplicative Approximation and $\ell_p$ Lewis Weights

`PaperLib.Optimization.SelfConcordant.LewisWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/LewisWeights.lean) · 28 public theorems · 8 definitions · 1,056 lines

Flags: 1 formalization caveat

This module develops the reusable foundation for two-sided multiplicative approximation and $\ell_p$ Lewis weights of full-column-rank real matrices across the entire exponent range $p \in (0, \infty)$ under standard Lean axioms:

1. **Multiplicative approximation**: `Optimization.ApproxMul` together with reflexivity, tolerance monotonicity, approximate symmetry (`Optimization.ApproxMul.symm_of_le_half`), and fractional-power preservation (`Optimization.ApproxMul.rpow_of_pos`, `Optimization.ApproxMul.rpow_of_mul_le_half`).
2. **$\ell_p$ Lewis weights and projection identities**: `Optimization.IsLpLewisWeight`, the exact dimension-sum identity `Optimization.IsLpLewisWeight.sum_eq`, and the coordinatewise upper bound `Optimization.IsLpLewisWeight.le_one`.
3. **Log-metric contraction for $0 < p < 4$**: the log-coordinate operator `Optimization.lewisLogMap`, its global $\ell_\infty$ Lipschitz bound `Optimization.norm_lewisLogMap_sub_le` (`Optimization.lipschitzWith_lewisLogMap`), and strict Banach contraction `Optimization.contractingWith_lewisLogMap` with factor $|p / 2 - 1| < 1$ (Cohen and Peng, 2015).
4. **Existence, uniqueness, and canonical $\ell_p$ Lewis weights for all $0 < p$**: combining Banach contraction on $(0, 4)$ with strictly convex log-determinant minimization on $(2, \infty)$ yields `Optimization.existsUnique_isLpLewisWeight` and the canonical weight vector `Optimization.lpLewisWeight` (Lewis, 1978), together with concrete non-vacuity and zero-row sharpness witnesses (`Optimization.lpLewisWeight_one_finTwo`, `Optimization.not_exists_isLpLewisWeight_of_zero_row_finThree`).

**Main declarations**

- `Optimization.ApproxMul`, `Optimization.approxMul_def`, `Optimization.approxMul_iff`, `Optimization.ApproxMul.refl`, `Optimization.ApproxMul.mono`, `Optimization.ApproxMul.symm_of_le_half`, `Optimization.ApproxMul.rpow_of_pos`, `Optimization.ApproxMul.rpow_of_mul_le_half`.
- `Optimization.IsLpLewisWeight`, `Optimization.isLpLewisWeight_def`, `Optimization.isLpLewisWeight_iff`, `Optimization.IsLpLewisWeight.pos`, `Optimization.IsLpLewisWeight.eq_apply`, `Optimization.IsLpLewisWeight.sum_eq`, `Optimization.IsLpLewisWeight.le_one`.
- `Optimization.lewisLogMap`, `Optimization.lewisLogMap_def`, `Optimization.lewisLogMap_apply`, `Optimization.isLpLewisWeight_exp_iff_lewisLogMap_eq`, `Optimization.norm_lewisLogMap_sub_le`, `Optimization.lipschitzWith_lewisLogMap`, `Optimization.contractingWith_lewisLogMap`.
- `Optimization.existsUnique_isLpLewisWeight`, `Optimization.lpLewisWeight`, `Optimization.lpLewisWeight_def`, `Optimization.isLpLewisWeight_lpLewisWeight`, `Optimization.lpLewisWeight_pos`, `Optimization.lpLewisWeight_le_one`, `Optimization.sum_lpLewisWeight`, `Optimization.eq_lpLewisWeight_of_isLpLewisWeight`.
- `Optimization.lpLewisWeight_one_finTwo`, `Optimization.not_exists_isLpLewisWeight_of_zero_row_finThree`.

**Sources**: [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lewis 1978](https://doi.org/10.4064/sm-63-2-207-212), *Finite dimensional subspaces of L_p*; [Lee & Sidford 2014](https://doi.org/10.1109/focs.2014.52), *Path Finding Methods for Linear Programming: Solving Linear Programs in O(sqrt(rank)) Iterations and Faster Algorithms for Maximum Flow*


### Global Nesterov Lower Bounds and Conic Closure for Self-Concordant Functions

`PaperLib.Optimization.SelfConcordant.LowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/LowerBound.lean) · 15 public theorems · 1 definitions · 891 lines

Global lower inequalities, directional average-Hessian curvature bounds, positive linear combination closure, and a smooth non-quadratic witness for self-concordant functions on `EuclideanSpace ℝ ι`:

1. **Rational lower bound on Nesterov's auxiliary function**: `Conic.sq_div_two_mul_one_add_le_nesterovOmega` proving `t ^ 2 / (2 * (1 + t)) ≤ ω(t)` for all `t ≥ 0`.
2. **Global one-dimensional and multivariate Nesterov lower bounds**: `Conic.IsSelfConcordant1DOn.le_apply_sub` (`f 0 + t * f' 0 + ω(t * √(f'' 0)) ≤ f t` for all `t ≥ 0`), `Optimization.IsSelfConcordant.le_apply_sub` (`f x + ⟪∇f x, y - x⟫ + Msc⁻² ω(Msc ‖y - x‖_x) ≤ f y`), and the rational quadratic lower bound `Optimization.IsSelfConcordant.sq_hessianLocalNorm_div_two_le_apply_sub` valid for all `Msc ≥ 0`.
3. **Directional average-Hessian curvature lower bound**: `Optimization.dotProduct_hessianMat_le_of_hasLipschitzGrad` and `Optimization.IsSelfConcordant.div_two_mul_one_add_le_inner_averageHessianMat_toEuclideanLin` showing `⟪v, ∇²f(x) v⟫ / (1 + 2 Msc √β ‖y - x‖) ≤ ⟪v, averageHessianMat f x y v⟫` under global `β`-smoothness and Hessian positive definiteness.
4. **Closure under positive rescaling and positive weighted sums**: `Optimization.IsSelfConcordant.smul_div_sqrt`, `Optimization.IsSelfConcordant.sum`, and `Optimization.IsSelfConcordant.sum_univ`.
5. **Smooth non-quadratic benchmark witness**: `Optimization.atanIntegral1D` (`x ↦ x arctan x - (1 / 2) log (1 + x²)`), which is globally `C^∞`, `1`-smooth, and `1`-self-concordant (`Optimization.isSelfConcordant1DOn_atanIntegral1D`) with nonzero third derivative, together with a sharpness witness `Optimization.not_isSelfConcordant1DOn_quarter_atanIntegral1D`.

**Main declarations**

- `Conic.sq_div_two_mul_one_add_le_nesterovOmega`.
- `Conic.IsSelfConcordant1DOn.secondDeriv_ge_div_sq`, `Conic.IsSelfConcordant1DOn.le_apply_sub`.
- `Optimization.IsSelfConcordant.le_apply_sub`, `Optimization.IsSelfConcordant.sq_hessianLocalNorm_div_two_le_apply_sub`, `Optimization.dotProduct_hessianMat_le_of_hasLipschitzGrad`, `Optimization.IsSelfConcordant.div_two_mul_one_add_le_inner_averageHessianMat_toEuclideanLin`.
- `Optimization.IsSelfConcordant.smul_div_sqrt`, `Optimization.IsSelfConcordant.sum`, `Optimization.IsSelfConcordant.sum_univ`.
- `Optimization.atanIntegral1D`, `Optimization.hasDerivAt_atanIntegral1D`, `Optimization.isSelfConcordant1DOn_atanIntegral1D`, `Optimization.not_isSelfConcordant1DOn_quarter_atanIntegral1D`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Bach 2010](https://doi.org/10.1214/09-ejs521), *Self-concordant analysis for logistic regression*; [Sun & Tran-Dinh 2018](https://doi.org/10.1007/s10107-018-1282-4), *Generalized self-concordant functions: a recipe for Newton-type methods*


### Loewner Order Interval Integrals and Positive-Definite Quadratic-Form Sandwiches

`PaperLib.Optimization.SelfConcordant.MatrixBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/MatrixBounds.lean) · 17 public theorems · 1 definitions · 579 lines

For real square matrices equipped with the Loewner partial order and elementwise norm (`open scoped MatrixOrder Matrix.Norms.Elementwise`), this module establishes foundational quadratic-form characterizations, congruence monotonicity, Bochner interval-integral preservation laws on `[0, 1]`, and the sharp positive-definite quadratic-form sandwich inequality used in self-concordant and strongly self-concordant Newton analyses:

1. **Symmetric Loewner order, congruence, and interval integrals**:
- Quadratic-form characterization `A ≤ B ↔ ∀ x, x ⬝ᵥ (A *ᵥ x) ≤ x ⬝ᵥ (B *ᵥ x)` for symmetric matrices, one-way quadratic-form monotonicity for arbitrary Loewner-ordered matrices, and congruence monotonicity `Cᵀ * A * C ≤ Cᵀ * B * C`.
- Preservation of symmetry, entrywise evaluation, matrix-vector multiplication, quadratic-form evaluation, Loewner monotonicity, and positive definiteness under Bochner interval integration `∫ t in (0 : ℝ)..1, H t`.
2. **Symmetric positive-definite quadratic-form sandwich**:
- For positive definite `B` and symmetric `H` satisfying `a • B ≤ H ≤ b • B`, spectral diagonalization of `B^(-1/2) * H * B^(-1/2)` yields `H * B⁻¹ * H ≤ (max |a| |b|) ^ 2 • B`, specialized to `H = G - B` and `H = G - s • B` (`0 < s`).
3. **Non-vacuity and sharpness witnesses on `Fin 2`**:
- Non-diagonal positive-definite `2 × 2` matrices `B` and `G` attaining quadratic-form equality in the sandwich bound along an eigenvector.
- Non-symmetric `2 × 2` sharpness counterexamples showing that quadratic-form bounds alone fail both the Loewner order characterization and the quadratic-form sandwich without symmetry.

**Main declarations**

- `Matrix.IsSymm.le_iff_dotProduct_mulVec`, `Matrix.transpose_mul_mul_le_of_le`, `Matrix.dotProduct_mulVec_le_of_loewner`.
- `Matrix.isSymm_intervalIntegral`, `Matrix.intervalIntegral_apply`, `Matrix.mulVec_intervalIntegral`, `Matrix.dotProduct_mulVec_intervalIntegral`, `Matrix.intervalIntegral_mono_loewner`, `Matrix.posDef_intervalIntegral`.
- `Matrix.PosDef.mul_inv_mul_le`, `Matrix.PosDef.sub_mul_inv_mul_sub_le`, `Matrix.PosDef.sub_mul_inv_mul_sub_le_of_posDef`, `Matrix.PosDef.sub_smul_mul_inv_mul_sub_smul_le`, `Matrix.PosDef.sub_smul_mul_inv_mul_sub_smul_le_of_posDef`.
- `Matrix.quadFormSandwich_nonDiag_fin_two`, `Matrix.not_transpose_mul_self_le_of_quadForm_bounds_fin_two`, `Matrix.not_sub_mul_inv_mul_sub_le_of_not_isSymm_fin_two`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Rodomanov & Nesterov 2021](https://doi.org/10.1137/20m1320651), *Greedy Quasi-Newton Methods with Explicit Superlinear Convergence*; [Gao & Goldfarb 2018](https://doi.org/10.1080/10556788.2018.1510927), *Quasi-Newton methods: superlinear convergence without line searches for self-concordant functions*


### Nesterov's Self-Concordant Dikin Bounds, Damped Decrease, and Pure Newton Convergence

`PaperLib.Optimization.SelfConcordant.Nesterov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/Nesterov.lean) · 23 public theorems · 0 definitions · 967 lines

Multivariate self-concordant Newton theory on `EuclideanSpace ℝ ι` built on the one-dimensional calculus engine `Conic.IsSelfConcordant1DOn`, Banach's symmetric trilinear polarization, and positive-definite Loewner matrix bounds:

1. **One-dimensional restriction bridge**: parameter monotonicity `Optimization.IsSelfConcordant.mono` and line restriction `Optimization.IsSelfConcordant.isSelfConcordant1DOn_line` showing `t ↦ Msc ^ 2 * f (x + t • d)` is standard 1D self-concordant on `Set.univ`.
2. **Automatic Hessian positive definiteness**: `Optimization.IsSelfConcordant.posDef_hessianMat` under global strict convexity (even for `Msc = 0`), and its equivalence with strict convexity.
3. **Nesterov's Dikin-ellipsoid Hessian and inverse-Hessian sandwiches**: two-sided Loewner bounds for `hessianMat f y` and `(hessianMat f y)⁻¹` on `{y | Msc * hessianLocalNorm f x (y - x) < 1}`.
4. **Damped and pure Newton convergence**: Nesterov's damped Newton decrease in terms of `Conic.nesterovOmega`, pure Newton quadratic bound `Msc λ(x)² / (1 - Msc λ(x))²`, contraction below `(3 - √5) / (2 Msc)`, iterated quadratic convergence, and a concrete 2D witness.

**Main declarations**

- `Optimization.IsSelfConcordant.mono`, `Optimization.IsSelfConcordant.isSelfConcordant1DOn_line`.
- `Optimization.IsSelfConcordant.posDef_hessianMat`, `Optimization.IsSelfConcordant.posDef_hessianMat_iff_strictConvexOn`.
- `Optimization.IsSelfConcordant.hessianMat_lower_dikin_of_posDef`, `Optimization.IsSelfConcordant.hessianMat_upper_dikin_of_posDef`, `Optimization.IsSelfConcordant.hessianMat_inv_upper_dikin_of_posDef`, `Optimization.IsSelfConcordant.hessianMat_inv_lower_dikin_of_posDef`, `Optimization.IsSelfConcordant.hessianMat_lower_dikin`, `Optimization.IsSelfConcordant.hessianMat_upper_dikin`, `Optimization.IsSelfConcordant.hessianMat_inv_upper_dikin`, `Optimization.IsSelfConcordant.hessianMat_inv_lower_dikin`.
- `Optimization.IsSelfConcordant.mul_hessianLocalNorm_dampedNewtonStep_sub_lt_one`, `Optimization.IsSelfConcordant.dampedNewtonStep_le_of_posDef`, `Optimization.IsSelfConcordant.dampedNewtonStep_le`.
- `Optimization.IsSelfConcordant.newtonDecrement_pureNewtonStep_le_of_posDef`, `Optimization.IsSelfConcordant.newtonDecrement_pureNewtonStep_le`, `Optimization.IsSelfConcordant.newtonDecrement_pureNewtonStep_le_quadratic`, `Optimization.IsSelfConcordant.newtonDecrement_pureNewtonStep_le_self`, `Optimization.IsSelfConcordant.newtonDecrement_pureNewtonStep_lt_self`, `Optimization.IsSelfConcordant.newtonDecrement_iterate_pureNewtonStep_le`.
- `Optimization.isSelfConcordant_halfNormSq2D_one`, `Optimization.nesterov_halfNormSq2D_witness`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Nesterov & Todd 2002](https://doi.org/10.1007/s102080010032), *On the Riemannian Geometry Defined by Self-Concordant Barriers and Interior-Point Methods*; [Bach 2010](https://doi.org/10.1214/09-ejs521), *Self-concordant analysis for logistic regression*


### Self-Concordant Barriers and the Logarithmic Barrier on Polyhedra

`PaperLib.Optimization.SelfConcordant.PolytopeBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/PolytopeBarrier.lean) · 12 public theorems · 5 definitions · 779 lines

Flags: 1 formalization caveat

This module develops the theory of $\nu$-self-concordant barriers on Euclidean domains, basic geometric consequences of boundedness for open polyhedra, the classical $m$-self-concordant logarithmic barrier on full-column-rank polyhedra, and one-dimensional sharpness obstructions, all proved under standard Lean axioms.

**Main declarations**

- `Optimization.IsSelfConcordantBarrierOn`, `Optimization.isSelfConcordantBarrierOn_def`, `Optimization.isSelfConcordantBarrierOn_iff`, `Optimization.IsSelfConcordantBarrierOn.mono_param`: $\nu$-self-concordant barrier predicate on $P \subseteq \mathbb{R}^n$ and parameter monotonicity.
- `Optimization.polyhedron_injective_of_nonempty_isBounded`, `Optimization.polyhedron_two_le_of_nonempty_isBounded`: full column rank of the constraint matrix and the facet lower bound $2 \le m$ (when $1 \le n$) for nonempty bounded open polyhedra.
- `Optimization.logBarrier`, `Optimization.logBarrier_def`, `Optimization.logBarrier_apply`, `Optimization.gradient_logBarrier`, `Optimization.hessianMat_logBarrier`, `Optimization.isSelfConcordantBarrierOn_logBarrier`: standard logarithmic barrier $\psi(x) = -\sum_{i=1}^m \log((Ax)_i - b_i)$, its closed-form gradient and Hessian, and proof that it forms an $m$-self-concordant barrier whenever $x \mapsto Ax$ is injective.
- `Optimization.not_isSelfConcordantBarrierOn_univ_fin_one`, `Optimization.not_isSelfConcordantBarrierOn_log_one`: nonexistence of $\nu$-self-concordant barriers on $\mathbb{R}^1$ and nonexistence of $0$-self-concordant barriers on $(0, \infty)$.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Nesterov & Todd 2002](https://doi.org/10.1007/s102080010032), *On the Riemannian Geometry Defined by Self-Concordant Barriers and Interior-Point Methods*; [Lee & Sidford 2014](https://doi.org/10.1109/focs.2014.52), *Path Finding Methods for Linear Programming: Solving Linear Programs in O(sqrt(rank)) Iterations and Faster Algorithms for Maximum Flow*


### Strongly Self-Concordant Functions: Closure, Rodomanov–Nesterov Sandwiches, and $C^2$ Decrease

`PaperLib.Optimization.SelfConcordant.Strong` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/Strong.lean) · 34 public theorems · 4 definitions · 1,012 lines

Foundational theory of Rodomanov–Nesterov `Optimization.IsStronglySelfConcordant` functions on `EuclideanSpace ℝ ι`:

1. **Closure, embedding into `IsSelfConcordant`, sufficient criterion, affine invariance, and quadratics**: parameter monotonicity, lower four-point bound, `C³` embedding into `(M / 2)`-self-concordance, `μ`-strongly convex `L`-Lipschitz-Hessian criterion (both quadratic form and `TauCeti.hessianOperator` `LipschitzWith` versions), affine pullback invariance and invertible equivalence, and positive-semidefinite quadratic forms.
2. **Rodomanov–Nesterov Hessian and average-Hessian Loewner sandwiches**: global pointwise and segment-averaged Hessian sandwiches relative to both endpoints, plus positive definiteness of `averageHessianMat` and inverse-Hessian bounds under `StrictConvexOn`.
3. **Direct $C^2$ damped Newton decrease**: `Optimization.IsStronglySelfConcordant.dampedNewtonStep_decrease` giving `f x - f (dampedNewtonStep f (M * newtonDecrement f x) x) ≥ (1 / (4 * M ^ 2)) * ω(2 M λ(x))` without requiring `C³` regularity.
4. **Concrete two-dimensional non-diagonal witness**: `Optimization.nonDiagMat2D`, `Optimization.nonDiagQuad2D`, and `Optimization.nonDiagQuad2D_dampedNewton_witness`.

**Main declarations**

- `Optimization.IsStronglySelfConcordant.mono`, `Optimization.IsStronglySelfConcordant.hessianMat_sub_ge`, `Optimization.IsStronglySelfConcordant.isSelfConcordant`, `Optimization.isStronglySelfConcordant_of_stronglyConvex_lipschitzHessian`, `Optimization.isStronglySelfConcordant_of_stronglyConvex_lipschitzWith_hessianOperator`, `Optimization.IsStronglySelfConcordant.comp_affine`, `Optimization.isStronglySelfConcordant_comp_equiv_add_iff`, `Optimization.IsSelfConcordant.comp_affine`, `Optimization.isSelfConcordant_comp_equiv_add_iff`, `Optimization.hessianMat_quadratic`, `Optimization.hessianMat_quadratic_one_div`, `Optimization.strictConvexOn_quadratic_of_posDef`, `Optimization.isStronglySelfConcordant_quadratic`, `Optimization.isSelfConcordant_quadratic`.
- `Optimization.IsStronglySelfConcordant.hessianMat_lower`, `Optimization.IsStronglySelfConcordant.hessianMat_upper`, `Optimization.IsStronglySelfConcordant.averageHessianMat_lower_left`, `Optimization.IsStronglySelfConcordant.averageHessianMat_upper_left`, `Optimization.IsStronglySelfConcordant.averageHessianMat_lower_right`, `Optimization.IsStronglySelfConcordant.averageHessianMat_upper_right`, `Optimization.IsStronglySelfConcordant.posDef_averageHessianMat`, `Optimization.IsStronglySelfConcordant.hessianMat_inv_upper`, `Optimization.IsStronglySelfConcordant.hessianMat_inv_lower`, `Optimization.IsStronglySelfConcordant.hessianMat_inv_le_averageHessianMat_inv`, `Optimization.IsStronglySelfConcordant.averageHessianMat_inv_le_hessianMat_inv`.
- `Optimization.IsStronglySelfConcordant.posDef_dampedNewtonStep`, `Optimization.IsStronglySelfConcordant.dampedNewtonStep_decrease_rational`, `Optimization.IsStronglySelfConcordant.dampedNewtonStep_decrease`.
- `Optimization.nonDiagMat2D`, `Optimization.nonDiagQuad2D`, `Optimization.posDef_nonDiagMat2D`, `Optimization.isStronglySelfConcordant_nonDiagQuad2D`, `Optimization.strictConvexOn_nonDiagQuad2D`, `Optimization.nonDiagQuad2D_dampedNewton_witness`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Renegar 2001](https://doi.org/10.1137/1.9780898718812), *A Mathematical View of Interior-Point Methods in Convex Optimization*; [Rodomanov & Nesterov 2021](https://doi.org/10.1137/20m1320651), *Greedy Quasi-Newton Methods with Explicit Superlinear Convergence*; [Gao & Goldfarb 2018](https://doi.org/10.1080/10556788.2018.1510927), *Quasi-Newton methods: superlinear convergence without line searches for self-concordant functions*


### Self-Concordant Functional Suboptimality and Gradient-Difference Bounds

`PaperLib.Optimization.SelfConcordant.Suboptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/Suboptimality.lean) · 19 public theorems · 0 definitions · 478 lines

This module extends `PaperLib.Optimization.SelfConcordant.Nesterov` with Nesterov's self-concordant functional bounds and suboptimality gap estimates on `EuclideanSpace ℝ ι`:

1. **Local primal–dual Cauchy–Schwarz inequality**: `|⟪u, v⟫_ℝ| ≤ hessianDualNorm f x u * hessianLocalNorm f x v` whenever `(hessianMat f x).PosDef`.
2. **Dikin-ball functional upper bound** (Nesterov, Theorem 4.1.8): `f y ≤ f x + ⟪∇f x, y - x⟫_ℝ + Msc⁻² ω_*(Msc ‖y - x‖_x)` when `Msc ‖y - x‖_x < 1`.
3. **Affine-tilt invariance and gradient-difference bounds** (Nesterov, Theorems 4.1.13–4.1.14): unconditional lower bound via `Conic.nesterovOmega` and Dikin-dual upper bound via `Conic.nesterovOmegaStar` in terms of `‖∇f y - ∇f x‖_y^*`.
4. **Suboptimality gap at stationary points and global minimizers**: two-sided `ω`/`ω_*` estimates and the quadratic `λ(x)²` upper bound for `Msc λ(x) ≤ 17 / 25` (`0.68`).

**Main declarations**

- `Optimization.abs_inner_le_hessianDualNorm_mul_hessianLocalNorm`.
- `Optimization.IsSelfConcordant.apply_le_add_inner_add_nesterovOmegaStar_of_posDef`, `Optimization.IsSelfConcordant.apply_le_add_inner_add_nesterovOmegaStar`.
- `Optimization.gradient_sub_inner`, `Optimization.hessianMat_sub_inner`, `Optimization.IsSelfConcordant.sub_inner`.
- `Optimization.IsSelfConcordant.add_inner_add_nesterovOmega_le_of_posDef`, `Optimization.IsSelfConcordant.add_inner_add_nesterovOmega_le`, `Optimization.IsSelfConcordant.le_add_inner_add_nesterovOmegaStar_of_posDef`, `Optimization.IsSelfConcordant.le_add_inner_add_nesterovOmegaStar`.
- `Optimization.IsSelfConcordant.nesterovOmega_le_sub_of_gradient_eq_zero_of_posDef`, `Optimization.IsSelfConcordant.nesterovOmega_le_sub_of_isMinOn_of_posDef`, `Optimization.IsSelfConcordant.nesterovOmega_le_sub_of_isMinOn`, `Optimization.IsSelfConcordant.sub_le_nesterovOmegaStar_of_gradient_eq_zero_of_posDef`, `Optimization.IsSelfConcordant.sub_le_nesterovOmegaStar_of_isMinOn_of_posDef`, `Optimization.IsSelfConcordant.sub_le_nesterovOmegaStar_of_isMinOn`, `Optimization.IsSelfConcordant.sub_le_sq_newtonDecrement_of_gradient_eq_zero_of_posDef`, `Optimization.IsSelfConcordant.sub_le_sq_newtonDecrement_of_isMinOn_of_posDef`, `Optimization.IsSelfConcordant.sub_le_sq_newtonDecrement_of_isMinOn`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Nesterov & Todd 2002](https://doi.org/10.1007/s102080010032), *On the Riemannian Geometry Defined by Self-Concordant Barriers and Interior-Point Methods*; [Sun & Tran-Dinh 2018](https://doi.org/10.1007/s10107-018-1282-4), *Generalized self-concordant functions: a recipe for Newton-type methods*


### Symmetric Trilinear Polarization for Self-Concordant Functions

`PaperLib.Optimization.SelfConcordant.Trilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SelfConcordant/Trilinear.lean) · 26 public theorems · 3 definitions · 804 lines

Symmetric continuous real trilinear forms, symmetry of third iterated Fréchet derivatives of `C^3` scalar functions, Banach's symmetric trilinear polarization theorem on finite-dimensional real inner product spaces via unit-sphere compactness, positive-definite Hessian-metric specialization on `EuclideanSpace ℝ ι`, and positive/sharpness witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- Symmetric trilinear forms & `C^3` bridge: `Optimization.IsSymmTrilinear`, `Optimization.isSymmTrilinear_def`, `Optimization.isSymmTrilinear_iff`, `Optimization.isSymmTrilinear_iff_swap`, `Optimization.isSymmTrilinear_zero`, `Optimization.IsSymmTrilinear.add`, `Optimization.IsSymmTrilinear.neg`, `Optimization.IsSymmTrilinear.sub`, `Optimization.IsSymmTrilinear.smul`, `Optimization.IsSymmTrilinear.compContinuousLinearMap`, `Optimization.IsSymmTrilinear.apply_swap_01`, `Optimization.IsSymmTrilinear.apply_swap_12`, `Optimization.IsSymmTrilinear.apply_swap_02`, `Optimization.isSymmTrilinear_iteratedFDeriv_three`.
- Banach's symmetric trilinear polarization: `Optimization.abs_apply_trilinear_le_of_diag`, `Optimization.IsSymmTrilinear.opNorm_le_of_diag`, `Optimization.abs_apply_trilinear_le_of_posDef_diag`.
- Concrete 2D witnesses: `Optimization.harmonicCubicTrilinear`, `Optimization.harmonicCubicTrilinear_def`, `Optimization.harmonicCubicTrilinear_apply`, `Optimization.isSymmTrilinear_harmonicCubicTrilinear`, `Optimization.abs_harmonicCubicTrilinear_diag_le`, `Optimization.exists_noncollinear_harmonicCubicTrilinear_eq_one`, `Optimization.skewCubicTrilinear`, `Optimization.skewCubicTrilinear_def`, `Optimization.skewCubicTrilinear_apply`, `Optimization.skewCubicTrilinear_diag_eq_zero`, `Optimization.not_isSymmTrilinear_skewCubicTrilinear`, `Optimization.exists_unit_skewCubicTrilinear_eq_one`.

**Sources**: Rudin 1991, *Functional analysis*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Banach 1938](https://doi.org/10.4064/sm-7-1-36-44), *Über homogene Polynome in (L²)*; [Thomas 2013](https://doi.org/10.1016/j.indag.2013.11.003), *A polarization identity for multilinear maps*


