# Semiparametric

Area `PaperLib.Statistics.Semiparametric` of DeepMind's PaperLib: 11 modules, 365 public theorems, 77 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlternatingProjection` | 41 | Alternating Hilbert Projections and Conditional Expectation Residuals |
| `BernsteinVonMises` | 44 | Semiparametric Bernstein--von Mises, Posterior Contraction, and Convolution Decompositions |
| `CanonicalGradient/Basic` | 51 | Pathwise Differentiability, Canonical Gradients, and Efficiency Covariance |
| `CanonicalGradient/EfficientScore` | 28 | Efficient Scores, Partitioned Canonical Gradients, and Mean Functionals |
| `InfluenceFunction/AIPW` | 25 | Double-Robust AIPW Score and Propensity-Score Orthogonality |
| `InfluenceFunction/Basic` | 35 | Filtration Orthogonal Decompositions and Exact Von Mises Expansions |
| `InfluenceFunction/NeymanOrthogonality` | 21 | Neyman Orthogonality, Quadratic Nuisance Drift, and Cross-Fitted Linear DML |
| `PartialLinearModel` | 44 | Structure-Agnostic Partial Linear Models and Black-Box Learner Minimax Risk |
| `TangentSpace/Basic` | 22 | Zero-Mean $L^2$ Subspaces and Differentiability in Quadratic Mean |
| `TangentSpace/Nonparametric` | 27 | Semiparametric Tangent Spaces and the Nonparametric Maximal Tangent |
| `TangentSpace/SmoothSubmodel` | 27 | Smooth Parametric Submodels, Functional Differentiation, and Bounded-Difference Algebras |

### Alternating Hilbert Projections and Conditional Expectation Residuals

`PaperLib.Statistics.Semiparametric.AlternatingProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/AlternatingProjection.lean) · 41 public theorems · 9 definitions · 941 lines

This module develops von Neumann alternating projection convergence, the Friedrichs dual-cosine geometric contraction bound, and conditional expectation alternating residuals on real Hilbert and $L^2$ spaces:

- Residual projection operators (`Submodule.residualProjection`), closed joint subspaces (`Submodule.jointSubspace`), and alternating residual iterates (`Submodule.alternatingResidual`) associated with pairs of subspaces admitting orthogonal projections.
- Strong Hilbert-space convergence of alternating residual iterates to the orthogonal projection onto $T_1^\perp \cap T_2^\perp$ (`Submodule.tendsto_alternatingResidual`) and of complementary approximations to the orthogonal projection onto $\overline{T_1 + T_2}$ (`Submodule.tendsto_sub_alternatingResidual`).
- The Friedrichs dual cosine (`Submodule.friedrichsDualCosine`) on the reduced orthogonal complements $T_j^\perp \cap (T_1^\perp \cap T_2^\perp)^\perp$, its symmetry and unit-interval bounds, the geometric contraction bound (`Submodule.norm_alternatingResidual_sub_le`), and explicit nontrivial two-dimensional Euclidean separation witnesses.
- Identification of $L^2$ measurable-subspace residual projections with conditional expectation residuals (`MeasureTheory.residualProjection_lpMeas_eq_sub_condExpL2`) and $L^2$ convergence of iterated conditional expectation residuals (`MeasureTheory.tendsto_alternatingResidual_lpMeas`, `MeasureTheory.tendsto_sub_alternatingResidual_lpMeas`, `MeasureTheory.tendsto_iterate_condExpL2_residual`).

**Main declarations**

- `Submodule.residualProjection`, `Submodule.jointSubspace`, `Submodule.alternatingResidual`: orthogonal residual projection, closed joint subspace, and alternating residual operator powers.
- `Submodule.tendsto_alternatingResidual`, `Submodule.tendsto_sub_alternatingResidual`: von Neumann strong convergence of alternating residual iterates and joint-subspace projections.
- `Submodule.friedrichsDualCosine`, `Submodule.norm_alternatingResidual_sub_le`: Friedrichs dual cosine between reduced orthogonal complements and geometric contraction bound.
- `Submodule.euclideanAxisZero`, `Submodule.euclideanAxisOne`, `Submodule.euclideanDiagonal`: two-dimensional Euclidean subspaces witnessing vanishing and strictly interior contraction rates.
- `MeasureTheory.residualProjection_lpMeas_eq_sub_condExpL2`, `MeasureTheory.alternatingResidual_lpMeas_eq_iterate_condExpL2`, `MeasureTheory.tendsto_alternatingResidual_lpMeas`, `MeasureTheory.tendsto_sub_alternatingResidual_lpMeas`, `MeasureTheory.tendsto_iterate_condExpL2_residual`: conditional expectation residual operators and their $L^2$ alternating projection convergence.

**Sources**: [von Neumann 1950](https://doi.org/10.1515/9781400881895), *Functional Operators, Volume 1: Measures and Integrals*; [Friedrichs 1937](https://doi.org/10.1090/s0002-9947-1937-1501907-0), *On Certain Inequalities and Characteristic Value Problems for Analytic Functions and for Functions of Two Variables*; [Deutsch 2001](https://doi.org/10.1007/978-1-4684-9298-9), *Best Approximation in Inner Product Spaces*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Bickel, Klaassen, Ritov & Wellner 1998](https://openalex.org/W7056075746), *Efficient and Adaptive Estimation for Semiparametric Models*


### Semiparametric Bernstein--von Mises, Posterior Contraction, and Convolution Decompositions

`PaperLib.Statistics.Semiparametric.BernsteinVonMises` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/BernsteinVonMises.lean) · 44 public theorems · 5 definitions · 646 lines

This module develops paper-independent probability-theoretic foundations for one-dimensional semiparametric Bernstein--von Mises (BvM) theorems, posterior contraction rates, and Hájek--Le Cam convolution decompositions over arbitrary measurable spaces and index filters, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ProbabilityTheory.centeredGaussianProb`: centered real Gaussian law `N(0, v)` as a `ProbabilityMeasure ℝ`.
- `ProbabilityTheory.shiftProbMeasure`: translation pushforward `x ↦ x + b` on `ProbabilityMeasure ℝ`.
- `ProbabilityTheory.HasSemiparametricBvM`: semiparametric Bernstein--von Mises convergence in `P0`-measure under `MeasureTheory.boundedLipschitzDist`.
- `ProbabilityTheory.HasPosteriorContraction`: posterior contraction at rate `ε` around `θ0` under a discrepancy `d`.
- `ProbabilityTheory.HasConvolutionDecomposition`: Hájek--Le Cam convolution decomposition `μ = N(0, v) ∗ Q`.

**Main results**

- Centered Gaussian identifiability: `ProbabilityTheory.centeredGaussianProb_zero`, `ProbabilityTheory.centeredGaussianProb_injective`, `ProbabilityTheory.centeredGaussianProb_eq_iff`.
- Shift stability and translation invariance of `boundedLipschitzDist`: `ProbabilityTheory.coe_shiftProbMeasure_centeredGaussianProb`, `ProbabilityTheory.boundedLipschitzDist_shiftProbMeasure_le`, `ProbabilityTheory.boundedLipschitzDist_shiftProbMeasure_shiftProbMeasure`.
- Semiparametric BvM transfer and uniqueness: `ProbabilityTheory.hasSemiparametricBvM_of_approx`, `ProbabilityTheory.hasSemiparametricBvM_of_shift_tendsto`, `ProbabilityTheory.hasSemiparametricBvM_shift_of_tendsto`, `ProbabilityTheory.hasSemiparametricBvM_of_ae_shift_tendsto`, `ProbabilityTheory.HasSemiparametricBvM.unique_limit`, `ProbabilityTheory.HasSemiparametricBvM.unique_variance`.
- Posterior contraction characterizations and monotonicity: `ProbabilityTheory.hasPosteriorContraction_iff_toReal_of_ne_top`, `ProbabilityTheory.HasPosteriorContraction.mono_filter`, `ProbabilityTheory.HasPosteriorContraction.mono_rate`.
- Convolution decompositions and non-vacuity/sharpness witnesses: `ProbabilityTheory.hasConvolutionDecomposition_centeredGaussian`, `ProbabilityTheory.hasConvolutionDecomposition_centeredGaussian_of_le`, `ProbabilityTheory.HasConvolutionDecomposition.shift`, `ProbabilityTheory.hasSemiparametricBvM_witness`, `ProbabilityTheory.not_hasSemiparametricBvM_shifted_dirac`, `ProbabilityTheory.hasPosteriorContraction_dirac_witness`.

**Sources**: [Bickel & Kleijn 2012](https://doi.org/10.1214/11-aos921), *The semiparametric Bernstein–von Mises theorem*; [Castillo & Rousseau 2015](https://openalex.org/W3105108758), *A Bernstein-von Mises theorem for smooth functionals in semiparametric models*; [Giné & Nickl 2015](https://doi.org/10.1017/cbo9781107337862), *Mathematical Foundations of Infinite-Dimensional Statistical Models*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*


### Pathwise Differentiability, Canonical Gradients, and Efficiency Covariance

`PaperLib.Statistics.Semiparametric.CanonicalGradient.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/CanonicalGradient/Basic.lean) · 51 public theorems · 10 definitions · 590 lines

This module develops pathwise differentiability of statistical functionals along differentiable in quadratic mean (DQM) submodels, Euclidean gradient operators, Riesz canonical gradients, $L^2(P)$ inner-product and covariance matrices, and Loewner covariance optimality:

- Pathwise differentiability (`HasPathwiseDerivativeAt`, `IsPathwiseDifferentiableAt`, `pathwiseDerivative`) of functionals `ψ : Measure 𝒳 → E` into any real normed space `E`, with uniqueness on `semiparametricTangentSpace M P`, linearity, continuous linear post-composition, and model monotonicity.
- Euclidean gradient operators (`gradientOperator`), gradients (`IsGradientAt`), and Riesz canonical gradients (`IsCanonicalGradientAt`, `canonicalGradient`).
- $L^2(P)$ inner-product and covariance matrices (`l2InnerMatrix`, `l2CovMatrix`), orthogonal additivity (`l2CovMatrix_add_of_inner_eq_zero`), Loewner covariance optimality, semiparametric efficiency covariance (`efficiencyCovariance`), and model monotonicity under `M₁ ⊆ M₂`.

**Main declarations**

- `MeasureTheory.HasPathwiseDerivativeAt`, `MeasureTheory.IsPathwiseDifferentiableAt`, `MeasureTheory.pathwiseDerivative`: pathwise differentiability and unique pathwise derivative.
- `MeasureTheory.gradientOperator`, `MeasureTheory.IsGradientAt`, `MeasureTheory.IsCanonicalGradientAt`, `MeasureTheory.canonicalGradient`: Euclidean gradients and the unique Riesz canonical gradient in `semiparametricTangentSpace M P`.
- `MeasureTheory.l2InnerMatrix`, `MeasureTheory.l2CovMatrix`, `MeasureTheory.efficiencyCovariance`: $L^2(P)$ covariance matrices and Loewner optimality.

**Sources**: [Begun, Hall, Huang & Wellner 1983](https://doi.org/10.1214/aos/1176346151), *Information and Asymptotic Efficiency in Parametric-Nonparametric Models*; [Newey 1990](https://doi.org/10.1002/jae.3950050202), *Semiparametric efficiency bounds*; [Bickel, Klaassen, Ritov & Wellner 1998](https://openalex.org/W7056075746), *Efficient and Adaptive Estimation for Semiparametric Models*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Tsiatis 2006](https://doi.org/10.1007/0-387-37345-4), *Semiparametric Theory and Missing Data*


### Efficient Scores, Partitioned Canonical Gradients, and Mean Functionals

`PaperLib.Statistics.Semiparametric.CanonicalGradient.EfficientScore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/CanonicalGradient/EfficientScore.lean) · 28 public theorems · 4 definitions · 686 lines

This module develops efficient scores and efficient information matrices relative to closed nuisance subspaces, partitioned semiparametric canonical gradient formulas, bounded measurable linear mean functionals, and nontrivial separation witnesses on `Bool`:

- Efficient scores (`efficientScore`), efficient information matrices (`efficientInfoMatrix`), exact Fisher information loss (`l2CovMatrix_sub_efficientInfoMatrix_eq`), and target biorthogonality with nuisance orthogonality.
- Partitioned canonical gradients (`partitionedCanonicalGradient`), membership in partitioned tangent spaces, uniqueness of the partitioned gradient operator, and inverse-information covariance (`l2CovMatrix_partitionedCanonicalGradient`).
- Bounded measurable linear mean functionals (`meanFunctional1`) on `probMeasureModel 𝒳` versus `{P}`, plus nontrivial separation witnesses on `Bool` under the symmetric Bernoulli law.

**Main declarations**

- `MeasureTheory.efficientScore`, `MeasureTheory.efficientInfoMatrix`, `MeasureTheory.partitionedCanonicalGradient`: efficient score, efficient information matrix, and inverse-information canonical gradient in partitioned models.
- `MeasureTheory.meanFunctional1`, `MeasureTheory.isCanonicalGradientAt_meanFunctional1`, `MeasureTheory.canonicalGradient_meanFunctional1_probMeasureModel`: canonical gradient of bounded measurable linear mean functionals.
- `MeasureTheory.exists_bounded_observable_separation_bool`, `MeasureTheory.exists_noncanonical_gradient_strict_cov_bool`, `MeasureTheory.exists_not_isPathwiseDifferentiableAt_bool`, `MeasureTheory.exists_not_hasPathwiseDerivativeAt_bool`, `MeasureTheory.exists_not_isGradientAt_bool`: separation witnesses on `Bool`.

**Sources**: [Begun, Hall, Huang & Wellner 1983](https://doi.org/10.1214/aos/1176346151), *Information and Asymptotic Efficiency in Parametric-Nonparametric Models*; [Newey 1990](https://doi.org/10.1002/jae.3950050202), *Semiparametric efficiency bounds*; [Bickel, Klaassen, Ritov & Wellner 1998](https://openalex.org/W7056075746), *Efficient and Adaptive Estimation for Semiparametric Models*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Tsiatis 2006](https://doi.org/10.1007/0-387-37345-4), *Semiparametric Theory and Missing Data*


### Double-Robust AIPW Score and Propensity-Score Orthogonality

`PaperLib.Statistics.Semiparametric.InfluenceFunction.AIPW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/InfluenceFunction/AIPW.lean) · 25 public theorems · 5 definitions · 565 lines

This module develops the augmented inverse-probability weighted (AIPW) influence score on `𝒲 × Bool × ℝ`, proves the exact product-bias von Mises remainder identity, double robustness under propensity or outcome consistency, the Cauchy–Schwarz $L^2(P_0)$ product-rate bound, orthogonality of the true AIPW score to the propensity filtration subspace, and an explicit nontrivial simultaneous-misspecification witness on `Bool × Bool × ℝ`.

**Main declarations**

- `MeasureTheory.trtInd`, `MeasureTheory.aipwScore`, `MeasureTheory.covarSigma`, `MeasureTheory.covarTrtSigma`: binary treatment indicator, AIPW influence score, and covariate/treatment sub-$\sigma$-algebras.
- `MeasureTheory.aipw_vonMisesRemainder_eq`, `MeasureTheory.aipw_vonMisesRemainder_eq_zero_of_propensity_ae_eq`, `MeasureTheory.aipw_vonMisesRemainder_eq_zero_of_outcome_ae_eq`, `MeasureTheory.abs_aipw_vonMisesRemainder_le`: exact product-bias remainder identity, double robustness, and Cauchy–Schwarz product-rate bound.
- `MeasureTheory.aipwScore_true_toLp_mem_sup`, `MeasureTheory.inner_aipwScore_true_toLp_eq_zero`: filtration membership and propensity-score orthogonality of the true AIPW score in $L^2(P_0)$.
- `MeasureTheory.exists_aipw_simultaneous_misspecification_ne_zero_bool`: explicit nontrivial simultaneous-misspecification witness on `Bool × Bool × ℝ`.

**Sources**: [Robins, Rotnitzky & Zhao 1994](https://doi.org/10.1080/01621459.1994.10476818), *Estimation of Regression Coefficients When Some Regressors Are Not Always Observed*; [Bang & Robins 2005](https://doi.org/10.1111/j.1541-0420.2005.00377.x), *Doubly Robust Estimation in Missing Data and Causal Inference Models*; [Tsiatis 2006](https://doi.org/10.1007/0-387-37345-4), *Semiparametric Theory and Missing Data*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Filtration Orthogonal Decompositions and Exact Von Mises Expansions

`PaperLib.Statistics.Semiparametric.InfluenceFunction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/InfluenceFunction/Basic.lean) · 35 public theorems · 6 definitions · 435 lines

This module develops the three-way orthogonal filtration decomposition of `zeroMeanL2 P` together with the finite-sample empirical average, second-order von Mises remainder, and exact error expansions for one-step and targeted substitution estimators.

**Main declarations**

- `MeasureTheory.condZeroMeanL2`, `MeasureTheory.condOrthogonalDiffL2`, `MeasureTheory.condResidualL2`: closed pairwise orthogonal filtration subspaces decomposing `zeroMeanL2 P` (`existsUnique_filtration_decomposition`, `filtration_decomposition_condExpL2`, `zeroMeanL2_eq_sup_condFiltration`).
- `MeasureTheory.empiricalMean`, `MeasureTheory.vonMisesRemainder`, `MeasureTheory.oneStepEstimator`: finite-sample empirical average, second-order von Mises remainder, and one-step estimator (`oneStepEstimator_sub_eq`, `targetedSubstitution_sub_eq`, `targetedSubstitution_sub_eq_of_empiricalMean_eq_zero`).

**Sources**: [von Mises 1947](https://doi.org/10.1214/aoms/1177730385), *On the Asymptotic Distribution of Differentiable Statistical Functions*; [Bickel, Klaassen, Ritov & Wellner 1998](https://openalex.org/W7056075746), *Efficient and Adaptive Estimation for Semiparametric Models*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Tsiatis 2006](https://doi.org/10.1007/0-387-37345-4), *Semiparametric Theory and Missing Data*


### Neyman Orthogonality, Quadratic Nuisance Drift, and Cross-Fitted Linear DML

`PaperLib.Statistics.Semiparametric.InfluenceFunction.NeymanOrthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/InfluenceFunction/NeymanOrthogonality.lean) · 21 public theorems · 6 definitions · 432 lines

Flags: 1 formalization caveat

This module develops pathwise Neyman orthogonality in normed vector spaces, quadratic nuisance drift bounds and $o(n^{-1/4})$ rate corollaries, Neyman orthogonality of the $L^\infty$ AIPW population drift functional under strict positivity, and the exact finite-sample linearization for cross-fitted linear double/debiased machine learning (DML) estimators.

**Main declarations**

- `MeasureTheory.IsNeymanOrthogonalAt`: pathwise Neyman orthogonality at $\eta_0$ across $\mathcal{T}$, with `IsNeymanOrthogonalAt.norm_le_half_mul_sq`, `tendsto_sqrt_mul_norm_zero_of_quarter_rate`, and `isNeymanOrthogonalAt_univ_iff_of_hasFDerivAt`.
- `MeasureTheory.aipwPositivitySet`, `MeasureTheory.aipwDrift`: $L^\infty$ strict positivity nuisance set and AIPW population drift functional (`isNeymanOrthogonalAt_aipwDrift`).
- `MeasureTheory.linearScore`, `MeasureTheory.crossFittedJacobian`, `MeasureTheory.crossFittedDMLEstimator`: cross-fitted linear DML score, Jacobian, and estimator (`crossFittedDMLEstimator_sub_eq`, `isUnit_crossFittedJacobian_const_one`).

**Sources**: [Chernozhukov, Chetverikov, Demirer et al. 2017](https://doi.org/10.1111/ectj.12097), *Double/debiased machine learning for treatment and structural parameters*; [Tsiatis 2006](https://doi.org/10.1007/0-387-37345-4), *Semiparametric Theory and Missing Data*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Structure-Agnostic Partial Linear Models and Black-Box Learner Minimax Risk

`PaperLib.Statistics.Semiparametric.PartialLinearModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/PartialLinearModel.lean) · 44 public theorems · 19 definitions · 993 lines

Flags: 2 formalization caveats

This module develops the covariate space, identifiability theory, localized Rademacher complexity admissibility classes, and structure-agnostic minimax risk functionals for partial linear models $(X, T, Y) \in [0, 1]^d \times \mathbb{R} \times \mathbb{R}$ with uniform covariate design $\nu_d$ and black-box nuisance learners.

**Main definitions**

- `PaperLib.Statistics.PartialLinear.nuUniform`, `PaperLib.Statistics.PartialLinear.l2NormSq`, `PaperLib.Statistics.PartialLinear.l2Norm`, `PaperLib.Statistics.PartialLinear.boundedMeasurableFuncs`: uniform product measure $\nu_d$ on `Fin d → unitInterval`, $L^2(\nu_d)$ norm, and uniformly bounded measurable function class $\mathcal{T}_{c_0}$.
- `PaperLib.Statistics.PartialLinear.sigmaX`, `PaperLib.Statistics.PartialLinear.sigmaXT`, `PaperLib.Statistics.PartialLinear.IsPartialLinearLaw`, `PaperLib.Statistics.PartialLinear.betaFunctional`, `PaperLib.Statistics.PartialLinear.plmParamSet`: covariate and treatment-covariate sub-$\sigma$-algebras, $(c_0, \sigma)$-bounded partial linear model laws, Robinson's identifiability ratio $\beta(\mathbb{P})$, and the resulting model family.
- `PaperLib.Statistics.PartialLinear.diffClass`, `PaperLib.Statistics.PartialLinear.locRademacher`, `PaperLib.Statistics.PartialLinear.IsWitnessingClass`, `PaperLib.Statistics.PartialLinear.admissibleTargetClasses`: symmetrized difference classes, localized Rademacher complexity, and admissible target-class budgets.
- `PaperLib.Statistics.PartialLinear.minimaxPLMRiskENN`, `PaperLib.Statistics.PartialLinear.minimaxPLMRisk`, `PaperLib.Statistics.PartialLinear.minimaxPLMRiskL1ENN`, `PaperLib.Statistics.PartialLinear.minimaxPLMRiskL1`, `PaperLib.Statistics.PartialLinear.rhoFloor`, `PaperLib.Statistics.PartialLinear.barGamma`: structure-agnostic MSE and $L^1$ minimax risks, critical-radius logarithmic floor, and remainder envelope.

**Main results**

- `PaperLib.Statistics.PartialLinear.betaFunctional_eq_of_isPartialLinearLaw`: Robinson coefficient identifiability $\beta(\mathbb{P}) = \beta$ and residual treatment variance bound $\ge \sigma$.
- `PaperLib.Statistics.PartialLinear.zero_mem_admissibleTargetClasses`, `PaperLib.Statistics.PartialLinear.isPartialLinearLaw_zero_rademacher`: non-vacuity of the admissible target classes and $(c_0, \sigma)$-bounded partial linear model laws.
- `PaperLib.Statistics.PartialLinear.minimaxPLMRisk_le_sq`, `PaperLib.Statistics.PartialLinear.minimaxPLMRiskL1_le`, `PaperLib.Statistics.PartialLinear.minimaxPLMRiskL1_sq_le_minimaxPLMRisk`: finite upper bounds on minimax MSE and $L^1$ risk and the Cauchy–Schwarz comparison $\mathcal{E}_{n, L^1}^2 \le \mathcal{E}_n$.

**Sources**: [Robinson 1988](https://doi.org/10.2307/1912705), *Root-N-Consistent Semiparametric Regression*; [Gu 2026](https://arxiv.org/abs/2607.21541), *Optimal use of a black-box learner in semiparametric estimation*; [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Zero-Mean $L^2$ Subspaces and Differentiability in Quadratic Mean

`PaperLib.Statistics.Semiparametric.TangentSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/TangentSpace/Basic.lean) · 22 public theorems · 4 definitions · 614 lines

This module develops the Hilbert-space geometry of zero-mean square-integrable functions and differentiability in quadratic mean (DQM) of one-dimensional probability submodels at a reference law `P`:

- The zero-mean subspace `zeroMeanL2 P` of `Lp ℝ 2 P` for a finite measure `P`, its identification as the orthogonal complement of the constant-one indicator, closedness, completeness, and explicit orthogonal projection `starProjection_zeroMeanL2_apply` and variance decomposition `norm_starProjection_zeroMeanL2_sq` when `P` is a probability measure.
- The squared quadratic-mean remainder `dqmRemainderSq`, its invariance under any dominating `σ`-finite reference measure (`dqmRemainderSq_eq_integral_of_ac`), and differentiability in quadratic mean (`HasDQMScoreAt`, `HasModelDQMScoreAt`) along with score uniqueness, asymptotic negligibility of singular mass, and the zero-mean score identity.

**Main declarations**

- `MeasureTheory.zeroMeanL2`: the closed subspace `{g : Lp ℝ 2 P | ∫ x, g x ∂P = 0}` of zero-mean `L²(P)` functions, with `starProjection_zeroMeanL2_apply` and `norm_starProjection_zeroMeanL2_sq`.
- `MeasureTheory.dqmRemainderSq`: the quadratic-mean Hellinger remainder integral, with dominated reference-measure invariance `dqmRemainderSq_eq_integral_of_ac`.
- `MeasureTheory.HasDQMScoreAt`, `MeasureTheory.HasModelDQMScoreAt`: differentiability in quadratic mean of a curve of laws at `P` (unconstrained and within a statistical model `M`).

**Sources**: [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Bickel, Klaassen, Ritov & Wellner 1998](https://openalex.org/W7056075746), *Efficient and Adaptive Estimation for Semiparametric Models*


### Semiparametric Tangent Spaces and the Nonparametric Maximal Tangent

`PaperLib.Statistics.Semiparametric.TangentSpace.Nonparametric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/TangentSpace/Nonparametric.lean) · 27 public theorems · 4 definitions · 649 lines

This module builds the semiparametric tangent cone and closed tangent space on top of DQM scores from `PaperLib.Statistics.Semiparametric.TangentSpace.Basic`, proves that the full probability model attains the maximal zero-mean tangent space via bounded rational tilting, and provides nontrivial separation witnesses on `Bool`:

- The pathwise score cone `tangentSet M P`, the closed linear `semiparametricTangentSpace M P`, and their monotonicity, completeness, orthogonal projection instances, and singleton collapse.
- The maximal nonparametric probability model `probMeasureModel 𝒳`, whose tangent set and tangent space both coincide with `zeroMeanL2 P` via bounded rational tilting.
- Nontrivial separation witnesses on `Bool` under the symmetric Bernoulli law.

**Main declarations**

- `MeasureTheory.tangentSet`, `MeasureTheory.semiparametricTangentSpace`: the collection of DQM scores of `M` at `P` and its closed linear span in `Lp ℝ 2 P`.
- `MeasureTheory.probMeasureModel`, `MeasureTheory.tangentSet_probMeasureModel`, `MeasureTheory.semiparametricTangentSpace_probMeasureModel`: the full probability model on `𝒳` attains the maximal zero-mean tangent space `zeroMeanL2 P`.
- `MeasureTheory.isProbabilityMeasure_symmBernoulliBool`, `MeasureTheory.exists_ne_zero_mem_zeroMeanL2_bool`, `MeasureTheory.semiparametricTangentSpace_singleton_lt_probMeasureModel_bool`, `MeasureTheory.exists_nontrivial_hasModelDQMScoreAt_bool`, `MeasureTheory.exists_not_hasDQMScoreAt_bool`, `MeasureTheory.exists_not_hasModelDQMScoreAt_bool`: separation and non-vacuity witnesses on `Bool`.

**Sources**: [Bickel, Klaassen, Ritov & Wellner 1998](https://openalex.org/W7056075746), *Efficient and Adaptive Estimation for Semiparametric Models*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Kosorok 2008](https://doi.org/10.1007/978-0-387-74978-5), *Introduction to Empirical Processes and Semiparametric Inference*


### Smooth Parametric Submodels, Functional Differentiation, and Bounded-Difference Algebras

`PaperLib.Statistics.Semiparametric.TangentSpace.SmoothSubmodel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Semiparametric/TangentSpace/SmoothSubmodel.lean) · 27 public theorems · 5 definitions · 1,056 lines

This module connects smooth dominated one-dimensional parametric submodels with differentiable densities to the quadratic-mean (DQM) tangent space and canonical gradient theory in `PaperLib.Statistics.Semiparametric.TangentSpace.{Basic, Nonparametric}` and `PaperLib.Statistics.Semiparametric.CanonicalGradient.Basic`.

**Main declarations**

- `MeasureTheory.IsSmoothSubmodel`, `MeasureTheory.InModelSmoothSubmodel`: smooth dominated one-parameter probability submodels and their model-restricted counterparts.
- `MeasureTheory.IsSmoothSubmodel.memLp_score`, `MeasureTheory.hasDQMScoreAt_of_isSmoothSubmodel`, `MeasureTheory.mem_semiparametricTangentSpace_of_inModelSmoothSubmodel`: DQM differentiability and tangent-space membership for smooth submodels.
- `MeasureTheory.exists_isSmoothSubmodel_of_mem_zeroMeanL2`, `MeasureTheory.semiparametricTangentSpace_eq_zeroMeanL2_of_locallySaturated`, `MeasureTheory.isCanonicalGradientAt_of_isGradientAt_of_locallySaturated`: realization of every zero-mean $L^2(P)$ score by a smooth rational-tilted submodel and tangent-space / canonical gradient identification for locally saturated models.
- `MeasureTheory.tendsto_submodel_expectation_diff_quot`, `MeasureTheory.hasDerivAt_submodel_expectation`: dominated-convergence functional differentiation along smooth submodels.
- `MeasureTheory.SubmodelBoundedDiffSet`: uniform $L^\infty$ and $L^2$-difference-quotient algebra with `.zero`, `.const`, `.add`, `.smul`, `.sum`, `.mul`, `.tendsto_l2_sq`, `.tendsto_ae`, and `tendsto_submodel_expectation_diff_quot_of_mem_submodelBoundedDiffSet`.
- `MeasureTheory.exists_smoothSubmodel_witness_bool`: concrete smooth submodel example on `Bool`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Bickel, Klaassen, Ritov & Wellner 1998](https://openalex.org/W7056075746), *Efficient and Adaptive Estimation for Semiparametric Models*; [Kosorok 2008](https://doi.org/10.1007/978-0-387-74978-5), *Introduction to Empirical Processes and Semiparametric Inference*


