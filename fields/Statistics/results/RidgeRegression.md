# Ridge Regression

Area `PaperLib.Statistics.RidgeRegression` of DeepMind's PaperLib: 1 modules, 39 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 39 | Tikhonov--Ridge Regression |

### Tikhonov--Ridge Regression

`PaperLib.Statistics.RidgeRegression.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/RidgeRegression/Basic.lean) · 39 public theorems · 5 definitions · 672 lines

Finite-dimensional Tikhonov--ridge linear regression for a real design matrix `X : Matrix ι κ ℝ`, response vector `y : ι → ℝ` (or multi-output response matrix `Y : Matrix ι μ ℝ`), and scalar regularization parameter `lam : ℝ` over arbitrary finite observation and predictor index types `[Fintype ι]` and `[Fintype κ]`. Extending `PaperLib.Statistics.LinearModel.MultipleOLS`, adding the isotropic penalty `lam • 1` turns the positive semidefinite Gram matrix `gramMatrix X` into an unconditionally positive definite and invertible matrix `ridgeMatrix X lam` whenever `0 < lam`, yielding a unique global minimizer `ridgeEstimate X y lam` without any full-column-rank assumption on `X`.

**Main declarations**

- `ProbabilityTheory.ridgeMatrix`, `ProbabilityTheory.ridgeObjective`, `ProbabilityTheory.ridgeEstimate`, `ProbabilityTheory.ridgeResidual`, `ProbabilityTheory.ridgeMatrixEstimate`: ridge-regularized Gram matrix `gramMatrix X + lam • 1`, penalized sum-of-squared-errors objective, closed-form vector and multi-output matrix ridge estimators, and ridge residual vector, with `_def`, `_apply`, and zero-regularization APIs.
- `ProbabilityTheory.ridgeMatrix_isSymm`, `ProbabilityTheory.ridgeMatrix_transpose`, `ProbabilityTheory.ridgeMatrix_posSemidef`, `ProbabilityTheory.dotProduct_ridgeMatrix_mulVec`, `ProbabilityTheory.ridgeMatrix_posDef`, `ProbabilityTheory.isUnit_det_ridgeMatrix`, `ProbabilityTheory.ridgeObjective_nonneg`: symmetry, positive semidefiniteness for `0 ≤ lam`, quadratic-form identity, unconditional positive definiteness and determinant invertibility for `0 < lam` without full-rank hypotheses, and objective nonnegativity for `0 ≤ lam`.
- `ProbabilityTheory.ridgeObjective_eq_add_of_normalEq`, `ProbabilityTheory.ridgeObjective_eq_add_dotProduct_of_normalEq`, `ProbabilityTheory.isMinOn_ridgeObjective_iff_normalEq`, `ProbabilityTheory.ridgeMatrix_mulVec_ridgeEstimate`, `ProbabilityTheory.transpose_mulVec_ridgeResidual`, `ProbabilityTheory.ridgeObjective_ridgeEstimate_le`, `ProbabilityTheory.ridgeObjective_ridgeEstimate_lt_of_ne`, `ProbabilityTheory.isMinOn_ridgeObjective_iff_eq_ridgeEstimate`, `ProbabilityTheory.ridgeMatrix_mul_ridgeMatrixEstimate`, `ProbabilityTheory.ridgeMatrixEstimate_col_eq_ridgeEstimate`: quadratic excess decomposition, variational equivalence between global optimality (`IsMinOn ... Set.univ`) and the regularized normal equations, residual proportionality $X^{\mathsf{T}} e_{\lambda} = \lambda \hat{\beta}_{\lambda}$, strict uniqueness of `ridgeEstimate X y lam` for `0 < lam`, and multi-output columnwise consistency.
- `ProbabilityTheory.ridgeEstimate_add`, `ProbabilityTheory.ridgeEstimate_smul`, `ProbabilityTheory.ridgeEstimate_zero_response`, `ProbabilityTheory.ridgeEstimate_zero`, `ProbabilityTheory.ridgeResidual_zero`, `ProbabilityTheory.ridgeObjective_ridgeEstimate_le_sum_sq`, `ProbabilityTheory.lam_mul_sum_sq_ridgeEstimate_le`, `ProbabilityTheory.lam_sq_mul_sum_sq_ridgeEstimate_le`, `ProbabilityTheory.ridge_fin_two_rank_deficient_witness`, `ProbabilityTheory.ridge_fin_two_zero_and_neg_sharpness_witness`: response linearity, zero-regularization recovery of `multipleOlsEstimate`, three shrinkage norm bounds, and concrete `Fin 2 × Fin 2` rank-deficient witnesses demonstrating unique solvability at `lam = 1` alongside non-optimality of totalized OLS at `lam = 0` and indefiniteness/unboundedness at `lam = -1`.

**Sources**: [Hoerl & Kennard 1970](https://doi.org/10.1080/00401706.1970.10488634), *Ridge Regression: Biased Estimation for Nonorthogonal Problems*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


