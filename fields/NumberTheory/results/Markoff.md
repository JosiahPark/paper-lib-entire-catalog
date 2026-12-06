# Markoff

Area `PaperLib.NumberTheory.Markoff` of DeepMind's PaperLib: 2 modules, 101 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Conjecture` | 36 | Markoff Numbers and Frobenius's Uniqueness Conjecture |
| `Coprime` | 65 | Markoff Numbers, Pairwise Coprimality, Quadratic Obstructions, and Frobenius's Conjecture |

### Markoff Numbers and Frobenius's Uniqueness Conjecture

`PaperLib.NumberTheory.Markoff.Conjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Markoff/Conjecture.lean) · 36 public theorems · 4 definitions · 597 lines

Flags: states conjecture(s)

This module defines the Markoff numbers (`Markoff.IsMarkovNumber` and `Markoff.markovNumbers`), establishes their basic unconditional properties and characterizations via maximal coordinates and ordered integer/natural Markoff triples, and formalizes Frobenius's Markoff Uniqueness Conjecture (`Markoff.IsMarkovUniqueAt` and `Markoff.MarkovUniquenessConjecture`) following Mathlib's `RiemannHypothesis` pattern.

**Main declarations**

- `Markoff.IsMarkovNumber`, `Markoff.isMarkovNumber_def`, `Markoff.isMarkovNumber_iff`, `Markoff.markovNumbers`, `Markoff.markovNumbers_def`, `Markoff.mem_markovNumbers_iff`: predicate and set of Markoff numbers (coordinates of `TauCeti.positiveMarkoffTriples`).
- `Markoff.IsMarkovNumber.pos`, `Markoff.IsMarkovNumber.exists_positiveMarkoffTriple_forall_le`, `Markoff.isMarkovNumber_iff_exists_sup'`, `Markoff.isMarkovNumber_iff_exists_ordered`, `Markoff.isMarkovNumber_iff_exists_ordered_nat`, `Markoff.infinite_markovNumbers`: positivity, descent to a maximal coordinate, ordered characterizations, and infinitude.
- `Markoff.IsMarkovUniqueAt`, `Markoff.isMarkovUniqueAt_def`, `Markoff.isMarkovUniqueAt_iff`, `Markoff.isMarkovUniqueAt_iff_ordered`, `Markoff.isMarkovUniqueAt_iff_subsingleton`, `Markoff.IsMarkovNumber.isMarkovUniqueAt_iff_existsUnique`, `Markoff.isMarkovUniqueAt_of_not_isMarkovNumber`, `Markoff.MarkovUniquenessConjecture`, `Markoff.markovUniquenessConjecture_def`, `Markoff.markovUniquenessConjecture_iff`, `Markoff.markovUniquenessConjecture_iff_existsUnique`, `Markoff.markovUniquenessConjecture_iff_exists_perm`, `Markoff.MarkovUniquenessConjecture.existsUnique`, `Markoff.MarkovUniquenessConjecture.exists_perm`: canonical open-conjecture `Prop` statements, equivalences, and conditional corollaries.
- `Markoff.one_mem_markovNumbers`, `Markoff.two_mem_markovNumbers`, `Markoff.five_mem_markovNumbers`, `Markoff.thirteen_mem_markovNumbers`, `Markoff.twentyNine_mem_markovNumbers`, `Markoff.thirtyFour_mem_markovNumbers`, `Markoff.not_mem_markovNumbers_of_nonpos`, `Markoff.three_not_mem_markovNumbers`, `Markoff.four_not_mem_markovNumbers`, `Markoff.six_not_mem_markovNumbers`, `Markoff.ordered_markoff_eq_of_le_six`, `Markoff.isMarkovUniqueAt_of_le_five`, `Markoff.exists_markoffSet_distinct_same_max`, `Markoff.exists_positiveMarkoffTriples_mem_not_perm`: positive and negative witnesses, small-`c` classification and base-case uniqueness, and positivity/maximality sharpness witnesses.

**Literature-linked results**

- *conjecture, exact match* — Formal statement of the open Markoff uniqueness conjecture asserting every Markoff number appears as the maximum of a unique positive triple. (1 declaration; Markoff 1879; Aigner 2013)

**Sources**: [Markoff 1879](https://doi.org/10.1007/bf02086269), *Sur les formes quadratiques binaires indéfinies*; [Aigner 2013](https://doi.org/10.1007/978-3-319-00888-2), *Markov's Theorem and 100 Years of the Uniqueness Conjecture*; [Baragar 1996](https://doi.org/10.4153/cmb-1996-001-x), *On the Unicity Conjecture for Markoff Numbers*


### Markoff Numbers, Pairwise Coprimality, Quadratic Obstructions, and Frobenius's Conjecture

`PaperLib.NumberTheory.Markoff.Coprime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Markoff/Coprime.lean) · 65 public theorems · 4 definitions · 822 lines

Flags: states conjecture(s)

This module builds directly on `TauCeti.NumberTheory.Markoff.{Basic,Descent,Tree}` to develop the fundamental divisibility and congruence theory of positive Markoff triples and Markoff numbers, together with the canonical (under standard Lean axioms) formulation of Frobenius's Markoff uniqueness conjecture.

**Main declarations**

- **Markoff numbers**: `TauCeti.IsMarkoffNumber`, `TauCeti.isMarkoffNumber_def`, `TauCeti.isMarkoffNumber_iff`, `TauCeti.IsMarkoffNumber.pos`, `TauCeti.IsMarkoffNumber.one_le`, `TauCeti.isMarkoffNumber_of_mem_positiveMarkoffTriples`, `TauCeti.IsMarkoffNumber.exists_mem_positiveMarkoffTriples_max`, `TauCeti.IsMarkoffNumber.exists_ordered_triple`, concrete positive witnesses (`1`, `2`, `5`, `13`, `29`), and negative witnesses (`0`, `3`, `4`, `6`, `7`, `11`).
- **Pairwise coprimality**: `TauCeti.isCoprime_of_mem_positiveMarkoffTriples`, `TauCeti.gcd_eq_one_of_mem_positiveMarkoffTriples`, `TauCeti.not_three_dvd_of_mem_positiveMarkoffTriples`, `TauCeti.not_three_dvd_of_isMarkoffNumber`, and `TauCeti.isCoprime_markoffVieta_self`.
- **Singular vs. non-singular triples**: `TauCeti.IsSingularMarkoffTriple`, `TauCeti.isSingularMarkoffTriple_def`, `TauCeti.isSingularMarkoffTriple_iff`, `TauCeti.forall_le_two_iff_exists_eq_of_mem_positiveMarkoffTriples`, `TauCeti.forall_le_two_iff_exists_ne_eq_of_mem_positiveMarkoffTriples`, `TauCeti.isSingularMarkoffTriple_tfae`, `TauCeti.injective_of_mem_positiveMarkoffTriples_of_not_isSingular`, and `TauCeti.existsUnique_max_gt_two_of_not_isSingular`.
- **Quadratic residue obstruction**: `TauCeti.exists_modEq_and_dvd_sq_add_one`, `TauCeti.IsMarkoffNumber.exists_dvd_sq_add_one`, `TauCeti.IsMarkoffNumber.isSquare_neg_one_zmod`, `TauCeti.IsMarkoffNumber.mod_four_eq_one_of_prime_dvd`, `TauCeti.IsMarkoffNumber.not_four_dvd`, `TauCeti.IsMarkoffNumber.mod_four_ne_three`, `TauCeti.IsMarkoffNumber.mod_four_eq_one_or_two`, and `TauCeti.IsMarkoffNumber.exists_eq_sq_add_sq`.
- **Frobenius's Markoff uniqueness conjecture**: `TauCeti.MarkoffUniquenessAt`, `TauCeti.markoffUniquenessAt_def`, `TauCeti.markoffUniquenessAt_iff`, `TauCeti.MarkoffUniquenessConjecture`, `TauCeti.markoffUniquenessConjecture_def`, `TauCeti.markoffUniquenessConjecture_iff`, `TauCeti.markoffUniquenessAt_iff_ordered`, `TauCeti.markoffUniquenessConjecture_iff_ordered`, and unconditional base cases `TauCeti.markoffUniquenessAt_one`, `TauCeti.markoffUniquenessAt_two`, `TauCeti.markoffUniquenessAt_five`, `TauCeti.markoffUniquenessAt_thirteen`, `TauCeti.markoffUniquenessAt_twenty_nine`.

**Literature-linked results**

- *conjecture, exact match* — TauCeti formulation of the open Markoff uniqueness conjecture over positive Markoff triples. (1 declaration; Markoff 1879; Aigner 2013)

**Sources**: [Markoff 1879](https://doi.org/10.1007/bf02086269), *Sur les formes quadratiques binaires indéfinies*; [Aigner 2013](https://doi.org/10.1007/978-3-319-00888-2), *Markov's Theorem and 100 Years of the Uniqueness Conjecture*; [Baragar 1996](https://doi.org/10.4153/cmb-1996-001-x), *On the Unicity Conjecture for Markoff Numbers*


