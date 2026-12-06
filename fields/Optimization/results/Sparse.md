# Sparse

Area `PaperLib.Optimization.Sparse` of DeepMind's PaperLib: 4 modules, 190 public theorems, 27 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ExactLZero` | 92 | Continuous Exact $\ell_0$ (CEL0) Penalty, IRL1 Majorize–Minimize, and Nonnegative $\ell_1$ |
| `GeneralizedMutualCoherence` | 17 | Generalized Mutual Coherence and Optimal Quasi-Inverse Dictionaries |
| `LassoScreening` | 38 | KKT Subdifferential Optimality, Screening, and Orthogonal Support Recovery for Weighted Lasso |
| `TikhonovLasso` | 43 | Tikhonov-Augmented Weighted Lasso and ISTA Convergence |

### Continuous Exact $\ell_0$ (CEL0) Penalty, IRL1 Majorize–Minimize, and Nonnegative $\ell_1$

`PaperLib.Optimization.Sparse.ExactLZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Sparse/ExactLZero.lean) · 92 public theorems · 9 definitions · 958 lines

Flags: 4 formalization caveats

Finite-dimensional theory of the Continuous Exact $\ell_0$ (CEL0) sparse relaxation (Soubies–Blanc-Féraud–Aubert 2015), its Iteratively Reweighted $\ell_1$ (IRL1) convex majorize–minimize (MM) surrogate, unconditional global minimizer existence on `nonnegOrthant` via `LinearMap.isClosed_image_nonneg` (with no rank, injectivity, or coercivity assumption on $A$), and the nonnegative weighted $\ell_1$ proximity operator.

**Main declarations**

- **Penalty & rescaling**: `Optimization.colNorm`, `Optimization.cel0Threshold`, `Optimization.cel0Scalar`, `Optimization.cel0Penalty`, `Optimization.cel0Objective`, `Optimization.cel0Scalar_eq_ite`, `Optimization.cel0Scalar_eq_quad_of_le_threshold`, `Optimization.not_convexOn_univ_cel0Scalar`, `Optimization.not_convexOn_univ_cel0Penalty`, `Optimization.mul_cel0Scalar_one_div_eq_ite`, `Optimization.mul_cel0Objective_one_div`, `Optimization.mul_rescaled_cel0Objective`, `Optimization.isMinOn_smul_cel0Objective_iff`.
- **IRL1 & MM majorant**: `Optimization.cel0Weight`, `Optimization.cel0WeightVec`, `Optimization.cel0Majorant`, `Optimization.cel0Weight_eq_ite`, `Optimization.mul_cel0Weight_one_div_eq_ite`, `Optimization.hasDerivAt_cel0Scalar_of_pos`, `Optimization.cel0Scalar_le_tangent`, `Optimization.concaveOn_Ici_cel0Scalar`, `Optimization.convexOn_univ_cel0Majorant`, `Optimization.cel0Objective_le_cel0Majorant`, `Optimization.cel0Objective_le_of_majorant_le`, `Optimization.cel0Objective_le_of_weightedL1_le`, `Optimization.cel0Objective_le_of_isMinOn_weightedL1`.
- **Existence & proximity**: `Optimization.exists_isMinOn_cel0Objective_nonnegOrthant`, `Optimization.exists_isMinOn_mul_cel0Objective_one_div_nonnegOrthant`, `Optimization.proxNonnegWeightedL1`, `Optimization.vecL2NormSq_proxNonnegWeightedL1_sub_add_le`, `Optimization.proximal_gap_proxNonnegWeightedL1`, `Optimization.proximal_le_forall_iff_eq_proxNonnegWeightedL1`, `Optimization.proxNonnegWeightedL1_eq_softThreshold_of_nonneg`, `Optimization.proxNonnegWeightedL1_ne_abs_formula`.
- **Witnesses**: `Optimization.not_convexOn_univ_cel0Penalty_fin1`, `Optimization.not_convexOn_univ_cel0Penalty_fin2`, `Optimization.exists_isMinOn_cel0Objective_rankDeficient_zeroCol`, `Optimization.exists_isMinOn_cel0Objective_rankDeficient_ones`, `Optimization.proxNonnegWeightedL1_literal_abs_counterexample`.

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Hastie, Tibshirani & Wainwright 2015](https://doi.org/10.1201/b18401), *Statistical Learning with Sparsity*; [Soubies, Blanc-Féraud & Aubert 2015](https://doi.org/10.1137/151003714), *A Continuous Exact l0 Penalty (CEL0) for Least Squares Regularized Problem*; [Candès, Wakin & Boyd 2008](https://doi.org/10.1007/s00041-008-9045-x), *Enhancing Sparsity by Reweighted l1 Minimization*


### Generalized Mutual Coherence and Optimal Quasi-Inverse Dictionaries

`PaperLib.Optimization.Sparse.GeneralizedMutualCoherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Sparse/GeneralizedMutualCoherence.lean) · 17 public theorems · 8 definitions · 467 lines

Flags: 1 formalization caveat

This module develops the off-diagonal coherence functional, unit-diagonal left quasi-inverses, generalized mutual coherence $\tilde{\mu}(A)$, and optimal quasi-inverse weight set $\mathcal{W}(A)$ of Chen–Liu–Wang–Yin (2018) and Liu–Chen–Wang–Yin (2019) for real dictionary matrices $A \in \mathbb{R}^{m \times n}$.

**Main declarations**

- `Matrix.offDiagMax`, `Matrix.offDiagMax_def`, `Matrix.offDiagMax_nonneg`, `Matrix.offDiagMax_le_iff`, `Matrix.abs_apply_le_offDiagMax`, `Matrix.offDiagMax_transpose_mul_self_le_mutualCoherence`: maximum off-diagonal entry magnitude of a square matrix and its upper bound by `Matrix.mutualCoherence` for dictionaries with column norms at most $1$.
- `Matrix.IsUnitDiagQuasiInverse`, `Matrix.isUnitDiagQuasiInverse_def`, `Matrix.isUnitDiagQuasiInverse_iff`, `Matrix.isUnitDiagQuasiInverse_transpose`: predicate $(W A)_{i, i} = 1$ for all $i \in n$, satisfied by $W = A^\top$ when every column of $A$ has unit Euclidean norm.
- `Matrix.generalizedMutualCoherence`, `Matrix.generalizedMutualCoherence_def`, `Matrix.generalizedMutualCoherence_nonneg`, `Matrix.generalizedMutualCoherence_le_offDiagMax`, `Matrix.generalizedMutualCoherence_le_mutualCoherence`: the infimum $\tilde{\mu}(A) = \inf \{ \max_{i \ne j} |(W A)_{i, j}| \mid (W A)_{i, i} = 1 \}$ and the bound $\tilde{\mu}(A) \le \mu(A)$ for unit-column-norm dictionaries.
- `Matrix.optimalCoherenceWeights`, `Matrix.mem_optimalCoherenceWeights_iff`, `Matrix.offDiagMax_le_mutualCoherence_of_mem_optimalCoherenceWeights`, `Matrix.nonempty_optimalCoherenceWeights`: the set $\mathcal{W}(A)$ of unit-diagonal quasi-inverses attaining $\tilde{\mu}(A)$, and proof that $\mathcal{W}(A) \ne \varnothing$ for every matrix $A$ with unit-norm columns via orthogonal projection onto $\mathrm{range}(A)$ and finite-dimensional compactness.
- `Matrix.abs_sub_smul_mulVec_apply_le`, `Matrix.sum_abs_sub_smul_mulVec_le`: coordinatewise and subset $\ell_1$ contraction estimates for $(I - \alpha W A) z$ in terms of $|1 - \alpha|$ and the off-diagonal coherence bound $\mu$.

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Elad 2007](https://doi.org/10.1109/tsp.2007.900760), *Optimized Projections for Compressed Sensing*; [Tropp 2004](https://doi.org/10.1109/tit.2004.834793), *Greed is Good: Algorithmic Results for Sparse Approximation*; [Donoho & Elad 2003](https://doi.org/10.1073/pnas.0437847100), *Optimally sparse representation in general (nonorthogonal) dictionaries via l1 minimization*


### KKT Subdifferential Optimality, Screening, and Orthogonal Support Recovery for Weighted Lasso

`PaperLib.Optimization.Sparse.LassoScreening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Sparse/LassoScreening.lean) · 38 public theorems · 2 definitions · 646 lines

Flags: 1 formalization caveat

First-order subdifferential (KKT) optimality, safe zero-feature screening, closed-form diagonal-Gram soft-thresholding minimizers, and deterministic noisy exact support and sign recovery for the finite-dimensional weighted Lasso objective $F_0(z) = \frac{1}{2}\|y - A z\|_2^2 + \sum_{j \in n} w_j |z_j|$ (`Optimization.weightedLassoObj`, `Optimization.IsWeightedLassoMin`), bridging directly to `Matrix.lassoObjective` / `Matrix.IsLassoMinimizer` (`PaperLib.Statistics.HighDimensional.SparseRegression`) and `Real.softThreshold` (`PaperLib.Statistics.HighDimensional.SoftThresholding`).

**Main declarations**

- `Optimization.IsWeightedLassoKKT`, `Optimization.isWeightedLassoKKT_def`, `Optimization.isWeightedLassoKKT_iff`, `Optimization.isWeightedLassoKKT_iff_sign`, `Optimization.isWeightedLassoMin_iff_isWeightedLassoKKT`, `Optimization.lassoObjective_eq_mul_weightedLassoObj`, `Optimization.card_mul_lassoObjective_eq_weightedLassoObj`, `Optimization.isLassoMinimizer_iff_isWeightedLassoMin`, `Optimization.isLassoMinimizer_iff_isWeightedLassoKKT`.
- `Optimization.abs_transpose_mulVec_sub_le_of_isWeightedLassoKKT`, `Optimization.abs_transpose_mulVec_sub_le_of_isWeightedLassoMin`, `Optimization.eq_zero_of_isWeightedLassoMin_of_abs_lt`, `Optimization.transpose_mulVec_sub_eq_mul_sign_of_ne_zero`, `Optimization.abs_transpose_mulVec_sub_eq_of_ne_zero`, `Optimization.isWeightedLassoMin_zero_iff`, `Optimization.eq_zero_of_isLassoMinimizer_of_abs_lt`.
- `Optimization.diagonalGramSoftThreshold`, `Optimization.diagonalGramSoftThreshold_def`, `Optimization.diagonalGramSoftThreshold_apply`, `Optimization.diagonalGramSoftThreshold_eq_softThreshold_div`, `Optimization.diagonalGramSoftThreshold_eq_zero_iff`, `Optimization.diagonalGramSoftThreshold_pos_iff`, `Optimization.diagonalGramSoftThreshold_neg_iff`, `Optimization.diagonalGramSoftThreshold_ne_zero_iff`, `Optimization.isWeightedLassoMin_iff_eq_diagonalGramSoftThreshold`, `Optimization.isWeightedLassoMin_diagonalGramSoftThreshold`, `Optimization.eq_diagonalGramSoftThreshold_of_isWeightedLassoMin`, `Optimization.existsUnique_isWeightedLassoMin_of_diagonal_gram`.
- `Optimization.abs_transpose_mulVec_add_le_of_eq_zero`, `Optimization.lt_abs_transpose_mulVec_add_of_add_lt`, `Optimization.abs_transpose_mulVec_add_lt_of_eq_zero`, `Optimization.eq_zero_of_isWeightedLassoMin_add_of_eq_zero`, `Optimization.mul_pos_of_isWeightedLassoMin_add_of_lt`, `Optimization.ne_zero_of_isWeightedLassoMin_add_of_lt`, `Optimization.sign_eq_of_isWeightedLassoMin_add_of_lt`, `Optimization.support_eq_and_sign_eq_of_isWeightedLassoMin`, `Optimization.existsUnique_isWeightedLassoMin_subset_and_active`, `Optimization.existsUnique_isWeightedLassoMin_support_eq`.
- `Optimization.exists_isWeightedLassoMin_support_recovery_fin2`, `Optimization.exists_not_isWeightedLassoKKT_fin2`.

**Sources**: [Hastie, Tibshirani & Wainwright 2015](https://doi.org/10.1201/b18401), *Statistical Learning with Sparsity*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Tibshirani, Bien, Friedman et al. 2011](https://doi.org/10.1111/j.1467-9868.2011.01004.x), *Strong Rules for Discarding Predictors in Lasso-Type Problems*; [Zou 2006](https://doi.org/10.1198/016214506000000735), *The Adaptive Lasso and Its Oracle Properties*


### Tikhonov-Augmented Weighted Lasso and ISTA Convergence

`PaperLib.Optimization.Sparse.TikhonovLasso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Sparse/TikhonovLasso.lean) · 43 public theorems · 8 definitions · 1,085 lines

Finite-dimensional convex analysis and Iterative Shrinkage-Thresholding Algorithm (ISTA) theory for the Tikhonov-augmented weighted Lasso objective $$ F(z) = \frac{1}{2}\|y - A z\|_2^2 + \frac{\kappa}{2}\|W z - d\|_2^2 + \sum_i w_i |z_i| $$ over arbitrary finite index types $m, p, n$:

1. **Objective, midpoint strong-convexity defect, uniqueness, and coercivity**: `Optimization.tikhonovWeightedLassoObj`, `Optimization.weightedLassoObj`, `Optimization.IsTikhonovWeightedLassoMin`, and `Optimization.IsWeightedLassoMin`; midpoint quadratic defect lower bound; uniqueness under `κ > 0` and injective `W.mulVec`; unconditional global minimizer existence under strictly positive $\ell_1$ weights (`∀ i, 0 < w i`) or strongly convex Tikhonov regularization (`0 < κ`, injective `W.mulVec`).
2. **Coordinatewise soft thresholding and top-$q$ active-set bound**: non-uniform coordinatewise soft thresholding `Optimization.vecSoftThreshold` built on `Real.softThreshold`, with deadzone, shrinkage, firm non-expansiveness, proximal optimality, and the energy-based active-set cardinality bound `Optimization.card_filter_softThreshold_ne_zero_le_of_sum_sq_le` using `Matrix.IsTopMagnitudeSupport`.
3. **ISTA operator, fixed-point optimality, and unconditional convergence**: smooth quadratic gradient `Optimization.tikhonovSmoothGrad`, ISTA step `Optimization.tikhonovIstaStep`, exact fixed-point optimality `Optimization.isTikhonovWeightedLassoMin_iff_tikhonovIstaStep_eq`, Frobenius smoothness bound `Optimization.tikhonovSmoothLipBound`, unconditional iterate convergence `Optimization.exists_isTikhonovWeightedLassoMin_and_tendsto_tikhonovIstaStep` for `0 < t`, `0 < L`, `t * L < 2`, and domain-authentic `Fin 2` positive and negative witnesses.

**Main declarations**

- `Optimization.tikhonovWeightedLassoObj`, `Optimization.weightedLassoObj`, `Optimization.tikhonovWeightedLassoObj_zero_kappa`, `Optimization.IsTikhonovWeightedLassoMin`, `Optimization.IsWeightedLassoMin`, `Optimization.tikhonovWeightedLassoObj_midpoint_le`, `Optimization.isTikhonovWeightedLassoMin_unique_of_injective`, `Optimization.exists_isTikhonovWeightedLassoMin`, `Optimization.exists_isTikhonovWeightedLassoMin_of_injective`, `Optimization.exists_isWeightedLassoMin`.
- `Optimization.vecSoftThreshold`, `Optimization.vecSoftThreshold_apply`, `Optimization.vecSoftThreshold_eq_zero_iff`, `Optimization.abs_vecSoftThreshold_sub_le`, `Optimization.vecL2NormSq_vecSoftThreshold_sub_add_le`, `Optimization.proximal_gap_vecSoftThreshold`, `Optimization.proximal_le_forall_iff_eq_vecSoftThreshold`, `Optimization.card_filter_softThreshold_ne_zero_le_of_sum_sq_le`.
- `Optimization.tikhonovSmoothGrad`, `Optimization.tikhonovIstaStep`, `Optimization.isTikhonovWeightedLassoMin_iff_tikhonovIstaStep_eq`, `Optimization.tikhonovSmoothLipBound`, `Optimization.vecL2NormSq_add_mul_le_tikhonovSmoothLipBound`, `Optimization.exists_isTikhonovWeightedLassoMin_and_tendsto_tikhonovIstaStep`, `Optimization.exists_isTikhonovWeightedLassoMin_and_tendsto_tikhonovIstaStep_of_pos_weight`, `Optimization.exists_isTikhonovWeightedLassoMin_and_tendsto_tikhonovIstaStep_of_injective`.
- `Optimization.exists_isTikhonovWeightedLassoMin_and_not_fin2`, `Optimization.exists_isWeightedLassoMin_and_not_fin2`.

**Sources**: [Hastie, Tibshirani & Wainwright 2015](https://doi.org/10.1201/b18401), *Statistical Learning with Sparsity*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck & Teboulle 2009](https://doi.org/10.1137/080716542), *A Fast Iterative Shrinkage-Thresholding Algorithm for Linear Inverse Problems*; [Zou & Hastie 2005](https://doi.org/10.1111/j.1467-9868.2005.00503.x), *Regularization and Variable Selection Via the Elastic Net*


