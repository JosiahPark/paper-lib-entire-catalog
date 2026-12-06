# Collatz

Area `PaperLib.NumberTheory.Collatz` of DeepMind's PaperLib: 8 modules, 360 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Accelerated` | 49 | The Accelerated Syracuse Map and $2$-adic Exponent Codes |
| `Basic` | 67 | The Collatz Map, Positive Classical Formulation, and Parity-Proportion Conjectures |
| `ClassicStoppingTime` | 44 | Classical Collatz Stopping Times, Reverse-Cascade Ladders, and Coincidence Conjectures |
| `Cycles` | 5 | Periodic Cycles and the Weak Collatz Conjecture |
| `ParityCoding` | 24 | Lagarias Parity Coding and Asymptotic Density for the Shortcut Collatz Map |
| `Polynomial` | 83 | Polynomial Collatz Dynamics and Arithmetic Progressions of Stopping Times |
| `StoppingTime` | 55 | Stopping Times, Termination, and Classical Equivalence for the Collatz Map |
| `TerrasShiftConjugacy` | 33 | Terras Stopping-Time Density Theorems and Bernstein–Lagarias $2$-adic Shift Conjugacy |

### The Accelerated Syracuse Map and $2$-adic Exponent Codes

`PaperLib.NumberTheory.Collatz.Accelerated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Collatz/Accelerated.lean) · 49 public theorems · 5 definitions · 735 lines

This module extends the Collatz infrastructure with the accelerated (Syracuse) Collatz map `Nat.collatzSyracuseStep`, exponent codes along Syracuse trajectories, affine orbit identities, and the $2$-adic realization of exponent sequences in $\mathbb{Z}_2$:

1. **Accelerated (Syracuse) Collatz map** `Nat.collatzSyracuseStep` ($S(n) = (3n + 1) / 2^{\nu_2(3n + 1)}$, formalized via `Nat.divMaxPow` and `multiplicity 2`): oddness, positivity, $2$-adic valuation lower bounds on odd inputs, the real growth bound $S(n) + 1 \le \frac{3}{2}(n + 1)$, and orbit/conjecture equivalences with `PaperLib.Nat.collatzStep`, `Nat.collatzClassicStep`, `Nat.CollatzTerminates`, and `PaperLib.Nat.CollatzConjecture`.
2. **Exponent codes, cumulative sums, and affine orbit identities**: `Nat.collatzExponentCode`, `Nat.collatzExponentSum`, and `Nat.collatzAffineOffset`, together with monotonicity, $3 \nmid C_k(a)$ for $k \ge 1$, the exact affine orbit formula $2^{S_k(n)} S^k(n) = 3^k n + C_k(a(n))$, and iterated real upper bounds.
3. **$2$-adic start realization in $\mathbb{Z}_2$**: `Nat.collatzStartPadic` ($-\sum_{j=0}^{\infty} 3^{-(j+1)} 2^{S_j(a)} \in \mathbb{Z}_2$), ultrametric summability whenever $S_k(a) \to \infty$, exact truncations modulo $2^{S_k(a)}$, recovery of every $n \in \mathbb{N}$ from its exponent code `Nat.collatzExponentCode n`, and concrete witnesses at $n = 5$ and the constant sequence $a \equiv 1$.

**Main declarations**

- `Nat.collatzSyracuseStep`, `Nat.collatzSyracuseStep_def`, `Nat.collatzSyracuseStep_zero`, `Nat.collatzSyracuseStep_one`, `Nat.collatzSyracuseStep_five`, `Nat.two_pow_mul_collatzSyracuseStep`, `Nat.odd_collatzSyracuseStep`, `Nat.collatzSyracuseStep_pos`, `Nat.collatzSyracuseStep_iterate_one`, `Nat.odd_iterate_collatzSyracuseStep`, `Nat.iterate_collatzSyracuseStep_pos`, `Nat.one_le_multiplicity_two_three_mul_add_one`, `Nat.two_mul_collatzSyracuseStep_le`, `Nat.collatzSyracuseStep_le`, `Nat.collatzSyracuseStep_add_one_le_real`, `Nat.iterate_collatzStep_two_pow_mul`, `Nat.iterate_collatzClassicStep_two_pow_mul`, `Nat.iterate_collatzStep_multiplicity_eq_syracuse`, `Nat.iterate_collatzClassicStep_multiplicity_add_one_eq_syracuse`, `Nat.collatzTerminates_iff_exists_iterate_collatzSyracuseStep_eq_one`, `Nat.collatzConjecture_iff_syracuse`.
- `Nat.collatzExponentCode`, `Nat.collatzExponentCode_def`, `Nat.collatzExponentCode_zero`, `Nat.collatzExponentCode_succ`, `Nat.one_le_collatzExponentCode`, `Nat.one_le_collatzExponentCode_of_pos`.
- `Nat.collatzExponentSum`, `Nat.collatzExponentSum_def`, `Nat.collatzExponentSum_zero`, `Nat.collatzExponentSum_succ`, `Nat.collatzExponentSum_mono`, `Nat.le_collatzExponentSum`, `Nat.collatzExponentSum_congr`, `Nat.sub_one_le_collatzExponentSum_collatzExponentCode`, `Nat.tendsto_collatzExponentSum_collatzExponentCode`.
- `Nat.collatzAffineOffset`, `Nat.collatzAffineOffset_def`, `Nat.collatzAffineOffset_zero`, `Nat.collatzAffineOffset_succ`, `Nat.not_three_dvd_collatzAffineOffset`, `Nat.collatzAffineOffset_congr`, `Nat.two_pow_mul_iterate_collatzSyracuseStep_eq`, `Nat.iterate_collatzSyracuseStep_add_one_le_real`, `Nat.iterate_collatzSyracuseStep_add_one_le_real_of_one_le`.
- `Nat.collatzStartPadic`, `Nat.collatzStartPadic_def`, `Nat.summable_collatzStartPadic_of_tendsto`, `Nat.summable_collatzStartPadic_of_one_le`, `Nat.toZModPow_collatzStartPadic_mul`, `Nat.toZModPow_collatzStartPadic_eq`, `Nat.collatzStartPadic_collatzExponentCode`, `Nat.collatzExponentCode_five`, `Nat.collatzStartPadic_const_one`.

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Lagarias 1985](https://doi.org/10.2307/2322189), *The 3x + 1 Problem and Its Generalizations*; [Terras 1976](https://doi.org/10.4064/aa-30-3-241-252), *A stopping time problem on the positive integers*; [Tao 2022](https://doi.org/10.1017/fmp.2022.8), *Almost all orbits of the Collatz map attain almost bounded values*


### The Collatz Map, Positive Classical Formulation, and Parity-Proportion Conjectures

`PaperLib.NumberTheory.Collatz.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Collatz/Basic.lean) · 67 public theorems · 6 definitions · 973 lines

Flags: states conjecture(s)

This module formalizes both the compressed (shortcut) Collatz $3n + 1$ map `PaperLib.Nat.collatzStep` on `ℕ` and the classical unaccelerated map `PaperLib.PNat.collatzStep` on positive integers `ℕ+`, together with finite orbit parity counting functions `PaperLib.Nat.collatzEvenCount` and `PaperLib.Nat.collatzOddCount`, the canonical open conjectures `PaperLib.Nat.CollatzConjecture` and `PaperLib.Nat.CollatzEvenProportionConjecture` (modeled on Mathlib's `RiemannHypothesis` pattern), the Eliahou–Verger-Gaugry equivalence theorem, trajectory bridges between `PaperLib.PNat.collatzStep` and `PaperLib.Nat.collatzStep`, and concrete trajectory and sharpness witnesses.

**Main definitions**

- `PaperLib.Nat.collatzStep`: compressed Collatz map $T : \mathbb{N} \to \mathbb{N}$ sending even $n$ to $n / 2$ and odd $n$ to $(3n + 1) / 2$.
- `PaperLib.Nat.collatzEvenCount`, `PaperLib.Nat.collatzOddCount`: parity counts over finite orbit prefixes $(n_0, T(n_0), \dots, T^{k-1}(n_0))$.
- `PaperLib.Nat.CollatzConjecture`: canonical open Collatz ($3n + 1$) conjecture under standard Lean axioms.
- `PaperLib.Nat.CollatzEvenProportionConjecture`: Eliahou–Verger-Gaugry asymptotic parity-proportion conjecture.
- `PaperLib.PNat.collatzStep`: classical unaccelerated Collatz map $C : \mathbb{N}_{>0} \to \mathbb{N}_{>0}$ sending even $n$ to $n / 2$ and odd $n$ to $3n + 1$.

**Main results**

- `PaperLib.Nat.collatzStep_def`, `PaperLib.Nat.collatzStep_zero`, `PaperLib.Nat.collatzStep_one`, `PaperLib.Nat.collatzStep_two`, `PaperLib.Nat.collatzStep_of_even`, `PaperLib.Nat.collatzStep_of_odd`, `PaperLib.Nat.two_mul_collatzStep_of_even`, `PaperLib.Nat.two_mul_collatzStep_of_odd`, `PaperLib.Nat.collatzStep_two_mul`, `PaperLib.Nat.collatzStep_two_mul_add_one`, `PaperLib.Nat.collatzStep_pos`, `PaperLib.Nat.collatzStep_iterate_zero`, `PaperLib.Nat.collatzStep_iterate_pos`, `PaperLib.Nat.collatzStep_iterate_one`, `PaperLib.Nat.collatzStep_iterate_one_of_even`, `PaperLib.Nat.collatzStep_iterate_one_of_odd`, `PaperLib.Nat.collatzStep_iterate_two_mul_one`, `PaperLib.Nat.collatzStep_iterate_two_mul_add_one_one`: compressed Collatz step and iterate API.
- `PaperLib.Nat.collatzEvenCount_def`, `PaperLib.Nat.collatzOddCount_def`, `PaperLib.Nat.collatzEvenCount_zero`, `PaperLib.Nat.collatzOddCount_zero`, `PaperLib.Nat.collatzEvenCount_succ`, `PaperLib.Nat.collatzOddCount_succ`, `PaperLib.Nat.collatzEvenCount_add_collatzOddCount`, `PaperLib.Nat.collatzEvenCount_le`, `PaperLib.Nat.collatzOddCount_le`, `PaperLib.Nat.collatzEvenCount_add`, `PaperLib.Nat.collatzOddCount_add`, `PaperLib.Nat.collatzEvenCount_one`, `PaperLib.Nat.collatzOddCount_one`, `PaperLib.Nat.collatzEvenCount_zero_left`, `PaperLib.Nat.collatzOddCount_zero_left`: prefix parity-count arithmetic.
- `PaperLib.Nat.collatzConjecture_def`, `PaperLib.Nat.collatzConjecture_iff`, `PaperLib.Nat.collatzConjecture_iff_exists_zero_le`, `PaperLib.Nat.collatzConjecture_iff_forall_two_le_exists_lt`, `PaperLib.Nat.collatzEvenProportionConjecture_def`, `PaperLib.Nat.collatzEvenProportionConjecture_iff`, `PaperLib.Nat.collatzEvenProportionConjecture_iff_odd`, `PaperLib.Nat.collatzEvenProportion_of_eventually_one`: conjecture equivalences and asymptotic half-density on terminating orbits.
- `PaperLib.Nat.collatzStep_hits_one_of_le_nine`, `PaperLib.Nat.collatzStep_iterate_le_of_forall_le`, `PaperLib.Nat.three_fifths_lt_log_two_div_log`, `PaperLib.Nat.three_one_tenths_pow_div_two_pow_lt_one_iff`, `PaperLib.Nat.collatzConjecture_iff_evenProportion`: Eliahou–Verger-Gaugry equivalence `CollatzConjecture ↔ CollatzEvenProportionConjecture`.
- `PaperLib.PNat.collatzStep_def`, `PaperLib.PNat.collatzStep_of_even`, `PaperLib.PNat.collatzStep_of_odd`, `PaperLib.PNat.collatzStep_one`, `PaperLib.PNat.collatzStep_two`, `PaperLib.PNat.collatzStep_four`, `PaperLib.PNat.collatzStep_iterate_three_one`, `PaperLib.PNat.exists_collatzStep_iterate_eq_one_of_le_eight`, `PaperLib.PNat.coe_collatzStep_of_even`, `PaperLib.PNat.coe_collatzStep_iterate_two_of_odd`, `PaperLib.PNat.exists_iterate_eq_one_iff_nat`, `PaperLib.Nat.collatzConjecture_iff_pnat`: classical positive Collatz API, small starting-value verification, and equivalence with `PaperLib.Nat.collatzStep`.
- Concrete positive and sharpness witnesses: `PaperLib.Nat.tendsto_collatzEvenCount_one_div`, `PaperLib.Nat.collatzStep_iterate_three`, `PaperLib.Nat.collatzStep_iterate_seven`, `PaperLib.Nat.collatzStep_iterate_nine`, `PaperLib.Nat.tendsto_collatzEvenCount_three_div`, `PaperLib.Nat.collatzStep_iterate_zero_ne_one`, `PaperLib.Nat.tendsto_collatzEvenCount_zero_div`, `PaperLib.Nat.not_tendsto_collatzEvenCount_zero_div_half`, `PaperLib.Nat.nine_lt_collatzStep_nine_div_bound`.

**Literature-linked results**

- *conjecture, exact match* — The Collatz 3n + 1 conjecture asserting that every positive integer reaches 1 after finitely many iterates of the shortcut Collatz map (equivalently, of the classical positive-integer Collatz map). (1 declaration; Lagarias 1985; Terras 1976; Tao 2022; Guy 2004)
- *conjecture, close match* — Open asymptotic parity-balance conjecture asserting that the proportion of even steps along every positive shortcut Collatz trajectory converges to 1/2. (1 declaration; Lagarias 1985; Terras 1976)
- *theorem, close match* — Parity unfolding, small positive-integer convergence verifications, and compression equivalence with the compressed Collatz conjecture for the classical Collatz map on ℕ+. (12 declarations; Lagarias 1985)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Lagarias 1985](https://doi.org/10.2307/2322189), *The 3x + 1 Problem and Its Generalizations*; [Terras 1976](https://doi.org/10.4064/aa-30-3-241-252), *A stopping time problem on the positive integers*; [Tao 2022](https://doi.org/10.1017/fmp.2022.8), *Almost all orbits of the Collatz map attain almost bounded values*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Everett 1977](https://doi.org/10.1016/0001-8708(77)90087-1), *Iteration of the number-theoretic function f(2n) = n, f(2n + 1) = 3n + 2*


### Classical Collatz Stopping Times, Reverse-Cascade Ladders, and Coincidence Conjectures

`PaperLib.NumberTheory.Collatz.ClassicStoppingTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Collatz/ClassicStoppingTime.lean) · 44 public theorems · 10 definitions · 880 lines

Flags: 3 formalization caveats · states conjecture(s)

This module extends `PaperLib.NumberTheory.Collatz.StoppingTime` with classical (unaccelerated) Collatz stopping-time primitives, reverse-cascade ladder extraction, and two canonical open-problem / unrefereed-preprint proposition definitions:

1. **Classical stopping times and even-step counts**:
- `Nat.collatzClassicStoppingTime` ($\sigma_{\mathrm{cl}}(C)$): the least $k \ge 1$ with $T_{\mathrm{cl}}^k(C) < C$ (or $0$ if none exists), together with minimality, descent, and positivity APIs.
- `Nat.collatzClassicEvenSteps`: the count of even classical iterates among $0 \le j < k$ starting from $f$, with additive shift and upper-bound lemmas.
- `Nat.collatzClassicTotalStoppingTime`: the least $k \in \mathbb{N}$ with $T_{\mathrm{cl}}^k(C) = 1$ (or $0$ if $1$ is never reached), evaluated at $1$ and $2^k$.
2. **Terras–Garner stopping-time coincidence conjecture**:
- `Nat.TerrasGarnerStoppingTimeConjecture : Prop`, asserting that for every $f \ge 2$ with positive classical stopping time $S = \sigma_{\mathrm{cl}}(f) \ge 1$, every intermediate step $1 \le j < S$ satisfies $2^{E_j(f)} \le 3^{j - E_j(f)}$ (equivalently, the classical stopping time $\sigma_{\mathrm{cl}}(f)$ coincides with the coefficient stopping time $\sigma_\infty(f)$ of Terras (1976) and Garner (1981), so every residue class $2^b n + f$ with $b \ge E_S(f)$ shares stopping time $S$).
3. **Maximum Cascade Starts (MCS) and Trümper's reverse-cascade conjecture**:
- `Nat.mcsExponent`, `Nat.mcsIndex`, `Nat.maxCascadeStart` ($\mathrm{mcs}(y)$, the unique maximum-exponent standard form $2^p n + 2^{p-1} - 1$ whose $p$-step cascade yields $y$), `Nat.HasPrimaryMCS`, `Nat.primaryMCS`, unconditional forward-Collatz descent `Nat.collatzStep_iterate_maxCascadeStart`, the cycle-obstruction theorem `Nat.CollatzConjecture.no_maxCascadeStart_cycle`, and `Nat.TrumperReverseCascadeConjecture : Prop` (guarded on $y \ge 2$ with $3 \nmid y$, since $y = 1$ is a fixed point $\mathrm{mcs}(1) = 1$).

**Main declarations**

- `Nat.collatzClassicStoppingTime`, `Nat.collatzClassicStoppingTime_def`, `Nat.collatzClassicStoppingTime_eq_iff`, `Nat.collatzClassicStoppingTime_le_of_iterate_lt`, `Nat.iterate_collatzClassicStoppingTime_lt`, `Nat.le_iterate_of_lt_collatzClassicStoppingTime`: classical Collatz stopping time and minimality characterization.
- `Nat.collatzClassicEvenSteps`, `Nat.collatzClassicEvenSteps_def`, `Nat.collatzClassicEvenSteps_zero`, `Nat.collatzClassicEvenSteps_succ`, `Nat.collatzClassicEvenSteps_mono`, `Nat.collatzClassicEvenSteps_le`, `Nat.collatzClassicEvenSteps_add`: classical even-step count along finite orbit prefixes.
- `Nat.collatzClassicTotalStoppingTime`, `Nat.collatzClassicTotalStoppingTime_def`, `Nat.collatzClassicTotalStoppingTime_one`, `Nat.collatzClassicTotalStoppingTime_two_pow`, `Nat.iterate_collatzClassicTotalStoppingTime`: classical total stopping time and exact evaluation on powers of two.
- `Nat.TerrasGarnerStoppingTimeConjecture`, `Nat.terrasGarnerStoppingTimeConjecture_def`, `Nat.terrasGarnerStoppingTimeConjecture_iff`, `Nat.collatzClassicStoppingTime_two_pow_mul_add_le`, `Nat.collatzClassicStoppingTime_two_pow_mul_add_of_dominance`, `Nat.terrasGarnerStoppingTimeConjecture_iff_composite_invariance`: Terras–Garner stopping-time coincidence proposition and equivalence with composite-class stopping-time invariance.
- `Nat.mcsExponent`, `Nat.mcsExponent_def`, `Nat.one_le_mcsExponent`, `Nat.mcsIndex`, `Nat.mcsIndex_def`, `Nat.three_pow_mcsExponent_sub_one_mul`, `Nat.maxCascadeStart`, `Nat.maxCascadeStart_def`, `Nat.maxCascadeStart_add_one`, `Nat.maxCascadeStart_eq_two_mul`, `Nat.three_dvd_maxCascadeStart_of_three_dvd`, `Nat.three_dvd_iterate_maxCascadeStart`, `Nat.maxCascadeStart_one`, `Nat.maxCascadeStart_two`, `Nat.maxCascadeStart_four`, `Nat.HasPrimaryMCS`, `Nat.hasPrimaryMCS_def`, `Nat.hasPrimaryMCS_iff`, `Nat.primaryMCS`, `Nat.primaryMCS_def`, `Nat.not_hasPrimaryMCS_one`, `Nat.hasPrimaryMCS_two`, `Nat.primaryMCS_two`, `Nat.collatzStep_iterate_maxCascadeStart`, `Nat.exists_iterate_collatzStep_eq_of_iterate_maxCascadeStart`, `Nat.not_collatzConjecture_of_maxCascadeStart_cycle`, `Nat.CollatzConjecture.no_maxCascadeStart_cycle`, `Nat.TrumperReverseCascadeConjecture`, `Nat.trumperReverseCascadeConjecture_def`, `Nat.trumperReverseCascadeConjecture_iff`: reverse-cascade MCS/PMCS operators, forward-Collatz descent and cycle obstruction, positive and sharpness witnesses at $y = 2$ and $y = 1$, and Trümper's guarded reverse-cascade conjecture.

**Literature-linked results**

- *conjecture, exact match* — The Terras-Garner stopping-time coincidence conjecture asserting 2^E_j(f) &lt;= 3^(j - E_j(f)) for all proper intermediate prefixes 1 &lt;= j &lt; sigma(f) of integers f >= 2 with finite classical stopping time. (1 declaration; Terras 1976; Garner 1981)
- *conjecture, close match* — Open reverse-cascade Collatz conjecture asserting that iterating the maximal-cascade-start operator from any integer y >= 2 not divisible by 3 eventually reaches a multiple of 3. (1 declaration; Lagarias 1985; Garner 1981)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Terras 1976](https://doi.org/10.4064/aa-30-3-241-252), *A stopping time problem on the positive integers*; [Garner 1981](https://doi.org/10.1090/s0002-9939-1981-0603593-2), *On the Collatz 3n + 1 algorithm*; [Lagarias 1985](https://doi.org/10.2307/2322189), *The 3x + 1 Problem and Its Generalizations*


### Periodic Cycles and the Weak Collatz Conjecture

`PaperLib.NumberTheory.Collatz.Cycles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Collatz/Cycles.lean) · 5 public theorems · 1 definitions · 156 lines

Flags: states conjecture(s)

This module defines the open-conjecture predicate `Nat.WeakCollatzConjecture` (asserting that every positive periodic orbit under the compressed Collatz map enters the $\{1, 2\}$ cycle), establishes its equivalence with cycle-freeness for the accelerated Syracuse map `collatzSyracuseStep`, proves that the full Collatz conjecture `PaperLib.Nat.CollatzConjecture` implies `Nat.WeakCollatzConjecture`, and verifies termination on periodic orbits bounded by $9$.

**Main declarations**

- `Nat.WeakCollatzConjecture`, `Nat.weakCollatzConjecture_def`, `Nat.weakCollatzConjecture_iff`: open-conjecture predicate for cycle-freeness of the compressed Collatz map on positive integers.
- `Nat.weakCollatzConjecture_iff_syracuse`: equivalence between `Nat.WeakCollatzConjecture` and the statement that $1$ is the unique odd natural number periodic under `collatzSyracuseStep`.
- `Nat.CollatzConjecture.weakCollatzConjecture`: implication `CollatzConjecture → WeakCollatzConjecture`.
- `Nat.collatzStep_periodic_terminates_of_le_nine`: termination for periodic orbits starting at $1 \le n \le 9$.

**Literature-linked results**

- *conjecture, exact match* — The Weak Collatz Conjecture asserting that every periodic positive integer under the shortcut Collatz map lies in the trivial {1, 2} cycle. (1 declaration; Lagarias 1985; Eliahou 1993)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lagarias 1985](https://doi.org/10.2307/2322189), *The 3x + 1 Problem and Its Generalizations*; [Eliahou 1993](https://doi.org/10.1016/0012-365x(93)90052-u), *The 3x+1 problem: new lower bounds on nontrivial cycle lengths*; [Baker 1966](https://doi.org/10.1112/s0025579300003971), *Linear forms in the logarithms of algebraic numbers*


### Lagarias Parity Coding and Asymptotic Density for the Shortcut Collatz Map

`PaperLib.NumberTheory.Collatz.ParityCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Collatz/ParityCoding.lean) · 24 public theorems · 2 definitions · 499 lines

This module formalizes Lagarias's parity-vector bijection (J. C. Lagarias, *The $3x + 1$ problem and its generalizations*, Amer. Math. Monthly **92** (1985), 3–23, Theorem B) together with interval counting bounds and asymptotic natural density laws built on `ProbabilityTheory.HasAsymptoticDensity`.

**Main declarations**

- `Nat.collatzParityVec`, `Nat.collatzParityVec_def`, `Nat.collatzParityVec_apply`, `Nat.collatzParityVec_zero_apply`, `Nat.collatzParityVec_succ_apply`, `Nat.collatzParityVec_castSucc`, `Nat.collatzParityVec_last`, `Nat.collatzParityVec_periodic`: $(k + 1)$-bit parity vector of shortcut Collatz iterates and its recurrence and periodicity.
- `Nat.collatzStep_modEq`, `Nat.iterate_collatzStep_modEq`, `Nat.collatzParityVec_eq_of_modEq`, `Nat.modEq_of_collatzParityVec_eq`, `Nat.collatzParityVec_eq_iff_modEq`: congruence preservation and $2^{k+1}$-modulus injectivity of the parity vector.
- `Nat.collatzParityEquiv`, `Nat.collatzParityEquiv_apply`, `Nat.collatzParityEquiv_natCast`, `Nat.card_filter_collatzParityEquiv_mem`, `Nat.card_filter_collatzParityEquiv_last_eq_one`: Lagarias's bijection $\mathbb{Z}/2^{k+1}\mathbb{Z} \simeq (\mathrm{Fin}\,(k+1) \to \mathbb{Z}/2\mathbb{Z})$ and residue-class counting identities.
- `Nat.card_Ico_add_pow_filter_collatzParityVec_mem`, `Nat.card_Ico_add_mul_filter_collatzParityVec_mem`, `Nat.card_Icc_filter_collatzParityVec_mem_le`: exact period counts and interval upper bounds.
- `Nat.hasAsymptoticDensity_collatzParityVec_mem`, `Nat.hasAsymptoticDensity_odd_collatzStep_iterate`, `Nat.hasAsymptoticDensity_even_collatzStep_iterate`: asymptotic natural density $\lvert S \rvert / 2^{k+1}$ for arbitrary parity-prefix patterns and $1 / 2$ for odd/even $k$-th iterates.

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Terras 1976](https://doi.org/10.4064/aa-30-3-241-252), *A stopping time problem on the positive integers*; [Everett 1977](https://doi.org/10.1016/0001-8708(77)90087-1), *Iteration of the number-theoretic function f(2n) = n, f(2n + 1) = 3n + 2*; [Lagarias 1985](https://doi.org/10.2307/2322189), *The 3x + 1 Problem and Its Generalizations*


### Polynomial Collatz Dynamics and Arithmetic Progressions of Stopping Times

`PaperLib.NumberTheory.Collatz.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Collatz/Polynomial.lean) · 83 public theorems · 16 definitions · 867 lines

Flags: 4 formalization caveats · states conjecture(s)

This module extends `PaperLib.NumberTheory.Collatz.StoppingTime` with:

1. **Unbounded arithmetic progressions and classical $3n + 1$ stopping times (`namespace Nat`)**: `Nat.HasUnboundedArithProg`, `Nat.collatzClassicTerminates`, extended-natural `Nat.collatzClassicStoppingTime : ℕ → ℕ∞` with minimality and $\sigma_C(2^k) = k$, and the canonical open conjecture `Nat.CollatzPowerProgressionConjecture`.
2. **General iteration hitting time and polynomial Collatz map (`namespace Polynomial`)**: `Polynomial.collatzIterStoppingTime`, `Polynomial.collatzStep` ($f \mapsto (X+1)f - f(0)$ when $f(0) \ne 0$, else $f / X$), `Polynomial.collatzTerminates`, `Polynomial.collatzStoppingTime`, `Polynomial.collatzStoppingTimeNat`, `Polynomial.IsCollatzPeriodic`, `Polynomial.IsCollatzPreperiodic`, and `Polynomial.collatzPreperiodicTime`.
3. **Degree-$d$ polynomials over $\mathbb{F}_2$ and average stopping time**: `Polynomial.f2DegFinset`, `Polynomial.f2CollatzMaxStoppingTime`, `Polynomial.f2CollatzAvgStoppingTime`, concrete evaluations at $d = 0, 1$, and the canonical open conjecture `Polynomial.F2CollatzAverageLinearConjecture`.

**Main declarations**

- `Nat.HasUnboundedArithProg`, `Nat.hasUnboundedArithProg_linear`, `Nat.collatzClassicTerminates`, `Nat.collatzClassicTerminates_iff_collatzTerminates`, `Nat.collatzClassicStoppingTime`, `Nat.collatzClassicStoppingTime_two_pow`, `Nat.CollatzPowerProgressionConjecture`, `Nat.CollatzPowerProgressionConjecture.hasUnboundedArithProg`.
- `Polynomial.collatzIterStoppingTime`, `Polynomial.collatzIterStoppingTime_eq_iff`, `Polynomial.collatzIterStoppingTime_step_of_ne_one`, `Polynomial.collatzIterStoppingTime_iterate_le`, `Polynomial.collatzIterStoppingTime_iterate_eq_of_ne_one`.
- `Polynomial.collatzStep`, `Polynomial.collatzStep_X_mul`, `Polynomial.collatzTerminates`, `Polynomial.collatzStoppingTime`, `Polynomial.collatzStoppingTime_X_pow`, `Polynomial.collatzStoppingTimeNat`, `Polynomial.collatzStoppingTimeNat_X_pow`, `Polynomial.IsCollatzPeriodic`, `Polynomial.IsCollatzPreperiodic`, `Polynomial.collatzPreperiodicTime`.
- `Polynomial.f2DegFinset`, `Polynomial.mem_f2DegFinset`, `Polynomial.card_f2DegFinset`, `Polynomial.f2CollatzMaxStoppingTime`, `Polynomial.f2CollatzMaxStoppingTime_one`, `Polynomial.f2CollatzAvgStoppingTime`, `Polynomial.f2CollatzAvgStoppingTime_one`, `Polynomial.F2CollatzAverageLinearConjecture`.

**Literature-linked results**

- *conjecture, close match* — Open arithmetic-progression conjecture for classical Collatz stopping times along exponential families (2^a * 3^b)^(l + j) + 1. (1 declaration; Monks 2006; Lagarias 1985)
- *conjecture, exact match* — Linear average stopping-time growth conjecture for the polynomial Collatz map over F_2[X] across degree-d polynomials. (1 declaration; Hicks, Mullen, Yucas & Zavislak 2008)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Monks 2006](https://doi.org/10.1090/s0002-9939-06-08567-4), *The sufficiency of arithmetic progressions for the 3x + 1 conjecture*; [Lagarias 1985](https://doi.org/10.2307/2322189), *The 3x + 1 Problem and Its Generalizations*; [Hicks, Mullen, Yucas & Zavislak 2008](https://doi.org/10.1080/00029890.2008.11920572), *A Polynomial Analogue of the 3n + 1 Problem*


### Stopping Times, Termination, and Classical Equivalence for the Collatz Map

`PaperLib.NumberTheory.Collatz.StoppingTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Collatz/StoppingTime.lean) · 55 public theorems · 3 definitions · 552 lines

Flags: 1 formalization caveat

This module extends `PaperLib.NumberTheory.Collatz.Basic` with:

1. **Additional properties of the shortcut Collatz map** `PaperLib.Nat.collatzStep`: power-of-two step `Nat.collatzStep_two_pow_succ`, zero characterization `Nat.collatzStep_eq_zero_iff`, half-step lower bound $n \le 2\,T(n)$ (`Nat.collatzStep_ge_half`, `Nat.le_two_pow_mul_iterate_collatzStep`), and the unique positive preimage of `1` (`Nat.collatzStep_eq_one_iff`).
2. **Classical Collatz map and orbit equivalence**: unaccelerated map `Nat.collatzClassicStep` ($C(n) = n/2$ if even, $3n + 1$ if odd) and exact orbit termination equivalence with `PaperLib.Nat.collatzStep` for every $n \ge 1$ (`Nat.exists_iterate_collatzClassicStep_eq_one_iff`).
3. **Termination predicate and total stopping time**: `Nat.CollatzTerminates` with step and iterate invariance, powers-of-two and concrete witnesses, and `Nat.collatzStoppingTime` ($\sigma(n) := \min \{k \in \mathbb{N} : T^k(n) = 1\}$) with minimality, recurrence, $\sigma(2^k) = k$, and the logarithmic lower bound $\log n / \log 2 \le \sigma(n)$.
4. **Canonical conjecture bridges**: classical reformulation `Nat.collatzConjecture_iff_classic` and termination helpers `Nat.CollatzConjecture.terminates` and `Nat.CollatzConjecture.iterate_collatzStoppingTime` for `PaperLib.Nat.CollatzConjecture`.

**Main declarations**

- `Nat.collatzStep_two_pow_succ`, `Nat.collatzStep_eq_zero_iff`, `Nat.collatzStep_ge_half`, `Nat.le_two_pow_mul_iterate_collatzStep`, `Nat.collatzStep_eq_one_iff`.
- `Nat.collatzClassicStep`, `Nat.collatzClassicStep_def`, `Nat.collatzClassicStep_zero`, `Nat.collatzClassicStep_one`, `Nat.collatzClassicStep_two`, `Nat.collatzClassicStep_two_mul`, `Nat.collatzClassicStep_two_mul_add_one`, `Nat.collatzClassicStep_of_even`, `Nat.collatzClassicStep_of_odd`, `Nat.collatzClassicStep_iterate_two_of_odd`, `Nat.exists_iterate_collatzClassicStep_eq_iterate_collatzStep`, `Nat.exists_iterate_collatzClassicStep_eq_one_iff`.
- `Nat.CollatzTerminates`, `Nat.collatzTerminates_def`, `Nat.collatzTerminates_iff`, `Nat.collatzTerminates_iff_classic`, `Nat.collatzTerminates_one`, `Nat.collatzTerminates_two`, `Nat.iterate_collatzStep_two_pow`, `Nat.collatzTerminates_two_pow`, `Nat.CollatzTerminates.of_step`, `Nat.CollatzTerminates.step`, `Nat.collatzTerminates_step_iff`, `Nat.CollatzTerminates.of_iterate`, `Nat.CollatzTerminates.iterate`, `Nat.not_collatzTerminates_zero`, `Nat.collatzTerminates_three`, `Nat.collatzTerminates_ten`, `Nat.collatzTerminates_seven`.
- `Nat.collatzStoppingTime`, `Nat.collatzStoppingTime_def`, `Nat.collatzStoppingTime_eq_zero_of_not`, `Nat.collatzStoppingTime_zero`, `Nat.collatzStoppingTime_one`, `Nat.iterate_collatzStoppingTime`, `Nat.lt_collatzStoppingTime_ne_one`, `Nat.collatzStoppingTime_le_of_iterate_eq_one`, `Nat.collatzStoppingTime_eq_iff_of_terminates`, `Nat.collatzStoppingTime_pos`, `Nat.collatzStoppingTime_eq_zero_iff`, `Nat.two_le_iterate_of_lt_collatzStoppingTime`, `Nat.one_le_iterate_of_le_collatzStoppingTime`, `Nat.iterate_collatzStoppingTime_sub_one_eq_two`, `Nat.collatzStoppingTime_step`, `Nat.collatzStoppingTime_two_pow`, `Nat.le_two_pow_collatzStoppingTime`, `Nat.log_div_log_two_le_collatzStoppingTime`, `Nat.collatzStoppingTime_two`, `Nat.collatzStoppingTime_three`, `Nat.collatzStoppingTime_ten`.
- `Nat.collatzConjecture_iff_classic`, `Nat.CollatzConjecture.terminates`, `Nat.CollatzConjecture.iterate_collatzStoppingTime`.

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Terras 1976](https://doi.org/10.4064/aa-30-3-241-252), *A stopping time problem on the positive integers*; [Garner 1981](https://doi.org/10.1090/s0002-9939-1981-0603593-2), *On the Collatz 3n + 1 algorithm*; [Lagarias 1985](https://doi.org/10.2307/2322189), *The 3x + 1 Problem and Its Generalizations*


### Terras Stopping-Time Density Theorems and Bernstein–Lagarias $2$-adic Shift Conjugacy

`PaperLib.NumberTheory.Collatz.TerrasShiftConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Collatz/TerrasShiftConjugacy.lean) · 33 public theorems · 10 definitions · 1,335 lines

This module establishes three foundational results on compressed Collatz and generalized $qx + 1$ dynamical systems:

1. **Boolean hypercube second-moment bound & generalized $qx + 1$ parity coding**: exact variance identity $\sum_{v \in \{0,1\}^K} (2\,\mathrm{ones}(v) - K)^2 = K \cdot 2^K$, generalized compressed step `Nat.qxStep q`, modulo-$2^K$ parity-coding bijection `Nat.qxParityEquiv : ZMod (2 ^ K) ≃ (Fin K → ZMod 2)` for every odd `q`, and asymptotic natural density `S.card / 2 ^ K` for cylinder sets of length-`K` parity prefixes.
2. **Terras's density theorems for $3n + 1$ and $qx + 1$ ($q \ge 5$)**:
- **Terras (1976)**: the set of positive integers with finite $1$-decay stopping time under `PaperLib.Nat.collatzStep` (`∃ k ≥ 1, collatzStep^[k] n < n`) — and equivalently under the unshortened classical map `Nat.collatzClassicStep` — has asymptotic natural density $1$.
- **Lagarias / Kontorovich–Lagarias ($qx + 1$, odd $q \ge 5$)**: the set of positive integers with finite $1$-growth stopping time under `Nat.qxStep q` (`∃ k ≥ 1, n < (qxStep q)^[k] n`) has asymptotic natural density $1$ (with sharpness at $q = 1$, where the set is empty).
3. **Normalized Haar probability measure on $\mathbb{Z}_p$ & Bernstein–Lagarias $2$-adic shift conjugacy**:
- Normalized Borel Haar probability measure `PadicInt.haarProbMeasure p` on $\mathbb{Z}_p$, exact coset measure $p^{-n}$, self-similar disintegration across `y ↦ p * y + j`, and measure preservation of every isometric homeomorphism `ℤ_[p] ≃ᵢ ℤ_[p]`.
- For every odd $q \ge 1$, the $2$-adic shortened $qx + 1$ map `PadicInt.qxMap q` is a continuous non-injective map on $\mathbb{Z}_2$, while the parity-coding map `PadicInt.qxParityHomeomorph q hq : ℤ_[2] ≃ᵢ ℤ_[2]` is an isometric, Haar-measure-preserving homeomorphism conjugating `PadicInt.qxMap q` to the $2$-adic shift `PadicInt.digitShift`.

**Main declarations**

- `Nat.zmodBitCount`, `Nat.sum_two_mul_zmodBitCount_sub_sq`: Boolean hypercube bit count and exact second-moment identity $K \cdot 2^K$.
- `Nat.qxStep`, `Nat.qxParityVec`, `Nat.qxParityEquiv`, `Nat.hasAsymptoticDensity_qxParityVec_mem`: generalized odd-$q$ compressed $qx + 1$ step, parity-coding bijection, and cylinder density.
- `Nat.hasAsymptoticDensity_terras_collatzStep`, `Nat.hasAsymptoticDensity_terras_collatzClassicStep`, `Nat.hasAsymptoticDensity_growth_qxStep`, `Nat.growthSet_qxStep_one_eq_empty`: Terras $1$-decay and odd-$q \ge 5$ $1$-growth stopping-time density theorems and $q = 1$ sharpness.
- `PadicInt.haarProbMeasure`, `PadicInt.haarProbMeasure_appr_eq`, `PadicInt.measurePreserving_isometryEquiv`, `PadicInt.integral_eq_avg_sum_mul_add`: normalized Borel Haar probability measure on $\mathbb{Z}_p$, coset volumes, isometry invariance, and coset disintegration.
- `PadicInt.qxMap`, `PadicInt.not_injective_qxMap`, `PadicInt.qxParityCoding`, `PadicInt.qxParityHomeomorph`, `PadicInt.qxParityHomeomorph_conj`, `PadicInt.measurePreserving_qxParityHomeomorph`: Bernstein–Lagarias $2$-adic shift conjugacy.

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Koblitz 1977](https://doi.org/10.1007/978-1-4684-0047-2), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Terras 1976](https://doi.org/10.4064/aa-30-3-241-252), *A stopping time problem on the positive integers*; [Bernstein & Lagarias 1996](https://doi.org/10.4153/cjm-1996-060-x), *The 3x + 1 Conjugacy Map*; [Bernstein 1994](https://doi.org/10.2307/2160415), *A Non-Iterative 2-Adic Statement of the 3n + 1 Conjecture*; [Lagarias 1985](https://doi.org/10.2307/2322189), *The 3x + 1 Problem and Its Generalizations*


