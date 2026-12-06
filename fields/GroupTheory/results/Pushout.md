# Pushout

Area `PaperLib.GroupTheory.Pushout` of DeepMind's PaperLib: 9 modules, 452 public theorems, 93 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmalgamExclusion` | 13 | Abramenko's Amalgam Exclusion Lemma for Pushout Squares of Groups |
| `Amalgamated` | 49 | Amalgamated Free Products, Relator Presentations, and Dehn Twists |
| `Basic` | 57 | Commuting Squares and Universal Pushout Squares of Groups |
| `Category` | 29 | Categorical Pushout Squares in Groups and Abelianization |
| `CoprodWord` | 60 | Reduced Words, Factor Lengths, and Alternating Normal Forms in Free Products |
| `FactorNormalForm` | 50 | Serre Normal Forms, Iterated Three-Factor Pushouts, and Factor-Swapping Involutions |
| `Quotient` | 62 | Trivial-Factor, Trivial-Base, and Cobase-Change Pushout Specializations |
| `RootSplitting` | 67 | Free Decomposability, Amalgamated and Abelian Splittings, and Root Splittings |
| `RootTower` | 65 | Generalized Root Splittings, Root Towers, and Setwise Coprimality |

### Abramenko's Amalgam Exclusion Lemma for Pushout Squares of Groups

`PaperLib.GroupTheory.Pushout.AmalgamExclusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Pushout/AmalgamExclusion.lean) · 13 public theorems · 2 definitions · 830 lines

This module formalizes Abramenko's amalgam exclusion lemma (without the redundant hypothesis $a b a^{-1} \in H$) for amalgamated free products realized by `Bool`-indexed `Monoid.PushoutI`, transfers it to arbitrary universal pushout squares of groups `Group.IsPushoutSquare` and subgroup pushouts, and provides positive and hypothesis-sharpness witnesses on the Klein bottle squaring amalgam $\mathbb{Z} *_{2\mathbb{Z}} \mathbb{Z}$.

**Main declarations**

- `Monoid.PushoutI.conj_notMem_sup_inf_of_ne`, `Monoid.PushoutI.conj_notMem_sup_inf`: amalgam exclusion lemma on `Monoid.PushoutI` for `Bool`-indexed injective group spans
- `Group.IsPushoutSquare.conj_notMem_sup_inf`, `Group.IsPushoutSquare.conj_notMem_sup_inf_of_notMem_mul`: transfer to arbitrary universal pushout squares of groups `Group.IsPushoutSquare`
- `Group.IsPushoutSquare.subgroup_conj_notMem_sup_inf`, `Group.IsPushoutSquare.subgroup_conj_notMem_sup_inf_of_notMem_mul`, `Group.IsPushoutSquare.subgroup_conj_notMem_sup_inf_inclusion`: specializations to subgroup pushout squares inside an ambient group $G$
- `Monoid.PushoutI.kleinBottleSpan`, `Monoid.PushoutI.kleinBottle_conj_notMem_sup_inf`, `Monoid.PushoutI.kleinBottle_conj_notMem_sup_inf_bot`, `Monoid.PushoutI.kleinBottle_conj_mem_sup_inf_of_mem_range`, `Monoid.PushoutI.kleinBottle_conj_mem_sup_inf_of_mem_mul`: positive witnesses and hypothesis-sharpness counterexamples on the Klein bottle amalgam

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Pushout.AmalgamExclusion` covering abramenko's amalgam exclusion lemma for amalgamated free products and universal pushout squares of groups, with Klein-bottle amalgam witnesses. (13 declarations; Serre 1980; Lyndon & Schupp 2001)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*


### Amalgamated Free Products, Relator Presentations, and Dehn Twists

`PaperLib.GroupTheory.Pushout.Amalgamated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Pushout/Amalgamated.lean) · 49 public theorems · 7 definitions · 1,013 lines

This module develops indexed amalgamated pushouts `Monoid.PushoutI`, binary amalgamation relator subgroups inside free products `Monoid.Coprod`, free-product quotient presentations and Schreier injectivity/intersection theorems for universal pushout squares of groups `Group.IsPushoutSquare`, general Dehn twist automorphisms (with uniqueness) along centralizer elements bridging `TauCeti`'s `Monoid.PushoutI.dehnTwist`, and the non-abelian squaring amalgam $C *_C C$ over arbitrary infinite cyclic groups (specializing to the Klein bottle group $\mathbb{Z} *_{2\mathbb{Z}} \mathbb{Z}$).

**Main declarations**

- `Monoid.PushoutI.sup_iSup_range_of_base_eq_top`, `Monoid.PushoutI.iSup_range_of_eq_top`, `Monoid.PushoutI.sup_range_of_eq_top`: subgroup-join generation of indexed amalgamated pushouts of groups
- `Monoid.PushoutI.map`, `Monoid.PushoutI.map_id`, `Monoid.PushoutI.map_comp`, `Monoid.PushoutI.congr`, `Monoid.PushoutI.congr_symm`, `Monoid.PushoutI.congr_refl`: functorial span homomorphisms and isomorphism congruence on `Monoid.PushoutI` at `Monoid` generality
- `Group.isPushoutSquare_pushoutI`, `Group.amalgamationRel`, `Group.amalgamationRel_le_ker_iff`, `Group.isPushoutSquare_quotient_amalgamationRel`: realization of `Group.IsPushoutSquare` via `Bool`-indexed `Monoid.PushoutI` and via normal-closure quotients of `Monoid.Coprod`
- `Group.IsPushoutSquare.surjective_coprodLift`, `Group.IsPushoutSquare.ker_coprodLift_eq_amalgamationRel`, `Group.IsPushoutSquare.coprodQuotientMulEquiv`: free-product presentation and canonical quotient isomorphism for arbitrary universal pushout squares of groups
- `Group.IsPushoutSquare.injective_left`, `Group.IsPushoutSquare.injective_right`, `Group.IsPushoutSquare.inf_range_eq_range_comp`: Schreier injectivity and subgroup-intersection theorem for injective group spans
- `Group.IsPushoutSquare.dehnTwist`, `Group.IsPushoutSquare.eq_dehnTwist_of_apply`, `Group.IsPushoutSquare.existsUnique_dehnTwist`, `Group.IsPushoutSquare.dehnTwistHom`, `Group.IsPushoutSquare.mulEquiv_pushoutI_dehnTwist`: Dehn twist automorphisms on universal pushout squares along centralizers, uniqueness characterization, and equivariance with `Monoid.PushoutI.dehnTwist`
- `Monoid.PushoutI.not_commute_of_powTwo_of_zpowers_eq_top`, `Monoid.PushoutI.exists_not_commute_powTwo_of_zpowers_eq_top`, `Monoid.PushoutI.nontrivial_powTwo_of_zpowers_eq_top`, `Monoid.PushoutI.not_commute_powTwo`, `Monoid.PushoutI.nontrivial_powTwo`, `Group.exists_nontrivial_isPushoutSquare_noncomm`, `MonoidHom.isCommutingSquare_powTwo_id`, `Group.not_isPushoutSquare_powTwo_id_of_zpowers_eq_top`, `Group.not_isPushoutSquare_powTwo_id`, `Group.exists_nontrivial_not_isPushoutSquare`: non-abelian squaring amalgams over infinite cyclic groups and non-pushout witnesses

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Pushout.Amalgamated` covering indexed amalgamated free products, binary amalgamation relator subgroups inside free products, Schreier injectivity and intersection theorems, functoriality, and Dehn twist automorphisms. (50 declarations; Serre 1980; Lyndon & Schupp 2001; Magnus, Karrass & Solitar 1966)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*


### Commuting Squares and Universal Pushout Squares of Groups

`PaperLib.GroupTheory.Pushout.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Pushout/Basic.lean) · 57 public theorems · 5 definitions · 798 lines

This module develops commuting squares of multiplicative homomorphisms at `MulOneClass` generality and universal pushout squares of groups directly on `MonoidHom` and `Group`: functoriality under postcomposition and precomposition, equalizer-subgroup and subgroup-join uniqueness criteria, universal cocone descent `Group.IsPushoutSquare.desc`, invariance under group isomorphisms, canonical pushout apex isomorphisms `Group.IsPushoutSquare.mulEquiv`, subgroup-join generation of pushout apices, and unique extension of commuting cocones into arbitrary monoids via unit groups `Group.IsPushoutSquare.descMonoid`.

**Main declarations**

- `MonoidHom.IsCommutingSquare`, `MonoidHom.isCommutingSquare_iff`, `MonoidHom.isCommutingSquare_iff_forall`, `MonoidHom.IsCommutingSquare.symm`, `MonoidHom.IsCommutingSquare.comp`, `MonoidHom.IsCommutingSquare.precomp`: commuting squares of `MonoidHom`s and functoriality operations
- `MonoidHom.range_le_eqLocus_iff`, `MonoidHom.sup_range_le_eqLocus`, `MonoidHom.eqLocus_eq_top_of_sup_range_eq_top`, `MonoidHom.ext_of_sup_range_eq_top`, `MonoidHom.eq_of_comp_eq_of_sup_range_eq_top`: equalizer-subgroup and join-generation uniqueness criteria for monoid homomorphisms out of a group
- `Group.IsPushoutSquare`, `Group.IsPushoutSquare.desc`, `Group.IsPushoutSquare.of_mulEquiv`, `Group.IsPushoutSquare.congr_iff`, `Group.IsPushoutSquare.mulEquiv`: universal pushout squares of groups, universal cocone descent, isomorphism invariance, and canonical apex isomorphisms
- `Group.IsPushoutSquare.sup_range_eq_top`, `Group.IsPushoutSquare.hom_ext`, `Group.IsPushoutSquare.existsUnique_monoidHom`, `Group.IsPushoutSquare.descMonoid`, `Group.IsPushoutSquare.eq_descMonoid_of_comp_eq`: subgroup-join generation and universal cocone descent into arbitrary monoids

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Pushout.Basic` covering commuting squares of monoid homomorphisms and universal pushout squares of groups, equalizer-subgroup uniqueness, cocone descent, and subgroup-join generation. (57 declarations; Lyndon & Schupp 2001; Serre 1980; Mac Lane 1971)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category Theory in Context*


### Categorical Pushout Squares in Groups and Abelianization

`PaperLib.GroupTheory.Pushout.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Pushout/Category.lean) · 29 public theorems · 1 definitions · 607 lines

This module connects universal pushout squares of groups (`Group.IsPushoutSquare`) with categorical commuting and pushout squares in `GrpCat.{u}` and `CommGrpCat.{u}`. It proves the exact equivalence between `CategoryTheory.CommSq` / `CategoryTheory.IsPushout` in `GrpCat.{u}` and `MonoidHom.IsCommutingSquare` / `Group.IsPushoutSquare.{u}`, realizes categorical binary pushouts in `GrpCat.{u}` both via `Monoid.PushoutI` and via free-product amalgamation-relator quotients `Group.amalgamationRel` to establish `CategoryTheory.Limits.HasPushouts GrpCat.{u}`, and proves preservation of commuting and universal pushout squares under `Abelianization` and the left adjoint functor `GrpCat.abelianize`.

**Main declarations**

- `GrpCat.commSq_ofHom_iff`, `GrpCat.commSq_iff_isCommutingSquare`, `GrpCat.isPushout_ofHom_iff`, `GrpCat.isPushout_iff_isPushoutSquare`, `Group.IsPushoutSquare.isPushout_grpCat`: equivalence between categorical commuting/pushout squares in `GrpCat.{u}` and `MonoidHom.IsCommutingSquare` / `Group.IsPushoutSquare.{u}`
- `Monoid.PushoutI.isPushout_grpCat`, `Group.isPushout_quotient_amalgamationRel_grpCat`, `GrpCat.isPushout_pushoutI`, `GrpCat.isPushout_quotient_amalgamationRel`, `GrpCat.instHasPushout`, `GrpCat.instHasPushouts`: realization of binary pushouts in `GrpCat.{u}` via `Monoid.PushoutI` and via free-product quotients by `Group.amalgamationRel`, and existence of all pushouts in `GrpCat.{u}`
- `MonoidHom.IsCommutingSquare.abelianization`, `Group.IsPushoutSquare.descAbelianization`, `Group.IsPushoutSquare.existsUnique_abelianization`, `Group.IsPushoutSquare.sup_range_abelianization_eq_top`, `Group.IsPushoutSquare.hom_ext_abelianization`: preservation of commuting squares, universal commutative-group cocone descent, and subgroup-join generation under `Abelianization`
- `CommGrpCat.commSq_ofHom_iff`, `Group.IsPushoutSquare.isPushout_commGrpCat`, `GrpCat.isPushout_abelianize`: categorical pushout squares in `CommGrpCat.{u}` induced by group pushout squares and preservation under `GrpCat.abelianize`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Pushout.Category` covering equivalence between universal pushout squares of groups and categorical pushouts in GrpCat, existence of binary pushouts, and preservation under abelianization. (31 declarations; Mac Lane 1971; Riehl 2017; Lyndon & Schupp 2001)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category Theory in Context*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Reduced Words, Factor Lengths, and Alternating Normal Forms in Free Products

`PaperLib.GroupTheory.Pushout.CoprodWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Pushout/CoprodWord.lean) · 60 public theorems · 15 definitions · 1,252 lines

This module equips the binary free product `G ∗ H` (`Monoid.Coprod G H`) of two groups with a canonical reduced-word representation, left/right factor word lengths, alternating normal forms, and factor conjugacy characterizations:

1. **Indexed free-product equivalence and reduced words**: `BoolFactor G H` lifts `G` (at `true`) and `H` (at `false`) to `Type (max u v)` via `ULift`, yielding a universe-polymorphic multiplicative isomorphism `Monoid.Coprod.equivCoprodI : (G ∗ H) ≃* Monoid.CoprodI (BoolFactor G H)` and canonical reduced words `Monoid.Coprod.reducedWord w : Monoid.CoprodI.Word (BoolFactor G H)`.
2. **Factor word lengths**: `Monoid.Coprod.leftWordLength` and `Monoid.Coprod.rightWordLength` count the `G`-letters and `H`-letters in `reducedWord w`, satisfying generator formulas, subadditivity under multiplication, symmetry under `Monoid.Coprod.swap`, invariance under inversion, and range characterizations (`leftWordLength w = 0 ↔ w ∈ inr.range`, `rightWordLength w = 0 ↔ w ∈ inl.range`).
3. **Alternating normal forms**: `Monoid.Coprod.evalAltRight` evaluates $b_1 g_1 b_2 g_2 \cdots g_n b_{n+1}$ from `(b₁ : H)` and `[(g₁, b₂), ..., (gₙ, b_{n+1})]` (with symmetric `Monoid.Coprod.evalAltLeft`), achieving exactness of `leftWordLength` on reduced alternating sequences, existence, and uniqueness of alternating normal forms.
4. **Conjugacy characterizations**: `Monoid.Coprod.isConj_inl_iff`, `Monoid.Coprod.isConj_inr_iff`, and `Monoid.Coprod.not_isConj_inl_inr`, together with concrete nontrivial witnesses on `Multiplicative ℤ ∗ Equiv.Perm (Fin 3)`.

**Main declarations**

- `Monoid.Coprod.BoolFactor`, `Monoid.Coprod.instGroupBoolFactor`, `Monoid.Coprod.equivCoprodI`, `Monoid.Coprod.reducedWord`, `Monoid.Coprod.prod_reducedWord`: universe-polymorphic equivalence between `G ∗ H` and `Monoid.CoprodI (BoolFactor G H)` and canonical reduced words
- `Monoid.Coprod.leftWordLength`, `Monoid.Coprod.rightWordLength`, `Monoid.Coprod.leftWordLength_mul_le`, `Monoid.Coprod.rightWordLength_mul_le`, `Monoid.Coprod.leftWordLength_inv`, `Monoid.Coprod.rightWordLength_inv`, `Monoid.Coprod.leftWordLength_eq_zero_iff`, `Monoid.Coprod.rightWordLength_eq_zero_iff`: left and right factor word lengths, triangle inequalities, inversion invariance, and factor-range characterizations
- `Monoid.Coprod.evalAltRight`, `Monoid.Coprod.evalAltLeft`, `Monoid.Coprod.leftWordLength_evalAltRight_le`, `Monoid.Coprod.leftWordLength_evalAltRight`, `Monoid.Coprod.exists_evalAltRight`, `Monoid.Coprod.eq_of_evalAltRight_eq`, `Monoid.Coprod.rightWordLength_evalAltLeft_le`, `Monoid.Coprod.rightWordLength_evalAltLeft`, `Monoid.Coprod.exists_evalAltLeft`: alternating normal form evaluation, length exactness, existence, and uniqueness
- `Monoid.Coprod.isConj_inl_iff`, `Monoid.Coprod.isConj_inr_iff`, `Monoid.Coprod.isConj_inl_inr_iff`, `Monoid.Coprod.not_isConj_inl_inr`: conjugacy preservation for factor embeddings and non-conjugacy between distinct factors

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Pushout.CoprodWord` covering canonical reduced words, left and right factor word lengths, alternating normal forms, and factor conjugacy in binary free products of groups. (60 declarations; Lyndon & Schupp 2001; Magnus, Karrass & Solitar 1966; Serre 1980)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*


### Serre Normal Forms, Iterated Three-Factor Pushouts, and Factor-Swapping Involutions

`PaperLib.GroupTheory.Pushout.FactorNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Pushout/FactorNormalForm.lean) · 50 public theorems · 6 definitions · 1,402 lines

This module develops alternating reduced-word APIs and Serre right-base normal forms for indexed amalgamated free products `Monoid.PushoutI`, an iterated three-factor universal pushout isomorphism `Group.IsPushoutSquare.threeFactorPushoutIEquiv`, and the Bellingeri–Paris order-two factor-swapping automorphism criteria on universal pushout squares of groups `Group.IsPushoutSquare`.

**Main declarations**

- `Monoid.PushoutI.IsAlternatingWord`, `Monoid.PushoutI.isAlternatingWord_def`, `Monoid.PushoutI.isAlternatingWord_iff`, `Monoid.PushoutI.IsAlternatingWord.toWord`: alternating word predicate in `Σ i, G i` with entries outside `(φ x.1).range`, plus list-constructor APIs and `Monoid.CoprodI.Word` conversion.
- `Monoid.PushoutI.alternatingProd_notMem_range_base`, `Monoid.PushoutI.alternatingProd_ne_one`, `Monoid.PushoutI.exists_alternatingProd_eq_of_notMem_range_base`, `Monoid.PushoutI.map_fst_eq_of_alternatingProd_eq`: non-membership of nonempty alternating products in `(base φ).range`, alternating factorization off `(base φ).range`, and uniqueness of factor-index sequences.
- `Monoid.PushoutI.existsUnique_serreNormalForm`, `Monoid.PushoutI.mem_range_base_iff_nil_of_serreNormalForm`, `Monoid.PushoutI.exists_leftTransversal_one`: Serre's right-base normal form with respect to left-coset transversals containing `1`.
- `Group.ThreeFactorPushout.instGroupFinCons`, `Group.ThreeFactorPushout.instGroupFinZeroElim`, `Group.IsPushoutSquare.uliftDown`, `Group.IsPushoutSquare.threeFactorPushoutIEquiv`: canonical isomorphism between a three-factor `Monoid.PushoutI` and an iterated binary pushout, with `@[simp]` evaluation lemmas on `of 0`, `of 1`, `of 2`, `base`, and `.symm`.
- `Monoid.PushoutI.factorSwap`, `Monoid.PushoutI.mem_range_base_of_apply_eq`, `Monoid.PushoutI.exists_mul_inv_of_apply_eq_inv`, `Group.IsPushoutSquare.mem_range_comp_of_apply_eq`, `Group.IsPushoutSquare.exists_mul_inv_of_apply_eq_inv`: factor-swap involutions and Bellingeri–Paris order-two fixed-point and skew-fixed-point (`ψ x = x⁻¹`) characterizations.
- `Monoid.PushoutI.eqLocus_factorSwap_punit_int_eq_bot`, `Monoid.PushoutI.factorSwap_punit_int_of_mul_inv`, `Monoid.PushoutI.eqLocus_factorSwap_powTwo_eq_range_base`: concrete witnesses on `Multiplicative ℤ * Multiplicative ℤ` over `PUnit` and `ℤ *_{2ℤ} ℤ`, plus sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Pushout.FactorNormalForm` covering alternating reduced words and Serre right-base normal forms for indexed amalgamated free products, iterated three-factor pushout isomorphisms, and involutive factor-swapping automorphisms. (50 declarations; Serre 1980; Lyndon & Schupp 2001)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*


### Trivial-Factor, Trivial-Base, and Cobase-Change Pushout Specializations

`PaperLib.GroupTheory.Pushout.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Pushout/Quotient.lean) · 62 public theorems · 7 definitions · 874 lines

This module develops structural specializations of commuting squares and universal pushout squares of groups (`MonoidHom.IsCommutingSquare` and `Group.IsPushoutSquare`):

1. **Both factors trivial**: when `j₁.range ⊔ j₂.range = ⊤` (in particular, for any universal pushout square of groups) and both factor groups `G₁` and `G₂` are `Subsingleton`, the apex group `G` is trivial (`g = 1` for all `g : G`, hence `Subsingleton G`).
2. **One factor trivial**: when one factor group is `Subsingleton`, the quotient of the other factor by the normal closure of the span image forms a universal pushout square with the trivial homomorphism `1`. Consequently, for every universal pushout square with one `Subsingleton` factor, the opposite cocone leg is surjective with kernel equal to that normal closure, inducing canonical group isomorphisms `Group.IsPushoutSquare.quotientMulEquivOfSubsingletonRight` and `Group.IsPushoutSquare.quotientMulEquivOfSubsingletonLeft`.
3. **Trivial base group**: when the base group `G₀` is `Subsingleton`, the canonical embeddings `Monoid.Coprod.inl` and `Monoid.Coprod.inr` into the binary free product `G₁ ∗ G₂` form a universal pushout square, and every universal pushout square over `(i₁, i₂)` yields a bijective free-product lift `Monoid.Coprod.lift j₁ j₂` and canonical isomorphism `Group.IsPushoutSquare.coprodMulEquivOfSubsingleton : (G₁ ∗ G₂) ≃* G`.
4. **Cobase change of surjective and bijective homomorphisms**: pushing out a surjective group homomorphism `i₁` produces a surjective opposite leg `j₂` with kernel `Subgroup.normalClosure (i₂ '' (i₁.ker : Set G₀))` and canonical quotient isomorphism `Group.IsPushoutSquare.quotientMulEquivOfSurjectiveLeft` (and symmetrically for `i₂`); pushing out a bijective group homomorphism produces a bijective opposite leg and canonical group isomorphisms `Group.IsPushoutSquare.mulEquivOfBijectiveLeft` and `Group.IsPushoutSquare.mulEquivOfBijectiveRight`.

**Main declarations**

- `MonoidHom.eq_one_of_sup_range_eq_top_of_subsingleton`, `MonoidHom.subsingleton_of_sup_range_eq_top_of_subsingleton`, `Group.IsPushoutSquare.eq_one_of_subsingleton`, `Group.IsPushoutSquare.subsingleton_of_subsingleton`: triviality of the apex group when both factor groups are `Subsingleton`
- `MonoidHom.IsCommutingSquare.apply_eq_one_of_subsingleton_right`, `MonoidHom.IsCommutingSquare.normalClosure_range_le_ker_of_subsingleton_right`, `Group.isPushoutSquare_quotient_normalClosure_right`, `Group.isPushoutSquare_quotient_normalClosure_left`, `Group.IsPushoutSquare.ker_left_eq_normalClosure_of_subsingleton_right`, `Group.IsPushoutSquare.ker_right_eq_normalClosure_of_subsingleton_left`, `Group.IsPushoutSquare.quotientMulEquivOfSubsingletonRight`, `Group.IsPushoutSquare.quotientMulEquivOfSubsingletonLeft`: normal-closure kernel identities, quotient pushout realizations, and quotient group isomorphisms when one factor is `Subsingleton`
- `Group.isPushoutSquare_coprod_of_subsingleton`, `Group.IsPushoutSquare.bijective_coprodLift_of_subsingleton`, `Group.IsPushoutSquare.coprodMulEquivOfSubsingleton`: binary free product pushout realization and canonical `(G₁ ∗ G₂) ≃* G` isomorphism over a `Subsingleton` base group
- `MonoidHom.IsCommutingSquare.range_le_range_of_surjective_left`, `Group.IsPushoutSquare.surjective_right_of_surjective_left`, `Group.IsPushoutSquare.ker_right_eq_normalClosure_of_surjective_left`, `Group.IsPushoutSquare.quotientMulEquivOfSurjectiveLeft`, `Group.IsPushoutSquare.quotientMulEquivOfSurjectiveRight`, `Group.IsPushoutSquare.bijective_right_of_bijective_left`, `Group.IsPushoutSquare.mulEquivOfBijectiveLeft`, `Group.IsPushoutSquare.mulEquivOfBijectiveRight`: cobase change of surjective and bijective group homomorphisms along universal pushout squares

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Pushout.Quotient` covering specializations of universal pushout squares of groups with trivial factors, trivial base group (free products), and cobase change along epimorphisms and isomorphisms. (62 declarations; Lyndon & Schupp 2001; Mac Lane 1971; Riehl 2017)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category Theory in Context*


### Free Decomposability, Amalgamated and Abelian Splittings, and Root Splittings

`PaperLib.GroupTheory.Pushout.RootSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Pushout/RootSplitting.lean) · 67 public theorems · 17 definitions · 891 lines

This module defines free factors (`Group.IsFreeFactor`), free (in)decomposability and relative free (in)decomposability (`Group.IsFreelyDecomposable`, `Group.IsFreelyIndecomposable`, `Group.IsFreelyDecomposableRel`, `Group.IsFreelyIndecomposableRel`), nontrivial amalgamated free product splittings (`Group.IsAmalgamatedSplitting`), nontrivial abelian splittings on $G$-trees (`Group.IsAbelianSplitting`), and root splittings (`Group.RootSplitting`, `Group.RootSplitting.order`, `Group.RootSplitting.IsEssential`, `Group.AdmitsEssentialRootSplitting`, `Group.NoQuotientAdmitsEssentialRootSplitting`, `Group.NoQuotientAdmitsAbelianSplitting`).

**Main declarations**

- `Group.IsFreeFactor`, `Group.IsFreelyDecomposable`, `Group.IsFreelyIndecomposable`, `Group.IsFreelyDecomposableRel`, `Group.IsFreelyIndecomposableRel`: free factors and (relative) free decompositions with isomorphism invariance.
- `Group.IsAmalgamatedSplitting`, `Group.IsAmalgamatedSplitting.not_isMulCommutative`: nontrivial amalgamated free product splittings and their non-commutativity via Serre alternating normal forms.
- `Group.IsAbelianSplitting`, `Group.isAbelianSplitting_iff_of_mulEquiv`: nontrivial actions on $G$-trees with abelian edge stabilizers.
- `Group.RootSplitting`, `Group.RootSplitting.order`, `Group.RootSplitting.one_lt_order`, `Group.RootSplitting.IsNonEssential`, `Group.RootSplitting.IsEssential`, `Group.RootSplitting.isEssential_of_isFreelyIndecomposable`: root splittings, strict positivity of index $1 < [B : C]$, and essentiality for freely indecomposable groups.
- `Group.AdmitsRootSplitting`, `Group.AdmitsEssentialRootSplitting`, `Group.NoQuotientAdmitsEssentialRootSplitting`, `Group.NoQuotientAdmitsAbelianSplitting`: existence and quotient-avoidance predicates, with isomorphism invariance and concrete positive and negative witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Pushout.RootSplitting` covering free factors, relative free decomposability, nontrivial amalgamated and abelian splittings on G-trees, and essential root splittings of groups. (67 declarations; Serre 1980; Lyndon & Schupp 2001; Guirardel & Levitt 2017; Sela 2001)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Guirardel & Levitt 2017](https://arxiv.org/abs/1602.05139), *JSJ decompositions of groups*; [Sela 2001](https://doi.org/10.1007/s10240-001-8188-y), *Diophantine geometry over groups I: Makanin-Razborov diagrams*


### Generalized Root Splittings, Root Towers, and Setwise Coprimality

`PaperLib.GroupTheory.Pushout.RootTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Pushout/RootTower.lean) · 65 public theorems · 33 definitions · 952 lines

This module introduces two canonical pushout constructions built on top of `Group.RootSplitting`, together with setwise coprimality of natural numbers:

1. **Generalized root splittings** (`Group.GeneralizedRootSplitting G`): a finite star amalgam of a central group $A$ with finitely many abelian leaf groups $B_0, \dots, B_{m-1}$ along amalgamated subgroups $C_i \hookrightarrow A$ and $C_i \hookrightarrow B_i$, where each $i_{B,i}(C_i)$ is a proper finite-index subgroup of $B_i$.
2. **Root towers** (`Group.RootTower`): a finite sequence of groups $G_0, G_1, \dots, G_m$ where each $G_{i+1}$ admits a root splitting over $G_i$, together with its *floor* $G_0$, *roof* $G_m$, finite set of *orders* $P = \{p_1, \dots, p_m\}$, canonical floor-to-roof embedding, and single-step extension `Group.RootTower.snoc`.
3. **Setwise coprimality** (`Nat.CoprimeToSet n P`): $n \in \mathbb{N}$ is coprime to every $p \in P \subseteq \mathbb{N}$.

**Main declarations**

- `Nat.IsCoprimeToSet`, `Nat.isCoprimeToSet_def`, `Nat.isCoprimeToSet_iff`: setwise coprimality predicate and API.
- `Group.GeneralizedRootSplitting`, `Group.GeneralizedRootSplitting.order`, `Group.GeneralizedRootSplitting.orders`, `Group.GeneralizedRootSplitting.one_lt_order`, `Group.RootSplitting.toGeneralizedRootSplitting`: star-amalgam generalized root splittings.
- `Group.RootTower`, `Group.RootTower.floor`, `Group.RootTower.roof`, `Group.RootTower.stepOrder`, `Group.RootTower.orders`, `Group.RootTower.stepInclusion`, `Group.RootTower.floorToLevel`, `Group.RootTower.floorToRoof`, `Group.RootTower.trivial`, `Group.RootTower.ofRootSplitting`, `Group.RootTower.snoc`: finite root towers, floor/roof embeddings, order sets, and tower constructors.
- Concrete 0-axiom positive and negative witnesses (`Group.exists_generalizedRootSplitting_order_two`, `Group.exists_rootTower_height_one_order_two`, `Group.not_exists_pos_height_rootTower_of_isMulCommutative`, `Group.not_exists_pos_height_rootTower_multiplicative_int`).

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.Pushout.RootTower` covering generalized star-amalgam root splittings with abelian leaf groups, finite root towers with floor-to-roof embeddings, and setwise coprimality of splitting orders. (65 declarations; Serre 1980; Lyndon & Schupp 2001; Guirardel & Levitt 2017; Sela 2001)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Guirardel & Levitt 2017](https://arxiv.org/abs/1602.05139), *JSJ decompositions of groups*; [Sela 2001](https://doi.org/10.1007/s10240-001-8188-y), *Diophantine geometry over groups I: Makanin-Razborov diagrams*


