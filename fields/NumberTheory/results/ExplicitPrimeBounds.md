# Explicit Prime Bounds

Area `PaperLib.NumberTheory.ExplicitPrimeBounds` of DeepMind's PaperLib: 13 modules, 111 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChebyshevDiff` | 15 | Sharp Explicit Bounds for $\psi(x) - \vartheta(x)$ and Prime-Counting Bridges |
| `GreedyPrimeSieve` | 1 | Greedy Sieve Construction of Prime-Free Blocks |
| `Hanson` | 9 | Hanson's Bound, Rosser–Schoenfeld Prime-Counting Upper Bound, and $n$-th Prime Upper Bound |
| `HeathBrownConjecture` | 6 | Heath-Brown's Conjecture on the Least Prime in an Arithmetic Progression |
| `Mertens` | 17 | Mertens' First Sum and the Prime-Power Logarithmic Defect |
| `MertensProductUpper` | 1 | Explicit Upper Bound for Mertens' Product |
| `Nagura` | 4 | Nagura's Theorem: Primes in $(x, \frac{3}{2} x)$ |
| `Pocklington` | 17 | Pocklington's Primality Theorem and Recursive Primality Certificates |
| `PrimeFreeBlocks` | 1 | Existence of Prime-Free Dyadic Blocks Below $\exp(2^r)$ |
| `Proth` | 23 | Proth's Primality Theorem and Certified Short-Interval Prime Chains |
| `Rosser1941` | 7 | Rosser's 1941 Explicit Two-Sided Prime-Counting Bounds |
| `RosserSchoenfeldSharp` | 6 | Sharp Explicit Rosser–Schoenfeld Prime-Counting Bounds |
| `SqrtThreeInterval` | 4 | Primes in Short Multiplicative Intervals $(x, \frac{2}{\sqrt{3}} x]$ |

### Sharp Explicit Bounds for $\psi(x) - \vartheta(x)$ and Prime-Counting Bridges

`PaperLib.NumberTheory.ExplicitPrimeBounds.ChebyshevDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/ChebyshevDiff.lean) · 15 public theorems · 0 definitions · 311 lines

This module establishes sharp explicit two-sided bounds for the difference $\psi(x) - \vartheta(x)$ of Chebyshev's prime-counting functions, together with elementary monotone bridges transferring strict inequalities of $\vartheta$ to strict increases of the prime-counting function $\pi$ and existence of primes in half-open real intervals:

1. **Exact vanishing and positivity threshold for $\psi(x) - \vartheta(x)$**: $\psi(x) - \vartheta(x) = 0$ if and only if $x < 4$ (with concrete sharpness witnesses at $x = 1, 2, 3$), and $0 < \psi(x) - \vartheta(x)$ if and only if $x \ge 4$.
2. **Sharp explicit upper bound for $\psi(x) - \vartheta(x)$**: $\psi(x) - \vartheta(x) < \frac{\sqrt{x} (\log x)^2}{2 \log 2}$ for all $x \ge 4$ (and indeed for all $x > 1$, with non-strict equality at $x = 1$), proved purely symbolically without numerical approximations by splitting at $x = 9$ and $x = 16$.
3. **Chebyshev $\vartheta$ to prime-counting bridges**: whenever $\vartheta(x) < \vartheta(y)$, we have $\pi(\lfloor x \rfloor_+) < \pi(\lfloor y \rfloor_+)$ (and $\pi(m) < \pi(n)$ for natural numbers $m, n$) and there exists a prime $p$ with $x < p \le y$.

**Main declarations**

- `Chebyshev.psi_sub_theta_mono`
- `Chebyshev.psi_sub_theta_eq_zero_of_lt_four`, `Chebyshev.psi_sub_theta_one`, `Chebyshev.psi_sub_theta_two`, `Chebyshev.psi_sub_theta_three`
- `Chebyshev.psi_sub_theta_pos_of_four_le`, `Chebyshev.psi_sub_theta_eq_zero_iff`, `Chebyshev.psi_sub_theta_pos_iff`
- `Chebyshev.psi_sub_theta_lt_sqrt_mul_log_sq_div`, `Chebyshev.psi_sub_theta_lt_sqrt_mul_log_sq_div_of_one_lt`, `Chebyshev.psi_sub_theta_mem_Ioo`, `Chebyshev.psi_sub_theta_le_sqrt_mul_log_sq_div`
- `Chebyshev.primeCounting_floor_lt_of_theta_lt`, `Chebyshev.primeCounting_lt_of_theta_lt`, `Chebyshev.exists_prime_Ioc_floor_of_theta_lt`

**Literature-linked results**

- *theorem, close match* — Explicit bounds and vanishing threshold for psi(x) - theta(x) together with monotone bridges from theta(x) &lt; theta(y) to primes in (x, y]. (15 declarations; Rosser & Schoenfeld 1962; Dusart 2018)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


### Greedy Sieve Construction of Prime-Free Blocks

`PaperLib.NumberTheory.ExplicitPrimeBounds.GreedyPrimeSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/GreedyPrimeSieve.lean) · 1 public theorems · 0 definitions · 570 lines

This module formalizes the greedy residue-class fiber pigeonhole and Chinese Remainder Theorem construction of prime-free blocks of consecutive integers of even length $L$.

**Main declarations**

- `Nat.exists_primeFree_block_of_greedy_sieve`: greedy residue-class fiber pigeonhole and Chinese Remainder Theorem construction of prime-free blocks of even length $L$.

**Literature-linked results**

- *theorem, close match* — Greedy residue-class sieve and Chinese Remainder Theorem construction of consecutive composite blocks. (1 declaration; Erdős 1935; Rankin 1938; Pintz 1997)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Erdős 1935](https://doi.org/10.1093/qmath/os-6.1.124), *On the difference of consecutive primes*; [Rankin 1938](https://doi.org/10.1112/jlms/s1-13.4.242), *The Difference between Consecutive Prime Numbers*; [Pintz 1997](https://doi.org/10.1006/jnth.1997.2081), *Very Large Gaps between Consecutive Primes*


### Hanson's Bound, Rosser–Schoenfeld Prime-Counting Upper Bound, and $n$-th Prime Upper Bound

`PaperLib.NumberTheory.ExplicitPrimeBounds.Hanson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/Hanson.lean) · 9 public theorems · 17 definitions · 1,171 lines

This module establishes three unconditional, (under standard Lean axioms) explicit prime distribution bounds:

1. **Hanson's bound** (Hanson 1972): $\mathrm{lcm}(1, \dots, n) \le 3^n$ for all $n \in \mathbb{N}$, hence $\psi(x) \le (\log 3) x$ and $\theta(x) \le (\log 3) x$ for all $x \ge 0$, proved via the smoothed explicit formula (`Complex.psi_div_x_sub_one_le`) for $x \ge e^{10}$, Sylvester's five-term multinomial divisor on $1807 \le n \le 22026$, and certified finite verification for $n < 1807$.
2. **Rosser–Schoenfeld prime-counting upper bound** (Rosser–Schoenfeld 1962): $\pi(\lfloor x \rfloor_+) \le \frac{125506}{100000} \frac{x}{\log x}$ for all $x > 1$ (and its integer and $\frac{125507}{100000}$ forms), proved via Abel summation (`Chebyshev.primeCounting_eq_theta_div_log_add_integral`) for $x \ge 25000$ and certified finite checks on $[3, 25000)$.
3. **Unconditional Rosser–Schoenfeld $n$-th prime upper bound and Robin combination**: a proof under standard Lean axioms of `Nat.RosserSchoenfeldNthPrimeUpperBound` ($p_{n - 1} \le n(\log n + \log \log n)$ for all $n \ge 6$) by inverting the unconditional Rosser–Schoenfeld prime-counting lower bound (`Nat.div_log_mul_le_primeCounting_floor`), together with $p_{\omega(b) - 1} \le \frac{157681}{100000} \log b$ for $\omega(b) \ge 6$.

**Main declarations**

- `Nat.lcmUpto_le_three_pow`, `Chebyshev.psi_le_log_three_mul`, `Chebyshev.theta_le_log_three_mul`
- `Nat.primeCounting_floor_le_125506_mul_div_log`, `Nat.primeCounting_le_125506_mul_div_log`, `Nat.primeCounting_floor_le_125507_mul_div_log`
- `Nat.rosserSchoenfeldNthPrimeUpperBound_proved`, `Nat.nth_prime_sub_one_le_mul_log_add_log_log_proved`, `Nat.nth_prime_cardDistinctFactors_sub_one_le_mul_log_proved`

**Literature-linked results**

- *theorem, exact match* — Hanson's theorem that lcm(1, ..., n) &lt;= 3^n and its consequences psi(x) &lt;= x log 3 and theta(x) &lt;= x log 3. (3 declarations; Hanson 1972)
- *theorem, exact match* — Rosser-Schoenfeld explicit upper bounds pi(x) &lt;= 1.25506 x / log x and p_n &lt;= n (log n + log log n) for n >= 6. (6 declarations; Rosser & Schoenfeld 1962; Dusart 1999)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hanson 1972](https://doi.org/10.4153/cmb-1972-007-7), *On the Product of the Primes*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Dusart 1999](https://doi.org/10.1090/s0025-5718-99-01037-6), *The kth prime is greater than k(ln k + ln ln k - 1) for k >= 2*


### Heath-Brown's Conjecture on the Least Prime in an Arithmetic Progression

`PaperLib.NumberTheory.ExplicitPrimeBounds.HeathBrownConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/HeathBrownConjecture.lean) · 6 public theorems · 3 definitions · 149 lines

Flags: states conjecture(s)

This module defines the canonical open-conjecture `Prop` predicates for Heath-Brown's conjecture on the least prime in an arithmetic progression (D. R. Heath-Brown, *Almost-primes in arithmetic progressions and short intervals*, Math. Proc. Cambridge Philos. Soc. 83 (1978), 357--375), in both the existential-exponent form (`Nat.HeathBrownLeastPrimeAPConjecture`) and the universal-exponent form (`Nat.HeathBrownLeastPrimeAPConjectureStrong`, for every $A > 2$), together with unfolding lemmas, the implication from the strong to the existential form, and a verified modulus-$11$ witness across all coprime residue classes.

**Main declarations**

- `Nat.HeathBrownLeastPrimeAPConjecture`: existential-exponent Heath-Brown conjecture asserting that there exist $A \ge 2$ and $L_0 \ge 3$ such that for all $l \ge L_0$ and all $b$ coprime to $l$, there is a prime $p \equiv b \pmod{l}$ with $p < l (\log l)^A$.
- `Nat.heathBrownLeastPrimeAPConjecture_def`, `Nat.heathBrownLeastPrimeAPConjecture_iff`: definitional and equivalence characterizations.
- `Nat.HeathBrownLeastPrimeAPConjectureStrong`: strong Heath-Brown conjecture asserting that for every $A > 2$ there exists $L_0 \ge 3$ such that for all $l \ge L_0$ and all $b$ coprime to $l$, there is a prime $p \equiv b \pmod{l}$ with $p < l (\log l)^A$.
- `Nat.heathBrownLeastPrimeAPConjectureStrong_def`, `Nat.heathBrownLeastPrimeAPConjectureStrong_iff`: definitional and equivalence characterizations.
- `Nat.HeathBrownLeastPrimeAPConjectureStrong.to_weak`: implication from the strong conjecture to the existential-exponent conjecture.
- `Nat.exists_prime_modEq_lt_mul_log_sq_eleven`: concrete witness at $l = 11$ verifying that every coprime residue class modulo $11$ contains a prime $p \le 43 < 11 (\log 11)^2$.

**Literature-linked results**

- *conjecture, exact match* — Existential-exponent form of Heath-Brown's conjecture on the least prime p = b (mod l) with p &lt; l (log l)^A. (1 declaration; Heath-Brown 1978; Wagstaff 1979; Heath-Brown 1992)
- *conjecture, exact match* — Strong universal-exponent form of Heath-Brown's conjecture asserting p &lt; l (log l)^A for every A > 2 and sufficiently large modulus l. (1 declaration; Heath-Brown 1978; Wagstaff 1979; Xylouris 2011)
- *theorem, close match* — Definitional equivalences, strong-to-weak implication, and small-modulus verification for Heath-Brown's least-prime-in-AP conjecture. (6 declarations; Heath-Brown 1978; Heath-Brown 1992; Xylouris 2011)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Heath-Brown 1978](https://doi.org/10.1017/s0305004100054657), *Almost-primes in arithmetic progressions and short intervals*; [Wagstaff 1979](https://doi.org/10.1090/s0025-5718-1979-0528061-7), *Greatest of the Least Primes in Arithmetic Progressions Having a Given Modulus*; [Heath-Brown 1992](https://doi.org/10.1112/plms/s3-64.2.265), *Zero-Free Regions for Dirichlet L-Functions, and the Least Prime in an Arithmetic Progression*; [Xylouris 2011](https://doi.org/10.4064/aa150-1-4), *On the least prime in an arithmetic progression and estimates for the zeros of Dirichlet L-functions*


### Mertens' First Sum and the Prime-Power Logarithmic Defect

`PaperLib.NumberTheory.ExplicitPrimeBounds.Mertens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/Mertens.lean) · 17 public theorems · 12 definitions · 1,387 lines

Flags: 1 formalization caveat

This module defines Mertens' first weighted prime sum `ArithmeticFunction.mertensFirstSum` and proves the unconditional inequality `mertensFirstSum n ≤ Real.log n` for all `n ≥ 2` via Legendre's factorial valuation formula and Chebyshev's upper bound `θ(x) ≤ (log 4) x`. It also defines the prime-power logarithmic defect constant `ArithmeticFunction.primePowerLogDefect = ∑' p : Nat.Primes, log p / (p * (p - 1))`, establishes its summability, and proves the six-decimal enclosure `755366 / 1000000 < primePowerLogDefect < 755367 / 1000000 < Real.log (21284 / 10000)` via an exact partial-fraction and Dirichlet-series decomposition into `-ζ'(2)/ζ(2)`, `-ζ'(3)/ζ(3)`, and a rapidly convergent residual prime series.

**Main declarations**

- `ArithmeticFunction.mertensFirstSum`: the finite weighted prime sum `∑_{p ≤ n} log p / p`.
- `ArithmeticFunction.mertensFirstSum_le_log`: `mertensFirstSum n ≤ Real.log n` for all `2 ≤ n`.
- `ArithmeticFunction.primePowerLogDefect`: the convergent prime series `∑' p : Nat.Primes, Real.log p / (p * (p - 1))`.
- `ArithmeticFunction.summable_primePowerLogDefect`, `ArithmeticFunction.hasSum_primePowerLogDefect`, `ArithmeticFunction.primePowerLogDefect_eq_tsum_nat`, `ArithmeticFunction.primePowerLogDefect_pos`: summability, natural-index form, and positivity.
- `ArithmeticFunction.primePowerLogDefect_gt`, `ArithmeticFunction.primePowerLogDefect_lt`, `ArithmeticFunction.primePowerLogDefect_lt_log_21284`: six-decimal enclosure and logarithmic upper bound.

**Literature-linked results**

- *theorem, close match* — Unconditional upper bound sum_{p &lt;= n} (log p)/p &lt;= log n and six-decimal enclosure for the prime-power logarithmic defect. (17 declarations; Mertens 1874; Rosser & Schoenfeld 1962; Dusart 2018)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Mertens 1874](https://doi.org/10.1515/crll.1874.78.46), *Ein Beitrag zur analytischen Zahlentheorie*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


### Explicit Upper Bound for Mertens' Product

`PaperLib.NumberTheory.ExplicitPrimeBounds.MertensProductUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/MertensProductUpper.lean) · 1 public theorems · 2 definitions · 811 lines

This module establishes an explicit upper bound for Mertens' product $\prod_{p \le N} (1 - 1/p)$ for all integers $N \ge 2$, proved under standard Lean axioms using Chebyshev's factorial identity, discrete Abel summation for $N \ge 59$, and finite interval verification for $2 \le N < 59$.

**Main declarations**

- `PaperLib.NumberTheory.ExplicitPrimeBounds.mertensProd_le_66_div_100`: explicit Mertens product upper bound $\prod_{p \le N} (1 - 1/p) \le \frac{66}{100 \log N}$ for all integers $N \ge 2$.

**Literature-linked results**

- *theorem, close match* — Explicit upper bound prod_{p &lt;= N} (1 - 1/p) &lt;= 66 / (100 log N) for all integers N >= 2. (1 declaration; Mertens 1874; Rosser & Schoenfeld 1962; Dusart 2018)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Mertens 1874](https://doi.org/10.1515/crll.1874.78.46), *Ein Beitrag zur analytischen Zahlentheorie*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


### Nagura's Theorem: Primes in $(x, \frac{3}{2} x)$

`PaperLib.NumberTheory.ExplicitPrimeBounds.Nagura` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/Nagura.lean) · 4 public theorems · 1 definitions · 158 lines

This module proves the $(x, \frac{3}{2} x)$ prime-existence theorem (a sharpening of Bertrand's postulate implied by Nagura's 1952 theorem on primes in $(x, \frac{6}{5} x)$): for every real number $x \ge 8$, there exists a prime $p$ with $x < p < \frac{3}{2} x$.

**Main declarations**

- `Nat.exists_prime_lt_and_lt_three_halves_mul`: for every real $x \ge 8$, there exists a prime $p$ with $x < p < \frac{3}{2} x$.
- `Nat.exists_prime_gt_and_two_mul_lt_three_mul`: natural-number form $n < p$ and $2 p < 3 n$ for $n \ge 8$.
- `Nat.exists_prime_lt_and_lt_three_halves_mul_rat`: rational form $q < p < \frac{3}{2} q$ for $q \ge 8$.
- `Nat.not_exists_prime_gt_seven_lt_three_halves`: sharpness witness at $x = 7$.

**Literature-linked results**

- *theorem, close match* — Nagura-type existence of primes strictly between x and (3/2) x for all x >= 8 with sharpness at x = 7. (4 declarations; Nagura 1952; Rosser & Schoenfeld 1962)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Nagura 1952](https://doi.org/10.3792/pja/1195570997), *On the interval containing at least one prime number*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*


### Pocklington's Primality Theorem and Recursive Primality Certificates

`PaperLib.NumberTheory.ExplicitPrimeBounds.Pocklington` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/Pocklington.lean) · 17 public theorems · 4 definitions · 426 lines

Flags: 1 formalization caveat

This module formalizes Pocklington's primality theorem (`Nat.prime_of_pocklington_powMod`) using multiplicative orders in finite fields `ZMod r` and `p`-adic factorizations, together with a kernel-computable recursive certificate tree `Nat.PocklingtonCert` and its decidable checker `Nat.checkPocklingtonCert`.

**Main declarations**

- `Nat.prime_of_pocklington_powMod`: Pocklington's primality criterion via `Nat.powMod`.
- `Nat.PocklingtonCert`, `Nat.PocklingtonCert.target`: recursive Pocklington certificate tree with bounded small-prime leaves and prime-power factor witness lists.
- `Nat.checkPocklingtonCert`, `Nat.checkPocklingtonWitnesses`: kernel-computable recursive certificate checker using `PaperLib.Nat.fastPowMod` and `Nat.gcd` with `Nat.decidablePrime` gated by `p ≤ 1000`.
- `Nat.prime_of_checkPocklingtonCert`: soundness theorem certifying `c.target.Prime` from `checkPocklingtonCert c = true`.
- Positive witnesses (`Nat.prime_five_of_pocklingtonCert`, `Nat.prime_641_of_pocklingtonCert`, `Nat.prime_17449_of_pocklingtonCert`), negative certificate checks (`Nat.checkPocklingtonCert_small_9_false`, `Nat.checkPocklingtonCert_small_1009_false`, `Nat.checkPocklingtonCert_step_15_false`, `Nat.checkPocklingtonCert_step_duplicate_false`), and sharpness of the `p ≤ F * F` hypothesis (`Nat.pocklington_sq_sharp`).

**Literature-linked results**

- *theorem, close match* — Pocklington's primality criterion, soundness of recursive certificate checking, and sharpness of the F^2 >= p bound. (17 declarations; Brillhart, Lehmer & Selfridge 1975; Pratt 1975)

**Sources**: [Crandall & Pomerance 2001](https://doi.org/10.1007/978-1-4684-9316-0), *Prime Numbers: A Computational Perspective*; [Riesel 1985](https://doi.org/10.1007/978-1-4757-1089-2), *Prime Numbers and Computer Methods for Factorization*; [Brillhart, Lehmer & Selfridge 1975](https://doi.org/10.1090/s0025-5718-1975-0384673-1), *New primality criteria and factorizations of 2^m +- 1*; [Pratt 1975](https://doi.org/10.1137/0204018), *Every Prime Has a Succinct Certificate*


### Existence of Prime-Free Dyadic Blocks Below $\exp(2^r)$

`PaperLib.NumberTheory.ExplicitPrimeBounds.PrimeFreeBlocks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/PrimeFreeBlocks.lean) · 1 public theorems · 4 definitions · 1,004 lines

This module establishes the unconditional existence of prime-free dyadic blocks $[2^r n + 1, 2^r(n + 1)]$ below $\exp(2^r)$ for all integers $r \ge 3$ under standard Lean axioms, combining the greedy residue-class sieve construction from `GreedyPrimeSieve`, the explicit Mertens product upper bound from `MertensProductUpper`, and Chebyshev's bounds in `Mathlib.NumberTheory.Chebyshev`.

**Main declarations**

- `Nat.exists_primeFree_dyadic_block_of_exp_lt`: unconditional existence of a prime-free dyadic block $[2^r n + 1, 2^r(n + 1)]$ with $2^r(n + 1) < \exp(2^r)$ for every $r \ge 3$.

**Literature-linked results**

- *theorem, close match* — Existence of prime-free dyadic blocks [2^r n + 1, 2^r (n + 1)] below exp(2^r) for r >= 3. (1 declaration; Erdős 1935; Rankin 1938; Pintz 1997)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Erdős 1935](https://doi.org/10.1093/qmath/os-6.1.124), *On the difference of consecutive primes*; [Rankin 1938](https://doi.org/10.1112/jlms/s1-13.4.242), *The Difference between Consecutive Prime Numbers*; [Pintz 1997](https://doi.org/10.1006/jnth.1997.2081), *Very Large Gaps between Consecutive Primes*


### Proth's Primality Theorem and Certified Short-Interval Prime Chains

`PaperLib.NumberTheory.ExplicitPrimeBounds.Proth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/Proth.lean) · 23 public theorems · 4 definitions · 415 lines

Flags: 1 formalization caveat

This module develops Proth's primality theorem (1878) in both `ZMod` and Lean core's kernel-friendly binary modular exponentiation `Nat.powMod` (`Nat.powMod_def`, `Nat.powMod_zero`) forms, together with a certified prime-chain framework for proving explicit short-interval prime existence $\pi(\lfloor x \rfloor_+) < \pi(\lfloor x + x^{c / d} \rfloor_+)$ over large real intervals.

**Main declarations**

- `Nat.prime_of_proth`, `Nat.prime_of_proth_powMod`, `Nat.checkProthCert`, `Nat.checkProthCert_def`, `Nat.checkProthCert_eq_true_iff`, `Nat.prime_of_checkProthCert`: Proth's primality theorem for $n = k \cdot 2^e + 1$ with $0 < k < 2^e$ and $e \ge 1$, together with its decidable `Nat.powMod`-based certificate checker.
- `Nat.primeCounting_floor_lt_of_prime_mem_Ioc`, `Nat.primeCounting_floor_lt_of_rpow_step`: short-interval prime-counting step bounds from an explicit prime gap $(q_2 - q_1)^d \le q_1^c$.
- `Nat.ProthChainTree`, `Nat.evalProthChain`, `Nat.evalProthChain_sound`: balanced binary tree evaluator certifying short-interval prime coverage via Proth certificates.
- `Nat.checkGapChain`, `Nat.primeCounting_floor_lt_of_prime_list`: list-based gap-chain checker and soundness theorem for explicit prime lists.
- Positive witnesses (`Nat.prime_three_of_proth`, `Nat.prime_thirteen_of_proth`, `Nat.prime_2113_of_proth`, `Nat.evalProthChain_three_five`, `Nat.checkGapChain_small_true`) and sharpness/negative witnesses (`Nat.proth_lt_two_pow_sharp`, `Nat.checkProthCert_15_false`, `Nat.evalProthChain_15_none`, `Nat.checkGapChain_small_false`).

**Literature-linked results**

- *theorem, close match* — Proth's primality theorem for k * 2^e + 1 with k &lt; 2^e, sharpness at k = 2^e, and soundness of Proth prime-gap chains. (23 declarations; Brillhart, Lehmer & Selfridge 1975; Pratt 1975)

**Sources**: [Crandall & Pomerance 2001](https://doi.org/10.1007/978-1-4684-9316-0), *Prime Numbers: A Computational Perspective*; [Riesel 1985](https://doi.org/10.1007/978-1-4757-1089-2), *Prime Numbers and Computer Methods for Factorization*; [Brillhart, Lehmer & Selfridge 1975](https://doi.org/10.1090/s0025-5718-1975-0384673-1), *New primality criteria and factorizations of 2^m +- 1*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Pratt 1975](https://doi.org/10.1137/0204018), *Every Prime Has a Succinct Certificate*


### Rosser's 1941 Explicit Two-Sided Prime-Counting Bounds

`PaperLib.NumberTheory.ExplicitPrimeBounds.Rosser1941` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/Rosser1941.lean) · 7 public theorems · 2 definitions · 1,292 lines

This module proves Rosser's 1941 explicit two-sided bounds for the prime-counting function $\pi(N)$ (J. Barkley Rosser, *Explicit bounds for some functions of prime numbers*, Amer. J. Math. 63(1), 1941, Theorem 29, eq. (67)), together with the $+1$ upper-bound variant and sharpness counterexamples:

1. **Logarithmic threshold**: $4 < \log N$ for every $N \ge 55$, with sharpness witness $\log 54 < 4$.
2. **Explicit lower bound**: $\frac{N}{\log N + 2} < \pi(N)$ for all $N \ge 55$, proved via `ExplicitPrimeAbundancy.rosserSchoenfeldPrimeCountingBound_proved` for $N \ge 59$ and direct verification from $\pi(55) = 16$ and $e^4 < 55$ for $55 \le N \le 58$.
3. **Explicit upper bounds**: both $\pi(N) < \frac{N}{\log N - 4}$ and $\pi(N) + 1 < \frac{N}{\log N - 4}$ for all $N \ge 55$, proved via `Nat.primeCounting_le_125506_mul_div_log` on $55 \le N \le 10^7$ and via Abel summation from $M = 750\,000$ for $N \ge 10^7$ using `ExplicitPrimeAbundancy.theta_ge_rosser_schoenfeld` and an explicit Chebyshev upper bound $\theta(x) \le \psi(x) \le x(1 + 2 / \log x)$ for all $x \ge 750\,000$ (via `HannExplicitFormula` and `ZetaFiniteHeight` on $13.52 \le \log x \le 2000$ and `Complex.psi_div_x_sub_one_le` on $\log x \ge 2000$).
4. **Sign and threshold counterexamples**: concrete witnesses at $N = 55$ showing that replacing $\log N + 2$ by $\log N - 2$ fails for both $\pi(55) = 16$ and $\pi(55) + 1 = 17$, and that $\log 54 < 4$.

**Main declarations**

- `Nat.four_lt_log`: $4 < \log N$ for all $N \ge 55$.
- `Nat.div_log_add_two_lt_primeCounting`: $\frac{N}{\log N + 2} < \pi(N)$ for all $N \ge 55$.
- `Nat.primeCounting_add_one_lt_div_log_sub_four`: $\pi(N) + 1 < \frac{N}{\log N - 4}$ for all $N \ge 55$.
- `Nat.primeCounting_lt_div_log_sub_four`: $\pi(N) < \frac{N}{\log N - 4}$ for all $N \ge 55$.
- `Nat.log_fifty_four_lt_four`: $\log 54 < 4$.
- `Nat.not_div_log_sub_two_lt_primeCounting_fifty_five`, `Nat.not_div_log_sub_two_lt_primeCounting_fifty_five_add_one`: concrete counterexamples at $N = 55$ showing $\neg \bigl(\frac{55}{\log 55 - 2} < \pi(55)\bigr)$ and $\neg \bigl(\frac{55}{\log 55 - 2} < \pi(55) + 1\bigr)$.

**Literature-linked results**

- *theorem, exact match* — Rosser's 1941 explicit two-sided bounds N / (log N + 2) &lt; pi(N) &lt; N / (log N - 4) for N >= 55 and threshold sharpness witnesses. (7 declarations; Rosser 1941; Rosser & Schoenfeld 1962)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Crandall & Pomerance 2001](https://doi.org/10.1007/978-1-4684-9316-0), *Prime Numbers: A Computational Perspective*; [Rosser 1941](https://doi.org/10.2307/2371291), *Explicit Bounds for Some Functions of Prime Numbers*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*


### Sharp Explicit Rosser–Schoenfeld Prime-Counting Bounds

`PaperLib.NumberTheory.ExplicitPrimeBounds.RosserSchoenfeldSharp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/RosserSchoenfeldSharp.lean) · 6 public theorems · 13 definitions · 892 lines

This module establishes sharp unconditional explicit upper and lower bounds for the prime-counting function $\pi(x)$ due to Rosser and Schoenfeld (1962), proved strictly under standard Lean axioms:

1. **Strict prime-counting lower bounds**: $\frac{n}{\log n} < \pi(n)$ for all natural numbers $n \ge 11$, and $\frac{x}{\log x} < \pi(\lfloor x \rfloor_+)$ for all real numbers $x \ge 17$, proved by combining `Nat.div_log_mul_le_primeCounting` and `Nat.div_log_mul_le_primeCounting_floor` for $x \ge 59$ with certified dyadic logarithmic lower bounds on $[11, 58]$ and $[17, 58]$.
2. **Sharp $5 / 4$ prime-counting upper bound away from $113$**: $\pi(n) \le \frac{5}{4} \frac{n}{\log n}$ for every $n \ge 2$ with $n \ne 113$, proved via explicit Abel summation using `Chebyshev.theta_le_log_three_mul` and the smoothed explicit formula bound `Complex.psi_div_x_sub_one_le` for $n \ge 25000$, and certified finite verification for $2 \le n < 25000$ ($n \ne 113$).
3. **Optimal Rosser–Schoenfeld constant $\frac{30 \log 113}{113}$**: $\pi(n) < \frac{30 \log 113}{113} \frac{n}{\log n}$ for $n \ge 2$, $n \ne 113$; $\pi(n) \le \frac{30 \log 113}{113} \frac{n}{\log n}$ for all $n \ge 2$ (sharp at $n = 113$, where $\pi(113) = 30$); and $\pi(\lfloor x \rfloor_+) \le \frac{30 \log 113}{113} \frac{x}{\log x}$ for all real $x > 1$.

**Main declarations**

- `Nat.div_log_lt_primeCounting_of_eleven_le`
- `Nat.div_log_lt_primeCounting_floor`
- `Nat.primeCounting_le_five_fourths_mul_div_log_of_ne_113`
- `Nat.primeCounting_lt_rosserConstant_mul_div_log`
- `Nat.primeCounting_le_rosserConstant_mul_div_log`
- `Nat.primeCounting_floor_le_rosserConstant_mul_div_log`

**Literature-linked results**

- *theorem, exact match* — Rosser and Schoenfeld's sharp explicit bounds x / log x &lt; pi(x) for x >= 17 and pi(x) &lt;= (30 log 113 / 113) x / log x with equality at x = 113. (6 declarations; Rosser & Schoenfeld 1962; Dusart 1999; Dusart 2018)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Crandall & Pomerance 2001](https://doi.org/10.1007/978-1-4684-9316-0), *Prime Numbers: A Computational Perspective*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Dusart 1999](https://doi.org/10.1090/s0025-5718-99-01037-6), *The kth prime is greater than k(ln k + ln ln k - 1) for k >= 2*; [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


### Primes in Short Multiplicative Intervals $(x, \frac{2}{\sqrt{3}} x]$

`PaperLib.NumberTheory.ExplicitPrimeBounds.SqrtThreeInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExplicitPrimeBounds/SqrtThreeInterval.lean) · 4 public theorems · 4 definitions · 319 lines

This module proves unconditionally under standard Lean axioms that for every real number $x \ge 33$, there exists a prime $p$ with $x < p \le \frac{2}{\sqrt{3}} x$, together with its prefactor variant, integer-square corollary $3 p^2 \le m < 4 p^2$ for $m > 4356$, and threshold sharpness counterexample at $x = 32$:

1. **Analytic regime ($x \ge 750000$)**: combining the smoothed explicit formula upper bound `Complex.psi_div_x_sub_one_le` (giving $\vartheta(x) \le \psi(x) \le 1.06 x$) with the unconditional Rosser--Schoenfeld lower bound `ExplicitPrimeAbundancy.theta_ge_rosser_schoenfeld` at $y = \frac{2}{\sqrt{3}} x$ yields $\vartheta(x) < \vartheta(y)$ since $\log y \ge 13$ and $\frac{2}{\sqrt{3}} \cdot \frac{25}{26} > 1.06$, whence `Chebyshev.exists_prime_Ioc_floor_of_theta_lt` produces a prime in $(x, y]$.
2. **Certified prime-chain regime ($33 \le x < 750000$)**: an explicit $75$-prime chain from $37$ to $769123$ satisfying $3 q_{i+1}^2 \le 4 q_i^2$ (and $3 \cdot 37^2 \le 4 \cdot 33^2$), with primality certified via `ExplicitPrimeAbundancy.isPrimeSmall_iff` up to $863$ and `ExplicitPrimeAbundancy.prime_of_coprime_primorial863` on $(863, 877^2)$.

**Main declarations**

- `Nat.exists_prime_gt_and_le_two_div_sqrt_three`
- `Nat.exists_prime_gt_and_le_two_div_sqrt_three'`
- `Nat.exists_prime_sq_between_three_four`
- `Nat.not_exists_prime_gt_and_le_two_div_sqrt_three_thirty_two`

**Literature-linked results**

- *theorem, close match* — Unconditional existence of a prime in (x, (2 / sqrt(3)) x] for all x >= 33 and prime squares in [3 p^2, 4 p^2), with sharpness at x = 32. (4 declarations; Nagura 1952; Schoenfeld 1976; Dusart 2018)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Nagura 1952](https://doi.org/10.3792/pja/1195570997), *On the interval containing at least one prime number*; [Schoenfeld 1976](https://doi.org/10.1090/s0025-5718-1976-0457374-x), *Sharper bounds for the Chebyshev functions theta(x) and psi(x). II*; [Dusart 2018](https://doi.org/10.1007/s11139-016-9839-4), *Explicit estimates of some functions over primes*


