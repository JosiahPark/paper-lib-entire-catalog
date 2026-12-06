# Primal Dual

Area `PaperLib.Optimization.PrimalDual` of DeepMind's PaperLib: 25 modules, 914 public theorems, 180 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AugmentedLagrangianFlow` | 17 | Primal–Dual Gradient Flows for Proximal and Generalized Augmented Lagrangians |
| `ChambollePock` | 26 | Chambolle–Pock Resolvent Equivalence, Fejér Descent, Convergence, and Sharpness |
| `ChambollePock/Basic` | 63 | Chambolle–Pock Preconditioning Metric, Lyapunov Energy, Saddle KKT Operator, and Steps |
| `CompositeChambollePock` | 22 | Composite Chambolle–Pock Primal–Dual Duality and Splitting for Linear Operators |
| `ConsensusADMM/Operator` | 31 | Consensus ADMM Operator and Graph Dart Incidence Algebra |
| `ConsensusADMM/Spectral` | 44 | Spectral and Orthogonal-Subspace Decomposition of Consensus ADMM |
| `DecentralizedSuda` | 70 | Primal-Dual SUDA Framework, Decentralized Scheme Realizations, and Modal Spectral Contractions |
| `DualDecomposition/Basic` | 44 | Constraint-Coupled Dual Decomposition, Supergradient Ascent, and Consensus |
| `DualDecomposition/BundleDual` | 40 | Concave Cutting-Plane Bundle Models and Quasi-Newton Dual Ascent |
| `DualDecomposition/ConsensusLagrangian` | 42 | Consensus Lagrangian Weak Duality and Balanced Dual Multiplier Invariance |
| `EntropicMatrixInterop/SchrodingerPotentialDuality` | 28 | Schrödinger Potential Duality, Sinkhorn Dual Ascent, and Zero-Temperature Limits |
| `LagrangianRelaxation/DualDuality` | 56 | Separable Finite-Feasible Lagrangian Relaxation and Duality |
| `LagrangianRelaxation/ErgodicPrimalRecovery` | 38 | `s^ν`-Weighted Ergodic Primal Recovery for Lagrangian Dual Subgradient Methods |
| `LagrangianRelaxation/EverettMultiplier` | 25 | Everett's Generalized Lagrange Multiplier Theorem |
| `LagrangianRelaxation/GeoffrionDuality` | 25 | Geoffrion's Lagrangian Relaxation Duality Theorem |
| `LagrangianRelaxation/SubgradientPolyak` | 43 | Lagrangian Dual Subgradient, Surrogate Polyak Steps, and Feasibility-Refutation Level Bounds |
| `LinearizedADMM/GlobalConvergence` | 10 | Global KKT Convergence and Semi-Linearized Identity-Block Splitting |
| `LinearizedADMM/LyapunovRegularity` | 28 | Pythagorean Lyapunov Descent, Asymptotic Regularity, and Stopping Termination |
| `LinearizedADMM/MatrixSplitting` | 36 | Matrix Proximal Splitting, Column $\ell_{2,1}$ Shrinkage, and Skinny-SVD Low-Rank Representation |
| `LinearizedADMM/SubproblemKKT` | 50 | Completed-Square Proximal Subproblems, KKT Optimality, and Adaptive Penalty Schedules |
| `MetricSeminorm` | 52 | Self-Adjoint Positive-Semidefinite Operators and Quadratic Seminorms |
| `NonlinearADMM` | 27 | Two-Block Nonlinear-Constrained ADMM, Saddle-Point Duality, and Sharp Convergence |
| `OverrelaxedPdhg` | 51 | Over-Relaxed Chambolle–Pock Primal–Dual Hybrid Gradient Splitting |
| `SaddlePointDynamics` | 14 | Global Saddle Points and Continuous-Time Primal-Dual Saddle-Point Dynamics |
| `SaddleSubdiff` | 32 | Saddle-Point Subdifferentials, Cesàro Averages, and Smooth-Convex Bridges |

### Primal–Dual Gradient Flows for Proximal and Generalized Augmented Lagrangians

`PaperLib.Optimization.PrimalDual.AugmentedLagrangianFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/AugmentedLagrangianFlow.lean) · 17 public theorems · 9 definitions · 1,390 lines

Global Lipschitz continuity, existence and uniqueness of primal–dual equilibria, explicit quadratic Lyapunov functions with Lipschitz gradients, and positive orthant invariance for primal–dual gradient flows associated with proximal augmented Lagrangians and generalized augmented Lagrangians on real Hilbert spaces:

1. **Proximal augmented Lagrangian primal–dual gradient flow** (`Optimization.proxAugLag`, `Optimization.proxAugLagField`, `Optimization.lipschitzWith_proxAugLagField`, `Optimization.existsUnique_proxAugLag_equilibrium`, `Optimization.proxAugLagField_quadraticLyapunov`): for $\mu_f$-strongly convex $f$ with $L_f$-Lipschitz gradient, proper lower semicontinuous convex $g$, penalty $\mu > 0$, and bounded linear $T : H_1 \to H_2$ with $\|T^* y\| \ge \sigma_{\min}\|y\|$, $F_{\mathrm{PAL}}$ has a unique equilibrium $z^\star$ and admits a $C^1$ quadratic Lyapunov function $V(z) = \frac{1}{2}\|z - z^\star\|^2 + \epsilon\langle T(x - x^\star), y - y^\star\rangle$ with Lipschitz gradient certifying global exponential decay.
2. **Generalized augmented Lagrangian primal–dual gradient flow** (`Optimization.genLagPenalty`, `Optimization.genAugLag`, `Optimization.genAugLagField`, `Optimization.lipschitzWith_genAugLagField`, `Optimization.existsUnique_genAugLag_equilibrium`, `Optimization.genAugLagField_quadraticLyapunov`, `Optimization.genAugLag_dual_nonneg_of_scaled_flow`): analogous equilibrium, quadratic Lyapunov, and nonnegative-rescaling dual orthant invariance results for mixed inequality and equality linear constraints (`genAugLag` gives the inequality-constrained potential, while `genAugLagField` supports mixed inequality and equality masks).
3. **Quadratic example** (`Optimization.proxAugLag_quadratic_witness`).

**Main declarations**

- `Optimization.proxAugLag`, `Optimization.proxAugLagField`, `Optimization.lipschitzWith_proxAugLagField`, `Optimization.existsUnique_proxAugLag_equilibrium`, `Optimization.proxAugLagField_quadraticLyapunov`.
- `Optimization.genLagPenalty`, `Optimization.genAugLag`, `Optimization.genAugLagField`, `Optimization.lipschitzWith_genAugLagField`, `Optimization.existsUnique_genAugLag_equilibrium`, `Optimization.genAugLagField_quadraticLyapunov`, `Optimization.genAugLag_dual_nonneg_of_scaled_flow`.
- `Optimization.proxAugLag_quadratic_witness`.

**Sources**: [Dhingra, Khong & Jovanović 2018](https://doi.org/10.1109/tac.2018.2867589), *The Proximal Augmented Lagrangian Method for Nonsmooth Composite Optimization*; [Qu & Li 2018](https://doi.org/10.1109/lcsys.2018.2851375), *On the Exponential Stability of Primal-Dual Gradient Dynamics*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Vidyasagar 2002](https://doi.org/10.1137/1.9780898719185), *Nonlinear Systems Analysis*


### Chambolle–Pock Resolvent Equivalence, Fejér Descent, Convergence, and Sharpness

`PaperLib.Optimization.PrimalDual.ChambollePock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/ChambollePock.lean) · 26 public theorems · 0 definitions · 1,067 lines

Building on `PaperLib.Optimization.PrimalDual.ChambollePock.Basic`, this module establishes the algorithmic theory, global convergence, and parameter sharpness of the Chambolle–Pock primal–dual splitting algorithm in real Hilbert spaces:

1. preconditioned proximal point resolvent equivalence (`chambollePockStep_eq_precondResolvent`), one-step and general-`θ` half-step dual-first shift equivalences, and proximal fixed-point characterizations for arbitrary extrapolation `θ : ℝ`;
2. one-step Lyapunov Fejér descent at `θ = 1`, energy monotonicity and telescoping step-energy bounds under `τ * σ * ‖L‖ ^ 2 ≤ 1`, and iterate boundedness with asymptotic regularity in arbitrary (possibly infinite-dimensional) real Hilbert spaces under `τ * σ * ‖L‖ ^ 2 < 1`;
3. finite-dimensional global convergence of primal-first and dual-first iterations — both for general operator-coupled KKT systems `(F, GStar, L)` and for uncoupled splitting `L = id` with `IsPrimalDualSaddle`;
4. positive Hilbert and two-dimensional Euclidean convergence witnesses alongside sharpness counterexamples at `θ = 0`, at the critical boundary `τ * σ * ‖L‖ ^ 2 = 1`, and in the supercritical regime `τ * σ * ‖L‖ ^ 2 = 4 > 1` (exponential divergence `‖z_k‖ ≥ 6 ^ k`).

**Main declarations**

- Resolvent, shift, and fixed-point equivalences: `Optimization.chambollePockDualFirstIter_shift_eq_chambollePockIter`, `Optimization.chambollePockThetaDualFirstIter_succ_eq_chambollePockThetaIter`, `Optimization.tendsto_chambollePockThetaDualFirstIter_of_tendsto`, `Optimization.chambollePockStep_eq_precondResolvent`, `Optimization.mem_zeroSet_chambollePockKKTOp_iff_proximalMap_fixed`, `Optimization.isPrimalDualSaddle_iff_proximalMap_fixed`, `Optimization.chambollePockThetaStep_eq_self_iff_mem_zeroSet`, `Optimization.continuous_chambollePockThetaStep`.
- Lyapunov Fejér descent and asymptotic regularity: `Optimization.chambollePockEnergy_step_le`, `Optimization.antitone_chambollePockEnergy_iter`, `Optimization.sum_chambollePockEnergy_step_le`, `Optimization.tendsto_norm_chambollePockThetaIter_sub_zero`.
- Finite-dimensional global convergence: `Optimization.tendsto_chambollePockIter_zeroSet`, `Optimization.tendsto_chambollePockThetaIter_zeroSet`, `Optimization.tendsto_chambollePockIter_saddle_and_min`, `Optimization.tendsto_chambollePockThetaDualFirstIter_zeroSet`, `Optimization.tendsto_chambollePockDualFirstIter_zeroSet`, `Optimization.tendsto_chambollePockThetaIter_id`, `Optimization.tendsto_chambollePockThetaDualFirstIter_id`.
- Sharpness counterexamples and positive witnesses: `Optimization.chambollePockThetaIter_theta_zero_invariant`, `Optimization.chambollePockThetaIter_theta_zero_not_convergent`, `Optimization.exists_nontrivial_hilbert_chambollePock_witness`, `Optimization.exists_chambollePock_euclidean2_convergence`, `Optimization.not_isMetricOperator_chambollePockMetric_critical`, `Optimization.norm_chambollePockIter_ge_six_pow_of_supercritical`, `Optimization.not_tendsto_chambollePockIter_of_supercritical`.

**Sources**: [Chambolle & Pock 2015](https://doi.org/10.1007/s10107-015-0957-3), *On the ergodic convergence rates of a first-order primal-dual algorithm*; [Esser, Zhang & Chan 2010](https://doi.org/10.1137/09076934x), *A General Framework for a Class of First Order Primal-Dual Algorithms for Convex Optimization in Imaging Science*; [He & Yuan 2012](https://doi.org/10.1137/100814494), *Convergence Analysis of Primal-Dual Algorithms for a Saddle-Point Problem: From Contraction Perspective*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Chambolle–Pock Preconditioning Metric, Lyapunov Energy, Saddle KKT Operator, and Steps

`PaperLib.Optimization.PrimalDual.ChambollePock.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/ChambollePock/Basic.lean) · 63 public theorems · 15 definitions · 1,055 lines

Core operator-theoretic and variational foundations for the Chambolle–Pock first-order primal–dual splitting algorithm on real Hilbert spaces `H₁` and `H₂` coupled by a bounded linear operator `L : H₁ →L[ℝ] H₂`:

1. the symmetric block preconditioning metric operator `chambollePockMetric` and coupled Lyapunov energy `chambollePockEnergy` (half-metric inner-product identity, quadratic coercivity, nonnegativity under `τ * σ * ‖L‖ ^ 2 ≤ 1`, and positive-definiteness under `τ * σ * ‖L‖ ^ 2 < 1`);
2. the saddle-point KKT monotone operator `chambollePockKKTOp` (maximal monotonicity, Lagrangian saddle-point equivalence, and primal optimality), together with the uncoupled (`L = id`) saddle predicate `IsPrimalDualSaddle`, Hilbert weak duality, zero-duality-gap primal and dual optimality, and necessity of negation in the dual objective;
3. the primal-first and dual-first Chambolle–Pock step maps and iterate sequences — both at unit extrapolation `θ = 1` on `WithLp 2 (H₁ × H₂)` (`chambollePockPrimalStep`, `chambollePockDualStep`, `chambollePockStep`, `chambollePockIter`, `chambollePockDualFirstStep`, `chambollePockDualFirstIter`) and for general extrapolation `θ : ℝ` on `H₁ × H₂` (`chambollePockThetaStep`, `chambollePockThetaIter`, `chambollePockThetaDualFirstStep`, `chambollePockThetaDualFirstIter`), with exact agreement identities at `θ = 1`.

**Main declarations**

- Preconditioning metric and Lyapunov energy: `Optimization.chambollePockMetric`, `Optimization.isSymmetric_chambollePockMetric`, `Optimization.isMetricOperator_chambollePockMetric`, `Optimization.chambollePockEnergy`, `Optimization.chambollePockEnergy_eq_half_inner_metric`, `Optimization.mul_le_chambollePockEnergy`, `Optimization.chambollePockEnergy_le_mul`, `Optimization.chambollePockEnergy_nonneg`, `Optimization.chambollePockEnergy_eq_zero_iff`.
- Saddle KKT operator and uncoupled saddle duality: `Optimization.chambollePockKKTOp`, `Optimization.mem_zeroSet_chambollePockKKTOp_iff`, `Optimization.isMaximalMonotone_chambollePockKKTOp`, `Optimization.isSaddlePoint_of_mem_zeroSet_chambollePockKKTOp`, `Optimization.mem_zeroSet_chambollePockKKTOp_of_isSaddlePoint`, `Optimization.isMinOn_primal_of_mem_zeroSet_chambollePockKKTOp`, `Optimization.IsPrimalDualSaddle`, `Optimization.mem_zeroSet_chambollePockKKTOp_id_iff`, `Optimization.neg_add_fenchelConjugate_innerₗ_le_add`, `Optimization.isPrimalDualSaddle_iff_mem_subdifferential`, `Optimization.isPrimalDualSaddle_iff_duality_gap_zero`, `Optimization.IsPrimalDualSaddle.isMinOn_primal`, `Optimization.IsPrimalDualSaddle.isMinOn_dual`, `Optimization.IsPrimalDualSaddle.zero_mem_subdifferential_add`, `Optimization.exists_saddle_primal_add_ne_dual_add`.
- Primal-first and dual-first step maps and iterations: `Optimization.chambollePockPrimalStep`, `Optimization.chambollePockDualStep`, `Optimization.chambollePockStep`, `Optimization.chambollePockIter`, `Optimization.chambollePockDualFirstStep`, `Optimization.chambollePockDualFirstIter`, `Optimization.chambollePockThetaStep`, `Optimization.chambollePockThetaIter`, `Optimization.chambollePockStep_eq_toLp_thetaStep`, `Optimization.chambollePockIter_eq_toLp_thetaIter`, `Optimization.chambollePockThetaDualFirstStep`, `Optimization.chambollePockThetaDualFirstIter`.

**Sources**: [Chambolle & Pock 2015](https://doi.org/10.1007/s10107-015-0957-3), *On the ergodic convergence rates of a first-order primal-dual algorithm*; [Esser, Zhang & Chan 2010](https://doi.org/10.1137/09076934x), *A General Framework for a Class of First Order Primal-Dual Algorithms for Convex Optimization in Imaging Science*; [He & Yuan 2012](https://doi.org/10.1137/100814494), *Convergence Analysis of Primal-Dual Algorithms for a Saddle-Point Problem: From Contraction Perspective*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*


### Composite Chambolle–Pock Primal–Dual Duality and Splitting for Linear Operators

`PaperLib.Optimization.PrimalDual.CompositeChambollePock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/CompositeChambollePock.lean) · 22 public theorems · 1 definitions · 606 lines

Given proper, lower semicontinuous, convex functionals `f : H₂ → EReal` and `g : H₁ → EReal` on real Hilbert spaces coupled by a bounded linear operator `K : H₁ →L[ℝ] H₂`, the composite program `min_{x : H₁} (g x + f (K x))` has Fenchel–Rockafellar dual `min_{u : H₂} (g*(-K† u) + f*(u))` and saddle system `-K† u ∈ ∂g(x)`, `K x ∈ ∂f*(u)`. Building directly on the canonical Chambolle–Pock saddle KKT operator `Optimization.chambollePockKKTOp`, Lyapunov energy `Optimization.chambollePockEnergy`, and `θ`-extrapolated splitting iterations `Optimization.chambollePockThetaStep`, `Optimization.chambollePockThetaIter`, and `Optimization.chambollePockThetaDualFirstIter` from `PaperLib.Optimization.PrimalDual.ChambollePock`, this module establishes composite Fenchel–Rockafellar weak duality, zero-duality-gap primal and dual optimality, Moreau–Rockafellar first-order optimality, conjugate-specialized Fejér descent and finite-dimensional convergence under `γ * τ * ‖K‖ ^ 2 < 1`, reduction to `Optimization.IsPrimalDualSaddle` at `K = id`, a rank-one active Hilbert witness on arbitrary nontrivial Hilbert spaces, and step-size sharpness against the unsquared bound `γ * τ = ‖K‖⁻¹`.

**Main declarations**

- Composite Fenchel–Rockafellar saddle duality: `Optimization.IsCompositePrimalDualSaddle`, `Optimization.isCompositePrimalDualSaddle_iff_mem_zeroSet`, `Optimization.isCompositePrimalDualSaddle_id_iff`, `Optimization.compositeWeakDuality`, `Optimization.isCompositePrimalDualSaddle_iff_mem_subdifferential`, `Optimization.isCompositePrimalDualSaddle_iff_duality_gap_zero`, `Optimization.IsCompositePrimalDualSaddle.isMinOn_primal`, `Optimization.IsCompositePrimalDualSaddle.isMinOn_dual`, `Optimization.IsCompositePrimalDualSaddle.zero_mem_subdifferential_add_comp`, `Optimization.IsCompositePrimalDualSaddle.lagrangian_saddle`.
- Conjugate-specialized Chambolle–Pock fixed points, Fejér descent, and convergence: `Optimization.isCompositePrimalDualSaddle_iff_proximalMap_fixed`, `Optimization.chambollePockThetaStep_fenchelConjugate_eq_self_iff`, `Optimization.continuous_chambollePockThetaStep_fenchelConjugate`, `Optimization.chambollePockEnergy_step_le_of_isCompositePrimalDualSaddle`, `Optimization.antitone_chambollePockEnergy_iter_of_isCompositePrimalDualSaddle`, `Optimization.sum_chambollePockEnergy_step_le_of_isCompositePrimalDualSaddle`, `Optimization.tendsto_norm_compositeChambollePockIter_sub_zero`, `Optimization.tendsto_compositeChambollePockIter`, `Optimization.tendsto_compositeChambollePockDualFirstIter`.
- Active rank-one Hilbert witness and unsquared step-size sharpness: `Optimization.exists_nontrivial_compositeChambollePock_witness`, `Optimization.exists_compositeChambollePockIter_not_convergent_of_step_eq_inv_opNorm`.

**Sources**: [Chambolle & Pock 2015](https://doi.org/10.1007/s10107-015-0957-3), *On the ergodic convergence rates of a first-order primal-dual algorithm*; [Esser, Zhang & Chan 2010](https://doi.org/10.1137/09076934x), *A General Framework for a Class of First Order Primal-Dual Algorithms for Convex Optimization in Imaging Science*; [He & Yuan 2012](https://doi.org/10.1137/100814494), *Convergence Analysis of Primal-Dual Algorithms for a Saddle-Point Problem: From Contraction Perspective*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar 1974](https://doi.org/10.1137/1.9781611970524), *Conjugate Duality and Optimization*


### Consensus ADMM Operator and Graph Dart Incidence Algebra

`PaperLib.Optimization.PrimalDual.ConsensusADMM.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/ConsensusADMM/Operator.lean) · 31 public theorems · 8 definitions · 724 lines

This module formalizes the directed-edge (`SimpleGraph.Dart`) operator algebra, local quadratic subproblem optimality, affine Douglas–Rachford / consensus ADMM transition operator, and fixed-point consensus properties on finite simple graphs `G : SimpleGraph V` with feature space `F`:

- **Dart swap involution (`PaperLib.Optimization.dartSwapMatrix`)**: permutation matrix on `G.Dart × F` sending `(d, r)` to `(d.symm, r)`, satisfying symmetry (`Sᵀ = S`), involution (`S * S = 1`), `Equiv.Perm` representation (`PaperLib.Optimization.dartSwapPerm`), and vector swap action.
- **Tail incidence matrix (`PaperLib.Optimization.dartIncidenceMatrix`)**: `(G.Dart × F) × (V × F)` matrix mapping `(d, r) (i, s) ↦ 1` iff `d.fst = i ∧ r = s`, with broadcast action `(D *ᵥ x) (d, r) = x (d.fst, r)`, degree-fiber adjoint aggregation `((Dᵀ *ᵥ z) (i, r))`, degree-diagonal Gram identity `Dᵀ * D = Matrix.diagonal fun p ↦ (G.degree p.1 : ℝ)`, and adjacency-matrix identity `Dᵀ * S * D`.
- **Vertex-degree resolvent (`PaperLib.Optimization.admmResolventMatrix`)**: diagonal resolvent `(I + ρ Dᵀ D)⁻¹` with entries `(1 + ρ * (G.degree p.1 : ℝ))⁻¹`, symmetry, and left/right resolvent identities for `0 ≤ ρ`.
- **Local node proxy and variational optimality (`PaperLib.Optimization.admmLocalProxy`, `PaperLib.Optimization.admmLocalSubproblemObj`, `PaperLib.Optimization.isMinOn_admmLocalProxy_subproblem`)**: exact square-completion identity showing that for `0 < ρ`, `fun r ↦ admmLocalProxy G F ρ u z (i, r)` is the unique global minimizer of the node-`i` regularized quadratic ADMM subproblem.
- **Consensus ADMM affine transition (`PaperLib.Optimization.consensusAdmmMatrix`, `PaperLib.Optimization.consensusAdmmInput`, `PaperLib.Optimization.consensusAdmm_step_apply`)**: equivalence between the matrix-vector update `M *ᵥ z + b` and the componentwise over-relaxed reflection update `(1 - β) * z (d, r) + β * (-z (d.symm, r) + 2 * ρ * admmLocalProxy G F ρ u z (d.snd, r))`, together with fixed-point edge consensus, sum conservation, global averaging on connected graphs, and a concrete `K₂` benchmark witness.

**Main declarations**

- **Dart swap matrix**: `PaperLib.Optimization.dartSwapPerm`, `PaperLib.Optimization.dartSwapMatrix`, `PaperLib.Optimization.dartSwapMatrix_def`, `PaperLib.Optimization.dartSwapMatrix_apply`, `PaperLib.Optimization.dartSwapMatrix_transpose`, `PaperLib.Optimization.dartSwapMatrix_isSymm`, `PaperLib.Optimization.dartSwapMatrix_mul_self`, `PaperLib.Optimization.dartSwapMatrix_sq`, `PaperLib.Optimization.dartSwapMatrix_mulVec_apply`.
- **Dart incidence matrix**: `PaperLib.Optimization.dartIncidenceMatrix`, `PaperLib.Optimization.dartIncidenceMatrix_def`, `PaperLib.Optimization.dartIncidenceMatrix_apply`, `PaperLib.Optimization.dartIncidenceMatrix_mulVec_apply`, `PaperLib.Optimization.dartIncidenceMatrix_transpose_mulVec_apply`, `PaperLib.Optimization.dartIncidenceMatrix_transpose_mul_self`, `PaperLib.Optimization.dartIncidenceMatrix_transpose_mul_swap_mul_self_mulVec_apply`.
- **Resolvent and local proxy**: `PaperLib.Optimization.admmResolventMatrix`, `PaperLib.Optimization.admmResolventMatrix_def`, `PaperLib.Optimization.admmResolventMatrix_apply`, `PaperLib.Optimization.admmResolventMatrix_transpose`, `PaperLib.Optimization.one_add_mul_admmResolventMatrix`, `PaperLib.Optimization.admmResolventMatrix_mul_one_add`, `PaperLib.Optimization.admmLocalProxy`, `PaperLib.Optimization.admmLocalProxy_def`, `PaperLib.Optimization.admmLocalProxy_apply`.
- **Variational subproblem characterization**: `PaperLib.Optimization.admmLocalSubproblemObj`, `PaperLib.Optimization.admmLocalSubproblemObj_def`, `PaperLib.Optimization.admmLocalSubproblemObj_eq_add`, `PaperLib.Optimization.isMinOn_admmLocalProxy_subproblem`.
- **Consensus ADMM transition and fixed points**: `PaperLib.Optimization.consensusAdmmMatrix`, `PaperLib.Optimization.consensusAdmmMatrix_def`, `PaperLib.Optimization.consensusAdmmInput`, `PaperLib.Optimization.consensusAdmmInput_def`, `PaperLib.Optimization.consensusAdmm_step_apply`, `PaperLib.Optimization.admmLocalProxy_eq_of_isFixedPt_consensusAdmm`, `PaperLib.Optimization.sum_admmLocalProxy_eq_of_isFixedPt_consensusAdmm`, `PaperLib.Optimization.card_mul_admmLocalProxy_eq_of_preconnected`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Eckstein & Bertsekas 1992](https://doi.org/10.1007/bf01581204), *On the Douglas–Rachford splitting method and the proximal point algorithm for maximal monotone operators*; [Shi, Ling, Yuan et al. 2014](https://doi.org/10.1109/tsp.2014.2304432), *On the Linear Convergence of the ADMM in Decentralized Consensus Optimization*; [Chang, Hong & Wang 2015](https://doi.org/10.1109/tsp.2014.2367458), *Multi-Agent Distributed Optimization via Inexact Consensus ADMM*


### Spectral and Orthogonal-Subspace Decomposition of Consensus ADMM

`PaperLib.Optimization.PrimalDual.ConsensusADMM.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/ConsensusADMM/Spectral.lean) · 44 public theorems · 12 definitions · 1,428 lines

This module develops the orthogonal fixed-point decomposition, complex norm-dissipation identity, and reduced-subspace Schur stability theory for the relaxed directed-edge consensus ADMM operator `PaperLib.Optimization.consensusAdmmMatrix` on finite simple graphs:

1. **Fixed-point subspace and orthonormal basis decomposition**:
- `PaperLib.Optimization.consensusAdmmFixedSubmodule`: kernel `LinearMap.ker (1 - T.toEuclideanLin)` in `EuclideanSpace ℝ (G.Dart × F)`.
- `PaperLib.Optimization.consensusAdmmKernelRank`, `PaperLib.Optimization.consensusAdmmPerpRank`: dimensions of the fixed-point subspace `K` and its orthogonal complement `Kᗮ`.
- `PaperLib.Optimization.consensusAdmmBasisB`, `PaperLib.Optimization.consensusAdmmBasisM`: orthonormal column matrices `B` and `M` for `K` and `Kᗮ` built from `stdOrthonormalBasis`, satisfying `Bᵀ * B = 1`, `Mᵀ * M = 1`, `Mᵀ * B = 0`, `Bᵀ * M = 0`, and `B * Bᵀ + M * Mᵀ = 1`.
2. **Exact norm-dissipation identity and kernel characterization**:
- Complex reflection matrix `PaperLib.Optimization.consensusAdmmReflectionComplex` and complex ADMM transition matrix `PaperLib.Optimization.consensusAdmmMatrixComplex`, satisfying exact degree-fiber norm dissipation (`PaperLib.Optimization.sum_norm_sq_consensusAdmmReflectionComplex_mulVec`, `PaperLib.Optimization.sum_norm_sq_consensusAdmmMatrixComplex_mulVec`).
- Kernel and adjoint-kernel characterizations (`PaperLib.Optimization.consensusAdmm_fixedPt_iff`, `PaperLib.Optimization.consensusAdmm_transpose_fixedPt_iff`) for `0 < ρ` and `β ∈ Set.Ioo 0 1`, yielding `Dᵀ * B = 0`, `(1 + S) * B = 0`, `Bᵀ * b = 0`, and `T * M = M * (Mᵀ * T * M)`.
3. **Reduced subsystem, Schur stability, and equilibrium reconstruction**:
- `PaperLib.Optimization.consensusAdmmReducedMatrix`, `PaperLib.Optimization.consensusAdmmReducedInput`, `PaperLib.Optimization.consensusAdmmReducedProxy`, and `PaperLib.Optimization.consensusAdmmReducedEq`.
- Orthogonality invariance `PaperLib.Optimization.admmLocalProxy_eq_reducedProxy`, Schur stability `PaperLib.Optimization.consensusAdmmReducedMatrix_isSchurStable`, nonsingularity `PaperLib.Optimization.isUnit_one_sub_consensusAdmmReducedMatrix`, equilibrium fixed-point and global consensus averaging (`PaperLib.Optimization.consensusAdmmReducedEq_fixed`, `PaperLib.Optimization.consensusAdmmReducedEq_step`, `PaperLib.Optimization.card_mul_consensusAdmmReducedProxy_eq_of_preconnected`, `PaperLib.Optimization.consensusAdmmReducedProxy_eq_avg_of_connected`), Euclidean Lipschitz stability `PaperLib.Optimization.norm_toLp_two_consensusAdmmReducedEq_sub_le`, and an explicit `K₂` example (`PaperLib.Optimization.completeFinTwo_consensusAdmmReducedMatrix_isSchurStable`).

**Main declarations**

- **Fixed-point subspace and orthonormal bases**: `PaperLib.Optimization.consensusAdmmFixedSubmodule`, `PaperLib.Optimization.consensusAdmmFixedSubmodule_def`, `PaperLib.Optimization.mem_consensusAdmmFixedSubmodule_iff`, `PaperLib.Optimization.consensusAdmmKernelRank`, `PaperLib.Optimization.consensusAdmmKernelRank_def`, `PaperLib.Optimization.consensusAdmmPerpRank`, `PaperLib.Optimization.consensusAdmmPerpRank_def`, `PaperLib.Optimization.consensusAdmmBasisB`, `PaperLib.Optimization.consensusAdmmBasisB_def`, `PaperLib.Optimization.consensusAdmmBasisB_apply`, `PaperLib.Optimization.consensusAdmmBasisM`, `PaperLib.Optimization.consensusAdmmBasisM_def`, `PaperLib.Optimization.consensusAdmmBasisM_apply`, `PaperLib.Optimization.consensusAdmmBasisB_transpose_mul_self`, `PaperLib.Optimization.consensusAdmmBasisM_transpose_mul_self`, `PaperLib.Optimization.consensusAdmmBasisM_transpose_mul_basisB`, `PaperLib.Optimization.consensusAdmmBasisB_transpose_mul_basisM`, `PaperLib.Optimization.consensusAdmmBasisB_mul_transpose_add_basisM`.
- **Complex norm dissipation and kernel characterization**: `PaperLib.Optimization.consensusAdmmReflectionComplex`, `PaperLib.Optimization.consensusAdmmReflectionComplex_def`, `PaperLib.Optimization.consensusAdmmMatrixComplex`, `PaperLib.Optimization.consensusAdmmMatrixComplex_def`, `PaperLib.Optimization.consensusAdmmMatrixComplex_eq_convex_comb`, `PaperLib.Optimization.sum_norm_sq_consensusAdmmReflectionComplex_mulVec`, `PaperLib.Optimization.sum_norm_sq_consensusAdmmMatrixComplex_mulVec`, `PaperLib.Optimization.consensusAdmm_fixedPt_iff`, `PaperLib.Optimization.consensusAdmm_transpose_fixedPt_iff`, `PaperLib.Optimization.dartIncidenceMatrix_transpose_mul_basisB`, `PaperLib.Optimization.one_add_dartSwapMatrix_mul_basisB`, `PaperLib.Optimization.consensusAdmmBasisB_transpose_mul_input`, `PaperLib.Optimization.consensusAdmmMatrix_mul_basisM`.
- **Reduced subsystem and Schur stability**: `PaperLib.Optimization.consensusAdmmReducedMatrix`, `PaperLib.Optimization.consensusAdmmReducedMatrix_def`, `PaperLib.Optimization.consensusAdmmReducedInput`, `PaperLib.Optimization.consensusAdmmReducedInput_def`, `PaperLib.Optimization.consensusAdmmReducedProxy`, `PaperLib.Optimization.consensusAdmmReducedProxy_def`, `PaperLib.Optimization.consensusAdmmReducedEq`, `PaperLib.Optimization.consensusAdmmReducedEq_def`, `PaperLib.Optimization.admmLocalProxy_eq_reducedProxy`, `PaperLib.Optimization.consensusAdmmReducedMatrix_isSchurStable`, `PaperLib.Optimization.isUnit_one_sub_consensusAdmmReducedMatrix`, `PaperLib.Optimization.consensusAdmmReducedEq_fixed`, `PaperLib.Optimization.consensusAdmmReducedEq_step`, `PaperLib.Optimization.card_mul_consensusAdmmReducedProxy_eq_of_preconnected`, `PaperLib.Optimization.consensusAdmmReducedProxy_eq_avg_of_connected`, `PaperLib.Optimization.norm_toLp_two_consensusAdmmReducedEq_sub_le`, `PaperLib.Optimization.completeFinTwo_consensusAdmmReducedMatrix_isSchurStable`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Shi, Ling, Yuan et al. 2014](https://doi.org/10.1109/tsp.2014.2304432), *On the Linear Convergence of the ADMM in Decentralized Consensus Optimization*; [Eckstein & Bertsekas 1992](https://doi.org/10.1007/bf01581204), *On the Douglas–Rachford splitting method and the proximal point algorithm for maximal monotone operators*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Chang, Hong & Wang 2015](https://doi.org/10.1109/tsp.2014.2367458), *Multi-Agent Distributed Optimization via Inexact Consensus ADMM*


### Primal-Dual SUDA Framework, Decentralized Scheme Realizations, and Modal Spectral Contractions

`PaperLib.Optimization.PrimalDual.DecentralizedSuda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/DecentralizedSuda.lean) · 70 public theorems · 14 definitions · 1,357 lines

This module develops the primal-dual SUDA (Symmetric Unified Decentralized Algorithm) framework over an arbitrary finite agent network `V` and real inner product space `E`, its gradient-tracking coordinate reformulation, exact two-step reductions and trajectory equivalences for standard decentralized optimization methods (ED, EXTRA, ATC-GT, Semi-ATC-GT, and Non-ATC-GT), and explicit $2 \times 2$ modal fiber similarity diagonalizations and operator-norm contraction bounds:

1. **SUDA step, gradient-tracking transform, and Kronecker linearity**: `Optimization.PrimalDual.sudaStep`, `Optimization.PrimalDual.sudaTrack`, continuous Kronecker linearity lemmas (`kronIdCLM_id`, `kronIdCLM_mul`, `kronIdCLM_sub`, `kronIdCLM_add`, `kronIdCLM_smul`), exact coordinate-transformed step identities (`sudaTrackStep_fst`, `sudaTrackStep_snd`), empirical mean preservation (`nodeMean_sudaStep_fst`), initialization (`sudaStep_init_fst`), and two-step primal recurrence (`sudaStep_twoStep_fst`).
2. **Realizations of standard decentralized schemes**: Laplacian positive semidefiniteness `one_sub_posSemidef_of_isDoublyStochastic_isSymm`, CFC square-root identity `cfc_sqrt_one_sub_sq`, the five-scheme classification `SudaScheme` with coefficient matrices `sudaMatA`, `sudaMatB`, `sudaMatC`, exact two-step reductions for ED, EXTRA, ATC-GT, Semi-ATC-GT, and Non-ATC-GT, and full trajectory equivalences with `(x_k, h_k)` gradient-tracking iterations.
3. **$2 \times 2$ modal error fiber and spectral contraction bounds**: `sudaFiber`, explicit characteristic polynomial `charpoly_sudaFiber`, similarity to `Matrix.realModalBlock` for ED/EXTRA with exact contraction `√λ < 1` and operator-norm bounds `‖O‖ ≤ √2`, `‖O⁻¹‖ ≤ √(2 / λ)`, upper-triangular similarity for GT on `0 ≤ λ ≤ ρ < 1` with contraction `≤ (1 + ρ) / 2 < 1` and explicit `O(1)` conditioning bounds, and general GT contraction on `-1 < λ < 1` with rate `≤ (1 + |λ|) / 2 < 1`.
4. **Nontrivial witnesses and sharpness counterexamples**: a positive `Fin 2` witness satisfying all PSD, doubly stochastic, and contraction properties, refutation of the two-step identity when `B = (1 - W) ^ 2` (`gt_squared_b_counterexample`), and modal non-contractibility of ED when `W` has a negative eigenvalue (`ed_non_psd_not_contraction`).

**Main declarations**

- **SUDA step & coordinate transform**: `Optimization.PrimalDual.kronIdCLM_id`, `Optimization.PrimalDual.kronIdCLM_mul`, `Optimization.PrimalDual.kronIdCLM_sub`, `Optimization.PrimalDual.kronIdCLM_add`, `Optimization.PrimalDual.kronIdCLM_smul`, `Optimization.PrimalDual.sudaStep`, `Optimization.PrimalDual.sudaTrack` (with `_def`, `@[simp]` `_apply`, `_fst`, `_snd`), `Optimization.PrimalDual.sudaTrackStep_fst`, `Optimization.PrimalDual.sudaTrackStep_snd`, `Optimization.PrimalDual.nodeMean_sudaStep_fst`, `Optimization.PrimalDual.nodeMean_sudaStep_fst_of_isDoublyStochastic`, `Optimization.PrimalDual.sudaStep_init_fst`, `Optimization.PrimalDual.sudaStep_twoStep_fst`.
- **Scheme realizations & GT equivalences**: `Optimization.PrimalDual.one_sub_posSemidef_of_isDoublyStochastic_isSymm`, `Optimization.PrimalDual.cfc_sqrt_one_sub_sq`, `Optimization.PrimalDual.SudaScheme`, `Optimization.PrimalDual.sudaMatA`, `Optimization.PrimalDual.sudaMatB`, `Optimization.PrimalDual.sudaMatC` (with `_def`, `_apply`, and per-constructor `@[simp]` lemmas), `Optimization.PrimalDual.ed_twoStep_fst`, `Optimization.PrimalDual.extra_twoStep_fst`, `Optimization.PrimalDual.atcGt_twoStep_fst`, `Optimization.PrimalDual.semiAtcGt_twoStep_fst`, `Optimization.PrimalDual.nonAtcGt_twoStep_fst`, `Optimization.PrimalDual.sudaTrajectory`, `Optimization.PrimalDual.atcGtIter`, `Optimization.PrimalDual.semiAtcGtIter`, `Optimization.PrimalDual.nonAtcGtIter` (with `_def`, `_apply`, and `@[simp]` `_zero`, `_succ`), `Optimization.PrimalDual.suda_atcGt_eq_atcGtIter`, `Optimization.PrimalDual.suda_semiAtcGt_eq_semiAtcGtIter`, `Optimization.PrimalDual.suda_nonAtcGt_eq_nonAtcGtIter`.
- **Modal error fiber & contraction bounds**: `Optimization.PrimalDual.sudaFiber`, `Optimization.PrimalDual.charpoly_sudaFiber`, `Optimization.PrimalDual.edTransform`, `Optimization.PrimalDual.isUnit_det_edTransform`, `Optimization.PrimalDual.ed_fiber_similarity`, `Optimization.PrimalDual.ed_fiber_contraction`, `Optimization.PrimalDual.l2_opNorm_edTransform_le`, `Optimization.PrimalDual.l2_opNorm_inv_edTransform_le`, `Optimization.PrimalDual.gtTransform`, `Optimization.PrimalDual.isUnit_det_gtTransform`, `Optimization.PrimalDual.gt_fiber_similarity`, `Optimization.PrimalDual.gt_fiber_contraction`, `Optimization.PrimalDual.l2_opNorm_gtTransform_le`, `Optimization.PrimalDual.l2_opNorm_inv_gtTransform_le`, `Optimization.PrimalDual.gtGeneralTransform`, `Optimization.PrimalDual.isUnit_det_gtGeneralTransform`, `Optimization.PrimalDual.gt_fiber_similarity_general`, `Optimization.PrimalDual.gt_fiber_contraction_general`, `Optimization.PrimalDual.l2_opNorm_gtGeneralTransform_le` (with `_def` and `@[simp]` `_apply`).
- **Witnesses & counterexamples**: `Optimization.PrimalDual.finTwo_suda_positive_witness`, `Optimization.PrimalDual.gt_squared_b_counterexample`, `Optimization.PrimalDual.ed_non_psd_not_contraction`, `Optimization.PrimalDual.ed_fiber_neg_one_third_not_contraction`.

**Sources**: [Shi, Ling, Wu & Yin 2015](https://doi.org/10.1137/14096668x), *EXTRA: An Exact First-Order Algorithm for Decentralized Consensus Optimization*; [Nedić, Olshevsky & Shi 2017](https://doi.org/10.1137/16m1084316), *Achieving Geometric Convergence for Distributed Optimization Over Time-Varying Graphs*; [Pu & Nedić 2020](https://doi.org/10.1007/s10107-020-01487-0), *Distributed stochastic gradient tracking methods*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*


### Constraint-Coupled Dual Decomposition, Supergradient Ascent, and Consensus

`PaperLib.Optimization.PrimalDual.DualDecomposition.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/DualDecomposition/Basic.lean) · 44 public theorems · 11 definitions · 948 lines

Flags: 2 formalization caveats

Foundational Lagrangian dual decomposition theory for constraint-coupled optimization over an arbitrary real inner product space `H`:

1. **Constraint-coupled Lagrangian, dual functions, and supergradients**: local block Lagrangians `PaperLib.Optimization.localLagrangian`, global coupled Lagrangians `PaperLib.Optimization.lagrangian`, primal coupled feasible sets `PaperLib.Optimization.coupledFeasibleSet`, local and global dual functions `PaperLib.Optimization.localDualFun` and `PaperLib.Optimization.dualFun`, and concave supergradients `PaperLib.Optimization.IsSupergradient` bridged to `TauCeti.subdifferential`.
2. **Separability, weak duality, concavity, and distributed supergradients**: boundedness-below inheritance, exact blockwise separability `PaperLib.Optimization.dualFun_eq_sum_localDualFun_sub`, weak duality (`PaperLib.Optimization.dualFun_le_sum_of_feasible`, `PaperLib.Optimization.dualFun_le_sInf_primal`), concavity of `dualFun` and convexity of `-dualFun`, and distributed supergradients from local block minimizers (`PaperLib.Optimization.isSupergradient_dualFun_of_isMinOn`).
3. **Supergradient ascent telescoping and diminishing step-size rate**: one-step update `PaperLib.Optimization.supergradientAscentStep`, recurrence `PaperLib.Optimization.supergradientAscentSeq`, square-root decay schedule `PaperLib.Optimization.sqrtDecayStep`, one-step distance inequality `PaperLib.Optimization.norm_supergradientAscentStep_sub_sq_le`, telescoping bound `PaperLib.Optimization.two_mul_sum_step_sub_dualFun_le`, harmonic logarithmic bound `PaperLib.Optimization.sum_inv_succ_le_one_add_log`, and best-iterate rate `PaperLib.Optimization.exists_lt_dual_gap_le_of_sqrtDecayStep`.
4. **Graph consensus and path-topology difference operator**: connected-graph consensus equivalence `PaperLib.Optimization.connected_consensus_iff_const`, path-difference operator `PaperLib.Optimization.pathConsensusDiff`, and bidiagonal block-matrix formulation `PaperLib.Optimization.pathConsensusBlock`, `PaperLib.Optimization.sum_pathConsensusBlock_mulVec_eq`, `PaperLib.Optimization.sum_pathConsensusBlock_mulVec_eq_zero_iff`.
5. **Sharpness and non-vacuity witnesses**: strict duality gap for a two-block nonconvex coupling program (`PaperLib.Optimization.exists_dualFun_strict_gap_fin_two`), unbounded-below dual without coercivity (`exists_dualFun_unbounded_below_witness`, proved as a `private` witness), and disconnected consensus failure (`PaperLib.Optimization.exists_disconnected_consensus_failure`).

**Main definitions**

- `PaperLib.Optimization.localLagrangian`, `PaperLib.Optimization.lagrangian`, `PaperLib.Optimization.coupledFeasibleSet`, `PaperLib.Optimization.localDualFun`, `PaperLib.Optimization.dualFun`, `PaperLib.Optimization.IsSupergradient`.
- `PaperLib.Optimization.supergradientAscentStep`, `PaperLib.Optimization.supergradientAscentSeq`, `PaperLib.Optimization.sqrtDecayStep`.
- `PaperLib.Optimization.pathConsensusDiff`, `PaperLib.Optimization.pathConsensusBlock`.

**Main results**

- `PaperLib.Optimization.lagrangian_eq_sum_add_inner_sub`, `PaperLib.Optimization.isSupergradient_iff_neg_mem_subdifferential`.
- `PaperLib.Optimization.bddBelow_lagrangian_of_forall_bddBelow`, `PaperLib.Optimization.dualFun_eq_sum_localDualFun_sub`, `PaperLib.Optimization.dualFun_le_sum_of_feasible`, `PaperLib.Optimization.dualFun_le_sInf_primal`, `PaperLib.Optimization.concaveOn_dualFun`, `PaperLib.Optimization.convexOn_neg_dualFun`, `PaperLib.Optimization.isMinOn_lagrangian_of_forall_isMinOn`, `PaperLib.Optimization.dualFun_eq_of_forall_isMinOn`, `PaperLib.Optimization.isSupergradient_dualFun_of_isMinOn`.
- `PaperLib.Optimization.norm_supergradientAscentStep_sub_sq_le`, `PaperLib.Optimization.two_mul_sum_step_sub_dualFun_le`, `PaperLib.Optimization.sum_inv_succ_le_one_add_log`, `PaperLib.Optimization.exists_lt_dual_gap_le_of_sqrtDecayStep`.
- `PaperLib.Optimization.connected_consensus_iff_const`, `PaperLib.Optimization.pathConsensusDiff_eq_zero_iff`, `PaperLib.Optimization.sum_pathConsensusBlock_mulVec_eq`, `PaperLib.Optimization.sum_pathConsensusBlock_mulVec_eq_zero_iff`.
- `PaperLib.Optimization.exists_dualFun_strict_gap_fin_two`, `PaperLib.Optimization.exists_disconnected_consensus_failure`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in PaperLib.Optimization.PrimalDual.DualDecomposition.Basic (Constraint-Coupled Dual Decomposition, Supergradient Ascent, and Consensus). (15 declarations; Carøe & Schultz 1999; Shi & Hong 2020; Giselsson, Doan, Keviczky et al. 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in PaperLib.Optimization.PrimalDual.DualDecomposition.Basic (Constraint-Coupled Dual Decomposition, Supergradient Ascent, and Consensus). (15 declarations; Carøe & Schultz 1999; Shi & Hong 2020; Giselsson, Doan, Keviczky et al. 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in PaperLib.Optimization.PrimalDual.DualDecomposition.Basic (Constraint-Coupled Dual Decomposition, Supergradient Ascent, and Consensus). (14 declarations; Carøe & Schultz 1999; Shi & Hong 2020; Giselsson, Doan, Keviczky et al. 2013)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Carøe & Schultz 1999](https://doi.org/10.1016/s0167-6377(98)00050-9), *Dual decomposition in stochastic integer programming*; [Giselsson, Doan, Keviczky et al. 2013](https://doi.org/10.1016/j.automatica.2013.01.009), *Accelerated gradient methods and dual decomposition in distributed model predictive control*; [Shi & Hong 2020](https://doi.org/10.1109/tsp.2020.3001906), *Penalty Dual Decomposition Method for Nonsmooth Nonconvex Optimization—Part I: Algorithms and Convergence Analysis*


### Concave Cutting-Plane Bundle Models and Quasi-Newton Dual Ascent

`PaperLib.Optimization.PrimalDual.DualDecomposition.BundleDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/DualDecomposition/BundleDual.lean) · 40 public theorems · 7 definitions · 895 lines

Cutting-plane bundle models, smooth quadratic epigraph reformulations, hereditary negative definiteness of concave BFGS updates, bundle-cut quadratic surrogates, and QNDA subproblem attainment for constraint-coupled Lagrangian dual optimization:

1. **Concave cutting-plane models and linearization error**: `PaperLib.Optimization.concaveCuttingModel` over an arbitrary real inner-product space `H`, global over-approximation `PaperLib.Optimization.le_concaveCuttingModel`, exactness at bundle points `PaperLib.Optimization.concaveCuttingModel_self_eq`, concavity `PaperLib.Optimization.concaveOn_concaveCuttingModel`, continuity `PaperLib.Optimization.continuous_concaveCuttingModel`, linearization error `PaperLib.Optimization.linearizationError`, shifted cutting-plane identity `PaperLib.Optimization.concaveCuttingModel_eq_sub_linearizationError`, smooth epigraph equivalence `PaperLib.Optimization.isNonsmoothBTMOpt_iff_isSmoothBTMOpt`, and finite-dimensional attainment `PaperLib.Optimization.exists_isNonsmoothBTMOpt`.
2. **Negative-definite BFGS updates**: coordinate-space supergradients `PaperLib.Optimization.IsDotSupergradient` bridged to `PaperLib.Optimization.IsSupergradient` on `EuclideanSpace ℝ ι` (`PaperLib.Optimization.isDotSupergradient_iff_isSupergradient`), BFGS sign reflection `PaperLib.Optimization.bfgsUpdate_neg_eq_neg_bfgsUpdate`, negative definiteness of `-I` (`PaperLib.Optimization.isNegDef_neg_one`), hereditary negative definiteness `PaperLib.Optimization.isNegDef_bfgsUpdate`, secant equation `PaperLib.Optimization.bfgsUpdate_neg_mulVec`, and concave supergradient curvature `PaperLib.Optimization.dotProduct_sub_le_zero_of_isDotSupergradient`.
3. **Bundle-cut quadratic surrogates and QNDA attainment**: `PaperLib.Optimization.quadDualSurrogate`, anchor gradient `PaperLib.Optimization.hasGradientAt_quadDualSurrogate`, strict concavity for negative definite matrices `PaperLib.Optimization.strictConcaveOn_quadDualSurrogate_of_negDef`, bundle-cut set `PaperLib.Optimization.bundleCutSet`, anchor feasibility `PaperLib.Optimization.mem_bundleCutSet_self`, cutting-plane domination `PaperLib.Optimization.quadDualSurrogate_le_concaveCuttingModel_of_mem_bundleCutSet`, closedness `PaperLib.Optimization.isClosed_bundleCutSet`, trust-region compactness `PaperLib.Optimization.isCompact_bundleCutSet_inter_ball`, and global QNDA attainment `PaperLib.Optimization.exists_isMaxOn_qndaSubproblem`.
4. **Sharpness witnesses**: nonconvexity of a bundle-cut feasible set in `Fin 1 → ℝ` (`PaperLib.Optimization.exists_bundleCutSet_nonconvex_fin_one`) and failure of hereditary negative definiteness under zero curvature in `Fin 2 → ℝ` (`PaperLib.Optimization.not_isNegDef_bfgsUpdate_zero_curv_fin_two`).

**Main definitions**

- `PaperLib.Optimization.concaveCuttingModel`, `PaperLib.Optimization.linearizationError`, `PaperLib.Optimization.IsNonsmoothBTMOpt`, `PaperLib.Optimization.IsSmoothBTMOpt`.
- `PaperLib.Optimization.IsDotSupergradient`.
- `PaperLib.Optimization.quadDualSurrogate`, `PaperLib.Optimization.bundleCutSet`.

**Main results**

- `PaperLib.Optimization.le_concaveCuttingModel`, `PaperLib.Optimization.concaveCuttingModel_self_eq`, `PaperLib.Optimization.concaveOn_concaveCuttingModel`, `PaperLib.Optimization.continuous_concaveCuttingModel`, `PaperLib.Optimization.linearizationError_self`, `PaperLib.Optimization.linearizationError_nonpos_of_isSupergradient`, `PaperLib.Optimization.concaveCuttingModel_eq_sub_linearizationError`, `PaperLib.Optimization.isNonsmoothBTMOpt_iff_isSmoothBTMOpt`, `PaperLib.Optimization.exists_isNonsmoothBTMOpt`.
- `PaperLib.Optimization.isDotSupergradient_iff_isSupergradient`, `PaperLib.Optimization.bfgsUpdate_neg_eq_neg_bfgsUpdate`, `PaperLib.Optimization.isNegDef_neg_one`, `PaperLib.Optimization.isNegDef_bfgsUpdate`, `PaperLib.Optimization.bfgsUpdate_neg_mulVec`, `PaperLib.Optimization.dotProduct_sub_le_zero_of_isDotSupergradient`.
- `PaperLib.Optimization.quadDualSurrogate_self`, `PaperLib.Optimization.hasGradientAt_quadDualSurrogate_at`, `PaperLib.Optimization.hasGradientAt_quadDualSurrogate`, `PaperLib.Optimization.strictConcaveOn_quadDualSurrogate_of_negDef`, `PaperLib.Optimization.mem_bundleCutSet_self`, `PaperLib.Optimization.quadDualSurrogate_le_concaveCuttingModel_of_mem_bundleCutSet`, `PaperLib.Optimization.isClosed_bundleCutSet`, `PaperLib.Optimization.isCompact_bundleCutSet_inter_ball`, `PaperLib.Optimization.exists_isMaxOn_qndaSubproblem`.
- `PaperLib.Optimization.exists_bundleCutSet_nonconvex_fin_one`, `PaperLib.Optimization.not_isNegDef_bfgsUpdate_zero_curv_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in PaperLib.Optimization.PrimalDual.DualDecomposition.BundleDual (Concave Cutting-Plane Bundle Models and Quasi-Newton Dual Ascent). (15 declarations; Carøe & Schultz 1999; Shi & Hong 2020; Giselsson, Doan, Keviczky et al. 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in PaperLib.Optimization.PrimalDual.DualDecomposition.BundleDual (Concave Cutting-Plane Bundle Models and Quasi-Newton Dual Ascent). (15 declarations; Carøe & Schultz 1999; Shi & Hong 2020; Giselsson, Doan, Keviczky et al. 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in PaperLib.Optimization.PrimalDual.DualDecomposition.BundleDual (Concave Cutting-Plane Bundle Models and Quasi-Newton Dual Ascent). (10 declarations; Carøe & Schultz 1999; Shi & Hong 2020; Giselsson, Doan, Keviczky et al. 2013)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Carøe & Schultz 1999](https://doi.org/10.1016/s0167-6377(98)00050-9), *Dual decomposition in stochastic integer programming*; [Giselsson, Doan, Keviczky et al. 2013](https://doi.org/10.1016/j.automatica.2013.01.009), *Accelerated gradient methods and dual decomposition in distributed model predictive control*; [Shi & Hong 2020](https://doi.org/10.1109/tsp.2020.3001906), *Penalty Dual Decomposition Method for Nonsmooth Nonconvex Optimization—Part I: Algorithms and Convergence Analysis*


### Consensus Lagrangian Weak Duality and Balanced Dual Multiplier Invariance

`PaperLib.Optimization.PrimalDual.DualDecomposition.ConsensusLagrangian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/DualDecomposition/ConsensusLagrangian.lean) · 42 public theorems · 9 definitions · 581 lines

Flags: 1 formalization caveat

Foundational consensus-constrained dual decomposition theory for multi-block optimization over a finite index type `Ω` and real inner product space `H`:

1. **Balanced dual multipliers and consensus feasibility**: the zero-sum dual subspace predicate `PaperLib.Optimization.IsBalancedDual` (`∑ ω, lam ω = 0`) and consensus-coupled feasible set `PaperLib.Optimization.consensusFeasibleSet`.
2. **Consensus Lagrangian and weak duality**: `PaperLib.Optimization.consensusLagrangian`, collapse on consensus tuples (`PaperLib.Optimization.consensusLagrangian_eq_sum_of_consensus`), local subproblem duals (`PaperLib.Optimization.consensusSubproblemDual`, `PaperLib.Optimization.consensusSubproblemDualEReal`), global dual lower bounds (`PaperLib.Optimization.consensusDualLB`, `PaperLib.Optimization.consensusDualLBEReal`), and weak duality in both real (`PaperLib.Optimization.consensusDualLB_le_sum_of_feasible`, `PaperLib.Optimization.consensusDualLB_le_sInf_primal`) and unconditional extended-real form.
3. **Mean-centered dual update invariance**: mean-centered update `PaperLib.Optimization.centeredDualStep`, sequence `PaperLib.Optimization.centeredDualSeq`, and inductive preservation of dual balance (`PaperLib.Optimization.isBalancedDual_centeredDualStep`, `PaperLib.Optimization.isBalancedDual_seq`) via `TauCeti.finiteMean` and `TauCeti.sum_sub_finiteMean`.
4. **Sharpness and non-vacuity witnesses**: binary-choice `Fin 2` consensus gap/closure witness (`PaperLib.Optimization.exists_consensusDualLB_gap_and_zero_gap_fin_two`) and unbalanced counterexample (`PaperLib.Optimization.exists_consensusDualLB_gt_primal_of_not_isBalancedDual`).

**Main definitions**

- `PaperLib.Optimization.IsBalancedDual`, `PaperLib.Optimization.consensusFeasibleSet`.
- `PaperLib.Optimization.consensusLagrangian`, `PaperLib.Optimization.consensusSubproblemDual`, `PaperLib.Optimization.consensusSubproblemDualEReal`, `PaperLib.Optimization.consensusDualLB`, `PaperLib.Optimization.consensusDualLBEReal`.
- `PaperLib.Optimization.centeredDualStep`, `PaperLib.Optimization.centeredDualSeq`.

**Main results**

- `PaperLib.Optimization.isBalancedDual_zero`, `PaperLib.Optimization.isBalancedDual_neg`, `PaperLib.Optimization.isBalancedDual_add`, `PaperLib.Optimization.isBalancedDual_sub`, `PaperLib.Optimization.isBalancedDual_smul`.
- `PaperLib.Optimization.consensusLagrangian_zero_lam`, `PaperLib.Optimization.consensusLagrangian_eq_sum_of_consensus`, `PaperLib.Optimization.consensusDualLB_le_sum_of_feasible`, `PaperLib.Optimization.consensusDualLB_le_sInf_primal`, `PaperLib.Optimization.consensusDualLBEReal_le_sum_of_feasible`, `PaperLib.Optimization.consensusDualLBEReal_le_iInf_primal`.
- `PaperLib.Optimization.isBalancedDual_centeredDualStep`, `PaperLib.Optimization.isBalancedDual_seq`, `PaperLib.Optimization.isBalancedDual_centeredDualSeq`, `PaperLib.Optimization.isBalancedDual_centeredDualSeq_zero`.
- `PaperLib.Optimization.exists_consensusDualLB_gap_and_zero_gap_fin_two`, `PaperLib.Optimization.exists_consensusDualLB_gt_primal_of_not_isBalancedDual`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in PrimalDual.DualDecomposition.ConsensusLagrangian (Consensus Lagrangian Weak Duality and Balanced Dual Multiplier Invariance). (15 declarations; Carøe & Schultz 1999; Shi & Hong 2020; Giselsson, Doan, Keviczky et al. 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in PrimalDual.DualDecomposition.ConsensusLagrangian (Consensus Lagrangian Weak Duality and Balanced Dual Multiplier Invariance). (15 declarations; Carøe & Schultz 1999; Shi & Hong 2020; Giselsson, Doan, Keviczky et al. 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in PrimalDual.DualDecomposition.ConsensusLagrangian (Consensus Lagrangian Weak Duality and Balanced Dual Multiplier Invariance). (12 declarations; Carøe & Schultz 1999; Shi & Hong 2020; Giselsson, Doan, Keviczky et al. 2013)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Carøe & Schultz 1999](https://doi.org/10.1016/s0167-6377(98)00050-9), *Dual decomposition in stochastic integer programming*; [Giselsson, Doan, Keviczky et al. 2013](https://doi.org/10.1016/j.automatica.2013.01.009), *Accelerated gradient methods and dual decomposition in distributed model predictive control*; [Shi & Hong 2020](https://doi.org/10.1109/tsp.2020.3001906), *Penalty Dual Decomposition Method for Nonsmooth Nonconvex Optimization—Part I: Algorithms and Convergence Analysis*


### Schrödinger Potential Duality, Sinkhorn Dual Ascent, and Zero-Temperature Limits

`PaperLib.Optimization.PrimalDual.EntropicMatrixInterop.SchrodingerPotentialDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/EntropicMatrixInterop/SchrodingerPotentialDuality.lean) · 28 public theorems · 0 definitions · 1,236 lines

This module bridges the entropically regularised finite optimal transport API of `TauCeti.Data.Matrix.EntropicTransport` with the relative-entropy duality and Sinkhorn–Knopp scaling theory of `TauCeti.Data.Matrix.Scaling.Basic`, `TauCeti.Data.Matrix.Sinkhorn.Basic`, `TauCeti.Data.Matrix.Sinkhorn.Log`, and `TauCeti.Data.Matrix.Sinkhorn.Rate`.

**Main results**

- All public declarations live in `namespace PaperLib.Optimization.PrimalDual`.
- ### Objective decompositions, Pythagorean identity, and strict convexity
- `entropicObjective_eq_mul_relEntropy_gibbs`: reformulation via the bare Gibbs kernel `exp (-C i j / ε)` up to `-ε * (∑ i, a i * log (a i) + ∑ j, b j * log (b j))`.
- `entropicObjective_pythagorean`: Bregman / Csiszár Pythagorean identity at an optimal coupling.
- `entropicObjective_strictConvexOn`: strict convexity on `transportPolytope a b` for `0 < ε`.
- ### Gibbs diagonal scaling and Schrödinger potential characterizations
- `isMinOn_entropicTransportObjective_iff_isDiagonalScaling_gibbs`
- `isMinOn_entropicTransportObjective_iff_isDiagonalScaling_refGibbs`
- `isMinOn_entropicTransportObjective_iff_eq_exp_schrodinger`
- `existsUnique_entropicOptimalCoupling`
- `exists_entropicOptimalCoupling_gibbs_scaling`
- ### Strong duality via `Matrix.relEntropyDual`
- `mul_relEntropyDual_le_entropicTransportValue`
- `isGreatest_relEntropyDual_entropicTransportValue`
- `entropicTransportValue_eq_relEntropyDual`
- `exists_schrodingerPotentials_relEntropyDual_eq`
- `entropicTransportValue_eq_relEntropyDual_gibbs`
- ### Exact block coordinate maximization and monotone dual ascent of Sinkhorn updates
- `isMaxOn_relEntropyDual_rowUpdate` and `isMaxOn_relEntropyDual_colUpdate`
- `relEntropyDual_rowUpdate_ge` and `relEntropyDual_colUpdate_ge`
- `relEntropyDual_sinkhornStep_ge` and `relEntropyDual_logSinkhornStep_ge`
- `monotone_relEntropyDual_sinkhornStep_iterate`
- `tendsto_relEntropyDual_sinkhornStep_iterate_entropicTransportValue`
- ### Quantitative zero-temperature `ε log(m n)` sandwich, convergence, and sharpness
- `relEntropy_vecMulVec_le_min_log`
- `entropicTransport_zeroTemp_gap_bound_general_mass`
- `entropicTransport_zeroTemp_gap_bound_min` and `entropicTransport_zeroTemp_gap_bound`
- `entropicOptimalCoupling_cost_sub_unregularized_le`
- `tendsto_entropicTransportValue_nhdsGT_zero`
- `not_entropicTransport_zeroTemp_lower_of_neg_eps`

**Sources**: [Sinkhorn & Knopp 1967](https://doi.org/10.2140/pjm.1967.21.343), *Concerning nonnegative matrices and doubly stochastic matrices*; [Carlier, Duval, Peyré & Schmitzer 2017](https://doi.org/10.1137/15m1050264), *Convergence of Entropic Schemes for Optimal Transport and Gradient Flows*; [Nutz & Wiesel 2021](https://doi.org/10.1007/s00440-021-01096-8), *Entropic optimal transport: convergence of potentials*; [Peyré & Cuturi 2019](https://doi.org/10.1561/9781680835519), *Computational Optimal Transport*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*


### Separable Finite-Feasible Lagrangian Relaxation and Duality

`PaperLib.Optimization.PrimalDual.LagrangianRelaxation.DualDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/LagrangianRelaxation/DualDuality.lean) · 56 public theorems · 12 definitions · 1,027 lines

This module develops the structural duality theory of separable Lagrangian relaxation for a finite family of subsystems indexed by `ι`, with finite subsystem feasible sets `P.feasible i` (`Finset (X i)`) and additive coupling maps `P.coupling i : X i → E` into a real inner product space `E`.

**Main definitions**

- `PaperLib.Optimization.SeparableProgram`: separable finite-feasible optimization program with subsystem objectives `obj`, coupling maps `coupling`, target `rhs`, and finite feasible sets `feasible`.
- `PaperLib.Optimization.SeparableProgram.feasibleProd`: product subsystem feasible set `∏ i, P.feasible i`.
- `PaperLib.Optimization.SeparableProgram.primalObj`: joint primal objective `∑ i, P.obj i (x i)`.
- `PaperLib.Optimization.SeparableProgram.couplingResidual`: additive coupling residual `(∑ i, P.coupling i (x i)) - P.rhs`.
- `PaperLib.Optimization.SeparableProgram.IsPrimalFeasible`: primal feasibility predicate (`x ∈ P.feasibleProd ∧ P.couplingResidual x = 0`).
- `PaperLib.Optimization.SeparableProgram.subLagrangian`, `PaperLib.Optimization.SeparableProgram.lagrangian`: subsystem and global Lagrangians.
- `PaperLib.Optimization.SeparableProgram.subDualFun`, `PaperLib.Optimization.SeparableProgram.dualFun`: subsystem and global Lagrangian dual functions.
- `PaperLib.Optimization.SeparableProgram.IsRelaxedMin`, `PaperLib.Optimization.SeparableProgram.IsDualOptimal`: relaxed minimizer and dual optimality predicates.
- `PaperLib.Optimization.dualityGapWitnessProgram`: concrete two-subsystem finite separable integer program over `EuclideanSpace ℝ (Fin 1)`.

**Main results**

- **Separable decomposition, attainment, and weak duality**: `PaperLib.Optimization.SeparableProgram.lagrangian_eq_neg_inner_add_sum_subLagrangian`, `PaperLib.Optimization.SeparableProgram.lagrangian_sub_lagrangian`, `PaperLib.Optimization.SeparableProgram.lagrangian_eq_primalObj_of_residual_zero`, `PaperLib.Optimization.SeparableProgram.exists_mem_feasible_subLagrangian_eq_subDualFun`, `PaperLib.Optimization.SeparableProgram.exists_mem_feasibleProd_lagrangian_eq_dualFun`, `PaperLib.Optimization.SeparableProgram.dualFun_eq_neg_inner_add_sum_subDualFun`, `PaperLib.Optimization.SeparableProgram.isRelaxedMin_iff_forall_subMin`, `PaperLib.Optimization.SeparableProgram.dualFun_le_primalObj`, `PaperLib.Optimization.SeparableProgram.isDualOptimal_and_primalMin_of_dualFun_eq_primalObj`.
- **Concavity and global Lipschitz continuity**: `PaperLib.Optimization.SeparableProgram.concaveOn_dualFun`, `PaperLib.Optimization.SeparableProgram.convexOn_neg_dualFun`, `PaperLib.Optimization.SeparableProgram.abs_dualFun_sub_le`, `PaperLib.Optimization.SeparableProgram.lipschitzWith_dualFun`, `PaperLib.Optimization.SeparableProgram.continuous_dualFun`.
- **Supergradients, surrogate support, and nonzero residuals**: `PaperLib.Optimization.SeparableProgram.dualFun_sub_lagrangian_le_inner`, `PaperLib.Optimization.SeparableProgram.dualFun_sub_le_inner_of_isRelaxedMin`, `PaperLib.Optimization.SeparableProgram.neg_couplingResidual_mem_subdifferential_neg_dualFun`, `PaperLib.Optimization.SeparableProgram.isDualOptimal_of_isRelaxedMin_of_residual_zero`, `PaperLib.Optimization.SeparableProgram.couplingResidual_ne_zero_of_lagrangian_lt_dualFun`.
- **Nonnegative slack-variable reformulation**: `PaperLib.Optimization.forall_le_iff_exists_nonneg_add_eq`, `PaperLib.Optimization.bddBelow_inner_nonneg_iff`, `PaperLib.Optimization.bddBelow_slackLagrangian_iff`, `PaperLib.Optimization.sInf_slackLagrangian_eq_dualFun`, `PaperLib.Optimization.SeparableProgram.dualFun_le_primalObj_of_le`.
- **Duality-gap and nondifferentiability witness**: `PaperLib.Optimization.dualityGapWitnessProgram_feasible_nonempty`, `PaperLib.Optimization.dualityGapWitnessProgram_isPrimalFeasible_iff`, `PaperLib.Optimization.dualityGapWitnessProgram_primalMin`, `PaperLib.Optimization.dualityGapWitnessProgram_dualFun_eq`, `PaperLib.Optimization.dualityGapWitnessProgram_dualFun_cases`, `PaperLib.Optimization.dualityGapWitnessProgram_unique_dualOptimal`, `PaperLib.Optimization.dualityGapWitnessProgram_strict_gap`, `PaperLib.Optimization.dualityGapWitnessProgram_not_differentiableAt`, `PaperLib.Optimization.dualityGapWitnessProgram_subdifferential_eq`.

**Sources**: [Bazaraa, Sherali & Shetty 2005](https://doi.org/10.1002/0471787779), *Nonlinear Programming*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Geoffrion 1974](https://doi.org/10.1007/bfb0120690), *Lagrangean relaxation for integer programming*; [Fisher 1981](https://doi.org/10.1287/mnsc.27.1.1), *The Lagrangian Relaxation Method for Solving Integer Programming Problems*; [Everett 1963](https://doi.org/10.1287/opre.11.3.399), *Generalized Lagrange Multiplier Method for Solving Problems of Optimum Allocation of Resources*


### `s^ν`-Weighted Ergodic Primal Recovery for Lagrangian Dual Subgradient Methods

`PaperLib.Optimization.PrimalDual.LagrangianRelaxation.ErgodicPrimalRecovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/LagrangianRelaxation/ErgodicPrimalRecovery.lean) · 38 public theorems · 6 definitions · 990 lines

Convergence theory for `s^ν`-weighted ergodic primal recovery (`ν > 0`) under projected dual subgradient iterates `ε₀ / (t + 1)` (`ε₀ > 0`) for concave maximization on compact convex `X` subject to `g j x ≤ 0` (`j : κ`).

**Main definitions**

- `PaperLib.Optimization.powerWeightSum`: 1-based cumulative weight sum `∑_{s = 1}^t s^ν`.
- `PaperLib.Optimization.powerErgodicAvg`: `s^ν`-weighted ergodic average of a primal sequence.
- `PaperLib.Optimization.dualDistSq`: squared Euclidean distance `∑ j, (u j - v j) ^ 2` on `κ → ℝ`.
- `PaperLib.Optimization.lagrangianMax`: Lagrangian dual objective `sup_{x ∈ X} (f x - ∑ j, μ j * g j x)`.
- `PaperLib.Optimization.IsDualSubgradTraj`: 1-based projected dual subgradient trajectory with harmonic step sizes `ε₀ / (t + 1)`.
- `PaperLib.Optimization.primalOptSet`: constrained primal optimal solution set.

**Main results**

- **Power weight sums and ergodic averages**: `PaperLib.Optimization.powerWeightSum_def`, `PaperLib.Optimization.powerWeightSum_zero`, `PaperLib.Optimization.powerWeightSum_one`, `PaperLib.Optimization.powerWeightSum_succ`, `PaperLib.Optimization.powerWeightSum_nonneg`, `PaperLib.Optimization.powerWeightSum_pos`, `PaperLib.Optimization.powerWeightSum_ge_of_nonneg`, `PaperLib.Optimization.powerWeightSum_le_of_nonneg`, `PaperLib.Optimization.powerErgodicAvg_def`, `PaperLib.Optimization.powerErgodicAvg_zero`, `PaperLib.Optimization.powerErgodicAvg_one`, `PaperLib.Optimization.powerErgodicAvg_of_pos`, `PaperLib.Optimization.powerErgodicAvg_eq_sum_div`, `PaperLib.Optimization.powerErgodicAvg_succ`, `PaperLib.Optimization.powerErgodicAvg_mem`.
- **Dual metric, Lagrangian dual API, and trajectory properties**: `PaperLib.Optimization.dualDistSq_def`, `PaperLib.Optimization.dualDistSq_self`, `PaperLib.Optimization.dualDistSq_comm`, `PaperLib.Optimization.dualDistSq_nonneg`, `PaperLib.Optimization.dualDistSq_eq_zero_iff`, `PaperLib.Optimization.sq_sub_le_dualDistSq`, `PaperLib.Optimization.dualDistSq_eq_norm_sq`, `PaperLib.Optimization.lagrangianMax_def`, `PaperLib.Optimization.le_lagrangianMax`, `PaperLib.Optimization.lagrangianMax_eq_of_isMaxOn`, `PaperLib.Optimization.continuous_lagrangianMax`, `PaperLib.Optimization.isDualSubgradTraj_def`, `PaperLib.Optimization.isDualSubgradTraj_iff`, `PaperLib.Optimization.IsDualSubgradTraj.mem`, `PaperLib.Optimization.IsDualSubgradTraj.isMaxOn`, `PaperLib.Optimization.IsDualSubgradTraj.dual_nonneg`, `PaperLib.Optimization.IsDualSubgradTraj.dual_succ`, `PaperLib.Optimization.primalOptSet_def`, `PaperLib.Optimization.mem_primalOptSet_iff`.
- **Dual convergence and ergodic primal recovery**: `PaperLib.Optimization.tendsto_dual_of_isDualSubgradTraj`, `PaperLib.Optimization.tendsto_powerErgodicAvg_feas_and_obj`, `PaperLib.Optimization.tendsto_comp_powerErgodicAvg_of_eqOn`, `PaperLib.Optimization.tendsto_powerErgodicAvg_of_unique_opt`.

**Sources**: [Bazaraa, Sherali & Shetty 2005](https://doi.org/10.1002/0471787779), *Nonlinear Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Larsson, Patriksson & Strömberg 1999](https://doi.org/10.1007/s101070050090), *Ergodic, primal convergence in dual subgradient schemes for convex programming*; [Nedić & Ozdaglar 2009](https://doi.org/10.1137/070708111), *Approximate Primal Solutions and Rate Analysis for Dual Subgradient Methods*; [Polyak 1969](https://doi.org/10.1016/0041-5553(69)90061-5), *Minimization of unsmooth functionals*


### Everett's Generalized Lagrange Multiplier Theorem

`PaperLib.Optimization.PrimalDual.LagrangianRelaxation.EverettMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/LagrangianRelaxation/EverettMultiplier.lean) · 25 public theorems · 1 definitions · 361 lines

This module develops Everett's generalized Lagrange multiplier theory for unconstrained penalized minimization of a real-valued objective `c : α → ℝ` against a scalar resource or constraint penalty `p : α → ℝ` over an arbitrary decision space `α : Type*`, without requiring convexity, differentiability, or topological structure on `α`.

**Main definitions**

- `PaperLib.Optimization.IsLagrangianMinimizer`: global Lagrangian minimizer predicate `∀ y : α, c x + μ * p x ≤ c y + μ * p y`, together with its API lemmas `PaperLib.Optimization.isLagrangianMinimizer_def`, `PaperLib.Optimization.IsLagrangianMinimizer.le`, `PaperLib.Optimization.isLagrangianMinimizer_zero_iff`, `PaperLib.Optimization.isLagrangianMinimizer_congr`, `PaperLib.Optimization.isLagrangianMinimizer_add_const`, and `PaperLib.Optimization.isLagrangianMinimizer_smul_pos`.

**Main results**

- **Sandwiched inequality and monotonicity**: `PaperLib.Optimization.everett_sandwiched_inequality`, `PaperLib.Optimization.everett_penalty_monotone`, `PaperLib.Optimization.everett_penalty_antitone_of_lt`, `PaperLib.Optimization.everett_penalty_gt_imp_le`, `PaperLib.Optimization.everett_penalty_lt_imp_ge`, `PaperLib.Optimization.everett_cost_monotone_of_penalty_le`.
- **Weak duality and constrained optimality**: `PaperLib.Optimization.everett_weak_duality_eq`, `PaperLib.Optimization.everett_weak_duality_le`, `PaperLib.Optimization.everett_constrained_optimal_of_eq`, `PaperLib.Optimization.everett_constrained_optimal_of_le`, `PaperLib.Optimization.everett_constrained_optimal_of_ge`, `PaperLib.Optimization.everett_penalty_le_of_eq_zero_feasible`, `PaperLib.Optimization.everett_cost_le_of_eq_zero_feasible`.
- **Quadratic witness and hypothesis sharpness**: `PaperLib.Optimization.quadWitness_isLagrangianMinimizer`, `PaperLib.Optimization.quadWitness_unique_minimizer`, `PaperLib.Optimization.quadWitness_constrained_optimal`, `PaperLib.Optimization.quadWitness_ineq_constrained_optimal`, `PaperLib.Optimization.quadWitness_complementary_slackness_sharp`, `PaperLib.Optimization.quadWitness_multiplier_sign_sharp`.

**Sources**: [Bazaraa, Sherali & Shetty 2005](https://doi.org/10.1002/0471787779), *Nonlinear Programming*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Everett 1963](https://doi.org/10.1287/opre.11.3.399), *Generalized Lagrange Multiplier Method for Solving Problems of Optimum Allocation of Resources*; [Geoffrion 1974](https://doi.org/10.1007/bfb0120690), *Lagrangean relaxation for integer programming*; [Fisher 1981](https://doi.org/10.1287/mnsc.27.1.1), *The Lagrangian Relaxation Method for Solving Integer Programming Problems*


### Geoffrion's Lagrangian Relaxation Duality Theorem

`PaperLib.Optimization.PrimalDual.LagrangianRelaxation.GeoffrionDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/LagrangianRelaxation/GeoffrionDuality.lean) · 25 public theorems · 4 definitions · 926 lines

Formalization of A. M. Geoffrion's Lagrangian relaxation duality theorem in finite-dimensional real coordinate spaces `n → ℝ` under standard Lean axioms. For coupling inequalities `A *ᵥ x ≤ b`, objective `c ⬝ᵥ x`, and a general nonconvex set `X : Set (n → ℝ)`, dualizing `A *ᵥ x ≤ b` yields `PaperLib.Optimization.lagrangianDualFun A b c X lam` and its supremum `PaperLib.Optimization.lagrangianDualOptVal A b c X` over `0 ≤ lam`, equated to `PaperLib.Optimization.convexifiedPrimalOptVal A b c X` over `PaperLib.Optimization.convexifiedPrimalSet A b X`:

1. **Convex-hull invariance & weak duality**: attainment on compact `X`, invariance under `convexHull ℝ X`, weak duality, and compactness/attainment of `convexifiedPrimalSet A b X`.
2. **Compact zero duality gap & Slater attainment**: strict hyperplane separation proves `lagrangianDualOptVal A b c X = convexifiedPrimalOptVal A b c X` without Slater's condition; Uzawa–Slater saddle-point theory gives dual attainment under strict feasibility.
3. **Polyhedral convex hull & unconditional MILP attainment**: bounded finite unions of real polyhedra—including bounded mixed-integer polyhedra—have polyhedral convex hulls, yielding attained strong duality via affine Farkas duality without Slater's condition.
4. **Supporting hyperplanes & `Fin 2` witnesses**: Lagrangian cuts support `convexHull ℝ X` at `X`, and explicit `Fin 2` witnesses show strict MILP improvement over LP relaxation and compact non-attainment without Slater's condition.

**Main definitions**

- `PaperLib.Optimization.lagrangianDualFun`: Lagrangian dual function `lam ↦ sInf ((fun x ↦ c ⬝ᵥ x + lam ⬝ᵥ (A *ᵥ x - b)) '' X)`.
- `PaperLib.Optimization.convexifiedPrimalSet`: convexified primal feasible set `{x ∈ convexHull ℝ X | A *ᵥ x ≤ b}`.
- `PaperLib.Optimization.convexifiedPrimalOptVal`: convexified primal optimal value `sInf ((c ⬝ᵥ ·) '' convexifiedPrimalSet A b X)`.
- `PaperLib.Optimization.lagrangianDualOptVal`: Lagrangian dual optimal value `sSup (lagrangianDualFun A b c X '' {lam : m → ℝ | 0 ≤ lam})`.

**Main results**

- **Core API**: `PaperLib.Optimization.lagrangianDualFun_def`, `PaperLib.Optimization.lagrangianDualFun_apply`, `PaperLib.Optimization.convexifiedPrimalSet_def`, `PaperLib.Optimization.mem_convexifiedPrimalSet_iff`, `PaperLib.Optimization.convexifiedPrimalOptVal_def`, `PaperLib.Optimization.convexifiedPrimalOptVal_apply`, `PaperLib.Optimization.lagrangianDualOptVal_def`, `PaperLib.Optimization.lagrangianDualOptVal_apply`.
- **Convex-hull invariance & weak duality**: `PaperLib.Optimization.exists_isMinOn_lagrangian_of_isCompact`, `PaperLib.Optimization.lagrangianDualFun_le_of_mem_convexHull`, `PaperLib.Optimization.lagrangianDualFun_eq_convexHull`, `PaperLib.Optimization.lagrangianDualFun_le_of_mem_convexifiedPrimalSet`, `PaperLib.Optimization.lagrangianDualFun_le_convexifiedPrimalOptVal`, `PaperLib.Optimization.lagrangianDualOptVal_le_convexifiedPrimalOptVal`, `PaperLib.Optimization.isCompact_convexifiedPrimalSet`, `PaperLib.Optimization.exists_isMinOn_convexifiedPrimalSet`.
- **Strong duality & Slater attainment**: `PaperLib.Optimization.geoffrion_lagrangian_duality_compact`, `PaperLib.Optimization.geoffrion_dual_attainment_of_slater`.
- **Polyhedral convex hull & MILP attainment** (`PaperLib.Optimization.*`): `exists_halfspacePolyhedron_convexHull_of_isFiniteUnionPolyhedra_of_isBounded`, `isFiniteUnionPolyhedra_halfspacePolyhedron_inter_mixedIntPoints_of_isBounded`, `geoffrion_lagrangian_duality_polyhedral`, `geoffrion_lagrangian_duality_milp`.
- **Supporting hyperplanes & `Fin 2` witnesses**: `PaperLib.Optimization.lagrangianCut_supporting_hyperplane`, `PaperLib.Optimization.exists_geoffrion_milp_witness_fin2`, `PaperLib.Optimization.exists_geoffrion_compact_nonattainment_witness_fin2`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Geoffrion 1974](https://doi.org/10.1007/bfb0120690), *Lagrangean relaxation for integer programming*; [Fisher 1981](https://doi.org/10.1287/mnsc.27.1.1), *The Lagrangian Relaxation Method for Solving Integer Programming Problems*


### Lagrangian Dual Subgradient, Surrogate Polyak Steps, and Feasibility-Refutation Level Bounds

`PaperLib.Optimization.PrimalDual.LagrangianRelaxation.SubgradientPolyak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/LagrangianRelaxation/SubgradientPolyak.lean) · 43 public theorems · 5 definitions · 993 lines

Subgradient-ascent and surrogate-subgradient distance-contraction theory for Lagrangian dual maximization on real inner product spaces. Building directly on the real inner-product displacement identity `TauCeti.norm_sub_smul_sub_sq` from `PaperLib.Optimization.FirstOrder.PolyakStepsize`, this module develops:

1. Exact equivalences between one-step Euclidean ball contraction/expansion, linear halfspace inequalities, and quadratic-ball contraction factors `√(1 - 2 ν s)` (including closed-ball characterization for `ν > 0` and unconditional implication to the linear halfspace for `ν ≥ 0`).
2. Polyak's non-summable diminishing-stepsize convergence theorem for dual supergradient ascent, together with a `runningMax` API and the canonical harmonic step-size schedule `s₀ / (k + 1)`.
3. Zhao–Luh–Wang surrogate step contraction, contrapositive step-size lower bounds (including the unconditional weak and strict non-contraction bounds without assuming `g ≠ 0`), and inductive surrogate gap preservation.
4. Windowed contraction, linear-halfspace, and quadratic-contraction feasibility predicates (`ContractionFeasible`, `HalfspaceFeasible`, `QuadraticContractionFeasible`), together with the feasibility-refutation dual level bound `qStar < sup' levelEstimateEntry`.

**Main definitions**

- `PaperLib.Optimization.runningMax`: running maximum `max_{0 ≤ j ≤ k} u j` of a real sequence.
- `PaperLib.Optimization.ContractionFeasible`: windowed non-expansive contraction feasibility on `[k₀, k₀ + n)`.
- `PaperLib.Optimization.QuadraticContractionFeasible`: windowed quadratic-factor contraction feasibility with modulus `ν`.
- `PaperLib.Optimization.HalfspaceFeasible`: windowed linear halfspace feasibility predicate.
- `PaperLib.Optimization.levelEstimateEntry`: implied dual level estimate `γ⁻¹ * s * ‖g‖ ^ 2 + Lval`.

**Main results**

- **Halfspace and quadratic-ball equivalences**: `PaperLib.Optimization.norm_sub_add_smul_sq`, `PaperLib.Optimization.norm_sub_add_smul_le_iff`, `PaperLib.Optimization.norm_sub_add_smul_lt_iff`, `PaperLib.Optimization.norm_sub_add_smul_gt_iff`, `PaperLib.Optimization.norm_sub_add_smul_le_sqrt_mul_iff`, `PaperLib.Optimization.norm_sub_add_smul_le_sqrt_mul_iff_ball`, `PaperLib.Optimization.halfspace_of_quadratic_ineq`, `PaperLib.Optimization.norm_sub_add_smul_le_of_sqrt_mul`.
- **Non-summable diminishing-stepsize convergence and running maximum**: `PaperLib.Optimization.exists_sub_lt_of_nonsummable_stepsize`, `PaperLib.Optimization.runningMax_def`, `PaperLib.Optimization.runningMax_zero`, `PaperLib.Optimization.runningMax_succ`, `PaperLib.Optimization.le_runningMax`, `PaperLib.Optimization.runningMax_mono`, `PaperLib.Optimization.runningMax_le_iff`, `PaperLib.Optimization.tendsto_runningMax_of_nonsummable_stepsize`, `PaperLib.Optimization.harmonic_stepsize_nonsummable`.
- **Zhao–Luh–Wang surrogate steps and gap preservation**: `PaperLib.Optimization.norm_sub_add_smul_sq_le_of_surrogate_support`, `PaperLib.Optimization.norm_sub_add_smul_lt_of_surrogate_step`, `PaperLib.Optimization.surrogate_step_ge_of_norm_ge`, `PaperLib.Optimization.surrogate_polynomial_le_of_norm_ge`, `PaperLib.Optimization.surrogate_step_gt_and_level_gt_of_norm_gt`, `PaperLib.Optimization.surrogate_gap_preserved`.
- **Feasibility-refutation dual level bounds**: `PaperLib.Optimization.contractionFeasible_def`, `PaperLib.Optimization.contractionFeasible_iff`, `PaperLib.Optimization.contractionFeasible_zero`, `PaperLib.Optimization.halfspaceFeasible_def`, `PaperLib.Optimization.halfspaceFeasible_iff`, `PaperLib.Optimization.halfspaceFeasible_zero`, `PaperLib.Optimization.quadraticContractionFeasible_def`, `PaperLib.Optimization.quadraticContractionFeasible_iff`, `PaperLib.Optimization.quadraticContractionFeasible_zero`, `PaperLib.Optimization.contractionFeasible_iff_halfspaceFeasible`, `PaperLib.Optimization.contractionFeasible_of_quadraticContractionFeasible`, `PaperLib.Optimization.pos_of_not_exists_contractionFeasible`, `PaperLib.Optimization.pos_of_not_exists_halfspaceFeasible`, `PaperLib.Optimization.levelEstimateEntry_def`, `PaperLib.Optimization.levelEstimateEntry_zero_grad`, `PaperLib.Optimization.levelEstimateEntry_zero_step`, `PaperLib.Optimization.eq_surrogate_stepsize_iff_eq_levelEstimateEntry`, `PaperLib.Optimization.exists_surrogate_step_gt_of_not_exists_contractionFeasible`, `PaperLib.Optimization.lt_sup'_levelEstimateEntry_of_not_exists_contractionFeasible`, `PaperLib.Optimization.lt_sup'_levelEstimateEntry_of_not_exists_halfspaceFeasible`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bazaraa, Sherali & Shetty 2005](https://doi.org/10.1002/0471787779), *Nonlinear Programming*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Zhao, Luh & Wang 1999](https://doi.org/10.1023/a:1022646725208), *Surrogate Gradient Algorithm for Lagrangian Relaxation*; [Bragin, Luh, Yan et al. 2014](https://doi.org/10.1007/s10957-014-0561-3), *Convergence of the Surrogate Lagrangian Relaxation Method*; [Polyak 1969](https://doi.org/10.1016/0041-5553(69)90061-5), *Minimization of unsmooth functionals*


### Global KKT Convergence and Semi-Linearized Identity-Block Splitting

`PaperLib.Optimization.PrimalDual.LinearizedADMM.GlobalConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/LinearizedADMM/GlobalConvergence.lean) · 10 public theorems · 0 definitions · 814 lines

This module proves global single-point KKT convergence and primal constrained optimality for two-block Gauss-Seidel linearized alternating direction methods with adaptive penalty on finite-dimensional real Hilbert spaces, together with unconditional KKT existence under real-valued coercivity:

- subdifferential demi-closedness (`PaperLib.Optimization.mem_subdifferential_of_tendsto`) and KKT optimality of every primal-dual cluster point (`PaperLib.Optimization.ladmap_cluster_isTwoBlockKKT`);
- full-sequence global KKT convergence in the fully linearized regime `‖A‖ ^ 2 < ηA, ‖B‖ ^ 2 < ηB` (`PaperLib.Optimization.ladmap_tendsto_kkt` and its real-valued convex specialization `PaperLib.Optimization.ladmap_tendsto_kkt_real`);
- full-sequence global KKT convergence in the semi-linearized identity-block regime `A = id_W, 1 ≤ ηA, ‖B‖ ^ 2 < ηB` (`PaperLib.Optimization.ladmap_semilinear_tendsto_kkt`);
- unconditional KKT existence via open geometric Hahn-Banach separation under coercive real-valued convex objectives (`PaperLib.Optimization.exists_semilinear_kkt_of_coercive`) and unconditional global convergence (`PaperLib.Optimization.ladmap_semilinear_tendsto_kkt_of_coercive`).

**Main definitions**

- This module introduces no new definitions and operates on `PaperLib.Optimization.IsTwoBlockKKT`, `PaperLib.Optimization.IsTwoBlockOpt`, and `PaperLib.Optimization.ladmapTrajectory`.

**Main results**

- `PaperLib.Optimization.continuous_of_convexOn_univ`, `PaperLib.Optimization.lowerSemicontinuous_coe_of_convexOn_univ`: automatic continuity and lower semicontinuity of finite-dimensional real-valued convex functions.
- `PaperLib.Optimization.mem_subdifferential_of_tendsto`, `PaperLib.Optimization.ladmap_cluster_isTwoBlockKKT`: subdifferential demi-closedness and cluster-point KKT optimality.
- `PaperLib.Optimization.ladmap_tendsto_kkt`, `PaperLib.Optimization.ladmap_tendsto_kkt_real`: global single-point KKT convergence for fully linearized ADMM with adaptive penalty.
- `PaperLib.Optimization.ladmap_semilinear_tendsto_kkt`, `PaperLib.Optimization.exists_semilinear_kkt_of_coercive`, `PaperLib.Optimization.ladmap_semilinear_tendsto_kkt_of_coercive`: semi-linearized identity-block global convergence and unconditional KKT existence under coercivity.

**Literature-linked results**

- *theorem, close match* — Proves subdifferential demi-closedness and global single-point KKT convergence of adaptive-penalty two-block linearized ADMM on finite-dimensional Hilbert spaces, including coercive KKT existence. (10 declarations; Lin, Liu & Li 2014)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Lin, Liu & Li 2014](https://doi.org/10.1007/s10994-014-5469-5), *Linearized alternating direction method with parallel splitting and adaptive penalty for separable convex programs in machine learning*


### Pythagorean Lyapunov Descent, Asymptotic Regularity, and Stopping Termination

`PaperLib.Optimization.PrimalDual.LinearizedADMM.LyapunovRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/LinearizedADMM/LyapunovRegularity.lean) · 28 public theorems · 5 definitions · 999 lines

This module establishes the Lyapunov energy identity, iterate boundedness, $\ell^2$ summability, asymptotic regularity, and finite-step stopping termination for two-block Gauss-Seidel linearized alternating direction methods with monotone upper-bounded penalty sequences:

- the adaptive-penalty proximal-metric Lyapunov functional (`PaperLib.Optimization.ladmapLyapunov`) and its operator-norm coercivity and penalty-monotonicity bounds;
- the exact Pythagorean one-step identity (`PaperLib.Optimization.ladmapLyapunov_step_sub_eq`) and one-step descent inequality (`PaperLib.Optimization.ladmapLyapunov_one_step_descent`), requiring only `‖A‖ ^ 2 ≤ ηA` and `‖B‖ ^ 2 ≤ ηB` for monotonicity;
- iterate trajectories (`PaperLib.Optimization.ladmapTrajectory`), norm boundedness, $\ell^2$ summability of successive primal-dual differences, asymptotic regularity (`‖y_{k+1} - y_k‖ → 0`, `‖A x_{k+1} + B y_{k+1} - c‖ → 0`, `‖λ_{k+1} - λ_k‖ → 0`, `‖x_{k+1} - x_k‖ → 0`, and subgradient inner-product dissipation `→ 0`), and finite-step satisfaction of relative primal-dual stopping criteria (`PaperLib.Optimization.ladmapStoppingHolds`).

**Main definitions**

- `PaperLib.Optimization.ladmapLyapunov`: adaptive-penalty proximal-metric Lyapunov functional.
- `PaperLib.Optimization.ladmapSubgradTermX`, `PaperLib.Optimization.ladmapSubgradTermY`: subgradient monotonicity pairings for the primal block updates.
- `PaperLib.Optimization.ladmapTrajectory`: primal-dual iterate trajectory driven by a penalty sequence.
- `PaperLib.Optimization.ladmapStoppingHolds`: relative primal-dual stopping criterion.

**Main results**

- `PaperLib.Optimization.ladmapLyapunov_lower_bound`, `PaperLib.Optimization.ladmapLyapunov_nonneg`, `PaperLib.Optimization.ladmapLyapunov_antitone_beta`: coercivity, nonnegativity, and penalty monotonicity of the Lyapunov functional.
- `PaperLib.Optimization.ladmapSubgradTermX_nonneg`, `PaperLib.Optimization.ladmapSubgradTermY_nonneg`, `PaperLib.Optimization.ladmapLyapunov_step_sub_eq`, `PaperLib.Optimization.ladmapLyapunov_one_step_descent`: exact Pythagorean one-step identity and monotone Lyapunov descent.
- `PaperLib.Optimization.ladmapTrajectory_succ_dlam`, `PaperLib.Optimization.ladmapAdaptiveRun_fst_eq_trajectory`, `PaperLib.Optimization.antitone_ladmapLyapunov_trajectory`, `PaperLib.Optimization.ladmapTrajectory_sum_le`: adaptive-run projection and telescoping dissipation bound.
- `PaperLib.Optimization.ladmapTrajectory_bounded_y_lam`, `PaperLib.Optimization.ladmapTrajectory_bounded_x`, `PaperLib.Optimization.ladmapTrajectory_bounded_x_of_id`: iterate norm boundedness in both fully linearized and identity-block regimes.
- `PaperLib.Optimization.ladmapTrajectory_tendsto_regularity_base`, `PaperLib.Optimization.ladmapTrajectory_tendsto_dx_zero`, `PaperLib.Optimization.ladmapTrajectory_tendsto_dx_zero_of_id`, `PaperLib.Optimization.eventually_ladmapStoppingHolds`, `PaperLib.Optimization.exists_step_ladmapStoppingHolds`: asymptotic regularity and finite-step stopping termination.

**Literature-linked results**

- *theorem, close match* — Proves the one-step Lyapunov descent identity, iterate boundedness, l^2 summability of primal and dual increments, asymptotic regularity, and finite-step termination of stopping criteria. (28 declarations; Lin, Liu & Li 2014)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Lin, Liu & Li 2014](https://doi.org/10.1007/s10994-014-5469-5), *Linearized alternating direction method with parallel splitting and adaptive penalty for separable convex programs in machine learning*


### Matrix Proximal Splitting, Column $\ell_{2,1}$ Shrinkage, and Skinny-SVD Low-Rank Representation

`PaperLib.Optimization.PrimalDual.LinearizedADMM.MatrixSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/LinearizedADMM/MatrixSplitting.lean) · 36 public theorems · 9 definitions · 805 lines

This module specializes Hilbert-space linearized ADMM to Frobenius matrix spaces for low-rank representation (`min_{Z, E} ‖Z‖_* + μ ‖E‖_{2,1}` subject to `X * Z + E = X`):

- the column-wise Frobenius Hilbert isomorphism `PaperLib.Optimization.matrixColEquiv` between `Matrix d n ℝ` and `PiLp 2 (fun _ : n ↦ EuclideanSpace ℝ d)`, column $\ell_{2,1}$ norm (`PaperLib.Optimization.colL21Norm`), column $\ell_{2,1}$ shrinkage (`PaperLib.Optimization.colL21Shrinkage`), and exact `TauCeti.proximalMap` identifications for `μ * colL21Norm` and `Matrix.nuclearNorm`;
- the Frobenius left-multiplication operator (`PaperLib.Optimization.leftMulColCLM`), its Hilbert adjoint `Xᵀ * ·`, and exact equality between its Frobenius operator norm and the spectral operator norm `‖X.toEuclideanLin.toContinuousLinearMap‖`;
- compact SVD associative matrix-product identities, positive-threshold skinny SVD truncation (`PaperLib.Optimization.compactSVDThresholdTruncate`) of exact inner dimension equal to the thresholded rank, explicit `Matrix`-valued low-rank representation iterations (`PaperLib.Optimization.lrrStep`, `PaperLib.Optimization.lrrTrajectory`), and unconditional global KKT and primal-optimality convergence (`PaperLib.Optimization.lrr_ladmap_tendsto_kkt`).

**Main definitions**

- `PaperLib.Optimization.MatrixColHilbert`, `PaperLib.Optimization.matrixColEquiv`, `PaperLib.Optimization.frobeniusNorm`: column-wise Frobenius Hilbert model and norm.
- `PaperLib.Optimization.colL21Norm`, `PaperLib.Optimization.colL21Shrinkage`: column-wise $\ell_{2,1}$ norm and radial column shrinkage operator.
- `PaperLib.Optimization.leftMulColCLM`: Frobenius left-multiplication continuous linear map.
- `PaperLib.Optimization.compactSVDThresholdTruncate`: positive-threshold skinny SVD truncation.
- `PaperLib.Optimization.lrrStep`, `PaperLib.Optimization.lrrTrajectory`: explicit `Matrix`-level low-rank representation Gauss-Seidel linearized ADMM step and trajectory.

**Main results**

- `PaperLib.Optimization.frobeniusNorm_le_colL21Norm`, `PaperLib.Optimization.convexOn_mul_colL21Norm`, `PaperLib.Optimization.continuous_mul_colL21Norm`, `PaperLib.Optimization.isMinOn_colL21Shrinkage_iff`, `PaperLib.Optimization.proximalMap_mul_colL21Norm`: column-wise $\ell_{2,1}$ norm bounds, shrinkage optimality, and proximal operator identification.
- `PaperLib.Optimization.proximalMap_nuclearNorm`: `TauCeti.proximalMap` identification for `Matrix.nuclearNorm` via `Matrix.singularValueThreshold`.
- `PaperLib.Optimization.leftMulColCLM_adjoint`, `PaperLib.Optimization.norm_leftMulColCLM_le`, `PaperLib.Optimization.norm_leftMulColCLM_eq`: Frobenius left-multiplication adjoint and spectral operator norm equality.
- `PaperLib.Optimization.compactSVD_leftMul_eval`, `PaperLib.Optimization.isCompactSVD_compactSVDThresholdTruncate`: associative low-rank multiplication and exactness of positive-threshold skinny SVD truncation.
- `PaperLib.Optimization.lrrTrajectory_eq_ladmapTrajectory`, `PaperLib.Optimization.lrr_ladmap_tendsto_kkt`: exact Hilbert-space intertwining and unconditional global KKT convergence for low-rank representation.

**Literature-linked results**

- *theorem, close match* — Proves exactness of column l_{2,1} proximal shrinkage and nuclear-norm SVD soft-thresholding, operator-norm identity ||X * -|| = ||X||_2, and global KKT convergence of linearized ADMM for low-rank representation. (36 declarations; Liu, Lin, Yan et al. 2012)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Liu, Lin, Yan et al. 2012](https://doi.org/10.1109/tpami.2012.88), *Robust Recovery of Subspace Structures by Low-Rank Representation*


### Completed-Square Proximal Subproblems, KKT Optimality, and Adaptive Penalty Schedules

`PaperLib.Optimization.PrimalDual.LinearizedADMM.SubproblemKKT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/LinearizedADMM/SubproblemKKT.lean) · 50 public theorems · 17 definitions · 927 lines

This module develops the primal-dual variational foundations of two-block Gauss-Seidel linearized alternating direction methods on real Hilbert spaces:

- two-block linear feasibility (`PaperLib.Optimization.IsTwoBlockFeasible`), constrained global optimality (`PaperLib.Optimization.IsTwoBlockOpt`), the quadratic augmented Lagrangian (`PaperLib.Optimization.twoBlockAugLag`), and Karush-Kuhn-Tucker triples (`PaperLib.Optimization.IsTwoBlockKKT`);
- KKT sufficiency for constrained global optimality and augmented Lagrangian saddle-point bounds, equivalence with the four-block auxiliary splitting formulation, and Hilbert completed-square identities reducing linearized subproblems to Moreau-Yosida resolvents;
- the Gauss-Seidel linearized primal-dual step (`PaperLib.Optimization.ladmapStepX`, `PaperLib.Optimization.ladmapStepY`, `PaperLib.Optimization.ladmapStepLam`, `PaperLib.Optimization.ladmapStep`), iterate subgradient optimality inclusions, and the monotone upper-bounded adaptive penalty schedule (`PaperLib.Optimization.ladmapPenaltyFactor`, `PaperLib.Optimization.ladmapNextBeta`, `PaperLib.Optimization.ladmapAdaptiveRun`).

**Main definitions**

- `PaperLib.Optimization.IsTwoBlockFeasible`, `PaperLib.Optimization.IsTwoBlockOpt`, `PaperLib.Optimization.IsFourBlockAuxFeasible`, `PaperLib.Optimization.IsFourBlockAuxOpt`: two-block and decoupled four-block auxiliary splitting feasibility and optimality.
- `PaperLib.Optimization.twoBlockAugLag`, `PaperLib.Optimization.IsTwoBlockKKT`: quadratic two-block augmented Lagrangian and Karush-Kuhn-Tucker optimality triples.
- `PaperLib.Optimization.ladmapProxParam`, `PaperLib.Optimization.ladmapTildeLam`, `PaperLib.Optimization.ladmapHatLam`, `PaperLib.Optimization.ladmapStepX`, `PaperLib.Optimization.ladmapStepY`, `PaperLib.Optimization.ladmapStepLam`, `PaperLib.Optimization.ladmapStep`: Gauss-Seidel linearized ADMM update operators.
- `PaperLib.Optimization.ladmapDualProgress`, `PaperLib.Optimization.ladmapPenaltyFactor`, `PaperLib.Optimization.ladmapNextBeta`, `PaperLib.Optimization.ladmapAdaptiveRun`: adaptive penalty schedule and coupled state sequence.

**Main results**

- `PaperLib.Optimization.isTwoBlockOpt_iff_isFourBlockAuxOpt`: equivalence of two-block and four-block auxiliary constrained optimization.
- `PaperLib.Optimization.augLag_completed_square`, `PaperLib.Optimization.linearized_prox_completed_square`, `PaperLib.Optimization.isMinOn_linearized_subproblem_iff`: completed-square identities and Moreau-Yosida resolvent characterization of linearized subproblems.
- `PaperLib.Optimization.IsTwoBlockKKT.isTwoBlockOpt`, `PaperLib.Optimization.IsTwoBlockKKT.le_twoBlockAugLag`: KKT sufficiency for constrained global optimality and augmented Lagrangian saddle-point inequality.
- `PaperLib.Optimization.ladmapStepX_subgrad_mem`, `PaperLib.Optimization.ladmapStepY_subgrad_mem`, `PaperLib.Optimization.ladmapStepY_subgrad_tilde_mem`, `PaperLib.Optimization.ladmapStepX_subgrad_stepLam_mem`, `PaperLib.Optimization.ladmapStepY_subgrad_stepLam_mem`: iterate subgradient inclusions.
- `PaperLib.Optimization.ladmapAdaptiveRun_beta_bounds`: adaptive penalty monotonicity and upper-bound invariants.

**Literature-linked results**

- *theorem, close match* — Proves completed-square reduction of linearized ADMM subproblems to proximal maps, subdifferential optimality identities at each step, sufficiency of two-block KKT for global primal optimality, and adaptive penalty bounds. (50 declarations; Lin, Liu & Li 2014)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Lin, Liu & Li 2014](https://doi.org/10.1007/s10994-014-5469-5), *Linearized alternating direction method with parallel splitting and adaptive penalty for separable convex programs in machine learning*


### Self-Adjoint Positive-Semidefinite Operators and Quadratic Seminorms

`PaperLib.Optimization.PrimalDual.MetricSeminorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/MetricSeminorm.lean) · 52 public theorems · 6 definitions · 749 lines

Degenerate-metric operator theory on real inner product spaces for primal--dual operator splitting (Lu–Yang, *On a Unified and Simplified Proof for the Ergodic Convergence Rates of PPM, PDHG and ADMM*). Develops self-adjoint positive-semidefinite bounded linear operators without assuming completeness or strict positive definiteness, their quadratic seminorms, degenerate Cauchy--Schwarz, triangle inequality, Loewner monotonicity, the three-point polarization identity, the symmetric PDHG and degenerate three-block ADMM operators (together with sharpness of the PDHG step-size bound), the Euclidean matrix bridge, and nontrivial `EuclideanSpace ℝ (Fin 2)` benchmarks.

**Main declarations**

- `PaperLib.Optimization.IsSelfAdjointPSD`, `PaperLib.Optimization.isSelfAdjointPSD_def`, `PaperLib.Optimization.isSelfAdjointPSD_iff`, `PaperLib.Optimization.isSelfAdjointPSD_zero`, `PaperLib.Optimization.isSelfAdjointPSD_id`, `PaperLib.Optimization.IsSelfAdjointPSD.smul`, `PaperLib.Optimization.IsSelfAdjointPSD.add`: self-adjoint positive-semidefinite continuous linear operators on real inner product spaces and their convex-cone closure.
- `PaperLib.Optimization.psdNormSq`, `PaperLib.Optimization.psdSeminorm`, `PaperLib.Optimization.IsSelfAdjointPSD.abs_inner_le`, `PaperLib.Optimization.IsSelfAdjointPSD.psdSeminorm_add_le`, `PaperLib.Optimization.psdNormSq_le_of_sub_isSelfAdjointPSD`, `PaperLib.Optimization.inner_sub_eq_half_psdNormSq_of_isSymmetric`, `PaperLib.Optimization.IsSelfAdjointPSD.inner_sub_eq_half_psdNormSq`, `PaperLib.Optimization.IsSelfAdjointPSD.inner_sub_le_half_psdNormSq`: quadratic forms, seminorm inequalities, Loewner order monotonicity, and three-point polarization.
- `PaperLib.Optimization.symmBlockOp`, `PaperLib.Optimization.isSymmetric_symmBlockOp`, `PaperLib.Optimization.isSelfAdjointPSD_symmBlockOp`, `PaperLib.Optimization.isSelfAdjointPSD_symmBlockOp_inv`, `PaperLib.Optimization.sub_symmBlockOp_eq`, `PaperLib.Optimization.isSelfAdjointPSD_symmBlockOp_sub_smul_id`, `PaperLib.Optimization.not_isSelfAdjointPSD_symmBlockOp_of_lt`: symmetric PDHG block operator and sharp threshold `‖A‖ ≤ α`.
- `PaperLib.Optimization.admmBlockOp`, `PaperLib.Optimization.psdNormSq_admmBlockOp_eq`, `PaperLib.Optimization.isSelfAdjointPSD_admmBlockOp`: degenerate three-block ADMM operator and exact squared residual identity.
- `PaperLib.Optimization.rectToEuclideanCLM`, `PaperLib.Optimization.rectToEuclideanCLM_eq_toEuclideanCLM`, `PaperLib.Optimization.norm_rectToEuclideanCLM`, `PaperLib.Optimization.inner_rectToEuclideanCLM_eq_transpose`, `PaperLib.Optimization.psdNormSq_toEuclideanCLM`, `PaperLib.Optimization.psdNormSq_rectToEuclideanCLM`, `PaperLib.Optimization.posSemidef_iff_isSelfAdjointPSD_toEuclideanCLM`, `PaperLib.Optimization.posSemidef_iff_isSelfAdjointPSD_rectToEuclideanCLM`: Euclidean matrix bridges.
- `PaperLib.Optimization.exists_degenerate_isSelfAdjointPSD_fin2`, `PaperLib.Optimization.exists_not_isSelfAdjointPSD_symmBlockOp_fin2`: `EuclideanSpace ℝ (Fin 2)` degeneracy and threshold-sharpness benchmarks.

**Sources**: [He & Yuan 2012](https://doi.org/10.1137/100814494), *Convergence Analysis of Primal-Dual Algorithms for a Saddle-Point Problem: From Contraction Perspective*; [Condat 2012](https://doi.org/10.1007/s10957-012-0245-9), *A Primal-Dual Splitting Method for Convex Optimization Involving Lipschitzian, Proximable and Linear Composite Terms*; [Combettes & Pesquet 2011](https://doi.org/10.1007/s11228-011-0191-y), *Primal-Dual Splitting Algorithm for Solving Inclusions with Mixtures of Composite, Lipschitzian, and Parallel-Sum Type Monotone Operators*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Two-Block Nonlinear-Constrained ADMM, Saddle-Point Duality, and Sharp Convergence

`PaperLib.Optimization.PrimalDual.NonlinearADMM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/NonlinearADMM.lean) · 27 public theorems · 10 definitions · 1,419 lines

Flags: 1 formalization caveat

This module develops two-block equality-constrained alternating direction methods of multipliers (ADMM) for problems `min_{s, d} { H(s) + G(d) }` subject to `s = F(q)` and `d = Φ(q)` on arbitrary real inner product spaces `E`, `F₁`, and `F₂`.

**Main definitions**

- `PaperLib.Optimization.twoBlockLagrangian`: unaugmented Lagrangian for the two-block equality-constrained problem.
- `PaperLib.Optimization.twoBlockAugLagrangian`, `PaperLib.Optimization.twoBlockScaledAugLagrangian`: unscaled and scaled-multiplier augmented Lagrangians.
- `PaperLib.Optimization.IsTwoBlockSaddlePoint`: global saddle-point predicate for `PaperLib.Optimization.twoBlockLagrangian`.
- `PaperLib.Optimization.IsTwoBlockADMMSeq`, `PaperLib.Optimization.IsTwoBlockScaledADMMSeq`: unscaled and scaled-multiplier two-block ADMM trajectory predicates.
- `PaperLib.Optimization.IsLinearizedQStep`: linearized `q`-variational inequality at step `k`.
- `PaperLib.Optimization.twoBlockADMMLyapunov`: quadratic Lyapunov functional for two-block ADMM.

**Main results**

- `PaperLib.Optimization.isTwoBlockADMMSeq_rescaled_iff`: exact dual-rescaling equivalence between scaled and unscaled two-block ADMM trajectories for `lam ≠ 0`, `ρ ≠ 0`.
- `PaperLib.Optimization.IsTwoBlockSaddlePoint.feasible_fst`, `PaperLib.Optimization.IsTwoBlockSaddlePoint.feasible_snd`, `PaperLib.Optimization.IsTwoBlockSaddlePoint.isGlobalMin`, `PaperLib.Optimization.twoBlock_obj_sub_le_of_isSaddlePoint`: automatic primal feasibility, global optimality, and unconditional lower objective estimate at any saddle point.
- `PaperLib.Optimization.isMin_s_subproblem_implies`, `PaperLib.Optimization.isMin_d_subproblem_implies`, `PaperLib.Optimization.inner_residual_fst_sub_nonneg`, `PaperLib.Optimization.inner_residual_snd_sub_nonneg`: differentiability-free convex-substep variational inequalities and step monotonicity for `k ≥ 1`.
- `PaperLib.Optimization.isLinearizedQStep_of_affine`: automatic satisfaction of `IsLinearizedQStep` for affine constraints.
- `PaperLib.Optimization.twoBlock_obj_sub_star_le`, `PaperLib.Optimization.twoBlockADMMLyapunov_succ_le`: upper objective estimate and one-step Lyapunov descent.
- `PaperLib.Optimization.tendsto_admm_of_isLinearizedQStep`, `PaperLib.Optimization.tendsto_admm_of_affine`: strong convergence of residuals and increments to `0` and convergence of objective values under `IsLinearizedQStep` and unconditionally for affine constraints.
- `PaperLib.Optimization.exists_admm_step_zero_counterexample`, `PaperLib.Optimization.exists_nonconvex_admm_counterexample`: sharpness counterexamples at step `k = 0` and for smooth nonconvex constraints without `IsLinearizedQStep`.

**Literature-linked results**

- *theorem, close match* — Saddle-point primal feasibility and global optimality, scaled-unscaled ADMM equivalence, differentiability-free substep variational inequalities, Lyapunov descent, affine convergence, and nonconvex counterexamples. (27 declarations; Goldstein & Osher 2009; Boyd, Parikh, Chu et al. 2011; Hong & Luo 2016; Valkonen 2014)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Goldstein & Osher 2009](https://doi.org/10.1137/080725891), *The Split Bregman Method for L1-Regularized Problems*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Valkonen 2014](https://doi.org/10.1088/0266-5611/30/5/055012), *A primal–dual hybrid gradient method for nonlinear operators with applications to MRI*; [Hong & Luo 2016](https://doi.org/10.1007/s10107-016-1034-2), *On the linear convergence of the alternating direction method of multipliers*


### Over-Relaxed Chambolle–Pock Primal–Dual Hybrid Gradient Splitting

`PaperLib.Optimization.PrimalDual.OverrelaxedPdhg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/OverrelaxedPdhg.lean) · 51 public theorems · 9 definitions · 1,315 lines

Flags: 1 formalization caveat

For real Hilbert spaces `H₁`, `H₂`, a bounded linear operator `K : H₁ →L[ℝ] H₂`, and functionals `g : H₁ → EReal`, `f : H₂ → EReal`, `min_x (g x + f (K x))` pairs with the Fenchel–Rockafellar dual `min_y (g*(-K† y) + f*(y))` via `-K† y ∈ ∂g(x)` and `K x ∈ ∂f*(y)`. This module develops over-relaxed PDHG for `ρ ∈ (0, 2)`, positive `α, β : ℝ≥0`, and `(α : ℝ) * β * ‖K‖ ^ 2 ≤ 1` (including the degenerate equality boundary `= 1`).

**Main declarations**

- `PaperLib.Optimization.IsOperatorPrimalDualSaddle`, `PaperLib.Optimization.opWeakDuality`, `PaperLib.Optimization.isOperatorPrimalDualSaddle_iff_mem_subdifferential`, `PaperLib.Optimization.isOperatorPrimalDualSaddle_iff_duality_gap_zero`, `PaperLib.Optimization.IsOperatorPrimalDualSaddle.isMinOn_primal`, `PaperLib.Optimization.IsOperatorPrimalDualSaddle.isMinOn_dual`, `PaperLib.Optimization.opSaddleLagrangian`, `PaperLib.Optimization.IsOperatorSaddleLagrangian`, `PaperLib.Optimization.isOperatorPrimalDualSaddle_iff_isOperatorSaddleLagrangian`, `PaperLib.Optimization.exists_isOperatorPrimalDualSaddle_of_min`, `PaperLib.Optimization.isOperatorPrimalDualSaddle_iff_proximalMap_fixed`: saddle points, weak duality, zero-gap optimality, Lagrangian equivalence, dual existence, and proximal fixed points.
- `PaperLib.Optimization.overrelaxedPdhgHalfStep`, `PaperLib.Optimization.overrelaxedPdhgStep`, `PaperLib.Optimization.overrelaxedPdhgIter`, `PaperLib.Optimization.overrelaxedPdhgHalfStep_eq_self_iff_isOperatorPrimalDualSaddle`, `PaperLib.Optimization.overrelaxedPdhgStep_eq_self_iff_isOperatorPrimalDualSaddle`, `PaperLib.Optimization.continuous_overrelaxedPdhgHalfStep`, `PaperLib.Optimization.continuous_overrelaxedPdhgStep`: PDHG step, iterates, fixed-point characterizations, and continuity.
- `PaperLib.Optimization.pdhgEnergy`, `PaperLib.Optimization.mul_le_pdhgEnergy`, `PaperLib.Optimization.pdhgEnergy_le_mul`, `PaperLib.Optimization.pdhgEnergy_nonneg`, `PaperLib.Optimization.pdhgEnergy_eq_zero_iff`, `PaperLib.Optimization.continuous_pdhgEnergy`, `PaperLib.Optimization.pdhgMetricApply`, `PaperLib.Optimization.pdhgPostMetricMap`, `PaperLib.Optimization.overrelaxedPdhgHalfStep_eq_pdhgPostMetricMap`, `PaperLib.Optimization.lipschitzWith_pdhgPostMetricMap`, `PaperLib.Optimization.norm_sq_pdhgMetricApply_le_pdhgEnergy`: Lyapunov energy, Lipschitz metric factorization, and PSD metric discriminant bound up to `(α : ℝ) * β * ‖K‖ ^ 2 = 1`.
- `PaperLib.Optimization.pdhgEnergy_step_le`, `PaperLib.Optimization.antitone_pdhgEnergy_iter`, `PaperLib.Optimization.sum_pdhgEnergy_step_le`, `PaperLib.Optimization.tendsto_norm_overrelaxedPdhgIter_sub_zero`, `PaperLib.Optimization.tendsto_overrelaxedPdhgIter`: Fejér descent, general Hilbert-space asymptotic regularity, and finite-dimensional convergence up to `(α : ℝ) * β * ‖K‖ ^ 2 = 1`.
- `PaperLib.Optimization.overrelaxedPdhgIter_rho_two_not_convergent`, `PaperLib.Optimization.overrelaxedPdhgIter_stepsize_gt_one_not_convergent`: sharpness counterexamples at `ρ = 2` and `(α : ℝ) * β * ‖K‖ ^ 2 > 1`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Lemaréchal & Sagastizábal 1997](https://doi.org/10.1137/s1052623494267127), *Practical Aspects of the Moreau--Yosida Regularization: Theoretical Preliminaries*; [Drusvyatskiy & Lewis 2018](https://doi.org/10.1287/moor.2017.0889), *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*


### Global Saddle Points and Continuous-Time Primal-Dual Saddle-Point Dynamics

`PaperLib.Optimization.PrimalDual.SaddlePointDynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/SaddlePointDynamics.lean) · 14 public theorems · 5 definitions · 581 lines

Global min-max saddle points, global (strict) convex-concavity, first-order optimality characterizations, and global asymptotic convergence of continuous-time gradient descent-ascent saddle-point dynamics on real inner product spaces.

**Main declarations**

- **Saddle points & convex-concavity**: `Optimization.IsGlobalSaddlePoint`, `Optimization.isGlobalSaddlePoint_def`, `Optimization.isGlobalSaddlePoint_iff`, `Optimization.IsConvexConcave`, `Optimization.isConvexConcave_def`, `Optimization.isConvexConcave_iff`, `Optimization.IsStrictlyConvexConcave`, `Optimization.isStrictlyConvexConcave_def`, `Optimization.isStrictlyConvexConcave_iff`.
- **First-order characterizations**: `Optimization.hasGradientAt_fst_eq_zero_of_isGlobalSaddlePoint`, `Optimization.hasGradientAt_snd_eq_zero_of_isGlobalSaddlePoint`, `Optimization.isGlobalSaddlePoint_of_hasGradientAt`, `Optimization.isGlobalSaddlePoint_iff_hasGradientAt`.
- **Saddle-point dynamics convergence**: `Optimization.tendsto_saddlePointDynamics`.
- **Concrete witnesses**: `Optimization.bilinearQuadraticSaddlePoint_witness`, `Optimization.not_tendsto_saddlePointDynamics_without_strictness`.

**Sources**: [Qu & Li 2018](https://doi.org/10.1109/lcsys.2018.2851375), *On the Exponential Stability of Primal-Dual Gradient Dynamics*; [Dhingra, Khong & Jovanović 2018](https://doi.org/10.1109/tac.2018.2867589), *The Proximal Augmented Lagrangian Method for Nonsmooth Composite Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Vidyasagar 2002](https://doi.org/10.1137/1.9780898719185), *Nonlinear Systems Analysis*


### Saddle-Point Subdifferentials, Cesàro Averages, and Smooth-Convex Bridges

`PaperLib.Optimization.PrimalDual.SaddleSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PrimalDual/SaddleSubdiff.lean) · 32 public theorems · 5 definitions · 850 lines

Foundation for primal–dual splitting methods: Cesàro (ergodic) averages in real modules, constrained and unconstrained saddle-point subdifferentials, extended-real structured saddle Lagrangians and subdifferentials with affine-bilinear shift calculus, smooth-plus-nonsmooth convex Fermat optimality, the smooth-convex three-point inequality, and concrete non-vacuity witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `PaperLib.Optimization.cesaroAvg`, `PaperLib.Optimization.cesaroAvg_def`, `PaperLib.Optimization.cesaroAvg_zero`, `PaperLib.Optimization.cesaroAvg_one`, `PaperLib.Optimization.cesaroAvg_eq_sum_range`, `PaperLib.Optimization.ofLp_fst_cesaroAvg`, `PaperLib.Optimization.ofLp_snd_cesaroAvg`, `PaperLib.Optimization.linearMap_cesaroAvg`, `PaperLib.Optimization.cesaroAvg_mem_of_convex`, `PaperLib.Optimization.cesaroAvg_mem_of_convex_succ`, `PaperLib.Optimization.convexOn_cesaroAvg_le`, `PaperLib.Optimization.concaveOn_le_cesaroAvg`, `PaperLib.Optimization.ereal_cesaroAvg_le_of_convex_epigraph`: Cesàro averages and finite Jensen inequalities for convex, concave, and extended-real convex functions.
- `PaperLib.Optimization.constrainedSaddleSubdiff`, `PaperLib.Optimization.mem_constrainedSaddleSubdiff_iff`, `PaperLib.Optimization.mem_of_mem_constrainedSaddleSubdiff`, `PaperLib.Optimization.gap_le_inner_of_mem_constrainedSaddleSubdiff`, `PaperLib.Optimization.saddleSubdiff`, `PaperLib.Optimization.mem_saddleSubdiff_iff`, `PaperLib.Optimization.constrainedSaddleSubdiff_univ_eq_saddleSubdiff`, `PaperLib.Optimization.gap_le_inner_of_mem_saddleSubdiff`: constrained and unconstrained saddle-point subdifferentials and one-step variational gap bounds.
- `PaperLib.Optimization.erealSaddleLag`, `PaperLib.Optimization.erealSaddleSubdiff`, `PaperLib.Optimization.mem_erealSaddleSubdiff_iff`, `PaperLib.Optimization.mem_erealSaddleSubdiff_affine_iff`, `PaperLib.Optimization.mem_erealSaddleSubdiff_bilinear_iff`, `PaperLib.Optimization.toReal_erealSaddleLag_sub_le_inner`, `PaperLib.Optimization.erealSaddleLag_sub_le_coe_inner`: extended-real structured saddle Lagrangians, affine-bilinear shift formulas, and one-step gap bounds.
- `PaperLib.Optimization.isMinOn_ereal_add_iff_neg_mem_subdifferential`, `PaperLib.Optimization.isMinOn_add_iff_neg_mem_subdifferential`, `PaperLib.Optimization.sub_le_inner_add_half_norm_sq_of_convexOn_hasLipschitzGrad`: smooth-plus-nonsmooth Fermat optimality and the smooth-convex three-point inequality.
- `PaperLib.Optimization.zero_mem_saddleSubdiff_iff`: zero-subgradient saddle characterization.

**Sources**: [Chambolle & Pock 2015](https://doi.org/10.1007/s10107-015-0957-3), *On the ergodic convergence rates of a first-order primal-dual algorithm*; [He & Yuan 2012](https://doi.org/10.1137/100814494), *Convergence Analysis of Primal-Dual Algorithms for a Saddle-Point Problem: From Contraction Perspective*; [Combettes & Pesquet 2011](https://doi.org/10.1007/s11228-011-0191-y), *Primal-Dual Splitting Algorithm for Solving Inclusions with Mixtures of Composite, Lipschitzian, and Parallel-Sum Type Monotone Operators*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


