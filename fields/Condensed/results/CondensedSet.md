# Condensed Set

Area `PaperLib.Condensed.CondensedSet` of DeepMind's PaperLib: 4 modules, 212 public theorems, 75 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DiscreteQuasiseparatedMono/QuasiseparatedExhaustion` | 33 | Quasicompact and Quasiseparated Condensed Sets, QCQS-CompHaus Equivalence, and Exhaustion |
| `GleasonStoneanCover/StoneanProjectiveCover` | 47 | Gleason's Projective Characterization, Stone–Čech Covers, and Coherent Sheaves on Stonean Spaces |
| `QcqsSeparatedHierarchy/QcqsCondensedEquiv` | 52 | Quasicompact and Quasiseparated Condensed Sets and the Equivalence with `CompHaus` |
| `QuasiCompactQuasiSepCond/QcqsFiltration` | 80 | Quasi-Compact and Quasi-Separated Condensed Sets and Compact Hausdorff Equivalence |

### Quasicompact and Quasiseparated Condensed Sets, QCQS-CompHaus Equivalence, and Exhaustion

`PaperLib.Condensed.CondensedSet.DiscreteQuasiseparatedMono.QuasiseparatedExhaustion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedSet/DiscreteQuasiseparatedMono/QuasiseparatedExhaustion.lean) · 33 public theorems · 21 definitions · 1,397 lines

This module develops quasicompact and quasiseparated objects in `CondensedSet.{u}`, proves `QcqsCondensedSet.{u} ≌ CompHaus.{u}`, establishes filtered-colimit stability and exhaustion by `qcqs` subobjects, and constructs concrete separation examples.

**Main definitions**

- `PaperLib.Condensed.QcqsLightPyknotic.IsClosedCondensedImmersion`: closed immersions of condensed sets via pullback to compact Hausdorff spaces.
- `PaperLib.Condensed.QcqsLightPyknotic.IsQcqs`, `PaperLib.Condensed.QcqsLightPyknotic.QcqsCondensedSet`: quasicompact quasiseparated condensed sets and their full subcategory.
- `PaperLib.Condensed.QcqsLightPyknotic.qcqsCondensedSetEquivCompHaus`: the categorical equivalence `QcqsCondensedSet.{u} ≌ CompHaus.{u}`.
- `PaperLib.Condensed.QcqsLightPyknotic.QcqsSubobject`, `PaperLib.Condensed.QcqsLightPyknotic.qcqsSubobjectDiagram`, `PaperLib.Condensed.QcqsLightPyknotic.qcqsSubobjectCocone`: the poset, diagram, and canonical cocone of `qcqs` subobjects of a condensed set.

**Main results**

- `PaperLib.Condensed.QcqsLightPyknotic.isClosedCondensedImmersion_iff_mono_quasicompact`: a morphism of condensed sets is a closed immersion iff it is a quasicompact monomorphism.
- `PaperLib.Condensed.QcqsLightPyknotic.qcqsCondensedSet_equivCompactHausdorffSpace`: equivalence between `QcqsCondensedSet.{u}` and `CompHaus.{u}`.
- `PaperLib.Condensed.QcqsLightPyknotic.isQuasiseparated_filteredColimit_mono`, `PaperLib.Condensed.QcqsLightPyknotic.quasiseparated_filteredColimit_closedSubobjects`: stability of quasiseparatedness under filtered colimits along monomorphisms and closed subobject exhaustions.
- `PaperLib.Condensed.QcqsLightPyknotic.isQuasiseparated_exhaustion_qcqsSubobjects`: every quasiseparated condensed set is the filtered colimit of its `qcqs` subobjects.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; Engelking 1989, *General Topology*


### Gleason's Projective Characterization, Stone–Čech Covers, and Coherent Sheaves on Stonean Spaces

`PaperLib.Condensed.CondensedSet.GleasonStoneanCover.StoneanProjectiveCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedSet/GleasonStoneanCover/StoneanProjectiveCover.lean) · 47 public theorems · 17 definitions · 918 lines

This module develops foundational results connecting extremally disconnected compact Hausdorff (Stonean) spaces, Gleason's characterization of projective objects in compact Hausdorff spaces, Stone–Čech projective covers, and the Clausen–Scholze finite-product criterion for coherent sheaves on `Stonean`, proved under standard Lean axioms:

1. **Extremally disconnected compact Hausdorff spaces**: `PaperLib.Condensed.CondensedSet.IsExtremallyDisconnectedCompact`, projection and homeomorphism invariance API, bridge to Mathlib's `Stonean`, stability under finite discrete spaces, Stone–Čech compactifications of discrete spaces, finite disjoint unions, and finite products with discrete spaces, together with positive witnesses (`Bool`, `StoneCech ℕ`) and the negative witness that `[0, 1]` is compact Hausdorff yet not extremally disconnected.
2. **Gleason's theorem and Stone–Čech projective covers**: minimal closed surjective preimages, Gleason's lifting characterization in same and arbitrary universes, the canonical Stone–Čech projective cover `β(S_disc) ↠ S` (`stoneCechCoverMap`, `stoneCechCoverHom`), functorial lifting (`stoneCechCoverLift`), and Gleason's retract characterization.
3. **Coherent sheaves on `Stonean` and condensed sets**: the Clausen–Scholze finite-product sheaf criterion on `Stonean` (`extrDiscSheaf_finiteProduct_condition`, explicit `Sum` formulation `extrDiscSheaf_sum_condition`), the bridge to `CondensedSet`, and positive/negative sheaf examples (`C(-, Bool)` vs. the constant presheaf `ULift Bool`).

**Main definitions**

- `PaperLib.Condensed.CondensedSet.IsExtremallyDisconnectedCompact`: predicate for compact Hausdorff extremally disconnected topological spaces.
- `PaperLib.Condensed.CondensedSet.IsExtremallyDisconnectedCompact.toStonean`: packages an extremally disconnected compact Hausdorff space as an object of `Stonean`.
- `PaperLib.Condensed.CondensedSet.stoneCechCoverMap`, `PaperLib.Condensed.CondensedSet.stoneCechCoverHom`, `PaperLib.Condensed.CondensedSet.stoneCechCoverLift`: canonical Stone–Čech projective cover `β(S_disc) ↠ S` and its functorial lift.
- `PaperLib.Condensed.CondensedSet.stoneanSum`, `PaperLib.Condensed.CondensedSet.stoneanSumIsoCoprod`: explicit binary disjoint union in `Stonean` and its isomorphism with `S₁ ⨿ S₂`.
- `PaperLib.Condensed.CondensedSet.condensedSetOfFiniteProductPresheaf`: constructs a `CondensedSet` from a presheaf on `Stonean` sending `∅` to a singleton and binary coproducts to binary products.

**Main results**

- `PaperLib.Condensed.CondensedSet.gleason_projective_surjection_lift`, `PaperLib.Condensed.CondensedSet.gleason_lift_continuous_surjection`, `PaperLib.Condensed.CondensedSet.gleason_compHaus_projective_iff`: Gleason's projective lifting characterizations in `CompHaus` and across arbitrary universes.
- `PaperLib.Condensed.CondensedSet.isExtremallyDisconnectedCompact_iff_stoneCechCover_hasSection`: Gleason's retract characterization via the canonical Stone–Čech cover.
- `PaperLib.Condensed.CondensedSet.not_isExtremallyDisconnectedCompact_unitInterval`: `[0, 1]` is not extremally disconnected.
- `PaperLib.Condensed.CondensedSet.extrDiscSheaf_finiteProduct_condition`, `PaperLib.Condensed.CondensedSet.extrDiscSheaf_sum_condition`: Clausen–Scholze finite-product and binary disjoint-union criteria for coherent sheaves on `Stonean`.
- `PaperLib.Condensed.CondensedSet.condensedSet_preserves_empty_and_binary_coproduct`: restriction of a condensed set to `Stonean` sends `∅` to a singleton and binary coproducts to binary products.
- `PaperLib.Condensed.CondensedSet.isSheaf_continuousBoolPresheaf`, `PaperLib.Condensed.CondensedSet.not_isSheaf_constBoolPresheaf`: positive and negative sheaf witnesses on `Stonean`.

**Sources**: [Gleason 1958](https://doi.org/10.1215/ijm/1255454110), *Projective topological spaces*; Engelking 1989, *General Topology*; Bhatt & Scholze 2015, *The pro-étale topology for schemes*


### Quasicompact and Quasiseparated Condensed Sets and the Equivalence with `CompHaus`

`PaperLib.Condensed.CondensedSet.QcqsSeparatedHierarchy.QcqsCondensedEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedSet/QcqsSeparatedHierarchy/QcqsCondensedEquiv.lean) · 52 public theorems · 26 definitions · 1,313 lines

This module develops the Clausen--Scholze theory of quasicompact (`qc`) and quasiseparated (`qs`) condensed sets in an arbitrary universe `u`, using only standard Lean axioms.

**Main definitions**

- `PaperLib.Condensed.QcqsSequentialPyknotic.IsQuasicompactCondensed`: A condensed set `X` is quasicompact if there exists a profinite set `S` and an epimorphism `S.toCondensed ⟶ X`.
- `PaperLib.Condensed.QcqsSequentialPyknotic.IsQuasiseparatedCondensed`: A condensed set `X` is quasiseparated if for all profinite sets `S, T` and morphisms `f : S.toCondensed ⟶ X`, `g : T.toCondensed ⟶ X`, the pullback `Limits.pullback f g` is quasicompact.
- `PaperLib.Condensed.QcqsSequentialPyknotic.QcqsCondensedSet`: The full subcategory of `CondensedSet.{u}` spanned by quasicompact quasiseparated (`qcqs`) condensed sets.
- `PaperLib.Condensed.QcqsSequentialPyknotic.QcqsSubobject`: The poset of `qcqs` subsheaves of a condensed set `X`, together with its diagram `qcqsSubobjectDiagram X` and canonical cocone `qcqsSubobjectCocone X`.

**Main results**

- Characterizations of `IsQuasicompactCondensed` via `EffectiveEpi`, `Stonean`, and `CompHaus`, plus closure under isomorphisms, epimorphisms, finite coproducts, initial, and terminal condensed sets.
- Characterizations of `IsQuasiseparatedCondensed` via `Stonean`, `CompHaus`, and arbitrary quasicompact condensed sets, plus closure under isomorphisms and monomorphisms, and the fact that representable condensed sets `S.toCondensed` (`S : CompHaus.{u}`) are `qcqs`.
- Compact Hausdorffness and closedness of the quotient of a compact Hausdorff space by a closed equivalence relation (`compHausClosedQuotient_isClosedMap`, `compHausClosedQuotient_t2Space`, `compHausClosedQuotient_compactSpace`).
- `PaperLib.Condensed.QcqsSequentialPyknotic.qcqsCondensedSetEquivCompHaus`: The equivalence of categories `QcqsCondensedSet.{u} ≌ CompHaus.{u}`.
- `PaperLib.Condensed.QcqsSequentialPyknotic.quasiseparatedFilteredColimitCompactSubobjects`: Every quasiseparated condensed set `X` is the filtered colimit of its `qcqs` subobjects, whose transition maps correspond under `qcqsCondensedSetEquivCompHaus` to closed embeddings of compact Hausdorff spaces.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; Engelking 1989, *General Topology*


### Quasi-Compact and Quasi-Separated Condensed Sets and Compact Hausdorff Equivalence

`PaperLib.Condensed.CondensedSet.QuasiCompactQuasiSepCond.QcqsFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedSet/QuasiCompactQuasiSepCond/QcqsFiltration.lean) · 80 public theorems · 11 definitions · 1,448 lines

This module develops quasi-compact (`IsQuasiCompactCondensed`), quasi-separated (`IsQuasiSeparatedCondensed`), and qcqs (`IsQcqsCondensed`) condensed sets in `CondensedSet.{u}` under standard Lean axioms:

1. **Effective epimorphisms & profinite covers**: characterizes `EffectiveEpi`/`EffectiveEpiFamily`, proves Van Kampen universality and base-change stability, and gives profinite/CompHaus/Stonean cover and fiber-product criteria.
2. **Closure properties**: closure under initial/terminal objects, finite coproducts, images, products, and fiber products.
3. **Equivalence with `CompHaus.{u}`**: closed-equivalence-relation Hausdorff quotients and the equivalence `CompHaus.{u} ≌ ObjectProperty.FullSubcategory IsQcqsCondensed`.
4. **Weak Hausdorffness & sequential `T₁` exhaustions**: links `UWeakHausdorffSpace.{u}` with `IsQuasiSeparatedCondensed` and proves compactness-lift and `UCGWHSpace`/sheaf-colimit theorems.

**Main definitions**

- `PaperLib.Condensed.ProfiniteLightQcqs.IsQuasiCompactCondensed`: quasi-compact condensed sets.
- `PaperLib.Condensed.ProfiniteLightQcqs.IsQuasiSeparatedCondensed`: quasi-separated condensed sets.
- `PaperLib.Condensed.ProfiniteLightQcqs.IsQcqsCondensed`: qcqs condensed sets.
- `PaperLib.Condensed.ProfiniteLightQcqs.compHausQuotientOfClosedRel`: compact Hausdorff quotient by a closed equivalence relation.
- `PaperLib.Condensed.ProfiniteLightQcqs.compHausYonedaQcqsEquivalence`: the categorical equivalence `CompHaus.{u} ≌ ObjectProperty.FullSubcategory IsQcqsCondensed`.

**Main results**

- `PaperLib.Condensed.ProfiniteLightQcqs.isQuasiCompactCondensed_profiniteSurjection_iff`, `PaperLib.Condensed.ProfiniteLightQcqs.isQuasiCompactCondensed_compHausSurjection_iff`: characterizations of quasi-compact condensed sets by profinite and compact Hausdorff covers.
- `PaperLib.Condensed.ProfiniteLightQcqs.compactHausdorff_yonedaQcqs_equivalence`: restricted Yoneda yields an equivalence between `CompHaus.{u}` and qcqs condensed sets.
- `PaperLib.Condensed.ProfiniteLightQcqs.isQuasiSeparatedCondensed_topCat_iff_uWeakHausdorffSpace`: for compactly generated spaces, quasi-separatedness is equivalent to weak Hausdorffness.
- `PaperLib.Condensed.ProfiniteLightQcqs.sequentialClosedExhaustion_isColimit_condensed`: sequential closed exhaustions of `T₁` spaces commute with `topCatToCondensedSet`.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; Engelking 1989, *General Topology*


