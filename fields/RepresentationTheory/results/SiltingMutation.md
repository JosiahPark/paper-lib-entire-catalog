# Silting Mutation

Area `PaperLib.RepresentationTheory.SiltingMutation` of DeepMind's PaperLib: 6 modules, 383 public theorems, 92 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicEnhancement` | 64 | Algebraic Triangulated Categories and Frobenius Enhancements |
| `Defs` | 67 | Additive Closure, Presilting, Silting, and Tilting Objects |
| `MinimalApproximation` | 65 | Left and Right Minimal Morphisms, Minimal Approximations, and Fitting's Lemma |
| `Mutation` | 25 | Aihara–Iyama Left and Right Silting Mutation and Two-Term Mutation Cones |
| `ShiftedHom` | 60 | Shifted Morphism Formulas and Bounded Two-Term Subcategory |
| `TwoTerm` | 102 | Two-Term Cochain and Homotopy Complexes |

### Algebraic Triangulated Categories and Frobenius Enhancements

`PaperLib.RepresentationTheory.SiltingMutation.AlgebraicEnhancement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SiltingMutation/AlgebraicEnhancement.lean) · 64 public theorems · 30 definitions · 1,488 lines

This module formalizes Keller's notion of an `R`-linear *algebraic triangulated category* (`CategoryTheory.Triangulated.FrobeniusEnhancement` and `CategoryTheory.Triangulated.IsAlgebraicTriangulated`) via Frobenius exact enhancements and constructs the componentwise-split Frobenius enhancement of the bounded homotopy category `TauCeti.HomotopyCategory.Bounded C` for every `R`-linear preadditive category `C` with a zero object and binary biproducts.

**Main declarations**

- `CategoryTheory.Triangulated.FrobeniusEnhancement`, `CategoryTheory.Triangulated.IsAlgebraicTriangulated`, `CategoryTheory.Triangulated.FrobeniusEnhancement.isTriangulatedTarget`: bundled `R`-linear Frobenius exact enhancement `(ExactCat, exact, isFrobenius, toTarget)` of a pretriangulated category `T`, its propositional existence predicate `IsAlgebraicTriangulated`, and transport of Verdier's octahedral axiom `IsTriangulated T` from Happel's theorem.
- `CategoryTheory.Triangulated.FrobeniusEnhancement.ofFrobenius`, `CategoryTheory.Triangulated.FrobeniusEnhancement.transEquiv`, `CategoryTheory.Triangulated.FrobeniusEnhancement.karoubi`, `CategoryTheory.Triangulated.FrobeniusEnhancement.fullSubcategory`: tautological enhancement of any Frobenius projective stable category, invariance under `R`-linear triangulated equivalences, upgrade of the Frobenius carrier to its idempotent-complete Karoubi envelope when `[IsIdempotentComplete T]`, and restriction to any isomorphism-closed triangulated full subcategory `P.FullSubcategory` (covering thick subcategories `thick_T(S)`).
- `CochainComplex.instContainsZeroBounded`, `CochainComplex.isExtensionClosed_bounded`, `CochainComplex.instIsClosedUnderBinaryProductsBounded`, `CochainComplex.Bounded.splitExactStructure`, `CochainComplex.Bounded.splitExactStructure_isFrobenius`: extension closure of bounded cochain complexes in the componentwise-split exact structure on `CochainComplex C ℤ` and proof that the induced componentwise-split exact structure on `CochainComplex.Bounded C` is Frobenius, with projective-injective objects precisely the contractible bounded complexes.
- `CochainComplex.Bounded.splitStableToHomotopy`, `CochainComplex.Bounded.splitStableToHomotopyCommShift`, `CochainComplex.Bounded.splitStableToHomotopy_isTriangulated`, `TauCeti.HomotopyCategory.Bounded.frobeniusEnhancement`, `TauCeti.HomotopyCategory.Bounded.isAlgebraicTriangulated`, `TauCeti.HomotopyCategory.Bounded.boundedProjectiveFrobeniusEnhancement`, `TauCeti.HomotopyCategory.Bounded.isAlgebraicTriangulated_bounded_finiteProjectiveModules`, `TauCeti.HomotopyCategory.Bounded.boundedAdditiveClosureFrobeniusEnhancement`, `TauCeti.HomotopyCategory.Bounded.isAlgebraicTriangulated_bounded_additiveClosure`: `R`-linear triangulated equivalence identifying `(CochainComplex.Bounded.splitExactStructure C).ProjectiveStableCategory` with `TauCeti.HomotopyCategory.Bounded C`, yielding the canonical `R`-linear Frobenius enhancement of `K^b(C)` and its specializations to `K^b(proj-A)` and `K^b(add(M))`.
- `CategoryTheory.Triangulated.exists_nontrivial_algebraic_bounded_finiteProjectiveModules`: concrete example on `K^b(proj-ℤ)` combining `IsAlgebraicTriangulated`, `IsIdempotentComplete`, and a nonzero classical tilting generator.

**Sources**: [Happel 1988](https://openalex.org/W6997065410), *Triangulated Categories in the Representation Theory of Finite Dimensional Algebras*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*


### Additive Closure, Presilting, Silting, and Tilting Objects

`PaperLib.RepresentationTheory.SiltingMutation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SiltingMutation/Defs.lean) · 67 public theorems · 6 definitions · 945 lines

This module develops the foundational categorical theory of additive closures `TauCeti.additiveClosure`, presilting, pretilting, silting, and tilting objects in pretriangulated and triangulated categories, full-subcategory transfer along fully faithful additive and shift-commuting functors, symmetric Hom-duality criteria equating silting and tilting, and the full faithfulness and pretilting shift-orthogonality of single-degree complexes in the homotopy category.

**Main declarations**

- `CategoryTheory.Functor.finrank_hom_eq`: preservation of Hom-space vector-space dimension along any fully faithful scalar-linear additive functor over a division ring.
- `TauCeti.additiveClosure_zero`, `TauCeti.instContainsZeroAdditiveClosure`, `TauCeti.additiveClosure_biprod`, `TauCeti.additiveClosure_biproduct_of_finite`, `TauCeti.hom_eq_zero_of_additiveClosure_right`, `TauCeti.hom_eq_zero_of_additiveClosure_left`, `TauCeti.additiveClosure_mono`, `TauCeti.additiveClosure_shift`, `TauCeti.additiveClosure_le_triangEnvelope`, `TauCeti.additiveClosure_map_iff`: closure, vanishing, monotonicity, shift, triangulated-envelope, and fully faithful transfer properties for `TauCeti.additiveClosure`.
- `ModuleCat.not_isZero_int`, `ModuleCat.not_isZero_int_biprod`, `ModuleCat.isEmpty_iso_int_biprod`, `ModuleCat.hom_zmod_two_int_eq_zero`, `TauCeti.additiveClosure_int_biprod`, `TauCeti.not_additiveClosure_zero_int`, `TauCeti.exists_nontrivial_additiveClosure`, `TauCeti.exists_nontrivial_not_additiveClosure`: concrete `ModuleCat ℤ` propositions and nontrivial positive and negative witnesses for `TauCeti.additiveClosure`.
- `CategoryTheory.Triangulated.IsPresilting`, `CategoryTheory.Triangulated.IsPretilting`, `CategoryTheory.Triangulated.IsSilting`, `CategoryTheory.Triangulated.IsTilting`: presilting, pretilting, silting, and tilting objects in categories with `ℤ`-shifts and pretriangulated categories, together with retract, isomorphism, and binary-biproduct characterizations (`CategoryTheory.Triangulated.isPresilting_biprod_iff`, `CategoryTheory.Triangulated.isPretilting_biprod_iff`).
- `CategoryTheory.Triangulated.isPresilting_map_iff`, `CategoryTheory.Triangulated.isPretilting_map_iff`, `CategoryTheory.Triangulated.isClassicalGenerator_singleton_fullSubcategory_iff`, `CategoryTheory.Triangulated.isSilting_fullSubcategory_iff`, `CategoryTheory.Triangulated.isTilting_fullSubcategory_iff`: functorial and full-subcategory transfer of presilting, pretilting, classical generation, silting, and tilting.
- `CategoryTheory.Triangulated.isPretilting_iff_isPresilting_of_subsingleton_hom_symm`, `CategoryTheory.Triangulated.isTilting_iff_isSilting_of_subsingleton_hom_symm`, `CategoryTheory.Triangulated.isPretilting_iff_isPresilting_of_linearEquiv_dual`, `CategoryTheory.Triangulated.isTilting_iff_isSilting_of_linearEquiv_dual`: coincidence of pretilting with presilting and tilting with silting under symmetric Hom-vanishing or linear Hom-duality.
- `HomotopyCategory.not_isZero_single_int`, `CategoryTheory.Triangulated.isTilting_single_int_zero_triangEnvelope`, `CategoryTheory.Triangulated.not_isPresilting_single_int_biprod_shift`, `CategoryTheory.Triangulated.exists_nontrivial_isTilting`, `CategoryTheory.Triangulated.exists_nontrivial_isSilting`, `CategoryTheory.Triangulated.exists_nontrivial_isPresilting`, `CategoryTheory.Triangulated.exists_nontrivial_isPretilting`, `CategoryTheory.Triangulated.exists_nontrivial_not_isPresilting`, `CategoryTheory.Triangulated.exists_nontrivial_not_isPretilting`, `CategoryTheory.Triangulated.exists_nontrivial_not_isSilting`, `CategoryTheory.Triangulated.exists_nontrivial_not_isTilting`: concrete `K(Mod-ℤ)` tilting and non-presilting propositions and nontrivial witnesses in triangulated categories.
- `HomotopyCategory.singleFunctor_map_surjective`, `HomotopyCategory.singleFunctor_map_injective`, `HomotopyCategory.singleFunctorFullyFaithful`, `HomotopyCategory.instFullSingleFunctor`, `HomotopyCategory.instFaithfulSingleFunctor`, `HomotopyCategory.isPretilting_singleFunctor_obj`, `HomotopyCategory.isPresilting_singleFunctor_obj`: full faithfulness and pretilting/presilting shift-orthogonality of `HomotopyCategory.singleFunctor`.

**Sources**: [Aihara & Iyama 2012](https://doi.org/10.1112/jlms/jdr055), *Silting mutation in triangulated categories*; [Koenig & Yang 2014](https://doi.org/10.4171/dm/451), *Silting objects, simple-minded collections, t-structures and co-t-structures for finite-dimensional algebras*; [Happel 1988](https://openalex.org/W6997065410), *Triangulated Categories in the Representation Theory of Finite Dimensional Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Left and Right Minimal Morphisms, Minimal Approximations, and Fitting's Lemma

`PaperLib.RepresentationTheory.SiltingMutation.MinimalApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SiltingMutation/MinimalApproximation.lean) · 65 public theorems · 8 definitions · 812 lines

This module develops the categorical theory of left and right minimal morphisms, left and right minimal $\mathcal{P}$-approximations (`IsLeftMinimalApproximation`, `IsRightMinimalApproximation`), uniqueness up to canonical isomorphism under/over the approximated object, single-generator factorization and full-subcategory transfer for `TauCeti.additiveClosure` approximations, and the bidirectional Fitting's lemma characterization of indecomposability via locality of endomorphism rings in idempotent-complete linear categories over commutative Artinian rings. Concrete $\mathbb{Z}/4\mathbb{Z}$-module models in `ModuleCat.{0} (ZMod 4)` witness both the existence of non-zero, non-isomorphism minimal approximations and the strict separation between approximations and minimal approximations.

**Main declarations**

- `CategoryTheory.isLeftMinimal_of_epi`, `CategoryTheory.isRightMinimal_of_mono`, `CategoryTheory.isLeftMinimal_map_iff`, `CategoryTheory.isRightMinimal_map_iff`: epimorphism/monomorphism specializations and preservation/reflection along fully faithful functors for `PaperLib.CategoryTheory.IsLeftMinimal` and `PaperLib.CategoryTheory.IsRightMinimal`.
- `CategoryTheory.isoOfBiIsIso`: upgrades a pair of morphisms $u : Q_1 \to Q_2$ and $v : Q_2 \to Q_1$ whose two composites $u \circ v$ and $v \circ u$ are isomorphisms into an isomorphism $Q_1 \cong Q_2$.
- `CategoryTheory.isLocalRing_end_iff_indecomposable`, `CategoryTheory.indecomposable_map_iff`: Fitting's lemma equivalence between `IsLocalRing (End X)` and `Indecomposable X` in an idempotent-complete linear category over a commutative Artinian ring, together with transfer of `Indecomposable` along fully faithful additive functors out of idempotent-complete categories.
- `CategoryTheory.ObjectProperty.IsLeftMinimalApproximation`, `CategoryTheory.ObjectProperty.IsRightMinimalApproximation`, `CategoryTheory.ObjectProperty.isoOfIsLeftMinimalApproximation`, `CategoryTheory.ObjectProperty.isoOfIsRightMinimalApproximation`: left and right minimal $\mathcal{P}$-approximations and canonical uniqueness isomorphisms under/over the approximated object.
- `CategoryTheory.ObjectProperty.isLeftApproximation_additiveClosure_iff`, `CategoryTheory.ObjectProperty.isRightApproximation_additiveClosure_iff`, `CategoryTheory.ObjectProperty.isLeftMinimalApproximation_additiveClosure_map_iff`, `CategoryTheory.ObjectProperty.isRightMinimalApproximation_additiveClosure_map_iff`: single-object factorization criteria and full-subcategory transfer for approximations with respect to `TauCeti.additiveClosure Q`.
- `ModuleCat.spanTwoZModFour`, `ModuleCat.inclSpanTwoHom`, `ModuleCat.projSpanTwoHom`, `ModuleCat.isLeftMinimalApproximation_inclSpanTwoHom`, `ModuleCat.isLeftApproximation_zmod_four_biprod_inl`, `ModuleCat.not_isLeftMinimal_zmod_four_biprod_inl`, `ModuleCat.isRightMinimalApproximation_projSpanTwoHom`, `ModuleCat.isRightApproximation_zmod_four_biprod_fst`, `ModuleCat.not_isRightMinimal_zmod_four_biprod_fst`: concrete `ModuleCat (ZMod 4)` minimal and non-minimal `TauCeti.additiveClosure` approximations.

**Sources**: [Auslander & Smalø 1980](https://doi.org/10.1016/0021-8693(80)90113-1), *Preprojective modules over Artin algebras*; [Aihara & Iyama 2012](https://doi.org/10.1112/jlms/jdr055), *Silting mutation in triangulated categories*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Aihara–Iyama Left and Right Silting Mutation and Two-Term Mutation Cones

`PaperLib.RepresentationTheory.SiltingMutation.Mutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SiltingMutation/Mutation.lean) · 25 public theorems · 0 definitions · 854 lines

This module proves the main theorem of Aihara and Iyama on left and right mutation of presilting and silting objects in pretriangulated and triangulated categories, together with its specialization to two-term mapping-cone complexes in the homotopy category `HomotopyCategory C (.up ℤ)`.

**Main declarations**

- `CategoryTheory.Triangulated.isPresilting_left_mutation`, `CategoryTheory.Triangulated.generates_left_mutation`, `CategoryTheory.Triangulated.isSilting_left_mutation`, `CategoryTheory.Triangulated.not_additiveClosure_of_left_mutation`, `CategoryTheory.Triangulated.not_isZero_of_left_mutation`, `CategoryTheory.Triangulated.isLocalRing_end_of_left_mutation`, `CategoryTheory.Triangulated.indecomposable_of_left_mutation`: Aihara–Iyama left silting mutation along a distinguished triangle `X ⟶ Q' ⟶ Y ⟶ X⟦1⟧`.
- `CategoryTheory.Triangulated.isPresilting_right_mutation`, `CategoryTheory.Triangulated.generates_right_mutation`, `CategoryTheory.Triangulated.isSilting_right_mutation`, `CategoryTheory.Triangulated.not_additiveClosure_of_right_mutation`, `CategoryTheory.Triangulated.not_isZero_of_right_mutation`, `CategoryTheory.Triangulated.isLocalRing_end_of_right_mutation`, `CategoryTheory.Triangulated.indecomposable_of_right_mutation`: Aihara–Iyama right silting mutation along a distinguished triangle `Y' ⟶ Q' ⟶ X ⟶ Y'⟦1⟧`.
- `HomotopyCategory.isLeftApproximation_singleFunctor_zero`, `HomotopyCategory.isLeftMinimalApproximation_singleFunctor_zero`, `HomotopyCategory.isRightApproximation_singleFunctor_zero`, `HomotopyCategory.isRightMinimalApproximation_singleFunctor_zero`: preservation and reflection of left and right (minimal) `TauCeti.additiveClosure`-approximations along `HomotopyCategory.singleFunctor C 0`.
- `HomotopyCategory.isPresilting_twoTerm_biprod_single`, `HomotopyCategory.not_additiveClosure_twoTerm`, `HomotopyCategory.isLocalRing_end_twoTerm`, `HomotopyCategory.indecomposable_twoTerm`, `HomotopyCategory.isSilting_twoTerm_fullSubcategory`: two-term left silting mutation cones in `HomotopyCategory C (.up ℤ)` and its retract-stable triangulated full subcategories.
- `HomotopyCategory.exists_nontrivial_twoTerm_silting_mutation`, `CategoryTheory.Triangulated.exists_nontrivial_right_silting_mutation`: domain-authentic non-vacuity witnesses on `ModuleCat.{0} (ZMod 4)`.

**Sources**: [Aihara & Iyama 2012](https://doi.org/10.1112/jlms/jdr055), *Silting mutation in triangulated categories*; [Happel 1988](https://openalex.org/W6997065410), *Triangulated Categories in the Representation Theory of Finite Dimensional Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Shifted Morphism Formulas and Bounded Two-Term Subcategory

`PaperLib.RepresentationTheory.SiltingMutation.ShiftedHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SiltingMutation/ShiftedHom.lean) · 60 public theorems · 32 definitions · 1,177 lines

This module computes shifted morphism groups and modules between two-term homotopy complexes `HomotopyCategory.twoTerm` in degrees `-1`, `+1`, and `|n| ≥ 2` in `K(C)`, derives single-degree criteria for `CategoryTheory.Triangulated.IsPresilting` and `CategoryTheory.Triangulated.IsPretilting`, and lifts the two-term object, morphism, distinguished-triangle, and shifted-Hom calculus to `TauCeti.HomotopyCategory.Bounded C` and its two-term subcategory `K^{[-1,0]}(C)` (`TauCeti.HomotopyCategory.Bounded.IsTwoTerm`).

**Main declarations**

- `HomotopyCategory.twoTermNegShiftAddSubgroup`, `HomotopyCategory.twoTermNegShiftSubmodule`, `HomotopyCategory.twoTermHomShiftNegOneOf`, `HomotopyCategory.twoTermHomShiftNegOneAddEquiv`, `HomotopyCategory.twoTermHomShiftNegOneLinearEquiv`: Xie–Yang–Zhang degree-`(-1)` shifted-Hom subgroup/submodule `{ u : T₀ ⟶ U₁ | dT ≫ u = 0 ∧ u ≫ dU = 0 }` and equivalences with `twoTerm dT ⟶ (twoTerm dU)⟦-1⟧`.
- `HomotopyCategory.twoTermShiftOneAddSubgroup`, `HomotopyCategory.twoTermShiftOneSubmodule`, `HomotopyCategory.twoTermHomShiftOneAddHom`, `HomotopyCategory.twoTermHomShiftOneLinearMap`, `HomotopyCategory.twoTermHomShiftOneQuotAddEquiv`, `HomotopyCategory.twoTermHomShiftOneQuotLinearEquiv`, `HomotopyCategory.forall_hom_twoTerm_shift_one_eq_zero_iff`: degree-`(+1)` quotient formulas.
- `HomotopyCategory.hom_twoTerm_shift_eq_zero_of_ge_two`, `HomotopyCategory.hom_twoTerm_shift_eq_zero_of_le_neg_two`, `HomotopyCategory.isPresilting_twoTerm_iff`, `HomotopyCategory.isPretilting_twoTerm_iff`: higher-shift vanishing (`|n| ≥ 2`) and single-degree presilting/pretilting criteria.
- `CochainComplex.twoTermZeroRightIsoSingleZeroShiftOne`, `TauCeti.HomotopyCategory.Bounded.IsTwoTerm`, `TauCeti.HomotopyCategory.Bounded.twoTerm`, `TauCeti.HomotopyCategory.Bounded.twoTermHom`, `TauCeti.HomotopyCategory.Bounded.twoTermZeroIsoSingleZero`, `TauCeti.HomotopyCategory.Bounded.twoTermZeroRightIsoSingleZeroShiftOne`, `TauCeti.HomotopyCategory.Bounded.twoTermDistinguishedTriangle`, and bounded shifted-Hom APIs.
- `ModuleCat.mulTwoZModFourEnd`, `TauCeti.HomotopyCategory.Bounded.nontrivial_twoTerm_mulTwoZModFourEnd_shift_neg_one`, `TauCeti.HomotopyCategory.Bounded.not_isPretilting_twoTerm_mulTwoZModFourEnd`: domain-authentic `ModuleCat.{0} (ZMod 4)` non-vacuity witnesses.

**Sources**: [Adachi, Iyama & Reiten 2012](https://arxiv.org/abs/1210.1036), *τ-tilting theory*; [Aihara & Iyama 2012](https://doi.org/10.1112/jlms/jdr055), *Silting mutation in triangulated categories*; [Happel 1988](https://openalex.org/W6997065410), *Triangulated Categories in the Representation Theory of Finite Dimensional Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Two-Term Cochain and Homotopy Complexes

`PaperLib.RepresentationTheory.SiltingMutation.TwoTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SiltingMutation/TwoTerm.lean) · 102 public theorems · 16 definitions · 1,048 lines

This module develops two-term cochain complexes $P_1 \xrightarrow{d} P_0$ concentrated in cohomological degrees $-1$ and $0$ together with their boundedness, morphism, homotopy, and mapping-cone calculus in both $\mathrm{Ch}(C)$ and the homotopy category $K(C)$.

**Main declarations**

- `CochainComplex.IsTwoTerm`, `HomotopyCategory.IsTwoTerm`, `CochainComplex.IsTwoTerm.bounded`: two-term predicates, isomorphism invariance, and strict boundedness.
- `CochainComplex.twoTerm`, `CochainComplex.twoTermXNegOneIso`, `CochainComplex.twoTermXZeroIso`, `CochainComplex.bounded_twoTerm`, `CochainComplex.twoTermFNegOne`, `CochainComplex.twoTermFZero`, `CochainComplex.twoTermHom`: explicit two-term cochain complexes, degree identifications, boundedness, and cochain morphisms.
- `CochainComplex.nonempty_homotopy_twoTerm_iff`, `CochainComplex.nonempty_homotopy_twoTermHom_iff`: characterization of two-term homotopies by a single morphism $h : P_0 \to Q_1$.
- `CochainComplex.twoTermZeroIsoSingleZero`, `CochainComplex.mappingConeSingleZeroComponentIso`, `CochainComplex.mappingConeSingleZeroIso`: degree-$0$ and mapping-cone isomorphisms in $\mathrm{Ch}(C)$.
- `HomotopyCategory.twoTerm`, `HomotopyCategory.bounded_twoTerm`, `HomotopyCategory.twoTermHom`, `HomotopyCategory.twoTermHom_eq_iff`, `HomotopyCategory.twoTermHom_eq_zero_iff`, `HomotopyCategory.exists_twoTermHom`: two-term objects and morphisms in $K(C)$, membership in `TauCeti.HomotopyCategory.bounded`, and homotopy-equality / null-homotopy criteria.
- `HomotopyCategory.twoTermZeroIsoSingleZero`, `HomotopyCategory.mappingConeSingleZeroIso`, `HomotopyCategory.twoTermDistinguishedTriangle`: canonical isomorphisms and the distinguished triangle $P_1[0] \xrightarrow{f[0]} P_0[0] \to \mathrm{twoTerm}(f) \to P_1[0][1]$ in $K(C)$.
- `CochainComplex.twoTerm_id_int_d_ne_zero`, `CochainComplex.not_isTwoTerm_single_int_one`, `HomotopyCategory.isTwoTerm_single_int_zero`, `HomotopyCategory.not_isTwoTerm_single_int_one`, `CochainComplex.exists_nontrivial_cochainComplex_isTwoTerm`, `CochainComplex.exists_nontrivial_not_cochainComplex_isTwoTerm`, `HomotopyCategory.exists_nontrivial_homotopyCategory_isTwoTerm`, `HomotopyCategory.exists_nontrivial_not_homotopyCategory_isTwoTerm`: concrete `Mod-ℤ` propositions and domain-authentic witnesses.

**Sources**: [Adachi, Iyama & Reiten 2012](https://arxiv.org/abs/1210.1036), *τ-tilting theory*; [Aihara & Iyama 2012](https://doi.org/10.1112/jlms/jdr055), *Silting mutation in triangulated categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Happel 1988](https://openalex.org/W6997065410), *Triangulated Categories in the Representation Theory of Finite Dimensional Algebras*


