# Linear Model

Area `PaperLib.Statistics.LinearModel` of DeepMind's PaperLib: 32 modules, 1,409 public theorems, 240 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsymptoticOLS` | 41 | Random-Design Consistency, Asymptotic Normality, and Adaptive Weights of Multivariate OLS |
| `ComplexOLS` | 45 | Complex Multivariate Ordinary Least Squares and Orthogonal Projections |
| `ConfoundingInterval` | 41 | Uncentered Correlation, OLS Projection Determination, and Confounding Intervals |
| `Consistency` | 26 | Consistency of Multivariate and Clustered Ordinary Least Squares Estimators |
| `DegreesOfFreedom` | 39 | Effective Degrees of Freedom, Stein Divergence, and Linear Model Information Criteria |
| `EickerHuberWhite` | 53 | Eicker–Huber–White Heteroskedasticity-Robust Covariance, Linear Invariance, Block Decoupling, |
| `EllipticalAngle` | 7 | Elliptical Gaussian Spherical-Cap Bounds and Subspace $\Psi$-Tail Inequalities |
| `FixedInterceptOLS` | 68 | Fixed-Intercept Ordinary Least Squares, Residual Deviation, and Two-Regressor Specialization |
| `ForwardRegression` | 49 | Online Forward Linear Regression, Discounted Forward Regret, and Matrix Sensitivity |
| `FrischWaughLovell` | 38 | Partitioned Ordinary Least Squares and the Frisch--Waugh--Lovell Theorem |
| `GaussMarkov` | 58 | Stochastic Gauss–Markov Linear Models, Aitken Generalized Least Squares, and BLUE Optimality |
| `GaussianProjection` | 19 | Gaussian Linear-Model Projections, Sufficiency, and Linear-Quadratic Tails |
| `GaussianSubspaceTail` | 14 | Dasgupta–Gupta Subspace Projection and Chi-Squared Exponential Tail Bounds |
| `GeneralizedLeastSquares` | 21 | Generalized Least Squares, Constrained Regression, and Linear Wald/F Tests |
| `InverseCalibration` | 48 | Adjusted Coefficient of Determination and Fieller Inverse Calibration |
| `LinearEqualityKKT` | 34 | Linear-Equality Constrained Convex Optimization, Linearity CQ, and Sensitivity |
| `MallowsCp` | 51 | Generalized Mallows' $C_p$ Criterion for Linear Estimators |
| `MultipleOLS` | 50 | Multiple Ordinary Least Squares, Normal Equations, and Two-Predictor Cramer's Rule |
| `OneWayAnova` | 62 | One-Way Analysis of Variance and Tukey Pairwise Contrasts |
| `OrthogonalProjection` | 25 | Orthogonal Projection Matrices, Annihilators, and Euclidean Subspace Bridge |
| `PartialLeastSquares` | 30 | Partial Least Squares Quadratic Risk, Krylov Subspaces, and Theoretical Variables |
| `PartitionedOLS` | 75 | Partitioned Ordinary Least Squares, Frisch--Waugh--Lovell, and Omitted Variable Bias |
| `PermutationGaussianTail` | 10 | Balanced Permutation Cycle Partitions and Gaussian Permutation-Cancellation Lower Tails |
| `PolyhedralSelection` | 55 | Polyhedral Selective Inference |
| `RecursiveIV` | 71 | Batch and Recursive Instrumental-Variables Linear Estimation |
| `RestrictedGaussMarkov` | 52 | Linearly Restricted Gauss–Markov Estimation Under Positive-Definite and Singular Dispersion |
| `RidgeRegression` | 35 | Multivariate Ridge Regression with Unpenalized Intercept |
| `RobustVariance` | 91 | Heteroskedasticity-Consistent Sandwich Covariance, Leverage Scores, and Treatment-Interaction OLS |
| `SandwichAsymptotics` | 40 | Population Best Linear Prediction, Sample OLS Consistency, and White's Sandwich Asymptotics |
| `SimpleOLS` | 100 | Simple Ordinary Least Squares, One-Way Fixed Effects, and Forecast Error Metrics |
| `SphericalAngle` | 31 | Spherical Cosine-Angle Laws and Subspace Energy-Ratio Bounds |
| `StudentTCritical` | 30 | Student-t Critical Values, Gaussian Limits, and Tail Bounds |

### Random-Design Consistency, Asymptotic Normality, and Adaptive Weights of Multivariate OLS

`PaperLib.Statistics.LinearModel.AsymptoticOLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/AsymptoticOLS.lean) · 41 public theorems · 9 definitions · 1,239 lines

Random-design asymptotic theory for the multivariate ordinary least-squares estimator `ProbabilityTheory.streamOlsEstimate` over a finite predictor index type, combining `ProbabilityTheory.multipleOlsEstimate`, Etemadi's strong law (`ProbabilityTheory.strong_law_ae_real`), multivariate Lindeberg--Lévy CLT, random-matrix Slutsky transfer, and Pólya uniform Gaussian anti-concentration.

**Main declarations**

- `streamDesignMatrix`, `streamResponseVec`, `streamOlsEstimate`, `designSecondMomentMatrix`, `olsScoreCovMatrix` (`_def`, `_apply`, `_isSymm`, `_posSemidef`).
- `ae_tendsto_inv_mul_gramMatrix_streamDesignMatrix`, `ae_tendsto_inv_smul_gramMatrix_streamDesignMatrix`, `tendsto_measureReal_inv_mul_gramMatrix_streamDesignMatrix_sub`, `ae_eventually_posDef_gramMatrix_streamDesignMatrix`, `ae_eventually_isMinOn_olsObjective_iff_eq_streamOlsEstimate`, `tendsto_measureReal_not_posDef_gramMatrix_streamDesignMatrix`, `ae_tendsto_inv_gramMatrix_streamDesignMatrix`, `ae_tendsto_inv_gramMatrix_streamDesignMatrix_apply`, `tendsto_measureReal_inv_gramMatrix_streamDesignMatrix_sub`.
- `ae_tendsto_streamOlsEstimate`, `tendsto_measureReal_streamOlsEstimate_sub`, `posSemidef_sandwich_olsScoreCovMatrix`, `tendstoInDistribution_sqrt_streamOlsEstimate_sub`, `olsScoreCovMatrix_add_noise_eq_smul`, `sandwich_olsScoreCovMatrix_add_noise_eq_smul`, `pos_smul_inv_designSecondMomentMatrix_diag`, `tendstoInDistribution_sqrt_streamOlsEstimate_sub_homoscedastic`.
- `ae_tendsto_abs_streamOlsEstimate_rpow_neg`, `tendsto_measureReal_abs_streamOlsEstimate_rpow_neg`, `tendsto_measureReal_streamOlsEstimate_eq_zero_of_ne_zero`, `tendstoInDistribution_sqrt_mul_streamOlsEstimate_sub`, `tendstoInDistribution_sqrt_mul_streamOlsEstimate_of_eq_zero`, `tendsto_measureReal_streamOlsEstimate_eq_zero`, `tendsto_measureReal_mul_abs_streamOlsEstimate_rpow_neg_le`.
- `exists_gaussian_asymptoticOls_adaptive_weights_witness`, `exists_collinear_design_not_posDef_inconsistent_streamOlsEstimate`.

**Literature-linked results**

- *theorem, close match* — Strong consistency and √n-asymptotic multivariate normality of streaming OLS estimators with sandwich covariance Q⁻¹ Ω Q⁻¹ and homoscedastic specialization σ² Q⁻¹. (4 declarations; White 1980; Eicker 1967; van der Vaart 1998)

**Sources**: [White 1980](https://doi.org/10.2307/1912934), *A Heteroskedasticity-Consistent Covariance Matrix Estimator and a Direct Test for Heteroskedasticity*; [Eicker 1967](https://openalex.org/W1895111254), *Limit Theorems for Regressions with Unequal and Dependent Errors*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*


### Complex Multivariate Ordinary Least Squares and Orthogonal Projections

`PaperLib.Statistics.LinearModel.ComplexOLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/ComplexOLS.lean) · 45 public theorems · 6 definitions · 748 lines

Flags: 1 formalization caveat

Finite-dimensional multivariate ordinary least squares (OLS) and orthogonal subspace projections for a complex design matrix `A : Matrix ι κ ℂ` and response vector `y : ι → ℂ` over arbitrary finite observation and predictor index types `[Fintype ι]` and `[Fintype κ]`. Using Mathlib's nonsingular matrix inverse (`(complexGramMatrix A)⁻¹`), the complex least-squares estimator `(Aᴴ * A)⁻¹ *ᵥ (Aᴴ *ᵥ y)` and orthogonal complement projector `1 - A * (Aᴴ * A)⁻¹ * Aᴴ` remain everywhere defined, while positive definiteness and determinant invertibility of `complexGramMatrix A = Aᴴ * A` characterize full column rank (`Function.Injective A.mulVec`).

**Main declarations**

- `ProbabilityTheory.complexGramMatrix`, `ProbabilityTheory.complexOlsObjective`, `ProbabilityTheory.complexOlsEstimate`, `ProbabilityTheory.complexOlsResidual`, `ProbabilityTheory.complexProjMatrix`, `ProbabilityTheory.complexOrthProjMatrix`: Hermitian Gram matrix $A^{\mathsf{H}} A$, squared Euclidean residual objective $\sum_{i \in \iota} \lVert y_i - (A \gamma)_i \rVert^2$, closed-form complex OLS estimator, residual vector, column-space projector $P_A$, and orthogonal complement projector $\Pi_A^\perp = I - P_A$.
- `ProbabilityTheory.re_dotProduct_complexGramMatrix_mulVec`, `ProbabilityTheory.complexGramMatrix_posSemidef`, `ProbabilityTheory.complexGramMatrix_mulVec_eq_zero_iff`, `ProbabilityTheory.isUnit_det_complexGramMatrix_iff_injective`, `ProbabilityTheory.posDef_complexGramMatrix_iff_injective`: Gram quadratic-form identity, positive semidefiniteness, kernel coincidence $\ker(A^{\mathsf{H}} A) = \ker A$, and equivalence between Gram determinant invertibility / positive definiteness and injectivity of `A.mulVec`.
- `ProbabilityTheory.complexOlsObjective_eq_add_of_normalEq`, `ProbabilityTheory.isMinOn_complexOlsObjective_iff_normalEq`, `ProbabilityTheory.complexGramMatrix_mulVec_complexOlsEstimate`, `ProbabilityTheory.conjTranspose_mulVec_complexOlsResidual`, `ProbabilityTheory.complexOlsObjective_complexOlsEstimate_le`, `ProbabilityTheory.isMinOn_complexOlsObjective_iff_eq_complexOlsEstimate`: quadratic excess decomposition, variational equivalence with the complex normal equations $A^{\mathsf{H}} (y - A \gamma) = 0$, residual orthogonality, and strict minimizer uniqueness.
- `ProbabilityTheory.complexProjMatrix_isHermitian`, `ProbabilityTheory.complexProjMatrix_mul_self`, `ProbabilityTheory.complexOrthProjMatrix_isHermitian`, `ProbabilityTheory.complexOrthProjMatrix_mul_self`, `ProbabilityTheory.complexOrthProjMatrix_mul_eq_zero`, `ProbabilityTheory.complexOlsObjective_complexOlsEstimate_eq_re_dotProduct`, `ProbabilityTheory.complexOlsObjective_complexOlsEstimate_eq_sum_norm_sq`, `ProbabilityTheory.complexOrthProjMatrix_eq_of_range_eq`, `ProbabilityTheory.complexOlsObjective_le_of_range_le`: Hermitian idempotence of $P_A$ and $\Pi_A^\perp$, quadratic-form minimum residual representation $y^{\mathsf{H}} \Pi_A^\perp y = \lVert \Pi_A^\perp y \rVert^2$, range invariance, and monotone residual decrease under column-space inclusion.
- `ProbabilityTheory.complexOlsEstimate_of_orth_cols`, `ProbabilityTheory.complexOlsObjective_of_orth_cols`: closed-form decoupling when the columns of `A` are mutually orthogonal with equal squared norm ($A^{\mathsf{H}} A = c I$).
- `ProbabilityTheory.complexOls_fin_three_two_full_rank_witness`, `ProbabilityTheory.complexOls_fin_two_rank_deficient_nonunique`: concrete full-rank and rank-deficient witnesses.

**Literature-linked results**

- *theorem, close match* — Complex linear least-squares estimation over ℂ, Hermitian Gram positive-definiteness, conjugate-transpose normal equations, and Hermitian idempotent column-space projections. (3 declarations; Schreier & Scharf 2010; Golub & Van Loan 2012)

**Sources**: [Schreier & Scharf 2010](https://doi.org/10.1017/cbo9780511815911), *Statistical Signal Processing of Complex-Valued Data*; [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Uncentered Correlation, OLS Projection Determination, and Confounding Intervals

`PaperLib.Statistics.LinearModel.ConfoundingInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/ConfoundingInterval.lean) · 41 public theorems · 11 definitions · 808 lines

Flags: 2 formalization caveats

This module develops finite-sample sensitivity analysis and regression confounding-interval theory on arbitrary finite observation and covariate index types `[Fintype ι]` and `[Fintype κ]`, implementing the projection representation and constant-time box optimization of Knaeble, Osting, and Abramson (*Regression Analysis of Unmeasured Confounding*, Epidemiologic Methods, 2020) in `ProbabilityTheory`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ProbabilityTheory.uncenteredCorr`: uncentered cosine correlation between vectors in `ι → ℝ`.
- `ProbabilityTheory.olsProjR2`, `ProbabilityTheory.olsProjCorr`: OLS uncentered projection coefficient of determination $R^2_{X, y}$ and fitted-projection correlation $\hat{\rho}_{u,v}(X)$.
- `ProbabilityTheory.confoundingUpperEnvelope`, `ProbabilityTheory.confoundingLowerEnvelope`, `ProbabilityTheory.confoundingCritPointUpper`, `ProbabilityTheory.confoundingCritPointLower`, `ProbabilityTheory.confoundingUpperFactor`, `ProbabilityTheory.confoundingLowerFactor`: one-dimensional rational envelopes, clamped interior critical points, and constant-time upper and lower box optimization factors.
- `ProbabilityTheory.confoundingLowerBound`, `ProbabilityTheory.confoundingUpperBound`: subset-model regression confounding interval endpoints.

**Main results**

- `ProbabilityTheory.abs_uncenteredCorr_le_one`, `ProbabilityTheory.empiricalCorrelation_eq_uncenteredCorr_of_sum_eq_zero`: Cauchy--Schwarz unit bound and coincidence with `empiricalCorrelation` on zero-sum vectors.
- `ProbabilityTheory.olsProjR2_nonneg`, `ProbabilityTheory.olsProjR2_le_one`, `ProbabilityTheory.olsProjR2_lt_one_of_isUnit_det`, `ProbabilityTheory.olsProjR2_fromCols_eq_add`, `ProbabilityTheory.olsProjR2_submatrix_mono`, `ProbabilityTheory.olsProjR2_submatrix_le`, `ProbabilityTheory.abs_olsProjCorr_le_one`: unit bounds, block additive decomposition, column-subset monotonicity, and projection correlation bound.
- `ProbabilityTheory.multipleOlsEstimate_fromCols_singleCol_eq_sensitivity`: Knaeble--Osting-- Abramson Proposition 1.1 sensitivity representation of the single-regressor OLS slope.
- `ProbabilityTheory.confoundingLowerFactor_le_and_le_confoundingUpperFactor`, `ProbabilityTheory.exists_mem_box_eq_confoundingUpperFactor`, `ProbabilityTheory.exists_mem_box_eq_confoundingLowerFactor`: Proposition 2.2 constant-time box extrema and sharpness on $[0, \overline{R}_x] \times [0, \overline{R}_y] \times [-1, 1]$.
- `ProbabilityTheory.confoundingLowerBound_le_multipleOlsEstimate`, `ProbabilityTheory.multipleOlsEstimate_le_confoundingUpperBound`: universal confounding interval bounds across all control column subsets `S : Finset κ`.

**Literature-linked results**

- *theorem, exact match* — Knaeble–Osting–Abramson projection sensitivity representation and exact constant-time box-constrained confounding intervals for unmeasured confounders. (4 declarations; Knaeble, Osting & Abramson 2020)

**Sources**: [Knaeble, Osting & Abramson 2020](https://doi.org/10.1515/em-2019-0028), *Regression analysis of unmeasured confounding*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*; [Angrist & Pischke 2009](https://doi.org/10.1515/9781400829828), *Mostly Harmless Econometrics*


### Consistency of Multivariate and Clustered Ordinary Least Squares Estimators

`PaperLib.Statistics.LinearModel.Consistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/Consistency.lean) · 26 public theorems · 9 definitions · 968 lines

Asymptotic consistency (almost surely and in probability) of pooled and cluster-sampled ordinary least squares (OLS) estimators as the number of clusters $N \to \infty$, together with the stacked-design algebraic equivalence and consistency of identifiable linear functionals under rank-deficient linear reparameterizations.

**Main declarations**

- `ProbabilityTheory.sampleGramMatrix`, `ProbabilityTheory.sampleMomentVec`, `ProbabilityTheory.pooledOlsEstimate`: cluster-averaged empirical Gram matrix $N^{-1} \sum_{s=0}^{N-1} X_s^{\mathsf{T}} X_s$, empirical cross-moment vector $N^{-1} \sum_{s=0}^{N-1} X_s^{\mathsf{T}} y_s$, and pooled OLS estimator, with `_def`, `_apply`, `sampleGramMatrix_isSymm`, and `sampleGramMatrix_posSemidef` APIs.
- `ProbabilityTheory.stackedDesignMatrix`, `ProbabilityTheory.stackedResponseVec`, `ProbabilityTheory.gramMatrix_stackedDesignMatrix`, `ProbabilityTheory.transpose_mulVec_stackedDesignMatrix`, `ProbabilityTheory.multipleOlsEstimate_stackedDesignMatrix_eq_pooledOlsEstimate`: stacked-design bridge identifying `multipleOlsEstimate` on the stacked `(Fin N × ι) × κ` design with `pooledOlsEstimate` for all `0 < N`.
- `ProbabilityTheory.tendsto_matrix_inv_of_isUnit`, `ProbabilityTheory.pooledOlsEstimate_eq_add_error`, `ProbabilityTheory.tendsto_pooledOlsEstimate_of_tendsto`: entrywise continuity of matrix inversion at invertible limits, finite-sample linear-noise error decomposition, and deterministic OLS consistency.
- `ProbabilityTheory.aestronglyMeasurable_pooledOlsEstimate`, `ProbabilityTheory.tendsto_ae_pooledOlsEstimate`, `ProbabilityTheory.tendstoInMeasure_pooledOlsEstimate_of_aestronglyMeasurable`, `ProbabilityTheory.tendstoInMeasure_pooledOlsEstimate`: Etemadi strong-law almost-sure and in-probability consistency of `pooledOlsEstimate` under pairwise independent identically distributed cluster second moments with nonsingular limit and orthogonal disturbances.
- `ProbabilityTheory.mulVec_eq_multipleOlsEstimate_of_mul_rightInv`, `ProbabilityTheory.tendsto_ae_linear_functional_of_reparam`, `ProbabilityTheory.tendstoInMeasure_linear_functional_of_reparam`: almost-sure and in-probability consistency of every identifiable linear functional $(R^{\mathsf{T}} w) \cdot \hat{\theta}$ for arbitrary normal-equation solutions under a surjective linear reparameterization $X = Z R$.
- `ProbabilityTheory.pooledOls_bernoulli_consistency_witness`: concrete `[Nontrivial]` infinite product Bernoulli cluster witness with diagonal positive-definite population Gram matrix.

**Literature-linked results**

- *theorem, close match* — Almost-sure and in-probability consistency of pooled and cluster-sampled OLS estimators, stacked-design equivalence, and consistency of identifiable linear functionals under rank-deficient reparameterizations. (4 declarations; van der Vaart 1998; Angrist & Pischke 2009)

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Angrist & Pischke 2009](https://doi.org/10.1515/9781400829828), *Mostly Harmless Econometrics*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*


### Effective Degrees of Freedom, Stein Divergence, and Linear Model Information Criteria

`PaperLib.Statistics.LinearModel.DegreesOfFreedom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/DegreesOfFreedom.lean) · 39 public theorems · 5 definitions · 1,016 lines

Universe-polymorphic foundations of Efron's covariance-based effective degrees of freedom, Stein's unbiased divergence formula under isotropic multivariate Gaussian noise $\mathcal{N}(\mu, \sigma^2 I)$, ordinary least-squares (OLS) fitted degrees of freedom, and Gaussian linear model Akaike and Bayesian information criteria ($\mathrm{AIC}$ and $\mathrm{BIC}$) over arbitrary finite observation and predictor index types `[Fintype ι]` and `[Fintype κ]`.

**Main declarations**

- `ProbabilityTheory.steinDivergence`, `ProbabilityTheory.measurable_steinDivergence`, `ProbabilityTheory.steinDivergence_const`, `ProbabilityTheory.steinDivergence_add`, `ProbabilityTheory.steinDivergence_smul`, `ProbabilityTheory.steinDivergence_toEuclideanLin`, `ProbabilityTheory.steinDivergence_toEuclideanLin_add_const`: Euclidean divergence $\sum_{i \in \iota} Dg(y)(e_i)_i$, Borel measurability, linearity, and matrix-trace evaluation.
- `ProbabilityTheory.effectiveDegreesOfFreedom`, `ProbabilityTheory.effectiveDegreesOfFreedom_congr_ae`, `ProbabilityTheory.effectiveDegreesOfFreedom_const`, `ProbabilityTheory.effectiveDegreesOfFreedom_eq_sum_integral_sub_mul_of_memLp`, `ProbabilityTheory.effectiveDegreesOfFreedom_eq_sum_integral_sub_mul`, `ProbabilityTheory.effectiveDegreesOfFreedom_eq_integral_inner`: Efron's covariance formula and centered inner-product representations.
- `ProbabilityTheory.multivariateGaussian_sq_smul_one_eq_map_pi`, `ProbabilityTheory.ae_differentiableAt_of_locallyLipschitz`, `ProbabilityTheory.ae_differentiableAt_of_locallyLipschitz_multivariateGaussian`, `ProbabilityTheory.integral_sub_mul_eq_mul_integral_deriv_gaussianReal_of_locallyLipschitz`: product factorization, Rademacher regularity, and one-dimensional locally Lipschitz Gaussian integration by parts.
- `ProbabilityTheory.effectiveDegreesOfFreedom_eq_integral_steinDivergence_of_differentiable`, `ProbabilityTheory.effectiveDegreesOfFreedom_eq_integral_steinDivergence`, `ProbabilityTheory.effectiveDegreesOfFreedom_eq_integral_steinDivergence_of_lipschitzWith`, `ProbabilityTheory.effectiveDegreesOfFreedom_eq_integral_of_ae_locallyLipschitz`: Stein's unbiased divergence formula.
- `ProbabilityTheory.olsFittedEuclid`, `ProbabilityTheory.olsFittedEuclid_eq_toEuclideanLin`, `ProbabilityTheory.steinDivergence_olsFittedEuclid`, `ProbabilityTheory.effectiveDegreesOfFreedom_olsFittedEuclid`: Euclidean OLS fitted-response map and exact evaluation $\mathrm{df}(X \hat{\beta}) = |\kappa|$ under full column rank.
- `ProbabilityTheory.gaussianLinearAIC`, `ProbabilityTheory.gaussianLinearBIC`, `ProbabilityTheory.gaussianLinearBIC_sub_gaussianLinearAIC`, `ProbabilityTheory.gaussianLinearAIC_le_gaussianLinearBIC`, `ProbabilityTheory.gaussianLinearBIC_le_gaussianLinearAIC`: Gaussian linear model $\mathrm{AIC}$ and $\mathrm{BIC}$ objectives and sample-size comparison inequalities around $e^2$.
- `ProbabilityTheory.degreesOfFreedom_fin_three_two_ols_witness`, `ProbabilityTheory.gaussianLinearAIC_le_BIC_fin_eight_witness`: concrete full-rank `Fin 3 × Fin 2` and `Fin 8` witnesses.

**Literature-linked results**

- *theorem, exact match* — Covariance-penalty effective degrees of freedom df(μ̂) = ∑ Cov(Y_i, μ̂_i)/σ², Stein's unbiased divergence identity E[div μ̂(Y)] under local Lipschitz continuity, and exact rank p for full-rank OLS. (3 declarations; Stein 1981; Efron 2004; Zou, Hastie & Tibshirani 2007)
- *theorem, exact match* — Gaussian linear-model Akaike Information Criterion (AIC) and Schwarz Bayesian Information Criterion (BIC) and their log n ≥ 2 penalty ordering. (2 declarations; Akaike 1974; Schwarz 1978)

**Sources**: [Stein 1981](https://doi.org/10.1214/aos/1176345632), *Estimation of the Mean of a Multivariate Normal Distribution*; [Efron 2004](https://doi.org/10.1198/016214504000000692), *The Estimation of Prediction Error: Covariance Penalties and Cross-Validation*; [Zou, Hastie & Tibshirani 2007](https://doi.org/10.1214/009053607000000127), *On the “degrees of freedom” of the lasso*; [Akaike 1974](https://doi.org/10.1109/tac.1974.1100705), *A new look at the statistical model identification*; [Schwarz 1978](https://doi.org/10.1214/aos/1176344136), *Estimating the Dimension of a Model*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*


### Eicker–Huber–White Heteroskedasticity-Robust Covariance, Linear Invariance, Block Decoupling,

`PaperLib.Statistics.LinearModel.EickerHuberWhite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/EickerHuberWhite.lean) · 53 public theorems · 5 definitions · 891 lines

and Frisch–Waugh–Lovell Identities

**Main declarations**

- `ProbabilityTheory.ehwMeatMatrix`, `ProbabilityTheory.ehwCovMatrix`, `ProbabilityTheory.ehwVar`, `ProbabilityTheory.ehwStdError`: the HC0 meat matrix $X^{\mathsf{T}} \mathrm{diag}(\hat{e}_i^2) X$, sandwich covariance $(X^{\mathsf{T}} X)^{-1} (X^{\mathsf{T}} \mathrm{diag}(\hat{e}_i^2) X) (X^{\mathsf{T}} X)^{-1}$, coordinate variance, and coordinate standard error, with `_def` and `@[simp]` `_apply` APIs.
- `ProbabilityTheory.ehwMeatMatrix_isSymm`, `ProbabilityTheory.ehwMeatMatrix_transpose`, `ProbabilityTheory.ehwMeatMatrix_apply_sum`, `ProbabilityTheory.dotProduct_ehwMeatMatrix_mulVec`, `ProbabilityTheory.ehwMeatMatrix_posSemidef`, `ProbabilityTheory.ehwCovMatrix_isSymm`, `ProbabilityTheory.ehwCovMatrix_transpose`, `ProbabilityTheory.ehwCovMatrix_posSemidef`, `ProbabilityTheory.ehwVar_nonneg`, `ProbabilityTheory.ehwStdError_nonneg`, `ProbabilityTheory.ehwStdError_sq`: unconditional symmetry, quadratic-form identity, positive semidefiniteness, variance nonnegativity, and standard-error square identity.
- `ProbabilityTheory.gramMatrix_mul_right`, `ProbabilityTheory.isUnit_det_gramMatrix_mul_right`, `ProbabilityTheory.multipleOlsEstimate_eq_mulVec_mul_right`, `ProbabilityTheory.mulVec_multipleOlsEstimate_mul_right`, `ProbabilityTheory.multipleOlsResidual_mul_right`, `ProbabilityTheory.ehwMeatMatrix_mul_right`, `ProbabilityTheory.ehwCovMatrix_eq_mul_mul_transpose_mul_right`, `ProbabilityTheory.multipleOlsEstimate_mul_right_coord_eq`, `ProbabilityTheory.ehwVar_mul_right_coord_eq`, `ProbabilityTheory.ehwStdError_mul_right_coord_eq`: full invertible column-transformation equivariance and coordinatewise invariance when row `j` of `Γ` is `Pi.single j 1`.
- `ProbabilityTheory.gramMatrix_eq_fromBlocks_of_rowDisjoint`, `ProbabilityTheory.isUnit_det_gramMatrix_of_rowDisjoint`, `ProbabilityTheory.multipleOlsEstimate_inl_of_rowDisjoint`, `ProbabilityTheory.multipleOlsEstimate_inr_of_rowDisjoint`, `ProbabilityTheory.ehwMeatMatrix_eq_fromBlocks_of_rowDisjoint`, `ProbabilityTheory.ehwCovMatrix_eq_fromBlocks_of_rowDisjoint`, `ProbabilityTheory.dotProduct_ehwCovMatrix_sumElim_of_rowDisjoint`, `ProbabilityTheory.gramMatrix_eq_subtype_of_zero_outside`, `ProbabilityTheory.multipleOlsEstimate_eq_subtype_of_zero_outside`, `ProbabilityTheory.ehwMeatMatrix_eq_subtype_of_zero_outside`, `ProbabilityTheory.ehwCovMatrix_eq_subtype_of_zero_outside`: two-stratum row-disjoint block decoupling and sub-population restriction.
- `ProbabilityTheory.fwlResidualize`, `ProbabilityTheory.transpose_mulVec_multipleOlsResidual_inl`, `ProbabilityTheory.transpose_mulVec_multipleOlsResidual_inr`, `ProbabilityTheory.transpose_mul_fwlResidualize`, `ProbabilityTheory.isUnit_det_gramMatrix_inl_of_isUnit_det_gramMatrix`, `ProbabilityTheory.isUnit_det_gramMatrix_fwlResidualize`, `ProbabilityTheory.gramMatrix_fwlResidualize_mulVec_inr_eq_residual`, `ProbabilityTheory.gramMatrix_fwlResidualize_mulVec_inr`, `ProbabilityTheory.multipleOlsEstimate_inr_eq_fwlResidualize`, `ProbabilityTheory.multipleOlsEstimate_inr_eq_fwlResidualize_residual`, `ProbabilityTheory.multipleOlsResidual_eq_fwlResidualize`: two-block Frisch–Waugh–Lovell partial-regression normal equations, coefficient equality, and residual equality.
- `ProbabilityTheory.ehw_fin_four_two_equivariance_witness`: concrete heteroskedastic `Fin 4 × Fin 2` witness verifying OLS and EHW equivariance under a non-diagonal invertible `Γ`.

**Literature-linked results**

- *theorem, exact match* — Finite-sample Eicker–Huber–White HC0 heteroskedasticity-robust sandwich covariance estimator, positive-semidefiniteness, nonsingular reparameterization equivariance, and block-diagonal separation. (3 declarations; Eicker 1967; Huber 1967; White 1980)
- *theorem, exact match* — Frisch–Waugh–Lovell invariance of OLS residuals and Eicker–Huber–White HC0 robust standard errors under covariate residualization. (3 declarations; Ding 2020)

**Sources**: [Eicker 1967](https://openalex.org/W1895111254), *Limit Theorems for Regressions with Unequal and Dependent Errors*; [Huber 1967](https://openalex.org/W2099756352), *The behavior of maximum likelihood estimates under nonstandard conditions*; [White 1980](https://doi.org/10.2307/1912934), *A Heteroskedasticity-Consistent Covariance Matrix Estimator and a Direct Test for Heteroskedasticity*; [Ding 2020](https://doi.org/10.1016/j.spl.2020.108945), *The Frisch–Waugh–Lovell theorem for standard errors*; [Angrist & Pischke 2009](https://doi.org/10.1515/9781400829828), *Mostly Harmless Econometrics*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*


### Elliptical Gaussian Spherical-Cap Bounds and Subspace $\Psi$-Tail Inequalities

`PaperLib.Statistics.LinearModel.EllipticalAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/EllipticalAngle.lean) · 7 public theorems · 1 definitions · 914 lines

Sharp $2 / \pi$ spherical-cap upper tail bounds for isotropic standard Gaussian vectors, density-comparison spherical-cap upper bounds for anisotropic (elliptical) centered Gaussian vectors with covariance satisfying $c I \le S \le I$ (both in ambient Euclidean space and on arbitrary linear subspaces), and a Chernoff $\Psi$-tail inequality for the squared Euclidean norm of subspace projections of centered Gaussian vectors with covariance $D \le I$.

**Main declarations**

- `ProbabilityTheory.HasLaw.measureReal_cosSqAngle_ge_le_two_div_pi`, `ProbabilityTheory.HasLaw.measureReal_cosSqAngle_starProjection_ge_le_two_div_pi`: sharp $(2 / \pi)(\arccos \gamma)^{d - 1}$ spherical-cap upper tail bounds for isotropic standard Gaussian vectors in ambient space and on orthogonal complements of dimension at least $2$.
- `ProbabilityTheory.HasLaw.measureReal_cosSqAngle_ge_le_of_le_posSemidef`, `ProbabilityTheory.HasLaw.measureReal_cosSqAngle_starProjection_ge_le_of_le`: elliptical Gaussian spherical-cap upper tail bounds under Loewner sandwiching $c I \le S \le I$ and under subspace coercivity $c \|v\|^2 \le \langle v, D v \rangle$ with $0 \le D \le I$.
- `ProbabilityTheory.HasLaw.measureReal_norm_sq_starProjection_ge_psi_of_le_one`: quadratic subspace projection Chernoff $\Psi$-tail bound $\mathbb{P}(\|P_K Z\|^2 \ge d x) \le \exp(-(d / 2)(x - 1 - \log x))$ for $Z \sim \mathcal{N}(0, D)$ with $0 \le D \le I$, $d = \dim K$, and $x \ge 1$.
- `ProbabilityTheory.measureReal_cosSqAngle_ge_fin_two_eq_two_div_pi`, `ProbabilityTheory.ellipticalAngle_fin_three_witness`: planar $d = 2$ exact sharpness witness for the $2 / \pi$ prefactor and concrete `EuclideanSpace ℝ (Fin 3)` non-vacuity witness exercising the $c = 1 / 2$ elliptical bound, $c = 1$ isotropic recovery, subspace projection cap bound, and $\Psi$-tail bound.

**Literature-linked results**

- *theorem, close match* — Sharp (2/π)(arccos γ)^{d-1} spherical-cap upper tail bounds for isotropic and Loewner-sandwiched elliptical Gaussian vectors and Chernoff Ψ-tail bounds for subspace projections. (5 declarations; Pananjady, Wainwright & Courtade 2017; Laurent & Massart 2000)

**Sources**: [Pananjady, Wainwright & Courtade 2017](https://doi.org/10.1109/tit.2017.2776217), *Linear Regression With Shuffled Data: Statistical and Computational Limits of Permutation Recovery*; [Laurent & Massart 2000](https://doi.org/10.1214/aos/1015957395), *Adaptive estimation of a quadratic functional by model selection*; [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Fixed-Intercept Ordinary Least Squares, Residual Deviation, and Two-Regressor Specialization

`PaperLib.Statistics.LinearModel.FixedInterceptOLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/FixedInterceptOLS.lean) · 68 public theorems · 10 definitions · 738 lines

Finite-sample OLS for $y_i \approx a_i + (X \beta)_i$ with known offset $a : \iota \to \mathbb{R}$ and design matrix $X \in \mathbb{R}^{\iota \times \kappa}$ over `[Fintype ι]`, `[Fintype κ]`. Subtracting $a$ reduces fixed-intercept OLS to multivariate OLS on $y - a$; without a free intercept column, residuals need not sum to zero, so `sampleStdDev r ≤ sampleRMSE Finset.univ r` with equality iff `sampleMean r = 0`.

**Main declarations**

- `fixedInterceptOlsObjective`, `fixedInterceptOlsMSE`, `fixedInterceptOlsNormalRhs`, `fixedInterceptOlsEstimate`, `fixedInterceptOlsResidual`, and Euclidean / metric bridges.
- `sampleVariance_add_sq_sampleMean_eq_sampleRMSE_sq`, `sampleStdDev_le_sampleRMSE`, `sampleStdDev_eq_sampleRMSE_of_sampleMean_eq_zero`, and residual deviation bounds.
- `isMinOn_fixedInterceptOlsObjective_iff_normalEq`, `isMinOn_fixedInterceptOlsObjective_iff_eq_estimate`, `fixedInterceptOlsObjective_eq_min_add`, `fixedInterceptOlsEstimate_exact_recovery_of_orth`, `fixedInterceptOlsEstimate_exact_recovery`.
- `fixedInterceptOlsTwoObjective`, `fixedInterceptOlsTwoMSE`, `fixedInterceptOlsTwoEstimate₁`, `fixedInterceptOlsTwoEstimate₂`, `fixedInterceptOlsTwoFixedSecondEstimate`, partial derivatives, Cramer's rule, fixed-second optimality, and strict SSE/MSE reduction over `β₂ = 0`.
- `fixedInterceptOls_fin_three_witness`, `fixedInterceptOlsResidual_fin_two_nonzero_mean_witness`.

**Literature-linked results**

- *theorem, close match* — Ordinary least squares with known offset/fixed intercept via response subtraction y - a, non-zero-mean residual standard-deviation versus RMSE inequality, normal equations, and two-regressor Cramer formulas. (5 declarations; Seber & Lee 2003; Rao 1973)

**Sources**: [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*


### Online Forward Linear Regression, Discounted Forward Regret, and Matrix Sensitivity

`PaperLib.Statistics.LinearModel.ForwardRegression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/ForwardRegression.lean) · 49 public theorems · 11 definitions · 1,249 lines

Paper-independent theory of the Azoury–Warmuth (2001) $a$-forward online linear regression algorithm, its exponentially discounted variant, determinant growth bounds, and positive-definite matrix inverse sensitivity over `EuclideanSpace ℝ ι`:

1. **Definitions**: `forwardSqLoss`, `forwardPrecision`, `forwardCrossVector`, `forwardEstimator`, and discounted counterparts `discountedForwardPrecision`, `discountedForwardCrossVector`, `discountedForwardEstimator`.
2. **Determinant bounds & sensitivity**: `one_sub_le_neg_log`, `det_smul_one_add_ge_pow`, `abs_det_le_factorial_mul_pow`, `det_smul_one_add_le_factorial_mul_pow`, `posDef_inv_mulVec_norm_le`, `posDef_inv_mulVec_sub_le`, and `posDef_inv_mulVec_sub_le_of_entry_le`.
3. **Regret bounds**: `discountedForward_regret_le_det_ratio`, `discountedForward_regret_le_log_det`, `forward_algorithm_regret_le_det_ratio`, `forward_algorithm_regret_le_log_det`, and `forward_algorithm_regret_le_of_norm_le`.
4. **Non-vacuity & sharpness witnesses**: `exists_forward_algorithm_nontrivial_witness`, `exists_not_posDef_forwardPrecision_zero_reg`, and `exists_discountedForward_nontrivial_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`forwardSqLoss`, `forwardCrossVector`, `discountedForwardCrossVector`, `forwardPrecision`, `discountedForwardPrecision`, `forwardEstimator`, `discountedForwardEstimator`, `one_sub_le_neg_log`, `det_smul_one_add_ge_pow`, `abs_det_le_factorial_mul_pow`, `det_smul_one_add_le_factorial_mul_pow`, `posDef_inv_mulVec_norm_le`, `posDef_inv_mulVec_sub_le`, `posDef_inv_mulVec_sub_le_of_entry_le`, `forwardPrecision_isSymm`, `discountedForwardPrecision_isSymm`, `forwardPrecision_posDef`, `discountedForwardPrecision_posDef`, `det_forwardPrecision_pos`, `det_forwardPrecision_succ`, `det_discountedForwardPrecision_pos`, `pow_card_le_det_discountedForwardPrecision`, `pow_card_mul_det_discountedForwardPrecision_le_succ`, `det_discountedForwardPrecision_le_of_coord_le`, `discountedForward_regret_le_det_ratio`, `discountedForward_regret_le_log_det`, `forward_algorithm_regret_le_det_ratio`, `forward_algorithm_regret_le_log_det`, `forward_algorithm_regret_le_of_norm_le`, `exists_forward_algorithm_nontrivial_witness`, `exists_not_posDef_forwardPrecision_zero_reg`, `exists_discountedForward_nontrivial_witness`

**Literature-linked results**

- *theorem, exact match* — Azoury–Warmuth–Vovk online forward (anticipating ridge) linear regression estimator and discounted variant, rank-one determinant identities, and logarithmic O(d log T) cumulative squared-loss regret bounds. (5 declarations; Azoury & Warmuth 2001; Vovk 2001)

**Sources**: [Azoury & Warmuth 2001](https://doi.org/10.1023/a:1010896012157), *Relative Loss Bounds for On-Line Density Estimation with the Exponential Family of Distributions*; [Vovk 2001](https://doi.org/10.1111/j.1751-5823.2001.tb00457.x), *Competitive On‐line Statistics*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*


### Partitioned Ordinary Least Squares and the Frisch--Waugh--Lovell Theorem

`PaperLib.Statistics.LinearModel.FrischWaughLovell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/FrischWaughLovell.lean) · 38 public theorems · 2 definitions · 772 lines

Flags: 1 formalization caveat

Finite-dimensional partitioned ordinary least squares (OLS), orthogonal projection and residual-maker matrices, nested residual sum-of-squares dominance, Schur-complement inverse-Gram blocks, and partial-orthogonality subvector invariance over arbitrary finite index types `[Fintype ι]`, `[Fintype κ₀]`, `[Fintype κ₁]`, and `[Fintype κ_star]`, extending `PaperLib.Statistics.LinearModel.MultipleOLS` in `ProbabilityTheory`.

**Main declarations**

- `ProbabilityTheory.olsHatMatrix`, `ProbabilityTheory.residualMaker`, `ProbabilityTheory.olsHatMatrix_mulVec`, `ProbabilityTheory.residualMaker_mulVec`, `ProbabilityTheory.gramMatrix_residualMaker_mul`: totalized OLS projection and residual-maker matrices, symmetry, fitted/residual vector identities, and full-rank projection calculus.
- `ProbabilityTheory.olsObjective_fromCols_multipleOlsEstimate_le`, `ProbabilityTheory.sum_sq_multipleOlsResidual_fromCols_le`, `ProbabilityTheory.isUnit_det_gramMatrix_fromCols_left`, `ProbabilityTheory.isUnit_det_gramMatrix_fromCols_right`, `ProbabilityTheory.isUnit_det_gramMatrix_fromCols_residualMaker_iff`: nested RSS dominance and partitioned full-column-rank equivalence.
- `ProbabilityTheory.multipleOlsEstimate_fromCols_inl_residualMaker`, `ProbabilityTheory.multipleOlsEstimate_fromCols_inr_residualMaker`, `ProbabilityTheory.multipleOlsEstimate_fromCols_inl_eq_inv_transpose_mul`, `ProbabilityTheory.multipleOlsEstimate_residualMaker_mul_mulVec`, `ProbabilityTheory.multipleOlsResidual_fromCols_residualMaker`, `ProbabilityTheory.olsHatMatrix_fromCols`, `ProbabilityTheory.residualMaker_fromCols`, `ProbabilityTheory.gramMatrix_inv_fromCols_toBlocks₁₁`, `ProbabilityTheory.gramMatrix_inv_fromCols_toBlocks₂₂`: Frisch--Waugh--Lovell estimator, residual, orthogonal-projection, and Schur-complement inverse-Gram block identities.
- `ProbabilityTheory.multipleOlsEstimate_fromCols_orthog_inl`, `ProbabilityTheory.gramMatrix_inv_fromCols_orthog_toBlocks₁₁`, `ProbabilityTheory.residualMaker_fromCols_mul_eq_of_partialOrthog`, `ProbabilityTheory.multipleOlsEstimate_fromCols_partialOrthog_inl`, `ProbabilityTheory.gramMatrix_inv_fromCols_partialOrthog_toBlocks₁₁`, `ProbabilityTheory.frischWaughLovell_fin_four_witness`, `ProbabilityTheory.frischWaughLovell_fin_three_non_orthog_shift`: orthogonal and partial orthogonality ($X_{\star}^{\mathsf{T}} M(X_0) X_1 = 0$) invariance and concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — The Frisch–Waugh–Lovell theorem for column-partitioned design matrices [X₁ | X₂]: subvector OLS estimates and full-model residuals coincide with OLS after projecting out complementary regressors via M₁ = I - H(X₁). (5 declarations; Frisch & Waugh 1933; Lovell 1963)

**Sources**: [Frisch & Waugh 1933](https://doi.org/10.2307/1907330), *Partial Time Regressions as Compared with Individual Trends*; [Lovell 1963](https://doi.org/10.1080/01621459.1963.10480682), *Seasonal Adjustment of Economic Time Series and Multiple Regression Analysis*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*; [Angrist & Pischke 2009](https://doi.org/10.1515/9781400829828), *Mostly Harmless Econometrics*


### Stochastic Gauss–Markov Linear Models, Aitken Generalized Least Squares, and BLUE Optimality

`PaperLib.Statistics.LinearModel.GaussMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/GaussMarkov.lean) · 58 public theorems · 7 definitions · 1,275 lines

Stochastic Gauss–Markov linear model theory for a real design matrix `X : Matrix ι κ ℝ`, unknown parameter vector `β : κ → ℝ`, and random disturbance vector `u : Ω₀ → ι → ℝ` on a probability space `(Ω₀, P)` with mean zero, finite second moments, and second-moment matrix `errMomentMatrix P u = σSq • Ω`.

**Main definitions**

- `PaperLib.ProbabilityTheory.errMomentMatrix`: second-moment matrix `(s, t) ↦ ∫ ω, u ω s * u ω t ∂P` of a random vector.
- `PaperLib.ProbabilityTheory.IsGaussMarkovError`: stochastic Gauss–Markov disturbance specification requiring coordinatewise `L²(P)` integrability, zero mean, and `errMomentMatrix P u = σSq • Ω`.
- `PaperLib.ProbabilityTheory.estimatorMean`, `PaperLib.ProbabilityTheory.estimatorCov`: coordinatewise expectation vector and covariance matrix of a random vector estimator.
- `PaperLib.ProbabilityTheory.glsMatrix`, `PaperLib.ProbabilityTheory.glsEstimate`: GLS precision Gram matrix `Xᵀ * Ω⁻¹ * X` and Aitken's generalized least-squares estimator `(Xᵀ * Ω⁻¹ * X)⁻¹ *ᵥ ((Xᵀ * Ω⁻¹) *ᵥ y)`.

**Main results**

- `PaperLib.ProbabilityTheory.estimatorCov_eq_covMatrix_map`, `PaperLib.ProbabilityTheory.IsGaussMarkovError.covMatrix_map_eq`, `PaperLib.ProbabilityTheory.IsGaussMarkovError.posSemidef_smul`, `PaperLib.ProbabilityTheory.IsGaussMarkovError.posSemidef_of_pos`: exact bridge to `TauCeti.covMatrix` and positive semidefiniteness of the dispersion matrix.
- `PaperLib.ProbabilityTheory.estimatorMean_affine`, `PaperLib.ProbabilityTheory.estimatorCov_affine`, `PaperLib.ProbabilityTheory.isUnbiased_affine_subspace_iff`, `PaperLib.ProbabilityTheory.isUnbiased_linear_iff`, `PaperLib.ProbabilityTheory.isUnbiased_affine_univ_iff`: affine estimator mean and covariance formulas and algebraic characterizations of linear and affine unbiasedness.
- `PaperLib.ProbabilityTheory.integral_dotProduct_sq_of_isGaussMarkovError`, `PaperLib.ProbabilityTheory.ae_vec_dotProduct_eq_zero_of_mulVec_eq_zero`, `PaperLib.ProbabilityTheory.ae_transpose_mulVec_eq_zero_of_mul_eq_zero`, `PaperLib.ProbabilityTheory.ae_transpose_mulVec_response_eq`, `PaperLib.ProbabilityTheory.ae_mem_span_col_of_isGaussMarkovError`, `PaperLib.ProbabilityTheory.ae_response_mem_sup_range_of_isGaussMarkovError`, `PaperLib.ProbabilityTheory.range_mulVecLin_eq_top_of_isUnit`: almost-sure orthogonal vanishing along `ker Ω`, deterministic implicit linear relations, and Rao's almost-sure column-space support.
- `PaperLib.ProbabilityTheory.posDef_glsMatrix`, `PaperLib.ProbabilityTheory.isUnit_glsMatrix`, `PaperLib.ProbabilityTheory.glsEstimate_eq_multipleOlsEstimate_whitened`: positive definiteness under full column rank and spectral whitening equivalence with `multipleOlsEstimate`.
- `PaperLib.ProbabilityTheory.estimatorMean_glsEstimate`, `PaperLib.ProbabilityTheory.estimatorCov_glsEstimate`, `PaperLib.ProbabilityTheory.estimatorCov_affine_eq_glsEstimate_add`, `PaperLib.ProbabilityTheory.aitken_gauss_markov_blue_posSemidef`, `PaperLib.ProbabilityTheory.aitken_gauss_markov_blue`, `PaperLib.ProbabilityTheory.aitken_gauss_markov_blue_eq_iff`: unbiasedness, covariance `σSq • C⁻¹`, Loewner-order BLUE/BAUE optimality among all affine unbiased estimators, and strict gain uniqueness when `0 < σSq`.
- `PaperLib.ProbabilityTheory.exists_isGaussMarkovError`: universal finite probability-space realization via Rademacher hypercube coordinates for arbitrary `0 ≤ σSq` and `Ω.PosSemidef`.
- This module also includes an unnamed concrete `Fin 3 × Fin 2` example illustrating strict heteroskedastic Loewner-order and coordinate-variance dominance of Aitken GLS over OLS.

**Literature-linked results**

- *theorem, exact match* — Unbiasedness, covariance decomposition, whitening equivalence, and Aitken-Gauss-Markov BLUE optimality (with equality characterization) of the generalized least squares estimator. (8 declarations; Aitken 1936)

**Sources**: [Aitken 1936](https://doi.org/10.1017/s0370164600014346), *IV.—On Least Squares and Linear Combination of Observations*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*; [Kruskal 1968](https://doi.org/10.1214/aoms/1177698505), *When are Gauss-Markov and Least Squares Estimators Identical? A Coordinate-Free Approach*; [Harville 1976](https://doi.org/10.1214/aos/1176343414), *Extension of the Gauss-Markov Theorem to Include the Estimation of Random Effects*


### Gaussian Linear-Model Projections, Sufficiency, and Linear-Quadratic Tails

`PaperLib.Statistics.LinearModel.GaussianProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/GaussianProjection.lean) · 19 public theorems · 0 definitions · 1,003 lines

Reusable finite-sample distribution theory and exponential tail inequalities for orthogonal projections of standard isotropic Gaussian vectors $U \sim \mathcal{N}(0, I_E)$ and normal linear models $Y = \mu + \sigma U$ on finite-dimensional real inner product spaces.

**Main declarations**

- `Submodule.IsOrtho.starProjection_sup`, `Submodule.starProjection_eq_add_inf_orthogonal`, `Submodule.norm_starProjection_le_of_le`, `Submodule.starProjection_sup_span_singleton`, `Submodule.starProjection_orthogonal_sup_span_singleton`, `Submodule.norm_sq_starProjection_orthogonal_sup_span_singleton`, `Submodule.norm_starProjection_orthogonal_sup_le`: orthogonal direct-sum projection additivity and unconditional rank-one subspace projection updates.
- `ProbabilityTheory.HasLaw.fisherSnedecor_starProjection_ratio`, `ProbabilityTheory.HasLaw.fisherSnedecor_starProjection_linearModel`: Fisher--Snedecor $F_{d_1, d_2}$ variance-ratio laws for nested subspaces $V_1 \le V_2$.
- `ProbabilityTheory.sphereDirection_smul_of_pos_left`, `ProbabilityTheory.starProjection_add_norm_smul_sphereDirection`, `ProbabilityTheory.HasLaw.sphereDirection_orthogonalProjectionOnto_linearModel`, `ProbabilityTheory.HasLaw.indepFun_starProjection_norm_sphereDirection_linearModel`, `ProbabilityTheory.HasLaw.measureReal_linearModel_eq_integral_uniformSphereMeasure`, `ProbabilityTheory.HasLaw.le_measureReal_linearModel_of_uniformSphereMeasure`: Basu-type polar factorization of $Y = \mu + \sigma U$ into sufficient statistic $(P_V Y, \|P_{V^\perp} Y\|)$ and independent uniform spherical residual direction.
- `ProbabilityTheory.mgf_inner_toEuclideanLin_add_inner_stdGaussian`, `ProbabilityTheory.HasLaw.measureReal_quad_proj_diff_add_inner_le_le_stdGaussian`, `ProbabilityTheory.HasLaw.measureReal_quad_proj_diff_add_inner_lt_le_stdGaussian`: exact eigenbasis moment-generating function of joint linear-quadratic Gaussian forms and sharp Loewner-determinant Chernoff tail bounds for subspace projection differences.
- `ProbabilityTheory.gaussianProjection_fin_six_witness`: concrete `EuclideanSpace ℝ (Fin 6)` non-vacuity witness exercising the F-law and linear-quadratic Chernoff bound.

**Literature-linked results**

- *theorem, exact match* — Nested-subspace Fisher–Snedecor F variance-ratio laws in Gaussian linear models and Basu-type independence between the sufficient statistic (P_V Y, ‖P_{V⊥} Y‖) and the uniform spherical residual direction. (6 declarations; Seber & Lee 2003; Basu 2010)
- *theorem, close match* — Exact moment-generating function of joint linear-quadratic Gaussian forms and Loewner-determinant Chernoff tail bounds for subspace projection differences. (3 declarations; Laurent & Massart 2000; Boucheron, Lugosi & Massart 2013)

**Sources**: [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*; [Basu 2010](https://doi.org/10.1007/978-1-4419-5825-9_14), *On Statistics Independent of a Complete Sufficient Statistic*; [Laurent & Massart 2000](https://doi.org/10.1214/aos/1015957395), *Adaptive estimation of a quadratic functional by model selection*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Dasgupta–Gupta Subspace Projection and Chi-Squared Exponential Tail Bounds

`PaperLib.Statistics.LinearModel.GaussianSubspaceTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/GaussianSubspaceTail.lean) · 14 public theorems · 1 definitions · 999 lines

This module develops exact exponential Chernoff tail bounds for chi-squared random variables and orthogonal projections onto Haar-distributed random subspaces and Gaussian column-span orthogonal complements, following Lemma 2.2 of Dasgupta and Gupta (2003), all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Exact chi-squared multiplicative Chernoff tails**: `ProbabilityTheory.chiSquaredMeasure_le_mul_le_exp` and `ProbabilityTheory.chiSquaredMeasure_ge_mul_le_exp` (together with their `HasLaw` companions `ProbabilityTheory.HasLaw.chiSquared_div_le_mul_le_exp` and `ProbabilityTheory.HasLaw.chiSquared_div_ge_mul_le_exp`) evaluate the exact optimal exponential tilt of `TauCeti.Probability.chiSquaredMeasure k` to establish the sharp bound $\exp\bigl(\frac{k}{2}(\log \alpha - \alpha + 1)\bigr)$ on both lower ($0 < \alpha \le 1$) and upper ($\alpha \ge 1$) tails.
2. **Dasgupta–Gupta Lemma 2.2 on `MeasureTheory.grassmannianMeasure`**: `ProbabilityTheory.grassmannianMeasure_norm_sq_le_le_exp` and `ProbabilityTheory.grassmannianMeasure_norm_sq_ge_le_exp` bound the lower and upper tails of $\|P z\|^2$ around its mean $(d_2 / d_1) \|z\|^2$ when $P \sim \mathrm{grassmannianMeasure}\;d_1\;d_2$ via $O(d_1)$-invariance of `stdGaussian` and the independent chi-squared decomposition $\|Y\|^2 = S_1 + S_2$ into coordinate projections of dimensions $d_2$ and $d_1 - d_2$.
3. **Gaussian column-span orthogonal complement and general subspace transport**: `ProbabilityTheory.stdGaussianMatrixMeasure_orthCompl_norm_sq_le_le_exp` and `ProbabilityTheory.stdGaussianMatrixMeasure_orthCompl_norm_sq_ge_le_exp` transfer the Grassmannian tails to the orthogonal complement projection $(K(G))^\perp$ of the column space of a standard $n \times r$ Gaussian matrix, while `ProbabilityTheory.subspaceProjOfLinearIsometryEquiv`, `ProbabilityTheory.grassmannianMeasure_subspace_norm_sq_le_le_exp`, and `ProbabilityTheory.grassmannianMeasure_subspace_norm_sq_ge_le_exp` transport the inequality to random projections inside any fixed subspace $V$ of a finite-dimensional real inner product space.

**Main definitions**

- `ProbabilityTheory.subspaceProjOfLinearIsometryEquiv`: isometric transport of a rank-`d₂` orthogonal projection on `EuclideanSpace ℝ (Fin d₁)` into a subspace `V ≤ E`.

**Main results**

- `ProbabilityTheory.chiSquaredMeasure_le_mul_le_exp`, `ProbabilityTheory.HasLaw.chiSquared_div_le_mul_le_exp`, `ProbabilityTheory.chiSquaredMeasure_ge_mul_le_exp`, `ProbabilityTheory.HasLaw.chiSquared_div_ge_mul_le_exp`: exact chi-squared multiplicative Chernoff lower and upper tail bounds.
- `ProbabilityTheory.grassmannianMeasure_norm_sq_le_le_exp`, `ProbabilityTheory.grassmannianMeasure_norm_sq_ge_le_exp`: Dasgupta–Gupta Lemma 2.2 on `MeasureTheory.grassmannianMeasure`.
- `ProbabilityTheory.stdGaussianMatrixMeasure_orthCompl_norm_sq_le_le_exp`, `ProbabilityTheory.stdGaussianMatrixMeasure_orthCompl_norm_sq_ge_le_exp`: Gaussian column-span orthogonal complement tail bounds.
- `ProbabilityTheory.range_subspaceProjOfLinearIsometryEquiv`, `ProbabilityTheory.subspaceProjOfLinearIsometryEquiv_apply`, `ProbabilityTheory.norm_subspaceProjOfLinearIsometryEquiv_apply`, `ProbabilityTheory.grassmannianMeasure_subspace_norm_sq_le_le_exp`, `ProbabilityTheory.grassmannianMeasure_subspace_norm_sq_ge_le_exp`: subspace projection transport API and fixed-subspace Dasgupta–Gupta tail bounds.
- `ProbabilityTheory.gaussianSubspaceTail_fin_four_witness`: concrete four-dimensional non-trivial witness (`d₁ = 4, d₂ = 2, α = 1 / 2`).

**Literature-linked results**

- *theorem, exact match* — Dasgupta–Gupta (2003, Lemma 2.2) multiplicative exponential Chernoff tail bounds for chi-squared distributions and squared norms of projections onto Haar-distributed Grassmannian subspaces. (10 declarations; Dasgupta & Gupta 2003)

**Sources**: [Dasgupta & Gupta 2003](https://doi.org/10.1002/rsa.10073), *An elementary proof of a theorem of Johnson and Lindenstrauss*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability*


### Generalized Least Squares, Constrained Regression, and Linear Wald/F Tests

`PaperLib.Statistics.LinearModel.GeneralizedLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/GeneralizedLeastSquares.lean) · 21 public theorems · 3 definitions · 922 lines

Generalized least squares (GLS) estimation under general positive definite covariance matrices, Aitken's generalized Gauss--Markov (BLUE) covariance optimality, linearly constrained ordinary least squares, linear-hypothesis Wald and $F$ test statistics, and exact finite-sample Fisher--Snedecor null distributions over finite index types.

**Main declarations**

- `ProbabilityTheory.glsGramMatrix_smul_one`, `ProbabilityTheory.glsDispersionMatrix_smul_one`, `ProbabilityTheory.glsEstimator_smul_one`: exact reduction of GLS precision Gram matrix, dispersion matrix, and estimator to OLS under spherical covariance $\sigma^2 I_n$.
- `ProbabilityTheory.integral_glsEstimator`, `ProbabilityTheory.cov_glsEstimator`, `ProbabilityTheory.aitken_blue_cov_sub_posSemidef`: exact finite-sample unbiasedness, exact dispersion covariance matrix $\Gamma(\Omega, X) = (X^\top \Omega^{-1} X)^{-1}$, and Aitken's generalized Gauss--Markov positive-semidefinite covariance dominance $C \Omega C^\top - \Gamma(\Omega, X) \succeq 0$ for every linear unbiased estimator $C X = I_p$.
- `ProbabilityTheory.constrainedOlsEstimate`, `ProbabilityTheory.posDef_restrictionCov`, `ProbabilityTheory.isUnit_det_restrictionCov`, `ProbabilityTheory.mulVec_constrainedOlsEstimate`, `ProbabilityTheory.olsObjective_eq_add_of_constrainedOlsEstimate`, `ProbabilityTheory.isMinOn_olsObjective_constrained_iff`, `ProbabilityTheory.olsObjective_constrained_sub_unconstrained`: closed-form linearly constrained OLS estimator under $R\beta = r$, positive definiteness and invertibility of the restriction covariance $R (X^\top X)^{-1} R^\top$, feasibility, constrained Pythagorean decomposition, unique constrained global optimality, and exact sum-of-squares excess formula.
- `ProbabilityTheory.linearWaldStat`, `ProbabilityTheory.linearFStat`, `ProbabilityTheory.linearFStat_eq_div_card_linearWaldStat`, `ProbabilityTheory.hasLaw_linearFStat_fisherSnedecor`: linear-hypothesis Wald and $F$ statistics, exact algebraic equivalence $F = W / |Q|$ at the residual-variance plug-in covariance estimator, and exact finite-sample Fisher--Snedecor law $F_{|Q|, |N| - |K|}$ under isotropic Gaussian errors and $R\beta = 0$.
- `ProbabilityTheory.glsConstrainedWald_fin_five_three_witness`: concrete non-vacuity witness on $\mathrm{Fin}\ 5 \times \mathrm{Fin}\ 3$ with two linear restrictions ($Q = \mathrm{Fin}\ 2$) and a non-identity heteroskedastic covariance matrix $\Omega$.

**Literature-linked results**

- *theorem, exact match* — Aitken's Gauss–Markov theorem establishing Loewner covariance optimality (BLUE) of generalized least squares, affine-constrained OLS via Lagrange multipliers, and exact Fisher–Snedecor F_{q, n-p} law of the linear-hypothesis F/Wald statistic. (6 declarations; Aitken 1936; Rao 1973)

**Sources**: [Aitken 1936](https://doi.org/10.1017/s0370164600014346), *IV.—On Least Squares and Linear Combination of Observations*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*


### Adjusted Coefficient of Determination and Fieller Inverse Calibration

`PaperLib.Statistics.LinearModel.InverseCalibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/InverseCalibration.lean) · 48 public theorems · 8 definitions · 786 lines

Degrees-of-freedom adjusted coefficient of determination ($\bar{R}^2$), OLS zero-prediction calibration point, mean-response prediction variance, and Fieller's exact inverse-calibration confidence sets over arbitrary finite index types `[Fintype ι]`, extending `PaperLib.Statistics.LinearModel.SimpleOLS` in `ProbabilityTheory`.

**Main declarations**

- `ProbabilityTheory.adjustedR2`, `ProbabilityTheory.olsAdjustedR2`: degrees-of-freedom adjusted coefficient of determination, with antitone monotonicity in predictor count `p` (`ProbabilityTheory.adjustedR2_le_of_le`, `ProbabilityTheory.adjustedR2_lt_of_lt`, `ProbabilityTheory.olsAdjustedR2_le_of_le`), dominance `ProbabilityTheory.olsAdjustedR2_le_olsR2`, affine predictor invariance (`ProbabilityTheory.olsAdjustedR2_affine_predictor`), and the unbiased-variance ratio identity (`ProbabilityTheory.olsAdjustedR2_one_eq_sub_div`).
- `ProbabilityTheory.olsZeroPredict`: OLS zero-prediction point $\hat{x}_0 = -\hat{\beta}_0 / \hat{\beta}_1$, with exact root equivalence `ProbabilityTheory.olsPredict_eq_zero_iff`, centered linear factorization `ProbabilityTheory.olsPredict_eq_olsSlope_mul_sub_olsZeroPredict`, and affine predictor equivariance `ProbabilityTheory.olsZeroPredict_affine_predictor`.
- `ProbabilityTheory.olsMeanPredVar`: mean-response prediction variance $s^2 (|\iota|^{-1} + (z - \bar{x})^2 / (|\iota| \cdot \mathrm{Var}_n(x)))$, with nonnegativity (`ProbabilityTheory.olsMeanPredVar_nonneg`), affine predictor invariance (`ProbabilityTheory.olsMeanPredVar_affine_predictor`), and exact relation to `ProbabilityTheory.olsPredSE` (`ProbabilityTheory.olsPredSE_sq_eq_olsResidualVar_add_olsMeanPredVar`).
- `ProbabilityTheory.fiellerG`, `ProbabilityTheory.fiellerRadicand`, `ProbabilityTheory.fiellerCenter`, `ProbabilityTheory.fiellerHalfWidth`: Fieller's slope significance ratio $g$, leverage radicand, interval center, and half-width, with exact affine predictor invariance/equivariance.
- `ProbabilityTheory.fieller_quadratic_decomp`, `ProbabilityTheory.abs_olsPredict_le_iff_sq_sub_nonpos`, `ProbabilityTheory.fieller_bounded_iff`, `ProbabilityTheory.fieller_unbounded_iff`, `ProbabilityTheory.fieller_univ_of_radicand_nonpos`, `ProbabilityTheory.fiellerHalfWidth_pos_of_one_lt_fiellerG`: exact Fieller quadratic decomposition and complete characterization of the inverse-calibration confidence set across the bounded (`g < 1`), proper unbounded exterior (`1 < g`, positive radicand), and entire-line (`1 < g`, nonpositive radicand) regimes.
- `ProbabilityTheory.fiellerCenter_of_sampleMean_eq_zero`, `ProbabilityTheory.fiellerRadicand_of_sampleMean_eq_zero`, `ProbabilityTheory.fiellerHalfWidth_of_sampleMean_eq_zero`, `ProbabilityTheory.fieller_bounded_iff_of_sampleMean_eq_zero`: centered predictor (`sampleMean x = 0`) specializations.
- `ProbabilityTheory.olsAdjustedR2_fin_four_witness`, `ProbabilityTheory.fieller_fin_three_bounded_witness`, `ProbabilityTheory.fieller_fin_three_unbounded_witness`, `ProbabilityTheory.fieller_fin_three_univ_witness`: concrete `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Fieller's confidence set for inverse linear calibration (x₀ where α + β x₀ = 0) and exact trichotomy into a bounded closed interval (g &lt; 1), exterior of an open interval, or the entire real line. (4 declarations; Fieller 1954)
- *theorem, exact match* — Degrees-of-freedom adjusted coefficient of determination R̄² ≤ R² and prediction-error variance decomposition in simple linear regression. (2 declarations; Seber & Lee 2003; Rao 1973)

**Sources**: [Fieller 1954](https://doi.org/10.1111/j.2517-6161.1954.tb00159.x), *Some Problems in Interval Estimation*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*


### Linear-Equality Constrained Convex Optimization, Linearity CQ, and Sensitivity

`PaperLib.Statistics.LinearModel.LinearEqualityKKT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/LinearEqualityKKT.lean) · 34 public theorems · 5 definitions · 724 lines

Flags: 1 formalization caveat

First-order Karush–Kuhn–Tucker (KKT) theory, unconditional multiplier existence under Linearity Constraint Qualification (LCQ), subgradient envelope sensitivity, symmetric-interval constraint monotonicity, scalar shadow-price derivatives, and `EuclideanSpace ℝ (Fin 3)` examples for linear-equality constrained convex programs on real inner product spaces.

**Main definitions**

- `PaperLib.Optimization.linearEqFeasibleSet`: linear-equality feasible set `{x : V | ∀ k : κ, inner ℝ (c k) x = b k}`.
- `PaperLib.Optimization.linearEqOptimalValue`: parametric optimal value `sInf (f '' linearEqFeasibleSet c b)`.
- `PaperLib.Optimization.linearEqLagrangian`: Lagrangian functional `f x + ∑ k : κ, ζ k * (inner ℝ (c k) x - b k)` for finitely many linear equality constraints.
- `PaperLib.Optimization.IsLinearEqKKTPoint`: first-order KKT optimality predicate `x ∈ linearEqFeasibleSet c b ∧ g x + ∑ k : κ, ζ k • c k = 0`.
- `PaperLib.Optimization.linearEqConstraintMap`: continuous linear constraint operator `V →L[ℝ] EuclideanSpace ℝ κ` sending `x` to `(inner ℝ (c k) x)_k`.

**Main results**

- `PaperLib.Optimization.linearEqFeasibleSet_def`, `PaperLib.Optimization.mem_linearEqFeasibleSet_iff`, `PaperLib.Optimization.linearEqFeasibleSet_of_isEmpty`, `PaperLib.Optimization.convex_linearEqFeasibleSet`, `PaperLib.Optimization.isClosed_linearEqFeasibleSet`: basic characterization, convexity, and closedness of `linearEqFeasibleSet`.
- `PaperLib.Optimization.linearEqOptimalValue_def`, `PaperLib.Optimization.linearEqOptimalValue_le_of_mem`, `PaperLib.Optimization.linearEqOptimalValue_eq_of_isMinOn`: basic optimal-value bounds and attainment identities.
- `PaperLib.Optimization.linearEqLagrangian_def`, `PaperLib.Optimization.linearEqLagrangian_apply`, `PaperLib.Optimization.linearEqLagrangian_zero_dual`, `PaperLib.Optimization.isLinearEqKKTPoint_def`, `PaperLib.Optimization.isLinearEqKKTPoint_iff`, `PaperLib.Optimization.IsLinearEqKKTPoint.mem_linearEqFeasibleSet`, `PaperLib.Optimization.IsLinearEqKKTPoint.feasible`, `PaperLib.Optimization.IsLinearEqKKTPoint.stationarity`, `PaperLib.Optimization.linearEqLagrangian_eq_of_isLinearEqKKTPoint`: basic Lagrangian and KKT API lemmas.
- `PaperLib.Optimization.linearEqConstraintMap_def`, `PaperLib.Optimization.linearEqConstraintMap_apply`, `PaperLib.Optimization.eqFeasibleSet_linearEqConstraintMap`, `PaperLib.Optimization.eqLagrangian_linearEqConstraintMap`, `PaperLib.Optimization.eqOptimalValue_linearEqConstraintMap`, `PaperLib.Optimization.isLinearEqKKTPoint_iff_isEqKKTPoint`, `PaperLib.Optimization.isMinOn_linearEqFeasibleSet_of_isLinearEqKKTPoint`, `PaperLib.Optimization.linearEqOptimalValue_eq_of_isLinearEqKKTPoint`: continuous linear operator bridge to `PaperLib.Optimization.NonlinearProgramming.LagrangeNewton.KKTEnvelope` and KKT sufficiency.
- `PaperLib.Optimization.exists_sum_smul_eq_of_forall_inner_eq_zero`, `PaperLib.Optimization.isMinOn_linearEqFeasibleSet_iff_exists_isLinearEqKKTPoint`, `PaperLib.Optimization.isMinOn_scalarLinearEq_iff_exists_multiplier`, `PaperLib.Optimization.IsLinearEqKKTPoint.unique_of_linearIndependent`, `PaperLib.Optimization.scalarLinearEq_multiplier_eq`: unconditional KKT multiplier existence under Linearity Constraint Qualification (without linear independence), scalar (`κ = Unit`) specialization, multiplier uniqueness under linear independence, and closed-form scalar multiplier formula.
- `PaperLib.Optimization.linearEqOptimalValue_subgradient_bound`, `PaperLib.Optimization.symmBox_subset_of_le`, `PaperLib.Optimization.symmBoxOptimalValue_antitone`, `PaperLib.Optimization.hasDerivAt_scalarLinearEqOptimalValue`: supporting-hyperplane subgradient inequality, symmetric linear-functional interval constraint-tightening monotonicity, and scalar shadow-price envelope derivative.
- This module also includes unnamed `EuclideanSpace ℝ (Fin 3)` examples illustrating a full-rank two-constraint witness with exact shadow-price derivatives and a rank-deficient collinear-constraint witness with non-unique KKT multipliers.

**Literature-linked results**

- *theorem, exact match* — KKT necessity/sufficiency under linearity CQ, multiplier uniqueness under linear independence, subgradient sensitivity, and envelope derivative. (6 declarations; Boyd & Vandenberghe 2004; Rockafellar 1970)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Generalized Mallows' $C_p$ Criterion for Linear Estimators

`PaperLib.Statistics.LinearModel.MallowsCp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/MallowsCp.lean) · 51 public theorems · 3 definitions · 754 lines

Unbiased risk estimation theory for general linear mean estimators $\hat{\mu} = B y$ under a weighted quadratic loss $\|z\|_M^2 = z^{\mathsf{T}} M z$ on `ι → ℝ` (`[Fintype ι]`). Classical Mallows' $C_p$ targets unweighted least-squares projection estimators ($M = 1$, $B^{\mathsf{T}} = B$, $B^2 = B$); extending the penalty to $\hat{\sigma}^2\,\mathrm{tr}(M(B + B^{\mathsf{T}}))$ (which simplifies to $2\hat{\sigma}^2\,\mathrm{tr}(M B)$ whenever $M$ is symmetric) yields an exact finite-sample unbiased estimator of out-of-sample predictive risk $\mathbb{E}[\|\widetilde{Y} - B Y\|_M^2]$ for arbitrary linear smoothers, ridge estimators, and weighted least-squares projections under isotropic observation covariance $\sigma^2 I_{\iota}$.

**Main declarations**

- `ProbabilityTheory.quadLoss`: weighted quadratic loss form `z ⬝ᵥ (M *ᵥ z)` on `ι → ℝ`, with `quadLoss_def`, `quadLoss_eq_sum`, `quadLoss_zero_right`, `quadLoss_zero_left`, `quadLoss_neg`, `quadLoss_sub_comm`, `quadLoss_smul`, `quadLoss_transpose`, `quadLoss_mulVec`, `quadLoss_diagonal`, `quadLoss_one`, `quadLoss_nonneg_of_posSemidef`, `quadLoss_pos_of_posDef`, and `quadLoss_eq_zero_iff_of_posDef`.
- `ProbabilityTheory.mallowsCp`: generalized Mallows' $C_p$ criterion `quadLoss M (B *ᵥ y - y) + sigmaSqHat * Matrix.trace (M * (B + Bᵀ))`, with `mallowsCp_def`, `mallowsCp_eq_of_isSymm`, `mallowsCp_one`, and Pythagorean orthogonal-projection specialization `mallowsCp_one_of_isSymm_of_mul_self_eq`.
- `ProbabilityTheory.trace_sub_trace_one_sub_add_trace_eq`, `ProbabilityTheory.trace_sub_trace_one_sub_add_trace_eq_two_mul_of_isSymm`: exact algebraic trace cancellation identities relating `M.trace`, `((1 - B)ᵀ * M * (1 - B)).trace`, and `(B * Bᵀ * M).trace` to `(M * (B + Bᵀ)).trace` and `2 * (M * B).trace`.
- `ProbabilityTheory.integrable_quadLoss`, `ProbabilityTheory.integral_quadLoss_eq_trace_secondMoment_transpose`, `ProbabilityTheory.integral_quadLoss_eq_trace_secondMoment`, `ProbabilityTheory.integral_quadLoss_eq_add_trace_covariance`, `ProbabilityTheory.integral_quadLoss_eq_trace_covariance_of_integral_eq_zero`: $L^2$ integrability and covariance-trace expectation identities for random quadratic forms.
- `ProbabilityTheory.HasIsotropicCov`: second-order isotropic mean-covariance predicate ($Y_i \in L^2(P)$, $\mathbb{E}[Y_i] = \mu_i$, and $\mathbb{E}[(Y_i - \mu_i)(Y_j - \mu_j)] = \sigma^2 \delta_{ij}$), with `hasIsotropicCov_def`, `hasIsotropicCov_iff`, `hasIsotropicCov_iff_covariance`, and `HasIsotropicCov.sigmaSq_nonneg`.
- `ProbabilityTheory.integral_quadLoss_mulVec_sub_self`, `ProbabilityTheory.integral_quadLoss_sub_mulVec_mean`, `ProbabilityTheory.integral_quadLoss_indep_sub_mulVec`, `ProbabilityTheory.integral_quadLoss_indep_sub_mulVec_eq_residual_add`, `ProbabilityTheory.integral_quadLoss_indep_sub_mulVec_eq_residual_add_two_mul_of_isSymm`: exact expectations of in-sample residual loss, estimation MSE, and out-of-sample predictive MSE.
- `ProbabilityTheory.integrable_mallowsCp`, `ProbabilityTheory.integrable_quadLoss_indep_sub_mulVec`, `ProbabilityTheory.integral_mallowsCp_eq`, `ProbabilityTheory.mallowsCp_unbiased_of_isSymm`, `ProbabilityTheory.mallowsCp_unbiased_of_posDef`: integrability and exact unbiasedness of generalized Mallows' $C_p$ under arbitrary, symmetric (`M.IsSymm`), and positive-definite (`M.PosDef`) weight matrices.

**Literature-linked results**

- *theorem, exact match* — Mallows's C_p statistic under general quadratic loss ‖y - ŷ‖²_W and exact unbiasedness E[C_p] = E[‖Y' - SY‖²_W] for out-of-sample prediction error under isotropic second-order moments. (5 declarations; Mallows 1973; Efron 2004)

**Sources**: [Mallows 1973](https://doi.org/10.2307/1267380), *Some Comments on C P*; [Efron 2004](https://doi.org/10.1198/016214504000000692), *The Estimation of Prediction Error: Covariance Penalties and Cross-Validation*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*


### Multiple Ordinary Least Squares, Normal Equations, and Two-Predictor Cramer's Rule

`PaperLib.Statistics.LinearModel.MultipleOLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/MultipleOLS.lean) · 50 public theorems · 8 definitions · 731 lines

Flags: 1 formalization caveat

Finite-dimensional multivariate ordinary least squares (OLS) for a real design matrix `X : Matrix ι κ ℝ` and response vector `y : ι → ℝ` over arbitrary finite observation and predictor index types `[Fintype ι]` and `[Fintype κ]`. Using Mathlib's nonsingular matrix inverse (`(gramMatrix X)⁻¹`), the multivariate least-squares estimator remains totalized for every design matrix, while positive definiteness and invertibility of `gramMatrix X = Xᵀ * X` correspond exact-equivalence-wise to full column rank (`Function.Injective X.mulVec`).

**Main declarations**

- `ProbabilityTheory.olsObjective`, `ProbabilityTheory.gramMatrix`, `ProbabilityTheory.multipleOlsEstimate`, `ProbabilityTheory.multipleOlsResidual`: multivariate sum-of-squared-errors objective, Gram matrix `Xᵀ * X`, closed-form OLS estimator `(gramMatrix X)⁻¹ *ᵥ (Xᵀ *ᵥ y)`, and residual vector, with `_def`, `_apply`, `olsObjective_nonneg`, and `gramMatrix_isSymm` APIs.
- `ProbabilityTheory.dotProduct_gramMatrix_mulVec`, `ProbabilityTheory.dotProduct_gramMatrix_mulVec_nonneg`, `ProbabilityTheory.gramMatrix_posSemidef`, `ProbabilityTheory.gramMatrix_mulVec_eq_zero_iff`, `ProbabilityTheory.isUnit_det_gramMatrix_iff_injective`, `ProbabilityTheory.posDef_gramMatrix_iff_injective`: Gram quadratic-form identity, positive semidefiniteness, kernel coincidence `ker(Xᵀ X) = ker X`, and equivalence between Gram determinant invertibility / positive definiteness and injectivity of `X.mulVec`.
- `ProbabilityTheory.olsObjective_eq_add_of_normalEq`, `ProbabilityTheory.isMinOn_olsObjective_iff_normalEq`, `ProbabilityTheory.gramMatrix_mulVec_multipleOlsEstimate`, `ProbabilityTheory.transpose_mulVec_multipleOlsResidual`, `ProbabilityTheory.olsObjective_multipleOlsEstimate_le`, `ProbabilityTheory.isMinOn_olsObjective_iff_eq_multipleOlsEstimate`, `ProbabilityTheory.sum_sq_eq_sum_sq_fitted_add_olsObjective`: quadratic excess decomposition, unconditional variational equivalence between global optimality (`IsMinOn ... Set.univ`) and the normal equations, full-rank residual orthogonality, strict minimizer uniqueness, and the Pythagorean norm decomposition.
- `ProbabilityTheory.multipleOlsEstimate_mulVec`, `ProbabilityTheory.multipleOlsEstimate_add`, `ProbabilityTheory.multipleOlsEstimate_smul`, `ProbabilityTheory.multipleOlsEstimate_mulVec_add`, `ProbabilityTheory.multipleOlsEstimate_mul_diagonal`: exact noiseless recovery, response linearity, linear-noise decomposition, and column-rescaling equivariance.
- `ProbabilityTheory.gramDetTwo`, `ProbabilityTheory.olsTwoEstimate₁`, `ProbabilityTheory.olsTwoEstimate₂`, `ProbabilityTheory.designMatrixTwo`, `ProbabilityTheory.det_gramMatrix_designMatrixTwo`, `ProbabilityTheory.gramDetTwo_nonneg`, `ProbabilityTheory.gramDetTwo_pos_iff`, `ProbabilityTheory.multipleOlsEstimate_designMatrixTwo_zero`, `ProbabilityTheory.multipleOlsEstimate_designMatrixTwo_one`: explicit two-predictor (`Fin 2`) Cramer's rule formulas, Cauchy--Schwarz determinant nonnegativity, linear-independence positivity criterion, and coordinatewise agreement with `multipleOlsEstimate`.
- `ProbabilityTheory.multipleOls_fin_three_two_full_rank_witness`, `ProbabilityTheory.multipleOls_fin_two_rank_deficient_nonunique`: concrete `[Nontrivial]` full-rank exact-recovery and rank-deficient non-uniqueness witnesses.

**Literature-linked results**

- *theorem, exact match* — Multivariate ordinary least squares β̂ = (Xᵀ X)⁻¹ Xᵀ y, Gram positive-definiteness under full column rank, normal-equation optimality, Pythagorean sum-of-squares decomposition, predictor rescaling equivariance, and two-regressor closed forms. (4 declarations; Seber & Lee 2003; Rao 1973)

**Sources**: [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*


### One-Way Analysis of Variance and Tukey Pairwise Contrasts

`PaperLib.Statistics.LinearModel.OneWayAnova` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/OneWayAnova.lean) · 62 public theorems · 17 definitions · 749 lines

Finite-sample one-way analysis of variance (ANOVA), exact Pythagorean sum-of-squares decomposition ($\mathrm{SST} = \mathrm{SSB} + \mathrm{SSW}$), exact algebraic sum-of-squares identities, degrees of freedom, mean squares, $F$-statistic, and Tukey pairwise contrast confidence intervals over arbitrary finite observation and group index types (`[Fintype ι]`, `[DecidableEq γ]`), built directly on `ProbabilityTheory.sampleMean`, `ProbabilityTheory.groupMean`, `ProbabilityTheory.withinGroupDemean`, and `ProbabilityTheory.olsTSS`.

**Main definitions**

- `ProbabilityTheory.anovaGroupCount`, `ProbabilityTheory.anovaGroupSum`: per-group observation counts $n_c$ and sums $S_c$.
- `ProbabilityTheory.anovaSSTotal`, `ProbabilityTheory.anovaSSWithin`, `ProbabilityTheory.anovaSSBetween`: total, within-group, and between-group sums of squares.
- `ProbabilityTheory.anovaActiveGroups`, `ProbabilityTheory.anovaDFBetween`, `ProbabilityTheory.anovaDFWithin`, `ProbabilityTheory.anovaDFTotal`: active group finset and between-group, within-group, and total degrees of freedom.
- `ProbabilityTheory.anovaMSBetween`, `ProbabilityTheory.anovaMSWithin`, `ProbabilityTheory.anovaFStat`: between-group and within-group mean squares and $F$-statistic.
- `ProbabilityTheory.tukeyMeanDiff`, `ProbabilityTheory.tukeyAbsMeanDiff`, `ProbabilityTheory.tukeyStdError`, `ProbabilityTheory.tukeyLowerCI`, `ProbabilityTheory.tukeyUpperCI`: Tukey pairwise mean differences, standard errors, and confidence interval endpoints.

**Main results**

- `ProbabilityTheory.anovaSSTotal_eq_olsTSS`, `ProbabilityTheory.anovaSSTotal_eq_add`: bridge to `olsTSS` and the Pythagorean decomposition $\mathrm{SST}(y) = \mathrm{SSB}(g, y) + \mathrm{SSW}(g, y)$.
- `ProbabilityTheory.anovaSSTotal_eq_sum_sq_sub`, `ProbabilityTheory.anovaSSBetween_eq_sum_sq_div_sub`, `ProbabilityTheory.anovaSSWithin_eq_sum_sq_sub`: exact algebraic sum-of-squares formulas.
- `ProbabilityTheory.anovaDFBetween_add_anovaDFWithin`, `ProbabilityTheory.anovaFStat_nonneg`, `ProbabilityTheory.anovaFStat_eq_zero_iff`: degrees-of-freedom partition $\mathrm{df}_B + \mathrm{df}_W = \mathrm{df}_T$, nonnegativity of the $F$-statistic, and equal-group-means zero characterization.
- `ProbabilityTheory.tukeyStdError_comm`, `ProbabilityTheory.tukeyStdError_eq_balanced`, `ProbabilityTheory.tukeyLowerCI_le_tukeyUpperCI`, `ProbabilityTheory.mem_tukeyCI_iff`, `ProbabilityTheory.zero_notMem_tukeyCI_iff`: Tukey standard-error symmetry, balanced simplification, and interval membership / zero-exclusion equivalences.

**Literature-linked results**

- *theorem, exact match* — One-way analysis of variance Pythagorean decomposition SST = SSB + SSW, mean squares, F-statistic zero characterization, and Tukey–Kramer pairwise contrast standard errors and confidence intervals. (3 declarations; Scheffé 1959; Tukey 1949; Dunn 1961)

**Sources**: Scheffé 1959, *The Analysis of Variance*; [Tukey 1949](https://doi.org/10.2307/3001913), *Comparing Individual Means in the Analysis of Variance*; [Dunn 1961](https://doi.org/10.1080/01621459.1961.10482090), *Multiple Comparisons Among Means*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*


### Orthogonal Projection Matrices, Annihilators, and Euclidean Subspace Bridge

`PaperLib.Statistics.LinearModel.OrthogonalProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/OrthogonalProjection.lean) · 25 public theorems · 0 definitions · 501 lines

Statistical linear-model API for the canonical column-space orthogonal projection (hat) matrix `Matrix.colProjMatrix X = X * (Matrix.colGram X)⁻¹ * Xᵀ` and orthogonal-complement (annihilator / residual-maker) matrix `Matrix.orthProjMatrix X = 1 - Matrix.colProjMatrix X` (defined in `PaperLib.LinearAlgebra.Matrix.BorderedGram`) for a real design matrix `X : Matrix ι κ ℝ` over arbitrary finite observation and predictor index types `[Fintype ι]` and `[Fintype κ]`.

**Main declarations**

- `ProbabilityTheory.gramMatrix_eq_colGram`, `ProbabilityTheory.multipleOlsEstimate_eq_lsCoeffs`, `ProbabilityTheory.posDef_colGram_of_isUnit_det`: bridges between `MultipleOLS` and `BorderedGram`.
- `ProbabilityTheory.orthProjMatrix_mul_eq_zero`, `ProbabilityTheory.transpose_mul_orthProjMatrix_eq_zero`: full-rank column-space annihilation.
- `ProbabilityTheory.colProjMatrix_mulVec_eq_fitted`, `ProbabilityTheory.orthProjMatrix_mulVec_eq_residual`, `ProbabilityTheory.dotProduct_orthProjMatrix_mulVec_eq_sum_sq`, `ProbabilityTheory.dotProduct_orthProjMatrix_mulVec_eq_olsObjective`, `ProbabilityTheory.dotProduct_orthProjMatrix_mulVec_nonneg`, `ProbabilityTheory.dotProduct_orthProjMatrix_mulVec_eq_zero_iff`, `ProbabilityTheory.dotProduct_orthProjMatrix_mulVec_pos_iff`: action on response vectors and quadratic-form characterization of column-space membership.
- `ProbabilityTheory.orthProjMatrix_mul_eq_zero_iff`, `ProbabilityTheory.orthProjMatrix_eq_of_range_eq`, `ProbabilityTheory.orthProjMatrix_eq_iff`, `ProbabilityTheory.colProjMatrix_of_isEmpty`, `ProbabilityTheory.orthProjMatrix_of_isEmpty`, `ProbabilityTheory.trace_colProjMatrix`, `ProbabilityTheory.trace_orthProjMatrix`, `ProbabilityTheory.orthProjMatrix_ne_zero`: range invariance, empty-predictor specialization, and trace rank-nullity formulas.
- `ProbabilityTheory.colProjMatrix_eq_starProjectionMatrix`, `ProbabilityTheory.orthProjMatrix_eq_starProjectionMatrix_orthogonal`, `ProbabilityTheory.exists_orthonormal_annihilator`: agreement with `Submodule.starProjectionMatrix` on `EuclideanSpace ℝ ι` and existence of an orthonormal-row annihilator matrix $C_X$.
- `ProbabilityTheory.orthProjMatrix_fin_three_two_witness`, `ProbabilityTheory.orthProjMatrix_fin_two_empty_witness`: concrete full-rank and empty-predictor witnesses.

**Literature-linked results**

- *theorem, exact match* — Column-space hat matrix P_X and residual annihilator M_X = I - P_X, trace rank-nullity identities tr(P_X) = p and tr(M_X) = n - p, agreement with Euclidean orthogonal projection, and orthonormal-row error-contrast factorizations C_Xᵀ C_X = M_X. (8 declarations; Seber & Lee 2003; Rao 1973; Golub & Van Loan 2012)

**Sources**: [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*; [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Partial Least Squares Quadratic Risk, Krylov Subspaces, and Theoretical Variables

`PaperLib.Statistics.LinearModel.PartialLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/PartialLeastSquares.lean) · 30 public theorems · 7 definitions · 756 lines

Reusable foundation for linear prediction risk under covariance-weighted quadratic forms, population partial least squares (PLS) Krylov subspaces, and theoretical/accessible statistical variables on complex Hilbert spaces. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.IsMaximalAccessibleVariable`, `PaperLib.ProbabilityTheory.AreRelatedAccessibleVariables`: maximal accessible theoretical variables under injective factorization and relatedness via transformations of an ambient parameter space.
- `PaperLib.ProbabilityTheory.mulBoundedRealLp`: bounded real multiplication operators on `MeasureTheory.Lp ℂ 2 ν` as continuous complex-linear maps.
- `PaperLib.ProbabilityTheory.covQuadForm`, `PaperLib.ProbabilityTheory.linearPredictionMse`: covariance-weighted quadratic form `v ⬝ᵥ S.mulVec v` and mean square prediction error `∫ ω, (Y ω - b ⬝ᵥ X ω) ^ 2 ∂P`.
- `PaperLib.ProbabilityTheory.plsKrylovSubspace`: finite-step Krylov subspace `span {(S ^ j).mulVec σ | j < m}`.

**Main results**

- `PaperLib.ProbabilityTheory.norm_mulBoundedRealLp_le_of_bound`, `PaperLib.ProbabilityTheory.opNorm_mulBoundedRealLp_le_of_bound`, `PaperLib.ProbabilityTheory.mulBoundedRealLp_isSymmetric`, `PaperLib.ProbabilityTheory.unitaryConj_isSymmetric`: operator norm bounds and symmetry of bounded real multiplication operators on `L²(ν)`, and preservation under unitary conjugation.
- `PaperLib.ProbabilityTheory.linearPredictionMse_eq_residual_add_covQuadForm`, `PaperLib.ProbabilityTheory.linearPredictionMse_sub_eq`, `PaperLib.ProbabilityTheory.covQuadForm_sum_eigenvector`: exact excess MSPE decomposition around a normal-equation solution `S.mulVec β = σ`, two-predictor MSPE difference identity, and eigenbasis diagonalization of covariance quadratic forms.
- `PaperLib.ProbabilityTheory.covQuadForm_sub_pos_of_four_mul_lt`, `PaperLib.ProbabilityTheory.covQuadForm_sub_nonneg_of_four_mul_le`, `PaperLib.ProbabilityTheory.integral_covQuadForm_sub_pos_of_four_mul_lt`, `PaperLib.ProbabilityTheory.integral_covQuadForm_sub_nonneg_of_four_mul_le`: Cauchy--Schwarz quadratic dominance criteria (`4 ‖v‖_S^2 < ‖u‖_S^2` implies `‖u‖_S^2 - 2 ⟪v, u⟫_S > 0`) pointwise and in expectation.
- `PaperLib.ProbabilityTheory.plsKrylovSubspace_finrank_le`: dimension bound `dim K_m(S, σ) ≤ m`.

**Literature-linked results**

- *theorem, close match* — Population Partial Least Squares Krylov subspaces K_m(Σ_{xx}, σ_{xy}), dimension bounds, linear prediction MSE decomposition σ_y² - σ_{xy}ᵀ Σ_{xx}⁻¹ σ_{xy} + (β - β_OLS)ᵀ Σ_{xx} (β - β_OLS), and maximal/related accessible variable definitions. (2 declarations; Helland 1988; Helland 1990; Cook, Helland & Su 2013)

**Sources**: [Helland 1988](https://doi.org/10.1080/03610918808812681), *On the structure of partial least squares regression*; [Helland 1990](https://openalex.org/W2502852798), *Partial least squares regression and statistical models*; [Cook, Helland & Su 2013](https://doi.org/10.1111/rssb.12018), *Envelopes and Partial Least Squares Regression*; [Cook 2018](https://doi.org/10.1002/9781119422976), *An Introduction to Envelopes*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*


### Partitioned Ordinary Least Squares, Frisch--Waugh--Lovell, and Omitted Variable Bias

`PaperLib.Statistics.LinearModel.PartitionedOLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/PartitionedOLS.lean) · 75 public theorems · 13 definitions · 1,096 lines

Reusable finite-sample linear-model algebra for partitioned design matrices `Matrix.fromCols X Z : Matrix ι (κ ⊕ μ) ℝ`, single-column matrices `singleCol d : Matrix ι Unit ℝ`, homoskedastic covariance matrices, standard errors, `t`-statistics, partial $R^2$, and the Cinelli--Hazlett omitted-variable-bias (OVB) bounds and exact identities in `ProbabilityTheory`.

**Main declarations**

- `multipleOlsRSS`, `multipleOlsResidualVar`, `multipleOlsCovMatrix`, `multipleOlsSE`, `multipleOlsTStat`: multivariate OLS inference API, column-reindexing invariance, simple-OLS bridges, `HasIntercept`, and zero-mean residual identities.
- `singleCol`, `residualizeMatrix`, `isUnit_det_gramMatrix_fromCols_iff`, `multipleOlsEstimate_fromCols_inr`, `multipleOlsResidual_fromCols`, `gramMatrix_fromCols_inv_inr`, `multipleOlsEstimate_fromCols_singleCol_inl`, `multipleOlsSE_fromCols_singleCol_inl`: FWL residualization, Schur-complement inverse block, and single-regressor closed forms.
- `olsPartialR2`, `samplePartialR2`, `samplePartialR2_eq_olsPartialR2`, `olsPartialR2_submatrix_le`, `olsPartialR2_singleCol`, `abs_sub_multipleOlsEstimate_fromCols_le`, `abs_sub_multipleOlsEstimate_fromCols_singleCol_eq`, `multipleOlsSE_fromCols_eq`, `multipleOlsSE_fromCols_singleCol_eq`, `partitionedOls_fin_five_ovb_witness`: partial $R^2$, OVB bounds and exact identities, and concrete `Fin 5` witness.

**Literature-linked results**

- *theorem, exact match* — Partitioned OLS covariance, standard errors, t-statistics, partial R², and Cinelli–Hazlett exact omitted-variable bias and standard-error sensitivity formulas in terms of partial R². (3 declarations; Cinelli & Hazlett 2020; Frisch & Waugh 1933; Lovell 1963)

**Sources**: [Cinelli & Hazlett 2020](https://doi.org/10.1111/rssb.12348), *Making Sense of Sensitivity: Extending Omitted Variable Bias*; [Frisch & Waugh 1933](https://doi.org/10.2307/1907330), *Partial Time Regressions as Compared with Individual Trends*; [Lovell 1963](https://doi.org/10.1080/01621459.1963.10480682), *Seasonal Adjustment of Economic Time Series and Multiple Regression Analysis*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*; [Angrist & Pischke 2009](https://doi.org/10.1515/9781400829828), *Mostly Harmless Econometrics*


### Balanced Permutation Cycle Partitions and Gaussian Permutation-Cancellation Lower Tails

`PaperLib.Statistics.LinearModel.PermutationGaussianTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/PermutationGaussianTail.lean) · 10 public theorems · 1 definitions · 1,097 lines

Combinatorial balanced 3-colorings of finite permutations and non-asymptotic exponential lower-tail inequalities for squared Euclidean distances $\sum_i (x_i - x_{\pi(i)})^2$ and sums $\sum_i (x_i + x_{\pi(i)})^2$ under i.i.d. standard Gaussian vectors:

1. **Balanced 3-coloring of moved points**: For any permutation $\sigma$ of a finite type $\alpha$, `Equiv.Perm.exists_three_partition_moved_card_ge` partitions the moved-point set $\mathrm{supp}(\sigma) = \{x \mid \sigma(x) \ne x\}$ into three pairwise disjoint subsets $I_0, I_1, I_2$ such that $\sigma(j) \notin I_\ell$ for every $j \in I_\ell$ and $\lfloor h / 3 \rfloor \le |I_\ell|$ with $|I_\ell| \le |I_m| + 1$, where $h = |\mathrm{supp}(\sigma)|$.
2. **Pairwise-disjoint Gaussian difference and sum $\chi^2$ laws**: Whenever $I$ satisfies $\sigma(j) \ne j$ and $\sigma(j) \notin I$ for all $j \in I$, the unordered pairs $\{j, \sigma(j)\}$ ($j \in I$) are pairwise disjoint, so $(X_j - X_{\sigma(j)}) / \sqrt{2}$ and $(X_j + X_{\sigma(j)}) / \sqrt{2}$ are i.i.d. $\mathcal{N}(0, 1)$ and half the sum of their squares follows $\chi^2(|I|)$.
3. **Permutation-cancellation lower tail bounds**: Combining the balanced 3-partition with a weighted pigeonhole argument and the exact exponential $\chi^2$ lower Chernoff bound yields `ProbabilityTheory.stdGaussian_norm_sq_sub_perm_le_le_exp`, `ProbabilityTheory.stdGaussian_norm_sq_add_perm_le_le_exp`, and `ProbabilityTheory.stdGaussian_min_sub_add_perm_le_le_exp` with rate $\frac{h}{10}(\log\frac{\vartheta}{2h} - \frac{\vartheta}{2h} + 1)$ for $2 \le h$ and $0 < \vartheta \le 2h$ (alongside `0 ≤ ϑ` versions handling $\vartheta = 0$).
4. **Non-vacuity witness**: Concrete 3-cycle witness on `Fin 3` (`h = 3`) exercising both the balanced 3-partition and the permutation Gaussian lower-tail inequality.

**Main declarations**

- `Equiv.Perm.exists_three_partition_moved_card_ge`
- `ProbabilityTheory.iIndepFun.hasLaw_half_sum_sq_sub_of_disjoint_pairs`
- `ProbabilityTheory.iIndepFun.hasLaw_half_sum_sq_add_of_disjoint_pairs`
- `ProbabilityTheory.stdGaussian_norm_sq_sub_perm_le_le_exp`
- `ProbabilityTheory.stdGaussian_norm_sq_add_perm_le_le_exp`
- `ProbabilityTheory.stdGaussian_min_sub_add_perm_le_le_exp`
- `ProbabilityTheory.stdGaussian_norm_sq_sub_perm_le_le_exp_of_nonneg`
- `ProbabilityTheory.stdGaussian_norm_sq_add_perm_le_le_exp_of_nonneg`
- `ProbabilityTheory.stdGaussian_min_sub_add_perm_le_le_exp_of_nonneg`
- `ProbabilityTheory.permutationGaussianTail_fin_three_witness`

**Literature-linked results**

- *theorem, close match* — Balanced 3-coloring decomposition of moved points of a permutation into disjoint-pair subsets and exponential chi-squared lower-tail bounds for ‖X - π X‖² and ‖X + π X‖² in shuffled linear regression. (5 declarations; Pananjady, Wainwright & Courtade 2017)

**Sources**: [Pananjady, Wainwright & Courtade 2017](https://doi.org/10.1109/tit.2017.2776217), *Linear Regression With Shuffled Data: Statistical and Computational Limits of Permutation Recovery*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Polyhedral Selective Inference

`PaperLib.Statistics.LinearModel.PolyhedralSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/PolyhedralSelection.lean) · 55 public theorems · 10 definitions · 1,389 lines

Finite-sample conditional inference for linear contrasts of multivariate Gaussian vectors conditioned on polyhedral selection events $\{x \in \mathbb{R}^\iota : A x \le b\}$, following the polyhedral lemma and truncated-normal pivot theorem under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.polyhedralScoreCoef`, `ProbabilityTheory.polyhedralResidualVec`, `ProbabilityTheory.polyhedralResidual`: score direction $c = \Sigma \eta / \langle \eta, \Sigma \eta \rangle$ and orthogonalized residual vector $Z(x) = x - \langle \eta, x \rangle c$.
- `ProbabilityTheory.polyhedralLowerBound`, `ProbabilityTheory.polyhedralUpperBound`, `ProbabilityTheory.polyhedralOrthBound`, `ProbabilityTheory.mem_polyhedron_iff_polyhedralBounds`: extended-real truncation bounds $V^-(z), V^+(z), V^0(z)$ and the polyhedral lemma characterizing $A x \le b$ by $V^-(Z(x)) \le \langle \eta, x \rangle \le V^+(Z(x))$ and $0 \le V^0(Z(x))$.
- `ProbabilityTheory.indepFun_polyhedralResidual_inner_multivariateGaussian`, `ProbabilityTheory.cov_polyhedralResidual_inner_eq_zero`, `ProbabilityTheory.indepFun_polyhedralBounds_inner_multivariateGaussian`: independence of the residual $Z(X)$ and bound triple $(V^-(Z(X)), V^+(Z(X)), V^0(Z(X)))$ from the target contrast $\langle \eta, X \rangle$ for any positive-semidefinite covariance matrix.
- `ProbabilityTheory.cond_polyhedralLowerBound_eq_upperBound_eq_zero`, `ProbabilityTheory.ae_polyhedralLowerBound_lt_upperBound_cond`: conditional non-degeneracy $V^-(Z(X)) < V^+(Z(X))$ almost surely given the polyhedral selection event when $\Sigma$ is positive definite.
- `ProbabilityTheory.polyhedralPivotStat`, `ProbabilityTheory.polyhedralTwoSidedPValue`, `ProbabilityTheory.polyhedralPivotStat_hasLaw_uniformMeasure`, `ProbabilityTheory.polyhedralTwoSidedPValue_hasLaw_uniformMeasure`, `ProbabilityTheory.cond_real_polyhedralTwoSidedPValue_le`: truncated-normal pivot statistic, exact conditional $\mathrm{Uniform}(0, 1)$ calibration, and two-sided selective p-value uniformity.
- `ProbabilityTheory.polyhedralSelection_fin_two_witness`, `ProbabilityTheory.polyhedralSelection_eta_zero_sharpness`, `ProbabilityTheory.polyhedralSelection_degenerate_slab_sharpness`: concrete `EuclideanSpace ℝ (Fin 2)` non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Lee–Sun–Sun–Taylor polyhedral lemma rewriting {A X ≤ b} as a random interval [V⁻(Z), V⁺(Z)] for ⟨η, X⟩ independent of the score-orthogonalized residual Z(X), yielding exact conditional Uniform(0, 1) truncated-normal pivots and selective p-values. (5 declarations; Lee, Sun, Sun & Taylor 2016)

**Sources**: [Lee, Sun, Sun & Taylor 2016](https://doi.org/10.1214/15-aos1371), *Exact post-selection inference, with application to the lasso*; [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*


### Batch and Recursive Instrumental-Variables Linear Estimation

`PaperLib.Statistics.LinearModel.RecursiveIV` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/RecursiveIV.lean) · 71 public theorems · 10 definitions · 1,234 lines

Flags: 1 formalization caveat

Batch and recursive instrumental-variables (IV) linear estimation over arbitrary finite parameter index types `d` and sample index types `ι` (or sequential horizons `Fin N`), together with errors-in-variables moment decompositions, population IV identification versus ordinary least-squares endogeneity bias, single-stage Sherman--Morrison--Woodbury rank-one updates, multi-step recursive normal-equation equivalence, multi-batch continuation associativity, and the unconditional positive-definite symmetric recursive least-squares (RLS) specialization.

**Main declarations**

- `ProbabilityTheory.ivCrossMatrix`, `ProbabilityTheory.ivRhsVec`, `ProbabilityTheory.ivBatchEstimate`: empirical IV cross-matrix $\sum_{i \in \iota} g_i a_i^{\mathsf{T}}$, moment vector $\sum_{i \in \iota} b_i g_i$, and batch IV estimator $G_{\mathrm{IV}}(g, a)^{-1} r_{\mathrm{IV}}(g, b)$, with exact reduction to `ProbabilityTheory.gramMatrix` and `ProbabilityTheory.multipleOlsEstimate` when `g = a`.
- `ProbabilityTheory.sum_smul_sub_eq_zero_iff_ivCrossMatrix`, `ProbabilityTheory.ivCrossMatrix_mulVec_eq_ivRhsVec_iff`, `ProbabilityTheory.ivRhsVec_eq_add_of_errorsInVariables`, `ProbabilityTheory.ivBatchEstimate_eq_add_of_errorsInVariables`, `ProbabilityTheory.ivBatchEstimate_eq_of_errorsInVariables_orthog`: batch IV normal-equation characterization, uniqueness under `IsUnit (ivCrossMatrix g a)`, and finite-sample errors-in-variables decomposition and recovery.
- `ProbabilityTheory.integral_errorsInVariables_smul`, `ProbabilityTheory.population_iv_eq_of_errorsInVariables`, `ProbabilityTheory.population_ols_eq_add_bias_of_errorsInVariables`, `ProbabilityTheory.exists_population_iv_consistent_ols_inconsistent`: measure-theoretic population IV identification under $\int g e^{\mathsf{T}}\,\mathrm{d}\mu = 0$ and concrete probability-space separation witness where population IV recovers $\theta^{\star}$ while population OLS is strictly biased.
- `ProbabilityTheory.ivGainVec`, `ProbabilityTheory.ivCovStep`, `ProbabilityTheory.ivParamStep`, `ProbabilityTheory.isUnit_inv_add_vecMulVec_of_ne_zero`, `ProbabilityTheory.inv_add_vecMulVec_eq_ivCovStep`, `ProbabilityTheory.ivCovStep_mulVec_self`, `ProbabilityTheory.inv_add_vecMulVec_mulVec_eq_ivParamStep`, `ProbabilityTheory.iv_single_stage_residual_reg_eq`, `ProbabilityTheory.iv_single_stage_residual_reg_eq_zero_iff`: single-stage recursive IV gain, confidence update, parameter update, Sherman--Morrison precision identity, gain push-through, and exact residual-regularization equivalence.
- `ProbabilityTheory.ivRecCov`, `ProbabilityTheory.ivRecParam`, `ProbabilityTheory.IsWellPosedIVStream`, `ProbabilityTheory.inv_ivRecCov_last`, `ProbabilityTheory.iv_multi_step_residual_reg_eq`, `ProbabilityTheory.ivRecParam_last_eq_batch`, `ProbabilityTheory.ivRecCov_append_last`, `ProbabilityTheory.ivRecParam_append_last`, `ProbabilityTheory.isWellPosedIVStream_append_iff`: multi-step recursive IV trajectory on `Fin N`, exact $N$-sample regularized IV normal-equation equivalence, and multi-batch continuation associativity across `Fin.append`.
- `ProbabilityTheory.rlsObjective`, `ProbabilityTheory.posDef_ivRecCov_self`, `ProbabilityTheory.isWellPosedIVStream_self_of_posDef`, `ProbabilityTheory.rlsObjective_eq_add_quad`, `ProbabilityTheory.rlsObjective_ivRecParam_last_le`, `ProbabilityTheory.isMinOn_rlsObjective_iff_eq_ivRecParam_last`: unconditional well-posedness and strict global quadratic optimality of symmetric positive-definite RLS (`g = a`).

**Literature-linked results**

- *theorem, exact match* — Batch and sequential recursive instrumental-variables (IV) and recursive least-squares (RLS) estimation via asymmetric Sherman–Morrison rank-one matrix updates, population errors-in-variables identification, and exact batch-to-recursive equivalence. (4 declarations; Söderström & Stoica 1983; Sherman & Morrison 1950)

**Sources**: [Söderström & Stoica 1983](https://doi.org/10.1007/bfb0009019), *Instrumental Variable Methods for System Identification*; [Sherman & Morrison 1950](https://doi.org/10.1214/aoms/1177729893), *Adjustment of an Inverse Matrix Corresponding to a Change in One Element of a Given Matrix*; [Angrist & Pischke 2009](https://doi.org/10.1515/9781400829828), *Mostly Harmless Econometrics*


### Linearly Restricted Gauss–Markov Estimation Under Positive-Definite and Singular Dispersion

`PaperLib.Statistics.LinearModel.RestrictedGaussMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/RestrictedGaussMarkov.lean) · 52 public theorems · 10 definitions · 1,337 lines

This module develops the matrix-analytic and statistical theory of linearly restricted linear models under positive-definite precision matrices and general positive-semidefinite (possibly singular) dispersion matrices:

1. **Symmetric positive-semidefinite Moore–Penrose calculus** (`namespace PaperLib.Matrix`): symmetry, commutativity, positive-semidefiniteness, kernel invariance, quadratic-form kernel characterization, orthonormal spectral-factor pseudoinversion, orthogonal-complement range annihilation, and the Gram-transpose identity `Hᵀ * (H * Hᵀ).pinv * H * Hᵀ = Hᵀ`.
2. **Khatri–Rao positive-definite nullspace identity and closed-form restricted update** (`namespace PaperLib.ProbabilityTheory`): `restrictedUpdate`, the Khatri–Rao nullspace precision identity `N * (Nᵀ * C * N)⁻¹ * Nᵀ = C⁻¹ - C⁻¹ * Rᵀ * (R * C⁻¹ * Rᵀ)⁻¹ * R * C⁻¹`, and equivalence with nullspace reparametrization.
3. **Rao–Haupt–Oberhofer restricted singular-dispersion BAUE theory** (`namespace PaperLib.ProbabilityTheory`): `singularInfoMatrix`, `restrictedReducedMatrix`, `restrictedSingularGain`, `restrictedSingularEstimate`, positive definiteness of the reduced information matrix under joint identifiability, projected normal equations and Lagrangian KKT saddle-point solvability, Loewner minimum-dispersion optimality, and complete affine characterization of best affine unbiased estimators (BAUE).

**Main definitions**

- `PaperLib.ProbabilityTheory.restrictedUpdate`: closed-form linearly restricted least-squares update enforcing `R *ᵥ β = r` from an unrestricted estimate under normal matrix `C`.
- `PaperLib.ProbabilityTheory.singularInfoMatrix`: singular-dispersion generalized information matrix `Xᵀ * Ω.pinv * X`.
- `PaperLib.ProbabilityTheory.restrictedReducedMatrix`: reduced singular-dispersion information matrix `Nᵀ * singularInfoMatrix X Ω * N`.
- `PaperLib.ProbabilityTheory.restrictedSingularGain`: canonical linear gain matrix `N * (restrictedReducedMatrix X Ω N)⁻¹ * Nᵀ * Xᵀ * Ω.pinv`.
- `PaperLib.ProbabilityTheory.restrictedSingularEstimate`: restricted singular-dispersion Gauss–Markov affine estimator.

**Main results**

- `PaperLib.Matrix.IsSymm.pinv`, `PaperLib.Matrix.IsSymm.pinv_transpose`, `PaperLib.Matrix.IsSymm.mul_pinv_comm`, `PaperLib.Matrix.PosSemidef.pinv_posSemidef`, `PaperLib.Matrix.IsSymm.pinv_mulVec_eq_zero_iff`, `PaperLib.Matrix.PosSemidef.dotProduct_pinv_mulVec_eq_zero_iff`, `PaperLib.Matrix.pinv_spectral_factor`, `PaperLib.Matrix.pinv_spectral_factor_of_pos`, `PaperLib.Matrix.IsSymm.one_sub_mul_pinv_mul_eq_zero`, `PaperLib.Matrix.IsSymm.mul_pinv_mul_eq_self`, `PaperLib.Matrix.transpose_mul_pinv_self_mul_transpose`: symmetric positive-semidefinite Moore–Penrose pseudoinverse calculus.
- `PaperLib.ProbabilityTheory.posDef_quad_inv`, `PaperLib.ProbabilityTheory.isUnit_quad_inv`, `PaperLib.ProbabilityTheory.mulVec_restrictedUpdate`, `PaperLib.ProbabilityTheory.posDef_transpose_mul_posDef_mul`, `PaperLib.ProbabilityTheory.isUnit_transpose_mul_posDef_mul`, `PaperLib.ProbabilityTheory.khatri_rao_nullspace_inv`, `PaperLib.ProbabilityTheory.restrictedUpdate_eq_reparam`, `PaperLib.ProbabilityTheory.restrictedUpdate_eq_reparam_pinv`: Khatri–Rao nullspace precision identity and reparametrization equivalence for linearly restricted weighted least squares.
- `PaperLib.ProbabilityTheory.posDef_restrictedReducedMatrix`, `PaperLib.ProbabilityTheory.eq_of_restricted_projected_normal_eq`, `PaperLib.ProbabilityTheory.isUnit_restrictedReducedMatrix`, `PaperLib.ProbabilityTheory.restrictedSingularGain_mul_design_mul`, `PaperLib.ProbabilityTheory.restrictedSingularGain_mul_disp_mul_transpose`, `PaperLib.ProbabilityTheory.mul_disp_restrictedSingularGain_transpose`, `PaperLib.ProbabilityTheory.cov_sub_restrictedSingular_eq`, `PaperLib.ProbabilityTheory.posSemidef_cov_sub_restrictedSingular`, `PaperLib.ProbabilityTheory.le_loewner_restrictedSingular`, `PaperLib.ProbabilityTheory.eq_cov_restrictedSingular_iff_exists_matrix`, `PaperLib.ProbabilityTheory.restrictedSingularEstimate_solves`, `PaperLib.ProbabilityTheory.restrictedSingularEstimate_unique`, `PaperLib.ProbabilityTheory.eq_restrictedSingularEstimate_iff`, `PaperLib.ProbabilityTheory.restrictedSingularEstimate_congr_betaStar`, `PaperLib.ProbabilityTheory.restrictedSingularEstimate_lagrangian`, `PaperLib.ProbabilityTheory.restrictedSingularEstimate_sub_true`, `PaperLib.ProbabilityTheory.restrictedSingularEstimate_noiseless`, `PaperLib.ProbabilityTheory.baue_affine_representation_iff`, `PaperLib.ProbabilityTheory.restrictedSingularGain_add_mul_transpose_eval_eq`, `PaperLib.ProbabilityTheory.baue_eval_eq_restrictedSingularEstimate`: Rao–Haupt–Oberhofer restricted singular-dispersion Gauss–Markov optimality, saddle-point characterization, and complete BAUE affine representation theory.
- This module also includes concrete collinear `3 × 2` rank-1 design and `3 × 3` rank-2 singular positive-semidefinite dispersion examples illustrating reduced-matrix positive definiteness, noiseless recovery, and off-hyperplane separation of BAUE representations.

**Literature-linked results**

- *theorem, exact match* — Khatri-Rao nullspace inverse identity, reparameterization equivalence, Loewner-order covariance optimality, uniqueness, Lagrangian characterization, and BAUE equivalence under singular dispersion. (9 declarations; Rao 1973)

**Sources**: [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*; [Aitken 1936](https://doi.org/10.1017/s0370164600014346), *IV.—On Least Squares and Linear Combination of Observations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Multivariate Ridge Regression with Unpenalized Intercept

`PaperLib.Statistics.LinearModel.RidgeRegression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/RidgeRegression.lean) · 35 public theorems · 6 definitions · 1,187 lines

Finite-dimensional multivariate ridge regression with an unpenalized intercept term for a real design matrix `X : Matrix ι κ ℝ`, response vector `y : ι → ℝ`, and ridge regularization parameter `lam : ℝ` over arbitrary finite observation and predictor index types `[Fintype ι]` and `[Fintype κ]`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.colMeans`, `PaperLib.ProbabilityTheory.centerMatrixCols`: columnwise empirical means and column-centered design matrix `X - 1 * colMeans(X)ᵀ`.
- `PaperLib.ProbabilityTheory.ridgeInterceptObjective`, `PaperLib.ProbabilityTheory.IsRidgeInterceptStationary`: mean-squared-error plus $\ell_2$-penalized ridge objective with unpenalized intercept and its first-order stationarity system.
- `PaperLib.ProbabilityTheory.ridgeInterceptWeights`, `PaperLib.ProbabilityTheory.ridgeInterceptBias`: closed-form ridge weight vector and intercept via `Matrix.tikhonovMatrix` on the centered design matrix.

**Main results**

- `PaperLib.ProbabilityTheory.ridgeInterceptObjective_eq_tikhonovObjective_add_sq`, `PaperLib.ProbabilityTheory.isMinOn_ridgeInterceptObjective_iff_eq`, `PaperLib.ProbabilityTheory.isRidgeInterceptStationary_iff_eq`, `PaperLib.ProbabilityTheory.isMinOn_ridgeInterceptObjective_iff_isRidgeInterceptStationary`: exact centering decomposition, global optimality characterization, and KKT stationarity equivalence.
- `PaperLib.ProbabilityTheory.norm_ridgeInterceptWeights_le_centerVec`, `PaperLib.ProbabilityTheory.norm_ridgeInterceptWeights_le_raw`, `PaperLib.ProbabilityTheory.abs_ridgeInterceptBias_sub_sampleMean_le`: unconditional $\ell_2$ norm bound for the ridge weights and Cauchy--Schwarz deviation bound for the unpenalized intercept.
- `PaperLib.Matrix.l2_opNorm_tikhonovMatrix_le_of_sqrt_le_min_singularValue`, `PaperLib.ProbabilityTheory.norm_ridgeInterceptWeights_le_of_sqrt_le_min_singularValue`: singular-value decomposition (SVD) operator-norm bound $\sigma_{\min} / (\sigma_{\min}^2 + \mu)$ when $\sqrt{\mu} \le \sigma_{\min}$.
- `PaperLib.ProbabilityTheory.dotProduct_gramMatrix_centerMatrixCols_fromRows_le`, `PaperLib.ProbabilityTheory.singularValue_last_centerMatrixCols_le_fromRows`: Loewner quadratic-form monotonicity and Weyl smallest-singular-value monotonicity under row augmentation.
- `PaperLib.ProbabilityTheory.exists_ridgeIntercept_uncentered_witness_fin2`, `PaperLib.ProbabilityTheory.exists_ridgeIntercept_small_singularValue_sharpness_fin1`: concrete low-dimensional examples illustrating the uncentered intercept shift and the $\sqrt{\mu} \le \sigma_{\min}$ regime.

**Literature-linked results**

- *theorem, exact match* — Ridge regression with unpenalized intercept via column-centering decoupling, stationary KKT characterization, L2 shrinkage bounds, and singular-value operator-norm stability. (4 declarations; Hoerl & Kennard 1970; Marquardt 1970)

**Sources**: [Hoerl & Kennard 1970](https://doi.org/10.1080/00401706.1970.10488634), *Ridge Regression: Biased Estimation for Nonorthogonal Problems*; [Marquardt 1970](https://doi.org/10.1080/00401706.1970.10488699), *Generalized Inverses, Ridge Regression, Biased Linear Estimation, and Nonlinear Estimation*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*


### Heteroskedasticity-Consistent Sandwich Covariance, Leverage Scores, and Treatment-Interaction OLS

`PaperLib.Statistics.LinearModel.RobustVariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/RobustVariance.lean) · 91 public theorems · 23 definitions · 1,359 lines

Finite-sample matrix algebra for ordinary least squares leverage scores (`olsLeverage`, defined on the canonical projection hat matrix `olsHatMatrix` from `FrischWaughLovell`), Eicker--Huber--White and leverage-adjusted HC$m$ ($m \in \mathbb{N}$, corresponding to EHW/HC0 at $m = 0$, HC2 at $m = 1$, and HC3 at $m = 2$) sandwich covariance and cross-covariance matrices (`hcWeight`, `hcMeatMatrix`, `hcCrossCovMatrix`, `hcCovMatrix`), Loewner and diagonal comparisons between HC$m$ and EHW, treatment-covariate interaction regression (`interactionDesign`, `armDesign`, `armOlsSlope`, `armOlsIntercept`) with exact arm-wise OLS block equivalence and sample-covariance identities, $2 \times 2$ binary-treatment sandwich inversion, and matrix resolvent-sandwich perturbation identities.

**Main declarations**

- `ProbabilityTheory.olsLeverage`, `ProbabilityTheory.olsHatMatrix_mul_design`, `ProbabilityTheory.olsLeverage_eq_sum_sq`, `ProbabilityTheory.olsLeverage_nonneg`, `ProbabilityTheory.olsLeverage_le_one`, `ProbabilityTheory.olsLeverage_eq_quadForm`, `ProbabilityTheory.sum_olsLeverage`: OLS leverage scores on `olsHatMatrix`, sum-of-squares identity, bounds $0 \le h_i \le 1$, quadratic form, and full-rank trace identity.
- `ProbabilityTheory.hcWeight`, `ProbabilityTheory.hcMeatMatrix`, `ProbabilityTheory.hcCrossCovMatrix`, `ProbabilityTheory.hcCovMatrix`, `ProbabilityTheory.hcCrossCovMatrix_symm_arg`, `ProbabilityTheory.hcCovMatrix_isSymm`, `ProbabilityTheory.hcCovMatrix_sub_smul`, `ProbabilityTheory.hcCovMatrix_quadForm_eq`, `ProbabilityTheory.posSemidef_hcCovMatrix`, `ProbabilityTheory.hcCovMatrix_diag_nonneg`, `ProbabilityTheory.hcCovMatrix_diag_nonneg_of_sub_smul`, `ProbabilityTheory.sq_hcCrossCovMatrix_diag_le`, `ProbabilityTheory.posSemidef_hcCovMatrix_sub_ehw`, `ProbabilityTheory.hcCovMatrix_diag_ge_ehw`, `ProbabilityTheory.hcCovMatrix_diag_sub_ehw_le`: HC$m$ leverage weights, sandwich covariance and cross-covariance matrices, quadratic expansion, positive semidefiniteness, diagonal Cauchy--Schwarz bound, and Loewner/diagonal comparison against EHW.
- `ProbabilityTheory.ArmIdx`, `ProbabilityTheory.olsArmSet`, `ProbabilityTheory.olsArmMean`, `ProbabilityTheory.armMeanX`, `ProbabilityTheory.armOutcomeVar`, `ProbabilityTheory.armCovariateCov`, `ProbabilityTheory.armCrossCov`, `ProbabilityTheory.armDesign`, `ProbabilityTheory.armOlsSlope`, `ProbabilityTheory.armOlsIntercept`, `ProbabilityTheory.armSlopeAdjusted`, `ProbabilityTheory.interactionDesign`, `ProbabilityTheory.isUnit_det_gramMatrix_interactionDesign_iff`, `ProbabilityTheory.multipleOlsEstimate_interactionDesign_treatment`, `ProbabilityTheory.multipleOlsResidual_interactionDesign_eq`, `ProbabilityTheory.sum_sq_multipleOlsResidual_interactionDesign_olsArmSet`, `ProbabilityTheory.olsLeverage_interactionDesign_eq`: treatment-interaction design matrix $(1, Z_i, x_i, Z_i x_i)$, arm-wise OLS equivalence, Lin's covariate-adjusted treatment estimator, and within-arm residual and leverage coincidence.
- `ProbabilityTheory.isUnit_det_gramMatrix_armDesign_iff_cov`, `ProbabilityTheory.isUnit_det_gramMatrix_armDesign_of_cov`, `ProbabilityTheory.armOlsSlope_eq_cov_inv_mulVec`, `ProbabilityTheory.sum_sq_armSlopeAdjusted_eq`, `ProbabilityTheory.sum_sq_armSlopeAdjusted_le`, `ProbabilityTheory.armCrossCov_dotProduct_cov_inv_le`: within-arm Frisch--Waugh--Lovell sample covariance slope formula, residual variance decomposition, and Pythagorean inequalities.
- `ProbabilityTheory.treatmentGramBlock`, `ProbabilityTheory.treatmentMeatBlock`, `ProbabilityTheory.treatmentGramBlock_inv_mul_meatBlock_apply_one`, `ProbabilityTheory.treatmentSandwichBlock_apply_one`, `ProbabilityTheory.nonsing_inv_sub_nonsing_inv`, `ProbabilityTheory.inv_sandwich_sub_inv_sandwich`, `ProbabilityTheory.hcCovMatrix_sub_sandwich`, `ProbabilityTheory.robustVariance_fin_six_interaction_witness`: $2 \times 2$ binary-treatment sandwich $(1, 1)$ identity, nonsingular resolvent difference, three-term sandwich perturbation, and concrete `Fin 6` non-vacuity witness.

**Literature-linked results**

- *theorem, exact match* — Leverage-adjusted heteroskedasticity-consistent covariance estimators HC0/HC1/HC2/HC3, leverage bounds 0 ≤ h_i ≤ 1 and ∑ h_i = p, and Loewner dominance over Eicker–Huber–White HC0. (5 declarations; MacKinnon & White 1985; White 1980)
- *theorem, exact match* — Lin's (2013) fully interacted treatment-covariate OLS estimator, exact armwise slope/intercept decomposition, and sandwich variance comparison in randomized experiments. (3 declarations; Lin 2013)

**Sources**: [MacKinnon & White 1985](https://doi.org/10.1016/0304-4076(85)90158-7), *Some heteroskedasticity-consistent covariance matrix estimators with improved finite sample properties*; [White 1980](https://doi.org/10.2307/1912934), *A Heteroskedasticity-Consistent Covariance Matrix Estimator and a Direct Test for Heteroskedasticity*; [Lin 2013](https://doi.org/10.1214/12-aoas583), *Agnostic notes on regression adjustments to experimental data: Reexamining Freedman’s critique*; [Angrist & Pischke 2009](https://doi.org/10.1515/9781400829828), *Mostly Harmless Econometrics*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*


### Population Best Linear Prediction, Sample OLS Consistency, and White's Sandwich Asymptotics

`PaperLib.Statistics.LinearModel.SandwichAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/SandwichAsymptotics.lean) · 40 public theorems · 11 definitions · 1,464 lines

Flags: 1 formalization caveat

This module develops population best linear prediction in `EuclideanSpace ℝ ι`, strong consistency and Bahadur linearization of sample multivariate OLS on i.i.d. sequences, White's (1980) heteroskedasticity-consistent sandwich central limit theorem, and reusable multivariate Slutsky and independent Gaussian addition helpers across varying probability spaces:

1. **Population best linear prediction**: `ProbabilityTheory.popCrossMomentVec`, `ProbabilityTheory.bestLinearPredictor`, `ProbabilityTheory.bestLinearResidual`, and `ProbabilityTheory.bestLinearObj`, together with positive-definiteness vs. determinant-unit equivalence (`ProbabilityTheory.popSecondMomentMatrix_posDef_iff_isUnit_det`), population normal equations, residual orthogonality, global mean-squared-error optimality and uniqueness (`ProbabilityTheory.isMinOn_bestLinearObj_iff_eq_bestLinearPredictor`), and linearity/invariance (`ProbabilityTheory.bestLinearPredictor_add`, `ProbabilityTheory.bestLinearPredictor_smul`, `ProbabilityTheory.bestLinearPredictor_inner_add`).
2. **Sample OLS on i.i.d. sequences & White's (1980) sandwich asymptotics**: `ProbabilityTheory.sampleDesignMatrix`, `ProbabilityTheory.sampleGramAvg`, `ProbabilityTheory.sampleCrossAvg`, and `ProbabilityTheory.sampleOlsEstimate`, strong laws for the empirical Gram and cross-moment averages, strong consistency of sample OLS (`ProbabilityTheory.ae_tendsto_sampleOlsEstimate`), Bahadur asymptotic linearity (`ProbabilityTheory.tendsto_prob_bahadur_sampleOlsEstimate`), and White's sandwich CLT (`ProbabilityTheory.tendstoInDistribution_sampleOlsEstimate_multivariateGaussian`).
3. **Reusable multivariate asymptotic helpers**: characteristic-function addition of independent asymptotically Gaussian sequences (`ProbabilityTheory.tendstoInDistribution_add_of_indepFun_multivariateGaussian`), product-to-zero in probability (`ProbabilityTheory.tendsto_prob_norm_smul_tendstoInDistribution_zero`, `ProbabilityTheory.tendsto_prob_toEuclideanLin_sub_zero`), and matrix-inversion Slutsky transfer in probability (`ProbabilityTheory.tendsto_prob_matrix_inv_of_tendsto_prob`).
4. **Non-vacuity witness**: `ProbabilityTheory.exists_whiteSandwich_witness` on `EuclideanSpace ℝ (Fin 2)` using a non-diagonal regressor second-moment matrix and a nonlinear, heteroskedastic response distribution.

**Main declarations**

- `ProbabilityTheory.popCrossMomentVec`, `ProbabilityTheory.bestLinearPredictor`, `ProbabilityTheory.bestLinearResidual`, `ProbabilityTheory.bestLinearObj`, `ProbabilityTheory.popSecondMomentMatrix_posDef_iff_isUnit_det`, `ProbabilityTheory.secondMomentMatrix_mulVec_bestLinearPredictor`, `ProbabilityTheory.integral_mul_bestLinearResidual_eq_zero`, `ProbabilityTheory.integral_inner_bestLinearResidual_eq_zero`, `ProbabilityTheory.integral_bestLinearResidual_smul_eq_zero`, `ProbabilityTheory.bestLinearObj_eq_add_of_normalEq`, `ProbabilityTheory.isMinOn_bestLinearObj_iff_eq_bestLinearPredictor`, `ProbabilityTheory.bestLinearPredictor_add`, `ProbabilityTheory.bestLinearPredictor_smul`, `ProbabilityTheory.bestLinearPredictor_inner_add`.
- `ProbabilityTheory.sampleDesignMatrix`, `ProbabilityTheory.sampleGramAvg`, `ProbabilityTheory.sampleCrossAvg`, `ProbabilityTheory.sampleOlsEstimate`, `ProbabilityTheory.ae_tendsto_sampleGramAvg`, `ProbabilityTheory.ae_tendsto_sampleCrossAvg`, `ProbabilityTheory.ae_tendsto_sampleOlsEstimate`, `ProbabilityTheory.tendsto_prob_bahadur_sampleOlsEstimate`, `ProbabilityTheory.tendstoInDistribution_sampleOlsEstimate_multivariateGaussian`.
- `ProbabilityTheory.tendstoInDistribution_add_of_indepFun_multivariateGaussian`, `ProbabilityTheory.tendsto_prob_norm_smul_tendstoInDistribution_zero`, `ProbabilityTheory.tendsto_prob_toEuclideanLin_sub_zero`, `ProbabilityTheory.tendsto_prob_matrix_inv_of_tendsto_prob`.
- `ProbabilityTheory.exists_whiteSandwich_witness`.

**Literature-linked results**

- *theorem, exact match* — Misspecification-lean population best linear predictor θ₀ = E[U Uᵀ]⁻¹ E[U W], residual orthogonality E[U e] = 0, Bahadur linear representation, and asymptotic normality √n(θ̂_n - θ₀) ⇒ N(0, Q⁻¹ Ω Q⁻¹). (4 declarations; White 1980; Huber 1967; Eicker 1967)

**Sources**: [White 1980](https://doi.org/10.2307/1912934), *A Heteroskedasticity-Consistent Covariance Matrix Estimator and a Direct Test for Heteroskedasticity*; [Huber 1967](https://openalex.org/W2099756352), *The behavior of maximum likelihood estimates under nonstandard conditions*; [Eicker 1967](https://openalex.org/W1895111254), *Limit Theorems for Regressions with Unequal and Dependent Errors*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Angrist & Pischke 2009](https://doi.org/10.1515/9781400829828), *Mostly Harmless Econometrics*


### Simple Ordinary Least Squares, One-Way Fixed Effects, and Forecast Error Metrics

`PaperLib.Statistics.LinearModel.SimpleOLS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/SimpleOLS.lean) · 100 public theorems · 21 definitions · 1,112 lines

Flags: 2 formalization caveats

Finite-sample simple ordinary least squares (OLS), one-way group fixed-effects OLS via the Frisch--Waugh--Lovell within-group demeaning theorem, and finite-sample forecast accuracy metrics over arbitrary finite index types `[Fintype ι]`, built directly on top of `ProbabilityTheory.sampleMean`, `ProbabilityTheory.centerVec`, `ProbabilityTheory.sampleVariance`, `ProbabilityTheory.sampleCovariance`, `ProbabilityTheory.empiricalCorrelation`, `PaperLib.Statistics.sampleRMSE`, `Statistics.residualSumSquares`, `Statistics.totalSumSquares`, and `Statistics.varianceAccountedFor`.

**Main declarations**

- `ProbabilityTheory.olsSlope`, `ProbabilityTheory.olsIntercept`, `ProbabilityTheory.olsPredict`, `ProbabilityTheory.olsFitted`, `ProbabilityTheory.olsResidual`, `ProbabilityTheory.olsRSS`, `ProbabilityTheory.olsTSS`, `ProbabilityTheory.olsR2`: simple OLS estimator, fitted values, residuals, residual/total sums of squares, and coefficient of determination, with exact bridges to `Statistics.residualSumSquares`, `Statistics.totalSumSquares`, and `Statistics.varianceAccountedFor`.
- `ProbabilityTheory.sum_olsResidual`, `ProbabilityTheory.sum_mul_olsResidual`, `ProbabilityTheory.sum_olsFitted_mul_olsResidual`, `ProbabilityTheory.olsTSS_eq_sum_sq_fitted_add_olsRSS`: OLS normal equations and Pythagorean $\mathrm{TSS} = \mathrm{SSR} + \mathrm{SSE}$ decomposition.
- `ProbabilityTheory.olsRSS_le_sum_sq_affine`, `ProbabilityTheory.olsRSS_eq_sum_sq_affine_iff`: global least-squares optimality of `(olsIntercept x y, olsSlope x y)` with exact uniqueness characterization under `0 < sampleVariance x`.
- `ProbabilityTheory.olsR2_eq_sq_empiricalCorrelation`, `ProbabilityTheory.olsR2_nonneg`, `ProbabilityTheory.olsR2_le_one`, `ProbabilityTheory.olsSlope_neg_iff_empiricalCorrelation_neg`: exact $R^2 = r^2$ identity, $[0, 1]$ bounds, and slope--correlation sign equivalence.
- `ProbabilityTheory.olsSlope_affine_predictor`, `ProbabilityTheory.olsFitted_affine_predictor`, `ProbabilityTheory.olsResidual_affine_predictor`, `ProbabilityTheory.olsRSS_affine_predictor`, `ProbabilityTheory.olsR2_affine_predictor`, `ProbabilityTheory.olsPredict_affine_predictor`: affine predictor-rescaling equivariance and invariance.
- `ProbabilityTheory.olsResidualVar`, `ProbabilityTheory.olsSlopeSE`, `ProbabilityTheory.olsPredSE`, `ProbabilityTheory.olsPredSE_affine_predictor`: unbiased-df residual variance, slope standard error, prediction standard error, and affine invariance.
- `ProbabilityTheory.groupMean`, `ProbabilityTheory.withinGroupDemean`, `ProbabilityTheory.fixedEffectsSlope`, `ProbabilityTheory.fixedEffectsIntercept`, `ProbabilityTheory.fixedEffectsFitted`, `ProbabilityTheory.fixedEffectsResidual`, `ProbabilityTheory.fixedEffectsRSS`, `ProbabilityTheory.fixedEffectsR2`: one-way group fixed-effects OLS, Frisch--Waugh--Lovell normal equations, global least-squares optimality (`ProbabilityTheory.fixedEffectsRSS_le_sum_sq`), and pooled-OLS dominance (`ProbabilityTheory.fixedEffectsRSS_le_olsRSS`, `ProbabilityTheory.olsR2_le_fixedEffectsR2`).
- `ProbabilityTheory.sampleMAE`, `ProbabilityTheory.sampleMAE_le_sampleRMSE`, `ProbabilityTheory.sampleMAE_eq_zero_iff`, `ProbabilityTheory.relativeMAEReduction`: finite-sample mean absolute error, Cauchy--Schwarz $\mathrm{MAE} \le \mathrm{RMSE}$, and relative MAE reduction.
- `ProbabilityTheory.ols_fin_three_perfect_fit`, `ProbabilityTheory.ols_fin_three_zero_slope`, `ProbabilityTheory.ols_fin_three_noisy_fit`, `ProbabilityTheory.exists_fixedEffectsR2_gt_olsR2`: concrete `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Simple linear regression slope and intercept, residual orthogonality, TSS = ESS + RSS decomposition, identity R² = r_{xy}², slope and prediction standard errors, and MAE ≤ RMSE inequality. (3 declarations; Seber & Lee 2003; Wasserman 2004)
- *theorem, exact match* — One-way group fixed-effects linear regression via within-group demeaning, FWL residual equivalence, and monotonic R² improvement over pooled simple OLS. (2 declarations; Angrist & Pischke 2009)

**Sources**: [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Angrist & Pischke 2009](https://doi.org/10.1515/9781400829828), *Mostly Harmless Econometrics*


### Spherical Cosine-Angle Laws and Subspace Energy-Ratio Bounds

`PaperLib.Statistics.LinearModel.SphericalAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/SphericalAngle.lean) · 31 public theorems · 1 definitions · 1,318 lines

Flags: 1 formalization caveat

Algebraic API, exact Beta distributions, spherical-cap tail inequalities, mutual independence of pairwise Gaussian angles, planar $d = 2$ sharpness, and Gaussian subspace energy-ratio tail bounds for standard isotropic Gaussian vectors $U \sim \mathcal{N}(0, I_E)$ on finite-dimensional real inner product spaces.

**Main declarations**

- `ProbabilityTheory.cosSqAngle`, `ProbabilityTheory.cosSqAngle_def`, `ProbabilityTheory.cosSqAngle_comm`, `ProbabilityTheory.cosSqAngle_nonneg`, `ProbabilityTheory.cosSqAngle_le_one`, `ProbabilityTheory.cosSqAngle_self`, `ProbabilityTheory.cosSqAngle_smul_left`, `ProbabilityTheory.cosSqAngle_smul_right`, `ProbabilityTheory.norm_sq_starProjection_span_singleton`, `ProbabilityTheory.cosSqAngle_eq_norm_sq_starProjection_div`: squared cosine of the angle between two vectors and its exact relation to rank-one orthogonal projections.
- `ProbabilityTheory.HasLaw.cosSqAngle_stdGaussian_right`, `ProbabilityTheory.HasLaw.cosSqAngle_stdGaussian_left`, `ProbabilityTheory.HasLaw.cosSqAngle_of_indep_stdGaussian`: exact $\mathrm{Beta}(1/2, (d - 1)/2)$ law of squared cosine angles.
- `ProbabilityTheory.HasLaw.measureReal_cosSqAngle_ge_le`, `ProbabilityTheory.HasLaw.measureReal_cosSqAngle_starProjection_ge_le`: unconditional $\arccos$ upper tail bound for fixed and subspace-projected Gaussian cosine angles.
- `ProbabilityTheory.HasLaw.indepFun_cosSqAngle_stdGaussian`, `ProbabilityTheory.HasLaw.iIndepFun_cosSqAngle_stdGaussian`, `ProbabilityTheory.HasLaw.measureReal_cosSqAngle_gt_eq_two_div_pi_mul_arcsin`, `ProbabilityTheory.HasLaw.two_div_pi_mul_le_measureReal_cosSqAngle_gt_of_indep`, `ProbabilityTheory.HasLaw.lt_measureReal_cosSqAngle_gt_of_indep`, `ProbabilityTheory.HasLaw.measureReal_cosSqAngle_gt_ge_of_indep`, `ProbabilityTheory.HasLaw.measureReal_forall_cosSqAngle_le_le_of_iIndepFun`: angle independence and spherical-cap alignment lower bounds (with exact planar formula and $d \ge 3$ sharp bounds).
- `ProbabilityTheory.HasLaw.measureReal_norm_sq_starProjection_div_ge_le_half_finrank_orthogonal`, `ProbabilityTheory.HasLaw.measureReal_norm_sq_starProjection_div_ge_le`: Gaussian subspace energy-ratio upper tail bounds for $4 < \dim K^\perp$ and $0 < \gamma \le 3 / 5$.
- `ProbabilityTheory.measureReal_cosSqAngle_gt_fin_two_half_lt`, `ProbabilityTheory.sphericalAngle_fin_six_witness`: planar $d = 2$ sharpness witness and concrete `EuclideanSpace ℝ (Fin 6)` non-vacuity witness.

**Literature-linked results**

- *theorem, exact match* — Beta(1/2, (d-1)/2) distribution of squared cosine angles for isotropic Gaussian vectors, polar independence from norm, exact planar (2/π) arcsin √t law, and Beta(k/2, (d-k)/2) subspace-projection ratio bounds. (5 declarations; Muirhead 1982; Pananjady, Wainwright & Courtade 2017)

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Pananjady, Wainwright & Courtade 2017](https://doi.org/10.1109/tit.2017.2776217), *Linear Regression With Shuffled Data: Statistical and Computational Limits of Permutation Recovery*; [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*


### Student-t Critical Values, Gaussian Limits, and Tail Bounds

`PaperLib.Statistics.LinearModel.StudentTCritical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/LinearModel/StudentTCritical.lean) · 30 public theorems · 6 definitions · 973 lines

Two-sided critical quantile thresholds for Student's $t$-distribution (`studentTCritical`) and the standard normal distribution (`normalCritical`), their positivity, strict anti-monotonicity in the significance level $\alpha$, Bonferroni multiple-testing comparisons, exact two-sided rejection and coverage probabilities, pointwise Gaussian limits as the degrees of freedom $\nu \to \infty$, and explicit rational enclosures at the classical $\alpha = 1 / 20$ ($5\%$) significance level.

**Main declarations**

- `ProbabilityTheory.studentTCritical`, `ProbabilityTheory.normalCritical`: two-sided critical quantiles $t^*_{\alpha, \nu} = F_{t_\nu}^{-1}(1 - \alpha / 2)$ and $z^*_\alpha = \Phi^{-1}(1 - \alpha / 2)$, with `_def`, `_apply`, `studentTCritical_one`, and `normalCritical_one` APIs.
- `ProbabilityTheory.studentTCritical_pos`, `ProbabilityTheory.normalCritical_pos`, `ProbabilityTheory.strictAntiOn_studentTCritical`, `ProbabilityTheory.strictAntiOn_normalCritical`, `ProbabilityTheory.studentTCritical_bonferroni_lt`, `ProbabilityTheory.normalCritical_bonferroni_lt`: positivity on $\alpha \in (0, 1)$, strict anti-monotonicity on $\alpha \in (0, 2)$, and strict Bonferroni threshold inflation for $k > 1$.
- `ProbabilityTheory.measureReal_studentTCritical_lt_abs`, `ProbabilityTheory.measureReal_abs_le_studentTCritical`, `ProbabilityTheory.HasLaw.measureReal_studentTCritical_lt_abs`, `ProbabilityTheory.HasLaw.measureReal_abs_le_studentTCritical`, `ProbabilityTheory.HasLaw.measureReal_normalCritical_lt_abs`, `ProbabilityTheory.HasLaw.measureReal_abs_le_normalCritical`: exact two-sided rejection probability $\alpha$ and central coverage probability $1 - \alpha$.
- `ProbabilityTheory.tendsto_studentTPDFReal_atTop`, `ProbabilityTheory.tendsto_cdf_studentTMeasure_atTop`, `ProbabilityTheory.tendsto_quantile_studentTMeasure_atTop`, `ProbabilityTheory.tendsto_studentTCritical_atTop`, `ProbabilityTheory.tendsto_studentTCritical_nat_sub_one`: pointwise convergence of the Student-$t$ density, cumulative distribution function, interior quantiles, and two-sided critical values to their standard Gaussian counterparts as $\nu \to \infty$.
- `ProbabilityTheory.normalCritical_one_twentieth_mem_Ioo`, `ProbabilityTheory.studentTCritical_one_twentieth_mem_Ioo_of_ge`, `ProbabilityTheory.studentTCritical_one_twentieth_nat_sub_one_mem_Ioo`: tight rational enclosures $z^*_{1/20} \in (1959/1000, 1961/1000)$ and, for all $\nu \ge 999$, $t^*_{1/20, \nu} \in (1959/1000, 1964/1000)$.

**Literature-linked results**

- *theorem, close match* — Two-sided Student-t and standard normal upper critical quantiles, strict monotonicity, Bonferroni ordering, exact coverage P(|T| ≤ t_{ν, α/2}) = 1 - α, and convergence t_{ν, α/2} → z_{α/2} as ν → ∞. (6 declarations; Gosset 1908; van der Vaart 1998)

**Sources**: [Gosset 1908](https://doi.org/10.1093/biomet/6.1.1), *THE PROBABLE ERROR OF A MEAN*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*


