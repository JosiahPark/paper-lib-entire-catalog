# Quotient

Area `PaperLib.ModelTheory.Quotient` of DeepMind's PaperLib: 7 modules, 168 public theorems, 155 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CongruenceHorn` | 28 | Strong Congruences, Equality-Free & Relation-Signed Positive Formulas, Reduced Products, Horn |
| `CoordinateSemilinearBridge` | 65 | Coordinate Interpretations, Integer Differences, Modular Quotients, and Semilinearity |
| `FieldTupleCoding` | 3 | Finite Tuple Coding in Infinite Fields and Algebraically Closed Fields |
| `FragmentQuotientBridge` | 38 | Multi-Sorted Fragment Bridges, Two-Sorted Quotient Compatibility, and Fraction-Pair Witness |
| `ShelahImaginaries` | 12 | Definable Equivalence Relations, Shelah's $M^{\mathrm{eq}}$, and Elimination of Imaginaries |
| `TwoSortElimination` | 2 | Syntactic Elimination of Definable Quotient Sorts and Elementary Interpretation Transfer |
| `TwoSortQuotient` | 20 | Two-Sorted Definable Quotient Language, Embeddings, and Quotient Theory |

### Strong Congruences, Equality-Free & Relation-Signed Positive Formulas, Reduced Products, Horn

`PaperLib.ModelTheory.Quotient.CongruenceHorn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Quotient/CongruenceHorn.lean) · 28 public theorems · 8 definitions · 723 lines

Formulas, and McKinsey's Lemma

**Public declarations** (extracted from source; the module docstring lists none)

`congruence_relMap_quotMk_iff_of_isStrong`, `congruence_isStrong_iff_quotMk_relMap`, `IsEqualityFree`, `IsEqualityFree.not`, `strongHom_realize_iff_of_isQF_isEqualityFree`, `strongSurjectiveHom_realize_iff_of_isEqualityFree`, `IsRelationSignedPositive`, `isRelationSignedPositive_of_isPositive`, `strongSurjectiveHom_preserves_relationSignedPositive`, `strongBijectiveHom_realize_iff`, `reducedProduct_realize_conjAtoms_iff`, `reducedProduct_preserves_strictHorn`, `reducedProduct_preserves_strictHorn_sentence`, `reducedProduct_preserves_hornFormula`, `reducedProduct_preserves_hornSentence`, `reducedProduct_preserves_hornTheory`, `piEquivReducedProductTop`, `piEquivReducedProductTop_apply`, `IsMaximalProperFilter`, `isMaximalProperFilter_def`, `isMaximalProperFilter_iff_exists_ultrafilter`, `losTheorem_of_isMaximalProperFilter`, `mckinsey_hornDisjunction_directProduct`, `mckinsey_hornTheory_disjunction`, `ringZeroOrOneAtoms`, `isAtomic_ringZeroOrOneAtoms`, `zmod2_satisfies_zeroOrOne_disjunction`, `zmod2_not_satisfies_single_zeroOrOne_atom`, `zmod2_prod_refutes_zeroOrOne_disjunction`, `not_isHorn_singleton_ringZeroOrOneSentence`, `ringCharTwoSentence`, `ringCharTwoTheory`, `isHorn_ringCharTwoTheory`, `zmod2_models_ringCharTwoTheory`, `unaryRelAtom`, `weakQuotient_not_reflect_atomic`

**Sources**: [Chang & Keisler](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Horn 1951](https://doi.org/10.2307/2268661), *On sentences which are true of direct unions of algebras*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.143), *Properties preserved under homomorphism*; [Keisler 1965](https://doi.org/10.1090/s0002-9947-1965-0170812-4), *Reduced Products and Horn Classes*; [Łoś 1955](https://doi.org/10.1016/s0049-237x(09)70306-4), *Quelques remarques, théorèmes et problèmes sur les classes définissables d'algèbres*; [McKinsey 1943](https://doi.org/10.2307/2268172), *The decision problem for some classes of sentences without quantifiers*


### Coordinate Interpretations, Integer Differences, Modular Quotients, and Semilinearity

`PaperLib.ModelTheory.Quotient.CoordinateSemilinearBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Quotient/CoordinateSemilinearBridge.lean) · 65 public theorems · 33 definitions · 1,388 lines

This module bridges first-order coordinate interpretations (`FirstOrder.Language.CoordinateInterpretation`) with Presburger definability and hybrid linear sets (`Presburger.HybridLinearRep`, `Presburger.LinearSetRep`, `IsSemilinearSet`). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.ModelTheory.Quotient.coordPullback`, `PaperLib.ModelTheory.Quotient.coordPullbackFin`: coordinate-tuple pullbacks along a `d`-dimensional coordinate interpretation with Boolean, kernel-saturation, quotient-factoring, and semilinear pullback preservation theorems (`coordInterp_preserves_presburgerDef`, `coordInterp_preserves_orderedPresburgerDef`).
- `PaperLib.ModelTheory.Quotient.intInNatPairInterp`, `PaperLib.ModelTheory.Quotient.intPairQuotOrderedEquiv`, `PaperLib.ModelTheory.Quotient.intPairKernelLinearRep`, `PaperLib.ModelTheory.Quotient.intPairOrderLinearRep`, `PaperLib.ModelTheory.Quotient.intPairStrictOrderHybridRep`, `PaperLib.ModelTheory.Quotient.intInNatPair_coordInterp_kernelQuot`: canonical `2`-coordinate difference interpretation `(a, b) ↦ (a : ℤ) - (b : ℤ)` of `⟨ℤ; 0, 1, +, ≤⟩` inside `⟨ℕ; 0, 1, +, ≤⟩`, quotient equivalence `Q ≃[orderedPresburger] ℤ`, full `IsDeltaToDeltaInterpretation Set.univ Set.univ` syntactic translation (including `<`), explicit linear/hybrid representations of `=`, `≤`, `<`, and semilinear pullbacks.
- `PaperLib.ModelTheory.Quotient.modularGroupCoordInterp`, `PaperLib.ModelTheory.Quotient.modularKernelHybridRep`, `PaperLib.ModelTheory.Quotient.modularCosetLinearRep`, `PaperLib.ModelTheory.Quotient.modQuotPresburgerEquiv`, `PaperLib.ModelTheory.Quotient.modularGroup_coordInterp_presburger`: canonical `1`-coordinate congruence-quotient interpretation `x ↦ (x : ZMod m)` of `(ZMod m, 0, 1, +)` in `(ℕ, 0, 1, +)` for `[NeZero m]`, quotient equivalence `Q ≃[presburger] ZMod m`, hybrid linear kernel representation, full `IsDeltaToDeltaInterpretation`, semilinear pullbacks, and `m = 0` failure witnesses.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Ginsburg & Spanier 1966](https://doi.org/10.2140/pjm.1966.16.285), *Semigroups, Presburger formulas, and languages*; [Michaux & Villemaire 1996](https://doi.org/10.1016/0168-0072(95)00022-4), *Presburger arithmetic and recognizability of sets of natural numbers by automata: New proofs of Cobham's and Semenov's theorems*


### Finite Tuple Coding in Infinite Fields and Algebraically Closed Fields

`PaperLib.ModelTheory.Quotient.FieldTupleCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Quotient/FieldTupleCoding.lean) · 3 public theorems · 19 definitions · 960 lines

Constructs uniform definable codes for bounded finite sets of $k$-tuples in infinite compatible fields (`Language.ring`), and specializes to algebraically closed fields (`IsAlgClosed`) using Mathlib's `Infinite` instance for algebraically closed fields, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. `ringEquivOfModelEquiv`: canonical correspondence between `Language.ring`-automorphisms and ring automorphisms `R ≃+* R`.
2. `hasUniformFiniteTupleCoding_infinite_field`: every infinite `FirstOrder.Ring.CompatibleRing` field `K` satisfies `HasUniformFiniteTupleCoding Language.ring K` via degree-normalized homogeneous linear-form products $\prod_{a \in F} (X_0 - \sum_{j=0}^{k-1} a_j X_{j+1})$.
3. `hasFiniteTupleCoding_infinite_field` and `hasUniformFiniteTupleCoding_isAlgClosed`: structure-level finite tuple coding for infinite fields and uniform finite tuple coding for all algebraically closed fields (`IsAlgClosed K`).

**Main definitions**

- `PaperLib.ModelTheory.Quotient.ringEquivOfModelEquiv`

**Main results**

- `PaperLib.ModelTheory.Quotient.hasUniformFiniteTupleCoding_infinite_field`
- `PaperLib.ModelTheory.Quotient.hasFiniteTupleCoding_infinite_field`
- `PaperLib.ModelTheory.Quotient.hasUniformFiniteTupleCoding_isAlgClosed`

**Literature-linked results**

- *theorem, exact match* — Uniform and nonuniform finite tuple coding in infinite fields via linear-factor polynomial vanishing over dual hyperplanes, with specialization to algebraically closed fields. (3 declarations; Poizat 1983; Poizat 2000; Tent & Ziegler 2012)

**Sources**: [Poizat 2000](https://doi.org/10.1007/978-1-4419-8622-1), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Poizat 1983](https://doi.org/10.2307/2273680), *Une théorie de Galois imaginaire*


### Multi-Sorted Fragment Bridges, Two-Sorted Quotient Compatibility, and Fraction-Pair Witness

`PaperLib.ModelTheory.Quotient.FragmentQuotientBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Quotient/FragmentQuotientBridge.lean) · 38 public theorems · 7 definitions · 890 lines

This module develops the identity, composition, conservative-reduct, and language-morphism calculus for multi-sorted fragment bridges (`FirstOrder.MSLanguage.MSBridge`), bridges `SyntacticInterpretationD` and `Interpretation.toCoordinateInterpretation` imaginary-sort quotients `M^d / E` with `MSBridge` via `syntacticQuotientHomeBridge` and `syntacticQuotient_toMSBridge_twoSort_compat`, and establishes concrete positive and sharpness witnesses via the 2-dimensional fraction-pair interpretation of `ℚ` inside `ℤ`. All results hold under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.ModelTheory.Quotient.msBridgeId`, `PaperLib.ModelTheory.Quotient.msBridgeComp`, `PaperLib.ModelTheory.Quotient.msBridge_comp_preserves_isInterpretation`, `PaperLib.ModelTheory.Quotient.msBridge_comp_preserves_isElimination`, `PaperLib.ModelTheory.Quotient.msBridge_comp_preserves_isSurjective`, `PaperLib.ModelTheory.Quotient.msBridge_comp_preserves_isMonotone`, `PaperLib.ModelTheory.Quotient.msBridge_comp_preserves_extends`, `PaperLib.ModelTheory.Quotient.msBridge_comp_isBitranslation`: identity and composition closure laws for `MSBridge`.
- `PaperLib.ModelTheory.Quotient.msBridge_ofSubset_isInterpretation_id_iff`, `PaperLib.ModelTheory.Quotient.msBridge_ofSubset_isElimination_id_iff`, `PaperLib.ModelTheory.Quotient.msBridge_ofSubset_modelsNonempty_iff`, `PaperLib.ModelTheory.Quotient.msBridge_ofSubset_reductConservative_simp`, `PaperLib.ModelTheory.Quotient.msBridge_ofSubset_isBitranslation`, `PaperLib.ModelTheory.Quotient.msBridgeOfLHom`: conservative-reduct characterizations and reduct bridges induced by `MSLanguage.LHom`.
- `PaperLib.ModelTheory.Quotient.syntacticQuotientHomeBridge`, `PaperLib.ModelTheory.Quotient.twoSortCoordMSStruct_models_twoSortQuotTheory`, `PaperLib.ModelTheory.Quotient.syntacticInterpretationD_coordQuot_compat`, `PaperLib.ModelTheory.Quotient.` `syntacticQuotientHomeBridge_isSurjective_of_interprets`, `PaperLib.ModelTheory.Quotient.syntacticQuotient_toMSBridge_twoSort_compat`, `PaperLib.ModelTheory.Quotient.toCoordinateInterpretation_id_domain_simp`, `PaperLib.ModelTheory.Quotient.toCoordinateInterpretation_id_interpFun_simp`, `PaperLib.ModelTheory.Quotient.isSurjectiveOnDomain_toCoordinateInterpretation_id`: canonical two-sorted quotient bridge, coordinate-quotient compatibility, and conservative sort elimination.
- `PaperLib.ModelTheory.Quotient.fractionPairInterp`, `PaperLib.ModelTheory.Quotient.fractionPairProj`, `PaperLib.ModelTheory.Quotient.fractionPairInterp_interprets_rat`: 2D fraction-pair interpretation of `ℚ` inside `ℤ` (`ℤ² / ~ ≃ ℚ`) (accompanied by internal positive quotient-bridge and empty-domain sharpness witnesses).

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Definable Equivalence Relations, Shelah's $M^{\mathrm{eq}}$, and Elimination of Imaginaries

`PaperLib.ModelTheory.Quotient.ShelahImaginaries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Quotient/ShelahImaginaries.lean) · 12 public theorems · 28 definitions · 900 lines

Develops the multi-sorted imaginary expansion $M^{\mathrm{eq}}$ and elimination of imaginaries under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. `DefinableEquivSort`: $\emptyset$-definable equivalence relations on $n$-tuples, quotient carriers `DefinableEquivSort.Quot`, and canonical automorphism actions.
2. Shelah's $M^{\mathrm{eq}}$ as a concrete `MSLanguage` (`eqMSLanguage`) and `MSStructure` (`eqMSStructure`) with canonical quotient projections `EqFunctions.proj`, together with the canonical automorphism equivalence `autEquivEqAut`.
3. Canonical parameters (`IsAutCanonicalCode`, `IsDefinableCanonicalCode`), elimination of imaginaries (`HasElimImaginaries`, `HasUniformElimImaginaries`), weak elimination of imaginaries (`HasWeakElimImaginaries`, `HasUniformWeakElimImaginaries`), finite tuple coding (`HasFiniteTupleCoding`, `HasUniformFiniteTupleCoding`), and the uniform canonical-parameter characterization `uniformElimImaginaries_canonicalParameter_iff`.
4. Poizat's theorem (`hasElimImaginaries_of_weak_of_finiteTupleCoding` and `hasUniformElimImaginaries_of_weak_of_finiteTupleCoding`): weak elimination of imaginaries plus finite-set coding implies full elimination of imaginaries.
5. Concrete `DLO` witnesses: `(ℚ, ≤)` (`Language.order`) fails uniform elimination of imaginaries (`not_hasUniformElimImaginaries_rat_order`) while uniformly coding unordered pairs (`rat_order_unorderedPair_coded`).

**Main definitions**

- `PaperLib.ModelTheory.Quotient.DefinableEquivSort`, `PaperLib.ModelTheory.Quotient.DefinableEquivSort.setoid`, `PaperLib.ModelTheory.Quotient.DefinableEquivSort.Quot`, `PaperLib.ModelTheory.Quotient.DefinableEquivSort.proj`, `PaperLib.ModelTheory.Quotient.DefinableEquivSort.mapEquiv`.
- `PaperLib.ModelTheory.Quotient.EqSort`, `PaperLib.ModelTheory.Quotient.EqFunctions`, `PaperLib.ModelTheory.Quotient.EqRelations`, `PaperLib.ModelTheory.Quotient.eqMSLanguage`, `PaperLib.ModelTheory.Quotient.EqCarrier`, `PaperLib.ModelTheory.Quotient.eqMSStructure`, `PaperLib.ModelTheory.Quotient.autToEqAut`, `PaperLib.ModelTheory.Quotient.eqAutToAut`, `PaperLib.ModelTheory.Quotient.autEquivEqAut`.
- `PaperLib.ModelTheory.Quotient.IsAutCanonicalCode`, `PaperLib.ModelTheory.Quotient.IsDefinableCanonicalCode`, `PaperLib.ModelTheory.Quotient.HasElimImaginaries`, `PaperLib.ModelTheory.Quotient.HasUniformElimImaginaries`, `PaperLib.ModelTheory.Quotient.HasWeakElimImaginaries`, `PaperLib.ModelTheory.Quotient.HasUniformWeakElimImaginaries`, `PaperLib.ModelTheory.Quotient.HasFiniteTupleCoding`, `PaperLib.ModelTheory.Quotient.HasUniformFiniteTupleCoding`.
- `PaperLib.ModelTheory.Quotient.ratShiftEquiv`, `PaperLib.ModelTheory.Quotient.signOrderEquivRat`, `PaperLib.ModelTheory.Quotient.pairEqRatFormula`, `PaperLib.ModelTheory.Quotient.unorderedPairEquivRat`.

**Main results**

- `PaperLib.ModelTheory.Quotient.DefinableEquivSort.proj_eq_proj_iff`, `PaperLib.ModelTheory.Quotient.DefinableEquivSort.mapEquiv_proj`, `PaperLib.ModelTheory.Quotient.DefinableEquivSort.mapEquiv_refl`, `PaperLib.ModelTheory.Quotient.DefinableEquivSort.mapEquiv_comp`.
- `PaperLib.ModelTheory.Quotient.autEquivEqAut_refl`, `PaperLib.ModelTheory.Quotient.autEquivEqAut_comp`.
- `PaperLib.ModelTheory.Quotient.IsDefinableCanonicalCode.isAutCanonicalCode`, `PaperLib.ModelTheory.Quotient.uniformElimImaginaries_canonicalParameter_iff`, `PaperLib.ModelTheory.Quotient.hasElimImaginaries_of_weak_of_finiteTupleCoding`, `PaperLib.ModelTheory.Quotient.hasUniformElimImaginaries_of_weak_of_finiteTupleCoding`.
- `PaperLib.ModelTheory.Quotient.not_hasUniformElimImaginaries_rat_order`, `PaperLib.ModelTheory.Quotient.rat_order_unorderedPair_coded`.

**Literature-linked results**

- *theorem, exact match* — Functoriality of quotient and M^eq automorphism lifting, canonical parameter characterization of uniform EI, Poizat's theorem (weak EI + finite tuple coding => EI, structure-level and uniform), failure of uniform EI in (ℚ, ≤), and coding of unordered rational pairs. (12 declarations; Poizat 1983; Poizat 2000; Tent & Ziegler 2012)

**Sources**: [Poizat 2000](https://doi.org/10.1007/978-1-4419-8622-1), *A Course in Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Poizat 1983](https://doi.org/10.2307/2273680), *Une théorie de Galois imaginaire*


### Syntactic Elimination of Definable Quotient Sorts and Elementary Interpretation Transfer

`PaperLib.ModelTheory.Quotient.TwoSortElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Quotient/TwoSortElimination.lean) · 2 public theorems · 17 definitions · 1,131 lines

This module establishes syntactic elimination of the definable quotient sort for `twoSortQuotLang L₂ L₁ d` relative to `twoSortQuotTheory S T₂` (`elimTwoSortSentence` and `realize_elimTwoSortSentence_iff`), translating every two-sorted sentence into an equivalent single-sorted base sentence over `L₂`. It also proves elementary transfer for `d`-dimensional syntactic interpretations (`syntacticInterpretationD_interprets_quotient_of_models_completeTheory`): whenever `S : L₂.SyntacticInterpretationD L₁ d` interprets a nonempty `L₁`-structure `N₀` inside `M₀`, every model `M ⊨ L₂.completeTheory M₀` interprets a nonempty quotient `L₁`-structure via `S`. All results hold under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.ModelTheory.Quotient.elimTwoSortSentence`: syntactic translation from `(twoSortQuotLang L₂ L₁ d).MSSentence` to `(MSLanguage.ofSingleSorted L₂).MSSentence`.
- `PaperLib.ModelTheory.Quotient.realize_elimTwoSortSentence_iff`: exact semantic equivalence of `elimTwoSortSentence S ψ` and `ψ` across every model of `twoSortQuotTheory S T₂`.
- `PaperLib.ModelTheory.Quotient.` `syntacticInterpretationD_interprets_quotient_of_models_completeTheory`: elementary transfer of `d`-dimensional syntactic interpretations across models of `L₂.completeTheory M₀`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler](https://openalex.org/W2799061192), *Model Theory*


### Two-Sorted Definable Quotient Language, Embeddings, and Quotient Theory

`PaperLib.ModelTheory.Quotient.TwoSortQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Quotient/TwoSortQuotient.lean) · 20 public theorems · 43 definitions · 1,367 lines

This module defines the canonical two-sorted (`Bool`) definable quotient language `twoSortQuotLang L₂ L₁ d` pairing a base single-sorted language `L₂` on sort `false`, a quotient language `L₁` on sort `true`, and a `(d + 1)`-ary cross-sort projection relation `proj`. It develops sort-restricted term, formula, and sentence embeddings (`embedBase*`, `embedQuot*`), lifts any `FirstOrder.Language.Interpretation` to its two-sorted coordinate quotient structure `twoSortCoordMSStruct` equipped with the canonical `L₁`-isomorphism `coordQuotIso`, and axiomatizes the first-order two-sorted quotient theory `twoSortQuotTheory S T₂` with its exact semantic characterization `models_twoSortQuotTheory_iff`. All results hold under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.ModelTheory.Quotient.TwoSortFunc`, `PaperLib.ModelTheory.Quotient.TwoSortRel`, `PaperLib.ModelTheory.Quotient.twoSortQuotLang`, `PaperLib.ModelTheory.Quotient.twoSortBaseStructure`, `PaperLib.ModelTheory.Quotient.twoSortQuotStructure`, `PaperLib.ModelTheory.Quotient.projInit`, `PaperLib.ModelTheory.Quotient.projLast`, `PaperLib.ModelTheory.Quotient.projCons`: the canonical two-sorted quotient signature, base/quotient reduct extractors, and projection-tuple projections/constructors.
- `PaperLib.ModelTheory.Quotient.bvarReplicateEquivFin`, `PaperLib.ModelTheory.Quotient.embedBaseTerm`, `PaperLib.ModelTheory.Quotient.embedQuotTerm`, `PaperLib.ModelTheory.Quotient.embedBaseBoundedFormula`, `PaperLib.ModelTheory.Quotient.embedQuotBoundedFormula`, `PaperLib.ModelTheory.Quotient.embedBaseSentence`, `PaperLib.ModelTheory.Quotient.embedQuotSentence`, `PaperLib.ModelTheory.Quotient.embedBaseMSSentence`, `PaperLib.ModelTheory.Quotient.embedQuotMSSentence`: sort-faithful embeddings of single-sorted terms, formulas, and sentences into `twoSortQuotLang L₂ L₁ d` with exact realization laws.
- `PaperLib.ModelTheory.Quotient.coordQuotStructure`, `PaperLib.ModelTheory.Quotient.coordQuotIso`, `PaperLib.ModelTheory.Quotient.twoSortCoordCarrier`, `PaperLib.ModelTheory.Quotient.twoSortCoordStruct`, `PaperLib.ModelTheory.Quotient.twoSortCoordMSStruct`, `PaperLib.ModelTheory.Quotient.coordQuotIso_agrees_with_proj`: canonical two-sorted coordinate quotient structure and `L₁`-isomorphism with `N`.
- `PaperLib.ModelTheory.Quotient.twoSortQuotTheory`, `PaperLib.ModelTheory.Quotient.models_twoSortQuotTheory_iff`: first-order axiomatization of definable `d`-dimensional quotient sorts over `T₂` and its semantic characterization (accompanied by a concrete non-degenerate `(ZMod 9, ZMod 3)` witness).

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler](https://openalex.org/W2799061192), *Model Theory*


