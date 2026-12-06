# Strictly Burnside

Area `PaperLib.GroupTheory.StrictlyBurnside` of DeepMind's PaperLib: 3 modules, 120 public theorems, 24 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cartesian` | 40 | Cartesian Subgroups of Free Products |
| `CentralizerPillar` | 12 | Ivanov–Ol'shanskii Centralizer Theorem for Strictly Burnside $n$-Products |
| `Defs` | 68 | Strictly Burnside Products of Groups |

### Cartesian Subgroups of Free Products

`PaperLib.GroupTheory.StrictlyBurnside.Cartesian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/StrictlyBurnside/Cartesian.lean) · 40 public theorems · 7 definitions · 787 lines

This module develops the theory of Cartesian subgroups of arbitrary indexed free products `Monoid.CoprodI G` and binary free products `A ∗ B`, together with their canonical quotient isomorphisms, commutator generation, normal-closure inclusions, unique coset normal forms, subsingleton-index collapse, and concrete nontrivial witnesses.

**Main declarations**

- ### Indexed free products (`Monoid.CoprodI`)
- `Monoid.CoprodI.toPi`, `Monoid.CoprodI.toPi_def`, `Monoid.CoprodI.toPi_of_apply_same`, `Monoid.CoprodI.toPi_of_apply_of_ne`, `Monoid.CoprodI.toPi_of_apply_of_ne'`, `Monoid.CoprodI.toPi_comp_of`, `Monoid.CoprodI.toPi_surjective`: canonical homomorphism `CoprodI G →* ∀ i, G i` defined without requiring `[DecidableEq I]` in its signature, with coordinate evaluation and finite-index surjectivity.
- `Monoid.CoprodI.cartesianSubgroup`, `Monoid.CoprodI.cartesianSubgroup_def`, `Monoid.CoprodI.mem_cartesianSubgroup_iff`, `Monoid.CoprodI.instNormalCartesianSubgroup`, `Monoid.CoprodI.commutator_of_mem_cartesianSubgroup`, `Monoid.CoprodI.commutator_of_ne_one`, `Monoid.CoprodI.instNontrivialCartesianSubgroup`, `Monoid.CoprodI.quotientCartesianMulEquivPi`, `Monoid.CoprodI.quotientCartesianMulEquivPi_def`, `Monoid.CoprodI.quotientCartesianMulEquivPi_mk`, `Monoid.CoprodI.quotientCartesianMulEquivPi_comp_mk'`: the Cartesian subgroup `(toPi G).ker`, membership and normality, mixed commutators of distinct factors, nontriviality, and the finite-index quotient isomorphism `(CoprodI G ⧸ cartesianSubgroup G) ≃* ∀ i, G i`.
- `Monoid.CoprodI.ofEquivOfSubsingleton`, `Monoid.CoprodI.ofEquivOfSubsingleton_def`, `Monoid.CoprodI.ofEquivOfSubsingleton_apply`, `Monoid.CoprodI.ofEquivOfSubsingleton_symm_of`, `Monoid.CoprodI.toPi_injective_of_subsingleton`, `Monoid.CoprodI.cartesianSubgroup_eq_bot_of_subsingleton`, `Monoid.CoprodI.cartesianSubgroup_unit_zmod_eq_bot`: canonical isomorphism `G i₀ ≃* CoprodI G`, triviality of the Cartesian subgroup over `Subsingleton` index types, and concrete `Unit`-indexed witness.
- ### Binary free products (`Monoid.Coprod`)
- `Monoid.Coprod.instMonoidCond`, `Monoid.Coprod.instGroupCond`, `Monoid.Coprod.equivCoprodIBool`, `Monoid.Coprod.equivCoprodIBool_def`, `Monoid.Coprod.equivCoprodIBool_inl`, `Monoid.Coprod.equivCoprodIBool_inr`, `Monoid.Coprod.equivCoprodIBool_symm_of_true`, `Monoid.Coprod.equivCoprodIBool_symm_of_false`: canonical isomorphism `A ∗ B ≃* CoprodI (fun b : Bool ↦ cond b A B)`.
- `Monoid.Coprod.cartesianSubgroup`, `Monoid.Coprod.cartesianSubgroup_def`, `Monoid.Coprod.mem_cartesianSubgroup_iff`, `Monoid.Coprod.instNormalCartesianSubgroup`, `Monoid.Coprod.comap_equivCoprodIBool_cartesianSubgroup`, `Monoid.Coprod.quotientCartesianMulEquivProd`, `Monoid.Coprod.quotientCartesianMulEquivProd_def`, `Monoid.Coprod.quotientCartesianMulEquivProd_mk`, `Monoid.Coprod.quotientCartesianMulEquivProd_symm_apply`, `Monoid.Coprod.quotientCartesianMulEquivProd_comp_mk'`: the Cartesian subgroup `(toProd : A ∗ B →* A × B).ker`, compatibility with `equivCoprodIBool`, and `((A ∗ B) ⧸ cartesianSubgroup A B) ≃* A × B`.
- `Monoid.Coprod.commutator_inl_inr_mem_cartesianSubgroup`, `Monoid.Coprod.cartesianSubgroup_eq_closure_commutators`, `Monoid.Coprod.cartesianSubgroup_eq_commutator_ranges`, `Monoid.Coprod.cartesianSubgroup_le_normalClosure_inr`, `Monoid.Coprod.cartesianSubgroup_le_normalClosure_inl`: generation of `cartesianSubgroup A B` by commutators `⁅inl a, inr b⁆` and containment in the normal closures of the factor embeddings.
- `Monoid.Coprod.existsUnique_inl_mul_inr_mul_cartesian`: unique normal form `x = inl a * inr b * c` with `(a, b, c) : A × B × cartesianSubgroup A B`.
- `Monoid.Coprod.commutator_inl_inr_ne_one`, `Monoid.Coprod.instNontrivialCartesianSubgroup`, `Monoid.Coprod.commutator_ofAdd_one_mem_cartesianSubgroup_zmod`, `Monoid.Coprod.commutator_ofAdd_one_ne_one_zmod`: general commutator non-triviality and concrete witnesses on `Multiplicative (ZMod 3) ∗ Multiplicative (ZMod 5)`.

**Literature-linked results**

- *theorem, exact match* — Canonical quotient isomorphism `(∗_i G_i) ⧸ Cartesian ≃* Πʳ_i G_i`, generation of the Cartesian subgroup by cross-factor commutators `[g_i, g_j]` (`i ≠ j`), unique coset normal forms, and subsingleton triviality. (40 declarations; Lyndon & Schupp 2001; Magnus, Karrass & Solitar 1966; Gruenberg 1957)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Gruenberg 1957](https://doi.org/10.1112/plms/s3-7.1.29), *Residual Properties of Infinite Soluble Groups*


### Ivanov–Ol'shanskii Centralizer Theorem for Strictly Burnside $n$-Products

`PaperLib.GroupTheory.StrictlyBurnside.CentralizerPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/StrictlyBurnside/CentralizerPillar.lean) · 12 public theorems · 2 definitions · 505 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module records the canonical Ivanov–Ol'shanskii centralizer `megatheorem` for indexed strictly Burnside $n$-products `Monoid.CoprodI.StrictlyBurnsideProduct G n`, derives its unconditional `@[megatheorem_corollary]` consequences for commutative, cyclic, and binary factors, and proves (under standard Lean axioms) subsingleton base cases and hypothesis-sharpness counterexamples:

1. **Base cases and hypothesis-sharpness counterexamples** (unmarked, zero `.megatheoremAx` dependencies):
- `Monoid.CoprodI.StrictlyBurnsideProduct.centralizer_of_subsingleton`: for any `Subsingleton` index type `I`, the centralizer of `of (i := μ) X` lies in `(of (i := μ)).range`.
- `Monoid.CoprodI.StrictlyBurnsideProduct.centralizer_unit_zmod_three`: concrete `[Nontrivial]` witness over `Unit` with factor `Multiplicative (ZMod 3)` and exponent `10 ^ 10 + 1`.
- `Monoid.CoprodI.StrictlyBurnsideProduct.exists_centralizer_not_le_range_of_one`: sharpness counterexample dropping `10 ^ 10 < n` (at `n = 1` over `Bool` with `Multiplicative (ZMod 3)`).
- `Monoid.CoprodI.StrictlyBurnsideProduct.exists_centralizer_not_le_range_of_even`: sharpness counterexample dropping `Odd n` and `PaperLib.Group.HasNoInvolutions` (at `n = 10 ^ 10 + 2` over `Bool` with `Multiplicative (ZMod 2)`).
2. **Canonical proved `megatheorem`**:
- `Monoid.CoprodI.ivanovOlshanskii_centralizer_strictlyBurnsideProduct`: for every odd $n > 10^{10}$ and every family $(G_\mu)_{\mu \in I}$ of involution-free groups, the centralizer of any nontrivial factor element `of (i := μ) X` ($X \neq 1$) lies in `(of (i := μ)).range`.
3. **Unconditional `@[megatheorem_corollary]` consequences**:
- Exact equality with `(of (i := μ)).range` for commutative factors and with `Subgroup.zpowers (of (i := μ) g₀)` for cyclic factors.
- Binary centralizer containment and commutative/cyclic equalities in `Monoid.Coprod.StrictlyBurnsideProduct A B n` for both `inl` and `inr`.

**Megatheorems (literature results taken as axioms)**

- `ivanovOlshanskii_centralizer_strictlyBurnsideProduct` — Ivanov–Ol'shanskii Centralizer Theorem for Strictly Burnside $n$-Products [Olshanskii 1991; Ivanov 1994]

**Main declarations**

- `Monoid.CoprodI.StrictlyBurnsideProduct.centralizer_of_subsingleton`, `Monoid.CoprodI.StrictlyBurnsideProduct.centralizer_unit_zmod_three`, `Monoid.CoprodI.StrictlyBurnsideProduct.exists_centralizer_not_le_range_of_one`, `Monoid.CoprodI.StrictlyBurnsideProduct.exists_centralizer_not_le_range_of_even`: under standard Lean axioms base cases and hypothesis-sharpness counterexamples.
- `Monoid.CoprodI.ivanovOlshanskii_centralizer_strictlyBurnsideProduct`: canonical Ivanov–Ol'shanskii centralizer `megatheorem`.
- `Monoid.CoprodI.StrictlyBurnsideProduct.centralizer_of_eq_range_of_isMulCommutative`, `Monoid.CoprodI.StrictlyBurnsideProduct.centralizer_of_eq_zpowers`: indexed commutative and cyclic `@[megatheorem_corollary]` consequences.
- `Monoid.Coprod.StrictlyBurnsideProduct.centralizer_inl_le`, `Monoid.Coprod.StrictlyBurnsideProduct.centralizer_inr_le`, `Monoid.Coprod.StrictlyBurnsideProduct.centralizer_inl_eq_range_of_isMulCommutative`, `Monoid.Coprod.StrictlyBurnsideProduct.centralizer_inr_eq_range_of_isMulCommutative`, `Monoid.Coprod.StrictlyBurnsideProduct.centralizer_inl_eq_zpowers`, `Monoid.Coprod.StrictlyBurnsideProduct.centralizer_inr_eq_zpowers`: binary `@[megatheorem_corollary]` consequences.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem stating the Ivanov–Ol'shanskii centralizer theorem for strictly Burnside `n`-products (`n > 10^10` odd, involution-free factors `G_μ`): the centralizer of any nontrivial factor image `of (i := μ) X` lies inside `(of (i := μ)).range`. (1 declaration; Olshanskii 1991; Ivanov 1994)
- *theorem, close match* — Unconditional corollaries of the Ivanov–Ol'shanskii centralizer theorem for commutative, cyclic, and binary factor groups, together with subsingleton base cases and sharpness counterexamples at `n = 1`, even `n`, and involutory factors. (12 declarations; Olshanskii 1991; Ivanov 1994)

**Sources**: [Adian 1979](https://doi.org/10.1007/978-3-642-66932-3), *The Burnside Problem and Identities in Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Olshanskii 1991](https://doi.org/10.1007/978-94-011-3618-1), *Geometry of Defining Relations in Groups*; [Ivanov 1994](https://doi.org/10.1142/s0218196794000026), *The Free Burnside Groups of Sufficiently Large Exponents*


### Strictly Burnside Products of Groups

`PaperLib.GroupTheory.StrictlyBurnside.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/StrictlyBurnside/Defs.lean) · 68 public theorems · 15 definitions · 877 lines

This module defines the strictly Burnside $n$-product of an arbitrary indexed family of groups `G : I → Type*` and of two groups `A` and `B`. Given a free product `CoprodI G` (respectively `A ∗ B`), the strictly Burnside $n$-relation subgroup is generated by all $n$-th powers `x ^ n` lying in the Cartesian subgroup, and the strictly Burnside $n$-product is the corresponding quotient group.

**Main declarations**

- ### Indexed strictly Burnside $n$-product (`Monoid.CoprodI`)
- `Monoid.CoprodI.strictlyBurnsideRelSubgroup`, `Monoid.CoprodI.strictlyBurnsideRelSubgroup_def`, `Monoid.CoprodI.instNormalStrictlyBurnsideRelSubgroup`, `Monoid.CoprodI.strictlyBurnsideRelSubgroup_le_cartesianSubgroup`, `Monoid.CoprodI.strictlyBurnsideRelSubgroup_le_pow_closure`, `Monoid.CoprodI.pow_mem_strictlyBurnsideRelSubgroup_iff`: normal subgroup generated by $n$-th powers in `cartesianSubgroup G`, its inclusions, and membership of $n$-th powers.
- `Monoid.CoprodI.StrictlyBurnsideProduct`, `Monoid.CoprodI.StrictlyBurnsideProduct.instGroup`, `Monoid.CoprodI.StrictlyBurnsideProduct.mk`, `Monoid.CoprodI.StrictlyBurnsideProduct.mk_def`, `Monoid.CoprodI.StrictlyBurnsideProduct.mk_surjective`, `Monoid.CoprodI.StrictlyBurnsideProduct.ker_mk`, `Monoid.CoprodI.StrictlyBurnsideProduct.mk_eq_one_iff`, `Monoid.CoprodI.StrictlyBurnsideProduct.of`, `Monoid.CoprodI.StrictlyBurnsideProduct.of_def`, `Monoid.CoprodI.StrictlyBurnsideProduct.mk_of`, `Monoid.CoprodI.StrictlyBurnsideProduct.iSup_range_of`: indexed strictly Burnside $n$-product, canonical quotient map, factor embeddings, and factor generation.
- `Monoid.CoprodI.StrictlyBurnsideProduct.toPi`, `Monoid.CoprodI.StrictlyBurnsideProduct.toPi_def`, `Monoid.CoprodI.StrictlyBurnsideProduct.toPi_mk`, `Monoid.CoprodI.StrictlyBurnsideProduct.toPi_comp_mk`, `Monoid.CoprodI.StrictlyBurnsideProduct.toPi_of_apply_same`, `Monoid.CoprodI.StrictlyBurnsideProduct.toPi_of_apply_of_ne`, `Monoid.CoprodI.StrictlyBurnsideProduct.toPi_of_apply_of_ne'`, `Monoid.CoprodI.StrictlyBurnsideProduct.toPi_surjective`: canonical projection to `∀ i, G i`.
- `Monoid.CoprodI.StrictlyBurnsideProduct.of_injective`, `Monoid.CoprodI.StrictlyBurnsideProduct.of_inj`, `Monoid.CoprodI.StrictlyBurnsideProduct.of_eq_one_iff`, `Monoid.CoprodI.StrictlyBurnsideProduct.orderOf_of`, `Monoid.CoprodI.StrictlyBurnsideProduct.pow_eq_one_of_toPi_pow_eq_one`, `Monoid.CoprodI.StrictlyBurnsideProduct.pow_eq_one_iff_toPi_pow_eq_one`: injectivity and order preservation on factors, and characterization of $n$-torsion elements via `toPi`.
- `Monoid.CoprodI.StrictlyBurnsideProduct.ofEquivOfSubsingleton`, `Monoid.CoprodI.StrictlyBurnsideProduct.ofEquivOfSubsingleton_def`, `Monoid.CoprodI.StrictlyBurnsideProduct.ofEquivOfSubsingleton_apply`, `Monoid.CoprodI.StrictlyBurnsideProduct.ofEquivOfSubsingleton_symm_of`, `Monoid.CoprodI.strictlyBurnsideRelSubgroup_one`, `Monoid.CoprodI.StrictlyBurnsideProduct.equivPiOfOne`, `Monoid.CoprodI.StrictlyBurnsideProduct.equivPiOfOne_def`, `Monoid.CoprodI.StrictlyBurnsideProduct.equivPiOfOne_mk`, `Monoid.CoprodI.StrictlyBurnsideProduct.equivPiOfOne_of_apply_same`, `Monoid.CoprodI.StrictlyBurnsideProduct.equivPiOfOne_of_apply_of_ne`: collapse over subsingleton index types and identification with `∀ i, G i` at `n = 1`.
- `Monoid.CoprodI.StrictlyBurnsideProduct.dihedralHomOfEven`, `Monoid.CoprodI.StrictlyBurnsideProduct.dihedralHomOfEven_of_true`, `Monoid.CoprodI.StrictlyBurnsideProduct.dihedralHomOfEven_of_false`, `Monoid.CoprodI.StrictlyBurnsideProduct.dihedralHomOfEven_of_apply`, `Monoid.CoprodI.StrictlyBurnsideProduct.of_true_mul_of_false_sq_ne_one_four`, `Monoid.CoprodI.StrictlyBurnsideProduct.instNontrivial`: dihedral homomorphisms for even `0 < n` and concrete nontrivial witnesses.
- ### Binary strictly Burnside $n$-product (`Monoid.Coprod`)
- `Monoid.Coprod.strictlyBurnsideRelSubgroup`, `Monoid.Coprod.strictlyBurnsideRelSubgroup_def`, `Monoid.Coprod.instNormalStrictlyBurnsideRelSubgroup`, `Monoid.Coprod.strictlyBurnsideRelSubgroup_le_cartesianSubgroup`, `Monoid.Coprod.strictlyBurnsideRelSubgroup_le_pow_closure`, `Monoid.Coprod.pow_mem_strictlyBurnsideRelSubgroup_iff`, `Monoid.Coprod.comap_equivCoprodIBool_strictlyBurnsideRelSubgroup`: binary strictly Burnside $n$-relation subgroup and pullback compatibility with `equivCoprodIBool`.
- `Monoid.Coprod.StrictlyBurnsideProduct`, `Monoid.Coprod.StrictlyBurnsideProduct.instGroup`, `Monoid.Coprod.StrictlyBurnsideProduct.mk`, `Monoid.Coprod.StrictlyBurnsideProduct.mk_def`, `Monoid.Coprod.StrictlyBurnsideProduct.mk_surjective`, `Monoid.Coprod.StrictlyBurnsideProduct.ker_mk`, `Monoid.Coprod.StrictlyBurnsideProduct.mk_eq_one_iff`, `Monoid.Coprod.StrictlyBurnsideProduct.inl`, `Monoid.Coprod.StrictlyBurnsideProduct.inr`, `Monoid.Coprod.StrictlyBurnsideProduct.inl_def`, `Monoid.Coprod.StrictlyBurnsideProduct.inr_def`, `Monoid.Coprod.StrictlyBurnsideProduct.mk_inl`, `Monoid.Coprod.StrictlyBurnsideProduct.mk_inr`, `Monoid.Coprod.StrictlyBurnsideProduct.toProd`, `Monoid.Coprod.StrictlyBurnsideProduct.toProd_def`, `Monoid.Coprod.StrictlyBurnsideProduct.toProd_mk`, `Monoid.Coprod.StrictlyBurnsideProduct.toProd_comp_mk`, `Monoid.Coprod.StrictlyBurnsideProduct.toProd_surjective`, `Monoid.Coprod.StrictlyBurnsideProduct.toProd_inl`, `Monoid.Coprod.StrictlyBurnsideProduct.toProd_inr`, `Monoid.Coprod.StrictlyBurnsideProduct.inl_injective`, `Monoid.Coprod.StrictlyBurnsideProduct.inr_injective`, `Monoid.Coprod.StrictlyBurnsideProduct.orderOf_inl`, `Monoid.Coprod.StrictlyBurnsideProduct.orderOf_inr`, `Monoid.Coprod.StrictlyBurnsideProduct.closure_range_inl_union_inr`, `Monoid.Coprod.StrictlyBurnsideProduct.pow_eq_one_iff_toProd_pow_eq_one`, `Monoid.Coprod.StrictlyBurnsideProduct.equivCoprodIBool`, `Monoid.Coprod.StrictlyBurnsideProduct.equivCoprodIBool_def`, `Monoid.Coprod.StrictlyBurnsideProduct.equivCoprodIBool_mk`, `Monoid.Coprod.StrictlyBurnsideProduct.equivCoprodIBool_inl`, `Monoid.Coprod.StrictlyBurnsideProduct.equivCoprodIBool_inr`, `Monoid.Coprod.StrictlyBurnsideProduct.equivCoprodIBool_symm_of_true`, `Monoid.Coprod.StrictlyBurnsideProduct.equivCoprodIBool_symm_of_false`, `Monoid.Coprod.StrictlyBurnsideProduct.inl_mul_inr_sq_ne_one_four`, `Monoid.Coprod.StrictlyBurnsideProduct.instNontrivialLeft`: binary strictly Burnside $n$-product, factor embeddings, projection to `A × B`, isomorphism with the `Bool`-indexed product, and nontriviality witness.

**Literature-linked results**

- *theorem, close match* — Universal property, factor embeddings with trivial pairwise intersections, `n`-torsion modulo factor images, collapse to the restricted direct product at `n = 1`, and dihedral realization of `ℤ/2ℤ ∗^n_B ℤ/2ℤ`. (68 declarations; Olshanskii 1991; Ivanov 1994; Lyndon & Schupp 2001)

**Sources**: [Adian 1979](https://doi.org/10.1007/978-3-642-66932-3), *The Burnside Problem and Identities in Groups*; [Vaughan-Lee 1993](https://doi.org/10.1093/oso/9780198537861.001.0001), *The Restricted Burnside Problem*; [Olshanskii 1991](https://doi.org/10.1007/978-94-011-3618-1), *Geometry of Defining Relations in Groups*; [Ivanov 1994](https://doi.org/10.1142/s0218196794000026), *The Free Burnside Groups of Sufficiently Large Exponents*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


