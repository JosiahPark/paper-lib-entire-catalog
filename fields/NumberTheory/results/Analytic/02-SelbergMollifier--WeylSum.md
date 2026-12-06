# Analytic — SelbergMollifier – WeylSum

Area `PaperLib.NumberTheory.Analytic` of DeepMind's PaperLib: 140 modules, 2,639 public theorems, 483 definitions. This file is part 2 of 2 (32 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SelbergMollifier` | 16 | Selberg Mollifier Diagonalization, Divisor Sums, and Euler–Mascheroni Upper Bounds |
| `ShortIntervalDensity` | 9 | Short-Interval Prime Density Predicates and Forward-Interval Bridges |
| `SiegelWalfisz/Equidistribution` | 24 | Twisted Chebyshev Bounds and the Siegel–Walfisz Equidistribution Theorem |
| `SiegelWalfisz/ZeroFree` | 11 | Classical Zero-Free Region, Quadratic Realization, and Siegel–Walfisz Zero Bounds |
| `SquarefreeExpSum/Basic` | 8 | Squarefree Exponential Sums and Möbius-Square Hyperbola Decomposition |
| `SquarefreeExpSum/MinorArc` | 3 | Dyadic Large-Divisor Estimate and Minor-Arc Brüdern–Perelli Bounds |
| `SquarefreeExpSum/SmallDivisor` | 2 | Modular Square-Root Counting and Small-Divisor Squarefree Exponential Bounds |
| `SquarefreeProgression/Basic` | 21 | Squarefree Integers in Arithmetic Progressions and Local Progression Density |
| `SquarefreeProgression/VaughanSum` | 8 | Vaughan's Exponential-Sum Identity for Squarefree Progression Densities |
| `SubsetDensity/KaramataLaplace` | 10 | Karamata's Laplace–Stieltjes Tauberian Theorem |
| `SubsetDensity/Tauberian` | 25 | Analytic (Dirichlet) and Abel Subset Densities and Tauberian Equivalences |
| `SubsetDensity/Weighted` | 95 | Weighted Cesàro Means, Taylor's L'Hôpital Rule, Weighted Densities, and Logarithmic Density |
| `SubwordConcentration` | 3 | Exponential Subword Concentration and Block-Prefix Overlap Bounds |
| `TruncExpBounds` | 10 | Real-Argument Positivity and Quantitative Remainder Bounds for Truncated Exponentials |
| `VaalerApproximation` | 68 | Vaaler Trigonometric Polynomial Approximation of the Sawtooth Function |
| `VaughanIdentity` | 34 | Vaughan's Convolution Identity and Mean-Square Arithmetic Bounds |
| `VaughanMoment` | 5 | Mean-Square Bounds for Vaughan's Type II Kernel and Related Arithmetic Sums |
| `VinogradovMeanValue/Defs` | 41 | Vinogradov Mean Value Solution Counts, Orthogonality, Shift Invariance, and Base Cases |
| `VinogradovMeanValue/Theorem` | 5 | Vinogradov's Mean Value Theorem and Target / Centered Corollaries |
| `WeightedHilbert/ExponentialMeanValue` | 2 | Exponential-Spacing Short-Interval $L^2$ Mean-Value Theorem |
| `WeightedHilbert/HyperbolicMajorant` | 8 | Hyperbolic Majorants and Exact Fourier Transforms for Short-Interval Mean Values |
| `WeightedHilbert/Inequality` | 32 | Per-Index Weighted Montgomery–Vaughan Hilbert Inequality |
| `WeylSum/Basic` | 31 | Waring Counts, Weyl Sums, and Farey Circle-Method Decomposition |
| `WeylSum/CompleteModSum` | 43 | Normalized Complete Modular Power Sums, CRT Multiplicativity, and Hua's Bound |
| `WeylSum/Differencing` | 2 | Iterated Weyl Differencing and Weyl's Inequality |
| `WeylSum/HilbertWaring` | 11 | Mean-Value Bounds for Waring Counts and Hilbert's Waring Theorem |
| `WeylSum/MajorArc` | 2 | Major-Arc Local Approximation and Oscillatory Integral Decay |
| `WeylSum/QuadraticLinear` | 12 | Quadratic Exponential Sums with Uniform Linear Phase |
| `WeylSum/SingularIntegral` | 20 | Waring Singular Integral, Oscillatory Decay, Truncation, and Gamma Ratios |
| `WeylSum/SingularSeries` | 26 | Waring and Generalized Waring Singular Series |
| `WeylSum/VinogradovWeyl` | 3 | Vinogradov–Bourgain Sharpened Hua and Weyl Inequalities |
| `WeylSum/WaringSingularSeries` | 3 | Dimension-Free Two-Sided Bounds for Waring and Generalized Waring Singular Series |

### Selberg Mollifier Diagonalization, Divisor Sums, and Euler–Mascheroni Upper Bounds

`PaperLib.NumberTheory.Analytic.SelbergMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SelbergMollifier.lean) · 16 public theorems · 2 definitions · 720 lines

This module develops general reusable algebraic and analytic tools for Selberg mollifiers over downward-closed families of squarefree finite sets, together with an elementary refined upper bound on the Euler–Mascheroni constant:

- Cauchy–Schwarz nonvanishing ratio inequalities for finite weighted sums;
- exact Selberg diagonalization of shifted quadratic forms and Möbius inversion over downward-closed families of finite sets;
- first-moment divisor-sum identities over powersets with specialization to Euler-factor ratios;
- the sharpened Euler–Mascheroni upper bound $\gamma < H_n - \log(n + 1/2)$ for every $n \ge 1$.

**Main declarations**

- **Cauchy–Schwarz nonvanishing ratio**: `AnalyticNumberTheory.norm_sum_mul_sq_le_card_support_mul_sum_norm_sq`, `AnalyticNumberTheory.mollified_ratio_le_nonvanishing_proportion`.
- **Selberg diagonalization & Möbius inversion**: `AnalyticNumberTheory.selbergShift`, `AnalyticNumberTheory.selbergCoeff`, `AnalyticNumberTheory.sum_selbergShift_sq_eq_double_sum`, `AnalyticNumberTheory.selbergShift_selbergCoeff`, `AnalyticNumberTheory.selbergShift_selbergCoeff_self`.
- **First-moment divisor sums**: `AnalyticNumberTheory.sum_powerset_neg_one_pow_prod`, `AnalyticNumberTheory.sum_powerset_neg_one_pow_prod_mul_sum`, `AnalyticNumberTheory.sum_powerset_euler_ratio`, `AnalyticNumberTheory.sum_powerset_euler_ratio_mul_sum`.
- **Euler–Mascheroni upper bound**: `AnalyticNumberTheory.eulerMascheroniConstant_lt_harmonic_sub_log_add_half`.

**Literature-linked results**

- *theorem, close match* — Proves Cauchy-Schwarz nonvanishing ratio inequalities, exact Selberg quadratic diagonalization and Möbius inversion over downward-closed set families, and refined Euler-Mascheroni bounds. (16 declarations; Levinson 1974)
- *theorem, close match* — Applies Selberg mollifier diagonalization and Euler-factor divisor identities in critical-line nonvanishing estimates. (16 declarations; Conrey 1989)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Levinson 1974](https://doi.org/10.1016/0001-8708(74)90074-7), *More than one third of zeros of Riemann's zeta-function are on σ = 12*; [Conrey 1989](https://doi.org/10.1515/crll.1989.399.1), *More than two fifths of the zeros of the Riemann zeta function are on the critical line*


### Short-Interval Prime Density Predicates and Forward-Interval Bridges

`PaperLib.NumberTheory.Analytic.ShortIntervalDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/ShortIntervalDensity.lean) · 9 public theorems · 1 definitions · 423 lines

This module develops lower-bound short-interval prime density theory at an arbitrary real exponent $\theta \in \mathbb{R}$, unconditional base cases, hypothesis-sharpness counterexamples, and forward-interval prime-sum bridges under standard Lean axioms:

1. **Short-interval prime density predicate**: `Nat.HasShortIntervalPrimeDensity θ` asserts that there exist $c > 0$ and $X_0 \ge 2$ such that for all $x \ge X_0$, the number of primes in the half-open interval $(\lfloor x - x^\theta \rfloor_+, \lfloor x \rfloor_+]$ is at least $c \, x^\theta / \log x$.
2. **Unconditional base case and boundary sharpness (standard Lean axioms)**:
- At $\theta = 1$, `Nat.hasShortIntervalPrimeDensity_one` holds unconditionally from the rational Prime Number Theorem (`Nat.tendsto_primeCounting_floor_div_div_log`).
- For $\theta \le 0$, `Nat.not_hasShortIntervalPrimeDensity_of_nonpos` refutes density via composite factorial intervals around $(m + 2)! + 2$.
- For $\theta > 1$, `Nat.not_hasShortIntervalPrimeDensity_of_one_lt` refutes density since $\pi(\lfloor x \rfloor_+) \sim x / \log x = o(x^\theta / \log x)$.
3. **Backward-to-forward short-interval bridges**: for any $0 < \theta < 1$, `Nat.HasShortIntervalPrimeDensity θ` transfers via the Mean Value Theorem on $t \mapsto t^\theta$ to a positive-proportion prime count in $(\lfloor x \rfloor_+, \lfloor x + x^\theta \rfloor_+]$, to a lower bound $\sum_{x < p \le x + x^\theta} \log p \ge c \, x^\theta$, and to eventual prime existence in $(x, x + x^\theta]$.

**Main declarations**

- `Nat.HasShortIntervalPrimeDensity`, `Nat.hasShortIntervalPrimeDensity_def`, `Nat.hasShortIntervalPrimeDensity_iff`
- `Nat.hasShortIntervalPrimeDensity_one`, `Nat.not_hasShortIntervalPrimeDensity_of_nonpos`, `Nat.not_hasShortIntervalPrimeDensity_zero`, `Nat.not_hasShortIntervalPrimeDensity_of_one_lt`
- `Nat.exists_card_primes_Ioc_add_rpow_ge_of_hasDensity`, `Nat.exists_sum_log_primes_Ioc_add_rpow_ge_of_hasDensity`, `Nat.exists_prime_gt_and_le_add_rpow_of_hasDensity`

**Literature-linked results**

- *theorem, close match* — Proves monotonicity in the exponent θ, unconditional θ = 1 Prime Number Theorem base case, sharpness counterexamples outside [0, 1], and forward-interval prime-sum bridges. (9 declarations; Baker, Harman & Pintz 2001)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Huxley 1971](https://doi.org/10.1007/bf01418933), *On the difference between consecutive primes*; [Baker, Harman & Pintz 2001](https://doi.org/10.1112/plms/83.3.532), *The Difference Between Consecutive Primes, II*


### Twisted Chebyshev Bounds and the Siegel–Walfisz Equidistribution Theorem

`PaperLib.NumberTheory.Analytic.SiegelWalfisz.Equidistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SiegelWalfisz/Equidistribution.lean) · 24 public theorems · 1 definitions · 1,374 lines

This module proves the Siegel–Walfisz theorem on the uniform equidistribution of primes in arithmetic progressions across polylogarithmic moduli $1 \le q \le (\log x)^A$ in Lean with standard axioms:

1. **Progression Chebyshev prime-logarithm sum (`Chebyshev.thetaProg`)**: the progression first Chebyshev function $\vartheta(x; q, a) = \sum_{p \le x,\, p \equiv a \pmod q} \log p$ on `ZMod q`, its vanishing for $x < 2$, nonnegativity, monotonicity, comparison with `Chebyshev.psiMod` via $0 \le \psi(x; q, a) - \vartheta(x; q, a) \le \psi(x) - \vartheta(x)$, and bridges to integer-congruence `[ZMOD q]` sums over `Finset.Icc 2 ⌊x⌋₊` and `Finset.Ioc 0 ⌊x⌋₊`.
2. **Siegel–Walfisz bound for twisted Chebyshev sums (`Chebyshev.exists_norm_psiTwist_le_exp_sqrt_log`)**: combining primitive-conductor reduction (`Chebyshev.norm_psiTwist_sub_primitiveCharacter_le`), the truncated explicit formula (`DirichletCharacter.exists_psiTwist_truncated_explicit_formula`), the symmetric unconditional polylogarithmic zero-free strip (`DirichletCharacter.exists_polylog_zero_free_region`), and Jensen unit-band zero counts (`DirichletCharacter.exists_dirichletZeroCount_unit_band_le`) at truncation height $T = \exp(\frac{1}{2} c_1 \sqrt{\log x})$ yields $\|\psi(x, \chi)\| \le C\,x\,\exp(-c\sqrt{\log x})$ uniformly for all $x \ge 2$, $1 \le q \le (\log x)^A$, and $\chi \neq 1$ modulo $q$.
3. **The Siegel–Walfisz equidistribution theorem (`Chebyshev.exists_abs_psiMod_sub_le_exp_sqrt_log`, `Chebyshev.exists_abs_thetaProg_sub_le_exp_sqrt_log`, and integer-congruence specializations)**: averaging against character orthogonality (`Chebyshev.psiMod_eq_inv_totient_mul_sum_psiTwist`), isolating the principal character via `Chebyshev.exists_abs_psi_sub_self_le_exp_sqrt_log`, and transferring from $\psi(x; q, a)$ to $\vartheta(x; q, a)$ via `Chebyshev.psi_sub_theta_le_mul_sqrt` yields uniform $O_A(x\exp(-c\sqrt{\log x}))$ equidistribution for both `psiMod` and `thetaProg` (as well as `psiModError` and `[ZMOD q]` prime-logarithm and von Mangoldt sums).
4. **Base-case reductions, modulus-$4$ witnesses, and coprimality sharpness**: exact $q = 1$ reductions to `Chebyshev.psi` and `Chebyshev.theta`, concrete modulus-$4$ character-twist and progression identities, upper bounds $\vartheta(x; q, r) \le \log q$ and $\psi(x; q, r) \le 2(\log q)(\log x)$ when $\neg \mathrm{IsCoprime}(r, q)$ and $q \ge 2$, and refutation of the Siegel–Walfisz error bound when coprimality is dropped (including at $q = 4$, $r = 2$).

**Main declarations**

- `Chebyshev.thetaProg`, `Chebyshev.thetaProg_def`, `Chebyshev.thetaProg_of_lt_two`, `Chebyshev.thetaProg_nonneg`, `Chebyshev.thetaProg_mono`: progression first Chebyshev function $\vartheta(x; q, a)$ on `ZMod q` and its basic properties.
- `Chebyshev.thetaProg_le_psiMod`, `Chebyshev.psiMod_sub_thetaProg_le_psi_sub_theta`: prime-power comparison $0 \le \psi(x; q, a) - \vartheta(x; q, a) \le \psi(x) - \vartheta(x)$.
- `Chebyshev.sum_Ioc_vonMangoldt_modEq_eq_psiMod`, `Chebyshev.sum_Icc_prime_log_modEq_eq_thetaProg`: bridges between `[ZMOD q]` integer-congruence sums and `Chebyshev.psiMod` / `Chebyshev.thetaProg`.
- `Chebyshev.exists_norm_psiTwist_le_exp_sqrt_log`: Siegel–Walfisz cancellation bound for nonprincipal twisted Chebyshev sums $\psi(x, \chi)$.
- `Chebyshev.exists_abs_psiMod_sub_le_exp_sqrt_log`, `Chebyshev.exists_psiModError_le_exp_sqrt_log`, `Chebyshev.exists_abs_thetaProg_sub_le_exp_sqrt_log`: the Siegel–Walfisz theorem for $\psi(x; q, a)$, $E(x; q)$, and $\vartheta(x; q, a)$ on unit residue classes in `ZMod q`.
- `Chebyshev.exists_abs_sum_vonMangoldt_modEq_sub_le_exp_sqrt_log`, `Chebyshev.exists_abs_sum_prime_log_modEq_sub_le_exp_sqrt_log`: one-line `[ZMOD q]` integer-congruence forms of the Siegel–Walfisz theorem under `IsCoprime r (q : ℤ)`.
- `Chebyshev.psiMod_one`, `Chebyshev.thetaProg_one`: base-case reductions at modulus $q = 1$.
- `Chebyshev.exists_mod_four_quad_psiTwist_eq_sub`, `Chebyshev.thetaProg_four_one_five`, `Chebyshev.thetaProg_four_three_five`: concrete modulus-$4$ progression and Gaussian character witnesses.
- `Chebyshev.thetaProg_le_log_of_not_isUnit`, `Chebyshev.sum_Icc_prime_log_modEq_le_log_of_not_isCoprime`, `Chebyshev.psiMod_le_two_mul_log_mul_log_of_not_isUnit`, `Chebyshev.not_exists_siegelWalfisz_bound_of_not_isCoprime`, `Chebyshev.not_exists_siegelWalfisz_bound_mod_four_two`: necessity and sharpness of the coprimality condition $\gcd(r, q) = 1$.

**Literature-linked results**

- *theorem, close match* — Proves twisted Chebyshev bounds and the Siegel-Walfisz uniform prime equidistribution theorem across polylogarithmic moduli 1 ≤ q ≤ (log x)^A for ψ(x; q, a), ϑ(x; q, a), and π(x; q, a). (24 declarations; Davenport 1937)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1937](https://doi.org/10.1093/qmath/os-8.1.313), *On some infinite series involving arithmetical functions (II)*


### Classical Zero-Free Region, Quadratic Realization, and Siegel–Walfisz Zero Bounds

`PaperLib.NumberTheory.Analytic.SiegelWalfisz.ZeroFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SiegelWalfisz/ZeroFree.lean) · 11 public theorems · 0 definitions · 1,219 lines

This module proves in Lean with standard axioms:

1. Deleted Euler-factor bounds comparing `-Re(logDeriv (χ ^ 2).LFunction s)` to `-Re(logDeriv riemannZeta s)` when `χ ^ 2 = 1`, and comparing `logDeriv ψ.LFunction s` to `logDeriv ψ.primitiveCharacter.LFunction s` when `ψ ≠ 1`, on `1 < s.re`.
2. The classical de la Vallée Poussin zero-free region `Re(s) < 1 - c₀ / log (q * (|Im(s)| + 4))` for arbitrary primitive nonprincipal Dirichlet characters `χ` modulo `q`, up to a possible real zero of a real (`χ ^ 2 = 1`) character.
3. The Galois Gauss-sum realization identifying every primitive nonprincipal real Dirichlet character (`χ ^ 2 = 1`) modulo `q` with the Kronecker character of a quadratic number field `F` satisfying `|d_F| = q`, and deducing Siegel's real-zero lower bound `C_η * q ^ (-η) ≤ 1 - β` from `NumberField.BrauerSiegel.siegel_quadratic_zero_lower_bound`.
4. The combined unconditional polylogarithmic zero-free strip `c₁ / √(log X) ≤ Re(s) ≤ 1 - c₁ / √(log X)` for zeros in `0 < Re(s) < 1`, `|Im(s)| ≤ exp(√(log X))` at moduli `q ≤ (log X) ^ A`, together with concrete trivial-zero witnesses demonstrating sharpness of `0 < Re(s)`.

**Main declarations**

- `DirichletCharacter.neg_re_logDeriv_sq_eq_one_le_log`: Euler-factor bound `-(logDeriv (χ ^ 2).LFunction s).re ≤ -(logDeriv riemannZeta s).re + 2 * Real.log q`.
- `DirichletCharacter.norm_logDeriv_LFunction_sub_primitiveCharacter_le`, `DirichletCharacter.neg_re_logDeriv_LFunction_le_primitiveCharacter`: comparison between `logDeriv ψ.LFunction s` and `logDeriv ψ.primitiveCharacter.LFunction s` up to `2 * Real.log q`.
- `DirichletCharacter.exists_classical_zero_free_region`: classical de la Vallée Poussin zero-free region for primitive nonprincipal Dirichlet characters.
- `DirichletCharacter.exists_quadratic_numberField_of_isPrimitive_sq_eq_one`: Galois Gauss-sum realization of primitive real Dirichlet characters via quadratic number fields.
- `DirichletCharacter.siegel_zero_lower_bound`: Siegel's ineffective lower bound `C_η * (q : ℝ) ^ (-η) ≤ 1 - β` for real zeros of primitive quadratic Dirichlet $L$-functions.
- `DirichletCharacter.exists_polylog_zero_free_region`, `DirichletCharacter.LFunction_ne_zero_of_gt_one_sub_div_sqrt_log`: combined symmetric polylogarithmic zero-free strip and right-half-plane nonvanishing for `q ≤ (log X) ^ A`.
- `DirichletCharacter.LFunction_zero_eq_zero_of_even`, `DirichletCharacter.exists_even_primitive_LFunction_zero_eq_zero`, `DirichletCharacter.exists_odd_primitive_LFunction_neg_one_eq_zero`: trivial-zero witnesses at `s = 0` (`q = 5`) and `s = -1` (`q = 4`) showing `0 < s.re` cannot be omitted.

**Literature-linked results**

- *theorem, close match* — Proves deleted Euler-factor logarithmic-derivative comparisons, the classical de la Vallée Poussin zero-free region for primitive Dirichlet characters, quadratic Gauss-sum realization, and Siegel-Walfisz zero-free bounds. (11 declarations; Montgomery & Vaughan 1977)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 1977](https://doi.org/10.1007/bf01390204), *Exponential sums with multiplicative coefficients*


### Squarefree Exponential Sums and Möbius-Square Hyperbola Decomposition

`PaperLib.NumberTheory.Analytic.SquarefreeExpSum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SquarefreeExpSum/Basic.lean) · 8 public theorems · 1 definitions · 245 lines

This module defines the exponential sum over squarefree integers `CircleMethod.sqfreeExpSum` and establishes its basic analytical and arithmetic properties:

- **Definition and analytic API**: `CircleMethod.sqfreeExpSum`, definitional equation `CircleMethod.sqfreeExpSum_def`, vanishing below $1$ (`CircleMethod.sqfreeExpSum_of_lt_one`), zero-frequency evaluation (`CircleMethod.sqfreeExpSum_zero_freq`), $1$-periodicity (`CircleMethod.sqfreeExpSum_periodic`), continuity (`CircleMethod.continuous_sqfreeExpSum`), and the trivial bound `CircleMethod.norm_sqfreeExpSum_le`.
- **Möbius-square sieve identity and hyperbola decomposition**: `CircleMethod.moebius_sq_eq_sum_sq_dvd` expresses $\mu(n)^2 = \sum_{d^2 \mid n} \mu(d)$ via multiplicativity on prime powers, and `CircleMethod.sqfreeExpSum_eq_sum_sqrt` rewrites $S_{\mu^2}(X; \theta)$ as a double sum over $1 \le d \le \sqrt{X}$ and $1 \le m \le X / d^2$.

**Main declarations**

- `CircleMethod.sqfreeExpSum`: exponential sum $\sum_{1 \le n \le N} \mu(n)^2 e(n\alpha)$.
- `CircleMethod.sqfreeExpSum_def`, `CircleMethod.sqfreeExpSum_of_lt_one`, `CircleMethod.sqfreeExpSum_zero_freq`, `CircleMethod.sqfreeExpSum_periodic`, `CircleMethod.continuous_sqfreeExpSum`, `CircleMethod.norm_sqfreeExpSum_le`.
- `CircleMethod.moebius_sq_eq_sum_sq_dvd`, `CircleMethod.sqfreeExpSum_eq_sum_sqrt`.

**Literature-linked results**

- *theorem, close match* — Proves periodicity, continuity, zero-frequency evaluation, and the Möbius-square hyperbola decomposition ∑_{d ≤ √N} μ(d) ∑_{m ≤ N/d²} e(d² m α). (8 declarations; Prachar 1958)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Prachar 1958](https://doi.org/10.1007/bf01301288), *Über die kleinste quadratfreie Zahl einer arithmetischen Reihe*


### Dyadic Large-Divisor Estimate and Minor-Arc Brüdern–Perelli Bounds

`PaperLib.NumberTheory.Analytic.SquarefreeExpSum.MinorArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SquarefreeExpSum/MinorArc.lean) · 3 public theorems · 0 definitions · 944 lines

This module completes the proof of the Brüdern–Perelli squarefree exponential sum estimate on rational approximations and Farey minor arcs:

- **Dyadic large-divisor Cauchy–Schwarz dispersion (`S₂`)**: splits $\lfloor \sqrt{X/(4Q)} \rfloor_+ < d \le \lfloor \sqrt{X} \rfloor_+$ into dyadic blocks, interchanges sums, applies Cauchy–Schwarz and difference-of-squares divisor counting $k = d_1^2 - d_2^2 = (d_1 - d_2)(d_1 + d_2)$, and applies `CircleMethod.sum_Icc_expSumCap_const_le`.
- **Main theorems**:
- `CircleMethod.norm_sqfreeExpSum_le_of_rat_approx`: rational-approximation estimate $\|S_{\mu^2}(X; \theta)\| \le C X^{1 + \varepsilon} / Q$ for $X \ge 1$, $1 \le Q \le X^{3/7}$.
- `CircleMethod.norm_sqfreeExpSum_le_of_mem_minorArcs`: minor-arc cancellation bound on `CircleMethod.minorArcs ⌊Q⌋₊ (X / Q)` for $X \ge 0$ and $1 \le Q \le X^{3/7}$.
- `CircleMethod.exists_mem_minorArcs_norm_sqfreeExpSum_le`: non-vacuity witness at $(X, Q, \theta) = (5, 1, 1/2)$.

**Main declarations**

- `CircleMethod.norm_sqfreeExpSum_le_of_rat_approx`: Brüdern–Perelli rational-approximation bound.
- `CircleMethod.norm_sqfreeExpSum_le_of_mem_minorArcs`: Brüdern–Perelli minor-arc bound.
- `CircleMethod.exists_mem_minorArcs_norm_sqfreeExpSum_le`: non-vacuity witness.

**Literature-linked results**

- *theorem, close match* — Proves dyadic large-divisor Cauchy-Schwarz dispersion bounds and deduces rational-approximation and Farey minor-arc cancellation for squarefree exponential sums. (3 declarations; Prachar 1958)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Prachar 1958](https://doi.org/10.1007/bf01301288), *Über die kleinste quadratfreie Zahl einer arithmetischen Reihe*


### Modular Square-Root Counting and Small-Divisor Squarefree Exponential Bounds

`PaperLib.NumberTheory.Analytic.SquarefreeExpSum.SmallDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SquarefreeExpSum/SmallDivisor.lean) · 2 public theorems · 2 definitions · 988 lines

This module develops the small-divisor bound `CircleMethod.norm_S1_le` (the range $1 \le d \le \lfloor \sqrt{X / (4Q)} \rfloor_+$) for the Brüdern–Perelli squarefree exponential sum estimate, together with the helper `CircleMethod.log_add_one_le_rpow`:

- **Half-ceiling radical (`ceilHalfRad`)**: characterizes square-divisibility $g \mid d^2$ by `ceilHalfRad g ∣ d` and gives $g \le (\mathrm{ceilHalfRad}(g))^2$.
- **Modular square-root counting**: bounds the number of solutions to $x^2 = c$ in $(\mathbb{Z}/q'\mathbb{Z})^\times$ by $2 \tau(q')$ via odd prime powers, powers of $2$, and the Chinese Remainder Theorem `ZMod.chineseRemainder`.
- **Small-divisor estimate (`CircleMethod.norm_S1_le`)**: splits into $q \mid d^2$ (bounded by $3X/Q$) and $q \nmid d^2$ (grouped by $g = \gcd(j, q)$ to achieve $O_\varepsilon(X^{1+\varepsilon}/Q)$).

**Main declarations**

- `CircleMethod.log_add_one_le_rpow`: elementary bound $1 + \log X \le (1 + \delta^{-1}) X^\delta$.
- `CircleMethod.norm_S1_le`: small-divisor bound on $\sum_{1 \le d \le \sqrt{X/(4Q)}} \mu(d) \sum_{1 \le m \le X/d^2} e(d^2 m \theta)$.

**Literature-linked results**

- *theorem, close match* — Proves modular square-root counting bounds and establishes the small-divisor range estimate for squarefree exponential sums. (2 declarations; Prachar 1958)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Prachar 1958](https://doi.org/10.1007/bf01301288), *Über die kleinste quadratfreie Zahl einer arithmetischen Reihe*


### Squarefree Integers in Arithmetic Progressions and Local Progression Density

`PaperLib.NumberTheory.Analytic.SquarefreeProgression.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SquarefreeProgression/Basic.lean) · 21 public theorems · 3 definitions · 637 lines

This module develops the counting function `ArithmeticFunction.sqfreeCountMod`, the local squarefree progression density `ArithmeticFunction.sqfreeDensity`, and Vaughan's multiplicative density weight `ArithmeticFunction.vaughanSqfreeG`, together with their arithmetic API and the uniform `O(√t)` asymptotic for squarefree integers in arithmetic progressions:

1. **Definitions and basic arithmetic API**: `sqfreeCountMod`, `sqfreeDensity`, and `vaughanSqfreeG`, with `_def` lemmas, boundary and prime-power evaluations, congruence invariance through `Nat.gcd`, coprime multiplicativity of `vaughanSqfreeG`, `|sqfreeDensity q r| ≤ 2`, and `|vaughanSqfreeG q| ≤ 1`.
2. **Uniform asymptotic in arithmetic progressions**: for all `q r : ℕ` with `1 ≤ q` and all `t : ℝ` with `1 ≤ t`, `|sqfreeCountMod t q r - sqfreeDensity q r * t| ≤ 4 * Real.sqrt t`, with explicit constant `4` independent of `q` and `r`.

**Main declarations**

- `ArithmeticFunction.sqfreeCountMod`, `ArithmeticFunction.sqfreeCountMod_def`, `ArithmeticFunction.sqfreeCountMod_eq_sum_sqfree`, `ArithmeticFunction.sqfreeCountMod_zero`, `ArithmeticFunction.sqfreeCountMod_of_lt_one`, `ArithmeticFunction.sqfreeCountMod_nonneg`, `ArithmeticFunction.sqfreeCountMod_eq_zero_of_not_squarefree_gcd`.
- `ArithmeticFunction.sqfreeDensity`, `ArithmeticFunction.sqfreeDensity_def`, `ArithmeticFunction.sqfreeDensity_zero_left`, `ArithmeticFunction.sqfreeDensity_of_not_squarefree`, `ArithmeticFunction.sqfreeDensity_gcd`, `ArithmeticFunction.sqfreeDensity_congr_gcd`, `ArithmeticFunction.abs_sqfreeDensity_le_two`.
- `ArithmeticFunction.vaughanSqfreeG`, `ArithmeticFunction.vaughanSqfreeG_def`, `ArithmeticFunction.vaughanSqfreeG_zero`, `ArithmeticFunction.vaughanSqfreeG_one`, `ArithmeticFunction.vaughanSqfreeG_prime`, `ArithmeticFunction.vaughanSqfreeG_prime_sq`, `ArithmeticFunction.vaughanSqfreeG_prime_pow_ge_three`, `ArithmeticFunction.vaughanSqfreeG_mul_of_coprime`, `ArithmeticFunction.abs_vaughanSqfreeG_le_one`.
- `ArithmeticFunction.abs_sqfreeCountMod_sub_mul_le`: uniform `O(√t)` asymptotic.

**Literature-linked results**

- *theorem, exact match* — Proves local density Euler-product formulas, residue-sum identities, and the uniform O(√t) asymptotic for squarefree integers in arithmetic progressions. (21 declarations; Prachar 1958)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Prachar 1958](https://doi.org/10.1007/bf01301288), *Über die kleinste quadratfreie Zahl einer arithmetischen Reihe*


### Vaughan's Exponential-Sum Identity for Squarefree Progression Densities

`PaperLib.NumberTheory.Analytic.SquarefreeProgression.VaughanSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SquarefreeProgression/VaughanSum.lean) · 8 public theorems · 0 definitions · 745 lines

This module establishes Vaughan's additive-character density identity relating the local squarefree progression density `ArithmeticFunction.sqfreeDensity` and Vaughan's multiplicative weight `ArithmeticFunction.vaughanSqfreeG`, together with concrete prime-power and small-modulus evaluations, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- For every modulus `q : ℕ` with `1 ≤ q`, `∑ r ∈ Finset.Icc 1 q, CircleMethod.stdExp ((r : ℝ) / q) * (sqfreeDensity q r : ℂ)` equals `((Real.pi ^ 2 / 6 : ℝ)⁻¹ : ℂ) * (vaughanSqfreeG q : ℂ)`.
- Concrete prime-power and special-value witnesses: `vaughanSqfreeG_two`, `vaughanSqfreeG_four`, `vaughanSqfreeG_eight`, `sqfreeCountMod_ten_two_one`, `sqfreeCountMod_ten_four_zero`, `sqfreeDensity_one_one`, and `sum_stdExp_mul_sqfreeDensity_two`.

**Main results**

- `ArithmeticFunction.sum_stdExp_mul_sqfreeDensity`: Vaughan's additive-character density identity.
- `ArithmeticFunction.vaughanSqfreeG_two`, `ArithmeticFunction.vaughanSqfreeG_four`, `ArithmeticFunction.vaughanSqfreeG_eight`, `ArithmeticFunction.sqfreeCountMod_ten_two_one`, `ArithmeticFunction.sqfreeCountMod_ten_four_zero`, `ArithmeticFunction.sqfreeDensity_one_one`, `ArithmeticFunction.sum_stdExp_mul_sqfreeDensity_two`: concrete numerical and modulus witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Vaughan additive-character identity ∑_{r=1}^q e(r/q) g(q, r) = (6/π²) G(q) for squarefree progression densities together with explicit prime-power evaluations. (8 declarations; Vaughan 1980)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Vaughan 1980](https://doi.org/10.4064/aa-37-1-111-115), *An elementary method in prime number theory*


### Karamata's Laplace–Stieltjes Tauberian Theorem

`PaperLib.NumberTheory.Analytic.SubsetDensity.KaramataLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SubsetDensity/KaramataLaplace.lean) · 10 public theorems · 2 definitions · 663 lines

This module establishes Karamata's Laplace–Stieltjes Tauberian theorem on right-continuous `StieltjesFunction ℝ` carriers and general `Monotone` real functions, together with the positive ramp base case `A(t) = max 0 t` and the non-monotone sharpness counterexample `A(t) = t (1 + sin t)` on `[0, ∞)`, and a discrete-atom `stepDiracStieltjes` helper for Laplace–Stieltjes applications in subset density theory.

**Main definitions**

- `PaperLib.MeasureTheory.rampStieltjes`: the unit positive ramp `t ↦ max 0 t` bundled as a `StieltjesFunction ℝ`.
- `PaperLib.MeasureTheory.stepDiracStieltjes`: discrete-atom `StieltjesFunction ℝ` supported on nonnegative atom locations `φ k` (`k ≥ 1`) with weights `w k ≥ 0`.

**Main results**

- `PaperLib.MeasureTheory.tendsto_stieltjes_div_rpow_of_tendsto_laplace`: Karamata's Tauberian theorem for `A : StieltjesFunction ℝ`.
- `PaperLib.MeasureTheory.tendsto_monotone_div_rpow_of_tendsto_laplace`: Karamata's Tauberian theorem for any `Monotone` function `A : ℝ → ℝ` via its Stieltjes regularization.
- `PaperLib.MeasureTheory.rampStieltjes_measure_eq`, `PaperLib.MeasureTheory.integrableOn_exp_neg_mul_rampStieltjes`, `PaperLib.MeasureTheory.integral_exp_neg_mul_rampStieltjes`, `PaperLib.MeasureTheory.tendsto_rampStieltjes_div_atTop`: measure identification, Laplace evaluation, and Tauberian base-case evaluation for `rampStieltjes`.
- `PaperLib.MeasureTheory.exists_nonmonotone_laplace_tendsto_and_not_tendsto_div`: non-monotone sharpness counterexample `A(t) = t (1 + sin t)` on `[0, ∞)`.
- `PaperLib.MeasureTheory.stepDiracStieltjes_laplace_eq`: integrability and Laplace–Stieltjes evaluation for `stepDiracStieltjes`.

**Sources**: [Korevaar 2004](https://doi.org/10.1007/978-3-662-10225-1), *Tauberian Theory*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Karamata 1931](https://doi.org/10.1515/crll.1931.164.27), *Neuer Beweis und Verallgemeinerung der Tauberschen Sätze, welche die Laplacesche und Stieltjessche Transformation betreffen.*; [Taylor 1952](https://doi.org/10.1080/00029890.1952.11988058), *L'Hospital's Rule*


### Analytic (Dirichlet) and Abel Subset Densities and Tauberian Equivalences

`PaperLib.NumberTheory.Analytic.SubsetDensity.Tauberian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SubsetDensity/Tauberian.lean) · 25 public theorems · 11 definitions · 1,240 lines

Flags: 2 formalization caveats

This module develops the theory of analytic (Dirichlet) density and Abel density of subsets of `ℕ`, establishes their lower/upper Abelian comparison chains against logarithmic and natural asymptotic densities, and proves Tenenbaum's analytic–logarithmic density equivalence and Sonnenschein's Abel–asymptotic density equivalence via Karamata's Laplace–Stieltjes Tauberian theorem (`PaperLib.NumberTheory.Analytic.SubsetDensity.KaramataLaplace`).

**Main definitions**

- `PaperLib.NumberTheory.dirichletSubsetSeries`, `PaperLib.NumberTheory.lowerAnalyticDensity`, `PaperLib.NumberTheory.upperAnalyticDensity`, `PaperLib.NumberTheory.HasAnalyticDensity`, `PaperLib.NumberTheory.analyticDensity`.
- `PaperLib.NumberTheory.abelSubsetSeries`, `PaperLib.NumberTheory.lowerAbelDensity`, `PaperLib.NumberTheory.upperAbelDensity`, `PaperLib.NumberTheory.HasAbelDensity`, `PaperLib.NumberTheory.abelDensity`.

**Main results**

- `PaperLib.NumberTheory.summable_dirichletSubsetSeries`, `PaperLib.NumberTheory.dirichletSubsetSeries_univ_eq_tsum`, `PaperLib.NumberTheory.dirichletSubsetSeries_nonneg`, `PaperLib.NumberTheory.dirichletSubsetSeries_le_zeta`, `PaperLib.NumberTheory.mul_dirichletSubsetSeries_bounds`, `PaperLib.NumberTheory.hasAnalyticDensity_iff_tendsto_div_zeta`, `PaperLib.NumberTheory.hasAnalyticDensity_iff_lower_eq_upper`, `PaperLib.NumberTheory.analytic_harmonic_log_bounds`, `PaperLib.NumberTheory.hasAnalyticDensity_iff_tendsto_harmonic_div_log`.
- `PaperLib.NumberTheory.summable_abelSubsetSeries`, `PaperLib.NumberTheory.mul_abelSubsetSeries_bounds`, `PaperLib.NumberTheory.hasAbelDensity_iff_lower_eq_upper`, `PaperLib.NumberTheory.asymptotic_abel_density_bounds`, `PaperLib.NumberTheory.hasAsymptoticDensity_of_hasAbelDensity_via_karamata`, `PaperLib.NumberTheory.hasAbelDensity_iff_hasAsymptoticDensity`.

**Sources**: [Korevaar 2004](https://doi.org/10.1007/978-3-662-10225-1), *Tauberian Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Halberstam & Roth 1983](https://doi.org/10.1007/978-1-4613-8227-0), *Sequences*; [Karamata 1931](https://doi.org/10.1515/crll.1931.164.27), *Neuer Beweis und Verallgemeinerung der Tauberschen Sätze, welche die Laplacesche und Stieltjessche Transformation betreffen.*; [Buck 1953](https://doi.org/10.2307/2372456), *Generalized Asymptotic Density*; [Kneser 1953](https://doi.org/10.1007/bf01174162), *Abschätzung der asymptotischen Dichte von Summenmengen*


### Weighted Cesàro Means, Taylor's L'Hôpital Rule, Weighted Densities, and Logarithmic Density

`PaperLib.NumberTheory.Analytic.SubsetDensity.Weighted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SubsetDensity/Weighted.lean) · 95 public theorems · 13 definitions · 1,484 lines

Flags: 3 formalization caveats

Develops four pillars of analytic subset-density theory on `ℕ` under standard Lean axioms:

1. **Rajagopal's weighted Cesàro comparison theorem** (`PaperLib.Filter.weightedCesaroMean`, `PaperLib.Filter.limsup_weightedCesaroMean_le_of_antitoneOn_mul`, `PaperLib.Filter.liminf_weightedCesaroMean_le_of_antitoneOn_mul`, `PaperLib.Filter.rajagopal_weightedCesaroMean_ereal`, `PaperLib.Filter.rajagopal_weightedCesaroMean_real`).
2. **Taylor's `· / ∞` L'Hôpital rule** (`PaperLib.deriv.taylor_lhopital_atTop_ereal`, `PaperLib.deriv.taylor_lhopital_atTop_real`, `PaperLib.deriv.lhopital_atTop`, `PaperLib.deriv.lhopital_atTop_atTop`).
3. **Alexander–Rohrbach–Volkmann weighted `w`-densities** (`PaperLib.NumberTheory.IsWeightSeq`, `PaperLib.NumberTheory.lowerWeightedDensity`, `PaperLib.NumberTheory.upperWeightedDensity`, `PaperLib.NumberTheory.HasWeightedDensity`, `PaperLib.NumberTheory.weightedDensity`, `PaperLib.NumberTheory.weightedDensity_bounds_of_antitoneOn_div`).
4. **Logarithmic density, Halberstam–Roth chain, and dyadic separation** (`PaperLib.NumberTheory.harmonicSubsetSum`, `PaperLib.NumberTheory.lowerLogDensity`, `PaperLib.NumberTheory.upperLogDensity`, `PaperLib.NumberTheory.HasLogDensity`, `PaperLib.NumberTheory.logDensity`, `PaperLib.NumberTheory.isEquivalent_sum_one_div_log`, `PaperLib.NumberTheory.asymptotic_log_density_bounds`, `PaperLib.NumberTheory.hasLogDensity_of_hasAsymptoticDensity`, `PaperLib.NumberTheory.dyadicBlockSet`).

**Main definitions**

- `PaperLib.Filter.weightedCesaroMean`
- `PaperLib.NumberTheory.IsWeightSeq`, `PaperLib.NumberTheory.lowerWeightedDensity`, `PaperLib.NumberTheory.upperWeightedDensity`, `PaperLib.NumberTheory.HasWeightedDensity`, `PaperLib.NumberTheory.weightedDensity`
- `PaperLib.NumberTheory.harmonicSubsetSum`, `PaperLib.NumberTheory.lowerLogDensity`, `PaperLib.NumberTheory.upperLogDensity`, `PaperLib.NumberTheory.HasLogDensity`, `PaperLib.NumberTheory.logDensity`, `PaperLib.NumberTheory.dyadicBlockSet`

**Main results**

- `PaperLib.Filter.weightedCesaroMean_neg`, `PaperLib.Filter.limsup_weightedCesaroMean_le_of_antitoneOn_mul`, `PaperLib.Filter.liminf_weightedCesaroMean_le_of_antitoneOn_mul`, `PaperLib.Filter.rajagopal_weightedCesaroMean_ereal`, `PaperLib.Filter.rajagopal_weightedCesaroMean_real`, `PaperLib.Filter.tendsto_weightedCesaroMean_of_antitoneOn_div`
- `PaperLib.deriv.limsup_div_le_limsup_deriv_div_ereal`, `PaperLib.deriv.liminf_deriv_div_le_liminf_div_ereal`, `PaperLib.deriv.taylor_lhopital_atTop_ereal`, `PaperLib.deriv.taylor_lhopital_atTop_real`, `PaperLib.deriv.lhopital_atTop`, `PaperLib.deriv.lhopital_atTop_atTop`
- `PaperLib.NumberTheory.upperWeightedDensity_compl_add_lowerWeightedDensity`, `PaperLib.NumberTheory.lowerWeightedDensity_compl_add_upperWeightedDensity`, `PaperLib.NumberTheory.HasWeightedDensity.compl`, `PaperLib.NumberTheory.IsWeightSeq.hasWeightedDensity_zero_of_finite`, `PaperLib.NumberTheory.weightedDensity_bounds_of_antitoneOn_div`, `PaperLib.NumberTheory.HasWeightedDensity.of_antitoneOn_div`, `PaperLib.NumberTheory.isWeightSeq_const_one`, `PaperLib.NumberTheory.lowerWeightedDensity_const_one`, `PaperLib.NumberTheory.upperWeightedDensity_const_one`, `PaperLib.NumberTheory.hasWeightedDensity_const_one_iff`
- `PaperLib.NumberTheory.isEquivalent_sum_one_div_log`, `PaperLib.NumberTheory.isWeightSeq_one_div`, `PaperLib.NumberTheory.lowerLogDensity_eq_lowerWeightedDensity`, `PaperLib.NumberTheory.upperLogDensity_eq_upperWeightedDensity`, `PaperLib.NumberTheory.hasLogDensity_iff_hasWeightedDensity`, `PaperLib.NumberTheory.hasLogDensity_iff_lower_eq_upper`, `PaperLib.NumberTheory.asymptotic_log_density_bounds`, `PaperLib.NumberTheory.hasLogDensity_of_hasAsymptoticDensity`, `PaperLib.NumberTheory.hasLogDensity_dyadicBlockSet`, `PaperLib.NumberTheory.lowerAsymptoticDensity_dyadicBlockSet`, `PaperLib.NumberTheory.upperNaturalDensity_dyadicBlockSet`, `PaperLib.NumberTheory.lowerAsymptoticDensity_dyadicBlockSet_le`, `PaperLib.NumberTheory.two_thirds_le_upperNaturalDensity_dyadicBlockSet`, `PaperLib.NumberTheory.not_exists_hasAsymptoticDensity_dyadicBlockSet`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Halberstam & Roth 1983](https://doi.org/10.1007/978-1-4613-8227-0), *Sequences*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Buck 1953](https://doi.org/10.2307/2372456), *Generalized Asymptotic Density*; [Kneser 1953](https://doi.org/10.1007/bf01174162), *Abschätzung der asymptotischen Dichte von Summenmengen*; [Taylor 1952](https://doi.org/10.1080/00029890.1952.11988058), *L'Hospital's Rule*


### Exponential Subword Concentration and Block-Prefix Overlap Bounds

`PaperLib.NumberTheory.Analytic.SubwordConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/SubwordConcentration.lean) · 3 public theorems · 1 definitions · 718 lines

This module proves finite-sample exponential concentration for the number of overlapping occurrences `List.overlapCount (List.ofFn E) (List.ofFn w)` of a pattern `E : Fin k → Fin g` in a uniform random word `w : Fin L → Fin g` via residue-class decomposition modulo `k` and a two-sided Chernoff bound, together with concatenation bounds over prefixes of `Nat.concatSeqDigits g a`.

**Main declarations**

- `List.card_overlapCount_dev_le`: exponential upper bound `C * g ^ L * ρ ^ L` (`0 < ρ < 1`) on the number of words `w : Fin L → Fin g` whose overlapping subword count deviates from `(L + 1 - k) * g ^ (-k)` by more than `δ * L`.
- `List.le_overlapCount_concatBlockPrefix`, `List.overlapCount_concatBlockPrefix_le`: lower and upper bounds comparing `List.overlapCount (List.ofFn E)` on the prefix of length `Nat.concatBlockStart g a N` of `Nat.concatSeqDigits g a` with the sum of within-block counts over `n ∈ [1, N)`.

**Literature-linked results**

- *theorem, close match* — Proves exponential Chernoff concentration bounds for overlapping subword counts in uniform random base-g words via residue-class splitting modulo pattern length. (3 declarations; Copeland & Erdős 1946)

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Copeland & Erdős 1946](https://doi.org/10.1090/s0002-9904-1946-08657-7), *Note on normal numbers*


### Real-Argument Positivity and Quantitative Remainder Bounds for Truncated Exponentials

`PaperLib.NumberTheory.Analytic.TruncExpBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/TruncExpBounds.lean) · 10 public theorems · 0 definitions · 288 lines

This module extends `AnalyticNumberTheory.truncExp` and `AnalyticNumberTheory.div_exp_pow_le_factorial` from `PaperLib.NumberTheory.Analytic.HarperSplitting` with real-argument evaluations, even-degree positivity along the real axis, and quantitative complex Taylor-tail remainder bounds:

1. Real-argument specializations `truncExp_ofReal`, `re_truncExp_ofReal`, and `im_truncExp_ofReal`.
2. Even-degree product lower bound `1 ≤ (truncExp (2 * m) x).re * (truncExp (2 * m) (-x)).re` and strict positivity `0 < (truncExp (2 * m) x).re` for all `x : ℝ`.
3. Quantitative complex Taylor-tail remainder bounds `norm_truncExp_sub_exp_le_div_factorial`, `pow_div_factorial_le_mul_exp_pow`, and `norm_truncExp_sub_exp_le_of_norm_le`.

**Main results**

- `AnalyticNumberTheory.truncExp_ofReal`, `AnalyticNumberTheory.re_truncExp_ofReal`, `AnalyticNumberTheory.im_truncExp_ofReal`: real-argument evaluation, real part, and vanishing imaginary part of `truncExp`.
- `AnalyticNumberTheory.one_le_truncExp_even_mul_neg`, `AnalyticNumberTheory.truncExp_even_pos`: reciprocal product lower bound and strict positivity for even-degree truncated exponentials on `ℝ`.
- `AnalyticNumberTheory.norm_truncExp_sub_exp_le_div_factorial`: complex Taylor-tail bound `‖truncExp K z - Complex.exp z‖ ≤ ‖z‖ ^ K / K!` whenever `2 * ‖z‖ ≤ K + 1`.
- `AnalyticNumberTheory.pow_div_factorial_le_mul_exp_pow`: Stirling-type upper bound `‖z‖ ^ K / K! ≤ (c * Real.exp 1) ^ K` whenever `0 ≤ c` and `‖z‖ ≤ c * K`.
- `AnalyticNumberTheory.norm_truncExp_sub_exp_le_of_norm_le`: combined Taylor-tail bound `‖truncExp K z - Complex.exp z‖ ≤ ‖z‖ ^ K / K! ≤ (a * Real.exp 1 / 10) ^ K` for `0 < a ≤ 1`.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*


### Vaaler Trigonometric Polynomial Approximation of the Sawtooth Function

`PaperLib.NumberTheory.Analytic.VaalerApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/VaalerApproximation.lean) · 68 public theorems · 11 definitions · 1,297 lines

Flags: 1 formalization caveat

Vaaler's degree-$J$ trigonometric approximation $\psi^*_J(x)$ of $\tilde{B}_1(x) = \{x\} - 1/2$ (`Asymptotics.periodicBernoulli 1`), its nonnegative Fejér error majorant $\sigma_J(x)$, and the unconditional 1D indicator sandwich for `Real.distInt y ≤ δ` ($J \ge 0$, $0 \le \delta \le 1/2$).

**Main declarations**

- `CircleMethod.vaalerWeight`, `CircleMethod.vaalerWeight_nonneg`, `CircleMethod.vaalerWeight_le_one`: Vaaler's smoothing weight $W(t) \in [0, 1]$ on $[-1, 1]$.
- `CircleMethod.vaalerSawtooth`, `CircleMethod.vaalerError`, `CircleMethod.vaalerCoeff`, `CircleMethod.vaalerErrorCoeff`: trigonometric approximants and complex Fourier coefficients.
- `CircleMethod.vaalerError_nonneg`, `CircleMethod.abs_vaalerSawtooth_sub_periodicBernoulli_le`: Fejér nonnegativity and Vaaler's sawtooth inequality $|\psi^*_J(x) - \tilde{B}_1(x)| \le \sigma_J(x)$.
- `CircleMethod.vaalerSawtoothDiff`, `CircleMethod.vaalerErrorSum`, `CircleMethod.vaalerDiffCoeff`, `CircleMethod.vaalerErrorSumCoeff`, `CircleMethod.abs_indicator_distInt_sub_vaaler_le`: 1D indicator sandwich for `Real.distInt y ≤ δ` with Fourier coefficient bounds.

**Literature-linked results**

- *theorem, exact match* — Proves pointwise domination |B̃₁(x) - ψ*_J(x)| ≤ σ_J(x), exact finite Fourier series representations, coefficient bounds, and the two-sided trigonometric indicator sandwich for ||y|| ≤ δ. (68 declarations; Vaaler 1985)

**Sources**: [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Vaaler 1985](https://doi.org/10.1090/s0273-0979-1985-15349-2), *Some extremal functions in Fourier analysis*


### Vaughan's Convolution Identity and Mean-Square Arithmetic Bounds

`PaperLib.NumberTheory.Analytic.VaughanIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/VaughanIdentity.lean) · 34 public theorems · 10 definitions · 788 lines

This module formalizes Vaughan's algebraic identity in the Dirichlet convolution ring of real arithmetic functions and its bilinear summatory decomposition for sequences valued in a real module, together with pointwise support bounds for the Vaughan auxiliary weights and mean-square estimates for the divisor-counting and von Mangoldt functions:

- Truncated Möbius and von Mangoldt kernels (`ArithmeticFunction.moebiusTrunc`, `ArithmeticFunction.vonMangoldtTrunc`), their high-range remainders (`ArithmeticFunction.moebiusRem`, `ArithmeticFunction.vonMangoldtRem`), and the Type I and Type II Vaughan convolution weights (`ArithmeticFunction.vaughanWeightA`, `ArithmeticFunction.vaughanWeightB`).
- Pointwise magnitude and support bounds for `vaughanWeightA` and `vaughanWeightB` (`ArithmeticFunction.abs_vaughanWeightA_le_log`, `ArithmeticFunction.vaughanWeightA_eq_zero_of_gt`, `ArithmeticFunction.abs_vaughanWeightB_le_card_divisors`, `ArithmeticFunction.vaughanWeightB_eq_zero_of_le`), along with summatory first- and second-moment bounds for divisor counts and `vonMangoldt` (`ArithmeticFunction.sum_Icc_card_divisors_sq_le`, `ArithmeticFunction.sum_Icc_vonMangoldt_le`, `ArithmeticFunction.sum_Icc_vonMangoldt_sq_le`).
- Vaughan's exact identity in `ArithmeticFunction ℝ` (`ArithmeticFunction.vonMangoldt_eq_vaughan_decomp`) and its four-piece summatory decomposition (`ArithmeticFunction.vaughanSumZero`, `ArithmeticFunction.vaughanSumTypeIOne`, `ArithmeticFunction.vaughanSumTypeITwo`, `ArithmeticFunction.vaughanSumTypeII`, `ArithmeticFunction.sum_Icc_vonMangoldt_smul_eq_vaughan`, `ArithmeticFunction.sum_Icc_vonMangoldt_mul_eq_vaughan`).

**Main declarations**

- `ArithmeticFunction.moebiusTrunc`, `ArithmeticFunction.vonMangoldtTrunc`, `ArithmeticFunction.moebiusRem`, `ArithmeticFunction.vonMangoldtRem`: truncated Möbius and von Mangoldt kernels and their high-range remainders.
- `ArithmeticFunction.vaughanWeightA`, `ArithmeticFunction.vaughanWeightB`: Type I and Type II Vaughan auxiliary convolution weights.
- `ArithmeticFunction.abs_vaughanWeightA_le_log`, `ArithmeticFunction.vaughanWeightA_eq_zero_of_gt`, `ArithmeticFunction.abs_vaughanWeightB_le_card_divisors`, `ArithmeticFunction.vaughanWeightB_eq_zero_of_le`: pointwise magnitude and support bounds on the Vaughan weights.
- `ArithmeticFunction.sum_Icc_card_divisors_sq_le`, `ArithmeticFunction.sum_Icc_vonMangoldt_le`, `ArithmeticFunction.sum_Icc_vonMangoldt_sq_le`: summatory mean and mean-square bounds for `Nat.divisors.card` and `ArithmeticFunction.vonMangoldt`.
- `ArithmeticFunction.vonMangoldt_eq_vaughan_decomp`: algebraic Vaughan decomposition in the Dirichlet ring `ArithmeticFunction ℝ`.
- `ArithmeticFunction.vaughanSumZero`, `ArithmeticFunction.vaughanSumTypeIOne`, `ArithmeticFunction.vaughanSumTypeITwo`, `ArithmeticFunction.vaughanSumTypeII`, `ArithmeticFunction.sum_Icc_vonMangoldt_smul_eq_vaughan`, `ArithmeticFunction.sum_Icc_vonMangoldt_mul_eq_vaughan`: summatory Type I / Type II bilinear Vaughan identity over real modules and over `ℂ`.

**Literature-linked results**

- *theorem, exact match* — Proves Vaughan exact Dirichlet-ring identity Λ = F_U + M_V * Λ * F_U - M_V * F_U * 1 + R_V * G_U, the vector-valued summatory decomposition, support bounds, and divisor mean-square estimates. (34 declarations; Vaughan 1980)
- *theorem, close match* — Establishes bilinear convolution decompositions for arithmetic sums twisted by bounded coefficients. (23 declarations; Montgomery & Vaughan 1977)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Vaughan 1980](https://doi.org/10.4064/aa-37-1-111-115), *An elementary method in prime number theory*; [Montgomery & Vaughan 1977](https://doi.org/10.1007/bf01390204), *Exponential sums with multiplicative coefficients*


### Mean-Square Bounds for Vaughan's Type II Kernel and Related Arithmetic Sums

`PaperLib.NumberTheory.Analytic.VaughanMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/VaughanMoment.lean) · 5 public theorems · 0 definitions · 1,402 lines

This module establishes explicit, unconditional estimates for the mean square of Vaughan's Type II weight $b_V(m) = \sum_{d \mid m,\, d > V} \mu(d)$, together with the elementary multiplicative harmonic bounds required in its proof and a Chebyshev-strength mean-square bound for the von Mangoldt function, proved entirely under standard Lean axioms:

- **Totient reciprocal sum (`CircleMethod.sum_Icc_inv_totient_le`)**: for every $X \ge 1$, $\sum_{1 \le n \le X} \varphi(n)^{-1} \le 7 (1 + \log X)$.
- **Coprime Möbius harmonic sum (`CircleMethod.abs_sum_Icc_coprime_moebius_div_le`)**: for every integer $K \ge 1$ and $X \in \mathbb{N}$, $\bigl|\sum_{1 \le v \le X,\, \gcd(v, K) = 1} \mu(v) / v\bigr| \le K / \varphi(K)$.
- **Second moment of Vaughan's Type II weight (`CircleMethod.sum_Icc_vaughanWeightB_sq_le`)**: for every $N \ge 1$ and every real cutoff $V \in \mathbb{R}$, $\sum_{1 \le m \le N} b_V(m)^2 \le 100\,N\,(1 + \log N)^2$.
- **Chebyshev mean-square von Mangoldt bound (`CircleMethod.sum_Icc_vonMangoldt_sq_le_chebyshev`)**: for every $X \ge 1$, $\sum_{1 \le n \le X} \Lambda(n)^2 \le 6 X \log X$.

**Main declarations**

- `CircleMethod.sum_Icc_inv_totient_le`: totient reciprocal partial sum bound $\sum_{1 \le n \le X} \varphi(n)^{-1} \le 7 (1 + \log X)$.
- `CircleMethod.abs_sum_Icc_coprime_moebius_div_le`: coprime Möbius harmonic bound $\bigl|\sum_{1 \le v \le X,\, \gcd(v, K) = 1} \mu(v) / v\bigr| \le K / \varphi(K)$.
- `CircleMethod.sum_Icc_vaughanWeightB_sq_le`: unconditional $O(N (1 + \log N)^2)$ second moment for `ArithmeticFunction.vaughanWeightB`.
- `CircleMethod.sum_Icc_vonMangoldt_sq_le_chebyshev`: Chebyshev-based $O(X \log X)$ second moment for `ArithmeticFunction.vonMangoldt`.

**Literature-linked results**

- *theorem, exact match* — Proves explicit unconditional O(N (1 + log N)³) mean-square bounds for Vaughan Type II kernel b_V(m) together with reciprocal totient, coprime Möbius harmonic, and Chebyshev Λ² mean-square bounds. (5 declarations; Vaughan 1980)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Vaughan 1980](https://doi.org/10.4064/aa-37-1-111-115), *An elementary method in prime number theory*


### Vinogradov Mean Value Solution Counts, Orthogonality, Shift Invariance, and Base Cases

`PaperLib.NumberTheory.Analytic.VinogradovMeanValue.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/VinogradovMeanValue/Defs.lean) · 41 public theorems · 6 definitions · 1,082 lines

This module establishes the foundational Finset-based definitions and theory under standard Lean axioms for Vinogradov's mean value system of degree $k$ in $s$ variables over integer intervals $[a, b] \cap \mathbb{Z}$:

- **Solution sets and counting functions**: `CircleMethod.vinogradovSolFinset`, `CircleMethod.vinogradovCountWithTarget`, `CircleMethod.vinogradovCount`, and `CircleMethod.vinogradovCenteredCount`, together with complete `_def`, `@[simp, grind =]`, monotonicity, degree-antitonicity, and boundary-evaluation APIs.
- **Multivariate Weyl sum and orthogonality inequality**: `CircleMethod.vinogradovWeylSum` built from `CircleMethod.stdExp`, the multivariate Parseval representation on $[0, 1]^k$, and the orthogonality inequality `CircleMethod.vinogradovCountWithTarget_le` showing $J_{s, k}(X; h) \le J_{s, k}(X)$.
- **Translation invariance**: the coordinate-shift bijection `CircleMethod.vinogradovSolFinsetShiftEquiv` via the binomial theorem, yielding the centered-box comparison `CircleMethod.vinogradovCenteredCount_le` and `CircleMethod.vinogradovCenteredCount_le_of_nonneg`.
- **Unconditional base cases and sharpness (under standard Lean axioms)**: the diagonal lower bound `CircleMethod.floor_pow_le_vinogradovCount`, the subcritical exponent-sharpness obstructions `CircleMethod.not_vinogradovCount_bound_of_lt` and `CircleMethod.not_vinogradovCount_forall_eps_of_lt`, the degree-$1$ upper bound `CircleMethod.vinogradovCount_deg_one_le`, and the degree-$2$ supercritical bound `CircleMethod.vinogradovCount_deg_two_le` derived via `Nat.card_divisors_le_divisorRpowBoundConst_mul_rpow`.

**Main declarations**

- `CircleMethod.vinogradovSolFinset`, `CircleMethod.vinogradovCountWithTarget`, `CircleMethod.vinogradovCount`, `CircleMethod.vinogradovCenteredCount`: Finset of solutions to the Tarry--Vinogradov power-sum system and its positive, target-shifted, and centered counts.
- `CircleMethod.vinogradovWeylSum`, `CircleMethod.vinogradovCountWithTarget_le`: degree-$k$ Weyl exponential sum on $[0, 1]^k$ and orthogonality domination by the homogeneous count.
- `CircleMethod.vinogradovSolFinsetShiftEquiv`, `CircleMethod.vinogradovCenteredCount_eq`, `CircleMethod.vinogradovCenteredCount_le`, `CircleMethod.vinogradovCenteredCount_le_of_nonneg`: translation invariance under uniform coordinate shifts and centered-to-positive interval reduction.
- `CircleMethod.floor_pow_le_vinogradovCount`, `CircleMethod.not_vinogradovCount_bound_of_lt`, `CircleMethod.not_vinogradovCount_forall_eps_of_lt`, `CircleMethod.vinogradovCount_deg_one_le`, `CircleMethod.vinogradovCount_three_two_le`, `CircleMethod.vinogradovCount_deg_two_le`: diagonal lower bound, subcritical sharpness counterexamples, and degree-$1$ and degree-$2$ upper bounds under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves Parseval orthogonality equating J_{s,k}(X) to the L^{2s} unit-cube integral of the multivariate Weyl sum, translation invariance, target domination, and exact base cases. (41 declarations; Wooley 2018)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Wooley 2018](https://doi.org/10.1112/plms.12204), *Nested efficient congruencing and relatives of Vinogradov's mean value theorem*


### Vinogradov's Mean Value Theorem and Target / Centered Corollaries

`PaperLib.NumberTheory.Analytic.VinogradovMeanValue.Theorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/VinogradovMeanValue/Theorem.lean) · 5 public theorems · 0 definitions · 196 lines

This module proves the supercritical Bourgain--Demeter--Guth / Wooley Vinogradov Mean Value Theorem (`CircleMethod.vinogradov_mean_value`) for `CircleMethod.vinogradovCount` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) by bridging `CircleMethod.vinogradovCount s k X` to `MeasureTheory.vinogradovCount s k ⌊X⌋₊` and invoking `MeasureTheory.bourgainDemeterGuth_vinogradovMeanValue_supercritical` from `PaperLib.Analysis.NonlinearKineticDecoupling.VinogradovMeanValue`.

**Main results**

- `CircleMethod.vinogradov_mean_value`: Vinogradov's mean value theorem in the supercritical regime `k * (k + 1) / 2 ≤ s` (proved under standard Lean axioms via `p`-adic nested efficient congruencing).
- `CircleMethod.vinogradov_mean_value_critical`: critical-exponent specialization `s = k * (k + 1) / 2`.
- `CircleMethod.vinogradovCountWithTarget_le_of_mean_value`: uniform target-shifted bound $J_{s, k}(X; h) \le C X^{2s - k(k + 1)/2 + \varepsilon}$ across all $h \in \mathbb{Z}^k$.
- `CircleMethod.vinogradovCenteredCount_le_of_mean_value`: centered-box bound on $[-\lfloor C_0 Y \rfloor_+, \lfloor C_0 Y \rfloor_+]$ for all $Y \ge 1$.

**Literature-linked results**

- *theorem, exact match* — Proves the supercritical Bourgain-Demeter-Guth / Wooley Vinogradov Mean Value Theorem J_{s,k}(X) ≪_{s,k,ε} X^{2s - k(k+1)/2 + ε} together with target-shifted and centered corollaries. (5 declarations; Bourgain, Demeter & Guth 2016)
- *theorem, exact match* — Establishes the main conjecture in Vinogradov mean value theorem across all degrees via nested efficient congruencing. (4 declarations; Wooley 2018)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Bourgain, Demeter & Guth 2016](https://doi.org/10.4007/annals.2016.184.2.7), *Proof of the main conjecture in Vinogradov's Mean Value Theorem for degrees higher than three*; [Wooley 2018](https://doi.org/10.1112/plms.12204), *Nested efficient congruencing and relatives of Vinogradov's mean value theorem*


### Exponential-Spacing Short-Interval $L^2$ Mean-Value Theorem

`PaperLib.NumberTheory.Analytic.WeightedHilbert.ExponentialMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeightedHilbert/ExponentialMeanValue.lean) · 2 public theorems · 0 definitions · 1,085 lines

Formalizes the short-interval $L^2$ mean-value theorem for exponential sums with exponentially weighted spacing $$C^{-1} e^{-\beta (\lambda_m + \lambda_n)} \le |\lambda_m - \lambda_n| \qquad (m \ne n),$$ proving that for any strictly increasing sequence $0 = \lambda_0 < \dots < \lambda_{N-1}$ satisfying this separation, any $C > 0$, $\beta \ge 0$, $D \ge 0$, and $a : \mathbb{N} \to \mathbb{C}$, $$\int_0^D \Bigl\|\sum_{n=0}^{N-1} a_n e^{-\lambda_n (\beta + it)}\Bigr\|^2\,dt \le (D + 3\pi C) \sum_{n=0}^{N-1} \|a_n\|^2.$$

**Main declarations**

- `AnalyticNumberTheory.exists_exp_div_minSpacing_gt`: counterexample witness showing that $e^{-2\beta \lambda_0} / \mathrm{minSpacing}(\lambda, 0) > C$ can hold under the exponential spacing hypothesis.
- `AnalyticNumberTheory.integral_norm_exp_neg_sum_sq_le`: the exponential-spacing short-interval $L^2$ mean-value theorem with constant $D + 3\pi C$.

**Literature-linked results**

- *theorem, close match* — Proves the short-interval L² mean-value inequality with constant D + 3πC for Dirichlet sums under exponentially weighted frequency spacing, together with a sharpness witness. (2 declarations; Montgomery & Vaughan 1974)

**Sources**: [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


### Hyperbolic Majorants and Exact Fourier Transforms for Short-Interval Mean Values

`PaperLib.NumberTheory.Analytic.WeightedHilbert.HyperbolicMajorant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeightedHilbert/HyperbolicMajorant.lean) · 8 public theorems · 2 definitions · 967 lines

Flags: 1 formalization caveat

Constructs the smooth hyperbolic-tangent and hyperbolic-secant pointwise majorant on $[0, D]$, $$\mathbf{1}_{[0, D]}(t) \le \Phi_{\beta, D}(t) + \frac{1}{2 \cosh(\pi t / (2\beta))} + \frac{1}{2 \cosh(\pi (t - D) / (2\beta))},$$ where $\Phi_{\beta, D}(t) = \frac{1}{2}(\tanh(\pi t / (2\beta)) - \tanh(\pi (t - D) / (2\beta)))$, and evaluates the exact Fourier transforms of both kernels over $\mathbb{R}$ via dominated convergence on paired geometric series and Mittag-Leffler cotangent partial fractions.

**Main declarations**

- `AnalyticNumberTheory.phiKernel`: the smooth hyperbolic-tangent window kernel $\Phi_{\beta, D}$.
- `AnalyticNumberTheory.indicator_le_phiKernel_add_cosh`: pointwise majorant bound on $\mathbb{R}$.
- `AnalyticNumberTheory.integrable_phiKernel`, `AnalyticNumberTheory.integrable_inv_two_cosh_scaled`: global $L^1(\mathbb{R})$ integrability of the majorant kernels.
- `AnalyticNumberTheory.integral_inv_two_cosh_scaled_mul_exp`, `AnalyticNumberTheory.integral_inv_two_cosh_shift_mul_exp`, `AnalyticNumberTheory.integral_phiKernel_mul_exp`: exact Fourier transforms over $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proves pointwise indicator majorization on [0, D] and evaluates exact Fourier transforms of the hyperbolic-tangent and hyperbolic-secant kernels via Mittag-Leffler partial fractions. (8 declarations; Montgomery & Vaughan 1974)

**Sources**: [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


### Per-Index Weighted Montgomery–Vaughan Hilbert Inequality

`PaperLib.NumberTheory.Analytic.WeightedHilbert.Inequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeightedHilbert/Inequality.lean) · 32 public theorems · 4 definitions · 1,484 lines

Flags: 1 formalization caveat

Formalizes the pointwise minimum spacing `AnalyticNumberTheory.minSpacing` of a finite real sequence, the symmetric lower-spacing predicate `AnalyticNumberTheory.IsMinSpacedBy`, the weighted Preissmann $L^2$ partial-fractions identity, discrete Riesz sunrise and Hardy–Littlewood maximal bounds, the weighted Montgomery–Vaughan Hilbert inequalities with constant $3\pi / 2$ (both for general `IsMinSpacedBy` weights and directly in terms of `minSpacing`), and the resulting short-interval $L^2$ mean-value bounds for finite exponential sums.

**Main declarations**

- `AnalyticNumberTheory.minSpacing`, `AnalyticNumberTheory.IsMinSpacedBy`: pointwise minimum spacing and lower-spacing predicates, with `@[simp]` subsingleton guard, injectivity iff positivity on `[Nontrivial]`, comparison with `AnalyticNumberTheory.IsWellSpaced`, and positive and negative `[Nontrivial]` witnesses.
- `AnalyticNumberTheory.norm_sum_weighted_hilbert_complex_le`, `AnalyticNumberTheory.norm_sum_weighted_hilbert_complex_conj_le`, `AnalyticNumberTheory.norm_sum_weighted_hilbert_complex_self_le`, `AnalyticNumberTheory.abs_sum_weighted_hilbert_le`, `AnalyticNumberTheory.norm_sum_hilbert_complex_self_le_minSpacing`: weighted Montgomery–Vaughan Hilbert inequalities with constant $3\pi / 2$.
- `AnalyticNumberTheory.intervalIntegral_norm_expSum_sq_le`, `AnalyticNumberTheory.integral_norm_exp_neg_mul_I_sum_sq_le_minSpacing`: short-interval $L^2$ mean-value corollaries on $[t_0, t_0 + D]$ and $[0, D]$.

**Literature-linked results**

- *theorem, exact match* — Proves the weighted Preissmann partial-fractions identity, discrete Riesz sunrise bounds, the weighted Montgomery-Vaughan Hilbert inequality with constant 3π/2, and short-interval L² mean-value bounds. (32 declarations; Montgomery & Vaughan 1974)

**Sources**: [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


### Waring Counts, Weyl Sums, and Farey Circle-Method Decomposition

`PaperLib.NumberTheory.Analytic.WeylSum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeylSum/Basic.lean) · 31 public theorems · 9 definitions · 400 lines

Flags: 1 formalization caveat

This module defines truncated and unrestricted Waring representation counts, degree-$k$ Weyl exponential sums, complete modular sums, continuous Weyl oscillatory integrals, and forward difference operators for integer phases, and establishes truncation stabilization alongside the circle-orthogonality and Farey major/minor arc integral decomposition.

**Main declarations**

- `CircleMethod.waringRepCountTrunc`, `CircleMethod.waringRepCount`: truncated and unrestricted Waring representation counts $R_{s,k}(N; P)$ and $R_{s,k}(N)$.
- `CircleMethod.finite_waringRepSet`, `CircleMethod.waringRepCount_eq_trunc`: finiteness of positive-integer representations for $k \ge 1$ and stabilization $R_{s,k}(N) = R_{s,k}(N; P)$ for $N < P^k$.
- `CircleMethod.waringRepCount_two_two_two`, `CircleMethod.waringRepCount_two_two_three`: non-vacuity witnesses for two squares.
- `CircleMethod.weylSum`, `CircleMethod.completeModSum`, `CircleMethod.weylOscIntegral`: degree-$k$ Weyl sum $f_k(\alpha; P)$, complete modular sum $S_k(q, a)$, and continuous oscillatory integral $v_k(\beta; P)$.
- `CircleMethod.fwdDiff`, `CircleMethod.iterFwdDiff`, `CircleMethod.phaseExpSum`, `CircleMethod.shiftedInter`: forward-difference operators, general phase sums $T(\Phi; J)$, and shifted intersections $J(h_1, \dots, h_j)$.
- `CircleMethod.waringRepCountTrunc_eq_farey_decomp`: Farey major/minor arc integral decomposition for $R_{s,k}(N; P)$ when $K > 2Q$.

**Literature-linked results**

- *theorem, close match* — Proves truncation stabilization for Waring counts, circle orthogonality R_{s,k}(N; P) = ∫₀¹ f_k(α; P)^s e(-Nα) dα, and Farey major/minor arc integral splitting. (31 declarations; Hardy & Littlewood 1928)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Hardy & Littlewood 1928](https://doi.org/10.1112/plms/s2-28.1.518), *Some Problems of 'Partitio Numerorum' (VIII): The Number Γ(k) in Waring's Problem for Fourth and Higher Powers*


### Normalized Complete Modular Power Sums, CRT Multiplicativity, and Hua's Bound

`PaperLib.NumberTheory.Analytic.WeylSum.CompleteModSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeylSum/CompleteModSum.lean) · 43 public theorems · 2 definitions · 1,186 lines

Flags: 1 formalization caveat

This module develops the arithmetic and analytic theory of normalized complete modular power sums $G_k(q, a) := q^{-1} S_k(q, a) = q^{-1} \sum_{r=1}^q e(a r^k / q)$ and generalized Waring--Ramanujan sums $A_c(q, N)$ under standard Lean axioms: basic API and `ZMod` identification, CRT multiplicativity and reality, sharp prime Gauss-sum bounds via `ZMod.norm_sum_mulChar_mul_stdAddChar_eq_sqrt`, unramified and ramified prime-power reductions, Hua's global bound $|G_k(q, a)| \le C_{k, \varepsilon} q^{\varepsilon - 1/k}$, and concrete witnesses.

**Main declarations**

- `CircleMethod.gaussPowerSum`, `CircleMethod.gaussPowerSum_def`, `CircleMethod.completeModSum_one_mod`, `CircleMethod.gaussPowerSum_zero_mod`, `CircleMethod.gaussPowerSum_one_mod`, `CircleMethod.gaussPowerSum_zero_num`, `CircleMethod.norm_gaussPowerSum_le_one`, `CircleMethod.gaussPowerSum_add_mul`, `CircleMethod.star_gaussPowerSum`, `CircleMethod.gaussPowerSum_neg`, `CircleMethod.completeModSum_eq_sum_zmod`, `CircleMethod.gaussPowerSum_mul_cancel`, `CircleMethod.gaussPowerSum_mul_pow_of_coprime`.
- `CircleMethod.completeModSum_mul_of_coprime`, `CircleMethod.gaussPowerSum_mul_of_coprime`, `CircleMethod.genWaringRamanujanSum`, `CircleMethod.genWaringRamanujanSum_one`, `CircleMethod.genWaringRamanujanSum_mul_of_coprime`, `CircleMethod.genWaringRamanujanSum_im_eq_zero`.
- `CircleMethod.norm_completeModSum_prime_le`, `CircleMethod.norm_gaussPowerSum_prime_le`.
- `CircleMethod.completeModSum_prime_pow_of_not_dvd_of_le`, `CircleMethod.gaussPowerSum_prime_pow_reduction_of_not_dvd`, `CircleMethod.norm_gaussPowerSum_prime_pow_le_rpow_of_not_dvd`, `CircleMethod.norm_gaussPowerSum_prime_pow_mul_add_one_le_of_not_dvd`, `CircleMethod.norm_gaussPowerSum_prime_pow_le_of_not_dvd`, `CircleMethod.gaussPowerSum_prime_pow_reduction`, `CircleMethod.norm_gaussPowerSum_prime_pow_le`.
- `CircleMethod.exists_norm_gaussPowerSum_le`, `CircleMethod.gaussPowerSum_two_one_one`, `CircleMethod.completeModSum_two_three_one`, `CircleMethod.norm_completeModSum_two_three_one`, `CircleMethod.norm_gaussPowerSum_two_three_one`.

**Literature-linked results**

- *theorem, close match* — Proves CRT twisted multiplicativity, sharp √p prime Gauss-sum bounds, Hensel prime-power reductions, and Hua global bound |G_k(q, a)| ≪_{k,ε} q^{ε - 1/k}. (43 declarations; Hardy & Littlewood 1928)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Hardy & Littlewood 1928](https://doi.org/10.1112/plms/s2-28.1.518), *Some Problems of 'Partitio Numerorum' (VIII): The Number Γ(k) in Waring's Problem for Fourth and Higher Powers*


### Iterated Weyl Differencing and Weyl's Inequality

`PaperLib.NumberTheory.Analytic.WeylSum.Differencing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeylSum/Differencing.lean) · 2 public theorems · 0 definitions · 734 lines

This module establishes the $j$-fold Weyl differencing inequality for general integer-phase exponential sums and deduces Weyl's dyadic-exponent minor-arc bound for degree-$k$ Weyl sums $f_k(\alpha; P)$ together with the resulting power-saving estimate for complete modular sums $S_k(q, a)$.

**Main declarations**

- `CircleMethod.weyl_differencing_bound`: $j$-fold Weyl differencing inequality bounding $|T(\Phi; J)|^{2^j}$ by $(2P)^{2^j - j - 1}$ times the real part of the $j$-fold differenced exponential sum over $|h_r| < P$.
- `CircleMethod.exists_weyl_inequality`: Weyl's inequality for degree-$k$ polynomial exponential sums $f_k(\alpha; P)$ ($k \ge 2$) at reduced rational approximations $|\alpha - a/q| \le q^{-2}$, together with the consequent bound on complete modular sums $S_k(q, a)$.

**Literature-linked results**

- *theorem, exact match* — Proves the j-fold Weyl differencing inequality for integer-phase exponential sums and deduces Weyl minor-arc bound for degree-k Weyl sums and power saving for S_k(q, a). (2 declarations; Weyl 1916)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*


### Mean-Value Bounds for Waring Counts and Hilbert's Waring Theorem

`PaperLib.NumberTheory.Analytic.WeylSum.HilbertWaring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeylSum/HilbertWaring.lean) · 11 public theorems · 1 definitions · 997 lines

Flags: 1 formalization caveat

This module proves Hilbert's Waring theorem unconditionally by combining Hardy–Littlewood Farey dissection of the $L^{2s}$ circle mean value of degree-$k$ Weyl sums with Shnirel'man's additive basis theorem, and develops the basic API, lower bounds, $k = 0$ sharpness counterexample, and exact small-exponent evaluations for Waring's constant `Nat.waringNumber`.

**Main declarations**

- `CircleMethod.exists_sum_waringRepCountTrunc_sq_le`: Hardy–Littlewood $L^2$ mean-value upper bound $\sum_{N=1}^{s P^k} R_{s,k}(N; P)^2 \le C P^{2s - k}$ for $k \ge 2$ and $s \ge 2 k \cdot 2^k$.
- `Nat.waringNumber`, `Nat.waringNumber_def`: Waring's constant $g(k)$, defined as the least $g \in \mathbb{N}$ such that every natural number is a sum of $g$ $k$-th powers.
- `Nat.hilbert_waring`, `Nat.exists_sum_pow_waringNumber`, `Nat.waringNumber_le_of_forall_exists`: Hilbert's Waring theorem for every $k \ge 1$ and the extremal characterization of $g(k)$.
- `Nat.one_le_waringNumber`, `Nat.two_pow_le_waringNumber`: lower bounds $1 \le g(k)$ ($k \ge 1$) and $2^k \le g(k)$ ($k \ge 2$).
- `Nat.not_exists_bound_sum_pow_zero`, `Nat.waringNumber_zero`, `Nat.waringNumber_one`, `Nat.waringNumber_two`: $k = 0$ sharpness counterexample and exact values $g(0) = 0$, $g(1) = 1$, and $g(2) = 4$.

**Literature-linked results**

- *theorem, exact match* — Proves Hilbert-Waring finiteness theorem that every natural number is a sum of a bounded number g(k) of k-th powers for every k ≥ 1, together with Euler lower bounds and exact evaluations for k = 1. (11 declarations; Hilbert 1909)
- *theorem, close match* — Establishes mean-value upper bounds for Waring representation counts via Farey circle-method dissection. (1 declaration; Wooley 1992)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Hilbert 1909](https://doi.org/10.1007/bf01450405), *Beweis für die Darstellbarkeit der ganzen Zahlen durch eine feste Anzahl n-ter Potenzen (Waringsches Problem)*; [Wooley 1992](https://doi.org/10.2307/2946566), *Large Improvements in Waring's Problem*


### Major-Arc Local Approximation and Oscillatory Integral Decay

`PaperLib.NumberTheory.Analytic.WeylSum.MajorArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeylSum/MajorArc.lean) · 2 public theorems · 0 definitions · 399 lines

This module establishes the major-arc Euler–Maclaurin local approximation factorizing the degree-$k$ Weyl sum $f_k(a/q + \beta; P)$ into the normalized complete modular sum $q^{-1} S_k(q, a)$ and the continuous Weyl oscillatory integral $v_k(\beta; P)$, together with the van der Corput $O(\min(P, |\beta|^{-1/k}))$ decay bound on $v_k(\beta; P)$ for $k \ge 2$.

**Main declarations**

- `CircleMethod.norm_weylSum_sub_major_approx_le`: major-arc Euler–Maclaurin factorization error bound $|f_k(a/q + \beta; P) - q^{-1} S_k(q, a)\, v_k(\beta; P)| \le q(2 + 2\pi k |\beta| P^k)$.
- `CircleMethod.norm_weylOscIntegral_le`: van der Corput decay bound $|v_k(\beta; P)| \le \min(P, 2|\beta|^{-1/k})$ for $k \ge 2$ and $\beta \ne 0$.

**Literature-linked results**

- *theorem, exact match* — Proves the major-arc local approximation f_k(a/q + β; P) = q⁻¹ S_k(q, a) v_k(β; P) + O(q(1 + |β| P^k)) and van der Corput O(min(P, |β|^{-1/k})) decay of v_k(β; P). (2 declarations; Hardy & Littlewood 1928)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Hardy & Littlewood 1928](https://doi.org/10.1112/plms/s2-28.1.518), *Some Problems of 'Partitio Numerorum' (VIII): The Number Γ(k) in Waring's Problem for Fourth and Higher Powers*


### Quadratic Exponential Sums with Uniform Linear Phase

`PaperLib.NumberTheory.Analytic.WeylSum.QuadraticLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeylSum/QuadraticLinear.lean) · 12 public theorems · 1 definitions · 567 lines

This module develops quadratic Weyl exponential sums with an arbitrary linear phase shift over general integer intervals, $$S(M, L; \alpha, \beta) = \sum_{\ell = M}^{M + L - 1} e(\alpha \ell^2 + \beta \ell),$$ and proves uniform rational-approximation bounds in $(M, \beta)$ together with almost-everywhere square-root cancellation estimates unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CircleMethod.quadLinearExpSum`: quadratic Weyl sum $S(M, L; \alpha, \beta)$ over the integer block $[M, M + L)$.

**Main results**

- `CircleMethod.quadLinearExpSum_def`, `CircleMethod.quadLinearExpSum_zero_len`, `CircleMethod.quadLinearExpSum_zero_freq`, `CircleMethod.norm_quadLinearExpSum_le`: basic unfolding, boundary evaluations, and trivial triangle-inequality bound.
- `CircleMethod.quadLinearExpSum_shift`, `CircleMethod.norm_quadLinearExpSum_shift`: translation invariance of the block start $M$ up to a unimodular factor and linear frequency shift.
- `CircleMethod.norm_quadLinearExpSum_sq_le`, `CircleMethod.norm_quadLinearExpSum_le_of_rat_approx`: single-step Weyl differencing and the uniform rational-approximation bound in $(M, \beta)$.
- `CircleMethod.ae_exists_balanced_rat_approx`: Lebesgue-almost-everywhere well-balanced dyadic rational approximations via Dirichlet's theorem and the first Borel--Cantelli lemma.
- `CircleMethod.ae_exists_quadLinearExpSum_bound`, `CircleMethod.ae_exists_quadLinearExpSum_bound_all_len`: Lebesgue-almost-everywhere uniform $L^{1/2 + \varepsilon}$ cancellation on a single full-measure set independent of $\varepsilon$.
- `CircleMethod.not_quadLinearExpSum_sqrt_bound_at_zero`: sharpness witness showing $\alpha = 0$ fails any $O(L^{1/2 + \varepsilon})$ bound with $\varepsilon < 1/2$.

**Literature-linked results**

- *theorem, close match* — Proves interval-translation identities, uniform Weyl differencing bounds independent of (M, β), and almost-everywhere square-root cancellation. (12 declarations; Weyl 1916)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*


### Waring Singular Integral, Oscillatory Decay, Truncation, and Gamma Ratios

`PaperLib.NumberTheory.Analytic.WeylSum.SingularIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeylSum/SingularIntegral.lean) · 20 public theorems · 5 definitions · 1,360 lines

This module develops the continuous Waring oscillatory integral $v_k(\beta; R)$ for real upper limits $R$, its van der Corput decay and $L^1$ tail bounds, the exact Fourier–convolution evaluation of the Waring singular integral, quantitative truncation comparisons for standard and generalized Waring boxes, and dimension-free Stirling bounds on $\Gamma(1 + 1/k)^d / \Gamma(d/k)$.

**Main declarations**

- `CircleMethod.weylOscIntegralReal` with `_def`, `_zero_bound`, `_zero_freq`, `_natCast`, `_neg_freq`, `continuous_weylOscIntegralReal`, `norm_weylOscIntegralReal_le_self`, and `weylOscIntegralReal_scale`.
- `CircleMethod.norm_weylOscIntegralReal_le`, `CircleMethod.norm_weylOscIntegralReal_le_rpow`, `CircleMethod.norm_weylOscIntegral_le_rpow`: van der Corput decay bounds for $k \ge 2$.
- `CircleMethod.integrable_prod_weylOscIntegralReal_mul_stdExp`, `CircleMethod.integrable_weylOscIntegralReal_pow_mul_stdExp`, `CircleMethod.norm_setIntegral_prod_weylOscIntegralReal_tail_le`, `CircleMethod.norm_setIntegral_weylOscIntegralReal_pow_tail_le`: global integrability and explicit tail bounds on $\{|\beta| > T\}$ for $d \ge k + 1$.
- `CircleMethod.integral_weylOscIntegralReal_pow_mul_stdExp`, `CircleMethod.integral_weylOscIntegralReal_two_three`: exact Waring singular integral evaluation and its $(k, d, N) = (2, 3, 1)$ specialization evaluating to $\pi / 4$.
- `CircleMethod.norm_integral_prod_weylOscIntegral_sub_singularIntegral_le`, `CircleMethod.norm_integral_weylOscIntegral_sub_singularIntegral_le`: quantitative truncation comparisons replacing continuous box limits by integer floors.
- `CircleMethod.exists_gamma_ratio_dimension_free_bounds`: dimension-free two-sided Stirling bounds $c_1^d d^{-d/k} \le \Gamma(1 + 1/k)^d / \Gamma(d/k) \le c_2^d d^{-d/k}$ ($d \ge 1$).

**Literature-linked results**

- *theorem, exact match* — Proves van der Corput decay and L¹ tail bounds for v_k(β; R), exact Gamma-function Fourier evaluation of the Waring singular integral, and quantitative box-truncation bounds. (20 declarations; Hardy & Littlewood 1928)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Hardy & Littlewood 1928](https://doi.org/10.1112/plms/s2-28.1.518), *Some Problems of 'Partitio Numerorum' (VIII): The Number Γ(k) in Waring's Problem for Fourth and Higher Powers*


### Waring and Generalized Waring Singular Series

`PaperLib.NumberTheory.Analytic.WeylSum.SingularSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeylSum/SingularSeries.lean) · 26 public theorems · 5 definitions · 1,415 lines

This module develops the standard Lean axioms arithmetic and analytic theory of the generalized Waring singular series $\mathfrak{S}_c(N) = \sum_{q=1}^\infty A_c(q, N)$ and its standard specialization $\mathfrak{S}_{d,k}(N)$: uniform term bounds and absolute convergence for $d \ge 2^k + 1$, quantitative truncation tail bounds and global upper bounds, exact identification of prime-power partial sums with normalized modular solution counts, Euler product factorization into nonnegative local factors $\chi_N(p)$, uniform prime-tail lower bounds via Weierstrass product estimates, general and sharp Hensel lifting for diagonal power congruences, and uniform dimension-free two-sided bounds $a^d \le \mathfrak{S}(N) \le A$ for both standard and generalized Waring problems.

**Main declarations**

- `CircleMethod.genWaringSingularSeries`, `CircleMethod.genWaringSingularSeries_def`, `CircleMethod.waringSingularSeries`, `CircleMethod.waringSingularSeries_def`, `CircleMethod.genWaringLocalFactor`, `CircleMethod.genWaringLocalFactor_def`, `CircleMethod.waringLocalFactor`, `CircleMethod.waringLocalFactor_def`, `CircleMethod.genWaringModSolCount`, `CircleMethod.genWaringModSolCount_def`.
- `CircleMethod.exists_norm_genWaringRamanujanSum_le`, `CircleMethod.summable_norm_genWaringRamanujanSum`, `CircleMethod.summable_genWaringRamanujanSum`, `CircleMethod.genWaringSingularSeries_im_eq_zero`, `CircleMethod.waringSingularSeries_im_eq_zero`, `CircleMethod.exists_genWaringSingularSeries_tail_le`, `CircleMethod.exists_genWaringSingularSeries_upper_bound`, `CircleMethod.waringSingularSeries_re_le`.
- `CircleMethod.sum_genWaringRamanujanSum_prime_pow_eq_modSolCount`, `CircleMethod.genWaringLocalFactor_im_eq_zero`, `CircleMethod.genWaringLocalFactor_nonneg`, `CircleMethod.tendsto_modSolCount_div_pow_genWaringLocalFactor`, `CircleMethod.tendsto_prod_genWaringLocalFactor`, `CircleMethod.genWaringSingularSeries_eq_tprod_localFactor`, `CircleMethod.exists_prime_threshold_prod_localFactor_ge_half`.
- `CircleMethod.le_genWaringLocalFactor_re_of_hensel_sol`, `CircleMethod.le_genWaringLocalFactor_re_of_sharp_hensel_sol`.

**Literature-linked results**

- *theorem, exact match* — Proves absolute convergence and truncation bounds for d ≥ 2^k + 1, exact identification of prime-power partial sums with modular solution densities, Euler-product factorization, and Hensel lifting. (26 declarations; Hardy & Littlewood 1928)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Hardy & Littlewood 1928](https://doi.org/10.1112/plms/s2-28.1.518), *Some Problems of 'Partitio Numerorum' (VIII): The Number Γ(k) in Waring's Problem for Fourth and Higher Powers*


### Vinogradov–Bourgain Sharpened Hua and Weyl Inequalities

`PaperLib.NumberTheory.Analytic.WeylSum.VinogradovWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeylSum/VinogradovWeyl.lean) · 3 public theorems · 1 definitions · 1,463 lines

This module deduces Bourgain's sharpened $L^{k(k+1)}$ Hua moment bound, Bourgain's sharpened Weyl minor-arc inequality with exponent $(k(k-1))^{-1}$, and the corresponding power-saving estimate for complete modular exponential sums $S_k(q, a)$ under standard Lean axioms from the Bourgain–Demeter–Guth Vinogradov Mean Value Theorem (`MeasureTheory.bourgainDemeterGuth_vinogradovMeanValue_critical`) together with classical Weyl differencing (`CircleMethod.exists_weyl_inequality`) for $k = 2$.

**Main declarations**

- `CircleMethod.exists_bourgain_hua_bound`: Bourgain's sharpened Hua $L^{k(k+1)}$ moment bound for `CircleMethod.weylSum k X`.
- `CircleMethod.exists_bourgain_weyl_inequality`: Bourgain's sharpened Weyl inequality for `CircleMethod.weylSum k X` at reduced rational approximations $|\xi - a/q| \le q^{-2}$.
- `CircleMethod.exists_completeModSum_bourgain_bound`: Bourgain's power-saving bound for normalized complete modular sums $q^{-1} S_k(q, a)$.

**Literature-linked results**

- *theorem, close match* — Deduces Bourgain sharpened L^{k(k+1)} Hua moment inequality, minor-arc Weyl saving with exponent 1/(k(k-1)), and complete modular sum bounds from the Bourgain-Demeter-Guth Vinogradov Mean Value Theorem. (3 declarations; Bourgain, Demeter & Guth 2016)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Bourgain, Demeter & Guth 2016](https://doi.org/10.4007/annals.2016.184.2.7), *Proof of the main conjecture in Vinogradov's Mean Value Theorem for degrees higher than three*


### Dimension-Free Two-Sided Bounds for Waring and Generalized Waring Singular Series

`PaperLib.NumberTheory.Analytic.WeylSum.WaringSingularSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Analytic/WeylSum/WaringSingularSeries.lean) · 3 public theorems · 0 definitions · 474 lines

This module establishes uniform, dimension-free two-sided bounds $a^d \le \mathrm{Re}(\mathfrak{S}(N)) \le A$ for the standard Waring singular series $\mathfrak{S}_{d,k}(N)$ ($d \ge 2^k + 1$) and for generalized diagonal Waring singular series $\mathfrak{S}_c(N)$ admitting primitive local solutions:

- `CircleMethod.waringLocalFactor_ge_pow`: Chevalley–Warning / Cauchy–Davenport local solvability and sharp Hensel lifting yield $\mathrm{Re}(\chi_N(p)) \ge p^{-\gamma(d - 1)}$ for all primes $p$ and $d \ge 2^k + 1$.
- `CircleMethod.exists_waringSingularSeries_bounds`: uniform constants $a_k, A_k > 0$ depending only on $k \ge 2$ such that $a_k^d \le \mathrm{Re}(\mathfrak{S}_{d,k}(N)) \le A_k$ for all $d \ge 2^k + 1$ and $N \in \mathbb{N}$.
- `CircleMethod.exists_genWaringSingularSeries_bounds`: uniform constants $a_{k,c_{\max}}, A_{k,c_{\max}} > 0$ depending only on $k \ge 2$ and $c_{\max} \ge 1$ such that $a_{k,c_{\max}}^d \le \mathrm{Re}(\mathfrak{S}_c(N)) \le A_{k,c_{\max}}$ whenever $1 \le c_i \le c_{\max}$ and every prime $p$ admits a primitive modular solution modulo $p^{2 v_p(k c_{i_0}) + 1}$.

**Main declarations**

- `CircleMethod.waringLocalFactor_ge_pow`
- `CircleMethod.exists_waringSingularSeries_bounds`
- `CircleMethod.exists_genWaringSingularSeries_bounds`

**Literature-linked results**

- *theorem, close match* — Establishes uniform two-sided positive bounds for standard (d ≥ 2^k + 1) and generalized diagonal Waring singular series via Cauchy-Davenport / Hensel local factor lower bounds. (3 declarations; Hardy & Littlewood 1928)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Hardy & Littlewood 1928](https://doi.org/10.1112/plms/s2-28.1.518), *Some Problems of 'Partitio Numerorum' (VIII): The Number Γ(k) in Waring's Problem for Fourth and Higher Powers*


