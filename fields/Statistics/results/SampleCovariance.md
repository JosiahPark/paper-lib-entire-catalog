# Sample Covariance

Area `PaperLib.Statistics.SampleCovariance` of DeepMind's PaperLib: 8 modules, 172 public theorems, 19 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 50 | Bessel-Corrected Sample Covariance and Diagonal Ridge Regularization |
| `EntrywiseConcentration` | 14 | Entrywise Concentration of Empirical Second-Moment Matrices |
| `LedoitWolf` | 43 | Ledoit–Wolf Linear Shrinkage Covariance Estimation |
| `LedoitWolfBounds` | 12 | Non-Asymptotic Mean-Squared Error Bounds for the Ledoit–Wolf Estimator |
| `LedoitWolfConsistency` | 2 | High-Dimensional $L^2$ Consistency of the Ledoit–Wolf Estimator |
| `LedoitWolfFluctuations` | 3 | Fluctuation Variance Bounds for Sample Covariance Estimation |
| `LedoitWolfMoments` | 12 | Non-Asymptotic Moment Bounds for the Ledoit–Wolf Estimator |
| `ScaledFrobenius` | 36 | Dimension-Normalized Frobenius Inner Product and Norm |

### Bessel-Corrected Sample Covariance and Diagonal Ridge Regularization

`PaperLib.Statistics.SampleCovariance.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SampleCovariance/Basic.lean) · 50 public theorems · 2 definitions · 801 lines

Flags: 1 formalization caveat

Finite-sample Bessel-corrected empirical covariance matrices on `EuclideanSpace ℝ ι` and diagonal ridge regularization for positive-semidefinite covariance matrices:

1. **Bessel-corrected sample covariance (`ProbabilityTheory.besselSampleCov`)**: for a finite sample `X : κ → EuclideanSpace ℝ ι`, defines `((Fintype.card κ : ℝ) - 1)⁻¹ • ∑ i : κ, vecMulVec (X i - m) (X i - m)` where `m = TauCeti.finiteMean ℝ X`, yielding `0` when `Fintype.card κ ≤ 1` via totalized inversion. Establishes entrywise evaluation, vanishing on empty/singleton or constant samples, reindexing invariance, translation invariance, quadratic scaling under scalar multiplication, linear transformation congruence under `Matrix.toEuclideanLin`, trace formula, and the exact factor `(card κ) / (card κ - 1)` bridge to `TauCeti.sampleSecondMoment` when `2 ≤ card κ`.
2. **Symmetry, Hermitian structure, PSD, and quadratic form**: proves `IsSymm`, `IsHermitian`, `PosSemidef`, and the quadratic form identity `⟪v, (besselSampleCov X).toEuclideanLin v⟫_ℝ = (card κ - 1)⁻¹ * ∑ i, ⟪v, X i - m⟫_ℝ ^ 2`, together with kernel and positive-definiteness characterizations when `2 ≤ card κ`.
3. **Rank bound and small-sample singularity**: proves `(besselSampleCov X).rank = 0` for `card κ ≤ 1`, the centered-deviation rank bound `(besselSampleCov X).rank ≤ card κ - 1` for `1 ≤ card κ` via the Gram factorization `Dᵀ * D` and `TauCeti.sum_sub_finiteMean`, vanishing of trailing sorted eigenvalues, and singularity (`det = 0`, `¬ PosDef`) whenever `1 ≤ card ι` and `card κ ≤ card ι`.
4. **Diagonal ridge regularization (`ProbabilityTheory.diagRidgeCov`)**: defines `S + ε • 1`, proving symmetry, Hermitian structure, positive semidefiniteness (`0 ≤ ε`), strict positive definiteness (`0 < ε`), positive determinant, invertibility, stability under nonnegative diagonal additions, exact sorted-eigenvalue shift, and the eigenvalue lower bound `ε ≤ eigenvalues₀ k`.
5. **Nontrivial `EuclideanSpace ℝ (Fin 2)` witnesses**: exhibits `M = 2` points in `ℝ²` whose unregularized Bessel sample covariance is nonzero yet singular (`det = 0`, `¬ PosDef`) and stabilized to `PosDef` with eigenvalues `≥ 10⁻¹²` by `diagRidgeCov`, and `M = 3` points in `ℝ²` whose unregularized Bessel sample covariance is already `PosDef`.

**Main declarations**

- `ProbabilityTheory.besselSampleCov`, `ProbabilityTheory.besselSampleCov_def`, `ProbabilityTheory.besselSampleCov_apply`, `ProbabilityTheory.besselSampleCov_of_card_le_one`, `ProbabilityTheory.besselSampleCov_const`, `ProbabilityTheory.besselSampleCov_comp_equiv`, `ProbabilityTheory.besselSampleCov_add_const`, `ProbabilityTheory.besselSampleCov_sub_const`, `ProbabilityTheory.besselSampleCov_smul`, `ProbabilityTheory.besselSampleCov_map_toEuclideanLin`, `ProbabilityTheory.besselSampleCov_eq_smul_sampleSecondMoment`, `ProbabilityTheory.trace_besselSampleCov`.
- `ProbabilityTheory.isSymm_besselSampleCov`, `ProbabilityTheory.isHermitian_besselSampleCov`, `ProbabilityTheory.posSemidef_besselSampleCov`, `ProbabilityTheory.quadraticForm_besselSampleCov`, `ProbabilityTheory.posDef_besselSampleCov_iff`.
- `ProbabilityTheory.rank_besselSampleCov_of_card_le_one`, `ProbabilityTheory.rank_besselSampleCov_le`, `ProbabilityTheory.det_besselSampleCov_eq_zero_of_card_le`, `ProbabilityTheory.not_posDef_besselSampleCov_of_card_le`, `ProbabilityTheory.eigenvalues₀_besselSampleCov_eq_zero_of_card_le`.
- `ProbabilityTheory.diagRidgeCov`, `ProbabilityTheory.diagRidgeCov_def`, `ProbabilityTheory.diagRidgeCov_apply`, `ProbabilityTheory.diagRidgeCov_zero`, `ProbabilityTheory.isSymm_diagRidgeCov`, `ProbabilityTheory.isHermitian_diagRidgeCov`, `ProbabilityTheory.posSemidef_diagRidgeCov`, `ProbabilityTheory.posDef_diagRidgeCov`, `ProbabilityTheory.det_pos_diagRidgeCov`, `ProbabilityTheory.isUnit_det_diagRidgeCov`, `ProbabilityTheory.posDef_diagRidgeCov_add_diagonal`, `ProbabilityTheory.eigenvalues₀_diagRidgeCov_eq`, `ProbabilityTheory.eigenvalues₀_diagRidgeCov_ge`.
- `ProbabilityTheory.exists_fin2_besselSampleCov_det_zero_diagRidgeCov_posDef`, `ProbabilityTheory.exists_fin2_besselSampleCov_posDef`.

**Sources**: Anderson 2003, *An Introduction to Multivariate Statistical Analysis*; [Hoerl & Kennard 1970](https://doi.org/10.1080/00401706.1970.10488634), *Ridge Regression: Biased Estimation for Nonorthogonal Problems*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Entrywise Concentration of Empirical Second-Moment Matrices

`PaperLib.Statistics.SampleCovariance.EntrywiseConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SampleCovariance/EntrywiseConcentration.lean) · 14 public theorems · 0 definitions · 1,352 lines

Finite-sample entrywise and elementwise-maximum concentration inequalities for the empirical second-moment matrix `TauCeti.sampleSecondMoment` of independent random vectors under coordinatewise sub-Gaussian tails and under bounded standardized $4m$-th moments, proved under standard Lean axioms:

1. **Sub-Gaussian coordinate entrywise concentration**: when `X : Fin n → Ω → ι → ℝ` consists of independent observations with population second moment `S i j = ∫ ω, X k ω i * X k ω j ∂μ`, positive diagonal entries bounded by `M`, and standardized coordinates `X k · i / √(S i i)` satisfying `HasSubgaussianMGF` with parameter `(σ ^ 2).toNNReal`, polarization reduces every entry error to two centered squares of `(σ ^ 2).toNNReal`-sub-Gaussian linear combinations of second moment at most `1`. Moment power-series control of the centered-square moment-generating function yields both the wide-deviation exponential bound with denominator `128 * (1 + 4 * σ ^ 2) ^ 2 * M ^ 2` for `0 ≤ t ≤ 8 * (1 + 4 * σ ^ 2) * M` and the sharpened moderate/small-deviation bound with denominator `128 * (1 + σ ^ 2) ^ 2 * M ^ 2` for `0 ≤ t ≤ 8 * M`, together with finite-index union bounds scaling as `4 * (Fintype.card ι : ℝ) ^ 2`.
2. **Bounded-$4m$-th-moment coordinate entrywise concentration**: when each coordinate belongs to $L^{4m}(\mu)$ (`1 ≤ m`) with standardized $4m$-th moment at most `K_m`, expanding the $2m$-th power of the centered empirical sum annihilates all words with a singleton fiber by independence and bounds surviving words via weighted AM-GM and image subset counting (`m ^ (2 * m + 1) * n ^ m`), yielding the $L^{2m}$ moment bound and polynomial Markov tail bounds scaling as `m ^ (2 * m + 1) * 2 ^ (2 * m) * M ^ (2 * m) * (K_m + 1) / (n ^ m * δ ^ (2 * m))`.
3. **Joint non-vacuity witness**: exhibits a nontrivial product Rademacher space on `Fin n → Fin 2 → ℝ` simultaneously satisfying all sub-Gaussian and $4m$-th-moment hypotheses with non-constant off-diagonal empirical correlations.

**Main declarations**

- `ProbabilityTheory.measureReal_abs_sampleSecondMoment_sub_ge_le_of_hasSubgaussianMGF`, `ProbabilityTheory.measureReal_abs_sampleSecondMoment_sub_gt_le_of_hasSubgaussianMGF`, `ProbabilityTheory.measureReal_exists_abs_sampleSecondMoment_sub_ge_le_of_hasSubgaussianMGF`, `ProbabilityTheory.measureReal_exists_abs_sampleSecondMoment_sub_gt_le_of_hasSubgaussianMGF`.
- `ProbabilityTheory.measureReal_abs_sampleSecondMoment_sub_ge_le_of_hasSubgaussianMGF_small`, `ProbabilityTheory.measureReal_abs_sampleSecondMoment_sub_gt_le_of_hasSubgaussianMGF_small`, `ProbabilityTheory.measureReal_exists_abs_sampleSecondMoment_sub_ge_le_of_hasSubgaussianMGF_small` and `ProbabilityTheory.measureReal_exists_abs_sampleSecondMoment_sub_gt_le_of_hasSubgaussianMGF_small` for moderate/small-deviation sub-Gaussian entrywise concentration.
- `ProbabilityTheory.integral_sampleSecondMoment_sub_pow_two_mul_le`, `ProbabilityTheory.measureReal_abs_sampleSecondMoment_sub_ge_le_of_moment_bound`, `ProbabilityTheory.measureReal_abs_sampleSecondMoment_sub_gt_le_of_moment_bound`, `ProbabilityTheory.measureReal_exists_abs_sampleSecondMoment_sub_ge_le_of_moment_bound`, `ProbabilityTheory.measureReal_exists_abs_sampleSecondMoment_sub_gt_le_of_moment_bound`.
- `ProbabilityTheory.exists_nontrivial_sampleSecondMoment_concentration_witness`.

**Sources**: [Ravikumar, Wainwright, Raskutti & Yu 2011](https://doi.org/10.1214/11-ejs631), *High-dimensional covariance estimation by minimizing ℓ1-penalized log-determinant divergence*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*


### Ledoit–Wolf Linear Shrinkage Covariance Estimation

`PaperLib.Statistics.SampleCovariance.LedoitWolf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SampleCovariance/LedoitWolf.lean) · 43 public theorems · 12 definitions · 770 lines

Population oracle linear shrinkage toward the scaled identity and finite-sample Ledoit–Wolf covariance estimator $S^*$ on square real matrices, together with exact orthogonal MSE decomposition, oracle optimality, spectral compression, and concrete `Fin 2` witnesses (Ledoit and Wolf 2004).

**Main declarations**

- `ProbabilityTheory.ledoitWolfMu`, `ProbabilityTheory.ledoitWolfAlphaSq`, `ProbabilityTheory.ledoitWolfBetaSq`, `ProbabilityTheory.ledoitWolfDeltaSq`, `ProbabilityTheory.ledoitWolfOracle`: population mean eigenvalue $\mu$, dispersion $\alpha^2$, estimation error $\beta^2$, total variation $\delta^2 = \alpha^2 + \beta^2$, and linear shrinkage oracle $\rho_1 I + \rho_2 S$.
- `ProbabilityTheory.ledoitWolfDeltaSq_eq_alphaSq_add_betaSq`, `ProbabilityTheory.integral_scaledFrobeniusNormSq_ledoitWolfOracle_sub`, `ProbabilityTheory.ledoitWolfOracle_isMinOn`, `ProbabilityTheory.ledoitWolfOracle_min_mse`, `ProbabilityTheory.ledoitWolfOracle_eq_min_iff`: exact orthogonal MSE decomposition and unique optimality of $(\rho_1^*, \rho_2^*) = ((\beta^2 / \delta^2) \mu, \alpha^2 / \delta^2)$.
- `ProbabilityTheory.ledoitWolfSampleMeanEig`, `ProbabilityTheory.ledoitWolfSampleDSq`, `ProbabilityTheory.ledoitWolfSampleBBarSq`, `ProbabilityTheory.ledoitWolfSampleBSq`, `ProbabilityTheory.ledoitWolfSampleASq`, `ProbabilityTheory.ledoitWolfShrinkageWeight`, `ProbabilityTheory.ledoitWolfEstimate`: finite-sample shrinkage estimator $S^*$, convexity, symmetry, Hermitian structure, positive semidefiniteness, positive definiteness, and exact sorted eigenvalue compression.
- `ProbabilityTheory.exists_fin2_rademacher_ledoitWolf_witness`, `ProbabilityTheory.exists_fin2_rankOne_ledoitWolf_posDef_witness`: `[Nontrivial]` concrete `Fin 2` probabilistic Rademacher and rank-one singular-to-PD witnesses.

**Sources**: [Ledoit & Wolf 2004](https://doi.org/10.1016/s0047-259x(03)00096-4), *A well-conditioned estimator for large-dimensional covariance matrices*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Non-Asymptotic Mean-Squared Error Bounds for the Ledoit–Wolf Estimator

`PaperLib.Statistics.SampleCovariance.LedoitWolfBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SampleCovariance/LedoitWolfBounds.lean) · 12 public theorems · 3 definitions · 1,028 lines

Finite-sample quadratic-mean error bounds for the Ledoit–Wolf sample statistics $(d_n^2, \bar{b}_n^2, b_n^2, a_n^2)$ and the linear shrinkage estimator $S_n^* - \Sigma_n^*$ (Ledoit and Wolf 2004).

**Main declarations**

- `ProbabilityTheory.ledoitWolfBetaBound`, `ProbabilityTheory.ledoitWolfDSqMseBound`, `ProbabilityTheory.ledoitWolfBBarSqMseBound`: closed-form non-asymptotic upper bounds for $\beta_n^2$, $\mathbb{E}[(d_n^2 - \delta_n^2)^2]$, and $\mathbb{E}[(\bar{b}_n^2 - \beta_n^2)^2]$.
- `ProbabilityTheory.memLp_ledoitWolfEstimate_apply`, `ProbabilityTheory.ledoitWolf_dSq_mse_le`, `ProbabilityTheory.ledoitWolf_bBarSq_mse_le`, `ProbabilityTheory.ledoitWolf_bSq_mse_le`, `ProbabilityTheory.ledoitWolf_aSq_mse_le`, `ProbabilityTheory.ledoitWolf_estimate_sub_oracle_mse_le`: finite-sample quadratic-mean error bounds for $d_n^2$, $\bar{b}_n^2$, $b_n^2$, $a_n^2$, and $S_n^* - \Sigma_n^*$.

**Sources**: [Ledoit & Wolf 2004](https://doi.org/10.1016/s0047-259x(03)00096-4), *A well-conditioned estimator for large-dimensional covariance matrices*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### High-Dimensional $L^2$ Consistency of the Ledoit–Wolf Estimator

`PaperLib.Statistics.SampleCovariance.LedoitWolfConsistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SampleCovariance/LedoitWolfConsistency.lean) · 2 public theorems · 0 definitions · 585 lines

High-dimensional $L^2$ consistency under the proportional asymptotic regime $p_n / k_n \le C$ for the Ledoit–Wolf sample statistics $(m_n, d_n^2, \bar{b}_n^2, b_n^2, a_n^2)$, the shrinkage estimator $S_n^*$, and asymptotic equivalence of its expected quadratic loss with the population linear shrinkage oracle $\Sigma_n^*$ (Ledoit and Wolf 2004).

**Main declarations**

- `ProbabilityTheory.ledoitWolf_l2_consistency`: quadratic-mean convergence of $(m_n, d_n^2, \bar{b}_n^2, b_n^2, a_n^2, S_n^*)$ to $(\mu_n, \delta_n^2, \beta_n^2, \beta_n^2, \alpha_n^2, \Sigma_n^*)$ under $p_n / k_n \le C$.
- `ProbabilityTheory.ledoitWolf_l2_consistency_risk`: asymptotic oracle quadratic-risk equivalence $\bigl|\mathbb{E}[\|S_n^* - \Sigma_n\|_{F,p_n}^2] - \mathbb{E}[\|\Sigma_n^* - \Sigma_n\|_{F,p_n}^2]\bigr| \to 0$.

**Sources**: [Ledoit & Wolf 2004](https://doi.org/10.1016/s0047-259x(03)00096-4), *A well-conditioned estimator for large-dimensional covariance matrices*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Fluctuation Variance Bounds for Sample Covariance Estimation

`PaperLib.Statistics.SampleCovariance.LedoitWolfFluctuations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SampleCovariance/LedoitWolfFluctuations.lean) · 3 public theorems · 0 definitions · 623 lines

Non-asymptotic second-moment bounds for the diagonal quadratic fluctuation, off-diagonal pairwise inner-product fluctuation, and centered linear functional arising in the quadratic expansion of $\|S_n - \mu_n I\|_{F,p}^2 - \delta_n^2$ and $\bar{b}_n^2 - \beta_n^2$ (Ledoit and Wolf 2004).

**Main declarations**

- `ProbabilityTheory.ledoitWolf_sampleSecondMoment_diag_var_le`: variance bound $\mathbb{E}[D_n^2] \le 8(p^2 C_8 + C_\Sigma^4)/n^3$ for the diagonal empirical second-moment fluctuation.
- `ProbabilityTheory.ledoitWolf_sampleSecondMoment_offdiag_var_le`: variance bound $\mathbb{E}[O_n^2] \le 8(C_p p + 2 C_\Sigma^2 \sqrt{C_8} + C_\Sigma^4)/n^2$ for the off-diagonal pairwise inner-product fluctuation.
- `ProbabilityTheory.ledoitWolf_centered_inner_mse_le`: second-moment bound $\mathbb{E}[(2\langle \Sigma_n - \mu_n I, S_n - \Sigma_n\rangle_{F,p})^2] \le 16 C_\Sigma^2 \sqrt{C_8}/n$ for the centered linear fluctuation.

**Sources**: [Ledoit & Wolf 2004](https://doi.org/10.1016/s0047-259x(03)00096-4), *A well-conditioned estimator for large-dimensional covariance matrices*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Non-Asymptotic Moment Bounds for the Ledoit–Wolf Estimator

`PaperLib.Statistics.SampleCovariance.LedoitWolfMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SampleCovariance/LedoitWolfMoments.lean) · 12 public theorems · 0 definitions · 692 lines

Non-asymptotic quadratic-mean and fourth-moment bounds for independent sums, the empirical second-moment matrix, and the sample mean eigenvalue in the Ledoit–Wolf covariance shrinkage framework (Ledoit and Wolf 2004).

**Main declarations**

- `ProbabilityTheory.memLp_coord_mul_of_memLp_norm_sq`, `ProbabilityTheory.integral_centered_sq_le`, `ProbabilityTheory.integral_sq_sum_le_of_iIndepFun`, `ProbabilityTheory.integral_pow_four_sum_le_of_iIndepFun`: $L^2$/$L^4$ integrability and second/fourth-moment bounds for sums of centered independent random variables.
- `ProbabilityTheory.sampleSecondMoment_eq_inv_sum`, `ProbabilityTheory.sampleSecondMoment_sub_eq_inv_sum`, `ProbabilityTheory.memLp_sampleSecondMoment_apply`, `ProbabilityTheory.integral_sampleSecondMoment_apply`: algebraic outer-product expansion, $L^4$ entry integrability, and unbiasedness of `TauCeti.sampleSecondMoment`.
- `ProbabilityTheory.ledoitWolf_sampleSecondMoment_betaSq_eq`, `ProbabilityTheory.ledoitWolf_sampleSecondMoment_betaSq_le`, `ProbabilityTheory.ledoitWolf_meanEig_mse_le`, `ProbabilityTheory.ledoitWolf_meanEig_fourth_le`: exact independence decomposition and non-asymptotic bounds on $\beta_n^2$, $\mathbb{E}[(m_n - \mu_n)^2]$, and $\mathbb{E}[(m_n - \mu_n)^4]$.

**Sources**: [Ledoit & Wolf 2004](https://doi.org/10.1016/s0047-259x(03)00096-4), *A well-conditioned estimator for large-dimensional covariance matrices*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Dimension-Normalized Frobenius Inner Product and Norm

`PaperLib.Statistics.SampleCovariance.ScaledFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SampleCovariance/ScaledFrobenius.lean) · 36 public theorems · 2 definitions · 390 lines

Dimension-normalized Frobenius inner product $\langle A, B \rangle_{F,p} = p^{-1} \mathrm{tr}(A^\top B)$ and squared norm $\|A\|_{F,p}^2 = p^{-1} \mathrm{tr}(A^\top A)$ on square real matrices, with bilinearity, Cauchy–Schwarz, Pythagorean identity-centering decomposition, rank-one outer product formulas, and Euclidean spectral operator-norm domination (Ledoit and Wolf 2004).

**Main declarations**

- `Matrix.scaledFrobeniusInner`, `Matrix.scaledFrobeniusInner_def`, `Matrix.scaledFrobeniusInner_apply`, `Matrix.scaledFrobeniusInner_comm`, `Matrix.scaledFrobeniusInner_add_left`, `Matrix.scaledFrobeniusInner_add_right`, `Matrix.scaledFrobeniusInner_sum_left`, `Matrix.scaledFrobeniusInner_sum_right`, `Matrix.scaledFrobeniusInner_smul_left`, `Matrix.scaledFrobeniusInner_smul_right`, `Matrix.scaledFrobeniusInner_sub_left`, `Matrix.scaledFrobeniusInner_sub_right`, `Matrix.scaledFrobeniusInner_one_right`, `Matrix.scaledFrobeniusInner_one_left`, `Matrix.scaledFrobeniusInner_one_self`, `Matrix.scaledFrobeniusInner_sub_scaled_trace_one`: definition, bilinearity, and trace/identity orthogonality identities.
- `Matrix.scaledFrobeniusNormSq`, `Matrix.scaledFrobeniusNormSq_def`, `Matrix.scaledFrobeniusNormSq_eq_inner`, `Matrix.scaledFrobeniusNormSq_eq_sum_sq`, `Matrix.scaledFrobeniusNormSq_nonneg`, `Matrix.scaledFrobeniusNormSq_eq_zero_iff`, `Matrix.scaledFrobeniusNormSq_smul`, `Matrix.scaledFrobeniusNormSq_neg`, `Matrix.scaledFrobeniusNormSq_one`, `Matrix.scaledFrobeniusNormSq_add`, `Matrix.scaledFrobeniusNormSq_sub`, `Matrix.scaledFrobeniusInner_sq_le`, `Matrix.scaledFrobeniusNormSq_add_le`, `Matrix.scaledFrobeniusNormSq_eq_sub_sq_add`: norm-squared identities, Cauchy–Schwarz, and Pythagorean decomposition around `c • 1`.
- `Matrix.scaledFrobeniusInner_vecMulVec`, `Matrix.scaledFrobeniusNormSq_vecMulVec`, `Matrix.scaledFrobeniusInner_vecMulVec_right`, `Matrix.scaledFrobeniusNormSq_le_l2_opNorm_sq`, `Matrix.abs_scaledFrobeniusInner_vecMulVec_le`: rank-one `vecMulVec` evaluation and spectral operator-norm bounds.

**Sources**: [Ledoit & Wolf 2004](https://doi.org/10.1016/s0047-259x(03)00096-4), *A well-conditioned estimator for large-dimensional covariance matrices*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


