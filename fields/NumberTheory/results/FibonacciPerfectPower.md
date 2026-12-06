# Fibonacci Perfect Power

Area `PaperLib.NumberTheory.FibonacciPerfectPower` of DeepMind's PaperLib: 2 modules, 36 public theorems, 1 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 20 | Companion Lucas Numbers, Norm Identity, and Conditional Finiteness of Powerful Terms |
| `BugeaudMignotteSiksek` | 16 | Classification of Perfect Powers in the Fibonacci and Companion Lucas Sequences |

### Companion Lucas Numbers, Norm Identity, and Conditional Finiteness of Powerful Terms

`PaperLib.NumberTheory.FibonacciPerfectPower.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPerfectPower/Basic.lean) · 20 public theorems · 1 definitions · 442 lines

This module develops the foundational arithmetic theory of the companion Lucas sequence $(L_n)_{n \in \mathbb{N}}$ (`Nat.lucasNum`) alongside $(F_n)_{n \in \mathbb{N}}$ (`Nat.fib`), proves the norm identity $L_n^2 - 5 F_n^2 = 4 (-1)^n$, and establishes the Ribenboim–Walsh (1999) / Yabuta (2007) theorem under standard Lean axioms that the `abc` conjecture (`TauCeti.AbcConjecture`) implies only finitely many indices $n \in \mathbb{N}$ yield powerful Fibonacci or Lucas numbers.

**Main declarations**

- `Nat.lucasNum`, `Nat.lucasNum_def`, `Nat.lucasNum_zero`, `Nat.lucasNum_one`, `Nat.lucasNum_add_two`, `Nat.lucasNum_two`, `Nat.lucasNum_three`, `Nat.lucasNum_four`, `Nat.lucasNum_five`, `Nat.lucasNum_six`: the companion Lucas sequence $L_0 = 2$, $L_1 = 1$, $L_{n+2} = L_{n+1} + L_n$ with recursive unfolding and small evaluations.
- `Nat.lucasNum_pos`, `Nat.lucasNum_lt_lucasNum_succ`, `Nat.lucasNum_strictMonoOn`: positivity and strict monotonicity on $\{n \in \mathbb{N} : 1 \le n\}$.
- `Nat.intCast_lucasNum_eq_lucasV`, `Nat.two_mul_fib_succ_eq_fib_add_lucasNum`, `Nat.fib_le_lucasNum`, `Nat.lucasNum_le_three_mul_fib`, `Nat.lucasNum_sq_sub_five_mul_fib_sq`: bridge to `LinearRecurrence.lucasV (1 : ℤ) (-1)`, linear comparisons between `Nat.fib` and `Nat.lucasNum`, and the norm identity $L_n^2 - 5 F_n^2 = 4 (-1)^n$.
- `Nat.radical_sq_dvd_of_forall_prime_sq_dvd`: $\mathrm{rad}(m)^2 \mid m$ for every nonzero powerful natural number $m$.
- `Nat.finite_setOf_powerful_fib`, `Nat.finite_setOf_powerful_lucasNum`: conditional finiteness of indices of powerful Fibonacci and Lucas numbers under `TauCeti.AbcConjecture`.

**Literature-linked results**

- *theorem, close match* — Radical-square divisibility of powerful numbers and conditional abc-conjecture finiteness of powerful Fibonacci and Lucas numbers. (3 declarations; Mason 1984; Bombieri & Gubler 2001; Everest, van der Poorten, Shparlinski & Ward 2003)
- *theorem, exact match* — Companion Lucas numbers, strict monotonicity, linear Fibonacci comparisons, and norm identity L_n^2 - 5 F_n^2 = 4(-1)^n. (17 declarations; Hardy & Wright 2008; Everest, van der Poorten, Shparlinski & Ward 2003)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Mason 1984](https://doi.org/10.1017/cbo9780511752490), *Diophantine Equations over Function Fields*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Classification of Perfect Powers in the Fibonacci and Companion Lucas Sequences

`PaperLib.NumberTheory.FibonacciPerfectPower.BugeaudMignotteSiksek` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FibonacciPerfectPower/BugeaudMignotteSiksek.lean) · 16 public theorems · 0 definitions · 392 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module states the strictly more general published Fibonacci–Lucas product perfect-power bound `PaperLib.FibonacciPerfectPower.fib_mul_lucasNum_eq_pow_bounds` (Luca–Patel 2018; Kebli–Kihel–Larone–Luca 2021; building on Bugeaud–Mignotte–Siksek 2006), derives both Bugeaud–Mignotte–Siksek (2006) classification theorems for the Fibonacci sequence $(F_n)_{n \in \mathbb{N}}$ (`Nat.fib`) and the companion Lucas sequence $(L_n)_{n \in \mathbb{N}}$ (`Nat.lucasNum`) as `@[megatheorem_corollary]` theorems, deduces their characterizations over $\mathbb{N}$ and $\mathbb{Z}$, and proves unconditionally under standard Lean axioms all positive witnesses, sharp bound attainment, prime non-power base cases, hypothesis sharpness ($a > 0$ and $j > 1$), and modular obstruction sharpness ($\bmod\, 7$).

**Megatheorems (literature results taken as axioms)**

- `fib_mul_lucasNum_eq_pow_bounds` — Luca–Patel (2018) and Kebli–Kihel–Larone–Luca (2021) Fibonacci–Lucas product perfect-power bound [Bugeaud, Mignotte & Siksek 2006; Bilu, Hanrot & Voutier 2001; Shorey & Stewart 1983]

**Main declarations**

- `PaperLib.FibonacciPerfectPower.fib_mul_lucasNum_eq_pow_bounds`: published megatheorem bounding indices $(a, b)$ with $0 < a$, $1 < j$, and $F_a L_b = y^j$ by $a \le 24$ and $b \le 12$.
- `Nat.bugeaudMignotteSiksek_fib`, `Nat.bugeaudMignotteSiksek_lucas`: `@[megatheorem_corollary]` theorems establishing Bugeaud–Mignotte–Siksek (2006), Theorems 1 and 2, from `PaperLib.FibonacciPerfectPower.fib_mul_lucasNum_eq_pow_bounds`.
- `Nat.exists_pow_fib_iff`, `Nat.exists_pow_lucasNum_iff`: `@[megatheorem_corollary]` equivalence characterizations over $\mathbb{N}$.
- `Int.fib_eq_pow_implies`, `Int.lucasNum_eq_pow_implies`, `Int.exists_pow_fib_iff`, `Int.exists_pow_lucasNum_iff`: `@[megatheorem_corollary]` implications and equivalences over $\mathbb{Z}$.
- `Nat.exists_pow_fib_of_mem`, `Nat.exists_pow_lucasNum_of_mem`, `Nat.not_exists_pow_lucasNum_zero`, `Nat.not_exists_pow_lucasNum_two`, `Nat.not_exists_pow_fib_three`, `Nat.exists_fib_eq_pow_one`, `Nat.exists_lucasNum_eq_pow_one`, `ZMod.exists_fib_perfectPower_mod_seven`: unconditional theorems proved under standard Lean axioms verifying all exceptional perfect powers, base prime obstructions at $L_0 = 2$, $L_2 = 3$, and $F_3 = 2$, sharpness of $1 < j$ via $F_5 = 5 = 5^1$ and $L_2 = 3 = 3^1$, and local-global sharpness modulo $7$ via $F_4 = 3 \equiv 5^5 \pmod{7}$.

**Literature-linked results**

- *theorem, close match* — Fibonacci-Lucas product perfect-power bound (0 &lt; a, 1 &lt; j, F_a * L_b = y^j -> a &lt;= 24 and b &lt;= 12): F. Luca and V. Patel (2018), J. Number Theory 189, 90-96, Theorem 1; S. Kebli, O. Kihel, J. Larone, and F. Luca (2021), J. Number Theory 220, 107-127, Theorem 1.1; building on Bugeaud-Mignotte-Siksek (2006) and Bilu-Hanrot-Voutier (2001). (1 declaration; Bugeaud, Mignotte & Siksek 2006; Bilu, Hanrot & Voutier 2001; Shorey & Stewart 1983)
- *theorem, exact match* — Bugeaud-Mignotte-Siksek (2006), Theorem 1: classification of all perfect powers in the Fibonacci sequence (indices n in {0, 1, 2, 6, 12}), proved as a corollary of fib_mul_lucasNum_eq_pow_bounds. (1 declaration; Bugeaud, Mignotte & Siksek 2006; Shorey & Stewart 1983; Bilu, Hanrot & Voutier 2001)
- *theorem, exact match* — Bugeaud-Mignotte-Siksek (2006), Theorem 2: classification of all perfect powers in the companion Lucas sequence (indices n in {1, 3}), proved as a corollary of fib_mul_lucasNum_eq_pow_bounds. (1 declaration; Bugeaud, Mignotte & Siksek 2006; Shorey & Stewart 1983; Bilu, Hanrot & Voutier 2001)
- *theorem, exact match* — Megatheorem corollaries classifying Fibonacci and Lucas perfect powers over N and Z, and mod-7 local-global obstruction witness. (10 declarations; Bugeaud, Mignotte & Siksek 2006; Shorey & Stewart 1987; Pethő 1982; Baker & Wüstholz 1993)
- *theorem, exact match* — Exceptional Fibonacci and Lucas perfect-power witnesses, prime non-power base cases, and j = 1 exponent sharpness. (4 declarations; Koshy 2001; Shorey & Stewart 1983; Stewart 2013; Baker 1966)

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Bugeaud, Mignotte & Siksek 2006](https://doi.org/10.4007/annals.2006.163.969), *Classical and modular approaches to exponential Diophantine equations I. Fibonacci and Lucas perfect powers*; [Bilu, Hanrot & Voutier 2001](https://doi.org/10.1515/crll.2001.080), *Existence of primitive divisors of Lucas and Lehmer numbers*; [Shorey & Stewart 1983](https://doi.org/10.7146/math.scand.a-11990), *On the Diophantine equation ax2t + bxty + cy2 = d and pure powers in recurrence sequences*; [Shorey & Stewart 1987](https://doi.org/10.1016/0022-314x(87)90071-0), *Pure powers in recurrence sequences and some related diophantine equations*; [Pethő 1982](https://doi.org/10.1016/0022-314x(82)90079-8), *Perfect powers in second order linear recurrences*; [Baker & Wüstholz 1993](https://doi.org/10.1515/crll.1993.442.19), *Logarithmic forms and group varieties.*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Stewart 2013](https://doi.org/10.1007/s11511-013-0105-y), *On divisors of Lucas and Lehmer numbers*; [Baker 1966](https://doi.org/10.1112/s0025579300003971), *Linear forms in the logarithms of algebraic numbers*


