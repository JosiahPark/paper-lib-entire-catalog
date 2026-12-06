# Tilting

Area `PaperLib.RepresentationTheory.Tilting` of DeepMind's PaperLib: 15 modules, 423 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs/Coresolution` | 24 | Finite Coresolution Hulls and Injective Dimension |
| `Defs/Examples` | 23 | Tilting and Cotilting Witnesses on the Oriented `A₂` Quiver and `FGModuleCat` |
| `Defs/ExtOrthogonal` | 33 | Right, Left, and Positive `Ext`-Orthogonal Object Classes |
| `Defs/TiltingObject` | 57 | Bongartz--Miyashita Tilting and Cotilting Objects |
| `DerivedTilting` | 56 | Derived Tilting Objects, Happel's Perfect Comparison Theorem, and Grothendieck Groups |
| `TorsionPair/Bongartz` | 28 | Length-`1` Coresolutions, Tilting Torsion Pairs, and Bongartz Completion |
| `TorsionPair/CrawleyBoevey` | 56 | Finite-Dimensional Torsion Pairs and Crawley–Boevey's Direct-Limit Bijection |
| `TorsionPair/Examples` | 16 | Examples and Separation Results for Tilting Torsion Pairs and Adjoint Reflection |
| `TorsionPair/Generated` | 24 | Object-Generated and Cogenerated Classes |
| `TorsionPair/RadicalFiltration` | 20 | Radical Filtration and Bricks of Basic Ext-Projectives |
| `TorsionPair/Reflection` | 14 | Adjoint Reflection Equivalence on Counit- and Unit-Reflexive Subcategories |
| `TorsionPair/SmaloDuality` | 6 | Minimal Left Approximations and Smalø's Duality Theorem |
| `TorsionPair/TauRigid` | 33 | $\tau$-Rigid Modules, Auslander–Smalø Duality, and Smalø's Theorem for Torsion Classes |
| `TorsionPair/TauTiltingFinite` | 2 | Demonet–Iyama–Jasso Torsion-Finiteness |
| `TorsionPair/TorsionFinite` | 31 | Purity, Sam Dean's Lemma, and Torsion-Finiteness of Finite-Dimensional Algebras |

### Finite Coresolution Hulls and Injective Dimension

`PaperLib.RepresentationTheory.Tilting.Defs.Coresolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/Defs/Coresolution.lean) · 24 public theorems · 2 definitions · 365 lines

This module develops length-`n` and finite coresolution hulls of object properties in categories with zero morphisms and abelian categories, dual to `hasFiniteResolutionOfLength` and `hasFiniteResolution`, together with opposite-category duality, exact-functor preservation, length monotonicity, binary-biproduct closure, dimension-shifting acyclicity, and the injective-dimension characterization under `[EnoughInjectives C]`.

**Main declarations**

- `CategoryTheory.ObjectProperty.hasFiniteCoresolutionOfLength`, `CategoryTheory.ObjectProperty.hasFiniteCoresolution`: length-`n` and finite coresolution hulls.
- `CategoryTheory.ObjectProperty.hasFiniteCoresolutionOfLength_zero_eq`, `hasFiniteCoresolutionOfLength_iff_op`, `hasFiniteCoresolution_iff_op`: length-`0` and opposite-category duality identifications.
- `CategoryTheory.ObjectProperty.hasFiniteCoresolutionOfLength.monotone`, `hasFiniteCoresolution.monotone`, `hasFiniteCoresolutionOfLength.map_exactFunctor`, `hasFiniteCoresolution.map_exactFunctor`: monotonicity and exact-functor functoriality.
- `CategoryTheory.ObjectProperty.hasFiniteCoresolutionOfLength.mono_length`, `hasFiniteResolutionOfLength.mono_length`, `hasFiniteCoresolutionOfLength.prop_biprod`, `hasFiniteResolutionOfLength.prop_biprod`: length padding and biproduct permanence.
- `CategoryTheory.ObjectProperty.hasFiniteResolution_le_posExtRightOrthogonal`, `hasFiniteCoresolution_le_posExtLeftOrthogonal`: dimension-shifting acyclicity along finite resolutions and coresolutions.
- `CategoryTheory.ObjectProperty.hasFiniteCoresolutionOfLength.hasInjectiveDimensionLE`, `hasFiniteCoresolutionOfLength.iff_hasInjectiveDimensionLE`: injective-dimension characterization by finite injective coresolutions.

**Literature-linked results**

- *theorem, close match* — Opposite-category duality with finite resolutions, exact-functor preservation, length monotonicity, biproduct closure, and dimension-shifting properties of finite coresolutions. (34 declarations; Miyashita 1986; Happel 1988; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Miyashita 1986](https://doi.org/10.1007/bf01163359), *Tilting modules of finite projective dimension*


### Tilting and Cotilting Witnesses on the Oriented `A₂` Quiver and `FGModuleCat`

`PaperLib.RepresentationTheory.Tilting.Defs.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/Defs/Examples.lean) · 23 public theorems · 1 definitions · 283 lines

This module provides explicit positive, negative, and separation witnesses for self-orthogonal, partial `d`-tilting, `d`-tilting, partial `d`-cotilting, and `d`-cotilting objects in `QuiverRep k (Quiver.Kronecker Unit)` (the oriented $A_2$ quiver $1 \to 2$) and `FGModuleCat.{u} k` over a field `k`.

**Main declarations**

- `CategoryTheory.Abelian.kroneckerAPRTilting`: the Auslander--Platzeck--Reiten object $P_1 \oplus S_1$ on the oriented $A_2$ quiver `Quiver.Kronecker Unit`, which is partial `1`-tilting and partial `0`-cotilting but not projective.
- `CategoryTheory.Abelian.hasProjectiveDimensionLE_simpleRep_biprod_kronecker`, `not_isSelfOrthogonal_simpleRep_biprod_kronecker`: separation witness $S_1 \oplus S_2$ with projective dimension at most `1` and nonvanishing self-`Ext¹`.
- `CategoryTheory.Abelian.isTiltingObject_fgModuleCat_self`, `isCotiltingObject_fgModuleCat_self`, `not_isTiltingObject_fgModuleCat_zero`, `not_isCotiltingObject_fgModuleCat_zero`: `0`-tilting and `0`-cotilting witnesses in `FGModuleCat.{u} k`.
- `CategoryTheory.Abelian.exists_nontrivial_isTiltingObject`, `exists_nontrivial_isCotiltingObject`, `exists_nontrivial_isPartialTilting_not_projective`: bundled `[Nontrivial]` existential separation witnesses.

**Literature-linked results**

- *theorem, close match* — Self-orthogonality, 1-tilting and 1-cotilting verification for the A_2 APR witness, and strict separation witnesses between partial tilting, tilting, and projective objects. (23 declarations; Auslander, Platzeck & Reiten 1979; Bongartz 1981; Happel & Ringel 1982; Assem, Simson & Skowroński 2006)

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Auslander, Platzeck & Reiten 1979](https://doi.org/10.1090/s0002-9947-1979-0530043-2), *Coxeter Functors Without Diagrams*; [Bongartz 1981](https://doi.org/10.1007/bfb0092982), *Tilted algebras*; [Happel & Ringel 1982](https://doi.org/10.1090/s0002-9947-1982-0675063-2), *Tilted algebras*


### Right, Left, and Positive `Ext`-Orthogonal Object Classes

`PaperLib.RepresentationTheory.Tilting.Defs.ExtOrthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/Defs/ExtOrthogonal.lean) · 33 public theorems · 7 definitions · 497 lines

This module develops right, left, and positive `Ext`-orthogonal object classes in abelian categories with `Ext`-groups, together with their closure properties, degree-`0` identifications, invariance under `TauCeti.additiveClosure`, and dimension-bounded quotient/subobject and shift closures.

**Main declarations**

- `CategoryTheory.ObjectProperty.extRightOrthogonal`, `posExtRightOrthogonal`, `posExtLeftOrthogonal`, `extRightOrthogonalObj`, `posExtRightOrthogonalObj`, `extLeftOrthogonalObj`, `posExtLeftOrthogonalObj`: right, left, and positive `Ext`-orthogonals.
- `CategoryTheory.ObjectProperty.extRightOrthogonal_zero_eq_rightOrthogonal`, `extLeftOrthogonal_zero_eq_leftOrthogonal`: degree-`0` identifications with `Hom`-orthogonals.
- `CategoryTheory.ObjectProperty.extRightOrthogonal_additiveClosure`, `extLeftOrthogonal_additiveClosure`, `posExtRightOrthogonal_additiveClosure`, `posExtLeftOrthogonal_additiveClosure`: invariance of `Ext`-orthogonals under `TauCeti.additiveClosure`.
- `CategoryTheory.ObjectProperty.extRightOrthogonal_X₃_of_shortExact_of_hasProjectiveDimensionLE`, `isClosedUnderQuotients_extRightOrthogonalObj_one`, `extLeftOrthogonal_X₁_of_shortExact_of_hasInjectiveDimensionLE`, `isClosedUnderSubobjects_extLeftOrthogonalObj_one`, `posExtRightOrthogonal_X₃_of_shortExact`, `posExtLeftOrthogonal_X₁_of_shortExact`: dimension-bounded quotient/subobject closure and unconditional cokernel/kernel shift closure.

**Literature-linked results**

- *theorem, close match* — Extension, retract, and additive-closure stability, degree-0 Hom-orthogonality identifications, and dimension-shifting quotient/subobject closures of Ext-orthogonal classes. (77 declarations; Auslander & Smalø 1981; Miyashita 1986; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander & Smalø 1981](https://doi.org/10.1016/0021-8693(81)90214-3), *Almost split sequences in subcategories*; [Miyashita 1986](https://doi.org/10.1007/bf01163359), *Tilting modules of finite projective dimension*


### Bongartz--Miyashita Tilting and Cotilting Objects

`PaperLib.RepresentationTheory.Tilting.Defs.TiltingObject` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/Defs/TiltingObject.lean) · 57 public theorems · 5 definitions · 533 lines

This module defines self-orthogonal, partial `d`-tilting, `d`-tilting, partial `d`-cotilting, and `d`-cotilting objects in abelian categories, and establishes their permanence properties (degree monotonicity, retract and isomorphism stability, biproduct and `TauCeti.additiveClosure` characterizations), degree-`1` and degree-`0` characterizations, faithfulness on projectives and cofaithfulness on injectives, and invariance under equivalences of abelian categories.

**Main declarations**

- `CategoryTheory.Abelian.IsSelfOrthogonal`, `IsPartialTilting`, `IsTiltingObject`, `IsPartialCotilting`, `IsCotiltingObject`: self-orthogonal, partial `d`-tilting, `d`-tilting, partial `d`-cotilting, and `d`-cotilting predicates in an abelian category.
- `CategoryTheory.Abelian.isPartialTilting_one_iff`, `isPartialCotilting_one_iff`, `isPartialTilting_zero_iff`, `isTiltingObject_zero_iff`, `isPartialCotilting_zero_iff`, `isCotiltingObject_zero_iff`: degree-`1` and degree-`0` characterizations.
- `CategoryTheory.Abelian.isSelfOrthogonal_biprod_iff`, `isPartialTilting_biprod_iff`, `isPartialCotilting_biprod_iff`, `isTiltingObject_iff_of_additiveClosure_eq`, `isCotiltingObject_iff_of_additiveClosure_eq`: biproduct and additive-closure permanence.
- `CategoryTheory.Abelian.IsTiltingObject.isZero_of_projective_of_forall_hom_eq_zero`, `IsTiltingObject.not_isZero_of_projective`, `IsCotiltingObject.isZero_of_injective_of_forall_hom_eq_zero`, `IsCotiltingObject.not_isZero_of_injective`: faithfulness on projectives and cofaithfulness on injectives.
- `CategoryTheory.Abelian.isSelfOrthogonal_functor_obj_iff`, `isPartialTilting_functor_obj_iff`, `isTiltingObject_functor_obj_iff`, `isPartialCotilting_functor_obj_iff`, `isCotiltingObject_functor_obj_iff`: invariance under equivalences of abelian categories.

**Literature-linked results**

- *theorem, exact match* — Degree monotonicity, retract and additive-closure invariance, opposite-category tilting/cotilting duality, and classical degree-0 (progenerator) and degree-1 (Bongartz) characterizations. (57 declarations; Bongartz 1981; Miyashita 1986; Happel 1988; Assem, Simson & Skowroński 2006)

**Sources**: [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Bongartz 1981](https://doi.org/10.1007/bfb0092982), *Tilted algebras*; [Miyashita 1986](https://doi.org/10.1007/bf01163359), *Tilting modules of finite projective dimension*


### Derived Tilting Objects, Happel's Perfect Comparison Theorem, and Grothendieck Groups

`PaperLib.RepresentationTheory.Tilting.DerivedTilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/DerivedTilting.lean) · 56 public theorems · 4 definitions · 761 lines

This module bridges Bongartz--Miyashita partial $d$-tilting and $d$-tilting objects in an abelian category `C` with presilting, pretilting, silting, and tilting objects in `DerivedCategory C`, `DerivedCategory.Bounded C`, and `(TauCeti.DerivedCategory.Bounded.perfect C).FullSubcategory`, establishes thick-envelope descent along finite resolutions and finite coresolutions, proves Happel's perfect and bounded-derived tilting theorems, and derives Grothendieck-group resolution and derived-equivalence invariance consequences. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TauCeti.DerivedCategory.Bounded.perfectSingleObj`: degree-`0` embedding of a partial `d`-tilting object into `(TauCeti.DerivedCategory.Bounded.perfect C).FullSubcategory`.
- `CategoryTheory.Abelian.projectiveResolutionAbelianK0Equiv`: Weibel's projective resolution isomorphism $K_0(\mathrm{Proj}(\mathcal{C})) \simeq K_0(\mathcal{C})$.
- `CategoryTheory.Abelian.abelianK0EquivOfEquivalence`, `CategoryTheory.Abelian.abelianK0EquivOfBoundedDerivedEquiv`: invariance of abelian $K_0$ under equivalences of abelian categories and triangulated equivalences of bounded derived categories.

**Main results**

- `DerivedCategory.subsingleton_hom_singleFunctor_shift_of_neg`, `DerivedCategory.hom_singleFunctor_shift_eq_zero_of_neg`, `TauCeti.DerivedCategory.Bounded.subsingleton_hom_singleFunctor_shift_of_neg`, `TauCeti.DerivedCategory.Bounded.hom_singleFunctor_shift_eq_zero_of_neg`: negative-degree shift-orthogonality of degree-`0` single complexes in $D(\mathcal{C})$ and $D^b(\mathcal{C})$.
- `DerivedCategory.isSelfOrthogonal_tfae`, `DerivedCategory.isPresilting_singleFunctor_obj_iff`, `DerivedCategory.isPretilting_singleFunctor_obj_iff`, `TauCeti.DerivedCategory.Bounded.isPresilting_singleFunctor_obj_iff`, `TauCeti.DerivedCategory.Bounded.isPretilting_singleFunctor_obj_iff`: equivalence between abelian self-orthogonality of $T$ and presilting/pretilting of $T[0]$ in $D(\mathcal{C})$ and $D^b(\mathcal{C})$.
- `DerivedCategory.hasFiniteResolution_le_inverseImage_singleFunctor`, `DerivedCategory.hasFiniteCoresolution_le_inverseImage_singleFunctor`, `TauCeti.DerivedCategory.Bounded.hasFiniteResolution_le_inverseImage_singleFunctor`, `TauCeti.DerivedCategory.Bounded.hasFiniteCoresolution_le_inverseImage_singleFunctor`: triangulated and thick descent along finite resolutions, finite coresolutions, and `TauCeti.additiveClosure`.
- `TauCeti.DerivedCategory.Bounded.perfect_singleFunctor_obj_of_hasProjectiveDimensionLE`, `TauCeti.DerivedCategory.Bounded.triangEnvelope_singleFunctor_obj_le_perfect`, `TauCeti.DerivedCategory.Bounded.perfect_le_triangEnvelope_singleFunctor_obj`, `TauCeti.DerivedCategory.Bounded.triangEnvelope_singleFunctor_obj_eq_perfect`, `TauCeti.DerivedCategory.Bounded.isTilting_perfectSingleObj`: Happel's perfect comparison and derived tilting theorem in $\mathrm{Perf}(\mathcal{C})$.
- `TauCeti.DerivedCategory.Bounded.perfect_eq_top_of_hasFiniteResolution_isProjective`, `TauCeti.DerivedCategory.Bounded.perfect_eq_top_of_forall_exists_hasProjectiveDimensionLE`, `TauCeti.DerivedCategory.Bounded.perfect_eq_top_of_hasProjectiveDimensionLE`, `TauCeti.DerivedCategory.Bounded.isTilting_singleFunctor_obj_of_hasFiniteResolution_isProjective`: global bounded derived tilting in $D^b(\mathcal{C})$ under finite projective resolutions.
- `CategoryTheory.Abelian.isResolving_abelian_isProjective`, `CategoryTheory.Abelian.projectiveResolutionAbelianK0Equiv_of`, `CategoryTheory.Abelian.abelianK0EquivOfEquivalence_of`, `CategoryTheory.Abelian.abelianK0EquivOfBoundedDerivedEquiv_of_singleFunctor`: resolving property of projectives and evaluation formulas for abelian $K_0$ equivalences.
- `TauCeti.DerivedCategory.Bounded.isTilting_singleFunctor_fgModuleCat_self`, `TauCeti.DerivedCategory.Bounded.not_isTilting_zero_fgModuleCat`, `TauCeti.DerivedCategory.Bounded.not_isPresilting_singleFunctor_simpleRep_biprod_kronecker`, `TauCeti.DerivedCategory.Bounded.exists_nontrivial_boundedDerived_isTilting`: concrete `[Nontrivial]` positive and negative bounded-derived tilting witnesses.

**Literature-linked results**

- *theorem, exact match* — Presilting, pretilting, silting, and tilting characterizations of stalk complexes of d-tilting objects in D^b(C) and perf(C), and Happel's K_0 isomorphism under derived equivalence. (56 declarations; Happel 1988; Miyashita 1986; Rickard 1989)

**Sources**: [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*; [Miyashita 1986](https://doi.org/10.1007/bf01163359), *Tilting modules of finite projective dimension*


### Length-`1` Coresolutions, Tilting Torsion Pairs, and Bongartz Completion

`PaperLib.RepresentationTheory.Tilting.TorsionPair.Bongartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/TorsionPair/Bongartz.lean) · 28 public theorems · 2 definitions · 665 lines

This module develops length-$1$ coresolution retract stability, classical $1$-tilting torsion pairs, and Bongartz's universal extension and completion theorem over `Mathlib` and `TauCeti`:

1. **Length-$1$ coresolution retract stability (`isCoresolvedOneBy`)**: closure under isomorphisms, zero objects, binary and finite products, Schanuel/codiagonal retract stability over $\mathrm{Ext}^1$-self-orthogonal classes (`isStableUnderRetracts_isCoresolvedOneBy`), and `TauCeti.additiveClosure` permanence (`additiveClosure_le_isCoresolvedOneBy_additiveClosure`).
2. **Degree-$1$ right `Ext`-orthogonal and classical $1$-tilting generation (`kerExtOne`)**: closure under zero objects, retracts, extensions, binary/finite products, and (under projective dimension $\le 1$) quotients, plus `kerExtOne_eq_isFinitelyGeneratedByObj`, `kerExtOne_le_isGeneratedByObj`, and `rightOrthogonal_kerExtOne_eq`.
3. **Trace subobjects, tilting torsion theory, and Bongartz universal completion**: trace cokernel orthogonality (`rightOrthogonal_singleton_cokernel_of_trace`), explicit finite `End T`-generated traces (`exists_trace_mono_of_end_generates`), classical $1$-tilting `CategoryTheory.Abelian.TorsionTheory` (`torsionTheory_kerExtOne_of_forall_exists_mono`), and Bongartz's universal extension and completion (`exists_bongartz_shortExact`, `hasProjectiveDimensionLE_one_biprod_of_bongartz`, `ext_biprod_eq_zero_of_bongartz`, `additiveClosure_le_isCoresolvedOneBy_biprod_of_bongartz`, `isProjective_le_isCoresolvedOneBy_biprod_of_bongartz`).

**Main declarations**

- `CategoryTheory.ObjectProperty.isCoresolvedOneBy`, `CategoryTheory.ObjectProperty.isStableUnderRetracts_isCoresolvedOneBy`, `CategoryTheory.ObjectProperty.additiveClosure_le_isCoresolvedOneBy_additiveClosure`: length-$1$ coresolutions and retract stability.
- `CategoryTheory.ObjectProperty.kerExtOne`, `CategoryTheory.ObjectProperty.isClosedUnderQuotients_kerExtOne`, `CategoryTheory.ObjectProperty.kerExtOne_eq_isFinitelyGeneratedByObj`, `CategoryTheory.ObjectProperty.kerExtOne_le_isGeneratedByObj`, `CategoryTheory.ObjectProperty.rightOrthogonal_kerExtOne_eq`: degree-$1$ right `Ext`-orthogonal and classical $1$-tilting generation.
- `CategoryTheory.Abelian.rightOrthogonal_singleton_cokernel_of_trace`, `CategoryTheory.Abelian.exists_trace_mono_of_end_generates`, `CategoryTheory.Abelian.torsionTheory_kerExtOne_of_forall_exists_mono`: trace subobjects and classical $1$-tilting torsion pairs.
- `CategoryTheory.Abelian.surjective_postcomp_extClass_of_generates`, `CategoryTheory.Abelian.kerExtOne_X₂_of_generates`, `CategoryTheory.Abelian.exists_bongartz_shortExact`, `CategoryTheory.Abelian.hasProjectiveDimensionLE_one_biprod_of_bongartz`, `CategoryTheory.Abelian.ext_biprod_eq_zero_of_bongartz`, `CategoryTheory.Abelian.additiveClosure_le_isCoresolvedOneBy_biprod_of_bongartz`, `CategoryTheory.Abelian.isProjective_le_isCoresolvedOneBy_biprod_of_bongartz`: Bongartz universal extensions and completion.

**Literature-linked results**

- *theorem, exact match* — Torsion-pair formation by 1-tilting objects and Bongartz completion completing any partial 1-tilting object with universal extension to a full 1-tilting object. (37 declarations; Bongartz 1981; Brenner & Butler 1980; Happel & Ringel 1982; Assem, Simson & Skowroński 2006)

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Bongartz 1981](https://doi.org/10.1007/bfb0092982), *Tilted algebras*; [Happel & Ringel 1982](https://doi.org/10.1090/s0002-9947-1982-0675063-2), *Tilted algebras*; [Brenner & Butler 1980](https://doi.org/10.1007/bfb0088461), *Generalizations of the Bernstein-Gelfand-Ponomarev reflection functors*


### Finite-Dimensional Torsion Pairs and Crawley–Boevey's Direct-Limit Bijection

`PaperLib.RepresentationTheory.Tilting.TorsionPair.CrawleyBoevey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/TorsionPair/CrawleyBoevey.lean) · 56 public theorems · 8 definitions · 1,474 lines

This module develops the theory of torsion pairs in the category of all left modules `ModuleCat.{u} Λ` and in the full subcategory of finite-dimensional modules over a `k`-algebra `Λ`, establishing closure characterizations, projective-generated torsion pairs, direct-limit closure, stabilization of ascending chains of generated torsion classes, and Crawley–Boevey's bijection between finite-dimensional torsion pairs and large torsion pairs whose torsion-free class is closed under direct limits.

**Main declarations**

- `PaperLib.ModuleCat.finDimProp`, `PaperLib.ModuleCat.IsFinDimTorsionPair`, `PaperLib.ModuleCat.IsFinDimTorsionClass`, `PaperLib.ModuleCat.IsFinDimTorsionFreeClass`: finite-dimensional left `Λ`-modules and torsion pairs, torsion classes, and torsion-free classes inside finite-dimensional modules.
- `PaperLib.ModuleCat.isDicksonTorsionClass_iff_closed`, `PaperLib.ModuleCat.isDicksonTorsionFreeClass_iff_closed`, `PaperLib.ModuleCat.isFinDimTorsionClass_iff_closed`, `PaperLib.ModuleCat.isFinDimTorsionFreeClass_iff_closed`: closure characterizations of torsion and torsion-free classes in `ModuleCat.{u} Λ` and in finite-dimensional modules.
- `PaperLib.ModuleCat.isDicksonTorsionPair_leftOrthogonal_rightOrthogonalObj`, `PaperLib.ModuleCat.leftOrthogonal_rightOrthogonalObj_eq_isGeneratedByObj_of_projective`, `PaperLib.ModuleCat.isDicksonTorsionPair_isGeneratedByObj_of_projective`: torsion pairs cogenerated by a single module and their identification with `isGeneratedByObj M` for projective `M`.
- `PaperLib.ModuleCat.IsClosedUnderDirectLimits`, `PaperLib.CategoryTheory.Abelian.IsDicksonTorsionClass.isClosedUnderDirectLimits`, `PaperLib.ModuleCat.stabilizes_of_iSup_eq_isGeneratedByObj`, `PaperLib.ModuleCat.stabilizes_of_iSup_eq_isFinitelyGeneratedByObj_inf_finDim`: direct-limit closure of Dickson torsion classes and stabilization of ascending chains converging to a generated torsion class.
- `PaperLib.ModuleCat.limClosure`, `PaperLib.ModuleCat.genByClass`, `PaperLib.ModuleCat.finitePresentation_of_finiteDimensional`, `PaperLib.ModuleCat.exists_filtered_colimit_finDimSubmodules`, `PaperLib.ModuleCat.exists_factor_of_finiteDimensional_colimit`, `PaperLib.ModuleCat.isClosedUnderDirectLimits_rightOrthogonal_of_le_finDim`: filtered colimit closure, class-generation, finite presentation of finite-dimensional modules, and compactness of finite-dimensional modules under filtered colimits.
- `PaperLib.ModuleCat.crawleyBoevey_isDicksonTorsionPair`, `PaperLib.ModuleCat.crawleyBoevey_limClosure_eq`, `PaperLib.ModuleCat.crawleyBoevey_inf_finDim`, `PaperLib.ModuleCat.crawleyBoevey_mem_image_iff`, `PaperLib.ModuleCat.crawleyBoeveyTorsionPairEquiv`, `PaperLib.ModuleCat.isFinDimTorsionClass_isFinitelyGeneratedByObj_iff_isDicksonTorsionClass`: Crawley–Boevey's bijection and the correspondence between `gen(M)` and `Gen(M)`.

**Literature-linked results**

- *theorem, exact match* — Dickson closure characterizations of torsion and torsion-free classes, projective-generated torsion pairs, ascending chain stabilization, and Crawley-Boevey's order-preserving bijection. (65 declarations; Dickson 1966; Crawley-Boevey 1994; Parra & Saorín 2015)

**Sources**: [Prest 2009](https://doi.org/10.1017/cbo9781139644242), *Purity, Spectra and Localisation*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Dickson 1966](https://doi.org/10.1090/s0002-9947-1966-0191935-0), *A torsion theory for Abelian categories*; [Crawley-Boevey 1994](https://doi.org/10.1080/00927879408824927), *Locally finitely presented additive categories*; [Parra & Saorín 2015](https://doi.org/10.1016/j.jpaa.2015.02.011), *Direct limits in the heart of a t-structure: The case of a torsion pair*


### Examples and Separation Results for Tilting Torsion Pairs and Adjoint Reflection

`PaperLib.RepresentationTheory.Tilting.TorsionPair.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/TorsionPair/Examples.lean) · 16 public theorems · 1 definitions · 329 lines

This module constructs concrete positive and negative examples on `ModuleCat ℤ` for the tilting torsion-theoretic and adjoint-reflection predicates defined in `PaperLib.RepresentationTheory.Tilting.TorsionPair.Generated`, `PaperLib.RepresentationTheory.Tilting.TorsionPair.Bongartz`, and `PaperLib.RepresentationTheory.Tilting.TorsionPair.Reflection`:

1. **Object generation and cogeneration**: `ZMod 2` and `ℤ` witness nontrivial positive and negative examples for `isGeneratedByObj` / `isFinitelyGeneratedByObj` and for `isCogeneratedByObj` / `isFinitelyCogeneratedByObj`.
2. **Degree-`1` `Ext`-orthogonal and coresolution**: `Ext¹_ℤ(ZMod 2, ℤ) ≠ 0` and `Ext¹_ℤ(ℤ, ℤ) = 0` give nontrivial positive and negative examples for `kerExtOne`, while `ℤ` and `ZMod 2` do the same for `isCoresolvedOneBy (TauCeti.additiveClosure (ModuleCat.of ℤ ℤ))`.
3. **Adjoint reflection (`ratLocalizationAdj`)**: the composite change-of-scalars adjunction on `ModuleCat.{v} ℤ` through `ModuleCat.{v} ℚ` has every restricted `ℚ`-vector space in both `counitIsoObj` and `unitIsoObj`, and `ZMod 2` in neither.

**Main definitions**

- Inside `PaperLib.CategoryTheory.Adjunction`:
- `ratLocalizationAdj`: composite change-of-scalars adjunction on `ModuleCat.{v} ℤ` factoring through `ModuleCat.{v} ℚ`.

**Main results**

- Inside `PaperLib.CategoryTheory.ObjectProperty`:
- `not_isGeneratedByObj_zmod_two_int`, `exists_nontrivial_isGeneratedByObj_and_not`, `not_isCogeneratedByObj_int_zmod_two`, `exists_nontrivial_isCogeneratedByObj_and_not`: nontrivial positive and negative examples on `ModuleCat.{0} ℤ` for object generation and cogeneration.
- `exists_ext_zmod2_int_ne_zero`, `not_kerExtOne_zmod_two_int`, `exists_nontrivial_kerExtOne_and_not`, `not_isCoresolvedOneBy_additiveClosure_int_zmod_two`, `exists_nontrivial_isCoresolvedOneBy_and_not`: nonvanishing of `Ext¹_ℤ(ZMod 2, ℤ)` and nontrivial examples on `ModuleCat.{0} ℤ` for `kerExtOne` and `isCoresolvedOneBy`.
- Inside `PaperLib.CategoryTheory.Adjunction`:
- `instFullRestrictScalarsRat`, `ratLocalizationAdj_unit_app`, `ratLocalizationAdj_counit_app`, `counitIsoObj_ratLocalizationAdj_restrictScalars`, `unitIsoObj_ratLocalizationAdj_restrictScalars`, `not_counitIsoObj_ratLocalizationAdj_zmod_two`, `not_unitIsoObj_ratLocalizationAdj_zmod_two`, `exists_nontrivial_counitIsoObj_unitIsoObj_and_not`: fullness of restriction of scalars along `ℤ → ℚ`, unit/counit component identities, and nontrivial reflection examples for `ratLocalizationAdj`.

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Object-Generated and Cogenerated Classes

`PaperLib.RepresentationTheory.Tilting.TorsionPair.Generated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/TorsionPair/Generated.lean) · 24 public theorems · 5 definitions · 386 lines

This module develops object-generated and cogenerated classes of objects over `Mathlib` and `TauCeti` at natural categorical generality:

1. **Object-generated and cogenerated classes (`isGeneratedByObj`, `isCogeneratedByObj`)**: opposite duality, reflexivity, double-orthogonal inclusions, and closure under quotients, subobjects, zero objects, and binary products.
2. **Coproduct evaluation characterization (`evalSigmaDesc`, `isGeneratedByObj_iff_epi_evalSigmaDesc`)**: characterization of `T`-generation in preadditive categories via epimorphism of the canonical evaluation morphism `∐_{f : T ⟶ M} T ⟶ M`.
3. **Finitely generated and cogenerated classes (`isFinitelyGeneratedByObj`, `isFinitelyCogeneratedByObj`)**: containment of `TauCeti.additiveClosure`, hierarchy below `isGeneratedByObj`/`isCogeneratedByObj`, closure under quotients/subobjects, zero objects, and binary products, and conditional extension closure (`isGeneratedByObj_X₂_of_shortExact`).

**Main declarations**

- `CategoryTheory.ObjectProperty.isGeneratedByObj`, `CategoryTheory.ObjectProperty.isCogeneratedByObj`, `CategoryTheory.ObjectProperty.isFinitelyGeneratedByObj`, `CategoryTheory.ObjectProperty.isFinitelyCogeneratedByObj`, `CategoryTheory.ObjectProperty.evalSigmaDesc`: generated/cogenerated classes and evaluation map.
- `CategoryTheory.ObjectProperty.isGeneratedByObj_iff_epi_evalSigmaDesc`: preadditive coproduct evaluation criterion for `T`-generation.
- `CategoryTheory.ObjectProperty.additiveClosure_le_isFinitelyGeneratedByObj`, `CategoryTheory.ObjectProperty.isFinitelyGeneratedByObj_le_isGeneratedByObj`, `CategoryTheory.ObjectProperty.isGeneratedByObj_le_leftOrthogonal_rightOrthogonal`, `CategoryTheory.ObjectProperty.additiveClosure_le_isFinitelyCogeneratedByObj`, `CategoryTheory.ObjectProperty.isFinitelyCogeneratedByObj_le_isCogeneratedByObj`, `CategoryTheory.ObjectProperty.isCogeneratedByObj_le_rightOrthogonal_leftOrthogonal`: generation and cogeneration hierarchies.
- `CategoryTheory.ObjectProperty.isGeneratedByObj_X₂_of_shortExact`: conditional extension closure under vanishing `Ext¹(T, S.X₁)`.

**Literature-linked results**

- *theorem, close match* — Opposite-category duality between Gen and Cog, quotient/subobject/coproduct/product closure properties, and double Hom-orthogonal inclusions. (36 declarations; Dickson 1966; Stenström 1975; Auslander, Reiten & Smalø 1995)

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Dickson 1966](https://doi.org/10.1090/s0002-9947-1966-0191935-0), *A torsion theory for Abelian categories*


### Radical Filtration and Bricks of Basic Ext-Projectives

`PaperLib.RepresentationTheory.Tilting.TorsionPair.RadicalFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/TorsionPair/RadicalFiltration.lean) · 20 public theorems · 7 definitions · 1,320 lines

This module provides reusable Krull–Schmidt and radical-filtration infrastructure for finite families of pairwise non-isomorphic finite-dimensional indecomposable modules over a `k`-algebra `Λ`, used in the proof of Demonet–Iyama–Jasso's covering-neighborhood theorem:

1. **Local endomorphism rings & deduplication**: Fitting's lemma for finite-dimensional indecomposable modules (`isLocalRing_end_of_indecomposable`), Krull–Schmidt retract summand identification (`exists_iso_summand_of_retract_biproduct`), isomorphism-class deduplication (`exists_dedup_indecomposables`), and Ext¹-splitting morphism lifts (`exists_lift_of_isExtOneSplit`).
2. **Radical ideal, Schur complements, and nilpotency**: for a pairwise non-isomorphic family `U : Fin r → ModuleCat.{u} Λ` of finite-dimensional indecomposables, the `k`-subspace `radSubmodule k U` of endomorphisms of `⨁ U` with non-invertible diagonal blocks is a two-sided ideal such that `𝟙 (⨁ U) - a` is an isomorphism for every `a ∈ radSubmodule k U` (`isIso_id_sub_of_diag_not_isIso`), and its powers `radPow k U n` vanish for large `n` (`exists_radPow_eq_bot`).
3. **Bricks and radical filtration**: for each `i : Fin r`, the radical submodule `radKernel U i` and brick quotient `radBrick U i = U i ⧸ radKernel U i` form the top of the radical filtration of `⨁ U`. Consequently, any finite-dimensional torsion class `V ≤ W` containing every `radBrick U i` equals `W` (`eq_of_le_of_forall_radBrick`).

**Main declarations**

- `PaperLib.ModuleCat.exists_iso_summand_of_retract_biproduct`, `PaperLib.ModuleCat.exists_dedup_indecomposables`, `PaperLib.ModuleCat.exists_lift_of_isExtOneSplit`: Krull–Schmidt retract and Ext¹-lifting lemmas.
- `PaperLib.ModuleCat.radSubmodule`, `PaperLib.ModuleCat.radPow`, `PaperLib.ModuleCat.isIso_id_sub_of_diag_not_isIso`, `PaperLib.ModuleCat.exists_radPow_eq_bot`: radical ideal, Schur-complement invertibility, and nilpotency.
- `PaperLib.ModuleCat.radKernel`, `PaperLib.ModuleCat.radBrick`, `PaperLib.ModuleCat.radBrickProj`, `PaperLib.ModuleCat.eq_of_le_of_forall_radBrick`: brick quotients and radical-filtration generation.

**Literature-linked results**

- *theorem, close match* — Fitting's lemma for finite-dimensional indecomposables, nilpotency of radical filtrations, and brick simplicity of minimal-component radical quotients in Demonet--Iyama--Jasso's neighborhood argument. (21 declarations; Demonet, Iyama & Jasso 2019; Auslander, Reiten & Smalø 1995; Assem, Simson & Skowroński 2006)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Demonet, Iyama & Jasso 2019](https://doi.org/10.1093/imrn/rnx135), *τ-tilting finite algebras, bricks, and g-vectors*


### Adjoint Reflection Equivalence on Counit- and Unit-Reflexive Subcategories

`PaperLib.RepresentationTheory.Tilting.TorsionPair.Reflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/TorsionPair/Reflection.lean) · 14 public theorems · 4 definitions · 271 lines

This module develops the general categorical reflection equivalence for an adjunction `adj : G ⊣ F` between categories `A` and `B`:

1. **Counit- and unit-reflexive subcategories (`counitIsoObj`, `unitIsoObj`)**: object properties selecting objects where the counit `adj.counit.app M` or unit `adj.unit.app N` is an isomorphism, triangle-identity invariance under `F` and `G`, stability under retracts, and closure under zero objects and binary products when `F` and `G` are additive.
2. **Restricted and full reflection equivalences (`subpropertyEquivalence`, `counitUnitEquivalence`)**: categorical equivalences between invariant subproperties of `adj.counitIsoObj` and `adj.unitIsoObj`, together with `@[simp]` evaluation lemmas on objects and morphisms.

**Main declarations**

- `CategoryTheory.Adjunction.counitIsoObj`, `CategoryTheory.Adjunction.unitIsoObj`: counit- and unit-reflexive object properties of an adjunction.
- `CategoryTheory.Adjunction.unitIsoObj_functor_obj`, `CategoryTheory.Adjunction.counitIsoObj_leftAdjoint_obj`: triangle-identity invariance under the adjoint functors.
- `CategoryTheory.Adjunction.subpropertyEquivalence`, `CategoryTheory.Adjunction.counitUnitEquivalence`: restricted and full reflection equivalences between counit- and unit-reflexive full subcategories.

**Literature-linked results**

- *theorem, exact match* — Closure under isomorphisms, retracts, and biproducts of counit/unit-reflexive subcategories and quasi-inverse equivalence between Fix(FG) and Fix(GF). (20 declarations; Mac Lane 1971; Borceux 1994; Brenner & Butler 1980)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Brenner & Butler 1980](https://doi.org/10.1007/bfb0088461), *Generalizations of the Bernstein-Gelfand-Ponomarev reflection functors*


### Minimal Left Approximations and Smalø's Duality Theorem

`PaperLib.RepresentationTheory.Tilting.TorsionPair.SmaloDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/TorsionPair/SmaloDuality.lean) · 6 public theorems · 3 definitions · 1,348 lines

This module constructs minimal left approximations of indecomposable projective modules by finitely generated finite-dimensional torsion classes `W = Fac(M)` over a finite-dimensional `k`-algebra `Λ`, proves Ext-projectivity of both the approximations `T_t` and their cokernels `cokernel f_t`, and establishes **Smalø's duality theorem**: if `W = Fac(M)` is a finite-dimensional torsion class in `mod(Λ)`, then the `k`-dual of its torsion-free class `W^⊥ ⊓ mod(Λ)` is again finitely generated as a torsion class `Fac(N)` in `mod(Λᵐᵒᵖ)`.

**Main declarations**

- `PaperLib.ModuleCat.exists_proj_minimal_leftApprox`: for a finite-dimensional torsion class `W = Fac(M)` in `mod(Λ)`, decomposes `Λ` into indecomposable projectives `P_t` and produces left minimal left `W`-approximations `f_t : P_t ⟶ T_t` such that `W = Fac(⨁_t T_t)` and both `T_t` and `cokernel (f_t)` satisfy `IsExtOneSplit _ Y` for all `Y ∈ W`.
- `PaperLib.ModuleCat.exists_dual_torsionFree_eq_fac`: **Smalø's theorem (1984)**: for every finite-dimensional torsion class `W = Fac(M)` in `mod(Λ)`, there exists a finite-dimensional `Λᵐᵒᵖ`-module `N` such that `finDimDualProp k (W.rightOrthogonal ⊓ finDimProp k Λ)` equals `ObjectProperty.isFinitelyGeneratedByObj N ⊓ finDimProp k Λᵐᵒᵖ`.

**Literature-linked results**

- *theorem, exact match* — Existence and Ext-projectivity of minimal left Fac(M)-approximations of projectives and their cokernels, and Smalo's theorem identifying the dual torsion-free class with Fac(N). (6 declarations; Smalø 1984; Auslander & Smalø 1981; Adachi, Iyama & Reiten 2014)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Smalø 1984](https://doi.org/10.1112/blms/16.5.518), *Torsion Theories and Tilting Modules*; [Auslander & Smalø 1981](https://doi.org/10.1016/0021-8693(81)90214-3), *Almost split sequences in subcategories*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*


### $\tau$-Rigid Modules, Auslander–Smalø Duality, and Smalø's Theorem for Torsion Classes

`PaperLib.RepresentationTheory.Tilting.TorsionPair.TauRigid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/TorsionPair/TauRigid.lean) · 33 public theorems · 14 definitions · 1,496 lines

This module develops the $\tau$-tilting infrastructure over a finite-dimensional $k$-algebra $\Lambda$ needed for Demonet–Iyama–Jasso's torsion-finiteness theorem:

1. **Scalar $k$-duality on `ModuleCat`**: contravariant duals `PaperLib.ModuleCat.finDimDual` and `PaperLib.ModuleCat.finDimDualLeft` exchanging `ModuleCat Λ` and `ModuleCat Λᵐᵒᵖ`, preserving exactness, finite-dimensionality, and Hom-orthogonals, and sending finite-dimensional torsion pairs `(U, V)` in `mod(Λ)` to finite-dimensional torsion pairs `(D V, D U)` in `mod(Λᵐᵒᵖ)`.
2. **Auslander–Smalø criterion and $\tau$-rigid modules**: the predicate `PaperLib.ModuleCat.IsTauRigid`, Auslander–Smalø's equivalence `Subsingleton (N ⟶ arTranslate k M) ↔ Ext¹(M, Fac(N)) = 0`, and the fact that `Fac(M)` is a finite-dimensional torsion class whenever `M` is $\tau$-rigid.

**Main declarations**

- `PaperLib.ModuleCat.finDimDual`, `PaperLib.ModuleCat.finDimDualMap`, `PaperLib.ModuleCat.finDimDualLeft`, `PaperLib.ModuleCat.finDimDualLeftMap`, `PaperLib.ModuleCat.finDimDualEvalIso`, `PaperLib.ModuleCat.finDimDualProp`: scalar $k$-duality between `ModuleCat.{u} Λ` and `ModuleCat.{u} Λᵐᵒᵖ` and its induced image on object properties.
- `PaperLib.ModuleCat.isFinDimTorsionPair_finDimDualProp`: $k$-duality sends a finite-dimensional torsion pair `(U, V)` over `Λ` to a finite-dimensional torsion pair `(D V, D U)` over `Λᵐᵒᵖ`.
- `PaperLib.ModuleCat.IsExtOneSplit`, `PaperLib.ModuleCat.IsTauRigid`, `PaperLib.ModuleCat.subsingleton_hom_arTranslate_iff_isExtOneSplit_fac`, `PaperLib.ModuleCat.isFinDimTorsionClass_fac_of_isTauRigid`, `PaperLib.ModuleCat.isTauRigid_of_projective`: Auslander–Smalø criterion and $\tau$-rigid modules.

**Literature-linked results**

- *theorem, exact match* — Exactness and double-dual reflexivity of finite-dimensional k-duality, Auslander--Smalo characterization of Fac(M) for tau-rigid modules, and Ext-projectivity properties. (36 declarations; Adachi, Iyama & Reiten 2014; Auslander & Smalø 1981; Smalø 1984; Demonet, Iyama & Jasso 2019)

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*; [Auslander & Smalø 1981](https://doi.org/10.1016/0021-8693(81)90214-3), *Almost split sequences in subcategories*; [Eisele, Janssens & Raedschelders 2018](https://doi.org/10.1007/s00209-018-2067-4), *A reduction theorem for τ-rigid modules*; [Smalø 1984](https://doi.org/10.1112/blms/16.5.518), *Torsion Theories and Tilting Modules*; [Demonet, Iyama & Jasso 2019](https://doi.org/10.1093/imrn/rnx135), *τ-tilting finite algebras, bricks, and g-vectors*


### Demonet–Iyama–Jasso Torsion-Finiteness

`PaperLib.RepresentationTheory.Tilting.TorsionPair.TauTiltingFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/TorsionPair/TauTiltingFinite.lean) · 2 public theorems · 2 definitions · 1,237 lines

Building on `PaperLib.RepresentationTheory.Tilting.TorsionPair.RadicalFiltration`, `PaperLib.RepresentationTheory.Tilting.TorsionPair.SmaloDuality`, and `PaperLib.RepresentationTheory.Tilting.TorsionPair.CrawleyBoevey`, this module proves the Demonet–Iyama–Jasso covering-neighborhood theorem and the torsion-finiteness characterization unconditionally under standard Lean axioms for every finite-dimensional `k`-algebra `Λ`:

1. **Finite covering neighborhood (`PaperLib.ModuleCat.exists_finset_lt_isFinDimTorsionClass_le`)**: for every finitely generated finite-dimensional torsion class `W = Fac(M) ⊓ finDimProp k Λ`, there is a finite set `S` of strictly smaller finitely generated finite-dimensional torsion classes `W' < W` such that every finite-dimensional torsion class `V < W` satisfies `V ≤ W'` for some `W' ∈ S`. `PaperLib.ModuleCat.finite_isFinDimTorsionClass_iff_forall_eq_fac`: there are only finitely many finite-dimensional torsion classes in `mod(Λ)` if and only if every finite-dimensional torsion class in `mod(Λ)` is of the form `Fac(M) ⊓ finDimProp k Λ` for some finite-dimensional `Λ`-module `M`.

**Main declarations**

- `PaperLib.ModuleCat.exists_finset_lt_isFinDimTorsionClass_le`: finite covering neighborhood below any finitely generated finite-dimensional torsion class.
- `PaperLib.ModuleCat.finite_isFinDimTorsionClass_iff_forall_eq_fac`: finiteness of finite-dimensional torsion classes iff every finite-dimensional torsion class is finitely generated.

**Literature-linked results**

- *theorem, exact match* — Demonet--Iyama--Jasso strict neighborhood theorem in the lattice of finite-dimensional torsion classes and equivalence between finiteness of f-torsion classes and every torsion class being functorially finite Fac(M). (2 declarations; Demonet, Iyama & Jasso 2019; Adachi, Iyama & Reiten 2014; Smalø 1984)

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Demonet, Iyama & Jasso 2019](https://doi.org/10.1093/imrn/rnx135), *τ-tilting finite algebras, bricks, and g-vectors*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*; [Smalø 1984](https://doi.org/10.1112/blms/16.5.518), *Torsion Theories and Tilting Modules*


### Purity, Sam Dean's Lemma, and Torsion-Finiteness of Finite-Dimensional Algebras

`PaperLib.RepresentationTheory.Tilting.TorsionPair.TorsionFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tilting/TorsionPair/TorsionFinite.lean) · 31 public theorems · 9 definitions · 1,456 lines

Building on `PaperLib.RepresentationTheory.Tilting.TorsionPair.CrawleyBoevey`, `PaperLib.RepresentationTheory.Tilting.TorsionPair.TauTiltingFinite`, and `PaperLib.RingTheory.Flat.PureInjective`, this module establishes:

1. **Pure embedding into finite-dimensional quotients**: for any left module `X` over a finite-dimensional `k`-algebra `Λ`, the canonical evaluation homomorphism into the product of all finite-dimensional quotients of `X` is a pure monomorphism (`PaperLib.ModuleCat.isPureMono_evalCofiniteQuotient`).
2. **Pure submodules and product closure of `limClosure U`**: for any finite-dimensional torsion class `U` in `mod(Λ)`, `limClosure U` is closed under pure submodules (`PaperLib.ModuleCat.limClosure_of_isPureMono`), and `limClosure U` is closed under `u`-small products if and only if `U = isFinitelyGeneratedByObj M ⊓ finDimProp k Λ` for some finite-dimensional `Λ`-module `M` (`PaperLib.ModuleCat.isClosedUnderProducts_limClosure_iff`).
3. **Sam Dean's Lemma**: for any class `V ≤ finDimProp k Λ` of finite-dimensional left `Λ`-modules, its left Hom-orthogonal `V.leftOrthogonal` is closed under `u`-small products (`PaperLib.ModuleCat.isClosedUnderProducts_leftOrthogonal_of_le_finDim`).
4. **Characterization of `(Gen(M), M^⊥)`**: for a Dickson torsion pair `(T, F)` in `ModuleCat.{u} Λ`, equivalence of:
- `T ⊓ finDimProp k Λ = isFinitelyGeneratedByObj M ⊓ finDimProp k Λ` for finite-dimensional `M`;
- `(T, F) = (isGeneratedByObj M, {M}^⊥)` for finite-dimensional `M`;
- `T` is closed under `u`-small products and `F` is closed under direct limits.
5. **Torsion-finiteness `(TF1)`–`(TF4)`**: definitions of `PaperLib.Algebra.SatisfiesTF1`–`SatisfiesTF4`, unconditional equivalences (`TF1 ↔ TF2`, `TF2 ↔ TF3`, `TF4 → TF3`, `TF2 ∧ TF3 → TF4`), the unconditional 4-way TFAE `PaperLib.Algebra.tfae_tf` (combining Sam Dean's lemma, Crawley–Boevey, and Demonet–Iyama–Jasso), the field base case `Λ = k`, and negative `[Nontrivial]` witnesses refuting all four conditions over `ℚ[X]` (and `(TF4)` over `ℤ`).

**Main declarations**

- `PaperLib.ModuleCat.evalCofiniteQuotient`, `PaperLib.ModuleCat.isPureMono_evalCofiniteQuotient`: canonical map into the product of finite-dimensional quotients and proof that it is a pure monomorphism.
- `PaperLib.ModuleCat.limClosure_of_isPureMono`, `PaperLib.ModuleCat.isClosedUnderProducts_limClosure_iff`: closure of `limClosure U` under pure submodules and product-closure characterization.
- `PaperLib.ModuleCat.isClosedUnderProducts_leftOrthogonal_of_le_finDim`: Sam Dean's lemma.
- `PaperLib.ModuleCat.tfae_finDimGen_genByObj_closedUnderProducts_directLimits`: three-way equivalence characterizing Dickson torsion pairs of the form `(isGeneratedByObj M, {M}^⊥)`.
- `PaperLib.Algebra.SatisfiesTF1`, `PaperLib.Algebra.SatisfiesTF2`, `PaperLib.Algebra.SatisfiesTF3`, `PaperLib.Algebra.SatisfiesTF4`, `PaperLib.Algebra.satisfiesTF1_iff_satisfiesTF2`, `PaperLib.Algebra.satisfiesTF2_iff_forall_isFinDimTorsionClass_eq_gen`, `PaperLib.Algebra.satisfiesTF2_iff_satisfiesTF3`, `PaperLib.Algebra.SatisfiesTF4.satisfiesTF3`, `PaperLib.Algebra.satisfiesTF4_of_satisfiesTF2_of_satisfiesTF3`, `PaperLib.Algebra.tfae_tf`: torsion-finiteness conditions and unconditional four-way equivalence.
- `PaperLib.Algebra.satisfiesTF1_self`, `PaperLib.Algebra.satisfiesTF2_self`, `PaperLib.Algebra.satisfiesTF3_self`, `PaperLib.Algebra.satisfiesTF4_self`, `PaperLib.Algebra.tfae_tf_self`: verification of `(TF1)`–`(TF4)` for any field `Λ = k`.
- `PaperLib.Algebra.not_satisfiesTF1_polynomial_rat`, `PaperLib.Algebra.not_satisfiesTF2_polynomial_rat`, `PaperLib.Algebra.not_satisfiesTF3_polynomial_rat`, `PaperLib.Algebra.not_satisfiesTF4_polynomial_rat`, `PaperLib.Algebra.not_satisfiesTF4_int`: negative witnesses refuting `(TF1)`–`(TF4)`.

**Literature-linked results**

- *theorem, close match* — Pure monomorphicity of evalCofiniteQuotient, product-closure criteria for direct-limit closures of finite-dimensional classes, and equivalence of all torsion-pair finiteness and functorial-finiteness conditions. (31 declarations; Demonet, Iyama & Jasso 2019; Adachi, Iyama & Reiten 2014; Crawley-Boevey 1994; Prest 2009)

**Sources**: [Prest 2009](https://doi.org/10.1017/cbo9781139644242), *Purity, Spectra and Localisation*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Demonet, Iyama & Jasso 2019](https://doi.org/10.1093/imrn/rnx135), *τ-tilting finite algebras, bricks, and g-vectors*; [Crawley-Boevey 1994](https://doi.org/10.1080/00927879408824927), *Locally finitely presented additive categories*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*


