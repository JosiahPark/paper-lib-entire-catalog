# Almost Prime

Area `PaperLib.NumberTheory.AlmostPrime` of DeepMind's PaperLib: 3 modules, 53 public theorems, 3 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 6 | Unconditional Single-Form Semiprimes, CRT Reductions, and Sharpness Counterexamples |
| `Defs` | 37 | Squarefree Semiprimes, Exact Quotients, and Admissible Linear-Form Tuples |
| `LinearTuple` | 10 | Simultaneous $E_2(C)$-Values of Admissible Linear Forms |

### Unconditional Single-Form Semiprimes, CRT Reductions, and Sharpness Counterexamples

`PaperLib.NumberTheory.AlmostPrime.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlmostPrime/Basic.lean) · 6 public theorems · 0 definitions · 389 lines

Standard Lean axioms arithmetic theorems for squarefree semiprimes in linear progressions, the Chinese Remainder Theorem progression reduction from divisibility-constrained linear forms to admissible triples, and explicit counterexamples establishing the sharpness of exact-quotient, admissibility, and slope-difference coprimality hypotheses.

**Main declarations**

- `Nat.infinite_linear_mem_e2Set_of_coprime`: for any primitive linear form $a x + b$ ($a > 0$, $\gcd(a, b) = 1$) and threshold $C$, infinitely many $x > 0$ satisfy $a x + b \in E_2(C)$.
- `Nat.eq_one_and_infinite_isExactE2Quotient_of_eq`: equal-slope simultaneous exact $E_2(C)$-quotient base case when $a_i = a_j$ and $\gcd(r_k, |a_i - a_j|) = 1$.
- `Nat.exists_crt_progression_admissible_triple`: Chinese Remainder Theorem progression reduction converting $(a_i x + b_i) / r_i$ under pairwise coprime moduli $r_0, r_1, r_2$ into a positive admissible triple $(A_i y + B_i)$ with nonzero discriminant.
- `Nat.exists_div_mem_e2Set_not_isExactE2Quotient`, `Nat.even_triple_not_admissible_and_notMem_e2Set`, `Nat.not_exists_pair_isExactE2Quotient_one_seven_thirteen`: explicit counterexamples refuting truncated floor division, dropping admissibility, and dropping $\gcd(r_i, |a_i - a_j|) = 1$.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Richert 1969](https://doi.org/10.1112/s0025579300004563), *Selberg's sieve with weights*; [Heath-Brown 1978](https://doi.org/10.1017/s0305004100054657), *Almost-primes in arithmetic progressions and short intervals*


### Squarefree Semiprimes, Exact Quotients, and Admissible Linear-Form Tuples

`PaperLib.NumberTheory.AlmostPrime.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlmostPrime/Defs.lean) · 37 public theorems · 3 definitions · 402 lines

Standard Lean axioms arithmetic and algebraic foundations for squarefree semiprimes $E_2(C)$ with lower bounds on their prime factors, exact integer quotients $(m / r) \in E_2(C)$ guarded against truncated natural division, and admissible tuples of integer linear forms $L_i(n) = a_i n + b_i$.

**Main declarations**

- `Nat.e2Set`, `Nat.mem_e2Set_iff_isSemiprime_and_squarefree`, `Nat.card_divisors_of_mem_e2Set`, `Nat.coprime_of_mem_e2Set`, `Nat.coprime_of_mem_e2Set_sup_primeFactors`: squarefree semiprimes $E_2(C)$ with prime factors $> C$, bridge to `Nat.IsSemiprime` and `Squarefree`, divisor count $\tau(m) = 4$, and coprimality criteria.
- `Nat.IsExactE2Quotient`, `Nat.isExactE2Quotient_iff_exists`, `Nat.isExactE2Quotient_iff_rat_div_mem`: exact $E_2(C)$-quotients $r \mid m \land m / r \in E_2(C)$ and equivalence with rational division in $\mathbb{Q}$.
- `Int.IsAdmissibleLinearFormTuple`, `Int.linearFormDiscriminant_ne_zero_iff`, `Int.linearFormSolutionCount_lt_of_exists_not_dvd`, `Int.linearFormSolutionCount_lt_of_prime_gt`, `Int.linearFormDiscriminant_add_mul`, `Int.linearFormSolutionCount_add_mul`, `Int.isAdmissibleLinearFormTuple_add_mul_iff`: admissible integer linear-form tuples, local non-divisibility and degree-$g$ criteria, subtuple monotonicity, and integer-shift invariance.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*


### Simultaneous $E_2(C)$-Values of Admissible Linear Forms

`PaperLib.NumberTheory.AlmostPrime.LinearTuple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AlmostPrime/LinearTuple.lean) · 10 public theorems · 0 definitions · 330 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

Registers the canonical Goldston–Graham–Pintz–Yıldırım simultaneous squarefree-semiprime pillar for admissible triples of linear forms (`Nat.exists_infinite_pair_e2Set_of_admissible_triple`), proves under standard Lean axioms unconditional base-case witnesses, joint non-vacuity on $(n + 1, n + 3, n + 7)$, and hypothesis-sharpness negations, and deduces `@[megatheorem_corollary]` consequences for arbitrary integer intercepts, general arity $g \ge 3$, bounded gaps $\le 6$ between $E_2(C)$-numbers, and simultaneous exact $E_2(C)$-quotients $(a_i x + b_i) / r_i$.

**Megatheorems (literature results taken as axioms)**

- `exists_infinite_pair_e2Set_of_admissible_triple` — For any admissible triple of linear forms $L_i(n) = a_i n + b_i$ ($i \in \mathrm{Fin}\,3$) with positive slopes $a_i > 0$, nonnegative integer intercepts $b_i \ [Goldston, Graham, Pintz & Yıldırım 2008; Goldston, Graham, Pintz & Yıldırım 2009]

**Main declarations**

- **Base cases (under standard Lean axioms), non-vacuity, and sharpness**:
- `Nat.infinite_e2Set`: $E_2(C)$ is infinite for every $C \in \mathbb{N}$.
- `Nat.linearFormDiscriminant_one_three_seven_ne_zero`, `Nat.isAdmissibleLinearFormTuple_one_three_seven`: joint non-vacuity of all hypotheses of the canonical pillar on the triple $(n + 1, n + 3, n + 7)$.
- `Nat.not_forall_exists_infinite_pair_e2Set_without_admissible`: refutation of the universal three-form statement when `Int.IsAdmissibleLinearFormTuple` is omitted.
- **Canonical megatheorem pillar**:
- `Nat.exists_infinite_pair_e2Set_of_admissible_triple` (Goldston–Graham–Pintz–Yıldırım 2009, Proc. Lond. Math. Soc. (3) 98, 741–774, Theorem 3; Goldston–Graham–Pintz–Yıldırım 2011, IMRN, no. 7, 1439–1450, Theorem 2.1).
- **`@[megatheorem_corollary]` consequences**:
- `Int.exists_infinite_pair_e2Set_of_admissible_triple`: admissible triples with arbitrary integer intercepts $b : \mathrm{Fin}\,3 \to \mathbb{Z}$.
- `Nat.exists_infinite_pair_e2Set_of_admissible`: admissible tuples of $g \ge 3$ linear forms.
- `Nat.infinite_e2Set_bounded_gap_six`: infinitely many pairs in $E_2(C)$ with gap at most $6$ (Goldston–Graham–Pintz–Yıldırım 2009, Theorem 1).
- `Nat.exists_infinite_pair_isExactE2Quotient_of_coprime`: simultaneous exact $E_2(C)$-quotients under pairwise coprime moduli (Goldston–Graham–Pintz–Yıldırım 2011, IMRN, Corollary 2.1).
- `Nat.exists_infinite_pair_linear_succ_isExactE2Quotient`, `Nat.exists_infinite_pair_dvd_and_div_mem_e2Set`: simultaneous exact $E_2(C)$-quotients for unit-intercept forms $(a_i x + 1) / r_i$ without slope-distinctness assumptions (Eberhard 2026, Theorem 1).

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Goldston, Graham, Pintz & Yıldırım 2008](https://doi.org/10.1112/plms/pdn046), *Small gaps between products of two primes*; [Goldston, Graham, Pintz & Yıldırım 2009](https://doi.org/10.1090/s0002-9947-09-04788-6), *Small gaps between primes or almost primes*; [Richert 1969](https://doi.org/10.1112/s0025579300004563), *Selberg's sieve with weights*; [Iwaniec 1978](https://doi.org/10.1007/bf01578070), *Almost-primes represented by quadratic polynomials*; [Heath-Brown 1981](https://doi.org/10.1112/jlms/s2-23.3.396), *Three Primes and an Almost-Prime in Arithmetic Progression*


