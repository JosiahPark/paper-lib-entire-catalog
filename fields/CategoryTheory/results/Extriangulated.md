# Extriangulated

Area `PaperLib.CategoryTheory.Extriangulated` of DeepMind's PaperLib: 8 modules, 443 public theorems, 73 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 44 | Nakaoka–Palu Extriangulated Categories |
| `CotorsionPair` | 108 | Orthogonality, Extension Closure, Direct Sum Closure, and (Twin) Cotorsion Pairs |
| `Defs` | 166 | Extriangulated Categories: Extension Bifunctors, Additive Realizations, and Axioms |
| `ExactBridge` | 17 | Exact Categories as Extriangulated Categories |
| `ExactSequence` | 23 | Hom–Ext Exact Sequences, Two-Out-of-Three Isomorphisms, and Diagram Lemmas |
| `ExactStructureBridge` | 26 | Quillen Exact and Abelian Categories as Extriangulated Categories |
| `ExtensionClosed` | 42 | Extension-Closed Subcategories of Extriangulated Categories |
| `Triangulated` | 17 | Canonical Extriangulated Structure on Triangulated Categories |

### Nakaoka–Palu Extriangulated Categories

`PaperLib.CategoryTheory.Extriangulated.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Extriangulated/Basic.lean) · 44 public theorems · 4 definitions · 1,037 lines

Foundations of extriangulated categories in the sense of Nakaoka and Palu (2019), unifying Quillen exact categories and triangulated categories on an additive category `C`.

**Main declarations**

- `CategoryTheory.Extriangulated.SeqEquiv`: equivalence of three-term sequences `A ⟶ B ⟶ D` and `A ⟶ B' ⟶ D` via a compatible isomorphism `B ≅ B'`, with reflexivity, symmetry, and transitivity.
- `CategoryTheory.Extriangulated.ExtriangulatedStructure`: Nakaoka–Palu extriangulated structure on an additive category `(C, EObj, IsETriangle)` satisfying realization, additivity (`ET1`/`ET2`), weak completions (`ET3`/`ET3op`), and octahedral composition axioms (`ET4`/`ET4op`).
- `CategoryTheory.Extriangulated.ExtriangulatedStructure.bifunctor`: the canonical additive bifunctor `Cᵒᵖ ⥤ C ⥤ AddCommGrpCat.{w}` associated to `EObj`.
- `CategoryTheory.Extriangulated.ExtriangulatedStructure.IsETriangle.comp_eq_zero`, `IsETriangle.zero_id`, `IsETriangle.id_zero`, `IsETriangle.isETriangle_of_iso`: foundational zero-composition, trivial triangles, and isomorphism transport.
- `IsETriangle.exists_comp_x_eq_iff`, `IsETriangle.exists_comp_y_eq_iff`, `IsETriangle.exists_y_comp_eq_iff`, `IsETriangle.exists_x_comp_eq_iff`, `IsETriangle.pushout_x_eq_zero_iff`, `IsETriangle.pullback_y_eq_zero_iff`, `IsETriangle.pullback_x_eq_zero_iff`, `IsETriangle.pushout_y_eq_zero_iff`: six-term exact `Hom`–`E` sequences (`[NP, Prop 3.3]`).
- `IsETriangle.eq_zero_iff_isSplitMono`, `IsETriangle.eq_zero_iff_isSplitEpi`, `IsETriangle.iso_biprod_of_eq_zero`: splitting characterization (`[NP, Cor 3.5]`).
- `isIso_mid_of_isIso_left_right`, `isIso_right_of_isIso_left_mid`, `isIso_left_of_isIso_mid_right`: weak five-lemma (`[NP, Cor 3.6]`).
- `ExtriangulatedStructure.op`: the opposite extriangulated structure on `Cᵒᵖ` with `@[simp]` API.
- `pushout_etriangle`, `pushout_etriangle_of_mor`, `pullback_etriangle`, `pullback_etriangle_of_mor`: cobase and base change of `E`-triangles (`[LN, Prop 1.20]`).
- `pullback_square_etriangle`, `pushout_square_etriangle`: pullback and pushout squares of two `E`-triangles (`[NP, Prop 3.15]`).

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Nakaoka & Palu 2019](https://arxiv.org/abs/1605.05607), *Extriangulated categories, Hovey twin cotorsion pairs and model structures*


### Orthogonality, Extension Closure, Direct Sum Closure, and (Twin) Cotorsion Pairs

`PaperLib.CategoryTheory.Extriangulated.CotorsionPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Extriangulated/CotorsionPair.lean) · 108 public theorems · 8 definitions · 1,083 lines

General theory of `E`-orthogonality, extension closure, extension products `X * Y`, direct sum closures `X ⊕ Y`, complete cotorsion pairs, and twin cotorsion pairs in an arbitrary Nakaoka–Palu extriangulated category `(C, S)`, together with exact-structure bridges and `[Nontrivial]` witnesses on `ModuleCat.{0} ℤ`.

**Main declarations**

- `CategoryTheory.Extriangulated.IsEOrthogonal`, `rightEOrthogonal`, `leftEOrthogonal`: `E`-orthogonality (`Subsingleton (S.EObj X Y)`), splitting criteria, retract/iso/zero/biproduct stability, extension closure, and the antitone Galois connection.
- `CategoryTheory.Extriangulated.IsExtensionClosed`: extension-closed object properties, binary biproduct and isomorphism stability, and `op` duality.
- `CategoryTheory.Extriangulated.extensionProduct`: extension product `X * Y` with monotonicity, inclusion of summands, isomorphism closure, `op` duality, and associativity via `ET4`/`ET4op`.
- `CategoryTheory.Extriangulated.directSumClosure`: retract-closed direct sum `X ⊕ Y`, and `directSumClosure_eq_biprod_of_isKrullSchmidt` identifying `X ⊕ Y` with biproducts in a Krull–Schmidt category (`TauCeti.IsKrullSchmidt C`).
- `CategoryTheory.Extriangulated.IsCotorsionPair`: Nakaoka–Palu cotorsion pairs `[NP, Def 4.12]` with orthogonal stabilization, extension/zero/product closure, and `op` duality.
- `CategoryTheory.Extriangulated.IsTwinCotorsionPair`: twin cotorsion pairs `((S₁, T), (U, V))` with `V ≤ T`, `S₁ ⊥ V`, extension closure of `S₁, T, U, V, U ⊓ T`, and `op` duality.
- `TauCeti.ExactStructure.toExtriangulatedStructure_isEOrthogonal_iff`, `toExtriangulatedStructure_isExtensionClosed_iff`, `toExtriangulatedStructure_isCotorsionPair_iff`: bridges to `TauCeti.ExactStructure`.
- `CategoryTheory.Extriangulated.isTwinCotorsionPair_isProjective_top_top_isInjective_ab`, `not_isCotorsionPair_top_top_ab`, `not_isTwinCotorsionPair_top_top_ab`: `[Nontrivial]` witnesses on `ModuleCat.{0} ℤ`.

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Nakaoka & Palu 2019](https://arxiv.org/abs/1605.05607), *Extriangulated categories, Hovey twin cotorsion pairs and model structures*; [Liu & Nakaoka 2019](https://doi.org/10.1016/j.jalgebra.2019.03.005), *Hearts of twin cotorsion pairs on extriangulated categories*


### Extriangulated Categories: Extension Bifunctors, Additive Realizations, and Axioms

`PaperLib.CategoryTheory.Extriangulated.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Extriangulated/Defs.lean) · 166 public theorems · 39 definitions · 1,475 lines

This module formalizes Nakaoka–Palu extriangulated categories on an additive category `C`: covariant/contravariant extension actions (`extPushforward`, `extPullback`), extension morphisms and direct sums (`IsExtMorphism`, `biprodExt`, `eq_biprodExt_iff`), three-term sequences and equivalence classes (`ThreeTermSeq`, `ThreeTermSeqClass`), additive realizations (`IsRealization`, `IsAdditiveRealization`), external triangulations `ExtriangulatedStructure` with `(ET1)`–`(ET4)^op`, $\mathbb{E}$-triangles `ETriangle`, isomorphism invariance, $R$-linearity (`IsLinear`, `moduleOfIsLinear`), split $\mathbb{E}$-triangles, opposite duality `ExtriangulatedStructure.op`, `ExtriangulatedStructure.split`, and `[Nontrivial]` witnesses on `AddCommGrpCat.{0}`.

**Main declarations**

- `extPushforward`, `extPullback`, `extPushforward_extPullback`, `IsExtMorphism`, `biprodExt`, `eq_biprodExt_iff`.
- `ThreeTermSeq`, `ThreeTermSeq.Rel`, `ThreeTermSeq.setoid`, `ThreeTermSeqClass`, `ThreeTermSeqClass.equiv_iff`, `ThreeTermSeq.split`, `ThreeTermSeqClass.split`, `ThreeTermSeq.biprod`, `ThreeTermSeqClass.biprod`, `ThreeTermSeq.op`, `ThreeTermSeqClass.op`, `IsRealization`, `IsAdditiveRealization`.
- `ExtriangulatedStructure`, `ExtriangulatedStructure.pushforward`, `ExtriangulatedStructure.pullback`, `ExtriangulatedStructure.biprodExt`, `ExtriangulatedStructure.IsExtMorphism`, `ExtriangulatedStructure.Realizes`, `ExtriangulatedStructure.IsConflation`, `ExtriangulatedStructure.IsInflation`, `ExtriangulatedStructure.IsDeflation`, `ExtriangulatedStructure.ETriangle`, `ExtriangulatedStructure.ETriangle.Hom`, `ExtriangulatedStructure.realizes_of_iso`, `ExtriangulatedStructure.isConflation_of_iso`, `ExtriangulatedStructure.isInflation_comp_iso`, `ExtriangulatedStructure.isInflation_iso_comp`, `ExtriangulatedStructure.isDeflation_comp_iso`, `ExtriangulatedStructure.isDeflation_iso_comp`, `ExtriangulatedStructure.IsLinear`, `ExtriangulatedStructure.moduleOfIsLinear`.
- `ExtriangulatedStructure.split_realizes`, `ExtriangulatedStructure.split_swap_realizes`, `ExtriangulatedStructure.id_zero_realizes`, `ExtriangulatedStructure.zero_id_realizes`, `ShortComplex.Splitting.realizes_zero`, `ExtriangulatedStructure.op`, `ExtriangulatedStructure.op_op_realizes_iff`, `ExtriangulatedStructure.split`, `ExtriangulatedStructure.exists_split_isInflation_nontrivial`, `ExtriangulatedStructure.exists_mono_not_split_isInflation_nontrivial`, `ExtriangulatedStructure.exists_split_isDeflation_nontrivial`, `ExtriangulatedStructure.exists_epi_not_split_isDeflation_nontrivial`.

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Nakaoka & Palu 2019](https://arxiv.org/abs/1605.05607), *Extriangulated categories, Hovey twin cotorsion pairs and model structures*


### Exact Categories as Extriangulated Categories

`PaperLib.CategoryTheory.Extriangulated.ExactBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Extriangulated/ExactBridge.lean) · 17 public theorems · 2 definitions · 394 lines

Bridge from Quillen exact categories (`TauCeti.ExactStructure C`) and abelian categories (`ExtriangulatedStructure.abelian C`) to `CategoryTheory.Extriangulated.ExtriangulatedStructure`.

**Main declarations**

- `TauCeti.ExactStructure.toExtriangulatedStructure`: constructs an `ExtriangulatedStructure.{max u v} C` from any `TauCeti.ExactStructure C`, with extension groups `E.Ext1 Z X` equipped with the Baer sum, functorial pushout/pullback, and realization by conflations `X ⟶ Y ⟶ Z`.
- `TauCeti.ExactStructure.toExtriangulatedStructure_EObj`, `toExtriangulatedStructure_pushout`, `toExtriangulatedStructure_pullback`, `toExtriangulatedStructure_isETriangle_iff`, `toExtriangulatedStructure_exists_isETriangle_iff`, `toExtriangulatedStructure_exists_isETriangle_shortComplex_iff`: `@[simp]` and equivalence characterizations of `E.toExtriangulatedStructure`.
- `CategoryTheory.Extriangulated.ExtriangulatedStructure.abelian`: the canonical extriangulated structure on an abelian category `C`, via `TauCeti.ExactStructure.abelian C`, with `@[simp]` characterizations of `IsETriangle` in terms of `ShortComplex.ShortExact`.
- `CategoryTheory.Extriangulated.nontrivial_EObj_abelian_intMod`, `exists_isETriangle_ne_zero_abelian_intMod`, `exists_isETriangle_zero_abelian_intMod`: `[Nontrivial]` witnesses on `ModuleCat.{0} ℤ` exhibiting both a non-split `E`-triangle (`0 → ℤ → ℤ → ℤ/2ℤ → 0`, `δ ≠ 0`) and a split `E`-triangle (`δ = 0`).

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Nakaoka & Palu 2019](https://arxiv.org/abs/1605.05607), *Extriangulated categories, Hovey twin cotorsion pairs and model structures*; [Bühler 2010](https://doi.org/10.1016/j.exmath.2009.04.004), *Exact categories*


### Hom–Ext Exact Sequences, Two-Out-of-Three Isomorphisms, and Diagram Lemmas

`PaperLib.CategoryTheory.Extriangulated.ExactSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Extriangulated/ExactSequence.lean) · 23 public theorems · 0 definitions · 636 lines

This module derives the fundamental homological consequences of the Nakaoka–Palu external triangulation axioms `(ET1)`–`(ET4)^op` on an additive category `C` equipped with `S : ExtriangulatedStructure.{w} C`:

- Automatic zero-composition (`pullback_hom₂_ext`, `pushforward_hom₁_ext`) and the covariant and contravariant six-term $\mathrm{Hom}$--$\mathbb{E}$ exact sequences (`exists_comp_hom₁_eq_of_comp_hom₂_eq_zero`, `exists_comp_hom₂_eq_iff_pullback_eq_zero`, `exists_pullback_eq_of_pushforward_eq_zero`, `exists_pushforward_eq_of_pushforward_eq_zero`, and their contravariant duals).
- Factorization criteria and splitting equivalences for morphisms of $\mathbb{E}$-triangles (`ETriangle.Hom.factorsThrough_hom₁_iff_ext_eq_zero`, `ETriangle.Hom.factorsThrough_hom₂_iff_ext_eq_zero`, `ETriangle.Hom.factorsThrough_hom₁_iff_factorsThrough_hom₂`, `ETriangle.isSplitMono_hom₁_iff_ext_eq_zero`, `ETriangle.isSplitEpi_hom₂_iff_ext_eq_zero`, `ETriangle.isSplitMono_hom₁_iff_isSplitEpi_hom₂`).
- The two-out-of-three isomorphism theorem for morphisms of $\mathbb{E}$-triangles (`ETriangle.Hom.isIso_hom₃_of_isIso_hom₁_hom₂`, `ETriangle.Hom.isIso_hom₂_of_isIso_hom₁_hom₃`, `ETriangle.Hom.isIso_hom₁_of_isIso_hom₂_hom₃`).
- Direct-sum closure of inflations and deflations (`isInflation_biprod_lift`, `isDeflation_biprod_desc`), the `(ET4)` pushout-like factorization lemma (`exists_factor_et4_pushout`), and the octahedral composition lemma for conflations (`exists_noether_comp`).

**Main declarations**

- `CategoryTheory.ExtriangulatedStructure.pullback_hom₂_ext`, `CategoryTheory.ExtriangulatedStructure.pushforward_hom₁_ext`, `CategoryTheory.ExtriangulatedStructure.exists_comp_hom₁_eq_of_comp_hom₂_eq_zero`, `CategoryTheory.ExtriangulatedStructure.exists_comp_hom₂_eq_iff_pullback_eq_zero`, `CategoryTheory.ExtriangulatedStructure.exists_pullback_eq_of_pushforward_eq_zero`, `CategoryTheory.ExtriangulatedStructure.exists_pushforward_eq_of_pushforward_eq_zero`, `CategoryTheory.ExtriangulatedStructure.exists_hom₂_comp_eq_of_hom₁_comp_eq_zero`, `CategoryTheory.ExtriangulatedStructure.exists_hom₁_comp_eq_iff_pushforward_eq_zero`, `CategoryTheory.ExtriangulatedStructure.exists_pushforward_eq_of_pullback_eq_zero`, `CategoryTheory.ExtriangulatedStructure.exists_pullback_eq_of_pullback_eq_zero`.
- `CategoryTheory.ExtriangulatedStructure.ETriangle.Hom.factorsThrough_hom₁_iff_ext_eq_zero`, `CategoryTheory.ExtriangulatedStructure.ETriangle.Hom.factorsThrough_hom₂_iff_ext_eq_zero`, `CategoryTheory.ExtriangulatedStructure.ETriangle.Hom.factorsThrough_hom₁_iff_factorsThrough_hom₂` (factorization equivalence), `CategoryTheory.ExtriangulatedStructure.ETriangle.isSplitMono_hom₁_iff_ext_eq_zero`, `CategoryTheory.ExtriangulatedStructure.ETriangle.isSplitEpi_hom₂_iff_ext_eq_zero`, `CategoryTheory.ExtriangulatedStructure.ETriangle.isSplitMono_hom₁_iff_isSplitEpi_hom₂`, `CategoryTheory.ExtriangulatedStructure.ETriangle.Hom.isIso_hom₃_of_isIso_hom₁_hom₂`, `CategoryTheory.ExtriangulatedStructure.ETriangle.Hom.isIso_hom₂_of_isIso_hom₁_hom₃`, `CategoryTheory.ExtriangulatedStructure.ETriangle.Hom.isIso_hom₁_of_isIso_hom₂_hom₃`.
- `CategoryTheory.ExtriangulatedStructure.isInflation_biprod_lift`, `CategoryTheory.ExtriangulatedStructure.isDeflation_biprod_desc`, `CategoryTheory.ExtriangulatedStructure.exists_factor_et4_pushout`, `CategoryTheory.ExtriangulatedStructure.exists_noether_comp`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Nakaoka & Palu 2019](https://arxiv.org/abs/1605.05607), *Extriangulated categories, Hovey twin cotorsion pairs and model structures*; [Liu & Nakaoka 2019](https://doi.org/10.1016/j.jalgebra.2019.03.005), *Hearts of twin cotorsion pairs on extriangulated categories*; [Hu, Zhang & Zhou 2020](https://doi.org/10.1016/j.jalgebra.2019.12.028), *Proper classes and Gorensteinness in extriangulated categories*


### Quillen Exact and Abelian Categories as Extriangulated Categories

`PaperLib.CategoryTheory.Extriangulated.ExactStructureBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Extriangulated/ExactStructureBridge.lean) · 26 public theorems · 6 definitions · 603 lines

Bridge from Quillen exact structures (`TauCeti.ExactStructure C`) and abelian categories (`ofAbelian C`) to Nakaoka–Palu extriangulated categories `CategoryTheory.ExtriangulatedStructure` from `PaperLib.CategoryTheory.Extriangulated.Defs`.

**Main declarations**

- `CategoryTheory.ExtriangulatedStructure.exactStructureExt`: the Yoneda extension bifunctor `Cᵒᵖ ⥤ C ⥤ AddCommGrpCat.{max u v}` associated to `E : TauCeti.ExactStructure C`, with `@[simp]` evaluation lemmas `exactStructureExt_pushforward` and `exactStructureExt_pullback`.
- `CategoryTheory.ExtriangulatedStructure.ofExactStructure`: constructs an `ExtriangulatedStructure.{max u v} C` from any `E : TauCeti.ExactStructure C`, with full `@[simp]` and equivalence API (`ofExactStructure_E_obj_obj`, `ofExactStructure_pushforward_apply`, `ofExactStructure_pullback_apply`, `ofExactStructure_realizes_iff`, `ofExactStructure_realizes_mk`, `ofExactStructure_isConflation_iff`, `ofExactStructure_isConflation_shortComplex_iff`, `ofExactStructure_isInflation_iff`, `ofExactStructure_isDeflation_iff`, `ofExactStructure_isLinear`).
- `CategoryTheory.ExtriangulatedStructure.ofAbelian`: the canonical extriangulated structure on an abelian category `C` via `TauCeti.ExactStructure.abelian C`, with full API (`ofAbelian_def`, `ofAbelian_E_obj_obj`, `ofAbelian_pushforward_apply`, `ofAbelian_pullback_apply`, `ofAbelian_realizes_iff`, `ofAbelian_isConflation_iff`, `ofAbelian_isConflation_shortComplex_iff`, `ofAbelian_isInflation_iff`, `ofAbelian_isDeflation_iff`, `ofAbelian_isLinear`).
- `CategoryTheory.ExtriangulatedStructure.nontrivial_ext_ofAbelian_intMod`, `CategoryTheory.ExtriangulatedStructure.exists_realizes_ne_zero_ofAbelian_intMod`, `CategoryTheory.ExtriangulatedStructure.exists_realizes_zero_ofAbelian_intMod`: non-degenerate non-split and split witnesses on `ModuleCat.{0} ℤ`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Nakaoka & Palu 2019](https://arxiv.org/abs/1605.05607), *Extriangulated categories, Hovey twin cotorsion pairs and model structures*; [Bühler 2010](https://doi.org/10.1016/j.exmath.2009.04.004), *Exact categories*


### Extension-Closed Subcategories of Extriangulated Categories

`PaperLib.CategoryTheory.Extriangulated.ExtensionClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Extriangulated/ExtensionClosed.lean) · 42 public theorems · 6 definitions · 883 lines

This module develops extension-closed full subcategories of an extriangulated category `(C, S)`:

1. **Extension-closed object properties**: `IsExtensionClosed S P` asserts that whenever a three-term sequence `T : ThreeTermSeq C A C₀` realizes an $\mathbb{E}$-extension `δ` with `P A` and `P C₀`, one also has `P T.mid`. Ambient `⊤`, the zero-object property `IsZero`, and binary intersections `P ⊓ Q` are extension-closed, and extension closure passes to opposite structures (`isExtensionClosed_op_iff`). Any extension-closed subcategory is automatically closed under binary biproducts (`prop_biprod_of_isExtensionClosed`), binary products and coproducts (`IsExtensionClosed.isClosedUnderBinaryProducts`, `IsExtensionClosed.isClosedUnderBinaryCoproducts`), and—whenever `[P.ContainsZero]` holds—under isomorphisms (`IsExtensionClosed.isClosedUnderIsomorphisms`).
2. **Restricted extriangulated structure**: Whenever `S.IsExtensionClosed P` holds, `P.FullSubcategory` admits binary biproducts (`hasBinaryBiproducts_fullSubcategory`) compatible with those of `C` via `fullSubcatBiprodIso`. When `[P.ContainsZero]` also holds, `P.FullSubcategory` inherits a canonical restricted extriangulated structure `S.restrictToExtensionClosed P` (or `S.restrictToExtensionClosedOfBiproducts P` relative to any pre-existing `HasBinaryBiproducts P.FullSubcategory` instance) with extension bifunctor `restrictExt S.E P`.

**Main declarations**

- `CategoryTheory.ExtriangulatedStructure.IsExtensionClosed`, `CategoryTheory.ExtriangulatedStructure.prop_mid_of_realizes`, `CategoryTheory.ExtriangulatedStructure.prop_mid_of_isConflation`, `CategoryTheory.ExtriangulatedStructure.isExtensionClosed_op_iff`, `CategoryTheory.ExtriangulatedStructure.prop_biprod_of_isExtensionClosed`, `CategoryTheory.ExtriangulatedStructure.IsExtensionClosed.isClosedUnderBinaryProducts`, `CategoryTheory.ExtriangulatedStructure.IsExtensionClosed.isClosedUnderBinaryCoproducts`, `CategoryTheory.ExtriangulatedStructure.IsExtensionClosed.isClosedUnderIsomorphisms`.
- `CategoryTheory.ExtriangulatedStructure.hasBinaryBiproducts_fullSubcategory`, `CategoryTheory.ExtriangulatedStructure.fullSubcatBiprodIso`, `CategoryTheory.ExtriangulatedStructure.fullSubcatBiprodMap_comm`.
- `CategoryTheory.ExtriangulatedStructure.restrictExt`, `CategoryTheory.ExtriangulatedStructure.restrictToExtensionClosedOfBiproducts`, `CategoryTheory.ExtriangulatedStructure.restrictToExtensionClosed`, `CategoryTheory.ExtriangulatedStructure.restrictToExtensionClosed_realizes_iff`, `CategoryTheory.ExtriangulatedStructure.restrictToExtensionClosed_isConflation_iff`, `CategoryTheory.ExtriangulatedStructure.isInflation_ι_of_restrictToExtensionClosed`, `CategoryTheory.ExtriangulatedStructure.isDeflation_ι_of_restrictToExtensionClosed`, `CategoryTheory.ExtriangulatedStructure.restrictToExtensionClosed_isLinear`, `CategoryTheory.ExtriangulatedStructure.exists_nontrivial_restrictToExtensionClosed`.

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Nakaoka & Palu 2019](https://arxiv.org/abs/1605.05607), *Extriangulated categories, Hovey twin cotorsion pairs and model structures*; [Hu, Zhang & Zhou 2020](https://doi.org/10.1016/j.jalgebra.2019.12.028), *Proper classes and Gorensteinness in extriangulated categories*


### Canonical Extriangulated Structure on Triangulated Categories

`PaperLib.CategoryTheory.Extriangulated.Triangulated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Extriangulated/Triangulated.lean) · 17 public theorems · 8 definitions · 559 lines

Every triangulated category `C` (`[Pretriangulated C] [IsTriangulated C]`) carries a canonical Nakaoka–Palu extriangulated structure `ExtriangulatedStructure.ofTriangulated C` in which:

- the biadditive extension bifunctor `triangulatedExt C : Cᵒᵖ ⥤ C ⥤ AddCommGrpCat.{v}` has objects `E(Z, A) = (Z ⟶ A⟦(1 : ℤ)⟧)`, covariant pushforward `a_* δ = δ ≫ a⟦(1 : ℤ)⟧'`, and contravariant pullback `c^* δ = c ≫ δ`;
- a three-term sequence `A ⟶[x] B ⟶[y] Z` realizes `δ : Z ⟶ A⟦(1 : ℤ)⟧` if and only if `Triangle.mk x y δ ∈ distTriang C`;
- every morphism in `C` is both an inflation (`ofTriangulated_isInflation`) and a deflation (`ofTriangulated_isDeflation`), and `(ofTriangulated C).ETriangle` embeds fully and faithfully into `Triangle C` with essential image the distinguished triangles (`ETriangle.toTriangleFunctor`).

**Main declarations**

- `CategoryTheory.ExtriangulatedStructure.biproduct_distTriang`: binary direct sums of distinguished triangles in a pretriangulated category are distinguished.
- `CategoryTheory.ExtriangulatedStructure.triangulatedExt`, `CategoryTheory.ExtriangulatedStructure.triangulatedRealization`: the extension bifunctor `Hom_C(-, (-)[1])` and its realization assignment on equivalence classes of three-term sequences.
- `CategoryTheory.ExtriangulatedStructure.ofTriangulated`: canonical `ExtriangulatedStructure.{v} C` on any triangulated category `C`.
- `CategoryTheory.ExtriangulatedStructure.ofTriangulated_E`, `CategoryTheory.ExtriangulatedStructure.ofTriangulated_E_obj_obj`, `CategoryTheory.ExtriangulatedStructure.ofTriangulated_pushforward_apply`, `CategoryTheory.ExtriangulatedStructure.ofTriangulated_pullback_apply`, `CategoryTheory.ExtriangulatedStructure.ofTriangulated_realizes_iff`, `CategoryTheory.ExtriangulatedStructure.ofTriangulated_isConflation_iff`, `CategoryTheory.ExtriangulatedStructure.ofTriangulated_isInflation`, `CategoryTheory.ExtriangulatedStructure.ofTriangulated_isDeflation`: characterizations of extensions, functorial actions, realizations, conflations, inflations, and deflations in `ofTriangulated C`.
- `CategoryTheory.ExtriangulatedStructure.ETriangle.toTriangle`, `CategoryTheory.ExtriangulatedStructure.ETriangle.toTriangle_distinguished`, `CategoryTheory.ExtriangulatedStructure.ETriangle.ofDistTriang`, `CategoryTheory.ExtriangulatedStructure.ETriangle.toTriangleFunctor`: fully faithful functorial embedding from `(ofTriangulated C).ETriangle` into `Triangle C`.
- `CategoryTheory.ExtriangulatedStructure.ofHomotopyCategory`: canonical extriangulated structure on `HomotopyCategory C (ComplexShape.up ℤ)`.
- `CategoryTheory.ExtriangulatedStructure.exists_nonSplit_isConflation_of_not_isZero`, `CategoryTheory.ExtriangulatedStructure.exists_nonSplit_etriangle_homotopyCategory`: non-degenerate non-split witnesses in general triangulated categories and in `HomotopyCategory (ModuleCat.{0} ℤ) (ComplexShape.up ℤ)`.

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*; [Nakaoka & Palu 2019](https://arxiv.org/abs/1605.05607), *Extriangulated categories, Hovey twin cotorsion pairs and model structures*


