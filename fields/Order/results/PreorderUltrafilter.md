# Preorder Ultrafilter

Area `PaperLib.Order.PreorderUltrafilter` of DeepMind's PaperLib: 1 modules, 57 public theorems, 6 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PreorderUltrafilter` | 57 | Proper Filters and Ultrafilters on Preorders |

### Proper Filters and Ultrafilters on Preorders

`PaperLib.Order.PreorderUltrafilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PreorderUltrafilter.lean) · 57 public theorems · 6 definitions · 786 lines

This module develops the theory of proper order filters and Kunen–Jech preorder ultrafilters on arbitrary preorders `(P, ≤)` (without assuming lattice operations, a bottom element, or a top element):

- **Proper filters and preorder ultrafilters**: extends `Order.PFilter.IsProper` with unfolding and non-membership characterizations, defines `Order.PFilter.IsPreorderUltrafilter F` as `F.IsProper ∧ IsMax F` (maximality in the poset `Order.PFilter P` of all filters on `P`), packages bundled preorder ultrafilters as `Order.PFilter.PreorderUltrafilter P`, defines the set-level Kunen–Jech predicate `Set.IsPreorderUltrafilter U` (proper filter admitting no strictly larger filter subset `V ⊃ U`), proves their equivalence, and establishes directed- and chain-union closure of `Order.IsPFilter`.
- **Non-existence obstructions and principal ultrafilters**: proves that `Order.IsPFilter Set.univ` holds if and only if `P` is nonempty and codirected (`Order.isPFilter_univ_iff`), shows that no preorder ultrafilters exist when `Set.univ` is a filter or `P` is codirected (in particular, on any preorder with `OrderBot`), and characterizes principal preorder ultrafilters via minimal elements (`Order.PFilter.isPreorderUltrafilter_principal_iff_of_not_isPFilter_univ`).
- **Zorn extension and nonemptiness dichotomy**: proves Zorn's extension theorem for preorder ultrafilters (`Order.PFilter.exists_le_isPreorderUltrafilter_of_forall_not_le`), separation of incompatible elements (`Order.PFilter.exists_mem_isPreorderUltrafilter_of_no_lower_bound`), and the exact existence characterization `Nonempty (Order.PFilter.PreorderUltrafilter P) ↔ ¬ IsCodirectedOrder P` (and `↔ ¬ Order.IsPFilter Set.univ` when `Nonempty P`).
- **Powerset specializations**: establishes canonical bijections from `Ultrafilter α` onto `Order.PFilter.PreorderUltrafilter {s : Set α // s.Nonempty}` for `[Nontrivial α]` (`Ultrafilter.nonemptySetPreorderUltrafilterEquiv`) and onto maximal proper filters `{F : Order.PFilter (Set α) // F.IsMaximalProper}` for all `α` (`Ultrafilter.maximalProperPFilterEquiv`).
- **Separation witnesses**: provides positive witnesses on the V-shaped three-element poset `{x : Bool × Bool // x ≠ (false, false)}` and sharp negative witnesses on `ℕᵒᵈ`, `Empty`, and `Set ℕ`.

**Main declarations**

- `Order.PFilter.isProper_def`, `Order.PFilter.isProper_iff_exists_notMem`, `Order.PFilter.IsProper.ne_univ`: properness API on `Order.PFilter`.
- `Order.PFilter.IsPreorderUltrafilter`, `Order.PFilter.isPreorderUltrafilter_def`, `Order.PFilter.isPreorderUltrafilter_iff`, `Order.PFilter.isPreorderUltrafilter_iff_forall`, `Order.PFilter.IsPreorderUltrafilter.isProper`, `Order.PFilter.IsPreorderUltrafilter.isMax`, `Order.PFilter.IsPreorderUltrafilter.eq_of_le`, `Order.PFilter.IsPreorderUltrafilter.not_lt`, `Order.PFilter.IsPreorderUltrafilter.isMaximalProper`, `Order.PFilter.PreorderUltrafilter`, `Order.PFilter.PreorderUltrafilter.ext`, `Order.PFilter.PreorderUltrafilter.coe_mk`: bundled and unbundled preorder ultrafilters.
- `Set.IsPreorderUltrafilter`, `Set.isPreorderUltrafilter_def`, `Set.isPreorderUltrafilter_iff`, `Set.IsPreorderUltrafilter.isPFilter`, `Set.IsPreorderUltrafilter.ne_univ`, `Set.IsPreorderUltrafilter.not_isPFilter_of_ssubset`, `Order.IsPFilter.isPreorderUltrafilter_toPFilter_iff`, `Order.PFilter.isPreorderUltrafilter_iff_isPreorderUltrafilter_coe`, `Set.IsPreorderUltrafilter.toPFilter`, `Set.coe_toPFilter`, `Set.mem_toPFilter`, `Order.isPFilter_sUnion_of_directedOn`, `Order.isPFilter_sUnion_of_isChain`: set-level preorder ultrafilters, filter-type equivalence, and directed/chain union closure.
- `Order.isPFilter_univ_iff`, `Order.PFilter.not_isPreorderUltrafilter_of_isPFilter_univ`, `Order.PFilter.isEmpty_preorderUltrafilter_of_isPFilter_univ`, `Order.PFilter.not_isPreorderUltrafilter_of_principal_eq_univ`, `Order.PFilter.isEmpty_preorderUltrafilter_of_principal_eq_univ`, `Order.PFilter.isEmpty_preorderUltrafilter_of_isCodirectedOrder`, `Order.PFilter.isEmpty_preorderUltrafilter_of_orderBot`: non-existence obstructions.
- `Order.PFilter.IsPreorderUltrafilter.minimal_of_principal`, `Order.PFilter.isPreorderUltrafilter_principal_of_isProper_of_minimal`, `Order.PFilter.isPreorderUltrafilter_principal_of_nonempty_preorderUltrafilter_of_minimal`, `Order.PFilter.isPreorderUltrafilter_principal_iff_of_not_isPFilter_univ`: principal preorder ultrafilter characterizations.
- `Order.PFilter.exists_le_isPreorderUltrafilter_of_exists_mem_not_le`, `Order.PFilter.exists_le_isPreorderUltrafilter_of_forall_not_le`, `Order.PFilter.exists_mem_isPreorderUltrafilter_of_no_lower_bound`, `Order.PFilter.nonempty_preorderUltrafilter_of_no_lower_bound`, `Order.PFilter.nonempty_preorderUltrafilter_iff_not_isCodirectedOrder`, `Order.PFilter.nonempty_preorderUltrafilter_iff_not_isPFilter_univ`: Zorn extension and existence dichotomy.
- `Ultrafilter.nonemptySetPreorderUltrafilterEquiv`, `Ultrafilter.mem_nonemptySetPreorderUltrafilterEquiv_apply`, `Ultrafilter.mem_nonemptySetPreorderUltrafilterEquiv_symm_apply`, `Ultrafilter.nonempty_mem_nonemptySetPreorderUltrafilterEquiv_symm_iff`, `Ultrafilter.maximalProperPFilterEquiv`, `Ultrafilter.mem_maximalProperPFilterEquiv_apply`, `Ultrafilter.mem_maximalProperPFilterEquiv_symm_apply`: powerset specializations.
- `Order.PFilter.isPreorderUltrafilter_principal_vShaped_left`, `Order.PFilter.isPreorderUltrafilter_principal_vShaped_right`, `Order.PFilter.nonempty_preorderUltrafilter_vShaped`, `Order.PFilter.nontrivial_preorderUltrafilter_vShaped`, `Order.PFilter.isProper_principal_orderDual_nat`, `Order.isPFilter_univ_orderDual_nat`, `Order.PFilter.isEmpty_preorderUltrafilter_orderDual_nat`, `Order.not_isPFilter_univ_empty`, `Order.PFilter.isEmpty_preorderUltrafilter_empty`, `Order.isPFilter_univ_set_nat`, `Order.PFilter.isEmpty_preorderUltrafilter_set_nat`: positive and negative separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves chain/directed-union closure of preorder filters, nonexistence of preorder ultrafilters on codirected preorders (including preorders with bottom), principal ultrafilter characterization via minimal elements, Zorn extension, and the nonemptiness dichotomy (nonempty iff not codirected). (8 declarations; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


