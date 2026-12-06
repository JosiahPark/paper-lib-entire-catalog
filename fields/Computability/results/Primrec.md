# Primrec

Area `PaperLib.Computability.Primrec` of DeepMind's PaperLib: 13 modules, 716 public theorems, 122 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Arithmetic` | 53 | Bounded Minimization, Number-Theoretic Functions, and Gödel's Beta Function |
| `ArithmeticTerm` | 36 | Arithmetic Terms and Elementary Closed-Form Identities |
| `ArithmeticTerm/Basic` | 153 | Mazzanti Arithmetic Terms, Integer-Parameter Terms, and Kalmár Elementary Closure |
| `ArithmeticTerm/GeomProg` | 37 | Generalized Geometric Progressions and Matiyasevich's Recurrence |
| `ArithmeticTerm/SignedDiff` | 22 | Signed-Difference Simulation of Integer Arithmetic Terms |
| `Code` | 84 | Primitive Recursive Program Codes, Universal Evaluation, and Diagonalization |
| `CodeSerialization` | 38 | Polish Prefix-Free Serialization of Primitive Recursive Code Trees |
| `EvalSyntax` | 69 | Multi-Arity Primitive Recursive Syntax, Certificate Trees, and Coded Evaluation |
| `GeneralizedGeometric` | 15 | Generalized Geometric Progressions and Their Arithmetic-Term Representations |
| `Grzegorczyk` | 107 | The Grzegorczyk Hierarchy, Growth Bounds, Strict Separation, and Exhaustion |
| `KalmarElementary` | 46 | Kalmár Elementary Functions, Closure Properties, and Iterated Base-`2` Tower Separation |
| `NormalForm` | 49 | Kleene's Normal Form Theorem, Computably Enumerable Projections, and Growth Domination |
| `Zeckendorf` | 7 | Primitive Recursiveness of Fibonacci, Lucas, and Zeckendorf Representations |

### Bounded Minimization, Number-Theoretic Functions, and Gödel's Beta Function

`PaperLib.Computability.Primrec.Arithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/Arithmetic.lean) · 53 public theorems · 9 definitions · 813 lines

This module establishes uniform primitive-recursive closure principles over arbitrary primitive-recursively encoded parameter carriers `[Primcodable α]` for strict and inclusive bounded quantifiers, option-valued and total bounded least-witness minimization, and parametric finite-range sums and products, and deduces the primitive recursiveness of classical number-theoretic functions and Gödel's Chinese-remainder sequence coding (`Nat.beta` and `Nat.unbeta`).

**Main declarations**

- `PrimrecPred.exists_le`, `PrimrecPred.forall_le`, `PrimrecRel.exists_le`, `PrimrecRel.forall_le`: non-parametric inclusive bounded quantifier closure on `ℕ`.
- `PrimrecRel.exists_lt_bound`, `PrimrecRel.forall_lt_bound`, `PrimrecRel.exists_le_bound`, `PrimrecRel.forall_le_bound`: parametric strict and inclusive bounded quantifier closure over arbitrary `[Primcodable α]`.
- `Nat.boundedMinOpt`, `Nat.boundedMinOpt_def`, `Nat.boundedMinOpt_eq_none_iff`, `Nat.boundedMinOpt_eq_some_iff`, `Nat.boundedMinOpt_zero`: option-valued parametric bounded least-witness minimization and its characterizing API.
- `Nat.boundedMin`, `Nat.boundedMin_def`, `Nat.boundedMin_zero`, `Nat.boundedMin_le`, `Nat.boundedMin_lt_iff`, `Nat.boundedMin_eq_bound_iff`, `Nat.boundedMin_spec`, `Nat.not_of_lt_boundedMin`, `Nat.boundedMin_le_of_lt`, `Nat.boundedMin_le_of_prop`, `Nat.exists_boundedMin_lt_bound`, `Nat.exists_boundedMin_eq_bound`, `Nat.exists_primrec_boundedMin_lt_and_eq_bound`, `Nat.boundedMinZero`, `Nat.boundedMinZero_def`, `Nat.boundedMinZero_zero`, `Nat.boundedMinZero_succ`, `Nat.boundedMinZero_le`, `Nat.boundedMinZero_lt_iff`, `Nat.boundedMinZero_eq_self_iff`, `Nat.boundedMinZero_spec_of_lt`, `Nat.boundedMinZero_eq_iff_of_lt`, `Nat.boundedMinZero_eq_findIdx_range`: total parametric and zero-test bounded least-witness minimization with fallback `b a`, specification lemmas, and `[Nontrivial]` witnesses for both active hit (`boundedMin < b a`) and fallback (`boundedMin = b a`).
- `Primrec.nat_boundedMinOpt`, `Primrec.nat_boundedMin`: primitive recursiveness of option-valued and total parametric bounded minimization.
- `Primrec.finset_sum_range`, `Primrec.finset_prod_range`, `Primrec.finset_sum_range_succ`, `Primrec.finset_prod_range_succ`, `Primrec.nat_count`: primitive recursiveness of parametric finite-range sums and products and of `Nat.count`.
- `Primrec.nat_factorial`, `Primrec.nat_choose`, `Primrec.nat_dvd`, `Primrec.nat_gcd`, `Primrec.nat_lcm`, `Primrec.nat_coprime`, `Primrec.nat_prime`, `Primrec.nat_minFac`, `Primrec.nat_primeCounting'`, `Primrec.nat_primeCounting`, `Primrec.nat_nth_prime`: primitive recursiveness of classical number-theoretic functions, predicates, and relations on `ℕ`.
- `Primrec.nat_beta`, `Primrec.nat_unbeta`: primitive recursiveness of Gödel's `β`-function and its Chinese-remainder sequence encoder `Nat.unbeta`.

**Literature-linked results**

- *theorem, exact match* — Primitive recursiveness of Gödel's beta sequence encoding and decoding. (2 declarations; Gödel 1931; Kleene 1952; Odifreddi 1989)

**Sources**: [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; Cutland 1980, *Computability: An Introduction to Recursive Function Theory*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*


### Arithmetic Terms and Elementary Closed-Form Identities

`PaperLib.Computability.Primrec.ArithmeticTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/ArithmeticTerm.lean) · 36 public theorems · 15 definitions · 903 lines

Flags: 3 formalization caveats

This module defines multivariate *arithmetic terms* (`Computability.ArithmeticTerm r`) as the inductive closure of natural-number constants and `r` variables under the four binary operations addition, truncated subtraction (`a ∸ b = max ((a : ℤ) - b) 0`), floor division (with `a / 0 = 0`), and exponentiation (with `0 ^ 0 = 1`), following Mazzanti (2002) and Marchenkov (2007).

**Main declarations**

- `Computability.ArithmeticTerm`, `Computability.ArithmeticTerm.eval`, `Computability.ArithmeticTerm.comp`, `Computability.ArithmeticTerm.reindex`, `Computability.IsArithmeticTerm`, `Computability.IsArithmeticTermOn`.
- `Nat.mul_eq_div_div_sub`, `Computability.ArithmeticTerm.mul`, `Computability.ArithmeticTerm.mod`, `Computability.ArithmeticTerm.max`, `Computability.ArithmeticTerm.finSum`, `Computability.ArithmeticTerm.finProd`.
- `Nat.pow_eq_two_pow_mod`: Marchenkov's exponentiation identity `n ^ m = 2 ^ ((n * m + n + 1) * m) % (2 ^ (n * m + n + 1) - n)`.
- `Nat.gcd_eq_mazzanti`, `Computability.ArithmeticTerm.gcdTerm`, `Computability.ArithmeticTerm.eval_gcdTerm`.
- `Nat.centralBinom_eq_div_mod`, `Computability.ArithmeticTerm.centralBinomTerm`, `Computability.ArithmeticTerm.eval_centralBinomTerm`.
- `Nat.padicValNat_two_centralBinom_eq_popcount`, `Nat.padicValNat_two_eq_div_mod_pow`, `Computability.ArithmeticTerm.dyadicValTerm`, `Computability.ArithmeticTerm.popcountTerm`, `Computability.ArithmeticTerm.eval_popcountTerm`.

**Literature-linked results**

- *theorem, exact match* — Marchenkov's arithmetic-term closed forms for multiplication and exponentiation. (5 declarations; Marchenkov 2007)
- *theorem, exact match* — Mazzanti's arithmetic-term identities for gcd, central binomials, 2-adic valuation, and popcount. (8 declarations; Mazzanti 2002)
- *theorem, exact match* — Kummer's 2-adic valuation formula for the central binomial coefficient. (1 declaration; Kummer 1852)

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; Matiyasevich 1993, *Hilbert's Tenth Problem*; [Mazzanti 2002](https://doi.org/10.1002/1521-3870(200201)48:1<93::aid-malq93>3.0.co;2-8), *Plain Bases for Classes of Primitive Recursive Functions*; [Marchenkov 2007](https://doi.org/10.1134/s1990478907030106), *Superpositions of elementary arithmetic functions*; [Kummer 1852](https://doi.org/10.1515/crll.1852.44.93), *Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen.*


### Mazzanti Arithmetic Terms, Integer-Parameter Terms, and Kalmár Elementary Closure

`PaperLib.Computability.Primrec.ArithmeticTerm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/ArithmeticTerm/Basic.lean) · 153 public theorems · 27 definitions · 1,307 lines

Flags: 2 formalization caveats

This module develops Mazzanti's natural-number arithmetic terms (`PaperLib.Nat.ArithTerm`) built from variables, constants, addition, truncated subtraction, multiplication, floor division, and base-`2` exponentiation, alongside integer-parameter arithmetic terms (`PaperLib.Int.ArithTerm`) with Euclidean division and base-`2` exponentiation.

**Main declarations**

- `PaperLib.Nat.lt_two_pow_add_one_mul_add_one`, `PaperLib.Nat.pow_lt_two_pow_add_one_mul_add_one_sub`, `PaperLib.Nat.two_pow_mul_mod_two_pow_sub_eq_pow`: arithmetic bounds and congruence identity expressing `x ^ y` via base-`2` powers, subtraction, and remainder without underflow or zero divisors.
- `PaperLib.Nat.ArithTerm`, `PaperLib.Nat.ArithTerm.eval`, `PaperLib.Nat.ArithTerm.subst`, `PaperLib.Nat.ArithTerm.WellDefinedAt`, `PaperLib.Nat.ArithTerm.NoUnderflowAt`, `PaperLib.Nat.ArithTerm.IsConstFree`, `PaperLib.Nat.ArithTerm.exists_isConstFree_eq_eval`: syntax, semantics, simultaneous substitution, domain/underflow guards, and constant elimination for natural-number Mazzanti terms.
- `PaperLib.Nat.ArithTerm.mod`, `PaperLib.Nat.ArithTerm.npow`, `PaperLib.Nat.ArithTerm.finSum`, `PaperLib.Nat.ArithTerm.listSum`, `PaperLib.Nat.ArithTerm.finProd`, `PaperLib.Nat.ArithTerm.pow`, `PaperLib.Nat.ArithTerm.kalmarElementary`: derived combinators, two-variable exponentiation, and Kalmár elementary closure.
- `PaperLib.Nat.IsArithTermRepresentable`, `PaperLib.Nat.IsArithTermRepresentable.kalmarElementary`, `PaperLib.Nat.isArithTermRepresentable_pow`, `PaperLib.Nat.not_isArithTermRepresentable_expTowerTwo`, `PaperLib.Nat.exists_arithTerm_not_wellDefinedAt`, `PaperLib.Nat.exists_arithTerm_not_noUnderflowAt`: total underflow-free representability, Kalmár elementary inclusion, and separation witnesses.
- `PaperLib.Int.ediv_eq_floor_rat`, `PaperLib.Int.emod_eq_sub_mul_floor_rat`: rational-floor characterizations of Euclidean division and remainder for positive integer divisors.
- `PaperLib.Int.ArithTerm`, `PaperLib.Int.ArithTerm.eval`, `PaperLib.Int.ArithTerm.subst`, `PaperLib.Int.ArithTerm.WellDefinedAt`, `PaperLib.Int.ArithTerm.emod`, `PaperLib.Int.ArithTerm.npow`, `PaperLib.Int.ArithTerm.finSum`, `PaperLib.Int.ArithTerm.listSum`, `PaperLib.Int.ArithTerm.finProd`, `PaperLib.Int.ArithTerm.pow`, `PaperLib.Int.exists_arithTerm_not_wellDefinedAt`: integer-parameter arithmetic terms, domain guards, derived combinators, and exponentiation.
- `PaperLib.Nat.ArithTerm.toIntArithTerm`, `PaperLib.Nat.ArithTerm.eval_toIntArithTerm`, `PaperLib.Nat.ArithTerm.wellDefinedAt_toIntArithTerm`, `PaperLib.Nat.ArithTerm.wellDefinedAt_toIntArithTerm_iff`, `PaperLib.Nat.ArithTerm.liftInt`, `PaperLib.Nat.ArithTerm.eval_liftInt`, `PaperLib.Nat.ArithTerm.wellDefinedAt_liftInt`, `PaperLib.Nat.ArithTerm.exists_toIntArithTerm_eval_ne_of_not_noUnderflowAt`: semantics-preserving translation of underflow-free natural-number terms into integer-parameter terms and sharpness of the no-underflow hypothesis.

**Literature-linked results**

- *theorem, close match* — Plain-basis arithmetic terms over N and Z with explicit division-by-zero / underflow domain predicates, derived remainder and two-variable power terms, and underflow-free embedding into Z. (16 declarations; Mazzanti 2002; Marchenkov 2007)
- *theorem, exact match* — Constant elimination for positive arities, unconditional representation of x^y from base-2 exponentiation and remainder, and soundness of Nat.ArithTerm embedding into Int.ArithTerm. (8 declarations; Mazzanti 2002; Marchenkov 2007)
- *theorem, exact match* — Every Mazzanti arithmetic term evaluates to a Kalmar elementary (E_3) function, separating arithmetic-term representability from the super-elementary exponential tower. (3 declarations; Kalmár 1943; Grzegorczyk 1953; Mazzanti 2002)

**Sources**: [Rose 1984](https://openalex.org/W1579247651), *Subrecursion: Functions and Hierarchies*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; Matiyasevich 1993, *Hilbert's Tenth Problem*; [Mazzanti 2002](https://doi.org/10.1002/1521-3870(200201)48:1<93::aid-malq93>3.0.co;2-8), *Plain Bases for Classes of Primitive Recursive Functions*; [Marchenkov 2007](https://doi.org/10.1134/s1990478907030106), *Superpositions of elementary arithmetic functions*; [Kalmár 1943](https://zbmath.org/0063.03115), *Ein einfaches Beispiel für ein unentscheidbares arithmetisches Problem*; [Grzegorczyk 1953](https://zbmath.org/0052.24902), *Some classes of recursive functions*


### Generalized Geometric Progressions and Matiyasevich's Recurrence

`PaperLib.Computability.Primrec.ArithmeticTerm.GeomProg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/ArithmeticTerm/GeomProg.lean) · 37 public theorems · 4 definitions · 633 lines

This module develops generalized power-weighted geometric progressions `PaperLib.ArithmeticTerm.geomProgSum r q t = ∑ j ∈ Finset.range (t + 1), (j : R) ^ r * q ^ j` of order `r : ℕ` together with their formal integer polynomials `PaperLib.ArithmeticTerm.geomProgPoly r t : Polynomial ℤ`, establishes Matiyasevich's formal-derivative identity, the `(q - 1)` algebraic recurrence, and explicit closed-form formulas for orders `r ∈ {0, 1, 2}`, and constructs divisor-positive, underflow-free Mazzanti arithmetic terms (`PaperLib.Nat.ArithTerm.geomProg`) and integer-parameter arithmetic terms (`PaperLib.Int.ArithTerm.geomProg`) representing `(q, t) ↦ geomProgSum r q t` for every fixed order `r : ℕ` on `{q > 1}`.

**Main declarations**

- `PaperLib.ArithmeticTerm.geomProgSum`, `PaperLib.ArithmeticTerm.geomProgSum_def`, `PaperLib.ArithmeticTerm.geomProgSum_zero_right`, `PaperLib.ArithmeticTerm.geomProgSum_succ_right`, `PaperLib.ArithmeticTerm.geomProgSum_zero_left`, `PaperLib.ArithmeticTerm.map_geomProgSum`, `PaperLib.Int.ofNat_geomProgSum`, `PaperLib.Int.geomProgSum_nonneg`: generalized geometric progressions over commutative semirings, boundary values, ring-homomorphism transport, and integer casts and nonnegativity.
- `PaperLib.ArithmeticTerm.geomProgPoly`, `PaperLib.ArithmeticTerm.geomProgPoly_def`, `PaperLib.ArithmeticTerm.eval_geomProgPoly`, `PaperLib.ArithmeticTerm.aeval_geomProgPoly`, `PaperLib.ArithmeticTerm.derivative_geomProgPoly`: formal integer polynomial `∑ j ∈ Finset.range (t + 1), j ^ r * X ^ j`, evaluation bridges, and formal derivative expansion.
- `PaperLib.ArithmeticTerm.geomProgPoly_succ_eq_derivative_sub`, `PaperLib.ArithmeticTerm.geomProgSum_succ_eq_aeval_derivative_sub`, `PaperLib.Int.geomProgSum_succ_eq_eval_derivative_sub`: Matiyasevich's formal-derivative recurrence for `G_{r + 1}(q, t)` in `Polynomial ℤ`, arbitrary commutative rings, and `ℤ`.
- `PaperLib.ArithmeticTerm.sub_one_mul_geomProgSum`, `PaperLib.Nat.sub_one_mul_geomProgSum_add`: algebraic `(q - 1)` recurrence for `geomProgSum r q t` (`1 ≤ r`) over commutative rings and subtraction-free over `ℕ` (`1 ≤ q`).
- `PaperLib.ArithmeticTerm.sub_one_mul_geomProgSum_zero`, `PaperLib.ArithmeticTerm.sub_one_sq_mul_geomProgSum_one`, `PaperLib.ArithmeticTerm.sub_one_cube_mul_geomProgSum_two`, `PaperLib.Int.sub_one_dvd_pow_add_one_sub_one`, `PaperLib.Int.sub_one_sq_dvd_geomProgSum_one_num`, `PaperLib.Int.sub_one_cube_dvd_geomProgSum_two_num`, `PaperLib.Int.geomProgSum_zero_eq_ediv`, `PaperLib.Int.geomProgSum_one_eq_ediv`, `PaperLib.Int.geomProgSum_two_eq_ediv`, `PaperLib.ArithmeticTerm.geomProgSum_zero_eq_div`, `PaperLib.ArithmeticTerm.geomProgSum_one_eq_div`, `PaperLib.ArithmeticTerm.geomProgSum_two_eq_div`: closed-form polynomial product identities, exact integer divisibility and Euclidean quotient formulas for `1 < q`, and field quotient formulas for `q ≠ 1` at orders `r = 0, 1, 2`.
- `PaperLib.Nat.ArithTerm.geomProg`, `PaperLib.Nat.ArithTerm.geomProg_zero`, `PaperLib.Nat.ArithTerm.geomProg_succ`, `PaperLib.Nat.ArithTerm.eval_geomProg`, `PaperLib.Nat.ArithTerm.wellDefinedAt_geomProg`, `PaperLib.Nat.ArithTerm.noUnderflowAt_geomProg`, `PaperLib.Nat.ArithTerm.not_wellDefinedAt_geomProg_of_eval_le_one`, `PaperLib.Int.ArithTerm.geomProg`, `PaperLib.Int.ArithTerm.geomProg_def`, `PaperLib.Int.ArithTerm.eval_geomProg`, `PaperLib.Int.ArithTerm.wellDefinedAt_geomProg`: arithmetic-term representability of `geomProgSum r` for every fixed `r : ℕ` over `ℕ` and `ℤ`, together with sharpness at `q ≤ 1`.

**Literature-linked results**

- *theorem, close match* — Generalized power-weighted geometric progression sums, formal integer polynomials, and recursive N/Z arithmetic-term representations. (4 declarations; Matiyasevich 1993; Mazzanti 2002)
- *theorem, close match* — Matiyasevich's formal-derivative recurrence, (q - 1) algebraic recurrence, closed-form identities for r in {0, 1, 2}, and well-definedness/evaluation of arithmetic-term representations on q > 1. (15 declarations; Matiyasevich 1993; Mazzanti 2002; Marchenkov 2007)

**Sources**: Matiyasevich 1993, *Hilbert's Tenth Problem*; [Rose 1984](https://openalex.org/W1579247651), *Subrecursion: Functions and Hierarchies*; [Mazzanti 2002](https://doi.org/10.1002/1521-3870(200201)48:1<93::aid-malq93>3.0.co;2-8), *Plain Bases for Classes of Primitive Recursive Functions*; [Marchenkov 2007](https://doi.org/10.1134/s1990478907030106), *Superpositions of elementary arithmetic functions*


### Signed-Difference Simulation of Integer Arithmetic Terms

`PaperLib.Computability.Primrec.ArithmeticTerm.SignedDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/ArithmeticTerm/SignedDiff.lean) · 22 public theorems · 2 definitions · 370 lines

Flags: 1 formalization caveat

This module establishes the converse bridge from integer-parameter arithmetic terms (`PaperLib.Int.ArithTerm`) back to divisor-positive, underflow-free natural-number Mazzanti arithmetic terms (`PaperLib.Nat.ArithTerm`) on natural-number assignments.

**Main declarations**

- `PaperLib.Int.ArithTerm.toNatDiff`: recursive syntactic decomposition of `PaperLib.Int.ArithTerm k` into a pair of `PaperLib.Nat.ArithTerm k` terms representing its positive and negative parts.
- `PaperLib.Int.ArithTerm.wellDefinedAt_toNatDiff_fst`, `PaperLib.Int.ArithTerm.wellDefinedAt_toNatDiff_snd`, `PaperLib.Int.ArithTerm.noUnderflowAt_toNatDiff_fst`, `PaperLib.Int.ArithTerm.noUnderflowAt_toNatDiff_snd`, `PaperLib.Int.ArithTerm.eval_toNatDiff_sub`: divisor-positivity, underflow-freeness, and signed-difference evaluation of `toNatDiff` on cast natural-number inputs where `U` is well-defined.
- `PaperLib.Int.ArithTerm.toNatArithTerm`, `PaperLib.Int.ArithTerm.wellDefinedAt_toNatArithTerm`, `PaperLib.Int.ArithTerm.noUnderflowAt_toNatArithTerm`, `PaperLib.Int.ArithTerm.natCast_eval_toNatArithTerm`, `PaperLib.Int.ArithTerm.eval_toNatArithTerm`: simulation of nonnegative well-defined integer terms by a single divisor-positive, underflow-free natural-number arithmetic term.
- `PaperLib.Int.ArithTerm.isArithTermRepresentable_eval_toNat`, `PaperLib.Int.ArithTerm.isArithTermRepresentable_of_eval_eq_natCast`: total `PaperLib.Nat.IsArithTermRepresentable` corollaries for globally well-defined nonnegative integer terms.
- `PaperLib.Int.ArithTerm.exists_not_noUnderflowAt_toNatArithTerm_of_eval_neg`, `PaperLib.Int.ArithTerm.exists_eval_toNatDiff_sub_ne_of_not_wellDefinedAt`: sharpness witnesses showing that neither nonnegativity of `U.eval` nor semantic well-definedness of `U` can be omitted.

**Literature-linked results**

- *theorem, close match* — Syntactic signed-difference pair decomposition (U^+, U^-) and truncated-difference projection simulating Int.ArithTerm via Nat.ArithTerm. (2 declarations; Mazzanti 2002; Marchenkov 2007)
- *theorem, close match* — Correctness, divisor-positivity, and underflow-freeness of the signed-difference simulation from Int.ArithTerm to Nat.ArithTerm on nonnegative evaluations. (10 declarations; Mazzanti 2002; Marchenkov 2007)

**Sources**: [Rose 1984](https://openalex.org/W1579247651), *Subrecursion: Functions and Hierarchies*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Mazzanti 2002](https://doi.org/10.1002/1521-3870(200201)48:1<93::aid-malq93>3.0.co;2-8), *Plain Bases for Classes of Primitive Recursive Functions*; [Marchenkov 2007](https://doi.org/10.1134/s1990478907030106), *Superpositions of elementary arithmetic functions*


### Primitive Recursive Program Codes, Universal Evaluation, and Diagonalization

`PaperLib.Computability.Primrec.Code` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/Code.lean) · 84 public theorems · 12 definitions · 914 lines

This module develops the syntactic program-code calculus `Nat.Primrec.Code` for unary primitive recursive functions on `ℕ`, equipping it with total denotational semantics, primitive recursive syntax compilers, an explicit Gödel bijection with `ℕ`, the embedding onto the `μ`-free fragment of `Nat.Partrec.Code`, total computability of universal evaluation, and fixed-point-free diagonalization establishing `{f : ℕ → ℕ | Primrec f} ⊂ {f : ℕ → ℕ | Computable f}`.

**Main declarations**

- `Nat.Primrec.Code`, `Nat.Primrec.Code.instInhabited`, `Nat.Primrec.Code.instNontrivial`: inductive syntax of primitive recursive program codes (`zero`, `succ`, `left`, `right`, `pair`, `comp`, `prec`).
- `Nat.Primrec.Code.eval`, `Nat.Primrec.Code.eval_zero`, `Nat.Primrec.Code.eval_succ`, `Nat.Primrec.Code.eval_left`, `Nat.Primrec.Code.eval_right`, `Nat.Primrec.Code.eval_pair`, `Nat.Primrec.Code.eval_comp`, `Nat.Primrec.Code.eval_prec`, `Nat.Primrec.Code.eval_prec_pair_zero`, `Nat.Primrec.Code.eval_prec_pair_succ`: total denotational semantics on `ℕ`.
- `Nat.Primrec.Code.const`, `Nat.Primrec.Code.const_zero`, `Nat.Primrec.Code.const_succ`, `Nat.Primrec.Code.eval_const`, `Nat.Primrec.Code.const_injective`, `Nat.Primrec.Code.const_inj`, `Nat.Primrec.Code.id`, `Nat.Primrec.Code.id_def`, `Nat.Primrec.Code.eval_id`, `Nat.Primrec.Code.curry`, `Nat.Primrec.Code.curry_def`, `Nat.Primrec.Code.eval_curry`, `Nat.Primrec.Code.curry_injective`, `Nat.Primrec.Code.curry_inj`: constant, identity, and currying syntax compilers with injectivity and semantic laws.
- `Nat.Primrec.Code.toPartrecCode`, `Nat.Primrec.Code.toPartrecCode_zero`, `Nat.Primrec.Code.toPartrecCode_succ`, `Nat.Primrec.Code.toPartrecCode_left`, `Nat.Primrec.Code.toPartrecCode_right`, `Nat.Primrec.Code.toPartrecCode_pair`, `Nat.Primrec.Code.toPartrecCode_comp`, `Nat.Primrec.Code.toPartrecCode_prec`, `Nat.Partrec.Code.IsMuFree`, `Nat.Partrec.Code.isMuFree_zero`, `Nat.Partrec.Code.isMuFree_succ`, `Nat.Partrec.Code.isMuFree_left`, `Nat.Partrec.Code.isMuFree_right`, `Nat.Partrec.Code.isMuFree_pair_iff`, `Nat.Partrec.Code.isMuFree_comp_iff`, `Nat.Partrec.Code.isMuFree_prec_iff`, `Nat.Partrec.Code.not_isMuFree_rfind'`, `Nat.Partrec.Code.instDecidablePredIsMuFree`, `Nat.Primrec.Code.isMuFree_toPartrecCode`, `Nat.Primrec.Code.toPartrecCode_injective`, `Nat.Primrec.Code.toPartrecCode_inj`, `Nat.Primrec.Code.range_toPartrecCode_eq_setOf_isMuFree`, `Nat.Partrec.Code.exists_isMuFree`, `Nat.Partrec.Code.exists_not_isMuFree`, `Nat.Primrec.Code.eval_toPartrecCode`: canonical embedding into `Nat.Partrec.Code`, characterization of its range as the `μ`-free codes, non-vacuity witnesses, and semantic agreement with `Nat.Partrec.Code.eval`.
- `Nat.Primrec.Code.encodeCode`, `Nat.Primrec.Code.encodeCode_zero`, `Nat.Primrec.Code.encodeCode_succ`, `Nat.Primrec.Code.encodeCode_left`, `Nat.Primrec.Code.encodeCode_right`, `Nat.Primrec.Code.encodeCode_pair`, `Nat.Primrec.Code.encodeCode_comp`, `Nat.Primrec.Code.encodeCode_prec`, `Nat.Primrec.Code.ofNatCode`, `Nat.Primrec.Code.ofNatCode_encodeCode`, `Nat.Primrec.Code.encodeCode_ofNatCode`, `Nat.Primrec.Code.equivNat`, `Nat.Primrec.Code.equivNat_apply`, `Nat.Primrec.Code.equivNat_symm_apply`, `Nat.Primrec.Code.instDenumerable`, `Nat.Primrec.Code.encode_eq_encodeCode`, `Nat.Primrec.Code.ofNat_eq_ofNatCode`, `Nat.Primrec.Code.encode_lt_pair`, `Nat.Primrec.Code.encode_lt_comp`, `Nat.Primrec.Code.encode_lt_prec`: explicit Gödel bijection `Code ≃ ℕ`, `Denumerable` instance, and strict subcode Gödel number bounds.
- `Nat.Primrec.Code.primrec₂_pair`, `Nat.Primrec.Code.primrec₂_comp`, `Nat.Primrec.Code.primrec₂_prec`, `Nat.Primrec.Code.primrec_recOn`, `Nat.Primrec.Code.primrec_const`, `Nat.Primrec.Code.primrec₂_curry`, `Nat.Primrec.Code.primrec_toPartrecCode`, `Nat.Partrec.Code.primrecPred_isMuFree`: primitive recursiveness of constructors, structural recursion on `Code`, syntax compilers, embedding, and `IsMuFree`.
- `Nat.Primrec.Code.nat_primrec_eval`, `Nat.Primrec.Code.primrec_eval`, `Nat.Primrec.Code.exists_code`, `Nat.Primrec.Code.exists_code_primrec`, `Nat.Primrec.Code.smn`: adequacy of `Nat.Primrec.Code` for `Nat.Primrec` and `Primrec`, and the primitive recursive $s$-$m$-$n$ theorem.
- `Nat.Primrec.Code.evalNat`, `Nat.Primrec.Code.evalNat_apply`, `Nat.Primrec.Code.diagSucc`, `Nat.Primrec.Code.diagSucc_def`, `Nat.Primrec.Code.diagSucc_apply`, `Nat.Primrec.Code.computable₂_eval`, `Nat.Primrec.Code.computable₂_evalNat`, `Nat.Primrec.Code.computable_diagSucc`, `Nat.Primrec.Code.not_primrec_diag_comp`, `Nat.Primrec.Code.not_primrec_diagSucc`, `Nat.Primrec.Code.not_nat_primrec_diagSucc`, `Nat.Primrec.Code.not_primrec₂_evalNat`, `Nat.Primrec.Code.not_primrec₂_eval`, `Nat.Primrec.Code.exists_computable_and_not_primrec`, `Nat.Primrec.Code.ssubset_computable_of_primrec`: total computability of universal evaluation, fixed-point-free diagonalization, non-primitive-recursiveness of the diagonal and universal evaluators, and strictness of `{f : ℕ → ℕ | Primrec f} ⊂ {f : ℕ → ℕ | Computable f}`.

**Literature-linked results**

- *theorem, close match* — Total unary primitive recursive program syntax embedded as the mu-free fragment of Mathlib Nat.Partrec.Code. (12 declarations; Carneiro 2019; Odifreddi 1989)
- *theorem, exact match* — Total computable universal evaluator and diagonal separation Primrec ⊂ Computable. (18 declarations; Carneiro 2019; Odifreddi 1989)

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; Cutland 1980, *Computability: An Introduction to Recursive Function Theory*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Polish Prefix-Free Serialization of Primitive Recursive Code Trees

`PaperLib.Computability.Primrec.CodeSerialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/CodeSerialization.lean) · 38 public theorems · 7 definitions · 812 lines

This module constructs a 3-bit Polish prefix-free binary serialization `codeTreeBits` of `Nat.Primrec.Code` abstract syntax trees with exact bit-length `3 * codeTreeSize c`, primitive recursive streaming and whole-word decoders `decodeCodeTreeStep` and `decodeCodeTree`, Kraft sum bounds, and a primitive recursive decidable prefix-freeness predicate `isPrefixFreeList` on finite word lists under standard Lean axioms.

**Main declarations**

- `PaperLib.codeTreeSize`, `PaperLib.codeTreeBits`: AST node count and 3-bit Polish prefix-free serialization of `Nat.Primrec.Code`, both primitive recursive via `Nat.Primrec.Code.primrec_recOn`.
- `PaperLib.decodeCodeTreeStep`, `PaperLib.decodeCodeTree`, `PaperLib.codeTreeBitsEquivRange`: primitive recursive streaming and whole-word Polish AST parsers, roundtrip lemmas, injectivity, prefix-freeness of `Set.range codeTreeBits`, equivalence onto the code range, and Kraft bounds.
- `PaperLib.isPrefixFreeList`, `PaperLib.primrecPred_isPrefixFreeList`, `PaperLib.isPrefixFreeList_map_of_isPrefixFree_range`, `PaperLib.isPrefixFreeList_map_codeTreeBits`: primitive recursive prefix-freeness predicate on finite lists of binary words and stability under mapping prefix-free encodings.

**Literature-linked results**

- *theorem, close match* — Primitive recursiveness of Polish code-tree encoding/decoding and listwise prefix-freeness, together with prefix-freeness and Kraft bounds. (5 declarations; Carneiro 2019; Li & Vitányi 2019)

**Sources**: [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*; [Li & Vitányi 2019](https://doi.org/10.1007/978-3-030-11298-1), *An Introduction to Kolmogorov Complexity and Its Applications*


### Multi-Arity Primitive Recursive Syntax, Certificate Trees, and Coded Evaluation

`PaperLib.Computability.Primrec.EvalSyntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/EvalSyntax.lean) · 69 public theorems · 25 definitions · 976 lines

Flags: 2 formalization caveats

Unlike the unary code calculus `Nat.Primrec.Code` in `PaperLib.Computability.Primrec.Code` (which packs pairs via Cantor pairing and has no arity side-condition), this module develops an explicit multi-arity primitive recursive syntax `Nat.Primrec.PRCode` operating directly on lists `List ℕ` of arguments, equipped with a computable arity checker `Nat.Primrec.PRCode.wellTyped`, stack-machine evaluation certificate trees `Nat.Primrec.PREvalTree` with sound and complete checking `Nat.Primrec.PREvalTree.check`, explicit Gödel encodings/decodings into `ℕ`, a total arity-2 code decoder `Nat.Primrec.decodePRTotal` defaulting to `Nat.Primrec.constTruePRCode`, and arithmetized evaluation predicates (`ValidPR`, `EvalCertPR`, `EvalPR`, `AllPR`, `BadRun`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Nat.Primrec.PRCode`, `Nat.Primrec.PRCode.wellTyped`, `Nat.Primrec.PRCode.Arity`: multi-arity primitive recursive syntax and decidable arity typing.
- `Nat.Primrec.evalPRCode`: total evaluator on `List ℕ` defaulting missing entries to `0`.
- `Nat.Primrec.PREvalTree`, `Nat.Primrec.PREvalTree.check`: stack-machine evaluation certificate trees and their computable verifier.
- `Nat.Primrec.encodePRCode`, `Nat.Primrec.decodePRCode`, `Nat.Primrec.encodePREvalTree`, `Nat.Primrec.decodePREvalTree`: canonical Cantor-paired Gödel numberings and total decoders.
- `Nat.Primrec.constTruePRCode`, `Nat.Primrec.decodePRTotal`, `Nat.Primrec.ValidPR`, `Nat.Primrec.EvalCertPR`, `Nat.Primrec.EvalPR`, `Nat.Primrec.AllPR`, `Nat.Primrec.BadRun`: total arity-2 code decoding and arithmetized evaluation predicates.

**Main results**

- `Nat.Primrec.PREvalTree.check_sound`, `Nat.Primrec.PREvalTree.exists_of_eval`: soundness and completeness of certificate-tree verification for `evalPRCode`.
- `Nat.Primrec.decodePRCode_encodePRCode`, `Nat.Primrec.encodePRCode_injective`, `Nat.Primrec.decodePREvalTree_encodePREvalTree`, `Nat.Primrec.encodePREvalTree_injective`: round-trip decoding identities, injectivity, and decidable equality for codes and trees.
- `Nat.Primrec.wellTyped_decodePRTotal`, `Nat.Primrec.decodePRTotal_of_validPR`, `Nat.Primrec.decodePRTotal_of_not_validPR`: arity-2 typing and fallback behavior of `decodePRTotal`.
- `Nat.Primrec.EvalCertPR.unique`, `Nat.Primrec.exists_evalCertPR`, `Nat.Primrec.evalPR_iff_evalPRCode`, `Nat.Primrec.EvalPR.unique`, `Nat.Primrec.exists_evalPR`: uniqueness, existence, and semantic characterization of certified and provable evaluation.
- `Nat.Primrec.allPR_iff_forall_evalPRCode_ne_zero`, `Nat.Primrec.allPR_iff_not_exists_badRun`: semantic and finite bad-run witness characterizations of universal acceptance `AllPR`.

**Literature-linked results**

- *theorem, exact match* — Sound and complete arithmetized evaluation certificates for multi-arity primitive recursive functions. (11 declarations; Gödel 1931; Kleene 1952; Odifreddi 1989)

**Sources**: [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; Cutland 1980, *Computability: An Introduction to Recursive Function Theory*; [Gödel 1931](https://doi.org/10.1007/bf01700692), *Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I*


### Generalized Geometric Progressions and Their Arithmetic-Term Representations

`PaperLib.Computability.Primrec.GeneralizedGeometric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/GeneralizedGeometric.lean) · 15 public theorems · 5 definitions · 404 lines

Flags: 4 formalization caveats

This module develops generalized geometric progressions of the `r`-th kind, `PaperLib.Nat.genGeomProg r q t = ∑ k ∈ Finset.range (t + 1), k ^ r * q ^ k`, following Matiyasevich (1993). All definitions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). We establish the summation-by-parts recurrence `(q - 1) * G_r(q, t) + 0 ^ r + q * ∑ j < r, r.choose j * G_j(q, t) = (t + 1)^r q^(t+1)`, Matiyasevich's polynomial-derivative recurrence, explicit closed forms for `G_0`, `G_1`, and `G_2`, and constructive arithmetic-term representations `PaperLib.Computability.ArithmeticTerm.genGeomProgTerm r` for every order `r : ℕ`.

**Main definitions**

- `PaperLib.Nat.genGeomProg`: generalized geometric progression `G_r(q, t) = ∑ k ∈ Finset.range (t + 1), k ^ r * q ^ k`.
- `PaperLib.Computability.ArithmeticTerm.genGeomProgZeroTerm`, `PaperLib.Computability.ArithmeticTerm.genGeomProgOneTerm`, `PaperLib.Computability.ArithmeticTerm.genGeomProgTwoTerm`: direct arithmetic-term representations for `G_0`, `G_1`, and `G_2`.
- `PaperLib.Computability.ArithmeticTerm.genGeomProgTerm`: constructive arithmetic-term representation for `G_r(q, t)` for arbitrary order `r : ℕ`.

**Main results**

- `PaperLib.Nat.genGeomProg_def`, `PaperLib.Nat.genGeomProg_zero_right`, `PaperLib.Nat.genGeomProg_succ_right`: unfolding and endpoint recurrences in `t`.
- `PaperLib.Nat.mul_sub_one_genGeomProg`: exact summation-by-parts recurrence for all `r : ℕ` and `1 ≤ q`.
- `PaperLib.Nat.genGeomProg_succ_add_sum_eq_eval_derivative`: Matiyasevich's polynomial-derivative recurrence.
- `PaperLib.Nat.mul_sub_one_genGeomProg_zero`, `PaperLib.Nat.genGeomProg_zero`, `PaperLib.Nat.mul_sub_one_sq_genGeomProg_one`, `PaperLib.Nat.genGeomProg_one`, `PaperLib.Nat.mul_sub_one_cube_genGeomProg_two`, `PaperLib.Nat.genGeomProg_two`: integer and natural-number closed forms for `G_0`, `G_1`, and `G_2`.
- `PaperLib.Computability.ArithmeticTerm.eval_genGeomProgZeroTerm`, `PaperLib.Computability.ArithmeticTerm.eval_genGeomProgOneTerm`, `PaperLib.Computability.ArithmeticTerm.eval_genGeomProgTwoTerm`, `PaperLib.Computability.ArithmeticTerm.eval_genGeomProgTerm`: correctness of the arithmetic-term representations for every base `2 ≤ qt.eval v`.

**Literature-linked results**

- *theorem, exact match* — Matiyasevich's recurrences, closed forms, and arithmetic-term representations for generalized geometric progressions. (12 declarations; Matiyasevich 1993)

**Sources**: Matiyasevich 1993, *Hilbert's Tenth Problem*


### The Grzegorczyk Hierarchy, Growth Bounds, Strict Separation, and Exhaustion

`PaperLib.Computability.Primrec.Grzegorczyk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/Grzegorczyk.lean) · 107 public theorems · 7 definitions · 1,040 lines

Multivariate Grzegorczyk subrecursive classes `Nat.GrzegorczykRec k` (`ℰ_k^{(m)}`) across all levels `k : ℕ` and arities `m : ℕ` on `List.Vector ℕ m`, bounded primitive recursion, low-level closure under truncated subtraction, branching, and bounded zero-minimization, sharp growth bounds at every level, the full strict unary hierarchy `ℰ_k^{(1)} ⊂ ℰ_{k + 1}^{(1)}` across all `k : ℕ`, and exhaustion of `Nat.Primrec'` and `Primrec` (`⋃ k, ℰ_k = 𝒫ℛ`).

**Main declarations**

- `List.Vector.supNorm`, `List.Vector.supNorm_def`, `List.Vector.supNorm_nil`, `List.Vector.supNorm_cons`, `List.Vector.supNorm_zero_eq_zero`, `List.Vector.supNorm_singleton`, `List.Vector.get_le_supNorm`, `List.Vector.head_le_supNorm`, `List.Vector.supNorm_tail_le`, `List.Vector.supNorm_ofFn_le_iff`, `List.Vector.supNorm_ofFn_lt`.
- `Nat.grzegorczykTower`, `Nat.grzegorczykTower_def`, `Nat.grzegorczykTower_zero`, `Nat.grzegorczykTower_succ`, `Nat.grzegorczykGen`, `Nat.grzegorczykGen_def`, `Nat.grzegorczykGen_zero`, `Nat.grzegorczykGen_one`, `Nat.grzegorczykGen_two`, `Nat.grzegorczykGen_add_three`, `Nat.GrzegorczykRec`, `Nat.GrzegorczykRec₁`, `Nat.grzegorczykRec₁_def`, `Nat.grzegorczykRec₁_iff`, `Nat.GrzegorczykRec₂`, `Nat.grzegorczykRec₂_def`, `Nat.grzegorczykRec₂_iff`.
- `Nat.strictMono_grzegorczykTower`, `Nat.monotone_grzegorczykTower`, `Nat.sq_add_two_le_grzegorczykTower`, `Nat.two_mul_add_two_lt_grzegorczykTower`, `Nat.lt_grzegorczykTower_self`, `Nat.strictMono_iterate_grzegorczykTower`, `Nat.monotone_iterate_grzegorczykTower`, `Nat.strictMono_iterate_grzegorczykTower_left`, `Nat.le_iterate_grzegorczykTower_self`, `Nat.two_mul_iterate_lt_iterate_grzegorczykTower_succ`, `Nat.sq_iterate_lt_iterate_grzegorczykTower_succ`, `Nat.two_pow_succ_le_iterate_grzegorczykTower`, `Nat.grzegorczykTower_lt_succ`, `Nat.grzegorczykTower_le_succ`, `Nat.monotone_grzegorczykTower_left`, `Nat.primrec_grzegorczykTower`, `Nat.primrec₂_grzegorczykGen`, `Nat.GrzegorczykRec.to_primrec'`, `Nat.GrzegorczykRec.primrec`, `Nat.GrzegorczykRec₁.primrec`, `Nat.GrzegorczykRec₂.primrec`.
- `Nat.GrzegorczykRec.of_eq`, `Nat.GrzegorczykRec.const`, `Nat.GrzegorczykRec.head`, `Nat.GrzegorczykRec.tail`, `Nat.GrzegorczykRec.Vec`, `Nat.GrzegorczykRec.vec_def`, `Nat.GrzegorczykRec.vec_iff`, `Nat.GrzegorczykRec.nil`, `Nat.GrzegorczykRec.cons`, `Nat.GrzegorczykRec.idv`, `Nat.GrzegorczykRec.comp'`, `Nat.GrzegorczykRec.comp₁`, `Nat.GrzegorczykRec.comp₂`, `Nat.GrzegorczykRec₁.comp₁`, `Nat.GrzegorczykRec₂.comp₂`, `Nat.GrzegorczykRec.of_boundedPrec`, `Nat.GrzegorczykRec₁.of_boundedPrec`, `Nat.GrzegorczykRec₂.of_boundedPrec_step`, `Nat.GrzegorczykRec.boundedPrec'`, `Nat.GrzegorczykRec.pred`, `Nat.GrzegorczykRec.sub`, `Nat.GrzegorczykRec.mono_succ`, `Nat.GrzegorczykRec.mono`, `Nat.GrzegorczykRec₁.mono_succ`, `Nat.GrzegorczykRec₁.mono`, `Nat.GrzegorczykRec₂.mono`, `Nat.GrzegorczykRec.max`, `Nat.GrzegorczykRec.condZero`, `Nat.GrzegorczykRec.if_lt`, `Nat.GrzegorczykRec.min`, `Nat.GrzegorczykRec.boundedMinZero`, `Nat.GrzegorczykRec.supNorm`, `Nat.GrzegorczykRec.add`, `Nat.GrzegorczykRec.mul`, `Nat.GrzegorczykRec.exists_le_supNorm_add`, `Nat.GrzegorczykRec.exists_le_mul_supNorm_add`, `Nat.GrzegorczykRec.exists_le_supNorm_add_two_pow`, `Nat.GrzegorczykRec.exists_lt_iterate_grzegorczykTower`, `Nat.GrzegorczykRec₁.exists_le_add`, `Nat.GrzegorczykRec₁.exists_le_linear`, `Nat.GrzegorczykRec₁.exists_le_pow`, `Nat.GrzegorczykRec₁.exists_lt_iterate_grzegorczykTower`, `Nat.grzegorczykRec₁_double`, `Nat.not_grzegorczykRec₁_zero_double`, `Nat.grzegorczykRec₁_sq_succ`, `Nat.not_grzegorczykRec₁_one_sq_succ`, `Nat.grzegorczykRec₁_three_tower_one`, `Nat.grzegorczykRec₁_two_pow`, `Nat.not_grzegorczykRec₁_two_two_pow`, `Nat.not_grzegorczykRec₁_two_tower_one`, `Nat.grzegorczykRec₁_tower`, `Nat.not_grzegorczykRec₁_tower`, `Nat.ssubset_grzegorczykRec₁`, `Nat.exists_grzegorczykRec_iff_primrec'`, `Nat.iUnion_grzegorczykRec_eq_primrec'`, `Nat.exists_grzegorczykRec₁_iff_primrec`, `Nat.iUnion_grzegorczykRec₁_eq_primrec`, `Nat.exists_grzegorczykRec`, `Nat.exists_not_grzegorczykRec`, `Nat.exists_grzegorczykRec₁`, `Nat.exists_not_grzegorczykRec₁`, `Nat.exists_grzegorczykRec₂`, `Nat.exists_not_grzegorczykRec₂`, `Nat.GrzegorczykRec.exists_vec`, `Nat.GrzegorczykRec.exists_not_vec`.

**Literature-linked results**

- *theorem, exact match* — Grzegorczyk hierarchy growth bounds, strict separation E_k ⊂ E_{k+1}, and exhaustion of primitive recursive functions. (31 declarations; Grzegorczyk 1953; Rose 1984)

**Sources**: [Rose 1984](https://openalex.org/W1579247651), *Subrecursion: Functions and Hierarchies*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Grzegorczyk 1953](https://zbmath.org/0052.24902), *Some classes of recursive functions*


### Kalmár Elementary Functions, Closure Properties, and Iterated Base-`2` Tower Separation

`PaperLib.Computability.Primrec.KalmarElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/KalmarElementary.lean) · 46 public theorems · 5 definitions · 465 lines

This module develops Csillag and Kalmár's class of elementary recursive functions as level `3` of the multivariate Grzegorczyk hierarchy (`Nat.KalmarElementary`, `Nat.KalmarElementary₁`, `Nat.KalmarElementary₂`), together with the two-variable and unary iterated base-`2` exponential towers (`Nat.iterExpTwo`, `Nat.expTowerTwo`). We establish closure of Kalmár elementary functions under addition, truncated subtraction, multiplication, base-`2` and general exponentiation, bounded finite-range sums and products, natural-number floor division and remainder, integer square root, quadratic pairing and projections, factorials, and binomial coefficients, prove the fixed-height base-`2` tower growth bound `f v < iterExpTwo d v.supNorm`, and separate `Nat.expTowerTwo` inside `ℰ_4^{(1)} \ ℰ_3^{(1)}`.

**Main declarations**

- `Nat.KalmarElementary`, `Nat.kalmarElementary_def`, `Nat.kalmarElementary_iff`, `Nat.KalmarElementary₁`, `Nat.kalmarElementary₁_def`, `Nat.kalmarElementary₁_iff`, `Nat.KalmarElementary₂`, `Nat.kalmarElementary₂_def`, `Nat.kalmarElementary₂_iff`.
- `Nat.iterExpTwo`, `Nat.iterExpTwo_def`, `Nat.iterExpTwo_zero`, `Nat.iterExpTwo_succ`, `Nat.iterExpTwo_add`, `Nat.strictMono_iterExpTwo`, `Nat.monotone_iterExpTwo`, `Nat.lt_iterExpTwo_succ_self`, `Nat.expTowerTwo`, `Nat.expTowerTwo_def`, `Nat.expTowerTwo_zero`, `Nat.expTowerTwo_succ`, `Nat.expTowerTwo_eq_iterExpTwo`.
- `Nat.KalmarElementary.primrec`, `Nat.KalmarElementary₁.primrec`, `Nat.KalmarElementary₂.primrec`, `Nat.kalmarElementary₂_add`, `Nat.kalmarElementary₂_sub`, `Nat.kalmarElementary₂_mul`, `Nat.kalmarElementary₁_two_pow`, `Nat.kalmarElementary₂_pow`, `Nat.KalmarElementary.finset_sum_range`, `Nat.KalmarElementary.finset_prod_range`, `Nat.kalmarElementary₂_div`, `Nat.kalmarElementary₂_mod`, `Nat.kalmarElementary₁_sqrt`, `Nat.kalmarElementary₂_pair`, `Nat.kalmarElementary₁_unpair_fst`, `Nat.kalmarElementary₁_unpair_snd`, `Nat.kalmarElementary₁_factorial`, `Nat.kalmarElementary₂_choose`.
- `Nat.KalmarElementary.exists_lt_iterExpTwo`, `Nat.KalmarElementary₁.exists_lt_iterExpTwo`, `Nat.grzegorczykRec₁_four_expTowerTwo`, `Nat.primrec_expTowerTwo`, `Nat.not_kalmarElementary₁_expTowerTwo`, `Nat.exists_kalmarElementary`, `Nat.exists_primrec_and_not_kalmarElementary`, `Nat.exists_kalmarElementary₁`, `Nat.exists_primrec_and_not_kalmarElementary₁`, `Nat.exists_kalmarElementary₂`, `Nat.exists_primrec₂_and_not_kalmarElementary₂`.

**Literature-linked results**

- *theorem, exact match* — Kalmár elementary functions (= E_3), closure laws, iterated base-2 exponential bound, and separation in E_4 \ E_3. (27 declarations; Grzegorczyk 1953; Rose 1984; Mazzanti 2002)

**Sources**: [Rose 1984](https://openalex.org/W1579247651), *Subrecursion: Functions and Hierarchies*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Grzegorczyk 1953](https://zbmath.org/0052.24902), *Some classes of recursive functions*; [Mazzanti 2002](https://doi.org/10.1002/1521-3870(200201)48:1<93::aid-malq93>3.0.co;2-8), *Plain Bases for Classes of Primitive Recursive Functions*


### Kleene's Normal Form Theorem, Computably Enumerable Projections, and Growth Domination

`PaperLib.Computability.Primrec.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/NormalForm.lean) · 49 public theorems · 3 definitions · 631 lines

This module develops Kleene's unary computation predicate `Nat.KleeneT` and output-extraction function `Nat.kleeneU`, establishes uniqueness and soundness/completeness of least-fuel computation witnesses, proves Kleene's Normal Form Theorem for partial recursive functions and total computable functions (both in partial `Nat.rfind` form and in total `Nat.find` value form), characterizes computably enumerable predicates `REPred` on arbitrary `Primcodable` carriers as existential projections of decidable binary primitive recursive relations, and establishes the eventual strict domination criterion `Nat.EventuallyDominatesPrimrec` for separating total computable functions (such as shifted and truncated Ackermann--Péter diagonals) from the unary primitive recursive class.

**Main declarations**

- `Nat.kleeneU`, `Nat.kleeneU_def`, `Nat.kleeneU_apply`, `Nat.kleeneU_pair`, `Nat.kleeneU_zero`: Kleene's output-extraction function $U(w) := \pi_2(w)$ and its evaluation rules.
- `Nat.KleeneT`, `Nat.kleeneT_iff`, `Nat.kleeneT_pair_iff`, `Nat.kleeneT_succ_pair_iff`, `Nat.instDecidableKleeneT`, `Nat.instDecidablePredKleeneT`, `Nat.not_kleeneT_zero_pair`, `Nat.not_kleeneT_zero`, `Nat.kleeneT_encode_zero`, `Nat.exists_kleeneT`, `Nat.exists_not_kleeneT`: Kleene's unary computation predicate $T_1(e, x, w)$, its decidability instances, zero-fuel exclusions, and non-vacuity witnesses.
- `Primrec.nat_kleeneU`, `Primrec.nat_kleeneT`, `Primrec.nat_kleeneT_rel`, `Primrec.nat_kleeneT_apply`: primitive recursiveness of `Nat.kleeneU` and `Nat.KleeneT`.
- `Nat.KleeneT.unique`, `Nat.KleeneT.mem_eval`, `Nat.mem_eval_ofNat_iff_kleeneT`, `Nat.dom_eval_ofNat_iff_exists_kleeneT`, `Nat.dom_eval_ofNat_iff_existsUnique_kleeneT`: uniqueness, soundness, and completeness of Kleene computation witnesses.
- `Nat.eval_ofNat_eq_kleeneU_rfind`, `Nat.eval_ofNat_eq_some_kleeneU_find`, `Nat.partrec_iff_exists_index_kleeneNormalForm`, `Nat.partrec_iff_exists_primrecRel_kleeneNormalForm`, `Nat.partrec_iff_exists_primrec₂_kleeneNormalForm`, `Nat.partrec_iff_exists_primrecRel_mem_kleeneNormalForm`, `Nat.computable_iff_exists_index_kleeneNormalForm`, `Nat.computable_iff_exists_index_kleeneU_find`, `Nat.computable_iff_exists_primrecRel_kleeneNormalForm`, `Nat.computable_iff_exists_primrec₂_kleeneNormalForm`, `Nat.computable_iff_exists_primrecRel_kleeneU_find`: Kleene's Normal Form Theorem for partial recursive and total computable functions on `ℕ`.
- `rePred_iff_exists_primrecRel`, `rePred_iff_exists_primrec₂_bool`: primitive recursive existential projection characterizations of `REPred` on any `[Primcodable α]`.
- `Nat.EventuallyDominatesPrimrec`, `Nat.eventuallyDominatesPrimrec_iff`, `Nat.EventuallyDominatesPrimrec.not_primrec`, `Nat.not_eventuallyDominatesPrimrec_of_primrec`, `Nat.EventuallyDominatesPrimrec.comp_add_right`, `Nat.EventuallyDominatesPrimrec.sub_const`, `Nat.EventuallyDominatesPrimrec.not_primrec_add_right`, `Nat.EventuallyDominatesPrimrec.not_primrec_sub_const`, `Nat.computable_ack_diag`, `Nat.eventuallyDominatesPrimrec_ack_diag`, `Nat.computable_ack_diag_shift`, `Nat.not_primrec_ack_diag_shift`, `Nat.computable_ack_diag_sub`, `Nat.not_primrec_ack_diag_sub`, `Nat.exists_eventuallyDominatesPrimrec`, `Nat.exists_not_eventuallyDominatesPrimrec`: eventual strict domination over unary primitive recursive functions and shifted/truncated Ackermann diagonal separations.

**Literature-linked results**

- *theorem, exact match* — Kleene's T-predicate, U-extractor, Normal Form Theorem, and RE projection theorem. (21 declarations; Kleene 1936; Kleene 1943; Kleene 1952)
- *theorem, exact match* — Ackermann-Péter diagonal growth domination separating computable functions from primitive recursive functions. (8 declarations; Ackermann 1928; Péter 1935; Odifreddi 1989)

**Sources**: [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Kleene 1936](https://doi.org/10.1007/bf01565439), *General recursive functions of natural numbers*; [Kleene 1943](https://doi.org/10.1090/s0002-9947-1943-0007371-8), *Recursive Predicates and Quantifiers*; [Ackermann 1928](https://doi.org/10.1007/bf01459088), *Zum Hilbertschen Aufbau der reellen Zahlen*; [Péter 1935](https://doi.org/10.1007/bf01472200), *Konstruktion nichtrekursiver Funktionen*


### Primitive Recursiveness of Fibonacci, Lucas, and Zeckendorf Representations

`PaperLib.Computability.Primrec.Zeckendorf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Primrec/Zeckendorf.lean) · 7 public theorems · 1 definitions · 220 lines

This module establishes primitive recursiveness for the classical Fibonacci sequence `Nat.fib`, the companion Lucas sequence `Nat.lucas`, the greatest-Fibonacci index function `Nat.greatestFib`, the Zeckendorf representation validator `List.IsZeckendorfRep`, the greedy Zeckendorf decomposition `Nat.zeckendorf`, Fibonacci list summation `l ↦ (l.map Nat.fib).sum`, and the Carlitz–Knuth Fibonacci successor shift `Nat.fibSuccShift`.

**Main results**

- `Primrec.nat_fib`, `Primrec.nat_lucas`: primitive recursiveness of the Fibonacci and companion Lucas sequences via bounded pair iteration.
- `Primrec.nat_greatestFib`, `Primrec.nat_zeckendorf`: primitive recursiveness of the greatest Fibonacci index and the greedy Zeckendorf decomposition via bounded greatest search and strong course-of-values recursion.
- `PrimrecPred.list_isZeckendorfRep`, `Primrec.list_sum_map_fib`, `Primrec.nat_fibSuccShift`: primitive recursiveness of the Zeckendorf validity predicate on `List ℕ`, Fibonacci index-list evaluation, and the Carlitz–Knuth successor shift.

**Literature-linked results**

- *theorem, close match* — Primitive recursiveness of Fibonacci/Lucas numbers and greedy Zeckendorf representations. (6 declarations; Zeckendorf 1972; Odifreddi 1989)
- *theorem, close match* — Primitive recursiveness of the Carlitz-Knuth Fibonacci successor shift. (1 declaration; Carlitz 1968; Knuth 1988)

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; Cutland 1980, *Computability: An Introduction to Recursive Function Theory*; [Zeckendorf 1972](https://zbmath.org/0252.10011), *Représentation des nombres naturels par une somme de nombres de Fibonacci ou de nombres de Lucas*; [Carlitz 1968](https://doi.org/10.1080/00150517.1968.12431213), *Fibonacci Representations*; [Knuth 1988](https://doi.org/10.1016/0893-9659(88)90176-0), *Fibonacci Multiplication*


