# Prime Counting

Area `PaperLib.NumberTheory.PrimeCounting` of DeepMind's PaperLib: 13 modules, 269 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChebyshevMertens/AsymptoticBounds` | 7 | Chebyshev Factorial Identity, Non-Asymptotic Prime Bounds, and Mertens Asymptotics |
| `ChebyshevMertensBertrand/ChebyshevBertrandMertens` | 38 | Chebyshev Functions, Bertrand's Postulate, Abel Summation, and Mertens's Theorems |
| `DyadicPrimeCount` | 12 | Explicit Prime Counts in Dyadic Intervals |
| `Explicit/ExplicitPsi` | 34 | Explicit Zero-Free Region, Riemann-von Mangoldt Formula, and Explicit Chebyshev Psi Bounds |
| `Explicit/ExplicitTheta` | 36 | Explicit Conversion Between Chebyshev Psi and Theta Functions |
| `Explicit/ShortIntervalExistence` | 31 | Explicit Short-Interval Prime Existence |
| `ModifiedMertens/Defs` | 41 | Mertens Logarithmic Sums, the Modified Mertens Remainder, and Gronwall's Theorem |
| `ModifiedMertens/MertensThetaTail` | 28 | The Mertens Chebyshev Tail Integral, Concavity Bounds, and Mellin Continuation |
| `ModifiedMertens/NicolasOscillation` | 6 | Nicolas's Oscillation Theorem and Conditional RH Bounds for Modified Mertens Remainders |
| `ModifiedMertens/RobinCriterion` | 8 | Robin's Criterion for the Riemann Hypothesis |
| `ModifiedMertens/SchoenfeldTheta` | 6 | Unconditional Chebyshev Error Bounds and Schoenfeld's Equivalences with the Riemann Hypothesis |
| `NthPrimeAsymptotic` | 5 | Asymptotic Equivalence for the n-th Prime and Primorial Logarithm |
| `SelbergFormulaMertensRem/SelbergMertensExplicit` | 17 | Tatuzawa–Iseki Identity, Selberg's Symmetry Formula, Abel Equivalence, and Explicit Mertens Bounds |

### Chebyshev Factorial Identity, Non-Asymptotic Prime Bounds, and Mertens Asymptotics

`PaperLib.NumberTheory.PrimeCounting.ChebyshevMertens.AsymptoticBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/ChebyshevMertens/AsymptoticBounds.lean) · 7 public theorems · 0 definitions · 603 lines

This module proves prime-counting and Mertens estimates under standard Lean axioms, building on Mathlib's `Chebyshev.theta`, `Chebyshev.psi`, `Nat.primeCounting`, `Nat.primesLE`, and `Nat.factorization_factorial`, together with the explicit Euler-product and Meissel–Mertens estimates from `PaperLib.NumberTheory.EulerProduct`.

**Main results**

- `PaperLib.NumberTheory.PrimeCounting.ChebyshevMertens.log_factorial_eq_sum_chebyshevPsi`: Chebyshev's factorial identity $\log(n!) = \sum_{m=1}^{n} \psi(n/m)$.
- `PaperLib.NumberTheory.PrimeCounting.ChebyshevMertens.chebyshev_psi_twoSidedLinearBounds`: non-asymptotic linear bounds $c_1 x \le \theta(x) \le \psi(x) \le c_2 x$ for $x \ge 2$.
- `PaperLib.NumberTheory.PrimeCounting.ChebyshevMertens.primeCounting_twoSidedBounds`: non-asymptotic bounds $a x / \log x \le \pi(\lfloor x \rfloor) \le b x / \log x$ for $x \ge 2$.
- `PaperLib.NumberTheory.PrimeCounting.ChebyshevMertens.mertens_sumLogPrimeDiv_asymptotic`: $\sum_{p \le \lfloor x \rfloor} (\log p)/p - \log x = O(1)$ as $x \to \infty$.
- `PaperLib.NumberTheory.PrimeCounting.ChebyshevMertens.mertens_sumReciprocalPrime_logLog`: $\sum_{p \le \lfloor x \rfloor} 1/p - \log\log x = O(1)$ as $x \to \infty$.
- `PaperLib.NumberTheory.PrimeCounting.ChebyshevMertens.mertens_prodOneSubInvPrime_twoSidedBounds` and `PaperLib.NumberTheory.PrimeCounting.ChebyshevMertens.mertens_prodOneSubInvPrime_isTheta`: uniform two-sided bounds and $\Theta(1 / \log x)$ order of magnitude for Mertens's third product $\prod_{p \le \lfloor x \rfloor} (1 - 1/p)$.

**Literature-linked results**

- *theorem, close match* — Chebyshev's factorial identity, non-asymptotic prime-counting bounds, and Mertens asymptotic/uniform-order theorems in PrimeCounting.ChebyshevMertens.AsymptoticBounds. (7 declarations; Rosser & Schoenfeld 1962; Montgomery & Vaughan 2006)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Chebyshev Functions, Bertrand's Postulate, Abel Summation, and Mertens's Theorems

`PaperLib.NumberTheory.PrimeCounting.ChebyshevMertensBertrand.ChebyshevBertrandMertens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/ChebyshevMertensBertrand/ChebyshevBertrandMertens.lean) · 38 public theorems · 7 definitions · 1,351 lines

This module develops a unified analytic number theory API for the Chebyshev prime-counting functions `θ(x)` and `ψ(x)`, Legendre–de Polignac's exact factorial identity, the sharp elementary Erdős–Chebyshev upper bound `ψ(x) ≤ (log 4) x` together with two-sided linear bounds, Bertrand's postulate, Abel partial summation for the prime-counting function `π(x)`, and Mertens's first, second, and third theorems.

**Main definitions**

- `PaperLib.NumberTheory.ChebyshevRamanujanRabin.chebyshevTheta`: first Chebyshev function `θ(x)`.
- `PaperLib.NumberTheory.ChebyshevRamanujanRabin.chebyshevPsi`: second Chebyshev function `ψ(x)`.
- `PaperLib.NumberTheory.ChebyshevRamanujanRabin.meisselMertensConst`: the Meissel–Mertens constant `M`.

**Main results**

- `log_factorial_eq_sum_chebyshevPsi` and `log_floor_factorial_eq_sum_chebyshevPsi`: Legendre–de Polignac exact factorial identities for integer and real arguments.
- `chebyshevPsi_le_log_four_mul` and `chebyshev_psi_twoSided_linearBounds`: the sharp Erdős–Chebyshev bound `ψ(x) ≤ (log 4) x` and two-sided linear bounds for `θ` and `ψ`.
- `bertrand_exists_prime` and `primeCounting_two_mul_gt`: Bertrand's postulate.
- `primeCounting_eq_chebyshevTheta_div_log_add_integral` and `primeCounting_twoSided_chebyshevBounds`: Abel partial summation and Chebyshev bounds for `π(x)`.
- `mertensFirst_explicit`, `mertensSecond_explicit`, `mertensFirstSecond_logPrimeSums`, and `mertensThird_prod_tendsto`: Mertens's first, second, and third theorems.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeCounting.ChebyshevMertensBertrand.ChebyshevBertrandMertens (Chebyshev Functions, Bertrand's Postulate, Abel Summation, and Mertens's Theorems). (15 declarations; Rosser & Schoenfeld 1962; Montgomery & Vaughan 2006)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeCounting.ChebyshevMertensBertrand.ChebyshevBertrandMertens (Chebyshev Functions, Bertrand's Postulate, Abel Summation, and Mertens's Theorems). (15 declarations; Rosser & Schoenfeld 1962; Montgomery & Vaughan 2006)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeCounting.ChebyshevMertensBertrand.ChebyshevBertrandMertens (Chebyshev Functions, Bertrand's Postulate, Abel Summation, and Mertens's Theorems). (8 declarations; Rosser & Schoenfeld 1962; Montgomery & Vaughan 2006)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Explicit Prime Counts in Dyadic Intervals

`PaperLib.NumberTheory.PrimeCounting.DyadicPrimeCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/DyadicPrimeCount.lean) · 12 public theorems · 20 definitions · 1,403 lines

This module defines `PaperLib.NumberTheory.dyadicPrimes P`, the finite set of prime numbers in the dyadic interval $(P / 2, P]$, relates its cardinality to the prime-counting difference $\pi(\lfloor P \rfloor) - \pi(\lfloor P / 2 \rfloor)$, and proves Bertrand nonemptiness for $P \ge 4$, the explicit upper bound $\#\{p \text{ prime} : P / 2 < p \le P\} \le \frac{76}{100} \frac{P}{\log P}$ for $P > 2$, and the explicit strict lower bound $\#\{p \text{ prime} : P / 2 < p \le P\} > \frac{2 P}{5 \log(P / 2)}$ for $P \ge 250$.

**Main declarations**

- `PaperLib.NumberTheory.dyadicPrimes`, `PaperLib.NumberTheory.dyadicPrimes_def`, `PaperLib.NumberTheory.mem_dyadicPrimes_iff`, `PaperLib.NumberTheory.dyadicPrimes_eq_empty_of_lt_two`, `PaperLib.NumberTheory.dyadicPrimes_eq_filter_Ioc`, `PaperLib.NumberTheory.dyadicPrimes_eq_of_mem_Ico`, `PaperLib.NumberTheory.card_dyadicPrimes_eq_primeCounting_sub`.
- `PaperLib.NumberTheory.dyadicPrimes_nonempty`, `PaperLib.NumberTheory.exists_prime_Ioc_half`.
- `PaperLib.NumberTheory.card_dyadicPrimes_le`, `PaperLib.NumberTheory.primeCounting_floor_sub_half_le`.
- `PaperLib.NumberTheory.card_dyadicPrimes_gt`, `PaperLib.NumberTheory.primeCounting_floor_sub_half_gt`.

**Literature-linked results**

- *theorem, exact match* — Membership characterization, prime-counting difference identity, Bertrand nonemptiness, and explicit upper and lower bounds on dyadic prime counts. (12 declarations; Friedlander & Iwaniec 2010; Davenport 1980; Apostol 1976; Rosser & Schoenfeld 1962)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*


### Explicit Zero-Free Region, Riemann-von Mangoldt Formula, and Explicit Chebyshev Psi Bounds

`PaperLib.NumberTheory.PrimeCounting.Explicit.ExplicitPsi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/Explicit/ExplicitPsi.lean) · 34 public theorems · 6 definitions · 1,028 lines

This module develops explicit analytic bounds for the Chebyshev function `Chebyshev.psi`:

1. The trigonometric 3-4-1 inequality for `-ζ'/ζ`, explicit zero-free region framework, and explicit Riemann-von Mangoldt zero-counting bounds `N(T)` with dyadic tail sums.
2. The first-order smoothed Chebyshev function `ψ₁(x) = ∫₀ˣ ψ(t) dt`, its exact von Mangoldt representation, smoothing-window transfer inequalities, and explicit Perron zero-sum tail estimates.
3. Explicit bounds of the form `|ψ(x) - x| ≤ ε x / (log x)^k` on explicit ranges, together with explicit comparison bounds between `ψ(x)` and `θ(x)`.

**Public declarations** (extracted from source; the module docstring lists none)

`three_four_one_neg_logDeriv_riemannZeta_nonneg`, `ZeroFreeRegion`, `zeroFree_of_logDeriv_bounds`, `zeroCount`, `rvmMain`, `abs_zeroCount_sub_rvmMain_le`, `zeroCount_unit_interval_le`, `dyadic_zeroCount_inv_sq_sum_le`, `psi1`, `psi1_eq_sum_vonMangoldt`, `abs_psi_sub_self_le_two_sqrt_of_psi1_bound`, `smoothedPerronThreshold`, `abs_psi_sub_self_exp_bound_of_smoothed_perron`, `explicitLogPowThreshold`, `abs_psi_sub_self_le_div_log_pow_of_exp_bound`, `abs_psi_sub_self_le_div_log_pow_of_smoothed_perron`, `psi_sub_theta_le_sqrt_mul_log_sq`, `abs_theta_sub_self_le_of_psi_bound`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Explicit Conversion Between Chebyshev Psi and Theta Functions

`PaperLib.NumberTheory.PrimeCounting.Explicit.ExplicitTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/Explicit/ExplicitTheta.lean) · 36 public theorems · 3 definitions · 628 lines

This module formalizes explicit upper and lower bounds for the difference `Chebyshev.psi x - Chebyshev.theta x` and the resulting explicit conversion theorems from bounds on `Chebyshev.psi x - x` to bounds on `Chebyshev.theta x - x`, including:

1. Exact prime-power decomposition of `ψ(x) - θ(x)` and sharp explicit upper and lower bounds in terms of `√x`, `x^(1/3)`, and `x^(1/5)` for `x ≥ x₀`.
2. Sharp explicit bounds on `|θ(x) - x|` of the form `ε' * x / (log x)^k` derived from linear, log-power, and exponential bounds on `|ψ(x) - x|`.
3. Explicit upper bounds of the form `θ(x) < x + c * √x` and `θ(x) ≤ x + c * √x` exploiting the positive lower bound on `ψ(x) - θ(x)`.

**Public declarations** (extracted from source; the module docstring lists none)

`psi_sub_theta_eq_sum_theta`, `explicitPsiSubThetaConst`, `psi_sub_theta_le_of_psi_upper`, `psi_sub_theta_le_explicitConst_mul_sqrt`, `psi_sub_theta_le_two_term_of_psi_upper`, `psi_sub_theta_le_unconditional`, `psi_sub_theta_le_explicit_mul_sqrt`, `psi_sub_theta_ge_sqrt_of_psi_lower`, `psi_sub_theta_ge_two_term_of_psi_lower`, `psi_sub_theta_ge_unconditional`, `thetaLogPowEps`, `abs_theta_sub_self_le_div_log_pow_of_psi_and_diff`, `abs_theta_sub_self_le_div_log_pow_of_psi_upper_and_bound`, `abs_theta_sub_self_le_div_log_pow_of_psi_bound`, `abs_theta_sub_self_le_div_log_pow_of_le`, `expToLogPowThreshold`, `abs_theta_sub_self_le_div_log_pow_of_exp_bound_and_diff`, `abs_theta_sub_self_le_div_log_pow_of_exp_bound`, `theta_lt_self_of_psi_sub_self_lt_psi_sqrt`, `theta_le_add_sqrt_of_psi_bounds`, `theta_lt_add_sqrt_of_psi_bounds`, `theta_lt_add_sqrt_of_psi_bounds_cbrt`, `theta_lt_add_two_thirds_sqrt_of_psi_bounds`, `theta_lt_add_two_thirds_sqrt_of_psi_bounds_cbrt`, `theta_le_add_sqrt_of_psi_upper_unconditional`

**Sources**: [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


### Explicit Short-Interval Prime Existence

`PaperLib.NumberTheory.PrimeCounting.Explicit.ShortIntervalExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/Explicit/ShortIntervalExistence.lean) · 31 public theorems · 1 definitions · 612 lines

This module formalizes explicit short-interval prime existence theorems derived from explicit bounds on Chebyshev's functions `θ(x)` and `ψ(x)`, together with a finite-range prime-chain framework for closing asymptotic thresholds down to small `x ≥ 1`.

**Main Results**

- `exists_prime_Ioc_of_theta_lt`: Any strict increase `θ(x) < θ(y)` yields a prime in `(x, y]`.
- `exists_prime_short_interval_of_theta_asymmetric`, `exists_prime_short_interval_of_theta_bound`: Explicit bounds on `θ(t) - t` of order `ε * t / (log t) ^ k` yield a prime in `(x, x + x / (c * (log x) ^ k)]` for all `x ≥ x₀`.
- `exists_prime_short_interval_of_psi_bound`, `exists_prime_short_interval_of_psi_exp_bound`: Direct bridges from explicit `ψ(x)` bounds via `ExplicitTheta`.
- `exists_prime_Ioc_of_isPrimeStepChain`, `exists_prime_Ioc_close_to_one_of_bertrand_and_chain`, `exists_prime_short_interval_all_gt_one_of_theta_and_chain`, `exists_prime_short_interval_all_ge_one_with_cushion`: Finite-range prime-chain verification closing asymptotic thresholds down to `x ≥ 1`.

**Sources**: [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


### Mertens Logarithmic Sums, the Modified Mertens Remainder, and Gronwall's Theorem

`PaperLib.NumberTheory.PrimeCounting.ModifiedMertens.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/ModifiedMertens/Defs.lean) · 41 public theorems · 5 definitions · 1,030 lines

Flags: states conjecture(s)

This module develops the foundational analytic and multiplicative definitions and unconditional theorems connecting prime Euler sums, Chebyshev's first function $\theta(x)$, the Meissel–Mertens constant $B_1$, the Gronwall–Robin quotient $G(n) = \sigma_1(n) / (n \log\log n)$, Ramanujan's asymptotic inequality, and Robin's explicit inequality:

- domain positivity (`1 < Chebyshev.theta x` and `0 < Real.log (Chebyshev.theta x)` for $x \ge 3$) and prime-interval step constancy of `Chebyshev.theta` on $[p_k, p_{k+1})$;
- the Mertens logarithmic sum `PaperLib.EulerProduct.mertensLogSum` ($S(x) = \sum_{p \le \lfloor x \rfloor} \log(p / (p - 1))$), the classical remainder `PaperLib.EulerProduct.mertensLogRem` ($R(x) = S(x) - \log\log x - \gamma$), and Nicolas's modified Mertens remainder `PaperLib.EulerProduct.modifiedMertensRem` ($Q(x) = S(x) - \log\log\theta(x) - \gamma$);
- step constancy on $[p_k, p_{k+1})$, prime-enumerated sum formulas via `Nat.nth Nat.Prime`, exact identities and explicit tail bounds linking `PaperLib.EulerProduct.mertensLogSum` to `EulerProduct.mertensSecondSum` and `EulerProduct.meisselMertensConstant`, the $O(1 / \log x)$ bound on `PaperLib.EulerProduct.mertensLogRem`, the limits $R(x) \to 0$ and $Q(x) \to 0$ as $x \to \infty$, and the prime-indexed Meissel–Mertens limit $\sum_{j=0}^k 1 / p_j - \log\log\theta(p_k) \to B_1$;
- canonical open-conjecture predicates `PaperLib.Nat.RamanujanInequality` and `PaperLib.Nat.RobinInequality` with unfolding lemmas and the implication `PaperLib.Nat.RobinInequality.ramanujanInequality`;
- Gronwall's theorem (1913) $\limsup_{n \to \infty} G(n) = e^\gamma$, proved unconditionally under standard Lean axioms via eventual upper bounds and `Nat.lcmUpto` lower-limit witnesses.

**Main definitions**

- `PaperLib.EulerProduct.mertensLogSum`, `PaperLib.EulerProduct.mertensLogRem`, `PaperLib.EulerProduct.modifiedMertensRem`: the Mertens logarithmic sum $S(x)$, the classical remainder $R(x)$, and the modified Mertens remainder $Q(x)$.
- `PaperLib.Nat.RamanujanInequality`, `PaperLib.Nat.RobinInequality`: canonical open-conjecture predicates for Ramanujan's asymptotic inequality and Robin's explicit inequality.

**Main results**

- `PaperLib.Chebyshev.theta_three`, `PaperLib.Chebyshev.one_lt_theta_of_three_le`, `PaperLib.Chebyshev.log_theta_pos_of_three_le`, `PaperLib.Chebyshev.theta_eq_of_mem_Ico_nth_prime`: domain positivity and step constancy for $\theta(x)$.
- `PaperLib.EulerProduct.mertensLogSum_eq_neg_log_mertensGenProd_one`, `PaperLib.EulerProduct.exp_mertensLogSum`, `PaperLib.EulerProduct.mertensLogSum_eq_of_mem_Ico_nth_prime`, `PaperLib.EulerProduct.modifiedMertensRem_eq_of_mem_Ico_nth_prime`, `PaperLib.EulerProduct.mertensLogSum_nth_prime`, `PaperLib.EulerProduct.mertensSecondSum_nth_prime`: Euler product bridge, step constancy, and prime-indexed sums.
- `PaperLib.EulerProduct.mertensLogSum_eq_mertensSecondSum_add_sum_primeLogDefect`, `PaperLib.EulerProduct.summable_primeLogDefect_gt`, `PaperLib.EulerProduct.mertensLogSum_sub_mertensSecondSum_eq_sub_tsum_gt`, `PaperLib.EulerProduct.tsum_primeLogDefect_gt_nonneg`, `PaperLib.EulerProduct.tsum_primeLogDefect_gt_le`, `PaperLib.EulerProduct.abs_sum_one_div_add_log_one_sub_nth_prime_sub_le`, `PaperLib.EulerProduct.exists_abs_mertensLogRem_le`, `PaperLib.EulerProduct.tendsto_mertensLogRem_atTop`, `PaperLib.EulerProduct.tendsto_modifiedMertensRem_atTop`, `PaperLib.EulerProduct.tendsto_sum_one_div_nth_prime_sub_log_log_theta`: Meissel–Mertens bridge, tail estimates, and remainder limits.
- `PaperLib.Nat.RobinInequality.ramanujanInequality`, `PaperLib.Nat.eventually_robinQuotient_lt_add`, `PaperLib.Nat.tendsto_robinQuotient_lcmUpto`, `PaperLib.Nat.frequently_gt_sub_robinQuotient`, `PaperLib.Nat.isBoundedUnder_le_robinQuotient`, `PaperLib.Nat.isCoboundedUnder_le_robinQuotient`, `PaperLib.Nat.limsup_robinQuotient_eq_exp_eulerMascheroni`: Gronwall's upper-limit theorem.

**Literature-linked results**

- *conjecture, exact match* — Formal statement of Ramanujan's open divisor-sum inequality for sufficiently large integers. (1 declaration; Ramanujan 1915; Choie, Lichiardopol, Moree & Solé 2008)
- *conjecture, exact match* — Formal statement of Robin's open inequality bounding the Gronwall-Robin quotient above 5040. (1 declaration; Choie, Lichiardopol, Moree & Solé 2008; Lagarias 2002)

**Sources**: [Mertens 1874](https://doi.org/10.1515/crll.1874.78.46), *Ein Beitrag zur analytischen Zahlentheorie*; [Gronwall 1913](https://doi.org/10.1090/s0002-9947-1913-1500940-6), *Some Asymptotic Expressions in the Theory of Numbers*; [Choie, Lichiardopol, Moree & Solé 2008](https://doi.org/10.5802/jtnb.591), *On Robin’s criterion for the Riemann hypothesis*; [Ramanujan 1915](https://doi.org/10.1112/plms/s2_14.1.347), *Highly Composite Numbers*; [Lagarias 2002](https://doi.org/10.1080/00029890.2002.11919883), *An Elementary Problem Equivalent to the Riemann Hypothesis*; [Robin 1983](https://doi.org/10.4064/aa-42-4-367-389), *Estimation de la fonction de Tchebychef θ sur le k-ième nombre premier et grandes valeurs de la fonction ω(n) nombre de diviseurs premiers de n*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*


### The Mertens Chebyshev Tail Integral, Concavity Bounds, and Mellin Continuation

`PaperLib.NumberTheory.PrimeCounting.ModifiedMertens.MertensThetaTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/ModifiedMertens/MertensThetaTail.lean) · 28 public theorems · 7 definitions · 1,469 lines

This module defines the Chebyshev tail integral $$H(x) = \int_x^\infty (\theta(t) - t)\,\frac{\log t + 1}{t^2 (\log t)^2}\,dt,$$ establishes its integrability, continuity, decay, boundedness, exact Stieltjes–Abel identities relating $H(x)$ to `PaperLib.EulerProduct.mertensLogRem` ($R(x)$) and `PaperLib.EulerProduct.modifiedMertensRem` ($Q(x)$), and strict concavity lower and quantitative upper bounds for $\log\log$. It develops the Mellin transform theory of $H(x)$: the Mellin kernels `tailMellinK`, `tailMellinK₁`, `thetaMellinA`, `psiCompactMellin`, `psiSubThetaMellin`, and `thetaMellinM`, their differentiation identities, the identity `thetaMellinA = thetaMellinM` via $\zeta_1(w) = (w - 1)\zeta(w)$, and the analytic continuation of the removable-singularity quotient $s \mapsto (H(x_1) - x_1^s K(x_1, s)) / s$ across $s = 0$ down to any $\sigma_1 \in (-1/2, 0)$.

**Main declarations**

- Tail integral and basic regularity (`namespace PaperLib.EulerProduct`): `PaperLib.EulerProduct.mertensThetaTail`, `PaperLib.EulerProduct.mertensThetaTail_def`, `PaperLib.EulerProduct.integrableOn_mertensThetaTail`, `PaperLib.EulerProduct.mertensThetaTail_eq_sub_intervalIntegral`, `PaperLib.EulerProduct.continuousOn_mertensThetaTail`, `PaperLib.EulerProduct.tendsto_mertensThetaTail_atTop`, `PaperLib.EulerProduct.exists_abs_mertensThetaTail_le`.
- Stieltjes–Abel and concavity identities (`namespace PaperLib.EulerProduct`): `PaperLib.EulerProduct.mertensLogRem_eq_sub_mertensThetaTail`, `PaperLib.EulerProduct.modifiedMertensRem_eq_neg_mertensThetaTail_sub_add`, `PaperLib.EulerProduct.log_log_sub_le_div_mul_log`, `PaperLib.EulerProduct.concavity_error_nonneg`, `PaperLib.EulerProduct.modifiedMertensRem_ge_neg_mertensThetaTail_sub`, `PaperLib.EulerProduct.concavity_error_le_general`, `PaperLib.EulerProduct.concavity_error_le_of_le`.
- Mellin transforms and analytic continuation (`namespace PaperLib.EulerProduct`): `PaperLib.EulerProduct.tailMellinK`, `PaperLib.EulerProduct.tailMellinK_def`, `PaperLib.EulerProduct.tailMellinK₁`, `PaperLib.EulerProduct.tailMellinK₁_def`, `PaperLib.EulerProduct.thetaMellinA`, `PaperLib.EulerProduct.thetaMellinA_def`, `PaperLib.EulerProduct.psiCompactMellin`, `PaperLib.EulerProduct.psiCompactMellin_def`, `PaperLib.EulerProduct.psiSubThetaMellin`, `PaperLib.EulerProduct.psiSubThetaMellin_def`, `PaperLib.EulerProduct.thetaMellinM`, `PaperLib.EulerProduct.thetaMellinM_def`, `PaperLib.EulerProduct.hasDerivAt_tailMellinK`, `PaperLib.EulerProduct.hasDerivAt_tailMellinK₁`, `PaperLib.EulerProduct.differentiableAt_thetaMellinA`, `PaperLib.EulerProduct.tendsto_tailMellinK_nhdsGT_zero`, `PaperLib.EulerProduct.differentiable_psiCompactMellin`, `PaperLib.EulerProduct.differentiableOn_psiSubThetaMellin`, `PaperLib.EulerProduct.thetaMellinA_eq_thetaMellinM`, `PaperLib.EulerProduct.exists_analytic_quotient_tailMellinK`.

**Sources**: [Nicolas 1983](https://doi.org/10.1016/0022-314x(83)90055-0), *Petites valeurs de la fonction d'Euler*; [Nicolas 2012](https://doi.org/10.4064/aa155-3-7), *Small values of the Euler function and the Riemann hypothesis*; [Mertens 1874](https://doi.org/10.1515/crll.1874.78.46), *Ein Beitrag zur analytischen Zahlentheorie*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*


### Nicolas's Oscillation Theorem and Conditional RH Bounds for Modified Mertens Remainders

`PaperLib.NumberTheory.PrimeCounting.ModifiedMertens.NicolasOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/ModifiedMertens/NicolasOscillation.lean) · 6 public theorems · 0 definitions · 1,480 lines

This module proves the unconditional two-sided $\Omega_\pm$-oscillation of both the Chebyshev tail integral `PaperLib.EulerProduct.mertensThetaTail` ($H(x)$) and Nicolas's modified Mertens remainder `PaperLib.EulerProduct.modifiedMertensRem` ($Q(x)$) whenever `RiemannHypothesis` fails, together with sharp conditional upper bounds on $R(x) - Q(x)$, $Q(x)$, and $R(x)$ under `RiemannHypothesis`.

**Main declarations**

- `PaperLib.EulerProduct.exists_mertensThetaTail_oscillation_of_not_rh`
- `PaperLib.EulerProduct.exists_modifiedMertensRem_oscillation_of_not_rh`
- `PaperLib.EulerProduct.exists_abs_mertensLogRem_sub_modifiedMertensRem_lt_of_rh`
- `PaperLib.EulerProduct.exists_abs_modifiedMertensRem_lt_of_rh`
- `PaperLib.EulerProduct.exists_abs_mertensLogRem_lt_of_rh`
- `PaperLib.EulerProduct.exists_abs_modifiedMertensRem_lt_rpow_of_rh`

**Sources**: [Nicolas 1983](https://doi.org/10.1016/0022-314x(83)90055-0), *Petites valeurs de la fonction d'Euler*; [Nicolas 2012](https://doi.org/10.4064/aa155-3-7), *Small values of the Euler function and the Riemann hypothesis*; [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*


### Robin's Criterion for the Riemann Hypothesis

`PaperLib.NumberTheory.PrimeCounting.ModifiedMertens.RobinCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/ModifiedMertens/RobinCriterion.lean) · 8 public theorems · 0 definitions · 204 lines

Flags: 4 results depend on megatheorems

This module establishes unconditional base cases and sharpness results for Robin's inequality $G(n) = \sigma_1(n) / (n \log\log n) < e^\gamma$ ($n > 5040$) under standard Lean axioms, derives Robin's 1984 forward criterion (`RiemannHypothesis → PaperLib.Nat.RobinInequality`) as `PaperLib.Nat.robinInequality_of_rh` from the canonical pillar `PaperLib.Nat.robin_divisor_sum_inequality`, and deduces its standard pointwise, multiplicative, and asymptotic corollaries:

1. **Unconditional base cases and sharpness witnesses** (proved under standard Lean axioms, zero megatheorem axioms):
- the concrete threshold witness $G(5041) < e^\gamma$ via $5041 = 71^2$;
- the infinite prime family $G(p) < e^\gamma$ for every prime $p \ge 23$;
- sharpness of the strict threshold $5040 < n$ via $e^\gamma < G(5040)$;
- sharpness of the constant $e^\gamma$ via Gronwall's lower oscillation theorem.
2. **Robin's criterion wrapper (`@[megatheorem_corollary]`)**: `PaperLib.Nat.robinInequality_of_rh`, asserting `RiemannHypothesis → PaperLib.Nat.RobinInequality` directly from the canonical pillar `PaperLib.Nat.robin_divisor_sum_inequality` (G. Robin, *Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann*, J. Math. Pures Appl. (9) **63** (1984), no. 2, 187–213, Théorème 1).
3. **Standard corollaries** (tagged `@[megatheorem_corollary]`): the pointwise quotient bound $G(n) < e^\gamma$ for $n > 5040$, the multiplicative divisor-sum bound $\sigma_1(n) < e^\gamma n \log\log n$ for $n > 5040$, and Ramanujan's asymptotic inequality `PaperLib.Nat.RamanujanInequality` under the Riemann Hypothesis.

**Main results**

- Unconditional base cases & sharpness (`namespace PaperLib.Nat`): `PaperLib.Nat.robinQuotient_5041_lt_exp_eulerMascheroni`, `PaperLib.Nat.robinQuotient_lt_exp_eulerMascheroni_of_prime`, `PaperLib.Nat.not_forall_ge_5040_robinQuotient_lt`, `PaperLib.Nat.not_exists_forall_robinQuotient_lt_of_lt_exp_eulerMascheroni`.
- Robin's criterion & corollaries (`namespace PaperLib.Nat`): `PaperLib.Nat.robinInequality_of_rh`, `PaperLib.Nat.robinQuotient_lt_exp_eulerMascheroni_of_rh`, `PaperLib.Nat.sigma_one_lt_exp_eulerMascheroni_mul_of_rh`, `PaperLib.Nat.ramanujanInequality_of_riemannHypothesis_via_robin`.

**Sources**: [Choie, Lichiardopol, Moree & Solé 2008](https://doi.org/10.5802/jtnb.591), *On Robin’s criterion for the Riemann hypothesis*; [Lagarias 2002](https://doi.org/10.1080/00029890.2002.11919883), *An Elementary Problem Equivalent to the Riemann Hypothesis*; [Ramanujan 1915](https://doi.org/10.1112/plms/s2_14.1.347), *Highly Composite Numbers*; [Gronwall 1913](https://doi.org/10.1090/s0002-9947-1913-1500940-6), *Some Asymptotic Expressions in the Theory of Numbers*; [Robin 1983](https://doi.org/10.4064/aa-42-4-367-389), *Estimation de la fonction de Tchebychef θ sur le k-ième nombre premier et grandes valeurs de la fonction ω(n) nombre de diviseurs premiers de n*


### Unconditional Chebyshev Error Bounds and Schoenfeld's Equivalences with the Riemann Hypothesis

`PaperLib.NumberTheory.PrimeCounting.ModifiedMertens.SchoenfeldTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/ModifiedMertens/SchoenfeldTheta.lean) · 6 public theorems · 0 definitions · 946 lines

This module establishes unconditional logarithmic-saving bounds for Chebyshev's first function $\theta(x)$ and consecutive prime gaps $p_{k+1} - p_k$, together with Schoenfeld's two classical characterizations of `RiemannHypothesis` in terms of the prime-counting error $|\theta(x) - x|$:

1. **Unconditional Chebyshev and prime-gap bounds**:
- $|\theta(x) - x| < C_0 x / \log x$ for all $x > 1$;
- $p_{k+1} - p_k < C_1 p_k / \log p_k$ for all $k \in \mathbb{N}$.
2. **Schoenfeld's characterizations of the Riemann Hypothesis**:
- `RiemannHypothesis` holds if and only if for every $\varepsilon > 0$ there exists $C > 0$ such that $|\theta(x) - x| < C x^{1/2 + \varepsilon}$ for all $x > 1$;
- `RiemannHypothesis` holds if and only if there exists $X_0 > 0$ such that $|\theta(x) - x| < \sqrt{x} (\log x)^2 / (8\pi)$ for all $x > X_0$.

**Main declarations**

- `PaperLib.Chebyshev.exists_abs_theta_sub_self_lt_div_log`
- `PaperLib.Nat.exists_nth_prime_succ_sub_lt_div_log`
- `PaperLib.Chebyshev.exists_abs_theta_sub_lt_sqrt_mul_log_sq_div_eight_pi_of_rh`
- `PaperLib.Chebyshev.exists_abs_theta_sub_lt_rpow_of_rh`
- `PaperLib.Chebyshev.riemannHypothesis_iff_forall_abs_theta_sub_lt_rpow`
- `PaperLib.Chebyshev.riemannHypothesis_iff_exists_abs_theta_sub_lt_sqrt_mul_log_sq_div_eight_pi`

**Sources**: [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Schoenfeld 1976](https://doi.org/10.1090/s0025-5718-1976-0457374-x), *Sharper bounds for the Chebyshev functions theta(x) and psi(x). II*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Asymptotic Equivalence for the n-th Prime and Primorial Logarithm

`PaperLib.NumberTheory.PrimeCounting.NthPrimeAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/NthPrimeAsymptotic.lean) · 5 public theorems · 0 definitions · 211 lines

This module relates the zero-indexed primorial product `Nat.primorialProd` to `primorial` and Chebyshev's first prime-counting function `Chebyshev.theta` at the $k$-th prime, and deduces the Prime Number Theorem asymptotic equivalences $p_k \sim k \log k$ (for both one-indexed and zero-indexed prime enumerations) and $\log P_k \sim k \log k$ as $k \to \infty$.

**Main declarations**

- `PaperLib.Nat.primorialProd_eq_primorial_nth`: identity `Nat.primorialProd k = primorial (Nat.nth Nat.Prime (k - 1))` for $1 \le k$.
- `PaperLib.Nat.log_primorialProd_eq_theta_nth`: logarithmic identity `Real.log (Nat.primorialProd k : ℝ) = Chebyshev.theta (Nat.nth Nat.Prime (k - 1) : ℝ)` for $1 \le k$.
- `PaperLib.Nat.nth_prime_isEquivalent_mul_log`: asymptotic equivalence `Nat.nth Nat.Prime (k - 1) ~ k * Real.log k` as $k \to \infty$.
- `PaperLib.Nat.nth_prime_zero_indexed_isEquivalent_mul_log`: asymptotic equivalence `Nat.nth Nat.Prime k ~ k * Real.log k` as $k \to \infty$.
- `PaperLib.Nat.log_primorialProd_isEquivalent_mul_log`: asymptotic equivalence `Real.log (Nat.primorialProd k) ~ k * Real.log k` as $k \to \infty$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeCounting.NthPrimeAsymptotic (Asymptotic Equivalence for the n-th Prime and Primorial Logarithm). (5 declarations; Rosser & Schoenfeld 1962; Montgomery & Vaughan 2006)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Tatuzawa–Iseki Identity, Selberg's Symmetry Formula, Abel Equivalence, and Explicit Mertens Bounds

`PaperLib.NumberTheory.PrimeCounting.SelbergFormulaMertensRem.SelbergMertensExplicit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeCounting/SelbergFormulaMertensRem/SelbergMertensExplicit.lean) · 17 public theorems · 0 definitions · 1,387 lines

Elementary prime number theory results:

1. Tatuzawa–Iseki Möbius inversion (`vonMangoldt_eq_sum_divisors_moebius_log`, `tatuzawaIseki_mobiusLogIdentity_inversion`, `tatuzawaIseki_mobiusLogIdentity_Ioc`, `tatuzawaIseki_mobiusLogIdentity_const_example`).
2. Selberg's fundamental symmetry formula (`selbergAsymptoticFormula_vonMangoldtLog_exact`, `selbergAsymptoticFormula_vonMangoldtLog_isBigO`, `selbergAsymptoticFormula_vonMangoldtLog_iff_selbergLambdaTwo`, `selbergAsymptoticFormula_chebyshevTheta_isBigO`).
3. Abel partial-summation equivalence (`abelSummation_primeCount_isEquiv_iff_theta`, `theta_isEquiv_id_iff_psi_isEquiv_id`, `primeCounting_theta_psi_abelEquivalence`).
4. Explicit uniform error bounds for Mertens's three theorems (`mertensFirst_explicit_uniformBound`, `mertensFirst_isBigO`, `mertensSecond_explicit_uniformBound`, `meisselMertensConstant_eq_gamma_add_tsum`, `mertensThird_explicit_uniformBound`, `mertensThreeTheorems_meisselMertensConst_conv`).

**Public declarations** (extracted from source; the module docstring lists none)

`vonMangoldt_eq_sum_divisors_moebius_log`, `tatuzawaIseki_mobiusLogIdentity_inversion`, `tatuzawaIseki_mobiusLogIdentity_Ioc`, `tatuzawaIseki_mobiusLogIdentity_const_example`, `selbergAsymptoticFormula_vonMangoldtLog_exact`, `selbergAsymptoticFormula_vonMangoldtLog_isBigO`, `selbergAsymptoticFormula_vonMangoldtLog_iff_selbergLambdaTwo`, `selbergAsymptoticFormula_chebyshevTheta_isBigO`, `abelSummation_primeCount_isEquiv_iff_theta`, `theta_isEquiv_id_iff_psi_isEquiv_id`, `primeCounting_theta_psi_abelEquivalence`, `mertensFirst_explicit_uniformBound`, `mertensFirst_isBigO`, `mertensSecond_explicit_uniformBound`, `meisselMertensConstant_eq_gamma_add_tsum`, `mertensThird_explicit_uniformBound`, `mertensThreeTheorems_meisselMertensConst_conv`

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeCounting.SelbergFormulaMertensRem.SelbergMertensExplicit (Tatuzawa–Iseki Identity, Selberg's Symmetry Formula, Abel Equivalence, and Explicit Mertens Bounds). (14 declarations; Selberg 1949; Rosser & Schoenfeld 1962; Montgomery & Vaughan 2006)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeCounting.SelbergFormulaMertensRem.SelbergMertensExplicit (Tatuzawa–Iseki Identity, Selberg's Symmetry Formula, Abel Equivalence, and Explicit Mertens Bounds). (3 declarations; Selberg 1949; Rosser & Schoenfeld 1962; Montgomery & Vaughan 2006)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Selberg 1949](https://doi.org/10.2307/1969455), *An Elementary Proof of the Prime-Number Theorem*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


