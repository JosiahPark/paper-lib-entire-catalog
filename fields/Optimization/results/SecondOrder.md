# Second Order

Area `PaperLib.Optimization.SecondOrder` of DeepMind's PaperLib: 19 modules, 835 public theorems, 131 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CubicRegularization` | 40 | Cubic Regularization Subproblems, Uniform Convexity, and Gradient Dominance |
| `CubicRegularization/Convergence` | 22 | Hilbert-Space Adaptive Cubic Regularization Convergence Theory |
| `CubicRegularization/SR1` | 44 | Symmetric Rank-One Quasi-Newton Updates and Compact Spectral Representations |
| `CubicRegularization/ShapeNorm` | 28 | Shape-Changing $\ell_3$-Rotated Norms and Closed-Form Cubic Subproblems |
| `GaussNewton` | 58 | Affine-Invariant Newton–Mysovskii and Outer-Inverse Gauss–Newton Convergence |
| `InexactNewton/Banach` | 71 | Banach-Space Inexact Newton Methods: Local Convergence, Forcing Terms, and Hermite Backtracking |
| `InexactNewton/Basic` | 79 | One-Dimensional Inexact Newton Iteration: Definitions, Contraction Factors, and Step Bounds |
| `InexactNewton/Convergence` | 21 | One-Dimensional Inexact Newton Iteration: Drift Tracking, Global Convergence, and Sharpness |
| `LPHoffmanBlockAngularInterop/HoffmanBlockBridge` | 37 | Interoperability Bridge: Row Bases, Hoffman Surjective Index Sets, and Block-Angular Systems |
| `MonotoneNewton` | 25 | Monotone Univariate Newton–Raphson Convergence and Parameterized Roots |
| `NesterovPolyakSelfConcord/CubicDampedNewton` | 35 | Cubic-Regularized Newton and Self-Concordant Second-Order Methods |
| `NeumannPreconditioner/Basic` | 40 | Truncated Neumann Series Preconditioners and Polyak–Łojasiewicz Convergence |
| `NeumannPreconditioner/GaussianBartlett` | 49 | Gauss–Newton Curvature Decompositions and Gaussian Bartlett Identities |
| `NewtonKantorovich` | 80 | Affine-Covariant Banach-Space Newton–Kantorovich Theorem |
| `SecondOrderStationarity` | 59 | Second-Order Stationarity, Lipschitz Hessians, and Smooth Finite-Sum Variance Bounds |
| `SecondOrderVector/DirectionalDeriv` | 60 | Demyanov–Pevnyi and Hadamard Second-Order Directional Derivatives |
| `SecondOrderVector/GeneralizedConvexity` | 41 | Pointwise Generalized Convexity and Directional Derivative Inequalities |
| `SecondOrderVector/StrictEfficiency` | 34 | Strict Pareto Efficiency and Strict Efficiency of Order 2 |
| `SelfConcordantNewton/DikinDampedNewton` | 12 | Dikin Ellipsoid, Loewner Hessian Sandwich, and Self-Concordant Damped Newton Methods |

### Cubic Regularization Subproblems, Uniform Convexity, and Gradient Dominance

`PaperLib.Optimization.SecondOrder.CubicRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/CubicRegularization.lean) · 40 public theorems · 3 definitions · 859 lines

Cubic-regularized second-order subproblems, Nesterov–Polyak necessary and sufficient global optimality conditions, first-order supporting lower bounds for uniformly convex functions, and `(τ, α)`-gradient dominance criteria on real inner product and normed spaces.

**Main declarations**

- `PaperLib.UniformConvexOn.{add_add_le_of_hasLineDerivWithinAt, add_add_le_of_hasFDerivWithinAt, add_inner_add_le_of_hasFDerivAt}`: first-order supporting lower bounds for uniformly convex functions.
- `PaperLib.Optimization.cubicSubproblemModel`, `PaperLib.Optimization.hasFDerivAt_norm_cube`, `PaperLib.Optimization.hasFDerivAt_cubicSubproblemModel`, `PaperLib.Optimization.IsCubicSubproblemMin`: cubic regularization subproblem model, calculus, and global minimality predicate.
- `PaperLib.Optimization.exists_isCubicSubproblemMin`, `PaperLib.Optimization.IsCubicSubproblemMin.{grad_eq_zero, inner_add_cubic_eq_zero, norm_add_apply_eq, inner_add_half_mul_norm_sq_nonneg, neg_half_mul_norm_mul_norm_sq_le_inner, apply_le_neg_mul_norm_cube}`, `PaperLib.Optimization.isCubicSubproblemMin_of_grad_eq_zero_of_inner_nonneg`: finite-dimensional existence and Nesterov–Polyak necessary and sufficient optimality conditions.
- `PaperLib.Optimization.IsGradientDominated`, `PaperLib.Optimization.isPolyakLojasiewicz_iff_isGradientDominated`, `PaperLib.Optimization.IsGradientDominated.{of_convexOn, of_uniformConvexOn, of_uniformConvexOn_isMin}`: `(τ, α)`-gradient dominance, Polyak–Łojasiewicz equivalence, bounded convex diameter bound, and uniform convexity criterion.
- `PaperLib.Optimization.{isGradientDominated_norm_sq, not_isGradientDominated_norm_sq_of_lt, not_isGradientDominated_norm_sq_of_two_lt}`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — First-order supporting inequality for uniformly convex functions, Frechet derivative of the cubic model, and gradient-dominance implications. (4 declarations; Nesterov & Polyak 2006)

**Sources**: [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*


### Hilbert-Space Adaptive Cubic Regularization Convergence Theory

`PaperLib.Optimization.SecondOrder.CubicRegularization.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/CubicRegularization/Convergence.lean) · 22 public theorems · 4 definitions · 1,316 lines

Flags: 1 formalization caveat

Global first-order convergence theory for Adaptive Regularization using Cubics (ARCs) on arbitrary real inner product and Hilbert spaces, supporting arbitrary quasi-Newton Hessian approximations `B_k : X →L[ℝ] X` (possibly indefinite and non-symmetric) and shape-changing cubic regularizers `Phi_k : X → ℝ` equivalent to the Hilbert norm:

1. **Cubic model and ARCs update functions** (`PaperLib.Optimization.hilbertCubicModel`, `PaperLib.Optimization.arcsRatio`, `PaperLib.Optimization.arcsNextTheta`, `PaperLib.Optimization.arcsNextMu`): exact signed actual-to-model reduction ratio `(f x - f (x + s)) / (-mVal)`, iterate acceptance rule, and regularization-parameter update with positive-mu invariance.
2. **Cauchy decrease and step bounds** (`PaperLib.Optimization.cauchy_decrease_hilbertCubicModel`, `PaperLib.Optimization.cauchy_decrease_hilbertCubicModel_of_isMin`, `PaperLib.Optimization.norm_step_le_of_hilbertCubicModel_nonpos`, `PaperLib.Optimization.one_sub_arcsRatio_le_of_osc`): quantitative model reduction along the negative-gradient ray, cubic-coercivity step upper bound, and ratio-residual Taylor bound.
3. **Global first-order convergence** (`PaperLib.Optimization.hilbert_arcs_liminf_eq_zero`, `PaperLib.Optimization.hilbert_arcs_liminf_eq_zero_of_isMin`, `PaperLib.Optimization.hilbert_arcs_tendsto_zero`, `PaperLib.Optimization.hilbert_arcs_tendsto_zero_of_isMin`): Cartis–Gould–Toint `liminf ‖g_k‖ = 0` convergence on general real Hilbert spaces (without finite-dimensional compactness or uniform gradient continuity) and full-sequence convergence `‖g_k‖ → 0` under uniform continuity along step-vanishing subsequences.
4. **Sharpness properties**: necessity of the negative sign in `arcsRatio` (showing `(f x - f (x + s)) / m_k s < 0` on decreasing quadratic steps) and of the expansion condition `2 < gamma1 + gamma2` (constant `mu_k` stagnation at a non-stationary point when `gamma1 = gamma2 = 1`).

**Main declarations**

- **ARCs definitions**: `PaperLib.Optimization.hilbertCubicModel`, `PaperLib.Optimization.hilbertCubicModel_def`, `PaperLib.Optimization.hilbertCubicModel_zero`, `PaperLib.Optimization.hilbertCubicModel_zero_of_map_zero`, `PaperLib.Optimization.arcsRatio`, `PaperLib.Optimization.arcsRatio_def`, `PaperLib.Optimization.arcsRatio_zero_model`, `PaperLib.Optimization.arcsRatio_zero_step`, `PaperLib.Optimization.arcsNextTheta`, `PaperLib.Optimization.arcsNextTheta_def`, `PaperLib.Optimization.arcsNextTheta_of_le`, `PaperLib.Optimization.arcsNextTheta_of_lt`, `PaperLib.Optimization.arcsNextMu`, `PaperLib.Optimization.arcsNextMu_def`, `PaperLib.Optimization.arcsNextMu_of_gt`, `PaperLib.Optimization.arcsNextMu_of_mem_Icc`, `PaperLib.Optimization.arcsNextMu_of_lt`, `PaperLib.Optimization.arcsNextMu_pos`.
- **Cauchy decrease and step bounds**: `PaperLib.Optimization.cauchy_decrease_hilbertCubicModel`, `PaperLib.Optimization.cauchy_decrease_hilbertCubicModel_of_isMin`, `PaperLib.Optimization.norm_step_le_of_hilbertCubicModel_nonpos`, `PaperLib.Optimization.one_sub_arcsRatio_le_of_osc`.
- **Global convergence**: `PaperLib.Optimization.hilbert_arcs_liminf_eq_zero`, `PaperLib.Optimization.hilbert_arcs_liminf_eq_zero_of_isMin`, `PaperLib.Optimization.hilbert_arcs_tendsto_zero`, `PaperLib.Optimization.hilbert_arcs_tendsto_zero_of_isMin`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Cartis, Gould & Toint 2009](https://doi.org/10.1007/s10107-009-0286-5), *Adaptive cubic regularisation methods for unconstrained optimization. Part I: motivation, convergence and numerical results*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*


### Symmetric Rank-One Quasi-Newton Updates and Compact Spectral Representations

`PaperLib.Optimization.SecondOrder.CubicRegularization.SR1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/CubicRegularization/SR1.lean) · 44 public theorems · 10 definitions · 1,336 lines

Flags: 1 formalization caveat

This module develops the symmetric rank-one (SR1) quasi-Newton Hessian approximation, the safeguarded denominator acceptance condition and Frobenius/spectral norm bounds for limited-memory windows, the Byrd–Nocedal–Schnabel compact representation, and the partial eigendecomposition and gradient-aligned orthogonal complement construction.

**Main declarations**

- **Single-step SR1**: `PaperLib.Optimization.sr1Residual`, `PaperLib.Optimization.sr1Update`, `PaperLib.Optimization.sr1Accept`, `PaperLib.Optimization.isSymm_sr1Update`, `PaperLib.Optimization.sr1Update_mulVec`, `PaperLib.Optimization.sr1Update_zero_denom`, `PaperLib.Optimization.sr1Update_mulVec_eq`, `PaperLib.Optimization.frobeniusNorm_vecMulVec_self`, `PaperLib.Optimization.frobeniusNorm_sr1Update_sub_eq`, `PaperLib.Optimization.frobeniusNorm_sr1Update_sub_le_div`, `PaperLib.Optimization.frobeniusNorm_sr1Update_sub_le_of_accept`, `PaperLib.Optimization.frobeniusNorm_sub_sr1Update_le`.
- **Iterated SR1 and limited-memory windows**: `PaperLib.Optimization.sr1Seq`, `PaperLib.Optimization.sr1Window`, `PaperLib.Optimization.sr1WindowAccepted`, `PaperLib.Optimization.isSymm_sr1Seq`, `PaperLib.Optimization.isSymm_sr1Window`, `PaperLib.Optimization.frobeniusNorm_sr1Seq_le`, `PaperLib.Optimization.frobeniusNorm_sr1Window_le`, `PaperLib.Optimization.frobeniusNorm_smul_one_eq`, `PaperLib.Optimization.frobeniusNorm_smul_one`, `PaperLib.Optimization.frobeniusNorm_sr1Window_smul_one_le`, `PaperLib.Optimization.frobeniusNorm_sr1Window_scaled_le`, `PaperLib.Optimization.frobeniusNorm_sr1Window_scaled_le_of_abs_le`, `PaperLib.Optimization.opNorm_toEuclideanLin_sr1Window_le`.
- **Byrd–Nocedal–Schnabel compact representation**: `PaperLib.Optimization.sr1ColsMatrix`, `PaperLib.Optimization.sr1CompactPsi`, `PaperLib.Optimization.sr1CompactKernel`, `PaperLib.Optimization.sr1CompactMatrix`, `PaperLib.Optimization.isSymm_sr1CompactKernel`, `PaperLib.Optimization.isSymm_sr1CompactMatrix`, `PaperLib.Optimization.sr1Seq_eq_sr1CompactMatrix`.
- **Partial eigendecomposition and aligned orthogonal complement**: `PaperLib.Optimization.exists_partial_eigendecomp_of_compact`, `PaperLib.Optimization.exists_orthonormal_complement_aligned`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Conn, Gould & Toint 1991](https://doi.org/10.1007/bf01594934), *Convergence of quasi-Newton matrices generated by the symmetric rank one update*; [Cartis, Gould & Toint 2009](https://doi.org/10.1007/s10107-009-0286-5), *Adaptive cubic regularisation methods for unconstrained optimization. Part I: motivation, convergence and numerical results*


### Shape-Changing $\ell_3$-Rotated Norms and Closed-Form Cubic Subproblems

`PaperLib.Optimization.SecondOrder.CubicRegularization.ShapeNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/CubicRegularization/ShapeNorm.lean) · 28 public theorems · 8 definitions · 922 lines

Reusable infrastructure for cubic regularization in a rotated $\ell_3$ shape-changing norm:

1. **Shape-changing $\ell_3$-rotated norm**: `PaperLib.Optimization.shapeNorm U s := ‖WithLp.toLp 3 (Uᵀ *ᵥ s)‖` for `U : Matrix ι ι ℝ`, its norm properties, cubic-sum identity, and Hölder equivalence `n^{-1/6} ‖s‖_2 ≤ ‖s‖_U ≤ ‖s‖_2` for orthogonal `U` (`Uᵀ * U = 1`).
2. **Exact 1D cubic minimizer**: `PaperLib.Optimization.cubic1D`, `PaperLib.Optimization.smoothCubicCoeff`, and `PaperLib.Optimization.cubic1DMin` (handling both `g ≠ 0 ∨ 0 ≤ lam` and `g = 0 ∧ lam < 0`), with global optimality `PaperLib.Optimization.cubic1DMin_isMinOn` and `PaperLib.Optimization.smoothCubicCoeff_mul_neg_eq_cubic1DMin_of`.
3. **Separable cubic models & practical $\mathbf{U}_\perp$-free step**: `PaperLib.Optimization.cubicModel`, `PaperLib.Optimization.cubicModel_min_of_diag`, `PaperLib.Optimization.practicalAlphaStar`, and `PaperLib.Optimization.cubicPracticalStep`, globally optimal when `U_perp` is residual-aligned.
4. **Private sharpness and degeneracy witnesses**: `Fin 2` non-trivial rotation tightness/strictness witnesses and the `g = 0, lam = -2, mu = 1` witness showing `0` is a strict local maximum whereas `PaperLib.Optimization.cubic1DMin` attains the global minimum `-4 / 3`.

**Main declarations**

- **Shape-changing norm**: `PaperLib.Optimization.shapeNorm`, `PaperLib.Optimization.shapeNorm_def`, `PaperLib.Optimization.shapeNorm_nonneg`, `PaperLib.Optimization.shapeNorm_zero`, `PaperLib.Optimization.shapeNorm_smul`, `PaperLib.Optimization.shapeNorm_add_le`, `PaperLib.Optimization.shapeNorm_cube_eq_sum`, `PaperLib.Optimization.shapeNorm_eq_zero_iff`, `PaperLib.Optimization.l3_norm_le_l2_norm`, `PaperLib.Optimization.l2_norm_le_card_rpow_mul_l3_norm`, `PaperLib.Optimization.shapeNorm_le_norm`, `PaperLib.Optimization.norm_le_card_rpow_mul_shapeNorm`.
- **1D cubic minimization**: `PaperLib.Optimization.cubic1D`, `PaperLib.Optimization.cubic1D_def`, `PaperLib.Optimization.cubic1D_zero`, `PaperLib.Optimization.smoothCubicCoeff`, `PaperLib.Optimization.smoothCubicCoeff_def`, `PaperLib.Optimization.smoothCubicCoeff_nonneg`, `PaperLib.Optimization.cubic1DMin`, `PaperLib.Optimization.cubic1DMin_def`, `PaperLib.Optimization.smoothCubicCoeff_mul_neg_eq_cubic1DMin_of`, `PaperLib.Optimization.cubic1DMin_isMinOn`, `PaperLib.Optimization.cubic1D_cubic1DMin_le_zero`.
- **Separable cubic model & practical step**: `PaperLib.Optimization.cubicModel`, `PaperLib.Optimization.cubicModel_def`, `PaperLib.Optimization.cubicModel_zero`, `PaperLib.Optimization.cubicModel_eq_sum`, `PaperLib.Optimization.cubicModel_min_of_diag`, `PaperLib.Optimization.practicalAlphaStar`, `PaperLib.Optimization.practicalAlphaStar_def`, `PaperLib.Optimization.cubicPracticalStep`, `PaperLib.Optimization.cubicPracticalStep_def`, `PaperLib.Optimization.gPerpNorm_eq_norm_perp`, `PaperLib.Optimization.cubicPracticalStep_isMin`, `PaperLib.Optimization.cubicPracticalStep_eq_matrix_formula`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Nesterov 2007](https://doi.org/10.1007/s10107-006-0089-x), *Accelerating the cubic regularization of Newton's method on convex problems*; [Cartis, Gould & Toint 2009](https://doi.org/10.1007/s10107-009-0286-5), *Adaptive cubic regularisation methods for unconstrained optimization. Part I: motivation, convergence and numerical results*


### Affine-Invariant Newton–Mysovskii and Outer-Inverse Gauss–Newton Convergence

`PaperLib.Optimization.SecondOrder.GaussNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/GaussNewton.lean) · 58 public theorems · 13 definitions · 1,427 lines

Flags: 1 formalization caveat

Quantitative local quadratic convergence theory in real Banach and Hilbert spaces for:

1. **Affine-invariant Newton–Mysovskii iteration** (`PaperLib.Optimization.HasMysovskiiConditionOn`, `PaperLib.Optimization.mysovskiiNewtonIter`, `PaperLib.Optimization.tendsto_mysovskiiNewtonIter`): exact Newton steps $p_{k+1} = p_k - DN(p_k)^{-1}(N(p_k) - y)$ under the affine-invariant Mysovskii bound on $\|DN(q)^{-1}(DN(p + s(q - p)) - DN(p))(q - p)\|$ over convex $D$.
2. **Outer-inverse Gauss–Newton iteration** (`PaperLib.Optimization.outerRangeInv`, `PaperLib.Optimization.outerGaussNewtonStep`, `PaperLib.Optimization.outerGaussNewtonIter`, `PaperLib.Optimization.tendsto_outerGaussNewtonIter`): Gauss–Newton iterations for $N = F \circ \Psi$ with injective $F \colon X \to Y$ and bounded left-inverse family $B(p) \circ D\Psi(p) = \mathrm{id}_P$.
3. **True Moore–Penrose Gauss–Newton iteration** (`PaperLib.Optimization.moorePenroseGaussNewtonStep`, `PaperLib.Optimization.moorePenroseGaussNewtonIter`, `PaperLib.Optimization.tendsto_moorePenroseGaussNewtonIter`): reduction of $p_{k+1} = p_k - DN(p_k)^+(N(p_k) - y)$ to the outer-inverse theory when $P, Y$ are complete real Hilbert spaces with $P$ finite-dimensional and $DN(p)$ injective.
4. **Ball-centering sharpness counterexample** (`PaperLib.Optimization.exists_mysovskii_closedBall_init_leaves_domain`), together with private non-vacuity witnesses for each convergence theorem.

**Main declarations**

- `PaperLib.Optimization.mysovskiiNewtonStep`, `PaperLib.Optimization.mysovskiiNewtonIter`, `PaperLib.Optimization.HasMysovskiiConditionOn`, `PaperLib.Optimization.HasMysovskiiConditionOn.of_hasFDerivAt`, `PaperLib.Optimization.HasMysovskiiConditionOn.of_contDiffOn`, `PaperLib.Optimization.HasMysovskiiConditionOn.comp_continuousLinearEquiv`, `PaperLib.Optimization.hasMysovskiiConditionOn_continuousLinearEquiv_comp_iff`, `PaperLib.Optimization.HasMysovskiiConditionOn.sub_eq_intervalIntegral`, `PaperLib.Optimization.HasMysovskiiConditionOn.norm_mysovskiiNewtonStep_sub_le`, `PaperLib.Optimization.HasMysovskiiConditionOn.mysovskiiNewtonIter_mem_closedBall`, `PaperLib.Optimization.HasMysovskiiConditionOn.norm_mysovskiiNewtonIter_succ_sub_le`, `PaperLib.Optimization.HasMysovskiiConditionOn.norm_mysovskiiNewtonIter_sub_le_linear`, `PaperLib.Optimization.HasMysovskiiConditionOn.norm_mysovskiiNewtonIter_sub_le_quadratic`, `PaperLib.Optimization.tendsto_mysovskiiNewtonIter`.
- `PaperLib.Optimization.outerRangeInv`, `PaperLib.Optimization.outerGaussNewtonStep`, `PaperLib.Optimization.outerGaussNewtonIter`, `PaperLib.Optimization.norm_outerGaussNewtonStep_sub_le`, `PaperLib.Optimization.outerGaussNewtonIter_mem_closedBall`, `PaperLib.Optimization.norm_outerGaussNewtonIter_succ_sub_le`, `PaperLib.Optimization.norm_outerGaussNewtonIter_sub_le_linear`, `PaperLib.Optimization.norm_outerGaussNewtonIter_sub_le_quadratic`, `PaperLib.Optimization.tendsto_outerGaussNewtonIter`, `PaperLib.Optimization.tendsto_outerGaussNewtonIter_of_hasFDerivAt`.
- `PaperLib.Optimization.moorePenroseGaussNewtonStep`, `PaperLib.Optimization.moorePenroseGaussNewtonIter`, `PaperLib.Optimization.moorePenroseGaussNewtonIter_mem_closedBall`, `PaperLib.Optimization.norm_moorePenroseGaussNewtonIter_succ_sub_le`, `PaperLib.Optimization.norm_moorePenroseGaussNewtonIter_sub_le_linear`, `PaperLib.Optimization.norm_moorePenroseGaussNewtonIter_sub_le_quadratic`, `PaperLib.Optimization.tendsto_moorePenroseGaussNewtonIter`, `PaperLib.Optimization.tendsto_moorePenroseGaussNewtonIter_of_hasFDerivAt`.
- `PaperLib.Optimization.exists_mysovskii_closedBall_init_leaves_domain`.

**Sources**: [Deuflhard 2011](https://doi.org/10.1007/978-3-642-23899-4), *Newton Methods for Nonlinear Problems*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Cominetti 1990](https://doi.org/10.1007/bf01445166), *Metric regularity, tangent sets, and second-order optimality conditions*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Drusvyatskiy & Lewis 2018](https://doi.org/10.1287/moor.2017.0889), *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*


### Banach-Space Inexact Newton Methods: Local Convergence, Forcing Terms, and Hermite Backtracking

`PaperLib.Optimization.SecondOrder.InexactNewton.Banach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/InexactNewton/Banach.lean) · 71 public theorems · 13 definitions · 1,460 lines

Banach- and Hilbert-space theory for inexact Newton methods $F'(x_j) s_j = -F(x_j) + r_j$ with $\|r_j\| \le \eta_j \|F(x_j)\|$, covering Dembo--Eisenstat--Steihaug local linear, superlinear, and quadratic convergence in the affine-invariant $L_\star$-norm, Kantorovich exact-Newton specialization, Eisenstat--Walker Choice 1 and Choice 2 forcing rules with safeguards and Fibonacci $R$-superlinear order, Hermite quadratic backtracking, and Armijo step existence.

**Main definitions**

- `PaperLib.Optimization.InexactNewton.inexactResidual`, `PaperLib.Optimization.InexactNewton.IsInexactStep`, `PaperLib.Optimization.InexactNewton.IsInexactNewtonSeq`, `PaperLib.Optimization.InexactNewton.IsDampedInexactNewtonSeq`.
- `PaperLib.Optimization.InexactNewton.hermiteQuadInterp`, `PaperLib.Optimization.InexactNewton.hermiteQuadMinStep`.
- `PaperLib.Optimization.InexactNewton.ewForcingChoice1`, `PaperLib.Optimization.InexactNewton.ewForcingChoice1Safeguard`, `PaperLib.Optimization.InexactNewton.ewForcingChoice2`, `PaperLib.Optimization.InexactNewton.ewForcingChoice2Safeguard`, `PaperLib.Optimization.InexactNewton.clampForcing`.

**Main results**

- `PaperLib.Optimization.InexactNewton.IsInexactStep.smul`, `PaperLib.Optimization.InexactNewton.HasKantorovichConditionOn.isInexactNewtonSeq`, `PaperLib.Optimization.InexactNewton.IsDampedInexactNewtonSeq.to_unit_step`, `PaperLib.Optimization.InexactNewton.IsDampedInexactNewtonSeq.tendsto_apply_zero`.
- `PaperLib.Optimization.InexactNewton.norm_sub_sub_fderiv_le_of_lip`, `PaperLib.Optimization.InexactNewton.norm_apply_sub_equiv_le_of_closedBall`, `PaperLib.Optimization.InexactNewton.norm_apply_sub_fderiv_le_of_closedBall`, `PaperLib.Optimization.InexactNewton.isInvertible_fderiv_of_mem_closedBall`, `PaperLib.Optimization.InexactNewton.norm_add_step_sub_le_of_isInexactStep`, `PaperLib.Optimization.InexactNewton.norm_equiv_add_step_sub_le_of_isInexactStep`, `PaperLib.Optimization.InexactNewton.tendsto_isInexactNewtonSeq_linear`, `PaperLib.Optimization.InexactNewton.tendsto_isInexactNewtonSeq_superlinear`, `PaperLib.Optimization.InexactNewton.exists_delta_tendsto_isInexactNewtonSeq_superlinear`, `PaperLib.Optimization.InexactNewton.isInexactNewtonSeq_quadratic_of_mem_closedBall`, `PaperLib.Optimization.InexactNewton.tendsto_isInexactNewtonSeq_quadratic`.
- `PaperLib.Optimization.InexactNewton.hermiteQuadMinStep_mem_Ioc`, `PaperLib.Optimization.InexactNewton.hermiteQuadMinStep_mem_Ioc_of_inexact_armijo`, `PaperLib.Optimization.InexactNewton.hasDerivAt_norm_sq_add_smul`, `PaperLib.Optimization.InexactNewton.inner_le_neg_one_sub_mul_norm_sq_of_isInexactStep`, `PaperLib.Optimization.InexactNewton.exists_armijo_damping_step`, `PaperLib.Optimization.InexactNewton.exists_armijo_scaled_inexact_step`.
- `PaperLib.Optimization.InexactNewton.ewForcingChoice1_le_of_isInexactStep`, `PaperLib.Optimization.InexactNewton.ewForcingChoice1_le_mul_norm_sub`, `PaperLib.Optimization.InexactNewton.ewForcingChoice2_le_of_mem_closedBall`, `PaperLib.Optimization.InexactNewton.tendsto_safeguarded_choice1_forcing_zero`, `PaperLib.Optimization.InexactNewton.tendsto_safeguarded_choice2_forcing_zero`, `PaperLib.Optimization.InexactNewton.ewForcingChoice1_two_step_fib`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Dembo, Eisenstat & Steihaug 1982](https://doi.org/10.1137/0719025), *Inexact Newton Methods*; [Eisenstat & Walker 1996](https://doi.org/10.1137/0917003), *Choosing the Forcing Terms in an Inexact Newton Method*; [Eisenstat & Walker 1994](https://doi.org/10.1137/0804022), *Globally Convergent Inexact Newton Methods*


### One-Dimensional Inexact Newton Iteration: Definitions, Contraction Factors, and Step Bounds

`PaperLib.Optimization.SecondOrder.InexactNewton.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/InexactNewton/Basic.lean) · 79 public theorems · 28 definitions · 1,345 lines

Core one-dimensional definitions, algebraic APIs, contraction factors, drift bounds, asymmetric Lyapunov norms, single-step contraction and clamping lemmas, and scalar `Filter.limsup` recurrence estimates for exact, inexact, fixed-gain, and safeguarded Newton iterations over `ℝ` under standard Lean axioms.

**Main definitions**

- Iteration schemes and predicates: `PaperLib.Optimization.InexactNewton.trackingResidual`, `PaperLib.Optimization.InexactNewton.fixedGainIter`, `PaperLib.Optimization.InexactNewton.newtonGain`, `PaperLib.Optimization.InexactNewton.newtonStep`, `PaperLib.Optimization.InexactNewton.newtonIter`, `PaperLib.Optimization.InexactNewton.inexactNewtonGain`, `PaperLib.Optimization.InexactNewton.inexactNewtonStep`, `PaperLib.Optimization.InexactNewton.inexactNewtonIter`, `PaperLib.Optimization.InexactNewton.timeVaryingInexactNewtonIter`, `PaperLib.Optimization.InexactNewton.lowerGuard`, `PaperLib.Optimization.InexactNewton.lowerGuardedInexactNewtonStep`, `PaperLib.Optimization.InexactNewton.lowerGuardedInexactNewtonIter`, `PaperLib.Optimization.InexactNewton.boxClampedInexactNewtonStep`, `PaperLib.Optimization.InexactNewton.boxClampedInexactNewtonIter`, `PaperLib.Optimization.InexactNewton.boundedStepInexactNewtonStep`, `PaperLib.Optimization.InexactNewton.boundedStepInexactNewtonIter`, `PaperLib.Optimization.InexactNewton.HasUniformDerivMagBounds`, `PaperLib.Optimization.InexactNewton.HasUniformPosDerivBounds`, `PaperLib.Optimization.InexactNewton.relDerivError`, `PaperLib.Optimization.InexactNewton.HasBoundedRelDerivError`.
- Contraction factors, drift bounds, and asymmetric Lyapunov norm: `PaperLib.Optimization.InexactNewton.convexLyapunovWeight`, `PaperLib.Optimization.InexactNewton.inexactNewtonContractionFactor`, `PaperLib.Optimization.InexactNewton.convexInexactNewtonContractionFactor`, `PaperLib.Optimization.InexactNewton.oneSidedConvexContractionFactor`, `PaperLib.Optimization.InexactNewton.inexactNewtonDriftBound`, `PaperLib.Optimization.InexactNewton.convexInexactNewtonDriftBound`, `PaperLib.Optimization.InexactNewton.oneSidedConvexDriftBound`, `PaperLib.Optimization.InexactNewton.asymNorm`.

**Main results**

- Contraction factor and monotonicity estimates: `PaperLib.Optimization.InexactNewton.inexactNewtonContractionFactor_mem_Ico`, `PaperLib.Optimization.InexactNewton.convexLyapunovWeight_pos`, `PaperLib.Optimization.InexactNewton.convexInexactNewtonContractionFactor_mem_Ico`, `PaperLib.Optimization.InexactNewton.oneSidedConvexContractionFactor_mem_Ico`, `PaperLib.Optimization.InexactNewton.strictMono_inexactNewtonDriftBound`, `PaperLib.Optimization.InexactNewton.strictMono_convexInexactNewtonDriftBound`, `PaperLib.Optimization.InexactNewton.strictMono_oneSidedConvexDriftBound`.
- Step contraction, calculus, clamping, and recurrence estimates: `PaperLib.Optimization.InexactNewton.hasBoundedRelDerivError_iff_relDerivError_le`, `PaperLib.Optimization.InexactNewton.deriv_const_sign_on_convex`, `PaperLib.Optimization.InexactNewton.mvt_on_convex`, `PaperLib.Optimization.InexactNewton.abs_sub_bounds_of_hasUniformDerivMagBounds`, `PaperLib.Optimization.InexactNewton.step_dist_to_exact_le`, `PaperLib.Optimization.InexactNewton.nonexpansive_clamp_sub`, `PaperLib.Optimization.InexactNewton.oneStep_curvatureFree`, `PaperLib.Optimization.InexactNewton.oneStep_convex_signed`, `PaperLib.Optimization.InexactNewton.oneStep_convex_oneSided_signed`, `PaperLib.Optimization.InexactNewton.clamp_boundary_prop`, `PaperLib.Optimization.InexactNewton.limsup_le_of_linear_recurrence`, `PaperLib.Optimization.InexactNewton.limsup_le_of_clamped_recurrence`, `PaperLib.Optimization.InexactNewton.tendsto_of_limsup_zero_residual`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Dembo, Eisenstat & Steihaug 1982](https://doi.org/10.1137/0719025), *Inexact Newton Methods*; [Eisenstat & Walker 1994](https://doi.org/10.1137/0804022), *Globally Convergent Inexact Newton Methods*


### One-Dimensional Inexact Newton Iteration: Drift Tracking, Global Convergence, and Sharpness

`PaperLib.Optimization.SecondOrder.InexactNewton.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/InexactNewton/Convergence.lean) · 21 public theorems · 0 definitions · 1,223 lines

Building on `PaperLib.Optimization.SecondOrder.InexactNewton.Basic`, this module proves time-varying bounded-drift tracking bounds (curvature-free, sharp two-sided convex/concave, one-sided damped, exact-gain, lower-guarded, box-clamped, and step-bounded), stationary convergence theorems, and sharpness counterexamples for $\alpha M < (1 - \alpha) m$ under standard Lean axioms.

**Main results**

- Time-varying tracking: `PaperLib.Optimization.InexactNewton.limsup_residual_timeVarying_curvatureFree`, `PaperLib.Optimization.InexactNewton.limsup_residual_timeVarying_convex_or_concave`, `PaperLib.Optimization.InexactNewton.exists_drift_limsup_lt_of_convex_or_concave`, `PaperLib.Optimization.InexactNewton.limsup_residual_timeVarying_oneSided`, `PaperLib.Optimization.InexactNewton.limsup_residual_timeVarying_exact`, `PaperLib.Optimization.InexactNewton.limsup_residual_lowerGuardedInexactNewtonIter`, `PaperLib.Optimization.InexactNewton.limsup_residual_boxClampedInexactNewtonIter`, `PaperLib.Optimization.InexactNewton.limsup_residual_boundedStepInexactNewtonIter`.
- Stationary convergence: `PaperLib.Optimization.InexactNewton.tendsto_fixedGainIter_stationary`, `PaperLib.Optimization.InexactNewton.tendsto_inexactNewtonIter_of_curvatureFree`, `PaperLib.Optimization.InexactNewton.tendsto_inexactNewtonIter_of_convex_or_concave`, `PaperLib.Optimization.InexactNewton.tendsto_inexactNewtonIter_of_oneSided`, `PaperLib.Optimization.InexactNewton.tendsto_newtonIter_of_convex_or_concave`, `PaperLib.Optimization.InexactNewton.tendsto_lowerGuardedInexactNewtonIter`, `PaperLib.Optimization.InexactNewton.tendsto_boxClampedInexactNewtonIter`, `PaperLib.Optimization.InexactNewton.tendsto_boundedStepInexactNewtonIter`.
- Sharpness: `PaperLib.Optimization.InexactNewton.tendsto_newtonIter_exp_atBot`, `PaperLib.Optimization.InexactNewton.inexactNewtonIter_id_const_sub`, `PaperLib.Optimization.InexactNewton.not_tendsto_inexactNewtonIter_id_neg_half`, `PaperLib.Optimization.InexactNewton.tendsto_abs_inexactNewtonIter_id_atTop`, `PaperLib.Optimization.InexactNewton.exists_smooth_strictConvex_inexactNewton_not_convergent`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Dembo, Eisenstat & Steihaug 1982](https://doi.org/10.1137/0719025), *Inexact Newton Methods*; [Eisenstat & Walker 1994](https://doi.org/10.1137/0804022), *Globally Convergent Inexact Newton Methods*


### Interoperability Bridge: Row Bases, Hoffman Surjective Index Sets, and Block-Angular Systems

`PaperLib.Optimization.SecondOrder.LPHoffmanBlockAngularInterop.HoffmanBlockBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/LPHoffmanBlockAngularInterop/HoffmanBlockBridge.lean) · 37 public theorems · 2 definitions · 1,330 lines

This module connects three linear-programming foundations inside `namespace PaperLib.Optimization.LPBasisHoffmanBlockInterop`:

1. **Row bases and Hoffman surjective index sets**: every row basis `LinearProgramming.IsRowBasis` lies in Hoffman's surjective family `LinearProgramming.IsHoffmanSurjectiveIndexSet`, is maximal among linearly independent row subsets, extends by a non-basis row `p ∉ B` inside `𝒥(A)` iff some basis coordinate `hB.rowCoords (A p) i` is strictly positive, is inclusion-maximal in `𝒥(A)` iff all external row coordinates are nonpositive, and every maximal Hoffman-surjective set spans the full row space and contains a row basis under full column rank.
2. **Assembled block-angular matrix and Schur-complement basis / basic-solution split**: defines `blockAngularMatrix M B M₀` and `packBlockVec y y₀`, equates matrix-vector multiplication with `LinearProgramming.IsBlockAngularSol`, proves that full-matrix row-basis invertibility reduces to the Schur complement under `LinearProgramming.IsBlockInvertible`, lifts Schur-complement basic solutions and unique splits to `LinearProgramming.IsBasicSolution`, and decouples basic solutions when linking blocks vanish (`B = 0`).
3. **Decoupled and block-invertible Hoffman surjective sets and Hoffman constants**: characterizes `IsHoffmanSurjectiveIndexSet` on decoupled block-angular matrices as a Cartesian product across blocks and linking rows, establishes full Hoffman surjectivity for coupled invertible systems with nonsingular Schur complement, and proves exact Hoffman-constant bounds and the maximum formula in the decoupled regime.
4. **Concrete two-block simplex, sharpness, and negative witnesses**: constructs a coupled two-block nonnegative witness certifying all basis, Schur, basic-solution, and Hoffman predicates simultaneously, alongside sharp `Fin 2` separation witnesses.

**Main declarations**

- Row bases & Hoffman surjective sets: `isRowBasis_isHoffmanSurjectiveIndexSet_simp`, `isRowBasis_maximal_linearIndependent_hoffmanSurjective`, `isRowBasis_insert_hoffmanSurjective_iff`, `isRowBasis_maximal_hoffmanSurjective_iff`, `isRowBasis_hoffmanSubsetModulus_pos`, `isRowBasis_inv_hoffmanSubsetModulus_le_hoffmanConstant`, `maximalHoffmanSurjective_span_eq`, `maximalHoffmanSurjective_contains_rowBasis`, `maximalHoffmanSurjective_contains_rowBasis_of_injective`, `exists_maximalHoffmanSurjective_superset`.
- Assembled block-angular matrix & Schur basis split: `blockAngularMatrix`, `packBlockVec`, `blockAngularMatrix_mulVec_packBlockVec_eq_iff`, `isRowBasis_univ_of_isBlockInvertible_block`, `isRowBasis_blockAngularMatrix_univ_iff`, `blockAngular_blockInvertible_basicSol_split`, `blockAngular_blockInvertible_isBasicSolution_of_schur`, `blockAngular_zeroLinking_isBasicSolution_iff`.
- Block-angular Hoffman surjectivity & constants: `blockAngular_decoupled_hoffmanSurjective_prod`, `blockAngular_decoupled_blockInvertible_hoffmanSurjective_iff`, `blockAngular_coupled_blockInvertible_hoffmanSurjective_of_schur`, `hoffmanConstant_blockAngular_zeroLinking_ge_block`, `hoffmanConstant_blockAngular_zeroLinking_ge_linking`, `hoffmanConstant_blockAngular_zeroLinking_le_of_bounds`, `hoffmanConstant_blockAngular_zeroLinking_eq_max`.
- Witnesses: `exists_isRowBasis_strictly_contained_in_hoffmanSurjective_fin2`, `exists_isRowBasis_maximal_hoffmanSurjective_fin2`, `exists_not_blockAngular_hoffmanSurjective_singularSchur_fin2`.

**Literature-linked results**

- *theorem, close match* — Equivalence of LP row bases with maximal Hoffman surjective index sets, inverse-modulus lower bound on the Hoffman constant, and exact max decomposition for decoupled block-angular systems. (3 declarations; Hoffman 1952)

**Sources**: [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Monotone Univariate Newton–Raphson Convergence and Parameterized Roots

`PaperLib.Optimization.SecondOrder.MonotoneNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/MonotoneNewton.lean) · 25 public theorems · 0 definitions · 923 lines

Global interval invariance, monotone convergence, and uniform quadratic error bounds for univariate Newton–Raphson iteration `PaperLib.Optimization.newtonIter` on smooth monotone convex and concave intervals, together with continuous dependence of parameterized strictly monotone roots:

1. **Scalar Newton step and reflection/negation symmetries**: `PaperLib.Optimization.newtonStep_eq_sub_div_deriv` identifies `PaperLib.Optimization.newtonStep h y` with `y - h y / deriv h y` whenever `h : ℝ → ℝ` is differentiable at `y`, while `PaperLib.Optimization.newtonStep_neg`, `PaperLib.Optimization.newtonIter_neg`, `PaperLib.Optimization.newtonStep_comp_neg`, and `PaperLib.Optimization.newtonIter_comp_neg` establish unconditional invariance under output negation and equivariance under input negation.
2. **Global monotone and quadratic convergence of univariate Newton–Raphson iteration**: `PaperLib.Optimization.newtonStep_bounds_Icc_right_pos`, `PaperLib.Optimization.newtonStep_bounds_right`, and `PaperLib.Optimization.newtonStep_bounds_left` prove one-step interval invariance and monotonicity on compact one-sided intervals, and `PaperLib.Optimization.newtonIter_converges_quadratically_Icc_right_pos`, `PaperLib.Optimization.newtonIter_converges_quadratically_right`, and `PaperLib.Optimization.newtonIter_converges_quadratically_left` (with global `ContDiff` specializations `PaperLib.Optimization.newtonIter_converges_quadratically_right_of_contDiff` and `PaperLib.Optimization.newtonIter_converges_quadratically_left_of_contDiff`) prove global monotone convergence and uniform quadratic convergence `|y_{k+1} - ŷ| ≤ C * |y_k - ŷ| ^ 2` across all four Süli–Mayers sign combinations of `deriv h` and `deriv (deriv h)`.
3. **Parameterized monotone root continuity**: `PaperLib.Optimization.continuousAt_uniqueRoot_of_strictMonoOn`, `PaperLib.Optimization.continuousAt_uniqueRoot_of_strictAntiOn`, `PaperLib.Optimization.continuousAt_uniqueRoot_of_strictMonoOn_or_strictAntiOn`, `PaperLib.Optimization.continuousOn_uniqueRoot_of_strictMonoOn`, `PaperLib.Optimization.continuousOn_uniqueRoot_of_strictAntiOn`, `PaperLib.Optimization.continuousAt_uniqueRoot_of_strictMonoOn_Ioi`, `PaperLib.Optimization.continuousAt_uniqueRoot_of_strictAntiOn_Ioi`, `PaperLib.Optimization.continuousOn_uniqueRoot_of_strictMonoOn_Ioi`, and `PaperLib.Optimization.continuousOn_uniqueRoot_of_strictAntiOn_Ioi` prove continuity of implicitly defined strictly monotone scalar roots without differentiability assumptions.
4. **Concrete convergence and sharpness examples**: `PaperLib.Optimization.newtonIter_sq_sub_two_converges_quadratically`, `PaperLib.Optimization.newtonIter_sq_sub_two_zero_sharpness`, and `PaperLib.Optimization.continuousAt_sqrt_via_uniqueRoot` provide concrete positive and hypothesis-sharpness examples (with `newtonIter_sq_sub_two_zero_sharpness` illustrating the totalized `0 / 0 = 0` convention of `newtonStep` at the singular point `deriv h 0 = 0`).

**Main results**

- `PaperLib.Optimization.newtonStep_eq_sub_div_deriv`, `PaperLib.Optimization.newtonStep_neg`, `PaperLib.Optimization.newtonIter_neg`, `PaperLib.Optimization.newtonStep_comp_neg`, `PaperLib.Optimization.newtonIter_comp_neg`.
- `PaperLib.Optimization.newtonStep_bounds_Icc_right_pos`, `PaperLib.Optimization.newtonStep_bounds_right`, `PaperLib.Optimization.newtonStep_bounds_left`.
- `PaperLib.Optimization.newtonIter_converges_quadratically_Icc_right_pos`, `PaperLib.Optimization.newtonIter_converges_quadratically_right`, `PaperLib.Optimization.newtonIter_converges_quadratically_left`, `PaperLib.Optimization.newtonIter_converges_quadratically_right_of_contDiff`, `PaperLib.Optimization.newtonIter_converges_quadratically_left_of_contDiff`.
- `PaperLib.Optimization.continuousAt_uniqueRoot_of_strictMonoOn`, `PaperLib.Optimization.continuousAt_uniqueRoot_of_strictAntiOn`, `PaperLib.Optimization.continuousAt_uniqueRoot_of_strictMonoOn_or_strictAntiOn`, `PaperLib.Optimization.continuousOn_uniqueRoot_of_strictMonoOn`, `PaperLib.Optimization.continuousOn_uniqueRoot_of_strictAntiOn`, `PaperLib.Optimization.continuousAt_uniqueRoot_of_strictMonoOn_Ioi`, `PaperLib.Optimization.continuousAt_uniqueRoot_of_strictAntiOn_Ioi`, `PaperLib.Optimization.continuousOn_uniqueRoot_of_strictMonoOn_Ioi`, `PaperLib.Optimization.continuousOn_uniqueRoot_of_strictAntiOn_Ioi`.
- `PaperLib.Optimization.newtonIter_sq_sub_two_converges_quadratically`, `PaperLib.Optimization.newtonIter_sq_sub_two_zero_sharpness`, `PaperLib.Optimization.continuousAt_sqrt_via_uniqueRoot`.

**Literature-linked results**

- *theorem, exact match* — Global interval invariance, monotone convergence, uniform quadratic error bounds, and parameterized root continuity for univariate Newton–Raphson iteration on smooth convex/concave maps. (25 declarations; Ortega & Rheinboldt 2000; Nocedal & Wright 2006)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*


### Cubic-Regularized Newton and Self-Concordant Second-Order Methods

`PaperLib.Optimization.SecondOrder.NesterovPolyakSelfConcord.CubicDampedNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/NesterovPolyakSelfConcord/CubicDampedNewton.lean) · 35 public theorems · 3 definitions · 1,343 lines

Nesterov–Polyak cubic-regularized Newton convergence rates on real Hilbert spaces and Nesterov–Nemirovski self-concordant barrier and damped/pure Newton convergence theory on finite- dimensional Euclidean spaces, proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Optimization.MirrorCubicKurdyka.IsCubicNewtonTrajectory`, `cubicNewtonStep_descent`, `cubicNewtonStep_norm_gradient_le`, `cubicNewtonStep_descent_grad_rpow`, `cubicNewtonStep_hessian_lower_bound`: one-step descent, gradient upper bound, gradient-powered descent, and second-order curvature lower bound for cubic-regularized Newton steps.
- `PaperLib.Optimization.MirrorCubicKurdyka.cubicNewtonStep_secondOrderStationary_rate`, `cubicNewtonStep_globalGrad_invT_twoThirds`, `cubicNewtonStep_exists_isSecondOrderStationary`: global `O(T^{-2/3})` gradient and `O(T^{-1/3})` curvature convergence rates, together with an explicit iteration threshold guaranteeing `(ε, √(L₂ ε))`-second-order stationarity.
- `PaperLib.Optimization.MirrorCubicKurdyka.cubicNewtonStep_convex_invT_sq`: global `O(T^{-2})` objective convergence for convex functions with Lipschitz Hessian on bounded sublevel sets.
- `PaperLib.Optimization.MirrorCubicKurdyka.IsSelfConcordantBarrier`, `isSelfConcordantBarrier_iff_newtonDecrement`, `IsSelfConcordantBarrier.{mono, subset_open_convex, add}`, `isSelfConcordantBarrier_logBarrier`, `IsSelfConcordantBarrier.dampedNewton_descent`: interior differential `ν`-self-concordant barrier conditions on open convex domains (without boundary divergence), Newton-decrement characterization, barrier algebra, polyhedral logarithmic barrier bridge, and damped Newton descent on open convex domains.
- `PaperLib.Optimization.MirrorCubicKurdyka.dampedNewton_selfConcordant_descent`, `dampedNewton_selfConcordant_quadraticRegion`, `pureNewton_selfConcordant_iterated_quadratic`: affine-invariant damped Newton decrease, local quadratic contraction region, and iterated pure Newton quadratic convergence for standard self-concordant functions.
- `PaperLib.Optimization.MirrorCubicKurdyka.{isSelfConcordantBarrier_negLog_pos_fin_one, not_isSelfConcordantBarrier_halfNormSq2D_univ}`: concrete positive and negative barrier instances.

**Literature-linked results**

- *theorem, close match* — Per-step objective descent and gradient-norm bounds for Nesterov-Polyak cubic-regularized Newton trajectories on Hilbert spaces. (3 declarations; Nesterov & Polyak 2006)
- *theorem, close match* — Global damped-Newton decrease, entry into the quadratic convergence region, and iterated quadratic convergence of pure Newton steps for self-concordant barriers. (3 declarations; Nesterov & Nemirovskii 1994)

**Sources**: [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*


### Truncated Neumann Series Preconditioners and Polyak–Łojasiewicz Convergence

`PaperLib.Optimization.SecondOrder.NeumannPreconditioner.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/NeumannPreconditioner/Basic.lean) · 40 public theorems · 8 definitions · 735 lines

Reusable theory of truncated Neumann power-series matrix preconditioners, diagonal curvature preconditioning with double-clipped Gauss–Newton–Bartlett (GNB) diagonal estimates, and linear convergence under quadratic upper smoothness and the Polyak–Łojasiewicz (PL) condition on `EuclideanSpace ℝ (Fin n)`:

1. **Truncated Neumann series preconditioners**: iterative vector recurrence `PaperLib.Optimization.neumannSeriesIter`, explicit partial-sum matrix `PaperLib.Optimization.neumannPrecondMatrix` (`∑ j ∈ Finset.range (l + 1), (1 - M * H) ^ j * M`), residual-error identity `(M * H) * P_l = (1 - (1 - M * H) ^ (l + 1)) * M`, scalar-seeded variant `PaperLib.Optimization.scalarNeumannPrecond`, diagonal specialization `PaperLib.Optimization.diagNeumannPrecond` with two-sided spectral envelopes, and double-clipped GNB diagonal curvature estimator `PaperLib.Optimization.doubleClippedGnbDiag`.
2. **Smoothness, PL condition, and preconditioned linear convergence**: diagonal coordinate scaling `PaperLib.Optimization.diagScaleVec`, quadratic upper smoothness `PaperLib.Optimization.IsQuadraticUpperSmooth` with gradient-Lipschitz bridge `PaperLib.Optimization.isQuadraticUpperSmooth_of_lipschitzWith`, PL inequality `PaperLib.Optimization.SatisfiesPolyakLojasiewicz`, diagonal-preconditioned descent `PaperLib.Optimization.sub_diagScaleVec_descent_le`, one-step PL contraction `PaperLib.Optimization.neumann_pl_step_le`, global uniform linear rate `PaperLib.Optimization.neumann_pl_uniform_bound`, asymptotic contraction limit `PaperLib.Optimization.neumann_pl_tendsto_rate`, and asymptotic `O(ρ ^ k)` convergence `PaperLib.Optimization.neumann_pl_isBigO_of_gt`.

**Main declarations**

- **Neumann series preconditioners**: `PaperLib.Optimization.neumannSeriesIter`, `PaperLib.Optimization.neumannSeriesIter_def`, `PaperLib.Optimization.neumannSeriesIter_zero`, `PaperLib.Optimization.neumannSeriesIter_succ`, `PaperLib.Optimization.neumannSeriesIter_zero_grad`, `PaperLib.Optimization.neumannPrecondMatrix`, `PaperLib.Optimization.neumannPrecondMatrix_def`, `PaperLib.Optimization.neumannPrecondMatrix_zero`, `PaperLib.Optimization.neumannPrecondMatrix_succ`, `PaperLib.Optimization.neumannSeriesIter_eq_precondMatrix_mulVec`, `PaperLib.Optimization.mul_neumannPrecondMatrix_eq`, `PaperLib.Optimization.scalarNeumannPrecond`, `PaperLib.Optimization.scalarNeumannPrecond_def`, `PaperLib.Optimization.scalarNeumannPrecond_zero`, `PaperLib.Optimization.scalarNeumannPrecond_succ`, `PaperLib.Optimization.scalarNeumannPrecond_eq_one_sub_pow_mul_inv`.
- **Diagonal Neumann & double-clipped GNB**: `PaperLib.Optimization.diagNeumannPrecond`, `PaperLib.Optimization.diagNeumannPrecond_def`, `PaperLib.Optimization.diagNeumannPrecond_zero`, `PaperLib.Optimization.diagNeumannPrecond_succ`, `PaperLib.Optimization.scalarNeumannPrecond_diagonal`, `PaperLib.Optimization.diagNeumannPrecond_eq_div`, `PaperLib.Optimization.diagNeumannPrecond_ge_alpha`, `PaperLib.Optimization.diagNeumannPrecond_bounds`, `PaperLib.Optimization.doubleClippedGnbDiag`, `PaperLib.Optimization.doubleClippedGnbDiag_def`, `PaperLib.Optimization.doubleClippedGnbDiag_apply`, `PaperLib.Optimization.doubleClippedGnbDiag_mem_Icc`.
- **Smoothness, PL & linear convergence**: `PaperLib.Optimization.diagScaleVec`, `PaperLib.Optimization.diagScaleVec_def`, `PaperLib.Optimization.diagScaleVec_apply`, `PaperLib.Optimization.diagScaleVec_zero_right`, `PaperLib.Optimization.diagScaleVec_zero_left`, `PaperLib.Optimization.norm_diagScaleVec_sq`, `PaperLib.Optimization.inner_diagScaleVec_self`, `PaperLib.Optimization.IsQuadraticUpperSmooth`, `PaperLib.Optimization.isQuadraticUpperSmooth_def`, `PaperLib.Optimization.isQuadraticUpperSmooth_iff`, `PaperLib.Optimization.isQuadraticUpperSmooth_of_lipschitzWith`, `PaperLib.Optimization.SatisfiesPolyakLojasiewicz`, `PaperLib.Optimization.satisfiesPolyakLojasiewicz_def`, `PaperLib.Optimization.satisfiesPolyakLojasiewicz_iff`, `PaperLib.Optimization.sub_diagScaleVec_descent_le`, `PaperLib.Optimization.neumann_pl_asymp_rate_bounds`, `PaperLib.Optimization.neumann_pl_step_le`, `PaperLib.Optimization.neumann_pl_uniform_bound`, `PaperLib.Optimization.neumann_pl_tendsto_rate`, `PaperLib.Optimization.neumann_pl_isBigO_of_gt`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Karimi, Nutini & Schmidt 2016](https://doi.org/10.1007/978-3-319-46128-1_50), *Linear Convergence of Gradient and Proximal-Gradient Methods Under the Polyak-Łojasiewicz Condition*; [Golub & Pereyra 1973](https://doi.org/10.1137/0710036), *The Differentiation of Pseudo-Inverses and Nonlinear Least Squares Problems Whose Variables Separate*


### Gauss–Newton Curvature Decompositions and Gaussian Bartlett Identities

`PaperLib.Optimization.SecondOrder.NeumannPreconditioner.GaussianBartlett` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/NeumannPreconditioner/GaussianBartlett.lean) · 49 public theorems · 7 definitions · 700 lines

Flags: 1 formalization caveat

Reusable optimization and stochastic calculus infrastructure for per-sample and mini-batch squared-error objectives on finite-dimensional Euclidean spaces `EuclideanSpace ℝ (Fin n)`:

- **Per-sample squared-error loss & Gauss–Newton Gram matrix**: `PaperLib.Optimization.sqErrorLoss`, `PaperLib.Optimization.gaussNewtonGram`, `PaperLib.Optimization.sampleJacobian`, symmetry and positive semidefiniteness (`PaperLib.Optimization.isSymm_gaussNewtonGram`, `PaperLib.Optimization.isHermitian_gaussNewtonGram`, `PaperLib.Optimization.posSemidef_gaussNewtonGram`), exact gradient (`PaperLib.Optimization.hasGradientAt_sqErrorLoss`, `PaperLib.Optimization.gradient_sqErrorLoss`), and second-order Fréchet derivative decomposition into the Gauss–Newton outer product and the residual second-derivative term (`PaperLib.Optimization.fderiv_gradient_sqErrorLoss`, `PaperLib.Optimization.fderiv_gradient_sqErrorLoss_eq_gaussNewton`, `PaperLib.Optimization.fderiv_gradient_sqErrorLoss_of_eq`, `PaperLib.Optimization.fderiv_gradient_sqErrorLoss_nonneg_of_eq`).
- **Bartlett's second identity under Gaussian predictive resampling**: second centered moment `PaperLib.Optimization.integral_sub_sq_gaussianReal`, outer-product expectation `PaperLib.Optimization.integral_sqErrorLoss_grad_mul_gaussianReal`, diagonal variance identity `PaperLib.Optimization.integral_sqErrorLoss_grad_sq_gaussianReal`, unit-variance specialization `PaperLib.Optimization.integral_sqErrorLoss_grad_sq_gaussianReal_one`, and bilinear-form identity `PaperLib.Optimization.integral_inner_sqErrorLoss_grad_mul_gaussianReal`.
- **Mini-batch independent Gaussian resampling Bartlett identities**: mini-batch MSE objectives `PaperLib.Optimization.minibatchMSE` and `PaperLib.Optimization.halfMinibatchMSE`, gradients `PaperLib.Optimization.batchGrad` and `PaperLib.Optimization.halfBatchGrad`, gradient theorems `PaperLib.Optimization.hasGradientAt_minibatchMSE` and `PaperLib.Optimization.hasGradientAt_halfMinibatchMSE`, average per-sample expectation `PaperLib.Optimization.integral_sum_sqErrorLoss_grad_sq_pi_gaussianReal`, and product-Gaussian Bartlett identities (`PaperLib.Optimization.integral_minibatchMSE_grad_sq_pi_gaussianReal`, `PaperLib.Optimization.integral_minibatchMSE_grad_sq_pi_gaussianReal_eq_sum`, `PaperLib.Optimization.integral_halfMinibatchMSE_grad_sq_pi_gaussianReal`, `PaperLib.Optimization.integral_halfMinibatchMSE_grad_sq_pi_gaussianReal_eq_sum`, together with full off-diagonal `(i, j)` covariance versions).

**Public declarations** (extracted from source; the module docstring lists none)

`sqErrorLoss`, `sqErrorLoss_def`, `sqErrorLoss_apply`, `sqErrorLoss_nonneg`, `sqErrorLoss_self`, `sqErrorLoss_eq_zero_iff`, `gaussNewtonGram`, `gaussNewtonGram_def`, `gaussNewtonGram_apply`, `isSymm_gaussNewtonGram`, `isHermitian_gaussNewtonGram`, `posSemidef_gaussNewtonGram`, `sampleJacobian`, `sampleJacobian_def`, `sampleJacobian_apply`, `gaussNewtonGram_sampleJacobian_apply`, `inner_gaussNewtonGram_sampleJacobian`, `hasGradientAt_sqErrorLoss`, `gradient_sqErrorLoss`, `fderiv_gradient_sqErrorLoss`, `fderiv_gradient_sqErrorLoss_eq_gaussNewton`, `fderiv_gradient_sqErrorLoss_of_eq`, `fderiv_gradient_sqErrorLoss_nonneg_of_eq`, `integrable_sub_gaussianReal`, `integrable_sub_sq_gaussianReal`, `integral_sub_gaussianReal`, `integral_sub_sq_gaussianReal`, `integrable_sqErrorLoss_grad_mul_gaussianReal`, `integral_sqErrorLoss_grad_mul_gaussianReal`, `integral_sqErrorLoss_grad_mul_gaussianReal_eq_gaussNewton`, `integral_sqErrorLoss_grad_sq_gaussianReal`, `integral_sqErrorLoss_grad_sq_gaussianReal_one`, `integral_inner_sqErrorLoss_grad_mul_gaussianReal`, `minibatchMSE`, `minibatchMSE_def`, `minibatchMSE_apply`, `halfMinibatchMSE`, `halfMinibatchMSE_def`, `halfMinibatchMSE_apply`, `batchGrad` …

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Karimi, Nutini & Schmidt 2016](https://doi.org/10.1007/978-3-319-46128-1_50), *Linear Convergence of Gradient and Proximal-Gradient Methods Under the Polyak-Łojasiewicz Condition*; [Marquardt 1963](https://doi.org/10.1137/0111030), *An Algorithm for Least-Squares Estimation of Nonlinear Parameters*; [Golub & Pereyra 1973](https://doi.org/10.1137/0710036), *The Differentiation of Pseudo-Inverses and Nonlinear Least Squares Problems Whose Variables Separate*


### Affine-Covariant Banach-Space Newton–Kantorovich Theorem

`PaperLib.Optimization.SecondOrder.NewtonKantorovich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/NewtonKantorovich.lean) · 80 public theorems · 8 definitions · 1,072 lines

Flags: 1 formalization caveat

Kantorovich's quantitative convergence, uniqueness, and scalar majorant sharpness theory for Newton's method $x_{k+1} = x_k - Df(x_k)^{\dagger} f(x_k)$ on real Banach spaces in Deuflhard's affine-covariant form, built on `ContinuousLinearMap.inverse` and `TauCeti.Analysis.Calculus.ContinuousLinearMapInverse`.

**Main declarations**

- `PaperLib.Optimization.newtonStep`, `PaperLib.Optimization.newtonIter`, `PaperLib.Optimization.kantorovichMajorant`, `PaperLib.Optimization.kantorovichSmallerRoot`, `PaperLib.Optimization.kantorovichLargerRoot`, `PaperLib.Optimization.kantorovichSeq`, `PaperLib.Optimization.HasKantorovichConditionOn`, `PaperLib.Optimization.HasKantorovichConditionOn.comp_continuousLinearEquiv`, `PaperLib.Optimization.hasKantorovichConditionOn_continuousLinearEquiv_comp_iff`: Newton iterates, scalar majorant, and affine-covariant Kantorovich condition.
- `PaperLib.Optimization.kantorovichMajorant_eq_mul_sub_roots`, `PaperLib.Optimization.tendsto_kantorovichSeq`, `PaperLib.Optimization.kantorovichSeq_succ_sub_le`, `PaperLib.Optimization.kantorovichSmallerRoot_sub_kantorovichSeq_le`, `PaperLib.Optimization.kantorovichSmallerRoot_sub_kantorovichSeq_le_linear`: scalar majorant calculus.
- `PaperLib.Optimization.kantorovichLimit`, `PaperLib.Optimization.HasKantorovichConditionOn.tendsto_newtonIter`, `PaperLib.Optimization.HasKantorovichConditionOn.apply_kantorovichLimit`, `PaperLib.Optimization.HasKantorovichConditionOn.exists_root_and_tendsto_newtonIter`, `PaperLib.Optimization.HasKantorovichConditionOn.eq_kantorovichLimit_of_apply_eq_zero`, `HasKantorovichConditionOn.eq_kantorovichLimit_of_mem_closedBall_of_mul_eq_half` (in `PaperLib.Optimization`): Banach-space Newton–Kantorovich convergence, error bounds, and uniqueness.
- `PaperLib.Optimization.newtonIter_kantorovichMajorant`, `PaperLib.Optimization.kantorovichMajorant_pos_of_half_lt_mul`: scalar model sharpness and failure above $K \eta = 1/2$.

**Literature-linked results**

- *theorem, close match* — Exact scalar majorant root convergence, quantitative Banach-space Newton-Kantorovich error bound, and sharpness of the threshold alpha * beta &lt;= 1/2. (4 declarations; Deuflhard 2011)

**Sources**: [Deuflhard 2011](https://doi.org/10.1007/978-3-642-23899-4), *Newton Methods for Nonlinear Problems*


### Second-Order Stationarity, Lipschitz Hessians, and Smooth Finite-Sum Variance Bounds

`PaperLib.Optimization.SecondOrder.SecondOrderStationarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/SecondOrderStationarity.lean) · 59 public theorems · 3 definitions · 872 lines

Second-order smoothness, cubic Taylor expansions, approximate second-order stationarity and strict saddle points, finite-dimensional spectral extraction, inexact gradient descent inequalities, and finite-sum gradient variance bounds on real inner product and Hilbert spaces.

**Main declarations**

- Smoothness & finite-sum variance: `HasLipschitzGrad.{differentiable,gradient_eq}`, `hasLipschitzGrad_gradient_iff`, `HasLipschitzGrad.norm_grad_sq_le_two_mul_sub`, `sum_norm_sub_avg_sq`, `gradient_sum`, `gradient_avg`, `hasLipschitzGrad_avg`, `sum_norm_gradient_sub_avg_sq_add_le`, `sum_norm_gradient_sub_avg_sq_le`, `avg_norm_gradient_sub_avg_sq_le`.
- Inexact descent: `HasLipschitzGrad.{apply_sub_smul_le,apply_sub_smul_le_inexact}` and `HasLipschitzGrad.apply_sub_smul_le_of_mul_le_one`.
- Lipschitz Hessian & Taylor calculus: `isSymmetric_hessianOperator_of_differentiableAt`, `hessianOperator_{neg,const_mul,sum,avg_eq}`, `HasLipschitzGrad.norm_hessianOperator_le`, `HasLipschitzHessian`, `hasLipschitzHessian_{def,iff,iff_fderiv,avg}`, and `HasLipschitzHessian.{gradient_sub_eq_integral_hessian,norm_gradient_sub_sub_hessian_le}`, `HasLipschitzHessian.{abs_sub_sub_inner_sub_half_hessian_le,sub_cubic_le_apply}`, `HasLipschitzHessian.apply_le_add_inner_add_half_hessian_add_cubic`.
- Stationarity & strict saddles: `IsSecondOrderStationary`, `IsStrictSaddlePoint`, `isSecondOrderStationary_iff_{unit,not_isStrictSaddlePoint}`, `not_isSecondOrderStationary_of_isStrictSaddlePoint`, `norm_grad_le_imp_isSecondOrderStationary_or_isStrictSaddlePoint`, `HasLipschitzHessian.{cubic_gap_of_inner_lt,strictSaddle_gap_lt}`, `HasLipschitzHessian.exists_min_eigenvector_of_isStrictSaddlePoint`.
- Witnesses: `hasLipschitzHessian_{half_norm_sq,neg_half_norm_sq,cube_div_six}`, `not_hasLipschitzHessian_cube_div_six_of_lt`, `isSecondOrderStationary_half_norm_sq_zero`, `not_isStrictSaddlePoint_half_norm_sq_zero`, `isStrictSaddlePoint_neg_half_norm_sq_zero`, `not_isSecondOrderStationary_neg_half_norm_sq_zero`.

**Literature-linked results**

- *theorem, close match* — Exact and inexact smooth descent inequalities, finite-sum variance decomposition, negative-curvature eigenvector extraction at strict saddle points, and cubic Lipschitz-Hessian witness. (5 declarations; Cartis, Gould & Toint 2009)

**Sources**: [Cartis, Gould & Toint 2009](https://doi.org/10.1007/s10107-009-0286-5), *Adaptive cubic regularisation methods for unconstrained optimization. Part I: motivation, convergence and numerical results*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*


### Demyanov–Pevnyi and Hadamard Second-Order Directional Derivatives

`PaperLib.Optimization.SecondOrder.SecondOrderVector.DirectionalDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/SecondOrderVector/DirectionalDeriv.lean) · 60 public theorems · 10 definitions · 1,295 lines

Flags: 2 formalization caveats

This module develops the Demyanov–Pevnyi and Hadamard second-order directional derivatives for real-valued functions on real normed and Hilbert spaces under standard Lean axioms, together with gradient calmness (stability), the Bouligand tangent cone to the unit sphere of an inner product space, and positive and separating witnesses.

**Main definitions**

- `PaperLib.Optimization.demyanovPevnyiQuotient`, `PaperLib.Optimization.HasDemyanovPevnyiDeriv`, `PaperLib.Optimization.SecondOrderDirDiffAt`, `PaperLib.Optimization.demyanovPevnyiDeriv`: the Demyanov–Pevnyi second-order difference quotient, directional derivative relation, differentiability predicate, and limit value.
- `PaperLib.Optimization.hadamardSecondQuotient`, `PaperLib.Optimization.HasHadamardSecondDeriv`, `PaperLib.Optimization.HadamardSecondDirDiffAt`, `PaperLib.Optimization.hadamardSecondDeriv`: the two-variable Hadamard second-order difference quotient, directional derivative relation, differentiability predicate, and limit value.
- `PaperLib.Optimization.HasCalmFDerivAt`: pointwise calmness (stability) of the Fréchet derivative `fderiv ℝ φ` at a point `x`.

**Main results**

- `PaperLib.Optimization.demyanovPevnyiQuotient_eq_gradient`, `PaperLib.Optimization.hasDemyanovPevnyiDeriv_iff_gradient`, `PaperLib.Optimization.hadamardSecondQuotient_eq_gradient`, `PaperLib.Optimization.hasHadamardSecondDeriv_iff_gradient`, `PaperLib.Optimization.hasCalmFDerivAt_iff_gradient`: real Hilbert space gradient formulations.
- `PaperLib.Optimization.hasDemyanovPevnyiDeriv_zero_right`, `PaperLib.Optimization.demyanovPevnyiDeriv_zero_right`, `PaperLib.Optimization.HasDemyanovPevnyiDeriv.smul_dir_pos`, `PaperLib.Optimization.HasDemyanovPevnyiDeriv.add`, `PaperLib.Optimization.HasDemyanovPevnyiDeriv.const_mul`, `PaperLib.Optimization.HasDemyanovPevnyiDeriv.finset_sum`, `PaperLib.Optimization.HasDemyanovPevnyiDeriv.nonpos_of_eventually_le`: basic calculus, degree-2 positive homogeneity, linearity, and sign preservation.
- `PaperLib.Optimization.hasDemyanovPevnyiDeriv_iff_isLittleO`, `PaperLib.Optimization.SecondOrderDirDiffAt.isLittleO_taylor`, `PaperLib.Optimization.SecondOrderDirDiffAt.isLittleO_taylor_gradient`, `PaperLib.Optimization.ContDiffAt.hasDemyanovPevnyiDeriv_two`: Peano Taylor expansion characterizations and $C^2$ consistency.
- `PaperLib.Optimization.HasHadamardSecondDeriv.hasDemyanovPevnyiDeriv`, `PaperLib.Optimization.HasDemyanovPevnyiDeriv.hasHadamardSecondDeriv_of_calm`: Hadamard implies Demyanov–Pevnyi differentiability, with converse under local differentiability and gradient calmness.
- `PaperLib.Optimization.posTangentConeAt_sphere_one`: the Bouligand tangent cone to the unit sphere `Metric.sphere (0 : E) 1` at `x` equals `{u : E | ⟪x, u⟫_ℝ = 0}`.
- `PaperLib.Optimization.hasDemyanovPevnyiDeriv_mul_abs_zero`, `PaperLib.Optimization.exists_demyanovPevnyi_not_hadamard_fin_two`: non-quadratic $C^{1,1}$ witness `x ↦ x * |x|` at `0` and $C^1(\mathbb{R}^2)$ separating witness `|x 1| ^ (5 / 3)` at `0` in direction `(1, 0)`.

**Sources**: [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Ben-Tal & Zowe 1985](https://doi.org/10.1007/bf00942193), *Directional derivatives in nonsmooth optimization*; [Yang & Jeyakumar 1992](https://doi.org/10.1080/02331939208843851), *Generalized second-order directional derivatives and optimization with C 1,1 functions*


### Pointwise Generalized Convexity and Directional Derivative Inequalities

`PaperLib.Optimization.SecondOrder.SecondOrderVector.GeneralizedConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/SecondOrderVector/GeneralizedConvexity.lean) · 41 public theorems · 5 definitions · 635 lines

This module develops pointwise generalized convexity notions at a reference point `xBar` with respect to a domain `X` under standard Lean axioms, connecting global sublevel convexity (`QuasiconvexOn`) to first- and second-order directional derivative inequalities (`fderiv`, Hilbert `gradient`, and `demyanovPevnyiDeriv`), together with hierarchy implications and separating witnesses.

**Main definitions**

- `PaperLib.Optimization.IsQuasiconvexAt`: pointwise quasiconvexity at `xBar` relative to `X` over any real vector space.
- `PaperLib.Optimization.IsPseudoconvexAt`: pointwise pseudoconvexity at `xBar` relative to `X`.
- `PaperLib.Optimization.IsTwoPseudoconvexAt`: pointwise $2$-pseudoconvexity at `xBar` relative to `X` (Ginchev–Guerraggio–Rocca).
- `PaperLib.Optimization.IsStrictTwoPseudoconvexAt`: pointwise strict $2$-pseudoconvexity at `xBar` relative to `X` (Ginchev–Ivanov).
- `PaperLib.Optimization.IsQuasiinvexAt`: Hanson quasiinvexity at `xBar` relative to `X` and kernel `η`.

**Main results**

- `PaperLib.Optimization.QuasiconvexOn.isQuasiconvexAt`, `PaperLib.Optimization.quasiconvexOn_iff_forall_isQuasiconvexAt`: global-to-pointwise projection and exact equivalence on convex sets `X`.
- `PaperLib.Optimization.IsQuasiconvexAt.fderiv_sub_nonpos`, `PaperLib.Optimization.IsQuasiconvexAt.fderiv_sub_nonpos_of_isOpen`, `PaperLib.Optimization.IsQuasiconvexAt.inner_gradient_sub_nonpos`, `PaperLib.Optimization.IsQuasiconvexAt.inner_gradient_sub_nonpos_of_isOpen`, `PaperLib.Optimization.IsQuasiconvexAt.demyanovPevnyiDeriv_sub_nonpos`, `PaperLib.Optimization.IsQuasiconvexAt.demyanovPevnyiDeriv_sub_nonpos_gradient`: Mangasarian first-order and second-order quasiconvexity inequalities in Fréchet and Hilbert gradient forms.
- `PaperLib.Optimization.isPseudoconvexAt_iff_gradient`, `PaperLib.Optimization.isTwoPseudoconvexAt_iff_gradient`, `PaperLib.Optimization.isStrictTwoPseudoconvexAt_iff_gradient`, `PaperLib.Optimization.isQuasiinvexAt_iff_gradient`: Hilbert gradient characterizations of the pointwise generalized convexity classes.
- `PaperLib.Optimization.IsPseudoconvexAt.isTwoPseudoconvexAt`, `PaperLib.Optimization.IsStrictTwoPseudoconvexAt.isTwoPseudoconvexAt`, `PaperLib.Optimization.IsQuasiconvexAt.isQuasiinvexAt_sub`: hierarchy implications.
- `PaperLib.Optimization.isTwoPseudoconvexAt_mul_abs_not_pseudoconvex`, `PaperLib.Optimization.isPseudoconvexAt_fst_not_strictTwoPseudoconvex`, `PaperLib.Optimization.isQuasiinvexAt_cubic_not_quasiconvex`: separating witnesses.

**Sources**: [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Hanson 1981](https://doi.org/10.1016/0022-247x(81)90123-2), *On sufficiency of the Kuhn-Tucker conditions*; [Schaible 1977](https://doi.org/10.1007/bf00932540), *Second-order characterizations of pseudoconvex quadratic functions*; [Ben-Tal & Zowe 1985](https://doi.org/10.1007/bf00942193), *Directional derivatives in nonsmooth optimization*


### Strict Pareto Efficiency and Strict Efficiency of Order 2

`PaperLib.Optimization.SecondOrder.SecondOrderVector.StrictEfficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/SecondOrderVector/StrictEfficiency.lean) · 34 public theorems · 5 definitions · 580 lines

This module develops strict global and local Pareto efficiency, strict global and local efficiency of order 2 in the sense of Jiménez (2002), and the sequential characterization of failure of strict local efficiency of order 2 over a normed space under standard Lean axioms, together with positive and separating witnesses:

- **Strict global and local Pareto efficiency**: `IsStrictEfficient` over `[LE α]` and `IsStrictLocallyEfficient` over `[TopologicalSpace U] [LE α]`, connecting directly to `IsEfficient`, `IsWeaklyEfficient`, and `IsLocallyEfficient` from `PaperLib.Optimization.Multiobjective.Basic` and `PaperLib.Optimization.Multiobjective.LocalCriticality`, together with open-ball characterization on `[PseudoMetricSpace U]`.
- **Strict global and local efficiency of order 2**: `nonnegOrthant` in `EuclideanSpace ℝ ι`, `IsStrictEfficientOrder2` and `IsStrictLocallyEfficientOrder2` over `[PseudoMetricSpace U] [Fintype ι]`, disjointness and Euclidean-norm lower-bound characterizations, open-ball characterization, and the implications `IsStrictEfficientOrder2.isStrictEfficient` and `IsStrictLocallyEfficientOrder2.isStrictLocallyEfficient` over `[MetricSpace U]`.
- **Sequential characterization (Jiménez 2002)**: `not_isStrictLocallyEfficientOrder2_iff_exists_seq` and its coordinatewise limit form `not_isStrictLocallyEfficientOrder2_iff_exists_seq_coord` over `[NormedAddCommGroup E] [Fintype ι]`.
- **Positive and separating witnesses**: `isStrictEfficientOrder2_sq_fin_two` showing `x ↦ (x ^ 2, x ^ 2)` at `0` on `Set.univ : Set ℝ` is strictly efficient of order 2, and `isStrictEfficient_pow_four_not_order2_fin_two` showing `x ↦ (x ^ 4, x ^ 4)` at `0` is strictly efficient (hence strictly locally efficient) yet not strictly locally efficient of order 2.

**Main definitions**

- `PaperLib.Multiobjective.IsStrictEfficient`, `PaperLib.Multiobjective.IsStrictLocallyEfficient`: strict global and local Pareto efficiency.
- `PaperLib.Multiobjective.nonnegOrthant`, `PaperLib.Multiobjective.IsStrictEfficientOrder2`, `PaperLib.Multiobjective.IsStrictLocallyEfficientOrder2`: the nonnegative orthant in `EuclideanSpace ℝ ι` and Jiménez's strict global and local efficiency of order 2.

**Main results**

- `PaperLib.Multiobjective.IsStrictEfficient.isEfficient`, `PaperLib.Multiobjective.IsStrictEfficient.isWeaklyEfficient`, `PaperLib.Multiobjective.IsStrictLocallyEfficient.isLocallyEfficient`, `PaperLib.Multiobjective.isStrictLocallyEfficient_iff_exists_ball_pos`: implications to standard Pareto efficiency and open-ball characterization of strict local Pareto efficiency.
- `PaperLib.Multiobjective.isStrictEfficientOrder2_iff_disjoint`, `PaperLib.Multiobjective.isStrictEfficientOrder2_iff_norm_ge`, `PaperLib.Multiobjective.IsStrictEfficientOrder2.isStrictEfficient`, `PaperLib.Multiobjective.IsStrictLocallyEfficientOrder2.isStrictLocallyEfficient`, `PaperLib.Multiobjective.isStrictLocallyEfficientOrder2_iff_exists_ball_pos`: disjointness, Euclidean-norm lower-bound, and open-ball characterizations of order-2 strict efficiency, and implications to strict Pareto efficiency.
- `PaperLib.Multiobjective.not_isStrictLocallyEfficientOrder2_iff_exists_seq`, `PaperLib.Multiobjective.not_isStrictLocallyEfficientOrder2_iff_exists_seq_coord`: sequential characterizations of failure of strict local efficiency of order 2.
- `PaperLib.Multiobjective.isStrictEfficientOrder2_sq_fin_two`, `PaperLib.Multiobjective.isStrictEfficient_pow_four_not_order2_fin_two`: positive quadratic and separating quartic witnesses.

**Sources**: [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Jiménez 2002](https://doi.org/10.1006/jmaa.2001.7588), *Strict Efficiency in Vector Optimization*


### Dikin Ellipsoid, Loewner Hessian Sandwich, and Self-Concordant Damped Newton Methods

`PaperLib.Optimization.SecondOrder.SelfConcordantNewton.DikinDampedNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SecondOrder/SelfConcordantNewton/DikinDampedNewton.lean) · 12 public theorems · 1 definitions · 1,133 lines

General real normed-space and inner-product-space theory of Nesterov–Nemirovskii self-concordant functions on open convex domains `Q ⊆ E`, Dikin ellipsoids, the two-sided Hessian Loewner sandwich, the variational Newton decrement, damped Newton global decrease, and pure Newton local quadratic contraction.

**Main declarations**

- In `PaperLib.Optimization.SelfConcordantISSQuantum`, built directly on `Optimization.InteriorPoint.IsSelfConcordantOn`, `Optimization.InteriorPoint.IsClosedSelfConcordantOn`, and `Optimization.InteriorPoint.dikinBall`:
- **Polytope logarithmic barrier**: `isClosedSelfConcordantOn_polytopeLogBarrier`.
- **Two-sided Hessian Loewner sandwich**: `hessian_loewnerSandwich_dikin`.
- **Newton decrement, local-norm transport, damped Newton decrease, and local quadratic convergence**: `newtonDecrement`, `newtonDecrement_nonneg`, `localNorm_le_of_dikin`, `localNorm_base_le_of_dikin`, `abs_fderiv_le_newtonDecrement_mul_localNorm`, `abs_fderiv_le_newtonDecrement_mul_localNorm_of_newtonDir`, `newtonDecrement_eq_localNorm_of_newtonDir`, `fderiv_newtonDir_eq_sq_newtonDecrement`, `dampedNewton_step_decrease`, `newton_localQuadratic_decrement`.

**Literature-linked results**

- *theorem, close match* — Closed self-concordance of polytope logarithmic barriers, two-sided Hessian Loewner sandwich on Dikin balls, local-norm identity for the Newton decrement, guaranteed damped-Newton decrease, and quadratic contraction under pure Newton steps. (6 declarations; Nesterov & Nemirovskii 1994)

**Sources**: [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*


