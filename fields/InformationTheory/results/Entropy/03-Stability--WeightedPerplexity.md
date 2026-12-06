# Entropy — Stability – WeightedPerplexity

Area `PaperLib.InformationTheory.Entropy` of DeepMind's PaperLib: 183 modules, 6,733 public theorems, 962 definitions. This file is part 3 of 3 (21 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Stability/Continuity` | 9 | Continuity and `L¹`-Stability of Differential Entropy on `(α, ν, m)`-Bounded AC Classes |
| `Stability/GaussianVector` | 18 | Multivariate Gaussian Entropy, Characteristic-Function Pinsker Bounds, and Additive Channels |
| `Stability/SupportLemma` | 6 | Integral Convex-Hull Membership, Fenchel–Eggleston–Bunt Theorem, and the Support Lemma |
| `StrongTypicality` | 52 | Empirical Types, Strong Typicality, Type-Class Bounds, and Hamming Volume Asymptotics |
| `StrongTypicalityCovering` | 30 | Strong Typicality, Log-Likelihood Bounds, Concentration, and Random Covering |
| `Submodularity` | 14 | Convolution Monotonicity and Submodularity of Differential Entropy |
| `SumEntropyMonotonicity` | 17 | Leave-One-Out Entropy and Fisher Information Monotonicity |
| `SystemIntegratedInfo` | 75 | System Integrated Information and Directional Partitions |
| `TotalCorrelation` | 48 | Total Correlation, Dual Total Correlation, and Watanabe–Han Inequality |
| `Tsallis` | 63 | Discrete Shannon Entropy, Markov Entropy Rate, Tsallis Entropy, and Submodular Composition |
| `TsallisSubadditivity` | 7 | Product Tsallis Entropy, Multipartite Subadditivity, and Integral Jensen Inequality |
| `TypicalSet` | 35 | Base-$D$ Conditional Entropy, Weakly and Jointly Typical Sets, and AEP Bounds |
| `Typicality` | 30 | Empirical Types, Strongly Typical Sets, and Weak-Law Concentration |
| `Ubriaco` | 44 | Ubriaco Fractional-Order Information Gain and Fractional Entropy |
| `UniformContinuity` | 29 | $\ell_1$ Uniform Continuity of Discrete Shannon Entropy |
| `Varentropy` | 48 | Discrete Information Content, Varentropy, and Tensorization |
| `WeightedEntropy` | 18 | Guiașu Weighted Entropy and Weighted-Entropy Regularized Reward Maximization |
| `WeightedInfoGain/AsymmetricGaussian` | 45 | Piecewise-Asymmetric Gaussian Kernel Weighted Information Gain |
| `WeightedInfoGain/Basic` | 35 | Weighted Differential Entropy, Information Gain, and Gaussian Kernel Asymptotics |
| `WeightedInfoGain/MultivariateGaussian` | 30 | Multivariate Gaussian Differential Entropy and Weighted Information Gain |
| `WeightedPerplexity` | 79 | Bounded Surprisal, Weighted Perplexity, and Tail-Mass Lower Bounds |

### Continuity and `L¹`-Stability of Differential Entropy on `(α, ν, m)`-Bounded AC Classes

`PaperLib.InformationTheory.Entropy.Stability.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/Stability/Continuity.lean) · 9 public theorems · 1 definitions · 783 lines

This module formalizes the `(α, ν, m)`-bounded absolutely continuous density class and proves Ghourchian–Gohari–Amini (2017) Theorem 1 (`ghourchian_stability_entropy`), establishing existence of Shannon differential entropy and an explicit quantitative `δ * (c₁ - c₂ * log δ)` continuity bound in total-variation / `L¹` distance `δ = ∫ y, |p y - q y|`.

**Main definitions**

- `PaperLib.InformationTheory.IsBoundedACClass`: the `(α, ν, m)`-bounded absolutely continuous density class on `EuclideanSpace ℝ (Fin d)`.

**Main results**

- `PaperLib.InformationTheory.isBoundedACClass_iff`, `PaperLib.InformationTheory.IsBoundedACClass.isProbabilityDensity`, `PaperLib.InformationTheory.IsBoundedACClass.ae_lt`, `PaperLib.InformationTheory.IsBoundedACClass.integrable_moment`, `PaperLib.InformationTheory.IsBoundedACClass.integral_moment_lt`.
- `PaperLib.InformationTheory.ghourchian_stability_entropy`.
- `PaperLib.InformationTheory.isBoundedACClass_stdGaussian_fin`, `PaperLib.InformationTheory.exists_two_isBoundedACClass`, `PaperLib.InformationTheory.not_isBoundedACClass_cauchy`.

**Literature-linked results**

- *theorem, exact match* — Ghourchian–Gohari–Amini class A(c_1, c_2) of probability densities on ℝ^n uniformly bounded a.e. by e^{c_1} with α-moment bounded by c_2. (1 declaration; Ghourchian, Gohari & Amini 2017)
- *theorem, exact match* — Quantitative total-variation stability bound for differential entropy on the bounded-density finite-moment class A(c_1, c_2). (3 declarations; Ghourchian, Gohari & Amini 2017)

**Sources**: [Michalowicz, Nichols & Bucholtz 2013](https://doi.org/10.1201/b15991), *Handbook of Differential Entropy*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Ghourchian, Gohari & Amini 2017](https://doi.org/10.1109/lcomm.2017.2689770), *Existence and Continuity of Differential Entropy for a Class of Distributions*


### Multivariate Gaussian Entropy, Characteristic-Function Pinsker Bounds, and Additive Channels

`PaperLib.InformationTheory.Entropy.Stability.GaussianVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/Stability/GaussianVector.lean) · 18 public theorems · 0 definitions · 1,037 lines

This module establishes the core multivariate Gaussian differential entropy and mutual information identities underlying entropy stability and soft-doubling arguments:

1. **Multivariate Gaussian differential entropy**: integrability of `p * log ∘ p` and exact closed form `shannonDiffEntropy (multivariateGaussianPDFReal m Q) = (1 / 2) * log ((2πe)^d * det Q)` for any positive-definite covariance matrix `Q`.
2. **Pinsker-to-characteristic-function bounds**: total-variation control of bounded Bochner integrals, exact `L¹` density formula for `etvDist` between two density-presented measures (and between a joint density and the product of its marginal densities), and the Pinsker-to-`charFun` inequality in both unconditional `ℝ≥0∞` and guarded `ℝ` forms.
3. **Additive Gaussian channel mutual information and entropy monotonicity**: integrability of `p_Y * log ∘ p_Y` for `Y = X + Z` with `X ∈ L²` independent of `Z ~ N(0, Q_Z)` (`Q_Z > 0`), the identity `I(X; X + Z) = h(X + Z) - h(Z)`, convolution differential-entropy monotonicity `shannonDiffEntropy_conv_ge_left` via Jensen's inequality on `t ↦ t * log t`, and noise-addition mutual-information contraction `mutualInfoRV_add_noise_le`.

**Main results**

- `PaperLib.InformationTheory.isProbabilityDensity_multivariateGaussianPDFReal`, `PaperLib.InformationTheory.integrable_mul_log_multivariateGaussianPDFReal`, `PaperLib.InformationTheory.shannonDiffEntropy_multivariateGaussianPDFReal_fintype`, `PaperLib.InformationTheory.shannonDiffEntropy_multivariateGaussianPDFReal`.
- `PaperLib.InformationTheory.norm_integral_sub_integral_le_mul_etvDist`, `PaperLib.InformationTheory.etvDist_withDensity_ofReal_eq_integral_abs_sub`, `PaperLib.InformationTheory.etvDist_prod_density_eq_integral_abs_sub`, `PaperLib.InformationTheory.etvDist_prod_volume_eq_integral_abs_sub`, `PaperLib.InformationTheory.norm_charFun_sub_mul_le_etvDist`, `PaperLib.InformationTheory.ofReal_sq_norm_charFun_sub_mul_le_two_mul_mutualInfo`, `PaperLib.InformationTheory.norm_charFun_sub_mul_le_sqrt_two_mul_mutualInfo`.
- `PaperLib.InformationTheory.isProbabilityDensity_integral_sub`, `PaperLib.InformationTheory.integrable_mul_log_conv_multivariateGaussianPDFReal`, `PaperLib.InformationTheory.mutualInfoRV_add_gaussian_eq_shannonDiffEntropy_sub`, `PaperLib.InformationTheory.shannonDiffEntropy_add_gaussian_ge`, `PaperLib.InformationTheory.shannonDiffEntropy_conv_ge_left`, `PaperLib.InformationTheory.mutualInfoRV_add_noise_le_of_indepFun`, `PaperLib.InformationTheory.mutualInfoRV_add_noise_le`.

**Literature-linked results**

- *theorem, exact match* — Multivariate Gaussian differential entropy (n/2) log(2πe σ^2), Pinsker characteristic-function independence bound via mutual information, convolution monotonicity of differential entropy, and data processing under independent additive noise. (5 declarations; Cover & Thomas 2006)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*


### Integral Convex-Hull Membership, Fenchel–Eggleston–Bunt Theorem, and the Support Lemma

`PaperLib.InformationTheory.Entropy.Stability.SupportLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/Stability/SupportLemma.lean) · 6 public theorems · 0 definitions · 670 lines

This module establishes the finite-dimensional Carathéodory / Fenchel–Eggleston–Bunt representation theory for expectations on connected families of distributions:

1. **Integral convex-hull membership** (`integral_mem_convexHull_of_mem`): for any probability measure `μ` on `Ω`, any finite-dimensional real normed space `E`, and any `μ`-integrable map `Φ : Ω → E` taking values almost surely in an arbitrary (not necessarily closed or bounded) subset `S : Set E`, the Bochner integral `∫ ω, Φ ω ∂μ` belongs to `convexHull ℝ S`.
2. **Fenchel–Eggleston–Bunt connected Carathéodory theorem** (`exists_finset_card_le_finrank_mem_convexHull_of_isConnected`): if `0 < Module.finrank ℝ E`, `A : Set E` is connected, and `x ∈ convexHull ℝ A`, then `x` lies in the convex hull of a finite subset `s ⊆ A` of cardinality at most `Module.finrank ℝ E` (saving one point over the general `dim + 1` Carathéodory bound).
3. **Support Lemma** (`exists_fin_support_eq_integral_of_isConnected`): for finite-dimensional `E` of dimension `D > 0`, a connected image `Φ '' F ⊆ E`, and a probability measure `μ` on `Ω` with `κ ω ∈ F` almost surely and integrable `ω ↦ Φ (κ ω)`, there exist probability weights `p : Fin D → ℝ` (`0 ≤ p i`, `∑ i, p i = 1`) and points `x : Fin D → F` such that `∑ i, p i • Φ (x i) = ∫ ω, Φ (κ ω) ∂μ`.

**Main results**

- `PaperLib.InformationTheory.integral_mem_convexHull_of_mem`.
- `PaperLib.InformationTheory.exists_finset_card_le_finrank_mem_convexHull_of_isConnected`.
- `PaperLib.InformationTheory.exists_fin_support_eq_integral_of_isConnected`, `PaperLib.InformationTheory.exists_fin_support_eq_integral_of_isConnected_range`.
- `PaperLib.InformationTheory.exists_connected_caratheodory_two`, `PaperLib.InformationTheory.exists_disconnected_not_card_le_finrank_mem_convexHull`.

**Literature-linked results**

- *theorem, exact match* — Fenchel–Eggleston–Bunt theorem: every point in the convex hull of a connected subset of an n-dimensional real vector space is a convex combination of at most n points (sharpening Carathéodory's n + 1 bound). (2 declarations; Eggleston 1958)
- *theorem, exact match* — Ahlswede–Körner Support Lemma: any expectation ∫ φ dμ of a map with connected image in an m-dimensional space matches a finitely supported probability measure on at most m points. (2 declarations; Ahlswede & Körner 1975)

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Eggleston 1958](https://doi.org/10.1017/cbo9780511566172), *Convexity*; [Ahlswede & Körner 1975](https://doi.org/10.1109/tit.1975.1055469), *Source coding with side information and a converse for degraded broadcast channels*


### Empirical Types, Strong Typicality, Type-Class Bounds, and Hamming Volume Asymptotics

`PaperLib.InformationTheory.Entropy.StrongTypicality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/StrongTypicality.lean) · 52 public theorems · 6 definitions · 1,450 lines

Flags: 1 formalization caveat

Empirical types, Csiszár–Körner strongly typical sets, Chebyshev concentration, Sanov method-of-types upper/lower bounds (including conditional fiber quantization), KL continuity, and Hamming volume asymptotics.

**Main declarations**

- `InformationTheory.empiricalTypePMF`, `InformationTheory.empiricalTypeClass`, `InformationTheory.condEmpiricalTypeClass`, `InformationTheory.strongTypicalFinset`.
- `InformationTheory.sum_notMem_strongTypicalFinset_le`, `InformationTheory.sum_mem_filter_pi_le`, `InformationTheory.exists_typeClass_strongTypical_pi_ge`, `InformationTheory.exists_condTypeClass_strongTypical_pi_ge`.
- `InformationTheory.continuousOn_discreteKLDiv_left`, `InformationTheory.tendsto_sInf_discreteKLDiv_closed`, `InformationTheory.card_hammingNorm_le`, `InformationTheory.tendsto_log_card_hammingNorm_div`.

**Literature-linked results**

- *theorem, exact match* — Exact polynomial-prefactor type-class probability bounds, exponential concentration of strong typicality, finite-alphabet Sanov large-deviation limit, and q-ary Hamming-ball volume exponent. (5 declarations; Csiszár & Körner 2011)

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Strong Typicality, Log-Likelihood Bounds, Concentration, and Random Covering

`PaperLib.InformationTheory.Entropy.StrongTypicalityCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/StrongTypicalityCovering.lean) · 30 public theorems · 7 definitions · 1,034 lines

Flags: 3 formalization caveats

Paper-independent finite-alphabet tools for channel coding and random covering under standard Lean axioms:

1. **Strong typicality sets**: `[Fintype]`-free `Set` formulation `strongTypicalSet` (matching the canonical `Finset` carrier `strongTypicalFinset` for all finite alphabets and `1 ≤ n` via `mem_strongTypicalSet_iff_mem_strongTypicalFinset`), monotonicity, pushforward (`strongTypicalSet_map`), and equivalence invariance (`strongTypicalSet_comp_equiv`).
2. **Conditional channel extraction**: `condChannelOfPMF` and its product rule `condChannelOfPMF_mul_snd`.
3. **Log-product likelihood bounds**: two-sided base-`2` exponential bounds on `strongTypicalSet` for `dmcExtend` (`dmcExtend_toReal_bounds_of_mem_strongTypicalSet`) and `PMF.pi` (`pmf_pi_toReal_bounds_of_mem_strongTypicalSet`).
4. **Change-of-measure packing bound**: `sum_dmcExtend_strongTypicalSet_le`.
5. **Finite Chernoff--Hoeffding concentration on `PMF.pi`**: `hoeffdingRate`, `pi_abs_sum_sub_mean_ge_le_exp`, `pi_not_mem_strongTypicalSet_le_exp`, and `dmcExtend_not_mem_strongTypicalSet_le_exp`.
6. **First-match random covering selector and leave-one-out coupling**: `firstMatchIdx`, `firstMatchIdxSkip`, `sum_pi_firstMatchIdx_mul_le`, and `sum_pi_forall_notMem_eq`.

**Public declarations** (extracted from source; the module docstring lists none)

`strongTypicalSet`, `mem_strongTypicalSet_iff`, `mem_strongTypicalSet_iff_mem_strongTypicalFinset`, `strongTypicalSet_mono`, `strongTypicalSet_map`, `strongTypicalSet_comp_equiv`, `condChannelOfPMF`, `condChannelOfPMF_apply_of_ne_zero`, `condChannelOfPMF_mul_snd`, `condLogConst`, `condLogConst_nonneg`, `marginalLogConst`, `marginalLogConst_nonneg`, `dmcExtend_toReal_bounds_of_mem_strongTypicalSet`, `pmf_pi_toReal_bounds_of_mem_strongTypicalSet`, `sum_dmcExtend_strongTypicalSet_le`, `hoeffdingRate`, `pi_abs_sum_sub_mean_ge_le_exp`, `pi_not_mem_strongTypicalSet_le_exp`, `dmcExtend_not_mem_strongTypicalSet_le_exp`, `firstMatchIdx`, `firstMatchIdx_spec`, `firstMatchIdx_eq_iff`, `firstMatchIdxSkip`, `firstMatchIdxSkip_ne`, `firstMatchIdxSkip_congr`, `firstMatchIdx_eq_firstMatchIdxSkip`, `sum_pi_firstMatchIdx_mul_le`, `sum_pi_forall_notMem_eq`

**Literature-linked results**

- *theorem, exact match* — Two-sided Hoeffding exponential concentration for bounded i.i.d. sums and atypicality probability bounds. (3 declarations; Hoeffding 1963)
- *theorem, close match* — Strong-typicality likelihood-sandwich bounds on memoryless channels and double-exponential/covering identities for random codebook matching. (4 declarations; El Gamal & Kim 2011)

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Convolution Monotonicity and Submodularity of Differential Entropy

`PaperLib.InformationTheory.Entropy.Submodularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/Submodularity.lean) · 14 public theorems · 2 definitions · 1,322 lines

Convolution monotonicity and Madiman's differential entropy submodularity inequality for Shannon differential entropy (`shannonDiffEntropy`) on finite-dimensional real inner product spaces `E`, proved under standard Lean axioms.

**Main declarations**

- `shannonDiffEntropy_congr_ae`: a.e. invariance of `shannonDiffEntropy`.
- `densityConv_comm`, `densityConv_assoc_ae`: commutativity and a.e. associativity of Euclidean density convolution `densityConv`.
- `densityConv_isotropicGaussianPDF`: exact convolution law `densityConv (isotropicGaussianPDF σ₁) (isotropicGaussianPDF σ₂) =` `isotropicGaussianPDF (σ₁ + σ₂)`.
- `shannonDiffEntropy_le_convMeasure`: convolution monotonicity `shannonDiffEntropy f ≤ shannonDiffEntropy (fun x ↦ ∫ y, f (x - y) ∂ν)` for a probability density `f` and probability measure `ν`.
- `shannonDiffEntropy_le_densityConv_right`, `shannonDiffEntropy_le_densityConv_left`: density convolution monotonicity `shannonDiffEntropy f ≤ shannonDiffEntropy (densityConv f g)` and `shannonDiffEntropy g ≤ shannonDiffEntropy (densityConv f g)`.
- `shannonDiffEntropy_submodularity`: Madiman's differential entropy submodularity inequality `shannonDiffEntropy (densityConv (densityConv p₁ p₂) p₃) + shannonDiffEntropy p₁ ≤` `shannonDiffEntropy (densityConv p₁ p₂) + shannonDiffEntropy (densityConv p₁ p₃)`.
- `integrable_mul_log_of_gaussianBound`, `densityConv_gaussianBound`, `shannonDiffEntropy_submodularity_of_gaussianBound`: automatic entropy integrability and submodularity for probability densities dominated by a Gaussian envelope `C * exp (-ε * ‖x‖^2)`.
- `shannonDiffEntropy_submodularity_iIndepFun`, `shannonDiffEntropy_submodularity_iIndepFun_of_gaussianBound`: formulations for three mutually independent `E`-valued random variables `X₁, X₂, X₃` whose laws have Lebesgue probability densities.
- `shannonDiffEntropy_submodularity_isotropicGaussianPDF_lt`: strict-inequality witness for three isotropic Gaussian densities in positive dimension.

**Literature-linked results**

- *theorem, exact match* — Madiman's submodularity of differential entropy for independent sums: h(X_1 + X_2 + X_3) + h(X_2) ≤ h(X_1 + X_2) + h(X_2 + X_3). (4 declarations; Madiman 2008)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Bakry, Gentil & Ledoux 2014](https://doi.org/10.1007/978-3-319-00227-9), *Analysis and Geometry of Markov Diffusion Operators*; [Madiman 2008](https://doi.org/10.1109/itw.2008.4578674), *On the entropy of sums*


### Leave-One-Out Entropy and Fisher Information Monotonicity

`PaperLib.InformationTheory.Entropy.SumEntropyMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/SumEntropyMonotonicity.lean) · 17 public theorems · 0 definitions · 1,271 lines

This module establishes unconditional convolution monotonicity of discrete Shannon entropy on arbitrary groups, exact preservation of discrete Shannon entropy on `ℤ` under independent uniform `(0, 1]` smoothing, the Efron–Stein / leave-one-out `L²` inequality for functions of independent random variables, the Shlyakhtenko / Artstein–Ball–Barthe–Naor leave-one-out monotonicity of location Fisher information for sums of i.i.d. real random variables, right-continuity of Gaussian-smoothed differential entropy at zero variance without assuming a score, and the Artstein–Ball–Barthe–Naor (2004) monotonicity of normalized-sum differential entropy `h((X₁ + ⋯ + Xₙ) / √n) ≤ h((X₁ + ⋯ + X_{n+1}) / √(n + 1))` (see Artstein–Ball–Barthe–Naor 2004, Madiman–Barron 2007, and Barron 1986).

**Main declarations**

- `InformationTheory.pmfShannonEntropy_le_addConv_left`, `InformationTheory.pmfShannonEntropy_le_addConv_right`, `InformationTheory.pmfShannonEntropy_le_subConv_left`, `InformationTheory.pmfShannonEntropy_le_subConv_right`, `InformationTheory.pmfEntropy_le_addConv_left`, `InformationTheory.pmfEntropy_le_addConv_right`, `InformationTheory.pmfEntropy_le_subConv_left`, `InformationTheory.pmfEntropy_le_subConv_right`: unconditional discrete Shannon entropy monotonicity under group addition and difference convolution without finite-support hypotheses.
- `InformationTheory.diffEntropy_add_uniformMeasure_zero_one_eq_pmfShannonEntropy`, `InformationTheory.diffEntropy_conv_uniformMeasure_zero_one_eq_pmfEntropy`: exact identification of Lebesgue differential entropy of a `ℤ`-valued `PMF` convolved with `uniformMeasure 0 1` and its discrete Shannon entropy.
- `InformationTheory.integral_sum_sq_le_leaveOneOut`: Efron–Stein / leave-one-out `L²` inequality on finite product probability spaces.
- `InformationTheory.mul_locationFisherInfo_piMeasureConv_succ_le`, `InformationTheory.locationFisherInfo_piMeasureConv_div_sqrt_succ_le`, `InformationTheory.locationFisherInfo_piMeasureConv_div_sqrt_le_of_le`: leave-one-out Fisher information monotonicity for i.i.d. convolutions and normalized sums.
- `InformationTheory.tendsto_toReal_diffEntropy_conv_gaussianReal_of_ne_bot`, `InformationTheory.diffEntropy_div_sqrt_le_succ`, `InformationTheory.diffEntropy_div_sqrt_le_of_le`: right-continuity of Gaussian-smoothed differential entropy at `0⁺` and the Artstein–Ball–Barthe–Naor differential entropy monotonicity theorem.

**Literature-linked results**

- *theorem, exact match* — Artstein–Ball–Barthe–Naor solution of Shannon's monotonicity problem: Fisher information decreases and differential entropy increases along standardized i.i.d. sums S_n / √n. (4 declarations; Artstein, Ball, Barthe & Naor 2004)
- *theorem, exact match* — Leave-one-out Fisher-information projection bound and discrete-to-continuous uniform-dither identity h(X + U_{[0,1]}) = H(X). (3 declarations; Madiman & Barron 2007)
- *theorem, exact match* — Efron–Stein / variance-projection L^2 contraction inequality for conditional expectations of leave-one-out sums. (1 declaration; Efron & Stein 1981)
- *theorem, close match* — Continuity of differential entropy along vanishing Gaussian smoothing. (1 declaration; Barron 1986)

**Sources**: [Bakry, Gentil & Ledoux 2014](https://doi.org/10.1007/978-3-319-00227-9), *Analysis and Geometry of Markov Diffusion Operators*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Artstein, Ball, Barthe & Naor 2004](https://doi.org/10.1090/s0894-0347-04-00459-x), *Solution of Shannon’s problem on the monotonicity of entropy*; [Madiman & Barron 2007](https://doi.org/10.1109/tit.2007.899484), *Generalized Entropy Power Inequalities and Monotonicity Properties of Information*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Barron 1986](https://doi.org/10.1214/aop/1176992632), *Entropy and the Central Limit Theorem*


### System Integrated Information and Directional Partitions

`PaperLib.InformationTheory.Entropy.SystemIntegratedInfo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/SystemIntegratedInfo.lean) · 75 public theorems · 23 definitions · 1,457 lines

Flags: 3 formalization caveats

Directional system partitions, partitioned cause and effect repertoires, minimum-information partition normalization, and system integrated information $\varphi_s$ for finite binary substrates (Albantakis et al., *PLOS Comput. Biol.* 19(10) (2023), e1011465, Eqs. 19--26):

1. **Directional system partitions**: `InformationTheory.BlockCutMode` (`inputs`, `outputs`, `both`), `InformationTheory.SystemPartition`, `SystemPartition.blockOf`, `SystemPartition.cutSet`, `SystemPartition.cutCount`, `SystemPartition.cutCount_le_card_mul_pred`, `SystemPartition.ofTwoBlocks`, and `SystemPartition.ofThreeBlocks`.
2. **Partitioned repertoires**: `InformationTheory.unitCutSet`, `InformationTheory.sysPartUnitTpm`, `sysEffectRep`, `sysPartEffectRep`, `sysPhiEffect`, `sysCauseLikelihood`, `sysPartCauseLikelihood`, `sysCauseRep`, `sysPartCauseRep`, `sysPhiCause`, and `sysPhiPart`, together with unconditional nonnegativity (`sysPhiEffect_nonneg`, `sysPhiCause_nonneg`, `sysPhiPart_nonneg`).
3. **System integrated information and complexes**: `InformationTheory.sysPhi`, `InformationTheory.IsComplex`, `sysPhi_eq_zero_of_card_le_one`, `sysPhi_nonneg`, `sysPhi_le_of_witness`, and `four_le_sysPhi_of_floors`.
4. **Deterministic $\mathbb{F}_2$-affine closed forms**: `InformationTheory.cutLinearMap`, `InformationTheory.uncutUnits`, `InformationTheory.uncutLinearMap`, `sysPhiEffect_ofDeterministic`, and `sysPhiCause_ofDeterministic`.
5. **Benchmark witnesses**: `InformationTheory.threeUnit_twoBlock_vs_threeBlock_cutCount_witness` and `InformationTheory.twoUnit_copy_sysPhi_witness`.

**Main declarations**

- `InformationTheory.BlockCutMode`, `InformationTheory.instFintypeBlockCutMode`, `InformationTheory.BlockCutMode.univ_eq`, `InformationTheory.BlockCutMode.card`.
- `InformationTheory.SystemPartition`, `InformationTheory.SystemPartition.ext`, `InformationTheory.instDecidableEqSystemPartition`, `InformationTheory.instFintypeSystemPartition`, `InformationTheory.SystemPartition.blockOf`, `InformationTheory.SystemPartition.cutSet`, `InformationTheory.SystemPartition.cutSet_subset_sdiff`, `InformationTheory.SystemPartition.notMem_cutSet_self`, `InformationTheory.SystemPartition.cutCount`, `InformationTheory.SystemPartition.cutCount_le_card_mul_pred`, `InformationTheory.SystemPartition.ofTwoBlocks`, `InformationTheory.SystemPartition.cutCount_ofTwoBlocks_inputs_outputs`, `InformationTheory.SystemPartition.cutCount_ofTwoBlocks_outputs_inputs`, `InformationTheory.SystemPartition.ofThreeBlocks`, `InformationTheory.SystemPartition.cutCount_ofThreeBlocks_both_outputs_inputs`.
- `InformationTheory.unitCutSet`, `InformationTheory.sysPartUnitTpm`, `InformationTheory.sysEffectRep`, `InformationTheory.sysPartEffectRep`, `InformationTheory.sysPhiEffect`, `InformationTheory.sysPhiEffect_nonneg`, `InformationTheory.sysCauseLikelihood`, `InformationTheory.sysPartCauseLikelihood`, `InformationTheory.sysCauseRep`, `InformationTheory.sysPartCauseRep`, `InformationTheory.sysPhiCause`, `InformationTheory.sysPhiCause_nonneg`, `InformationTheory.sysPhiPart`, `InformationTheory.sysPhiPart_nonneg`.
- `InformationTheory.sysPhi`, `InformationTheory.sysPhi_eq_zero_of_card_le_one`, `InformationTheory.sysPhi_nonneg`, `InformationTheory.sysPhi_le_of_witness`, `InformationTheory.four_le_sysPhi_of_floors`, `InformationTheory.IsComplex`.
- `InformationTheory.cutLinearMap`, `InformationTheory.uncutUnits`, `InformationTheory.uncutLinearMap`, `InformationTheory.sysPhiEffect_ofDeterministic`, `InformationTheory.sysPhiCause_ofDeterministic`, `InformationTheory.sysPhiCause_ofDeterministic_of_not_exists`.
- `InformationTheory.threeUnit_twoBlock_vs_threeBlock_cutCount_witness`, `InformationTheory.twoUnit_copy_sysPhi_witness`.

**Literature-linked results**

- *theorem, close match* — Normalization of intact and partitioned system repertoires, nonnegativity of system integrated information φ_s, and exact φ_s = 1 evaluation on the two-unit COPY network. (4 declarations; Albantakis, Barbosa, Findlay et al. 2023)
- *theorem, close match* — Cut-edge counting bounds, GF(2) linear cut-rank analysis, and analytical lower bounds for system integrated information φ_s. (3 declarations; Zaeemzadeh & Tononi 2024)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Albantakis, Barbosa, Findlay et al. 2023](https://doi.org/10.1371/journal.pcbi.1011465), *Integrated information theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms*; [Zaeemzadeh & Tononi 2024](https://doi.org/10.1371/journal.pcbi.1012323), *Upper bounds for integrated information*


### Total Correlation, Dual Total Correlation, and Watanabe–Han Inequality

`PaperLib.InformationTheory.Entropy.TotalCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/TotalCorrelation.lean) · 48 public theorems · 11 definitions · 1,269 lines

Watanabe's total correlation (multi-information), Han's dual total correlation (binding information), their abstract polymatroid formulations and Watanabe–Han comparison inequality $TC(S) \le (|S| - 1)\,DTC(S)$, exact Kullback–Leibler divergence bridges to `InformationTheory.multiInfo` and `ProbabilityTheory.prodPMF`, conditional total and dual total correlations with Shannon fiber-grouping decompositions, and explicit witnesses on `Fin 3 → Bool`.

**Main declarations**

- `InformationTheory.polymatroidTC`, `InformationTheory.polymatroidDTC`, `InformationTheory.IsPolymatroidRank.polymatroidTC_nonneg`, `InformationTheory.IsPolymatroidRank.polymatroidDTC_nonneg`, `InformationTheory.IsPolymatroidRank.polymatroidTC_le_pred_mul_polymatroidDTC`.
- `InformationTheory.totalCorrelationReal`, `InformationTheory.dualTotalCorrelationReal`, `InformationTheory.totalCorrelationRVReal`, `InformationTheory.dualTotalCorrelationRVReal`, `InformationTheory.pmfTotalCorrelationReal`, `InformationTheory.pmfDualTotalCorrelationReal`, `InformationTheory.totalCorrelationReal_nonneg`, `InformationTheory.dualTotalCorrelationReal_nonneg`, `InformationTheory.totalCorrelationReal_le_pred_mul_dualTotalCorrelationReal`, `InformationTheory.totalCorrelationReal_add_dualTotalCorrelationReal`.
- `InformationTheory.toReal_multiInfo_eq_totalCorrelationReal`, `InformationTheory.ofReal_totalCorrelationReal_eq_multiInfo`, `InformationTheory.klDiv_prodPMF_eq_ofReal_pmfTotalCorrelationReal_add_sum`, `InformationTheory.klDiv_prodPMF_eval_eq_ofReal_pmfTotalCorrelationReal`.
- `InformationTheory.condTotalCorrelationReal`, `InformationTheory.condDualTotalCorrelationReal`, `InformationTheory.isPolymatroidRank_condSubsetEntropyReal`, `InformationTheory.condTotalCorrelationReal_nonneg`, `InformationTheory.condDualTotalCorrelationReal_nonneg`, `InformationTheory.condTotalCorrelationReal_le_pred_mul_condDualTotalCorrelationReal`, `InformationTheory.condTotalCorrelationReal_pmf_eq_sum_fiber`, `InformationTheory.condDualTotalCorrelationReal_pmf_eq_sum_fiber`.
- `InformationTheory.pmfShannonEntropyReal_uniform_of_inj`, `InformationTheory.exists_fin_three_bool_totalCorrelation_pos_and_zero`.

**Literature-linked results**

- *theorem, exact match* — Nonnegativity of total correlation and identity with the Kullback–Leibler divergence from the joint distribution to the product of marginals. (2 declarations; Watanabe 1960)
- *theorem, exact match* — Nonnegativity of dual total correlation and Han's sharp inequality C(X) ≤ (|V| - 1) B(X). (3 declarations; Han 1978)

**Sources**: Yeung 2008, *Information Theory and Network Coding*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Watanabe 1960](https://doi.org/10.1147/rd.41.0066), *Information Theoretical Analysis of Multivariate Correlation*; [Han 1978](https://doi.org/10.1016/s0019-9958(78)90275-9), *Nonnegative entropy measures of multivariate symmetric correlations*


### Discrete Shannon Entropy, Markov Entropy Rate, Tsallis Entropy, and Submodular Composition

`PaperLib.InformationTheory.Entropy.Tsallis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/Tsallis.lean) · 63 public theorems · 3 definitions · 759 lines

Natural-base discrete Shannon entropy on finite real distributions (`ProbabilityTheory.IsProbDist`), stationary Markov entropy rate, Tsallis entropy $H_q(\nu)$ of arbitrary real order $q \in \mathbb{R}$, continuity at the Shannon limit $q = 1$, bridge to the bit-normalized Havrda–Charvát–Daróczy entropy of degree $\alpha$, strict convexity/concavity and sharp uniform extremal characterizations across all order regimes, and Bach's submodularity/supermodularity rule for concave/convex compositions with nonnegative modular set functions.

**Main declarations**

- `finiteShannonEntropy`, `ProbabilityTheory.IsProbDist.finiteShannonEntropy_eq_pmfShannonEntropyReal`, `finiteShannonEntropy_nonneg`, `finiteShannonEntropy_le_log_card`, `finiteShannonEntropy_eq_log_card_iff`.
- `markovEntropyRate`, `markovEntropyRate_nonneg`, `markovEntropyRate_stationaryProj`, `markovEntropyRate_le_finiteShannonEntropy`.
- `tsallisEntropy`, `tsallisEntropy_one`, `tsallisEntropy_of_ne_one`, `tsallisEntropy_zero`, `tsallisEntropy_comp_equiv`, `one_sub_mul_tsallisEntropy`, `sub_one_mul_tsallisEntropy_two_sub`, `tendsto_tsallisEntropy_one`, `tendsto_powerSum_sub_one_div_sub_one`, `tsallisEntropy_eq_mul_degreeAlphaEntropy`.
- `strictConvexOn_tsallisEntropy_of_neg`, `strictConcaveOn_tsallisEntropy_of_pos_lt_one`, `strictConcaveOn_tsallisEntropy_of_one_lt`, `card_rpow_one_sub_le_sum_rpow`, `sum_rpow_eq_card_rpow_one_sub_iff`, `le_tsallisEntropy_of_neg`, `tsallisEntropy_eq_uniform_of_neg_iff`, `tsallisEntropy_nonneg`, `tsallisEntropy_le_uniform_of_lt_one`, `tsallisEntropy_eq_uniform_of_lt_one_iff`, `tsallisEntropy_le_uniform_of_one_lt`, `tsallisEntropy_eq_uniform_of_one_lt_iff`.
- `isSubmodular_comp_sum_of_concaveOn`, `isSubmodular_neg_comp_sum_of_convexOn`, `comp_sum_le_union_add_inter_of_convexOn`.

**Literature-linked results**

- *theorem, exact match* — Continuity of Tsallis entropy at q → 1, strict concavity for q > 0 (and strict convexity for q &lt; 0), and unique maximization at the uniform distribution for all q > 0. (6 declarations; Tsallis 1988)
- *theorem, exact match* — Scalar proportionality between Tsallis entropy S_q and Havrda–Charvát–Daróczy structural entropy of degree α = q. (2 declarations; Daróczy 1970)
- *theorem, exact match* — Submodularity of set functions s ↦ φ(∑_{x ∈ s} w(x)) composed from concave scalar profiles on nonnegative modular weights. (2 declarations; Bach 2013)

**Sources**: [Klir & Wierman 1998](https://openalex.org/W1600047650), *Uncertainty-Based Information: Elements of Generalized Information Theory*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Tsallis 1988](https://doi.org/10.1007/bf01016429), *Possible generalization of Boltzmann-Gibbs statistics*; [Daróczy 1970](https://doi.org/10.1016/s0019-9958(70)80040-7), *Generalized information functions*; [Bach 2013](https://doi.org/10.1561/2200000039), *Learning with Submodular Functions: A Convex Optimization Perspective*


### Product Tsallis Entropy, Multipartite Subadditivity, and Integral Jensen Inequality

`PaperLib.InformationTheory.Entropy.TsallisSubadditivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/TsallisSubadditivity.lean) · 7 public theorems · 2 definitions · 649 lines

Product Shannon and Tsallis entropy formulas on finite product spaces (`finiteShannonEntropy_pi`, `tsallisEntropy_pi`, `tsallisEntropy_pi_const`), bipartite and multipartite joint subadditivity $H_q(\pi) \le \sum_i H_q(\pi_i)$ for $q \ge 1$ (`tsallisEntropy_pair_le_add`, `tsallisEntropy_pi_marginal_le_sum`), an explicit counterexample at $q = 1/2$ demonstrating failure of subadditivity for $0 < q < 1$ (`exists_tsallisEntropy_pair_gt_add_of_lt_one`), and the Bochner-integral Jensen inequality for Markov kernels on probability spaces across all $q > 0$ (`integral_tsallisEntropy_le_tsallisEntropy_integral`). All results are proved under standard Lean axioms.

**Main results**

- `InformationTheory.finiteShannonEntropy_pi`, `InformationTheory.tsallisEntropy_pi`, `InformationTheory.tsallisEntropy_pi_const`: tensorization and product formulas for Shannon and Tsallis entropies on finite product distributions.
- `InformationTheory.tsallisEntropy_pair_le_add`, `InformationTheory.tsallisEntropy_pi_marginal_le_sum`, `InformationTheory.exists_tsallisEntropy_pair_gt_add_of_lt_one`: bipartite and multipartite joint subadditivity for $q \ge 1$ and counterexample for $0 < q < 1$.
- `InformationTheory.integral_tsallisEntropy_le_tsallisEntropy_integral`: Bochner-integral Jensen inequality for conditional probability kernels across all $q > 0$.

**Literature-linked results**

- *theorem, exact match* — Furuichi's subadditivity theorem S_q(X_1,...,X_n) ≤ ∑ S_q(X_i) for q ≥ 1, superadditive product counterexample for 0 &lt; q &lt; 1, and Jensen mixture concavity. (5 declarations; Furuichi 2006)

**Sources**: [Tsallis 2009](https://doi.org/10.1007/978-0-387-85359-8), *Introduction to Nonextensive Statistical Mechanics: Approaching a Complex World*; [Klir & Wierman 1998](https://openalex.org/W1600047650), *Uncertainty-Based Information: Elements of Generalized Information Theory*; [Furuichi 2006](https://doi.org/10.1063/1.2165744), *Information theoretical properties of Tsallis entropies*


### Base-$D$ Conditional Entropy, Weakly and Jointly Typical Sets, and AEP Bounds

`PaperLib.InformationTheory.Entropy.TypicalSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/TypicalSet.lean) · 35 public theorems · 5 definitions · 755 lines

Base-$D$ conditional Shannon entropy for finite-alphabet joint probability mass functions, upper and weakly $\delta$-typical sequence sets for i.i.d.\ product laws, cardinality upper bounds, exponential asymptotic equipartition concentration, jointly $\delta$-typical pairs, and conditional typical slice cardinality bounds, all proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.pmfCondEntropyBase`: base-$D$ conditional Shannon entropy $H_D(X \mid Y) = H_D(q) - H_D(q_Y)$ for a joint PMF `q : PMF (X × Y)`.
- `PaperLib.InformationTheory.upperTypicalSet`: upper $\delta$-typical sequence set $\{x \in X^n : 2^{-n(H_2(p) + \delta)} \le p^{\otimes n}(x)\}$.
- `PaperLib.InformationTheory.weakTypicalSet`: weakly $\delta$-typical sequence set $\{x \in X^n : 2^{-n(H_2(p) + \delta)} \le p^{\otimes n}(x) \le 2^{-n(H_2(p) - \delta)}\}$.
- `PaperLib.InformationTheory.jointTypicalSet`: jointly $\delta$-typical sequence pairs `(x, y)` whose paired sequence and marginals are weakly $\delta$-typical.
- `PaperLib.InformationTheory.condTypicalSlice`: conditional $\delta$-typical slice $\{x \in X^n : (x, y) \in A_\delta^{(n)}(q)\}$ above `y : Fin n → Y`.

**Main results**

- `PaperLib.InformationTheory.pmfCondEntropyBase_eq_condEntropyReal_div_log`, `PaperLib.InformationTheory.pmfCondEntropyBase_nonneg`, `PaperLib.InformationTheory.pmfCondEntropyBase_le_fst`, `PaperLib.InformationTheory.pmfCondEntropyBase_pure`, `PaperLib.InformationTheory.pmfCondEntropyBase_channelJointPMF_const`, `PaperLib.InformationTheory.channelMutualInfo_eq_sub_pmfCondEntropyBase`, `PaperLib.InformationTheory.pmfCondEntropyBase_eq_zero_iff`: nonnegativity, conditioning bound, chain-rule channel mutual information identity, and deterministic characterization.
- `PaperLib.InformationTheory.card_upperTypicalSet_le`, `PaperLib.InformationTheory.card_weakTypicalSet_le`, `PaperLib.InformationTheory.exists_exp_bound_weakTypicalSet_compl`, `PaperLib.InformationTheory.tendsto_weakTypicalSet_compl_prob_zero`, `PaperLib.InformationTheory.tendsto_upperTypicalSet_compl_prob_zero`: cardinality bounds and exponential asymptotic equipartition concentration.
- `PaperLib.InformationTheory.card_condTypicalSlice_le`, `PaperLib.InformationTheory.tendsto_jointTypicalSet_compl_prob_zero`: conditional typical slice cardinality bound and joint AEP probability limit, plus concrete `Bool` evaluations.

**Literature-linked results**

- *theorem, exact match* — Asymptotic Equipartition Property: cardinality upper bounds D^{n(H+ε)} on weakly typical and conditional typical sets and exponential decay of atypicality probability. (5 declarations; Cover & Thomas 2006)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### Empirical Types, Strongly Typical Sets, and Weak-Law Concentration

`PaperLib.InformationTheory.Entropy.Typicality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/Typicality.lean) · 30 public theorems · 4 definitions · 764 lines

Flags: 1 formalization caveat

Discrete empirical frequencies (`InformationTheory.empiricalFreq`) built over occurrence counts `Function.occCount`, Csiszár--Körner $\delta$-strongly typical sets (`InformationTheory.stronglyTypicalSet`) and $\delta$-additively typical sets (`InformationTheory.additiveTypicalSet`), probability-measure concentration under the empirical weak law of large numbers (`InformationTheory.SatisfiesEmpiricalWLLN`), injective coordinate marginalization of finite product probability mass functions (`PMF.map_pi_comp_injective`), and second-moment verification for independent and identically distributed processes.

**Main declarations**

- `PMF.map_pi_comp_injective`: marginalizing `PMF.pi P` along an injective index map yields `PMF.pi (fun i ↦ P (e i))`.
- `PMF.toOuterMeasure_apply_univ`, `PMF.toOuterMeasure_apply_le_one`, `PMF.toOuterMeasure_apply_ne_top`, `PMF.toOuterMeasure_apply_add_compl`, `PMF.toReal_toOuterMeasure_le_one`, `PMF.toReal_toOuterMeasure_compl`, `PMF.toReal_toOuterMeasure_apply_fintype`.
- `InformationTheory.empiricalFreq`, `InformationTheory.stronglyTypicalSet`, `InformationTheory.additiveTypicalSet`, `InformationTheory.occCount_le_of_mem_stronglyTypicalSet`, `InformationTheory.le_occCount_of_mem_stronglyTypicalSet`.
- `InformationTheory.SatisfiesEmpiricalWLLN`, `InformationTheory.tendsto_toOuterMeasure_additiveTypicalSet_one`, `InformationTheory.tendsto_toOuterMeasure_stronglyTypicalSet_one`, `InformationTheory.eventually_toOuterMeasure_stronglyTypicalSet_gt_half`.
- `InformationTheory.satisfiesEmpiricalWLLN_pi_const`, `InformationTheory.tendsto_toOuterMeasure_stronglyTypicalSet_pi_const`, `InformationTheory.exists_bool_stronglyTypicalSet_witness`, `InformationTheory.exists_satisfiesEmpiricalWLLN_not_stronglyTypicalSet`.

**Literature-linked results**

- *theorem, close match* — Convergence of strongly typical set probability to 1 for i.i.d. and WLLN block laws with uniform support-free error, plus counterexample when rare non-support symbols intrude. (4 declarations; Csiszár & Körner 2011)

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*


### Ubriaco Fractional-Order Information Gain and Fractional Entropy

`PaperLib.InformationTheory.Entropy.Ubriaco` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/Ubriaco.lean) · 44 public theorems · 5 definitions · 580 lines

Flags: 2 formalization caveats

This module formalizes the fractional-order information gain function $$I_U^\alpha(p) = (-\log p)^\alpha,$$ its probability elasticity / sensitivity $$\mathcal{E}_\alpha(p) = \left|\frac{d I_U^\alpha(p) / dp}{I_U^\alpha(p) / p}\right| = \frac{\alpha}{-\log p},$$ the scalar Ubriaco entropy kernel $h_U^\alpha(p) = p (-\log p)^\alpha$, and the discrete Ubriaco fractional entropy $$H_U^\alpha(\nu) = \sum_{x \in X} \nu(x) (-\log \nu(x))^\alpha$$ introduced by Ubriaco (2009) for fractional order $\alpha \in [0, 1]$. It establishes the Shannon limit at $\alpha = 1$, order monotonicity of $h_U^\alpha(p)$ across the threshold $p = e^{-1}$, concavity on $[0, 1]$ via second-derivative analysis, uniform upper bounds via Jensen's inequality, and symmetry and peak bounds for binary distributions.

**Main declarations**

- `ubriacoInfoGain`, `ubriacoInfoGain_def`, `ubriacoInfoGain_one`, `ubriacoInfoGain_zero_order`, `ubriacoInfoGain_one_order`, `ubriacoInfoGain_inv_exp_one`, `ubriacoInfoGain_nonneg`, `ubriacoInfoGain_pos`, `ubriacoInfoGain_strictAntiOn`, `ubriacoInfoGain_strictMonoOn_order_of_lt_inv_exp`, `ubriacoInfoGain_strictAntiOn_order_of_inv_exp_lt`.
- `ubriacoInfoGainSensitivity`, `ubriacoInfoGainSensitivity_def`, `hasDerivAt_ubriacoInfoGain`, `ubriacoInfoGainSensitivity_eq`, `ubriacoInfoGainSensitivity_pos`, `ubriacoInfoGainSensitivity_strictMonoOn`.
- `ubriacoEntropyFn`, `ubriacoEntropyFn_def`, `ubriacoEntropyFn_zero`, `ubriacoEntropyFn_one`, `ubriacoEntropyFn_inv_exp_one`, `ubriacoEntropyFn_one_order`, `ubriacoEntropyFn_zero_order`, `ubriacoEntropyFn_nonneg`, `ubriacoEntropyFn_pos`, `ubriacoEntropyFn_strictMonoOn_order_of_lt_inv_exp`, `ubriacoEntropyFn_monoOn_order_of_le_inv_exp`, `ubriacoEntropyFn_strictAntiOn_order_of_inv_exp_lt`, `continuousOn_ubriacoEntropyFn`, `concaveOn_ubriacoEntropyFn`.
- `ubriacoEntropy`, `ubriacoEntropy_def`, `ubriacoEntropy_one`, `ubriacoEntropy_zero_order`, `ubriacoEntropy_zero_order_of_isProbDist`, `ubriacoEntropy_zero`, `ubriacoEntropy_pi_single`, `ubriacoEntropy_comp_equiv`, `ubriacoEntropy_nonneg`, `ubriacoEntropy_eq_zero_iff`, `ubriacoEntropy_uniform`, `ubriacoEntropy_le_uniform`.
- `ubriacoBinaryEntropy`, `ubriacoBinaryEntropy_def`, `ubriacoBinaryEntropy_one_sub`, `ubriacoBinaryEntropy_half`, `ubriacoBinaryEntropy_le_half`, `ubriacoBinaryEntropy_strictAntiOn_order`.

**Literature-linked results**

- *theorem, exact match* — Recovery of Shannon entropy at q = 1, concavity on [0, 1] for 0 ≤ q ≤ 1, nonnegativity, and unique maximization on the uniform distribution. (5 declarations; Ubriaco 2009)

**Sources**: [Tsallis 2009](https://doi.org/10.1007/978-0-387-85359-8), *Introduction to Nonextensive Statistical Mechanics: Approaching a Complex World*; [Klir & Wierman 1998](https://openalex.org/W1600047650), *Uncertainty-Based Information: Elements of Generalized Information Theory*; [Ubriaco 2009](https://doi.org/10.1016/j.physleta.2009.05.026), *Entropies based on fractional calculus*


### $\ell_1$ Uniform Continuity of Discrete Shannon Entropy

`PaperLib.InformationTheory.Entropy.UniformContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/UniformContinuity.lean) · 29 public theorems · 3 definitions · 487 lines

Flags: 2 formalization caveats

Modulus of continuity $\phi_M(t) = t \log(M / t)$ and its right-continuous inverse on $[0, \phi_M(1/2)]$, scalar oscillation of $x \mapsto -x \log x$ on $[0, 1]$, pushforward $\ell_1$ contraction for discrete probability mass functions, the Cover–Thomas $\ell_1$ uniform continuity bound $|H_{\mathbb{R}}(p) - H_{\mathbb{R}}(q)| \le d_1(p, q) \log(|X| / d_1(p, q))$ for $d_1(p, q) \le 1/2$ on `PMF X` and probability measures, $\varepsilon$-$\delta$ continuity, and concrete `Bool` sharpness benchmarks showing strict positivity for $0 < d_1(p, q) \le 1/2$ and failure of the $\phi_{|X|}$ upper bound once $d_1(p, q) > 1/2$.

**Main declarations**

- `entropyModulus`, `entropyModulus_def`, `entropyModulus_zero`, `entropyModulus_eq_mul_log_add_negMulLog`, `entropyModulus_nonneg`, `entropyModulus_pos`, `continuousOn_entropyModulus`, `strictMonoOn_entropyModulus_Icc_div_exp`, `strictMonoOn_entropyModulus_Icc_half`, `strictMonoOn_entropyModulus_Icc_quarter`, `entropyModulus_mono_left`.
- `entropyModulusInv`, `entropyModulusInv_def`, `entropyModulusInv_zero`, `entropyModulusInv_mem_Icc`, `entropyModulus_entropyModulusInv`, `entropyModulusInv_entropyModulus`, `entropyModulusInv_pos`, `strictMonoOn_entropyModulusInv`, `le_entropyModulusInv_iff`.
- `abs_negMulLog_sub_le`, `pmfL1Dist_map_le`.
- `abs_pmfShannonEntropyReal_sub_le`, `abs_pmfShannonEntropyReal_sub_le_mul_log`, `abs_pmfShannonEntropyReal_sub_le_of_le_half`, `abs_pmfShannonEntropyReal_sub_le_of_le_quarter`, `abs_shannonEntropyReal_sub_le`, `exists_pos_forall_abs_pmfShannonEntropyReal_sub_lt`.
- `abs_pmfShannonEntropyReal_sub_self_eq_entropyModulus`, `exists_pmf_bool_abs_entropy_sub_pos`, `exists_pmf_bool_entropyModulus_lt_abs_sub`.

**Literature-linked results**

- *theorem, exact match* — Sharp L^1 continuity bound |H(p) - H(q)| ≤ ‖p - q‖_1 log(|α| / ‖p - q‖_1) for ‖p - q‖_1 ≤ 1/2 and uniform continuity of Shannon entropy on finite alphabets. (4 declarations; Csiszár & Körner 2011)

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Discrete Information Content, Varentropy, and Tensorization

`PaperLib.InformationTheory.Entropy.Varentropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/Varentropy.lean) · 48 public theorems · 6 definitions · 945 lines

Flags: 2 formalization caveats

Discrete information content (surprisal) $-\log \mu(\{x\})$, extended and real-valued varentropy of measures and random variables, invariance and uniform-vanishing laws, two-copy and positive-part log-ratio integral formulas, tensorization on product and finite indexed product measures as well as independent random variables, and relative varentropy with the finite-space Chebyshev reverse-Pinsker KL bound.

**Main declarations**

- `infoContent`, `infoContent_def`, `infoContent_apply`, `evarentropy`, `evarentropy_def`, `varentropy`, `varentropy_def`, `varentropy_eq_toReal_evarentropy`, `varentropy_nonneg`, `evarentropyRV`, `evarentropyRV_def`, `varentropyRV`, `varentropyRV_def`, `varentropyRV_eq_toReal_evarentropyRV`, `varentropyRV_nonneg`.
- `evarentropy_zero`, `varentropy_zero`, `evarentropy_dirac`, `varentropy_dirac`, `evarentropyRV_const`, `varentropyRV_const`, `evarentropy_uniformFintype`, `varentropy_uniformFintype`, `evarentropy_map_equiv`, `varentropy_map_equiv`, `evarentropy_map_equiv_discrete`, `varentropy_map_equiv_discrete`, `evarentropy_eq_evariance_log`, `varentropy_eq_variance_log`.
- `evarentropy_toMeasure_eq_half_lintegral_sub_sq`, `varentropy_toMeasure_eq_half_integral_sub_sq`, `evarentropy_toMeasure_eq_lintegral_log_pos_sq`, `varentropy_toMeasure_eq_integral_log_pos_sq`, `evarentropy_eq_half_lintegral_sub_sq`, `varentropy_eq_half_integral_sub_sq`, `evarentropy_eq_lintegral_log_pos_sq`, `varentropy_eq_integral_log_pos_sq`.
- `infoContent_prod_of_pos`, `evarentropy_prod_ne_top`, `varentropy_prod`, `evarentropy_prod_toMeasure_ne_top`, `varentropy_prod_toMeasure`, `evarentropy_pi_ne_top`, `varentropy_pi`, `evarentropy_pi_toMeasure_ne_top`, `varentropy_pi_toMeasure`, `varentropyRV_prod_of_indepFun`.
- `relVarentropy`, `relVarentropy_def`, `relVarentropy_nonneg`, `relVarentropy_self`, `relVarentropy_uniformFintype`, `kl_le_log_add_sqrt_relVarentropy`, `exists_bool_varentropy_zero_and_pos`.

**Literature-linked results**

- *theorem, exact match* — Vanishing of varentropy on uniform distributions, pairwise log-ratio variance identity, and additivity of varentropy across independent product measures. (5 declarations; Kontoyiannis & Verdú 2014)
- *theorem, close match* — Concentration bound controlling Kullback–Leibler divergence via log-partition ratios and relative varentropy. (1 declaration; Bobkov & Madiman 2011)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Kontoyiannis & Verdú 2014](https://doi.org/10.1109/tit.2013.2291007), *Optimal lossless data compression: non-asymptotics and asymptotics*; [Bobkov & Madiman 2011](https://doi.org/10.1214/10-aop592), *Concentration of the information in data with log-concave distributions*


### Guiașu Weighted Entropy and Weighted-Entropy Regularized Reward Maximization

`PaperLib.InformationTheory.Entropy.WeightedEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/WeightedEntropy.lean) · 18 public theorems · 3 definitions · 866 lines

Guiașu's (1971) weighted entropy on finite probability mass functions (`PMF`), its basic algebraic properties, concavity and strict concavity under mixtures, continuity on the probability simplex, weighted fiber grouping and length-weighted upper bounds, and weighted-entropy regularized expected reward maximization (existence, uniqueness, strict positivity, and first-order reward-gap characterization). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.weightedEntropyReal`: Guiașu's weighted Shannon entropy $H_w(p) = \sum_{a \in \alpha} w(a) (-p(a) \log p(a))$ for a finite type $\alpha$.
- `PaperLib.InformationTheory.weightedEntropyRewardObj`: weighted-entropy regularized expected reward objective $J_{w, r, \beta}(p) = \sum_{a \in \alpha} p(a)\, r(a) + \beta\, H_w(p)$.

**Main results**

- `PaperLib.InformationTheory.weightedEntropyReal_ones`, `PaperLib.InformationTheory.weightedEntropyReal_pure`, `PaperLib.InformationTheory.weightedEntropyReal_const_mul`, `PaperLib.InformationTheory.weightedEntropyReal_nonneg`, `PaperLib.InformationTheory.weightedEntropyReal_eq_zero_iff`: reduction to Shannon entropy, vanishing on point masses, linearity in weights, nonnegativity, and Dirac characterization.
- `PaperLib.InformationTheory.add_mul_weightedEntropyReal_le_mix`, `PaperLib.InformationTheory.add_mul_weightedEntropyReal_lt_mix`, `PaperLib.InformationTheory.continuous_weightedEntropyReal_simplex`: concavity, strict concavity, and continuity on the probability simplex.
- `PaperLib.InformationTheory.weightedEntropyReal_grouping`, `PaperLib.InformationTheory.weightedEntropyReal_inv_len_le`, `PaperLib.InformationTheory.weightedEntropyReal_inv_len_le_log_mul`, `PaperLib.InformationTheory.exists_weightedEntropyReal_inv_len_gt_log_vocab`: weighted fiber grouping identity and sharp inverse-length weighted entropy upper bounds.
- `PaperLib.InformationTheory.weightedEntropyRewardObj_strictConcave_mix`, `PaperLib.InformationTheory.existsUnique_isMax_weightedEntropyRewardObj`, `PaperLib.InformationTheory.isMax_weightedEntropyRewardObj_pos`, `PaperLib.InformationTheory.isMax_weightedEntropyRewardObj_reward_gap`: strict concavity, unique maximizer existence, interior positivity, and first-order reward-gap identity.

**Literature-linked results**

- *theorem, exact match* — Reduction to Shannon entropy at unit weights, nonnegativity, strict concavity on positive weights, and weighted grouping identity. (5 declarations; Guiaşu 1971)
- *theorem, close match* — Upper bounds for inverse-length weighted entropy and unique strictly interior Gibbs-like maximizer of weighted-entropy-regularized linear objectives. (3 declarations; Kelbert, Stuhl & Suhov 2017)

**Sources**: [Klir & Wierman 1998](https://openalex.org/W1600047650), *Uncertainty-Based Information: Elements of Generalized Information Theory*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Guiaşu 1971](https://doi.org/10.1016/0034-4877(71)90002-4), *Weighted entropy*; [Kelbert, Stuhl & Suhov 2017](https://doi.org/10.15559/17-vmsta85), *Weighted entropy: basic inequalities*


### Piecewise-Asymmetric Gaussian Kernel Weighted Information Gain

`PaperLib.InformationTheory.Entropy.WeightedInfoGain.AsymmetricGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/WeightedInfoGain/AsymmetricGaussian.lean) · 45 public theorems · 13 definitions · 1,410 lines

Piecewise-asymmetric Gaussian similarity kernels, normalized asymmetric weights, exact truncated normal mixture decompositions, moment bridges, closed-form asymmetric weighted information gain, reduction to the symmetric quadratic case, and dimensionless location-scale invariance.

**Main definitions**

- Asymmetric kernel and weight: `PaperLib.InformationTheory.asymmGaussianKernel`, `PaperLib.InformationTheory.asymmGaussianWeight`.
- Conjugate parameters and truncated moments: `PaperLib.InformationTheory.mTilde`, `PaperLib.InformationTheory.vTilde`, `PaperLib.InformationTheory.zScore`, `PaperLib.InformationTheory.leftMassCoeff`, `PaperLib.InformationTheory.rightMassCoeff`, `PaperLib.InformationTheory.leftTruncMean`, `PaperLib.InformationTheory.leftTruncVar`, `PaperLib.InformationTheory.rightTruncMean`, `PaperLib.InformationTheory.rightTruncVar`.
- Parameterized and standardized information gain: `PaperLib.InformationTheory.asymmGaussianInfoGain`, `PaperLib.InformationTheory.standardizedAsymmInfoGain`.

**Main results**

- Kernel and weight properties: `PaperLib.InformationTheory.asymmGaussianKernel_def`, `PaperLib.InformationTheory.asymmGaussianKernel_apply`, `PaperLib.InformationTheory.asymmGaussianKernel_pos`, `PaperLib.InformationTheory.asymmGaussianKernel_nonneg`, `PaperLib.InformationTheory.measurable_asymmGaussianKernel`, `PaperLib.InformationTheory.asymmGaussianKernel_self`, `PaperLib.InformationTheory.asymmGaussianWeight_def`, `PaperLib.InformationTheory.asymmGaussianWeight_apply`, `PaperLib.InformationTheory.asymmGaussianWeight_nonneg`, `PaperLib.InformationTheory.measurable_asymmGaussianWeight`, `PaperLib.InformationTheory.asymmGaussianWeight_self`.
- Conjugate parameter and mixture decomposition identities: `PaperLib.InformationTheory.mTilde_def`, `PaperLib.InformationTheory.vTilde_def`, `PaperLib.InformationTheory.coe_vTilde`, `PaperLib.InformationTheory.vTilde_ne_zero`, `PaperLib.InformationTheory.zScore_def`, `PaperLib.InformationTheory.leftMassCoeff_def`, `PaperLib.InformationTheory.leftMassCoeff_pos`, `PaperLib.InformationTheory.rightMassCoeff_def`, `PaperLib.InformationTheory.rightMassCoeff_pos`, `PaperLib.InformationTheory.leftTruncMean_def`, `PaperLib.InformationTheory.leftTruncVar_def`, `PaperLib.InformationTheory.rightTruncMean_def`, `PaperLib.InformationTheory.rightTruncVar_def`, `PaperLib.InformationTheory.integral_asymmGaussianKernel_mul_gaussianPDFReal`, `PaperLib.InformationTheory.integral_asymmGaussianWeight_mul`, `PaperLib.InformationTheory.asymmGaussianWeight_mul_gaussianPDFReal`, `PaperLib.InformationTheory.integral_id_truncatedNormalMeasure_Iic`, `PaperLib.InformationTheory.variance_id_truncatedNormalMeasure_Iic`, `PaperLib.InformationTheory.integral_sub_sq_truncatedNormalMeasure_Iic`, `PaperLib.InformationTheory.integral_id_truncatedNormalMeasure_Ioi`, `PaperLib.InformationTheory.variance_id_truncatedNormalMeasure_Ioi`, `PaperLib.InformationTheory.integral_sub_sq_truncatedNormalMeasure_Ioi`.
- Closed-form asymmetric information gain and dimensionless invariance: `PaperLib.InformationTheory.weightedInfoGain_asymmGaussian_eq`, `PaperLib.InformationTheory.weightedInfoGain_asymmGaussian_at_target`, `PaperLib.InformationTheory.asymmGaussianInfoGain_def`, `PaperLib.InformationTheory.asymmGaussianInfoGain_eq`, `PaperLib.InformationTheory.asymmGaussianInfoGain_one_one_eq`, `PaperLib.InformationTheory.standardizedAsymmInfoGain_def`, `PaperLib.InformationTheory.standardizedAsymmInfoGain_eq`, `PaperLib.InformationTheory.asymmGaussianInfoGain_eq_standardized`, `PaperLib.InformationTheory.asymmGaussianInfoGain_le_target_iff_standardized`, `PaperLib.InformationTheory.weightedInfoGain_asymmGaussian_eq_unit`, `PaperLib.InformationTheory.weightedInfoGain_asymmGaussian_eq_unit_shift`, `PaperLib.InformationTheory.weightedInfoGain_asymmGaussian_affine_invariant`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Guiaşu 1971](https://doi.org/10.1016/0034-4877(71)90002-4), *Weighted entropy*; [Suhov, Stuhl, Yasaei Sekeh & Kelbert 2016](https://doi.org/10.1007/s00010-015-0396-5), *Basic inequalities for weighted entropies*


### Weighted Differential Entropy, Information Gain, and Gaussian Kernel Asymptotics

`PaperLib.InformationTheory.Entropy.WeightedInfoGain.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/WeightedInfoGain/Basic.lean) · 35 public theorems · 5 definitions · 1,089 lines

Flags: 1 formalization caveat

General weighted differential information gain `h_μ(P) - Σ_{μ, w}(P)`, kernel-normalized weights, exact closed-form univariate Gaussian weighted information gain via product-of-Gaussians conjugacy, global target optimality, variance-scale monotonicity, and complete asymptotic regime classification (`κ < 1/2`, `κ = 1/2`, `1/2 < κ < 1`, `κ = 1`, `1 < κ`, and `κ = 0`).

**Main definitions**

- `PaperLib.InformationTheory.weightedInfoGain`: weighted differential information gain `h_μ(P) - Σ_{μ, w}(P)` of a density `P` under weight `w` relative to reference measure `μ`.
- `PaperLib.InformationTheory.normalizedWeight`: kernel-normalized weight `x ↦ (∫ y, k y * P y ∂μ)⁻¹ * k x`.
- `PaperLib.InformationTheory.gaussianKernel`: unnormalized Gaussian similarity kernel centered at `γ` with bandwidth variance `vφ`.
- `PaperLib.InformationTheory.gaussianWeight`: normalized Gaussian kernel weight relative to prior Gaussian density `gaussianPDFReal m v`.
- `PaperLib.InformationTheory.symmGaussianInfoGain`: sample-size parameterized symmetric Gaussian information gain for posterior `N(xbar, σ^2 / n)` and kernel variance `σ^p / n^κ`.

**Main results**

- General identities: `PaperLib.InformationTheory.weightedInfoGain_eq_integral`, `PaperLib.InformationTheory.weightedInfoGain_eq_integral_sub`, `PaperLib.InformationTheory.integral_normalizedWeight_mul`.
- Univariate Gaussian identities: `PaperLib.InformationTheory.densityDiffEntropy_gaussianPDFReal`, `PaperLib.InformationTheory.integral_gaussianKernel_mul_gaussianPDFReal`, `PaperLib.InformationTheory.gaussianWeight_mul_gaussianPDFReal`, `PaperLib.InformationTheory.weightedInfoGain_gaussianPDFReal_eq`.
- Symmetric Gaussian structural properties: `PaperLib.InformationTheory.symmGaussianInfoGain_eq`, `PaperLib.InformationTheory.symmGaussianInfoGain_le_target`, `PaperLib.InformationTheory.symmGaussianInfoGain_eq_target_iff`, `PaperLib.InformationTheory.monotoneOn_symmGaussianInfoGain_sigma`, `PaperLib.InformationTheory.antitoneOn_symmGaussianInfoGain_n`.
- Asymptotic regimes: `PaperLib.InformationTheory.isEquivalent_symmGaussianInfoGain_sublinear`, `PaperLib.InformationTheory.isEquivalent_symmGaussianInfoGain_linear`, `PaperLib.InformationTheory.isEquivalent_symmGaussianInfoGain_superlinear`, `PaperLib.InformationTheory.tendsto_symmGaussianInfoGain_atBot`, `PaperLib.InformationTheory.tendsto_symmGaussianInfoGain_half`, `PaperLib.InformationTheory.tendsto_symmGaussianInfoGain_lt_half`, `PaperLib.InformationTheory.tendsto_symmGaussianInfoGain_zero_kappa`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Vajda 1989](https://openalex.org/W1552416095), *Theory of Statistical Inference and Information*; [Guiaşu 1971](https://doi.org/10.1016/0034-4877(71)90002-4), *Weighted entropy*; [Guiaşu 1986](https://doi.org/10.1016/0378-3758(86)90085-6), *Grouping data by using the weighted entropy*; [Suhov, Stuhl, Yasaei Sekeh & Kelbert 2016](https://doi.org/10.1007/s00010-015-0396-5), *Basic inequalities for weighted entropies*


### Multivariate Gaussian Differential Entropy and Weighted Information Gain

`PaperLib.InformationTheory.Entropy.WeightedInfoGain.MultivariateGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/WeightedInfoGain/MultivariateGaussian.lean) · 30 public theorems · 2 definitions · 863 lines

Closed-form differential entropy for nondegenerate multivariate Gaussian laws on `EuclideanSpace ℝ ι`, exponential quadratic Gaussian kernels and normalized Gaussian weights, the product density identity and weighted differential entropy for general positive-definite covariance and precision matrices, and the closed-form weighted information gain with its unique global maximum at the target mean.

**Main definitions**

- `PaperLib.InformationTheory.multiGaussianKernel`: exponential quadratic Gaussian kernel.
- `PaperLib.InformationTheory.multiGaussianWeight`: normalized Gaussian kernel weight.

**Main results**

- `PaperLib.InformationTheory.integrable_multivariateGaussianPDFReal`, `PaperLib.InformationTheory.integral_multivariateGaussianPDFReal`, `PaperLib.InformationTheory.integrable_multivariateGaussianPDFReal_mul_log`, `PaperLib.InformationTheory.relDiffEntropy_multivariateGaussian_eq_densityDiffEntropy`, `PaperLib.InformationTheory.densityDiffEntropy_multivariateGaussianPDFReal`: integrability, `relDiffEntropy` bridge, and Lebesgue differential entropy (derived via `InformationTheory.toReal_relDiffEntropy_multivariateGaussian`) for nondegenerate multivariate Gaussians.
- `PaperLib.InformationTheory.multiGaussianKernel_def`, `PaperLib.InformationTheory.multiGaussianKernel_apply`, `PaperLib.InformationTheory.multiGaussianKernel_pos`, `PaperLib.InformationTheory.multiGaussianKernel_nonneg`, `PaperLib.InformationTheory.continuous_multiGaussianKernel`, `PaperLib.InformationTheory.measurable_multiGaussianKernel`: exponential quadratic Gaussian kernel API.
- `PaperLib.InformationTheory.multiGaussianWeight_def`, `PaperLib.InformationTheory.multiGaussianWeight_apply`, `PaperLib.InformationTheory.multiGaussianWeight_nonneg`, `PaperLib.InformationTheory.measurable_multiGaussianWeight`, `PaperLib.InformationTheory.multiGaussianWeight_pos`, `PaperLib.InformationTheory.integral_multiGaussianWeight_mul`: normalized Gaussian weight API.
- `PaperLib.InformationTheory.multiGaussianKernel_mul_multivariateGaussianPDFReal`, `PaperLib.InformationTheory.integrable_multiGaussianKernel_mul_multivariateGaussianPDFReal`, `PaperLib.InformationTheory.integral_multiGaussianKernel_mul_multivariateGaussianPDFReal_pos`, `PaperLib.InformationTheory.multiGaussianWeight_mul_multivariateGaussianPDFReal`, `PaperLib.InformationTheory.integrable_multiGaussianWeight_mul_log`, `PaperLib.InformationTheory.weightedDiffEntropy_multiGaussianWeight`: product density conjugacy, integrability, and closed-form weighted differential entropy for general positive-definite covariance and precision matrices.
- `PaperLib.InformationTheory.weightedInfoGain_multiGaussian_eq`, `PaperLib.InformationTheory.weightedInfoGain_multiGaussian_at_target`, `PaperLib.InformationTheory.weightedInfoGain_multiGaussian_at_target_nonneg`, `PaperLib.InformationTheory.weightedInfoGain_multiGaussian_at_target_pos`, `PaperLib.InformationTheory.weightedInfoGain_multiGaussian_le_target`, `PaperLib.InformationTheory.weightedInfoGain_multiGaussian_eq_target_iff`, `PaperLib.InformationTheory.weightedInfoGain_multiGaussian_lt_target_iff`: closed-form multivariate Gaussian weighted information gain, nonnegativity/positivity at the target, and unique global optimality at the target mean `m = γ`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Suhov, Stuhl, Yasaei Sekeh & Kelbert 2016](https://doi.org/10.1007/s00010-015-0396-5), *Basic inequalities for weighted entropies*; [Kelbert, Stuhl & Suhov 2017](https://doi.org/10.15559/17-vmsta85), *Weighted entropy: basic inequalities*


### Bounded Surprisal, Weighted Perplexity, and Tail-Mass Lower Bounds

`PaperLib.InformationTheory.Entropy.WeightedPerplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Entropy/WeightedPerplexity.lean) · 79 public theorems · 6 definitions · 1,051 lines

Flags: 3 formalization caveats

Logarithmic surprisal $-\log \alpha$ on positive scores, weighted average surprisal and weighted perplexity over finite weighted index sets, exact range and endpoint rigidity characterizations, weighted sublevel (survival) fractions, finite weighted Markov inequalities, and sharp perplexity-to-tail lower bounds with equality characterization and $\varepsilon$-sharpness on two-point spaces.

**Main declarations**

- `surprisal`, `surprisal_def`, `surprisal_one`, `surprisal_inv`, `exp_neg_surprisal`, `exp_surprisal`, `strictAntiOn_surprisal`, `surprisal_le_surprisal_iff`, `surprisal_lt_surprisal_iff`, `surprisal_le_iff`, `le_surprisal_iff`, `surprisal_nonneg`, `surprisal_mem_Icc`, `surprisal_min`, `surprisal_one_div_one_add`, `surprisal_inv_card_eq_pmfShannonEntropyReal_uniformFintype`.
- `weightedMean`, `weightedMean_def`, `weightedMean_const`, `weightedMean_nonneg`, `weightedMean_pos`, `weightedMean_le`, `le_weightedMean`, `weightedSurprisal`, `weightedSurprisal_def`, `weightedPerplexity`, `weightedPerplexity_def`, `log_weightedPerplexity`, `weightedPerplexity_pos`, `one_le_weightedPerplexity`, `weightedPerplexity_le_inv`, `weightedSurprisal_const`, `weightedPerplexity_const`, `weightedSurprisal_smul_left`, `weightedPerplexity_smul_left`, `weightedSurprisal_congr_of_ne_zero`, `weightedPerplexity_congr_of_ne_zero`, `weightedSurprisal_pmf`, `weightedPerplexity_pmf`, `weightedSurprisal_pmf_self`, `weightedPerplexity_pmf_self`, `weightedSurprisal_mem_Icc`, `weightedPerplexity_mem_Icc`, `weightedPerplexity_eq_one_iff`, `weightedPerplexity_eq_inv_iff`.
- `weightedThresholdFrac`, `weightedThresholdFrac_def`, `weightedSublevelFraction`, `weightedSublevelFraction_def`, `weightedSublevelFraction_eq_sum_filter`, `weightedSublevelFraction_eq_surprisal_ge`, `weightedSublevelFraction_mem_Icc`, `weightedSublevelFraction_mono`, `weightedSublevelFraction_one`, `weighted_markov_le`, `weighted_markov_survival_le`, `weighted_markov_survival_pos`, `weighted_expectation_surprisal_gap`, `one_sub_surprisal_gap_div_le_weightedSublevelFraction`, `log_weightedPerplexity_le_surprisal_add_mul`, `log_weightedPerplexity_sub_surprisal_div_le`, `log_weightedPerplexity_sub_surprisal_div_pos`, `weightedSublevelFraction_pos_of_surprisal_lt`, `log_weightedPerplexity_sub_surprisal_div_eq_iff`, `weightedPerplexity_sub_surprisal_div_le_weightedThresholdFrac`, `weightedThresholdFrac_pos_of_surprisal_lt`, `exists_fin_two_weightedSublevelFraction_sub_lt`, `exists_fin_two_weightedPerplexity_strict_tail_witness`, `exists_fin_three_weightedPerplexity_strict_tail_witness`.

**Literature-linked results**

- *theorem, close match* — Weighted geometric-mean / perplexity extremal bounds, weighted Markov/reverse-Markov tail inequalities, and quantitative witness bounds when weighted perplexity falls below a target threshold. (5 declarations; Marshall, Olkin & Arnold 2010)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Guiaşu 1971](https://doi.org/10.1016/0034-4877(71)90002-4), *Weighted entropy*


