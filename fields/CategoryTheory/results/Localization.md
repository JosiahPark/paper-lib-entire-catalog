# Localization

Area `PaperLib.CategoryTheory.Localization` of DeepMind's PaperLib: 13 modules, 699 public theorems, 134 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EndCat` | 46 | Endomorphism Categories, Morphism Iteration, and Shift Equivalence |
| `GabrielZismanOreRoof/LeftFractionRoof` | 37 | Gabriel–Zisman Left Calculus of Fractions, Roof Categories, and Finite-Colimit Exactness |
| `Homotopical` | 91 | Homotopical Categories, Two-out-of-Six, and Saturation |
| `LaxSliceHomotopical` | 18 | Homotopical Reflection and Isomorphism Characterization in Lax and Pseudo-Slices |
| `LocalizingClass` | 42 | Localizing Classes and the Constructed Right-Fraction Category |
| `ObjectProperty/Approximation` | 77 | Left and Right Approximations and Functorially Finite Object Properties |
| `ObjectProperty/CoproductClosure` | 20 | Retract-Closed Coproduct Closure of Object Properties |
| `ObjectProperty/Examples` | 27 | Concrete Module and Abelian-Group Examples for Object Properties |
| `ObjectProperty/Orthogonal` | 37 | Single-Object Hom-Orthogonals, Lattice Calculus, and Full-Subcategory Orthogonality |
| `ObjectProperty/WeakTorsionPair` | 145 | Weak Torsion Pairs, Subcategory-Relative Orthogonals, and Additive Closure |
| `PiTorsion` | 55 | Bounded $\pi$-Torsion Serre Classes and $\pi$-Quasi-Isomorphisms |
| `RightRoof` | 67 | Good Right-Localizations and the Right-Roof Groupoid |
| `Szymczak` | 37 | The Szymczak Category, the Franks--Richeson Theorem, and `FinRelCat` |

### Endomorphism Categories, Morphism Iteration, and Shift Equivalence

`PaperLib.CategoryTheory.Localization.EndCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/EndCat.lean) · 46 public theorems · 14 definitions · 414 lines

This module develops the categorical theory of endomorphism pairs (`CategoryTheory.EndCat`), morphism iteration (`CategoryTheory.EndCat.endoPow`), shift equivalence (`CategoryTheory.EndCat.IsShiftEquivalent`), functoriality under arbitrary functors (`CategoryTheory.Functor.mapEndCat`), and concrete `[Nontrivial]` separating witnesses in `EndCat (Type 0)`.

**Main declarations**

- `CategoryTheory.EndCat`, `CategoryTheory.EndCat.Hom`, `CategoryTheory.EndCat.instCategory`, `CategoryTheory.EndCat.forget`, `CategoryTheory.EndCat.endoPow`, `CategoryTheory.EndCat.powHom`, `CategoryTheory.EndCat.toEnd`, `CategoryTheory.EndCat.ofEnd`
- `CategoryTheory.EndCat.IsShiftEquivalent`, `CategoryTheory.EndCat.IsShiftEquivalent.equivalence`, `CategoryTheory.EndCat.isShiftEquivalent_of_iso`, `CategoryTheory.Functor.mapEndCat`, `CategoryTheory.EndCat.IsShiftEquivalent.map`, `CategoryTheory.EndCat.IsShiftEquivalent.iff_of_fullyFaithful`
- `CategoryTheory.boolConstFalseEnd`, `CategoryTheory.punitIdEnd`, `CategoryTheory.boolIdEnd`, `CategoryTheory.isShiftEquivalent_boolConstFalseEnd_punitIdEnd`, `CategoryTheory.isEmpty_iso_boolConstFalseEnd_punitIdEnd`, `CategoryTheory.not_isShiftEquivalent_boolIdEnd_boolConstFalseEnd`

**Literature-linked results**

- *theorem, exact match* — Equivalence-relation properties, functoriality, and reflection along fully faithful functors for categorical shift equivalence of endomorphisms. (7 declarations; Franks & Richeson 2000)
- *theorem, close match* — Categorical separation between isomorphism in End(C) and shift equivalence via constant idempotent endomorphisms. (3 declarations; Szymczak 1996)

**Sources**: [Williams 1973](https://doi.org/10.2307/1970908), *Classification of Subshifts of Finite Type*; [Franks & Richeson 2000](https://doi.org/10.1090/s0002-9947-00-02488-0), *Shift equivalence and the Conley index*; [Szymczak 1996](https://doi.org/10.1016/0040-9383(95)00029-1), *The Conley index and symbolic dynamics*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*


### Gabriel–Zisman Left Calculus of Fractions, Roof Categories, and Finite-Colimit Exactness

`PaperLib.CategoryTheory.Localization.GabrielZismanOreRoof.LeftFractionRoof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/GabrielZismanOreRoof/LeftFractionRoof.lean) · 37 public theorems · 12 definitions · 1,002 lines

This module develops the Gabriel–Zisman theory of left calculi of fractions on an arbitrary category `C`, the cospan roof equivalence relation and roof composition laws, the strict 1-universal and full 2-universal properties of the roof localization category, exact criteria for morphism equality and invertibility (including the two-out-of-six saturation theorem), the filtered colimit presentation of localized Hom-sets in full universe generality, exactness with respect to finite colimits without assuming finite cocompleteness of `C`, and positive and negative sharpness witnesses.

**Main Definitions and Results**

- `CategoryTheory.GaloisFractionJoyal.LeftCalculusOfFractions`: left calculus of fractions on a morphism property `W`.
- `CategoryTheory.GaloisFractionJoyal.leftCalculusOfFractions_iff`: four-axiom Gabriel–Zisman characterization (identities, composition, left Ore square completion, left coequalizing cancellation).
- `CategoryTheory.GaloisFractionJoyal.leftCalculusOfFractions_inverseImage_iff_of_equivalence`: invariance of left calculus of fractions along equivalences of categories.
- `CategoryTheory.GaloisFractionJoyal.leftFractionRel_iff` and `CategoryTheory.GaloisFractionJoyal.leftFractionRel_equivalence`: cospan roof equivalence relation without zigzag explosion.
- `CategoryTheory.GaloisFractionJoyal.idRoof`, `CategoryTheory.GaloisFractionJoyal.leftFraction_comp₀_rel_congr`, and `CategoryTheory.GaloisFractionJoyal.leftFraction_comp₀_assoc`: identity roof, congruence, and associativity of roof composition.
- `CategoryTheory.GaloisFractionJoyal.gabrielZisman_roofCategory_universalProp`: inversion, strict 1-universal property, unique lifting of natural isomorphisms, and full 2-universal equivalence for the roof category.
- `CategoryTheory.GaloisFractionJoyal.gabrielZisman_map_eq_iff`, `CategoryTheory.GaloisFractionJoyal.gabrielZisman_isIso_iff_saturated`, `CategoryTheory.GaloisFractionJoyal.IsLeftTwoOutOfSixSaturated`, and `CategoryTheory.GaloisFractionJoyal.gabrielZisman_isIso_iff_mem_of_twoOutOfSix`: exact equality and two-out-of-six saturation criteria in any localization.
- `CategoryTheory.GaloisFractionJoyal.UnderW`, `CategoryTheory.GaloisFractionJoyal.isFiltered_underW`, `CategoryTheory.GaloisFractionJoyal.homDiagram`, `CategoryTheory.GaloisFractionJoyal.homDiagramCoconeIsColimit`, and `CategoryTheory.GaloisFractionJoyal.homEquivFilteredColimit`: filteredness of `Y ↓ W` and the filtered colimit presentation of localized Hom-sets.
- `CategoryTheory.GaloisFractionJoyal.gabrielZisman_localization_preservesFiniteColimits` and `CategoryTheory.GaloisFractionJoyal.preservesFiniteColimits_of_isLocalization`: Gabriel–Zisman exactness with respect to all finite colimits.
- `CategoryTheory.GaloisFractionJoyal.witness_nat_top_leftCalculusOfFractions`, `CategoryTheory.GaloisFractionJoyal.fin3NonSaturatedW`, `CategoryTheory.GaloisFractionJoyal.witness_fin3_leftCalculusOfFractions`, `CategoryTheory.GaloisFractionJoyal.witness_fin3_zeroToOne_isIso_in_localization`, `CategoryTheory.GaloisFractionJoyal.SpanPoset`, and `CategoryTheory.GaloisFractionJoyal.witness_spanPoset_not_leftCalculusOfFractions`: positive non-vacuity, non-saturated saturation witness, and negative Ore-failure witness.

**Literature-linked results**

- *theorem, exact match* — Gabriel-Zisman universal property of the left-fraction roof category, saturation criterion for inverted morphisms, filteredness of W-coslices, and exactness (preservation of finite colimits) of left-fraction localizations. (8 declarations; Gabriel & Zisman 1967)

**Sources**: [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Homotopical Categories, Two-out-of-Six, and Saturation

`PaperLib.CategoryTheory.Localization.Homotopical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/Homotopical.lean) · 91 public theorems · 9 definitions · 889 lines

Dwyer–Hirschhorn–Kan–Smith (DHKS) theory of homotopical categories, the two-out-of-six property (`CategoryTheory.MorphismProperty.HasTwoOutOfSix`), and saturation of morphism classes with respect to arbitrary functors and categorical localizations (`CategoryTheory.MorphismProperty.IsSaturated`, `CategoryTheory.MorphismProperty.IsLocalizationSaturated`).

**Main declarations**

- `HasTwoOutOfSix`, `hasTwoOutOfSix_iff`, `hasTwoOutOfSix_def`, `twoOutOfSix`, `twoOutOfSix_left`, `twoOutOfSix_mid`, `twoOutOfSix_right`, `twoOutOfSix_comp`: two-out-of-six typeclass and projections.
- `HasTwoOutOfSix.hasTwoOutOfThree`, `isomorphisms_le_of_hasTwoOutOfSix`, `HasTwoOutOfSix.respectsIso`, `HasTwoOutOfSix.of_retract_of_comp_mem`, `HasTwoOutOfSix.of_retract_isIso`, `isomorphisms_hasTwoOutOfSix`, `top_hasTwoOutOfSix`, `bot_hasTwoOutOfSix`, `HasTwoOutOfSix.inverseImage`, `HasTwoOutOfSix.inf`, `HasTwoOutOfSix.sInf`, `HasTwoOutOfSix.iInf`, `HasTwoOutOfSix.prod`, `HasTwoOutOfSix.pi`, `identities_hasTwoOutOfThree`, `identities_hasTwoOutOfSix_iff`: implications and closure.
- `IsHomotopical`, `isHomotopical_iff`, `isHomotopical_def`: DHKS homotopical classes and closure instances (`isomorphisms`, `top`, `op`, `unop`, `inverseImage`, `inf`, `sInf`, `iInf`, `prod`, `pi`).
- `IsSaturated`, `isSaturated_def`, `isSaturated_iff`, `isSaturated_iff_eq_inverseImage_isomorphisms`, `IsLocalizationSaturated`, `isLocalizationSaturated_def`, `isLocalizationSaturated_iff`, `isSaturated_iff_of_isLocalization`, `IsSaturated.isHomotopical`, `IsSaturated.isStableUnderRetracts`, `IsSaturated.of_retract`: saturation API, retract stability, and independence of the choice of localization functor.
- `isSaturated_of_isLocalization_of_jointly_reflects`, `isSaturated_of_isLocalization_of_isSaturated`, `isSaturated_iInf_inverseImage`, `isSaturated_inf_inverseImage`, `isLocalizationSaturated_iInf_inverseImage`, `isLocalizationSaturated_inf_inverseImage`: universal reflection criterion and joint-functor saturation transfer theorems.
- `not_hasTwoOutOfSix_identities_codiscreteBool`, `nontrivialEquivProperty`, `not_hasTwoOutOfSix_nontrivialEquivProperty`, `homotopicalNotRetractClosed`, `not_isStableUnderRetracts_homotopicalNotRetractClosed`, `not_isSaturated_homotopicalNotRetractClosed`, `boolCubeJointPullback`, `isLocalizationSaturated_boolCubeJointPullback`: witnesses separating every level of the hierarchy and exhibiting a strictly intermediate saturated joint pullback.

**Literature-linked results**

- *theorem, exact match* — Implications from 2-out-of-6 to 2-out-of-3 and isomorphism-closure, homotopicality and retract-stability of saturated classes, and strict separation between homotopical and localization-saturated classes. (8 declarations; Dwyer, Hirschhorn, Kan & Smith 2005)

**Sources**: [Dwyer, Hirschhorn, Kan & Smith 2005](https://doi.org/10.1090/surv/113), *Homotopy Limit Functors on Model Categories and Homotopical Categories*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Homotopical Reflection and Isomorphism Characterization in Lax and Pseudo-Slices

`PaperLib.CategoryTheory.Localization.LaxSliceHomotopical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/LaxSliceHomotopical.lean) · 18 public theorems · 5 definitions · 692 lines

This module studies forgetful functors, `1`- and `2`-isomorphism characterizations, local triple lifting, and reflection of two-out-of-six, homotopicality, and retract stability for lax slice and pseudo-slice strict `2`-categories `LaxSlice K X` and `PseudoSlice K X` over an object `X` in a strict `2`-category `K`.

**Main definitions**

- `PaperLib.CategoryTheory.Localization.laxSliceForget`, `PaperLib.CategoryTheory.Localization.pseudoSliceForget`, `PaperLib.CategoryTheory.Localization.pseudoSliceToLaxSlice`, `PaperLib.CategoryTheory.Localization.laxSliceHomForget`, `PaperLib.CategoryTheory.Localization.pseudoSliceHomForget`: forgetful and inclusion functors on `1`-morphisms and hom-categories of `LaxSlice K X` and `PseudoSlice K X`.

**Main results**

- `PaperLib.CategoryTheory.Localization.laxSlice_isIso_iff`, `PaperLib.CategoryTheory.Localization.pseudoSlice_isIso_iff`, `PaperLib.CategoryTheory.Localization.pseudoSlice_forget_reflects_isomorphisms`, `PaperLib.CategoryTheory.Localization.pseudoSliceToLaxSlice_map_isIso_iff`, `PaperLib.CategoryTheory.Localization.laxSlice_twoHom_isIso_iff`, `PaperLib.CategoryTheory.Localization.pseudoSlice_twoHom_isIso_iff`: exact characterizations of `1`-isomorphisms and `2`-isomorphisms in `LaxSlice K X` and `PseudoSlice K X`.
- `PaperLib.CategoryTheory.Localization.laxSlice_lift_triple`, `PaperLib.CategoryTheory.Localization.pseudoSlice_lift_triple`: local lifting of composable triples from `K` into `LaxSlice K X` and `PseudoSlice K X`.
- `PaperLib.CategoryTheory.Localization.laxSlice_forget_reflects_hasTwoOutOfSix`, `PaperLib.CategoryTheory.Localization.pseudoSlice_forget_reflects_hasTwoOutOfSix`, `PaperLib.CategoryTheory.Localization.laxSlice_forget_reflects_hasTwoOutOfSix_of_unique`, `PaperLib.CategoryTheory.Localization.laxSlice_forget_reflects_isHomotopical`, `PaperLib.CategoryTheory.Localization.laxSlice_forget_reflects_isStableUnderRetracts`, `PaperLib.CategoryTheory.Localization.laxSlice_invertibleTri_containsIdentities_and_comp`: reflection of `HasTwoOutOfSix`, `IsHomotopical`, and `IsStableUnderRetracts` from `LaxSlice K X` and `PseudoSlice K X` to `K`, and closure of invertible-triangle morphisms under identities and composition.
- `PaperLib.CategoryTheory.Localization.retracts_eq_self_of_isSaturated`, `PaperLib.CategoryTheory.Localization.laxSlice_oneIso_strict_separation`: idempotence of retract closure for saturated morphism classes and strict separation between underlying `1`-isomorphisms and lax-slice isomorphisms in `Cat`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural properties for lax and pseudo slice forgetful functors, two-out-of-six reflection, homotopical structures, and retract saturation. (15 declarations; Riehl & Verity 2022; Dwyer, Hirschhorn, Kan & Smith 2005; Kashiwara & Schapira 2006; Quillen 1967)
- *theorem, close match* — Proved theorems and structural properties for lax and pseudo slice forgetful functors, two-out-of-six reflection, homotopical structures, and retract saturation. (9 declarations; Riehl & Verity 2022; Dwyer, Hirschhorn, Kan & Smith 2005; Kashiwara & Schapira 2006; Quillen 1967)

**Sources**: [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*; [Dwyer, Hirschhorn, Kan & Smith 2005](https://doi.org/10.1090/surv/113), *Homotopy Limit Functors on Model Categories and Homotopical Categories*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Riehl 2017, *Category theory in context*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical Algebra*


### Localizing Classes and the Constructed Right-Fraction Category

`PaperLib.CategoryTheory.Localization.LocalizingClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/LocalizingClass.lean) · 42 public theorems · 16 definitions · 844 lines

This module develops two-sided localizing classes (`CategoryTheory.MorphismProperty.IsLocalizingClass`) in the sense of Gabriel–Zisman, Verdier, and Krause, establishes their equivalence with simultaneous left and right Gabriel–Zisman calculi of fractions, provides canonical instances across isomorphism, triangulated, Serre-quotient, and homotopy-category localizations, constructs the explicit right-fraction localized category (`CategoryTheory.MorphismProperty.RightFraction.Localization`) for any morphism property admitting a right calculus of fractions, and establishes concrete positive and sharpness witnesses on $(\mathbb{N}, \le)$ and `PaperLib.CategoryTheory.CospanPoset`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `CategoryTheory.MorphismProperty.IsLocalizingClass`: typeclass for two-sided localizing classes (multiplicative systems satisfying both left and right Ore square-completion and two-sided cancellation).
- `CategoryTheory.MorphismProperty.RightFraction.comp₀`, `CategoryTheory.MorphismProperty.RightFraction.comp`: explicit composition of right fractions along a completing roof.
- `CategoryTheory.MorphismProperty.RightFraction.Localization`, `CategoryTheory.MorphismProperty.RightFraction.Localization.Hom`, `CategoryTheory.MorphismProperty.RightFraction.Localization.instCategory`, `CategoryTheory.MorphismProperty.RightFraction.Localization.Q`, `CategoryTheory.MorphismProperty.RightFraction.Localization.Qinv`, `CategoryTheory.MorphismProperty.RightFraction.Localization.Qiso`: constructed right-fraction localized category $\mathcal{C}_{\mathrm{rf}}[W^{-1}]$, canonical localization functor, and formal inverses.

**Main results**

- `CategoryTheory.MorphismProperty.isLocalizingClass_iff`, `CategoryTheory.MorphismProperty.isLocalizingClass_iff_hasCalculusOfFractions`, `CategoryTheory.MorphismProperty.IsLocalizingClass.exists_precomp_iff_exists_postcomp`: fieldwise characterization, equivalence with simultaneous left and right Gabriel–Zisman calculi of fractions, and two-sided equalizer/coequalizer cancellation.
- `CategoryTheory.MorphismProperty.isLocalizingClass_op_iff`, `CategoryTheory.MorphismProperty.isLocalizingClass_unop_iff`, `CategoryTheory.MorphismProperty.instIsLocalizingClassIsomorphisms`, `CategoryTheory.MorphismProperty.instIsLocalizingClassTrW`, `CategoryTheory.MorphismProperty.instIsLocalizingClassIsoModSerre`, `CategoryTheory.MorphismProperty.instIsLocalizingClassHomotopyCategoryQuasiIso`: opposite-category permanence and canonical instances for isomorphisms, Verdier cones in triangulated subcategories, Serre classes in abelian categories, and quasi-isomorphisms in the homotopy category of cochain complexes.
- `CategoryTheory.MorphismProperty.RightFraction.rightFractionRel_iff_exists_roof`, `CategoryTheory.MorphismProperty.RightFraction.comp₀_rel`, `CategoryTheory.MorphismProperty.RightFraction.map_comp_map_eq_map`, `CategoryTheory.MorphismProperty.RightFraction.Localization.strictUniversalPropertyFixedTarget`, `CategoryTheory.MorphismProperty.RightFraction.Localization.existsUnique_lift`, `CategoryTheory.MorphismProperty.RightFraction.Localization.instIsLocalizationQ`: four-triangle common-refinement characterization, well-definedness of right-fraction composition, strict universal property, and `Functor.IsLocalization` instance for `Q W`.
- `CategoryTheory.MorphismProperty.instHasLeftCalculusOfFractionsTop`, `CategoryTheory.MorphismProperty.isLocalizingClass_top_of_isWellCofiltered_of_isWellFiltered`, `CategoryTheory.MorphismProperty.isLocalizingClass_top_nat`, `CategoryTheory.MorphismProperty.not_isIso_homOfLE_nat_zero_one`, `CategoryTheory.MorphismProperty.hasLeftCalculusOfFractions_top_cospanPoset`, `CategoryTheory.MorphismProperty.not_hasRightCalculusOfFractions_top_cospanPoset`, `CategoryTheory.MorphismProperty.not_isLocalizingClass_top_cospanPoset`: well-(co)filtered criteria, positive non-isomorphism witness on $(\mathbb{N}, \le)$, and one-sided sharpness witness on `PaperLib.CategoryTheory.CospanPoset`.

**Literature-linked results**

- *theorem, exact match* — Self-duality of two-sided localizing classes, universal property of right-fraction localization, and separation between one-sided and two-sided calculi of fractions. (6 declarations; Gabriel & Zisman 1967)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*


### Left and Right Approximations and Functorially Finite Object Properties

`PaperLib.CategoryTheory.Localization.ObjectProperty.Approximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/ObjectProperty/Approximation.lean) · 77 public theorems · 11 definitions · 757 lines

This module develops Auslander–Smalø's theory of right and left $\mathcal{P}$-approximations (also known as $\mathcal{P}$-precovers and $\mathcal{P}$-preenvelopes) and contravariantly finite, covariantly finite, and functorially finite object properties in an arbitrary category.

**Main declarations**

- `PaperLib.CategoryTheory.ObjectProperty.IsRightApproximation`, `IsRightApproximation.lift`: right $\mathcal{P}$-approximation predicate on $f : A \to X$ and chosen factorization morphism.
- `PaperLib.CategoryTheory.ObjectProperty.IsLeftApproximation`, `IsLeftApproximation.desc`: left $\mathcal{P}$-approximation predicate on $f : X \to B$ and chosen factorization morphism.
- `PaperLib.CategoryTheory.ObjectProperty.IsContravariantlyFinite`, `rightApproximationObj`, `rightApproximationMor`: contravariant finiteness typeclass and chosen right approximations.
- `PaperLib.CategoryTheory.ObjectProperty.IsCovariantlyFinite`, `leftApproximationObj`, `leftApproximationMor`: covariant finiteness typeclass and chosen left approximations.
- `PaperLib.CategoryTheory.ObjectProperty.IsFunctoriallyFinite`: functorial finiteness typeclass combining contravariant and covariant finiteness.

**Literature-linked results**

- *theorem, close match* — Opposite-category duality between contravariant and covariant finiteness and shift invariance of functorially finite subcategories. (3 declarations; Auslander & Smalø 1980; Auslander & Reiten 1991)

**Sources**: [Auslander & Smalø 1980](https://doi.org/10.1016/0021-8693(80)90113-1), *Preprojective modules over Artin algebras*; [Auslander & Reiten 1991](https://doi.org/10.1016/0001-8708(91)90037-8), *Applications of contravariantly finite subcategories*; [Enochs 1981](https://doi.org/10.1007/bf02760849), *Injective and flat covers, envelopes and resolvents*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Retract-Closed Coproduct Closure of Object Properties

`PaperLib.CategoryTheory.Localization.ObjectProperty.CoproductClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/ObjectProperty/CoproductClosure.lean) · 20 public theorems · 4 definitions · 464 lines

This module develops the theory of the retract-closed `Type w`-coproduct closure `coproductClosure.{w} D` of an object property `D : ObjectProperty C` (often written $\mathrm{Add}_w(\mathcal{D})$ or $\mathrm{Add}(\mathcal{D})$): objects isomorphic to a retract (and, in weakly idempotent complete additive categories, a direct summand) of a `Type w`-indexed coproduct of objects in `D`.

**Main declarations**

- `PaperLib.CategoryTheory.ObjectProperty.coproductClosure`, `coproductClosure_def`, `coproductClosure_iff`, `le_coproductClosure`, `coproductClosure_mono`, `coproduct_mem_coproductClosure`, `instIsStableUnderRetractsCoproductClosure`, `instContainsZeroCoproductClosure`, `coproductClosure_singleton_iff`, `coproductClosure_singleton_iff_hasCoproduct`: definition and basic closure properties.
- `PaperLib.CategoryTheory.ObjectProperty.isClosedUnderColimitsOfShape_discrete_coproductClosure`, `coproductClosure_le_iff`, `coproductClosure_idem`, `coproductClosure_eq_self`, `coproductClosure_eq_retractClosure_colimitsClosure`: closure under `Type w`-coproducts and universal property comparing with `colimitsClosure` and `retractClosure`.
- `PaperLib.CategoryTheory.ObjectProperty.coproductClosure_iff_exists_biprod_iso`, `coproductClosure_singleton_iff_exists_biprod_iso`: direct summand complement characterization in weakly idempotent complete preadditive categories.
- `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_coproductClosure`, `addClosure_le_coproductClosure`, `coproductClosure_le_of_ulift`: invariance of right Hom-orthogonals, inclusion of finite additive closure `addClosure`, and universe lifting.
- `PaperLib.CategoryTheory.ObjectProperty.isRightApproximation_evalSigmaDesc`, `isContravariantlyFinite_coproductClosure_singleton`: universal right-approximation property of the coproduct evaluation morphism `evalSigmaDesc Q M` and contravariant finiteness of `coproductClosure.{v} (singleton Q)`.
- `PaperLib.CategoryTheory.ObjectProperty.exists_nontrivial_coproductClosure`: strict separation witness `D < addClosure D < coproductClosure.{0} D < ⊤` in `ModuleCat.{0} ℤ`.

**Literature-linked results**

- *theorem, exact match* — Hom-orthogonal invariance under coproduct closure and contravariant finiteness of Add(M) via the canonical evaluation morphism ∐_{f : M ⟶ X} M ⟶ X. (3 declarations; Auslander & Reiten 1991; Beligiannis & Reiten 2007)

**Sources**: [Auslander & Reiten 1991](https://doi.org/10.1016/0001-8708(91)90037-8), *Applications of contravariantly finite subcategories*; [Beligiannis & Reiten 2007](https://doi.org/10.1090/memo/0883), *Homological and homotopical aspects of torsion theories*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*


### Concrete Module and Abelian-Group Examples for Object Properties

`PaperLib.CategoryTheory.Localization.ObjectProperty.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/ObjectProperty/Examples.lean) · 27 public theorems · 4 definitions · 441 lines

This module provides concrete module-theoretic and abelian-group examples and counterexamples for right and left approximations, contravariant, covariant, and functorial finiteness, and single-object Hom-orthogonal classes:

- In `ModuleCat.{0} (ZMod 4)` ($\mathrm{Mod}(\mathbb{Z}/4\mathbb{Z})$), the proper, nonzero class `PaperLib.CategoryTheory.Localization.twoTorsionModZMod4` of `2`-torsion modules admits universal right approximations via the kernel inclusion `twoTorsionKerSubmodule X ↪ X` and universal left approximations via the quotient projection `X ↠ X ⧸ twoTorsionRangeSubmodule X` for every `X`, and is therefore functorially finite, whereas the zero morphisms into and out of `ℤ/4ℤ` fail to be right or left approximations despite having `2`-torsion source and target.
- In `ModuleCat.{0} (ZMod 4)`, the class `PaperLib.CategoryTheory.Localization.finiteModZMod4` of finite `ℤ/4ℤ`-modules contains nonzero modules (`ℤ/4ℤ`), yet is neither contravariantly finite nor covariantly finite (and hence not functorially finite), witnessed on the countable product `ℕ → ZMod 4`.
- In `AddCommGrpCat.{0}` ($\mathrm{Ab}$), `ℤ` belongs to `rightOrthogonalObj (ZMod 2)` and `ZMod 2` belongs to `leftOrthogonalObj ℤ`, whereas `ℤ` belongs neither to `rightOrthogonalObj ℤ` nor to `leftOrthogonalObj ℤ`.

**Main definitions**

- `PaperLib.CategoryTheory.Localization.twoTorsionModZMod4`, `PaperLib.CategoryTheory.Localization.twoTorsionKerSubmodule`, `PaperLib.CategoryTheory.Localization.twoTorsionRangeSubmodule`: the `2`-torsion object property on `ModuleCat.{0} (ZMod 4)` together with the kernel submodule `ker(2 • id_X)` and image submodule `range(2 • id_X)`.
- `PaperLib.CategoryTheory.Localization.finiteModZMod4`: the object property of finite `ℤ/4ℤ`-modules in `ModuleCat.{0} (ZMod 4)`.

**Main results**

- `PaperLib.CategoryTheory.Localization.twoTorsionModZMod4_kerSubmodule`, `PaperLib.CategoryTheory.Localization.twoTorsionModZMod4_quotient_rangeSubmodule`, `PaperLib.CategoryTheory.Localization.not_twoTorsionModZMod4_self`, `PaperLib.CategoryTheory.Localization.not_isZero_twoTorsionKerSubmodule_zmod4`, `PaperLib.CategoryTheory.Localization.nontrivial_moduleCat_zmod4`: structural properties of the `2`-torsion class and nontriviality of `ModuleCat.{0} (ZMod 4)`.
- `PaperLib.CategoryTheory.Localization.isRightApproximation_twoTorsionKerSubmodule_subtype`, `PaperLib.CategoryTheory.Localization.isLeftApproximation_twoTorsionRangeSubmodule_mkQ`, `PaperLib.CategoryTheory.Localization.isContravariantlyFinite_twoTorsionModZMod4`, `PaperLib.CategoryTheory.Localization.isCovariantlyFinite_twoTorsionModZMod4`, `PaperLib.CategoryTheory.Localization.isFunctoriallyFinite_twoTorsionModZMod4`: universal right and left `2`-torsion approximations for every `ℤ/4ℤ`-module `X` and functorial finiteness of `twoTorsionModZMod4`.
- `PaperLib.CategoryTheory.Localization.not_isRightApproximation_zero_twoTorsion_zmod4`, `PaperLib.CategoryTheory.Localization.not_isLeftApproximation_zero_twoTorsion_zmod4`, `PaperLib.CategoryTheory.Localization.finiteModZMod4_self`, `PaperLib.CategoryTheory.Localization.not_isContravariantlyFinite_finiteModZMod4`, `PaperLib.CategoryTheory.Localization.not_isCovariantlyFinite_finiteModZMod4`, `PaperLib.CategoryTheory.Localization.not_isFunctoriallyFinite_finiteModZMod4`: failure of zero morphisms on `ℤ/4ℤ` to form `2`-torsion approximations and failure of `finiteModZMod4` to be contravariantly, covariantly, or functorially finite.
- `PaperLib.CategoryTheory.Localization.nontrivial_addCommGrpCat`, `PaperLib.CategoryTheory.Localization.rightOrthogonalObj_zmod2_int`, `PaperLib.CategoryTheory.Localization.leftOrthogonalObj_int_zmod2`, `PaperLib.CategoryTheory.Localization.not_rightOrthogonalObj_int_self`, `PaperLib.CategoryTheory.Localization.not_leftOrthogonalObj_int_self`: concrete Hom-orthogonality and non-orthogonality relations between `ℤ/2ℤ` and `ℤ` in `AddCommGrpCat.{0}`.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Single-Object Hom-Orthogonals, Lattice Calculus, and Full-Subcategory Orthogonality

`PaperLib.CategoryTheory.Localization.ObjectProperty.Orthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/ObjectProperty/Orthogonal.lean) · 37 public theorems · 2 definitions · 400 lines

This module extends the theory of Hom-orthogonal object properties `P.rightOrthogonal` ($\mathcal{P}^\perp$) and `P.leftOrthogonal` (${}^\perp\mathcal{P}$) in categories with zero morphisms. Building on Mathlib's Galois connection `gc_rightOrthogonal_leftOrthogonal` and limit/colimit closure instances alongside TauCeti's retract-stability infrastructure, we establish:

- retract stability of quotient-closed object properties (`isStableUnderRetracts_of_isClosedUnderQuotients`), completing the dual to subobject-closed retract stability so that both `P.rightOrthogonal` and `P.leftOrthogonal` inherit `IsStableUnderRetracts` automatically;
- compatibility of full-subcategory strict image `P.strictMap X.ι` and inverse image along `X.ι` with intrinsic Hom-orthogonals in `X.FullSubcategory`;
- lattice join identities (`⊥`, binary `⊔`, indexed `⨆`) and invariance of Hom-orthogonals under `isoClosure` and `retractClosure`;
- single-object Hom-orthogonal classes `rightOrthogonalObj M` ($M^\perp$) and `leftOrthogonalObj M` (${}^\perp M$), opposite-category duality, double-orthogonal self-membership, triple-orthogonal stabilization, categorical closure instances, and zero-object and nontrivial-endomorphism behavior.

**Main declarations**

- `PaperLib.CategoryTheory.ObjectProperty.isStableUnderRetracts_of_isClosedUnderQuotients`: every quotient-closed object property is stable under retracts.
- `PaperLib.CategoryTheory.ObjectProperty.inverseImage_ι_strictMap_ι`, `PaperLib.CategoryTheory.ObjectProperty.strictMap_ι_inverseImage_ι_eq_inf`, `PaperLib.CategoryTheory.ObjectProperty.strictMap_ι_inverseImage_ι`, `PaperLib.CategoryTheory.ObjectProperty.strictMap_ι_le`, `PaperLib.CategoryTheory.ObjectProperty.inverseImage_ι_rightOrthogonal_strictMap_ι`, `PaperLib.CategoryTheory.ObjectProperty.inverseImage_ι_leftOrthogonal_strictMap_ι`: strict image and inverse image along full-subcategory inclusions and compatibility with `rightOrthogonal` and `leftOrthogonal`.
- `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_bot`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_bot`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_sup`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_sup`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_iSup`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_iSup`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_isoClosure`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_isoClosure`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_retractClosure`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_retractClosure`: lattice join and isomorphism/retract closure identities for Hom-orthogonals.
- `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonalObj`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonalObj`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonalObj_iff`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonalObj_iff`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonalObj_iff_rightOrthogonalObj`, `PaperLib.CategoryTheory.ObjectProperty.le_rightOrthogonalObj_iff`, `PaperLib.CategoryTheory.ObjectProperty.le_leftOrthogonalObj_iff`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonalObj_op`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonalObj_op`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonalObj_unop`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonalObj_unop`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_rightOrthogonalObj_self`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_leftOrthogonalObj_self`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_leftOrthogonal_rightOrthogonalObj`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_rightOrthogonal_leftOrthogonalObj`: single-object Hom-orthogonal classes $M^\perp$ and ${}^\perp M$, order characterizations, opposite-category duality, double-orthogonal self-membership, and triple-orthogonal stabilization.

**Literature-linked results**

- *theorem, close match* — Lattice anti-homomorphism laws for Hom-orthogonals and retract stability of quotient-closed object classes. (3 declarations; Dickson 1966; Stenström 1975)

**Sources**: [Dickson 1966](https://doi.org/10.1090/s0002-9947-1966-0191935-0), *A torsion theory for Abelian categories*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Weak Torsion Pairs, Subcategory-Relative Orthogonals, and Additive Closure

`PaperLib.CategoryTheory.Localization.ObjectProperty.WeakTorsionPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/ObjectProperty/WeakTorsionPair.lean) · 145 public theorems · 18 definitions · 1,054 lines

Weak torsion pairs in categories with zero morphisms, generalizing `CategoryTheory.Abelian.TorsionTheory` beyond abelian categories and extending `PaperLib.CategoryTheory.Localization.ObjectProperty.Orthogonal` and `TauCeti.additiveClosure`.

**Main declarations**

- `PaperLib.CategoryTheory.IsPseudoKernel`, `PaperLib.CategoryTheory.IsPseudoCokernel`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_of_isPseudoKernel`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_of_isPseudoCokernel`.
- `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_biprod_iff`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_biprod_iff`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_biproduct_iff`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_biproduct_iff`.
- `PaperLib.CategoryTheory.ObjectProperty.IsWeakTorsionPair`, `PaperLib.CategoryTheory.ObjectProperty.weakTorsionPairs`, `PaperLib.CategoryTheory.ObjectProperty.torsion_part_weakTorsionPair_tfae`, `PaperLib.CategoryTheory.ObjectProperty.torsionfree_part_weakTorsionPair_tfae`, `PaperLib.CategoryTheory.ObjectProperty.isWeakTorsionPair_iff_torsionTheory`.
- `PaperLib.CategoryTheory.ObjectProperty.pairInter`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonalIn`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonalIn`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonalIn_rightOrthogonal_leftOrthogonalIn`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonalIn_leftOrthogonal_rightOrthogonalIn`, `PaperLib.CategoryTheory.ObjectProperty.IsWeakTorsionPairIn`, `PaperLib.CategoryTheory.ObjectProperty.weakTorsionPairsIn`, `PaperLib.CategoryTheory.ObjectProperty.weakTorsionPairsInEquivFullSubcategory`.
- `PaperLib.CategoryTheory.ObjectProperty.weakTorsionPairLeft`, `PaperLib.CategoryTheory.ObjectProperty.weakTorsionPairRight`, `PaperLib.CategoryTheory.ObjectProperty.weakTorsionPairLeftIn`, `PaperLib.CategoryTheory.ObjectProperty.weakTorsionPairRightIn`, `PaperLib.CategoryTheory.ObjectProperty.pairInter_weakTorsionPairLeftIn_eq_self_of_le`, `PaperLib.CategoryTheory.ObjectProperty.pairInter_weakTorsionPairRightIn_eq_self_of_le`, `PaperLib.CategoryTheory.ObjectProperty.exists_mem_weakTorsionPairs_pairInter_eq`.
- `PaperLib.CategoryTheory.ObjectProperty.addClosure`, `PaperLib.CategoryTheory.ObjectProperty.addClosure_le_iff`, `PaperLib.CategoryTheory.ObjectProperty.addClosure_singleton_eq_additiveClosure`, `PaperLib.CategoryTheory.ObjectProperty.rightOrthogonal_addClosure`, `PaperLib.CategoryTheory.ObjectProperty.leftOrthogonal_addClosure`.
- `PaperLib.CategoryTheory.ObjectProperty.exists_nontrivial_isPseudoKernel_and_not`, `PaperLib.CategoryTheory.ObjectProperty.exists_nontrivial_isWeakTorsionPairIn`, `PaperLib.CategoryTheory.ObjectProperty.exists_nontrivial_not_isWeakTorsionPairIn`, `PaperLib.CategoryTheory.ObjectProperty.exists_nontrivial_addClosure`.

**Literature-linked results**

- *theorem, close match* — Orthogonality and approximation characterizations of torsion/weak torsion pairs and recovery of classical Dickson torsion theories in abelian categories. (5 declarations; Dickson 1966; Beligiannis & Reiten 2007; Iyama & Yoshino 2008)

**Sources**: [Dickson 1966](https://doi.org/10.1090/s0002-9947-1966-0191935-0), *A torsion theory for Abelian categories*; [Beligiannis & Reiten 2007](https://doi.org/10.1090/memo/0883), *Homological and homotopical aspects of torsion theories*; [Iyama & Yoshino 2008](https://doi.org/10.1007/s00222-007-0096-4), *Mutation in triangulated categories and rigid Cohen-Macaulay modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*


### Bounded $\pi$-Torsion Serre Classes and $\pi$-Quasi-Isomorphisms

`PaperLib.CategoryTheory.Localization.PiTorsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/PiTorsion.lean) · 55 public theorems · 5 definitions · 733 lines

This module develops bounded $\pi$-torsion morphisms and objects in universe-polymorphic $R$-linear categories over a commutative ring $R$, proves that bounded $\pi$-torsion objects form a Serre class (`CategoryTheory.ObjectProperty.IsSerreClass`) in $R$-linear abelian categories, bridges categorical $\pi$-torsion with Mathlib's `Submodule.torsion'` and `Module.IsTorsionBy` and TauCeti's `AddCommGrpCat.isKilledBySomePower`, establishes the multiplicative structure and sharp kernel–cokernel characterization of $\pi$-quasi-isomorphisms (`PaperLib.CategoryTheory.Localization.isPiQuasiIso_iff_isoModSerre`), and provides concrete `[Nontrivial]` separation examples over $\mathbb{Z}$ and $\mathbb{Z}/4\mathbb{Z}$.

**Main definitions**

- `PaperLib.CategoryTheory.Localization.IsPiTorsionHom`, `PaperLib.CategoryTheory.Localization.IsPiTorsionObj`, `PaperLib.CategoryTheory.Localization.piTorsionObj`: bounded $\pi$-torsion morphisms and objects in an $R$-linear preadditive category and their `ObjectProperty`.
- `PaperLib.CategoryTheory.Localization.IsPiQuasiIso`, `PaperLib.CategoryTheory.Localization.piQuasiIso`: $\pi$-quasi-isomorphisms (morphisms admitting a two-sided $\pi^n$-quasi-inverse) and their `MorphismProperty`.

**Main results**

- `PaperLib.CategoryTheory.Localization.comp_self_eq_zero_of_isLimit_kernelFork`: vanishing $h \circ h = 0$ of an endomorphism $h : B \to B$ annihilating the kernel and quotient of a kernel fork.
- `PaperLib.CategoryTheory.Localization.isPiTorsionObj_middle_iff`, `PaperLib.CategoryTheory.Localization.instIsSerreClassPiTorsionObj`: closure of bounded $\pi$-torsion objects under subobjects, quotients, and extensions, and the `IsSerreClass` instance in any $R$-linear abelian category.
- `PaperLib.CategoryTheory.Localization.isPiTorsionHom_moduleCat_iff`, `PaperLib.CategoryTheory.Localization.isPiTorsionObj_moduleCat_iff`, `PaperLib.CategoryTheory.Localization.isPiTorsionObj_addCommGrpCat_iff`, `PaperLib.CategoryTheory.Localization.isPiTorsionObj_addCommGrpCat_int_iff`, `PaperLib.CategoryTheory.Localization.isPiTorsionObj_addCommGrpCat_natAbs_iff`: bridges to `Submodule.torsion'`, `Module.IsTorsionBy`, and `AddCommGrpCat.isKilledBySomePower`.
- `PaperLib.CategoryTheory.Localization.instIsMultiplicativePiQuasiIso`, `PaperLib.CategoryTheory.Localization.isPiQuasiIso_iff_isoModSerre`, `PaperLib.CategoryTheory.Localization.piQuasiIso_eq_isoModSerre`: multiplicative closure of $\pi$-quasi-isomorphisms and equivalence with `(piTorsionObj π C).isoModSerre` in $R$-linear abelian categories.
- `PaperLib.CategoryTheory.Localization.isPiTorsionObj_moduleCat_int_zmod4`, `PaperLib.CategoryTheory.Localization.not_isPiTorsionObj_moduleCat_int`, `PaperLib.CategoryTheory.Localization.isPiQuasiIso_two_smul_id_moduleCat_int`, `PaperLib.CategoryTheory.Localization.not_isIso_two_smul_id_moduleCat_int`, `PaperLib.CategoryTheory.Localization.not_isPiQuasiIso_zero_moduleCat_int`, `PaperLib.CategoryTheory.Localization.isPiTorsionObj_moduleCat_zmod4`, `PaperLib.CategoryTheory.Localization.not_isPiTorsionObj_zmod4_one`: concrete separation examples over $\mathbb{Z}$ and $\mathbb{Z}/4\mathbb{Z}$.

**Sources**: [Serre 1953](https://doi.org/10.2307/1969789), *Groupes d'homotopie et classes de groupes abéliens*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Good Right-Localizations and the Right-Roof Groupoid

`PaperLib.CategoryTheory.Localization.RightRoof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/RightRoof.lean) · 67 public theorems · 14 definitions · 1,032 lines

This module develops good right-localizations $(\mathcal{C}, \mathcal{D})$, unique functor extension across a good right-localization, bridges to categorical localization at `⊤ : MorphismProperty C` and Gabriel–Zisman right calculus of fractions, and the canonical right-roof localization groupoid $\mathcal{C}^\sharp$ (`CategoryTheory.RightRoofCat`), all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.HasRoofDecomposition`: right-roof decomposition property for a functor `I : C ⥤ D`.
- `CategoryTheory.IsGoodRightLocalization`: typeclass packaging a faithful, object-bijective functor `I : C ⥤ D` into a groupoid with right-roof decompositions.
- `CategoryTheory.extendHom`, `CategoryTheory.objPreimage`, `CategoryTheory.extendFunctor`: unique morphism and functor extension across a good right-localization.
- `CategoryTheory.IsGoodRightLocalization.strictUniversalPropertyFixedTarget`: strict universal property of categorical localization at `⊤ : MorphismProperty C`.
- `CategoryTheory.RightRoofCat`, `CategoryTheory.RightRoof`, `CategoryTheory.RightRoof.Rel`, `CategoryTheory.RightRoof.comp`, `CategoryTheory.RightRoof.equivRightFraction`, `CategoryTheory.RightRoofCat.inclusion`: the canonical right-roof localization groupoid $\mathcal{C}^\sharp$, common-refinement equivalence, composition of right roofs, comparison with `MorphismProperty.RightFraction`, and inclusion functor $\iota : \mathcal{C} \to \mathcal{C}^\sharp$.

**Main results**

- `CategoryTheory.IsGoodRightLocalization.isRelativelyThin`, `CategoryTheory.IsGoodRightLocalization.hasCommonRoof`, `CategoryTheory.IsGoodRightLocalization.isWellCofiltered`, `CategoryTheory.IsGoodRightLocalization.isRelativelyCothin`: every source category of a good right-localization is well-cofiltered and relatively cothin.
- `CategoryTheory.comp_extendFunctor`, `CategoryTheory.extendFunctor_unique`, `CategoryTheory.existsUnique_extendFunctor`, `CategoryTheory.isIso_extendFunctor_map`: existence and uniqueness of extensions of morphism-inverting functors across a good right-localization.
- `CategoryTheory.IsGoodRightLocalization.isLocalization_top`, `CategoryTheory.instHasRightCalculusOfFractionsTop`: universal localization at `⊤ : MorphismProperty C` and Gabriel–Zisman right calculus of fractions for well-cofiltered categories.
- `CategoryTheory.RightRoof.rel_iff_rightFractionRel`, `CategoryTheory.instIsGroupoidRightRoofCat`, `CategoryTheory.RightRoofCat.isGroupoid`, `CategoryTheory.RightRoofCat.isGoodRightLocalization`, `CategoryTheory.RightRoofCat.isGoodRightLocalization_of_isRelativelyCothin`, `CategoryTheory.RightRoofCat.isLocalization_inclusion`, `CategoryTheory.isGoodRightLocalization_nat`: groupoid and universal-localization theorems for $\mathcal{C}^\sharp$, together with the concrete non-discrete $\mathbb{N} \to \mathbb{N}^\sharp$ witness.

**Literature-linked results**

- *theorem, close match* — Universal groupoid-localization property of right-roof categories when inverting all morphisms of a category admitting a right calculus of fractions. (5 declarations; Gabriel & Zisman 1967)

**Sources**: [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### The Szymczak Category, the Franks--Richeson Theorem, and `FinRelCat`

`PaperLib.CategoryTheory.Localization.Szymczak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Localization/Szymczak.lean) · 37 public theorems · 20 definitions · 617 lines

This module constructs the Szymczak localization category (`CategoryTheory.SzymCat`) and functor (`CategoryTheory.szymFunctor`) over an arbitrary category `C`, proves the Franks--Richeson isomorphism characterization of shift equivalence (`CategoryTheory.SzymCat.isShiftEquivalent_iff_nonempty_iso`), defines the category of finite sets and binary relations (`CategoryTheory.FinRelCat`), and exhibits `[Nontrivial]` separating witnesses in `SzymCat (Type 0)` and `EndCat FinRelCat.{0}`.

**Main definitions**

- `CategoryTheory.SzymRel`, `CategoryTheory.szymSetoid`: the Szymczak equivalence relation on `(X ⟶ Y) × ℕ` and its induced `Setoid`.
- `CategoryTheory.SzymCat`, `CategoryTheory.SzymCat.Hom`, `CategoryTheory.SzymCat.compHom`, `CategoryTheory.SzymCat.instCategory`, `CategoryTheory.SzymCat.mk`: the Szymczak localization category `SzymCat C` of `EndCat C`.
- `CategoryTheory.szymFunctor`, `CategoryTheory.SzymCat.powHomIso`, `CategoryTheory.Functor.mapSzymCat`: the canonical localization functor `EndCat C ⥤ SzymCat C`, explicit inverses for `X.powHom m`, and functoriality in `C`.
- `CategoryTheory.SzymCat.isoOfShiftEquivalent`, `CategoryTheory.SzymCat.isoOfEndCatIso`: constructions of isomorphisms in `SzymCat C` from shift equivalences or `EndCat C` isomorphisms.
- `CategoryTheory.FinRelCat`, `CategoryTheory.FinRelCat.of`, `CategoryTheory.FinRelCat.homMk`, `CategoryTheory.FinRelCat.graphIso`, `CategoryTheory.FinRelCat.finTypeToFinRel`: the full subcategory of `RelCat` spanned by `Finite` types and its graph embedding from finite types.
- `CategoryTheory.boolConstFalseRelEnd`, `CategoryTheory.punitIdRelEnd`, `CategoryTheory.boolIdRelEnd`: explicit objects of `EndCat FinRelCat.{0}`.

**Main results**

- `CategoryTheory.szymRel_iff_left`, `CategoryTheory.szymRel_equivalence`, `CategoryTheory.szymRel_comp`: left-action characterization, equivalence, and composition congruence for `SzymRel`.
- `CategoryTheory.SzymCat.exists_rep`, `CategoryTheory.SzymCat.mk_powHom_eq_id`, `CategoryTheory.SzymCat.mk_powHom_comp_add`, `CategoryTheory.SzymCat.mk_comp_powHom_add`, `CategoryTheory.Functor.szymFunctor_comp_mapSzymCat`: quotient calculus in `SzymCat C`.
- `CategoryTheory.EndCat.IsShiftEquivalent.nonempty_szymIso`, `CategoryTheory.EndCat.IsShiftEquivalent.of_mk_inverse`, `CategoryTheory.EndCat.IsShiftEquivalent.of_szymIso`, `CategoryTheory.SzymCat.isShiftEquivalent_iff_nonempty_iso`: the Franks--Richeson theorem characterizing shift equivalence in `EndCat C` as isomorphism in `SzymCat C`.
- `CategoryTheory.FinRelCat.finite_obj`, `CategoryTheory.FinRelCat.iso_iff_exists_equiv`, `CategoryTheory.FinRelCat.nonempty_iso_iff_nonempty_equiv`, `CategoryTheory.FinRelCat.instFaithfulFinTypeToFinRel`: isomorphism classification in `FinRelCat` and faithfulness of `finTypeToFinRel`.
- `CategoryTheory.nonempty_szymIso_boolConstFalseEnd_punitIdEnd`, `CategoryTheory.isEmpty_szymIso_boolIdEnd_boolConstFalseEnd`, `CategoryTheory.isShiftEquivalent_boolConstFalseRelEnd_punitIdRelEnd`, `CategoryTheory.isEmpty_iso_boolConstFalseRelEnd_punitIdRelEnd`, `CategoryTheory.not_isShiftEquivalent_boolIdRelEnd_boolConstFalseRelEnd`: separating witnesses in `SzymCat (Type 0)` and `EndCat FinRelCat.{0}`.

**Sources**: [Szymczak 1996](https://doi.org/10.1016/0040-9383(95)00029-1), *The Conley index and symbolic dynamics*; [Franks & Richeson 2000](https://doi.org/10.1090/s0002-9947-00-02488-0), *Shift equivalence and the Conley index*


