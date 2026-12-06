# High Order

Area `PaperLib.Optimization.HighOrder` of DeepMind's PaperLib: 21 modules, 754 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AHPE` | 67 | Accelerated Hybrid Proximal Extragradient Framework and High-Order Oracle Queries |
| `CarmonZeroChain` | 27 | The Carmon–Duchi–Hinder–Sidford High-Order Zero-Chain Function |
| `ContractingProximal` | 24 | Contracting Proximal Subproblems, Logarithmic Inner Bounds, and O(1/K³) Acceleration |
| `CubicPotential` | 32 | Cubic Norm Potential and Degree-3 Uniform Convexity |
| `HolderHessian` | 30 | Hölder-Continuous Hessians, Taylor Bounds, and Controllable-Error Moduli |
| `InexactExtragradient/Convergence` | 3 | Optimal Suboptimality Rate and Iteration Complexity of AINE |
| `InexactExtragradient/CubicOracle` | 17 | β-Inexact Monteiro–Svaiter Oracle and Cubic-Regularized Newton Subproblem |
| `InexactExtragradient/EpochBound` | 14 | AINE Epoch-Doubling Invariants and Step-Level Estimates |
| `InexactExtragradient/Method` | 33 | Accelerated Inexact Newton Extragradient (AINE) Algorithm and Lyapunov Inequality |
| `InexactExtragradient/Sharpness` | 3 | Positive Witnesses and Reversed-Oracle Sharpness Counterexamples for AINE |
| `InexactTaylor` | 19 | Inexact Higher-Order Taylor Models and Regularized Complexity Inequalities |
| `NormPower` | 10 | Second-Order Taylor Remainders, Regularized Surrogates, and Norm Powers |
| `PowerRegularizer` | 22 | Power Regularizers, Bregman Lower Bounds, and Norm-Power Conjugates |
| `Taylor` | 92 | Higher-Order Taylor Expansions, Banach's Polarization Theorem, and Regularized Tensor Steps |
| `TaylorError` | 43 | Higher-Order Taylor Error Bounds, Averaged Secant Tensors, and Lambert $W_{-1}$ Inequalities |
| `TensorStep` | 24 | Vector-Valued Taylor Polynomials and Constrained Variational Tensor Steps |
| `UniformConvexity` | 22 | Degree-$q$ Uniform Convexity (`q ≥ 2`) and Norm Powers |
| `UniformConvexityCalculus` | 49 | Calculus of High-Order Uniform Convexity and Saddle Uniform Monotonicity |
| `WeightedSecant` | 123 | Weighted Tensor Norms, Symmetrization, and Higher-Order Secant Updates |
| `ZeroChain` | 65 | Vector, Tensor, and Oracle Support Progression and Probability-`ρ` Zero-Chains |
| `ZeroChainBump` | 35 | Smooth Bump and Gaussian CDF Building Blocks for High-Order Zero-Chains |

### Accelerated Hybrid Proximal Extragradient Framework and High-Order Oracle Queries

`PaperLib.Optimization.HighOrder.AHPE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/AHPE.lean) · 67 public theorems · 14 definitions · 844 lines

General smooth convex optimization accuracy, $p$-th order oracle evaluation, proximal-regularized objectives, and the Monteiro–Svaiter Accelerated Hybrid Proximal Extragradient (A-HPE) framework together with the modified A-HPE distance bound on arbitrary real normed and inner product spaces under standard Lean axioms.

**Main declarations**

- Global optimality, bounded distance, $\varepsilon$-accuracy, and $p$-th order oracle queries: `PaperLib.Optimization.IsGlobalMinimizer`, `PaperLib.Optimization.isGlobalMinimizer_iff_isMinOn_univ`, `PaperLib.Optimization.HasMinimumValue`, `PaperLib.Optimization.HasBoundedSolutionDist`, `PaperLib.Optimization.IsEpsilonAccurate`, `PaperLib.Optimization.HighOrderOracleCall`, `PaperLib.Optimization.evalHighOrderOracle`.
- Proximal regularization, strong convexity, existence/uniqueness, and stopping reduction: `PaperLib.Optimization.proxRegObj`, `PaperLib.Optimization.proxRegGrad`, `PaperLib.Optimization.hasFDerivAt_proxRegObj`, `PaperLib.Optimization.SatisfiesAHPEProxCond`, `PaperLib.Optimization.IsProxRegStationary`, `PaperLib.Optimization.strongConvexOn_proxRegObj`, `PaperLib.Optimization.proxRegObj_strong_convex`, `PaperLib.Optimization.proxRegGrad_strong_monotone`, `PaperLib.Optimization.proxRegStationary_unique`, `PaperLib.Optimization.norm_sub_le_mul_norm_proxRegGrad`, `PaperLib.Optimization.existsUnique_isProxRegStationary`, `PaperLib.Optimization.ahpeStopConst`, `PaperLib.Optimization.stopping_condition_distance_reduction`, `PaperLib.Optimization.satisfiesAHPEProxCond_of_norm_proxRegGrad_sub_le_zero`, `PaperLib.Optimization.norm_sub_proxStationary_le_one_add_mul`.
- Monteiro–Svaiter A-HPE framework and modified Lyapunov analysis: `PaperLib.Optimization.ahpePrevBeta`, `PaperLib.Optimization.IsAHPEParameterSeq`, `PaperLib.Optimization.IsAHPEIterateSeq`, `PaperLib.Optimization.norm_ahpeGradStep_sub_sq`, `PaperLib.Optimization.ahpe_inner_decomp`, `PaperLib.Optimization.ahpe_convexity_step`, `PaperLib.Optimization.ahpe_parallelogram_step`, `PaperLib.Optimization.ahpe_one_step_lyapunov`, `PaperLib.Optimization.ahpe_modified_one_step_lyapunov`, `PaperLib.Optimization.ahpe_telescoping_bound`, `PaperLib.Optimization.ahpe_thm`, `PaperLib.Optimization.ahpe_modified_telescoping_bound`, `PaperLib.Optimization.ahpe_thm_modified`, `PaperLib.Optimization.ahpe_thm_modified_of_hasBoundedSolutionDist`.

**Literature-linked results**

- *theorem, exact match* — AHPE potential-decrease inequalities and accelerated high-order convergence rates for smooth convex minimization. (8 declarations; Monteiro & Svaiter 2013; Bubeck, Jiang, Lee et al. 2018)

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Monteiro & Svaiter 2013](https://doi.org/10.1137/110833786), *An Accelerated Hybrid Proximal Extragradient Method for Convex Optimization and Its Implications to Second-Order Methods*; [Bubeck, Jiang, Lee et al. 2018](https://doi.org/10.48550/arxiv.1812.08026), *Near-optimal method for highly smooth convex optimization*


### The Carmon–Duchi–Hinder–Sidford High-Order Zero-Chain Function

`PaperLib.Optimization.HighOrder.CarmonZeroChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/CarmonZeroChain.lean) · 27 public theorems · 8 definitions · 1,296 lines

Construction and analytic verification of the Carmon–Duchi–Hinder–Sidford (2020) `C^∞` zero-chain objective `Optimization.carmonZeroChain` on `EuclideanSpace ℝ (Fin T)`.

**Main declarations**

- `Optimization.carmonZeroChain`, `Optimization.carmonZeroChain_def`: the `C^∞` zero-chain potential `h_T : EuclideanSpace ℝ (Fin T) → ℝ`.
- `Optimization.contDiff_carmonZeroChain`: global `C^∞` regularity of `carmonZeroChain T`.
- `Optimization.carmonZeroChain_zero_sub_le`, `Optimization.carmonZeroChain_bddBelow`, `Optimization.carmonZeroChain_zero_sub_iInf_le`: uniform suboptimality bound `h_T(0) - inf h_T ≤ 12 * T`.
- `Optimization.abs_fderiv_carmonZeroChain_single_le`, `Optimization.norm_gradient_carmonZeroChain_ge_one`, `Optimization.one_lt_norm_gradient_carmonZeroChain`, `Optimization.one_lt_norm_gradient_carmonZeroChain_of_vecProg_zero_lt`: gradient lower bounds below coordinate progression.
- `Optimization.fderivProg_carmonZeroChain_le`, `Optimization.oracleProg_iteratedFDeriv_carmonZeroChain_le`: zero-chain derivative progression `fderivProg r (carmonZeroChain T) x ≤ vecProg (1 / 2) x + 1`.
- `Optimization.carmonPsiDerivBound`, `Optimization.carmonPhiDerivBound`, `Optimization.carmonDerivBound`, `Optimization.carmonLipschitz`, `Optimization.norm_iteratedFDeriv_carmonZeroChain_le`, `Optimization.norm_curryLeft_iteratedFDeriv_carmonZeroChain_le`, `Optimization.hasLipschitzIteratedFDeriv_carmonZeroChain`, `Optimization.carmonLipschitz_le_exp`: dimension-free Lipschitz smoothness of all orders and `exp ((5 / 2) * q * log q + c * q)` growth of `carmonLipschitz q`.
- `Optimization.carmonZeroChain_witness`: nontrivial positive, negative, and sharpness witnesses.

**Sources**: [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Carmon, Duchi, Hinder & Sidford 2019](https://doi.org/10.1007/s10107-019-01406-y), *Lower bounds for finding stationary points I*; [Carmon, Duchi, Hinder & Sidford 2019](https://doi.org/10.1007/s10107-019-01431-x), *Lower bounds for finding stationary points II: first-order methods*


### Contracting Proximal Subproblems, Logarithmic Inner Bounds, and O(1/K³) Acceleration

`PaperLib.Optimization.HighOrder.ContractingProximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/ContractingProximal.lean) · 24 public theorems · 5 definitions · 1,051 lines

Reusable Hilbert-space convergence theory for the third-order / cubic-Bregman contracting proximal framework (`Doikov–Nesterov 2020`, accelerated second-order trust-region methods), built on `PaperLib.Optimization.HighOrder.CubicPotential`:

- **Logarithmic inner iteration bounds (`Optimization.inner_linear_log_bound`, `Optimization.inner_linear_log_bound_of_uniformlyConvexCubic`)**: explicit complexity of any two-regime subroutine (`F`-steps reducing function gap geometrically in `q` while allowing gradient blowup `≤ rF`, alternating with `G`-steps contracting gradients by `rG < 1`).
- **Contracting weights (`Optimization.contractingStep`, `Optimization.contractingA`)**: exact closed form `A_k = k (k + 1) (2 k + 1) / (54 M)`, lower bound `k³ / (27 M) ≤ A_k`, and key contraction ratio `(a_{k+1}³ / A_{k+1}²) * M ≤ 1`.
- **Contracted proximal subproblems (`Optimization.contractingProxObj`, `Optimization.contractingProxGrad`)**: unconditional `HasLipschitzHessian 3` (without assuming third-order differentiability), unconditional `IsUniformlyConvexCubic (1 / 2)` for convex objectives, one-step Bregman Lyapunov bound, full `O(1 / K³)` outer convergence rate under inexact inner gradient stopping `‖∇ h_{k+1}(v_{k+1})‖ ≤ δ`, and uniform outer iterate distance bounds.
- **Witness**: concrete quadratic check `Optimization.contractingProx_quadratic_witness`.

**Main declarations**

- `Optimization.inner_linear_log_bound`, `Optimization.inner_linear_log_bound_of_uniformlyConvexCubic`.
- `Optimization.contractingStep`, `Optimization.contractingStep_def`, `Optimization.contractingStep_pos`, `Optimization.contractingA`, `Optimization.contractingA_zero`, `Optimization.contractingA_succ`, `Optimization.contractingA_eq`, `Optimization.contractingA_pos`, `Optimization.contractingA_nonneg`, `Optimization.contractingStep_le_contractingA_succ`, `Optimization.contractingA_ge_cube_div`, `Optimization.contractingStep_cube_div_contractingA_sq_le`.
- `Optimization.contractingProxObj`, `Optimization.contractingProxObj_def`, `Optimization.contractingProxGrad`, `Optimization.contractingProxGrad_def`, `Optimization.hasGradientAt_contractingProxObj`, `Optimization.gradient_contractingProxObj`, `Optimization.hessianOperator_contractingProxObj`, `Optimization.hasLipschitzHessian_contractingProxObj`, `Optimization.isUniformlyConvexCubic_contractingProxObj`, `Optimization.contractingProx_lyapunov_step`, `Optimization.bregmanDivergence_cubicNormPot_center`, `Optimization.contractingProx_convergence`, `Optimization.contractingProx_iterate_bound`.
- Witness: `Optimization.contractingProx_quadratic_witness`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov 2019](https://doi.org/10.1007/s10107-019-01449-1), *Implementable tensor methods in unconstrained convex optimization*; [Doikov & Nesterov 2020](https://doi.org/10.1137/19m130769x), *Contracting Proximal Methods for Smooth Convex Optimization*; [Nesterov 2007](https://doi.org/10.1007/s10107-006-0089-x), *Accelerating the cubic regularization of Newton's method on convex problems*


### Cubic Norm Potential and Degree-3 Uniform Convexity

`PaperLib.Optimization.HighOrder.CubicPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/CubicPotential.lean) · 32 public theorems · 2 definitions · 765 lines

Reusable Hilbert-space infrastructure for third-order / cubic-Bregman potentials and degree-3 uniform convexity (`Nesterov 2008`, `Doikov–Nesterov 2020`):

- **Cubic norm potential (`Optimization.cubicNormPot`)**: global Fréchet derivative, exact Hilbert gradient `‖x - x₀‖ • (x - x₀)`, Hessian differentiability at and away from `x₀`, symmetry, sharp global `PaperLib.Optimization.HasLipschitzHessian 2` (`hasLipschitzHessian_cubicNormPot`) via operator polarization without dimension restrictions, and sharp degree-3 uniform convexity `(1 / 6) * ‖y - x‖ ^ 3 ≤ bregmanDivergence (cubicNormPot x₀) y x`.
- **Degree-3 uniform convexity (`Optimization.IsUniformlyConvexCubic`)**: convex function bounds, automatic global boundedness below on Hilbert spaces, sublevel diameter bound, degree-`3/2` gradient dominance, and quadratic-cubic lower value gap under `PaperLib.Optimization.HasLipschitzHessian`.
- **Nontrivial witnesses**: sharpness of the constant `2` in `hasLipschitzHessian_cubicNormPot`, and non-quadratic separation showing `x ↦ (1 / 2) * x ^ 2` is not uniformly convex of degree `3`.

**Main declarations**

- `Optimization.cubicNormPot`, `Optimization.cubicNormPot_def`, `Optimization.cubicNormPot_self`, `Optimization.cubicNormPot_nonneg`, `Optimization.hasFDerivAt_cubicNormPot`, `Optimization.differentiable_cubicNormPot`, `Optimization.hasGradientAt_cubicNormPot`, `Optimization.gradient_cubicNormPot`, `Optimization.hasFDerivAt_gradient_cubicNormPot_zero`, `Optimization.hasFDerivAt_gradient_cubicNormPot_ne`, `Optimization.differentiable_gradient_cubicNormPot`, `Optimization.hessianOperator_cubicNormPot_self`, `Optimization.hessianOperator_cubicNormPot_ne`, `Optimization.isSymmetric_hessianOperator_cubicNormPot`, `Optimization.hasLipschitzHessian_cubicNormPot`, `Optimization.bregmanDivergence_cubicNormPot_ge`, `Optimization.bregmanDivergence_cubicNormPot_nonneg`, `Optimization.convexOn_cubicNormPot`.
- `Optimization.IsUniformlyConvexCubic`, `Optimization.isUniformlyConvexCubic_def`, `Optimization.isUniformlyConvexCubic_iff`, `Optimization.isUniformlyConvexCubic_cubicNormPot`, `Optimization.IsUniformlyConvexCubic.tangent_cubic_le`, `Optimization.IsUniformlyConvexCubic.convexOn`,
- `Optimization.IsUniformlyConvexCubic.norm_sub_le_of_le`, `Optimization.IsUniformlyConvexCubic.cubic_gradient_dominance`, `Optimization.IsUniformlyConvexCubic.bddBelow`, `Optimization.IsUniformlyConvexCubic.sub_inf_le_cubic_grad`, `Optimization.sub_lower_ge_of_norm_grad`, `Optimization.sublevel_grad_lower_gap`.
- Witnesses: `Optimization.not_hasLipschitzHessian_cubicNormPot_of_lt`, `Optimization.not_isUniformlyConvexCubic_half_norm_sq_witness`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Nesterov 2007](https://doi.org/10.1007/s10107-006-0089-x), *Accelerating the cubic regularization of Newton's method on convex problems*; [Doikov & Nesterov 2020](https://doi.org/10.1137/19m130769x), *Contracting Proximal Methods for Smooth Convex Optimization*; [Doikov & Nesterov 2021](https://doi.org/10.1007/s10957-021-01838-7), *Minimizing Uniformly Convex Functions by Cubic Regularization of Newton Method*


### Hölder-Continuous Hessians, Taylor Bounds, and Controllable-Error Moduli

`PaperLib.Optimization.HighOrder.HolderHessian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/HolderHessian.lean) · 30 public theorems · 6 definitions · 700 lines

Calculus and second-order Taylor approximation theory for $C^2$ functions on real Hilbert spaces with $\nu$-Hölder continuous Hessian operators ($\nu \in [0, 1]$): integral gradient identities, Grapiglia--Nesterov remainder bounds, the Young-inequality inexact-Lipschitz modulus, ray local minimizer existence, compact sublevel derivative bounds, and an explicit $C^{2, 1/2}$ witness with non-Lipschitz Hessian near the origin. All results hold under standard Lean axioms.

**Main declarations**

- `Optimization.HasHolderHessianOn`, `Optimization.hasHolderHessianOn_one_iff`, `Optimization.exists_hasHolderHessianOn_zero_iff_bdd`.
- `Optimization.gradient_sub_eq_integral`, `Optimization.HasHolderHessianOn.norm_gradient_sub_hessianOperator_le`, `Optimization.HasHolderHessianOn.abs_sub_quadratic_le`, `Optimization.HasHolderHessianOn.apply_le_quadratic_add`.
- `Optimization.inexactHessianLip`, `Optimization.HasHolderHessianOn.norm_gradient_sub_hessianOperator_le_inexactHessianLip`.
- `Optimization.hasDerivAt_comp_ray`, `Optimization.hasDerivAt_inner_gradient_ray`, `Optimization.exists_ray_minimizer_of_neg_slope`, `Optimization.exists_ray_minimizer_of_nonpos_slope_neg_curv`, `Optimization.exists_sublevel_bounds_of_isCompact`, `Optimization.exists_hasHolderHessianOn_half_not_lipschitz`.

**Sources**: [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Grapiglia & Nesterov 2017](https://doi.org/10.1137/16m1087801), *Regularized Newton Methods for Minimizing Functions with Hölder Continuous Hessians*


### Optimal Suboptimality Rate and Iteration Complexity of AINE

`PaperLib.Optimization.HighOrder.InexactExtragradient.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/InexactExtragradient/Convergence.lean) · 3 public theorems · 0 definitions · 1,050 lines

Epoch-doubling horizon bound, optimal $O(\beta D_0 / t^2 + L D_0^{3/2} / t^{7/2})$ convergence rate (`Optimization.aine_subopt_le`), and explicit iteration complexity (`Optimization.aine_complexity_le`, `Optimization.exists_aine_complexity_le`) for the $p = 2$ Accelerated Inexact Newton Extragradient (AINE) algorithm.

**Main declarations**

- `Optimization.aine_subopt_le`: suboptimality rate $O(\beta D_0 / t^2 + L D_0^{3/2} / t^{7/2})$.
- `Optimization.aine_complexity_le`, `Optimization.exists_aine_complexity_le`: explicit iteration complexity bounds for $\varepsilon$-accuracy.

**Sources**: [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Monteiro & Svaiter 2013](https://doi.org/10.1137/110833786), *An Accelerated Hybrid Proximal Extragradient Method for Convex Optimization and Its Implications to Second-Order Methods*; [Bubeck, Jiang, Lee et al. 2018](https://doi.org/10.48550/arxiv.1812.08026), *Near-optimal method for highly smooth convex optimization*


### β-Inexact Monteiro–Svaiter Oracle and Cubic-Regularized Newton Subproblem

`PaperLib.Optimization.HighOrder.InexactExtragradient.CubicOracle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/InexactExtragradient/CubicOracle.lean) · 17 public theorems · 3 definitions · 553 lines

Formalization of the $\beta$-inexact Monteiro–Svaiter proximal oracle `Optimization.IsInexactMSOracle` on real Hilbert spaces, the cubic-regularized Newton (CRN) subproblem model `Optimization.crnModel` with symmetric $\beta$-inexact Hessian approximation, existence and uniqueness of CRN subproblem minimizers in finite dimension, Chen–Liu–Luo–Lui–Zhang's realization of the $\beta$-inexact Monteiro–Svaiter oracle via CRN minimization, and non-vacuity witnesses on `ℝ`.

**Main declarations**

- $\beta$-inexact Monteiro–Svaiter oracle: `Optimization.IsInexactMSOracle`, `Optimization.isInexactMSOracle_def`, `Optimization.isInexactMSOracle_iff`, `Optimization.IsInexactMSOracle.grad_norm_le`, `Optimization.IsInexactMSOracle.lam_pos`, `Optimization.IsInexactMSOracle.lam_le`.
- CRN model and oracle parameters: `Optimization.crnOracleLam`, `Optimization.crnOracleLam_def`, `Optimization.crnOracleLam_self`, `Optimization.crnOracleLam_nonneg`, `Optimization.crnModel`, `Optimization.crnModel_def`, `Optimization.crnModel_self`.
- CRN gradient, convexity, existence/uniqueness, and oracle realization: `Optimization.hasGradientAt_crnModel`, `Optimization.gradient_crnModel`, `Optimization.crnModel_convexOn`, `Optimization.existsUnique_isMinOn_crnModel`, `Optimization.isInexactMSOracle_of_isMinOn_crnModel`.
- Positive and negative CRN oracle witnesses on `ℝ`: `Optimization.crn_positive_witness_real`, `Optimization.not_isInexactMSOracle_self_real`.

**Sources**: [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Monteiro & Svaiter 2013](https://doi.org/10.1137/110833786), *An Accelerated Hybrid Proximal Extragradient Method for Convex Optimization and Its Implications to Second-Order Methods*


### AINE Epoch-Doubling Invariants and Step-Level Estimates

`PaperLib.Optimization.HighOrder.InexactExtragradient.EpochBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/InexactExtragradient/EpochBound.lean) · 14 public theorems · 2 definitions · 568 lines

Rate constant `Optimization.aineRateConst`, epoch-start tracker `Optimization.aineEpochAnchor`, and step-level lower/upper estimates used in the epoch-doubling analysis of the $p = 2$ Accelerated Inexact Newton Extragradient (AINE) algorithm.

**Main declarations**

- Rate constant: `Optimization.aineRateConst`, `Optimization.aineRateConst_def`, `Optimization.aineRateConst_pos`.
- Epoch-anchor tracker and invariants: `Optimization.aineEpochAnchor`, `Optimization.aineEpochAnchor_zero`, `Optimization.aineEpochAnchor_succ`, `Optimization.aineEpochAnchor_mono`, `Optimization.aineEpochAnchor_invariants`, `Optimization.aineEpochAnchor_strict_double`.
- Initial, large-step, small-step, and doubling-product estimates: `Optimization.aine_one_le_init_bound`, `Optimization.rpow_lam_eff_mul_A_sqrt`, `Optimization.small_step_lyapunov_lower`, `Optimization.aine_filter_double_prod`, `Optimization.aine_filter_injOn`, `Optimization.aine_filter_card_lt`, `Optimization.aine_single_double_prod`.

**Sources**: [Monteiro & Svaiter 2013](https://doi.org/10.1137/110833786), *An Accelerated Hybrid Proximal Extragradient Method for Convex Optimization and Its Implications to Second-Order Methods*; [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Bubeck, Jiang, Lee et al. 2018](https://doi.org/10.48550/arxiv.1812.08026), *Near-optimal method for highly smooth convex optimization*


### Accelerated Inexact Newton Extragradient (AINE) Algorithm and Lyapunov Inequality

`PaperLib.Optimization.HighOrder.InexactExtragradient.Method` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/InexactExtragradient/Method.lean) · 33 public theorems · 9 definitions · 725 lines

Algorithmic state `Optimization.AineState`, adaptive epoch-doubling guess `Optimization.aineGuess`, single-step update `Optimization.aineNextStep`, iterated trajectory `Optimization.aineRun`, Lyapunov potential `Optimization.ainePot`, state invariants, and the one-step Lyapunov decrease inequality `Optimization.aine_lyapunov_step_le` for the $p = 2$ Accelerated Inexact Newton Extragradient (AINE) method.

**Main declarations**

- Algorithmic state and initialization: `Optimization.AineState`, `Optimization.aineInit`, `Optimization.aineInit_{x,v,A,lamAnchor,AAnchor,step}`.
- Adaptive guess and query step primitives: `Optimization.aineGuess`, `Optimization.aineGuess_def`, `Optimization.aineStepSizePrime`, `Optimization.aineStepSizePrime_def`, `Optimization.aineAPrime`, `Optimization.aineAPrime_def`, `Optimization.aineQuery`, `Optimization.aineQuery_def`.
- Algorithm transition and run trajectory: `Optimization.aineNextStep`, `Optimization.aineNextStep_def`, `Optimization.aineRun`, `Optimization.aineRun_def`, `Optimization.aineRun_zero`, `Optimization.aineRun_succ`, `Optimization.aineRun_step_eq`.
- Lyapunov potential and decrease inequality: `Optimization.ainePot`, `Optimization.ainePot_def`, `Optimization.ainePot_aineInit`, `Optimization.aine_lyapunov_one_step`, `Optimization.aine_lyapunov_step_le`, `Optimization.aine_lyapunov_telescope_subset`.

**Sources**: [Monteiro & Svaiter 2013](https://doi.org/10.1137/110833786), *An Accelerated Hybrid Proximal Extragradient Method for Convex Optimization and Its Implications to Second-Order Methods*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Bubeck, Jiang, Lee et al. 2018](https://doi.org/10.48550/arxiv.1812.08026), *Near-optimal method for highly smooth convex optimization*


### Positive Witnesses and Reversed-Oracle Sharpness Counterexamples for AINE

`PaperLib.Optimization.HighOrder.InexactExtragradient.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/InexactExtragradient/Sharpness.lean) · 3 public theorems · 0 definitions · 500 lines

Non-vacuity witnesses for `Optimization.aine_subopt_le` on the scalar quadratic `F x = x ^ 2 / 2` with the CRN oracle (`Optimization.aine_positive_witness_real`), together with sharpness counterexamples (`Optimization.exists_reversed_oracle_subopt_gt`, `Optimization.not_aine_subopt_le_of_reversed_oracle_bound`) proving that reversing the oracle upper bound `lam ≤ c * (β + L * ‖y - z‖)` to `lam ≥ c * (β + L * ‖y - z‖)` breaks the $O(\beta D_0 / t^2 + L D_0^{3/2} / t^{7/2})$ convergence guarantee.

**Main declarations**

- Positive AINE witness on `ℝ`: `Optimization.aine_positive_witness_real`.
- Reversed-oracle sharpness counterexamples on `ℝ`: `Optimization.exists_reversed_oracle_subopt_gt`, `Optimization.not_aine_subopt_le_of_reversed_oracle_bound`.

**Sources**: [Monteiro & Svaiter 2013](https://doi.org/10.1137/110833786), *An Accelerated Hybrid Proximal Extragradient Method for Convex Optimization and Its Implications to Second-Order Methods*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*


### Inexact Higher-Order Taylor Models and Regularized Complexity Inequalities

`PaperLib.Optimization.HighOrder.InexactTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/InexactTaylor.lean) · 19 public theorems · 1 definitions · 692 lines

Reusable analytic and complexity machinery for objective-function-free and inexact higher-order regularization methods on real normed spaces under standard Lean axioms (following Gratton, Jerad, and Toint, 2025):

1. **Inexact $p$-th order Taylor model (`Optimization.inexactTaylorPoly`)**: replaces the $p$-th derivative tensor in `highOrderTaylorPoly f p x (x + s)` by an approximate continuous $p$-multilinear form `T`, with exact-tensor recovery, smoothness, first-derivative difference bound `(‖T - D^p f(x)‖ / (p - 1)!) * ‖s‖ ^ (p - 1)`, and second-derivative error bound `(L_p / (p - 1)!) * ‖s‖ ^ (p - 1) + (‖T - D^p f(x)‖ / (p - 2)!) * ‖s‖ ^ (p - 2)` (both for symmetric `T` and for arbitrary `T` via `symmetrizeTensor` nonexpansiveness).
2. **Inexact regularized model descent bounds**: `inexactTaylor_descent_bound` and `inexactTaylor_descent_bound_graJerToin`.
3. **One-step and telescoping gradient-to-regularization inequalities**: `grad_next_rpow_div_sigma_le_gen`, `grad_next_rpow_div_sigma_le_self_pow`, `grad_next_rpow_div_sigma_le_inv_pow`, and `sum_grad_rpow_div_sigma_self_pow_le`.
4. **Weighted power-sum to minimum complexity conversion**: `exists_le_of_sum_rpow_div_rpow_le`, `complexity_min_norm_le_of_sum_div_le`, and `complexity_inf_norm_le_of_sum_div_le`, plus a concrete witness `exists_inexactTaylorPoly_witness` on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Optimization.inexactTaylorPoly`, `Optimization.inexactTaylorPoly_def`, `Optimization.inexactTaylorPoly_zero_right`, `Optimization.inexactTaylorPoly_exact`, `Optimization.inexactTaylorPoly_sub_highOrderTaylorPoly`, `Optimization.inexactTaylorPoly_symmetrizeTensor`, `Optimization.contDiff_inexactTaylorPoly`.
- `Optimization.norm_fderiv_highOrderTaylorPoly_sub_inexactTaylorPoly_le`, `Optimization.HasLipschitzIteratedFDeriv.norm_fderiv_fderiv_sub_inexactTaylorPoly_le`, `Optimization.HasLipschitzIteratedFDeriv.norm_fderiv_fderiv_sub_inexactTaylorPoly_le_of_any`.
- `Optimization.inexactTaylor_descent_bound`, `Optimization.inexactTaylor_descent_bound_graJerToin`.
- `Optimization.grad_next_rpow_div_sigma_le_gen`, `Optimization.grad_next_rpow_div_sigma_le_self_pow`, `Optimization.grad_next_rpow_div_sigma_le_inv_pow`, `Optimization.sum_grad_rpow_div_sigma_self_pow_le`.
- `Optimization.exists_le_of_sum_rpow_div_rpow_le`, `Optimization.complexity_min_norm_le_of_sum_div_le`, `Optimization.complexity_inf_norm_le_of_sum_div_le`, `Optimization.exists_inexactTaylorPoly_witness`.

**Sources**: [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Birgin, Gardenghi, Martínez et al. 2016](https://doi.org/10.1007/s10107-016-1065-8), *Worst-case evaluation complexity for unconstrained nonlinear optimization using high-order regularized models*; [Cartis, Gould & Toint 2010](https://doi.org/10.1007/s10107-009-0337-y), *Adaptive cubic regularisation methods for unconstrained optimization. Part II: worst-case function- and derivative-evaluation complexity*


### Second-Order Taylor Remainders, Regularized Surrogates, and Norm Powers

`PaperLib.Optimization.HighOrder.NormPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/NormPower.lean) · 10 public theorems · 1 definitions · 1,211 lines

Reusable theory extending `PaperLib.Optimization.HighOrder.Taylor`:

1. **Second-order Taylor remainder bound**: for `2 ≤ p` and `C^p` functions `g : E → ℝ` with `L_p`-Lipschitz `p`-th derivative, `‖D²g(y) - D²(Φ_g^p(·; z))(y)‖ ≤ (L_p / (p - 1)!) * ‖y - z‖ ^ (p - 1)`.
2. **Nesterov's convexity of regularized Taylor surrogates**: for any `p ≥ 1`, any `C^p` convex `g : E → ℝ` with `L_p`-Lipschitz `p`-th directional derivative on a real inner product space `E`, and any `M_p ≥ p * L_p`, `y ↦ Φ_g^p(y; z) + (M_p / (p + 1)!) * ‖y - z‖ ^ (p + 1)` is convex on `Set.univ`.
3. **High-order smoothness of norm powers**: on any real inner product space `E`, for `p ≥ 1` and `x₀ : E`, `x ↦ ‖x - x₀‖ ^ (p + 1)` is `C^p` with `(p + 1)!`-Lipschitz `p`-th directional and Fréchet derivative.
4. **Positive and sharpness witnesses** on `[Nontrivial E]`.

**Main declarations**

- `Optimization.HasLipschitzIteratedFDeriv.hasLipschitzIteratedFDeriv_fderiv`, `Optimization.HasLipschitzIteratedFDeriv.norm_iteratedFDeriv_two_sub_highOrderTaylorPoly_le`, `Optimization.HasLipschitzIteratedDeriv.norm_iteratedFDeriv_two_sub_highOrderTaylorPoly_le`.
- `Optimization.HasLipschitzIteratedDeriv.convexOn_highOrderTaylorPoly_add_norm_pow`, `Optimization.HasLipschitzIteratedDeriv.convexOn_regularizedTaylorModel`.
- `Optimization.contDiff_norm_sub_pow`, `Optimization.hasLipschitzIteratedDeriv_norm_sub_pow`, `Optimization.hasLipschitzIteratedFDeriv_norm_sub_pow`.
- `Optimization.exists_norm_pow_lipschitz_witness`, `Optimization.not_hasLipschitzIteratedDeriv_cube_five`.

**Sources**: [Nesterov 2019](https://doi.org/10.1007/s10107-019-01449-1), *Implementable tensor methods in unconstrained convex optimization*; [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Birgin, Gardenghi, Martínez et al. 2016](https://doi.org/10.1007/s10107-016-1065-8), *Worst-case evaluation complexity for unconstrained nonlinear optimization using high-order regularized models*


### Power Regularizers, Bregman Lower Bounds, and Norm-Power Conjugates

`PaperLib.Optimization.HighOrder.PowerRegularizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/PowerRegularizer.lean) · 22 public theorems · 0 definitions · 836 lines

This module develops the convex-analytic and calculus foundations of Euclidean norm-power regularizers $\frac{1}{p}\|x - x_0\|^p$ ($p \ge 2$) on real inner product spaces, following Y. Nesterov, "Accelerating the cubic regularization of Newton's method on convex problems," *Mathematical Programming*, vol. 112, no. 1, pp. 159--181, 2008, and S. Ghadimi, H. Liu, and T. Zhang, "Second-order methods with cubic regularization under inexact information," 2017.

**Main declarations**

- `Optimization.inner_norm_pow_smul_sub_ge`, `Optimization.inner_norm_smul_sub_ge`, `Optimization.inner_norm_smul_sub_nonneg`
- `Optimization.hasFDerivAt_norm_pow_div`, `Optimization.hasFDerivAt_norm_sub_pow_div`, `Optimization.hasGradientAt_norm_sub_pow_div`
- `Optimization.norm_pow_div_sub_inner_ge`, `Optimization.norm_sub_pow_div_sub_inner_ge`, `Optimization.convexOn_norm_sub_pow_div`
- `Optimization.strongConvexOn_add_powerRegularizer_ge`, `Optimization.strongConvexOn_add_quad_cubic_ge`
- `Optimization.fenchelYoung_norm_rpow`, `Optimization.sSup_inner_sub_norm_rpow`, `Optimization.quad_add_inner_ge`, `Optimization.cubic_add_inner_ge`, `Optimization.div24_cubic_add_inner_ge`
- `Optimization.exists_isMinOn_of_quad_lower_add_cubic`, `Optimization.exists_isMinOn_cubicRegularizedQuad`, `Optimization.exists_isMinOn_quadSum_add_cubic`, `Optimization.fderiv_cubicRegularizedQuad_eq_zero_of_isMinOn`
- `Optimization.exists_antiparallel_norm_pow_smul_eq`, `Optimization.norm_pow_div_sub_inner_eq_at_two`

**Sources**: [Nesterov 2019](https://doi.org/10.1007/s10107-019-01449-1), *Implementable tensor methods in unconstrained convex optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Doikov & Nesterov 2021](https://doi.org/10.1007/s10957-021-01838-7), *Minimizing Uniformly Convex Functions by Cubic Regularization of Newton Method*


### Higher-Order Taylor Expansions, Banach's Polarization Theorem, and Regularized Tensor Steps

`PaperLib.Optimization.HighOrder.Taylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/Taylor.lean) · 92 public theorems · 10 definitions · 1,469 lines

Reusable theory of higher-order directional/partial derivatives, $p$-th order Taylor polynomials, Peano remainders, Banach's 1938 symmetric multilinear polarization theorem on real inner product spaces, $L_p$-Lipschitz $p$-th derivatives, quadratic-perturbation stability, Nesterov's high-order Taylor remainder bounds, and regularized tensor-step optimality.

**Main declarations**

- `iteratedDirectionalDeriv`, `iteratedPartialDeriv`, `iteratedDirectionalDeriv_euclideanSpace_eq_sum`
- `highOrderTaylorPoly`, `peanoTaylorRemainder`, `hasFDerivAt_highOrderTaylorPoly`, `fderiv_highOrderTaylorPoly_eq_highOrderTaylorPoly_fderiv`
- `norm_le_of_symmetric_diag_bound` (Banach 1938), `iteratedFDeriv_perm_eq`
- `HasLipschitzIteratedDeriv`, `HasLipschitzIteratedFDeriv`, `IsHighOrderSmoothConvex`, `hasLipschitzIteratedFDeriv_iff_of_contDiff`, quadratic stability (`add_quad`)
- `regularizedTaylorModel`, `IsRegularizedTensorStep`, Nesterov Theorem 1 & Lemma 1 bounds
- Nontrivial positive and negative witnesses (`exists_*_witness`)

**Sources**: [Nesterov 2019](https://doi.org/10.1007/s10107-019-01449-1), *Implementable tensor methods in unconstrained convex optimization*; [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Banach 1938](https://doi.org/10.4064/sm-7-1-36-44), *Über homogene Polynome in (L²)*; [Birgin, Gardenghi, Martínez et al. 2016](https://doi.org/10.1007/s10107-016-1065-8), *Worst-case evaluation complexity for unconstrained nonlinear optimization using high-order regularized models*


### Higher-Order Taylor Error Bounds, Averaged Secant Tensors, and Lambert $W_{-1}$ Inequalities

`PaperLib.Optimization.HighOrder.TaylorError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/TaylorError.lean) · 43 public theorems · 2 definitions · 910 lines

Reusable analytic and logarithmic-root machinery for higher-order optimization methods on real normed and inner product spaces under standard Lean axioms:

1. Symmetric multilinear diagonal derivatives and second-derivative Taylor remainder `‖D²g(y) - D²(Φ_g^p(·; z))(y)‖ ≤ (L_p / (p - 1)!) * ‖y - z‖ ^ (p - 1)` (Cartis–Gould–Toint 2022).
2. Averaged $p$-th derivative secant tensor `averagedIteratedFDeriv f p x s`, `contractLast`, `curryLeft`/`curryRight` secant identities, and secant Taylor remainder `(L_p / 2) * ‖s‖ ^ 2`.
3. Discrete logarithmic telescoping `sum_Icc_int_sub_div_le_log` and Lambert $W_{-1}$ / $W_0$ root enclosures `le_div_mul_lambertWLower_of_log_ineq` and `div_mul_lambertW_le_of_log_ineq` (Gratton–Jerad–Toint 2025).
4. Nontrivial positive and sharpness witnesses.

**Main declarations**

- `Optimization.hasFDerivAt_symmetricDiag`, `Optimization.fderiv_symmetricDiag_apply`, `Optimization.hasFDerivAt_fderiv_symmetricDiag`, `Optimization.fderiv_fderiv_symmetricDiag_apply`, `Optimization.norm_fderiv_fderiv_inv_factorial_symmetricDiag_le`, `Optimization.HasLipschitzIteratedFDeriv.norm_fderiv_fderiv_sub_highOrderTaylorPoly_le`.
- `Optimization.averagedIteratedFDeriv`, `Optimization.contractLast`, `Optimization.averagedIteratedFDeriv_curryLeft`, `Optimization.averagedIteratedFDeriv_curryRight`, `Optimization.HasLipschitzIteratedFDeriv.norm_iteratedFDeriv_pred_sub_curryLeft_le`.
- `Optimization.sum_Icc_int_sub_div_le_log`, `Optimization.le_div_mul_lambertWLower_of_log_ineq`, `Optimization.div_mul_lambertW_le_of_log_ineq`.
- `Optimization.exists_averagedIteratedFDeriv_secant_witness`, `Optimization.exists_lambertWLower_root_sharpness_witness`, `Optimization.exists_sum_Icc_int_sub_div_le_log_witness`.

**Sources**: [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Birgin, Gardenghi, Martínez et al. 2016](https://doi.org/10.1007/s10107-016-1065-8), *Worst-case evaluation complexity for unconstrained nonlinear optimization using high-order regularized models*


### Vector-Valued Taylor Polynomials and Constrained Variational Tensor Steps

`PaperLib.Optimization.HighOrder.TensorStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/TensorStep.lean) · 24 public theorems · 2 definitions · 621 lines

Vector-valued (operator) Taylor polynomials, integral remainder bounds under Lipschitz continuity of the $m$-th iterated Fréchet derivative on convex sets, gradient-operator specializations for scalar functions with Lipschitz $p$-th derivatives, and constrained $p$-th order variational tensor steps in real inner product spaces. All results are proved under standard Lean axioms.

**Main declarations**

- **Vector-valued (operator) Taylor polynomial**:
- `Optimization.operatorTaylorPoly`, `Optimization.operatorTaylorPoly_def`, `Optimization.operatorTaylorPoly_zero`, `Optimization.operatorTaylorPoly_one`, `Optimization.operatorTaylorPoly_succ`, `Optimization.operatorTaylorPoly_self`, `Optimization.operatorTaylorPoly_add`, `Optimization.operatorTaylorPoly_const_smul`, `Optimization.operatorTaylorPoly_real_eq_highOrderTaylorPoly`.
- **Vector-valued Taylor remainder bounds and gradient specialization**:
- `Optimization.norm_sub_operatorTaylorPoly_le_of_contDiffAt`, `Optimization.norm_sub_operatorTaylorPoly_le`, `Optimization.norm_iteratedFDeriv_gradient_sub_eq`, `Optimization.norm_iteratedFDeriv_gradient_sub_le`, `Optimization.norm_gradient_sub_operatorTaylorPoly_le`, `Optimization.HasLipschitzIteratedFDeriv.norm_gradient_sub_operatorTaylorPoly_le`.
- **Constrained $p$-th order variational tensor step**:
- `Optimization.IsVariationalTensorStep`, `Optimization.isVariationalTensorStep_def`, `Optimization.isVariationalTensorStep_iff`, `Optimization.IsVariationalTensorStep.mem`, `Optimization.IsVariationalTensorStep.inner_nonneg`, `Optimization.IsVariationalTensorStep.neg_mem_normalCone`, `Optimization.isVariationalTensorStep_iff_isVariationalInequalitySol`, `Optimization.isVariationalTensorStep_one_iff_metricProj`, `Optimization.IsVariationalTensorStep.inexactProxBound_of_gradient`.
- **Benchmark and sharpness witnesses**:
- `Optimization.isVariationalTensorStep_one_Icc_witness`, `Optimization.isVariationalTensorStep_two_cubic_witness`.

**Sources**: [Nesterov 2019](https://doi.org/10.1007/s10107-019-01449-1), *Implementable tensor methods in unconstrained convex optimization*; [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Birgin, Gardenghi, Martínez et al. 2016](https://doi.org/10.1007/s10107-016-1065-8), *Worst-case evaluation complexity for unconstrained nonlinear optimization using high-order regularized models*


### Degree-$q$ Uniform Convexity (`q ≥ 2`) and Norm Powers

`PaperLib.Optimization.HighOrder.UniformConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/UniformConvexity.lean) · 22 public theorems · 1 definitions · 719 lines

Theory of degree-$q$ uniformly convex functions on real inner product spaces (`q ≥ 2`):

1. **Definition & API**: `PaperLib.Optimization.IsUniformlyConvexDegOn` defined via the standard convex-combination inequality on a convex set `S`, which implies `ConvexOn ℝ S f`, satisfies supporting-hyperplane / subgradient bounds (`tangent_le`, `subgrad_le`, `subgrad_univ_le`) with the same modulus `σ_q`, global-minimizer growth (`isMinOn_le`), algebraic closure (`add_convex`, `add`, `const_mul`), and first-order criteria (`isUniformlyConvexDegOn_of_tangent_ineq`, `isUniformlyConvexDegOn_of_hasFDerivAt`).
2. **Norm-power strong monotonicity**: for `q ≥ 2`, `x ↦ ‖x‖ ^ (q - 2) • x` is strongly monotone of degree `q` with optimal constant `(1 / 2) ^ (q - 2)` (`norm_rpow_smul_strong_monotone`, `le_half_rpow_of_norm_rpow_smul_strong_monotone`).
3. **Norm-power uniform convexity**: for every `x₀ : E` and `q ≥ 2`, `x ↦ (1 / q) * ‖x - x₀‖ ^ q` is uniformly convex of degree `q` with Nesterov modulus `(1 / 2) ^ (q - 2)` on any convex set `S` (`isUniformlyConvexDegOn_div_rpow_on`, `isUniformlyConvexDegOn_div_rpow`), together with the modulus upper bound `σ_q ≤ q / 2 ^ (q - 1)` on `[Nontrivial E]` (`sigma_le_div_two_rpow_of_isUniformlyConvexDegOn_div_rpow`).

**Main definitions**

- `PaperLib.Optimization.IsUniformlyConvexDegOn`

**Main results**

- `PaperLib.Optimization.isUniformlyConvexDegOn_iff`, `PaperLib.Optimization.IsUniformlyConvexDegOn.two_le`, `PaperLib.Optimization.IsUniformlyConvexDegOn.sigma_pos`, `PaperLib.Optimization.IsUniformlyConvexDegOn.convex`, `PaperLib.Optimization.IsUniformlyConvexDegOn.combo_le`, `PaperLib.Optimization.IsUniformlyConvexDegOn.convexOn`, `PaperLib.Optimization.IsUniformlyConvexDegOn.mono_sigma`, `PaperLib.Optimization.IsUniformlyConvexDegOn.mono_set`, `PaperLib.Optimization.IsUniformlyConvexDegOn.add_convex`, `PaperLib.Optimization.IsUniformlyConvexDegOn.add`, `PaperLib.Optimization.IsUniformlyConvexDegOn.const_mul`, `PaperLib.Optimization.IsUniformlyConvexDegOn.tangent_le`, `PaperLib.Optimization.IsUniformlyConvexDegOn.subgrad_le`, `PaperLib.Optimization.IsUniformlyConvexDegOn.subgrad_univ_le`, `PaperLib.Optimization.IsUniformlyConvexDegOn.isMinOn_le`, `PaperLib.Optimization.isUniformlyConvexDegOn_of_tangent_ineq`, `PaperLib.Optimization.isUniformlyConvexDegOn_of_hasFDerivAt`.
- `PaperLib.Optimization.norm_rpow_smul_strong_monotone`, `PaperLib.Optimization.le_half_rpow_of_norm_rpow_smul_strong_monotone`, `PaperLib.Optimization.isUniformlyConvexDegOn_div_rpow_on`, `PaperLib.Optimization.isUniformlyConvexDegOn_div_rpow`, `PaperLib.Optimization.sigma_le_div_two_rpow_of_isUniformlyConvexDegOn_div_rpow`.
- All results are proved under standard Lean axioms.

**Sources**: [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Doikov & Nesterov 2021](https://doi.org/10.1007/s10957-021-01838-7), *Minimizing Uniformly Convex Functions by Cubic Regularization of Newton Method*; [Nesterov 2019](https://doi.org/10.1007/s10107-019-01449-1), *Implementable tensor methods in unconstrained convex optimization*


### Calculus of High-Order Uniform Convexity and Saddle Uniform Monotonicity

`PaperLib.Optimization.HighOrder.UniformConvexityCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/UniformConvexityCalculus.lean) · 49 public theorems · 4 definitions · 904 lines

Calculus rules for domain-restricted high-order derivative Lipschitz continuity, gradient-based $p$-th order uniform convexity and concavity on subsets of real inner product spaces, and uniform monotonicity of monotone inclusions associated with uniformly-convex-uniformly-concave saddle functions. All results are proved under standard Lean axioms.

**Main declarations**

- **Domain-restricted high-order derivative Lipschitzness**:
- `Optimization.HasLipschitzIteratedFDerivOn`, `Optimization.hasLipschitzIteratedFDerivOn_def`, `Optimization.hasLipschitzIteratedFDerivOn_iff`, `Optimization.hasLipschitzIteratedFDerivOn_univ_iff`, `Optimization.HasLipschitzIteratedFDerivOn.add`, `Optimization.HasLipschitzIteratedFDerivOn.const_mul`, `Optimization.HasLipschitzIteratedFDerivOn.neg`.
- `Optimization.contDiff_norm_sub_pow_div`, `Optimization.hasLipschitzIteratedFDeriv_norm_sub_pow_div`, `Optimization.hasLipschitzIteratedFDeriv_norm_pow_div`.
- **Gradient-based $p$-th order uniform convexity and concavity**:
- `Optimization.IsUniformlyConvexGradOn`, `Optimization.IsUniformlyConcaveGradOn`, algebraic closure (`.add_convex`, `.add`, `.const_mul`), and equivalence with `PaperLib.Optimization.IsUniformlyConvexDegOn`.
- `Optimization.IsUniformlyConvexGradOn.le_sub_of_isMinOn`, `Optimization.IsUniformlyConvexGradOn.sub_le_grad_rpow`, `Optimization.isUniformlyConvexGradOn_norm_sub_pow_div`, `Optimization.isUniformlyConvexGradOn_norm_pow_div`, `Optimization.IsUniformlyConvexGradOn.inner_sub_ge`.
- **Uniformly-convex-uniformly-concave saddle operators**:
- `Optimization.IsUniformlyConvexConcaveOn`, `Optimization.pow_add_pow_ge_two_rpow_mul_sq_add_sq_rpow`, `Optimization.IsUniformlyConvexConcaveOn.inner_saddleGradOp_add_normalCone_ge_sum`, `Optimization.IsUniformlyConvexConcaveOn.inner_saddleGradOp_add_normalCone_ge`, `Optimization.IsUniformlyConvexConcaveOn.inner_saddleGradOp_add_normalCone_ge_two`, `Optimization.IsUniformlyConvexConcaveOn.norm_saddleGradOp_add_normalCone_ge`.
- **Benchmark and sharpness witnesses**:
- `Optimization.isUniformlyConvexConcaveOn_quartic_saddle_witness`, `Optimization.not_hasLipschitzIteratedFDeriv_norm_cube_div_three`, `Optimization.not_hasLipschitzIteratedFDeriv_norm_cube_div_three_two`.

**Sources**: [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Nesterov 2019](https://doi.org/10.1007/s10107-019-01449-1), *Implementable tensor methods in unconstrained convex optimization*; [Doikov & Nesterov 2021](https://doi.org/10.1007/s10957-021-01838-7), *Minimizing Uniformly Convex Functions by Cubic Regularization of Newton Method*


### Weighted Tensor Norms, Symmetrization, and Higher-Order Secant Updates

`PaperLib.Optimization.HighOrder.WeightedSecant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/WeightedSecant.lean) · 123 public theorems · 11 definitions · 1,499 lines

Reusable finite-dimensional multilinear tensor theory for higher-order secant and quasi-Newton optimization methods on `EuclideanSpace ℝ ι`:

1. **Weighted tensors and weighted operator-norm comparisons**: pullback `weightedTensor T W` of a `p`-multilinear form `T` along a matrix `W`, algebraic and composition laws, the induced weighted operator norm `weightedOpNorm T W`, and two-sided spectral/condition-number comparisons against `‖T‖` when `W.PosDef`.
2. **Symmetrization**: permutation action `permAct`, the symmetry predicate `IsSymmetricTensor`, explicit averaging `symmetrizeTensor`, operator-norm nonexpansiveness (`‖symmetrizeTensor T‖ ≤ ‖T‖`), and contraction onto symmetric tensors (`‖symmetrizeTensor A - T‖ ≤ ‖A - T‖`).
3. **Tensor Frobenius inner product and orthonormal-basis invariance**: `tensorFrobInner`, `tensorFrobNorm`, bilinearity, definiteness, Pythagorean identity, and full invariance under arbitrary orthonormal bases (`tensorFrobInner_eq_sum_onb`) and orthogonal matrices.
4. **Rank-1 orthogonal projection and HOSU least-change optimality**: the projection matrix `secantProjMatrix`, the higher-order secant update `hosuUpdate`, symmetry preservation, the higher-order secant equation `(hosuUpdate T₀ Ttilde W s).curryLeft s = Ttilde.curryLeft s`, scale invariance in `s`, weighted operator-norm non-increase, Frobenius Pythagorean identity and unique least-change optimality (following Welzel 2024), and exact specialization to the classical `p = 2` Powell–Symmetric–Broyden (PSB) update.
5. **Nontrivial `Fin 2` witnesses**: non-diagonal `W.PosDef`, non-axis `s`, and nonzero symmetric tensors demonstrating strict contraction, exact Frobenius optimality, sharp attainment of the condition-number comparison bound, and failure without `W.PosDef`.

**Main declarations**

- `Optimization.weightedTensor`, `Optimization.weightedOpNorm`, `Optimization.minEigenvalue_pow_mul_opNorm_le_weightedOpNorm`, `Optimization.weightedOpNorm_le_maxEigenvalue_pow_mul_opNorm`, `Optimization.opNorm_le_cond_pow_mul_of_weightedOpNorm_le`.
- `Optimization.permAct`, `Optimization.IsSymmetricTensor`, `Optimization.symmetrizeTensor`, `Optimization.norm_symmetrizeTensor_le`, `Optimization.norm_symmetrizeTensor_sub_le`.
- `Optimization.tensorFrobInner`, `Optimization.tensorFrobNorm`, `Optimization.tensorFrobInner_eq_sum_onb`, `Optimization.tensorFrobInner_weighted_unitary`.
- `Optimization.secantProjMatrix`, `Optimization.hosuUpdate`, `Optimization.isSymmetricTensor_hosuUpdate`, `Optimization.hosuUpdate_curryLeft_self`, `Optimization.hosuUpdate_smul`, `Optimization.weightedOpNorm_hosuUpdate_sub_le`, `Optimization.tensorFrobNorm_weighted_hosuUpdate_pythagoras`, `Optimization.tensorFrobNorm_weighted_hosuUpdate_le_and_unique`, `Optimization.hosuUpdate_fin_two_psb`.
- `Optimization.bilinearTensor`, `Optimization.weightedSecant_hosuUpdate_witness_fin_two`, `Optimization.weightedOpNorm_sharp_cond_witness_fin_two`, `Optimization.weightedOpNorm_not_posDef_failure_witness_fin_two`.

**Sources**: [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Cartis, Gould & Toint 2009](https://doi.org/10.1007/s10107-009-0286-5), *Adaptive cubic regularisation methods for unconstrained optimization. Part I: motivation, convergence and numerical results*; [Birgin, Gardenghi, Martínez et al. 2016](https://doi.org/10.1007/s10107-016-1065-8), *Worst-case evaluation complexity for unconstrained nonlinear optimization using high-order regularized models*


### Vector, Tensor, and Oracle Support Progression and Probability-`ρ` Zero-Chains

`PaperLib.Optimization.HighOrder.ZeroChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/ZeroChain.lean) · 65 public theorems · 12 definitions · 1,181 lines

Paper-independent framework for coordinate support and 1-based progression of vectors, continuous multilinear forms, higher-order Fréchet derivatives, and stochastic derivative oracles, together with the Arjevani–Carmon–Duchi–Foster–Srebro–Woodworth (2023) probability-`ρ` zero-chain progression bounds.

**Main declarations**

- **Vector support and progression**: `Optimization.vecSupport`, `Optimization.vecProg`, with `@[simp, grind =]` membership, monotonicity, coordinate vanishing, and successor characterizations.
- **Tensor and derivative progression**: `Optimization.tensorSupport`, `Optimization.tensorProg`, `Optimization.fderivProg`, including symmetry reduction (`mem_tensorSupport_symm_iff`), basis characterization (`mem_tensorSupport_iff_exists_basis`), and partial-derivative equivalence (`fderivProg_le_iff_iteratedPartialDeriv`).
- **Oracle progression and stochastic zero-chains**: `Optimization.oracleSupport`, `Optimization.oracleProg`, `Optimization.IsProbZeroChain`, `Optimization.IsZeroChainAlgorithm`.
- **Probability-`ρ` zero-chain progression bounds**: `Optimization.filtration_prog_prob_le`, `Optimization.one_sub_le_prob_filtration_prog_lt`, `Optimization.arjevani_probZeroChain_prob_ge_le`, `Optimization.arjevani_probZeroChain_forall_prog_lt`, `Optimization.arjevani_probZeroChain_prog_lt`.
- **Nontrivial positive and negative witnesses** for vector/tensor progression, `IsProbZeroChain`, and `IsZeroChainAlgorithm`.

**Sources**: [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*; [Carmon, Duchi, Hinder & Sidford 2019](https://doi.org/10.1007/s10107-019-01406-y), *Lower bounds for finding stationary points I*; [Arjevani, Carmon, Duchi et al. 2022](https://doi.org/10.1007/s10107-022-01822-7), *Lower bounds for non-convex stochastic optimization*


### Smooth Bump and Gaussian CDF Building Blocks for High-Order Zero-Chains

`PaperLib.Optimization.HighOrder.ZeroChainBump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/HighOrder/ZeroChainBump.lean) · 35 public theorems · 7 definitions · 782 lines

Paper-independent analytic properties of the infinitely differentiable bump-type transition function `Optimization.carmonZeroChainPsi` (`Ψ`) and Gaussian cumulative-integral building block `Optimization.carmonZeroChainPhi` (`Φ`) used in the Carmon–Duchi–Hinder–Sidford (2020) high-order zero-chain construction.

**Main declarations**

- `Optimization.carmonZeroChainPsi`, `Optimization.carmonZeroChainPsi_def`: the `C^∞` cutoff function `Ψ(t) = 0` for `t ≤ 1 / 2` and `Ψ(t) = exp (1 - 1 / (2 * t - 1) ^ 2)` for `t > 1 / 2`.
- `Optimization.contDiff_carmonZeroChainPsi`, `Optimization.abs_deriv_carmonZeroChainPsi_le`, `Optimization.abs_iteratedDeriv_carmonZeroChainPsi_le`, and positivity, monotonicity, and orthogonality lemmas for `Ψ`.
- `Optimization.carmonZeroChainPhi`, `Optimization.carmonZeroChainPhi_def`: the `C^∞` Gaussian integral `Φ(t) = √e * ∫_{-∞}^t exp(-s^2 / 2) ds`.
- `Optimization.hasDerivAt_carmonZeroChainPhi`, `Optimization.contDiff_carmonZeroChainPhi`, `Optimization.carmonZeroChainPhi_zero`, `Optimization.carmonZeroChainPhi_le_five`, `Optimization.one_le_deriv_carmonZeroChainPhi`, `Optimization.one_lt_deriv_carmonZeroChainPhi`, `Optimization.abs_iteratedDeriv_succ_carmonZeroChainPhi_le`.
- Non-vacuity and sharpness witnesses (`Optimization.carmonZeroChainPsi_witness`, `Optimization.carmonZeroChainPhi_witness`).

**Sources**: [Carmon, Duchi, Hinder & Sidford 2019](https://doi.org/10.1007/s10107-019-01406-y), *Lower bounds for finding stationary points I*; [Cartis, Gould & Toint 2022](https://doi.org/10.1137/1.9781611976991), *Evaluation Complexity of Algorithms for Nonconvex Optimization: Theory, Computation and Perspectives*


