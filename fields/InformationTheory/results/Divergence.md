# Divergence

Area `PaperLib.InformationTheory.Divergence` of DeepMind's PaperLib: 35 modules, 1,260 public theorems, 140 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlphaDivergence/Basic` | 30 | Amari Delta Information Separations |
| `AlphaDivergence/Convergence` | 20 | Convergence Equivalences, TV/Hellinger Bounds, and Mixture Convexity of $\delta$-Divergences |
| `AlphaDivergence/Gaussian` | 21 | Multivariate Gaussian Hellinger Integrals and Delta Information Separations |
| `AlphaMixtureDescent` | 10 | Finite-Mixture Jensen Decoupling and Simplex Power Updates for $\alpha$-Divergence |
| `AlphaSurrogateDescent` | 30 | Log-Ratio Surrogates, Monotone Descent, and Mean-Field Decoupling for $\alpha$-Divergence |
| `AlphaTiltRatio` | 38 | $\alpha$-Geometric and $\alpha$-Mixture Tilt Ratios and Normalized Tilt Measures |
| `AlphaVariational` | 51 | Unnormalized Alpha-Divergence and Variational Equivalence |
| `AugmentedDivergence/Defs` | 39 | Augmented Kullback–Leibler Divergences and Total-Variation Distances |
| `AugmentedDivergence/Duality` | 11 | Duality and Attainment for Augmented Divergences |
| `Bregman/Generators` | 42 | Standard Scalar Bregman Generators and Block-Mass Profiles |
| `Bregman/Scalar` | 55 | Scalar Bregman Divergences on the Nonnegative Half-Line |
| `Bregman/ScoringRule` | 120 | Proper Scoring Rules, Savage Representation, and Information Gain |
| `ChainRelativeDivergence` | 47 | Grading Functions and Chain Relative Divergence |
| `ChainShannonEntropy` | 19 | Reduction of Chain Relative Divergence to Discrete Shannon Entropy |
| `Contraction/ChannelContraction` | 25 | Channel Contraction Coefficients and Confusion Graphs |
| `Contraction/FAlpha` | 14 | Power-Type $f_\alpha$-Divergences and Rényi–Hellinger Bridges |
| `Contraction/FAlphaPinsker` | 40 | Improved $f_\alpha$-Pinsker Inequalities and Generalized Inverse |
| `Contraction/HockeyStick` | 28 | Centered Hockey-Stick ($E_\gamma$) Divergence |
| `Contraction/ReversePinsker` | 35 | Reverse Pinsker Inequalities for $f_\alpha$-Divergences |
| `Contraction/SymmetricChannelContraction` | 15 | Total-Variation Contraction and Local Differential Privacy of Symmetric Channels |
| `CrossStackInterop/HellingerKLConversions` | 30 | Cross-Stack Hellinger, KL Divergence, and Entropy Conversion Bridges |
| `CrossStackInterop/InequalitySandwich` | 30 | Unified Cross-Stack Divergence Inequality Hierarchy and Data Processing |
| `CrossStackInterop/RenyiEntropyBridge` | 30 | Cross-Stack Rényi Divergence, Rényi Entropy, and Tensorization Bridge |
| `FenchelWeakDuality` | 32 | Nonnegative-Domain Fenchel Conjugates, Ben-Tal Weak Duality, and Variance Expansions |
| `MaxRelativeDivergence` | 15 | Maximum Relative Divergence Principle for Chains |
| `MultinomialLogit` | 23 | Multinomial Logit Choice Model, Log-Loss, and Kullback–Leibler Excess Risk |
| `SDivergence/Basic` | 32 | S-Divergence Split Representation, Rigidity, Scaling Lower Bound, and Sharpness Witnesses |
| `SDivergence/Defs` | 54 | S-Divergence, Density Power Divergence, and Cressie–Read Power Divergence Definitions |
| `TsallisDivergence/DeformedLogExp` | 45 | Tsallis Deformed Logarithm, Deformed Exponential, and Scalar Variational Calculus |
| `TsallisDivergence/RelativeEntropy` | 60 | Tsallis Relative Entropy, Escort Densities, Chain Rules, and $L^1$-Lipschitz Continuity |
| `TsallisPinsker` | 13 | Tsallis Pinsker Inequality and $L^1$ Lower Semicontinuity of Tsallis Relative Entropy |
| `Unified/ComparisonInequalities` | 47 | Unified Comparison Inequalities Between Statistical Divergences |
| `Unified/HellingerChiSq` | 83 | Unified Hellinger and Pearson Chi-Squared Divergences |
| `Unified/TotalVariation` | 48 | Normalized Total Variation Distance for Measures and Finite Distributions |
| `Variational` | 28 | Variational Representation of Csiszár $f$-Divergences |

### Amari Delta Information Separations

`PaperLib.InformationTheory.Divergence.AlphaDivergence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/AlphaDivergence/Basic.lean) · 30 public theorems · 3 definitions · 725 lines

Measure-theoretic and density-level Amari $\delta$-information separations $D^{(\delta)}(P \Vert Q)$ and $D^{(\delta)}(f \Vert f_0; \mu)$ on general measurable spaces, with pointwise Young inequalities, nonnegativity, almost-everywhere and measure-level positive definiteness, $\delta \leftrightarrow 1 - \delta$ skew-symmetry, normalized density overlap identities, exact bridges to Hellinger integrals, squared Hellinger distances, and Csiszár $f$-divergences, Markov-morphism data processing, Blackwell mutual-kernel sufficiency invariance, and an explicit Bernoulli non-vacuity witness on `Bool`.

**Main definitions**

- `PaperLib.InformationTheory.deltaDivDensity`, `PaperLib.InformationTheory.deltaDivDensity_def`, `PaperLib.InformationTheory.deltaDivDensity_self`: density-level Amari $\delta$-information separation and self-vanishing.
- `PaperLib.InformationTheory.deltaDiv`, `PaperLib.InformationTheory.deltaDiv_def`, `PaperLib.InformationTheory.deltaDiv_self`: measure-level Amari $\delta$-information separation and self-vanishing.
- `PaperLib.InformationTheory.deltaGen`, `PaperLib.InformationTheory.deltaGen_def`, `PaperLib.InformationTheory.deltaGen_one`: scalar Csiszár $f$-divergence generator $f_\delta(t) = (\delta t + (1 - \delta) - t^\delta) / (\delta(1 - \delta))$.

**Main results**

- `PaperLib.InformationTheory.rpow_mul_rpow_le_linear_comb`, `PaperLib.InformationTheory.rpow_mul_rpow_eq_linear_comb_iff`: pointwise Young inequality and equality characterization for $\delta \in (0, 1)$.
- `PaperLib.InformationTheory.deltaDivDensity_nonneg`, `PaperLib.InformationTheory.deltaDivDensity_eq_zero_iff`, `PaperLib.InformationTheory.deltaDiv_nonneg`, `PaperLib.InformationTheory.deltaDiv_le_inv_mul_one_sub`, `PaperLib.InformationTheory.deltaDiv_eq_zero_iff`: nonnegativity, upper bound, and definiteness for densities and probability measures.
- `PaperLib.InformationTheory.deltaDivDensity_one_sub`, `PaperLib.InformationTheory.deltaDiv_one_sub`, `PaperLib.InformationTheory.deltaDivDensity_eq_one_sub_integral_div`: skew-symmetry under $\delta \mapsto 1 - \delta$ and normalized density overlap representation.
- `PaperLib.InformationTheory.deltaDiv_eq_one_sub_hellingerIntegral_div`, `PaperLib.InformationTheory.deltaDiv_half_eq_four_mul_toReal_ehellingerSq`, `PaperLib.InformationTheory.ofReal_deltaDiv_half_eq_four_mul_ehellingerSq`, `PaperLib.InformationTheory.deltaDiv_half_eq_two_mul_hellingerSq`, `PaperLib.InformationTheory.fDiv_deltaGen_eq_deltaDiv`, `PaperLib.InformationTheory.fDiv_deltaGen`, `PaperLib.InformationTheory.deltaDiv_eq_deltaDivDensity`: exact bridges to `hellingerIntegral`, `ehellingerSq`, `hellingerSq`, `fDiv`, and `deltaDivDensity`.
- `PaperLib.InformationTheory.deltaDiv_map_le`, `PaperLib.InformationTheory.deltaDiv_map_measurableEquiv`, `PaperLib.InformationTheory.deltaDiv_trim_le`, `PaperLib.InformationTheory.deltaDiv_compProd_left`, `PaperLib.InformationTheory.deltaDiv_comp_right_le`, `PaperLib.InformationTheory.deltaDiv_eq_of_mutual_kernel`: data-processing inequalities under measurable maps, sub-$\sigma$-algebras, and Markov kernels, isometric dilation, and Blackwell mutual-kernel sufficiency invariance.
- `PaperLib.InformationTheory.deltaDiv_bernoulli_quarter_half`: explicit non-vacuity witness on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Proves nonnegativity, exact positive definiteness, the Hellinger-integral formula, δ ↔ 1 - δ skew-symmetry, σ-algebra trimming monotonicity, and Markov-kernel data-processing contraction for deltaDiv. (8 declarations; Liese & Vajda 2006)

**Sources**: [Amari 2009](https://doi.org/10.1109/tit.2009.2030485), *$\alpha$-Divergence Is Unique, Belonging to Both $f$-Divergence and Bregman Divergence Classes*; [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*


### Convergence Equivalences, TV/Hellinger Bounds, and Mixture Convexity of $\delta$-Divergences

`PaperLib.InformationTheory.Divergence.AlphaDivergence.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/AlphaDivergence/Convergence.lean) · 20 public theorems · 0 definitions · 882 lines

Quantitative total-variation and squared-Hellinger comparisons for Amari's canonical $\delta$-information separation `PaperLib.InformationTheory.deltaDiv` ($\delta \in (0, 1)$), topological equivalence of squared Hellinger, total variation, and subcritical $\delta$-divergence convergence along arbitrary filters together with boundary failure witnesses at the Kullback–Leibler endpoints $\delta \in \{0, 1\}$, and Markov-kernel and finite-sum mixture convexity.

**Main results**

- `PaperLib.InformationTheory.deltaDiv_eq_one_sub_integral_rnDeriv_div`, `PaperLib.InformationTheory.deltaDiv_fintype`: dominating-measure integral and finite-alphabet formulas for probability measures.
- `PaperLib.InformationTheory.one_sub_toReal_hellingerIntegral_le_tvDist_div`, `PaperLib.InformationTheory.deltaDiv_le_tvDist_div`, `PaperLib.InformationTheory.hellingerIntegral_le_ehellingerAffinity_rpow`, `PaperLib.InformationTheory.max_inv_mul_hellingerSq_le_deltaDiv`, `PaperLib.InformationTheory.hellingerSq_le_deltaDiv`, `PaperLib.InformationTheory.tvDist_sq_le_four_mul_deltaDiv`: two-sided quantitative comparisons with total variation and squared Hellinger distance.
- `PaperLib.InformationTheory.tendsto_deltaDiv_of_tendsto_tvDist`, `PaperLib.InformationTheory.tendsto_tvDist_of_tendsto_deltaDiv`, `PaperLib.InformationTheory.tendsto_deltaDiv_iff_tendsto_tvDist`, `PaperLib.InformationTheory.tfae_tendsto_zero_hellingerSq_tvDist_deltaDiv`: equivalence of convergence in squared Hellinger distance, total variation, and `deltaDiv δ` for all $\delta \in (0, 1)$.
- `PaperLib.InformationTheory.exists_bool_tendsto_tvDist_klDiv_eq_top`, `PaperLib.InformationTheory.exists_nat_tendsto_tvDist_klDiv_tendsto_atTop`, `PaperLib.InformationTheory.exists_nat_tendsto_tvDist_klDiv_rev_tendsto_atTop`: counterexamples at the boundary orders $\delta = 1$ and $\delta = 0$ even under mutual absolute continuity and finite Kullback–Leibler divergence.
- `PaperLib.InformationTheory.deltaDiv_comp_le_integral`, `PaperLib.InformationTheory.deltaDiv_comp_const_le_integral`, `PaperLib.InformationTheory.deltaDiv_sum_le_sum`, `PaperLib.InformationTheory.deltaDiv_sum_const_le_sum`: Markov-kernel and finite-sum mixture convexity of `deltaDiv`.
- `PaperLib.InformationTheory.exists_bool_deltaDiv_pos_lt`: strict sandwich non-vacuity witness on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Proves upper and lower bounds linking deltaDiv to total variation and squared Hellinger distance, topological equivalence of convergence for δ ∈ (0, 1), failure at the KL boundary δ ∈ {0, 1}, and Markov-kernel / finite-mixture convexity. (9 declarations; Liese & Vajda 2006)

**Sources**: [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*; [Pardo 2010](https://doi.org/10.1201/9781420034813), *Statistical Inference Based on Divergence Measures*


### Multivariate Gaussian Hellinger Integrals and Delta Information Separations

`PaperLib.InformationTheory.Divergence.AlphaDivergence.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/AlphaDivergence/Gaussian.lean) · 21 public theorems · 2 definitions · 745 lines

This module derives the exact closed-form Hellinger overlap integral $H_\delta(\mathcal{N}(\mu_1, \Sigma_1) \Vert \mathcal{N}(\mu_2, \Sigma_2))$ and Amari $\delta$-information separation $D^{(\delta)}(\mathcal{N}(\mu_1, \Sigma_1) \Vert \mathcal{N}(\mu_2, \Sigma_2))$ for nondegenerate multivariate Gaussian Borel probability measures on `EuclideanSpace ℝ ι` across orders $\delta \in (0, 1)$, governed by the $\delta$-weighted mixture covariance matrix $\Sigma_\delta = \delta \Sigma_2 + (1 - \delta) \Sigma_1$.

**Main definitions**

- `PaperLib.InformationTheory.gaussianMixtureCov`, `PaperLib.InformationTheory.gaussianMixtureCov_def`: $\delta$-weighted mixture covariance matrix $\Sigma_\delta = \delta \Sigma_2 + (1 - \delta) \Sigma_1$.
- `PaperLib.InformationTheory.gaussianOverlapCoeff`, `PaperLib.InformationTheory.gaussianOverlapCoeff_def`: closed-form Gaussian Hellinger overlap coefficient.

**Main results**

- `PaperLib.InformationTheory.gaussianMixtureCov_self`, `PaperLib.InformationTheory.gaussianMixtureCov_zero`, `PaperLib.InformationTheory.gaussianMixtureCov_one`, `PaperLib.InformationTheory.gaussianMixtureCov_transpose`, `PaperLib.InformationTheory.gaussianMixtureCov_one_sub`, `PaperLib.InformationTheory.posDef_gaussianMixtureCov`: algebraic identities and positive definiteness of $\Sigma_\delta$ for $\delta \in (0, 1)$.
- `PaperLib.InformationTheory.gaussianOverlapCoeff_same_cov`, `PaperLib.InformationTheory.gaussianOverlapCoeff_self`, `PaperLib.InformationTheory.gaussianOverlapCoeff_same_mean`, `PaperLib.InformationTheory.gaussianOverlapCoeff_pos`, `PaperLib.InformationTheory.gaussianOverlapCoeff_le_one`, `PaperLib.InformationTheory.gaussianOverlapCoeff_one_sub`: bounds in $(0, 1]$, specializations, and $\delta \leftrightarrow 1 - \delta$ skew-symmetry of `gaussianOverlapCoeff`.
- `PaperLib.InformationTheory.integral_multivariateGaussianPDFReal_rpow_mul`: exact Lebesgue integral of the weighted geometric-mean density $p_{\mu_1, \Sigma_1}(x)^\delta p_{\mu_2, \Sigma_2}(x)^{1-\delta}$ via precision factorization and quadratic completion.
- `PaperLib.InformationTheory.hellingerIntegral_multivariateGaussian_of_posDef`: closed-form Hellinger integral `ENNReal.ofReal (gaussianOverlapCoeff δ μ₁ μ₂ S₁ S₂)` for nondegenerate multivariate Gaussian laws.
- `PaperLib.InformationTheory.deltaDiv_multivariateGaussian_of_posDef`, `PaperLib.InformationTheory.deltaDiv_multivariateGaussian_same_cov`, `PaperLib.InformationTheory.deltaDiv_multivariateGaussian_smul_one`, `PaperLib.InformationTheory.deltaDiv_multivariateGaussian_same_mean`, `PaperLib.InformationTheory.deltaDiv_half_multivariateGaussian_of_posDef`: closed-form Amari $\delta$-information separation for nondegenerate multivariate Gaussian laws together with its equal-covariance Mahalanobis, isotropic, equal-mean, and order-$1/2$ specializations.

**Literature-linked results**

- *theorem, exact match* — Proves positive definiteness of the weighted covariance mixture and exact closed-form Hellinger integrals and Amari δ-divergences between nondegenerate multivariate Gaussians, including equal-covariance, equal-mean, and squared-Hellinger (δ = 1/2) specializations. (6 declarations; Pardo 2010)

**Sources**: [Pardo 2010](https://doi.org/10.1201/9781420034813), *Statistical Inference Based on Divergence Measures*; [Gil, Alajaji & Linder 2013](https://doi.org/10.1016/j.ins.2013.06.018), *Rényi divergence measures for commonly used univariate continuous distributions*


### Finite-Mixture Jensen Decoupling and Simplex Power Updates for $\alpha$-Divergence

`PaperLib.InformationTheory.Divergence.AlphaMixtureDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/AlphaMixtureDescent.lean) · 10 public theorems · 1 definitions · 680 lines

Flags: 1 formalization caveat

This module develops finite-mixture Jensen decoupling for the extended-real log-ratio surrogate `InformationTheory.alphaLogSurrogate` together with power-like simplex weight updates preserving positivity, normalization, and nonnegativity of the weighted log-ratio objective. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `InformationTheory.simplexPowerUpdate`: power-like probability-simplex weight update `w_j (r_j + c) ^ η / ∑ l, w_l (r_l + c) ^ η`.

**Main results**

- `InformationTheory.mixture_logRatio_le_sum_weighted`, `InformationTheory.alphaLogSurrogate_mixture_le`, `InformationTheory.alphaLogSurrogate_mixture_nonpos`: pointwise and integrated extended-real Jensen decoupling of the mixture log-ratio surrogate into a weight-update term and weighted component-kernel surrogates.
- `InformationTheory.simplexPowerUpdate_def`, `InformationTheory.simplexPowerUpdate_apply`, `InformationTheory.simplexPowerUpdate_pos`, `InformationTheory.sum_simplexPowerUpdate`, `InformationTheory.isProbDist_simplexPowerUpdate`, `InformationTheory.sum_weighted_log_simplexPowerUpdate_nonneg`: definitional unfolding, strict positivity, probability-simplex normalization, and weighted log-ratio monotonicity for exponents `η ∈ (0, 1]` and damping `c ≥ 0`.
- `InformationTheory.exists_fin_two_simplexPowerUpdate_witness`: explicit two-component example on `Fin 2` demonstrating strict positivity, normalization, and a strictly positive weighted log-ratio.

**Sources**: [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Amari 2009](https://doi.org/10.1109/tit.2009.2030485), *$\alpha$-Divergence Is Unique, Belonging to Both $f$-Divergence and Bregman Divergence Classes*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Log-Ratio Surrogates, Monotone Descent, and Mean-Field Decoupling for $\alpha$-Divergence

`PaperLib.InformationTheory.Divergence.AlphaSurrogateDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/AlphaSurrogateDescent.lean) · 30 public theorems · 3 definitions · 1,061 lines

Flags: 1 formalization caveat

This module develops the general theory of extended-real log-ratio majorization surrogates for the unnormalized $\alpha$-divergence `InformationTheory.unnormAlphaDiv` with $\alpha \in [0, 1)$, together with monotone descent sequences, Gibbs-regularized KL-surrogate inequalities, and mean-field coordinate decoupling.

**Main declarations**

- `InformationTheory.erealIntegral`, `erealIntegral_def`, `erealIntegral_congr_ae`, `erealIntegral_ne_bot`, `erealIntegral_eq_coe_integral`, `erealIntegral_zero`, `erealIntegral_const_mul`, `erealIntegral_neg`, `erealIntegral_mono_ae`, `erealIntegral_add`, `erealIntegral_add_of_pos_lt_top`, `erealIntegral_add_of_integrable_left`, `erealIntegral_finset_sum`, `integrable_of_erealIntegral_le_coe`, `erealIntegral_eq_coe_of_le_zero`: extended-real Lebesgue integral avoiding Bochner totalization when the positive or negative part is infinite.
- `InformationTheory.alphaLogSurrogateIntegrand`, `alphaLogSurrogateIntegrand_def`, `alphaLogSurrogateIntegrand_apply`, `alphaLogSurrogate`, `alphaLogSurrogate_def`, `measurable_alphaLogSurrogateIntegrand`, `lintegral_neg_alphaLogSurrogateIntegrand_lt_top`, `unnormAlphaDiv_le_alphaLogSurrogate_add`, `unnormAlphaDiv_eq_alphaLogSurrogate_add_zero`, `unnormAlphaDiv_eq_alphaLogSurrogate_add_iff_of_Ioo`, `unnormAlphaDiv_le_integral_logRatio_add`: log-ratio majorization surrogate for `unnormAlphaDiv` with equality characterization for $\alpha = 0$ and $\alpha \in (0, 1)$.
- `InformationTheory.unnormAlphaDiv_antitone_of_surrogate_nonpos`, `integral_density_mul_log_ratio_nonpos`, `integral_density_mul_log_ratio_nonpos_of_integrable`, `alphaLogSurrogate_nonpos_of_reg_logRatio_nonneg`, `alphaLogSurrogate_nonpos_of_reg_logRatio_integral_nonneg`, `isMaxOn_product_logRatio_iff`: monotone descent sequences, Gibbs-regularized log-ratio surrogates, and mean-field coordinate decoupling.
- `InformationTheory.exists_bool_alphaSurrogate_strict_descent`: explicit two-point witness.

**Sources**: [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Amari 2009](https://doi.org/10.1109/tit.2009.2030485), *$\alpha$-Divergence Is Unique, Belonging to Both $f$-Divergence and Bregman Divergence Classes*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*


### $\alpha$-Geometric and $\alpha$-Mixture Tilt Ratios and Normalized Tilt Measures

`PaperLib.InformationTheory.Divergence.AlphaTiltRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/AlphaTiltRatio.lean) · 38 public theorems · 5 definitions · 633 lines

Flags: 2 formalization caveats

Pointwise and integral bounds, strict positivity, integrability, $L^1$-normalization, and tilted probability measures for $\alpha$-geometric tilts $q^\alpha p^{1-\alpha}$ and $\alpha$-mixture tilts $k_0 (m / p)^{\alpha - 1}$ with respect to a reference measure $\nu$ on a measurable space `Y`.

**Main declarations**

- `InformationTheory.alphaGeoTilt`, `InformationTheory.alphaGeoTilt_def`, `InformationTheory.alphaGeoTilt_apply`, `InformationTheory.alphaGeoTilt_zero`, `InformationTheory.alphaGeoTilt_nonneg`, `InformationTheory.measurable_alphaGeoTilt`, `InformationTheory.aemeasurable_alphaGeoTilt`, `InformationTheory.alphaGeoTilt_le_linear_comb`, `InformationTheory.integrable_alphaGeoTilt`, `InformationTheory.integral_alphaGeoTilt_le_rpow`, `InformationTheory.integral_alphaGeoTilt_pos`: definition, measurability, pointwise Young bound, integrability, Hölder-type integral bound, and strict positivity for $\alpha$-geometric tilts.
- `InformationTheory.normAlphaGeoTilt`, `InformationTheory.normAlphaGeoTilt_def`, `InformationTheory.normAlphaGeoTilt_apply`, `InformationTheory.normAlphaGeoTilt_nonneg`, `InformationTheory.measurable_normAlphaGeoTilt`, `InformationTheory.integrable_normAlphaGeoTilt`, `InformationTheory.integral_normAlphaGeoTilt_eq_one`: normalized $\alpha$-geometric tilt density.
- `InformationTheory.alphaMixtureTilt`, `InformationTheory.alphaMixtureTilt_def`, `InformationTheory.alphaMixtureTilt_apply`, `InformationTheory.alphaMixtureTilt_eq_mul_div_rpow`, `InformationTheory.alphaMixtureTilt_nonneg`, `InformationTheory.alphaMixtureTilt_le_inv_mul_alphaGeoTilt`, `InformationTheory.measurable_alphaMixtureTilt`, `InformationTheory.aemeasurable_alphaMixtureTilt`, `InformationTheory.integrable_alphaMixtureTilt`, `InformationTheory.integral_alphaMixtureTilt_le`, `InformationTheory.integral_alphaMixtureTilt_pos`: definition, power-inversion identity, domination by geometric tilts, integrability, integral bound, and strict positivity for $\alpha$-mixture tilts.
- `InformationTheory.normAlphaMixtureTilt`, `InformationTheory.normAlphaMixtureTilt_def`, `InformationTheory.normAlphaMixtureTilt_apply`, `InformationTheory.normAlphaMixtureTilt_nonneg`, `InformationTheory.measurable_normAlphaMixtureTilt`, `InformationTheory.integrable_normAlphaMixtureTilt`, `InformationTheory.integral_normAlphaMixtureTilt_eq_one`: normalized $\alpha$-mixture tilt density.
- `InformationTheory.alphaTiltMeasure`, `InformationTheory.alphaTiltMeasure_def`, `InformationTheory.alphaTiltMeasure_apply`, `InformationTheory.isProbabilityMeasure_alphaTiltMeasure`, `InformationTheory.alphaTiltMeasure_geo_isProbabilityMeasure`, `InformationTheory.alphaTiltMeasure_mixture_isProbabilityMeasure`: tilted probability measures.
- `InformationTheory.exists_bool_alphaTilt_witness`: explicit Bernoulli witness on `Bool`.

**Sources**: [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Amari 2009](https://doi.org/10.1109/tit.2009.2030485), *$\alpha$-Divergence Is Unique, Belonging to Both $f$-Divergence and Bregman Divergence Classes*; [van Erven & Harremoës 2014](https://doi.org/10.1109/tit.2014.2320500), *Rényi Divergence and Kullback-Leibler Divergence*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*


### Unnormalized Alpha-Divergence and Variational Equivalence

`PaperLib.InformationTheory.Divergence.AlphaVariational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/AlphaVariational.lean) · 51 public theorems · 6 definitions · 1,476 lines

Flags: 1 formalization caveat

This module develops the scalar $\alpha$-divergence generator `InformationTheory.alphaDivGen`, its extended-real perspective extension `InformationTheory.alphaDivPersp`, the unnormalized $\alpha$-divergence `InformationTheory.unnormAlphaDiv` for nonnegative measurable densities $(q, p)$ on $(Y, \nu)$, and the Amari–Rényi divergence `InformationTheory.amariRenyiDiv` across all real orders $\alpha \in \mathbb{R}$.

**Main declarations**

- `InformationTheory.alphaDivGen`, `InformationTheory.strictConvexOn_alphaDivGen`, `InformationTheory.sub_one_div_le_alphaDivGen`, `InformationTheory.alphaDivGen_le_log_div_sub_one`: scalar Csiszár generator and bounds.
- `InformationTheory.alphaDivPersp`, `InformationTheory.alphaDivPerspReal`, `InformationTheory.measurable_alphaDivPersp`, `InformationTheory.sub_div_le_alphaDivPersp`: lower semicontinuous perspective $(q, p) \mapsto p f_\alpha(q/p)$ in $[-\infty, +\infty]$.
- `InformationTheory.unnormAlphaDiv`, `InformationTheory.unnormAlphaDivReal`, `InformationTheory.unnormAlphaDiv_ne_bot`, `InformationTheory.unnormAlphaDiv_lt_top_of_Ioo`, `InformationTheory.unnormAlphaDiv_nonneg`: unnormalized $\alpha$-divergence and properties.
- `InformationTheory.unnormAlphaDiv_zero_normalized`, `InformationTheory.unnormAlphaDiv_one_normalized`, `InformationTheory.unnormAlphaDiv_normalized_of_ne`, `InformationTheory.unnormAlphaDiv_normalized`, `InformationTheory.unnormAlphaDiv_normalized_le_iff`: affine normalization equivalence.
- `InformationTheory.unnormAlphaDiv_zero_eq_klDiv`, `InformationTheory.unnormAlphaDiv_one_eq_klDiv`, `InformationTheory.unnormAlphaDiv_eq_deltaDiv`, `InformationTheory.unnormAlphaDiv_eq_fDiv`: exact bridges to `klDiv`, `deltaDiv`, and `fDiv`.
- `InformationTheory.amariRenyiDiv`, `InformationTheory.amariRenyiDiv_nonneg`, `InformationTheory.amariRenyiDiv_eq_zero_iff`: full-order Amari–Rényi divergence.
- `InformationTheory.exists_bool_unnormAlphaDiv_witness`: finite and $\infty$-boundary witnesses.

**Sources**: [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Amari 2009](https://doi.org/10.1109/tit.2009.2030485), *$\alpha$-Divergence Is Unique, Belonging to Both $f$-Divergence and Bregman Divergence Classes*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [van Erven & Harremoës 2014](https://doi.org/10.1109/tit.2014.2320500), *Rényi Divergence and Kullback-Leibler Divergence*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*


### Augmented Kullback–Leibler Divergences and Total-Variation Distances

`PaperLib.InformationTheory.Divergence.AugmentedDivergence.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/AugmentedDivergence/Defs.lean) · 39 public theorems · 10 definitions · 638 lines

This module introduces the foundational definitions and basic data-processing inequalities for dimension-augmented Kullback–Leibler divergences and normalized total-variation distances between Borel probability measures on Euclidean spaces `EuclideanSpace ℝ (Fin d)` and `EuclideanSpace ℝ (Fin n)`:

1. **Row-orthonormal Stiefel matrices and affine projections**: `PaperLib.InformationTheory.stiefelRowSet` ($\{V \in \mathbb{R}^{d \times n} \mid V V^\top = I_d\}$), its transpose equivalence with `Matrix.stiefelMatrixSet` and `Matrix.IsOrthonormalCols`, nonemptiness iff $d \le n$, closedness, compactness, and the affine projection map `PaperLib.InformationTheory.affineStiefelProj`.
2. **Stiefel embedding sets and projection sets**: `PaperLib.InformationTheory.stiefelEmbeddings`, `PaperLib.InformationTheory.stiefelDensityEmbeddings`, and `PaperLib.InformationTheory.stiefelProjections`, together with membership characterizations, inclusion, and nonemptiness of `stiefelProjections Q d` whenever $d \le n$ and `Q` is a probability measure.
3. **Augmented KL divergences and augmented TV distances**: the projection-based (`augKLLower`, `augTVLower`) and density-embedding-based (`augKLUpper`, `augTVUpper`) divergences, elementary infimum/data-processing inequalities `augKLLower_le_augKLUpper` and `augTVLower_le_augTVUpper`, $[0, 1]$-bounds for the total-variation distances, and concrete Gaussian witnesses on $d = 1, n = 2$.

**Main definitions**

- `PaperLib.InformationTheory.stiefelRowSet`: row-orthonormal $d \times n$ real Stiefel matrices $\{V \mid V V^\top = I_d\}$.
- `PaperLib.InformationTheory.affineStiefelProj`: affine projection $x \mapsto V x + b$ from `EuclideanSpace ℝ (Fin n)` to `EuclideanSpace ℝ (Fin d)`.
- `PaperLib.InformationTheory.stiefelEmbeddings`, `PaperLib.InformationTheory.stiefelDensityEmbeddings`: probability measures (and Lebesgue-absolutely-continuous measures) pushing forward to `P` along an affine Stiefel projection.
- `PaperLib.InformationTheory.stiefelProjections`: pushforwards of `Q` along affine Stiefel projections.
- `PaperLib.InformationTheory.augKLLower`, `PaperLib.InformationTheory.augKLUpper`: lower (projection-based) and upper (density-embedding-based) augmented KL divergences.
- `PaperLib.InformationTheory.augTVLower`, `PaperLib.InformationTheory.augTVUpper`: lower (projection-based) and upper (density-embedding-based) augmented normalized total-variation distances.

**Main results**

- Stiefel matrix properties: `PaperLib.InformationTheory.stiefelRowSet_def`, `PaperLib.InformationTheory.mem_stiefelRowSet_iff`, `PaperLib.InformationTheory.mem_stiefelRowSet_iff_transpose_mem_stiefelMatrixSet`, `PaperLib.InformationTheory.mem_stiefelRowSet_iff_isOrthonormalCols_transpose`, `PaperLib.InformationTheory.stiefelRowSet_nonempty_iff`, `PaperLib.InformationTheory.isClosed_stiefelRowSet`, `PaperLib.InformationTheory.isCompact_stiefelRowSet`.
- Affine projection regularity: `PaperLib.InformationTheory.affineStiefelProj_def`, `PaperLib.InformationTheory.affineStiefelProj_apply`, `PaperLib.InformationTheory.continuous_affineStiefelProj`, `PaperLib.InformationTheory.measurable_affineStiefelProj`.
- Embedding and projection sets: `PaperLib.InformationTheory.stiefelEmbeddings_def`, `PaperLib.InformationTheory.mem_stiefelEmbeddings_iff`, `PaperLib.InformationTheory.stiefelDensityEmbeddings_def`, `PaperLib.InformationTheory.mem_stiefelDensityEmbeddings_iff`, `PaperLib.InformationTheory.stiefelProjections_def`, `PaperLib.InformationTheory.mem_stiefelProjections_iff`, `PaperLib.InformationTheory.stiefelDensityEmbeddings_subset_stiefelEmbeddings`, `PaperLib.InformationTheory.map_affineStiefelProj_mem_stiefelProjections`, `PaperLib.InformationTheory.stiefelProjections_nonempty_of_le`.
- Augmented divergence inequalities and bounds: `PaperLib.InformationTheory.augKLLower_def`, `PaperLib.InformationTheory.augKLUpper_def`, `PaperLib.InformationTheory.augTVLower_def`, `PaperLib.InformationTheory.augTVUpper_def`, `PaperLib.InformationTheory.augKLLower_le_klDiv_of_mem`, `PaperLib.InformationTheory.augKLUpper_le_klDiv_of_mem`, `PaperLib.InformationTheory.augTVLower_le_probTvDist_of_mem`, `PaperLib.InformationTheory.augTVUpper_le_probTvDist_of_mem`, `PaperLib.InformationTheory.augKLLower_le_augKLUpper`, `PaperLib.InformationTheory.augTVLower_le_augTVUpper`, `PaperLib.InformationTheory.augTVLower_nonneg`, `PaperLib.InformationTheory.augTVLower_le_one`, `PaperLib.InformationTheory.augTVUpper_nonneg`, `PaperLib.InformationTheory.augTVUpper_le_one`.
- Gaussian witnesses ($d = 1, n = 2$): `PaperLib.InformationTheory.augKLLower_stdGaussian_fin_one_two`, `PaperLib.InformationTheory.augKLUpper_stdGaussian_fin_one_two`, `PaperLib.InformationTheory.augTVLower_stdGaussian_fin_one_two`, `PaperLib.InformationTheory.augTVUpper_stdGaussian_fin_one_two`, `PaperLib.InformationTheory.augTVLower_shifted_scaled_stdGaussian_pos`.

**Literature-linked results**

- *theorem, close match* — Proves nonemptiness iff d ≤ n and compactness of stiefelRowSet, the data-processing inequalities augKLLower ≤ augKLUpper and augTVLower ≤ augTVUpper, unit upper bound on TV, and Gaussian witnesses. (6 declarations; Cover & Thomas 2006)

**Sources**: [Paty & Cuturi 2019](https://doi.org/10.48550/arxiv.1901.08949), *Subspace Robust Wasserstein Distances*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*


### Duality and Attainment for Augmented Divergences

`PaperLib.InformationTheory.Divergence.AugmentedDivergence.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/AugmentedDivergence/Duality.lean) · 11 public theorems · 1 definitions · 896 lines

This module establishes the nonemptiness, strong duality, topological continuity/semicontinuity, and minimizer attainment theorems for dimension-augmented Kullback–Leibler divergences and normalized total-variation distances between Borel probability measures on Euclidean spaces:

1. **Orthogonal extension and nonemptiness of `stiefelDensityEmbeddings`**: Every row-orthonormal matrix `V ∈ stiefelRowSet d n` (`d ≤ n`) and shift `b : EuclideanSpace ℝ (Fin d)` extend to a volume-preserving affine measurable equivalence `T : EuclideanSpace ℝ (Fin n) ≃ᵐ EuclideanSpace ℝ (Fin d) × EuclideanSpace ℝ (Fin (n - d))` whose first coordinate equals `affineStiefelProj V b`. Lifting `P.prod (stdGaussian _)` along `T.symm` yields `stiefelDensityEmbeddings_nonempty_of_ac` whenever `P ≪ volume`.
2. **Weak semicontinuity and projection continuity**: `lowerSemicontinuous_probTvDist_probabilityMeasure` on pseudo-metrizable Borel spaces, operator contraction `norm_toEuclideanLin_le_of_mem_stiefelRowSet`, and weak continuity `continuous_probabilityMeasure_map_affineStiefelProj`.
3. **Attainment of minimizers and augmented divergence duality**: Existence of minimizing projections and density embeddings attaining `augKLLower`, `augKLUpper`, `augTVLower`, and `augTVUpper` whenever `d ≤ n`, together with strong duality `augKLUpper_eq_augKLLower` (when `Q ≪ volume`) and `augTVUpper_eq_augTVLower` (when `P ≪ volume` and `Q ≪ volume`).

**Main results**

- `PaperLib.InformationTheory.exists_measurePreserving_measurableEquiv_fst_eq_affineStiefelProj`, `PaperLib.InformationTheory.stiefelDensityEmbeddings_nonempty_of_ac`.
- `PaperLib.InformationTheory.lowerSemicontinuous_probTvDist_probabilityMeasure`, `PaperLib.InformationTheory.norm_toEuclideanLin_le_of_mem_stiefelRowSet`, `PaperLib.InformationTheory.continuous_probabilityMeasure_map_affineStiefelProj`.
- `PaperLib.InformationTheory.exists_mem_stiefelProjections_klDiv_eq_augKLLower`, `PaperLib.InformationTheory.exists_mem_stiefelProjections_probTvDist_eq_augTVLower`.
- `PaperLib.InformationTheory.augKLUpper_eq_augKLLower`, `PaperLib.InformationTheory.exists_mem_stiefelDensityEmbeddings_klDiv_eq_augKLUpper`, `PaperLib.InformationTheory.augTVUpper_eq_augTVLower`, `PaperLib.InformationTheory.exists_mem_stiefelDensityEmbeddings_probTvDist_eq_augTVUpper`.

**Literature-linked results**

- *theorem, close match* — Extends every affine Stiefel projection to a volume-preserving measurable equivalence, establishes weak lower semicontinuity and projection continuity, proves attainment of minimizing Stiefel projections and density embeddings, and proves exact strong duality between projection and embedding augmented KL and TV divergences. (10 declarations; Kallenberg 2021)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Paty & Cuturi 2019](https://doi.org/10.48550/arxiv.1901.08949), *Subspace Robust Wasserstein Distances*


### Standard Scalar Bregman Generators and Block-Mass Profiles

`PaperLib.InformationTheory.Divergence.Bregman.Generators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Bregman/Generators.lean) · 42 public theorems · 1 definitions · 604 lines

This module instantiates the general scalar Bregman divergence framework of `PaperLib.InformationTheory.Divergence.Bregman.Scalar` on the standard families of strictly convex generators on $[0, \infty)$:

1. **Relative entropy (Kullback–Leibler) generator**: `PaperLib.InformationTheory.klGen` ($\phi(u) = u \log u - u + 1$) and unnormalized $u \mapsto u \log u$, strict admissibility, infinite right derivative at $0$, exact scalar Bregman divergence $B_{\mathrm{KL}}(u, v) = u \log(u / v) - u + v$ ($v > 0$), block-mass profile $h(a) = -a \log a$, and concavity on $(0, 1]$.
2. **Quadratic generators**: $u \mapsto (u - 1)^2$ and $u \mapsto u^2$, strict admissibility, finite right derivative at $0$, exact divergence $B(u, v) = (u - v)^2$ on $[0, \infty)^2$, and affine block-mass profile $h(a) = 1 - a$.
3. **Power generators $u \mapsto u^p$ ($p > 1$)**: strict admissibility, finite right derivative $0$ at $0$, exact divergence, block-mass profile $h(a) = a^{2 - p} - a$, concavity on $(0, 1]$ for $1 < p < 2$, and strict convexity on $(0, 1]$ for $p > 2$.
4. **Negative fractional power generators $u \mapsto -u^p$ ($0 < p < 1$)**: strict admissibility, infinite right derivative at $0$, block-mass profile $h(a) = a - a^{2 - p}$, and concavity on $(0, 1]$.
5. **Hellinger / square-root generator $u \mapsto (\sqrt{u} - 1)^2$**: strict admissibility, infinite right derivative at $0$, block-mass profile $h(a) = 2(a - a^{3/2})$, and concavity on $(0, 1]$.
6. **Fourth-power generator $u \mapsto (u - 1)^4$**: strict admissibility and finite right derivative at $0$.

**Main declarations**

- `PaperLib.InformationTheory.klGen`, `PaperLib.InformationTheory.klGen_def`, `PaperLib.InformationTheory.isStrictBregmanGenerator_klGen`, `PaperLib.InformationTheory.isStrictBregmanGenerator_mul_log`, `PaperLib.InformationTheory.not_differentiableWithinAt_zero_klGen`, `PaperLib.InformationTheory.not_differentiableWithinAt_zero_mul_log`, `PaperLib.InformationTheory.scalarBregmanDiv_klGen_of_pos`, `PaperLib.InformationTheory.scalarBregmanDiv_klGen_zero_right`.
- `PaperLib.InformationTheory.isStrictBregmanGenerator_sub_one_sq`, `PaperLib.InformationTheory.differentiableWithinAt_zero_sq`, `PaperLib.InformationTheory.differentiableWithinAt_zero_sub_one_sq`, `PaperLib.InformationTheory.scalarBregmanDiv_sq`, `PaperLib.InformationTheory.scalarBregmanDiv_sub_one_sq`.
- `PaperLib.InformationTheory.isStrictBregmanGenerator_rpow`, `PaperLib.InformationTheory.differentiableWithinAt_zero_rpow`, `PaperLib.InformationTheory.derivWithin_zero_rpow`.
- `PaperLib.InformationTheory.isStrictBregmanGenerator_neg_rpow`, `PaperLib.InformationTheory.not_differentiableWithinAt_zero_neg_rpow`.
- `PaperLib.InformationTheory.isStrictBregmanGenerator_sqrt_sub_one_sq`, `PaperLib.InformationTheory.not_differentiableWithinAt_zero_sqrt_sub_one_sq`.
- `PaperLib.InformationTheory.isStrictBregmanGenerator_sub_one_pow_four`.
- `PaperLib.InformationTheory.bregmanMassProfile_mul_log`, `PaperLib.InformationTheory.bregmanMassProfile_klGen`, `PaperLib.InformationTheory.bregmanMassProfile_sq`, `PaperLib.InformationTheory.bregmanMassProfile_sub_one_sq`, `PaperLib.InformationTheory.bregmanMassProfile_rpow`, `PaperLib.InformationTheory.bregmanMassProfile_neg_rpow`, `PaperLib.InformationTheory.bregmanMassProfile_sqrt_sub_one_sq`, `PaperLib.InformationTheory.concaveOn_bregmanMassProfile_mul_log`, `PaperLib.InformationTheory.concaveOn_bregmanMassProfile_klGen`, `PaperLib.InformationTheory.concaveOn_bregmanMassProfile_rpow`, `PaperLib.InformationTheory.strictConvexOn_bregmanMassProfile_rpow`, `PaperLib.InformationTheory.concaveOn_bregmanMassProfile_neg_rpow`, `PaperLib.InformationTheory.concaveOn_bregmanMassProfile_sqrt_sub_one_sq`.

**Literature-linked results**

- *theorem, exact match* — Proves strict Bregman admissibility and infinite right slope at 0 for u log u and klGen, establishes their equality as Bregman divergences, and classifies concavity/strict convexity of block-mass profiles across KL, power, and Hellinger generators. (8 declarations; Amari & Nagaoka 2007)

**Sources**: [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*; [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*


### Scalar Bregman Divergences on the Nonnegative Half-Line

`PaperLib.InformationTheory.Divergence.Bregman.Scalar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Bregman/Scalar.lean) · 55 public theorems · 5 definitions · 749 lines

This module develops the scalar theory of Bregman divergences generated by convex functions $\phi : [0, \infty) \to \mathbb{R}$ that are continuous on $[0, \infty)$ and continuously differentiable on $(0, \infty)$, with explicit boundary conventions at $v = 0$ covering both finite right derivatives $\phi'_+(0) \in \mathbb{R}$ and infinite right derivatives $\phi'_+(0) = -\infty$.

**Main declarations**

- `PaperLib.InformationTheory.IsBregmanGenerator`, `PaperLib.InformationTheory.isBregmanGenerator_def`, `PaperLib.InformationTheory.isBregmanGenerator_iff`, `PaperLib.InformationTheory.IsStrictBregmanGenerator`, `PaperLib.InformationTheory.isStrictBregmanGenerator_def`, `PaperLib.InformationTheory.isStrictBregmanGenerator_iff`, `PaperLib.InformationTheory.IsStrictBregmanGenerator.isBregmanGenerator`.
- `PaperLib.InformationTheory.monotoneOn_secant_zero`, `PaperLib.InformationTheory.not_differentiableWithinAt_zero_iff_tendsto_secant_atBot`.
- `PaperLib.InformationTheory.scalarBregmanDivReal`, `PaperLib.InformationTheory.scalarBregmanDivReal_def`, `PaperLib.InformationTheory.scalarBregmanDiv`, `PaperLib.InformationTheory.scalarBregmanDiv_def`, `PaperLib.InformationTheory.scalarBregmanDivReal_nonneg`, `PaperLib.InformationTheory.scalarBregmanDivReal_pos_of_ne`, `PaperLib.InformationTheory.scalarBregmanDiv_eq_zero_iff`.
- `PaperLib.InformationTheory.scalarBregmanDivReal_add_affine`, `PaperLib.InformationTheory.scalarBregmanDiv_add_affine`, `PaperLib.InformationTheory.scalarBregmanDivReal_three_point`, `PaperLib.InformationTheory.scalarBregmanDivReal_three_point_zero`, `PaperLib.InformationTheory.convexOn_scalarBregmanDivReal`, `PaperLib.InformationTheory.strictConvexOn_scalarBregmanDivReal`.
- `PaperLib.InformationTheory.bregmanMassProfile`, `PaperLib.InformationTheory.bregmanMassProfile_def`, `PaperLib.InformationTheory.bregmanMassProfile_add_affine`.

**Literature-linked results**

- *theorem, exact match* — Proves (strict) monotonicity of the derivative on (0, ∞), additive cone closure of generators, (strict) convexity of scalarBregmanDivReal in its first argument, and affine invariance of mass profiles. (6 declarations; Boyd & Vandenberghe 2004)

**Sources**: [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Proper Scoring Rules, Savage Representation, and Information Gain

`PaperLib.InformationTheory.Divergence.Bregman.ScoringRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Bregman/ScoringRule.lean) · 120 public theorems · 19 definitions · 1,489 lines

Convex-analytic foundations of proper scoring rules on finite state spaces $\Omega$ in `EuclideanSpace ℝ Ω`, built on `Convex.probSimplex`, `Convex.probSimplexInt`, `Convex.simplexBarycenter`, `Convex.simplexTangent`, `Convex.simplexHyperplane`, and `Convex.negEntropy`:

1. Simplex extension geometry (`PaperLib.Convex.single_mem_probSimplex`, `PaperLib.Convex.coe_affineSpan_probSimplex`, `PaperLib.Convex.intrinsicInterior_probSimplex`, norm/coordinate bounds, `PaperLib.InformationTheory.binaryVec`).
2. Proper scoring rules (`PaperLib.InformationTheory.IsProperScoringRuleOn`, `PaperLib.InformationTheory.IsStrictlyProperScoringRuleOn`, `PaperLib.InformationTheory.IsProperScoringRule`, `PaperLib.InformationTheory.IsStrictlyProperScoringRule`, `PaperLib.InformationTheory.expectedScore`, `PaperLib.InformationTheory.savageScore`), Savage forward/converse theorems, subgradients on `Convex.probSimplexInt`, and `Fin 2` forms.
3. Standard potentials/rules (`PaperLib.InformationTheory.quadScoringGen`, `PaperLib.InformationTheory.sphericalScoringGen`, `PaperLib.InformationTheory.logScoringGen`, `PaperLib.InformationTheory.quadScoringRule`, `PaperLib.InformationTheory.sphericalScoringRule`, `PaperLib.InformationTheory.logScoringRule`), bounds in $[0, 1]$, strict convexity, and smoothness.
4. Information gain (`PaperLib.InformationTheory.jensenGap`), unconditional nonnegativity for convex potentials via minimal-face supporting hyperplanes, affine/scaling invariance, and `Fin 2` proper (`PaperLib.InformationTheory.brierScoringRule`) and non-proper (`PaperLib.InformationTheory.linearProbScore`) witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`coe_affineSpan_probSimplex`, `vectorSpan_probSimplex`, `coe_affineSpan_probSimplexInt`, `intrinsicInterior_probSimplex`, `binaryVec`, `IsProperScoringRuleOn`, `IsStrictlyProperScoringRuleOn`, `IsProperScoringRule`, `IsStrictlyProperScoringRule`, `expectedScore`, `IsProperScoringRuleOn.convexOn_expectedScore`, `IsStrictlyProperScoringRuleOn.strictConvexOn_expectedScore`, `IsProperScoringRuleOn.subgradient`, `IsStrictlyProperScoringRuleOn.strictSubgradient`, `IsProperScoringRuleOn.savage_representation`, `IsStrictlyProperScoringRuleOn.strict_savage_representation`, `savageScore`, `isProperScoringRuleOn_savageScore_inter`, `isProperScoringRuleOn_savageScore`, `isStrictlyProperScoringRuleOn_savageScore_inter`, `isStrictlyProperScoringRuleOn_savageScore`, `exists_subgradient_probSimplex_of_convexOn`, `exists_subgradient_probSimplex_of_strictConvexOn`, `exists_isProperScoringRuleOn_probSimplexInt_of_convexOn`, `exists_isStrictlyProperScoringRuleOn_probSimplexInt_of_strictConvexOn`, `IsProperScoringRuleOn.finTwo_subderiv`, `IsProperScoringRuleOn.finTwo_eq_deriv`, `isProperScoringRuleOn_finTwo_of_subderiv`, `quadScoringGen`, `sphericalScoringGen`, `logScoringGen`, `quadScoringGen_mem_Icc`, `strictConvexOn_quadScoringGen_univ`, `strictConvexOn_quadScoringGen`, `convexOn_quadScoringGen`, `contDiffOn_quadScoringGen`, `sphericalScoringGen_mem_Icc`, `convexOn_sphericalScoringGen_univ`, `convexOn_sphericalScoringGen`, `contDiffOn_sphericalScoringGen` …

**Literature-linked results**

- *theorem, exact match* — Proves (strict) convexity of expected score, Savage's representation theorem for (strictly) proper scoring rules, strict propriety of the Brier/quadratic score, and non-propriety of linear probability scoring. (6 declarations; Savage 1971)

**Sources**: [Savage 1971](https://doi.org/10.1080/01621459.1971.10482346), *Elicitation of Personal Probabilities and Expectations*; [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*; [Predd, Seiringer, Lieb et al. 2009](https://doi.org/10.1109/tit.2009.2027573), *Probabilistic Coherence and Proper Scoring Rules*; [Brier 1950](https://openalex.org/W7097025085), *Verification of Forecasts Expressed in Terms of Probability*


### Grading Functions and Chain Relative Divergence

`PaperLib.InformationTheory.Divergence.ChainRelativeDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/ChainRelativeDivergence.lean) · 47 public theorems · 11 definitions · 500 lines

Flags: 1 formalization caveat

Order-comonotonic grading functions on preordered sets, canonical indexing gradings on $\mathbb{Z}$-indexed and finite chains, intrinsic covering-step relative divergence $\mathcal{D}(F \Vert G)\vert_W$, explicit $\mathbb{Z}$- and finite-chain expansions, and cumulative distribution functions on finite chains. All results use standard Lean axioms.

**Main declarations**

- **Grading functions**: `InformationTheory.IsGradingFunction`, `InformationTheory.isGradingFunction_iff_strictMono`, `InformationTheory.isGradingFunction_iff_strictMono_comp`, `InformationTheory.intIndexingGrading`, `InformationTheory.finIndexingGrading`.
- **Covering-step and chain relative divergence**: `InformationTheory.covStepIncrement`, `InformationTheory.chainRelDiv`, `InformationTheory.SummableChainRelDiv`, `InformationTheory.intChainIncrement`, `InformationTheory.intChainRelDiv`, `InformationTheory.intCovStepEquiv`, `InformationTheory.chainRelDiv_eq_intChainRelDiv`, `InformationTheory.finCovStepEquiv`, `InformationTheory.chainRelDiv_eq_sum_fin`, `InformationTheory.chainRelDiv_eq_two_step`.
- **Finite-chain cumulative distribution functions**: `InformationTheory.finChainCDF`, `InformationTheory.monotone_finChainCDF`, `InformationTheory.isGradingFunction_finChainCDF_iff`.

**Sources**: [Kullback & Leibler 1951](https://doi.org/10.1214/aoms/1177729694), *On Information and Sufficiency*; [Csiszár 1975](https://doi.org/10.1214/aop/1176996454), *I-Divergence Geometry of Probability Distributions and Minimization Problems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Reduction of Chain Relative Divergence to Discrete Shannon Entropy

`PaperLib.InformationTheory.Divergence.ChainShannonEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/ChainShannonEntropy.lean) · 19 public theorems · 1 definitions · 329 lines

Reduction of intrinsic covering-step relative divergence against canonical indexing gradings on $\mathbb{Z}$-indexed and finite chains to discrete Shannon entropy, together with cumulative distribution functions `chainCDF` of probability measures on $\mathbb{Z}$-indexed chains, their endpoint limits, range extrema, and summability equivalence with finite Shannon entropy. All results use standard Lean axioms.

**Main declarations**

- **$\mathbb{Z}$-chain CDFs and limits**: `InformationTheory.chainCDF`, `InformationTheory.monotone_chainCDF`, `InformationTheory.intChainIncrement_chainCDF`, `InformationTheory.isGradingFunction_chainCDF_iff`, `InformationTheory.tendsto_chainCDF_atBot`, `InformationTheory.tendsto_chainCDF_atTop`, `InformationTheory.isGLB_range_chainCDF`, `InformationTheory.isLUB_range_chainCDF`.
- **Reduction to discrete Shannon entropy**: `InformationTheory.chainRelDiv_intIndexingGrading`, `InformationTheory.shannonEntropy_ne_top_iff_summable_singleton`, `InformationTheory.shannonEntropy_ne_top_iff_summable`, `InformationTheory.summableChainRelDiv_chainCDF_intIndexingGrading_iff`, `InformationTheory.summableChainRelDiv_chainCDF_intIndexingGrading`, `InformationTheory.chainRelDiv_chainCDF_intIndexingGrading`, `InformationTheory.chainRelDiv_chainCDF_eq_toReal_shannonEntropy`.
- **Finite-chain extrema and Shannon reduction**: `InformationTheory.isGLB_range_finChainCDF`, `InformationTheory.isLUB_range_finChainCDF`, `InformationTheory.chainRelDiv_finChainCDF_finIndexingGrading`.

**Sources**: [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*; [Kullback & Leibler 1951](https://doi.org/10.1214/aoms/1177729694), *On Information and Sufficiency*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Channel Contraction Coefficients and Confusion Graphs

`PaperLib.InformationTheory.Divergence.Contraction.ChannelContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Contraction/ChannelContraction.lean) · 25 public theorems · 6 definitions · 605 lines

This module develops contraction coefficients for Markov transition kernels and discrete channels across Rényi divergences $D_\alpha$, Csiszár $f$-divergences $D_f$, and total variation distance $\mathrm{TV}$, establishes data-processing upper bounds, defines the channel confusion graph, and proves the disjoint-support no-contraction theorem ($\eta_\alpha(W, \mathcal{P}_X) = 1$ for every $\alpha \in (0, \infty]$ whenever two input symbols have disjoint output supports).

**Main declarations**

- `PaperLib.InformationTheory.renyiContractionCoeffAt`, `PaperLib.InformationTheory.renyiContractionCoeff`, `PaperLib.InformationTheory.fDivContractionCoeff`, `PaperLib.InformationTheory.tvContractionCoeff`: Rényi, $f$-divergence, and total-variation contraction coefficients relative to a family $\mathcal{P}$ of input measures, with `_def` unfolding lemmas.
- `PaperLib.InformationTheory.renyiContractionCoeffAt_le_one`, `PaperLib.InformationTheory.renyiContractionCoeff_le_one`, `PaperLib.InformationTheory.fDivContractionCoeff_le_one`, `PaperLib.InformationTheory.tvContractionCoeff_nonneg`, `PaperLib.InformationTheory.tvContractionCoeff_le_one`, `PaperLib.InformationTheory.tvDist_comp_le_tvContractionCoeff_mul`, `PaperLib.InformationTheory.tvContractionCoeff_mono`, `PaperLib.InformationTheory.tvContractionCoeff_le_dobrushinCoeff`: data-processing upper bounds, monotonicity in the credal family $\mathcal{P}$, and comparison with Dobrushin's ergodic coefficient.
- `PaperLib.InformationTheory.channelInputSupport`, `PaperLib.InformationTheory.confusionGraph`, `PaperLib.InformationTheory.confusionGraph_adj_iff`, `PaperLib.InformationTheory.not_isComplete_confusionGraph_iff_exists_disjoint_support`: input support fibers $\mathcal{X}^{(y)}$, the channel confusion graph on the input alphabet, and equivalence between graph incompleteness and existence of disjoint output supports.
- `PaperLib.InformationTheory.renyiContractionCoeff_eq_one_of_disjoint_support`, `PaperLib.InformationTheory.renyiContractionCoeff_eq_one_of_incomplete_confusionGraph`: the disjoint-support no-contraction theorem across all orders $\alpha \in (0, \infty]$.
- `PaperLib.InformationTheory.symChannel_bool_quarter_tvContractionCoeff_le`, `PaperLib.InformationTheory.exists_bool_channel_confusionGraph_complete_and_tvContraction_lt_one`: strict total-variation contraction witness on `Bool` with a complete confusion graph.

**Sources**: [Cohen, Kemperman & Zbăganu 1998](https://zbmath.org/?q=an:0910.15003), *Comparisons of Stochastic Matrices, with Applications in Information Theory, Statistics, Economics, and Population Sciences*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Raginsky 2016](https://doi.org/10.1109/tit.2016.2549542), *Strong Data Processing Inequalities and Phi-Sobolev Inequalities for Discrete Channels*; [Dobrushin 1956](https://doi.org/10.1137/1101006), *Central Limit Theorem for Nonstationary Markov Chains. I*


### Power-Type $f_\alpha$-Divergences and Rényi–Hellinger Bridges

`PaperLib.InformationTheory.Divergence.Contraction.FAlpha` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Contraction/FAlpha.lean) · 14 public theorems · 2 definitions · 587 lines

This module develops power-type $f_\alpha$-divergences $D_{f_\alpha}(\mu \Vert \nu)$ for order $\alpha > 0$ on general measurable spaces, establishes convexity of the generator $f_\alpha$ on $(0, \infty)$, and proves exact algebraic bridges to `InformationTheory.klDiv`, `InformationTheory.hellingerIntegral`, and `InformationTheory.renyiDiv`, together with the finite-alphabet summation formula for $\alpha > 1$.

**Main declarations**

- `PaperLib.InformationTheory.fAlphaGen`, `PaperLib.InformationTheory.fAlphaGen_def`, `PaperLib.InformationTheory.fAlphaGen_one`, `PaperLib.InformationTheory.convexOn_fAlphaGen`: power generator $f_\alpha(x)$ ($1 - x^\alpha$ for $\alpha < 1$, $x \log x$ for $\alpha = 1$, $x^\alpha - 1$ for $\alpha > 1$), normalization at $1$, and convexity on $(0, \infty)$ for $\alpha > 0$.
- `PaperLib.InformationTheory.fAlphaDiv`, `PaperLib.InformationTheory.fAlphaDiv_def`, `PaperLib.InformationTheory.fAlphaDiv_self`, `PaperLib.InformationTheory.fAlphaDiv_one_eq_klDiv`, `PaperLib.InformationTheory.fAlphaDiv_add_one_eq_hellingerIntegral`, `PaperLib.InformationTheory.fAlphaDiv_eq_hellingerIntegral_sub_one`, `PaperLib.InformationTheory.fAlphaDiv_fintype_of_one_lt_of_ac`, `PaperLib.InformationTheory.fAlphaDiv_fintype_of_one_lt`, `PaperLib.InformationTheory.renyiDiv_ofReal_eq_of_one_lt`, `PaperLib.InformationTheory.fAlphaDiv_add_hellingerIntegral_eq_one_of_lt_one`, `PaperLib.InformationTheory.renyiDiv_ofReal_eq_of_lt_one`, `PaperLib.InformationTheory.fAlphaDiv_eq_exp_sub_one_of_one_lt`: $f_\alpha$-divergence, finite-alphabet summation formula, and exact bridges to `klDiv`, `hellingerIntegral`, and `renyiDiv`.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cohen, Kemperman & Zbăganu 1998](https://zbmath.org/?q=an:0910.15003), *Comparisons of Stochastic Matrices, with Applications in Information Theory, Statistics, Economics, and Population Sciences*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*; [Gilardoni 2010](https://doi.org/10.1109/tit.2010.2068710), *On Pinsker's and Vajda's Type Inequalities for Csiszár's f-Divergences*


### Improved $f_\alpha$-Pinsker Inequalities and Generalized Inverse

`PaperLib.InformationTheory.Divergence.Contraction.FAlphaPinsker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Contraction/FAlphaPinsker.lean) · 40 public theorems · 9 definitions · 1,339 lines

Flags: 2 formalization caveats

This module develops the three-regime joint-range Pinsker lower bound $D_{f_\alpha}(\mu \Vert \nu) \ge g_\alpha(\frac{1}{2}\,\mathrm{TV}(\mu, \nu))$ for power-type $f_\alpha$-divergences of order $\alpha > 1$ on arbitrary measurable spaces, establishes strict monotonicity of $g_\alpha$ and the range jump gap when $\alpha \ne 2$, defines the generalized inverse $g_\alpha^{-1} : [0, \infty] \to [0, 1]$, proves the inversion inequality $\frac{1}{2}\,\mathrm{TV}(\mu, \nu) \le g_\alpha^{-1}(D_{f_\alpha}(\mu \Vert \nu))$, and provides binary attainment and strictness witnesses on `Bool`, all under standard Lean axioms.

**Main declarations**

- `PaperLib.InformationTheory.fAlphaPinskerLowerReal`, `PaperLib.InformationTheory.fAlphaPinskerLower`: real-valued and extended-nonnegative three-regime $f_\alpha$-Pinsker lower bound $g_\alpha(t)$ with `_def`, boundary, regime, monotonicity (`strictMonoOn_fAlphaPinskerLowerReal`, `strictMonoOn_fAlphaPinskerLower`), and non-surjectivity (`not_surjOn_fAlphaPinskerLowerReal_of_ne_two`, `not_surjective_fAlphaPinskerLower_of_ne_two`).
- `PaperLib.InformationTheory.fAlphaPinskerLower_le_fAlphaDiv`, `PaperLib.InformationTheory.fAlphaPinskerLowerReal_le_fAlphaDiv_toReal`: joint-range $f_\alpha$-Pinsker inequality across arbitrary measurable spaces.
- `PaperLib.InformationTheory.fAlphaPinskerThreshOne`, `PaperLib.InformationTheory.fAlphaPinskerThreshTwo`, `PaperLib.InformationTheory.fAlphaPinskerInvReal`, `PaperLib.InformationTheory.fAlphaPinskerInv`, `PaperLib.InformationTheory.le_fAlphaPinskerInvReal_of_fAlphaPinskerLowerReal_le`, `PaperLib.InformationTheory.le_fAlphaPinskerInv_of_fAlphaPinskerLower_le`, `PaperLib.InformationTheory.tvDist_div_two_le_fAlphaPinskerInv`, `PaperLib.InformationTheory.tvDist_div_two_le_fAlphaPinskerInv_of_le`: generalized inverse $g_\alpha^{-1}$ and total-variation inversion bounds.
- `PaperLib.InformationTheory.exists_bool_fAlphaPinsker_attained_two`, `PaperLib.InformationTheory.exists_bool_fAlphaPinsker_attained_of_one_div_le`, `PaperLib.InformationTheory.exists_bool_fAlphaPinsker_subcritical_strict`: Bernoulli and Dirac attainment and strictness witnesses on `Bool`.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Bakry, Gentil & Ledoux 2014](https://doi.org/10.1007/978-3-319-00227-9), *Analysis and Geometry of Markov Diffusion Operators*; [Gilardoni 2010](https://doi.org/10.1109/tit.2010.2068710), *On Pinsker's and Vajda's Type Inequalities for Csiszár's f-Divergences*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


### Centered Hockey-Stick ($E_\gamma$) Divergence

`PaperLib.InformationTheory.Divergence.Contraction.HockeyStick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Contraction/HockeyStick.lean) · 28 public theorems · 3 definitions · 1,137 lines

Flags: 1 formalization caveat

This module defines the centered Hockey-stick divergence $E_\gamma(\mu \Vert \nu)$ for order $\gamma \in \mathbb{R}$ on general measurable spaces, establishes its nonnegativity, self-divergence vanishing, total-variation bridge at $\gamma = 1$, finite-alphabet $\ell^1$ and positive-excess representations, convexity on $[0, 1]$ and $[1, \infty)$, support-interval vanishing and linear upper bounds, integral representations for $C^2$ convex $f$-divergences and power functions, and a Bernoulli non-vacuity witness on `Bool`.

**Main declarations**

- `PaperLib.InformationTheory.hockeyStickDivReal`, `PaperLib.InformationTheory.hockeyStickDivReal_def`, `PaperLib.InformationTheory.hockeyStickDiv`, `PaperLib.InformationTheory.hockeyStickDiv_def`, `PaperLib.InformationTheory.hockeyStickDivReal_of_neg`, `PaperLib.InformationTheory.hockeyStickDivReal_of_nonneg`: centered real-valued and extended-nonnegative Hockey-stick divergences $E_\gamma(\mu \Vert \nu)$.
- `PaperLib.InformationTheory.hockeyStickDivReal_nonneg`, `PaperLib.InformationTheory.toReal_hockeyStickDiv`, `PaperLib.InformationTheory.hockeyStickDivReal_self`, `PaperLib.InformationTheory.hockeyStickDiv_self`, `PaperLib.InformationTheory.hockeyStickDivReal_one_eq_tvDist_div_two`, `PaperLib.InformationTheory.hockeyStickDiv_one_eq_tvDist_div_two`, `PaperLib.InformationTheory.hockeyStickDivReal_zero`: nonnegativity, self-divergence vanishing, total-variation specialization at $\gamma = 1$, and order-zero vanishing.
- `PaperLib.InformationTheory.hockeyStickDivReal_eq_sum_of_fintype`, `PaperLib.InformationTheory.hockeyStickDivReal_pmf`, `PaperLib.InformationTheory.hockeyStickDivReal_pmf_eq_sum_sub_of_le_one`, `PaperLib.InformationTheory.hockeyStickDivReal_pmf_eq_sum_sub_of_one_le`: finite-alphabet $\ell^1$ summation formulas and positive-excess identities on `PMF X`.
- `PaperLib.InformationTheory.convexOn_hockeyStickDivReal_Icc`, `PaperLib.InformationTheory.convexOn_hockeyStickDivReal_Ici`, `PaperLib.InformationTheory.hockeyStickDivReal_pmf_eq_zero_of_le`, `PaperLib.InformationTheory.hockeyStickDivReal_pmf_eq_zero_of_nonneg_le`, `PaperLib.InformationTheory.hockeyStickDivReal_pmf_eq_zero_of_ge`, `PaperLib.InformationTheory.hockeyStickDivReal_pmf_eq_zero_of_ge_le`, `PaperLib.InformationTheory.hockeyStickDivReal_pmf_le_left`, `PaperLib.InformationTheory.hockeyStickDivReal_pmf_le_right`: convexity on $[0, 1]$ and $[1, \infty)$, likelihood-ratio support-interval vanishing, and linear total-variation upper bounds.
- `PaperLib.InformationTheory.fDiv_toReal_eq_intervalIntegral_hockeyStickDiv`, `PaperLib.InformationTheory.sum_rpow_sub_one_eq_intervalIntegral`: integral representations for $C^2$ convex $f$-divergences and power divergences on finite alphabets.
- `PaperLib.InformationTheory.exists_bool_hockeyStickDivReal_pos`: non-vacuity witness on `Bool`.

**Sources**: [Cohen, Kemperman & Zbăganu 1998](https://zbmath.org/?q=an:0910.15003), *Comparisons of Stochastic Matrices, with Applications in Information Theory, Statistics, Economics, and Population Sciences*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*; [Raginsky 2016](https://doi.org/10.1109/tit.2016.2549542), *Strong Data Processing Inequalities and Phi-Sobolev Inequalities for Discrete Channels*


### Reverse Pinsker Inequalities for $f_\alpha$-Divergences

`PaperLib.InformationTheory.Divergence.Contraction.ReversePinsker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Contraction/ReversePinsker.lean) · 35 public theorems · 6 definitions · 866 lines

This module establishes Binette's exact reverse Pinsker inequality for supercritical power-type $f_\alpha$-divergences ($\alpha > 1$) on finite alphabets under two-sided likelihood-ratio bounds $v Q(x) \le P(x) \le u Q(x)$, together with credal-family bounds, the Sason--Verd\'u one-sided specialization ($v = 0$), the corresponding R\'enyi divergence upper bound, asymptotic recovery of the max-divergence bound $D_\infty(P \Vert Q) \le \log u$ as $\alpha \to \infty$, and exact attainment witnesses on `Bool`, all proved under standard Lean axioms.

**Main declarations**

- `PaperLib.InformationTheory.reversePinskerSlope`, `PaperLib.InformationTheory.reversePinskerSlope_def`, `PaperLib.InformationTheory.reversePinskerConst`, `PaperLib.InformationTheory.reversePinskerConst_def`: the divided-difference slope $\sigma_\alpha(t)$ of $t \mapsto t^\alpha$ at $1$, its monotonicity on $[0, \infty)$, and the reverse-Pinsker constant $R_\alpha(u, v) = \sigma_\alpha(u) - \sigma_\alpha(v)$.
- `PaperLib.InformationTheory.probRatioSet`, `PaperLib.InformationTheory.probRatioMax`, `PaperLib.InformationTheory.probRatioMin`: credal likelihood-ratio extrema $\Gamma_{\max}(\mathcal{P})$ and $\Gamma_{\min}(\mathcal{P})$ for families of finite-alphabet probability mass functions.
- `PaperLib.InformationTheory.fAlphaDiv_toReal_le_tv_mul_reversePinsker`, `PaperLib.InformationTheory.fAlphaDiv_ne_top_of_le_mul`, `PaperLib.InformationTheory.fAlphaDiv_le_tv_mul_reversePinsker`, `PaperLib.InformationTheory.fAlphaDiv_le_tv_mul_reversePinsker_of_mem`, `PaperLib.InformationTheory.fAlphaDiv_le_tv_mul_sasonVerdu`: Binette's reverse Pinsker inequality, its credal-family version, and the Sason--Verd\'u one-sided specialization.
- `PaperLib.InformationTheory.renyiDiv_ofReal_le_reversePinsker`, `PaperLib.InformationTheory.tendsto_reversePinsker_renyiBound_atTop`, `PaperLib.InformationTheory.maxDiv_le_log_of_le_mul`: R\'enyi reverse Pinsker bound and $\alpha \to \infty$ recovery of the max-divergence domination bound.
- `PaperLib.InformationTheory.exists_bool_reversePinsker_attained_two`, `PaperLib.InformationTheory.exists_bool_reversePinsker_sasonVerdu_attained`: exact attainment witnesses on `Bool` with strictly positive total variation.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cohen, Kemperman & Zbăganu 1998](https://zbmath.org/?q=an:0910.15003), *Comparisons of Stochastic Matrices, with Applications in Information Theory, Statistics, Economics, and Population Sciences*; [Binette 2019](https://doi.org/10.1109/tit.2019.2896192), *A Note on Reverse Pinsker Inequalities*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


### Total-Variation Contraction and Local Differential Privacy of Symmetric Channels

`PaperLib.InformationTheory.Divergence.Contraction.SymmetricChannelContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Contraction/SymmetricChannelContraction.lean) · 15 public theorems · 0 definitions · 475 lines

This module computes the exact total-variation contraction rate, Dobrushin ergodic coefficient, and $\varepsilon$-local differential privacy threshold for the $q$-ary symmetric channel `InformationTheory.symChannel` on any finite alphabet $\alpha$ with $q = |\alpha| \ge 2$.

**Main declarations**

- `PaperLib.InformationTheory.measureReal_comp_symChannel_singleton`: exact output singleton probability of pushing forward a probability measure along `symChannel`.
- `PaperLib.InformationTheory.tvDist_comp_symChannel_eq`, `PaperLib.InformationTheory.etvDist_comp_symChannel_eq`, `PaperLib.InformationTheory.tvDist_comp_symChannel_pmf_eq`, `PaperLib.InformationTheory.etvDist_comp_symChannel_pmf_eq`: exact total-variation scaling identity $\mathrm{TV}(W \circ \mu, W \circ \nu) = |1 - p - p/(q-1)| \cdot \mathrm{TV}(\mu, \nu)$ for probability measures and `PMF`s.
- `PaperLib.InformationTheory.tvDist_comp_symChannel_div_tvDist_eq`: uniform ratio attainment by every distinct pair of input probability measures $\mu \ne \nu$.
- `PaperLib.InformationTheory.dobrushinCoeff_symChannel`, `PaperLib.InformationTheory.ennrealDobrushinCoeff_symChannel`: closed-form Dobrushin ergodic coefficient $|1 - p - p/(q-1)|$ in $\mathbb{R}$ and $\mathbb{R}_{\ge 0}^\infty$.
- `PaperLib.InformationTheory.tvContractionCoeff_symChannel_of_exists_ne`, `PaperLib.InformationTheory.tvContractionCoeff_symChannel_univ`: exact total-variation contraction coefficient over any family containing two distinct probability measures and over all input probability measures.
- `PaperLib.InformationTheory.isLocalDPKernel_symChannel_iff`, `PaperLib.InformationTheory.isLocalDPKernel_symChannel`, `PaperLib.InformationTheory.dobrushinCoeff_symChannel_randomizedResponse`, `PaperLib.InformationTheory.tvContractionCoeff_symChannel_univ_randomizedResponse`: exact $\varepsilon$-local differential privacy characterization for `symChannel`, specialization to $q$-ary randomized response $p = (q-1)/(e^\varepsilon + q - 1)$, and its exact contraction rate $(e^\varepsilon - 1)/(e^\varepsilon + q - 1)$.
- `PaperLib.InformationTheory.exists_fin3_symChannel_contraction_and_ldp`: non-vacuity witness on `Fin 3` exhibiting strict total-variation contraction and $\varepsilon$-local differential privacy.

**Sources**: [Cohen, Kemperman & Zbăganu 1998](https://zbmath.org/?q=an:0910.15003), *Comparisons of Stochastic Matrices, with Applications in Information Theory, Statistics, Economics, and Population Sciences*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Dobrushin 1956](https://doi.org/10.1137/1101006), *Central Limit Theorem for Nonstationary Markov Chains. I*; [Raginsky 2016](https://doi.org/10.1109/tit.2016.2549542), *Strong Data Processing Inequalities and Phi-Sobolev Inequalities for Discrete Channels*; [Duchi, Jordan & Wainwright 2013](https://doi.org/10.1109/focs.2013.53), *Local Privacy and Statistical Minimax Rates*


### Cross-Stack Hellinger, KL Divergence, and Entropy Conversion Bridges

`PaperLib.InformationTheory.Divergence.CrossStackInterop.HellingerKLConversions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/CrossStackInterop/HellingerKLConversions.lean) · 30 public theorems · 0 definitions · 577 lines

This module provides exact algebraic and measure-theoretic interoperability identities bridging the multiple Hellinger, Kullback--Leibler, Csiszár $f$-divergence, and entropy formalizations across `Mathlib`, `TauCeti`, and `PaperLib`:

1. **Factor-of-2 Hellinger & Bhattacharyya affinity bridges**: relates unnormalized squared Hellinger distance `InformationTheory.hellingerSq` (range `[0, 2]`), half-normalized real squared Hellinger distance `InformationTheory.sqHellingerDist` (range `[0, 1]`), half-normalized `ℝ≥0∞`-valued `InformationTheory.ehellingerSq` (range `[0, 1]`), and the Bhattacharyya affinity integrals `InformationTheory.hellingerAffinity` and `InformationTheory.ehellingerAffinity`.
2. **Csiszár $f$-divergence specializations**: aligns `InformationTheory.fDiv` at the half-normalized Hellinger generator $t \mapsto (\sqrt{t} - 1)^2 / 2$, the unnormalized Hellinger generator $t \mapsto (\sqrt{t} - 1)^2$, and the total-variation generator $t \mapsto |t - 1| / 2$ with `ehellingerSq`, `sqHellingerDist`, and `etvDist`.
3. **Discrete KL, measure KL, `ProbabilityTheory.relativeEntropy`, and `Measure.entropy` bridges**: relates `InformationTheory.discreteKLDiv` on finite spaces, Mathlib's `InformationTheory.klDiv`, `ProbabilityTheory.relativeEntropy`, `TauCeti`'s `MeasureTheory.Measure.entropy`, and `InformationTheory.pmfShannonEntropyReal`.

**Main results**

- `InformationTheory.DivergenceInterop.hellingerSq_eq_two_mul_ehellingerSq`: `hellingerSq μ ν = 2 * (ehellingerSq μ ν).toReal` for finite measures.
- `InformationTheory.DivergenceInterop.sqHellingerDist_eq_half_hellingerSq`: `sqHellingerDist P Q = (1 / 2) * hellingerSq P Q`.
- `InformationTheory.DivergenceInterop.bhattacharyyaCoeff_eq_one_sub_ehellingerSq`: `hellingerAffinity μ ν = 1 - (ehellingerSq μ ν).toReal` for probability measures.
- `InformationTheory.DivergenceInterop.discreteKLDiv_eq_klDiv`: `ENNReal.ofReal (discreteKLDiv (fun x ↦ μ.real {x}) (fun x ↦ ν.real {x})) = klDiv μ ν` for absolutely continuous probability measures on a finite measurable singleton space.
- `InformationTheory.DivergenceInterop.relativeEntropy_eq_measureEntropy_bridge`: `ProbabilityTheory.relativeEntropy ν f = ν.entropy f` whenever `∫ x, f x ∂ν = 1`.
- `InformationTheory.DivergenceInterop.exists_bool_hellinger_kl_bridge_witness`: non-degenerate witness on `Bool` where all bridged divergences are strictly positive and finite.

**Sources**: [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*; [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Unified Cross-Stack Divergence Inequality Hierarchy and Data Processing

`PaperLib.InformationTheory.Divergence.CrossStackInterop.InequalitySandwich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/CrossStackInterop/InequalitySandwich.lean) · 30 public theorems · 1 definitions · 1,189 lines

This module establishes the unified comparison hierarchy and Markov-kernel data-processing inequalities across all bridged statistical divergences (`tvDist` / `etvDist` / `probTvDist`, `hellingerSq` / `sqHellingerDist` / `ehellingerSq`, `jensenShannonDiv`, `klDiv`, `renyiDiv`, `chiSqDiv`, and `jeffreysDiv`):

1. **Le Cam's two-sided TV--Hellinger sandwich** in both Hellinger conventions: $H_{1/2}^2 \le \mathrm{TV} \le \sqrt{H_{1/2}^2}\,\sqrt{2 - H_{1/2}^2}$ (with $\mathrm{TV} = \mathrm{tvDist}/2$) and $H_2^2 \le \mathrm{tvDist} \le \sqrt{H_2^2}\,\sqrt{4 - H_2^2}$.
2. **Pinsker, Bretagnolle--Huber, and Vajda lower bounds on $D_{\mathrm{KL}}$ via TV**: Pinsker's bound $\mathrm{TV} \le \sqrt{D_{\mathrm{KL}} / 2}$, Bretagnolle--Huber's bound $\mathrm{TV} \le \sqrt{1 - e^{-D_{\mathrm{KL}}}}$, the exact Vajda curve lower bound $L(\mathrm{TV}) \le D_{\mathrm{KL}}$, and Vajda's explicit closed-form bound $\log\frac{2 + V}{2 - V} - \frac{2V}{2 + V} \le D_{\mathrm{KL}}$ for $V = \mathrm{tvDist} < 2$.
3. **Unified Hellinger--Rényi--KL--$\chi^2$ comparison hierarchy**: $2 H_{1/2}^2 \le D_{1/2} \le D_{\mathrm{KL}} \le D_2 = \log(1 + \chi^2) \le \chi^2$ (in both extended and real forms, and in both Hellinger normalizations).
4. **Lin's and Topsøe's Jensen--Shannon bounds** via TV, Hellinger, and Jeffreys divergence: $\frac{1}{2}\mathrm{TV}^2 \le \mathrm{JS} \le (\log 2)\,\mathrm{TV}$, the sharp two-sided Hellinger sandwich $(\log 2)\,H_{1/2}^2 \le \mathrm{JS} \le H_{1/2}^2$, and $\mathrm{JS} \le \frac{1}{4} J$.
5. **Joint data-processing transfer under Markov kernels** across `etvDist`, `tvDist`, `ehellingerSq`, `sqHellingerDist`, `hellingerSq`, `jensenShannonDiv`, `klDiv`, `renyiDiv`, `chiSqDiv`, and `jeffreysDiv`.

**Main results**

- `PaperLib.InformationTheory.DivergenceInterop.leCam_tv_hellinger_sandwich`: Le Cam's two-sided TV--Hellinger sandwich in half-normalized convention.
- `PaperLib.InformationTheory.DivergenceInterop.bretagnolleHuber_tv_le_of_klDiv`: Bretagnolle--Huber bound `tvDist μ ν / 2 ≤ √(1 - exp (-(klDiv μ ν).toReal))`.
- `PaperLib.InformationTheory.DivergenceInterop.vajda_explicit_tv_le_klDiv`: Vajda's closed-form lower bound on `klDiv` in terms of `tvDist`.
- `PaperLib.InformationTheory.DivergenceInterop.klDiv_le_log_one_add_chiSqDiv`: `klDiv μ ν ≤ ENNReal.ofReal (Real.log (1 + (chiSqDiv μ ν).toReal))`.
- `PaperLib.InformationTheory.DivergenceInterop.jensenShannonDiv_le_log_two_mul_tv`: Lin's upper bound `jensenShannonDiv μ ν ≤ ENNReal.ofReal (Real.log 2) * (etvDist μ ν / 2)`.
- `PaperLib.InformationTheory.DivergenceInterop.jensenShannonDiv_hellinger_sandwich`: Topsøe's sharp two-sided sandwich `log 2 * sqHellingerDist ≤ JS ≤ sqHellingerDist`.
- `PaperLib.InformationTheory.DivergenceInterop.markovKernel_dataProcessing_all`: joint Markov-kernel contraction across all bridged divergences.

**Sources**: [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Bretagnolle & Huber 1979](https://doi.org/10.1007/bf00535278), *Estimation des densités: risque minimax*; [Vajda 1970](https://doi.org/10.1109/tit.1970.1054557), *Note on discrimination information and variation*; [Lin 1991](https://doi.org/10.1109/18.61115), *Divergence measures based on the Shannon entropy*; [Topsøe 2000](https://doi.org/10.1109/18.850703), *Some inequalities for information divergence and related measures of discrimination*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*; [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*


### Cross-Stack Rényi Divergence, Rényi Entropy, and Tensorization Bridge

`PaperLib.InformationTheory.Divergence.CrossStackInterop.RenyiEntropyBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/CrossStackInterop/RenyiEntropyBridge.lean) · 30 public theorems · 0 definitions · 650 lines

This module bridges Rényi entropies and Rényi divergences across `PaperLib` and `TauCeti`, proves the exact special-order identifications at $\alpha = 1/2$ and $\alpha = 2$, packages the order limit $\alpha \to 1$ recovering `InformationTheory.klDiv`, and establishes product-measure additivity and tensorization across all bridged divergences:

1. **PMF Rényi entropy $\leftrightarrow$ `TauCeti.renyiEntropy` on counting measure**: relates `InformationTheory.pmfRenyiEntropy` with Sturm's internal-energy Rényi entropy functional `TauCeti.renyiEntropy` on countable measurable singleton spaces, and links both to `InformationTheory.renyiDiv` against the uniform distribution on finite spaces.
2. **Special-order Rényi identities**: proves exact formulas $D_{1/2}(P \Vert Q) = -2\log\bigl(1 - H_{1/2}^2(P, Q)\bigr)$ (expressed in all three Hellinger conventions `ehellingerSq`, `sqHellingerDist`, and `(1 / 2) * hellingerSq`) and $D_2(P \Vert Q) = \log\bigl(1 + \chi^2(P \Vert Q)\bigr)$.
3. **Order limit $\alpha \to 1$**: proves left, right, and two-sided convergence of `renyiDiv α μ ν` to `klDiv μ ν` as $\alpha \to 1$.
4. **Product-measure additivity and tensorization**: proves product additivity for `klDiv` and `renyiDiv`, exact product multiplicativity for `ehellingerAffinity`, `hellingerAffinity`, `1 - ehellingerSq`, `1 - sqHellingerDist`, `1 - (1 / 2) * hellingerSq`, `1 + chiSqDiv`, and `TauCeti.renyiEntropy` on counting measure, together with subadditivity of squared Hellinger distance on product measures.

**Main results**

- `InformationTheory.DivergenceInterop.pmfRenyiEntropy_eq_tauCeti_renyiEntropy`: exact bridge recovering `pmfRenyiEntropy` from `TauCeti.renyiEntropy` on counting measure.
- `InformationTheory.DivergenceInterop.renyiDiv_half_eq_neg_two_log_one_sub_half_hellingerSq`: `renyiDiv (1 / 2) μ ν = ENNReal.ofReal (-2 * Real.log (1 - (1 / 2) * hellingerSq μ ν))`.
- `InformationTheory.DivergenceInterop.renyiDiv_two_eq_log_one_add_chiSqDiv`: `renyiDiv 2 μ ν = ENNReal.ofReal (Real.log (1 + (chiSqDiv μ ν).toReal))`.
- `InformationTheory.DivergenceInterop.tendsto_renyiDiv_ofReal_nhds_one_klDiv`: two-sided limit $\lim_{\alpha \to 1} D_\alpha(\mu \Vert \nu) = D_{\mathrm{KL}}(\mu \Vert \nu)$.
- `InformationTheory.DivergenceInterop.one_add_chiSqDiv_prod`: `1 + chiSqDiv (μ₁.prod μ₂) (ν₁.prod ν₂) = (1 + chiSqDiv μ₁ ν₁) * (1 + chiSqDiv μ₂ ν₂)`.
- `InformationTheory.DivergenceInterop.exists_bool_renyi_entropy_bridge_witness`: non-degenerate witness on `Bool` and `Bool × Bool`.

**Sources**: [Rényi 1961](https://openalex.org/W2122882636), *On Measures of Entropy and Information*; [van Erven & Harremoës 2014](https://doi.org/10.1109/tit.2014.2320500), *Rényi Divergence and Kullback-Leibler Divergence*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*


### Nonnegative-Domain Fenchel Conjugates, Ben-Tal Weak Duality, and Variance Expansions

`PaperLib.InformationTheory.Divergence.FenchelWeakDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/FenchelWeakDuality.lean) · 32 public theorems · 2 definitions · 769 lines

This module develops the nonnegative-domain Legendre–Fenchel conjugate `f^*(s) = sup_{t ≥ 0} (t s - f(t))` of convex $f$-divergence generators on `[0, ∞)`, establishes the Ben-Tal weak duality bound for worst-case expectations over $f$-divergence ambiguity balls, and derives closed-form conjugates and non-asymptotic variance expansions for Kullback–Leibler divergence and squared Hellinger distance.

**Main declarations**

- `InformationTheory.fDivScalarConj`, `InformationTheory.fDivScalarConj_def`, `InformationTheory.fDivScalarConj_apply`, `InformationTheory.fDivScalarConj_ne_bot`, `InformationTheory.fDivScalarConj_le_iff`: nonnegative-domain scalar Fenchel conjugate defined via `TauCeti.fenchelConjugate` on `LinearMap.mul ℝ ℝ`.
- `InformationTheory.sub_le_fDivScalarConj_of_nonneg`, `InformationTheory.mul_sub_le_toReal_fDivScalarConj`: nonnegative-domain Fenchel–Young inequalities in `EReal` and `ℝ`.
- `InformationTheory.absolutelyContinuous_of_fDiv_ne_top`, `InformationTheory.integrable_of_fDiv_ne_top_of_nonneg`, `InformationTheory.integral_eq_toReal_fDiv_of_nonneg`: absolute continuity and Bochner integral representation for finite nonnegative right-continuous $f$-divergences.
- `InformationTheory.integral_le_fenchelDualObj_of_fDiv_ne_top`, `InformationTheory.integral_le_fenchelDualObj_of_fDiv_le`: Ben-Tal weak duality upper bound on `∫ x, h x ∂P` over $f$-divergence balls `{P : D_f(P ‖ Q) ≤ ε}`.
- `InformationTheory.hellingerGen`, `InformationTheory.fDiv_klGen_eq_klDiv`, `InformationTheory.fDiv_hellingerGen_eq_ofReal_hellingerSq`: normalized KL and squared Hellinger generator bridges to `klDiv` and `hellingerSq`.
- `InformationTheory.fDivScalarConj_klGen`, `InformationTheory.exp_sub_one_le_add_sq`, `InformationTheory.fDivScalarConj_hellingerGen_of_lt_one`, `InformationTheory.fDivScalarConj_hellingerGen_of_one_le`, `InformationTheory.div_one_sub_le_add_two_mul_sq`: exact conjugates and quadratic Taylor upper bounds for KL and squared Hellinger generators.
- `InformationTheory.integral_sub_integral_le_two_mul_sqrt_variance_of_klDiv_le`, `InformationTheory.integral_sub_integral_le_three_mul_sqrt_variance_of_klDiv_le`, `InformationTheory.integral_sub_integral_le_two_mul_sqrt_two_mul_sqrt_variance_of_hellingerSq_le`, `InformationTheory.integral_sub_integral_le_two_add_sqrt_two_mul_sqrt_variance_of_hellingerSq_le`: non-asymptotic variance expansions for bounded measurable observables under small `klDiv` and `hellingerSq` perturbations.
- `InformationTheory.fDivScalarConj_klGen_attained`, `InformationTheory.fDivScalarConj_hellingerGen_attained`, `InformationTheory.exists_bernoulliMeasure_klDiv_variance_bound_witness`, `InformationTheory.exists_bernoulliMeasure_hellingerSq_variance_bound_witness`: exact conjugate attainment and concrete `Bool` non-vacuity witnesses.

**Sources**: [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*


### Maximum Relative Divergence Principle for Chains

`PaperLib.InformationTheory.Divergence.MaxRelativeDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/MaxRelativeDivergence.lean) · 15 public theorems · 3 definitions · 348 lines

Flags: 1 formalization caveat

Grading functions with prescribed range endpoints, the Maximum Relative Divergence Principle (MRDP) optimality predicate relative to a reference grading function, the canonical affine-rescaled grading function on finite chains, and optimality, uniqueness, self-maximizer, and uniform-chain characterizations via the finite log-sum inequality. All results use standard Lean axioms.

**Main declarations**

- **Bounded grading functions**: `InformationTheory.gradingFunctionsWithBounds`, `InformationTheory.gradingFunctionsWithBounds_def`, `InformationTheory.mem_gradingFunctionsWithBounds_iff`, `InformationTheory.mem_gradingFunctionsWithBounds_fin_iff`, `InformationTheory.finChainCDF_mem_gradingFunctionsWithBounds`.
- **MRDP optimality predicate and affine rescaling**: `InformationTheory.IsMaxRelDivGrading`, `InformationTheory.isMaxRelDivGrading_def`, `InformationTheory.isMaxRelDivGrading_iff`, `InformationTheory.rescaledGrading`, `InformationTheory.rescaledGrading_def`, `InformationTheory.rescaledGrading_apply`, `InformationTheory.rescaledGrading_mem_gradingFunctionsWithBounds`.
- **Finite-chain MRDP optimality and uniqueness**: `InformationTheory.chainRelDiv_rescaledGrading`, `InformationTheory.chainRelDiv_le_rescaledGrading`, `InformationTheory.chainRelDiv_eq_rescaledGrading_iff`, `InformationTheory.isMaxRelDivGrading_fin_iff`, `InformationTheory.isMaxRelDivGrading_self_iff`, `InformationTheory.rescaledGrading_finIndexingGrading_eq_finChainCDF_uniform`.

**Sources**: [Kullback & Leibler 1951](https://doi.org/10.1214/aoms/1177729694), *On Information and Sufficiency*; [Csiszár 1975](https://doi.org/10.1214/aop/1176996454), *I-Divergence Geometry of Probability Distributions and Minimization Problems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Shields 2004](https://doi.org/10.1561/0100000004), *Information Theory and Statistics: A Tutorial*


### Multinomial Logit Choice Model, Log-Loss, and Kullback–Leibler Excess Risk

`PaperLib.InformationTheory.Divergence.MultinomialLogit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/MultinomialLogit.lean) · 23 public theorems · 3 definitions · 438 lines

This module develops the finite-slate multinomial logit (MNL / softmax) choice model on `Fin K`, its negative log-likelihood loss, and its exact Kullback–Leibler excess-risk identity.

**Main definitions**

- `PaperLib.InformationTheory.mnlProb`: the multinomial logit (softmax) choice probability `exp (v k) / ∑ j, exp (v j)`.
- `PaperLib.InformationTheory.mnlMeasure`: the discrete probability measure on `Fin K` induced by `mnlProb v`.
- `PaperLib.InformationTheory.mnlLoss`: the multinomial negative log-likelihood `log (∑ j, exp (v j)) - v y`.

**Main results**

- `PaperLib.InformationTheory.mnlLoss_nonneg`, `PaperLib.InformationTheory.mnlLoss_le_of_osc_le`: uniform range bounds `0 ≤ mnlLoss v y ≤ log K + 2 B` under oscillation bound `2 B`.
- `PaperLib.InformationTheory.abs_mnlLoss_sub_le`: `2`-Lipschitzness of `mnlLoss` in the supremum norm `‖v - v'‖`.
- `PaperLib.InformationTheory.abs_mnlProb_sub_le`: `2`-Lipschitzness of `mnlProb` in the supremum norm.
- `PaperLib.InformationTheory.mnlExcessLoss_eq_toReal_klDiv`: exact equality between one-step expected excess MNL log-loss and `InformationTheory.klDiv (mnlMeasure v⋆) (mnlMeasure v)`.
- `PaperLib.InformationTheory.mnlExcessLoss_eq_zero_iff`: vanishing of excess MNL loss iff the score vectors differ by an additive constant.
- `PaperLib.InformationTheory.neg_log_sigmoid_eq_mnlLoss_two`: pairwise (`K = 2`) equivalence with the logistic Bradley–Terry / DPO loss `-log (1 + exp (-(v y - v (1 - y))))⁻¹`.

**Sources**: [Bradley & Terry 1952](https://doi.org/10.1093/biomet/39.3-4.324), *RANK ANALYSIS OF INCOMPLETE BLOCK DESIGNS: THE METHOD OF PAIRED COMPARISONS*; [Bradley & Terry 1952](https://doi.org/10.2307/2334029), *Rank Analysis of Incomplete Block Designs: I. The Method of Paired Comparisons*


### S-Divergence Split Representation, Rigidity, Scaling Lower Bound, and Sharpness Witnesses

`PaperLib.InformationTheory.Divergence.SDivergence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/SDivergence/Basic.lean) · 32 public theorems · 1 definitions · 913 lines

Young/Hölder cross-integrability, split-integral decompositions, pointwise and almost-everywhere nonnegativity and positive-definiteness (`IsStochasticDivergenceOn`), sub-scaling lower bounds `sDivergence ν α l (ε • g) g ≤ sDivergence ν α l (ε • g) f` and `densityPowerDivergence ν α (ε • g) g ≤ densityPowerDivergence ν α (ε • g) f` under moment dominance, and active positive and hypothesis-sharpness witnesses on `Bool` with counting measure.

**Main results**

- `PaperLib.InformationTheory.integrable_rpow_mul_rpow_of_param_pos`, `PaperLib.InformationTheory.integrable_sDivIntegrand_of_param_pos`, `PaperLib.InformationTheory.integral_rpow_mul_rpow_le_rpow_moment`, `PaperLib.InformationTheory.sDivergence_eq_split`, `PaperLib.InformationTheory.sDivergence_eq_split_of_param_pos`, `PaperLib.InformationTheory.densityPowerDivergence_eq_split_of_pos`.
- `PaperLib.InformationTheory.sDivIntegrand_nonneg_of_param_pos`, `PaperLib.InformationTheory.sDivIntegrand_eq_zero_iff_of_param_pos`, `PaperLib.InformationTheory.sDivIntegrand_nonneg_of_pos`, `PaperLib.InformationTheory.sDivIntegrand_eq_zero_iff_of_pos`, `PaperLib.InformationTheory.sDivergence_nonneg_of_param_pos`, `PaperLib.InformationTheory.sDivergence_self`, `PaperLib.InformationTheory.sDivergence_eq_zero_iff_ae_eq_of_param_pos`, `PaperLib.InformationTheory.sDivergence_nonneg_of_ae_pos`, `PaperLib.InformationTheory.sDivergence_eq_zero_iff_ae_eq_of_ae_pos`, `PaperLib.InformationTheory.densityPowerDivergence_nonneg_of_pos`, `PaperLib.InformationTheory.densityPowerDivergence_self`, `PaperLib.InformationTheory.densityPowerDivergence_eq_zero_iff_ae_eq_of_pos`, `PaperLib.InformationTheory.densityPowerDivergence_zero_nonneg`, `PaperLib.InformationTheory.densityPowerDivergence_zero_eq_zero_iff_ae_eq`, `PaperLib.InformationTheory.isStochasticDivergenceOn_sDivergence_of_param_pos`, `PaperLib.InformationTheory.isStochasticDivergenceOn_sDivergence_of_ae_pos`, `PaperLib.InformationTheory.isStochasticDivergenceOn_densityPowerDivergence`.
- `PaperLib.InformationTheory.sDivergence_smul_self`, `PaperLib.InformationTheory.sDivergence_smul_ge_self`, `PaperLib.InformationTheory.densityPowerDivergence_smul_ge_self`.
- `PaperLib.InformationTheory.exists_bool_sDivergence_smul_lt_self_of_paramA_neg`, `PaperLib.InformationTheory.exists_bool_densityPowerDivergence_smul_lt_self_of_eps_neg`, `PaperLib.InformationTheory.exists_bool_sDivergence_pos`.

**Sources**: [Ghosh & Basu 2018](https://doi.org/10.1109/tit.2018.2794537), *A New Family of Divergences Originating From Model Adequacy Tests and Application to Robust Statistical Inference*; [Basu 1998](https://doi.org/10.1093/biomet/85.3.549), *Robust and efficient estimation by minimising a density power divergence*; [Pardo 2010](https://doi.org/10.1201/9781420034813), *Statistical Inference Based on Divergence Measures*


### S-Divergence, Density Power Divergence, and Cressie–Read Power Divergence Definitions

`PaperLib.InformationTheory.Divergence.SDivergence.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/SDivergence/Defs.lean) · 54 public theorems · 8 definitions · 648 lines

Exponents, power moments, pointwise generators, and integral density divergences for the two-parameter Ghosh–Basu $S$-divergence family (`sDivergence`), the one-parameter Basu–Harris–Hjort– Jones density power divergence (`densityPowerDivergence`), and the Cressie–Read power divergence subfamily (`powerDivergence`), together with continuous boundary limits across the logarithmic regimes $A(\alpha, \lambda) = 0$, $B(\alpha, \lambda) = 0$, and $\alpha \to 0^+$, and exact bridges to relative entropy (`densityRelEntropy`), $L^2$ squared distance, and Hellinger contrast (`densityHellingerContrast`).

**Main definitions**

- `PaperLib.InformationTheory.sDivParamA`, `PaperLib.InformationTheory.sDivParamB`: auxiliary exponents $A(\alpha, \lambda) = 1 + \lambda(1 - \alpha)$ and $B(\alpha, \lambda) = \alpha - \lambda(1 - \alpha)$.
- `PaperLib.InformationTheory.densityPowerMoment`: $(1 + \alpha)$-th density power moment $\int f^{1+\alpha}\,\mathrm{d}\nu$.
- `PaperLib.InformationTheory.dpdIntegrand`, `PaperLib.InformationTheory.densityPowerDivergence`: pointwise generator and integral density power divergence.
- `PaperLib.InformationTheory.sDivIntegrand`, `PaperLib.InformationTheory.sDivergence`, `PaperLib.InformationTheory.powerDivergence`: pointwise generator, two-parameter $S$-divergence, and Cressie–Read power divergence.

**Main results**

- Exponent identities and positivity criteria: `PaperLib.InformationTheory.sDivParamA_add_sDivParamB`, `PaperLib.InformationTheory.sDivParamA_eq_zero_iff`, `PaperLib.InformationTheory.sDivParamB_eq_zero_iff`, `PaperLib.InformationTheory.sDivParamA_pos_iff_of_lt_one`, `PaperLib.InformationTheory.sDivParamB_pos_iff_of_lt_one`, `PaperLib.InformationTheory.sDivParamA_pos_iff_of_one_lt`, `PaperLib.InformationTheory.sDivParamB_pos_iff_of_one_lt`.
- Power-moment properties: `PaperLib.InformationTheory.densityPowerMoment_zero_of_isProbDensity`, `PaperLib.InformationTheory.densityPowerMoment_nonneg`, `PaperLib.InformationTheory.densityPowerMoment_smul`, `PaperLib.InformationTheory.densityPowerMoment_pos_of_isProbDensity`.
- Continuous boundary limits: `PaperLib.InformationTheory.tendsto_sDivIntegrand_paramA_zero`, `PaperLib.InformationTheory.continuousAt_sDivIntegrand_paramA_zero`, `PaperLib.InformationTheory.tendsto_sDivIntegrand_paramB_zero`, `PaperLib.InformationTheory.continuousAt_sDivIntegrand_paramB_zero`, `PaperLib.InformationTheory.tendsto_dpdIntegrand_right_zero`.
- Special-case bridges: `PaperLib.InformationTheory.densityPowerDivergence_zero_eq_densityRelEntropy`, `PaperLib.InformationTheory.sDivergence_lambda_zero_eq_densityPowerDivergence`, `PaperLib.InformationTheory.sDivergence_zero_zero_eq_densityRelEntropy`, `PaperLib.InformationTheory.sDivergence_alpha_zero_eq_powerDivergence`, `PaperLib.InformationTheory.sDivergence_one_eq_integral_sq`, `PaperLib.InformationTheory.densityPowerDivergence_one_eq_integral_sq`, `PaperLib.InformationTheory.sDivergence_zero_neg_half_eq_sq_sqrt`, `PaperLib.InformationTheory.sDivergence_zero_neg_half_eq_four_mul_densityHellingerContrast`.

**Sources**: [Ghosh & Basu 2018](https://doi.org/10.1109/tit.2018.2794537), *A New Family of Divergences Originating From Model Adequacy Tests and Application to Robust Statistical Inference*; [Basu 1998](https://doi.org/10.1093/biomet/85.3.549), *Robust and efficient estimation by minimising a density power divergence*; [Cressie & Read 1984](https://doi.org/10.1111/j.2517-6161.1984.tb01318.x), *Multinomial Goodness-Of-Fit Tests*


### Tsallis Deformed Logarithm, Deformed Exponential, and Scalar Variational Calculus

`PaperLib.InformationTheory.Divergence.TsallisDivergence.DeformedLogExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/TsallisDivergence/DeformedLogExp.lean) · 45 public theorems · 3 definitions · 727 lines

Deformed logarithm $\ln_r(v)$, deformed exponential $\exp_r(v)$, and scalar Tsallis divergence generator $g_r(t) = t \ln_r(t)$ across real orders $r \in \mathbb{R}$, together with their inversion laws, deformed multiplication rule, monotonicity, continuity and sharpness of $r \ge 1$ for global continuity/monotonicity of $\exp_r$, Borel measurability, Shannon limits as $r \to 1$, and the scalar Gibbs supporting-line and Karush–Kuhn–Tucker optimality inequalities across both regimes $r > 1$ and $0 < r < 1$.

**Main definitions**

- `PaperLib.InformationTheory.tsallisLog`: Tsallis deformed logarithm $\ln_r(v)$.
- `PaperLib.InformationTheory.tsallisExp`: Tsallis deformed exponential $\exp_r(v)$.
- `PaperLib.InformationTheory.tsallisGen`: scalar Tsallis divergence generator $g_r(t) = t \ln_r(t)$.

**Main results**

- `PaperLib.InformationTheory.tsallisLog_def`, `PaperLib.InformationTheory.tsallisLog_one`, `PaperLib.InformationTheory.tsallisLog_of_ne_one`, `PaperLib.InformationTheory.tsallisLog_one_right`, `PaperLib.InformationTheory.tsallisLog_two`.
- `PaperLib.InformationTheory.tsallisExp_def`, `PaperLib.InformationTheory.tsallisExp_one`, `PaperLib.InformationTheory.tsallisExp_of_ne_one`, `PaperLib.InformationTheory.tsallisExp_zero`, `PaperLib.InformationTheory.tsallisExp_nonneg`, `PaperLib.InformationTheory.tsallisExp_pos_of_pos`, `PaperLib.InformationTheory.tsallisExp_pos_iff_of_ne_one`, `PaperLib.InformationTheory.tsallisExp_eq_zero_of_nonpos`, `PaperLib.InformationTheory.tsallisExp_two`.
- `PaperLib.InformationTheory.tsallisGen_def`, `PaperLib.InformationTheory.tsallisGen_zero`, `PaperLib.InformationTheory.tsallisGen_one_right`, `PaperLib.InformationTheory.tsallisGen_one`, `PaperLib.InformationTheory.tsallisGen_of_ne_one`.
- `PaperLib.InformationTheory.one_add_sub_one_mul_tsallisLog`, `PaperLib.InformationTheory.tsallisExp_tsallisLog`, `PaperLib.InformationTheory.tsallisLog_tsallisExp`, `PaperLib.InformationTheory.tsallisLog_mul`, `PaperLib.InformationTheory.strictMonoOn_tsallisLog`, `PaperLib.InformationTheory.strictMonoOn_tsallisExp`, `PaperLib.InformationTheory.monotone_tsallisExp`, `PaperLib.InformationTheory.continuous_tsallisExp`, `PaperLib.InformationTheory.continuousOn_tsallisExp`, `PaperLib.InformationTheory.measurable_tsallisLog`, `PaperLib.InformationTheory.measurable_tsallisExp`, `PaperLib.InformationTheory.tendsto_tsallisLog_one`, `PaperLib.InformationTheory.tendsto_tsallisExp_one`.
- `PaperLib.InformationTheory.tsallisGen_sub_sub_one_nonneg`, `PaperLib.InformationTheory.tsallisGen_sub_sub_one_eq_zero_iff`, `PaperLib.InformationTheory.tsallis_scalar_kkt_of_one_lt`, `PaperLib.InformationTheory.tsallis_scalar_kkt_eq_iff_of_one_lt`, `PaperLib.InformationTheory.tsallis_scalar_kkt_of_lt_one`, `PaperLib.InformationTheory.tsallis_scalar_kkt_eq_iff_of_lt_one`, `PaperLib.InformationTheory.rpow_max_mul_sub_eq_mul_tsallisExp`, `PaperLib.InformationTheory.rpow_max_sub_eq_mul_tsallisExp`, `PaperLib.InformationTheory.rpow_sub_eq_mul_tsallisExp_of_lt_one`, `PaperLib.InformationTheory.not_continuous_tsallisExp_of_lt_one`, `PaperLib.InformationTheory.not_continuous_tsallisExp_half`, `PaperLib.InformationTheory.not_monotone_tsallisExp_of_lt_one`, `PaperLib.InformationTheory.not_monotone_tsallisExp_half`.

**Sources**: [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Tsallis 1988](https://doi.org/10.1007/bf01016429), *Possible generalization of Boltzmann-Gibbs statistics*; [Furuichi, Yanagi & Kuriyama 2004](https://doi.org/10.1063/1.1805729), *Fundamental properties of Tsallis relative entropy*


### Tsallis Relative Entropy, Escort Densities, Chain Rules, and $L^1$-Lipschitz Continuity

`PaperLib.InformationTheory.Divergence.TsallisDivergence.RelativeEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/TsallisDivergence/RelativeEntropy.lean) · 60 public theorems · 5 definitions · 1,175 lines

Measure-theoretic calculus of Tsallis relative entropy (density divergence) $D_r(p \Vert q)$ on general measure spaces, geometry of the $L^1$ probability-density simplex $\mathcal{D}(\mu)$, power-integral representations and normalized escort densities $\tilde{p}_r$, Gibbs nonnegativity and almost-everywhere faithfulness, the escort conditional chain rule and product-density pseudo-additivity on $\sigma$-finite product spaces, envelope-bounded $L^1$-Lipschitz continuity for $r > 1$, and explicit discrete and Lebesgue benchmark evaluations.

**Main definitions**

- `PaperLib.InformationTheory.probDensitySimplex`: the $L^1(\mu)$ probability-density simplex $\mathcal{D}(\mu)$.
- `PaperLib.InformationTheory.IsDensityAC`: density-level absolute continuity $p \ll_\mu q$.
- `PaperLib.InformationTheory.densityTsallisDiv`: Tsallis relative entropy $D_r(p \Vert q)$ of order $r \in \mathbb{R}$.
- `PaperLib.InformationTheory.condDensityTsallisDiv`: total conditional Tsallis divergence $D_r^{\mathrm{cond}}(p(\cdot \mid \cdot) \Vert q_V \mid p_Z)$.
- `PaperLib.InformationTheory.escortDensity`: normalized escort density $\tilde{p}_r$ of order $r \in \mathbb{R}$.

**Main results**

- `PaperLib.InformationTheory.IsProbDensity.of_integrable`, `PaperLib.InformationTheory.isProbDensity_iff_integrable`, `PaperLib.InformationTheory.IsProbDensity.aestronglyMeasurable`, `PaperLib.InformationTheory.IsProbDensity.convex_combo`, `PaperLib.InformationTheory.IsProbDensity.integral_abs_eq_one`.
- `PaperLib.InformationTheory.probDensitySimplex_def`, `PaperLib.InformationTheory.mem_probDensitySimplex_iff`, `PaperLib.InformationTheory.IsProbDensity.memLp_one`, `PaperLib.InformationTheory.IsProbDensity.toLp_mem_probDensitySimplex`, `PaperLib.InformationTheory.isProbDensity_of_mem_probDensitySimplex`, `PaperLib.InformationTheory.convex_probDensitySimplex`, `PaperLib.InformationTheory.isClosed_probDensitySimplex`, `PaperLib.InformationTheory.norm_eq_one_of_mem_probDensitySimplex`, `PaperLib.InformationTheory.dist_le_two_of_mem_probDensitySimplex`, `PaperLib.InformationTheory.integral_abs_sub_le_two`.
- `PaperLib.InformationTheory.isDensityAC_def`, `PaperLib.InformationTheory.isDensityAC_iff`, `PaperLib.InformationTheory.IsDensityAC.refl`, `PaperLib.InformationTheory.IsDensityAC.trans`, `PaperLib.InformationTheory.IsDensityAC.congr_ae`, `PaperLib.InformationTheory.isDensityAC_of_ae_le_mul`.
- `PaperLib.InformationTheory.densityTsallisDiv_def`, `PaperLib.InformationTheory.densityTsallisDiv_self`, `PaperLib.InformationTheory.densityTsallisDiv_one`, `PaperLib.InformationTheory.densityTsallisDiv_one_eq_densityRelEntropy`, `PaperLib.InformationTheory.densityTsallisDiv_congr_ae`, `PaperLib.InformationTheory.condDensityTsallisDiv_def`, `PaperLib.InformationTheory.condDensityTsallisDiv_self`, `PaperLib.InformationTheory.escortDensity_def`, `PaperLib.InformationTheory.escortDensity_one`, `PaperLib.InformationTheory.escortDensity_self`.
- `PaperLib.InformationTheory.integrable_mul_tsallisLog_iff_integrable_mul_rpow`, `PaperLib.InformationTheory.densityTsallisDiv_eq_integral_mul_rpow_sub_one_div`, `PaperLib.InformationTheory.densityTsallisDiv_eq_integral_div_rpow_sub_one_div`, `PaperLib.InformationTheory.one_add_sub_one_mul_densityTsallisDiv_eq_integral`, `PaperLib.InformationTheory.one_add_sub_one_mul_densityTsallisDiv_pos`, `PaperLib.InformationTheory.isProbDensity_escortDensity`, `PaperLib.InformationTheory.isDensityAC_escortDensity`, `PaperLib.InformationTheory.densityTsallisDiv_eq_integral_tsallisGen_sub`, `PaperLib.InformationTheory.densityTsallisDiv_nonneg`, `PaperLib.InformationTheory.densityTsallisDiv_eq_zero_iff`.
- `PaperLib.InformationTheory.isProbDensity_prod_cond`, `PaperLib.InformationTheory.isDensityAC_prod_cond`, `PaperLib.InformationTheory.integrable_prod_cond_mul_tsallisLog`, `PaperLib.InformationTheory.densityTsallisDiv_prod_cond_eq_add_integral`, `PaperLib.InformationTheory.densityTsallisDiv_prod_cond_eq_escort`, `PaperLib.InformationTheory.densityTsallisDiv_prod_channel_eq_escort`, `PaperLib.InformationTheory.densityTsallisDiv_prod_channel_of_ae_eq`, `PaperLib.InformationTheory.densityTsallisDiv_one_prod_cond_eq`, `PaperLib.InformationTheory.isProbDensity_prod_mul`, `PaperLib.InformationTheory.isDensityAC_prod_mul`, `PaperLib.InformationTheory.integrable_prod_mul_tsallisLog`, `PaperLib.InformationTheory.densityTsallisDiv_prod_mul`.
- `PaperLib.InformationTheory.one_le_of_isProbDensity_of_ae_le_mul`, `PaperLib.InformationTheory.integrable_mul_tsallisLog_of_ae_le_mul`, `PaperLib.InformationTheory.densityTsallisDiv_le_of_ae_le_mul`, `PaperLib.InformationTheory.abs_densityTsallisDiv_sub_le_mul_integral_abs_sub`, `PaperLib.InformationTheory.continuousOn_densityTsallisDiv_probDensitySimplex_le`, `PaperLib.InformationTheory.densityTsallisDiv_two_bool_count_benchmark`, `PaperLib.InformationTheory.densityTsallisDiv_two_volume_indicator_benchmark`.

**Sources**: [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Furuichi, Yanagi & Kuriyama 2004](https://doi.org/10.1063/1.1805729), *Fundamental properties of Tsallis relative entropy*; [Tsallis 1988](https://doi.org/10.1007/bf01016429), *Possible generalization of Boltzmann-Gibbs statistics*


### Tsallis Pinsker Inequality and $L^1$ Lower Semicontinuity of Tsallis Relative Entropy

`PaperLib.InformationTheory.Divergence.TsallisPinsker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/TsallisPinsker.lean) · 13 public theorems · 2 definitions · 1,261 lines

Flags: 1 formalization caveat

Generalized Pinsker total-variation lower bounds and $L^1(\mu)$ lower semicontinuity for Tsallis relative entropy $D_r(p \Vert q)$ on general measure spaces.

**Main declarations**

- `InformationTheory.tsallisGen_ge_pinskerRatio`, `InformationTheory.tsallisGen_one_ge_pinskerRatio`: rational quadratic lower bounds for the scalar Tsallis Bregman divergence $g_r(t) - (t - 1)$ on $[0, \infty)$ for $0 < r < 2$.
- `InformationTheory.tsallisLog_ge_log_of_one_le`, `InformationTheory.densityRelEntropy_le_densityTsallisDiv_of_one_le`: monotonicity comparison between Kullback–Leibler relative entropy and Tsallis relative entropy for $r \ge 1$.
- `InformationTheory.tsallisDiv_pinsker_of_le_two`, `InformationTheory.tsallisDiv_pinsker`, `InformationTheory.tsallisDiv_pinsker_bool_sharpness`: generalized Pinsker inequalities for $0 < r \le 2$ and all $r > 0$, together with an exact sharpness witness on `Bool` at $r = 2$.
- `InformationTheory.tsallisBregmanIntegrand`, `InformationTheory.tsallisBregmanIntegrand_def`, `InformationTheory.ennDensityTsallisDiv`, `InformationTheory.ennDensityTsallisDiv_def`, `InformationTheory.ennDensityTsallisDiv_eq_ofReal_densityTsallisDiv`: extended nonnegative Tsallis Bregman integrand and `ℝ≥0∞`-valued Tsallis relative entropy.
- `InformationTheory.ennDensityTsallisDiv_le_liminf_of_tendsto_L1`, `InformationTheory.lowerSemicontinuousOn_ennDensityTsallisDiv`, `InformationTheory.isDensityAC_and_densityTsallisDiv_le_liminf_of_tendsto_L1`: $L^1(\mu)$ lower semicontinuity of the extended Tsallis divergence on the probability-density simplex and closedness of divergence sublevel sets with preservation of absolute continuity and integrability.

**Sources**: [Furuichi, Yanagi & Kuriyama 2004](https://doi.org/10.1063/1.1805729), *Fundamental properties of Tsallis relative entropy*; [Gilardoni 2010](https://doi.org/10.1109/tit.2010.2068710), *On Pinsker's and Vajda's Type Inequalities for Csiszár's f-Divergences*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*; [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*


### Unified Comparison Inequalities Between Statistical Divergences

`PaperLib.InformationTheory.Divergence.Unified.ComparisonInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Unified/ComparisonInequalities.lean) · 47 public theorems · 0 definitions · 938 lines

This module establishes the fundamental comparison inequalities connecting normalized total variation distance `tvDistMeasure`, squared Hellinger distances `hellingerSqUnit` and `hellingerSqTwo`, Hellinger affinity `hellingerAffinity`, Rényi divergences `InformationTheory.renyiDiv` of orders `1/2` and `2`, Kullback–Leibler divergence `InformationTheory.klDiv`, and Pearson `χ²`-divergence `chiSqDivMeasure`, together with the Neyman–Pearson testing affinity identity and Le Cam's two-point minimax lower bound.

**Main declarations**

- `InformationTheory.UnifiedDiv.hellingerSqUnit_le_tvDistMeasure`, `InformationTheory.UnifiedDiv.tvDistMeasure_sq_le_one_sub_sq_hellingerAffinity`, `InformationTheory.UnifiedDiv.tvDistMeasure_sq_le_hellingerSqUnit_mul`, `InformationTheory.UnifiedDiv.tvDistMeasure_le_sqrt_hellingerSqUnit_mul`, `InformationTheory.UnifiedDiv.sqrt_hellingerSqUnit_mul_le_sqrt_two_mul_sqrt`, `InformationTheory.UnifiedDiv.tvDistMeasure_le_sqrt_two_mul_sqrt_hellingerSqUnit`, `InformationTheory.UnifiedDiv.tvDistMeasure_le_sqrt_hellingerSqTwo`, `InformationTheory.UnifiedDiv.le_cam_tv_hellinger_chain`, `InformationTheory.UnifiedDiv.one_sub_pow_hellingerAffinity_le_tvDistMeasure_pi_const`, `InformationTheory.UnifiedDiv.tvDistMeasure_pi_const_le_sqrt_one_sub_pow`: Le Cam's two-sided total variation–Hellinger inequalities and their `n`-fold product corollaries.
- `InformationTheory.UnifiedDiv.ofReal_two_mul_hellingerSqUnit_le_klDiv`, `InformationTheory.UnifiedDiv.two_mul_hellingerSqUnit_le_toReal_klDiv`, `InformationTheory.UnifiedDiv.ofReal_hellingerSqTwo_le_klDiv`, `InformationTheory.UnifiedDiv.ofReal_neg_two_mul_log_hellingerAffinity_le_klDiv`, `InformationTheory.UnifiedDiv.klDiv_le_ofReal_log_one_add_chiSqDiv`, `InformationTheory.UnifiedDiv.toReal_klDiv_le_log_one_add_toReal_chiSqDiv`, `InformationTheory.UnifiedDiv.klDiv_le_chiSqDivMeasure`, `InformationTheory.UnifiedDiv.ofReal_four_mul_tvDistMeasure_sq_le_chiSqDivMeasure`, `InformationTheory.UnifiedDiv.two_mul_tvDistMeasure_le_sqrt_toReal_chiSqDiv`, `InformationTheory.UnifiedDiv.hellinger_kl_chiSq_chain`, `InformationTheory.UnifiedDiv.renyiDiv_half_eq_ofReal_neg_two_mul_log_hellingerAffinity`, `InformationTheory.UnifiedDiv.renyiDiv_two_eq_ofReal_log_one_add_chiSqDiv`, `InformationTheory.UnifiedDiv.hellinger_renyi_kl_chiSq_ennreal_chain`: the Hellinger–Rényi–KL–`χ²` sandwich chain in both `ℝ` and `ℝ≥0∞`.
- `InformationTheory.UnifiedDiv.pinsker_tv_le_kl`, `InformationTheory.UnifiedDiv.pinsker_tv_le_toReal_kl`, `InformationTheory.UnifiedDiv.tvDistMeasure_le_sqrt_half_toReal_klDiv`, `InformationTheory.UnifiedDiv.pinsker_tv_le_min_kl`: sharp Pinsker inequalities in the normalized total variation convention.
- `InformationTheory.UnifiedDiv.bretagnolle_huber_sq`, `InformationTheory.UnifiedDiv.bretagnolle_huber`, `InformationTheory.UnifiedDiv.half_exp_neg_toReal_klDiv_le_one_sub_tvDistMeasure`, `InformationTheory.UnifiedDiv.ofReal_neg_log_one_sub_tvDistMeasure_sq_le_klDiv`, `InformationTheory.UnifiedDiv.tvDistMeasure_le_min_pinsker_bretagnolle_huber`: Bretagnolle–Huber high-KL bounds and the combined Pinsker/Bretagnolle–Huber minimum bound.
- `InformationTheory.UnifiedDiv.one_sub_tvDistMeasure_le_measureReal_add_compl`, `InformationTheory.UnifiedDiv.exists_measurableSet_measureReal_add_compl_eq`, `InformationTheory.UnifiedDiv.neyman_pearson_event_inf`, `InformationTheory.UnifiedDiv.neyman_pearson_binary_test_inf`, `InformationTheory.UnifiedDiv.one_sub_tvDistMeasure_le_randomized_test_error`, `InformationTheory.UnifiedDiv.neyman_pearson_testing_affinity`: Neyman–Pearson testing affinity identities over events, binary tests, and randomized tests.
- `InformationTheory.UnifiedDiv.le_cam_two_point_sum`, `InformationTheory.UnifiedDiv.le_cam_two_point`, `InformationTheory.UnifiedDiv.le_cam_two_point_expectation`, `InformationTheory.UnifiedDiv.le_cam_two_point_pinsker`, `InformationTheory.UnifiedDiv.le_cam_two_point_bretagnolle_huber`, `InformationTheory.UnifiedDiv.le_cam_two_point_hellinger`, `InformationTheory.UnifiedDiv.le_cam_two_point_chiSq`, `InformationTheory.UnifiedDiv.le_cam_two_point_minimax`: Le Cam's two-point minimax lower bounds in probability, expectation, divergence-based, and parameter-family forms.
- `InformationTheory.UnifiedDiv.exists_gaussian_comparison_chain_witness`: concrete equal-variance Gaussian witness verifying strict positivity, finiteness, and strict ordering along the unified divergence comparison chain.

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Bretagnolle & Huber 1979](https://doi.org/10.1007/bf00535278), *Estimation des densités: risque minimax*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*


### Unified Hellinger and Pearson Chi-Squared Divergences

`PaperLib.InformationTheory.Divergence.Unified.HellingerChiSq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Unified/HellingerChiSq.lean) · 83 public theorems · 8 definitions · 1,403 lines

Flags: 1 formalization caveat

This module provides a unified API for the Hellinger affinity, the two standard normalizations of squared Hellinger distance (`hellingerSqUnit ∈ [0, 1]` and `hellingerSqTwo ∈ [0, 2]`), and the Pearson `χ²`-divergence on general measurable spaces, finite probability vectors, probability mass functions, Bernoulli distributions, and one-dimensional Gaussian distributions.

**Main declarations**

- `InformationTheory.UnifiedDiv.hellingerAffinity`, `InformationTheory.UnifiedDiv.hellingerSqUnit`, `InformationTheory.UnifiedDiv.hellingerSqTwo`, `InformationTheory.UnifiedDiv.chiSqDivMeasure`: measure-theoretic definitions and bridges resolving the factor-of-`1/2` normalization convention for squared Hellinger distance.
- `InformationTheory.UnifiedDiv.hellingerAffinityFinite`, `InformationTheory.UnifiedDiv.hellingerSqUnitFinite`, `InformationTheory.UnifiedDiv.hellingerSqTwoFinite`, `InformationTheory.UnifiedDiv.chiSqDivFinite`: finite-sum counterparts.
- `InformationTheory.UnifiedDiv.sqrt_hellingerSqTwo_triangle`, `InformationTheory.UnifiedDiv.sqrt_hellingerSqUnit_triangle`: metric triangle inequalities for Hellinger distances via the `L²(μ + ν + ξ)` Minkowski inequality.
- `InformationTheory.UnifiedDiv.hellingerAffinity_prod`, `InformationTheory.UnifiedDiv.hellingerAffinity_pi`, `InformationTheory.UnifiedDiv.one_add_chiSqDivMeasure_prod`, `InformationTheory.UnifiedDiv.one_add_chiSqDivMeasure_pi`: exact product tensorization identities and Markov-kernel data-processing inequalities.
- `InformationTheory.UnifiedDiv.hellingerAffinity_bernoulliMeasure`, `InformationTheory.UnifiedDiv.chiSqDivMeasure_bernoulliMeasure`, `InformationTheory.UnifiedDiv.hellingerAffinity_gaussianReal`, `InformationTheory.UnifiedDiv.chiSqDivMeasure_gaussianReal`, `InformationTheory.UnifiedDiv.chiSqDivMeasure_gaussianReal_eq_top_of_ge`: closed-form Bernoulli and Gaussian evaluations and the sharp variance threshold `2 v₂ ≤ v₁`.
- `InformationTheory.UnifiedDiv.exists_gaussian_hellinger_chiSq_witness`: concrete non-vacuity witness exhibiting positive finite Hellinger and `χ²` values alongside the infinite `χ²` threshold.

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Normalized Total Variation Distance for Measures and Finite Distributions

`PaperLib.InformationTheory.Divergence.Unified.TotalVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Unified/TotalVariation.lean) · 48 public theorems · 2 definitions · 986 lines

Normalized total variation distance in the $[0, 1]$ probability convention for general measures and finite distributions, bridging Mathlib's unnormalized total variation distance `MeasureTheory.tvDist`, Csiszár's general $f$-divergence, Scheffé's identities, bounded-test Kantorovich duality, data-processing inequalities, tensorization subadditivity on finite products, and exact evaluation on Bernoulli measures.

**Main declarations**

- `InformationTheory.UnifiedDiv.tvDistMeasure`, `InformationTheory.UnifiedDiv.tvDistFinite`: normalized half-$L^1$ total variation distance on measurable spaces and finite index types.
- `InformationTheory.UnifiedDiv.tvDistMeasure_eq_half_tvDist`, `InformationTheory.UnifiedDiv.ofReal_tvDistMeasure_eq_half_etvDist`, `InformationTheory.UnifiedDiv.ofReal_tvDistMeasure_eq_csiszarFDiv`, `InformationTheory.UnifiedDiv.ofReal_tvDistMeasure_eq_fDiv_of_ac`, `InformationTheory.UnifiedDiv.tvDistMeasure_eq_half_integral_of_ac`, `InformationTheory.UnifiedDiv.tvDistMeasure_eq_half_integral_rnDeriv_sub_one`: bridges to Mathlib total variation, Csiszár $f$-divergence, and dominating-measure invariance.
- `InformationTheory.UnifiedDiv.tvDistMeasure_self`, `InformationTheory.UnifiedDiv.tvDistMeasure_comm`, `InformationTheory.UnifiedDiv.tvDistMeasure_nonneg`, `InformationTheory.UnifiedDiv.tvDistMeasure_le_one`, `InformationTheory.UnifiedDiv.tvDistMeasure_eq_zero_iff`, `InformationTheory.UnifiedDiv.tvDistMeasure_triangle`, `InformationTheory.UnifiedDiv.tvDistMeasure_of_mutuallySingular`, `InformationTheory.UnifiedDiv.tvDistMeasure_dirac_left`: metric axioms, $[0, 1]$ range, mutual singularity, and Dirac evaluation.
- `InformationTheory.UnifiedDiv.abs_measureReal_sub_le_tvDistMeasure`, `InformationTheory.UnifiedDiv.exists_measurableSet_measureReal_sub_eq_tvDistMeasure`, `InformationTheory.UnifiedDiv.tvDistMeasure_eq_sSup_abs_measureReal_sub`, `InformationTheory.UnifiedDiv.tvDistMeasure_eq_sSup_measureReal_sub`, `InformationTheory.UnifiedDiv.tvDistMeasure_eq_one_sub_integral_min_of_ac`, `InformationTheory.UnifiedDiv.tvDistMeasure_eq_one_sub_integral_min`: Scheffé's variational and overlap identities.
- `InformationTheory.UnifiedDiv.abs_integral_sub_le_two_mul_tvDistMeasure`, `InformationTheory.UnifiedDiv.abs_integral_sub_le_tvDistMeasure_of_mem_Icc`, `InformationTheory.UnifiedDiv.tvDistMeasure_eq_half_sSup_integral_abs_le_one`, `InformationTheory.UnifiedDiv.tvDistMeasure_eq_sSup_integral_Icc_zero_one`: Kantorovich bounded-test dual representations over $[-1, 1]$ and $[0, 1]$.
- `InformationTheory.UnifiedDiv.tvDistMeasure_map_le`, `InformationTheory.UnifiedDiv.tvDistMeasure_map_measurableEquiv`, `InformationTheory.UnifiedDiv.tvDistMeasure_comp_right_le`, `InformationTheory.UnifiedDiv.tvDistMeasure_compProd_left`, `InformationTheory.UnifiedDiv.tvDistMeasure_prod_right`, `InformationTheory.UnifiedDiv.tvDistMeasure_prod_left`, `InformationTheory.UnifiedDiv.tvDistMeasure_prod_le_add`, `InformationTheory.UnifiedDiv.tvDistMeasure_pi_le_sum`: data-processing inequalities, product invariances, and finite product subadditivity.
- `InformationTheory.UnifiedDiv.tvDistFinite_self`, `InformationTheory.UnifiedDiv.tvDistFinite_comm`, `InformationTheory.UnifiedDiv.tvDistFinite_nonneg`, `InformationTheory.UnifiedDiv.tvDistFinite_triangle`, `InformationTheory.UnifiedDiv.tvDistFinite_eq_zero_iff`, `InformationTheory.UnifiedDiv.tvDistFinite_le_one`, `InformationTheory.UnifiedDiv.tvDistFinite_eq_one_sub_sum_min`, `InformationTheory.UnifiedDiv.tvDistFinite_eq_sum_max_sub`, `InformationTheory.UnifiedDiv.tvDistMeasure_eq_tvDistFinite`, `InformationTheory.UnifiedDiv.tvDistMeasure_pmf_eq_tvDistFinite`, `InformationTheory.UnifiedDiv.ofReal_tvDistFinite_pmf_eq_pmfFDiv`, `InformationTheory.UnifiedDiv.tvDistMeasure_bernoulliMeasure`, `InformationTheory.UnifiedDiv.exists_bool_tvDistMeasure_strict_bounds`: finite distribution API, PMF and Bernoulli formulas, and a strict non-vacuity witness.

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*


### Variational Representation of Csiszár $f$-Divergences

`PaperLib.InformationTheory.Divergence.Variational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Divergence/Variational.lean) · 28 public theorems · 8 definitions · 917 lines

This module establishes the Nguyen–Wainwright–Jordan variational representation of Csiszár / Ali–Silvey $f$-divergences (`InformationTheory.fDiv`) using the Legendre–Fenchel conjugate (`TauCeti.fenchelConjugate`), together with the parametric lower bound, Scheffé's $L^1$ density identity, and the total-variation specialization (`ProbabilityTheory.probTvDist`).

**Main declarations**

- `InformationTheory.fDivExt`, `InformationTheory.fDivConjugate`: canonical extended-real extension of a convex generator $f : (0, \infty) \to \mathbb{R}$ to $\mathbb{R}$ (taking value $f(0^+)$ at $0$ and $+\infty$ on $(-\infty, 0)$) and its Fenchel conjugate $f^*(t) = \sup_{x \in \mathbb{R}} (x t - f_{\mathrm{ext}}(x))$ via `TauCeti.fenchelConjugate`.
- `InformationTheory.IsFDivAdmissible`, `InformationTheory.fDivVariationalObj`: admissible measurable test functions and population variational objective $\int T\,\mathrm{d}P - \int (f^* \circ T).\mathrm{toReal}\,\mathrm{d}Q$.
- `InformationTheory.ofReal_fDivVariationalObj_le_fDiv`, `InformationTheory.fDiv_eq_iSup_variationalObj`, `InformationTheory.toReal_fDiv_eq_sSup_variationalObj`, `InformationTheory.parametric_iSup_variationalObj_le_fDiv`: Fenchel–Young upper bound, Nguyen–Wainwright–Jordan variational equality in `ℝ≥0∞` and `ℝ`, and parametric lower bound.
- `InformationTheory.fDivConjugate_abs_sub_one_div_two`, `InformationTheory.fDiv_abs_sub_one_div_two_eq_probTvDist`, `InformationTheory.probTvDist_eq_sSup_integral_sub`, `InformationTheory.probTvDist_withDensity_eq_half_integral`: total-variation Fenchel conjugate, unconditional variational characterization of `probTvDist`, and Scheffé's $L^1$ density formula.
- `InformationTheory.exists_bool_fDiv_variational_witness`: non-vacuity witness on `Bool`.

**Sources**: [Nguyen, Wainwright & Jordan 2010](https://doi.org/10.1109/tit.2010.2068870), *Estimating Divergence Functionals and the Likelihood Ratio by Convex Risk Minimization*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Ali & Silvey 1966](https://doi.org/10.1111/j.2517-6161.1966.tb00626.x), *A General Class of Coefficients of Divergence of One Distribution from Another*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


