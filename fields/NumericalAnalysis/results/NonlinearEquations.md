# Nonlinear Equations

Area `PaperLib.NumericalAnalysis.NonlinearEquations` of DeepMind's PaperLib: 12 modules, 401 public theorems, 77 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArmijoResidual` | 65 | Residual-Norm Armijo Line Search and Stopping Criteria for Nonlinear Equations |
| `BanachInexactNewton` | 34 | Affine-Subspace Inexact Newton Methods, Adaptive Forcing, and Krylov Subspace Invariance |
| `CubicHermite` | 7 | Two-Point Cubic Hermite Polynomials |
| `GlobalScalarNewton` | 31 | Global Convergence of Scalar Newton–Raphson and Averaged Iterations |
| `HermiteGenocchi` | 15 | Hermite--Genocchi Divided-Difference Integral Remainder |
| `HomotopyContinuation` | 38 | Global Implicit Homotopy Continuation on Banach and Euclidean Spaces |
| `InverseChainRule` | 5 | Fourth-Order Inverse-Function Higher-Derivative Chain Rule |
| `PerturbedFixedPoint` | 28 | Perturbed Sub-Problem Remainder Decomposition and Fréchet Linearization |
| `PicardNewton` | 87 | Quasilinear Systems, Picard Iteration, and Mixed Picard–Newton Solvers |
| `PiecewiseAffine` | 36 | Continuous Piecewise Affine Maps and the Fujisawa–Kuh Theorem |
| `RadiiPolynomial` | 25 | The Radii Polynomial Theorem for Nonlinear Equations |
| `TwoStepRecurrence` | 30 | Scalar Rootfinding Steps and Order $1 + \sqrt{3}$ Two-Step Error Recurrences |

### Residual-Norm Armijo Line Search and Stopping Criteria for Nonlinear Equations

`PaperLib.NumericalAnalysis.NonlinearEquations.ArmijoResidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/ArmijoResidual.lean) · 65 public theorems · 10 definitions · 1,165 lines

Dimension-free residual-norm Armijo line-search theory, executable bounded-threshold geometric backtracking, finite-dimensional stopping and divergence criteria, and concrete sharpness witnesses for iterative solvers of nonlinear systems `F x = 0`:

1. **Residual-norm Armijo acceptance and solver stopping criteria**: `IsResidualArmijoStep` on arbitrary real seminormed modules (`0 < ω` and `‖F (x + ω • d)‖ < (1 - α * ω) * ‖F x‖`), monotonicity in `α`, strict residual decrease, impossibility at roots or for `1 ≤ α * ω`, and finite-dimensional `ℓ₂`/`ℓ_∞` solver predicates (`l2ResidualNorm`, `IsRelL2Converged`, `IsAbsLInfConverged`, `IsSolverConverged`, `IsSolverDiverged`) bridged to `EuclideanSpace ℝ I`.
2. **Universal normed-space Armijo step existence**: without requiring an inner product or differentiability of the norm, any Fréchet-differentiable operator `F : E → E` on a real normed space admits residual-norm Armijo steps for all sufficiently small `ω > 0` (and hence along geometric grids `γ ^ m`) along both exact Newton directions `J d = -F x` (`α < 1`) and inexact Newton directions `‖J d + F x‖ ≤ η * ‖F x‖` (`α + η < 1`).
3. **Quantitative Lipschitz-Jacobian step-size bound and unit-step acceptance**: explicit quadratic Taylor remainder estimate along segments via comparison fencing, explicit step-size acceptance criterion `(L : ℝ) * ‖d‖ ^ 2 * ω < 2 * (1 - α) * ‖F x‖` (`0 < ω ≤ 1`), unit-step (`ω = 1`) acceptance, and uniform local unit-step acceptance in a neighborhood of a nondegenerate root `F xStar = 0` with uniformly bounded inverse Jacobians.
4. **Bounded-threshold Armijo backtracking and hybrid relaxation schedules**: `armijoBacktrackAux` and `armijoBacktrack` testing `ω = γ ^ j` while `ωMin < ω`, soundness, strict per-step contraction `< (1 - α * ωMin) * ‖F x‖`, multi-step geometric residual bound `(1 - α * ωMin) ^ k * ‖F (x 0)‖`, completeness, and initial fixed-relaxation then Armijo update schedule `fixedThenArmijoUpdate`.
5. **Concrete `EuclideanSpace ℝ (Fin 2)` witnesses and sharpness counterexamples**: a smooth nonlinear 2D system where `ω = 1` overshoots far from the root (`armijoBacktrack` selects `ω = 1 / 4 < 1`) while `ω = 1` is accepted near the root; impossibility of Armijo acceptance along an ascent direction `J d = J x ≠ 0` of a linear map; and non-convergent period-2 alternation under unguarded weak decrease `‖F (x + ω • d)‖ ≤ ‖F x‖`.

**Main declarations**

- **Residual-norm Armijo condition and stopping predicates**: `NumericalAnalysis.NonlinearEquations.IsResidualArmijoStep`, `NumericalAnalysis.NonlinearEquations.IsResidualArmijoStep.mono`, `NumericalAnalysis.NonlinearEquations.IsResidualArmijoStep.norm_lt_norm`, `NumericalAnalysis.NonlinearEquations.not_isResidualArmijoStep_of_eq_zero`, `NumericalAnalysis.NonlinearEquations.not_isResidualArmijoStep_of_one_le_mul`, `NumericalAnalysis.NonlinearEquations.l2ResidualNorm`, `NumericalAnalysis.NonlinearEquations.IsRelL2Converged`, `NumericalAnalysis.NonlinearEquations.IsAbsLInfConverged`, `NumericalAnalysis.NonlinearEquations.IsSolverConverged`, `NumericalAnalysis.NonlinearEquations.IsSolverDiverged`, `NumericalAnalysis.NonlinearEquations.isSolverConverged_of_eq_zero`, `NumericalAnalysis.NonlinearEquations.isResidualArmijoStep_euclidean_iff`.
- **Universal normed-space Armijo existence**: `NumericalAnalysis.NonlinearEquations.eventually_isResidualArmijoStep_of_inexact`, `NumericalAnalysis.NonlinearEquations.exists_isResidualArmijoStep_pow_of_inexact`, `NumericalAnalysis.NonlinearEquations.eventually_isResidualArmijoStep_of_hasFDerivAt`, `NumericalAnalysis.NonlinearEquations.exists_isResidualArmijoStep_pow`.
- **Quantitative Lipschitz-Jacobian bounds and unit-step acceptance**: `NumericalAnalysis.NonlinearEquations.norm_sub_fderiv_le_of_lipschitzOnWith`, `NumericalAnalysis.NonlinearEquations.isResidualArmijoStep_of_lipschitzOnWith`, `NumericalAnalysis.NonlinearEquations.isResidualArmijoStep_one_of_lipschitzOnWith`, `NumericalAnalysis.NonlinearEquations.exists_closedBall_isResidualArmijoStep_one`.
- **Bounded-threshold Armijo backtracking and hybrid schedules**: `NumericalAnalysis.NonlinearEquations.armijoBacktrackAux`, `NumericalAnalysis.NonlinearEquations.armijoBacktrack`, `NumericalAnalysis.NonlinearEquations.armijoBacktrack_eq_some_iff_spec`, `NumericalAnalysis.NonlinearEquations.spec_of_armijoBacktrack_eq_some`, `NumericalAnalysis.NonlinearEquations.norm_lt_of_armijoBacktrack_eq_some`, `NumericalAnalysis.NonlinearEquations.norm_le_pow_of_armijoBacktrack_seq`, `NumericalAnalysis.NonlinearEquations.exists_armijoBacktrack_eq_some`, `NumericalAnalysis.NonlinearEquations.fixedThenArmijoUpdate`.
- **Witnesses and sharpness counterexamples**: `NumericalAnalysis.NonlinearEquations.exists_overshoot_and_unit_armijoBacktrack_fin2`, `NumericalAnalysis.NonlinearEquations.not_isResidualArmijoStep_linear_of_ascent`, `NumericalAnalysis.NonlinearEquations.exists_linear_ascent_no_armijo_fin2`, `NumericalAnalysis.NonlinearEquations.exists_weak_decrease_periodic_oscillation_fin2`.

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Armijo 1966](https://doi.org/10.2140/pjm.1966.16.1), *Minimization of functions having Lipschitz continuous first partial derivatives*; [Eisenstat & Walker 1996](https://doi.org/10.1137/0917003), *Choosing the Forcing Terms in an Inexact Newton Method*


### Affine-Subspace Inexact Newton Methods, Adaptive Forcing, and Krylov Subspace Invariance

`PaperLib.NumericalAnalysis.NonlinearEquations.BanachInexactNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/BanachInexactNewton.lean) · 34 public theorems · 10 definitions · 1,453 lines

Operator-theoretic and finite-dimensional Krylov foundations for affine-subspace Newton reductions, Dembo–Eisenstat–Steihaug inexact Newton convergence, adaptive forcing schedules, GMRES subspace invariance, and phase-step series divergence:

1. **Affine subspace reduction (`SubspaceNewton`)**:
- Given a real normed space `E`, a submodule `V : Submodule ℝ E`, a base point `x₀ : E`, an operator `F : E → E`, and a linear operator family `G : E → E →L[ℝ] E` preserving `V` along `x₀ + V`, defines the shifted subspace map `shiftedSubspaceMap` and restricted Jacobian family `shiftedSubspaceOp`.
- Proves Fréchet differentiability `hasFDerivAt_shiftedSubspaceMap` of the reduced map, Lipschitz continuity `lipschitzOnWith_shiftedSubspaceOp` on `s` from Lipschitz continuity of `G` on `(x₀ + ·) '' s`, isometric equivalence `inexactResidual_shiftedSubspace_iff` of the inexact Newton residual condition, affine translate invariance `add_mem_affineSubspace`, and a Banach-space closed-subspace bridge `affineSubspace_adaptiveInexactNewton_convergence`.
2. **Dembo–Eisenstat–Steihaug inexact Newton & adaptive forcing**:
- Defines `IsInexactNewtonStep` (`‖J v d + F v‖ ≤ η * ‖F v‖`) and proves the single-step Dembo–Eisenstat–Steihaug error bound `norm_add_inexactNewton_sub_le` and lower-bound residual coercivity `norm_le_two_mul_norm_apply_of_closedBall`.
- Establishes local Q-quadratic and Q-superlinear convergence `adaptiveInexactNewton_quadratic_convergence` and uniform local sufficient residual decrease `exists_closedBall_adaptiveInexactNewton_residual_decrease` under the adaptive forcing rule `η_k = min η_tol (ν₂ * ‖F (v k)‖)`.
3. **GMRES subspace invariance, adaptive termination, and phase step-size series**:
- Proves `gmresIterate_zero_mem_submodule` for arbitrary `A`-invariant submodules `W` of `EuclideanSpace ℝ I`, defines `gmresTolStep` and `gmresTolIterate` via `Nat.find`, and proves `gmresTolIterate_residual_le` and `gmresTolIterate_mem_submodule`.
- Proves the logarithmic lower bound `log_div_le_sum_phase_step`, divergence `tendsto_sum_phase_step_atTop` for strictly increasing phase sequences, and square-summability with non-summability `summable_sq_of_bounded_phases` for bounded-length phase step sizes.
4. **Domain-authentic `EuclideanSpace ℝ (Fin 2)` witnesses**:
- Constructs a nonlinear 2D system `exists_planar_subspace_adaptiveInexactNewton_witness` whose full Jacobian is singular everywhere on `ℝ²` yet restricts on `{(x, -x)}` to an invertible family with quadratic adaptive inexact Newton convergence and uniform residual decrease, alongside `exists_planar_constant_forcing_linear_slowdown` showing non-quadratic slowdown when `η_k` remains bounded away from `0`, and `exists_planar_gmresTolIterate_subspace_witness`.

**Main declarations**

- Affine subspace reduction: `shiftedSubspaceMap`, `shiftedSubspaceOp`, `hasFDerivAt_shiftedSubspaceMap`, `lipschitzOnWith_shiftedSubspaceOp`, `inexactResidual_shiftedSubspace_iff`, `isInexactNewtonStep_shiftedSubspace_iff`, `add_mem_affineSubspace`, `closedSubmoduleEquiv`, `affineSubspace_adaptiveInexactNewton_convergence`.
- Dembo–Eisenstat–Steihaug inexact Newton: `IsInexactNewtonStep`, `isInexactNewtonStep_zero_iff_isNewtonStep`, `norm_add_inexactNewton_sub_le`, `norm_le_two_mul_norm_apply_of_closedBall`, `adaptiveInexactNewton_quadratic_convergence`, `exists_closedBall_adaptiveInexactNewton_residual_decrease`.
- GMRES subspace invariance & phase step-size series: `gmresIterate_mem_submodule`, `gmresIterate_zero_mem_submodule`, `gmresTolStep`, `gmresTolIterate`, `gmresTolStep_le_card`, `gmresTolIterate_residual_le`, `gmresTolIterate_mem_submodule`, `log_div_le_sum_phase_step`, `tendsto_sum_phase_step_atTop`, `summable_sq_of_bounded_phases`.
- Planar witnesses: `planarAntiDiagSubmodule`, `exists_planar_subspace_adaptiveInexactNewton_witness`, `exists_planar_constant_forcing_linear_slowdown`, `exists_planar_gmresTolIterate_subspace_witness`.

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Dembo, Eisenstat & Steihaug 1982](https://doi.org/10.1137/0719025), *Inexact Newton Methods*; [Eisenstat & Walker 1996](https://doi.org/10.1137/0917003), *Choosing the Forcing Terms in an Inexact Newton Method*


### Two-Point Cubic Hermite Polynomials

`PaperLib.NumericalAnalysis.NonlinearEquations.CubicHermite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/CubicHermite.lean) · 7 public theorems · 1 definitions · 185 lines

Flags: 1 formalization caveat

Explicit dimensionless-coordinate representation of two-point osculatory cubic Hermite interpolation over an arbitrary field `K`:

1. `cubicHermitePoly a b y₀ y₁ y'₀ y'₁`: two-point cubic Hermite polynomial in `K[X]` expressed in the affine coordinate `θ = (X - a) / (b - a)`.
2. `natDegree_cubicHermitePoly_le`: degree bound `≤ 3`.
3. `eval_cubicHermitePoly_left`, `eval_cubicHermitePoly_right`, `eval_derivative_cubicHermitePoly_left`, `eval_derivative_cubicHermitePoly_right`: nodal value and derivative interpolation identities.
4. `cubicHermitePoly_eq_hermiteInterpolant`: uniqueness identification with `Lagrange.hermiteInterpolant ![a, b] ![y₀, y₁] ![y'₀, y'₁]` for distinct nodes `a ≠ b`.

**Main declarations**

- `NumericalAnalysis.NonlinearEquations.cubicHermitePoly`
- `NumericalAnalysis.NonlinearEquations.cubicHermitePoly_def`
- `NumericalAnalysis.NonlinearEquations.natDegree_cubicHermitePoly_le`
- `NumericalAnalysis.NonlinearEquations.eval_cubicHermitePoly_left`
- `NumericalAnalysis.NonlinearEquations.eval_cubicHermitePoly_right`
- `NumericalAnalysis.NonlinearEquations.eval_derivative_cubicHermitePoly_left`
- `NumericalAnalysis.NonlinearEquations.eval_derivative_cubicHermitePoly_right`
- `NumericalAnalysis.NonlinearEquations.cubicHermitePoly_eq_hermiteInterpolant`

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Weerakoon & Fernando 2000](https://doi.org/10.1016/s0893-9659(00)00100-2), *A variant of Newton's method with accelerated third-order convergence*


### Global Convergence of Scalar Newton–Raphson and Averaged Iterations

`PaperLib.NumericalAnalysis.NonlinearEquations.GlobalScalarNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/GlobalScalarNewton.lean) · 31 public theorems · 3 definitions · 1,191 lines

Flags: 1 formalization caveat

One-dimensional convergence and monotonicity theory for midpoint-averaged fixed-point iterations and global scalar Newton–Raphson iterations on compact real intervals:

1. **Averaged fixed-point iteration (`averagedIter`) and scalar Newton–Raphson iteration (`scalarNewtonStep`, `scalarNewtonIter`)**: explicit recursive definitions $x_{n+1} = \frac{1}{2}(x_n + f(x_n))$ and $x_{n+1} = x_n - f(x_n) / f'_s(x_n)$, `@[simp, grind =]` step identities, interior/global derivative reductions (`scalarNewtonStep_eq_of_mem_nhds`, `scalarNewtonStep_eq_of_differentiableAt`), and reflection symmetries.
2. **One-sided endpoint derivative limits and interval derivative continuity**: for a function $f$ that is differentiable on $(a, c)$ with monotone or antitone derivative $f'$ on $(a, c)$ and one-sided derivatives at the endpoints, $f'$ converges to $f'(a+)$ at $a^+$ and to $f'(c-)$ at $c^-$, yielding `ContinuousOn (derivWithin f (Set.Icc a c)) (Set.Icc a c)`.
3. **Monotone global convergence of midpoint-averaged fixed-point iterations**: if $f : [a, c] \to \mathbb{R}$ is continuous on $[a, c]$, differentiable on $(a, c)$ with $f'(x) \ge -1$, satisfies $f(x) > x$ on $[a, c)$, and $f(c) = c$, then `averagedIter f x₀` is monotone increasing in $[a, c]$ and converges to $c$ for every $x_0 \in [a, c]$ (and dually antitone convergence on $[c, b]$ when $f(x) < x$ on $(c, b]$).
4. **Global scalar Newton–Raphson convergence and monotonicity**: if $a < c$, $c$ is the unique root of $f$ in $[a, c]$, $f$ is twice differentiable on $(a, c)$ with $f(x) f''(x) \ge 0$ on $(a, c)$, $f(x) f'_{[a,c]}(x) < 0$ on $[a, c)$, and $f'(c-) \ne 0$, then $f'_{[a,c]}$ is continuous and nonvanishing on $[a, c]$, and for every $x_0 \in [a, c]$ the Newton–Raphson sequence `scalarNewtonIter f (Set.Icc a c) x₀` stays in $[a, c]$, is monotone increasing, and converges to $c$ (with the dual antitone convergence theorem on $[c, b]$ when $f(x) f'_{[c,b]}(x) > 0$ on $(c, b]$ and $f'(c+) \ne 0$).

**Main declarations**

- `NumericalAnalysis.NonlinearEquations.averagedIter`, `NumericalAnalysis.NonlinearEquations.averagedIter_def`, `NumericalAnalysis.NonlinearEquations.averagedIter_zero`, `NumericalAnalysis.NonlinearEquations.averagedIter_succ`, `NumericalAnalysis.NonlinearEquations.averagedIter_neg_conj`
- `NumericalAnalysis.NonlinearEquations.scalarNewtonStep`, `NumericalAnalysis.NonlinearEquations.scalarNewtonStep_def`, `NumericalAnalysis.NonlinearEquations.scalarNewtonStep_apply`, `NumericalAnalysis.NonlinearEquations.scalarNewtonStep_eq_of_mem_nhds`, `NumericalAnalysis.NonlinearEquations.scalarNewtonStep_eq_of_differentiableAt`, `NumericalAnalysis.NonlinearEquations.scalarNewtonIter`, `NumericalAnalysis.NonlinearEquations.scalarNewtonIter_def`, `NumericalAnalysis.NonlinearEquations.scalarNewtonIter_zero`, `NumericalAnalysis.NonlinearEquations.scalarNewtonIter_succ`, `NumericalAnalysis.NonlinearEquations.scalarNewtonIter_comp_neg`
- `NumericalAnalysis.NonlinearEquations.tendsto_deriv_nhdsWithin_Ioi_of_monotoneOn`, `NumericalAnalysis.NonlinearEquations.tendsto_deriv_nhdsWithin_Iio_of_monotoneOn`, `NumericalAnalysis.NonlinearEquations.continuousOn_derivWithin_Icc_of_monotoneOn`, `NumericalAnalysis.NonlinearEquations.continuousOn_derivWithin_Icc_of_antitoneOn`
- `NumericalAnalysis.NonlinearEquations.monotoneOn_half_id_add_of_deriv_ge_neg_one`, `NumericalAnalysis.NonlinearEquations.averagedIter_mem_Icc_left`, `NumericalAnalysis.NonlinearEquations.monotone_averagedIter_left`, `NumericalAnalysis.NonlinearEquations.tendsto_averagedIter_of_deriv_ge_neg_one_left`, `NumericalAnalysis.NonlinearEquations.averagedIter_mem_Icc_right`, `NumericalAnalysis.NonlinearEquations.antitone_averagedIter_right`, `NumericalAnalysis.NonlinearEquations.tendsto_averagedIter_of_deriv_ge_neg_one_right`
- `NumericalAnalysis.NonlinearEquations.continuousOn_derivWithin_Icc_and_ne_zero_left`, `NumericalAnalysis.NonlinearEquations.scalarNewtonIter_mem_Icc_left`, `NumericalAnalysis.NonlinearEquations.monotone_scalarNewtonIter_left`, `NumericalAnalysis.NonlinearEquations.tendsto_scalarNewtonIter_of_second_deriv_mul_nonneg_left`, `NumericalAnalysis.NonlinearEquations.continuousOn_derivWithin_Icc_and_ne_zero_right`, `NumericalAnalysis.NonlinearEquations.scalarNewtonIter_mem_Icc_right`, `NumericalAnalysis.NonlinearEquations.antitone_scalarNewtonIter_right`, `NumericalAnalysis.NonlinearEquations.tendsto_scalarNewtonIter_of_second_deriv_mul_nonneg_right`

**Sources**: [Dennis & Schnabel 1996](https://doi.org/10.1137/1.9781611971200), *Numerical Methods for Unconstrained Optimization and Nonlinear Equations*; [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*


### Hermite--Genocchi Divided-Difference Integral Remainder

`PaperLib.NumericalAnalysis.NonlinearEquations.HermiteGenocchi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/HermiteGenocchi.lean) · 15 public theorems · 9 definitions · 1,358 lines

Hermite--Genocchi divided-difference integral remainder for two-point cubic Hermite interpolation on $\mathbb{R}$ and $\mathbb{C}$ (`[RCLike 𝕜]`):

- Iterated segment integrals `divDiff1`, `divDiff2`, `divDiff3`, `divDiff4` with definitional `_def` lemmas;
- Last-two-node telescoping divided-difference recurrences `divDiff1_sub_eq`, `divDiff2_sub_eq`, `divDiff3_sub_eq`, and `divDiff4_sub_eq` on convex balls;
- Coincident-node evaluation `divDiff4_self` (`divDiff4 g z z z z z = iteratedDeriv 4 g z / 24`);
- Uniform fourth-derivative norm bound `norm_divDiff4_le` (`‖divDiff4 g z₀ z₁ z₂ z₃ z₄‖ ≤ M₄ / 24`);
- Exact Hermite--Genocchi remainder identities `sub_cubicHermitePoly_eval_eq_divDiff4` and `sub_hermiteInterpolant_eval_eq_divDiff4` expressing the error at `z` of two-point cubic Hermite interpolation at distinct nodes `y₀ ≠ y₁` as `(z - y₀) ^ 2 * (z - y₁) ^ 2 * divDiff4 g z y₀ y₀ y₁ y₁`, together with the quantitative bound `norm_sub_cubicHermitePoly_eval_le` and diagonal continuity `tendsto_divDiff4_diag`.

**Main declarations**

- `NumericalAnalysis.NonlinearEquations.divDiff1`
- `NumericalAnalysis.NonlinearEquations.divDiff2`
- `NumericalAnalysis.NonlinearEquations.divDiff3`
- `NumericalAnalysis.NonlinearEquations.divDiff4`
- `NumericalAnalysis.NonlinearEquations.divDiff1_sub_eq`
- `NumericalAnalysis.NonlinearEquations.divDiff2_sub_eq`
- `NumericalAnalysis.NonlinearEquations.divDiff3_sub_eq`
- `NumericalAnalysis.NonlinearEquations.divDiff4_sub_eq`
- `NumericalAnalysis.NonlinearEquations.divDiff4_self`
- `NumericalAnalysis.NonlinearEquations.norm_divDiff4_le`
- `NumericalAnalysis.NonlinearEquations.sub_cubicHermitePoly_eval_eq_divDiff4`
- `NumericalAnalysis.NonlinearEquations.sub_hermiteInterpolant_eval_eq_divDiff4`
- `NumericalAnalysis.NonlinearEquations.norm_sub_cubicHermitePoly_eval_le`
- `NumericalAnalysis.NonlinearEquations.tendsto_divDiff4_diag`

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Kelley 2003](https://doi.org/10.1137/1.9780898718898), *Solving Nonlinear Equations with Newton's Method*


### Global Implicit Homotopy Continuation on Banach and Euclidean Spaces

`PaperLib.NumericalAnalysis.NonlinearEquations.HomotopyContinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/HomotopyContinuation.lean) · 38 public theorems · 5 definitions · 1,357 lines

Banach-space and finite-dimensional Euclidean global homotopy continuation theory for parametrized nonlinear equations $H(x, t) = 0$ ($t \in [0, 1]$), following Davidenko's differential continuation framework and the global implicit function theorem of S. G. Krantz and H. R. Parks (*The Implicit Function Theorem: History, Theory, and Applications*, Springer, 2013):

1. **Banach-space homotopy partial derivatives and Davidenko differential identity**: `homotopyPartialX` ($D_x H(x, t) \in \mathcal{L}(E, F)$) and `homotopyPartialT` ($D_t H(x, t) \in F$), exact decomposition of the total Fréchet derivative on $E \times \mathbb{R}$, chain rules along differentiable curves $\gamma : \mathbb{R} \to E$, and the Davidenko ODE identities `homotopyPartialX_derivWithin_add_homotopyPartialT_eq_zero` and `derivWithin_eq_neg_symm_homotopyPartialT` along zero branches $H(\gamma(t), t) = 0$.
2. **Local $C^1$ implicit curve and connectedness uniqueness**: `exists_local_contDiffOn_homotopy_zero` constructing a locally unique $C^1$ zero curve around any regular zero $(x^*, t^*) \in W$ via the Banach-space implicit function theorem, and `eq_on_Icc_of_homotopy_zero` proving global uniqueness of continuous zero curves on $[0, T]$ by connectedness.
3. **Krantz–Parks Banach-space global continuation theorem**: `exists_unique_contDiffOn_homotopy_zero` establishing global existence, confinement to the open ball $B(x_0, d)$, terminal root satisfaction $H(x(1), 1) = 0$, and global uniqueness in $U$ of a $C^1$ homotopy branch $x : [0, 1] \to E$ whenever $B(x_0, d) \subseteq U$ and $\|D_x H(x, t)^{-1} D_t H(x, t)\| < d$ throughout $U \times [0, 1]$.
4. **Euclidean Jacobian-matrix specialization**: `euclidHomotopyJacX` ($J_x H(x, t) \in M_n(\mathbb{R})$) and `euclidHomotopyPartT` ($\partial_t H(x, t) \in \mathbb{R}^n$), entrywise partial-derivative characterizations, invertibility bridge `exists_cle_homotopyPartialX_of_isUnit_det`, and `exists_contDiffOn_homotopy_zero_euclidean`.
5. **Newton homotopy continuation and hypothesis-sharpness counterexamples**: `newtonHomotopy` ($H_F(x, t) = F(x) - (1 - t) F(x_0)$), quantitative continuation `exists_unique_contDiffOn_newtonHomotopy_zero`, local continuation to a simple root `exists_local_newtonHomotopy_continuation_of_simple_root`, and concrete `EuclideanSpace ℝ (Fin 1)` sharpness counterexamples showing that neither strictness of $< d$ nor global nonsingularity of $D_x H$ on $U \times [0, 1]$ can be weakened.

**Main declarations**

- Partial derivatives & Davidenko ODE: `NumericalAnalysis.NonlinearEquations.homotopyPartialX`, `NumericalAnalysis.NonlinearEquations.homotopyPartialT`, `NumericalAnalysis.NonlinearEquations.fderiv_homotopy_apply`, `NumericalAnalysis.NonlinearEquations.hasDerivWithinAt_homotopy_comp`, `NumericalAnalysis.NonlinearEquations.derivWithin_homotopy_comp`, `NumericalAnalysis.NonlinearEquations.homotopyPartialX_derivWithin_add_homotopyPartialT_eq_zero`, `NumericalAnalysis.NonlinearEquations.derivWithin_eq_neg_symm_homotopyPartialT`.
- Local $C^1$ branch, global uniqueness & Krantz–Parks continuation: `NumericalAnalysis.NonlinearEquations.exists_local_contDiffOn_homotopy_zero`, `NumericalAnalysis.NonlinearEquations.eq_on_Icc_of_homotopy_zero`, `NumericalAnalysis.NonlinearEquations.exists_unique_contDiffOn_homotopy_zero`.
- Euclidean Jacobian specialization: `NumericalAnalysis.NonlinearEquations.euclidHomotopyJacX`, `NumericalAnalysis.NonlinearEquations.euclidHomotopyPartT`, `NumericalAnalysis.NonlinearEquations.euclidHomotopyJacX_eq_fderiv_coord`, `NumericalAnalysis.NonlinearEquations.euclidHomotopyPartT_eq_deriv_coord`, `NumericalAnalysis.NonlinearEquations.exists_cle_homotopyPartialX_of_isUnit_det`, `NumericalAnalysis.NonlinearEquations.exists_contDiffOn_homotopy_zero_euclidean`.
- Newton homotopy & sharpness counterexamples: `NumericalAnalysis.NonlinearEquations.newtonHomotopy`, `NumericalAnalysis.NonlinearEquations.exists_unique_contDiffOn_newtonHomotopy_zero`, `NumericalAnalysis.NonlinearEquations.exists_local_newtonHomotopy_continuation_of_simple_root`, `NumericalAnalysis.NonlinearEquations.exists_homotopy_sharpness_le_bound_counterexample`, `NumericalAnalysis.NonlinearEquations.exists_homotopy_sharpness_fold_counterexample`.

**Sources**: [Allgower & Georg 1990](https://doi.org/10.1007/978-3-642-61257-2), *Numerical Continuation Methods*; [Li 1997](https://doi.org/10.1017/s0962492900002749), *Numerical solution of multivariate polynomial systems by homotopy continuation methods*


### Fourth-Order Inverse-Function Higher-Derivative Chain Rule

`PaperLib.NumericalAnalysis.NonlinearEquations.InverseChainRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/InverseChainRule.lean) · 5 public theorems · 0 definitions · 391 lines

Explicit formulas for the first four derivatives of a local inverse $g$ of a $C^4$ function $f : \mathbb{k} \to \mathbb{k}$ at $0 = f(r)$ around a simple root $r$ ($f'(r) \neq 0$) over `[RCLike 𝕜]`, together with local inverse existence, uniform fourth-derivative bounds, and neighborhood inclusions:

1. `iteratedDeriv_one_localInverse`: $g'(0) = f'(r)^{-1}$.
2. `iteratedDeriv_two_localInverse`: $g''(0) = -f''(r) / f'(r)^3$.
3. `iteratedDeriv_three_localInverse`: $g'''(0) = (3 f''(r)^2 - f'(r) f'''(r)) / f'(r)^5$.
4. `iteratedDeriv_four_localInverse`: $g^{(4)}(0) = (-f^{(4)}(r) f'(r)^2 + 10 f'(r) f''(r) f'''(r) - 15 f''(r)^3) / f'(r)^7$.
5. `exists_localInverse_contDiff4`: construction of a $C^4$ local inverse $g$ on $B(0, \rho)$ with a uniform bound $\sup_{y \in B(0, \rho)} \|g^{(4)}(y)\| \le M_4$, mapping $B(r, \delta)$ into $B(0, \rho)$ with $g(f(x)) = x$ and $f(g(y)) = y$.

**Main declarations**

- `NumericalAnalysis.NonlinearEquations.iteratedDeriv_one_localInverse`
- `NumericalAnalysis.NonlinearEquations.iteratedDeriv_two_localInverse`
- `NumericalAnalysis.NonlinearEquations.iteratedDeriv_three_localInverse`
- `NumericalAnalysis.NonlinearEquations.iteratedDeriv_four_localInverse`
- `NumericalAnalysis.NonlinearEquations.exists_localInverse_contDiff4`

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*


### Perturbed Sub-Problem Remainder Decomposition and Fréchet Linearization

`PaperLib.NumericalAnalysis.NonlinearEquations.PerturbedFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/PerturbedFixedPoint.lean) · 28 public theorems · 3 definitions · 338 lines

This module develops the perturbation difference remainder operator and the lagged versus remainder-corrected right-hand side operators arising in perturbed fixed-point and predictor-corrector sub-problems:

1. **Perturbation difference remainder and lagged vs. remainder-corrected operators**: `perturbRemainder` ($\mathcal{R}_G(y^+, y) = G(y^+) - G(y)$), `uncorrectedPerturbRHS` ($\mathcal{U}_{a, F, G, \varepsilon}(y^+, y) = a + F(y^+) + \varepsilon \cdot G(y)$), and `correctedPerturbRHS` ($\mathcal{C}_{a, F, G, \varepsilon}(y^+, y) = a + F(y^+) + \varepsilon \cdot G(y) + \varepsilon \cdot \mathcal{R}_G(y^+, y)$).
2. **Algebraic cocycle, product splitting, and remainder-separated fixed points**: diagonal vanishing (`perturbRemainder_self`), antisymmetry (`perturbRemainder_anticomm`), additive cocycle transitivity (`perturbRemainder_trans`), product-space component splitting (`perturbRemainder_prod`), exact cancellation of the lagged reference state (`correctedPerturbRHS_eq`, `correctedPerturbRHS_sub_uncorrectedPerturbRHS`), equivalence with the perturbed fixed-point equation (`perturbed_fixedPoint_iff_correctedPerturbRHS`, `perturbed_fixedPoint_iff_remainder_sep`), and two-stage predictor-corrector defect evaluation (`add_perturbRemainder_of_uncorrected_eq`).
3. **Lipschitz bounds, uniform-continuity, and filter convergence**: norm estimates under `LipschitzWith` and real-constant Lipschitz bounds (`norm_perturbRemainder_le_of_lipschitzWith`, `norm_perturbRemainder_le_of_norm_sub_le`, `norm_corrected_sub_uncorrected_le`) and filter convergence to zero under uniform continuity, Lipschitz continuity, and pointwise continuity (`tendsto_perturbRemainder_of_uniformContinuous`, `tendsto_perturbRemainder_of_lipschitzWith`, `tendsto_perturbRemainder_nhds_zero`, `tendsto_perturbRemainder_of_tendsto_of_sub_tendsto_zero`, `tendsto_perturbRemainder_succ_atTop`).
4. **Fréchet derivative linearization and quadratic remainder**: additive decomposition into a continuous linear approximation plus linearization error (`perturbRemainder_eq_fderiv_add_sub`), equivalence between Fréchet differentiability and the little-$o$ remainder asymptotic (`hasFDerivAt_iff_perturbRemainder_isLittleO`, `HasFDerivAt.perturbRemainder_sub_isLittleO`, `HasFDerivAt.perturbRemainder_sub_isLittleO_norm`), and the exact quadratic remainder identity over commutative rings (`perturbRemainder_sq_sub_linear`).

**Main declarations**

- `perturbRemainder`, `uncorrectedPerturbRHS`, `correctedPerturbRHS`: perturbation difference remainder and lagged versus remainder-corrected sub-problem right-hand side operators.
- `perturbRemainder_self`, `perturbRemainder_anticomm`, `perturbRemainder_trans`, `perturbRemainder_prod`, `correctedPerturbRHS_eq`, `perturbed_fixedPoint_iff_correctedPerturbRHS`, `perturbed_fixedPoint_iff_remainder_sep`, `correctedPerturbRHS_sub_uncorrectedPerturbRHS`, `add_perturbRemainder_of_uncorrected_eq`: algebraic cocycle, product, and fixed-point remainder identities.
- `norm_perturbRemainder_le_of_lipschitzWith`, `norm_perturbRemainder_le_of_norm_sub_le`, `norm_corrected_sub_uncorrected_le`, `tendsto_perturbRemainder_nhds_zero`, `tendsto_perturbRemainder_of_uniformContinuous`, `tendsto_perturbRemainder_of_lipschitzWith`, `tendsto_perturbRemainder_of_tendsto_of_sub_tendsto_zero`, `tendsto_perturbRemainder_succ_atTop`: Lipschitz norm bounds and filter convergence of perturbation remainders.
- `perturbRemainder_eq_fderiv_add_sub`, `hasFDerivAt_iff_perturbRemainder_isLittleO`, `HasFDerivAt.perturbRemainder_sub_isLittleO`, `HasFDerivAt.perturbRemainder_sub_isLittleO_norm`, `perturbRemainder_sq_sub_linear`: Fréchet derivative linearization and quadratic remainder identities.

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Kelley 2003](https://doi.org/10.1137/1.9780898718898), *Solving Nonlinear Equations with Newton's Method*; [Dembo, Eisenstat & Steihaug 1982](https://doi.org/10.1137/0719025), *Inexact Newton Methods*


### Quasilinear Systems, Picard Iteration, and Mixed Picard–Newton Solvers

`PaperLib.NumericalAnalysis.NonlinearEquations.PicardNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/PicardNewton.lean) · 87 public theorems · 22 definitions · 1,336 lines

Operator-theoretic and finite-dimensional matrix theory for iterative solvers of quasilinear and nonlinear equations $F(x) = A(x)x - b(x) = 0$ on real normed vector spaces:

- **Quasilinear operators and Picard step equivalence**: normed-space residual `quasilinearResidual` and finite-dimensional matrix residual `matrixQuasilinearResidual`, frozen-coefficient (`IsPicardNext`, `IsMatrixPicardNext`) versus incremental residual (`IsPicardStep`, `IsMatrixPicardStep`) formulations and their exact equivalences, explicit `picardMap`, `picardDir`, `relaxedPicardStep`, `picardIter`, `relaxedPicardIter`, fixed-point root characterizations, and 1-step exactness for state-independent linear operators.
- **Banach contraction Q-linear convergence**: uniqueness of roots on invariant sets, geometric error decay, topological convergence, and `Optimization.ConvergesQLinearlyTo` for `picardIter` under `LipschitzOnWith K (picardMap A b) s` with `(K : ℝ) < 1`, together with convex-set invariance and strict contraction `1 - ω + ω * K < 1` for `relaxedPicardStep` (`ω ∈ (0, 1]`).
- **Newton–Raphson iteration and local Q-quadratic convergence**: normed-space and matrix linearized Newton equations (`IsNewtonStep`, `IsMatrixNewtonStep`), `newtonDir`, `newtonStep`, `newtonIter`, 1-step exactness on affine operators, sharp convex-set Banach-space quadratic Taylor remainder bound `norm_sub_fderiv_le_half_mul_sq_of_lipschitzOnWith`, single-step quadratic error bound `‖newtonStep J F x - xStar‖ ≤ (M * L / 2) * ‖x - xStar‖ ^ 2`, closed-ball invariance, and Q-superlinear trajectory convergence.
- **Two-stage Mixed Picard–Newton solver**: `mixedPicardNewtonStep`, `mixedPicardNewtonIter`, phase-splitting identities, and global-to-quadratic (and Q-superlinear) convergence from arbitrary initial guesses in a Picard contraction domain into Newton's quadratic basin.
- **Planar witnesses on `EuclideanSpace ℝ (Fin 2)`**: joint nonlinear quasilinear witness instantiating Picard contraction, Newton quadratic convergence, and Mixed Picard–Newton global-to-quadratic convergence, alongside a planar rotation sharpness counterexample for `K = 1`.

**Main declarations**

- Quasilinear residuals & Picard steps: `quasilinearResidual`, `matrixQuasilinearResidual`, `IsPicardNext`, `IsPicardStep`, `isPicardNext_add_iff_isPicardStep`, `IsMatrixPicardNext`, `IsMatrixPicardStep`, `isMatrixPicardNext_add_iff_isMatrixPicardStep`, `picardMap`, `picardDir`, `relaxedPicardStep`, `picardIter`, `relaxedPicardIter`, `relaxedPicardStep_one`, `relaxedPicardStep_eq_affine`, `picardMap_eq_self_iff_quasilinearResidual_eq_zero`, `quasilinearResidual_picardMap_const`, `picardIter_const_of_pos`.
- Picard & relaxed Picard contraction: `eq_of_quasilinearResidual_eq_zero_of_lipschitzOnWith`, `norm_picardIter_sub_le`, `tendsto_picardIter_of_lipschitzOnWith`, `convergesQLinearlyTo_picardIter`, `mapsTo_relaxedPicardStep`, `norm_relaxedPicardStep_sub_le`, `relaxedPicardRate_lt_one`, `norm_relaxedPicardIter_sub_le`, `tendsto_relaxedPicardIter_of_lipschitzOnWith`, `convergesQLinearlyTo_relaxedPicardIter`.
- Newton–Raphson & local quadratic convergence: `IsNewtonStep`, `IsMatrixNewtonStep`, `newtonDir`, `newtonStep`, `newtonIter`, `newtonStep_affine`, `newtonIter_affine_of_pos`, `norm_sub_fderiv_le_half_mul_sq_of_lipschitzOnWith`, `norm_newtonStep_sub_le`, `newtonIter_mem_closedBall`, `norm_newtonIter_succ_sub_le`, `norm_newtonIter_sub_le_pow_mul`, `tendsto_newtonIter`, `convergesQSuperlinearlyTo_newtonIter`.
- Mixed Picard–Newton solver: `mixedPicardNewtonStep`, `mixedPicardNewtonIter`, `mixedPicardNewtonIter_eq_picardIter_of_le`, `mixedPicardNewtonIter_add`, `exists_mixedPicardNewton_global_to_quadratic`, `exists_mixedPicardNewton_quasilinear_global_to_quadratic`.
- Planar witnesses: `planarDiagEquiv`, `planarCubicOp`, `planarCubicRhs`, `planarCubicJac`, `exists_planar_picard_newton_mixed_witness`, `exists_planar_noncontractive_picard_counterexample`.

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Kelley 2003](https://doi.org/10.1137/1.9780898718898), *Solving Nonlinear Equations with Newton's Method*; [Dennis & Schnabel 1996](https://doi.org/10.1137/1.9781611971200), *Numerical Methods for Unconstrained Optimization and Nonlinear Equations*


### Continuous Piecewise Affine Maps and the Fujisawa–Kuh Theorem

`PaperLib.NumericalAnalysis.NonlinearEquations.PiecewiseAffine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/PiecewiseAffine.lean) · 36 public theorems · 7 definitions · 1,247 lines

This module develops nested leading principal submatrix restrictions and P-matrix positivity of leading principal minors (building on `PaperLib.LinearAlgebra.Matrix.PrincipalMinorPower`), the algebraic and Lipschitz calculus of continuous piecewise affine maps on $\mathbb{R}^n$ (Scholtes 2012, Chapter 2), and the Fujisawa–Kuh Global Homeomorphism Theorem (Fujisawa and Kuh 1972, Theorem 1):

1. **Nested leading principal submatrices and P-matrix minors (`Matrix`)**: `Matrix.leadingPrincipalSubmatrix_leadingPrincipalSubmatrix` and strict positivity and invertibility for P-matrices (`Matrix.IsPMatrix.leadingPrincipalMinor_pos`, `Matrix.IsPMatrix.leadingPrincipalMinor_ne_zero`, `Matrix.IsPMatrix.isUnit_leadingPrincipalSubmatrix`).
2. **Continuous piecewise affine maps (`NumericalAnalysis.NonlinearEquations`)**: `IsPiecewiseAffine`, global Lipschitz continuity (`IsPiecewiseAffine.lipschitzWith`), monotonicity in the affine selection (`IsPiecewiseAffine.mono`), and closure under affine maps, addition, negation, subtraction, scalar multiplication, and composition (`isPiecewiseAffine_affine`, `IsPiecewiseAffine.add`, `IsPiecewiseAffine.neg`, `IsPiecewiseAffine.sub`, `IsPiecewiseAffine.smul`, `IsPiecewiseAffine.comp`).
3. **Fujisawa–Kuh Global Homeomorphism Theorem**: if $f : \mathbb{R}^n \to \mathbb{R}^n$ is continuous piecewise affine subordinate to a finite collection of affine pieces whose leading principal minors of every order $1 \le l \le n$ are nonzero and share a common strict sign, then $f$ is globally antilipschitz (`exists_mul_norm_sub_le_of_isPiecewiseAffine`, `antilipschitzWith_of_isPiecewiseAffine`), bijective (`bijective_of_isPiecewiseAffine`), an open map (`isOpenMap_of_isPiecewiseAffine`), and induces a global homeomorphism $\mathbb{R}^n \simeq_{\mathrm{top}} \mathbb{R}^n$ (`homeomorphOfIsPiecewiseAffine`, `nonempty_homeomorph_of_isPiecewiseAffine`), specializing directly to piecewise affine maps with P-matrix Jacobians (`bijective_of_isPiecewiseAffine_of_isPMatrix`, `isOpenMap_of_isPiecewiseAffine_of_isPMatrix`).
4. **Positive and sharpness witnesses**: a two-dimensional piecewise linear homeomorphism `twoDimReLUShift` ($x_i \mapsto x_i + \max(x_i, 0)$) and a one-dimensional counterexample `oneDimAbsMap` ($x_0 \mapsto |x_0|$) whose leading principal minors are nonzero ($1$ and $-1$) yet fail injectivity due to opposite signs (`exists_not_injective_isPiecewiseAffine_fin_one`).

**Main declarations**

- `Matrix.leadingPrincipalSubmatrix_leadingPrincipalSubmatrix`, `Matrix.IsPMatrix.leadingPrincipalMinor_pos`, `Matrix.IsPMatrix.leadingPrincipalMinor_ne_zero`, `Matrix.IsPMatrix.isUnit_leadingPrincipalSubmatrix`: nested leading principal submatrices and P-matrix leading principal minor positivity.
- `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine`, `NumericalAnalysis.NonlinearEquations.isPiecewiseAffine_def`, `NumericalAnalysis.NonlinearEquations.isPiecewiseAffine_iff`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.continuous`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.exists_piece`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.nonempty_pieces`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.mono`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.congr`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.lipschitzWith`, `NumericalAnalysis.NonlinearEquations.isPiecewiseAffine_affine`, `NumericalAnalysis.NonlinearEquations.isPiecewiseAffine_linear`, `NumericalAnalysis.NonlinearEquations.isPiecewiseAffine_const`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.add`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.neg`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.sub`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.smul`, `NumericalAnalysis.NonlinearEquations.IsPiecewiseAffine.comp`: continuous piecewise affine maps.
- `NumericalAnalysis.NonlinearEquations.exists_mul_norm_sub_le_of_isPiecewiseAffine`, `NumericalAnalysis.NonlinearEquations.antilipschitzWith_of_isPiecewiseAffine`, `NumericalAnalysis.NonlinearEquations.bijective_of_isPiecewiseAffine`, `NumericalAnalysis.NonlinearEquations.isOpenMap_of_isPiecewiseAffine`, `NumericalAnalysis.NonlinearEquations.homeomorphOfIsPiecewiseAffine`, `NumericalAnalysis.NonlinearEquations.homeomorphOfIsPiecewiseAffine_apply`, `NumericalAnalysis.NonlinearEquations.nonempty_homeomorph_of_isPiecewiseAffine`, `NumericalAnalysis.NonlinearEquations.bijective_of_isPiecewiseAffine_of_isPMatrix`, `NumericalAnalysis.NonlinearEquations.isOpenMap_of_isPiecewiseAffine_of_isPMatrix`: Fujisawa–Kuh Global Homeomorphism Theorem.
- `NumericalAnalysis.NonlinearEquations.twoDimReLUShift`, `NumericalAnalysis.NonlinearEquations.twoDimReLUShiftPieces`, `NumericalAnalysis.NonlinearEquations.isPiecewiseAffine_twoDimReLUShift`, `NumericalAnalysis.NonlinearEquations.bijective_twoDimReLUShift`, `NumericalAnalysis.NonlinearEquations.isOpenMap_twoDimReLUShift`, `NumericalAnalysis.NonlinearEquations.oneDimAbsMap`, `NumericalAnalysis.NonlinearEquations.exists_not_injective_isPiecewiseAffine_fin_one`: concrete positive and sharpness witnesses.

**Sources**: [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*; [Fujisawa & Kuh 1972](https://doi.org/10.1137/0122030), *Piecewise-Linear Theory of Nonlinear Networks*


### The Radii Polynomial Theorem for Nonlinear Equations

`PaperLib.NumericalAnalysis.NonlinearEquations.RadiiPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/RadiiPolynomial.lean) · 25 public theorems · 2 definitions · 1,036 lines

Computer-assisted existence, local uniqueness, and sharp *a posteriori* error bounds for zeros of nonlinear maps via the first-order Radii Polynomial Theorem in real Banach spaces and finite-dimensional $\ell^\infty$ spaces (`Fin n → ℝ` and `PiLp ⊤`), in `namespace NumericalAnalysis.NonlinearEquations`:

1. **Finite-dimensional operator invertibility via Neumann perturbation**: if $E$ is a finite-dimensional real normed space and $A, B \in \mathcal{L}(E)$ satisfy $\|\mathrm{id}_E - A \circ B\| < 1$, then $A \circ B$ is a unit in $\mathcal{L}(E)$, hence $A$ is surjective and therefore bijective and injective (`bijective_of_finiteDimensional_of_opNorm_id_sub_lt_one`, `injective_of_finiteDimensional_of_opNorm_id_sub_lt_one`).
2. **General Banach-space Radii Polynomial Theorem**: for $G : E \to F$ Fr\'echet differentiable on an open set $U \supseteq \overline{B}(\bar{x}, r^*)$ (or directly on $\overline{B}(\bar{x}, r^*)$) and an injective bounded linear operator $A : F \to_L E$ satisfying $\|A G(\bar{x})\| \le Y$, $\|\mathrm{id}_E - A \circ DG(\bar{x})\| \le Z_0$, $\sup_{\|\delta\| \le r^*} \|A \circ (DG(\bar{x} + \delta) - DG(\bar{x}))\| \le Z_2$, $Z_0 + Z_2 < 1$, and $Y / (1 - Z_0 - Z_2) \le r^*$, the quasi-Newton map `quasiNewtonMap A G x = x - A (G x)` is a $(Z_0 + Z_2)$-contraction mapping every closed ball $\overline{B}(\bar{x}, r)$ with $Y / (1 - Z_0 - Z_2) \le r \le r^*$ into itself. This yields a unique zero $x^* \in \overline{B}(\bar{x}, r^*)$ of $G$ (`radiiPolynomial_existsUnique_zero`, `radiiPolynomial_existsUnique_zero_of_closedBall`) satisfying the sharp *a posteriori* error bound $\|x^* - \bar{x}\| \le Y / (1 - Z_0 - Z_2)$ (`norm_sub_le_of_radiiPolynomial`, `norm_sub_le_of_radiiPolynomial_of_le`, `norm_sub_le_of_radiiPolynomial_of_mem_Ioc`).
3. **Finite-dimensional $\ell^\infty$ and matrix specializations**: operator norm bound from maximum absolute row sums (`linfty_opNorm_mulVec_le_of_rowSum_le`), coordinatewise box validation on `Fin n → ℝ` (`radiiPolynomial_piInf`, `norm_sub_le_of_radiiPolynomial_piInf`) discharging injectivity of $A$ automatically from $Z_0 + Z_2 < 1$, and isometric transfer to `PiLp ⊤ (fun _ : Fin n ↦ ℝ)` via `PiLp.continuousLinearEquiv` (`piLpTopMulVecCLM`, `radiiPolynomial_piLpTop`, `norm_sub_le_of_radiiPolynomial_piLpTop`).
4. **Planar nonlinear witness and hypothesis-sharpness counterexamples**: explicit 2D validation certifying the unique root $(\sqrt{2}, \sqrt{3})$ of $G(x_0, x_1) = (x_0^2 - 2, x_1^2 - 3)$ near $\bar{x} = (1414/1000, 1732/1000)$ with explicit rational approximate inverse Jacobian (`exists_planar_radiiPolynomial_witness`), alongside three counterexamples showing sharpness of closed-ball containment in the open domain (`radiiPolynomial_openDomain_sharpness`), the strict contraction bound $Z_0 + Z_2 < 1$ (`radiiPolynomial_contraction_sharpness`), and injectivity of $A$ in Banach spaces (`radiiPolynomial_injectivity_sharpness`).

**Main declarations**

- **Neumann-perturbation invertibility**: `NumericalAnalysis.NonlinearEquations.bijective_of_finiteDimensional_of_opNorm_id_sub_lt_one`, `NumericalAnalysis.NonlinearEquations.injective_of_finiteDimensional_of_opNorm_id_sub_lt_one`.
- **Banach-space Radii Polynomial Theorem**: `NumericalAnalysis.NonlinearEquations.quasiNewtonMap`, `NumericalAnalysis.NonlinearEquations.quasiNewtonMap_def`, `NumericalAnalysis.NonlinearEquations.quasiNewtonMap_apply`, `NumericalAnalysis.NonlinearEquations.quasiNewtonMap_eq_self_iff`, `NumericalAnalysis.NonlinearEquations.lipschitzOnWith_quasiNewtonMap_closedBall`, `NumericalAnalysis.NonlinearEquations.radiiPolynomial_existsUnique_zero_of_closedBall`, `NumericalAnalysis.NonlinearEquations.radiiPolynomial_existsUnique_zero`, `NumericalAnalysis.NonlinearEquations.norm_sub_le_of_radiiPolynomial_of_closedBall`, `NumericalAnalysis.NonlinearEquations.norm_sub_le_of_radiiPolynomial`, `NumericalAnalysis.NonlinearEquations.norm_sub_le_of_radiiPolynomial_of_le`, `NumericalAnalysis.NonlinearEquations.norm_sub_le_of_radiiPolynomial_of_mem_Ioc`, `NumericalAnalysis.NonlinearEquations.radiiPolynomial_existsUnique_zero_of_le`, `NumericalAnalysis.NonlinearEquations.radiiPolynomial_existsUnique_zero_of_mem_Ioc`.
- **Finite-dimensional $\ell^\infty$ specializations**: `NumericalAnalysis.NonlinearEquations.linfty_opNorm_mulVec_le_of_rowSum_le`, `NumericalAnalysis.NonlinearEquations.radiiPolynomial_piInf`, `NumericalAnalysis.NonlinearEquations.norm_sub_le_of_radiiPolynomial_piInf`, `NumericalAnalysis.NonlinearEquations.piLpTopMulVecCLM`, `NumericalAnalysis.NonlinearEquations.piLpTopMulVecCLM_def`, `NumericalAnalysis.NonlinearEquations.piLpTopMulVecCLM_apply`, `NumericalAnalysis.NonlinearEquations.radiiPolynomial_piLpTop`, `NumericalAnalysis.NonlinearEquations.norm_sub_le_of_radiiPolynomial_piLpTop`.
- **Witnesses and sharpness counterexamples**: `NumericalAnalysis.NonlinearEquations.exists_planar_radiiPolynomial_witness`, `NumericalAnalysis.NonlinearEquations.radiiPolynomial_openDomain_sharpness`, `NumericalAnalysis.NonlinearEquations.radiiPolynomial_contraction_sharpness`, `NumericalAnalysis.NonlinearEquations.radiiPolynomial_injectivity_sharpness`.

**Sources**: [Allgower & Georg 1990](https://doi.org/10.1007/978-3-642-61257-2), *Numerical Continuation Methods*; [Day, Lessard & Mischaikow 2007](https://doi.org/10.1137/050645968), *Validated Continuation for Equilibria of PDEs*; [Hungria, Lessard & Mireles James 2015](https://doi.org/10.1090/mcom/3046), *Rigorous numerics for analytic solutions of differential equations: the radii polynomial approach*


### Scalar Rootfinding Steps and Order $1 + \sqrt{3}$ Two-Step Error Recurrences

`PaperLib.NumericalAnalysis.NonlinearEquations.TwoStepRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NonlinearEquations/TwoStepRecurrence.lean) · 30 public theorems · 5 definitions · 753 lines

Flags: 2 formalization caveats

Field-generic scalar Newton and secant operators together with linear and super-quadratic two-step error recurrence analysis of order $1 + \sqrt{3}$:

1. **Scalar Newton and secant steps**: `newtonScalarStep` and `secantScalarStep` over an arbitrary field `K`, with symmetry `secantScalarStep_symm` when `f x₀ ≠ f x₁`.
2. **Linear two-step recurrence**: the characteristic root `twoStepOrder = 1 + √3` and conjugate `twoStepConjugate = 1 - √3` of `p ^ 2 = 2 * p + 2`, closed-form Binet representation `linearRecurrenceTwo_eq_binet`, and ratio limits `tendsto_linearRecurrenceTwo_div_succ` for `a (n + 2) = 2 * (a (n + 1) + a n)`.
3. **Super-quadratic recurrence convergence and exact order limits**: decay bounds `exists_decay_of_mul_sq_recurrence` under `|e (n + 2)| ≤ C * (|e n| * |e (n + 1)|) ^ 2` when `max |e 0| |e 1| < C ^ (-1 / 3)`, asymptotic Q-order and R-order `1 + √3` limits with asymptotic factor `L ^ (1 / √3)`, and the boundary counterexample `not_tendsto_zero_of_mul_sq_boundary` at `C = 1`.

**Main declarations**

- `NumericalAnalysis.NonlinearEquations.newtonScalarStep`
- `NumericalAnalysis.NonlinearEquations.secantScalarStep`
- `NumericalAnalysis.NonlinearEquations.secantScalarStep_symm`
- `NumericalAnalysis.NonlinearEquations.twoStepOrder`
- `NumericalAnalysis.NonlinearEquations.twoStepConjugate`
- `NumericalAnalysis.NonlinearEquations.twoStepOrder_sq`
- `NumericalAnalysis.NonlinearEquations.twoStepConjugate_sq`
- `NumericalAnalysis.NonlinearEquations.linearRecurrenceTwo`
- `NumericalAnalysis.NonlinearEquations.linearRecurrenceTwo_eq_binet`
- `NumericalAnalysis.NonlinearEquations.tendsto_linearRecurrenceTwo_div_pow`
- `NumericalAnalysis.NonlinearEquations.tendsto_linearRecurrenceTwo_div_succ`
- `NumericalAnalysis.NonlinearEquations.abs_le_of_mul_sq_recurrence`
- `NumericalAnalysis.NonlinearEquations.exists_decay_of_mul_sq_recurrence`
- `NumericalAnalysis.NonlinearEquations.tendsto_abs_div_rpow_twoStepOrder_of_mul_sq_asymptotic`
- `NumericalAnalysis.NonlinearEquations.tendsto_log_div_of_mul_sq_asymptotic`
- `NumericalAnalysis.NonlinearEquations.tendsto_rpow_neg_log_of_mul_sq_asymptotic`
- `NumericalAnalysis.NonlinearEquations.not_tendsto_zero_of_mul_sq_boundary`

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Dennis & Schnabel 1996](https://doi.org/10.1137/1.9781611971200), *Numerical Methods for Unconstrained Optimization and Nonlinear Equations*


