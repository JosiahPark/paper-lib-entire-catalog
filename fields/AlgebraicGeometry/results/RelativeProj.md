# Relative Proj

Area `PaperLib.AlgebraicGeometry.RelativeProj` of DeepMind's PaperLib: 18 modules, 296 public theorems, 111 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange/Basic` | 23 | Affine-Pair and Global Base Change of Relative Projective Spectra |
| `BaseChange/SymmetricAlgebra` | 10 | Symmetric-Algebra Base Change and Arithmetic Projective-Line Witnesses |
| `DegreeZero/Basic` | 16 | Degree-Zero Algebra of an `ℕ`-Graded Commutative `𝒪_X`-Algebra |
| `DegreeZero/Emptiness` | 10 | Emptiness Characterizations and Separating Witnesses for Relative `Proj` |
| `DegreeZero/Factorization` | 31 | Degree-Zero Algebra Factorization and Graded Isomorphism Functoriality for Relative `Proj` |
| `PartialMap/Domain` | 13 | Relative Domain of Definition and Partial Morphisms for Relative `Proj` |
| `PartialMap/RadicalMap` | 20 | Radical-Irrelevant Global Morphisms and Eventual Criteria for Relative `Proj` |
| `Twist/Basic` | 24 | Unit Degree-Scaling on `Proj` and Invertible-Sheaf Twists of Graded Algebras |
| `Twist/Iso` | 11 | Canonical Relative `Proj` Twist Isomorphism |
| `Twist/Sections` | 22 | Local Trivialized Graded-Section Equivalences for Invertible-Sheaf Twists |
| `TwistPicard/Cocycle` | 7 | Čech Cocycle and Local Twisting-Sheaf Chart Comparisons for Relative `Proj` Twists |
| `TwistPicard/ProjectiveBundle` | 5 | Generation in Degree One and Projective Bundle Twist Invariance |
| `TwistingSheaf/Basic` | 24 | Invertible Twisting Sheaves, Picard Classes, and Tautological Evaluation on Relative `Proj` |
| `TwistingSheaf/Positivity` | 18 | Tautological Evaluation Epimorphisms, Global Generation, and Relative Ampleness |
| `TwistingSheaf/Pullback` | 12 | Pullback Isomorphisms of Twisting Sheaves on Relative `Proj` |
| `Veronese/Algebra` | 21 | Veronese Graded Algebras |
| `Veronese/Iso` | 17 | Canonical Veronese Isomorphisms of Relative `Proj` |
| `Veronese/Sections` | 12 | Veronese Graded Algebras: Graded Section-Ring Equivalences |

### Affine-Pair and Global Base Change of Relative Projective Spectra

`PaperLib.AlgebraicGeometry.RelativeProj.BaseChange.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/BaseChange/Basic.lean) · 23 public theorems · 10 definitions · 583 lines

For an arbitrary scheme morphism `f : Y ⟶ X` and an `ℕ`-graded quasi-coherent `𝒪_X`-algebra `A`, we establish affine-pair base change of graded sections over affine opens `V ≤ f ⁻¹ᵁ U`, deduce Cartesian chart squares for `Proj`, and glue them to the canonical first projection `relativeProjPullbackFst f A : Proj_Y(f^* A) ⟶ Proj_X(A)` and pullback isomorphism `relativeProjPullbackIso f A : Proj_Y(f^* A) ≅ Proj_X(A) ×_X Y`.

**Main declarations**

- `pullbackRestrictGradedSections`, `pullbackRestrictGradedSectionsGradedHom`, `algebraPullbackGradedSections`, `isBaseChange_pullbackRestrictGradedSections`, `isPushout_pullbackRestrictGradedSections`, `irrelevant_le_map_pullbackRestrictGradedSectionsGradedHom`, `isPullback_proj_pullbackRestrictGradedSections`: affine-pair base change of graded sections and Cartesian chart squares.
- `relativeProjPullbackFst`, `relativeProjCover_f_relativeProjPullbackFst`, `relativeProjPullbackFst_unique`, `relativeProjPullbackFst_toBase`, `isPullback_relativeProjPullbackFst`, `relativeProjPullbackIso`: global base-change morphism, Cartesian square, and canonical pullback isomorphism.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Symmetric-Algebra Base Change and Arithmetic Projective-Line Witnesses

`PaperLib.AlgebraicGeometry.RelativeProj.BaseChange.SymmetricAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/BaseChange/SymmetricAlgebra.lean) · 10 public theorems · 11 definitions · 511 lines

For an arbitrary scheme morphism `f : Y ⟶ X` and a quasi-coherent `𝒪_X`-module `F`, this module establishes the graded symmetric-algebra base-change isomorphism `f^* (Sym_{𝒪_X} F) ≅ Sym_{𝒪_Y}(f^* F)` and the resulting Cartesian square for relative projective bundles `Proj_Y(Sym_{𝒪_Y}(f^* F)) ≅ Proj_X(Sym_{𝒪_X} F) ×_X Y`. Specializing to the rank-two free sheaf `𝒪 ⊕ 𝒪` over `Spec ℚ ⟶ Spec ℤ` yields a non-vacuous arithmetic base-change witness identifying `ℙ¹_ℚ` with `ℙ¹_ℤ ×_{Spec ℤ} Spec ℚ`, with both total spaces nonempty and non-affine.

**Main declarations**

- `pullbackGradedSymmetricAlgebraIso`, `relativeProjGradedSymmetricAlgebraFst`, `relativeProjGradedSymmetricAlgebraFst_def`, `relativeProjGradedSymmetricAlgebraFst_toBase`, `isPullback_relativeProj_gradedSymmetricAlgebra`: base change of the graded symmetric algebra and its relative projective spectrum.
- `rankTwoFree`, `rankTwoFree_def`, `pullbackRankTwoFreeIso`, `relativeProjRankTwoFreeFst`, `relativeProjRankTwoFreeFst_def`, `relativeProjRankTwoFreeFst_toBase`, `isPullback_relativeProj_rankTwoFree`: rank-two free bundle and base change of its relative projective spectrum.
- `relativeProjRankTwoFreeSpecIso`, `nonempty_relativeProj_rankTwoFree_spec`, `not_isAffine_relativeProj_rankTwoFree_spec_field`, `not_isAffine_relativeProj_rankTwoFree_specInt`, `relativeProj_rankTwoFree_specInt_specRat_witness`: identification with `projectiveLine R`, non-emptiness, non-affineness, and arithmetic base-change witness over `Spec ℚ ⟶ Spec ℤ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Degree-Zero Algebra of an `ℕ`-Graded Commutative `𝒪_X`-Algebra

`PaperLib.AlgebraicGeometry.RelativeProj.DegreeZero.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/DegreeZero/Basic.lean) · 16 public theorems · 5 definitions · 264 lines

Let `X` be a scheme and let `A` be a commutative monoid object in `GradedObject ℕ X.Modules`, i.e. an `ℕ`-graded commutative `𝒪_X`-algebra. Its degree-zero component `A.X 0` inherits a canonical commutative `𝒪_X`-algebra structure `A.degreeZeroAlgebra` from the unit `𝒪_X ⟶ A.X 0` and the homogeneous multiplication `A.X 0 ⊗ A.X 0 ⟶ A.X 0`. On sections over any open `U ⊆ X`, inclusion into the degree-zero summand identifies `Γ(A.degreeZeroAlgebra.X, U)` as a `Γ(X, U)`-algebra with the degree-zero subalgebra `A.gradedSectionsGrading U 0` of `⨁ n, Γ(A.X n, U)`, compatibly with open restriction and with graded algebra morphisms.

**Main declarations**

- `CategoryTheory.CommMon.degreeZeroAlgebra`, `CategoryTheory.CommMon.degreeZeroAlgebraMap`, `CategoryTheory.CommMon.degreeZeroAlgebraFunctor`, `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.degreeZeroAlgebra`: extraction of the degree-zero commutative `𝒪_X`-algebra and its covariant functors on graded algebras and graded quasi-coherent algebras.
- `CategoryTheory.CommMon.degreeZeroSectionsAlgEquiv`: canonical `Γ(X, U)`-algebra equivalence `Γ(A.degreeZeroAlgebra.X, U) ≃ₐ[Γ(X, U)] A.gradedSectionsGrading U 0`, together with restriction and morphism naturality (`CategoryTheory.CommMon.degreeZeroSectionsAlgEquiv_restrictSections`, `CategoryTheory.CommMon.degreeZeroSectionsAlgEquiv_sectionsAlgHom`).

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Emptiness Characterizations and Separating Witnesses for Relative `Proj`

`PaperLib.AlgebraicGeometry.RelativeProj.DegreeZero.Emptiness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/DegreeZero/Emptiness.lean) · 10 public theorems · 4 definitions · 438 lines

Let `X` be a scheme and let `A` be an `ℕ`-graded commutative `𝒪_X`-algebra whose homogeneous components `A.X n` are quasi-coherent. This module characterizes emptiness of `A.relativeProj` by nilpotence of all positive-degree homogeneous sections over affine opens of `X` (equivalently `A(U)_+ ≤ √(0)` on every affine open `U`), deduces emptiness whenever `A.X n` is a zero `𝒪_X`-module for all `n > 0`, establishes `Proj_X(Sym_{𝒪_X}(𝒪_X)) ≅ X`, and exhibits separating emptiness/nonemptiness witnesses over nonempty schemes and `Spec (.of R)` for nontrivial commutative rings `R` (in particular `Spec (.of ℤ)`).

**Main declarations**

- `CategoryTheory.CommMon.isEmpty_relativeProj_iff_irrelevant_le_radical_bot`, `CategoryTheory.CommMon.isEmpty_relativeProj_iff_forall_isNilpotent`, `CategoryTheory.CommMon.isEmpty_relativeProj_of_isZero_pos`: emptiness characterizations and vanishing-positive-degree criterion for `Proj_X(A)`.
- In `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra`: `concentratedZero`, `concentratedZero_obj_X_zero`, `concentratedZero_obj_X_succ`, `isZero_concentratedZero_obj_X_of_pos`, `isEmpty_relativeProj_concentratedZero`: the degree-zero concentrated algebra `𝒪_X` and its empty relative `Proj`.
- In `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra`: `isIso_relativeProjToBase_gradedSymmetricAlgebra_unit`, `relativeProjGradedSymmetricAlgebraUnitIso`, `relativeProjGradedSymmetricAlgebraUnitIso_hom`, `nonempty_relativeProj_gradedSymmetricAlgebra_unit_of_nonempty`, `nonempty_relativeProj_gradedSymmetricAlgebra_unit_specInt`, `exists_isEmpty_and_nonempty_iso_relativeProj_spec`, `exists_isEmpty_and_nonempty_iso_relativeProj_specInt`: the isomorphism `Proj_X(Sym_{𝒪_X}(𝒪_X)) ≅ X` and separating emptiness/nonemptiness witnesses over nonempty bases, `Spec (.of R)`, and `Spec (.of ℤ)`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Degree-Zero Algebra Factorization and Graded Isomorphism Functoriality for Relative `Proj`

`PaperLib.AlgebraicGeometry.RelativeProj.DegreeZero.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/DegreeZero/Factorization.lean) · 31 public theorems · 6 definitions · 547 lines

When every homogeneous component `A.X n` of an `ℕ`-graded commutative `𝒪_X`-algebra `A` is quasi-coherent, the degree-zero projections `Proj (⨁ n, Γ(A.X n, U)) ⟶ Spec (A.gradedSectionsGrading U 0) ≅ Spec Γ(A.X 0, U)` glue across the small affine Zariski site of `X` into a unique scheme morphism `A.relativeProjToRelativeSpecZero : A.relativeProj ⟶ A.degreeZeroAlgebra.relativeSpec` factoring `A.relativeProjToBase` through `A.degreeZeroAlgebra.relativeSpecToBase`, with Cartesian affine-chart squares and contravariant naturality along graded algebra morphisms satisfying the irrelevant-ideal condition. In particular, every isomorphism `B ≅ A` of graded quasi-coherent `𝒪_X`-algebras satisfies the unradicalized irrelevant-ideal condition in both directions and induces a canonical scheme isomorphism `A.relativeProj ≅ B.relativeProj` over both `Spec_X(A_0) ≅ Spec_X(B_0)` and `X`.

**Main declarations**

- `CategoryTheory.CommMon.relativeProjToRelativeSpecZero`: canonical morphism `Proj_X(A) ⟶ Spec_X(A_0)` uniquely characterized on affine charts (`CategoryTheory.CommMon.relativeProjCover_f_relativeProjToRelativeSpecZero`, `CategoryTheory.CommMon.relativeProjToRelativeSpecZero_unique`), factoring `relativeProjToBase` (`CategoryTheory.CommMon.relativeProjToRelativeSpecZero_relativeSpecToBase`), forming Cartesian chart squares (`CategoryTheory.CommMon.isPullback_relativeProjCover_toRelativeSpecZero`), and natural in `A` (`CategoryTheory.CommMon.relativeProjMap_relativeProjToRelativeSpecZero`).
- `CategoryTheory.CommMon.irrelevant_le_map_of_isIso`, `CategoryTheory.CommMon.relativeProjIsoOfIso`, `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.objIsoOfIso`, `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.relativeProjIsoOfIso`: scheme isomorphisms of relative `Proj` induced by graded algebra isomorphisms, compatible with identities, inverses, compositions, `relativeProjToBase`, and `relativeProjToRelativeSpecZero`.

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Relative Domain of Definition and Partial Morphisms for Relative `Proj`

`PaperLib.AlgebraicGeometry.RelativeProj.PartialMap.Domain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/PartialMap/Domain.lean) · 13 public theorems · 6 definitions · 555 lines

An arbitrary morphism `φ : B ⟶ A` of `ℕ`-graded quasi-coherent `𝒪_X`-algebras need not satisfy the unradicalized ideal condition `A(U)_+ ≤ φ_U(B(U)_+) A(U)` on affine opens `U ⊆ X`. This module constructs the Zariski open **relative domain of definition** `relativeProjDomainOpen φ ⊆ Proj_X(A)` and the **partial relative projective morphism** `relativeProjPartialMap φ : (relativeProjDomainOpen φ).toScheme ⟶ Proj_X(B)` glued across affine opens `U ⊆ X`, together with its chart preimage identity, uniqueness, base compatibility, global-domain `iff` criterion, and bundled `GradedQuasicoherentAlgebra` API.

**Main declarations**

- `CategoryTheory.CommMon.relativeProjDomainOpen`, `CategoryTheory.CommMon.relativeProjDomainOpen_def`, `CategoryTheory.CommMon.relativeProjCover_f_preimage_relativeProjDomainOpen`, `CategoryTheory.CommMon.relativeProjDomainOpen_eq_top_iff`: relative domain of definition, chart preimage identity, and global-domain `iff` criterion.
- `CategoryTheory.CommMon.relativeProjDomainChart`, `CategoryTheory.CommMon.relativeProjDomainChart_def`, `CategoryTheory.CommMon.relativeProjDomainChart_ι`, `CategoryTheory.CommMon.isOpenImmersion_relativeProjDomainChart`, `CategoryTheory.CommMon.relativeProjDomainOpenCover`, `CategoryTheory.CommMon.relativeProjPartialMap`, `CategoryTheory.CommMon.relativeProjDomainChart_relativeProjPartialMap`, `CategoryTheory.CommMon.relativeProjPartialMap_unique`, `CategoryTheory.CommMon.relativeProjPartialMap_relativeProjToBase`: affine domain charts, open cover, partial relative projective morphism, uniqueness, and base compatibility.
- `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.relativeProjDomainOpen`, `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.relativeProjPartialMap`: `GradedQuasicoherentAlgebra` API.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Radical-Irrelevant Global Morphisms and Eventual Criteria for Relative `Proj`

`PaperLib.AlgebraicGeometry.RelativeProj.PartialMap.RadicalMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/PartialMap/RadicalMap.lean) · 20 public theorems · 4 definitions · 607 lines

Whenever a morphism `φ : B ⟶ A` of `ℕ`-graded quasi-coherent `𝒪_X`-algebras satisfies the radical-irrelevant condition `A(U)_+ ≤ √(φ_U(B(U)_+) A(U))` on every affine open `U ⊆ X`, this module constructs the global morphism `relativeProjMapOfIrrelevantLERadical φ hφ : Proj_X(A) ⟶ Proj_X(B)`, proves its compatibility with `X`, `Spec_X(A_0)`, `relativeProjPartialMap`, Cartesian chart squares, `CommMon.relativeProjMap`, identities, and composition, and establishes the eventual epimorphism closed-immersion criterion, the eventual isomorphism criterion (`relativeProjIsoOfEventuallyIsIso`), and the bundled `GradedQuasicoherentAlgebra` API.

**Main declarations**

- `CategoryTheory.CommMon.relativeProjFunctorMapOfIrrelevantLERadical`, `CategoryTheory.CommMon.relativeProjMapOfIrrelevantLERadical`, `CategoryTheory.CommMon.relativeProjMapOfIrrelevantLERadical_def`, `CategoryTheory.CommMon.isPullback_relativeProjMapOfIrrelevantLERadical`, `CategoryTheory.CommMon.relativeProjMapOfIrrelevantLERadical_eq_relativeProjMap`, `CategoryTheory.CommMon.relativeProjMapOfIrrelevantLERadical_id`, `CategoryTheory.CommMon.relativeProjMapOfIrrelevantLERadical_comp`: radical-irrelevant global morphism, Cartesian chart squares, and contravariant functoriality.
- `CategoryTheory.CommMon.irrelevant_le_radical_map_of_eventually_epi`, `CategoryTheory.CommMon.isClosedImmersion_relativeProjMapOfIrrelevantLERadical_of_eventually_epi`, `CategoryTheory.CommMon.irrelevant_le_radical_map_of_eventually_isIso`, `CategoryTheory.CommMon.isIso_relativeProjMapOfIrrelevantLERadical_of_eventually_isIso`, `CategoryTheory.CommMon.relativeProjIsoOfEventuallyIsIso`: eventual epimorphism closed-immersion and eventual isomorphism criteria.
- `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.relativeProjMapOfIrrelevantLERadical`: `GradedQuasicoherentAlgebra` API.

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Bosch 2022](https://doi.org/10.1007/978-1-4471-7523-0), *Algebraic Geometry and Commutative Algebra*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Unit Degree-Scaling on `Proj` and Invertible-Sheaf Twists of Graded Algebras

`PaperLib.AlgebraicGeometry.RelativeProj.Twist.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/Twist/Basic.lean) · 24 public theorems · 6 definitions · 509 lines

This module provides the foundational algebraic and sheaf-theoretic constructions underlying twist invariance for relative `Proj`:

1. **Unit degree-scaling on graded algebras and `Proj`**: for a unit $u \in R^\times$ and an $\mathbb{N}$-graded $R$-algebra $\mathcal{B}$, scaling degree $n$ by $u^n$ defines an $R$-algebra automorphism `GradedAlgebra.unitScaleAlgEquiv` and a graded ring endomorphism `GradedAlgebra.unitScaleGradedHom` fixing the irrelevant ideal and inducing the identity morphism on `Proj ℬ` (`AlgebraicGeometry.Proj.map_unitScaleGradedHom`).
2. **Hadamard tensor product and invertible-sheaf twist**: given a scheme $X$, graded quasicoherent $\mathcal{O}_X$-algebras $\mathcal{A}, \mathcal{B}$, and an invertible $\mathcal{O}_X$-module $\mathcal{L}$, we construct the degreewise (Hadamard) tensor product `hadamard A B` and the invertible-sheaf twist $\mathcal{A}_{(\mathcal{L})} = \mathcal{A} \odot \mathrm{Sym}_{\mathcal{O}_X}(\mathcal{L})$ (`twist A L`) together with the canonical component isomorphisms `twistComponentIso A L n : (twist A L).obj.X n ≅ A.obj.X n ⊗ (L.npow n).obj`.

**Main declarations**

- `GradedAlgebra.unitScaleAlgEquiv`, `GradedAlgebra.unitScaleAlgHom_unique`, `GradedAlgebra.unitScaleAlgEquiv_unique`, `GradedAlgebra.unitScaleGradedHom`, `GradedAlgebra.irrelevant_map_unitScaleGradedHom`: the $R$-algebra automorphism and graded ring endomorphism scaling degree $n$ by $u^n$ for a unit $u \in R^\times$.
- `AlgebraicGeometry.Proj.map_unitScaleGradedHom`, `AlgebraicGeometry.Proj.unitScaleAlgEquiv_ne_refl_and_map_eq_id_polynomialInt`: unit degree-scaling induces the identity morphism on `Proj`, together with a nontrivial witness on $\mathbb{Z}[X]$ for $u = -1$.
- `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.hadamard`, `hadamard_obj_X`, `one_hadamard`, `mul_hadamard`, `twist`, `twist_def`, `twist_obj_X`, `twistComponentIso`: the degreewise (Hadamard) tensor product and invertible-sheaf twist $\mathcal{A}_{(\mathcal{L})}$.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Canonical Relative `Proj` Twist Isomorphism

`PaperLib.AlgebraicGeometry.RelativeProj.Twist.Iso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/Twist/Iso.lean) · 11 public theorems · 6 definitions · 379 lines

Over any open subset $U \subseteq X$ trivializing an invertible $\mathcal{O}_X$-module $\mathcal{L}$ via a nowhere-vanishing section $e \in \Gamma(U, \mathcal{L})$, the graded section equivalence of `PaperLib.AlgebraicGeometry.RelativeProj.Twist.Sections` induces a local scheme isomorphism `projTwistSectionsIso : Proj ((A.twist L).obj.gradedSectionsGrading U) ≅` `Proj (A.obj.gradedSectionsGrading U)`. Because any two nowhere-vanishing sections over $U$ differ by a unique unit $u \in \Gamma(X, U)^\times$ and unit degree-scaling induces the identity on `Proj`, this local isomorphism is independent of the choice of trivializing section (`projTwistSectionsIso_congr`) and compatible with open restriction. Gluing across affine opens trivializing $\mathcal{L}$ yields the canonical $X$-scheme isomorphism `relativeProjTwistIso : (A.twist L).obj.relativeProj ≅ A.obj.relativeProj`.

**Main declarations**

- In `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra`:
- `projTwistSectionsIso`, `projTwistSectionsIso_def`, `projTwistSectionsIso_hom`, `existsUnique_units_smul_eq_of_nonvanishingLocus_eq`, `projTwistSectionsIso_congr`, `projTwistSectionsIso_hom_toSpecCoeff`: local trivialized `Proj` isomorphism, section independence, and compatibility with `Proj.toSpecCoeff`.
- `exists_affine_nonvanishing_mem`, `relativeProjTwistIso`, `relativeProjCover_f_relativeProjTwistIso_hom`, `relativeProjCover_f_relativeProjTwistIso_inv`, `relativeProjTwistIso_hom_unique`, `relativeProjTwistIso_hom_relativeProjToBase`, `relativeProjTwistIso_inv_relativeProjToBase`: canonical $X$-scheme isomorphism $\mathrm{Proj}_X(\mathcal{A}_{(\mathcal{L})}) \cong \mathrm{Proj}_X(\mathcal{A})$, chart restrictions, uniqueness, and compatibility with `relativeProjToBase`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Local Trivialized Graded-Section Equivalences for Invertible-Sheaf Twists

`PaperLib.AlgebraicGeometry.RelativeProj.Twist.Sections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/Twist/Sections.lean) · 22 public theorems · 6 definitions · 715 lines

Over any open subset $U \subseteq X$ on which an invertible $\mathcal{O}_X$-module $\mathcal{L}$ admits a nowhere-vanishing section $e \in \Gamma(U, \mathcal{L})$ (i.e., `L.obj.nonvanishingLocus e = U`), tensoring degree $n$ with the $n$-th symmetric power $e^n$ defines a $\Gamma(X, U)$-algebra isomorphism `twistSectionsAlgEquiv : ⨁ n, Γ(A_n, U) ≃ₐ[Γ(X, U)] ⨁ n, Γ((A_{(L)})_n, U)` and inverse graded ring homomorphisms `twistSectionsGradedHom` and `twistSectionsGradedHomInv`. We prove that `twistSectionsGradedHom` carries the irrelevant ideal onto the irrelevant ideal, is natural with respect to open restriction, and transforms under unit rescaling $e \mapsto u \cdot e$ by precomposition with `GradedAlgebra.unitScaleGradedHom`.

**Main declarations**

- In `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra`:
- `bijective_sectionsFunctor_μ_of_nonvanishingLocus_eq`: tensoring sections over `U` with a nowhere-vanishing section of an invertible sheaf is bijective.
- `powDegreeOneSection`, `of_powDegreeOneSection`, `nonvanishingLocus_powDegreeOneSection`, `powDegreeOneSection_zero`, `powDegreeOneSection_mul`, `powDegreeOneSection_restrict`: degree-$n$ symmetric powers of a local section of `L`.
- `twistSectionsComponentLinearMap`, `twistSectionsAlgHom`, `twistSectionsAlgEquiv`, `twistSectionsGradedHom`, `twistSectionsGradedHomInv`, `irrelevant_le_map_twistSectionsGradedHom`, `restrictGradedSections_comp_twistSectionsGradedHom`, `twistSectionsGradedHom_units_smul`: local trivialized graded section homomorphisms, equivalences, restriction naturality, and unit-scaling covariance.

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Bosch 2022](https://doi.org/10.1007/978-1-4471-7523-0), *Algebraic Geometry and Commutative Algebra*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Čech Cocycle and Local Twisting-Sheaf Chart Comparisons for Relative `Proj` Twists

`PaperLib.AlgebraicGeometry.RelativeProj.TwistPicard.Cocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/TwistPicard/Cocycle.lean) · 7 public theorems · 0 definitions · 682 lines

This module provides the Čech `1`-cocycle infrastructure and local twisting-sheaf comparison lemmas needed to compute the Picard shift of $\mathcal{O}_{\mathrm{Proj}_X(\mathcal{A}_{(\mathcal{L})})}(1)$ under the canonical twist isomorphism $\tau_{\mathcal{A}, \mathcal{L}} : \mathrm{Proj}_X(\mathcal{A}_{(\mathcal{L})}) \cong \mathrm{Proj}_X(\mathcal{A})$:

- Given a cover $W : \iota \to Y.\mathrm{Opens}$ trivializing an invertible sheaf $\mathcal{M}$ by nowhere-vanishing sections $s_i$, we extract a multiplicative Čech $1$-cocycle $g$ (`exists_unitOneCocycle_of_localBasis`) and identify $[\mathcal{M}] = [\mathcal{L}_g]$ in $\mathrm{Pic}(Y)$ (`lineBundleClass_eq_gluedInvertibleSheaf`).
- For a graded quasi-coherent algebra $B$ generated in degree one and a degree-$1$ section $a \in \Gamma(B_1, U)$, the induced section of $\mathcal{O}_{\mathrm{Proj}_X(B)}(1)$ over $D_+(a)$ has nonvanishing locus $D_+(a)$ (`nonvanishingLocus_res_relativeProjToTwistingSheaf`), giving cancellation for scalar multiplication (`eq_of_smul_res_relativeProjToTwistingSheaf`).
- We compare pulled-back cocycle transition units with `f.appLE` (`cocycle_pullbackSectionsLE_eq_appLE`), compute degree-$1$ twist section transitions under unit rescaling (`twist_sections_degOne_eq`), and transfer scalar-multiplication identities for $\mathcal{O}(1)$ across chartwise graded homomorphisms (`section_smul_eq_of_chart_gradedHom`).

**Main declarations**

- In `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra`:
- `lineBundleClass_eq_gluedInvertibleSheaf`: identifies the Picard class of an invertible sheaf with local basis sections and transition cocycle `g` with `gluedInvertibleSheaf W hW g`.
- `exists_unitOneCocycle_of_localBasis`: extracts a multiplicative Čech `1`-cocycle from local nowhere-vanishing basis sections of an invertible sheaf.
- `nonvanishingLocus_res_relativeProjToTwistingSheaf`: computes the nonvanishing locus of the tautological degree-$1$ section of `B.relativeProjTwistingSheaf 1` over `D_+(a)`.
- `eq_of_smul_res_relativeProjToTwistingSheaf`: cancellation for scalar multiplication on the restricted tautological degree-$1$ section of `B.relativeProjTwistingSheaf 1`.
- `cocycle_pullbackSectionsLE_eq_appLE`: identifies a cocycle unit for pulled-back local basis sections with the ring-map image `f.appLE U O' hO'U v` of the downstairs transition scalar.
- `twist_sections_degOne_eq`: relates restricted degree-$1$ twisted sections on an overlap to the chartwise graded homomorphism `twistSectionsGradedHom` and the rescaling unit `v`.
- `section_smul_eq_of_chart_gradedHom`: transports a twisting-sheaf scalar-multiplication relation across a scheme morphism induced chartwise by a graded ring homomorphism `θ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Generation in Degree One and Projective Bundle Twist Invariance

`PaperLib.AlgebraicGeometry.RelativeProj.TwistPicard.ProjectiveBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/TwistPicard/ProjectiveBundle.lean) · 5 public theorems · 5 definitions · 458 lines

Continuing `PaperLib.AlgebraicGeometry.RelativeProj.Twist`, this module proves that twisting a graded quasicoherent $\mathcal{O}_X$-algebra $\mathcal{A}$ by an invertible sheaf $\mathcal{L}$ preserves generation in degree one, identifies the symmetric algebra of $\mathcal{E} \otimes_{\mathcal{O}_X} \mathcal{L}$ with the twist of $\mathrm{Sym}_{\mathcal{O}_X}(\mathcal{E})$, and deduces the canonical $X$-scheme isomorphism $\mathbb{P}_X(\mathcal{E} \otimes_{\mathcal{O}_X} \mathcal{L}) \cong \mathbb{P}_X(\mathcal{E})$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.isGeneratedInDegreeOne_twist_iff`: $\mathcal{A}_{(\mathcal{L})}$ is generated in degree one if and only if $\mathcal{A}$ is.
- `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.gradedSymmetricAlgebraTwistHom`, `gradedSymmetricAlgebraTwistIso`, `gradedSymmetricAlgebraTwistIso_hom`: canonical graded algebra isomorphism $\mathrm{Sym}_{\mathcal{O}_X}(\mathcal{E} \otimes \mathcal{L}) \cong (\mathrm{Sym}_{\mathcal{O}_X}(\mathcal{E}))_{(\mathcal{L})}$.
- `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.projectiveBundleTwistIso`, `projectiveBundleTwistIso_def`, `projectiveBundleTwistIso_hom_toBase`, `projectiveBundleTwistIso_inv_toBase`: canonical $X$-scheme isomorphism $\mathbb{P}_X(\mathcal{E} \otimes \mathcal{L}) \cong \mathbb{P}_X(\mathcal{E})$.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*


### Invertible Twisting Sheaves, Picard Classes, and Tautological Evaluation on Relative `Proj`

`PaperLib.AlgebraicGeometry.RelativeProj.TwistingSheaf.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/TwistingSheaf/Basic.lean) · 24 public theorems · 5 definitions · 310 lines

For a graded quasi-coherent algebra `A` on a scheme `X`, this module packages the twisting sheaves `𝒪_{Proj_X(A)}(n)` on `A.relativeProj` as bundled invertible sheaves and Picard classes, and constructs the tautological evaluation morphisms `p_A^* A_j ⟶ 𝒪_{Proj_X(A)}(n)`:

- When the degree-one standard opens `D_+(a)` (`a ∈ Γ(A₁, U)`) cover `Proj(⨁ k, Γ(A_k, U))` over every affine open `U ⊆ X` — and in particular whenever `A` is generated in degree one — `CategoryTheory.CommMon.relativeProjTwistingInvertibleSheafOfISup`, `CategoryTheory.CommMon.relativeProjTwistingInvertibleSheaf`, `CategoryTheory.CommMon.relativeProjTwistingClassOfISup`, and `CategoryTheory.CommMon.relativeProjTwistingClass` package `𝒪_{Proj_X(A)}(n)` as an invertible sheaf and a Picard class in `Pic(Proj_X(A))`, satisfying `[𝒪(n)] = [𝒪(1)] ^ n` and the resulting zero, addition, negation, and subtraction laws.
- For `j : ℕ` and `n : ℤ` with `(j : ℤ) = n`, `CategoryTheory.CommMon.pullbackToRelativeProjTwistingSheaf` defines the tautological evaluation morphism `p_A^* A_j ⟶ 𝒪_{Proj_X(A)}(n)` adjoint to `A_j ⟶ (p_A)_* 𝒪_{Proj_X(A)}(n)`.

**Main declarations**

- `CategoryTheory.CommMon.relativeProjTwistingInvertibleSheafOfISup`, `CategoryTheory.CommMon.relativeProjTwistingClassOfISup`, `CategoryTheory.CommMon.relativeProjTwistingInvertibleSheaf`, `CategoryTheory.CommMon.relativeProjTwistingClass`: bundled invertible twisting sheaves and Picard classes on `A.relativeProj`, with their `zpow`, zero, one, addition, negation, and subtraction laws.
- `CategoryTheory.CommMon.pullbackToRelativeProjTwistingSheaf`: tautological evaluation morphism `p_A^* A_j ⟶ 𝒪_{Proj_X(A)}(n)` for `(j : ℤ) = n`, together with its adjunction characterization and affine-chart formula on pulled-back sections.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*


### Tautological Evaluation Epimorphisms, Global Generation, and Relative Ampleness

`PaperLib.AlgebraicGeometry.RelativeProj.TwistingSheaf.Positivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/TwistingSheaf/Positivity.lean) · 18 public theorems · 7 definitions · 586 lines

For a graded quasi-coherent algebra `A` on a scheme `X`, this module establishes the universal tautological evaluation epimorphisms and the affine-local global generation and ampleness of the twisting sheaves `𝒪_{Proj_X(A)}(n)` on `A.relativeProj`:

- The tautological evaluation `p_A^* A_1 ⟶ 𝒪_{Proj_X(A)}(1)` is an epimorphism whenever degree-one standard opens cover every chart of `A`, and `p_A^* A_j ⟶ 𝒪_{Proj_X(A)}(n)` is an epimorphism for all `j > 0` with `(j : ℤ) = n` when `A` is generated in degree one.
- When `A` is generated in degree one, `𝒪_{Proj_X(A)}(n)` (`n : ℕ`) is globally generated on every affine-base preimage `p_A⁻¹(U)` (and globally on `Proj_X(A)` when `X` is affine). If moreover `⨁ k, Γ(A_k, U)` is finitely generated over `Γ(A₀, U)` on every affine open `U`, then `[𝒪_{Proj_X(A)}(n)]` (`n > 0`) is ample on `p_A⁻¹(U)` (and globally when `X` is affine).
- Over `Spec ℚ` for the rank-two trivial symmetric algebra (`Proj_X(A) ≅ ℙ¹_ℚ`), the twists `n = 1`, `0`, `-1` sharply separate global generation and ampleness.

**Main declarations**

- `CategoryTheory.CommMon.relChartOpen`, `CategoryTheory.CommMon.relChartSection`, `CategoryTheory.CommMon.relChartRes`: affine-chart restriction helpers for sections of `𝒪_{Proj_X(A)}(n)` and regular functions on `Proj_X(A)`.
- `AlgebraicGeometry.Proj.toTwistingSheaf_pow_eq_chartGenerator`, `AlgebraicGeometry.Proj.smul_toTwistingSheaf_eq_of_chartSectionsLinearEquiv_symm`: affine-chart identification of degree-`j` power sections with chart basis generators.
- `CategoryTheory.CommMon.epi_pullbackToRelativeProjTwistingSheaf_one_of_iSup_eq_top`, `CategoryTheory.CommMon.epi_pullbackToRelativeProjTwistingSheaf_of_pos`: universal tautological evaluation epimorphisms.
- `CategoryTheory.CommMon.isGloballyGenerated_restrict_relativeProjTwistingInvertibleSheaf`, `CategoryTheory.CommMon.isGloballyGenerated_relativeProjTwistingInvertibleSheaf`, `CategoryTheory.CommMon.isAmple_pullback_preimage_relativeProjTwistingClass`, `CategoryTheory.CommMon.isAmple_relativeProjTwistingClass`: affine-local and affine-base global generation and ampleness of twisting sheaves.
- `CategoryTheory.CommMon.isGloballyGenerated_and_isAmple_specRatRankTwo_one`, `CategoryTheory.CommMon.isGloballyGenerated_and_not_isAmple_specRatRankTwo_zero`, `CategoryTheory.CommMon.not_isGloballyGenerated_and_not_isAmple_specRatRankTwo_neg_one`, `CategoryTheory.CommMon.positivity_trichotomy_specRatRankTwo`: three-way separating positivity witness over `Spec ℚ`.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Pullback Isomorphisms of Twisting Sheaves on Relative `Proj`

`PaperLib.AlgebraicGeometry.RelativeProj.TwistingSheaf.Pullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/TwistingSheaf/Pullback.lean) · 12 public theorems · 4 definitions · 548 lines

For a morphism `φ : B ⟶ A` of graded quasi-coherent algebras on a scheme `X` whose affine sections carry the irrelevant ideal of `A` into the extension of that of `B`, this module proves the functorial pullback isomorphism and Picard-class identity for twisting sheaves along `g = Proj_X(φ) : Proj_X(A) ⟶ Proj_X(B)`:

- Whenever the degree-one standard opens `D_+(b)` (`b ∈ Γ(B₁, U)`) cover `Proj(⨁ k, Γ(B_k, U))` over every affine open `U ⊆ X` — and in particular whenever `B` is generated in degree one — the canonical comparison morphism `g^* 𝒪_{Proj_X(B)}(n) ⟶ 𝒪_{Proj_X(A)}(n)` is an isomorphism for every `n : ℤ` (`CategoryTheory.CommMon.isIso_relativeProjTwistingSheafMap_of_iSup_eq_top`, `CategoryTheory.CommMon.isIso_relativeProjTwistingSheafMap`, `CategoryTheory.CommMon.relativeProjTwistingSheafIsoOfISup`, `CategoryTheory.CommMon.relativeProjTwistingSheafIso`), inducing `g^* [𝒪_{Proj_X(B)}(n)] = [𝒪_{Proj_X(A)}(n)]` in `Pic(Proj_X(A))`.
- Specializing to the canonical morphism `Sym_{𝒪_X}(A₁) ⟶ A` when `A` is generated in degree one identifies `𝒪_{Proj_X(A)}(n)` and its Picard class with the pullback of `𝒪_{ℙ_X(A₁)}(n)` along the closed immersion `Proj_X(A) ↪ ℙ_X(A₁)`.

**Main declarations**

- `CategoryTheory.CommMon.isIso_relativeProjTwistingSheafMap_of_iSup_eq_top`, `CategoryTheory.CommMon.isIso_relativeProjTwistingSheafMap`, `CategoryTheory.CommMon.relativeProjTwistingSheafIsoOfISup`, `CategoryTheory.CommMon.relativeProjTwistingSheafIso`, `CategoryTheory.CommMon.pullback_relativeProjMap_relativeProjTwistingClass_of_iSup_eq_top`, `CategoryTheory.CommMon.pullback_relativeProjMap_relativeProjTwistingClass`: functorial pullback isomorphisms and Picard identities along `Proj_X(φ)`.
- In `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra`: `isIso_relativeProjTwistingSheafMap_gradedSymmetricAlgebraLift`, `pullbackGradedSymmetricAlgebraLiftTwistingSheafIso`, and `pullback_relativeProjMap_gradedSymmetricAlgebraLift_twistingClass` for the pullback of `𝒪_{ℙ_X(A₁)}(n)` along `Proj_X(A) ↪ ℙ_X(A₁)`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Veronese Graded Algebras

`PaperLib.AlgebraicGeometry.RelativeProj.Veronese.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/Veronese/Algebra.lean) · 21 public theorems · 11 definitions · 432 lines

For a scheme `X`, an `ℕ`-graded commutative `𝒪_X`-algebra `A`, and `d : ℕ`, this module constructs the `d`-th Veronese graded algebra `A.veronese d` with components `(A.veronese d).X n = A.X (n * d)` as endofunctors on `CommMon (GradedObject ℕ X.Modules)` and `GradedQuasicoherentAlgebra X`, together with the coherence natural isomorphisms `A^{(1)} ≅ A` and `(A^{(d)})^{(e)} ≅ A^{(d * e)}`.

**Main declarations**

- `CategoryTheory.CommMon.veronese`, `veroneseMap`, `veroneseFunctor`, `veroneseOneIso`, `veroneseMulIso`, `veroneseOneNatIso`, `veroneseMulNatIso`: the `d`-th Veronese graded `𝒪_X`-algebra endofunctor and its unit and composition coherence isomorphisms.
- `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.veroneseFunctor`, `veroneseOneNatIso`, `veroneseMulNatIso`: restriction of the Veronese endofunctor and coherence isomorphisms to graded quasi-coherent `𝒪_X`-algebras.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Canonical Veronese Isomorphisms of Relative `Proj`

`PaperLib.AlgebraicGeometry.RelativeProj.Veronese.Iso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/Veronese/Iso.lean) · 17 public theorems · 6 definitions · 779 lines

When every homogeneous component `A.X n` of an `ℕ`-graded commutative `𝒪_X`-algebra `A` is quasi-coherent and `[NeZero d]` (`d ≥ 1`), gluing the affine chart Veronese isomorphisms `relativeProjVeroneseChartIso A d U : Proj ((A.veronese d)(U)) ≅ Proj (A(U))` yields a unique scheme isomorphism `A.relativeProjVeroneseIso d : Proj_X(A^{(d)}) ≅ Proj_X(A)` compatible with `relativeProjToBase`, `relativeProjToRelativeSpecZero` (via `degreeZeroAlgebraVeroneseIso`), and graded algebra morphisms satisfying the irrelevant-ideal condition on affine opens.

**Main declarations**

- `CategoryTheory.CommMon.irrelevant_veronese_le_map`: stability of the irrelevant-ideal condition under passing to the `d`-th Veronese algebra (`[NeZero d]`).
- `CategoryTheory.CommMon.relativeProjVeroneseChartIso`, `relativeProjVeroneseChartIso_def`, `relativeProjVeroneseChartIso_hom_toSpecCoeff`: affine-chart Veronese scheme isomorphisms and compatibility with `Proj.toSpecCoeff`.
- `CategoryTheory.CommMon.relativeProjVeroneseFunctorIso`, `relativeProjVeroneseIso`, `relativeProjCover_f_relativeProjVeroneseIso_hom`, `relativeProjCover_f_relativeProjVeroneseIso_inv`, `relativeProjVeroneseIso_hom_unique`: gluing the chart isomorphisms into the unique canonical Veronese isomorphism `Proj_X(A^{(d)}) ≅ Proj_X(A)`.
- `CategoryTheory.CommMon.relativeProjVeroneseIso_hom_relativeProjToBase`, `relativeProjVeroneseIso_inv_relativeProjToBase`, `degreeZeroAlgebraVeroneseIso`, `relativeProjVeroneseIso_hom_relativeProjToRelativeSpecZero`, `relativeProjMap_veroneseMap_relativeProjVeroneseIso_hom`: compatibility with `relativeProjToBase`, `relativeProjToRelativeSpecZero`, and contravariant naturality along graded algebra morphisms.
- `TauCeti.AlgebraicGeometry.GradedQuasicoherentAlgebra.relativeProjVeroneseIso`, `relativeProjVeroneseIso_hom_relativeProjToBase`, `relativeProjVeroneseIso_inv_relativeProjToBase`: bundled Veronese isomorphism on `GradedQuasicoherentAlgebra X`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Veronese Graded Algebras: Graded Section-Ring Equivalences

`PaperLib.AlgebraicGeometry.RelativeProj.Veronese.Sections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RelativeProj/Veronese/Sections.lean) · 12 public theorems · 9 definitions · 438 lines

For a scheme `X`, an `ℕ`-graded commutative `𝒪_X`-algebra `A`, `d : ℕ`, and an open `U ⊆ X`, this module constructs the canonical degree-wise `Γ(X, U)`-linear identification `Γ((A.veronese d).X n, U) ≃ₗ[Γ(X, U)] Γ(A.X (n * d), U)`, the canonical `Γ(X, U)`-algebra homomorphism `(A.veronese d)(U) →ₐ[Γ(X, U)] A(U)^{(d)}` into the reindexed `d`-th Veronese subalgebra, its compatibility with open restriction and graded algebra morphisms, and for `[NeZero d]` (`d ≥ 1`) the canonical graded isomorphism `(A.veronese d)(U) ≃ₐ[Γ(X, U)] A(U)^{(d)}` together with the corresponding graded ring homomorphisms into `veroneseSubmodule` and `veroneseGrade`.

**Main declarations**

- `CategoryTheory.CommMon.veroneseSectionCast`: degree-wise `Γ(X, U)`-linear equivalence `Γ((A.veronese d).X n, U) ≃ₗ[Γ(X, U)] Γ(A.X (n * d), U)`.
- `CategoryTheory.CommMon.veroneseSectionsToSubalgebra`, `veroneseSectionsAlgEquiv`: the canonical `Γ(X, U)`-algebra homomorphism `(A.veronese d)(U) →ₐ[Γ(X, U)] A(U)^{(d)}` and, for `[NeZero d]`, its `Γ(X, U)`-algebra equivalence.
- `CategoryTheory.CommMon.veroneseSectionsToSubalgebra_restrictGradedSections`, `veroneseSectionsToSubalgebra_gradedSectionsMap`: compatibility with open restriction and graded algebra morphisms.
- `CategoryTheory.CommMon.veroneseSectionsSubmoduleGradedHom`, `veroneseSectionsSubmoduleGradedHomInv`, `veroneseSectionsGradedHom`, `veroneseSectionsGradedHomInv`, `veroneseSectionsGradedHom_leftInv`, `veroneseSectionsGradedHom_rightInv`: mutually inverse graded ring homomorphisms between `(A.veronese d).gradedSectionsGrading U` and `veroneseSubmodule` / `veroneseGrade`.

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Bosch 2022](https://doi.org/10.1007/978-1-4471-7523-0), *Algebraic Geometry and Commutative Algebra*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


