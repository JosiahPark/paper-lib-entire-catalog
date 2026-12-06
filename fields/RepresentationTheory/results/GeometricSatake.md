# Geometric Satake

Area `PaperLib.RepresentationTheory.GeometricSatake` of DeepMind's PaperLib: 12 modules, 508 public theorems, 68 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BadPrime` | 102 | Coxeter Numbers, Torsion Primes, and Parity--Tilting Prime Bounds |
| `BaseChange` | 22 | Scalar Extension, Pushouts, and Continuous-Function Convolution Algebras |
| `ModPGeometricSatake/Reconstruction/Commutativity` | 11 | Commutativity of Bialgebras from Symmetric Braiding on Comodules |
| `ModPGeometricSatake/Reconstruction/Corepresentation` | 15 | Corepresented `R`-Linear Fiber Functors, Transition Algebras, and Yoneda Isomorphism |
| `ParityComplex/Basic` | 32 | Cohomological Parity Concentration in `ℤ`-Shifted Categories |
| `ParityComplex/Cochain` | 43 | Cochain Parity Concentration over Abelian Categories and Division Rings |
| `ParityComplex/Stratified` | 70 | Juteau--Mautner--Williamson Stratified Parity Complexes |
| `Pariversity` | 73 | Dimension Pariversities, Weyl-Vector Coroot Evenness, and Graded Shifts |
| `PerverseTilting/Truncation` | 26 | Perverse Truncation $\mathrm{Ext}^1$ Injectivity and Even-Tail Isomorphisms |
| `Tilting/Basic` | 51 | Shift-Orthogonality, Acyclicity, and Ringel Tilting Criteria |
| `Tilting/Filtration` | 41 | Pretriangulated Filtered Hulls and Contravariant Verdier–Ringel Duality |
| `Tilting/Witness` | 22 | Separation of Standard and Costandard Acyclicity on Cochain Complexes |

### Coxeter Numbers, Torsion Primes, and Parity--Tilting Prime Bounds

`PaperLib.RepresentationTheory.GeometricSatake.BadPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/BadPrime.lean) · 102 public theorems · 7 definitions · 844 lines

This module develops Coxeter numbers, Springer--Steinberg torsion (bad) primes, good characteristics, numerical good-prime bounds, and Juteau--Mautner--Williamson parity--tilting prime bounds directly on `TauCeti.DynkinType`, together with their finite-lattice group bounds on `Finset TauCeti.DynkinType`.

**Main declarations**

- `TauCeti.DynkinType.coxeterNumber`: the Coxeter number `h(Φ)` of a Dynkin type.
- `TauCeti.DynkinType.IsBadPrime`: torsion (bad) primes of a Dynkin type (`∅` for `Aₙ`, `{2}` for `Bₙ, Cₙ, Dₙ`, `{2, 3}` for `E₆, E₇, F₄, G₂`, and `{2, 3, 5}` for `E₈`).
- `TauCeti.DynkinType.IsGoodCharacteristic`: primes that are not bad primes of a Dynkin type.
- `TauCeti.DynkinType.IsGoodPrimeBound`: numerical bound `True` (`Aₙ`), `2 < ℓ` (`Bₙ, Cₙ, Dₙ`), `3 < ℓ` (`E₆, E₇, F₄, G₂`), and `5 < ℓ` (`E₈`).
- `TauCeti.DynkinType.badPrimeBound`: the Juteau--Mautner--Williamson parity--tilting prime bound `b(Φ)` (`1` for `Aₙ`, `2` for `Bₙ, Dₙ`, `n` for `Cₙ`, `3` for `E₆, F₄, G₂`, `19` for `E₇`, and `31` for `E₈`).
- `TauCeti.DynkinType.groupBadPrimeBound`: finite-supremum group bound `factors.sup badPrimeBound`.
- `TauCeti.DynkinType.IsAboveBadPrimeBound`: strict group bound `groupBadPrimeBound factors < ℓ`.
- `TauCeti.DynkinType.numRoots_eq_rank_mul_coxeterNumber`: `t.numRoots = t.rank * t.coxeterNumber`.
- `TauCeti.DynkinType.isGoodCharacteristic_iff_isGoodPrimeBound`: for prime `p`, `t.IsGoodCharacteristic p ↔ t.IsGoodPrimeBound p`.
- `TauCeti.DynkinType.isAboveBadPrimeBound_iff_forall_lt`: unconditional factorwise criterion for `IsAboveBadPrimeBound factors ℓ`.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Springer & Steinberg 1970](https://doi.org/10.1007/bfb0081546), *Conjugacy classes*; [Juteau, Mautner & Williamson 2014](https://doi.org/10.1090/s0894-0347-2014-00804-3), *Parity sheaves*


### Scalar Extension, Pushouts, and Continuous-Function Convolution Algebras

`PaperLib.RepresentationTheory.GeometricSatake.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/BaseChange.lean) · 22 public theorems · 6 definitions · 399 lines

This module develops scalar extension, commutative algebra pushouts, finite projective module splittings, singleton evaluations, and continuous-function base-change equivalences for additive monoid algebras `AddMonoidAlgebra R₀ W`.

**Main definitions**

- `PaperLib.RepresentationTheory.GeometricSatake.satakeRightTensorAlgEquiv`: the right tensor base-change `R₀`-algebra equivalence `AddMonoidAlgebra R₀ W ⊗[R₀] S₀ ≃ₐ[R₀] AddMonoidAlgebra S₀ W`.
- `PaperLib.RepresentationTheory.GeometricSatake.satakeOverBaseAlgEquiv`: base change of an `R₀`-algebra equivalence `Ψ₀ : AddMonoidAlgebra R₀ W ≃ₐ[R₀] A₀` to `AddMonoidAlgebra S₀ W ≃ₐ[S₀] S₀ ⊗[R₀] A₀`.
- `PaperLib.RepresentationTheory.GeometricSatake.satakeIsPushoutAlgEquiv`: pushout specialization `AddMonoidAlgebra S₀ W ≃ₐ[S₀] A_S` across `Algebra.IsPushout R₀ S₀ A₀ A_S`.
- `PaperLib.RepresentationTheory.GeometricSatake.continuousMapUniqueAlgEquiv`: singleton evaluation `R`-algebra equivalence `C(P, A) ≃ₐ[R] A` over `[Unique P]`.
- `PaperLib.RepresentationTheory.GeometricSatake.satakeGeometricPointAlgEquiv`: geometric-point equivalence `AddMonoidAlgebra C(P, Λ) W ≃ₐ[Λ] A_k` over a singleton space `P`.
- `PaperLib.RepresentationTheory.GeometricSatake.repContinuousMapAlgEquiv`: continuous-function base-change equivalence `AddMonoidAlgebra C(Y, Λ) W ≃ₐ[Λ] A_Λ ⊗[Λ] C(Y, Λ)`.

**Main results**

- `PaperLib.RepresentationTheory.GeometricSatake.satakeRightTensorAlgEquiv_tmul`, `PaperLib.RepresentationTheory.GeometricSatake.satakeRightTensorAlgEquiv_single_tmul`, `PaperLib.RepresentationTheory.GeometricSatake.satakeRightTensorAlgEquiv_symm_single`: evaluation formulas for right tensor scalar extension.
- `PaperLib.RepresentationTheory.GeometricSatake.satakeOverBaseAlgEquiv_single`, `PaperLib.RepresentationTheory.GeometricSatake.satakeOverBaseAlgEquiv_symm_tmul`, `PaperLib.RepresentationTheory.GeometricSatake.satakeOverBaseAlgEquiv_symm_tmul_single`, `PaperLib.RepresentationTheory.GeometricSatake.satakeOverBaseAlgEquiv_trans`: evaluation and postcomposition functoriality for base-changed equivalences.
- `PaperLib.RepresentationTheory.GeometricSatake.satakeIsPushoutAlgEquiv_single`, `PaperLib.RepresentationTheory.GeometricSatake.satakeIsPushoutAlgEquiv_symm_algebraMap_right`, `PaperLib.RepresentationTheory.GeometricSatake.satakeIsPushoutAlgEquiv_symm_algebraMap_left`: evaluation formulas across `Algebra.IsPushout R₀ S₀ A₀ A_S`.
- `PaperLib.RepresentationTheory.GeometricSatake.finite_and_projective_iff_exists_fin_split`: retract characterization of finitely generated projective modules over a semiring.
- `PaperLib.RepresentationTheory.GeometricSatake.continuousMapUniqueAlgEquiv_apply`, `PaperLib.RepresentationTheory.GeometricSatake.continuousMapUniqueAlgEquiv_symm_apply`, `PaperLib.RepresentationTheory.GeometricSatake.continuousMapUniqueAlgEquiv_toAlgHom`, `PaperLib.RepresentationTheory.GeometricSatake.satakeGeometricPointAlgEquiv_single`, `PaperLib.RepresentationTheory.GeometricSatake.satakeGeometricPointAlgEquiv_symm_apply`, `PaperLib.RepresentationTheory.GeometricSatake.satakeGeometricPointAlgEquiv_symm_single`: singleton evaluation and geometric-point specialization identities.
- `PaperLib.RepresentationTheory.GeometricSatake.repContinuousMapAlgEquiv_single`, `PaperLib.RepresentationTheory.GeometricSatake.repContinuousMapAlgEquiv_symm_tmul`, `PaperLib.RepresentationTheory.GeometricSatake.evalAlgHom_comp_repContinuousMapAlgEquiv`, `PaperLib.RepresentationTheory.GeometricSatake.compRightAlgHom_comp_repContinuousMapAlgEquiv`, `PaperLib.RepresentationTheory.GeometricSatake.repContinuousMapAlgEquiv_trans_unique`: continuous-function base change, stalk evaluation compatibility, continuous pullback naturality, and singleton recovery.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*; Engelking 1989, *General topology*


### Commutativity of Bialgebras from Symmetric Braiding on Comodules

`PaperLib.RepresentationTheory.GeometricSatake.ModPGeometricSatake.Reconstruction.Commutativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/ModPGeometricSatake/Reconstruction/Commutativity.lean) · 11 public theorems · 3 definitions · 394 lines

Bialgebraic commutativity criteria deduced from symmetric braiding on right comodules, proved under standard Lean axioms:

- Shows that commutativity of a `k`-bialgebra `H` implies that the tensor flip `TensorProduct.comm k M N` intertwines the diagonal right `H`-coactions on `M ⊗[k] N` and `N ⊗[k] M`, and conversely that such intertwining forces all matrix coefficients of `M` and `N` to commute in `H`.
- Deduces global commutativity of `H` (`CommSemiring H`) from any spanning family of comodules and characterizes commutativity of `H` in terms of all right comodules `ComoduleCat k H`.
- Over any commutative semiring `k` for a `k`-projective bialgebra `H` (in particular over any field `k`), proves that every element of a `k`-projective coalgebra is a matrix coefficient of a finitely generated comodule `FGComoduleCat k H`, and characterizes commutativity of `H` (`CommSemiring H` / `CommRing H`) in terms of `FGComoduleCat k H`.

**Main definitions**

- `PaperLib.Comodule.commSemiringOfCommMapCoact`: upgrades a `k`-bialgebra `H` whose right comodules have comodule-morphism tensor flips to a `CommSemiring H` with identical underlying `Semiring H`.
- `PaperLib.Comodule.commSemiringOfFGComoduleCatCommMapCoact`, `PaperLib.Comodule.commRingOfFGComoduleCatCommMapCoact`: upgrades a `k`-projective bialgebra `H` whose finitely generated right comodules have comodule-morphism tensor flips to a `CommSemiring H` / `CommRing H` with identical underlying `Semiring H` / `Ring H`.

**Main results**

- `PaperLib.Comodule.comm_map_coact_of_mul_comm`: if `H` has commutative multiplication, then `TensorProduct.comm k M N` intertwines the diagonal right `H`-coactions.
- `PaperLib.Comodule.matrixCoefficient_mul_comm_of_comm_map_coact`: braiding-induced commutativity of matrix coefficients.
- `PaperLib.Comodule.mul_comm_of_span_matrixCoefficientSubmodule_eq_top`: global commutativity from any spanning family of comodules.
- `PaperLib.Comodule.mul_comm_of_comm_map_coact`, `PaperLib.Comodule.mul_comm_iff_comm_map_coact`: characterization of global commutativity via all right comodules `ComoduleCat k H`.
- `PaperLib.Comodule.exists_fgComoduleCat_matrixCoefficient_eq`: every element of a projective coalgebra is a matrix coefficient of a finitely generated right comodule.
- `PaperLib.Comodule.mul_comm_of_fgComoduleCat_comm_map_coact`, `PaperLib.Comodule.mul_comm_iff_fgComoduleCat_comm_map_coact`: characterization of global commutativity of a projective bialgebra via `FGComoduleCat k H`.

**Sources**: [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Corepresented `R`-Linear Fiber Functors, Transition Algebras, and Yoneda Isomorphism

`PaperLib.RepresentationTheory.GeometricSatake.ModPGeometricSatake.Reconstruction.Corepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/ModPGeometricSatake/Reconstruction/Corepresentation.lean) · 15 public theorems · 5 definitions · 403 lines

Category-theoretic corepresentation and endomorphism-algebra infrastructure for Tannakian reconstruction over arbitrary commutative rings `R`, proved under standard Lean axioms:

- Lifts `CategoryTheory.preadditiveCoyonedaObj P : A ⥤ ModuleCat (End P)ᵐᵒᵖ` to an `R`-linear functor over any `R`-linear category `A` (via `PaperLib.CategoryTheory.instLinearPreadditiveCoyonedaObjOfCommRing`, scoped in `PaperLib.CategoryTheory`) and constructs the natural isomorphism `PaperLib.CategoryTheory.preadditiveCoyonedaRestrictScalarsIso` recovering `(linearCoyoneda R A).obj (op P)` after scalar restriction along `algebraMap R (End P)ᵐᵒᵖ`.
- Constructs unique corepresenting transition morphisms `PaperLib.CategoryTheory.corepresentingTransition` between corepresenting objects on nested full subcategories `A₀ ≤ A₁`, proves they intertwine induced endomorphisms from `End (A₁.ι ⋙ ω)`, and defines the endomorphism transition `R`-algebra homomorphism `PaperLib.CategoryTheory.endTransitionAlgHom : (End Q)ᵐᵒᵖ →ₐ[R] (End P)ᵐᵒᵖ` whenever every endomorphism of `Q` descends uniquely along `π : Q ⟶ P`.
- Proves the Yoneda endomorphism `R`-algebra isomorphism `PaperLib.CategoryTheory.yonedaEndAlgEquiv : End ω ≃ₐ[R] (End P)ᵐᵒᵖ` for any functor `ω : A ⥤ ModuleCat R` corepresented by `P`.

**Main definitions**

- `PaperLib.CategoryTheory.instLinearPreadditiveCoyonedaObjOfCommRing`: `R`-linear structure on `preadditiveCoyonedaObj P` (scoped in `PaperLib.CategoryTheory`).
- `PaperLib.CategoryTheory.preadditiveCoyonedaRestrictScalarsIso`: natural isomorphism between `preadditiveCoyonedaObj P ⋙ ModuleCat.restrictScalars (algebraMap R (End P)ᵐᵒᵖ)` and `(linearCoyoneda R A).obj (op P)`.
- `PaperLib.CategoryTheory.corepresentingTransition`: canonical transition morphism between nested corepresenting objects.
- `PaperLib.CategoryTheory.endTransitionAlgHom`: endomorphism transition `R`-algebra homomorphism along a morphism admitting unique endomorphism descent.
- `PaperLib.CategoryTheory.yonedaCoyonedaEndAlgEquiv`, `PaperLib.CategoryTheory.yonedaEndAlgEquiv`: Yoneda endomorphism `R`-algebra isomorphisms.

**Main results**

- `PaperLib.CategoryTheory.corepresentingTransition_comp`, `PaperLib.CategoryTheory.existsUnique_corepresentingTransition`, `PaperLib.CategoryTheory.corepresentingTransition_intertwines_natEnd`: precomposition formula, uniqueness, and intertwining with natural endomorphisms for corepresenting transition morphisms.
- `PaperLib.CategoryTheory.existsUnique_end_descent_of_epi`, `PaperLib.CategoryTheory.comp_endTransitionAlgHom_unop_asHom`, `PaperLib.CategoryTheory.endTransitionAlgHom_eq_iff`: unique endomorphism descent along epimorphisms and characterizing equation of `endTransitionAlgHom`.
- `PaperLib.CategoryTheory.yonedaCoyonedaEndAlgEquiv_apply`, `PaperLib.CategoryTheory.yonedaCoyonedaEndAlgEquiv_symm_apply_app_apply`, `PaperLib.CategoryTheory.yonedaEndAlgEquiv_apply`, `PaperLib.CategoryTheory.yonedaEndAlgEquiv_symm_apply_app`, `PaperLib.CategoryTheory.yonedaEndAlgEquiv_symm_apply_app_apply`, `PaperLib.CategoryTheory.yonedaEndAlgEquiv_refl_apply`: evaluation and inverse formulas for the Yoneda endomorphism `R`-algebra isomorphism.

**Sources**: [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Riehl 2017, *Category theory in context*


### Cohomological Parity Concentration in `ℤ`-Shifted Categories

`PaperLib.RepresentationTheory.GeometricSatake.ParityComplex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/ParityComplex/Basic.lean) · 32 public theorems · 3 definitions · 270 lines

This module develops cohomological parity concentration in arbitrary `ℤ`-shifted categories equipped with a degree-`0` cohomology functor `H0 : D ⥤ A`: parity-`p`, even, and odd concentration, shift laws, isomorphism/retract/zero/binary-biproduct closure, and vanishing of induced cohomology maps between opposite parities.

**Main declarations**

- `CategoryTheory.IsCohomologyParity`, `CategoryTheory.IsCohomologyEven`, `CategoryTheory.IsCohomologyOdd`: parity-`p`, even, and odd cohomological concentration of an object in a `ℤ`-shifted category relative to a degree-`0` functor `H0 : D ⥤ A`.
- `CategoryTheory.isCohomologyParity_shift_iff`, `CategoryTheory.isCohomologyParity_biprod_iff`, `CategoryTheory.IsCohomologyParity.map_shift_eq_zero`: shift laws, zero/isomorphism/retract and binary biproduct closure, and vanishing of induced cohomology maps between opposite parities.

**Sources**: [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Juteau, Mautner & Williamson 2014](https://doi.org/10.1090/s0894-0347-2014-00804-3), *Parity sheaves*


### Cochain Parity Concentration over Abelian Categories and Division Rings

`PaperLib.RepresentationTheory.GeometricSatake.ParityComplex.Cochain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/ParityComplex/Cochain.lean) · 43 public theorems · 5 definitions · 440 lines

This module specializes cohomological parity concentration to cochain complexes over abelian categories (`CochainComplex.IsParityConcentrated`, `CochainComplex.IsEvenConcentrated`, `CochainComplex.IsOddConcentrated`), establishes its equivalence with `CategoryTheory.IsCohomologyParity` for the degree-`0` homology functor, proves the `Module.finrank` criterion over division rings, and constructs the explicit two-term non-vacuity witness `CochainComplex.twoTermProjComplex`.

**Main declarations**

- `CochainComplex.IsParityConcentrated`, `CochainComplex.IsEvenConcentrated`, `CochainComplex.IsOddConcentrated`, `CochainComplex.isCohomologyParity_homologyFunctor_iff`: cochain-level parity concentration via exactness outside parity `p` and equivalence with `CategoryTheory.IsCohomologyParity` for degree-`0` homology.
- `CochainComplex.isParityConcentrated_shift_iff`, `CochainComplex.isParityConcentrated_biprod_iff`, `CochainComplex.IsParityConcentrated.homologyFunctor_map_eq_zero`: shift laws, zero/isomorphism/retract/biproduct closure, and homology vanishing between opposite parities.
- `CochainComplex.isParityConcentrated_moduleCat_iff_finrank`, `CochainComplex.twoTermProjComplex`, `CochainComplex.twoTermProjComplexHomologyZeroEquiv`: `Module.finrank` criterion for cochain complexes with finite-dimensional cohomology over a division ring, together with the concrete two-term witness $0 \to K \times K \xrightarrow{\mathrm{fst}} K \to 0$ in degrees `0` and `1`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Juteau, Mautner & Williamson 2014](https://doi.org/10.1090/s0894-0347-2014-00804-3), *Parity sheaves*


### Juteau--Mautner--Williamson Stratified Parity Complexes

`PaperLib.RepresentationTheory.GeometricSatake.ParityComplex.Stratified` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/ParityComplex/Stratified.lean) · 70 public theorems · 8 definitions · 790 lines

This module formalizes Juteau--Mautner--Williamson stratified parity complexes relative to a stratification index set `W`, restriction functors `starRes shriekRes : W → C ⥤ D`, a degree-`0` cohomology functor `H0 : D ⥤ A`, and a pariversity function `dagger : W → ZMod 2`. It establishes isomorphism and retract stability, arbitrary-shift invariance, zero and finite biproduct closure, Verdier duality stability, and concrete non-vacuity and separation witnesses over division rings.

**Main declarations**

- `CategoryTheory.IsStarParity`, `CategoryTheory.IsShriekParity`, `CategoryTheory.IsStarOdd`, `CategoryTheory.IsShriekOdd`, `CategoryTheory.IsEvenComplex`, `CategoryTheory.IsOddComplex`, `CategoryTheory.IsParityComplex`: Juteau--Mautner--Williamson stratified parity predicates relative to strata `W`, restrictions `starRes shriekRes : W → C ⥤ D`, and pariversity `dagger : W → ZMod 2`.
- `CategoryTheory.isParityComplex_shift_iff`, `CategoryTheory.IsParityComplex.biprod`, `CategoryTheory.IsParityComplex.biproduct`, `CategoryTheory.isEvenComplex_verdierDual_iff`, `CategoryTheory.IsParityComplex.verdierDual`: arbitrary-shift invariance, biproduct and finite biproduct closure, and Verdier duality stability of stratified parity complexes.
- `CategoryTheory.exists_stratified_parity_witnesses`: concrete non-vacuity and separation witnesses over any division ring `K` on `W = ZMod 2`.

**Sources**: [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Juteau, Mautner & Williamson 2014](https://doi.org/10.1090/s0894-0347-2014-00804-3), *Parity sheaves*


### Dimension Pariversities, Weyl-Vector Coroot Evenness, and Graded Shifts

`PaperLib.RepresentationTheory.GeometricSatake.Pariversity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/Pariversity.lean) · 73 public theorems · 13 definitions · 751 lines

For a reductive group `G` with maximal torus `T` and coweight lattice `X_*(T)`, the Schubert cell `Gr_G^μ` has complex dimension `⟨2ρ_G, μ⟩`, where `2ρ_G` is the sum of the positive roots. Reducing this integer modulo `2` yields the canonical dimension pariversity character on `X_*(T)` and explains why parity complexes on the affine Grassmannian have constant parity along each connected component in `π₀(Gr_G) ≅ X_*(T) / Q^∨`.

**Main declarations**

- `GeometricSatake.dimensionPariversity`: the parity character `W →+ ZMod 2` reducing `twoRho` modulo `2`.
- `GeometricSatake.relativePariversity`: the relative pariversity `W_H →+ ZMod 2` attached to `twoRhoG.comp ι - twoRhoH`, satisfying `GeometricSatake.relativePariversity_comp`.
- `GeometricSatake.quotientDimensionPariversity`: unique descent of `dimensionPariversity` to `W ⧸ L →+ ZMod 2` when `twoRho` is even on `L`, with uniqueness `GeometricSatake.quotientDimensionPariversity_unique`.
- `RootPairing.Base.twoWeylVectorCoweightHom`, `RootPairing.Base.rootPariversity`: the coweight functional `x ↦ ⟨2ρ_b, x⟩` and its modulo-`2` dimension pariversity.
- `RootPairing.Base.even_twoWeylVectorCoweightHom_of_mem_corootSpan`, `RootPairing.Base.componentRootPariversity`: coroot-lattice evenness on `P.corootSpan ℤ` and canonical descent `N ⧸ (P.corootSpan ℤ).toAddSubgroup →+ ZMod 2`.
- `RootPairing.Base.pglTwoRootPairing`, `RootPairing.Base.pglTwoBase`: the explicit rank-`1` `PGL₂` integral root pairing and simple-root base witnessing `rootPariversity 1 = 1 ≠ 0` while vanishing on coroots.
- `GradedSubmodule.shift`, `GradedSubmodule.dualGrading`, `GradedSubmodule.coweightShift`: degree shifts, dual gradings, and `twoRho`-coweight shifts of graded families, with `GradedSubmodule.instGradedSMulShift`, `GradedSubmodule.completeLatticeIndependent_shift_iff`, and `GradedSubmodule.intCast_sub_twoRho_eq_add_dimensionPariversity`.

**Sources**: [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Mirković & Vilonen 2007](https://doi.org/10.4007/annals.2007.166.95), *Geometric Langlands duality and representations of algebraic groups over commutative rings*; [Juteau, Mautner & Williamson 2014](https://doi.org/10.1090/s0894-0347-2014-00804-3), *Parity sheaves*


### Perverse Truncation $\mathrm{Ext}^1$ Injectivity and Even-Tail Isomorphisms

`PaperLib.RepresentationTheory.GeometricSatake.PerverseTilting.Truncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/PerverseTilting/Truncation.lean) · 26 public theorems · 4 definitions · 339 lines

This module develops degree-`1` shifted-Hom injectivity and even-tail isomorphism theorems along distinguished truncation triangles for an arbitrary `t`-structure on a pretriangulated category:

1. **Bundled shifted-Hom transition maps**: `CategoryTheory.costandardTruncShiftOnePostcomp F ι` (postcomposition with `ι⟦1⟧'`) and `CategoryTheory.standardTruncShiftOnePrecomp p F` (precomposition with `p`).
2. **Degree-`1` injectivity and even-tail additive equivalences**: Given a distinguished costandard-type triangle `N ⟶[ι] P ⟶[π] A ⟶[δ] N⟦1⟧` and `F` in `t.le 0`, postcomposition with `ι⟦1⟧'` is injective whenever `t.IsGE A 1`, and upgrades to an explicit additive isomorphism `CategoryTheory.costandardTruncShiftOneHomAddEquiv` whenever `t.IsGE A 2`. Dual results hold for precomposition along a distinguished standard-type triangle `B ⟶[j] Q ⟶[p] M ⟶[η] B⟦1⟧` when `t.IsGE F 0` and `t.IsLE B (-1)` or `t.IsLE B (-2)`, including specializations to `t.heart` and to the canonical truncation triangles `(t.triangleLTGE 1).obj P` and `(t.triangleLTGE 0).obj Q`.

**Main declarations**

- `CategoryTheory.costandardTruncShiftOnePostcomp`, `CategoryTheory.costandardTruncShiftOneHomAddEquiv`, `CategoryTheory.standardTruncShiftOnePrecomp`, `CategoryTheory.standardTruncShiftOneHomAddEquiv`.
- `CategoryTheory.injective_comp_shift_one_of_distTriang`, `CategoryTheory.eq_zero_of_costandard_trunc_shift_one`, `CategoryTheory.forall_eq_zero_costandard_trunc_shift_one_iff`, `CategoryTheory.injective_precomp_of_distTriang`, `CategoryTheory.eq_zero_of_standard_trunc_shift_one`, `CategoryTheory.forall_eq_zero_standard_trunc_shift_one_iff`.

**Sources**: [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Beilinson, Bernstein & Deligne 2018](https://doi.org/10.24033/ast.1042), *Faisceaux Pervers*; [Juteau, Mautner & Williamson 2014](https://doi.org/10.1090/s0894-0347-2014-00804-3), *Parity sheaves*


### Shift-Orthogonality, Acyclicity, and Ringel Tilting Criteria

`PaperLib.RepresentationTheory.GeometricSatake.Tilting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/Tilting/Basic.lean) · 51 public theorems · 8 definitions · 573 lines

Core definitions and closure properties for positive shift-orthogonality, standard and costandard acyclicity, Ringel tilting objects, and their degree-`1` criteria in `ℤ`-shifted categories with zero morphisms:

1. **Shift-orthogonality, acyclicity, and degree-`1` Ringel criteria**: `CategoryTheory.IsPosShiftOrthogonal`, `CategoryTheory.IsProperlyStratified`, `CategoryTheory.costandardAcyclic`, `CategoryTheory.standardAcyclic`, `CategoryTheory.ringelTilting`, `CategoryTheory.degOneStandardCriterion`, `CategoryTheory.degOneCostandardCriterion`, `CategoryTheory.degOneRingelTilting`, and the canonical order inclusions from all positive shift degrees to shift degree `1`.
2. **Closure under zero objects, isomorphisms, retracts, and biproducts**: zero-object membership, `Retract` stability, `ObjectProperty.IsStableUnderRetracts` and `ObjectProperty.IsClosedUnderIsomorphisms` instances, and binary and finite biproduct `iff` characterizations across all six object properties.

**Main declarations**

- `CategoryTheory.IsPosShiftOrthogonal`, `CategoryTheory.IsProperlyStratified`, `CategoryTheory.costandardAcyclic`, `CategoryTheory.standardAcyclic`, `CategoryTheory.ringelTilting`, `CategoryTheory.degOneStandardCriterion`, `CategoryTheory.degOneCostandardCriterion`, `CategoryTheory.degOneRingelTilting`, `CategoryTheory.costandardAcyclic_le_degOneStandardCriterion`, `CategoryTheory.standardAcyclic_le_degOneCostandardCriterion`, `CategoryTheory.ringelTilting_le_degOneRingelTilting`.
- `CategoryTheory.costandardAcyclic_biprod_iff`, `CategoryTheory.standardAcyclic_biprod_iff`, `CategoryTheory.ringelTilting_biprod_iff`, `CategoryTheory.degOneStandardCriterion_biprod_iff`, `CategoryTheory.degOneCostandardCriterion_biprod_iff`, `CategoryTheory.degOneRingelTilting_biprod_iff`, and `*_biproduct_iff`.

**Sources**: [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Ringel 1991](https://doi.org/10.1007/bf02571521), *The category of modules with good filtrations over a quasi-hereditary algebra has almost split sequences*


### Pretriangulated Filtered Hulls and Contravariant Verdier–Ringel Duality

`PaperLib.RepresentationTheory.GeometricSatake.Tilting.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/Tilting/Filtration.lean) · 41 public theorems · 5 definitions · 562 lines

Triangulated extension closure, inductive filtered hulls, and contravariant Verdier–Ringel duality for standard-acyclic, costandard-acyclic, and Ringel tilting objects, formalized under standard Lean axioms:

1. **Pretriangulated extension closure and triangulated filtered hulls**: middle-term extension closure (`ObjectProperty.IsTriangulatedClosed₂`) for all six acyclic and Ringel tilting object properties, the inductive triangulated filtered hull `PaperLib.CategoryTheory.filteredHull` together with `PaperLib.CategoryTheory.hasDeltaFiltration`, `PaperLib.CategoryTheory.hasNablaFiltration`, and `PaperLib.CategoryTheory.isFiltrationTilting`, binary biproduct stability, Galois-closure minimality, non-vacuity on `⊥` and singletons, and inclusion into acyclic and Ringel tilting classes under `CategoryTheory.IsProperlyStratified`.
2. **Contravariant Verdier–Ringel duality**: the explicit additive group isomorphism `PaperLib.CategoryTheory.shiftedHomDualAddEquiv` induced by a contravariant additive fully faithful functor `D : Cᵒᵖ ⥤ C` with shift-inversion isomorphisms `D.obj (Opposite.op (Y⟦n⟧)) ≅ (D.obj (Opposite.op Y))⟦-n⟧`, reversing positive shift-orthogonality, exchanging standard and costandard acyclicity (and their degree-`1` counterparts), and preserving Ringel tilting objects.

**Main definitions**

- `PaperLib.CategoryTheory.filteredHull`: inductive triangulated filtered hull `Filt(P)` generated by zero objects, `P`, isomorphisms, and extensions in distinguished triangles.
- `PaperLib.CategoryTheory.hasDeltaFiltration`, `PaperLib.CategoryTheory.hasNablaFiltration`: object classes admitting finite `Delta`- and `Nabla`-filtrations (`filteredHull Delta` and `filteredHull Nabla`).
- `PaperLib.CategoryTheory.isFiltrationTilting`: filtration-tilting object class `hasDeltaFiltration Delta ⊓ hasNablaFiltration Nabla`.
- `PaperLib.CategoryTheory.shiftedHomDualAddEquiv`: explicit additive isomorphism `(X ⟶ Y⟦n⟧) ≃+ (D.obj (Opposite.op Y) ⟶ (D.obj (Opposite.op X))⟦n⟧)` induced by a contravariant additive fully faithful functor inverting `ℤ`-shifts.

**Main results**

- `PaperLib.CategoryTheory.costandardAcyclic_of_distTriang`, `PaperLib.CategoryTheory.standardAcyclic_of_distTriang`, `PaperLib.CategoryTheory.ringelTilting_of_distTriang`, `PaperLib.CategoryTheory.degOneStandardCriterion_of_distTriang`, `PaperLib.CategoryTheory.degOneCostandardCriterion_of_distTriang`, `PaperLib.CategoryTheory.degOneRingelTilting_of_distTriang`: middle-term extension closure in distinguished triangles (with corresponding `ObjectProperty.IsTriangulatedClosed₂` instances).
- `PaperLib.CategoryTheory.filteredHull_mono`, `PaperLib.CategoryTheory.filteredHull_biprod`, `PaperLib.CategoryTheory.filteredHull_le`, `PaperLib.CategoryTheory.filteredHull_le_iff`, `PaperLib.CategoryTheory.filteredHull_bot_le_isZero`: monotonicity, binary biproduct stability, Galois-closure minimality, and zero-object characterization on `⊥`.
- `PaperLib.CategoryTheory.filteredHull_le_costandardAcyclic`, `PaperLib.CategoryTheory.filteredHull_le_standardAcyclic`, `PaperLib.CategoryTheory.isFiltrationTilting_le_ringelTilting`, `PaperLib.CategoryTheory.isFiltrationTilting_le_degOneRingelTilting`: acyclicity and Ringel tilting inclusions for filtered objects under proper stratification.
- `PaperLib.CategoryTheory.isPosShiftOrthogonal_dual_iff`, `PaperLib.CategoryTheory.standardAcyclic_dual_iff_costandardAcyclic`, `PaperLib.CategoryTheory.costandardAcyclic_dual_iff_standardAcyclic`, `PaperLib.CategoryTheory.degOneCostandardCriterion_dual_iff_degOneStandardCriterion`, `PaperLib.CategoryTheory.degOneStandardCriterion_dual_iff_degOneCostandardCriterion`, `PaperLib.CategoryTheory.ringelTilting_dual_iff`, `PaperLib.CategoryTheory.degOneRingelTilting_dual_iff`: contravariant Verdier–Ringel duality equivalences for shift-orthogonality, acyclicity, and Ringel tilting.

**Sources**: [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Ringel 1991](https://doi.org/10.1007/bf02571521), *The category of modules with good filtrations over a quasi-hereditary algebra has almost split sequences*


### Separation of Standard and Costandard Acyclicity on Cochain Complexes

`PaperLib.RepresentationTheory.GeometricSatake.Tilting.Witness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricSatake/Tilting/Witness.lean) · 22 public theorems · 1 definitions · 311 lines

On `CochainComplex (ModuleCat.{u} R) ℤ` over an arbitrary ring `R`, the degree-`0` rank-`1` free cochain complex `S₀ = R[0]` (`CategoryTheory.cochainSingleZeroFree R`) generates a properly stratified singleton pair `({S₀}, {S₀})` in which `S₀` is a Ringel tilting object, `S₀⟦1⟧` is standard-acyclic, and `S₀⟦-1⟧` is costandard-acyclic. Over any nontrivial ring `R`, `S₀` and all its shifts are non-zero, and `S₀`, `S₀⟦1⟧`, `S₀⟦-1⟧`, and `S₀⟦1⟧ ⊞ S₀⟦-1⟧` strictly separate positive shift-orthogonality, proper stratification, standard acyclicity, costandard acyclicity, Ringel tilting, and the degree-`1` criteria under standard Lean axioms.

**Main declarations**

- **Witness complex and general-ring acyclicity**: `CategoryTheory.cochainSingleZeroFree`, `CategoryTheory.isPosShiftOrthogonal_cochainSingleZeroFree`, `CategoryTheory.isProperlyStratified_singleton_cochainSingleZeroFree`, `CategoryTheory.ringelTilting_cochainSingleZeroFree`, `CategoryTheory.standardAcyclic_shift_one_cochainSingleZeroFree`, `CategoryTheory.degOneCostandardCriterion_shift_one_cochainSingleZeroFree`, `CategoryTheory.costandardAcyclic_shift_neg_one_cochainSingleZeroFree`, `CategoryTheory.degOneStandardCriterion_shift_neg_one_cochainSingleZeroFree`.
- **Nontrivial-ring separation theorems**: `CategoryTheory.not_isZero_cochainSingleZeroFree`, `CategoryTheory.not_isZero_shift_cochainSingleZeroFree`, `CategoryTheory.cochainSingleZeroFree_properlyStratified_and_ringelTilting`, `CategoryTheory.not_isPosShiftOrthogonal_shift_one_cochainSingleZeroFree`, `CategoryTheory.not_isProperlyStratified_shift_one_cochainSingleZeroFree`, `CategoryTheory.not_degOneStandardCriterion_shift_one_cochainSingleZeroFree`, `CategoryTheory.not_costandardAcyclic_shift_one_cochainSingleZeroFree`, `CategoryTheory.not_ringelTilting_shift_one_cochainSingleZeroFree`, `CategoryTheory.cochainSingleZeroFree_shift_one_separation`, `CategoryTheory.not_degOneCostandardCriterion_shift_neg_one_cochainSingleZeroFree`, `CategoryTheory.not_standardAcyclic_shift_neg_one_cochainSingleZeroFree`, `CategoryTheory.not_ringelTilting_shift_neg_one_cochainSingleZeroFree`, `CategoryTheory.not_degOneStandardCriterion_biprod_shifts_cochainSingleZeroFree`, `CategoryTheory.not_degOneCostandardCriterion_biprod_shifts_cochainSingleZeroFree`, `CategoryTheory.cochainSingleZeroFree_shift_neg_one_separation`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Achar 2021](https://doi.org/10.1090/surv/258), *Perverse Sheaves and Applications to Representation Theory*; [Ringel 1991](https://doi.org/10.1007/bf02571521), *The category of modules with good filtrations over a quasi-hereditary algebra has almost split sequences*


