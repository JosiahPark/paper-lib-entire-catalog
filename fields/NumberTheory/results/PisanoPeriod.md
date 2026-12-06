# Pisano Period

Area `PaperLib.NumberTheory.PisanoPeriod` of DeepMind's PaperLib: 7 modules, 307 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 53 | Pisano Periods of Fibonacci and Lucas Sequences |
| `Carmichael` | 8 | Williams' Congruence and Carmichael's Theorem for Fibonacci Numbers |
| `Defs` | 90 | Foundations of Pisano Periods, $K$-Fibonacci Sequences, and Transition Matrices |
| `Divisibility` | 42 | Matrix Characterization, Divisibility Laws, LCM Decomposition, and Wyler's Theorem |
| `General` | 44 | Generalized Horadam Pisano Periods and Fibonacci Order of Apparition |
| `PrimePower` | 28 | Lifting the Exponent, Prime-Power Lifting, and Odd-Modulus Order Classification |
| `Williams` | 42 | Williams' Prime Classification, Dyadic $K$-Periods, Carmichael's $\Lambda$, and the $6 m$ Bound |

### Pisano Periods of Fibonacci and Lucas Sequences

`PaperLib.NumberTheory.PisanoPeriod.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PisanoPeriod/Basic.lean) · 53 public theorems · 2 definitions · 815 lines

Flags: 2 formalization caveats

This module develops the theory of **Pisano periods** for the Fibonacci sequence `Nat.fib` and the companion Lucas sequence `Nat.lucas` modulo `d : ℕ`:

- `Nat.pisanoFib d` ($\pi(d)$) is the least positive period of `n ↦ (fib n : ZMod d)` for `0 < d` (and `0` at the boundary `d = 0`).
- `Nat.pisanoLucas d` ($\pi_L(d)$) is the least positive period of `n ↦ (lucas n : ZMod d)` for `0 < d` (and `0` at `d = 0`).

**Main declarations**

- `Nat.periodic_zmod_fib`, `Nat.periodic_zmod_lucas`: existence of positive periods modulo `d > 0`.
- `Nat.pisanoFib`, `Nat.pisanoLucas`: Fibonacci and Lucas Pisano periods (guarded by `0` at `d = 0`).
- `Nat.isLeastPosPeriod_zmod_fib`, `Nat.isLeastPosPeriod_zmod_lucas`, `Nat.pisanoFib_dvd_iff_periodic`, `Nat.pisanoLucas_dvd_iff_periodic`: least-period and divisibility characterizations.
- `Nat.three_le_pisanoFib`, `Nat.three_le_pisanoLucas`, `Nat.pisanoFib_dvd_of_dvd`, `Nat.pisanoLucas_dvd_of_dvd`: lower bounds for `d ≥ 2` and divisibility monotonicity.
- `Nat.pisanoLucas_dvd_pisanoFib`, `Nat.pisanoFib_eq_pisanoLucas`, `Nat.pisanoFib_five_ne_pisanoLucas_five`, `Nat.lucas_mul_pisanoLucas_sub_one_zmod`, `Nat.lucas_mul_pisanoLucas_sub_one_modEq`: Wall's Fibonacci–Lucas period laws.
- `Nat.pisanoFib_dvd_prime_sub_one`, `Nat.pisanoLucas_dvd_prime_sub_one`: Wall's prime divisibility theorem for `p ≡ 9 [MOD 10]`.
- `Nat.four_mul_periodic_zmod_fib_two_mul`, `Nat.eight_mul_add_four_periodic_zmod_fib_two_mul_add_one`, `Nat.pisanoFib_fib_two_mul`, `Nat.pisanoFib_fib_two_mul_add_one`, `Nat.pisanoFib_fib_two_ne_four`, `Nat.pisanoFib_fib_three_ne_twelve`: Ehrlich's Pisano period formulas and $j = 1$ sharpness.

**Literature-linked results**

- *theorem, close match* — Existence and positivity of Fibonacci and Lucas Pisano periods, divisibility of periods under modulus divisibility, Chinese remainder LCM law, and parity/small-modulus formulas. (53 declarations; Wall 1960; McDaniel 1991; Everest, van der Poorten, Shparlinski & Ward 2003)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Wall 1960](https://doi.org/10.1080/00029890.1960.11989541), *Fibonacci Series Modulo m*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [McDaniel 1991](https://doi.org/10.1080/00150517.1991.12429452), *The G.C.D. in Lucas Sequences and Lehmer Number Sequences*


### Williams' Congruence and Carmichael's Theorem for Fibonacci Numbers

`PaperLib.NumberTheory.PisanoPeriod.Carmichael` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PisanoPeriod/Carmichael.lean) · 8 public theorems · 0 definitions · 970 lines

This module establishes the direct bridge between the Fibonacci numbers `Nat.fib` / `Int.fib` and the integer Lucas and Lehmer sequences at parameters $(P, Q) = (1, -1)$ / $(c_1, c_2) = (1, -1)$, proves Williams' prime-index Fibonacci congruence modulo every odd prime $p$, and proves Carmichael's primitive prime divisor theorem for `Nat.fib` under standard Lean axioms:

1. **Sequence identifications**: $(F_n : \mathbb{Z}) = L_n(1, -1) = \widetilde{u}_n(1, -1)$ for every $n \in \mathbb{N}$.
2. **Williams' Theorem**: for every odd prime $p \ne 2$, $(p : \mathbb{Z}) \mid \mathrm{Int.fib}(p - (\tfrac{5}{p}))$ and $p \mid F_{(p - (5/p))_+}$.
3. **Carmichael's Theorem**: for every $n \notin \{0, 1, 2, 6, 12\}$, there exists a prime $p$ dividing $F_n$ that does not divide $F_m$ for any $1 \le m < n$.
4. **Sharpness and concrete witnesses**: $n = 12$ has $F_{12} = 144$ with every prime factor dividing an earlier $F_m$, $233$ is a primitive prime divisor of $F_{13}$, and Williams' congruences at $p = 5, 7, 11$ realize the Legendre symbol values $0, -1, 1$.

**Main declarations**

- `Nat.fib_eq_lucasSeqInt`: identification $(F_n : \mathbb{Z}) = L_n(1, -1)$.
- `Nat.fib_eq_lehmerSeqInt`: identification $(F_n : \mathbb{Z}) = \widetilde{u}_n(1, -1)$.
- `Nat.prime_dvd_fib_sub_legendreSym`: Williams' theorem for `Nat.fib` at odd primes.
- `Nat.prime_dvd_intFib_sub_legendreSym`: Williams' theorem for `Int.fib` at odd primes.
- `Nat.exists_prime_dvd_fib_and_not_dvd_lt`: Carmichael's primitive prime divisor theorem for `Nat.fib` ($n \notin \{0, 1, 2, 6, 12\}$).
- `Nat.fib_twelve_no_primitive_prime_divisor`: sharpness witness at $n = 12$.
- `Nat.fib_thirteen_primitive_prime_divisor`: primitive prime divisor witness $233 \mid F_{13}$.
- `Nat.williams_fib_witnesses`: concrete Williams divisibility witnesses at $p = 5, 7, 11$.

**Literature-linked results**

- *theorem, close match* — Specialization of Lucas-Lehmer sequences at (1, -1) to Fibonacci/Lucas numbers, Legendre-symbol prime congruences, and Carmichael primitive divisor consequences. (8 declarations; Carmichael 1913; Lehmer 1930; Wall 1960)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Carmichael 1913](https://doi.org/10.2307/1967797), *On the Numerical Factors of the Arithmetic Forms α n ± β n*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Wall 1960](https://doi.org/10.1080/00029890.1960.11989541), *Fibonacci Series Modulo m*


### Foundations of Pisano Periods, $K$-Fibonacci Sequences, and Transition Matrices

`PaperLib.NumberTheory.PisanoPeriod.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PisanoPeriod/Defs.lean) · 90 public theorems · 9 definitions · 1,356 lines

Flags: 6 formalization caveats

This module establishes the core definitions and algebraic API for the modular periodicity of second-order linear recurrences `horadam 0 1 a b`, building on `LinearRecurrence.kFib` and `LinearRecurrence.kLucas` from `PaperLib.Algebra.LinearRecurrence.MetallicPell`:

1. **$K$-Fibonacci and $K$-Lucas extensions**: small-index evaluations `kFib_three`--`kFib_six`, `kFib_zero_param`, `kLucas_eq_kFib_add`, and the two-sided integer extension `LinearRecurrence.kFibInt` together with its `Int.fib` specialization and Cassini--Simson identities.
2. **The $(a, b)$-Fibonacci transition matrix** (`LinearRecurrence.abFibMatrix`), its determinant `-b`, homomorphism functoriality, vector and matrix power formulas, and the Horadam Cassini--Simson identity.
3. **Pure Pisano invariants** for moduli `m ≥ 1` with `Nat.Coprime b.natAbs m`: the Pisano period `LinearRecurrence.pisanoPeriod`, rank of appearance `LinearRecurrence.pisanoRank`, Pisano order `LinearRecurrence.pisanoOrder`, and Pisano residue `LinearRecurrence.pisanoResidue`.
4. **Eventual Pisano invariants** for arbitrary `(a, b)` and `m ≥ 1` without coprimality: `LinearRecurrence.eventualPisanoPeriod`, `LinearRecurrence.eventualPisanoPreperiod`, and `LinearRecurrence.eventualPisanoOrder`, coinciding with the pure invariants whenever `Nat.Coprime b.natAbs m`.

**Main declarations**

- `LinearRecurrence.kFib_three`, `LinearRecurrence.kFib_four`, `LinearRecurrence.kFib_five`, `LinearRecurrence.kFib_six`, `LinearRecurrence.kFib_zero_param`, `LinearRecurrence.kLucas_eq_kFib_add`, `LinearRecurrence.kFib_sq_sub_mul`: supplementary $K$-Fibonacci and $K$-Lucas identities.
- `LinearRecurrence.kFibInt`, `LinearRecurrence.kFibInt_def`, `LinearRecurrence.kFibInt_natCast`, `LinearRecurrence.kFibInt_neg_natCast`, `LinearRecurrence.kFibInt_add_two`, `LinearRecurrence.kFibInt_neg`, `LinearRecurrence.kFibInt_one_eq_fib`, `LinearRecurrence.kFibInt_sq_sub_mul`: two-sided integer extension of `kFib`.
- `LinearRecurrence.abFibMatrix`, `LinearRecurrence.abFibMatrix_def`, `LinearRecurrence.det_abFibMatrix`, `LinearRecurrence.map_abFibMatrix`, `LinearRecurrence.abFibMatrix_pow_mulVec_one_zero`, `LinearRecurrence.abFibMatrix_pow_eq`, `LinearRecurrence.abFibMatrix_kFib_pow_eq`, `LinearRecurrence.horadam_sq_sub_mul`: transition matrix, powers, and Cassini--Simson identity.
- `LinearRecurrence.pisanoPeriod`, `LinearRecurrence.pisanoRank`, `LinearRecurrence.pisanoOrder`, `LinearRecurrence.pisanoResidue`: pure Pisano invariants and their existence, minimality, unit, and boundary APIs.
- `LinearRecurrence.eventualPisanoPeriod`, `LinearRecurrence.eventualPisanoPreperiod`, `LinearRecurrence.eventualPisanoOrder`: eventual Pisano invariants for general `(a, b)` and bridge to the coprime case.

**Literature-linked results**

- *theorem, close match* — Companion matrix power formulas, Cassini-type determinant identities, coprime pure periodicity, and eventual periodicity modulo arbitrary positive integers. (90 declarations; Wall 1960; Durst 1961; McDaniel 1991)

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Wall 1960](https://doi.org/10.1080/00029890.1960.11989541), *Fibonacci Series Modulo m*; [Durst 1961](https://doi.org/10.2140/pjm.1961.11.489), *Exceptional real Lucas sequences*; [McDaniel 1991](https://doi.org/10.1080/00150517.1991.12429452), *The G.C.D. in Lucas Sequences and Lehmer Number Sequences*


### Matrix Characterization, Divisibility Laws, LCM Decomposition, and Wyler's Theorem

`PaperLib.NumberTheory.PisanoPeriod.Divisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PisanoPeriod/Divisibility.lean) · 42 public theorems · 0 definitions · 1,005 lines

This module develops the structural divisibility theory and Wyler's order classification for modular Horadam sequences `horadam 0 1 a b` and $K$-Fibonacci sequences `kFib K`, building on `PaperLib.NumberTheory.PisanoPeriod.Defs`:

1. **Matrix and periodicity characterizations**: boundary-congruence divisibility criteria and the exact equivalence `abFibMatrix (a : ZMod m) (b : ZMod m) ^ k = 1 ↔ pisanoPeriod a b m ∣ k`.
2. **Rank shift, subtraction, and rank divisibility**: shift and subtraction formulas in `ZMod m`, multiplicative-index formulas along `q * pisanoRank a b m`, the fundamental divisibility equivalence `m ∣ horadam 0 1 a b k ↔ pisanoRank a b m ∣ k` (and specializations to `kFib` and `Nat.fib`), and unconditional `pisanoRank_dvd_pisanoPeriod`.
3. **Pisano order characterization and `π = α * β`**: identification of `pisanoOrder a b m` with `pisanoPeriod a b m / pisanoRank a b m` and `orderOf (pisanoResidue a b m)`, together with `pisanoPeriod_eq_pisanoRank_mul_pisanoOrder` for all `a, b, m`.
4. **Modulus monotonicity and LCM laws**: divisibility monotonicity across `d ∣ m`, binary LCM laws for `pisanoRank` and `pisanoPeriod`, and prime-power factorization decompositions.
5. **$K$-Fibonacci negative-index and reflection identities**: two-sided integer periodicity of `kFibInt` modulo `m` and reflection identities for `pisanoPeriod K 1 m - n` and `pisanoRank K 1 m - n`.
6. **General Renault bound and Wyler's theorem**: `pisanoOrder a b m ∣ 2 * orderOf (-b : ZMod m)`, exact dichotomy `pisanoOrder a b m ∈ {r, 2 * r}`, and the complete classification of `pisanoOrder K 1 m` on general moduli and odd prime powers.

**Main declarations**

- `PaperLib.LinearRecurrence.pisanoPeriod_dvd_of_zmod_eq`, `PaperLib.LinearRecurrence.abFibMatrix_pow_eq_one_iff`, `PaperLib.LinearRecurrence.abFibMatrix_pow_pisanoPeriod`: matrix and periodicity criteria.
- `PaperLib.LinearRecurrence.horadam_zmod_add_pisanoRank`, `PaperLib.LinearRecurrence.horadam_zmod_sub_pisanoRank`, `PaperLib.LinearRecurrence.kFib_zmod_sub_pisanoRank`, `PaperLib.LinearRecurrence.horadam_zmod_mul_pisanoRank_add`, `PaperLib.LinearRecurrence.horadam_zmod_mul_pisanoRank_add_one`: rank-shift and subtraction laws.
- `PaperLib.LinearRecurrence.horadam_zmod_eq_zero_iff_pisanoRank_dvd`, `PaperLib.LinearRecurrence.dvd_horadam_iff_pisanoRank_dvd`, `PaperLib.LinearRecurrence.kFib_zmod_eq_zero_iff_pisanoRank_dvd`, `PaperLib.LinearRecurrence.dvd_kFib_iff_pisanoRank_dvd`, `PaperLib.LinearRecurrence.fib_dvd_iff_pisanoRank_dvd`, `PaperLib.LinearRecurrence.pisanoRank_dvd_pisanoPeriod`: rank divisibility laws.
- `PaperLib.LinearRecurrence.pisanoOrder_eq_div`, `PaperLib.LinearRecurrence.pisanoPeriod_eq_pisanoRank_mul_pisanoOrder`, `PaperLib.LinearRecurrence.pisanoOrder_eq_orderOf_pisanoResidue`, `PaperLib.LinearRecurrence.pisanoResidue_pow_pisanoOrder`: order characterization and `π = α * β`.
- `PaperLib.LinearRecurrence.pisanoRank_dvd_of_dvd`, `PaperLib.LinearRecurrence.pisanoPeriod_dvd_of_dvd`, `PaperLib.LinearRecurrence.pisanoRank_lcm`, `PaperLib.LinearRecurrence.pisanoPeriod_lcm`, `PaperLib.LinearRecurrence.pisanoRank_eq_lcm_primeFactors`, `PaperLib.LinearRecurrence.pisanoPeriod_eq_lcm_primeFactors`: modulus monotonicity and LCM laws.
- `PaperLib.LinearRecurrence.kFib_pisanoPeriod_sub`, `PaperLib.LinearRecurrence.kFib_pisanoRank_sub`, `PaperLib.LinearRecurrence.kFibInt_zmod_periodic_pisanoPeriod`: $K$-Fibonacci reflection and two-sided periodicity identities.
- `PaperLib.LinearRecurrence.pisanoOrder_dvd_two_mul_orderOf`, `PaperLib.LinearRecurrence.pisanoOrder_eq_or_eq_two_mul`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_dvd_four`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_mem`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_of_odd_pisanoRank_le_two`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_of_odd_pisanoRank`, `PaperLib.LinearRecurrence.pisanoPeriod_kFib_of_odd_pisanoRank`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_of_even_pisanoRank`, `PaperLib.LinearRecurrence.pisanoResidue_kFib_of_even_pisanoRank_odd_prime_pow`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_odd_prime_pow_eq_four_iff`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_odd_prime_pow_eq_two_iff`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_odd_prime_pow_eq_one_iff`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_odd_prime_eq_four_iff`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_odd_prime_eq_two_iff`, `PaperLib.LinearRecurrence.pisanoOrder_kFib_odd_prime_eq_one_iff`: Renault bound and Wyler's theorem.
- Concrete non-vacuity checks are included at the end of the file as `example` blocks.

**Literature-linked results**

- *theorem, close match* — Matrix-order characterization of Pisano periods, relation pi = alpha * beta between period, rank of appearance, and order, LCM coprime decomposition, and Wyler's order classification (`beta in {1, 2, 4}`). (42 declarations; Wall 1960; McDaniel 1991; Durst 1961)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Wall 1960](https://doi.org/10.1080/00029890.1960.11989541), *Fibonacci Series Modulo m*; [McDaniel 1991](https://doi.org/10.1080/00150517.1991.12429452), *The G.C.D. in Lucas Sequences and Lehmer Number Sequences*; [Durst 1961](https://doi.org/10.2140/pjm.1961.11.489), *Exceptional real Lucas sequences*


### Generalized Horadam Pisano Periods and Fibonacci Order of Apparition

`PaperLib.NumberTheory.PisanoPeriod.General` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PisanoPeriod/General.lean) · 44 public theorems · 2 definitions · 851 lines

Flags: 2 formalization caveats

This module extends `PaperLib.NumberTheory.PisanoPeriod.Basic` in two complementary directions:

1. **Generalized $(a, b)$-Fibonacci (Horadam) Pisano periods (`Int.pisanoHoradam`)**: the least positive period of `n ↦ (LinearRecurrence.horadam a b 1 1 n : ZMod d)` for arbitrary integers `a b : ℤ` modulo `d > 0` (guarded by `0` at `d = 0`). We prove unconditional periodicity via the pigeonhole principle on `(ZMod d) × (ZMod d)`, establish the `Function.IsLeastPosPeriod`, divisibility, and congruence APIs, prove that `Int.pisanoHoradam a b d ≠ 2` unconditionally, specialize to `Nat.pisanoFib`, `Nat.pisanoLucas`, and scalar multiples `Int.pisanoHoradam 0 b d`, and establish exact shift invariance `Int.pisanoHoradam b (a + b) d = Int.pisanoHoradam a b d`.
2. **Parity of `Nat.pisanoFib` and the order of apparition `Nat.fibApparition`** ($z(d)$): following Trojovský, we prove `Even (Nat.pisanoFib d)` for all `d ≥ 3` (with sharpness at `d = 2`), define the least positive index `Nat.fibApparition d` with `d ∣ fib (fibApparition d)`, prove `fibApparition d ∣ n ↔ d ∣ fib n`, show that the number of multiples of `d` in one Pisano period `[0, pisanoFib d)` equals `pisanoFib d / fibApparition d`, and prove `pisanoFib d / fibApparition d ∈ {1, 2, 4}` for `d ≥ 3` with equality to `4` if and only if `Odd (fibApparition d)` (alongside concrete witnesses realizing `1`, `2`, `4`, and sharpness at `d = 2`).

**Main declarations**

- `Int.periodic_zmod_horadam`, `Int.periodic_zmod_horadam_iff`, `Int.pisanoHoradam`, `Int.pisanoHoradam_def`, `Int.isLeastPosPeriod_zmod_horadam`, `Int.pisanoHoradam_dvd_iff_periodic`, `Int.pisanoHoradam_dvd_of_dvd`, `Int.pisanoHoradam_ne_two`, `Int.pisanoHoradam_zero_one_eq_pisanoFib`, `Int.pisanoHoradam_two_one_eq_pisanoLucas`, `Int.pisanoHoradam_shift`, `Int.pisanoHoradam_zero_mul_of_isUnit`, `Int.pisanoHoradam_zero_mul`.
- `Nat.even_pisanoFib`, `Nat.not_even_pisanoFib_two`, `Nat.fibApparition`, `Nat.fibApparition_def`, `Nat.fibApparition_dvd_iff`, `Nat.fibApparition_dvd_pisanoFib`, `Nat.card_filter_dvd_pisanoFib`, `Nat.pisanoFib_div_fibApparition_mem`, `Nat.pisanoFib_div_fibApparition_eq_four_iff`.

**Literature-linked results**

- *theorem, close match* — Divisibility criterion d | F_n &lt;-> z(d) | n, divisibility of pi(d) by z(d), ratio bounds in {1, 2, 4}, and invariance laws for generalized Pisano periods. (44 declarations; Wall 1960; McDaniel 1991)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Wall 1960](https://doi.org/10.1080/00029890.1960.11989541), *Fibonacci Series Modulo m*; [McDaniel 1991](https://doi.org/10.1080/00150517.1991.12429452), *The G.C.D. in Lucas Sequences and Lehmer Number Sequences*


### Lifting the Exponent, Prime-Power Lifting, and Odd-Modulus Order Classification

`PaperLib.NumberTheory.PisanoPeriod.PrimePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PisanoPeriod/PrimePower.lean) · 28 public theorems · 1 definitions · 1,499 lines

This module develops $p$-adic Lifting the Exponent (LTE) for modular Horadam sequences `horadam 0 1 a b`, prime-power lifting for Pisano periods and ranks of appearance (including Renault's dyadic stabilization laws), and the resulting invariance and rank classification of the Pisano order `pisanoOrder K 1 m` on odd prime powers and general odd moduli:

1. **Lifting the Exponent for `horadam 0 1 a b`**: binomial expansion of `abFibMatrix a b ^ d` in the form `w • 1 + u • J`, proving exact $p$-adic valuation lifting at odd primes and in both dyadic regimes (`v₂(U_{α(2)}) ≥ 2` and `v₂(U_{α(2)}) = 1`).
2. **Prime-power rank and period lifting**: step dichotomies `pisanoPeriod a b (p ^ (e + 1)) ∈ {pisanoPeriod a b (p ^ e), p * pisanoPeriod a b (p ^ e)}` and similarly for `pisanoRank`, together with exact stabilization-exponent formulas at odd primes and powers of `2`, and Renault's dyadic `IsGreatest` stabilization formulas for `2 ^ e`.
3. **Odd-modulus Pisano order classification**: `pisanoOrder K 1 (p ^ e) = pisanoOrder K 1 p` for odd primes `p`, and the three-way characterization of `pisanoOrder K 1 m ∈ {1, 2, 4}` for every odd `m ≥ 1` alongside prime-factor characterizations for orders `1` and `4`.

**Main declarations**

- `LinearRecurrence.abFibMatrix_pow_eq_smul_add`, `LinearRecurrence.not_prime_dvd_horadam_pisanoRank_add_one`: matrix decomposition at a modular zero index and non-divisibility of the companion entry.
- `LinearRecurrence.padicValInt_horadam_mul_pisanoRank_of_odd`, `LinearRecurrence.padicValInt_two_horadam_mul_pisanoRank_of_ge_two`, `LinearRecurrence.padicValInt_two_horadam_mul_pisanoRank_of_eq_one_odd`, `LinearRecurrence.four_dvd_horadam_two_mul_pisanoRank_two`, `LinearRecurrence.padicValInt_two_horadam_mul_pisanoRank_of_eq_one_even`: odd-prime and dyadic Lifting the Exponent formulas for `horadam 0 1 a b`.
- `LinearRecurrence.pisanoPeriod_prime_pow_succ_cases`, `LinearRecurrence.pisanoPeriod_prime_pow_eq_pow_mul`, `LinearRecurrence.pisanoRank_prime_pow_succ_cases`, `LinearRecurrence.pisanoRank_prime_pow_eq_pow_mul`, `LinearRecurrence.pisanoPeriod_odd_prime_pow_eq`, `LinearRecurrence.pisanoPeriod_four_cases`, `LinearRecurrence.pisanoPeriod_two_pow_eq`: prime-power lifting laws.
- `LinearRecurrence.pisanoPeriod_two_pow_eq_max`, `LinearRecurrence.pisanoRank_two_pow_eq_max`, `LinearRecurrence.pisanoPeriod_kFib_two_pow_eq_max`, `LinearRecurrence.pisanoRank_kFib_two_pow_eq_max`: Renault's dyadic stabilization laws.
- `LinearRecurrence.pisanoOrder_kFib_odd_prime_pow`, `LinearRecurrence.pisanoOrder_kFib_eq_four_iff_odd_rank`, `LinearRecurrence.pisanoOrder_kFib_eq_four_iff`, `LinearRecurrence.pisanoOrder_kFib_eq_two_iff_of_odd`, `LinearRecurrence.pisanoOrder_kFib_eq_one_iff_of_odd`, `LinearRecurrence.pisanoOrder_kFib_eq_one_iff_forall_primeFactors_of_odd`, `LinearRecurrence.pisanoOrder_kFib_eq_four_iff_forall_primeFactors_of_odd`: odd prime-power order invariance and odd-modulus order classification.
- `LinearRecurrence.pisano_fib_twentyfive_witness`, `LinearRecurrence.pisano_fib_dyadic_witness`, `LinearRecurrence.pisano_fib_odd_order_witnesses`: non-vacuity and concrete witnesses.

**Literature-linked results**

- *theorem, close match* — p-adic Lifting-the-Exponent formulas for Horadam sequences, prime-power lifting laws for Pisano ranks and periods, and odd-modulus order classification. (28 declarations; Wall 1960; Carmichael 1913; McDaniel 1991)

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Wall 1960](https://doi.org/10.1080/00029890.1960.11989541), *Fibonacci Series Modulo m*; [Carmichael 1913](https://doi.org/10.2307/1967797), *On the Numerical Factors of the Arithmetic Forms α n ± β n*; [McDaniel 1991](https://doi.org/10.1080/00150517.1991.12429452), *The G.C.D. in Lucas Sequences and Lehmer Number Sequences*


### Williams' Prime Classification, Dyadic $K$-Periods, Carmichael's $\Lambda$, and the $6 m$ Bound

`PaperLib.NumberTheory.PisanoPeriod.Williams` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PisanoPeriod/Williams.lean) · 42 public theorems · 3 definitions · 1,390 lines

Flags: 1 formalization caveat

This module develops Williams' prime classification and congruences for Horadam and $K$-Fibonacci sequences, explicit dyadic period formulas and universal evenness for `m ≥ 3`, Carmichael's universal period-multiple function `carmichaelLambda`, and the sharp linear period bound `pisanoPeriod K 1 m ≤ 6 * m`:

1. **Prime `p = 2`**: exact formulas for `pisanoRank a b 2` and `pisanoPeriod a b 2` according to the parity of `a` whenever `Nat.Coprime b.natAbs 2`.
2. **Williams' prime classification at odd primes `p ≠ 2`**: using `QuadraticAlgebra (ZMod p) Δ 0`, proves the universal congruence `(horadam 0 1 a b p : ZMod p) = (legendreSym p Δ : ZMod p)` for `Δ = a ^ 2 + 4 * b`, together with exact divisibility and matrix-power laws in all three Legendre cases (`legendreSym p Δ = 1`, `-1`, `0`) and specialization to `Nat.fib` and `kFib`.
3. **Dyadic $K$-Fibonacci periods and universal evenness**: exact evaluations of `pisanoPeriod K 1 4`, `pisanoRank K 1 4`, and `pisanoOrder K 1 4` by `v₂(K)`, dyadic divisibility `pisanoPeriod K 1 (2 ^ e) ∣ 2 ^ e` (`Even K`) and `∣ 3 * 2 ^ (e - 1)` (`Odd K`), and universal evenness `3 ≤ m → Even (pisanoPeriod K 1 m)`.
4. **Carmichael's universal period multiple `carmichaelLambda`**: explicit prime-power and LCM upper multiples dividing zero-free periods (`pisanoPeriod a b m ∣ carmichaelLambda a b m`).
5. **Sharp linear bound `pisanoPeriod K 1 m ≤ 6 * m`**: proved for all `K : ℤ` and `m : ℕ`, with sharpness equality realized at `K = 1` and `m = 2 * 5 ^ e` (`e ≥ 1`).

**Main declarations**

- `LinearRecurrence.pisanoRank_two_of_even`, `LinearRecurrence.pisanoPeriod_two_of_even`, `LinearRecurrence.pisanoRank_two_of_odd`, `LinearRecurrence.pisanoPeriod_two_of_odd`: classification at `p = 2`.
- `LinearRecurrence.horadam_prime_eq_legendreSym`, `LinearRecurrence.abFibMatrix_pow_sub_one_of_legendreSym_eq_one`, `LinearRecurrence.pisanoPeriod_dvd_sub_one_of_legendreSym_eq_one`, `LinearRecurrence.pisanoRank_dvd_sub_one_of_legendreSym_eq_one`, `LinearRecurrence.abFibMatrix_pow_add_one_of_legendreSym_eq_neg_one`, `LinearRecurrence.pisanoRank_dvd_add_one_of_legendreSym_eq_neg_one`, `LinearRecurrence.pisanoPeriod_dvd_orderOf_mul_add_one_of_legendreSym_eq_neg_one`, `LinearRecurrence.pisanoPeriod_dvd_sq_sub_one_of_legendreSym_eq_neg_one`, `LinearRecurrence.pisanoPeriod_kFib_dvd_two_mul_add_one_of_legendreSym_eq_neg_one`, `LinearRecurrence.horadam_zmod_eq_mul_div_two_of_dvd_disc`, `LinearRecurrence.pisanoRank_eq_self_of_dvd_disc`, `LinearRecurrence.pisanoPeriod_eq_mul_orderOf_of_dvd_disc`, `LinearRecurrence.pisanoPeriod_dvd_mul_sub_one_of_dvd_disc`, `LinearRecurrence.pisanoPeriod_kFib_eq_four_mul_of_dvd_disc`, `LinearRecurrence.fib_prime_eq_legendreSym`, `LinearRecurrence.pisanoRank_fib_dvd_sub_legendreSym`: Williams' odd-prime theory.
- `LinearRecurrence.pisanoPeriod_kFib_four_of_four_dvd`, `LinearRecurrence.pisanoPeriod_kFib_four_of_two_dvd_not_four_dvd`, `LinearRecurrence.pisanoPeriod_kFib_four_of_not_two_dvd`, `LinearRecurrence.pisanoPeriod_kFib_two_pow_dvd_of_even`, `LinearRecurrence.pisanoPeriod_kFib_two_pow_dvd_of_odd`, `LinearRecurrence.even_pisanoPeriod_kFib_odd_prime`, `LinearRecurrence.even_pisanoPeriod_kFib`: dyadic periods and universal evenness.
- `LinearRecurrence.carmichaelPrimePow`, `LinearRecurrence.carmichaelLambda`, `LinearRecurrence.pisanoPeriod_dvd_carmichaelPrimePow`, `LinearRecurrence.pisanoPeriod_dvd_carmichaelLambda`: Carmichael's universal period multiple.
- `LinearRecurrence.pisanoPeriod_kFib_le_six_mul`, `LinearRecurrence.pisanoPeriod_kFib_one_five_pow`, `LinearRecurrence.pisanoPeriod_kFib_one_two_mul_five_pow`: the sharp `6 * m` linear bound.
- `LinearRecurrence.pisano_williams_witnesses`, `LinearRecurrence.pisano_kFib_dyadic_evenness_witnesses`, `LinearRecurrence.pisano_kFib_six_mul_sharpness_witness`: concrete examples and sharpness cases.

**Literature-linked results**

- *theorem, close match* — Discriminant Legendre-symbol prime divisibility laws (p - 1 vs p + 1), explicit dyadic K-Fibonacci periods, divisibility of Lambda_{a,b}(m) by pi_{a,b}(m), and linear upper bounds. (42 declarations; Carmichael 1913; Wall 1960; Lehmer 1930)

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Carmichael 1913](https://doi.org/10.2307/1967797), *On the Numerical Factors of the Arithmetic Forms α n ± β n*; [Wall 1960](https://doi.org/10.1080/00029890.1960.11989541), *Fibonacci Series Modulo m*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*


