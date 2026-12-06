# Well Founded Sum

Area `PaperLib.Order.WellFoundedSum` of DeepMind's PaperLib: 1 modules, 35 public theorems, 1 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `WellFoundedSum` | 35 | Well-Founded Additive Submonoids and Lexicographic Products |

### Well-Founded Additive Submonoids and Lexicographic Products

`PaperLib.Order.WellFoundedSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellFoundedSum.lean) · 35 public theorems · 1 definitions · 404 lines

This file develops reusable order-theoretic infrastructure for well-foundedness (`Set.IsWF`) of additive submonoid closures, explicit natural-number linear combination sets, and lexicographic products.

**Main declarations**

- `Set.natLinearCombinationSet`, `Set.natLinearCombinationSet_def`, `Set.mem_natLinearCombinationSet_iff`, `Set.mem_natLinearCombinationSet_iff_mul`
- `Set.natLinearCombinationSet_eq_addSubmonoid_closure`
- `Set.IsWF.addSubmonoid_closure_of_nonneg`, `Set.IsWF.addSubmonoid_closure`
- `Set.IsWF.natLinearCombinationSet`, `Set.IsWF.natLinearCombinationSet_of_pos`
- `Set.IsWF.sum_nsmul_min_le`, `Set.IsWF.sum_le_natFloor_div_min`
- `Set.IsWF.wellFoundedLT`, `Set.IsWF.prodLex`, `Set.isWF_prodLex_iff`
- `Set.IsWF.prodLex_of_wellFoundedLT`, `Set.IsWF.prodLex_nat`
- `Set.IsWF.wellFoundedLT_prodLex`, `Set.IsWF.wellFoundedLT_prodLex_nat`, `Set.IsWF.wellFoundedLT_subtype_prodLex`, `Set.IsWF.wellFoundedLT_subtype_prodLex_nat`
- `Set.isWF_addSubmonoid_closure_one_sqrt_two`, `Set.isWF_natLinearCombinationSet_one_sqrt_two`, `Set.not_isWF_addSubmonoid_closure_neg_one`, `Set.not_isWF_addSubmonoid_closure_inv_nat_succ`, `Set.not_isWF_prodLex_nat_neg_nat`

**Literature-linked results**

- *theorem, exact match* — Proves that for any well-founded nonnegative subset Y of a linearly ordered cancellative commutative additive monoid, its additive submonoid closure and natural-number linear combination set are well-founded, bounds total multiplicities via the minimum element, establishes well-foundedness of lexicographic products, and gives sharpness witnesses in ℝ. (9 declarations; Neumann 1949)

**Sources**: [Neumann 1949](https://doi.org/10.1090/s0002-9947-1949-0032593-5), *On Ordered Division Rings*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


