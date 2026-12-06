# Generalized Linear

Area `PaperLib.Statistics.GeneralizedLinear` of DeepMind's PaperLib: 10 modules, 482 public theorems, 91 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryChoice` | 55 | Binary Logistic Choice, Bernoulli Log-Likelihood Convexity, and Ridge Regularization |
| `BregmanL2IsotonicConeInterop/BregmanIsotonicBridge` | 26 | Pointwise Bregman Divergence, Canonical GLM Deviance, and Continuous $L^2((0, 1))$ Isotonic Bridge |
| `CanonicalLinkDeviance/BartlettFisherOrthogonality` | 55 | Bartlett Identities, Fisher Scoring, and Deviance Residual Orthogonality |
| `CanonicalLinkDeviance/BregmanDevianceCoercivity` | 56 | Legendre-Bregman Deviance and Canonical-Link MLE Coercivity |
| `Core/CanonicalLinkFisher` | 70 | Canonical-Link Generalized Linear Models: Score, Fisher Information, and IRLS |
| `Core/LogisticPoissonDeviance` | 37 | Canonical-Link GLM Deviance, Bregman Divergence, Logistic and Poisson Models |
| `LogisticLink` | 40 | Logistic Inverse Link, PQL Weight Cancellation, and Hat-Matrix Recursion |
| `LogisticNormalGridInterop/LogisticGridBridge` | 35 | Logistic-Normal Simplex Link, Grid Rounding, Stability, and Pooled Mediant Bounds |
| `LogisticRegression` | 83 | Bayesian Binary Logistic Regression, Gaussian Generative Classification, and Softmax Regression |
| `PosteriorCurvature` | 25 | Stratified Mixed-Model Pseudo-Fisher Information and Posterior Curvature |

### Binary Logistic Choice, Bernoulli Log-Likelihood Convexity, and Ridge Regularization

`PaperLib.Statistics.GeneralizedLinear.BinaryChoice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GeneralizedLinear/BinaryChoice.lean) · 55 public theorems · 3 definitions · 861 lines

This module develops foundational convex-analytic and statistical properties of binary logistic choice models and ridge-penalized empirical Bernoulli risk over real inner product spaces:

1. **Binary logit log-odds and scalarization parameterization**: exact log-odds shift and symmetry formulas for `Real.sigmoid`, characterization of vanishing additive offsets, and a two-weight scale-and-convex-combination factorization of linear differences.
2. **Bernoulli negative log-likelihood (`PaperLib.ProbabilityTheory.bernoulliNLL`)**: exact equivalence with `-y * η + Real.log (1 + Real.exp η)` and `Finset.logSumExp`, strict positivity on `y ∈ Set.Icc 0 1`, first and second derivatives, convexity via `Finset.convexOn_univ_logSumExp`, strict convexity via positive second derivative, affine pullback convexity, and unique global minimization at `Real.log (y / (1 - y))` for `y ∈ Set.Ioo 0 1`.
3. **Ridge-penalized empirical Bernoulli risk (`PaperLib.ProbabilityTheory.ridgeSumBernoulliNLL`)**: global `ρ`-strong convexity on any real inner product space, convexity for `0 ≤ ρ`, strict convexity for `0 < ρ`, explicit Fréchet gradient and global Lipschitz modulus, unique minimization over nonempty compact convex subsets (without completeness), unique minimization over nonempty complete convex subsets and unconstrained `Set.univ` in Hilbert spaces, and first-order stationarity characterization.
4. **Coordinate box constraints (`PaperLib.ProbabilityTheory.ridgeBoxSet`) and sharpness counterexamples**: nonemptiness, convexity, and compactness of coordinate boxes in `EuclideanSpace ℝ ι`, unique box-constrained ridge estimation, exact minimum `Real.log 2` of `bernoulliNLL (1 / 2)` at `0`, and a rank-deficient two-dimensional counterexample showing that strict convexity and minimizer uniqueness fail when `ρ = 0`.

**Main definitions**

- `PaperLib.ProbabilityTheory.bernoulliNLL`: Bernoulli negative log-likelihood `-y * Real.log (Real.sigmoid η) - (1 - y) * Real.log (1 - Real.sigmoid η)`.
- `PaperLib.ProbabilityTheory.ridgeSumBernoulliNLL`: ridge-penalized empirical Bernoulli risk `∑ i ∈ s, bernoulliNLL (y i) (inner ℝ (a i) θ) + (ρ / 2) * ‖θ‖ ^ 2`.
- `PaperLib.ProbabilityTheory.ridgeBoxSet`: coordinate box constraint set `{θ | ∀ i, l i ≤ θ i ∧ θ i ≤ u i}` in `EuclideanSpace ℝ ι`.

**Main results**

- `PaperLib.ProbabilityTheory.log_sigmoid_sub_log_sigmoid_neg`, `PaperLib.ProbabilityTheory.log_sigmoid_order_reversal`, `PaperLib.ProbabilityTheory.sigmoid_order_reversal_eq_iff`, `PaperLib.ProbabilityTheory.sigmoid_order_reversal_lt_iff`, `PaperLib.ProbabilityTheory.scalarization_weight_mem_Icc`, `PaperLib.ProbabilityTheory.scalarization_param_eq`, `PaperLib.ProbabilityTheory.linear_predictor_scalarization`: binary logit log-odds shifts, order-reversal symmetry, and two-attribute scalarization identities.
- `PaperLib.ProbabilityTheory.bernoulliNLL_def`, `PaperLib.ProbabilityTheory.bernoulliNLL_zero_right`, `PaperLib.ProbabilityTheory.bernoulliNLL_neg`, `PaperLib.ProbabilityTheory.bernoulliNLL_eq_neg_mul_add_log_one_add_exp`, `PaperLib.ProbabilityTheory.log_one_add_exp_eq_logSumExp`, `PaperLib.ProbabilityTheory.bernoulliNLL_eq_neg_mul_add_logSumExp`, `PaperLib.ProbabilityTheory.bernoulliNLL_pos`, `PaperLib.ProbabilityTheory.bernoulliNLL_nonneg`, `PaperLib.ProbabilityTheory.continuous_bernoulliNLL`, `PaperLib.ProbabilityTheory.hasDerivAt_bernoulliNLL`, `PaperLib.ProbabilityTheory.deriv_bernoulliNLL`, `PaperLib.ProbabilityTheory.hasDerivAt_deriv_bernoulliNLL`, `PaperLib.ProbabilityTheory.convexOn_univ_bernoulliNLL`, `PaperLib.ProbabilityTheory.strictConvexOn_univ_bernoulliNLL`, `PaperLib.ProbabilityTheory.convexOn_univ_bernoulliNLL_comp_affine`, `PaperLib.ProbabilityTheory.convexOn_univ_bernoulliNLL_inner`, `PaperLib.ProbabilityTheory.isMinOn_bernoulliNLL_iff`, `PaperLib.ProbabilityTheory.existsUnique_isMinOn_bernoulliNLL`: Bernoulli negative log-likelihood, log-sum-exp identity, derivatives, strict convexity, and unique minimization.
- `PaperLib.ProbabilityTheory.ridgeSumBernoulliNLL_def`, `PaperLib.ProbabilityTheory.ridgeSumBernoulliNLL_empty`, `PaperLib.ProbabilityTheory.ridgeSumBernoulliNLL_zero`, `PaperLib.ProbabilityTheory.ridgeSumBernoulliNLL_nonneg`, `PaperLib.ProbabilityTheory.continuous_ridgeSumBernoulliNLL`, `PaperLib.ProbabilityTheory.convexOn_univ_sum_bernoulliNLL`, `PaperLib.ProbabilityTheory.strongConvexOn_univ_ridgeSumBernoulliNLL`, `PaperLib.ProbabilityTheory.convexOn_univ_ridgeSumBernoulliNLL`, `PaperLib.ProbabilityTheory.strictConvexOn_univ_ridgeSumBernoulliNLL`, `PaperLib.ProbabilityTheory.abs_sigmoid_sub_sigmoid_le`, `PaperLib.ProbabilityTheory.hasGradientAt_ridgeSumBernoulliNLL`, `PaperLib.ProbabilityTheory.norm_grad_ridgeSumBernoulliNLL_sub_le`, `PaperLib.ProbabilityTheory.existsUnique_isMinOn_ridgeSumBernoulliNLL`, `PaperLib.ProbabilityTheory.existsUnique_isMinOn_ridgeSumBernoulliNLL_of_isComplete`, `PaperLib.ProbabilityTheory.existsUnique_isMinOn_univ_ridgeSumBernoulliNLL`, `PaperLib.ProbabilityTheory.isMinOn_univ_ridgeSumBernoulliNLL_iff`: ridge-penalized empirical Bernoulli risk, strong convexity, Lipschitz gradient, and constrained/unconstrained unique minimizers.
- `PaperLib.ProbabilityTheory.ridgeBoxSet_def`, `PaperLib.ProbabilityTheory.mem_ridgeBoxSet_iff`, `PaperLib.ProbabilityTheory.ridgeBoxSet_nonempty_iff`, `PaperLib.ProbabilityTheory.convex_ridgeBoxSet`, `PaperLib.ProbabilityTheory.isCompact_ridgeBoxSet`, `PaperLib.ProbabilityTheory.existsUnique_isMinOn_ridgeSumBernoulliNLL_ridgeBoxSet`: coordinate box constraints in `EuclideanSpace ℝ ι` and unique box-constrained ridge logistic estimation.
- `PaperLib.ProbabilityTheory.bernoulliNLL_half_zero`, `PaperLib.ProbabilityTheory.zero_lt_bernoulliNLL_half_zero`, `PaperLib.ProbabilityTheory.isMinOn_bernoulliNLL_half_zero`, `PaperLib.ProbabilityTheory.existsUnique_isMinOn_bernoulliNLL_half`, `PaperLib.ProbabilityTheory.zero_mem_ridgeBoxSet_neg_one_one`, `PaperLib.ProbabilityTheory.not_mem_ridgeBoxSet_neg_one_one`, `PaperLib.ProbabilityTheory.not_strictConvexOn_ridgeSumBernoulliNLL_zero`, `PaperLib.ProbabilityTheory.not_existsUnique_isMinOn_ridgeSumBernoulliNLL_zero`: evaluation examples and sharpness counterexamples at `ρ = 0`.

**Literature-linked results**

- *theorem, close match* — Logit log-odds identities, linear-predictor scalarization, equivalence of Bernoulli NLL with log(1 + exp η), first and second derivatives σ(η) - y and σ(η)(1 - σ(η)), and convexity. (31 declarations; McCullagh & Nelder 1989)
- *theorem, close match* — Strong convexity, coercivity, and existence and uniqueness of global minimizers for positive ridge penalty ρ > 0, contrasted with unregularized non-uniqueness. (24 declarations; Hastie, Tibshirani & Friedman 2009)

**Sources**: [McCullagh & Nelder 1989](https://doi.org/10.1007/978-1-4899-3242-6), *Generalized Linear Models*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*


### Pointwise Bregman Divergence, Canonical GLM Deviance, and Continuous $L^2((0, 1))$ Isotonic Bridge

`PaperLib.Statistics.GeneralizedLinear.BregmanL2IsotonicConeInterop.BregmanIsotonicBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GeneralizedLinear/BregmanL2IsotonicConeInterop/BregmanIsotonicBridge.lean) · 26 public theorems · 1 definitions · 1,345 lines

This module connects `ProbabilityTheory.bregmanPointwiseLoss` (`PaperLib.Statistics.IsotonicRegression.Bregman`), the continuous $L^2((0, 1))$ isotonic cone `ProbabilityTheory.isotoneConeIoo` and projection `ProbabilityTheory.isotoneProjIoo` / `ProbabilityTheory.isotoneProjIooFun` (`PaperLib.Statistics.IsotonicRegression.ContinuousL2`), and canonical-link exponential-dispersion GLM unit deviances (`PaperLib.Statistics.GeneralizedLinear.Core.LogisticPoissonDeviance`).

**Main declarations**

- **Pointwise Bregman specializations and canonical GLM unit-deviance bridge**:
- `bregmanPointwiseLoss_quadratic_eq_halfSq_simp`, `bregmanPointwiseLoss_half_mul_sq_eq`
- `strictConvexOn_negEntropy_Ioi`, `bregmanPointwiseLoss_negEntropy_eq_poissonKL`
- `poissonCanonicalGLM_unitDeviance_eq_two_bregmanPointwiseLoss`, `logisticCanonicalGLM_unitDeviance_eq_two_bregmanPointwiseLoss`, `gaussianCanonicalGLM_unitDeviance_eq_two_bregmanHalfSq`
- **Convex-range preservation and monotone-link invariance**:
- `isotoneProjIooFun_mem_of_ae_mem`, `isoLeftContRep_mem_of_ae_mem`
- `mem_isotoneConeIoo_comp_monotone`, `mem_isotoneConeIoo_comp_monotoneOn`
- `isotoneConeIoo_monotoneLink_invariance`, `isotoneConeIoo_strictMonoOn_link_invariance`
- `isotoneConeIoo_canonicalGLM_meanFn_invariance`, `isotoneCone_monotoneLink_invariance`
- **Barlow--Brunk--Robertson continuous $L^2((0, 1))$ and GLM Bregman optimality**:
- `bregmanPointwiseLoss_isotoneProjIooFun_sub_identity`
- `bregmanPointwiseLoss_isotoneProjIooFun_le`, `eq_ae_isotoneProjIooFun_of_bregmanPointwiseLoss_le`
- `bregmanPointwiseLoss_isotoneProjIoo_le`, `eq_isotoneProjIoo_of_bregmanPointwiseLoss_le`
- `bregmanIsotonic_lossInvariance_eq_l2Proj`, `bregmanIsotonic_lossInvariance_eq_l2Proj_essBounded`
- `poissonGLM_isotoneLSE_minimizes_deviance`, `logisticGLM_isotoneLSE_minimizes_deviance`
- **Sharpness counterexamples**:
- `bregmanIsotonic_nonconvex_counterexample_Ioo`, `bregmanIsotonic_nonStrict_counterexample_Ioo`

**Sources**: Robertson, Wright & Dykstra 1988, *Order Restricted Statistical Inference*; [McCullagh & Nelder 1989](https://doi.org/10.1007/978-1-4899-3242-6), *Generalized Linear Models*


### Bartlett Identities, Fisher Scoring, and Deviance Residual Orthogonality

`PaperLib.Statistics.GeneralizedLinear.CanonicalLinkDeviance.BartlettFisherOrthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GeneralizedLinear/CanonicalLinkDeviance/BartlettFisherOrthogonality.lean) · 55 public theorems · 7 definitions · 1,223 lines

This module develops exponential-family and canonical-link GLM Bartlett identities, Fisher scoring equivalence, and noncentral deviance residual orthogonality under standard Lean axioms.

**Main definitions**

- `PaperLib.Statistics.GeneralizedLinear.expFamilyScore`: the exponential-family score vector $S_\eta(x)_j = T(x)_j - \mathbb{E}_{\mathbb{P}_\eta}[T(X)_j]$.
- `PaperLib.Statistics.GeneralizedLinear.HasGLMMoments`: second-order moment-model predicate for canonical-link generalized linear models.
- `PaperLib.Statistics.GeneralizedLinear.bernoulliExpCarrier`, `PaperLib.Statistics.GeneralizedLinear.bernoulliExpStat`: canonical Bernoulli exponential family on `Bool` with counting base measure.
- `PaperLib.Statistics.GeneralizedLinear.poissonExpCarrier`, `PaperLib.Statistics.GeneralizedLinear.poissonExpStat`: canonical Poisson exponential family on `ℕ` with counting base measure.
- `PaperLib.Statistics.GeneralizedLinear.signedDevianceResidual`: signed deviance residual $r_D(y; \tilde{\theta}, \eta) = \mathrm{sgn}(y - \mu(\eta))\sqrt{d(y; \tilde{\theta}, \eta)}$.

**Main results**

- `PaperLib.Statistics.GeneralizedLinear.expFamily_bartlett_first`, `PaperLib.Statistics.GeneralizedLinear.expFamily_bartlett_second`, `PaperLib.Statistics.GeneralizedLinear.posDef_expFamilyCovMatrix_matrix`, `PaperLib.Statistics.GeneralizedLinear.hasFDerivAt_log_expFamilyPDFReal`: exponential-family Bartlett identities, positive definiteness under minimality, and log-density score derivative.
- `PaperLib.Statistics.GeneralizedLinear.glm_bartlett_first`, `PaperLib.Statistics.GeneralizedLinear.glm_bartlett_second`, `PaperLib.Statistics.GeneralizedLinear.hasFDerivAt_neg_score_eq_scaledFisherInfo`, `PaperLib.Statistics.GeneralizedLinear.glmScore_fisherInformation_bartlett`: GLM Bartlett identities, observed-equals-expected Fisher information, Newton/IRLS equivalence, and Gaussian, Bernoulli, and Poisson realizations.
- `PaperLib.Statistics.GeneralizedLinear.workingResidual_orthogonal_at_mle`, `PaperLib.Statistics.GeneralizedLinear.glmDeviance_pythagorean`, `PaperLib.Statistics.GeneralizedLinear.legendreBregman_pythagorean`, `PaperLib.Statistics.GeneralizedLinear.glmDeviance_analysisOfDeviance_nested`: working-residual orthogonality, noncentral deviance and Legendre--Bregman Pythagorean identities, and nested submodel analysis of deviance.
- `PaperLib.Statistics.GeneralizedLinear.bregman_projection_inequality_convex`, `PaperLib.Statistics.GeneralizedLinear.exists_unique_bregman_projection_convex`: Bregman I-projection inequality, existence, and uniqueness on closed convex parameter subsets.
- `PaperLib.Statistics.GeneralizedLinear.gaussianGLM_ols_pythagoras`: Gaussian ordinary least squares Pythagorean theorem.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Legendre-Bregman Deviance and Canonical-Link MLE Coercivity

`PaperLib.Statistics.GeneralizedLinear.CanonicalLinkDeviance.BregmanDevianceCoercivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GeneralizedLinear/CanonicalLinkDeviance/BregmanDevianceCoercivity.lean) · 56 public theorems · 3 definitions · 1,059 lines

Flags: 1 formalization caveat

This module develops convex duality, Legendre-Bregman divergences, and maximum likelihood coercivity and uniqueness for canonical-link exponential-dispersion generalized linear models (GLMs):

1. **Legendre-Fenchel Conjugate and Legendre-Bregman Deviance**: defines `cumulantConjugate`, `cumulantLegendreReal`, and `legendreBregmanDiv`, proves the attainment formula at interior mean parameters, `(b^*)'(μ(η)) = η` and `(b^*)''(μ(η)) = 1 / V(η)`, strict convexity of `b^*`, `D_b`, and `D_{b^*}`, exact equivalence between GLM deviance and Legendre-Bregman divergence, and closed forms for Gaussian, Bernoulli-logistic, and Poisson GLMs (`glmCumulantBregmanDeviance_strictConvex`).
2. **Coercivity and Interior Existence/Uniqueness of the Canonical-Link MLE**: establishes the Wedderburn / Barndorff-Nielsen interior criterion for general `CanonicalGLM` with linear coercivity, `Filter.cocompact` divergence, existence and uniqueness, and instantiations for Gaussian, Bernoulli-logistic (Albert-Anderson), and Poisson GLMs (`canonicalLink_mle_unique_coercive`).

**Public declarations** (extracted from source; the module docstring lists none)

`cumulantConjugate`, `cumulantConjugate_def`, `cumulantConjugate_apply`, `sub_le_cumulantConjugate`, `cumulantConjugate_ne_bot`, `fenchelYoung_cumulantConjugate`, `cumulantLegendreReal`, `cumulantLegendreReal_def`, `cumulantLegendreReal_apply`, `cumulantConjugate_eq_coe_of_meanFn_eq`, `cumulantLegendreReal_eq_of_meanFn_eq`, `fenchelYoung_cumulantLegendreReal`, `legendreBregmanDiv`, `legendreBregmanDiv_def`, `legendreBregmanDiv_apply`, `legendreBregmanDiv_self`, `legendreBregmanDiv_eq_bregmanDiv`, `unitDeviance_eq_two_legendreBregmanDiv`, `scaledUnitDeviance_eq_two_legendreBregmanDiv`, `glmDeviance_eq_two_legendreBregmanSum`, `scaledGlmDeviance_eq_two_legendreBregmanSum`, `bregmanDiv_pos_of_ne`, `bregmanDiv_eq_zero_iff`, `strictConvexOn_bregmanDiv_left`, `hasDerivAt_cumulantLegendreReal`, `deriv_cumulantLegendreReal`, `legendreBregmanDiv_eq_deriv_bregmanDiv`, `hasDerivAt_deriv_cumulantLegendreReal`, `convex_range_meanFn`, `strictConvexOn_cumulantLegendreReal`, `strictConvexOn_legendreBregmanDiv_left`, `legendreBregmanDiv_nonneg_of_meanFn_eq`, `legendreBregmanDiv_pos_of_ne`, `cumulantLegendreReal_gaussian_sub_zero`, `cumulantLegendreReal_gaussian`, `legendreBregmanDiv_gaussian`, `cumulantLegendreReal_logistic`, `cumulantConjugate_logistic_zero`, `cumulantLegendreReal_logistic_zero`, `cumulantConjugate_logistic_one` …

**Sources**: [McCullagh & Nelder 1989](https://doi.org/10.1007/978-1-4899-3242-6), *Generalized Linear Models*; [Wainwright & Jordan 2007](https://doi.org/10.1561/9781601981851), *Graphical Models, Exponential Families, and Variational Inference*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Wedderburn 1976](https://doi.org/10.1093/biomet/63.1.27), *On the Existence and Uniqueness of the Maximum Likelihood Estimates for Certain Generalized Linear Models*; [Albert & Anderson 1984](https://doi.org/10.1093/biomet/71.1.1), *On the Existence of Maximum Likelihood Estimates in Logistic Regression Models*


### Canonical-Link Generalized Linear Models: Score, Fisher Information, and IRLS

`PaperLib.Statistics.GeneralizedLinear.Core.CanonicalLinkFisher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GeneralizedLinear/Core/CanonicalLinkFisher.lean) · 70 public theorems · 24 definitions · 1,295 lines

Flags: 3 formalization caveats

This module develops the analytical and optimization foundations of canonical-link generalized linear models (GLMs) with twice continuously differentiable log-partition (cumulant) function $b : \mathbb{R} \to \mathbb{R}$ and positive dispersion parameter $\varphi > 0$.

**Main definitions**

- `PaperLib.Statistics.GeneralizedLinear.CanonicalGLM`: a canonical-link exponential-dispersion GLM specified by its $C^2$ log-partition function `logPartition` with nonnegative second derivative and positive `dispersion`.
- `CanonicalGLM.meanFn`, `CanonicalGLM.varFn`, `CanonicalGLM.meanVec`, `CanonicalGLM.varVec`: the mean function $b'$, variance function $b''$, and their coordinatewise vector evaluations.
- `CanonicalGLM.negLogLik`, `CanonicalGLM.scaledNegLogLik`: the unscaled and dispersion-scaled negative log-likelihood objectives.
- `CanonicalGLM.negLogLikGrad`, `CanonicalGLM.score`: the negative log-likelihood gradient and the dispersion-scaled score vector.
- `CanonicalGLM.fisherInfo`, `CanonicalGLM.scaledFisherInfo`: the unscaled and dispersion-scaled Fisher information matrices $X^{\top} W(\beta) X$ and $\varphi^{-1} X^{\top} W(\beta) X$.
- `CanonicalGLM.workingWeight`, `CanonicalGLM.workingResponse`, `CanonicalGLM.newtonStep`, `CanonicalGLM.irlsStep`, `CanonicalGLM.wlsObjective`: the IRLS weights, working response, Newton--Raphson step, IRLS update, and weighted least-squares objective.

**Main results**

- `PaperLib.Statistics.GeneralizedLinear.negLogLik_grad_eq_design_residual`: exact Fréchet derivative and Euclidean gradient of the canonical-link negative log-likelihood.
- `PaperLib.Statistics.GeneralizedLinear.negLogLik_hessian_eq_fisherInfo_psd`: exact Hessian identity (independent of the response vector $y$) and positive semidefiniteness of the Fisher information matrix, together with positive definiteness under positive variance and full column rank.
- `PaperLib.Statistics.GeneralizedLinear.convexOn_negLogLik`, `PaperLib.Statistics.GeneralizedLinear.strictConvexOn_negLogLik`, `PaperLib.Statistics.GeneralizedLinear.isMinOn_negLogLik_iff_normalEq`, `PaperLib.Statistics.GeneralizedLinear.unique_isMinOn_negLogLik`: global convexity, strict convexity, normal-equation characterization of global maximum likelihood estimators, and uniqueness.
- `PaperLib.Statistics.GeneralizedLinear.irlsStep_eq_newton_weightedLeastSquares`: equivalence of IRLS, Newton--Raphson (with dispersion invariance), and the unique minimizer of the weighted least-squares subproblem.
- Non-vacuity and sharpness witnesses for the Gaussian canonical GLM under full-rank and rank-deficient $2 \times 2$ designs.

**Sources**: [McCullagh & Nelder 1989](https://doi.org/10.1007/978-1-4899-3242-6), *Generalized Linear Models*; [Wainwright & Jordan 2007](https://doi.org/10.1561/9781601981851), *Graphical Models, Exponential Families, and Variational Inference*; [Nelder & Wedderburn 1972](https://doi.org/10.2307/2344614), *Generalized Linear Models*


### Canonical-Link GLM Deviance, Bregman Divergence, Logistic and Poisson Models

`PaperLib.Statistics.GeneralizedLinear.Core.LogisticPoissonDeviance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GeneralizedLinear/Core/LogisticPoissonDeviance.lean) · 37 public theorems · 15 definitions · 1,343 lines

This module develops deviance geometry, Bregman divergence decompositions, smoothness and local strong convexity, maximum likelihood existence criteria, and canonical model specializations for exponential-dispersion generalized linear models.

**Main definitions**

- `PaperLib.Statistics.GeneralizedLinear.CanonicalGLM.bregmanDiv`: the Bregman divergence $D_b(\eta_1, \eta_2) = b(\eta_1) - b(\eta_2) - b'(\eta_2)(\eta_1 - \eta_2)$ induced by the log-partition function.
- `PaperLib.Statistics.GeneralizedLinear.CanonicalGLM.unitDeviance`, `CanonicalGLM.glmDeviance`, `CanonicalGLM.scaledGlmDeviance`: unit deviance, total GLM deviance, and dispersion-scaled deviance.
- `PaperLib.Statistics.GeneralizedLinear.logisticCanonicalGLM`: the Bernoulli-logistic canonical GLM with $b(\eta) = \log(1 + e^\eta)$ and $\varphi = 1$.
- `PaperLib.Statistics.GeneralizedLinear.NoLinearSeparation`: the Albert--Anderson strict overlap (no linear separation) condition for binary response data.
- `PaperLib.Statistics.GeneralizedLinear.poissonCanonicalGLM`: the Poisson log-linear canonical GLM with $b(\eta) = e^\eta$ and $\varphi = 1$.

**Main results**

- `PaperLib.Statistics.GeneralizedLinear.unitDeviance_eq_two_bregmanDiv`, `PaperLib.Statistics.GeneralizedLinear.glmDeviance_eq_two_bregmanSum`: exact identification of unit and total GLM deviances with twice the Bregman divergence (and nonnegativity).
- `PaperLib.Statistics.GeneralizedLinear.glmDeviance_pythagorean_nested`: exact Bregman three-point Pythagorean decomposition and monotonicity for nested linear models.
- `PaperLib.Statistics.GeneralizedLinear.gaussianCanonicalGLM_unitDeviance`, `PaperLib.Statistics.GeneralizedLinear.gaussianCanonicalGLM_glmDeviance`: residual sum-of-squares specialization for the Gaussian canonical GLM.
- `PaperLib.Statistics.GeneralizedLinear.logisticGLM_smooth_stronglyConvex_bounded`: global Lipschitz gradient smoothness, quadratic upper bound, and local strong convexity on bounded linear-predictor regions for logistic regression.
- `PaperLib.Statistics.GeneralizedLinear.logisticMLE_exists_iff_noSeparation_criterion`: necessary and sufficient overlap condition for existence of the logistic regression MLE.
- `PaperLib.Statistics.GeneralizedLinear.poissonGLM_sum_mean_eq_sum_response`: exact conservation of fitted mean sums under an intercept column for Poisson log-linear MLEs.

**Sources**: [McCullagh & Nelder 1989](https://doi.org/10.1007/978-1-4899-3242-6), *Generalized Linear Models*; [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*; [Albert & Anderson 1984](https://doi.org/10.1093/biomet/71.1.1), *On the Existence of Maximum Likelihood Estimates in Logistic Regression Models*


### Logistic Inverse Link, PQL Weight Cancellation, and Hat-Matrix Recursion

`PaperLib.Statistics.GeneralizedLinear.LogisticLink` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GeneralizedLinear/LogisticLink.lean) · 40 public theorems · 9 definitions · 641 lines

Foundational analytic and matrix-algebraic identities for penalized quasi-likelihood (PQL) estimation in generalized linear mixed models with canonical logistic link. All proofs use only standard Lean axioms.

**Main definitions**

- `PaperLib.Statistics.GeneralizedLinear.logisticLink`: standard logistic inverse link function `η ↦ Real.exp η / (1 + Real.exp η)`.
- `PaperLib.Statistics.GeneralizedLinear.logitDerivDiag`: diagonal Jacobian matrix of the componentwise logistic mean map.
- `PaperLib.Statistics.GeneralizedLinear.logitCovDiag`: diagonal Bernoulli conditional variance matrix.
- `PaperLib.Statistics.GeneralizedLinear.pqlWeightMatrix`: PQL working weight matrix `D(η) V(η)⁻¹ D(η)ᵀ`.
- `PaperLib.Statistics.GeneralizedLinear.pqlPseudoFisher`: PQL pseudo-Fisher information matrix `Aᵀ * W * A + K`.
- `PaperLib.Statistics.GeneralizedLinear.fairPqlHessian`: ridge-fairness regularized PQL Hessian `Aᵀ * W * A + K + ρ • Matrix.vecMulVec a a`.
- `PaperLib.Statistics.GeneralizedLinear.pqlScore`: PQL score vector `Aᵀ *ᵥ (W *ᵥ (D⁻¹ *ᵥ (y - μ))) - K *ᵥ δ`.
- `PaperLib.Statistics.GeneralizedLinear.hatMatrixFactor`: recursive residual operator `(1 - M l) * ... * (1 - M 0)`.
- `PaperLib.Statistics.GeneralizedLinear.hatMatrix`: accumulated hat matrix `1 - hatMatrixFactor M l`.

**Main results**

- `PaperLib.Statistics.GeneralizedLinear.logisticLink_def`, `PaperLib.Statistics.GeneralizedLinear.logisticLink_eq_sigmoid`, `PaperLib.Statistics.GeneralizedLinear.logisticLink_one_sub`, `PaperLib.Statistics.GeneralizedLinear.logisticLink_mul_one_sub`, `PaperLib.Statistics.GeneralizedLinear.hasDerivAt_logisticLink`, `PaperLib.Statistics.GeneralizedLinear.neg_bernoulliNLL_deriv_exp_identity`: equivalence with `Real.sigmoid`, complement/variance formulas, derivative, and exponential score identity.
- `PaperLib.Statistics.GeneralizedLinear.logitDerivDiag_def`, `PaperLib.Statistics.GeneralizedLinear.logitDerivDiag_apply`, `PaperLib.Statistics.GeneralizedLinear.logitCovDiag_def`, `PaperLib.Statistics.GeneralizedLinear.logitCovDiag_apply`, `PaperLib.Statistics.GeneralizedLinear.logitDerivDiag_eq_logitCovDiag`, `PaperLib.Statistics.GeneralizedLinear.logitDerivDiag_transpose`, `PaperLib.Statistics.GeneralizedLinear.isUnit_logitCovDiag`, `PaperLib.Statistics.GeneralizedLinear.isUnit_logitDerivDiag`, `PaperLib.Statistics.GeneralizedLinear.pqlWeightMatrix_def`, `PaperLib.Statistics.GeneralizedLinear.pqlWeightMatrix_apply`, `PaperLib.Statistics.GeneralizedLinear.pqlWeightMatrix_eq_logitDerivDiag`, `PaperLib.Statistics.GeneralizedLinear.pqlWeightMatrix_eq_transpose`, `PaperLib.Statistics.GeneralizedLinear.pqlWeightMatrix_mul_inv_logitDerivDiag`, `PaperLib.Statistics.GeneralizedLinear.pqlWeightMatrix_posDef`, `PaperLib.Statistics.GeneralizedLinear.pqlWeightMatrix_posSemidef`: diagonal Jacobian and covariance matrices and PQL working weight simplification.
- `PaperLib.Statistics.GeneralizedLinear.pqlPseudoFisher_def`, `PaperLib.Statistics.GeneralizedLinear.pqlPseudoFisher_apply`, `PaperLib.Statistics.GeneralizedLinear.fairPqlHessian_def`, `PaperLib.Statistics.GeneralizedLinear.fairPqlHessian_apply`, `PaperLib.Statistics.GeneralizedLinear.pqlScore_def`, `PaperLib.Statistics.GeneralizedLinear.pqlScore_apply`, `PaperLib.Statistics.GeneralizedLinear.pqlScore_eq_of_eq_diag`, `PaperLib.Statistics.GeneralizedLinear.vecMulVec_posSemidef`, `PaperLib.Statistics.GeneralizedLinear.pqlPseudoFisher_posDef_of_injective`, `PaperLib.Statistics.GeneralizedLinear.pqlPseudoFisher_posDef_of_posDef`, `PaperLib.Statistics.GeneralizedLinear.fairPqlHessian_posDef_of_injective`, `PaperLib.Statistics.GeneralizedLinear.fairPqlHessian_posDef_of_posDef`, `PaperLib.Statistics.GeneralizedLinear.isUnit_fairPqlHessian_of_injective`, `PaperLib.Statistics.GeneralizedLinear.isUnit_fairPqlHessian_of_posDef`, `PaperLib.Statistics.GeneralizedLinear.hatMatrixFactor_zero`, `PaperLib.Statistics.GeneralizedLinear.hatMatrixFactor_succ`, `PaperLib.Statistics.GeneralizedLinear.hatMatrix_def`, `PaperLib.Statistics.GeneralizedLinear.hatMatrix_apply`, `PaperLib.Statistics.GeneralizedLinear.one_sub_hatMatrix_succ`: PQL pseudo-Fisher and ridge-fairness Hessians, score cancellation, and hat-matrix recursion.
- Concrete `Fin 3 × Fin 2` positive-definiteness and rank-deficient `Fin 2 × Fin 2` sharpness examples (unnamed `example` declarations).

**Literature-linked results**

- *theorem, exact match* — Canonical logit derivative–variance identity, PQL working-weight cancellation, positive definiteness of pseudo-Fisher information, and hat-matrix recursion. (7 declarations; Breslow & Clayton 1993; McCullagh & Nelder 1989)

**Sources**: [McCullagh & Nelder 1989](https://doi.org/10.1007/978-1-4899-3242-6), *Generalized Linear Models*; [McCulloch & Searle 2001](https://doi.org/10.1002/0471722073), *Generalized, Linear, and Mixed Models*; [Breslow & Clayton 1993](https://doi.org/10.1080/01621459.1993.10594284), *Approximate Inference in Generalized Linear Mixed Models*


### Logistic-Normal Simplex Link, Grid Rounding, Stability, and Pooled Mediant Bounds

`PaperLib.Statistics.GeneralizedLinear.LogisticNormalGridInterop.LogisticGridBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GeneralizedLinear/LogisticNormalGridInterop/LogisticGridBridge.lean) · 35 public theorems · 2 definitions · 765 lines

This module bridges the logistic-normal simplex chart `TauCeti.Probability.logisticNormalChart` with finite-grid simplex rounding (`ProbabilityTheory.IsGridProbDist`, `ProbabilityTheory.roundProbDist`, `ProbabilityTheory.roundPMF`, `ProbabilityTheory.pooledRoundProbDist`, `ProbabilityTheory.priorGridBucket`) and discrete total variation (`ProbabilityTheory.finTvDist`, `MeasureTheory.tvDist`). All proofs use standard Lean axioms.

**Main declarations**

- `logisticNormalChart_simplexSum_one_simp`, `isProbDist_logisticNormalChart`, `isProbDist_logisticNormalChart_comp_equiv`, `logisticNormalChart_mem_stdSimplex`, `logisticNormalPMF`: simplex probability distribution and `PMF` bridge for `TauCeti.Probability.logisticNormalChart`.
- `logisticNormalChart_gridApprox_l1_le`, `finTvDist_logisticNormalChart_roundProbDist_le`, `tvDist_logisticNormalPMF_roundPMF_le`, `exists_isGridProbDist_l1_le_logisticNormalChart`: $\ell^1$ and total-variation grid-rounding approximation bounds.
- `logisticNormalChart_l1_sub_le`, `finTvDist_logisticNormalChart_le`, `logisticNormalChart_gridApprox_perturbed_l1_le`: multinomial-logit Lipschitz stability and perturbed grid-rounding bounds.
- `isGridProbDist_permEquiv_exchangeable`, `isGridProbDist_logisticNormalChart_comp_equiv_iff`, `isGridProbDist_logisticNormalChart_relabel_iff`, `isGridProbDist_logisticNormalChart_change_reference_iff`, `isGridProbDist_pooledRoundProbDist_logisticNormalChart`, `roundProbDist_logisticNormalChart_le_pooled`, `pooledRoundProbDist_logisticNormalChart_le`, `finTvDist_logisticNormalChart_le_of_priorGridBucket_eq`, `logisticNormalChart_l1_le_of_priorGridBucket_eq`: category relabeling exchangeability, reference-coordinate invariance, pooled $(N_1 + N_2)$-grid mediant interpolation, and grid bucket total-variation bounds.
- `logisticNormalChart_zero_eq_inv_card`, `isGridProbDist_logisticNormalChart_zero_of_dvd`, `not_isGridProbDist_logisticNormalChart_zero_of_not_dvd`, `isGridProbDist_logisticNormalChart_two_zero`, `threeCategoryLogitVector`, `threeCategoryLogisticChart_apply`, `isGridProbDist_threeCategoryLogisticChart_one_sixth`, `not_isGridProbDist_threeCategoryLogisticChart_one_fifth`: uniform barycenter divisibility sharpness, two-category specialization, and explicit three-category $(1 / 6)$-grid sharpness results.

**Sources**: [Aitchison 1986](https://doi.org/10.1007/978-94-009-4109-0), *The Statistical Analysis of Compositional Data*; [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*; [Aitchison & Shen 1980](https://doi.org/10.2307/2335470), *Logistic-Normal Distributions: Some Properties and Uses*


### Bayesian Binary Logistic Regression, Gaussian Generative Classification, and Softmax Regression

`PaperLib.Statistics.GeneralizedLinear.LogisticRegression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GeneralizedLinear/LogisticRegression.lean) · 83 public theorems · 20 definitions · 1,317 lines

Flags: 1 formalization caveat

This module extends `PaperLib.Statistics.GeneralizedLinear.BinaryChoice` on `EuclideanSpace ℝ ι`:

1. **Bayesian binary logistic regression and Laplace MAP approximation**: `logisticFeatureMatrix`, `logisticProb`, `logisticInnovation`, `logisticVarMatrix`, `logisticDataNLL`, `logisticHessian`, `gaussianPriorPotential`, `logisticPostPotential`, Fréchet derivatives, operator-norm bounds, strong convexity, unique MAP `logisticMAP`, and positive-definite `logisticLaplaceCov`.
2. **Shared-covariance Gaussian generative classification and logistic discriminant**: `gaussianBayesPosterior = σ(⟪w, x⟫ + b)` for `multivariateGaussianPDFReal` under `Sx.PosDef`, equal-prior bias, and unique MLE optimality of empirical moments for `gaussianGenerativeLogLik`.
3. **Multinomial (softmax) logistic regression and binary reduction**: `multinomialLogisticProb`, `multinomialLogisticNLL`, log-sum-exp identity, general/normalized partial gradients, `multinomialHessianBlock`, softmax-variance PSD identity, joint convexity, `Fin 2` reduction to `logisticDataNLL`, and `Fin 2` witnesses/counterexamples.

**Main definitions**

- `PaperLib.ProbabilityTheory.logisticFeatureMatrix`, `PaperLib.ProbabilityTheory.logisticProb`, `PaperLib.ProbabilityTheory.logisticInnovation`, `PaperLib.ProbabilityTheory.logisticVarMatrix`, `PaperLib.ProbabilityTheory.logisticDataNLL`, `PaperLib.ProbabilityTheory.logisticHessian`, `PaperLib.ProbabilityTheory.gaussianPriorPotential`, `PaperLib.ProbabilityTheory.logisticPostPotential`, `PaperLib.ProbabilityTheory.logisticMAP`, `PaperLib.ProbabilityTheory.logisticLaplaceCov`
- `PaperLib.ProbabilityTheory.empiricalLogisticPrior`, `PaperLib.ProbabilityTheory.empiricalClassOneMean`, `PaperLib.ProbabilityTheory.empiricalClassZeroMean`, `PaperLib.ProbabilityTheory.gaussianDiscriminantWeight`, `PaperLib.ProbabilityTheory.gaussianDiscriminantBias`, `PaperLib.ProbabilityTheory.gaussianBayesPosterior`, `PaperLib.ProbabilityTheory.gaussianGenerativeLogLik`
- `PaperLib.ProbabilityTheory.multinomialLogisticProb`, `PaperLib.ProbabilityTheory.multinomialLogisticNLL`, `PaperLib.ProbabilityTheory.multinomialHessianBlock`

**Main results**

- `PaperLib.ProbabilityTheory.existsUnique_isMinOn_univ_logisticPostPotential`, `PaperLib.ProbabilityTheory.eq_logisticMAP_iff_stationarity`, `PaperLib.ProbabilityTheory.posDef_logisticLaplaceCov`
- `PaperLib.ProbabilityTheory.gaussianBayesPosterior_eq_sigmoid`, `PaperLib.ProbabilityTheory.existsUnique_isMaxOn_gaussianGenerativeLogLik`
- `PaperLib.ProbabilityTheory.hasGradientAt_multinomialLogisticNLL_update`, `PaperLib.ProbabilityTheory.hasFDerivAt_gradient_multinomialLogisticNLL_update`, `PaperLib.ProbabilityTheory.sum_inner_multinomialHessianBlock_nonneg`, `PaperLib.ProbabilityTheory.convexOn_univ_multinomialLogisticNLL`, `PaperLib.ProbabilityTheory.multinomialLogisticNLL_fin2_eq_logisticDataNLL`

**Literature-linked results**

- *theorem, close match* — Strong convexity and unique MAP existence under Gaussian priors, positive definiteness of the Laplace precision, exact equivalence of shared-covariance Gaussian Bayes posteriors to logistic sigmoids, generative MLE optimality, and convexity of softmax NLL. (83 declarations; Bishop 2006)

**Sources**: [Bishop 2006](https://openalex.org/W1506806321), *Pattern Recognition and Machine Learning (Information Science and Statistics)*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [McCullagh & Nelder 1989](https://doi.org/10.1007/978-1-4899-3242-6), *Generalized Linear Models*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Stratified Mixed-Model Pseudo-Fisher Information and Posterior Curvature

`PaperLib.Statistics.GeneralizedLinear.PosteriorCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GeneralizedLinear/PosteriorCurvature.lean) · 25 public theorems · 7 definitions · 673 lines

Fixed-random cross-information matrices, stratified mixed-model pseudo-Fisher information matrices, fixed-effects Schur complements, and cluster-specific random-effects posterior curvature matrices assembled around Mathlib's `Matrix.blockDiagonal'`, together with their scalar random-intercept specializations and variance-component update positivity. All proofs use only standard Lean axioms.

**Main definitions**

- `PaperLib.Statistics.GeneralizedLinear.crossInfoMatrix`: fixed-random cross-information matrix concatenating cluster blocks `Ftilde i : Matrix κ (τ i) ℝ`.
- `PaperLib.Statistics.GeneralizedLinear.fullMixedPseudoFisher`: `2 × 2` block mixed-model pseudo-Fisher matrix combining `Fhat`, `crossInfoMatrix Ftilde`, and `Matrix.blockDiagonal' F`.
- `PaperLib.Statistics.GeneralizedLinear.fixedEffectsSchur`: fixed-effects Schur complement `Fhat - ∑ i, Ftilde i * (F i)⁻¹ * (Ftilde i)ᵀ`.
- `PaperLib.Statistics.GeneralizedLinear.posteriorCurvature`: cluster-specific random-effects posterior curvature `(F i)⁻¹ + (F i)⁻¹ * (Ftilde i)ᵀ * S⁻¹ * Ftilde i * (F i)⁻¹`.
- `PaperLib.Statistics.GeneralizedLinear.scalarSchurComplement`, `PaperLib.Statistics.GeneralizedLinear.scalarPosteriorCurvature`, `PaperLib.Statistics.GeneralizedLinear.scalarVarianceUpdate`: scalar random-intercept specializations (`τ i = Fin 1`) and empirical-Bayes variance-component update.

**Main results**

- `PaperLib.Statistics.GeneralizedLinear.fixedEffectsSchur_finOne_eq`, `PaperLib.Statistics.GeneralizedLinear.scalarPosteriorCurvature_eq_posteriorCurvature`: exact agreement between the scalar random-intercept formulas and the `Fin 1` matrix formulation.
- `PaperLib.Statistics.GeneralizedLinear.schurComplement_fullMixedPseudoFisher`, `PaperLib.Statistics.GeneralizedLinear.posteriorCurvature_eq_inv_block`: Schur-complement reduction, invertibility of `fullMixedPseudoFisher`, and identification of the `(Sum.inr ⟨i, a⟩, Sum.inr ⟨i, b⟩)` inverse block with `posteriorCurvature`.
- `PaperLib.Statistics.GeneralizedLinear.posteriorCurvature_posDef`, `PaperLib.Statistics.GeneralizedLinear.fullMixedPseudoFisher_posDef`, `PaperLib.Statistics.GeneralizedLinear.scalarPosteriorCurvature_pos`, `PaperLib.Statistics.GeneralizedLinear.scalarVarianceUpdate_pos`: positive definiteness of `posteriorCurvature` and `fullMixedPseudoFisher`, and strict positivity of the scalar posterior curvature and variance-component update.
- `PaperLib.Statistics.GeneralizedLinear.not_isUnit_blockDiagonal'_of_eq_zero`, `PaperLib.Statistics.GeneralizedLinear.not_posDef_fullMixedPseudoFisher_of_eq_zero`: singularity of `Matrix.blockDiagonal' F` and failure of positive definiteness of `fullMixedPseudoFisher` when some nonempty cluster block vanishes, illustrated on concrete `Fin 2` positive-definite and boundary degenerate examples.

**Literature-linked results**

- *theorem, exact match* — Block-matrix Schur complement inversion, positive definiteness of full mixed-model pseudo-Fisher and posterior curvature matrices, and positivity of scalar variance updates. (6 declarations; Breslow & Clayton 1993; Harville 1977; Horn & Johnson 2012)

**Sources**: [McCulloch & Searle 2001](https://doi.org/10.1002/0471722073), *Generalized, Linear, and Mixed Models*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*; [Breslow & Clayton 1993](https://doi.org/10.1080/01621459.1993.10594284), *Approximate Inference in Generalized Linear Mixed Models*; [Harville 1977](https://doi.org/10.1080/01621459.1977.10480998), *Maximum Likelihood Approaches to Variance Component Estimation and to Related Problems*; [Laird & Ware 1982](https://doi.org/10.2307/2529876), *Random-Effects Models for Longitudinal Data*


