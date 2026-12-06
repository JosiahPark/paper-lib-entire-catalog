# Subset Product

Area `PaperLib.GroupTheory.SubsetProduct` of DeepMind's PaperLib: 3 modules, 103 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 65 | Pointwise Subset Products, Normalizer Intersections, and Coset-Index Preservation |
| `Eberhard` | 14 | Eberhard's Symmetric Product-Set Generation Lemma |
| `GeneratingPair` | 24 | Subset Generating Pairs, CLT Groups, and Subgroup Product Dichotomy |

### Pointwise Subset Products, Normalizer Intersections, and Coset-Index Preservation

`PaperLib.GroupTheory.SubsetProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubsetProduct/Basic.lean) · 65 public theorems · 7 definitions · 1,193 lines

This module develops reusable group-theoretic lemmas on pointwise products of subsets and subgroups (`open scoped Pointwise`):

1. **Subset modular law**: whenever a subset `S : Set G` is closed under left multiplication by `Subgroup.closure U` (equivalently, `S` is a union of right cosets of `Subgroup.closure U`), `U * (S ∩ T) = S ∩ (U * T)`, together with its right-handed dual, subgroup specializations, and the Dedekind modular join law `A ⊔ (B ⊓ C) = (A ⊔ B) ⊓ C` for commuting subgroups `A, B` with `A ≤ C`.
2. **Normalizer-rectified subgroup intersections**: although the pointwise product `(H : Set M) * K` of two subgroups need not be a subgroup, intersecting it with a third subgroup `G` that normalizes `H` (or `K`) yields a genuine subgroup `G.infMul H K hG ≤ G` (and its symmetric right-normalizer counterpart `G.infMulRight H K hG ≤ G`).
3. **Permuting-subgroup index preservation**: for subgroups `H ≤ G` and `N` permuting with both `G` and `H` such that `G ⊓ N ≤ H` (equivalently `G ⊓ N = H ⊓ N`), the canonical coset map `G ⧸ H.subgroupOf G → ↥(G ⊔ N) ⧸ (H ⊔ N).subgroupOf (G ⊔ N)` is a bijection, giving unconditional cardinal and relative-index equality `H.relIndex G = (H ⊔ N).relIndex (G ⊔ N)` and convenient normalizer and normality specializations.
4. **Coset bijections under surjective homomorphisms**: explicit coset bijections `G ⧸ K.comap f ≃ H ⧸ K` and `↥(L.comap f) ⧸ (K.comap f).subgroupOf (L.comap f) ≃ L ⧸ K.subgroupOf L` for surjective homomorphisms `f : G →* H`, generalizing index preservation to unconditional cardinal and relative-index equalities `(K.comap f).relIndex (L.comap f) = K.relIndex L`.
5. **Domain-authentic `[Nontrivial]` witnesses**: concrete positive and sharpness witnesses on `Equiv.Perm (Fin 3)` and `DihedralGroup 4`.

**Main declarations**

- **Subset modular law**: `Subgroup.closure_mul_subset_iff_forall`, `Subgroup.closure_mul_subset_iff_mul_eq`, `Subgroup.closure_mul_subset_iff_mem_and_inv_mem`, `Subgroup.closure_mul_subset_iff_exists_biUnion_mul_singleton`, `Subgroup.closure_mul_subset_tfae`, `Subgroup.mul_inter_eq_inter_mul_of_closure_mul_subset`, `Subgroup.mul_inter_eq_inter_mul_of_forall_mem_closure`, `Subgroup.mul_closure_subset_iff_forall`, `Subgroup.inter_mul_eq_inter_mul_of_mul_closure_subset`, `Subgroup.inter_mul_eq_inter_mul_of_forall_mem_closure`, `Subgroup.coe_mul_inter_eq_of_le`, `Subgroup.inter_mul_coe_eq_of_le`, `Subgroup.commute_coe_inf_of_le_of_commute`, `Subgroup.sup_inf_eq_inf_sup_of_commute`, `Subgroup.inf_sup_eq_sup_inf_of_commute`.
- **Normalizer-rectified product intersections**: `Subgroup.infMul`, `Subgroup.infMul_def`, `Subgroup.coe_infMul`, `Subgroup.mem_infMul_iff`, `Subgroup.mem_infMul_iff_exists`, `Subgroup.infMul_le_left`, `Subgroup.inf_le_infMul_left`, `Subgroup.inf_le_infMul_right`, `Subgroup.infMul_eq_inf_sup_of_commute`, `Subgroup.infMulRight`, `Subgroup.infMulRight_def`, `Subgroup.coe_infMulRight`, `Subgroup.mem_infMulRight_iff`, `Subgroup.mem_infMulRight_iff_exists`, `Subgroup.infMulRight_le_left`, `Subgroup.inf_le_infMulRight_left`, `Subgroup.inf_le_infMulRight_right`, `Subgroup.infMulRight_eq_inf_sup_of_commute`, `Subgroup.infMul_eq_infMulRight`.
- **Permuting-subgroup index preservation**: `Subgroup.quotientSupToQuotientSup`, `Subgroup.quotientSupToQuotientSup_def`, `Subgroup.quotientSupToQuotientSup_mk`, `Subgroup.quotientSupToQuotientSup_surjective_of_commute`, `Subgroup.quotientSupToQuotientSup_injective_of_commute`, `Subgroup.quotientSupToQuotientSup_bijective_of_commute`, `Subgroup.quotientSubgroupOfSupEquiv`, `Subgroup.quotientSubgroupOfSupEquiv_def`, `Subgroup.quotientSubgroupOfSupEquiv_apply`, `Subgroup.quotientSubgroupOfSupEquiv_mk`, `Subgroup.cardinal_mk_quotient_sup_eq_of_commute`, `Subgroup.relIndex_sup_eq_of_commute`, `Subgroup.relIndex_sup_eq_of_commute_of_inf_eq`, `Subgroup.relIndex_sup_eq_of_le_normalizer`, `Subgroup.relIndex_sup_eq_of_le_normalizer_right`, `Subgroup.relIndex_sup_eq_of_normal`.
- **Surjective-homomorphism coset bijections and relative indices**: `Subgroup.quotientComapToQuotient`, `Subgroup.quotientComapToQuotient_def`, `Subgroup.quotientComapToQuotient_mk`, `Subgroup.quotientComapToQuotient_injective`, `Subgroup.surjective_quotientComapToQuotient_iff`, `Subgroup.bijective_quotientComapToQuotient_iff`, `Subgroup.quotientComapEquivOfSurjective`, `Subgroup.quotientComapEquivOfSurjective_def`, `Subgroup.quotientComapEquivOfSurjective_apply`, `Subgroup.quotientComapEquivOfSurjective_mk`, `Subgroup.quotientComapEquivOfSurjective_symm_mk`, `Subgroup.cardinal_mk_quotient_comap_of_surjective`, `Subgroup.index_comap_eq_of_surjective`, `Subgroup.quotientComapSubgroupOfEquivOfSurjective`, `Subgroup.quotientComapSubgroupOfEquivOfSurjective_def`, `Subgroup.quotientComapSubgroupOfEquivOfSurjective_mk`, `Subgroup.relIndex_comap_comap_of_surjective`.
- **Domain-authentic witnesses**: `Subgroup.perm_fin_three_modular_law_witness`, `Subgroup.perm_fin_three_modular_law_sharpness_witness`, `Subgroup.dihedralGroup_four_infMul_nonSubgroup_product_witness`, `Subgroup.dihedralGroup_four_relIndex_sup_witness`, `Subgroup.dihedralGroup_four_relIndex_sup_sharpness_witness`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Eberhard's Symmetric Product-Set Generation Lemma

`PaperLib.GroupTheory.SubsetProduct.Eberhard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubsetProduct/Eberhard.lean) · 14 public theorems · 0 definitions · 516 lines

This module formalizes Eberhard's symmetric product-set generation lemma (Eberhard 2015, *Bull. Lond. Math. Soc.* 47(5), Lemma 2.1) and its pointwise-power calculus on arbitrary groups (`open scoped Pointwise`):

1. **Pointwise power calculus for identity-containing symmetric subsets**: monotonicity of `X ^ n` when `1 ∈ X` (`Subgroup.pow_mono_of_one_mem`), symmetry of `(X ^ n)⁻¹` when `X⁻¹ = X` (`Subgroup.inv_pow_eq_of_inv_eq_self`), exhaustion `(⋃ n : ℕ, X ^ n) = Subgroup.closure X` (`Subgroup.iUnion_pow_eq_closure`), and stabilization `(Subgroup.closure X : Set G) = X ^ k` from `X ^ (k + 1) ⊆ X ^ k` (`Subgroup.pow_stabilize_eq_closure`).
2. **Eberhard's symmetric product-set generation lemma**: in any finite group `G`, if `1 ∈ X`, `X⁻¹ = X`, and `Nat.card G < (r + 1) * Nat.card X`, then `(Subgroup.closure X : Set G) = X ^ (3 * r)` (`Subgroup.closure_eq_pow_three_mul_of_card_lt`), together with elementwise-inversion, `Set.ncard`, `Finset`, bounded-tuple (`List.ofFn` and `Finset.univ.sum`), and `ℝ`/`ℚ` floor-ratio specializations (`⌊2 / ε⌋₊`). Every multiplicative theorem is tagged with `@[to_additive]` so callers obtain both `(Subgroup.closure X : Set G) = X ^ (3 * r)` and `(AddSubgroup.closure X : Set A) = (3 * r) • X` automatically.
3. **Domain-authentic positive and sharpness witnesses**: concrete witnesses on `ZMod 8` with `X = {-1, 0, 1}` (demonstrating `(3 * 2 : ℕ) • X = Set.univ` at `r = 2` and sharpness at `r = 1` via `(4 : ZMod 8) ∉ (3 : ℕ) • X`) and a non-abelian witness on `DihedralGroup 4` (`D_8`) with `|X| = 5`, `r = 1`, `X ^ 3 = Set.univ`, and `¬ IsMulCommutative (DihedralGroup 4)`.

**Main declarations**

- **Pointwise power calculus**: `Subgroup.pow_mono_of_one_mem`, `AddSubgroup.nsmul_mono_of_zero_mem`, `Subgroup.inv_pow_eq_of_inv_eq_self`, `AddSubgroup.neg_nsmul_eq_of_neg_eq_self`, `Subgroup.iUnion_pow_eq_closure`, `AddSubgroup.iUnion_nsmul_eq_closure`, `Subgroup.pow_stabilize_eq_closure`, `AddSubgroup.nsmul_stabilize_eq_closure`.
- **Eberhard's lemma and specializations**: `Subgroup.closure_eq_pow_three_mul_of_card_lt`, `AddSubgroup.closure_eq_nsmul_three_mul_of_card_lt`, `Subgroup.closure_eq_pow_three_mul_of_forall_inv_mem`, `AddSubgroup.closure_eq_nsmul_three_mul_of_forall_neg_mem`, `Subgroup.closure_eq_pow_three_mul_of_ncard_lt`, `AddSubgroup.closure_eq_nsmul_three_mul_of_ncard_lt`, `Subgroup.exists_fin_prod_eq_of_mem_closure`, `AddSubgroup.exists_fin_sum_eq_of_mem_closure`, `AddSubgroup.exists_fin_univ_sum_eq_of_mem_closure`, `Subgroup.index_closure_le_and_closure_eq_pow_of_mul_card_lt`, `AddSubgroup.index_closure_le_and_closure_eq_nsmul_of_mul_card_lt`, `Subgroup.index_closure_le_and_closure_eq_pow_of_mul_card_lt_rat`, `AddSubgroup.index_closure_le_and_closure_eq_nsmul_of_mul_card_lt_rat`, `Finset.coe_closure_eq_pow_three_mul`, `Finset.coe_closure_eq_nsmul_three_mul`.
- **Domain-authentic witnesses**: `ZMod.zmod_eight_eberhard_witness`, `DihedralGroup.dihedralGroup_four_eberhard_witness`.

**Sources**: [Eberhard 2015](https://doi.org/10.1112/blms/bdv050), *Commuting probabilities of finite groups*; [Tointon 2020](https://doi.org/10.1017/9781108674119), *Introduction to approximate groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Subset Generating Pairs, CLT Groups, and Subgroup Product Dichotomy

`PaperLib.GroupTheory.SubsetProduct.GeneratingPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SubsetProduct/GeneratingPair.lean) · 24 public theorems · 7 definitions · 897 lines

Finite group-theoretic infrastructure on subset generating pairs, square-root bounds for cyclic and finite abelian groups, deterministic counting bounds for arbitrary finite groups, and the subgroup product pigeonhole dichotomy for CLT groups:

1. **Subset generating pairs (`Subgroup.IsGeneratingPair` / `AddSubgroup.IsGeneratingPair`)**: `(S₁ : Set G) * (S₂ : Set G) = Set.univ`, inversion symmetry, isomorphism transport, and coset transversal constructions.
2. **Direct products**: closure of `IsGeneratingPair` under `Finset.product`.
3. **Cyclic groups `ZMod n`**: generating pairs of sizes `⌈√n⌉` and `≤ n / ⌈√n⌉ + 1` (giving `(s, s)` when `n = s ^ 2`) and `≤ 2 √n` for `2 ≤ n`.
4. **Odd prime-power products `ZMod (p ^ k) × ZMod (p ^ l)`**: base-`p` digit-splitting generating pairs of size `p ^ ((k + l) / 2)`.
5. **Arbitrary finite abelian groups**: `≤ 2 √|G|` generating pairs via primary decomposition.
6. **Arbitrary finite groups**: deterministic counting giving size `⌈√(|G| log |G|)⌉` for `1 < |G|`.
7. **Subgroup product dichotomy and CLT groups**: `(G₁ : Set G) * (H : Set G) = Set.univ ∨ 1 < Fintype.card ↥(G₁ ⊓ H)` when `|G| / |H| ≤ |G₁|`, `Group.IsCLT`, `CommGroup.isCLT`, subgroup complements, and `alternatingGroup (Fin 4)`.

**Main declarations**

- `Subgroup.IsGeneratingPair`, `AddSubgroup.IsGeneratingPair`, `Subgroup.isGeneratingPair_def`, `AddSubgroup.isGeneratingPair_def`, `Subgroup.isGeneratingPair_iff_mul_eq_univ`, `AddSubgroup.isGeneratingPair_iff_add_eq_univ`, `Subgroup.IsGeneratingPair.symm_inv`, `AddSubgroup.IsGeneratingPair.symm_neg`, `Subgroup.IsGeneratingPair.map_mulEquiv`, `AddSubgroup.IsGeneratingPair.map_addEquiv`, `Subgroup.toFinset`, `AddSubgroup.toFinset`, `Subgroup.toFinset_def`, `AddSubgroup.toFinset_def`, `Subgroup.mem_toFinset`, `AddSubgroup.mem_toFinset`, `Subgroup.coe_toFinset`, `AddSubgroup.coe_toFinset`, `Subgroup.card_toFinset`, `AddSubgroup.card_toFinset`, `Subgroup.isGeneratingPair_cosetTransversal`, `AddSubgroup.isGeneratingPair_cosetTransversal`, `Subgroup.exists_cosetTransversal`, `AddSubgroup.exists_cosetTransversal`, `Subgroup.IsGeneratingPair.prod`, `AddSubgroup.IsGeneratingPair.prod`.
- `AddSubgroup.exists_isGeneratingPair_zmod`, `AddSubgroup.exists_isGeneratingPair_zmod_le_two_mul_sqrt`, `AddSubgroup.exists_isGeneratingPair_zmod_prime_pow_prod`, `AddSubgroup.exists_isGeneratingPair_finite_comm`, `Subgroup.exists_isGeneratingPair_finite_comm`.
- `Subgroup.exists_isGeneratingPair_finite`, `Subgroup.mul_eq_univ_or_card_inf_gt_one`, `Group.IsCLT`, `AddGroup.IsCLT`, `Group.isCLT_def`, `AddGroup.isCLT_def`, `CommGroup.isCLT`, `AddCommGroup.isCLT`, `Group.IsCLT.exists_subgroup_card_eq_div`, `Subgroup.IsComplement'.card_eq_div_and_inf_eq_bot`, `alternatingGroup.not_isCLT_fin_four`.

**Sources**: [Bray 1968](https://doi.org/10.2140/pjm.1968.27.229), *A note on CLT groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Tointon 2020](https://doi.org/10.1017/9781108674119), *Introduction to approximate groups*


