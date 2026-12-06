# Preadditive

Area `PaperLib.CategoryTheory.Preadditive` of DeepMind's PaperLib: 9 modules, 606 public theorems, 145 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveHull` | 74 | Linearization, Matrix Envelopes, and the Additive Hull of a Category |
| `CatCenter` | 42 | Categorical Centers, Morita Envelope Invariance, and Module Category Centers |
| `CenterInductionRelInterop/MonoidalCenterInductionRelCatBridge` | 100 | Bridge between Drinfeld Center Induction Mates and Monoidal `RelCat` |
| `ConnesMixedBorelHPL/ConnesMixedComplexBorelPositiveGysinHPLModel` | 75 | Connes Mixed Complexes, Positive Borel `S¹` Gysin Triangle, and Equivariant HPL Model |
| `HomEquiv` | 44 | Additive Group Equivalences of Morphism Spaces in Preadditive Categories |
| `HomotopyIdeal` | 24 | Arrow Homotopy Morphism Ideals and Separation Witnesses |
| `MorphismIdeal` | 84 | Complete Quantale of Morphism Ideals, Residuation, and Envelopes |
| `PrecoveringIdeal` | 72 | Pushforward Morphism Ideals, Precovering Ideals, and Adjoint Transport |
| `SingleObj` | 91 | Single-Object Preadditive Categories, Universal Property, and Intrinsicness |

### Linearization, Matrix Envelopes, and the Additive Hull of a Category

`PaperLib.CategoryTheory.Preadditive.AdditiveHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Preadditive/AdditiveHull.lean) · 74 public theorems · 25 definitions · 1,002 lines

This module constructs the `ℤ`-linearization `FreePreadditive C` of an arbitrary category `C`, establishes the universe-polymorphic universal property of the matrix envelope `Mat_ C` of a preadditive category, and defines the additive hull `AdditiveHull C := Mat_ (FreePreadditive C)` together with its universal equivalence and local `w`-smallness preservation.

**Main declarations**

- `CategoryTheory.FreePreadditive`: the `ℤ`-linearization of a category `C`, with morphism groups `FreeAbelianGroup (X.as ⟶ Y.as)`, preadditive structure, and canonical faithful embedding `CategoryTheory.FreePreadditive.of`.
- `CategoryTheory.FreePreadditive.liftFunctor`, `CategoryTheory.FreePreadditive.liftNatTrans`, `CategoryTheory.FreePreadditive.additiveFunctorEquivalence`: universal extension of functors `C ⥤ D` into an arbitrary preadditive category `D` (in independent universes) to additive functors `FreePreadditive C ⥤+ D`, yielding `(FreePreadditive C ⥤+ D) ≌ (C ⥤ D)`.
- `CategoryTheory.FreePreadditive.locallySmall_iff`: `FreePreadditive C` is `w`-locally small if and only if `C` is `w`-locally small.
- `CategoryTheory.Mat_.liftAdditive`, `CategoryTheory.Mat_.additiveFunctorEquivalence`, `CategoryTheory.Mat_.locallySmall_iff`: universe-polymorphic lifting of additive functors to categories with finite biproducts `(Mat_ C ⥤+ D) ≌ (C ⥤+ D)` and local `w`-smallness invariance of `Mat_ C`.
- `CategoryTheory.AdditiveHull`, `CategoryTheory.AdditiveHull.of`, `CategoryTheory.AdditiveHull.precomp`, `CategoryTheory.AdditiveHull.functorEquivalence`, `CategoryTheory.AdditiveHull.locallySmall_iff`: the additive hull `add(C)` of an arbitrary category `C`, its canonical faithful embedding, universal equivalence `(AdditiveHull C ⥤+ A) ≌ (C ⥤ A)` for preadditive categories `A` with finite biproducts, and local `w`-smallness invariance.

**Literature-linked results**

- *theorem, close match* — Universal equivalence identifying additive functors out of the matrix envelope Mat_ C (and AdditiveHull C) with functors into an additive target category. (2 declarations; Kashiwara & Schapira 2006; Mitchell 1972)

**Sources**: [Mitchell 1972](https://doi.org/10.1016/0001-8708(72)90002-3), *Rings with several objects*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Categorical Centers, Morita Envelope Invariance, and Module Category Centers

`PaperLib.CategoryTheory.Preadditive.CatCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Preadditive/CatCenter.lean) · 42 public theorems · 11 definitions · 676 lines

For a category `C`, Mathlib's `CategoryTheory.CatCenter C` (`End (𝟭 C)`) is the commutative monoid of natural endomorphisms of the identity functor `𝟭 C`. When `C` is preadditive, objectwise addition and negation make `CatCenter C` a commutative ring (`CategoryTheory.CatCenter.instCommRingCatCenter`) whose ring homomorphisms `R →+* CatCenter C` parameterize `R`-linear enrichments of `C`.

**Main declarations**

- `CategoryTheory.CatCenter.instCommMonoidCatCenter`, `CategoryTheory.CatCenter.instCommRingCatCenter`: commutative monoid and commutative ring instances on `CatCenter C`.
- `CategoryTheory.CatCenter.app_nsmul`, `CategoryTheory.CatCenter.app_zsmul`, `CategoryTheory.CatCenter.app_natCast`, `CategoryTheory.CatCenter.app_intCast`, `CategoryTheory.CatCenter.app_sum`, `CategoryTheory.CatCenter.app_pow`: objectwise evaluation of ring and monoid operations on `CatCenter C`.
- `CategoryTheory.CatCenter.evalEndRingHom`, `CategoryTheory.CatCenter.evalEndRingHom_mem_center`, `CategoryTheory.CatCenter.evalCenterRingHom`: central endomorphism evaluation homomorphisms.
- `CategoryTheory.SingleObj.catCenterRingEquiv`, `CategoryTheory.SingleObj.catCenterCommRingEquiv`: ring equivalences `CatCenter (SingleObj R) ≃+* Subring.center R` and `CatCenter (SingleObj R) ≃+* R`.
- `CategoryTheory.CatCenter.prodFromFactors`, `CategoryTheory.CatCenter.prodRingEquiv_toRingHom`, `CategoryTheory.CatCenter.not_nonempty_ringEquiv_prod_discrete_pempty`: unconditional Cartesian product center ring homomorphism, compatibility with `CatCenter.prodRingEquiv`, and empty-factor sharpness witness (alongside re-exported `CatCenter.opRingEquiv`, `CatCenter.prodRingEquiv`, and `Equivalence.catCenterRingEquiv` from `PaperLib.CategoryTheory.Equivalence.Center`).
- `CategoryTheory.Mat_.diagEnd`, `CategoryTheory.Mat_.catCenterRingEquiv`: diagonal central matrix action and Morita invariance `CatCenter C ≃+* CatCenter (Mat_ C)`.
- `CategoryTheory.Idempotents.Karoubi.catCenterRingEquiv`: Morita invariance `CatCenter C ≃+* CatCenter (Idempotents.Karoubi C)`.
- `ModuleCat.catCenterRingEquiv`, `ModuleCat.catCenterCommRingEquiv`, `ModuleCat.instNontrivialCatCenterMatrixFinTwoInt`, `ModuleCat.injective_evalEndRingHom_matrix_fin_two_int`, `ModuleCat.not_surjective_evalEndRingHom_matrix_fin_two_int`, `ModuleCat.center_end_matrix_fin_two_int_ne_top`: center of `ModuleCat.{u} R` and noncommutative $2 \times 2$ integer matrix strictness witnesses.

**Literature-linked results**

- *theorem, close match* — Center of ModuleCat R is isomorphic as a commutative ring to the center Z(R) of the base ring R. (3 declarations; Mitchell 1972; Weibel 1994)

**Sources**: [Mitchell 1972](https://doi.org/10.1016/0001-8708(72)90002-3), *Rings with several objects*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Bridge between Drinfeld Center Induction Mates and Monoidal `RelCat`

`PaperLib.CategoryTheory.Preadditive.CenterInductionRelInterop.MonoidalCenterInductionRelCatBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Preadditive/CenterInductionRelInterop/MonoidalCenterInductionRelCatBridge.lean) · 100 public theorems · 4 definitions · 1,194 lines

This module develops two complementary bridges around Frobenius reciprocity and rigid adjoint mates in monoidal categories, proven entirely under standard Lean axioms:

1. **Drinfeld center induction mates (`CategoryTheory.Center.inductionMate`, `inductionTerm`, `induction`)**: upgrades `Center.inductionMate k Y` to a `k`-linear equivalence `centerInductionMateEquiv : (Y ⊗ B ⟶ A) ≃ₗ[k] (Aᘁ ⊗ Y ⟶ Bᘁ)`, establishes the adjunction simplification identity `centerInductionMate_adjunction_simp` bridging it with `tensorLeftHomEquiv` and `tensorRightHomEquiv`, proves naturality in all three parameters (`Y`, `A`, `B`), unitor/evaluation/coevaluation compatibility, and provides a full linearity, dinaturality, and half-braiding component API for `Center.inductionTerm`, `Center.inductionSummand`, `Center.inductionObj`, and `Center.induction`.
2. **Monoidal `RelCat` calculus, canonical symmetric half-braiding, and relational Frobenius mates**: establishes the monoidal composition law `relCat_prodHom_monoidalComp` for `RelCat.prodHom`, bridges `RelCat.prodHom`, `RelCat.asType`, `RelCat.ofType`, `RelCat.topHom`, `RelCat.emptyHom`, and `RelCat.converseHom` (including the sharp `topHom ≫ topHom` nonempty vs. empty dichotomy), constructs the canonical symmetric half-braiding `relCat_symmetricHalfBraiding_canon` matching `(Center.ofBraided RelCat.{u}).obj X`, proves dagger-unitarity and exact self-duality in `Center RelCat.{u}` via `RelCat.selfExactPairing X`, builds the relational Frobenius mate `relCatFrobeniusMate` and its bijection `relCatFrobeniusMateEquiv` with full naturality and compatibility laws, and verifies non-vacuity on `ULift.{u} Bool`.

**Main declarations**

- `centerInductionMate_adjunction_simp`, `centerInductionMateEquiv`: adjunction equivalence and simplification law characterizing `Center.inductionMate`.
- `centerInductionTerm_zero_left`, `centerInductionTerm_zero_right`, `centerInductionTerm_add_left`, `centerInductionTerm_add_right`, `centerInductionTerm_smul_left`, `centerInductionTerm_smul_right`, `centerInduction_β_component_simp`, `centerInduction_forget_obj`, `centerInduction_forget_map`: companion API for `Center.inductionTerm`, `Center.inductionSummand`, and `Center.induction`.
- `relCat_prodHom_monoidalComp`, `relCat_topHom_comp_topHom_of_nonempty`, `relCat_topHom_comp_topHom_of_isEmpty`: monoidal composition and sharp relational dichotomies.
- `relCat_symmetricHalfBraiding_canon`, `relCat_symmetricHalfBraiding_rightDual_eq`, `relCatFrobeniusMate`, `relCatFrobeniusMateEquiv`: canonical symmetric half-braiding, center self-duality, and relational Frobenius mate on `RelCat.{u}`.

**Literature-linked results**

- *theorem, close match* — Rigid Frobenius mate equivalences underlying Drinfeld center induction and relational converse transposition. (3 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015; Bruguières & Virelizier 2011; Carboni & Walters 1987)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Bruguières & Virelizier 2011](https://doi.org/10.1090/s0002-9947-2011-05342-0), *Quantum double of Hopf monads and categorical centers*; [Carboni & Walters 1987](https://doi.org/10.1016/0022-4049(87)90121-6), *Cartesian bicategories I*


### Connes Mixed Complexes, Positive Borel `S¹` Gysin Triangle, and Equivariant HPL Model

`PaperLib.CategoryTheory.Preadditive.ConnesMixedBorelHPL.ConnesMixedComplexBorelPositiveGysinHPLModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Preadditive/ConnesMixedBorelHPL/ConnesMixedComplexBorelPositiveGysinHPLModel.lean) · 75 public theorems · 52 definitions · 1,471 lines

This module develops `ℤ`-graded Connes mixed complexes `(C_*, d, B)` (`deg d = -1`, `deg B = +1`, `d² = 0`, `B² = 0`, `d B + B d = 0`), the positive Borel `S¹`-equivariant complex `C^{S¹}_* = (C_* ⊗ R[u, u⁻¹] / u R[u], d + u B)` (`deg u = -2`), the functorial Gysin `I-S-B` long exact triangle and quasi-isomorphism invariance for bounded-below mixed complexes, the `S¹`-equivariant Homological Perturbation Lemma via `TauCeti.LinearSpecialContraction.perturb`, and cofinal filtered exhaustions with asymptotic linear index-slope recovery on the Hopf circle-bundle orbit model. All theorems are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`ConnesMixedComplex`, `d_comp_d`, `d_d_apply`, `B_comp_B`, `B_B_apply`, `d_comp_B_add_B_comp_d`, `d_B_add_B_d_apply`, `Hom`, `Hom.id`, `Hom.comp`, `id_f`, `comp_f`, `toChainComplex`, `toChainComplex_X`, `toChainComplex_d`, `toChainComplexMap`, `toChainComplexMap_f`, `toChainComplexMap_id`, `toChainComplexMap_comp`, `homology`, `totalSpace`, `totalDiff`, `totalDiff_lof`, `totalConnesB`, `totalConnesB_lof`, `isMixedPair_total`, `borelPositivePiece`, `borelPositiveDiff`, `borelPositiveDiff_lof_zero`, `borelPositiveDiff_lof_succ`, `borelPositiveDiff_shape`, `borelPositiveDiff_sq_zero`, `borelPositiveS1Complex`, `borelPositiveS1Complex_X`, `borelPositiveS1Complex_d`, `borelPositiveS1Homology`, `borelPositivePieceMap`, `borelPositivePieceMap_lof`, `borelPositivePieceMap_comm_diff`, `borelPositiveS1ComplexMap` …

**Literature-linked results**

- *theorem, close match* — Borel S¹-equivariant cyclic homology model and Homological Perturbation Lemma transfer for perturbed Connes mixed complexes. (2 declarations; Loday 1998; Jones 1987; Crainic 2004)

**Sources**: [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Kassel 1987](https://doi.org/10.1016/0021-8693(87)90086-x), *Cyclic homology, comodules, and mixed complexes*; [Jones 1987](https://doi.org/10.1007/bf01389424), *Cyclic homology and equivariant homology*; [Crainic 2004](https://doi.org/10.48550/arxiv.math/0403266), *On the perturbation lemma, and deformations*


### Additive Group Equivalences of Morphism Spaces in Preadditive Categories

`PaperLib.CategoryTheory.Preadditive.HomEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Preadditive/HomEquiv.lean) · 44 public theorems · 7 definitions · 409 lines

This module constructs canonical abelian group equivalences on morphism spaces in arbitrary preadditive categories induced by object isomorphisms, fully faithful additive functors, binary biproducts, `2 × 2` block biproducts, and indexed biproducts, together with functoriality and endomorphism-ring coherence lemmas.

**Main declarations**

- `CategoryTheory.Iso.homAddEquiv`, `CategoryTheory.Functor.map_homAddEquiv`, `CategoryTheory.Functor.mapAddHom_comp_homAddEquiv`: abelian group congruence of morphism spaces along object isomorphisms and its compatibility with arbitrary and additive functors.
- `CategoryTheory.Functor.FullyFaithful.mapAddEquiv`: abelian group isomorphism `(X ⟶ Y) ≃+ (F.obj X ⟶ F.obj Y)` for a fully faithful additive functor `F`, compatible with `CategoryTheory.Functor.FullyFaithful.ringEquivEnd`.
- `CategoryTheory.Limits.homBiprodAddEquiv`, `CategoryTheory.Limits.homToBiprodAddEquiv`, `CategoryTheory.Limits.biprodHomBiprodAddEquiv`: abelian group decompositions for morphisms out of, into, and between binary biproducts, compatible with `CategoryTheory.Limits.Biprod.ofComponents`.
- `CategoryTheory.Limits.homBiproductAddEquiv`, `CategoryTheory.Limits.homToBiproductAddEquiv`: abelian group decompositions for morphisms out of and into indexed biproducts `⨁ X`, expanding to finite sums when the index type is `Fintype`.

**Literature-linked results**

- *theorem, close match* — Additive Hom-group decompositions across finite biproducts in preadditive categories. (3 declarations; Mac Lane 1998; Weibel 1994)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Arrow Homotopy Morphism Ideals and Separation Witnesses

`PaperLib.CategoryTheory.Preadditive.HomotopyIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Preadditive/HomotopyIdeal.lean) · 24 public theorems · 12 definitions · 492 lines

This module constructs the left and right arrow-homotopy two-sided morphism ideals on `Arrow V` for an arbitrary preadditive category `V`, identifies their congruences with `Arrow.leftHomotopic V` and `Arrow.rightHomotopic V` as well as the kernel ideal of `RightFreyd.quotient V`, proves idempotence of object-factorization morphism ideals `ObjectProperty.factorIdeal`, and provides concrete nilpotence, self-annihilator, and local-versus-categorical product separation counterexamples, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.Preadditive.leftHomotopyIdeal`, `PaperLib.CategoryTheory.Preadditive.rightHomotopyIdeal`: two-sided morphism ideals of null-left-homotopic and null-right-homotopic morphisms in `Arrow V`.
- `PaperLib.MorphismIdeal.zmodFourTwoIdeal`: the two-sided morphism ideal generated by `2` in `SingleObj (ZMod 4)`.
- `PaperLib.MorphismIdeal.intArrowOne`, `PaperLib.MorphismIdeal.intArrowTwo`, `PaperLib.MorphismIdeal.intArrowFactorOneIdeal`: objects `(1 : ⋆ ⟶ ⋆)` and `(2 : ⋆ ⟶ ⋆)` in `Arrow (SingleObj ℤ)` and the factorization morphism ideal through `intArrowOne`.

**Main results**

- `PaperLib.CategoryTheory.Preadditive.rel_leftHomotopyIdeal`, `PaperLib.CategoryTheory.Preadditive.rel_rightHomotopyIdeal`, `PaperLib.CategoryTheory.Preadditive.kerIdeal_rightFreydQuotient`: congruence identifications and kernel ideal of `RightFreyd.quotient V`.
- `PaperLib.CategoryTheory.ObjectProperty.factorIdeal_mul_self`: idempotence `P.factorIdeal * P.factorIdeal = P.factorIdeal` of object-factorization ideals.
- `PaperLib.MorphismIdeal.zmodFourTwoIdeal_sq`, `PaperLib.MorphismIdeal.zmodFourTwoIdeal_leftAnnihilator`, `PaperLib.MorphismIdeal.zmodFourTwoIdeal_rightAnnihilator`: nontrivial square-zero self-annihilating morphism ideal in `SingleObj (ZMod 4)`.
- `PaperLib.MorphismIdeal.two_smul_id_mem_mul_endTwoSidedIdeal`, `PaperLib.MorphismIdeal.two_smul_id_notMem_span_mul_endTwoSidedIdeal`, `PaperLib.MorphismIdeal.span_mul_endTwoSidedIdeal_lt_mul_endTwoSidedIdeal`: strict separation between local corner ideal products in `End X` and categorical ideal products `(I * J)_X` on `Arrow (SingleObj ℤ)`.

**Literature-linked results**

- *theorem, close match* — Identification of the kernel ideal of the Freyd quotient with the right homotopy ideal and idempotence I² = I of object-factorization morphism ideals. (3 declarations; Fu, Guil Asensio, Herzog & Torrecillas 2013; Kelly 1964)

**Sources**: [Kelly 1964](https://doi.org/10.1017/s1446788700024071), *On the radical of a category*; [Fu, Guil Asensio, Herzog & Torrecillas 2013](https://doi.org/10.1016/j.aim.2013.05.020), *Ideal approximation theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Complete Quantale of Morphism Ideals, Residuation, and Envelopes

`PaperLib.CategoryTheory.Preadditive.MorphismIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Preadditive/MorphismIdeal.lean) · 84 public theorems · 12 definitions · 847 lines

This module develops the complete-lattice and unital integral quantale structure of two-sided morphism ideals `TauCeti.MorphismIdeal C` on an arbitrary preadditive category `C`, explicit morphism-level formulas for quantale residuations and annihilators, generated two-sided morphism ideals, endomorphism corner two-sided ideals, the single-object dictionary with `TwoSidedIdeal R`, and multiplicative order isomorphisms across `Cᵒᵖ`, `Mat_ C`, and `Idempotents.Karoubi C`.

**Main declarations**

- `TauCeti.MorphismIdeal.instCompleteLattice`: componentwise `CompleteLattice (MorphismIdeal C)` reusing `TauCeti.MorphismIdeal`'s `PartialOrder`, `Top`, `Bot`, `le_top`, and `bot_le`.
- `TauCeti.MorphismIdeal.instIsQuantale`: `IsQuantale (MorphismIdeal C)` witnessing two-sided distributivity of ideal multiplication over arbitrary suprema.
- `TauCeti.MorphismIdeal.mem_leftMulResiduation_hom`, `TauCeti.MorphismIdeal.mem_rightMulResiduation_hom`, `TauCeti.MorphismIdeal.mem_leftAnnihilator_hom`, `TauCeti.MorphismIdeal.mem_rightAnnihilator_hom`: morphism-level characterizations of `I ⇨ₗ J`, `I ⇨ᵣ J`, `I ⇨ₗ ⊥`, and `I ⇨ᵣ ⊥`.
- `TauCeti.MorphismIdeal.span`, `TauCeti.MorphismIdeal.span_hom_eq_closure`: generated morphism ideal and its explicit two-sided composite additive-closure formula.
- `TauCeti.MorphismIdeal.endTwoSidedIdeal`: corner ideal in `TwoSidedIdeal (End X)`.
- `CategoryTheory.SingleObj.morphismIdealOrderIso`: order isomorphism `MorphismIdeal (SingleObj R) ≃o TwoSidedIdeal R`.
- `TauCeti.MorphismIdeal.opOrderIso`, `TauCeti.MorphismIdeal.opMulEquiv`, `TauCeti.MorphismIdeal.matOrderIso`, `TauCeti.MorphismIdeal.matMulEquiv`, `TauCeti.MorphismIdeal.karoubiOrderIso`, `TauCeti.MorphismIdeal.karoubiMulEquiv`: order and monoid isomorphisms of morphism ideals on `Cᵒᵖ`, `Mat_ C`, and `Idempotents.Karoubi C`.

**Literature-linked results**

- *theorem, close match* — Lattice/quantale calculus of two-sided morphism ideals in preadditive categories and Morita invariance across matrix and Karoubi envelopes. (3 declarations; Kelly 1964; Mitchell 1972)

**Sources**: [Kelly 1964](https://doi.org/10.1017/s1446788700024071), *On the radical of a category*; [Mitchell 1972](https://doi.org/10.1016/0001-8708(72)90002-3), *Rings with several objects*; [Fu, Guil Asensio, Herzog & Torrecillas 2013](https://doi.org/10.1016/j.aim.2013.05.020), *Ideal approximation theory*


### Pushforward Morphism Ideals, Precovering Ideals, and Adjoint Transport

`PaperLib.CategoryTheory.Preadditive.PrecoveringIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Preadditive/PrecoveringIdeal.lean) · 72 public theorems · 12 definitions · 905 lines

This module develops the pushforward (image) construction `TauCeti.MorphismIdeal.mapIdeal` for two-sided morphism ideals along an additive functor, ideal-theoretic precovers and preenvelopes (`TauCeti.MorphismIdeal.IsPrecover`, `TauCeti.MorphismIdeal.IsPreenvelope`, `TauCeti.MorphismIdeal.IsPrecovering`, `TauCeti.MorphismIdeal.IsPreenveloping`), closure under binary joins and ideal products, and adjoint transport along additive adjunctions (Lemma `PC` in ideal approximation theory), together with concrete examples and non-examples on `SingleObj ℤ` and `SingleObj (Polynomial ℤ)`.

**Main declarations**

- `TauCeti.MorphismIdeal.mem_sup_hom_iff`, `TauCeti.MorphismIdeal.mem_hom_of_isZero_left`, `TauCeti.MorphismIdeal.mem_hom_of_isZero_right`, `TauCeti.MorphismIdeal.biprod_desc_mem`, `TauCeti.MorphismIdeal.biprod_lift_mem`, `TauCeti.MorphismIdeal.biprod_map_mem`: additive-join, zero-object, and binary-biproduct membership criteria for morphism ideals.
- `TauCeti.MorphismIdeal.mapIdeal`: pushforward two-sided morphism ideal `I.mapIdeal F` along an additive functor `F : C ⥤ D`, forming a Galois connection with `TauCeti.MorphismIdeal.comap` (`TauCeti.MorphismIdeal.mapIdeal_le_iff`).
- `TauCeti.MorphismIdeal.mapIdeal_hom_eq_closure`, `TauCeti.MorphismIdeal.mem_mapIdeal_hom_iff`: explicit two-sided composite additive-closure formula in general, collapsing to a single factorization `g ≫ F.map α ≫ h` whenever `C` has a zero object and binary biproducts.
- `TauCeti.MorphismIdeal.mapIdeal_mapIdeal_of_comp_iso_id`, `TauCeti.MorphismIdeal.comap_mapIdeal_of_comp_iso_id`, `TauCeti.MorphismIdeal.mapIdeal_mapIdeal_eq_bot_of_isZero`: round-trip and vanishing identities for pushforward ideals along composable additive functors.
- `TauCeti.MorphismIdeal.IsPrecover`, `TauCeti.MorphismIdeal.IsPreenvelope`, `TauCeti.MorphismIdeal.IsPrecovering`, `TauCeti.MorphismIdeal.IsPreenveloping`: ideal precovers, preenvelopes, precovering ideals, and preenveloping ideals, with opposite-category duality and closure under `⊥`, `⊤`, binary joins (`IsPrecovering.sup`, `IsPreenveloping.sup`), and ideal products (`IsPrecovering.mul`, `IsPreenveloping.mul`).
- `TauCeti.MorphismIdeal.IsPrecover.mapIdeal_of_adjunction`, `TauCeti.MorphismIdeal.IsPrecovering.mapIdeal_of_adjunction`, `TauCeti.MorphismIdeal.IsPreenvelope.mapIdeal_of_adjunction`, `TauCeti.MorphismIdeal.IsPreenveloping.mapIdeal_of_adjunction`: adjoint transport of precovers, precovering ideals, preenvelopes, and preenveloping ideals along additive adjunctions `F ⊣ G`.
- `TauCeti.MorphismIdeal.intPolyTwoXIdeal`, `TauCeti.MorphismIdeal.not_isPrecovering_intPolyTwoXIdeal`, `TauCeti.MorphismIdeal.not_isPreenveloping_intPolyTwoXIdeal`, `TauCeti.MorphismIdeal.not_isPrecover_zero_top_singleObj_int`, `TauCeti.MorphismIdeal.not_isPreenvelope_zero_top_singleObj_int`: concrete examples and non-examples on `SingleObj ℤ` and `SingleObj (Polynomial ℤ)`.

**Literature-linked results**

- *theorem, exact match* — Fu-Guil Asensio-Herzog-Torrecillas ideal approximation theory: precovers and preenvelopes for two-sided morphism ideals and separation witnesses. (3 declarations; Fu, Guil Asensio, Herzog & Torrecillas 2013)

**Sources**: [Fu, Guil Asensio, Herzog & Torrecillas 2013](https://doi.org/10.1016/j.aim.2013.05.020), *Ideal approximation theory*; [Kelly 1964](https://doi.org/10.1017/s1446788700024071), *On the radical of a category*


### Single-Object Preadditive Categories, Universal Property, and Intrinsicness

`PaperLib.CategoryTheory.Preadditive.SingleObj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Preadditive/SingleObj.lean) · 91 public theorems · 10 definitions · 1,045 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module establishes the categorical dictionary between associative unital rings and single-object preadditive categories, proves the universal property of `SingleObj R` for additive functors into arbitrary preadditive categories, compares functor evaluation `PaperLib.CategoryTheory.SingleObj.evalEndRingHom` with categorical-center evaluation `CategoryTheory.CatCenter.evalEndRingHom` (documenting their genuine mathematical distinction and proving their restriction, lifting, commutation, and noncommutative strictness bridges), and proves both the intrinsic uniqueness of preadditive structure from binary products or binary coproducts and one-sided biproduct automatic additivity for adjunctions together with sharpness witnesses on `SingleObj (ZMod 5)`.

**Main definitions**

- `PaperLib.CategoryTheory.SingleObj.toEndRingEquiv`, `PaperLib.RingHom.toSingleObjFunctor`, `PaperLib.RingEquiv.toSingleObjEquivalence`: single-object preadditive ring dictionary and functoriality.
- `PaperLib.CategoryTheory.SingleObj.liftFunctor`, `PaperLib.CategoryTheory.SingleObj.evalEndRingHom`, `PaperLib.CategoryTheory.SingleObj.liftFunctorIso`, `PaperLib.CategoryTheory.SingleObj.additiveFunctorEquiv`, `PaperLib.CategoryTheory.SingleObj.additiveFunctorAtEquiv`: universal property of `SingleObj R`.
- `PaperLib.CategoryTheory.SingleObj.zmodFiveCubeMulEquiv`, `PaperLib.CategoryTheory.SingleObj.zmodFiveCubeSingleObjEquivalence`: cubing monoid automorphism and non-additive self-equivalence of `SingleObj (ZMod 5)`.

**Main results**

- `PaperLib.CategoryTheory.SingleObj.liftFunctor_evalEndRingHom`, `PaperLib.CategoryTheory.SingleObj.evalEndRingHom_liftFunctor`, `PaperLib.CategoryTheory.SingleObj.mapEndRingHom_liftFunctor_comp_toEndRingEquiv`: universal property identities for `SingleObj R`.
- `PaperLib.CategoryTheory.SingleObj.evalEndRingHom_id`, `PaperLib.CategoryTheory.SingleObj.bijective_evalEndRingHom_id`, `PaperLib.CategoryTheory.SingleObj.evalEndRingHom_id_comp_catCenterRingEquiv`, `PaperLib.CategoryTheory.SingleObj.evalEndRingHom_comp_catCenterRingEquiv`, `PaperLib.CategoryTheory.SingleObj.evalEndRingHom_catCenterRingEquiv_apply`, `PaperLib.CategoryTheory.SingleObj.evalEndRingHom_id_comp_catCenterCommRingEquiv`, `PaperLib.CategoryTheory.SingleObj.evalEndRingHom_comp_catCenterCommRingEquiv`, `PaperLib.CategoryTheory.SingleObj.evalEndRingHom_liftFunctor_catCenter`, `PaperLib.CategoryTheory.SingleObj.commute_catCenter_evalEndRingHom_evalEndRingHom`, `PaperLib.CategoryTheory.SingleObj.exists_evalEndRingHom_id_not_mem_center_matrix_fin_two_int`, `PaperLib.CategoryTheory.SingleObj.not_surjective_catCenter_evalEndRingHom_matrix_fin_two_int`: comparison and strictness bridge between `PaperLib.CategoryTheory.SingleObj.evalEndRingHom` and `CategoryTheory.CatCenter.evalEndRingHom`.
- `PaperLib.CategoryTheory.Preadditive.subsingleton_of_hasBinaryProducts`, `PaperLib.CategoryTheory.Preadditive.subsingleton_of_hasBinaryCoproducts`: uniqueness of preadditive structure from binary products or binary coproducts alone.
- `PaperLib.CategoryTheory.Functor.additive_of_preserves_binary_coproducts`, `PaperLib.CategoryTheory.Functor.preservesZeroMorphisms_of_preservesTerminal`, `PaperLib.CategoryTheory.Functor.additive_of_hasZeroObject_of_preserves_binary_products`, `PaperLib.CategoryTheory.Functor.preservesZeroMorphisms_of_preservesInitial`, `PaperLib.CategoryTheory.Functor.additive_of_hasZeroObject_of_preserves_binary_coproducts`, `PaperLib.CategoryTheory.Adjunction.left_additive_of_hasBinaryBiproducts_left`, `PaperLib.CategoryTheory.Adjunction.right_additive_of_hasBinaryBiproducts_left`, `PaperLib.CategoryTheory.Adjunction.left_additive_of_hasBinaryBiproducts_right`, `PaperLib.CategoryTheory.Adjunction.right_additive_of_hasBinaryBiproducts_right`, `PaperLib.CategoryTheory.Equivalence.functor_additive_of_hasBinaryBiproducts_left`, `PaperLib.CategoryTheory.Equivalence.inverse_additive_of_hasBinaryBiproducts_left`, `PaperLib.CategoryTheory.Equivalence.functor_additive_of_hasBinaryBiproducts_right`, `PaperLib.CategoryTheory.Equivalence.inverse_additive_of_hasBinaryBiproducts_right`: automatic additivity.
- `PaperLib.CategoryTheory.SingleObj.not_additive_zmodFiveCubeSingleObjEquivalence_functor`, `PaperLib.CategoryTheory.SingleObj.not_additive_zmodFiveCubeSingleObjEquivalence_inverse`, `PaperLib.CategoryTheory.SingleObj.exists_adjunction_singleObj_zmodFive_not_additive`, `PaperLib.CategoryTheory.SingleObj.exists_equivalence_singleObj_zmodFive_not_additive`, `PaperLib.CategoryTheory.SingleObj.additive_refl_toSingleObjEquivalence_zmodFive`, `PaperLib.CategoryTheory.SingleObj.exists_equivalence_singleObj_zmodFive_additive`, `PaperLib.CategoryTheory.SingleObj.not_hasBinaryBiproducts_singleObj_zmodFive`: sharpness witnesses on `SingleObj (ZMod 5)`.

**Literature-linked results**

- *theorem, close match* — Identification of associative rings with single-object preadditive categories (Mitchell's 'rings with one object') and universal lifting of additive functors out of SingleObj R. (3 declarations; Mitchell 1972; Mac Lane 1998)

**Sources**: [Mitchell 1972](https://doi.org/10.1016/0001-8708(72)90002-3), *Rings with several objects*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*


