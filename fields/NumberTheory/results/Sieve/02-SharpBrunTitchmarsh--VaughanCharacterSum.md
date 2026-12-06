# Sieve — SharpBrunTitchmarsh – VaughanCharacterSum

Area `PaperLib.NumberTheory.Sieve` of DeepMind's PaperLib: 133 modules, 3,344 public theorems, 592 definitions. This file is part 2 of 2 (17 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SharpBrunTitchmarsh` | 4 | Asymptotically Sharp $(2 + \varepsilon)$ Brun–Titchmarsh Upper Bound |
| `ShiftCorrelation` | 1 | Shifted Goldston–Yıldırım Interval Correlation Asymptotic |
| `ShiftDirichlet` | 11 | Sieve Dirichlet Series and Fourier–Laplace Identity for One-Variable Shifts |
| `ShiftZetaApprox` | 1 | Uniform Zeta-Ratio Approximation for One-Variable Shifted Sieve Series |
| `ShiftedPrime` | 35 | Shifted Prime-Pair Sieve and Halberstam--Richert Euler-Product Bounds |
| `ShiftedPrimeFactors` | 15 | Large Prime Factors of Shifted Primes |
| `ShiftedPrimeProgression` | 24 | Shifted-Prime Progressions via the Two-Dimensional Selberg Sieve |
| `ShortIntervalPrimes` | 15 | Primes in Short Intervals and the Baker–Harman–Pintz Theorem |
| `SquarefreeBox` | 40 | Squarefree Tuple Sieves in Multiplicative Boxes and Box-Sieve Euler Products |
| `SquarefreeProgression` | 14 | Asymptotic Density of Square-Free Numbers in Arithmetic Progressions |
| `SquarefreeTuple` | 59 | Admissible Squarefree Tuples, Local Modulo-$p^2$ Density, and Subset Möbius Inversion |
| `ThreeFormSieve` | 24 | Dimension-Three Selberg Sieve Bounds and Uniform Three-Linear-Form Upper Bounds |
| `TotientCongruenceSieve` | 16 | Totient Congruence Sieving via the Fundamental Lemma |
| `TuranKubilius` | 30 | Divisibility Counts and the Turán--Kubilius Inequality in Arithmetic Progressions |
| `TwoStepPrime` | 42 | Two-Step Prime Linear-Form Sieve and Convergent Reciprocal Sums |
| `TypeIIPerron` | 7 | Vaughan Type I/II Character-Sum Bounds via Truncated Perron Integrals |
| `VaughanCharacterSum` | 17 | Vaughan's Character-Sum Decomposition and Prime-Modulus Type I Bounds |

### Asymptotically Sharp $(2 + \varepsilon)$ Brun–Titchmarsh Upper Bound

`PaperLib.NumberTheory.Sieve.SharpBrunTitchmarsh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/SharpBrunTitchmarsh.lean) · 4 public theorems · 0 definitions · 314 lines

Uniform $(2 + \varepsilon)$ Selberg--Brun--Titchmarsh upper bounds for the single-linear-form prime count $\mathcal{N}(1, (q), (a); y)$ and the progression prime count $\pi(z; q, a)$ across all moduli $q \ge 1$ and residues $a \in \mathbb{Z}$, extending `PaperLib.NumberTheory.Sieve.LinearFormSieve` and `PaperLib.NumberTheory.Sieve.BrunTitchmarsh`.

**Main declarations**

- `Int.linearFormsPrimeCount_one_le_two_add_eps_mul_of_le`: explicit $(2 + \varepsilon)$ Selberg--Brun--Titchmarsh bound for `Int.linearFormsPrimeCount` when $0 < \varepsilon \le 1$ and $y \ge \exp(\max(4, 8 / (\varepsilon (\varepsilon / 6)^2)))$.
- `Int.linearFormsPrimeCount_one_le_two_add_eps_mul`: existential threshold $Y > 1$ giving the uniform $(2 + \varepsilon)$ bound on $\mathcal{N}(1, (q), (a); y)$ for all $q \ge 1$, $a \in \mathbb{Z}$, and $y \ge Y$.
- `Int.linearFormsPrimeCount_one_le_two_add_eps_mul_singularEulerFactor`: singular-series form in terms of `Int.singularEulerFactor` when $\gcd(|a|, q) = 1$.
- `Nat.primeCountingMod_le_two_add_eps_mul`: uniform $(2 + \varepsilon)$ Brun--Titchmarsh upper bound on `Nat.primeCountingMod z q a` for all $q \ge 1$, $a \in \mathbb{Z}$, and $z / q \ge Y$.

**Sources**: [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Iwaniec 1982](https://doi.org/10.2969/jmsj/03410095), *On the Brun-Titchmarsh theorem*


### Shifted Goldston–Yıldırım Interval Correlation Asymptotic

`PaperLib.NumberTheory.Sieve.ShiftCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/ShiftCorrelation.lean) · 1 public theorems · 0 definitions · 1,437 lines

This module combines the Fourier–Laplace identity and uniform zeta-ratio approximation from `PaperLib.NumberTheory.Sieve.ShiftZetaApprox` with lattice-box congruence discrepancy to establish `Dynamics.abs_shiftBoxAvg_gyMajorantInt_sub_one_le`, the uniform interval correlation asymptotic for products of `gyMajorantInt` along pairwise distinct one-variable integer shifts $h_i$, with singular-series error controlled by `Dynamics.shiftSingularSum w h`.

**Main declarations**

- `Dynamics.abs_shiftBoxAvg_gyMajorantInt_sub_one_le`.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Broughan 2021](https://doi.org/10.1017/9781108872201), *Bounded Gaps Between Primes*; [Green & Tao 2008](https://doi.org/10.4007/annals.2008.167.481), *The primes contain arbitrarily long arithmetic progressions*


### Sieve Dirichlet Series and Fourier–Laplace Identity for One-Variable Shifts

`PaperLib.NumberTheory.Sieve.ShiftDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/ShiftDirichlet.lean) · 11 public theorems · 4 definitions · 926 lines

This module develops the local congruence bounds, absolute summability, Euler-product convergence, and exact multivariate Fourier–Laplace integral representation for the Goldston–Yıldırım sieve Dirichlet series along pairwise distinct one-variable integer shifts $y \mapsto W(y + h_i) + b_0$.

**Main declarations**

- `Dynamics.shiftDiffPrimeSet`, `Dynamics.shiftDiffPrimeSet_def`, `Dynamics.mem_shiftDiffPrimeSet_iff`.
- `Dynamics.shiftSingularSum`, `Dynamics.shiftSingularSum_def`, `Dynamics.shiftSingularSum_nonneg`.
- `Dynamics.oneCoordForm`, `Dynamics.oneCoordForm_def`, `Dynamics.localBetaPrime_shift_eq_zero`, `Dynamics.localBetaPrime_shift_le_inv`.
- `Dynamics.summable_norm_sieveDirichletTerm_shift`, `Dynamics.norm_sieveDirichletSum_shift_le`, `Dynamics.tendsto_prod_localEulerFactor_shift`, `Dynamics.sum_localBeta_gyCutoff_shift_eq_integral`.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Green & Tao 2008](https://doi.org/10.4007/annals.2008.167.481), *The primes contain arbitrarily long arithmetic progressions*; [Tao & Ziegler 2008](https://doi.org/10.1007/s11511-008-0032-5), *The primes contain arbitrarily long polynomial progressions*


### Uniform Zeta-Ratio Approximation for One-Variable Shifted Sieve Series

`PaperLib.NumberTheory.Sieve.ShiftZetaApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/ShiftZetaApprox.lean) · 1 public theorems · 2 definitions · 948 lines

This module bounds the Euler-product ratio between the one-variable shifted Goldston–Yıldırım Dirichlet series and the product of local Riemann zeta ratios across the open right half-plane $\mathrm{Re}(z_i), \mathrm{Re}(z'_i) > 0$, isolating the prime-collision contribution `Dynamics.shiftSingularSum w h`.

**Main declarations**

- `Dynamics.norm_sieveDirichletSum_shift_sub_zetaProd_le`.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Green & Tao 2008](https://doi.org/10.4007/annals.2008.167.481), *The primes contain arbitrarily long arithmetic progressions*


### Shifted Prime-Pair Sieve and Halberstam--Richert Euler-Product Bounds

`PaperLib.NumberTheory.Sieve.ShiftedPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/ShiftedPrime.lean) · 35 public theorems · 3 definitions · 977 lines

Unconditional Selberg $\Lambda^2$ upper-bound sieve for shifted prime pairs $p, p + h \le x$ (Nathanson, *Additive Number Theory: The Classical Bases*, Theorem 7.3) together with Halberstam--Richert's $\log\log h$ upper bound for $\prod_{p \mid h} (1 + 1/p)$.

**Main declarations**

- `Nat.prod_primeFactors_one_add_inv_*`, `Nat.exists_prod_primeFactors_one_add_inv_le*`: Halberstam--Richert Euler-product bounds.
- `Nat.shiftedPrimePairCount*`, `Nat.oddSiftingProd*`, `Int.linearFormSolutionCount_shifted_*`, `Int.sum_divisors_oddSiftingProd_lcm_le`: shifted prime-pair count and local/LCM bounds.
- `BoundingSieve.shiftedPrime*`, `BoundingSieve.log_sqrt_add_one_sq_le_mul_selbergSum_shiftedPrime`, `Nat.shiftedPrimePairCount_le`, `Nat.exists_shiftedPrimePairCount_le*`: Selberg sieve and bounds.

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Selberg 2002](https://doi.org/10.1142/9789812776600_0013), *Lectures on sieves*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*


### Large Prime Factors of Shifted Primes

`PaperLib.NumberTheory.Sieve.ShiftedPrimeFactors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/ShiftedPrimeFactors.lean) · 15 public theorems · 3 definitions · 994 lines

This module defines the counting finset `Nat.shiftedPrimeLargeFactorFinset`, counting function `Nat.shiftedPrimeLargeFactorCount`, and density predicate `Nat.HasShiftedPrimeLargeFactor` for primes $p \le x$ whose shifted value $p - 1$ has greatest prime factor $P^+(p - 1) \ge p^\alpha$.

**Main declarations**

- `Nat.shiftedPrimeLargeFactorFinset`, `Nat.shiftedPrimeLargeFactorFinset_def`, `Nat.mem_shiftedPrimeLargeFactorFinset_iff`
- `Nat.shiftedPrimeLargeFactorCount`, `Nat.shiftedPrimeLargeFactorCount_def`
- `Nat.HasShiftedPrimeLargeFactor`, `Nat.hasShiftedPrimeLargeFactor_iff`
- `Nat.shiftedPrimeLargeFactorFinset_mono_left`, `Nat.shiftedPrimeLargeFactorCount_mono_left`, `Nat.shiftedPrimeLargeFactorFinset_anti_right`, `Nat.shiftedPrimeLargeFactorCount_anti_right`, `Nat.HasShiftedPrimeLargeFactor.anti`
- `Nat.hasShiftedPrimeLargeFactor_inv_hundred`, `Nat.hasShiftedPrimeLargeFactor_of_le_inv_hundred`
- `Nat.shiftedPrimeLargeFactorFinset_eq_empty_of_one_le`, `Nat.not_hasShiftedPrimeLargeFactor_of_one_le`, `Nat.shiftedPrimeLargeFactorCount_two_eq_zero`, `Nat.not_forall_ge_two_shiftedPrimeLargeFactorCount`

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Baker & Harman 1996](https://doi.org/10.1007/978-1-4612-4086-0_4), *The Brun-Titchmarsh Theorem on average*


### Shifted-Prime Progressions via the Two-Dimensional Selberg Sieve

`PaperLib.NumberTheory.Sieve.ShiftedPrimeProgression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/ShiftedPrimeProgression.lean) · 24 public theorems · 6 definitions · 1,497 lines

This module develops the two-dimensional Selberg upper-bound sieve for integers `m ∈ [1, X]` avoiding `m ≡ 0 [MOD p]` for all primes `p ≤ z` and `m ≡ a [MOD p]` for all odd primes `p ≤ z` not dividing `a` outside a finite exceptional prime set `H`, building on `PaperLib.NumberTheory.Sieve.Basic` and `PaperLib.NumberTheory.Sieve.SelbergWeights`.

**Main definitions**

- `PaperLib.NumberTheory.shiftedForbidden`: the two-dimensional forbidden congruence predicate modulo `p` for shift `a` and exceptional set `H`.
- `PaperLib.NumberTheory.shiftedOmega`, `PaperLib.NumberTheory.shiftedOmegaProd`, `PaperLib.NumberTheory.shiftedNu`: the local congruence counts and multiplicative density.
- `PaperLib.NumberTheory.shiftedSiftKey`, `PaperLib.NumberTheory.shiftedSieve`: the Selberg `BoundingSieve` instance for the shifted-prime two-dimensional sieve on `[1, X]`.

**Main results**

- `PaperLib.NumberTheory.abs_shiftedSieve_rem_le`: remainder bound `|(shiftedSieve X z a H).rem d| ≤ shiftedOmegaProd a H d`.
- `PaperLib.NumberTheory.shiftedSieve_rem_lcm_sum_le`, `PaperLib.NumberTheory.shiftedSieve_errSum_le`: divisor-sum error bounds `≤ (D * (1 + log D)) ^ 2`.
- `PaperLib.NumberTheory.shiftedSieve_selbergSum_ge`: lower bound on the Selberg main-term denominator in terms of `(log L) ^ 2` and `∏_{p ∈ {2} ∪ H ∪ primeFactors a} (1 - p⁻¹)`.
- `PaperLib.NumberTheory.shiftedSieve_siftedSum_le`, `PaperLib.NumberTheory.card_Icc_filter_not_shiftedForbidden_le`: general two-dimensional Selberg upper-bound sieve for shifted primes.
- `PaperLib.NumberTheory.exists_poly_bound_primes_modEq`: for every `a ≥ 1` and `q₀, p₀ : ℕ`, there exists `K ≥ 1` such that for all `n₁, n₂ : ℕ`, at least `n₁` primes `q ∈ [q₀, (max n₁ n₂ + 2) ^ K]` with `q ∤ a` each admit at least `n₂` primes `p ∈ [p₀, (max n₁ n₂ + 2) ^ K]` satisfying `p ≡ a [MOD q]`.
- `PaperLib.NumberTheory.exists_poly_bound_odd_primes_modEq_two`: specialization to `a = 2`.

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; Halberstam & Richert 1974, *Sieve Methods*


### Primes in Short Intervals and the Baker–Harman–Pintz Theorem

`PaperLib.NumberTheory.Sieve.ShortIntervalPrimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/ShortIntervalPrimes.lean) · 15 public theorems · 0 definitions · 498 lines

Flags: **1 megatheorem** (stated, not proved) · 5 results depend on megatheorems

This module develops short-interval prime-counting bridges on `ℝ`, proves the unconditional exponent-`1` base case (Bertrand's postulate) and two sharpness counterexamples under standard Lean axioms, registers the Baker–Harman–Pintz short-interval prime theorem ($\theta = 21/40$) as the canonical `PaperLib` missing-pillar megatheorem `PaperLib.Nat.baker_harman_pintz_short_interval_primes`, and derives standard `@[megatheorem_corollary]` consequences for prime existence in half-open short intervals and power-saving bounds on gaps between consecutive primes.

**Megatheorems (literature results taken as axioms)**

- `baker_harman_pintz_short_interval_primes` — Baker–Harman–Pintz Short-Interval Prime Theorem [Baker, Harman & Pintz 2001]

**Main declarations**

- `PaperLib.Nat.mem_primesLE_sdiff_iff`: set-difference membership in `Nat.primesLE ⌊x⌋₊ \ Nat.primesLE ⌊y⌋₊` characterizes primes $p$ in the real half-open interval $(y, x]$ when $y \ge 0$.
- `PaperLib.Nat.card_primesLE_sdiff_eq_primeCounting_sub`: for $y \le x$, the cardinality of `Nat.primesLE ⌊x⌋₊ \ Nat.primesLE ⌊y⌋₊` equals `Nat.primeCounting ⌊x⌋₊ - Nat.primeCounting ⌊y⌋₊`.
- `PaperLib.Nat.primeCounting_lt_iff_exists_prime_Ioc`: for $0 \le y \le x$, strict increase `Nat.primeCounting ⌊y⌋₊ < Nat.primeCounting ⌊x⌋₊` is equivalent to the existence of a prime in $(y, x]$.
- `PaperLib.Nat.exists_prime_Ioc_two_mul`, `PaperLib.Nat.nth_prime_gap_le_self`, `PaperLib.Nat.nth_prime_gap_isBigO_one`: unmarked $\theta = 1$ base-case prime existence on $(x, 2x]$ ($x \ge 1$) and $O(p_n^1)$ prime-gap bounds proved under standard Lean axioms from Bertrand's postulate.
- `PaperLib.Nat.primeCounting_sub_at_126_eq_zero`, `PaperLib.Nat.not_exists_pos_short_interval_primes_from_two`: unmarked sharpness counterexample at $x = 126$ (inside the prime-free interval $[114, 126]$) showing that the threshold $X_0$ in the Baker–Harman–Pintz theorem cannot be lowered to $2$, proved under standard Lean axioms.
- `PaperLib.Nat.exists_prime_free_Ioc`, `PaperLib.Nat.not_nth_prime_gap_isBigO_const`: unmarked factorial construction of arbitrarily long prime-free intervals and refutation of $O(1)$ prime-gap bounds ($\theta = 0$), proved under standard Lean axioms.
- `PaperLib.Nat.baker_harman_pintz_short_interval_primes` (`megatheorem`): Baker–Harman–Pintz (2001) lower bound $c x^{21/40} / \log x \le \pi(\lfloor x \rfloor) - \pi(\lfloor x - x^{21/40} \rfloor)$ for all $x \ge X_0$.
- `PaperLib.Nat.exists_prime_Ioc_sub_rpow`, `PaperLib.Nat.exists_prime_Ioc_add_two_mul_rpow`: `@[megatheorem_corollary]` prime existence in $(x - x^{21/40}, x]$ and $(u, u + 2 u^{21/40}]$.
- `PaperLib.Nat.nth_prime_gap_isBigO_twenty_one_fortieths`, `PaperLib.Nat.nth_prime_gap_isBigO_of_ge`, `PaperLib.Nat.exists_nth_prime_gap_le_rpow_of_ge`: `@[megatheorem_corollary]` asymptotic and uniform global $O(p_n^\theta)$ consecutive-prime gap bounds for every $\theta \ge 21/40$.

**Literature-linked results**

- *theorem, exact match* — Axiomatized megatheorem recording the Baker–Harman–Pintz lower bound for primes in short intervals. (1 declaration; Baker, Harman & Pintz 2001)

**Sources**: [Koukoulopoulos 2019](https://doi.org/10.1090/gsm/203), *The Distribution of Prime Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Baker & Harman 1996](https://doi.org/10.1112/plms/s3-72.2.261), *The Difference Between Consecutive Primes*; [Baker, Harman & Pintz 2001](https://doi.org/10.1112/plms/83.3.532), *The Difference Between Consecutive Primes, II*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Squarefree Tuple Sieves in Multiplicative Boxes and Box-Sieve Euler Products

`PaperLib.NumberTheory.Sieve.SquarefreeBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/SquarefreeBox.lean) · 40 public theorems · 5 definitions · 1,415 lines

Develops the general-$q$ squarefree tuple sieve in multiplicative boxes $\prod_{i=1}^q (A_i, \lambda A_i]$, local modulo-$m$ congruence counts, and the Euler product $\Delta_q = \prod_p (1 - 1/p)^q (1 + q/p)$.

**Main declarations**

- `Nat.squarefree_prod_iff_pairwise_coprime`, `Nat.isAdmissibleSquarefreeTuple_true_iff_squarefree_prod`, `Nat.sum_moebius_sq_dvd_eq_ite_squarefree`, `Nat.exists_tuple_mul_eq_of_dvd_prod`, `Nat.divisorTupleFinset`, `Nat.card_divisorTupleFinset_eq_divisorPow`, `Nat.exists_card_divisorTupleFinset_sq_le_rpow`
- `Nat.sqDivTupleCount`, `Nat.sqDivTupleCount_mul_of_coprime`, `Nat.one_sub_sqDivTupleCount_prime_sq_div`, `Nat.sqDivTupleCount_prime_sq_div_bounds`
- `EulerProduct.squarefreeBoxDelta`, `EulerProduct.multipliable_squarefreeBoxDelta`, `EulerProduct.squarefreeBoxDelta_pos`, `EulerProduct.squarefreeBoxDelta_one_eq`, `EulerProduct.squarefreeBoxDelta_two_eq`, `EulerProduct.squarefreeBoxDelta_three_eq`, `EulerProduct.summable_norm_moebius_sqDivTupleCount`, `EulerProduct.hasSum_moebius_sqDivTupleCount_eq_squarefreeBoxDelta`
- `Nat.squarefreeTupleBoxCount`, `Nat.squarefreeTupleBoxCount_eq_card_filter_piFinset`, `Nat.tendsto_squarefreeTupleBoxCount_div`, `Nat.tendsto_squarefreeTupleBoxCount_div_one`, `Nat.tendsto_squarefreeTupleBoxCount_div_two`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Mirsky 1947](https://doi.org/10.1093/qmath/os-18.1.178), *Note on an asymptotic formula connected with r-free integers*


### Asymptotic Density of Square-Free Numbers in Arithmetic Progressions

`PaperLib.NumberTheory.Sieve.SquarefreeProgression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/SquarefreeProgression.lean) · 14 public theorems · 4 definitions · 1,005 lines

Flags: 1 formalization caveat

This module defines the closed-form Euler-product density `Nat.squarefreeProgressionDensity` of square-free natural numbers in an arithmetic progression $n \equiv b \pmod{a}$ and proves, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), that for every $a \neq 0$ and $b \in \mathbb{N}$, the set $\{n \in \mathbb{N} \mid \mathrm{Squarefree}(n) \land n \equiv b \pmod{a}\}$ has asymptotic natural density `Nat.squarefreeProgressionDensity a b`.

**Main definitions**

- `Nat.squarefreeProgressionDensity`: closed-form Euler-product formula for the asymptotic natural density of square-free integers congruent to $b \pmod{a}$.

**Main results**

- `Nat.not_squarefree_of_modEq_of_not_squarefree_gcd`: emptiness of the square-free progression when $a \neq 0$ and $\gcd(a, b)$ is not square-free.
- `ProbabilityTheory.hasAsymptoticDensity_setOf_squarefree_modEq`: Mirsky–Prachar asymptotic natural density of $\{n \in \mathbb{N} \mid \mathrm{Squarefree}(n) \land n \equiv b \pmod{a}\}$.
- `ProbabilityTheory.hasAsymptoticDensity_setOf_squarefree`: specialization $a = 1, b = 0$ giving asymptotic natural density $6 / \pi^2$ for the square-free natural numbers.
- `Nat.frequently_squarefree_modEq`, `Nat.exists_gt_squarefree_and_modEq`: infinitude of square-free integers in any arithmetic progression $b \pmod{a}$ with $a \neq 0$ and $\mathrm{Squarefree}(\gcd(a, b))$.
- `Nat.hasAsymptoticDensity_setOf_squarefree_modEq_two_one`, `Nat.hasAsymptoticDensity_setOf_squarefree_modEq_six_two`: explicit evaluations $4 / \pi^2$ for $n \equiv 1 \pmod{2}$ and $3 / (4 \pi^2)$ for $n \equiv 2 \pmod{6}$.

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Mirsky 1947](https://doi.org/10.1093/qmath/os-18.1.178), *Note on an asymptotic formula connected with r-free integers*


### Admissible Squarefree Tuples, Local Modulo-$p^2$ Density, and Subset Möbius Inversion

`PaperLib.NumberTheory.Sieve.SquarefreeTuple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/SquarefreeTuple.lean) · 59 public theorems · 12 definitions · 649 lines

This module develops foundational combinatorial and arithmetic tools for squarefree tuple parametrizations and subset-lattice sieves:

- **Admissible squarefree tuples and multiplicative fiber counting**: pairwise coprime squarefree tuples (`Nat.IsAdmissibleSquarefreeTuple`), squarefree products of pairwise coprime families (`squarefree_prod_of_pairwise_coprime`), the squarefree-supported multiplicative fiber-counting arithmetic function (`Nat.tupleCountArith`, `Nat.tupleCountArithHom`), the canonical prime-factor assignment bijection (`Nat.admissibleTupleFiberEquiv`), and exact fiber cardinality (`Nat.card_admissibleTupleFiber`);
- **Local modulo-$p^2$ squarefree sieve densities**: residue-class images of finite integer shift sets modulo $p^2$ (`Int.modSqImage`, `Int.modSqCount`), modulo-$p^2$ squarefree admissibility (`Int.IsSquarefreeAdmissibleModSq`), and positivity of the local squarefree sieve density `Int.localSquarefreeDensity`;
- **Upward subset Möbius inversion and inclusion–exclusion**: `Finset.supersetSum`, alternating interval identities on finite subset lattices, upward subset Möbius inversion in additive groups and rings (`Finset.eq_sum_zsmul_supersetSum`, `Finset.eq_sum_supersetSum`), and main-term isolation via `Finset.inclusionExclusionCoeff` (`Finset.sum_filter_eq_supersetSum_empty_add`).

**Main declarations**

- `Nat.IsAdmissibleSquarefreeTuple`, `Nat.squarefree_prod_of_pairwise_coprime`, `Nat.tupleCountArith`, `Nat.tupleCountArithHom`, `Nat.isMultiplicative_tupleCountArithHom`, `Nat.admissibleTupleFiberEquiv`, `Nat.card_admissibleTupleFiber`: admissible squarefree tuples, pairwise-coprime squarefree products, multiplicative fiber-counting arithmetic function, canonical prime-assignment equivalence, and exact fiber cardinality
- `Int.modSqImage`, `Int.modSqCount`, `Int.IsSquarefreeAdmissibleModSq`, `Int.localSquarefreeDensity`, `Int.localSquarefreeDensity_pos`: modulo-$p^2$ shift-set occupancy and local squarefree sieve density
- `Finset.supersetSum`, `Finset.eq_sum_zsmul_supersetSum`, `Finset.eq_sum_supersetSum`, `Finset.inclusionExclusionCoeff`, `Finset.sum_filter_eq_sum_supersetSum`, `Finset.sum_filter_eq_supersetSum_empty_add`: upward subset Möbius inversion and main-term extraction

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Mirsky 1947](https://doi.org/10.1093/qmath/os-18.1.178), *Note on an asymptotic formula connected with r-free integers*


### Dimension-Three Selberg Sieve Bounds and Uniform Three-Linear-Form Upper Bounds

`PaperLib.NumberTheory.Sieve.ThreeFormSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/ThreeFormSieve.lean) · 24 public theorems · 2 definitions · 1,164 lines

Cubic hyperbola lower bounds for squarefree reciprocal products, the dimension-three ($\kappa = 3$) Selberg denominator lower bound under `Nat.HasSelbergPrimeDensity`, and explicit discriminant-uniform Selberg $\Lambda^2$ upper bounds for three integer linear forms $L_i(n) = a_i n + b_i$ ($i = 0, 1, 2$). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Nat.threeFormSiftingProd`: three-form sifting product $P_3(E_0, z) = \prod_{1 \le p \le z,\, p \text{ prime},\, p \nmid 6 E_0} p$.

**Main results**

- `PaperLib.Finset.cube_sum_squarefree_prod_inv_sub_one_le`: cubic hyperbola inequality comparing the cube of $\sum_{1 \le d < y} \prod_{p \mid d} (p - 1)^{-1}$ over squarefree $d$ coprime to $S$ against the dimension-three model factor $(3 p^2 - 3 p + 1) / (p - 1)^3$.
- `PaperLib.Nat.hasSelbergPrimeDensity_three_div_nat`, `PaperLib.Nat.HasSelbergPrimeDensity.exists_pos_mul_log_cube_le_sum_selberg`: dimension-three ($\kappa = 3$) logarithmic lower bound $c (\log z)^3 \le \sum_{d \mid P,\, d < z} h(d)$.
- `PaperLib.Nat.squarefree_threeFormSiftingProd`, `PaperLib.Nat.prime_dvd_threeFormSiftingProd_iff`, `PaperLib.Nat.five_le_of_prime_dvd_threeFormSiftingProd`: squarefreeness and prime-divisor characterizations for `PaperLib.Nat.threeFormSiftingProd`.
- `PaperLib.Int.linearFormSolutionCount_eq_of_prime`, `PaperLib.Int.linearFormSolutionCount_three_eq_three_of_prime`, `PaperLib.Int.linearFormSolutionCount_three_eq_tauThree`: exact local root count $\rho(p) = g$ away from the linear-form discriminant and squarefree evaluation $\rho(d) = \tau_3(d)$.
- `PaperLib.Nat.three_mul_sq_sub_three_mul_add_one_div_cube_le`, `PaperLib.Int.totient_div_cube_mul_log_add_one_cube_le_selbergSum_three`, `PaperLib.Int.totient_div_cube_mul_log_cube_le_selbergSum_three`: pointwise Euler-factor domination and explicit cubic logarithmic lower bounds on the three-form Selberg denominator.
- `PaperLib.Nat.sum_Icc_tauThree_div_le`, `PaperLib.Int.sum_divisors_threeFormSiftingProd_lcm_le`: $\tau_3$-harmonic upper bound and remainder double-sum estimate.
- `PaperLib.Int.linearFormsSiftedCount_three_le`, `PaperLib.Int.linearFormsPrimeCount_three_le`: explicit universal Selberg upper bounds for three integer linear forms with nonzero discriminant.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Selberg 2002](https://doi.org/10.1142/9789812776600_0013), *Lectures on sieves*


### Totient Congruence Sieving via the Fundamental Lemma

`PaperLib.NumberTheory.Sieve.TotientCongruenceSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/TotientCongruenceSieve.lean) · 16 public theorems · 1 definitions · 762 lines

This module develops unconditional upper bounds for `# {1 ≤ n ≤ N : ¬ p ∣ n.totient}` and `# {1 ≤ n ≤ N : ¬ primorial M ∣ n.totient}` using the combinatorial sieve Fundamental Lemma (`Nat.siftedSeqSum_le_of_satisfiesSieveAxioms`) and the progression prime-reciprocal asymptotic (`Nat.exists_abs_sum_inv_primesCongrOne_sub_le`):

1. **Congruence divisibility obstruction**: if a prime `q ≡ 1 [MOD p]` divides `n`, then `p ∣ n.totient`; consequently every positive integer `n ≤ N` with `¬ p ∣ n.totient` is free of prime factors in `Nat.primesCongrOne p z`.
2. **Sieve axiom `(A₂)` for `Nat.primesCongrOne p z`**: using two-parameter polynomial-log Siegel–Walfisz (`Chebyshev.exists_siegel_walfisz_thetaIntMod`) and Abel summation with weight `1 / k`, verifies `Nat.SatisfiesSieveAxiomA2` of dimension `1 / (p - 1 : ℝ)` for the excluded set of primes up to `z` not congruent to `1` modulo `p`.
3. **Unconditional Fundamental Lemma bounds**: obtains `Nat.exists_card_filter_not_dvd_totient_le`, `# {1 ≤ n ≤ N : ¬ p ∣ n.totient} ≤ C * N / (Real.log N) ^ (1 / (p - 1 : ℝ))` for every prime `p ≥ 3`, together with the primorial corollary `Nat.exists_card_filter_not_primorial_dvd_totient_le` and concrete separation witnesses.

**Main declarations**

- `Nat.nonCongrOnePrimes`: primes `q ≤ ⌊z⌋₊` not congruent to `1` modulo `p`.
- `Nat.dvd_totient_of_prime_dvd_of_modEq_one`, `Nat.gcd_siftingPrimeProd_nonCongrOnePrimes_eq_one_of_not_dvd_totient`, `Nat.card_filter_not_dvd_totient_le_siftedSeqSum`: congruence obstruction and sieve majorization.
- `Nat.exists_satisfiesSieveAxiomA2_nonCongrOnePrimes`: Siegel–Walfisz verification of axiom `(A₂)` for primes congruent to `1` modulo `p`.
- `Nat.exists_card_filter_not_dvd_totient_le`, `Nat.card_filter_not_two_dvd_totient_le`, `Nat.exists_card_filter_not_primorial_dvd_totient_le`: unconditional power-logarithmic upper bounds for `p ∤ φ(n)` and `M# ∤ φ(n)`.
- `Nat.three_dvd_totient_twentyOne`, `Nat.not_three_dvd_totient_three`, `Nat.exists_card_filter_not_dvd_totient_pos`: concrete congruence and non-vacuity witnesses.

**Sources**: [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Pomerance 1980](https://doi.org/10.1112/s0025579300009967), *Popular values of Euler's function*; [Iwaniec 1980](https://doi.org/10.4064/aa-36-2-171-202), *Rosser's sieve*


### Divisibility Counts and the Turán--Kubilius Inequality in Arithmetic Progressions

`PaperLib.NumberTheory.Sieve.TuranKubilius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/TuranKubilius.lean) · 30 public theorems · 6 definitions · 534 lines

This module establishes divisibility residue characterizations and cardinality bounds along coprime arithmetic progressions $Q n + a$ for $n \in [1, M]$, and proves the second-moment ($L^2$ variance), first-moment ($L^1$ concentration), and Chebyshev exceptional-set forms of the Turán--Kubilius inequality for additive prime sums on arithmetic progressions:

- **Progression divisibility residues and finite sets**: `Nat.divisibilityResidue`, `Nat.residueFinset`, and `Nat.progressionDivisibleFinset`, with unique residue characterization `Nat.existsUnique_divisibilityResidue` and integer/real discrepancy bounds `Nat.div_le_card_progressionDivisibleFinset`, `Nat.card_progressionDivisibleFinset_le_div_add_one_nat`, and `Nat.abs_card_progressionDivisibleFinset_sub_div_le_one`.
- **Additive progression prime sums and Turán--Kubilius concentration**: `Nat.progressionAdditiveSum`, `Nat.progressionPrimeMean`, and `Nat.centeredDivisibilityIndicator`, culminating in the second-moment inequality `Nat.sum_norm_progressionAdditiveSum_sub_sq_le`, the $L^1$ bound `Nat.sum_norm_progressionAdditiveSum_sub_le`, and the `Nat.exceptionalSet` concentration bound `Nat.mul_card_exceptionalSet_norm_progressionAdditiveSum_sub_le`.

**Main declarations**

- `Nat.divisibilityResidue`, `Nat.residueFinset`, `Nat.progressionDivisibleFinset`
- `Nat.existsUnique_divisibilityResidue`, `Nat.div_le_card_progressionDivisibleFinset`, `Nat.card_progressionDivisibleFinset_le_div_add_one_nat`, `Nat.abs_card_progressionDivisibleFinset_sub_div_le_one`
- `Nat.progressionAdditiveSum`, `Nat.progressionPrimeMean`, `Nat.centeredDivisibilityIndicator`
- `Nat.sum_norm_progressionAdditiveSum_sub_sq_le`, `Nat.sum_norm_progressionAdditiveSum_sub_le`, `Nat.mul_card_exceptionalSet_norm_progressionAdditiveSum_sub_le`

**Sources**: [Elliott 1979](https://doi.org/10.1007/978-1-4612-9989-9), *Probabilistic Number Theory I*; [Kubilius 1964](https://doi.org/10.1090/mmono/011), *Probabilistic Methods in the Theory of Numbers*; [Turán 1934](https://doi.org/10.1112/jlms/s1-9.4.274), *On a Theorem of Hardy and Ramanujan*; [Elliott 1980](https://doi.org/10.1007/978-1-4612-9992-9), *Probabilistic Number Theory II: Central Limit Theorems*


### Two-Step Prime Linear-Form Sieve and Convergent Reciprocal Sums

`PaperLib.NumberTheory.Sieve.TwoStepPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/TwoStepPrime.lean) · 42 public theorems · 4 definitions · 986 lines

Unconditional Selberg $g = 2$ upper-bound sieve estimates for $(k, r)$-two-step primes—primes $p$ for which $k p + r > 0$ ($k \ge 1$, $r \ne 0$) is simultaneously prime, including twin primes ($k = 1, r = 2$) and Sophie Germain primes ($k = 2, r = 1$)—together with quantitative $O(1 / \log T)$ reciprocal tail bounds and Brun's convergent reciprocal series theorem.

**Main declarations**

- `Nat.IsTwoStepPrime`, `Nat.twoStepPrimeCount`, `Nat.twoStepSiftingProd`: $(k, r)$-two-step prime predicate, counting function $\pi_{k, r}(y)$, and sifting product $P_{k, r}(z)$
- `BoundingSieve.twoStep`, `BoundingSieve.log_sqrt_add_one_sq_le_totient_ratio_sq_mul_selbergSum_twoStep`: two-step Selberg bounding sieve and quadratic harmonic lower bound on its Selberg sum
- `Nat.twoStepPrimeCount_le`, `Nat.sum_Ioc_twoStepPrime_inv_le`, `Nat.sum_Ioc_zero_twoStepPrime_inv_le`, `Nat.summable_twoStepPrime_inv`: unconditional Brun–Selberg upper bound, reciprocal tail bound, uniform partial-sum bound, and summability

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Selberg 2002](https://doi.org/10.1142/9789812776600_0013), *Lectures on sieves*


### Vaughan Type I/II Character-Sum Bounds via Truncated Perron Integrals

`PaperLib.NumberTheory.Sieve.TypeIIPerron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/TypeIIPerron.lean) · 7 public theorems · 1 definitions · 1,484 lines

This module develops the large-conductor Vaughan Type I/II machinery needed for the full-moduli Bombieri–Vinogradov theorem in `PaperLib.NumberTheory.Sieve.FullBombieriVinogradov`:

- **Logarithmic absorption and primitive-character counts**: `Real.exists_threshold_rpow_log_le` and `Chebyshev.inv_totient_mul_card_primitive_le_one`.
- **Uniform Type I and short Vaughan bounds**: `Chebyshev.norm_psiTwist_sub_vaughanTypeII_le`, bounding the difference between $\psi(y, \chi)$ and Vaughan's bilinear Type II sum uniformly over $2 \le y \le x$ by Pólya–Vinogradov.
- **Truncated Perron separation and dyadic bilinear Large Sieve**: `Chebyshev.integral_inv_norm_ofReal_add_mul_I_le`, `Chebyshev.norm_vaughanTypeII_block_le_perron`, `Chebyshev.sum_dyadic_shell_vaughanTypeII_le`, and `Chebyshev.exists_large_conductor_psiTwist_sup_le`.

**Main declarations**

- `Real.exists_threshold_rpow_log_le`.
- `Chebyshev.inv_totient_mul_card_primitive_le_one`.
- `Chebyshev.norm_psiTwist_sub_vaughanTypeII_le`.
- `Chebyshev.integral_inv_norm_ofReal_add_mul_I_le`.
- `Chebyshev.norm_vaughanTypeII_block_le_perron`.
- `Chebyshev.sum_dyadic_shell_vaughanTypeII_le`.
- `Chebyshev.exists_large_conductor_psiTwist_sup_le`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Vaughan 1980](https://doi.org/10.4064/aa-37-1-111-115), *An elementary method in prime number theory*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Bombieri, Friedlander & Iwaniec 1987](https://doi.org/10.1007/bf01458321), *Primes in arithmetic progressions to large Moduli. II*


### Vaughan's Character-Sum Decomposition and Prime-Modulus Type I Bounds

`PaperLib.NumberTheory.Sieve.VaughanCharacterSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Sieve/VaughanCharacterSum.lean) · 17 public theorems · 1 definitions · 643 lines

Building on `PaperLib.NumberTheory.Analytic.VaughanIdentity`, `PaperLib.NumberTheory.Analytic.PolyaVinogradov`, and `PaperLib.NumberTheory.SmoothNumbers.DivisorTotient`, this module establishes:

- Natural-cutoff support and tail identities for `ArithmeticFunction.vaughanWeightA` and `ArithmeticFunction.vaughanWeightB` together with pointwise Vaughan evaluation for $n > U$.
- Cumulative first and second divisor-moment bounds (`Nat.sum_Icc_card_divisors_le`, `Nat.sum_Icc_card_divisors_sq_le_two_mul`).
- Characterization of primitive Dirichlet characters modulo a prime (`DirichletCharacter.isPrimitive_iff_ne_one_of_prime`) and sharp prime-modulus Pólya–Vinogradov bounds (`DirichletCharacter.norm_sum_Icc_le_sqrt_mul_log_of_prime`, `DirichletCharacter.norm_sum_Icc_log_mul_le_of_prime`).
- Hyperbolic convolution twisting (`ArithmeticFunction.sum_Icc_mul_dirichletCharacter_eq`), Vaughan's short Type I character sum `DirichletCharacter.vaughanTypeISum`, the four-piece twisted von Mangoldt decomposition (`DirichletCharacter.vonMangoldt_sum_eq_vaughan`), and the prime-modulus short Type I bound (`DirichletCharacter.norm_vaughanTypeISum_le_mul_sqrt_mul_log`).

**Main declarations**

- `ArithmeticFunction.vonMangoldt_apply_of_gt`, `ArithmeticFunction.vaughanWeightA_natCast_eq_zero_of_gt`, `ArithmeticFunction.abs_vaughanWeightA_le_log_nat`, `ArithmeticFunction.vaughanWeightB_eq_one_sub`.
- `Nat.sum_Icc_inv_le_one_add_log_two_mul`, `Nat.sum_Icc_card_divisors_le`, `Nat.sum_Icc_card_divisors_sq_le_two_mul`.
- `DirichletCharacter.isPrimitive_iff_ne_one_of_prime`, `DirichletCharacter.norm_sum_Icc_le_sqrt_mul_log_of_prime`, `DirichletCharacter.norm_sum_Icc_log_mul_le_of_prime`.
- `ArithmeticFunction.sum_Icc_mul_dirichletCharacter_eq`, `DirichletCharacter.vaughanTypeISum`, `DirichletCharacter.vonMangoldt_sum_eq_vaughan`, `DirichletCharacter.norm_vaughanTypeISum_le_mul_sqrt_mul_log`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Vaughan 1980](https://doi.org/10.4064/aa-37-1-111-115), *An elementary method in prime number theory*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*


