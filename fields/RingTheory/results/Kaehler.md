# Kaehler

Area `PaperLib.RingTheory.Kaehler` of DeepMind's PaperLib: 12 modules, 638 public theorems, 199 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Colimit` | 36 | Commutation of Kähler Differentials with Directed Colimits of Algebras |
| `ContinuousDeRhamInterop/LaurentResidueBridge` | 59 | Laurent Series Residues, Continuous Kähler Differentials, and Exterior de Rham Colimits |
| `CotangentComplex/AndreQuillen` | 50 | André–Quillen Homology and Cohomology, Coefficient Sequences, and Polynomial Vanishing |
| `CotangentComplex/SimplicialResolution` | 57 | Comonadic Simplicial Resolutions, Extra Degeneracies, and Standard Polynomial Resolutions |
| `CotangentComplex/SliceCotangent` | 78 | Slice Cotangent Functor, Canonical Cotangent Complex, and Varying-Base Maps |
| `DeRham` | 60 | Algebraic Exterior de Rham Complex, Functoriality, and Cartier Obstruction |
| `MvPoincare` | 27 | Multivariate Polynomial Poincaré Lemma and Variable Koszul Exactness |
| `Product` | 56 | Kähler Differentials of Direct Products and Orthogonal Idempotent Splittings |
| `Secondary` | 20 | Secondary Kähler Differentials |
| `SquareZeroKaehlerInterop/KaehlerSplittingBridge` | 82 | Bridge Between Square-Zero Extensions, Kähler Differentials, and Formal Smoothness |
| `Universal` | 63 | Universal Derivations, Semilinear Isomorphism Transport, and Logarithmic Differentials |
| `WeilRestriction` | 50 | Square-Zero Lifts, Derivations, and Kähler Differentials of Weil Restrictions |

### Commutation of Kähler Differentials with Directed Colimits of Algebras

`PaperLib.RingTheory.Kaehler.Colimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/Colimit.lean) · 36 public theorems · 7 definitions · 760 lines

Let `R` be a commutative ring, let `(ι, ≤)` be a nonempty directed preordered type, and let `((A i), (f i j))` be a directed system of commutative `R`-algebras with directed colimit `DirectLimit A f` and canonical `R`-algebra homomorphisms `DirectLimit.Algebra.of A f i : A i →ₐ[R] DirectLimit A f`. This module develops the commutation of Kähler differentials with directed colimits of commutative algebras, stage-descent criteria for equality and vanishing of differentials, permanence of formal unramifiedness, and contrasting infinite-variable and Frobenius-perfection witnesses:

1. **Directed System of Differential Modules and Colimit Module Structure**: For `i ≤ j` in `ι`, `KaehlerDifferential.DirectLimit.transitionMap R A f i j hij` bundles the `f i j hij`-semilinear differential map `KaehlerDifferential.mapSemilinear (f i j hij)` as an `R`-linear homomorphism `Ω[A i⁄R] →ₗ[R] Ω[A j⁄R]` (`transitionMap_def`, `transitionMap_apply`, `transitionMap_D`, `transitionMap_self`, `transitionMap_comp`), assembling the differential modules `(Ω[A i⁄R])` into a directed system (`instDirectedSystemKaehler`). On the directed colimit `DirectLimit (fun i ↦ Ω[A i⁄R]) (transitionMap R A f)`, stagewise scalar multiplication descends via `DirectLimit.map₂` to a canonical `DirectLimit A f`-module structure compatible with `R` (`instSMulDirectLimit`, `instModuleDirectLimit`, `instIsScalarTowerDirectLimit`, `algebraOf_smul_moduleOf`), and the stage universal derivations `D R (A i)` glue to the colimit `R`-derivation `colimitDerivation` (`colimitDerivation_def`, `colimitDerivation_of`).
2. **Colimit Isomorphism, Stage Descent, and Formal Unramifiedness**: `KaehlerDifferential.DirectLimit.directLimitEquiv` establishes the canonical `DirectLimit A f`-linear isomorphism `Ω[(DirectLimit A f)⁄R] ≃ₗ[DirectLimit A f] DirectLimit (fun i ↦ Ω[A i⁄R]) (transitionMap R A f)` whose forward map is `(colimitDerivation R A f).liftKaehlerDifferential` and whose inverse lifts the stage maps `mapSemilinear (DirectLimit.Algebra.of A f i)` (`directLimitEquiv_def`, `directLimitEquiv_D_of`, `directLimitEquiv_mapSemilinear_of`, `directLimitEquiv_symm_of`, `bijective_liftKaehlerDifferential_colimitDerivation`). Every differential in `Ω[(DirectLimit A f)⁄R]` lifts to a finite stage (`exists_mapSemilinear_of`), equality and vanishing of differentials descend to eventual stage equality (`mapSemilinear_of_eq_iff`, `mapSemilinear_of_eq_zero_iff`, `D_of_eq_zero_iff`), and colimit vanishing / formal unramifiedness are characterized stagewise (`subsingleton_directLimit_iff`, `formallyUnramified_directLimit_iff`, `Algebra.FormallyUnramified.directLimit`).
3. **Infinite-Variable Polynomial Non-Vanishing vs. Frobenius Perfection Collapse**:
- In the directed system `A_n = MvPolynomial (Fin n) ℤ` along variable inclusions `polyTransition m n hmn = MvPolynomial.rename (Fin.castLE hmn)` (`polyTransition_def`, `polyTransition_X`, `instDirectedSystemPolyTransition`), the differential of the stage-`1` coordinate `X 0` remains nonzero in the colimit (`D_of_X_zero_ne_zero_polyTransition`), so `Ω[(DirectLimit _ polyTransition)⁄ℤ]` is nontrivial (`nontrivial_kaehler_polyTransition`) and `DirectLimit _ polyTransition` is not formally unramified over `ℤ` (`not_formallyUnramified_polyTransition`).
- In the Frobenius perfection system `B_n = (ZMod 2)[X]` with transition maps `frobeniusTransition m n hmn = Polynomial.expand (ZMod 2) (2 ^ (n - m))` (`frobeniusTransition_def`, `frobeniusTransition_X`, `frobeniusTransition_apply_eq_pow`, `frobeniusTransition_succ_apply`, `instDirectedSystemFrobeniusTransition`), every finite stage has nontrivial Kähler differentials (`nontrivial_kaehler_zmod2_polynomial`), yet every single step `n ≤ n + 1` annihilates `Ω[(ZMod 2)[X]⁄ZMod 2]` (`mapSemilinear_frobeniusTransition_succ`, `transitionMap_frobeniusTransition_succ`), producing a nontrivial colimit `(ZMod 2)`-algebra (`nontrivial_directLimit_frobeniusTransition`) whose Kähler differentials vanish identically (`subsingleton_kaehler_frobeniusTransition`, `formallyUnramified_frobeniusTransition`).

**Main declarations**

- `KaehlerDifferential.DirectLimit.transitionMap`, `KaehlerDifferential.DirectLimit.instDirectedSystemKaehler`: `R`-linear transition maps `Ω[A i⁄R] →ₗ[R] Ω[A j⁄R]` and their `DirectedSystem` instance.
- `KaehlerDifferential.DirectLimit.instSMulDirectLimit`, `KaehlerDifferential.DirectLimit.instModuleDirectLimit`, `KaehlerDifferential.DirectLimit.instIsScalarTowerDirectLimit`, `KaehlerDifferential.DirectLimit.algebraOf_smul_moduleOf`: canonical `DirectLimit A f`-module structure and `R`-scalar tower on `DirectLimit (fun i ↦ Ω[A i⁄R]) (transitionMap R A f)`.
- `KaehlerDifferential.DirectLimit.colimitDerivation`, `KaehlerDifferential.DirectLimit.fromColimitLinearMap`, `KaehlerDifferential.DirectLimit.directLimitEquiv`: the colimit `R`-derivation, the inverse `DirectLimit A f`-linear colimit lift, and the canonical `DirectLimit A f`-linear isomorphism `Ω[(DirectLimit A f)⁄R] ≃ₗ[DirectLimit A f] DirectLimit (fun i ↦ Ω[A i⁄R]) (transitionMap R A f)`.
- `KaehlerDifferential.DirectLimit.exists_mapSemilinear_of`, `KaehlerDifferential.DirectLimit.mapSemilinear_of_eq_iff`, `KaehlerDifferential.DirectLimit.mapSemilinear_of_eq_zero_iff`, `KaehlerDifferential.DirectLimit.D_of_eq_zero_iff`: stage surjectivity and eventual stage-equality descent criteria for differentials over a directed colimit.
- `KaehlerDifferential.DirectLimit.subsingleton_directLimit_iff`, `KaehlerDifferential.DirectLimit.formallyUnramified_directLimit_iff`, `Algebra.FormallyUnramified.directLimit`: stagewise vanishing criterion and permanence of `Algebra.FormallyUnramified` under directed colimits.
- `KaehlerDifferential.DirectLimit.polyTransition`, `KaehlerDifferential.DirectLimit.D_of_X_zero_ne_zero_polyTransition`, `KaehlerDifferential.DirectLimit.nontrivial_kaehler_polyTransition`, `KaehlerDifferential.DirectLimit.not_formallyUnramified_polyTransition`: infinite-variable polynomial colimit over `ℤ` with non-vanishing differentials.
- `KaehlerDifferential.DirectLimit.frobeniusTransition`, `KaehlerDifferential.DirectLimit.nontrivial_kaehler_zmod2_polynomial`, `KaehlerDifferential.DirectLimit.mapSemilinear_frobeniusTransition_succ`, `KaehlerDifferential.DirectLimit.nontrivial_directLimit_frobeniusTransition`, `KaehlerDifferential.DirectLimit.subsingleton_kaehler_frobeniusTransition`, `KaehlerDifferential.DirectLimit.formallyUnramified_frobeniusTransition`: Frobenius perfection colimit of `(ZMod 2)[X]` collapsing nontrivial stage differentials at every step.

**Sources**: [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Première partie*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Laurent Series Residues, Continuous Kähler Differentials, and Exterior de Rham Colimits

`PaperLib.RingTheory.Kaehler.ContinuousDeRhamInterop.LaurentResidueBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/ContinuousDeRhamInterop/LaurentResidueBridge.lean) · 59 public theorems · 9 definitions · 1,080 lines

This module establishes the interoperability bridge between:

- algebraic Kähler differentials `Ω[K⸨X⸩⁄K]` and continuous Kähler differentials `TauCeti.ContinuousKaehlerDifferential K` over formal Laurent series `K⸨X⸩`,
- the Tate formal residue functional `formalResidueContinuousKaehler` on `TauCeti.ContinuousKaehlerDifferential K`, its residue-pairing, parameter-substitution, exactness, and logarithmic-derivative formulas, and the characteristic-zero isomorphism `H^1_{cont, dR}(K⸨X⸩/K) ≃ₗ[K] K`,
- filtered-colimit compatibility of the algebraic exterior de Rham complex and cohomology across directed systems of commutative algebras, and
- concrete examples over `ℚ`, `ZMod 2`, and polynomial colimits.

**Main declarations**

- `RingTheory.DaggerKaehlerInterop.algebraicToContinuousKaehlerComparison`: the universal `K⸨X⸩`-linear comparison map `Ω[K⸨X⸩⁄K] →ₗ[K⸨X⸩] TauCeti.ContinuousKaehlerDifferential K`, together with `algebraicToContinuousKaehler_comparison_eq_mk`, surjectivity, kernel characterization, factorization of continuous derivations, naturality under parameter substitution, and compatibility with degree-1 algebraic de Rham exterior differentiation.
- `RingTheory.DaggerKaehlerInterop.formalResidueContinuousKaehler`: the Tate formal residue `K`-linear functional `TauCeti.ContinuousKaehlerDifferential K →ₗ[K] K`, its residue-pairing identity, vanishing on `K⟦X⟧ • dX`, and general/coordinate-change substitution laws.
- `RingTheory.DaggerKaehlerInterop.formalResidue_exact_eq_zero`: vanishing of the formal residue on exact continuous differentials and algebraic pullbacks, together with the characteristic-zero exactness converse `formalResidue_eq_zero_iff_exact` and `continuousDeRhamH1Equiv`.
- `RingTheory.DaggerKaehlerInterop.formalResidue_dlog_eq_intValuation`: logarithmic derivative residue `Res(f⁻¹ df) = (f.order : K)` for `f ≠ 0`, unit, multiplicative, power, substitution, and valuation identities.
- `RingTheory.DaggerKaehlerInterop.kaehlerDeRham_colimit_functorialBridge`: filtered-colimit functoriality and commutativity of `KaehlerDifferential.deRhamDiff` and `DeRhamCohomology` along directed systems of commutative algebras, with colimit maps `deRhamColimitExteriorMap` and `deRhamColimitCohomologyMap`.

**Sources**: [Tate 1968](https://doi.org/10.24033/asens.1162), *Residues of differentials on curves*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; Serre 1968, *Corps locaux*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### André–Quillen Homology and Cohomology, Coefficient Sequences, and Polynomial Vanishing

`PaperLib.RingTheory.Kaehler.CotangentComplex.AndreQuillen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/CotangentComplex/AndreQuillen.lean) · 50 public theorems · 29 definitions · 1,182 lines

André–Quillen homology `D_n(B/R, M) = H_n(L_{B/R} ⊗_B M)` and cohomology `D^n(B/R, M) = H^n(Hom_B(L_{B/R}, M))` on top of `PaperLib.Algebra.cotangentComplex`, including varying-base maps along commutative squares of ring homomorphisms, `B`-linear coefficient functors and long exact sequences, Kronecker evaluation and universal coefficient sequences, right-end chain homotopy contraction `L_{R[X_ι]/R} ≃ Ω[R[X_ι]⁄R][0]`, and vanishing on polynomial retracts.

**Main declarations**

- `PaperLib.ModuleCat.tensorHomologySemilinearOfBaseChange`, `PaperLib.ModuleCat.homCohomologyMapOfBaseChange`: base-change homology and cohomology maps.
- `PaperLib.Algebra.andreQuillenHomology`, `PaperLib.Algebra.andreQuillenCohomology`, `PaperLib.Algebra.andreQuillenHomologyMapOfSquare`, `PaperLib.Algebra.andreQuillenCohomologyMapOfSquare`, `PaperLib.Algebra.andreQuillenHomologyFunctor`, `PaperLib.Algebra.andreQuillenCohomologyFunctor`: `D_n(B/R, M)`, `D^n(B/R, M)`, varying-base maps, and `B`-linear coefficient functors.
- `PaperLib.Algebra.shortExact_cotangentComplex_linearYonedaObjFunctor`, `PaperLib.Algebra.shortExact_cotangentComplex_tensorRightFunctor`, `PaperLib.Algebra.andreQuillenCohomologyδ`, `PaperLib.Algebra.andreQuillenHomologyδ`: coefficient short exactness and connecting homomorphisms.
- `PaperLib.Algebra.andreQuillenKronecker`, `PaperLib.Algebra.andreQuillenKroneckerZeroEquiv`, `PaperLib.Algebra.andreQuillenKroneckerInjectiveEquiv`, `PaperLib.Algebra.andreQuillenExtToCohomology`, `PaperLib.Algebra.andreQuillenExtToCohomologyOne`: Kronecker evaluation and universal coefficients.
- `PaperLib.Algebra.cotangentComplexMvPolynomialHomotopyEquiv`, `PaperLib.Algebra.cotangentHomologyZeroMvPolynomialLinearEquiv`, `PaperLib.Algebra.cotangentComplexRetractOfAlgRetract`, `PaperLib.Algebra.isZero_andreQuillenHomology_succ_of_algRetract`, `PaperLib.Algebra.isZero_andreQuillenCohomology_succ_of_algRetract`: polynomial and retract vanishing.

**Literature-linked results**

- *theorem, exact match* — Universal-coefficient exactness in degree 1 and vanishing of higher André–Quillen (co)homology for polynomial algebras, their retracts, and identity extensions. (7 declarations; André 1974; Illusie 1971; Weibel 1994)

**Sources**: [André 1974](https://doi.org/10.1007/978-3-642-51449-4), *Homologie des algèbres commutatives*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Comonadic Simplicial Resolutions, Extra Degeneracies, and Standard Polynomial Resolutions

`PaperLib.RingTheory.Kaehler.CotangentComplex.SimplicialResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/CotangentComplex/SimplicialResolution.lean) · 57 public theorems · 33 definitions · 1,079 lines

Functorial augmented comonadic simplicial resolutions, slice simplicial objects, canonical left-end extra degeneracies on underlying resolutions of adjunctions, dual right-end contractions and their slice lifts on free objects, and the standard augmented simplicial polynomial resolution of commutative `R`-algebras:

1. **Augmented slice simplicial objects** (`PaperLib.CategoryTheory.SimplicialObject.Augmented`): `toOver`, `toOverAugmented`, `toOverMap`, and `toOverMapOfId`.
2. **Right-end contractions** (`PaperLib.CategoryTheory.SimplicialObject.Augmented.RightContraction`): `RightContraction`, functoriality `RightContraction.map`, automatic slice lifts `RightContraction.toOverAugmented`, chain contraction `RightContraction.homotopyEquiv`, and abelian homology consequences.
3. **Augmented comonadic resolutions and adjunctions** (`PaperLib.CategoryTheory.Comonad`, `PaperLib.CategoryTheory.Adjunction`): `overSimplicialResolution`, `overAugmentedSimplicialResolution`, `extraDegeneracyAugmentedSimplicialResolution`, `homotopyEquivAugmentedSimplicialResolution`, `rightContractionFree`, and `overRightContractionFree`.
4. **Standard simplicial polynomial resolutions** (`PaperLib.CommAlgCat`): `polynomialSliceResolution`, `polynomialOverAugmentedResolution`, `polynomialBarHomotopyEquiv`, `polynomialModuleHomologyZeroLinearEquiv`, and `polynomialOverRightContractionFree`.

**Main declarations**

- `PaperLib.CategoryTheory.SimplicialObject.Augmented.toOver`, `toOverAugmented`, `toOverMap`, `toOverMapOfId`: slice simplicial objects and induced morphisms.
- `PaperLib.CategoryTheory.SimplicialObject.Augmented.RightContraction`, `RightContraction.map`, `RightContraction.toOverAugmented`, `RightContraction.homotopyEquiv`, `RightContraction.homologyZeroIso`, `RightContraction.isZero_homology_succ`: right-end contractions, functoriality, slice lifts, and chain homotopy equivalences.
- `PaperLib.CategoryTheory.Comonad.simplicialResolution_δ_zero_comp_ε`, `PaperLib.CategoryTheory.Comonad.simplicialResolution_map_comp_ε`, `overSimplicialResolution`, `overAugmentedSimplicialResolution`, `rightContractionOfSection`: augmented comonadic simplicial resolutions, slice resolutions, and section contractions.
- `PaperLib.CategoryTheory.Adjunction.extraDegeneracyAugmentedSimplicialResolution`, `extraDegeneracyMapAugmentedSimplicialResolution`, `homotopyEquivAugmentedSimplicialResolution`, `homologyZeroIsoAugmentedSimplicialResolution`, `isZero_homology_succ_augmentedSimplicialResolution`, `rightContractionFree`, `overRightContractionFree`: left-end extra degeneracies and free-object slice contractions.
- `PaperLib.CommAlgCat.polynomialSliceResolution`, `polynomialOverAugmentedResolution`, `polynomialBarHomotopyEquiv`, `polynomialBarHomologyZeroIso`, `isZero_polynomialBarHomology_succ`, `polynomialModuleHomologyZeroLinearEquiv`, `polynomialRightContractionFree`, `polynomialOverRightContractionFree`: standard polynomial resolutions, linearized bar contractibility, `H_0` module exactness, and free contractions.

**Literature-linked results**

- *theorem, exact match* — Acyclicity (vanishing of higher homology) and augmentation exactness of the standard comonadic polynomial simplicial resolution. (3 declarations; Quillen 1967; Weibel 1994)

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*


### Slice Cotangent Functor, Canonical Cotangent Complex, and Varying-Base Maps

`PaperLib.RingTheory.Kaehler.CotangentComplex.SliceCotangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/CotangentComplex/SliceCotangent.lean) · 78 public theorems · 30 definitions · 1,451 lines

Relative cotangent `B`-modules on `Over B` for commutative `R`-algebras, simplicial homotopy invariance of slice cotangent complexes `L(Q_• / B)`, the canonical cotangent chain complex `L_{B/R}` obtained from the standard augmented simplicial polynomial resolution `P_•(B/R) → B`, free `B`-bases of its degree-`n` terms, and varying-base functoriality along commutative squares of ring homomorphisms.

**Main declarations**

- `PaperLib.ModuleCat.extendScalarsBasis`: base-changed `B`-basis under `ModuleCat.extendScalars f`.
- `PaperLib.CommAlgCat.overCotangentObj`, `PaperLib.CommAlgCat.overCotangentTmul`, `PaperLib.CommAlgCat.overCotangentLift`, `PaperLib.CommAlgCat.overCotangentFunctor`, `PaperLib.CommAlgCat.overCotangentSimplicialFunctor`, `PaperLib.CommAlgCat.overCotangentComplexFunctor`, `PaperLib.CommAlgCat.overCotangentChainHomotopy`, `PaperLib.CommAlgCat.overCotangentHomotopyEquiv`: slice cotangent functor and homotopy invariance.
- `PaperLib.Algebra.cotangentComplex`, `PaperLib.Algebra.cotangentHomology`, `PaperLib.Algebra.cotangentComplexTmul`, `PaperLib.Algebra.cotangentComplexGen`, `PaperLib.Algebra.cotangentComplexBasis`, `PaperLib.Algebra.cotangentComplexLift`: `L_{B/R}`, `H_n(L_{B/R})`, canonical free `B`-bases, and derivation lifting.
- `PaperLib.Algebra.polynomialResolutionStageMap`, `PaperLib.Algebra.cotangentComplexBaseChange`, `PaperLib.Algebra.cotangentComplexBaseChange_id`, `PaperLib.Algebra.cotangentComplexBaseChange_comp`, `PaperLib.Algebra.cotangentComplexAlgMap`: varying-base chain maps and functoriality laws.

**Literature-linked results**

- *theorem, exact match* — Explicit low-degree differential formulas on polynomial-resolution generators and functoriality of L_{B/R} under base change. (4 declarations; Illusie 1971; André 1974)

**Sources**: [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [André 1974](https://doi.org/10.1007/978-3-642-51449-4), *Homologie des algèbres commutatives*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*


### Algebraic Exterior de Rham Complex, Functoriality, and Cartier Obstruction

`PaperLib.RingTheory.Kaehler.DeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/DeRham.lean) · 60 public theorems · 17 definitions · 990 lines

For any commutative ring `R` and commutative `R`-algebra `S`—with no smoothness, freeness, or characteristic assumptions—this module constructs the algebraic exterior de Rham complex on `ExteriorAlgebra S Ω[S⁄R]`, its graded cohomology `R`-modules, its functoriality along `R`-algebra homomorphisms, and the polynomial dichotomy between characteristic `0` and characteristic `2`:

1. **Parity involution and degree-two centrality**: in `ExteriorAlgebra S M`, `involute` satisfies `involute x * ι S m = ι S m * x`, acts by `(-1 : S) ^ p` on `⋀[S]^p M`, and fixes `⋀[S]^2 M`, whose elements lie in the center of `ExteriorAlgebra S M`.
2. **Algebraic de Rham differential and cohomology**: via an internal parity-twisted square-zero algebra on pairs in `ExteriorAlgebra S Ω[S⁄R]`, we lift `ExteriorAlgebra.ι` and `extDeriv` to `deRhamDiff R S`, prove its graded Leibniz rule, degree `+1` shift, parity anticommutation, square-zero law, and uniqueness, and define `deRhamGradedDiff`, `deRhamCocycle`, `deRhamCoboundary`, and `DeRhamCohomology`.
3. **Functoriality**: every `f : A →ₐ[R] B` induces `mapExterior f` preserving gradings and commuting with `deRhamDiff`, together with `mapDeRhamCohomology f p` on cohomology.
4. **Polynomial Poincaré exactness vs. Cartier obstruction**: over `[Algebra ℚ R]`, `D R R[X]` is surjective and `DeRhamCohomology R R[X] 1` vanishes (while degree `0` is nontrivial for `[Nontrivial R]`); over `ZMod 2`, `cartierObstructionForm` (`X dX`) witnesses nontriviality of `DeRhamCohomology (ZMod 2) (ZMod 2)[X] 1`.

**Main declarations**

- `ExteriorAlgebra.involute_eq_self_of_mem_exteriorPower_two`, `ExteriorAlgebra.mul_comm_of_mem_exteriorPower_two`: parity invariance and centrality of degree-two exterior forms in arbitrary characteristic.
- `KaehlerDifferential.deRhamDiff`: algebraic de Rham differential `ExteriorAlgebra S Ω[S⁄R] →ₗ[R] ExteriorAlgebra S Ω[S⁄R]`.
- `KaehlerDifferential.deRhamDiff_mul`, `KaehlerDifferential.deRhamDiff_mul_of_mem_exteriorPower`, `KaehlerDifferential.deRhamDiff_mem_exteriorPower`, `KaehlerDifferential.deRhamDiff_involute`, `KaehlerDifferential.deRhamDiff_deRhamDiff`, `KaehlerDifferential.deRhamDiff_unique`: graded Leibniz rule, degree `+1` shift, parity anticommutation, square-zero law, and uniqueness.
- `KaehlerDifferential.deRhamGradedDiff`, `KaehlerDifferential.deRhamCocycle`, `KaehlerDifferential.deRhamCoboundary`, `KaehlerDifferential.DeRhamCohomology`, `KaehlerDifferential.deRhamCohomologyMk`: graded differential, cocycle and coboundary `R`-submodules, and algebraic de Rham cohomology `R`-modules.
- `KaehlerDifferential.mapExterior`, `KaehlerDifferential.mapExterior_deRhamDiff`, `KaehlerDifferential.mapDeRhamCohomology`: functorial differential graded `R`-algebra map and induced `R`-linear map on de Rham cohomology.
- `KaehlerDifferential.surjective_D_polynomial_of_ratAlgebra`, `KaehlerDifferential.deRhamCoboundary_one_polynomial_eq_top`, `KaehlerDifferential.subsingleton_deRhamCohomology_one_polynomial`, `KaehlerDifferential.nontrivial_deRhamCohomology_zero_polynomial`: characteristic-zero polynomial Poincaré exactness in degree `1` and nontriviality in degree `0`.
- `KaehlerDifferential.cartierObstructionForm`, `KaehlerDifferential.cartierObstructionForm_mem_deRhamCocycle`, `KaehlerDifferential.cartierObstructionForm_notMem_deRhamCoboundary`, `KaehlerDifferential.nontrivial_deRhamCohomology_one_zmod_two_polynomial`: characteristic-two Cartier obstruction `X dX` in `(ZMod 2)[X]`.

**Sources**: [Grothendieck 1966](https://doi.org/10.1007/bf02684807), *On the de Rham cohomology of algebraic varieties*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem : applications of a result of Turrittin*; [Cartier 1958](https://doi.org/10.24033/bsmf.1503), *Questions de rationalité des diviseurs en géométrie algébrique*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Multivariate Polynomial Poincaré Lemma and Variable Koszul Exactness

`PaperLib.RingTheory.Kaehler.MvPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/MvPoincare.lean) · 27 public theorems · 3 definitions · 1,006 lines

This module develops the multivariate homogeneous Euler–Poincaré calculus, characteristic-zero exactness of closed polynomial `1`-forms, and characteristic-free Koszul exactness along the coordinate variables `(X 0, ..., X n)` in `MvPolynomial`:

1. **Euler homogeneous identity**: bridges `MvPolynomial.sum_X_mul_pderiv_eq_smul` over any commutative semiring `R` with `[Fintype σ]` and records the grading shift of `pderiv` on `MvPolynomial.homogeneousComponent`.
2. **Multivariate polynomial Poincaré lemma in degree `1`**:
- Over an arbitrary `[CommRing R]` with `1 ≤ d` and `IsUnit (d : R)`, every tuple `f` of degree-`(d - 1)` homogeneous polynomials satisfying `pderiv i (f j) = pderiv j (f i)` is the formal gradient of `(↑hu.unit⁻¹ : R) • ∑ i, X i * f i` (`MvPolynomial.isHomogeneous_unitInv_smul_sum_X_mul`, `MvPolynomial.pderiv_unitInv_smul_sum_X_mul`, `MvPolynomial.exists_isHomogeneous_pderiv_eq_of_pderiv_comm`).
- Over `[CommRing R] [Algebra ℚ R]`, summing homogeneous components yields a polynomial potential for any `f : Fin n → MvPolynomial (Fin n) R` with commuting partial derivatives (`MvPolynomial.exists_pderiv_eq_of_pderiv_comm`).
- Via `KaehlerDifferential.mvPolynomialBasis` and `KaehlerDifferential.bivectorPair`, closed Kähler `1`-forms on `MvPolynomial (Fin n) R` are exact over `ℚ`-algebras, giving `KaehlerDifferential.subsingleton_deRhamCohomology_one_mvPolynomial`.
3. **Explicit Koszul exactness for `(X 0, ..., X n)` over any `CommRing R`**:
- Degree `1 → 0`: for `1 ≤ n`, `∀ i j, X i * g j = X j * g i` yields `h` with `∀ i, g i = X i * h` (`MvPolynomial.exists_eq_X_mul_of_X_mul_eq`), preserving homogeneity (`d - 1` to `d - 2` for `2 ≤ d`, and `g = 0` for `d = 1`).
- Degree `2 → 1`: for all `n : ℕ`, skew-symmetry, vanishing constant term, and the Koszul cocycle identity `X i * f j k - X j * f i k + X k * f i j = 0` characterize exactness `f i j = X i * g j - X j * g i` (`MvPolynomial.exists_eq_X_mul_sub_X_mul_of_koszul`, `MvPolynomial.exists_eq_X_mul_sub_X_mul_iff_koszul`), with graded homogeneous `iff` forms for all `1 ≤ d` (`MvPolynomial.exists_isHomogeneous_eq_X_mul_sub_X_mul_iff`, `MvPolynomial.exists_isHomogeneous_eq_X_mul_sub_X_mul_iff_lt`).
4. **Positive and sharpness witnesses**: exact `ℚ[X₀, X₁, X₂]` Poincaré and Koszul witnesses, the Cartier obstruction `X₀ dX₀` showing `Nontrivial (DeRhamCohomology (ZMod 2) ... 1)` (`KaehlerDifferential.nontrivial_deRhamCohomology_one_zmod_two_mvPolynomial`), and constant degree-`0` / one-variable Koszul counterexamples showing `1 ≤ d` and `1 ≤ n` are sharp.

**Main declarations**

- `MvPolynomial.sum_X_mul_pderiv_eq_smul`: Euler's identity `∑ i, X i * pderiv i g = d • g`.
- `MvPolynomial.isHomogeneous_unitInv_smul_sum_X_mul`, `MvPolynomial.pderiv_unitInv_smul_sum_X_mul`, `MvPolynomial.exists_isHomogeneous_pderiv_eq_of_pderiv_comm`, `MvPolynomial.exists_pderiv_eq_of_pderiv_comm`: homogeneous and inhomogeneous multivariate polynomial Poincaré lemmas in degree `1`.
- `KaehlerDifferential.pderiv_liftKaehlerDifferential_eq_repr`, `KaehlerDifferential.pderiv_mvPolynomialBasis_repr_comm_of_extDeriv_eq_zero`, `KaehlerDifferential.exists_D_eq_of_extDeriv_eq_zero_mvPolynomial`, `KaehlerDifferential.deRhamCoboundary_one_mvPolynomial_eq_deRhamCocycle_one`, `KaehlerDifferential.subsingleton_deRhamCohomology_one_mvPolynomial`: vanishing of `H¹_dR` for multivariate polynomial algebras over `ℚ`-algebras.
- `MvPolynomial.exists_eq_X_mul_of_X_mul_eq`, `MvPolynomial.exists_eq_X_mul_iff_X_mul_eq`, `MvPolynomial.exists_isHomogeneous_eq_X_mul_of_X_mul_eq`, `MvPolynomial.eq_zero_of_isHomogeneous_zero_of_X_mul_eq`, `MvPolynomial.exists_eq_X_mul_sub_X_mul_of_koszul`, `MvPolynomial.exists_eq_X_mul_sub_X_mul_iff_koszul`, `MvPolynomial.exists_isHomogeneous_eq_X_mul_sub_X_mul_iff`, `MvPolynomial.exists_isHomogeneous_eq_X_mul_sub_X_mul_iff_lt`: characteristic-free variable Koszul exactness in degrees `1 → 0` and `2 → 1`.
- `MvPolynomial.poincare_witness_fin_three_rat`, `MvPolynomial.koszul_witness_fin_three_rat`, `KaehlerDifferential.mvCartierObstructionForm`, `KaehlerDifferential.nontrivial_deRhamCohomology_one_zmod_two_mvPolynomial`, `MvPolynomial.not_exists_eq_X_mul_sub_X_mul_constant_fin_two`, `MvPolynomial.not_exists_eq_X_mul_fin_one`: positive and sharpness witnesses.

**Sources**: [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Grothendieck 1966](https://doi.org/10.1007/bf02684807), *On the de Rham cohomology of algebraic varieties*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem : applications of a result of Turrittin*


### Kähler Differentials of Direct Products and Orthogonal Idempotent Splittings

`PaperLib.RingTheory.Kaehler.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/Product.lean) · 56 public theorems · 11 definitions · 940 lines

For a commutative ring `R` and an indexed family `(A i)_{i ∈ I}` of commutative `R`-algebras, the Cartesian product `∀ i, A i` carries its pointwise `R`-algebra structure, and `∀ i, Ω[A i⁄R]` carries its coordinatewise `(∀ i, A i)`-module structure compatible with `R`. Because every derivation vanishes on idempotents in arbitrary characteristic, Kähler differentials admit coordinate inclusions `Ω[A i⁄R] →ₗ[R] Ω[(∀ j, A j)⁄R]` whose coproduct map from `⨁ i, Ω[A i⁄R]` is unconditionally injective for every index type `I`, and whose comparison map into `∀ i, Ω[A i⁄R]` is an `(∀ i, A i)`-linear isomorphism when `I` is finite. Specializing to binary products yields the `R`-linear isomorphism `Ω[(A × B)⁄R] ≃ₗ[R] Ω[A⁄R] × Ω[B⁄R]`, factorwise splitting of `Algebra.FormallyUnramified`, and the orthogonal idempotent splitting `Ω[S⁄R] ≃ₗ[R] Ω[(S ⧸ Ideal.span {1 - e})⁄R] × Ω[(S ⧸ Ideal.span {e})⁄R]`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.KaehlerDifferential.piDerivation`: the coordinatewise `R`-derivation `Derivation R (∀ i, A i) (∀ i, Ω[A i⁄R])` sending `x ↦ fun i ↦ D R (A i) (x i)`.
- `PaperLib.KaehlerDifferential.piComparison`: the `(∀ i, A i)`-linear comparison homomorphism into `∀ i, Ω[A i⁄R]` induced by `piDerivation`, evaluated at `i` by `mapSemilinear (Pi.evalAlgHom R A i)`.
- `PaperLib.KaehlerDifferential.piSinglePre`, `PaperLib.KaehlerDifferential.piSingle`: the pre-quotient lift and `i`-th coordinate `R`-linear differential inclusion `Ω[A i⁄R] →ₗ[R] Ω[(∀ j, A j)⁄R]` characterized on generators by `c • D R (A i) b ↦ Pi.single i c • D R (∀ j, A j) (Pi.single i b)`.
- `PaperLib.KaehlerDifferential.piEquiv`: the `(∀ i, A i)`-linear isomorphism `Ω[(∀ i, A i)⁄R] ≃ₗ[∀ i, A i] ∀ i, Ω[A i⁄R]` for `[Finite I]`.
- `PaperLib.KaehlerDifferential.prodInlPre`, `PaperLib.KaehlerDifferential.prodInl`, `PaperLib.KaehlerDifferential.prodInrPre`, `PaperLib.KaehlerDifferential.prodInr`, `PaperLib.KaehlerDifferential.prodEquiv`: left/right pre-quotient lifts, differential inclusions, and the binary product `R`-linear isomorphism `Ω[(A × B)⁄R] ≃ₗ[R] Ω[A⁄R] × Ω[B⁄R]`.
- `PaperLib.KaehlerDifferential.idempotentQuotientProdEquiv`: the `R`-linear splitting of `Ω[S⁄R]` into `Ω[(S ⧸ Ideal.span {1 - e})⁄R] × Ω[(S ⧸ Ideal.span {e})⁄R]` for an idempotent `e : S`.

**Main results**

- `PaperLib.KaehlerDifferential.piComparison_apply`, `PaperLib.KaehlerDifferential.piComparison_piSingle_same`, `PaperLib.KaehlerDifferential.piComparison_piSingle_of_ne`: evaluation of `piComparison` via semilinear coordinate projections and orthogonality with `piSingle`.
- `PaperLib.KaehlerDifferential.piDirectSum_injective`: unconditional injectivity of the induced coproduct map `(⨁ i, Ω[A i⁄R]) →ₗ[R] Ω[(∀ i, A i)⁄R]` for arbitrary index types `I`.
- `PaperLib.KaehlerDifferential.piEquiv_D`, `PaperLib.KaehlerDifferential.piEquiv_symm_apply`, `PaperLib.KaehlerDifferential.piEquiv_symm_single`: generator and inverse formulas for `piEquiv`.
- `PaperLib.KaehlerDifferential.prodEquiv_D`, `PaperLib.KaehlerDifferential.prodEquiv_smul`, `PaperLib.KaehlerDifferential.prodEquiv_symm_inl`, `PaperLib.KaehlerDifferential.prodEquiv_symm_inr`: generator, scalar, and inverse formulas for `prodEquiv`.
- `PaperLib.KaehlerDifferential.fst_idempotentQuotientProdEquiv`, `PaperLib.KaehlerDifferential.snd_idempotentQuotientProdEquiv`, `PaperLib.KaehlerDifferential.idempotentQuotientProdEquiv_D`: quotient-map and generator identities for the orthogonal idempotent splitting.
- `PaperLib.Algebra.FormallyUnramified.prod_iff`, `PaperLib.Algebra.FormallyUnramified.prod`: factorwise characterization and scoped instance for formal unramifiedness of `A × B` over `R`.
- `PaperLib.Algebra.FormallyUnramified.int_prod_int`, `PaperLib.Algebra.FormallyUnramified.not_int_polynomial_prod_int`, `PaperLib.KaehlerDifferential.D_int_polynomial_prod_int_X_ne_zero_and_one_eq_zero`: separation witnesses over `ℤ` comparing `ℤ × ℤ` with `ℤ[X] × ℤ`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Secondary Kähler Differentials

`PaperLib.RingTheory.Kaehler.Secondary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/Secondary.lean) · 20 public theorems · 10 definitions · 491 lines

For a commutative ring `R` and a morphism of commutative `R`-algebras `ε : B →ₐ[R] A`, this module constructs the `A`-module of secondary Kähler differentials `RingTheory.SecondaryKaehlerDifferential R A B ε`, denoted $\Omega^1_{\mathcal{T}|R}$ in the theory of algebraic secondary differential calculi, by presenting the `A`-module generated by formal differentials $d(x)$ for $x \in B \otimes_R A$ modulo:

1. $R$-linearity in $x \in B \otimes_R A$,
2. the Leibniz rule $d(xy) = \mu_\varepsilon(x) \cdot d(y) + \mu_\varepsilon(y) \cdot d(x)$ with respect to the triple multiplication homomorphism `RingTheory.tripleMulHom R A B ε : B ⊗[R] A →ₐ[R] A` sending $\alpha \otimes a \mapsto \varepsilon(\alpha) a$, and
3. the secondary factor-2 relation $2\,d(\alpha \otimes 1) = d(1 \otimes \varepsilon(\alpha))$ for $\alpha \in B$.

**Main declarations**

- `RingTheory.tripleMulHom`: the `R`-algebra homomorphism `(B ⊗[R] A) →ₐ[R] A` mapping `α ⊗ₜ[R] a` to `ε α * a`.
- `RingTheory.SecondaryKaehlerDifferential`: the `A`-module of secondary Kähler differentials attached to `ε : B →ₐ[R] A`.
- `RingTheory.SecondaryKaehlerDifferential.d`: the canonical `R`-linear differential `(B ⊗[R] A) →ₗ[R] SecondaryKaehlerDifferential R A B ε`.
- `RingTheory.SecondaryKaehlerDifferential.lift`, `RingTheory.SecondaryKaehlerDifferential.existsUnique_lift`, `RingTheory.SecondaryKaehlerDifferential.hom_ext`: universal property and corepresentability.
- `RingTheory.SecondaryKaehlerDifferential.baseEquivKaehler`: canonical `A`-linear isomorphism `SecondaryKaehlerDifferential R A R (Algebra.ofId R A) ≃ₗ[A] Ω[A⁄R]`.
- `RingTheory.SecondaryKaehlerDifferential.d_one_tmul_X_ne_zero`: non-degeneracy witness `d (Algebra.ofId R R[X]) (1 ⊗ₜ[R] Polynomial.X) ≠ 0` for `[Nontrivial R]`.

**Sources**: [Staic 2015](https://doi.org/10.1007/s10468-015-9561-8), *Secondary Hochschild Cohomology*; [Staic & Stancu 2015](https://doi.org/10.4310/hha.2015.v17.n1.a6), *Operations on the secondary Hochschild cohomology*; [Corrigan-Salter & Staic 2016](https://doi.org/10.1016/j.crma.2016.10.013), *Higher-order and secondary Hochschild cohomology*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*


### Bridge Between Square-Zero Extensions, Kähler Differentials, and Formal Smoothness

`PaperLib.RingTheory.Kaehler.SquareZeroKaehlerInterop.KaehlerSplittingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/SquareZeroKaehlerInterop/KaehlerSplittingBridge.lean) · 82 public theorems · 25 definitions · 1,189 lines

This module connects square-zero algebra extensions (`TauCeti.SquareZeroExtension`), their morphisms and splittings (`TauCeti.SquareZeroExtension.Hom`, `TauCeti.SquareZeroExtension.Splitting`), classical Kähler differentials (`KaehlerDifferential`, `Ω[A⁄R]`), secondary Kähler differentials (`RingTheory.SecondaryKaehlerDifferential`), and Grothendieck's formal smoothness criterion (`Algebra.FormallySmooth`), proved under standard Lean axioms.

**Main definitions and results**

- **Splittings, Derivations, and the Kähler Torsor**: `splittingDiff`, `splittingAddDer`, `splittingKaehlerDiff`, `splittingAddKaehler`, `splittingDiff_eq_derivationEquiv`, functoriality under `f : E ⟶ F` (`splittingEquivOfHom`), basepoint and trivial extension equivalences (`splittingEquivDerivation`, `splittingEquivKaehlerHom`, `trivialSplittingEquivKaehlerHom`), explicit `AddTorsor` `splittingKaehlerAddTorsor`, and `splittingTorsor_over_kaehlerHom`.
- **Universal Secondary Kähler Maps into Square-Zero Thickenings**: `secondaryKaehlerToSplitExtensionMap`, `secondaryKaehlerToTrivSqZeroMap`, relation submodule compatibility (`secondaryRelSpan_le_ker_comp_mkQ`, `ker_mkQ_eq_secondaryRelSpan`), corepresentability `secondaryKaehler_to_trivialSquareZero`, `secondaryKaehlerEquivTrivSqZeroLift`, and `baseEquivKaehler` compatibility.
- **Grothendieck Infinitesimal Lifting Criterion and Polynomial Algebras**: `formalSmooth_iff_squareZeroSplitting`, `formalSmooth_iff_subsingleton_exal`, `mvPolynomialSplittingOfPreimage`, `mvPolynomialSplittingEquivFun`, `polynomialSplittingOfPreimage`, and `polynomialSplittingEquiv`.
- **Concrete Examples**: Polynomial examples on `ℤ[X]` (`intPolynomialDerivativeSplitting`, `intPolynomial_splittingKaehlerDiff_ne_zero`, `intPolynomialSecondaryLift`) and the non-smoothness example `not_formallySmooth_int_zmodTwo` via `TauCeti.SquareZeroExtension.zmodFour`.

**Sources**: [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Staic 2015](https://doi.org/10.1007/s10468-015-9561-8), *Secondary Hochschild Cohomology*


### Universal Derivations, Semilinear Isomorphism Transport, and Logarithmic Differentials

`PaperLib.RingTheory.Kaehler.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/Universal.lean) · 63 public theorems · 10 definitions · 756 lines

For a commutative ring $R$ and a commutative $R$-algebra $S$, every $R$-derivation $d : S \to \Omega$ into an $S$-module $\Omega$ equipped with its scalar-tower $R$-module structure factors uniquely through the universal Kähler differential $d_{S / R} : S \to \Omega_{S / R}$ via an $S$-linear map $\Phi_d : \Omega_{S / R} \to \Omega$. Building on `KaehlerDifferential` and `TauCeti.RingTheory.Kaehler.MapSemilinear`, this module develops:

1. **Universal derivations (`Derivation.IsKaehlerDifferential`)**: characterizes $(\Omega, d)$ with $\Phi_d$ bijective, constructs $\Omega_{S / R} \simeq_S \Omega$ and corepresentability $\mathrm{Hom}_S(\Omega, M) \simeq_S \mathrm{Der}_R(S, M)$, proves retraction-injectivity and same-universe Yoneda criteria, module-isomorphism invariance, essential uniqueness up to a unique $S$-linear isomorphism, and universality of polynomial coordinate derivations.
2. **Semilinear transport along algebra isomorphisms (`KaehlerDifferential.mapSemilinearEquiv`)**: upgrades `KaehlerDifferential.mapSemilinear` along $e : A \simeq_R B$ to an $e$-semilinear equivalence $\Omega_{A / R} \simeq_{e} \Omega_{B / R}$ (and $R$-linear `KaehlerDifferential.algEquivLinearEquiv`), preserving generators, inverses, identities, and compositions.
3. **Universal logarithmic Kähler differentials (`KaehlerDifferential.dlog`)**: defines $\mathrm{dlog}_{S / R}(u) = u^{-1} \cdot d_{S / R}(u) \in \Omega_{S / R}$ on $S^\times$ without field or characteristic hypotheses, proves its homomorphism laws (`KaehlerDifferential.dlogHom`) and functoriality along `mapSemilinear` and `map`, together with concrete examples over $\mathbb{Z}[X]$ and $\mathbb{Z}[X][X^{-1}]$.

**Main declarations**

- `Derivation.IsKaehlerDifferential`, `KaehlerDifferential.D_isKaehlerDifferential`: universal $R$-derivation predicate and universality of `KaehlerDifferential.D R S`.
- `Derivation.IsKaehlerDifferential.kaehlerEquiv`, `Derivation.IsKaehlerDifferential.linearMapEquivDerivation`, `Derivation.IsKaehlerDifferential.lift`: canonical $S$-linear equivalence `Ω[S⁄R] ≃ₗ[S] Ω`, corepresentability `(Ω →ₗ[S] M) ≃ₗ[S] Derivation R S M`, and universal lift.
- `Derivation.isKaehlerDifferential_iff_exists_compDer_eq_D`, `Derivation.isKaehlerDifferential_iff_forall_bijective`: retraction-injectivity and universe- aligned corepresentability characterizations.
- `Derivation.isKaehlerDifferential_compDer_equiv_iff`, `Derivation.IsKaehlerDifferential.equivOfIsKaehlerDifferential`, `Derivation.IsKaehlerDifferential.existsUnique_linearMap_of_isKaehlerDifferential`: invariance under $S$-linear equivalences and essential uniqueness up to unique $S$-linear isomorphism.
- `Polynomial.derivative_isKaehlerDifferential`, `MvPolynomial.mkDerivation_single_isKaehlerDifferential`: universality of univariate and multivariate polynomial differentiation.
- `KaehlerDifferential.mapSemilinearEquiv`, `KaehlerDifferential.algEquivLinearEquiv`: semilinear and $R$-linear equivalences on Kähler differentials induced by $e : A \simeq_R B$.
- `KaehlerDifferential.dlog`, `KaehlerDifferential.dlogHom`, `KaehlerDifferential.mapSemilinear_dlog`, `KaehlerDifferential.map_dlog`: universal logarithmic Kähler differential on $S^\times$, additive homomorphism on `Additive Sˣ`, and functoriality.
- `Derivation.intPolynomial_derivative_isKaehlerDifferential`, `Derivation.two_smul_intPolynomial_derivative_ne_zero_and_not_isKaehlerDifferential`, `KaehlerDifferential.awayXUnit`, `KaehlerDifferential.dlog_awayXUnit_ne_zero`, `KaehlerDifferential.intPolynomial_neg_one_ne_one_and_dlog_eq_zero`: concrete examples.

**Sources**: [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Square-Zero Lifts, Derivations, and Kähler Differentials of Weil Restrictions

`PaperLib.RingTheory.Kaehler.WeilRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Kaehler/WeilRestriction.lean) · 50 public theorems · 15 definitions · 1,124 lines

First-order infinitesimal geometry of Weil restrictions along finite projective algebras via scalar extension of trivial square-zero extensions through `B ⊗[A] -`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Scalar extension of trivial square-zero extensions and dual numbers**: endows `B ⊗[A] M` with its `(B ⊗[A] R)`-module and symmetric opposite `(B ⊗[A] R)ᵐᵒᵖ`-module structures at semiring and commutative semiring generality (`PaperLib.CentralBaseChange`), and constructs canonical `B`-algebra isomorphisms `B ⊗[A] TrivSqZeroExt R M ≃ₐ[B] TrivSqZeroExt (B ⊗[A] R) (B ⊗[A] M)` (`PaperLib.TrivSqZeroExt.baseChangeAlgEquiv`) and `B ⊗[A] DualNumber R ≃ₐ[B] DualNumber (B ⊗[A] R)` (`PaperLib.DualNumber.baseChangeAlgEquiv`), natural along `AlgHom.dualNumberMap`.
2. **Dual-number tangent points and square-zero lifts**: relates `A`-algebra dual-number points of `WeilRestriction A B C` to `B`-algebra dual-number points of `C` (`dualNumberHomEquiv`), naturally in both the test algebra and `C`, and establishes the fiberwise correspondence for square-zero lifts (`trivSqZeroExtLiftEquiv`) with explicit universal-coefficient contraction formulas.
3. **Relative derivations, Zariski tangent spaces, and Kähler differentials**: establishes a `T`-linear equivalence `Derivation A (WeilRestriction A B C) M ≃ₗ[T] Derivation B C N` along a compatible point tower (`derivationTowerLinearEquiv`) and in the model tensor case (`derivationLinearEquiv`), specializes to Zariski tangent spaces at rational points (`zariskiTangentLinearEquiv`), proves generation of `Ω[WeilRestriction A B C⁄A]` by differentials of universal coefficients (`span_range_derivation_universalCoefficient`), and contrasts terminal vanishing (`C = B`) with nontriviality over `ℤ`, `ℤ × ℤ`, and `(ℤ × ℤ)[X]`.

**Main definitions**

- `PaperLib.CentralBaseChange.semiringLsmul`, `PaperLib.CentralBaseChange.semiringModule`, `PaperLib.CentralBaseChange.opModule`: scalar-extension and opposite module structures on `B ⊗[A] M` at semiring and commutative semiring generality.
- `PaperLib.TrivSqZeroExt.baseChangeAlgEquiv`, `PaperLib.DualNumber.baseChangeAlgEquiv`: `B`-algebra isomorphisms for scalar extensions of `TrivSqZeroExt` and `DualNumber`.
- `PaperLib.RingTheory.Kaehler.WeilRestriction.dualNumberHomEquiv`, `PaperLib.RingTheory.Kaehler.WeilRestriction.trivSqZeroExtLiftEquiv`: dual-number tangent-point bijection and fiberwise square-zero lift correspondence.
- `PaperLib.RingTheory.Kaehler.WeilRestriction.derivationTowerLinearEquiv`, `PaperLib.RingTheory.Kaehler.WeilRestriction.derivationLinearEquiv`, `PaperLib.RingTheory.Kaehler.WeilRestriction.zariskiTangentLinearEquiv`: relative derivation and Zariski tangent space linear equivalences.

**Main results**

- `PaperLib.DualNumber.baseChangeAlgEquiv_comp_lTensor_dualNumberMap`: naturality of dual-number base change along `AlgHom.dualNumberMap`.
- `PaperLib.RingTheory.Kaehler.WeilRestriction.dualNumberHomEquiv_comp_dualNumberMap`, `PaperLib.RingTheory.Kaehler.WeilRestriction.dualNumberHomEquiv_comp_map`, `PaperLib.RingTheory.Kaehler.WeilRestriction.fstHom_comp_dualNumberHomEquiv`: functoriality and base-point compatibility of `dualNumberHomEquiv`.
- `PaperLib.RingTheory.Kaehler.WeilRestriction.snd_trivSqZeroExtLiftEquiv_universalCoefficient`, `PaperLib.RingTheory.Kaehler.WeilRestriction.derivation_ext`, `PaperLib.RingTheory.Kaehler.WeilRestriction.derivationTowerLinearEquiv_universalCoefficient`, `PaperLib.RingTheory.Kaehler.WeilRestriction.zariskiTangentLinearEquiv_universalCoefficient`: universal-coefficient contraction formulas and derivation extensionality.
- `PaperLib.RingTheory.Kaehler.WeilRestriction.span_range_derivation_universalCoefficient`: generation of `Ω[WeilRestriction A B C⁄A]` by differentials of universal coefficients.
- `PaperLib.RingTheory.Kaehler.WeilRestriction.subsingleton_derivation_terminal`, `PaperLib.RingTheory.Kaehler.WeilRestriction.subsingleton_derivation_int_prod_self`, `PaperLib.RingTheory.Kaehler.WeilRestriction.nontrivial_derivation_int_prod_polynomial`, `PaperLib.RingTheory.Kaehler.WeilRestriction.nontrivial_kaehlerDifferential_int_prod_polynomial`: terminal vanishing and nontriviality witnesses over `ℤ`, `ℤ × ℤ`, and `(ℤ × ℤ)[X]`.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Conrad, Gabber & Prasad 2015, *Pseudo-reductive Groups*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


