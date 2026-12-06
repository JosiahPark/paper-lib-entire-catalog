# Matrix Sampling

Area `PaperLib.Probability.MatrixSampling` of DeepMind's PaperLib: 7 modules, 96 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CutNorm` | 19 | Cut Norm, `ℓ_∞ → ℓ_1` Norm, and Random Principal Submatrix Cut-Norm Decay |
| `DecouplingContraction` | 6 | Off-Diagonal Decoupling and Talagrand Rademacher Contraction |
| `OperatorSampling` | 6 | Operator-Norm Law of Large Numbers for Random Rank-One Matrices |
| `OrderStatistics` | 4 | Log-Weighted Bernoulli Maximum Order Statistics |
| `RademacherMatrix` | 16 | Symmetric Matrix Rademacher Inequalities and Rank-One Matrix Khintchine Bounds |
| `RowSampling` | 26 | Stable Rank, Top Right-Singular Projections, and Length-Squared Row-Sampling SVD |
| `SpectralDecay` | 19 | Spectral-Norm Submatrix Decay under Bernoulli Coordinate Sampling |

### Cut Norm, `ℓ_∞ → ℓ_1` Norm, and Random Principal Submatrix Cut-Norm Decay

`PaperLib.Probability.MatrixSampling.CutNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatrixSampling/CutNorm.lean) · 19 public theorems · 5 definitions · 1,307 lines

Building on `PaperLib.Probability.MatrixSampling.DecouplingContraction`, this module develops:

1. **Cut Norm, `ℓ_∞ → ℓ_1` Norm, and Column Euclidean Sum (`Matrix.cutNorm`, `Matrix.linfToL1Norm`, `Matrix.colEuclideanSum`)**: Proves transpose invariance, subadditivity, the two-sided norm equivalence `A.cutNorm ≤ A.linfToL1Norm ≤ 4 * A.cutNorm`, and the Cauchy–Schwarz inequality `A.colEuclideanSum ≤ √|n| * ‖A‖_F`.
2. **Row-Bernoulli `ℓ_∞ → ℓ_1` Sampling and Random Principal Submatrix Cut-Norm Decay**: Proves `Matrix.row_bernoulli_linfToL1Norm_le` by Giné–Zinn symmetrization and Talagrand contraction, and combines it with Bourgain–Tzafriri off-diagonal decoupling to establish the three-term cut-norm submatrix decay inequality (`Matrix.expected_submatrix_cutNorm_le`), along with a concrete `Fin 2` instantiation (`Matrix.exists_cutNorm_submatrix_decay_witness`).

**Main declarations**

- `Matrix.cutNorm`, `Matrix.cutNorm_def`, `Matrix.abs_sum_submatrix_le_cutNorm`, `Matrix.cutNorm_nonneg`, `Matrix.cutNorm_zero`, `Matrix.cutNorm_transpose`, `Matrix.cutNorm_add_le`
- `Matrix.linfToL1Norm`, `Matrix.linfToL1Norm_def`, `Matrix.linfToL1Norm_eq_sup_sum_abs`, `Matrix.linfToL1Norm_nonneg`, `Matrix.linfToL1Norm_transpose`, `Matrix.cutNorm_le_linfToL1Norm`, `Matrix.linfToL1Norm_le_four_mul_cutNorm`
- `Matrix.colEuclideanSum`, `Matrix.colEuclideanSum_def`, `Matrix.colEuclideanSum_nonneg`, `Matrix.colEuclideanSum_le_sqrt_card_mul_frobenius`
- `Matrix.row_bernoulli_linfToL1Norm_le`, `Matrix.expected_submatrix_cutNorm_le`, `Matrix.exists_cutNorm_submatrix_decay_witness`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [de la Peña & Giné 1999](https://doi.org/10.1007/978-1-4612-0537-1), *Decoupling: From Dependence to Independence*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*; [Alon & Naor 2006](https://doi.org/10.1137/s0097539704441629), *Approximating the Cut-Norm via Grothendieck's Inequality*; [Bourgain & Tzafriri 1987](https://doi.org/10.1007/bf02772174), *Invertibility of 'large' submatrices with applications to the geometry of Banach spaces and harmonic analysis*


### Off-Diagonal Decoupling and Talagrand Rademacher Contraction

`PaperLib.Probability.MatrixSampling.DecouplingContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatrixSampling/DecouplingContraction.lean) · 6 public theorems · 3 definitions · 1,180 lines

This module establishes two core functional-analytic concentration tools for bilinear and submatrix sampling:

1. **Bourgain–Tzafriri Off-Diagonal Decoupling in Real Banach Spaces**: Proves the centered selector decoupling inequality (constant `4`) via uniform Boolean partitions `I → Bool` and zero-mean coordinate splicing on `Measure.pi`, and deduces the general uncentered off-diagonal decoupling inequality with Rudelson–Vershynin's exact constant `20`.
2. **Talagrand's Rademacher Contraction Inequality**: Proves the `1`-Lipschitz Rademacher supremum comparison over finite index sets `T`, together with its two-sided `ℓ_∞ → ℓ_1` absolute-value removal corollary on `{-1, 1}^κ` and a concrete nontrivial `Fin 2` witness.

**Main declarations**

- `ProbabilityTheory.bourgain_tzafriri_offDiag_centered_le`
- `ProbabilityTheory.bourgain_tzafriri_offDiag_le`
- `ProbabilityTheory.rademacher_contraction_sup`
- `ProbabilityTheory.rademacher_sup_inner_abs_le_l1`
- `ProbabilityTheory.rademacher_sup_abs_inner_le_l1`
- `ProbabilityTheory.exists_decoupling_contraction_witness`

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [de la Peña & Giné 1999](https://doi.org/10.1007/978-1-4612-0537-1), *Decoupling: From Dependence to Independence*; [Bourgain & Tzafriri 1987](https://doi.org/10.1007/bf02772174), *Invertibility of 'large' submatrices with applications to the geometry of Banach spaces and harmonic analysis*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*


### Operator-Norm Law of Large Numbers for Random Rank-One Matrices

`PaperLib.Probability.MatrixSampling.OperatorSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatrixSampling/OperatorSampling.lean) · 6 public theorems · 2 definitions · 892 lines

Building on `PaperLib.Probability.MatrixSampling.RademacherMatrix`, this module establishes the Rudelson–Vershynin operator-norm law of large numbers and sub-Gaussian tail bound for sums of independent random rank-one outer products:

1. **Banach-Space Giné–Zinn Symmetrization for Independent Random Matrices**: Coordinate-swap measure preservation on `(Measure.pi ν).prod (Measure.pi ν)` combined with Bochner–Jensen yields `∫ ‖∑ (X_i - 𝔼 X_i)‖^p ∂μ ≤ 2^(p+1) ∫ 𝔼_ε ‖∑ ε_i X_i‖^p ∂μ`.
2. **Self-Bounding Empirical Covariance $L^p$ Inequality**: Combining symmetrization with the dimension-free rank-one matrix Khintchine inequality (`Matrix.rademacher_lp_vecMulVec_sum_le_card_index`) proves `E_p ≤ (a √p / 2) √(E_p + 1)` with `a = 2048 M √(log d / d)` for `2 ≤ d`, `‖Y_i‖ ≤ M` a.e., and `‖𝔼 Y_i Y_iᵀ‖_2 ≤ 1`.
3. **Expectation and Sub-Gaussian Tail Bounds**: Deduces `∫ ‖(1/d) ∑ Y_i Y_iᵀ - E‖_2 ∂μ ≤ a` whenever `a ≤ 1`, and for all `t ∈ [0, 1)`, `μ.real {ω | t < ‖(1/d) ∑ Y_i Y_iᵀ - E‖_2} ≤ 2 exp(-t^2 / (2 e a^2))`, plus a `Fin 2` witness.

**Main declarations**

- `Matrix.centered_sum_rpow_le_rademacher`
- `Matrix.operator_sampling_moment_le`
- `Matrix.operator_sampling_min_moment_le`
- `Matrix.operator_sampling_expectation_le`
- `Matrix.operator_sampling_probReal_gt_le`
- `Matrix.exists_operator_sampling_witness`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Rudelson 1999](https://doi.org/10.1006/jfan.1998.3384), *Random Vectors in the Isotropic Position*; [Tropp 2011](https://doi.org/10.1007/s10208-011-9099-z), *User-Friendly Tail Bounds for Sums of Random Matrices*; [Lust-Piquard & Pisier 1991](https://doi.org/10.1007/bf02384340), *Non commutative Khintchine and Paley inequalities*


### Log-Weighted Bernoulli Maximum Order Statistics

`PaperLib.Probability.MatrixSampling.OrderStatistics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatrixSampling/OrderStatistics.lean) · 4 public theorems · 0 definitions · 1,266 lines

This module proves Rudelson–Vershynin's sharp two-sided expectation bounds for the log-weighted maximum of independent Bernoulli-selected nonnegative sequences, together with an elementary probability-space Cauchy–Schwarz inequality for square roots:

1. **Square-Root Cauchy–Schwarz and Log-Sqrt Concavity Bounds**: Establishes probability-space square-root Cauchy–Schwarz and Jensen's inequality for `u ↦ √(log(e + u))` on `[0, ∞)` using only `Real.log_le_sub_one_of_pos`.
2. **Two-Sided Bernoulli Order Statistics (`bernoulli_weighted_log_max_le`, `bernoulli_weighted_log_max_ge`, `bernoulli_weighted_log_max_bounds`)**: Proves exact upper constant `4 * δ` and lower constant `δ / (4 * e)` for `∫ ω, √(log(e + ∑ j, ξ_j(ω))) * max_j (ξ_j(ω) a_j) ∂μ` whenever `2 / n < δ ≤ 1`, plus a concrete nontrivial `Fin 3` witness.

**Main declarations**

- `ProbabilityTheory.bernoulli_weighted_log_max_le`
- `ProbabilityTheory.bernoulli_weighted_log_max_ge`
- `ProbabilityTheory.bernoulli_weighted_log_max_bounds`
- `ProbabilityTheory.exists_bernoulli_order_statistics_witness`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rudelson 1999](https://doi.org/10.1006/jfan.1998.3384), *Random Vectors in the Isotropic Position*; [Bourgain & Tzafriri 1987](https://doi.org/10.1007/bf02772174), *Invertibility of 'large' submatrices with applications to the geometry of Banach spaces and harmonic analysis*


### Symmetric Matrix Rademacher Inequalities and Rank-One Matrix Khintchine Bounds

`PaperLib.Probability.MatrixSampling.RademacherMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatrixSampling/RademacherMatrix.lean) · 16 public theorems · 0 definitions · 1,271 lines

For real symmetric matrices under `Matrix.Norms.L2Operator` and `MatrixOrder`, this module proves:

1. **Symmetric Matrix Rademacher Hoeffding MGF, Tail, and $L^p$ Moment Bounds**: Combining `Real.cosh_le_exp_half_sq` with Lieb's concavity inequality (`Matrix.finset_sum_weight_trace_exp_add_le`) yields the Laplace-transform bound `𝔼_ε Tr exp(θ ∑ ε_i A_i) ≤ Tr exp((θ^2 / 2) ∑ A_i^2)`, the sub-Gaussian hypercube tail bound `≤ 2 |n| exp(-t^2 / (2 σ^2))`, and the Rudelson–Vershynin additive $L^p$ Rademacher bound `(𝔼_ε ‖∑ ε_i A_i‖_2^p)^(1/p) ≤ 64 √(p + log |n|) ‖∑ A_i^2‖_2^(1/2)` for all `1 ≤ p`.
2. **Sub-Gaussian $L^p$-Moment-to-Tail Inequalities**: If `(∫ |Z|^p ∂μ)^(1/p) ≤ K √p` for all `1 ≤ p`, optimizing Markov's inequality at `p = t^2 / (e K^2)` yields `μ.real {ω | t < |Z ω|} ≤ 2 exp(-t^2 / (2 e K^2))` for all `0 ≤ t`.
3. **Rank-One Matrix Khintchine Inequality and Subspace-Dimension Reduction**: Specializing to `vecMulVec (y i).ofLp (y i).ofLp` (`y : ι → EuclideanSpace ℝ n`) together with an orthonormal basis reduction onto `Submodule.span ℝ (Set.range y)` yields the dimension-optimal bound replacing `Fintype.card n` by `min (Fintype.card n) (Fintype.card ι)` (and hence by `Fintype.card ι`, independent of the ambient dimension `n`), plus a `Fin 2` non-vacuity witness.

**Main declarations**

- `Matrix.expect_trace_exp_add_rademacher_sum_le`, `Matrix.expect_trace_exp_rademacher_sum_le`, `Matrix.rademacher_prob_l2OpNorm_sum_ge_le`, `Matrix.rademacher_lp_l2OpNorm_sum_le`
- `ProbabilityTheory.expect_rpow_le_of_subgaussian_tail`, `ProbabilityTheory.rpow_moment_le_of_measureReal_ge_le`, `ProbabilityTheory.measureReal_gt_le_of_rpow_moment_le`, `ProbabilityTheory.measureReal_ge_le_of_rpow_moment_le`
- `Matrix.vecMulVec_self_sq`, `Matrix.l2_opNorm_vecMulVec_self`, `Matrix.rademacher_lp_vecMulVec_sum_le`, `Matrix.rademacher_lp_vecMulVec_sum_le_finrank_span`, `Matrix.rademacher_lp_vecMulVec_sum_le_card_support`, `Matrix.rademacher_lp_vecMulVec_sum_le_min_card`, `Matrix.rademacher_lp_vecMulVec_sum_le_card_index`, `Matrix.exists_rademacher_rankOne_khintchine_witness`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Tropp 2011](https://doi.org/10.1007/s10208-011-9099-z), *User-Friendly Tail Bounds for Sums of Random Matrices*; [Lust-Piquard & Pisier 1991](https://doi.org/10.1007/bf02384340), *Non commutative Khintchine and Paley inequalities*; [Ahlswede & Winter 2002](https://doi.org/10.1109/18.985947), *Strong converse for identification via quantum channels*; [Buchholz 2001](https://doi.org/10.1007/pl00004425), *Operator Khintchine inequality in non-commutative probability*


### Stable Rank, Top Right-Singular Projections, and Length-Squared Row-Sampling SVD

`PaperLib.Probability.MatrixSampling.RowSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatrixSampling/RowSampling.lean) · 26 public theorems · 5 definitions · 939 lines

Flags: 3 formalization caveats

For a real matrix `A : Matrix m n ℝ` under `Matrix.Norms.L2Operator`, this module develops:

1. **Frobenius-to-Spectral Stable Rank (`Matrix.stableRank`)**: `A.stableRank = (∑ i, ∑ j, A i j ^ 2) / ‖A‖_2 ^ 2`, its equivalence with the squared Frobenius to squared spectral norm ratio and with the Gram intrinsic dimension `(Aᵀ * A).intrinsicDim`, scaling invariance, the universal bounds `1 ≤ A.stableRank ≤ A.rank` for `A ≠ 0`, and continuity at every nonzero matrix (perturbation stability).
2. **Canonical Top-`k` Right-Singular Projection (`Matrix.topRightSingularProj`)**: Orthogonal projection `P_k(M) ∈ M_n(ℝ)` onto the span of the ordered right singular vectors of `M` with index `< k` and `σ_i(M) > 0`, establishing symmetry, idempotence, exact agreement `M * P_k(M) = M.truncatedSVD k`, kernel containment `ker M ≤ ker P_k(M)`, rank bound `(A * P_k(M)).rank ≤ k`, and the deterministic Weyl–Eckart–Young Gram-perturbation bound `‖A - A * P_k(M)‖_2 ^ 2 ≤ σ_k(A) ^ 2 + 2 ‖Aᵀ * A - (c • M)ᵀ * (c • M)‖_2`.
3. **Length-Squared Row-Sampling Low-Rank Approximation**: Drawing `d ≥ 2^32 (r / (ε^4 δ)) log(r / (ε^4 δ))` rows independently with replacement with probabilities `A.rowLengthSqProb i = ‖A_{i, •}‖_2 ^ 2 / ‖A‖_F ^ 2` and normalizing each selected row to unit Euclidean length produces `Ã = A.sampledNormalizedRows (fun t ↦ idx t ω)` such that, with probability at least `1 - 2 exp(-(1 / 4) / δ)`, simultaneously for all `k ≥ 1`, `(A * P_k(Ã)).rank ≤ k`, `ker Ã ≤ ker P_k(Ã)`, and `‖A - A * P_k(Ã)‖_2 ≤ σ_k(A) + ε ‖A‖_2`.

**Main declarations**

- `Matrix.stableRank`, `Matrix.stableRank_eq_frobenius_div_l2_sq`, `Matrix.stableRank_eq_intrinsicDim_gram`, `Matrix.one_le_stableRank_of_ne_zero`, `Matrix.stableRank_le_rank`, `Matrix.continuousAt_stableRank`
- `Matrix.topRightSingularProj`, `Matrix.mul_topRightSingularProj_eq_truncatedSVD`, `Matrix.ker_le_ker_topRightSingularProj`, `Matrix.rank_mul_topRightSingularProj_le`, `Matrix.l2OpNorm_sub_mul_topRightSingularProj_sq_le_smul`, `Matrix.l2OpNorm_sub_mul_topRightSingularProj_sq_le`
- `Matrix.rowLengthSqProb`, `Matrix.unitNormalizedRow`, `Matrix.sampledNormalizedRows`, `Matrix.probReal_rowSample_lowRank_approx`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rudelson 1999](https://doi.org/10.1006/jfan.1998.3384), *Random Vectors in the Isotropic Position*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*; [Tropp 2011](https://doi.org/10.1007/s10208-011-9099-z), *User-Friendly Tail Bounds for Sums of Random Matrices*


### Spectral-Norm Submatrix Decay under Bernoulli Coordinate Sampling

`PaperLib.Probability.MatrixSampling.SpectralDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MatrixSampling/SpectralDecay.lean) · 19 public theorems · 5 definitions · 1,385 lines

Flags: 1 formalization caveat

For a real matrix `A : Matrix m n ℝ` under `Matrix.Norms.L2Operator`, passing to a random column submatrix `A * diagonal ξ` (or row submatrix `diagonal ξ * A`) with independent `Bernoulli(q / |n|)` indicators combines global operator-norm decay `√(q / |n|) ‖A‖_2` with local column-length order statistics `√(log q) ‖A‖_{(k), col}` at `k = ⌊|n| / q⌋₊`.

**Main declarations**

- `Matrix.colEuclideanNorm`, `Matrix.sortedColNorms`, `Matrix.topColAvgNorm`
- `Matrix.l2OpNorm_colSubmatrix_eq_mul_diagonal`, `Matrix.l2OpNorm_rowSubmatrix_eq_diagonal_mul`
- `Matrix.expected_mul_diag_l2OpNorm_le`, `Matrix.expected_diag_mul_l2OpNorm_le`
- `Matrix.expected_colSubmatrix_l2OpNorm_le`, `Matrix.expected_rowSubmatrix_l2OpNorm_le`
- `Matrix.exists_submatrix_spectral_decay_witness`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Bourgain & Tzafriri 1987](https://doi.org/10.1007/bf02772174), *Invertibility of 'large' submatrices with applications to the geometry of Banach spaces and harmonic analysis*; [Rudelson 1999](https://doi.org/10.1006/jfan.1998.3384), *Random Vectors in the Isotropic Position*; [Tropp 2011](https://doi.org/10.1007/s10208-011-9099-z), *User-Friendly Tail Bounds for Sums of Random Matrices*


