# Index Three Subgroup

Area `PaperLib.FieldTheory.IndexThreeSubgroup` of DeepMind's PaperLib: 1 modules, 22 public theorems, 1 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `IndexThreeSubgroup` | 22 | Sumsets of Multiplicative Subgroups of Index Three in a Field |

### Sumsets of Multiplicative Subgroups of Index Three in a Field

`PaperLib.FieldTheory.IndexThreeSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IndexThreeSubgroup.lean) · 22 public theorems · 1 definitions · 1,452 lines

This module formalizes the coset structure of multiplicative subgroups `G : Subgroup Fˣ` of index `3` in a division ring or field `F` and proves the sumset theorems of Leep and Shapiro (1989):

1. **Coset structure for index three (`Subgroup`)**: Over any division ring `F` (not necessarily commutative), if `G : Subgroup Fˣ` has index `3`, then `-1 ∈ G` (`Subgroup.neg_one_mem_of_index_eq_three`), so `G` is closed under negation (`Subgroup.neg_mem_iff_of_index_eq_three`). When `G` is normal in `G₀` of index `3` (e.g., `G₀ = Fˣ` for a field `F`), any `a ∉ G` satisfies `a ^ 2 ∉ G`, `a ^ 3 ∈ G`, and partitions `G₀` into `G`, `aG`, and `a²G` (`Subgroup.coset_partition_of_index_eq_three`, `Subgroup.coset_disjoint_of_index_eq_three`).
2. **Leep–Shapiro Claim 1 (`Field.coset_subset_add_of_index_eq_three`)**: Over an arbitrary field `F` with `Nat.card F ≠ 4, 7`, if `G : Subgroup Fˣ` has index `3`, then every unit outside `G` is a sum of two elements of `G`.
3. **Leep–Shapiro Theorem 1 (`Field.exists_add_eq_of_index_eq_three`, `Field.unitsVal_add_self_eq_univ_of_index_eq_three`)**: Over an arbitrary field `F` with `Nat.card F ≠ 4, 7, 13, 16`, if `G : Subgroup Fˣ` has index `3`, then `G.unitsVal + G.unitsVal = Set.univ`.
4. **Leep–Shapiro Proposition 6.1 (`Field.exists_add_mul_eq_of_index_eq_three`, `Field.unitsVal_add_smul_eq_ne_zero_of_index_eq_three`)**: Over a finite field `F` with `Nat.card F ≠ 4, 7`, if `G : Subgroup Fˣ` has index `3` and `a ∈ Fˣ \ G` lies in `G + G`, then `G.unitsVal + a • G.unitsVal = {x : F | x ≠ 0}`.
5. **Non-vacuity and sharpness witnesses**: Concrete witnesses on `ZMod 19` (finite positive witness), `ℚ` (infinite positive witness for Theorem 1), `ZMod 7` (sharpness of `7`), `ZMod 13` (sharpness of `13`), `GaloisField 2 2` (sharpness of `4`), and `GaloisField 2 4` (sharpness of `16`).

**Main declarations**

- `Subgroup.unitsVal`, `Subgroup.unitsVal_def`, `Subgroup.mem_unitsVal_iff`, `Subgroup.coe_mem_unitsVal_iff`, `Subgroup.one_mem_unitsVal`, `Subgroup.zero_notMem_unitsVal`, `Subgroup.mul_mem_unitsVal`, `Subgroup.neg_mem_unitsVal_iff_of_index_eq_three`.
- `Subgroup.neg_one_mem_of_index_eq_three`, `Subgroup.neg_mem_iff_of_index_eq_three`, `Subgroup.coset_partition_of_index_eq_three`, `Subgroup.coset_disjoint_of_index_eq_three`.
- `Field.coset_subset_add_of_index_eq_three`, `Field.exists_add_eq_of_index_eq_three`, `Field.unitsVal_add_self_eq_univ_of_index_eq_three`.
- `Field.exists_add_mul_eq_of_index_eq_three`, `Field.unitsVal_add_smul_eq_ne_zero_of_index_eq_three`.
- `Field.zmod_nineteen_index_three_witness`, `Field.rat_index_three_witness`, `Field.zmod_seven_index_three_sharpness_witness`, `Field.zmod_thirteen_index_three_sharpness_witness`, `Field.galoisField_two_two_index_three_sharpness_witness`, `Field.galoisField_two_four_index_three_sharpness_witness`.

**Literature-linked results**

- *theorem, exact match* — Membership of -1 in any index-three multiplicative subgroup of a division ring and three-coset disjoint partition. (5 declarations; Leep & Shapiro 1989)
- *theorem, exact match* — Leep–Shapiro Claim 1: for any field F with |F| ≠ 4, 7 and index-three subgroup G ≤ F×, every non-identity coset element x ∈ F× \ G belongs to G + G. (1 declaration; Leep & Shapiro 1989)
- *theorem, exact match* — Leep–Shapiro Theorem 1: G + G = F for every field F with |F| ∉ {4, 7, 13, 16} and every index-three subgroup G ≤ F×, with sharpness witnesses at |F| ∈ {4, 7, 13, 16}. (6 declarations; Leep & Shapiro 1989)
- *theorem, exact match* — Leep–Shapiro Proposition 6.1: over any finite field F with |F| ≠ 4, 7, an index-three subgroup G ≤ F× and a ∈ (F× \ G) ∩ (G + G) satisfy G + aG = F \ {0}. (2 declarations; Leep & Shapiro 1989)

**Sources**: [Leep & Shapiro 1989](https://doi.org/10.1090/s0002-9939-1989-0963572-x), *Multiplicative Subgroups of Index Three in a Field*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A classical introduction to modern number theory*


