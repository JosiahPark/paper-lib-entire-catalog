# Probabilistic

Area `PaperLib.NumberTheory.Probabilistic` of DeepMind's PaperLib: 11 modules, 405 public theorems, 48 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Core/TuranKubiliusInequality` | 72 | Additive Arithmetic Functions, Turán–Kubilius Inequality, and Hardy–Ramanujan Normal Order |
| `ErdosKacHalaszMoments/ErdosKacMoments` | 45 | Granville–Soundararajan Truncated Additive Model and Gaussian Moments |
| `ErdosKacHalaszMoments/ErdosWintnerAdditive` | 13 | Erdős–Kac Central Limit Theorem and Delange–Wintner Mean Values |
| `PadicHaarDistributionInterop/PadicHaarMeasureDistributionMomentBridge` | 74 | $p$-Adic Haar Measures, Matrix Euler Products, Volkenborn Moments, and Order-$0$ Distributions |
| `SumOfDigits/Basic` | 23 | Binary Sum-of-Digits Differences and 2-Adic Valuation Identities |
| `SumOfDigits/CentralLimit` | 19 | Central Limit Theorem and Slutsky Deconvolution for Sum-of-Digits Correlations |
| `SumOfDigits/CharFun` | 23 | Characteristic Functions and Variance Recurrence for Shifted Binary Digit Sums |
| `SumOfDigits/Correlation` | 45 | Binary Digit-Sum Correlations, Asymptotic Density Measures, and Cusick's Conjecture |
| `SumOfDigits/TransferMatrix` | 20 | Binary Block Decomposition, Transfer Matrices, and Cauchy Remainder Bounds |
| `TuranKubiliusHalaszDelan/TuranKubiliusMoments` | 41 | Turán–Kubilius Inequalities, Hardy–Ramanujan Normal Order, Wintner–Delange, and Erdős–Kac |
| `TuranKubiliusHardyRamanujan/TuranKubiliusOmega` | 30 | Sharper Turán–Kubilius Inequality, Mertens Asymptotics, and Hardy–Ramanujan Normal Order |

### Additive Arithmetic Functions, Turán–Kubilius Inequality, and Hardy–Ramanujan Normal Order

`PaperLib.NumberTheory.Probabilistic.Core.TuranKubiliusInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/Core/TuranKubiliusInequality.lean) · 72 public theorems · 9 definitions · 1,487 lines

Flags: 1 formalization caveat

This module develops a unified framework for additive and strongly additive arithmetic functions, Mertens–Chebyshev prime and prime-power reciprocal bounds, the unconditional Turán–Kubilius second-moment inequality over `ℂ`, and the Hardy–Ramanujan normal order theorems for `ω(n)` and `Ω(n)`, all proved under standard Lean axioms.

**Main declarations**

- Additive and strongly additive arithmetic functions: `NumberTheory.TuranKubilius.IsAdditiveArithFn`, `NumberTheory.TuranKubilius.IsStronglyAdditiveArithFn`, prime-factor decompositions, closure laws, bridge to `ArithmeticFunction.IsAdditive`, and separation witnesses (`ω`, `Ω`, `n ↦ n`).
- Chebyshev and Mertens estimates: `abs_sum_primesLE_log_div_sub_log_le`, `NumberTheory.TuranKubilius.chebyshev_sum_log_div_prime_asymptotic`, `NumberTheory.TuranKubilius.mertens_sum_inv_primes_asymptotic`, higher prime-power and large prime-power reciprocal bounds.
- Turán–Kubilius second-moment inequality: `NumberTheory.TuranKubilius.primePowersLE`, `NumberTheory.TuranKubilius.primePowerDensity`, `NumberTheory.TuranKubilius.primePowerMean`, `NumberTheory.TuranKubilius.primePowerVarianceSq`, `NumberTheory.TuranKubilius.exactPrimePowDvd`, `NumberTheory.TuranKubilius.turanKubilius_variance_inequality`.
- Normal order theorems: `NumberTheory.TuranKubilius.hardyRamanujan_omega_normalOrder`, `NumberTheory.TuranKubilius.hardyRamanujan_bigOmega_normalOrder`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.Core.TuranKubiliusInequality (Additive Arithmetic Functions, Turán–Kubilius Inequality, and Hardy–Ramanujan Normal Order). (15 declarations; Turán 1934; Kubilius 1964)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.Core.TuranKubiliusInequality (Additive Arithmetic Functions, Turán–Kubilius Inequality, and Hardy–Ramanujan Normal Order). (15 declarations; Turán 1934; Kubilius 1964)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.Core.TuranKubiliusInequality (Additive Arithmetic Functions, Turán–Kubilius Inequality, and Hardy–Ramanujan Normal Order). (15 declarations; Turán 1934; Kubilius 1964)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.Core.TuranKubiliusInequality (Additive Arithmetic Functions, Turán–Kubilius Inequality, and Hardy–Ramanujan Normal Order). (15 declarations; Turán 1934; Kubilius 1964)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.Core.TuranKubiliusInequality (Additive Arithmetic Functions, Turán–Kubilius Inequality, and Hardy–Ramanujan Normal Order). (12 declarations; Turán 1934; Kubilius 1964)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Elliott 1979](https://doi.org/10.1007/978-1-4612-9989-9), *Probabilistic Number Theory I*; [Turán 1934](https://doi.org/10.1112/jlms/s1-9.4.274), *On a Theorem of Hardy and Ramanujan*; [Kubilius 1964](https://doi.org/10.1090/mmono/011), *Probabilistic Methods in the Theory of Numbers*


### Granville–Soundararajan Truncated Additive Model and Gaussian Moments

`PaperLib.NumberTheory.Probabilistic.ErdosKacHalaszMoments.ErdosKacMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/ErdosKacHalaszMoments/ErdosKacMoments.lean) · 45 public theorems · 9 definitions · 1,088 lines

Flags: 3 formalization caveats

Formalization under standard Lean axioms of the Granville–Soundararajan method of moments for truncated strongly additive functions:

1. Centered prime divisibility indicators, local prime moments, the Granville–Soundararajan cutoff `z(x) = x ^ (1 / log (log (log x)))`, model and prime-sum variances, and empirical natural-number probability measures `uniformNatProbMeasure`;
2. Chinese Remainder Theorem prime-product periodicity discrepancy bounds;
3. Inductive tuple-moment asymptotics and convergence of all standardized integer moments of the truncated model (and of the truncated `ω(n)` model) to Gaussian moments.

**Public declarations** (extracted from source; the module docstring lists none)

`centeredPrimeIndicator`, `centeredPrimeIndicator_def`, `centeredPrimeIndicator_apply`, `centeredPrimeIndicator_zero_right`, `centeredPrimeIndicator_one_right`, `centeredPrimeIndicator_add_self`, `abs_centeredPrimeIndicator_le_one`, `localPrimeMoment`, `localPrimeMoment_def`, `localPrimeMoment_apply`, `localPrimeMoment_zero`, `localPrimeMoment_one`, `localPrimeMoment_two`, `abs_localPrimeMoment_le_two_div`, `localPrimeMoment_two_bounds`, `granvilleCutoff`, `granvilleCutoff_def`, `granvilleCutoff_apply`, `granvilleCutoff_tendsto_atTop`, `granvilleCutoff_pow_div_tendsto_zero`, `truncatedCenteredModel`, `truncatedCenteredModel_def`, `truncatedCenteredModel_apply`, `truncatedCenteredModel_zero_left`, `truncatedCenteredModel_zero_right`, `truncatedCenteredModel_add`, `truncatedCenteredModel_smul`, `truncatedCenteredModel_eq_sum_primeFactors`, `truncatedCenteredModel_one_weights_eq`, `primeModelVariance`, `primeModelVariance_def`, `primeModelVariance_apply`, `primeModelVariance_nonneg`, `primeSumVariance`, `primeSumVariance_def`, `primeSumVariance_apply`, `primeSumVariance_sub_primeModelVariance_le`, `uniformNatProbMeasure`, `coe_uniformNatProbMeasure_def`, `coe_uniformNatProbMeasure_of_pos` …

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.ErdosKacHalaszMoments.ErdosKacMoments (Granville–Soundararajan Truncated Additive Model and Gaussian Moments). (15 declarations; Erdős & Kac 1940; Granville & Soundararajan 2003; Granville, Harper & Soundararajan 2018)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.ErdosKacHalaszMoments.ErdosKacMoments (Granville–Soundararajan Truncated Additive Model and Gaussian Moments). (15 declarations; Erdős & Kac 1940; Granville & Soundararajan 2003; Granville, Harper & Soundararajan 2018)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.ErdosKacHalaszMoments.ErdosKacMoments (Granville–Soundararajan Truncated Additive Model and Gaussian Moments). (15 declarations; Erdős & Kac 1940; Granville & Soundararajan 2003; Granville, Harper & Soundararajan 2018)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Elliott 1979](https://doi.org/10.1007/978-1-4612-9989-9), *Probabilistic Number Theory I*; [Erdős & Kac 1940](https://doi.org/10.2307/2371483), *The Gaussian Law of Errors in the Theory of Additive Number Theoretic Functions*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*; [Granville, Harper & Soundararajan 2018](https://doi.org/10.1112/s0010437x18007522), *A new proof of Halász’s theorem, and its consequences*


### Erdős–Kac Central Limit Theorem and Delange–Wintner Mean Values

`PaperLib.NumberTheory.Probabilistic.ErdosKacHalaszMoments.ErdosWintnerAdditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/ErdosKacHalaszMoments/ErdosWintnerAdditive.lean) · 13 public theorems · 0 definitions · 1,040 lines

This module establishes, unconditionally under standard Lean axioms, two classical pillars of probabilistic and multiplicative analytic number theory:

1. **Method-of-moments weak convergence and the Erdős–Kac CLT**: convergence of all polynomial moments to standard Gaussian moments implies weak convergence to `gaussianReal 0 1` via Lévy's continuity theorem and imaginary-exponential Taylor bounds, yielding the Erdős–Kac central limit theorem (both as weak convergence of empirical measures and as pointwise CDF / natural-density limits) for bounded strongly additive functions and for `ω(n)`;
2. **Wintner convolution and Delange–Selberg–Wintner Euler product mean values**: continuous-`x` Wintner convolution limits over `ℂ` and `ℝ`, the Delange–Selberg–Wintner Euler product theorem for `1`-bounded multiplicative functions, the Erdős–Wintner characteristic-function limit for strongly additive functions, and the asymptotic density `6 / π ^ 2` of squarefree integers.

**Main results**

- `PaperLib.NumberTheory.Probabilistic.tendsto_gaussian_of_tendsto_moments`: weak convergence of probability measures on `ℝ` to `gaussianReal 0 1` from convergence of all integer moments.
- `PaperLib.NumberTheory.Probabilistic.erdosKac_truncatedAdditive_tendstoInDistribution`: weak convergence of the Granville–Soundararajan truncated additive model to `gaussianReal 0 1`.
- `PaperLib.NumberTheory.Probabilistic.erdosKac_stronglyAdditive_centralLimit`, `PaperLib.NumberTheory.Probabilistic.erdosKac_stronglyAdditive_centralLimit_cdf`, `PaperLib.NumberTheory.Probabilistic.erdosKac_stronglyAdditive_centralLimit_cdf_div_x`: the Erdős–Kac central limit theorem for bounded strongly additive functions with diverging variance.
- `PaperLib.NumberTheory.Probabilistic.erdosKac_omega_centralLimit_normalLaw`, `PaperLib.NumberTheory.Probabilistic.erdosKac_omega_centralLimit_cdf`, `PaperLib.NumberTheory.Probabilistic.erdosKac_omega_centralLimit_cdf_div_x`: the classical Erdős–Kac central limit theorem for `ω(n)` in weak convergence, CDF, and counting forms.
- `PaperLib.NumberTheory.Probabilistic.wintner_convolution_meanValue_atTop`, `PaperLib.NumberTheory.Probabilistic.wintner_convolution_meanValue_real_atTop`: continuous Wintner convolution mean-value theorems over `ℂ` and `ℝ`.
- `PaperLib.NumberTheory.Probabilistic.delangeSelberg_meanBoundedMultiplicative`: the Delange–Selberg–Wintner Euler product theorem for `1`-bounded multiplicative functions.
- `PaperLib.NumberTheory.Probabilistic.erdosWintner_stronglyAdditive_charFun_meanValue`: the Erdős–Wintner characteristic-function limit for strongly additive functions.
- `PaperLib.NumberTheory.Probabilistic.squarefreeIndicator_meanValue`: asymptotic density `6 / π ^ 2` of squarefree positive integers.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; Tenenbaum 1995, *Introduction to Analytic and Probabilistic Number Theory*


### $p$-Adic Haar Measures, Matrix Euler Products, Volkenborn Moments, and Order-$0$ Distributions

`PaperLib.NumberTheory.Probabilistic.PadicHaarDistributionInterop.PadicHaarMeasureDistributionMomentBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/PadicHaarDistributionInterop/PadicHaarMeasureDistributionMomentBridge.lean) · 74 public theorems · 5 definitions · 1,234 lines

This module bridges additive Haar probability measures on $\mathbb{Z}_p$ and $p$-adic matrix spaces (`PaperLib.NumberTheory.CohenLenstra.padicIntHaarProb`, `padicMatrixHaarProb`) with locally constant functions, Volkenborn Riemann averages, Mahler moments, and `TauCeti`'s locally analytic distributions (`TauCeti.LocallyAnalyticDistribution`). All results are proved under standard Lean axioms without `sorry` or custom axioms.

**Main declarations**

- **Coset Haar measures and symmetries**: `NumberTheory.AmiceModifiedMahlerInterop.padicInt_coset_eq_preimage_toZModPow`, `padicInt_coset_eq_closedBall`, `padicInt_preimage_toZModPow_eq_closedBall`, `padicIntHaarProb_coset_eq_invPow`, `padicIntHaarProb_real_coset_eq_invPow`, `padicIntHaarProb_coset_add_left`, `padicIntHaarProb_unit_smul`, `padicIntHaarProb_pow_smul`.
- **Square and rectangular $p$-adic matrix Euler products**: `padicMatrixHaarProb_fullColSpan_eulerProd`, `padicRectMatrixHaarProb`, `measurable_rectMatrix_map_toZModPow`, `padicRectMatrixHaarProb_fullColRank_eulerProd`, `padicRectMatrixHaarProb_fullColRank_eq_zero_of_lt`.
- **Locally constant Haar/Volkenborn bridge and order-$0$ distribution comparison**: `padicRiemannAvg`, `exists_level_locallyConstant`, `padicHaar_locallyConstant_volterraMoment`, `tendsto_padicRiemannAvg_mahler`, `haarLevelMeasure`, `norm_toCLMEquiv_haarLevelMeasure`, `volkenbornDist`, `mem_range_ofMeasure_iff_bddAbove_coeff_amiceTransform`, `mem_range_ofMeasure_iff_bddAbove_stageSeminorm`, `volkenbornDist_notMem_range_ofMeasure`, `not_exists_abstractMeasure_padicHaar_ball`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.PadicHaarDistributionInterop.PadicHaarMeasureDistributionMomentBridge (p-Adic Haar Measures, Matrix Euler Products, Volkenborn Moments, and Order-0 Distributions). (15 declarations; Washington 1997; Neukirch 1999)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.PadicHaarDistributionInterop.PadicHaarMeasureDistributionMomentBridge (p-Adic Haar Measures, Matrix Euler Products, Volkenborn Moments, and Order-0 Distributions). (15 declarations; Washington 1997; Neukirch 1999)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.PadicHaarDistributionInterop.PadicHaarMeasureDistributionMomentBridge (p-Adic Haar Measures, Matrix Euler Products, Volkenborn Moments, and Order-0 Distributions). (15 declarations; Washington 1997; Neukirch 1999)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.PadicHaarDistributionInterop.PadicHaarMeasureDistributionMomentBridge (p-Adic Haar Measures, Matrix Euler Products, Volkenborn Moments, and Order-0 Distributions). (15 declarations; Washington 1997; Neukirch 1999)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.PadicHaarDistributionInterop.PadicHaarMeasureDistributionMomentBridge (p-Adic Haar Measures, Matrix Euler Products, Volkenborn Moments, and Order-0 Distributions). (14 declarations; Washington 1997; Neukirch 1999)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Koblitz 1977](https://doi.org/10.1007/978-1-4684-0047-2), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Binary Sum-of-Digits Differences and 2-Adic Valuation Identities

`PaperLib.NumberTheory.Probabilistic.SumOfDigits.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/SumOfDigits/Basic.lean) · 23 public theorems · 2 definitions · 347 lines

This module develops the forward and backward first differences `PaperLib.Nat.binaryDigitDiffSucc` and `PaperLib.Nat.binaryDigitDiffPred` of the binary sum-of-digits (Hamming-weight) function `Nat.popcount` from `PaperLib.Data.Nat.Popcount`, the carry / 2-adic valuation identity relating $s(n + 1) - s(n)$ to $v_2(n + 1)$, the congruence characterization of level sets $\{n : \Delta s(n) = k\}$, and the exact first-occurrence (`sInf`) and periodic-copy identities below $2^{1 - k}$.

**Main declarations**

- `PaperLib.Nat.binaryDigitDiffSucc`, `PaperLib.Nat.binaryDigitDiffSucc_def`: the 0-indexed forward difference `((n + 1).popcount : ℤ) - n.popcount`, with base evaluations `PaperLib.Nat.binaryDigitDiffSucc_zero` and `PaperLib.Nat.binaryDigitDiffSucc_one`, parity recurrences `PaperLib.Nat.binaryDigitDiffSucc_even` and `PaperLib.Nat.binaryDigitDiffSucc_odd`, and upper bound `PaperLib.Nat.binaryDigitDiffSucc_le_one`.
- `PaperLib.Nat.popcount_succ_add_padicValNat`, `PaperLib.Nat.binaryDigitDiffSucc_eq_one_sub_padicValNat`: the carry identity `(n + 1).popcount + padicValNat 2 (n + 1) = n.popcount + 1` and `binaryDigitDiffSucc n = 1 - padicValNat 2 (n + 1)`.
- `PaperLib.Nat.binaryDigitDiffSucc_eq_iff`, `PaperLib.Nat.binaryDigitDiffSucc_eq_iff'`, `PaperLib.Nat.binaryDigitDiffSucc_ne_of_one_lt`: modular congruence characterization of `binaryDigitDiffSucc n = k` for $k \le 1$, and impossibility for $1 < k$.
- `PaperLib.Nat.lt_binaryDigitDiffSucc_of_lt`, `PaperLib.Nat.sInf_binaryDigitDiffSucc_eq`, `PaperLib.Nat.binaryDigitDiffSucc_two_pow_add`, `PaperLib.Nat.binaryDigitDiffPred`, `PaperLib.Nat.binaryDigitDiffPred_def`, `PaperLib.Nat.sInf_binaryDigitDiffPred_eq`, `PaperLib.Nat.binaryDigitDiffPred_two_pow_add`: exact first-occurrence hitting times and dyadic periodic-copy identities in both 0-indexed and 1-indexed conventions.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Delange 1975](https://doi.org/10.5169/seals-47328), *Sur la fonction sommatoire de la fonction somme des chiffres*; [Bésineau 1972](https://doi.org/10.4064/aa-20-4-401-416), *Indépendance statistique d'ensembles liés à la fonction "somme des chiffres"*; [Mauduit & Rivat 2010](https://doi.org/10.4007/annals.2010.171.1591), *Sur un problème de Gelfond : la somme des chiffres des nombres premiers*


### Central Limit Theorem and Slutsky Deconvolution for Sum-of-Digits Correlations

`PaperLib.NumberTheory.Probabilistic.SumOfDigits.CentralLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/SumOfDigits/CentralLimit.lean) · 19 public theorems · 3 definitions · 814 lines

Flags: 1 formalization caveat

This module develops the binary one-block counting function `PaperLib.Nat.binaryOneBlockCount`, the standardized sum-of-digits correlation measure `PaperLib.Nat.standardizedSumOfDigitsMeasure`, a general Slutsky deconvolution transfer principle `PaperLib.MeasureTheory.ProbabilityMeasure.tendsto_scale_right_of_conv_tendsto`, explicit examples and counterexamples along alternating-bit and dyadic sequences, and the central limit theorem `PaperLib.Nat.hostenJanvresseDeLaRue_sumOfDigits_clt` (Spiegelhofer & Wallner 2023; Hosten, Janvresse & de la Rue 2024).

**Main declarations**

- `PaperLib.Nat.binaryOneBlockCount`, `PaperLib.Nat.binaryOneBlockCount_def`, `PaperLib.Nat.binaryOneBlockCount_zero`, `PaperLib.Nat.binaryOneBlockCount_one`, `PaperLib.Nat.binaryOneBlockCount_two_mul`, `PaperLib.Nat.binaryOneBlockCount_two_pow`, `PaperLib.Nat.binaryOneBlockCount_two_pow_mul`, `PaperLib.Nat.binaryOneBlockCount_pos_iff`: number of maximal contiguous blocks of `1`s in the base-`2` expansion of `t : ℕ`, its dyadic-scaling invariance, and its positivity characterization.
- `PaperLib.Nat.altBinarySum`, `PaperLib.Nat.altBinarySum_def`, `PaperLib.Nat.altBinarySum_zero`, `PaperLib.Nat.altBinarySum_succ`, `PaperLib.Nat.binaryOneBlockCount_altBinarySum`, `PaperLib.Nat.tendsto_binaryOneBlockCount_altBinarySum`: the alternating-bits sequence $t_k = \sum_{j=0}^k 4^j$, which has $k + 1$ maximal blocks of `1`s and therefore diverging binary one-block count.
- `PaperLib.Nat.standardizedSumOfDigitsMeasure`, `PaperLib.Nat.standardizedSumOfDigitsMeasure_coe`, `PaperLib.Nat.standardizedSumOfDigitsMeasure_two_mul`, `PaperLib.Nat.standardizedSumOfDigitsMeasure_two_pow`, `PaperLib.Nat.not_tendsto_standardizedSumOfDigitsMeasure_two_pow`: standardized correlation probability measures on $\mathbb{R}$, their dyadic-scaling invariance, and the failure of weak convergence to the standard Gaussian law $N(0, 1)$ along $t_k = 2^k$ (whose block count is identically $1$).
- `PaperLib.MeasureTheory.ProbabilityMeasure.tendsto_scale_right_of_conv_tendsto`: general Slutsky deconvolution transfer showing that weak convergence of rescaled convolutions $(\mu_0 * \nu_n) / \sigma_n \to \gamma$ with $s_n \to \infty$ and $\sigma_n / s_n \to 1$ implies weak convergence of the right factor $\nu_n / s_n \to \gamma$.
- `PaperLib.Nat.hostenJanvresseDeLaRue_sumOfDigits_clt`, `PaperLib.Nat.tendsto_standardizedSumOfDigitsMeasure_altBinarySum`: central limit theorem for `PaperLib.Nat.standardizedSumOfDigitsMeasure` when the binary one-block count diverges, proved via analytic transfer-matrix cumulant bounds and Lévy continuity, and its corollary on the alternating-bits sequence.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Drmota, Kauers & Spiegelhofer 2016](https://doi.org/10.1137/15m1041857), *On a Conjecture of Cusick Concerning the Sum of Digits of n and n + t*; [Bésineau 1972](https://doi.org/10.4064/aa-20-4-401-416), *Indépendance statistique d'ensembles liés à la fonction "somme des chiffres"*; [Mauduit & Rivat 2009](https://doi.org/10.1007/s11511-009-0040-0), *La somme des chiffres des carrés*


### Characteristic Functions and Variance Recurrence for Shifted Binary Digit Sums

`PaperLib.NumberTheory.Probabilistic.SumOfDigits.CharFun` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/SumOfDigits/CharFun.lean) · 23 public theorems · 2 definitions · 760 lines

Flags: 1 formalization caveat

This module develops the variance recurrence and analytic characteristic function for the shifted binary sum-of-digits correlation measure `PaperLib.Nat.sumOfDigitsMeasure` on `ℤ`.

**Main definitions**

- `PaperLib.Nat.sumOfDigitsVariance`: the variance $\mathrm{Var}_{\mu_t}(d \mapsto d)$ of the shifted binary sum-of-digits correlation measure $\mu_t$.
- `PaperLib.Nat.sumOfDigitsCharFun`: the analytic characteristic function $\varphi_t(z)$ on $\mathbb{C}$, defined recursively via the two-scale identities for $\gamma_t$.

**Main results**

- `PaperLib.Nat.sumOfDigitsVariance_two_mul`, `PaperLib.Nat.sumOfDigitsVariance_two_mul_add_one`: the dyadic variance recurrences $\sigma^2(2t) = \sigma^2(t)$ and $\sigma^2(2t + 1) = \frac{1}{2}(\sigma^2(t) + \sigma^2(t + 1)) + 1$.
- `PaperLib.Nat.hasSum_sumOfDigitsDensity_mul_exp`, `PaperLib.Nat.charFun_map_intCast_sumOfDigitsMeasure`, `PaperLib.Nat.charFun_map_intCast_div_sumOfDigitsMeasure`: exact agreement between `PaperLib.Nat.sumOfDigitsCharFun` and `MeasureTheory.charFun` for the pushed-forward correlation measures on $\mathbb{R}$.
- `PaperLib.Nat.differentiableOn_sumOfDigitsCharFun`, `PaperLib.Nat.deriv_sumOfDigitsCharFun_zero`, `PaperLib.Nat.iteratedDeriv_two_sumOfDigitsCharFun_zero`: holomorphicity of $\varphi_t$ on the open disk $B(0, 1/2) \subset \mathbb{C}$, with $\varphi_t(0) = 1$, $\varphi_t'(0) = 0$, and $\varphi_t''(0) = -\sigma^2(t)$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.SumOfDigits.CharFun (Characteristic Functions and Variance Recurrence for Shifted Binary Digit Sums). (15 declarations; Spiegelhofer & Wallner 2021; Hosten, Janvresse & de la Rue 2024; Mauduit & Rivat 2010)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.SumOfDigits.CharFun (Characteristic Functions and Variance Recurrence for Shifted Binary Digit Sums). (8 declarations; Spiegelhofer & Wallner 2021; Hosten, Janvresse & de la Rue 2024; Mauduit & Rivat 2010)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Spiegelhofer & Wallner 2021](https://doi.org/10.2422/2036-2145.202105_069), *The binary digits of n+t*; [Hosten, Janvresse & de la Rue 2024](https://doi.org/10.1214/22-aihp1346), *A central limit theorem for the variation of the sum of digits*; [Drmota & Gajdosik 1998](https://doi.org/10.5802/jtnb.216), *The distribution of the sum-of-digits function*; [Mauduit & Rivat 2010](https://doi.org/10.4007/annals.2010.171.1591), *Sur un problème de Gelfond : la somme des chiffres des nombres premiers*


### Binary Digit-Sum Correlations, Asymptotic Density Measures, and Cusick's Conjecture

`PaperLib.NumberTheory.Probabilistic.SumOfDigits.Correlation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/SumOfDigits/Correlation.lean) · 45 public theorems · 3 definitions · 976 lines

This module develops the correlation theory of the binary sum-of-digits (Hamming-weight) function `Nat.popcount` from `PaperLib.Data.Nat.Popcount` (Bésineau 1972; Cusick 1999; Drmota–Kauers–Spiegelhofer 2016): level sets `PaperLib.Nat.binaryDigitDiffSet` of shifted digit-sum differences $s(n + t) - s(n) = d$, the recursively defined asymptotic density `PaperLib.Nat.sumOfDigitsDensity`, the unconditional Bésineau existence theorem `PaperLib.Nat.hasAsymptoticDensity_binaryDigitDiffSet`, the induced probability mass function `PaperLib.Nat.sumOfDigitsMeasure` on $\mathbb{Z}$ with vanishing mean and explicit variance at $t = 1$, and the measure-theoretic bridge to `Nat.cusickSet`, `Nat.cusickDensity`, and `Nat.CusickConjecture` from `PaperLib.Data.Nat.CusickConjecture` together with unconditional base cases and sharpness witnesses.

**Main declarations**

- `PaperLib.Nat.binaryDigitDiffSet`, `PaperLib.Nat.binaryDigitDiffSet_def`, `PaperLib.Nat.mem_binaryDigitDiffSet_iff`, `PaperLib.Nat.binaryDigitDiffSet_zero`, `PaperLib.Nat.binaryDigitDiffSet_one`, `PaperLib.Nat.binaryDigitDiffSet_two_mul`, `PaperLib.Nat.binaryDigitDiffSet_two_mul_add_one`, `PaperLib.Nat.binaryDigitDiffSet_eq_empty_of_lt`: level sets $\{n \in \mathbb{N} \mid s(n + t) - s(n) = d\}$, base evaluations, even/odd splitting, and vanishing above $s(t)$.
- `PaperLib.Nat.sumOfDigitsDensity`, `PaperLib.Nat.sumOfDigitsDensity_zero`, `PaperLib.Nat.sumOfDigitsDensity_one`, `PaperLib.Nat.sumOfDigitsDensity_two_mul`, `PaperLib.Nat.sumOfDigitsDensity_two_mul_add_one`, `PaperLib.Nat.sumOfDigitsDensity_two_pow_mul`, `PaperLib.Nat.sumOfDigitsDensity_nonneg`, `PaperLib.Nat.sumOfDigitsDensity_eq_zero_of_lt`, `PaperLib.Nat.sumOfDigitsDensity_le_one`: recursive correlation density $\gamma_t(d)$, dyadic recurrences, nonnegativity, and upper vanishing above $s(t)$.
- `PaperLib.Nat.hasAsymptoticDensity_binaryDigitDiffSet`: unconditional existence of the asymptotic natural density $\delta(\{n \in \mathbb{N} \mid s(n + t) - s(n) = d\}) = \gamma_t(d)$.
- `PaperLib.Nat.hasSum_sumOfDigitsDensity`, `PaperLib.Nat.summable_sumOfDigitsDensity_natCast`, `PaperLib.Nat.tsum_sumOfDigitsDensity_natCast_eq_sum`, `PaperLib.Nat.sumOfDigitsMeasure`, `PaperLib.Nat.sumOfDigitsMeasure_apply`, `PaperLib.Nat.toReal_sumOfDigitsMeasure_apply`, `PaperLib.Nat.sumOfDigitsMeasure_zero`, `PaperLib.Nat.sumOfDigitsMeasure_one`, `PaperLib.Nat.sumOfDigitsMeasure_two_mul`, `PaperLib.Nat.sumOfDigitsMeasure_two_mul_add_one`, `PaperLib.Nat.sumOfDigitsMeasure_two_pow_mul`: the probability mass function $\mu_t \in \mathrm{PMF}(\mathbb{Z})$ and its recurrences.
- `PaperLib.Nat.integrable_sq_intCast_sumOfDigitsMeasure`, `PaperLib.Nat.integrable_intCast_sumOfDigitsMeasure`, `PaperLib.Nat.integral_intCast_sumOfDigitsMeasure`, `PaperLib.Nat.integral_sq_intCast_sumOfDigitsMeasure_one`, `PaperLib.Nat.variance_intCast_sumOfDigitsMeasure_one`, `PaperLib.Nat.toMeasure_nonneg_sumOfDigitsMeasure`, `PaperLib.Nat.measureReal_nonneg_sumOfDigitsMeasure`, `PaperLib.Nat.measureReal_nonneg_sumOfDigitsMeasure_eq_sum`, `PaperLib.Nat.hasAsymptoticDensity_cusickSet_sumOfDigitsMeasure`, `PaperLib.Nat.measureReal_nonneg_sumOfDigitsMeasure_eq_cusickDensity`: first and second moment integrability, vanishing mean $\mathbb{E}[X_t] = 0$, unit-shift second moment and variance $\mathrm{Var}[X_1] = 2$, and the tail-mass identification with `Nat.cusickDensity`.
- `PaperLib.Nat.cusickConjecture_iff_measureReal`, `PaperLib.Nat.cusickConjecture_iff_tsum_sumOfDigitsDensity`, `PaperLib.Nat.cusickConjecture_iff_odd_sumOfDigitsMeasure`, `PaperLib.Nat.half_lt_measureReal_sumOfDigitsMeasure_of_cusickConjecture`, `PaperLib.Nat.measureReal_nonneg_sumOfDigitsMeasure_zero`, `PaperLib.Nat.measureReal_nonneg_sumOfDigitsMeasure_one`, `PaperLib.Nat.measureReal_nonneg_sumOfDigitsMeasure_three`, `PaperLib.Nat.measureReal_nonneg_sumOfDigitsMeasure_two_pow`, `PaperLib.Nat.measureReal_pos_sumOfDigitsMeasure_one`: measure-theoretic characterizations of `Nat.CusickConjecture`, unconditional base cases ($t = 0, 1, 3, 2^k$), and strict-threshold sharpness at $t = 1$.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Bésineau 1972](https://doi.org/10.4064/aa-20-4-401-416), *Indépendance statistique d'ensembles liés à la fonction "somme des chiffres"*; [Drmota, Kauers & Spiegelhofer 2016](https://doi.org/10.1137/15m1041857), *On a Conjecture of Cusick Concerning the Sum of Digits of n and n + t*; [Delange 1975](https://doi.org/10.5169/seals-47328), *Sur la fonction sommatoire de la fonction somme des chiffres*


### Binary Block Decomposition, Transfer Matrices, and Cauchy Remainder Bounds

`PaperLib.NumberTheory.Probabilistic.SumOfDigits.TransferMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/SumOfDigits/TransferMatrix.lean) · 20 public theorems · 8 definitions · 1,166 lines

Flags: 2 formalization caveats

**Main definitions**

- `PaperLib.Nat.sumOfDigitsBlockNat`: natural number encoded by alternating `(a, b)` binary one-zero block lengths.
- `PaperLib.Nat.sumOfDigitsBlockMatrix`, `PaperLib.Nat.sumOfDigitsBlockVec`: $2 \times 2$ block transfer matrices and iterated transfer vectors for the binary characteristic-function recurrence.
- `PaperLib.Nat.sumOfDigitsProjectiveRatio`, `PaperLib.Nat.sumOfDigitsBlockLogSum`: projective ratio contraction and holomorphic logarithm branch for the transfer-matrix product.

**Main results**

- `PaperLib.Nat.exists_sumOfDigitsBlockNat`, `PaperLib.Nat.binaryOneBlockCount_le_of_variance_recurrence`: block decomposition of positive integers and linear lower bound on solutions of the binary variance recurrence.
- `PaperLib.Nat.sumOfDigitsBlockVec_eq_pair`: matrix-vector factorization of solutions to the binary characteristic-function recurrence.
- `PaperLib.Nat.differentiableOn_sumOfDigitsBlockLogSum`, `PaperLib.Nat.norm_sumOfDigitsBlockLogSum_le`, `PaperLib.Nat.sumOfDigitsBlockLogSum_zero`, `PaperLib.Nat.exp_sumOfDigitsBlockLogSum_eq`: holomorphicity, uniform linear norm bound, normalization at `0`, and exponential identity on the closed disk of radius `1 / 4000`.
- `PaperLib.Complex.norm_sub_quadratic_le_of_differentiableOn_closedBall`: quantitative Cauchy cubic Taylor remainder bound on a closed complex disk.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.SumOfDigits.TransferMatrix (Binary Block Decomposition, Transfer Matrices, and Cauchy Remainder Bounds). (15 declarations; Spiegelhofer & Wallner 2021; Hosten, Janvresse & de la Rue 2024; Mauduit & Rivat 2010)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.SumOfDigits.TransferMatrix (Binary Block Decomposition, Transfer Matrices, and Cauchy Remainder Bounds). (5 declarations; Spiegelhofer & Wallner 2021; Hosten, Janvresse & de la Rue 2024; Mauduit & Rivat 2010)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Spiegelhofer & Wallner 2021](https://doi.org/10.2422/2036-2145.202105_069), *The binary digits of n+t*; [Hosten, Janvresse & de la Rue 2024](https://doi.org/10.1214/22-aihp1346), *A central limit theorem for the variation of the sum of digits*; [Drmota & Gajdosik 1998](https://doi.org/10.5802/jtnb.216), *The distribution of the sum-of-digits function*; [Mauduit & Rivat 2010](https://doi.org/10.4007/annals.2010.171.1591), *Sur un problème de Gelfond : la somme des chiffres des nombres premiers*


### Turán–Kubilius Inequalities, Hardy–Ramanujan Normal Order, Wintner–Delange, and Erdős–Kac

`PaperLib.NumberTheory.Probabilistic.TuranKubiliusHalaszDelan.TuranKubiliusMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/TuranKubiliusHalaszDelan/TuranKubiliusMoments.lean) · 41 public theorems · 5 definitions · 1,438 lines

This module develops four central pillars of probabilistic and multiplicative analytic number theory under standard Lean axioms, building on canonical `PaperLib` carriers (`NumberTheory.TuranKubilius.*`, `ArithmeticFunction.cardDistinctFactors`, `ArithmeticFunction.cardFactors`, `Pretentious.IsPretentious`):

1. **Turán–Kubilius Variance & Concentration**: unnormalized variance bound (`NumberTheory.KneserKubiliusChamper.turanKubilius_additiveFunction_varianceBound`), bundled `ArithmeticFunction.IsAdditive` and real-valued forms, strongly additive prime-only variance (`626 * x * ∑ p ≤ x, ‖f p‖ ^ 2 / p`), Chebyshev–Markov exceptional-set bounds, and `L¹` mean-deviation bounds in `namespace NumberTheory.TuranKubilius`.
2. **Hardy–Ramanujan Pointwise Normal Order `log log n`**: self-centered Chebyshev concentration, pointwise normal order for `ω(n)` and `Ω(n)`, the headline theorem `NumberTheory.KneserKubiliusChamper.hardyRamanujan_omegaNormalOrder_logLogN`, and `Ω(n) - ω(n)` exceptional-set negligibility.
3. **Wintner & Delange–Wintner Mean-Value Theory**: hyperbola identity, Wintner convolution mean value (`ArithmeticFunction.wintner_convolution_meanValue`), Möbius inversion mean value, prime-power evaluations (`ArithmeticFunction.moebius_mul_apply_prime_pow_succ`, `ArithmeticFunction.moebius_mul_apply_prime`), `1`-bounded multiplicative summability and headline theorem `NumberTheory.KneserKubiliusChamper.delangeHalasz_meanValue_boundedMultiplicative`, and `Pretentious.isPretentious_one_of_summable_one_sub_prime_div`.
4. **Erdős–Kac Truncated Moments & Witnesses**: uniform local moment bound (`ArithmeticFunction.abs_centeredPrimeMoment_le_one`), CRT period product sum (`ArithmeticFunction.erdosKac_crt_period_product_sum`), empirical `1`st, `2`nd, and `k`-th central moment bounds for truncated `ω_z(n)` (`erdosKac_truncatedOmega_firstMoment_bound`, `erdosKac_truncatedOmega_secondMoment_bound`, `erdosKac_truncatedOmega_kthMoment_decomposition`), evaluation witnesses, `ArithmeticFunction.twoPointKernel` (`twoPointKernel_def` untagged; `@[simp]` `twoPointKernel_apply`, `_one`, `_two`), and Delange/Pretentious parity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`turanKubilius_additiveFunction_varianceBound`, `turanKubilius_arithmeticFunction_varianceBound`, `turanKubilius_additiveFunction_varianceBound_real`, `turanKubilius_stronglyAdditive_varianceBound`, `primePowerVarianceSq_stronglyAdditive_le`, `norm_primePowerMean_stronglyAdditive_sub_primeSum_sq_le`, `turanKubilius_stronglyAdditive_primeMean_varianceBound`, `turanKubilius_chebyshev_exceptionalCard_le`, `turanKubilius_chebyshev_exceptionalCard_real_le`, `turanKubilius_L1_meanDeviation_le`, `turanKubilius_L1_meanDeviation_real_le`, `hardyRamanujan_omega_selfCentered_chebyshevConcentration`, `hardyRamanujan_bigOmega_selfCentered_chebyshevConcentration`, `hardyRamanujan_omega_pointwiseNormalOrder`, `hardyRamanujan_bigOmega_pointwiseNormalOrder`, `bigOmega_sub_omega_exceptionalRatio_tendsto_zero`, `hardyRamanujan_omegaNormalOrder_logLogN`, `sum_Icc_zeta_mul_eq`, `wintner_convolution_meanValue`, `wintner_moebiusInversion_meanValue`, `isMultiplicative_moebius_mul`, `moebius_mul_apply_prime_pow_succ`, `moebius_mul_apply_prime`, `summable_moebius_mul_div_of_multiplicative`, `delangeHalasz_meanValue_boundedMultiplicative`, `isPretentious_one_of_summable_one_sub_prime_div`, `abs_centeredPrimeMoment_le_one`, `erdosKac_crt_period_product_sum`, `erdosKac_truncatedOmega_firstMoment_bound`, `erdosKac_truncatedOmega_secondMoment_bound`, `erdosKac_truncatedOmega_kthMoment_decomposition`, `cardFactors_twelve_eq_three`, `cardDistinctFactors_twelve_eq_two`, `wintner_zeta_meanValue_witness`, `twoPointKernel`, `twoPointKernel_def`, `twoPointKernel_apply`, `twoPointKernel_one`, `twoPointKernel_two`, `wintner_twoPointConvolution_meanValue_witness` …

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.TuranKubiliusHalaszDelan.TuranKubiliusMoments (Turán–Kubilius Inequalities, Hardy–Ramanujan Normal Order, Wintner–Delange, and Erdős–Kac). (15 declarations; Turán 1934; Erdős & Kac 1940; Granville, Harper & Soundararajan 2018)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.TuranKubiliusHalaszDelan.TuranKubiliusMoments (Turán–Kubilius Inequalities, Hardy–Ramanujan Normal Order, Wintner–Delange, and Erdős–Kac). (15 declarations; Turán 1934; Erdős & Kac 1940; Granville, Harper & Soundararajan 2018)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.TuranKubiliusHalaszDelan.TuranKubiliusMoments (Turán–Kubilius Inequalities, Hardy–Ramanujan Normal Order, Wintner–Delange, and Erdős–Kac). (11 declarations; Turán 1934; Erdős & Kac 1940; Granville, Harper & Soundararajan 2018)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Elliott 1979](https://doi.org/10.1007/978-1-4612-9989-9), *Probabilistic Number Theory I*; [Turán 1934](https://doi.org/10.1112/jlms/s1-9.4.274), *On a Theorem of Hardy and Ramanujan*; [Granville, Harper & Soundararajan 2018](https://doi.org/10.1112/s0010437x18007522), *A new proof of Halász’s theorem, and its consequences*; [Erdős & Kac 1940](https://doi.org/10.2307/2371483), *The Gaussian Law of Errors in the Theory of Additive Number Theoretic Functions*


### Sharper Turán–Kubilius Inequality, Mertens Asymptotics, and Hardy–Ramanujan Normal Order

`PaperLib.NumberTheory.Probabilistic.TuranKubiliusHardyRamanujan.TuranKubiliusOmega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Probabilistic/TuranKubiliusHardyRamanujan/TuranKubiliusOmega.lean) · 30 public theorems · 2 definitions · 1,331 lines

This module extends `PaperLib.NumberTheory.Probabilistic.Core.TuranKubiliusInequality` with:

- Real-valued and `AddCommGroup`-valued API for additive and strongly additive arithmetic functions, prime-factor decompositions for strongly and completely additive functions, and comparison properties of `ω` and `Ω` (`ω n ≤ Ω n`, additivity of `Ω - ω`, equality on squarefree integers).
- Effective Mertens second theorem and its explicit `O(1 / log x)` asymptotic error with the Meissel–Mertens constant.
- A direct prime-power covariance cancellation proof of a sharper real-valued Turán–Kubilius variance inequality (constant `56`), together with its unweighted-mean (`114`), strongly additive prime-only (`226`), and two-function covariance (`56`) forms.
- A general Hardy–Ramanujan normal order theorem for bounded nonnegative strongly additive functions, the classical `log (log x)` normal order theorems for `ω(n)` and `Ω(n)`, and the normal order bound for `Ω(n) - ω(n)` via its exact first moment `≤ 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`isAdditiveArithFn_real_iff`, `isStronglyAdditiveArithFn_real_iff`, `IsAdditiveArithFn.neg`, `IsAdditiveArithFn.sub`, `IsStronglyAdditiveArithFn.neg`, `IsStronglyAdditiveArithFn.sub`, `IsStronglyAdditiveArithFn.sum_primeFactors_eq`, `completelyAdditive_sum_primeFactors_eq`, `isStronglyAdditiveArithFn_omega_real`, `isAdditiveArithFn_bigOmega_real`, `isAdditiveArithFn_bigOmega_sub_omega`, `omega_le_bigOmega`, `omega_eq_bigOmega_of_squarefree`, `additive_omega_bigOmega_separation_witness`, `mertensSecond_effective_error_le`, `mertensSecond_asymptotic_invLog`, `mertensSecondSum_tendsto_atTop`, `sum_large_primePowers_inv_le_sharp`, `turanKubilius_additiveFunction_variance`, `abs_primePowerMean_sub_unweightedMean_le`, `turanKubilius_unweightedMean_variance`, `turanKubilius_stronglyAdditive_variance`, `turanKubilius_additiveFunction_covariance`, `stronglyAdditive_bounded_normalOrder`, `hardyRamanujan_omega_normalOrder_logLog`, `hardyRamanujan_bigOmega_normalOrder_logLog`, `firstMoment_bigOmega_sub_omega_le_one`, `hardyRamanujan_bigOmega_sub_omega_normalOrder`, `squarefree_omega_eq_bigOmega_witness`, `mertens_logLog_growth_witness`

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.TuranKubiliusHardyRamanujan.TuranKubiliusOmega (Sharper Turán–Kubilius Inequality, Mertens Asymptotics, and Hardy–Ramanujan Normal Order). (15 declarations; Turán 1934; Kubilius 1964)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Probabilistic.TuranKubiliusHardyRamanujan.TuranKubiliusOmega (Sharper Turán–Kubilius Inequality, Mertens Asymptotics, and Hardy–Ramanujan Normal Order). (15 declarations; Turán 1934; Kubilius 1964)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Elliott 1979](https://doi.org/10.1007/978-1-4612-9989-9), *Probabilistic Number Theory I*; [Turán 1934](https://doi.org/10.1112/jlms/s1-9.4.274), *On a Theorem of Hardy and Ramanujan*; [Kubilius 1964](https://doi.org/10.1090/mmono/011), *Probabilistic Methods in the Theory of Numbers*


