# Bayesian — SmoothedNegentropy – UniversalKriging

Area `PaperLib.Statistics.Bayesian` of DeepMind's PaperLib: 77 modules, 3,123 public theorems, 534 definitions. This file is part 2 of 2 (10 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SmoothedNegentropy` | 40 | Gaussian-Smoothed Channel Densities, Nonlinearity Moments, and De Bruijn's Identity |
| `SpikeSlabPosterior` | 55 | Bayesian Spike-and-Slab Linear Regression Posterior and Support Decomposition |
| `StrongCalibration` | 37 | Strong Calibration of Multivariate Gaussian Approximations |
| `StuartWellPosedness` | 23 | Stuart's Well-Posedness Theory for Infinite-Dimensional Bayesian Inverse Problems |
| `SuperGaussianConjugate` | 55 | Conjugate Variational Inference for Strongly Super-Gaussian Regression |
| `SuperGaussianTangent` | 85 | Strongly Super-Gaussian Potentials, Tangent Minorizers, and Likelihood Kernels |
| `SymbolicTree` | 63 | Symbolic Expression Trees and Ordered Symbolic Forests |
| `TiltedChannel` | 53 | Scalar Gaussian-Tilted Channel, Log-Partition Potential, and Posterior Overlap |
| `TweedieFreeEnergy` | 14 | Tweedie's Score Formula, Free-Energy Negentropy Identity, and Small-SNR Remainder |
| `UniversalKriging` | 70 | Nugget Covariance, Generalized Least Squares, and Universal Kriging |

### Gaussian-Smoothed Channel Densities, Nonlinearity Moments, and De Bruijn's Identity

`PaperLib.Statistics.Bayesian.SmoothedNegentropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Bayesian/SmoothedNegentropy.lean) · 40 public theorems · 5 definitions · 972 lines

Flags: 1 formalization caveat

This module establishes exponential-quadratic integrability and canonical nonlinearity moments under $\mathcal{N}(0, 1)$, and develops the calculus of the Gaussian-smoothed density $q_\tau(y) = \int_{\mathbb{R}} \phi_{\tau_+}(y - x)\,\mathrm{d}P_0(x)$, negentropy $E_{P_0}(\tau)$, and Fisher information $J_{P_0}(\tau)$, proving the heat equation $\partial_\tau q_\tau(y) = \frac{1}{2} q_\tau''(y)$, unconditional Fisher-score integrability, integration by parts, and de Bruijn's identity $E_{P_0}'(\tau) = -\frac{1}{2} J_{P_0}(\tau)$.

**Main declarations**

- `ProbabilityTheory.integrable_abs_pow_mul_exp_sq_gaussianReal_std`, `ProbabilityTheory.integral_pow_four_gaussianReal_std`, `ProbabilityTheory.integral_sq_sub_one_sq_gaussianReal_std`, `ProbabilityTheory.integral_relu_sq_gaussianReal_std`, `ProbabilityTheory.integral_relu_gaussianReal_std`, `ProbabilityTheory.integral_sign_mul_id_gaussianReal_std`: standard Gaussian exponential-quadratic integrability and canonical fourth, centered-square, rectified-linear, and sign moments.
- `ProbabilityTheory.gaussianSmoothedPDF`, `ProbabilityTheory.gaussianSmoothedNegentropy`, `ProbabilityTheory.gaussianSmoothedFisherInfo`, `ProbabilityTheory.smoothedLogDomConst`: Gaussian-smoothed density, differential negentropy, Fisher information, and log-envelope constant.
- `ProbabilityTheory.gaussianPDFReal_toNNReal_of_pos`, `ProbabilityTheory.gaussianSmoothedPDF_pos`, `ProbabilityTheory.gaussianSmoothedPDF_le`, `ProbabilityTheory.integrable_gaussianSmoothedPDF`, `ProbabilityTheory.integral_gaussianSmoothedPDF_eq_one`, `ProbabilityTheory.gaussianSmoothedPDF_ge_exp`, `ProbabilityTheory.abs_log_gaussianSmoothedPDF_add_one_le`, `ProbabilityTheory.integral_sq_mul_gaussianSmoothedPDF`: positive-variance kernel formula, envelope bounds, unit integral, log-envelope bound, and smoothed second moment $m_2 + \tau$.
- `ProbabilityTheory.hasDerivAt_gaussianSmoothedPDF`, `ProbabilityTheory.hasDerivAt_deriv_gaussianSmoothedPDF`, `ProbabilityTheory.hasDerivAt_gaussianSmoothedPDF_tau`, `ProbabilityTheory.deriv_gaussianSmoothedPDF_sq_div_le`, `ProbabilityTheory.integrable_gaussianSmoothedFisherInfo`, `ProbabilityTheory.integral_log_add_one_mul_deriv_deriv_gaussianSmoothedPDF`, `ProbabilityTheory.hasDerivAt_gaussianSmoothedNegentropy`, `ProbabilityTheory.deriv_gaussianSmoothedNegentropy`: spatial derivatives, heat equation, score domination, integration by parts, and de Bruijn's identity.

**Literature-linked results**

- *theorem, close match* — Standard Gaussian nonlinearity moments, heat equation ∂_τ q_τ = (1/2) q_τ'', unconditional Fisher-score integrability, integration by parts, and de Bruijn's identity E'_{P₀}(τ) = -(1/2) J_{P₀}(τ). (40 declarations; Stam 1959)

**Sources**: [Stam 1959](https://doi.org/10.1016/s0019-9958(59)90348-1), *Some inequalities satisfied by the quantities of information of Fisher and Shannon*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Bayesian Spike-and-Slab Linear Regression Posterior and Support Decomposition

`PaperLib.Statistics.Bayesian.SpikeSlabPosterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Bayesian/SpikeSlabPosterior.lean) · 55 public theorems · 11 definitions · 1,435 lines

Flags: 1 formalization caveat

Exact measure-theoretic formulation of Bayesian linear regression with an independent Bernoulli–Gaussian spike-and-slab prior $\pi_q = \bigotimes_{i \in \iota} \bigl((1 - q_i)\delta_0 + q_i \mathcal{N}(0, 1)\bigr)$ and isotropic Gaussian likelihood $y \mid \theta \sim \mathcal{N}(X\theta, \sigma^2 I_\kappa)$.

**Main declarations**

- `ProbabilityTheory.spikeSlabCoordPrior`, `ProbabilityTheory.spikeSlabPrior`, `ProbabilityTheory.embedSupport`, `ProbabilityTheory.spikeSlabSupportPriorWeight`, `ProbabilityTheory.spikeSlabPrior_eq_sum_support`: coordinatewise spike-and-slab prior, product prior on `ι → ℝ`, zero-padding embedding from `S → ℝ`, support weights, and exact finite mixture decomposition over supports `S : Finset ι`.
- `ProbabilityTheory.gaussianLinRegUnnormLik`, `ProbabilityTheory.spikeSlabPosterior`, `ProbabilityTheory.isProbabilityMeasure_spikeSlabPosterior`, `ProbabilityTheory.spikeSlabPosterior_lintegral_isBayesPosterior`, `ProbabilityTheory.spikeSlabPosterior_isBayesPosterior`: unnormalized Gaussian linear-regression likelihood, normalized spike-and-slab posterior measure, well-posedness as a probability measure, and exact Bayesian disintegration under the joint generative model.
- `ProbabilityTheory.sasPostPrecisionSub`, `ProbabilityTheory.sasPostInfoSub`, `ProbabilityTheory.sasSupportUnnormWeight`, `ProbabilityTheory.sasSupportPosterior`, `ProbabilityTheory.spikeSlabPosterior_eq_sum_support`, `ProbabilityTheory.spikeSlabPosterior_real_support_eq`, `ProbabilityTheory.spikeSlabPosterior_cond_on_support`, `ProbabilityTheory.cond_spikeSlabPosterior_support`: closed-form active-support precision matrices $A_S = \sigma^{-2} (X^\top X)_{S,S} + I_S$, information vectors $b_S = \sigma^{-2} (X^\top y)_S$, exact posterior support probabilities, posterior mixture representation, exact support mass formula, and conditional Gaussian posterior on each support.
- `ProbabilityTheory.sasSupportPosterior_finOne_witness`, `ProbabilityTheory.sasSupportPosterior_finTwo_witness`: concrete non-vacuity witnesses on `Fin 1` and `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Probability-measure normalization and exact finite mixture decomposition of the product spike-and-slab prior over active support subsets S ⊆ ι. (19 declarations; Mitchell & Beauchamp 1988)
- *theorem, close match* — Exact finite-mixture decomposition of the spike-and-slab posterior over supports S ⊆ ι, closed-form marginal support probabilities, and conditional multivariate Gaussian slab laws. (36 declarations; Castillo, Schmidt-Hieber & van der Vaart 2015)

**Sources**: [Mitchell & Beauchamp 1988](https://doi.org/10.1080/01621459.1988.10478694), *Bayesian Variable Selection in Linear Regression*; [Castillo, Schmidt-Hieber & van der Vaart 2015](https://doi.org/10.1214/15-aos1334), *Bayesian linear regression with sparse priors*; [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Gelman, Carlin, Stern & Rubin 1995](https://doi.org/10.1201/9780429258411), *Bayesian Data Analysis*


### Strong Calibration of Multivariate Gaussian Approximations

`PaperLib.Statistics.Bayesian.StrongCalibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Bayesian/StrongCalibration.lean) · 37 public theorems · 4 definitions · 1,121 lines

This module develops the linear-algebraic and probabilistic theory of **strong calibration** for possibly singular multivariate Gaussian approximations on finite-dimensional Euclidean spaces:

1. **Orthonormal-column congruences (`Matrix.IsOrthonormalCols`)**: building on `Matrix.IsOrthonormalCols` from `PaperLib.LinearAlgebra.TensorProduct.ModeProduct`, the projection identity `Qᵀ * Q = 1`, injectivity of `Q.toEuclideanLin`, and strict positive definiteness of congruences `Qᵀ * Σ * Q` when `Σ` is positive semidefinite and `LinearMap.ker Σ.toLin' ≤ LinearMap.ker Qᵀ.toLin'` (or `LinearMap.range Q.toLin' ≤ LinearMap.range Σ.toLin'`).
2. **Orthonormal range–nullspace bases (`Matrix.IsRangeNullBasis`)**: decomposition of a symmetric matrix `Σ : Matrix p p ℝ` via complementary orthonormal bases `(R, N)` with `Rᵀ * R = 1`, `Nᵀ * N = 1`, `Rᵀ * N = 0`, `R * Rᵀ + N * Nᵀ = 1`, `Σ * N = 0`, and `LinearMap.ker Σ.toLin' ≤ LinearMap.ker Rᵀ.toLin'`; strict positive definiteness of `Rᵀ * Σ * R`, spectral reconstruction `R * (Rᵀ * Σ * R) * Rᵀ = Σ`, and spectral existence `Matrix.PosSemidef.exists_isRangeNullBasis` via `Matrix.IsHermitian.eigenvectorBasis`.
3. **Strong calibration (`ProbabilityTheory.IsStronglyCalibrated`)**: a predictor `(uBar, ΣBar)` is strongly calibrated for `uStar` under `P` if for every range–nullspace basis `(R, N)` of `ΣBar`, the whitened range projection `((CFC.sqrt (Rᵀ * ΣBar * R))⁻¹ * Rᵀ) (uBar - uStar)` has standard multivariate normal law `multivariateGaussian 0 1` while the nullspace projection `Nᵀ (uBar - uStar)` vanishes `P`-almost surely.
4. **Basis invariance and distributional characterizations**: equivalence with `HasLaw (fun ω ↦ uBar ω - uStar ω) (multivariateGaussian 0 ΣBar) P` for any positive-semidefinite `ΣBar` (`ProbabilityTheory.isStronglyCalibrated_iff_sub_hasLaw`), sufficiency of a single range–nullspace basis (`ProbabilityTheory.isStronglyCalibrated_of_rangeNullBasis`), target–mean symmetry (`ProbabilityTheory.isStronglyCalibrated_symm`), full-rank inverse-square-root equivalence (`ProbabilityTheory.isStronglyCalibrated_iff_invSqrt_sub_hasLaw_one`), and directional standard normal and uniform probability-integral-transform marginals (`ProbabilityTheory.hasLaw_inner_sub_of_isStronglyCalibrated`, `ProbabilityTheory.hasLaw_cdf_inner_sub_of_isStronglyCalibrated`, `ProbabilityTheory.isUniform_cdf_inner_sub_of_isStronglyCalibrated`).
5. **Linear pushforwards, Gaussian marginalization, and idempotent precision approximations**: strong-calibration preservation under affine maps (`ProbabilityTheory.IsStronglyCalibrated.toEuclideanLin_comp`) and independent centered Gaussian perturbations (`ProbabilityTheory.IsStronglyCalibrated.add_indep_gaussian`), marginal law of binding a linear-Gaussian kernel against a multivariate Gaussian (`ProbabilityTheory.bind_linearGaussianKernel_multivariateGaussian`), and automatic strong calibration of symmetric `G`-idempotent precision approximations (`ProbabilityTheory.isStronglyCalibrated_precisionApprox_of_idempotent`).
6. **Concrete `Fin 2` witnesses**: positive singular, positive-definite anisotropic, and negative calibration witnesses (`ProbabilityTheory.exists_singular_isStronglyCalibrated_fin_two`, `ProbabilityTheory.exists_posDef_isStronglyCalibrated_fin_two`, `ProbabilityTheory.exists_not_isStronglyCalibrated_fin_two`).

**Main declarations**

- `Matrix.IsOrthonormalCols.transpose_mul_self`, `Matrix.IsOrthonormalCols.toEuclideanLin_injective`, `Matrix.IsOrthonormalCols.posDef_transpose_mul_mul`, `Matrix.IsOrthonormalCols.posDef_transpose_mul_mul_of_range_le`.
- `Matrix.IsRangeNullBasis`, `Matrix.isRangeNullBasis_def`, `Matrix.isRangeNullBasis_iff`, `Matrix.IsRangeNullBasis.ker_eq_range_null`, `Matrix.IsRangeNullBasis.posDef_range`, `Matrix.IsRangeNullBasis.range_mul_transpose_self`, `Matrix.IsRangeNullBasis.range_eq_range`, `Matrix.PosSemidef.exists_isRangeNullBasis`.
- `ProbabilityTheory.IsStronglyCalibrated`, `ProbabilityTheory.isStronglyCalibrated_def`, `ProbabilityTheory.isStronglyCalibrated_iff`, `ProbabilityTheory.isStronglyCalibrated_iff_sub_hasLaw`, `ProbabilityTheory.isStronglyCalibrated_of_rangeNullBasis`, `ProbabilityTheory.isStronglyCalibrated_symm`, `ProbabilityTheory.isStronglyCalibrated_iff_invSqrt_sub_hasLaw_one`, `ProbabilityTheory.hasLaw_inner_sub_of_isStronglyCalibrated`, `ProbabilityTheory.hasLaw_cdf_inner_sub_of_isStronglyCalibrated`, `ProbabilityTheory.isUniform_cdf_inner_sub_of_isStronglyCalibrated`.
- `ProbabilityTheory.IsStronglyCalibrated.toEuclideanLin_comp`, `ProbabilityTheory.IsStronglyCalibrated.add_indep_gaussian`, `ProbabilityTheory.bind_linearGaussianKernel_multivariateGaussian`, `ProbabilityTheory.isStronglyCalibrated_precisionApprox_of_idempotent`.
- `ProbabilityTheory.exists_singular_isStronglyCalibrated_fin_two`, `ProbabilityTheory.exists_posDef_isStronglyCalibrated_fin_two`, `ProbabilityTheory.exists_not_isStronglyCalibrated_fin_two`.

**Literature-linked results**

- *theorem, close match* — Range-nullspace orthogonal decomposition, deterministic nullspace agreement and range whitening under strong calibration, stability under independent Gaussian noise and linear conditioning, and idempotent precision witnesses. (37 declarations; Cockayne, Oates, Sullivan & Girolami 2019)

**Sources**: [Cockayne, Oates, Sullivan & Girolami 2019](https://doi.org/10.1137/17m1139357), *Bayesian Probabilistic Numerical Methods*; Anderson 2003, *An Introduction to Multivariate Statistical Analysis*; [Gelman, Carlin, Stern & Rubin 1995](https://doi.org/10.1201/9780429258411), *Bayesian Data Analysis*


### Stuart's Well-Posedness Theory for Infinite-Dimensional Bayesian Inverse Problems

`PaperLib.Statistics.Bayesian.StuartWellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Bayesian/StuartWellPosedness.lean) · 23 public theorems · 1 definitions · 827 lines

Infinite-dimensional Bayesian inverse problem well-posedness under Stuart's potential regularity assumptions (Stuart 2010; Dashti–Stuart 2017), combining `ProbabilityTheory.gibbsPosterior` and `InformationTheory.hellingerDist` with Fernique-type quadratic exponential prior integrability (`IsGaussian.exists_integrable_exp_sq`).

**Main declarations**

- `ProbabilityTheory.IsStuartPotential`, `ProbabilityTheory.isStuartPotential_def`, `ProbabilityTheory.isStuartPotential_iff`, `ProbabilityTheory.isStuartPotential_of_nonneg`: Stuart's four potential assumptions (sub-quadratic lower bound, local upper bound, local state Lipschitz continuity, and sub-exponential-quadratic local data Lipschitz continuity), together with field accessors (`lower_bound`, `upper_bound`, `lipschitz_state`, `lipschitz_data`), state continuity (`continuous_state`), and Borel state measurability (`measurable_state`).
- `ProbabilityTheory.exists_ball_measure_pos_of_isProbabilityMeasure`: every Borel probability measure on a seminormed additive commutative group assigns positive mass to some open ball centered at `0`.
- `ProbabilityTheory.gibbsPosterior_absolutelyContinuous`, `ProbabilityTheory.IsStuartPotential.integrable_exp_neg`, `ProbabilityTheory.IsStuartPotential.gibbsPartition_pos`, `ProbabilityTheory.IsStuartPotential.exists_gibbsPartition_lower_bound`, `ProbabilityTheory.IsStuartPotential.isProbabilityMeasure_gibbsPosterior`, `ProbabilityTheory.IsStuartPotential.gibbsPosterior_absolutelyContinuous`, `ProbabilityTheory.IsStuartPotential.rnDeriv_gibbsPosterior`, `ProbabilityTheory.IsStuartPotential.exists_hellingerDist_gibbsPosterior_le`: Stuart's well-posedness theorem under any probability prior satisfying Fernique integrability `∃ c > 0, Integrable (fun z ↦ Real.exp (c * ‖z‖ ^ 2)) μ₀` (existence, normalization, absolute continuity, Radon–Nikodym formula, uniform local partition lower bound, and local Lipschitz Hellinger stability in the data without assuming nonnegativity of the potential).
- `ProbabilityTheory.IsStuartPotential.wellPosed_of_isGaussian`, `ProbabilityTheory.IsStuartPotential.wellPosed_of_isGaussian_prod`: Gaussian and product-Gaussian prior specializations discharging Fernique integrability automatically via `IsGaussian.exists_integrable_exp_sq`.
- `ProbabilityTheory.isStuartPotential_quadratic_witness`, `ProbabilityTheory.not_isStuartPotential_indicator_zero`, `ProbabilityTheory.exists_isStuartPotential_not_integrable_exp_neg_laplaceMeasure`: positive nontrivial witness on `(ℝ, gaussianReal 0 1)`, negative non-tautology witness, and sharpness counterexample showing that Stuart's potential hypotheses fail posterior normalizability under a standard Laplace prior without super-exponential Fernique tail decay.

**Literature-linked results**

- *theorem, close match* — Fernique exponential-moment integrability, partition positivity, probability-measure normalization, and local Hellinger Lipschitz well-posedness of infinite-dimensional Gaussian-prior Bayesian inverse problems. (23 declarations; Stuart 2010)

**Sources**: [Stuart 2010](https://doi.org/10.1017/s0962492910000061), *Inverse problems: A Bayesian perspective*; [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Conjugate Variational Inference for Strongly Super-Gaussian Regression

`PaperLib.Statistics.Bayesian.SuperGaussianConjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Bayesian/SuperGaussianConjugate.lean) · 55 public theorems · 18 definitions · 793 lines

Paper-independent, universe-polymorphic formalization of conjugate variational updates, profile ELBOs, predictive second-moment updates, and EM coordinate-surrogate optimality for Type I (heavy-tailed Normal-Gamma conjugate) and Type II (logistic Gaussian conjugate) strongly super-Gaussian (SSG) regression models.

**Public declarations** (extracted from source; the module docstring lists none)

`HasNonzeroRows`, `hasNonzeroRows_def`, `hasNonzeroRows_iff`, `emCoordinateSurrogate`, `emCoordinateSurrogate_def`, `emCoordinateSurrogate_apply`, `emCoordinateSurrogate_sqrt`, `emCoordinateSurrogate_le_sqrt`, `emCoordinateSurrogate_eq_sqrt_iff`, `typeIVarShape`, `typeIVarShape_def`, `typeIVarShape_apply`, `typeIVarShape_pos`, `typeIVarPrecision`, `typeIVarPrecision_def`, `typeIVarPrecision_apply`, `typeIVarCov`, `typeIVarCov_def`, `typeIVarCov_apply`, `typeIVarMean`, `typeIVarMean_def`, `typeIVarMean_apply`, `typeIVarRate`, `typeIVarRate_def`, `typeIVarRate_apply`, `typeIVarPosterior`, `typeIVarPosterior_def`, `typeIProfileELBO`, `typeIProfileELBO_def`, `typeIProfileELBO_apply`, `typeIKappa`, `typeIKappa_def`, `typeIKappa_apply`, `typeIEmUpdate`, `typeIEmUpdate_def`, `typeIEmUpdate_apply`, `posDef_typeIVarPrecision`, `posDef_typeIVarCov`, `typeIVarRate_eq_sum_sq`, `le_typeIVarRate` …

**Literature-linked results**

- *theorem, close match* — EM coordinate-surrogate optimality at √κ, positive definiteness and probability normalization of Type I Normal-Gamma variational posteriors, second-moment κ identity, and nontrivial witnesses. (36 declarations; Palmer, Kreutz-Delgado & Makeig 2010)
- *theorem, close match* — Positive definiteness, probability-measure validity, predictive second-moment integration identity, and strict positivity of Type II logistic variational EM updates. (19 declarations; Jaakkola & Jordan 2000)

**Sources**: [Palmer, Kreutz-Delgado & Makeig 2010](https://doi.org/10.1007/978-3-642-15995-4_38), *Strong Sub- and Super-Gaussianity*; [Jaakkola & Jordan 2000](https://doi.org/10.1023/a:1008932416310), *Bayesian parameter estimation via variational methods*; [Bishop 2006](https://openalex.org/W1506806321), *Pattern Recognition and Machine Learning (Information Science and Statistics)*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Strongly Super-Gaussian Potentials, Tangent Minorizers, and Likelihood Kernels

`PaperLib.Statistics.Bayesian.SuperGaussianTangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Bayesian/SuperGaussianTangent.lean) · 85 public theorems · 18 definitions · 1,159 lines

Strongly super-Gaussian (SSG) log-density potentials, convex-duality tangent minorizers (Palmer--Wipf--Kreutz-Delgado--Rao), canonical heavy-tailed and logistic SSG potentials, and Type I and Type II SSG regression likelihood kernels with quadratic tangent minorizers.

**Main declarations**

- `ProbabilityTheory.IsSuperGaussianPotential`, `ProbabilityTheory.IsRegularSuperGaussianPotential`, `ProbabilityTheory.HasLipschitzSqPotential`: regularity, convexity, monotonicity, and squared-input Lipschitz predicates for strongly super-Gaussian potentials.
- `ProbabilityTheory.tangentSlope`, `ProbabilityTheory.tangentIntercept`, `ProbabilityTheory.tangentSlope_nonpos`, `ProbabilityTheory.hasDerivAt_tangentSlope`, `ProbabilityTheory.hasDerivAt_tangentIntercept`, `ProbabilityTheory.deriv_tangentIntercept_eq_neg_sq_mul_deriv_tangentSlope`, `ProbabilityTheory.tangentMinorizer_log_le`, `ProbabilityTheory.tangentMinorizer_log_eq_iff`: quadratic tangent slope and intercept with calculus and convex-duality minorization API.
- `ProbabilityTheory.ssgLikelihood`, `ProbabilityTheory.ssgTangentMinorizer`, `ProbabilityTheory.ssgTangentMinorizer_le_ssgLikelihood`, `ProbabilityTheory.ssgTangentMinorizer_eq_ssgLikelihood_iff`: general strongly super-Gaussian likelihood functions and exact-contact Gaussian-form tangent minorizers.
- `ProbabilityTheory.laplacePotential`, `ProbabilityTheory.studentTPotential`, `ProbabilityTheory.logisticPotential`, `ProbabilityTheory.exp_logisticPotential_sq_eq`, `ProbabilityTheory.isSuperGaussianPotential_laplacePotential`, `ProbabilityTheory.isRegularSuperGaussianPotential_studentTPotential`, `ProbabilityTheory.hasLipschitzSqPotential_studentTPotential`, `ProbabilityTheory.isSuperGaussianPotential_logisticPotential`: canonical SSG potentials and their regularity, convexity, and Lipschitz properties.
- `ProbabilityTheory.typeISsgPartition`, `ProbabilityTheory.typeISsgMoment`, `ProbabilityTheory.HasTypeISsgMoments`, `ProbabilityTheory.typeISsgUnnormLikelihood`, `ProbabilityTheory.typeISsgDensity`, `ProbabilityTheory.typeISsgTangentMinorizer`, `ProbabilityTheory.typeIISsgUnnormLikelihood`, `ProbabilityTheory.typeIISsgTangentMinorizer`, `ProbabilityTheory.typeISsgTangentMinorizer_le`, `ProbabilityTheory.typeIISsgTangentMinorizer_le`: Type I and Type II SSG regression kernels, normalization moments, tangent minorizers, and concrete Student-$t$ witnesses.

**Literature-linked results**

- *theorem, close match* — Convexity-in-t² tangent minorization inequalities, exact touching at t = ξ², regularity of Laplace and Student-t SSG potentials, and global quadratic minorization for Type I SSG regression. (70 declarations; Palmer, Kreutz-Delgado & Makeig 2010)
- *theorem, close match* — Strong super-Gaussianity of the logistic potential, global Lipschitz derivative bound, and exact quadratic tangent minorization of the logistic regression likelihood. (15 declarations; Jaakkola & Jordan 2000)

**Sources**: [Palmer, Kreutz-Delgado & Makeig 2010](https://doi.org/10.1007/978-3-642-15995-4_38), *Strong Sub- and Super-Gaussianity*; [Jaakkola & Jordan 2000](https://doi.org/10.1023/a:1008932416310), *Bayesian parameter estimation via variational methods*; [Bishop 2006](https://openalex.org/W1506806321), *Pattern Recognition and Machine Learning (Information Science and Statistics)*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Symbolic Expression Trees and Ordered Symbolic Forests

`PaperLib.Statistics.Bayesian.SymbolicTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Bayesian/SymbolicTree.lean) · 63 public theorems · 18 definitions · 690 lines

This module develops universe-polymorphic algebraic expression trees (`Statistics.SymbolicTree`) built from unary operators, binary operators, and input features, together with their structural complexity measures (depth, operator count, leaf count, node count, and depth-stratified counts), prefix-free preorder encodings, countability and bounded-complexity finiteness, and ordered symbolic forests with linear design-matrix evaluation. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Statistics.SymbolicTree`: inductive symbolic expression tree over unary operators `OpU`, binary operators `OpB`, and leaf features `Feat`.
- `Statistics.SymbolicTree.depth`, `Statistics.SymbolicTree.opCount`, `Statistics.SymbolicTree.leafCount`, `Statistics.SymbolicTree.nodeCount`, `Statistics.SymbolicTree.opCountAtDepth`, `Statistics.SymbolicTree.leafCountAtDepth`: structural complexity invariants and depth-stratified counts.
- `Statistics.SymbolicTree.preorderCode`, `Statistics.SymbolicTree.opList`, `Statistics.SymbolicTree.featList`, `Statistics.SymbolicTree.opFreq`, `Statistics.SymbolicTree.featFreq`, `Statistics.SymbolicTree.eval`: preorder traversal encodings, symbol frequency counts, and semantic evaluation.
- `Statistics.SymbolicForest`, `Statistics.forestOpCount`, `Statistics.forestLeafCount`, `Statistics.forestEval`, `Statistics.symbolicDesignMatrix`: ordered `K`-tree symbolic forests, aggregate complexity counts, affine-linear evaluation, and design matrices.

**Main results**

- `Statistics.SymbolicTree.leafCount_pos`, `Statistics.SymbolicTree.leafCount_le_opCount_add_one`, `Statistics.SymbolicTree.nodeCount_eq_opCount_add_leafCount`, `Statistics.SymbolicTree.nodeCount_le_two_mul_opCount_add_one`, `Statistics.SymbolicTree.depth_le_opCount`: structural bounds relating leaf, operator, node counts, and tree depth.
- `Statistics.SymbolicTree.opCountAtDepth_eq_zero_of_depth_lt`, `Statistics.SymbolicTree.leafCountAtDepth_eq_zero_of_depth_lt`, `Statistics.SymbolicTree.sum_opCountAtDepth_eq_opCount`, `Statistics.SymbolicTree.sum_leafCountAtDepth_eq_leafCount`, `Statistics.SymbolicTree.sum_opFreq_eq_opCount`, `Statistics.SymbolicTree.sum_featFreq_eq_leafCount`: depth-stratified and frequency-sum identities.
- `Statistics.SymbolicTree.encode_injective`, `Statistics.instCountableSymbolicTree`, `Statistics.SymbolicTree.finite_opCount_le`: injectivity of preorder encodings, countability over countable alphabets, and finiteness under bounded operator counts.
- `Statistics.forestLeafCount_le_forestOpCount_add`, `Statistics.finite_forestOpCount_le`, `Statistics.symbolicDesignMatrix_mulVec`: forest complexity bounds, bounded-complexity finiteness, and equivalence between design-matrix multiplication and affine forest evaluation.

**Literature-linked results**

- *theorem, close match* — Structural leaf-operator-node identities, injectivity and prefix-freeness of preorder Polish codes, countability, finiteness under bounded complexity, and linear forest evaluation via symbolic design matrices. (63 declarations; Flajolet & Sedgewick 2009)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; Breiman, Friedman, Olshen & Stone 1984, *Classification and Regression Trees*


### Scalar Gaussian-Tilted Channel, Log-Partition Potential, and Posterior Overlap

`PaperLib.Statistics.Bayesian.TiltedChannel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Bayesian/TiltedChannel.lean) · 53 public theorems · 5 definitions · 970 lines

This module formalizes the scalar Gaussian-tilted channel of a Borel prior $P_0$ on $\mathbb{R}$: partition function $\mathcal{Z}_{P_0}(t, b)$, tilted posterior $Q_{P_0}(\cdot; t, b)$, posterior mean $f_{P_0}(t, b)$, log-partition potential $\Psi_{P_0}(t)$, and overlap $\Lambda_{P_0}(t)$. It proves polynomial-tilted integrability for $t > 0$, positivity, zero-SNR boundary values, Nishimori normalization $\int \mathcal{Z}_{P_0}(t, \sqrt{t}\,\xi)\,\mathrm{d}\mathcal{N}(0, 1)(\xi) = 1$, second-moment bounds, centered Gaussian closed forms and derivatives, and the sub-Gaussian zero-SNR right-derivative $\Lambda_{P_0}'(0^+) = (\int x^2\,\mathrm{d}P_0(x))^2$.

**Main declarations**

- `ProbabilityTheory.tiltedPartitionZ`, `ProbabilityTheory.tiltedPosterior`, `ProbabilityTheory.tiltedPosteriorMean`, `ProbabilityTheory.scalarPotentialPsi`, `ProbabilityTheory.scalarOverlapLambda`: partition function, tilted posterior, posterior mean, log-partition potential, and overlap map.
- `ProbabilityTheory.integrable_pow_mul_exp_tilted`, `ProbabilityTheory.tiltedPartitionZ_pos_of_pos`, `ProbabilityTheory.isProbabilityMeasure_tiltedPosterior`, `ProbabilityTheory.integral_tiltedPartitionZ_gaussianReal`, `ProbabilityTheory.scalarOverlapLambda_le_integral_sq`: tilted integrability, positivity, Nishimori normalization, and second-moment overlap bound.
- `ProbabilityTheory.tiltedPartitionZ_gaussianReal`, `ProbabilityTheory.tiltedPosterior_gaussianReal`, `ProbabilityTheory.tiltedPosteriorMean_gaussianReal`, `ProbabilityTheory.scalarPotentialPsi_gaussianReal`, `ProbabilityTheory.scalarOverlapLambda_gaussianReal`, `ProbabilityTheory.hasDerivWithinAt_scalarPotentialPsi_gaussianReal`, `ProbabilityTheory.hasDerivAt_scalarPotentialPsi_gaussianReal`, `ProbabilityTheory.deriv_scalarPotentialPsi_gaussianReal`, `ProbabilityTheory.hasDerivWithinAt_scalarOverlapLambda_gaussianReal`, `ProbabilityTheory.hasDerivAt_scalarOverlapLambda_gaussianReal`, `ProbabilityTheory.deriv_scalarOverlapLambda_gaussianReal`: centered Gaussian closed forms.
- `ProbabilityTheory.hasSubgaussianMGF_id_gaussianReal`, `ProbabilityTheory.abs_exp_sub_one_le_mul_exp_max`, `ProbabilityTheory.HasSubgaussianMGF.integrable_exp_mul_abs`, `ProbabilityTheory.HasSubgaussianMGF.memLp_two_exp_mul_abs`, `ProbabilityTheory.HasSubgaussianMGF.memLp_two_abs_pow`, `ProbabilityTheory.HasSubgaussianMGF.integral_exp_mul_abs_le`, `ProbabilityTheory.hasDerivWithinAt_scalarOverlapLambda_zero_of_hasSubgaussianMGF`: sub-Gaussian witness, exponential and $L^2$ envelope bounds, and zero-SNR right-derivative.

**Literature-linked results**

- *theorem, close match* — Polynomial-tilted integrability, Nishimori unit-integral normalization, second-moment bounds, exact centered-Gaussian closed forms, and sub-Gaussian zero-SNR right derivative Λ'_{P₀}(0⁺) = m₂². (53 declarations; Barbier, Dia, Macris et al. 2016)

**Sources**: [Barbier, Dia, Macris et al. 2016](https://doi.org/10.48550/arxiv.1606.04142), *Mutual information for symmetric rank-one matrix estimation: A proof of the replica formula*; Nishimori 2001, *Statistical Physics of Spin Glasses and Information Processing: An Introduction*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Tweedie's Score Formula, Free-Energy Negentropy Identity, and Small-SNR Remainder

`PaperLib.Statistics.Bayesian.TweedieFreeEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Bayesian/TweedieFreeEnergy.lean) · 14 public theorems · 1 definitions · 911 lines

This module establishes the duality between the additive Gaussian smoothing channel at variance $\tau = t^{-1} > 0$ and the scalar Gaussian-tilted channel at signal-to-noise parameter $t \ge 0$ for a Borel probability prior $P_0$ on $\mathbb{R}$. It proves the density factorization $q_\tau(y) = \phi_\tau(y)\mathcal{Z}_{P_0}(\tau^{-1}, y / \tau)$, Tweedie's score formula $q_\tau'(y) / q_\tau(y) = (f_{P_0}(\tau^{-1}, y / \tau) - y) / \tau$, spatial integration by parts $\int y q_\tau'(y)\,\mathrm{d}y = -1$, and the Fisher–overlap identity $J_{P_0}(\tau) = (\Lambda_{P_0}(\tau^{-1}) - m_2 + \tau) / \tau^2$; deduces unconditional nonnegativity $\Psi_{P_0}(t) \ge 0$, the differential-negentropy representation of $\Psi_{P_0}(t)$, and the mutual-information–overlap derivative $2\Psi_{P_0}'(t) = \Lambda_{P_0}(t)$ via de Bruijn's identity; and proves the quantitative $O(t^{3/2})$ small-SNR Taylor remainder for $\Lambda_{P_0}(t)$ under sub-Gaussian moment generating function control together with an explicit centered Gaussian witness.

**Main declarations**

- `ProbabilityTheory.gaussianSmoothedPDF_eq_mul_tiltedPartitionZ`, `ProbabilityTheory.deriv_gaussianSmoothedPDF_div_eq`, `ProbabilityTheory.integrable_mul_deriv_gaussianSmoothedPDF`, `ProbabilityTheory.integral_mul_deriv_gaussianSmoothedPDF_eq_neg_one`, `ProbabilityTheory.gaussianSmoothedFisherInfo_eq`: Gaussian-tilted marginal factorization, Tweedie's posterior-mean score formula, integration by parts, and Fisher–overlap bridge.
- `ProbabilityTheory.scalarPotentialPsi_nonneg`, `ProbabilityTheory.integrable_tiltedPartitionZ_mul_log_gaussianReal`, `ProbabilityTheory.scalarPotentialPsi_eq_negentropy`, `ProbabilityTheory.hasDerivAt_scalarPotentialPsi`, `ProbabilityTheory.two_mul_deriv_scalarPotentialPsi`: free-energy nonnegativity, random entropic integrability, negentropy representation, and I–MMSE derivative identity.
- `ProbabilityTheory.exists_abs_scalarOverlapLambda_sub_le_of_hasSubgaussianMGF`, `ProbabilityTheory.exists_gaussianReal_pos_and_abs_scalarOverlapLambda_sub_le`: quantitative $O(t^{3/2})$ small-SNR Taylor remainder under sub-Gaussian MGF bounds and nontrivial centered Gaussian witness.

**Literature-linked results**

- *theorem, close match* — Gaussian-smoothed density factorization via Z_{P₀} and Tweedie's empirical Bayes score identity q'_τ(y) / q_τ(y) = (f_{P₀}(τ⁻¹, y / τ) - y) / τ. (4 declarations; Efron 2011)
- *theorem, close match* — Fisher-overlap identity, differential-negentropy representation and nonnegativity of Ψ_{P₀}(t), the free-energy I-MMSE derivative 2 Ψ'_{P₀}(t) = Λ_{P₀}(t), and small-SNR overlap remainders. (10 declarations; Barbier, Dia, Macris et al. 2016)

**Sources**: [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie’s Formula and Selection Bias*; [Barbier, Dia, Macris et al. 2016](https://doi.org/10.48550/arxiv.1606.04142), *Mutual information for symmetric rank-one matrix estimation: A proof of the replica formula*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; Nishimori 2001, *Statistical Physics of Spin Glasses and Information Processing: An Introduction*


### Nugget Covariance, Generalized Least Squares, and Universal Kriging

`PaperLib.Statistics.Bayesian.UniversalKriging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Bayesian/UniversalKriging.lean) · 70 public theorems · 14 definitions · 889 lines

This module formalizes nugget-regularized covariance matrices, generalized least squares (GLS) trend estimation, profile and concentrated Gaussian log-likelihood optimization, and universal kriging best linear unbiased prediction (BLUP) mean and Schur-complement variance formulas:

1. **Nugget regularization (`ProbabilityTheory.nuggetMatrix`)**: symmetry, Hermitian preservation, and positive definiteness of $\Psi + \tau I_n$ under positive semidefinite $\Psi$ with $\tau > 0$ or positive definite $\Psi$ with $\tau \ge 0$.
2. **Generalized least squares (`ProbabilityTheory.glsGramMatrix`, `ProbabilityTheory.glsDispersionMatrix`, `ProbabilityTheory.glsEstimator`, `ProbabilityTheory.krigingDualWeights`, `ProbabilityTheory.glsResidualSq`)**: positive definiteness of $F^\top \Psi^{-1} F$ and $(F^\top \Psi^{-1} F)^{-1}$, normal equations, residual orthogonality $F^\top \hat{\alpha} = 0$, Mahalanobis Pythagorean decomposition, and unique global optimality (`iff`).
3. **Profile maximum likelihood (`ProbabilityTheory.glsVarianceMLE`, `ProbabilityTheory.gaussianProfileLogLik`, `ProbabilityTheory.gaussianConcLogLik`)**: closed-form evaluation at $\hat{\sigma}^2 = |n|^{-1} q$ and unique global maximization over $\sigma^2 > 0$ (`iff`).
4. **Universal kriging interpolation and Schur variance (`ProbabilityTheory.krigingDiscrepancy`, `ProbabilityTheory.krigingMean`, `ProbabilityTheory.krigingVariance`)**: exact training-site interpolation $\mu_{\mathrm{UK}} = y_i$ and $\Sigma_{\mathrm{UK}} = 0$, Schur-complement predictive variance nonnegativity via `Matrix.fromBlocks`, and a concrete nontrivial two-node witness on `Fin 2`.

**Main declarations**

- `ProbabilityTheory.nuggetMatrix`: nugget-regularized matrix $\Psi + \tau I_n$.
- `ProbabilityTheory.glsGramMatrix`, `ProbabilityTheory.glsDispersionMatrix`: GLS precision Gram matrix $F^\top \Psi^{-1} F$ and dispersion matrix $\Gamma = (F^\top \Psi^{-1} F)^{-1}$.
- `ProbabilityTheory.glsEstimator`, `ProbabilityTheory.krigingDualWeights`: GLS trend estimator $\hat{\beta} = \Gamma F^\top \Psi^{-1} y$ and dual kriging weights $\hat{\alpha} = \Psi^{-1}(y - F\hat{\beta})$.
- `ProbabilityTheory.glsResidualSq`, `ProbabilityTheory.glsVarianceMLE`, `ProbabilityTheory.gaussianProfileLogLik`, `ProbabilityTheory.gaussianConcLogLik`: Mahalanobis residual quadratic form, profile variance MLE $\hat{\sigma}^2$, and full and concentrated Gaussian log-likelihood objectives.
- `ProbabilityTheory.krigingDiscrepancy`, `ProbabilityTheory.krigingMean`, `ProbabilityTheory.krigingVariance`: universal kriging trend-discrepancy vector, predictive mean, and predictive variance.

**Literature-linked results**

- *theorem, close match* — Positive definiteness of GLS dispersion, Gauss-Markov quadratic optimality of the GLS trend estimator, and global profile Gaussian log-likelihood maximization. (37 declarations; Stein & Corsten 1991)
- *theorem, close match* — Positive definiteness under nugget regularization, unbiasedness, exact noiseless site interpolation, and Schur-complement variance nonnegativity for universal kriging. (33 declarations; Cressie 1993)

**Sources**: [Stein & Corsten 1991](https://doi.org/10.2307/2532147), *Universal Kriging and Cokriging as a Regression Procedure*; [Cressie 1993](https://doi.org/10.1002/9781119115151), *Statistics for Spatial Data*; [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*


