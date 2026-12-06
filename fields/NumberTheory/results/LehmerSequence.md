# Lehmer Sequence

Area `PaperLib.NumberTheory.LehmerSequence` of DeepMind's PaperLib: 19 modules, 454 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Archimedean` | 5 | Archimedean Möbius Decomposition and Divisor–Totient Comparison |
| `Basic` | 12 | Coprimality, Multiple Recurrences, and Strong Divisibility for Lehmer Sequences |
| `BiluHanrotVoutier` | 34 | Bilu–Hanrot–Voutier and Ward Primitive Divisor Theorems for Lehmer Sequences |
| `BiluHanrotVoutierExt` | 30 | Bilu–Hanrot–Voutier Primitive Divisor Theorem and Defective Lucas Classification |
| `CarmichaelFibonacci` | 13 | Carmichael's Primitive Divisor Theorem for Fibonacci and Companion Lucas Numbers |
| `Cyclotomic` | 31 | Cyclotomic Lehmer Numbers, Möbius Inversion, and Integrality |
| `CyclotomicValuation` | 17 | Cyclotomic Lehmer Numbers: Coprimality and Exact $p$-adic and Dyadic Valuation Profiles |
| `Defs` | 66 | Homogeneous Binary Recurrences and Lehmer Sequences |
| `FermatRank` | 9 | Fermat Classification of the Rank of Appearance at Odd Primes |
| `LucasBridge` | 51 | Lucas Pairs, Integer Lucas Sequences, Carmichael's Theorem, and Primitive Divisors |
| `PrimitiveDivisor` | 21 | Stewart's Cross-Index GCD Bound and Primitive-Part Factorization for Lehmer Sequences |
| `RankFiber` | 13 | Rank-Fiber von Mangoldt Sums and Least-Common-Multiple Identities |
| `RankOfAppearance` | 21 | Rank of Appearance and Lifting the Exponent for Lehmer Sequences |
| `RankVonMangoldt` | 5 | Rank-Fiber von Mangoldt Totient Asymptotics for Lehmer Sequences |
| `RealPrimitiveDivisor` | 20 | Carmichael's Primitive Divisor Theorem for Real Lehmer and Lucas Sequences |
| `RegularLucas` | 28 | Regular, Delta-Regular, and Defective Integer Lucas Sequences |
| `Scaling` | 18 | Scaling Reduction from Binary Recurrences to Lehmer Sequences |
| `UnitCircle` | 11 | Unit-Circle Logarithmic Bounds and Unconditional Rank-Fiber Asymptotics |
| `UnitLucas` | 49 | Norm-Minus-One Real Lucas Sequences, Binet Bounds, and Quadratic Norm Estimates |

### Archimedean Möbius Decomposition and Divisor–Totient Comparison

`PaperLib.NumberTheory.LehmerSequence.Archimedean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/Archimedean.lean) · 5 public theorems · 0 definitions · 299 lines

This module establishes the sub-polynomial comparison between divisor counts weighted by logarithms and Euler's totient function, together with the unconditional archimedean Möbius decomposition and open-disk error bounds for the complex cyclotomic Lehmer numbers $\phi_r(\zeta, \eta)$ associated to a Lehmer pair $(\zeta, \eta, c_1, c_2)$:

1. **Divisor–totient logarithmic comparison**: there exists an absolute constant $A > 0$ such that $\tau(r) \log(r + 1) \le A\, \varphi(r)$ for every integer $r \ge 1$.
2. **Archimedean Möbius decomposition**: for every Lehmer pair $(\zeta, \eta, c_1, c_2)$ and every $r \ge 1$, $\log \|\phi_r(\zeta, \eta)\| = \varphi(r) \log \|\zeta\| + \sum_{d \mid r} \mu(r / d) \log \bigl\|1 - (\eta / \zeta)^d\bigr\|,$ whence $\bigl|\log \|\phi_r(\zeta, \eta)\| - \varphi(r) \log \|\zeta\|\bigr| \le \sum_{d \mid r} \bigl|\log \|1 - (\eta / \zeta)^d\|\bigr|$.
3. **Open-disk logarithmic bounds**: when $\|\eta\| < \|\zeta\|$, each factor satisfies $\bigl|\log \|1 - (\eta / \zeta)^d\|\bigr| \le \max(|\log(1 - \|\eta / \zeta\|)|, \log 2)$ for all $d \ge 1$, yielding a uniform $O(\log(d + 1))$ upper bound.

**Main declarations**

- `Nat.exists_card_divisors_mul_log_add_one_le_mul_totient`: existence of an absolute constant $A > 0$ such that $\tau(r) \log(r + 1) \le A\, \varphi(r)$ for every $r \ge 1$.
- `IsLehmerPair.log_norm_lehmerCyclotomicComplex_eq`: exact archimedean Möbius formula for $\log \|\phi_r(\zeta, \eta)\|$ ($r \ge 1$).
- `IsLehmerPair.abs_log_norm_lehmerCyclotomicComplex_sub_le`: unconditional divisor-sum error bound for $\bigl|\log \|\phi_r(\zeta, \eta)\| - \varphi(r) \log \|\zeta\|\bigr|$ ($r \ge 1$).
- `IsLehmerPair.abs_log_norm_one_sub_div_pow_le_of_norm_lt`: uniform open-disk bound on $\bigl|\log \|1 - (\eta / \zeta)^d\|\bigr|$ when $\|\eta\| < \|\zeta\|$ ($d \ge 1$).
- `IsLehmerPair.exists_abs_log_norm_one_sub_div_pow_le_of_norm_lt`: existence of $C_0 > 0$ bounding $\bigl|\log \|1 - (\eta / \zeta)^d\|\bigr|$ by $C_0 \log(d + 1)$ for all $d \ge 1$ when $\|\eta\| < \|\zeta\|$.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Voutier 1995](https://doi.org/10.1090/s0025-5718-1995-1284673-6), *Primitive Divisors of Lucas and Lehmer Sequences*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*


### Coprimality, Multiple Recurrences, and Strong Divisibility for Lehmer Sequences

`PaperLib.NumberTheory.LehmerSequence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/Basic.lean) · 12 public theorems · 0 definitions · 529 lines

This module establishes the arithmetic divisibility and gcd structure of integer Lehmer sequences $(\widetilde{u}_k)_{k \ge 0}$ and companion Lehmer sequences $(\widetilde{v}_k)_{k \ge 0}$ built on `PaperLib.NumberTheory.LehmerSequence.Defs`:

1. **Coprimality with $c_2$ and common prime divisors**: whenever $\gcd(|c_1|, |c_2|) = 1$, every positive-index term satisfies $\gcd(|\widetilde{u}_k|, |c_2|) = 1$ and $\gcd(|\widetilde{v}_k|, |c_2|) = 1$; for any Lehmer pair, the only prime that can divide both $\widetilde{u}_k$ and $\widetilde{v}_k$ ($k \ge 1$) is $p = 2$, which is attained by the Fibonacci Lehmer pair at $k = 3$.
2. **Multiple recurrences and index divisibility**: for every $d \ge 0$, the multiple subsequence $w_r = \widetilde{u}_{d r}$ satisfies $w_{r + 2} = \beta_d(r) \widetilde{v}_d w_{r + 1} - c_2^d w_r$, whence $d \mid k$ implies $\widetilde{u}_d \mid \widetilde{u}_k$ in $\mathbb{Z}$.
3. **Odd-multiple binomial expansions**: for every odd multiplier $2s + 1$, parity-split binomial sums express $2^{2s} \widetilde{u}_{d(2s + 1)}$ in terms of powers of $\widetilde{v}_d$, $\widetilde{u}_d$, $c_1$, and $\Delta = c_1 - 4 c_2$.
4. **Strong divisibility**: for all $k, h \ge 0$, $\gcd(\widetilde{u}_k, \widetilde{u}_h) = |\widetilde{u}_{\gcd(k, h)}|$, so coprime indices yield coprime Lehmer terms.

**Main declarations**

- `coprime_lehmerSeqInt_of_coprime`, `coprime_lehmerCompanionInt_of_coprime`: coprimality $\gcd(|\widetilde{u}_k|, |c_2|) = 1$ and $\gcd(|\widetilde{v}_k|, |c_2|) = 1$ for $k \ge 1$ under $\gcd(|c_1|, |c_2|) = 1$.
- `IsLehmerPair.coprime_lehmerSeqInt_c2`, `IsLehmerPair.coprime_lehmerCompanionInt_c2`, `IsLehmerPair.prime_eq_two_of_dvd_lehmerSeqInt_of_dvd_lehmerCompanionInt`: Lehmer-pair coprimality with $c_2$ and the $p = 2$ restriction on common prime divisors of $\widetilde{u}_k$ and $\widetilde{v}_k$, witnessed by `two_dvd_lehmerSeqInt_and_companion_fib_three`.
- `IsLehmerPair.lehmerSeqInt_mul_add_two`, `IsLehmerPair.lehmerSeqInt_dvd_of_dvd`: second-order multiple recurrence for $\widetilde{u}_{d r}$ and divisibility $\widetilde{u}_d \mid \widetilde{u}_k$ whenever $d \mid k$.
- `IsLehmerPair.two_pow_mul_lehmerSeqInt_mul_odd_of_even`, `IsLehmerPair.two_pow_mul_lehmerSeqInt_mul_odd_of_odd`: odd-multiple binomial expansions for $2^{2s} \widetilde{u}_{d(2s + 1)}$.
- `IsLehmerPair.gcd_lehmerSeqInt`, `IsLehmerPair.coprime_lehmerSeqInt_of_coprime_index`: strong divisibility $\gcd(\widetilde{u}_k, \widetilde{u}_h) = |\widetilde{u}_{\gcd(k, h)}|$ and coprimality at coprime indices.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*; [McDaniel 1991](https://doi.org/10.1080/00150517.1991.12429452), *The G.C.D. in Lucas Sequences and Lehmer Number Sequences*


### Bilu–Hanrot–Voutier and Ward Primitive Divisor Theorems for Lehmer Sequences

`PaperLib.NumberTheory.LehmerSequence.BiluHanrotVoutier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/BiluHanrotVoutier.lean) · 34 public theorems · 4 definitions · 1,290 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

This module develops primitive prime divisors of integer Lehmer sequences $\widetilde{u}_k(c_1, c_2)$, proves sign-flip invariance, congruence laws, Lucas primitive-divisor compatibility, Ward's (1955) real Lehmer primitive divisor theorem, the unconditional defectiveness converse, and sporadic/boundary sharpness witnesses in Lean with standard Lean axioms, declares the unified Bilu–Hanrot–Voutier (2001) and Abouzaid (2006) primitive divisor classification for all $k \ge 5$ with $k \ne 6$ as a canonical `PaperLib` megatheorem, and derives its `@[megatheorem_corollary]` consequences:

1. **Lehmer primitive divisors, rank, congruence, sign-flip invariance, and Lucas bridge (in Lean with standard Lean axioms)**: defines `LehmerSequence.IsLehmerPrimitiveDivisor c₁ c₂ k p` ($p$ prime, $p \mid \widetilde{u}_k(c_1, c_2)$, $p \nmid c_1 (c_1 - 4 c_2)$, and $p \nmid \widetilde{u}_j(c_1, c_2)$ for $1 \le j < k$), proves $\varrho(p) = k$, $p \nmid c_2$, and $k \mid p - 1 \lor k \mid p + 1$ ($k \ge 5$), establishes sign-flip invariance between $(c_1, c_2)$ and $(-c_1, -c_2)$, and bridges `IsLehmerPrimitiveDivisor (P ^ 2) Q m ℓ` with `IsLucasPrimitiveDivisor P Q m ℓ`.
2. **Sporadic triples, defective classification predicate, and sharpness witnesses (in Lean with standard Lean axioms)**: defines the $17$-element finite set `LehmerSequence.bhvSporadicLehmerTriples` ($13 \le k \le 30$), its $26$-element extension `LehmerSequence.bhvSporadicLehmerTriplesGeSeven` ($7 \le k \le 30$, $k \notin \{8, 10, 12\}$), and the complete defective Lehmer predicate `LehmerSequence.IsBhvDefectiveLehmer` ($k \ge 5, k \ne 6$); proves under standard Lean axioms that every triple satisfying `IsBhvDefectiveLehmer` admits no primitive prime divisor, that every triple in `bhvSporadicLehmerTriplesGeSeven` is realized by a Lehmer pair, and records explicit sharpness witnesses at $(1, 2), k = 13$, $(-1, -2), k = 13$, $(1, 2), k = 30$, $(9, 4), k = 4$, and $(5, 2), k = 6$.
3. **Ward's real primitive divisor theorem (in Lean with standard Lean axioms)**: proves unconditionally in Lean with standard Lean axioms that every Lehmer pair $(\zeta, \eta, c_1, c_2)$ with $c_1 > 0$ and $c_1 - 4 c_2 > 0$ admits a `LehmerSequence.IsLehmerPrimitiveDivisor` for every $k \ge 13$.
4. **Unified Bilu–Hanrot–Voutier / Abouzaid theorem and corollaries (`megatheorem` / `@[megatheorem_corollary]`)**: states `LehmerSequence.biluHanrotVoutier_ge_five` for all $k \ge 5$ with $k \ne 6$ and derives the $k \ge 13$ sporadic dichotomy (`LehmerSequence.biluHanrotVoutier_ge_thirteen`), exact characterizations for $k \ge 5, k \ne 6$ and $k \ge 13$, uniform existence of primitive prime divisors for all Lehmer and Lucas pairs when $k \ge 31$, and existence at $k = 2 p$ ($p \ge 7$ prime) for Lehmer pairs of the form $(\zeta, \eta, 2 u^2, c_2)$.

**Megatheorems (literature results taken as axioms)**

- `biluHanrotVoutier_ge_five` — Unified Bilu–Hanrot–Voutier and Abouzaid Primitive Divisor Theorem [Bilu, Hanrot & Voutier 2001; Abouzaid 2008; Voutier 1995]

**Main declarations**

- `LehmerSequence.IsLehmerPrimitiveDivisor`, `LehmerSequence.isLehmerPrimitiveDivisor_def`, `LehmerSequence.isLehmerPrimitiveDivisor_iff`, `LehmerSequence.lehmerSeqInt_neg_neg`, `LehmerSequence.lehmerSeqInt_neg_neg_natAbs`, `LehmerSequence.isLehmerPrimitiveDivisor_neg_iff`, `LehmerSequence.IsLehmerPrimitiveDivisor.toIsLucasPrimitiveDivisor`, `LehmerSequence.isLucasPrimitiveDivisor_iff_isLehmerPrimitiveDivisor`, `IsLehmerPair.not_dvd_c2_of_isLehmerPrimitiveDivisor`, `IsLehmerPair.lehmerRank_eq_of_isLehmerPrimitiveDivisor`, `IsLehmerPair.ne_two_of_isLehmerPrimitiveDivisor`, `IsLehmerPair.dvd_sub_one_or_add_one_of_isLehmerPrimitiveDivisor`: proved in Lean with standard Lean axioms, definition and arithmetic API for Lehmer primitive prime divisors.
- `LehmerSequence.bhvSporadicLehmerTriples`, `LehmerSequence.bhvSporadicLehmerTriples_def`, `LehmerSequence.card_bhvSporadicLehmerTriples`, `LehmerSequence.bounds_of_mem_bhvSporadicLehmerTriples`: the $17$ sign-normalized Bilu–Hanrot–Voutier sporadic Lehmer triples $(k, a, c_2)$ for $13 \le k \le 30$.
- `LehmerSequence.bhvSporadicLehmerTriplesGeSeven`, `LehmerSequence.bhvSporadicLehmerTriplesGeSeven_def`, `LehmerSequence.card_bhvSporadicLehmerTriplesGeSeven`, `LehmerSequence.bounds_of_mem_bhvSporadicLehmerTriplesGeSeven`, `LehmerSequence.IsBhvDefectiveLehmer`, `LehmerSequence.isBhvDefectiveLehmer_def`, `LehmerSequence.isBhvDefectiveLehmer_iff`: the $26$ sporadic triples for $7 \le k \le 30$, $k \notin \{8, 10, 12\}$ and the complete $k \ge 5, k \ne 6$ defective Lehmer classification predicate.
- `IsLehmerPair.exists_isLehmerPrimitiveDivisor_of_real`: Ward's (1955) real primitive divisor theorem proved in Lean with standard Lean axioms ($c_1 > 0$, $c_1 - 4 c_2 > 0$, $k \ge 13$).
- `LehmerSequence.not_exists_isLehmerPrimitiveDivisor_one_two_thirteen`, `LehmerSequence.not_exists_isLehmerPrimitiveDivisor_neg_one_neg_two_thirteen`, `LehmerSequence.not_exists_isLehmerPrimitiveDivisor_one_two_thirty`, `LehmerSequence.not_exists_isLehmerPrimitiveDivisor_of_mem_bhvSporadicLehmerTriples`, `LehmerSequence.not_exists_isLehmerPrimitiveDivisor_of_mem_bhvSporadicLehmerTriplesGeSeven`, `LehmerSequence.not_exists_isLehmerPrimitiveDivisor_of_isBhvDefectiveLehmer`, `LehmerSequence.not_exists_isLehmerPrimitiveDivisor_nine_four_four`, `LehmerSequence.not_exists_isLehmerPrimitiveDivisor_five_two_six`: unconditional defectiveness converse and sharpness witnesses proved in Lean with standard Lean axioms.
- `LehmerSequence.biluHanrotVoutier_ge_five`: unified Bilu–Hanrot–Voutier (2001) and Abouzaid (2006) primitive divisor `megatheorem` for all $k \ge 5$ with $k \ne 6$.
- `IsLehmerPair.exists_isLehmerPrimitiveDivisor_iff_not_isBhvDefectiveLehmer`, `LehmerSequence.biluHanrotVoutier_ge_thirteen`, `IsLehmerPair.exists_isLehmerPrimitiveDivisor_iff_not_mem_bhvSporadicLehmerTriples`, `IsLehmerPair.exists_isLehmerPrimitiveDivisor_of_gt_thirty`, `IsLucasPair.exists_isLucasPrimitiveDivisor_of_gt_thirty`, `IsLehmerPair.exists_isLehmerPrimitiveDivisor_two_mul_prime_of_two_mul_sq`: `@[megatheorem_corollary]` consequences of `LehmerSequence.biluHanrotVoutier_ge_five`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Abouzaid 2008](https://doi.org/10.5802/jtnb.545), *Les nombres de Lucas et Lehmer sans diviseur primitif*; [Voutier 1995](https://doi.org/10.1090/s0025-5718-1995-1284673-6), *Primitive Divisors of Lucas and Lehmer Sequences*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*


### Bilu–Hanrot–Voutier Primitive Divisor Theorem and Defective Lucas Classification

`PaperLib.NumberTheory.LehmerSequence.BiluHanrotVoutierExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/BiluHanrotVoutierExt.lean) · 30 public theorems · 3 definitions · 1,018 lines

Flags: 4 results depend on megatheorems

This module establishes under standard Lean axioms the complete elementary classifications of $n$-defective $\Delta$-regular Lucas sequences at $n \in \{1, 2, 3, 4, 6\}$, verifies all $23$ sporadic defective triples at $n \in \{5, 7, 8, 10, 12, 13, 18, 30\}$ together with hypothesis-sharpness counterexamples for $\Delta \ne 0$ and non-degeneracy, and derives the Bilu–Hanrot–Voutier / Abouzaid defective Lucas classification (`LucasSequence.biluHanrotVoutier_defective`) along with its primitive-divisor existence and full parameter-table corollaries from the unified Lehmer-pair megatheorem `LehmerSequence.biluHanrotVoutier_ge_five`.

**Main declarations**

- `LucasSequence.IsSporadicDefective`, `LucasSequence.IsDefectiveTableParam`: the $23$ sporadic defective Lucas triples ($n \in \{5, 7, 8, 10, 12, 13, 18, 30\}$, $P > 0$) and the complete $n \ge 2$ defective Lucas parameter table.
- `LucasSequence.isDefective_one`, `LucasSequence.IsDeltaRegular.isDefective_two_iff`, `LucasSequence.IsDeltaRegular.isDefective_three_iff`, `LucasSequence.IsDeltaRegular.isDefective_four_iff`, `LucasSequence.IsDeltaRegular.isDefective_six_iff`, `LucasSequence.isDeltaRegular_and_isDefective_of_isSporadicDefective`, `LucasSequence.isRegular_two_one`, `LucasSequence.isDefective_two_one_two_pow`, `LucasSequence.isDefective_one_one_six_mul_add_one`: theorems proved under standard Lean axioms covering $n \in \{1, 2, 3, 4, 6\}$, all sporadic triples, and sharpness of $\Delta \ne 0$ and non-degeneracy.
- `LucasSequence.biluHanrotVoutier_defective`, `LucasSequence.IsDeltaRegular.not_isDefective_of_gt_thirty`, `LucasSequence.IsDeltaRegular.exists_isLucasPrimitiveDivisor_of_gt_thirty`, `LucasSequence.IsDeltaRegular.isDefective_iff_tableParam`: `@[megatheorem_corollary]` consequences of `LehmerSequence.biluHanrotVoutier_ge_five`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Abouzaid 2008](https://doi.org/10.5802/jtnb.545), *Les nombres de Lucas et Lehmer sans diviseur primitif*; [Voutier 1995](https://doi.org/10.1090/s0025-5718-1995-1284673-6), *Primitive Divisors of Lucas and Lehmer Sequences*


### Carmichael's Primitive Divisor Theorem for Fibonacci and Companion Lucas Numbers

`PaperLib.NumberTheory.LehmerSequence.CarmichaelFibonacci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/CarmichaelFibonacci.lean) · 13 public theorems · 0 definitions · 821 lines

This module establishes Carmichael's unconditional primitive prime divisor theorem (Carmichael 1913) under standard Lean axioms for the Fibonacci sequence $(F_n)_{n \ge 0}$ (`Nat.fib`) and the companion Lucas sequence $(L_n)_{n \ge 0}$ (`Nat.lucas`), combining Stewart's extrinsic-factor bound (`PaperLib.NumberTheory.LehmerSequence.PrimitiveDivisor`) with the open-disk archimedean Möbius decomposition (`PaperLib.NumberTheory.LehmerSequence.Archimedean`):

1. **Bridges to `Nat.fib` and `Nat.lucas`**: using `instIsLucasPairFib` from `PaperLib.NumberTheory.LehmerSequence.LucasBridge`, we prove `Nat.lucasSeqInt_one_neg_one`, `Nat.lehmerSeqInt_one_neg_one`, `Nat.lehmerCompanionInt_one_neg_one`, and `Nat.lucasRank_one_neg_one`.
2. **Square-root totient bound and open-disk geometric tail bound**: for every $n \ge 1$, $n \le 2\,\varphi(n)^2$ and $\sqrt{n / 2} \le \varphi(n)$; for the Fibonacci roots $\phi = (1 + \sqrt{5}) / 2$ and $\psi = (1 - \sqrt{5}) / 2$ and every $k \ge 1$, $\sum_{d \mid k} \bigl|\log \|1 - (\psi / \phi)^d\|\bigr| < 1$ and $\varphi(k) \log \|\phi\| - 1 < \log \|\phi_k(\phi, \psi)\|$.
3. **Carmichael's theorem for `Nat.fib` and `Nat.lucas`**:
- for every $n \ge 13$, $F_n$ admits a Lucas primitive prime divisor $p > 5$ with $\varrho(p) = n$;
- across $n \ge 1$, $F_n$ admits a Lucas primitive prime divisor ($p \ne 5$) if and only if $n \notin \{1, 2, 5, 6, 12\}$, and admits a primitive prime divisor without excluding $5$ if and only if $n \notin \{1, 2, 6, 12\}$;
- for every $n \ge 7$, $L_n$ (`Nat.lucas n`) admits an odd prime divisor $p > 5$ with $\varrho(p) = 2 n$ not dividing $L_k$ for $0 \le k < n$, and across $n \ge 1$, $L_n$ admits an odd primitive prime divisor if and only if $n \notin \{1, 3, 6\}$.

**Main declarations**

- `Nat.lucasSeqInt_one_neg_one`, `Nat.lehmerSeqInt_one_neg_one`, `Nat.lehmerCompanionInt_one_neg_one`, `Nat.lucasRank_one_neg_one`: exact bridges identifying `lucasSeqInt 1 (-1)`, `lehmerSeqInt 1 (-1)`, and `lehmerCompanionInt 1 (-1)` with `Nat.fib` and `Nat.lucas`, and `lucasRank` with `lehmerRank` at $(1, -1)$.
- `Nat.le_two_mul_sq_totient`, `Real.sqrt_div_two_le_totient`: elementary totient lower bounds $n \le 2\,\varphi(n)^2$ and $\sqrt{n / 2} \le \varphi(n)$ for $n \ge 1$.
- `Real.sum_divisors_abs_log_norm_fibLehmer_lt_one`, `Real.lt_log_norm_lehmerCyclotomicComplex_fibLehmer`: strict open-disk divisor-sum error bound $< 1$ and cyclotomic growth bound $\varphi(k) \log \|\zeta\| - 1 < \log \|\phi_k(\zeta, \eta)\|$ for the Fibonacci Lehmer pair.
- `Nat.exists_isLucasPrimitiveDivisor_fib_of_thirteen_le`, `Nat.exists_isLucasPrimitiveDivisor_fib_iff`, `Nat.exists_prime_dvd_fib_forall_lt_not_dvd_iff`: Carmichael's primitive divisor theorem and complete small-index classifications for `Nat.fib`.
- `Nat.exists_odd_prime_dvd_lucas_of_seven_le`, `Nat.exists_odd_prime_dvd_lucas_forall_lt_not_dvd_iff`: Carmichael's primitive divisor theorem and complete small-index classification for `Nat.lucas`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Carmichael 1913](https://doi.org/10.2307/1967797), *On the Numerical Factors of the Arithmetic Forms α n ± β n*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*


### Cyclotomic Lehmer Numbers, Möbius Inversion, and Integrality

`PaperLib.NumberTheory.LehmerSequence.Cyclotomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/Cyclotomic.lean) · 31 public theorems · 3 definitions · 631 lines

Flags: 1 formalization caveat

This module introduces the complex, rational, and integer cyclotomic Lehmer numbers $\phi_k$ associated to a Lehmer pair $(\zeta, \eta, c_1, c_2)$, bridges the complex cyclotomic Lehmer numbers directly with the homogeneous cyclotomic values `TauCeti.homogeneousCyclotomic`, and establishes divisor product factorizations $\prod_{d \mid k} \phi_d(\zeta, \eta) = \zeta^k - \eta^k$ and $\prod_{d \mid n} \phi_d = \widetilde{u}_n$, multiplicative Möbius inversion formulas in $\mathbb{C}$ and $\mathbb{Q}$ for $k \ge 3$, integrality $\phi_k \in \mathbb{Z}$ for $k \ge 3$, and additive Möbius inversion identities for $p$-adic valuations $\nu_p(\phi_k)$.

**Main declarations**

- `lehmerCyclotomicComplex`, `lehmerCyclotomicRat`, `lehmerCyclotomicInt`: complex cyclotomic Lehmer number $\phi_k(\zeta, \eta)$, rational cyclotomic Lehmer quotient $\phi_k^{\mathbb{Q}}(c_1, c_2)$, and integer cyclotomic Lehmer number $\phi_k$.
- `lehmerCyclotomicComplex_eq_pow_mul_eval_cyclotomic`, `lehmerCyclotomicComplex_eq_homogeneousCyclotomic`, `prod_divisors_lehmerCyclotomicComplex_eq_sub_pow`: cyclotomic polynomial representation, direct bridge with `TauCeti.homogeneousCyclotomic`, and divisor product identity $\prod_{d \mid k} \phi_d(\zeta, \eta) = \zeta^k - \eta^k$.
- `sum_divisors_moebius_div`, `sum_filter_even_moebius_div_eq`: Möbius divisor and even-divisor cancellation sums $\sum_{d \mid k} \mu(k / d) = 0$ ($k \ge 2$) and $\sum_{s \mid t,\, s \text{ even}} \mu(t / s) = [t = 2]$ ($t \ge 1$).
- `IsLehmerPair.lehmerCyclotomicComplex_eq_prod_sub_pow_moebius`, `IsLehmerPair.lehmerCyclotomicComplex_eq_prod_lehmerSeqInt_moebius`, `IsLehmerPair.cast_lehmerCyclotomicInt`: multiplicative Möbius inversion and integrality $(\phi_k : \mathbb{C}) = \phi_k(\zeta, \eta)$ for $k \ge 3$.
- `IsLehmerPair.prod_divisors_lehmerCyclotomicInt`, `IsLehmerPair.sum_divisors_padicValInt_lehmerCyclotomicInt`, `IsLehmerPair.padicValInt_lehmerCyclotomicInt_eq_sum`: integer divisor product factorization $\prod_{d \mid n} \phi_d = \widetilde{u}_n$ and additive $p$-adic valuation inversion formulas.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*


### Cyclotomic Lehmer Numbers: Coprimality and Exact $p$-adic and Dyadic Valuation Profiles

`PaperLib.NumberTheory.LehmerSequence.CyclotomicValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/CyclotomicValuation.lean) · 17 public theorems · 0 definitions · 719 lines

This module completes the arithmetic divisibility and valuation theory of the integer cyclotomic Lehmer numbers $\phi_k$ associated to a Lehmer pair $(\zeta, \eta, c_1, c_2)$, building on `PaperLib.NumberTheory.LehmerSequence.Cyclotomic` and `PaperLib.NumberTheory.LehmerSequence.RankOfAppearance`:

1. **Coprimality with $c_2$**: for every $n \in \mathbb{N}$, $\gcd(|\phi_n|, |c_2|) = 1$, so $\nu_p(\phi_n) = 0$ for every prime $p$ dividing $c_2$.
2. **Intrinsic concentration at $\varrho(p)$**: any prime $p$ dividing $\phi_k$ satisfies $\gcd(p, |c_2|) = 1$ and $\varrho(p) \mid k$, so $\nu_p(\phi_k) = 0$ whenever $\varrho(p) \nmid k$, and $\nu_p(\phi_{\varrho(p)}) = \kappa(p)$ whenever $\gcd(p, |c_2|) = 1$.
3. **Odd-prime valuation profile**: for any odd prime $p$ coprime to $|c_2|$ and every $t \ge 1$, $\nu_p(\phi_{\varrho(p) t})$ equals $\kappa(p)$ when $t = 1$, $1$ when $t = p^e$ ($e \ge 1$), and $0$ otherwise.
4. **Dyadic rank classification and $2$-adic valuation profiles**: when $\gcd(2, |c_2|) = 1$, either $2 \mid c_1$, $\varrho(2) = 4$, and $\varrho(4) \in \{4, 8\}$, or $2 \nmid c_1$, $\varrho(2) = 3$, and $\varrho(4) \in \{3, 6\}$; in particular $\varrho(4) \in \{\varrho(2), 2 \varrho(2)\}$, with explicit $2$-adic valuation formulas for $\nu_2(\phi_{\varrho(2) t})$ in both regimes.

**Main declarations**

- `IsLehmerPair.coprime_lehmerCyclotomicInt_c2`, `IsLehmerPair.padicValInt_lehmerCyclotomicInt_eq_zero_of_dvd_c2`: coprimality $\gcd(|\phi_n|, |c_2|) = 1$ and vanishing $\nu_p(\phi_n) = 0$ for primes $p \mid c_2$.
- `IsLehmerPair.coprime_and_lehmerRank_dvd_of_prime_dvd_lehmerCyclotomicInt`, `IsLehmerPair.lehmerRank_dvd_of_prime_dvd_lehmerCyclotomicInt`, `IsLehmerPair.padicValInt_lehmerCyclotomicInt_eq_zero_of_not_lehmerRank_dvd`, `IsLehmerPair.padicValInt_lehmerCyclotomicInt_lehmerRank`: rank divisibility for prime divisors of $\phi_k$ and intrinsic concentration $\nu_p(\phi_{\varrho(p)}) = \kappa(p)$.
- `IsLehmerPair.padicValInt_lehmerCyclotomicInt_lehmerRank_mul`: exact $p$-adic valuation profile of $\phi_{\varrho(p) t}$ at odd primes $p$ coprime to $|c_2|$.
- `IsLehmerPair.lehmerRank_two_and_four_of_two_dvd_c1`, `IsLehmerPair.lehmerRank_two_and_four_of_not_two_dvd_c1`, `IsLehmerPair.lehmerRank_two_and_four_cases`, `IsLehmerPair.lehmerRank_two_eq_three_or_four`, `IsLehmerPair.lehmerRank_four_eq_or_eq_two_mul`, `IsLehmerPair.lehmerRank_two_le_four`, `IsLehmerPair.lehmerRank_four_le_eight`, `IsLehmerPair.two_le_padicValInt_two_lehmerSeqInt_lehmerRank_four`: classification and bounds for the dyadic ranks $\varrho(2)$ and $\varrho(4)$ when $\gcd(2, |c_2|) = 1$.
- `IsLehmerPair.padicValInt_two_lehmerCyclotomicInt_lehmerRank_two_mul_of_eq`, `IsLehmerPair.padicValInt_two_lehmerCyclotomicInt_lehmerRank_two_mul_of_eq_two_mul`: exact $2$-adic valuation profiles of $\phi_{\varrho(2) t}$ in the regimes $\varrho(4) = \varrho(2)$ and $\varrho(4) = 2 \varrho(2)$.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*; [Schinzel 1962](https://doi.org/10.1007/bf02591623), *The intrinsic divisors of Lehmer numbers in the case of negative discriminant*; [Stewart 2013](https://doi.org/10.1007/s11511-013-0105-y), *On divisors of Lucas and Lehmer numbers*


### Homogeneous Binary Recurrences and Lehmer Sequences

`PaperLib.NumberTheory.LehmerSequence.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/Defs.lean) · 66 public theorems · 9 definitions · 899 lines

Flags: 1 formalization caveat

This module develops the algebraic and analytic foundations of homogeneous second-order linear recurrence sequences with zero initial term and of complex and integer Lehmer and companion Lehmer sequences: the generalized Binet formula, the root-of-unity characterization of non-vanishing, the strict dominant-root modulus bound $|\zeta| > 1$, Binet bridges between complex and integer Lehmer sequences, fourth-order shift recurrences, duplication and norm identities, and Euclidean step identities.

**Main declarations**

- `homBinaryRec`: homogeneous binary recurrence sequence $u_0 = 0$, $u_1 = u_1$, $u_{k + 2} = a_1 u_{k + 1} + a_2 u_k$ over a commutative ring.
- `homBinaryRec_binet`: generalized Binet formula $u_k = \frac{\alpha^k - \beta^k}{\alpha - \beta} u_1$ over $\mathbb{C}$.
- `forall_homBinaryRec_int_ne_zero_iff`: equivalence between non-vanishing $u_k \ne 0$ for all $k \ge 1$ and $\alpha / \beta$ not being a root of unity when $\alpha \ne \beta$.
- `IsLehmerPair`: mixin typeclass asserting that characteristic roots $(\zeta, \eta) \in \mathbb{C}^2$ and integer parameters $(c_1, c_2) \in \mathbb{Z}^2$ form a non-degenerate coprime ordered Lehmer pair.
- `lehmerSeqComplex`, `lehmerSeqInt`, `lehmerCompanionInt`: complex Lehmer sequence, integer Lehmer sequence $\widetilde{u}_k$, and integer companion Lehmer sequence $\widetilde{v}_k$.
- `IsLehmerPair.one_lt_norm_zeta`, `IsLehmerPair.cast_lehmerSeqInt`, `IsLehmerPair.lehmerSeqInt_ne_zero`: strict dominant modulus $|\zeta| > 1$, Binet bridge, and non-vanishing $\widetilde{u}_k \ne 0$ for $k \ge 1$.
- `IsLehmerPair.lehmerSeqInt_two_mul`, `IsLehmerPair.lehmerCompanionInt_sq_sub_of_even`, `IsLehmerPair.lehmerCompanionInt_sq_sub_of_odd`, `IsLehmerPair.lehmerSeqInt_two_mul_add`, `IsLehmerPair.lehmerSeqInt_two_mul_sub`: duplication, norm, and Euclidean step identities.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*


### Fermat Classification of the Rank of Appearance at Odd Primes

`PaperLib.NumberTheory.LehmerSequence.FermatRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/FermatRank.lean) · 9 public theorems · 0 definitions · 442 lines

This module establishes the Fermat rank law and prime-divisor upper bound for the rank of appearance $\varrho(p)$ of an integer Lehmer sequence $(\widetilde{u}_k)_{k \ge 0}$ associated to a Lehmer pair $(\zeta, \eta, c_1, c_2)$ at odd primes $p$ coprime to $|c_2|$:

1. **Odd-index companion binomial expansion and Cassini-type identity**: for every $s \ge 0$, $2^{2s} \widetilde{v}_{2s + 1} = \sum_{j = 0}^s \binom{2s + 1}{2j} c_1^{s - j} (c_1 - 4 c_2)^j$, and for every odd index $k$, $4 c_2 \widetilde{u}_{k + 1} \widetilde{u}_{k - 1} = \widetilde{u}_k^2 - \widetilde{v}_k^2$.
2. **Prime-index congruences**: for every odd prime $p \ne 2$, reducing the odd-index binomial expansions modulo $p$ via Fermat's little theorem gives $\widetilde{u}_p \equiv (c_1 - 4 c_2)^{(p - 1) / 2} \pmod{p}$ and $\widetilde{v}_p \equiv c_1^{(p - 1) / 2} \pmod{p}$.
3. **Fermat classification and prime-divisor bound**: for every odd prime $p \ne 2$ with $\gcd(p, |c_2|) = 1$, distinguishing divisibility of $c_1 - 4 c_2$ and $c_1$ by $p$ shows that $\varrho(p) = p$, $\varrho(p) = 2 p$, $\varrho(p) \mid p - 1$, or $\varrho(p) \mid p + 1$; consequently every prime divisor $q$ of $\varrho(p)$ satisfies $q \le p$.

**Main declarations**

- `IsLehmerPair.two_pow_mul_lehmerCompanionInt_odd`, `IsLehmerPair.four_mul_c2_mul_lehmerSeqInt_succ_mul_pred_of_odd`: odd-index binomial expansion for `lehmerCompanionInt` and odd-index Cassini-type identity relating $\widetilde{u}_{k + 1} \widetilde{u}_{k - 1}$ to $\widetilde{u}_k^2 - \widetilde{v}_k^2$.
- `IsLehmerPair.dvd_lehmerSeqInt_prime_sub_disc_pow`, `IsLehmerPair.dvd_lehmerCompanionInt_prime_sub_c1_pow`: prime-index congruences modulo any odd prime $p \ne 2$ for $\widetilde{u}_p$ and $\widetilde{v}_p$.
- `IsLehmerPair.lehmerRank_eq_self_of_dvd_disc`, `IsLehmerPair.lehmerRank_eq_two_mul_of_not_dvd_disc_of_dvd_c1`, `IsLehmerPair.lehmerRank_dvd_sub_one_or_add_one`: explicit branch evaluations of `lehmerRank` at odd primes coprime to $|c_2|$.
- `IsLehmerPair.lehmerRank_odd_prime_cases`, `IsLehmerPair.prime_le_of_dvd_lehmerRank`: four-way Fermat classification of $\varrho(p)$ and the upper bound $q \le p$ on prime divisors of $\varrho(p)$.

**Sources**: [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Crandall & Pomerance 2001](https://doi.org/10.1007/978-1-4684-9316-0), *Prime Numbers: A Computational Perspective*; [Silverman 1988](https://doi.org/10.1016/0022-314x(88)90019-4), *Wieferich's criterion and the abc-conjecture*; [Crandall, Dilcher & Pomerance 1997](https://doi.org/10.1090/s0025-5718-97-00791-6), *A search for Wieferich and Wilson primes*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*


### Lucas Pairs, Integer Lucas Sequences, Carmichael's Theorem, and Primitive Divisors

`PaperLib.NumberTheory.LehmerSequence.LucasBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/LucasBridge.lean) · 51 public theorems · 4 definitions · 680 lines

Flags: 1 formalization caveat

This module establishes the (under standard Lean axioms) bridge from classical Lucas pairs and integer Lucas sequences $(L_m(P, Q))_{m \ge 0}$ to `PaperLib.NumberTheory.LehmerSequence`, proves Carmichael's Theorem on the rank of apparition $m_p$, develops primitive divisors, and records witnesses in Lean with standard axioms.

**Main declarations**

- `IsLucasPair`, `isLucasPair_iff`, `IsLucasPair.symm`, `IsLucasPair.toIsLehmerPair`, `IsLucasPair.exists_isLehmerPair`, `isLucasPair_of_one_lt_natAbs_Q`, `isLucasPair_quadImag`.
- `lucasSeqInt`, `sub_mul_cast_lucasSeqInt`, `lucasSeqInt_of_odd`, `lucasSeqInt_of_even`, `IsLucasPair.cast_lucasSeqInt`, `IsLucasPair.lucasSeqInt_ne_zero`.
- `lucasRank`, `lucasRank_eq_two_of_dvd_P`, `lucasRank_eq_lehmerRank_of_not_dvd_P`, `lucasRank_two_eq_two_or_three`, `lucasRank_eq_zero_of_dvd_Q`, `IsLucasPair.not_dvd_lucasSeqInt_of_dvd_Q`, `IsLucasPair.dvd_lucasSeqInt_iff`, `IsLucasPair.lucasRank_eq_self_of_dvd_disc`, `IsLucasPair.lucasRank_dvd_sub_one_of_legendreSym_eq_one`, `IsLucasPair.lucasRank_dvd_add_one_of_legendreSym_eq_neg_one`.
- `IsLucasPrimitiveDivisor`, `IsLucasPair.not_dvd_Q_of_isLucasPrimitiveDivisor`, `IsLucasPair.lucasRank_eq_of_isLucasPrimitiveDivisor`, `IsLucasPair.dvd_sub_one_or_add_one_of_isLucasPrimitiveDivisor`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Carmichael 1913](https://doi.org/10.2307/1967797), *On the Numerical Factors of the Arithmetic Forms α n ± β n*


### Stewart's Cross-Index GCD Bound and Primitive-Part Factorization for Lehmer Sequences

`PaperLib.NumberTheory.LehmerSequence.PrimitiveDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/PrimitiveDivisor.lean) · 21 public theorems · 2 definitions · 645 lines

Flags: 1 formalization caveat

This module establishes Stewart's extrinsic-prime theorem, cross-index greatest common divisor bound, and intrinsic/extrinsic primitive-part factorization for the integer cyclotomic Lehmer numbers $\phi_k$ associated to a Lehmer pair $(\zeta, \eta, c_1, c_2)$, building on `PaperLib.NumberTheory.LehmerSequence.CyclotomicValuation` and `PaperLib.NumberTheory.LehmerSequence.FermatRank`:

1. **Intrinsic primitive part and extrinsic factor**: for every $c_1, c_2 \in \mathbb{Z}$ and $k \in \mathbb{N}$, $\Pi_k = \prod_{p \mid |\widetilde{u}_k|,\, p \text{ prime},\, \varrho(p) = k} p^{\kappa(p)}$ and $\lambda_k = |\phi_k| / \Pi_k$ satisfy $\Pi_0 = \Pi_1 = \Pi_2 = 1$, $\lambda_0 = \lambda_1 = \lambda_2 = 1$, and $\Pi_k \ge 1$.
2. **Unique extrinsic prime divisor for $k \ge 13$**: for every $k \ge 13$ and any prime $p$ dividing $\phi_k$ with $\varrho(p) \ne k$, we have $p = P^+(k / \gcd(k, 3))$ and $\nu_p(\phi_k) = 1$.
3. **Cross-index greatest common divisor bound**: for $1 \le h < k$ with $k \ge 13$, $\gcd(\phi_h, \phi_k) \mid P^+(k / \gcd(k, 3))$; symmetrically, for $h, k \ge 1$ with $h \ne k$ and $\max(h, k) \ge 13$, $\gcd(\phi_h, \phi_k)$ divides $P^+(\max(h, k) / \gcd(\max(h, k), 3))$.
4. **Primitive-part factorization**: for every $k \in \mathbb{N}$, $\Pi_k \mid |\phi_k|$, $|\phi_k| = \lambda_k \Pi_k$, and $\lambda_k \ge 1$; for $k \ge 13$, $\lambda_k \in \{1, P^+(k / \gcd(k, 3))\}$ (so $\lambda_k \le P^+(k / \gcd(k, 3)) \le k$).

**Main declarations**

- `lehmerIntrinsicPart`, `lehmerExtrinsicFactor`: intrinsic primitive part $\Pi_k$ and extrinsic factor $\lambda_k = |\phi_k| / \Pi_k$.
- `lehmerIntrinsicPart_zero`, `lehmerIntrinsicPart_one`, `lehmerIntrinsicPart_two`, `lehmerIntrinsicPart_pos`, `lehmerExtrinsicFactor_zero`, `lehmerExtrinsicFactor_one`, `lehmerExtrinsicFactor_two`: initial evaluations at $k = 0, 1, 2$ and positivity $\Pi_k \ge 1$.
- `IsLehmerPair.prime_eq_maxPrimeFac_and_padicValInt_eq_one_of_dvd_lehmerCyclotomicInt`: for $k \ge 13$, any prime $p \mid \phi_k$ with $\varrho(p) \ne k$ satisfies $p = P^+(k / \gcd(k, 3))$ and $\nu_p(\phi_k) = 1$.
- `IsLehmerPair.gcd_lehmerCyclotomicInt_dvd_maxPrimeFac`, `IsLehmerPair.gcd_lehmerCyclotomicInt_dvd_maxPrimeFac_max`: cross-index greatest common divisor divisibility bounds for $\gcd(\phi_h, \phi_k)$.
- `IsLehmerPair.factorization_lehmerIntrinsicPart`, `IsLehmerPair.lehmerIntrinsicPart_dvd_natAbs_lehmerCyclotomicInt`, `IsLehmerPair.natAbs_lehmerCyclotomicInt_eq_mul_lehmerIntrinsicPart`, `IsLehmerPair.lehmerExtrinsicFactor_pos`, `IsLehmerPair.factorization_lehmerExtrinsicFactor`, `IsLehmerPair.lehmerExtrinsicFactor_dvd_maxPrimeFac`, `IsLehmerPair.lehmerExtrinsicFactor_eq_one_or_maxPrimeFac`, `IsLehmerPair.lehmerExtrinsicFactor_le_maxPrimeFac`, `IsLehmerPair.lehmerExtrinsicFactor_le`: exact prime factorizations, divisibility $\Pi_k \mid |\phi_k|$, multiplicative decomposition $|\phi_k| = \lambda_k \Pi_k$, and rigid characterization $\lambda_k \in \{1, P^+(k / \gcd(k, 3))\}$ for $k \ge 13$.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Voutier 1995](https://doi.org/10.1090/s0025-5718-1995-1284673-6), *Primitive Divisors of Lucas and Lehmer Sequences*


### Rank-Fiber von Mangoldt Sums and Least-Common-Multiple Identities

`PaperLib.NumberTheory.LehmerSequence.RankFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/RankFiber.lean) · 13 public theorems · 1 definitions · 557 lines

This module introduces the rank-fiber von Mangoldt sum $\Sigma_{\Lambda}(c_1, c_2; r) = \sum_{m \mid |\widetilde{u}_r|,\, \varrho(m) = r} \Lambda(m)$ associated to an integer Lehmer sequence $(\widetilde{u}_k)_{k \ge 0}$ with rank of appearance $\varrho$, establishes its initial evaluations at $r = 0, 1, 2$, nonnegativity, and positive Fibonacci witness at $r = 3$, and proves for every Lehmer pair $(\zeta, \eta, c_1, c_2)$:

1. **Bounded rank-fiber summation**: for $r \ge 1$ and $B \ge |\widetilde{u}_r|$, $\Sigma_{\Lambda}(c_1, c_2; r) = \sum_{1 \le m \le B,\, \gcd(m, |c_2|) = 1,\, \varrho(m) = r} \Lambda(m) = \sum_{1 \le m \le B,\, \varrho(m) = r} \Lambda(m)$.
2. **Weighted cumulative rank-fiber identity**: for $n \ge 0$, $g : \mathbb{N} \to \mathbb{R}$, and $B \ge \max_{1 \le r \le n} |\widetilde{u}_r|$, $\sum_{r = 1}^n g(r)\, \Sigma_{\Lambda}(c_1, c_2; r) = \sum_{1 \le m \le B,\, 1 \le \varrho(m) \le n} g(\varrho(m))\, \Lambda(m)$.
3. **Logarithmic least-common-multiple identity**: for $A \subseteq \{1, \dots, n\}$ and $B \ge \max_{1 \le r \le n} |\widetilde{u}_r|$, $\log \mathrm{lcm}(\widetilde{u}_a : a \in A) = \sum_{1 \le m \le B,\, 1 \le \varrho(m) \le n} \Lambda(m)\, \mathbf{1}_{\exists a \in A,\, \varrho(m) \mid a}$.
4. **Prime-power rank-fiber decomposition**: for $r \ge 13$, grouping prime-power divisors $p^k \mid |\widetilde{u}_r|$ of rank $r$ by their base prime $p$ yields $\bigl|\Sigma_{\Lambda}(c_1, c_2; r) - \sum_{p \mid |\widetilde{u}_r|,\, p \text{ prime},\, \varrho(p) = r} \kappa(p) \log p\bigr| \le \log r$.

**Main declarations**

- `lehmerRankVonMangoldtSum`: rank-fiber von Mangoldt sum $\Sigma_{\Lambda}(c_1, c_2; r)$.
- `lehmerRankVonMangoldtSum_zero`, `lehmerRankVonMangoldtSum_one`, `lehmerRankVonMangoldtSum_two`, `lehmerRankVonMangoldtSum_nonneg`, `lehmerRankVonMangoldtSum_fib_three`, `lehmerRankVonMangoldtSum_fib_three_pos`: boundary evaluations, nonnegativity, and positive Fibonacci witness $\Sigma_{\Lambda}(1, -1; 3) = \log 2$.
- `IsLehmerPair.lehmerRankVonMangoldtSum_eq_sum_Icc`, `IsLehmerPair.lehmerRankVonMangoldtSum_eq_sum_Icc_of_rank_eq`: bounded interval reformulations of $\Sigma_{\Lambda}(c_1, c_2; r)$ for $r \ge 1$ and $B \ge |\widetilde{u}_r|$.
- `IsLehmerPair.sum_Icc_mul_lehmerRankVonMangoldtSum`: weighted cumulative fiberwise summation identity over $1 \le r \le n$.
- `IsLehmerPair.log_intFinsetLcm_lehmerSeqInt_eq_sum_Icc`: exact indicator-weighted von Mangoldt expansion of $\log \mathrm{lcm}(\widetilde{u}_a : a \in A)$ for $A \subseteq \{1, \dots, n\}$.
- `IsLehmerPair.abs_lehmerRankVonMangoldtSum_sub_sum_primeFactors_le`: prime-power rank-fiber remainder bound $\bigl|\Sigma_{\Lambda}(c_1, c_2; r) - \sum_{p \mid |\widetilde{u}_r|,\, p \text{ prime},\, \varrho(p) = r} \kappa(p) \log p\bigr| \le \log r$ for $r \ge 13$.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*; [Stewart 2013](https://doi.org/10.1007/s11511-013-0105-y), *On divisors of Lucas and Lehmer numbers*; [Silverman 1988](https://doi.org/10.1016/0022-314x(88)90019-4), *Wieferich's criterion and the abc-conjecture*


### Rank of Appearance and Lifting the Exponent for Lehmer Sequences

`PaperLib.NumberTheory.LehmerSequence.RankOfAppearance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/RankOfAppearance.lean) · 21 public theorems · 2 definitions · 883 lines

Flags: 1 formalization caveat

This module defines the rank of appearance $\varrho(m)$ and the prime entry valuation $\kappa(p) = \nu_p(\widetilde{u}_{\varrho(p)})$ of an integer Lehmer sequence, proves existence of positive multiples for every modulus $m \ge 1$ coprime to $|c_2|$ via the pigeonhole principle on $(\mathbb{Z}/m\mathbb{Z})^2$ together with the prime lower bound $\varrho(p) \ge 3$, establishes the divisibility characterization $(m : \mathbb{Z}) \mid \widetilde{u}_k \iff \gcd(m, |c_2|) = 1 \land \varrho(m) \mid k$ for any Lehmer pair, and proves the odd-prime and dyadic Lifting the Exponent valuation formulas together with the prime-power rank formulas for $\varrho(p^k)$ and $\varrho(2^k)$.

**Main declarations**

- `lehmerRank`, `lehmerEntryVal`: rank of appearance $\varrho(m)$ and entry valuation $\kappa(p) = \nu_p(\widetilde{u}_{\varrho(p)})$ for `lehmerSeqInt`.
- `exists_pos_dvd_lehmerSeqInt`, `lehmerRank_pos`, `pos_and_coprime_of_lehmerRank_pos`, `dvd_lehmerSeqInt_lehmerRank`, `lehmerRank_le_of_dvd`: existence, positivity, coprimality, divisibility, and minimality of $\varrho(m)$ when $m \ge 1$ and $\gcd(m, |c_2|) = 1$.
- `three_le_lehmerRank_of_prime`, `three_le_lehmerRank_mul_of_prime`: lower bounds $\varrho(p) \ge 3$ and $\varrho(p) t \ge 3$ ($t \ge 1$) for primes $p$ coprime to $|c_2|$.
- `IsLehmerPair.dvd_lehmerSeqInt_iff`: divisibility characterization $(m : \mathbb{Z}) \mid \widetilde{u}_k \iff \gcd(m, |c_2|) = 1 \land \varrho(m) \mid k$.
- `IsLehmerPair.padicValInt_lehmerSeqInt_prime_mul`, `IsLehmerPair.padicValInt_lehmerSeqInt_mul_of_coprime`, `IsLehmerPair.lehmerRank_prime_pow`: odd-prime Lifting the Exponent and prime-power rank formula $\varrho(p^k) = p^{k - \kappa(p)} \varrho(p)$.
- `IsLehmerPair.padicValInt_two_lehmerSeqInt_two_mul`, `IsLehmerPair.padicValInt_two_lehmerSeqInt_mul_of_odd`, `IsLehmerPair.lehmerRank_two_pow`: dyadic Lifting the Exponent and dyadic rank formula $\varrho(2^k) = 2^{k - \nu_2(\widetilde{u}_{\varrho(4)})} \varrho(4)$ for $k \ge 2$.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*; [Vinson 1963](https://doi.org/10.1080/00150517.1963.12431578), *The Relation of the Period Modulo m to the Rank of Apparition of m in the Fibonacci Sequence*


### Rank-Fiber von Mangoldt Totient Asymptotics for Lehmer Sequences

`PaperLib.NumberTheory.LehmerSequence.RankVonMangoldt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/RankVonMangoldt.lean) · 5 public theorems · 0 definitions · 299 lines

This module compares the rank-fiber von Mangoldt sum $\Sigma_{\Lambda}(c_1, c_2; r)$ of a Lehmer pair $(\zeta, \eta, c_1, c_2)$ against $\log \|\phi_r(\zeta, \eta)\|$ and derives its Euler totient asymptotic and linear totient upper bound:

1. **Comparison with $\log \|\phi_r(\zeta, \eta)\|$**: for every $r \ge 13$, combining the prime-power rank-fiber decomposition with the primitive-part factorization $|\phi_r| = \lambda_r \Pi_r$ ($1 \le \lambda_r \le r$) yields $\bigl|\Sigma_{\Lambda}(c_1, c_2; r) - \log \|\phi_r(\zeta, \eta)\|\bigr| \le 2 \log r$; consequently there exists $C > 0$ such that $\bigl|\Sigma_{\Lambda}(c_1, c_2; r) - \log \|\phi_r(\zeta, \eta)\|\bigr| \le C \log(r + 1)$ for all $r \ge 1$.
2. **Conditional totient asymptotic and linear totient upper bound**: assuming $\bigl|\log \|1 - (\eta / \zeta)^d\|\bigr| \le C_0 \log(d + 1)$ for all $d \ge 1$ ($C_0 > 0$), there exist constants $C_1 > 0$ and $C_2 > 0$ such that for every $r \ge 1$, $\bigl|\Sigma_{\Lambda}(c_1, c_2; r) - \varphi(r) \log \|\zeta\|\bigr| \le C_1\, \tau(r) \log(r + 1)$ and $\Sigma_{\Lambda}(c_1, c_2; r) \le C_2\, \varphi(r)$.
3. **Unconditional totient asymptotic under strictly dominant modulus**: whenever $\|\eta\| < \|\zeta\|$, the open-disk logarithmic bound applies unconditionally, yielding $C_1 > 0$ and $C_2 > 0$ for all $r \ge 1$.

**Main declarations**

- `IsLehmerPair.abs_lehmerRankVonMangoldtSum_sub_log_norm_lehmerCyclotomicComplex_le`: explicit bound $\bigl|\Sigma_{\Lambda}(c_1, c_2; r) - \log \|\phi_r(\zeta, \eta)\|\bigr| \le 2 \log r$ for $r \ge 13$.
- `IsLehmerPair.exists_abs_lehmerRankVonMangoldtSum_sub_log_norm_lehmerCyclotomicComplex_le`: existence of $C > 0$ bounding $\bigl|\Sigma_{\Lambda}(c_1, c_2; r) - \log \|\phi_r(\zeta, \eta)\|\bigr|$ by $C \log(r + 1)$ for all $r \ge 1$.
- `IsLehmerPair.exists_abs_lehmerRankVonMangoldtSum_sub_totient_le_and_le_of_bound`, `IsLehmerPair.exists_abs_lehmerRankVonMangoldtSum_sub_totient_le_and_le_of_exists_bound`: totient asymptotic error bound $C_1\, \tau(r) \log(r + 1)$ and linear totient upper bound $C_2\, \varphi(r)$ for all $r \ge 1$ under an $O(\log(d + 1))$ bound on $\bigl|\log \|1 - (\eta / \zeta)^d\|\bigr|$.
- `IsLehmerPair.exists_abs_lehmerRankVonMangoldtSum_sub_totient_le_and_le_of_norm_lt`: unconditional totient asymptotic error bound and linear totient upper bound for all $r \ge 1$ when $\|\eta\| < \|\zeta\|$.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Stewart 2013](https://doi.org/10.1007/s11511-013-0105-y), *On divisors of Lucas and Lehmer numbers*; [Voutier 1995](https://doi.org/10.1090/s0025-5718-1995-1284673-6), *Primitive Divisors of Lucas and Lehmer Sequences*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*


### Carmichael's Primitive Divisor Theorem for Real Lehmer and Lucas Sequences

`PaperLib.NumberTheory.LehmerSequence.RealPrimitiveDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/RealPrimitiveDivisor.lean) · 20 public theorems · 1 definitions · 1,283 lines

This module proves Carmichael's 1913 Primitive Divisor Theorem under standard Lean axioms for real Lehmer pairs ($c_1 > 0$, $c_1 - 4 c_2 > 0$), real Lucas pairs ($P^2 - 4 Q > 0$), and the classical Fibonacci sequence `Nat.fib`:

1. **Dual Fibonacci pair and Fibonacci bridges**: introduces the dual Fibonacci Lehmer root `dualFibLehmerEta = -fibLehmerEta` forming a Lehmer pair with `(fibLehmerZeta, 5, 1)`, and identifies `lehmerSeqInt 1 (-1) k` and `lucasSeqInt 1 (-1) k` with `(Nat.fib k : ℤ)`.
2. **Real roots and factor comparison**: for any real Lehmer pair (`0 < c₁` and `0 < c₁ - 4 * c₂`), both roots $\zeta, \eta$ are real (`IsLehmerPair.exists_ofReal_eq_of_real`, `IsLehmerPair.im_eq_zero_of_real`), and every unit-circle factor `‖ζ - ω * η‖` is bounded below by `‖fibLehmerZeta - ω * fibLehmerEta‖` when `c₂ < 0` and by `‖fibLehmerZeta - ω * dualFibLehmerEta‖` when `0 < c₂`, yielding exact signed lower bounds (`IsLehmerPair.norm_lehmerCyclotomicComplex_fib_le_of_neg`, `IsLehmerPair.norm_lehmerCyclotomicComplex_dualFib_le_of_pos`, and `IsLehmerPair.norm_lehmerCyclotomicComplex_piecewise_le_of_real`) on `‖lehmerCyclotomicComplex ζ η k‖` for every $k \in \mathbb{N}$.
3. **Archimedean bound and Carmichael's theorem for $k \ge 13$**: combines the exact archimedean Möbius bound on the Fibonacci and dual-Fibonacci pairs (with direct evaluation at $k = 14$) and Stewart's extrinsic-factor bound $\lambda_k \le P^+(k / \gcd(k, 3))$ to prove $P^+(k / \gcd(k, 3)) < |\phi_k|$ and $1 < \Pi_k$, yielding a prime $p$ with $\varrho(p) = k$ (hence a primitive prime divisor of $\widetilde{u}_k$) for every real Lehmer pair and every $k \ge 13$, as well as a genuine `IsLucasPrimitiveDivisor` for every real Lucas pair ($0 < P^2 - 4 Q$) and every $m \ge 13$.
4. **Sharpness and Fibonacci specialization**: records concrete witnesses showing sharpness of $13 \le k$ (`k = 12` for Fibonacci), $0 < c_1 - 4 c_2$ (`(1, 2)` at `k = 13`), and $0 < c_1$ (`(-1, -2)` at `k = 13`), and deduces the exact characterization of primitive prime divisors of `Nat.fib j` for $j \ge 3$ ($j \ne 6$ and $j \ne 12$).

**Main declarations**

- `dualFibLehmerEta`, `dualFibLehmerEta_def`, `instIsLehmerPairDualFib`: dual Fibonacci root $(\sqrt{5} - 1) / 2$ and `IsLehmerPair fibLehmerZeta dualFibLehmerEta 5 1`.
- `lehmerSeqInt_fib_eq_natFib`, `lucasSeqInt_fib_eq_natFib`: exact identifications of `lehmerSeqInt 1 (-1)` and `lucasSeqInt 1 (-1)` with `Nat.fib`.
- `IsLehmerPair.exists_ofReal_eq_of_real`, `IsLehmerPair.im_eq_zero_of_real`, `IsLehmerPair.norm_lehmerCyclotomicComplex_fib_le_of_neg`, `IsLehmerPair.norm_lehmerCyclotomicComplex_dualFib_le_of_pos`, `IsLehmerPair.norm_lehmerCyclotomicComplex_piecewise_le_of_real`: real-rootedness and signed cyclotomic norm lower bounds for real Lehmer pairs ($c_1 > 0$, $c_1 - 4 c_2 > 0$).
- `IsLehmerPair.maxPrimeFac_lt_natAbs_lehmerCyclotomicInt_of_real`, `IsLehmerPair.one_lt_lehmerIntrinsicPart_of_real`, `IsLehmerPair.exists_prime_lehmerRank_eq_of_real`, `IsLehmerPair.exists_prime_dvd_lehmerSeqInt_and_forall_lt_not_dvd_of_real`: Carmichael's 1913 primitive divisor theorem for real Lehmer pairs ($c_1 > 0$, $c_1 - 4 c_2 > 0$, $k \ge 13$).
- `IsLucasPair.exists_isLucasPrimitiveDivisor_of_real`: Carmichael's 1913 primitive divisor theorem for real Lucas pairs ($P^2 - 4 Q > 0$, $m \ge 13$).
- `lehmerIntrinsicPart_fib_twelve`, `not_exists_prime_dvd_lehmerSeqInt_one_two_thirteen`, `not_exists_prime_dvd_lehmerSeqInt_neg_one_neg_two_thirteen`: sharpness witnesses for $13 \le k$, $0 < c_1 - 4 c_2$, and $0 < c_1$.
- `Nat.exists_prime_dvd_fib_and_forall_lt_not_dvd`, `Nat.not_exists_prime_dvd_fib_six`, `Nat.not_exists_prime_dvd_fib_twelve`, `Nat.exists_prime_dvd_fib_and_forall_lt_not_dvd_iff`: sharp primitive prime divisor theorem for Fibonacci numbers `Nat.fib`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Carmichael 1913](https://doi.org/10.2307/1967797), *On the Numerical Factors of the Arithmetic Forms α n ± β n*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*


### Regular, Delta-Regular, and Defective Integer Lucas Sequences

`PaperLib.NumberTheory.LehmerSequence.RegularLucas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/RegularLucas.lean) · 28 public theorems · 4 definitions · 370 lines

This module develops non-degeneracy, regularity, $\Delta$-regularity ($P^2 - 4 Q \ne 0$), strong divisibility, and $n$-defectiveness for integer Lucas sequences $(L_n(P, Q))_{n \ge 0}$ under standard Lean axioms.

**Main declarations**

- `LucasSequence.IsNonDegenerate`, `LucasSequence.IsRegular`, `LucasSequence.IsDeltaRegular`, `LucasSequence.IsDefective`: non-degeneracy, regularity, $\Delta$-regularity, and $n$-defectiveness of integer Lucas parameter pairs $(P, Q) \in \mathbb{Z}^2$.
- `LucasSequence.lucasSeqInt_four`, `LucasSequence.lucasSeqInt_six`, `LucasSequence.lucasSeqInt_neg_left`, `LucasSequence.lucasSeqInt_add_one`, `LucasSequence.lucasSeqInt_dvd_of_dvd`, `LucasSequence.IsRegular.gcd_lucasSeqInt`: closed forms at $n = 4, 6$, sign symmetry under $P \mapsto -P$, index-addition identity, index divisibility, and strong divisibility $\gcd(L_m, L_n) = |L_{\gcd(m, n)}|$.
- `LucasSequence.isDeltaRegular_iff_exists_isLucasPair`, `LucasSequence.isDeltaRegular_of_one_lt_natAbs_Q`, `LucasSequence.IsDeltaRegular.isLucasPrimitiveDivisor_iff_lucasRank`, `LucasSequence.IsDeltaRegular.isDefective_iff_forall_prime_rank`: bridge between `LucasSequence.IsDeltaRegular` and `IsLucasPair`, $|Q| > 1$ criterion, and rank-of-appearance characterizations of primitive prime divisors and $n$-defectiveness.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Abouzaid 2008](https://doi.org/10.5802/jtnb.545), *Les nombres de Lucas et Lehmer sans diviseur primitif*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*


### Scaling Reduction from Binary Recurrences to Lehmer Sequences

`PaperLib.NumberTheory.LehmerSequence.Scaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/Scaling.lean) · 18 public theorems · 1 definitions · 449 lines

This module develops finite-set least common multiples of integer-valued families and establishes the scaling reduction from non-degenerate integer homogeneous binary recurrence sequences $(u_k)_{k \ge 0}$ with nonzero parameters $(a_1, a_2, u_1)$ to integer Lehmer sequences $(\widetilde{u}_k)_{k \ge 0}$ with coprime parameters $(a_1^2 / b, -a_2 / b)$ where $b = \gcd(a_1^2, a_2)$. Specifically, it proves that the scaled characteristic roots $(\alpha / \sqrt{b}, \beta / \sqrt{b})$ form a Lehmer pair with strict dominant modulus $|\alpha / \sqrt{b}| > 1$, derives exact odd- and even-index scaling formulas expressing $u_k$ in terms of $\widetilde{u}_k$, and establishes a uniform linear logarithmic comparison between $\mathrm{lcm}(u_a : a \in A)$ and $\mathrm{lcm}(\widetilde{u}_a : a \in A)$ across all finite subsets $A \subseteq \{1, \dots, n\}$.

**Main declarations**

- `intFinsetLcm`: least common multiple in $\mathbb{N}$ of an integer-valued family over a finite index set, with $\mathrm{lcm}(\varnothing) = 1$.
- `binaryRecGcd_pos`: positivity $\gcd(a_1^2, a_2) \ge 1$ whenever $a_1 \ne 0$.
- `lehmerSeqComplex_comm`: symmetry of `lehmerSeqComplex` under swapping its two complex root arguments.
- `isLehmerPair_div_sqrt_gcd`, `one_lt_norm_div_sqrt_binaryRecGcd`: Lehmer pair property and strict dominant modulus bound $|\alpha / \sqrt{b}| > 1$ for scaled roots $(\alpha / \sqrt{b}, \beta / \sqrt{b})$ and integer parameters $(a_1^2 / b, -a_2 / b)$ where $b = \gcd(a_1^2, a_2)$.
- `homBinaryRec_eq_lehmerSeqInt_of_odd`, `homBinaryRec_eq_lehmerSeqInt_of_even`: odd- and even-index scaling identities relating `homBinaryRec` and `lehmerSeqInt`.
- `intFinsetLcm_homBinaryRec_pos`, `intFinsetLcm_lehmerSeqInt_pos`, `exists_abs_log_intFinsetLcm_homBinaryRec_sub_le`: positivity and uniform $O(n)$ logarithmic LCM comparison across finite subsets $A \subseteq \{1, \dots, n\}$.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [McDaniel 1991](https://doi.org/10.1080/00150517.1991.12429452), *The G.C.D. in Lucas Sequences and Lehmer Number Sequences*; [Ward 1955](https://doi.org/10.2307/1969677), *The Intrinsic Divisors of Lehmer Numbers*


### Unit-Circle Logarithmic Bounds and Unconditional Rank-Fiber Asymptotics

`PaperLib.NumberTheory.LehmerSequence.UnitCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/UnitCircle.lean) · 11 public theorems · 2 definitions · 407 lines

Flags: 2 results depend on megatheorems

This module completes the archimedean analysis of the rank-fiber von Mangoldt sum $\Sigma_{\Lambda}(c_1, c_2; r)$ for every Lehmer pair $(\zeta, \eta, c_1, c_2)$ — including the unit-circle regime $\|\eta\| = \|\zeta\|$ where $\eta / \zeta$ lies on the unit circle — via Baker–Wüstholz linear forms in logarithms:

1. **Algebraicity and non-torsion of $\eta / \zeta$**: for every Lehmer pair $(\zeta, \eta, c_1, c_2)$, the root ratio satisfies $\eta / \zeta + \zeta / \eta = (c_1 / c_2 - 2 : \mathbb{Q})$, hence $\eta / \zeta$ is algebraic of degree at most $2$ over $\mathbb{Q}$ and $(\eta / \zeta)^d \ne 1$ for every $d \ge 1$.
2. **Unit-circle non-vacuity witness**: the complex conjugate pair $\zeta = (1 + i\sqrt{7}) / 2$, $\eta = (1 - i\sqrt{7}) / 2$ with parameters $(c_1, c_2) = (1, 2)$ forms a genuine Lehmer pair with $\|\eta\| = \|\zeta\|$.
3. **Binary recurrence root-dominance helpers**: for an integer recurrence with $a_1 \ne 0$ and positive discriminant $a_1^2 + 4 a_2 > 0$, ordered characteristic roots $\|\beta\| \le \|\alpha\|$ satisfy strict dominance $\|\beta\| < \|\alpha\|$, which in turn forces $(\alpha / \beta)^m \ne 1$ for all $m \ge 1$.
4. **Unconditional logarithmic bound and rank-fiber asymptotics (`@[megatheorem_corollary]`)**: combining the open-disk bound (when $\|\eta\| < \|\zeta\|$) with the multiplicative Baker–Wüstholz lower bound on $\mathbb{Q}(\eta / \zeta)$ (when $\|\eta\| = \|\zeta\|$) yields $\bigl|\log \|1 - (\eta / \zeta)^d\|\bigr| \le C_0 \log(d + 1)$ for all $d \ge 1$, and hence the unconditional totient asymptotic $\bigl|\Sigma_{\Lambda}(c_1, c_2; r) - \varphi(r) \log \|\zeta\|\bigr| \le C_1\, \tau(r) \log(r + 1)$ and linear totient upper bound $\Sigma_{\Lambda}(c_1, c_2; r) \le C_2\, \varphi(r)$ for every Lehmer pair and all $r \ge 1$.

**Main declarations**

- `IsLehmerPair.div_add_inv_div_eq`: trace identity $\eta / \zeta + \zeta / \eta = (c_1 / c_2 - 2 : \mathbb{Q})$.
- `IsLehmerPair.isAlgebraic_eta_div_zeta`: algebraicity `IsAlgebraic ℚ (η / ζ)` via the quadratic $X^2 - (c_1 / c_2 - 2) X + 1 \in \mathbb{Q}[X]$.
- `IsLehmerPair.eta_div_zeta_pow_ne_one`: non-torsion $(\eta / \zeta)^d \ne 1$ for $d \ge 1$.
- `unitCircleLehmerZeta`, `unitCircleLehmerZeta_def`, `unitCircleLehmerEta`, `unitCircleLehmerEta_def`, `isLehmerPair_unitCircleLehmer`, `norm_unitCircleLehmerEta_eq_norm_zeta`: unit-circle Lehmer pair witness $\bigl((1 + i\sqrt{7}) / 2, (1 - i\sqrt{7}) / 2, 1, 2\bigr)$ with $\|\eta\| = \|\zeta\|$.
- `norm_charRoot_lt_of_disc_pos`, `div_pow_ne_one_of_norm_lt`: root-dominance and non-torsion helpers for integer binary recurrences with positive discriminant.
- `IsLehmerPair.exists_abs_log_norm_one_sub_div_pow_le`: unconditional existence of $C_0 > 0$ bounding $\bigl|\log \|1 - (\eta / \zeta)^d\|\bigr|$ by $C_0 \log(d + 1)$ for all $d \ge 1$ (`@[megatheorem_corollary]`).
- `IsLehmerPair.exists_abs_lehmerRankVonMangoldtSum_sub_totient_le_and_le`: unconditional totient asymptotic error bound $C_1\, \tau(r) \log(r + 1)$ and linear totient upper bound $C_2\, \varphi(r)$ for all $r \ge 1$ and every Lehmer pair (`@[megatheorem_corollary]`).

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Baker & Wüstholz 1993](https://doi.org/10.1515/crll.1993.442.19), *Logarithmic forms and group varieties.*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Stewart 2013](https://doi.org/10.1007/s11511-013-0105-y), *On divisors of Lucas and Lehmer numbers*; [Schinzel 1962](https://doi.org/10.1007/bf02591623), *The intrinsic divisors of Lehmer numbers in the case of negative discriminant*


### Norm-Minus-One Real Lucas Sequences, Binet Bounds, and Quadratic Norm Estimates

`PaperLib.NumberTheory.LehmerSequence.UnitLucas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LehmerSequence/UnitLucas.lean) · 49 public theorems · 3 definitions · 682 lines

This module develops the real characteristic roots $\alpha_r = \frac{r + \sqrt{r^2 + 4}}{2}$ and $\beta_r = \frac{r - \sqrt{r^2 + 4}}{2}$ of $X^2 - r X - 1 \in \mathbb{Z}[X]$ and the associated norm-minus-one integer Lucas sequence $U_n(r) = L_n(r, -1)$ (`lucasSeqInt r (-1) n`) under standard Lean axioms:

1. **Characteristic roots and enclosures**: algebraic identities $\alpha_r + \beta_r = r$, $\alpha_r - \beta_r = \sqrt{r^2 + 4}$, $\alpha_r \beta_r = -1$, $\beta_r = -\alpha_r^{-1}$, $\alpha_r^2 = r \alpha_r + 1$, $\beta_r^2 = r \beta_r + 1$, strict monotonicity of $r \mapsto \alpha_r$, golden-ratio specialization at $r = 1$, and root enclosures $\varphi \le \alpha_r$, $r < \alpha_r < r + 1$, and $|\beta_r| = \alpha_r^{-1} < 1$ for $r \ge 1$.
2. **Fibonacci bridges, positivity, and monotonicity**: specialization $U_n(1) = F_n$, evaluation $F_n(r) = U_n(r)$ of `Polynomial.fibonacciPoly`, nonnegativity, positivity, monotonicity, and strict monotonicity on $\{n \ge 1\}$ ($r \ge 2$) and $\{n \ge 2\}$ ($r \ge 1$).
3. **Real Binet formula and exponential growth**: division-free and fractional real Binet formulas, uniform power-difference bound $|\alpha_r^k - \beta_r^k| < 2 \alpha_r^s$, and exponential sandwich $\alpha_r^{n - 2} \le U_n(r) \le \alpha_r^{n - 1}$ for $r \ge 1$ and $n \ge 1$.
4. **Addition law, coprimality, and strong divisibility**: convolution identity $U_{m + k + 1}(r) = U_{k + 1}(r) U_{m + 1}(r) + U_k(r) U_m(r)$, consecutive coprimality, index divisibility, and strong divisibility $\gcd(U_n(r), U_m(r)) = |U_{\gcd(n, m)}(r)|$.
5. **Power linearization, irrationality, minimal polynomial, and quadratic norm bound**: $\alpha_r^n = U_n(r) \alpha_r + U_{n - 1}(r)$, irrationality of $\alpha_r$ and $\beta_r$ for $r \ge 1$, minimal-polynomial divisibility $X^2 - r X - 1 \mid P \iff P(\alpha_r) = 0 \iff P(\beta_r) = 0$ in $\mathbb{Z}[X]$, integrality of $P(\alpha_r) P(\beta_r)$, and the Galois norm lower bound $|P(\alpha_r)| \cdot |P(\beta_r)| \ge 1$ when $r \ge 1$ and $P(\alpha_r) \ne 0$.

**Main declarations**

- `lucasCharRootPos`, `lucasCharRootNeg`, `lucasCharRootPos_one`, `lucasCharRootNeg_one`.
- `lucasCharRootPos_add_neg`, `lucasCharRootPos_sub_neg`, `lucasCharRootPos_mul_neg`, `lucasCharRootNeg_eq_neg_inv`, `lucasCharRootNeg_pow_eq_neg_inv_pow`, `lucasCharRootPos_sq`, `lucasCharRootNeg_sq`.
- `lucasCharRootPos_mono`, `goldenRatio_le_lucasCharRootPos`, `one_lt_lucasCharRootPos`, `lt_lucasCharRootPos`, `lucasCharRootPos_lt_add_one`, `neg_one_lt_lucasCharRootNeg`, `lucasCharRootNeg_lt_zero`, `abs_lucasCharRootNeg`, `abs_lucasCharRootNeg_lt_one`.
- `lucasSeqInt_one_neg_one`, `eval_fibonacciPoly_eq_lucasSeqInt`, `lucasSeqInt_neg_one_nonneg`, `lucasSeqInt_neg_one_pos`, `lucasSeqInt_neg_one_mono`, `lucasSeqInt_neg_one_strictMonoOn_one`, `lucasSeqInt_neg_one_strictMonoOn_two`.
- `sub_mul_cast_lucasSeqInt_neg_one_real`, `cast_lucasSeqInt_neg_one_real`, `abs_pow_sub_pow_lucasCharRoot_lt_two_mul`, `lucasCharRootPos_zpow_sub_two_le`, `le_lucasCharRootPos_pow_sub_one`.
- `lucasSeqInt_neg_one_add`, `isCoprime_lucasSeqInt_neg_one_succ`, `lucasSeqInt_neg_one_dvd_of_dvd`, `gcd_lucasSeqInt_neg_one`, `natCast_gcd_lucasSeqInt_neg_one`.
- `lucasCharRootPos_pow_eq`, `lucasCharRootNeg_pow_eq`, `irrational_lucasCharRootPos`, `irrational_lucasCharRootNeg`, `lucasCharPoly_dvd_iff_aeval_lucasCharRootPos_eq_zero`, `aeval_lucasCharRootNeg_eq_zero_iff`, `exists_int_eq_aeval_mul_aeval_lucasCharRoot`, `one_le_abs_aeval_mul_abs_aeval_lucasCharRoot`.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [McIntosh & Roettger 2007](https://doi.org/10.1090/s0025-5718-07-01955-2), *A search for Fibonacci-Wieferich and Wolstenholme primes*; [Carmichael 1913](https://doi.org/10.2307/1967797), *On the Numerical Factors of the Arithmetic Forms α n ± β n*


