# DG

Area `PaperLib.CategoryTheory.DG` of DeepMind's PaperLib: 14 modules, 515 public theorems, 172 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BarCobar/BarConstruction` | 24 | Reduced Bar Construction and the Bar--Cobar Adjunction |
| `BarCobar/CobarCoalgebra` | 45 | Coaugmented DG Coalgebras, Conilpotency, and the Cobar Construction |
| `BarCobar/DGRightComodule` | 25 | Graded Quasi-Isomorphisms and Right Differential Graded Comodules |
| `BarCobar/TwistingAdjunction` | 37 | Convolution DG Algebra and Maurer--Cartan Twisting Morphisms |
| `Cohomology/Basic` | 57 | The Graded Cohomology Category and Degree-Zero Homotopy Embedding |
| `Cohomology/EndAlgebra` | 16 | The Graded Endomorphism Cohomology Algebra of a DG Object |
| `Cohomology/Functor` | 33 | Graded Cohomology Functoriality, Quasi-Equivalence Detection, and Shift Closure |
| `GaugeEquivalence` | 85 | Maurer--Cartan Curvature, Affine Gauge Equivalence, and Twisted Objects |
| `MorphismIdeal/Acyclic` | 23 | Acyclic Morphism Ideals, Opposite and Restricted Ideals, and Separation Witnesses |
| `MorphismIdeal/Basic` | 38 | Differential Graded Two-Sided Morphism Ideals and Their Complete Lattice |
| `MorphismIdeal/EndIdeal` | 8 | Endomorphism Corner Ideals and the Single-Object Ideal Correspondence |
| `MorphismIdeal/Quotient` | 37 | Quotient Differential Graded Categories, Universal Factorization, and First Isomorphism |
| `PretriangulatedInvariance` | 17 | Preservation of Quasi-Equivalences by Shift, Additive, and Pretriangulated Envelopes |
| `QuasiEquivalence` | 70 | Natural Homotopies and Two-Out-of-Three Laws for DG Categories |

### Reduced Bar Construction and the Bar--Cobar Adjunction

`PaperLib.CategoryTheory.DG.BarCobar.BarConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/BarCobar/BarConstruction.lean) · 24 public theorems · 19 definitions · 1,325 lines

This module constructs the reduced bar differential graded coalgebra `B(A) = T^c(s \ker \varepsilon_A)` of an augmented differential graded algebra `(A, dA, eA)` over any commutative ring `R`, proves the universal properties of both the cobar construction `Ω C` and the bar construction `B(A)`, and establishes the fundamental Bar--Cobar adjunction `Ω ⊣ B` together with its unit and counit, under standard Lean axioms.

**Main definitions**

- `PaperLib.BarCobar.BarCarrier`, `PaperLib.BarCobar.barIdealGrading`, `PaperLib.BarCobar.barGrading`, `PaperLib.BarCobar.barDiff`: the reduced bar DG coalgebra `B(A)` on `TauCeti.TensorWords R eA.augmentationIdeal.toSubmodule`.
- `PaperLib.BarCobar.cobarNonAugUniversalEquiv`, `PaperLib.BarCobar.cobarUniversalEquiv`, `PaperLib.BarCobar.barUniversalEquiv`, `PaperLib.BarCobar.barCobarAdjunctionEquiv`: the universal equivalences and Bar--Cobar adjunction.
- `PaperLib.BarCobar.universalCobarTwisting`, `PaperLib.BarCobar.universalBarTwisting`, `PaperLib.BarCobar.barCobarUnit`, `PaperLib.BarCobar.barCobarCounit`: the universal twisting morphisms, unit `C → B(Ω C)`, and counit `Ω(B A) → A`.

**Main results**

- `PaperLib.BarCobar.isConilpotentCoaugDGCoalgebra_bar`: `B(A)` is a conilpotent coaugmented differential graded coalgebra.
- `PaperLib.BarCobar.isAugmentedTwistingMorphism_universalCobarTwisting`, `PaperLib.BarCobar.isAugmentedTwistingMorphism_universalBarTwisting`: universal twisting morphisms for `Ω C` and `B(A)`.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Coaugmented DG Coalgebras, Conilpotency, and the Cobar Construction

`PaperLib.CategoryTheory.DG.BarCobar.CobarCoalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/BarCobar/CobarCoalgebra.lean) · 45 public theorems · 10 definitions · 653 lines

This module develops internally `ℤ`-graded coalgebras, coaugmented and conilpotent differential graded coalgebras, the reduced non-counital DG coalgebra structure on `ker ε`, the cobar DG algebra `Ω C` with its canonical augmentation, and morphisms of coaugmented DG coalgebras over any commutative ring `R`, under standard Lean axioms.

**Main definitions**

- `PaperLib.BarCobar.IsGradedCoalgebra`: an internally `ℤ`-graded coalgebra whose comultiplication and counit are homogeneous of degree zero.
- `PaperLib.BarCobar.IsCoaugDGCoalgebra`: a coaugmented differential graded coalgebra.
- `PaperLib.BarCobar.IsConilpotentCoaugDGCoalgebra`: a conilpotent coaugmented DG coalgebra.
- `PaperLib.BarCobar.reducedCoalgebraGrading`, `PaperLib.BarCobar.reducedCoalgebraDiff`, `PaperLib.BarCobar.cobarDGA`, `PaperLib.BarCobar.cobarAug`: the reduced non-counital DG coalgebra on `ker ε` and its cobar differential graded algebra `Ω C` with canonical augmentation.
- `PaperLib.BarCobar.CoaugDGCoalgHom`: morphisms of coaugmented DG coalgebras.

**Main results**

- `PaperLib.BarCobar.isNonCounitalDGCoalgebra_kerCounit`: `ker ε` with `Coalgebra.kerCounitComul` is a non-counital DG coalgebra.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Graded Quasi-Isomorphisms and Right Differential Graded Comodules

`PaperLib.CategoryTheory.DG.BarCobar.DGRightComodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/BarCobar/DGRightComodule.lean) · 25 public theorems · 9 definitions · 808 lines

This module introduces the degreewise quasi-isomorphism predicate `IsGradedQuasiIso` for homogeneous chain maps over a commutative ring `R`, bridges it with `QuasiIso` on `CochainComplex (ModuleCat R) ℤ`, `TauCeti.DGAlgHom.toCochainMap`, `TauCeti.DGRightModuleHom.IsQuasiIso`, and `TauCeti.LinearContraction`, and develops right differential graded comodules (`IsDGRightComodule`, `DGRightComoduleHom`, `DGRightComoduleCat`) over a coaugmented DG coalgebra `(C, G, dC)`, under standard Lean axioms.

**Main definitions**

- `PaperLib.BarCobar.IsGradedQuasiIso`: degreewise cohomology isomorphism condition for homogeneous degree-zero chain maps.
- `PaperLib.BarCobar.IsDGRightComodule`: right differential graded comodule predicate over a coaugmented DG coalgebra.
- `PaperLib.BarCobar.DGRightComoduleHom`, `PaperLib.BarCobar.DGRightComoduleCat`, `PaperLib.BarCobar.DGRightComoduleCat.quasiIsos`: morphisms, bundled category, and quasi-isomorphism class of right DG `C`-comodules.

**Main results**

- `PaperLib.BarCobar.IsGradedQuasiIso.comp`, `PaperLib.BarCobar.IsGradedQuasiIso.of_comp_left`, `PaperLib.BarCobar.IsGradedQuasiIso.of_comp_right`: two-out-of-three laws.
- `PaperLib.BarCobar.isGradedQuasiIso_incl_of_linearContraction`, `PaperLib.BarCobar.isGradedQuasiIso_proj_of_linearContraction`: contraction quasi-isomorphisms.
- `PaperLib.BarCobar.isGradedQuasiIso_iff_dgRightModuleHom_isQuasiIso`, `PaperLib.BarCobar.isGradedQuasiIso_iff_quasiIso_dgAlgHom`: bridges to `TauCeti` DG modules and DG algebras.
- `PaperLib.BarCobar.IsCoaugDGCoalgebra.isDGRightComodule`: self-comodule structure on a coaugmented DG coalgebra.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Convolution DG Algebra and Maurer--Cartan Twisting Morphisms

`PaperLib.CategoryTheory.DG.BarCobar.TwistingAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/BarCobar/TwistingAdjunction.lean) · 37 public theorems · 19 definitions · 974 lines

This module constructs the convolution differential graded algebra `ConvHom(C, A)` from a coaugmented DG coalgebra `C` to a DG algebra `A`, characterizes Maurer--Cartan elements as twisting morphisms `Tw(C, A)`, and establishes the bijection between twisting morphisms on `C` and twisting cochains on the reduced coalgebra `ker ε`, under standard Lean axioms.

**Main definitions**

- `PaperLib.BarCobar.ConvHom`, `PaperLib.BarCobar.ConvHom.grading`, `PaperLib.BarCobar.convMul`, `PaperLib.BarCobar.convDiff`: the convolution differential graded algebra `Hom(C, A)`.
- `PaperLib.BarCobar.IsTwistingMorphism`, `PaperLib.BarCobar.IsAugmentedTwistingMorphism`: degree-one twisting morphisms `C → A` and their augmented counterparts.

**Main results**

- `PaperLib.BarCobar.isDGAlgebra_convDiff`: `ConvHom` is a differential graded algebra.
- `PaperLib.BarCobar.isTwistingMorphism_iff_isMaurerCartan`: twisting morphisms coincide with Maurer--Cartan elements of `ConvHom` annihilating the coaugmentation unit.
- `PaperLib.BarCobar.twistingMorphismEquivTwistingCochain`: twisting morphisms on `C` correspond bijectively to twisting cochains on `ker ε`.
- `PaperLib.BarCobar.augmentedTwistingMorphismEquiv`: augmented twisting morphisms correspond bijectively to augmented twisting cochains on `ker ε`.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### The Graded Cohomology Category and Degree-Zero Homotopy Embedding

`PaperLib.CategoryTheory.DG.Cohomology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/Cohomology/Basic.lean) · 57 public theorems · 16 definitions · 659 lines

For a differential graded category `C` over a commutative ring `R`, this module defines degree-`n` cocycles `TauCeti.dgCyclesDeg`, coboundaries `TauCeti.dgBoundariesDeg`, cohomology `R`-modules `TauCeti.DGCohomology R n X Y`, bilinear graded cohomology composition `TauCeti.dgCohomologyComp`, and the total internally `ℤ`-graded `R`-linear cohomology category `TauCeti.DGCohomologyCategory R C` (`H*(C)`), together with the faithful degree-zero `R`-linear embedding `TauCeti.dgHomotopyToCohomology : DGHomotopyCategory R C ⥤ DGCohomologyCategory R C`.

**Main declarations**

- `TauCeti.dgCyclesDeg`, `TauCeti.dgBoundariesDeg`, `TauCeti.dgBoundariesDeg_le_dgCyclesDeg`, `TauCeti.DGCohomology`, `TauCeti.dgCohomologyClassLinearMap`, `TauCeti.dgCohomologyClass`, `TauCeti.exists_dgCohomologyClass_eq`, `TauCeti.dgCohomologyClass_eq_zero_iff`, `TauCeti.dgCohomologyClass_eq_iff`
- `TauCeti.dgCohomologyComp`, `TauCeti.dgCohomologyComp_assoc`, `TauCeti.dgCohomologyId`, `TauCeti.dgCohomologyId_dgCohomologyComp`, `TauCeti.dgCohomologyComp_dgCohomologyId`, `TauCeti.dgTotalCohomologyComp`
- `TauCeti.DGCohomologyCategory`, `TauCeti.DGCohomologyCategory.of`, `TauCeti.DGCohomologyCategory.underlying`, `TauCeti.DGCohomologyCategory.homLof`, `TauCeti.DGCohomologyCategory.instGradedLinear`, `TauCeti.DGCohomologyCategory.cohomologyHomPieceEquiv`
- `TauCeti.dgHomotopyToCohomology`, `TauCeti.dgHomotopyToCohomologyHomEquiv`, `TauCeti.dgHomotopyIsoEquivDegZeroIso`, `TauCeti.isEquivalence_dgHomotopyToCohomology_of_subsingleton`

**Literature-linked results**

- *theorem, exact match* — Well-definedness and associativity of graded cohomology composition in H*(C). (5 declarations; Keller 1994; Keller 2006)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*


### The Graded Endomorphism Cohomology Algebra of a DG Object

`PaperLib.CategoryTheory.DG.Cohomology.EndAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/Cohomology/EndAlgebra.lean) · 16 public theorems · 7 definitions · 456 lines

For an object `X` of a differential graded category `C` over a commutative ring `R`, this module equips the graded endomorphism cohomology `TauCeti.DGCohomologyEnd R X = ⨁ n : ℤ, H^n(C)(X, X)` with its Keller-signed `ℤ`-graded `R`-algebra structure (`GradedMonoid.GMonoid`, `DirectSum.GRing`, `DirectSum.GAlgebra`, `GradedAlgebra`), compares its multiplication with categorical composition in `End (DGCohomologyCategory.of R X)` via the Koszul sign, and establishes the graded `R`-algebra isomorphism `TauCeti.DGCohomologyEnd.endCohomologyAlgEquiv` with the cohomology algebra `(DGEnd.isDGAlgebra X).Cohomology` of the endomorphism DG algebra `TauCeti.DGEnd R X`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `TauCeti.DGCohomologyEnd.gOne`, `TauCeti.DGCohomologyEnd.gMul`, `TauCeti.DGCohomologyEnd.gOne_def`, `TauCeti.DGCohomologyEnd.gMul_def`, `TauCeti.DGCohomologyEnd.gMonoid`, `TauCeti.DGCohomologyEnd.gRing`, `TauCeti.DGCohomologyEnd.gAlgebra`
- `TauCeti.DGCohomologyEnd`, `TauCeti.DGCohomologyEnd.lof`, `TauCeti.DGCohomologyEnd.lof_mul_lof`, `TauCeti.DGCohomologyEnd.lof_mul_lof_self`, `TauCeti.DGCohomologyEnd.one_def`, `TauCeti.DGCohomologyEnd.algebraMap_apply`, `TauCeti.DGCohomologyEnd.grading`, `TauCeti.DGCohomologyEnd.lof_mem_grading`, `TauCeti.DGCohomologyEnd.mem_grading_iff`, `TauCeti.DGCohomologyEnd.instGradedMonoidGrading`, `TauCeti.DGCohomologyEnd.instGradedAlgebra`
- `TauCeti.DGCohomologyEnd.toCatEndLinearEquiv`, `TauCeti.DGCohomologyEnd.toCatEndLinearEquiv_lof_asHom`, `TauCeti.DGCohomologyEnd.toCatEndLinearEquiv_one`, `TauCeti.DGCohomologyEnd.toCatEndLinearEquiv_lof_mul_lof`, `TauCeti.DGCohomologyEnd.catEnd_of_homLof_mul`
- `TauCeti.DGCohomologyEnd.lof_mem_dgEnd_cycles_iff`, `TauCeti.DGCohomologyEnd.endCohomologyAlgEquiv`, `TauCeti.DGCohomologyEnd.endCohomologyAlgEquiv_mk_lof`, `TauCeti.DGCohomologyEnd.endCohomologyAlgEquiv_mem_grading_iff`, `TauCeti.DGCohomologyEnd.map_cohomologyGrading_endCohomologyAlgEquiv`

**Literature-linked results**

- *theorem, exact match* — Koszul-sign comparison between Keller-signed product and categorical composition, and grading preservation of endCohomologyAlgEquiv. (3 declarations; Keller 1994; Keller 2006)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*


### Graded Cohomology Functoriality, Quasi-Equivalence Detection, and Shift Closure

`PaperLib.CategoryTheory.DG.Cohomology.Functor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/Cohomology/Functor.lean) · 33 public theorems · 14 definitions · 870 lines

For differential graded functors `F : C → D` over a commutative ring `R`, this module (in namespace `PaperLib.CategoryTheory.DG`) constructs the internally `ℤ`-graded `R`-linear total cohomology functor `PaperLib.CategoryTheory.DG.mapDGCohomologyCategory : H*(C) ⥤ H*(D)`, proves sharp cohomological detection of quasi-fully faithful functors and quasi-equivalences, establishes shifted cohomology identifications in `TauCeti.DGShiftClosure C` together with degree-zero isomorphism reflection, and constructs a `[Nontrivial R]` separation example showing that equivalence on `H⁰` alone does not detect quasi-fully faithfulness. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CategoryTheory.DG.mapDGCohomologyHomLinearMap`: morphism-level direct sum of induced cohomology `R`-linear maps `⨁ n : ℤ, H^n(F_{X,Y})`.
- `PaperLib.CategoryTheory.DG.mapDGCohomologyCategory`: total graded cohomology functor `H*(F) : H*(C) ⥤ H*(D)`.
- `PaperLib.CategoryTheory.DG.mapDGCohomologyCategoryIdIso` and `PaperLib.CategoryTheory.DG.mapDGCohomologyCategoryCompIso`: canonical natural isomorphisms witnessing pseudofunctoriality `H*(Id_C) ≅ 𝟭 H*(C)` and `H*(F ≫ G) ≅ H*(F) ⋙ H*(G)`.
- `PaperLib.CategoryTheory.DG.DGShiftClosure.dgCohomologyEquiv`, `PaperLib.CategoryTheory.DG.DGShiftClosure.dgCohomologyIsoOfEq`, and `PaperLib.CategoryTheory.DG.DGShiftClosure.dgHomotopyHomEquivCohomology`: shifted cohomology linear equivalences `H^n(C[ℤ])(X[r], Y[s]) ≃ₗ[R] H^{n + s - r}(C)(X, Y)` and the degree-zero homotopy recovery `H⁰(C[ℤ])(X[0], Y[n]) ≃ₗ[R] H^n(C)(X, Y)`.

**Main results**

- `PaperLib.CategoryTheory.DG.dgMap_mem_dgCyclesDeg`, `PaperLib.CategoryTheory.DG.dgMap_mem_dgBoundariesDeg`, `PaperLib.CategoryTheory.DG.homologyMap_dgCohomologyId`, `PaperLib.CategoryTheory.DG.homologyMap_dgCohomologyComp`, `PaperLib.CategoryTheory.DG.mapDGCohomologyHomLinearMap_lof`, `PaperLib.CategoryTheory.DG.mapDGCohomologyHomLinearMap_dgTotalCohomologyComp`, `PaperLib.CategoryTheory.DG.mapDGCohomologyCategory_map_homLof`, and `PaperLib.CategoryTheory.DG.mapDGCohomologyCategory_map_homLof_dgCohomologyClass`: cocycle/coboundary preservation and identity/composition compatibility of `H*(F)`.
- `PaperLib.CategoryTheory.DG.instAdditiveMapDGCohomologyCategory`, `PaperLib.CategoryTheory.DG.instLinearMapDGCohomologyCategory`, `PaperLib.CategoryTheory.DG.instIsGradedLinearMapDGCohomologyCategory`, `PaperLib.CategoryTheory.DG.dgHomotopyToCohomology_comp_mapDGCohomologyCategory`, `PaperLib.CategoryTheory.DG.mapDGCohomologyHomLinearMap_id`, and `PaperLib.CategoryTheory.DG.mapDGCohomologyHomLinearMap_comp`: graded linearity, natural compatibility with `dgHomotopyToCohomology`, and direct-sum functoriality laws.
- `PaperLib.CategoryTheory.DG.faithful_mapDGCohomologyCategory_iff`, `PaperLib.CategoryTheory.DG.full_mapDGCohomologyCategory_iff`, `PaperLib.CategoryTheory.DG.isQuasiFullyFaithful_iff_full_and_faithful_mapDGCohomologyCategory`, `PaperLib.CategoryTheory.DG.isQuasiEquivalence_iff_mapDGCohomologyCategory`, `PaperLib.CategoryTheory.DG.IsQuasiEquivalence.isEquivalence_mapDGCohomologyCategory`, `PaperLib.CategoryTheory.DG.IsQuasiFullyFaithful.isIso_mapDGHomotopyCategory_map_iff`, and `PaperLib.CategoryTheory.DG.IsQuasiFullyFaithful.nonempty_iso_mapDGHomotopyCategory_iff`: cohomological detection of quasi-full-faithfulness and quasi-equivalences, and `H⁰` isomorphism reflection.
- `PaperLib.CategoryTheory.DG.DGShiftClosure.dgHomEquiv_mem_dgCyclesDeg_iff`, `PaperLib.CategoryTheory.DG.DGShiftClosure.dgHomEquiv_mem_dgBoundariesDeg_iff`, `PaperLib.CategoryTheory.DG.DGShiftClosure.dgCohomologyEquiv_dgCohomologyClass`, and `PaperLib.CategoryTheory.DG.DGShiftClosure.dgHomotopyHomEquivCohomology_homOf`: shift-closure cocycle/coboundary and cohomology-class identifications.
- `PaperLib.CategoryTheory.DG.exists_isEquivalence_mapDGHomotopyCategory_not_isQuasiFullyFaithful`: sharpness separation showing an equivalence on `H⁰` need not be quasi-fully faithful.

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Riehl 2017, *Category theory in context*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Maurer--Cartan Curvature, Affine Gauge Equivalence, and Twisted Objects

`PaperLib.CategoryTheory.DG.GaugeEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/GaugeEquivalence.lean) · 85 public theorems · 21 definitions · 1,280 lines

In a differential graded category `C` over a commutative ring `R`, perturbing the differential of an object `X : C` by a degree-one endomorphism `δ : DGHom R 1 X X` is governed by the enriched Maurer--Cartan curvature `CategoryTheory.DG.dgMCCurvature R δ = d δ - dgComp δ δ` in degree two, whose vanishing characterizes twisted objects `(X, δ)` in `TauCeti.DGTwistedObject R C`.

**Main declarations**

- `CategoryTheory.DG.dgMCCurvature`, `CategoryTheory.DG.dgMCCurvature_eq_zero_iff`, `CategoryTheory.DG.Twisted.dgMCCurvature_twist`, `CategoryTheory.DG.dgDifferential_dgMCCurvature_add_commutator`.
- `CategoryTheory.DG.DGDegZeroAut`, `CategoryTheory.DG.DGDegZeroAut.dgDifferential_inv`, `CategoryTheory.DG.DGDegZeroAut.dgDifferential_hom_eq_zero_iff`, `CategoryTheory.DG.dgGaugeTransform`, `CategoryTheory.DG.IsDGGaugeEquivalent`, `CategoryTheory.DG.dgGaugeMulAction` (scoped in `CategoryTheory.DG.Gauge`), `CategoryTheory.DG.dgGaugeSetoid`, `CategoryTheory.DG.dgMCCurvature_dgGaugeTransform`, `CategoryTheory.DG.dgMCCurvature_dgGaugeTransform_eq_zero_iff`, `CategoryTheory.DG.dgMaurerCartanMulAction` (scoped in `CategoryTheory.DG.Gauge`), `CategoryTheory.DG.Twisted.twistByGauge`, `CategoryTheory.DG.Twisted.twistByGauge_def`.
- `CategoryTheory.DG.Twisted.dgHomEquiv_dgDifferential_hom`, `CategoryTheory.DG.Twisted.dgHomEquiv_dgDifferential_inv`, `CategoryTheory.DG.Twisted.tfae_dgGaugeTransform_eq`, `CategoryTheory.DG.Twisted.gaugeClosedIsoOfEq`, `CategoryTheory.DG.Twisted.gaugeClosedIso`, `CategoryTheory.DG.Twisted.gaugeHomotopyIsoOfEq`, `CategoryTheory.DG.Twisted.gaugeHomotopyIso`.
- `CategoryTheory.DG.DGDegZeroAut.endUnitsMulEquiv`, `CategoryTheory.DG.EndAlgebra.lof_dgMCCurvature`, `CategoryTheory.DG.EndAlgebra.lof_dgGaugeTransform`, `CategoryTheory.DG.EndAlgebra.isGaugeEquivalent_lof_iff`, `CategoryTheory.EnrichedFunctor.mapDGDegZeroAut`, `CategoryTheory.EnrichedFunctor.dgMap_dgMCCurvature`, `CategoryTheory.EnrichedFunctor.dgMap_dgGaugeTransform`.
- `CategoryTheory.DG.exists_dgMCCurvature_eq_zero_ne_zero`, `CategoryTheory.DG.exists_dgMCCurvature_ne_zero`, `CategoryTheory.DG.exists_ne_dgMCCurvature_eq_zero_isDGGaugeEquivalent`, `CategoryTheory.DG.exists_dgMCCurvature_eq_zero_not_isDGGaugeEquivalent`.

**Literature-linked results**

- *theorem, exact match* — Maurer–Cartan curvature characterization, categorical Bianchi identity, inverse differential formula, and DG-functoriality of gauge equivalence. (6 declarations; Loday & Vallette 2012; Getzler 2009)

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Bondal & Kapranov 1991](https://doi.org/10.1070/sm1991v070n01abeh001253), *Enhanced triangulated categories*; [Getzler 2009](https://doi.org/10.4007/annals.2009.170.271), *Lie theory for nilpotent L∞-algebras*


### Acyclic Morphism Ideals, Opposite and Restricted Ideals, and Separation Witnesses

`PaperLib.CategoryTheory.DG.MorphismIdeal.Acyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/MorphismIdeal/Acyclic.lean) · 23 public theorems · 5 definitions · 381 lines

This module proves the sharp acyclicity criterion characterizing when the canonical quotient functor `TauCeti.DGMorphismIdeal.quotientFunctor` is quasi-fully faithful or a quasi-equivalence (`isQuasiFullyFaithful_quotientFunctor_iff`, `isQuasiEquivalence_quotientFunctor_iff`, `tfae_isAcyclic_quotientFunctor`), constructs opposite morphism ideals (`op`, `unop`, `opOrderIso`) and full-subcategory pullbacks (`comap_inclusion_*`), and establishes `[Nontrivial R]` separation witnesses for proper nonzero acyclic and non-acyclic differential graded morphism ideals.

**Main declarations**

- `TauCeti.DGMorphismIdeal.isQuasiFullyFaithful_quotientFunctor_iff`, `TauCeti.DGMorphismIdeal.isQuasiEquivalence_quotientFunctor_iff`, `TauCeti.DGMorphismIdeal.tfae_isAcyclic_quotientFunctor`, `TauCeti.DGMorphismIdeal.IsAcyclic.isEquivalence_mapDGHomotopyCategory_quotientFunctor`.
- `TauCeti.DGMorphismIdeal.op`, `TauCeti.DGMorphismIdeal.unop`, `TauCeti.DGMorphismIdeal.opOrderIso`, `TauCeti.DGMorphismIdeal.isAcyclic_op_iff`.
- `TauCeti.DGMorphismIdeal.comap_inclusion_hom`, `TauCeti.DGMorphismIdeal.comap_inclusion_bot`, `TauCeti.DGMorphismIdeal.comap_inclusion_top`, `TauCeti.DGMorphismIdeal.comap_inclusion_sInf`, `TauCeti.DGMorphismIdeal.comap_inclusion_sSup`, `TauCeti.DGMorphismIdeal.IsAcyclic.comap_inclusion`.
- `TauCeti.exists_proper_nontrivial_isAcyclic_dgMorphismIdeal`, `TauCeti.exists_ne_bot_dgMorphismIdeal_not_isAcyclic`.

**Literature-linked results**

- *theorem, close match* — Acyclicity criterion characterizing when the quotient DG functor modulo a two-sided morphism ideal is quasi-fully faithful or a quasi-equivalence. (5 declarations; Keller 2006; Drinfeld 2004)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Drinfeld 2004](https://doi.org/10.1016/j.jalgebra.2003.05.001), *DG quotients of DG categories*


### Differential Graded Two-Sided Morphism Ideals and Their Complete Lattice

`PaperLib.CategoryTheory.DG.MorphismIdeal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/MorphismIdeal/Basic.lean) · 38 public theorems · 7 definitions · 491 lines

This module defines differential graded two-sided morphism ideals (`TauCeti.DGMorphismIdeal`) of a differential graded category `C` over a commutative ring `R`, constructs their subcomplexes `TauCeti.DGMorphismIdeal.homComplex` with canonical monomorphic inclusions `homComplexIncl`, characterizes acyclicity (`TauCeti.DGMorphismIdeal.IsAcyclic`), defines functorial pullbacks `TauCeti.DGMorphismIdeal.comap` and functor kernel ideals `CategoryTheory.EnrichedFunctor.dgKerIdeal`, and equips `DGMorphismIdeal R C` with its pointwise complete lattice structure.

**Main declarations**

- `TauCeti.DGMorphismIdeal`, `TauCeti.DGMorphismIdeal.eq_iff_forall_mem`, `TauCeti.DGMorphismIdeal.castDeg_mem`, `TauCeti.DGMorphismIdeal.d_mem`.
- `TauCeti.DGMorphismIdeal.homComplex`, `TauCeti.DGMorphismIdeal.homComplexXEquiv`, `TauCeti.DGMorphismIdeal.homComplexIncl`, `TauCeti.DGMorphismIdeal.exactAt_homComplex_iff`.
- `TauCeti.DGMorphismIdeal.IsAcyclic`, `TauCeti.DGMorphismIdeal.isAcyclic_def`, `TauCeti.DGMorphismIdeal.isAcyclic_iff`, `TauCeti.DGMorphismIdeal.isAcyclic_iff_castDeg_dgDifferential`, `TauCeti.DGMorphismIdeal.isAcyclic_iff_forall_exists_dgDifferential_eq`, `TauCeti.DGMorphismIdeal.isAcyclic_iff_acyclic_homComplex`.
- `TauCeti.DGMorphismIdeal.comap`, `TauCeti.DGMorphismIdeal.comap_id`, `TauCeti.DGMorphismIdeal.comap_comp`, `CategoryTheory.EnrichedFunctor.dgKerIdeal`, `CategoryTheory.EnrichedFunctor.dgKerIdeal_eq_comap_bot`, `CategoryTheory.EnrichedFunctor.dgKerIdeal_eq_bot_iff`.
- `TauCeti.DGMorphismIdeal.instCompleteLattice`, `TauCeti.DGMorphismIdeal.isAcyclic_bot`.

**Literature-linked results**

- *theorem, close match* — Hom-complex characterization of acyclicity and vanishing criterion for DG-functor kernel ideals. (3 declarations; Keller 2006)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*


### Endomorphism Corner Ideals and the Single-Object Ideal Correspondence

`PaperLib.CategoryTheory.DG.MorphismIdeal.EndIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/MorphismIdeal/EndIdeal.lean) · 8 public theorems · 4 definitions · 323 lines

This module constructs the differential graded endomorphism corner ideal `TauCeti.DGMorphismIdeal.endIdeal` of a differential graded morphism ideal at an object `X` and establishes the order isomorphism `TauCeti.DGSingleObj.dgMorphismIdealOrderIso` between differential graded morphism ideals of a single-object differential graded category `DGSingleObj hA` and differential graded two-sided ideals of the differential graded algebra `A`, showing that acyclicity matches under this correspondence.

**Main declarations**

- `TauCeti.DGMorphismIdeal.endIdeal`, `TauCeti.DGMorphismIdeal.mem_endIdeal_iff`, `TauCeti.DGMorphismIdeal.lof_mem_endIdeal_iff`, `TauCeti.DGMorphismIdeal.isDGIdeal_endIdeal`.
- `TauCeti.DGSingleObj.ofDGIdeal`, `TauCeti.DGSingleObj.mem_ofDGIdeal_hom`, `TauCeti.DGSingleObj.toDGIdeal`, `TauCeti.DGSingleObj.mem_toDGIdeal_iff`, `TauCeti.DGSingleObj.isDGIdeal_toDGIdeal`, `TauCeti.DGSingleObj.dgHomEquiv_mem_toDGIdeal_iff`, `TauCeti.DGSingleObj.dgMorphismIdealOrderIso`, `TauCeti.DGSingleObj.isAcyclic_dgMorphismIdealOrderIso_symm_iff`.

**Literature-linked results**

- *theorem, exact match* — Compatibility of membership and acyclicity under the single-object DG ideal correspondence. (2 declarations; Keller 2006)

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*


### Quotient Differential Graded Categories, Universal Factorization, and First Isomorphism

`PaperLib.CategoryTheory.DG.MorphismIdeal.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/MorphismIdeal/Quotient.lean) · 37 public theorems · 12 definitions · 568 lines

This module constructs the strict quotient differential graded category `TauCeti.DGMorphismIdeal.Quotient` of a differential graded category `C` modulo a differential graded two-sided morphism ideal `I`, the canonical quotient functor `TauCeti.DGMorphismIdeal.quotientFunctor`, the short exact sequence `TauCeti.DGMorphismIdeal.homShortComplex_shortExact` of Hom complexes, the universal quotient factorization `TauCeti.DGMorphismIdeal.quotientLift` and equivalence `quotientLiftEquiv`, and the First Isomorphism criteria for `CategoryTheory.EnrichedFunctor`.

**Main declarations**

- `TauCeti.DGMorphismIdeal.Quotient`, `TauCeti.DGMorphismIdeal.Quotient.equiv`, `TauCeti.DGMorphismIdeal.quotientHomComplex`, `TauCeti.DGMorphismIdeal.quotientComp`, `TauCeti.DGMorphismIdeal.quotientCategoryData`, `TauCeti.DGMorphismIdeal.instDGCategoryQuotient`, `TauCeti.DGMorphismIdeal.Quotient.dgHomEquiv`.
- `TauCeti.DGMorphismIdeal.quotientDGMap`, `TauCeti.DGMorphismIdeal.quotientFunctor`, `TauCeti.DGMorphismIdeal.quotientFunctor_dgMap_surjective`, `TauCeti.DGMorphismIdeal.quotientFunctor_dgMap_eq_zero_iff`, `TauCeti.DGMorphismIdeal.quotientFunctor_dgMap_eq_iff`, `TauCeti.DGMorphismIdeal.dgKerIdeal_quotientFunctor`, `TauCeti.DGMorphismIdeal.essSurj_mapDGHomotopyCategory_quotientFunctor`, `TauCeti.DGMorphismIdeal.homShortComplex`, `TauCeti.DGMorphismIdeal.homShortComplex_shortExact`.
- `TauCeti.DGMorphismIdeal.quotientLift`, `TauCeti.DGMorphismIdeal.quotientFunctor_comp_quotientLift`, `TauCeti.DGMorphismIdeal.quotientLift_unique`, `TauCeti.DGMorphismIdeal.existsUnique_quotientFunctor_comp`, `TauCeti.DGMorphismIdeal.le_dgKerIdeal_iff_exists_quotientFunctor_comp`, `TauCeti.DGMorphismIdeal.quotientLiftEquiv`, `TauCeti.DGMorphismIdeal.dgKerIdeal_quotientLift_hom`.
- `CategoryTheory.EnrichedFunctor.dgMap_quotientLift_dgKerIdeal_injective`, `CategoryTheory.EnrichedFunctor.dgMap_quotientLift_dgKerIdeal_surjective`, `CategoryTheory.EnrichedFunctor.isIso_quotientLift_dgKerIdeal_map_of_surjective`, `CategoryTheory.EnrichedFunctor.isQuasiFullyFaithful_quotientLift_dgKerIdeal_of_surjective`, `CategoryTheory.EnrichedFunctor.isQuasiEquivalence_quotientLift_dgKerIdeal_of_surjective`.

**Literature-linked results**

- *theorem, close match* — Short exactness of Hom complexes, universal property of C/I, and first isomorphism criteria for DG functors. (5 declarations; Keller 2006)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Drinfeld 2004](https://doi.org/10.1016/j.jalgebra.2003.05.001), *DG quotients of DG categories*


### Preservation of Quasi-Equivalences by Shift, Additive, and Pretriangulated Envelopes

`PaperLib.CategoryTheory.DG.PretriangulatedInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/PretriangulatedInvariance.lean) · 17 public theorems · 6 definitions · 994 lines

For a differential graded functor `F : C ⟶ D` over a commutative ring `R`, we prove that quasi-full-faithfulness and quasi-equivalences are preserved by:

1. the shift closure `DGShiftClosure` (`isQuasiFullyFaithful_mapDGShiftClosure_iff`, `IsQuasiEquivalence.mapDGShiftClosure`),
2. the formal finite-matrix additive closure `DGAdditiveClosure` (`isQuasiFullyFaithful_mapDGAdditiveClosure_iff`, `IsQuasiEquivalence.mapDGAdditiveClosure`),
3. the Bondal--Kapranov pretriangulated envelope of one-sided twisted complexes, both at the triangulated homotopy-category level (`mapDGPretriangulated`, `isQuasiFullyFaithful_iff_full_and_faithful_mapDGPretriangulated`, `IsQuasiEquivalence.isEquivalence_mapDGPretriangulated`) and at the chain-level full DG subcategory level (`mapDGOneSided`, `isQuasiFullyFaithful_mapDGOneSided_iff`, `IsQuasiEquivalence.mapDGOneSided`).

**Main declarations**

- `TauCeti.DGShiftClosure.isQuasiFullyFaithful_ι`, `TauCeti.DGShiftClosure.isQuasiEquivalence_shiftFunctor`, `CategoryTheory.EnrichedFunctor.isQuasiFullyFaithful_mapDGShiftClosure_iff`, and `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.mapDGShiftClosure`.
- `TauCeti.DGAdditiveClosure.isQuasiFullyFaithful_embedding`, `CategoryTheory.EnrichedFunctor.isQuasiFullyFaithful_mapDGAdditiveClosure_iff`, and `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.mapDGAdditiveClosure`.
- `CategoryTheory.EnrichedFunctor.mapDGPretriangulated`, `CategoryTheory.EnrichedFunctor.instAdditiveMapDGPretriangulated`, `CategoryTheory.EnrichedFunctor.instCommShiftMapDGPretriangulated`, `CategoryTheory.EnrichedFunctor.instIsTriangulatedMapDGPretriangulated`, `CategoryTheory.EnrichedFunctor.mapDGOneSided`, `CategoryTheory.EnrichedFunctor.isQuasiFullyFaithful_iff_full_and_faithful_mapDGPretriangulated`, `CategoryTheory.EnrichedFunctor.isQuasiFullyFaithful_mapDGOneSided_iff`, `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.isEquivalence_mapDGPretriangulated`, and `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.mapDGOneSided`.

**Literature-linked results**

- *theorem, exact match* — Invariance of quasi-full-faithfulness and quasi-equivalences under shift, additive, and Bondal–Kapranov pretriangulated envelopes. (8 declarations; Bondal & Kapranov 1991; Toën 2007)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Bondal & Kapranov 1991](https://doi.org/10.1070/sm1991v070n01abeh001253), *Enhanced triangulated categories*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Toën 2007](https://doi.org/10.1007/s00222-006-0025-y), *The homotopy theory of dg-categories and derived Morita theory*


### Natural Homotopies and Two-Out-of-Three Laws for DG Categories

`PaperLib.CategoryTheory.DG.QuasiEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/DG/QuasiEquivalence.lean) · 70 public theorems · 23 definitions · 930 lines

For differential graded categories `C` and `D` over a commutative ring `R` (`TauCeti.DGCategory R C`), closed degree-zero DG natural transformations `DGNatTrans F G` admit chain-level natural homotopies (`TauCeti.DGNatTrans.NatHomotopy`) forming an `R`-linear equivalence relation compatible with vertical whiskering and descending to equality on `H⁰`. Pointwise homotopy equivalences (`TauCeti.DGNatTrans.IsNaturalQuasiIso`) induce natural isomorphisms on `H⁰`, quasi-isomorphisms on Hom cochain complexes, and equivalence of `IsQuasiFullyFaithful` and `IsQuasiEquivalence` between `F` and `G`. We then prove cancellation, two-out-of-three, and opposite laws for `IsQuasiFullyFaithful` and `IsQuasiEquivalence`.

**Main declarations**

- `TauCeti.exists_homotopy_inv_of_isIso_homOf`, `TauCeti.dgPrecompCochainMap`, `TauCeti.dgPostcompCochainMap`, `TauCeti.quasiIso_dgPrecompCochainMap_of_isIso_homOf`, and `TauCeti.quasiIso_dgPostcompCochainMap_of_isIso_homOf`.
- `TauCeti.DGNatTrans.NatHomotopy`, `TauCeti.DGNatTrans.IsHomotopic`, and `TauCeti.DGNatTrans.IsNaturalQuasiIso` (`IsHomotopic.mapDGHomotopyCategory_eq`, `IsNaturalQuasiIso.mapDGHomotopyCategoryIso`, `IsNaturalQuasiIso.isQuasiFullyFaithful_iff`, `IsNaturalQuasiIso.isQuasiEquivalence_iff`), with `[Nontrivial R]` witnesses `exists_isHomotopic`, `exists_not_isHomotopic`, `exists_isNaturalQuasiIso`, and `exists_not_isNaturalQuasiIso`.
- `CategoryTheory.EnrichedFunctor.IsQuasiFullyFaithful.of_comp_right`, `CategoryTheory.EnrichedFunctor.isQuasiFullyFaithful_comp_iff_of_right`, `CategoryTheory.EnrichedFunctor.IsQuasiFullyFaithful.of_comp_left`, `CategoryTheory.EnrichedFunctor.isQuasiFullyFaithful_comp_iff_of_left`, `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.comp`, `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.of_comp_right`, `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.of_comp_left`, and `CategoryTheory.EnrichedFunctor.isQuasiEquivalence_op_iff`.

**Literature-linked results**

- *theorem, exact match* — Homotopy invariance, cancellation, two-out-of-three, and opposite-category laws for quasi-equivalences of DG categories. (7 declarations; Tabuada 2005; Toën 2007; Keller 2006)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Tabuada 2005](https://doi.org/10.1016/j.crma.2004.11.007), *Une structure de catégorie de modèles de Quillen sur la catégorie des dg-catégories*; [Toën 2007](https://doi.org/10.1007/s00222-006-0025-y), *The homotopy theory of dg-categories and derived Morita theory*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*


