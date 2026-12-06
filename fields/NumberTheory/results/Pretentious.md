# Pretentious

Area `PaperLib.NumberTheory.Pretentious` of DeepMind's PaperLib: 34 modules, 426 public theorems, 57 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 77 | Granville–Soundararajan Pretentious Distance and Multiplicative Twists |
| `BoundedVariationAveraging` | 11 | Hall–Tenenbaum Bounded-Variation Periodic Prime-Phase Averaging |
| `CharacterDistance` | 21 | Pretentious Character Distance Sums and Maximal Incomplete Character Sums |
| `Concentration` | 9 | Pretentious Concentration Inequality in Arithmetic Progressions |
| `Convergence` | 9 | Pretentious Repulsion and Klurman's Convergence Theorem |
| `EulerProductBridge` | 7 | Two-Sided Euler-Product Bridges for Completely Multiplicative Functions |
| `Halasz` | 14 | Quantitative Archimedean Repulsion and $L$-Series Bounds |
| `HalaszAveraging` | 1 | Montgomery Prime-Averaging Lemma |
| `HalaszBound` | 4 | Halász-Type Bounds for Dirichlet L-Functions and Twisted Harmonic Sums |
| `HalaszFejer` | 1 | Fejér-Average Distance Monotonicity |
| `HalaszLogarithmic` | 5 | Logarithmic Halász Inequality and Pretentious Scale Monotonicity |
| `HalaszMeanValue` | 4 | Dyadic Plancherel and Montgomery–Vaughan Mean-Value Bounds |
| `HalaszTheorem` | 3 | Halász–Montgomery–Tenenbaum Mean-Value Inequality |
| `Lipschitz` | 4 | Hall–Tenenbaum Upper Bounds, Twisted Average Comparisons, and Multiplicative Lipschitz Estimates |
| `LogarithmicBound` | 3 | Sharp Logarithmic Mean-Value Bound for Multiplicative Functions |
| `LogarithmicMeanSquare` | 10 | Dyadic Mean-Square and $L^1$ Bounds for Logarithmic Divisor Sums |
| `MajorArcs` | 1 | Pretentious Major-Arc Gauss Sum Expansion |
| `MaynardTaoCore/EntropyDecrement` | 37 | Tao's Logarithmic Entropy-Decrement Reduction for Two-Point Correlations |
| `MaynardTaoCore/MatomakiRadziwill` | 33 | Matomäki–Radziwiłł Short-Interval Averages and Parseval $L^2$ Reduction |
| `MaynardTaoCore/MatomakiRadziwillBilinear` | 13 | Matomäki–Radziwiłł Ramaré–Turán–Kubilius Bilinear Decomposition and Value Splitting |
| `MaynardTaoCore/MaynardVariationalSieve` | 34 | Maynard Continuous Simplex Variational Bounds |
| `MaynardTaoCore/MultidimSelbergSieve` | 40 | Discrete Multidimensional Selberg Sieve on Well-Distributed Subsets |
| `MaynardTaoCore/PretentiousRepulsion` | 10 | Pretentious Repulsion, Vertical $L$-Function Bounds, and Uniqueness |
| `MaynardTaoCore/PretentiousTriangle` | 39 | Weighted Pretentious Pseudometric and Euler-Product Bounds |
| `MinorArcs` | 3 | Pretentious Minor-Arc Bounds and Totient Estimates |
| `MultiplicativeLipschitz` | 7 | Multiplicative Lipschitz Decay (Granville–Soundararajan) |
| `PolyaFourier` | 2 | Pólya Fourier Expansion and Major/Minor Arc Dichotomy |
| `PolyaVinogradov` | 2 | Pretentious Pólya–Vinogradov Reduction |
| `PrimePhaseAveraging` | 2 | Periodic Prime-Phase Averaging, Cosine Repulsion, and Sine Prime-Sum Bounds |
| `ShiftedAveraging` | 1 | Shifted Montgomery–Brun–Titchmarsh Prime Averaging |
| `ShiftedBound` | 5 | Shifted Bounds for Multiplicative Lipschitz Decay |
| `ShiftedMeanValue` | 1 | Shifted Mellin–Plancherel Dyadic Mean-Value Bound |
| `TwoPointCorrelation` | 8 | Tao's Logarithmically Averaged Two-Point Correlation Theorem and Elliott–Klurman–Tao |
| `ZetaBound` | 5 | Sublogarithmic Vertical Bounds and Euler-Product Bridges for Zeta and Dirichlet L-Functions |

### Granville–Soundararajan Pretentious Distance and Multiplicative Twists

`PaperLib.NumberTheory.Pretentious.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/Basic.lean) · 77 public theorems · 9 definitions · 916 lines

Foundational infrastructure for pretentious analytic number theory on `ArithmeticFunction ℂ`:

- Archimedean twists `Pretentious.archTwist` ($n \mapsto n^{it}$) and Dirichlet twists `Pretentious.dirichletTwist` ($n \mapsto \chi(n) n^{it}$) as completely multiplicative arithmetic functions, with norm identities and coprime level-change agreement.
- The finite prime range `Pretentious.primesInRange`, pretentious distances `Pretentious.distanceSqOn`, `Pretentious.distanceOn`, `Pretentious.distanceSq`, `Pretentious.distance`, and the pretentiousness predicate `Pretentious.IsPretentious`, with symmetry, monotonicity, range splitting, boundedness characterizations, and uniform tail decay.
- Pointwise and finite-range Granville–Soundararajan triangle and multiplicative inequalities, level-change bounds for Dirichlet twists, norm divergence for pretentious functions, and the logarithmic two-point correlation sum `Pretentious.logCorrelationSum` on `ArithmeticFunction ℂ`.

**Main declarations**

- `Pretentious.archTwist`, `Pretentious.isCompletelyMultiplicative_archTwist`, `Pretentious.dirichletTwist`, `Pretentious.isCompletelyMultiplicative_dirichletTwist`, `Pretentious.dirichletTwist_changeLevel_eq_of_coprime`, `Pretentious.dirichletTwist_primitiveCharacter_eq_of_coprime`.
- `Pretentious.primesInRange`, `Pretentious.distanceSqOn`, `Pretentious.distanceOn`, `Pretentious.distanceSq`, `Pretentious.distance`, `Pretentious.IsPretentious`, `Pretentious.distanceSqOn_split`, `Pretentious.isPretentious_iff_bddAbove_distanceSq`, `Pretentious.isPretentious_iff_bddAbove_distance`, `Pretentious.tendsto_distanceOn_zero_of_isPretentious`.
- `Pretentious.sqrt_one_sub_re_mul_conj_le`, `Pretentious.distanceOn_triangle`, `Pretentious.distance_triangle`, `Pretentious.isPretentious_trans`, `Pretentious.sqrt_one_sub_re_mul_le`, `Pretentious.distanceOn_mul_le`, `Pretentious.distanceOn_one_mul_le`, `Pretentious.distanceOn_one_pow_le`, `Pretentious.distance_one_pow_le`.
- `Pretentious.distanceSqOn_dirichletTwist_changeLevel_sub_le`, `Pretentious.distanceSqOn_dirichletTwist_primitiveCharacter_le`, `Pretentious.isPretentious_dirichletTwist_primitiveCharacter_iff`, `Pretentious.not_summable_norm_of_isPretentious`, `Pretentious.exists_sum_Icc_norm_ge_of_isPretentious`.
- `Pretentious.logCorrelationSum`, `Pretentious.logCorrelationSum_def`, `Pretentious.logCorrelationSum_of_lt_one`, `Pretentious.norm_logCorrelationSum_le`, `Pretentious.isPretentious_one_one`, `Pretentious.not_isPretentious_one_neg_one`.

**Literature-linked results**

- *theorem, exact match* — Pretentious triangle inequality, conjugate/twist symmetries, Mertens prime-reciprocal asymptotic formulas, and basic distance bounds for 1-bounded multiplicative functions. (77 declarations; Granville & Soundararajan 2006; Granville & Soundararajan 2003; Koukoulopoulos 2013)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*; [Koukoulopoulos 2013](https://doi.org/10.1112/s0010437x12000802), *Pretentious multiplicative functions and the prime number theorem for arithmetic progressions*


### Hall–Tenenbaum Bounded-Variation Periodic Prime-Phase Averaging

`PaperLib.NumberTheory.Pretentious.BoundedVariationAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/BoundedVariationAveraging.lean) · 11 public theorems · 0 definitions · 1,474 lines

Unconditional periodic prime-phase averaging estimates under standard Lean axioms for functions of bounded variation, derived from the classical Prime Number Theorem (`Chebyshev.exists_abs_theta_sub_self_le_exp_sqrt_log`), Jordan decomposition into monotone functions, and Fubini layer-cake integration:

1. `Pretentious.exists_abs_sum_primesInRange_log_div_sub_log_unif_le`: uniform Chebyshev–Mertens logarithmic prime-sum bound $$\Bigl|\sum_{A &lt; p \le B} \frac{\log p}{p} - \log \frac{B}{A}\Bigr| \le C_1 \exp(-c_1 \sqrt{\log A})$$ for all $2 \le A \le B$, removing the $\log(B / A)$ growth factor via telescoping.
2. `Pretentious.exists_abs_sum_primesInRange_bv_log_div_sub_integral_le` and `Pretentious.exists_abs_sum_primesInRange_bv_log_div_sub_integral_sup_le`: Jordan-Fubini prime-sum approximation for any function $g$ of bounded variation on $[a, b]$ with $2 \le e^a \le e^b$.
3. `Pretentious.exists_abs_sum_primesInRange_periodic_bv_zero_mean_div_le`, `Pretentious.exists_abs_sum_primesInRange_periodic_bv_div_sub_le'`, and `Pretentious.exists_abs_sum_primesInRange_periodic_bv_div_sub_le`: Hall–Tenenbaum periodic bounded-variation prime-sum averaging over $w < p \le z$ without any upper cutoff in $z$.
4. `Pretentious.eVariationOn_indicator_of_ordConnected_le_two`, `Pretentious.eVariationOn_indicator_of_ordConnected_le`, `Pretentious.boundedVariationOn_indicator_of_ordConnected`, `Pretentious.eVariationOn_mul_indicator_of_ordConnected_le`, and `Pretentious.boundedVariationOn_mul_indicator_of_ordConnected`: total variation bounds for indicators of order-connected sets and their products with $1$-Lipschitz $1$-bounded maps.

**Main declarations**

- `Pretentious.exists_abs_sum_primesInRange_log_div_sub_log_unif_le`
- `Pretentious.exists_abs_sum_primesInRange_bv_log_div_sub_integral_le`
- `Pretentious.exists_abs_sum_primesInRange_bv_log_div_sub_integral_sup_le`
- `Pretentious.exists_abs_sum_primesInRange_periodic_bv_zero_mean_div_le`
- `Pretentious.exists_abs_sum_primesInRange_periodic_bv_div_sub_le'`
- `Pretentious.exists_abs_sum_primesInRange_periodic_bv_div_sub_le`
- `Pretentious.eVariationOn_indicator_of_ordConnected_le_two`
- `Pretentious.eVariationOn_indicator_of_ordConnected_le`
- `Pretentious.boundedVariationOn_indicator_of_ordConnected`
- `Pretentious.eVariationOn_mul_indicator_of_ordConnected_le`
- `Pretentious.boundedVariationOn_mul_indicator_of_ordConnected`

**Literature-linked results**

- *theorem, close match* — Unconditional periodic prime-phase averaging bounds for functions of bounded variation derived from Chebyshev/PNT error bounds via Abel summation. (11 declarations; Hall & Tenenbaum 1988; Koukoulopoulos 2019; Granville & Soundararajan 2003)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*


### Pretentious Character Distance Sums and Maximal Incomplete Character Sums

`PaperLib.NumberTheory.Pretentious.CharacterDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/CharacterDistance.lean) · 21 public theorems · 1 definitions · 621 lines

Layer 3 pretentious character-sum and distance infrastructure:

- Elementary square-root lower bounds for Euler's totient function (`Nat.le_two_mul_totient_sq`, `Nat.sqrt_le_sqrt_two_mul_totient`, `Nat.exists_sqrt_le_mul_totient`).
- Maximal incomplete character sum `DirichletCharacter.maxCharSum`, Pólya–Vinogradov bound, conjugation identity `DirichletCharacter.inv_apply_eq_conj`, and primitive witnesses (`DirichletCharacter.exists_isPrimitive_mod_three_maxCharSum_eq_one`).
- Pretentious distance sum-of-squares inequalities (`Pretentious.distanceOn_prod_le_sum`, `Pretentious.one_div_card_mul_distanceSqOn_prod_le_sum`, `Pretentious.one_div_card_mul_distanceSq_one_prod_le_sum`, `Pretentious.one_div_card_mul_distanceSq_dirichletTwist_prod_le_sum`).
- Unconditional Siegel–Walfisz pretentious distance lower bounds (`Pretentious.exists_mul_log_log_le_distanceSq_dirichletTwist`, `Pretentious.exists_nat_mul_log_log_le_distanceSq_dirichletTwist`).

**Main declarations**

- `Nat.le_two_mul_totient_sq`, `Nat.sqrt_le_sqrt_two_mul_totient`, `Nat.exists_sqrt_le_mul_totient`.
- `DirichletCharacter.maxCharSum`, `DirichletCharacter.inv_apply_eq_conj`, `DirichletCharacter.maxCharSum_inv`, `DirichletCharacter.IsPrimitive.maxCharSum_le_polyaVinogradov`, `DirichletCharacter.exists_isPrimitive_mod_three_maxCharSum_eq_one`.
- `Pretentious.distanceOn_prod_le_sum`, `Pretentious.one_div_card_mul_distanceSqOn_prod_le_sum`, `Pretentious.one_div_card_mul_distanceSq_one_prod_le_sum`, `Pretentious.one_div_card_mul_distanceSq_dirichletTwist_prod_le_sum`.
- `Pretentious.exists_mul_log_log_le_distanceSq_dirichletTwist`, `Pretentious.exists_nat_mul_log_log_le_distanceSq_dirichletTwist`.

**Literature-linked results**

- *theorem, close match* — Elementary totient bounds and pretentious character-distance estimates controlling maximal incomplete Dirichlet character sums. (21 declarations; Granville & Soundararajan 2006; Granville & Soundararajan 2008; Montgomery & Vaughan 2006)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Granville & Soundararajan 2008](https://doi.org/10.1090/crmp/046/15), *Pretentious multiplicative functions and an inequality for the zeta-function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Pretentious Concentration Inequality in Arithmetic Progressions

`PaperLib.NumberTheory.Pretentious.Concentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/Concentration.lean) · 9 public theorems · 1 definitions · 953 lines

This module proves an unconditional concentration inequality for `1`-bounded multiplicative functions along coprime arithmetic progressions $Q n + a$ ($1 \le n \le x$), following Klurman–Mangerel–Pohoata–Teräväinen (2021, Lemma 2.5): $$ \frac{1}{x} \sum_{1 \le n \le x} \bigl|f(Q n + a) - \chi(a)(Q n)^{it} \exp(F(f, \chi, t; N, Q, x))\bigr| \le C \Bigl(\mathbb{D}(f, \chi(\cdot)(\cdot)^{it}; N, x) + \frac{1}{\sqrt{N}}\Bigr) $$ for all sufficiently large $x$, with an explicit universal constant $C = 24$ independent of $f$, $\chi$, $q$, $t$, $N$, $Q$, and $a$. The proof combines left-half-plane exponential contraction, `TauCeti.norm_prod_sub_prod_le_sum_norm_sub`, the progression Turán–Kubilius inequality (`Nat.sum_norm_progressionAdditiveSum_sub_le`), explicit Mertens prime-reciprocal bounds (`Nat.abs_sum_primesLE_one_div_sub_log_log_le`), and Chebyshev's upper bound (`Nat.primeCounting_floor_le_mul_div_log`).

**Main declarations**

- `Pretentious.progressionExpExponent`, `Pretentious.progressionExpExponent_def`, `Pretentious.progressionExpExponent_eq_zero_of_le`, `Pretentious.progressionExpExponent_eq_zero_lower`, `Pretentious.progressionExpExponent_re_nonpos`, `Pretentious.norm_exp_progressionExpExponent_le_one`.
- `Pretentious.norm_exp_sub_exp_le_of_re_nonpos`, `Pretentious.norm_sub_exp_sub_one_le`.
- `Pretentious.concentration_arithmeticProgression`, `Pretentious.exists_concentration_arithmeticProgression`.

**Literature-linked results**

- *theorem, close match* — Unconditional Turan-Kubilius pretentious concentration inequality for 1-bounded multiplicative functions along coprime arithmetic progressions. (9 declarations; Klurman 2017; Tao 2016; Granville & Soundararajan 2006)

**Sources**: [Elliott 1979](https://doi.org/10.1007/978-1-4612-9989-9), *Probabilistic Number Theory I*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Klurman 2017](https://doi.org/10.1112/s0010437x17007163), *Correlations of multiplicative functions and applications*; [Tao 2016](https://doi.org/10.1017/fmp.2016.6), *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*


### Pretentious Repulsion and Klurman's Convergence Theorem

`PaperLib.NumberTheory.Pretentious.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/Convergence.lean) · 9 public theorems · 0 definitions · 858 lines

Unconditional analytic convergence theory for Granville–Soundararajan pretentious distances against twisted Dirichlet characters $\chi(n) n^{it}$:

1. **Euler-product lower bounds & small-parameter upper bound**: `Pretentious.log_log_sub_log_norm_LFunction_le_distanceSq` and `Pretentious.log_log_sub_log_norm_riemannZeta_le_distanceSq` bound $\log\log x - \log \|L(\psi^{-1}, 1 + 1/\log x + it)\| - C_1$ by $\mathbb{D}^2(1, \psi n^{it}; x)$, while `Pretentious.exists_distanceSq_one_archTwist_le` gives $\mathbb{D}^2(1, n^{i\tau}; x) \le C_2 (\tau \log x)^2$.
2. **Archimedean and Dirichlet repulsion**: `Pretentious.exists_abs_le_div_log_of_distance_one_archTwist_le`, `Pretentious.exists_eq_one_and_abs_le_div_log_of_distance_dirichletTwist_le`, and `Pretentious.exists_eq_and_abs_sub_le_div_log_of_distance_dirichletTwist_le` force character equality and $|t_2 - t_1| \le C / \log x$ from bounded pretentious distance.
3. **Klurman's pretentious convergence theorem and sharpness**: `Pretentious.exists_primitive_isPretentious_of_bounded_distance_rpow`, `Pretentious.exists_primitive_isPretentious_of_bounded_distance`, and the sharpness counterexample `Pretentious.exists_bounded_seq_distance_zero_not_isPretentious` showing the divergence hypothesis $x_n \to \infty$ cannot be dropped.

**Main declarations**

- `Pretentious.log_log_sub_log_norm_LFunction_le_distanceSq`
- `Pretentious.log_log_sub_log_norm_riemannZeta_le_distanceSq`
- `Pretentious.exists_distanceSq_one_archTwist_le`
- `Pretentious.exists_abs_le_div_log_of_distance_one_archTwist_le`
- `Pretentious.exists_eq_one_and_abs_le_div_log_of_distance_dirichletTwist_le`
- `Pretentious.exists_eq_and_abs_sub_le_div_log_of_distance_dirichletTwist_le`
- `Pretentious.exists_primitive_isPretentious_of_bounded_distance_rpow`
- `Pretentious.exists_primitive_isPretentious_of_bounded_distance`
- `Pretentious.exists_bounded_seq_distance_zero_not_isPretentious`

**Literature-linked results**

- *theorem, exact match* — Logarithmic repulsion between distinct twisted Dirichlet characters, uniqueness of the pretentious target (chi, t), and Klurman's asymptotic convergence theorem. (9 declarations; Klurman 2017; Granville & Soundararajan 2006; Granville & Soundararajan 2003)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Klurman 2017](https://doi.org/10.1112/s0010437x17007163), *Correlations of multiplicative functions and applications*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*


### Two-Sided Euler-Product Bridges for Completely Multiplicative Functions

`PaperLib.NumberTheory.Pretentious.EulerProductBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/EulerProductBridge.lean) · 7 public theorems · 1 definitions · 854 lines

Unconditional two-sided Euler-product, convolution, and Mertens bridges for `1`-bounded completely multiplicative functions $f : \mathrm{ArithmeticFunction}\,\mathbb{C}$:

1. **Euler-product logarithm identity**: `Pretentious.LSeries_eulerProduct_exp_log_of_isCompletelyMultiplicative` proves $\exp(\sum_p -\log(1 - f(p) p^{-s})) = L(f, s)$ for $\mathrm{Re}(s) > 1$.
2. **Two-sided $L$-series bridge**: `Pretentious.exists_abs_sum_primes_re_sub_log_norm_LSeries_le` and `Pretentious.exists_norm_LSeries_bounds_of_isCompletelyMultiplicative` establish $c \exp(\sum_{p \le x} \mathrm{Re}(f(p) p^{-it})/p) \le \|L(f, 1 + 1/\log x + it)\| \le C \exp(\sum_{p \le x} \mathrm{Re}(f(p) p^{-it})/p)$ for $x \ge 3$ and $t \in \mathbb{R}$.
3. **Dirichlet convolution with $\zeta$, pole lower bound, and vertical shift stability**: `Pretentious.LSeries_zeta_mul_eq_riemannZeta_mul` proves $L(\zeta * f, s) = \zeta(s) L(f, s)$, `Pretentious.one_le_sub_one_mul_norm_riemannZeta` proves $1 \le (\sigma - 1)\|\zeta(\sigma)\|$ for $\sigma > 1$, and `Pretentious.exists_norm_LSeries_zeta_mul_shift_bounds` proves $\|L(\zeta * f, 1 + 1/\log x + it)\| \asymp \|L(\zeta * f, 1 + 1/\log x + i\xi)\|$ for $\|t - \xi\| \le 1/\log x$.
4. **Two-sided Mertens--distance bridge**: `Pretentious.exists_log_mul_exp_neg_distanceSq_bounds` proves $c \exp(\sum_{p \le x} \mathrm{Re}(f(p))/p) \le (\log x) \exp(-\mathbb{D}^2(f, 1; x)) \le C \exp(\sum_{p \le x} \mathrm{Re}(f(p))/p)$ uniformly for $x \ge 2$.

**Main declarations**

- `Pretentious.LSeries_eulerProduct_exp_log_of_isCompletelyMultiplicative`
- `Pretentious.exists_abs_sum_primes_re_sub_log_norm_LSeries_le`
- `Pretentious.exists_norm_LSeries_bounds_of_isCompletelyMultiplicative`
- `Pretentious.LSeries_zeta_mul_eq_riemannZeta_mul`
- `Pretentious.one_le_sub_one_mul_norm_riemannZeta`
- `Pretentious.exists_norm_LSeries_zeta_mul_shift_bounds`
- `Pretentious.exists_log_mul_exp_neg_distanceSq_bounds`

**Literature-linked results**

- *theorem, close match* — Two-sided quantitative bridges between |F(1 + 1/log x + it)| of a 1-bounded completely multiplicative function and exp(-D^2(f, n^{it}; x)) * log x. (7 declarations; Koukoulopoulos 2019; Granville & Soundararajan 2008; Halász 1968)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Granville & Soundararajan 2008](https://doi.org/10.1090/crmp/046/15), *Pretentious multiplicative functions and an inequality for the zeta-function*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*


### Quantitative Archimedean Repulsion and $L$-Series Bounds

`PaperLib.NumberTheory.Pretentious.Halasz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/Halasz.lean) · 14 public theorems · 0 definitions · 1,246 lines

Foundational quantitative machinery for pretentious mean-value theory:

1. **Continuity, attainment, and quantitative Archimedean repulsion**: continuity and compact-interval attainment of $t \mapsto \mathbb{D}^2(f, n^{it}; x)$, the asymptotic $\mathbb{D}^2(1, n^{it}; x) = \log(1 + |t|\log x) + O_T(1)$ for $|t| \le T$, the implied repulsion bound $|t| \le C e^R / \log x$, and the large-$t$ lower bound $\mathbb{D}^2(1, n^{it}; x) \ge \frac{1}{4}\log\log x$ for $100 \le |t| \le \exp((\log x)^{3/4})$.
2. **Euler products, Mellin–Plancherel, and Montgomery–Vaughan tails**: Euler-product upper bounds for $L$-series of $1$-bounded multiplicative functions, Mellin–Plancherel $L^2$ identities, and dyadic weighted Montgomery–Vaughan tail bounds.

**Main declarations**

- `Pretentious.continuous_distanceSq_archTwist`
- `Pretentious.exists_isMinOn_distanceSq_archTwist`
- `Pretentious.sInf_distanceSq_archTwist_eq_of_isMinOn`
- `Pretentious.exists_abs_distanceSq_one_archTwist_sub_log_le`
- `Pretentious.exists_abs_le_exp_div_log_of_distanceSq_one_archTwist_le`
- `Pretentious.exists_quarter_log_log_le_distanceSq_one_archTwist`
- `Pretentious.exists_quarter_log_log_le_distanceSq_one_archTwist_of_le_log_rpow`
- `Pretentious.sum_primes_Ioc_log_div_le`
- `Pretentious.sum_primes_gt_one_div_rpow_le`
- `Pretentious.exists_norm_LSeries_le_log_mul_exp_neg_distanceSq`
- `Pretentious.integral_norm_fourier_div_two_pi_sq`
- `Pretentious.integral_norm_LSeries_div_sq_eq`
- `Pretentious.exists_integral_norm_LSeries_div_sq_tail_le`

**Literature-linked results**

- *theorem, close match* — Compact-interval attainment of minimum pretentious distance, quantitative archimedean repulsion |zeta(sigma + it)| bounds, and Dirichlet-series comparisons. (14 declarations; Halász 1968; Montgomery & Vaughan 2006; Granville & Soundararajan 2003)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*


### Montgomery Prime-Averaging Lemma

`PaperLib.NumberTheory.Pretentious.HalaszAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/HalaszAveraging.lean) · 1 public theorems · 0 definitions · 1,075 lines

Provides Montgomery's Brun–Titchmarsh prime-averaging inequality (`Pretentious.exists_norm_sum_Icc_le_integral_div_sq`) for Halász–Montgomery–Tenenbaum mean-value theory: reduces $\|\sum_{1 \le n \le x} f(n)\| / x$ to a weighted average of $\|\sum_{1 \le n \le u} f(n)\| / u^2$ over $u \in (1, x]$ for $1$-bounded completely multiplicative functions $f : \mathrm{ArithmeticFunction}\,\mathbb{C}$.

**Main declarations**

- `Pretentious.exists_norm_sum_Icc_le_integral_div_sq`

**Literature-linked results**

- *theorem, exact match* — Montgomery's prime-averaging inequality bounding |sum_{n &lt;= x} f(n)| via logarithmic weighting and prime-bilinear integral averages. (1 declaration; Halász 1968; Montgomery & Vaughan 2006)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Halász-Type Bounds for Dirichlet L-Functions and Twisted Harmonic Sums

`PaperLib.NumberTheory.Pretentious.HalaszBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/HalaszBound.lean) · 4 public theorems · 0 definitions · 1,240 lines

Layer 3 analytic estimates used in the Granville–Soundararajan / Granville–Mangerel pretentious Pólya–Vinogradov reduction:

- `Pretentious.norm_LFunction_le_log_level_add_log_norm`: for a nonprincipal character $\psi \pmod Q$ and $1 < \Re(s) \le 2$, $\|L(\psi, s)\| \le \log Q + \log(1 + \|s\|) + 10$.
- `Pretentious.norm_sum_Icc_div_le_of_LFunction_bound`: Riesz-mean Perron bound relating $\bigl\|\sum_{1 \le n \le N'} \frac{\psi(n)}{n}\bigr\|$ to $\sup_{|t| \le T_0} \|L(\psi, 1 + 1/\log N' + it)\|$.
- `Pretentious.card_halasz_exceptional_le` and `Pretentious.norm_LFunction_le_of_not_halasz_exceptional`: Halász exceptional-set cardinality bound ($|S| \le 800$) via Cauchy–Schwarz and L-function repulsion off $S$.

**Main declarations**

- `Pretentious.norm_LFunction_le_log_level_add_log_norm`
- `Pretentious.norm_sum_Icc_div_le_of_LFunction_bound`
- `Pretentious.card_halasz_exceptional_le`
- `Pretentious.norm_LFunction_le_of_not_halasz_exceptional`

**Literature-linked results**

- *theorem, close match* — Halasz-type L-function and twisted harmonic sum bounds supporting pretentious Polya-Vinogradov reductions. (4 declarations; Granville & Soundararajan 2006; Halász 1968; Montgomery & Vaughan 2006)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Fejér-Average Distance Monotonicity

`PaperLib.NumberTheory.Pretentious.HalaszFejer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/HalaszFejer.lean) · 1 public theorems · 0 definitions · 631 lines

Proves Tenenbaum's Fejér-average distance monotonicity lemma (`[Ten, Lem. III.4.11]`): for any $f : \mathbb{N} \to \mathbb{C}$ with $\|f(p)\| \le 1$ on primes, $x \ge 3$, $2 \le V \le \log x$, $T \ge 1$, $|t| \le T / 2$, and uniform lower bound $M \le \mathbb{D}^2(f, n^{is}; x)$ on $[-T, T]$, $$\mathbb{D}^2(f, n^{it}; e^V) \ge M - \log\!\left(\frac{\log x}{V}\right) - C$$ for an absolute constant $C > 0$.

**Main declarations**

- `Pretentious.exists_distanceSq_exp_ge_sub_log_div`

**Literature-linked results**

- *theorem, exact match* — Tenenbaum's Fejer-average pretentious-distance monotonicity lemma across shifted vertical frequencies. (1 declaration; Tenenbaum 2015; Halász 1968)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*


### Logarithmic Halász Inequality and Pretentious Scale Monotonicity

`PaperLib.NumberTheory.Pretentious.HalaszLogarithmic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/HalaszLogarithmic.lean) · 5 public theorems · 0 definitions · 692 lines

Proves the logarithmic Halász inequality (`[GSPret, Lem. 4.3]`) for $1$-bounded completely multiplicative functions $f : \mathrm{ArithmeticFunction}\,\mathbb{C}$ by partial summation of the Halász–Montgomery–Tenenbaum inequality (`PaperLib.NumberTheory.Pretentious.HalaszTheorem`), together with Granville–Soundararajan scale monotonicity for $(\log x)\exp(-\tfrac{1}{2}\mathbb{D}^2(f, g; x))$:

1. `Pretentious.exists_norm_sum_Icc_div_le_exp_neg_distanceSq_of_isMinOn` (and existential / `sInf` variants): for $x \ge 3$ and $T \ge 1$, setting $M = \min_{|t| \le T} \mathbb{D}^2(f, n^{it}; x)$, $$\left\|\sum_{1 \le n \le x} \frac{f(n)}{n}\right\| \le B (\log x) \left(e^{-M/2} + \frac{1}{T} + \frac{(\log\log x)^2}{\log x}\right).$$
2. `Pretentious.monotone_two_mul_mertensSecondSum_sub_distanceSq` and `Pretentious.exists_log_mul_exp_neg_half_distanceSq_mono`: monotonicity of $2 M_2(x) - \mathbb{D}^2(f, g; x)$ and the scale-comparison bound $(\log x)\exp(-\tfrac{1}{2}\mathbb{D}^2(f, g; x)) \le C(\log y)\exp(-\tfrac{1}{2}\mathbb{D}^2(f, g; y))$ for $2 \le x \le y$.

**Main declarations**

- `Pretentious.exists_norm_sum_Icc_div_le_exp_neg_distanceSq_of_isMinOn`
- `Pretentious.exists_norm_sum_Icc_div_le_exp_neg_distanceSq`
- `Pretentious.exists_norm_sum_Icc_div_le_exp_neg_distanceSq_sInf`
- `Pretentious.monotone_two_mul_mertensSecondSum_sub_distanceSq`
- `Pretentious.exists_log_mul_exp_neg_half_distanceSq_mono`

**Literature-linked results**

- *theorem, close match* — Logarithmic Halasz inequality and scale-monotonicity estimates for 1-bounded completely multiplicative functions. (5 declarations; Granville & Soundararajan 2003; Granville & Soundararajan 2008; Halász 1968)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*; [Granville & Soundararajan 2008](https://doi.org/10.1090/crmp/046/15), *Pretentious multiplicative functions and an inequality for the zeta-function*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*


### Dyadic Plancherel and Montgomery–Vaughan Mean-Value Bounds

`PaperLib.NumberTheory.Pretentious.HalaszMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/HalaszMeanValue.lean) · 4 public theorems · 0 definitions · 1,173 lines

Proves the Mellin–Plancherel $L^2$ identity, Montgomery–Vaughan tail bound, and dyadic mean-value estimate for $1$-bounded completely multiplicative functions $f : \mathrm{ArithmeticFunction}\,\mathbb{C}$, forming the $L^2$ core for `PaperLib.NumberTheory.Pretentious.HalaszTheorem` (`[Ten, Cor. III.4.12]`) and `PaperLib.NumberTheory.Pretentious.HalaszLogarithmic` (`[GSPret, Lem. 4.3]`):

1. `Pretentious.mellin_plancherel_of_sum_le`: generalized Plancherel identity for Dirichlet series.
2. `Pretentious.setIntegral_abs_gt_norm_LSeries_logMul_div_sq_le`: tail bound via Montgomery–Vaughan.
3. `Pretentious.LSeries_logMul_eq_mul_vonMangoldt`: logarithmic-derivative factorization $L(f \cdot \log, s) = L(f, s) L(f \cdot \Lambda, s)$.
4. `Pretentious.integral_norm_sum_logMul_div_sq_le`: dyadic $L^1$ mean-value bound for $\sum_{n \le u} f(n) \log n$.

**Main declarations**

- `Pretentious.mellin_plancherel_of_sum_le`
- `Pretentious.setIntegral_abs_gt_norm_LSeries_logMul_div_sq_le`
- `Pretentious.LSeries_logMul_eq_mul_vonMangoldt`
- `Pretentious.integral_norm_sum_logMul_div_sq_le`

**Literature-linked results**

- *theorem, close match* — Mellin-Plancherel L^2 identity, high-frequency tail bounds, and dyadic L^2 mean-value estimates for Dirichlet series of 1-bounded multiplicative functions. (4 declarations; Montgomery & Vaughan 1974; Halász 1968; Montgomery & Vaughan 2006)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Halász–Montgomery–Tenenbaum Mean-Value Inequality

`PaperLib.NumberTheory.Pretentious.HalaszTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/HalaszTheorem.lean) · 3 public theorems · 0 definitions · 1,216 lines

Proves the quantitative Halász–Montgomery–Tenenbaum inequality (`[Ten, Cor. III.4.12]`) for $1$-bounded completely multiplicative functions $f : \mathrm{ArithmeticFunction}\,\mathbb{C}$, combining Montgomery's Brun–Titchmarsh averaging inequality (`PaperLib.NumberTheory.Pretentious.HalaszAveraging`), Fejér-average distance monotonicity (`PaperLib.NumberTheory.Pretentious.HalaszFejer`), and the dyadic Plancherel–Montgomery–Vaughan mean-value bound (`PaperLib.NumberTheory.Pretentious.HalaszMeanValue`): $$\frac{\left\|\sum_{1 \le n \le x} f(n)\right\|}{x} \le C \left((1 + M) e^{-M} + \frac{1}{T} + \frac{\log\log x}{\log x}\right),$$ where $M = \min_{|t| \le T} \mathbb{D}^2(f, n^{it}; x)$.

**Main declarations**

- `Pretentious.exists_halasz_montgomery_tenenbaum_of_isMinOn`
- `Pretentious.exists_halasz_montgomery_tenenbaum`
- `Pretentious.exists_halasz_montgomery_tenenbaum_sInf`

**Literature-linked results**

- *theorem, exact match* — Quantitative Halasz-Montgomery-Tenenbaum upper bound (M + 1) e^{-M} + (log x)^{-1 + o(1)} for partial sums of 1-bounded multiplicative functions. (3 declarations; Halász 1968; Tenenbaum 2015; Granville & Soundararajan 2003)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*


### Hall–Tenenbaum Upper Bounds, Twisted Average Comparisons, and Multiplicative Lipschitz Estimates

`PaperLib.NumberTheory.Pretentious.Lipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/Lipschitz.lean) · 4 public theorems · 0 definitions · 1,462 lines

Quantitative mean-value comparison theory for pretentious multiplicative functions on `ArithmeticFunction ℝ` and `ArithmeticFunction ℂ`:

1. **Hall–Tenenbaum nonnegative multiplicative upper bound** (`[Ten, Thm. III.3.5]`): `Pretentious.sum_Icc_le_of_isMultiplicative_nonneg` and `Pretentious.exists_sum_Icc_le_of_isMultiplicative_nonneg` bound $\sum_{1 \le n \le x} h(n)$ by $C (x / \log x) \exp(\sum_{p \le x} h(p)/p)$ for nonnegative multiplicative $h$ bounded on prime powers.
2. **Twisted average comparison** (`[GSDecay, Lem. 7.1]`): `Pretentious.exists_norm_mean_sub_archTwist_mean_le` compares the mean value of a $1$-bounded completely multiplicative function $f$ against its Archimedean-twisted average $\frac{x^{it}}{1 + it} \frac{1}{x} \sum_{n \le x} f(n) n^{-it}$ uniformly for all $t \in \mathbb{R}$ and $x \ge 3$ via Dirichlet convolution $g = 1 * h$ and Euler–Maclaurin summation.

**Main declarations**

- `Pretentious.distanceSq_archTwist_zero`
- `Pretentious.sum_Icc_le_of_isMultiplicative_nonneg`
- `Pretentious.exists_sum_Icc_le_of_isMultiplicative_nonneg`
- `Pretentious.exists_norm_mean_sub_archTwist_mean_le`

**Literature-linked results**

- *theorem, close match* — Hall-Tenenbaum upper bounds for nonnegative multiplicative functions, twisted average comparisons, and preliminary multiplicative Lipschitz estimates. (4 declarations; Hall & Tenenbaum 1988; Granville & Soundararajan 2003)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*


### Sharp Logarithmic Mean-Value Bound for Multiplicative Functions

`PaperLib.NumberTheory.Pretentious.LogarithmicBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/LogarithmicBound.lean) · 3 public theorems · 1 definitions · 1,476 lines

Proves the sharp Granville–Soundararajan logarithmic mean-value bound for $1$-bounded multiplicative arithmetic functions $f : \mathrm{ArithmeticFunction}\,\mathbb{C}$, with exponent $-1/2$ on the pretentious distance squared $\mathbb{D}^2(f, 1; x)$, under standard Lean axioms: $$\frac{1}{\log x} \left\|\sum_{1 \le n \le x} \frac{f(n)}{n}\right\| \le C \exp\!\left(-\frac{1}{2} \mathbb{D}^2(f, 1; x)\right) \qquad (x \ge 2),$$ together with the vanishing logarithmic mean corollary when $\mathbb{D}^2(f, 1; x) \to \infty$ and a sharpness witness showing that constant $C = 1$ fails for $f = 1$ at every $x > 1$.

**Main declarations**

- `Pretentious.exists_norm_sum_Icc_div_le_log_mul_exp_neg_half_distanceSq`
- `Pretentious.tendsto_log_inv_mul_sum_Icc_div_zero`
- `Pretentious.lt_log_inv_mul_norm_sum_Icc_div_one`

**Literature-linked results**

- *theorem, close match* — Sharp Granville-Soundararajan logarithmic mean-value upper bound for 1-bounded multiplicative functions in terms of pretentious distance to n^{it}. (3 declarations; Granville & Soundararajan 2003; Granville & Soundararajan 2008; Koukoulopoulos 2013)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*; [Granville & Soundararajan 2008](https://doi.org/10.1090/crmp/046/15), *Pretentious multiplicative functions and an inequality for the zeta-function*; [Koukoulopoulos 2013](https://doi.org/10.1112/s0010437x12000802), *Pretentious multiplicative functions and the prime number theorem for arithmetic progressions*


### Dyadic Mean-Square and $L^1$ Bounds for Logarithmic Divisor Sums

`PaperLib.NumberTheory.Pretentious.LogarithmicMeanSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/LogarithmicMeanSquare.lean) · 10 public theorems · 2 definitions · 1,333 lines

Develops the dyadic $L^2$ and $L^1$ estimates for logarithmically weighted divisor sums $$A_f(u) = \sum_{1 \le n \le u} \frac{f(n) \log n}{n}$$ of $1$-bounded completely multiplicative functions $f : \mathrm{ArithmeticFunction}\,\mathbb{C}$, proved under standard Lean axioms.

**Main declarations**

- `Pretentious.quadDefect`
- `Pretentious.quadDefect_def`
- `Pretentious.quadDefect_apply`
- `Pretentious.quadDefect_nonneg`
- `Pretentious.logDivSum`
- `Pretentious.logDivSum_def`
- `Pretentious.logDivSum_apply`
- `Pretentious.exists_one_le_log_mul_exp_neg_half_distanceSq`
- `Pretentious.norm_logDivSum_le`
- `Pretentious.integrableOn_norm_logDivSum_div`
- `Pretentious.exists_dyadic_L2_logDivSum_bound`
- `Pretentious.exists_dyadic_L1_logDivSum_bound`

**Literature-linked results**

- *theorem, close match* — Dyadic mean-square and L^1 upper bounds for logarithmically weighted sums of 1-bounded completely multiplicative functions. (10 declarations; Granville & Soundararajan 2003; Halász 1968; Montgomery & Vaughan 1974)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


### Pretentious Major-Arc Gauss Sum Expansion

`PaperLib.NumberTheory.Pretentious.MajorArcs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/MajorArcs.lean) · 1 public theorems · 1 definitions · 886 lines

Layer 3 major-arc reduction for incomplete harmonic character sums:

- Supermultiplicativity of Euler's totient (`Nat.totient_mul_totient_le_totient_mul`) and the multiplicative divisor bound `Pretentious.sum_divisors_moebius_div_totient_le`.
- Pointwise Fourier-to-Gauss-sum expansion at reduced rationals $a_0 / m$ (`DirichletCharacter.stdAddChar_sub_eq_sum_gaussSum`).
- Major-arc expansion (`DirichletCharacter.gauss_sum_majorArc_expansion`) decomposing $\sum_{1 \le h \le N} \frac{\chi^{-1}(h)}{h} \bigl(e(h a_0 / r_0) - \chi^{-1}(-1) e(-h a_0 / r_0)\bigr)$ into opposite-parity primitive characters $\xi \pmod r$ for $r \mid r_0$ with weights $4\sqrt{r} / \varphi(r)$ and truncated twist sums over $N' \in [N/r_0, N]$.

**Main declarations**

- `DirichletCharacter.gauss_sum_majorArc_expansion`

**Literature-linked results**

- *theorem, close match* — Major-arc reduction and Gauss-sum harmonic approximation for incomplete Dirichlet character sums. (1 declaration; Granville & Soundararajan 2006; Montgomery & Vaughan 2006)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Tao's Logarithmic Entropy-Decrement Reduction for Two-Point Correlations

`PaperLib.NumberTheory.Pretentious.MaynardTaoCore.EntropyDecrement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/MaynardTaoCore/EntropyDecrement.lean) · 37 public theorems · 7 definitions · 1,408 lines

Flags: 1 formalization caveat

Information-theoretic entropy-decrement engine and logarithmic prime-dilation reduction for two-point logarithmic correlations of completely multiplicative $1$-bounded arithmetic functions:

- Mutual information subadditivity via multi-information (`Pretentious.sum_toReal_mutualInfoRV_le_add_multiInfo`).
- Pinsker correlation decoupling for bounded complex test functions (`Pretentious.norm_integral_sub_prod_le_sqrt_mutualInfoRV`).
- Normalized entropy rate, one-step entropy decrement, and multi-scale pigeonhole (`Pretentious.entropyRate`, `Pretentious.entropyRate_mul_le_sub_mutualInfo`, `Pretentious.exists_scale_mutualInfoRV_le`).
- Logarithmic probability measure and sharp harmonic shift invariance (`Pretentious.logHarmonicSum`, `Pretentious.logProbMeasure`, `Pretentious.isProbabilityMeasure_logProbMeasure`, `Pretentious.integral_logProbMeasure`, `Pretentious.norm_integral_shift_sub_logProbMeasure_le_harmonic`, `Pretentious.norm_integral_shift_sub_logProbMeasure_le`).
- Two-function logarithmic correlations, exact prime-dilation identity, and Tao's bilinear correlation reduction (`Pretentious.logCorrelationSumTwo`, `Pretentious.norm_mul_logCorrelationSumTwo_sub_divisible_le`, `Pretentious.norm_logCorrelationSumTwo_sub_avg_prime_dilation_le`, `Pretentious.norm_logCorrelationSumTwo_le_avg_short_prime_sum`, `Pretentious.norm_logCorrelationSum_le_avg_bilinear`).

**Public declarations** (extracted from source; the module docstring lists none)

`sum_toReal_mutualInfoRV_le_add_multiInfo`, `norm_integral_sub_prod_le_sqrt_mutualInfoRV`, `entropyRate`, `entropyRate_def`, `entropyRate_nonneg`, `entropyRate_le_log_card`, `entropyRate_mul_le_sub_mutualInfo`, `exists_scale_mutualInfoRV_le`, `logHarmonicSum`, `logHarmonicSum_def`, `logHarmonicSum_eq_harmonic`, `logHarmonicSum_of_lt_one`, `logHarmonicSum_nonneg`, `one_le_logHarmonicSum`, `logHarmonicSum_pos`, `log_le_logHarmonicSum`, `logHarmonicSum_le_one_add_log`, `logProbMeasure`, `logProbMeasure_def`, `isProbabilityMeasure_logProbMeasure`, `integral_logProbMeasure`, `norm_integral_shift_sub_logProbMeasure_le_harmonic`, `norm_integral_shift_sub_logProbMeasure_le`, `logCorrelationSumTwo`, `logCorrelationSumTwo_def`, `logCorrelationSumTwo_self`, `logCorrelationSumTwo_of_lt_one`, `logCorrelationSumTwo_div_eq_integral`, `sum_Ioc_inv_le_log_add_one`, `norm_mul_logCorrelationSumTwo_sub_divisible_le`, `norm_mul_logCorrelationSumTwo_sub_divisible_le_log`, `jointBlock`, `jointBlock_def`, `jointBlock_apply`, `modResidue`, `modResidue_def`, `modResidue_val`, `norm_logCorrelationSumTwo_sub_avg_prime_dilation_le`, `norm_logCorrelationSumTwo_le_avg_short_prime_sum`, `norm_logCorrelationSum_le_avg_bilinear` …

**Literature-linked results**

- *theorem, exact match* — Tao's entropy-decrement scale selection and prime-dilation reduction from single-point logarithmic correlations to prime-averaged bilinear correlations. (37 declarations; Tao 2016; Klurman 2017)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Tao 2016](https://doi.org/10.1017/fmp.2016.6), *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*; [Klurman 2017](https://doi.org/10.1112/s0010437x17007163), *Correlations of multiplicative functions and applications*


### Matomäki–Radziwiłł Short-Interval Averages and Parseval $L^2$ Reduction

`PaperLib.NumberTheory.Pretentious.MaynardTaoCore.MatomakiRadziwill` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/MaynardTaoCore/MatomakiRadziwill.lean) · 33 public theorems · 7 definitions · 1,156 lines

Flags: 1 formalization caveat

This module develops the analytic short-interval variance and Parseval frequency-cutoff machinery underlying the Matomäki–Radziwiłł theorem on multiplicative functions in almost all short intervals (Annals of Mathematics 183, 2016):

- **Part A.1 — Short-interval averages, dyadic Dirichlet polynomials, and kernel**: `Pretentious.shortIntervalLogSum`, `Pretentious.shortIntervalAvg`, `Pretentious.dyadicDirichletPoly`, `Pretentious.shortIntervalVariance`, `Pretentious.shortIntervalKernel`, `Pretentious.shortIntervalKernelDiff`, trivial norm bounds, and the quantitative additive-to-logarithmic short-interval comparison `Pretentious.norm_shortIntervalAvg_sub_shortIntervalLogSum_le`.
- **Part A.2 — Kernel bounds and Plancherel variance reduction**: continuity and small-, uniform-, and high-frequency bounds for `Pretentious.shortIntervalKernelDiff`, and the Plancherel bound `Pretentious.shortIntervalVariance_le_integral_dyadicDirichletPoly`.
- **Part A.3 — Mean-value bound and frequency-cutoff Parseval bound**: `Pretentious.integral_dirichletPoly_Icc_norm_sq_le`, `Pretentious.integral_dyadicDirichletPoly_norm_sq_le`, `Pretentious.integral_dyadicDirichletPoly_norm_sq_le_of_bounded`, `Pretentious.shortIntervalVariance_le_cutoff`, and `Pretentious.exists_shortIntervalVariance_le_cutoff`.
- **Part A.4 — Almost-all short-interval Markov / Chebyshev bound**: `Pretentious.measureReal_shortInterval_exceptional_le` and concrete non-vacuity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`shortIntervalLogSum`, `shortIntervalAvg`, `dyadicDirichletPoly`, `shortIntervalVariance`, `shortIntervalKernel`, `shortIntervalKernelDiff`, `shortIntervalLogSum_def`, `shortIntervalAvg_def`, `dyadicDirichletPoly_def`, `shortIntervalVariance_def`, `shortIntervalKernel_def`, `shortIntervalKernelDiff_def`, `shortIntervalLogSum_zero_fun`, `shortIntervalAvg_zero_fun`, `dyadicDirichletPoly_zero_fun`, `shortIntervalVariance_zero_fun`, `shortIntervalKernel_zero`, `shortIntervalKernelDiff_zero`, `shortIntervalKernelDiff_eq_of_ne_zero`, `shortIntervalVariance_nonneg`, `norm_shortIntervalLogSum_le`, `norm_shortIntervalAvg_le`, `norm_shortIntervalAvg_sub_shortIntervalLogSum_le`, `continuous_shortIntervalKernel`, `continuous_shortIntervalKernelDiff`, `norm_shortIntervalKernel_le_one`, `norm_shortIntervalKernelDiff_le_mul_abs`, `norm_shortIntervalKernelDiff_le_two`, `norm_shortIntervalKernelDiff_le_div`, `shortIntervalVariance_le_integral_dyadicDirichletPoly`, `integral_dirichletPoly_Icc_norm_sq_le`, `integral_dyadicDirichletPoly_norm_sq_le`, `integral_dyadicDirichletPoly_norm_sq_le_of_bounded`, `shortIntervalVariance_le_cutoff`, `exists_shortIntervalVariance_le_cutoff`, `measureReal_shortInterval_exceptional_le`, `shortIntervalLogSum_one_one_log_two`, `shortIntervalVariance_one_pos_witness`, `measureReal_shortInterval_exceptional_zero_witness`

**Literature-linked results**

- *theorem, exact match* — Matomaki-Radziwill Parseval L^2 variance reduction relating short-interval averages across scales delta and Delta to Dirichlet-polynomial mean squares. (33 declarations; Matomäki & Radziwiłł 2016; Tao 2016)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Matomäki & Radziwiłł 2016](https://doi.org/10.4007/annals.2016.183.3.6), *Multiplicative functions in short intervals*; [Tao 2016](https://doi.org/10.1017/fmp.2016.6), *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*


### Matomäki–Radziwiłł Ramaré–Turán–Kubilius Bilinear Decomposition and Value Splitting

`PaperLib.NumberTheory.Pretentious.MaynardTaoCore.MatomakiRadziwillBilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/MaynardTaoCore/MatomakiRadziwillBilinear.lean) · 13 public theorems · 2 definitions · 758 lines

This module develops the combinatorial prime-factorization decomposition and small- and large-values mean-square bounds accompanying `PaperLib.NumberTheory.Pretentious.MaynardTaoCore.MatomakiRadziwill` in the Matomäki–Radziwiłł theorem on multiplicative functions in almost all short intervals (Annals of Mathematics 183, 2016):

- **Turán–Kubilius prime-factor-free exceptional-set bound**: `Pretentious.hasPrimeFactorInRange`, Meissel–Mertens prime-reciprocal bounds `Pretentious.sum_inv_primesInRange_eq_mertensSecondSum_sub` and `Pretentious.abs_sum_inv_primesInRange_sub_log_log_le`, the Turán–Kubilius sieve count `Pretentious.card_noPrimeFactorInRange_le`, and the $L^2$ Dirichlet-polynomial bound `Pretentious.integral_dyadicDirichletPoly_noPrimeFactor_le`.
- **Ramaré identity & dyadic bilinear prime-factorization decomposition**: `Pretentious.ramare_identity_completelyMultiplicative`, `Pretentious.dyadicDirichletPoly_ramare_eq`, and the repeated-prime decoupling bound `Pretentious.norm_ramare_decouple_error_le`.
- **Small-values bilinear mean-square bound & high-moment large-values bound**: `Pretentious.integral_bilinear_primePoly_smallValues_le`, `Pretentious.primeDirichletPoly`, and `Pretentious.measureReal_primeDirichletPoly_largeValues_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`hasPrimeFactorInRange`, `hasPrimeFactorInRange_def`, `hasPrimeFactorInRange_iff`, `sum_inv_primesInRange_eq_mertensSecondSum_sub`, `abs_sum_inv_primesInRange_sub_log_log_le`, `card_noPrimeFactorInRange_le`, `integral_dyadicDirichletPoly_noPrimeFactor_le`, `ramare_identity_completelyMultiplicative`, `dyadicDirichletPoly_ramare_eq`, `norm_ramare_decouple_error_le`, `integral_bilinear_primePoly_smallValues_le`, `primeDirichletPoly`, `primeDirichletPoly_def`, `primeDirichletPoly_empty`, `measureReal_primeDirichletPoly_largeValues_le`

**Literature-linked results**

- *theorem, exact match* — Matomaki-Radziwill bilinear decomposition and small/large Dirichlet-polynomial mean-square bounds. (16 declarations; Matomäki & Radziwiłł 2016; Montgomery & Vaughan 1974)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Matomäki & Radziwiłł 2016](https://doi.org/10.4007/annals.2016.183.3.6), *Multiplicative functions in short intervals*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


### Maynard Continuous Simplex Variational Bounds

`PaperLib.NumberTheory.Pretentious.MaynardTaoCore.MaynardVariationalSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/MaynardTaoCore/MaynardVariationalSieve.lean) · 34 public theorems · 5 definitions · 979 lines

Continuous variational theory for the Maynard--Tao multidimensional sieve method:

- **Continuous simplex functionals** (`maynardIntegralI`, `maynardIntegralJ`, `maynardRatio`) on the canonical coordinate simplex `TauCeti.coordinateSimplex (Fin k)` and its Lebesgue volume $(k!)^{-1}$.
- **Constant-weight evaluation** $M_{d+1}(1) = 2(d+1)/(d+2)$ and concrete $d = 1$ witness.
- **Maynard's product trial function** (`maynardTrialFactor`, `maynardTrialFn`), exact 1D moment integrals, product-integral reduction, and the quantitative Chebyshev variational lower bound (`maynardRatio_maynardTrialFn_ge`).
- **Logarithmic growth and unboundedness** (`exists_maynardRatio_ge_log_sub`, `exists_maynardRatio_gt`), together with an explicit barrier-beating witness at $d = 200$ (`maynardRatio_maynardTrialFn_two_hundred_gt_two`).

**Public declarations** (extracted from source; the module docstring lists none)

`volume_coordinateSimplex_fin`, `volume_real_coordinateSimplex_fin`, `maynardIntegralI`, `maynardIntegralI_def`, `maynardIntegralJ`, `maynardIntegralJ_def`, `maynardRatio`, `maynardRatio_def`, `maynardIntegralI_nonneg`, `maynardIntegralJ_nonneg`, `maynardRatio_nonneg`, `maynardIntegralI_zero`, `maynardIntegralJ_zero`, `maynardRatio_zero`, `maynardIntegralI_const_mul`, `maynardIntegralJ_const_mul`, `maynardRatio_const_mul`, `maynardIntegralI_const_one`, `maynardIntegralJ_const_one`, `maynardRatio_const_one`, `maynardRatio_const_one_one`, `maynardTrialFactor`, `maynardTrialFactor_def`, `maynardTrialFactor_nonneg`, `maynardTrialFactor_le_one`, `measurable_maynardTrialFactor`, `maynardTrialFn`, `maynardTrialFn_def`, `maynardTrialFn_nonneg`, `maynardTrialFn_le_one`, `measurable_maynardTrialFn`, `intervalIntegral_inv_one_add_mul`, `intervalIntegral_sq_inv_one_add_mul`, `intervalIntegral_mul_inv_one_add_mul_sq`, `intervalIntegral_sq_mul_inv_one_add_mul_sq_le`, `maynardRatio_maynardTrialFn_ge`, `exists_maynardRatio_ge_log_sub`, `exists_maynardRatio_gt`, `maynardRatio_maynardTrialFn_two_hundred_gt_two`

**Literature-linked results**

- *theorem, exact match* — Positivity, scaling invariance, and Maynard's asymptotic lower bound sup_F M_k(F) >= log k - O(1) as k -> infty certifying arbitrarily many primes in bounded intervals. (34 declarations; Maynard 2014; Koukoulopoulos 2013)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Koukoulopoulos 2013](https://doi.org/10.1112/s0010437x12000802), *Pretentious multiplicative functions and the prime number theorem for arithmetic progressions*


### Discrete Multidimensional Selberg Sieve on Well-Distributed Subsets

`PaperLib.NumberTheory.Pretentious.MaynardTaoCore.MultidimSelbergSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/MaynardTaoCore/MultidimSelbergSieve.lean) · 40 public theorems · 14 definitions · 1,473 lines

Discrete multidimensional Selberg sieve machinery for the Maynard--Tao method on well-distributed subsets of $\mathbb{N}$:

- **Multidimensional sieve weights and sums** (`maynardSieveWeight`, `maynardSieveS1`, `maynardSieveS2`) and the Maynard positivity criterion (`exists_mem_card_primes_ge_of_maynardSieve_gt`).
- **Congruence-sum expansions and prime-coordinate reduction** (`congruenceSum`, `primeCongruenceSum`, `maynardSieveS1_eq_sum_congruenceSum`, `maynardSieveS2_eq_sum_primeCongruenceSum`, `maynardSieveS2_eq_filter_eq_one`, `abs_maynardSieveS1_sub_le`, `abs_maynardSieveS2_sub_le`).
- **Exact multidimensional Selberg diagonalization** (`selbergShiftTotient`, `selbergQuadForm1_eq_diag`, `selbergQuadForm2_eq_diag`, positive semidefiniteness).
- **Pairwise-coprime odd squarefree divisor-lattice evaluations and Mertens amplification** (`selbergQuadForm1_divisors_pi`, `selbergQuadForm2_divisors_slice`, `exists_coprime_maynard_quadForm_ratio_gt`, `exists_mem_card_primes_ge_of_wellDistributed`, `exists_admissible_coprime_wellDistributed_primes`) together with concrete pairwise-coprime sharpness and exact CRT non-vacuity witnesses (`selbergQuadForm_ratio_coprime_three_five`, `congruenceSum_Icc_three_five_exact`, `maynardSieve_witness_zero_two`, `wellDistributed_primeCluster_witness_three_five`).

**Public declarations** (extracted from source; the module docstring lists none)

`maynardSieveWeight`, `maynardSieveWeight_def`, `maynardSieveWeight_nonneg`, `maynardSieveS1`, `maynardSieveS1_def`, `maynardSieveS1_nonneg`, `maynardSieveS2`, `maynardSieveS2_def`, `maynardSieveS2_nonneg`, `exists_mem_card_primes_ge_of_maynardSieve_gt`, `congruenceSum`, `congruenceSum_def`, `primeCongruenceSum`, `primeCongruenceSum_def`, `maynardSieveS1_eq_sum_congruenceSum`, `maynardSieveS2_eq_sum_primeCongruenceSum`, `maynardSieveS2_eq_filter_eq_one`, `abs_maynardSieveS1_sub_le`, `abs_maynardSieveS2_sub_le`, `selbergShiftTotient`, `selbergShiftTotient_def`, `selbergShiftTotient_one`, `selbergShiftTotient_prime`, `selbergShiftTotient_mul_of_coprime`, `sum_divisors_selbergShiftTotient`, `inv_lcm_eq_sum_totient`, `inv_totient_lcm_eq_sum_shiftTotient`, `selbergQuadForm1`, `selbergQuadForm1_def`, `maynardY1`, `maynardY1_def`, `maynardDiagQuadForm1`, `maynardDiagQuadForm1_def`, `selbergQuadForm1_eq_diag`, `selbergQuadForm1_nonneg`, `selbergQuadForm2`, `selbergQuadForm2_def`, `maynardY2`, `maynardY2_def`, `maynardDiagQuadForm2` …

**Literature-linked results**

- *theorem, exact match* — Mobius diagonalization of multidimensional Selberg quadratic forms on well-distributed sets with Bombieri-Vinogradov level of distribution. (40 declarations; Maynard 2014; Montgomery & Vaughan 2006)

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Pretentious Repulsion, Vertical $L$-Function Bounds, and Uniqueness

`PaperLib.NumberTheory.Pretentious.MaynardTaoCore.PretentiousRepulsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/MaynardTaoCore/PretentiousRepulsion.lean) · 10 public theorems · 0 definitions · 852 lines

Elementary vertical and real-axis upper bounds for `riemannZeta` and nonprincipal Dirichlet $L$-functions, combined with the Euler-log pretentious distance bridges from `PretentiousTriangle` to prove:

- **Elementary vertical and real-axis upper bounds**: `norm_riemannZeta_le_log_add_inv`, `norm_riemannZeta_two_add_I_le`, and `norm_LFunction_real_le_log_level`.
- **Archimedean pretentious repulsion**: `exists_archimedean_pretentious_repulsion`, `exists_archimedean_pretentious_repulsion_max`, and the real-valued unimodular lower bound `exists_real_unimodular_distanceSq_archTwist_ge`.
- **Character repulsion and uniqueness**: `exists_lifted_character_pretentious_repulsion`, `exists_distinct_character_pretentious_repulsion`, `eq_and_heq_of_isPretentious_dirichletTwist`, and `eq_of_isPretentious_dirichletTwist`.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_riemannZeta_le_log_add_inv`, `norm_riemannZeta_two_add_I_le`, `norm_LFunction_real_le_log_level`, `exists_archimedean_pretentious_repulsion`, `exists_archimedean_pretentious_repulsion_max`, `exists_real_unimodular_distanceSq_archTwist_ge`, `exists_lifted_character_pretentious_repulsion`, `exists_distinct_character_pretentious_repulsion`, `eq_and_heq_of_isPretentious_dirichletTwist`, `eq_of_isPretentious_dirichletTwist`

**Literature-linked results**

- *theorem, close match* — Elementary vertical and real-axis upper bounds for zeta and Dirichlet L-functions and repulsion inequalities prohibiting simultaneous closeness to two twisted characters. (10 declarations; Granville & Soundararajan 2006; Granville & Soundararajan 2008; Koukoulopoulos 2013)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Granville & Soundararajan 2008](https://doi.org/10.1090/crmp/046/15), *Pretentious multiplicative functions and an inequality for the zeta-function*; [Koukoulopoulos 2013](https://doi.org/10.1112/s0010437x12000802), *Pretentious multiplicative functions and the prime number theorem for arithmetic progressions*


### Weighted Pretentious Pseudometric and Euler-Product Bounds

`PaperLib.NumberTheory.Pretentious.MaynardTaoCore.PretentiousTriangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/MaynardTaoCore/PretentiousTriangle.lean) · 39 public theorems · 2 definitions · 937 lines

Self-contained pretentious analytic number theory built on `Pretentious.Basic`, `EulerProduct.MeisselMertens`, and `TauCeti` / `Mathlib` L-function foundations:

- **Part A — Weighted Halász–Granville–Soundararajan pseudometric**: arbitrary nonnegative weights `w` on finite sets `S : Finset ℕ`, exact recovery of `distanceSqOn`/`distanceOn`, weighted, reverse, quadratic, multiplicative, finite-product, and power inequalities, plus unimodular twisting and conjugation invariance.
- **Part B — Euler-product L-series bounds**: Halász–Granville–Soundararajan Euler-product upper bounds for `LSeries f` and character-twisted `LSeries (f * conj χ)`, and logarithmic Euler-product bridges for `χ.LFunction` and `riemannZeta`.
- **Sharpness witnesses**: concrete collinear equality and orthogonal strict inequality witnesses on $S = \{2, 3\}$.

**Public declarations** (extracted from source; the module docstring lists none)

`weightedDistanceSq`, `weightedDistanceSq_def`, `weightedDistance`, `weightedDistance_def`, `weightedDistanceSq_empty`, `weightedDistance_empty`, `weightedDistanceSq_symm`, `weightedDistance_symm`, `weightedDistanceSq_nonneg`, `weightedDistance_nonneg`, `sq_weightedDistance`, `weightedDistanceSq_self_of_norm_eq_one`, `weightedDistance_self_of_norm_eq_one`, `weightedDistanceSq_mono_set`, `weightedDistance_mono_set`, `weightedDistanceSq_mono_weight`, `weightedDistance_mono_weight`, `weightedDistanceSq_union_of_disjoint`, `weightedDistanceSq_inv_primesInRange`, `weightedDistance_inv_primesInRange`, `weightedDistance_triangle`, `abs_weightedDistance_sub_le`, `weightedDistanceSq_le_two_mul_add`, `weightedDistance_mul_le`, `weightedDistance_prod_le_sum`, `weightedDistance_one_pow_le`, `weightedDistanceSq_mul_right_of_norm_eq_one`, `weightedDistance_mul_right_of_norm_eq_one`, `weightedDistanceSq_mul_conj_one`, `weightedDistance_mul_conj_one`, `distanceSqOn_mul_archTwist`, `distanceOn_mul_archTwist`, `distanceSqOn_archTwist_eq_one_sub`, `distanceSqOn_dirichletTwist_mul_conj`, `distanceSqOn_mul_dirichletTwist_of_coprime`, `exists_norm_LSeries_le_log_mul_exp_neg_distanceSq_archTwist`, `exists_norm_LSeries_twisted_le_log_mul_exp_neg_distanceSq`, `exists_log_log_sub_log_norm_LFunction_le_distanceSq`, `exists_log_log_sub_log_norm_riemannZeta_le_distanceSq`, `weightedDistance_triangle_eq_collinear_two_three` …

**Literature-linked results**

- *theorem, close match* — Weighted pretentious triangle inequalities, Cauchy-Schwarz prime-sum bounds, and Meissel-Mertens / Euler-product comparison inequalities. (39 declarations; Granville & Soundararajan 2006; Granville & Soundararajan 2008; Koukoulopoulos 2013)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Koukoulopoulos 2013](https://doi.org/10.1112/s0010437x12000802), *Pretentious multiplicative functions and the prime number theorem for arithmetic progressions*; [Granville & Soundararajan 2008](https://doi.org/10.1090/crmp/046/15), *Pretentious multiplicative functions and an inequality for the zeta-function*


### Pretentious Minor-Arc Bounds and Totient Estimates

`PaperLib.NumberTheory.Pretentious.MinorArcs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/MinorArcs.lean) · 3 public theorems · 0 definitions · 1,173 lines

Montgomery–Vaughan minor-arc bounds for twisted Dirichlet character exponential sums and supporting elementary analytic estimates:

- Explicit Mertens-type upper bound on $d / \varphi(d)$ (`PaperLib.Nat.div_totient_le_log_log`).
- Discrete Abel partial summation on integer intervals (`PaperLib.Pretentious.abel_sum_Icc_eq`).
- Montgomery–Vaughan minor-arc harmonic exponential sum bound (`PaperLib.Pretentious.norm_sum_Icc_div_mul_stdExp_le_of_no_majorArc`).

**Main declarations**

- `PaperLib.Nat.div_totient_le_log_log`
- `PaperLib.Pretentious.abel_sum_Icc_eq`
- `PaperLib.Pretentious.norm_sum_Icc_div_mul_stdExp_le_of_no_majorArc`

**Literature-linked results**

- *theorem, close match* — Mertens totient ratio bound d / phi(d) &lt;= O(log log d) and Montgomery-Vaughan minor-arc exponential-sum bounds for Dirichlet characters. (3 declarations; Granville & Soundararajan 2006; Montgomery & Vaughan 1974; Koukoulopoulos 2019)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*


### Multiplicative Lipschitz Decay (Granville–Soundararajan)

`PaperLib.NumberTheory.Pretentious.MultiplicativeLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/MultiplicativeLipschitz.lean) · 7 public theorems · 1 definitions · 830 lines

Unconditional proof under standard Lean axioms of Granville–Soundararajan multiplicative Lipschitz decay (`[GSDecay, Thm. 1 & Thm. 4]`) with sharp exponent $1 - 2/\pi$ for $1$-bounded completely multiplicative functions $f : \mathrm{ArithmeticFunction}\,\mathbb{C}$:

1. **Shifted comparison (`[GSDecay, Thm. 1]`)**: `Pretentious.exists_norm_mean_sub_rpow_I_mul_mean_le_of_isMinOn` and `Pretentious.exists_norm_mean_sub_rpow_I_mul_mean_le` prove that for any $x \ge 3$, $\lambda \in (0, 1]$, and $x^{1-\lambda} \le y \le x$, if $t_1$ minimizes $t \mapsto \mathbb{D}^2(f, n^{it}; x)$ on $[-T, T]$ (with $(\log x)^2 \le T$ and $|t_1| \le 2 (\log x)^2$), then $$\left\|\frac{1}{x} \sum_{1 \le n \le x} f(n)
- \left(\frac{x}{y}\right)^{i t_1} \frac{1}{y} \sum_{1 \le n \le y} f(n)\right\| \le C \left(\lambda^{1 - 2/\pi} \log\frac{e}{\lambda} + \frac{(\log(\log x + 2))^2}{(\log x)^{1 - 2/\pi}}\right).$$
2. **Twisted and real-valued unshifted comparison (`[GSDecay, Thm. 4]`)**:
- `Pretentious.exists_norm_mean_sub_archTwist_div_le` gives the twisted shifted comparison for $\frac{1}{x}\sum_{n \le x} f(n) n^{-i t_0}$ and $\frac{1}{y}\sum_{n \le y} f(n) n^{-i t_0}$.
- `Pretentious.exists_norm_mean_sub_archTwist_div_le_of_distanceSq_le` drops the phase factor $(x/y)^{i s_1}$ under a pretentious-distance bound $\mathbb{D}^2(f, n^{it_0}; x) \le M_0$.
- `Pretentious.exists_norm_mean_sub_mean_le` ($t_0 = 0$ minimizer specialization) and `Pretentious.exists_norm_mean_sub_mean_le_of_im_eq_zero` (unconditional for real-valued $f$, `[GSDecay, Thm. 4]`) bound the unshifted difference directly.
3. **Phase-factor necessity witness**: `Pretentious.exists_archTwist_norm_mean_sub_ge_one` constructs `archTwist 1` showing that the phase factor $(x/y)^{i t_1}$ (or a minimizer/real-valuedness hypothesis) cannot be omitted.

**Main declarations**

- `Pretentious.exists_norm_mean_sub_rpow_I_mul_mean_le_of_isMinOn`
- `Pretentious.exists_norm_mean_sub_rpow_I_mul_mean_le`
- `Pretentious.exists_norm_mean_sub_archTwist_div_le`
- `Pretentious.exists_norm_mean_sub_archTwist_div_le_of_distanceSq_le`
- `Pretentious.exists_norm_mean_sub_mean_le`
- `Pretentious.exists_norm_mean_sub_mean_le_of_im_eq_zero`
- `Pretentious.exists_archTwist_norm_mean_sub_ge_one`

**Literature-linked results**

- *theorem, exact match* — Granville-Soundararajan multiplicative Lipschitz theorem bounding shifted partial-sum differences of 1-bounded multiplicative functions with sharp exponent 1 - 2/pi. (7 declarations; Granville & Soundararajan 2003; Halász 1968; Hall & Tenenbaum 1988)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*; [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*


### Pólya Fourier Expansion and Major/Minor Arc Dichotomy

`PaperLib.NumberTheory.Pretentious.PolyaFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/PolyaFourier.lean) · 2 public theorems · 0 definitions · 784 lines

Layer 3 Fourier-analytic infrastructure for incomplete Dirichlet character sums:

- Pólya Fourier expansion (`DirichletCharacter.polya_fourier_bound`) relating an incomplete character sum $\sum_{1 \le n \le t} \chi(n)$ for a primitive character $\chi \pmod q$ to a twisted harmonic exponential sum at frequency $t/q$.
- Major/minor arc dichotomy (`DirichletCharacter.fourier_sum_major_or_minor`) separating the Pólya Fourier sum into either a Montgomery–Vaughan minor-arc bound or a major-arc approximation at a reduced rational $a_0 / r_0$ with $r_0 < R_0$.

**Main declarations**

- `DirichletCharacter.polya_fourier_bound`
- `DirichletCharacter.fourier_sum_major_or_minor`

**Literature-linked results**

- *theorem, close match* — Polya Fourier expansion reducing incomplete character sums to twisted harmonic character sums and major/minor-arc frequency decomposition. (2 declarations; Granville & Soundararajan 2006; Montgomery & Vaughan 2006; Koukoulopoulos 2019)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*


### Pretentious Pólya–Vinogradov Reduction

`PaperLib.NumberTheory.Pretentious.PolyaVinogradov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/PolyaVinogradov.lean) · 2 public theorems · 0 definitions · 780 lines

Layer 3 Granville–Soundararajan / Granville–Mangerel pretentious Pólya–Vinogradov reduction:

- `DirichletCharacter.exists_primitive_opposite_parity_maxCharSum_le`: for any primitive complex Dirichlet character $\chi \pmod q$ with large maximal character sum $M(\chi) \ge \sqrt{q}\,\frac{\log q}{R}$ ($1 \le R \le (\log q)^{3/8}$), there exist a modulus $1 \le m \le R^2 (\log\log q)^4$, a primitive character $\xi \pmod m$ of opposite parity $\xi(-1) = -\chi(-1)$, and $1 \le N \le q$ such that $$M(\chi) \le A \frac{\sqrt{qm}}{\varphi(m)} \Bigl\|\sum_{1 \le n \le N} \frac{\chi(n)\overline{\xi(n)}}{n}\Bigr\|.$$
- `DirichletCharacter.exists_primitive_opposite_parity_maxCharSum_le_of_rpow`: power-saving specialization for $M(\chi) \ge \sqrt{q}\,(\log q)^{1 - 1/g}$ with $g \ge 3$.

**Main declarations**

- `DirichletCharacter.exists_primitive_opposite_parity_maxCharSum_le`
- `DirichletCharacter.exists_primitive_opposite_parity_maxCharSum_le_of_rpow`

**Literature-linked results**

- *theorem, exact match* — Granville-Soundararajan pretentious Polya-Vinogradov theorem improving sqrt(q) log q when a primitive character is not pretentious to any small-conductor character of opposite parity. (2 declarations; Granville & Soundararajan 2006; Montgomery & Vaughan 2006)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Periodic Prime-Phase Averaging, Cosine Repulsion, and Sine Prime-Sum Bounds

`PaperLib.NumberTheory.Pretentious.PrimePhaseAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/PrimePhaseAveraging.lean) · 2 public theorems · 0 definitions · 1,459 lines

Unconditional (under standard Lean axioms) prime-sum averaging estimates derived from the classical Prime Number Theorem (`Chebyshev.exists_abs_theta_sub_self_le_exp_sqrt_log`) and Euler–Abel summation:

1. `Pretentious.exists_cos_repulsion_distanceSqOn_ge`: the $1 - 2/\pi$ cosine-repulsion lower bound $$\mathbb{D}^2(f, n^{it_1}; z, x) + \mathbb{D}^2(f, n^{it_2}; z, x) \ge 2\Bigl(1 - \frac{2}{\pi}\Bigr)\log\frac{\log x}{\log z} - C$$ whenever $\log z \ge \max(2, 2\pi / |t_2 - t_1|, c (\log(2 + |t_2 - t_1|) + \log(\log x + 2))^2)$.
2. `Pretentious.exists_sin_diff_prime_sum_le`: the $4/\pi$ sine prime-sum upper bound $$\sum_{z &lt; p \le x} \frac{\|p^{it_1} - p^{it_2}\|}{p} \le \frac{4}{\pi}\log\frac{\log x}{\log z} + C$$ whenever $\log z \ge \max(2, c (\log(2 + |t_2 - t_1|) + \log(\log x + 2))^2)$.

**Main declarations**

- `Pretentious.exists_cos_repulsion_distanceSqOn_ge`
- `Pretentious.exists_sin_diff_prime_sum_le`

**Literature-linked results**

- *theorem, close match* — Periodic prime-phase averaging, cosine double-angle repulsion inequalities, and sine prime-sum bounds from Chebyshev/PNT asymptotics. (2 declarations; Granville & Soundararajan 2003; Koukoulopoulos 2019)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*


### Shifted Montgomery–Brun–Titchmarsh Prime Averaging

`PaperLib.NumberTheory.Pretentious.ShiftedAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/ShiftedAveraging.lean) · 1 public theorems · 0 definitions · 1,197 lines

Extends Montgomery's Brun–Titchmarsh prime-averaging inequality (`PaperLib.NumberTheory.Pretentious.HalaszAveraging`) to shifted partial-sum differences $$\Delta(u) := \sum_{1 \le n \le u} f(n) - y^{1 + i t_0} \sum_{1 \le n \le u / y} f(n)$$ for $1$-bounded completely multiplicative $f : \mathrm{ArithmeticFunction}\,\mathbb{C}$, $1 \le y \le x^{1/2}$, and $t_0 \in \mathbb{R}$, reducing $\|\Delta(x)\| / x$ to the logarithmic average $\frac{1}{\log x} \int_1^x \|\Delta(u)\| / u^2\,du$.

**Main declarations**

- `Pretentious.norm_shifted_sum_Icc_div_le_integral`

**Literature-linked results**

- *theorem, close match* — Shifted Montgomery-Brun-Titchmarsh prime-averaging inequality bounding differences between partial sums at scales u and u/w. (1 declaration; Granville & Soundararajan 2003; Halász 1968; Montgomery & Vaughan 2006)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Shifted Bounds for Multiplicative Lipschitz Decay

`PaperLib.NumberTheory.Pretentious.ShiftedBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/ShiftedBound.lean) · 5 public theorems · 1 definitions · 993 lines

Internal reusable bounds supporting `PaperLib.NumberTheory.Pretentious.MultiplicativeLipschitz`: cutoff estimates, $\delta_1$ error bounds, pretentious-distance stability between $x^{1/2}$ and $x$, large-distance Halász–Montgomery–Tenenbaum bounds, and dyadic-shell integral telescoping.

**Main declarations**

- `Pretentious.norm_le_two_bound_of_cutoff`
- `Pretentious.delta1_props`
- `Pretentious.distanceSq_sub_le_five`
- `Pretentious.hmt_large_distance_bound`
- `Pretentious.dyadic_shell_decay_le`

**Literature-linked results**

- *theorem, close match* — Pretentious-distance scale-shift stability and cutoff error bounds supporting Granville-Soundararajan multiplicative Lipschitz decay. (5 declarations; Granville & Soundararajan 2003; Halász 1968)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*


### Shifted Mellin–Plancherel Dyadic Mean-Value Bound

`PaperLib.NumberTheory.Pretentious.ShiftedMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/ShiftedMeanValue.lean) · 1 public theorems · 1 definitions · 1,474 lines

Proves the shifted Mellin–Plancherel $L^2$ identity and cosine-repulsion dyadic $L^1$ mean-value bound for the shifted difference $$\Delta(u) := \sum_{1 \le n \le u} f(n) - (x/y)^{1 + i t_1} \sum_{1 \le n \le u y / x} f(n)$$ of a $1$-bounded completely multiplicative function $f : \mathrm{ArithmeticFunction}\,\mathbb{C}$, used in `PaperLib.NumberTheory.Pretentious.MultiplicativeLipschitz` (`[GSDecay, Thm. 1]`).

**Main declarations**

- `Pretentious.dyadic_integral_norm_shifted_diff_le`

**Literature-linked results**

- *theorem, close match* — Shifted Mellin-Plancherel L^2 identity and dyadic L^1 mean-value upper bound for shifted partial sums of 1-bounded multiplicative functions. (1 declaration; Granville & Soundararajan 2003; Montgomery & Vaughan 1974; Halász 1968)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Granville & Soundararajan 2003](https://doi.org/10.4153/cjm-2003-047-0), *Decay of Mean Values of Multiplicative Functions*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Halász 1968](https://doi.org/10.1007/bf01894515), *Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen*


### Tao's Logarithmically Averaged Two-Point Correlation Theorem and Elliott–Klurman–Tao

`PaperLib.NumberTheory.Pretentious.TwoPointCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/TwoPointCorrelation.lean) · 8 public theorems · 1 definitions · 885 lines

Unconditional proof of **Tao's logarithmically averaged two-point correlation theorem** (Terence Tao (2016), *Forum of Mathematics, Pi* **4**, Theorem 1.3), together with its **Elliott–Klurman–Tao pretentiousness criteria** and base-case and sharpness theorems under standard Lean axioms:

1. **Tao's two-point correlation theorem** (`Pretentious.tao_two_point_correlation`): for every $\varepsilon > 0$ and shift $h \ge 1$, there exist $A > 0$ and $x_0 \ge 2$ such that every $1$-bounded multiplicative function `f : ArithmeticFunction ℂ` with $\mathbb{D}(f, \chi(\cdot)(\cdot)^{it}; x) \ge A$ for all moduli $1 \le q \le A$, characters $\chi \pmod q$, and $|t| \le Ax$ satisfies $\|\sum_{1 \le n \le x} f(n)\overline{f(n+h)} / n\| \le \varepsilon \log x$ for $x \ge x_0$.
2. **Elliott–Klurman–Tao pretentiousness criteria**: `Pretentious.exists_primitive_isPretentious_of_exists_logCorrelation` (bounded shift range $h \in [1, H]$) and `Pretentious.exists_primitive_isPretentious_of_logCorrelation` (fixed shift $h \ge 1$).
3. **Unmarked base-case and sharpness theorems (standard Lean axioms only)**:
- `Pretentious.logCorrelationSum_one_eq_zero`: vanishing at `1 : ArithmeticFunction ℂ`.
- `Pretentious.exists_isCompletelyMultiplicative_distance_ge_and_norm_logCorrelationSum_le`: joint non-vacuity of all hypotheses and the conclusion of `tao_two_point_correlation` via the indicator of powers of $2$.
- `Pretentious.log_le_norm_logCorrelationSum_zeta` and `Pretentious.not_norm_logCorrelationSum_zeta_le`: sharpness of the pretentious distance lower bound via `ArithmeticFunction.zeta`.
- `Pretentious.liouville_distance_ge_and_log_le_norm_logCorrelationSum_zero`: sharpness of the nonzero-shift hypothesis $h \ge 1$ via `ArithmeticFunction.liouville` at $h = 0$.

**Main declarations**

- `Pretentious.tao_two_point_correlation`
- `Pretentious.exists_primitive_isPretentious_of_exists_logCorrelation`
- `Pretentious.exists_primitive_isPretentious_of_logCorrelation`
- `Pretentious.logCorrelationSum_one_eq_zero`
- `Pretentious.exists_isCompletelyMultiplicative_distance_ge_and_norm_logCorrelationSum_le`
- `Pretentious.log_le_norm_logCorrelationSum_zeta`
- `Pretentious.not_norm_logCorrelationSum_zeta_le`
- `Pretentious.liouville_distance_ge_and_log_le_norm_logCorrelationSum_zero`

**Literature-linked results**

- *theorem, exact match* — Unconditional proof under standard Lean axioms of Tao's logarithmically averaged two-point Elliott/Chowla correlation bound for non-pretentious 1-bounded multiplicative arithmetic functions. (1 declaration; Tao 2016)
- *theorem, close match* — Deduction of the logarithmically averaged two-point Chowla conjecture for Liouville/Mobius functions and the Elliott-Klurman-Tao pretentiousness criterion from large two-point correlations. (7 declarations; Tao 2016; Klurman 2017; Matomäki & Radziwiłł 2016)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Tao 2016](https://doi.org/10.1017/fmp.2016.6), *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*; [Klurman 2017](https://doi.org/10.1112/s0010437x17007163), *Correlations of multiplicative functions and applications*; [Matomäki & Radziwiłł 2016](https://doi.org/10.4007/annals.2016.183.3.6), *Multiplicative functions in short intervals*


### Sublogarithmic Vertical Bounds and Euler-Product Bridges for Zeta and Dirichlet L-Functions

`PaperLib.NumberTheory.Pretentious.ZetaBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Pretentious/ZetaBound.lean) · 5 public theorems · 0 definitions · 888 lines

Reusable analytic bounds for pretentious number theory:

1. A sublogarithmic Vinogradov vertical bound $\|\zeta(\sigma + it)\| \le C (\log |t|)^{4/5}$ for $1 \le \sigma \le 2$ and $|t| \ge T_0$, combining discrete-grid Vinogradov bounds with geometric dyadic decay, Weyl/Kusmin–Landau medium- and large-range bounds, and Euler–Maclaurin summation.
2. A uniform pole bound $\|\zeta(\sigma + it)\| \le K / |t|$ for $1 < \sigma \le 2$ and $0 < |t| \le T_0$, via compactness of $(s - 1)\zeta(s)$ around $s = 1$.
3. An unconditional Euler-product prime-sum bridge comparing $\log \|L(\psi, 1 + 1/\log x + it)\|$ (and its $\zeta$ specialization) against $\sum_{p \le x} \mathrm{Re}(\psi(p) p^{-it}) / p$ up to $O(1)$, plus the Mertens bound $\sum_{p \le x} (\log p) / p \le C \log x$.

**Main declarations**

- `Pretentious.exists_norm_riemannZeta_le_log_rpow_four_fifths`
- `Pretentious.exists_norm_riemannZeta_le_div_abs_im`
- `Pretentious.exists_abs_sum_primes_re_sub_log_norm_LFunction_le`
- `Pretentious.exists_abs_sum_primes_re_sub_log_norm_riemannZeta_le`
- `Pretentious.exists_sum_primes_log_div_le`

**Literature-linked results**

- *theorem, close match* — Sublogarithmic vertical growth bounds and Euler-product logarithm bridges for zeta(s) and Dirichlet L(s, chi) on Re(s) > 1. (5 declarations; Granville & Soundararajan 2008; Koukoulopoulos 2019; Davenport 1980)

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Granville & Soundararajan 2008](https://doi.org/10.1090/crmp/046/15), *Pretentious multiplicative functions and an inequality for the zeta-function*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


