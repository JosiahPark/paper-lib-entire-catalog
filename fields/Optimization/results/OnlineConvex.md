# Online Convex

Area `PaperLib.Optimization.OnlineConvex` of DeepMind's PaperLib: 16 modules, 610 public theorems, 98 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaGrad` | 42 | Diagonal and Full-Matrix AdaGrad Regret Bounds |
| `BlockPrimalDual` | 50 | Blockwise Primal-Dual Online Convex Optimization Bounds |
| `Consensus` | 73 | Multi-Agent Belief Consensus, Spectral Contraction, and Dispersion Bounds |
| `ContinuousHedge` | 28 | Continuous Exponential Weights (Hedge) on the Unit Hypercube |
| `DiscountedFTRL` | 41 | Scale-Free Follow-the-Regularized-Leader and Discounted Regret |
| `DiscountedRegret` | 34 | Causal Online Learners, Composite Discounted OMD, and EMA Variance Bounds |
| `DynamicRegret` | 54 | Adaptive Multi-Expert Dynamic Regret via Virtual Queues |
| `FTRL` | 34 | Follow-the-Regularized-Leader (FTRL) Regret and Saddle-Point Convergence |
| `Ftrl` | 45 | Adaptive-Optimistic FTRL and Anytime Online-to-Batch Conversion |
| `HilbertCoinBetting` | 36 | Hilbert-Space Coin-Betting, Projection Reduction, and the Krichevsky–Trofimov Gamma Potential |
| `LinearLowerBound` | 13 | Linear Lower Bounds for Online Convex Optimization |
| `MetaGrad` | 60 | Anytime Full-Matrix Sleeping-Grid MetaGrad |
| `ProjectedDynamicRegret` | 38 | Dynamic Regret, Block Partitions, Projected Gradient Bounds, and Shrunk-Set Geometry |
| `ProjectedGradient` | 19 | Online Projected Gradient Descent in Hilbert Spaces and on the Probability Simplex |
| `ProjectedOGD` | 19 | Projected Online Gradient Descent and Static Regret |
| `VirtualQueue` | 24 | Virtual-Queue Proximal Step and One-Step Online Convex Optimization Inequality |

### Diagonal and Full-Matrix AdaGrad Regret Bounds

`PaperLib.Optimization.OnlineConvex.AdaGrad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/AdaGrad.lean) · 42 public theorems · 9 definitions · 1,461 lines

Flags: 1 formalization caveat

Adaptive subgradient mirror descent (Diagonal and Full-Matrix AdaGrad) on nonempty closed convex subsets `K ⊆ EuclideanSpace ℝ (Fin d)` with weighted positive-definite quadratic projections:

1. **PSD quadratic norms, dual norms, and trace-bounded sets**: `Optimization.psdQuadNormSq`, `Optimization.psdDualNormSq`, `Optimization.traceBoundedPSDSet`, `Optimization.traceBoundedPDSet`, the trace-norm upper bound `Optimization.psdQuadNormSq_le_trace_mul_norm_sq`, and the Cauchy–Schwarz inequality `Optimization.inner_le_sqrt_psdDualNormSq_mul_sqrt_psdQuadNormSq`.
2. **Matrix fractional-power potential and trace inequalities**: the rank-one inverse-square-root potential step `Optimization.matrix_adaGrad_potential_step` and the Frobenius trace bound `Optimization.trace_rpow_half_le_sqrt_dim_mul_trace_inv_mul`.
3. **Weighted PSD projection**: `Optimization.psdProj`, existence of minimizers on nonempty closed sets for positive definite metrics (`Optimization.exists_isMinOn_psdQuadNormSq`), variational inequality (`Optimization.psdProj_var_ineq`), Pythagorean contraction (`Optimization.psdProj_pythagorean_le`), and one-step mirror descent inequality (`Optimization.psdProj_one_step_inner_le`).
4. **Diagonal and Full-Matrix AdaGrad rollouts and regret bounds**: `Optimization.diagAdaGradGram`, `Optimization.diagAdaGradSeq`, `Optimization.diagAdaGrad_regret_le`, `Optimization.fullAdaGradGram`, `Optimization.fullAdaGradSeq`, and `Optimization.fullAdaGrad_regret_le`.
5. **Non-vacuity and sharpness witnesses**: concrete rollout witnesses `Optimization.diagAdaGrad_regret_real_witness`, `Optimization.fullAdaGrad_regret_real_witness`, and the unbounded-domain counterexample `Optimization.exists_not_diagAdaGrad_regret_of_unbounded`.

**Main declarations**

- `Optimization.psdQuadNormSq`, `Optimization.psdQuadNormSq_nonneg`, `Optimization.psdQuadNormSq_le_trace_mul_norm_sq`.
- `Optimization.psdDualNormSq`, `Optimization.psdDualNormSq_nonneg`, `Optimization.inner_le_sqrt_psdDualNormSq_mul_sqrt_psdQuadNormSq`, `Optimization.inner_sq_le_psdDualNormSq_mul_psdQuadNormSq`.
- `Optimization.traceBoundedPSDSet`, `Optimization.traceBoundedPDSet`.
- `Optimization.matrix_adaGrad_potential_step`, `Optimization.trace_rpow_half_le_sqrt_dim_mul_trace_inv_mul`.
- `Optimization.psdProj`, `Optimization.psdProj_mem`, `Optimization.psdProj_var_ineq`, `Optimization.psdProj_pythagorean_le`, `Optimization.psdProj_one_step_inner_le`.
- `Optimization.diagAdaGradGram`, `Optimization.diagAdaGradSeq`, `Optimization.diagAdaGrad_regret_le`.
- `Optimization.fullAdaGradGram`, `Optimization.fullAdaGradSeq`, `Optimization.fullAdaGrad_regret_le`.
- `Optimization.diagAdaGrad_regret_real_witness`, `Optimization.fullAdaGrad_regret_real_witness`, `Optimization.exists_not_diagAdaGrad_regret_of_unbounded`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Duchi, Hazan & Singer 2011](https://doi.org/10.5555/1953048.2021068), *Adaptive Subgradient Methods for Online Learning and Stochastic Optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Shalev-Shwartz 2012](https://doi.org/10.1561/2200000018), *Online learning and online convex optimization*


### Blockwise Primal-Dual Online Convex Optimization Bounds

`PaperLib.Optimization.OnlineConvex.BlockPrimalDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/BlockPrimalDual.lean) · 50 public theorems · 3 definitions · 927 lines

Reusable primitives for blockwise primal-dual online convex optimization over dependent Euclidean product spaces `PiLp 2 E` and dual box domains `[0, Λ_max]^m`:

1. **Single-block embeddings (`Optimization.blockSingle`)**: coordinate-block injection `WithLp.toLp 2 (Pi.single i v)` in `PiLp 2 E`, coordinate evaluation, linearity, `ℓ²`-norm isometry, and left/right inner-product identities.
2. **Block gradients (`Optimization.blockGradient`)**: blockwise components `(gradient f x) i` of Hilbert-space gradients on `PiLp 2 E`, coordinate norm bounds, and `ℓ²` squared-norm decomposition.
3. **Blockwise projected updates onto `Optimization.productSet`**: coordinate-splitting formula `Optimization.metricProj_productSet_sub_blockSingle` showing that a single-block step changes only the updated coordinate block, and the one-step squared-distance bound `Optimization.norm_metricProj_sub_blockSingle_sq_le`.
4. **First-order convexity and Lipschitz-gradient inequalities**: tangent-plane lower bound `Optimization.add_inner_gradient_sub_le_of_convexOn` on arbitrary convex subsets, Lipschitz continuity from bounded gradients `Optimization.abs_sub_le_of_convexOn_norm_gradient_le`, and smoothness bounds `Optimization.inner_gradient_sub_le_of_lipschitz` and `Optimization.norm_blockGradient_sub_le_of_lipschitz`.
5. **Dual box projections (`Optimization.dualBox`) and unclipped constraint bounds**: geometry and `√m * Λ_max` norm bound on `[0, Λ_max]^m`, explicit coordinatewise box projection formula `Optimization.metricProj_dualBox_apply`, one-step dual drift inequality `Optimization.norm_metricProj_dualBox_sub_sq_le`, pseudo-gradient norm bound `Optimization.norm_blockPseudoGradient_le`, and the telescoping cumulative constraint bound `Optimization.sum_le_div_alpha_of_unclipped_dualBox` when dual updates do not clip above `Λ_max`.
6. **Step-size power-law identities and counterexamples**: algebraic identities for `α = (T : ℝ) ^ (-c)` (`Optimization.inv_tpow_neg_eq`, `Optimization.tpow_neg_mul_nat_eq`) and sharpness counterexamples for upper dual-box clipping and convexity.

**Main declarations**

- **Single-block embeddings**: `Optimization.blockSingle`, `Optimization.blockSingle_def`, `Optimization.blockSingle_apply_self`, `Optimization.blockSingle_apply_of_ne`, `Optimization.blockSingle_apply_of_ne'`, `Optimization.blockSingle_apply`, `Optimization.blockSingle_zero`, `Optimization.blockSingle_add`, `Optimization.blockSingle_smul`, `Optimization.blockSingle_neg`, `Optimization.blockSingle_sub`, `Optimization.norm_blockSingle`, `Optimization.inner_blockSingle_left`, `Optimization.inner_blockSingle_right`.
- **Blockwise gradients**: `Optimization.blockGradient`, `Optimization.blockGradient_def`, `Optimization.blockGradient_apply`, `Optimization.norm_blockGradient_le`, `Optimization.sum_norm_blockGradient_sq`, `Optimization.inner_blockGradient_eq`, `Optimization.inner_gradient_eq_sum_blockGradient`.
- **Blockwise projected steps**: `Optimization.metricProj_productSet_sub_blockSingle`, `Optimization.metricProj_productSet_sub_blockSingle_self`, `Optimization.metricProj_productSet_sub_blockSingle_of_ne`, `Optimization.norm_metricProj_sub_sq_le`, `Optimization.norm_metricProj_sub_blockSingle_sq_le`.
- **Convexity and smoothness gradient inequalities**: `Optimization.add_inner_gradient_sub_le_of_convexOn`, `Optimization.abs_sub_le_of_convexOn_norm_gradient_le`, `Optimization.abs_sub_le_of_convexOn_differentiableOn_norm_gradient_le`, `Optimization.inner_gradient_sub_le_of_lipschitz`, `Optimization.inner_gradient_sub_apply_le_of_lipschitz`, `Optimization.norm_blockGradient_sub_le_of_lipschitz`.
- **Dual box projections and constraint bounds**: `Optimization.dualBox`, `Optimization.dualBox_def`, `Optimization.mem_dualBox_iff`, `Optimization.nonempty_dualBox`, `Optimization.isClosed_dualBox`, `Optimization.convex_dualBox`, `Optimization.norm_le_sqrt_mul_of_mem_dualBox`, `Optimization.metricProj_dualBox_apply`, `Optimization.metricProj_dualBox_apply_eq_min_max`, `Optimization.norm_metricProj_dualBox_sub_sq_le`, `Optimization.norm_blockPseudoGradient_le`, `Optimization.sum_le_div_alpha_of_unclipped_dualBox`, `Optimization.sum_le_div_alpha_of_unclipped_dualBox_fin`.
- **Step-size power-law identities**: `Optimization.inv_tpow_neg_eq`, `Optimization.div_tpow_neg_eq`, `Optimization.tpow_neg_mul_nat_eq`.
- **Sharpness counterexamples**: `Optimization.exists_dualBox_clipped_gt_div_alpha`, `Optimization.exists_nonconvex_not_inner_gradient_sub_le`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Yi, Li, Xie & Johansson 2020](https://doi.org/10.1109/tsp.2020.2964200), *Distributed online convex optimization with time-varying coupled inequality constraints*


### Multi-Agent Belief Consensus, Spectral Contraction, and Dispersion Bounds

`PaperLib.Optimization.OnlineConvex.Consensus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/Consensus.lean) · 73 public theorems · 7 definitions · 1,397 lines

Flags: 1 formalization caveat

Reusable optimization infrastructure for multi-agent belief consensus, spectral dispersion contraction under symmetric positive semidefinite doubly stochastic mixing, and perturbed projected consensus recursions on `PiLp 2 (ι → E)` over any real inner product space `E`:

1. **Network average, consensus replication, and dispersion measures**: the network arithmetic average `Optimization.agentAvg`, consensus embedding `Optimization.consensusReplicate`, squared consensus dispersion `Optimization.consensusDispersionSq` (with coordinate sum, pairwise sum, Kronecker centering projection, and parallel-axis identities), and Euclidean dispersion `Optimization.consensusDispersion`.
2. **Projection non-expansiveness**: coordinatewise metric projection onto any nonempty closed convex set `X ⊆ E` does not increase consensus dispersion (`Optimization.consensusDispersionSq_metricProj_le`, `Optimization.consensusDispersion_metricProj_le`).
3. **Doubly stochastic mixing and spectral contraction**: average preservation (`Optimization.agentAvg_kronIdMap`), consensus-point distance contraction (`Optimization.sum_norm_kronIdMap_sub_sq_le`), second-largest eigenvalue bound `Optimization.secondLargestEigenvalueMax`, and sharp spectral dispersion contraction (`Optimization.consensusDispersionSq_kronIdMap_le`, `Optimization.consensusDispersion_kronIdMap_le`).
4. **Perturbed projected consensus recursions**: Young-type quadratic dispersion recursion (`Optimization.consensusDispersionSq_proj_kronIdMap_sub_le`), triangle-inequality recursion (`Optimization.consensusDispersion_proj_kronIdMap_sub_le`), and finite-horizon linear contraction summation (`Optimization.sum_le_of_linear_contraction`).
5. **Non-vacuity and sharpness witnesses**: concrete lazy-cycle doubly stochastic PSD witness on `Fin 3` together with counterexamples demonstrating necessity of positive semidefiniteness and double stochasticity.

**Main declarations**

- `Optimization.agentAvg`, `Optimization.agentAvg_def`, `Optimization.agentAvg_consensusReplicate`.
- `Optimization.consensusReplicate`, `Optimization.consensusReplicate_def`, `Optimization.consensusReplicate_apply`.
- `Optimization.consensusDispersionSq`, `Optimization.consensusDispersionSq_def`, `Optimization.consensusDispersionSq_eq_sum`, `Optimization.consensusDispersionSq_nonneg`, `Optimization.consensusDispersionSq_eq_sum_pair`, `Optimization.consensusDispersionSq_le_sum_norm_sq`, `Optimization.norm_sub_sq_le_two_mul_consensusDispersionSq`.
- `Optimization.consensusDispersion`, `Optimization.consensusDispersion_def`, `Optimization.consensusDispersion_nonneg`, `Optimization.consensusDispersion_sq`, `Optimization.consensusDispersion_eq_zero_iff`.
- `Optimization.consensusDispersionSq_metricProj_le`, `Optimization.consensusDispersion_metricProj_le`.
- `Optimization.inner_kronIdMap_left`, `Optimization.kronIdMap_consensusReplicate_of_mem_doublyStochastic`, `Optimization.agentAvg_kronIdMap`, `Optimization.sum_norm_kronIdMap_sub_sq_le`, `Optimization.consensusDispersionSq_kronIdMap_le_of_doublyStochastic`.
- `Optimization.secondLargestEigenvalueMax`, `Optimization.secondLargestEigenvalueMax_def`, `Optimization.secondLargestEigenvalueMax_nonneg`, `Optimization.secondLargestEigenvalueMax_le_one`, `Optimization.consensusDispersionSq_kronIdMap_le`, `Optimization.consensusDispersion_kronIdMap_le`, `Optimization.consensusDispersionSq_kronIdMap_pow_le`, `Optimization.consensusDispersion_kronIdMap_pow_le`.
- `Optimization.consensusDispersionSq_proj_kronIdMap_sub_le`, `Optimization.consensusDispersionSq_proj_kronIdMap_sub_le_one_sub`, `Optimization.consensusDispersion_proj_kronIdMap_sub_le`, `Optimization.le_of_linear_contraction`, `Optimization.sum_le_of_linear_contraction_seq`, `Optimization.sum_le_of_linear_contraction`.
- `Optimization.lazyCycleMatrixThree`, `Optimization.lazyCycleMatrixThree_consensus_witness`, `Optimization.exists_not_posSemidef_doublyStochastic_fin_three`, `Optimization.exists_not_doublyStochastic_posSemidef_fin_three`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nedić, Ozdaglar & Parrilo 2010](https://doi.org/10.1109/tac.2010.2041686), *Constrained consensus and optimization in multi-agent networks*; [Shahrampour & Jadbabaie 2018](https://doi.org/10.1109/tac.2017.2743462), *Distributed online optimization in dynamic environments using mirror descent*


### Continuous Exponential Weights (Hedge) on the Unit Hypercube

`PaperLib.Optimization.OnlineConvex.ContinuousHedge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/ContinuousHedge.lean) · 28 public theorems · 5 definitions · 704 lines

Standard-axiom continuous exponential weights (Hedge) with time-varying learning rates on measurable spaces and on the `m`-dimensional unit hypercube `[0, 1]^m` endowed with product Lebesgue probability measure `unitCubeProbMeasure m`, reusing `InformationTheory.expWeightsUpdate`, `InformationTheory.log_integral_exp_mul_le_of_mem_Icc`, and `Optimization.sum_inv_sqrt_add_one_le_two_sqrt`: the soft-minimum potential `softMinPotential` and its step-size monotonicity (`softMinPotential_mono_step`), time-varying continuous Hedge regret bounds via Hoeffding's CGF inequality and volume lower bounds, explicit `O(√(m n log n))` regret for Lipschitz rewards and for nonnegative one-sided monotone rewards vanishing on the upper-boundary faces, and positive and boundary-sharpness witnesses on `[0, 1]` and `[0, 1]^2`.

**Main declarations**

- Unit hypercube & measure: `Optimization.unitCube`, `Optimization.unitCube_def`, `Optimization.mem_unitCube_iff`, `Optimization.measurableSet_unitCube`, `Optimization.unitCubeProbMeasure`, `Optimization.unitCubeProbMeasure_def`, `Optimization.isProbabilityMeasure_unitCubeProbMeasure`, `Optimization.unitCubeProbMeasure_pi_Icc`, `Optimization.unitCubeProbMeasure_apply_unitCube`, `Optimization.ae_mem_unitCube`.
- Soft-minimum potential & Hedge iterates: `Optimization.softMinPotential`, `Optimization.softMinPotential_def`, `Optimization.softMinPotential_zero_step`, `Optimization.softMinPotential_zero_loss`, `Optimization.softMinPotential_mono_step`, `Optimization.softMinPotential_le_of_forall_le`, `Optimization.continuousHedgeCumLoss`, `Optimization.continuousHedgeCumLoss_def`, `Optimization.continuousHedgeCumLoss_zero`, `Optimization.continuousHedgeCumLoss_succ`, `Optimization.continuousHedgeWeights`, `Optimization.continuousHedgeWeights_def`, `Optimization.continuousHedgeWeights_zero`, `Optimization.isProbabilityMeasure_continuousHedgeWeights`.
- Regret bounds & witnesses: `Optimization.continuousHedge_step_le_softMinPotential_sub`, `Optimization.continuousHedge_regret_le_krichene`, `Optimization.continuousHedge_reward_regret_le_of_subcube`, `Optimization.continuousHedge_reward_regret_lipschitz_le`, `Optimization.continuousHedge_reward_regret_oneSided_of_upperBoundaryZero`, `Optimization.continuousHedge_reward_regret_unitInterval`, `Optimization.oneSided_modulus_of_lipschitz_mul_monotone`, `Optimization.continuousHedge_unitInterval_piecewise_witness`, `Optimization.not_continuousHedge_regret_sublinear_without_upperBoundaryFaces_witness`, `Optimization.not_continuousHedge_regret_sublinear_without_nonneg_witness`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Shalev-Shwartz 2012](https://doi.org/10.1561/2200000018), *Online learning and online convex optimization*; [Dalalyan & Tsybakov 2008](https://doi.org/10.1007/s10994-008-5051-0), *Aggregation by exponential weighting, sharp PAC-Bayesian bounds and sparsity*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*


### Scale-Free Follow-the-Regularized-Leader and Discounted Regret

`PaperLib.Optimization.OnlineConvex.DiscountedFTRL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/DiscountedFTRL.lean) · 41 public theorems · 5 definitions · 884 lines

Flags: 1 formalization caveat

Reusable online convex optimization infrastructure for scale-free Follow-the-Regularized- Leader (`Optimization.scaleFreeFTRL`) and exponentially discounted online linear optimization (`Optimization.discountedRegret`, `Optimization.discountedFTRL`) on real inner product spaces `E`:

1. **Euclidean closed-ball clipping (`Optimization.clipBall`)**: explicit radial clipping `min (D / ‖x‖) 1 • x`, coincidence with `TauCeti.projClosedBall 0 D` for `0 ≤ D`, continuity, measurability on Borel spaces, and scalar specialization on `ℝ`.
2. **Scale-free FTRL (`Optimization.scaleFreeFTRL`, `Optimization.scaleFreeFTRLObj`)**: closed-form clipped normalized-gradient-sum updates, positive-scaling invariance (`scaleFreeFTRL_const_smul`), measurability under `[MeasurableAdd₂ E]`, variational optimality over `Metric.closedBall 0 D` (`Optimization.isMinOn_scaleFreeFTRLObj`, `Optimization.scaleFreeFTRLObj_add_norm_sq_le`), and the gradient-adaptive regret bound `∑ t < T, ⟪v t, scaleFreeFTRL D v t - u⟫ ≤ (7 / 2) * D * √(∑ t < T, ‖v t‖ ^ 2)` (and its `4`-factor corollary `Optimization.scaleFreeFTRL_regret_le`).
3. **Discounted regret and discounted scale-free FTRL (`Optimization.discountedRegret`, `Optimization.discountedFTRL`)**: exponential discounting `β ^ (T - 1 - s)` reduced via `β ^ T`-rescaled gradients `s ↦ (β ^ (s + 1))⁻¹ • g s` to `scaleFreeFTRL`, explicit clipped weighted-gradient-sum representation (`Optimization.discountedFTRL_eq_neg_clipBall`), positive scaling invariance, measurability, and the discounted adaptive regret bounds `Optimization.discountedFTRL_regret_le_seven_halves` and `Optimization.discountedFTRL_regret_le`.
4. **Positive and sharpness witnesses**: concrete `EuclideanSpace ℝ (Fin 2)` trajectory with strictly active clipping (`Optimization.discountedFTRL_finTwo_witness`), plus `ℝ` counterexamples for `‖u‖ > D` and omission of the `1 / 2` regularizer factor.

**Main declarations**

- `Optimization.clipBall`, `Optimization.clipBall_def`, `Optimization.clipBall_zero`, `Optimization.clipBall_of_norm_le`, `Optimization.clipBall_of_lt_norm`, `Optimization.norm_clipBall_le`, `Optimization.norm_clipBall_le_norm`, `Optimization.clipBall_eq_projClosedBall`, `Optimization.continuous_clipBall`, `Optimization.measurable_clipBall`, `Optimization.clipBall_real_eq`.
- `Optimization.scaleFreeFTRL`, `Optimization.scaleFreeFTRL_def`, `Optimization.scaleFreeFTRL_zero`, `Optimization.scaleFreeFTRL_of_sum_norm_sq_eq_zero`, `Optimization.norm_scaleFreeFTRL_le`, `Optimization.scaleFreeFTRL_const_smul`, `Optimization.measurable_scaleFreeFTRL`.
- `Optimization.scaleFreeFTRLObj`, `Optimization.scaleFreeFTRLObj_def`, `Optimization.scaleFreeFTRLObj_apply`, `Optimization.isMinOn_scaleFreeFTRLObj`, `Optimization.scaleFreeFTRLObj_add_norm_sq_le`, `Optimization.scaleFreeFTRL_regret_le_seven_halves`, `Optimization.scaleFreeFTRL_regret_le`.
- `Optimization.discountedRegret`, `Optimization.discountedRegret_def`, `Optimization.discountedRegret_zero`, `Optimization.discountedRegret_eq_pow_mul_sum`.
- `Optimization.discountedFTRL`, `Optimization.discountedFTRL_def`, `Optimization.discountedFTRL_zero`, `Optimization.norm_discountedFTRL_le`, `Optimization.discountedFTRL_eq_neg_clipBall`, `Optimization.discountedFTRL_const_smul`, `Optimization.measurable_discountedFTRL`, `Optimization.discountedFTRL_regret_le_seven_halves`, `Optimization.discountedFTRL_regret_le`.
- `Optimization.discountedFTRL_finTwo_witness`, `Optimization.exists_not_scaleFreeFTRL_regret_of_norm_gt`, `Optimization.exists_not_isMinOn_without_half_scaleFreeFTRL`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Orabona & Pál 2018](https://doi.org/10.1016/j.tcs.2017.11.021), *Scale-free online learning*; [Shalev-Shwartz 2012](https://doi.org/10.1561/2200000018), *Online learning and online convex optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*


### Causal Online Learners, Composite Discounted OMD, and EMA Variance Bounds

`PaperLib.Optimization.OnlineConvex.DiscountedRegret` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/DiscountedRegret.lean) · 34 public theorems · 8 definitions · 1,479 lines

Reusable optimization infrastructure for causal online learning with discounted regret on quadratically regularized linear losses, composite discounted online mirror descent (OMD), and exponential-moving-average (EMA) geometric variance bounds on real inner product spaces `E`:

1. **Causal online learners and discounted regret**: `Optimization.OnlineLearner`, `Optimization.onlineRollout`, `Optimization.quadRegLinearLoss`, and `Optimization.quadRegDiscountedRegret` with definitional and recursive simp/grind APIs.
2. **Composite discounted OMD (`Optimization.discountedOMD`)**: closed-form causal update `Optimization.discountedOMDAction`, rollout recurrences `Optimization.onlineRollout_discountedOMD_zero` and `Optimization.onlineRollout_discountedOMD_succ`, exact Lyapunov inner-product identity (`Optimization.discountedOMD_one_step_eq`), pointwise discounted regret bound (`Optimization.discountedOMD_discountedRegret_le_of_pos`), and probability-space expected discounted regret bounds (`Optimization.discountedOMD_expected_discountedRegret_le_of_norm_le` and `Optimization.discountedOMD_expected_discountedRegret_le`).
3. **Exponential moving averages and geometric variance bounds**: `Optimization.emaWeight`, `Optimization.emaIterate`, weight positivity and normalization (`Optimization.emaWeight_pos`, `Optimization.sum_emaWeight_eq_one`, `Optimization.emaIterate_eq_div_sum`), bias-variance perturbation decomposition (`Optimization.emaVariance_decomp`), pairwise difference variance bounds (`Optimization.emaVariance_pair_bound`, `Optimization.emaVariance_pair_bound_pred`), geometric double-sum bound (`Optimization.geomDoubleSum_le`), and time-averaged weighted EMA variance bound (`Optimization.weightedEmaVariance_sum_le`).
4. **Non-vacuity and sharpness witnesses**: concrete `EuclideanSpace ℝ (Fin 2)` witness `Optimization.exists_discountedOMD_regret_witness_euclidean2` and undiscounted sharpness witness `Optimization.exists_discountedRegret_beta_one_gt`.

**Main declarations**

- `Optimization.OnlineLearner`, `Optimization.onlineRollout`, `Optimization.onlineRollout_def`, `Optimization.onlineRollout_apply`.
- `Optimization.quadRegLinearLoss`, `Optimization.quadRegLinearLoss_def`, `Optimization.quadRegLinearLoss_apply`, `Optimization.quadRegDiscountedRegret`, `Optimization.quadRegDiscountedRegret_def`, `Optimization.quadRegDiscountedRegret_zero`, `Optimization.quadRegDiscountedRegret_succ`.
- `Optimization.discountedOMDAction`, `Optimization.discountedOMD`, `Optimization.onlineRollout_discountedOMD_zero`, `Optimization.onlineRollout_discountedOMD_succ`, `Optimization.discountedOMD_one_step_eq`, `Optimization.discountedOMD_discountedRegret_le_of_pos`, `Optimization.discountedOMD_expected_discountedRegret_le_of_norm_le`, `Optimization.discountedOMD_expected_discountedRegret_le`.
- `Optimization.emaWeight`, `Optimization.emaIterate`, `Optimization.emaWeight_pos`, `Optimization.sum_emaWeight_eq_one`, `Optimization.emaIterate_eq_div_sum`, `Optimization.emaVariance_decomp`, `Optimization.emaVariance_pair_bound`, `Optimization.emaVariance_pair_bound_pred`, `Optimization.geomDoubleSum_le`, `Optimization.weightedEmaVariance_sum_le`.
- `Optimization.exists_discountedOMD_regret_witness_euclidean2`, `Optimization.exists_discountedRegret_beta_one_gt`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Orabona & Pál 2018](https://doi.org/10.1016/j.tcs.2017.11.021), *Scale-free online learning*


### Adaptive Multi-Expert Dynamic Regret via Virtual Queues

`PaperLib.Optimization.OnlineConvex.DynamicRegret` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/DynamicRegret.lean) · 54 public theorems · 12 definitions · 1,474 lines

Optimization infrastructure for multi-expert adaptive virtual-queue-based online convex optimization (VQB-OCO) on real inner product spaces `E`:

1. **Telescoping expert prior and multi-expert step-size schedule**: the normalized prior `Optimization.telescopingPriorPMF` on `Fin M` (`ρ₀ i = (M + 1) / ((i + 1) * (i + 2) * M)`), logarithmic prior-penalty bound `log (1 / ρ₀ i) ≤ 2 * log (i + 2)`, expert count `Optimization.vqbNumExperts κ T`, adaptive step sizes `Optimization.vqbStepAlpha` and `Optimization.vqbStepBeta`, and ensemble rate `Optimization.vqbHedgeRate`.
2. **Recursive Hedge equivalence and surrogate regret**: one-step multiplicative equivalence `Optimization.hedgeWeight_succ_eq_recursive` for `ProbabilityTheory.hedgeWeight`, and the linearized surrogate-regret bound `Optimization.sum_hedgeForecaster_inner_sub_le`.
3. **Power sums and dynamic squared-norm telescoping**: mean-value power-sum bound `Optimization.sum_add_one_rpow_neg_le` (`∑_{t < T} (t + 1)^{-c} ≤ T^{1 - c} / (1 - c)`) and non-stationary comparator norm-squared telescoping `Optimization.sum_add_one_rpow_mul_norm_sq_sub_le`.
4. **Canonical VQB-OCO rollout and adaptive dynamic regret bounds**: `Optimization.VqbOcoState`, `Optimization.vqbOcoRollout`, the explicit dynamic regret bound `Optimization.vqbOco_dynamicRegret_explicit_le`, and the uniform-constant dynamic regret theorem `Optimization.vqbOco_dynamicRegret_le` (`O(T ^ c * (1 + P_x) ^ (1 - κ) + T ^ (1 - c) * (1 + P_x) ^ κ)`).
5. **Non-vacuity and sharpness witnesses**: concrete rollout witness on `[-1, 1] ⊆ ℝ` together with counterexamples demonstrating failure of `κ = 1 / 2` expert indexing and omission of `+ 2` inside the logarithmic prior bound.

**Main declarations**

- `Optimization.telescopingPriorWeight`, `Optimization.telescopingPriorPMF`, `Optimization.log_inv_toReal_telescopingPriorPMF_le`.
- `Optimization.vqbNumExperts`, `Optimization.vqbStepAlpha`, `Optimization.vqbStepBeta`, `Optimization.vqbHedgeRate`, `Optimization.targetExpertIndex_lt_vqbNumExperts`.
- `Optimization.hedgeWeight_succ_eq_recursive`, `Optimization.sum_hedgeForecaster_inner_sub_le`.
- `Optimization.sum_add_one_rpow_neg_le`, `Optimization.sum_add_one_rpow_mul_norm_sq_sub_le`, `Optimization.pathLength`, `Optimization.pathLength_le_mul_diam`.
- `Optimization.VqbOcoState`, `Optimization.vqbOcoWeights`, `Optimization.vqbOcoRollout`, `Optimization.vqbOco_dynamicRegret_explicit_le`, `Optimization.vqbOco_dynamicRegret_le`, `Optimization.vqbOcoRollout_dynamicRegret_explicit_le`, `Optimization.vqbOcoRollout_dynamicRegret_le`.
- `Optimization.vqbOco_dynamicRegret_real_witness`, `Optimization.exists_targetExpertIndex_ge_vqbNumExperts_of_half`, `Optimization.exists_log_inv_prior_gt_two_log_floor`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Yi, Li, Xie & Johansson 2020](https://doi.org/10.1109/tsp.2020.2964200), *Distributed online convex optimization with time-varying coupled inequality constraints*; [Besbes, Gur & Zeevi 2015](https://doi.org/10.1287/opre.2015.1408), *Non-stationary stochastic optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*


### Follow-the-Regularized-Leader (FTRL) Regret and Saddle-Point Convergence

`PaperLib.Optimization.OnlineConvex.FTRL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/FTRL.lean) · 34 public theorems · 4 definitions · 1,460 lines

Reusable optimization theory under standard Lean axioms for Follow-the-Regularized-Leader (FTRL) on real normed vector spaces and saddle-point duality-gap convergence in convex-concave games:

1. **FTRL objective and strong convexity**: `Optimization.ftrlObj` (`η⁻¹ * (ψ μ - c) + ∑ s ∈ range t, ℓ s μ`) with `@[simp, grind =]` API, preservation of strong convexity (`Optimization.strongConvexOn_ftrlObj`), and continuity on `M` (`Optimization.continuousOn_ftrlObj`).
2. **Derivative-free strong-convexity growth and one-step FTRL stability**: `Optimization.le_of_isMinOn_strongConvexOn` (`f xStar + m / 2 * ‖x - xStar‖ ^ 2 ≤ f x` via directional segment limits without differentiability), `Optimization.ftrl_one_step_le` (`(F x₁ + ℓ x₁) - (F x₂ + ℓ x₂) ≤ L ^ 2 / (2 * σ)`), and iterate stability `Optimization.norm_sub_le_of_isMinOn_strongConvexOn` (`‖x₁ - x₂‖ ≤ L / σ`).
3. **General and $O(\sqrt{T})$ FTRL regret bounds**: 0-based `Optimization.ftrl_regret_le` and one-step-shifted `Optimization.ftrl_regret_shifted_le` under antitone positive step sizes, together with square-root step-size `Optimization.ftrlSqrtStep` bounds `Optimization.ftrl_regret_sqrt_le`, `Optimization.ftrl_regret_sqrt_le_of_le`, and `Optimization.ftrl_regret_shifted_sqrt_le` via `Optimization.sum_add_one_rpow_neg_le`.
4. **Convex-concave saddle-point duality gap and convergence**: `Optimization.saddlePointDualityGap`, links to `GameTheory.maximinValue`, `GameTheory.minimaxValue`, and `IsSaddlePointOn`, the averaging inequality `Optimization.saddlePoint_dualityGap_le_regret_div`, $O(1/\sqrt{T})$ convergence `Optimization.tendsto_saddlePoint_dualityGap_zero` (both 0-based and shifted), and the compact-domain rollout specialization `Optimization.exists_ftrl_tendsto_saddlePoint_dualityGap_zero_of_compact`.
5. **Positive and sharpness witnesses**: concrete 1D quadratic FTRL witness on `[-1, 1]`, bilinear saddle-point convergence witness on `[-1, 1] × [-1, 1]`, non-uniqueness and $\Omega(T)$ linear regret when `m = 0`, and unboundedness failure on `M = ℝ` without a regularizer upper bound.

**Main declarations**

- `Optimization.ftrlObj`, `Optimization.ftrlObj_def`, `Optimization.ftrlObj_apply`, `Optimization.ftrlObj_zero`, `Optimization.ftrlObj_succ`, `Optimization.strongConvexOn_ftrlObj`, `Optimization.continuousOn_ftrlObj`.
- `Optimization.le_of_isMinOn_strongConvexOn`, `Optimization.norm_sub_le_of_strongConvexOn_bounded`, `Optimization.ftrl_one_step_le`, `Optimization.norm_sub_le_of_isMinOn_strongConvexOn`.
- `Optimization.ftrl_regret_le`, `Optimization.ftrl_regret_shifted_le`, `Optimization.ftrlSqrtStep`, `Optimization.ftrlSqrtStep_def`, `Optimization.ftrlSqrtStep_apply`, `Optimization.ftrlSqrtStep_pos`, `Optimization.ftrlSqrtStep_antitone`, `Optimization.ftrl_regret_sqrt_le`, `Optimization.ftrl_regret_sqrt_le_of_le`, `Optimization.ftrl_regret_shifted_sqrt_le`.
- `Optimization.saddlePointDualityGap`, `Optimization.saddlePointDualityGap_def`, `Optimization.saddlePointDualityGap_apply`, `Optimization.saddlePointDualityGap_eq_sub_of_isMinOn`, `Optimization.saddlePointDualityGap_nonneg`, `Optimization.minimaxValue_sub_maximinValue_le_saddlePointDualityGap`, `Optimization.isSaddlePointOn_iff_saddlePointDualityGap_eq_zero`, `Optimization.saddlePoint_dualityGap_le_regret_div`, `Optimization.tendsto_saddlePoint_dualityGap_zero`, `Optimization.tendsto_saddlePoint_dualityGap_zero_shifted`, `Optimization.tendsto_saddlePoint_dualityGap_zero_of_compact`, `Optimization.exists_ftrl_tendsto_saddlePoint_dualityGap_zero_of_compact`.
- `Optimization.ftrl_real_quadratic_witness`, `Optimization.ftrl_bilinear_saddlePoint_witness`, `Optimization.exists_nonunique_and_linear_regret_of_zero_strongConvex`, `Optimization.exists_unbounded_regularizer_and_regret_on_univ`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Shalev-Shwartz 2012](https://doi.org/10.1561/2200000018), *Online learning and online convex optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*


### Adaptive-Optimistic FTRL and Anytime Online-to-Batch Conversion

`PaperLib.Optimization.OnlineConvex.Ftrl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/Ftrl.lean) · 45 public theorems · 7 definitions · 1,279 lines

Reusable Layer 3 optimization infrastructure for 1-indexed weighted online averages, anytime online-to-batch conversion with Bregman and dual-norm smoothness residual terms, and Adaptive-Optimistic Follow-the-Regularized-Leader (AO-FTRL) on real inner product spaces:

1. **Weighted prefix sums and online averages**: 1-indexed cumulative weights `Optimization.weightedPrefixSum`, convex mixing coefficients `Optimization.stepMixCoeff`, weighted averages `Optimization.weightedAvg`, recursive convex-combination characterization, convex-set invariance, and the iterate-difference decomposition `α t • (x t - xStar) = α t • (xBar t - xStar) +` `weightedPrefixSum α (t - 1) • (xBar t - xBar (t - 1))` (for any `xBar 0`).
2. **Anytime online-to-batch conversion (Joulani–Raj–György–Szepesvári 2020)**: exact Bregman divergence identity `Optimization.onlineToBatch_bregman_eq`, dual-norm gradient-Lipschitz smoothness `Optimization.isSmoothWrt_of_dualNorm_lipschitzGrad`, and smooth online-to-batch suboptimality bounds `Optimization.onlineToBatch_sub_le_of_bregman_ge` and `Optimization.onlineToBatch_sub_le`.
3. **Adaptive-Optimistic FTRL (`Optimization.aoftrlObj`, `Optimization.aoftrlStep`)**: strong convexity, coercive unique attainment on nonempty closed convex sets in finite dimensions, unconstrained and interior closed-form characterizations (`w = (-β) • v`), the general dual-norm AO-FTRL regret bound `Optimization.aoftrl_regret_le` under nonincreasing positive step sizes, Hilbert-space AO-FTRL and FTRL specializations, and positive/sharpness witnesses.

**Main declarations**

- **Weighted prefix sums and online averages**: `Optimization.weightedPrefixSum`, `Optimization.weightedPrefixSum_def`, `Optimization.weightedPrefixSum_zero`, `Optimization.weightedPrefixSum_one`, `Optimization.weightedPrefixSum_succ`, `Optimization.weightedPrefixSum_pos`, `Optimization.weightedPrefixSum_nonneg`, `Optimization.weightedPrefixSum_natCast`, `Optimization.stepMixCoeff`, `Optimization.stepMixCoeff_def`, `Optimization.weightedAvg`, `Optimization.weightedAvg_def`, `Optimization.weightedAvg_one`, `Optimization.weightedAvg_succ_eq_mix`, `Optimization.eq_weightedAvg_of_mix_recurrence`, `Optimization.weightedAvg_mem_of_convex`, `Optimization.smul_sub_eq_smul_sub_add_weightedPrefixSum`.
- **Anytime online-to-batch conversion**: `Optimization.onlineToBatch_bregman_eq`, `Optimization.isSmoothWrt_of_dualNorm_lipschitzGrad`, `Optimization.onlineToBatch_sub_le_of_bregman_ge`, `Optimization.onlineToBatch_sub_le`.
- **Adaptive-Optimistic FTRL**: `Optimization.aoftrlObj`, `Optimization.aoftrlObj_def`, `Optimization.aoftrlObj_apply`, `Optimization.aoftrlObj_zero`, `Optimization.aoftrlCumVec`, `Optimization.aoftrlCumVec_def`, `Optimization.aoftrlStepObj`, `Optimization.aoftrlStepObj_def`, `Optimization.aoftrlStepObj_apply`, `Optimization.strongConvexOn_half_norm_sq_hilbert`, `Optimization.strongConvexOn_aoftrlObj`, `Optimization.continuousOn_aoftrlObj`, `Optimization.existsUnique_isMinOn_aoftrlObj_hilbert`, `Optimization.aoftrlStep`, `Optimization.aoftrlStep_def`, `Optimization.aoftrlStep_mem_of_exists`, `Optimization.isMinOn_aoftrlStep_of_exists`, `Optimization.aoftrlStep_mem`, `Optimization.isMinOn_aoftrlStep`, `Optimization.isMinOn_aoftrlObj_univ_iff`, `Optimization.eq_neg_smul_of_isMinOn_aoftrlObj_of_mem_interior`, `Optimization.aoftrl_regret_le`, `Optimization.aoftrl_regret_le_hilbert`, `Optimization.ftrl_regret_le_hilbert`.
- **Positive and sharpness witnesses**: `Optimization.exists_aoftrl_quadratic_witness`, `Optimization.not_aoftrl_regret_le_of_increasing_stepsize`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Shalev-Shwartz 2012](https://doi.org/10.1561/2200000018), *Online learning and online convex optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*


### Hilbert-Space Coin-Betting, Projection Reduction, and the Krichevsky–Trofimov Gamma Potential

`PaperLib.Optimization.OnlineConvex.HilbertCoinBetting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/HilbertCoinBetting.lean) · 36 public theorems · 9 definitions · 822 lines

Standard-axiom parameter-free online linear optimization (OLO) in real Hilbert spaces, reusing `Optimization.metricProj`, `Optimization.inner_sub_metricProj_le_zero`, and `ProbabilityTheory.ktBetFraction` / `ProbabilityTheory.ktDenominator`: Orabona–Pál unconstrained Hilbert-space coin-betting (`hilbertCoinWealth`, `hilbertCoinIter`) with exponential wealth lower bound and `O(‖u‖ √(n log n))` regret (`hilbertCoin_regret_le`), the Cutkosky–Orabona unconstrained-to-constrained projection reduction (`cutkoskyNormal`, `cutkoskySurrogate`, `constrainedCoinIter`) with `O(R √(n log n))` regret and vanishing normalized regret (`tendsto_constrainedCoin_regret_div_zero`), the Krichevsky–Trofimov continuous Gamma potential bridge (`ktGammaPotential`, `ktBetFraction_eq_ktGammaPotential_ratio`), and a concrete constrained witness on the unit disk in `ℝ²`.

**Main declarations**

- Unconstrained Hilbert coin-betting: `Optimization.hilbertCoinWealth`, `Optimization.hilbertCoinIter`, `Optimization.hilbertCoinWealth_def`, `Optimization.hilbertCoinIter_def`, `Optimization.hilbertCoinWealth_zero`, `Optimization.hilbertCoinWealth_succ`, `Optimization.hilbertCoinIter_zero`, `Optimization.hilbertCoinWealth_eq_one_add_sum`, `Optimization.hilbertCoinWealth_pos`, `Optimization.hilbertCoinWealth_ge_exp_div_sqrt`, `Optimization.hilbertCoin_regret_le`, `Optimization.hilbertCoin_loss_regret_le`.
- Cutkosky–Orabona projection reduction: `Optimization.cutkoskyNormal`, `Optimization.cutkoskyNormal_def`, `Optimization.cutkoskyNormal_of_mem`, `Optimization.cutkoskySurrogate`, `Optimization.cutkoskySurrogate_def`, `Optimization.cutkoskySurrogate_of_mem`, `Optimization.norm_cutkoskySurrogate_le`, `Optimization.inner_cutkoskySurrogate_le`, `Optimization.constrainedCoinPairs`, `Optimization.constrainedCoinPairs_def`, `Optimization.constrainedCoinPairs_zero`, `Optimization.constrainedCoinPairs_succ`, `Optimization.constrainedCoinSurrogate`, `Optimization.constrainedCoinSurrogate_def`, `Optimization.constrainedCoinSurrogate_zero`, `Optimization.constrainedCoinUnconstrained`, `Optimization.constrainedCoinUnconstrained_def`, `Optimization.constrainedCoinIter`, `Optimization.constrainedCoinIter_def`, `Optimization.constrainedCoinUnconstrained_zero`, `Optimization.constrainedCoinIter_zero`, `Optimization.constrainedCoinIter_mem`, `Optimization.constrainedCoin_regret_le`, `Optimization.tendsto_constrainedCoin_regret_div_zero`.
- Krichevsky–Trofimov Gamma potential & witness: `Optimization.ktGammaPotential`, `Optimization.ktGammaPotential_def`, `Optimization.ktGammaPotential_zero_zero`, `Optimization.ktGammaPotential_symm`, `Optimization.ktGammaPotential_pos`, `Optimization.ktGammaPotential_betFraction_eq`, `Optimization.ktDenominator_div_pi_eq_ktGammaPotential`, `Optimization.ktBetFraction_eq_ktGammaPotential_ratio`, `Optimization.constrainedCoin_closedBall_finTwo_witness`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Orabona & Pál 2018](https://doi.org/10.1016/j.tcs.2017.11.021), *Scale-free online learning*; [Krichevskiy 1998](https://doi.org/10.1109/18.651051), *Laplace's law of succession and universal encoding*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*


### Linear Lower Bounds for Online Convex Optimization

`PaperLib.Optimization.OnlineConvex.LinearLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/LinearLowerBound.lean) · 13 public theorems · 1 definitions · 596 lines

Reusable optimization lower bounds for causal online linear optimization (OLO) on real inner product spaces `E`:

1. **One-dimensional Rademacher sum lower bound**: via the sharp Latała--Oleszkiewicz `L^1`--`L^2` Khintchine inequality `PaperLib.BanachLocalTheory.one_div_sqrt_two_mul_rademacherSecondMoment_le_rademacherMoment_one`, for every horizon `T : ℕ`, `√(2 * T) / 2 ≤ 𝔼 ε : Fin T → ℤˣ, |∑ t : Fin T, (ε t : ℝ)|`.
2. **Expected regret lower bound for causal OLO algorithms** (Orabona): for any probability space `(Ω, P)`, any two points `u, v ∈ X`, `0 ≤ L`, and any integrable causal randomized algorithm `play : (t : Fin T) → Ω → (Fin t → E) → E`, there exist a deterministic loss sequence `g` satisfying `∀ t, ‖g t‖ ≤ L` and a comparator `xStar ∈ {u, v}` such that `L * ‖u - v‖ * √(2 * T) / 4 ≤ ∫ ω, ∑ t, ⟪g t, play t ω (g |_{< t}) - xStar⟫_ℝ ∂P`.
3. **Bounded, compact, deterministic, and coordinate-interval specializations**: `Metric.diam X` lower bounds for nonempty compact sets (and closed bounded sets in finite dimensions), deterministic algorithms (`Ω = Unit`, `P = Measure.dirac ()`), and one-dimensional intervals `Set.Icc a b ⊆ ℝ`.
4. **Sharpness counterexample**: a `Bool` coin-flip counterexample at `T = 1` proving that the expectation over `Ω` cannot be replaced by a pointwise lower bound even with probability exceeding `1 / 2`.

**Main declarations**

- `Optimization.sqrt_div_sqrt_two_le_expect_rademacher_abs_sum`.
- `Optimization.olo_expected_regret_lower_bound_pair`, `Optimization.olo_expected_regret_lower_bound`, `Optimization.olo_expected_regret_lower_bound_of_isBounded`, `Optimization.olo_expected_regret_lower_bound_compact`, `Optimization.olo_expected_regret_lower_bound_of_isClosed_isBounded`.
- `Optimization.olo_deterministic_regret_lower_bound`, `Optimization.olo_deterministic_regret_lower_bound_compact`, `Optimization.olo_coord_lower_bound_Icc`, `Optimization.olo_coord_lower_bound_Icc_of_integrable`, `Optimization.olo_deterministic_coord_lower_bound_Icc`.
- `Optimization.olo_lower_bound_bool_coin_sharpness`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Shalev-Shwartz 2012](https://doi.org/10.1561/2200000018), *Online learning and online convex optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*


### Anytime Full-Matrix Sleeping-Grid MetaGrad

`PaperLib.Optimization.OnlineConvex.MetaGrad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/MetaGrad.lean) · 60 public theorems · 15 definitions · 1,266 lines

Reusable online convex optimization infrastructure for anytime full-matrix sleeping-grid MetaGrad (van Erven--Koolen 2016; van Erven--Koolen--van der Hoeven 2021) on a nonempty closed bounded convex subset `U ⊆ EuclideanSpace ℝ (Fin d)` inside a ball of radius `σ > 0`, with directional range `D > 0` and gradient norm bound `G`.

**Public declarations** (extracted from source; the module docstring lists none)

`metaGradEta`, `metaGradEta_def`, `metaGradEta_pos`, `metaGradEta_nonneg`, `metaGradEta_le_inv_four_mul`, `metaGradEta_succ`, `metaGradActiveGrid`, `metaGradActiveGrid_def`, `metaGradBirthTime`, `metaGradBirthTime_def`, `metaGradBirthTime_zero`, `mem_metaGradActiveGrid_iff`, `zero_mem_metaGradActiveGrid`, `metaGradActiveGrid_nonempty`, `metaGradActiveGrid_mono`, `metaGradBirthTime_mul_eta_mul_le`, `metaGradPrior`, `metaGradPrior_def`, `metaGradPrior_pos`, `metaGradPrior_nonneg`, `sum_metaGradPrior_range`, `sum_metaGradPrior_le_one`, `log_inv_metaGradPrior_le`, `metaGradSurrogateLoss`, `metaGradSurrogateLoss_def`, `metaGradSurrogateLoss_self`, `metaGradSlaveObj`, `metaGradSlaveObj_def`, `metaGradSlaveObj_of_le`, `metaGradSlaveObj_succ`, `continuous_metaGradSlaveObj`, `metaGradHessian`, `metaGradHessian_def`, `metaGradHessian_of_le`, `metaGradHessian_succ`, `metaGradHessian_isSymm`, `metaGradHessian_quadForm`, `metaGradHessian_posDef`, `existsUnique_isMinOn_metaGradSlaveObj`, `metaGradSlaveMin` …

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Duchi, Hazan & Singer 2011](https://doi.org/10.5555/1953048.2021068), *Adaptive Subgradient Methods for Online Learning and Stochastic Optimization*; [Orabona & Pál 2018](https://doi.org/10.1016/j.tcs.2017.11.021), *Scale-free online learning*


### Dynamic Regret, Block Partitions, Projected Gradient Bounds, and Shrunk-Set Geometry

`PaperLib.Optimization.OnlineConvex.ProjectedDynamicRegret` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/ProjectedDynamicRegret.lean) · 38 public theorems · 8 definitions · 1,014 lines

Foundational infrastructure for non-stationary online convex optimization (Besbes–Gur–Zeevi block-partition analysis, biased and stochastic projected gradient dynamic regret bounds, and Flaxman–Kalai–McMahan shrunk-set geometry) in complete real inner product spaces:

1. **Dynamic regret, function sup-variation, and horizon block partitions**: `dynamicRegret`, `functionSupVariation`, `blockStart`, `blockEnd`, `blockRange`, `numBlocks`, partition summation identity `sum_blockRange_eq_sum_range`, block cardinality and block-count estimates, and the Besbes–Gur–Zeevi block-comparator variation bound `sum_block_comparator_sub_le_two_mul_variation`.
2. **Projected gradient descent and expected regret bounds**: one-step projected gradient descent inequality `inner_le_projectedGradient_step` via `Optimization.metricProj`, block-restarted telescoping bound `sum_block_inner_projectedGradient_le`, pathwise biased dynamic regret bound `dynamicRegret_projectedGradient_le`, and expected stochastic biased dynamic regret bound `integral_dynamicRegret_projectedGradient_le`.
3. **Shrunk feasible set geometry**: `shrunkSet`, membership, inclusion, interior ball margin `shrunkSet_add_closedBall_subset`, nonemptiness/closedness/convexity closure properties, and Lipschitz convex minimization gap bounds `shrunkSet_smul_le_add_of_convex_lipschitz` and `shrunkSet_le_add_of_convex_lipschitz`.
4. **Nontrivial concrete witnesses** on `EuclideanSpace ℝ (Fin 2)`: shrunk unit ball separation and optimality gap witness, deterministic time-varying projected gradient dynamic regret witness, and stochastic biased projected gradient dynamic regret witness on `Bool × Bool`.

**Main declarations**

- `Optimization.dynamicRegret`, `Optimization.dynamicRegret_def`, `Optimization.dynamicRegret_zero`, `Optimization.dynamicRegret_succ`, `Optimization.functionSupVariation`, `Optimization.functionSupVariation_def`, `Optimization.functionSupVariation_zero`, `Optimization.functionSupVariation_one`, `Optimization.functionSupVariation_nonneg`.
- `Optimization.blockStart`, `Optimization.blockStart_def`, `Optimization.blockStart_zero`, `Optimization.blockEnd`, `Optimization.blockEnd_def`, `Optimization.blockEnd_zero`, `Optimization.blockRange`, `Optimization.blockRange_def`, `Optimization.mem_blockRange`, `Optimization.numBlocks`, `Optimization.numBlocks_def`, `Optimization.numBlocks_zero`, `Optimization.sum_blockRange_eq_sum_range`, `Optimization.card_blockRange_le`, `Optimization.numBlocks_le_div_add_one`, `Optimization.numBlocks_le_two_mul_div`, `Optimization.sum_block_comparator_sub_le_two_mul_variation`.
- `Optimization.inner_le_projectedGradient_step`, `Optimization.sum_block_inner_projectedGradient_le`, `Optimization.dynamicRegret_projectedGradient_le`, `Optimization.integral_dynamicRegret_projectedGradient_le`.
- `Optimization.shrunkSet`, `Optimization.shrunkSet_def`, `Optimization.shrunkSet_zero`, `Optimization.mem_shrunkSet_iff`, `Optimization.shrunkSet_subset`, `Optimization.shrunkSet_nonempty`, `Optimization.shrunkSet_isClosed`, `Optimization.shrunkSet_convex`, `Optimization.shrunkSet_add_closedBall_subset`, `Optimization.shrunkSet_smul_le_add_of_convex_lipschitz`, `Optimization.shrunkSet_le_add_of_convex_lipschitz`, `Optimization.abs_sub_le_of_shrunkSet_minimizer`.
- `Optimization.shrunkSet_closedBall_witness`, `Optimization.dynamicRegret_projectedGradient_closedBall_witness`, `Optimization.integral_dynamicRegret_projectedGradient_witness`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Besbes, Gur & Zeevi 2015](https://doi.org/10.1287/opre.2015.1408), *Non-stationary stochastic optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Shahrampour & Jadbabaie 2018](https://doi.org/10.1109/tac.2017.2743462), *Distributed online optimization in dynamic environments using mirror descent*


### Online Projected Gradient Descent in Hilbert Spaces and on the Probability Simplex

`PaperLib.Optimization.OnlineConvex.ProjectedGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/ProjectedGradient.lean) · 19 public theorems · 1 definitions · 372 lines

Standard-axiom online projected gradient descent (OGD) in real Hilbert spaces, reusing `Optimization.metricProj`, `Optimization.inner_sub_metricProj_le_zero`, `Optimization.erealSubdifferential`, and `Optimization.stdSimplex`: Zinkevich's OGD iterate sequence (`timeVaryingOgdIterate`), Pythagorean projection contraction (`norm_metricProj_sub_sq_add_le`), one-step squared-distance and inner-product bounds, general time-varying antitone step-size regret bounds for linear and convex losses (including an `erealSubdifferential` specialization), explicit `O(√n)` regret bounds for `η t = c / √(t + 1)` with optimal step-size calibration, Hilbert geometry and `O(√n)` regret on the standard probability simplex `stdSimplex`, and a concrete two-dimensional OGD witness.

**Main declarations**

- OGD iterates & contraction: `Optimization.timeVaryingOgdIterate`, `Optimization.timeVaryingOgdIterate_def`, `Optimization.timeVaryingOgdIterate_zero`, `Optimization.timeVaryingOgdIterate_succ`, `Optimization.timeVaryingOgdIterate_mem`, `Optimization.norm_metricProj_sub_sq_add_le`, `Optimization.norm_timeVaryingOgdIterate_sub_sq_le`, `Optimization.inner_timeVaryingOgdIterate_sub_le`.
- General & `O(√n)` OGD regret: `Optimization.sum_inner_timeVaryingOgdIterate_sub_le`, `Optimization.sum_sub_le_timeVaryingOgdIterate`, `Optimization.sum_sub_le_timeVaryingOgdIterate_of_erealSubdifferential`, `Optimization.sum_inv_sqrt_add_one_le_two_sqrt`, `Optimization.sum_inner_timeVaryingOgdIterate_sub_inv_sqrt_le`, `Optimization.sum_sub_le_timeVaryingOgdIterate_inv_sqrt`, `Optimization.sum_sub_le_timeVaryingOgdIterate_inv_sqrt_optimal`.
- Standard probability simplex bounds & witness: `Optimization.norm_sq_le_one_of_mem_stdSimplex`, `Optimization.norm_sub_le_sqrt_two_of_mem_stdSimplex`, `Optimization.diam_stdSimplex_le`, `Optimization.sum_sub_le_timeVaryingOgdIterate_stdSimplex`, `Optimization.timeVaryingOgd_stdSimplex_two_witness`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Shalev-Shwartz 2012](https://doi.org/10.1561/2200000018), *Online learning and online convex optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Calamai & Moré 1987](https://doi.org/10.1007/bf02592073), *Projected gradient methods for linearly constrained problems*


### Projected Online Gradient Descent and Static Regret

`PaperLib.Optimization.OnlineConvex.ProjectedOGD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/ProjectedOGD.lean) · 19 public theorems · 2 definitions · 563 lines

Reusable optimization infrastructure for projected online gradient descent (OGD) on closed convex subsets `X` of a complete real inner product space `H`:

1. **Projected OGD trajectory and step-length stability**: `Optimization.ogdTraj` and `Optimization.ogdConvexTraj`, feasibility invariance (`Optimization.ogdTraj_mem`, `Optimization.ogdConvexTraj_mem`), single-step Lipschitz stability `‖z (t + 1) - z t‖ ≤ |η| * ‖g t‖` (`Optimization.norm_ogdTraj_succ_sub_le`), and multi-step drift bound `‖z (t + τ) - z t‖ ≤ τ * |η| * G` (`Optimization.norm_ogdTraj_add_sub_le`).
2. **One-step inequality and telescoping static regret**: the fundamental inner-product inequality `Optimization.ogd_one_step_inner_le`, telescoping linearized regret bounds (`Optimization.ogd_linear_regret_le`, `Optimization.ogd_linear_regret_const_bound_le`), differentiable convex regret (`Optimization.ogd_convex_regret_le`), and the optimal `O(D * G * √T)` bound at `η = D / (G * √T)` (`Optimization.ogd_convex_regret_sqrt_le`, `Optimization.ogd_convex_regret_sqrt_le_of_mem`).
3. **Non-vacuity and sharpness witnesses**: concrete 4-round projected OGD rollout on the closed unit ball in `EuclideanSpace ℝ (Fin 2)` (`Optimization.ogd_finTwo_unitBall_witness`) and a nonconvex two-point counterexample (`Optimization.exists_ogd_step_gt_without_proj_on_nonconvex`).

**Main declarations**

- `Optimization.ogdTraj`, `Optimization.ogdTraj_def`, `Optimization.ogdTraj_zero`, `Optimization.ogdTraj_succ`, `Optimization.ogdTraj_mem`.
- `Optimization.norm_ogdTraj_succ_sub_le`, `Optimization.norm_ogdTraj_add_sub_le`.
- `Optimization.ogd_one_step_inner_le`, `Optimization.ogd_linear_regret_le`, `Optimization.ogd_linear_regret_const_bound_le`.
- `Optimization.ogdConvexTraj`, `Optimization.ogdConvexTraj_def`, `Optimization.ogdConvexTraj_zero`, `Optimization.ogdConvexTraj_succ`, `Optimization.ogdConvexTraj_eq_ogdTraj`, `Optimization.ogdConvexTraj_mem`, `Optimization.ogd_convex_regret_le`, `Optimization.ogd_convex_regret_sqrt_le`, `Optimization.ogd_convex_regret_sqrt_le_of_mem`.
- `Optimization.ogd_finTwo_unitBall_witness`, `Optimization.exists_ogd_step_gt_without_proj_on_nonconvex`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Shalev-Shwartz 2012](https://doi.org/10.1561/2200000018), *Online learning and online convex optimization*; [Birgin, Martínez & Raydan 2000](https://doi.org/10.1137/s1052623497330963), *Nonmonotone Spectral Projected Gradient Methods on Convex Sets*


### Virtual-Queue Proximal Step and One-Step Online Convex Optimization Inequality

`PaperLib.Optimization.OnlineConvex.VirtualQueue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OnlineConvex/VirtualQueue.lean) · 24 public theorems · 2 definitions · 587 lines

Reusable Layer 3 optimization infrastructure for virtual-queue-regularized proximal steps on real inner product spaces `E`:

1. **Subgradient Lipschitz continuity and positive-part constraint convexity**: bounded Hilbert-space subgradients on `X` imply `LipschitzOnWith` and `ContinuousOn` (even when `X` has empty interior), and nonnegative weighted sums of positive parts `∑ k, q k * max (g x k) 0` preserve convexity on `X`.
2. **Nondifferentiable convex-quadratic variational optimality**: for any convex function `φ` on a convex set `X`, `w ∈ X` minimizes `x ↦ φ x + ‖x - u‖ ^ 2` over `X` if and only if `φ w - φ y ≤ ‖y - u‖ ^ 2 - ‖y - w‖ ^ 2 - ‖w - u‖ ^ 2` for all `y ∈ X`, proved via directional segment limits without differentiability of `φ`.
3. **Virtual-queue proximal step (`Optimization.vqbStepObj`, `Optimization.vqbStep`)**: `2`-strong convexity, continuity, unique attainment on compact convex sets (and bounded closed convex sets in finite dimensions), canonical operator API, and the fundamental one-step inner-product OCO inequality (`Optimization.vqbStep_one_step_inner_le`, `Optimization.vqbStep_one_step_feasible_le`).
4. **Non-vacuity and sharpness witnesses**: concrete `EuclideanSpace ℝ (Fin 2)` witness alongside counterexamples showing non-uniqueness without the quadratic proximal term and failure of the feasible one-step inequality when `g y k > 0`.

**Main declarations**

- `Optimization.convexOn_posPart_comp`, `Optimization.convexOn_sum_mul_posPart`.
- `Optimization.abs_sub_le_of_mem_hilbertSubdiff`, `Optimization.lipschitzOnWith_of_hilbertSubdiff_bound`, `Optimization.continuousOn_of_hilbertSubdiff_bound`.
- `Optimization.strongConvexOn_norm_sub_sq`, `Optimization.isMinOn_add_norm_sq_iff`.
- `Optimization.vqbStepObj`, `Optimization.vqbStepObj_def`, `Optimization.vqbStepObj_apply`, `Optimization.strongConvexOn_vqbStepObj`, `Optimization.continuousOn_vqbStepObj`, `Optimization.existsUnique_isMinOn_vqbStepObj`, `Optimization.existsUnique_isMinOn_vqbStepObj_of_bounded`.
- `Optimization.vqbStep`, `Optimization.vqbStep_def`, `Optimization.vqbStep_mem_of_exists`, `Optimization.isMinOn_vqbStep_of_exists`, `Optimization.vqbStep_mem`, `Optimization.isMinOn_vqbStep`, `Optimization.vqbStep_eq_of_isMinOn`.
- `Optimization.vqbStep_one_step_inner_le`, `Optimization.vqbStep_one_step_feasible_le`.
- `Optimization.vqbStep_finTwo_witness`, `Optimization.exists_nonunique_min_without_prox`, `Optimization.exists_not_vqbStep_one_step_of_infeasible`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Yi, Li, Xie & Johansson 2020](https://doi.org/10.1109/tsp.2020.2964200), *Distributed online convex optimization with time-varying coupled inequality constraints*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*


