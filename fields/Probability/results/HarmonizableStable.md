# Harmonizable Stable

Area `PaperLib.Probability.HarmonizableStable` of DeepMind's PaperLib: 4 modules, 107 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 34 | Complex Isotropic `α`-Stable Stochastic Integrals and HFSM Basics |
| `CharFun` | 5 | LePage Series Characteristic Functions and Gaussian-Modulated Convergence |
| `LePageConst` | 36 | LePage Series Constants, Log-Pareto Sampling, Complex Gaussians, and Growth Bounds |
| `Series` | 32 | LePage Series Representation and Existence of Complex Isotropic Stable Integrals |

### Complex Isotropic `α`-Stable Stochastic Integrals and HFSM Basics

`PaperLib.Probability.HarmonizableStable.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HarmonizableStable/Basic.lean) · 34 public theorems · 5 definitions · 935 lines

Canonical Layer 3 API for complex-valued rotationally invariant `α`-stable stochastic integrals with Lebesgue control measure, two-sided power-law tail bounds for standard symmetric `α`-stable laws, and the Harmonizable Fractional Stable Motion (HFSM) kernel, process predicate, and uniform modulus supremum.

**Main declarations**

- `ProbabilityTheory.IsLAlphaIntegrand` with closure under `0`, negation, scalar multiplication, addition, subtraction, finite sums, and a.e. equality.
- `ProbabilityTheory.IsComplexIsotropicStableIntegral` and its complete API: `charFun_re`, `hasLaw_re_stableMeasure`, `charFun_fin_re_im`, `iIndepFun_re_of_ae_disjoint`, `tendstoInMeasure_of_tendsto_lalpha`, `map_finset_eq`, `map_countable_eq`, and `not_isComplexIsotropicStableIntegral_zero`.
- `ProbabilityTheory.stable_abs_tail_bounds`: two-sided power-law tail bounds on `[1, ∞)` for standard symmetric `α`-stable laws (`0 < α < 2`).
- `ProbabilityTheory.hfsmKernel`, `ProbabilityTheory.isLAlphaIntegrand_hfsmKernel`, `ProbabilityTheory.IsHarmonizableFractionalStableMotion`, and `ProbabilityTheory.hfsmUniformModulusSup`.

**Literature-linked results**

- *theorem, close match* — Vector-space closure of L^alpha integrands, linearity, joint characteristic functions, disjoint-support independence, L^alpha continuity in probability of complex isotropic alpha-stable integrals, and L^alpha integrability of the harmonizable fractional stable motion kernel. (34 declarations; Cambanis & Maejima 1989; LePage, Woodroofe & Zinn 1981)

**Sources**: [Cambanis & Maejima 1989](https://doi.org/10.1016/0304-4149(89)90082-3), *Two classes of self-similar stable processes with stationary increments*; [LePage, Woodroofe & Zinn 1981](https://doi.org/10.1214/aop/1176994367), *Convergence to a Stable Distribution Via Order Statistics*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*


### LePage Series Characteristic Functions and Gaussian-Modulated Convergence

`PaperLib.Probability.HarmonizableStable.CharFun` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HarmonizableStable/CharFun.lean) · 5 public theorems · 1 definitions · 959 lines

Under standard Lean axioms, probability theory for truncated LePage series characteristic functions and almost sure convergence of Gaussian-modulated LePage series.

**Main declarations**

- `lepage_partialSum_charFun_eq`, `tendsto_lepage_partialSum_charFun`
- `ae_summable_lepage_sq_norm`, `ae_tendsto_gaussian_l2_series`
- `ae_tendsto_lepage_gaussian_series` (in `ProbabilityTheory`)

**Literature-linked results**

- *theorem, close match* — Exact oscillatory integral formula and pointwise convergence of truncated LePage series characteristic functions together with conditionally Gaussian L^2 and almost sure convergence of Gaussian-modulated LePage series. (5 declarations; Samorodnitsky & Taqqu 2017)

**Sources**: [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Sato 2013](https://openalex.org/W1562739506), *Lévy processes and infinitely divisible distributions*


### LePage Series Constants, Log-Pareto Sampling, Complex Gaussians, and Growth Bounds

`PaperLib.Probability.HarmonizableStable.LePageConst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HarmonizableStable/LePageConst.lean) · 36 public theorems · 7 definitions · 935 lines

Layer 3 foundations for harmonizable $\alpha$-stable LePage series representations:

1. LePage constant $a_\alpha$ (`ProbabilityTheory.lepageConst`) and oscillatory integral.
2. Symmetric log-Pareto density (`ProbabilityTheory.logParetoPDF`) and measure.
3. Normalized isotropic complex Gaussian measure (`ProbabilityTheory.complexGaussianMeasure`).
4. Almost-sure growth envelopes and centered independent Bernoulli moment bounds.

**Main declarations**

- `ProbabilityTheory.lepageIntegralDenom`, `ProbabilityTheory.integrableOn_one_sub_cos_rpow_neg`, `ProbabilityTheory.lepageIntegralDenom_pos`, `ProbabilityTheory.tendsto_intervalIntegral_rpow_neg_mul_sin`, `ProbabilityTheory.lepageConst`, `ProbabilityTheory.lepageConst_pos`, `ProbabilityTheory.lepageConst_rpow_mul_denom`
- `ProbabilityTheory.logParetoPDF`, `ProbabilityTheory.logParetoMeasure` and density/measure API
- `ProbabilityTheory.complexGaussianMeasure`, `ProbabilityTheory.stdGaussianAbsMoment`, `ProbabilityTheory.isotropicGaussianScale`, `ProbabilityTheory.integral_abs_re_rpow_complexGaussian`
- `ProbabilityTheory.exists_ae_abs_le_sqrt_log_of_gaussian`, `ProbabilityTheory.exists_ae_le_log_of_exp`, `ProbabilityTheory.exists_ae_bounds_exp_partial_sum`, `ProbabilityTheory.bernoulli_centered_even_moment_le`

**Literature-linked results**

- *theorem, close match* — Positivity and power-law identity for the LePage constant, normalization of the log-Pareto importance measure, rotational alpha-moment identity for complex Gaussians, and Borel-Cantelli logarithmic growth bounds for Poisson arrival times and Gaussian sequences. (36 declarations; LePage, Woodroofe & Zinn 1981)

**Sources**: [LePage, Woodroofe & Zinn 1981](https://doi.org/10.1214/aop/1176994367), *Convergence to a Stable Distribution Via Order Statistics*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*


### LePage Series Representation and Existence of Complex Isotropic Stable Integrals

`PaperLib.Probability.HarmonizableStable.Series` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HarmonizableStable/Series.lean) · 32 public theorems · 7 definitions · 875 lines

Canonical product-space construction and (under standard Lean axioms) realization of complex rotationally invariant (isotropic) $\alpha$-stable stochastic integrals on $L^\alpha(\mathbb{R})$ for $\alpha \in (0, 2)$ via Gaussian-modulated LePage random series.

**Main declarations**

- `ProbabilityTheory.lepageMeasure`, `ProbabilityTheory.isProbabilityMeasure_lepageMeasure`, `ProbabilityTheory.lepageExp`, `ProbabilityTheory.lepageSample`, `ProbabilityTheory.lepageGauss`, and their measurability, marginal law, and mutual independence API.
- `ProbabilityTheory.lepageSeriesPartialSum` and `ProbabilityTheory.lepageSeriesIntegral`: truncated LePage series partial sums and their unconditionally measurable limit integral.
- `ProbabilityTheory.ae_tendsto_lepageSeries`: almost-sure convergence of the LePage series for every $L^\alpha(\mathbb{R})$ integrand ($\alpha \in (0, 2)$).
- `ProbabilityTheory.isComplexIsotropicStableIntegral_lepageSeries` and `ProbabilityTheory.isComplexIsotropicStableIntegral_lepageMeasure`: verification that the LePage series defines a complex isotropic $\alpha$-stable stochastic integral.
- `ProbabilityTheory.exists_complexIsotropicStableIntegral`: existence of a complex isotropic $\alpha$-stable stochastic integral for every $\alpha \in (0, 2)$.
- `ProbabilityTheory.lepageSeries_map_countable_eq`: distributional equivalence on arbitrary families of $L^\alpha(\mathbb{R})$ integrands between any complex isotropic $\alpha$-stable integral and any LePage series realization.

**Literature-linked results**

- *theorem, close match* — Mutual independence of Poisson arrival increments, importance-sampled frequencies, and complex Gaussian weights, almost sure convergence of the Gaussian-modulated LePage series, and realization of complex isotropic alpha-stable stochastic integrals. (32 declarations; LePage, Woodroofe & Zinn 1981; Cambanis & Maejima 1989)

**Sources**: [LePage, Woodroofe & Zinn 1981](https://doi.org/10.1214/aop/1176994367), *Convergence to a Stable Distribution Via Order Statistics*; [Cambanis & Maejima 1989](https://doi.org/10.1016/0304-4149(89)90082-3), *Two classes of self-similar stable processes with stationary increments*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*


