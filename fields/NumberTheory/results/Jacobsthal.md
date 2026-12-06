# Jacobsthal

Area `PaperLib.NumberTheory.Jacobsthal` of DeepMind's PaperLib: 8 modules, 91 public theorems, 226 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 46 | Primorials and the Jacobsthal Function |
| `BrunBound` | 8 | Brun's Sieve Polynomial Upper Bound on the Jacobsthal Function |
| `CoveringDuality` | 12 | Residue Covering Duality and Primorial Lower Bounds for the Jacobsthal Function |
| `CriticalRankBound` | 1 | Critical-Rank Odd Jacobsthal Covering Bound ($k = 22$, $L = 108$) |
| `HajduSaradha` | 9 | Hajdu–Saradha Primorial Extremality for the Jacobsthal Function |
| `ModerateRankBounds` | 2 | Moderate-Rank Odd Jacobsthal Covering Bounds |
| `SubcriticalRanks` | 1 | Subcritical-Rank Odd Jacobsthal Covering Bound ($k = 21$, $L = 100$) |
| `UpperBound` | 12 | Upper Bounds and Extremal Values for the Jacobsthal Function |

### Primorials and the Jacobsthal Function

`PaperLib.NumberTheory.Jacobsthal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Jacobsthal/Basic.lean) · 46 public theorems · 2 definitions · 714 lines

Flags: 1 formalization caveat

This module develops the zero-indexed primorial product `Nat.primorialProd` and the Jacobsthal function `Nat.jacobsthal` on the natural numbers, together with their divisibility, totient, Chinese Remainder Theorem monotonicity, radical invariance, and small-primorial exact evaluations.

**Main declarations**

- `Nat.primorialProd`: product $\prod_{i < r} p_i$ of the first $r$ primes, with squarefreeness, prime-factorization, totient, distinct-prime-factor count $\omega(\cdot)$, lower bounds via $\omega(n)$, and exact evaluations up to $r = 9$.
- `Nat.jacobsthal`: the Jacobsthal function $j(n)$ defined for $n \ge 1$ as the least $L \in \mathbb{N}$ such that every $L$ consecutive integers contain an integer coprime to $n$ (and $0$ at $n = 0$).
- `Nat.jacobsthal_le_iff_forall_nat`, `Nat.jacobsthal_le_iff_forall_int`, `Nat.exists_consecutive_nat_not_coprime_of_lt_jacobsthal`, `Nat.exists_consecutive_int_not_coprime`: equivalences over $\mathbb{N}$ and $\mathbb{Z}$ and maximal non-coprime gap witnesses of length $j(n) - 1$.
- `Nat.jacobsthal_mono_dvd`, `Nat.jacobsthal_radical`, `Nat.jacobsthal_prime_pow`, `Nat.jacobsthal_two_mul_le`, `Nat.jacobsthal_lt_mul_prime`, `Nat.strictMono_jacobsthal_primorialProd`: divisibility monotonicity, radical invariance, prime powers, parity doubling, CRT strict increase on multiplying by a fresh prime, and strict monotonicity along primorials.
- `Nat.jacobsthal_two`, `Nat.jacobsthal_six`, `Nat.jacobsthal_thirty`, `Nat.jacobsthal_two_hundred_ten`, `Nat.jacobsthal_two_thousand_three_hundred_ten`, `Nat.jacobsthal_thirty_thousand_thirty`: exact evaluations $j(2) = 2$, $j(6) = 4$, $j(30) = 6$, $j(210) = 10$, $j(2310) = 14$, and $j(30030) = 22$.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Iwaniec 1978](https://doi.org/10.1515/dema-1978-0121), *On the problem of Jacobsthal*; [Erdős 1962](https://doi.org/10.7146/math.scand.a-10523), *On the Integers Relatively Prime to n and a Number-Theoretic Function Considered by Jacobsthal*; [Kanold 1967](https://doi.org/10.1007/bf01350607), *Über eine zahlentheoretische Funktion von Jacobsthal*


### Brun's Sieve Polynomial Upper Bound on the Jacobsthal Function

`PaperLib.NumberTheory.Jacobsthal.BrunBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Jacobsthal/BrunBound.lean) · 8 public theorems · 2 definitions · 781 lines

This module proves unconditionally under standard Lean axioms that the Jacobsthal function $j(n)$ satisfies a polynomial upper bound in $\omega(n)$, the number of distinct prime divisors of $n$, via the lower-bound square-root Brun combinatorial sieve.

**Main declarations**

- `Nat.jacobsthalBrunPolyCoeff`, `Nat.jacobsthalBrunPolyCoeff_def`, `Nat.jacobsthalBrunPolyCoeff_pos`: explicit positive constant $K = 16 \cdot 8^{S_0}$ with $S_0 = 4 b_0(1, 2, 21) + 9$.
- `Nat.jacobsthalBrunPolyExp`, `Nat.jacobsthalBrunPolyExp_def`, `Nat.jacobsthalBrunPolyExp_pos`: explicit positive polynomial exponent $C = 2 S_0 + 1$.
- `Nat.jacobsthal_le_mul_cardDistinctFactors_pow`: for every $n \ge 1$ with $\omega(n) \ge 1$, $j(n) \le K\,\omega(n)^C$.
- `Nat.jacobsthal_le_mul_cardDistinctFactors_add_one_pow`: unconditional polynomial bound $j(n) \le K(\omega(n) + 1)^C$ for all $n \ge 1$.
- `Nat.jacobsthal_primorialProd_le_mul_pow`: $j(P_r) \le K r^C$ for all $r \ge 1$.
- `Nat.jacobsthal_primorial_le_mul_primeCounting_pow`: $j(M\#) \le K \pi(M)^C$ for all $M \ge 2$.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Iwaniec 1978](https://doi.org/10.1515/dema-1978-0121), *On the problem of Jacobsthal*; [Erdős 1962](https://doi.org/10.7146/math.scand.a-10523), *On the Integers Relatively Prime to n and a Number-Theoretic Function Considered by Jacobsthal*; [Vaughan 1977](https://doi.org/10.1017/s0013091500026560), *On the order of magnitude of Jacobsthal's function*


### Residue Covering Duality and Primorial Lower Bounds for the Jacobsthal Function

`PaperLib.NumberTheory.Jacobsthal.CoveringDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Jacobsthal/CoveringDuality.lean) · 12 public theorems · 31 definitions · 1,478 lines

Flags: 1 formalization caveat

This module develops two complementary tools for exact evaluations of the extremal Jacobsthal function $H(r) = \max_{\omega(n) = r} j(n)$ in the range $r \le 23$:

1. **Chinese Remainder Theorem primorial lower bounds**: explicit residue-covering witnesses certifying $h_r \le j(p_0 \cdots p_{r-1})$ for every $r \le 23$.
2. **Weighted Farkas covering duality and reflection-pruned certificate verification**: an inductive linear-programming dual certificate `Nat.CoverCert` and pure-arithmetic kernel checker `Nat.verifyCert` refuting $k$-prime odd coverings of $[0, L)$.

**Main declarations**

- `Nat.primorialJacobsthalVal`, `Nat.le_jacobsthal_primorialProd_of_residue_cover`, `Nat.primorialJacobsthalVal_le_jacobsthal_primorialProd`: target values and CRT lower bounds.
- `Nat.CoverCert`, `Nat.verifyCert`, `Nat.OddCoverRefuted`, `Nat.oddCoverRefuted_of_verifyCert`, `Nat.oddCoverRefuted_of_branch`, `Nat.jacobsthal_odd_le_of_oddCoverRefuted`: LP-dual covering certificates, verifier soundness, and `jacobsthal m ≤ L` deduction for odd $m \ge 1$.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Hajdu & Saradha 2012](https://doi.org/10.1090/s0025-5718-2012-02581-6), *Disproof of a conjecture of Jacobsthal*; [Hagedorn 2008](https://doi.org/10.1090/s0025-5718-08-02166-2), *Computation of Jacobsthal's function h(n) for n &lt; 50*; [Erdős 1962](https://doi.org/10.7146/math.scand.a-10523), *On the Integers Relatively Prime to n and a Number-Theoretic Function Considered by Jacobsthal*


### Critical-Rank Odd Jacobsthal Covering Bound ($k = 22$, $L = 108$)

`PaperLib.NumberTheory.Jacobsthal.CriticalRankBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Jacobsthal/CriticalRankBound.lean) · 1 public theorems · 82 definitions · 1,400 lines

This module certifies the reflection-pruned linear-programming dual covering refutation at the Hajdu–Saradha critical threshold $k = 22$, $L = 108 = h_{23} / 2$ (where $r = 23$ is the largest rank satisfying $H(r) = j(P_r)$ before the $r = 24$ disproof $H(24) = 236 > 234 = j(P_{24})$).

**Main declarations**

- `Nat.jacobsthal_odd_le_108_of_omega_eq_22`: for odd $m \ge 1$ with $\omega(m) = 22$, `jacobsthal m ≤ 108`.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Hajdu & Saradha 2012](https://doi.org/10.1090/s0025-5718-2012-02581-6), *Disproof of a conjecture of Jacobsthal*; [Hagedorn 2008](https://doi.org/10.1090/s0025-5718-08-02166-2), *Computation of Jacobsthal's function h(n) for n &lt; 50*; [Kanold 1967](https://doi.org/10.1007/bf01350607), *Über eine zahlentheoretische Funktion von Jacobsthal*


### Hajdu–Saradha Primorial Extremality for the Jacobsthal Function

`PaperLib.NumberTheory.Jacobsthal.HajduSaradha` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Jacobsthal/HajduSaradha.lean) · 9 public theorems · 0 definitions · 219 lines

This module proves the Hajdu–Saradha theorem $H(r) = j(p_0 \cdots p_{r-1})$ for $r \le 23$ (Hajdu and Saradha 2012, *Math. Comp.* 81, 2461–2471, Theorem 1.1) unconditionally from standard Lean axioms (`Nat.hajduSaradha_jacobsthalMax_eq`), together with:

1. **Base cases and witness counterexamples**: primorial extremality $H(r) = j(p_0 \cdots p_{r-1})$ for $r \le 3$, the non-extremal witness $j(15) < H(2)$ at $\omega(15) = 2$, and the sharpness counterexamples at $n = 210$ showing that neither $j(n) \le 6$ nor $j(n) \le H(3)$ extends to $\omega(n) = 4$ or $\omega(n) \le 4$.
2. **Hajdu–Saradha primorial extremality up to rank $23$**: `Nat.hajduSaradha_jacobsthalMax_eq` proving `jacobsthalMax r = jacobsthal (primorialProd r)` for every $r \le 23$ by combining Chinese Remainder Theorem residue-covering lower bounds (`CoveringDuality`) with reflection-pruned linear-programming dual covering refutations across $3 \le k \le 23$ (`ModerateRankBounds`, `SubcriticalRanks`, `CriticalRankBound`).
3. **Unconditional primorial-bound and monotonicity corollaries**: upper bounds $j(n) \le j(p_0 \cdots p_{r-1})$ under $\omega(n) = r$, $\omega(n) \le r$, and $n \le p_0 \cdots p_{r-1}$ for $r \le 23$, together with monotonicity of `Nat.jacobsthalMax` on $[0, 23]$.

**Main declarations**

- `Nat.jacobsthalMax_eq_jacobsthal_primorialProd_of_le_three`, `Nat.jacobsthal_fifteen_lt_jacobsthalMax_two`, `Nat.not_forall_jacobsthal_le_six_of_cardDistinctFactors_eq_four`, `Nat.not_forall_cardDistinctFactors_le_four_jacobsthal_le_six`
- `Nat.hajduSaradha_jacobsthalMax_eq`
- `Nat.jacobsthal_le_primorialProd_of_cardDistinctFactors_eq`, `Nat.jacobsthal_le_primorialProd_of_cardDistinctFactors_le`, `Nat.jacobsthal_le_primorialProd_of_le`, `Nat.jacobsthalMax_mono_of_le_twentyThree`

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Hajdu & Saradha 2012](https://doi.org/10.1090/s0025-5718-2012-02581-6), *Disproof of a conjecture of Jacobsthal*; [Hagedorn 2008](https://doi.org/10.1090/s0025-5718-08-02166-2), *Computation of Jacobsthal's function h(n) for n &lt; 50*; [Iwaniec 1978](https://doi.org/10.1515/dema-1978-0121), *On the problem of Jacobsthal*


### Moderate-Rank Odd Jacobsthal Covering Bounds

`PaperLib.NumberTheory.Jacobsthal.ModerateRankBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Jacobsthal/ModerateRankBounds.lean) · 2 public theorems · 79 definitions · 1,409 lines

This module certifies linear-programming dual covering refutations for odd integers $m \ge 1$. It establishes the sharp table $j(m) \le h_{k+1} / 2$ across $3 \le \omega(m) \le 20$, together with a separate non-sharp auxiliary bound $j(m) \le 160$ at $\omega(m) = 23$ (strictly below $h_{23} = 216$; ranks $k = 21, 22$ are not certified here).

**Main declarations**

- `Nat.jacobsthal_odd_le_moderate`: for $3 \le k \le 20$ and odd $m \ge 1$ with $\omega(m) = k$, `jacobsthal m ≤ primorialJacobsthalVal (k + 1) / 2`.
- `Nat.jacobsthal_odd_le_160_of_omega_eq_23`: auxiliary non-sharp bound for odd $m \ge 1$ with $\omega(m) = 23$, proving `jacobsthal m ≤ 160`.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Hajdu & Saradha 2012](https://doi.org/10.1090/s0025-5718-2012-02581-6), *Disproof of a conjecture of Jacobsthal*; [Hagedorn 2008](https://doi.org/10.1090/s0025-5718-08-02166-2), *Computation of Jacobsthal's function h(n) for n &lt; 50*; [Costello & Watts 2014](https://doi.org/10.1090/s0025-5718-2014-02896-2), *An upper bound on Jacobsthal’s function*


### Subcritical-Rank Odd Jacobsthal Covering Bound ($k = 21$, $L = 100$)

`PaperLib.NumberTheory.Jacobsthal.SubcriticalRanks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Jacobsthal/SubcriticalRanks.lean) · 1 public theorems · 25 definitions · 795 lines

This module certifies the reflection-pruned linear-programming dual covering refutation for odd integers $m \ge 1$ with $\omega(m) = 21$, proving $j(m) \le 100 = h_{22} / 2$.

**Main declarations**

- `Nat.jacobsthal_odd_le_100_of_omega_eq_21`: for odd $m \ge 1$ with $\omega(m) = 21$, `jacobsthal m ≤ 100`.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Hajdu & Saradha 2012](https://doi.org/10.1090/s0025-5718-2012-02581-6), *Disproof of a conjecture of Jacobsthal*; [Hagedorn 2008](https://doi.org/10.1090/s0025-5718-08-02166-2), *Computation of Jacobsthal's function h(n) for n &lt; 50*; [Kanold 1967](https://doi.org/10.1007/bf01350607), *Über eine zahlentheoretische Funktion von Jacobsthal*


### Upper Bounds and Extremal Values for the Jacobsthal Function

`PaperLib.NumberTheory.Jacobsthal.UpperBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Jacobsthal/UpperBound.lean) · 12 public theorems · 5 definitions · 985 lines

This module proves Kanold's exponential upper bound $j(n) \le 2^{\omega(n)}$ for all positive natural numbers $n$, defines the extremal Jacobsthal function $H(r) = \max_{\omega(n) = r} j(n)$ (`Nat.jacobsthalMax`), establishes its basic finiteness and attainment properties, and evaluates $H(r)$ exactly for $r \le 3$.

**Main declarations**

- `Nat.jacobsthal_le_two_pow_cardDistinctFactors`: Kanold's upper bound $j(n) \le 2^{\omega(n)}$ for every $n \ge 1$.
- `Nat.jacobsthalMaxSet`: the set of Jacobsthal values $j(n)$ over positive $n$ with $\omega(n) = r$.
- `Nat.jacobsthalMax`: the extremal Jacobsthal value $\sup \{ j(n) \mid 1 \le n,\ \omega(n) = r \}$.
- `Nat.jacobsthalMax_def`, `Nat.jacobsthalMaxSet_nonempty`, `Nat.jacobsthalMaxSet_bddAbove`, `Nat.jacobsthal_le_jacobsthalMax`, `Nat.jacobsthal_primorialProd_le_jacobsthalMax`, `Nat.exists_eq_jacobsthalMax`, `Nat.jacobsthalMax_le_two_pow`: core API for `Nat.jacobsthalMax`.
- `Nat.jacobsthalMax_zero`, `Nat.jacobsthalMax_one`, `Nat.jacobsthalMax_two`, `Nat.jacobsthalMax_three`: exact small-rank evaluations $H(0) = 1$, $H(1) = 2$, $H(2) = 4$, and $H(3) = 6$.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Kanold 1967](https://doi.org/10.1007/bf01350607), *Über eine zahlentheoretische Funktion von Jacobsthal*; [Erdős 1962](https://doi.org/10.7146/math.scand.a-10523), *On the Integers Relatively Prime to n and a Number-Theoretic Function Considered by Jacobsthal*; [Iwaniec 1978](https://doi.org/10.1515/dema-1978-0121), *On the problem of Jacobsthal*


