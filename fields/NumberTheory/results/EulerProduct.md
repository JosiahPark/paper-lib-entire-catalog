# Euler Product

Area `PaperLib.NumberTheory.EulerProduct` of DeepMind's PaperLib: 14 modules, 459 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChebyshevBias` | 50 | Aoki–Koyama Chebyshev Bias Framework and Weighted Prime Counting |
| `CriticalEulerProduct` | 33 | Satake-Parameterized Partial Euler Products, Central Tails, and Conrad's Identity |
| `HarmonicInterval` | 22 | Euler-Product Harmonic Lower Bounds and Interval Prime Reciprocal Sums |
| `LogIntegralPV` | 19 | Principal-Value Logarithmic Integral on `[0, 1)` |
| `MeisselMertens` | 26 | Quantitative Rational Mertens Estimates and the Meissel–Mertens Constant |
| `MertensArithmeticProgression` | 43 | Mertens's Theorem for Primes in Arithmetic Progressions |
| `MertensFirst` | 9 | Mertens' First Theorem, Asymptotic Constant, and Factorial Identities |
| `MertensProduct` | 38 | Generalized Truncated Mertens Products and the Generalized Mertens Third Theorem |
| `MoebiusFactor` | 33 | Set Coprimality, Coprime Factorizations, and Möbius Euler Products |
| `OmegaSummatory` | 13 | Summatory Function of Distinct Prime Factors and Mertens Estimates |
| `PositiveMertensProduct` | 17 | Quadratic Prime Euler Products and Positive-Sign Mertens Products |
| `PrimeDirichletTail` | 39 | Prime Dirichlet Tails and Asymptotic Covariance Sums |
| `PrimeSupport` | 64 | Prime-Supported Natural Number Sets, Coprime Splittings, and Conditional Euler Products |
| `TwoVariable` | 53 | Two-Variable Diagonal Divisor Sums and Euler Products |

### Aoki–Koyama Chebyshev Bias Framework and Weighted Prime Counting

`PaperLib.NumberTheory.EulerProduct.ChebyshevBias` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/ChebyshevBias.lean) · 50 public theorems · 9 definitions · 883 lines

This module formalizes the Aoki–Koyama asymptotic framework for Chebyshev's bias of real-valued prime-indexed sequences `c : ℕ → ℝ`, together with the weighted prime-counting function `π_s(x; q, a)` and its relation to the quadratic character `ZMod.χ₄`:

- `EulerProduct.ChebyshevBias.primeSqrtSum`: the prime square-root weighted partial sum $\sum_{p \le \lfloor x \rfloor} c(p) / \sqrt{p}$, with full linearity, congruence, and boundary API;
- `EulerProduct.ChebyshevBias.SignEquidistributed`: asymptotic sign equidistribution $\#\{p \le \lfloor x \rfloor : c(p) > 0\} / \#\{p \le \lfloor x \rfloor : c(p) < 0\} \to 1$, along with sign-congruence, negation/scaling invariance, and prime-density inference;
- `EulerProduct.ChebyshevBias.HasPositiveChebyshevBiasOn`, `EulerProduct.ChebyshevBias.HasNegativeChebyshevBiasOn`, and `EulerProduct.ChebyshevBias.IsChebyshevUnbiasedOn` (plus `atTop` abbreviations `HasPositiveChebyshevBias`, `HasNegativeChebyshevBias`, `IsChebyshevUnbiased`), together with negation equivalences, filter monotonicity, mutual exclusivity, and asymptotic inference helpers from `C * log (log x) + c₀ + o(1)` and `C * log (log x) + O(1)` asymptotics;
- `EulerProduct.ChebyshevBias.piWeighted`: the weighted prime-counting function $\pi_s(x; q, a) = \sum_{p \le \lfloor x \rfloor,\, p \equiv a \pmod q} p^{-s}$ and the exact character identity $\sum_{p \le \lfloor x \rfloor} \chi_4(p) / \sqrt{p} = \pi_{1/2}(x; 4, 1) - \pi_{1/2}(x; 4, 3)$;
- domain-authentic positive and negative witnesses for `SignEquidistributed`, `IsChebyshevUnbiased`, `HasPositiveChebyshevBias`, and `HasNegativeChebyshevBias`.

**Main declarations**

- `EulerProduct.ChebyshevBias.primeSqrtSum`, `EulerProduct.ChebyshevBias.primeSqrtSum_def`, `EulerProduct.ChebyshevBias.primeSqrtSum_neg`, `EulerProduct.ChebyshevBias.primeSqrtSum_add`, `EulerProduct.ChebyshevBias.primeSqrtSum_congr`
- `EulerProduct.ChebyshevBias.SignEquidistributed`, `EulerProduct.ChebyshevBias.signEquidistributed_neg`, `EulerProduct.ChebyshevBias.signEquidistributed_of_prime_densities`
- `EulerProduct.ChebyshevBias.HasPositiveChebyshevBiasOn`, `EulerProduct.ChebyshevBias.HasNegativeChebyshevBiasOn`, `EulerProduct.ChebyshevBias.IsChebyshevUnbiasedOn`, `EulerProduct.ChebyshevBias.HasPositiveChebyshevBias`, `EulerProduct.ChebyshevBias.HasNegativeChebyshevBias`, `EulerProduct.ChebyshevBias.IsChebyshevUnbiased`
- `EulerProduct.ChebyshevBias.hasPositiveChebyshevBiasOn_of_tendsto_sub_log_log`, `EulerProduct.ChebyshevBias.hasNegativeChebyshevBiasOn_of_tendsto_sub_log_log`, `EulerProduct.ChebyshevBias.hasPositiveChebyshevBiasOn_of_sub_log_log_isBigO`, `EulerProduct.ChebyshevBias.hasNegativeChebyshevBiasOn_of_sub_log_log_isBigO`
- `EulerProduct.ChebyshevBias.piWeighted`, `EulerProduct.ChebyshevBias.primeSqrtSum_chi4_eq_piWeighted_sub`
- `EulerProduct.ChebyshevBias.not_signEquidistributed_const_one`, `EulerProduct.ChebyshevBias.not_hasPositiveChebyshevBias_const_one`, `EulerProduct.ChebyshevBias.signEquidistributed_neg_one_pow_primeCount`, `EulerProduct.ChebyshevBias.isChebyshevUnbiased_neg_one_pow_primeCount`, `EulerProduct.ChebyshevBias.hasPositiveChebyshevBias_alt_add_inv_sqrt`, `EulerProduct.ChebyshevBias.hasNegativeChebyshevBias_neg_alt_sub_inv_sqrt`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Rubinstein & Sarnak 1994](https://doi.org/10.1080/10586458.1994.10504289), *Chebyshev's Bias*; [Granville & Martin 2006](https://doi.org/10.1080/00029890.2006.11920275), *Prime Number Races*


### Satake-Parameterized Partial Euler Products, Central Tails, and Conrad's Identity

`PaperLib.NumberTheory.EulerProduct.CriticalEulerProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/CriticalEulerProduct.lean) · 33 public theorems · 5 definitions · 1,470 lines

Flags: 1 formalization caveat

This module develops the analytic theory of Satake-parameterized partial Euler products for `Re s > 0` and on `Re s ≥ 1 / 2`, following Conrad (2005) and Sheth (2025):

- prime-power Satake coefficient sums `EulerProduct.satakeCoeffSum`, truncated Euler products `EulerProduct.partialEulerProd`, and logarithmic partial Euler products `EulerProduct.partialEulerLog` with `partialEulerProd_eq_exp_partialEulerLog`;
- complex differentiation of `partialEulerLog` and exact prime-power splittings into the von Mangoldt prime-power sum, `EulerProduct.secondMomentTail` (`√x < p ≤ x`), and `EulerProduct.higherPowerEulerTail` (`k ≥ 3`), with the uniform `O(x ^ (-(1 / 6)))` bound `norm_higherPowerEulerTail_le_inv_rpow`;
- shift-to-center estimates along `s = 1 / 2 + 1 / x` for `partialEulerLog` and `secondMomentTail`;
- the bridge from central Euler-logarithm asymptotics to Satake `1 / √p` sums, and Conrad's unconditional identity `L₀ = √2 * L(1 / 2, χ)` for quadratic Dirichlet characters.

**Main declarations**

- `EulerProduct.satakeCoeffSum`, `EulerProduct.partialEulerProd`, `EulerProduct.partialEulerLog`
- `EulerProduct.partialEulerProd_eq_exp_partialEulerLog`, `EulerProduct.hasDerivAt_partialEulerLog`
- `EulerProduct.secondMomentTail`, `EulerProduct.higherPowerEulerTail`, `EulerProduct.neg_sum_primesLE_log_mul_div_sub_eq`, `EulerProduct.partialEulerLog_eq_sum_add_secondMomentTail_add_higherPowerEulerTail`
- `EulerProduct.norm_higherPowerEulerTail_le_inv_rpow`, `EulerProduct.exists_norm_higherPowerEulerTail_le`
- `EulerProduct.tendsto_partialEulerLog_shift_half_inv_sub_half`, `EulerProduct.tendsto_secondMomentTail_half_of_mertens`, `EulerProduct.tendsto_secondMomentTail_shift_half_inv_of_mertens`
- `EulerProduct.tendsto_satake_sum_sqrt_of_partialEulerLog`, `EulerProduct.tendsto_prod_primesLE_quadraticChar_half_eq`

**Sources**: [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Conrad 2005](https://doi.org/10.4153/cjm-2005-012-6), *Partial Euler Products on the Critical Line*; [Gonek, Hughes & Keating 2007](https://doi.org/10.1215/s0012-7094-07-13634-2), *A hybrid Euler-Hadamard product for the Riemann zeta function*


### Euler-Product Harmonic Lower Bounds and Interval Prime Reciprocal Sums

`PaperLib.NumberTheory.EulerProduct.HarmonicInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/HarmonicInterval.lean) · 22 public theorems · 0 definitions · 363 lines

This module establishes the elementary harmonic lower bounds and divergence to $+\infty$ for the truncated prime Euler product $\prod_{p \le x} (1 - 1 / p)^{-1} = \prod_{p \le x} \frac{p}{p - 1}$, together with explicit $O(1 / \log x)$ real-cutoff and $O(1 / \log y)$ interval prime reciprocal sum estimates built on `EulerProduct.meisselMertensConstant`:

- finite Euler-product domination of harmonic sums $\log(N + 1) \le \sum_{n=1}^N \frac{1}{n} \le \prod_{p \le N} (1 - 1 / p)^{-1} = \prod_{p \le N} \frac{p}{p - 1}$;
- real-cutoff logarithmic lower bounds $\log x \le \prod_{p \le \lfloor x \rfloor} (1 - 1 / p)^{-1}$ for $x > 0$ and $\log(x + 1) \le \prod_{p \le \lfloor x \rfloor} (1 - 1 / p)^{-1}$ for $x \ge 2$, yielding divergence to $+\infty$ along both $\mathbb{N}$ and $\mathbb{R}$;
- real-cutoff prime reciprocal asymptotics over `(Icc 1 ⌊x⌋₊).filter Nat.Prime` with error bounded by $15 / \log x$ for $x \ge 2$, and interval prime reciprocal estimates on $(y, z]$ with error bounded by $30 / \log y$ for $2 \le y \le z$.

**Main declarations**

- `EulerProduct.sum_Icc_one_div_le_prod_prime_one_sub_inv`, `EulerProduct.sum_Icc_one_div_le_prod_prime_div_sub_one`, `EulerProduct.log_add_one_le_prod_prime_one_sub_inv`, `EulerProduct.log_add_one_le_prod_prime_div_sub_one`, `EulerProduct.log_le_prod_floor_prime_one_sub_inv`, `EulerProduct.log_le_prod_floor_prime_div_sub_one`, `EulerProduct.log_add_one_le_prod_floor_prime_one_sub_inv`, `EulerProduct.log_add_one_le_prod_floor_prime_div_sub_one`: harmonic and logarithmic lower bounds for the truncated prime Euler product.
- `EulerProduct.tendsto_prod_prime_one_sub_inv_atTop`, `EulerProduct.tendsto_prod_prime_div_sub_one_atTop`, `EulerProduct.tendsto_prod_floor_prime_one_sub_inv_atTop`, `EulerProduct.tendsto_prod_floor_prime_div_sub_one_atTop`: divergence of the prime Euler product to $+\infty$ along $\mathbb{N}$ and $\mathbb{R}$.
- `EulerProduct.abs_sum_prime_one_div_sub_log_log_sub_meisselMertens_le`, `EulerProduct.exists_abs_sum_prime_one_div_sub_log_log_sub_meisselMertens_le`, `EulerProduct.tendsto_sum_prime_one_div_sub_log_log`, `EulerProduct.abs_sum_sdiff_prime_one_div_sub_log_div_le`, `EulerProduct.exists_abs_sum_sdiff_prime_one_div_sub_log_div_le`, `EulerProduct.sum_sdiff_prime_one_div_two_five`: explicit real-cutoff and interval prime reciprocal sum estimates and concrete evaluation on $(2, 5]$.

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Mertens 1874](https://doi.org/10.1515/crll.1874.78.46), *Ein Beitrag zur analytischen Zahlentheorie*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*


### Principal-Value Logarithmic Integral on `[0, 1)`

`PaperLib.NumberTheory.EulerProduct.LogIntegralPV` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/LogIntegralPV.lean) · 19 public theorems · 1 definitions · 577 lines

This module develops the logarithmic integral `Real.logIntegralPV u = ∫ t in (0 : ℝ)..u, (log t)⁻¹` on the sub-unit interval `[0, 1)`, complementing `TauCeti.Real.logIntegral` (which uses lower endpoint `2` to avoid the non-integrable singularity at `t = 1`). On `(0, 1)` the logarithm is strictly negative and bounded away from `0` on `(0, u]` for every `u < 1`, so the integral from `0` to `u` converges absolutely without a principal-value cutoff.

**Main declarations**

- `Real.logIntegralPV`: the sub-unit logarithmic integral `∫ t in (0 : ℝ)..u, (Real.log t)⁻¹`, together with `Real.logIntegralPV_def`, `Real.logIntegralPV_zero`, `Real.logIntegralPV_neg_of_mem_Ioo`, `Real.logIntegralPV_nonpos_of_mem_Ico`, and `Real.intervalIntegrable_inv_log_zero_left`.
- `Real.integrableOn_rpow_sub_div_Ici`, `Real.integral_rpow_sub_div_Ici`, `Real.integrableOn_rpow_half_sub_div_Ici`, `Real.integral_rpow_half_sub_div_Ici`: horizontal ray change-of-variables identities `∫ y in Set.Ici σ₀, x ^ (c - y) / (c - y) = Real.logIntegralPV (x ^ (c - σ₀))` for `1 < x` and `c < σ₀`, specialized at `c = 1 / 2`.
- `Real.integrableOn_exp_neg_div_Ioi`, `Real.logIntegralPV_exp_neg`, `Real.logIntegralPV_eq_neg_integral_exp_neg_div`: exponential integral representation `Real.logIntegralPV (Real.exp (-a)) = -∫ s in Set.Ioi a, Real.exp (-s) / s` for `0 < a`.
- `Real.summable_pow_div_factorial_mul`, `Real.logIntegralPV_eq_eulerMascheroniConstant_add_log_add_tsum`, `Real.abs_logIntegralPV_sub_eulerMascheroniConstant_sub_log_le`: the Hardy–Finch power series expansion `Real.logIntegralPV u = γ + log |log u| + ∑' n, (log u)^(n+1) / ((n+1)! * (n+1))` on `(0, 1)` and explicit tail bound `|log u| * exp |log u|`.
- `Real.isBigO_logIntegralPV_sub_nhdsLT_one`, `Real.tendsto_logIntegralPV_sub_nhdsLT_one`, `Real.isBigO_logIntegralPV_rpow_neg_inv_sub`, `Real.tendsto_logIntegralPV_rpow_neg_inv_sub`: asymptotic expansion as `u → 1⁻` and along `u = x ^ (-(1 / x))` as `x → ∞`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


### Quantitative Rational Mertens Estimates and the Meissel–Mertens Constant

`PaperLib.NumberTheory.EulerProduct.MeisselMertens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/MeisselMertens.lean) · 26 public theorems · 3 definitions · 764 lines

Flags: 2 formalization caveats

This module develops explicit quantitative Mertens estimates over $\mathbb{Q}$, the prime reciprocal summatory function, classical prime logarithmic defects, the Meissel–Mertens constant, and its Euler–Mascheroni closed form:

- summability of prime reciprocal squares and the explicit tail bound $\sum_{p > x} 1 / p^2 \le \frac{4 \log 4}{x \log x}$ for $x > e$;
- the explicit first Mertens estimate $\bigl|\sum_{p \le \lfloor x \rfloor} \frac{\log p}{p} - \log x\bigr| \le 7$ for $x \ge 2$;
- `EulerProduct.mertensSecondSum`, `EulerProduct.primeLogDefect`, and `EulerProduct.meisselMertensConstant`, identified with `TauCeti.LFunctions.mertensConstant ℚ`;
- the refined second Mertens estimate $\bigl|M_2(x) - \log\log x - B\bigr| \le \frac{15}{\log x}$ for $x \ge 2$ and limit $M_2(x) - \log\log x \to B$;
- `NumberField.dedekindZeta_residue ℚ = 1` and the Euler–Mascheroni identity $B + \sum_{p = 0}^\infty d_p = \gamma$.

**Main declarations**

- `EulerProduct.summable_prime_one_div_sq`, `EulerProduct.summable_prime_gt_one_div_sq`, `EulerProduct.tsum_prime_gt_one_div_sq_le`
- `EulerProduct.abs_sum_primesLE_log_div_sub_log_le`
- `EulerProduct.mertensSecondSum`, `EulerProduct.primeLogDefect`, `EulerProduct.meisselMertensConstant`, `EulerProduct.meisselMertensConstant_eq_tauCeti_mertensConstant_rat`
- `EulerProduct.abs_mertensSecondSum_sub_log_log_sub_meisselMertensConstant_le`, `EulerProduct.tendsto_mertensSecondSum_sub_log_log`
- `EulerProduct.dedekindZeta_residue_rat`, `EulerProduct.meisselMertensConstant_eq_eulerMascheroni_add_tsum`, `EulerProduct.meisselMertensConstant_add_tsum_primeLogDefect`

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Mertens 1874](https://doi.org/10.1515/crll.1874.78.46), *Ein Beitrag zur analytischen Zahlentheorie*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


### Mertens's Theorem for Primes in Arithmetic Progressions

`PaperLib.NumberTheory.EulerProduct.MertensArithmeticProgression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/MertensArithmeticProgression.lean) · 43 public theorems · 6 definitions · 797 lines

Flags: 4 formalization caveats

This module develops the Meissel–Mertens asymptotic formula and Williams's (1974) Mertens product theorem for primes in a reduced residue class $b \pmod a$, unconditionally under standard Lean axioms (K. S. Williams, *Mertens' Theorem for Arithmetic Progressions*, J. Number Theory 6 (1974), 353–359):

- the prime reciprocal summatory function `EulerProduct.mertensAPSum` $M(x; a, b) = \sum_{p \le \lfloor x \rfloor,\, p \equiv b \pmod a} 1 / p$, the truncated Euler product `EulerProduct.mertensAPProd` $P(x; a, b) = \prod_{p \le \lfloor x \rfloor,\, p \equiv b \pmod a} (1 - 1 / p)$, and the logarithmic defect `EulerProduct.mertensAPLogDefect` $d_{a, b}(p) = -\log(1 - 1 / p) - 1 / p$ supported on primes $p \equiv b \pmod a$;
- the Meissel–Mertens estimate in arithmetic progressions: for $a \ge 1$ and $\gcd(a, b) = 1$, there exist $M \in \mathbb{R}$ and $C > 0$ such that $|M(x; a, b) - \varphi(a)^{-1} \log\log x - M| \le C / \log x$ for all $x \ge 2$, deduced from the Siegel–Walfisz theorem, prime-power comparison, and Abel summation;
- the asymptotic constants `EulerProduct.mertensAPSumConst` and `EulerProduct.mertensAPConst`, Williams's limit $P(x; a, b) (\log x)^{1 / \varphi(a)} \to C(a, b) > 0$, the asymptotic equivalence $P(x; a, b) \sim C(a, b) / (\log x)^{1 / \varphi(a)}$, the exponential-interval product limit $\prod_{e^{Ak} < p \le e^{Bk},\, p \equiv b \pmod a} (1 - 1 / p) \to (A / B)^{1 / \varphi(a)}$, and modulus-$1$ / concrete specializations.

**Main declarations**

- `EulerProduct.mertensAPSum`, `EulerProduct.mertensAPSum_of_lt_two`, `EulerProduct.mertensAPSum_nonneg`, `EulerProduct.mertensAPSum_mono`, `EulerProduct.mertensAPSum_congr`
- `EulerProduct.mertensAPProd`, `EulerProduct.mertensAPProd_of_lt_two`, `EulerProduct.mertensAPProd_pos`, `EulerProduct.mertensAPProd_ne_zero`, `EulerProduct.mertensAPProd_le_one`, `EulerProduct.mertensAPProd_antitone`, `EulerProduct.mertensAPProd_congr`
- `EulerProduct.mertensAPLogDefect`, `EulerProduct.mertensAPLogDefect_nonneg`, `EulerProduct.summable_mertensAPLogDefect`
- `EulerProduct.exists_mertensAPSum_sub_inv_totient_mul_log_log_bound`, `EulerProduct.mertensAPSumConst`, `EulerProduct.tendsto_mertensAPSum_sub_inv_totient_mul_log_log`
- `EulerProduct.mertensAPConst`, `EulerProduct.mertensAPConst_pos`, `EulerProduct.tendsto_mertensAPProd_mul_rpow_log`, `EulerProduct.isEquivalent_mertensAPProd`, `EulerProduct.tendsto_prod_primes_Ioc_modEq_one_sub_inv`

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Williams 1974](https://doi.org/10.1016/0022-314x(74)90032-8), *Mertens' theorem for arithmetic progressions*; [Languasco & Zaccagnini 2007](https://doi.org/10.1016/j.jnt.2006.12.015), *A note on Mertens' formula for arithmetic progressions*


### Mertens' First Theorem, Asymptotic Constant, and Factorial Identities

`PaperLib.NumberTheory.EulerProduct.MertensFirst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/MertensFirst.lean) · 9 public theorems · 1 definitions · 1,383 lines

Flags: 1 formalization caveat

This module develops Legendre's prime-power identity for `log (n!)`, the `O(√n log n)` asymptotic for the first-power divisor sum `∑_{p ≤ n} ⌊n / p⌋ log p`, the convergence of Mertens' first sum `∑_{p ≤ x} (log p) / p - log x` with arbitrary-power logarithmic error `O(1 / (log x)^A)` to the Mertens first constant `E`, and the exact closed-form identification `E = -γ - ∑_p (log p) / (p (p - 1))`.

**Main declarations**

- `EulerProduct.sum_primesLE_div_mul_log_eq_log_factorial_sub`
- `EulerProduct.sum_primesLE_div_mul_log_asymptotic`
- `EulerProduct.mertensFirstConstant`, `EulerProduct.mertensFirstConstant_def`
- `EulerProduct.exists_abs_sum_primesLE_log_div_sub_log_sub_mertensFirstConstant_le`
- `EulerProduct.tendsto_sum_primesLE_log_div_sub_log`, `EulerProduct.tendsto_mertensFirstSum_sub_log`
- `EulerProduct.mertensFirstSum_sub_log_sub_mertensFirstConstant_isBigO`
- `EulerProduct.mertensFirstConstant_eq_neg_eulerMascheroni_sub_primePowerLogDefect`
- `EulerProduct.sum_primesLE_div_mul_log_sub_asymptotic`

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Mertens 1874](https://doi.org/10.1515/crll.1874.78.46), *Ein Beitrag zur analytischen Zahlentheorie*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


### Generalized Truncated Mertens Products and the Generalized Mertens Third Theorem

`PaperLib.NumberTheory.EulerProduct.MertensProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/MertensProduct.lean) · 38 public theorems · 3 definitions · 728 lines

Flags: 2 formalization caveats

This module develops generalized prime logarithmic defects, generalized truncated Mertens Euler products, and the generalized Mertens third theorem:

- the all-domain logarithmic Taylor remainder upper bound $-\log(1 - u) - u \le u^2 / (1 - u)$ for every $u < 1$ (complementing `Real.neg_log_one_sub_sub_nonneg` and the $0 \le u < 1$ bound `Real.neg_log_one_sub_sub_le`), together with `EulerProduct.mertensLogDefect` and its summability for every $b \in \mathbb{R}$;
- the generalized truncated Mertens Euler product `EulerProduct.mertensGenProd` $P_b(x) = \prod_{b < p \le \lfloor x \rfloor} (1 - b / p)$, its positivity, reciprocal product representation, and classical $b = 1$ specializations;
- the asymptotic base constant `EulerProduct.mertensGenConst` $c(b) > 0$ (satisfying $c(0) = e^{-B}$ and $c(1) = e^{-\gamma}$), the generalized Mertens third theorem limits $P_b(x) (\log x)^b \to c(b)^b$ and $P_b(x)^{-1} / (\log x)^b \to c(b)^{-b}$ for $b > 0$, quantitative $O(1 / \log x)$ error bounds on $[2, \infty)$, and classical $b = 1$ corollaries.

**Main declarations**

- `EulerProduct.neg_log_one_sub_sub_le`, `EulerProduct.mertensLogDefect`, `EulerProduct.mertensLogDefect_one_eq_primeLogDefect`, `EulerProduct.mertensLogDefect_nonneg`, `EulerProduct.summable_mertensLogDefect`
- `EulerProduct.mertensGenProd`, `EulerProduct.mertensGenProd_pos`, `EulerProduct.inv_mertensGenProd_eq_prod_div_sub`, `EulerProduct.mertensGenProd_one_eq_prod_prime`, `EulerProduct.inv_mertensGenProd_one_eq_prod_prime_div_sub_one`
- `EulerProduct.mertensGenConst`, `EulerProduct.mertensGenConst_pos`, `EulerProduct.mertensGenConst_one`, `EulerProduct.inv_mertensGenConst_one`
- `EulerProduct.tendsto_mertensGenProd_mul_rpow_log`, `EulerProduct.tendsto_inv_mertensGenProd_div_rpow_log`, `EulerProduct.exists_abs_mertensGenProd_mul_rpow_log_sub_le`, `EulerProduct.exists_abs_inv_mertensGenProd_div_rpow_log_sub_le`
- `EulerProduct.tendsto_prod_prime_one_sub_one_div_mul_log`, `EulerProduct.tendsto_prod_prime_div_sub_one_div_log`, `EulerProduct.exists_abs_prod_prime_one_sub_one_div_mul_log_sub_le`, `EulerProduct.exists_abs_prod_prime_div_sub_one_div_log_sub_le`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Mertens 1874](https://doi.org/10.1515/crll.1874.78.46), *Ein Beitrag zur analytischen Zahlentheorie*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Molteni 2002](https://doi.org/10.1215/s0012-7094-02-11114-4), *Upper and lower bounds at s=1 for certain Dirichlet series with Euler product*


### Set Coprimality, Coprime Factorizations, and Möbius Euler Products

`PaperLib.NumberTheory.EulerProduct.MoebiusFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/MoebiusFactor.lean) · 33 public theorems · 3 definitions · 397 lines

Extends `PaperLib.NumberTheory.EulerProduct.PrimeSupport` with set-wise coprimality `Nat.CoprimeToSet`, canonical coprime factorization predicates `Nat.IsCoprimeFactorization`, the order isomorphism `Nat.primeSupportOrderIso` between sets of primes and prime-supported sets, unconditional convergence and non-vanishing criteria for Möbius Euler products over arbitrary prime complements, and smooth-number limits for norm-summable coprime-multiplicative series.

**Main declarations**

- `Nat.CoprimeToSet`, `Nat.coprimeToSet_def`, `Nat.coprimeToSet_iff`, `Nat.coprimeToSet_iff_coprimeToSet_primeSupportSet`, `Nat.coprimeToSet_iff_mem_primeSupportSet_compl`, `Nat.coprimeToSet_primeFactors_iff`, `Nat.coprimeToSet_coe_finset_iff`, `Nat.five_coprimeToSet_two_nine`, `Nat.not_six_coprimeToSet_two_nine`.
- `Nat.IsCoprimeFactorization`, `Nat.isCoprimeFactorization_def`, `Nat.isCoprimeFactorization_iff`, `Nat.isCoprimeFactorization_primeSupportSet_compl`, `Nat.isCoprimeFactorization_primeSupportSet_iff`, `Nat.primeSupportOrderIso`, `Nat.isCoprimeFactorization_primeSupportSet_two_witness`, `Nat.not_isCoprimeFactorization_same_two_witness`.
- `EulerProduct.summable_norm_primes_of_summable_mul_moebius`, `EulerProduct.summable_norm_primes_compl_of_summable_mul_moebius`, `EulerProduct.summable_norm_primes_of_summable_mul_moebius_sq`, `EulerProduct.multipliable_one_sub_primes_compl`, `EulerProduct.multipliable_one_sub_primes`, `EulerProduct.tprod_one_sub_ne_zero_iff_of_summable_norm`, `EulerProduct.hasProd_one_sub_compl_of_summable_mul_moebius`, `EulerProduct.tsum_mul_moebius_primeSupportSet_compl_eq_tprod`, `EulerProduct.tsum_mul_moebius_eq_tprod`, `EulerProduct.hasSum_smoothNumbers_succ_eq_prod`, `EulerProduct.tendsto_tsum_smoothNumbers_succ`, `EulerProduct.tendsto_prod_primesBelow_tsum_prime_pow`.

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [Molteni 2002](https://doi.org/10.1215/s0012-7094-02-11114-4), *Upper and lower bounds at s=1 for certain Dirichlet series with Euler product*


### Summatory Function of Distinct Prime Factors and Mertens Estimates

`PaperLib.NumberTheory.EulerProduct.OmegaSummatory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/OmegaSummatory.lean) · 13 public theorems · 0 definitions · 352 lines

Establishes the elementary divisor-swap summatory identity, boundary evaluations, two-sided Mertens comparisons, refined asymptotic formula with the Meissel--Mertens constant, average-order limit, and global Mertens-type `O(N log log N)` bounds for the distinct-prime-factor counting function `ω = ArithmeticFunction.cardDistinctFactors`.

**Main declarations**

- `ArithmeticFunction.sum_Icc_cardDistinctFactors_eq`: `∑ n ∈ Finset.Icc 1 N, ω n = ∑ p ∈ Nat.primesLE N, N / p`.
- `ArithmeticFunction.sum_Icc_cardDistinctFactors_zero`, `ArithmeticFunction.sum_Icc_cardDistinctFactors_one`, `ArithmeticFunction.sum_Icc_cardDistinctFactors_two`, `ArithmeticFunction.sum_Icc_cardDistinctFactors_six`: concrete evaluations for `N = 0, 1, 2, 6`.
- `ArithmeticFunction.primeCounting_le_sum_Icc_cardDistinctFactors`: elementary lower bound `Nat.primeCounting N ≤ ∑ n ∈ Finset.Icc 1 N, ω n`.
- `ArithmeticFunction.sum_Icc_cardDistinctFactors_le_mul_mertensSecondSum`, `ArithmeticFunction.mul_mertensSecondSum_sub_primeCounting_le`: two-sided comparison `N * M₂(N) - π(N) ≤ ∑ n ∈ Icc 1 N, ω n ≤ N * M₂(N)`.
- `ArithmeticFunction.exists_pos_const_sum_Icc_cardDistinctFactors_le`: global explicit bound `∑ n ∈ Finset.Icc 1 N, (ω n : ℝ) ≤ C * N * log (log N)` for all `N ≥ 3`.
- `ArithmeticFunction.isBigO_sum_Icc_cardDistinctFactors`: `(fun N : ℕ ↦ ∑ n ∈ Finset.Icc 1 N, (ω n : ℝ)) =O[atTop] fun N ↦ N * log (log N)`.
- `ArithmeticFunction.sum_Icc_cardDistinctFactors_sub_mertens_isBigO`: refined asymptotic `(∑ n ∈ Icc 1 N, ω n) - N * log (log N) - B * N =O[atTop] (N / log N)`.
- `ArithmeticFunction.tendsto_sum_Icc_cardDistinctFactors_div_mul_log_log`, `ArithmeticFunction.isTheta_sum_Icc_cardDistinctFactors`: average-order limit `(∑ n ∈ Icc 1 N, ω n) / (N * log (log N)) → 1` and exact `Θ`-order.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Turán 1934](https://doi.org/10.1112/jlms/s1-9.4.274), *On a Theorem of Hardy and Ramanujan*; [Erdős & Kac 1940](https://doi.org/10.2307/2371483), *The Gaussian Law of Errors in the Theory of Additive Number Theoretic Functions*; [Mertens 1874](https://doi.org/10.1515/crll.1874.78.46), *Ein Beitrag zur analytischen Zahlentheorie*


### Quadratic Prime Euler Products and Positive-Sign Mertens Products

`PaperLib.NumberTheory.EulerProduct.PositiveMertensProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/PositiveMertensProduct.lean) · 17 public theorems · 0 definitions · 624 lines

This module develops the quadratic prime Euler product for $1 / \zeta(2) = 6 / \pi^2$ and the positive-sign Mertens product asymptotics:

- the algebraic factorization $1 + 1 / p = (1 - 1 / p^2) \cdot p / (p - 1)$ across arbitrary finite sets of primes;
- the quadratic prime Euler product limit $\prod_{1 \le p \le \lfloor x \rfloor} (1 - 1 / p^2) \to 6 / \pi^2$ together with the monotone positivity bound and explicit $O(1 / N)$ / $O(1 / x)$ tail bounds;
- the positive-sign Mertens product asymptotics $\frac{1}{\log x} \prod_{1 \le p \le \lfloor x \rfloor} (1 + 1 / p) = \frac{6 e^\gamma}{\pi^2} + O(1 / \log x)$ for real cutoffs $x \ge 2$ and its strict discrete counterpart $\frac{1}{\log n} \prod_{p < n} (1 + 1 / p) = \frac{6 e^\gamma}{\pi^2} + O(1 / \log n)$ for $n \ge 2$;
- logarithmic inversion to the Euler--Mascheroni constant $\log\!\left(\frac{\pi^2}{6 \log n} \prod_{p < n} (1 + 1 / p)\right) = \gamma + O(1 / \log n)$, accompanied by strict positivity of the logarithm argument for $n \ge 2$ and concrete evaluation witnesses at $n = 6$ ($x = 5$).

**Main declarations**

- `EulerProduct.prod_prime_one_add_inv_eq_mul`
- `EulerProduct.tendsto_prod_prime_one_sub_inv_sq_nat`, `EulerProduct.tendsto_prod_prime_one_sub_inv_sq`, `EulerProduct.prod_prime_one_sub_inv_sq_sub_nonneg`, `EulerProduct.abs_prod_prime_one_sub_inv_sq_sub_le_inv`, `EulerProduct.abs_prod_prime_one_sub_inv_sq_sub_le`, `EulerProduct.exists_abs_prod_prime_one_sub_inv_sq_sub_le`, `EulerProduct.prod_prime_five_one_sub_inv_sq`
- `EulerProduct.tendsto_prod_prime_one_add_inv_div_log`, `EulerProduct.exists_abs_prod_prime_one_add_inv_div_log_sub_le`, `EulerProduct.exists_abs_prod_prime_lt_one_add_inv_div_log_sub_le`, `EulerProduct.tendsto_prod_prime_lt_one_add_inv_div_log`, `EulerProduct.prod_prime_lt_six_one_add_inv`
- `EulerProduct.pi_sq_div_six_mul_prod_prime_lt_one_add_inv_pos`, `EulerProduct.tendsto_log_pi_sq_div_six_mul_prod_prime_lt_one_add_inv_div_log`, `EulerProduct.exists_abs_log_pi_sq_div_six_mul_prod_prime_lt_sub_le`, `EulerProduct.isBigO_log_pi_sq_div_six_mul_prod_prime_lt_sub_eulerMascheroniConstant`

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Mertens 1874](https://doi.org/10.1515/crll.1874.78.46), *Ein Beitrag zur analytischen Zahlentheorie*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Molteni 2002](https://doi.org/10.1215/s0012-7094-02-11114-4), *Upper and lower bounds at s=1 for certain Dirichlet series with Euler product*


### Prime Dirichlet Tails and Asymptotic Covariance Sums

`PaperLib.NumberTheory.EulerProduct.PrimeDirichletTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/PrimeDirichletTail.lean) · 39 public theorems · 5 definitions · 1,302 lines

Flags: 3 formalization caveats

This module develops prime Dirichlet series tails near $s = 1$, explicit Chebyshev-weighted prime sum bounds, the asymptotic expansion of $\sum_{p > y} p^{-(1+t)}$ as $t \to 0^+$ with $t \log(2y) \to 0$, and diagonal and off-diagonal asymptotic limits for covariance sums of dyadic prime differences $p^{-(1/2 + t)} - p^{-(1/2 + 2t)}$:

- integrability of $u \mapsto (\log u) e^{-u}$ on $(0, \infty)$ and the asymptotic constant `EulerProduct.primeReciprocalSeriesConstant`;
- explicit prime sum bounds `EulerProduct.sum_primesLE_log_div_sqrt_le`, `EulerProduct.sum_primesLE_inv_sub_inv_rpow_le`, and `EulerProduct.inv_rpow_half_add_sub_two_mul_le`;
- `EulerProduct.primeFullSum` and `EulerProduct.primeTailSum`, their summability for $t > 0$, truncation splitting, and the $t \to 0^+$ asymptotic `EulerProduct.tendsto_primeFullSum_sub_log_inv` via Abel summation against `EulerProduct.mertensSecondSum`;
- the prime tail approximation `EulerProduct.tendsto_primeTailSum_sub_log_inv` under $y \ge 1$, $t > 0$, $t \log(2y) \to 0$;
- `EulerProduct.primeDiffTerm` and `EulerProduct.primeCovSum`, decomposition into four prime tails, and the diagonal ($\log(9/8)$) and off-diagonal ($0$) covariance limits;
- active positive and negative witnesses.

**Main declarations**

- `EulerProduct.integrableOn_log_mul_exp_neg_Ioi`, `EulerProduct.primeReciprocalSeriesConstant`, `EulerProduct.primeReciprocalSeriesConstant_def`
- `EulerProduct.sum_primesLE_log_div_sqrt_le`, `EulerProduct.sum_primesLE_inv_sub_inv_rpow_le`, `EulerProduct.inv_rpow_half_add_sub_two_mul_le`
- `EulerProduct.primeFullSum`, `EulerProduct.primeFullSum_def`, `EulerProduct.primeTailSum`, `EulerProduct.primeTailSum_def`, `EulerProduct.summable_prime_inv_one_add`, `EulerProduct.summable_prime_gt_inv_one_add`, `EulerProduct.primeTailSum_eq_primeFullSum_sub`
- `EulerProduct.tendsto_primeFullSum_sub_log_inv`, `EulerProduct.tendsto_primeTailSum_sub_log_inv`
- `EulerProduct.primeDiffTerm`, `EulerProduct.primeDiffTerm_def`, `EulerProduct.primeCovSum`, `EulerProduct.primeCovSum_def`, `EulerProduct.summable_primeDiffTerm_mul`, `EulerProduct.summable_prime_gt_primeDiffTerm_mul`, `EulerProduct.primeCovSum_eq_primeTailSum`, `EulerProduct.tendsto_primeCovSum_sub_log_ratio`, `EulerProduct.tendsto_primeCovSum_diag`, `EulerProduct.tendsto_primeCovSum_offDiag`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Molteni 2002](https://doi.org/10.1215/s0012-7094-02-11114-4), *Upper and lower bounds at s=1 for certain Dirichlet series with Euler product*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


### Prime-Supported Natural Number Sets, Coprime Splittings, and Conditional Euler Products

`PaperLib.NumberTheory.EulerProduct.PrimeSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/PrimeSupport.lean) · 64 public theorems · 5 definitions · 802 lines

Extends `Mathlib.NumberTheory.SmoothNumbers` and `Mathlib.NumberTheory.EulerProduct.Basic` with arbitrary prime-supported sets `Nat.primeSupportSet P`, prime supports `Nat.supportPrimes S`, canonical coprime splitting bijections, finitary Euler products under prime-power cutoffs, partial-sum decompositions and conditional `Tendsto` Euler products, and absolute-convergence splitting bridges.

**Main declarations**

- `Nat.primeSupportSet`, `Nat.primeSupportSet_def`, `Nat.mem_primeSupportSet_iff`, `Nat.primeSupportSet_coe_finset`, `Nat.smoothNumbers_succ_eq_primeSupportSet`, `Nat.primeSupportSet_compl_eq_coprime`, `Nat.supportPrimes`, `Nat.supportPrimes_primeSupportSet`, `Nat.six_mem_primeSupportSet_two_three`, `Nat.five_notMem_primeSupportSet_two_three`.
- `Nat.primeSupportSetEquiv`, `Nat.eq_primeSupportSetEquiv_symm_fst_of_mul`, `Nat.eq_primeSupportSetEquiv_symm_snd_of_mul`, `Nat.factoredNumbersCoprimeEquiv`, `Nat.factoredNumbersIccEquiv`, `Nat.sum_Icc_eq_sum_factoredNumbers_mul`.
- `EulerProduct.dvd_prod_pow_of_mem_factoredNumbers_of_ne_zero`, `EulerProduct.sum_divisors_prod_pow_eq_prod_Iic`, `EulerProduct.sum_factoredNumbers_eq_prod_Iic`, `EulerProduct.hasSum_factoredNumbers_eq_prod_Iic`, `EulerProduct.tsum_factoredNumbers_eq_prod_Iic`.
- `EulerProduct.sum_Icc_eq_sum_factoredNumbers_mul_coprime`, `EulerProduct.tendsto_sum_Icc_of_finite_factoredSupport`, `EulerProduct.tendsto_sum_Icc_of_primePow_cutoff`, `EulerProduct.tendsto_sum_Icc_two_cutoff_witness`.
- `EulerProduct.hasSum_primeSupportSet_of_summable`, `EulerProduct.hasSum_split_of_summable`, `EulerProduct.tsum_split_of_summable`, `EulerProduct.tsum_eq_prod_mul_tsum_primeSupportSet_compl`, `EulerProduct.hasProd_compl_primeSupportSet_of_summable`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [de Bruijn 1951](https://doi.org/10.1016/s1385-7258(51)50008-2), *On the Number of Positive Integers ≤ x and Free of Prime Factors > y*


### Two-Variable Diagonal Divisor Sums and Euler Products

`PaperLib.NumberTheory.EulerProduct.TwoVariable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerProduct/TwoVariable.lean) · 53 public theorems · 2 definitions · 788 lines

This module formalizes two-variable diagonal divisor sums $g_K(m) = \sum_{l f = m} K(l, f)$, their algebraic and order properties, the canonical coprime antidiagonal multiplication equivalence, prime-power evaluations, Dirichlet convolution and divisor-count specializations, double-series regrouping via `HasSum.sum_divisorsAntidiagonal`, the two-variable Euler product theorem, scaled two-variable Euler products over complete normed fields, and Chinese Remainder Theorem factorizations for periodic congruence sums over $\{0, \dots, M_1 M_2 - 1\}$.

**Main declarations**

- `EulerProduct.twoVarDiagonal`, `EulerProduct.twoVarDiagonal_def`, `EulerProduct.twoVarDiagonal_eq_sum_divisors`, `EulerProduct.divisorsAntidiagonalMulEquiv`, `EulerProduct.twoVarDiagonal_mul_of_coprime`, `EulerProduct.twoVarDiagonal_prime_pow`: two-variable diagonal divisor sum, coprime antidiagonal bijection, coprime multiplicativity, and prime-power evaluation.
- `EulerProduct.twoVarDiagonal_arithmeticFunction_mul`, `EulerProduct.twoVarDiagonal_mul_self_of_mul`, `EulerProduct.twoVarDiagonal_monoidHom_mul_self`: Dirichlet convolution bridge and multiplicative divisor-count specializations for separable product kernels.
- `EulerProduct.hasSum_pnat_twoVarDiagonal_of_hasSum`, `EulerProduct.hasSum_twoVarDiagonal_of_hasSum`, `EulerProduct.summable_prod_pnat_norm_of_iterated`, `EulerProduct.summable_norm_twoVarDiagonal`, `EulerProduct.tsum_twoVarDiagonal_eq_tsum_tsum`, `EulerProduct.tsum_twoVarDiagonal_prime_pow`: topological double-series regrouping, norm summability, Fubini identity, and prime-power series evaluation.
- `EulerProduct.twoVarEulerProduct_hasProd`, `EulerProduct.twoVarEulerProduct_tprod`: two-variable Euler product theorem (`HasProd` and topological infinite-product forms).
- `EulerProduct.twoVarEulerProduct_hasProd_of_scaled_prime`, `EulerProduct.twoVarEulerProduct_tprod_of_scaled_prime`, `EulerProduct.twoVarEulerProduct_hasProd_of_scaled`, `EulerProduct.twoVarEulerProduct_tprod_of_scaled`, `EulerProduct.sum_range_mul_mod_of_coprime`, `EulerProduct.sum_range_mul_of_coprime_of_periodic`: scaled two-variable Euler products over complete normed fields and Chinese Remainder Theorem factorization for periodic sums.
- `EulerProduct.twoVarDiagonal_int_add_six`, `EulerProduct.sum_range_mul_mod_int_six`: concrete evaluation witnesses over $\mathbb{Z}$.

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Jacquet, Piatetski-Shapiro & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*; [Molteni 2002](https://doi.org/10.1215/s0012-7094-02-11114-4), *Upper and lower bounds at s=1 for certain Dirichlet series with Euler product*


