# Trust Region

Area `PaperLib.Optimization.TrustRegion` of DeepMind's PaperLib: 34 modules, 1,700 public theorems, 208 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinarySteepestDescent` | 69 | Binary Steepest-Descent Trust-Region Optimization |
| `BinaryTrustRegion` | 68 | Steepest-Descent Binary Trust-Region Optimization |
| `Bundle/Algorithm` | 20 | Coupled Bundle Trust-Region Execution Traces and Unconditional Global Convergence |
| `Bundle/Convergence` | 20 | Convergence of Nonsmooth Bundle Trust-Region Algorithms |
| `Bundle/Model` | 65 | Nonsmooth Bundle Trust-Region Models, Aggregation, and Kolmogorov Descent |
| `CauchyReduction` | 24 | Cauchy-Point Reduction for Indefinite Quadratic Trust-Region Models |
| `ClusterSet` | 30 | Cluster-Point Sets and Ostrowski's Connectedness Theorem |
| `Composite/Basic` | 41 | Composite Linearized Models, Sharp Minima, and Sublevel Regularity |
| `Composite/Convergence` | 10 | Step-Size Localization, Strong Convergence, and Ratio Asymptotics |
| `Composite/ExactPenaltyGrowth` | 25 | Exact $\ell_1$ Penalization, Active-Count Equality, and Linearized Sharp Growth |
| `ConvergenceRate` | 46 | Q-Linear and Q-Superlinear Convergence Rates and Ostrowski's Theorem |
| `CubicGradDescent` | 21 | Gradient Descent Subsolver for Cubic Regularization and Uniform Sphere Anti-Concentration |
| `CubicProximal` | 28 | Cubic Uniform Convexity and Cubic-Linear Proximal Subproblems |
| `CubicSubproblem` | 23 | Cubic-Regularized Quadratic Subproblem and Cubic Partial-Sum Inequality |
| `DampedSubproblem` | 75 | Damped Least-Squares Subproblems and Subspace-Galerkin Bounds |
| `FaceIdentification` | 37 | Polyhedral Active-Face Identification and Projected-Ray Face Retention |
| `GeneralSubproblem` | 34 | General Indefinite Trust-Region Subproblem KKT and Rayleigh Eigenvalue Bounds |
| `GlobalConvergence` | 53 | Global Convergence of Trust-Region and Levenberg–Marquardt Methods |
| `IndefiniteSubproblem` | 43 | Self-Adjoint Indefinite Trust-Region Subproblems, Hölder Taylor Bounds, and Coercive Inverses |
| `InexactGradient` | 19 | Globally Convergent Trust-Region Methods with Inexact Gradients |
| `MoreSorensen` | 61 | Moré–Sorensen Trust-Region Subproblem and Diagonal Ridge Model Fitting |
| `NonmonotoneWindow` | 130 | Nonmonotone Convex-Window Descent and Slowly Decreasing Filter Envelopes |
| `PenaltyModel` | 41 | Penalty Successive Linear Programming: Models and Stationarity |
| `PenaltyTrustRegion` | 8 | Penalty Successive Linear Programming: Trust-Region Convergence |
| `PolyhedralFace` | 98 | Polyhedral Half-Space Presentations, Active Faces, Normal Cones, and Product Decomposition |
| `PreconditionedCG` | 87 | Preconditioned Safeguarded Steihaug–Toint Conjugate Gradient |
| `ProjectedGradient` | 104 | Metric Projection, Cone Polarity, Moreau Decomposition, and Projected Gradient Criticality |
| `QuadraticModel` | 49 | Gradient Hessian, Quadratic Models, and Segment-Oscillation Taylor Bounds |
| `RegularizedQuadratic` | 73 | $p$-Regularized Quadratic Subproblems, Secular Equations, and Matrix Scaling |
| `RelaxedTrustRegion` | 31 | Relaxed Trust-Region Methods with Adaptive Reduced Models |
| `SemidefiniteSubproblem` | 80 | Semidefinite Trust-Region Subproblems, Spectral Resolvents, and Hessian-Lipschitz Taylor Bounds |
| `Stationarity` | 55 | Stationarity, Lower Semicontinuity, Non-Degeneracy, and Second-Order Optimality |
| `SteihaugCG` | 76 | Safeguarded Steihaug–Toint Truncated Conjugate Gradient |
| `SubspaceUpdate` | 56 | Orthonormal-Column Subspace Updates and Regularized Projected Curvature |

### Binary Steepest-Descent Trust-Region Optimization

`PaperLib.Optimization.TrustRegion.BinarySteepestDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/BinarySteepestDescent.lean) · 69 public theorems · 10 definitions · 1,220 lines

Layer 3 formalization of deterministic steepest-descent trust-region optimization over the binary hypercube `{0, 1}^ι`:

1. **Binary hypercube & $\ell^1$ linearization**: coordinate flip sets (`Optimization.flipSet`), subset flipping (`Optimization.flipVec`), reduced costs (`Optimization.reducedCost`), and exact identities equating $\ell^1$ Hamming distance (`StarCone.l1Dist`) with flip-set cardinality and linear model change with the flip-set sum of reduced costs.
2. **Deterministic greedy knapsack solver**: negative reduced-cost coordinates (`Optimization.negReducedCoords`), lexicographic tie-broken greedy key and selection (`Optimization.greedyKey`, `Optimization.greedySelectSet`), greedy trust-region step (`Optimization.greedyBinaryStep`), global optimality over `{α | IsBinaryVec α ∧ StarCone.l1Dist α β ≤ Δ}` via an exchange argument (`Optimization.isMinOn_greedyBinaryStep`), and Hamming-1 stationarity equivalence.
3. **Safeguarded binary trust-region algorithm**: state record (`Optimization.BinaryTRState`), guarded transition (`Optimization.binaryTRStep`) checking stationarity prior to division, iterate sequence (`Optimization.binaryTRIter`), invariance of binarity and bounded radius, antitonicity of objective values for `0 ≤ rhoHat`, explicit finite termination bound (`Optimization.binaryTRIter_halted_at_bound`), and early-exit stationarity characterization.
4. **Concrete `Fin 2` witnesses**: positive 1-step greedy convergence with deterministic sorting and tie-breaking, and a negative bilinear saddle early-exit witness.

**Main declarations**

- `Optimization.reducedCost`, `Optimization.reducedCost_def`, `Optimization.reducedCost_apply`, `Optimization.reducedCost_eq_of_zero`, `Optimization.reducedCost_eq_of_one`, `Optimization.reducedCost_zero`, `Optimization.reducedCost_one`.
- `Optimization.flipVec`, `Optimization.flipVec_def`, `Optimization.flipVec_apply`, `Optimization.flipVec_isBinaryVec`, `Optimization.flipSet`, `Optimization.flipSet_def`, `Optimization.mem_flipSet`, `Optimization.flipSet_flipVec`, `Optimization.flipVec_flipSet`, `Optimization.l1Dist_flipVec`, `Optimization.l1Dist_eq_card_flipSet`, `Optimization.sum_mul_sub_flipVec`, `Optimization.sum_mul_sub_eq_sum_flipSet`.
- `Optimization.negReducedCoords`, `Optimization.negReducedCoords_def`, `Optimization.mem_negReducedCoords`, `Optimization.greedyKey`, `Optimization.greedyKey_apply`, `Optimization.greedySelectSet`, `Optimization.greedySelectSet_def`, `Optimization.greedyBinaryStep`, `Optimization.greedyBinaryStep_def`, `Optimization.isBinaryVec_greedyBinaryStep`, `Optimization.l1Dist_greedyBinaryStep_le`, `Optimization.greedySelectSet_eq_empty_of_lt_one`, `Optimization.greedyBinaryStep_eq_self_of_lt_one`, `Optimization.greedySelectSet_lex_lt`, `Optimization.greedySelectSet_le_of_mem_sdiff`, `Optimization.isMinOn_greedyBinaryStep`, `Optimization.greedyBinaryStep_eq_self_iff_nonneg`, `Optimization.greedyBinaryStep_eq_self_iff_hammingOne_stationary`, `Optimization.sum_mul_sub_greedyBinaryStep_lt_zero`.
- `Optimization.BinaryTRState`, `Optimization.binaryTRStep`, `Optimization.binaryTRStep_def`, `Optimization.binaryTRStep_of_delta_lt_one`, `Optimization.binaryTRStep_of_early_exit`, `Optimization.binaryTRStep_of_sufficient_decrease`, `Optimization.binaryTRStep_of_accept`, `Optimization.binaryTRStep_of_reject`, `Optimization.binaryTRStep_cases`, `Optimization.binaryTRIter`, `Optimization.binaryTRIter_zero`, `Optimization.binaryTRIter_succ`, `Optimization.binaryTRIter_eq_of_halted`, `Optimization.isBinaryVec_binaryTRIter`, `Optimization.delta_nonneg_binaryTRIter`, `Optimization.delta_le_max_binaryTRIter`, `Optimization.binaryTRIter_antitone`, `Optimization.binaryTRIter_halted_at_bound`, `Optimization.binaryTRStep_early_exit_stationary`.
- `Optimization.binaryTR_fin2_greedy_converges_witness`, `Optimization.greedySelectSet_fin2_sort_tieBreak_witness`, `Optimization.binaryTR_fin2_saddle_early_exit_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*; [Calamai & Moré 1987](https://doi.org/10.1007/bf02592073), *Projected gradient methods for linearly constrained problems*


### Steepest-Descent Binary Trust-Region Optimization

`PaperLib.Optimization.TrustRegion.BinaryTrustRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/BinaryTrustRegion.lean) · 68 public theorems · 11 definitions · 1,074 lines

Reusable optimization infrastructure for steepest-descent trust-region methods on `{0, 1}^N ⊆ ℝ^N`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Binary $\ell_1$-distance, flip gains, and linear model decomposition**: `binaryL1Dist`, `binaryFlipGain`, `binaryFlipVec`, `binaryL1Dist_eq_card_filter_ne`, `sum_mul_sub_eq_sum_binaryFlipGain`.
2. **Closed-form greedy binary $\ell_1$ knapsack solver**: `binaryNegFlipCoords`, `binaryKnapsackFlipSet` (selecting the `min ⌊Δ⌋₊ negCount` indices with `binaryFlipGain < 0` sorted ascending via `Tuple.sort`), `binaryKnapsackMin`, `isBinaryVec_binaryKnapsackMin`, `binaryL1Dist_binaryKnapsackMin_le`, `binaryKnapsackMin_isMinOn`, `isMinOn_binaryKnapsackMin`, `binaryKnapsackMin_nonpos`, `binaryKnapsackMin_eq_self_of_nonneg_gain`, `lt_zero_of_exists_neg_gain`.
3. **Steepest-descent binary trust-region state machine**: `BinaryTRState`, `binaryTRPredRed`, `binaryTRRatio`, `binaryTRStep`, `binaryTRRun`, `isBinaryVec_binaryTRRun`, `antitone_obj_binaryTRRun`, `obj_binaryTRStep_lt_of_pos_ratio`, `exists_radius_lt_one_binaryTRRun`, `oneOpt_at_termination`, `exists_termination_step_oneOpt`.
4. **Sharpness counterexamples on `Fin 3`**: sharpness of binarity, discrete floor halving and `st.radius < 2`, and `0 ≤ ρBar`.

**Main definitions**

- Inside `PaperLib.Optimization.BinaryTrustRegion`:
- `binaryL1Dist`, `binaryFlipGain`, `binaryFlipVec`: $\ell_1$-distance, coordinate flip gains, and subset flip operator on `Fin N → ℝ`.
- `binaryNegFlipCoords`, `binaryKnapsackFlipSet`, `binaryKnapsackMin`: greedy closed-form solver for the binary $\ell_1$ trust-region linear subproblem.
- `BinaryTRState`, `binaryTRPredRed`, `binaryTRRatio`, `binaryTRStep`, `binaryTRRun`: steepest-descent binary trust-region state machine and trajectory.

**Main results**

- `binaryL1Dist_eq_card_filter_ne`, `sum_mul_sub_eq_sum_binaryFlipGain`: Hamming distance and linear-model flip-gain decomposition on `{0, 1}^N`.
- `binaryL1Dist_binaryKnapsackMin_le`, `binaryKnapsackMin_isMinOn`, `isMinOn_binaryKnapsackMin`, `binaryKnapsackMin_eq_self_iff_forall_nonneg_gain`: feasibility, global optimality, and first-order stationarity characterization of the greedy knapsack solver.
- `isBinaryVec_binaryTRRun`, `lt_of_pos_binaryTRRatio`, `obj_binaryTRStep_lt_of_pos_ratio`, `antitone_obj_binaryTRRun`, `exists_radius_lt_one_binaryTRRun`, `oneOpt_at_termination`, `exists_termination_step_oneOpt`: binary invariance, predicted/actual decrease on positive ratio steps, antitone objective descent, unconditional finite termination, and termination $1$-opt stationarity dichotomy.
- `not_binaryKnapsackMin_isMinOn_of_not_isBinaryVec_fin3`, `discrete_floor_halving_sharpness_fin3`, `neg_acceptance_threshold_nontermination_fin3`: sharpness counterexamples on `Fin 3`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*; [Calamai & Moré 1987](https://doi.org/10.1007/bf02592073), *Projected gradient methods for linearly constrained problems*


### Coupled Bundle Trust-Region Execution Traces and Unconditional Global Convergence

`PaperLib.Optimization.TrustRegion.Bundle.Algorithm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/Bundle/Algorithm.lean) · 20 public theorems · 5 definitions · 616 lines

Coupled outer- and inner-loop execution traces for nonsmooth bundle trust-region optimization on real inner-product spaces, cutting-plane trial-point exactness, inner/outer trust-region radius updates, unconditional extraction of shrinking-radius contracting null steps across outer loops, and unconditional global Clarke criticality of outer serious-iterate accumulation points under general symmetric positive semidefinite curvature operators $Q_j \succeq 0$.

**Main definitions**

- `PaperLib.BundleTrustRegion.memoryRadiusUpdate`, `PaperLib.BundleTrustRegion.nullStepRadiusUpdate`: outer-loop memory and inner-loop null-step trust-region radius update rules.
- `PaperLib.BundleTrustRegion.AlgorithmTrace`, `PaperLib.BundleTrustRegion.AlgorithmTrace.ofExactRadiusRules`: coupled outer/inner bundle trust-region execution trace.
- `PaperLib.BundleTrustRegion.movingSqAlgorithmTrace`: canonical moving execution trace on `ℝ` for $f(x) = x^2$.

**Main results**

- **Radius updates & cutting-plane exactness**: `PaperLib.BundleTrustRegion.le_memoryRadiusUpdate`, `PaperLib.BundleTrustRegion.pos_memoryRadiusUpdate`, `PaperLib.BundleTrustRegion.nullStepRadiusUpdate_or_halving`, `PaperLib.BundleTrustRegion.hnull_of_ite_isCuttingPlaneStep`, `PaperLib.BundleTrustRegion.cuttingPlane_exact_at_trial`, `PaperLib.BundleTrustRegion.isWorkingModelAt_sup_cuttingPlane`.
- **Trace invariants & unconditional global convergence**: `PaperLib.BundleTrustRegion.AlgorithmTrace.rSharp_pos`, `PaperLib.BundleTrustRegion.AlgorithmTrace.rIn_pos`, `PaperLib.BundleTrustRegion.AlgorithmTrace.rIn_le_of_le`, `PaperLib.BundleTrustRegion.AlgorithmTrace.exists_shrinking_contracting_subseq`, `PaperLib.BundleTrustRegion.AlgorithmTrace.zero_mem_clarkeGradSubdiff_of_accum`, `PaperLib.BundleTrustRegion.AlgorithmTrace.antitone_fx`, `PaperLib.BundleTrustRegion.AlgorithmTrace.exists_clarke_critical_accum`. A concrete moving-descent witness is proved as a `private` theorem.

**Sources**: [Schramm & Zowe 1992](https://doi.org/10.1137/0802008), *A Version of the Bundle Idea for Minimizing a Nonsmooth Function: Conceptual Idea, Convergence Analysis, Numerical Results*; [Apkarian, Noll & Prot 2008](https://doi.org/10.1137/060665191), *A Trust Region Spectral Bundle Method for Nonconvex Eigenvalue Optimization*; [Apkarian, Noll & Ravanbod 2015](https://doi.org/10.1007/s11228-015-0352-5), *Nonsmooth Bundle Trust-region Algorithm with Applications to Robust Stability*; [Bonnans, Gilbert, Lemaréchal & Sagastizábal 2006](https://doi.org/10.1007/978-3-540-35447-5), *Numerical Optimization*; [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Bagirov, Karmitsa & Mäkelä 2014](https://doi.org/10.1007/978-3-319-08114-4), *Introduction to Nonsmooth Optimization*


### Convergence of Nonsmooth Bundle Trust-Region Algorithms

`PaperLib.Optimization.TrustRegion.Bundle.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/Bundle/Convergence.lean) · 20 public theorems · 4 definitions · 1,039 lines

Inner-loop and global outer-loop convergence for nonsmooth bundle trust-region methods on real inner-product spaces: step tests and KKT residual bounds, shrinking-radius criticality, Kiwiel quadratic aggregate growth and fixed-radius convergence ($Q \succ 0$), cumulative-bundle ($Q \succeq 0$) and evasive-fallback inner loops, and global outer-loop Clarke criticality under general symmetric PSD operators $Q_j \succeq 0$ (no coercivity required).

**Main definitions**

- `PaperLib.BundleTrustRegion.predGain`: predicted model reduction $f(x) - \Phi_k(y)$.
- `PaperLib.BundleTrustRegion.IsAdmissibleTrial`, `PaperLib.BundleTrustRegion.IsAcceptableTrial`, `PaperLib.BundleTrustRegion.IsCuttingPlaneStep`: admissible trial-step, serious-step acceptance, and cutting-plane model-inaccuracy tests.

**Main results**

- **KKT residual bounds**: `PaperLib.BundleTrustRegion.predGain_bounds_optimality`.
- **Inner-loop convergence**: `PaperLib.BundleTrustRegion.zero_mem_clarkeGradSubdiff_of_shrinking_radius`, `PaperLib.BundleTrustRegion.secondOrderModel_kiwiel_step_growth`, `PaperLib.BundleTrustRegion.tendsto_sub_zero_of_kiwiel_inner_loop`, `PaperLib.BundleTrustRegion.zero_mem_clarkeGradSubdiff_of_kiwiel_fixed_radius`, `PaperLib.BundleTrustRegion.zero_mem_clarkeGradSubdiff_of_cumulative_bundle`, `PaperLib.BundleTrustRegion.zero_mem_clarkeGradSubdiff_of_kiwiel_evasive_fallback`.
- **Outer-loop convergence ($Q_j \succeq 0$)**: `PaperLib.BundleTrustRegion.tendsto_predGain_zero_of_serious_steps`, `PaperLib.BundleTrustRegion.zero_mem_clarkeGradSubdiff_of_predGain_tendsto_zero`, `PaperLib.BundleTrustRegion.zero_mem_clarkeGradSubdiff_of_nonconvergent_serious_iterates`, `PaperLib.BundleTrustRegion.zero_mem_clarkeGradSubdiff_of_strict_shrinking_radius`, `PaperLib.BundleTrustRegion.zero_mem_clarkeGradSubdiff_of_serious_iterates`. Concrete non-degenerate witnesses on `ℝ` are proved as `private` theorems.

**Sources**: [Schramm & Zowe 1992](https://doi.org/10.1137/0802008), *A Version of the Bundle Idea for Minimizing a Nonsmooth Function: Conceptual Idea, Convergence Analysis, Numerical Results*; [Kiwiel 1990](https://doi.org/10.1007/bf01585731), *Proximity control in bundle methods for convex nondifferentiable minimization*; [Apkarian, Noll & Ravanbod 2015](https://doi.org/10.1007/s11228-015-0352-5), *Nonsmooth Bundle Trust-region Algorithm with Applications to Robust Stability*; [Kiwiel 1985](https://doi.org/10.1007/bfb0074500), *Methods of Descent for Nondifferentiable Optimization*; [Bonnans, Gilbert, Lemaréchal & Sagastizábal 2006](https://doi.org/10.1007/978-3-540-35447-5), *Numerical Optimization*; [Mäkelä & Neittaanmäki 1992](https://doi.org/10.1142/1493), *Nonsmooth Optimization*


### Nonsmooth Bundle Trust-Region Models, Aggregation, and Kolmogorov Descent

`PaperLib.Optimization.TrustRegion.Bundle.Model` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/Bundle/Model.lean) · 65 public theorems · 19 definitions · 1,038 lines

First-order and strict first-order models, composite Hermitian maximum-eigenvalue linearizations, cutting planes, working models, quadratic regularization, Kiwiel 3-plane aggregation, Hilbert-space ball normal-cone characterizations, PSD operator Cauchy–Schwarz, and Kolmogorov descent estimates for nonsmooth bundle trust-region optimization on real inner-product spaces.

**Main definitions**

- `PaperLib.BundleTrustRegion.firstVarSubdiff`: first-variable convex subdifferential $\partial_1 \phi(y, x)$.
- `PaperLib.BundleTrustRegion.IsFirstOrderModelM1`, `PaperLib.BundleTrustRegion.IsFirstOrderModelM2`, `PaperLib.BundleTrustRegion.IsStrictFirstOrderModelM2`, `PaperLib.BundleTrustRegion.IsFirstOrderModelM3`, `PaperLib.BundleTrustRegion.IsFirstOrderModel`, `PaperLib.BundleTrustRegion.IsStrictFirstOrderModel`: first-order and strict first-order model axioms.
- `PaperLib.BundleTrustRegion.affinePlane`, `PaperLib.BundleTrustRegion.linearModel`, `PaperLib.BundleTrustRegion.maxEigObj`, `PaperLib.BundleTrustRegion.maxEigLinearModel`: affine, linear Taylor, and composite Hermitian maximum-eigenvalue models.
- `PaperLib.BundleTrustRegion.cuttingPlane`, `PaperLib.BundleTrustRegion.exactnessPlane`, `PaperLib.BundleTrustRegion.IsWorkingModelAt`, `PaperLib.BundleTrustRegion.secondOrderModel`, `PaperLib.BundleTrustRegion.aggregatePlane`, `PaperLib.BundleTrustRegion.quadraticAggregateModel`, `PaperLib.BundleTrustRegion.kiwielThreePlaneModel`, `PaperLib.BundleTrustRegion.IsKiwielAggregatedWorkingModel`: working models, quadratic regularization, and Kiwiel three-plane aggregation.

**Main results**

- **First-order & spectral models**: `PaperLib.BundleTrustRegion.firstVarSubdiff_eq_tauCeti_subdifferential`, `PaperLib.BundleTrustRegion.firstVarSubdiff_eq_clarkeGradSubdiff_of_convexOn`, `PaperLib.BundleTrustRegion.isStrictFirstOrderModel_linearModel`, `PaperLib.BundleTrustRegion.convexOn_maxEigLinearModel`, `PaperLib.BundleTrustRegion.abs_maxEigObj_sub_maxEigLinearModel_le`, `PaperLib.BundleTrustRegion.continuous_maxEigLinearModel`, `PaperLib.BundleTrustRegion.firstVarSubdiff_maxEigLinearModel_subset_clarkeGradSubdiff`, `PaperLib.BundleTrustRegion.isStrictFirstOrderModel_maxEigLinearModel`.
- **Working models & Kiwiel aggregation**: `PaperLib.BundleTrustRegion.convexOn_secondOrderModel`, `PaperLib.BundleTrustRegion.firstVarSubdiff_secondOrderModel`, `PaperLib.BundleTrustRegion.isKiwielAggregatedWorkingModel_kiwielThreePlaneModel`.
- **Ball normal cones, PSD Cauchy–Schwarz & Kolmogorov descent**: `PaperLib.BundleTrustRegion.convexNormalCone_closedBall_of_lt`, `PaperLib.BundleTrustRegion.mem_convexNormalCone_closedBall_iff_of_eq`, `PaperLib.BundleTrustRegion.inner_eq_norm_mul_norm_of_mem_convexNormalCone_closedBall`, `PaperLib.BundleTrustRegion.inner_eq_radius_mul_norm_of_mem_convexNormalCone_closedBall`, `PaperLib.BundleTrustRegion.norm_apply_sq_le_opNorm_mul_inner`, `PaperLib.BundleTrustRegion.kolmogorov_estimate_secondOrderModel`, `PaperLib.BundleTrustRegion.kolmogorov_estimate_workingModel`, `PaperLib.BundleTrustRegion.kolmogorov_estimate_equivNorm`.

**Sources**: [Kiwiel 1990](https://doi.org/10.1007/bf01585731), *Proximity control in bundle methods for convex nondifferentiable minimization*; [Helmberg & Rendl 2000](https://doi.org/10.1137/s1052623497328987), *A Spectral Bundle Method for Semidefinite Programming*; [Apkarian, Noll & Prot 2008](https://doi.org/10.1137/060665191), *A Trust Region Spectral Bundle Method for Nonconvex Eigenvalue Optimization*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Kiwiel 1985](https://doi.org/10.1007/bfb0074500), *Methods of Descent for Nondifferentiable Optimization*; [Bagirov, Karmitsa & Mäkelä 2014](https://doi.org/10.1007/978-3-319-08114-4), *Introduction to Nonsmooth Optimization*


### Cauchy-Point Reduction for Indefinite Quadratic Trust-Region Models

`PaperLib.Optimization.TrustRegion.CauchyReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/CauchyReduction.lean) · 24 public theorems · 5 definitions · 579 lines

Flags: 1 formalization caveat

Cauchy decrease condition, closed-form Cauchy point, ray-optimality characterization, general (possibly non-symmetric and indefinite) operator-norm Cauchy-reduction upper bounds, and symmetric contractive subspace-projection bounds on arbitrary real inner product spaces.

**Main declarations**

- **Cauchy decrease predicate**: `Optimization.IsCauchyDecrease`, `Optimization.isCauchyDecrease_def`, `Optimization.isCauchyDecrease_iff`, `Optimization.IsCauchyDecrease.norm_le`, `Optimization.IsCauchyDecrease.nonneg`, `Optimization.IsCauchyDecrease.le_ray`, `Optimization.IsCauchyDecrease.nonpos`.
- **Cauchy point and evaluation API**: `Optimization.cauchyPoint`, `Optimization.cauchyPoint_def`, `Optimization.cauchyPoint_of_nonpos`, `Optimization.cauchyPoint_zero_radius`, `Optimization.cauchyPoint_zero_grad`, `Optimization.cauchyPoint_of_pos`, `Optimization.cauchyPoint_of_le`, `Optimization.cauchyPoint_of_lt`, `Optimization.exists_nonneg_cauchyPoint_eq`.
- **Ray optimality & Cauchy-reduction bounds**: `Optimization.norm_cauchyPoint_le`, `Optimization.norm_cauchyPoint_eq_of_lt`, `Optimization.quadraticModel_cauchyPoint_le_ray`, `Optimization.isCauchyDecrease_cauchyPoint`, `Optimization.isCauchyDecrease_iff_le_cauchyPoint`, `Optimization.quadraticModel_le_neg_norm_mul_add_half_opNorm_of_isCauchyDecrease`, `Optimization.quadraticModel_proj_le_of_isCauchyDecrease`.
- **Concrete `EuclideanSpace ℝ (Fin 2)` witnesses**: `Optimization.cauchyPoint_indefinite_negCurv_witness`, `Optimization.cauchyReduction_sharpness_witnesses`, `Optimization.cauchyReduction_nonsymmetric_and_proj_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*; [Steihaug 1983](https://doi.org/10.1137/0720042), *The Conjugate Gradient Method and Trust Regions in Large Scale Optimization*


### Cluster-Point Sets and Ostrowski's Connectedness Theorem

`PaperLib.Optimization.TrustRegion.ClusterSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/ClusterSet.lean) · 30 public theorems · 1 definitions · 478 lines

Reusable Layer 3 infrastructure for sequential cluster-point sets (`Optimization.clusterSet`) and Ostrowski's connectedness theorem on topological, Hausdorff, pseudometric, metric, proper, and normed spaces:

- **Cluster-point set (`clusterSet`)**: closedness in arbitrary topological spaces, congruence under eventual equality, closed-set containment, singleton collapse for convergent sequences in Hausdorff spaces, and compact-containment properties (nonemptiness, compactness, eventual entry into open supersets, and vanishing point-to-set distance `Metric.infDist (x k) (clusterSet x)`).
- **Ostrowski's connectedness theorem** (Ostrowski 1966, Ch. 26): any sequence eventually lying in a compact subset of a metric space with vanishing successive step lengths `dist (x (k + 1)) (x k) → 0` has a connected (and compact) cluster-point set; bounded sequences in proper metric and normed spaces satisfy the same conclusion, and an isolated cluster point forces collapse to a singleton and full-sequence convergence.
- **Concrete `[Nontrivial]` witnesses on `ℝ`**: harmonic singleton witness `1 / (k + 1)`, non-singleton continuum witness `Real.sin (Real.log (k + 1))` with cluster set `[-1, 1]`, and alternating `(-1) ^ k` sharpness counterexample with disconnected cluster set `{-1, 1}`.

**Main declarations**

- `clusterSet`, `clusterSet_def`, `mem_clusterSet_iff`, `clusterSet_congr`, `isClosed_clusterSet`, `clusterSet_subset_of_eventually_mem`, `clusterSet_nonempty_of_isCompact`, `eventually_mem_of_isOpen_clusterSet_subset`, `clusterSet_eq_singleton_of_tendsto`, `isCompact_clusterSet_of_isCompact`, `clusterSet_eq_singleton_iff_tendsto_of_isCompact`, `tendsto_infDist_clusterSet_zero_of_isCompact`, `clusterSet_nonempty_of_isBounded_properSpace`, `isCompact_clusterSet_of_isBounded_properSpace`, `tendsto_infDist_clusterSet_zero_of_isBounded_properSpace`.
- `isConnected_clusterSet_of_isCompact_of_tendsto_dist_succ`, `isConnected_clusterSet_of_isBounded_properSpace`, `eq_singleton_and_tendsto_of_isolated_mem_clusterSet`, `eq_singleton_and_tendsto_of_isolated_mem_clusterSet_properSpace`, `isConnected_clusterSet_of_isCompact_of_tendsto_norm_sub_succ`, `isConnected_clusterSet_of_isBounded_normed_properSpace`, `eq_singleton_and_tendsto_of_isolated_mem_clusterSet_normed_properSpace`.
- `clusterSet_harmonic_eq_singleton`, `isCompact_and_isConnected_clusterSet_harmonic`, `tendsto_dist_succ_sin_log_zero`, `clusterSet_sin_log_eq_Icc`, `isConnected_clusterSet_sin_log`, `sin_log_nonSingleton_connected_witness`, `clusterSet_neg_one_pow_eq`, `not_isConnected_clusterSet_neg_one_pow`, `neg_one_pow_ostrowski_sharpness_witness`.

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Calamai & Moré 1987](https://doi.org/10.1007/bf02592073), *Projected gradient methods for linearly constrained problems*; [Burke & Moré 1988](https://doi.org/10.1137/0725068), *On the Identification of Active Constraints*


### Composite Linearized Models, Sharp Minima, and Sublevel Regularity

`PaperLib.Optimization.TrustRegion.Composite.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/Composite/Basic.lean) · 41 public theorems · 7 definitions · 674 lines

Flags: 1 formalization caveat

Foundational primitives and compact-sublevel regularity for composite trust-region optimization `min_z ψ (G z)` where `G : E → F` is smooth between real normed spaces and `ψ : F → ℝ` is convex:

- **Linearized composite model (`PaperLib.CompositeTrustRegion.compLinearModel`)**: `ψ (G z + fderiv ℝ G z d)`, convexity in `d`, continuity, and attainment on nonempty compact sets (and finite-dimensional trust-region closed balls).
- **Linearized sharp growth and local sharp minima**: `PaperLib.CompositeTrustRegion.HasLinearizedGrowth` and `PaperLib.CompositeTrustRegion.HasSharpMinOn`, with direct derivation of `HasSharpMinOn` from `HasLinearizedGrowth` under Fréchet differentiability of `G` and local Lipschitz continuity of `ψ`.
- **Trust-region predicted decrease, actual decrease, and acceptance ratio**: `PaperLib.CompositeTrustRegion.compTrPredDec`, `PaperLib.CompositeTrustRegion.compTrActualDec`, and `PaperLib.CompositeTrustRegion.compTrRatio`.
- **Compact-sublevel regularity**: monotone sublevel invariance, compact Lipschitz bounds for `G` (`ContDiff ℝ 1 G`) and `ψ` (continuous convex, or convex in finite dimension), uniform continuity and norm boundedness of `fderiv ℝ G` on compact sets, and Lipschitz `fderiv ℝ G` under local Lipschitz derivative / $C^2$.

**Main definitions**

- `PaperLib.CompositeTrustRegion.compLinearModel`: linearized composite model `ψ (G z + fderiv ℝ G z d)`.
- `PaperLib.CompositeTrustRegion.HasLinearizedGrowth`: linearized sharp growth at `zBar`.
- `PaperLib.CompositeTrustRegion.HasSharpMinOn`: local sharp minimum on a closed ball.
- `PaperLib.CompositeTrustRegion.compTrActualDec`, `PaperLib.CompositeTrustRegion.compTrPredDec`, `PaperLib.CompositeTrustRegion.compTrRatio`: actual/predicted decreases and acceptance ratio.

**Main results**

- `PaperLib.CompositeTrustRegion.convexOn_compLinearModel`, `PaperLib.CompositeTrustRegion.continuous_compLinearModel`, `PaperLib.CompositeTrustRegion.exists_isMinOn_compLinearModel`, `PaperLib.CompositeTrustRegion.exists_isMinOn_compLinearModel_closedBall`.
- `PaperLib.CompositeTrustRegion.hasSharpMinOn_of_hasLinearizedGrowth`, `PaperLib.CompositeTrustRegion.hasSharpMinOn_of_hasLinearizedGrowth_of_contDiffAt`.
- `PaperLib.CompositeTrustRegion.compTrPredDec_nonneg_of_isMinOn`, `PaperLib.CompositeTrustRegion.compTrRatio_sub_one_eq_of_ne_zero`.
- `PaperLib.CompositeTrustRegion.sublevelSet_nonincreasing_mem`, `PaperLib.CompositeTrustRegion.exists_lipschitzOnWith_of_contDiff_of_isCompact`, `PaperLib.CompositeTrustRegion.exists_lipschitzOnWith_convex_of_continuous_of_isCompact`, `PaperLib.CompositeTrustRegion.exists_lipschitzOnWith_convex_finiteDim_of_isCompact`, `PaperLib.CompositeTrustRegion.uniformContinuousOn_fderiv_of_contDiff_of_isCompact`, `PaperLib.CompositeTrustRegion.bddAbove_norm_fderiv_of_contDiff_of_isCompact`, `PaperLib.CompositeTrustRegion.exists_lipschitzOnWith_fderiv_of_locallyLipschitz_of_isCompact`, `PaperLib.CompositeTrustRegion.exists_lipschitzOnWith_fderiv_of_contDiff_two_of_isCompact`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Burke 1985](https://doi.org/10.1007/bf01584377), *Descent methods for composite nondifferentiable optimization problems*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Burke 1991](https://doi.org/10.1137/0329054), *An Exact Penalization Viewpoint of Constrained Optimization*


### Step-Size Localization, Strong Convergence, and Ratio Asymptotics

`PaperLib.Optimization.TrustRegion.Composite.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/Composite/Convergence.lean) · 10 public theorems · 0 definitions · 670 lines

Convergence theory for first-order composite trust-region algorithms minimizing `ψ (G z)`, where `ψ : F → ℝ` is convex and `G : E → F` is smooth between real normed spaces:

- **Uniform step-size localization**: at a point `zBar` satisfying linearized sharp growth (`PaperLib.CompositeTrustRegion.HasLinearizedGrowth`), any iterate `z` sufficiently close to `zBar` forces any descent step `d` (`compLinearModel ψ G z d ≤ compLinearModel ψ G z 0` — in particular any minimizer of `compLinearModel ψ G z` on any constraint set `D` with `0 ∈ D`) to satisfy `‖d‖ < ε`, regardless of the trust-region radius.
- **Strong convergence of the whole iterate sequence**: if `zBar` is a cluster point of `(zSeq)` with nonincreasing objective `f`, local sharp minimum (`PaperLib.CompositeTrustRegion.HasSharpMinOn`), step bound `‖zSeq (k + 1) - zSeq k‖ ≤ ‖dSeq k‖`, and local step-size localization near `zBar`, then the entire sequence converges to `zBar`. Specialization to composite trust-region problems with compact sublevel sets.
- **Trust-region ratio asymptotics**: when linearized predicted decrease is uniformly linear in `‖d k‖` (`c * ‖d k‖ ≤ compTrPredDec ψ G (z k) (d k)` with `c > 0`, i.e., nonstationary linearized descent), the acceptance ratio `compTrRatio ψ G (z k) (d k)` converges to `1`.
- **Stationary sharpness counterexample on `ℝ`**: a $C^\infty$ stationary example `|z ^ 2|` where global subproblem minimizers give `compTrRatio ≡ 3 / 4` while `compTrPredDec = o(‖d‖)`.

**Main results**

- `PaperLib.CompositeTrustRegion.exists_norm_step_lt_of_hasLinearizedGrowth`, `PaperLib.CompositeTrustRegion.exists_norm_step_lt_of_isMinOn_hasLinearizedGrowth`, `PaperLib.CompositeTrustRegion.exists_norm_step_lt_of_hasLinearizedGrowth_of_contDiffAt`.
- `PaperLib.CompositeTrustRegion.tendsto_of_mapClusterPt_of_hasSharpMinOn`, `PaperLib.CompositeTrustRegion.tendsto_of_mapClusterPt_of_hasLinearizedGrowth`, `PaperLib.CompositeTrustRegion.exists_mapClusterPt_of_isCompact_sublevel`, `PaperLib.CompositeTrustRegion.tendsto_of_mapClusterPt_of_contDiffAt_hasLinearizedGrowth`.
- `PaperLib.CompositeTrustRegion.tendsto_compTrRatio_one_of_hasStrictFDerivAt`, `PaperLib.CompositeTrustRegion.tendsto_compTrRatio_one_of_contDiffAt`.
- `PaperLib.CompositeTrustRegion.exists_stationary_compTrRatio_const_counterexample_real`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Burke 1985](https://doi.org/10.1007/bf01584377), *Descent methods for composite nondifferentiable optimization problems*; [Burke 1991](https://doi.org/10.1137/0329054), *An Exact Penalization Viewpoint of Constrained Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Exact $\ell_1$ Penalization, Active-Count Equality, and Linearized Sharp Growth

`PaperLib.Optimization.TrustRegion.Composite.ExactPenaltyGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/Composite/ExactPenaltyGrowth.lean) · 25 public theorems · 6 definitions · 1,105 lines

Connection between smooth constrained nonlinear programs $\min \{ f(x) \mid h_i(x) = 0,\ g_j(x) \ge 0 \}$ (`Optimization.NonlinearProgram`) and the exact $\ell_1$-penalized composite objective `exactPenaltyPsi c ∘ exactPenaltyG P`:

- **Exact $\ell_1$ composite decomposition (`exactPenaltyG`, `exactPenaltyPsi`)**: agrees pointwise with `Optimization.l1Merit P.obj P.eqCon (fun j x ↦ -P.ineqCon j x) c`, coincides with `P.obj` on `P.feasibleSet`, and for `0 ≤ c` makes `exactPenaltyPsi c` convex and globally Lipschitz on the finite-index product codomain (for arbitrary real normed spaces `E`).
- **LICQ active-constraint counting and lower bound**: in finite dimension, `P.HasLICQ x` implies `Fintype.card ιEq + Set.ncard (P.activeSet x) ≤ Module.finrank ℝ E`; when the reverse inequality also holds, equality holds and the active derivative operator is a linear isomorphism yielding a uniform bound `m * ‖d‖ ≤ ∑ i, |D h_i x d| + ∑ j ∈ active, |D g_j x d|`.
- **Linearized sharp growth and sharp minima from KKT + LICQ + strict complementarity + full active count**: derives `PaperLib.CompositeTrustRegion.HasLinearizedGrowth` and `PaperLib.CompositeTrustRegion.HasSharpMinOn` for the exact $\ell_1$-penalized composite problem whenever penalty parameter `c > 0` exceeds `|μ i|` and `lam j`.
- **Han–Mangasarian exact penalty equivalence (Banach spaces)**: `IsLocalMin` of `exactPenaltyPsi c ∘ exactPenaltyG P` at a feasible point implies `IsLocalMinOn P.obj P.feasibleSet`, and conversely under strict differentiability, `HasLICQ`, unique KKT multipliers `(μ, lam)`, and `|μ i| < c`, `lam j < c`, any local minimizer on `P.feasibleSet` is a local minimizer of the exact $\ell_1$ penalty function.

**Main definitions**

- `PaperLib.CompositeTrustRegion.exactPenaltyG`: smooth inner mapping `z ↦ (P.obj z, (P.eqCon · z), (P.ineqCon · z))`.
- `PaperLib.CompositeTrustRegion.exactPenaltyPsi`: outer convex exact $\ell_1$ penalty map.

**Main results**

- `PaperLib.CompositeTrustRegion.exactPenaltyPsi_comp_exactPenaltyG`, `PaperLib.CompositeTrustRegion.exactPenaltyPsi_eq_obj_of_isFeasible`, `PaperLib.CompositeTrustRegion.exactPenaltyPsi_ge_obj`, `PaperLib.CompositeTrustRegion.convexOn_exactPenaltyPsi`, `PaperLib.CompositeTrustRegion.lipschitzWith_exactPenaltyPsi`, `PaperLib.CompositeTrustRegion.isLocallyLipschitzAt_exactPenaltyPsi`, `PaperLib.CompositeTrustRegion.hasFDerivAt_exactPenaltyG`, `PaperLib.CompositeTrustRegion.hasStrictFDerivAt_exactPenaltyG`, `PaperLib.CompositeTrustRegion.fderiv_exactPenaltyG`.
- `PaperLib.CompositeTrustRegion.card_eq_add_ncard_activeSet_le_finrank`, `PaperLib.CompositeTrustRegion.card_eq_add_ncard_activeSet_eq_finrank`, `PaperLib.CompositeTrustRegion.exists_pos_le_sum_abs_active_fderiv_of_hasLICQ`.
- `PaperLib.CompositeTrustRegion.hasLinearizedGrowth_exactPenalty_of_isKKTPoint`, `PaperLib.CompositeTrustRegion.hasSharpMinOn_exactPenalty_of_isKKTPoint`, `PaperLib.CompositeTrustRegion.hasSharpMinOn_l1Merit_of_isKKTPoint`.
- `PaperLib.CompositeTrustRegion.isLocalMinOn_of_isLocalMin_exactPenalty`, `PaperLib.CompositeTrustRegion.isLocalMin_exactPenalty_of_isLocalMinOn_hasLICQ`, `PaperLib.CompositeTrustRegion.isLocalMin_exactPenalty_of_isLocalMinOn_unique_kkt`.
- `PaperLib.CompositeTrustRegion.exists_exactPenalty_linearizedGrowth_fin2`, `PaperLib.CompositeTrustRegion.exists_not_hasLinearizedGrowth_deficit_active_fin2`, `PaperLib.CompositeTrustRegion.exists_exactPenalty_threshold_sharpness_real`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Han & Mangasarian 1979](https://doi.org/10.1007/bf01588250), *Exact penalty functions in nonlinear programming*; [Burke 1991](https://doi.org/10.1137/0329054), *An Exact Penalization Viewpoint of Constrained Optimization*; [Burke 1985](https://doi.org/10.1007/bf01584377), *Descent methods for composite nondifferentiable optimization problems*


### Q-Linear and Q-Superlinear Convergence Rates and Ostrowski's Theorem

`PaperLib.Optimization.TrustRegion.ConvergenceRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/ConvergenceRate.lean) · 46 public theorems · 2 definitions · 632 lines

Reusable Layer 3 infrastructure for sequence convergence rates and isolated-cluster-point convergence on pseudometric, metric, and normed additive groups:

- **Q-linear convergence** (`ConvergesQLinearlyTo`): ratio-free contraction `dist (x (l + 1)) xStar ≤ r * dist (x l) xStar` (`0 < r < 1`), avoiding Lean's totalized `a / 0 = 0` pitfall, with geometric tail bounds, error summability, and guarded quotients.
- **Q-superlinear convergence** (`ConvergesQSuperlinearlyTo`): contraction for every `r > 0`, vanishing-factor equivalence, unconditional/guarded quotients, and Q-quadratic criterion.
- **Ostrowski's isolated cluster-point theorem**: local convergence to a cluster point `xStar` isolated in a compact `closedBall xStar r` (`r > 0`) under vanishing steps `dist (x (l + 1)) (x l) → 0` (no global boundedness), plus `ProperSpace` and `NormedAddCommGroup` corollaries.
- **Sharpness witnesses** on `ℝ`: geometric `q ^ n` (`(1 / 2) ^ n`), superlinear `(1 / 2) ^ (n ^ 2)`, sublinear harmonic `1 / (n + 1)`, alternating `0`/`1` division trap, and alternating `(-1) ^ n` Ostrowski step-shrinking counterexample.

**Main declarations**

- `ConvergesQLinearlyTo`, `convergesQLinearlyTo_def`, `convergesQLinearlyTo_iff`, `ConvergesQLinearlyTo.mono_rate`, `ConvergesQLinearlyTo.eventually_dist_zero_imp`, `convergesQLinearlyTo_congr`, `dist_le_pow_mul_of_forall_ge`, `ConvergesQLinearlyTo.exists_geometric_tail_bound`, `ConvergesQLinearlyTo.tendsto_dist_zero`, `ConvergesQLinearlyTo.tendsto`, `ConvergesQLinearlyTo.summable_dist`, `ConvergesQLinearlyTo.unique_limit`, `convergesQLinearlyTo_iff_dist_div_le`, `convergesQLinearlyTo_iff_exists_div_le`, `convergesQLinearlyTo_iff_div_le_of_eventually_ne`.
- `ConvergesQSuperlinearlyTo`, `convergesQSuperlinearlyTo_def`, `convergesQSuperlinearlyTo_iff`, `ConvergesQSuperlinearlyTo.convergesQLinearlyTo`, `ConvergesQSuperlinearlyTo.tendsto`, `ConvergesQSuperlinearlyTo.unique_limit`, `convergesQSuperlinearlyTo_congr`, `ConvergesQSuperlinearlyTo.tendsto_dist_div_zero`, `convergesQSuperlinearlyTo_of_eventually_le_mul`, `convergesQSuperlinearlyTo_iff_tendsto_dist_div_of_guard`, `convergesQSuperlinearlyTo_iff_exists_tendsto_zero`, `convergesQSuperlinearlyTo_iff_tendsto_dist_div`, `convergesQSuperlinearlyTo_iff_tendsto_div`, `convergesQSuperlinearlyTo_iff_tendsto_norm_div`, `convergesQSuperlinearlyTo_of_eventually_le_mul_sq`.
- `eventually_mem_ball_of_isolated_mapClusterPt`, `tendsto_of_isolated_mapClusterPt_of_tendsto_dist_succ`, `tendsto_of_isolated_mapClusterPt_properSpace`, `tendsto_of_isolated_mapClusterPt_of_tendsto_norm_sub_succ`, `tendsto_of_isolated_mapClusterPt_normed_properSpace`.
- `convergesQLinearlyTo_pow_iff`, `not_convergesQSuperlinearlyTo_pow`, `convergesQLinearlyTo_half_pow`, `not_convergesQSuperlinearlyTo_half_pow`, `convergesQSuperlinearlyTo_half_pow_sq`, `tendsto_harmonic_zero`, `not_convergesQLinearlyTo_harmonic`, `alternating_zero_one_div_eq_zero`, `not_convergesQLinearlyTo_alternating_zero_one`, `mapClusterPt_one_neg_one_pow`, `isolated_mapClusterPt_neg_one_pow`, `not_tendsto_neg_one_pow_one`, `exists_ostrowski_step_sharpness_witness`.

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*


### Gradient Descent Subsolver for Cubic Regularization and Uniform Sphere Anti-Concentration

`PaperLib.Optimization.TrustRegion.CubicGradDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/CubicGradDescent.lean) · 21 public theorems · 5 definitions · 1,376 lines

Gradient descent analysis on cubic-regularized quadratic models (Carmon and Duchi 2019; Tripuraneni, Stern, Jin, Regier, and Jordan 2018), together with quantitative small-ball anti-concentration for linear observables on the uniform sphere in dimension `d ≥ 2`:

- **Gradient descent recursion & Cauchy step**: `Optimization.cubicGdStep`, `Optimization.cubicGdIter`, `Optimization.cubicCauchyRadius`, `Optimization.cubicCauchyStep`, and exact model-value / large-gradient radius lower bounds.
- **Carmon–Duchi invariants**: ball confinement `‖s_k‖ ≤ ‖sStar‖`, positive alignment `0 ≤ ⟪s_k, sStar⟫_ℝ`, per-step decrease, objective antitonicity, and monotonicity along any minimum eigenvector direction starting from `s_0 = 0` under `η * (‖H‖ + M * ‖sStar‖) ≤ 1 / 4`.
- **Star-convexity and unified convergence rate**: `Optimization.inner_cubicModelGrad_sub_isMinOn_ge`, two-phase `2 * γ * ‖sStar‖ ^ 2` convergence `Optimization.cubicModel_cubicGdIter_sub_min_le`, and `O(B / (η * ε ^ 2))` gradient stationarity `Optimization.exists_cubicGdIter_norm_grad_le`.
- **Uniform sphere anti-concentration**: `Optimization.uniformSphereMeasure_abs_inner_sub_le` bounding the probability of `|⟪v, u⟫_ℝ - a| < δ ^ 2 / (2 * √d)` by `ENNReal.ofReal δ`.
- **Non-vacuity witnesses**: `Optimization.exists_cubicGdIter_euclideanTwo_witness` and `Optimization.uniformSphereMeasure_abs_inner_sub_le_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`cubicGdStep`, `cubicGdStep_def`, `cubicGdIter`, `cubicGdIter_def`, `cubicGdIter_zero`, `cubicGdIter_succ`, `cubicCauchyRadius`, `cubicCauchyRadius_def`, `cubicCauchyStep`, `cubicCauchyStep_def`, `cubicCauchyRadius_pos`, `norm_cubicCauchyStep`, `cubicModel_cubicCauchyStep_eq`, `cubicCauchyRadius_ge_of_norm_ge`, `norm_cubicGdIter_le`, `inner_cubicGdIter_isMinOn_nonneg`, `cubicModel_cubicGdIter_succ_le`, `cubicModel_cubicGdIter_antitone`, `cubicGdIter_minEig_mono`, `inner_cubicModelGrad_sub_isMinOn_ge`, `cubicModel_cubicGdIter_sub_min_le`, `exists_cubicGdIter_norm_grad_le`, `uniformSphereMeasure_abs_inner_sub_le`, `exists_cubicGdIter_euclideanTwo_witness`, `uniformSphereMeasure_abs_inner_sub_le_witness`

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Carmon & Duchi 2019](https://doi.org/10.1137/17m1113898), *Gradient Descent Finds the Cubic-Regularized Nonconvex Newton Step*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Cartis, Gould & Toint 2009](https://doi.org/10.1007/s10107-009-0286-5), *Adaptive cubic regularisation methods for unconstrained optimization. Part I: motivation, convergence and numerical results*


### Cubic Uniform Convexity and Cubic-Linear Proximal Subproblems

`PaperLib.Optimization.TrustRegion.CubicProximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/CubicProximal.lean) · 28 public theorems · 3 definitions · 720 lines

Reusable theory on arbitrary real inner product and Hilbert spaces covering cubic uniform convexity of the cubed norm (Nesterov's inequality for degree `p = 3`), Fréchet differentiability, gradients, and global convexity of shifted cubic regularizers `x ↦ 8 * M * ‖x - x₀‖ ^ 3`, closed-form minimization of cubic-plus-affine estimating sequence functions via `Optimization.cubicLinearMinimizer`, the exact closed-form lower bound on `4 * M * ‖y‖ ^ 3 + ⟪g, y⟫_ℝ`, and concrete positive and negative sharpness witnesses on `EuclideanSpace ℝ (Fin 2)`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Optimization.cubicLinearMinimizer`: closed-form global minimizer `x₀ - Real.sqrt (1 / (24 * M * ‖s‖)) • s` of `x ↦ 8 * M * ‖x - x₀‖ ^ 3 + c + ⟪s, x⟫_ℝ` (defaulting to `x₀` when `s = 0` or `M ≤ 0`).

**Main results**

- **Cubic uniform convexity and calculus**: `Optimization.norm_cube_uniform_convex`, `Optimization.mul_norm_sub_cube_uniform_convex`, `Optimization.hasFDerivAt_mul_norm_sub_cube`, `Optimization.fderiv_mul_norm_sub_cube`, `Optimization.convexOn_mul_norm_sub_cube`, `Optimization.hasGradientAt_mul_norm_sub_cube`, `Optimization.gradient_mul_norm_sub_cube`.
- **Cubic-linear minimization**: `Optimization.cubicLinearMinimizer_def`, `Optimization.cubicLinearMinimizer_zero_right`, `Optimization.cubicLinearMinimizer_of_nonpos`, `Optimization.cubicLinearMinimizer_zero_left`, `Optimization.cubicLinearMinimizer_sub`, `Optimization.norm_cubicLinearMinimizer_sub`, `Optimization.cubicLinearMinimizer_grad_eq`, `Optimization.cubicLinearMinimizer_add_quad_le`, `Optimization.cubicLinearMinimizer_isMinOn`, `Optimization.cubicLinearMinimizer_unique`, `Optimization.cubicLinearMinimizer_isMinOn_iff`, `Optimization.existsUnique_isMinOn_cubicLinear`.
- **Cubic estimating lower bound**: `Optimization.neg_rpow_div_le_four_mul_norm_cube_add_inner`, `Optimization.four_mul_norm_cube_add_inner_neg_sqrt_eq`, `Optimization.exists_eq_four_mul_norm_cube_add_inner`, `Optimization.isMinOn_four_mul_norm_cube_add_inner`.
- **Concrete `EuclideanSpace ℝ (Fin 2)` witnesses**: `Optimization.exists_norm_cube_uniform_convex_witness`, `Optimization.exists_cubicLinearMinimizer_optimality_witness`, `Optimization.exists_cubic_lower_bound_neg_M_counterexample`, `Optimization.exists_cubic_coeff_five_counterexample`, `Optimization.exists_cubic_est_seq_coeff_three_counterexample`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Nesterov 2007](https://doi.org/10.1007/s10107-006-0089-x), *Accelerating the cubic regularization of Newton's method on convex problems*; [Doikov & Nesterov 2021](https://doi.org/10.1007/s10957-021-01838-7), *Minimizing Uniformly Convex Functions by Cubic Regularization of Newton Method*


### Cubic-Regularized Quadratic Subproblem and Cubic Partial-Sum Inequality

`PaperLib.Optimization.TrustRegion.CubicSubproblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/CubicSubproblem.lean) · 23 public theorems · 2 definitions · 920 lines

Cubic-regularized quadratic models on real inner product spaces, following Nesterov and Polyak (2006), together with the discrete cubic partial-sum inequality of Doikov, Chayti, and Jaggi (2023):

- **Cubic model and gradient (`Optimization.cubicRegModel`, `Optimization.cubicModelGrad`)**: for `g : E`, `H : E →L[ℝ] E`, and `M : ℝ`, the cubic-regularized quadratic objective `m(s) = ⟪g, s⟫_ℝ + (1 / 2) * ⟪H s, s⟫_ℝ + (M / 6) * ‖s‖ ^ 3` and its Riesz gradient `∇m(s) = g + H s + (M / 2 * ‖s‖) • s`. We establish global Fréchet differentiability (including at the origin `s = 0`), continuity, ball-restricted Lipschitz continuity of the gradient with constant `‖H‖ + M * R`, and the corresponding quadratic smoothness upper bound on balls.
- **Global minimizer existence (`Optimization.exists_isMinOn_cubicModel`)**: on any finite-dimensional real inner product space, strict positivity `0 < M` yields coercivity and existence of a global minimizer on `Set.univ`.
- **Nesterov–Polyak optimality characterization & exact suboptimality identity**: for symmetric `H`, every global minimizer `sStar` satisfies first-order stationarity `cubicModelGrad g H M sStar = 0`, the exact suboptimality identity `m(s) - m(sStar) = (1 / 2) * (⟪H (s - sStar), s - sStar⟫_ℝ + (M / 2 * ‖sStar‖) * ‖s - sStar‖ ^ 2)` `+ (M / 12) * (‖sStar‖ - ‖s‖) ^ 2 * (‖sStar‖ + 2 * ‖s‖)`, the shifted positive semidefiniteness condition `0 ≤ ⟪H v, v⟫_ℝ + (M / 2 * ‖sStar‖) * ‖v‖ ^ 2`, the model decrease bound `m(sStar) ≤ -(M / 12) * ‖sStar‖ ^ 3`, and (for `0 < M`) the explicit step-norm bound `‖sStar‖ ≤ ‖H‖ / M + √((‖H‖ / M) ^ 2 + 2 * ‖g‖ / M)`. For `0 ≤ M`, first-order stationarity together with shifted positive semidefiniteness is both necessary and sufficient for global optimality (`Optimization.isMinOn_cubicModel_iff`).
- **Cubic partial-sum inequalities (`Optimization.sum_cube_partial_sum_le`, `Optimization.sum_cube_range_partial_sum_le`)**: for nonnegative real sequences `r : ℕ → ℝ`, both the `1`-indexed and `0`-indexed sums of cubed partial sums are bounded by `(m ^ 3 / 3)` times the sum of cubes.
- **Non-vacuity and sharpness witnesses**: a two-dimensional non-convex witness on `EuclideanSpace ℝ (Fin 2)` with indefinite diagonal Hessian `diag(-1, 2)` and nonzero gradient, a one-dimensional sharpness witness attaining exact equality in the `-(M / 12) * ‖sStar‖ ^ 3` decrease bound, and a concrete `m = 3` witness for the cubic partial-sum inequality.

**Main declarations**

- **Model, gradient, and calculus**: `Optimization.cubicRegModel`, `Optimization.cubicRegModel_def`, `Optimization.cubicRegModel_zero`, `Optimization.cubicModel_smul`, `Optimization.cubicModelGrad`, `Optimization.cubicModelGrad_def`, `Optimization.cubicModelGrad_zero`, `Optimization.hasFDerivAt_cubicModel`, `Optimization.continuous_cubicModel`, `Optimization.differentiable_cubicModel`, `Optimization.norm_cubicModelGrad_sub_le`, `Optimization.cubicModel_le_of_ball`.
- **Existence and Nesterov–Polyak optimality**: `Optimization.exists_isMinOn_cubicModel`, `Optimization.cubicModelGrad_eq_zero_of_isMinOn`, `Optimization.cubicModel_sub_eq_of_cubicModelGrad_eq_zero`, `Optimization.cubicModel_sub_min_eq`, `Optimization.inner_hess_add_half_mul_norm_nonneg_of_isMinOn`, `Optimization.isMinOn_cubicModel_iff`, `Optimization.cubicModel_le_neg_div_twelve_of_isMinOn`, `Optimization.norm_isMinOn_cubicModel_le`.
- **Cubic partial-sum inequalities**: `Optimization.sum_cube_partial_sum_le`, `Optimization.sum_cube_range_partial_sum_le`.
- **Non-vacuity and sharpness witnesses**: `Optimization.exists_nontrivial_cubicModel_euclideanTwo_witness`, `Optimization.cubicModel_sharp_neg_div_twelve_witness`, `Optimization.sum_cube_partial_sum_concrete_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Cartis, Gould & Toint 2009](https://doi.org/10.1007/s10107-009-0286-5), *Adaptive cubic regularisation methods for unconstrained optimization. Part I: motivation, convergence and numerical results*; [Carmon & Duchi 2019](https://doi.org/10.1137/17m1113898), *Gradient Descent Finds the Cubic-Regularized Nonconvex Newton Step*


### Damped Least-Squares Subproblems and Subspace-Galerkin Bounds

`PaperLib.Optimization.TrustRegion.DampedSubproblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/DampedSubproblem.lean) · 75 public theorems · 7 definitions · 914 lines

Hilbert-space theory of Levenberg--Marquardt and regularized Gauss--Newton local subproblems, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Damped Gram operator, quadratic objective, least-squares model, and Galerkin stationarity**: damped Gram operator `PaperLib.Optimization.dampedGram` ($J^* J + \gamma I_X$), damped quadratic subproblem objective `PaperLib.Optimization.dampedQuadObj`, damped linear least-squares model `PaperLib.Optimization.dampedLSModel`, and subspace-Galerkin stationarity predicate `PaperLib.Optimization.IsSubspaceGalerkinStationary`.
2. **Symmetry, quadratic decomposition, coercivity, and Lax--Milgram invertibility**: self-adjointness and diagonal quadratic identity for `PaperLib.Optimization.dampedGram`, exact constant-plus-quadratic decomposition of `PaperLib.Optimization.dampedLSModel`, $\gamma$-coercivity and operator-norm bounds, and the topological linear isomorphism `PaperLib.Optimization.dampedGramEquiv` with inverse norm bound $\gamma^{-1}$.
3. **Cauchy step and fraction-of-Cauchy decrease**: explicit one-dimensional minimizer `PaperLib.Optimization.lmCauchyStep` over $\mathrm{span}_{\mathbb{R}}\{g\}$, step-norm and scaled-residual bounds, exact objective reduction formula, and the Cauchy sufficient-decrease inequality.
4. **Subspace-Galerkin existence, uniqueness, step-norm, scaled-residual, and decrease bounds**: exact quadratic expansion around arbitrary subspace-Galerkin stationary points without subspace completeness, existence and unique global minimization via `PaperLib.Optimization.galerkinSol` on complete subspaces (plus $V = \top$), universal step-norm and energy identities on arbitrary subspaces, and scaled-residual and Cauchy-decrease bounds when $g \in V$ (plus least-squares model corollaries when $J^* r \in V$).
5. **Sharpness counterexamples and `[Nontrivial]` separation witnesses**: concrete counterexamples showing that fraction-of-Cauchy decrease alone fails both the step-norm and scaled-residual bounds (`PaperLib.Optimization.exists_cauchyDecrease_not_step_or_residual_bound`), that omitting $g \in V$ invalidates the scaled-residual and Cauchy-decrease bounds even for the exact subspace-Galerkin minimizer (`PaperLib.Optimization.exists_galerkin_grad_not_mem_fails_residual_bound`), and positive/negative separation for `PaperLib.Optimization.IsSubspaceGalerkinStationary` (`PaperLib.Optimization.exists_isSubspaceGalerkinStationary_separation`).

**Main definitions**

- `PaperLib.Optimization.dampedQuadObj`: damped quadratic objective `⟪g, d⟫_ℝ + (1 / 2) * ⟪(H + γ • id) d, d⟫_ℝ`.
- `PaperLib.Optimization.IsSubspaceGalerkinStationary`: subspace-Galerkin stationarity predicate on a linear subspace `V : Submodule ℝ X`.
- `PaperLib.Optimization.dampedLSModel`: damped linear least-squares model `(1 / 2) * ‖r + J d‖ ^ 2 + (γ / 2) * ‖d‖ ^ 2`.
- `PaperLib.Optimization.lmCauchyStep`: explicit Cauchy step along `-g`.
- `PaperLib.Optimization.dampedGram`: damped Gram operator `J^* J + γ I_X`.
- `PaperLib.Optimization.dampedGramEquiv`: topological linear isomorphism `X ≃L[ℝ] X` induced by `dampedGram J γ` for `0 < γ`.
- `PaperLib.Optimization.galerkinSol`: unique subspace-Galerkin stationary point on a complete subspace `V`.

**Main results**

- `PaperLib.Optimization.dampedLSModel_eq_add_dampedQuadObj`, `PaperLib.Optimization.dampedLSModel_zero_sub`: exact constant-plus-quadratic decomposition and model reduction identity for `dampedLSModel`.
- `PaperLib.Optimization.isSymmetric_dampedGram`, `PaperLib.Optimization.adjoint_dampedGram`, `PaperLib.Optimization.mul_norm_sq_le_inner_dampedGram`, `PaperLib.Optimization.norm_dampedGram_le`, `PaperLib.Optimization.norm_dampedGramEquiv_symm_le`: self-adjointness, $\gamma$-coercivity, and inverse operator-norm bound $\gamma^{-1}$.
- `PaperLib.Optimization.isSubspaceGalerkinStationary_lmCauchyStep`, `PaperLib.Optimization.norm_lmCauchyStep_le`, `PaperLib.Optimization.norm_smul_lmCauchyStep_add_le`, `PaperLib.Optimization.cauchy_decrease_lmCauchyStep`: optimality and decrease bounds for the Cauchy step.
- `PaperLib.Optimization.dampedQuadObj_sub_of_isSubspaceGalerkinStationary`, `PaperLib.Optimization.existsUnique_isSubspaceGalerkinStationary`, `PaperLib.Optimization.norm_le_div_of_isSubspaceGalerkinStationary`, `PaperLib.Optimization.norm_smul_add_le_div_of_isSubspaceGalerkinStationary`, `PaperLib.Optimization.cauchy_decrease_of_isSubspaceGalerkinStationary`, `PaperLib.Optimization.dampedLSModel_galerkin_bounds`: subspace-Galerkin uniqueness, existence, step-norm, scaled-residual, and Cauchy-decrease bounds.
- `PaperLib.Optimization.exists_cauchyDecrease_not_step_or_residual_bound`, `PaperLib.Optimization.exists_galerkin_grad_not_mem_fails_residual_bound`, `PaperLib.Optimization.exists_isSubspaceGalerkinStationary_separation`: sharpness counterexamples and separation witnesses.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Levenberg 1944](https://doi.org/10.1090/qam/10666), *A method for the solution of certain non-linear problems in least squares*; [Marquardt 1963](https://doi.org/10.1137/0111030), *An Algorithm for Least-Squares Estimation of Nonlinear Parameters*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*


### Polyhedral Active-Face Identification and Projected-Ray Face Retention

`PaperLib.Optimization.TrustRegion.FaceIdentification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/FaceIdentification.lean) · 37 public theorems · 0 definitions · 933 lines

Hilbert-space and finite-dimensional theory of Burke–Moré active-face identification and projected-ray face retention on convex polyhedra `PolyhedralRep H`, built directly on `Optimization.PolyhedralRep`, `Optimization.normalCone`, `Optimization.normalConeOrthogonal`, `Optimization.IsNonDegenerateCriticalPoint`, `Optimization.metricProj`, and `Optimization.projectedGradient`:

1. **Face geometry & inactive margin**: orthogonality of active-face displacements to `normalCone`, intrinsic-interior and subspace-plus-inactive characterizations of `R.activeFace xStar`, positive radius `δ > 0` keeping inactive constraints strict, finite-dimensional Farkas/orthogonal identities, and local affine projection `metricProj_activeFace_eq_starProjection_near`.
2. **Normal-cone interior margin & linearization**: relative-interior balls in `normalCone Ω xStar` and `intrinsicInterior ℝ (normalCone Ω xStar)`, plus `-V.starProjection g` linearization of `projectedGradient` on `intrinsicInterior ℝ (R.activeFace xStar)` near `gStar`.
3. **Burke–Moré active-face identification**: normal-cone separation via finite powerset minimization over realizable proper subsets of `R.activeConstraints xStar` (no compactness or subsequences), uniform `ε > 0` identification, and filter/sequence corollaries.
4. **Projected-ray retention & off-face identification**: on-face retention for `t ∈ Set.Icc 0 αMax` (matching `metricProj (R.activeFace xStar)` and `x - t • V.starProjection g`), off-face identification for `t ∈ Set.Icc αMin αMax` (`0 < αMin ≤ αMax`), and filter/sequence corollaries.
5. **Witnesses** on `EuclideanSpace ℝ (Fin 2)` and `ℝ`: edge midpoint on `unitBox = [0, 1]²`, degeneracy counterexample on `[0, 1]` (`gStar = 0`), and `t = 0` sharpness witness (`gStar = 1`).

**Main declarations**

- **Face geometry & inactive margin**: `mem_normalCone_iff_of_mem_intrinsicInterior`, `sub_mem_normalConeOrthogonal_of_mem_intrinsicInterior`, `sub_mem_normalConeOrthogonal_of_mem_activeFace`, `mem_normalCone_of_mem_activeConstraints`, `inner_eq_zero_of_mem_normalConeOrthogonal`, `mem_intrinsicInterior_activeFace_iff`, `mem_activeFace_iff_sub_mem_normalConeOrthogonal_and_inactive`, `mem_intrinsicInterior_activeFace_iff_sub_mem_normalConeOrthogonal`, `exists_pos_inactive_strict_of_norm_sub_lt`, `exists_pos_activeConstraints_subset_of_norm_sub_lt`, `exists_pos_mem_intrinsicInterior_activeFace_of_mem`, `exists_pos_mem_intrinsicInterior_activeFace_of_sub_mem`, `normalConeOrthogonal_orthogonal`, `span_normalCone_eq_span_activeNormals`, `normalConeOrthogonal_eq_active_orth`, `mem_normalConeOrthogonal_iff_forall_active`, `metricProj_activeFace_eq_add_starProjection_of_mem`, `metricProj_activeFace_eq_starProjection_near`.
- **Normal-cone interior margin & linearization**: `exists_pos_ball_span_subset_intrinsicInterior_normalCone`, `exists_pos_ball_span_subset_normalCone`, `exists_pos_starProjection_orthogonal_mem_normalCone`, `projectedGradient_eq_neg_starProjection_of_mem_normalCone`, `projectedGradient_eq_neg_starProjection_of_mem_intrinsicInterior`, `exists_pos_projectedGradient_eq_neg_starProjection`.
- **Active-face identification**: `exists_eps_mem_intrinsicInterior_activeFace_of_normalCone`, `exists_eps_mem_intrinsicInterior_activeFace_of_norm_projectedGradient_lt`, `eventually_mem_intrinsicInterior_activeFace_of_tendsto_projectedGradient`, `eventually_activeConstraints_eq_of_tendsto_projectedGradient`, `eventually_projectedGradient_eq_neg_starProjection_of_tendsto`.
- **Projected-ray retention & off-face identification**: `metricProj_sub_smul_eq_self_of_neg_mem_normalCone`, `exists_eps_metricProj_mem_intrinsicInterior_of_mem_activeFace`, `exists_eps_metricProj_mem_intrinsicInterior_of_mem_Icc`, `eventually_metricProj_mem_intrinsicInterior_of_mem_activeFace`, `eventually_metricProj_mem_intrinsicInterior_of_Icc`.
- **Witnesses**: `unitBox_edge_faceIdentification_witness`, `degenerate_unitInterval_fails_faceIdentification_witness`, `offFace_zero_step_fails_retention_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Burke & Moré 1988](https://doi.org/10.1137/0725068), *On the Identification of Active Constraints*; [Burke 1990](https://doi.org/10.1137/0727064), *On the Identification of Active Constraints II: The Nonconvex Case*; [Calamai & Moré 1987](https://doi.org/10.1007/bf02592073), *Projected gradient methods for linearly constrained problems*


### General Indefinite Trust-Region Subproblem KKT and Rayleigh Eigenvalue Bounds

`PaperLib.Optimization.TrustRegion.GeneralSubproblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/GeneralSubproblem.lean) · 34 public theorems · 3 definitions · 895 lines

Flags: 1 formalization caveat

Hilbert-space and Euclidean matrix theory of the general (possibly indefinite) trust-region ball subproblem `min_{‖d‖ ≤ Δ} ⟪g, d⟫ + (1 / 2) ⟪d, H d⟫` on real inner product spaces and Euclidean coordinates, extending `PaperLib.Optimization.TrustRegion.MoreSorensen` beyond positive definite curvatures:

- **Hilbert-space symmetric KKT (`Optimization.IsSymmTrBallKKT`)**: full KKT characterization `0 ≤ lam`, `(H + lam • id) d = -g`, `‖d‖ ≤ Δ`, complementarity `lam * (‖d‖ - Δ) = 0`, and positive semidefiniteness `∀ v, 0 ≤ ⟪(H + lam • id) v, v⟫_ℝ`.
- **Excess identity, sufficiency, necessity, and existence**: algebraic excess expansion (`quadraticModel_sub_eq_of_isSymmTrBallKKT`), KKT sufficiency (`quadraticModel_le_of_isSymmTrBallKKT`), predicted-decrease identity (`quadraticModel_neg_eq_of_isSymmTrBallKKT`), lower-curvature step bound (`norm_le_div_of_isSymmTrBallKKT`), full necessity-and-sufficiency equivalence on arbitrary real inner product spaces (`isMinOn_quadraticModel_iff_exists_isSymmTrBallKKT`), and compact-ball existence in finite dimensions (`exists_isSymmTrBallKKT`).
- **Indefinite matrix KKT (`Optimization.IsGeneralTrBallKKT`)**: matrix KKT condition `IsTrBallKKT B c Δ z lam ∧ (B + lam • 1).PosSemidef`, Euclidean operator bridge, and full existence/equivalence for symmetric matrices.
- **Variational smallest Rayleigh eigenvalue (`Optimization.minRayleigh`)**: Rayleigh lower bounds, additive shift invariance, Lipschitz stability in operator norm, finite-dimensional unit eigenvector attainment, and exact identification with `Matrix.minEigenvalue`.

**Main declarations**

- `Optimization.IsSymmTrBallKKT`, `Optimization.isSymmTrBallKKT_def`, `Optimization.isSymmTrBallKKT_iff`, `Optimization.quadraticModel_sub_eq_of_isSymmTrBallKKT`, `Optimization.quadraticModel_le_of_isSymmTrBallKKT`, `Optimization.quadraticModel_neg_eq_of_isSymmTrBallKKT`, `Optimization.norm_le_div_of_isSymmTrBallKKT`, `Optimization.isMinOn_quadraticModel_iff_exists_isSymmTrBallKKT`, `Optimization.exists_isMinOn_quadraticModel_closedBall`, `Optimization.exists_isSymmTrBallKKT`.
- `Optimization.IsGeneralTrBallKKT`, `Optimization.isGeneralTrBallKKT_def`, `Optimization.isGeneralTrBallKKT_iff`, `Optimization.isGeneralTrBallKKT_iff_isSymmTrBallKKT`, `Optimization.trQuadModel_le_of_isGeneralTrBallKKT`, `Optimization.trPredDec_eq_of_isGeneralTrBallKKT`, `Optimization.trPredDec_nonneg_of_isGeneralTrBallKKT`, `Optimization.isMinOn_trQuadModel_iff_exists_isGeneralTrBallKKT`, `Optimization.exists_isGeneralTrBallKKT`.
- `Optimization.minRayleigh`, `Optimization.minRayleigh_def`, `Optimization.minRayleigh_le_inner`, `Optimization.minRayleigh_mul_norm_sq_le`, `Optimization.le_minRayleigh_iff`, `Optimization.minRayleigh_nonneg_iff`, `Optimization.minRayleigh_add_smul_id`, `Optimization.abs_minRayleigh_sub_le`, `Optimization.exists_unit_eigenvector_eq_minRayleigh`, `Optimization.minRayleigh_toEuclideanCLM`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Fletcher 2000](https://doi.org/10.1002/9781118723203), *Practical Methods of Optimization*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*


### Global Convergence of Trust-Region and Levenberg–Marquardt Methods

`PaperLib.Optimization.TrustRegion.GlobalConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/GlobalConvergence.lean) · 53 public theorems · 3 definitions · 1,489 lines

Global first-order convergence theory for trust-region algorithms with Cauchy-decrease steps and nonlinear least-squares / Levenberg–Marquardt optimization (Nocedal & Wright, *Numerical Optimization*, Ch. 4 and Ch. 10) on normed, inner product, and Hilbert spaces, under standard Lean axioms.

**Main declarations**

- **Predicted decrease & descent**: `Optimization.trustRegionPred`, `Optimization.trustRegionRatio`, `Optimization.half_norm_mul_min_le_trustRegionPred_of_isCauchyDecrease`, `Optimization.abs_sub_sub_inner_le_half_of_hasFDerivAt`, `Optimization.abs_sub_quadraticModel_le_half_add_opNorm_of_hasFDerivAt`.
- **Trust-region global convergence**: `Optimization.IsTrustRegionSequence`, `Optimization.isTrustRegionSequence_of_isCauchyDecrease_of_ratio`, `Optimization.liminf_norm_grad_eq_zero_of_trustRegion` (Thm. 4.5), `Optimization.tendsto_norm_grad_zero_of_trustRegion` (Thm. 4.6), `Optimization.tendsto_norm_grad_zero_of_trustRegion_sublevel`, `Optimization.clusterSet_nonempty_compact_stationary_of_trustRegion_sublevel`, `Optimization.tendsto_iterate_of_trustRegion_posDef_hessian`, `Optimization.tendsto_norm_grad_zero_of_not_summable_radius`.
- **Levenberg–Marquardt & least-squares**: `Optimization.hasGradientAt_half_norm_sq_comp`, `Optimization.isCauchyDecrease_of_levenbergMarquardt_kkt`, `Optimization.lipschitzOnWith_adjoint_fderiv_apply_of_isBounded`, `Optimization.tendsto_adjoint_fderiv_apply_residual_zero` (Thm. 10.3), `Optimization.tendsto_transpose_mulVec_residual_zero`.
- **Witnesses & counterexamples**: `Optimization.trustRegion_cauchy_quadratic_witness`, `Optimization.levenbergMarquardt_nonlinear_leastSquares_witness`, `Optimization.trustRegion_geometric_radius_collapse_counterexample`, `Optimization.trustRegion_unbounded_sublevel_counterexample`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*; [Levenberg 1944](https://doi.org/10.1090/qam/10666), *A method for the solution of certain non-linear problems in least squares*; [Marquardt 1963](https://doi.org/10.1137/0111030), *An Algorithm for Least-Squares Estimation of Nonlinear Parameters*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*


### Self-Adjoint Indefinite Trust-Region Subproblems, Hölder Taylor Bounds, and Coercive Inverses

`PaperLib.Optimization.TrustRegion.IndefiniteSubproblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/IndefiniteSubproblem.lean) · 43 public theorems · 4 definitions · 1,131 lines

Karush–Kuhn–Tucker (Gay–Sorensen) optimality theory for possibly indefinite self-adjoint quadratic trust-region subproblems on real inner product spaces, fractional Cauchy-point model decrease, sharp first- and second-order Taylor remainder bounds under Hölder-continuous Hessians on real Hilbert spaces, and Lax–Milgram coercive operator invertibility via `ContinuousLinearMap.inverse`.

**Main declarations**

- **Gay–Sorensen trust-region KKT characterization**: `Optimization.IsSymmBallKKT`, `Optimization.isSymmBallKKT_def`, `Optimization.isSymmBallKKT_iff`, `Optimization.IsSymmBallKKT.norm_le`, `Optimization.IsSymmBallKKT.radius_nonneg`, `Optimization.IsSymmBallKKT.lam_nonneg`, `Optimization.IsSymmBallKKT.stationarity`, `Optimization.IsSymmBallKKT.compl`, `Optimization.IsSymmBallKKT.shifted_posSemidef`, `Optimization.IsSymmBallKKT.norm_eq_of_pos`, `Optimization.IsSymmBallKKT.lam_eq_zero_of_lt`, `Optimization.IsSymmBallKKT.lam_mul_norm_sq_eq`, `Optimization.IsSymmBallKKT.grad_add_apply_eq`, `Optimization.IsSymmBallKKT.norm_grad_add_apply_eq`, `Optimization.quadraticModel_sub_eq_of_isSymmBallKKT`, `Optimization.quadraticModel_le_of_isSymmBallKKT`, `Optimization.quadraticModel_self_sub_eq_of_isSymmBallKKT`, `Optimization.half_lam_mul_norm_sq_le_sub_quadraticModel_of_isSymmBallKKT`, `Optimization.isMinOn_closedBall_quadraticModel_iff_exists_isSymmBallKKT`, `Optimization.isMinOn_norm_le_quadraticModel_iff_exists_isSymmBallKKT`, `Optimization.isMinOn_univ_quadraticModel_of_isMinOn_closedBall_of_lt`, `Optimization.exists_isMinOn_closedBall_quadraticModel`, `Optimization.exists_isSymmBallKKT`.
- **Fractional Cauchy decrease**: `Optimization.sub_quadraticModel_ge_of_isCauchyDecrease`, `Optimization.sub_quadraticModel_cauchyPoint_ge`.
- **Sharp Hölder-Hessian Taylor remainder bounds**: `Optimization.norm_grad_sub_gradHessian_le_of_holderOn`, `Optimization.abs_sub_quadraticModel_gradHessian_le_of_holderOn`, `Optimization.norm_grad_sub_gradHessian_le_of_holder`, `Optimization.abs_sub_quadraticModel_gradHessian_le_of_holder`, `Optimization.abs_sub_quadraticModel_zero_gradHessian_le_of_holder`.
- **Coercive operator invertibility (`ContinuousLinearMap.inverse`)**: `Optimization.norm_mul_le_norm_apply_of_coercive`, `Optimization.isUnit_of_coercive`, `Optimization.isInvertible_of_coercive`, `Optimization.exists_continuousLinearEquiv_of_coercive`, `Optimization.comp_inverse_of_coercive`, `Optimization.apply_inverse_of_coercive`, `Optimization.inverse_comp_of_coercive`, `Optimization.inverse_apply_of_coercive`, `Optimization.norm_inverse_apply_le_of_coercive`, `Optimization.norm_inverse_le_of_coercive`.
- **Concrete witnesses**: `Optimization.indefinite_hardCase_isSymmBallKKT_witness`, `Optimization.not_isMinOn_of_shifted_indefinite_witness`, `Optimization.cubic_holder_taylor_sharpness_witness`, `Optimization.coercive_inverse_sharpness_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Fletcher 2000](https://doi.org/10.1002/9781118723203), *Practical Methods of Optimization*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Cartis, Gould & Toint 2009](https://doi.org/10.1007/s10107-009-0286-5), *Adaptive cubic regularisation methods for unconstrained optimization. Part I: motivation, convergence and numerical results*


### Globally Convergent Trust-Region Methods with Inexact Gradients

`PaperLib.Optimization.TrustRegion.InexactGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/InexactGradient.lean) · 19 public theorems · 5 definitions · 846 lines

Flags: 1 formalization caveat

Global first-order convergence theory for trust-region algorithms with inexact model gradients on real Hilbert spaces, following Kouri, Heinkenschloss, Ridzal, and van Bloemen Waanders (2013). All results are proved under standard Lean axioms.

**Main declarations**

- **Second-order Taylor and gradient Lipschitz bounds**: `Optimization.norm_gradient_sub_le_of_norm_gradHessian_le`, `Optimization.abs_sub_linearApprox_le_half_mul_sq_of_norm_gradHessian_le`.
- **Fraction of Cauchy decrease**: `Optimization.predRed_ge_half_of_isCauchyDecrease`, `Optimization.quadraticModel_sub_ge_half_of_isCauchyDecrease`.
- **Inexact-gradient trust-region parameters and sequences**: `Optimization.InexactTRParams`, `Optimization.trRatio`, `Optimization.trRatio_def`, `Optimization.trRatio_self`, `Optimization.trRatio_const_obj`, `Optimization.trRatio_const_model`, `Optimization.trRatio_of_pred_eq_zero`, `Optimization.le_trRatio_iff_of_pos`, `Optimization.trRatio_lt_iff_of_pos`, `Optimization.IsInexactTRSequence`, `Optimization.IsInexactTRSequence.radius_pos`, `Optimization.IsInexactTRSequence.radius_le_max`, `Optimization.IsInexactTRSequence.radius_ge_mul`, `Optimization.IsInexactTRSequence.pred_nonneg`, `Optimization.IsInexactTRSequence.obj_antitone`.
- **Global convergence**: `Optimization.frequently_norm_grad_lt_of_inexactTR`, `Optimization.liminf_norm_grad_eq_zero_of_inexactTR`.
- **Non-degenerate witness**: `Optimization.inexactTR_quadratic_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Carter 1991](https://doi.org/10.1137/0728014), *On the Global Convergence of Trust Region Algorithms Using Inexact Gradient Information*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*


### Moré–Sorensen Trust-Region Subproblem and Diagonal Ridge Model Fitting

`PaperLib.Optimization.TrustRegion.MoreSorensen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/MoreSorensen.lean) · 61 public theorems · 7 definitions · 875 lines

Layer 3 formalization of the finite-dimensional Euclidean trust-region quadratic subproblem with symmetric positive definite (SPD) curvature matrix `B : Matrix m m ℝ`, its Moré–Sorensen Karush–Kuhn–Tucker (KKT) characterization via the spectral secular equation, exact predicted decrease identities, and diagonal ridge-regression linear model fitting.

**Main declarations**

- **Quadratic trust-region model & predicted decrease**: `Optimization.trQuadModel`, `Optimization.trQuadModel_def`, `Optimization.trQuadModel_zero`, `Optimization.trQuadModel_zero_matrix`, `Optimization.trQuadModel_zero_grad`, `Optimization.trQuadModel_smul`, `Optimization.trQuadModel_smul_single`, `Optimization.trQuadModel_sub_eq_of_isHermitian`, `Optimization.trPredDec`, `Optimization.trPredDec_def`, `Optimization.trPredDec_zero`, `Optimization.trPredDec_eq_neg_dotProduct_sub`, `Optimization.trQuadModel_le_iff_trPredDec_le`, `Optimization.trPredDec_nonneg_iff`.
- **Moré–Sorensen KKT conditions & optimality**: `Optimization.IsTrBallKKT`, `Optimization.isTrBallKKT_def`, `Optimization.isTrBallKKT_iff`, `Optimization.IsTrBallKKT.lam_nonneg`, `Optimization.IsTrBallKKT.stationarity`, `Optimization.IsTrBallKKT.norm_le`, `Optimization.IsTrBallKKT.compl`, `Optimization.IsTrBallKKT.norm_eq_of_pos`, `Optimization.IsTrBallKKT.lam_mul_norm_sq_eq`, `Optimization.trQuadModel_sub_eq_of_isTrBallKKT`, `Optimization.trQuadModel_le_of_isTrBallKKT`, `Optimization.trQuadModel_lt_of_isTrBallKKT`, `Optimization.trPredDec_eq_of_isTrBallKKT`, `Optimization.trPredDec_nonneg_of_isTrBallKKT`, `Optimization.IsTrBallKKT.eq_zero_iff`, `Optimization.trPredDec_pos_iff_of_isTrBallKKT`.
- **Secular equation**: `Optimization.secularFun`, `Optimization.secularFun_def`, `Optimization.secularFun_zero_coeff`, `Optimization.secularFun_at_zero`, `Optimization.continuousOn_secularFun`, `Optimization.antitoneOn_secularFun`, `Optimization.strictAntiOn_secularFun`, `Optimization.tendsto_secularFun_atTop`, `Optimization.existsUnique_pos_secularFun_eq_zero`.
- **Spectral solution & KKT equivalence**: `Optimization.spectralTrStep`, `Optimization.spectralTrStep_def`, `Optimization.spectralTrStep_zero_coeff`, `Optimization.shifted_mulVec_spectralTrStep`, `Optimization.norm_spectralTrStep_sq`, `Optimization.exists_isTrBallKKT`, `Optimization.IsTrBallKKT.unique_step`, `Optimization.IsTrBallKKT.unique_lam`, `Optimization.isMinOn_trQuadModel_iff_exists_isTrBallKKT`, `Optimization.existsUnique_isMinOn_trQuadModel`.
- **Diagonal ridge-regression linear model fitting**: `Optimization.ridgeFitObj`, `Optimization.ridgeFitObj_def`, `Optimization.ridgeFitObj_zero_step`, `Optimization.ridgeFitObj_zero_reg`, `Optimization.ridgeFitObj_nonneg`, `Optimization.ridgeFitSol`, `Optimization.ridgeFitSol_def`, `Optimization.ridgeFitSol_apply`, `Optimization.ridgeFitSol_zero_data`, `Optimization.ridgeFitObj_eq_add_sq`, `Optimization.ridgeFitObj_le`, `Optimization.ridgeFitObj_lt_of_ne`, `Optimization.isMinOn_ridgeFitObj_iff`, `Optimization.existsUnique_isMinOn_ridgeFitObj`, `Optimization.trQuadModel_ridgeFitSol_zero_probe`.
- **Concrete `Fin 2` witnesses**: `Optimization.isTrBallKKT_interior_witness`, `Optimization.isTrBallKKT_boundary_witness`, `Optimization.not_isTrBallKKT_compl_witness`, `Optimization.not_exists_isTrBallKKT_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*


### Nonmonotone Convex-Window Descent and Slowly Decreasing Filter Envelopes

`PaperLib.Optimization.TrustRegion.NonmonotoneWindow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/NonmonotoneWindow.lean) · 130 public theorems · 10 definitions · 1,428 lines

Discrete recurrence and convergence theory for nonmonotone trust-region and Levenberg--Marquardt methods with convex-window reference values and Ulbrich--Ulbrich slowly decreasing filter envelopes:

1. **Convex-window schedules, references, and maxima**: effective window offset bound `Optimization.windowOffsetBound`, $\mu$-admissible convex-window weight schedules `Optimization.IsConvexWindowSchedule`, canonical uniform schedule `Optimization.uniformWindowSchedule`, weighted window average `Optimization.convexWindowAvg`, nonmonotone reference `Optimization.convexWindowRef`, and history-window maximum `Optimization.convexWindowMax`, with range/interval bridges matching $\nu_j = \min(j + 1, \nu)$.
2. **Impulse-response superposition bound and windowed summability**: exact discrete impulse superposition yielding partial-sum bounds with $\mu^{\min(j - r, \nu - 1)}$, $\mu^{\min(j - r, \nu)}$, $\mu^{\nu - 1}$, and $\mu^\nu$ weights, uniform partial-sum bounds, summability $\sum_r d_r < \infty$, and $d_r \to 0$.
3. **Slowly decreasing filter envelopes and canonical power-law witness**: $(\alpha_0, \eta)$-slowly decreasing envelopes `Optimization.IsSlowlyDecreasingEnvelope`, abstract filter-envelope dynamics `Optimization.IsFilterEnvelopeRecurrence`, the canonical witness `Optimization.powerEnvelope` ($a_0 (k + 1)^{-1/2}$) for $\eta \in (4/3, 2]$, strict antitonicity, $p$-power divergence for $p \le \eta$, and divergence along slow counters $k_{j + 1} \le k_j + 1$.
4. **Filter-counter permanent trapping and vanishing**: permanent window-and-tail bound $u_{j'} \le a_{k_j}^2 / \mu$ after an increment $k_{j + 1} = k_j + 1$, positive-counter bound $u_j \le a_{k_j}^2 / (\mu \alpha_0^2)$, and $k_j \to \infty$, $u_j \to 0$ under infinitely many relaxed filter activations.
5. **Separation and active witnesses**: separation and active witnesses for `Optimization.IsConvexWindowSchedule`, `Optimization.IsSlowlyDecreasingEnvelope`, and `Optimization.IsFilterEnvelopeRecurrence`.

**Main declarations**

- **Convex-window primitives**: `Optimization.windowOffsetBound`, `Optimization.windowOffsetBound_def`, `Optimization.windowOffsetBound_add_one`, `Optimization.windowOffsetBound_zero_add_one`, `Optimization.Iic_windowOffsetBound_eq_range`, `Optimization.Iic_windowOffsetBound_zero_eq_range`, `Optimization.image_sub_Iic_windowOffsetBound`, `Optimization.IsConvexWindowSchedule`, `Optimization.isConvexWindowSchedule_def`, `Optimization.isConvexWindowSchedule_iff`, `Optimization.uniformWindowSchedule`, `Optimization.uniformWindowSchedule_def`, `Optimization.uniformWindowSchedule_apply`, `Optimization.isConvexWindowSchedule_uniformWindowSchedule`, `Optimization.convexWindowAvg`, `Optimization.convexWindowAvg_def`, `Optimization.convexWindowRef`, `Optimization.convexWindowRef_def`, `Optimization.convexWindowMax`, `Optimization.convexWindowMax_def`, `Optimization.le_convexWindowMax`, `Optimization.convexWindowMax_le_iff`, `Optimization.convexWindowMax_le_iff_Icc`.
- **Impulse-response superposition & summability**: `Optimization.le_convexWindowMax_sub_sum_pow_min_pred_of_nonmonotone_decrease`, `Optimization.le_convexWindowMax_sub_sum_pow_min_of_nonmonotone_decrease`, `Optimization.le_convexWindowMax_sub_pow_pred_mul_sum_of_nonmonotone_decrease`, `Optimization.le_convexWindowMax_sub_pow_mul_sum_of_nonmonotone_decrease`, `Optimization.le_bound_sub_sum_pow_min_pred_of_nonmonotone_decrease`, `Optimization.le_bound_sub_pow_mul_sum_of_nonmonotone_decrease`, `Optimization.sum_le_div_pow_pred_of_nonmonotone_decrease`, `Optimization.sum_le_div_pow_of_nonmonotone_decrease`, `Optimization.summable_of_nonmonotone_decrease`, `Optimization.tendsto_zero_of_nonmonotone_decrease`.
- **Slowly decreasing envelopes & power-law witness**: `Optimization.IsSlowlyDecreasingEnvelope`, `Optimization.isSlowlyDecreasingEnvelope_def`, `Optimization.isSlowlyDecreasingEnvelope_iff`, `Optimization.IsSlowlyDecreasingEnvelope.strictAnti`, `Optimization.IsSlowlyDecreasingEnvelope.not_summable_rpow_of_le`, `Optimization.IsSlowlyDecreasingEnvelope.not_summable`, `Optimization.IsSlowlyDecreasingEnvelope.not_summable_comp_of_succ_le`, `Optimization.IsFilterEnvelopeRecurrence`, `Optimization.isFilterEnvelopeRecurrence_def`, `Optimization.isFilterEnvelopeRecurrence_iff`, `Optimization.powerEnvelope`, `Optimization.powerEnvelope_def`, `Optimization.powerEnvelope_apply`, `Optimization.powerEnvelope_eq_div_sqrt`, `Optimization.isSlowlyDecreasingEnvelope_powerEnvelope`, `Optimization.isSlowlyDecreasingEnvelope_powerEnvelope_rpow`, `Optimization.isSlowlyDecreasingEnvelope_powerEnvelope_two`.
- **Filter-counter trapping & vanishing**: `Optimization.le_div_of_counter_succ_eq`, `Optimization.sqrt_le_div_of_counter_succ_eq`, `Optimization.le_div_mul_sq_of_one_le_counter`, `Optimization.sqrt_le_div_mul_of_one_le_counter`, `Optimization.counter_succ_eq_of_max_ne`, `Optimization.tendsto_counter_atTop_of_infinite_relaxed`, `Optimization.tendsto_zero_of_infinite_relaxed`, `Optimization.tendsto_sqrt_zero_of_infinite_relaxed`.
- **Witnesses**: `Optimization.exists_isConvexWindowSchedule_separation`, `Optimization.exists_isSlowlyDecreasingEnvelope_separation`, `Optimization.exists_isFilterEnvelopeRecurrence_active_witness`, `Optimization.exists_isFilterEnvelopeRecurrence_separation`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Grippo, Lampariello & Lucidi 1986](https://doi.org/10.1137/0723046), *A Nonmonotone Line Search Technique for Newton’s Method*; [Zhang & Hager 2004](https://doi.org/10.1137/s1052623403428208), *A Nonmonotone Line Search Technique and Its Application to Unconstrained Optimization*; [Fletcher & Leyffer 2002](https://doi.org/10.1007/s101070100244), *Nonlinear programming without a penalty function*


### Penalty Successive Linear Programming: Models and Stationarity

`PaperLib.Optimization.TrustRegion.PenaltyModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/PenaltyModel.lean) · 41 public theorems · 10 definitions · 624 lines

Develops the box-constrained $\ell_1$ penalty model, LP slack reformulation, and predicted-reduction stationarity theory on finite-dimensional Euclidean spaces `EuclideanSpace ℝ ι`:

1. **Box and trust-region domains**: `feasibleBox` and `trBox`, compactness, convexity, nonemptiness (`0 ∈ trBox`), radius monotonicity, and Euclidean norm bounds.
2. **Exact $\ell_1$ penalty and piecewise-linear LP slack model**: `l1Penalty` (bridged directly to `Optimization.l1Merit`), `l1PenaltyModel`, `pslpSlackObj`, `IsPSLPSubproblemFeasible`, `IsPSLPSubproblemOptimal`, exact slack equivalence, and attainment via compactness.
3. **Predicted reduction and scale-invariant stationarity**: `pslpPredRed`, `pslpOptPredRed`, unconditional nonnegativity of predicted change at LP optima, and scale-invariance of `IsL1PenaltyBoxStationary`.

**Main declarations**

- `Optimization.feasibleBox`, `Optimization.trBox`, `Optimization.l1Penalty`, `Optimization.l1PenaltyModel`, `Optimization.pslpSlackObj`, `Optimization.IsPSLPSubproblemFeasible`, `Optimization.IsPSLPSubproblemOptimal`, `Optimization.pslpPredRed`, `Optimization.pslpOptPredRed`, `Optimization.IsL1PenaltyBoxStationary`.
- `Optimization.isCompact_trBox`, `Optimization.exists_isPSLPSubproblemOptimal`, `Optimization.isPSLPSubproblemOptimal_iff_isMinOn`, `Optimization.pslpPredRed_nonneg_of_isPSLPSubproblemOptimal`, `Optimization.isL1PenaltyBoxStationary_iff_pslpOptPredRed_eq_zero`.

**Sources**: [Fletcher 2000](https://doi.org/10.1002/9781118723203), *Practical Methods of Optimization*; [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Coleman & Hempel 1990](https://doi.org/10.1137/0911012), *Computing a Trust Region Step for a Penalty Function*; [Fletcher & Leyffer 2002](https://doi.org/10.1007/s101070100244), *Nonlinear programming without a penalty function*


### Penalty Successive Linear Programming: Trust-Region Convergence

`PaperLib.Optimization.TrustRegion.PenaltyTrustRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/PenaltyTrustRegion.lean) · 8 public theorems · 1 definitions · 1,126 lines

Develops global trust-region convergence and two-dimensional examples for Penalty Successive Linear Programming (PSLP) on `EuclideanSpace ℝ ι`:

1. **Trust-region PSLP iterate sequences and level sets**: `Optimization.IsTrustRegionPSLPSeq`, monotonicity of the exact $\ell_1$ penalty along iterates, and compactness/nonemptiness of `Optimization.clusterSet`.
2. **Global cluster-point stationarity**: `Optimization.forall_mem_clusterSet_isL1PenaltyBoxStationary` and `Optimization.forall_mem_clusterSet_isL1PenaltyBoxStationary_of_box`, proving under $C^1$ smoothness and compact constrained level sets that every cluster point is stationary for `l1Penalty` on `feasibleBox l u`.
3. **Two-dimensional examples**: a concrete convergent sequence on `EuclideanSpace ℝ (Fin 2)` and a fixed-step SLP oscillation counterexample without merit-ratio acceptance.

**Main definitions**

- `Optimization.IsTrustRegionPSLPSeq`: trust-region PSLP iterate sequence `(x, s, d)` with positive step radii, LP subproblem minimizers on `trBox`, and merit-ratio step acceptance/radius updates.

**Main results**

- `Optimization.antitone_l1Penalty_of_isTrustRegionPSLPSeq`, `Optimization.mem_levelSet_of_isTrustRegionPSLPSeq`, `Optimization.clusterSet_nonempty_and_isCompact_of_isCompact_levelSet`: monotone exact penalty descent, level-set invariance, and nonempty compact cluster-point set inside `feasibleBox l u`.
- `Optimization.forall_mem_clusterSet_isL1PenaltyBoxStationary`, `Optimization.forall_mem_clusterSet_isL1PenaltyBoxStationary_of_box`: global cluster-point stationarity under $C^1$ smoothness and compact constrained level sets (in particular, on any finite box).
- `Optimization.pslp_fin2_positive_witness`, `Optimization.pslp_fin2_seq_witness`, `Optimization.pslp_fin2_no_ratio_oscillation`: two-dimensional convergent examples and a fixed-step oscillation counterexample.

**Sources**: [Fletcher 2000](https://doi.org/10.1002/9781118723203), *Practical Methods of Optimization*; [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Coleman & Hempel 1990](https://doi.org/10.1137/0911012), *Computing a Trust Region Step for a Penalty Function*; [Fletcher & Leyffer 2002](https://doi.org/10.1007/s101070100244), *Nonlinear programming without a penalty function*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*


### Polyhedral Half-Space Presentations, Active Faces, Normal Cones, and Product Decomposition

`PaperLib.Optimization.TrustRegion.PolyhedralFace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/PolyhedralFace.lean) · 98 public theorems · 10 definitions · 1,310 lines

Hilbert-space and finite-dimensional theory of polyhedral half-space representations, active constraints, active faces, intrinsic interiors (`intrinsicInterior`), face normal cones, and `PiLp 2` product decompositions, actively reusing `TauCeti.IsConvexPolyhedron`, `TauCeti.isConvexPolyhedron_halfspaceInter`, `TauCeti.isConvexPolyhedron_iff_exists_inner_le`, `TauCeti.mem_active_cone_of_forall_inner_le_zero`, `Optimization.normalCone`, `Optimization.productSet`, and `Optimization.normalCone_productSet`:

1. **Half-space presentations (`PolyhedralRep`)**: bundled finite constraint set `constraints : Finset (H × ℝ)` cutting out `{x | ∀ c ∈ R.constraints, ⟪c.1, x⟫_ℝ ≤ c.2}`, equivalence with `TauCeti.IsConvexPolyhedron` in finite dimensions (including `P = ∅`).
2. **Active constraints, active faces, and Farkas normal cone**: `activeConstraints`, `activeFace`, polyhedrality/closedness/convexity of active faces, and the Farkas active-cone characterization of `normalCone R.carrier x` via `TauCeti.mem_active_cone_of_forall_inner_le_zero`.
3. **Faces, relative interior (`intrinsicInterior`), and `faceNormalCone`**: general face predicate `IsFace` bridged to Mathlib's `IsExtreme`, constant normal cone on `intrinsicInterior ℝ F` (`normalCone Ω x = faceNormalCone Ω F`), uniqueness of faces sharing a relative interior point, and exact active-face identification `∃! F, IsFace R.carrier F ∧ x ∈ intrinsicInterior ℝ F`.
4. **Product (`PiLp 2`) face decomposition & Euclidean boxes**: `productPolyhedralRep` lifting factor constraints via `PiLp.single 2`, coordinatewise active-constraint/active-face splitting, complete face decomposition of `productSet Ω` (without convexity of `Ω`), `intrinsicInterior` and `faceNormalCone` product splitting, `intervalPolyhedralRep`, `euclideanBox`, and `euclideanBoxPolyhedralRep`.
5. **Nontrivial positive & negative witnesses on `EuclideanSpace ℝ (Fin 2)`**: unit square corner, edge, and interior faces with distinct normal cones, a non-face singleton witness, sharpness of nonemptiness in `faceNormalCone_productSet`, and non-polyhedrality of the closed unit disk via `TauCeti.not_isConvexPolyhedron_closedBall_finTwo`.

**Main declarations**

- `Optimization.PolyhedralRep`, `Optimization.PolyhedralRep.carrier`, `Optimization.PolyhedralRep.isConvexPolyhedron_carrier`, `Optimization.exists_polyhedralRep_of_isConvexPolyhedron`, `Optimization.isConvexPolyhedron_iff_exists_polyhedralRep`.
- `Optimization.PolyhedralRep.activeConstraints`, `Optimization.PolyhedralRep.activeFace`, `Optimization.PolyhedralRep.isConvexPolyhedron_activeFace`, `Optimization.PolyhedralRep.mem_normalCone_iff_exists_nonneg_sum`, `Optimization.PolyhedralRep.normalCone_mono_of_activeConstraints_subset`, `Optimization.PolyhedralRep.normalCone_eq_of_activeConstraints_eq`.
- `Optimization.IsFace`, `Optimization.isFace_iff_isExtreme`, `Optimization.faceNormalCone`, `Optimization.normalCone_subset_of_mem_intrinsicInterior`, `Optimization.normalCone_eq_faceNormalCone_of_mem_intrinsicInterior`, `Optimization.IsFace.eq_of_mem_intrinsicInterior`.
- `Optimization.PolyhedralRep.isFace_activeFace`, `Optimization.PolyhedralRep.mem_intrinsicInterior_activeFace`, `Optimization.PolyhedralRep.activeConstraints_eq_of_mem_intrinsicInterior`, `Optimization.PolyhedralRep.activeFace_eq_of_mem_intrinsicInterior`, `Optimization.PolyhedralRep.existsUnique_isFace_and_mem_intrinsicInterior`, `Optimization.PolyhedralRep.faceNormalCone_activeFace`, `Optimization.PolyhedralRep.exists_eq_activeFace_of_isFace`.
- `Optimization.productPolyhedralRep`, `Optimization.carrier_productPolyhedralRep`, `Optimization.mem_activeConstraints_productPolyhedralRep_iff`, `Optimization.activeConstraints_productPolyhedralRep_subset_iff`, `Optimization.activeConstraints_productPolyhedralRep_eq_iff`, `Optimization.activeFace_productPolyhedralRep_eq`, `Optimization.isFace_productSet_iff`, `Optimization.exists_isFace_eq_productSet`, `Optimization.intrinsicInterior_productSet`, `Optimization.mem_intrinsicInterior_productSet_iff`, `Optimization.faceNormalCone_productSet`.
- `Optimization.intervalPolyhedralRep`, `Optimization.euclideanBox`, `Optimization.euclideanBoxPolyhedralRep`, `Optimization.carrier_euclideanBoxPolyhedralRep`, `Optimization.isConvexPolyhedron_euclideanBox`, `Optimization.isCompact_euclideanBox`, `Optimization.activeConstraints_euclideanBoxPolyhedralRep_eq_empty_of_strict`.
- `Optimization.unitBox_faces_and_normalCones_witness`, `Optimization.not_isFace_unitBox_edge_midpoint_singleton`, `Optimization.not_exists_polyhedralRep_closedBall_finTwo`, `Optimization.faceNormalCone_productSet_empty_counterexample`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Burke & Moré 1988](https://doi.org/10.1137/0725068), *On the Identification of Active Constraints*; [Burke 1990](https://doi.org/10.1137/0727064), *On the Identification of Active Constraints II: The Nonconvex Case*; [Calamai & Moré 1987](https://doi.org/10.1007/bf02592073), *Projected gradient methods for linearly constrained problems*


### Preconditioned Safeguarded Steihaug–Toint Conjugate Gradient

`PaperLib.Optimization.TrustRegion.PreconditionedCG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/PreconditionedCG.lean) · 87 public theorems · 11 definitions · 1,007 lines

Layer 3 formalization of block-diagonal and subspace-projected preconditioners together with the preconditioned safeguarded Steihaug–Toint truncated conjugate gradient (PCG / preconditioned sCG) method for minimizing `p ↦ quadObj g H p = ⟪g, p⟫ + (1 / 2) * ⟪p, H p⟫` over an arbitrary closed convex trust-region domain `S : Set E` (containing `0`) in a real inner product space `E`.

**Main declarations**

- **Block- and coordinate-diagonal operators**: `Optimization.blockDiagCLM` (`_def`, `_apply`, `_id`, `_comp`), `Optimization.inner_blockDiagCLM`, `Optimization.isSymmetric_blockDiagCLM_iff`, `Optimization.isSymmetric_blockDiagCLM`, `Optimization.coercive_blockDiagCLM_iff`, `Optimization.coercive_blockDiagCLM`, `Optimization.coordDiagCLM` (`_def`, `_apply`, `_one`, `_comp`), `Optimization.inner_coordDiagCLM`, `Optimization.isSymmetric_coordDiagCLM`, `Optimization.coercive_coordDiagCLM_iff`, `Optimization.coercive_coordDiagCLM`.
- **Subspace-projected preconditioner**: `Optimization.precondReducedCLM` (`_def`, `_apply`, `_mem`, `_id`, `_top`), `Optimization.inner_precondReducedCLM`, `Optimization.inner_precondReducedCLM_of_mem`, `Optimization.isSymmetric_precondReducedCLM`, `Optimization.coercive_precondReducedCLM_proj`, `Optimization.coercive_precondReducedCLM`.
- **State machine**: `Optimization.PrecondCGState` (`mk_p`--`mk_truncated`, `toSteihaug`), `Optimization.precondCGInit`, `Optimization.IsPrecondInteriorStep`, `Optimization.precondCGStep` (`_def`, `_of_halted`, `_of_nonpos_ry`, `_of_nonpos_curv`, `_of_boundary`, `_of_interior`, `_cases`), `Optimization.precondCGIter` (`_zero`, `_succ`, `_eq_of_halted`).
- **Invariants, conjugacy & recurrence**: `Optimization.precondCGIter_residual`, `Optimization.precondCGIter_precond_residual`, `Optimization.precondCGIter_halted_of_truncated`, `Optimization.precondCGIter_truncated_eq_false_of_not_halted`, `Optimization.precondCGIter_lt_norm_residual_of_not_halted`, `Optimization.precondCGIter_r_ne_zero_of_not_halted`, `Optimization.precondCGIter_halted_iff_of_not_truncated`, `Optimization.precondCGIter_norm_residual_le_of_halted_not_truncated`, `Optimization.precondCGIter_inner_r_y_pos_of_not_halted`, `Optimization.precondCGIter_mem`, `Optimization.precondCGIter_inner_r_d`, `Optimization.precondCGIter_d_ne_zero_of_not_halted`, `Optimization.precondCGIter_inner_r_next_d`, `Optimization.precondCGIter_inner_y_H_d`, `Optimization.precondCGIter_inner_r_next_y`, `Optimization.precondCGIter_inner_y_next_r`, `Optimization.precondCGIter_inner_d_H_d_next`, `Optimization.precondCGIter_curv_recurrence`.
- **Quadratic decrease & unpreconditioned bridge**: `Optimization.quadObj_precondCGStep_eq_of_interior`, `Optimization.quadObj_precondCGStep_le_of_boundary`, `Optimization.quadObj_precondCGStep_le_of_nonpos_curv`, `Optimization.quadObj_precondCGStep_le`, `Optimization.quadObj_precondCGIter_succ_le`, `Optimization.quadObj_precondCGIter_antitone`, `Optimization.quadObj_precondCGIter_nonpos`, `Optimization.precondCGInit_id_toSteihaug`, `Optimization.precondCGIter_id_toSteihaug`.
- **Concrete 2D witnesses**: `Optimization.precondCG_invHess_witness`, `Optimization.precondCG_negCurv_witness`, `Optimization.precondCG_nonCoercive_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Steihaug 1983](https://doi.org/10.1137/0720042), *The Conjugate Gradient Method and Trust Regions in Large Scale Optimization*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*


### Metric Projection, Cone Polarity, Moreau Decomposition, and Projected Gradient Criticality

`PaperLib.Optimization.TrustRegion.ProjectedGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/ProjectedGradient.lean) · 104 public theorems · 14 definitions · 1,065 lines

Flags: 1 formalization caveat

Hilbert-space geometry of constrained first-order stationarity for trust-region and projected gradient methods, reusing `GameTheory.hilbertProjection`, `ProperCone.polar` / `ProperCone.proj` / Moreau decomposition, `TauCeti.subdifferential`, and Mathlib's `tangentConeAt`:

1. **Proof-irrelevant Hilbert metric projection** (`metricProj` via `GameTheory.hilbertProjection`, totalized off nonempty closed convex sets): idempotence, firm non-expansiveness, `1`-Lipschitz continuity, variational characterization, and agreement with `ProperCone.proj`.
2. **Calamai–Moré ray monotonicity**: descent inequality, step-norm monotonicity, and scaled step-norm antitonicity along `α ↦ metricProj Ω (x - α • g)` for `0 < α₁ ≤ α₂`.
3. **Cones, indicator subdifferential, and Moreau decomposition**: `erealIndicator`, `erealSubdifferential` (`TauCeti.subdifferential`), `normalCone`, `polarCone`, `radialCone`, and `bouligandTangentCone` (`tangentConeAt ℝ≥0`), proving `∂ι_Ω(x) = N_Ω(x)`, closure-of-radial-cone equality, bipolar duality, and Moreau decomposition via `ProperCone.eq_proj_and_polar_proj_iff`.
4. **Projected gradient & criticality**: `projectedGradient`, `criticality_tfae` (`List.TFAE`), and the step-length upper bound `‖metricProj Ω (x - α • g) - x‖ ≤ α * ‖projectedGradient Ω g x‖`.
5. **`PiLp 2` product decompositions & `ℝ²` witnesses**: coordinatewise splitting of `metricProj`, `polarCone`, `normalCone`, `bouligandTangentCone`, and `projectedGradient`; Moreau decomposition on the nonnegative orthant, critical/non-critical box corners, and a non-closed bipolar failure.

**Main declarations**

- `Optimization.metricProj`, `Optimization.metricProj_eq_hilbertProjection`, `Optimization.eq_metricProj_iff`, `Optimization.lipschitzWith_one_metricProj`, `Optimization.inner_neg_smul_metricProj_le`, `Optimization.norm_metricProj_sub_smul_mono`, `Optimization.norm_metricProj_sub_smul_div_antitone`.
- `Optimization.erealIndicator`, `Optimization.erealSubdifferential`, `Optimization.normalCone`, `Optimization.normalConeProperCone`, `Optimization.polarCone`, `Optimization.radialCone`, `Optimization.bouligandTangentCone`, `Optimization.bouligandTangentConeProperCone`, `Optimization.erealSubdifferential_erealIndicator_eq_normalCone`, `Optimization.bouligandTangentCone_eq_closure_radialCone`, `Optimization.polarCone_bouligandTangentCone_eq_normalCone`, `Optimization.polarCone_normalCone_eq_bouligandTangentCone`, `Optimization.moreau_decomp_metricProj_iff`.
- `Optimization.projectedGradient`, `Optimization.criticality_tfae`, `Optimization.norm_metricProj_sub_le_norm_projectedGradient`, `Optimization.norm_metricProj_sub_div_le_norm_projectedGradient`.
- `Optimization.productSet`, `Optimization.metricProj_productSet`, `Optimization.normalCone_productSet`, `Optimization.bouligandTangentCone_productSet`, `Optimization.projectedGradient_productSet`, `Optimization.norm_projectedGradient_productSet_sq`.
- `Optimization.unitBox`, `Optimization.openHalfspaceCone`, `Optimization.moreau_decomp_nonnegOrthant_witness`, `Optimization.critical_unitBox_corner_witness`, `Optimization.not_critical_unitBox_corner_witness`, `Optimization.openHalfspaceCone_polarCone_polarCone_ne`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Deutsch 2001](https://doi.org/10.1007/978-1-4684-9298-9), *Best Approximation in Inner Product Spaces*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*; [Calamai & Moré 1987](https://doi.org/10.1007/bf02592073), *Projected gradient methods for linearly constrained problems*; [Burke & Moré 1988](https://doi.org/10.1137/0725068), *On the Identification of Active Constraints*


### Gradient Hessian, Quadratic Models, and Segment-Oscillation Taylor Bounds

`PaperLib.Optimization.TrustRegion.QuadraticModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/QuadraticModel.lean) · 49 public theorems · 3 definitions · 785 lines

Flags: 1 formalization caveat

Second-order local quadratic models on real inner product and Hilbert spaces together with oscillation-based Taylor remainder bounds along line segments, supporting trust-region optimization theory.

**Main declarations**

- **Gradient Hessian**: `Optimization.gradHessian`, `Optimization.gradHessian_def`, `Optimization.gradHessian_eq_of_hasFDerivAt`, `Optimization.gradHessian_eq_zero_of_not_differentiableAt`, `Optimization.hasFDerivAt_gradHessian`, `Optimization.gradHessian_const`, `Optimization.differentiableAt_gradient_iff_differentiableAt_fderiv`, `Optimization.fderiv_fderiv_eq_innerSL_comp_gradHessian`, `Optimization.inner_gradHessian_apply_left`, `Optimization.inner_gradHessian_apply_right`, `Optimization.norm_gradHessian_eq_norm_fderiv_fderiv`, `Optimization.isSymmetric_gradHessian_of_eventually`, `Optimization.isSymmetric_gradHessian`.
- **Quadratic model**: `Optimization.quadraticModel`, `Optimization.quadraticModel_def`, `Optimization.quadraticModel_self`, `Optimization.quadraticModel_sub_self`, `Optimization.quadraticModel_add`, `Optimization.quadraticModel_zero_operator`, `Optimization.quadraticModel_diff_eq`, `Optimization.hasFDerivAt_quadraticModel_general`, `Optimization.hasFDerivAt_quadraticModel`, `Optimization.hasDerivAt_quadraticModel_line`, `Optimization.hasGradientAt_quadraticModel_adjoint`, `Optimization.hasGradientAt_quadraticModel`, `Optimization.gradient_quadraticModel_eq_adjoint`, `Optimization.gradient_quadraticModel`, `Optimization.gradHessian_quadraticModel_eq_symmPart`, `Optimization.gradHessian_quadraticModel`.
- **Segment oscillation**: `Optimization.segmentOscillation`, `Optimization.segmentOscillation_def`, `Optimization.segmentOscillation_zero`, `Optimization.segmentOscillation_const`, `Optimization.segmentOscillation_nonneg`, `Optimization.bddAbove_image_segmentOscillation`, `Optimization.bddAbove_image_segmentOscillation_of_convex`, `Optimization.norm_sub_le_segmentOscillation`, `Optimization.segmentOscillation_le`, `Optimization.segmentOscillation_smul_le`, `Optimization.segmentOscillation_le_of_lipschitzOnWith`, `Optimization.tendsto_segmentOscillation_zero_of_continuousWithinAt`, `Optimization.tendsto_segmentOscillation_zero_of_continuousOn`, `Optimization.tendsto_segmentOscillation_zero`.
- **Taylor bounds**: `Optimization.norm_sub_fderiv_le_segmentOscillation_of_bddAbove`, `Optimization.norm_sub_fderiv_le_segmentOscillation`, `Optimization.norm_grad_sub_gradHessian_le_segmentOscillation`, `Optimization.abs_sub_quadraticModel_le_half_segmentOscillation_of_bddAbove`, `Optimization.abs_sub_quadraticModel_gradHessian_le_half_segmentOscillation`.
- **Witnesses**: `Optimization.gradHessian_half_norm_sq`, `Optimization.exists_quadratic_zero_remainder_witness`, `Optimization.exists_cubic_nonzero_oscillation_witness`, `Optimization.exists_nonsymmetric_quadraticModel_counterexample`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*


### $p$-Regularized Quadratic Subproblems, Secular Equations, and Matrix Scaling

`PaperLib.Optimization.TrustRegion.RegularizedQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/RegularizedQuadratic.lean) · 73 public theorems · 5 definitions · 1,490 lines

Formalization of the finite-dimensional $p$-regularized quadratic subproblem (`p > 2`, `σ > 0`) in Euclidean and positive-definite scaled norms, the Hsia–Sheu–Yuan global optimality characterization, congruence reduction via `CFC.sqrt`, spectral and radial secular equations for SPD models, and sharpness counterexamples for indefinite curvature.

**Main declarations**

- **Euclidean subproblem**: `Optimization.pRegObj`, `Optimization.continuous_pRegObj`, `Optimization.pRegObj_coercive_bound`, `Optimization.tendsto_pRegObj_atTop_cocompact`, `Optimization.exists_isMinOn_pRegObj`, `Optimization.hasDerivAt_pRegObj_line`, `Optimization.pRegObj_sub_eq_of_stationarity`, `Optimization.isMinOn_pRegObj_iff`, `Optimization.norm_eq_of_isMinOn_pRegObj`, `Optimization.unique_isMinOn_pRegObj_of_posDef`.
- **Scaled-norm subproblem**: `Optimization.scaledNorm`, `Optimization.scaledPRegObj`, `Optimization.isHermitian_inv_cfcSqrt_conjugate`, `Optimization.norm_toLp_cfcSqrt_mulVec`, `Optimization.scaledPRegObj_eq_pRegObj_cfcSqrt`, `Optimization.isMinOn_scaledPRegObj_iff_cfcSqrt`, `Optimization.tendsto_scaledPRegObj_atTop_cocompact`, `Optimization.exists_isMinOn_scaledPRegObj`, `Optimization.isMinOn_scaledPRegObj_iff`, `Optimization.scaledNorm_eq_of_isMinOn_scaledPRegObj`, `Optimization.unique_isMinOn_scaledPRegObj_of_posDef`, `Optimization.existsUnique_isMinOn_scaledPRegObj`.
- **Spectral secular equation**: `Optimization.pRegSecularFun`, `Optimization.continuousOn_pRegSecularFun`, `Optimization.strictAntiOn_pRegSecularFun`, `Optimization.tendsto_pRegSecularFun_atBot`, `Optimization.existsUnique_nonneg_pRegSecularFun_eq_zero`, `Optimization.pos_of_pRegSecularFun_eq_zero`, `Optimization.existsUnique_pos_pRegSecularFun_eq_zero`, `Optimization.isMinOn_scaledPRegObj_secular_explicit`, `Optimization.isMinOn_scaledPRegObj_iff_secular_of_spectral`, `Optimization.isMinOn_scaledPRegObj_iff_secular`.
- **Self-scaled SPD specialization**: `Optimization.pRegRadialFun`, `Optimization.continuousOn_pRegRadialFun`, `Optimization.strictMonoOn_pRegRadialFun`, `Optimization.tendsto_pRegRadialFun_atTop`, `Optimization.existsUnique_nonneg_pRegRadialFun_eq_zero`, `Optimization.pos_of_pRegRadialFun_eq_zero`, `Optimization.pRegRadialFun_eq_zero_iff_zero`, `Optimization.isMinOn_scaledPRegObj_self_iff`, `Optimization.scaledNorm_eq_of_isMinOn_scaledPRegObj_self`, `Optimization.existsUnique_isMinOn_scaledPRegObj_self`.
- **Witnesses & sharpness counterexamples**: `Optimization.pReg_finTwo_self_scaled_witness`, `Optimization.pReg_finTwo_euclidean_witness`, `Optimization.pReg_indefinite_hard_case_witness`, `Optimization.pReg_indefinite_multiple_roots_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*; [Cartis, Gould & Toint 2009](https://doi.org/10.1007/s10107-009-0286-5), *Adaptive cubic regularisation methods for unconstrained optimization. Part I: motivation, convergence and numerical results*; [Doikov & Nesterov 2021](https://doi.org/10.1007/s10957-021-01838-7), *Minimizing Uniformly Convex Functions by Cubic Regularization of Newton Method*


### Relaxed Trust-Region Methods with Adaptive Reduced Models

`PaperLib.Optimization.TrustRegion.RelaxedTrustRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/RelaxedTrustRegion.lean) · 31 public theorems · 8 definitions · 1,128 lines

Convergence and finite-termination theory for relaxed, error-aware adaptive reduced-order trust-region optimization in real Hilbert and finite-dimensional Euclidean spaces:

1. **A posteriori surrogate error bounds and finite-cutoff relaxations**: `IsErrorBoundedOn` (`|f μ - f_rom μ| ≤ Δ μ` on `P`) and `IsFiniteCutoffRelaxation` (`ε k ≥ 0` everywhere and `ε k = 0` beyond a finite iteration index `K`), with algebraic and limit properties.
2. **Projected-gradient ray decrease and Approximate Generalized Cauchy (AGC) decrease**: `projectedGradientStep`, quadratic descent upper bound for `L`-Lipschitz gradients on convex sets (`sub_le_inner_add_half_mul_norm_sq_of_hasGradientAt`), projected-gradient ray decrease (`sub_projectedGradientStep_le_of_lipschitzOn`), and generalized Cauchy decrease via Calamai–Moré ray monotonicity and antitonicity (`exists_agcPoint_cauchyDecrease`, `exists_agcPoint_cauchyDecrease_scaled`, `exists_agcPoint_cauchyDecrease_univ`), plus a boundary counterexample showing why tangent-cone norm bounds fail without step scaling.
3. **Relaxed adaptive trust-region finite termination and cluster-point criticality**: `exists_fomCritical_of_relaxedAdaptiveTR` and `exists_fomCritical_projectedStep_of_relaxedAdaptiveTR` (finite termination at an approximate FOM critical point under nested finite-dimensional subspaces, finite-cutoff relaxation, stabilized model continuity, AGC decrease, relaxed outer decrease, and trust-region radius safeguard), `exists_fomCritical_projectedStep_of_lipschitz_agc` (deriving AGC decrease from Lipschitz surrogate gradients), and `exists_clusterPt_fomCritical_of_relaxedAdaptiveTR` / `exists_clusterPt_fomCritical_projectedStep_of_relaxedAdaptiveTR` (exact FOM criticality of cluster points on compact convex domains).
4. **`EuclideanSpace ℝ (Fin 2)` witnesses**: `boxOneFour` (`[1, 4]²`) and `exists_relaxedAdaptiveTR_witness_fin2`, exhibiting finite termination with subspace enrichment and non-monotone relaxation, and stalling when FOM enrichment is omitted.

**Main declarations**

- `Optimization.IsErrorBoundedOn`, `Optimization.isErrorBoundedOn_def`, `Optimization.isErrorBoundedOn_iff`, `Optimization.IsErrorBoundedOn.sub_le`, `Optimization.IsErrorBoundedOn.le_add`, `Optimization.IsErrorBoundedOn.sub_le_self`, `Optimization.IsErrorBoundedOn.nonneg`, `Optimization.IsErrorBoundedOn.eq_of_zero`.
- `Optimization.IsFiniteCutoffRelaxation`, `Optimization.isFiniteCutoffRelaxation_def`, `Optimization.isFiniteCutoffRelaxation_iff`, `Optimization.IsFiniteCutoffRelaxation.nonneg`, `Optimization.IsFiniteCutoffRelaxation.eventually_eq_zero`, `Optimization.IsFiniteCutoffRelaxation.tendsto_zero`.
- `Optimization.projectedGradientStep`, `Optimization.projectedGradientStep_def`, `Optimization.projectedGradientStep_apply`, `Optimization.mem_projectedGradientStep`, `Optimization.projectedGradient_eq_neg_of_sub_mem`, `Optimization.sub_le_inner_add_half_mul_norm_sq_of_hasGradientAt`, `Optimization.sub_projectedGradientStep_le_of_lipschitzOn`, `Optimization.exists_agcPoint_cauchyDecrease`, `Optimization.exists_agcPoint_cauchyDecrease_scaled`, `Optimization.exists_agcPoint_cauchyDecrease_univ`, `Optimization.exists_projectedGradient_cauchyDecrease_counterexample`.
- `Optimization.exists_fomCritical_of_relaxedAdaptiveTR`, `Optimization.exists_fomCritical_projectedStep_of_relaxedAdaptiveTR`, `Optimization.exists_fomCritical_projectedStep_of_lipschitz_agc`, `Optimization.exists_clusterPt_fomCritical_of_relaxedAdaptiveTR`, `Optimization.exists_clusterPt_fomCritical_of_relaxedAdaptiveTR_family`, `Optimization.exists_clusterPt_fomCritical_projectedStep_of_relaxedAdaptiveTR`.
- `Optimization.boxOneFour`, `Optimization.boxOneFour_def`, `Optimization.mem_boxOneFour_iff`, `Optimization.exists_relaxedAdaptiveTR_witness_fin2`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Carter 1991](https://doi.org/10.1137/0728014), *On the Global Convergence of Trust Region Algorithms Using Inexact Gradient Information*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*


### Semidefinite Trust-Region Subproblems, Spectral Resolvents, and Hessian-Lipschitz Taylor Bounds

`PaperLib.Optimization.TrustRegion.SemidefiniteSubproblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/SemidefiniteSubproblem.lean) · 80 public theorems · 6 definitions · 1,395 lines

Flags: 1 formalization caveat

Reusable optimization theory extending `PaperLib.Optimization.TrustRegion.MoreSorensen`, `PaperLib.Optimization.TrustRegion.QuadraticModel`, and `PaperLib.Optimization.HighOrder.Taylor` to positive semidefinite trust-region subproblems, operator-level trust-region KKT characterizations, spectral resolvents `(H + μ • id)⁻¹ g` with exact calculus and perturbation bounds, and `p = 2` Hessian-Lipschitz Taylor remainders.

**Main declarations**

- **Semidefinite Moré–Sorensen KKT extension**: `Optimization.trQuadModel_le_of_isTrBallKKT_of_shifted_posSemidef`, `Optimization.trQuadModel_lt_of_isTrBallKKT_of_shifted_posDef`, `Optimization.exists_isTrBallKKT_of_posSemidef`, `Optimization.isMinOn_trQuadModel_iff_exists_isTrBallKKT_of_posSemidef`.
- **Operator-level trust-region ball KKT**: `Optimization.trQuadOpModel` (`_def`, `_zero`, `_zero_op`, `_zero_grad`, `_smul`, `_eq_quadraticModel`, `_sub_eq_of_isSymmetric`), `Optimization.IsTrBallOpKKT` (`_def`, `_iff`, `.lam_nonneg`, `.norm_le`, `.compl`, `.stationarity`, `.shifted_inner_nonneg`, `.norm_eq_of_pos`, `.lam_mul_norm_sq_eq`), `Optimization.trQuadOpModel_sub_eq_of_isTrBallOpKKT`, `Optimization.trQuadOpModel_le_of_isTrBallOpKKT`, `Optimization.trQuadOpModel_lt_of_isTrBallOpKKT`, `Optimization.IsTrBallOpKKT.unique_step`, `Optimization.IsTrBallOpKKT.unique_lam`, `Optimization.IsTrBallOpKKT.eq_neg_resolventCLM_of_pos`, `Optimization.exists_isTrBallOpKKT`, `Optimization.isMinOn_trQuadOpModel_iff_exists_isTrBallOpKKT`.
- **Spectral resolvent, step-size, ratio, and scaled norm**: `Optimization.resolventCLM` (`_def`, `_of_isUnit`, `_of_not_isUnit`, `isUnit_add_smul_id_of_isPositive`, `apply_resolventCLM`, `resolventCLM_apply_shifted`, `isSymmetric_resolventCLM`, `isPositive_resolventCLM`, `resolventCLM_eq_add_sub_mul_resolventCLM`, `eigenvalues_nonneg_and_le_opNorm`, `repr_resolventCLM`, `norm_sq_resolventCLM`, `mul_norm_le_norm_shifted`, `mul_norm_resolventCLM_le`, `norm_resolventCLM_le_div`, `div_opNorm_add_le_norm_resolventCLM`, `div_add_le_norm_resolventCLM_of_opNorm_le`), `Optimization.resolventStepNorm` (`_def`, `_zero_grad`, `_pos`, `continuousOn_resolventStepNorm`, `antitoneOn_resolventStepNorm`, `strictAntiOn_resolventStepNorm`, `hasDerivAt_resolventStepNorm`, `tendsto_resolventStepNorm_atTop`), `Optimization.resolventRatio` (`_def`, `_zero_grad`, `_zero_param`, `continuousOn_resolventRatio`, `strictMonoOn_resolventRatio`, `hasDerivAt_resolventRatio`, `deriv_resolventRatio_pos_and_le`), `Optimization.resolventScaledNorm` (`_def`, `_zero_grad`, `_zero_param`, `resolventScaledNorm_lower_le`, `resolventScaledNorm_le_upper`), `Optimization.norm_resolventCLM_sub_le`, `Optimization.abs_norm_resolventCLM_sub_le`, `Optimization.abs_norm_resolventCLM_sub_le_inv_sq`, `Optimization.abs_resolventScaledNorm_sub_le`.
- **`p = 2` Hessian-Lipschitz Taylor remainders & convexity PSD bridge**: `Optimization.isPositive_gradHessian_of_convexOn`, `Optimization.norm_iteratedFDeriv_two_sub_eq_norm_gradHessian_sub`, `Optimization.hasLipschitzIteratedFDeriv_two_iff_gradHessian`, `Optimization.hasLipschitzIteratedDeriv_two_iff_gradHessian`, `Optimization.norm_grad_sub_grad_sub_gradHessian_le`, `Optimization.abs_sub_sub_inner_grad_sub_half_gradHessian_le`.
- **Concrete `EuclideanSpace ℝ (Fin 2)` witnesses**: `Optimization.rankOnePosSemidef_trBallKKT_witness`, `Optimization.resolventRatio_strictMono_finTwo_witness`, `Optimization.indefinite_operator_sharpness_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; Rudin 1991, *Functional analysis*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*; [Nesterov & Polyak 2006](https://doi.org/10.1007/s10107-006-0706-8), *Cubic regularization of Newton method and its global performance*


### Stationarity, Lower Semicontinuity, Non-Degeneracy, and Second-Order Optimality

`PaperLib.Optimization.TrustRegion.Stationarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/Stationarity.lean) · 55 public theorems · 4 definitions · 1,024 lines

First- and second-order stationarity theory for constrained optimization in Hilbert and finite-dimensional Euclidean spaces, built on `Optimization.metricProj`, `Optimization.normalCone`, `Optimization.bouligandTangentCone`, `Optimization.projectedGradient`, `Optimization.gradHessian`, `Optimization.quadraticModel`, and Ostrowski's theorem (`Optimization.tendsto_of_isolated_mapClusterPt_normed_properSpace`):

1. **Projection residuals**: uniform continuity of `x ↦ ‖metricProj Ω (x - α • g x) - x‖` under `UniformContinuousOn g Ω`, plus zero equivalence.
2. **Closed graph & lower semicontinuity**: filter-general closedness of `normalCone`, interior triviality `normalCone Ω x = {0}`, and an infinite-dimensional variational proof of lower semicontinuity and `liminf` bounds for `‖projectedGradient‖`, giving limit-point stationarity.
3. **Non-degeneracy & orthogonal complement**: `IsNonDegenerateCriticalPoint`, `normalConeOrthogonal`, `PiLp 2` product splitting, and tangent-orthogonality under non-degeneracy.
4. **Coercivity, SSOC, quadratic growth & isolation**: `SatisfiesSecondOrderGrowthOn`, infinite-dimensional operator-norm stability of subspace coercivity, finite-dimensional sharp quadratic growth (`c < κ / 2`) under SSOC (`gradHessian` and `ContDiffAt ℝ 2` forms), local uniqueness of critical points via `HasFDerivAt`, and Ostrowski full-sequence convergence.
5. **Witnesses** on `EuclideanSpace ℝ (Fin 2)` and `ℝ`: interior quadratic on `symUnitBox = [-1, 1]²`, boundary-edge non-degeneracy on `unitBox = [0, 1]²`, concave failure of SSOC and quadratic growth on `[-1, 1]`, and degenerate critical point on `[0, 1]` with quadratic growth.

**Main declarations**

- **Residuals**: `uniformContinuousOn_norm_metricProj_sub_smul_self`, `uniformContinuousOn_norm_metricProj_sub_self`, `norm_metricProj_sub_eq_zero_iff`.
- **Closed graph & LSC**: `mem_normalCone_of_tendsto`, `mem_normalCone_of_tendsto_of_isClosed`, `normalCone_eq_singleton_zero_of_mem_interior`, `norm_projectedGradient_le_of_eventually_le`, `eventually_lt_norm_projectedGradient`, `norm_projectedGradient_le_liminf`, `lowerSemicontinuousWithinAt_norm_projectedGradient`, `lowerSemicontinuousOn_norm_projectedGradient`, `projectedGradient_eq_zero_of_tendsto_zero`, `neg_mem_normalCone_of_tendsto_projectedGradient_zero`, `metricProj_sub_eq_of_tendsto_projectedGradient_zero`, `projectedGradient_eq_zero_of_tendsto_zero_of_isClosed`.
- **Non-degeneracy**: `IsNonDegenerateCriticalPoint`, `normalConeOrthogonal`, `bouligandTangentCone_subset_polarCone_normalCone`, `normalConeOrthogonal_subset_bouligandTangentCone`, `mem_normalConeOrthogonal_of_mem_polarCone`, `mem_normalConeOrthogonal_of_mem_bouligandTangentCone`, `inner_eq_zero_of_mem_bouligandTangentCone`, `sub_mem_normalConeOrthogonal_of_inner_le_zero`.
- **Products**: `isNonDegenerateCriticalPoint_productSet_iff`, `mem_normalConeOrthogonal_productSet_iff`.
- **SSOC & isolation**: `SatisfiesSecondOrderGrowthOn`, `inner_coercive_of_opNorm_sub_le`, `eventually_inner_coercive_of_continuousWithinAt`, `eventually_inner_coercive_of_continuousAt`, `exists_radius_secondOrderGrowth_of_ssoc`, `satisfiesSecondOrderGrowthOn_of_ssoc`, `satisfiesSecondOrderGrowthOn_of_contDiffAt_ssoc`, `exists_closedBall_unique_criticalPoint_of_hasFDerivAt`, `exists_closedBall_unique_criticalPoint_of_ssoc`, `exists_ball_unique_criticalPoint_of_ssoc`, `tendsto_of_mapClusterPt_ssoc`.
- **Witnesses**: `symUnitBox`, `halfNormSq_symUnitBox_ssoc_witness`, `unitBox_edge_nonDegenerate_witness`, `negHalfSq_fails_ssoc_and_growth_witness`, `halfSq_unitInterval_degenerate_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Calamai & Moré 1987](https://doi.org/10.1007/bf02592073), *Projected gradient methods for linearly constrained problems*; [Burke & Moré 1988](https://doi.org/10.1137/0725068), *On the Identification of Active Constraints*; [Moré & Sorensen 1983](https://doi.org/10.1137/0904038), *Computing a Trust Region Step*


### Safeguarded Steihaug–Toint Truncated Conjugate Gradient

`PaperLib.Optimization.TrustRegion.SteihaugCG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/SteihaugCG.lean) · 76 public theorems · 11 definitions · 1,002 lines

Flags: 1 formalization caveat

Layer 3 formalization of the safeguarded Steihaug–Toint truncated conjugate gradient (sCG) method for minimizing `p ↦ ⟪g, p⟫ + (1 / 2) * ⟪p, H p⟫` over an arbitrary closed convex trust-region domain `S : Set E` (containing `0`) in a real inner product space `E`.

**Main declarations**

- **Feasible step caps & ray exits**: `Optimization.IsFeasibleStepCap`, `Optimization.rayExitStep` (`_def`, `_nonneg`, `_zero_dir`, `le_rayExitStep`, `rayExitStep_le`, `_mono`), `Optimization.add_smul_rayExitStep_mem`, `Optimization.mem_of_le_rayExitStep`, `Optimization.isFeasibleStepCap_rayExitStep`, `Optimization.rayExitStep_biInter`, `Optimization.rayExitStep_iInter`, `Optimization.rayExitStep_inter`, `Optimization.bddAbove_rayExitSet_of_isBounded`, `Optimization.add_smul_rayExitStep_mem_of_isBounded`, `Optimization.mem_of_le_rayExitStep_of_isBounded`, `Optimization.isFeasibleStepCap_rayExitStep_of_isBounded`, `Optimization.rayExitStep_eq_inf_of_bounded`, `Optimization.rayExitStep_iInter_of_isBounded`, `Optimization.rayExitStep_closedBall_zero`.
- **Quadratic model & state machine**: `Optimization.quadObj` (`_def`, `_zero`, `_add_smul`), `Optimization.SteihaugState` (`mk_p`--`mk_truncated`), `Optimization.steihaugInit`, `Optimization.IsInteriorStep`, `Optimization.steihaugStep`, `Optimization.steihaugStep_cases`, `Optimization.steihaugIter`, `Optimization.steihaugIter_eq_of_halted`.
- **Invariants, conjugacy, curvature recurrence & decrease**: `Optimization.steihaugIter_residual`, `Optimization.steihaugIter_halted_of_truncated`, `Optimization.steihaugIter_truncated_eq_false_of_not_halted`, `Optimization.steihaugIter_halted_iff_of_not_truncated`, `Optimization.steihaugIter_norm_residual_le_of_halted_not_truncated`, `Optimization.steihaugIter_lt_norm_residual_of_not_halted`, `Optimization.steihaugIter_r_ne_zero_of_not_halted`, `Optimization.steihaugIter_mem`, `Optimization.steihaugIter_inner_r_d`, `Optimization.steihaugIter_d_ne_zero_of_not_halted`, `Optimization.steihaugIter_inner_r_next_d`, `Optimization.steihaugIter_inner_r_H_d`, `Optimization.steihaugIter_inner_r_next_r`, `Optimization.steihaugIter_inner_d_H_d_next`, `Optimization.steihaugIter_curv_recurrence`, `Optimization.quadObj_steihaugStep_eq_of_interior`, `Optimization.quadObj_steihaugStep_le_of_boundary`, `Optimization.quadObj_steihaugStep_le_of_nonpos_curv`, `Optimization.quadObj_steihaugStep_le`, `Optimization.quadObj_steihaugIter_succ_le`, `Optimization.quadObj_steihaugIter_antitone`, `Optimization.quadObj_steihaugIter_nonpos`.
- **Concrete 2D witnesses**: `Optimization.steihaug_diag_posDef_witness`, `Optimization.steihaug_negCurv_witness`, `Optimization.rayExitStep_inter_not_min_of_unbounded`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Steihaug 1983](https://doi.org/10.1137/0720042), *The Conjugate Gradient Method and Trust Regions in Large Scale Optimization*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*


### Orthonormal-Column Subspace Updates and Regularized Projected Curvature

`PaperLib.Optimization.TrustRegion.SubspaceUpdate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/TrustRegion/SubspaceUpdate.lean) · 56 public theorems · 6 definitions · 766 lines

Layer 3 formalization of orthonormal-column basis matrices (`Sᵀ * S = 1`), max-correlation column selection with deterministic least-index tie-breaking, exact single-column orthogonal residual replacement, span containment and in-subspace sign-flip invariance, full-dimension specialization, and regularized projected curvature matrices `B = (F * S)ᵀ * (F * S) + α • 1` with exact incremental one-column / one-row updates.

**Main declarations**

- **Orthonormal-column basis matrices**: `Optimization.HasOrthonormalCols` (`_def`, `_iff`, `_iff_col_dotProduct`, `_col_dotProduct`, `_col_dotProduct_self`, `_col_dotProduct_ne`, `_one`), `Optimization.HasOrthonormalCols.transpose_mulVec_mulVec`, `Optimization.HasOrthonormalCols.dotProduct_mulVec`, `Optimization.HasOrthonormalCols.norm_toLp_mulVec`, `Optimization.HasOrthonormalCols.mulVec_injective`, `Optimization.HasOrthonormalCols.mul_transpose_eq_one`, `Optimization.HasOrthonormalCols.range_mulVecLin_eq_top`.
- **Max-correlation selection & orthogonal column replacement**: `Optimization.maxAbsCorrIdx` (`_def`, `_spec`, `_le_of_eq`, `_coeff_ne_zero`), `Optimization.colResidual` (`_def`, `_eq_sub_updateCol_zero_mulVec`, `_dotProduct_col_eq_zero`, `_smul`, `_mulVec`, `_eq_zero_iff_mem_range_updateCol_zero`), `Optimization.replaceOrthonormalCol` (`_def`, `_of_eq_zero`, `_of_ne_zero`, `_col_ne`, `_col_self_of_ne_zero`, `hasOrthonormalCols_updateCol`, `hasOrthonormalCols_replaceOrthonormalCol`, `mem_range_replaceOrthonormalCol`, `replaceOrthonormalCol_mulVec`, `range_replaceOrthonormalCol_mulVec_eq`, `replaceOrthonormalCol_square`, `range_replaceOrthonormalCol_square_eq_top`).
- **Regularized projected curvature & incremental update**: `Optimization.ambientCurvature` (`_def`, `_isHermitian`, `_dotProduct_mulVec`, `_posDef`), `Optimization.reducedCurvature` (`_def`, `_empty`, `_isHermitian`, `_dotProduct_mulVec`, `_coercive`, `_posDef`, `_eq_conj_ambientCurvature`), `Optimization.reducedCurvature_updateCol_col`, `Optimization.reducedCurvature_updateCol_row`, `Optimization.reducedCurvature_updateCol_eq`, `Optimization.reducedCurvature_updateCol_of_ne`.
- **Concrete `[Nontrivial]` witnesses**: `Optimization.hasOrthonormalCols_fin3_fin2_witness`, `Optimization.not_hasOrthonormalCols_fin3_fin2_witness`, `Optimization.replaceOrthonormalCol_strict_span_change_witness`, `Optimization.replaceOrthonormalCol_sign_flip_invariance_witness`, `Optimization.reducedCurvature_updateCol_fin2_witness`.

**Sources**: [Conn, Gould & Toint 2000](https://doi.org/10.1137/1.9780898719857), *Trust Region Methods*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Yuan 2015](https://doi.org/10.1007/s10107-015-0893-2), *Recent advances in trust region algorithms*; [Steihaug 1983](https://doi.org/10.1137/0720042), *The Conjugate Gradient Method and Trust Regions in Large Scale Optimization*


