# Nonsmooth Optimization

Area `PaperLib.Optimization.NonsmoothOptimization` of DeepMind's PaperLib: 32 modules, 1,144 public theorems, 117 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `NonsmoothOptimization` | 7 | Nonsmooth Optimization: Weak Convexity, Set Smoothness, and Randomized Ball Smoothing |
| `BallMoments` | 15 | Spherical and Uniform-Ball Projection Moments and Paley–Zygmund Anti-Concentration |
| `ChenSmoothing` | 110 | Chen Smoothing Calculus, Univariate Smoothers, and Vial `ρ`-Convexity |
| `CompositeWeakMoreau` | 69 | Composite Weakly Convex Functions, Subdifferential Coincidence, and Moreau Envelopes |
| `ConvexMcShane` | 4 | Convex McShane–Whitney Extension and Quadratic Pushback Lemma |
| `DifferenceOfConvex` | 71 | Difference-of-Convex (DC) Functions, Calculus, Surrogate Monotonicity, and Witnesses |
| `DualNormMoments` | 35 | Dual-Norm Moment Bounds for Spherical Two-Point Gradient Estimators |
| `ExtendedWeakConvexity` | 46 | Extended-Real Weak Convexity, Limiting Subdifferentials, and Proximal Calculus |
| `GaussianHessianEstimator` | 35 | Gaussian Zeroth-Order Hessian Estimators and Multivariate Isserlis Identities |
| `GaussianSmoothing` | 51 | Gaussian Smoothing and Zeroth-Order Gradient Estimators |
| `GeneralizedGoldstein` | 27 | Projected Gradient Mapping and Generalized Goldstein Stationarity |
| `GoldsteinCalculus` | 34 | Generalized Goldstein Subdifferentials, Concave Deviation, and Deterministic Bisection |
| `GoldsteinRandSearch` | 39 | Randomized Goldstein Minimum-Norm Search: Definitions and Invariants |
| `GoldsteinSmoothing` | 32 | Centered One-Point Ball Smoothing, Goldstein Subdifferential Calculus, and Fritz–John Optimality |
| `QuasiSubgradient` | 33 | Quasi-Subdifferentials, Hölder Growth, and Kiwiel–Hu Subgradient Bounds |
| `RandSearchBoosting` | 9 | Multi-Epoch Probability Boosting for `RandSearch` |
| `RandSearchPotential` | 4 | Potential Decay and Single-Epoch Markov Bound for `RandSearch` |
| `RandomScaling` | 22 | Random Scaling Taylor Identities for Nonsmooth Optimization |
| `RandomizedSmoothing` | 32 | Randomized Ball Smoothing, Two-Point Estimators, and Robinson–Atenas Transport |
| `RayDifferentiability` | 18 | Ray Differentiability, Lipschitz Ray FTC, and Perturbed Ball Sampling |
| `RelaxedStationarity` | 27 | Relaxed Goldstein Stationarity Seminorm and First-Order Stationarity Reductions |
| `SetSmoothness` | 73 | Set Smoothness, Hausdorff Lipschitz Set Maps, and Parametric Value Functions |
| `SphericalStokes` | 11 | Spherical Stokes Ball-to-Sphere Gradient Identities for `C¹` Objectives |
| `StrongQuasiconvex` | 48 | Quadratic-Modulus Strong Quasiconvexity, Fractional Ratios, and Hilbert Subgradient Bounds |
| `SubgradientLineSearch` | 22 | Nonsmooth Convex Directional Derivatives, Subgradient Armijo Line Search, and Coercivity |
| `SubspaceGaussianSmoothing` | 44 | Subspace and Full-Space Nesterov–Spokoiny Gaussian Smoothing |
| `VectorBallSmoothing` | 70 | Continuous and Vector-Valued Randomized Ball Smoothing |
| `WeakClarkeCalculus` | 13 | Clarke Calculus, Marchaud/Lyapunov Theory, and Finite Maxima for Weakly Convex Functions |
| `WeakConvexity` | 71 | Weak Convexity, Hilbert Clarke Subdifferentials, Moreau Envelopes, and Approximate Stationarity |
| `WeakErealMoreau` | 16 | Extended-Real Weak Convexity, Composite Sum Rules, and Hilbert Subdifferential Bridges |
| `WeaklyConvexRegularity` | 23 | Regularity, Smooth Envelopes, and Integral Preservation for Weakly Convex Functions |
| `WeightedL1` | 33 | Diagonal-Weighted $\ell^1$ Seminorms and Convex Subdifferentials |

### Nonsmooth Optimization: Weak Convexity, Set Smoothness, and Randomized Ball Smoothing

`PaperLib.Optimization.NonsmoothOptimization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization.lean) · 7 public theorems · 0 definitions · 209 lines

Umbrella module for `PaperLib.Optimization.NonsmoothOptimization`, developing the variational, set-valued, and stochastic zeroth-order foundations of structured nonsmooth optimization on top of `Mathlib` and `TauCeti`:

- Weak convexity and weak concavity on real Hilbert spaces (`NonsmoothOptimization.IsWeaklyConvexOn`, `NonsmoothOptimization.IsWeaklyConcaveOn`), Riesz-identified Clarke subdifferentials (`NonsmoothOptimization.clarkeGradSet`), three-way equivalence with quadratic subgradient support and hypomonotonicity (`NonsmoothOptimization.isWeaklyConvex_tfae`), weakly convex Moreau envelopes and proximal operators on `TauCeti.moreauEnvelope` / `TauCeti.proximalMap`, approximate Clarke and Goldstein stationarity, and Tian et al.'s separation witness (`PaperLib.Optimization.NonsmoothOptimization.WeakConvexity`).
- Effective domains (`NonsmoothOptimization.setDom`), extended Hausdorff Lipschitz continuity (`NonsmoothOptimization.IsHausdorffLipschitzOn`), quadratic set approximation and set smoothness (`NonsmoothOptimization.HasQuadSetApproxOn`, `NonsmoothOptimization.IsSetSmoothOn`) with exact Minkowski ball inclusions, parametric supremum/infimum value functions (`NonsmoothOptimization.pessimisticValue`, `NonsmoothOptimization.optimisticValue`) with non-compact Hausdorff-Lipschitz and weak convexity/concavity theorems, second-order Hessian Lipschitz remainders, and residual backfilling identities (`PaperLib.Optimization.NonsmoothOptimization.SetSmoothness`).
- Robinson–Atenas approximate-to-exact subdifferential transport (`NonsmoothOptimization.robinson_atenas_transport`), uniform ball smoothing (`NonsmoothOptimization.ballSmoothedFun`), unconditional all-dimension ($m \ge 1$) differentiability, unbiasedness, $\sqrt{m} M / \varepsilon$ gradient Lipschitzness, and $9 m M^2 \le 16\sqrt{2\pi}\,m M^2$ second-moment bounds for the two-point spherical estimator via De Giorgi–Gauss–Green and Gaussian Poincaré concentration, together with the 1D sphere-smoothing non-differentiability counterexample (`PaperLib.Optimization.NonsmoothOptimization.RandomizedSmoothing`).
- Non-Euclidean dual-norm moment bounds for two-point spherical gradient estimators via canonical dual functionals (`NonsmoothOptimization.dualOfInner`), spherical dual-norm fourth-moment factors (`NonsmoothOptimization.sphereDualNormFourthMoment`), convexity preservation and one-point unbiasedness, fourth-moment spherical difference concentration, Shamir's dual-norm second-moment bound, and $\ell_2$/$\ell_1$ specializations (`PaperLib.Optimization.NonsmoothOptimization.DualNormMoments`).
- Continuous and Banach- or Hilbert-valued uniform ball smoothing (`NonsmoothOptimization.vecBallSmooth`), closed-convex-set invariance via Hahn–Banach separation, one-point and two-point spherical Jacobian estimators (`NonsmoothOptimization.onePointJacobianEst`, `NonsmoothOptimization.twoPointJacobianEst`, `NonsmoothOptimization.vecSphereSmoothJac`), unconditional $C^1$ Fréchet differentiability and scalar gradient formulas for arbitrary continuous maps (no Lipschitz assumption), sharp $k_1 = 1$ operator-norm Jacobian Lipschitzness ($\sqrt{d}\,L/\varepsilon$), Rademacher integral representation of the smoothed Jacobian, Shamir's universal constant sharpness ($k_2 \ge 1$), Hilbert-space variance identities, and i.i.d. mini-batch spherical product measures (`NonsmoothOptimization.uniformSphereBatchMeasure`) with $1/Q$ variance reduction (`PaperLib.Optimization.NonsmoothOptimization.VectorBallSmoothing`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsSetSmoothOn.isWeaklyConvexOn_pessimisticValue`, `IsSetSmoothOn.isWeaklyConcaveOn_optimisticValue`, `IsWeaklyConvex.ballSmoothedFun`, `IsWeaklyConcave.ballSmoothedFun`, `exists_mem_clarkeGradSet_near_of_hasGradientAt_ballSmoothedFun`, `isApproxClarkeStationary_of_hasGradientAt_ballSmoothedFun`, `infDist_zero_clarkeGradBall_sq_le_of_hasGradientAt_ballSmoothedFun`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.NonsmoothOptimization` covering weak convexity and concavity under set-valued smoothness, randomized ball smoothing, and approximate Clarke stationarity. (7 declarations; Vial 1983; Davis & Drusvyatskiy 2019; Flaxman, Kalai & McMahan 2004)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Vial 1983](https://doi.org/10.1287/moor.8.2.231), *Strong and Weak Convexity of Sets and Functions*; [Davis & Drusvyatskiy 2019](https://doi.org/10.1137/18m1178244), *Stochastic Model-Based Minimization of Weakly Convex Functions*; [Flaxman, Kalai & McMahan 2004](https://arxiv.org/abs/cs/0408007), *Online convex optimization in the bandit setting: gradient descent without a gradient*


### Spherical and Uniform-Ball Projection Moments and Paley–Zygmund Anti-Concentration

`PaperLib.Optimization.NonsmoothOptimization.BallMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/BallMoments.lean) · 15 public theorems · 0 definitions · 502 lines

This module develops first- and second-order linear-projection moments under the uniform laws on the unit sphere and unit ball of a finite-dimensional real inner product space `E`, together with a general Paley–Zygmund anti-concentration inequality and its specialization to uniform ball projections.

**Main declarations (`namespace NonsmoothOptimization`)**

- `integral_abs_inner_uniformSphereMeasure_le`: upper bound `∫ u, |⟪g, (u : E)⟫_ℝ| ∂uniformSphereMeasure E ≤ ‖g‖ / √(finrank ℝ E)` by Cauchy–Schwarz / variance nonnegativity.
- `integral_abs_inner_stdGaussian`: exact Gaussian projection first moment `∫ x, |⟪g, x⟫_ℝ| ∂stdGaussian E = √(2 / π) * ‖g‖`.
- `div_sqrt_finrank_le_integral_abs_inner_uniformSphereMeasure`: spherical projection lower bound `√(2 / π) * ‖g‖ / √(finrank ℝ E) ≤ ∫ u, |⟪g, (u : E)⟫_ℝ| ∂uniformSphereMeasure E` in positive dimension.
- `integral_abs_inner_uniformSphereMeasure_eq_norm_mul`, `exists_const_forall_integral_abs_inner_uniformSphereMeasure`, `exists_const_integral_abs_inner_uniformSphereMeasure`: rotational scaling and existence of a dimension-only constant `c ∈ [1 / 20, 1]` satisfying `∫ u, |⟪g, (u : E)⟫_ℝ| ∂uniformSphereMeasure E = c * ‖g‖ / √(finrank ℝ E)`.
- `integral_abs_inner_uniformBallMeasure_eq`, `div_sqrt_finrank_le_integral_abs_inner_uniformBallMeasure`, `integral_inner_sq_uniformBallMeasure`: polar–beta reduction for the uniform unit ball absolute first moment, the `‖g‖ / (4 * √(finrank ℝ E))` lower bound, and the exact second moment `‖g‖ ^ 2 / (finrank ℝ E + 2)`.
- `paley_zygmund_nonneg`, `measureReal_abs_inner_uniformBallMeasure_ge`: general Paley–Zygmund lower tail inequality on probability spaces and the `(1 / 32 : ℝ)` anti-concentration lower bound for `|⟪g, v⟫_ℝ| ≥ ‖g‖ / (8 * √(finrank ℝ E))` on the unit ball.
- `integral_abs_inner_uniformSphereMeasure_real`, `integral_abs_inner_uniformBallMeasure_real`, `integral_inner_sq_uniformBallMeasure_real`, `measureReal_abs_inner_uniformBallMeasure_real_one`: concrete `d = 1` (`E = ℝ`) evaluations.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Spokoiny 2017](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*; [Shamir 2015](https://arxiv.org/abs/1507.08752), *An Optimal Algorithm for Bandit and Zero-Order Convex Optimization with Two-Point Feedback*; [Duchi, Bartlett & Wainwright 2012](https://doi.org/10.1109/cdc.2012.6426698), *Randomized smoothing for (parallel) stochastic optimization*


### Chen Smoothing Calculus, Univariate Smoothers, and Vial `ρ`-Convexity

`PaperLib.Optimization.NonsmoothOptimization.ChenSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/ChenSmoothing.lean) · 110 public theorems · 10 definitions · 1,380 lines

Reusable smoothing-approximation calculus in the sense of Chen (2012), standard univariate Huber and quadratic-square-root smoothers for `(·)_+` and `|·|`, Vial `ρ`-convexity bridges to `StrongConvexOn` and `IsWeaklyConvex`, composite weak convexity under `HasLipschitzGrad`, sublevel strong-convexity gradient bounds, and separation/sharpness witnesses.

**Main declarations (`namespace NonsmoothOptimization`)**

- **Chen smoothing functions & maps**: `IsSmoothingFunction`, `IsSmoothingMap`, `IsSmoothingMap.continuous`, `IsSmoothingFunction.continuous`, `IsSmoothingFunction.{const,neg,add,sub,smul,sum,comp,comp_real}`, `IsSmoothingMap.{const,neg,add,sub,smul,sum,prodMk,pi,comp}`.
- **Univariate smoothers**: `huberPosPart`, `huberPosPartDeriv`, `quadSqrtPosPart`, `huberAbs`, `huberAbsDeriv`, `quadSqrtAbs`, with convexity, `1`-Lipschitzness, exact derivative and gradient-Lipschitz bounds, uniform error bounds (`μ / 8`, `μ`, `μ / 4`, `2 * μ`), $C^1$ / $C^\omega$ regularity, Chen smoothing proofs, and inner-product affine composition gradient-Lipschitz theorems (`hasLipschitzGrad_one_sub_huberAbs_comp_inner`, `hasLipschitzGrad_huberAbs_comp_inner`, `hasLipschitzGrad_huberPosPart_comp_inner`).
- **Vial `ρ`-convexity, composite weak convexity & sublevel bounds**: `IsRhoConvexOn`, `IsRhoConvex`, `isRhoConvex_iff_exists_convexOn`, `isRhoConvex_iff_isWeaklyConvex`, `IsRhoConvex.{add,smul,mono}`, `isRhoConvex_norm_sub_sq`, `isWeaklyConvex_comp_of_convex_lipschitz_of_hasLipschitzGrad`, `isRhoConvex_comp_of_convex_lipschitz_of_hasLipschitzGrad`, `exists_pos_mu_grad_bounds_of_strongConvexOn_sublevel`.
- **Witnesses**: `not_differentiableAt_huberPosPartDeriv`, `not_differentiableAt_huberAbsDeriv`, `not_isSmoothingFunction_max_zero`, `not_isRhoConvex_dcTent`, `exists_nontrivial_isRhoConvex_comp_huberAbs`, `exists_nontrivial_sublevel_sc_grad_bounds`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Chen 2012](https://doi.org/10.1007/s10107-012-0569-0), *Smoothing methods for nonsmooth, nonconvex minimization*; [Vial 1983](https://doi.org/10.1287/moor.8.2.231), *Strong and Weak Convexity of Sets and Functions*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Composite Weakly Convex Functions, Subdifferential Coincidence, and Moreau Envelopes

`PaperLib.Optimization.NonsmoothOptimization.CompositeWeakMoreau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/CompositeWeakMoreau.lean) · 69 public theorems · 3 definitions · 1,480 lines

Variational and proximal analysis of additive composite objectives `F(x) = f(x) + r(x)` on real Hilbert spaces `H`, where `f : H → ℝ` is `ρ`-weakly convex (`NonsmoothOptimization.IsWeaklyConvex`) and `r : H → EReal` is closed, convex, and proper (`NonsmoothOptimization.IsClosedConvexProper`):

- Regularity, quadratic shift epigraph convexity, and `(-ρ)`-geodesic convexity of `compositeObj`.
- Coincidence of `innerFrechetSubdiff`, `innerLimitingSubdiff`, and `strongSubdifferential (-ρ)`, global quadratic support, `ρ`-hypomonotonicity, Clarke-plus-convex and `C^1` sum rules.
- Composite Moreau envelope and proximal calculus for `0 < 1 - ρ * γ`: singleton resolvent, shifted convex reductions, `(1 - ρ * γ)⁻¹`-Lipschitz `proximalMap`, global differentiability and `max (γ⁻¹) (|ρ| / (1 - ρ * γ))`-Lipschitz gradient of `moreauEnvelope`, three-point descent, stationarity residual bounds, fixed-point equivalence, and near-stationarity certificates.
- Quadratic-plus-linear proximal-gradient splitting, constrained `charIndicator` specialization, and `[Nontrivial]` witnesses including sharpness at `ρ * γ = 1` and `ρ * γ > 1`.

**Main declarations**

- `NonsmoothOptimization.compositeObj`, `NonsmoothOptimization.IsClosedConvexProper`, `NonsmoothOptimization.isClosedConvexProper_compositeObj_add_quad`, `NonsmoothOptimization.geodesicallyConvex_compositeObj`.
- `NonsmoothOptimization.innerFrechetSubdiff_compositeObj_eq_strongSubdifferential`, `NonsmoothOptimization.innerLimitingSubdiff_compositeObj_eq_strongSubdifferential`, `NonsmoothOptimization.innerLimitingSubdiff_compositeObj_eq_innerFrechetSubdiff`, `NonsmoothOptimization.mem_innerLimitingSubdiff_compositeObj_iff_quadratic_support`, `NonsmoothOptimization.compositeObj_subgradient_hypomonotone`, `NonsmoothOptimization.add_mem_innerFrechetSubdiff_compositeObj_of_mem_clarkeGradSet`, `NonsmoothOptimization.innerFrechetSubdiff_compositeObj_eq_add_of_hasFDerivAt`, `NonsmoothOptimization.innerLimitingSubdiff_compositeObj_eq_add_of_contDiffAt`.
- `NonsmoothOptimization.existsUnique_mem_moreauYosidaResolvent_compositeObj`, `NonsmoothOptimization.moreauEnvelope_compositeObj_eq_shifted`, `NonsmoothOptimization.proximalMap_compositeObj_eq_shifted`, `NonsmoothOptimization.lipschitzWith_proximalMap_compositeObj`, `NonsmoothOptimization.hasGradientAt_moreauEnvelope_compositeObj`, `NonsmoothOptimization.lipschitzWith_gradient_moreauEnvelope_compositeObj`, `NonsmoothOptimization.moreauEnvelope_compositeObj_add_le`, `NonsmoothOptimization.smul_sub_proximalMap_mem_innerLimitingSubdiff_compositeObj`, `NonsmoothOptimization.mul_infDist_innerLimitingSubdiff_proximalMap_compositeObj_le`, `NonsmoothOptimization.norm_sub_proximalMap_compositeObj_le`, `NonsmoothOptimization.proximalMap_compositeObj_eq_self_iff_zero_mem_innerLimitingSubdiff`, `NonsmoothOptimization.exists_near_subgradient_compositeObj_of_norm_gradient_moreauEnvelope_le`.
- `NonsmoothOptimization.proximalMap_compositeObj_eq_proximalMap_sub_smul_grad`, `NonsmoothOptimization.moreauEnvelope_compositeObj_eq_moreauEnvelope_sub_smul_grad`, `NonsmoothOptimization.isClosedConvexProper_charIndicator`, `NonsmoothOptimization.zero_mem_innerFrechetSubdiff_compositeObj_charIndicator_iff`, `NonsmoothOptimization.exists_nontrivial_isClosedConvexProper`, `NonsmoothOptimization.exists_nontrivial_not_isClosedConvexProper`, `NonsmoothOptimization.exists_nontrivial_compositeObj_moreau_witness`, `NonsmoothOptimization.not_subsingleton_and_not_differentiable_compositeObj_at_threshold`, `NonsmoothOptimization.moreauYosida_compositeObj_eq_bot_of_gt_threshold`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Davis & Drusvyatskiy 2019](https://doi.org/10.1137/18m1178244), *Stochastic Model-Based Minimization of Weakly Convex Functions*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Vial 1983](https://doi.org/10.1287/moor.8.2.231), *Strong and Weak Convexity of Sets and Functions*


### Convex McShane–Whitney Extension and Quadratic Pushback Lemma

`PaperLib.Optimization.NonsmoothOptimization.ConvexMcShane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/ConvexMcShane.lean) · 4 public theorems · 1 definitions · 517 lines

Flags: 1 formalization caveat

Two foundational tools for nonsmooth convex optimization:

1. **Convex McShane–Whitney / infimal-convolution extension** on an arbitrary real normed space `E`: for nonempty `Y ⊆ E`, `0 ≤ L`, and `f : E → ℝ` that is `L`-Lipschitz on `Y`, the infimal convolution `x ↦ inf_{w ∈ Y} (f w + L * ‖x - w‖)` agrees with `f` on `Y`, is globally `L`-Lipschitz on `E`, is the largest globally `L`-Lipschitz minorant of `f` on `Y`, and is globally convex on `E` whenever `Y` is convex and `f` is convex on `Y`. On a real inner product space `H`, every global Hilbert subgradient (`Optimization.hilbertSubdiff`) of a globally `L`-Lipschitz function—hence of the extension—has norm at most `L`; conversely, a uniform subgradient norm bound `L` on `Y` implies `L`-Lipschitz continuity on `Y`.
2. **Quadratic Pushback Lemma** on an arbitrary real inner product space `H`: for convex `r` on a convex set `Y` and `0 < ζ`, any minimizer `y ∈ Y` of `x ↦ r x + ζ * ‖x - xTilde‖ ^ 2` satisfies `r y + ζ * ‖y - xTilde‖ ^ 2 ≤ r z + ζ * ‖z - xTilde‖ ^ 2 - ζ * ‖z - y‖ ^ 2` for all `z ∈ Y`, and is therefore unique.

**Main declarations**

- **Convex McShane–Whitney extension**: `convexMcShaneExtension`, `convexMcShaneExtension_def`, `convexMcShaneExtension_empty`, `convexMcShaneExtension_singleton`, `convexMcShaneExtension_zero_lip`, `bddBelow_convexMcShaneRange`, `convexMcShaneExtension_le`, `le_convexMcShaneExtension`, `convexMcShaneExtension_eq_of_mem`, `le_convexMcShaneExtension_of_lipschitz`, `abs_convexMcShaneExtension_sub_le`, `lipschitzWith_convexMcShaneExtension`, `convexOn_convexMcShaneExtension`.
- **Hilbert subgradient bounds**: `norm_le_of_mem_hilbertSubdiff_of_lipschitz`, `norm_le_of_mem_hilbertSubdiff_convexMcShaneExtension`, `abs_sub_le_of_forall_exists_mem_hilbertSubdiff`, `mem_hilbertSubdiff_convexMcShaneExtension_iff_of_mem`.
- **Quadratic pushback lemma**: `quadratic_pushback_le`, `eq_of_isMinOn_add_mul_norm_sq`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [McShane 1934](https://doi.org/10.1090/s0002-9904-1934-05978-0), *Extension of range of functions*; [Hiriart-Urruty 1980](https://doi.org/10.1016/0022-247x(80)90246-2), *Extension of Lipschitz functions*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Difference-of-Convex (DC) Functions, Calculus, Surrogate Monotonicity, and Witnesses

`PaperLib.Optimization.NonsmoothOptimization.DifferenceOfConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/DifferenceOfConvex.lean) · 71 public theorems · 3 definitions · 766 lines

Foundational infrastructure for difference-of-convex (DC) functions over real topological vector spaces, real inner product and Hilbert spaces, finite-dimensional normed spaces, and `ℝ`:

1. **Definition and constructors**: `NonsmoothOptimization.IsDC` (`isDC_def`, `isDC_iff`, `IsDC.continuous`, `isDC_const`, `isDC_zero`, `ConvexOn.isDC`, `ConcaveOn.isDC`, `ContinuousLinearMap.isDC`, `ContinuousAffineMap.isDC`).
2. **Algebraic, lattice, and affine calculus**: `IsDC.neg`, `isDC_neg_iff`, `IsDC.add`, `IsDC.sub`, `IsDC.add_const`, `IsDC.sub_const`, `IsDC.const_sub`, `IsDC.smul` (arbitrary `c : ℝ`), `IsDC.sum`, `IsDC.sum_apply`, `IsDC.max`, `IsDC.sup`, `IsDC.min`, `IsDC.inf`, `IsDC.abs`, `IsDC.posPart`, `IsDC.negPart`, `IsDC.sup'`, `IsDC.inf'`, `IsDC.comp_continuousLinearMap`, `IsDC.comp_continuousLinear_add`, `IsDC.comp_continuousAffineMap`.
3. **Weak convexity embedding and DC surrogate monotonicity**: `isDC_norm`, `isDC_norm_sq`, `IsWeaklyConvex.isDC` (handling both `0 ≤ ρ` and `ρ < 0`), `IsWeaklyConcave.isDC`, `dcSurrogate` (`_def`, `_apply`, `_self`, `convexOn_dcSurrogate`, `continuous_dcSurrogate`, `sub_le_dcSurrogate`, `mem_subdifferential_dcSurrogate_iff`), `subdifferential_inner_nonneg`, `dc_subgradient_surrogate_inner_nonneg`, `dcSurrogate_inner_nonneg`, and Hilbert `clarkeGradSet` counterparts `clarkeGradSet_inner_nonneg_of_convexOn`, `clarkeGradSet_dc_subgradient_surrogate_inner_nonneg`, `mem_clarkeGradSet_dcSurrogate_iff`, `sub_le_dcSurrogate_of_mem_clarkeGradSet`, `dcSurrogate_clarkeGradSet_inner_nonneg`.
4. **Finite-dimensional Lipschitz regularity**: `ConvexOn.exists_lipschitzOnWith_closedBall`, `IsDC.exists_lipschitzOnWith_closedBall`, `IsDC.isLocallyLipschitzAt`, `IsDC.locallyLipschitz`, `ConvexOn.exists_lipschitzOnWith_Icc`, `IsDC.exists_lipschitzOnWith_Icc`, `IsDC.exists_lipschitzOnWith_neg_one_one`.
5. **Separating witnesses**: tent witness `dcTentPos` (`isDC_dcTent`, `not_convexOn_dcTent`, `not_isWeaklyConvex_dcTent`, `not_isWeaklyConcave_dcTent`, `exists_dc_not_isWeaklyConvex`), continuous non-DC cusp `continuous_sqrt_abs` / `not_isDC_sqrt_abs` / `exists_continuous_not_isDC`, and `[Nontrivial E]` generalizations `exists_nontrivial_isDC_not_isWeaklyConvex`, `not_isDC_sqrt_norm`, `exists_nontrivial_continuous_not_isDC`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsDC`, `isDC_def`, `isDC_iff`, `IsDC.continuous`, `IsDC.exists_convexOn_sub`, `isDC_const`, `isDC_zero`, `_root_.ConvexOn.isDC`, `_root_.ConcaveOn.isDC`, `_root_.ContinuousLinearMap.isDC`, `IsDC.neg`, `isDC_neg_iff`, `IsDC.add`, `IsDC.sub`, `IsDC.add_const`, `IsDC.sub_const`, `IsDC.const_sub`, `IsDC.smul`, `IsDC.sum`, `IsDC.sum_apply`, `IsDC.max`, `IsDC.sup`, `IsDC.min`, `IsDC.inf`, `IsDC.abs`, `IsDC.posPart`, `IsDC.negPart`, `IsDC.sup'`, `IsDC.inf'`, `IsDC.comp_continuousLinearMap`, `IsDC.comp_continuousLinear_add`, `IsDC.comp_continuousAffineMap`, `_root_.ContinuousAffineMap.isDC`, `isDC_norm`, `isDC_norm_sq`, `IsWeaklyConvex.isDC`, `IsWeaklyConcave.isDC`, `dcSurrogate`, `dcSurrogate_def`, `dcSurrogate_apply` …

**Sources**: [Hiriart-Urruty & Lemaréchal 1993](https://doi.org/10.1007/978-3-662-02796-7), *Convex Analysis and Minimization Algorithms I*; [Hartman 1959](https://doi.org/10.2140/pjm.1959.9.707), *On functions representable as a difference of convex functions*; [Le Thi & Pham Dinh 2005](https://doi.org/10.1007/s10479-004-5022-1), *The DC (Difference of Convex Functions) Programming and DCA Revisited with DC Models of Real World Nonconvex Optimization Problems*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### Dual-Norm Moment Bounds for Spherical Two-Point Gradient Estimators

`PaperLib.Optimization.NonsmoothOptimization.DualNormMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/DualNormMoments.lean) · 35 public theorems · 2 definitions · 739 lines

General-norm and dual-norm moment infrastructure for randomized ball smoothing and the symmetric two-point spherical gradient estimator on finite-dimensional real inner product spaces `E`, paired with an arbitrary real normed space `F` via `e : E ≃L[ℝ] F` (dual norm in `StrongDual ℝ F`).

**Main declarations (`namespace NonsmoothOptimization`)**

- **Convexity, non-Euclidean bias, one-point unbiasedness**: `convexOn_ballSmoothedFun`, `abs_ballSmoothedFun_sub_le_of_equiv`, `integral_onePointEstimator_eq_gradient_ballSmoothedFun`.
- **Canonical dual functional & fourth-moment factor**: `dualOfInner` (`_def`, `_apply`, `_apply_equiv`, `_smul`, `_add`, `_neg`, `_sub`, `_zero`, `continuous_dualOfInner`, `norm_dualOfInner_le`, `norm_dualOfInner_refl`, `norm_dualOfInner_twoPointEstimator_le`, `norm_dualOfInner_twoPointEstimator_le_symm`), `sphereDualNormFourthMoment` (`_def`, `_nonneg`, `_le_of_bound`, `_le_norm_symm_sq`, `_refl`).
- **Fourth-moment concentration & Shamir (2017) Lemma 9**: `integral_twoPoint_diff_pow_four_le`, `integral_homog_twoPointEstimator_sq_le`, `integral_norm_dualOfInner_twoPointEstimator_sq_le`, `integral_norm_dualOfInner_twoPointEstimator_sq_le_of_equiv`, `integral_norm_dualOfInner_twoPointEstimator_sq_le_of_bound`.
- **`ℓ_2`/`ℓ_1` specializations** (`PiLp.idCLE`): `norm_piLp_idCLE_two_one_symm_le`, `norm_piLp_idCLE_two_one_le`, `norm_dualOfInner_piLp_idCLE_two_one_eq`, `norm_dualOfInner_piLp_idCLE_two_one_sphere_le`, `sphereDualNormFourthMoment_piLp_idCLE_two_one_le`, `integral_norm_dualOfInner_refl_twoPointEstimator_sq_le`, `integral_norm_dualOfInner_l1_twoPointEstimator_sq_le`.
- **Witnesses**: `exists_dualNormTwoPoint_witness`, `exists_dualOfInner_strict_lt_euclidean_witness`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Shamir 2015](https://arxiv.org/abs/1507.08752), *An Optimal Algorithm for Bandit and Zero-Order Convex Optimization with Two-Point Feedback*; [Duchi, Bartlett & Wainwright 2012](https://doi.org/10.1109/cdc.2012.6426698), *Randomized smoothing for (parallel) stochastic optimization*; [Flaxman, Kalai & McMahan 2004](https://arxiv.org/abs/cs/0408007), *Online convex optimization in the bandit setting: gradient descent without a gradient*


### Extended-Real Weak Convexity, Limiting Subdifferentials, and Proximal Calculus

`PaperLib.Optimization.NonsmoothOptimization.ExtendedWeakConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/ExtendedWeakConvexity.lean) · 46 public theorems · 2 definitions · 1,349 lines

Extends the weak convexity framework of `WeakConvexity` to proper lower semicontinuous extended-real functionals `f : H → EReal` on real inner product and Hilbert spaces:

- **Extended-real weak convexity**: `IsErealWeaklyConvexOn` and `IsErealWeaklyConvex` via the extended-real secant inequality, bridge `isErealWeaklyConvexOn_coe_iff` / `isErealWeaklyConvex_coe_iff` to real-valued weak convexity, and quadratic shift into `VariationalAnalysis.InGamma0` (`inGamma0_add_half_norm_sq`).
- **Subdifferential equivalence and three-way characterization**: agreement of `VariationalAnalysis.innerFrechetSubdiff` and `VariationalAnalysis.innerLimitingSubdiff` on proper weakly convex functionals, convex-shift subdifferential equivalence, quadratic lower support characterization, and three-way equivalence (`isErealWeaklyConvex_coe_tfae`) on finite-dimensional Hilbert spaces.
- **Moreau envelope and proximal operator calculus**: single-valuedness, `(1 - τ * ρ)⁻¹`-Lipschitz continuity of `TauCeti.proximalMap f τ`, resolvent equivalence with `VariationalAnalysis.innerLimitingSubdiff f`, $C^1$ smoothness and gradient Lipschitzness of `TauCeti.moreauEnvelope f τ`, Yosida resolvent inversion, and stationarity coincidence.
- **Moreau semigroup inequality and local convexity transfer**: nested envelope inequality `moreauEnvelope_le_moreauEnvelope_add_div`, exact Yosida attainment, convexity preservation `convexOn_moreauEnvelope_of_convexOn_moreauEnvelope`, monotone-gradient convexity on convex sets, and nontrivial positive and sharpness witnesses on `ℝ`.

**Main declarations**

- `NonsmoothOptimization.IsErealWeaklyConvexOn`, `NonsmoothOptimization.IsErealWeaklyConvex`, `NonsmoothOptimization.isErealWeaklyConvexOn_coe_iff`, `NonsmoothOptimization.isErealWeaklyConvex_coe_iff`, `NonsmoothOptimization.inGamma0_add_half_norm_sq`.
- `NonsmoothOptimization.mem_innerLimitingSubdiff_iff_mem_subdifferential_add_half_norm_sq`, `NonsmoothOptimization.innerFrechetSubdiff_eq_innerLimitingSubdiff_of_isErealWeaklyConvex`, `NonsmoothOptimization.mem_innerLimitingSubdiff_iff_quadratic_lower`, `NonsmoothOptimization.isErealWeaklyConvex_coe_tfae`.
- `NonsmoothOptimization.existsUnique_mem_moreauYosidaResolvent_of_isErealWeaklyConvex`, `NonsmoothOptimization.lipschitzWith_proximalMap_of_isErealWeaklyConvex`, `NonsmoothOptimization.eq_proximalMap_iff_mem_innerLimitingSubdiff_of_isErealWeaklyConvex`, `NonsmoothOptimization.hasGradientAt_moreauEnvelope_of_isErealWeaklyConvex`, `NonsmoothOptimization.gradient_moreauEnvelope_of_isErealWeaklyConvex`, `NonsmoothOptimization.lipschitzWith_gradient_moreauEnvelope_of_isErealWeaklyConvex`, `NonsmoothOptimization.contDiff_one_moreauEnvelope_of_isErealWeaklyConvex`, `NonsmoothOptimization.gradient_moreauEnvelope_eq_zero_iff_zero_mem_innerLimitingSubdiff`, `NonsmoothOptimization.gradient_moreauEnvelope_eq_iff_mem_innerLimitingSubdiff`.
- `NonsmoothOptimization.moreauEnvelope_le_moreauEnvelope_add_div`, `NonsmoothOptimization.moreauEnvelope_eq_moreauEnvelope_add_div_of_yosida`, `NonsmoothOptimization.convexOn_moreauEnvelope_of_convexOn_moreauEnvelope`, `NonsmoothOptimization.convexOn_of_monotone_gradient`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Davis & Drusvyatskiy 2019](https://doi.org/10.1137/18m1178244), *Stochastic Model-Based Minimization of Weakly Convex Functions*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*


### Gaussian Zeroth-Order Hessian Estimators and Multivariate Isserlis Identities

`PaperLib.Optimization.NonsmoothOptimization.GaussianHessianEstimator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/GaussianHessianEstimator.lean) · 35 public theorems · 4 definitions · 706 lines

Flags: 3 formalization caveats

Second-order Gaussian zeroth-order derivative (Hessian) estimators on `EuclideanSpace ℝ (Fin d)` together with multivariate standard Gaussian coordinate moment, Stein, and Isserlis identities under `ProbabilityTheory.stdGaussian (EuclideanSpace ℝ (Fin d))`:

1. **Definitions and algebraic properties**: the Gaussian Hessian kernel `gaussianHessKernel z = z zᵀ - I`, the uncentered one-point gradient estimator `gaussianRawOnePointGradEst`, the one-point Hessian estimator `gaussianOnePointHessEst`, and the symmetric three-point Hessian estimator `gaussianThreePointHessEst`, together with symmetry, evenness, trace, and squared Frobenius norm formulas.
2. **Coordinate moments and Stein/Isserlis identities**: first through fourth coordinate moments under `stdGaussian (EuclideanSpace ℝ (Fin d))`, zero-mean property of `gaussianHessKernel`, expected squared Frobenius norm `d ^ 2 + d`, the vector Stein identity `∫ z, ⟪v, z⟫_ℝ • z = v`, and the quadratic-form Stein/Isserlis identity `∫ z, (zᵀ A z) * (z zᵀ - I)ᵢⱼ = Aᵢⱼ + Aⱼᵢ` (simplifying to `2 * Aᵢⱼ` for symmetric `A`).
3. **Mean equivalence of one-point and multi-point estimators**: equality in expectation between `gaussianOnePointEst`, `gaussianTwoPointEst`, and `gaussianRawOnePointGradEst`, and between `gaussianThreePointHessEst` and `gaussianOnePointHessEst`.
4. **Quadratic unbiasedness witnesses**: exact Hessian recovery for both the three-point and one-point Gaussian Hessian estimators on symmetric quadratic functions `y ↦ (1 / 2) * ∑ p, ∑ q, A p q * y p * y q`.

**Main declarations**

- `NonsmoothOptimization.gaussianHessKernel`, `NonsmoothOptimization.gaussianRawOnePointGradEst`, `NonsmoothOptimization.gaussianOnePointHessEst`, `NonsmoothOptimization.gaussianThreePointHessEst`.
- `NonsmoothOptimization.gaussianHessKernel_isSymm`, `NonsmoothOptimization.gaussianHessKernel_neg`, `NonsmoothOptimization.trace_gaussianHessKernel`, `NonsmoothOptimization.sum_sq_gaussianHessKernel`, `NonsmoothOptimization.gaussianThreePointHessEst_neg_dir`, `NonsmoothOptimization.gaussianOnePointHessEst_isSymm`, `NonsmoothOptimization.gaussianThreePointHessEst_isSymm`.
- `NonsmoothOptimization.integral_coord_stdGaussian`, `NonsmoothOptimization.integral_coord_mul_stdGaussian`, `NonsmoothOptimization.integral_gaussianHessKernel_apply_stdGaussian`, `NonsmoothOptimization.integral_coord_mul_three_stdGaussian`, `NonsmoothOptimization.integral_coord_mul_four_stdGaussian`, `NonsmoothOptimization.integral_inner_smul_stdGaussian`, `NonsmoothOptimization.integral_quadForm_mul_gaussianHessKernel_stdGaussian`, `NonsmoothOptimization.integral_quadForm_mul_gaussianHessKernel_stdGaussian_of_isSymm`, `NonsmoothOptimization.integral_sum_sq_gaussianHessKernel_stdGaussian`.
- `NonsmoothOptimization.integral_gaussianOnePointEst_eq_rawOnePoint`, `NonsmoothOptimization.integral_gaussianTwoPointEst_eq_rawOnePoint`, `NonsmoothOptimization.integral_gaussianThreePointHessEst_eq_onePoint`.
- `NonsmoothOptimization.integral_gaussianThreePointHessEst_quadratic`, `NonsmoothOptimization.integral_gaussianOnePointHessEst_quadratic`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Balasubramanian & Ghadimi 2022](https://arxiv.org/abs/1809.06474), *Zeroth-Order Nonconvex Stochastic Optimization: Handling Constraints, High Dimensionality, and Saddle Points*; [Nesterov & Spokoiny 2017](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*


### Gaussian Smoothing and Zeroth-Order Gradient Estimators

`PaperLib.Optimization.NonsmoothOptimization.GaussianSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/GaussianSmoothing.lean) · 51 public theorems · 6 definitions · 1,295 lines

Coordinate-free analytical and probabilistic theory of Nesterov--Spokoiny isotropic Gaussian smoothing on finite-dimensional real inner product spaces `E`:

1. **Definitions & Lebesgue density bridge**: `stdGaussianDensity`, `gaussianSmoothedFun`, `gaussianOnePointEst`, `gaussianTwoPointEst`, and `integral_stdGaussian_eq_volume_integral`.
2. **Standard Gaussian norm moments**: integrability of `‖u‖ ^ k`, first-moment bound `≤ √d`, exact second moment `d`, exact fourth moment `d ^ 2 + 2 * d`, and shifted Lipschitz integrability.
3. **Regularity & approximation**: Lebesgue convolution formula for `0 < μ`, preservation of Lipschitz constants and `ρ`-weak convexity/concavity, and `|μ| * L * √d` uniform approximation.
4. **Differentiability & four gradient formulas**: `ContDiff ℝ 1` smoothness, four equivalent gradient representations (Lebesgue kernel integral, raw Stein expectation, one-point estimator, two-point estimator), and `(L / μ)`-Lipschitz gradient bound.
5. **Second-moment bounds & bivariate stochastic oracles**: `(d ^ 2 + 2 * d) * L ^ 2` second-moment bounds for deterministic estimators, plus unbiasedness and `(d ^ 2 + 2 * d) * M ^ 2` second-moment bounds for bivariate random integrands `F : E → Ξ → ℝ`.
6. **Separation witnesses**: on `[Nontrivial E]`, `(‖·‖)` is `1`-Lipschitz and not differentiable at `0`, whereas `gaussianSmoothedFun 1 (‖·‖)` is `C^1` everywhere, has zero gradient at `0`, and satisfies `0 < gaussianSmoothedFun 1 (‖·‖) 0`.

**Main declarations**

- `NonsmoothOptimization.stdGaussianDensity`, `NonsmoothOptimization.gaussianSmoothedFun`, `NonsmoothOptimization.gaussianOnePointEst`, `NonsmoothOptimization.gaussianTwoPointEst`.
- `NonsmoothOptimization.integrable_pow_norm_stdGaussian`, `NonsmoothOptimization.integral_norm_stdGaussian_le`, `NonsmoothOptimization.integral_norm_sq_stdGaussian`, `NonsmoothOptimization.integral_norm_pow_four_stdGaussian`.
- `NonsmoothOptimization.gaussianSmoothedFun_eq_volume_integral`, `NonsmoothOptimization.lipschitzWith_gaussianSmoothedFun`, `NonsmoothOptimization.abs_gaussianSmoothedFun_sub_le`, `NonsmoothOptimization.IsWeaklyConvex.gaussianSmoothedFun`, `NonsmoothOptimization.IsWeaklyConcave.gaussianSmoothedFun`.
- `NonsmoothOptimization.hasGradientAt_gaussianSmoothedFun`, `NonsmoothOptimization.gradient_gaussianSmoothedFun`, `NonsmoothOptimization.gradient_gaussianSmoothedFun_eq_volume_integral`, `NonsmoothOptimization.gradient_gaussianSmoothedFun_eq_smul_integral`, `NonsmoothOptimization.gradient_gaussianSmoothedFun_eq_twoPoint`, `NonsmoothOptimization.lipschitzWith_gradient_gaussianSmoothedFun`, `NonsmoothOptimization.norm_gradient_gaussianSmoothedFun_le`, `NonsmoothOptimization.contDiff_gaussianSmoothedFun`.
- `NonsmoothOptimization.integral_norm_gaussianOnePointEst_sq_le`, `NonsmoothOptimization.integral_norm_gaussianTwoPointEst_sq_le`, `NonsmoothOptimization.integral_bivariate_onePointEst_eq_gradient_gaussianSmoothedFun`, `NonsmoothOptimization.integral_norm_bivariate_onePointEst_sq_le`.
- `NonsmoothOptimization.contDiff_gaussianSmoothedFun_one_norm`, `NonsmoothOptimization.gradient_gaussianSmoothedFun_one_norm_zero`, `NonsmoothOptimization.gaussianSmoothedFun_one_norm_zero_pos`, `NonsmoothOptimization.gaussianSmoothedFun_norm_witness`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Spokoiny 2017](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*; [Balasubramanian & Ghadimi 2022](https://arxiv.org/abs/1809.06474), *Zeroth-Order Nonconvex Stochastic Optimization: Handling Constraints, High Dimensionality, and Saddle Points*


### Projected Gradient Mapping and Generalized Goldstein Stationarity

`PaperLib.Optimization.NonsmoothOptimization.GeneralizedGoldstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/GeneralizedGoldstein.lean) · 27 public theorems · 3 definitions · 409 lines

Flags: 2 formalization caveats

This module develops the projected gradient mapping and generalized Goldstein stationarity for constrained nonsmooth optimization on a complete real inner product space `H`. Given a feasible set `Θ ⊆ H`, a base point `x : H`, a subgradient or search direction `g : H`, and a step size `η : ℝ`, the projected gradient mapping is $$ G_{Θ, η}(x, g) = η^{-1} \bigl(x - \mathrm{proj}_Θ(x - η g)\bigr), $$ where the metric projection is `Optimization.metricProj`. For a function `f : H → ℝ` and smoothing radius `ρ : ℝ`, the generalized Goldstein residual at `x` is the infimum of `‖G_{Θ, η}(x, g)‖` over the Goldstein `ρ`-subdifferential `goldsteinSubdiff f ρ x`, and `x` is `(ε, ρ, η)`-generalized Goldstein stationary if `η > 0`, `x ∈ Θ`, and some `g ∈ goldsteinSubdiff f ρ x` satisfies `‖G_{Θ, η}(x, g)‖ ≤ ε`.

**Main definitions**

- `NonsmoothOptimization.gradientMapping`: the projected gradient mapping `η⁻¹ • (x - Optimization.metricProj Θ (x - η • g))`.
- `NonsmoothOptimization.generalizedGoldsteinResidual`: the infimum of `‖gradientMapping Θ x g η‖` over `g ∈ goldsteinSubdiff f ρ x`.
- `NonsmoothOptimization.IsGeneralizedGoldsteinStationary`: constrained `(ε, ρ, η)`-generalized Goldstein stationarity (requiring `0 < η`).

**Main results**

- `NonsmoothOptimization.norm_gradientMapping_le_norm`, `NonsmoothOptimization.norm_gradientMapping_sub_le`: non-expansiveness bounds in the direction.
- `NonsmoothOptimization.norm_gradientMapping_antitone_step`: monotonicity of the gradient mapping norm as a function of the step size `η > 0` on closed convex sets.
- `NonsmoothOptimization.norm_gradientMapping_sq_le_inner`: variational descent inequality `‖G_{Θ, η}(x, g)‖^2 ≤ ⟪g, G_{Θ, η}(x, g)⟫_ℝ`.
- `NonsmoothOptimization.isGeneralizedGoldsteinStationary_univ_iff`: equivalence with unconstrained approximate Goldstein stationarity when `Θ = Set.univ` and `0 < η`.
- `NonsmoothOptimization.IsApproxGoldsteinStationary.isGeneralizedGoldsteinStationary`: unconstrained Goldstein stationarity implies constrained generalized Goldstein stationarity.
- Concrete positive and negative witnesses on one-dimensional constrained linear objectives, and rejection of nonpositive step sizes (`not_isGeneralizedGoldsteinStationary_of_nonpos`).

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Goldstein 1977](https://doi.org/10.1007/bf01584320), *Optimization of Lipschitz continuous functions*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Burke, Lewis & Overton 2005](https://doi.org/10.1137/030601296), *A Robust Gradient Sampling Algorithm for Nonsmooth, Nonconvex Optimization*


### Generalized Goldstein Subdifferentials, Concave Deviation, and Deterministic Bisection

`PaperLib.Optimization.NonsmoothOptimization.GoldsteinCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/GoldsteinCalculus.lean) · 34 public theorems · 14 definitions · 1,312 lines

Flags: 2 formalization caveats

Generalized Goldstein `δ`-subdifferentials for arbitrary subdifferential operators, right directional derivative calculus for pointwise maxima, one-dimensional concave deviation and the multivariate nonconvexity modulus `Λ_h(δ)`, minimum-norm segment projection, and Kong--Lewis deterministic bisection search for approximate minimal-norm Goldstein subgradients.

**Main declarations**

- `NonsmoothOptimization.genGoldsteinSubdiff`: Goldstein `δ`-subdifferential relative to a general subdifferential operator `subdiff : (E → ℝ) → E → Set E`.
- `NonsmoothOptimization.IsGenApproxGoldsteinStationary`: `(δ, ε)`-Goldstein stationarity with respect to `subdiff`, with bridge `IsGenApproxGoldsteinStationary.to_isApproxGoldsteinStationary` to Clarke-Goldstein stationarity.
- `VariationalAnalysis.HasRightDirDerivAt.max_sub_const`: right directional derivative piecewise rule for `z ↦ max (f z - c) (g z)`, Lipschitz bound, and calculus helpers.
- `NonsmoothOptimization.concaveDeviation`, `NonsmoothOptimization.nonconvexityModulus`, `NonsmoothOptimization.HasFiniteNonconvexityModulus`: one-dimensional concave deviation and nonconvexity modulus with subadditivity `nonconvexityModulus_max_sub_const_le`.
- `NonsmoothOptimization.minNormSegment`: exact minimum-norm projection onto a line segment in a real inner product space with inverse-squared-norm growth `inv_norm_minNormSegment_sq_ge`.
- `NonsmoothOptimization.BisecSearchResult`, `NonsmoothOptimization.bisecLineSearch`, `NonsmoothOptimization.bisecSearch`: Kong--Lewis one-dimensional search and deterministic minimum-norm Goldstein subgradient subroutine with oracle complexity bound `bisecSearch_spec`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Goldstein 1977](https://doi.org/10.1007/bf01584320), *Optimization of Lipschitz continuous functions*; [Burke, Lewis & Overton 2005](https://doi.org/10.1137/030601296), *A Robust Gradient Sampling Algorithm for Nonsmooth, Nonconvex Optimization*; [Burke, Curtis, Lewis et al. 2020](https://arxiv.org/abs/1804.11003), *Gradient Sampling Methods for Nonsmooth Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Randomized Goldstein Minimum-Norm Search: Definitions and Invariants

`PaperLib.Optimization.NonsmoothOptimization.GoldsteinRandSearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/GoldsteinRandSearch.lean) · 39 public theorems · 10 definitions · 1,134 lines

Measure-theoretic formulation, perturbation radius maps, recursive single-epoch execution, Borel measurability, measure-preserving prefix projections, and pointwise and almost-sure trajectory invariants for randomized minimum-norm Goldstein subgradient search on finite-dimensional real inner product spaces.

**Main definitions**

- `PaperLib.Optimization.NonsmoothOptimization.minNormSegmentWeight`: convex-combination weight of the second endpoint in `NonsmoothOptimization.minNormSegment`.
- `PaperLib.Optimization.NonsmoothOptimization.RandSearchResult`: finite convex-combination certificate `(dir, evals, numPts, pts, weights, subgrads)`.
- `PaperLib.Optimization.NonsmoothOptimization.randSearchStepMeasure` and `PaperLib.Optimization.NonsmoothOptimization.randSearchEpochMeasure`: single-step product measure `(uniformBallMeasure (0 : E) 1).prod (uniformMeasure 0 1)` and `t`-step epoch space `(uniformBallMeasure z δ).prod (Measure.pi fun _ : Fin t ↦ randSearchStepMeasure)`.
- `PaperLib.Optimization.NonsmoothOptimization.randSearchRadius` and `PaperLib.Optimization.NonsmoothOptimization.randSearchDescentConst`: canonical perturbation radius `(1 / 2) * ‖ζ‖ * √(1 - (1 - ‖ζ‖ ^ 2 / (128 * M ^ 2)) ^ 2)` and descent factor `1 / 4`.
- `PaperLib.Optimization.NonsmoothOptimization.randSearchEpochGo` and `PaperLib.Optimization.NonsmoothOptimization.randSearchEpoch`: general recursive search parametrized by perturbation radius map `radius : E → ℝ` and descent constant `c : ℝ` over `t` ray-update steps (`≤ t + 1` evaluations), with canonical specializations `randSearchEpochGoStd` and `randSearchEpochStd`.

**Main results**

- `PaperLib.Optimization.NonsmoothOptimization.measurable_normalize` and `PaperLib.Optimization.NonsmoothOptimization.measurable_gradient`: Borel measurability of vector normalization and Fréchet gradients.
- `PaperLib.Optimization.NonsmoothOptimization.measurable_minNormSegmentWeight`, `PaperLib.Optimization.NonsmoothOptimization.measurable_minNormSegment`, and `PaperLib.Optimization.NonsmoothOptimization.measurable_randSearchEpochGo_dir`: Borel measurability of segment projections and recursive search directions.
- `PaperLib.Optimization.NonsmoothOptimization.randSearchEpochGo_invariants_pointwise`: closed-ball containment, convex-combination certificates in `genGoldsteinSubdiff`, norm bounds, and evaluation-count bounds under `0 ≤ δ` and `Icc 0 1` ray parameters.
- `PaperLib.Optimization.NonsmoothOptimization.ae_randSearchEpochGo_eq_gradient` and `PaperLib.Optimization.NonsmoothOptimization.randSearchEpoch_invariants_ae`: almost-sure agreement with `gradient h` and almost-sure trajectory invariants under standard Lean axioms.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Goldstein 1977](https://doi.org/10.1007/bf01584320), *Optimization of Lipschitz continuous functions*; [Burke, Lewis & Overton 2005](https://doi.org/10.1137/030601296), *A Robust Gradient Sampling Algorithm for Nonsmooth, Nonconvex Optimization*; [Kiwiel 2007](https://doi.org/10.1137/050639673), *Convergence of the Gradient Sampling Algorithm for Nonsmooth Nonconvex Optimization*


### Centered One-Point Ball Smoothing, Goldstein Subdifferential Calculus, and Fritz–John Optimality

`PaperLib.Optimization.NonsmoothOptimization.GoldsteinSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/GoldsteinSmoothing.lean) · 32 public theorems · 1 definitions · 595 lines

Flags: 1 formalization caveat

Centered one-point spherical gradient estimator, local Lipschitz smoothing regularity, second-moment bounds, Goldstein's smoothed-gradient membership theorem, structural and sum/max calculus for the Goldstein subdifferential, and nonsmooth Fritz–John optimality conditions on finite-dimensional real inner product spaces.

**Main declarations (`namespace NonsmoothOptimization`)**

- **Centered one-point spherical estimator**: `onePointEstimator`, `onePointEstimator_def`, `onePointEstimator_zero_radius`, `onePointEstimator_zero_dir`, `onePointEstimator_const`, `onePointEstimator_neg_dir`, `onePointEstimator_neg_fun`, `onePointEstimator_smul_fun`, `onePointEstimator_add_fun`, `continuous_onePointEstimator`, `integrable_onePointEstimator`, `integral_sphere_coe_eq_zero`, `integral_onePointEstimator_eq_twoPointEstimator`, `integral_onePointEstimator_eq_grad_ballSmoothedFun` (named distinctly from `VectorBallSmoothing.integral_onePointEstimator_eq_integral_twoPointEstimator` and `DualNormMoments.integral_onePointEstimator_eq_gradient_ballSmoothedFun` on the uncentered integrand to prevent cross-module name collisions).
- **Local smoothing regularity**: `ballSmoothedFun_eq_of_eqOn_closedBall`, `ballSmoothedFun_eventuallyEq_of_eqOn_closedBall`, `hasGradientAt_ballSmoothedFun_iff_of_eqOn_closedBall`, `hasGradientAt_ballSmoothedFun_of_lipschitzOnWith`, `gradient_ballSmoothedFun_of_lipschitzOnWith`, `contDiffAt_ballSmoothedFun_of_lipschitzOnWith`.
- **Pointwise & second-moment bounds**: `norm_onePointEstimator_le_of_lipschitzOnWith`, `memLp_two_onePointEstimator`, `integral_norm_onePointEstimator_sq_le`, `integral_norm_onePointEstimator_sub_grad_sq_eq`, `integral_norm_onePointEstimator_sub_grad_sq_le`.
- **Goldstein's theorem**: `clarkeGradSet_eq_clarkeGradSubdiff`, `isLocallyLipschitzWithAt_of_lipschitzOnWith_closedBall`, `norm_le_of_mem_clarkeGradSet`, `gradient_mem_clarkeGradSet_of_hasGradientAt`, `gradient_mem_clarkeGradSet_of_differentiableAt`, `clarkeGradSet_congr_of_eventuallyEq`, `gradient_ballSmoothedFun_mem_goldsteinSubdiff`, `gradient_ballSmoothedFun_mem_goldsteinSubdiff_of_lipschitzWith`.
- **Goldstein subdifferential calculus**: `isClosed_goldsteinSubdiff`, `convex_goldsteinSubdiff`, `clarkeGradSet_subset_goldsteinSubdiff`, `nonempty_goldsteinSubdiff_of_lipschitzOnWith`, `norm_le_of_mem_goldsteinSubdiff`, `isCompact_goldsteinSubdiff`, `mem_goldsteinSubdiff_of_tendsto`, `goldsteinSubdiff_add_subset`, `goldsteinSubdiff_smul`, `goldsteinSubdiff_sub_const`.
- **Fritz–John optimality conditions**: `clarkeDirDeriv_finset_sup'_le`, `clarkeGradSet_finset_sup'_subset`, `goldsteinSubdiff_finset_sup'_subset`, `mem_convexHull_biUnion_iff`, `exists_fritzJohn_multipliers_of_zero_mem_goldsteinSubdiff_add_normalCone`, `exists_fritzJohn_multipliers_of_zero_mem_goldsteinSubdiff_sup_add_normalCone`, `exists_fritzJohn_multipliers_of_isLocalMinOn`, `exists_fritzJohn_multipliers_clarke_of_isLocalMinOn`.
- **Witnesses**: `ballSmoothedFun_one_abs_zero`, `gradient_ballSmoothedFun_one_abs_zero`, `goldsteinSubdiff_one_abs_zero`, `exists_onePointEstimator_secondMoment_eq_sq_dim`, `exists_constrained_fritzJohn_witness_fin2`, `exists_not_bddAbove_norm_onePointEstimator_sqrt`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Flaxman, Kalai & McMahan 2004](https://arxiv.org/abs/cs/0408007), *Online convex optimization in the bandit setting: gradient descent without a gradient*; [Shamir 2015](https://arxiv.org/abs/1507.08752), *An Optimal Algorithm for Bandit and Zero-Order Convex Optimization with Two-Point Feedback*; [Goldstein 1977](https://doi.org/10.1007/bf01584320), *Optimization of Lipschitz continuous functions*; [Clarke 1975](https://doi.org/10.1090/s0002-9947-1975-0367131-6), *Generalized Gradients and Applications*


### Quasi-Subdifferentials, Hölder Growth, and Kiwiel–Hu Subgradient Bounds

`PaperLib.Optimization.NonsmoothOptimization.QuasiSubgradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/QuasiSubgradient.lean) · 33 public theorems · 3 definitions · 510 lines

Foundational theory for nonsmooth quasiconvex optimization on real inner product and metric spaces:

1. **Strict-sublevel characterization of quasiconvexity** (`Convex.quasiconvexOn_iff_convex_lt`, `Convex.quasiconvexOn_univ_iff_convex_lt`): equivalence between Mathlib's non-strict sublevel convexity `QuasiconvexOn ℝ s f` and convexity of all strict sublevels `{x ∈ s | f x < r}`.
2. **Greenberg–Pierskalla / Plastria quasi-subdifferential** (`Optimization.quasiSubdiff`): `{g | ∀ w', f w' < f w → ⟪g, w' - w⟫_ℝ ≤ 0}`, together with cone closure, convexity, and closedness.
3. **Optimal value helpers and upper Hölder growth condition** (`Optimization.HasHolderGrowth`): the upper Hölder bound `f w - sInf (f '' Ω) ≤ L * dist(w, Optimization.argminOn Ω f)^p` (`p, L > 0`, `(Optimization.argminOn Ω f).Nonempty`), together with strict-sublevel ball inclusions.
4. **Kiwiel (2001) Lemma 6 and Hu–Yu–Li (2016) Lemma 2.4** (`Optimization.inner_sub_div_norm_ge_of_closedBall_subset_sublevel`, `Optimization.inner_sub_div_norm_ge_of_ball_subset_sublevel`, `Optimization.IsUnitNoisyQuasiSubgrad`, `Optimization.ae_inner_sub_ge_of_hasHolderGrowth`, `Optimization.le_condExp_inner_sub_of_hasHolderGrowth`): deterministic and stochastic lower bounds on `⟪g / ‖g‖, w - w^*⟫` from sublevel ball inclusions and upper Hölder growth.
5. **Radial power examples** (`c * ‖w‖ ^ p`), establishing quasiconvexity, upper Hölder growth, and radial quasi-subgradients.

**Main declarations**

- `Convex.quasiconvexOn_iff_convex_lt`, `Convex.quasiconvexOn_univ_iff_convex_lt`
- `Optimization.quasiSubdiff`, `Optimization.quasiSubdiff_def`, `Optimization.mem_quasiSubdiff_iff`, `Optimization.zero_mem_quasiSubdiff`, `Optimization.smul_mem_quasiSubdiff`, `Optimization.convex_quasiSubdiff`, `Optimization.isClosed_quasiSubdiff`
- `Optimization.isMinOn_of_mem_argminOn`, `Optimization.eq_of_mem_argminOn`, `Optimization.bddBelow_image_of_nonempty_argminOn`, `Optimization.sInf_image_eq_of_mem_argminOn`, `Optimization.sInf_image_le_of_mem`
- `Optimization.HasHolderGrowth`, `Optimization.hasHolderGrowth_def`, `Optimization.hasHolderGrowth_iff`, `Optimization.HasHolderGrowth.nonempty_argminOn`, `Optimization.HasHolderGrowth.pos_exp`, `Optimization.HasHolderGrowth.pos_const`, `Optimization.HasHolderGrowth.sub_sInf_le`, `Optimization.HasHolderGrowth.sub_sInf_le_dist`, `Optimization.HasHolderGrowth.closedBall_subset_strictSublevel`, `Optimization.HasHolderGrowth.ball_subset_strictSublevel`
- `Optimization.inner_sub_div_norm_ge_of_closedBall_subset_sublevel`, `Optimization.inner_sub_div_norm_ge_of_ball_subset_sublevel`, `Optimization.inner_sub_ge_of_mem_quasiSubdiff_of_hasHolderGrowth`
- `Optimization.IsUnitNoisyQuasiSubgrad`, `Optimization.isUnitNoisyQuasiSubgrad_def`, `Optimization.isUnitNoisyQuasiSubgrad_iff`, `Optimization.isUnitNoisyQuasiSubgrad_iff_ae_mem_quasiSubdiff`, `Optimization.ae_inner_sub_ge_of_hasHolderGrowth`, `Optimization.le_condExp_inner_sub_of_hasHolderGrowth`
- `Optimization.quasiconvexOn_const_mul_norm_rpow`, `Optimization.hasHolderGrowth_const_mul_norm_rpow`, `Optimization.inv_norm_smul_mem_quasiSubdiff_norm_rpow`

**Sources**: [Giannessi, Maugeri & Pardalos 2004](https://doi.org/10.1007/b101835), *Equilibrium Problems: Nonsmooth Optimization and Variational Inequality Models*; [Kiwiel 2001](https://doi.org/10.1007/pl00011414), *Convergence and efficiency of subgradient methods for quasiconvex minimization*; [Martínez-Legaz 1988](https://doi.org/10.1007/978-3-0348-9297-1_14), *On lower subdifferentiable functions*; [Daniilidis & Hadjisavvas 1999](https://doi.org/10.1006/jmaa.1999.6437), *On the Subdifferentials of Quasiconvex and Pseudoconvex Functions and Cyclic Monotonicity*


### Multi-Epoch Probability Boosting for `RandSearch`

`PaperLib.Optimization.NonsmoothOptimization.RandSearchBoosting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/RandSearchBoosting.lean) · 9 public theorems · 3 definitions · 591 lines

Formalizes independent multi-epoch probability boosting for Davis, Drusvyatskiy, Lee, Padmanabhan, and Ye (NeurIPS 2022, Corollary 5) on top of `PaperLib.Optimization.NonsmoothOptimization.GoldsteinRandSearch` and `PaperLib.Optimization.NonsmoothOptimization.RandSearchPotential` under standard Lean axioms. Private non-vacuity checks also verify the single- and multi-epoch guarantees on `h(x) = |x|` and `h(x) = x` on `ℝ` with `clarkeGradSet`.

**Main definitions**

- `PaperLib.Optimization.NonsmoothOptimization.randSearchMultiEpochMeasure`: product probability measure `Measure.pi (fun _ : Fin R ↦ randSearchEpochMeasure z δ t)` for `R` independent epochs of `t` ray-update steps (`≤ t + 1` evaluations per epoch).
- `PaperLib.Optimization.NonsmoothOptimization.selectSuccessfulEpoch`: first-success epoch selector returning the first certificate satisfying `‖r.dir‖ ≤ ε ∨ δ * ‖r.dir‖ / 4 ≤ h z - h (z - δ • ((‖r.dir‖)⁻¹ • r.dir))` while accumulating evaluation counts across executed epochs.
- `PaperLib.Optimization.NonsmoothOptimization.randSearchMultiEpoch`: executes `R` epochs of `randSearchEpoch` with perturbation radius `randSearchRadius M` and descent factor `1 / 4`, applying `selectSuccessfulEpoch`.

**Main results**

- `PaperLib.Optimization.NonsmoothOptimization.randSearchMultiEpochMeasure_def` and `PaperLib.Optimization.NonsmoothOptimization.isProbabilityMeasure_randSearchMultiEpochMeasure`: definitional unfolding and probability-measure instance for `randSearchMultiEpochMeasure`.
- `PaperLib.Optimization.NonsmoothOptimization.selectSuccessfulEpoch_nil`, `PaperLib.Optimization.NonsmoothOptimization.selectSuccessfulEpoch_singleton`, `PaperLib.Optimization.NonsmoothOptimization.selectSuccessfulEpoch_cons_cons`, and `PaperLib.Optimization.NonsmoothOptimization.selectSuccessfulEpoch_spec`: base/recursive unfolding identities and correctness plus evaluation-budget bound for `selectSuccessfulEpoch`.
- `PaperLib.Optimization.NonsmoothOptimization.randSearchMultiEpoch_def`: definitional unfolding of `randSearchMultiEpoch`.
- `PaperLib.Optimization.NonsmoothOptimization.rpow_two_log_one_div_le`: tail inequality `(1 / 2) ^ ⌈2 * Real.log (1 / τ)⌉ ≤ τ` for `0 < τ ≤ 1`.
- `PaperLib.Optimization.NonsmoothOptimization.randSearchMultiEpoch_spec`: taking `K = ⌈64 * M ^ 2 / ε ^ 2⌉` (`1 ≤ K`) evaluations per epoch (`K - 1` ray steps) and `R = ⌈2 * Real.log (1 / τ)⌉` for `τ ∈ (0, 1)` produces an `IsRandSearchCert` certificate within total evaluation budget `K * R` with probability at least `1 - τ`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Burke, Lewis & Overton 2005](https://doi.org/10.1137/030601296), *A Robust Gradient Sampling Algorithm for Nonsmooth, Nonconvex Optimization*; [Burke, Curtis, Lewis et al. 2020](https://arxiv.org/abs/1804.11003), *Gradient Sampling Methods for Nonsmooth Optimization*; [Goldstein 1977](https://doi.org/10.1007/bf01584320), *Optimization of Lipschitz continuous functions*


### Potential Decay and Single-Epoch Markov Bound for `RandSearch`

`PaperLib.Optimization.NonsmoothOptimization.RandSearchPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/RandSearchPotential.lean) · 4 public theorems · 1 definitions · 805 lines

Proves the expected squared-norm potential decay and single-epoch Markov probability bound for Davis, Drusvyatskiy, Lee, Padmanabhan, and Ye (NeurIPS 2022, Algorithm 2 and Corollary 5) on top of `PaperLib.Optimization.NonsmoothOptimization.GoldsteinRandSearch` under standard Lean axioms:

1. **Expected squared norm decay (`randSearchEpoch_potential_decay`)**: using `integral_inner_randSearchRay_le` and Jensen's inequality for `x ↦ x ^ 2`, the expected active squared norm potential satisfies `∫ V_t ≤ 16 * M ^ 2 / (t + 1)`.
2. **Single-epoch Markov bound (`randSearchEpoch_failSet_spec`, `randSearchEpoch_spec`)**: with evaluation budget `K = ⌈64 * M ^ 2 / ε ^ 2⌉` (`1 ≤ K`) executed via `K - 1` ray steps on `randSearchEpochMeasure z δ (K - 1)` (`1 + (K - 1) = K` evaluations), with probability at least `1 / 2` (via an explicit measurable failure set of measure at most `1 / 2`), the output belongs to `genGoldsteinSubdiff subdiff h δ z` (with explicit convex-combination witness) and satisfies `‖ζ‖ ≤ ε ∨ δ * ‖ζ‖ / 4 ≤ h z - h (z - δ • (‖ζ‖⁻¹ • ζ))`.

**Public declarations** (extracted from source; the module docstring lists none)

`randSearchEpoch_potential_decay`, `IsRandSearchCert`, `isRandSearchCert_iff`, `randSearchEpoch_failSet_spec`, `randSearchEpoch_spec`

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Goldstein 1977](https://doi.org/10.1007/bf01584320), *Optimization of Lipschitz continuous functions*; [Burke, Lewis & Overton 2005](https://doi.org/10.1137/030601296), *A Robust Gradient Sampling Algorithm for Nonsmooth, Nonconvex Optimization*; [Kiwiel 2007](https://doi.org/10.1137/050639673), *Convergence of the Gradient Sampling Algorithm for Nonsmooth Nonconvex Optimization*


### Random Scaling Taylor Identities for Nonsmooth Optimization

`PaperLib.Optimization.NonsmoothOptimization.RandomScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/RandomScaling.lean) · 22 public theorems · 2 definitions · 661 lines

Line-segment fundamental theorem of calculus representations and randomized path-integration identities on real inner product and Hilbert spaces:

1. **Line-segment gradient predicate (`NonsmoothOptimization.IsLineIntegralGradient`)**: `t ↦ ⟪g (a + t • (b - a)), b - a⟫_ℝ` is interval-integrable on `0..1` and `f b - f a = ∫ t in (0 : ℝ)..1, ⟪g (a + t • (b - a)), b - a⟫_ℝ` for all `a, b : E`, established from Fréchet derivatives (`lineSegment_ftc_of_hasFDerivAt`), gradients (`lineSegment_ftc_of_hasGradientAt`, `lineSegment_ftc_of_hasGradientAt_of_continuousOn`), and continuous real derivatives (`isLineIntegralGradient_real_of_hasDerivAt_of_continuous`).
2. **Exponential-measure interval restriction**: `integrableOn_Ioc_of_integrable_expMeasure` and `intervalIntegrable_of_integrable_expMeasure` deduce local Lebesgue integrability on `[0, s]` from global integrability against `ProbabilityTheory.expMeasure lam` (`0 < lam`).
3. **Exponential random scaling Taylor identity** (Zhang–Cutkosky, 2024): for `0 < lam`, if `f (x + s • Δ) - f x = ∫ t in (0 : ℝ)..1, ⟪g (x + t • (s • Δ)), s • Δ⟫_ℝ` for `s ≥ 0` and `s ↦ ⟪g (x + s • Δ), Δ⟫_ℝ` is `expMeasure lam`-integrable, then `s ↦ f (x + s • Δ) - f x` is `expMeasure lam`-integrable (`integrable_sub_expMeasure`) and `∫ s, (f (x + s • Δ) - f x) ∂(expMeasure lam) =` `lam⁻¹ * ∫ s, ⟪g (x + s • Δ), Δ⟫_ℝ ∂(expMeasure lam)` (`integral_sub_expMeasure_eq`).
4. **Uniform line-segment identity** (Cutkosky–Mehta–Orabona, 2023): on a real Hilbert space `E`, `f (x + Δ) - f x = ⟪∫ s, g (x + s • Δ) ∂(TauCeti.Probability.uniformMeasure 0 1), Δ⟫_ℝ` (`integral_lineSegment_uniformMeasure_eq`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsLineIntegralGradient`, `isLineIntegralGradient_def`, `isLineIntegralGradient_iff`, `IsLineIntegralGradient.intervalIntegrable`, `IsLineIntegralGradient.apply`, `IsLineIntegralGradient.ray_apply`, `lineSegment_ftc_of_hasFDerivAt`, `lineSegment_ftc_of_hasGradientAt_of_continuousOn`, `lineSegment_ftc_of_hasGradientAt`, `isLineIntegralGradient_of_hasGradientAt_of_continuous`, `isLineIntegralGradient_real_of_hasDerivAt_of_continuous`, `aestronglyMeasurable_Ioi_of_integrable_expMeasure`, `integrableOn_Ioc_of_integrable_expMeasure`, `intervalIntegrable_of_integrable_expMeasure`, `integrable_sub_expMeasure`, `integral_sub_expMeasure_eq`, `IsLineIntegralGradient.integrable_sub_expMeasure`, `IsLineIntegralGradient.integral_sub_expMeasure_eq`, `integral_lineSegment_uniformMeasure_eq`, `IsLineIntegralGradient.integral_lineSegment_uniformMeasure_eq`, `integral_lineSegment_uniformMeasure_eq_of_continuous`, `exists_randomScaling_quadratic_witness`, `exists_randomScaling_exp_counterexample`

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Randomized Ball Smoothing, Two-Point Estimators, and Robinson–Atenas Transport

`PaperLib.Optimization.NonsmoothOptimization.RandomizedSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/RandomizedSmoothing.lean) · 32 public theorems · 3 definitions · 1,129 lines

Flags: 1 formalization caveat

Analytic infrastructure for zeroth-order nonsmooth optimization:

1. **Robinson–Atenas transport** on any real Hilbert space `H`: every approximate `ν`-subgradient `G ∈ ∂_ν g(x)` of an l.s.c. convex `g : H → ℝ` transports, for any `r > 0`, to a unique exact subgradient `G - r⁻¹ • v ∈ ∂g(x + r • v)` with `‖v‖ ≤ √ν`, yielding weakly convex/concave approximate-subgradient transport bounds.
2. **Randomized ball smoothing & two-point gradient estimator** on any finite-dimensional real inner product space `E`: `ballSmoothedFun ε g` preserves Lipschitz constants and weak convexity/concavity, approximates `g` within `ε * M`, and in every dimension `m ≥ 1` has `(√m * M / ε)`-Lipschitz Fréchet gradient `𝔼_{u ~ Unif(S(0, 1))} [twoPointEstimator g ε x u]` with second moment `≤ 9 * m * M ^ 2 ≤ 16 * √(2 * π) * m * M ^ 2`.
3. **One-dimensional sphere-smoothing counterexample**: `sphereSmoothedFun 1 |·|` equals `x ↦ (|x + 1| + |x - 1|) / 2` and is not differentiable at `x = 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`mem_subdifferential_add_half_norm_sq_iff`, `mem_subdifferential_half_norm_sq_sub_iff`, `robinson_atenas_transport`, `approx_subgradient_transport_weaklyConvex`, `approx_subgradient_transport_weaklyConcave`, `ballSmoothedFun`, `ballSmoothedFun_def`, `sphereSmoothedFun`, `sphereSmoothedFun_def`, `twoPointEstimator`, `twoPointEstimator_def`, `ballSmoothedFun_zero_radius`, `ballSmoothedFun_const`, `ballSmoothedFun_neg`, `twoPointEstimator_neg_dir`, `twoPointEstimator_neg_fun`, `ballSmoothedFun_affine`, `abs_ballSmoothedFun_sub_le`, `lipschitzWith_ballSmoothedFun`, `convexOn_ballSmoothedFun_add_half_norm_sq`, `convexOn_half_norm_sq_sub_ballSmoothedFun`, `add_smul_mem_epsSubdifferential_of_hasGradientAt_ballSmoothedFun`, `smul_sub_mem_epsSubdifferential_of_hasGradientAt_ballSmoothedFun`, `approx_subgradient_transport_ballSmoothedFun_weaklyConvex`, `approx_subgradient_transport_ballSmoothedFun_weaklyConcave`, `integrable_twoPointEstimator`, `integrable_norm_twoPointEstimator_sq`, `lipschitzWith_integral_twoPointEstimator`, `hasGradientAt_ballSmoothedFun`, `gradient_ballSmoothedFun`, `integral_norm_twoPointEstimator_sq_le`, `integral_norm_twoPointEstimator_sq_le_sixteen_sqrt_two_pi`, `sphereSmoothedFun_one_abs_eq`, `not_differentiableAt_sphereSmoothedFun_one_abs_one`, `exists_ballSmoothedFun_hasGradientAt_witness`

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Duchi, Bartlett & Wainwright 2012](https://doi.org/10.1109/cdc.2012.6426698), *Randomized smoothing for (parallel) stochastic optimization*; [Flaxman, Kalai & McMahan 2004](https://arxiv.org/abs/cs/0408007), *Online convex optimization in the bandit setting: gradient descent without a gradient*; [Shamir 2015](https://arxiv.org/abs/1507.08752), *An Optimal Algorithm for Bandit and Zero-Order Convex Optimization with Two-Point Feedback*; [Brøndsted & Rockafellar 1965](https://doi.org/10.1090/s0002-9939-1965-0178103-8), *On the subdifferentiability of convex functions*; [Kiwiel 2006](https://doi.org/10.1137/040603929), *A Proximal Bundle Method with Approximate Subgradient Linearizations*


### Ray Differentiability, Lipschitz Ray FTC, and Perturbed Ball Sampling

`PaperLib.Optimization.NonsmoothOptimization.RayDifferentiability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/RayDifferentiability.lean) · 18 public theorems · 1 definitions · 577 lines

Analytical infrastructure for directional ray sampling along randomized unit directions on finite-dimensional real inner product spaces:

1. **Ray sampling and Lipschitz gradient bounds**: `raySample z dir δ t = z - (t * δ) • dir` parametrizes `[z, z - δ • dir]`; gradients of locally `M`-Lipschitz maps have norm `≤ M`.
2. **Lipschitz ray FTC**: if `h : E → ℝ` is `M`-Lipschitz on `closedBall z δ` (`δ > 0`) and `Gh` agrees a.e. along `raySample z v δ` (`‖v‖ ≤ 1`) with a Fréchet gradient of `h`, then `t ↦ ⟪Gh (raySample z v δ t), v⟫` integrates to `(h z - h (z - δ • v)) / δ` on `uniformMeasure 0 1`.
3. **Perturbed ball direction AC and null avoidance**: pushing `uniformBallMeasure ζ r` forward by `TauCeti.sphereDirection e` is absolutely continuous w.r.t. `volume.toSphere` (and `uniformSphereMeasure E`), so perturbed rays avoid any volume-null set almost surely.
4. **Randomized search ray descent inequality**: for `y ∈ closedBall ζ r` with `r < ‖ζ‖ * √(1 - (1 - ‖ζ‖ ^ 2 / (128 * M ^ 2)) ^ 2)`, `‖y‖⁻¹ • y` deviates from `‖ζ‖⁻¹ • ζ` by `< ‖ζ‖ / (8 * M)`, giving integrability and the integral bound `≤ (1 / 2) * ‖ζ‖ ^ 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`raySample`, `raySample_def`, `raySample_apply`, `continuous_raySample`, `raySample_mem_closedBall`, `raySample_mem_ball`, `norm_gradient_le_of_lipschitzOnWith`, `integrable_ray_inner_gradient`, `ray_integral_inner_gradient_eq_sub`, `map_sphereDirection_uniformBallMeasure_absolutelyContinuous`, `map_sphereDirection_uniformBallMeasure_absolutelyContinuous_uniformSphereMeasure`, `ae_raySample_not_mem_of_volume_null`, `ae_raySample_prod_not_mem_of_volume_null`, `ae_raySample_normalize_not_mem_of_volume_null`, `ae_raySample_normalize_prod_not_mem_of_volume_null`, `randSearchDirError_lt`, `integrable_inner_randSearchRay`, `integral_inner_randSearchRay_le`, `abs_randSearchRay_witness`

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Burke, Lewis & Overton 2005](https://doi.org/10.1137/030601296), *A Robust Gradient Sampling Algorithm for Nonsmooth, Nonconvex Optimization*; [Goldstein 1977](https://doi.org/10.1007/bf01584320), *Optimization of Lipschitz continuous functions*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Relaxed Goldstein Stationarity Seminorm and First-Order Stationarity Reductions

`PaperLib.Optimization.NonsmoothOptimization.RelaxedStationarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/RelaxedStationarity.lean) · 27 public theorems · 3 definitions · 675 lines

Flags: 1 formalization caveat

Zhang--Cutkosky--Ahn `(λ, ε)`-relaxed Goldstein stationarity seminorm `regStationarityNorm`, stationarity distributions `IsStationarityDist`, global Lipschitz continuity and measurability under bounded gradients, reductions from relaxed stationarity to first-order gradient-norm stationarity for `L`-Lipschitz gradients and `H`-Lipschitz Hessians, and concrete witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations (`namespace NonsmoothOptimization`)**

- **Stationarity distributions**: `IsStationarityDist`, `isStationarityDist_def`, `isStationarityDist_iff`, `IsStationarityDist.isProbabilityMeasure`, `IsStationarityDist.integrable_id`, `IsStationarityDist.integrable_norm_sq`, `IsStationarityDist.integrable_grad`, `IsStationarityDist.integral_id_eq`, `isStationarityDist_dirac`.
- **Relaxed stationarity seminorm & predicate**: `regStationarityNorm`, `regStationarityNorm_def`, `IsRegStationary`, `isRegStationary_def`, `isRegStationary_iff`.
- **Core bounds & finite convex combinations**: `regStationarityNorm_nonneg`, `regStationarityNorm_le_of_isStationarityDist`, `regStationarityNorm_mono_lam`, `IsRegStationary.mono`, `regStationarityNorm_le_norm_grad`, `regStationarityNorm_le_of_finset_weights`, `regStationarityNorm_le_of_bounded_grad`.
- **Global Lipschitz continuity & measurability**: `abs_regStationarityNorm_sub_le`, `lipschitzWith_regStationarityNorm`, `continuous_regStationarityNorm`, `measurable_regStationarityNorm`, `stronglyMeasurable_regStationarityNorm`.
- **First-order stationarity reductions**: `norm_grad_le_of_isRegStationary_of_hasLipschitzGrad`, `norm_grad_le_of_isRegStationary_of_hasLipschitzHessian`.
- **Witnesses**: `exists_isRegStationary_euclidean2`, `exists_isRegStationary_zero_lam_norm_grad_gt`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Goldstein 1977](https://doi.org/10.1007/bf01584320), *Optimization of Lipschitz continuous functions*; [Burke, Lewis & Overton 2005](https://doi.org/10.1137/030601296), *A Robust Gradient Sampling Algorithm for Nonsmooth, Nonconvex Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Set Smoothness, Hausdorff Lipschitz Set Maps, and Parametric Value Functions

`PaperLib.Optimization.NonsmoothOptimization.SetSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/SetSmoothness.lean) · 73 public theorems · 10 definitions · 1,022 lines

Flags: 2 formalization caveats

Foundational nonsmooth variational analysis for set-valued mappings $Y : E_1 \to \mathrm{Set}\, E_2$ and parametric optimal value functions over normed and inner product spaces:

- **Effective domain & Hausdorff Lipschitz regularity**: `NonsmoothOptimization.setDom`, `NonsmoothOptimization.IsHausdorffLipschitzOn`, `NonsmoothOptimization.IsHausdorffLipschitz` (using `Metric.hausdorffEDist` to guard against the totalized zero default of `Metric.hausdorffDist`), with inf-distance and selection bounds.
- **Set smoothness**: `NonsmoothOptimization.HasQuadSetApproxOn`, `NonsmoothOptimization.IsSetSmoothOn`, `NonsmoothOptimization.IsSetSmooth`, exact Minkowski ball equivalences (`hasQuadSetApproxOn_iff_subset_add_closedBall`, `isSetSmoothOn_iff_subset_add_closedBall`), constant-set and smooth singleton constructions, and positive/negative witnesses on $\mathbb{R}$.
- **Parametric optimal value functions**: `NonsmoothOptimization.pessimisticValue`, `NonsmoothOptimization.optimisticValue`, `NonsmoothOptimization.hyperObjWeakModulus`, negation duality, sum-metric and Euclidean product-metric Lipschitz bounds, and weak convexity/concavity under set smoothness and joint smoothness.
- **Second-order remainder & residual backfilling**: `NonsmoothOptimization.norm_sub_fderiv_apply_le_half_mul_sq`, `NonsmoothOptimization.norm_convex_combo_sub_le_half_mul_sq` (and `WithLp 2 (E₁ × E₂)` forms), and `NonsmoothOptimization.residualBackfillPoint` synchronization identities.

**Public declarations** (extracted from source; the module docstring lists none)

`setDom`, `setDom_def`, `mem_setDom_iff`, `setDom_eq_univ_of_nonempty`, `setDom_const_nonempty`, `setDom_const_empty`, `IsHausdorffLipschitzOn`, `isHausdorffLipschitzOn_iff`, `IsHausdorffLipschitz`, `isHausdorffLipschitz_iff`, `IsHausdorffLipschitzOn.nonneg`, `IsHausdorffLipschitzOn.hausdorffEDist_le`, `IsHausdorffLipschitzOn.hausdorffEDist_ne_top`, `IsHausdorffLipschitzOn.nonempty_of_mem`, `IsHausdorffLipschitzOn.mono`, `IsHausdorffLipschitzOn.mono_set`, `IsHausdorffLipschitzOn.hausdorffDist_le`, `IsHausdorffLipschitzOn.infEDist_le_of_mem`, `IsHausdorffLipschitzOn.infDist_le_of_mem`, `IsHausdorffLipschitzOn.exists_dist_lt_of_mem`, `IsHausdorffLipschitzOn.exists_mem_dist_le_of_mem_isCompact`, `IsHausdorffLipschitzOn.exists_mem_dist_le_of_mem_isClosed`, `isHausdorffLipschitzOn_const`, `isHausdorffLipschitzOn_singleton`, `norm_sub_fderiv_apply_le_half_mul_sq`, `norm_convex_combo_sub_le_half_mul_sq`, `abs_combo_sub_le_half_mul_norm_sq`, `norm_sub_fderiv_prod_le_half_mul_sq`, `norm_convex_combo_prod_sub_le_half_mul_sq`, `abs_combo_sub_prod_le_half_mul_norm_sq_on`, `HasQuadSetApproxOn`, `hasQuadSetApproxOn_iff`, `IsSetSmoothOn`, `isSetSmoothOn_iff`, `IsSetSmooth`, `isSetSmooth_iff`, `isSetSmooth_iff_isSetSmoothOn_univ`, `IsSetSmoothOn.convex_dom`, `IsSetSmoothOn.hasQuadSetApproxOn`, `IsSetSmoothOn.mono` …

**Sources**: [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Vial 1983](https://doi.org/10.1287/moor.8.2.231), *Strong and Weak Convexity of Sets and Functions*


### Spherical Stokes Ball-to-Sphere Gradient Identities for `C¹` Objectives

`PaperLib.Optimization.NonsmoothOptimization.SphericalStokes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/SphericalStokes.lean) · 11 public theorems · 0 definitions · 504 lines

Domain-agnostic Flaxman–Kalai–McMahan (FKM) Stokes ball-to-sphere gradient identities for arbitrary `C¹` functions `f : E → ℝ` with continuous gradient field `g : E → E` on a finite-dimensional real inner product space `E`.

**Main declarations (`namespace NonsmoothOptimization`)**

- `hasFDerivAt_ballSmooth_of_continuous_fderiv`: Fréchet differentiability of `PaperLib.Optimization.ballSmooth` with gradient `PaperLib.Optimization.ballSmoothGrad μ g` for arbitrary `C¹` `f`.
- `continuous_ballSmoothGrad_of_continuous`: continuity of `PaperLib.Optimization.ballSmoothGrad μ g` for continuous `g`.
- `integral_mul_coe_uniformSphereMeasure_eq_div_finrank_ball`: centered FKM Stokes identity relating `∫ u, f u • u ∂uniformSphereMeasure E` to `(dim E)⁻¹ • ∫ v, g v ∂uniformBallMeasure 0 1`.
- `integral_add_smul_uniformSphereMeasure_eq_div_finrank_ball`: shifted and scaled FKM Stokes identity for `f (x + γ • u) • u`, valid for all `γ : ℝ` (including `γ = 0`).
- `integral_zerothOrderOracle_eq_ballSmoothGrad_of_continuous_fderiv`: exact spherical Stokes unbiasedness of `PaperLib.Optimization.zerothOrderOracle μ f x` for arbitrary `C¹` `f`.
- `integral_sub_smul_uniformSphereMeasure_eq_div_finrank_ball`: symmetric two-point FKM Stokes identity for `(f (x + γ • u) - f (x - γ • u)) • u`.
- `integral_comp_sub_smul_uniformSphereMeasure_eq_div_finrank_ball`: composed symmetric two-point FKM Stokes identity under any `C¹` scalar map `ρ : ℝ → ℝ`.
- `integral_add_smul_uniformSphereMeasure_half_norm_sq`, `integral_mul_coe_uniformSphereMeasure_half_norm_sq`, `exists_fkm_half_norm_sq_witness`: closed-form quadratic evaluation and positive non-vacuity witnesses on every nontrivial `E`.
- `exists_spherical_fkm_cube_counterexample`: negative sharpness witness on `ℝ` (`f x = x ^ 3`) showing the sphere-only FKM formula fails (`1 ≠ 3`).

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Flaxman, Kalai & McMahan 2004](https://arxiv.org/abs/cs/0408007), *Online convex optimization in the bandit setting: gradient descent without a gradient*; [Duchi, Bartlett & Wainwright 2012](https://doi.org/10.1109/cdc.2012.6426698), *Randomized smoothing for (parallel) stochastic optimization*; [Shamir 2015](https://arxiv.org/abs/1507.08752), *An Optimal Algorithm for Bandit and Zero-Order Convex Optimization with Two-Point Feedback*


### Quadratic-Modulus Strong Quasiconvexity, Fractional Ratios, and Hilbert Subgradient Bounds

`PaperLib.Optimization.NonsmoothOptimization.StrongQuasiconvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/StrongQuasiconvex.lean) · 48 public theorems · 4 definitions · 836 lines

Polyak–Lara quadratic-modulus strong quasiconvexity on real normed spaces, Lara's radial sphere coercivity and unique-minimizer theorem on `ProperSpace`s, strong quasiconvexity of convex-over-concave fractional ratios, Hilbert-space convex subdifferential quadratic support and finite-dimensional boundedness bounds, and Cobb–Douglas geometric mean concavity with witnesses.

**Main declarations**

- `NonsmoothOptimization`: `IsStronglyQuasiconvexOn`, `isStronglyQuasiconvexOn_def`, `isStronglyQuasiconvexOn_iff`, `IsStronglyQuasiconvex`, `isStronglyQuasiconvex_def`, `isStronglyQuasiconvex_iff`, `isStronglyQuasiconvexOn_zero_iff`, `IsStronglyQuasiconvexOn.convex`, `IsStronglyQuasiconvexOn.mono`, `IsStronglyQuasiconvexOn.quasiconvexOn`, `IsStronglyQuasiconvexOn.mono_set`, `IsStronglyQuasiconvex.isStronglyQuasiconvexOn`, `StrongConvexOn.isStronglyQuasiconvexOn`, `IsStronglyQuasiconvexOn.smul`, `IsStronglyQuasiconvexOn.add_const`, `IsStronglyQuasiconvexOn.midpoint_le`, `IsStronglyQuasiconvexOn.norm_sub_sq_le_of_isMinOn`, `IsStronglyQuasiconvexOn.eq_of_isMinOn`, `IsStronglyQuasiconvexOn.le_max_of_norm_sub_ge`, `IsStronglyQuasiconvexOn.isBounded_sublevel`, `IsStronglyQuasiconvexOn.existsUnique_isMinOn`, `IsStronglyQuasiconvexOn.existsUnique_isMinOn_of_continuousOn`, `quasiconvexOn_div_of_convexOn_concaveOn`, `isStronglyQuasiconvexOn_div_of_strongConvexOn_concaveOn`, `existsUnique_isMinOn_div_of_strongConvexOn_concaveOn`, `cobbDouglasFun`, `cobbDouglasFun_def`, `cobbDouglasFun_zero_left`, `cobbDouglasFun_zero_weights`, `cobbDouglasFun_nonneg`, `cobbDouglasFun_pos`, `concaveOn_cobbDouglasFun`, `continuousOn_cobbDouglasFun`, `fractionalRatioWitness`, `isStronglyQuasiconvexOn_fractionalRatioWitness`, `not_convexOn_fractionalRatioWitness`, `existsUnique_isMinOn_fractionalRatioWitness`, `not_quasiconvexOn_signedRatioWitness`, `isStronglyQuasiconvexOn_zero_exp_and_not_exists_isMinOn`, `existsUnique_isMinOn_quad_div_cobbDouglas`.
- `Optimization`: `StrongConvexOn.add_inner_add_quad_le_of_mem_hilbertSubdiff`, `StrongConvexOn.mul_norm_sub_sq_le_inner_sub_of_mem_hilbertSubdiff`, `ConvexOn.continuous_of_univ`, `ConcaveOn.continuous_of_univ`, `ConvexOn.isBounded_image_of_isBounded`, `ConvexOn.exists_abs_le_of_isBounded`, `ConcaveOn.isBounded_image_of_isBounded`, `ConcaveOn.exists_abs_le_of_isBounded`, `ConvexOn.nonempty_hilbertSubdiff`, `ConvexOn.exists_norm_le_of_mem_hilbertSubdiff_of_isBounded`, `ConvexOn.isBounded_biUnion_hilbertSubdiff_of_isBounded`.

**Sources**: [Giannessi, Maugeri & Pardalos 2004](https://doi.org/10.1007/b101835), *Equilibrium Problems: Nonsmooth Optimization and Variational Inequality Models*; [Lara 2022](https://doi.org/10.1007/s10957-021-01996-8), *On Strongly Quasiconvex Functions: Existence Results and Proximal Point Algorithms*; [Schaible 1976](https://doi.org/10.1287/mnsc.22.8.858), *Fractional Programming. I, Duality*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Nonsmooth Convex Directional Derivatives, Subgradient Armijo Line Search, and Coercivity

`PaperLib.Optimization.NonsmoothOptimization.SubgradientLineSearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/SubgradientLineSearch.lean) · 22 public theorems · 2 definitions · 716 lines

First-order nonsmooth convex line-search theory on finite-dimensional real inner product and normed spaces:

1. **Loewner-bounded operators (`Optimization.IsLoewnerBounded`)**: symmetric real matrices satisfying `m • 1 ⪯ B ⪯ M • 1` (`0 < m ≤ M`), together with quadratic form bounds and the Euclidean operator norm estimate `‖WithLp.toLp 2 (B *ᵥ v)‖ ≤ M * ‖WithLp.toLp 2 v‖`.
2. **Convex right directional derivative formula**: for a convex function `f : E → ℝ` on a finite-dimensional real inner product space `E`, `TauCeti.subdifferential (innerₗ E) ... x` is nonempty and compact, and the right directional derivative of `t ↦ f (x + t • v)` at `0` exists and equals `sSup {inner ℝ g v | g ∈ ∂f(x)}`.
3. **Subgradient Armijo step-length existence**: for convex `f : E → ℝ` and a descent direction `p` satisfying `sSup {inner ℝ g p | g ∈ ∂f(x)} ≤ -(m / 2) * ‖g₀‖ ^ 2` and `‖p‖ ≤ M * ‖g₀‖`, any `γ ∈ (0, m / (2 * M ^ 2))` admits `τ > 0` such that the subgradient Armijo condition `f (x + α • p) ≤ f x - γ * α * ‖p‖ ^ 2` holds on `[0, τ]`.
4. **Strong convexity coercivity**: every `μ`-strongly convex function (`μ > 0`) on a finite-dimensional real normed space is continuous, bounded below, and has compact sublevels.
5. **Nontrivial witnesses** on `EuclideanSpace ℝ (Fin 2)` and `ℝ`.

**Main declarations**

- `Optimization.IsLoewnerBounded`, `Optimization.isLoewnerBounded_def`, `Optimization.isLoewnerBounded_iff`, `Optimization.SatisfiesSubgradientArmijo`, `Optimization.satisfiesSubgradientArmijo_def`, `Optimization.satisfiesSubgradientArmijo_iff`.
- `Optimization.IsLoewnerBounded.isSymm`, `Optimization.IsLoewnerBounded.le_dotProduct_mulVec`, `Optimization.IsLoewnerBounded.dotProduct_mulVec_le`, `Optimization.IsLoewnerBounded.le_norm_toLp_mulVec`, `Optimization.IsLoewnerBounded.norm_toLp_mulVec_le`.
- `Optimization.isCompact_subdifferential_of_convexOn`, `Optimization.nonempty_subdifferential_of_convexOn`, `Optimization.exists_mem_subdifferential_inner_eq_sSup`, `Optimization.hasDerivWithinAt_rightDeriv_convexOn_subdifferential`, `Optimization.derivWithin_Ioi_zero_convexOn_eq_sSup_subdifferential`.
- `Optimization.exists_subgradientArmijo_bound`, `Optimization.exists_subgradientArmijo_bound_of_loewner`.
- `Optimization.bddBelow_of_strongConvexOn`, `Optimization.isCompact_sublevel_of_strongConvexOn`.
- `Optimization.exists_nontrivial_subgradientArmijo_witness`, `Optimization.exists_armijo_unbounded_below_witness`.

**Sources**: [Hiriart-Urruty & Lemaréchal 1993](https://doi.org/10.1007/978-3-662-02796-7), *Convex Analysis and Minimization Algorithms I*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Subspace and Full-Space Nesterov–Spokoiny Gaussian Smoothing

`PaperLib.Optimization.NonsmoothOptimization.SubspaceGaussianSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/SubspaceGaussianSmoothing.lean) · 44 public theorems · 5 definitions · 1,037 lines

Nesterov–Spokoiny Gaussian convolution along a linear isometry `ι : F →ₗᵢ[ℝ] E` from a finite-dimensional real inner product space `F` into a real inner product space (or Hilbert space) `E`, together with its full-space specialization `fullGaussianSmooth`, regularity preservation, approximation error bounds, and unbiasedness of the one-point residual-feedback gradient estimator.

**Main declarations**

- `Optimization.subspaceGaussianSmooth`, `Optimization.subspaceGaussianSmoothGrad`, `Optimization.fullGaussianSmooth`, `Optimization.fullGaussianSmoothGrad`: subspace and full-space Nesterov–Spokoiny Gaussian smoothed objective and gradient field, with `_def` and `@[simp]` zero-radius identities on `Optimization` symbols and Lebesgue Gaussian density representation (`Optimization.subspaceGaussianSmooth_eq_lebesgue_density`).
- `Optimization.adjoint_isometry_apply_self`, `Optimization.norm_adjoint_isometry_le`: left-inverse and non-expansiveness properties of the Hilbert-space adjoint of a linear isometry.
- `Optimization.lipschitzWith_subspaceGaussianSmooth`, `Optimization.hasFDerivAt_subspaceGaussianSmooth`, `Optimization.hasLipschitzGrad_subspaceGaussianSmooth`: preservation of global Lipschitz continuity and coordinate-free `L₁`-smoothness under subspace Gaussian smoothing.
- `Optimization.abs_subspaceGaussianSmooth_sub_le`: uniform `O(μ² L₁ dim F)` function approximation bound `|subspaceGaussianSmooth ι f μ x - f x| ≤ μ ^ 2 / 2 * L₁ * finrank ℝ F`.
- `Optimization.adjoint_subspaceGaussianSmoothGrad_eq`, `Optimization.norm_adjoint_subspaceGaussianSmoothGrad_sub_le`, `Optimization.norm_adjoint_subspaceGaussianSmoothGrad_sub_le_sqrt`: finite-difference Stein identity for the projected smoothed gradient, Nesterov–Spokoiny cubic-moment bound `(μ / 2) * L₁ * (finrank ℝ F + 3) ^ (3 / 2)`, and first-moment square-root dimension bound `μ * L₁ * √(finrank ℝ F)`.
- `Optimization.integrable_residualFeedbackEst`, `Optimization.integral_residualFeedbackEst_eq`: Bochner integrability and exact projected-gradient unbiasedness of the one-point residual-feedback estimator `((f (x + μ • ι U) - Z) / μ) • ι U` for `U ~ stdGaussian F` and integrable `Z` independent of `U`.
- `Optimization.lipschitzWith_fullGaussianSmooth`, `Optimization.hasLipschitzGrad_fullGaussianSmooth`, `Optimization.abs_fullGaussianSmooth_sub_le`, `Optimization.fullGaussianSmoothGrad_eq`, `Optimization.norm_fullGaussianSmoothGrad_sub_le`, `Optimization.norm_fullGaussianSmoothGrad_sub_le_sqrt`, `Optimization.integral_fullGaussianResidualFeedbackEst_eq`: full-space specialization corollaries.
- `Optimization.subspaceGaussianSmooth_half_norm_sq`, `Optimization.subspaceGaussianSmoothGrad_id`, `Optimization.exists_euclidean_fin2_gaussianSmoothing_witness`: closed-form quadratic evaluation and concrete `EuclideanSpace ℝ (Fin 2)` non-vacuity witness.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Spokoiny 2017](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*; [Balasubramanian & Ghadimi 2022](https://arxiv.org/abs/1809.06474), *Zeroth-Order Nonconvex Stochastic Optimization: Handling Constraints, High Dimensionality, and Saddle Points*


### Continuous and Vector-Valued Randomized Ball Smoothing

`PaperLib.Optimization.NonsmoothOptimization.VectorBallSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/VectorBallSmoothing.lean) · 70 public theorems · 6 definitions · 1,084 lines

Flags: 3 formalization caveats

Extends `PaperLib.Optimization.NonsmoothOptimization.RandomizedSmoothing` to continuous Banach- and Hilbert-valued mappings, Rademacher Jacobian representations, Shamir constant sharpness, Hilbert-space variance identities, and mini-batch spherical sampling.

**Main declarations (`namespace NonsmoothOptimization`)**

- **Vector smoothing & convex invariance**: `vecBallSmooth`, `map_vecBallSmooth`, `inner_vecBallSmooth_eq_ballSmoothedFun`, `euclideanSpace_vecBallSmooth_apply`, `vecBallSmooth_mem_of_closed_convex`, `vecBallSmooth_mem_of_closed_convex_forall`.
- **Spherical Jacobian & $C^1$ smoothing**: `onePointJacobianEst`, `twoPointJacobianEst`, `vecSphereSmoothJac`, `integral_twoPointJacobianEst_eq_vecSphereSmoothJac`, `continuous_vecSphereSmoothJac`, `hasFDerivAt_vecBallSmooth`, `fderiv_vecBallSmooth`, `contDiff_vecBallSmooth`, adjoint formulas, `hasGradientAt_ballSmoothedFun_of_continuous`, `gradient_ballSmoothedFun_of_continuous`, `contDiff_ballSmoothedFun_of_continuous`.
- **Lipschitz & smoothness bounds**: `norm_vecBallSmooth_sub_self_le`, `lipschitzWith_vecBallSmooth`, `norm_fderiv_vecBallSmooth_le`, `norm_fderiv_vecBallSmooth_sub_le` (sharp $k_1 = 1$), `lipschitzWith_fderiv_vecBallSmooth`.
- **Rademacher representation**: `nonDiffBallSet`, `ae_differentiableAt_ball_shift`, `uniformBallMeasure_nonDiffBallSet_eq_zero`, `integrable_fderiv_comp_ball_shift`, `fderiv_vecBallSmooth_eq_integral_fderiv`.
- **Sharpness, variance & mini-batches**: `lipschitzWith_mul_inner`, `integral_norm_twoPointEstimator_sq_linear`, `one_le_of_forall_twoPointEstimator_sq_le`, `integral_norm_sub_mean_sq_eq`, `integral_norm_sub_mean_sq_le`, `uniformSphereBatchMeasure`, `integral_empiricalAvg_uniformSphereBatchMeasure`, `integral_norm_empiricalAvg_sub_mean_sq_uniformSphereBatchMeasure`, `integral_norm_empiricalAvg_sq_uniformSphereBatchMeasure`.
- **Witnesses**: `vecBallSmooth_abs_nonneg_witness`, `vecBallSmooth_closedBall_witness`, `exists_vecBallSmooth_not_mem_unitSphere_witness`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Flaxman, Kalai & McMahan 2004](https://arxiv.org/abs/cs/0408007), *Online convex optimization in the bandit setting: gradient descent without a gradient*; [Shamir 2015](https://arxiv.org/abs/1507.08752), *An Optimal Algorithm for Bandit and Zero-Order Convex Optimization with Two-Point Feedback*; [Duchi, Bartlett & Wainwright 2012](https://doi.org/10.1109/cdc.2012.6426698), *Randomized smoothing for (parallel) stochastic optimization*


### Clarke Calculus, Marchaud/Lyapunov Theory, and Finite Maxima for Weakly Convex Functions

`PaperLib.Optimization.NonsmoothOptimization.WeakClarkeCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/WeakClarkeCalculus.lean) · 13 public theorems · 0 definitions · 766 lines

This module develops exact first-order Clarke calculus, set-valued dynamical properties, and finite-maxima calculus for continuous weakly convex functions on real inner product and Hilbert spaces:

1. **Exact Clarke sum rule for weakly convex functions**: `IsWeaklyConvex.finset_sum`, `clarkeGradSet_add_of_isWeaklyConvex`, and `clarkeGradSet_finset_sum_of_isWeaklyConvex`, establishing `clarkeGradSet (f₁ + f₂) x = clarkeGradSet f₁ x + clarkeGradSet f₂ x` (equality, not merely inclusion) via quadratic convexification and the Moreau--Rockafellar sum rule.
2. **Marchaud, conservative-field, and Lyapunov theory**: `IsWeaklyConvex.isLocallyBoundedSetValued_clarkeGradSet`, `IsWeaklyConvex.hasClosedGraphSetValued_clarkeGradSet`, `IsWeaklyConvex.isMarchaudMap_clarkeGradSet`, `IsWeaklyConvex.isConservativeField_clarkeGradSet`, and `IsWeaklyConvex.isDiffInclusionLyapunov_clarkeGradSet`.
3. **Finite maxima of smooth gradient-Lipschitz functions (Danskin--Clarke formula)**: `IsWeaklyConvex.finset_sup'`, `isWeaklyConvex_finset_sup'`, `clarkeDirDeriv_finset_sup'`, and `clarkeGradSet_finset_sup'`.
4. **Sharpness counterexample**: a concrete counterexample on `ℝ` (`|x| + (-|x|)`) showing that exact Clarke sum equality fails without weak convexity.

**Main declarations**

- `NonsmoothOptimization.IsWeaklyConvex.finset_sum`, `NonsmoothOptimization.clarkeGradSet_add_of_isWeaklyConvex`, `NonsmoothOptimization.clarkeGradSet_finset_sum_of_isWeaklyConvex`: exact Clarke subdifferential sum rules for continuous weakly convex functions.
- `NonsmoothOptimization.IsWeaklyConvex.isLocallyBoundedSetValued_clarkeGradSet`, `NonsmoothOptimization.IsWeaklyConvex.hasClosedGraphSetValued_clarkeGradSet`, `NonsmoothOptimization.IsWeaklyConvex.isMarchaudMap_clarkeGradSet`: Marchaud map structure on arbitrary real Hilbert spaces.
- `NonsmoothOptimization.IsWeaklyConvex.isConservativeField_clarkeGradSet`, `NonsmoothOptimization.IsWeaklyConvex.isDiffInclusionLyapunov_clarkeGradSet`: Bolte--Pauwels path-differentiability and differential-inclusion Lyapunov descent relative to Clarke critical points.
- `NonsmoothOptimization.IsWeaklyConvex.finset_sup'`, `NonsmoothOptimization.isWeaklyConvex_finset_sup'`, `NonsmoothOptimization.clarkeDirDeriv_finset_sup'`, `NonsmoothOptimization.clarkeGradSet_finset_sup'`: weak convexity and exact Danskin--Clarke generalized gradient formula for finite maxima of $C^{1,1}$ functions.
- `NonsmoothOptimization.not_clarkeGradSet_add_eq_without_weaklyConvex`: sharpness counterexample showing exact Clarke sum equality fails without weak convexity.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*; [Vial 1983](https://doi.org/10.1287/moor.8.2.231), *Strong and Weak Convexity of Sets and Functions*


### Weak Convexity, Hilbert Clarke Subdifferentials, Moreau Envelopes, and Approximate Stationarity

`PaperLib.Optimization.NonsmoothOptimization.WeakConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/WeakConvexity.lean) · 71 public theorems · 11 definitions · 1,197 lines

Weak convexity/concavity on real inner product and Hilbert spaces, Riesz-identified Clarke generalized gradients (`clarkeGradSet`), equivalence with strong subdifferentials and hypomonotonicity (`isWeaklyConvex_tfae`), differentiable Moreau envelopes and proximal bounds via `TauCeti.moreauEnvelope`/`TauCeti.proximalMap`, approximate Clarke and Goldstein stationarity, and the Tian--Zhang--Zhang separation witness on `EuclideanSpace ℝ (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsWeaklyConvexOn`, `isWeaklyConvexOn_iff`, `IsWeaklyConvex`, `isWeaklyConvex_iff`, `IsWeaklyConcaveOn`, `isWeaklyConcaveOn_iff`, `IsWeaklyConcave`, `isWeaklyConcave_iff`, `IsWeaklyConvexOn.mono`, `_root_.ConvexOn.isWeaklyConvexOn`, `IsWeaklyConvexOn.mono_set`, `IsWeaklyConvex.isWeaklyConvexOn`, `IsWeaklyConcave.isWeaklyConcaveOn`, `IsWeaklyConvexOn.neg`, `IsWeaklyConcaveOn.neg`, `IsWeaklyConvexOn.add`, `IsWeaklyConvexOn.smul`, `IsWeaklyConvexOn.iSup`, `IsWeaklyConcaveOn.iInf`, `isWeaklyConvex_iff_secant`, `IsWeaklyConvex.geodesicallyConvex`, `IsWeaklyConvex.isLocallyLipschitzAt`, `isWeaklyConvex_of_lipschitz_grad`, `isWeaklyConcave_of_lipschitz_grad`, `abs_combo_sub_le_of_lipschitz_grad`, `clarkeGradSet`, `clarkeGradSet_def`, `mem_clarkeGradSet_iff`, `mem_clarkeGradSet_iff_forall_inner_le`, `isClosed_clarkeGradSet`, `convex_clarkeGradSet`, `nonempty_clarkeGradSet_of_isLocallyLipschitzAt`, `clarkeGradSet_neg`, `clarkeGradSet_smul`, `_root_.HasStrictFDerivAt.clarkeGradSet_eq_singleton`, `clarkeGradSet_eq_subdifferential_of_convexOn`, `clarkeGradSet_add_half_norm_sq`, `clarkeGradSet_eq_strongSubdifferential_of_isWeaklyConvex`, `IsWeaklyConvex.subgradient_le`, `IsWeaklyConcave.le_subgradient` …

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Vial 1983](https://doi.org/10.1287/moor.8.2.231), *Strong and Weak Convexity of Sets and Functions*; [Clarke 1975](https://doi.org/10.1090/s0002-9947-1975-0367131-6), *Generalized Gradients and Applications*; [Goldstein 1977](https://doi.org/10.1007/bf01584320), *Optimization of Lipschitz continuous functions*; [Davis & Drusvyatskiy 2019](https://doi.org/10.1137/18m1178244), *Stochastic Model-Based Minimization of Weakly Convex Functions*


### Extended-Real Weak Convexity, Composite Sum Rules, and Hilbert Subdifferential Bridges

`PaperLib.Optimization.NonsmoothOptimization.WeakErealMoreau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/WeakErealMoreau.lean) · 16 public theorems · 0 definitions · 588 lines

Paper-independent extensions of `ExtendedWeakConvexity` (`NonsmoothOptimization.IsErealWeaklyConvex`) on real inner product and Hilbert spaces:

- **Structural calculus and geodesic equivalence**: convexity of the effective domain (`IsErealWeaklyConvex.convex_domain`), global modulus monotonicity (`IsErealWeaklyConvex.mono`), epigraph-convexity embedding (`IsErealWeaklyConvex.of_convex_epigraph`), and equivalence with `TauCeti.GeodesicallyConvex (-m)` (`isErealWeaklyConvex_iff_geodesicallyConvex`, `IsErealWeaklyConvex.geodesicallyConvex`).
- **Composite smooth-plus-convex regularity without global continuity**: weak convexity and global lower semicontinuity of `x ↦ (f x : EReal) + h x` when `f` is `L`-smooth only on `dom(h)` (`isErealWeaklyConvex_coe_add_of_isLipschitzGradOn`, `lowerSemicontinuous_coe_add_of_isLipschitzGradOn`).
- **Moreau envelope complements**: pointwise dominance (`moreauEnvelope_le_toReal_of_isErealWeaklyConvex`), proximal strong-subdifferential inclusion (`smul_sub_proximalMap_mem_strongSubdifferential`), and the multiplicative gradient Lipschitz modulus `τ⁻¹ * (1 + (1 - m * τ)⁻¹)` (`lipschitzWith_gradient_moreauEnvelope_mul_of_isErealWeaklyConvex`).
- **Hilbert limiting subdifferential identifications and composite sum rules**: convex-epigraph coincidence (`innerLimitingSubdiff_eq_subdifferential_of_convex`), strong-subdifferential coincidence (`innerLimitingSubdiff_eq_strongSubdifferential`), and exact composite sum rules (`mem_innerLimitingSubdiff_coe_add_iff_of_isLipschitzGradOn`, `mem_innerLimitingSubdiff_coe_add_iff_innerLimitingSubdiff_of_isLipschitzGradOn`).
- **Generic `[Nontrivial]` separation witnesses**: `exists_nontrivial_isErealWeaklyConvex_moreau` and `exists_nontrivial_not_isErealWeaklyConvex`.

**Main declarations**

- `NonsmoothOptimization.IsErealWeaklyConvex.convex_domain`, `NonsmoothOptimization.IsErealWeaklyConvex.mono`, `NonsmoothOptimization.IsErealWeaklyConvex.of_convex_epigraph`, `NonsmoothOptimization.isErealWeaklyConvex_iff_geodesicallyConvex`, `NonsmoothOptimization.IsErealWeaklyConvex.geodesicallyConvex`.
- `NonsmoothOptimization.isErealWeaklyConvex_coe_add_of_isLipschitzGradOn`, `NonsmoothOptimization.lowerSemicontinuous_coe_add_of_isLipschitzGradOn`.
- `NonsmoothOptimization.moreauEnvelope_le_toReal_of_isErealWeaklyConvex`, `NonsmoothOptimization.smul_sub_proximalMap_mem_strongSubdifferential`, `NonsmoothOptimization.lipschitzWith_gradient_moreauEnvelope_mul_of_isErealWeaklyConvex`.
- `NonsmoothOptimization.innerLimitingSubdiff_eq_subdifferential_of_convex`, `NonsmoothOptimization.innerLimitingSubdiff_eq_strongSubdifferential`, `NonsmoothOptimization.mem_innerLimitingSubdiff_coe_add_iff_of_isLipschitzGradOn`, and `mem_innerLimitingSubdiff_coe_add_iff_innerLimitingSubdiff_of_isLipschitzGradOn`.
- `NonsmoothOptimization.exists_nontrivial_isErealWeaklyConvex_moreau`, `NonsmoothOptimization.exists_nontrivial_not_isErealWeaklyConvex`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Davis & Drusvyatskiy 2019](https://doi.org/10.1137/18m1178244), *Stochastic Model-Based Minimization of Weakly Convex Functions*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*


### Regularity, Smooth Envelopes, and Integral Preservation for Weakly Convex Functions

`PaperLib.Optimization.NonsmoothOptimization.WeaklyConvexRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/WeaklyConvexRegularity.lean) · 23 public theorems · 0 definitions · 622 lines

Regularity and calculus theorems for weakly convex and weakly concave functions on real inner product and Hilbert spaces, building on `NonsmoothOptimization.IsWeaklyConvexOn`, `PaperLib.Optimization.IsWeaklyConvexOn`, and `TauCeti.IsSemiConcaveOn`:

1. **Bridge and `C²` Hessian-bound weak convexity**: equivalence between `NonsmoothOptimization.IsWeaklyConvexOn` and `PaperLib.Optimization.IsWeaklyConvexOn` for nonnegative moduli (`isWeaklyConvexOn_iff_tauCeti`), weak convexity/concavity from Lipschitz Fréchet derivatives (`IsWeaklyConvexOn.of_fderiv_lipschitzOn`, `IsWeaklyConcaveOn.of_fderiv_lipschitzOn`) and bounded Hessians on open convex neighborhoods (`IsWeaklyConvexOn.of_hessian_norm_le`, `IsWeaklyConcaveOn.of_hessian_norm_le`), and Rockafellar's lower-`C²` theorem for compact `C²` parametric families (`exists_isWeaklyConvexOn_of_continuousOn_hessian`, `exists_isWeaklyConvexOn_of_contDiffOn_compact`, `isWeaklyConvexOn_sSup_of_uniform`, `exists_isWeaklyConvexOn_sSup_of_compact_contDiffOn`).
2. **Vial's `C¹` regularity theorem**: on finite-dimensional real inner product spaces, functions that are simultaneously weakly convex and weakly concave on an open convex set `U` are differentiable, `C¹`, and have locally Lipschitz gradient on `U` (`differentiableOn_of_isWeaklyConvexOn_of_isWeaklyConcaveOn`, `hasGradientAt_of_isWeaklyConvexOn_of_isWeaklyConcaveOn`, `contDiffOn_one_of_isWeaklyConvexOn_of_isWeaklyConcaveOn`, `locallyLipschitzOn_gradient_of_isWeaklyConvexOn_of_isWeaklyConcaveOn`).
3. **Supporting envelope / Danskin gradient formula**: gradient coincidence for differentiable minorants tangent at a point (`hasGradientAt_of_isMax_of_hasGradientAt`, `gradient_eq_of_isMax_of_hasGradientAt`, `hasGradientAt_sSup_of_differentiableAt_of_mem_argmax`).
4. **Integration preservation and differentiation under the integral sign**: preservation of weak convexity and weak concavity under Bochner integration (`isWeaklyConvexOn_integral`, `isWeaklyConcaveOn_integral`), and dominated gradient interchange under the integral sign (`hasGradientAt_integral_of_bound`).
5. **Non-vacuity and boundary-sharpness witnesses**: global `C¹` doubly weakly convex quadratic witness on arbitrary `[Nontrivial E]` (`neg_half_norm_sq_doubly_weaklyConvexOn`) and boundary non-differentiability witness on `EuclideanSpace ℝ (Fin 1)` demonstrating necessity of the open domain hypothesis in Vial's theorem (`abs_coord0_isWeaklyConvexOn_Ici_not_differentiableAt`).

**Main declarations**

- `NonsmoothOptimization.isWeaklyConvexOn_iff_tauCeti`
- `NonsmoothOptimization.IsWeaklyConvexOn.of_fderiv_lipschitzOn`, `NonsmoothOptimization.IsWeaklyConcaveOn.of_fderiv_lipschitzOn`, `NonsmoothOptimization.isWeaklyConcaveOn_of_fderiv_lipschitzOn`
- `NonsmoothOptimization.IsWeaklyConvexOn.of_hessian_norm_le`, `NonsmoothOptimization.IsWeaklyConcaveOn.of_hessian_norm_le`
- `NonsmoothOptimization.sSup_image_eq_iSup_subtype`, `NonsmoothOptimization.isWeaklyConvexOn_sSup_of_uniform`, `NonsmoothOptimization.exists_isWeaklyConvexOn_of_continuousOn_hessian`, `NonsmoothOptimization.exists_isWeaklyConvexOn_of_contDiffOn_compact`, `NonsmoothOptimization.exists_isWeaklyConvexOn_sSup_of_compact_contDiffOn`
- `NonsmoothOptimization.differentiableOn_of_isWeaklyConvexOn_of_isWeaklyConcaveOn`, `NonsmoothOptimization.hasGradientAt_of_isWeaklyConvexOn_of_isWeaklyConcaveOn`, `NonsmoothOptimization.contDiffOn_one_of_isWeaklyConvexOn_of_isWeaklyConcaveOn`, `NonsmoothOptimization.locallyLipschitzOn_gradient_of_isWeaklyConvexOn_of_isWeaklyConcaveOn`
- `NonsmoothOptimization.hasGradientAt_of_isMax_of_hasGradientAt`, `NonsmoothOptimization.gradient_eq_of_isMax_of_hasGradientAt`, `NonsmoothOptimization.hasGradientAt_sSup_of_differentiableAt_of_mem_argmax`
- `NonsmoothOptimization.isWeaklyConvexOn_integral`, `NonsmoothOptimization.isWeaklyConcaveOn_integral`, `NonsmoothOptimization.hasGradientAt_integral_of_bound`
- `NonsmoothOptimization.neg_half_norm_sq_doubly_weaklyConvexOn`, `NonsmoothOptimization.abs_coord0_isWeaklyConvexOn_Ici_not_differentiableAt`

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Vial 1983](https://doi.org/10.1287/moor.8.2.231), *Strong and Weak Convexity of Sets and Functions*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### Diagonal-Weighted $\ell^1$ Seminorms and Convex Subdifferentials

`PaperLib.Optimization.NonsmoothOptimization.WeightedL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NonsmoothOptimization/WeightedL1.lean) · 33 public theorems · 4 definitions · 344 lines

Algebraic, topological, convexity, diagonal-matrix, and convex-subdifferential theory for diagonal-weighted $\ell^1$ functionals $\Phi_w(x) = \sum_i w_i |x_i|$ and subset-restricted weighted $\ell^1$ functionals $\Phi_{w, S}(x) = \sum_{i \in S} w_i |x_i|$ on `EuclideanSpace ℝ n`.

**Main declarations**

- `Optimization.diagWeightedL1`, `Optimization.diagWeightedL1Set`, `Optimization.convexOn_diagWeightedL1`, `Optimization.continuous_diagWeightedL1`, `Optimization.diagWeightedL1_eq_zero_iff`: diagonal-weighted $\ell^1$ functional, indicator subset restriction, global convexity and continuity, and positive-definiteness under `w > 0`.
- `Optimization.vecL1Norm_diagonal_toEuclideanLin`, `Optimization.vecL1Norm_diagonal_mulVec`, `Optimization.diagWeightedL1Set_compl_coe_eq_vecL1NormCompl`: diagonal-scaling bridges to `PaperLib.Matrix.vecL1Norm` and `PaperLib.Matrix.vecL1NormCompl`.
- `Optimization.mem_subdifferential_diagWeightedL1_iff`, `Optimization.mem_subdifferential_diagWeightedL1_of_nonneg_iff`, `Optimization.mem_subdifferential_vecL1Norm_of_nonneg_iff`, `Optimization.subdifferential_diagWeightedL1_eq_image_diagonal`: exact Euclidean subdifferential characterizations and linear diagonal-automorphism factorization for `w > 0`.
- `Optimization.exists_mem_subdifferential_diagWeightedL1_fin2`, `Optimization.exists_not_mem_subdifferential_diagWeightedL1_fin2`: concrete positive and negative subdifferential witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Candès, Wakin & Boyd 2008](https://doi.org/10.1007/s00041-008-9045-x), *Enhancing Sparsity by Reweighted l1 Minimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


