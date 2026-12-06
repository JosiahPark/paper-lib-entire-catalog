# Extreme Value — Subexponential – WeibullSecondOrder

Area `PaperLib.Probability.ExtremeValue` of DeepMind's PaperLib: 95 modules, 2,424 public theorems, 332 definitions. This file is part 2 of 2 (10 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Subexponential/Defs` | 106 | Subexponential Densities and Distributions: Foundational Definitions |
| `Subexponential/DensityChar` | 30 | Integral Characterizations, Tail-Equivalence Closure, and Weibull Subexponentiality |
| `Subexponential/LongTailed` | 38 | Long-Tailed Functions, Insensitivity Scales, and Exponential Tilt Equivalence |
| `SubexponentialTail` | 26 | Long-Tailed and Subexponential Right Tails on the Real Line |
| `TailClass` | 85 | Tail-Heaviness Classes, Extreme-Value Tail Relations, and Cumulative-Hazard Elasticity |
| `TailEquivalence` | 84 | Extreme-Value Tail Equivalence, O'Brien Regularity, Subexponentiality, and Jump Conditions |
| `ThresholdExcess` | 12 | Peaks Over Threshold and the Balkema–de Haan–Pickands Theorem |
| `UniformEmpiricalBoundary` | 11 | Boundary Negligibility of the Standardized Uniform Empirical Process |
| `VonMises` | 22 | De Haan Auxiliary Tails, Von Mises's Criterion, and Gaussian Maxima |
| `WeibullSecondOrder` | 58 | Weibull-Type Tail Second-Order Condition and Reciprocal Right-Tail Quantiles |

### Subexponential Densities and Distributions: Foundational Definitions

`PaperLib.Probability.ExtremeValue.Subexponential.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtremeValue/Subexponential/Defs.lean) · 106 public theorems · 17 definitions · 1,272 lines

Foundational definitions and structural APIs for probability densities on `ℝ`, long-tailed functions (`ℒ_γ` and `ℒ`) and `α`-insensitivity, almost decreasing (`𝒟`) and asymptotically non-increasing (`𝒜`) tail classes, and `γ`-subexponential densities and probability distributions (`𝒮_γ` and `𝒮`) together with Esscher exponential tilting, formalized under standard Lean axioms.

**Main definitions**

- **Probability densities & measure bridge**: `PaperLib.ProbabilityTheory.IsProbDensity`, `PaperLib.ProbabilityTheory.IsPosProbDensity`, `PaperLib.ProbabilityTheory.IsNegProbDensity`, `PaperLib.ProbabilityTheory.densityMeasure`, `PaperLib.ProbabilityTheory.upperTailProb`.
- **Long-tailed class `ℒ_γ` & `α`-insensitivity**: `PaperLib.ProbabilityTheory.IsLongTailedGamma`, `PaperLib.ProbabilityTheory.IsLongTailedFn`, `PaperLib.ProbabilityTheory.IsInsensitive`.
- **Almost decreasing (`𝒟`) & asymptotically non-increasing (`𝒜`)**: `PaperLib.ProbabilityTheory.IsAlmostDecreasing`, `PaperLib.ProbabilityTheory.IsAsymptoticNonIncreasing`.
- **`γ`-Subexponential classes (`𝒮_γ`, `𝒮`) & exponential tilt**: `PaperLib.ProbabilityTheory.expMoment`, `PaperLib.ProbabilityTheory.measureExpMoment`, `PaperLib.ProbabilityTheory.IsSubexpDensityGamma`, `PaperLib.ProbabilityTheory.IsSubexpDensity`, `PaperLib.ProbabilityTheory.IsSubexpMeasureGamma`, `PaperLib.ProbabilityTheory.IsSubexpMeasure`, `PaperLib.ProbabilityTheory.expTilt`.

**Main results**

- **Density & convolution bridge**: `PaperLib.ProbabilityTheory.isProbabilityMeasure_densityMeasure`, `PaperLib.ProbabilityTheory.upperTailProb_eq_measureReal_Ioi`, `PaperLib.ProbabilityTheory.upperTailProb_densityMeasure`, `PaperLib.ProbabilityTheory.convolution_comm_real`, `PaperLib.ProbabilityTheory.convolution_eq_integral_sub`, `PaperLib.ProbabilityTheory.convolution_nonneg`, `PaperLib.ProbabilityTheory.convolution_eq_zero_of_lt_zero`, `PaperLib.ProbabilityTheory.convolution_eq_setIntegral_Icc_of_pos`, `PaperLib.ProbabilityTheory.convolution_eq_setIntegral_Ioc_of_pos`, `PaperLib.ProbabilityTheory.convolution_eq_intervalIntegral_of_pos`, `PaperLib.ProbabilityTheory.measurable_convolution`, `PaperLib.ProbabilityTheory.isProbDensity_convolution`, `PaperLib.ProbabilityTheory.isPosProbDensity_convolution`, `PaperLib.ProbabilityTheory.densityMeasure_conv`.
- **Long-tailed & insensitivity stability**: `PaperLib.ProbabilityTheory.isLongTailedFn_iff`, `PaperLib.ProbabilityTheory.IsLongTailedGamma.eventually_pos`, `PaperLib.ProbabilityTheory.IsLongTailedGamma.const_mul`, `PaperLib.ProbabilityTheory.IsLongTailedFn.shift_add`, `PaperLib.ProbabilityTheory.IsLongTailedFn.of_isEquivalent`, `PaperLib.ProbabilityTheory.IsInsensitive.eventually_pos_alpha`, `PaperLib.ProbabilityTheory.IsInsensitive.const_mul`, `PaperLib.ProbabilityTheory.IsInsensitive.of_isEquivalent`, `PaperLib.ProbabilityTheory.IsInsensitive.mono`.
- **Monotonicity hierarchy (`𝒜 ⊆ 𝒟`)**: `PaperLib.ProbabilityTheory.IsAlmostDecreasing.const_mul`, `PaperLib.ProbabilityTheory.IsAlmostDecreasing.of_isEquivalent`, `PaperLib.ProbabilityTheory.IsAlmostDecreasing.of_antitoneOn`, `PaperLib.ProbabilityTheory.IsAsymptoticNonIncreasing.isAlmostDecreasing`, `PaperLib.ProbabilityTheory.IsAsymptoticNonIncreasing.of_antitoneOn`, `PaperLib.ProbabilityTheory.IsAsymptoticNonIncreasing.const_mul`.
- **Exponential moments & Esscher tilting**: `PaperLib.ProbabilityTheory.measureExpMoment_densityMeasure`, `PaperLib.ProbabilityTheory.expMoment_zero`, `PaperLib.ProbabilityTheory.expMoment_pos_of_isProbDensity`, `PaperLib.ProbabilityTheory.isSubexpDensity_iff`, `PaperLib.ProbabilityTheory.isSubexpMeasure_iff`, `PaperLib.ProbabilityTheory.isProbDensity_expTilt`, `PaperLib.ProbabilityTheory.isPosProbDensity_expTilt`, `PaperLib.ProbabilityTheory.integrable_exp_mul_expTilt`, `PaperLib.ProbabilityTheory.expMoment_expTilt_eq_inv`, `PaperLib.ProbabilityTheory.expTilt_convolution_eq`.
- **Benchmark witnesses**: `PaperLib.ProbabilityTheory.isLongTailedGamma_exponentialPDFReal`, `PaperLib.ProbabilityTheory.not_isLongTailedFn_exponentialPDFReal`, `PaperLib.ProbabilityTheory.isLongTailedFn_paretoPDFReal`, `PaperLib.ProbabilityTheory.isAsymptoticNonIncreasing_paretoPDFReal`.

**Sources**: [Foss, Korshunov & Zachary 2013](https://doi.org/10.1007/978-1-4614-7101-1), *An Introduction to Heavy-Tailed and Subexponential Distributions*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Chistyakov 1964](https://doi.org/10.1137/1109088), *A Theorem on Sums of Independent Positive Random Variables and Its Applications to Branching Random Processes*; [Klüppelberg 1989](https://doi.org/10.1007/bf00354763), *Subexponential distributions and characterizations of related classes*; [Watanabe & Yamamuro 2010](https://doi.org/10.1214/ejp.v15-732), *Ratio of the Tail of an Infinitely Divisible Distribution on the Line to that of its Lévy Measure*


### Integral Characterizations, Tail-Equivalence Closure, and Weibull Subexponentiality

`PaperLib.Probability.ExtremeValue.Subexponential.DensityChar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtremeValue/Subexponential/DensityChar.lean) · 30 public theorems · 0 definitions · 1,154 lines

Integral characterizations of the subexponential density class $\mathcal{S}$ via five-region convolution decompositions on $\mathbb{R}$ and three-region decompositions on $[0, \infty)$, tail-equivalence closure and positive-half conditional lifting for $\mathcal{S}$ under the almost decreasing class $\mathcal{D}$, positive scale invariance, and the sharp subexponentiality characterization of Weibull probability densities and distributions ($0 < k < 1$ versus $k \ge 1$), formalized under standard Lean axioms following Foss, Korshunov, and Zachary (2013), Klüppelberg (1989), and Matsui (2023).

**Main definitions**

- This module builds on `PaperLib.Probability.ExtremeValue.Subexponential.Defs` (in particular `PaperLib.ProbabilityTheory.IsProbDensity`, `PaperLib.ProbabilityTheory.IsPosProbDensity`, `PaperLib.ProbabilityTheory.IsLongTailedFn`, `PaperLib.ProbabilityTheory.IsInsensitive`, `PaperLib.ProbabilityTheory.IsAlmostDecreasing`, `PaperLib.ProbabilityTheory.IsAsymptoticNonIncreasing`, `PaperLib.ProbabilityTheory.IsSubexpDensity`, `PaperLib.ProbabilityTheory.IsSubexpMeasure`, and `PaperLib.ProbabilityTheory.densityMeasure`).

**Main results**

- **Five-region convolution decompositions & integral characterizations of $\mathcal{S}$**: `PaperLib.ProbabilityTheory.convolution_five_regions`, `PaperLib.ProbabilityTheory.convolution_self_five_regions`, `PaperLib.ProbabilityTheory.convolution_pos_three_regions`, `PaperLib.ProbabilityTheory.convolution_self_pos_two_regions`, `PaperLib.ProbabilityTheory.isSubexpDensity_iff_middle_integral_pos`, `PaperLib.ProbabilityTheory.isSubexpDensity_iff_middle_and_neg_integral`, `PaperLib.ProbabilityTheory.tendsto_setIntegral_Iic_neg_zero`, `PaperLib.ProbabilityTheory.tendsto_neg_tail_convolution_div_zero_of_isAlmostDecreasing`, `PaperLib.ProbabilityTheory.isSubexpDensity_iff_middle_integral_of_isAlmostDecreasing`.
- **Tail-equivalence closure, positive-half lift, & positive scale invariance**: `PaperLib.ProbabilityTheory.IsSubexpDensity.of_isEquivalent_pos`, `PaperLib.ProbabilityTheory.IsSubexpDensity.of_isEquivalent_of_isAlmostDecreasing`, `PaperLib.ProbabilityTheory.isSubexpDensity_iff_pos_part_of_isAlmostDecreasing`, `PaperLib.ProbabilityTheory.isSubexpDensity_of_pos_part_of_isAlmostDecreasing`, `PaperLib.ProbabilityTheory.IsProbDensity.scale_div`, `PaperLib.ProbabilityTheory.IsPosProbDensity.scale_div`, `PaperLib.ProbabilityTheory.IsLongTailedFn.scale_div`, `PaperLib.ProbabilityTheory.IsAlmostDecreasing.scale_div`, `PaperLib.ProbabilityTheory.IsSubexpDensity.scale_div`.
- **Weibull probability densities and distributions (`0 < k < 1` vs. `k ≥ 1`)**: `PaperLib.ProbabilityTheory.isPosProbDensity_weibullPDFReal`, `PaperLib.ProbabilityTheory.densityMeasure_weibullPDFReal`, `PaperLib.ProbabilityTheory.antitoneOn_weibullPDFReal`, `PaperLib.ProbabilityTheory.isAsymptoticNonIncreasing_weibullPDFReal`, `PaperLib.ProbabilityTheory.isAlmostDecreasing_weibullPDFReal`, `PaperLib.ProbabilityTheory.isLongTailedFn_weibullPDFReal`, `PaperLib.ProbabilityTheory.isSubexpDensity_weibullPDFReal`, `PaperLib.ProbabilityTheory.isSubexpMeasure_weibullMeasure`, `PaperLib.ProbabilityTheory.not_isLongTailedFn_weibullPDFReal_of_ge_one`, `PaperLib.ProbabilityTheory.not_isSubexpDensity_weibullPDFReal_of_ge_one`, `PaperLib.ProbabilityTheory.isLongTailedFn_weibullPDFReal_iff`, `PaperLib.ProbabilityTheory.isSubexpDensity_weibullPDFReal_iff`.

**Sources**: [Foss, Korshunov & Zachary 2013](https://doi.org/10.1007/978-1-4614-7101-1), *An Introduction to Heavy-Tailed and Subexponential Distributions*; [Asmussen 2003](https://doi.org/10.1007/b97236), *Applied Probability and Queues*; [Chistyakov 1964](https://doi.org/10.1137/1109088), *A Theorem on Sums of Independent Positive Random Variables and Its Applications to Branching Random Processes*; [Klüppelberg 1988](https://doi.org/10.1017/s0021900200040705), *Subexponential distributions and integrated tails*; [Klüppelberg 1989](https://doi.org/10.1007/bf00354763), *Subexponential distributions and characterizations of related classes*


### Long-Tailed Functions, Insensitivity Scales, and Exponential Tilt Equivalence

`PaperLib.Probability.ExtremeValue.Subexponential.LongTailed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtremeValue/Subexponential/LongTailed.lean) · 38 public theorems · 0 definitions · 1,364 lines

Fundamental structural theory for the long-tailed classes $\mathcal{L}_\gamma$ and $\mathcal{L}$, $\alpha$-insensitivity scales, decay and convolution closure of $\mathcal{L}$ and $\mathcal{L}_\gamma$, universal lower convolution bounds, Esscher exponential tilt equivalences between $(\mathcal{L}, \mathcal{S})$ and $(\mathcal{L}_\gamma, \mathcal{S}_\gamma)$, and the density-to-measure bridge including the Watanabe--Yamamuro tail equivalence for $\gamma > 0$, formalized under standard Lean axioms.

**Main definitions**

- This module builds on `PaperLib.Probability.ExtremeValue.Subexponential.Defs` (in particular `PaperLib.ProbabilityTheory.IsProbDensity`, `PaperLib.ProbabilityTheory.IsPosProbDensity`, `PaperLib.ProbabilityTheory.IsLongTailedGamma`, `PaperLib.ProbabilityTheory.IsLongTailedFn`, `PaperLib.ProbabilityTheory.IsInsensitive`, `PaperLib.ProbabilityTheory.IsSubexpDensityGamma`, `PaperLib.ProbabilityTheory.IsSubexpDensity`, `PaperLib.ProbabilityTheory.IsSubexpMeasureGamma`, `PaperLib.ProbabilityTheory.IsSubexpMeasure`, `PaperLib.ProbabilityTheory.expTilt`, `PaperLib.ProbabilityTheory.densityMeasure`, and `PaperLib.ProbabilityTheory.upperTailProb`).

**Main results**

- **Uniform convergence, $\alpha$-insensitivity, and exponential growth bounds**: `PaperLib.ProbabilityTheory.IsLongTailedFn.uniform_on_Icc`, `PaperLib.ProbabilityTheory.IsLongTailedFn.exists_isInsensitive`, `PaperLib.ProbabilityTheory.IsInsensitive.min`, `PaperLib.ProbabilityTheory.IsLongTailedFn.exists_common_isInsensitive`, `PaperLib.ProbabilityTheory.IsLongTailedFn.exists_common_isInsensitive_three`, `PaperLib.ProbabilityTheory.IsLongTailedFn.exists_exp_growth_bound`, `PaperLib.ProbabilityTheory.IsLongTailedFn.tendsto_exp_neg_mul_zero`.
- **Decay, local integrability, and additive closure of $\mathcal{L}$**: `PaperLib.ProbabilityTheory.IsLongTailedFn.tendsto_zero_of_integrable`, `PaperLib.ProbabilityTheory.IsLongTailedFn.tendsto_zero_of_isProbDensity`, `PaperLib.ProbabilityTheory.IsLongTailedFn.bounded_eventually`, `PaperLib.ProbabilityTheory.eventually_integrable_convolution_integrand_of_bdd`, `PaperLib.ProbabilityTheory.eventually_integrable_convolution_integrand`, `PaperLib.ProbabilityTheory.IsLongTailedFn.add`, `PaperLib.ProbabilityTheory.IsLongTailedFn.convex_comb`, `PaperLib.ProbabilityTheory.IsInsensitive.add`, `PaperLib.ProbabilityTheory.IsInsensitive.convex_comb`.
- **Insensitivity integral limits, lower convolution bounds, and $\mathcal{L}$ closure**: `PaperLib.ProbabilityTheory.tendsto_setIntegral_Icc_insensitive`, `PaperLib.ProbabilityTheory.tendsto_setIntegral_Icc_nonneg_insensitive`, `PaperLib.ProbabilityTheory.eventually_le_convolution_div_left`, `PaperLib.ProbabilityTheory.eventually_div_convolution_le_left`, `PaperLib.ProbabilityTheory.eventually_le_convolution_div_add`, `PaperLib.ProbabilityTheory.eventually_add_div_convolution_le`, `PaperLib.ProbabilityTheory.IsLongTailedFn.convolution`.
- **Exponential tilt equivalence and $\mathcal{L}_\gamma$ convolution closure**: `PaperLib.ProbabilityTheory.isLongTailedGamma_exp_neg_mul_iff`, `PaperLib.ProbabilityTheory.isLongTailedFn_exp_mul_iff`, `PaperLib.ProbabilityTheory.isLongTailedGamma_expTilt_iff`, `PaperLib.ProbabilityTheory.isLongTailedGamma_of_tendsto_shift`, `PaperLib.ProbabilityTheory.isLongTailedFn_expTilt_neg_iff`, `PaperLib.ProbabilityTheory.isSubexpDensityGamma_expTilt_iff`, `PaperLib.ProbabilityTheory.isSubexpDensity_expTilt_neg_iff`, `PaperLib.ProbabilityTheory.isSubexpDensityGamma_conv_expTilt_iff`, `PaperLib.ProbabilityTheory.IsLongTailedGamma.convolution`.
- **Density-to-measure bridge and Watanabe--Yamamuro tail equivalence**: `PaperLib.ProbabilityTheory.upperTailProb_densityMeasure_pos_of_isLongTailedGamma`, `PaperLib.ProbabilityTheory.IsLongTailedGamma.upperTailProb_densityMeasure`, `PaperLib.ProbabilityTheory.IsSubexpDensityGamma.isSubexpMeasureGamma_densityMeasure`, `PaperLib.ProbabilityTheory.IsSubexpDensity.isSubexpMeasure_densityMeasure`, `PaperLib.ProbabilityTheory.IsLongTailedGamma.tendsto_upperTailProb_div`, `PaperLib.ProbabilityTheory.isSubexpMeasureGamma_densityMeasure_iff`.

**Sources**: [Foss, Korshunov & Zachary 2013](https://doi.org/10.1007/978-1-4614-7101-1), *An Introduction to Heavy-Tailed and Subexponential Distributions*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Klüppelberg 1989](https://doi.org/10.1007/bf00354763), *Subexponential distributions and characterizations of related classes*; [Watanabe & Yamamuro 2010](https://doi.org/10.1214/ejp.v15-732), *Ratio of the Tail of an Infinitely Divisible Distribution on the Line to that of its Lévy Measure*


### Long-Tailed and Subexponential Right Tails on the Real Line

`PaperLib.Probability.ExtremeValue.SubexponentialTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtremeValue/SubexponentialTail.lean) · 26 public theorems · 2 definitions · 686 lines

Whole-line heavy-tail classes for Borel probability measures on `ℝ` following the classical theory of Foss, Korshunov, and Zachary (*An Introduction to Heavy-Tailed and Subexponential Distributions*, Chapters 2–3) and Embrechts, Klüppelberg, and Mikosch (*Modelling Extremal Events*, Chapter 1), proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.HasLongRightTail`: long-tailed right-tail predicate on `Measure ℝ`, shift invariance for arbitrary real shifts (`HasLongRightTail.tendsto_div`, `HasLongRightTail.isEquivalent_shift`), upper-tail decay to zero, and exponential moment divergence (`HasLongRightTail.tendsto_exp_mul_atTop`, `HasLongRightTail.not_integrable_exp_mul`).
- `ProbabilityTheory.HasSubexponentialRightTail`: whole-line subexponential right-tail predicate on `Measure ℝ` and its i.i.d. random-variable form (`HasSubexponentialRightTail.isEquivalent_add_self`).
- `ProbabilityTheory.HasLongRightTail.of_isRegularlyVarying`, `ProbabilityTheory.HasSubexponentialRightTail.of_isRegularlyVarying`: every probability measure whose upper survival function `x ↦ μ.real (Set.Ioi x)` is regularly varying at `+∞` of any index `ρ : ℝ` (including negative indices `-α` and slowly varying index `0`) has a long and subexponential right tail.
- `ProbabilityTheory.hasSubexponentialRightTail_paretoMeasure`, `ProbabilityTheory.not_hasLongRightTail_dirac`, `ProbabilityTheory.not_hasLongRightTail_gaussianReal`, `ProbabilityTheory.not_hasSubexponentialRightTail_gaussianReal`: canonical positive and negative distribution benchmarks.
- `ProbabilityTheory.HasSubexponentialRightTail.isEquivalent_prod_add_of_isLittleO`, `ProbabilityTheory.HasSubexponentialRightTail.isEquivalent_measureReal_add_gt`: the Foss–Korshunov–Zachary subexponential perturbation theorem for independent nonnegative `o`-tail perturbations in both product-measure and random-variable forms.

**Literature-linked results**

- *theorem, exact match* — Proves Chistyakov's implication from subexponentiality to long-tailedness, divergence of exponential moments, inclusion of regularly varying right tails, and closure under lighter-tailed independent perturbations. (7 declarations; Chistyakov 1964; Klüppelberg 1988; Cline & Samorodnitsky 1994)

**Sources**: [Foss, Korshunov & Zachary 2013](https://doi.org/10.1007/978-1-4614-7101-1), *An Introduction to Heavy-Tailed and Subexponential Distributions*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Resnick 2007](https://doi.org/10.1007/978-0-387-45024-7), *Heavy-Tail Phenomena: Probabilistic and Statistical Modeling*; [Chistyakov 1964](https://doi.org/10.1137/1109088), *A Theorem on Sums of Independent Positive Random Variables and Its Applications to Branching Random Processes*; [Klüppelberg 1988](https://doi.org/10.1017/s0021900200040705), *Subexponential distributions and integrated tails*; [Cline & Samorodnitsky 1994](https://doi.org/10.1016/0304-4149(94)90113-9), *Subexponentiality of the product of independent random variables*


### Tail-Heaviness Classes, Extreme-Value Tail Relations, and Cumulative-Hazard Elasticity

`PaperLib.Probability.ExtremeValue.TailClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtremeValue/TailClass.lean) · 85 public theorems · 12 definitions · 1,063 lines

Functional tail-comparison relations (`HasInfiniteRightEndpoint`, `HasSameTail`, `HasLighterTail`), asymptotic tail-heaviness classes (`HasWeibullTailIndex`, `IsLogWeibullTail`, `IsSuperHeavyTailed`), canonical parametric CDFs (`logWeibullCdf`, `logParetoCdf`), and smooth cumulative-hazard elasticity predicates (`HasWeibullHazardElasticity`, `HasLogWeibullHazardElasticity`, `HasFrechetHazardElasticity`, `HasLogParetoHazardElasticity`) bridged to `ProbabilityTheory.cdf`, `ProbabilityTheory.rightEndpoint`, `InMaxDomainOfAttraction`, `Asymptotics.IsRegularlyVarying`, and canonical `Mathlib`/`TauCeti` probability laws.

**Main declarations**

- `ProbabilityTheory.HasInfiniteRightEndpoint`, `ProbabilityTheory.HasSameTail`, `ProbabilityTheory.HasLighterTail`: functional right-endpoint infinitude, eventual tail equality, and strict tail dominance with bridges to `ProbabilityTheory.rightEndpoint` and canonical laws.
- `ProbabilityTheory.HasWeibullTailIndex`, `ProbabilityTheory.IsLogWeibullTail`, `ProbabilityTheory.IsSuperHeavyTailed`: Weibull-type, log-Weibull-type, and super-heavy tail classes, index uniqueness, invariance under `HasSameTail`, Fréchet-MDA dominance, and canonical distribution witnesses.
- `ProbabilityTheory.logWeibullCdf`, `ProbabilityTheory.logParetoCdf`: canonical continuous CDFs with log-Weibull and log-Pareto (super-heavy) tails.
- `ProbabilityTheory.HasWeibullHazardElasticity`, `ProbabilityTheory.HasLogWeibullHazardElasticity`, `ProbabilityTheory.HasFrechetHazardElasticity`, `ProbabilityTheory.HasLogParetoHazardElasticity`: smooth cumulative-hazard elasticity predicates, implications to `HasWeibullTailIndex` and `IsLogWeibullTail`, and canonical law verifications.

**Literature-linked results**

- *theorem, close match* — Establishes tail-dominance inclusions across Weibull, log-Weibull, Frechet, and super-heavy regimes and verifies hazard-elasticity classifications for Weibull, log-normal, Pareto, Cauchy, and log-Pareto laws. (7 declarations; Klüppelberg 1988; Girard 2004; Gardès, Girard & Guillou 2011; Gnedenko 1943)

**Sources**: [Foss, Korshunov & Zachary 2013](https://doi.org/10.1007/978-1-4614-7101-1), *An Introduction to Heavy-Tailed and Subexponential Distributions*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Beirlant, Goegebeur, Segers & Teugels 2004](https://doi.org/10.1002/0470012382), *Statistics of Extremes: Theory and Applications*; [Klüppelberg 1988](https://doi.org/10.1017/s0021900200040705), *Subexponential distributions and integrated tails*; [Girard 2004](https://doi.org/10.1081/sta-120028371), *A Hill Type Estimator of the Weibull Tail-Coefficient*; [Gardès, Girard & Guillou 2011](https://doi.org/10.1016/j.jspi.2010.06.018), *Weibull tail-distributions revisited: A new look at some tail estimators*; [Gnedenko 1943](https://doi.org/10.2307/1968974), *Sur La Distribution Limite Du Terme Maximum D'Une Serie Aleatoire*


### Extreme-Value Tail Equivalence, O'Brien Regularity, Subexponentiality, and Jump Conditions

`PaperLib.Probability.ExtremeValue.TailEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtremeValue/TailEquivalence.lean) · 84 public theorems · 11 definitions · 1,483 lines

Functional CDF right endpoints and left limits, O'Brien's (1974) regularity characterization, strict tail-equivalence and uniform power convergence, long-tailed and subexponential distributions (Chistyakov's lemma, convolution-power asymptotics, Kesten's bound, integrated-tail dominance), jump-ratio conditions $\Delta_0$ and $\Delta_\xi$, and exclusion of super-heavy-tailed laws from all generalized extreme-value maximum domains of attraction.

**Main declarations**

- `ProbabilityTheory.cdfRightEndpoint`, `ProbabilityTheory.cdfRightEndpointLeftFilter`, `ProbabilityTheory.cdfLeftLim`, `ProbabilityTheory.cdfJump`: functional right endpoint, left-neighborhood filter, left limit, and jump size bridged to `rightEndpoint` and `cdf`.
- `ProbabilityTheory.IsOBrienRegular`, `ProbabilityTheory.tfae_isOBrienRegular`, `ProbabilityTheory.isOBrienRegular_rpow_iff`: O'Brien regularity, Theorem 2, power invariance.
- `ProbabilityTheory.IsStrictlyTailEquivalent`, `ProbabilityTheory.IsOBrienRegular.of_isStrictlyTailEquivalent`, `ProbabilityTheory.isOBrienRegular_and_isStrictlyTailEquivalent_of_tendsto_pow`, `ProbabilityTheory.tfae_isStrictlyTailEquivalent`: strict tail-equivalence & power limits.
- `ProbabilityTheory.IsLongTailed`, `ProbabilityTheory.IsSubexponentialMeasure`, `ProbabilityTheory.IsSubexponentialCdf`, `ProbabilityTheory.IsSubexponentialMeasure.isLongTailed`, `ProbabilityTheory.IsLongTailed.tendsto_one_sub_div_setIntegral_Ioi`, `ProbabilityTheory.IsSubexponentialMeasure.tendsto_convolutionPower_div`, `ProbabilityTheory.IsSubexponentialMeasure.exists_kesten_bound`: long-tailed & subexponential theory, Chistyakov's lemma, convolution-power limits, and Kesten's bound.
- `ProbabilityTheory.SatisfiesJumpConditionZero`, `ProbabilityTheory.SatisfiesJumpCondition`, `ProbabilityTheory.isOBrienRegular_iff_satisfiesJumpConditionZero`, `ProbabilityTheory.SatisfiesJumpCondition.satisfiesJumpConditionZero`: jump-ratio conditions.
- `ProbabilityTheory.IsSuperHeavyTailed.not_inMaxDomainOfAttraction_any_gev` and sharpness witnesses (`expMeasure`, `Measure.dirac`, `geometricMeasure`, `paretoMeasure`).

**Literature-linked results**

- *theorem, close match* — Proves O'Brien's characterization of non-trivial power-limit laws, exclusion of super-heavy-tailed laws from all GEV domains of attraction, and subexponentiality of Pareto vs. non-subexponentiality of exponential laws. (7 declarations; O'Brien 1974; Chistyakov 1964; Klüppelberg 1988; Gnedenko 1943)

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Foss, Korshunov & Zachary 2013](https://doi.org/10.1007/978-1-4614-7101-1), *An Introduction to Heavy-Tailed and Subexponential Distributions*; [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [O'Brien 1974](https://doi.org/10.1214/aop/1176996673), *Limit Theorems for the Maximum Term of a Stationary Process*; [Chistyakov 1964](https://doi.org/10.1137/1109088), *A Theorem on Sums of Independent Positive Random Variables and Its Applications to Branching Random Processes*; [Klüppelberg 1988](https://doi.org/10.1017/s0021900200040705), *Subexponential distributions and integrated tails*; [Gnedenko 1943](https://doi.org/10.2307/1968974), *Sur La Distribution Limite Du Terme Maximum D'Une Serie Aleatoire*


### Peaks Over Threshold and the Balkema–de Haan–Pickands Theorem

`PaperLib.Probability.ExtremeValue.ThresholdExcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtremeValue/ThresholdExcess.lean) · 12 public theorems · 3 definitions · 989 lines

Flags: 1 formalization caveat

Equivalence between block-maximum domains of attraction `InMaxDomainOfAttraction μ (generalizedExtremeValueMeasure 0 1 ξ)` and pointwise, uniform Kolmogorov (`sSup`), and weak `ProbabilityMeasure ℝ` convergence of rescaled threshold excess laws `thresholdExcessMeasure μ u` to `generalizedParetoMeasure 1 ξ` as `u` approaches `rightEndpoint μ` from below.

**Main declarations**

- `ProbabilityTheory.scaledThresholdExcessProbabilityMeasure`, `ProbabilityTheory.bddAbove_range_abs_cdf_thresholdExcessMeasure_sub`: rescaled threshold excess `ProbabilityMeasure ℝ` family and boundedness of uniform CDF discrepancy.
- `ProbabilityTheory.inMaxDomainOfAttraction_generalizedExtremeValueMeasure_iff`, `ProbabilityTheory.tfae_inMaxDomainOfAttraction_thresholdExcess`, `ProbabilityTheory.inMaxDomainOfAttraction_iff_tendsto_cdf_thresholdExcessMeasure`, `ProbabilityTheory.inMaxDomainOfAttraction_iff_tendsto_sSup_cdf_thresholdExcessMeasure`, `ProbabilityTheory.inMaxDomainOfAttraction_iff_tendsto_scaledThresholdExcess`: Balkema–de Haan–Pickands four-way equivalence and pairwise characterizations.
- `ProbabilityTheory.inMaxDomainOfAttraction_generalizedParetoMeasure`, `ProbabilityTheory.exists_inMaxDomainOfAttraction_thresholdExcess_witness`, `ProbabilityTheory.exists_not_inMaxDomainOfAttraction_generalizedExtremeValueMeasure`: generalized Pareto attraction and separating non-vacuity/non-tautology witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Balkema-de Haan-Pickands theorem equating membership in a GEV maximum domain of attraction with pointwise, uniform Kolmogorov, and weak convergence of rescaled threshold excesses to the generalized Pareto law. (5 declarations; Balkema & de Haan 1974; III 1975)

**Sources**: [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*; [Coles 2001](https://doi.org/10.1007/978-1-4471-3675-0), *An Introduction to Statistical Modeling of Extreme Values*; [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Balkema & de Haan 1974](https://doi.org/10.1214/aop/1176996548), *Residual Life Time at Great Age*; [III 1975](https://doi.org/10.1214/aos/1176343003), *Statistical Inference Using Extreme Order Statistics*


### Boundary Negligibility of the Standardized Uniform Empirical Process

`PaperLib.Probability.ExtremeValue.UniformEmpiricalBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtremeValue/UniformEmpiricalBoundary.lean) · 11 public theorems · 1 definitions · 1,443 lines

Flags: 1 formalization caveat

This module proves finite-grid exponential Doob maximal inequalities and continuous-time Bennett and sub-Gaussian tail bounds for the standardized empirical martingale process $$M_n(x, t) = \frac{N_n(x, t) - n t}{1 - t} \qquad (t \in [0, 1)),$$ together with a factorial small-mean binomial tail bound, a deterministic reflection bound between the right boundary $[1 - \delta, 1)$ and the left boundary $(0, \delta]$, and asymptotic negligibility of the standardized uniform empirical process $W_n(x, t)$ on $(0, \delta_n] \cup [1 - \delta_n, 1)$ for $\delta_n = (\log n)^4 / n$ at threshold $\lambda_n = \sqrt{\frac{3}{2} \log \log n}$, all under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.empiricalMartingale`: the empirical martingale process $M_n(x, t) = (N_n(x, t) - n t) / (1 - t)$.

**Main results**

- `PaperLib.ProbabilityTheory.exp_mul_measureReal_exists_empiricalMartingale_ge`: finite-grid exponential maximal inequality for $M_n(X, \cdot)$ on i.i.d. $\mathrm{Uniform}(0, 1)$ samples.
- `PaperLib.ProbabilityTheory.mgf_empiricalMartingale_le`: moment generating function bound $\mathbb{E}[\exp(\tau(1 - p) M_n(X, p))] \le \exp(n p (e^\tau - 1 - \tau))$.
- `PaperLib.ProbabilityTheory.measureReal_sup_empiricalMartingale_upper_le`, `PaperLib.ProbabilityTheory.measureReal_sup_empiricalMartingale_lower_le`: continuous-time Bennett upper and sub-Gaussian lower maximal bounds over $[0, p]$.
- `PaperLib.ProbabilityTheory.measureReal_count_ge_le_div_factorial`: factorial upper tail bound $P(k \le N_n(X, p)) \le (n p)^k / k!$.
- `PaperLib.ProbabilityTheory.stdUniformEmpiricalSup_right_le_left_reflect`: deterministic reflection reduction from $[1 - \delta, 1)$ to $(0, \delta]$.
- `PaperLib.ProbabilityTheory.tendsto_measureReal_stdUniformEmpiricalSup_boundary`: asymptotic negligibility of the standardized uniform empirical process on $(0, (\log n)^4 / n] \cup [1 - (\log n)^4 / n, 1)$ at threshold $\sqrt{\frac{3}{2} \log \log n}$.

**Literature-linked results**

- *theorem, close match* — Proves exponential Doob maximal and Bennett tail bounds for the empirical martingale and asymptotic negligibility of the standardized uniform empirical process on boundary neighborhoods of 0 and 1. (6 declarations; Jaeschke 1979; Komlós, Major & Tusnády 1976)

**Sources**: [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Jaeschke 1979](https://doi.org/10.1214/aos/1176344558), *The Asymptotic Distribution of the Supremum of the Standardized Empirical Distribution Function on Subintervals*; [Komlós, Major & Tusnády 1976](https://doi.org/10.1007/bf00532688), *An approximation of partial sums of independent RV's, and the sample DF. II*


### De Haan Auxiliary Tails, Von Mises's Criterion, and Gaussian Maxima

`PaperLib.Probability.ExtremeValue.VonMises` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtremeValue/VonMises.lean) · 22 public theorems · 1 definitions · 946 lines

De Haan auxiliary tail condition `HasDeHaanAuxiliaryTail`, Gnedenko–de Haan auxiliary-function and quantile characterizations of the Gumbel domain of attraction `InMaxDomainOfAttraction μ (gumbelMeasure 0 1)`, Von Mises's reciprocal-hazard differential criterion, two-sided Gaussian Mills' ratio bounds, and Gumbel attraction of Gaussian, exponential, and Weibull laws.

**Main declarations**

- `ProbabilityTheory.HasDeHaanAuxiliaryTail`, `ProbabilityTheory.inMaxDomainOfAttraction_gumbelMeasure_iff`, `ProbabilityTheory.tfae_inMaxDomainOfAttraction_gumbelMeasure`, `ProbabilityTheory.inMaxDomainOfAttraction_gumbelMeasure_iff_exists_hasDeHaanAuxiliaryTail`, `ProbabilityTheory.inMaxDomainOfAttraction_gumbelMeasure_iff_quantile`.
- `ProbabilityTheory.hasDeHaanAuxiliaryTail_of_vonMises`, `ProbabilityTheory.inMaxDomainOfAttraction_gumbelMeasure_of_vonMises`.
- `ProbabilityTheory.sub_inv_cube_mul_gaussianPDFReal_le_one_sub_cdf`, `ProbabilityTheory.one_sub_cdf_gaussianReal_zero_one_le_inv_mul`, `ProbabilityTheory.tendsto_mul_one_sub_cdf_div_gaussianPDFReal_zero_one`, `ProbabilityTheory.inMaxDomainOfAttraction_gaussianReal`, `ProbabilityTheory.inMaxDomainOfAttraction_expMeasure`, `ProbabilityTheory.inMaxDomainOfAttraction_weibullMeasure`.

**Literature-linked results**

- *theorem, exact match* — Proves the Gnedenko-de Haan auxiliary-function and quantile characterizations of the Gumbel domain of attraction, von Mises' differential sufficient condition, and Gumbel attraction of Gaussian, exponential, and Weibull laws. (8 declarations; Balkema & de Haan 1974; Gnedenko 1943; III 1975)

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*; [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [Balkema & de Haan 1974](https://doi.org/10.1214/aop/1176996548), *Residual Life Time at Great Age*; [Gnedenko 1943](https://doi.org/10.2307/1968974), *Sur La Distribution Limite Du Terme Maximum D'Une Serie Aleatoire*; [III 1975](https://doi.org/10.1214/aos/1176343003), *Statistical Inference Using Extreme Order Statistics*


### Weibull-Type Tail Second-Order Condition and Reciprocal Right-Tail Quantiles

`PaperLib.Probability.ExtremeValue.WeibullSecondOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ExtremeValue/WeibullSecondOrder.lean) · 58 public theorems · 7 definitions · 1,319 lines

Reciprocal right-tail quantile function (RTQF) $U(t) = F^{\leftarrow}(1 - 1/t)$ and the first- and second-order Weibull-type tail quantile conditions (Gardes–Girard 2008; Dierckx–Goegebeur–Guillou 2009; Caeiro–Gomes–Henriques-Rodrigues 2022), together with their Karamata/Von Mises integral formulation, uniform-increment bounds, and canonical distribution instances.

**Main declarations**

- `ProbabilityTheory.reciprocalRightTailQuantile`: RTQF $t \mapsto F^{\leftarrow}(1 - 1/t)$, `_def`, `_apply`, `_cdf` bridge to `MeasureTheory.Measure.quantile`, monotonicity, measurability, and exact closed forms for `expMeasure 1`, `weibullMeasure k lam`, `gumbelMeasure μ 1`, `logisticMeasure 0 1`, and `ProbabilityTheory.halfLogisticCdf`.
- `ProbabilityTheory.halfLogisticCdf`: half-logistic CDF $1 - 2/(1 + \mathrm{e}^x)$ ($x > 0$), continuity, `IsCdf`, infinite right endpoint, and RTQF closed form.
- `ProbabilityTheory.weibullSlowlyVarying`, `ProbabilityTheory.HasWeibullTailQuantile`, `ProbabilityTheory.secondOrderAux`, `ProbabilityTheory.HasWeibullSecondOrder`, `ProbabilityTheory.HasWeibullSecondOrderVonMises`: Weibull slowly varying factor $L(t) = U(\mathrm{e}^t)/t^\theta$, first-order condition, $H_\beta$, pointwise SOC, and Karamata-integral Von Mises SOC with implication to pointwise SOC, uniform-increment bounds, and local rate-function stability.
- `ProbabilityTheory.hasWeibullSecondOrderVonMises_cdf_expMeasure`, `ProbabilityTheory.hasWeibullSecondOrderVonMises_cdf_weibullMeasure`, `ProbabilityTheory.hasWeibullSecondOrderVonMises_cdf_gumbelMeasure`, `ProbabilityTheory.hasWeibullSecondOrderVonMises_halfLogisticCdf`, `ProbabilityTheory.tendsto_weibullSlowlyVarying_logisticMeasure_div`, `ProbabilityTheory.not_hasWeibullSecondOrder_cdf_logisticMeasure_neg_log_two`, `ProbabilityTheory.exists_pointwise_secondOrder_not_uniform_increment`.

**Literature-linked results**

- *theorem, exact match* — Establishes uniform Potter-Drees remainder bounds under the von Mises Weibull second-order condition and verifies canonical Weibull, exponential, Gumbel, and half-logistic instances alongside sharpness counterexamples. (8 declarations; Gardès & Girard 2008; Diebolt, Gardès, Girard & Guillou 2008; Gardès, Girard & Guillou 2011; de Haan & Resnick 1996)

**Sources**: [Beirlant, Goegebeur, Segers & Teugels 2004](https://doi.org/10.1002/0470012382), *Statistics of Extremes: Theory and Applications*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Gardès & Girard 2008](https://doi.org/10.1016/j.jspi.2007.04.026), *Estimation of the Weibull tail-coefficient with linear combination of upper order statistics*; [Diebolt, Gardès, Girard & Guillou 2008](https://doi.org/10.1007/s11749-006-0034-6), *Bias-reduced estimators of the Weibull tail-coefficient*; [Gardès, Girard & Guillou 2011](https://doi.org/10.1016/j.jspi.2010.06.018), *Weibull tail-distributions revisited: A new look at some tail estimators*; [de Haan & Resnick 1996](https://doi.org/10.1214/aop/1042644709), *Second-order regular variation and rates of convergence in extreme-value theory*


