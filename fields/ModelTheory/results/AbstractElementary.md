# Abstract Elementary

Area `PaperLib.ModelTheory.AbstractElementary` of DeepMind's PaperLib: 5 modules, 231 public theorems, 114 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaloisTypePresentation/ShelahGaloisAmalgamation` | 47 | Shelah Abstract Elementary Classes, Directed Colimits, Galois Types, and Monster Saturation |
| `ShelahPresentationHanf/GaloisSaturation` | 47 | Galois Saturation, Model Homogeneity, and Categoricity Uniqueness for AECs |
| `ShelahPresentationHanf/MorleyHanfNumber` | 22 | Iterated Skolemization, Morley's Omitting Types Hanf Number, and Shelah's AEC Hanf Number |
| `ShelahPresentationHanf/ShelahPresentation` | 17 | Directed Unions and Shelah's Presentation Theorem for AECs |
| `Universality` | 98 | Abstract Classes of Structures, Upward Preservation, and the Universality Spectrum |

### Shelah Abstract Elementary Classes, Directed Colimits, Galois Types, and Monster Saturation

`PaperLib.ModelTheory.AbstractElementary.GaloisTypePresentation.ShelahGaloisAmalgamation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractElementary/GaloisTypePresentation/ShelahGaloisAmalgamation.lean) · 47 public theorems · 38 definitions · 1,497 lines

Foundations of Shelah's Abstract Elementary Classes over `L : FirstOrder.Language.{u, v}` under standard Lean axioms: `AbstractElementaryClass`, `aec_directedColimit_universal`, `GaloisTypeEquiv`, `IsTameAEC`, and `aec_monsterGaloisSaturation_of_jep_ap`.

**Public declarations** (extracted from source; the module docstring lists none)

`AbstractElementaryClass`, `InClass`, `IsStrongEmb`, `inClass_def`, `isStrongEmb_def`, `inClass_of_equiv`, `inClass_iff_of_equiv`, `isStrongEmb_refl`, `isStrongEmb_refl_iff`, `isStrongEmb_comp_equiv`, `isStrongEmb_equiv_comp`, `isStrongEmb_comp_equiv_iff`, `isStrongEmb_equiv_comp_iff`, `coherence_substructure`, `inClass_chainLimit`, `HasAP`, `HasJEP`, `HasNonemptyClass`, `HasNonemptyClass.of_inClass`, `hasAP_def`, `hasJEP_def`, `hasNonemptyClass_def`, `IsElementaryEmb`, `isElementaryEmb_def`, `IsElementaryEmb.toElementaryEmbedding`, `IsElementaryEmb.coe_toElementaryEmbedding`, `IsElementaryEmb.of_elementaryEmbedding`, `directLimit_of_isElementaryEmb`, `directLimit_lift_isElementaryEmb`, `firstOrderElementary_toAEC`, `firstOrderElementary_toAEC_inClass_iff`, `firstOrderElementary_toAEC_isStrongEmb_iff`, `firstOrderElementary_toAEC_lsNumber`, `moduleLanguage`, `modZero`, `modNeg`, `modSmul`, `modAdd`, `modFinSum`, `IsModuleStructure` …

**Literature-linked results**

- *theorem, exact match* — Definitions of Abstract Elementary Class, Galois type equivalence, tameness, universality, model-homogeneity, Galois saturation, and pure-submodule AECs. (7 declarations; Shelah 1987; Shelah 2009; Grossberg & VanDieren 2006; Baldwin 2009)
- *theorem, exact match* — Universal directed colimit in AECs, syntactic agreement of Galois types and first-order types in elementary classes, tameness, and existence of Galois-saturated models under JEP and AP. (5 declarations; Shelah 2009; Grossberg & VanDieren 2006; Baldwin 2009)

**Sources**: [Shelah 2009](https://openalex.org/W2460942879), *Classification Theory for Abstract Elementary Classes*; [Baldwin 2009](https://doi.org/10.1090/ulect/050), *Categoricity*; [Shelah 1987](https://doi.org/10.1007/bfb0082243), *Classification of non elementary classes II abstract elementary classes*; [Grossberg & VanDieren 2006](https://doi.org/10.1142/s0219061306000487), *GALOIS-STABILITY FOR TAME ABSTRACT ELEMENTARY CLASSES*


### Galois Saturation, Model Homogeneity, and Categoricity Uniqueness for AECs

`PaperLib.ModelTheory.AbstractElementary.ShelahPresentationHanf.GaloisSaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractElementary/ShelahPresentationHanf/GaloisSaturation.lean) · 47 public theorems · 28 definitions · 1,483 lines

This module develops Galois types, Galois saturation, model homogeneity, and universality for Abstract Elementary Classes (`PaperLib.FirstOrder.Language.StructureClass.IsAEC`):

1. **Amalgamation, JEP, and Galois Types**: `HasAmalgamation`, `HasJointEmbedding`, `GaloisTriple`, and `GaloisTypeEqv` (reflexive, symmetric, transitive under AP, relabeling).
2. **Saturation, Homogeneity, Universality**: `IsGaloisSaturated`, `IsModelHomogeneous`, and `IsUniversalModel`, with monotonicity, strong-substructure forms, and `HasUniversalPair`.
3. **Equivalence**: `IsModelHomogeneous.isGaloisSaturated`, `IsGaloisSaturated.isModelHomogeneous`, and `isGaloisSaturated_iff_isModelHomogeneous` for all $\kappa > \mathrm{ls}$ (regular or singular) under AP.
4. **Universality and Uniqueness**: `IsModelHomogeneous.universal_of_card_le`, `aecModelHomogeneous_uniqueness`, and `aecGaloisSaturated_uniqueness_modelHomog`.
5. **Non-Vacuity and Sharpness Witnesses** over `Language.empty` and `Theory.propFlagLanguage`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasAmalgamation`, `hasAmalgamation_def`, `hasAmalgamation_iff`, `HasJointEmbedding`, `hasJointEmbedding_def`, `hasJointEmbedding_iff`, `GaloisTriple`, `GaloisTriple.ofElt`, `GaloisTriple.elt`, `GaloisTriple.ofElt_elt`, `GaloisTriple.ofElt_ambient`, `GaloisTriple.ofElt_emb`, `GaloisTriple.relabel`, `GaloisTriple.relabel_ambient`, `GaloisTriple.relabel_tuple`, `GaloisTypeEqv`, `galoisTypeEqv_def`, `galoisTypeEqv_iff`, `galoisTypeEqv_refl`, `galoisTypeEqv_symm`, `galoisTypeEqv_trans`, `GaloisTypeEqv.relabel`, `IsGaloisSaturated`, `isGaloisSaturated_def`, `isGaloisSaturated_iff`, `IsGaloisSaturated.mem`, `IsGaloisSaturated.mono`, `isGaloisSaturated_iff_strongSub`, `IsModelHomogeneous`, `isModelHomogeneous_def`, `isModelHomogeneous_iff`, `IsModelHomogeneous.mem`, `IsModelHomogeneous.mono`, `isModelHomogeneous_iff_strongSub`, `IsUniversalModel`, `isUniversalModel_def`, `isUniversalModel_iff`, `IsUniversalModel.mem`, `IsUniversalModel.mono`, `IsUniversalModel.hasUniversalPair` …

**Literature-linked results**

- *theorem, exact match* — Amalgamation, JEP, Galois triples/types, Galois saturation, model homogeneity, and universality for AECs. (7 declarations; Shelah 2009; Baldwin 2009; Grossberg & VanDieren 2006)
- *theorem, exact match* — Equivalence of Galois saturation and model-homogeneity for kappa > ls(K), universality up to kappa, and categoricity-uniqueness of saturated/homogeneous models. (4 declarations; Shelah 2009; Baldwin 2009)

**Sources**: [Shelah 2009](https://openalex.org/W2460942879), *Classification Theory for Abstract Elementary Classes*; [Baldwin 2009](https://doi.org/10.1090/ulect/050), *Categoricity*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Grossberg & VanDieren 2006](https://doi.org/10.1142/s0219061306000487), *GALOIS-STABILITY FOR TAME ABSTRACT ELEMENTARY CLASSES*


### Iterated Skolemization, Morley's Omitting Types Hanf Number, and Shelah's AEC Hanf Number

`PaperLib.ModelTheory.AbstractElementary.ShelahPresentationHanf.MorleyHanfNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractElementary/ShelahPresentationHanf/MorleyHanfNumber.lean) · 22 public theorems · 13 definitions · 1,194 lines

Formalizes:

1. Full iterated Skolemization (`SkolemLang`, `skolemLHom`, `skolemTheory`, `skolemExpansion`, `skolemSubstructure_isElementary`, `skolemSubstructure_reduct_isElementary`, `card_skolemLang_le`) and Ehrenfeucht–Mostowski Skolem hull existence (`skolemHull`).
2. Morley's omitting-types Hanf numbers at $\beth_{\omega_1}$ (`morleyOmittingTypes_bethOmega1_hanf`) and $\beth_{(2^\lambda)^+}$ (`morleyOmittingTypes_hanf_general`) via iterated Erdős–Rado partition arrows.
3. Shelah's Hanf number theorem for Abstract Elementary Classes (`shelahHanfNumber_aec`), combining Shelah's Presentation Theorem (`aecPresentation_reductOmittingTypes`) with Morley's omitting-types Hanf number.

**Public declarations** (extracted from source; the module docstring lists none)

`SkolemLang`, `skolemLang_relations`, `skolemLHom`, `skolemLHom_injective`, `skolemLHom_onFunction_inj`, `skolemLHom_onRelation_inj`, `skolemTheory`, `skolemExpansion`, `skolemExpansion_isExpansionOn`, `skolemExpansion_funMap_onFunction`, `skolemExpansion_relMap_onRelation`, `skolemExpansion_models_skolemTheory`, `skolemTheory_isSatisfiable`, `skolemSubstructure_isElementary`, `skolemSubstructure_reduct_isElementary`, `card_skolemLang_le`, `substTermFormula`, `substTermFormula_def`, `substTermFormula_falsum`, `realize_substTermFormula`, `skolemHull`, `morleyOmittingTypes_bethOmega1_hanf`, `morleyOmittingTypes_hanf_general`, `shelahHanfNumber_aec`, `skolemExpansion_empty_models_witness`, `morleyOmittingTypes_bethOmega1_empty_witness`, `shelahHanfNumber_empty_witness`

**Literature-linked results**

- *theorem, exact match* — Iterated Skolem signature, embedding, Skolem axiom theory, and Skolem expansion. (4 declarations; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — Elementarity and existence of Skolem hulls and cardinality bound on iterated Skolemizations. (5 declarations; Hodges 1993; Tent & Ziegler 2012)
- *theorem, exact match* — Morley's omitting-types Hanf number theorems at beth_{omega_1} and beth_{(2^lambda)^+} via Erdos-Rado partition relations. (2 declarations; Morley 2014; Erdős, Hajnal & Rado 1965; Baldwin 2009)
- *theorem, exact match* — Shelah's Hanf number theorem for Abstract Elementary Classes combining Shelah's Presentation Theorem and Morley's omitting-types theorem. (1 declaration; Shelah 1987; Shelah 2009; Baldwin 2009)

**Sources**: [Shelah 2009](https://openalex.org/W2460942879), *Classification Theory for Abstract Elementary Classes*; [Baldwin 2009](https://doi.org/10.1090/ulect/050), *Categoricity*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Erdős, Hajnal, Máté & Rado 1984](https://doi.org/10.1016/s0049-237x(08)x7083-1), *Combinatorial Set Theory: Partition Relations for Cardinals*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Morley 2014](https://doi.org/10.1016/b978-0-7204-2233-7.50031-9), *OMITTING CLASSES OF ELEMENTS*; [Erdős, Hajnal & Rado 1965](https://doi.org/10.1007/bf01886396), *Partition relations for cardinal numbers*; [Shelah 1987](https://doi.org/10.1007/bfb0082243), *Classification of non elementary classes II abstract elementary classes*


### Directed Unions and Shelah's Presentation Theorem for AECs

`PaperLib.ModelTheory.AbstractElementary.ShelahPresentationHanf.ShelahPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractElementary/ShelahPresentationHanf/ShelahPresentation.lean) · 17 public theorems · 14 definitions · 830 lines

Formalizes:

1. Tarski–Vaught directed unions and smoothness for Abstract Elementary Classes (`HasDirectedUnion`, `IsAEC.hasDirectedUnion`), together with closure under linearly ordered direct limits (`IsAEC.hasDirectLimit`, `IsAEC.isStrongEmb_directLimit_lift`).
2. First-order and quantifier-free type omission (`OmitsFirstOrderType`, `OmitsTypeFamily`, `OmitsQFTypeFamily`) with full definitional/characterization APIs and witnesses.
3. Shelah's Presentation Theorem (`aecPresentation_reductOmittingTypes`), realizing every AEC $\mathfrak{k}$ with Löwenheim–Skolem–Tarski number $\mathrm{ls} \ge \max(\aleph_0, |\mathcal{L}|)$ and nonempty members as $\mathrm{PC}(T_1, \Gamma, \mathcal{L})$ with $|T_1| \le \mathrm{ls}$ and $|\Gamma| \le 2^{\mathrm{ls}}$ quantifier-free types.

**Public declarations** (extracted from source; the module docstring lists none)

`HasDirectedUnion`, `hasDirectedUnion_def`, `hasDirectedUnion_iff`, `IsAEC.hasDirectedUnion`, `IsAEC.hasDirectLimit`, `IsAEC.isStrongEmb_directLimit_lift`, `hasDirectedUnion_ofTheoryElem_empty`, `OmitsFirstOrderType`, `omitsFirstOrderType_def`, `omitsFirstOrderType_iff`, `OmitsTypeFamily`, `omitsTypeFamily_def`, `omitsTypeFamily_iff`, `OmitsQFTypeFamily`, `omitsQFTypeFamily_def`, `omitsQFTypeFamily_iff`, `omitsQFTypeFamily_empty`, `OmitsTypeFamily.mono`, `omitsQFTypeFamily_distinctPair_witness`, `aecPresentation_reductOmittingTypes`, `aecPresentation_empty_witness`

**Literature-linked results**

- *theorem, exact match* — Directed union closure for AECs and first-order/quantifier-free type omission predicates. (4 declarations; Shelah 1987; Shelah 2009)
- *theorem, exact match* — Directed-union and direct-limit closure of AECs and Shelah's Presentation Theorem realizing an AEC as PC(T_1, Gamma, L) via quantifier-free type omission. (4 declarations; Shelah 1987; Shelah 2009; Baldwin 2009)

**Sources**: [Shelah 2009](https://openalex.org/W2460942879), *Classification Theory for Abstract Elementary Classes*; [Baldwin 2009](https://doi.org/10.1090/ulect/050), *Categoricity*; [Shelah 1987](https://doi.org/10.1007/bfb0082243), *Classification of non elementary classes II abstract elementary classes*


### Abstract Classes of Structures, Upward Preservation, and the Universality Spectrum

`PaperLib.ModelTheory.AbstractElementary.Universality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/AbstractElementary/Universality.lean) · 98 public theorems · 21 definitions · 1,375 lines

Flags: 2 formalization caveats

This module formalizes isomorphism-closed abstract classes of first-order structures equipped with a strong embedding relation (`PaperLib.FirstOrder.Language.StructureClass`), Abstract Elementary Classes (`PaperLib.FirstOrder.Language.StructureClass.IsAEC`), upward-preserved semantic predicates and formulas, and Shelah's joint universality numbers and universality spectrum across arbitrary universes:

1. **Abstract Structure Classes and AECs**: `StructureClass`, strong substructures (`StrongSub`, `isStrongEmb_iff_strongSub_range`), coherence (`HasCoherence`), Tarski–Vaught chain unions and smoothness (`HasChainUnion`), downward Löwenheim–Skolem–Tarski numbers (`HasLSNumber`), and full AECs (`IsAEC`), with canonical constructors `ofTheoryElem`, `ofTheorySub`, `ofTheory`, `ofPred` and AEC proofs `isAEC_ofTheoryElem` and `isAEC_ofTheorySub`.
2. **Joint Universality and the Universality Spectrum**: `IsJointlyUniversalPair`, `HasJointlyUniversalPair`, `HasUniversalPair`, `univNumberPair`, `univNumber`, and `univSpectrum`, including monotonicity, minimum attainment (`hasJointlyUniversalPair_univNumberPair`), automatic existence under inclusion (`exists_hasJointlyUniversalPair_of_subset`), and lower-bound and non-universality criteria (`le_univNumberPair_of_forall_lt_not`, `not_hasUniversalPair_of_one_lt_univNumberPair`, `not_mem_univSpectrum_of_one_lt_univNumber`).
3. **Upward-Preserved Predicates and Formulas**: `IsUpwardPreserved`, `IsUpwardPreservedPair`, and `IsUpwardPreservedFormula`, positive Boolean/infinitary closure, preservation of quantifier-free and existential formulas in every `StructureClass`, preservation of all first-order formulas in `ofTheoryElem T`, and failure for universal formulas in `ofTheorySub ∅`.
4. **Concrete Spectral Witnesses**: `univNumber (ofTheorySub ∅) λ λ = 1` over `Language.empty`, and `¬ HasUniversalPair ... λ λ` with `univNumber (ofTheoryElem ∅) λ λ = 2` over `Theory.propFlagLanguage` for every infinite cardinal $\lambda$.

**Main declarations**

- `PaperLib.FirstOrder.Language.StructureClass`, `PaperLib.FirstOrder.Language.StructureClass.StrongSub`, `PaperLib.FirstOrder.Language.StructureClass.isStrongEmb_iff_strongSub_range`, `PaperLib.FirstOrder.Language.StructureClass.HasCoherence`, `PaperLib.FirstOrder.Language.StructureClass.HasChainUnion`, `PaperLib.FirstOrder.Language.StructureClass.HasLSNumber`, `PaperLib.FirstOrder.Language.StructureClass.IsAEC`
- `PaperLib.FirstOrder.Language.StructureClass.ofTheoryElem`, `PaperLib.FirstOrder.Language.StructureClass.ofTheorySub`, `PaperLib.FirstOrder.Language.StructureClass.ofTheory`, `PaperLib.FirstOrder.Language.StructureClass.ofPred`, `PaperLib.FirstOrder.Language.StructureClass.isAEC_ofTheoryElem`, `PaperLib.FirstOrder.Language.StructureClass.isAEC_ofTheorySub`
- `PaperLib.FirstOrder.Language.StructureClass.IsJointlyUniversalPair`, `PaperLib.FirstOrder.Language.StructureClass.HasJointlyUniversalPair`, `PaperLib.FirstOrder.Language.StructureClass.HasUniversalPair`, `PaperLib.FirstOrder.Language.StructureClass.hasUniversalPair_iff`, `PaperLib.FirstOrder.Language.StructureClass.univNumberPair`, `PaperLib.FirstOrder.Language.StructureClass.univNumber`, `PaperLib.FirstOrder.Language.StructureClass.univSpectrum`, `PaperLib.FirstOrder.Language.StructureClass.exists_hasJointlyUniversalPair_of_subset`, `PaperLib.FirstOrder.Language.StructureClass.le_univNumberPair_of_forall_lt_not`
- `PaperLib.FirstOrder.Language.StructureClass.IsUpwardPreserved`, `PaperLib.FirstOrder.Language.StructureClass.IsUpwardPreservedPair`, `PaperLib.FirstOrder.Language.StructureClass.IsUpwardPreservedFormula`, `PaperLib.FirstOrder.Language.StructureClass.isUpwardPreservedFormula_of_isQF`, `PaperLib.FirstOrder.Language.StructureClass.isUpwardPreservedFormula_of_isExistential`, `PaperLib.FirstOrder.Language.StructureClass.isUpwardPreservedFormula_ofTheoryElem`
- `PaperLib.FirstOrder.Language.StructureClass.mem_univSpectrum_ofTheorySub_empty`, `PaperLib.FirstOrder.Language.StructureClass.univNumber_ofTheorySub_empty_eq_one`, `PaperLib.FirstOrder.Language.StructureClass.not_hasUniversalPair_ofTheoryElem_propFlag`, `PaperLib.FirstOrder.Language.StructureClass.univNumber_ofTheoryElem_propFlag_eq_two`

**Sources**: [Shelah 1987](https://doi.org/10.1007/bfb0082243), *Classification of non elementary classes II abstract elementary classes*; [Kojman & Shelah 1992](https://doi.org/10.2307/2275437), *Nonexistence of universal orders in many cardinals*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Džamonja & Shelah 2003](https://doi.org/10.2178/jsl/1052669056), *Universal graphs at the successor of a singular cardinal*


