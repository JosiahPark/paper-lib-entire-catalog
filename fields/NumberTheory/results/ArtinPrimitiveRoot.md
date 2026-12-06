# Artin Primitive Root

Area `PaperLib.NumberTheory.ArtinPrimitiveRoot` of DeepMind's PaperLib: 3 modules, 60 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 39 | Artin's Primitive Root Conjecture, Local Progression Obstructions, and Admissible Progressions |
| `MurtySrinivasan` | 8 | The Murty--Srinivasan Criterion for Artin's Primitive Root Conjecture |
| `OrderReciprocalSum` | 13 | Order-Reciprocal Sum for Artin's Primitive Root Conjecture |

### Artin's Primitive Root Conjecture, Local Progression Obstructions, and Admissible Progressions

`PaperLib.NumberTheory.ArtinPrimitiveRoot.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArtinPrimitiveRoot/Basic.lean) · 39 public theorems · 4 definitions · 883 lines

Flags: states conjecture(s)

This module formalizes the foundational theory of primitive roots modulo primes and Artin's primitive root conjecture (1927) under standard Lean axioms, together with the local congruence and quadratic-reciprocity obstructions and Chinese Remainder constructions of admissible progressions for Heath-Brown's theorem on prime triples (1986).

**Main declarations**

- Unit-group, prime-divisor, and quadratic-residue characterizations (`namespace ZMod`): `ZMod.orderOf_eq_sub_one_iff_exists_units`, `ZMod.orderOf_intCast_eq_sub_one_tfae`, `ZMod.orderOf_intCast_eq_sub_one_iff`, `ZMod.orderOf_intCast_eq_sub_one_iff_exists_units`, `ZMod.orderOf_dvd_half_sub_one_of_isSquare`, `ZMod.orderOf_ne_sub_one_of_isSquare`, `ZMod.setOf_prime_orderOf_neg_one_eq`.
- Artin primitive-root bases, canonical open conjecture, and unconditional necessity (`namespace Int`): `Int.IsArtinPrimitiveRoot`, `Int.isArtinPrimitiveRoot_def`, `Int.isArtinPrimitiveRoot_iff`, `Int.isArtinPrimitiveRoot_iff_forall_exists_gt`, `Int.isArtinPrimitiveRoot_iff_frequently`, `Int.IsArtinPrimitiveRoot.exists_prime_gt`, `Int.ArtinPrimitiveRootConjecture`, `Int.artinPrimitiveRootConjecture_def`, `Int.artinPrimitiveRootConjecture_iff`, `Int.ArtinPrimitiveRootConjecture.isArtinPrimitiveRoot`, `Int.ArtinPrimitiveRootConjecture.isArtinPrimitiveRoot_prime`, `Int.setOf_prime_orderOf_neg_one_eq`, `Int.not_isArtinPrimitiveRoot_neg_one`, `Int.orderOf_zmod_ne_sub_one_of_isSquare`, `Int.setOf_prime_orderOf_eq_sub_one_subset_two_of_isSquare`, `Int.not_isArtinPrimitiveRoot_of_isSquare`, `Int.not_isArtinPrimitiveRoot_zero`, `Int.not_isArtinPrimitiveRoot_one`, `Int.ArtinPrimitiveRootConjecture.isArtinPrimitiveRoot_iff`.
- Dual fixed-prime infinitude via Dirichlet's theorem (`namespace Nat`): `Nat.infinite_prime_primitiveRoot_mod_of_prime`.
- Local progression obstructions and quadratic-reciprocity sharpness witness (`namespace Nat`): `Nat.finite_prime_modEq_zero_primitiveRoot`, `Nat.finite_prime_modEq_primitiveRoot_of_not_coprime`, `Nat.jacobiSym_two_eq_of_modEq`, `Nat.jacobiSym_prime_eq_of_modEq`, `Nat.setOf_prime_modEq_primitiveRoot_eq_empty_of_jacobiSym_eq_one`, `Nat.setOf_prime_modEq_primitiveRoot_three_five_seven_eq_empty`, `Nat.heathBrown_jacobi_obstruction_three_five_seven`.
- Admissible Heath-Brown progressions and conditional consequences (`namespace Nat`): `Nat.exists_heathBrown_progression_of_three_primes`, `Nat.heathBrown_progression_five_thirteen_seventeen`, `Nat.HeathBrownThreePrimesProperty`, `Nat.heathBrownThreePrimesProperty_def`, `Nat.heathBrownThreePrimesProperty_iff`, `Nat.HeathBrownThreePrimesProperty.exists_isArtinPrimitiveRoot_of_three_primes`, `Nat.HeathBrownThreePrimesProperty.at_most_two_exceptional_primes`, `Nat.HeathBrownThreePrimesProperty.infinite_mutual_primitive_root_primes`.

**Literature-linked results**

- *conjecture, exact match* — Artin's primitive root conjecture: every integer other than -1 and perfect squares generates (Z/pZ)× for infinitely many primes p. (1 declaration; Hooley 1967; Heath-Brown 1986; Moree 2012)
- *theorem, exact match* — Local congruence and quadratic-reciprocity obstructions and admissible progressions for Heath-Brown's prime-triple theorem. (8 declarations; Heath-Brown 1986; Gupta & Murty 1984; Moree 2012)
- *theorem, exact match* — Primitive-root base predicate, trivial obstructions at -1 and perfect squares, and equivalence lemmas for Artin's primitive root conjecture. (31 declarations; Hooley 1967; Moree 2012; Murty 1988; Apostol 1976)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hooley 1967](https://doi.org/10.1515/crll.1967.225.209), *On Artin's conjecture*; [Heath-Brown 1986](https://doi.org/10.1093/qmath/37.1.27), *Artin's conjecture for primitive roots*; [Moree 2012](https://doi.org/10.1515/integers-2012-0043), *Artin's Primitive Root Conjecture – A Survey*; [Gupta & Murty 1984](https://doi.org/10.1007/bf01388719), *A remark on Artin's conjecture*; [Murty 1988](https://doi.org/10.1007/bf03023749), *Artin’s conjecture for primitive roots*


### The Murty--Srinivasan Criterion for Artin's Primitive Root Conjecture

`PaperLib.NumberTheory.ArtinPrimitiveRoot.MurtySrinivasan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArtinPrimitiveRoot/MurtySrinivasan.lean) · 8 public theorems · 0 definitions · 198 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

Formalizes the Murty--Srinivasan sufficient condition for Artin's primitive root conjecture: if `a : ℤ` satisfies `a ≠ -1` and `¬ IsSquare a`, and the order-reciprocal summatory function satisfies $$S_a(x) := \sum_{\substack{p &lt; x \\ p \nmid a}} \frac{1}{\mathrm{ord}_p(a)} = O(x^{1/4})$$ as $x \to \infty$, then `a` is a primitive root modulo infinitely many prime numbers (`Int.IsArtinPrimitiveRoot a`).

**Megatheorems (literature results taken as axioms)**

- `murtySrinivasan_isArtinPrimitiveRoot` — Murty--Srinivasan Criterion [Ram Murty & Srinivasan 1987; Moree 2012]

**Main declarations**

- Unmarked standard-Lean-axioms base cases and sharpness witnesses: `Int.orderOf_zmod_eq_sub_one_of_safe_prime`, `Int.orderOf_two_zmod_eleven`, `Int.isArtinPrimitiveRoot_of_infinite_safe_primes`, `Int.not_murtySrinivasan_without_not_isSquare`, `Int.not_murtySrinivasan_premise_at_neg_one_and_one`.
- Published external pillar and `@[megatheorem_corollary]` consequences: `Int.murtySrinivasan_isArtinPrimitiveRoot`, `Int.murtySrinivasan_isArtinPrimitiveRoot_of_rpow`, `Int.murtySrinivasan_isArtinPrimitiveRoot_of_one_lt`, `Int.artinPrimitiveRootConjecture_of_forall_artinOrderRecipSum_isBigO`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized megatheorem stating the Murty-Srinivasan criterion: if a ≠ -1 is not a square and the order-reciprocal sum is O(x^(1/4)), then a is a primitive root modulo infinitely many primes. (1 declaration; Ram Murty & Srinivasan 1987; Moree 2012)
- *theorem, exact match* — Safe-prime primitive-root witnesses, necessity of non-square and non-unit hypotheses, and sub-quarter exponent corollaries of the Murty-Srinivasan criterion. (8 declarations; Ram Murty & Srinivasan 1987; Moree 2012; Montgomery & Vaughan 2006)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Ram Murty & Srinivasan 1987](https://doi.org/10.4153/cmb-1987-012-5), *Some Remarks on Artin's Conjecture*; [Moree 2012](https://doi.org/10.1515/integers-2012-0043), *Artin's Primitive Root Conjecture – A Survey*


### Order-Reciprocal Sum for Artin's Primitive Root Conjecture

`PaperLib.NumberTheory.ArtinPrimitiveRoot.OrderReciprocalSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArtinPrimitiveRoot/OrderReciprocalSum.lean) · 13 public theorems · 1 definitions · 397 lines

Defines the Murty--Srinivasan order-reciprocal summatory function $$S_a(x) := \sum_{\substack{p &lt; x \\ p \nmid a}} \frac{1}{\mathrm{ord}_p(a)}$$ for `a : ℤ` and `x : ℝ`, together with its elementary monotonicity, Chebyshev prime-counting upper bounds, quantitative Mertens divergence lower bound for nonzero `a`, and unconditional failure of $O(x^{1/4})$ growth at the trivial unit bases $a = \pm 1$.

**Main declarations**

- `Int.artinOrderRecipSum`, `Int.artinOrderRecipSum_def`, `Int.artinOrderRecipSum_of_le_two`, `Int.artinOrderRecipSum_zero_left`, `Int.artinOrderRecipSum_nonneg`, `Int.artinOrderRecipSum_mono`, `Int.artinOrderRecipSum_le_primeCounting`, `Int.artinOrderRecipSum_isBigO_div_log`.
- `Int.mertensSecondSum_sub_primeFactors_le_artinOrderRecipSum`, `Int.tendsto_artinOrderRecipSum_atTop`.
- `Int.artinOrderRecipSum_one_eq_primeCounting`, `Int.half_primeCounting_le_artinOrderRecipSum_neg_one`, `Int.not_artinOrderRecipSum_isBigO_quarter_one`, `Int.not_artinOrderRecipSum_isBigO_quarter_neg_one`.

**Literature-linked results**

- *theorem, exact match* — Order-reciprocal summatory function ∑_{p &lt; x, p ∤ a} 1/ord_p(a), monotonicity, Chebyshev upper bounds, Mertens divergence, and trivial unit evaluations. (13 declarations; Ram Murty & Srinivasan 1987; Moree 2012; Montgomery & Vaughan 2006; Apostol 1976)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Ram Murty & Srinivasan 1987](https://doi.org/10.4153/cmb-1987-012-5), *Some Remarks on Artin's Conjecture*; [Moree 2012](https://doi.org/10.1515/integers-2012-0043), *Artin's Primitive Root Conjecture – A Survey*


