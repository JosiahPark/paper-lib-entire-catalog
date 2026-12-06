# Gaussian Process

Area `PaperLib.Statistics.GaussianProcess` of DeepMind's PaperLib: 34 modules, 1,145 public theorems, 194 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AskeyEvenDensity` | 18 | Even-Dimension Askey Mixing Density and Abel Differential Identity |
| `AskeyResidualTransform` | 6 | Askey Divided-Difference Residual Transform |
| `Calibration` | 66 | Gaussian Process Bayesian Calibration, Discrepancy Laws, and Empirical Bayes Priors |
| `CascadeProcess` | 62 | Multi-stage Cascade Processes, Uncertainty Propagation, and Restricted GP Information Gain |
| `Concentration` | 41 | Self-Normalized Gaussian Process Concentration and Uniform RKHS Confidence Bounds |
| `ConfidenceTube` | 30 | Gaussian Process Information Gain and Self-Normalized RKHS Concentration |
| `ContinuousPaths` | 55 | Continuous-Path Multi-Output Gaussian Processes and Rank-1 Kriging |
| `Defs` | 48 | Gaussian Process Posterior Predictors and Squared-Exponential Kernels |
| `DerivativeKernel` | 35 | Derivative Reproducing Kernels and Partial-Observation Conditioning |
| `Differentiation` | 33 | Mean-Square Differentiation of Gaussian Processes |
| `GneitingSpaceTime` | 5 | Gneiting Nonseparable Space-Time Covariance Class |
| `InformationGain` | 56 | Gaussian Process Posterior Ridge Identities and Maximal Information Gain |
| `Kernel` | 24 | Anisotropic Gaussian RBF Kernels, Loewner Dominance, and Kriging Schur Bounds |
| `KroneckerSpatialTemporal` | 66 | Spatial-Temporal Kronecker Gaussian Processes, OU Forward Marginals, and Score Objectives |
| `MultivariateIsotonicLimit` | 39 | Multivariate Isotonic Limit Gaussian Processes and Product-Min-Sum Kernels |
| `NeuralKernel/BivariateGaussian` | 5 | Bivariate Centered Gaussian Expectations for Neural Activation Kernels |
| `NeuralKernel/Defs` | 46 | Neural Network Gaussian Process Activation Kernels and Bivariate Covariance Matrices |
| `NeuralKernel/PositiveSemidef` | 14 | Positive Semidefiniteness of Induced Neural Activation Kernels and Witnesses |
| `PaciorekKernel` | 33 | Non-Stationary Paciorek–Schervish Gaussian and Matérn Kernels |
| `Posterior` | 48 | Gaussian Process Posterior Regression, Regularity, and Confidence Tightening |
| `RKHSBound` | 40 | Reproducing Kernel Kriging Error Bounds and Bull's Uniform Expected Improvement Inequality |
| `RationalQuadratic` | 44 | Rational Quadratic Gaussian Process Covariance Kernels |
| `SequentialConditioning` | 15 | Sequential Conditioning of Continuous-Path Multi-Output Gaussian Processes |
| `SequentialKriging/ConditionalGaussianFamily` | 18 | Conditionally Independent Gaussian Process Families and Disintegration |
| `SequentialKriging/Convergence` | 17 | Equicontinuity, Polarization, and Deterministic Uniform Convergence of Sequential Kriging |
| `SequentialKriging/Kernel` | 31 | Sequential Kriging Kernels and Hilbert-Space Orthogonal Projection Realization |
| `SequentialKriging/MartingaleLimit` | 20 | Sequential Kriging Martingale Limits and Unconditional Covariance Convergence |
| `SequentialKriging/OneStepUpdate` | 18 | One-Step Sequential Kriging Update Operators and Conditioning |
| `SequentialKriging/PathIntegrability` | 14 | Banach-Space Martingale Convergence, Gaussian Path Integrability, and Kriging Regularity |
| `SequentialKriging/RankOneUpdate` | 14 | Rank-1 Sequential Kriging Updates, Variance Monotonicity, and Site Interpolation |
| `SequentialKriging/SequentialUpdate` | 26 | Recursive Sequential Kriging Along Adaptive Observation Sequences |
| `SequentialSampling` | 33 | Canonical GP Posterior Path Laws, Sequential Conditioning, and Truncated Sampling |
| `SquaredExponential` | 83 | Isotropic and Anisotropic Squared-Exponential Gaussian Process Kernels |
| `StationaryKernels` | 42 | Stationary Covariance Kernels for Gaussian Processes |

### Even-Dimension Askey Mixing Density and Abel Differential Identity

`PaperLib.Statistics.GaussianProcess.AskeyEvenDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/AskeyEvenDensity.lean) · 18 public theorems · 9 definitions · 1,162 lines

For an integer $m \ge 1$, let $Q_\alpha$ denote `ProbabilityTheory.askeyResidualTransform α` with $\alpha = m - 1/2$, and define the residual kernel $R_m(z) = (1 - z)^{m + 1/2} Q_\alpha(z)$ on $(0, 1)$, together with its signed $m$-th derivative $F_m(z) = (-1)^m R_m^{(m)}(z)$, its factored polynomial-derivative envelopes $\widetilde{F}_m, \widetilde{H}_m$, the gamma factor $\gamma_m = \prod_{i=0}^{m-1} (i + 1/2)$, and the Abel mixing density $$g_{2m}(y) = \frac{1}{\pi \gamma_m} \int_0^1 \sqrt{\frac{1 - v}{v}} \left(\frac{1}{2}\widetilde{F}_m\bigl(y + (1 - y)v\bigr) + \widetilde{H}_m\bigl(y + (1 - y)v\bigr)\right)\,\mathrm{d}v.$$ This module proves nonnegativity, continuity on $(0, 1)$, the boundary bound $g_{2m}(y) \le C\,y^{-m}$, integrability of $s^{2m+1} g_{2m}(s^2)$ on $(0, 1)$, and the Abel integral identity $$J_m(y) := \int_y^1 (z - y)^{-1/2} F_m(z)\,\mathrm{d}z = \pi\,\gamma_m \int_y^1 g_{2m}(s)\,\mathrm{d}s, \qquad y \in (0, 1).$$

**Main declarations**

- `ProbabilityTheory.askeyEvenResidual`: the residual kernel $R_m(z)$.
- `ProbabilityTheory.askeyEvenGamma`: the normalization product $\gamma_m$.
- `ProbabilityTheory.askeyEvenDensity`: the nonnegative mixing density $g_{2m}(y)$.
- `ProbabilityTheory.integrableOn_askeyEvenDensity`: integrability of $s^{2m+1} g_{2m}(s^2)$.
- `ProbabilityTheory.askeyEvenAbelTransform`: the half-order Abel transform $J_m(y)$.
- `ProbabilityTheory.askeyEvenAbelTransform_eq_integral_density`: the differential integral identity $J_m(y) = \pi\,\gamma_m \int_y^1 g_{2m}(s)\,\mathrm{d}s$.

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Gneiting 2002](https://doi.org/10.1006/jmva.2001.2056), *Compactly Supported Correlation Functions*


### Askey Divided-Difference Residual Transform

`PaperLib.Statistics.GaussianProcess.AskeyResidualTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/AskeyResidualTransform.lean) · 6 public theorems · 3 definitions · 733 lines

This module introduces and studies the integral transform $$Q_\alpha(z) = \int_0^1 \frac{\alpha}{2} w^{-1/2} (1 + \sqrt{w})^{-(\alpha + 1)}\,\mathrm{d}u, \qquad w = 1 - u + uz,$$ which satisfies the divided-difference identity $(1 - z)\,Q_\alpha(z) = (1 + \sqrt{z})^{-\alpha} - 2^{-\alpha}$ for $z > 0$.

**Main declarations**

- `ProbabilityTheory.askeyResidualTransform`: the integral transform $Q_\alpha(z)$.
- `ProbabilityTheory.one_sub_mul_askeyResidualTransform`: $(1 - z)\,Q_\alpha(z) = (1 + \sqrt{z})^{-\alpha} - 2^{-\alpha}$ for $z > 0$.
- `ProbabilityTheory.isCompletelyMonotoneOnIoi_askeyResidualTransform`: complete monotonicity of $Q_\alpha$ on $(0, \infty)$ for $\alpha \ge 0$.
- `ProbabilityTheory.askeyResidualTransform_le`: uniform bound $Q_\alpha(z) \le \alpha$ on $(0, \infty)$.
- `ProbabilityTheory.abs_iteratedDeriv_askeyResidualTransform_le`: asymptotic bound $|Q_\alpha^{(k)}(z)| \le D_k z^{1/2 - k}$ for $z \in (0, 1]$ and $k \ge 1$.

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; Widder 1941, *The Laplace Transform*; [Gneiting 2002](https://doi.org/10.1006/jmva.2001.2056), *Compactly Supported Correlation Functions*


### Gaussian Process Bayesian Calibration, Discrepancy Laws, and Empirical Bayes Priors

`PaperLib.Statistics.GaussianProcess.Calibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/Calibration.lean) · 66 public theorems · 7 definitions · 992 lines

Flags: 6 formalization caveats

This module develops general Gaussian process (GP) and multivariate normal infrastructure for Kennedy–O'Hagan Bayesian model calibration, surrogate-discrepancy-noise marginalization, multi-target simple-kriging GP conditioning, multivariate Gaussian negative log-likelihood Gibbs posteriors and maximum a posteriori (MAP) estimation, and empirical Bayes Gamma hyperprior moment matching:

1. **Mean-covariance Gaussian processes (`ProbabilityTheory.IsMeanCovGaussianProcess`)**: joint predicate packaging `ProbabilityTheory.IsGaussianProcess` with specified mean function `m` and covariance kernel `K`, canonical path-space realization via `ProbabilityTheory.gaussianProcessLaw`, automatic covariance-kernel positive semidefiniteness, and finite-sample `EuclideanSpace` marginal laws (`IsMeanCovGaussianProcess.hasLaw_toLp`, `IsMeanCovGaussianProcess.hasLaw_toLp_fin`).
2. **Kennedy–O'Hagan additive observation-discrepancy-noise laws**: deterministic mean shifts of multivariate Gaussian random vectors (`HasLaw.const_add_multivariateGaussian`), marginal law of parametric model plus GP discrepancy plus isotropic Gaussian noise (`kohObservation_hasLaw`), hierarchical and mutually independent surrogate-discrepancy-noise marginal laws (`surrogateDiscrepancyObservation_hasLaw`, `iIndepFun.surrogateDiscrepancyObservation_hasLaw`), strict positive definiteness for nonzero noise scale (`posDef_add_add_smul_one`), and Loewner / quadratic-form covariance dominance over surrogate-only and discrepancy-only models.
3. **Multi-target simple-kriging GP conditioning (`ProbabilityTheory.simpleKrigingPredMean`, `ProbabilityTheory.simpleKrigingPredCov`)**: block predictive mean and Schur-complement predictive covariance over arbitrary observation and target index types, exact bridges to scalar `ProbabilityTheory.simpleKrigingMean` and `ProbabilityTheory.simpleKrigingVar`, Schur-complement positive semidefiniteness (`posSemidef_simpleKrigingPredCov`), and Loewner variance reduction (`simpleKrigingPredCov_le`).
4. **Multivariate Gaussian negative log-likelihood and Gibbs Bayes posteriors (`ProbabilityTheory.mvnNegLogLik`)**: exact exponential and logarithmic identities with `TauCeti.Probability.multivariateGaussianPDFReal` on positive-definite covariances, isotropic diagonal reduction at `σ ^ 2 • 1` (`mvnNegLogLik_smul_one`), properness of weighted and unweighted Gibbs posteriors (`isProbabilityMeasure_weightedGibbsPosterior_mvnNegLogLik`, `isProbabilityMeasure_gibbsPosterior_mvnNegLogLik`), and MAP optimality equivalences (`isMaxOn_gibbsDensity_iff_isMinOn_potential`, `isMaxOn_weightedGibbsDensity_iff_isMinOn_sub_log`).
5. **Gamma empirical Bayes hyperprior moment matching (`ProbabilityTheory.gammaMeanMatchRate`, `ProbabilityTheory.gammaMeanStdShape`, `ProbabilityTheory.gammaMeanStdRate`)**: closed-form rate and shape-rate parameterizations matching prescribed prior mean and standard deviation, verified via `TauCeti.Probability.integral_id_gammaMeasure` and `TauCeti.Probability.variance_id_gammaMeasure`, together with concrete `Fin 2` and empirical Bayes non-vacuity and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.IsMeanCovGaussianProcess`, `ProbabilityTheory.isMeanCovGaussianProcess_iff`, `ProbabilityTheory.isMeanCovGaussianProcess_gaussianProcessLaw`, `ProbabilityTheory.IsMeanCovGaussianProcess.hasLaw_toLp`, `ProbabilityTheory.IsMeanCovGaussianProcess.hasLaw_toLp_fin`.
- `ProbabilityTheory.map_const_add_multivariateGaussian`, `ProbabilityTheory.HasLaw.const_add_multivariateGaussian`, `ProbabilityTheory.kohObservation_hasLaw`, `ProbabilityTheory.surrogateDiscrepancyObservation_hasLaw`, `ProbabilityTheory.iIndepFun.surrogateDiscrepancyObservation_hasLaw`, `ProbabilityTheory.posDef_add_add_smul_one`, `ProbabilityTheory.le_add_add_smul_one_left`, `ProbabilityTheory.le_add_add_smul_one_right`, `ProbabilityTheory.dotProduct_mulVec_le_add_add_smul_one_left`, `ProbabilityTheory.dotProduct_mulVec_le_add_add_smul_one_right`.
- `ProbabilityTheory.simpleKrigingPredMean`, `ProbabilityTheory.simpleKrigingPredCov`, `ProbabilityTheory.simpleKrigingPredMean_const_apply`, `ProbabilityTheory.simpleKrigingPredMean_replicateRow_apply`, `ProbabilityTheory.simpleKrigingPredCov_replicateRow_apply`, `ProbabilityTheory.posSemidef_simpleKrigingPredCov_iff`, `ProbabilityTheory.posSemidef_simpleKrigingPredCov`, `ProbabilityTheory.simpleKrigingPredCov_le`.
- `ProbabilityTheory.mvnNegLogLik`, `ProbabilityTheory.multivariateGaussianPDFReal_eq_exp_neg_mvnNegLogLik`, `ProbabilityTheory.log_multivariateGaussianPDFReal_eq_neg_mvnNegLogLik`, `ProbabilityTheory.mvnNegLogLik_smul_one`, `ProbabilityTheory.isProbabilityMeasure_weightedGibbsPosterior_mvnNegLogLik`, `ProbabilityTheory.isProbabilityMeasure_gibbsPosterior_mvnNegLogLik`, `ProbabilityTheory.isMaxOn_gibbsDensity_iff_isMinOn_potential`, `ProbabilityTheory.isMaxOn_weightedGibbsDensity_iff_isMinOn_sub_log`.
- `ProbabilityTheory.gammaMeanMatchRate`, `ProbabilityTheory.gammaMeanStdShape`, `ProbabilityTheory.gammaMeanStdRate`, `ProbabilityTheory.integral_id_gammaMeasure_meanMatch`, `ProbabilityTheory.variance_id_gammaMeasure_meanMatch`, `ProbabilityTheory.integral_id_gammaMeasure_meanStd`, `ProbabilityTheory.variance_id_gammaMeasure_meanStd`.
- `ProbabilityTheory.exists_kohObservation_fin_two_witness`, `ProbabilityTheory.exists_not_posDef_add_add_zero_smul_one_fin_two`, `ProbabilityTheory.exists_posSemidef_simpleKrigingPredCov_fin_two_witness`, `ProbabilityTheory.exists_gammaMeasure_momentMatch_witness`.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; [Kennedy & O'Hagan 2001](https://doi.org/10.1111/1467-9868.00294), *Bayesian Calibration of Computer Models*


### Multi-stage Cascade Processes, Uncertainty Propagation, and Restricted GP Information Gain

`PaperLib.Statistics.GaussianProcess.CascadeProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/CascadeProcess.lean) · 62 public theorems · 12 definitions · 854 lines

Flags: 1 formalization caveat

This module provides reusable, universe-polymorphic foundations for multi-stage cascade processes and their Gaussian-process (GP) surrogate models:

1. **Finite-coordinate $\ell_1$ metrics and box projections**: `ProbabilityTheory.coordL1Dist`, `ProbabilityTheory.prodL1Dist`, `ProbabilityTheory.boxClamp`, and `ProbabilityTheory.boxClampVec`, together with metric properties and coordinatewise contraction bounds.
2. **Domain-restricted maximal GP information gain**: `ProbabilityTheory.gpMaxInfoGainOn`, extending `ProbabilityTheory.gpMaxInfoGain` to compact or bounded subsets `S : Set X` without requiring subtype coercions inside posterior evaluations.
3. **Abstract $N$-stage cascade composition**: `ProbabilityTheory.cascadeStep`, `ProbabilityTheory.cascadeState`, `ProbabilityTheory.cascadeFinal`, `ProbabilityTheory.cascadeOutput`, and additive stage perturbations `ProbabilityTheory.perturbedStage`, with semigroup composition, input-congruence, and domain-invariance laws.
4. **Lipschitz-propagated surrogate standard deviations**: `ProbabilityTheory.cascadePropStdStep` and `ProbabilityTheory.cascadePropStd`, encoding the chain-rule recursive uncertainty bound across multi-stage vector-valued surrogate models.

**Main declarations**

- `ProbabilityTheory.coordL1Dist`, `ProbabilityTheory.prodL1Dist`: finite-coordinate $\ell_1$ distance on `ι → ℝ` and product spaces `(ι → ℝ) × (κ → ℝ)`.
- `ProbabilityTheory.boxClamp`, `ProbabilityTheory.boxClampVec`: symmetric hypercube clamping onto `[-L, L]` and `[-L, L]^ι`, with 1-Lipschitz contraction and exact distance splitting.
- `ProbabilityTheory.gpMaxInfoGainOn`, `ProbabilityTheory.sum_gpPostVar_le_gpMaxInfoGainOn`, `ProbabilityTheory.sum_gpPostStd_le_gpMaxInfoGainOn`: maximal GP information gain restricted to a subset `S : Set X` and Srinivas-type variance/width sum bounds.
- `ProbabilityTheory.cascadeStep`, `ProbabilityTheory.cascadeState`, `ProbabilityTheory.cascadeFinal`, `ProbabilityTheory.cascadeOutput`, `ProbabilityTheory.perturbedStage`: $N$-stage cascade evaluation combinators.
- `ProbabilityTheory.cascadePropStdStep`, `ProbabilityTheory.cascadePropStd`: recursive Lipschitz-propagated uncertainty bounds for multi-stage vector surrogates.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Srinivas, Krause, Kakade & Seeger 2012](https://doi.org/10.1109/tit.2011.2182033), *Information-Theoretic Regret Bounds for Gaussian Process Optimization in the Bandit Setting*


### Self-Normalized Gaussian Process Concentration and Uniform RKHS Confidence Bounds

`PaperLib.Statistics.GaussianProcess.Concentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/Concentration.lean) · 41 public theorems · 3 definitions · 1,058 lines

Anytime-valid kernelized self-normalized noise concentration and uniform reproducing-kernel Hilbert space (RKHS) posterior confidence bounds for sequential Gaussian process regression under conditionally sub-Gaussian observation noise (Chowdhury and Gopalan, 2017; Abbasi-Yadkori, Pál, and Szepesvári, 2011; Ville, 1939), proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.gpSelfNormSq`, `ProbabilityTheory.gpSelfNormSq_succ`, `ProbabilityTheory.gpMixtureSupermartingale`: kernelized self-normalized noise quadratic form, one-step Schur recursion, and Gaussian-mixture exponential process.
- `ProbabilityTheory.integral_exp_hubbardStratonovich_gaussianReal`, `ProbabilityTheory.supermartingale_gpMixtureSupermartingale`, `ProbabilityTheory.noiseFiltration`, `ProbabilityTheory.hasCondSubgaussianMGF_noiseFiltration`: Hubbard--Stratonovich Gaussian identity, supermartingale theorem, and `iIndepFun` bridge.
- `ProbabilityTheory.measureReal_forall_gpSelfNormSq_le`, `ProbabilityTheory.measureReal_forall_abs_sub_gpPostMean_le`, `ProbabilityTheory.measureReal_forall_abs_sub_gpPostMean_le_max`, `ProbabilityTheory.measureReal_forall_abs_sub_gpPostMean_le_of_one_le_sigma`, `ProbabilityTheory.measurable_kernel_of_compactSpace`, `ProbabilityTheory.measureReal_forall_abs_sub_gpPostMean_le_of_iIndepFun`: anytime-valid self-normalized and uniform RKHS confidence bounds plus compact-domain kernel measurability.
- `ProbabilityTheory.measureReal_forall_abs_sub_gpPostMean_le_zero_noise`, `ProbabilityTheory.exists_small_sigma_unscaled_gpPostMean_counterexample`: noiseless base case and small-`σ` sharpness witness for the `σ⁻¹` noise scaling.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Chowdhury & Gopalan 2017](https://doi.org/10.48550/arxiv.1704.00445), *On Kernelized Multi-armed Bandits*; [Srinivas, Krause, Kakade & Seeger 2012](https://doi.org/10.1109/tit.2011.2182033), *Information-Theoretic Regret Bounds for Gaussian Process Optimization in the Bandit Setting*


### Gaussian Process Information Gain and Self-Normalized RKHS Concentration

`PaperLib.Statistics.GaussianProcess.ConfidenceTube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/ConfidenceTube.lean) · 30 public theorems · 6 definitions · 1,372 lines

Flags: 3 formalization caveats

Log-determinant Gaussian information gain, confidence bounds and tubes, spectral contraction matrices, deterministic RKHS approximation and noise projections, and Chowdhury–Gopalan self-normalized sub-Gaussian determinant concentration:

1. **Information gain & confidence tubes (`ProbabilityTheory.gpInformationGain`, `ProbabilityTheory.gpMaxInformationGain`, `ProbabilityTheory.gpConfidenceTube`, `ProbabilityTheory.gpContractionMatrix`)**: log-determinant information gain $\gamma_{k, \lambda}(Z) = \frac{1}{2} \log \det(I_\iota + \lambda^{-2} K_{ZZ})$, maximum information gain over a domain $S$, confidence bounds $\mu_{Z, \lambda, Y} \mp \beta^{1/2} \sigma_{Z, \lambda}$, confidence tubes $\mathcal{G}_S$, and the contraction matrix $M_{Z, \lambda} = K_{ZZ} \tilde{K}_{ZZ}^{-1}$.
2. **Deterministic RKHS & contraction error bounds**: nonnegativity and trace upper bound $0 \le \gamma_{k, \lambda}(Z) \le \frac{1}{2} \lambda^{-2} \mathrm{tr}(K_{ZZ})$, RKHS bias bound $|g(x) - \mu_{Z, \lambda, G}(x)| \le \|g\|_{\mathcal{H}_k} \sigma_{Z, \lambda}(x)$, and contraction noise bound $|k_Z(x)^\top \tilde{K}_{ZZ}^{-1} \varepsilon| \le \sigma_{Z, \lambda}(x) \sqrt{\lambda^{-2} \varepsilon^\top M_{Z, \lambda} \varepsilon}$.
3. **Self-normalized sub-Gaussian determinant concentration**: exponential moment bound $\mathbb{E}[\exp(\frac{1}{2} Q)] \le \exp(\gamma_{k, \lambda}(Z))$, tail probability bound, uniform simultaneous high-probability RKHS confidence tubes (including unit-regularized surrogate scaling), and sharpness against duplicate $\lambda$-scaling on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `ProbabilityTheory.gpInformationGain`, `ProbabilityTheory.gpMaxInformationGain`, `ProbabilityTheory.gpLowerBound`, `ProbabilityTheory.gpUpperBound`, `ProbabilityTheory.gpConfidenceTube`, `ProbabilityTheory.gpContractionMatrix`.
- `ProbabilityTheory.gpInformationGain_nonneg`, `ProbabilityTheory.gpInformationGain_le_trace`, `ProbabilityTheory.gpMaxInformationGain_le`, `ProbabilityTheory.abs_sub_gpRegMean_le`, `ProbabilityTheory.abs_dotProduct_inv_regKernelGram_le`.
- `ProbabilityTheory.integral_exp_half_quadForm_gpContractionMatrix_le`, `ProbabilityTheory.measureReal_quadForm_gpContractionMatrix_gt_le`, `ProbabilityTheory.measureReal_mem_gpConfidenceTube_ge`, `ProbabilityTheory.measureReal_mem_gpConfidenceTube_maxInfoGain_ge`, `ProbabilityTheory.measureReal_mem_gpConfidenceTube_unit_ge`, `ProbabilityTheory.exists_not_measureReal_mem_gpConfidenceTube_dupLambda`.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Srinivas, Krause, Kakade & Seeger 2012](https://doi.org/10.1109/tit.2011.2182033), *Information-Theoretic Regret Bounds for Gaussian Process Optimization in the Bandit Setting*; [Chowdhury & Gopalan 2017](https://doi.org/10.48550/arxiv.1704.00445), *On Kernelized Multi-armed Bandits*


### Continuous-Path Multi-Output Gaussian Processes and Rank-1 Kriging

`PaperLib.Statistics.GaussianProcess.ContinuousPaths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/ContinuousPaths.lean) · 55 public theorems · 16 definitions · 1,063 lines

Flags: 2 formalization caveats

This module develops path-space Gaussianity on `C(X, F)` for compact metric domains `X`, multi-output covariance kernels and Gaussian processes taking values in `EuclideanSpace ℝ ι`, and batch and rank-1 simple-kriging mean/covariance updates:

1. **Measurability and Path-Space Gaussianity on `C(X, F)`**: `ProbabilityTheory.measurable_continuousMap_iff`, `ProbabilityTheory.aemeasurable_continuousMap_iff`, `ProbabilityTheory.hasGaussianLaw_continuousMap`, and Fernique $L^p$ corollaries (`ProbabilityTheory.HasGaussianLaw.memLp_continuousMap`, `ProbabilityTheory.HasGaussianLaw.memLp_norm_continuousMap`, `ProbabilityTheory.HasGaussianLaw.memLp_iSup_norm_eval`).
2. **Multi-Output Covariance Kernels and Mean-Covariance Gaussian Processes**: `ProbabilityTheory.flattenMultiProcess`, `ProbabilityTheory.flattenMultiMean`, `ProbabilityTheory.flattenMultiKernel`, `ProbabilityTheory.IsMultiCovarianceKernel`, `ProbabilityTheory.IsMeanCovMultiGaussianProcess`, symmetry, diagonal nonnegativity, Cauchy–Schwarz bounds, and path-space Gaussian lifting.
3. **Batch and Rank-1 Multi-Output Kriging Conditioning**: `ProbabilityTheory.multiKrigingObsCov`, `ProbabilityTheory.multiKrigingPredMean`, `ProbabilityTheory.multiKrigingPredCov`, `ProbabilityTheory.gpStepMean`, `ProbabilityTheory.gpStepCov`, `ProbabilityTheory.IsMultiCovarianceKernel.gpStepCov`, `ProbabilityTheory.IsMultiCovarianceKernel.gpStepCov_diag_le`, `ProbabilityTheory.gpStepMeanCont`, `ProbabilityTheory.gpStepCovCont`, `ProbabilityTheory.standardBorel_continuousMap_euclidean`, and `ProbabilityTheory.exists_gpStepCov_degenerate_sharpness_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`measurable_continuousMap_iff`, `aemeasurable_continuousMap_iff`, `hasGaussianLaw_continuousMap`, `HasGaussianLaw.memLp_continuousMap`, `HasGaussianLaw.memLp_norm_continuousMap`, `HasGaussianLaw.memLp_iSup_norm_eval`, `HasGaussianLaw.integrable_continuousMap`, `flattenMultiProcess`, `flattenMultiProcess_def`, `flattenMultiProcess_apply`, `flattenMultiMean`, `flattenMultiMean_def`, `flattenMultiMean_apply`, `flattenMultiKernel`, `flattenMultiKernel_def`, `flattenMultiKernel_apply`, `IsMultiCovarianceKernel`, `isMultiCovarianceKernel_def`, `isMultiCovarianceKernel_iff`, `symm`, `diag_nonneg`, `sq_le_mul`, `eq_zero_of_diag_zero`, `eq_zero_of_diag_zero_left`, `IsMeanCovMultiGaussianProcess`, `isMeanCovMultiGaussianProcess_def`, `isMeanCovMultiGaussianProcess_iff`, `isMultiCovarianceKernel`, `isProbabilityMeasure`, `integral_eval_coord`, `covariance_eval_coord`, `hasLaw_eval_coord`, `hasLaw_toLp_coords`, `hasLaw_eval`, `hasGaussianLaw_continuousMap`, `map_continuousMap`, `multiKrigingObsCov`, `multiKrigingObsCov_def`, `multiKrigingObsCov_apply`, `multiKrigingPredMean` …

**Sources**: [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Álvarez, Rosasco & Lawrence 2012](https://doi.org/10.1561/2200000036), *Kernels for Vector-Valued Functions: A Review*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Adler 1990](https://doi.org/10.1214/lnms/1215467924), *An introduction to continuity, extrema, and related topics for general Gaussian processes*


### Gaussian Process Posterior Predictors and Squared-Exponential Kernels

`PaperLib.Statistics.GaussianProcess.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/Defs.lean) · 48 public theorems · 13 definitions · 647 lines

Kernel Gram matrices, nugget-regularized Gram operators, closed-form Gaussian process posterior mean and covariance predictors, residual-variance decompositions in reproducing kernel Hilbert spaces, and squared-exponential (Gaussian radial basis function) kernels:

1. **Kernel Gram operators & posterior predictors (`ProbabilityTheory.kernelGram`, `ProbabilityTheory.regKernelGram`, `ProbabilityTheory.gpRegMean`, `ProbabilityTheory.gpRegCov`)**: pairwise cross-covariance Gram matrices $K_{Z Z'}$, nugget-regularized training Gram matrix $\tilde{K}_{ZZ} = K_{ZZ} + \lambda^2 I_D$ via `ProbabilityTheory.nuggetMatrix`, dual weight vectors $w_{Z, \lambda}(x) = \tilde{K}_{ZZ}^{-1} k_Z(x)$, scalar and batch posterior means, and scalar and batch posterior covariances.
2. **Positivity & RKHS residual-variance decomposition**: symmetry and positive semidefiniteness of $K_{ZZ}$, strict positive definiteness and invertibility of $\tilde{K}_{ZZ}$ when $\lambda \neq 0$, positive semidefiniteness of the posterior covariance kernel $k_{Z, \lambda}$ and batch matrices $\Sigma_{Z, \lambda}(Z_\star, Z_\star)$, bounds $0 \le \sigma_{Z, \lambda}^2(x) \le k(x, x)$, and the exact RKHS identity $\sigma_{Z, \lambda}^2(x) = \|r_{Z, \lambda}(x)\|_{\mathcal{H}_k}^2 + \lambda^2 \|w_{Z, \lambda}(x)\|_2^2$.
3. **Squared-exponential kernels (`ProbabilityTheory.rbfKernel`)**: realization of $k_{\mathrm{RBF}, c}(x, y) = \exp(-c \|x - y\|^2)$ on arbitrary real inner-product spaces, diagonal normalization, positive semidefiniteness for $c \ge 0$, $C^\infty$ joint smoothness, and concrete non-vacuity witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `ProbabilityTheory.kernelGram`, `ProbabilityTheory.kernelVec`, `ProbabilityTheory.regKernelGram`, `ProbabilityTheory.gpDualWeights`, `ProbabilityTheory.gpRegMean`, `ProbabilityTheory.gpRegCov`, `ProbabilityTheory.gpRegVar`, `ProbabilityTheory.gpRegStd`, `ProbabilityTheory.gpRegBatchMean`, `ProbabilityTheory.gpRegBatchCov`.
- `ProbabilityTheory.posSemidef_kernelGram`, `ProbabilityTheory.posDef_regKernelGram`, `ProbabilityTheory.det_regKernelGram_pos`, `ProbabilityTheory.gpRegBatchMean_eq_mulVec`, `ProbabilityTheory.gpRegBatchCov_eq_sub`.
- `ProbabilityTheory.gpRegCov_eq_inner_residual_add`, `ProbabilityTheory.gpRegVar_eq_norm_sq_add_rkhs`, `ProbabilityTheory.posSemidef_gpRegBatchCov`, `ProbabilityTheory.posSemidef_gpRegCov`, `ProbabilityTheory.gpRegVar_nonneg`, `ProbabilityTheory.gpRegVar_le_diag`.
- `ProbabilityTheory.rbfKernel`, `ProbabilityTheory.posSemidef_rbfKernel`, `ProbabilityTheory.contDiff_rbfKernel`, `ProbabilityTheory.exists_nontrivial_gpPosterior_rbf_finTwo`.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*


### Derivative Reproducing Kernels and Partial-Observation Conditioning

`PaperLib.Statistics.GaussianProcess.DerivativeKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/DerivativeKernel.lean) · 35 public theorems · 8 definitions · 1,461 lines

Joint value-gradient matrix kernels on Euclidean space `EuclideanSpace ℝ ι`, value-selection projections for partial function-value conditioning, derivative-GP posterior predictors, Gaussian square-root sampling, and counterexamples showing that off-diagonal partial-derivative transposition breaks positive semidefiniteness and inverts posterior gradient signs:

1. **Joint value-gradient kernel & predictors (`ProbabilityTheory.derivKernelBlock`, `ProbabilityTheory.derivKernelGram`, `ProbabilityTheory.derivValueProj`, `ProbabilityTheory.derivGPMean`, `ProbabilityTheory.derivGPCov`)**: block matrix kernel $k_{\mathrm{d}}(z_a, z_b) \in \mathbb{R}^{(\{0\} \sqcup \iota) \times (\{0\} \sqcup \iota)}$ assembling $k$, first partial derivatives $D_2 k$, $D_1 k$, and mixed second partial derivatives $D_1 D_2 k$, together with the value-only selection matrix $P_\delta$ and the partial-observation posterior mean $\mu_{\mathrm{d}}$ and covariance $\Sigma_{\mathrm{d}}$.
2. **Symmetry, block positive semidefiniteness & consistency**: transpose symmetry $k_{\mathrm{d}}(z_a, z_b)^\top = k_{\mathrm{d}}(z_b, z_a)$, positive semidefiniteness of $K_{\mathrm{d}}(Z_\star, Z_\star)$ via finite-difference limits and double mean-value theorem, positive semidefiniteness of $\Sigma_{\mathrm{d}}(Z_\star, Z_\star)$ via generalized Schur complements, exact value-projection recovery of `gpRegBatchMean` and `gpRegBatchCov`, exact equality of `derivGPMean` derivative components with `fderiv` of `gpRegMean`, and pushforward laws of Gaussian square-root samples.
3. **Swapped-derivative failure & non-vacuity**: `ProbabilityTheory.derivKernelBlockSwap` fails positive semidefiniteness even for $C^\infty$ strictly positive-definite kernels on `EuclideanSpace ℝ (Fin 1)` and flips the sign of posterior mean gradients on `rbfKernel (1 / 2)`.

**Main declarations**

- `ProbabilityTheory.derivKernelBlock`, `ProbabilityTheory.derivKernelGram`, `ProbabilityTheory.derivValueProj`, `ProbabilityTheory.derivGPMean`, `ProbabilityTheory.derivGPCov`.
- `ProbabilityTheory.derivKernelBlock_transpose`, `ProbabilityTheory.derivKernelGram_transpose`, `ProbabilityTheory.posSemidef_derivKernelGram`, `ProbabilityTheory.posSemidef_derivGPCov`.
- `ProbabilityTheory.transpose_derivValueProj_mul_derivKernelGram_mul`, `ProbabilityTheory.transpose_derivValueProj_mul_derivGPMean`, `ProbabilityTheory.transpose_derivValueProj_mul_derivGPCov_mul`, `ProbabilityTheory.fderiv_gpRegMean_apply_single`, `ProbabilityTheory.hasLaw_derivGPSqrtSample`, `ProbabilityTheory.hasLaw_valueProj_derivGPSqrtSample`.
- `ProbabilityTheory.derivKernelBlockSwap`, `ProbabilityTheory.derivKernelGramSwap`, `ProbabilityTheory.derivGPMeanSwap`, `ProbabilityTheory.isStrictlyPosDef_rbfKernel_finOne`, `ProbabilityTheory.exists_not_posSemidef_derivKernelGramSwap`, `ProbabilityTheory.derivGPMeanSwap_eq_neg_fderiv_rbfKernel`, `ProbabilityTheory.exists_nontrivial_derivGPCov_finTwo`.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Álvarez, Rosasco & Lawrence 2012](https://doi.org/10.1561/2200000036), *Kernels for Vector-Valued Functions: A Review*


### Mean-Square Differentiation of Gaussian Processes

`PaperLib.Statistics.GaussianProcess.Differentiation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/Differentiation.lean) · 33 public theorems · 4 definitions · 1,073 lines

This module develops $L^2$ (mean-square) differentiation for Gaussian processes: $L^2$ completeness and closure of `HasGaussianLaw` and `IsGaussianProcess`, mixed kernel derivatives and cross-Hessian positive semidefiniteness, mean-square convergence of directional difference quotients and Fréchet derivative moments, joint value-gradient Gaussian laws on `EuclideanSpace ℝ ι`, and examples illustrating the $C^2$-regularity hypothesis.

**Main definitions**

- `ProbabilityTheory.kernelCrossDeriv`: directional cross-derivative of `K : E → E → ℝ` in its second argument.
- `ProbabilityTheory.kernelCrossHessian`: directional mixed second derivative (cross-Hessian) of `K : E → E → ℝ`.
- `ProbabilityTheory.kernelGradRight`: right gradient of `K` on `EuclideanSpace ℝ ι`.
- `ProbabilityTheory.kernelCrossHessianMatrix`: cross-Hessian matrix of `K` on `EuclideanSpace ℝ ι`.

**Main results**

- `ProbabilityTheory.tendsto_l2_of_ae_tendsto_of_cauchy`, `ProbabilityTheory.tendsto_integral_of_tendsto_l2`, `ProbabilityTheory.tendsto_covariance_of_tendsto_l2`: $L^2$ completeness and moment convergence.
- `ProbabilityTheory.HasGaussianLaw.of_tendsto_l2`, `ProbabilityTheory.IsGaussianProcess.of_tendsto_l2`: closure of Gaussian laws and processes under $L^2$ limits.
- `ProbabilityTheory.tendsto_mixedDiffQuot_of_contDiff_two`, `ProbabilityTheory.kernelCrossHessian_symm`, `ProbabilityTheory.isCovarianceKernel_kernelCrossHessianMatrix`, `ProbabilityTheory.posSemidef_kernelCrossHessianMatrix`: mixed difference-quotient limits, symmetry, and cross-Hessian positive semidefiniteness for $C^2$ covariance kernels.
- `ProbabilityTheory.IsMeanCovGaussianProcess.tendsto_l2_diffQuot`, `ProbabilityTheory.IsMeanCovGaussianProcess.integral_fderiv`, `ProbabilityTheory.IsMeanCovGaussianProcess.covariance_eval_fderiv`, `ProbabilityTheory.IsMeanCovGaussianProcess.covariance_fderiv`: mean-square convergence and moments of pathwise Fréchet derivatives.
- `ProbabilityTheory.IsMeanCovGaussianProcess.gradient_isMeanCovGaussianProcess`, `ProbabilityTheory.IsMeanCovGaussianProcess.joint_gradient_isMeanCovGaussianProcess`, `ProbabilityTheory.IsMeanCovGaussianProcess.hasLaw_gradient`, `ProbabilityTheory.IsMeanCovGaussianProcess.covMatrix_map_gradient`, `ProbabilityTheory.IsMeanCovGaussianProcess.hasLaw_eval_gradient`, `ProbabilityTheory.IsMeanCovGaussianProcess.indepFun_eval_gradient_of_indepFun`: joint value-gradient Gaussian process laws and independence inheritance on `EuclideanSpace ℝ ι`.

**Sources**: [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Adler 1990](https://doi.org/10.1214/lnms/1215467924), *An introduction to continuity, extrema, and related topics for general Gaussian processes*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*


### Gneiting Nonseparable Space-Time Covariance Class

`PaperLib.Statistics.GaussianProcess.GneitingSpaceTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/GneitingSpaceTime.lean) · 5 public theorems · 1 definitions · 425 lines

Flags: 1 formalization caveat

This module develops Gneiting's (2002) nonseparable space-time covariance construction on a product domain $X \times \mathbb{R}$ equipped with a metric or semimetric $\delta : X \times X \to \mathbb{R}$ whose square $(s, t) \mapsto \delta(s, t)^2$ is conditionally negative definite (in particular, any space $X$ embedding isometrically into a Euclidean space $\mathbb{R}^\kappa$ or Hilbert space), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Gneiting space-time kernel (`ProbabilityTheory.gneitingSpaceTimeKernel`)**: $$C\big((s, u), (t, w)\big) = \frac{\sigma^2}{\big[\psi(\delta(s, t)^2)\big]^{1/2}} \, \eta\!\left(\frac{(u - w)^2}{\psi(\delta(s, t)^2)}\right).$$
2. **Positive semidefiniteness (`ProbabilityTheory.posSemidef_gneitingSpaceTimeKernel`)**: whenever $\sigma^2 \ge 0$, $\eta$ is continuous on $[0, \infty)$ and completely monotone on $(0, \infty)$, $\psi$ is a strictly positive Bernstein function on $[0, \infty)$, and $(s, t) \mapsto \delta(s, t)^2$ is conditionally negative definite, $C$ is positive semidefinite on $X \times \mathbb{R}$ (proved via the Hausdorff–Bernstein–Widder Laplace representation of $\eta$ and the one-dimensional Gaussian Fourier transform).
3. **Powered-exponential / generalized-Cauchy space-time specialization (`ProbabilityTheory.posSemidef_gneitingSpaceTimeKernel_poweredExp_cauchy`)**: for $\eta(r) = \exp(-c r^\gamma)$ ($c > 0$, $0 < \gamma \le 1$) and $\psi(r) = (1 + (r / b^2)^\alpha)^\beta$ ($b > 0$, $0 < \alpha \le 1$, $0 < \beta \le 1$), $$C\big((s, u), (t, w)\big) = \frac{\sigma^2}{\big[1 + (\delta(s, t)/b)^{2\alpha}\big]^{\beta/2}} \exp\!\left(-\frac{c |u - w|^{2\gamma}} {\big[1 + (\delta(s, t)/b)^{2\alpha}\big]^{\beta\gamma}}\right)$$ is positive semidefinite on $X \times \mathbb{R}$.

**Main definitions**

- `ProbabilityTheory.gneitingSpaceTimeKernel`: Gneiting's nonseparable space-time covariance kernel on $X \times \mathbb{R}$.

**Main results**

- `ProbabilityTheory.gneitingSpaceTimeKernel_def`, `ProbabilityTheory.gneitingSpaceTimeKernel_symm`, `ProbabilityTheory.gneitingSpaceTimeKernel_diag`: definitional unfolding, symmetry, and diagonal variance of Gneiting's space-time kernel.
- `ProbabilityTheory.posSemidef_gneitingSpaceTimeKernel`: positive semidefiniteness of Gneiting's nonseparable space-time covariance kernel on $X \times \mathbb{R}$.
- `ProbabilityTheory.posSemidef_gneitingSpaceTimeKernel_poweredExp_cauchy`: explicit closed-form powered-exponential / generalized-Cauchy Gneiting space-time covariance kernel.

**Sources**: [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Gneiting 2002](https://doi.org/10.1198/016214502760047113), *Nonseparable, Stationary Covariance Functions for Space–Time Data*; Widder 1941, *The Laplace Transform*


### Gaussian Process Posterior Ridge Identities and Maximal Information Gain

`PaperLib.Statistics.GaussianProcess.InformationGain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/InformationGain.lean) · 56 public theorems · 5 definitions · 1,229 lines

Flags: 2 formalization caveats

This module develops posterior predictive moments for zero-mean Gaussian process regression under additive isotropic Gaussian noise, reproducing-kernel Hilbert space (RKHS) ridge identities, one-step Schur determinant and inverse quadratic-form recursions, Shannon mutual information of finite Gaussian process evaluations, and the cumulative predictive variance and width bounds of Srinivas, Krause, Kakade, and Seeger (2012).

**Main declarations**

- `ProbabilityTheory.gpPostMean`, `ProbabilityTheory.gpPostVar`, `ProbabilityTheory.gpPostStd`: posterior predictive mean, variance, and standard deviation of `k : X → X → ℝ` at noise `σ : ℝ`.
- `ProbabilityTheory.rkhs_norm_sub_kerFun_sq_add_eq_gpPostVar`, `ProbabilityTheory.abs_sub_gpPostMean_le_norm_mul_gpPostStd`, `ProbabilityTheory.sq_mul_gpPostMean_le_gpPostVar_mul_quadForm`: RKHS ridge variance identity, noiseless interpolation bias bound, and observation-noise Cauchy--Schwarz inequality.
- `ProbabilityTheory.det_one_add_inv_sq_smul_gramMatrix_succ`, `ProbabilityTheory.quadForm_nuggetMatrix_inv_succ`: one-step Schur determinant and regularized inverse quadratic-form recursions on `Fin (n + 1)`.
- `ProbabilityTheory.gpSampleInfoGain`, `ProbabilityTheory.gpMaxInfoGain`, `ProbabilityTheory.gpSampleInfoGain_eq_sum`, `ProbabilityTheory.mutualInfoRV_add_multivariateGaussian`, `ProbabilityTheory.IsMeanCovGaussianProcess.mutualInfoRV_toLp_add`: sample and maximal GP information gain, telescopic decomposition, and exact KL mutual information identities.
- `ProbabilityTheory.sum_min_one_gpPostVar_le_sample`, `ProbabilityTheory.sum_gpPostVar_le_sample`, `ProbabilityTheory.sum_gpPostStd_le_sample`, `ProbabilityTheory.sum_gpPostStd_le_max`: capped variance sums, Srinivas width-sum bounds, and concrete sharpness witnesses.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Srinivas, Krause, Kakade & Seeger 2012](https://doi.org/10.1109/tit.2011.2182033), *Information-Theoretic Regret Bounds for Gaussian Process Optimization in the Bandit Setting*


### Anisotropic Gaussian RBF Kernels, Loewner Dominance, and Kriging Schur Bounds

`PaperLib.Statistics.GaussianProcess.Kernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/Kernel.lean) · 24 public theorems · 2 definitions · 1,447 lines

Anisotropic Gaussian radial basis function (RBF) kernels, strict positive definiteness, Loewner reproducing-kernel inclusion and sharp 1D non-inclusion, variational Loewner inverse inequalities, Kriging Schur-complement variance bounds, scale- and noise-uniform Stochastic Kriging predictor bounds, uniform compact-box coercivity, and nontrivial `Fin 2` witnesses.

**Main declarations**

- `ProbabilityTheory.gaussianRBFKernel`, `ProbabilityTheory.gaussianRBFKernel_def`, `ProbabilityTheory.gaussianRBFKernel_self`, `ProbabilityTheory.gaussianRBFKernel_symm`, `ProbabilityTheory.gaussianRBFKernel_pos`, `ProbabilityTheory.gaussianRBFKernel_le_one`, `ProbabilityTheory.gaussianRBFKernel_lt_one_of_ne`: anisotropic Gaussian RBF kernel and basic pointwise bounds.
- `ProbabilityTheory.isStrictlyPosDef_gaussianRBFKernel`, `ProbabilityTheory.posDef_gaussianRBFKernel_submatrix`, `ProbabilityTheory.posSemidef_gaussianRBFKernel`: strict positive definiteness, nodal positive definiteness, and positive semidefiniteness.
- `ProbabilityTheory.posSemidef_sub_gaussianRBFKernel_of_le`, `ProbabilityTheory.not_posSemidef_sub_gaussianRBFKernel_one_of_lt`, `ProbabilityTheory.not_posSemidef_sub_gaussianRBFKernel_of_lt`: Loewner inclusion and sharp 1D/multivariate non-inclusion.
- `ProbabilityTheory.dotProduct_inv_mulVec_le_of_le`, `ProbabilityTheory.inv_posSemidef_sub_inv_of_le`, `ProbabilityTheory.simpleKrigingVar_le_of_add_posSemidef`, `ProbabilityTheory.simpleKrigingVar_le_krigingVariance`, `ProbabilityTheory.ones_dotProduct_add_inv_le`, `ProbabilityTheory.krigingVariance_pos_of_add_posSemidef`: variational Loewner inverse monotonicity and Kriging Schur variance bounds.
- `ProbabilityTheory.abs_ordinaryKrigingMean_add_diagonal_le`, `ProbabilityTheory.abs_krigingMean_add_diagonal_le`, `ProbabilityTheory.abs_krigingMean_smul_add_diagonal_le`, `ProbabilityTheory.exists_pos_coercivity_on_compact_box`: uniform Stochastic Kriging mean bounds and compact-box kernel coercivity.
- `ProbabilityTheory.exists_nontrivial_gaussianRBF_finTwo_witness`: nontrivial `Fin 2` witnesses for strict PD, strict Loewner separation, and strict Kriging variance positivity.

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Bull 2011](https://doi.org/10.48550/arxiv.1101.3501), *Convergence rates of efficient global optimization algorithms*


### Spatial-Temporal Kronecker Gaussian Processes, OU Forward Marginals, and Score Objectives

`PaperLib.Statistics.GaussianProcess.KroneckerSpatialTemporal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/KroneckerSpatialTemporal.lean) · 66 public theorems · 9 definitions · 1,048 lines

Flags: 1 formalization caveat

Develops the covariance, spectral, probabilistic, and variational theory of spatial-temporal Kronecker Gaussian processes and their Ornstein--Uhlenbeck (OU) forward evolutions on finite Euclidean spaces:

1. **Spatial-temporal Kronecker covariance matrices and Gaussian process kernels**: `ProbabilityTheory.spatialTemporalCov`, flattened matrix reindexing `ProbabilityTheory.spatialTemporalCovFlat`, symmetry/Hermitian/positive-(semi)definiteness preservation, exact squared Frobenius entry sum (`ProbabilityTheory.sum_sq_spatialTemporalCov`), the $\ell^2$-operator norm submultiplicativity bound `ProbabilityTheory.l2_opNorm_spatialTemporalCov_le`, and the product covariance kernel `ProbabilityTheory.spatialTemporalKernel` feeding into `ProbabilityTheory.gaussianProcessLaw`.
2. **Ornstein--Uhlenbeck forward scaling, spectral conditioning, and marginal law**: scaling coefficients `ProbabilityTheory.ouAlpha`, `ProbabilityTheory.ouSigmaSq`, `ProbabilityTheory.ouSigma`, the exact inverse-variance integral bound `ProbabilityTheory.integral_inv_ouSigmaSq_le`, the OU forward covariance matrix `ProbabilityTheory.ouCovMatrix`, minimum/maximum eigenvalue, inverse operator-norm, and spectral condition number bounds (`ProbabilityTheory.ouSigmaSq_le_minEigenvalue_ouCovMatrix`, `ProbabilityTheory.l2_opNorm_inv_ouCovMatrix_le`, `ProbabilityTheory.maxEigenvalue_ouCovMatrix_le`, `ProbabilityTheory.spectralCondNumber_ouCovMatrix_le`), and the forward OU Gaussian marginal law `ProbabilityTheory.hasLaw_ouForward`.
3. **Gaussian score functions and strongly convex quadratic variational objectives**: `ProbabilityTheory.gaussianScore`, exact identification of `PaperLib.InformationTheory.densityScore` on nondegenerate multivariate Gaussian and OU spatial-temporal Gaussian densities (`ProbabilityTheory.densityScore_multivariateGaussianPDFReal`, `ProbabilityTheory.densityScore_ouSpatialTemporalGaussianPDFReal`), and the quadratic score objective `ProbabilityTheory.quadraticScoreObj` with exact gradient, strong convexity, `TauCeti.HasLipschitzGrad` smoothness, completed-square identity, and unique global minimizer.
4. **Non-vacuity witness**: explicit $2 \times 2$ spatial-temporal witness `ProbabilityTheory.kroneckerSpatialTemporal_finTwo_witness` verifying positive definiteness, Gaussian density score evaluation, and unique variational score minimization.

**Main declarations**

- `ProbabilityTheory.spatialTemporalCov`, `ProbabilityTheory.spatialTemporalCovFlat`, `ProbabilityTheory.sum_sq_spatialTemporalCov`, `ProbabilityTheory.l2_opNorm_spatialTemporalCov_le`, `ProbabilityTheory.spatialTemporalKernel`, `ProbabilityTheory.isCovarianceKernel_spatialTemporalKernel`.
- `ProbabilityTheory.ouAlpha`, `ProbabilityTheory.ouSigmaSq`, `ProbabilityTheory.ouSigma`, `ProbabilityTheory.integral_inv_ouSigmaSq_le`, `ProbabilityTheory.ouCovMatrix`, `ProbabilityTheory.posDef_ouCovMatrix`, `ProbabilityTheory.ouSigmaSq_le_minEigenvalue_ouCovMatrix`, `ProbabilityTheory.l2_opNorm_inv_ouCovMatrix_le`, `ProbabilityTheory.maxEigenvalue_ouCovMatrix_le`, `ProbabilityTheory.spectralCondNumber_ouCovMatrix_le`, `ProbabilityTheory.hasLaw_ouForward`.
- `ProbabilityTheory.gaussianScore`, `ProbabilityTheory.densityScore_multivariateGaussianPDFReal`, `ProbabilityTheory.densityScore_ouSpatialTemporalGaussianPDFReal`, `ProbabilityTheory.quadraticScoreObj`, `ProbabilityTheory.hasGradientAt_quadraticScoreObj`, `ProbabilityTheory.strongConvexOn_quadraticScoreObj`, `ProbabilityTheory.hasLipschitzGrad_quadraticScoreObj`, `ProbabilityTheory.quadraticScoreObj_eq_add`, `ProbabilityTheory.isMinOn_quadraticScoreObj`, `ProbabilityTheory.eq_neg_inv_of_isMinOn_quadraticScoreObj`.
- `ProbabilityTheory.kroneckerSpatialTemporal_finTwo_witness`.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Álvarez, Rosasco & Lawrence 2012](https://doi.org/10.1561/2200000036), *Kernels for Vector-Valued Functions: A Review*; [Hyvärinen 2005](https://doi.org/10.5555/1046920.1088696), *Estimation of Non-Normalized Statistical Models by Score Matching*


### Multivariate Isotonic Limit Gaussian Processes and Product-Min-Sum Kernels

`PaperLib.Statistics.GaussianProcess.MultivariateIsotonicLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/MultivariateIsotonicLimit.lean) · 39 public theorems · 7 definitions · 882 lines

This module develops invariance, scaling, $L^2$-indicator positive semidefiniteness, and two-sided Brownian representation infrastructure for multivariate isotonic limit Gaussian processes:

1. **Centered Gaussian Process Linear Pullback and Symmetry**: Pushforward identity `ProbabilityTheory.map_smul_comp_gaussianProcessLaw` (and centered case `ProbabilityTheory.map_smul_comp_gaussianProcessLaw_zero`) along coordinate reindexing and scalar multiplication, yielding sign-flip invariance (`ProbabilityTheory.map_neg_gaussianProcessLaw_zero`) and kernel-preserving reindexing invariance (`ProbabilityTheory.map_comp_gaussianProcessLaw_zero`).
2. **Product-Min-Sum Kernels via $L^2$ Box Indicators**:
- `ProbabilityTheory.tildeMinSumProdKernel`: the full $d$-dimensional product-min-sum kernel `∏ k, (min (p.1 k) (q.1 k) + min (p.2 k) (q.2 k))`, proved positive semidefinite (`ProbabilityTheory.isCovarianceKernel_tildeMinSumProdKernel`) as the Gram kernel of $L^2$ box indicators `[-p.1, p.2]`, realizing the canonical process law `ProbabilityTheory.tildeIsotonicGPLaw`, together with coordinatewise scaling self-similarity and swap / negated-swap symmetries.
- `ProbabilityTheory.minSumProdSliceKernel`: the $s$-active product-min-sum kernel coupled with a finite slice measure `ν` on $[0, 1]^{d-s}$ via `ProbabilityTheory.sliceRect` and `ProbabilityTheory.sliceMass`, proved positive semidefinite for every finite measure `ν` via a product $L^2$ indicator embedding (`ProbabilityTheory.isCovarianceKernel_minSumProdSliceKernel`), with active-coordinate scaling and specialization at `s = d` to a scaled full kernel.
3. **Univariate Two-Sided Brownian Representation**: Realization of `ProbabilityTheory.tildeIsotonicGPLaw 1` as the law of `(w₁, w₂) ↦ fun p ↦ w₁ (p.2 0) ± w₂ (p.1 0)` under the product of two independent copies of `ProbabilityTheory.BrownianReal.canonicalLaw` (`ProbabilityTheory.twoSidedBrownianLaw`).

**Main declarations**

- `ProbabilityTheory.isCovarianceKernel_smul_comp`, `ProbabilityTheory.map_smul_comp_gaussianProcessLaw`, `ProbabilityTheory.map_smul_comp_gaussianProcessLaw_zero`, `ProbabilityTheory.map_neg_gaussianProcessLaw_zero`, `ProbabilityTheory.map_comp_gaussianProcessLaw_zero`.
- `ProbabilityTheory.tildeMinSumProdKernel`, `ProbabilityTheory.tildeMinSumProdKernel_def`, `ProbabilityTheory.tildeMinSumProdKernel_apply`, `ProbabilityTheory.isCovarianceKernel_tildeMinSumProdKernel`, `ProbabilityTheory.tildeIsotonicGPLaw`, `ProbabilityTheory.tildeIsotonicGPLaw_def`, `ProbabilityTheory.tildeIsotonicGPLaw_apply`, `ProbabilityTheory.instIsProbabilityMeasureTildeIsotonicGPLaw`, `ProbabilityTheory.isMeanCovGaussianProcess_tildeIsotonicGPLaw`, `ProbabilityTheory.tildeMinSumProdKernel_scale`, `ProbabilityTheory.map_scale_tildeIsotonicGPLaw`, `ProbabilityTheory.tildeMinSumProdKernel_swap`, `ProbabilityTheory.map_swap_tildeIsotonicGPLaw`, `ProbabilityTheory.map_neg_swap_tildeIsotonicGPLaw`.
- `ProbabilityTheory.sliceRect`, `ProbabilityTheory.sliceRect_def`, `ProbabilityTheory.sliceRect_apply`, `ProbabilityTheory.measurableSet_sliceRect`, `ProbabilityTheory.sliceRect_inter`, `ProbabilityTheory.sliceRect_eq_univ_of_le`, `ProbabilityTheory.sliceMass`, `ProbabilityTheory.sliceMass_def`, `ProbabilityTheory.sliceMass_apply`, `ProbabilityTheory.sliceMass_nonneg`, `ProbabilityTheory.minSumProdSliceKernel`, `ProbabilityTheory.minSumProdSliceKernel_def`, `ProbabilityTheory.minSumProdSliceKernel_apply`, `ProbabilityTheory.isCovarianceKernel_minSumProdSliceKernel`, `ProbabilityTheory.minSumProdSliceGPLaw`, `ProbabilityTheory.minSumProdSliceGPLaw_def`, `ProbabilityTheory.minSumProdSliceGPLaw_apply`, `ProbabilityTheory.instIsProbabilityMeasureMinSumProdSliceGPLaw`, `ProbabilityTheory.isMeanCovGaussianProcess_minSumProdSliceGPLaw`, `ProbabilityTheory.minSumProdSliceKernel_scale`, `ProbabilityTheory.map_scale_minSumProdSliceGPLaw`, `ProbabilityTheory.minSumProdSliceKernel_self_measure`, `ProbabilityTheory.minSumProdSliceGPLaw_self_measure`, `ProbabilityTheory.minSumProdSliceKernel_self`, `ProbabilityTheory.minSumProdSliceGPLaw_self`.
- `ProbabilityTheory.twoSidedBrownianLaw`, `ProbabilityTheory.twoSidedBrownianLaw_def`, `ProbabilityTheory.twoSidedBrownianLaw_apply`, `ProbabilityTheory.instIsProbabilityMeasureTwoSidedBrownianLaw`, `ProbabilityTheory.map_twoSidedBrownianLaw_add`, `ProbabilityTheory.map_twoSidedBrownianLaw_sub`.

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Han, Wang, Chatterjee & Samworth 2019](https://doi.org/10.1214/18-aos1753), *Isotonic regression in general dimensions*


### Bivariate Centered Gaussian Expectations for Neural Activation Kernels

`PaperLib.Statistics.GaussianProcess.NeuralKernel.BivariateGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/NeuralKernel/BivariateGaussian.lean) · 5 public theorems · 1 definitions · 1,471 lines

This module evaluates the four exact bivariate centered Gaussian expectation formulas underlying neural network Gaussian process (NNGP) kernels for error-function (`TauCeti.Real.erf`), Gaussian-derivative, Heaviside step, and rectified linear unit ($\mathrm{ReLU}$) activations, all proved under standard Lean axioms:

1. **Cholesky Pushforward Factorization**: representation of `multivariateGaussian 0 (covMat2 u v c)` (for $u \ge 0$, $v \ge 0$, $c^2 \le uv$) as the pushforward of two independent standard real Gaussian laws under a lower-triangular $2 \times 2$ Cholesky factor, including singular and zero-variance boundaries.
2. **Smooth Error-Function and Derivative Kernels**:
- `PaperLib.ProbabilityTheory.integral_deriv_erf_mul_deriv_erf_multivariateGaussian` via Fubini's theorem and completed-square one-dimensional Gaussian integrals;
- `PaperLib.ProbabilityTheory.integral_erf_mul_erf_multivariateGaussian` (Williams's $\arcsin$ kernel identity) via angular correlation parameterization, parametric differentiation under the integral sign, orthogonal rotation invariance, and Stein's Gaussian integration-by-parts identity (`TauCeti.Probability.integral_mul_comp_affine_gaussianReal`).
3. **Homogeneous $\mathrm{ReLU}$ and Heaviside Arc-Cosine Kernels**:
- `PaperLib.ProbabilityTheory.integral_indicator_pos_mul_indicator_pos_multivariateGaussian` and `PaperLib.ProbabilityTheory.integral_relu_mul_relu_multivariateGaussian` (Cho and Saul's arc-cosine kernel identities of orders $0$ and $1$) via polar coordinates on $\mathbb{R}^2$ in the non-degenerate regime $c^2 < uv$ and degenerate Cholesky reductions at $c = \pm\sqrt{uv}$, together with `PaperLib.ProbabilityTheory.reluActivationKernel_nonneg`.

**Main results**

- `PaperLib.ProbabilityTheory.integral_deriv_erf_mul_deriv_erf_multivariateGaussian`: bivariate centered Gaussian expectation of $\sigma'(X_0)\sigma'(X_1)$ for $\sigma'(x) = \frac{2}{\sqrt{\pi}} e^{-x^2}$.
- `PaperLib.ProbabilityTheory.integral_erf_mul_erf_multivariateGaussian`: Williams's closed-form $\arcsin$ expectation identity for $\mathrm{erf}(X_0)\,\mathrm{erf}(X_1)$.
- `PaperLib.ProbabilityTheory.integral_indicator_pos_mul_indicator_pos_multivariateGaussian`: Cho--Saul order-$0$ arc-cosine expectation for $\mathbf{1}_{(0, \infty)}(X_0)\mathbf{1}_{(0, \infty)}(X_1)$.
- `PaperLib.ProbabilityTheory.integral_relu_mul_relu_multivariateGaussian`: Cho--Saul order-$1$ arc-cosine expectation identity for $\max(0, X_0)\max(0, X_1)$.
- `PaperLib.ProbabilityTheory.reluActivationKernel_nonneg`: nonnegativity of `PaperLib.ProbabilityTheory.reluActivationKernel` for $u \ge 0$, $v \ge 0$, and $c^2 \le uv$.

**Literature-linked results**

- *theorem, exact match* — Closed-form bivariate Gaussian expectations yielding the erf, erf-derivative, degree-0 (Heaviside / Sheppard's arcsin formula), and degree-1 (ReLU) arc-cosine NNGP/NTK kernels. (4 declarations; Sheppard 1899; Cho & Saul 2011; Lee, Bahri, Novak et al. 2017; Jacot, Gabriel & Hongler 2018)

**Sources**: [Neal 1996](https://doi.org/10.1007/978-1-4612-0745-0), *Bayesian Learning for Neural Networks*; [Lee, Bahri, Novak et al. 2017](https://doi.org/10.48550/arxiv.1711.00165), *Deep Neural Networks as Gaussian Processes*; [Jacot, Gabriel & Hongler 2018](https://doi.org/10.48550/arxiv.1806.07572), *Neural Tangent Kernel: Convergence and Generalization in Neural Networks*; [Sheppard 1899](https://doi.org/10.1098/rsta.1899.0003), *On the application of the theory of error to cases of normal distribution and normal correlation*; [Cho & Saul 2011](https://doi.org/10.48550/arxiv.1112.3712), *Analysis and Extension of Arc-Cosine Kernels for Large Margin Classification*


### Neural Network Gaussian Process Activation Kernels and Bivariate Covariance Matrices

`PaperLib.Statistics.GaussianProcess.NeuralKernel.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/NeuralKernel/Defs.lean) · 46 public theorems · 6 definitions · 473 lines

This module defines the closed-form bivariate Gaussian activation kernels for error-function (`TauCeti.Real.erf`), Gaussian-derivative, rectified linear unit ($\mathrm{ReLU}$), and Heaviside step activations, together with the $2 \times 2$ covariance matrix parameterization `PaperLib.ProbabilityTheory.covMat2` and their elementary algebraic, symmetry, diagonal, collinear, orthogonal, and positive-definiteness properties, all proved under standard Lean axioms:

1. **Activation Kernel Definitions**: `PaperLib.ProbabilityTheory.erfActivationKernel`, `PaperLib.ProbabilityTheory.erfDerivActivationKernel`, `PaperLib.ProbabilityTheory.arcCosineAngle`, `PaperLib.ProbabilityTheory.reluActivationKernel`, and `PaperLib.ProbabilityTheory.reluDerivActivationKernel`, accompanied by defining unfold lemmas (`_def`).
2. **Symmetry, Specializations, and Range Bounds**: variance-exchange symmetry (`_comm`), covariance sign-flip identities (`_neg_right`), diagonal evaluations at $u = v = c$ (`_self`), same-sign and opposite-sign collinear specializations at $c = \pm\sqrt{uv}$, orthogonal ($c = 0$) evaluations, the algebraic simplification `PaperLib.ProbabilityTheory.reluActivationKernel_eq_of_sq_le`, and uniform range bounds.
3. **Bivariate Covariance Matrices**: `PaperLib.ProbabilityTheory.covMat2` with entry `@[simp]` lemmas, symmetry, determinant formula `PaperLib.ProbabilityTheory.covMat2_det`, and necessary-and-sufficient positive-semidefiniteness and positive-definiteness characterizations `PaperLib.ProbabilityTheory.posSemidef_covMat2_iff` and `PaperLib.ProbabilityTheory.posDef_covMat2_iff`.

**Main definitions**

- `PaperLib.ProbabilityTheory.erfActivationKernel`, `PaperLib.ProbabilityTheory.erfDerivActivationKernel`, `PaperLib.ProbabilityTheory.arcCosineAngle`, `PaperLib.ProbabilityTheory.reluActivationKernel`, `PaperLib.ProbabilityTheory.reluDerivActivationKernel`: closed-form neural network Gaussian process activation kernels and arc-cosine angle.
- `PaperLib.ProbabilityTheory.covMat2`: $2 \times 2$ symmetric covariance matrix parameterization on `Fin 2`.

**Main results**

- `PaperLib.ProbabilityTheory.erfActivationKernel_comm`, `PaperLib.ProbabilityTheory.reluActivationKernel_comm`, `PaperLib.ProbabilityTheory.reluDerivActivationKernel_comm`: variance-exchange symmetry of the activation kernels, together with diagonal, collinear, orthogonal, and range properties.
- `PaperLib.ProbabilityTheory.reluActivationKernel_eq_of_sq_le`: closed-form expression for $\kappa_{\mathrm{ReLU}}(u, v, c)$ without trigonometric evaluations of $\theta$ in the $\sin$ term.
- `PaperLib.ProbabilityTheory.covMat2_det`, `PaperLib.ProbabilityTheory.posSemidef_covMat2_iff`, `PaperLib.ProbabilityTheory.posDef_covMat2_iff`: determinant identity and positive-(semi)definiteness characterizations for `PaperLib.ProbabilityTheory.covMat2`.

**Literature-linked results**

- *theorem, exact match* — Symmetry of neural activation kernels and Sylvester positive-(semi)definiteness criteria for 2x2 covariance matrices. (5 declarations; Cho & Saul 2011; Horn & Johnson 2012)

**Sources**: [Neal 1996](https://doi.org/10.1007/978-1-4612-0745-0), *Bayesian Learning for Neural Networks*; [Lee, Bahri, Novak et al. 2017](https://doi.org/10.48550/arxiv.1711.00165), *Deep Neural Networks as Gaussian Processes*; [Jacot, Gabriel & Hongler 2018](https://doi.org/10.48550/arxiv.1806.07572), *Neural Tangent Kernel: Convergence and Generalization in Neural Networks*; [Cho & Saul 2011](https://doi.org/10.48550/arxiv.1112.3712), *Analysis and Extension of Arc-Cosine Kernels for Large Margin Classification*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Positive Semidefiniteness of Induced Neural Activation Kernels and Witnesses

`PaperLib.Statistics.GaussianProcess.NeuralKernel.PositiveSemidef` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/NeuralKernel/PositiveSemidef.lean) · 14 public theorems · 0 definitions · 687 lines

This module proves that applying the closed-form bivariate Gaussian activation kernels (`erfActivationKernel`, `erfDerivActivationKernel`, `reluActivationKernel`, and `reluDerivActivationKernel`) entrywise to any positive-semidefinite Gram matrix or positive-semidefinite kernel yields a positive-semidefinite kernel, and provides concrete two-point strict positive-definiteness and parameter-sharpness results, all proved under standard Lean axioms:

1. **Positive Semidefiniteness on Finite Gram Matrices**: `PaperLib.ProbabilityTheory.posSemidef_erfActivationKernel_matrix`, `PaperLib.ProbabilityTheory.posSemidef_erfDerivActivationKernel_matrix`, `PaperLib.ProbabilityTheory.posSemidef_reluActivationKernel_matrix`, and `PaperLib.ProbabilityTheory.posSemidef_reluDerivActivationKernel_matrix`, proved by realizing any positive-semidefinite matrix `G : Matrix (Fin n) (Fin n) ℝ` as the covariance of a centered multivariate Gaussian vector on `EuclideanSpace ℝ (Fin n)` and projecting two-coordinate marginals via `TauCeti.Probability.map_comp_multivariateGaussian`.
2. **Recursive Kernel Composition and Inner-Product Space Kernels**: `PaperLib.ProbabilityTheory.posSemidef_erfActivationKernel_of_posSemidef`, `PaperLib.ProbabilityTheory.posSemidef_erfDerivActivationKernel_of_posSemidef`, `PaperLib.ProbabilityTheory.posSemidef_reluActivationKernel_of_posSemidef`, and `PaperLib.ProbabilityTheory.posSemidef_reluDerivActivationKernel_of_posSemidef` for arbitrary positive-semidefinite kernels `K : α → α → ℝ` (capturing multi-layer NNGP kernel recursion), together with `PaperLib.ProbabilityTheory.posSemidef_erfActivationKernel_inner` and `PaperLib.ProbabilityTheory.posSemidef_erfDerivActivationKernel_inner` on arbitrary real inner-product spaces.
3. **Strict Positive Definiteness and Sharpness Results**:
- `PaperLib.ProbabilityTheory.exists_posDef_neuralKernel_orthonormal_fin_two`: concrete orthonormal `Fin 2` existence theorem on `EuclideanSpace ℝ (Fin 2)` where $G = I_2$ and all four induced $2 \times 2$ activation kernel matrices are strictly positive definite;
- `PaperLib.ProbabilityTheory.exists_posDef_reluKernel_correlated_fin_two`: correlated unit-vector existence theorem at angle $\pi / 3$ with $\kappa_{\mathrm{ReLU}'}(1, 1, 1/2) = 1 / 3$ and determinant $5 / 36$;
- `PaperLib.ProbabilityTheory.not_posSemidef_covMat2_of_sq_gt` and `PaperLib.ProbabilityTheory.not_integral_indicator_pos_of_zero_var`: sharpness of $c^2 \le uv$ and strict variance positivity $u > 0, v > 0$.

**Main results**

- `PaperLib.ProbabilityTheory.posSemidef_erfActivationKernel_matrix`, `PaperLib.ProbabilityTheory.posSemidef_erfDerivActivationKernel_matrix`, `PaperLib.ProbabilityTheory.posSemidef_reluActivationKernel_matrix`, `PaperLib.ProbabilityTheory.posSemidef_reluDerivActivationKernel_matrix`: positive semidefiniteness of induced activation kernel matrices on arbitrary positive-semidefinite Gram matrices.
- `PaperLib.ProbabilityTheory.posSemidef_erfActivationKernel_of_posSemidef`, `PaperLib.ProbabilityTheory.posSemidef_erfDerivActivationKernel_of_posSemidef`, `PaperLib.ProbabilityTheory.posSemidef_reluActivationKernel_of_posSemidef`, `PaperLib.ProbabilityTheory.posSemidef_reluDerivActivationKernel_of_posSemidef`: positive semidefiniteness of activation kernels composed with arbitrary positive-semidefinite kernels `K : α → α → ℝ`.
- `PaperLib.ProbabilityTheory.posSemidef_erfActivationKernel_inner`, `PaperLib.ProbabilityTheory.posSemidef_erfDerivActivationKernel_inner`: positive semidefiniteness on arbitrary real inner-product spaces.
- `PaperLib.ProbabilityTheory.exists_posDef_neuralKernel_orthonormal_fin_two`, `PaperLib.ProbabilityTheory.exists_posDef_reluKernel_correlated_fin_two`, `PaperLib.ProbabilityTheory.not_posSemidef_covMat2_of_sq_gt`, `PaperLib.ProbabilityTheory.not_integral_indicator_pos_of_zero_var`: strict positive-definiteness and parameter-sharpness results.

**Literature-linked results**

- *theorem, exact match* — Positive semidefiniteness of induced erf, erf-derivative, ReLU, and Heaviside neural network Gaussian process / neural tangent kernels. (10 declarations; Cho & Saul 2011; Lee, Bahri, Novak et al. 2017; Jacot, Gabriel & Hongler 2018)

**Sources**: [Neal 1996](https://doi.org/10.1007/978-1-4612-0745-0), *Bayesian Learning for Neural Networks*; [Lee, Bahri, Novak et al. 2017](https://doi.org/10.48550/arxiv.1711.00165), *Deep Neural Networks as Gaussian Processes*; [Jacot, Gabriel & Hongler 2018](https://doi.org/10.48550/arxiv.1806.07572), *Neural Tangent Kernel: Convergence and Generalization in Neural Networks*; [Cho & Saul 2011](https://doi.org/10.48550/arxiv.1112.3712), *Analysis and Extension of Arc-Cosine Kernels for Large Margin Classification*


### Non-Stationary Paciorek–Schervish Gaussian and Matérn Kernels

`PaperLib.Statistics.GaussianProcess.PaciorekKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/PaciorekKernel.lean) · 33 public theorems · 6 definitions · 1,021 lines

Flags: 2 formalization caveats

Non-stationary anisotropic generalizations of the squared-exponential (Gaussian) and Matérn-$C^2$ ($\nu = 3/2$) covariance kernels on $\mathbb{R}^n$ parameterized by a spatially varying field $\Sigma : \mathbb{R}^n \to \mathrm{Mat}_n(\mathbb{R})$ of symmetric positive-definite local kernel matrices, via the Paciorek–Schervish quadratic form and determinant prefactor.

**Main declarations**

- `ProbabilityTheory.avgLengthScale`: arithmetic mean $\Sigma_{ij} = \frac{1}{2}(\Sigma(x_i) + \Sigma(x_j))$ of local covariance matrices, with symmetry, idempotence, and positive definiteness.
- `ProbabilityTheory.paciorekPrefactor`: determinant normalization prefactor $|\Sigma(x_i)|^{1/4} |\Sigma(x_j)|^{1/4} / |\Sigma_{ij}|^{1/2}$.
- `ProbabilityTheory.paciorekQuadForm`: non-stationary Mahalanobis-type quadratic form $Q_{ij} = (x_i - x_j)^{\top} \Sigma_{ij}^{-1} (x_i - x_j)$.
- `ProbabilityTheory.paciorekGaussianKernel`, `ProbabilityTheory.posSemidef_paciorekGaussianKernel`: Paciorek–Schervish non-stationary Gaussian kernel and its unconditional positive semidefiniteness for all $s \ge 0$, proved via explicit Gaussian feature integration for $s > 0$ and pointwise limit as $s \to 0^+$.
- `ProbabilityTheory.paciorekMaternC2Kernel`, `ProbabilityTheory.posSemidef_paciorekMaternC2Kernel`: Paciorek–Schervish non-stationary Matérn-$C^2$ kernel and its unconditional positive semidefiniteness for all $c \ge 0$, proved via Gaussian scale-mixture subordination.
- `ProbabilityTheory.exists_paciorekQuadForm_triangle_violation`: explicit witness showing that neither $Q_{ij}$ nor $\sqrt{Q_{ij}}$ satisfies the triangle inequality when $\Sigma$ varies spatially.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; [Paciorek & Schervish 2006](https://doi.org/10.1002/env.785), *Spatial modelling using a new class of nonstationary covariance functions*


### Gaussian Process Posterior Regression, Regularity, and Confidence Tightening

`PaperLib.Statistics.GaussianProcess.Posterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/Posterior.lean) · 48 public theorems · 8 definitions · 814 lines

This module develops function-space Gaussian process (GP) posterior regression (simple-kriging conditioning under additive isotropic Gaussian observation noise), Fréchet smoothness and Lipschitz regularity of posterior mean and variance functions on normed spaces, arbitrary-order smoothness of the isotropic squared-exponential covariance kernel on real inner-product spaces, and exact Gaussian confidence-interval and Pontryagin set-difference chance-constraint bridges. All results are proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.gpGramMatrix`, `ProbabilityTheory.gpCrossCov`, `ProbabilityTheory.gpPosteriorMean`, `ProbabilityTheory.gpPosteriorCov`, `ProbabilityTheory.gpPosteriorVar`, `ProbabilityTheory.gpPosteriorStd`: GP posterior predictors.
- `ProbabilityTheory.posDef_nuggetMatrix_gpGramMatrix`, `ProbabilityTheory.isCovarianceKernel_gpPosteriorCov`, `ProbabilityTheory.gpPosteriorVar_nonneg`, `ProbabilityTheory.gpPosteriorVar_le_prior`, `ProbabilityTheory.gpPosteriorMean_eval_of_posDef`, `ProbabilityTheory.gpJointObservation_hasLaw`: Schur-complement bounds, interpolation, joint law.
- `ProbabilityTheory.contDiffOn_gpPosteriorMean`, `ProbabilityTheory.contDiff_gpPosteriorMean`, `ProbabilityTheory.locallyLipschitzOn_gpPosteriorMean_of_convex`, `ProbabilityTheory.exists_lipschitzOnWith_gpPosteriorMean_of_isCompact`, `ProbabilityTheory.contDiff_squaredExpKernel`, `ProbabilityTheory.exists_contDiffOn_isClosed_not_locallyLipschitzOn`: smoothness and sharpness.
- `ProbabilityTheory.gaussianReal_real_Icc_centered_eq_erf`, `ProbabilityTheory.HasLaw.measureReal_Icc_ge_erf_of_mem_pontryaginDiff`, `ProbabilityTheory.measureReal_mem_ge_of_mem_pontryaginDiff`, `ProbabilityTheory.measureReal_mem_ge_one_sub_sum_of_mem_pontryaginDiff`, `ProbabilityTheory.exists_gpPosterior_fin_two_witness`: Gaussian and Pontryagin bounds + witness.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Schulz, Speekenbrink & Krause 2018](https://doi.org/10.1016/j.jmp.2018.03.001), *A tutorial on Gaussian process regression: Modelling, exploring, and exploiting functions*; [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*


### Reproducing Kernel Kriging Error Bounds and Bull's Uniform Expected Improvement Inequality

`PaperLib.Statistics.GaussianProcess.RKHSBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/RKHSBound.lean) · 40 public theorems · 1 definitions · 1,009 lines

RKHS prediction error bounds for simple and ordinary kriging and Bull's uniform expected improvement inequalities on top of `PaperLib.Analysis.PositiveDefinite.Aronszajn`, `PaperLib.Statistics.Bayesian.ExpectedImprovement`, `PaperLib.Statistics.Bayesian.OrdinaryKriging`, and `PaperLib.Statistics.GaussianProcess.Kernel`: unit EI monotonicity and Bull ratio calculus; scalar-operator RKHS kernel equivalence, empty-design, simple kriging, and ordinary kriging error bounds; Loewner outer-kernel transfer for `gaussianRBFKernel` and finite kernel-combination norm bounds; Bull's uniform expected improvement inequalities; and a nontrivial `Fin 2` witness.

**Main declarations**

- `ProbabilityTheory.strictMono_unitExpectedImprovement`, `ProbabilityTheory.unitExpectedImprovement_mono`, `ProbabilityTheory.bullEIRatio`, `ProbabilityTheory.max_le_bullEIRatio_mul_unitExpectedImprovement`: unit EI monotonicity and Bull ratio scalar inequality.
- `ProbabilityTheory.outerKernel_real_eq_positiveDefiniteKernelOperator`, `ProbabilityTheory.posSemidef_positiveDefiniteKernelOperator_iff`, `ProbabilityTheory.posSemidef_smul_positiveDefiniteKernelOperator_sub_outerKernel_iff`, `ProbabilityTheory.kernel_eq_positiveDefiniteKernelOperator`, `ProbabilityTheory.posSemidef_sub_outerKernel_of_rkhs`: scalar-operator RKHS kernel bridge.
- `ProbabilityTheory.abs_le_mul_sqrt_diag_of_posSemidef`, `ProbabilityTheory.abs_le_norm_mul_sqrt_diag`, `ProbabilityTheory.abs_sub_simpleKrigingMean_le_mul_sqrt_of_posSemidef`, `ProbabilityTheory.abs_sub_simpleKrigingMean_le_of_posSemidef`, `ProbabilityTheory.abs_sub_simpleKrigingMean_le_simpleKrigingStd_of_posSemidef`, `ProbabilityTheory.abs_sub_simpleKrigingMean_le_mul_sqrt`, `ProbabilityTheory.abs_sub_simpleKrigingMean_le`, `ProbabilityTheory.abs_sub_simpleKrigingMean_le_simpleKrigingStd`, `ProbabilityTheory.abs_sub_krigingMean_le_of_posSemidef`, `ProbabilityTheory.abs_sub_krigingMean_le`, `ProbabilityTheory.mul_sqrt_simpleKriging_le_sqrt_krigingVariance`, `ProbabilityTheory.posSemidef_sub_outerKernel_of_le`, `ProbabilityTheory.posSemidef_sub_outerKernel_sum`: pointwise RKHS kriging error bounds, Gaussian RBF Loewner transfer, and finite kernel-combination norm bounds.
- `ProbabilityTheory.max_sub_le_bullEIRatio_mul_expectedImprovement`, `ProbabilityTheory.unitExpectedImprovement_neg_mul_le_expectedImprovement`, `ProbabilityTheory.max_sub_le_bullEIRatio_mul_expectedImprovement_kriging_of_posSemidef`, `ProbabilityTheory.unitExpectedImprovement_neg_mul_le_kriging_of_posSemidef`, `ProbabilityTheory.max_sub_le_bullEIRatio_mul_expectedImprovement_kriging`, `ProbabilityTheory.unitExpectedImprovement_neg_mul_le_kriging`, `ProbabilityTheory.max_sub_le_bullEIRatio_mul_expectedImprovement_simpleKriging_of_posSemidef`, `ProbabilityTheory.unitExpectedImprovement_neg_mul_le_simpleKriging_of_posSemidef`, `ProbabilityTheory.max_sub_le_bullEIRatio_mul_expectedImprovement_simpleKriging`, `ProbabilityTheory.unitExpectedImprovement_neg_mul_le_simpleKriging`, `ProbabilityTheory.exists_nontrivial_rkhs_bull_witness`: Bull's uniform EI inequalities and nontrivial `Fin 2` witness.

**Sources**: [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Bull 2011](https://doi.org/10.48550/arxiv.1101.3501), *Convergence rates of efficient global optimization algorithms*


### Rational Quadratic Gaussian Process Covariance Kernels

`PaperLib.Statistics.GaussianProcess.RationalQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/RationalQuadratic.lean) · 44 public theorems · 3 definitions · 839 lines

Flags: 1 formalization caveat

This module develops the isotropic rational quadratic covariance kernel (Rasmussen and Williams, *Gaussian Processes for Machine Learning*, MIT Press, 2006, Section 4.2) under standard Lean axioms, establishing its Gamma scale-mixture representation over squared-exponential kernels, infinite-dimensional strict positive definiteness, finite Gram matrix invertibility and nugget regularization, canonical Kolmogorov Gaussian process laws, convergence to the squared-exponential kernel as the shape parameter $\alpha \to \infty$, and parameter sharpness and planar witnesses:

1. **Kernel and Gram Matrix Definitions and Elementary Properties**: `ProbabilityTheory.rationalQuadKernel`, `ProbabilityTheory.rationalQuadGramMatrix`, diagonal evaluation, symmetry, positivity, upper bounds, and joint continuity (`@[fun_prop]`) for $\alpha > 0$.
2. **Gamma Scale-Mixture Representation and Strict Positive Definiteness**: Laplace-transform identity `ProbabilityTheory.one_add_rpow_neg_eq_integral_gammaPDFReal` and scale-mixture identity `ProbabilityTheory.rationalQuadKernel_eq_integral_squaredExpKernel`, yielding `ProbabilityTheory.posSemidef_rationalQuadKernel`, `ProbabilityTheory.isCovarianceKernel_rationalQuadKernel`, and infinite-dimensional strict positive definiteness `ProbabilityTheory.isStrictlyPosDef_rationalQuadKernel` on arbitrary real inner-product spaces.
3. **Finite Gram Matrices, Nugget Regularization, and Canonical Gaussian Process Law**: `ProbabilityTheory.posSemidef_rationalQuadGramMatrix`, `ProbabilityTheory.posDef_rationalQuadGramMatrix`, `ProbabilityTheory.det_rationalQuadGramMatrix_pos`, `ProbabilityTheory.isUnit_rationalQuadGramMatrix`, nugget-regularized positive definiteness `ProbabilityTheory.posDef_nuggetMatrix_rationalQuadGramMatrix` without site injectivity, and the canonical Kolmogorov Gaussian process law `ProbabilityTheory.rationalQuadProcessLaw` with exact Gaussianity, mean, covariance, and marginal variance formulas.
4. **Squared-Exponential Limit as $\alpha \to \infty$**: `ProbabilityTheory.tendsto_rationalQuadKernel_atTop` and entrywise Gram matrix convergence `ProbabilityTheory.tendsto_rationalQuadGramMatrix_atTop`.
5. **Parameter Sharpness and Planar Witness**: `ProbabilityTheory.not_isStrictlyPosDef_rationalQuadKernel_zero`, `ProbabilityTheory.not_isStrictlyPosDef_rationalQuadKernel_of_nonpos`, `ProbabilityTheory.not_isCovarianceKernel_rationalQuadKernel_neg`, `ProbabilityTheory.not_posSemidef_rationalQuadKernel_neg`, `ProbabilityTheory.not_posSemidef_rationalQuadKernel_neg_one`, and `ProbabilityTheory.exists_nontrivial_rationalQuadGramMatrix_witness` on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `ProbabilityTheory.rationalQuadKernel`, `ProbabilityTheory.rationalQuadGramMatrix`: isotropic rational quadratic covariance kernel and associated finite Gram matrices.
- `ProbabilityTheory.one_add_rpow_neg_eq_integral_gammaPDFReal`, `ProbabilityTheory.rationalQuadKernel_eq_integral_squaredExpKernel`: Gamma scale-mixture representation of inverse power functions and of `rationalQuadKernel`.
- `ProbabilityTheory.posSemidef_rationalQuadKernel`, `ProbabilityTheory.isCovarianceKernel_rationalQuadKernel`, `ProbabilityTheory.isStrictlyPosDef_rationalQuadKernel`: positive semidefiniteness, covariance-kernel property, and strict positive definiteness on arbitrary real inner-product spaces.
- `ProbabilityTheory.posDef_rationalQuadGramMatrix`, `ProbabilityTheory.det_rationalQuadGramMatrix_pos`, `ProbabilityTheory.isUnit_rationalQuadGramMatrix`, `ProbabilityTheory.posDef_nuggetMatrix_rationalQuadGramMatrix`: Gram matrix positive definiteness, determinant positivity, invertibility, and nugget regularization.
- `ProbabilityTheory.rationalQuadProcessLaw`, `ProbabilityTheory.isGaussianProcess_eval_rationalQuadProcessLaw`, `ProbabilityTheory.integral_eval_rationalQuadProcessLaw`, `ProbabilityTheory.covariance_eval_rationalQuadProcessLaw`, `ProbabilityTheory.variance_eval_rationalQuadProcessLaw`: canonical rational quadratic Gaussian process law and coordinate moments.
- `ProbabilityTheory.tendsto_rationalQuadKernel_atTop`, `ProbabilityTheory.tendsto_rationalQuadGramMatrix_atTop`: pointwise and Gram-matrix convergence to `squaredExpKernel` as $\alpha \to \infty$.
- `ProbabilityTheory.not_isStrictlyPosDef_rationalQuadKernel_zero`, `ProbabilityTheory.not_posSemidef_rationalQuadKernel_neg`, `ProbabilityTheory.not_posSemidef_rationalQuadKernel_neg_one`, `ProbabilityTheory.exists_nontrivial_rationalQuadGramMatrix_witness`: parameter sharpness and nontrivial two-node planar witness.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*


### Sequential Conditioning of Continuous-Path Multi-Output Gaussian Processes

`PaperLib.Statistics.GaussianProcess.SequentialConditioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SequentialConditioning.lean) · 15 public theorems · 5 definitions · 1,179 lines

This module develops regular conditional distribution (`ProbabilityTheory.condDistrib`) conditioning for continuous-path multi-output Gaussian processes on compact metric domains `X`:

1. **Continuous Path Outer Product**: `ProbabilityTheory.pathOuterProd`, a continuous bilinear map `C(X, EuclideanSpace ℝ ι) →L[ℝ] C(X, EuclideanSpace ℝ ι) →L[ℝ] C(X × X, ι → ι → ℝ)` representing `(g₁, g₂) ↦ ((x, x') ↦ (i, j ↦ g₁ x i * g₂ x' j))` under the elementwise supremum norm.
2. **Conditional Mean-Covariance Gaussian Processes**: `ProbabilityTheory.IsCondMeanCovGaussianProcess`, Bochner conditional expectation bridges (`IsCondMeanCovGaussianProcess.condExp_eval_coord_ae_eq`, `IsCondMeanCovGaussianProcess.condExp_path_ae_eq`, `IsCondMeanCovGaussianProcess.condExp_outerProd_ae_eq`, `IsCondMeanCovGaussianProcess.condExp_cov_ae_eq`), and one-step predictive Gaussianity (`IsMeanCovMultiGaussianProcess.map_eval_add_noise`).
3. **Initialization and Sequential Matheron Conditioning**: `ProbabilityTheory.exists_gpStep_markovKernel` (one-step Matheron Markov kernel disintegration), `ProbabilityTheory.isCondMeanCovGaussianProcess_of_indepFun`, `ProbabilityTheory.condDistrib_obs_step_measurable` (conditional Gaussian law of an adaptive noisy scalar observation), `ProbabilityTheory.isCondMeanCovGaussianProcess_step_measurable` (adaptive `Θ`-measurable query `(x₀, i₀)` with independent Gaussian observation noise), and `ProbabilityTheory.isCondMeanCovGaussianProcess_step` (deterministic query specialization).
4. **Non-Vacuity Witness**: `ProbabilityTheory.exists_multiOutput_continuousPath_gp_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`pathOuterProd`, `pathOuterProd_def`, `pathOuterProd_apply`, `IsCondMeanCovGaussianProcess`, `isCondMeanCovGaussianProcess_def`, `isCondMeanCovGaussianProcess_iff`, `IsCondMeanCovGaussianProcess.condExp_eval_coord_ae_eq`, `IsCondMeanCovGaussianProcess.condExp_path_ae_eq`, `IsCondMeanCovGaussianProcess.condExp_outerProd_ae_eq`, `IsCondMeanCovGaussianProcess.condExp_cov_ae_eq`, `IsMeanCovMultiGaussianProcess.map_eval_add_noise`, `isCondMeanCovGaussianProcess_of_indepFun`, `isCondMeanCovGaussianProcess_step_measurable`, `isCondMeanCovGaussianProcess_step`, `exists_gpStep_markovKernel`, `condDistrib_obs_step_measurable`, `exists_multiOutput_continuousPath_gp_witness`

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Álvarez, Rosasco & Lawrence 2012](https://doi.org/10.1561/2200000036), *Kernels for Vector-Valued Functions: A Review*; [Matheron 1973](https://doi.org/10.1017/s0001867800039379), *The intrinsic random functions and their applications*


### Conditionally Independent Gaussian Process Families and Disintegration

`PaperLib.Statistics.GaussianProcess.SequentialKriging.ConditionalGaussianFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SequentialKriging/ConditionalGaussianFamily.lean) · 18 public theorems · 4 definitions · 1,016 lines

This module develops measure-theoretic disintegration and conditional Gaussian process family foundations for sequential kriging:

1. **Measurable Evaluation and Complex Conditional Expectation Helpers**: `MeasureTheory.measurable_eval_continuous` (Carathéodory measurability for compositions with an `m`-measurable index map) and `MeasureTheory.condExp_complex_mul_of_stronglyMeasurable_left` (pulling out bounded `m`-strongly measurable complex factors).
2. **Conditional Characteristic Function Disintegration**: `ProbabilityTheory.map_restrict_eq_bind_of_condExp_charFun` and `ProbabilityTheory.condExp_comp_eq_integral_of_condExp_charFun`, identifying conditional pushforward laws and conditional expectations on separable Hilbert spaces from conditional characteristic functions against a Markov kernel.
3. **Conditionally Independent Gaussian Process Families**: `ProbabilityTheory.IsCondIndepGaussianFamily`, basic projections and conditional expectation identities (`ProbabilityTheory.IsCondIndepGaussianFamily.condExp_eq`), and the unconditional base case `ProbabilityTheory.isCondIndepGaussianFamily_bot` for mutually independent Gaussian processes.
4. **Measurable Evaluation and Degenerate Conditional Variance Collapse**: `ProbabilityTheory.IsCondIndepGaussianFamily.eval_measurable`, `ProbabilityTheory.IsCondIndepGaussianFamily.aemeasurable_eval_measurable`, and `ProbabilityTheory.IsCondIndepGaussianFamily.ae_eq_mean_of_condCov_eq_zero`.

**Main declarations**

- `MeasureTheory.measurable_eval_continuous`, `MeasureTheory.condExp_complex_mul_of_stronglyMeasurable_left`: reusable Carathéodory measurability and complex conditional-expectation pull-out lemmas.
- `ProbabilityTheory.map_restrict_eq_bind_of_condExp_charFun`, `ProbabilityTheory.condExp_comp_eq_integral_of_condExp_charFun`: restricted disintegration and conditional expectation formulas from conditional characteristic functions.
- `ProbabilityTheory.IsCondIndepGaussianFamily`, `ProbabilityTheory.isCondIndepGaussianFamily_bot`, `ProbabilityTheory.IsCondIndepGaussianFamily.condExp_eq`: conditional independent Gaussian process family predicate, `⊥`-base case, and coordinate conditional expectations.
- `ProbabilityTheory.IsCondIndepGaussianFamily.eval_measurable`, `ProbabilityTheory.IsCondIndepGaussianFamily.aemeasurable_eval_measurable`, `ProbabilityTheory.IsCondIndepGaussianFamily.ae_eq_mean_of_condCov_eq_zero`: random evaluation point substitution and almost-sure collapse to the conditional mean when conditional variance vanishes.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Equicontinuity, Polarization, and Deterministic Uniform Convergence of Sequential Kriging

`PaperLib.Statistics.GaussianProcess.SequentialKriging.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SequentialKriging/Convergence.lean) · 17 public theorems · 4 definitions · 634 lines

Flags: 1 formalization caveat

This module proves deterministic equicontinuity, polarization, and uniform convergence on compacta for sequential Gaussian process conditional covariance and standard deviation:

1. **Equicontinuity Moduli**: `ProbabilityTheory.abs_gpKrigingStd_sub_le` and `ProbabilityTheory.abs_gpKrigingCov_diag_sub_le`.
2. **Polarization Decomposition and Pointwise Limits**: `ProbabilityTheory.gpKrigingCov_polarization`, limiting conditional covariance `ProbabilityTheory.gpLimitCov`, limiting conditional standard deviation `ProbabilityTheory.gpLimitStd`, pointwise convergence `ProbabilityTheory.tendsto_gpKrigingCov` and `ProbabilityTheory.tendsto_gpKrigingStd`, and kernel properties `ProbabilityTheory.gpLimitCov_symm` and `ProbabilityTheory.isCovarianceKernel_gpLimitCov`.
3. **Continuity and Uniform Convergence on Compacta**: `ProbabilityTheory.continuous_gpLimitCov`, `ProbabilityTheory.continuous_gpLimitStd`, `ProbabilityTheory.tendstoUniformlyOn_gpKrigingCov_of_isCompact`, and `ProbabilityTheory.tendstoUniformlyOn_gpKrigingStd_of_isCompact`.

**Main declarations**

- `ProbabilityTheory.abs_gpKrigingStd_sub_le`, `ProbabilityTheory.abs_gpKrigingCov_diag_sub_le`: equicontinuity moduli of sequential kriging standard deviation and variance.
- `ProbabilityTheory.gpKrigingCov_polarization`: polarization decomposition of `gpKrigingCov`.
- `ProbabilityTheory.gpLimitCov`, `ProbabilityTheory.gpLimitStd`: limiting conditional covariance and standard deviation along an observation sequence.
- `ProbabilityTheory.continuous_gpLimitCov`, `ProbabilityTheory.continuous_gpLimitStd`, `ProbabilityTheory.tendstoUniformlyOn_gpKrigingCov_of_isCompact`, `ProbabilityTheory.tendstoUniformlyOn_gpKrigingStd_of_isCompact`: continuity of limits and deterministic uniform convergence on compact sets.

**Sources**: [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*


### Sequential Kriging Kernels and Hilbert-Space Orthogonal Projection Realization

`PaperLib.Statistics.GaussianProcess.SequentialKriging.Kernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SequentialKriging/Kernel.lean) · 31 public theorems · 4 definitions · 477 lines

This module develops the deterministic kernel and Hilbert-space foundations of sequential Gaussian process conditioning (kriging):

1. **Kernel Gram Matrices, Kriging Conditional Moments, and Bridges**: `ProbabilityTheory.kernelGramMatrix`, `ProbabilityTheory.gpKrigingMean`, `ProbabilityTheory.gpKrigingCov`, and `ProbabilityTheory.gpKrigingStd`, with `@[simp, grind =]` evaluation/zero/empty lemmas and exact bridges to `ProbabilityTheory.simpleKrigingPredMean` / `ProbabilityTheory.simpleKrigingPredCov` (when positive definite) and `EuclideanSpace.gaussianCondMean` / `Matrix.gaussianCondCov`.
2. **Hilbert-Space Orthogonal Projection Realization**: realization of `gpKrigingCov` as the inner product of orthogonal projections onto the orthogonal complement of sampled feature vectors via `Matrix.PosSemidef.sqrt` and `Matrix.PosSemidef.toBlocks₁₂_mul_covariancePseudoInverse_mul`, deducing `ProbabilityTheory.gpKrigingCov_nonneg`, `ProbabilityTheory.gpKrigingCov_le_prior`, `ProbabilityTheory.gpKrigingStd_nonneg`, `ProbabilityTheory.gpKrigingStd_le_prior`, `ProbabilityTheory.gpKrigingCov_symm`, `ProbabilityTheory.gpKrigingCov_sq_le_mul_diag`, and `ProbabilityTheory.isCovarianceKernel_gpKrigingCov`.

**Main declarations**

- `ProbabilityTheory.kernelGramMatrix`, `ProbabilityTheory.gpKrigingMean`, `ProbabilityTheory.gpKrigingCov`, `ProbabilityTheory.gpKrigingStd`: Gram matrices and pseudoinverse-based Gaussian process conditional mean, covariance, and standard deviation.
- `ProbabilityTheory.gpKrigingMean_eq_simpleKrigingPredMean`, `ProbabilityTheory.gpKrigingCov_eq_simpleKrigingPredCov`, `ProbabilityTheory.gpKrigingMean_eq_gaussianCondMean`, `ProbabilityTheory.gpKrigingCov_eq_gaussianCondCov`: exact algebraic bridges.
- `ProbabilityTheory.gpKrigingCov_nonneg`, `ProbabilityTheory.gpKrigingCov_le_prior`, `ProbabilityTheory.gpKrigingStd_nonneg`, `ProbabilityTheory.gpKrigingStd_le_prior`, `ProbabilityTheory.gpKrigingCov_symm`, `ProbabilityTheory.gpKrigingCov_sq_le_mul_diag`, `ProbabilityTheory.isCovarianceKernel_gpKrigingCov`: fundamental conditional covariance bounds and Cauchy–Schwarz inequality.

**Sources**: [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Matheron 1973](https://doi.org/10.1017/s0001867800039379), *The intrinsic random functions and their applications*


### Sequential Kriging Martingale Limits and Unconditional Covariance Convergence

`PaperLib.Statistics.GaussianProcess.SequentialKriging.MartingaleLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SequentialKriging/MartingaleLimit.lean) · 20 public theorems · 5 definitions · 844 lines

Flags: 2 formalization caveats

This module establishes asymptotic convergence theorems for sequential Gaussian process conditioning (kriging) along adaptive observation sequences. All results are proved unconditionally under standard Lean axioms and live in `namespace PaperLib.ProbabilityTheory`.

**Main definitions**

- `PaperLib.ProbabilityTheory.gpSeqLimitCov`: pointwise limit of the sequential conditional covariance kernel along the observation horizon.
- `PaperLib.ProbabilityTheory.gpSeqLimitStd`: limiting sequential conditional standard deviation `√(gpSeqLimitCov K₀ obsIdx obsSite k ω s s)`.
- `PaperLib.ProbabilityTheory.gpSeqLimitMean`: pointwise limit of the sequential conditional mean along the observation horizon.
- `PaperLib.ProbabilityTheory.seqObsFiltrationObj`: bundled `Filtration ℕ mΩ` for the adaptive observation σ-algebras `seqObsFiltration m₀ obsVal`.

**Main results**

- `PaperLib.ProbabilityTheory.tendsto_seqCondCov`, `PaperLib.ProbabilityTheory.tendsto_seqCondStd`: deterministic pointwise convergence of sequential conditional covariances and standard deviations.
- `PaperLib.ProbabilityTheory.isCovarianceKernel_gpSeqLimitCov`, `PaperLib.ProbabilityTheory.gpSeqLimitCov_nonneg`, `PaperLib.ProbabilityTheory.gpSeqLimitCov_le_prior`, `PaperLib.ProbabilityTheory.gpSeqLimitCov_symm`, `PaperLib.ProbabilityTheory.gpSeqLimitStd_nonneg`, `PaperLib.ProbabilityTheory.gpSeqLimitStd_sq`: covariance-kernel preservation and bounds for the limiting sequential covariance and standard deviation.
- `PaperLib.ProbabilityTheory.continuous_gpSeqLimitCov`, `PaperLib.ProbabilityTheory.continuous_gpSeqLimitStd`, `PaperLib.ProbabilityTheory.tendstoUniformlyOn_seqCondCov_of_isCompact`, `PaperLib.ProbabilityTheory.tendstoUniformlyOn_seqCondStd_of_isCompact`: continuity of the limits and unconditional uniform convergence on compacta.
- `PaperLib.ProbabilityTheory.IsCondIndepGaussianFamily.isGaussianProcess_of_bot`: unconditional Gaussianity of each component process under trivial initial conditioning `m₀ = ⊥`.
- `PaperLib.ProbabilityTheory.tendstoUniformlyOn_seqCondMean_of_isCompact`, `PaperLib.ProbabilityTheory.ae_continuous_and_tendstoUniformlyOn_seqCondMean`, `PaperLib.ProbabilityTheory.ae_continuous_and_tendstoUniformlyOn_seqCondMean_of_bot`: almost-sure compact-uniform and global locally uniform martingale convergence of the sequential conditional mean to a continuous limit path.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*


### One-Step Sequential Kriging Update Operators and Conditioning

`PaperLib.Statistics.GaussianProcess.SequentialKriging.OneStepUpdate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SequentialKriging/OneStepUpdate.lean) · 18 public theorems · 11 definitions · 1,322 lines

Flags: 2 formalization caveats

This module develops the one-step scalar kriging update operators and the one-step sequential Gaussian process conditioning theorem on conditionally independent Gaussian process families under standard Lean axioms:

1. **One-Step Scalar Kriging Update Operators**: `ProbabilityTheory.krigingUpdateMean` and `ProbabilityTheory.krigingUpdateCov`, together with exact algebraic bridges (`ProbabilityTheory.krigingUpdateCov_gpKrigingCov`, `ProbabilityTheory.krigingUpdateMean_gpKrigingMean`) to `gpKrigingMean` and `gpKrigingCov`, pathwise and joint continuity preservation (`ProbabilityTheory.continuous_krigingUpdateMean`, `ProbabilityTheory.continuous_krigingUpdateCov`), and positive-semidefinite covariance kernel preservation (`ProbabilityTheory.isCovarianceKernel_krigingUpdateCov`).
2. **One-Step Sequential Gaussian Conditioning**: `ProbabilityTheory.IsCondIndepGaussianFamily.snoc_obs` and `ProbabilityTheory.IsCondIndepGaussianFamily.snoc_obs_formula`, proving that adjoining a new observation `Y ω = f k₀ (Z ω) ω` at an `m`-measurable site `Z` produces an `m ⊔ MeasurableSpace.comap Y inferInstance`-conditionally independent Gaussian process family.

**Main declarations**

- `ProbabilityTheory.krigingUpdateMean`, `ProbabilityTheory.krigingUpdateCov`: one-step scalar Schur-complement kriging mean and covariance update operators.
- `ProbabilityTheory.krigingUpdateCov_gpKrigingCov`, `ProbabilityTheory.krigingUpdateMean_gpKrigingMean`, `ProbabilityTheory.continuous_krigingUpdateMean`, `ProbabilityTheory.continuous_krigingUpdateCov`, `ProbabilityTheory.isCovarianceKernel_krigingUpdateCov`: bridges to batch kriging moments and preservation of continuity and covariance kernels.
- `ProbabilityTheory.IsCondIndepGaussianFamily.snoc_obs`, `ProbabilityTheory.IsCondIndepGaussianFamily.snoc_obs_formula`: one-step sequential conditioning theorem for conditionally independent Gaussian process families.

**Sources**: [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*


### Banach-Space Martingale Convergence, Gaussian Path Integrability, and Kriging Regularity

`PaperLib.Statistics.GaussianProcess.SequentialKriging.PathIntegrability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SequentialKriging/PathIntegrability.lean) · 14 public theorems · 1 definitions · 797 lines

This module develops Banach-space martingale convergence, continuous-path Gaussian process integrability and regularity, and continuity and strict positivity of sequential kriging moments:

1. **Separable Banach-space Lévy upward martingale convergence**: `MeasureTheory.Integrable.tendsto_ae_condExp_of_secondCountable` and `MeasureTheory.tendsto_ae_condExp_of_secondCountable`.
2. **Continuous-path Gaussian processes, Fernique moments, and continuity of mean/covariance**: `ProbabilityTheory.continuousPathGP` in `C(X, ℝ)` for compact pseudometric `X`, `ProbabilityTheory.hasGaussianLaw_continuousPathGP`, `ProbabilityTheory.memLp_continuousPathGP`, `ProbabilityTheory.memLp_two_continuousPathGP`, `ProbabilityTheory.integrable_continuousPathGP`, and automatic continuity `ProbabilityTheory.continuous_mean_of_isMeanCovGaussianProcess` and `ProbabilityTheory.continuous_cov_of_isMeanCovGaussianProcess` on arbitrary pseudometric spaces under almost-surely continuous sample paths.
3. **Continuity and strict positivity of sequential kriging**: `ProbabilityTheory.continuous_gpKrigingMean`, `ProbabilityTheory.continuous_gpKrigingCov`, `ProbabilityTheory.gpKrigingCov_pos_of_strictPosDef`, and `ProbabilityTheory.gpKrigingStd_pos_of_strictPosDef`.

**Main declarations**

- `MeasureTheory.Integrable.tendsto_ae_condExp_of_secondCountable`, `MeasureTheory.tendsto_ae_condExp_of_secondCountable`.
- `ProbabilityTheory.continuousPathGP`, `ProbabilityTheory.continuousPathGP_def`, `ProbabilityTheory.continuousPathGP_apply`, `ProbabilityTheory.hasGaussianLaw_continuousPathGP`, `ProbabilityTheory.memLp_continuousPathGP`, `ProbabilityTheory.memLp_two_continuousPathGP`, `ProbabilityTheory.integrable_continuousPathGP`.
- `ProbabilityTheory.continuous_mean_of_isMeanCovGaussianProcess`, `ProbabilityTheory.continuous_cov_of_isMeanCovGaussianProcess`.
- `ProbabilityTheory.continuous_gpKrigingMean`, `ProbabilityTheory.continuous_gpKrigingCov`, `ProbabilityTheory.gpKrigingCov_pos_of_strictPosDef`, `ProbabilityTheory.gpKrigingStd_pos_of_strictPosDef`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Adler 1990](https://doi.org/10.1214/lnms/1215467924), *An introduction to continuity, extrema, and related topics for general Gaussian processes*; [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*


### Rank-1 Sequential Kriging Updates, Variance Monotonicity, and Site Interpolation

`PaperLib.Statistics.GaussianProcess.SequentialKriging.RankOneUpdate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SequentialKriging/RankOneUpdate.lean) · 14 public theorems · 1 definitions · 1,023 lines

This module develops 1-step `Fin.snoc` updates, variance monotonicity, and exact observation-site interpolation for Gaussian process conditional means, covariances, and standard deviations:

1. **Rank-1 Recursive Updates**: 1-step Schur-complement update `ProbabilityTheory.gpKrigingCov_snoc` and 1-step conditional mean update `ProbabilityTheory.gpKrigingMean_snoc_of_eq` / `ProbabilityTheory.gpKrigingMean_snoc`.
2. **Monotonicity Under Conditioning**: 1-step monotonicity `ProbabilityTheory.gpKrigingCov_antitone_snoc` and `ProbabilityTheory.gpKrigingStd_antitone_snoc`, arbitrary site pullback monotonicity `ProbabilityTheory.gpKrigingCov_comp_le`, and sample-horizon antitonicity `ProbabilityTheory.gpKrigingCov_antitone` and `ProbabilityTheory.gpKrigingStd_antitone`.
3. **Exact Site Interpolation**: vanishing conditional variance and covariance at observed sites (`ProbabilityTheory.gpKrigingCov_eq_zero_of_mem`, `ProbabilityTheory.gpKrigingCov_eq_zero_of_mem_right`, `ProbabilityTheory.gpKrigingStd_eq_zero_of_mem`) and exact conditional mean interpolation for consistent observations (`ProbabilityTheory.gpKrigingMean_self`, `ProbabilityTheory.gpKrigingMean_eq_of_mem`, `ProbabilityTheory.gpKrigingMean_eq_of_mem_of_posDef`).

**Main declarations**

- `ProbabilityTheory.gpKrigingCov_snoc`, `ProbabilityTheory.gpKrigingMean_snoc_of_eq`, `ProbabilityTheory.gpKrigingMean_snoc`: 1-step rank-1 kriging covariance and mean updates.
- `ProbabilityTheory.gpKrigingCov_antitone_snoc`, `ProbabilityTheory.gpKrigingStd_antitone_snoc`, `ProbabilityTheory.gpKrigingCov_comp_le`, `ProbabilityTheory.gpKrigingCov_antitone`, `ProbabilityTheory.gpKrigingStd_antitone`: kriging variance and standard deviation monotonicity.
- `ProbabilityTheory.gpKrigingCov_eq_zero_of_mem`, `ProbabilityTheory.gpKrigingCov_eq_zero_of_mem_right`, `ProbabilityTheory.gpKrigingStd_eq_zero_of_mem`, `ProbabilityTheory.gpKrigingMean_self`, `ProbabilityTheory.gpKrigingMean_eq_of_mem`, `ProbabilityTheory.gpKrigingMean_eq_of_mem_of_posDef`: exact site interpolation.

**Sources**: [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*


### Recursive Sequential Kriging Along Adaptive Observation Sequences

`PaperLib.Statistics.GaussianProcess.SequentialKriging.SequentialUpdate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SequentialKriging/SequentialUpdate.lean) · 26 public theorems · 9 definitions · 650 lines

This module develops recursive multi-step sequential Gaussian process conditioning (kriging) along adaptive observation sequences and identifies the recursive conditional moments with batch kriging predictors under standard Lean axioms:

1. **Named Family Step Updates**: `ProbabilityTheory.krigingStepMean`, `ProbabilityTheory.krigingStepCov`, `ProbabilityTheory.IsCondIndepGaussianFamily.snoc_obs_step`, continuity and covariance-kernel preservation, and batch step identification `ProbabilityTheory.IsCondIndepGaussianFamily.snoc_obs_with_gpKriging`.
2. **Adaptive Observation Filtration and Recursive Conditional Moments**: `ProbabilityTheory.seqObsFiltration`, `ProbabilityTheory.seqCondCov`, `ProbabilityTheory.seqCondMean`, continuity and kernel preservation along the horizon `n`, and inductive conditional Gaussianity `ProbabilityTheory.isCondIndepGaussianFamily_seqCond`.
3. **Batch Kriging Identification**: `ProbabilityTheory.seqObsCount`, `ProbabilityTheory.seqObsSubIdx`, `ProbabilityTheory.seqObsSites`, `ProbabilityTheory.seqObsVals`, `ProbabilityTheory.seqCondCov_eq_gpKrigingCov`, and `ProbabilityTheory.seqCondMean_ae_eq_gpKrigingMean`.

**Main declarations**

- `ProbabilityTheory.krigingStepMean`, `ProbabilityTheory.krigingStepCov`, `ProbabilityTheory.IsCondIndepGaussianFamily.snoc_obs_step`, `ProbabilityTheory.IsCondIndepGaussianFamily.snoc_obs_with_gpKriging`.
- `ProbabilityTheory.seqObsFiltration`, `ProbabilityTheory.seqCondCov`, `ProbabilityTheory.seqCondMean`, `ProbabilityTheory.isCondIndepGaussianFamily_seqCond`.
- `ProbabilityTheory.seqObsCount`, `ProbabilityTheory.seqObsSubIdx`, `ProbabilityTheory.seqObsSites`, `ProbabilityTheory.seqObsVals`, `ProbabilityTheory.seqCondCov_eq_gpKrigingCov`, `ProbabilityTheory.seqCondMean_ae_eq_gpKrigingMean`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*


### Canonical GP Posterior Path Laws, Sequential Conditioning, and Truncated Sampling

`PaperLib.Statistics.GaussianProcess.SequentialSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SequentialSampling.lean) · 33 public theorems · 8 definitions · 1,377 lines

Canonical projective-limit Gaussian process posterior laws, finite-batch pushforwards, sequential Markov-kernel Gaussian conditioning across finite batch sequences (including singular repeated query collapse), zero-cross-covariance box factorization, full-support asymptotic coverage for symmetric interval-truncated Gaussians, and correlated box-truncation non-factorization:

1. **Canonical posterior law & truncated Gaussian measures (`ProbabilityTheory.gpPosteriorLaw`, `ProbabilityTheory.truncatedGaussianReal`, `ProbabilityTheory.euclideanBox`, `ProbabilityTheory.boxTruncatedGaussian`)**: projective-limit realization of $\mathcal{GP}(\mu_{Z, \lambda, Y}, k_{Z, \lambda})$ on `X → ℝ` together with symmetric interval-truncated univariate Gaussian measures and box-truncated multivariate Gaussians.
2. **Sequential Gaussian conditioning & singular collapse**: finite-batch evaluation pushforwards, two-batch and inductive $L$-batch Markov-kernel conditioning via generalized Schur complements and Moore–Penrose pseudoinverses, Dirac collapse at repeated query batches $Z_2 = Z_1$, and product factorization of box-truncated Gaussians under vanishing cross-covariance.
3. **Truncated coverage & correlated non-factorization**: full interval support, strictly positive ball hitting probability $p_{\mathrm{in}} > 0$, asymptotic sample convergence to probability $1$, explicit i.i.d. infinite-product realization, and strict first-marginal elevation showing that joint box truncation of a correlated bivariate Gaussian never equals a Markov composition product of stepwise interval-truncated kernels.

**Main declarations**

- `ProbabilityTheory.isCovarianceKernel_gpRegCov`, `ProbabilityTheory.gpPosteriorLaw`, `ProbabilityTheory.truncatedGaussianRealIcc`, `ProbabilityTheory.truncatedGaussianReal`, `ProbabilityTheory.euclideanBox`, `ProbabilityTheory.boxTruncatedGaussian`, `ProbabilityTheory.seqGaussianBatchKernelStep`, `ProbabilityTheory.seqGaussianBatchLaw`.
- `ProbabilityTheory.map_batchEval_gpPosteriorLaw`, `ProbabilityTheory.map_twoBatch_gpPosteriorLaw_eq_compProd`, `ProbabilityTheory.condDistrib_twoBatch_gpPosteriorLaw`, `ProbabilityTheory.map_seqBatch_gpPosteriorLaw_eq_seqGaussianBatchLaw`, `ProbabilityTheory.gaussianCondCov_repeat_eq_zero`, `ProbabilityTheory.gaussianCondKernel_repeat_eq_dirac`, `ProbabilityTheory.ae_gaussianCondKernel_repeat_eq_dirac`, `ProbabilityTheory.map_boxTruncatedGaussian_sumEquivProd_of_cov_eq_zero`.
- `ProbabilityTheory.isProbabilityMeasure_truncatedGaussianReal`, `ProbabilityTheory.truncatedGaussianReal_ball_pos`, `ProbabilityTheory.tendsto_measureReal_exists_lt_truncatedGaussianReal`, `ProbabilityTheory.exists_iid_truncatedGaussianReal_tendsto`, `ProbabilityTheory.measureReal_fst_boxTruncatedGaussian_gt`, `ProbabilityTheory.not_boxTruncatedGaussian_eq_compProd`, `ProbabilityTheory.exists_nontrivial_boxTruncatedGaussian_nonfactorization`.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Isotropic and Anisotropic Squared-Exponential Gaussian Process Kernels

`PaperLib.Statistics.GaussianProcess.SquaredExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/SquaredExponential.lean) · 83 public theorems · 8 definitions · 1,174 lines

Flags: 2 formalization caveats

This module develops isotropic and anisotropic product squared-exponential (Gaussian radial basis function) covariance kernels, their $L^2$-product tensor-product factorizations, infinite-dimensional strict positive definiteness, finite Gram matrix invertibility and nugget regularization, canonical Kolmogorov Gaussian process laws, and exact single- and double-cell volume-averaged 1D kernels and spatial derivatives, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.ProbabilityTheory.squaredExpKernel`, `PaperLib.ProbabilityTheory.anisoSquaredExpKernel`: isotropic and anisotropic product squared-exponential covariance kernels.
- `PaperLib.ProbabilityTheory.squaredExpGramMatrix`, `PaperLib.ProbabilityTheory.anisoSquaredExpGramMatrix`: finite Gram matrices associated with arbitrary evaluation families.
- `PaperLib.ProbabilityTheory.squaredExpProcessLaw`: canonical Kolmogorov projective-limit Gaussian process law on `V → ℝ` with squared-exponential covariance.
- `PaperLib.ProbabilityTheory.cellAvgSquaredExp1D`, `PaperLib.ProbabilityTheory.doubleCellAvgSquaredExp1D`, `PaperLib.ProbabilityTheory.secondDerivCellAvgSquaredExp1D`: dimensionless 1D single-cell and double-cell averaged squared-exponential kernels and second spatial derivative factor.

**Main results**

- `PaperLib.ProbabilityTheory.anisoSquaredExpKernel_eq_mul`, `PaperLib.ProbabilityTheory.anisoSquaredExpKernel_eq_squaredExpKernel_withLp`, `PaperLib.ProbabilityTheory.squaredExpKernel_real_eq`, `PaperLib.ProbabilityTheory.squaredExpKernel_piLp_eq_mul_prod`, `PaperLib.ProbabilityTheory.squaredExpKernel_euclidean_eq_exp_sum`, `PaperLib.ProbabilityTheory.squaredExpKernel_euclidean_eq_prod`: tensor-product factorizations and $L^2$-product coordinate rescaling.
- `PaperLib.ProbabilityTheory.continuous_squaredExpKernel_comp`, `PaperLib.ProbabilityTheory.continuous_anisoSquaredExpKernel_comp`: joint continuity rules (`@[fun_prop]`).
- `PaperLib.ProbabilityTheory.isCovarianceKernel_iff_posSemidef`, `PaperLib.ProbabilityTheory.posSemidef_squaredExpKernel`, `PaperLib.ProbabilityTheory.isCovarianceKernel_squaredExpKernel`, `PaperLib.ProbabilityTheory.posSemidef_anisoSquaredExpKernel`, `PaperLib.ProbabilityTheory.isCovarianceKernel_anisoSquaredExpKernel`: positive semidefiniteness and covariance-kernel characterizations.
- `PaperLib.ProbabilityTheory.isStrictlyPosDef_squaredExpKernel`, `PaperLib.ProbabilityTheory.isStrictlyPosDef_anisoSquaredExpKernel`: strict positive definiteness on arbitrary (possibly infinite-dimensional) real inner-product spaces.
- `PaperLib.ProbabilityTheory.posDef_squaredExpGramMatrix`, `PaperLib.ProbabilityTheory.det_squaredExpGramMatrix_pos`, `PaperLib.ProbabilityTheory.isUnit_squaredExpGramMatrix`, `PaperLib.ProbabilityTheory.posDef_anisoSquaredExpGramMatrix`, `PaperLib.ProbabilityTheory.posDef_nuggetMatrix_squaredExpGramMatrix`: Gram matrix positive definiteness, determinant positivity, invertibility, and nugget regularization.
- `PaperLib.ProbabilityTheory.isGaussianProcess_eval_squaredExpProcessLaw`, `PaperLib.ProbabilityTheory.integral_eval_squaredExpProcessLaw`, `PaperLib.ProbabilityTheory.covariance_eval_squaredExpProcessLaw`, `PaperLib.ProbabilityTheory.variance_eval_squaredExpProcessLaw`: canonical squared-exponential Gaussian process law and coordinate moments.
- `PaperLib.ProbabilityTheory.integral_squaredExpKernel_eq_cellAvg`, `PaperLib.ProbabilityTheory.integral_squaredExpKernel_one_eq_cellAvg`, `PaperLib.ProbabilityTheory.integral_cellAvgSquaredExp1D_eq_doubleCellAvg`, `PaperLib.ProbabilityTheory.doubleCellAvgSquaredExp1D_neg`, `PaperLib.ProbabilityTheory.doubleCellAvgSquaredExp1D_zero`, `PaperLib.ProbabilityTheory.hasDerivAt_cellAvgSquaredExp1D`, `PaperLib.ProbabilityTheory.hasDerivAt_deriv_cellAvgSquaredExp1D`: exact cell-averaged integral identities, symmetry, and first/second spatial derivatives.
- `PaperLib.ProbabilityTheory.not_isStrictlyPosDef_squaredExpKernel_zero`, `PaperLib.ProbabilityTheory.not_isStrictlyPosDef_squaredExpKernel_of_nonpos`, `PaperLib.ProbabilityTheory.not_isCovarianceKernel_squaredExpKernel_neg`, `PaperLib.ProbabilityTheory.not_posSemidef_squaredExpKernel_neg`: parameter sharpness theorems.

**Literature-linked results**

- *theorem, exact match* — Proves 1D specialization, L2-product coordinate rescaling, and tensor-product factorizations of squared-exponential kernels. (6 declarations; Rasmussen & Williams 2006; Adler 1990)
- *theorem, exact match* — Proves positive semidefiniteness and infinite-dimensional strict positive definiteness of isotropic and anisotropic squared-exponential kernels on inner-product spaces, Gram matrix invertibility, and Kolmogorov GP realization. (6 declarations; Wendland 2004; Rasmussen & Williams 2006)
- *theorem, close match* — Proves exact 1D single-cell and double-cell volume averages, symmetry, diagonal evaluation, and first/second spatial derivatives of the cell-averaged squared-exponential kernel. (7 declarations; Scheuerer, Schaback & Schlather 2013)

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Adler 1990](https://doi.org/10.1214/lnms/1215467924), *An introduction to continuity, extrema, and related topics for general Gaussian processes*; [Scheuerer, Schaback & Schlather 2013](https://doi.org/10.1017/s0956792513000016), *Interpolation of spatial data – A stochastic or a deterministic problem?*


### Stationary Covariance Kernels for Gaussian Processes

`PaperLib.Statistics.GaussianProcess.StationaryKernels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GaussianProcess/StationaryKernels.lean) · 42 public theorems · 4 definitions · 757 lines

Flags: 2 formalization caveats

This module develops three classical stationary covariance kernel families and their elementary analytic and positive-semidefiniteness properties:

1. **The $\gamma$-exponential kernel**: `PaperLib.ProbabilityTheory.gammaExpKernel`, normalization, symmetry, positivity, continuity, strict off-diagonal decay, and Hölder increment bound.
2. **The normalized 1D Dirichlet cosine kernel**: `PaperLib.ProbabilityTheory.dirichletCosKernel`, complex exponential and trigonometric feature expansions, positive semidefiniteness (`PaperLib.ProbabilityTheory.posSemidef_dirichletCosKernel`), quadratic increment bound, and non-constancy for $n \ge 1$.
3. **The normalized Wendland compactly supported kernel**: `PaperLib.ProbabilityTheory.wendlandRaw` and `PaperLib.ProbabilityTheory.wendlandPolyKernel`, compact support, nonnegativity, origin positivity, continuity, radial antitonicity, non-constancy, and identification of $(d, q) = (3, 1)$ with `Wendland.wendlandPhi31`.

**Main definitions**

- `PaperLib.ProbabilityTheory.gammaExpKernel`: powered-exponential stationary kernel on a seminormed space.
- `PaperLib.ProbabilityTheory.dirichletCosKernel`: normalized one-dimensional Dirichlet cosine kernel of order $n$.
- `PaperLib.ProbabilityTheory.wendlandRaw`: unnormalized iterated dimension-walk Wendland profile.
- `PaperLib.ProbabilityTheory.wendlandPolyKernel`: normalized compactly supported Wendland radial kernel on a seminormed space.

**Main results**

- `PaperLib.ProbabilityTheory.gammaExpKernel_self`, `PaperLib.ProbabilityTheory.gammaExpKernel_symm`, `PaperLib.ProbabilityTheory.gammaExpKernel_pos`, `PaperLib.ProbabilityTheory.gammaExpKernel_nonneg`, `PaperLib.ProbabilityTheory.gammaExpKernel_le_one`, `PaperLib.ProbabilityTheory.continuous_gammaExpKernel`, `PaperLib.ProbabilityTheory.gammaExpKernel_lt_one_of_ne`, `PaperLib.ProbabilityTheory.one_sub_gammaExpKernel_le`.
- `PaperLib.ProbabilityTheory.dirichletCosKernel_self`, `PaperLib.ProbabilityTheory.dirichletCosKernel_symm`, `PaperLib.ProbabilityTheory.dirichletCosKernel_le_one`, `PaperLib.ProbabilityTheory.dirichletCosKernel_ge_neg_one`, `PaperLib.ProbabilityTheory.continuous_dirichletCosKernel`, `PaperLib.ProbabilityTheory.dirichletCosKernel_eq_re_cexp_sum`, `PaperLib.ProbabilityTheory.dirichletCosKernel_eq_sum_cos_sin`, `PaperLib.ProbabilityTheory.posSemidef_dirichletCosKernel`, `PaperLib.ProbabilityTheory.one_sub_dirichletCosKernel_le`, `PaperLib.ProbabilityTheory.dirichletCosKernel_nonconst`, `PaperLib.ProbabilityTheory.dirichletCosKernel_zero_eq_one`, `PaperLib.ProbabilityTheory.not_dirichletCosKernel_zero_nonconst`.
- `PaperLib.ProbabilityTheory.wendlandRaw_zero_q`, `PaperLib.ProbabilityTheory.wendlandRaw_succ_q`, `PaperLib.ProbabilityTheory.wendlandRaw_of_one_le`, `PaperLib.ProbabilityTheory.wendlandRaw_nonneg`, `PaperLib.ProbabilityTheory.wendlandRaw_at_zero_pos`, `PaperLib.ProbabilityTheory.continuous_wendlandRaw`, `PaperLib.ProbabilityTheory.antitoneOn_wendlandRaw`, `PaperLib.ProbabilityTheory.wendlandRaw_three_one`, `PaperLib.ProbabilityTheory.wendlandPolyKernel_self`, `PaperLib.ProbabilityTheory.wendlandPolyKernel_symm`, `PaperLib.ProbabilityTheory.wendlandPolyKernel_nonneg`, `PaperLib.ProbabilityTheory.wendlandPolyKernel_le_one`, `PaperLib.ProbabilityTheory.wendlandPolyKernel_of_one_le`, `PaperLib.ProbabilityTheory.continuous_wendlandPolyKernel`, `PaperLib.ProbabilityTheory.wendlandPolyKernel_nonconst`.

**Sources**: Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Wendland 1995](https://doi.org/10.1007/bf02123482), *Piecewise polynomial, positive definite and compactly supported radial functions of minimal degree*


