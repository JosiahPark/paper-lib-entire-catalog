# Rank Enumeration

Area `PaperLib.LinearAlgebra.RankEnumeration` of DeepMind's PaperLib: 1 modules, 24 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RankEnumeration` | 24 | Enumeration of Matrices of Fixed Rank over a Finite Field |

### Enumeration of Matrices of Fixed Rank over a Finite Field

`PaperLib.LinearAlgebra.RankEnumeration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/RankEnumeration.lean) · 24 public theorems · 4 definitions · 493 lines

This module defines the finset `Matrix.rankFinset m n F k` of `m × n` matrices of rank `k` over a finite field `F` and establishes the exact rank enumeration formulas for arbitrary finite index types `m`, `n` and arbitrary `k : ℕ` (including `k = 0` and `k > min |m| |n|`).

**Main declarations**

- `Matrix.rankFinset`, `Matrix.rankFinset_def`, `Matrix.mem_rankFinset`, `Matrix.coe_rankFinset`, `Matrix.rankFinset_eq_empty_of_card_height_lt`, `Matrix.rankFinset_eq_empty_of_card_width_lt`, `Matrix.rankFinset_eq_empty_of_lt`, `Matrix.rankFinset_zero`, `Matrix.card_rankFinset_zero`, `Matrix.card_rankFinset_transpose`, `Matrix.sum_card_rankFinset`: the finset of `m × n` matrices of rank `k` over a finite field, boundary characterizations, transpose invariance, and total-space partition identity.
- `Matrix.card_rankFinset_mul_card_GL`: exact natural-number product identity `(rankFinset m n F k).card * Nat.card (GL (Fin k) F) = (∏ j : Fin k, (q ^ |m| - q ^ j)) * (∏ j : Fin k, (q ^ |n| - q ^ j))`, valid for all `k : ℕ`.
- `Matrix.card_rankFinset_eq_div_card_GL`, `Matrix.card_rankFinset_eq_prod_rat`: exact Migler--Morrison--Ogle rank enumeration formula in `ℕ` and `ℚ`, together with square (`Matrix.card_rankFinset_sq_eq_prod_rat`), `Fin` (`Matrix.card_rankFinset_fin_eq_prod_rat`, `Matrix.card_rankFinset_fin_rect_eq_prod_rat`), and rank-one (`Matrix.card_rankFinset_one_mul`, `Matrix.card_rankFinset_one_eq_rat`) specializations and nonemptiness criterion (`Matrix.rankFinset_nonempty_iff`, `Matrix.rankFinset_eq_empty_iff`).
- `Matrix.card_rankFinset_fin_two_zmod_two_zero`, `Matrix.card_rankFinset_fin_two_zmod_two_one`, `Matrix.card_rankFinset_fin_two_zmod_two_two`, `Matrix.card_rankFinset_fin_two_zmod_two_three`: concrete enumeration witnesses for `2 × 2` matrices over `ZMod 2`.

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Migler, Morrison & Ogle 2004](https://doi.org/10.48550/arxiv.math/0403314), *Weight and rank of matrices over finite fields*; [Landsberg 1893](https://doi.org/10.1515/crll.1893.111.87), *Ueber eine Anzahlbestimmung und eine damit zusammenhängende Reihe*; [Morrison 2006](https://doi.org/10.48550/arxiv.math/0606056), *Integer sequences and matrices over finite fields*


