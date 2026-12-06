# Selberg Delange

Area `PaperLib.NumberTheory.SelbergDelange` of DeepMind's PaperLib: 16 modules, 384 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Applications` | 28 | Unconditional Selberg--Delange Theorems, Sathe--Selberg Moments, and Divisor Powers |
| `Cofactor` | 31 | Selberg--Delange Co-Factor Extraction and Multiplicative Euler Products |
| `ConvolutionTransfer` | 8 | Logarithmic and Natural Dirichlet Convolution Transfer |
| `DivisorAsymptotics` | 10 | Unconditional Selberg--Wirsing and Piltz Divisor-Power Asymptotics |
| `DivisorPower` | 63 | Generalized Divisor Functions of Complex Order and Dirichlet Powers of Zeta |
| `HankelContour` | 24 | Hankel's Keyhole Contour Integral for the Reciprocal Gamma Function |
| `KeyholeTransfer` | 5 | Keyhole-to-Hankel Contour Shift and Monotone Tauberian Differencing |
| `KoukoulopoulosMultiplicative` | 34 | Koukoulopoulos's Asymptotic Formula for Multiplicative Functions |
| `PrimeFactorWeights` | 65 | Prime-Factor Exponential Weights, Real Divisor Powers, and Co-Factor Series |
| `PrimePowerSums` | 19 | Prime-Power Summatory Bounds and Reciprocal Sums for Distinct Prime Factors |
| `ResidueClassEuler` | 60 | Euler Products and Analytic Cofactors for Primes in Residue Classes |
| `ResidueClassPrimes` | 5 | Asymptotic Counts for Integers with Prime Factors in Residue Classes |
| `RieszPerron` | 13 | Holomorphic Primitives on Rectangles and Exact Riesz–Perron Formulas |
| `RieszTransfer` | 1 | Selberg–Delange Hankel Contour Transfer via Iterated Riesz Means |
| `SatheSelberg` | 15 | Uniform Sathe–Selberg Asymptotics in the Triple-Logarithmic Range |
| `SatheSelbergLower` | 3 | Uniform Sathe–Selberg Lower Bound in the Double-Logarithmic Range |

### Unconditional Selberg--Delange Theorems, Sathe--Selberg Moments, and Divisor Powers

`PaperLib.NumberTheory.SelbergDelange.Applications` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/Applications.lean) · 28 public theorems · 1 definitions · 514 lines

This module combines the Selberg--Delange co-factor Euler product theory with unconditional divisor-power asymptotics and Dirichlet convolution transfer to establish the unconditional Selberg--Delange summatory package at positive real orders $r > 0$ (and quantitative $O(x (\log x)^{k - 2})$ remainders at integer orders $k \ge 1$), together with classical applications to Sathe--Selberg prime-factor moments and Ramanujan--Wilson moments of real powers of the divisor function.

**Main declarations**

- `ArithmeticFunction.selbergDelangeConst`, `ArithmeticFunction.selbergDelangeConst_eq_LSeries_selbergDelangeCofactor_one`, `ArithmeticFunction.exists_norm_sum_Icc_div_sub_selbergDelangeConst_le`, `ArithmeticFunction.tendsto_sum_Icc_selbergDelangeConst`, `ArithmeticFunction.exists_norm_sum_Icc_natCast_sub_selbergDelangeConst_le`
- `ArithmeticFunction.tendsto_sum_Icc_rpow_omega`, `ArithmeticFunction.exists_abs_sum_Icc_pow_omega_sub_le`, `ArithmeticFunction.exists_abs_sum_Icc_two_pow_omega_sub_le`, `ArithmeticFunction.tendsto_sum_Icc_moebius_sq_mul_pow_omega`, `ArithmeticFunction.exists_abs_sum_Icc_moebius_sq_sub_le`, `ArithmeticFunction.tendsto_sum_Icc_pow_bigOmega`
- `ArithmeticFunction.tendsto_sum_Icc_cardDivisors_rpow`, `ArithmeticFunction.tendsto_sum_Icc_inv_cardDivisors`, `ArithmeticFunction.exists_abs_sum_Icc_cardDivisors_sq_sub_le`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*; [Wirsing 1967](https://doi.org/10.1007/bf02280301), *Das asymptotische Verhalten von Summen über multiplikative Funktionen. II*


### Selberg--Delange Co-Factor Extraction and Multiplicative Euler Products

`PaperLib.NumberTheory.SelbergDelange.Cofactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/Cofactor.lean) · 31 public theorems · 1 definitions · 561 lines

Algebraic and analytic co-factor extraction theory of the Selberg--Delange method over binomial rings and $\mathbb{C}$, establishing the multiplicative prime-power summability criterion and extending co-factor Dirichlet series and Euler products across $\mathrm{Re}(s) = 1$ toward $\mathrm{Re}(s) = 1 / 2$.

**Main declarations**

- `ArithmeticFunction.selbergDelangeCofactor`, `ArithmeticFunction.eq_selbergDelangeCofactor_iff`, `ArithmeticFunction.isMultiplicative_selbergDelangeCofactor_iff`, `ArithmeticFunction.selbergDelangeCofactor_prime_pow`, `ArithmeticFunction.selbergDelangeCofactor_prime`
- `EulerProduct.summable_norm_of_prime_pow`, `EulerProduct.eulerProduct_hasProd_of_prime_pow`, `EulerProduct.hasProd_primes_one_sub_inv_sq`
- `ArithmeticFunction.LSeriesSummable_selbergDelangeCofactor`, `ArithmeticFunction.differentiableOn_LSeries_selbergDelangeCofactor`, `ArithmeticFunction.LSeries_eq_mul_riemannZetaPow`, `ArithmeticFunction.LSeries_selbergDelangeCofactor_eulerProduct_hasProd`, `ArithmeticFunction.LSeries_selbergDelangeCofactor_ne_zero`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*


### Logarithmic and Natural Dirichlet Convolution Transfer

`PaperLib.NumberTheory.SelbergDelange.ConvolutionTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/ConvolutionTransfer.lean) · 8 public theorems · 0 definitions · 628 lines

This module establishes quantitative and asymptotic Dirichlet convolution transfer theorems on logarithmic and natural summatory scales: if $L(g, \sigma_0)$ converges absolutely at some real $\sigma_0 < 1$, summatory asymptotics and logarithmic-scale error bounds for $a$ transfer to $g * a$ with leading factor $L(g, 1) = \sum_{d = 1}^\infty g(d) / d$.

**Main declarations**

- `ArithmeticFunction.sum_Icc_mul_eq_sum_sum`, `ArithmeticFunction.sum_Icc_mul_div_eq_sum_sum`
- `Real.log_rpow_le_of_sqrt_le`
- `ArithmeticFunction.LSeriesSummable_ofReal_iff_summable_norm_mul_rpow`, `ArithmeticFunction.LSeries_one_eq_tsum_div`
- `ArithmeticFunction.exists_norm_sum_Icc_mul_div_sub_le`
- `ArithmeticFunction.exists_norm_sum_Icc_mul_sub_le`, `ArithmeticFunction.tendsto_sum_Icc_mul`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*; [Wirsing 1967](https://doi.org/10.1007/bf02280301), *Das asymptotische Verhalten von Summen über multiplikative Funktionen. II*


### Unconditional Selberg--Wirsing and Piltz Divisor-Power Asymptotics

`PaperLib.NumberTheory.SelbergDelange.DivisorAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/DivisorAsymptotics.lean) · 10 public theorems · 2 definitions · 958 lines

Unconditional summatory formulas for $\tau_r(n) / n$ and $\tau_r(n)$ at all real orders $r > 0$, and the quantitative Piltz error bound at all integer orders $k \ge 1$.

**Main declarations**

- `ArithmeticFunction.exists_abs_sum_Icc_divisorPow_div_sub_le`, `ArithmeticFunction.exists_norm_sum_Icc_divisorPow_ofReal_div_sub_le`
- `ArithmeticFunction.tendsto_sum_Icc_divisorPow`, `ArithmeticFunction.exists_sum_Icc_divisorPow_le`, `ArithmeticFunction.tendsto_sum_Icc_divisorPow_div`, `ArithmeticFunction.tendsto_sum_Icc_divisorPow_ofReal`, `ArithmeticFunction.exists_norm_sum_Icc_divisorPow_ofReal_le`
- `ArithmeticFunction.exists_abs_sum_Icc_divisorPow_natCast_sub_le`, `ArithmeticFunction.exists_abs_sum_Icc_zeta_pow_sub_le`, `ArithmeticFunction.exists_norm_sum_Icc_divisorPow_natCast_complex_sub_le`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Wirsing 1967](https://doi.org/10.1007/bf02280301), *Das asymptotische Verhalten von Summen über multiplikative Funktionen. II*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*


### Generalized Divisor Functions of Complex Order and Dirichlet Powers of Zeta

`PaperLib.NumberTheory.SelbergDelange.DivisorPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/DivisorPower.lean) · 63 public theorems · 5 definitions · 831 lines

This module develops the algebraic, order-theoretic, and Dirichlet-series theory of generalized divisor functions $\tau_z$ over commutative binomial rings and $\mathbb{C}$, together with the canonical Euler-product logarithm $\mathcal{L}_\zeta(s)$ and holomorphic complex powers $\zeta(s)^z = \exp(z\,\mathcal{L}_\zeta(s))$ of the Riemann zeta function on $\mathrm{Re}(s) > 1$:

- **Multichoose identities (`Ring`)**: Chu--Vandermonde (`Ring.add_multichoose_eq`), hockey-stick (`Ring.sum_range_multichoose`), and absorption (`Ring.mul_sum_range_multichoose`).
- **Generalized divisor functions (`ArithmeticFunction.divisorPow`)**: defined over any commutative binomial semiring by $\tau_z(0) = 0$ and $\tau_z(n) = \prod_{p \mid n} \mathrm{multichoose}(z, v_p(n))$ for $n \ge 1$, with multiplicativity, prime-power evaluations, ring-homomorphism transport, and specializations $\tau_0 = 1$, $\tau_1 = \zeta$, $\tau_2 = \sigma_0$, $\tau_{-1} = \mu$.
- **Chu--Vandermonde convolution group law**: $\tau_z * \tau_w = \tau_{z + w}$ (`ArithmeticFunction.divisorPow_mul`), the Dirichlet unit `ArithmeticFunction.divisorPowUnit`, the group homomorphism `ArithmeticFunction.divisorPowMonoidHom`, $k$-fold powers $\tau_z^{*k} = \tau_{k \cdot z}$, and the Piltz specialization $\tau_k = \zeta^k$.
- **Selberg's logarithmic identity**: $\tau_z(n) \log n = z \sum_{d m = n} \tau_z(d)\,\Lambda(m)$ for complex and real orders (`ArithmeticFunction.divisorPow_mul_log`, `ArithmeticFunction.divisorPow_real_mul_log`, `ArithmeticFunction.pmul_log_divisorPow`).
- **Norm domination and subpolynomial growth**: positivity and monotonicity in real orders, majorization $|\tau_z(n)| \le \tau_{|z|}(n)$ (`ArithmeticFunction.norm_divisorPow_le`), and subpolynomial growth $|\tau_z(n)| \le C_\varepsilon n^\varepsilon$ (`ArithmeticFunction.exists_norm_divisorPow_le_mul_rpow`).
- **Canonical zeta logarithm, complex powers, and Euler product**: `Complex.logRiemannZeta` and `Complex.riemannZetaPow` on $\mathrm{Re}(s) > 1$, absolute convergence and exact abscissa at $r > 0$ (`ArithmeticFunction.LSeriesSummable_divisorPow_iff`), negative-binomial Euler product (`ArithmeticFunction.LSeries_divisorPow_eulerProduct_hasProd`), and $L(\tau_z, s) = \zeta(s)^z$ (`ArithmeticFunction.LSeries_divisorPow_eq_riemannZetaPow`).

**Main declarations**

- `Ring.add_multichoose_eq`, `Ring.sum_range_multichoose`, `Ring.mul_sum_range_multichoose`
- `ArithmeticFunction.divisorPow`, `ArithmeticFunction.isMultiplicative_divisorPow`, `ArithmeticFunction.map_divisorPow`, `ArithmeticFunction.ofReal_divisorPow`
- `ArithmeticFunction.divisorPow_zero_left`, `ArithmeticFunction.divisorPow_one_left`, `ArithmeticFunction.divisorPow_two_left`, `ArithmeticFunction.divisorPow_neg_one_left`
- `ArithmeticFunction.divisorPow_mul`, `ArithmeticFunction.divisorPowUnit`, `ArithmeticFunction.divisorPowMonoidHom`, `ArithmeticFunction.divisorPow_pow`, `ArithmeticFunction.divisorPow_natCast`
- `ArithmeticFunction.divisorPow_mul_log`, `ArithmeticFunction.divisorPow_real_mul_log`, `ArithmeticFunction.divisorPow_real_mul_log_eq_mul_sum_divisorsAntidiagonal`, `ArithmeticFunction.pmul_log_divisorPow`
- `ArithmeticFunction.divisorPow_nonneg`, `ArithmeticFunction.divisorPow_mono_left`, `ArithmeticFunction.divisorPow_pos`, `ArithmeticFunction.norm_divisorPow_le`, `ArithmeticFunction.exists_norm_divisorPow_le_mul_rpow`
- `Complex.logRiemannZeta`, `Complex.riemannZetaPow`, `Complex.differentiableOn_logRiemannZeta`, `Complex.exp_logRiemannZeta`, `Complex.hasSum_primes_neg_log_logRiemannZeta`, `Complex.logRiemannZeta_eq_tsum_primes`
- `ArithmeticFunction.LSeriesSummable_divisorPow`, `ArithmeticFunction.LSeriesSummable_divisorPow_iff`, `ArithmeticFunction.LSeries_divisorPow_eulerProduct_hasProd`, `ArithmeticFunction.LSeries_divisorPow_eulerProduct_tprod`, `ArithmeticFunction.LSeries_divisorPow_eq_riemannZetaPow`, `ArithmeticFunction.re_LSeries_divisorPow_ofReal`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*


### Hankel's Keyhole Contour Integral for the Reciprocal Gamma Function

`PaperLib.NumberTheory.SelbergDelange.HankelContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/HankelContour.lean) · 24 public theorems · 6 definitions · 952 lines

This module formalizes Hankel's keyhole contour integral around $(-\infty, 0]$ for $1 / \Gamma(z)$, its exponential truncation remainder, and the Selberg–Delange singularity expansion.

**Main declarations**

- `Complex.hankelLowerRayIntegrand`, `Complex.hankelCircleIntegrand`, `Complex.hankelUpperRayIntegrand`, `Complex.hankelTruncIntegral`, `Complex.hankelIntegral`: branch integrands and truncated/improper Hankel contour integrals.
- `Complex.integrableOn_exp_neg_mul_cpow_Ici`, `Complex.hankelTruncIntegral_eq_sin_add_circle`, `Complex.hankelIntegral_eq_sin_add_circle`, `Complex.tendsto_hankelTruncIntegral_atTop`: branch-jump sine representation and improper truncation limit.
- `Complex.differentiable_hankelIntegral`, `Complex.hankelIntegral_eq_of_pos`, `Complex.hankelIntegral_eq_inv_Gamma`, `Complex.exists_norm_inv_Gamma_sub_hankelTruncIntegral_le`: entirety, radius invariance, `hankelIntegral r z = (Gamma z)⁻¹`, and $O(e^{-M / 2})$ remainder.
- `Complex.hankelSingularityIntegral`, `Complex.hankelSingularityIntegral_sub_one_pow`, `Complex.exists_norm_hankelSingularityIntegral_sub_sum_le`: shifted singularity integral and asymptotic $(\log x)^{z - 1 - k}$ expansion.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*


### Keyhole-to-Hankel Contour Shift and Monotone Tauberian Differencing

`PaperLib.NumberTheory.SelbergDelange.KeyholeTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/KeyholeTransfer.lean) · 5 public theorems · 0 definitions · 1,451 lines

This module proves two reusable analytic-number-theoretic transfer tools used in the Selberg–Delange method:

1. **Keyhole-to-Hankel contour shift** (`Complex.keyhole_hankel_contour_shift`): for a function $H$ holomorphic on an open rectangle $(1 - 2\rho, 5/2) \times (-(T+1), T+1)$ and $\beta > 0$, the truncated vertical integral $(2\pi)^{-1} \int_{-T}^T H(c + it)(c - 1 + it)^{-\beta} x^{c - 1 + it}\,dt$ shifts onto the Hankel singularity integral `Complex.hankelSingularityIntegral ρ H β x` plus top, bottom, and left boundary segments.
2. **Monotone Tauberian differencing** (`Real.exists_asymp_of_monotone_integral_asymp` and `Real.exists_asymp_of_iterated_monotone_integral`): recovers logarithmic-power asymptotic expansions for a monotone function $g_0$ on $[0, \infty)$ from an asymptotic expansion for its primitive $g_1(x) = \int_0^x g_0(t)\,dt$ (and iterates $k$ times from $x^{k+1}$ down to $x$).

**Main declarations**

- `Complex.keyhole_hankel_contour_shift`: Keyhole contour deformation equating a truncated vertical Perron integral to `Complex.hankelSingularityIntegral` plus boundary integrals.
- `Real.exists_asymp_of_monotone_integral_asymp`: One-step monotone differencing halving the logarithmic saving exponent $E \mapsto E/2$.
- `Real.exists_asymp_of_iterated_monotone_integral`: $k$-step monotone differencing from $x^{k+1}(\log x)^{\alpha - 2^k}$ to $x(\log x)^{\alpha - 1}$ with leading factor $(k+1)!$.
- `Complex.keyhole_hankel_contour_shift_zero`: Non-vacuity check for $H = 0$.
- `Real.monotone_integral_asymp_id`: Concrete check of monotone differencing on $g_0(x) = x$.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*


### Koukoulopoulos's Asymptotic Formula for Multiplicative Functions

`PaperLib.NumberTheory.SelbergDelange.KoukoulopoulosMultiplicative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/KoukoulopoulosMultiplicative.lean) · 34 public theorems · 4 definitions · 626 lines

Flags: 1 formalization caveat

This module formalizes the uniform Selberg--Delange asymptotic expansion of Dimitris Koukoulopoulos (2019) for complex-valued multiplicative functions $f \colon \mathbb{N} \to \mathbb{C}$ bounded by divisor-power functions $|f(n)| \le \tau_k(n)$ ($k > 0$) whose prime-weighted Chebyshev sums satisfy $\sum_{p \le y} f(p) \log p = \alpha y + O_A(y / (\log y)^A)$ for $y \ge Q > 2$. Under such prime-average cancellation hypotheses, $\sum_p |f(p) - \alpha| / p$ may diverge, so the leading Euler-product constant converges conditionally in natural prime order $N \to \infty$ over `Nat.primesLE N` rather than unconditionally over `Nat.Primes`.

**Main declarations**

- **Ordered Euler-product constant (under standard Lean axioms)**: `ArithmeticFunction.eulerProductLocalFactor`, `ArithmeticFunction.eulerProductPartial`, `ArithmeticFunction.orderedEulerProductConst`, `ArithmeticFunction.HasOrderedEulerProduct`, `ArithmeticFunction.HasOrderedEulerProduct.orderedEulerProductConst_eq`, `ArithmeticFunction.summable_prime_pow_div_of_norm_le_divisorPow`, `ArithmeticFunction.hasOrderedEulerProduct_of_hasProd`, `ArithmeticFunction.hasOrderedEulerProduct_selbergDelangeConst`.
- **Prime-density bound and Gamma-pole vanishing (under standard Lean axioms)**: `ArithmeticFunction.norm_le_of_prime_log_sum_asymptotic`, `ArithmeticFunction.koukoulopoulos_mainTerm_eq_zero_of_neg_nat`, `ArithmeticFunction.koukoulopoulos_mainTerm_eq_zero_of_zero`.
- **Main theorem and corollaries (under standard Lean axioms)**: `ArithmeticFunction.koukoulopoulos_multiplicative_asymptotic`, `ArithmeticFunction.koukoulopoulos_multiplicative_asymptotic_forall_A`, `ArithmeticFunction.koukoulopoulos_multiplicative_asymptotic_zero_avg`.
- **Base-case witnesses and sharpness counterexamples (under standard Lean axioms)**: `ArithmeticFunction.hasOrderedEulerProduct_one_zeta`, `ArithmeticFunction.orderedEulerProductConst_one_zeta`, `ArithmeticFunction.exists_norm_sum_zeta_sub_main_le`, `ArithmeticFunction.not_koukoulopoulos_bound_zeta_zero_avg`, `ArithmeticFunction.not_koukoulopoulos_bound_without_prime_avg`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*; [Wirsing 1967](https://doi.org/10.1007/bf02280301), *Das asymptotische Verhalten von Summen über multiplikative Funktionen. II*


### Prime-Factor Exponential Weights, Real Divisor Powers, and Co-Factor Series

`PaperLib.NumberTheory.SelbergDelange.PrimeFactorWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/PrimeFactorWeights.lean) · 65 public theorems · 5 definitions · 694 lines

Multiplicative prime-factor exponential weights $\omega_z$, $\omega_z^{\mathrm{sf}}$, and $\Omega_z$ together with real-power divisor functions $d_\alpha(n) = d(n)^\alpha$, and the Sathe--Selberg and Ramanujan--Wilson co-factor Dirichlet series, Euler products at $s = 1$, special values $6 / \pi^2$, and strict real positivity on $(0, \infty)$ and $(0, 2)$.

**Main declarations**

- `ArithmeticFunction.omegaPow`, `ArithmeticFunction.squarefreeOmegaPow`, `ArithmeticFunction.bigOmegaPow`, `ArithmeticFunction.cardDivisorsRpow`
- `ArithmeticFunction.LSeries_selbergDelangeCofactor_omegaPow_one_hasProd`, `ArithmeticFunction.LSeries_selbergDelangeCofactor_omegaPow_two_one`, `ArithmeticFunction.re_LSeries_selbergDelangeCofactor_omegaPow_ofReal_one_pos`
- `ArithmeticFunction.LSeries_selbergDelangeCofactor_squarefreeOmegaPow_one_hasProd`, `ArithmeticFunction.LSeries_selbergDelangeCofactor_squarefreeOmegaPow_one_one`, `ArithmeticFunction.re_LSeries_selbergDelangeCofactor_squarefreeOmegaPow_ofReal_one_pos`
- `ArithmeticFunction.LSeries_selbergDelangeCofactor_bigOmegaPow_one_hasProd`, `ArithmeticFunction.LSeries_selbergDelangeCofactor_bigOmegaPow_one_ne_zero`, `ArithmeticFunction.re_LSeries_selbergDelangeCofactor_bigOmegaPow_ofReal_one_pos`
- `ArithmeticFunction.LSeries_selbergDelangeCofactor_cardDivisorsRpow_one_hasProd`, `ArithmeticFunction.LSeries_selbergDelangeCofactor_cardDivisorsRpow_two_one`, `ArithmeticFunction.re_LSeries_selbergDelangeCofactor_cardDivisorsRpow_one_pos`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*


### Prime-Power Summatory Bounds and Reciprocal Sums for Distinct Prime Factors

`PaperLib.NumberTheory.SelbergDelange.PrimePowerSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/PrimePowerSums.lean) · 19 public theorems · 4 definitions · 1,286 lines

Elementary (under standard Lean axioms) analytic and combinatorial building blocks for the uniform Sathe–Selberg theorem:

1. Rational-prime bridges from `TauCeti`'s Prime Ideal Theorem and Mertens's theorem over `ℚ` to `Chebyshev.theta`, `Nat.primeCounting`, and `Nat.primesLE`.
2. Convergent prime series bounds for `∑_{p ≤ N} (log p) / p^2`, `∑_{p ≤ N} 1 / p^2`, and `∑_{p ≤ x} 1 / (p - 1)`.
3. Log-weighted sum identities and bounds on the level sets `omegaSet j N` and `sqfreeOmegaSet j N` of integers `1 ≤ m ≤ N` with `ω(m) = j`, together with the weighted prime-power function `thetaTilde x = ∑_{p^a ≤ x} a * log p`.
4. Inductive factorial-weighted bounds for the reciprocal sums `∑_{b ≤ z, sqfree, ω(b) = j} 1 / b` (lower bound) and `∑_{b ≤ N, ω(b) = j} 1 / b` (upper bound).

**Main declarations**

- `ArithmeticFunction.theta_isEquivalent_id`, `ArithmeticFunction.primeCounting_floor_isEquivalent_div_log`, `ArithmeticFunction.exists_abs_sum_primesLE_inv_sub_log_log_le`: rational-prime PNT and Mertens bridges from `TauCeti`.
- `ArithmeticFunction.exists_sum_primesLE_log_div_sq_le`, `ArithmeticFunction.sum_primesLE_inv_sq_le_two`, `ArithmeticFunction.exists_sum_primesLE_inv_pred_sub_log_log_le`: convergent prime-series bounds.
- `ArithmeticFunction.omegaSet`, `ArithmeticFunction.sqfreeOmegaSet`, `ArithmeticFunction.thetaTilde`: level sets for `ω(m) = j` and weighted prime-power summatory function.
- `ArithmeticFunction.exists_thetaTilde_upper_bound`: asymptotic upper bound `thetaTilde x ≤ (1 + δ) * x` for large `x`.
- `ArithmeticFunction.sum_sqfreeOmegaSet_log_ge_of_theta_ge`: logarithmic lower bound for `sqfreeOmegaSet k ⌊y⌋₊`.
- `ArithmeticFunction.factorial_mul_sum_sqfreeOmegaSet_inv_ge`: inductive lower bound for `j! * ∑_{b ≤ z, sqfree, ω(b) = j} 1 / b`.
- `ArithmeticFunction.sum_omegaSet_log_le_sum_thetaTilde`: logarithmic upper bound for `omegaSet k ⌊y⌋₊`.
- `ArithmeticFunction.factorial_mul_sum_omegaSet_inv_le`: inductive upper bound for `j! * ∑_{b ≤ N, ω(b) = j} 1 / b`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Wirsing 1967](https://doi.org/10.1007/bf02280301), *Das asymptotische Verhalten von Summen über multiplikative Funktionen. II*


### Euler Products and Analytic Cofactors for Primes in Residue Classes

`PaperLib.NumberTheory.SelbergDelange.ResidueClassEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/ResidueClassEuler.lean) · 60 public theorems · 13 definitions · 1,238 lines

Flags: 1 formalization caveat

Let $Q \ge 1$ be a modulus and $B \subseteq (\mathbb{Z}/Q\mathbb{Z})^\times$ a set of reduced residue classes. This module develops the Dirichlet-series, Euler-product, character-orthogonality, and analytic continuation theory for the set $\mathcal{P}(Q, B)$ of positive integers all of whose prime factors reduce into $B$ modulo $Q$ (Landau 1908; Montgomery--Vaughan, *Multiplicative Number Theory I*; Chang--Martin, *Int. J. Number Theory* 16 (2020), 1377--1405):

- **Residue-class smooth integers and Dirichlet series $F_B(s)$**: `DirichletCharacter.residuePrimeSet`, its complex and real indicators `DirichletCharacter.residuePrimeIndicator` and `DirichletCharacter.residuePrimeIndicatorReal`, its Dirichlet series `DirichletCharacter.residuePrimeLSeries`, Euler product, exponential-log representation, and nonvanishing on $\mathrm{Re}(s) > 1$.
- **Character sums and orthogonality**: $c_B(\chi) = \sum_{b \in B} \overline{\chi(b)}$ (`DirichletCharacter.residueCharSum`), inversion symmetry, and the orthogonality identity $\sum_\chi c_B(\chi)\,\chi(n) = \varphi(Q)\,\mathbf{1}_{n \bmod Q \in B}$.
- **Analytic Euler correction $A_B(s)$ on $\mathrm{Re}(s) > 1/2$**: the prime-level logarithmic correction term `DirichletCharacter.residuePrimeCorrectionLogTerm` whose $p^{-s}$ term cancels identically by character orthogonality, yielding absolute convergence, holomorphy, uniform half-plane boundedness, Euler product, integer-exponent factorization, $L$-series comparison on $\mathrm{Re}(s) > 1$, and real positivity on $(1/2, \infty)$.
- **Selberg--Delange cofactor $G_B(s) = F_B(s)\,\zeta(s)^{-|B|/\varphi(Q)}$ and positive limit $G_B(1)$**: `DirichletCharacter.LSeries_eulerLogCoeff_one`, the canonical right-hand limit `DirichletCharacter.eulerLogAtOne` of $L(\chi.\mathrm{eulerLogCoeff}, s)$ at $s = 1$, `DirichletCharacter.residuePrimeCofactor`, its holomorphic continuation across $\mathrm{Re}(s) = 1$, its strictly positive real limit `DirichletCharacter.residuePrimeCofactorOne`, and the $\varphi(Q)$-th power factorization formulas for $\mathrm{Re}(s) > 1$ and at $s = 1$.

**Main declarations**

- `DirichletCharacter.residuePrimeSet`, `DirichletCharacter.residuePrimeIndicator`, `DirichletCharacter.residuePrimeIndicatorReal`, `DirichletCharacter.residuePrimeLSeries`, `DirichletCharacter.hasProd_residuePrimeLSeries`, `DirichletCharacter.residuePrimeLSeries_eq_exp_tsum`, `DirichletCharacter.residuePrimeLSeries_ne_zero`
- `DirichletCharacter.residueCharSum`, `DirichletCharacter.residueCharSum_one`, `DirichletCharacter.residueCharSum_inv`, `DirichletCharacter.sum_residueCharSum_mul_apply`
- `DirichletCharacter.residuePrimeCorrectionLogTerm`, `DirichletCharacter.residuePrimeCorrectionLog`, `DirichletCharacter.residuePrimeCorrection`, `DirichletCharacter.summable_residuePrimeCorrectionLogTerm`, `DirichletCharacter.differentiableOn_residuePrimeCorrectionLog`, `DirichletCharacter.differentiableOn_residuePrimeCorrection`, `DirichletCharacter.exists_norm_residuePrimeCorrectionLog_le`, `DirichletCharacter.hasProd_residuePrimeCorrection`, `DirichletCharacter.exp_residuePrimeCorrectionLogTerm_of_int`, `DirichletCharacter.residuePrimeCorrection_eq_of_one_lt_re`, `DirichletCharacter.residuePrimeCorrection_eq_zpow_of_one_lt_re`, `DirichletCharacter.im_residuePrimeCorrectionLog_ofReal`, `DirichletCharacter.re_residuePrimeCorrection_ofReal_pos`, `DirichletCharacter.residuePrimeCorrection_ofReal_eq`
- `DirichletCharacter.LSeries_eulerLogCoeff_one`, `DirichletCharacter.eulerLogAtOne`, `DirichletCharacter.tendsto_LSeries_eulerLogCoeff_one`, `DirichletCharacter.exp_eulerLogAtOne`, `DirichletCharacter.eulerLogAtOne_inv`, `DirichletCharacter.residuePrimeCofactor`, `DirichletCharacter.residuePrimeCofactor_eq_exp_of_one_lt_re`, `DirichletCharacter.residuePrimeCofactorLogOne`, `DirichletCharacter.residuePrimeCofactorOne`, `DirichletCharacter.residuePrimeCofactorOne_pos`, `DirichletCharacter.ofReal_residuePrimeCofactorOne`, `DirichletCharacter.tendsto_residuePrimeCofactor_one`, `DirichletCharacter.eq_residuePrimeCofactorOne_of_continuousAt`, `DirichletCharacter.exists_differentiableOn_residuePrimeCofactor`, `DirichletCharacter.residuePrimeCofactor_pow_totient_eq_of_one_lt_re`, `DirichletCharacter.residuePrimeCofactorOne_pow_totient_eq`, `DirichletCharacter.residuePrimeSet_four_one_witness`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*; [Wirsing 1967](https://doi.org/10.1007/bf02280301), *Das asymptotische Verhalten von Summen über multiplikative Funktionen. II*


### Asymptotic Counts for Integers with Prime Factors in Residue Classes

`PaperLib.NumberTheory.SelbergDelange.ResidueClassPrimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/ResidueClassPrimes.lean) · 5 public theorems · 7 definitions · 1,247 lines

Let $Q \ge 1$ be an integer modulus and let $B \subseteq (\mathbb{Z}/Q\mathbb{Z})^\times$ be a nonempty set of reduced residue classes modulo $Q$, with density $\beta = |B| / \varphi(Q) \in (0, 1]$. This module establishes the Selberg--Delange asymptotic formula for the counting function of $\mathcal{P}(Q, B)$ (integers $1 \le n \le x$ all of whose prime factors reduce into $B$ modulo $Q$; Landau 1908; Chang--Martin, *Int. J. Number Theory* 16 (2020), 1377--1405): $$ \#\{1 \le n \le x : n \in \mathcal{P}(Q, B)\} = \frac{G_B(1)}{\Gamma(\beta)}\, x (\log x)^{\beta - 1} + O_{Q, B}\!\bigl(x (\log x)^{\beta - 2}\bigr) \qquad (x \ge 2), $$ together with the $O(x (\log x)^{\beta - 5/4})$ form, the singleton specialization $B = \{1\}$ with its explicit $\varphi(Q)$-th power factorization of $G_{\{1\}}(1)$, and the explicit example $Q = 4, B = \{1\}$.

**Main declarations**

- `DirichletCharacter.exists_abs_card_residuePrimeSet_sub_le`: sharp $O(x (\log x)^{\beta - 2})$ asymptotic for $\mathcal{P}(Q, B)$ for any nonempty $B \subseteq (\mathbb{Z}/Q\mathbb{Z})^\times$.
- `DirichletCharacter.exists_abs_card_residuePrimeSet_sub_le_quarter`: $O(x (\log x)^{\beta - 5/4})$ form of the asymptotic for $\mathcal{P}(Q, B)$.
- `DirichletCharacter.residuePrimeCofactorOne_singleton_one_pow_totient`: $\varphi(Q)$-th power identity for the leading cofactor $G_{\{1\}}(1)$ at $B = \{1\}$.
- `DirichletCharacter.exists_abs_card_residuePrimeSet_singleton_one_le`: specialization of the asymptotic to $B = \{1\}$ with exponent $\beta = \varphi(Q)^{-1}$.
- `DirichletCharacter.exists_abs_card_residuePrimeSet_four_one_le`: explicit example at $Q = 4, B = \{1\}$ ($\beta = 1/2$, $\Gamma(1/2) = \sqrt{\pi}$).

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*; [Wirsing 1967](https://doi.org/10.1007/bf02280301), *Das asymptotische Verhalten von Summen über multiplikative Funktionen. II*


### Holomorphic Primitives on Rectangles and Exact Riesz–Perron Formulas

`PaperLib.NumberTheory.SelbergDelange.RieszPerron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/RieszPerron.lean) · 13 public theorems · 1 definitions · 799 lines

This module develops two foundational components of the analytic Selberg–Delange method (following Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, Ch. II.5; Montgomery–Vaughan, *Multiplicative Number Theory I*, Ch. 5; and Davenport, *Multiplicative Number Theory*):

1. Holomorphic primitives and holomorphic logarithms on open rectangles in $\mathbb{C}$ via Cauchy's rectangle theorem.
2. Iterated Riesz means of real arithmetic functions, their monotonicity and finite-difference bounds, and the exact $k$-fold Riesz–Perron vertical integral formula for $k \ge 1$.

**Main declarations**

- `Complex.exists_hasDerivAt_openRect`: existence of a holomorphic primitive on an open rectangle.
- `Complex.exists_holomorphic_log_openRect`: existence of a holomorphic logarithm on an open rectangle for a nonvanishing holomorphic function.
- `ArithmeticFunction.rieszMean`: $k$-fold iterated Riesz mean of a real arithmetic function.
- `ArithmeticFunction.rieszMean_zero`, `ArithmeticFunction.rieszMean_succ`, `ArithmeticFunction.rieszMean_at_zero`, `ArithmeticFunction.rieszMean_nonneg`, `ArithmeticFunction.rieszMean_monoOn`, `ArithmeticFunction.rieszMean_one_eq_sum`, `ArithmeticFunction.rieszMean_diff_le`, `ArithmeticFunction.le_rieszMean_diff`, `ArithmeticFunction.rieszMean_zero_const_one`, `ArithmeticFunction.rieszMean_one_const_one_two`: basic API, monotonicity, finite-difference inequalities, and concrete evaluations.
- `ArithmeticFunction.rieszMean_eq_perronIntegral`: exact Riesz–Perron vertical integral formula for $k$-fold Riesz means ($k \ge 1$).

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*


### Selberg–Delange Hankel Contour Transfer via Iterated Riesz Means

`PaperLib.NumberTheory.SelbergDelange.RieszTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/RieszTransfer.lean) · 1 public theorems · 1 definitions · 1,177 lines

This module combines the exact $k$-fold Riesz–Perron vertical integral formula (`PaperLib.NumberTheory.SelbergDelange.RieszPerron`), the keyhole-to-Hankel contour shift and iterated monotone Tauberian differencing (`PaperLib.NumberTheory.SelbergDelange.KeyholeTransfer`), and the Hankel singularity asymptotic expansion (`PaperLib.NumberTheory.SelbergDelange.HankelContour`) to establish the quantitative Selberg–Delange master theorem for bounded nonnegative arithmetic functions (following Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, Ch. II.5; Montgomery–Vaughan, *Multiplicative Number Theory I*, Ch. 5; and Davenport, *Multiplicative Number Theory*).

**Main declarations**

- `ArithmeticFunction.exists_abs_sum_Icc_sub_selbergDelange_le`: Selberg–Delange Hankel transfer theorem yielding $\sum_{1 \le n \le x} f(n) = \frac{\mathrm{Re}(H(1))}{\Gamma(\beta)} x (\log x)^{\beta - 1} + O(x (\log x)^{\beta - 2})$ for all $x \ge 2$.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*


### Uniform Sathe–Selberg Asymptotics in the Triple-Logarithmic Range

`PaperLib.NumberTheory.SelbergDelange.SatheSelberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/SatheSelberg.lean) · 15 public theorems · 2 definitions · 1,104 lines

Elementary proof under standard Lean axioms of the uniform Sathe–Selberg asymptotics for the counting functions of integers and squarefree integers up to `y` with exactly `k` distinct prime factors, uniformly for `1 ≤ k ≤ C * log (log (log y))`: $$ \#\{1 \le m \le y : \omega(m) = k\} = (1 + o(1))\, \frac{y}{\log y} \frac{(\log\log y)^{k - 1}}{(k - 1)!}, $$ $$ \#\{1 \le m \le y : \mu^2(m) = 1,\ \omega(m) = k\} = (1 + o(1))\, \frac{y}{\log y} \frac{(\log\log y)^{k - 1}}{(k - 1)!}. $$

**Main declarations**

- `ArithmeticFunction.cardDistinctFactorsCount`: count of integers `1 ≤ m ≤ y` with `ω(m) = k`.
- `ArithmeticFunction.squarefreeCardDistinctFactorsCount`: count of squarefree integers `1 ≤ m ≤ y` with `ω(m) = k`.
- `ArithmeticFunction.cardDistinctFactorsCount_def`, `ArithmeticFunction.squarefreeCardDistinctFactorsCount_def`, `ArithmeticFunction.cardDistinctFactorsCount_of_lt_one`, `ArithmeticFunction.squarefreeCardDistinctFactorsCount_of_lt_one`, `ArithmeticFunction.cardDistinctFactorsCount_zero`, `ArithmeticFunction.squarefreeCardDistinctFactorsCount_zero`, `ArithmeticFunction.squarefreeCardDistinctFactorsCount_le_cardDistinctFactorsCount`, `ArithmeticFunction.cardDistinctFactorsCount_mono`, `ArithmeticFunction.squarefreeCardDistinctFactorsCount_mono`, `ArithmeticFunction.squarefreeCardDistinctFactorsCount_one_eq_primeCounting`: basic API.
- `ArithmeticFunction.cardDistinctFactorsCount_one_ten`, `ArithmeticFunction.squarefreeCardDistinctFactorsCount_one_ten`, `ArithmeticFunction.squarefreeCardDistinctFactorsCount_two_ten`: concrete non-vacuity witnesses.
- `ArithmeticFunction.uniform_satheSelberg_cardDistinctFactors`: uniform Sathe–Selberg asymptotic for `cardDistinctFactorsCount k y` in the range `1 ≤ k ≤ C * log (log (log y))`.
- `ArithmeticFunction.uniform_satheSelberg_squarefree_cardDistinctFactors`: uniform Sathe–Selberg asymptotic for `squarefreeCardDistinctFactorsCount k y` in the range `1 ≤ k ≤ C * log (log (log y))`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*


### Uniform Sathe–Selberg Lower Bound in the Double-Logarithmic Range

`PaperLib.NumberTheory.SelbergDelange.SatheSelbergLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SelbergDelange/SatheSelbergLower.lean) · 3 public theorems · 0 definitions · 976 lines

Elementary proof under standard Lean axioms of the uniform Sathe–Selberg lower bound for the counting functions of squarefree integers and all integers up to `x` with exactly `k` distinct prime factors, uniformly for `1 ≤ k ≤ A * log (log x)` and `x ≥ X₀(A)`: $$ \#\{1 \le m \le x : \mu^2(m) = 1,\ \omega(m) = k\} \ge c(A)\, \frac{x}{\log x}\, \frac{(\log\log x)^{k - 1}}{(k - 1)!}, $$ $$ \#\{1 \le m \le x : \omega(m) = k\} \ge c(A)\, \frac{x}{\log x}\, \frac{(\log\log x)^{k - 1}}{(k - 1)!}. $$

**Main declarations**

- `ArithmeticFunction.cardDistinctFactorsCount_two_three`: concrete sharpness witness showing `cardDistinctFactorsCount 2 3 = 0` (so `X₀` must depend on `A`).
- `ArithmeticFunction.exists_satheSelberg_squarefreeCardDistinctFactorsCount_lower`: uniform Sathe–Selberg lower bound for squarefree integers with `k` distinct prime factors in the range `1 ≤ k ≤ A * log (log x)`.
- `ArithmeticFunction.exists_satheSelberg_cardDistinctFactorsCount_lower`: uniform Sathe–Selberg lower bound for all integers with `k` distinct prime factors in the range `1 ≤ k ≤ A * log (log x)`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Delange 1961](https://doi.org/10.24033/asens.1103), *Sur les fonctions arithmétiques multiplicatives*


