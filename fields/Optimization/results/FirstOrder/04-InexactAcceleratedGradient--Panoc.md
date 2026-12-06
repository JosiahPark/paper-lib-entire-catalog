# First Order — InexactAcceleratedGradient – Panoc

Area `PaperLib.Optimization.FirstOrder` of DeepMind's PaperLib: 471 modules, 17,050 public theorems, 2,462 definitions. This file is part 4 of 7 (74 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `InexactAcceleratedGradient/Catalyst` | 55 | Tight Inexact Gradient Descent and Catalyst Proximal-Point Acceleration |
| `InexactAcceleratedGradient/EstimateSequence` | 51 | Nesterov Estimate Sequences and Accelerated Inexact-Gradient Convergence |
| `InexactAcceleratedGradient/ProximalSmoothness` | 53 | Strongly Convex Prox-Functions, Smooth Convexity, and Approximate Gradient Oracles |
| `InexactAcceleratedGradient/StronglyConvexOracle` | 36 | Strongly Convex Optimization with $(\delta, L, \mu)$-Inexact Oracles |
| `InexactGradient` | 19 | Inexact Gradient Descent: Discrete Convolution Decay, Step Sizes, and Hilbert Convergence |
| `InexactSmoothDescent` | 32 | Inexact Smooth Gradient Descent and Finite-Time Stationarity Bounds |
| `Invex` | 63 | First-Order Differentiable Invexity and Stationarity-Optimality Equivalence |
| `IsotropicAdamState/Basic` | 69 | Isotropic Adam, Second-Order Memory Kernels, and Continuous Causal Moments |
| `IterativeRefinement` | 34 | Bregman Iterative Refinement and $\ell_p$ Divergence Sandwiches |
| `JetGapInterpolation` | 26 | Smooth Strongly and Weakly Convex 1-Jet Gap Interpolation |
| `KantorovichRate` | 30 | Kantorovich–Schweitzer Inequalities and Steepest-Descent Contraction Rates |
| `Katyusha` | 52 | Variance-Reduced Accelerated Finite-Sum Optimization: Fixed-Epoch Katyusha |
| `L1MinusL2/Basic` | 30 | Weighted $\ell_1 - \alpha \ell_2$ Regularizer and Proximal Operator: Foundations |
| `L1MinusL2/Optimality` | 20 | Weighted $\ell_1 - \alpha \ell_2$ Proximal Operator: Optimality and Dual Bounds |
| `LBFGS` | 36 | Limited-Memory BFGS Two-Loop Recursion |
| `LeaveOneOut` | 16 | Leave-One-Out Contraction, Incoherence-Regularized GPM Basin, and Random Guess Bounds |
| `LimitedMemoryBFGS` | 41 | Limited-Memory BFGS Compact Representation, Uniform Spectral Bounds, and Shifted Woodbury |
| `LinearMinimization/Basic` | 33 | Linear Minimization Oracles, Norm-Ball Duality, and Momentum Buffers |
| `LinearMinimization/ConicCombination` | 8 | Linear Minimization Oracles on Minkowski Sums and Conic Dual Balls |
| `LinearOperatorQuadratic` | 6 | Smoothness and Adjoint Structure of Linear-Operator Quadratics |
| `LipschitzCurve` | 9 | Hilbert-Space Rademacher Differentiability and Bochner FTC for Lipschitz Curves |
| `LocalPLBall` | 11 | Local Polyak–Łojasiewicz Convergence for Gradient Flow and Gradient Descent |
| `LocalPolyakLojasiewicz` | 42 | Local Polyak–Łojasiewicz Conditions, Negative-Definite Exterior Saddles, and Quadratic Growth |
| `LogProfile` | 54 | Log-Scaled Performance Profiles and Moré–Wild Data Profiles |
| `MajorizeMinimize` | 33 | Tangent Majorants, Quadratic Majorization, and Subspace Majorize–Minimize |
| `ManifoldDiscreteKL` | 12 | Embedded Submanifold Normal Cones, Compact Uniformized KL, and Discrete Convergence |
| `MatrixCocoercivity` | 4 | Matrix Cocoercivity and Inverse-Weighted Baillon–Haddad Inequalities |
| `MatrixSmoothness` | 13 | Matrix Smoothness and Block-Diagonal Spectral Upper Bounds |
| `MeanHessian` | 25 | Shifted Secant Operators, Mean Hessian Matrices, and Rayleigh Pencil Bounds |
| `MeanSquaredSmoothness` | 22 | Mean-Squared $(L_0, L_1)$-Smoothness and Exponential Moment Growth |
| `MiniBatchVariance` | 6 | Finite-Population Without-Replacement Mini-Batch Variance |
| `MinorizationMaximization` | 20 | Minorization-Maximization Convergence and Finite Inf/Sup Directional Derivatives |
| `MirrorDescent/BregmanMirrorConvergence` | 45 | Bregman Mirror Descent, Online Regret, and Relative-Smoothness Convergence |
| `MirrorDescent/EntropicMirrorProx` | 53 | Entropic Mirror Descent, Multiplicative Weights (Hedge), and Nemirovski Mirror-Prox |
| `MixtureFrankWolfe/Basic` | 70 | Mixture Geometry, Gateaux Mixture Derivatives, and G-Smoothness |
| `MixtureFrankWolfe/Convergence` | 48 | Inexact Mixture Frank–Wolfe Convergence and Two-Regime Stopping Guarantees |
| `MixtureFrankWolfe/Minimax` | 53 | Mixture Frank–Wolfe Minimax Duality and Noncompact Danskin Smoothness |
| `MixtureFrankWolfe/Regularization` | 21 | Quadratic Regularization for Mixture Frank–Wolfe Minimax and Non-Hilbert Sharpness |
| `MonotoneAPG` | 30 | Nonconvex Monotone Accelerated Proximal Gradient |
| `MultiBlockAdmm` | 44 | Multi-Block ADMM: KKT Duality, Subproblems, and 2-Block Convergence |
| `NesterovAGD` | 33 | Constant-Momentum Nesterov Accelerated Gradient Descent (AGD) |
| `NesterovFlow` | 36 | Critical Nesterov Accelerated Gradient ODE: Lyapunov Decay, Energy Identity, and Global Flow |
| `NesterovSmoothing` | 31 | Nesterov Smoothing via Fenchel–Moreau Duality and Moreau Envelopes |
| `NonconvexProximalGradient` | 37 | Nonconvex Proximal-Gradient Descent and Limiting Subgradient Complexity |
| `NonmonotoneGradient/Basic` | 74 | Zhang--Hager Non-Monotone Riemannian Gradient Method |
| `NonmonotoneGradient/Witnesses` | 7 | Positive Realizations and Sharpness Witnesses for Zhang--Hager Non-Monotone Gradient |
| `NonmonotoneLineSearch/Basic` | 69 | Nonmonotone Backtracking Line Search and Subgradient Smoothness |
| `NonmonotoneLineSearch/GlobalConvergence` | 12 | Global Convergence of Smooth Nonmonotone Armijo Line Search |
| `NonmonotoneLineSearch/GrippoLamparielloLucidi` | 21 | Grippo–Lampariello–Lucidi Variable-Window Nonmonotone Armijo Line Search |
| `NormalizedSGD` | 44 | Smoothed Mini-Batch Normalized SGD under Heavy-Tailed Oracles |
| `NormedLMO` | 72 | Norm-Ball Linear Minimization Oracles, Sharp Operators, Dual Smoothness, and Modular Norms |
| `NormedRelaxedSmoothness` | 62 | Normed Relaxed Smoothness, Dual-Norm Bounds, and Linear Minimization Oracles |
| `NullspaceStrongConvexity` | 41 | Constant Nullspace Strong Convexity (CNSC), PL Inequality, and Gradient Descent Rates |
| `ObjectiveGrowth` | 68 | Nonconvex Optimization Growth, Dissipativity, and Local Self-Concordance Conditions |
| `OnePointSmoothing` | 7 | One-Point Spherical Gradient Estimation for Randomized Ball Smoothing |
| `OneSidedHolder/Basic` | 32 | One-Sided Hölder Gradient Smoothness and Gradient Descent Preliminaries |
| `OneSidedHolder/Descent` | 9 | Gradient Descent Convergence under One-Sided Hölder Gradient Bounds |
| `OnlineGradientDescent` | 13 | Online Gradient Descent (Zinkevich) |
| `OperatorInterpolation` | 41 | Operator-Relative Convex Interpolation and Conjugate Smoothness Duality |
| `OperatorSaddlePoint` | 34 | Operator-Coupled Primal–Dual Saddle Points and Tilted Indicator Proximal Maps |
| `OptimalThresholding/HypersimplexLinearMin` | 17 | Linear Minimization over the Hypersimplex |
| `OptimalThresholding/RestrictedIsometry` | 26 | Exact Restricted Isometry Constants, Support-Partition Gram Bounds, and Rectangular Witnesses |
| `OptimalThresholding/Thresholding` | 50 | Optimal $k$-Thresholding, Hypersimplex Convex Relaxation, and Pursuit Error Bounds |
| `OrderSemismooth` | 36 | Order-`ν` Semismoothness, Dependent Block-Diagonal Calculus, and Local Inexact SSN Bounds |
| `OrderedWeightedNorm` | 73 | Decreasing Rearrangement, Top-$k$ $L^2$ Norms, and Ordered Weighted $L^2$ Seminorms |
| `OrthantProximalPL` | 77 | Convex-Set, Polyhedral, Box, and Orthant Proximal-PL Inequalities |
| `PairwiseConditionalGradient/ActiveSet` | 51 | Polyhedral Active-Set Vertex Decompositions and Blended Pairwise Conditional Gradient Steps |
| `PairwiseConditionalGradient/CompositeBarrier` | 28 | Composite Barrier Objectives on Compact Polyhedra |
| `PairwiseConditionalGradient/SelfConcordant` | 75 | Domain-Open Self-Concordant Functions and Logarithmically Homogeneous Barriers |
| `PairwiseConditionalGradient/Smooth` | 13 | Blended Pairwise Conditional Gradient (BPCG) Convergence under Localized Smoothness and Growth |
| `Panoc/AdaptiveLipschitz` | 57 | Adaptive Lipschitz Constant Backtracking for PANOC |
| `Panoc/Algorithm` | 61 | PANOC Algorithm, Global Convergence, and Fast Steps |
| `Panoc/Envelope` | 47 | Constrained Forward-Backward Envelope and Projected-Gradient Convergence |
| `Panoc/LBFGS` | 63 | Limited-Memory Inverse BFGS (L-BFGS) and Nocedal–Wright Two-Loop Recursion |

### Tight Inexact Gradient Descent and Catalyst Proximal-Point Acceleration

`PaperLib.Optimization.FirstOrder.InexactAcceleratedGradient.Catalyst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/InexactAcceleratedGradient/Catalyst.lean) · 55 public theorems · 10 definitions · 983 lines

Coordinate-free convergence on real inner product spaces for inexact gradient descent on strongly convex `L`-smooth potentials and Catalyst inexact proximal-point acceleration.

**Main declarations**

- `PaperLib.Optimization.isMinOn_univ_iff_grad_eq_zero`, `PaperLib.Optimization.inexactGdStep`, `PaperLib.Optimization.inexactGdIter`, `PaperLib.Optimization.inexactGdErrorCoeff`, `PaperLib.Optimization.existsUnique_isMinOn_of_strongConvexOn_of_hasLipschitzGrad`, `PaperLib.Optimization.two_mul_sub_le_norm_grad_sq_of_strongConvexOn`, `PaperLib.Optimization.apply_inexactGdStep_le`, `PaperLib.Optimization.inexactGdStep_sub_le`, `PaperLib.Optimization.inexactGdIter_sub_le`, `PaperLib.Optimization.hasLipschitzGrad_sub_half_norm_sub_sq`, `PaperLib.Optimization.exactGdStep_sub_le_sq`, `PaperLib.Optimization.inexactGdStep_sub_le_strong`, `PaperLib.Optimization.one_sub_mul_one_sub_half_le_exp`, `PaperLib.Optimization.inexactGdIter_sub_le_eps`.
- `PaperLib.Optimization.catalystSurrogate`, `PaperLib.Optimization.strongConvexOn_catalystSurrogate`, `PaperLib.Optimization.catalystSurrogate_le`, `PaperLib.Optimization.hasLipschitzGrad_catalystSurrogate`, `PaperLib.Optimization.existsUnique_isMinOn_catalystSurrogate`, `PaperLib.Optimization.catalystQ`, `PaperLib.Optimization.catalystSurrogate_condNum_eq_and_lt_two`, `PaperLib.Optimization.catalystBeta`, `PaperLib.Optimization.catalystAlpha_fixedPoint_iff`, `PaperLib.Optimization.catalystBeta_eq_mul_div`, `PaperLib.Optimization.catalystCenter`, `PaperLib.Optimization.catalyst_sub_opt_le`, `PaperLib.Optimization.catalystGeomEps`, `PaperLib.Optimization.catalyst_warmStart_sub_le_one`, `PaperLib.Optimization.catalyst_warmStart_sub_le_of_two_le`, `PaperLib.Optimization.catalyst_sub_opt_le_of_geomEps`, `PaperLib.Optimization.catalyst_sub_opt_le_eps_of_geomEps`, `PaperLib.Optimization.catalyst_warmStart_le_geomEps`, `PaperLib.Optimization.not_strongConvexOn_half_mul_norm_sq_add_norm_sub`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Lin, Mairal & Harchaoui 2015](https://doi.org/10.48550/arxiv.1506.02186), *A Universal Catalyst for First-Order Optimization*; [Schmidt, Le Roux & Bach 2011](https://doi.org/10.48550/arxiv.1109.2415), *Convergence Rates of Inexact Proximal-Gradient Methods for Convex Optimization*


### Nesterov Estimate Sequences and Accelerated Inexact-Gradient Convergence

`PaperLib.Optimization.FirstOrder.InexactAcceleratedGradient.EstimateSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/InexactAcceleratedGradient/EstimateSequence.lean) · 51 public theorems · 10 definitions · 920 lines

Estimate-sequence recurrences, non-accumulating error floors, and $O(1 / k^2)$ accelerated convergence bounds for smooth convex minimization with $\delta$-approximate gradient oracles:

- `PaperLib.Optimization.IsEstimateStepSeq`, `PaperLib.Optimization.nesterovStepSeq`: admissible step-weight sequences $\alpha_k^2 \le A_k$ and Nesterov's sequence $\alpha_k = (k + 1) / 2$ with $A_k = (k + 1)(k + 2) / 4$.
- `PaperLib.Optimization.modelObj`, `PaperLib.Optimization.IsModelMinimizer`, `PaperLib.Optimization.SatisfiesEstimateBound`: strongly convex dual estimate models $\Psi_k$, unique minimizers $z_k \in Q$, and estimate recursing bounds $A_k f(y_k) \le \psi_k + A_k e_k$.
- `PaperLib.Optimization.IsCoupledApproxProxStep`, `PaperLib.Optimization.coupledErrorSeq`, `PaperLib.Optimization.sub_opt_le_three_delta_coupled`, `PaperLib.Optimization.sub_opt_le_eps_of_nesterov_coupled`: coupled approximate proximal steps maintaining $e_k \le 2 \delta$, yielding $f(y_k) - f(x^*) \le \frac{L d(x^*)}{\sigma A_k} + 3 \delta$ and $\varepsilon$-optimality whenever $\delta \le \varepsilon / 6$ and $(k + 1)^2 \ge \frac{8 L d(x^*)}{\sigma \varepsilon}$.
- `PaperLib.Optimization.sub_opt_le_unmodified_stepScaled`, `PaperLib.Optimization.sub_opt_le_unmodified_const_nesterov`: unconstrained proximal-step variants under step-scaled tolerances $\delta_{k+1} \le \tau_k \delta$ and constant tolerances.

**Main declarations**

- `PaperLib.Optimization.cumWeight`, `PaperLib.Optimization.stepTau`, `PaperLib.Optimization.IsEstimateStepSeq`, `PaperLib.Optimization.nesterovStepSeq`.
- `PaperLib.Optimization.modelObj`, `PaperLib.Optimization.IsModelMinimizer`, `PaperLib.Optimization.SatisfiesEstimateBound`, `PaperLib.Optimization.satisfiesEstimateBound_zero`.
- `PaperLib.Optimization.IsCoupledApproxProxStep`, `PaperLib.Optimization.coupledErrorSeq`, `PaperLib.Optimization.sub_opt_le_three_delta_coupled`, `PaperLib.Optimization.sub_opt_le_eps_of_nesterov_coupled`, `PaperLib.Optimization.sub_opt_le_unmodified_stepScaled`, `PaperLib.Optimization.sub_opt_le_unmodified_const_nesterov`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Devolder, Glineur & Nesterov 2014](https://doi.org/10.1007/s10107-013-0677-5), *First-order methods of smooth convex optimization with inexact oracle*


### Strongly Convex Prox-Functions, Smooth Convexity, and Approximate Gradient Oracles

`PaperLib.Optimization.FirstOrder.InexactAcceleratedGradient.ProximalSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/InexactAcceleratedGradient/ProximalSmoothness.lean) · 53 public theorems · 7 definitions · 711 lines

Foundational definitions and first-order variational inequalities for smooth convex optimization on real normed spaces with $\delta$-approximate gradient oracles and strongly convex prox-functions:

- `PaperLib.Optimization.HasConvexLipschitzGradOn`: convex functions on `Q` with `L`-Lipschitz Fréchet derivative within `Q`, first-order lower bound, quadratic descent upper bound, and global converse Baillon–Haddad Lipschitz characterization.
- `PaperLib.Optimization.IsApproxGradAt`, `PaperLib.Optimization.IsApproxGradOracleOn`: $\delta$-inexact first-order oracles satisfying $|(g - f'(x))(y - z)| \le \delta$ across `Q`, including bounded-domain dual norm criteria.
- `PaperLib.Optimization.IsProxFunctionOn`, `PaperLib.Optimization.euclideanProx`: $\sigma$-strongly convex prox-functions centered at $x_0 \in Q$, quadratic growth bounds, and unique minimizers.
- `PaperLib.Optimization.proxGradObj`, `PaperLib.Optimization.IsApproxProxStep`: approximate proximal gradient steps on compact convex sets and their $+\delta$ descent inequality.

**Main declarations**

- `PaperLib.Optimization.HasConvexLipschitzGradOn`, `PaperLib.Optimization.HasConvexLipschitzGradOn.apply_le_add_deriv_add_quad`, `PaperLib.Optimization.norm_fderiv_sub_le_of_quad_upper`.
- `PaperLib.Optimization.IsApproxGradAt`, `PaperLib.Optimization.IsApproxGradOracleOn`, `PaperLib.Optimization.isApproxGradAt_of_norm_sub_mul_diam_le`.
- `PaperLib.Optimization.IsProxFunctionOn`, `PaperLib.Optimization.IsProxFunctionOn.half_mul_norm_sq_le`, `PaperLib.Optimization.euclideanProx`.
- `PaperLib.Optimization.proxGradObj`, `PaperLib.Optimization.IsApproxProxStep`, `PaperLib.Optimization.exists_isApproxProxStep`, `PaperLib.Optimization.IsApproxProxStep.apply_le_add_proxGradObj_add_delta`, `PaperLib.Optimization.IsApproxProxStep.apply_le_and_comparison`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Devolder, Glineur & Nesterov 2014](https://doi.org/10.1007/s10107-013-0677-5), *First-order methods of smooth convex optimization with inexact oracle*; [Schmidt, Le Roux & Bach 2011](https://doi.org/10.48550/arxiv.1109.2415), *Convergence Rates of Inexact Proximal-Gradient Methods for Convex Optimization*


### Strongly Convex Optimization with $(\delta, L, \mu)$-Inexact Oracles

`PaperLib.Optimization.FirstOrder.InexactAcceleratedGradient.StronglyConvexOracle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/InexactAcceleratedGradient/StronglyConvexOracle.lean) · 36 public theorems · 9 definitions · 938 lines

Devolder--Glineur--Nesterov fast gradient method (FGM) on real inner product spaces with a $(\delta, L, \mu)$-inexact first-order oracle (`PaperLib.Optimization.IsInexactStrongOracle`):

- `PaperLib.Optimization.IsInexactStrongOracle`: two-sided quadratic bracket $\frac{\mu}{2}\|x - y\|^2 \le f(x) - (f_\delta(y) + \langle g_\delta(y), x - y \rangle) \le \frac{L}{2}\|x - y\|^2 + \delta$, together with bridges from $\mu$-strongly convex $L_1$-smooth potentials with uniform gradient error bounds.
- `PaperLib.Optimization.scInexactFgmAlpha`, `PaperLib.Optimization.scInexactFgmCumWeight`, `PaperLib.Optimization.scInexactFgmTau`: accelerated strongly convex step-weight sequence $A_0 = \alpha_0 = 1$, $L \alpha_{k+1}^2 = (L + \mu A_k) A_{k+1}$, satisfying both $A_k \ge (k + 1)^2 / 4$ and $A_k \ge \exp(\frac{k}{2}\sqrt{\mu / L})$, with cumulative error ratio $\sum_{i=0}^k A_i / A_k \le \min(k + 1,\, 1 + \sqrt{L / \mu})$.
- `PaperLib.Optimization.scInexactFgmModel`, `PaperLib.Optimization.scInexactFgmMinimizer`, `PaperLib.Optimization.scInexactFgmIter`: strongly convex estimate-sequence FGM iterates $(\theta_k, y_k, z_k)$.
- `PaperLib.Optimization.scInexactFgm_sub_opt_le`, `PaperLib.Optimization.scInexactFgm_sub_opt_le_eps`: accelerated suboptimality bound $f(y_k) - f(x^*) \le \min\!\left(\frac{4 L d(x^*)}{(k + 1)^2},\, L d(x^*) e^{-\frac{k}{2}\sqrt{\mu / L}}\right) + \min\!\left(k + 1,\, 1 + \sqrt{L / \mu}\right) \delta$, where $d(x^*) = \frac{1}{2}\|x^* - \theta_0\|^2$, and $O(\sqrt{L / \mu}\log(1 / \varepsilon))$ iteration complexity.

**Main declarations**

- `PaperLib.Optimization.IsInexactStrongOracle`, `PaperLib.Optimization.isInexactStrongOracle_def`, `PaperLib.Optimization.isInexactStrongOracle_iff`, `PaperLib.Optimization.IsInexactStrongOracle.of_strongConvexOn_of_hasLipschitzGrad`, `PaperLib.Optimization.IsInexactStrongOracle.of_strongConvexOn_of_hasLipschitzGrad_quad`.
- `PaperLib.Optimization.scInexactFgmAlpha`, `PaperLib.Optimization.scInexactFgmCumWeight`, `PaperLib.Optimization.scInexactFgmTau`, `PaperLib.Optimization.scInexactFgmCumWeight_ge_sq_div_four`, `PaperLib.Optimization.scInexactFgmCumWeight_ge_exp`, `PaperLib.Optimization.scInexactFgm_sum_weights_le`.
- `PaperLib.Optimization.scInexactFgmModel`, `PaperLib.Optimization.scInexactFgmMinimizer`, `PaperLib.Optimization.ScInexactFgmState`, `PaperLib.Optimization.scInexactFgmIter`, `PaperLib.Optimization.scInexactFgm_sub_opt_le`, `PaperLib.Optimization.scInexactFgm_sub_opt_le_eps`.
- `PaperLib.Optimization.isInexactStrongOracle_half_norm_sq`, `PaperLib.Optimization.not_isInexactStrongOracle_unshifted_of_ne`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Devolder, Glineur & Nesterov 2014](https://doi.org/10.1007/s10107-013-0677-5), *First-order methods of smooth convex optimization with inexact oracle*; [Devolder, Glineur & Nesterov 2013](https://openalex.org/W2135472208), *First-order methods with inexact oracle: the strongly convex case*


### Inexact Gradient Descent: Discrete Convolution Decay, Step Sizes, and Hilbert Convergence

`PaperLib.Optimization.FirstOrder.InexactGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/InexactGradient.lean) · 19 public theorems · 0 definitions · 1,437 lines

Reusable discrete-time convergence and $\ell^2$-summability infrastructure for inexact first-order methods on real inner product spaces, building on `PaperLib.Probability.StochasticApproximation.StepSize`:

1. **Exponential-kernel discrete convolution decay and $\ell^2$ summability**: asymptotic convergence to zero (`Optimization.tendsto_zero_of_exp_conv_bound`), sharp finite-sum Cauchy--Schwarz and double-sum swap bounds giving $\ell^2$ summability and sharp energy estimates with factor `1 / (1 - γ)^2` (`Optimization.summable_sq_and_tsum_le_of_exp_conv_bound`, `Optimization.summable_sq_and_tsum_le_of_exp_conv_bound_of_forall`, `Optimization.tsum_sq_le_of_exp_conv_bound_of_le`, `Optimization.tsum_sq_le_of_exp_conv_bound_of_forall`), Minkowski $\ell^2$ root bounds with explicit factor `b / √(1 - γ^2)` (`Optimization.sqrt_tsum_sq_le_of_exp_conv_bound`, `Optimization.sqrt_tsum_sq_le_of_exp_conv_bound_of_forall`), and a counterexample showing the initial term `z 0 ^ 2` cannot be omitted when `b < z 0` and the hypothesis only holds for `k ≥ 1` (`Optimization.exists_exp_conv_tsum_sq_counterexample`).
2. **Polynomial step-size convolution dominance**: asymptotic polynomial dominance for exponential-kernel discrete convolutions against `ProbabilityTheory.polyStepSize` and `(k + r₀) ^ (-θ)` (`0 < r₀`, `1 / 2 < θ ≤ 1`, `Optimization.exists_const_exp_conv_le_rpow`, `Optimization.exists_const_exp_conv_polyStepSize`).
3. **General inexact gradient descent on real inner product spaces**: one-step Lyapunov inequalities in convex (`Optimization.inexact_gd_one_step_convex`) and strongly convex (`Optimization.inexact_gd_one_step_strongConvex`) regimes, global iterate boundedness under square-summable step sizes and errors (`Optimization.inexact_gd_bounded_of_convex`, `Optimization.inexact_gd_bounded_of_convex_trajectory`), exponential-product decay and convergence to zero (`Optimization.inexact_gd_exp_product_and_tendsto`, `Optimization.inexact_gd_exp_product_and_tendsto_of_K₀`, `Optimization.inexact_gd_exp_product_and_tendsto_of_forall`, `Optimization.inexact_gd_tendsto_of_strongConvex`), and an initial-transient counterexample when the contraction recurrence starts at `K₀ > 0` (`Optimization.exists_exp_product_init_counterexample`).

**Main declarations**

- **Exponential-kernel discrete convolutions**: `Optimization.tendsto_zero_of_exp_conv_bound`, `Optimization.summable_sq_and_tsum_le_of_exp_conv_bound`, `Optimization.summable_sq_and_tsum_le_of_exp_conv_bound_of_forall`, `Optimization.tsum_sq_le_of_exp_conv_bound_of_le`, `Optimization.tsum_sq_le_of_exp_conv_bound_of_forall`, `Optimization.sqrt_tsum_sq_le_of_exp_conv_bound`, `Optimization.sqrt_tsum_sq_le_of_exp_conv_bound_of_forall`, `Optimization.exists_exp_conv_tsum_sq_counterexample`.
- **Polynomial step-size convolution dominance**: `Optimization.exists_const_exp_conv_le_rpow`, `Optimization.exists_const_exp_conv_polyStepSize`.
- **Inexact gradient descent on inner product spaces**: `Optimization.inexact_gd_one_step_convex`, `Optimization.inexact_gd_one_step_strongConvex`, `Optimization.inexact_gd_bounded_of_convex`, `Optimization.inexact_gd_bounded_of_convex_trajectory`, `Optimization.inexact_gd_exp_product_and_tendsto`, `Optimization.inexact_gd_exp_product_and_tendsto_of_K₀`, `Optimization.inexact_gd_exp_product_and_tendsto_of_forall`, `Optimization.inexact_gd_tendsto_of_strongConvex`, `Optimization.exists_exp_product_init_counterexample`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Devolder, Glineur & Nesterov 2014](https://doi.org/10.1007/s10107-013-0677-5), *First-order methods of smooth convex optimization with inexact oracle*


### Inexact Smooth Gradient Descent and Finite-Time Stationarity Bounds

`PaperLib.Optimization.FirstOrder.InexactSmoothDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/InexactSmoothDescent.lean) · 32 public theorems · 2 definitions · 580 lines

First-order convergence theory for gradient descent with additive gradient errors on real inner product spaces under coordinate-free `L`-smoothness (`TauCeti.HasLipschitzGrad`):

1. **Inexact gradient descent trajectories**: the recursive sequence `Optimization.inexactGradSeq` defined by `x_{t + 1} = x_t - η • (g (x_t) + e_t)` and the trajectory predicate `Optimization.IsInexactGradDescentSeq`, with full unfolding, step-zero, shift, and trajectory identification APIs.
2. **One-step descent with additive gradient errors**: the general quadratic expansion `Optimization.apply_sub_smul_add_le` and exact identity `Optimization.apply_sub_smul_add_le_exact`, stepsize bounds for `0 ≤ η` with `η * L ≤ 1` (`Optimization.apply_inexactGrad_sub_le_of_mul_le_one`) and `L * η < 2` (`Optimization.apply_inexactGrad_sub_le_of_mul_lt_two`), cross-term cancellation at `η = L⁻¹` (`Optimization.apply_inexactGrad_sub_le`), and conditional monotonicity (`Optimization.monotone_inexactGrad_sub_of_norm_le`).
3. **Finite-time telescoping and stationarity rates**: telescoping squared gradient norm bounds (`Optimization.sum_sq_norm_grad_le_add_sum_sq_err`, `Optimization.sum_sq_norm_grad_le_of_inexactGrad`, `Optimization.sum_sq_norm_grad_le_of_inexactGrad_step`), lower-bounded variants (`Optimization.sum_sq_norm_grad_le_of_bddBelow`), average squared gradient norm bounds (`Optimization.avg_sq_norm_grad_le_of_inexactGrad`), and minimum squared gradient norm existence (`Optimization.exists_sq_norm_grad_le_of_inexactGrad`).
4. **Positive and sharpness witnesses on `ℝ`**: exact one-step convergence and bound attainment for `t ↦ t ^ 2 / 2` with zero error `e t = 0`, contrasted with persistent stalling and strict ascent under constant unit error `e t = 1`.

**Main declarations**

- **Sequences & predicates**: `Optimization.inexactGradSeq`, `Optimization.inexactGradSeq_def`, `Optimization.inexactGradSeq_zero`, `Optimization.inexactGradSeq_succ`, `Optimization.inexactGradSeq_zero_step`, `Optimization.inexactGradSeq_add`, `Optimization.IsInexactGradDescentSeq`, `Optimization.isInexactGradDescentSeq_def`, `Optimization.isInexactGradDescentSeq_iff`, `Optimization.isInexactGradDescentSeq_inexactGradSeq`, `Optimization.IsInexactGradDescentSeq.step`, `Optimization.eq_inexactGradSeq_of_isInexactGradDescentSeq`, `Optimization.isInexactGradDescentSeq_iff_eq_inexactGradSeq`, `Optimization.eq_inexactGradSeq_of_lt`.
- **One-step descent**: `Optimization.apply_sub_smul_add_le`, `Optimization.apply_sub_smul_add_le_exact`, `Optimization.apply_inexactGrad_sub_le_of_mul_le_one`, `Optimization.apply_inexactGrad_sub_le_of_mul_lt_two`, `Optimization.apply_inexactGrad_sub_le`, `Optimization.monotone_inexactGrad_sub_of_norm_le`.
- **Finite-time stationarity bounds**: `Optimization.sum_sq_norm_grad_le_add_sum_sq_err`, `Optimization.sum_sq_norm_grad_le_of_inexactGrad`, `Optimization.sum_sq_norm_grad_le_of_inexactGrad_step`, `Optimization.sum_sq_norm_grad_le_of_bddBelow`, `Optimization.avg_sq_norm_grad_le_of_inexactGrad`, `Optimization.exists_sq_norm_grad_le_of_inexactGrad`, `Optimization.IsInexactGradDescentSeq.sum_sq_norm_grad_le`, `Optimization.IsInexactGradDescentSeq.sum_sq_norm_grad_le_of_bddBelow`, `Optimization.IsInexactGradDescentSeq.avg_sq_norm_grad_le`, `Optimization.IsInexactGradDescentSeq.exists_sq_norm_grad_le`.
- **Witnesses**: `Optimization.hasLipschitzGrad_half_sq_real`, `Optimization.inexactGradSeq_half_sq_zero_err`, `Optimization.inexactGradSeq_half_sq_const_err`, `Optimization.exists_inexactGrad_half_sq_witness`, `Optimization.inexactGradSeq_half_sq_sharp_witness`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Devolder, Glineur & Nesterov 2014](https://doi.org/10.1007/s10107-013-0677-5), *First-order methods of smooth convex optimization with inexact oracle*


### First-Order Differentiable Invexity and Stationarity-Optimality Equivalence

`PaperLib.Optimization.FirstOrder.Invex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/Invex.lean) · 63 public theorems · 5 definitions · 837 lines

This module develops Hanson's first-order differentiable invexity on real normed vector spaces and the Craven–Glover / Ben-Israel–Mond stationarity characterization under standard Lean axioms:

1. **Core API**: `Optimization.IsInvexWrtOn` and `Optimization.IsInvexOn` via within-domain Fréchet derivatives `fderivWithin`, together with open-domain characterizations.
2. **Preinvexity & convexity bridges**: `Optimization.IsPreinvexOn.isInvexWrtOn` and `Optimization.ConvexOn.isInvexWrtOn_sub`.
3. **Stationarity-optimality equivalence**: `Optimization.isInvexOn_iff_stationary_isMinOn`, local-to-global optimality, and strict uniqueness from a unique stationary global minimizer.
4. **Closure calculus**: constant shifts, shared-bifunction sums, nonnegative scalings, separable Cartesian-product sums, and pullbacks along continuous linear equivalences.
5. **Non-convex invex models**: complete optimality, boundary/infinity blow-up, stationarity, invexity, and non-convexity theory for `x ↦ a * Real.log x + b / x` on `(0, +∞)` and `X ↦ a * Real.log X.det + b * (X⁻¹ * P).trace` on `Optimization.spdCone n`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsInvexWrtOn`, `IsInvexOn`, `isInvexWrtOn_def`, `isInvexOn_def`, `IsInvexWrtOn.differentiableWithinAt`, `IsInvexWrtOn.differentiableOn`, `IsInvexWrtOn.fderivWithin_le_sub`, `IsInvexWrtOn.isInvexOn`, `IsInvexOn.differentiableWithinAt`, `IsInvexOn.differentiableOn`, `isInvexWrtOn_iff_of_isOpen`, `isInvexOn_iff_of_isOpen`, `IsInvexWrtOn.differentiableAt`, `IsInvexWrtOn.fderiv_le_sub`, `IsInvexOn.differentiableAt`, `IsPreinvexOn.isInvexWrtOn`, `IsPreinvexOn.isInvexOn`, `ConvexOn.isInvexWrtOn_sub`, `ConvexOn.isInvexOn`, `IsInvexWrtOn.isMinOn_of_fderivWithin_eq_zero`, `IsInvexOn.isMinOn_of_fderivWithin_eq_zero`, `IsInvexWrtOn.isMinOn_of_fderiv_eq_zero`, `IsInvexOn.isMinOn_of_fderiv_eq_zero`, `IsInvexOn.isMinOn_of_isLocalMin`, `IsInvexOn.isMinOn_of_isLocalMinOn`, `isInvexOn_iff_stationary_isMinOn`, `IsInvexOn.of_unique_stationary_isMinOn`, `IsInvexOn.isLocalMin_iff_eq_of_unique_stationary`, `unique_isLocalMin_and_strict_min_of_unique_stationary_isMinOn`, `IsInvexWrtOn.add_const`, `IsInvexOn.add_const`, `IsInvexWrtOn.add`, `IsInvexWrtOn.smul`, `IsInvexOn.smul`, `IsInvexWrtOn.prod_add`, `IsInvexOn.prod_add`, `IsInvexWrtOn.comp_continuousLinearEquiv`, `IsInvexOn.comp_continuousLinearEquiv`, `log_add_div_sub_min_eq_mul_logDetScalar`, `tendsto_log_add_div_nhdsWithin_zero_atTop` …

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hanson 1981](https://doi.org/10.1016/0022-247x(81)90123-2), *On sufficiency of the Kuhn-Tucker conditions*; [Craven & Glover 1985](https://doi.org/10.1017/s1446788700022126), *Invex functions and duality*


### Isotropic Adam, Second-Order Memory Kernels, and Continuous Causal Moments

`PaperLib.Optimization.FirstOrder.IsotropicAdamState.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/IsotropicAdamState/Basic.lean) · 69 public theorems · 27 definitions · 715 lines

Flags: 2 formalization caveats

Foundations for isotropic (scalar second-moment) Adaptive Moment Estimation (Adam) on real normed and Hilbert spaces, the three-regime second-order damped causal memory kernel, first- and second-order causal moment convolutions, and continuous-time bias-corrected adaptive forces.

**Main declarations**

- **Isotropic discrete Adam**: `Optimization.IsotropicAdamState`, `Optimization.IsotropicAdamState.init`, `Optimization.isotropicFirstMomentHat`, `Optimization.isotropicSecondMomentHat`, `Optimization.isotropicAdamStep`, `Optimization.isotropicAdamRollout`, and basic invariants (`Optimization.isotropicAdamRollout_step`, `Optimization.isotropicAdamStep_secondMoment_nonneg`, `Optimization.isotropicSecondMomentHat_nonneg`, `Optimization.isotropicSecondMomentHat_adamStep_nonneg`, `Optimization.isotropicAdamRollout_secondMoment_nonneg`, `Optimization.isotropicSecondMomentHat_rollout_nonneg`, `Optimization.sqrt_isotropicSecondMomentHat_add_eps_pos`, `Optimization.isotropicAdamRollout_of_gradient_zero`, `Optimization.isotropicFirstMomentHat_step_init`, `Optimization.isotropicSecondMomentHat_step_init`, `Optimization.isotropicAdamStep_init_params`, `Optimization.norm_isotropicAdamStep_params_sub_eq`, `Optimization.norm_isotropicAdamStep_init_params_sub`, `Optimization.norm_isotropicAdamStep_init_params_sub_lt`).
- **Damping regimes & second-order kernels**: `Optimization.overdampedKappa`, `Optimization.underdampedRho`, `Optimization.underdampedDecayFactor`, `Optimization.adamKernel`, `Optimization.adamKernel_nonneg_of_half_le`, `Optimization.adamKernelPos`, `Optimization.adamKernelNeg`, `Optimization.adamKernelPos_sub_adamKernelNeg`, `Optimization.adamKernelPosInt`, `Optimization.adamKernelNegInt`.
- **Kernel densities & continuous causal moments**: `Optimization.momentRate`, `Optimization.momentRate_pos`, `Optimization.firstOrderKernel`, `Optimization.secondOrderKernel`, `Optimization.adamMoment1`, `Optimization.adamMoment2`, `Optimization.firstOrderMoment1`, `Optimization.firstOrderMoment2`, and convolution change-of-variables bridges (`Optimization.adamMoment1_eq_sub_conv`, `Optimization.adamMoment2_eq_sub_conv`, `Optimization.firstOrderMoment1_eq_sub_conv`, `Optimization.firstOrderMoment2_eq_sub_conv`).
- **Continuous bias-correction & adaptive drift**: `Optimization.adamEta`, `Optimization.adamEps`, `Optimization.adamNormalizedForce`, `Optimization.firstOrderNormalizedForce`, `Optimization.effectiveStep`, `Optimization.firstOrderDrift`, `Optimization.firstOrderDrift_eq_neg_eta_smul`.

**Literature-linked results**

- *theorem, close match* — Nonnegativity of scalar second moments, positivity of regularized adaptive denominators, fixed-point behavior at zero gradient, and step-norm bounds for isotropic Adam. (30 declarations; Kingma & Ba 2014)
- *theorem, related* — Regime classification, Jordan decomposition into nonnegative kernel parts, initial vanishing, and integral identities for continuous-time Adam moment convolutions and adaptive drift. (41 declarations; Reddi, Kale & Kumar 2019)

**Sources**: [Kingma & Ba 2014](https://arxiv.org/abs/1412.6980), *Adam: A Method for Stochastic Optimization*; [Polyak 1964](https://doi.org/10.1016/0041-5553(64)90137-5), *Some methods of speeding up the convergence of iteration methods*; [Reddi, Kale & Kumar 2019](https://arxiv.org/abs/1904.09237), *On the Convergence of Adam and Beyond*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Bregman Iterative Refinement and $\ell_p$ Divergence Sandwiches

`PaperLib.Optimization.FirstOrder.IterativeRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/IterativeRefinement.lean) · 34 public theorems · 5 definitions · 1,428 lines

This module formalizes the general Bregman iterative refinement framework of Adil–Kyng–Peng–Sachdeva (2019/2024) together with the coordinatewise and summed $\ell_p$ Bregman divergence sandwich and residual bounds of Adil–Peng–Sachdeva (2019, Lemma B.1) for $p \ge 2$:

1. **General Bregman iterative refinement**: defines `Optimization.bregmanLinearGap` and proves the single-step contraction `Optimization.iterRefinementStep_le`, the inductive trajectory bound `Optimization.iterRefinement_seq_le`, and the logarithmic iteration-count guarantee `Optimization.iterRefinement_iter_count_le`.
2. **$\ell_p$ Bregman divergence sandwich**: defines `Optimization.lpPowerSum` (bridged to `Convex.lpNorm` via `Optimization.lpPowerSum_eq_lpNorm_rpow`), `Optimization.lpPowerGrad`, and `Optimization.lpWeightedQuad`, and proves the scalar two-sided sandwich `Optimization.lpBregmanSandwich_scalar` and its finite-sum counterpart `Optimization.lpBregmanSandwich`.
3. **Residual function and model sandwich**: defines `Optimization.lpResidual`, proves the lower and upper decrement bounds `Optimization.lpResidual_le_sub` and `Optimization.sub_le_mul_lpResidual`, verifies the iterative-refinement model sandwich `Optimization.lpBregman_model_sandwich` with $\eta = 1 / (16 p)$, and instantiates the step contraction on `EuclideanSpace ℝ ι` (`Optimization.lpPowerSum_iterRefinementStep_le`).
4. **Non-vacuity and sharpness witnesses**: concrete `Fin 2` quadratic iterative refinement and $\ell_p$ scalar/residual witnesses.

**Main declarations**

- `Optimization.bregmanLinearGap`, `Optimization.bregmanLinearGap_def`, `Optimization.bregmanLinearGap_self`, `Optimization.bregmanLinearGap_add_right`.
- `Optimization.iterRefinementStep_le`, `Optimization.iterRefinementStep_gap_le`, `Optimization.iterRefinement_seq_le`, `Optimization.iterRefinement_iter_count_le`, `Optimization.iterRefinement_seq_eps_le`.
- `Optimization.lpPowerSum`, `Optimization.lpPowerSum_def`, `Optimization.lpPowerSum_nonneg`, `Optimization.lpPowerSum_zero`, `Optimization.lpPowerSum_neg`, `Optimization.lpPowerSum_smul`, `Optimization.lpPowerSum_eq_lpNorm_rpow`.
- `Optimization.lpPowerGrad`, `Optimization.lpPowerGrad_def`, `Optimization.lpPowerGrad_apply`, `Optimization.lpPowerGrad_zero`, `Optimization.lpPowerGrad_neg`.
- `Optimization.lpWeightedQuad`, `Optimization.lpWeightedQuad_def`, `Optimization.lpWeightedQuad_nonneg`, `Optimization.lpWeightedQuad_zero_right`, `Optimization.lpWeightedQuad_neg_right`, `Optimization.lpWeightedQuad_smul_right`.
- `Optimization.lpBregmanSandwich_scalar`, `Optimization.lpBregmanSandwich`.
- `Optimization.lpResidual`, `Optimization.lpResidual_def`, `Optimization.lpResidual_zero_right`, `Optimization.lpResidual_le_sub`, `Optimization.sub_le_mul_lpResidual`, `Optimization.lpBregman_model_sandwich`, `Optimization.lpPowerSum_iterRefinementStep_le`.
- `Optimization.iterRefinementStep_quadratic_fin2_witness`, `Optimization.lpBregmanSandwich_scalar_witnesses`, `Optimization.lpResidual_fin2_witness`.

**Sources**: [Ben-Tal & Nemirovski 2001](https://doi.org/10.1137/1.9780898718829), *Lectures on Modern Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*; [Adil, Kyng, Peng & Sachdeva 2019](https://doi.org/10.1137/1.9781611975482.86), *Iterative Refinement for l_p-norm Regression*


### Smooth Strongly and Weakly Convex 1-Jet Gap Interpolation

`PaperLib.Optimization.FirstOrder.JetGapInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/JetGapInterpolation.lean) · 26 public theorems · 4 definitions · 669 lines

Flags: 1 formalization caveat

Coordinate-free Taylor–Hendrickx–Glineur `1`-jet gap interpolation theory on arbitrary real inner product spaces (without completeness or finite-dimensionality assumptions), proved under standard Lean axioms: pairwise interpolation gap functionals on `1`-jets `E × ℝ × E` (`Optimization.smoothConvexGap`, `Optimization.smoothStrongConvexGap`), exact quadratic shift-and-scale equivalence (`μ < L`, allowing `μ < 0` weak convexity), gradient cocoercivity, Lipschitzness, single-valuedness, finite pointwise extension via `Convexity.StdSimplex`, global function-class characterizations, and `[Nontrivial E]` separation and parameter-sharpness witnesses.

**Main declarations**

- `Optimization.smoothConvexGap`, `Optimization.smoothConvexGap_def`, `Optimization.smoothConvexGap_self`, `Optimization.smoothStrongConvexGap`, `Optimization.smoothStrongConvexGap_def`, `Optimization.smoothStrongConvexGap_self`, `Optimization.smoothStrongConvexGap_zero_one`.
- `Optimization.rescaleSmoothStrongJet`, `Optimization.rescaleSmoothStrongJet_def`, `Optimization.unscaleSmoothStrongJet`, `Optimization.unscaleSmoothStrongJet_def`, `Optimization.unscaleSmoothStrongJet_rescaleSmoothStrongJet`, `Optimization.rescaleSmoothStrongJet_unscaleSmoothStrongJet`, `Optimization.smoothStrongConvexGap_eq_mul_smoothConvexGap`, `Optimization.smoothStrongConvexGap_nonneg_iff`.
- `Optimization.norm_sub_sq_le_inner_of_smoothConvexGap_nonneg`, `Optimization.norm_sub_le_of_smoothConvexGap_nonneg`, `Optimization.eq_of_smoothConvexGap_nonneg_of_fst_eq`, `Optimization.norm_sub_smul_le_of_smoothStrongConvexGap_nonneg`, `Optimization.norm_sub_le_of_smoothStrongConvexGap_nonneg`, `Optimization.eq_of_smoothStrongConvexGap_nonneg_of_fst_eq`.
- `Optimization.exists_extension_smoothConvexGap`, `Optimization.exists_extension_smoothStrongConvexGap`, `Optimization.smoothStrongConvexGap_quadratic_lower_bound`, `Optimization.forall_smoothConvexGap_nonneg_iff`, `Optimization.forall_smoothStrongConvexGap_nonneg_iff`, `Optimization.forall_smoothStrongConvexGap_nonneg_iff_hasLipschitzGrad`.
- `Optimization.smoothStrongConvexGap_half_mul_norm_sq`, `Optimization.exists_nontrivial_smoothConvexGap_interpolation_separation`, `Optimization.exists_nontrivial_smoothStrongConvexGap_witnesses`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Taylor, Hendrickx & Glineur 2016](https://doi.org/10.1007/s10107-016-1009-3), *Smooth strongly convex interpolation and exact worst-case performance of first-order methods*


### Kantorovich–Schweitzer Inequalities and Steepest-Descent Contraction Rates

`PaperLib.Optimization.FirstOrder.KantorovichRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/KantorovichRate.lean) · 30 public theorems · 1 definitions · 762 lines

Weighted discrete Kantorovich and Schweitzer inequalities, self-adjoint operator Kantorovich bounds on real inner product spaces, exact-line-search quadratic steepest-descent contraction rates (Kantorovich; Nocedal–Wright), range-restricted positive-semidefinite contraction over degenerately curved subspaces, positive-eigenvalue extraction, and tightness witnesses.

**Main declarations**

- **Kantorovich ratio & discrete bounds**: `Optimization.kantorovichRatio`, `Optimization.kantorovichRatio_def`, `Optimization.kantorovichRatio_one`, `Optimization.kantorovichRatio_nonneg`, `Optimization.kantorovichRatio_lt_one`, `Optimization.kantorovichRatio_le_one`, `Optimization.kantorovichRatio_inv`, `Optimization.kantorovichRatio_mono`, `Optimization.one_sub_four_mul_div_sq_eq_kantorovichRatio`, `Optimization.weighted_schweitzer_add_div_le`, `Optimization.weighted_schweitzer_pow_three_le`, `Optimization.weighted_kantorovich_mul_div_le`, `Optimization.weighted_kantorovich_pow_three_le`.
- **Self-adjoint operator Kantorovich bounds**: `Optimization.operator_schweitzer_le`, `Optimization.operator_kantorovich_le`, `Optimization.operator_schweitzer_symm_le`, `Optimization.operator_kantorovich_symm_le`.
- **Steepest-descent contraction & range restriction**: `Optimization.inner_sub_smul_apply_self`, `Optimization.inner_exactSteepestStep_eq`, `Optimization.isExactLineSearchStep_quadratic_steepest`, `Optimization.quadratic_steepestDescent_kantorovich_le`, `Optimization.ker_eq_orthogonal_range`, `Optimization.apply_starProjection_range`, `Optimization.inner_starProjection_range`, `Optimization.starProjection_range_sub_smul_apply`, `Optimization.range_quadratic_steepestDescent_kantorovich_le`, `Optimization.exists_pos_eigenvalue_bounds_on_range`, `Optimization.exists_pos_eigenvalue_bounds_of_posSemidef`, `Optimization.posSemidef_steepestDescent_kantorovich_le`.
- **Tightness witnesses**: `Optimization.exists_finTwo_kantorovich_equality`, `Optimization.exists_finThree_degenerate_kantorovich_equality`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Polyak 1963](https://doi.org/10.1016/0041-5553(63)90382-3), *Gradient methods for the minimisation of functionals*


### Variance-Reduced Accelerated Finite-Sum Optimization: Fixed-Epoch Katyusha

`PaperLib.Optimization.FirstOrder.Katyusha` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/Katyusha.lean) · 52 public theorems · 17 definitions · 1,333 lines

Allen-Zhu's fixed-epoch Katyusha algorithm for minimizing a smooth strongly convex finite-sum objective `F(x) = n⁻¹ ∑_{i < n} f_i(x)` on a real Hilbert space `H`, where each component `f_i` is convex and `L`-smooth (`HasLipschitzGrad L (f i) (g i)`) and `F` is `μ`-strongly convex with `0 < μ ≤ L`.

**Main declarations**

- `TauCeti.finiteSumObj`, `TauCeti.finiteSumGrad`, `TauCeti.convexOn_finiteSumObj`, `TauCeti.hasLipschitzGrad_finiteSumObj`, `TauCeti.sub_le_norm_grad_sq_div_two_mul_of_strongConvexOn`, `TauCeti.existsUnique_isMinOn_finiteSumObj_of_strongConvexOn`: finite-sum objective, gradient, smoothness, Polyak–Łojasiewicz suboptimality bound, and Hilbert-space minimizer uniqueness.
- `TauCeti.katyushaTau1`, `TauCeti.katyushaAlpha`, `TauCeti.katyushaTheta`, `TauCeti.katyushaWeightSum`, `TauCeti.katyushaOracleCalls`, `TauCeti.katyushaEpochs`: deterministic Katyusha schedule parameters, oracle call counts, and epoch-count formula.
- `TauCeti.katyushaGradEst`, `TauCeti.katyushaStep`, `TauCeti.katyushaInner`, `TauCeti.katyushaEpoch`, `TauCeti.katyushaState`, `TauCeti.katyushaSnapshot`, `TauCeti.katyushaMeasure`, `TauCeti.katyushaStateEnergy`, `TauCeti.katyushaEnergy`: variance-reduced gradient estimator, inner/outer recursions, finite uniform product measure on `Fin S → Fin m → Fin n`, and Lyapunov energies.
- `TauCeti.katyushaGradEst_avg_eq`, `TauCeti.katyushaGradEst_variance_le`, `TauCeti.katyushaStep_expected_potential_le`, `TauCeti.katyushaEpoch_expected_energy_le`, `TauCeti.katyushaEnergy_succ_le`: unbiasedness, Bregman variance reduction, one-step expected potential bound, and one-epoch `(1 + τ₁)⁻¹` geometric contraction.
- `TauCeti.katyusha_expected_suboptimality_le`, `TauCeti.katyusha_expected_suboptimality_le_grad_sq`, `TauCeti.katyusha_grad_tail_prob_le`, `TauCeti.katyusha_grad_tail_prob_le_of_grad_sq`, `TauCeti.katyushaOracleCalls_two_mul_le`, `TauCeti.katyushaOracleCalls_two_mul_le_of_exp_le`, `TauCeti.exists_nontrivial_katyusha_witness`: `S`-epoch linear convergence, Markov residual tail guarantees, `O((n + √(n L / μ)) log(…))` oracle complexity, and concrete `ℝ` quadratic witness.

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Allen-Zhu 2017](https://doi.org/10.1145/3055399.3055448), *Katyusha: the first direct acceleration of stochastic gradient methods*


### Weighted $\ell_1 - \alpha \ell_2$ Regularizer and Proximal Operator: Foundations

`PaperLib.Optimization.FirstOrder.L1MinusL2.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/L1MinusL2/Basic.lean) · 30 public theorems · 7 definitions · 368 lines

Flags: 1 formalization caveat

Foundational definitions and algebraic properties of the weighted $\ell_1 - \alpha \ell_2$ difference-of-norms penalty `Optimization.l1SubL2`, its proximal objective `Optimization.l1SubL2ProxObj`, its set-valued proximal map `Optimization.l1SubL2ProxSet`, and Lou and Yan's three-regime closed-form proximal operator `Optimization.l1SubL2Prox` on `EuclideanSpace ℝ ι` over a finite index type `ι`.

**Main declarations**

- `Optimization.l1SubL2`, `Optimization.l1SubL2_def`, `Optimization.l1SubL2_zero`, `Optimization.l1SubL2_neg`, `Optimization.l1SubL2_smul_of_nonneg`, `Optimization.l1SubL2_single`, `Optimization.one_sub_mul_l1Norm_le_l1SubL2`, `Optimization.one_sub_mul_norm_le_l1SubL2`, `Optimization.l1SubL2_nonneg`, `Optimization.l1SubL2_eq_zero_iff_of_lt_one`, `Optimization.l1Norm_eq_norm_iff_l0Norm_le_one`, `Optimization.l1SubL2_one_eq_zero_iff`.
- `Optimization.l1SubL2ProxObj`, `Optimization.l1SubL2ProxObj_def`, `Optimization.l1SubL2ProxSet`, `Optimization.l1SubL2ProxSet_def`, `Optimization.mem_l1SubL2ProxSet_iff`.
- `Optimization.IsArgmaxAbsIdx`, `Optimization.argmaxAbsIdx`, `Optimization.abs_argmaxAbsIdx_eq_pi_norm`, `Optimization.l1SubL2ProxAt`, `Optimization.l1SubL2Prox`, `Optimization.l1SubL2Prox_of_beta_lt`, `Optimization.l1SubL2Prox_of_between`, `Optimization.l1SubL2Prox_of_le`.

**Literature-linked results**

- *theorem, exact match* — Nonnegativity for alpha &lt;= 1, norm sandwich bounds, positive homogeneity, definiteness for alpha &lt; 1, and 1-sparse characterization at alpha = 1 for the l_1 - alpha l_2 functional. (13 declarations; Yin, Lou, He & Xin 2015)
- *theorem, exact match* — Supremum-norm attainment by argmaxAbsIdx and explicit regime formulas for Lou and Yan's three-branch proximal operator. (17 declarations; Lou & Yan 2018)

**Sources**: [Yin, Lou, He & Xin 2015](https://doi.org/10.1137/140952363), *Minimization of l_{1-2} for Compressed Sensing*; [Lou & Yan 2018](https://doi.org/10.1007/s10915-017-0463-2), *Fast L1-L2 Minimization via a Proximal Operator*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Weighted $\ell_1 - \alpha \ell_2$ Proximal Operator: Optimality and Dual Bounds

`PaperLib.Optimization.FirstOrder.L1MinusL2.Optimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/L1MinusL2/Optimality.lean) · 20 public theorems · 0 definitions · 982 lines

Global optimality, uniqueness and tie-multiplicity structure, and dual residual bounds for Lou and Yan's three-regime closed-form proximal operator `Optimization.l1SubL2Prox` of the weighted $\ell_1 - \alpha \ell_2$ penalty on `EuclideanSpace ℝ ι` over a finite index type `ι`.

**Main declarations**

- Case 1 ($\beta < \|x\|_\infty$): `Optimization.softThreshold_ne_zero_of_beta_lt`, `Optimization.norm_softThreshold_pos_of_beta_lt`, `Optimization.l1SubL2ProxObj_sub_of_beta_lt`, `Optimization.isMinOn_l1SubL2ProxObj_of_beta_lt`, `Optimization.eq_l1SubL2Prox_of_isMinOn_of_beta_lt`.
- Case 2 ($(1 - \alpha)\beta < \|x\|_\infty \le \beta$): `Optimization.l1SubL2ProxObj_sub_of_between`, `Optimization.isMinOn_l1SubL2ProxObj_of_between`, `Optimization.eq_l1SubL2ProxAt_of_isMinOn_of_between_lt`, `Optimization.mem_l1SubL2ProxSet_iff_of_between_eq`.
- Case 3 ($\|x\|_\infty \le (1 - \alpha)\beta$): `Optimization.l1SubL2ProxObj_sub_zero_of_le`, `Optimization.isMinOn_l1SubL2ProxObj_of_le`, `Optimization.eq_zero_of_isMinOn_of_le`.
- Unified optimality, soft-thresholding limit, dual residual bounds, and `Fin 2` witnesses: `Optimization.isMinOn_l1SubL2ProxObj`, `Optimization.l1SubL2Prox_mem_l1SubL2ProxSet`, `Optimization.nonempty_l1SubL2ProxSet`, `Optimization.l1SubL2Prox_zero_weight`, `Optimization.pi_norm_sub_div_le_of_mem_l1SubL2ProxSet`, `Optimization.norm_sub_div_le_of_mem_l1SubL2ProxSet`, `Optimization.exists_l1SubL2Prox_three_regimes_fin2`, `Optimization.exists_l1SubL2Prox_tie_multiplicity_fin2`.

**Literature-linked results**

- *theorem, exact match* — Complete three-regime global optimality, uniqueness and boundary tie-multiplicity characterization, soft-thresholding limit at alpha = 0, and dual residual bounds for the l_1 - alpha l_2 proximal operator. (20 declarations; Lou & Yan 2018)

**Sources**: [Lou & Yan 2018](https://doi.org/10.1007/s10915-017-0463-2), *Fast L1-L2 Minimization via a Proximal Operator*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*


### Limited-Memory BFGS Two-Loop Recursion

`PaperLib.Optimization.FirstOrder.LBFGS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/LBFGS.lean) · 36 public theorems · 7 definitions · 493 lines

Flags: 1 formalization caveat

Exact formulation and algebraic-spectral theory of the Limited-Memory BFGS (L-BFGS) two-loop recursion over arbitrary finite index types `ι` (`[Fintype ι] [DecidableEq ι]`), bridging Nocedal's matrix-free two-loop vector evaluation directly with iterated inverse BFGS matrix updates from `PaperLib.Optimization.FirstOrder.QuasiNewton`.

**Main declarations**

- `Optimization.lbfgsScaleGamma`, `Optimization.lbfgsInvMatrix`, `Optimization.lbfgsTwoLoop`, `Optimization.lbfgsBackwardAlphas`, `Optimization.lbfgsForwardSweep`, `Optimization.lbfgsDir`, `Optimization.lbfgsPushPair`: adaptive diagonal Hessian scaling $\gamma = s^\top y / y^\top y$, iterated inverse BFGS matrix fold, two-loop recursion, explicit backward/forward sweep decomposition, scaled L-BFGS search direction, and bounded-memory queue update.
- `Optimization.lbfgsTwoLoop_eq_lbfgsInvMatrix_mulVec`, `Optimization.lbfgsInvMatrix_reverse_mulVec_eq_lbfgsTwoLoop`, `Optimization.lbfgsTwoLoop_eq_lbfgsForwardSweep`: exact equivalence between the two-loop recursion, the explicit two-pass sweep, and the dense iterated `bfgsInvUpdate` matrix product.
- `Optimization.isSymm_lbfgsInvMatrix`, `Optimization.posDef_lbfgsInvMatrix`, `Optimization.posDef_lbfgsInvMatrix_scaled`, `Optimization.lbfgsInvMatrix_mulVec_head`, `Optimization.dotProduct_neg_lbfgsTwoLoop_lt_zero`, `Optimization.dotProduct_lbfgsDir_lt_zero`: symmetry preservation, hereditary positive definiteness under strict curvature `0 < y ⬝ᵥ s`, most-recent secant identity, and guaranteed strict descent for nonzero gradients.
- `Optimization.exists_finTwo_lbfgsTwoLoop_witness`, `Optimization.exists_finTwo_nonpos_curvature_lbfgs_ascent`: concrete `Fin 2` two-step L-BFGS verification and non-positive-curvature ascent counterexample.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Nocedal 1980](https://doi.org/10.1090/s0025-5718-1980-0572855-7), *Updating Quasi-Newton Matrices with Limited Storage*; [Liu & Nocedal 1989](https://doi.org/10.1007/bf01589116), *On the limited memory BFGS method for large scale optimization*


### Leave-One-Out Contraction, Incoherence-Regularized GPM Basin, and Random Guess Bounds

`PaperLib.Optimization.FirstOrder.LeaveOneOut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/LeaveOneOut.lean) · 16 public theorems · 5 definitions · 863 lines

Continuation of `PaperLib.Optimization.FirstOrder.PhaseSynchronization` covering:

1. **Adversarial column-correlation witness, basin contraction, LOO bounds, and uniform guess**: Zero-coordinate adversarial perturbation inside $B(z_s, \varepsilon \|z_s\|)$, basin modulus lower bounds and Lipschitz/phase-aligned contraction on `Optimization.gpmBasin`, leave-one-out `Optimization.zeroRowCol` perturbation bounds, and expected squared phase-distance bound $\le 2 n$ under `Optimization.uniformTorusMeasure`.
2. **General leave-one-out contraction principle**: Abstract leave-one-out meta-theorem on `Optimization.leaveOneOutBasin` in metric and complete metric spaces, geometric convergence to fixed points, and a concrete nontrivial $\mathbb{R}^2$ witness with discontinuous outer dynamics.

**Main declarations**

- `Optimization.exists_ball_mulVec_apply_eq_zero_of_large_col`, `Optimization.exists_hermitian_zeroDiag_ball_mulVec_eq_zero`, `Optimization.gpmBasin`, `Optimization.norm_mulVec_gt_half_of_mem_gpmBasin`, `Optimization.norm_gpmStep_sub_le_of_mem_gpmBasin`, `Optimization.phaseSyncDist_gpmStep_le_of_mem_gpmBasin`, `Optimization.norm_sub_zeroRowCol_mulVec_le`, `Optimization.phaseSyncDist_gpmStep_zeroRowCol_step_le`, `Optimization.uniformTorusMeasure`, `Optimization.integral_phaseSyncDist_sq_uniformTorusMeasure_le`.
- `Optimization.leaveOneOutBasin`, `Optimization.leaveOneOut_contraction`, `Optimization.leaveOneOut_cauchySeq_tendsto`, `Optimization.exists_leaveOneOut_r2_witness`.

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhong & Boumal 2018](https://doi.org/10.1137/17m1122025), *Near-Optimal Bounds for Phase Synchronization*; [Ma, Wang, Chi & Chen 2019](https://doi.org/10.1007/s10208-019-09429-9), *Implicit Regularization in Nonconvex Statistical Estimation: Gradient Descent Converges Linearly for Phase Retrieval, Matrix Completion, and Blind Deconvolution*


### Limited-Memory BFGS Compact Representation, Uniform Spectral Bounds, and Shifted Woodbury

`PaperLib.Optimization.FirstOrder.LimitedMemoryBFGS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/LimitedMemoryBFGS.lean) · 41 public theorems · 14 definitions · 1,293 lines

Flags: 1 formalization caveat

Matrix-theoretic foundations for Limited-Memory BFGS (L-BFGS) over arbitrary finite index types `ι` (`[Fintype ι] [DecidableEq ι]`) and memory sizes `m : ℕ`:

1. **Recursive L-BFGS matrices**: initial scaling `Optimization.lbfgsInitScale`, primal and inverse recursive L-BFGS operators `Optimization.lbfgsPrimal` and `Optimization.lbfgsInv`, hereditary positive definiteness (`posDef_lbfgsPrimal`, `posDef_lbfgsInv`), and exact inverse duality (`inv_lbfgsPrimal`).
2. **Compact representation (Byrd–Nocedal–Schnabel)**: pair matrices `lbfgsMatS`, `lbfgsMatY`, `lbfgsMatL`, `lbfgsMatD`, compact factors `lbfgsCompactU` and `lbfgsCompactM`, compact L-BFGS matrix `lbfgsCompact`, invertibility of the `(2m) × (2m)` middle matrix (`isUnit_lbfgsCompactM`), and exact equivalence with the recursive formulation (`lbfgsCompact_eq_lbfgsPrimal`).
3. **Uniform spectral bounds (Byrd–Hansen–Nocedal–Singer)**: trace upper bound (`trace_lbfgsPrimal_le`), Rayleigh upper bound (`dotProduct_lbfgsPrimal_mulVec_le`), determinant lower bound (`det_lbfgsPrimal_ge`), two-sided Loewner bounds (`lbfgsPrimal_loewner_bounds`), memory-uniform Loewner bounds (`lbfgsPrimal_loewner_bounds_of_le`), and curvature bounds from Loewner-bounded secant operators (`curvature_bounds_of_loewner`).
4. **Shifted compact L-BFGS, Woodbury identities, and outer-product assembly**: shifted middle matrix `lbfgsShiftedJ`, shifted factorization (`lbfgsCompact_sub_smul_one`), Woodbury inversion of `B - α I` (`inv_lbfgsCompact_sub_smul_one`) and of `(B - α I)⁻¹ + D_j` (`inv_inv_lbfgsCompact_sub_add_diag`), rank-one outer-product assembly of `Sᵀ Y`, `Sᵀ S`, `Yᵀ Y`, and diagonal-weighted products (`lbfgsMatS_transpose_mul_lbfgsMatY`, `lbfgsMatS_transpose_mul_diagonal_mul_lbfgsMatY`), plus binary-mask coordinate splitting (`lbfgsMaskWeight`, `lbfgsMatS_transpose_mul_diagonal_mask_mul_lbfgsMatY`).
5. **Concrete `Fin 2` witnesses**: non-vacuity and sharpness witnesses verifying the compact-primal identity, positive definiteness, uniform Loewner bounds, and shifted Woodbury inversion.

**Main declarations**

- `Optimization.lbfgsInitScale`, `Optimization.lbfgsPrimal`, `Optimization.lbfgsInv`, `Optimization.posDef_lbfgsPrimal`, `Optimization.posDef_lbfgsInv`, `Optimization.inv_lbfgsPrimal`.
- `Optimization.lbfgsMatS`, `Optimization.lbfgsMatY`, `Optimization.lbfgsMatL`, `Optimization.lbfgsMatD`, `Optimization.lbfgsCompactU`, `Optimization.lbfgsCompactM`, `Optimization.lbfgsCompact`, `Optimization.isUnit_lbfgsCompactM`, `Optimization.lbfgsCompact_eq_lbfgsPrimal`.
- `Optimization.trace_lbfgsPrimal_le`, `Optimization.dotProduct_lbfgsPrimal_mulVec_le`, `Optimization.det_lbfgsPrimal_ge`, `Optimization.lbfgsPrimal_loewner_bounds`, `Optimization.lbfgsPrimal_loewner_bounds_of_le`, `Optimization.curvature_bounds_of_loewner`.
- `Optimization.lbfgsShiftedJ`, `Optimization.lbfgsCompact_sub_smul_one`, `Optimization.inv_lbfgsCompact_sub_smul_one`, `Optimization.inv_inv_lbfgsCompact_sub_add_diag`, `Optimization.lbfgsMatS_transpose_mul_lbfgsMatY`, `Optimization.lbfgsMatS_transpose_mul_lbfgsMatS`, `Optimization.lbfgsMatY_transpose_mul_lbfgsMatY`, `Optimization.lbfgsMatS_transpose_mul_diagonal_mul_lbfgsMatY`, `Optimization.lbfgsMaskWeight`, `Optimization.lbfgsMatS_transpose_mul_diagonal_mask_mul_lbfgsMatY`.
- `Optimization.exists_finTwo_lbfgs_witness`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Liu & Nocedal 1989](https://doi.org/10.1007/bf01589116), *On the limited memory BFGS method for large scale optimization*; [Byrd, Nocedal & Schnabel 1994](https://doi.org/10.1007/bf01582063), *Representations of quasi-Newton matrices and their use in limited memory methods*; [Byrd, Hansen, Nocedal & Singer 2016](https://doi.org/10.1137/140954362), *A Stochastic Quasi-Newton Method for Large-Scale Optimization*


### Linear Minimization Oracles, Norm-Ball Duality, and Momentum Buffers

`PaperLib.Optimization.FirstOrder.LinearMinimization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/LinearMinimization/Basic.lean) · 33 public theorems · 7 definitions · 606 lines

Linear minimization oracle (LMO) solution sets `PaperLib.Optimization.lmoSolutionSet`, algebraic set operations (empty set, singletons, negation, positive/nonnegative scaling), dual-norm attainment characterizations on closed norm balls `PaperLib.NormedSpace.normUnitBall p`, Euclidean uniqueness away from zero, and discrete momentum-buffer / LMO optimization trajectories (`PaperLib.Optimization.MomentumMode`, `PaperLib.Optimization.momentumStep`, `PaperLib.Optimization.momentumBuffer`, `PaperLib.Optimization.effectiveDirection`, `PaperLib.Optimization.IsLmoTrajectory`).

**Main declarations**

- `PaperLib.Optimization.lmoSolutionSet`, `PaperLib.Optimization.lmoSolutionSet_def`, `PaperLib.Optimization.mem_lmoSolutionSet_iff`, `PaperLib.Optimization.lmoSolutionSet_subset`, `PaperLib.Optimization.linearModel_le_of_mem_lmoSolutionSet`, `PaperLib.Optimization.lmoSolutionSet_empty`, `PaperLib.Optimization.lmoSolutionSet_singleton`, `PaperLib.Optimization.lmoSolutionSet_zero`, `PaperLib.Optimization.lmoSolutionSet_neg`, `PaperLib.Optimization.lmoSolutionSet_neg_dir`, `PaperLib.Optimization.lmoSolutionSet_smul_pos`, `PaperLib.Optimization.lmoSolutionSet_smul_nonneg`, `PaperLib.Optimization.lmoSolutionSet_smul_dir_pos`.
- `PaperLib.Optimization.lmoSolutionSet_normUnitBall`, `PaperLib.Optimization.mem_lmoSolutionSet_normUnitBall_iff`, `PaperLib.Optimization.lmoSolutionSet_normUnitBall_nonempty`, `PaperLib.Optimization.lmoSolutionSet_const_mul_normUnitBall`, `PaperLib.Optimization.mem_lmoSolutionSet_normUnitBall_self`, `PaperLib.Optimization.eq_neg_inv_norm_smul_of_mem_lmoSolutionSet_norm`, `PaperLib.Optimization.lmoSolutionSet_normUnitBall_self_of_ne_zero`.
- `PaperLib.Optimization.MomentumMode`, `PaperLib.Optimization.momentumStep`, `PaperLib.Optimization.momentumStep_def`, `PaperLib.Optimization.momentumBuffer`, `PaperLib.Optimization.momentumBuffer_def`, `PaperLib.Optimization.momentumBuffer_zero`, `PaperLib.Optimization.momentumBuffer_succ`, `PaperLib.Optimization.effectiveDirection`, `PaperLib.Optimization.effectiveDirection_def`, `PaperLib.Optimization.effectiveDirection_none`, `PaperLib.Optimization.effectiveDirection_heavyBall`, `PaperLib.Optimization.effectiveDirection_approxNesterov`, `PaperLib.Optimization.IsLmoTrajectory`, `PaperLib.Optimization.isLmoTrajectory_def`, `PaperLib.Optimization.isLmoTrajectory_iff`, `PaperLib.Optimization.IsLmoTrajectory.exists_step`.
- `PaperLib.Optimization.exists_lmo_witness_euclidean_fin_two`: concrete `EuclideanSpace ℝ (Fin 2)` witness verifying `lmoSolutionSet`, negation duality, Euclidean uniqueness (and `m = 0` sharpness), non-uniqueness of the $\ell_1$-ball LMO, nonemptiness sharpness in `lmoSolutionSet_smul_nonneg`, and a two-step heavy-ball `IsLmoTrajectory`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*; [Polyak 1964](https://doi.org/10.1016/0041-5553(64)90137-5), *Some methods of speeding up the convergence of iteration methods*; [Harchaoui, Juditsky & Nemirovski 2014](https://doi.org/10.1007/s10107-014-0778-9), *Conditional gradient algorithms for norm-regularized smooth convex optimization*


### Linear Minimization Oracles on Minkowski Sums and Conic Dual Balls

`PaperLib.Optimization.FirstOrder.LinearMinimization.ConicCombination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/LinearMinimization/ConicCombination.lean) · 8 public theorems · 0 definitions · 221 lines

Minkowski-sum decomposition of linear minimization oracle (LMO) solution sets, conic-combination LMO characterization on dual norm balls `PaperLib.NormedSpace.normUnitBall (PaperLib.NormedSpace.dualNorm q)` where `q x = ∑ i ∈ s, α i * PaperLib.NormedSpace.dualNorm (p i) x`, binary specializations, and conic-combination LMO optimization trajectories (`PaperLib.Optimization.IsLmoTrajectory`).

**Main declarations**

- `PaperLib.Optimization.lmoSolutionSet_add`, `PaperLib.Optimization.lmoSolutionSet_finset_sum_smul`, `PaperLib.Optimization.lmoSolutionSet_finset_sum_smul_pos`: Minkowski-sum and weighted finite-sum decompositions of `PaperLib.Optimization.lmoSolutionSet`.
- `PaperLib.Optimization.lmoSolutionSet_dualNorm_finset_sum`, `PaperLib.Optimization.sum_smul_mem_lmoSolutionSet_dualNorm_finset_sum`, `PaperLib.Optimization.lmoSolutionSet_dualNorm_add_smul`, `PaperLib.Optimization.add_smul_mem_lmoSolutionSet_dualNorm`: LMO sets and membership for conic combinations of dual norm balls.
- `PaperLib.Optimization.isLmoTrajectory_sum_smul`: lifting component-wise norm-ball LMO trajectories to a `PaperLib.Optimization.IsLmoTrajectory` on the conic dual norm ball.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*; [Boyd, Schiebinger & Recht 2017](https://doi.org/10.1137/15m1035793), *The Alternating Descent Conditional Gradient Method for Sparse Inverse Problems*; [Harchaoui, Juditsky & Nemirovski 2014](https://doi.org/10.1007/s10107-014-0778-9), *Conditional gradient algorithms for norm-regularized smooth convex optimization*


### Smoothness and Adjoint Structure of Linear-Operator Quadratics

`PaperLib.Optimization.FirstOrder.LinearOperatorQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/LinearOperatorQuadratic.lean) · 6 public theorems · 0 definitions · 128 lines

Convexity, Hilbert-adjoint quadratic identities, Fréchet differentiability, and global Lipschitz-gradient smoothness (`TauCeti.HasLipschitzGrad`) for squared-norm quadratic functionals `x ↦ ‖T x‖ ^ 2` induced by a bounded linear operator `T : E →L[ℝ] F` between real inner product spaces (and real Hilbert spaces when forming the Hilbert-space adjoint `T.adjoint`). All results are proved under standard Lean axioms.

**Main declarations**

- `Optimization.convexOn_norm_sq_clm`: global convexity of `x ↦ ‖T x‖ ^ 2` on `Set.univ` for any continuous linear operator `T : E →L[ℝ] F` between real inner product spaces.
- `Optimization.norm_sq_clm_eq_inner_adjoint`: adjoint quadratic form identity `‖T x‖ ^ 2 = ⟪T.adjoint (T x), x⟫_ℝ`.
- `Optimization.inner_adjoint_comp_self_nonneg`: positive semidefiniteness `0 ≤ ⟪T.adjoint (T x), x⟫_ℝ` of the normal operator `T.adjoint ∘L T`.
- `Optimization.inner_adjoint_comp_comm`: symmetry `⟪T.adjoint (T x), y⟫_ℝ = ⟪x, T.adjoint (T y)⟫_ℝ` of `T.adjoint ∘L T`.
- `Optimization.hasFDerivAt_norm_sq_clm`: global Fréchet differentiability of `x ↦ ‖T x‖ ^ 2` with Riesz gradient `(2 : ℝ) • T.adjoint (T x)`.
- `Optimization.hasLipschitzGrad_norm_sq_clm`: coordinate-free `(2 * ‖T‖ ^ 2)`-Lipschitz gradient smoothness `TauCeti.HasLipschitzGrad (2 * ‖T‖ ^ 2)` of `x ↦ ‖T x‖ ^ 2`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Brezis 2011](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Nesterov 2012](https://doi.org/10.1007/s10107-012-0629-5), *Gradient methods for minimizing composite functions*


### Hilbert-Space Rademacher Differentiability and Bochner FTC for Lipschitz Curves

`PaperLib.Optimization.FirstOrder.LipschitzCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/LipschitzCurve.lean) · 9 public theorems · 0 definitions · 539 lines

Reusable infinite-dimensional calculus for Lipschitz curves taking values in an arbitrary complete real inner product space `H` (without finite-dimensionality or separability assumptions on `H`), proved under standard Lean axioms:

1. **Hilbert-space Rademacher theorem on intervals** (`LipschitzOnWith.ae_differentiableAt_of_mem_Ioo_hilbert`, `LipschitzWith.ae_differentiableAt_hilbert`): every `K`-Lipschitz curve `γ : ℝ → H` on `Set.Icc a b` is Fréchet/line differentiable almost everywhere on `Set.Ioo a b` with `‖deriv γ t‖ ≤ K`, proved via separable closed-span reduction, countable Hilbert-basis coordinate differentiation, Bessel's inequality in `ℓ²`, Pettis measurability (`TauCeti.aestronglyMeasurable_iff_forall_inner`), scalar absolute-continuity integration, and the Banach-space Lebesgue differentiation theorem (`IntervalIntegrable.ae_hasDerivAt_integral`).
2. **Bochner integrability and Fundamental Theorem of Calculus** (`LipschitzOnWith.intervalIntegrable_deriv_hilbert`, `LipschitzOnWith.integral_deriv_eq_sub_hilbert`): for any curve `γ : ℝ → H` that is `K`-Lipschitz on `Set.uIcc a b`, `deriv γ` is Bochner interval-integrable on `a..b` and `∫ t in a..b, deriv γ t = γ b - γ a`.
3. **Locally Lipschitz rays and scalar-majorized derivative bounds** (`InnerProductSpace.ae_differentiableAt_of_locally_lipschitzOn_Ioi`, `InnerProductSpace.norm_deriv_le_of_norm_sub_le_abs_sub_mul`): almost-everywhere differentiability on `Set.Ioi t₀` via countable exhaustion by compact subintervals, and a pointwise norm bound `‖deriv γ t‖ ≤ |φ'| * M` in any real seminormed space under majorization `‖γ s - γ t‖ ≤ |φ s - φ t| * M` on `Set.Ioi t₀`.
4. **Infinite-dimensional `ℓ²(ℕ, ℝ)` witnesses** (`InnerProductSpace.lipschitzOnWith_one_sin_single_l2`, `InnerProductSpace.integral_deriv_sin_single_l2`, `InnerProductSpace.lipschitzOnWith_one_abs_single_l2`, `InnerProductSpace.ae_differentiableAt_abs_single_l2`, `InnerProductSpace.not_differentiableAt_zero_abs_single_l2`): positive Bochner FTC witness and pointwise non-differentiability sharpness witness on `lp (fun _ : ℕ ↦ ℝ) 2`.

**Main declarations**

- `LipschitzOnWith.ae_differentiableAt_of_mem_Ioo_hilbert`
- `LipschitzWith.ae_differentiableAt_hilbert`
- `LipschitzOnWith.intervalIntegrable_deriv_hilbert`
- `LipschitzOnWith.integral_deriv_eq_sub_hilbert`
- `InnerProductSpace.ae_differentiableAt_of_locally_lipschitzOn_Ioi`
- `InnerProductSpace.norm_deriv_le_of_norm_sub_le_abs_sub_mul`
- `InnerProductSpace.lipschitzOnWith_one_sin_single_l2`
- `InnerProductSpace.integral_deriv_sin_single_l2`
- `InnerProductSpace.lipschitzOnWith_one_abs_single_l2`
- `InnerProductSpace.ae_differentiableAt_abs_single_l2`
- `InnerProductSpace.not_differentiableAt_zero_abs_single_l2`

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Brezis 2011](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Local Polyak–Łojasiewicz Convergence for Gradient Flow and Gradient Descent

`PaperLib.Optimization.FirstOrder.LocalPLBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/LocalPLBall.lean) · 11 public theorems · 0 definitions · 1,431 lines

Local Polyak–Łojasiewicz (PŁ) convergence theory on closed Euclidean balls around an initialization for smooth non-negative objectives `F : E → ℝ` on proper real inner product spaces (following Chatterjee's local PŁ trapping method and its discrete-time gradient descent counterpart):

1. **Smoothness of gradients on open domains**: `Optimization.contDiffOn_gradient` extracts `ContDiffOn ℝ m (∇ F) U` from `ContDiffOn ℝ (m + 1) F U` on an open subset `U ⊆ E`.
2. **Continuous-time local PŁ convergence (Chatterjee's method)**:
- `Optimization.localPolyakLojasiewicz_gradientFlow_of_trajectory`: along any solution `φ` of `φ' = -∇ F ∘ φ` on `[0, ∞)` remaining in `closedBall x₀ r` where `F ≥ 0` and `α * F x ≤ ‖∇ F x‖ ^ 2`, we have `F (φ t) ≤ F x₀ * Real.exp (-α * t)`, convergence to a limit `xStar ∈ closedBall x₀ r` with `F xStar = 0`, and `‖φ t - xStar‖ ≤ r * Real.exp (-α * t / 2)` when `4 * F x₀ ≤ r ^ 2 * α`.
- `Optimization.localPolyakLojasiewicz_gradientFlow_of_conserved`: general invariant-predicate formulation where `P : E → Prop` holds along finite-horizon trajectories in `ball x₀ (2 * r)` starting at `x₀` and the local PŁ bound `α * F x ≤ ‖∇ F x‖ ^ 2` holds on `closedBall x₀ r ∩ {x | P x}`.
- `Optimization.localPolyakLojasiewicz_gradientFlow`: global existence, uniqueness, ball trapping, exponential objective decay, and exponential trajectory convergence for `C²` objectives on `Metric.ball x₀ (2 * r)` when `4 * F x₀ ≤ r ^ 2 * α` (including the stationary boundary case `F x₀ = 0`).
- `Optimization.localPolyakLojasiewicz_gradientFlow_sInf`: infimum-ratio formulation matching the canonical local PŁ ratio `sInf { ‖∇ F x‖ ^ 2 / F x | x ∈ closedBall x₀ r ∧ F x ≠ 0 }`.
- `Optimization.localPolyakLojasiewicz_gradientFlow_on_invariant`: closed-subspace invariant refinement where `∇ F x ∈ V` on `ball x₀ (2 * r)` and the local PŁ lower bound holds on `closedBall x₀ r ∩ (x₀ +ᵥ V)`.
3. **Discrete-time local PŁ convergence for gradient descent**:
- `Optimization.localPolyakLojasiewicz_gradientDescent_of_lipschitz`: under local smoothness `‖∇ F x - ∇ F y‖ ≤ L * ‖x - y‖` on `closedBall x₀ (2 * r)` and `16 * F x₀ ≤ r ^ 2 * α`, for every stepsize `0 < η` satisfying `η ≤ 1 / L`, `η * G ≤ r`, and `η * α ≤ 2`, the iterates `x_{k+1} = x_k - η • ∇ F x_k` remain in `closedBall x₀ r`, decay geometrically `F (x_k) ≤ (1 - η * α / 2) ^ k * F x₀`, and converge to `xStar ∈ closedBall x₀ r` with `F xStar = 0`.
- `Optimization.localPolyakLojasiewicz_gradientDescent`: `C²`-neighborhood existence of `η₀ > 0` yielding the same conclusions for all `η ∈ Set.Ioo 0 η₀`.
4. **Non-vacuity and sharpness witnesses**: quadratic decay witnesses for gradient flow and gradient descent together with an explicit non-convex escape counterexample showing that the radius condition `4 * F x₀ ≤ r ^ 2 * α` cannot be dropped.

**Main declarations**

- `Optimization.contDiffOn_gradient`
- `Optimization.localPolyakLojasiewicz_gradientFlow_of_trajectory`
- `Optimization.localPolyakLojasiewicz_gradientFlow_of_conserved`
- `Optimization.localPolyakLojasiewicz_gradientFlow`
- `Optimization.localPolyakLojasiewicz_gradientFlow_sInf`
- `Optimization.localPolyakLojasiewicz_gradientFlow_on_invariant`
- `Optimization.localPolyakLojasiewicz_gradientDescent_of_lipschitz`
- `Optimization.localPolyakLojasiewicz_gradientDescent`
- `Optimization.localPolyakLojasiewicz_gradientFlow_witness`
- `Optimization.not_localPolyakLojasiewicz_without_radius_witness`
- `Optimization.localPolyakLojasiewicz_gradientDescent_witness`

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Polyak 1963](https://doi.org/10.1016/0041-5553(63)90382-3), *Gradient methods for the minimisation of functionals*; [Karimi, Nutini & Schmidt 2016](https://doi.org/10.1007/978-3-319-46128-1_50), *Linear Convergence of Gradient and Proximal-Gradient Methods Under the Polyak-Łojasiewicz Condition*


### Local Polyak–Łojasiewicz Conditions, Negative-Definite Exterior Saddles, and Quadratic Growth

`PaperLib.Optimization.FirstOrder.LocalPolyakLojasiewicz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/LocalPolyakLojasiewicz.lean) · 42 public theorems · 5 definitions · 783 lines

This module develops local Polyak–Łojasiewicz (PL) geometry on real Hilbert spaces, the strengthened local PL condition with compact local-minimum sets and strictly negative-definite exterior critical points (`IsLocalPLCirc`), and exterior quadratic growth outside a bounded ball (`HasQuadraticGrowthOutside`).

**Main declarations**

- **Local minimum set**: `Optimization.localMinSet`, `Optimization.globalMin_subset_localMinSet`, and `Optimization.gradient_eq_zero_of_mem_localMinSet`.
- **Local Polyak–Łojasiewicz condition**: `Optimization.IsLocallyPolyakLojasiewicz`, constancy along connected components of the local minimum set (`Optimization.IsLocallyPolyakLojasiewicz.eq_on_connectedComponentIn`), global optimality of local minima under connectedness (`Optimization.IsLocallyPolyakLojasiewicz.isMinOn_of_connected`), and implication from the global PL condition (`Optimization.IsLocallyPolyakLojasiewicz.of_global`).
- **Local PL condition with negative-definite exterior saddles**: `Optimization.IsLocalPLCirc`, implication to local PL (`Optimization.IsLocalPLCirc.isLocallyPolyakLojasiewicz`), and strict negative definiteness of the Hessian at exterior critical points (`Optimization.IsLocalPLCirc.negDef_outside`).
- **Exterior quadratic growth**: `Optimization.HasQuadraticGrowthOutside`, boundedness of the reference set (`Optimization.HasQuadraticGrowthOutside.subset_closedBall`), distance lower bound (`Optimization.HasQuadraticGrowthOutside.sub_le_infDist`), coercivity (`Optimization.HasQuadraticGrowthOutside.coercive`), and cocompact divergence on proper spaces (`Optimization.HasQuadraticGrowthOutside.tendsto_cocompact`).
- **Witnesses and sharpness**: the radial quartic potential `Optimization.mexicanHat` on Euclidean and finite-dimensional Hilbert spaces (`Optimization.isLocalPLCirc_mexicanHat`, `Optimization.hasQuadraticGrowthOutside_mexicanHat`, `Optimization.not_convex_localMinSet_mexicanHat`), and the flat quartic counterexample (`Optimization.not_isLocallyPolyakLojasiewicz_quartic`, `Optimization.not_isLocalPLCirc_quartic`).

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Polyak 1963](https://doi.org/10.1016/0041-5553(63)90382-3), *Gradient methods for the minimisation of functionals*; [Drusvyatskiy & Lewis 2018](https://doi.org/10.1287/moor.2017.0889), *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*; [Karimi, Nutini & Schmidt 2016](https://doi.org/10.1007/978-3-319-46128-1_50), *Linear Convergence of Gradient and Proximal-Gradient Methods Under the Polyak-Łojasiewicz Condition*


### Log-Scaled Performance Profiles and Moré–Wild Data Profiles

`PaperLib.Optimization.FirstOrder.LogProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/LogProfile.lean) · 54 public theorems · 9 definitions · 619 lines

Flags: 3 formalization caveats

Base-2 logarithmic Dolan–Moré performance profiles with finite failure capping (`β * r_max`) and Moré–Wild simplex-gradient-normalized data profiles (linear and base-2 logarithmic), built on `MonotoneEquation.minSolverCost`, `MonotoneEquation.perfRatio`, and `MonotoneEquation.perfProfile`.

**Main declarations**

- Maximum ratio: `maxSolvedPerfRatio`, `one_le_maxSolvedPerfRatio`, `maxSolvedPerfRatio_pos`, `div_minSolverCost_le_maxSolvedPerfRatio`, `exists_eq_maxSolvedPerfRatio`, `le_maxSolvedPerfRatio_of_exists`, `maxSolvedPerfRatio_le`.
- Capped ratio: `cappedPerfRatio`, `cappedPerfRatio_of_solves`, `cappedPerfRatio_of_not_solves`, `one_le_cappedPerfRatio`, `cappedPerfRatio_pos`, `cappedPerfRatio_le_cap`, `cappedPerfRatio_le_maxSolvedPerfRatio_of_solves`, `maxSolvedPerfRatio_lt_cappedPerfRatio_of_not_solves`.
- Log profile: `logPerfProfile`, `logPerfProfile_nonneg`, `logPerfProfile_le_one`, `logPerfProfile_mono`, `logPerfProfile_eq_perfProfile_two_rpow`, `logPerfProfile_zero_eq`, `logPerfProfile_at_log_max_eq_successRate`, `logPerfProfile_eq_one_of_ge_cap`.
- Moré–Wild data profiles: `dataRatio`, `dataProfile`, `dataProfile_mono`, `dataProfile_le_successRate`, `dataProfile_eq_successRate_of_forall_le`, `dataProfile_eq_successRate_of_sup'_le`, `logDataProfile`, `logDataProfile_eq_card_filter_logb`, `logDataProfile_mono`, `logDataProfile_eq_successRate_of_forall_logb_le`.
- `Fin 2` witnesses & sharpness: `maxSolvedPerfRatio_fin2_witness`, `logPerfProfile_fin2_witness`, `logPerfProfile_beta_one_sharpness`, `dataProfile_fin2_witness`.

**Sources**: [Conn, Scheinberg & Vicente 2009](https://doi.org/10.1137/1.9780898718768), *Introduction to Derivative-Free Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Dolan & Moré 2002](https://doi.org/10.1007/s101070100263), *Benchmarking optimization software with performance profiles*; [Moré & Wild 2009](https://doi.org/10.1137/080724083), *Benchmarking Derivative-Free Optimization Algorithms*


### Tangent Majorants, Quadratic Majorization, and Subspace Majorize–Minimize

`PaperLib.Optimization.FirstOrder.MajorizeMinimize` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MajorizeMinimize.lean) · 33 public theorems · 6 definitions · 1,189 lines

Paper-independent theory of Majorization–Minimization (MM) algorithms on sets, real Hilbert spaces, and finite-dimensional Euclidean spaces:

1. **Tangent majorants and closure calculus**: `Optimization.IsTangentMajorant`, conic and additive closure (sums, scalar offsets, nonnegative scaling, finite sums), domination monotonicity, and abstract one-step and iterative MM descent.
2. **Isotropic descent-lemma majorant and constant-stepsize gradient descent**: `Optimization.isoMajorant` ($Q_\mu$), the Lipschitz-gradient descent lemma establishing `IsTangentMajorant` (`Optimization.isTangentMajorant_isoMajorant`), one-step sufficient decrease, asymptotic stationarity ($\sum \|\nabla \Phi(x_n)\|^2 < \infty$ and $\nabla \Phi(x_n) \to 0$) on general real Hilbert spaces, and finite-length KL convergence in finite dimensions (`Optimization.summable_sub_and_tendsto_of_gd_kl`).
3. **Anisotropic matrix quadratic majorants and subspace MM optimality**: `Optimization.quadMajorant` ($Q_A$) and `Optimization.subspaceMMUpdate` ($T_{\mathrm{MM}}$) via the Hermitian spectral Moore–Penrose pseudoinverse `Matrix.hermitianPseudoInverse`, Loewner monotonicity, column-rank-free normal equations, exact subspace minimization and quadratic decrease, and specializations to full-space ($D = 1$) and 1D steepest ($D = [-g_0]$) updates.
4. **Coercive boundedness and Chouzenoux–Jezierska–Pesquet–Talbot (2013) Subspace MM KL convergence**: cocompact-level-set boundedness (`Optimization.isBounded_of_tendsto_cocompact_antitone`) and global finite-length convergence of subspace MM (`Optimization.summable_sub_and_tendsto_of_subspaceMM_kl`).
5. **Non-vacuity and sharpness witnesses**: 2D anisotropic convergence and sharpness of the gradient-inclusion condition $-g(x_n) \in \mathrm{ran}\, D_n$.

**Main declarations**

- `Optimization.IsTangentMajorant`, `Optimization.isTangentMajorant_def`, `Optimization.isTangentMajorant_iff`, `Optimization.IsTangentMajorant.add`, `Optimization.IsTangentMajorant.const_add`, `Optimization.IsTangentMajorant.smul`, `Optimization.IsTangentMajorant.sum`, `Optimization.IsTangentMajorant.mono`, `Optimization.IsTangentMajorant.descent`, `Optimization.IsTangentMajorant.antitone`.
- `Optimization.isoMajorant`, `Optimization.isoMajorant_def`, `Optimization.isoMajorant_self`, `Optimization.isTangentMajorant_isoMajorant`, `Optimization.descent_of_isTangentMajorant_isoMajorant`, `Optimization.tendsto_grad_zero_of_gd`, `Optimization.summable_sub_and_tendsto_of_gd_kl`.
- `Optimization.quadMajorant`, `Optimization.quadMajorant_def`, `Optimization.quadMajorant_self`, `Optimization.isTangentMajorant_quadMajorant_mono`, `Optimization.subspaceMMUpdate`, `Optimization.subspaceMMUpdate_def`, `Optimization.posSemidef_subspaceGram`, `Optimization.subspaceGram_mul_hermitianPseudoInverse_mul`, `Optimization.subspaceMMUpdate_normal_eq`, `Optimization.isMinOn_subspaceMMUpdate`, `Optimization.subspaceMMUpdate_quadMajorant_eq`, `Optimization.subspaceMMUpdate_full_eq`, `Optimization.isUniqueMin_quadMajorant_full`, `Optimization.subspaceMMUpdate_steepest_eq`.
- `Optimization.isBounded_of_tendsto_cocompact_antitone`, `Optimization.summable_sub_and_tendsto_of_subspaceMM_kl`.
- `Optimization.exists_subspaceMM_anisotropic_convergence_witness`, `Optimization.exists_subspaceMM_not_tendsto_without_grad_in_range`.

**Sources**: [Lange 2016](https://doi.org/10.1137/1.9781611974409), *MM Optimization Algorithms*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Hunter & Lange 2004](https://doi.org/10.1198/0003130042836), *A Tutorial on MM Algorithms*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*; [Jacobson & Fessler 2007](https://doi.org/10.1109/tip.2007.904387), *An Expanded Theoretical Treatment of Iteration-Dependent Majorize-Minimize Algorithms*


### Embedded Submanifold Normal Cones, Compact Uniformized KL, and Discrete Convergence

`PaperLib.Optimization.FirstOrder.ManifoldDiscreteKL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/ManifoldDiscreteKL.lean) · 12 public theorems · 0 definitions · 705 lines

This module connects embedded submanifold differential geometry, Fréchet and limiting variational analysis, Bolte–Sabach–Teboulle compact uniformized Kurdyka–Łojasiewicz (`KL`) theory, and discrete Łojasiewicz convergence rates:

1. **Submanifold normal cones and projected gradients** (`namespace VariationalAnalysis`): every covector on a real normed space vanishing on `submanifoldTangentSubspace` of a `C^r` (`1 ≤ r`) embedded submanifold `Z ⊆ E` lies in `frechetNormalCone Z y` and `limitingNormalCone Z y`. In real Hilbert spaces, vectors matching `fderiv ℝ g y` on the tangent subspace give Fréchet and limiting subgradients of `(g · : EReal) + charIndicator Z`.
2. **Compact uniformized KL along monotone sequences** (`namespace VariationalAnalysis`): along any nonincreasing sequence in a compact set `K` where `φ` is finite, continuous, and locally KL, the `ω`-limit set `Ω = {z | MapClusterPt z atTop x}` is compact, nonempty, contained in `K`, and constant-valued, yielding a uniformized `SatisfiesSubdiffKLOn` neighborhood entered eventually.
3. **Global finite-length convergence and concave-exponent trichotomy** (`namespace Optimization`): under sufficient descent and relative subgradient error bounds on a compact set in a Banach space, iterates have finite length and converge to a critical point in `K`, together with the finite-termination, R-linear, and polynomial convergence rate trichotomy parameterized by the concave KL exponent `θ_SU ∈ (0, 1]`, plus a non-degenerate unit-circle witness.

**Public declarations** (extracted from source; the module docstring lists none)

`orthogonal_mem_frechetNormalCone_of_isEmbeddedSubmanifold`, `orthogonal_mem_limitingNormalCone_of_isEmbeddedSubmanifold`, `projGradient_mem_frechetSubdiff_charIndicator_add`, `projGradient_mem_frechetSubdiff_add_charIndicator`, `projGradient_mem_limitingSubdiff_charIndicator_add`, `projGradient_mem_limitingSubdiff_add_charIndicator`, `hasLocalSubdiffKLAt_of_isSubdiffKLFun`, `exists_uniform_subdiffKL_of_isCompact_critical`, `discrete_compact_kl_convergence`, `discrete_kl_polynomial_rate_of_exponent`, `hasSubdiffLojasiewiczAt_polynomial_rate_of_exponent`, `discrete_compact_kl_convergence_witness`

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*; [Bolte, Sabach & Teboulle 2013](https://doi.org/10.1007/s10107-013-0701-9), *Proximal alternating linearized minimization for nonconvex and nonsmooth problems*; [Attouch & Bolte 2007](https://doi.org/10.1007/s10107-007-0133-5), *On the convergence of the proximal algorithm for nonsmooth functions involving analytic features*


### Matrix Cocoercivity and Inverse-Weighted Baillon–Haddad Inequalities

`PaperLib.Optimization.FirstOrder.MatrixCocoercivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MatrixCocoercivity.lean) · 4 public theorems · 0 definitions · 341 lines

Cocoercivity of gradients for convex `L`-matrix-smooth functions on finite-dimensional Euclidean spaces, extending the scalar Baillon–Haddad Bregman inequality to positive-definite matrix curvatures `L : Matrix ι ι ℝ`.

**Main declarations**

- `Optimization.norm_grad_sub_sq_le_two_mul_bregman`: scalar Hilbert-space Baillon–Haddad Bregman inequality `‖g x - g y‖ ^ 2 ≤ 2 * L * (f x - f y - ⟪g y, x - y⟫)` for convex `L`-smooth functions (`0 ≤ L`).
- `Optimization.IsMatrixSmooth.half_weightedNorm_inv_grad_sub_sq_le_bregman`: matrix-weighted Baillon–Haddad Bregman inequality `(1 / 2) * ‖g x - g y‖_{L⁻¹} ^ 2 ≤ f x - f y - ⟪g y, x - y⟫` for convex `L`-matrix-smooth functions with positive-definite `L`.
- `Optimization.IsMatrixSmooth.weightedNorm_inv_grad_sub_sq_le_inner_grad_sub`: symmetric matrix cocoercivity `‖g x - g y‖_{L⁻¹} ^ 2 ≤ ⟪g x - g y, x - y⟫` for convex `L`-matrix-smooth functions with positive-definite `L`.
- `Optimization.IsMatrixSmooth.toEuclideanLin_half_weightedNorm_sq`: quadratic witness showing that `x ↦ (1 / 2) * ‖x‖_L ^ 2` with gradient `L x` is `L`-matrix-smooth for every positive semidefinite matrix `L`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Baillon & Haddad 1977](https://doi.org/10.1007/bf03007664), *Quelques propriétés des opérateurs angle-bornés et n-cycliquement monotones*


### Matrix Smoothness and Block-Diagonal Spectral Upper Bounds

`PaperLib.Optimization.FirstOrder.MatrixSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MatrixSmoothness.lean) · 13 public theorems · 2 definitions · 608 lines

Matrix-valued smoothness (`Optimization.IsMatrixSmooth`) on finite-dimensional Euclidean spaces, bridges to coordinate-free `L`-smoothness (`TauCeti.HasLipschitzGrad`), the weighted self-bounding gradient inequality at global minimizers, and Nesterov's block-diagonal spectral inequalities for positive semidefinite matrices.

**Main declarations**

- `Optimization.IsMatrixSmooth`, `Optimization.isMatrixSmooth_def`, `Optimization.isMatrixSmooth_iff`: matrix-valued smoothness with respect to a positive semidefinite matrix `L : Matrix ι ι ℝ`.
- `Optimization.IsMatrixSmooth.apply_le_add_inner_add_div_maxEigenvalue_norm_sq`, `Optimization.IsMatrixSmooth.hasLipschitzGrad_maxEigenvalue_of_convexOn`, and `Optimization.isMatrixSmooth_of_hasLipschitzGrad`: bridges between matrix smoothness and scalar smoothness.
- `Optimization.IsMatrixSmooth.weighted_norm_grad_sq_le_two_mul_sub_of_isMin`: weighted self-bounding gradient inequality `g(x)ᵀ W g(x) ≤ 2 λ_max(W^{1/2} L W^{1/2}) (f(x) - f(x*))` for positive diagonal weights `W`.
- `Matrix.PosSemidef.maxEigenvalue_submatrix_le` and `Matrix.PosSemidef.maxEigenvalue_le_sum_submatrix`: Nesterov's block-diagonal spectral sandwich `max_i λ_max(M_{ii}) ≤ λ_max(M) ≤ ∑_i λ_max(M_{ii})` for positive semidefinite block matrices.
- `Optimization.exists_isMatrixSmooth_quadratic_witness`: non-vacuity witness.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Nesterov 2012](https://doi.org/10.1137/100802001), *Efficiency of Coordinate Descent Methods on Huge-Scale Optimization Problems*


### Shifted Secant Operators, Mean Hessian Matrices, and Rayleigh Pencil Bounds

`PaperLib.Optimization.FirstOrder.MeanHessian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MeanHessian.lean) · 25 public theorems · 2 definitions · 759 lines

This module develops the rank-one shifted secant operator and symmetric mean Hessian matrix associated with a strongly convex function whose gradient is Lipschitz continuous, proved under standard Lean axioms without assuming second-order differentiability. Given a real inner product space `E`, scalars `μ ≤ L`, and vectors `u, v : E` satisfying the shifted cocoercivity inequality `‖v - μ • u‖ ^ 2 ≤ (L - μ) * ⟪v - μ • u, u⟫_ℝ`, the rank-one perturbation `Optimization.secantOperator μ u v` of `μ • id` is self-adjoint, maps `u` to `v`, and has Rayleigh quotient trapped in `[μ, L]`. Applying Baillon–Haddad cocoercivity to the quadratically shifted potential `z ↦ f z - μ / 2 * ‖z‖ ^ 2` yields the Hilbert-space and finite-dimensional symmetric matrix forms of the Mean Hessian Theorem, together with spectral norm (`L2Operator`) bounds for symmetric matrix pencils and non-`C²` / non-convex sharpness witnesses.

**Main declarations**

- `Optimization.secantOperator`, `Optimization.secantOperator_def`, `Optimization.secantOperator_apply`, `Optimization.inner_secantOperator_left`, `Optimization.secantOperator_eq_target`, `Optimization.le_inner_secantOperator_self`, `Optimization.inner_secantOperator_self_le`.
- `Optimization.inner_grad_sub_smul_nonneg`, `Optimization.norm_grad_sub_smul_sq_le`, `Optimization.secantOperator_hasGradientAt_eq`, `Optimization.exists_secantOperator_of_strongConvexOn`.
- `Optimization.meanHessianMatrix`, `Optimization.meanHessianMatrix_def`, `Optimization.meanHessianMatrix_apply`, `Optimization.isSymm_meanHessianMatrix`, `Optimization.isHermitian_meanHessianMatrix`, `Optimization.toEuclideanLin_meanHessianMatrix_apply`, `Optimization.posSemidef_meanHessianMatrix_sub_smul`, `Optimization.posSemidef_smul_sub_meanHessianMatrix`, `Optimization.toEuclideanLin_meanHessianMatrix_sub`, `Optimization.exists_meanHessianMatrix_of_hasGradientAt`, `Optimization.exists_meanHessianMatrix`.
- `Optimization.l2_opNorm_le_max_abs_of_rayleigh_sandwich`, `Optimization.l2_opNorm_one_sub_smul_le`, `Optimization.l2_opNorm_sub_smul_le`.
- `Optimization.piecewiseQuad_meanHessian_witness`, `Optimization.not_exists_posSemidef_secant_neg_half_norm_sq`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Baillon & Haddad 1977](https://doi.org/10.1007/bf03007664), *Quelques propriétés des opérateurs angle-bornés et n-cycliquement monotones*


### Mean-Squared $(L_0, L_1)$-Smoothness and Exponential Moment Growth

`PaperLib.Optimization.FirstOrder.MeanSquaredSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MeanSquaredSmoothness.lean) · 22 public theorems · 1 definitions · 1,119 lines

Stochastic symmetric $(\mathcal{L}_0, \mathcal{L}_1)$-smoothness for random vector fields `g : Ω → E → E` on a real inner product space `E` measured in an arbitrary dual norm `StrongDual ℝ F` induced by a continuous linear equivalence `e : E ≃L[ℝ] F` (via `NonsmoothOptimization.dualOfInner e`). Under `[IsProbabilityMeasure μ]`, Grönwall integration along line segments yields the exponential growth bound on local second moments and the quadratic exponential increment estimate of Chen et al. (2023).

**Main declarations (`namespace Optimization`)**

- **Elementary scalar bounds**: `Optimization.exp_sub_one_sq_le_four_thirds_mul_sq_exp_twelve_sq`, `Optimization.sq_add_le_three_halves_sq_add_three_sq`.
- **Mean-squared relaxed gradient Lipschitzness**: `Optimization.IsMeanSquaredRelaxedGradLipschitz` (`_def`, `_iff`, `.nonneg_left`, `.nonneg_right`, `.continuous`, `.aestronglyMeasurable`, `.memLp_segment_sSup`, `.memLp_dualOfInner`, `.integrable_sq_dualOfInner`, `.integrable_sq_diff`, `.integrable_sq_rhs`, `.integral_sub_sq_le`, `.mono`) and constructors `Optimization.isMeanSquaredRelaxedGradLipschitz_of_pointwise`, `Optimization.isMeanSquaredRelaxedGradLipschitz_of_const`, `Optimization.isMeanSquaredRelaxedGradLipschitz_of_lipschitz`.
- **Exponential second-moment & increment bounds**: `Optimization.IsMeanSquaredRelaxedGradLipschitz.norm_l2_le_mul_exp`, `Optimization.IsMeanSquaredRelaxedGradLipschitz.integral_norm_sq_le_exp`.
- **Non-vacuity & sharpness witnesses**: `Optimization.exists_isMeanSquaredRelaxedGradLipschitz_bernoulli_witness`, `Optimization.exists_isMeanSquaredRelaxedGradLipschitz_exp_witness`.

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bauschke, Bolte & Teboulle 2016](https://doi.org/10.1287/moor.2016.0817), *A Descent Lemma Beyond Lipschitz Gradient Continuity: First-Order Methods Revisited and Applications*


### Finite-Population Without-Replacement Mini-Batch Variance

`PaperLib.Optimization.FirstOrder.MiniBatchVariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MiniBatchVariance.lean) · 6 public theorems · 1 definitions · 313 lines

Uniform probability law for sampling `B` indices without replacement from a finite population of size `M` (`TauCeti.Probability.sampleWithoutReplacement`), permutation invariance, unbiasedness of the mini-batch sample mean on Banach spaces, and the exact finite-population variance identity and upper bound on real inner product spaces.

**Main declarations**

- `Optimization.withoutReplacementBatchLaw`, `Optimization.withoutReplacementBatchLaw_eq_uniformOn`, `Optimization.isProbabilityMeasure_withoutReplacementBatchLaw`.
- `Optimization.integral_withoutReplacementBatchLaw_mean`.
- `Optimization.integral_withoutReplacementBatchLaw_norm_sub_sq_eq`, `Optimization.integral_withoutReplacementBatchLaw_norm_sub_sq_le`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bottou, Curtis & Nocedal 2018](https://doi.org/10.1137/16m1080173), *Optimization Methods for Large-Scale Machine Learning*; [Nemirovski, Juditsky, Lan & Shapiro 2009](https://doi.org/10.1137/070704277), *Robust Stochastic Approximation Approach to Stochastic Programming*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*


### Minorization-Maximization Convergence and Finite Inf/Sup Directional Derivatives

`PaperLib.Optimization.FirstOrder.MinorizationMaximization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MinorizationMaximization.lean) · 20 public theorems · 3 definitions · 618 lines

General topological and normed-space foundations for minorization-maximization (MM) algorithms maximizing an objective `f : E → ℝ` over a constraint set `S : Set E` via tangent minorizers `g : E → E → ℝ`:

1. **Minorizers, MM sequences, and directional stationarity**: `Optimization.IsMinorizerOn`, `Optimization.IsMMSequence`, and `Optimization.IsDirectionalStationaryOn`.
2. **Monotonicity and compact cluster-point optimality**: monotone ascent along MM iterates (`Optimization.monotone_comp_isMMSequence`), objective convergence on compact domains (`Optimization.tendsto_comp_isMMSequence_of_isCompact`), existence of cluster points (`Optimization.exists_mapClusterPt_of_isCompact`), and surrogate maximization at every cluster point (`Optimization.isMaxOn_surrogate_of_mapClusterPt`, valid in any topological space).
3. **Directional-derivative and stationarity transfer**: identification of `HasRightDirDerivAt` with `PaperLib.Optimization.rightDirectionalDeriv` (`Optimization.HasRightDirDerivAt.rightDirectionalDeriv_eq`) and with `TauCeti.rightDirDeriv` for convex functions (`Optimization.HasRightDirDerivAt.rightDirDeriv_eq_of_convexOn`), transfer of surrogate maximality on convex constraint sets to directional stationarity of `f` (`Optimization.isDirectionalStationaryOn_of_isMaxOn_of_hasRightDirDerivAt`), and equality of Fréchet derivatives at a point of tangent dominance (`Optimization.fderiv_eq_of_eventually_le_of_eq`).
4. **Finite infimum/supremum directional-derivative calculus**: active-index formulas for `HasRightDirDerivAt` of `s.inf'` and `s.sup'` of Fréchet differentiable families (`Optimization.hasRightDirDerivAt_finset_inf'_of_hasFDerivAt`, `Optimization.hasRightDirDerivAt_finset_sup'_of_hasFDerivAt`) and invariance under shared pointwise values and derivatives (`Optimization.hasRightDirDerivAt_finset_inf'_eq_of_fderiv_eq`, `Optimization.hasRightDirDerivAt_finset_sup'_eq_of_fderiv_eq`).
5. **Non-convergence without uniqueness**: an oscillating 1D MM sequence between two symmetric optima showing that full-sequence convergence can fail without uniqueness (`Optimization.exists_isMMSequence_nonconvergent_witness`).

**Main declarations**

- `Optimization.IsMinorizerOn`, `Optimization.isMinorizerOn_def`, `Optimization.isMinorizerOn_iff`, `Optimization.IsMMSequence`, `Optimization.isMMSequence_def`, `Optimization.isMMSequence_iff`, `Optimization.IsDirectionalStationaryOn`, `Optimization.isDirectionalStationaryOn_def`, `Optimization.isDirectionalStationaryOn_iff`.
- `Optimization.monotone_comp_isMMSequence`, `Optimization.tendsto_comp_isMMSequence_of_isCompact`, `Optimization.exists_mapClusterPt_of_isCompact`, `Optimization.isMaxOn_surrogate_of_mapClusterPt`.
- `Optimization.HasRightDirDerivAt.rightDirectionalDeriv_eq`, `Optimization.HasRightDirDerivAt.rightDirDeriv_eq_of_convexOn`, `Optimization.isDirectionalStationaryOn_iff_of_hasRightDirDerivAt`, `Optimization.isDirectionalStationaryOn_of_isMaxOn_of_hasRightDirDerivAt`, `Optimization.fderiv_eq_of_eventually_le_of_eq`.
- `Optimization.hasRightDirDerivAt_finset_inf'_of_hasFDerivAt`, `Optimization.hasRightDirDerivAt_finset_inf'_eq_of_fderiv_eq`, `Optimization.hasRightDirDerivAt_finset_sup'_of_hasFDerivAt`, `Optimization.hasRightDirDerivAt_finset_sup'_eq_of_fderiv_eq`.
- `Optimization.exists_isMMSequence_nonconvergent_witness`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Hunter & Lange 2004](https://doi.org/10.1198/0003130042836), *A Tutorial on MM Algorithms*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### Bregman Mirror Descent, Online Regret, and Relative-Smoothness Convergence

`PaperLib.Optimization.FirstOrder.MirrorDescent.BregmanMirrorConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MirrorDescent/BregmanMirrorConvergence.lean) · 45 public theorems · 5 definitions · 1,098 lines

Canonical convergence theory for Bregman mirror descent, online mirror descent, and Bregman proximal gradient (NoLips) on arbitrary real normed spaces `E` with dual norm `‖·‖` on `StrongDual ℝ E`.

**Main declarations**

- **Three-point identity and generalized Pythagorean inequality**: `Optimization.MirrorDescent.bregman_threePoint_identity`, `Optimization.MirrorDescent.bregman_threePoint_identity_of_hasFDerivAt`, `Optimization.MirrorDescent.bregman_threePoint_identity_inner`, `Optimization.MirrorDescent.bregman_threePoint_identity_bilin`, `Optimization.MirrorDescent.bregmanProjection`, `Optimization.MirrorDescent.bregman_generalized_pythagorean`, `Optimization.MirrorDescent.bregman_generalized_pythagorean_bregmanProjection`.
- **Composite three-point and one-step mirror-descent inequalities**: `Optimization.MirrorDescent.bregman_threePoint_prox_ineq`, `Optimization.MirrorDescent.IsProxMirrorStep`, `Optimization.MirrorDescent.proxMirrorStep_oneStep_ineq`, `Optimization.MirrorDescent.proxMirrorStep_oneStep_ineq_div`.
- **Online mirror descent regret and deterministic subgradient convergence**: `Optimization.MirrorDescent.onlineMirrorDescent_linear_regret_le`, `Optimization.MirrorDescent.onlineMirrorDescent_regret_le`, `Optimization.MirrorDescent.onlineMirrorDescent_regret_sqrt_le`, `Optimization.MirrorDescent.subgradMirrorDescent_avg_rate_of_step`, `Optimization.MirrorDescent.subgradMirrorDescent_avg_rate`, `Optimization.MirrorDescent.subgradMirrorDescent_avg_rate_of_bound`.
- **Bauschke–Bolte–Teboulle–Lu relative smoothness and relative strong convexity**: `Optimization.MirrorDescent.IsRelativelySmooth`, `Optimization.MirrorDescent.IsRelativelyStronglyConvex`, `Optimization.MirrorDescent.isRelativelySmooth_iff_isRelativelySmoothOn`, `Optimization.MirrorDescent.isRelativelySmooth_iff_bregman_le`, `Optimization.MirrorDescent.isRelativelyStronglyConvex_iff_bregman_ge`, `Optimization.MirrorDescent.IsBregmanProxGradStep`, `Optimization.MirrorDescent.bregmanProxGrad_oneStep_descent`, `Optimization.MirrorDescent.bregmanProxGrad_monotone`, `Optimization.MirrorDescent.relSmooth_bregmanProxGrad_invT_rate`, `Optimization.MirrorDescent.relStrongConvex_linear_rate`, `Optimization.MirrorDescent.relStrongConvex_obj_linear_rate`.
- **Positive and sharpness witnesses**: `Optimization.MirrorDescent.isRelativelySmooth_half_norm_sq`, `Optimization.MirrorDescent.isRelativelyStronglyConvex_half_norm_sq`, `Optimization.MirrorDescent.exists_relSmooth_quartic_witness`, `Optimization.MirrorDescent.not_isRelativelyStronglyConvex_half_sq_of_gt`, `Optimization.MirrorDescent.exists_bregmanProxGrad_linear_rate_sharp_witness`, `Optimization.MirrorDescent.exists_proxMirrorStep_nontrivial_witness`.

**Literature-linked results**

- *theorem, close match* — Bregman three-point identity, generalized Pythagorean inequality, composite three-point proximal inequality, and O(1/sqrt(T)) regret and ergodic subgradient convergence of mirror descent. (23 declarations; Beck & Teboulle 2003)
- *theorem, exact match* — Bregman descent lemma characterization of relative smoothness, monotone objective decrease, O(1/T) sublinear convergence of NoLips, and quartic relative-smoothness witness. (10 declarations; Bauschke, Bolte & Teboulle 2016)
- *theorem, exact match* — Relative strong-convexity characterizations and global linear convergence rate of Bregman proximal gradient under relative smoothness and relative strong convexity. (12 declarations; Lu, Freund & Nesterov 2018)

**Sources**: [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*; [Lu, Freund & Nesterov 2018](https://doi.org/10.1137/16m1099546), *Relatively Smooth Convex Optimization by First-Order Methods, and Applications*; [Bauschke, Bolte & Teboulle 2016](https://doi.org/10.1287/moor.2016.0817), *A Descent Lemma Beyond Lipschitz Gradient Continuity: First-Order Methods Revisited and Applications*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Entropic Mirror Descent, Multiplicative Weights (Hedge), and Nemirovski Mirror-Prox

`PaperLib.Optimization.FirstOrder.MirrorDescent.EntropicMirrorProx` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MirrorDescent/EntropicMirrorProx.lean) · 53 public theorems · 8 definitions · 1,414 lines

Canonical theory for entropic mirror descent on the $\ell^1$ probability simplex, closed-form multiplicative-weights (Hedge / exponentiated gradient) regret bounds, and Nemirovski's Bregman Mirror-Prox algorithm for Lipschitz monotone operators and convex–concave saddle-point problems.

**Main declarations**

- **$\ell^1$ simplex, negative entropy, and Pinsker $1$-strong convexity**: `Optimization.MirrorDescent.simplexL1`, `Optimization.MirrorDescent.simplexL1_def`, `Optimization.MirrorDescent.mem_simplexL1_iff`, `Optimization.MirrorDescent.simplexL1Int`, `Optimization.MirrorDescent.simplexL1Int_def`, `Optimization.MirrorDescent.mem_simplexL1Int_iff`, `Optimization.MirrorDescent.simplexL1Int_subset_simplexL1`, `Optimization.MirrorDescent.coord_le_one_of_mem_simplexL1`, `Optimization.MirrorDescent.convex_simplexL1`, `Optimization.MirrorDescent.isClosed_simplexL1`, `Optimization.MirrorDescent.isCompact_simplexL1`, `Optimization.MirrorDescent.simplexL1Barycenter`, `Optimization.MirrorDescent.simplexL1Barycenter_def`, `Optimization.MirrorDescent.simplexL1Barycenter_apply`, `Optimization.MirrorDescent.simplexL1Barycenter_mem_simplexL1Int`, `Optimization.MirrorDescent.simplexL1Barycenter_mem_simplexL1`, `Optimization.MirrorDescent.mem_simplexL1_iff_mem_stdSimplex`, `Optimization.MirrorDescent.mem_simplexL1_iff_mem_probSimplex`, `Optimization.MirrorDescent.simplexNegEntropy`, `Optimization.MirrorDescent.simplexNegEntropy_def`, `Optimization.MirrorDescent.simplexNegEntropy_eq_negEntropy`, `Optimization.MirrorDescent.simplexNegEntropy_le_zero`, `Optimization.MirrorDescent.neg_log_card_le_simplexNegEntropy`, `Optimization.MirrorDescent.continuous_simplexNegEntropy`, `Optimization.MirrorDescent.hasFDerivAt_simplexNegEntropy_of_mem_simplexL1Int`, `Optimization.MirrorDescent.fderiv_simplexNegEntropy_apply`, `Optimization.MirrorDescent.bregmanDivergence_simplexNegEntropy_eq_discreteKLDiv`, `Optimization.MirrorDescent.discreteKLDiv_ge_half_l1_norm_sq`, `Optimization.MirrorDescent.simplexNegEntropy_one_strongConvex_l1`.
- **Multiplicative weights / Hedge / exponentiated gradient**: `Optimization.MirrorDescent.dualL1`, `Optimization.MirrorDescent.dualL1_def`, `Optimization.MirrorDescent.dualL1_apply`, `Optimization.MirrorDescent.norm_dualL1_le`, `Optimization.MirrorDescent.norm_dualL1_eq_ciSup`, `Optimization.MirrorDescent.multiplicativeWeightsStep`, `Optimization.MirrorDescent.multiplicativeWeightsStep_def`, `Optimization.MirrorDescent.multiplicativeWeightsStep_apply`, `Optimization.MirrorDescent.multiplicativeWeightsStep_mem_simplexL1`, `Optimization.MirrorDescent.multiplicativeWeightsStep_mem_simplexL1Int`, `Optimization.MirrorDescent.hedgeWeights_succ_eq_multiplicativeWeightsStep`, `Optimization.MirrorDescent.isProxMirrorStep_multiplicativeWeightsStep`, `Optimization.MirrorDescent.multiplicativeWeights_simplex_regret_of_step`, `Optimization.MirrorDescent.multiplicativeWeights_simplex_regret`, `Optimization.MirrorDescent.multiplicativeWeights_bestExpert_regret`, `Optimization.MirrorDescent.multiplicativeWeights_convex_avg_rate`.
- **Nemirovski's Bregman Mirror-Prox**: `Optimization.MirrorDescent.IsMirrorProxStep`, `Optimization.MirrorDescent.isMirrorProxStep_def`, `Optimization.MirrorDescent.isMirrorProxStep_iff`, `Optimization.MirrorDescent.mirrorProx_oneStep_bregman_dissip`, `Optimization.MirrorDescent.mirrorProx_oneStep_bregman`, `Optimization.MirrorDescent.mirrorProx_oneStep_bregman_of_le_div`, `Optimization.MirrorDescent.mirrorProx_ergodic_dualGap_invT`, `Optimization.MirrorDescent.mirrorProx_ergodic_viGap_invT`, `Optimization.MirrorDescent.mirrorProx_ergodic_viGap_optStep_invT`, `Optimization.MirrorDescent.saddlePairDual`, `Optimization.MirrorDescent.saddlePairDual_def`, `Optimization.MirrorDescent.saddlePairDual_apply`, `Optimization.MirrorDescent.mirrorProx_saddle_gap_invT`.
- **Witnesses**: `Optimization.MirrorDescent.exists_simplexNegEntropy_strongConvex_witness`, `Optimization.MirrorDescent.exists_multiplicativeWeights_nontrivial_witness`, `Optimization.MirrorDescent.exists_mirrorProx_skew_witness`.

**Literature-linked results**

- *theorem, close match* — Identification of negative-entropy Bregman divergence with Kullback-Leibler divergence, Pinsker 1-strong convexity in l_1, equivalence of entropic mirror descent and Hedge, and O(sqrt(T log |iota|)) expert regret bounds. (41 declarations; Hazan 2016)
- *theorem, exact match* — One-step Bregman Mirror-Prox energy dissipation and ergodic O(1/T) variational-inequality and convex-concave saddle-point gap bounds. (12 declarations; Nemirovski 2004)

**Sources**: [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Nemirovski 2004](https://doi.org/10.1137/s1052623403425629), *Prox-Method with Rate of Convergence O(1/t) for Variational Inequalities with Lipschitz Continuous Monotone Operators and Smooth Convex-Concave Saddle Point Problems*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Mixture Geometry, Gateaux Mixture Derivatives, and G-Smoothness

`PaperLib.Optimization.FirstOrder.MixtureFrankWolfe.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MixtureFrankWolfe/Basic.lean) · 70 public theorems · 7 definitions · 1,008 lines

Foundational infrastructure for norm-free Gateaux directional differentiation and Frank–Wolfe optimization over convex mixture spaces and Wasserstein ambiguity sets:

1. **Concrete mixtures**: linear vector-space mixtures `PaperLib.Optimization.lineMix` and convex mixtures of measures `PaperLib.Optimization.measureMix`, with endpoint identities, re-mixing associativity, probability-measure and support preservation, Bochner integral linearity (`integral_measureMix`), and closure of `ChanceConstrained.wassersteinAmbiguityBall` and `ChanceConstrained.empiricalWassersteinBall` under `measureMix` for positive Wasserstein order `ENNReal.ofReal m` (`0 < m`).
2. **Mixture convexity and concavity**: `PaperLib.Optimization.IsConvexMixOn` and `PaperLib.Optimization.IsConcaveOnMix`, bridging to `Convex ℝ` and `ConcaveOn ℝ` on `lineMix` and providing `IsConvexMixOn` instances for Wasserstein ambiguity balls.
3. **Gateaux mixture directional derivatives**: `PaperLib.Optimization.HasMixtureDerivAt` and its limit value `PaperLib.Optimization.mixtureDeriv`, with uniqueness, algebraic closure rules, positive homogeneity along mixture rays (`HasMixtureDerivAt.mix_right`, `mixtureDeriv_mix_right`), concave linear upper bounds (`sub_le_of_isConcaveOnMix`), and first-order optimality certificates (`isMaxOn_of_mixtureDeriv_nonpos`).
4. **Norm-free `G`-smoothness and regular risk bounds**: `PaperLib.Optimization.HasGSmoothOn`, regular chain rule (`hasMixtureDerivAt_comp_hasFDerivAt`), expectation-diameter smoothness theorem (`hasGSmoothOn_of_regular_normed`), and Bochner-expectation specializations (`hasMixtureDerivAt_regular_integral`, `hasGSmoothOn_regular_integral`).
5. **Concrete `G`-smoothness and non-smoothness examples**: `hasGSmoothOn_neg_half_sq_real` (`1`-`G`-smoothness of `x ↦ -(x ^ 2) / 2` on `[0, 1]`) and `not_hasGSmoothOn_abs_real` (failure of `G`-smoothness for `x ↦ -|x|` on `[-1, 1]` for every `C`).

**Main definitions**

- `PaperLib.Optimization.lineMix`, `PaperLib.Optimization.measureMix`, `PaperLib.Optimization.IsConvexMixOn`, `PaperLib.Optimization.IsConcaveOnMix`, `PaperLib.Optimization.HasMixtureDerivAt`, `PaperLib.Optimization.mixtureDeriv`, `PaperLib.Optimization.HasGSmoothOn`.

**Main results**

- `PaperLib.Optimization.lineMix_def`, `PaperLib.Optimization.lineMix_apply`, `PaperLib.Optimization.lineMix_zero`, `PaperLib.Optimization.lineMix_one`, `PaperLib.Optimization.lineMix_self`, `PaperLib.Optimization.lineMix_assoc`, `PaperLib.Optimization.lineMix_mem`.
- `PaperLib.Optimization.measureMix_def`, `PaperLib.Optimization.measureMix_apply`, `PaperLib.Optimization.measureMix_zero`, `PaperLib.Optimization.measureMix_one`, `PaperLib.Optimization.measureMix_self`, `PaperLib.Optimization.measureMix_assoc`, `PaperLib.Optimization.isProbabilityMeasure_measureMix`, `PaperLib.Optimization.measureMix_null_compl`, `PaperLib.Optimization.integrable_measureMix`, `PaperLib.Optimization.integral_measureMix`, `PaperLib.Optimization.wassersteinAmbiguityBall_measureMix_mem`, `PaperLib.Optimization.empiricalWassersteinBall_measureMix_mem`.
- `PaperLib.Optimization.IsConvexMixOn.mix_mem`, `PaperLib.Optimization.IsConvexMixOn.mix_assoc`, `PaperLib.Optimization.IsConvexMixOn.mix_self`, `PaperLib.Optimization.IsConvexMixOn.mix_zero`, `PaperLib.Optimization.IsConvexMixOn.mix_one`, `PaperLib.Optimization.isConvexMixOn_lineMix_of_convex`, `PaperLib.Optimization.isConvexMixOn_measureMix_wassersteinAmbiguityBall`, `PaperLib.Optimization.isConvexMixOn_measureMix_empiricalWassersteinBall`, `PaperLib.Optimization.isConcaveOnMix_lineMix_iff_concaveOn`.
- `PaperLib.Optimization.HasMixtureDerivAt.unique`, `PaperLib.Optimization.HasMixtureDerivAt.mixtureDeriv_eq`, `PaperLib.Optimization.hasMixtureDerivAt_self`, `PaperLib.Optimization.mixtureDeriv_self`, `PaperLib.Optimization.HasMixtureDerivAt.add`, `PaperLib.Optimization.HasMixtureDerivAt.neg`, `PaperLib.Optimization.HasMixtureDerivAt.sub`, `PaperLib.Optimization.HasMixtureDerivAt.const_mul`, `PaperLib.Optimization.HasMixtureDerivAt.const_add`, `PaperLib.Optimization.HasMixtureDerivAt.congr_of_eventuallyEq`, `PaperLib.Optimization.mixtureDeriv_add`, `PaperLib.Optimization.mixtureDeriv_neg`, `PaperLib.Optimization.mixtureDeriv_sub`, `PaperLib.Optimization.mixtureDeriv_const_mul`, `PaperLib.Optimization.HasMixtureDerivAt.mix_right`, `PaperLib.Optimization.mixtureDeriv_mix_right`, `PaperLib.Optimization.sub_le_of_isConcaveOnMix`, `PaperLib.Optimization.sub_le_mixtureDeriv_of_isConcaveOnMix`, `PaperLib.Optimization.isMaxOn_of_mixtureDeriv_nonpos`, `PaperLib.Optimization.isMaxOn_of_isMaxOn_mixtureDeriv`.
- `PaperLib.Optimization.HasGSmoothOn.nonneg`, `PaperLib.Optimization.HasGSmoothOn.hasMixtureDerivAt`, `PaperLib.Optimization.HasGSmoothOn.mono`, `PaperLib.Optimization.HasGSmoothOn.mono_set`, `PaperLib.Optimization.HasGSmoothOn.spec`, `PaperLib.Optimization.hasMixtureDerivAt_comp_hasFDerivAt`, `PaperLib.Optimization.mixtureDeriv_comp_hasFDerivAt`, `PaperLib.Optimization.hasGSmoothOn_of_regular_normed`, `PaperLib.Optimization.hasMixtureDerivAt_regular_integral`, `PaperLib.Optimization.mixtureDeriv_regular_integral`, `PaperLib.Optimization.hasGSmoothOn_regular_integral`.
- `PaperLib.Optimization.hasGSmoothOn_neg_half_sq_real`, `PaperLib.Optimization.not_hasGSmoothOn_abs_real`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*


### Inexact Mixture Frank–Wolfe Convergence and Two-Regime Stopping Guarantees

`PaperLib.Optimization.FirstOrder.MixtureFrankWolfe.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MixtureFrankWolfe/Convergence.lean) · 48 public theorems · 3 definitions · 1,005 lines

Convergence analysis for inexact Frank–Wolfe optimization on abstract convex-mixture spaces `(amb, mix)` equipped with `PaperLib.Optimization.HasGSmoothOn` and `PaperLib.Optimization.IsConcaveOnMix`:

1. **Two-regime step-size schedule**: `PaperLib.Optimization.twoRegimeStepSize K k`, following `TauCeti.frankWolfeStepSize k` (`2 / (k + 2)`) for `k < K` and freezing at `TauCeti.frankWolfeStepSize K` (`2 / (K + 2)`) for `K ≤ k`, with positivity, unit-interval, and branch evaluation API.
2. **Inexact mixture Frank–Wolfe sequences**: `PaperLib.Optimization.IsInexactMixtureFWSeqOn`, capturing `δ`-inexact directional-derivative maximization oracles with automatic `BddAbove` and `sSup` gap bounds derived from `oracle_le`, plus accuracy monotonicity `.mono_accuracy`.
3. **One-step curvature and suboptimality inequalities**: directional-derivative upper bounds (`mixtureDeriv_le_of_hasGSmoothOn`, `bddAbove_mixtureDeriv_of_hasGSmoothOn`), concave gap lower bounds (`sub_le_sSup_mixtureDeriv_of_isConcaveOnMix`), one-step Frank–Wolfe gap bounds (`one_step_gap_le`, `one_step_gap_le_sSup`), and one-step suboptimality recursions (`one_step_suboptimality_le`, `one_step_suboptimality_le_sSup`).
4. **A priori `O(1 / k)` primal suboptimality**: `sub_le_apriori_of_step_eq` (for any schedule matching `TauCeti.frankWolfeStepSize` on `j < K`) and `sub_le_apriori_of_isInexactMixtureFWSeqOn`, establishing `4 * C * (1 + δ) / (k + 2)` for all `k ≥ 1`.
5. **A posteriori two-regime gap certificates and explicit `ε`-stopping**: `exists_mixtureDeriv_le_of_twoRegime`, `sub_le_of_twoRegime_gap_le`, `twoRegimeHorizon`, `exists_eps_gap_of_twoRegimeHorizon`, and `sub_le_eps_of_twoRegimeHorizon_gap_le`.

**Main definitions**

- `PaperLib.Optimization.twoRegimeStepSize`, `PaperLib.Optimization.IsInexactMixtureFWSeqOn`, `PaperLib.Optimization.twoRegimeHorizon`.

**Main results**

- `PaperLib.Optimization.twoRegimeStepSize_def`, `PaperLib.Optimization.twoRegimeStepSize_of_lt`, `PaperLib.Optimization.twoRegimeStepSize_of_le`, `PaperLib.Optimization.twoRegimeStepSize_pos`, `PaperLib.Optimization.twoRegimeStepSize_nonneg`, `PaperLib.Optimization.twoRegimeStepSize_le_one`, `PaperLib.Optimization.twoRegimeStepSize_mem_Ioc`, `PaperLib.Optimization.twoRegimeStepSize_mem_Icc`.
- `PaperLib.Optimization.isInexactMixtureFWSeqOn_def`, `PaperLib.Optimization.isInexactMixtureFWSeqOn_iff`, `PaperLib.Optimization.IsInexactMixtureFWSeqOn.nonneg_delta`, `PaperLib.Optimization.IsInexactMixtureFWSeqOn.mem_P`, `PaperLib.Optimization.IsInexactMixtureFWSeqOn.mem_Q`, `PaperLib.Optimization.IsInexactMixtureFWSeqOn.step_eq`, `PaperLib.Optimization.IsInexactMixtureFWSeqOn.oracle_le`, `PaperLib.Optimization.IsInexactMixtureFWSeqOn.bddAbove_mixtureDeriv`, `PaperLib.Optimization.IsInexactMixtureFWSeqOn.sSup_mixtureDeriv_le`, `PaperLib.Optimization.IsInexactMixtureFWSeqOn.le_sSup_mixtureDeriv`, `PaperLib.Optimization.IsInexactMixtureFWSeqOn.mono_accuracy`.
- `PaperLib.Optimization.mixtureDeriv_le_of_hasGSmoothOn`, `PaperLib.Optimization.mixtureDeriv_le_sSup_of_hasGSmoothOn`, `PaperLib.Optimization.bddAbove_mixtureDeriv_of_hasGSmoothOn`, `PaperLib.Optimization.mem_sub_le_sSup_mixtureDeriv_of_isConcaveOnMix`, `PaperLib.Optimization.sub_le_sSup_mixtureDeriv_of_isConcaveOnMix`, `PaperLib.Optimization.sub_le_sSup_mixtureDeriv_of_isConcaveOnMix_sSup`, `PaperLib.Optimization.sSup_mixtureDeriv_le_one_step`, `PaperLib.Optimization.one_step_gap_le`, `PaperLib.Optimization.one_step_gap_le_sSup`, `PaperLib.Optimization.one_step_suboptimality_le_mem`, `PaperLib.Optimization.one_step_suboptimality_le`, `PaperLib.Optimization.one_step_suboptimality_le_sSup`.
- `PaperLib.Optimization.sub_le_apriori_of_step_eq_mem`, `PaperLib.Optimization.sub_le_apriori_of_step_eq`, `PaperLib.Optimization.sub_le_apriori_of_step_eq_sSup`, `PaperLib.Optimization.sub_le_apriori_of_isInexactMixtureFWSeqOn_mem`, `PaperLib.Optimization.sub_le_apriori_of_isInexactMixtureFWSeqOn`, `PaperLib.Optimization.sub_le_apriori_of_isInexactMixtureFWSeqOn_sSup`.
- `PaperLib.Optimization.exists_mixtureDeriv_le_of_twoRegime`, `PaperLib.Optimization.sub_le_of_twoRegime_gap_le_isLUB`, `PaperLib.Optimization.sub_le_of_twoRegime_gap_le`.
- `PaperLib.Optimization.twoRegimeHorizon_def`, `PaperLib.Optimization.one_le_twoRegimeHorizon`, `PaperLib.Optimization.le_twoRegimeHorizon_add_two`, `PaperLib.Optimization.twoRegimeHorizon_div_le`, `PaperLib.Optimization.four_mul_one_add_div_twoRegimeHorizon_le`, `PaperLib.Optimization.exists_eps_gap_of_twoRegimeHorizon`, `PaperLib.Optimization.sub_le_eps_of_twoRegimeHorizon_gap_le_isLUB`, `PaperLib.Optimization.sub_le_eps_of_twoRegimeHorizon_gap_le`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*


### Mixture Frank–Wolfe Minimax Duality and Noncompact Danskin Smoothness

`PaperLib.Optimization.FirstOrder.MixtureFrankWolfe.Minimax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MixtureFrankWolfe/Minimax.lean) · 53 public theorems · 6 definitions · 1,165 lines

Flags: 1 formalization caveat

Minimax optimization infrastructure pairing noncompact inner minimization over `X` with mixture Frank–Wolfe ascent over convex-mixture sets `(amb, mix)`:

1. **`ε`-saddle points and `EReal` minimax values**: `PaperLib.Optimization.minimaxValEReal`, `PaperLib.Optimization.maximinValEReal`, and `PaperLib.Optimization.IsEpsSaddleOn`, with weak minimax duality, `ε = 0` equivalence to `IsSaddlePointOn`, slice-wise iff characterization, `2ε`-suboptimality with automatic finiteness, general `ε`-saddle duality theorem `PaperLib.Optimization.maximinValEReal_eq_minimaxValEReal_of_forall_eps`, and guarded bridges to `GameTheory.minimaxValue` / `GameTheory.maximinValue`.
2. **Noncompact Danskin derivative and `G`-smoothness**: `PaperLib.Optimization.danskinSmoothConst`, `PaperLib.Optimization.minimaxArgmin`, `PaperLib.Optimization.minimaxInfEnvelope`, first-order strong-convexity bridges (`PaperLib.Optimization.strongConvexOn_of_firstOrder`), quadratic growth, mixture-concavity, segment Lipschitz stability, noncompact Danskin directional differentiability, and `HasGSmoothOn` of `minimaxInfEnvelope`.
3. **Strong minimax duality and `O(1 / ε)` saddle-point computation**: two-regime mixture Frank–Wolfe computation of `IsEpsSaddleOn` iterates via `twoRegimeHorizon`, oracle-sequence existence, and unconditional strong minimax duality in `EReal` and `GameTheory`.
4. **Non-vacuity and sharpness witnesses**: strict `0 < ε` saddle-point separation (`PaperLib.Optimization.exists_isEpsSaddleOn_and_not_isSaddlePointOn`).

**Main definitions**

- `PaperLib.Optimization.minimaxValEReal`, `PaperLib.Optimization.maximinValEReal`, `PaperLib.Optimization.IsEpsSaddleOn`.
- `PaperLib.Optimization.danskinSmoothConst`, `PaperLib.Optimization.minimaxArgmin`, `PaperLib.Optimization.minimaxInfEnvelope`.

**Main results**

- `PaperLib.Optimization.maximinValEReal_le_minimaxValEReal`, `PaperLib.Optimization.coe_maximinValue_eq_maximinValEReal`, `PaperLib.Optimization.coe_minimaxValue_eq_minimaxValEReal`, `PaperLib.Optimization.coe_maximin_minimaxValue_eq_ereal`.
- `PaperLib.Optimization.isEpsSaddleOn_iff_forall`, `PaperLib.Optimization.isEpsSaddleOn_zero_iff`, `PaperLib.Optimization.IsEpsSaddleOn.isSaddlePointOn_zero`, `PaperLib.Optimization.isEpsSaddleOn_suboptimality`, `PaperLib.Optimization.maximinValEReal_eq_minimaxValEReal_of_forall_eps`.
- `PaperLib.Optimization.strongConvexOn_of_firstOrder`, `PaperLib.Optimization.strongConvexOn_iff_firstOrder_of_hasFDerivWithinAt`, `PaperLib.Optimization.bddBelow_image_of_strongConvexOn`, `PaperLib.Optimization.half_mul_norm_sub_sq_le_sub_of_isMinOn_strongConvexOn`, `PaperLib.Optimization.isConcaveOnMix_minimaxInfEnvelope`, `PaperLib.Optimization.norm_minimaxArgmin_mix_sub_le`, `PaperLib.Optimization.hasMixtureDerivAt_minimaxInfEnvelope`, `PaperLib.Optimization.mixtureDeriv_minimaxInfEnvelope`, `PaperLib.Optimization.hasGSmoothOn_minimaxInfEnvelope`.
- `PaperLib.Optimization.isInexactMixtureFWSeqOn_minimaxInfEnvelope_of_partial_oracle`, `PaperLib.Optimization.exists_inexactMixtureFWSeqOn_minimaxInfEnvelope`, `PaperLib.Optimization.isEpsSaddleOn_of_twoRegimeHorizon_gap_le`, `PaperLib.Optimization.exists_epsSaddleOn_of_twoRegimeHorizon`, `PaperLib.Optimization.exists_epsSaddleOn_of_danskin`, `PaperLib.Optimization.maximinValEReal_eq_minimaxValEReal_of_danskin`, `PaperLib.Optimization.maximinValue_eq_minimaxValue_of_danskin`.
- `PaperLib.Optimization.exists_isEpsSaddleOn_and_not_isSaddlePointOn`.

**Sources**: [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Ekeland & Témam 1976](https://doi.org/10.1016/c2009-0-19672-1), *Convex Analysis and Variational Problems*; [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*; [Danskin 1966](https://doi.org/10.1137/0114053), *The Theory of Max-Min, with Applications*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*


### Quadratic Regularization for Mixture Frank–Wolfe Minimax and Non-Hilbert Sharpness

`PaperLib.Optimization.FirstOrder.MixtureFrankWolfe.Regularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MixtureFrankWolfe/Regularization.lean) · 21 public theorems · 1 definitions · 701 lines

Quadratic regularization without strong convexity on bounded closed convex subsets of real Hilbert spaces, plus non-Hilbert `(ℝ², ‖·‖_∞)` sharpness witnesses:

1. **Quadratic regularization (`PaperLib.Optimization.quadraticRegObj`)**: `StrongConvexOn (2 * ε / B_x ^ 2)` in `x`, transfer of `ContinuousOn`, `IsConcaveOnMix`, `HasMixtureDerivAt`, `mixtureDeriv`, and `HasGSmoothOn`, automatic lower boundedness `PaperLib.Optimization.bddBelow_of_convexOn_bounded`, envelope comparison `PaperLib.Optimization.minimaxInfEnvelope_quadraticRegObj_bounds`, exact `ε`-tolerance transfer `PaperLib.Optimization.isEpsSaddleOn_of_quadraticReg`, explicit `O(1 / ε ^ 2)` complexity (`PaperLib.Optimization.twoRegimeHorizon_quadraticReg_le`), `PaperLib.Optimization.exists_epsSaddleOn_of_quadraticReg`, and strong minimax duality (`PaperLib.Optimization.maximinValEReal_eq_minimaxValEReal_of_convex_bounded`, `PaperLib.Optimization.maximinValue_eq_minimaxValue_of_convex_bounded`).
2. **Non-Hilbert sharpness witnesses**: failure of `StrictConvexOn`/`StrongConvexOn` for `‖·‖ ^ 2` on `PiLp ⊤ (fun _ : Fin 2 ↦ ℝ)` (`PaperLib.Optimization.not_strictConvexOn_norm_sq_piLp_top`, `PaperLib.Optimization.not_strongConvexOn_norm_sq_piLp_top`).

**Main definitions**

- `PaperLib.Optimization.quadraticRegObj`.

**Main results**

- `PaperLib.Optimization.quadraticRegObj_def`, `PaperLib.Optimization.quadraticRegObj_apply`, `PaperLib.Optimization.quadraticRegObj_zero_eps`, `PaperLib.Optimization.quadraticRegObj_zero_point`.
- `PaperLib.Optimization.strongConvexOn_norm_sq_innerProduct`, `PaperLib.Optimization.strongConvexOn_quadraticRegObj`, `PaperLib.Optimization.continuousOn_quadraticRegObj`, `PaperLib.Optimization.isConcaveOnMix_quadraticRegObj`, `PaperLib.Optimization.hasMixtureDerivAt_quadraticRegObj`, `PaperLib.Optimization.mixtureDeriv_quadraticRegObj`, `PaperLib.Optimization.hasGSmoothOn_quadraticRegObj`.
- `PaperLib.Optimization.bddBelow_of_convexOn_bounded`, `PaperLib.Optimization.minimaxInfEnvelope_quadraticRegObj_bounds`, `PaperLib.Optimization.isEpsSaddleOn_of_quadraticReg`, `PaperLib.Optimization.danskinSmoothConst_two_mul_div_sq`, `PaperLib.Optimization.twoRegimeHorizon_quadraticReg_le`, `PaperLib.Optimization.exists_epsSaddleOn_of_quadraticReg`, `PaperLib.Optimization.maximinValEReal_eq_minimaxValEReal_of_convex_bounded`, `PaperLib.Optimization.maximinValue_eq_minimaxValue_of_convex_bounded`.
- `PaperLib.Optimization.not_strictConvexOn_norm_sq_piLp_top`, `PaperLib.Optimization.not_strongConvexOn_norm_sq_piLp_top`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*; [Danskin 1966](https://doi.org/10.1137/0114053), *The Theory of Max-Min, with Applications*


### Nonconvex Monotone Accelerated Proximal Gradient

`PaperLib.Optimization.FirstOrder.MonotoneAPG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MonotoneAPG.lean) · 30 public theorems · 4 definitions · 1,026 lines

This module develops the nonconvex Monotone Accelerated Proximal Gradient (`Monotone APG`) algorithm of Li and Lin (2015, Algorithm 2) on real inner product and Hilbert spaces.

**Main declarations**

- `Optimization.apgWeight`, `Optimization.apgWeight_def`, `Optimization.apgWeight_zero`, `Optimization.apgWeight_one`, `Optimization.apgWeight_add_two`, `Optimization.apgWeight_succ_of_one_le`, `Optimization.apgWeight_succ_eq_nesterovWeight`, `Optimization.apgWeight_sq_sub`, `Optimization.one_le_apgWeight`, `Optimization.apgWeight_pos`, `Optimization.half_add_one_le_apgWeight`, `Optimization.apgWeight_strictMono`.
- `Optimization.IsMonitoredProxGradSeq`, `Optimization.isMonitoredProxGradSeq_def`, `Optimization.isMonitoredProxGradSeq_iff`, `Optimization.IsMonotoneAPGSeq`, `Optimization.isMonotoneAPGSeq_def`, `Optimization.isMonotoneAPGSeq_iff`, `Optimization.IsMonotoneAPGSeq.isMonitoredProxGradSeq`.
- `Optimization.monitoredProxGrad_monitor_decrease`, `Optimization.monotoneAPG_monitor_decrease`, `Optimization.antitone_erealCompositeObj_of_isMonotoneAPGSeq`, `Optimization.omegaLimitSet_subset_critical_of_isMonitoredProxGradSeq`, `Optimization.omegaLimitSet_subset_critical_of_isMonotoneAPGSeq`, `Optimization.tendsto_of_omegaLimitSet_singleton_of_isMonotoneAPGSeq`, `Optimization.tendsto_of_unique_critical_in_omegaLimitSet_of_isMonotoneAPGSeq`.
- `Optimization.monotoneAPG_convex_rate`, `Optimization.monotoneAPG_convex_rate_of_two_le`.
- `Optimization.exists_nontrivial_isMonotoneAPGSeq`, `Optimization.exists_nontrivial_monotoneAPG_monitor_active`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Beck & Teboulle 2009](https://doi.org/10.1137/080716542), *A Fast Iterative Shrinkage-Thresholding Algorithm for Linear Inverse Problems*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Multi-Block ADMM: KKT Duality, Subproblems, and 2-Block Convergence

`PaperLib.Optimization.FirstOrder.MultiBlockAdmm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/MultiBlockAdmm.lean) · 44 public theorems · 16 definitions · 1,341 lines

Flags: 1 formalization caveat

General Hilbert-space theory of the alternating direction method of multipliers (ADMM) for linearly constrained separable convex optimization on finite products of real Hilbert spaces: $$\min_{x} \sum_{c=0}^{C-1} f_c(x_c) \qquad \text{s.t.} \quad \sum_{c=0}^{C-1} A_c x_c = b$$ where $f_c \colon E_c \to \overline{\mathbb{R}}$, $A_c \colon E_c \to_{\mathrm{cont}} F$, $b \in F$, and penalty parameter $\rho > 0$. The Han–Yuan strongly convex multi-block convergence theorem and concrete non-vacuity / sharpness witnesses live in the companion module `PaperLib.Optimization.FirstOrder.HanYuanAdmm`.

**Main declarations**

- **Primal, dual, KKT optimality & augmented Lagrangian**: `Optimization.multiBlockObj`, `Optimization.multiBlockResidual`, `Optimization.IsMultiBlockFeasible`, `Optimization.IsMultiBlockMin`, `Optimization.multiBlockDualObj`, `Optimization.IsMultiBlockDualMin`, `Optimization.IsMultiBlockKKT`, `Optimization.IsMultiBlockKKT.isMultiBlockMin`, `Optimization.IsMultiBlockKKT.isMultiBlockDualMin`, `Optimization.zero_le_multiBlockObj_add_multiBlockDualObj`, `Optimization.eq_of_isMultiBlockMin_of_strongConvex`, `Optimization.multiBlockAugLag`.
- **Block subproblems & ADMM iteration**: `Optimization.multiBlockPartialResidual`, `Optimization.add_multiBlockPartialResidual_eq_residual_add`, `Optimization.multiBlockSubObj`, `Optimization.IsMultiBlockSubMin`, `Optimization.isMultiBlockSubMin_iff_mem_subdifferential`, `Optimization.existsUnique_isMultiBlockSubMin_of_injective`, `Optimization.existsUnique_isMultiBlockSubMin_of_strongConvex`, `Optimization.existsUnique_isMultiBlockSubMin`, `Optimization.IsMultiBlockAdmmSeq`, `Optimization.multiBlockAdmmStep`, `Optimization.multiBlockAdmmIter`, `Optimization.isMultiBlockAdmmSeq_multiBlockAdmmIter`, `Optimization.exists_isMultiBlockAdmmSeq`.
- **Subdifferential closedness & 2-block convergence**: `Optimization.mem_subdifferential_of_tendsto`, `Optimization.twoBlockAdmmLyapunov`, `Optimization.twoBlockAdmmLyapunov_step_le`, `Optimization.antitone_twoBlockAdmmLyapunov`, and `Optimization.tendsto_of_isMultiBlockAdmmSeq_two` (2-block ADMM convergence under injectivity).

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Hong & Luo 2016](https://doi.org/10.1007/s10107-016-1034-2), *On the linear convergence of the alternating direction method of multipliers*; [Shi, Ling, Yuan et al. 2014](https://doi.org/10.1109/tsp.2014.2304432), *On the Linear Convergence of the ADMM in Decentralized Consensus Optimization*


### Constant-Momentum Nesterov Accelerated Gradient Descent (AGD)

`PaperLib.Optimization.FirstOrder.NesterovAGD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NesterovAGD.lean) · 33 public theorems · 7 definitions · 971 lines

Flags: 1 formalization caveat

Unconstrained constant-momentum Nesterov accelerated gradient descent (AGD) on real inner product and Hilbert spaces for `μ`-strongly convex and `L`-smooth objectives (`0 < μ ≤ L`), reusing the canonical momentum `TauCeti.scApgMomentum` and estimate-sequence anchor `TauCeti.scApgAnchor`:

- **Algorithmic recursion (`Optimization.nesterovAgdStep`, `Optimization.nesterovAgdState`)**: iterates `z_{k + 1} = zHat_k - η • g zHat_k` and `zHat_{k + 1} = z_{k + 1} + θ • (z_{k + 1} - z_k)` initialized at `zHat_0 = z_0`, together with component projections `Optimization.nesterovAgdZ`, `Optimization.nesterovAgdZHat`, and the lagged sequence `Optimization.nesterovAgdPrevZ`.
- **Wang–Boyd–Nesterov Lyapunov convergence**: for `η = 1 / L` and `θ = TauCeti.scApgMomentum L μ`, the Lyapunov energy `Optimization.nesterovAgdLyapunov` contracts by `1 - 1 / √(L / μ)` at each step, yielding `‖z_K - zStar‖ ^ 2 ≤ (L / μ + 1) * (1 - 1 / √(L / μ)) ^ K * ‖z₀ - zStar‖ ^ 2`, its norm form, and the explicit logarithmic iteration bound `Optimization.norm_nesterovAgdZ_sub_le_of_iter` (as well as `Optimization.nesterovAgdIterBound` and Hilbert minimizer existence).
- **Warm-started inner-AGD finite-sum log-AM-GM telescope**: explicit closed-form upper bounds on the total inner AGD iteration count across `T` outer steps whose initial warm-start distance at step `t ≥ 1` scales as `ε̃ + c * s (t - 1)` with `∑ s t ^ 3 ≤ B`, derived via `(a + b) ^ 3 ≤ 8 * (a ^ 3 + b ^ 3)` and AM-GM on the product inside the logarithm.
- **Non-vacuity and step-size sharpness witnesses**: an anisotropic `EuclideanSpace ℝ (Fin 2)` quadratic witness (`μ = 1`, `L = 4`, `θ = 1 / 3 > 0`) with non-terminating iterates, together with a closed-form 1D quadratic witness showing exact 1-step convergence at `η = 1 / L` and exponential divergence (`2 ^ k` in iterate norm, `4 ^ k` in Lyapunov energy) when `η = 3 / L`.

**Main declarations**

- **AGD recursion**: `Optimization.nesterovAgdStep`, `Optimization.nesterovAgdStep_def`, `Optimization.nesterovAgdStep_fst`, `Optimization.nesterovAgdStep_snd`, `Optimization.nesterovAgdState`, `Optimization.nesterovAgdState_def`, `Optimization.nesterovAgdState_zero`, `Optimization.nesterovAgdState_succ`, `Optimization.nesterovAgdZ`, `Optimization.nesterovAgdZ_def`, `Optimization.nesterovAgdZ_zero`, `Optimization.nesterovAgdZ_succ`, `Optimization.nesterovAgdZHat`, `Optimization.nesterovAgdZHat_def`, `Optimization.nesterovAgdZHat_zero`, `Optimization.nesterovAgdZHat_succ`, `Optimization.nesterovAgdPrevZ`, `Optimization.nesterovAgdPrevZ_def`, `Optimization.nesterovAgdPrevZ_zero`, `Optimization.nesterovAgdPrevZ_succ`.
- **Lyapunov convergence & iteration complexity**: `Optimization.nesterovAgdLyapunov`, `Optimization.nesterovAgdLyapunov_def`, `Optimization.nesterovAgdLyapunov_self`, `Optimization.nesterovAgdIterBound`, `Optimization.nesterovAgdIterBound_def`, `Optimization.existsUnique_isMinOn_of_strongConvexOn_univ`, `Optimization.nesterovAgdLyapunov_succ_le`, `Optimization.nesterovAgdLyapunov_le_pow_mul`, `Optimization.nesterovAgdLyapunov_zero_le`, `Optimization.norm_nesterovAgdZ_sub_sq_le`, `Optimization.norm_nesterovAgdZ_sub_le`, `Optimization.norm_nesterovAgdZ_sub_le_of_iter`, `Optimization.norm_nesterovAgdZ_sub_le_of_iterBound`.
- **Warm-started log-AM-GM telescope**: `Optimization.sum_nesterovAgdIter_warmStart_le`, `Optimization.two_mul_sum_nesterovAgdIter_warmStart_le`, `Optimization.sum_nesterovAgdIter_warmStart_le_four_thirds`.
- **Non-vacuity & sharpness witnesses**: `Optimization.exists_nontrivial_nesterovAgd_euclideanTwo_witness`, `Optimization.nesterovAgdZ_half_sq_real_zero_momentum`, `Optimization.nesterovAgd_half_sq_real_one_step_exact`, `Optimization.nesterovAgd_half_sq_real_diverge_at_three_div_L`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Critical Nesterov Accelerated Gradient ODE: Lyapunov Decay, Energy Identity, and Global Flow

`PaperLib.Optimization.FirstOrder.NesterovFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NesterovFlow.lean) · 36 public theorems · 4 definitions · 1,013 lines

Continuous-time theory for the critical Su–Boyd–Candès Nesterov accelerated gradient ODE $\ddot{X}(t) + \frac{3}{t}\dot{X}(t) + g(X(t)) = 0$ ($t > 0$) with $X(0) = X_0$, $\dot{X}(0) = 0$: classical solutions (`PaperLib.Optimization.IsCriticalNesterovFlowSol`), Lyapunov decay and $O(1/t^2)$ convergence (`PaperLib.Optimization.nesterovLyapunov`), kinetic-potential energy identity (`PaperLib.Optimization.nesterovKineticEnergy`), and Volterra/Picard global well-posedness (`PaperLib.Optimization.nesterovVolterraStep`).

**Main declarations**

- `PaperLib.Optimization.IsCriticalNesterovFlowSol`, `PaperLib.Optimization.isCriticalNesterovFlowSol_def`, `PaperLib.Optimization.isCriticalNesterovFlowSol_iff`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.continuousOn`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.continuousOn_deriv`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.zero_eq`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.hasDerivWithinAt_zero`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.deriv_zero_eq`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.hasDerivAt`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.hasDerivWithinAt`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.hasDerivAt_deriv`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.ode_eq`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.integral_eq`.
- `PaperLib.Optimization.nesterovLyapunov`, `PaperLib.Optimization.nesterovLyapunov_def`, `PaperLib.Optimization.nesterovLyapunov_zero`, `PaperLib.Optimization.hasDerivAt_nesterovLyapunov`, `PaperLib.Optimization.antitoneOn_nesterovLyapunov`, `PaperLib.Optimization.nesterovLyapunov_le`, `PaperLib.Optimization.sub_le_of_isCriticalNesterovFlowSol`, `PaperLib.Optimization.norm_anchor_le_of_isCriticalNesterovFlowSol`, `PaperLib.Optimization.norm_sub_le_of_isCriticalNesterovFlowSol`, `PaperLib.Optimization.mul_norm_deriv_le_of_isCriticalNesterovFlowSol`.
- `PaperLib.Optimization.nesterovKineticEnergy`, `PaperLib.Optimization.nesterovKineticEnergy_def`, `PaperLib.Optimization.nesterovKineticEnergy_zero`, `PaperLib.Optimization.hasDerivAt_nesterovKineticEnergy`, `PaperLib.Optimization.integral_mul_norm_deriv_sq_eq`, `PaperLib.Optimization.nesterovKineticEnergy_le`.
- `PaperLib.Optimization.nesterovVolterraStep`, `PaperLib.Optimization.nesterovVolterraStep_def`, `PaperLib.Optimization.nesterovVolterraStep_zero`, `PaperLib.Optimization.continuousOn_nesterovVolterraStep`, `PaperLib.Optimization.continuousOn_nesterovVolterraStep_Ici`, `PaperLib.Optimization.norm_iterate_nesterovVolterraStep_sub_le`, `PaperLib.Optimization.IsCriticalNesterovFlowSol.eq_nesterovVolterraStep`, `PaperLib.Optimization.isCriticalNesterovFlowSol_of_eq_nesterovVolterraStep`, `PaperLib.Optimization.isCriticalNesterovFlowSol_iff_eq_nesterovVolterraStep`, `PaperLib.Optimization.eqOn_Ici_of_isCriticalNesterovFlowSol_of_lipschitzWith`, `PaperLib.Optimization.existsUnique_isCriticalNesterovFlowSol_of_lipschitzWith`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Beck & Teboulle 2009](https://doi.org/10.1137/080716542), *A Fast Iterative Shrinkage-Thresholding Algorithm for Linear Inverse Problems*


### Nesterov Smoothing via Fenchel–Moreau Duality and Moreau Envelopes

`PaperLib.Optimization.FirstOrder.NesterovSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NesterovSmoothing.lean) · 31 public theorems · 1 definitions · 951 lines

Flags: 1 formalization caveat

Coordinate-free Hilbert-space theory of Nesterov's quadratic smoothing `Optimization.nesterovSmooth` for a real-valued convex function `h : H → ℝ` with smoothing parameter `μ > 0`, defined via Legendre–Fenchel biconjugation with quadratic dual regularization:

**Main declarations**

- `Optimization.nesterovSmooth`, `Optimization.nesterovSmooth_def`, `Optimization.nesterovSmooth_eq_iSup`: Fenchel–Moreau definition and supremum formula.
- `Optimization.norm_le_of_mem_subdifferential_of_lipschitz`, `Optimization.norm_le_of_fenchelConjugate_ne_top_of_lipschitz`: Lipschitz dual norm bounds.
- `Optimization.extended_moreau_decomposition`, `Optimization.moreau_decomposition_real`, `Optimization.nesterovSmooth_eq_moreauEnvelope`, `Optimization.fenchelConjugate_nesterovSmooth`: Moreau decompositions and exact bridge between `nesterovSmooth` and `TauCeti.moreauEnvelope`.
- `Optimization.convexOn_nesterovSmooth`, `Optimization.hasGradientAt_nesterovSmooth`, `Optimization.gradient_nesterovSmooth`, `Optimization.differentiable_nesterovSmooth`, `Optimization.lipschitzWith_gradient_nesterovSmooth`, `Optimization.isMaxOn_nesterovSmooth_conj_iff_eq_gradient`: smoothness, convexity, and dual maximizer characterization.
- `Optimization.nesterovSmooth_le`, `Optimization.sub_nesterovSmooth_nonneg`, `Optimization.sub_nesterovSmooth_le`, `Optimization.norm_gradient_nesterovSmooth_le`, `Optimization.abs_nesterovSmooth_sub_le`, `Optimization.lipschitzWith_nesterovSmooth`, `Optimization.nesterovSmooth_eq_proximalMap`, `Optimization.nesterovSmooth_le_nesterovSmooth`, `Optimization.nesterovSmooth_sub_nesterovSmooth_le`, `Optimization.norm_gradient_nesterovSmooth_sub_le`: uniform bounds, Lipschitz continuity, proximal representation, and smoothing-parameter sensitivity.
- `Optimization.proximalMap_nesterovSmooth_eq`, `Optimization.smul_sub_proximalMap_nesterovSmooth_mem_subdifferential`, `Optimization.norm_proximalMap_nesterovSmooth_sub_le`: proximal-step identities and error bound.
- `Optimization.nesterovSmooth_abs_one_two`, `Optimization.nesterovSmooth_abs_positive_witness`, `Optimization.nesterovSmooth_abs_one_zero`, `Optimization.nesterovSmooth_abs_sharpness_witness`: positive and sharpness witnesses for `abs` on `ℝ`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*


### Nonconvex Proximal-Gradient Descent and Limiting Subgradient Complexity

`PaperLib.Optimization.FirstOrder.NonconvexProximalGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NonconvexProximalGradient.lean) · 37 public theorems · 1 definitions · 889 lines

For minimizing a composite objective $F(x) = f(x) + \psi(x)$ on a real inner product space $H$, where $f : H \to \mathbb{R}$ has an $L$-Lipschitz Fréchet gradient $g : H \to H$ and $\psi : H \to \overline{\mathbb{R}}$ is a general proper extended-real regularizer without any convexity assumption on $f$ or $\psi$, this module establishes the variational optimality, sufficient-descent, and $O(\varepsilon^{-2})$ limiting-subgradient stationarity theory of forward–backward proximal-gradient splitting (Attouch, Bolte & Svaiter, *Mathematical Programming* 137 (2013), 91–129, Section 5.1; Beck, *First-Order Methods in Optimization* (2017), Chapter 10) under standard Lean axioms:

1. **Resolvent attainment, regularizer subgradients, and composite subgradient residuals**: nonemptiness of `TauCeti.moreauYosidaResolvent` on proper metric spaces for bounded-below lower semicontinuous functionals, unconditional finiteness `ψ y ≠ ⊤` for proper `ψ` and positive step size, the nonconvex proximal Fermat inclusion `(θ : ℝ)⁻¹ • (x - y) ∈ VariationalAnalysis.innerFrechetSubdiff ψ y` (hence in `VariationalAnalysis.innerLimitingSubdiff ψ y`), the composite Fréchet/limiting subgradient inclusion `g xPlus - g x - (θ : ℝ)⁻¹ • (xPlus - x) ∈ innerLimitingSubdiff (erealCompositeObj f ψ) xPlus`, and the residual bound `‖g xPlus - g x - (θ : ℝ)⁻¹ • (xPlus - x)‖ ≤ (L + (θ : ℝ)⁻¹) * ‖xPlus - x‖`.
2. **Sufficient descent without convexity**: comparing the proximal step against the current iterate cancels the quadratic gradient norm term `(θ / 2) * ‖g x‖ ^ 2` and yields `compositeObj f ψ xPlus ≤ compositeObj f ψ x - (1 / (2 * θ) - L / 2) * ‖xPlus - x‖ ^ 2`, giving monotone objective decrease whenever `(θ : ℝ) * L ≤ 1`.
3. **Telescoping step-length sum and $O(\varepsilon^{-2})$ stationarity complexity**: for both general resolvent trajectories and `TauCeti.proxGradIter`, when `(θ : ℝ) * L < 1` and `compositeObj f ψ` is bounded below by `QStar`, the squared step norms telescope to `compositeObj f ψ (Z 0) - QStar`, the minimum step over `K ≥ 1` iterations decays as $O(K^{-1/2})$, and choosing `(L + (θ : ℝ)⁻¹) ^ 2 * (compositeObj f ψ (Z 0) - QStar) ≤ (1 / (2 * θ) - L / 2) * ε ^ 2 * K` produces `j < K` and `s ∈ innerLimitingSubdiff (erealCompositeObj f ψ) (Z (j + 1))` with `‖s‖ ≤ ε` and `compositeObj f ψ (Z (j + 1)) ≤ compositeObj f ψ (Z 0)`.
4. **Nonconvex regularizer witness and large-step sharpness counterexample**: the capped-quadratic penalty `cappedQuadReg x = (min (x ^ 2) 1 : EReal)` on `ℝ` (proper, lower semicontinuous, bounded below, with nonconvex epigraph) and explicit divergence of `proxGradIter` when `(θ : ℝ) * L > 1`.

**Main declarations**

- `Optimization.moreauYosidaResolvent_nonempty_of_bddBelow`, `Optimization.proximalMap_mem_moreauYosidaResolvent_of_bddBelow`, `Optimization.proxGradStep_mem_moreauYosidaResolvent_of_bddBelow`, `Optimization.proxGradIter_succ_mem_moreauYosidaResolvent_of_bddBelow`: nonemptiness of nonconvex Moreau–Yosida resolvents and proximal-gradient step attainment on proper spaces.
- `Optimization.apply_ne_top_of_mem_moreauYosidaResolvent_of_isProper`, `Optimization.inv_smul_sub_mem_innerFrechetSubdiff_of_resolvent`, `Optimization.inv_smul_sub_mem_innerLimitingSubdiff_of_resolvent`, `Optimization.inv_smul_sub_mem_innerLimitingSubdiff_of_isProper`, `Optimization.sub_inv_smul_mem_innerFrechetSubdiff_erealCompositeObj`, `Optimization.sub_inv_smul_mem_innerLimitingSubdiff_erealCompositeObj`, `Optimization.norm_sub_inv_smul_le`, `Optimization.sub_inv_smul_mem_innerLimitingSubdiff_and_norm_le`: nonconvex proximal Fermat inclusions and composite subgradient residual bounds.
- `Optimization.toReal_add_inner_add_norm_sq_le_of_resolvent`, `Optimization.compositeObj_le_sub_of_resolvent`, `Optimization.compositeObj_le_sub_of_hasLipschitzGrad`, `Optimization.compositeObj_le_of_resolvent`, `Optimization.compositeObj_proxGradStep_le_sub`: nonconvex proximal-gradient sufficient-descent and objective-monotonicity inequalities.
- `Optimization.apply_ne_top_of_forall_mem_resolvent`, `Optimization.antitone_compositeObj_of_forall_mem_resolvent`, `Optimization.sum_norm_sub_sq_le_of_forall_mem_resolvent`, `Optimization.exists_norm_sub_sq_le_of_forall_mem_resolvent`, `Optimization.exists_norm_sub_le_sqrt_of_forall_mem_resolvent`, `Optimization.exists_mem_innerLimitingSubdiff_of_forall_mem_resolvent`, `Optimization.antitone_compositeObj_proxGradIter`, `Optimization.sum_norm_proxGradIter_sub_sq_le`, `Optimization.exists_norm_proxGradIter_sub_sq_le`, `Optimization.exists_mem_innerLimitingSubdiff_proxGradIter`, `Optimization.exists_mem_innerLimitingSubdiff_proxGradIter_of_bddBelow`: telescoping sums, $O(K^{-1/2})$ best-step rates, and $O(\varepsilon^{-2})$ limiting-subgradient stationarity complexity.
- `Optimization.cappedQuadReg`, `Optimization.not_convex_epigraph_cappedQuadReg`, `Optimization.proxGradStep_cappedQuadReg_four`, `Optimization.exists_nonconvex_proxGradIter_witness`, `Optimization.proxGradIter_large_step_counterexample`: nonconvex capped-quadratic witness and large-step divergence counterexample.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Combettes & Wajs 2005](https://doi.org/10.1137/050626090), *Signal Recovery by Proximal Forward-Backward Splitting*


### Zhang--Hager Non-Monotone Riemannian Gradient Method

`PaperLib.Optimization.FirstOrder.NonmonotoneGradient.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NonmonotoneGradient/Basic.lean) · 74 public theorems · 9 definitions · 982 lines

Flags: 1 formalization caveat

Zhang--Hager scalar calculus (`PaperLib.Optimization.zhWeight`, `PaperLib.Optimization.zhRefVal`), embedded inner-product-space Riemannian metrics, gradients, and retractions, finite termination of Armijo backtracking, the Global Criticality Theorem (Zhang--Hager 2004 / Gao--Son--Absil--Stykel 2021), and $\alpha = 1$ liminf convergence. Positive and sharpness witnesses live in `PaperLib.Optimization.FirstOrder.NonmonotoneGradient.Witnesses`.

**Main declarations**

- **Scalar**: `PaperLib.Optimization.zhWeight`, `PaperLib.Optimization.zhRefVal`, `PaperLib.Optimization.zhWeight_pos`, `PaperLib.Optimization.zhWeight_le_inv`, `PaperLib.Optimization.apply_le_zhRefVal`, `PaperLib.Optimization.zhRefVal_antitone`, `PaperLib.Optimization.summable_div_zhWeight`, `PaperLib.Optimization.summable_div_zhWeight_mul`, `PaperLib.Optimization.summable_of_zhRefVal_bddBelow`, `PaperLib.Optimization.liminf_eq_zero_of_zhRefVal_one_bddBelow`.
- **Setup & backtracking**: `PaperLib.Optimization.IsRiemannianMetricOn`, `PaperLib.Optimization.euclideanMetric`, `PaperLib.Optimization.IsRiemannianGradOn`, `PaperLib.Optimization.continuousWithinAt_grad_of_proj`, `PaperLib.Optimization.IsLocalRetractionOn`, `PaperLib.Optimization.IsNonmonotoneArmijo`, `PaperLib.Optimization.exists_isNonmonotoneArmijo`, `PaperLib.Optimization.nonmonotoneArmijoExp`, `PaperLib.Optimization.IsNonmonotoneGradSeq`, `PaperLib.Optimization.exists_isNonmonotoneGradSeq`.
- **Convergence**: `PaperLib.Optimization.global_criticality`, `PaperLib.Optimization.global_criticality_of_continuousProj`, `PaperLib.Optimization.exists_clusterPt_and_grad_eq_zero_of_isCompact`, `PaperLib.Optimization.liminf_step_inner_grad_eq_zero_of_alpha_one`, `PaperLib.Optimization.grad_eq_zero_of_tendsto_alpha_one`, `PaperLib.Optimization.liminf_norm_grad_eq_zero_of_isCompact_alpha_one`.

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Zhang & Hager 2004](https://doi.org/10.1137/s1052623403428208), *A Nonmonotone Line Search Technique and Its Application to Unconstrained Optimization*; [Birgin, Martínez & Raydan 2000](https://doi.org/10.1137/s1052623497330963), *Nonmonotone Spectral Projected Gradient Methods on Convex Sets*


### Positive Realizations and Sharpness Witnesses for Zhang--Hager Non-Monotone Gradient

`PaperLib.Optimization.FirstOrder.NonmonotoneGradient.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NonmonotoneGradient/Witnesses.lean) · 7 public theorems · 0 definitions · 413 lines

Non-vacuity and hypothesis-sharpness witnesses for `PaperLib.Optimization.FirstOrder.NonmonotoneGradient.Basic`:

- `PaperLib.Optimization.exists_nonmonotone_zhRefVal_step`: strictly increasing objective step `f_seq 1 < f_seq 2` with strictly decreasing Zhang--Hager reference values at `α = 1 / 2`.
- `PaperLib.Optimization.exists_not_summable_of_alpha_one`: sharpness of `α < 1` for `Summable d`.
- `PaperLib.Optimization.exists_isNonmonotoneGradSeq_sphere_fin2`: curved-manifold realization on `S¹ ⊆ ℝ²`.
- `PaperLib.Optimization.exists_isNonmonotoneGradSeq_half_norm_sq`: realization for `(1 / 2) * ‖x‖ ^ 2` on any `[Nontrivial]` real inner product space.
- `PaperLib.Optimization.not_exists_isNonmonotoneArmijo_beta_one`: sharpness of `β < 1`.
- `PaperLib.Optimization.exists_isNonmonotoneGradSeq_tendsto_grad_ne_zero_of_not_mem`: sharpness of `(xStar, 0) ∈ U`.
- `PaperLib.Optimization.exists_isNonmonotoneGradSeq_tendsto_grad_ne_zero_of_discontinuous_tangent`: sharpness of gradient continuity at `xStar`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_nonmonotone_zhRefVal_step`, `exists_not_summable_of_alpha_one`, `exists_isNonmonotoneGradSeq_sphere_fin2`, `exists_isNonmonotoneGradSeq_half_norm_sq`, `not_exists_isNonmonotoneArmijo_beta_one`, `exists_isNonmonotoneGradSeq_tendsto_grad_ne_zero_of_not_mem`, `exists_isNonmonotoneGradSeq_tendsto_grad_ne_zero_of_discontinuous_tangent`

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Zhang & Hager 2004](https://doi.org/10.1137/s1052623403428208), *A Nonmonotone Line Search Technique and Its Application to Unconstrained Optimization*; [Birgin, Martínez & Raydan 2000](https://doi.org/10.1137/s1052623497330963), *Nonmonotone Spectral Projected Gradient Methods on Convex Sets*


### Nonmonotone Backtracking Line Search and Subgradient Smoothness

`PaperLib.Optimization.FirstOrder.NonmonotoneLineSearch.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NonmonotoneLineSearch/Basic.lean) · 69 public theorems · 13 definitions · 1,107 lines

Flags: 1 formalization caveat

Domain-agnostic theory of Grippo–Lampariello–Lucidi (1986) and La Cruz–Martínez–Raydan (2006) nonmonotone backtracking line search on real inner product spaces, together with directional Hilbert subgradients and global $C^{1,1}$ smoothness of Lipschitz subdifferentials.

**Main declarations**

- `PaperLib.Optimization.windowMax`, `PaperLib.Optimization.fullWindowMax`, `PaperLib.Optimization.windowMax_eq_fullWindowMax_of_le`, `PaperLib.Optimization.le_windowMax_self`, `PaperLib.Optimization.windowMax_zero_left`, `PaperLib.Optimization.windowMax_le_iff`, `PaperLib.Optimization.le_windowMax_of_le`, `PaperLib.Optimization.windowMax_mono_memory`, `PaperLib.Optimization.windowMax_succ_le`, `PaperLib.Optimization.fullWindowMax_succ_le`, `PaperLib.Optimization.windowMax_add_block_le`, `PaperLib.Optimization.fullWindowMax_add_block_le`.
- `PaperLib.Optimization.lineSlice`, `PaperLib.Optimization.mul_inner_le_lineSlice_sub`, `PaperLib.Optimization.inner_mem_hilbertSubdiff_lineSlice`, `PaperLib.Optimization.eq_of_mem_hilbertSubdiff_of_hasFDerivAt`, `PaperLib.Optimization.eq_of_mem_hilbertSubdiff_of_hasGradientAt`, `PaperLib.Optimization.HasLipschitzSubdiffOn`, `PaperLib.Optimization.HasLipschitzSubdiff`, `PaperLib.Optimization.HasLipschitzSubdiffOn.subsingleton_hilbertSubdiff`, `PaperLib.Optimization.HasLipschitzSubdiffOn.exists_pos_hasBoundedSubgradOn_of_isCompact`, `PaperLib.Optimization.abs_sub_sub_inner_le_of_isSubdifferentiable_of_hasLipschitzSubdiff`, `PaperLib.Optimization.hasLipschitzGrad_of_isSubdifferentiable_of_hasLipschitzSubdiff`, `PaperLib.Optimization.hasLipschitzSubdiff_of_convexOn_of_hasLipschitzGrad`.
- `PaperLib.Optimization.SatisfiesNonmonotoneStep`, `PaperLib.Optimization.SatisfiesNonmonotoneArmijo`, `PaperLib.Optimization.exists_pow_satisfiesNonmonotoneStep_of_continuousAt`, `PaperLib.Optimization.exists_pow_satisfiesNonmonotoneStep_of_quad_bound`, `PaperLib.Optimization.exists_pow_satisfiesNonmonotoneStep`, `PaperLib.Optimization.IsMinimalBacktrackExp`, `PaperLib.Optimization.nonmonotoneBacktrackExp`, `PaperLib.Optimization.nonmonotoneBacktrackStep`, `PaperLib.Optimization.one_or_ge_of_isMinimalBacktrackExp`, `PaperLib.Optimization.one_or_ge_half_of_isMinimalBacktrackExp`.
- `PaperLib.Optimization.windowMax_succ_le_add_eta`, `PaperLib.Optimization.windowMax_le_init_add_sum`, `PaperLib.Optimization.exists_tendsto_windowMax_of_bddBelow`, `PaperLib.Optimization.summable_windowMax_sub_succ_add_eta`, `PaperLib.Optimization.summable_neg_descent_of_memory_zero`, `PaperLib.Optimization.forall_ge_of_sublevel_ge`, `PaperLib.Optimization.liminf_norm_subgrad_eq_zero_of_fullWindowMax_backtrack`, `PaperLib.Optimization.liminf_norm_subgrad_eq_zero_of_nonmonotone_backtrack`, `PaperLib.Optimization.liminf_norm_subgrad_eq_zero_of_nonmonotoneBacktrackStep`, `PaperLib.Optimization.exists_quad_nonmonotone_not_summable_window_drop`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Grippo, Lampariello & Lucidi 1986](https://doi.org/10.1137/0723046), *A Nonmonotone Line Search Technique for Newton’s Method*; [La Cruz, Martínez & Raydan 2006](https://doi.org/10.1090/s0025-5718-06-01840-0), *Spectral residual method without gradient information for solving large-scale nonlinear systems of equations*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Global Convergence of Smooth Nonmonotone Armijo Line Search

`PaperLib.Optimization.FirstOrder.NonmonotoneLineSearch.GlobalConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NonmonotoneLineSearch/GlobalConvergence.lean) · 12 public theorems · 0 definitions · 609 lines

Interval representation of truncated window maxima and finite-dimensional $C^1$ global convergence for unconstrained steepest-descent methods with nonmonotone memory, following Grippo–Lampariello–Lucidi (*SIAM J. Numer. Anal.* 23(4), 1986, 707–716) and Raydan (*SIAM J. Optim.* 7(1), 1997, 26–33).

**Main declarations**

- **Window-envelope properties**: `PaperLib.Optimization.windowMax_eq_sup'_Icc`, `PaperLib.Optimization.le_windowMax_of_mem`, `PaperLib.Optimization.windowMax_le_iff_forall_Icc`, `PaperLib.Optimization.exists_mem_Icc_eq_windowMax`, `PaperLib.Optimization.antitone_windowMax`, `PaperLib.Optimization.mem_sublevelSet_of_le_windowMax`.
- **Global convergence**: `PaperLib.Optimization.tendsto_norm_gradient_zero_of_tendsto_mul_sq`, `PaperLib.Optimization.tendsto_norm_gradient_zero_of_nonmonotoneArmijo`, `PaperLib.Optimization.tendsto_norm_gradient_zero_of_windowMaxArmijo`, `PaperLib.Optimization.tendsto_norm_gradient_zero_of_delayedRefArmijo`, `PaperLib.Optimization.exists_norm_gradient_le_mul_of_nonmonotoneArmijo`.
- **Witnesses**: `PaperLib.Optimization.not_tendsto_gradient_zero_neg_id` (plus private positive witness).

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Grippo, Lampariello & Lucidi 1986](https://doi.org/10.1137/0723046), *A Nonmonotone Line Search Technique for Newton’s Method*; [Raydan 1997](https://doi.org/10.1137/s1052623494266365), *The Barzilai and Borwein Gradient Method for the Large Scale Unconstrained Minimization Problem*


### Grippo–Lampariello–Lucidi Variable-Window Nonmonotone Armijo Line Search

`PaperLib.Optimization.FirstOrder.NonmonotoneLineSearch.GrippoLamparielloLucidi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NonmonotoneLineSearch/GrippoLamparielloLucidi.lean) · 21 public theorems · 1 definitions · 1,242 lines

Flags: 1 formalization caveat

Coordinate-free real inner-product-space theory of the Grippo–Lampariello–Lucidi (GLL, 1986) variable-window nonmonotone Armijo backtracking line search built directly on top of `PaperLib.Optimization.FirstOrder.NonmonotoneLineSearch.Basic` (`PaperLib.Optimization.fullWindowMax`, `PaperLib.Optimization.nonmonotoneBacktrackExp`, `PaperLib.Optimization.IsMinimalBacktrackExp`) and `PaperLib.Optimization.FirstOrder.Zoutendijk` (`Optimization.sublevelSet`):

1. **Variable-window helpers for `PaperLib.Optimization.fullWindowMax`**: attainment inside the window and the variable-window one-step ceiling update (`m' ≤ m + 1`).
2. **GLL Armijo backtracking exponent**: `PaperLib.Optimization.gllBacktrackExp` specializing `PaperLib.Optimization.nonmonotoneBacktrackExp` with initial stepsize `α₀`, contraction `θ`, zero slack, finite termination under strict or gradient-related descent, and minimality along trajectories.
3. **Grippo–Lampariello–Lucidi (1986) global convergence theorem**: variable-window ceiling monotonicity, sublevel invariance, objective convergence and vanishing steps, cluster-point stationarity and non-maximality, full-sequence convergence for finite stationary sets, and finite-dimensional bounded-sublevel, constant-`θ`, and Hilbert-gradient specializations.
4. **Non-vacuity and sharpness witnesses**: positive Euclidean quadratic witness on `EuclideanSpace ℝ (Fin 2)` with `m k = min k 1` and `h k = 1`, and an unbounded-window two-cycle counterexample (`m k = k`) on `ℝ` showing failure of convergence and stationarity.

**Main declarations**

- **Variable-window helpers**: `PaperLib.Optimization.exists_le_eq_fullWindowMax`, `PaperLib.Optimization.fullWindowMax_succ_le_of_le_succ`.
- **GLL backtracking exponent**: `PaperLib.Optimization.gllBacktrackExp`, `PaperLib.Optimization.gllBacktrackExp_def`, `PaperLib.Optimization.isMinimalBacktrackExp_gll_iff`, `PaperLib.Optimization.exists_gllBacktrackExp`, `PaperLib.Optimization.gllBacktrackExp_spec`, `PaperLib.Optimization.gllBacktrackExp_min`, `PaperLib.Optimization.gllBacktrackExp_eq_zero`, `PaperLib.Optimization.exists_gllBacktrackExp_of_gradient_descent`, `PaperLib.Optimization.gllBacktrackExp_iterates_spec_and_min`.
- **GLL convergence theory**: `PaperLib.Optimization.antitone_fullWindowMax_gll`, `PaperLib.Optimization.mem_sublevelSet_of_gll`, `PaperLib.Optimization.tendsto_gll_obj_and_step_zero`, `PaperLib.Optimization.eq_zero_of_tendsto_subseq_gll`, `PaperLib.Optimization.gll_clusterPt_stationary`, `PaperLib.Optimization.gll_clusterPt_not_isLocalMax`, `PaperLib.Optimization.gll_tendsto_of_finite_stationary`, `PaperLib.Optimization.gll_convergence_of_isBounded_sublevel`, `PaperLib.Optimization.gll_convergence_const_theta`, `PaperLib.Optimization.hasFDerivAt_innerSL_gradient`.
- **Witnesses**: `PaperLib.Optimization.exists_unboundedWindow_nonmonotone_twoCycle` (plus private positive witness).

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Grippo, Lampariello & Lucidi 1986](https://doi.org/10.1137/0723046), *A Nonmonotone Line Search Technique for Newton’s Method*; [Grippo, Lampariello & Lucidi 1989](https://doi.org/10.1007/bf00940345), *A truncated Newton method with nonmonotone line search for unconstrained optimization*


### Smoothed Mini-Batch Normalized SGD under Heavy-Tailed Oracles

`PaperLib.Optimization.FirstOrder.NormalizedSGD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NormalizedSGD.lean) · 44 public theorems · 8 definitions · 1,252 lines

Flags: 4 formalization caveats

This module develops the reusable, domain-agnostic convergence theory of Smoothed Mini-Batch Normalized Stochastic Gradient Descent (NSGD) under heavy-tailed $p$-th bounded central moment ($p$-BCM, $p \in (1, 2]$) stochastic first-order oracles on real Hilbert spaces `H` for locally $(L_0, L_1)$-smooth objectives:

1. **$p$-BCM Stochastic First-Order Oracles & Mini-Batch Rollout**: `Optimization.IsPBCMOracle p σ D f g` packages $p \in (1, 2]$, $\sigma \ge 0$, joint Borel measurability of `Function.uncurry g`, integrability of `z ↦ ‖g x z - gradient f x‖ ^ p`, unbiasedness `∫ z, g x z ∂D = gradient f x`, and `∫ z, ‖g x z - gradient f x‖ ^ p ∂D ≤ σ ^ p`, together with monotonicity in $\sigma$, the noiseless exact-gradient instance whenever `Continuous (gradient f)`, and the mini-batch rollout (`Optimization.miniBatchGrad`, `Optimization.smoothedMiniBatchNSGDStep`, `Optimization.smoothedMiniBatchNSGDIter`).
2. **Ball Confinement, Integrability, Telescoping Descent & Calibrated $\varepsilon$-Stationarity**: Deterministic closed-ball confinement `‖x_j - x₀‖ ≤ j * η`, Borel measurability of the rollout, Bochner integrability of objective values and gradient norms without finite dimensionality, adaptedness to past mini-batches, decoupled mini-batch deviation bounds with rates $2 \sigma / b^{1 - 1/p}$ and $2 \sqrt{2} \sigma / b^{1 - 1/p}$, expected telescoping average-gradient bounds, and calibrated parameters (`Optimization.nsgdStepsize`, `Optimization.nsgdBatchSize`, `Optimization.nsgdHorizon`) achieving expected uniform-iterate $\frac{6}{7} \varepsilon$-stationarity with explicit sample-complexity upper bounds on `b * T`.
3. **Non-Vacuity & Sharpness Witnesses**: `Optimization.exists_nontrivial_smoothedMiniBatchNSGD_witness` exhibits a concrete non-degenerate witness on `EuclideanSpace ℝ (Fin 2)` with fair-coin Rademacher noise on `Bool` jointly satisfying all calibrated convergence hypotheses, while `Optimization.exists_biased_oracle_violates_nsgd_stationarity` proves sharpness of unbiasedness.

**Main declarations**

- **$p$-BCM oracle & mini-batch rollout**: `Optimization.IsPBCMOracle`, `Optimization.isPBCMOracle_def`, `Optimization.isPBCMOracle_iff`, `Optimization.IsPBCMOracle.mono_sigma`, `Optimization.isPBCMOracle_const_gradient`, `Optimization.IsLocalL0L1Smooth.isPBCMOracle_const_gradient`, `Optimization.miniBatchGrad`, `Optimization.miniBatchGrad_def`, `Optimization.miniBatchGrad_apply`, `Optimization.measurable_miniBatchGrad`, `Optimization.smoothedMiniBatchNSGDStep`, `Optimization.smoothedMiniBatchNSGDStep_def`, `Optimization.smoothedMiniBatchNSGDStep_apply`, `Optimization.smoothedMiniBatchNSGDIter`, `Optimization.smoothedMiniBatchNSGDIter_def`, `Optimization.smoothedMiniBatchNSGDIter_zero`, `Optimization.smoothedMiniBatchNSGDIter_succ`.
- **Confinement, integrability, telescoping descent & calibrated complexity**: `Optimization.norm_smoothedMiniBatchNSGDIter_sub_le`, `Optimization.measurable_smoothedMiniBatchNSGDIter`, `Optimization.IsLocalL0L1Smooth.integrable_apply_smoothedMiniBatchNSGDIter`, `Optimization.IsLocalL0L1Smooth.integrable_norm_gradient_smoothedMiniBatchNSGDIter`, `Optimization.smoothedMiniBatchNSGDIter_castSucc_update_self`, `Optimization.integral_norm_miniBatchGrad_iter_sub_le`, `Optimization.integral_norm_miniBatchGrad_iter_sub_le_two_sqrt_two`, `Optimization.avg_integral_norm_gradient_smoothedMiniBatchNSGD_le_four_sigma`, `Optimization.avg_integral_norm_gradient_smoothedMiniBatchNSGD_le`, `Optimization.nsgdStepsize`, `Optimization.nsgdStepsize_def`, `Optimization.nsgdBatchSize`, `Optimization.nsgdBatchSize_def`, `Optimization.one_le_nsgdBatchSize`, `Optimization.nsgdHorizon`, `Optimization.nsgdHorizon_def`, `Optimization.one_le_nsgdHorizon`, `Optimization.integral_uniform_norm_gradient_smoothedMiniBatchNSGD_le_six_sevenths`, `Optimization.integral_uniform_norm_gradient_smoothedMiniBatchNSGD_le`, `Optimization.nsgdBatchSize_mul_nsgdHorizon_le`, `Optimization.nsgdBatchSize_mul_nsgdHorizon_le_dominant`.
- **Non-vacuity & sharpness witnesses**: `Optimization.exists_nontrivial_smoothedMiniBatchNSGD_witness`, `Optimization.exists_biased_oracle_violates_nsgd_stationarity`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nemirovski, Juditsky, Lan & Shapiro 2009](https://doi.org/10.1137/070704277), *Robust Stochastic Approximation Approach to Stochastic Programming*; [Bottou, Curtis & Nocedal 2018](https://doi.org/10.1137/16m1080173), *Optimization Methods for Large-Scale Machine Learning*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Norm-Ball Linear Minimization Oracles, Sharp Operators, Dual Smoothness, and Modular Norms

`PaperLib.Optimization.FirstOrder.NormedLMO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NormedLMO.lean) · 72 public theorems · 5 definitions · 1,452 lines

Flags: 1 formalization caveat

General-norm linear minimization oracles (LMOs), Fenchel-conjugate subdifferential dualities, sharp operators, dual-norm gradient smoothness with segment-integration descent, weighted modular product norms on `PiLp 2 F`, and linear and $O(1/\sqrt{k})$ decay recurrences on real inner product spaces:

1. **Dual-norm subadditivity and norm balls**: triangle inequalities (`subadd_left`, `subadd_right`), automatic lower semicontinuity under `TauCeti.IsDualNormPair`, and norm balls `Optimization.normBall` with zero-membership, convexity, closedness, and positive dilation.
2. **Norm-ball LMOs**: compactness-free characterization `Optimization.isLinearMinOracle_normBall_iff` for `IsLinearMinOracle (normBall p ρ) s v`, radius scaling, and explicit Euclidean witnesses `Optimization.isLinearMinOracle_normBall_norm`.
3. **Fenchel conjugates, subdifferentials, and sharp operators**: exact conjugate `Optimization.fenchelConjugate_erealIndicator_normBall` of the norm-ball indicator, bidirectional Fenchel–Moreau LMO equivalence, quadratic dual conjugate `Optimization.fenchelConjugate_half_sq`, unconditional sharp-operator identities (`Optimization.IsSharpOperator.inner_eq_norm_sq`, `Optimization.IsSharpOperator.norm_eq_dual`, `Optimization.IsSharpOperator.inner_eq_dual_sq`), homogeneity, and norm-ball LMO correspondence.
4. **Dual-norm smoothness and non-Euclidean descent**: domain-restricted dual-norm Lipschitz gradients `Optimization.HasDualLipschitzGradOn` and the convex segment-integration descent lemma `Optimization.HasDualLipschitzGradOn.apply_le` without finite-dimensional assumptions.
5. **Modular product max-norms**: block-weighted `Optimization.modularMaxNorm` and dual `Optimization.modularSumNorm` on `PiLp 2 F`, dual-norm pairing, and coordinatewise block splitting of the modular norm-ball LMO.
6. **Optimization recurrences**: $0$-based and $1$-based constant-bias geometric contraction bounds and the $O(1/\sqrt{k})$ square-root decay recurrence bounds.
7. **Witnesses and sharpness counterexamples**: positive LMO, sharp-operator, non-Euclidean descent, and `Fin 2` weighted modular-splitting witnesses on `ℝ` and `PiLp 2`, plus sharpness counterexamples for the exponent shift `k - 1` and factor `2 * u 1`.

**Main declarations**

- **Dual norms & balls**: `TauCeti.IsDualNormPair.subadd_left`, `.subadd_right`, `.lowerSemicontinuous_left`, `.lowerSemicontinuous_right`, `Optimization.normBall`, `Optimization.zero_mem_normBall`, `Optimization.convex_normBall`, `Optimization.isClosed_normBall`, `Optimization.normBall_smul_eq`.
- **Norm-ball LMOs**: `Optimization.isLinearMinOracle_normBall_iff`, `Optimization.IsLinearMinOracle.inner_eq_neg_mul_dual`, `Optimization.isLinearMinOracle_normBall_smul_iff`, `Optimization.IsLinearMinOracle.scale_normBall_radius`, `Optimization.isLinearMinOracle_normBall_norm`.
- **Conjugates, subdifferentials & sharp operators**: `Optimization.fenchelConjugate_erealIndicator_normBall`, `Optimization.IsLinearMinOracle.mem_subdifferential_fenchelConjugate_erealIndicator`, `Optimization.mem_subdifferential_fenchelConjugate_erealIndicator_iff`, `Optimization.IsSharpOperator`, `Optimization.fenchelConjugate_half_sq`, `Optimization.IsSharpOperator.mem_subdifferential_fenchelConjugate_half_sq`, `Optimization.isSharpOperator_iff_mem_subdifferential_fenchelConjugate_half_sq`, `Optimization.IsSharpOperator.norm_le_dual`, `.inner_eq_dual_sq`, `.norm_eq_dual`, `.inner_eq_norm_sq`, `Optimization.isSharpOperator_iff_norm_le_and_inner_eq`, `Optimization.IsSharpOperator.smul`, `Optimization.isSharpOperator_of_isLinearMinOracle_normBall`, `Optimization.isSharpOperator_iff_isLinearMinOracle_normBall`.
- **Dual smoothness & modular norms**: `Optimization.HasDualLipschitzGradOn`, `Optimization.HasDualLipschitzGradOn.apply_le`, `Optimization.modularMaxNorm`, `Optimization.modularSumNorm`, `Optimization.isDualNormPair_modularMaxNorm_modularSumNorm`, `Optimization.isLinearMinOracle_normBall_modularMaxNorm_iff`.
- **Recurrences & witnesses**: `Optimization.le_of_linear_recurrence_const_zero`, `Optimization.le_of_linear_recurrence_const`, `Optimization.le_div_sqrt_of_sqrt_decay_recurrence`, `Optimization.le_four_mul_div_sqrt_of_sqrt_decay_recurrence`, `Optimization.isLinearMinOracle_normBall_real_witness`, `Optimization.isSharpOperator_real_witness`, `Optimization.hasDualLipschitzGradOn_real_apply_le_witness`, `Optimization.isLinearMinOracle_normBall_modularMaxNorm_fin2_witness`, `Optimization.isSharpOperator_modularMaxNorm_fin2_witness`, `Optimization.exists_linear_recurrence_const_pow_self_false`, `Optimization.exists_sqrt_decay_recurrence_without_two_mul_false`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Juditsky & Nemirovski 2015](https://doi.org/10.1007/s10107-015-0876-3), *Solving variational inequalities with monotone operators on domains given by Linear Minimization Oracles*; [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Normed Relaxed Smoothness, Dual-Norm Bounds, and Linear Minimization Oracles

`PaperLib.Optimization.FirstOrder.NormedRelaxedSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NormedRelaxedSmoothness.lean) · 62 public theorems · 5 definitions · 1,278 lines

Generalized symmetric $(L_0, L_1)$-gradient smoothness and $(M_0, M_1)$-Hessian smoothness measured in an arbitrary real Banach norm `F` paired with a real inner product space `E` via a continuous linear equivalence `e : E ≃L[ℝ] F` and its dual norm on `StrongDual ℝ F` (via `NonsmoothOptimization.dualOfInner`), following the arbitrary-norm relaxed smoothness framework of Chen et al. (2023).

**Main declarations (`namespace Optimization`)**

- **Dual-norm continuous linear maps and norm equivalence**: `dualOfInnerCLM` (`_def`, `_apply`, `dualOfInnerCLM_opNorm_le`), `dualOpCLM` (`_def`, `_apply`, `dualOpCLM_add`, `dualOpCLM_sub`, `dualOpCLM_neg`, `dualOpCLM_smul`, `dualOpCLM_zero`, `norm_dualOpCLM_sub`, `norm_dualOfInner_apply_le_dualOpCLM`, `norm_dualOpCLM_le_iff`, `norm_dualOpCLM_le_opNorm`), `norm_le_opNorm_symm_mul`, `norm_le_opNorm_mul_dualOfInner`.
- **Linear minimization oracles on arbitrary norm balls**: `lmo_closedBall_preimage_inner_eq`, `exists_isLinearMinOracle_closedBall_preimage`.
- **Symmetric `(L₀, L₁)` gradient smoothness**: `IsRelaxedGradLipschitz` (`_def`, `_iff`, `.nonneg_left`, `.nonneg_right`, `.differentiable`, `.bddAbove_segment`, `.norm_dualOfInner_sub_le`, `.mono`, `isRelaxedGradLipschitz_of_continuous_gradient`, `isRelaxedGradLipschitz_of_lipschitz_grad`, `.lipschitzOnWith_gradient_segment`, `.continuousOn_gradient_segment`, `.absolutelyContinuousOnInterval_localSmoothness`), together with Grönwall-based exponential local smoothness (`IsRelaxedGradLipschitz.localSmoothness_le_mul_exp`), gradient increment (`IsRelaxedGradLipschitz.norm_dualOfInner_gradient_sub_le_exp`), Bregman divergence descent (`bregmanDivergence_eq_sub_inner_gradient`, `IsRelaxedGradLipschitz.bregmanDivergence_le_exp`, `IsRelaxedGradLipschitz.grad_sub_le_exp`), and second-order Hessian dual-norm bounds (`IsRelaxedGradLipschitz.dualOpNorm_hessian_le`, `.dualOpNorm_hessian_le_of_contDiffAt`, `.dualOpNorm_hessian_le_of_contDiff`).
- **Symmetric `(M₀, M₁)` Hessian smoothness and second-order Taylor remainder**: `IsRelaxedHessianLipschitz` (`_def`, `_iff`, `.nonneg_left`, `.nonneg_right`, `.differentiable`, `.differentiable_gradient`, `.continuous_gradient`, `.bddAbove_segment`, `.norm_dualOpCLM_sub_le`, `.mono`), `secondOrderTaylorErr` (`_def`, `_self`), and `norm_dualOfInner_secondOrderTaylorErr_le`.
- **Non-vacuity and sharpness witnesses**: `isRelaxedGradLipschitz_half_norm_sq`, `isRelaxedHessianLipschitz_half_norm_sq`, `not_isRelaxedGradLipschitz_half_norm_sq_of_lt`, `isRelaxedGradLipschitz_exp`, `isRelaxedHessianLipschitz_exp`, `not_lipschitz_grad_exp`, `not_isRelaxedGradLipschitz_exp_zero`, `isLinearMinOracle_closedBall_l2`, `isLinearMinOracle_closedBall_linfty`, `norm_dualOfInner_piLp_idCLE_two_top_eq`.
- All results are proved under standard Lean axioms.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Juditsky & Nemirovski 2015](https://doi.org/10.1007/s10107-015-0876-3), *Solving variational inequalities with monotone operators on domains given by Linear Minimization Oracles*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Constant Nullspace Strong Convexity (CNSC), PL Inequality, and Gradient Descent Rates

`PaperLib.Optimization.FirstOrder.NullspaceStrongConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/NullspaceStrongConvexity.lean) · 41 public theorems · 5 definitions · 1,133 lines

Coordinate-free Hilbert-space theory and finite-dimensional separation witnesses for Constant Nullspace Strong Convexity (CNSC):

1. **CNSC and $L$-Smoothness (`Optimization.IsCnsc`, `Optimization.IsLSmooth`)**:
- `C²` subspace-factored objectives `f : E → ℝ` along a closed linear subspace `Φ ≤ E` with `m * ‖v‖ ^ 2 ≤ ⟪v, TauCeti.hessianOperator f y v⟫_ℝ` for all `v ∈ Φ` (`m ≥ 0`).
- Bidirectional bridges between `Optimization.IsLSmooth`, `TauCeti.HasLipschitzGrad`, and global operator-norm bounds `‖TauCeti.hessianOperator f y‖ ≤ L`, plus the curvature-smoothness inequality `m ≤ L` on nontrivial subspaces `Φ ≠ ⊥`.
2. **Directional Second-Order Taylor, Projected Minimizer, PL Inequality & GD Linear Rate**:
- `Optimization.directional_second_order_taylor`, `Optimization.IsCnsc.sub_ge_inner_add_half_norm_sq`, `Optimization.IsCnsc.convexOn`, `Optimization.IsCnsc.existsUnique_projected_isMinOn`, `Optimization.IsCnsc.isMinOn_iff_starProjection_eq`, `Optimization.IsCnsc.sub_le_inv_two_mul_norm_grad_sq`, `Optimization.IsCnsc.pl_ineq`, and `Optimization.IsCnsc.isPolyakLojasiewicz`.
- `Optimization.constStepGdIter`, `Optimization.IsCnsc.starProjection_orthogonal_constStepGdIter`, `Optimization.IsCnsc.constStepGdIter_sub_isMinOn_step`, `Optimization.IsCnsc.constStepGdIter_sub_isMinOn_le`, and `Optimization.IsCnsc.norm_starProjection_constStepGdIter_sub_sq_le`.
3. **Rank-2 CNSC Separation Witness on $\mathbb{R}^4$**:
- `Optimization.exists_fin4_rank2_cnsc_witness` exhibiting a non-quadratic `C²` objective on a proper nontrivial 2-dimensional subspace `Φ ≤ ℝ^4` (`Φ ≠ ⊥`, `Φ ≠ ⊤`) that is CNSC (`m = 2`) and `5`-smooth, fails full-space `μ`-strong convexity for every `μ > 0`, satisfies global PL, and converges at geometric rate `(3 / 5) ^ k` under gradient descent while preserving `Φᗮ`.

**Main declarations**

- `Optimization.IsCnsc`, `Optimization.isCnsc_def`, `Optimization.isCnsc_iff`, `Optimization.isCnsc_iff_starProjection`, `Optimization.IsCnsc.le_of_isLSmooth`.
- `Optimization.IsLSmooth`, `Optimization.isLSmooth_def`, `Optimization.isLSmooth_iff`, `Optimization.isLSmooth_iff_lipschitz`, `Optimization.isLSmooth_of_norm_hessianOperator_le`.
- `Optimization.directional_second_order_taylor`, `Optimization.IsCnsc.sub_ge_inner_add_half_norm_sq`, `Optimization.IsCnsc.convexOn`, `Optimization.IsCnsc.existsUnique_projected_isMinOn`, `Optimization.IsCnsc.isMinOn_iff_starProjection_eq`, `Optimization.IsCnsc.sub_le_inv_two_mul_norm_grad_sq`, `Optimization.IsCnsc.pl_ineq`, `Optimization.IsCnsc.isPolyakLojasiewicz`.
- `Optimization.constStepGdIter`, `Optimization.constStepGdIter_eq_iterate`, `Optimization.IsCnsc.starProjection_orthogonal_constStepGdIter`, `Optimization.IsCnsc.constStepGdIter_sub_isMinOn_step`, `Optimization.IsCnsc.constStepGdIter_sub_isMinOn_le`, `Optimization.IsCnsc.norm_starProjection_constStepGdIter_sub_sq_le`.
- `Optimization.exists_fin4_rank2_cnsc_witness`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Necoara, Nesterov & Glineur 2018](https://doi.org/10.1007/s10107-018-1232-1), *Linear convergence of first order methods for non-strongly convex optimization*; [Karimi, Nutini & Schmidt 2016](https://doi.org/10.1007/978-3-319-46128-1_50), *Linear Convergence of Gradient and Proximal-Gradient Methods Under the Polyak-Łojasiewicz Condition*; [Luo & Tseng 1992](https://doi.org/10.1137/0330025), *On the Linear Convergence of Descent Methods for Convex Essentially Smooth Minimization*


### Nonconvex Optimization Growth, Dissipativity, and Local Self-Concordance Conditions

`PaperLib.Optimization.FirstOrder.ObjectiveGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/ObjectiveGrowth.lean) · 68 public theorems · 9 definitions · 1,108 lines

Nonconvex and smooth optimization growth, dissipativity, Kurdyka–Łojasiewicz, and Bach local self-concordance conditions on real inner product, normed, and seminormed spaces:

1. **Restricted secant inequality (`RSI`)**: `Optimization.IsRestrictedSecant`, together with Fermat stationarity at the minimizer, inner-product gradient lower bounds, and minimizer uniqueness.
2. **Unique quasar-convexity**: `Optimization.IsQuasarConvexUnique`, together with conversions from strong convexity and unique-minimizer global convexity.
3. **Dissipativity and linear gradient growth**: `Optimization.IsDissipativeGrad`, `Optimization.HasLinearGrowthGrad`, and `Optimization.HasLipschitzObj`.
4. **Kurdyka–Łojasiewicz gap inequality**: `Optimization.IsKurdykaLojasiewiczGap`, including the exact square-root equivalence with `TauCeti.IsPolyakLojasiewicz`.
5. **Bach local self-concordance and decay factor**: `Optimization.IsBachLocalSelfConcordant`, automatic global convexity from the third-derivative bound, and `Optimization.bachDecayFactor` with its integral representation, bounds, and antitonicity.
6. **Implication graph, self-bounding transfer, and nonconvex witness**: bridges among strong convexity, `RSI`, unique quasar-convexity, `PL`, gradient Lipschitzness, objective Lipschitzness, linear gradient growth, dissipativity, and Kurdyka–Łojasiewicz gap bounds; the self-bounding transfer inequality; and the 1D nonconvex `RSI` witness `Optimization.nonconvexRsiWitness`.

**Main declarations**

- `Optimization.IsRestrictedSecant`, `Optimization.isRestrictedSecant_def`, `Optimization.isRestrictedSecant_iff`, `Optimization.IsRestrictedSecant.pos`, `Optimization.IsRestrictedSecant.hasFDerivAt`, `Optimization.IsRestrictedSecant.isMinOn`, `Optimization.IsRestrictedSecant.ineq`, `Optimization.IsRestrictedSecant.grad_xStar_eq_zero`, `Optimization.IsRestrictedSecant.mul_norm_sq_le_inner_grad`, `Optimization.IsRestrictedSecant.unique_isMinOn`.
- `Optimization.IsQuasarConvexUnique`, `Optimization.isQuasarConvexUnique_def`, `Optimization.isQuasarConvexUnique_iff`, `Optimization.IsQuasarConvexUnique.isQuasarConvexAt`, `Optimization.IsQuasarConvexUnique.unique_isMinOn`, `Optimization.IsQuasarConvexUnique.gamma_pos`, `Optimization.IsQuasarConvexUnique.gamma_le_one`, `Optimization.IsQuasarConvexUnique.isMinOn`, `Optimization.IsQuasarConvexUnique.hasFDerivAt`, `Optimization.strongConvexOn_implies_isQuasarConvexUnique`, `Optimization.convexOn_implies_isQuasarConvexUnique`.
- `Optimization.IsDissipativeGrad`, `Optimization.isDissipativeGrad_def`, `Optimization.isDissipativeGrad_iff`, `Optimization.IsDissipativeGrad.a_pos`, `Optimization.IsDissipativeGrad.b_pos`, `Optimization.IsDissipativeGrad.ineq`.
- `Optimization.HasLinearGrowthGrad`, `Optimization.hasLinearGrowthGrad_def`, `Optimization.hasLinearGrowthGrad_iff`, `Optimization.HasLinearGrowthGrad.pos`, `Optimization.HasLinearGrowthGrad.norm_le`.
- `Optimization.HasLipschitzObj`, `Optimization.hasLipschitzObj_def`, `Optimization.hasLipschitzObj_iff`, `Optimization.HasLipschitzObj.pos`, `Optimization.HasLipschitzObj.abs_sub_le`.
- `Optimization.IsKurdykaLojasiewiczGap`, `Optimization.isKurdykaLojasiewiczGap_def`, `Optimization.isKurdykaLojasiewiczGap_iff`, `Optimization.IsKurdykaLojasiewiczGap.monotoneOn`, `Optimization.IsKurdykaLojasiewiczGap.apply_zero`, `Optimization.IsKurdykaLojasiewiczGap.pos`, `Optimization.IsKurdykaLojasiewiczGap.le_apply`, `Optimization.IsKurdykaLojasiewiczGap.phi_le_norm`, `Optimization.isPolyakLojasiewicz_iff_isKurdykaLojasiewiczGap_sqrt`.
- `Optimization.IsBachLocalSelfConcordant`, `Optimization.isBachLocalSelfConcordant_def`, `Optimization.isBachLocalSelfConcordant_iff`, `Optimization.IsBachLocalSelfConcordant.pos`, `Optimization.IsBachLocalSelfConcordant.contDiff`, `Optimization.IsBachLocalSelfConcordant.ineq`, `Optimization.IsBachLocalSelfConcordant.convexOn`.
- `Optimization.bachDecayFactor`, `Optimization.bachDecayFactor_def`, `Optimization.bachDecayFactor_apply`, `Optimization.bachDecayFactor_zero_right`, `Optimization.bachDecayFactor_pos`, `Optimization.bachDecayFactor_le_one`, `Optimization.bachDecayFactor_eq_integral`, `Optimization.bachDecayFactor_antitoneOn`.
- `Optimization.strongConvexOn_of_monotone_grad`, `Optimization.isRestrictedSecant_of_strongConvexOn`, `Optimization.isPolyakLojasiewicz_of_strongConvexOn`, `Optimization.isDissipativeGrad_of_strongConvexOn`, `Optimization.isRestrictedSecant_of_isPolyakLojasiewicz_of_isQuasarConvexAt_of_hasLipschitzGrad`, `Optimization.isPolyakLojasiewicz_of_isRestrictedSecant_of_hasLipschitzGrad`, `Optimization.isDissipativeGrad_of_isRestrictedSecant_of_hasLinearGrowthGrad`, `Optimization.hasLinearGrowthGrad_of_hasLipschitzGrad`, `Optimization.hasLinearGrowthGrad_of_hasLipschitzObj`, `Optimization.isKurdykaLojasiewiczGap_of_isQuasarConvexAt_of_isDissipativeGrad`, `Optimization.isDissipativeGrad_of_isPolyakLojasiewicz_of_isQuasarConvexAt_of_hasLipschitzGrad`, `Optimization.sub_le_of_sq_norm_grad_le_mul_sub`.
- `Optimization.nonconvexRsiWitness`, `Optimization.nonconvexRsiWitness_def`, `Optimization.nonconvexRsiWitness_apply`, `Optimization.isRestrictedSecant_nonconvexRsiWitness_and_not_convexOn`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Drusvyatskiy & Lewis 2018](https://doi.org/10.1287/moor.2017.0889), *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*; [Karimi, Nutini & Schmidt 2016](https://doi.org/10.1007/978-3-319-46128-1_50), *Linear Convergence of Gradient and Proximal-Gradient Methods Under the Polyak-Łojasiewicz Condition*; [Necoara, Nesterov & Glineur 2018](https://doi.org/10.1007/s10107-018-1232-1), *Linear convergence of first order methods for non-strongly convex optimization*


### One-Point Spherical Gradient Estimation for Randomized Ball Smoothing

`PaperLib.Optimization.FirstOrder.OnePointSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OnePointSmoothing.lean) · 7 public theorems · 0 definitions · 225 lines

This module packages the core analytic properties of uniform unit-ball randomized smoothing for globally Lipschitz convex objectives on any finite-dimensional real inner product space of positive dimension (convexity preservation, Lipschitz preservation, uniform approximation, and everywhere Fréchet differentiability with gradient given by the expected one-point spherical estimator), and exhibits an explicit one-dimensional quartic counterexample (`f t = t ^ 4`, `δ = 1`) separating sphere smoothing from ball smoothing. Every result is proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Optimization.ballSmoothedFun_properties`: for `1 ≤ Module.finrank ℝ E`, `0 < δ`, and convex `L₀`-Lipschitz `f : E → ℝ`, `NonsmoothOptimization.ballSmoothedFun δ f` is convex, `L₀`-Lipschitz, uniformly within `δ * L₀` of `f`, and everywhere Fréchet differentiable with gradient equal to the expected one-point spherical estimator.
- `PaperLib.Optimization.sphereSmoothedFun_one_quartic_eq`: closed form `((x + 1) ^ 4 + (x - 1) ^ 4) / 2` for unit-sphere smoothing of `t ↦ t ^ 4` on `ℝ`.
- `PaperLib.Optimization.deriv_sphereSmoothedFun_one_quartic_at_one`: derivative `16` of the unit-sphere smoothing of `t ↦ t ^ 4` at `x = 1`.
- `PaperLib.Optimization.onePointEstimator_quartic_at_one`: the expected one-point spherical estimator of `t ↦ t ^ 4` at `x = 1` and `δ = 1` equals `8`.
- `PaperLib.Optimization.deriv_sphereSmoothedFun_quartic_ne_onePointEstimator`: strict separation (`16 ≠ 8`) showing the one-point spherical estimator is not unbiased for sphere smoothing.
- `PaperLib.Optimization.ballSmoothedFun_one_quartic_eq`: closed form `((x + 1) ^ 5 - (x - 1) ^ 5) / 10` for unit-ball smoothing of `t ↦ t ^ 4` on `ℝ`.
- `PaperLib.Optimization.deriv_ballSmoothedFun_one_quartic_at_one`: derivative `8` of the unit-ball smoothing of `t ↦ t ^ 4` at `x = 1`, matching the expected one-point estimator.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Flaxman, Kalai & McMahan 2004](https://arxiv.org/abs/cs/0408007), *Online convex optimization in the bandit setting: gradient descent without a gradient*; [Duchi, Bartlett & Wainwright 2012](https://doi.org/10.1109/cdc.2012.6426698), *Randomized smoothing for (parallel) stochastic optimization*; [Shamir 2015](https://arxiv.org/abs/1507.08752), *An Optimal Algorithm for Bandit and Zero-Order Convex Optimization with Two-Point Feedback*


### One-Sided Hölder Gradient Smoothness and Gradient Descent Preliminaries

`PaperLib.Optimization.FirstOrder.OneSidedHolder.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OneSidedHolder/Basic.lean) · 32 public theorems · 2 definitions · 420 lines

Foundational definitions and analytic tools for first-order optimization under one-sided `(ν, M)`-Hölder gradient bounds with respect to a general seminorm `N` on a real inner product space `E`:

- **Definite seminorm metric equivalence**: `Seminorm.IsDefinite.exists_pos_norm_equiv`, `Seminorm.IsDefinite.lipschitzWith`, `Seminorm.IsDefinite.uniformContinuous`, `Seminorm.IsDefinite.continuous`, and `Seminorm.IsDefinite.isBounded_iff_bddAbove_image`.
- **One-sided `(ν, M)`-Hölder gradient smoothness**: `Optimization.HasOneSidedHolderGrad`, its basic algebraic and monotonicity API (`mono_const`, `subset`, `mono_seminorm`, `add`, `const_smul`), and bridges from `Optimization.HasHolderGradOn` and `TauCeti.HasLipschitzGrad`.
- **Gradient descent sequences**: `Optimization.IsGradientDescentSeq` and its identifications with `PaperLib.Optimization.spanFirstOrderIter` and `Optimization.gradDescentIter`.
- **Real `limsup` and series convergence lemmas**: pure real-valued `Filter.limsup` equivalence `Optimization.tendsto_zero_iff_isBoundedUnder_le_and_limsup_eq_zero`, divergence of partial sums (`Optimization.not_summable_iff_tendsto_sum_range_atTop`), `Set.Ioo`-indicator summability, monotone convergence on `Set.Ici`, quasi-monotone summable variation, sublinear partial-sum bounds, and Young-coupled `rpow` summability.

**Public declarations** (extracted from source; the module docstring lists none)

`IsDefinite.exists_pos_norm_equiv`, `IsDefinite.lipschitzWith`, `IsDefinite.uniformContinuous`, `IsDefinite.continuous`, `IsDefinite.isBounded_iff_bddAbove_image`, `HasOneSidedHolderGrad`, `hasOneSidedHolderGrad_def`, `hasOneSidedHolderGrad_iff`, `HasOneSidedHolderGrad.nu_nonneg`, `HasOneSidedHolderGrad.nu_le_one`, `HasOneSidedHolderGrad.one_add_nu_pos`, `HasOneSidedHolderGrad.nonneg`, `HasOneSidedHolderGrad.hasFDerivAt`, `HasOneSidedHolderGrad.apply_le`, `HasOneSidedHolderGrad.mono_const`, `HasOneSidedHolderGrad.subset`, `HasOneSidedHolderGrad.mono_seminorm`, `HasOneSidedHolderGrad.add`, `HasOneSidedHolderGrad.const_smul`, `HasHolderGradOn.hasOneSidedHolderGrad`, `HasOneSidedHolderGrad.of_hasLipschitzGrad`, `IsGradientDescentSeq`, `isGradientDescentSeq_def`, `isGradientDescentSeq_iff`, `IsGradientDescentSeq.succ`, `IsGradientDescentSeq.spanFirstOrderIter_eq`, `IsGradientDescentSeq.const_step_eq_gradDescentIter`, `tendsto_zero_iff_isBoundedUnder_le_and_limsup_eq_zero`, `not_summable_iff_tendsto_sum_range_atTop`, `summable_indicator_Ioo_iff`, `exists_tendsto_of_antitoneOn_Ici_bddBelow`, `exists_tendsto_and_summable_abs_sub_of_sub_le`, `summable_of_partial_sum_sub_pow_le`, `summable_rpow_mul_of_summable_sq`

**Literature-linked results**

- *theorem, close match* — Norm equivalence and Lipschitz continuity of definite seminorms on finite-dimensional spaces, algebraic closure of one-sided Hölder gradient bounds, and bridges from Hölder and Lipschitz gradients. (26 declarations; Nesterov 2014)
- *theorem, related* — Real limsup convergence criteria and quasi-monotone series summability lemmas supporting inexact and Hölder-smooth gradient analysis. (6 declarations; Devolder, Glineur & Nesterov 2014)

**Sources**: [Nesterov 2014](https://doi.org/10.1007/s10107-014-0790-0), *Universal gradient methods for convex optimization problems*; [Devolder, Glineur & Nesterov 2014](https://doi.org/10.1007/s10107-013-0677-5), *First-order methods of smooth convex optimization with inexact oracle*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*


### Gradient Descent Convergence under One-Sided Hölder Gradient Bounds

`PaperLib.Optimization.FirstOrder.OneSidedHolder.Descent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OneSidedHolder/Descent.lean) · 9 public theorems · 0 definitions · 744 lines

Convergence and total-variation estimates for discrete gradient descent trajectories `x (n + 1) = x n - γ n • gradient f (x n)` on a real inner product space `E` under a one-sided `(α, c)`-Hölder gradient bound on a convex domain `C`:

- **One-step descent identities and inequalities**: `Optimization.IsGradientDescentSeq.step_identity` and `Optimization.HasOneSidedHolderGrad.descent_step_le`.
- **Convergence for bounded-below trajectories**: `Optimization.HasOneSidedHolderGrad.converges` and `Optimization.HasOneSidedHolderGrad.converges_of_limsup_eq_zero`.
- **Summability of the Hölder remainder and total-variation bound**: `Optimization.HasOneSidedHolderGrad.summable_holder_remainder` and `Optimization.HasOneSidedHolderGrad.tsum_abs_diff_le`.
- **Stronger convergence on bounded domains**: `Optimization.HasOneSidedHolderGrad.bounded_tendsto_zero` and `Optimization.HasOneSidedHolderGrad.bounded_converges`.
- **Non-degenerate witness**: `Optimization.exists_hasOneSidedHolderGrad_descent_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsGradientDescentSeq.step_identity`, `HasOneSidedHolderGrad.descent_step_le`, `HasOneSidedHolderGrad.converges`, `HasOneSidedHolderGrad.converges_of_limsup_eq_zero`, `HasOneSidedHolderGrad.summable_holder_remainder`, `HasOneSidedHolderGrad.tsum_abs_diff_le`, `HasOneSidedHolderGrad.bounded_tendsto_zero`, `HasOneSidedHolderGrad.bounded_converges`, `exists_hasOneSidedHolderGrad_descent_witness`

**Literature-linked results**

- *theorem, close match* — One-step Hölder descent inequality, objective convergence, remainder and total-variation summability, and vanishing gradient seminorms for variable-step gradient descent under one-sided Hölder smoothness. (9 declarations; Nesterov 2014)

**Sources**: [Nesterov 2014](https://doi.org/10.1007/s10107-014-0790-0), *Universal gradient methods for convex optimization problems*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*


### Online Gradient Descent (Zinkevich)

`PaperLib.Optimization.FirstOrder.OnlineGradientDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OnlineGradientDescent.lean) · 13 public theorems · 2 definitions · 376 lines

Formalization of projected online gradient descent (OGD) in a real Hilbert space `H` over a nonempty, closed, convex feasible set `K ⊆ H`, following Zinkevich (2003).

**Main declarations**

- `Optimization.ogdStep`, `Optimization.ogdStep_def`, `Optimization.ogdStep_mem`: single projected gradient descent step `P_K(w - η • g)` using the Hilbert metric projection `convexProjection`.
- `Optimization.ogdIterate`, `Optimization.ogdIterate_def`, `Optimization.ogdIterate_zero`, `Optimization.ogdIterate_succ`, `Optimization.ogdIterate_mem`: discrete-time OGD trajectory initialized at `w₀` with gradient sequence `g : ℕ → H`.
- `Optimization.ogdStep_eq_iff_isMinOn`, `Optimization.ogdStep_isMinOn`: proximal quadratic variational characterization identifying `ogdStep K η w g` as the unique minimizer over `K` of `u ↦ η * ⟪g, u⟫_ℝ + (1 / 2) * ‖u - w‖ ^ 2`.
- `Optimization.ogdStep_norm_sub_sq_le`: one-step potential inequality `2 * η * ⟪g, w - u⟫_ℝ ≤ ‖w - u‖ ^ 2 - ‖ogdStep K η w g - u‖ ^ 2 + η ^ 2 * ‖g‖ ^ 2`.
- `Optimization.linear_regret_ogdIterate_le`: Zinkevich's static linear regret bound over horizon `T`.
- `Optimization.convex_regret_ogdIterate_le`: static convex regret bound under first-order subgradient inequalities.
- `Optimization.linear_regret_ogdIterate_closedBall_zero_le`: specialization to the centered closed ball `Metric.closedBall (0 : H) D` initialized at `w₀ = 0`.
- `Optimization.exists_ogdIterate_closedBall_witness`: concrete non-vacuity witness on `EuclideanSpace ℝ (Fin 2)` in `Metric.closedBall 0 1` exhibiting both interior steps and active boundary projection.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Nemirovski, Juditsky, Lan & Shapiro 2009](https://doi.org/10.1137/070704277), *Robust Stochastic Approximation Approach to Stochastic Programming*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*


### Operator-Relative Convex Interpolation and Conjugate Smoothness Duality

`PaperLib.Optimization.FirstOrder.OperatorInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OperatorInterpolation.lean) · 41 public theorems · 3 definitions · 946 lines

Point-set first-order interpolation for operator-relative strongly convex functionals on real inner product and Hilbert spaces (Drori–Teboulle; Taylor–Hendrickx–Glineur; Bousselmi–Hendrickx–Glineur), coercive minimizer attainment under operator lower bounds, and Baillon–Haddad / Moreau–Yosida Legendre–Fenchel conjugate duality:

1. **Operator-relative strong convexity (`Optimization.IsOperatorStronglyConvex`)**: seminorm-relative strong convexity `f - (c / 2) ‖T ·‖² ∈ Γ₀(H)`, properness, lower semicontinuity, operator dominance (`of_norm_sq_le`, `mono`), `StrongConvexOn` equivalence, and Hilbert-adjoint shifted subdifferential calculus.
2. **Exact `(T, c)`-interpolation (`Optimization.IsOperatorInterpolable`, `Optimization.operatorInterpEnvelope`) and coercive minimizer attainment**: exact `(T, c)`-interpolation (`0 ≤ c`), canonical minimal envelope and minimality, isotropic and `Γ₀(H)` specializations, and unique minimizer attainment under `α * ‖v‖ ≤ ‖T v‖`.
3. **Baillon–Haddad co-coercivity and Legendre–Fenchel / Moreau–Yosida conjugate duality**: co-coercivity, `(1 / L)`-strong convexity of `fenchelConjugate`, Moreau–Yosida representation `φ^*(x) = (L / 2) ‖x‖² - e_L ψ (L • x)`, and primal–dual Fenchel-conjugate interpolation.
4. **Witnesses**: nontrivial positive/`Γ₀(H)` negative witnesses, projection vs. isotropic separation on `EuclideanSpace ℝ (Fin 2)`, and primal–dual sharpness.

**Main declarations**

- **Operator-relative strong convexity**: `Optimization.IsOperatorStronglyConvex`, `Optimization.isOperatorStronglyConvex_def`, `Optimization.isOperatorStronglyConvex_iff`, `Optimization.IsOperatorStronglyConvex.isProper`, `.lowerSemicontinuous`, `.of_norm_sq_le`, `.mono`, `.inGamma0`, `Optimization.isOperatorStronglyConvex_zero_iff`, `Optimization.isOperatorStronglyConvex_zero_op_iff`, `Optimization.isOperatorStronglyConvex_coe_iff_strongConvexOn`, `Optimization.sub_adjoint_mem_subdifferential_shift_iff`, `Optimization.IsOperatorStronglyConvex.toReal_add_inner_add_le`, `.mem_subdifferential_iff`.
- **Interpolation & coercive minimizers**: `Optimization.IsOperatorInterpolable`, `Optimization.isOperatorInterpolable_def`, `Optimization.isOperatorInterpolable_iff`, `Optimization.IsOperatorInterpolable.of_norm_sq_le`, `Optimization.operatorInterpEnvelope`, `Optimization.operatorInterpEnvelope_def`, `Optimization.operatorInterpEnvelope_apply`, `Optimization.operatorInterpEnvelope_eq_iSup`, `Optimization.isOperatorInterpolable_iff_forall`, `Optimization.operatorInterpEnvelope_interpolates_iff`, `Optimization.operatorInterpEnvelope_le_of_interpolates`, `Optimization.isStronglyConvexInterpolable_iff_forall`, `Optimization.isInGamma0Interpolable_iff_forall`, `Optimization.IsOperatorStronglyConvex.exists_minimizer_of_boundedBelow`, `Optimization.IsOperatorStronglyConvex.existsUnique_minimizer_of_boundedBelow`, `Optimization.existsUnique_minimizer_operatorInterpEnvelope`.
- **Conjugate duality**: `Optimization.add_inner_add_div_norm_grad_sub_sq_le`, `Optimization.div_norm_grad_sub_sq_le_inner`, `Optimization.mem_subdifferential_fenchelConjugate_grad`, `Optimization.isOperatorStronglyConvex_fenchelConjugate_of_smooth_convex`, `Optimization.fenchelConjugate_eq_coe_sub_moreauEnvelope`, `Optimization.convexOn_sub_moreauEnvelope_of_inv_stronglyConvex`, `Optimization.hasGradientAt_sub_moreauEnvelope_of_inv_stronglyConvex`, `Optimization.lipschitzWith_proximalMap_smul`, `Optimization.eq_proximalMap_smul_iff_mem_subdifferential`, `Optimization.isOperatorInterpolable_dual_of_smooth_convex`, `Optimization.fenchelConjugate_toReal_interpolates_of_inv_stronglyConvex`.
- **Witnesses**: `Optimization.exists_nontrivial_isOperatorStronglyConvex_and_not`, `Optimization.exists_operatorInterpolable_not_id_fin2`, `Optimization.exists_operatorInterpolable_not_dual_inv`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Taylor, Hendrickx & Glineur 2016](https://doi.org/10.1007/s10107-016-1009-3), *Smooth strongly convex interpolation and exact worst-case performance of first-order methods*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*


### Operator-Coupled Primal–Dual Saddle Points and Tilted Indicator Proximal Maps

`PaperLib.Optimization.FirstOrder.OperatorSaddlePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OperatorSaddlePoint.lean) · 34 public theorems · 5 definitions · 822 lines

Flags: 1 formalization caveat

Foundations of operator-coupled primal–dual saddle-point systems for composite convex optimization problems $\min_{x \in X} G(x) + F(K x)$ coupled through a continuous linear operator $K : X \to Y$ between real Hilbert spaces:

- **Saddle-point definitions and Lagrangian**: `PrimalDualSplitting.IsSaddlePoint`, `PrimalDualSplitting.operatorLagrangian`, `PrimalDualSplitting.saddleGap`, and `PrimalDualSplitting.tiltedIndicator` with basic regularity and subdifferential characterizations.
- **Duality, minimax, and fixed-point equivalences**: unconditional weak duality (`PrimalDualSplitting.weak_duality`), saddle-inequality equivalence and gap nonnegativity (`PrimalDualSplitting.isSaddlePoint_iff_saddle_inequality`, `PrimalDualSplitting.saddleGap_nonneg_of_isSaddlePoint`), Fenchel–Moreau subdifferential reciprocity and zero-gap optimality (`PrimalDualSplitting.isSaddlePoint_iff_mem_subdifferential_apply`, `PrimalDualSplitting.isSaddlePoint_iff_zero_duality_gap`, `PrimalDualSplitting.IsSaddlePoint.isMinOn_primal`, `PrimalDualSplitting.IsSaddlePoint.isMinOn_dual`, `PrimalDualSplitting.IsSaddlePoint.zero_mem_subdifferential_add_comp`), and the proximal fixed-point reformulation (`PrimalDualSplitting.isSaddlePoint_iff_proximalOp`).
- **Canonical proximal maps and conjugates**: Hilbert metric projection identification for linearly tilted indicators (`PrimalDualSplitting.proximalOp_tiltedIndicator`) and extended hyperrectangle specialization (`PrimalDualSplitting.proximalOp_tiltedIndicator_extendedBox`), quadratic self-conjugacy (`PrimalDualSplitting.fenchelConjugate_half_norm_sq`), and the scalar $\ell_1$ subdifferential (`PrimalDualSplitting.mem_subdifferential_abs_iff`).
- **Concrete witnesses**: nontrivial positive and negative saddle-point, tilted-indicator, and $\ell_1$-subdifferential witnesses on `EuclideanSpace ℝ (Fin 2)` and `ℝ`.

**Main declarations**

- `PrimalDualSplitting.IsSaddlePoint`, `PrimalDualSplitting.operatorLagrangian`, `PrimalDualSplitting.saddleGap`, `PrimalDualSplitting.tiltedIndicator`, `PrimalDualSplitting.isProperPotential_tiltedIndicator_iff`, `PrimalDualSplitting.convex_epigraph_tiltedIndicator`, `PrimalDualSplitting.lowerSemicontinuous_tiltedIndicator`, `PrimalDualSplitting.mem_subdifferential_tiltedIndicator_iff`.
- `PrimalDualSplitting.weak_duality`, `PrimalDualSplitting.isSaddlePoint_iff_saddle_inequality`, `PrimalDualSplitting.saddleGap_nonneg_of_isSaddlePoint`, `PrimalDualSplitting.isSaddlePoint_iff_mem_subdifferential_apply`, `PrimalDualSplitting.isSaddlePoint_iff_zero_duality_gap`, `PrimalDualSplitting.IsSaddlePoint.isMinOn_primal`, `PrimalDualSplitting.IsSaddlePoint.isMinOn_dual`, `PrimalDualSplitting.IsSaddlePoint.zero_mem_subdifferential_add_comp`, `PrimalDualSplitting.isSaddlePoint_iff_proximalOp`.
- `PrimalDualSplitting.proximalOp_tiltedIndicator`, `PrimalDualSplitting.proximalOp_tiltedIndicator_extendedBox`, `PrimalDualSplitting.fenchelConjugate_half_norm_sq`, `PrimalDualSplitting.mem_subdifferential_abs_iff`.
- `PrimalDualSplitting.exists_isSaddlePoint_and_not_fin2`, `PrimalDualSplitting.proximalOp_tiltedIndicator_extendedBox_fin2_witness`, `PrimalDualSplitting.exists_isSaddlePoint_abs_sq_real`, `PrimalDualSplitting.exists_not_isProperPotential_tiltedIndicator`, `PrimalDualSplitting.exists_not_mem_subdifferential_abs`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*


### Linear Minimization over the Hypersimplex

`PaperLib.Optimization.FirstOrder.OptimalThresholding.HypersimplexLinearMin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OptimalThresholding/HypersimplexLinearMin.lean) · 17 public theorems · 4 definitions · 363 lines

Deterministic linear minimization over the $(k, \iota)$-hypersimplex $\Delta_k^\iota = \{w \in [0, 1]^\iota : \sum_{i \in \iota} w_i = k\}$ by selecting the $k$ smallest-cost coordinates via a tie-broken ascending rank, proved under standard Lean axioms:

1. **Tie-broken ascending coordinate rank on `Fin d`**: `PaperLib.Optimization.smallestEntryRankFin` counts the coordinates strictly preceding index $j$ in the strict total order $(z_i, i) <_{\mathrm{lex}} (z_j, j)$, together with its strict upper bound `< d`, injectivity, bijectivity onto `Fin d`, full range `Finset.range d`, and value monotonicity (`PaperLib.Optimization.le_of_smallestEntryRankFin_lt`).
2. **Smallest-$k$ coordinate support**: `PaperLib.Optimization.smallestEntrySupport` transports `PaperLib.Optimization.smallestEntryRankFin` along `Fintype.equivFin ι` on arbitrary finite index types `{ι : Type*} [Fintype ι]`, with exact cardinality $\min(k, |\iota|)$, cardinality bounds, and coordinatewise dominance (`PaperLib.Optimization.le_of_mem_smallestEntrySupport`).
3. **Binary indicator and linear optimality over the hypersimplex**: `PaperLib.Optimization.smallestEntryIndicator` belongs to `PaperLib.Optimization.binarySelectionSet ι k` and `PaperLib.Optimization.hypersimplex ι k` whenever $k \le |\iota|$, and minimizes `dotProduct c` over `PaperLib.Optimization.hypersimplex ι k` (`PaperLib.Optimization.dotProduct_smallestEntryIndicator_le`, `PaperLib.Optimization.isMinOn_smallestEntryIndicator`).

**Main definitions**

- `PaperLib.Optimization.smallestEntryRankFin`: tie-broken ascending rank of coordinates on `Fin d`.
- `PaperLib.Optimization.smallestEntrySupport`: support of the $\min(k, |\iota|)$ smallest coordinates on a finite index type.
- `PaperLib.Optimization.smallestEntryIndicator`: binary indicator vector of the smallest-$k$ coordinate support.

**Main results**

- `PaperLib.Optimization.smallestEntryRankFin_lt`, `PaperLib.Optimization.smallestEntryRankFin_injective`, `PaperLib.Optimization.smallestEntryRankFin_bijective`, `PaperLib.Optimization.image_smallestEntryRankFin_univ`, `PaperLib.Optimization.le_of_smallestEntryRankFin_lt`: bijectivity and order monotonicity of ascending ranks.
- `PaperLib.Optimization.card_smallestEntrySupport`, `PaperLib.Optimization.card_smallestEntrySupport_le`, `PaperLib.Optimization.card_smallestEntrySupport_of_le`, `PaperLib.Optimization.le_of_mem_smallestEntrySupport`: cardinality and coordinatewise dominance of the smallest-$k$ support.
- `PaperLib.Optimization.smallestEntryIndicator_mem_binarySelectionSet`, `PaperLib.Optimization.smallestEntryIndicator_mem_hypersimplex`, `PaperLib.Optimization.dotProduct_smallestEntryIndicator_le`, `PaperLib.Optimization.isMinOn_smallestEntryIndicator`: feasibility and global linear optimality over the hypersimplex.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Zhao & Luo 2021](https://doi.org/10.1016/j.sigpro.2021.108148), *Analysis of optimal thresholding algorithms for compressed sensing*


### Exact Restricted Isometry Constants, Support-Partition Gram Bounds, and Rectangular Witnesses

`PaperLib.Optimization.FirstOrder.OptimalThresholding.RestrictedIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OptimalThresholding/RestrictedIsometry.lean) · 26 public theorems · 2 definitions · 683 lines

This module develops the exact restricted isometry constant $\delta_s(A)$ of an arbitrary real matrix $A \in \mathbb{R}^{m \times n}$, its attainment and least-element characterization, support-union shifted-Gram, transpose, and block-partition $\ell_2$ bounds for partial-gradient and optimal-thresholding analyses, and unnormalized column-coherence bounds instantiated on an explicit underdetermined $m \times (m + 1)$ sensing matrix family:

1. **Exact restricted isometry constant (`PaperLib.Matrix.restrictedIsometryConst`)**: boundedness below and unconditional nonemptiness of $\{\delta \in \mathbb{R} : A\text{ satisfies RIP of order }s\}$, infimum attainment (`PaperLib.Matrix.isRestrictedIsometry_restrictedIsometryConst`), least-element and order-characterization theorems (`PaperLib.Matrix.isLeast_restrictedIsometryConst`, `PaperLib.Matrix.isRestrictedIsometry_iff_restrictedIsometryConst_le`), sparsity monotonicity, and vanishing at order $0$ and on matrices with orthonormal columns.
2. **Support-union shifted-Gram, transpose, and block-partition bounds**: subadditivity of coordinate restriction across finite set unions (`PaperLib.Matrix.vecL2Norm_vecRestrict_union_le`) and indexed covers (`PaperLib.Matrix.vecL2Norm_vecRestrict_le_sum_of_biUnion`), support-union identity-minus-Gram perturbation (`PaperLib.Matrix.vecL2Norm_vecRestrict_sub_gram_le`), restricted transpose operator control (`PaperLib.Matrix.vecL2Norm_vecRestrict_transpose_mulVec_le_ric`), pairwise-disjoint block covering of cardinality at most $q$ into $\lceil q / k \rceil$ blocks of size at most $k$ (`PaperLib.Matrix.exists_disjoint_cover_card_le`), and the combined noisy partial-gradient residual bound (`PaperLib.Matrix.vecL2Norm_vecRestrict_sub_gram_add_transpose_le_of_card_le`).
3. **Unnormalized column coherence and underdetermined rectangular witnesses**: general Gershgorin / mutual-coherence RIP bound (`PaperLib.Matrix.isRestrictedIsometry_of_unit_cols_and_abs_dotProduct_le`) and the $m \times (m + 1)$ augmented identity design (`PaperLib.Matrix.augmentedIdentityDesign`) satisfying $\delta_s \le (s - 1) / \sqrt{m}$ and $\delta_2 = 1 / \sqrt{m}$ for every $m \ge 2$.

**Main definitions**

- `PaperLib.Matrix.restrictedIsometryConst`: exact $s$-th order restricted isometry constant $\delta_s(A) = \inf\{\delta \in \mathbb{R} : A\text{ satisfies RIP of order }s \text{ with }\delta\}$.
- `PaperLib.Matrix.augmentedIdentityDesign`: underdetermined $m \times (m + 1)$ sensing matrix $[I_m \mid m^{-1/2}\mathbf{1}_m]$.

**Main results**

- `PaperLib.Matrix.bddBelow_setOf_isRestrictedIsometry`, `PaperLib.Matrix.isRestrictedIsometry_one_add_sum_row`, `PaperLib.Matrix.nonempty_setOf_isRestrictedIsometry`, `PaperLib.Matrix.restrictedIsometryConst_nonneg`, `PaperLib.Matrix.isRestrictedIsometry_restrictedIsometryConst`, `PaperLib.Matrix.isRestrictedIsometry_iff_restrictedIsometryConst_le`, `PaperLib.Matrix.isLeast_restrictedIsometryConst`, `PaperLib.Matrix.restrictedIsometryConst_mono`, `PaperLib.Matrix.restrictedIsometryConst_zero`, `PaperLib.Matrix.IsOrthonormalCols.restrictedIsometryConst_eq_zero`: attainment, least-element characterization, sparsity monotonicity, and vanishing of $\delta_s(A)$.
- `PaperLib.Matrix.vecL2Norm_vecRestrict_union_le`, `PaperLib.Matrix.vecL2Norm_vecRestrict_sub_gram_le`, `PaperLib.Matrix.vecL2Norm_vecRestrict_transpose_mulVec_le_ric`, `PaperLib.Matrix.exists_disjoint_cover_card_le`, `PaperLib.Matrix.vecL2Norm_vecRestrict_le_sum_of_biUnion`, `PaperLib.Matrix.vecL2Norm_vecRestrict_sub_gram_add_transpose_le_of_card_le`: support-union shifted-Gram, transpose, and block-partition residual bounds.
- `PaperLib.Matrix.isRestrictedIsometry_of_unit_cols_and_abs_dotProduct_le`, `PaperLib.Matrix.restrictedIsometryConst_le_of_unit_cols_and_abs_dotProduct_le`, `PaperLib.Matrix.isRestrictedIsometry_augmentedIdentityDesign`, `PaperLib.Matrix.restrictedIsometryConst_augmentedIdentityDesign_le`, `PaperLib.Matrix.inv_sqrt_le_restrictedIsometryConst_augmentedIdentityDesign`, `PaperLib.Matrix.restrictedIsometryConst_augmentedIdentityDesign_two`, `PaperLib.Matrix.restrictedIsometryConst_augmentedIdentityDesign_two_mem_Ioo`: column-coherence RIP bounds and exact $\delta_2$ evaluation on `PaperLib.Matrix.augmentedIdentityDesign`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Candès & Tao 2005](https://doi.org/10.1109/tit.2005.858979), *Decoding by linear programming*; [Zhao & Luo 2021](https://doi.org/10.1016/j.sigpro.2021.108148), *Analysis of optimal thresholding algorithms for compressed sensing*


### Optimal $k$-Thresholding, Hypersimplex Convex Relaxation, and Pursuit Error Bounds

`PaperLib.Optimization.FirstOrder.OptimalThresholding.Thresholding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OptimalThresholding/Thresholding.lean) · 50 public theorems · 10 definitions · 1,480 lines

Flags: 1 formalization caveat

Deterministic Euclidean error-bound theory for hard thresholding, binary optimal $k$-thresholding, hypersimplex-relaxed optimal $k$-thresholding, and support-restricted least-squares pursuit in sparsity-constrained linear inverse problems over arbitrary finite index types, proved under standard Lean axioms:

1. **Golden-ratio hard-thresholding inequality**: tight relative-error bound with factor $(\sqrt{5} + 1) / 2$ between an $s$-sparse vector and a top-$q$ magnitude restriction ($s \le q$).
2. **Binary $k$-selection set and hypersimplex extreme-point decomposition**: finiteness, compactness, support-padding existence, and constructive convex-hull decomposition of the hypersimplex $\Delta_k^n$ into binary $k$-selection vectors.
3. **Sparse least squares and binary optimal $k$-thresholding**: quadratic objective, Euclidean gradient, existence of global $k$-sparse least-squares minimizers and binary optimal $k$-thresholding weights, and RIP error bounds.
4. **Relaxed optimal $k$-thresholding**: existence of hypersimplex-relaxed optimal thresholding weights, $\ell_2$ optimality of top-magnitude supports, sharp active-union error bound, and general $k$-sparse binary-vector and $2$-factor corollaries.
5. **Subspace pursuit step**: existence, normal-equation orthogonality, and RIP error bound for support-restricted least-squares pursuit.

**Main definitions**

- `PaperLib.Optimization.binarySelectionSet`, `PaperLib.Optimization.hypersimplex`: binary $k$-selection masks and their convex relaxation $\Delta_k^n$.
- `PaperLib.Optimization.matrixLeastSquaresObj`, `PaperLib.Optimization.IsSparseLeastSquaresMin`: quadratic least-squares objective and global $k$-sparse minimizers.
- `PaperLib.Optimization.IsOptimalThresholdWeight`, `PaperLib.Optimization.optimalThreshold`, `PaperLib.Optimization.IsRelaxedOptimalThresholdWeight`: binary and relaxed optimal $k$-thresholding weights and operator.
- `PaperLib.Optimization.IsSupportPursuitSol`: support-restricted least-squares pursuit solutions.

**Main results**

- `PaperLib.Optimization.vecL2Norm_sub_vecRestrict_le_goldenRatio`, `PaperLib.Optimization.vecL2Norm_sub_bestSparseApprox_le_goldenRatio`: golden-ratio hard-thresholding inequalities.
- `PaperLib.Optimization.finite_binarySelectionSet`, `PaperLib.Optimization.binarySelectionSet_nonempty_iff`, `PaperLib.Optimization.isSparseVec_of_mem_binarySelectionSet`, `PaperLib.Optimization.exists_mem_binarySelectionSet_superset`, `PaperLib.Optimization.binarySelectionSet_subset_hypersimplex`, `PaperLib.Optimization.hypersimplex_nonempty_iff`, `PaperLib.Optimization.isCompact_hypersimplex`, `PaperLib.Optimization.exists_convex_comb_binarySelectionSet`: hypersimplex geometry and extreme-point decomposition.
- `PaperLib.Optimization.matrixLeastSquaresObj_add_eq`, `PaperLib.Optimization.hasGradientAt_matrixLeastSquaresObj`, `PaperLib.Optimization.exists_isSparseLeastSquaresMin`, `PaperLib.Optimization.exists_isOptimalThresholdWeight`, `PaperLib.Optimization.isSparseVec_of_isOptimalThresholdWeight`, `PaperLib.Optimization.vecL2Norm_mul_le_of_zero_one`, `PaperLib.Optimization.vecL2Norm_mul_sub_le_of_isOptimalThresholdWeight`, `PaperLib.Optimization.vecL2Norm_optimalThreshold_sub_le`: binary optimal $k$-thresholding existence and RIP error bounds.
- `PaperLib.Optimization.exists_isRelaxedOptimalThresholdWeight`, `PaperLib.Matrix.IsTopMagnitudeSupport.vecL2Norm_vecRestrict_le`, `PaperLib.Optimization.vecL2Norm_vecRestrict_le_bestSparseApprox`, `PaperLib.Optimization.vecL2Norm_bestSparseApprox_le`, `PaperLib.Optimization.vecL2Norm_vecRestrict_relaxed_sub_le_sharp`, `PaperLib.Optimization.vecL2Norm_vecRestrict_relaxed_sub_le`, `PaperLib.Optimization.vecL2Norm_vecRestrict_relaxed_sub_le_two_mul`: relaxed optimal $k$-thresholding existence and RIP error bounds.
- `PaperLib.Optimization.exists_isSupportPursuitSol`, `PaperLib.Optimization.IsSupportPursuitSol.vecRestrict_transpose_mulVec_sub_eq_zero`, `PaperLib.Optimization.IsSupportPursuitSol.vecL2Norm_sub_le`: subspace pursuit orthogonality and RIP error bound.

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Blumensath & Davies 2009](https://doi.org/10.1016/j.acha.2009.04.002), *Iterative hard thresholding for compressed sensing*; [Zhao & Luo 2021](https://doi.org/10.1016/j.sigpro.2021.108148), *Analysis of optimal thresholding algorithms for compressed sensing*; [Candès & Tao 2005](https://doi.org/10.1109/tit.2005.858979), *Decoding by linear programming*


### Order-`ν` Semismoothness, Dependent Block-Diagonal Calculus, and Local Inexact SSN Bounds

`PaperLib.Optimization.FirstOrder.OrderSemismooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OrderSemismooth.lean) · 36 public theorems · 3 definitions · 944 lines

Multifunction-relative order-`ν` semismoothness (`ν > 0`) on real normed and inner product spaces (Qi & Sun 1993; Ulbrich 2011), bridging `o(‖h‖)` semismoothness and `O(‖h‖ ^ 2)` strong semismoothness (`ν = 1`), together with linear and affine-composition closure, heterogeneous finite `PiLp 2` block-diagonal operators, local Q-superlinear and fractional-order inexact Semismooth Newton step bounds, and `C¹` rectified-power sharpness witnesses.

**Main declarations**

- **Order-`ν` semismoothness & hierarchy**: `Optimization.IsOrderSemismoothWrtAt`, `Optimization.isOrderSemismoothWrtAt_def`, `Optimization.isOrderSemismoothWrtAt_iff`, `Optimization.IsOrderSemismoothWrtAt.pos`, `Optimization.IsOrderSemismoothWrtAt.isSemismoothWrtAt`, `Optimization.IsOrderSemismoothWrtAt.mono`, `Optimization.isOrderSemismoothWrtAt_one_iff`.
- **Linear & affine composition calculus**: `Optimization.isSemismoothWrtAt_affine`, `Optimization.isOrderSemismoothWrtAt_affine`, `Optimization.IsSemismoothWrtAt.add`, `Optimization.IsSemismoothWrtAt.smul`, `Optimization.IsSemismoothWrtAt.sub`, `Optimization.IsSemismoothWrtAt.id_sub`, `Optimization.IsSemismoothWrtAt.comp_affine`, `Optimization.IsOrderSemismoothWrtAt.add`, `Optimization.IsOrderSemismoothWrtAt.smul`, `Optimization.IsOrderSemismoothWrtAt.sub`, `Optimization.IsOrderSemismoothWrtAt.id_sub`, `Optimization.IsOrderSemismoothWrtAt.comp_affine`.
- **Dependent `PiLp 2` block-diagonal operators**: `Optimization.depBlockDiagCLM`, `Optimization.depBlockDiagCLM_def`, `Optimization.depBlockDiagCLM_apply`, `Optimization.norm_depBlockDiagCLM_le`, `Optimization.continuous_depBlockDiagCLM`, `Optimization.depBlockDiagSet`, `Optimization.depBlockDiagSet_def`, `Optimization.mem_depBlockDiagSet_iff`, `Optimization.isCompactUSCAt_depBlockDiagSet`, `Optimization.isSemismoothWrtAt_depBlockDiag`, `Optimization.isOrderSemismoothWrtAt_depBlockDiag`.
- **Local inexact SSN step bounds**: `Optimization.ssn_local_step_littleO`, `Optimization.ssn_local_step_order_bound`, `Optimization.ssn_local_step_order`.
- **Non-vacuity & sharpness witnesses**: `Optimization.hasStrictFDerivAt_max_zero_rpow`, `Optimization.clarkeJacobian_max_zero_rpow`, `Optimization.isOrderSemismoothWrtAt_max_zero_rpow`, `Optimization.isOrderSemismoothWrtAt_clarkeJacobian_max_zero_rpow`, `Optimization.not_isOrderSemismoothWrtAt_max_zero_rpow_of_gt`, `Optimization.exists_orderSemismooth_not_stronglySemismooth_fin2`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mifflin 1977](https://doi.org/10.1137/0315061), *Semismooth and Semiconvex Functions in Constrained Optimization*; [Qi & Sun 1993](https://doi.org/10.1007/bf01581275), *A nonsmooth version of Newton's method*; [Sun & Sun 2005](https://doi.org/10.1007/s10107-005-0577-4), *Strong Semismoothness of the Fischer-Burmeister SDC and SOC Complementarity Functions*


### Decreasing Rearrangement, Top-$k$ $L^2$ Norms, and Ordered Weighted $L^2$ Seminorms

`PaperLib.Optimization.FirstOrder.OrderedWeightedNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OrderedWeightedNorm.lean) · 73 public theorems · 10 definitions · 834 lines

Flags: 1 formalization caveat

Decreasing magnitude rearrangements `sortedAbs`, top-$k$ $L^2$ norms `topKNorm`, and ordered weighted $L^2$ seminorms `orderedWeightedSeminorm` on `EuclideanSpace ℝ ι`, with Abel summation decomposition, symmetric-gauge invariance, and sharp Chebyshev and top-weight norm equivalences.

**Main declarations**

- Combinators: `Optimization.sqrt_sum_mul_sq_le`, `Optimization.l2SumSeminorm`, `Optimization.l2ExpectSeminorm`.
- Top-$k$ $L^2$ norms: `Optimization.sortedAbs`, `Optimization.topKSqNormSq`, `Optimization.topKNorm`, `Optimization.topKSeminorm`, `Optimization.sum_sq_sortedAbs`, `Optimization.sum_sq_le_topKSqNormSq`, `Optimization.exists_powersetCard_sum_sq_eq_topKSqNormSq`, `Optimization.topKSqNormSq_eq_sup'`, `Optimization.topKNorm_add_le`, `Optimization.topKNorm_eq_zero_iff`, `Optimization.sum_mul_sq_le_topKSqNormSq`, `Optimization.topKSqNormSq_equiv_norm_sq`, `Optimization.topKSqNormSq_eq_norm_sq_iff`, `Optimization.div_card_mul_norm_sq_eq_topKSqNormSq_iff`.
- Ordered weighted $L^2$ norms: `Optimization.abelDiff`, `Optimization.abelDiff_nonneg`, `Optimization.orderedWeightedNormSq`, `Optimization.orderedWeightedNorm`, `Optimization.orderedWeightedSeminorm`, `Optimization.orderedWeightedNormSq_eq_abelSum`, `Optimization.orderedWeightedNorm_add_le`, `Optimization.orderedWeightedNorm_eq_zero_iff`, `Optimization.orderedWeightedNormSq_le_of_prefixSum_le`, `Optimization.orderedWeightedNormSq_le_top_mul_norm_sq`, `Optimization.sum_div_card_mul_norm_sq_le_orderedWeightedNormSq`, `Optimization.orderedWeightedNormSq_rearrangement_le`, `Optimization.isSymmetricGauge_orderedWeighted`.
- Sharpness witnesses: `Optimization.exists_orderedWeightedNorm_not_subadditive_without_antitone`, `Optimization.exists_not_chebyshev_lower_without_antitone`, `Optimization.exists_topKSqNormSq_equality_witnesses`, `Optimization.exists_orderedWeightedNorm_zero_weight_witness`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Bogdan, van den Berg, Sabatti et al. 2015](https://doi.org/10.1214/15-aoas842), *SLOPE - Adaptive variable selection via convex optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Convex-Set, Polyhedral, Box, and Orthant Proximal-PL Inequalities

`PaperLib.Optimization.FirstOrder.OrthantProximalPL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/OrthantProximalPL.lean) · 77 public theorems · 9 definitions · 1,210 lines

Flags: 3 formalization caveats

Proximal Polyak–Łojasiewicz (PL) theory (Karimi–Nutini–Schmidt 2016) on arbitrary nonempty complete convex sets `C` in real inner product spaces via `GameTheory.hilbertProjection`, global Hoffman–PL gradient dominance over convex polyhedra, global linear convergence of projected gradient descent, and explicit coordinatewise specializations to separable product sets, box constraints, and the nonpositive orthant:

1. **General convex-set proximal-PL gap (`PaperLib.Optimization.convexPLGap`)**: variational definition, completed-square identity, strong quadratic optimality of the proximal-gradient step, parameter monotonicity of `convexPLGap`, normalized antitonicity and strict antitonicity of `convexPLGap / (2 * μ)`, and subset/face monotonicity.
2. **Projected gradient descent, automatic `μ ≤ L`, Hoffman–PL, and linear convergence**: `PaperLib.Optimization.convexPGDStep`, smooth sufficient descent, subset-restriction descent, automatic parameter bound `μ ≤ L`, global Hoffman–PL dominance `PaperLib.Optimization.exists_convexPL_of_strongConvexOn_comp` for compositions `x ↦ h (D x)` of strongly convex potentials with continuous linear maps over arbitrary convex polyhedra, and global `(1 - μ / L) ^ k` linear convergence `PaperLib.Optimization.convexPGDIter_sub_le`.
3. **Separable products, box constraints, and the nonpositive orthant**: coordinatewise Hilbert projection and gap additivity `PaperLib.Optimization.convexPLGap_coordProduct_eq_sum`, box constraints (`PaperLib.Optimization.scalarBoxPLGap`, `PaperLib.Optimization.exists_boxPL_of_strongConvexOn_comp`), and nonpositive orthant corollaries (`PaperLib.Optimization.nonposOrthant`, `PaperLib.Optimization.projNonposOrthant`, `PaperLib.Optimization.negOrthantPLGap`, `PaperLib.Optimization.negOrthantPGDStep`).
4. **Sharpness counterexample**: `PaperLib.Optimization.not_exists_convexPL_quartic_Iic` shows that strong convexity `m > 0` in the Hoffman–PL theorem cannot be weakened to mere convexity.

**Public declarations** (extracted from source; the module docstring lists none)

`convexPLGap`, `convexPLGap_def`, `convexPLGap_of_nonpos`, `convexPLGap_of_pos`, `convexPLGap_congr`, `convexPLGap_eq_sub_sq`, `convexPLModel_add_le`, `isMinOn_convexPLModel`, `le_convexPLGap_of_mem`, `convexPLGap_nonneg`, `sq_mul_norm_sub_proj_le_convexPLGap`, `convexPLGap_eq_zero_iff_proj_eq_self`, `convexPLGap_mono_set`, `convexPLGap_mono`, `div_two_mul_convexPLGap_antitone`, `div_two_mul_convexPLGap_strictAnti`, `convexPL_of_le`, `convexPGDStep`, `convexPGDStep_def`, `convexPGDStep_mem`, `convexPGDStep_descent_of_smooth`, `sub_le_of_isMinOn_superset_of_smooth`, `le_smooth_of_convexPL`, `exists_convexPL_of_strongConvexOn_comp`, `convexPGDIter_sub_le`, `coordProduct`, `coordProduct_def`, `mem_coordProduct_iff`, `coordProduct_nonempty`, `isClosed_coordProduct`, `convex_coordProduct`, `hilbertProjection_coordProduct_apply`, `convexPLGap_coordProduct_eq_sum`, `isConvexPolyhedron_coordProduct_Icc`, `hilbertProjection_Icc_eq`, `hilbertProjection_coordProduct_Icc_apply`, `scalarBoxPLGap`, `scalarBoxPLGap_def`, `scalarBoxPLGap_of_nonpos`, `convexPLGap_Icc_eq_scalarBoxPLGap` …

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Karimi, Nutini & Schmidt 2016](https://doi.org/10.1007/978-3-319-46128-1_50), *Linear Convergence of Gradient and Proximal-Gradient Methods Under the Polyak-Łojasiewicz Condition*; [Luo & Tseng 1992](https://doi.org/10.1137/0330025), *On the Linear Convergence of Descent Methods for Convex Essentially Smooth Minimization*; [Necoara, Nesterov & Glineur 2018](https://doi.org/10.1007/s10107-018-1232-1), *Linear convergence of first order methods for non-strongly convex optimization*


### Polyhedral Active-Set Vertex Decompositions and Blended Pairwise Conditional Gradient Steps

`PaperLib.Optimization.FirstOrder.PairwiseConditionalGradient.ActiveSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/PairwiseConditionalGradient/ActiveSet.lean) · 51 public theorems · 11 definitions · 1,090 lines

Minkowski–Weyl polyhedrality of finite convex hulls, explicit convex vertex decompositions `PaperLib.Optimization.VertexDecomposition`, active-set pairwise and Frank–Wolfe weight updates, vertex Frank–Wolfe gap bridged to `TauCeti.frankWolfeGap`, extremal BPCG triples `(a, s, w)`, exact-line-search BPCG step relation `PaperLib.Optimization.IsBPCGStepOn`, localized coordinate-free `L`-Lipschitz gradient predicate `PaperLib.Optimization.HasLipschitzGradOn`, and conic Carathéodory directional scaling on finite vertex sets.

**Main definitions**

- `PaperLib.Optimization.VertexDecomposition`, `PaperLib.Optimization.VertexDecomposition.point`, `PaperLib.Optimization.VertexDecomposition.support`, `PaperLib.Optimization.VertexDecomposition.singleton`, `PaperLib.Optimization.VertexDecomposition.pairwiseUpdate`, `PaperLib.Optimization.VertexDecomposition.fwUpdate`: explicit convex vertex decompositions on `V : Finset E` with active support and pairwise / Frank–Wolfe update combinators.
- `PaperLib.Optimization.bpcgGap`, `PaperLib.Optimization.IsBPCGTriple`, `PaperLib.Optimization.bpcgDir`, `PaperLib.Optimization.IsBPCGStepOn`, `PaperLib.Optimization.HasLipschitzGradOn`: vertex Frank–Wolfe gap, extremal BPCG vertex triples `(a, s, w)`, BPCG search directions, exact-line-search BPCG steps on arbitrary domains `D : Set E`, and localized `L`-Lipschitz gradients on subsets `C₀ : Set E`.

**Main results**

- `PaperLib.Optimization.isConvexPolyhedron_convexHull_finset`: every finite convex hull `convexHull ℝ (V : Set E)` in a finite-dimensional real inner product space is a `TauCeti.IsConvexPolyhedron`.
- `PaperLib.Optimization.bpcgGap_eq_frankWolfeGap`: equivalence between the vertex Frank–Wolfe gap `bpcgGap` and `TauCeti.frankWolfeGap` on `convexHull ℝ (V : Set E)`.
- `PaperLib.Optimization.exists_isBPCGStepOn_of_isClosed_sublevel` and `PaperLib.Optimization.exists_isBPCGStepOn_of_convexHull_subset`: existence of exact-line-search BPCG steps on closed sublevel sets and convex-hull supersets.
- `PaperLib.Optimization.exists_bpcg_directional_scaling`: polyhedral directional scaling inequality `δ * ⟪g, d.point - y⟫ ≤ ‖d.point - y‖ * ⟪g, bpcgDir d g a s w⟫` proved via Carathéodory conic support reduction.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Composite Barrier Objectives on Compact Polyhedra

`PaperLib.Optimization.FirstOrder.PairwiseConditionalGradient.CompositeBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/PairwiseConditionalGradient/CompositeBarrier.lean) · 28 public theorems · 3 definitions · 1,061 lines

Compact sublevel geometry, global attainment, uniform local `L`-smoothness, Hoffman polyhedral quadratic growth, and global linear convergence of Blended Pairwise Conditional Gradient (BPCG) for composite logarithmically homogeneous self-concordant barrier objectives `f(x) = h(A x) + ⟪b, x⟫_ℝ` over compact convex polyhedra `P` under standard Lean axioms:

1. **Composite barrier objective and sublevels**: `PaperLib.Optimization.compositeBarrierObj` and `PaperLib.Optimization.compositeBarrierSublevel`, nonemptiness, convexity, self-concordance on `A ⁻¹' interior K`, strict boundary separation `Disjoint S₀ (A ⁻¹' frontier K)`, closedness in `E`, compactness under `Bornology.IsBounded P`, positive uniform distance to `frontier K`, and global minimizer attainment on `P ∩ A ⁻¹' interior K`.
2. **Uniform local `L`-smoothness on `S₀`**: explicit Fréchet derivative and gradient `gradient f x = A.adjoint (gradient h (A x)) + b` on `A ⁻¹' interior K`, and uniform Lipschitz continuity of `gradient f` and quadratic upper bounds on `S₀`.
3. **Hoffman polyhedral quadratic growth on `S₀`**: exact characterization of the optimal set `PaperLib.Optimization.compositeBarrierOptSet` via constancy of `A x = A x*` and `⟪b, x⟫_ℝ = ⟪b, x*⟫_ℝ` when `h` has strictly positive-definite Hessian, plus uniform quadratic growth `μ * (Metric.infDist x S₀*) ^ 2 ≤ f x - f x*` for all `x ∈ S₀`.
4. **Concrete `Fin 2` non-vacuity witness**: rank-deficient linear mapping `A(x₀, x₁) = x₀ + x₁` from the 2D box `[1/4, 1] × [1/4, 1]` into `EuclideanSpace ℝ (Fin 1)` with `weightedLogBarrier ![1]` and `b = (1, 1)`, exhibiting a non-singleton optimal segment `x₀ + x₁ = 1` with compact `S₀` and positive Hoffman quadratic growth.
5. **Global linear convergence of BPCG**: `PaperLib.Optimization.exists_bpcg_linear_convergence_compositeBarrierObj` and `PaperLib.Optimization.exists_bpcg_linear_convergence_weightedLogBarrier`, establishing global minimizer attainment, existence of exact-line-search BPCG trajectories on `A ⁻¹' interior K`, interior feasibility invariance, and global `O(exp (-c * t))` linear convergence from any strictly feasible initial vertex decomposition.

**Main definitions**

- `PaperLib.Optimization.compositeBarrierObj`, `PaperLib.Optimization.compositeBarrierSublevel`, `PaperLib.Optimization.compositeBarrierOptSet`: composite barrier objective `f(x) = h(A x) + ⟪b, x⟫_ℝ`, initial interior sublevel set `S₀`, and interior minimizer set.

**Main results**

- `PaperLib.Optimization.nonempty_compositeBarrierSublevel`, `PaperLib.Optimization.convex_compositeBarrierSublevel`, `PaperLib.Optimization.disjoint_compositeBarrierSublevel_preimage_frontier`, `PaperLib.Optimization.isClosed_compositeBarrierSublevel`, `PaperLib.Optimization.isCompact_compositeBarrierSublevel`, `PaperLib.Optimization.exists_pos_infDist_compositeBarrierSublevel_frontier`, `PaperLib.Optimization.exists_isMinOn_compositeBarrierObj`: sublevel convexity, boundary separation, closedness, compactness, and global minimizer attainment.
- `PaperLib.Optimization.hasFDerivAt_compositeBarrierObj`, `PaperLib.Optimization.hasGradientAt_compositeBarrierObj`, `PaperLib.Optimization.gradient_compositeBarrierObj`, `PaperLib.Optimization.exists_lipschitz_gradient_compositeBarrierObj`: Fréchet derivative, adjoint gradient identity, and uniform local `L`-smoothness on `S₀`.
- `PaperLib.Optimization.compositeBarrierOptSet_eq_affine_slice`, `PaperLib.Optimization.exists_quadratic_growth_compositeBarrierObj`, `PaperLib.Optimization.exists_hasQuadraticGrowthOn_compositeBarrierObj`: affine-slice characterization of minimizers and Hoffman polyhedral quadratic growth on `S₀`.
- `PaperLib.Optimization.exists_bpcg_linear_convergence_compositeBarrierObj`, `PaperLib.Optimization.exists_bpcg_linear_convergence_weightedLogBarrier`: global linear convergence of exact-line-search BPCG on composite self-concordant barriers and weighted logarithmic orthant barriers.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Todd 2002](https://doi.org/10.1007/s102080010032), *On the Riemannian Geometry Defined by Self-Concordant Barriers and Interior-Point Methods*; [Bach 2010](https://doi.org/10.1214/09-ejs521), *Self-concordant analysis for logistic regression*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*


### Domain-Open Self-Concordant Functions and Logarithmically Homogeneous Barriers

`PaperLib.Optimization.FirstOrder.PairwiseConditionalGradient.SelfConcordant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/PairwiseConditionalGradient/SelfConcordant.lean) · 75 public theorems · 5 definitions · 1,297 lines

Domain-restricted self-concordant functions, logarithmically homogeneous self-concordant barriers (LHSCBs) on proper cones, and weighted logarithmic orthant barriers with exact parameter and boundary sharpness under standard Lean axioms:

1. **Domain-open self-concordant functions**: `PaperLib.Optimization.IsSelfConcordantOn` and `PaperLib.Optimization.IsStandardSelfConcordantOn`, second-derivative bridges, parameter monotonicity, positive rescaling, binary and finite-sum closure, weighted sums with `w i = 0 ∨ 1 ≤ w i`, and affine pullbacks with linear perturbations.
2. **Logarithmically homogeneous self-concordant barriers**: `PaperLib.Optimization.IsParamLogHomogeneousBarrier` and `PaperLib.Optimization.IsLogHomogeneousBarrier` on `ProperCone ℝ E`, frontier characterization `frontier (K : Set E) = (K : Set E) \ interior K`, and positive rescaling.
3. **Weighted logarithmic orthant barrier & sharpness**: `PaperLib.Optimization.weightedLogBarrier` on `EuclideanSpace ℝ ι`, explicit first/second/third Fréchet derivatives and gradient on `interior (ProperCone.nonnegOrthant ι)`, parameterized and unit-normalized LHSCB theorems, bounded-domain Hessian coercivity, and sharpness counterexamples for `0 < w i₀ < 1` and `w i₀ = 0`.

**Main definitions**

- `PaperLib.Optimization.IsSelfConcordantOn`, `PaperLib.Optimization.IsStandardSelfConcordantOn`, `PaperLib.Optimization.IsParamLogHomogeneousBarrier`, `PaperLib.Optimization.IsLogHomogeneousBarrier`, `PaperLib.Optimization.weightedLogBarrier`.

**Main results**

- `PaperLib.Optimization.iteratedFDeriv_two_eq_fderiv_fderiv`, `PaperLib.Optimization.IsSelfConcordantOn.mono`, `PaperLib.Optimization.IsSelfConcordantOn.const_mul`, `PaperLib.Optimization.IsStandardSelfConcordantOn.add`, `PaperLib.Optimization.IsStandardSelfConcordantOn.sum`, `PaperLib.Optimization.IsStandardSelfConcordantOn.weighted_sum`, `PaperLib.Optimization.IsSelfConcordantOn.comp_affine`, `PaperLib.Optimization.IsSelfConcordantOn.comp_continuousLinearMap_add_inner`.
- `PaperLib.Optimization.frontier_properCone_eq_diff_interior`, `PaperLib.Optimization.mem_frontier_properCone_iff`, `PaperLib.Optimization.IsParamLogHomogeneousBarrier.const_mul`.
- `PaperLib.Optimization.hasFDerivAt_weightedLogBarrier`, `PaperLib.Optimization.gradient_weightedLogBarrier`, `PaperLib.Optimization.iteratedFDeriv_two_weightedLogBarrier`, `PaperLib.Optimization.iteratedFDeriv_three_weightedLogBarrier`, `PaperLib.Optimization.hessian_coercive_weightedLogBarrier`, `PaperLib.Optimization.isParamLogHomogeneousBarrier_weightedLogBarrier`, `PaperLib.Optimization.isLogHomogeneousBarrier_weightedLogBarrier`, `PaperLib.Optimization.not_isStandardSelfConcordantOn_weightedLogBarrier_of_lt_one`, `PaperLib.Optimization.not_tendsto_weightedLogBarrier_atTop_of_exists_zero`, `PaperLib.Optimization.weightedLogBarrier_fin_two_one_zero_sharpness`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Todd 2002](https://doi.org/10.1007/s102080010032), *On the Riemannian Geometry Defined by Self-Concordant Barriers and Interior-Point Methods*; [Bach 2010](https://doi.org/10.1214/09-ejs521), *Self-concordant analysis for logistic regression*


### Blended Pairwise Conditional Gradient (BPCG) Convergence under Localized Smoothness and Growth

`PaperLib.Optimization.FirstOrder.PairwiseConditionalGradient.Smooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/PairwiseConditionalGradient/Smooth.lean) · 13 public theorems · 1 definitions · 1,144 lines

Localized smoothness descent, closed-sublevel step-segment invariance bootstrap, active-support drop-versus-contraction dichotomy, global exponential linear convergence `O(exp (-c * t))` of exact-line-search Blended Pairwise Conditional Gradient (BPCG) trajectories, unconditional linear convergence for polyhedral least squares, and non-strongly-convex / quartic sharpness witnesses.

**Main definitions**

- `PaperLib.Optimization.bpcgGoodSteps`: indices `k ∈ Finset.range t` achieving `(1 - ρ)` geometric contraction in a BPCG trajectory.

**Main results**

- `PaperLib.Optimization.HasLipschitzGradOn.apply_le_add_inner_add_div_norm_sq`, `PaperLib.Optimization.HasLipschitzGradOn.add_inner_le_of_convexOn`, `PaperLib.Optimization.HasLipschitzGradOn.mem_sublevel_of_le_min_step`: localized smoothness descent, first-order supporting inequality, and closed open-domain sublevel step-segment invariance.
- `PaperLib.Optimization.bpcg_one_step_dichotomy`: drop-versus-contraction one-step dichotomy under localized `L`-smoothness and `μ`-quadratic growth.
- `PaperLib.Optimization.le_two_mul_card_bpcgGoodSteps`, `PaperLib.Optimization.bpcg_sub_le_pow_of_hasLipschitzGradOn`, `PaperLib.Optimization.bpcg_sub_le_exp_of_hasLipschitzGradOn`, `PaperLib.Optimization.exists_bpcg_linear_convergence_of_hasLipschitzGradOn`, `PaperLib.Optimization.exists_bpcg_linear_convergence_of_sublevel`: active-support drop-step counting and explicit / existential linear convergence on convex subsets and closed open-domain sublevel sets.
- `PaperLib.Optimization.exists_hasQuadraticGrowthOn_leastSquaresObj_convexHull`, `PaperLib.Optimization.exists_bpcg_linear_convergence_leastSquaresObj`: unconditional quadratic growth and linear convergence for polyhedral least squares.
- `PaperLib.Optimization.not_hasQuadraticGrowthOn_quartic_Icc`: quartic sharpness counterexample on `[-1, 1]` (together with a private non-strongly-convex planar simplex witness).

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*


### Adaptive Lipschitz Constant Backtracking for PANOC

`PaperLib.Optimization.FirstOrder.Panoc.AdaptiveLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/Panoc/AdaptiveLipschitz.lean) · 57 public theorems · 11 definitions · 939 lines

Flags: 1 formalization caveat

Formalization of adaptive Lipschitz constant backtracking for the Proximal Averaged Newton-type method for Optimal Control (PANOC) on a general real Hilbert space `H` for minimizing `ℓ : H → ℝ` with unknown `L_true`-Lipschitz gradient `g` over a nonempty closed convex subset `U ⊆ H`:

1. **Dyadic parameter scaling and perturbation Lipschitz initialization**: `PaperLib.Optimization.lipschitzScaleL`, `PaperLib.Optimization.lipschitzScaleGamma`, `PaperLib.Optimization.lipschitzScaleSigma`, product invariance (`lipschitzScaleGamma_mul_scaleL`), tolerance preservation (`lipschitzScaleSigma_lt`), the explicit doubling bound (`le_lipschitzScaleL_clog`), and the finite-difference initial Lipschitz estimate `PaperLib.Optimization.lipschitzInitEst` (`lipschitzInitEst_nonneg`, `lipschitzInitEst_le`, `lipschitzInitEst_pos`).
2. **Local quadratic descent check and stateful adaptive PANOC**: `PaperLib.Optimization.lipschitzBacktrackCond`, automatic satisfaction above `L_true` (`lipschitzBacktrackCond_of_le`), inner backtracking counter `PaperLib.Optimization.lipschitzInnerBacktrack`, stateful iterator `PaperLib.Optimization.adaptivePanocStateIter`, projections `PaperLib.Optimization.adaptivePanocIter`, `PaperLib.Optimization.adaptivePanocDoublings`, `PaperLib.Optimization.adaptivePanocDirIter`, and sequence predicate `PaperLib.Optimization.IsAdaptivePanocSeq`.
3. **Uniform doubling cap, stabilization, global convergence, and `ℓ_∞` stopping**: monotonicity of cumulative doublings (`monotone_doublings_of_isAdaptivePanocSeq`), sharp uniform global doubling cap (`adaptivePanoc_doublings_le`), finite stabilization (`exists_adaptivePanoc_eventually_const`), finite dyadic line-search termination (`exists_panocBacktrackExp_adaptivePanoc`), square-summable vanishing residuals, cluster-set equality (`clusterSet_adaptivePanoc_bar_eq_clusterSet`), unconditional `γ`-criticality for every `γ > 0` (`isGammaCritical_of_mem_clusterSet_adaptivePanoc`, `isGammaCritical_of_mem_clusterSet_adaptivePanoc_bar`), and finite `ℓ_∞` residual termination (`exists_piLpInfNorm_fixedPointResidual_le_adaptivePanoc`, `exists_stackedControlInfNorm_fixedPointResidual_le_adaptivePanoc`).

**Main definitions**

- `PaperLib.Optimization.lipschitzScaleL`, `PaperLib.Optimization.lipschitzScaleGamma`, `PaperLib.Optimization.lipschitzScaleSigma`: dyadic parameter scaling after `k` doublings.
- `PaperLib.Optimization.lipschitzInitEst`: finite-difference initial Lipschitz constant estimate.
- `PaperLib.Optimization.lipschitzBacktrackCond`, `PaperLib.Optimization.lipschitzInnerBacktrack`: local quadratic descent check and minimal inner doubling counter.
- `PaperLib.Optimization.adaptivePanocStateIter`, `PaperLib.Optimization.adaptivePanocIter`, `PaperLib.Optimization.adaptivePanocDoublings`, `PaperLib.Optimization.adaptivePanocDirIter`, `PaperLib.Optimization.IsAdaptivePanocSeq`: stateful adaptive-Lipschitz PANOC iterator and sequence predicate.

**Main results**

- `PaperLib.Optimization.lipschitzScaleGamma_mul_scaleL`, `PaperLib.Optimization.lipschitzScaleSigma_lt`, `PaperLib.Optimization.le_lipschitzScaleL_clog`, `PaperLib.Optimization.lipschitzInitEst_le`, `PaperLib.Optimization.lipschitzInitEst_pos`.
- `PaperLib.Optimization.lipschitzBacktrackCond_of_le`, `PaperLib.Optimization.lipschitzBacktrackCond_lipschitzInnerBacktrack`, `PaperLib.Optimization.isAdaptivePanocSeq_adaptivePanocStateIter`, `PaperLib.Optimization.monotone_doublings_of_isAdaptivePanocSeq`, `PaperLib.Optimization.adaptivePanoc_doublings_le_of_le`, `PaperLib.Optimization.adaptivePanoc_doublings_le`, `PaperLib.Optimization.lipschitzBacktrackCond_of_isAdaptivePanocSeq`, `PaperLib.Optimization.exists_adaptivePanoc_eventually_const`, `PaperLib.Optimization.exists_panocBacktrackExp_adaptivePanoc`.
- `PaperLib.Optimization.summable_norm_residual_sq_adaptivePanoc_of_bddBelow`, `PaperLib.Optimization.summable_norm_residual_sq_adaptivePanoc_of_clusterSet_nonempty`, `PaperLib.Optimization.summable_norm_residual_sq_adaptivePanoc_of_bar_clusterSet_nonempty`, `PaperLib.Optimization.tendsto_norm_residual_zero_adaptivePanoc_of_bddBelow`, `PaperLib.Optimization.tendsto_norm_residual_zero_adaptivePanoc_of_clusterSet_nonempty`, `PaperLib.Optimization.tendsto_norm_residual_zero_adaptivePanoc_of_bar_clusterSet_nonempty`, `PaperLib.Optimization.clusterSet_adaptivePanoc_bar_eq_clusterSet`, `PaperLib.Optimization.isGammaCritical_of_mem_clusterSet_adaptivePanoc`, `PaperLib.Optimization.isGammaCritical_of_mem_clusterSet_adaptivePanoc_bar`, `PaperLib.Optimization.exists_piLpInfNorm_fixedPointResidual_le_adaptivePanoc`, `PaperLib.Optimization.exists_stackedControlInfNorm_fixedPointResidual_le_adaptivePanoc`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Stella, Themelis, Sopasakis & Patrinos 2017](https://doi.org/10.1109/cdc.2017.8263933), *A simple and efficient algorithm for nonlinear model predictive control*; [Themelis, Stella & Patrinos 2018](https://doi.org/10.1137/16m1080240), *Forward-backward envelope for the sum of two nonconvex functions: Further properties and nonmonotone linesearch algorithms*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### PANOC Algorithm, Global Convergence, and Fast Steps

`PaperLib.Optimization.FirstOrder.Panoc.Algorithm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/Panoc/Algorithm.lean) · 61 public theorems · 13 definitions · 1,004 lines

Formalization of the fixed-parameter Proximal Averaged Newton-type method for Optimal Control (PANOC) on a general real Hilbert space `H` for minimizing `ℓ : H → ℝ` with `L`-Lipschitz gradient `g` over a nonempty closed convex subset `U ⊆ H`:

1. **PANOC trial point, dyadic FBE backtracking, and stateful iteration**: `PaperLib.Optimization.panocTrialPoint`, `PaperLib.Optimization.PanocSufficientDecrease`, finite dyadic termination from local quadratic descent (`exists_panocBacktrackExp_of_local_descent`) and global smoothness (`exists_panocBacktrackExp`), minimal exponent `PaperLib.Optimization.panocBacktrackExp`, step size `PaperLib.Optimization.panocStepSize`, step map `PaperLib.Optimization.panocStep`, stateful iterator `PaperLib.Optimization.panocStateIter` / `PaperLib.Optimization.panocIter`, and sequence predicate `PaperLib.Optimization.IsPanocSeq`.
2. **Global convergence of PANOC and finite `ℓ_∞` termination**: antitonicity (`antitone_constrainedFBE_of_isPanocSeq`), telescoping bound (`panoc_partial_sum_residual_sq_le`), square-summability and vanishing of residuals under `BddBelow (ℓ '' U)` or nonemptiness of `clusterSet u` or `clusterSet (T_γ ∘ u)`, cluster-set equality (`clusterSet_panoc_bar_eq_clusterSet`), cluster-point criticality (`isGammaCritical_of_mem_clusterSet_panoc`, `isGammaCritical_of_mem_clusterSet_panoc_bar`), and finite termination of the coordinate `ℓ_∞` residual stopping criterion on `PiLp 2` spaces (`PaperLib.Optimization.piLpInfNorm`, `exists_piLpInfNorm_fixedPointResidual_le_of_bddBelow`, `exists_stackedControlInfNorm_fixedPointResidual_le_of_bddBelow`).
3. **Eventual acceptance of unit fast steps (no Maratos effect)**: near a local minimizer `uStar ∈ U`, directions satisfying `‖u ν + d ν - uStar‖ = o(‖R_γ(u ν)‖)` are eventually accepted with unit step size `τ = 1` (`eventually_panocStep_eq_add_dir`).
4. **Safeguarded 1D secant fast direction**: inverse-curvature direction and state update (`PaperLib.Optimization.panocSecantDir`, `PaperLib.Optimization.panocSecantNextState`).

**Main definitions**

- `PaperLib.Optimization.panocTrialPoint`: convex combination trial point `u(τ) = (1 - τ) • barU + τ • (u + d)`.
- `PaperLib.Optimization.PanocSufficientDecrease`: FBE sufficient-decrease predicate at step `τ`.
- `PaperLib.Optimization.panocBacktrackExp`, `PaperLib.Optimization.panocStepSize`, `PaperLib.Optimization.panocStep`: minimal dyadic exponent, accepted step size, and next iterate.
- `PaperLib.Optimization.panocStateIter`, `PaperLib.Optimization.panocIter`, `PaperLib.Optimization.panocDirIter`, `PaperLib.Optimization.IsPanocSeq`: stateful PANOC iterator and sequence predicate.
- `PaperLib.Optimization.piLpInfNorm`, `PaperLib.Optimization.stackedControlInfNorm`: coordinate `ℓ_∞` norms on finite `PiLp 2` and stacked Euclidean control spaces.
- `PaperLib.Optimization.panocSecantDir`, `PaperLib.Optimization.panocSecantNextState`: safeguarded 1D secant direction and state update.

**Main results**

- `PaperLib.Optimization.exists_panocBacktrackExp_of_local_descent`, `PaperLib.Optimization.exists_panocBacktrackExp`, `PaperLib.Optimization.constrainedFBE_panocStep_le_of_local_descent`, `PaperLib.Optimization.constrainedFBE_panocStep_le`, `PaperLib.Optimization.isPanocSeq_panocStateIter`.
- `PaperLib.Optimization.panoc_cluster_core`, `PaperLib.Optimization.antitone_constrainedFBE_of_isPanocSeq`, `PaperLib.Optimization.panoc_partial_sum_residual_sq_le`, `PaperLib.Optimization.summable_norm_residual_sq_of_bddBelow`, `PaperLib.Optimization.summable_norm_residual_sq_of_clusterSet_nonempty`, `PaperLib.Optimization.summable_norm_residual_sq_of_bar_clusterSet_nonempty`, `PaperLib.Optimization.tendsto_norm_residual_zero_of_bddBelow`, `PaperLib.Optimization.tendsto_norm_residual_zero_of_clusterSet_nonempty`, `PaperLib.Optimization.tendsto_norm_residual_zero_of_bar_clusterSet_nonempty`, `PaperLib.Optimization.isGammaCritical_of_mem_clusterSet_panoc`, `PaperLib.Optimization.isGammaCritical_of_mem_clusterSet_panoc_bar`, `PaperLib.Optimization.clusterSet_panoc_bar_eq_clusterSet`.
- `PaperLib.Optimization.exists_piLpInfNorm_fixedPointResidual_le_of_bddBelow`, `PaperLib.Optimization.exists_stackedControlInfNorm_fixedPointResidual_le_of_bddBelow`, `PaperLib.Optimization.eventually_panocStep_eq_add_dir`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Stella, Themelis, Sopasakis & Patrinos 2017](https://doi.org/10.1109/cdc.2017.8263933), *A simple and efficient algorithm for nonlinear model predictive control*; [Themelis, Stella & Patrinos 2018](https://doi.org/10.1137/16m1080240), *Forward-backward envelope for the sum of two nonconvex functions: Further properties and nonmonotone linesearch algorithms*


### Constrained Forward-Backward Envelope and Projected-Gradient Convergence

`PaperLib.Optimization.FirstOrder.Panoc.Envelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/Panoc/Envelope.lean) · 47 public theorems · 6 definitions · 1,295 lines

Theory of the constrained forward-backward envelope (FBE) and forward-backward splitting (FBS / projected gradient) for minimizing a smooth function `ℓ : H → ℝ` with `L`-Lipschitz gradient over a nonempty closed convex subset `U` of a real Hilbert space `H`:

1. **Projected-gradient operator, fixed-point residual, and FBS global convergence**: `PaperLib.Optimization.projGradStep` (`T_γ(u) = Π_U(u - γ g(u))`), `PaperLib.Optimization.fixedPointResidual` (`R_γ(u) = γ⁻¹ (u - T_γ(u))`), `PaperLib.Optimization.projGradIter`, and `PaperLib.Optimization.IsGammaCritical`. Establishes `γ`-independence of criticality via the Stampacchia variational inequality (`isGammaCritical_iff_isVariationalInequalitySol`), Lipschitz continuity of `T_γ` and `R_γ`, projected-gradient sufficient decrease, and global convergence of FBS cluster points to critical points for `0 < γ` and `γ * L < 2` (`isGammaCritical_of_mem_clusterSet_projGradIter`).
2. **Constrained Forward-Backward Envelope**: `PaperLib.Optimization.quadUpperModel` and `PaperLib.Optimization.constrainedFBE`, completing-the-square identity, exact attainment at `T_γ(u)`, strong-convexity lower bound on the quadratic model, exact squared-distance formula, exact coincidence with `VariationalAnalysis.forwardBackwardEnvelope` for `charIndicator U`, continuity, fundamental sandwich and segment-descent inequalities, and criticality equality.
3. **Equivalence of minima for `0 < γ` and `γ * L < 1`**: exact preservation of infimal values, global minima, local minima, strict global minima, strict local minima, global quadratic-growth (strong) minima, and local quadratic-growth minima between `constrainedFBE ℓ g U γ` on `H` and `ℓ` on `U`.
4. **`C¹` differentiability when `ℓ ∈ C²`**: exact Fréchet gradient formula `∇(φ_γ)(u) = (I - γ ∇²ℓ(u)) R_γ(u)` (`hasGradientAt_constrainedFBE_of_contDiff`) and continuous differentiability (`contDiff_one_constrainedFBE_of_contDiff_two`).
5. **Nontrivial witnesses**: positive nonconvex witness `ℓ(u) = sin (2 u)` on `[0, 2]` with `L = 4` and `γ = 3 / 20`, and sharpness counterexamples for `ℓ(u) = u ^ 2 / 2` (`L = 1`): at `γ = 2` (`γ * L = 2 > 1`) on `[-1, 1]`, `0` is a strict global minimizer of `ℓ` on `[-1, 1]` yet not a local minimizer of `constrainedFBE`; and at the boundary `γ = 1` (`γ * L = 1`) on `[1, 2]`, `constrainedFBE` is identically `1 / 2` so `0 ∉ [1, 2]` is a global minimizer of `constrainedFBE` while the strict minimizer `1` of `ℓ` on `[1, 2]` is not a strict local minimizer of `constrainedFBE`.

**Main definitions**

- `PaperLib.Optimization.projGradStep`: projected-gradient (forward-backward) step `T_γ(u) = Π_U(u - γ • g u)`.
- `PaperLib.Optimization.fixedPointResidual`: fixed-point residual `R_γ(u) = γ⁻¹ • (u - T_γ(u))`.
- `PaperLib.Optimization.projGradIter`: projected-gradient iterates `u_{k+1} = T_γ(u_k)`.
- `PaperLib.Optimization.IsGammaCritical`: `γ`-criticality predicate `T_γ(u) = u`.
- `PaperLib.Optimization.quadUpperModel`: quadratic upper model `Q_γ(u, v)`.
- `PaperLib.Optimization.constrainedFBE`: constrained forward-backward envelope `φ_γ(u)`.

**Main results**

- `PaperLib.Optimization.isGammaCritical_iff_fixedPointResidual_eq_zero`, `PaperLib.Optimization.isGammaCritical_iff_isVariationalInequalitySol`, `PaperLib.Optimization.lipschitzWith_projGradStep`, `PaperLib.Optimization.lipschitzWith_fixedPointResidual`, `PaperLib.Optimization.continuous_projGradStep`, `PaperLib.Optimization.continuous_fixedPointResidual`, `PaperLib.Optimization.apply_projGradStep_le`, `PaperLib.Optimization.isGammaCritical_of_mem_clusterSet_projGradIter`.
- `PaperLib.Optimization.quadUpperModel_eq_sub_add_norm_sq`, `PaperLib.Optimization.constrainedFBE_add_le_quadUpperModel`, `PaperLib.Optimization.constrainedFBE_eq_quadUpperModel_projGradStep`, `PaperLib.Optimization.constrainedFBE_eq_sub_add_infDist_sq`, `PaperLib.Optimization.constrainedFBE_eq_toReal_forwardBackwardEnvelope`, `PaperLib.Optimization.continuous_constrainedFBE`, `PaperLib.Optimization.constrainedFBE_le_sub_half_mul_norm_sq`, `PaperLib.Optimization.constrainedFBE_le`, `PaperLib.Optimization.apply_projGradStep_add_le_constrainedFBE`, `PaperLib.Optimization.constrainedFBE_segment_le`, `PaperLib.Optimization.constrainedFBE_projGradStep_le`, `PaperLib.Optimization.constrainedFBE_sub_le_of_mem`, `PaperLib.Optimization.constrainedFBE_eq_of_isGammaCritical`.
- `PaperLib.Optimization.sInf_constrainedFBE_eq`, `PaperLib.Optimization.isMinOn_constrainedFBE_univ_iff`, `PaperLib.Optimization.isLocalMin_constrainedFBE_iff`, `PaperLib.Optimization.isStrictMinOn_constrainedFBE_iff`, `PaperLib.Optimization.isStrictLocalMin_constrainedFBE_iff`, `PaperLib.Optimization.hasQuadGrowth_constrainedFBE_iff`, `PaperLib.Optimization.hasLocalQuadGrowth_constrainedFBE_iff`.
- `PaperLib.Optimization.hasGradientAt_constrainedFBE_of_contDiff`, `PaperLib.Optimization.contDiff_one_constrainedFBE_of_contDiff_two`.
- `PaperLib.Optimization.hasLipschitzGrad_sin_two_mul`, `PaperLib.Optimization.isLocalMin_constrainedFBE_sin_two_mul_iff`, `PaperLib.Optimization.isStrictMinOn_half_sq_Icc_zero`, `PaperLib.Optimization.not_isLocalMin_constrainedFBE_half_sq_two_zero`, `PaperLib.Optimization.constrainedFBE_half_sq_Icc_one_two_eq`, `PaperLib.Optimization.isMinOn_constrainedFBE_half_sq_one_zero_notMem`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Themelis, Stella & Patrinos 2018](https://doi.org/10.1137/16m1080240), *Forward-backward envelope for the sum of two nonconvex functions: Further properties and nonmonotone linesearch algorithms*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Stella, Themelis, Sopasakis & Patrinos 2017](https://doi.org/10.1109/cdc.2017.8263933), *A simple and efficient algorithm for nonlinear model predictive control*; [Calamai & Moré 1987](https://doi.org/10.1007/bf02592073), *Projected gradient methods for linearly constrained problems*


### Limited-Memory Inverse BFGS (L-BFGS) and Nocedal–Wright Two-Loop Recursion

`PaperLib.Optimization.FirstOrder.Panoc.LBFGS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/Panoc/LBFGS.lean) · 63 public theorems · 10 definitions · 978 lines

Operator-theoretic foundations for limited-memory inverse BFGS (L-BFGS) quasi-Newton maps on a real inner product space `H`, formulated directly on continuous linear operators `H →L[ℝ] H` with curvature memory stored as `List (H × H)` (newest curvature pair `(s, y)` at the head).

**Main definitions**

- `PaperLib.Optimization.invBfgsFactorOp`, `PaperLib.Optimization.invBfgsAdjFactorOp`, `PaperLib.Optimization.invBfgsStepOp`: right/left congruence factors and single rank-two inverse-BFGS continuous linear operator update on `H`.
- `PaperLib.Optimization.lbfgsOp`, `PaperLib.Optimization.lbfgsTwoLoopOp`: recursive L-BFGS operator and Nocedal–Wright two-loop recursion.
- `PaperLib.Optimization.lbfgsPush`: curvature-guarded bounded-memory L-BFGS history update.
- `PaperLib.Optimization.lbfgsDotEval`, `PaperLib.Optimization.lbfgsAxpyEval`, `PaperLib.Optimization.lbfgsUnitPairs`, `PaperLib.Optimization.lbfgsTwoLoopEval`: unit-curvature normalization and scalar-multiplication-instrumented two-loop evaluator on `EuclideanSpace ℝ (Fin n)`.

**Main results**

- **Single inverse-BFGS update**: adjointness (`inner_invBfgsAdjFactorOp_eq`), annihilation (`invBfgsFactorOp_apply_right`, `invBfgsAdjFactorOp_apply_left`), inverse secant equation (`invBfgsStepOp_apply_right`), rescaling invariance (`invBfgsFactorOp_smul_eq`, `invBfgsAdjFactorOp_smul_eq`, `invBfgsStepOp_smul_eq`, `invBfgsStepOp_sqrt_inv_smul_eq`), symmetry preservation (`isSymmetric_invBfgsStepOp`), quadratic form decomposition (`inner_invBfgsStepOp_self`), and hereditary positive definiteness (`posDef_invBfgsStepOp`).
- **Recursive L-BFGS operator and two-loop recursion**: exact equivalence (`lbfgsTwoLoopOp_eq_lbfgsOp`), pairwise and unit-curvature rescaling invariance (`lbfgsOp_map_smul_eq`, `lbfgsTwoLoopOp_map_smul_eq`, `lbfgsOp_map_sqrt_inv_smul_eq`), linearity and continuity (`lbfgsTwoLoopOp_zero`, `lbfgsTwoLoopOp_add`, `lbfgsTwoLoopOp_smul`, `continuous_lbfgsTwoLoopOp`), symmetry (`isSymmetric_lbfgsOp`, `inner_lbfgsOp_comm`), positive definiteness (`inner_lbfgsOp_self_pos`, `inner_lbfgsTwoLoopOp_self_pos`), invertibility (`injective_lbfgsOp`, `bijective_lbfgsOp`), inverse secant equations (`lbfgsOp_cons_secant`, `lbfgsTwoLoopOp_cons_secant`), and bounded-memory push invariants (`length_lbfgsPush_le`, `forall_inner_pos_lbfgsPush`, `lbfgsOp_lbfgsPush_secant`, `lbfgsTwoLoopOp_lbfgsPush_secant`).
- **Operation count and Euclidean matrix bridge**: `lbfgsTwoLoopEval_fst_eq_lbfgsTwoLoopOp`, `lbfgsTwoLoopEval_snd_eq`, `lbfgsTwoLoopEval_snd_le_of_length_le`, `lbfgsTwoLoopEval_lbfgsPush`, `invBfgsStepOp_toEuclideanCLM`, `lbfgsOp_singleton_eq_bfgsInvUpdate`, and `lbfgsTwoLoopOp_singleton_eq_bfgsInvUpdate_mulVec`.

**Sources**: [Luenberger & Ye 2008](https://doi.org/10.1007/978-0-387-74503-9), *Linear and Nonlinear Programming*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Liu & Nocedal 1989](https://doi.org/10.1007/bf01589116), *On the limited memory BFGS method for large scale optimization*; [Stella, Themelis, Sopasakis & Patrinos 2017](https://doi.org/10.1109/cdc.2017.8263933), *A simple and efficient algorithm for nonlinear model predictive control*


