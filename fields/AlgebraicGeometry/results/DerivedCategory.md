# Derived Category

Area `PaperLib.AlgebraicGeometry.DerivedCategory` of DeepMind's PaperLib: 21 modules, 796 public theorems, 343 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BalmerReconstruction` | 31 | Balmer Sheaf Reconstruction and Scheme-Isomorphism Converse |
| `BalmerReconstruction/Support` | 54 | Homological Support, Thomason Classification, and Bökstedt's Bijection |
| `BlowupNull` | 42 | Blow-Up Null Categories, Orlov's Equivalence, and Perverse Single Tilts |
| `CechTwoCocycle` | 60 | Multiplicative Čech `2`-Cocycles, `Ȟ²(U, 𝒪_X^×)`, and Pullback Cancellation |
| `CoherentSubcategory` | 57 | Weak Serre Retract Closure and Coherent Derived Subcategories of Schemes |
| `DualizingComplex` | 40 | Ring Dualizing Complexes and Scheme Grothendieck Duality Equivalences |
| `ExceptionalCollection` | 67 | Exceptional Objects, Exceptional Collections, and the Beilinson Pair on `ℙ¹_k` |
| `IntegralTransform` | 33 | Integral Transform Calculus, Pontryagin Convolution, and Triangulated Duality Pinching |
| `KawataniOkawa` | 39 | Nontrivial Semiorthogonal Decompositions, Point Indecomposability, and Exceptional-Object Spans |
| `LocallyCompleteIntersection` | 22 | Locally Complete Intersection Varieties, Retract Rigidity, and Derived Stalk Conservativity |
| `MukaiParity` | 33 | Square Root of Todd Class, Mukai Vectors, GRR Compatibility, and Parity Equivalences |
| `PerfectComplex` | 37 | Strictly Perfect and Locally Perfect Complexes on Schemes |
| `PointLike` | 54 | Point-Like Objects, Skyscraper Complexes, Amplitude Collapse, and Shift Constancy |
| `RegularSingularity` | 42 | Regular Noetherian Perfection, Singularity Vanishing, and the Dual-Number Hypersurface |
| `Semiorthogonal` | 16 | Multi-Term Semiorthogonal Decompositions, Functorial Triangles, and Verdier Quotients |
| `SerreFunctor` | 42 | Bondal–Kapranov Serre Functors, Equivalence Commutation, and Canonical Invariance |
| `SpecFieldDuality` | 0 | Explicit Grothendieck Duality Witness on `Spec k` |
| `TwistedGluing` | 5 | Untwisted Open-Cover Gluing Equivalence and Derived Comparison |
| `TwistedModule` | 30 | Categories of `α`-Twisted `𝒪_X`-Modules and Their Abelian and Derived Structures |
| `TwistedSheaf` | 21 | Căldăraru Untwisting, Picard Ambiguity, and Fully Faithful Open-Cover Restriction |
| `TwistedWeight` | 71 | Character Weight Decompositions, Brauer Twisting, Giraud Contraction, and Integral Transforms |

### Balmer Sheaf Reconstruction and Scheme-Isomorphism Converse

`PaperLib.AlgebraicGeometry.DerivedCategory.BalmerReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/BalmerReconstruction.lean) · 31 public theorems · 15 definitions · 833 lines

Layer 3 scheme reconstruction building on `PaperLib.AlgebraicGeometry.DerivedCategory.BalmerReconstruction.Support` (which also exports homological support, Thomason classification, topological reconstruction, and Bökstedt's affine bijection): reduced-scheme section determination, Balmer unit-endomorphism rings `balmerEndRing`, sheafification universal property `IsBalmerSheafReconstruction`, Balmer's scheme reconstruction theorem `nonempty_schemeIso_of_isBalmerSheafReconstruction`, the unconditional scheme-isomorphism converse on `DerivedCategory` and `derivedPerfect` together with full `iff` companions, and unconditional `Spec (.of ℚ)` / `PeriodicVectorCat ℚ` positive and negative sheaf-reconstruction witnesses.

**Main declarations**

- `AlgebraicGeometry.eq_of_basicOpen_sub_eq_bot`, `AlgebraicGeometry.basicOpen_sub_eq_bot_iff`, `AlgebraicGeometry.balmerOpenTrW`, `AlgebraicGeometry.balmerEndRing`, `AlgebraicGeometry.balmerEndRingMap`, `AlgebraicGeometry.balmerEndRingEquiv`, `AlgebraicGeometry.IsBalmerEndCompatible`, `AlgebraicGeometry.IsBalmerSheafification`, `AlgebraicGeometry.IsBalmerSheafReconstruction`, `AlgebraicGeometry.nonempty_schemeIso_of_isBalmerSheafReconstruction`.
- `AlgebraicGeometry.Scheme.Modules.pullbackEquivOfIso`, `AlgebraicGeometry.Scheme.Modules.homologicalSupport_pullback_mapHomologicalComplex`, `AlgebraicGeometry.Scheme.Modules.derivedEquivOfSchemeIso`, `AlgebraicGeometry.Scheme.Modules.derivedPerfect_derivedEquivOfSchemeIso_iff`, `AlgebraicGeometry.Scheme.Modules.derivedPerfectEquivOfSchemeIso`, `AlgebraicGeometry.HasTensorTriangulatedEquiv`, `AlgebraicGeometry.nonempty_derivedPerfectEquiv_of_schemeIso`, `AlgebraicGeometry.nonempty_schemeIso_iff_hasTensorTriangulatedEquiv`, `AlgebraicGeometry.nonempty_schemeIso_iff_of_functorial`.
- `AlgebraicGeometry.isBalmerSheafReconstruction_specRat_periodicVectorCat`, `AlgebraicGeometry.not_isBalmerSheafReconstruction_const_univ_specRat`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Balmer 2005](https://doi.org/10.1515/crll.2005.2005.588.149), *The spectrum of prime ideals in tensor triangulated categories*; [Balmer 2002](https://doi.org/10.1007/s00208-002-0353-1), *Presheaves of triangulated categories and reconstruction of schemes*; [Thomason 1997](https://doi.org/10.1023/a:1017932514274), *The classification of triangulated subcategories*


### Homological Support, Thomason Classification, and Bökstedt's Bijection

`PaperLib.AlgebraicGeometry.DerivedCategory.BalmerReconstruction.Support` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/BalmerReconstruction/Support.lean) · 54 public theorems · 15 definitions · 770 lines

Layer 3 support theory for schemes and tensor-triangulated categories: homological support $\mathrm{supp}_h(P^\bullet)$ on `X : Scheme.{u}`, specialization-closed subsets `IsSpecializationClosed`, `BalmerSpectrum.comapHomeomorph`, Thomason classification `IsThomasonSupport` / `thomasonOrderIsoOfIsThomason`, the Balmer agreement homeomorphism `balmerAgreementHomeomorphOfIsThomason`, topological reconstruction `homeomorphOfTensorTriangulatedEquiv`, Bökstedt's affine bijection (`IsAffineSupport`, `bokstedtClosedsEquivFiltering`, `bokstedtClosedsOrderIsoFilteringDual`, `bokstedtClosedsOrderIsoPFilterDual`), and unconditional `PeriodicVectorCat ℚ` / `PrimeSpectrum ℤ` / `Spec (.of ℤ)` witnesses.

**Main declarations**

- `AlgebraicGeometry.homologicalSupport`, `AlgebraicGeometry.IsSpecializationClosed`, `AlgebraicGeometry.homologicalSupport_single_unit_ne_zero_specInt`, `AlgebraicGeometry.exists_primeSpectrumInt_spanTwo_isSpecializationClosed`, `AlgebraicGeometry.not_isSpecializationClosed_singleton_bot_primeSpectrumInt`.
- `CategoryTheory.BalmerSpectrum.comapHomeomorph`, `AlgebraicGeometry.IsThomasonSupport`, `AlgebraicGeometry.thomasonOrderIsoOfIsThomason`, `AlgebraicGeometry.balmerAgreementHomeomorphOfIsThomason`, `AlgebraicGeometry.homeomorphOfTensorTriangulatedEquiv`.
- `AlgebraicGeometry.periodicVectorSupportRat`, `AlgebraicGeometry.isThomasonSupport_periodicVectorCat_rat`, `AlgebraicGeometry.not_isThomasonSupport_const_univ_rat`.
- `AlgebraicGeometry.IsAffineSupport`, `AlgebraicGeometry.bokstedtClosedsEquivFiltering`, `AlgebraicGeometry.bokstedtClosedsOrderIsoFilteringDual`, `AlgebraicGeometry.bokstedtClosedsOrderIsoPFilterDual`, `AlgebraicGeometry.isAffineSupport_periodicVectorCat_rat`, `AlgebraicGeometry.not_isAffineSupport_const_empty_rat`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Balmer 2005](https://doi.org/10.1515/crll.2005.2005.588.149), *The spectrum of prime ideals in tensor triangulated categories*; [Thomason 1997](https://doi.org/10.1023/a:1017932514274), *The classification of triangulated subcategories*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*


### Blow-Up Null Categories, Orlov's Equivalence, and Perverse Single Tilts

`PaperLib.AlgebraicGeometry.DerivedCategory.BlowupNull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/BlowupNull.lean) · 42 public theorems · 16 definitions · 1,295 lines

This module develops functor null subcategories, Bondal–Orlov's categorical codimension-$2$ blow-up equivalence onto functor null subcategories, the scheme-theoretic blow-up square, exceptional-support and bounded-below blow-up null subcategories, Cartier triviality, and Van den Bergh's $0$-perverse single-tilt inclusions, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Functor null subcategories, conservativity, and Orlov's equivalence**: kernel triviality and isomorphism reflection (`PaperLib.CategoryTheory.Functor`), unit-iso equivalence detection (`PaperLib.CategoryTheory.Adjunction`), the untwisted and twisted blow-up functors with corestriction into `R_s.kernel.FullSubcategory` and adjunction `orlovBlowupToNullAdjunction`, and full faithfulness and equivalence `orlovBlowupEquiv`.
2. **Scheme blow-up square, exceptional support, and Cartier triviality**: canonically proper exceptional projection `exceptionalProj`, pushforward square isomorphism `exceptionalSquarePushforwardIso`, thick subcategories `exceptionalSupportSubcategory` and `blowupNullPlus`, affine-plane origin blow-up witnesses on $\mathrm{Bl}_{(X_0, X_1)}(\mathbb{A}^2_K)$ over any field `K`, and triviality of `blowupNullPlus` along isomorphisms and effective Cartier blow-ups.
3. **Faithful $t$-exactness, discrepancy cone, and $0$-perverse single tilts**: aisle/heart reflection along faithful $t$-exact functors, nullity of the adjoint-triple comparison cone, the glued lower aisle `perverseGluedLE`, and both single-tilt inclusions `t_Per^{≤ 0} ≤ t_X^{≤ 0} ≤ t_Per^{≤ 1}` together with strict separation on `DerivedCategory (ModuleCat ℚ) × DerivedCategory (ModuleCat ℚ)`.

**Main definitions**

- `PaperLib.CategoryTheory.Functor.untwistedBlowupFunctor`, `PaperLib.CategoryTheory.Functor.orlovBlowupFunctor`, `PaperLib.CategoryTheory.Functor.orlovBlowupToNull`, `PaperLib.CategoryTheory.Functor.orlovBlowupRightAdjoint`, `PaperLib.CategoryTheory.Functor.orlovBlowupToNullAdjunction`: Orlov's blow-up functors, null corestriction, right adjoint, and induced adjunction.
- `PaperLib.CategoryTheory.Functor.untwistedBlowupFunctorFullyFaithful`, `PaperLib.CategoryTheory.Functor.orlovBlowupFunctorFullyFaithful`, `PaperLib.CategoryTheory.Functor.orlovBlowupToNullFullyFaithful`, `PaperLib.CategoryTheory.Functor.orlovBlowupEquiv`: categorical Bondal–Orlov full-faithfulness and equivalence constructions.
- `PaperLib.AlgebraicGeometry.Scheme.IdealSheafData.exceptionalProj`, `PaperLib.AlgebraicGeometry.Scheme.IdealSheafData.exceptionalSquarePushforwardIso`: exceptional projection and module pushforward square isomorphism.
- `PaperLib.AlgebraicGeometry.exceptionalSupportSubcategory`, `PaperLib.AlgebraicGeometry.blowupNullPlus`, `PaperLib.AlgebraicGeometry.originAffinePlaneIdealSheaf`: exceptional-support and bounded-below blow-up null subcategories, and the origin ideal sheaf on $\mathbb{A}^2_K$.
- `PaperLib.CategoryTheory.Adjunction.adjointTripleComparison`, `PaperLib.CategoryTheory.Triangulated.perverseGluedLE`: adjoint-triple comparison natural transformation and glued $0$-perverse lower aisle.

**Main results**

- `PaperLib.CategoryTheory.Functor.kernel_eq_isZero_of_reflectsIsomorphisms`, `PaperLib.CategoryTheory.Functor.reflectsIsomorphisms_of_kernel_le_isZero`, `PaperLib.CategoryTheory.Adjunction.isIso_counit_of_isIso_unit_of_reflectsIsomorphisms`, `PaperLib.CategoryTheory.Adjunction.isEquivalence_of_isIso_unit_of_reflectsIsomorphisms`: conservativity and unit-isomorphism equivalence criteria.
- `PaperLib.CategoryTheory.Functor.full_untwistedBlowupFunctor`, `PaperLib.CategoryTheory.Functor.faithful_untwistedBlowupFunctor`, `PaperLib.CategoryTheory.Functor.full_orlovBlowupFunctor`, `PaperLib.CategoryTheory.Functor.faithful_orlovBlowupFunctor`, `PaperLib.CategoryTheory.Functor.full_orlovBlowupToNull`, `PaperLib.CategoryTheory.Functor.faithful_orlovBlowupToNull`: full faithfulness criteria for Orlov's blow-up functors.
- `PaperLib.AlgebraicGeometry.Scheme.IdealSheafData.subschemeι_comp_eq_exceptionalProj_subschemeι`, `PaperLib.AlgebraicGeometry.Scheme.IdealSheafData.isProper_exceptionalProj_blowupToBase`, `PaperLib.AlgebraicGeometry.shift_singleFunctor_pushforward_mem_exceptionalSupportSubcategory`, `PaperLib.AlgebraicGeometry.exceptionalStructureObj_mem_and_not_isZero_originAffinePlane`, `PaperLib.AlgebraicGeometry.not_structureObj_mem_exceptionalSupportSubcategory_originAffinePlane`, `PaperLib.AlgebraicGeometry.blowupNullPlus_eq_isZero_of_isIso`, `PaperLib.AlgebraicGeometry.blowupNullPlus_blowupToBase_eq_isZero_of_isEffectiveCartier`: blow-up square properness, exceptional support, affine-plane witnesses, and Cartier triviality.
- `PaperLib.CategoryTheory.Functor.TExact.isLE_iff_of_faithful`, `PaperLib.CategoryTheory.Functor.TExact.isGE_iff_of_faithful`, `PaperLib.CategoryTheory.Functor.TExact.heart_iff_of_faithful`, `PaperLib.CategoryTheory.Adjunction.isIso_map_adjointTripleComparison_app`, `PaperLib.CategoryTheory.Adjunction.mem_kernel_of_adjointTripleComparison_triangle`, `PaperLib.CategoryTheory.Triangulated.perverseGluedLE_zero_le`, `PaperLib.CategoryTheory.Triangulated.le_perverseGluedLE_one`, `PaperLib.CategoryTheory.Triangulated.le_perverseGluedLE_one_of_tExact`, `PaperLib.CategoryTheory.Triangulated.exists_rat_prod_perverseGluedLE_strict_single_tilt`: faithful $t$-exact reflection, discrepancy cone nullity, $0$-perverse single-tilt inclusions, and strict inclusion separation.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Orlov 1993](https://doi.org/10.1070/im1993v041n01abeh002182), *Projective bundles, monoidal transformations, and derived categories of coherent sheaves*; [Bondal & Orlov 2001](https://doi.org/10.1023/a:1002470302976), *Reconstruction of a Variety from the Derived Category and Groups of Autoequivalences*


### Multiplicative Čech `2`-Cocycles, `Ȟ²(U, 𝒪_X^×)`, and Pullback Cancellation

`PaperLib.AlgebraicGeometry.DerivedCategory.CechTwoCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/CechTwoCocycle.lean) · 60 public theorems · 14 definitions · 783 lines

For an arbitrary scheme `X` and an indexed family `U : ι → X.Opens` of open subsets of `X`, this module develops multiplicative Čech `2`-cocycles and cover-level second Čech cohomology of the unit sheaf `𝒪_X^×`, proves exactness of the multiplicative Čech complex at `1`-cochains together with the `1`-cocycle torsor structure on trivializations, establishes contravariant scheme-morphism pullback and fiber-product class cancellation, and provides open-subscheme scalar multiplication and double-restriction transport helpers for `𝒪_X`-modules.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.appUnits`: pullback homomorphism `Γ(X, V)ˣ →* Γ(Y, f ⁻¹ᵁ V)ˣ` of regular units along a scheme morphism `f : Y ⟶ X`.
- `AlgebraicGeometry.unitTwoCocycleSubgroup`, `AlgebraicGeometry.UnitTwoCocycle`: commutative group `Ž²(U, 𝒪_X^×)` of multiplicative Čech `2`-cocycles on `U : ι → X.Opens`.
- `AlgebraicGeometry.unitOneCoboundaryHom`, `AlgebraicGeometry.IsUnitTwoCohomologous`, `AlgebraicGeometry.CoverUnitCechH2`: first multiplicative Čech coboundary `δ¹`, cohomology relation, and cover-level second Čech cohomology group `Ȟ²(U, 𝒪_X^×)`.
- `AlgebraicGeometry.UnitTwoCocycle.comapHom`, `AlgebraicGeometry.CoverUnitCechH2.comapHom`: contravariant scheme-morphism pullback on `Ž²` and `Ȟ²`, with fiber-product class cancellation `AlgebraicGeometry.CoverUnitCechH2.inv_comapHom_mul_comapHom_eq_one` and `AlgebraicGeometry.CoverUnitCechH2.inv_comapHom_comapHom_mul_eq_one`.
- `AlgebraicGeometry.Scheme.Opens.modulesSmul`, `AlgebraicGeometry.Scheme.Opens.modulesUnitsIso`, `AlgebraicGeometry.Scheme.Modules.restrictHomOfLEIso`, `AlgebraicGeometry.Scheme.Modules.restrictMapOver`: open-subscheme scalar multiplication and double-restriction transport on module sheaves.
- `AlgebraicGeometry.nontrivial_unitTwoCocycle_specInt`: nontriviality of `UnitTwoCocycle` on `Spec (.of ℤ)` for the `Bool`-indexed constant open cover.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*; [Caldararu 2002](https://doi.org/10.1515/crll.2002.022), *Derived categories of twisted sheaves on elliptic threefolds*; [Lieblich 2007](https://doi.org/10.1215/s0012-7094-07-13812-2), *Moduli of twisted sheaves*


### Weak Serre Retract Closure and Coherent Derived Subcategories of Schemes

`PaperLib.AlgebraicGeometry.DerivedCategory.CoherentSubcategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/CoherentSubcategory.lean) · 57 public theorems · 4 definitions · 837 lines

Retract stability (thickness) of weak Serre classes and `D_P(C)`, `D^{±, b}_P(C)`, together with the finitely presented / coherent derived subcategories `D_fp(X)` and `D^{±, b}_fp(X)` (`D_coh(X)` and `Dᵇ_coh(X)` on locally Noetherian schemes `X`):

- **Weak Serre retract closure & thick cohomological subcategories**: every weak Serre class `P` is retract-stable via `R ≅ ker(𝟙_M - r ≫ i)`, and `t`-structure aisles, coaisles, and `±, b`-bounded subcategories are retract-stable, making `cohomological* P` and `derivedQuasicoherent* X` thick, with `M[-n] ∈ Dᵇ_P(C) ↔ P M` and `Q.obj K ∈ Dᵇ_P(C)` for bounded complexes in `P`.
- **Finitely presented / coherent derived subcategories (`D_fp(X)` / `D_coh(X)`)**: `derivedFinitePresentation* X` specializes `cohomological*` to `isFinitePresentation` (realizing `D_coh(X)` and `Dᵇ_coh(X)` on `[IsLocallyNoetherian X]` via `isPseudoCoherent_iff_isFinitePresentation`, zero aliases). On `[IsLocallyNoetherian X]`, `isFinitePresentation` is a weak Serre class inside `isQuasicoherent`, making `derivedFinitePresentation* X` thick triangulated subcategories inside `derivedQuasicoherent* X`, preserved by `truncLE`/`truncGE` and open immersions, containing bounded complexes of finitely presented `𝒪_X`-modules; `(ℤ~)[0]` and `(ℚ~)[0]` on `Spec (.of ℤ)` separate them.

**Main declarations**

- `CategoryTheory.ObjectProperty.instIsStableUnderRetractsInf`, `CategoryTheory.ObjectProperty.instIsStableUnderRetractsOfIsWeakSerreClass`, `CategoryTheory.ObjectProperty.prop_homology_of_isWeakSerreClass`, `CategoryTheory.Triangulated.TStructure.instIsStableUnderRetractsLe`, `CategoryTheory.Triangulated.TStructure.instIsStableUnderRetractsGe`, `CategoryTheory.Triangulated.TStructure.instIsStableUnderRetractsBounded`.
- `DerivedCategory.instIsStableUnderRetractsCohomological`, `DerivedCategory.instIsStableUnderRetractsCohomologicalBounded`, `DerivedCategory.cohomologicalBounded_singleFunctor_obj_iff`, `DerivedCategory.cohomological_Q_obj_of_forall_X`, `DerivedCategory.cohomologicalBounded_Q_obj_of_isStrictlyGE_of_isStrictlyLE`.
- `AlgebraicGeometry.Scheme.Modules.instIsStableUnderRetractsDerivedQuasicoherent`, `AlgebraicGeometry.Scheme.Modules.instIsStableUnderRetractsDerivedQuasicoherentBounded`, `AlgebraicGeometry.Scheme.Modules.derivedQuasicoherentBounded_singleFunctor_obj_iff`, `AlgebraicGeometry.Scheme.Modules.derivedFinitePresentation`, `AlgebraicGeometry.Scheme.Modules.derivedFinitePresentationPlus`, `AlgebraicGeometry.Scheme.Modules.derivedFinitePresentationMinus`, `AlgebraicGeometry.Scheme.Modules.derivedFinitePresentationBounded`, `AlgebraicGeometry.Scheme.Modules.derivedFinitePresentation_restrictFunctor`, `AlgebraicGeometry.Scheme.Modules.derivedFinitePresentationBounded_restrictFunctor`, `AlgebraicGeometry.Scheme.Modules.instIsWeakSerreClassIsFinitePresentation`, `AlgebraicGeometry.Scheme.Modules.instIsWeakSerreClassIsFinitePresentationMod`, `AlgebraicGeometry.Scheme.Modules.instIsTriangulatedDerivedFinitePresentation`, `AlgebraicGeometry.Scheme.Modules.instIsStableUnderRetractsDerivedFinitePresentation`, `AlgebraicGeometry.Scheme.Modules.derivedFinitePresentation_le_derivedQuasicoherent`, `AlgebraicGeometry.Scheme.Modules.derivedFinitePresentationBounded_Q_obj`, `AlgebraicGeometry.Scheme.Modules.derivedFinitePresentation_spec_int_separation_witness`.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*; [Krause 2005](https://doi.org/10.1112/s0010437x05001375), *The stable derived category of a Noetherian scheme*


### Ring Dualizing Complexes and Scheme Grothendieck Duality Equivalences

`PaperLib.AlgebraicGeometry.DerivedCategory.DualizingComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/DualizingComplex.lean) · 40 public theorems · 28 definitions · 1,023 lines

This module develops finite injective dimension in `DerivedCategory C` and ring dualizing complexes over commutative rings (with positive and negative witnesses on `k[0]`, `ℤ[0]`, `0`, and `(R ⊞ R)[0]`), scheme-level Grothendieck duality equivalences `DualizingEquiv` on `Dᵇ_coh(X)` over locally Noetherian schemes (including self-duality/biduality, finite injective dimension, and compatibility with derived internal Hom `Rℋom_{𝒪_X}(-, ω)`), together with ring-level Grothendieck duality equivalences `RingDualizingEquiv` on `Dᵇ_fg(R)` over commutative Noetherian rings (including `R`-linearity, biduality, `RHom_R(-, ω)` compatibility, and the theorem that the dualizing object satisfies `IsRingDualizingComplex`).

**Main declarations**

- **Section 1 — Finite injective dimension and ring dualizing complexes** (`PaperLib.DerivedCategory`): `PaperLib.DerivedCategory.HasFiniteInjectiveDimension`, `PaperLib.DerivedCategory.HasFiniteInjectiveDimension.of_iso`, `PaperLib.DerivedCategory.hasFiniteInjectiveDimension_shift_iff`, `PaperLib.DerivedCategory.hasFiniteInjectiveDimension_single_of_injective`, `PaperLib.DerivedCategory.hasFiniteInjectiveDimension_of_distTriang_ext₃`, `PaperLib.DerivedCategory.exists_iso_Q_mapHomologicalComplex_of_injective_resolutions`, `PaperLib.DerivedCategory.IsRingDualizingComplex`, `PaperLib.DerivedCategory.isRingDualizingComplex_iff_of_iso`, `PaperLib.DerivedCategory.isRingDualizingComplex_shift_iff`, `PaperLib.DerivedCategory.not_isZero_of_isRingDualizingComplex`, `PaperLib.DerivedCategory.isRingDualizingComplex_field`, `PaperLib.DerivedCategory.isRingDualizingComplex_int`, `PaperLib.DerivedCategory.not_isRingDualizingComplex_zero`, `PaperLib.DerivedCategory.not_isRingDualizingComplex_biprod_self`.
- **Section 2 — Grothendieck duality equivalences on schemes** (`PaperLib.AlgebraicGeometry.Scheme.Modules`): `PaperLib.AlgebraicGeometry.Scheme.Modules.derivedSingleObj`, `PaperLib.AlgebraicGeometry.Scheme.Modules.derivedStructureSheafObj`, `PaperLib.AlgebraicGeometry.Scheme.Modules.derivedIhomObj`, `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv`, `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.dualObj`, `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.dualMap`, `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.dualRetract`, `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.isIso_iff_dual`, `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.dualObjShiftIso`, `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.bidualIso`, `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.dualUnitIso`, `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.homDualEquiv`, `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.homShiftDualizingEquiv`.
- **Section 3 — Ring-level `Dᵇ_fg(R)` and Grothendieck duality equivalences** (`PaperLib.DerivedCategory`): `PaperLib.DerivedCategory.derivedFiniteBounded`, `PaperLib.DerivedCategory.derivedModuleObj`, `PaperLib.DerivedCategory.derivedRingObj`, `PaperLib.DerivedCategory.moduleHomFunctor`, `PaperLib.DerivedCategory.derivedRHomObj`, `PaperLib.DerivedCategory.RingDualizingEquiv`, `PaperLib.DerivedCategory.RingDualizingEquiv.dualObj`, `PaperLib.DerivedCategory.RingDualizingEquiv.dualMap`, `PaperLib.DerivedCategory.RingDualizingEquiv.dualMap_smul`, `PaperLib.DerivedCategory.RingDualizingEquiv.dualRetract`, `PaperLib.DerivedCategory.RingDualizingEquiv.isIso_iff_dual`, `PaperLib.DerivedCategory.RingDualizingEquiv.dualObjShiftIso`, `PaperLib.DerivedCategory.RingDualizingEquiv.bidualIso`, `PaperLib.DerivedCategory.RingDualizingEquiv.dualUnitIso`, `PaperLib.DerivedCategory.RingDualizingEquiv.homDualEquiv`, `PaperLib.DerivedCategory.RingDualizingEquiv.homShiftDualizingEquiv`, `PaperLib.DerivedCategory.RingDualizingEquiv.isRingDualizingComplex`.

**Sources**: [Conrad 2000](https://doi.org/10.1007/b75857), *Grothendieck Duality and Base Change*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Kleiman 1980](https://openalex.org/W205551966), *Relative duality for quasi-coherent sheaves*; [Krause 2005](https://doi.org/10.1112/s0010437x05001375), *The stable derived category of a Noetherian scheme*


### Exceptional Objects, Exceptional Collections, and the Beilinson Pair on `ℙ¹_k`

`PaperLib.AlgebraicGeometry.DerivedCategory.ExceptionalCollection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/ExceptionalCollection.lean) · 67 public theorems · 25 definitions · 948 lines

Exceptional objects (`CategoryTheory.Triangulated.IsExceptional`), exceptional collections (`IsExceptionalCollection`), and strong exceptional collections (`IsStrongExceptionalCollection`) in `k`-linear categories with `ℤ`-shifts; isomorphism, shift, and fully faithful shift-commuting `k`-linear functor invariance; division-ring indecomposability and biproduct-splitting rigidity; upper unitriangular Euler Gram matrices (`det = 1`) and `ℤ`-linear independence in `TauCeti.TriangulatedK0`; the derived Hom--cohomology and invertible-tensor bridges for `k`-schemes; and Beilinson's strong exceptional pair `(𝒪(-1)[0], 𝒪[0])` in `D(ℙ¹_k)` and `D^b(ℙ¹_k)`.

**Main declarations**

- `CategoryTheory.Triangulated.IsExceptional`, `IsExceptionalCollection`, `IsStrongExceptionalCollection`, `IsExceptional.isPointLike`, `IsExceptional.scalarLinearEquiv`, `IsExceptional.scalarEndAlgEquiv`, `IsExceptional.indecomposable`, `IsExceptionalCollection.det_eulerGramMatrix`, `linearIndependent_triangulatedK0`.
- `AlgebraicGeometry.extStructureSheafCohomologyLinearEquiv`, `structureComplexHomShiftLinearEquiv`, `invertibleTensorHomShiftLinearEquiv`, `projectiveLineTwistingHomShiftLinearEquiv`, `isExceptional_projectiveLineTwistingComplex`, `isStrongExceptionalCollection_beilinsonPair_projectiveLine`, `isStrongExceptionalCollection_bounded_beilinsonPair_projectiveLine`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Bondal & Kapranov 1990](https://doi.org/10.1070/im1990v035n03abeh000716), *Representable functors, Serre functors, and mutations*; [Kapranov 1988](https://doi.org/10.1007/bf01393744), *On the derived categories of coherent sheaves on some homogeneous spaces*


### Integral Transform Calculus, Pontryagin Convolution, and Triangulated Duality Pinching

`PaperLib.AlgebraicGeometry.DerivedCategory.IntegralTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/IntegralTransform.lean) · 33 public theorems · 10 definitions · 919 lines

Under standard Lean axioms, categorical infrastructure extending `integralTransformFunctor` from `PaperLib.AlgebraicGeometry.DerivedCategory.TwistedWeight`, together with triangulated `t`-structure pinching, filtration induction, and octahedral non-splitting criteria.

**Main declarations**

- **Pontryagin convolution**: `AlgebraicGeometry.pontryaginConvolution`, `AlgebraicGeometry.pontryaginConvolutionMap`, `AlgebraicGeometry.pontryaginConvolutionIso`, `AlgebraicGeometry.pontryaginConvolutionFlipIso`, `AlgebraicGeometry.pontryaginConvolutionCommIso`.
- **Integral-transform identities**: `AlgebraicGeometry.integralTransformPushforwardIsoPullback`, `AlgebraicGeometry.sectionPullbackIntegralTransformIsoPushforward`, `AlgebraicGeometry.integralTransformPontryaginIsoTensor`.
- **Triangulated `t`-structure & octahedral tools**: `CategoryTheory.ObjectProperty.prop_of_distinguished_filtration`, `CategoryTheory.ObjectProperty.prop_last_of_distinguished_filtration`, `CategoryTheory.Triangulated.TStructure.mem_heart_of_duality_pinching`, `CategoryTheory.Triangulated.TStructure.isLE_last_of_distinguished_filtration`, `CategoryTheory.Triangulated.TStructure.isGE_last_of_distinguished_filtration`, `CategoryTheory.Triangulated.TStructure.heart_last_of_distinguished_filtration`, `CategoryTheory.Triangulated.octahedralDistinguishedTriangle`, `CategoryTheory.Triangulated.octahedral_connecting_ne_zero_of_homology`, `CategoryTheory.Triangulated.octahedral_connecting_ne_zero_of_not_epi`.
- **Witnesses**: `AlgebraicGeometry.pontryaginConvolution_moduleCatRat_witness`, `AlgebraicGeometry.integralTransform_identities_moduleCatRat_witness`, `CategoryTheory.Triangulated.TStructure.dualityPinching_derivedRat_witness`, `CategoryTheory.Triangulated.TStructure.distinguishedFiltration_derivedInt_witness`, `CategoryTheory.Triangulated.octahedral_nonsplitting_derivedInt_witness`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Mukai 1981](https://doi.org/10.1017/s002776300001922x), *Duality between D(X) and D(X̂) with its application to Picard sheaves*; [Orlov 1997](https://doi.org/10.1007/bf02399195), *Equivalences of derived categories and K3 surfaces*


### Nontrivial Semiorthogonal Decompositions, Point Indecomposability, and Exceptional-Object Spans

`PaperLib.AlgebraicGeometry.DerivedCategory.KawataniOkawa` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/KawataniOkawa.lean) · 39 public theorems · 11 definitions · 1,297 lines

Reusable triangulated and derived-categorical foundations for semiorthogonal indecomposability and single-object exceptional admissibility:

1. **Nontrivial semiorthogonal decompositions (`ObjectProperty.HasNonzeroObject`, `ObjectProperty.IsProperNonzero`, `ObjectProperty.IsNontrivialSemiorthogonalDecomposition`, `CategoryTheory.Triangulated.HasNontrivialSemiorthogonalDecomposition`)**: characterizations via Serre functor orthogonal admissibility (`isLeftAdmissible_leftOrthogonal_of_isRightAdmissible_of_serreFunctor`, `isRightAdmissible_rightOrthogonal_of_isLeftAdmissible_of_serreFunctor`), and invariance under triangulated equivalences (`Equivalence.hasNontrivialSemiorthogonalDecomposition_iff`).
2. **Semiorthogonal indecomposability of a point**: over any field `K`, the bounded derived category `D^b(FGModuleCat K)` admits no nontrivial semiorthogonal decomposition (`not_hasNontrivialSemiorthogonalDecomposition_boundedDerived_fgModuleCat`).
3. **Thick triangulated closure, admissibility, and properness of `exceptionalSpan E` (Huybrechts)**: for any `K`-exceptional object `E` in a `K`-linear pretriangulated category, `exceptionalSpan E` is an isomorphism-closed thick triangulated subcategory; under finite shifted Hom support and dimension, `exceptionalSpan E` is right-, left-, and two-sided admissible (`IsExceptional.isRightAdmissible_exceptionalSpan`, `IsExceptional.isLeftAdmissible_exceptionalSpan`, `IsExceptional.isTwoSidedAdmissible_exceptionalSpan`, `IsExceptional.isTwoSidedAdmissible_exceptionalSpan_of_serreFunctor`), and is proper and nonzero whenever a nonzero right-orthogonal object or a mutually orthogonal pair exists.

**Main declarations**

- `CategoryTheory.ObjectProperty.HasNonzeroObject`, `CategoryTheory.ObjectProperty.IsProperNonzero`, `CategoryTheory.ObjectProperty.IsNontrivialSemiorthogonalDecomposition`, `CategoryTheory.Triangulated.HasNontrivialSemiorthogonalDecomposition`.
- In `CategoryTheory.Triangulated`: `hasNontrivialSemiorthogonalDecomposition_iff_exists_isRightAdmissible`, `hasNontrivialSemiorthogonalDecomposition_iff_exists_isLeftAdmissible`, `hasNontrivialSemiorthogonalDecomposition_of_isTwoSidedAdmissible`, `isLeftAdmissible_leftOrthogonal_of_isRightAdmissible_of_serreFunctor`, `isRightAdmissible_rightOrthogonal_of_isLeftAdmissible_of_serreFunctor`, `Equivalence.hasNontrivialSemiorthogonalDecomposition_iff`, `not_hasNontrivialSemiorthogonalDecomposition_boundedDerived_fgModuleCat`.
- `CategoryTheory.Triangulated.exceptionalSpan`, `CategoryTheory.Triangulated.IsExceptional.isTriangulated_exceptionalSpan`, `CategoryTheory.Triangulated.IsExceptional.isThick_exceptionalSpan`, `CategoryTheory.Triangulated.IsExceptional.isRightAdmissible_exceptionalSpan`, `CategoryTheory.Triangulated.IsExceptional.isLeftAdmissible_exceptionalSpan`, `CategoryTheory.Triangulated.IsExceptional.isTwoSidedAdmissible_exceptionalSpan`, `CategoryTheory.Triangulated.IsExceptional.isTwoSidedAdmissible_exceptionalSpan_of_serreFunctor`, `CategoryTheory.Triangulated.IsExceptional.isProperNonzero_exceptionalSpan_of_rightOrthogonal`, `CategoryTheory.Triangulated.IsExceptional.isProperNonzero_exceptionalSpan_of_orthogonal_pair`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Kawatani & Okawa 2015](https://arxiv.org/abs/1508.00682), *Nonexistence of semiorthogonal decompositions and sections of the canonical bundle*; [Bondal & Kapranov 1990](https://doi.org/10.1070/im1990v035n03abeh000716), *Representable functors, Serre functors, and mutations*


### Locally Complete Intersection Varieties, Retract Rigidity, and Derived Stalk Conservativity

`PaperLib.AlgebraicGeometry.DerivedCategory.LocallyCompleteIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/LocallyCompleteIntersection.lean) · 22 public theorems · 6 definitions · 841 lines

This module develops (under standard Lean axioms) rank-`1` torsion-free retract rigidity over integral domains, mutual biproduct-retract generation of invertible sheaves on affine schemes, the smooth-variety bridge into `Scheme.IsLocallyCompleteIntersection` (`PaperLib.AlgebraicGeometry.Scheme.CompleteIntersection`), exact derived stalk functors `stalkDerivedFunctor` with stalkwise isomorphism conservativity, ring-level Grothendieck duality retract rigidity, and preservation of bounded coherent complexes under derived stalks on locally Noetherian schemes.

**Main declarations**

- **Section 1 — Rank-`1` torsion-free retract rigidity**: `PaperLib.LinearMap.bijective_of_leftInverse_of_rank_one_torsionFree`, `PaperLib.ModuleCat.isIso_of_retract_of_rank_one_torsionFree`, `PaperLib.finrank_baseChange_fractionRing_eq_one_of_rank_eq_one`.
- **Section 2 — Affine invertible-sheaf mutual generation** (`PaperLib.AlgebraicGeometry.Scheme.Modules`): `exists_retract_biproduct_unit_of_isFiniteLocallyFree_affine`, `exists_retract_biproduct_of_isInvertible_affine`.
- **Section 3 — Smooth-variety LCI bridge and derived stalk conservativity**: `PaperLib.AlgebraicGeometry.Scheme.IsSmoothVarietyOver.isLocallyCompleteIntersection`, `PaperLib.AlgebraicGeometry.Scheme.Modules.stalkFunctor`, `PaperLib.AlgebraicGeometry.Scheme.Modules.stalkDerivedFunctor`, `PaperLib.AlgebraicGeometry.Scheme.Modules.isIso_of_forall_stalk_homology_isIso`, `PaperLib.AlgebraicGeometry.Scheme.Modules.isIso_of_forall_stalkDerivedFunctor_isIso`.
- **Section 4 — Ring-level duality rigidity and Noetherian stalk coherent preservation**: `PaperLib.DerivedCategory.isLocalRing_end_single_localRing`, `PaperLib.DerivedCategory.isLocalRing_end_derivedRingObj`, `PaperLib.DerivedCategory.retract_of_dual_single_shift_of_thickening_one_ring`, `PaperLib.DerivedCategory.iso_of_dual_single_shift_of_rank_one_torsionFree_ring`, `PaperLib.AlgebraicGeometry.Scheme.Modules.finite_stalk_of_isFiniteType`, `PaperLib.AlgebraicGeometry.Scheme.Modules.finite_stalk_of_isFinitePresentation`, `PaperLib.AlgebraicGeometry.Scheme.Modules.derivedFiniteBounded_stalkDerivedFunctor_obj`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Conrad 2000](https://doi.org/10.1007/b75857), *Grothendieck Duality and Base Change*; [Kleiman 1980](https://openalex.org/W205551966), *Relative duality for quasi-coherent sheaves*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*


### Square Root of Todd Class, Mukai Vectors, GRR Compatibility, and Parity Equivalences

`PaperLib.AlgebraicGeometry.DerivedCategory.MukaiParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/MukaiParity.lean) · 33 public theorems · 8 definitions · 577 lines

Under standard Lean axioms, algebraic infrastructure for truncated square-root Todd classes, rational Mukai vectors, Grothendieck–Riemann–Roch Mukai-correspondence compatibility, and parity-preserving cohomology equivalences on surfaces:

1. **Truncated Todd class and its square root**: `toddTrunc2`, `sqrtToddTrunc2`, the exact remainder formula `sqrtToddTrunc2_sq_sub_toddTrunc2`, and `(sqrtToddTrunc2 c₁ c₂) ^ 2 = toddTrunc2 c₁ c₂` under degree-`> 2` vanishing (including on `2`-dimensional graded rational Chow algebras `IsGradedRatChow`).
2. **Mukai vectors and GRR correspondence compatibility**: `mukaiVector`, the exact degree-`1` formula `c₁ - (1/4) • (r • k₁)` (`mukaiVector_deg1_eq`), torsion-canonical simplification (`mukaiVector_deg1_eq_of_torsion_canonical`), separation from the naive `-(1/2)` coefficient (`mukaiVector_deg1_ne_half_coeff`, `mukaiVector_deg1_erratum_witness`), GRR compatibility (`mukaiCorrespondence_comp_eq_of_grr`), and degree-`1` correspondence invariance under torsion canonical class (`mukaiCorrespondence_deg1_eq_of_torsion_canonical`).
3. **Graded parity submodules and surface Betti-number invariance**: `gradedEvenSubmodule`, `gradedOddSubmodule`, `IsParityPreserving`, `evenLinearEquivOfParityPreserving`, `oddLinearEquivOfParityPreserving`, `even_odd_linearEquiv_of_evenParity`, and `surface_betti_eq_of_evenParity`.

**Main declarations**

- `AlgebraicGeometry.toddTrunc2`, `AlgebraicGeometry.sqrtToddTrunc2`, `AlgebraicGeometry.sqrtToddTrunc2_sq_sub_toddTrunc2`, `AlgebraicGeometry.sqrtToddTrunc2_sq_eq_toddTrunc2`, `AlgebraicGeometry.IsGradedRatChow.sqrtToddTrunc2_sq_eq_toddTrunc2`.
- `AlgebraicGeometry.mukaiVector`, `AlgebraicGeometry.mukaiVector_deg1_eq`, `AlgebraicGeometry.mukaiVector_deg1_eq_of_torsion_canonical`, `AlgebraicGeometry.mukaiVector_deg1_ne_half_coeff`, `AlgebraicGeometry.mukaiVector_deg1_erratum_witness`, `AlgebraicGeometry.mukaiCorrespondence_comp_eq_of_grr`, `AlgebraicGeometry.mukaiCorrespondence_deg1_eq_of_torsion_canonical`.
- `AlgebraicGeometry.gradedEvenSubmodule`, `AlgebraicGeometry.gradedOddSubmodule`, `AlgebraicGeometry.IsParityPreserving`, `AlgebraicGeometry.evenLinearEquivOfParityPreserving`, `AlgebraicGeometry.oddLinearEquivOfParityPreserving`, `AlgebraicGeometry.even_odd_linearEquiv_of_evenParity`, `AlgebraicGeometry.surface_betti_eq_of_evenParity`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Mukai 1981](https://doi.org/10.1017/s002776300001922x), *Duality between D(X) and D(X̂) with its application to Picard sheaves*; [Orlov 1997](https://doi.org/10.1007/bf02399195), *Equivalences of derived categories and K3 surfaces*; [Căldăraru 2004](https://doi.org/10.1016/j.aim.2004.05.012), *The Mukai pairing—II: the Hochschild–Kostant–Rosenberg isomorphism*


### Strictly Perfect and Locally Perfect Complexes on Schemes

`PaperLib.AlgebraicGeometry.DerivedCategory.PerfectComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/PerfectComplex.lean) · 37 public theorems · 15 definitions · 985 lines

Strictly perfect complexes (`IsStrictlyPerfect`) and locally perfect objects `Perf(X)` (`derivedPerfect`) in `DerivedCategory X.Modules` for an arbitrary scheme `X : Scheme.{u}`, building on `PaperLib.AlgebraicGeometry.DerivedCategory.CoherentSubcategory` with retract stability and flatness of finite locally free sheaves, exactness of ambient flat pullback, `K`-flatness, Zariski locality, pullback stability, and non-trivial `Spec ℤ` witnesses.

**Main declarations**

- `instIsStableUnderRetractsIsFiniteLocallyFree`, `preservesFiniteLimits_tensorLeft_of_isFiniteLocallyFree`, `instPreservesFiniteLimitsPullbackOfFlat`.
- `IsStrictlyPerfect`, `IsStrictlyPerfect.isKFlat`, `IsStrictlyPerfect.isKFlat_pullback`, `derivedPerfect`, `derivedPerfect_Q_obj`, `derivedQuasicoherentBounded_Q_obj_of_isStrictlyPerfect`, `derivedPerfect_le_derivedQuasicoherent`, `cohomologicalBounded_isFinitePresentation_Q_obj_of_isStrictlyPerfect`, `derivedPerfect_restrictFunctor`, `derivedPerfect_iff_of_iSup_eq_top`, `derivedPerfect_biprod`, `derivedPerfect_of_distTriang_of_iSup_eq_top`, `derivedPerfect_of_retract_of_iSup_eq_top`, `derivedPerfect_pullback_of_flat`, `derivedPerfect_specInt_nontrivial_witness`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*


### Point-Like Objects, Skyscraper Complexes, Amplitude Collapse, and Shift Constancy

`PaperLib.AlgebraicGeometry.DerivedCategory.PointLike` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/PointLike.lean) · 54 public theorems · 14 definitions · 1,052 lines

Bondal--Orlov point-like and codimension-`n` point objects (`IsPointLike`, `IsBondalOrlovPoint`), division-ring indecomposability and socle-cosocle rigidity (`socleCosocleIso`), `t`-cohomology support, truncation-sandwich vanishing, abelian-heart amplitude collapse, shifted scheme skyscrapers on `X / Spec k`, `ℙ^n_k`, `ℙ^1_k`, and `𝔸^1_k`, Huybrechts's affine classification in `D(Mod-R)`, and topological shift constancy on connected spaces.

**Main declarations**

- `CategoryTheory.IsPointLike`, `CategoryTheory.IsBondalOrlovPoint`, `CategoryTheory.socleCosocleIso`, `CategoryTheory.Triangulated.TStructure.cohomologySupport`, `DerivedCategory.eq_and_nonempty_iso_singleFunctor_of_isPointLike`.
- `AlgebraicGeometry.pointSkyscraperComplex`, `ModuleCat.affinePointSkyscraperComplex`, `DerivedCategory.existsUnique_shift_iso_affinePointSkyscraperComplex_of_isPointLike`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bondal & Orlov 2001](https://doi.org/10.1023/a:1002470302976), *Reconstruction of a Variety from the Derived Category and Groups of Autoequivalences*; [Bridgeland 1999](https://doi.org/10.1112/s0024609398004998), *Equivalences of Triangulated Categories and Fourier-Mukai Transforms*


### Regular Noetherian Perfection, Singularity Vanishing, and the Dual-Number Hypersurface

`PaperLib.AlgebraicGeometry.DerivedCategory.RegularSingularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/RegularSingularity.lean) · 42 public theorems · 10 definitions · 714 lines

Formalizes the homological perfection and singularity-category dichotomy between left Noetherian rings of finite global homological dimension and singular hypersurfaces, modeled on Buchweitz's and Orlov's singularity category `D_sg(C) = D^b(C) / Perf(C)`:

1. **Verdier-quotient kernel and finite projective dimension perfection**: in any abelian category `C`, an object of `D^b(C)` vanishes in `SingularityCategory C` if and only if it belongs to `DerivedCategory.Bounded.perfect C`. When `C` has enough projectives and every object of `C` has finite projective dimension, `perfect C = ⊤` and every morphism space in `SingularityCategory C` is subsingleton.
2. **Regular Noetherian specialization and witnesses**: for any left Noetherian ring `A` with `globalDimension A ≤ d` (or `globalDimension A < ⊤`), `perfect (FGModuleCat A) = ⊤` and `ModuleCat.SingularityCategory A` vanishes identically with subsingleton morphism spaces, with concrete witnesses for fields `k`, polynomial rings `k[X]`, and commutative regular local rings.
3. **Dual-number hypersurface `DualNumber k = k[ε]` (`ε² = 0`) over a field `k`**: `k[ε]` is a Noetherian local ring of infinite global dimension (`¬ IsRegularLocalRing (DualNumber k)`), the short exact sequence `0 ⟶ k ⟶ k[ε] ⟶ k ⟶ 0` in `FGModuleCat (DualNumber k)` with free middle term induces both `1`-periodic and `2`-periodic shift isomorphisms `Q(k[0]) ≅ (Q(k[0]))⟦1⟧` and `Q(k[0]) ≅ (Q(k[0]))⟦2⟧` in `ModuleCat.SingularityCategory (DualNumber k)`, and the `k`-linear equivalences `Ext^n(k, k) ≃ₗ[k] k` and `Hom_{D^b}(k[0], k[0]⟦n⟧) ≃ₗ[k] k` for all `n : ℕ` force `k[0]` to be non-perfect in `D^b(mod-k[ε])` and non-zero in `D_sg(k[ε])`.

**Main declarations**

- `TauCeti.SingularityCategory.isZero_Q_obj_iff`, `TauCeti.DerivedCategory.Bounded.perfect_of_forall_hasProjectiveDimensionLT`, `TauCeti.DerivedCategory.Bounded.perfect_eq_top_of_forall_hasProjectiveDimensionLT`, `TauCeti.SingularityCategory.subsingleton_hom_of_forall_hasProjectiveDimensionLT`: Verdier kernel characterization, bounded-derived perfection, and subsingleton singularity Homs.
- `TauCeti.DerivedCategory.Bounded.perfect_fgModuleCat_of_globalDimension_le`, `TauCeti.DerivedCategory.Bounded.perfect_fgModuleCat_eq_top_of_globalDimension_le`, `TauCeti.DerivedCategory.Bounded.perfect_fgModuleCat_eq_top_of_globalDimension_lt_top`, `TauCeti.ModuleCat.SingularityCategory.subsingleton_hom_of_globalDimension_le`, `TauCeti.ModuleCat.SingularityCategory.isZero_of_globalDimension_lt_top`, `Polynomial.globalDimension_le_one`: Noetherian finite global dimension perfection and singularity vanishing, with witnesses on `k`, `Polynomial k`, and `IsRegularLocalRing R`.
- `DualNumber.freeFG`, `DualNumber.residueToFreeLinear`, `DualNumber.residueToFreeFG`, `DualNumber.projFG`, `DualNumber.residueFGShortComplex`, `DualNumber.residueFGShortComplex_shortExact`: the short exact sequence `0 ⟶ k ⟶ k[ε] ⟶ k ⟶ 0` in `FGModuleCat (DualNumber k)`.
- `DualNumber.nonempty_iso_Q_obj_shift_one_residueFG`, `DualNumber.nonempty_iso_Q_obj_shift_two_residueFG`, `DualNumber.isoQObjShiftOneResidueFG`, `DualNumber.isoQObjShiftTwoResidueFG`: `1`-periodic and `2`-periodic shift isomorphisms of `Q(k[0])` in `D_sg(k[ε])`.
- `DualNumber.extResidueFGEquiv`, `DualNumber.derivedShiftedHomResidueFGEquiv`, `DualNumber.boundedShiftedHomResidueFGEquiv`: `k`-linear equivalences of `Ext^n` and derived shifted Homs of `dualNumberResidueFG k` with `k` in every degree `n : ℕ`.
- `DualNumber.not_perfect_singleFunctor_residueFG`, `DualNumber.perfect_ne_top`, `DualNumber.not_isZero_Q_obj_residueFG`, `DualNumber.nontrivial_end_Q_obj_residueFG`: non-perfection of `k[0]` and non-vanishing of its image in `D_sg(k[ε])`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Krause 2005](https://doi.org/10.1112/s0010437x05001375), *The stable derived category of a Noetherian scheme*; [Orlov 2009](https://doi.org/10.1007/978-0-8176-4747-6_16), *Derived Categories of Coherent Sheaves and Triangulated Categories of Singularities*; [Orlov 2006](https://doi.org/10.1070/sm2006v197n12abeh003824), *Triangulated categories of singularities and equivalences between Landau-Ginzburg models*


### Multi-Term Semiorthogonal Decompositions, Functorial Triangles, and Verdier Quotients

`PaperLib.AlgebraicGeometry.DerivedCategory.Semiorthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/Semiorthogonal.lean) · 16 public theorems · 6 definitions · 448 lines

Extends `PaperLib.CategoryTheory.Triangulated.Semiorthogonal` (`ObjectProperty.*`) with `m`-term Postnikov semiorthogonal decompositions, functorial canonical-adjoint decomposition triangles `C ⥤ Triangle C`, triangulated Verdier quotient equivalences `B ≌ C / A` and `A ≌ C / B`, and concrete `D^b(FGModuleCat ℚ)` product-category witnesses.

**Main declarations**

- `CategoryTheory.Triangulated.asEquivalenceFunctorCommShift`: shift-commutation transfer along `Functor.asEquivalence`.
- `CategoryTheory.Triangulated.IsMultiSemiorthogonal`, `isMultiSemiorthogonal_def`, `isMultiSemiorthogonal_iff`, `isMultiSemiorthogonal_two_iff`.
- `CategoryTheory.Triangulated.existsUnique_decomposition_δ`, `decompositionδ`, `decompositionTriangle`, `decompositionTriangle_distinguished`.
- `CategoryTheory.Triangulated.isEquivalence_right_comp_localization`, `rightVerdierEquiv`, `instIsTriangulatedRightVerdierEquiv`, `isEquivalence_left_comp_localization`, `leftVerdierEquiv`, `instIsTriangulatedLeftVerdierEquiv`.
- `CategoryTheory.Triangulated.nontrivial_triangulatedK0_boundedDerived_rat`, `not_isSemiorthogonalDecomposition_prodSndKernel_self`, `exists_nontrivial_admissible_semiorthogonalDecomposition`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Bondal & Kapranov 1990](https://doi.org/10.1070/im1990v035n03abeh000716), *Representable functors, Serre functors, and mutations*; [Orlov 1993](https://doi.org/10.1070/im1993v041n01abeh002182), *Projective bundles, monoidal transformations, and derived categories of coherent sheaves*


### Bondal–Kapranov Serre Functors, Equivalence Commutation, and Canonical Invariance

`PaperLib.AlgebraicGeometry.DerivedCategory.SerreFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/SerreFunctor.lean) · 42 public theorems · 23 definitions · 900 lines

Formalizes Bondal–Kapranov Serre pairings on `k`-linear endofunctors, their bridge to canonical `CategoryTheory.SerreFunctor`, Yoneda uniqueness, equivalence/shift commutation, Serre dimension and canonical twist order invariance, and `[Nontrivial]` witnesses on `DerivedCategory.Bounded (FGModuleCat k)`.

**Main declarations**

- `CategoryTheory.SerrePairing`, `CategoryTheory.SerrePairing.trace`, `CategoryTheory.SerreFunctor.toSerrePairing`, `CategoryTheory.SerreFunctor.ofEquivalencePairing`
- `CategoryTheory.SerrePairing.unique_intertwining_natTrans`, `CategoryTheory.SerrePairing.uniqueIso`
- `CategoryTheory.SerrePairing.transport`, `CategoryTheory.SerreFunctor.transport`, `CategoryTheory.SerreFunctor.commIso`, `CategoryTheory.SerreFunctor.iterCommIso`, `CategoryTheory.SerreFunctor.shiftCommIso`
- `CategoryTheory.Triangulated.serre_dim_eq_of_bounded_tAmplitude`, `CategoryTheory.Triangulated.canonicalTwistCommIso`, `CategoryTheory.Triangulated.nonempty_iter_iso_id_iff`
- `CategoryTheory.BoundedDerivedFGMod.serreFunctor`, `CategoryTheory.BoundedDerivedFGMod.serreFunctor_trace_single_ne_zero`, `CategoryTheory.BoundedDerivedFGMod.isEmpty_serrePairing_shift_nonzero`

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Bondal & Kapranov 1990](https://doi.org/10.1070/im1990v035n03abeh000716), *Representable functors, Serre functors, and mutations*; [Bondal & Orlov 2001](https://doi.org/10.1023/a:1002470302976), *Reconstruction of a Variety from the Derived Category and Groups of Autoequivalences*


### Explicit Grothendieck Duality Witness on `Spec k`

`PaperLib.AlgebraicGeometry.DerivedCategory.SpecFieldDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/SpecFieldDuality.lean) · 0 public theorems · 31 definitions · 1,498 lines

This module constructs concrete `[Nontrivial]` involutive Grothendieck duality witnesses `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.specField` on `Spec (.of k)` and `PaperLib.DerivedCategory.RingDualizingEquiv.field` on `CommRingCat.of k` for any field `k` under standard Lean axioms, by lifting termwise `k`-linear dualization of cochain complexes across the homotopy and derived categories and transporting along `ModuleCat.{u} k ≌ (Spec (.of k)).Modules`.

**Main declarations**

- `PaperLib.AlgebraicGeometry.Scheme.Modules.DualizingEquiv.specField`,
- `PaperLib.DerivedCategory.RingDualizingEquiv.field`.

**Sources**: [Conrad 2000](https://doi.org/10.1007/b75857), *Grothendieck Duality and Base Change*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kleiman 1980](https://openalex.org/W205551966), *Relative duality for quasi-coherent sheaves*


### Untwisted Open-Cover Gluing Equivalence and Derived Comparison

`PaperLib.AlgebraicGeometry.DerivedCategory.TwistedGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/TwistedGluing.lean) · 5 public theorems · 22 definitions · 781 lines

For an arbitrary scheme `X` and an open cover `U : ι → X.Opens`, this module completes the untwisted (`α = 1`) descent comparison begun in `TwistedSheaf`: every untwisted twisted `𝒪_X`-module `(F_i, g_{ij}) ∈ TwistedModule U 1` glues to a global `𝒪_X`-module `M : X.Modules`, proving essential surjectivity of `toTwistedModuleOne U` and yielding the additive equivalence `untwistedGluingEquiv : X.Modules ≌ TwistedModule U 1` together with its unbounded and bounded triangulated derived equivalences `D(𝒪_X) ≌ D(X, U, 1)` and `D^b(𝒪_X) ≌ D^b(X, U, 1)`, plus non-trivial `Spec ℤ` witnesses.

**Main declarations**

- `AlgebraicGeometry.essSurj_toTwistedModuleOne`: essential surjectivity of `toTwistedModuleOne U` via open-cover gluing of chart pushforwards.
- `AlgebraicGeometry.isEquivalence_toTwistedModuleOne`, `AlgebraicGeometry.untwistedGluingEquiv`: untwisted open-cover descent equivalence `Mod(𝒪_X) ≌ Mod(X, U, 1)` for any open cover `U`.
- `AlgebraicGeometry.untwistedDerivedEquiv`, `AlgebraicGeometry.untwistedBoundedDerivedEquiv`: induced triangulated equivalences `D(𝒪_X) ≌ D(X, U, 1)` and `D^b(𝒪_X) ≌ D^b(X, U, 1)`.
- `AlgebraicGeometry.nontrivial_twistedModule_specInt_witness`, `AlgebraicGeometry.not_faithful_toTwistedModuleOne_specInt_witness`: positive and negative `[Nontrivial]` witnesses on `Spec ℤ`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*; [Caldararu 2002](https://doi.org/10.1515/crll.2002.022), *Derived categories of twisted sheaves on elliptic threefolds*; [Lieblich 2007](https://doi.org/10.1215/s0012-7094-07-13812-2), *Moduli of twisted sheaves*


### Categories of `α`-Twisted `𝒪_X`-Modules and Their Abelian and Derived Structures

`PaperLib.AlgebraicGeometry.DerivedCategory.TwistedModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/TwistedModule.lean) · 30 public theorems · 20 definitions · 786 lines

For an arbitrary scheme `X`, an indexed open family `U : ι → X.Opens`, and a multiplicative Čech `2`-cocycle `α : UnitTwoCocycle U`, this module defines Căldăraru's category `TwistedModule U α` (`Mod(X, U, α)`) of `α`-twisted `𝒪_X`-modules on `U`, establishes chartwise zero objects, biproducts, kernels, cokernels, images, and the `Abelian` structure on `TwistedModule U α` with exact chart evaluation functors `evalFunctor U α i : TwistedModule U α ⥤ (U i).toScheme.Modules`, equips `TwistedModule U α` with its standard `HasDerivedCategory` instance, and provides `2`-cocycle transport equivalences `congrEquiv`.

**Main declarations**

- `AlgebraicGeometry.TwistedModule`, `AlgebraicGeometry.TwistedModule.Hom`: category `Mod(X, U, α)` of `α`-twisted `𝒪_X`-modules `(F_i, g_{ij})` on `U : ι → X.Opens`.
- `AlgebraicGeometry.TwistedModule.evalFunctor`: exact chart evaluation functor `Mod(X, U, α) ⥤ Mod(𝒪_{U_i})`.
- `AlgebraicGeometry.TwistedModule.instAbelian`: abelian category structure on `TwistedModule U α`.
- `AlgebraicGeometry.TwistedModule.hasDerivedCategory`: standard `HasDerivedCategory` witness for `DerivedCategory (TwistedModule U α)` and `DerivedCategory.Bounded (TwistedModule U α)`.
- `AlgebraicGeometry.TwistedModule.congrFunctor`, `AlgebraicGeometry.TwistedModule.congrEquiv`: transport functor and equivalence along an equality `α = β` of `2`-cocycles.
- `AlgebraicGeometry.TwistedModule.nontrivial_end_specInt`: proved under standard Lean axioms, `[Nontrivial]` witness for endomorphisms in `TwistedModule` on `Spec (.of ℤ)`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*; [Caldararu 2002](https://doi.org/10.1515/crll.2002.022), *Derived categories of twisted sheaves on elliptic threefolds*; [Lieblich 2007](https://doi.org/10.1215/s0012-7094-07-13812-2), *Moduli of twisted sheaves*


### Căldăraru Untwisting, Picard Ambiguity, and Fully Faithful Open-Cover Restriction

`PaperLib.AlgebraicGeometry.DerivedCategory.TwistedSheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/TwistedSheaf.lean) · 21 public theorems · 14 definitions · 675 lines

For an arbitrary scheme `X` and an indexed family `U : ι → X.Opens` of open subsets of `X`, this module establishes Căldăraru's untwisting equivalences `Ψ_u : Mod(X, U, α) ≌ Mod(X, U, α * δ¹ u)` along multiplicative `1`-cochains `u`, their monoidal laws `Ψ_1 ≅ 𝟭` and `Ψ_u ⋙ Ψ_{u'} ≅ Ψ_{u' * u}`, the induced triangulated equivalences on unbounded and bounded derived categories, the Picard `1`-cocycle ambiguity relating two trivializations of `α`, and the fully faithful untwisted restriction functor `toTwistedModuleOne U : X.Modules ⥤ TwistedModule U 1` for an open cover `U` (completed to an equivalence in `TwistedGluing`).

**Main declarations**

- `AlgebraicGeometry.TwistedModule.untwistObj`, `AlgebraicGeometry.TwistedModule.untwistFunctor`, `AlgebraicGeometry.TwistedModule.untwistEquiv`: Căldăraru untwisting functor and equivalence `Ψ_u : Mod(X, U, α) ≌ Mod(X, U, α * δ¹ u)`.
- `AlgebraicGeometry.TwistedModule.untwistFunctorOneIso`, `AlgebraicGeometry.TwistedModule.untwistFunctorCompIso`: monoidal coherence `Ψ_1 ≅ 𝟭` and `Ψ_u ⋙ Ψ_{u'} ≅ Ψ_{u' * u}`.
- `AlgebraicGeometry.TwistedModule.untwistDerivedEquiv`, `AlgebraicGeometry.TwistedModule.untwistBoundedDerivedEquiv`: induced triangulated equivalences on `D(X, U, -)` and `D^b(X, U, -)`.
- `AlgebraicGeometry.TwistedModule.untwistTrivializationEquiv`, `AlgebraicGeometry.TwistedModule.picardUntwistAutoEquiv`, `AlgebraicGeometry.TwistedModule.untwistTrivializationAmbiguityIso`: trivialization equivalences and Picard `1`-cocycle ambiguity.
- `AlgebraicGeometry.toTwistedModuleOne`, `AlgebraicGeometry.faithful_toTwistedModuleOne`, `AlgebraicGeometry.full_toTwistedModuleOne`: untwisted restriction functor and full faithfulness on open covers.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*; [Caldararu 2002](https://doi.org/10.1515/crll.2002.022), *Derived categories of twisted sheaves on elliptic threefolds*; [Lieblich 2007](https://doi.org/10.1215/s0012-7094-07-13812-2), *Moduli of twisted sheaves*


### Character Weight Decompositions, Brauer Twisting, Giraud Contraction, and Integral Transforms

`PaperLib.AlgebraicGeometry.DerivedCategory.TwistedWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedCategory/TwistedWeight.lean) · 71 public theorems · 36 definitions · 1,411 lines

Foundations (under standard Lean axioms) for Brauer-twisted morphisms, torsion subgroups, diagonalizable-group weight decompositions, Giraud contraction equivalences, and categorical integral-transform functors:

1. **Cohomological Brauer group, twisted morphisms, and torsion subgroups**: `Scheme.EtaleBrauer`, contravariant `smallEtaleGmCohomologyMap` (`id`/`comp`), `etaleBrauerPullback`, `etaleBrauerPrimeToExpCharPullback`, `relativeTwistingClass`, `IsUntwistedMorphism`, `IsTwistedSchemeIso`, `primeToExpCharSubgroup` / `primeToExpCharSubgroupMap`, and `nTorsionSubgroup` / `nTorsionSubgroupMap`.
2. **Pure-weight comodules & determinant weight laws**: `IsPureWeight` on `MonoidAlgebra R X` comodules, closure under subcomodules, quotients, products, tensors (`a * b`), duals (`a⁻¹`), and exterior powers (`a ^ d`), plus `det_coefficientMatrix_eq_single_pow`, `detWeight_alternating_eq_pow`, and `prod_detWeight_eq_zpow`.
3. **Giraud character contraction**: abelian category `PureWeightComodule R X a`, `giraudContractionFunctor`, exact abelian equivalence `giraudContractionEquiv`, and triangulated equivalences `giraudContractionDerivedEquiv` / `giraudContractionBoundedDerivedEquiv`.
4. **Canonical integral-transform (Fourier–Mukai) functors**: `integralTransformFunctor`, `integralTransformFunctorMap`, `integralTransformFunctorIso`, and `integralTransformFunctorUnitIso`.

**Main declarations**

- `AlgebraicGeometry.Scheme.EtaleBrauer`, `AlgebraicGeometry.Scheme.Hom.smallEtaleGmCohomologyMap`, `AlgebraicGeometry.Scheme.Hom.etaleBrauerPullback`, `AlgebraicGeometry.Scheme.Hom.etaleBrauerPrimeToExpCharPullback`, `AlgebraicGeometry.Scheme.relativeTwistingClass`, `AlgebraicGeometry.Scheme.IsUntwistedMorphism`, `AlgebraicGeometry.Scheme.IsTwistedSchemeIso`, `AlgebraicGeometry.primeToExpCharSubgroup`, `AlgebraicGeometry.primeToExpCharSubgroupMap`, `AlgebraicGeometry.nTorsionSubgroup`, `AlgebraicGeometry.nTorsionSubgroupMap`.
- `AlgebraicGeometry.IsPureWeight`, `AlgebraicGeometry.isPureWeight_tensor`, `AlgebraicGeometry.isPureWeight_dual`, `AlgebraicGeometry.isPureWeight_exteriorPower`, `AlgebraicGeometry.det_coefficientMatrix_eq_single_pow`, `AlgebraicGeometry.detWeight_alternating_eq_pow`, `AlgebraicGeometry.prod_detWeight_eq_zpow`.
- `AlgebraicGeometry.PureWeightComodule`, `AlgebraicGeometry.giraudContractionEquiv`, `AlgebraicGeometry.giraudContractionDerivedEquiv`, `AlgebraicGeometry.giraudContractionBoundedDerivedEquiv`.
- `AlgebraicGeometry.integralTransformFunctor`, `AlgebraicGeometry.integralTransformFunctorMap`, `AlgebraicGeometry.integralTransformFunctorIso`, `AlgebraicGeometry.integralTransformFunctorUnitIso`.

**Sources**: [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Lieblich 2007](https://doi.org/10.1215/s0012-7094-07-13812-2), *Moduli of twisted sheaves*; [Caldararu 2002](https://doi.org/10.1515/crll.2002.022), *Derived categories of twisted sheaves on elliptic threefolds*


