# Superalgebra

Area `PaperLib.Algebra.Superalgebra` of DeepMind's PaperLib: 40 modules, 2,499 public theorems, 533 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AugmentationExistence` | 19 | Augmentation Existence for Finitely Filtered Semi-Free Super-CDGAs |
| `AutomorphismDuality` | 39 | Superalgebra Automorphism Duality, Exterior Anticommutation Extensions, and Infinite-Rank Centers |
| `Basic` | 67 | Basic Structure Theory of Superspaces, Parity Involutions, and Internal Hom Gradings |
| `BolSuperalgebra` | 40 | Supertriple Systems, Lie Supertriple Systems, and Bol Superalgebras |
| `CategoricalSupergeometry/Berezinian` | 98 | Even Block Supermatrices, Schur Complements, and the Berezinian |
| `CategoricalSupergeometry/FunctorOfPoints` | 69 | Supercommutative Algebra Categories, Super-Tensor Coproducts, and the Functor of Points |
| `CategoricalSupergeometry/KoszulBraiding` | 43 | Bicharacter-Twisted Graded Braidings and Koszul Superobjects |
| `CategoricalSupergeometry/SuperTensorProduct` | 59 | Koszul Super-Tensor Products, Purely Even Morphism Bridges, and Odd Coordinate Lifts |
| `CategoricalSupergeometry/Supertrace` | 122 | Categorical and Linear Supertraces and Superdimensions |
| `ColorAlgebraTwist` | 33 | Color Opposites, Color Commutators, and Scheunert Twisting of Graded Algebras |
| `CommutationFactor` | 130 | Commutation Factors on Abelian Groups |
| `ConformalSuperalgebra/Basic` | 30 | Basic Properties, Functoriality, Reflection Identities, and Conformal Supercommutators |
| `ConformalSuperalgebra/Constructions` | 50 | Current, Direct-Sum, Free Rank-`1`, Rank-`(1+1)`, Virasoro, and Neveu–Schwarz Conformal Algebras |
| `ConformalSuperalgebra/Defs` | 155 | Conformal Polynomial Calculus, Conformal Superalgebras, Varieties, and Derivations |
| `Defs` | 59 | Foundational Superlinear and Superalgebra Definitions |
| `EvenEndomorphism` | 51 | Parity-Zero Endomorphisms and Left Multiplication on Superalgebras |
| `Exterior` | 50 | Exterior Superalgebras, Odd Interior Contractions, and Low-Rank Grassmann Models |
| `GrassmannConjecture` | 42 | Homogeneous Grassmann Gradings and the Grassmann Grading Conjecture |
| `Hom` | 46 | Homogeneous Superalgebra Morphisms, Body Functoriality, and Graded Units |
| `HomogeneousIdeal` | 74 | Maximal Homogeneous Ideals, Graded-Local Rings, and Body-Ideal Correspondence |
| `Involution` | 103 | Superinvolutions, Graded Involutions, and Four-Subspace Decompositions |
| `JordanKantor` | 75 | Grassmann Envelopes, Jordan Superalgebras, and Kantor's Double Construction |
| `LeftSymmetric` | 75 | Left-Symmetric, Novikov, and Balinsky–Novikov Superalgebras |
| `Local` | 34 | Structure and Characterizations of Supercommutative Local Superalgebras |
| `NilpotentBinomial` | 39 | Nilpotent Binomial Series, Laurent Superpowers, and Grassmann Pair Sums |
| `OddDual` | 58 | Functorial Odd Dual Extensions and Superconformal Coadjoint Calculus |
| `SemiAlternative/Basic` | 35 | Semi-Alternative, Assosymmetric, Perm, and Lie-Admissible Superalgebras |
| `SemiAlternative/Cocycle` | 78 | Even Equivalences, Superalgebra Transport, and Semi-Alternative Cocycles |
| `SemiAlternative/Operators` | 75 | Super-Symmetry, Supercommutators, Jordan Superproducts, and Graded Sagle Identity |
| `SemiAlternative/Witnesses` | 17 | Separation, Non-Vacuity, and Characteristic-`3` Sharpness Witnesses |
| `SquareZero` | 59 | Square-Zero Superalgebras, Dual Grassmann Isomorphism, and Sharpness Witnesses |
| `SuperCDGA` | 89 | Supercommutative Differential Graded Algebras, Semi-Free Models, and Augmentations |
| `Supercommutative` | 43 | Supercommutative Algebras, the Body Ideal, and the Reduced Prime Spectrum |
| `Supercommutator` | 50 | Supercommutators, Endomorphism Lie Superalgebras, and Superderivations |
| `Supermatrix/Basic` | 84 | Rectangular Supermatrices, Supertrace Cyclicity, and Parity-Flip Symmetry |
| `Supermatrix/BerezinIntegral` | 77 | Berezin Integration, Grassmann Exponentials, and Smooth Berezin Taylor Calculus |
| `Supermatrix/Conjugation` | 82 | Berezin Second-Kind Graded Involution, Complex Grassmann Algebra, and Supermatrix Adjoints |
| `Supermatrix/GrassmannFourier` | 18 | Physics-Convention Bosonic Fourier Transform and Grassmann Dirac Kernel |
| `Supermatrix/GrassmannSuperfunction` | 98 | Schwartz Grassmann Superfunctions, Berezin-Lebesgue Integration, and Nilpotent Taylor Shifts |
| `Supermatrix/HolomorphicSuperfunction` | 34 | Holomorphic Berezin Superfunctions and Functorial Grassmann Evaluation |

### Augmentation Existence for Finitely Filtered Semi-Free Super-CDGAs

`PaperLib.Algebra.Superalgebra.AugmentationExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/AugmentationExistence.lean) · 19 public theorems · 4 definitions · 674 lines

This module establishes the augmentation existence criterion for finitely filtered `ZMod 2`-graded semi-free supercommutative differential graded algebras over uncountable algebraically closed fields of characteristic `≠ 2` (in particular `ℂ`), proved unconditionally under standard Lean axioms.

**Main definitions**

- `Superalgebra.finsuppComapLinear`: precomposition `(ι₁' →₀ R) →ₗ[R] (ι₁ →₀ R)` along an injective odd-generator map.
- `Superalgebra.semiFreeRetract`: canonical `R`-algebra retraction of `semiFreeMap f₀ f₁` for injective generator maps `f₀, f₁`.
- `Superalgebra.restrictSemiFreeDiff`: pullback of a linear endomorphism along injective generator maps `f₀, f₁`.

**Main results**

- `Superalgebra.semiFreeRetract_comp_semiFreeMap`, `Superalgebra.semiFreeMap_injective`, `Superalgebra.semiFreeMap_mem_iff`: retraction, injectivity, and grading reflection of `semiFreeMap` for injective generator maps.
- `Superalgebra.mem_range_semiFreeMap_of_generators`, `Superalgebra.mem_range_semiFreeMap_of_shift_generators`: generator criteria for `d`-stability of the image of `semiFreeMap` and of ascending filtration stages.
- `Superalgebra.restrictSemiFreeDiff_spec`, `Superalgebra.isSuperDGAlgebra_restrictSemiFreeDiff`: intertwining and inheritance of `IsSuperDGAlgebra` for restricted stage differentials.
- `Superalgebra.exists_isSuperAugmentation_iff_one_notMem_range_of_stageDiff`, `Superalgebra.exists_isSuperAugmentation_iff_nontrivial_superCohomology_of_stageDiff`, `Superalgebra.exists_isSuperAugmentation_iff_nontrivial_superCohomology_filtered`, `Superalgebra.tfae_semiFree_augmentation_filtered`, `Superalgebra.exists_isSuperAugmentation_iff_nontrivial_superCohomology_of_shift_filtered`: augmentation existence criteria for finitely filtered semi-free super-CDGAs over uncountable algebraically closed fields with `Invertible (2 : K)`.
- `Superalgebra.exists_isSuperAugmentation_iff_nontrivial_superCohomology_complex`, `Superalgebra.exists_isSuperAugmentation_iff_nontrivial_superCohomology_complex_of_shift`: specializations to `K = ℂ`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*


### Superalgebra Automorphism Duality, Exterior Anticommutation Extensions, and Infinite-Rank Centers

`PaperLib.Algebra.Superalgebra.AutomorphismDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/AutomorphismDuality.lean) · 39 public theorems · 6 definitions · 810 lines

This module establishes three foundational results connecting `ZMod 2`-gradings, parity involutions, and exterior algebras, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Superalgebra–automorphism duality when `2` is invertible**: every involutive `R`-algebra automorphism `φ : A ≃ₐ[R] A` equips `A` with an internal `R`-superalgebra structure `gradedAlgebraInvolutionGrading hφ` on its `±1`-eigenspace grading `involutionGrading`, mutually inverse to `parityInvolutionAlgEquiv`; `φ`-equivariant `R`-algebra isomorphisms upgrade to graded algebra equivalences (`gradedAlgEquivOfConj`), graded algebra equivalences intertwine parity involutions (`conj_of_gradedAlgEquiv`), and `ZMod 2`-homogeneous submodules are characterized by `W = (W ⊓ ℳ 0) ⊔ (W ⊓ ℳ 1)` (`isHomogeneous_submodule_iff_sup_inf`, `isHomogeneous_gradedAlgebra_iff_sup_inf`).
2. **Exterior algebra anticommutation extensions and basis-bijection automorphisms**: when `2` is invertible, any family `f : ι → A` of pairwise anticommuting elements (`f i * f j + f j * f i = 0`) indexed by a basis `b : Module.Basis ι R M` extends uniquely to an `R`-algebra homomorphism `ExteriorAlgebra.liftOfAntiComm`, and the canonical sorted basis extension `ExteriorAlgebra.linearExtendOfBasis` is an `R`-algebra homomorphism if and only if `f` pairwise anticommutes (`ExteriorAlgebra.isAlgHom_linearExtendOfBasis_iff`, `ExteriorAlgebra.mul_linearExtendOfBasis_iff`). Any basis bijection `e : ι ≃ ι'` induces algebra and graded superalgebra equivalences `ExteriorAlgebra.mapBasisEquiv` and `ExteriorAlgebra.gradedMapBasisEquiv`.
3. **Center of an infinite-rank exterior algebra**: when `2` is invertible and `M` admits an infinite basis `b : Module.Basis ι R M`, the center of `ExteriorAlgebra R M` coincides exactly with its even subalgebra `CliffordAlgebra.evenOdd (0 : QuadraticForm R M) 0` (`ExteriorAlgebra.mem_center_iff_mem_evenOdd_zero_of_infinite`, `ExteriorAlgebra.center_eq_even_of_infinite`), specialized to `ExteriorAlgebra ℚ (ℕ →₀ ℚ)` and contrasted with the nonzero central odd volume element on `ExteriorAlgebra ℚ (Fin 3 → ℚ)` showing `[Infinite ι]` is sharp.

**Main definitions**

- `Superalgebra.gradedAlgebraInvolutionGrading`: `GradedAlgebra` instance on `involutionGrading` for an involutive `R`-algebra automorphism when `2` is invertible.
- `Superalgebra.gradedAlgEquivOfConj`: graded `R`-algebra equivalence induced by an involution- intertwining `R`-algebra isomorphism.
- `ExteriorAlgebra.liftOfAntiComm`: algebra homomorphism lift from pairwise anticommuting values on a basis when `2` is invertible.
- `ExteriorAlgebra.linearExtendOfBasis`: sorted `R`-linear extension along the exterior basis attached to a linearly ordered basis.
- `ExteriorAlgebra.mapBasisEquiv`, `ExteriorAlgebra.gradedMapBasisEquiv`: `R`-algebra and graded `R`-superalgebra equivalences induced by a bijection of bases.

**Main results**

- `Superalgebra.involutionGrading_parityInvolution`, `Superalgebra.parityInvolution_involutionGrading_algEquiv`: inverse correspondence between `ZMod 2`-gradings and involutive `R`-algebra automorphisms.
- `Superalgebra.map_mem_involutionGrading_of_conj`, `Superalgebra.conj_of_gradedAlgEquiv`: eigenspace preservation and parity intertwining of graded algebra equivalences.
- `Superalgebra.isHomogeneous_submodule_iff_sup_inf`, `Superalgebra.isHomogeneous_gradedAlgebra_iff_sup_inf`: splitting characterization of `ZMod 2`-homogeneous submodules.
- `ExteriorAlgebra.constr_mul_self_eq_zero_of_antiComm`, `ExteriorAlgebra.hom_ext_basis`, `ExteriorAlgebra.isAlgHom_linearExtendOfBasis_iff`, `ExteriorAlgebra.mul_linearExtendOfBasis_iff`: square-zero linear extension, basis-generator extensionality, and anticommutation characterization of multiplicativity.
- `ExteriorAlgebra.map_mem_evenOdd`: parity preservation of `ExteriorAlgebra.map`.
- `ExteriorAlgebra.mem_center_iff_mem_evenOdd_zero_of_infinite`, `ExteriorAlgebra.center_eq_even_of_infinite`, `ExteriorAlgebra.center_exteriorAlgebra_nat_finsupp_rat_eq`, `ExteriorAlgebra.exists_odd_mem_center_fin_three_rat`, `ExteriorAlgebra.exists_mem_center_notMem_evenOdd_zero_fin_three_rat`: center characterization in infinite rank, specialization to `ExteriorAlgebra ℚ (ℕ →₀ ℚ)`, and rank-three odd central volume counterexample over `ℚ`.

**Sources**: [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*


### Basic Structure Theory of Superspaces, Parity Involutions, and Internal Hom Gradings

`PaperLib.Algebra.Superalgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Basic.lean) · 67 public theorems · 9 definitions · 946 lines

This module develops the foundational linear and multiplicative properties of internally `ZMod 2`-graded modules (superspaces) and `ZMod 2`-graded algebras (superalgebras) built on the definitions in `PaperLib.Algebra.Superalgebra.Defs`.

**Main declarations**

- `Superalgebra.isCompl`, `Superalgebra.inf_eq_bot`, `Superalgebra.sup_eq_top`: complementary submodule structure of the even and odd pieces of a superspace.
- `Superalgebra.linearMap_ext`, `Superalgebra.linearMap_eq_iff`, `Superalgebra.linearMap_ext_of_mem`: extensionality of linear maps out of a superspace from their restrictions to homogeneous pieces.
- `Superalgebra.parityInvolutionLinearEquiv`, `Superalgebra.parityInvolutionAlgEquiv`: the parity involution bundled as an involutive linear equivalence and superalgebra equivalence.
- `Superalgebra.instGradedAlgebraPurelyEvenGrading`: purely even `R`-superalgebra structure on any `R`-algebra.
- `Superalgebra.complGrading`, `Superalgebra.decompositionComplGrading`: internal superspace grading induced by a pair of complementary submodules.
- `Superalgebra.comapGrading`, `Superalgebra.instDecompositionComapGrading`: pullback superspace grading along a linear equivalence.
- `Superalgebra.involutionGrading`, `Superalgebra.decompositionInvolutionGrading`: eigenspace grading associated to a linear involution when `2` is invertible.
- `Superalgebra.homogeneousPart`, `Superalgebra.instDecompositionHomogeneousSubmodule`, `Superalgebra.instGradedAlgebraHomogeneousSubmodule`: internal Hom superspace decomposition and endomorphism superalgebra structure.
- `Superalgebra.fst_one_prod_ne_zero`, `Superalgebra.prodComm_ne_zero`, `Superalgebra.nonHomogeneousProdMap`, `Superalgebra.not_isHomogeneous_nonHomogeneousProdMap`: nontriviality and homogeneity witnesses on `R × R`.

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*; [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*


### Supertriple Systems, Lie Supertriple Systems, and Bol Superalgebras

`PaperLib.Algebra.Superalgebra.BolSuperalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/BolSuperalgebra.lean) · 40 public theorems · 18 definitions · 716 lines

Foundational definitions, Lie superalgebra bridges, substructures, ideals, centers, and bundled homomorphisms and automorphisms for internally `ZMod 2`-graded supertriple systems, Lie supertriple systems, and Bol superalgebras over commutative rings.

**Main declarations**

- `Superalgebra.IsSupertripleSystem`, `Superalgebra.IsLieSupertripleSystem`: graded ternary systems satisfying left graded skew-symmetry, the cyclic super ternary Jacobi identity, and the super ternary Nambu derivation identity.
- `LieSuperalgebra.lieTripleMap`, `LieSuperalgebra.isLieSupertripleSystem`: the canonical Lie supertriple system `(x, y, z) ↦ [[x, y], z]` on any Lie superalgebra.
- `Superalgebra.BolSuperalgebra`, `Superalgebra.BolSuperalgebra.toIsLieSupertripleSystem`, `Superalgebra.BolSuperalgebra.ofIsLieSupertripleSystem`, `Superalgebra.BolSuperalgebra.ofIsLieSupertripleSystemZeroMul`, `LieSuperalgebra.toBolSuperalgebra`: Bol superalgebras and canonical constructions.
- `Superalgebra.BolSuperalgebra.IsSubsuperalgebra`, `Superalgebra.BolSuperalgebra.IsInvariantSubsuperalgebra`, `Superalgebra.BolSuperalgebra.IsIdeal`, `Superalgebra.BolSuperalgebra.centerSubmodule`, `Superalgebra.BolSuperalgebra.isIdeal_centerSubmodule`: graded substructures, ideals, and center.
- `Superalgebra.BolSuperalgebra.BolSuperalgebraHom`, `Superalgebra.BolSuperalgebra.BolSuperalgebraEquiv`: bundled even morphisms and automorphisms of Bol superalgebras.

**Sources**: [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Lister 1952](https://doi.org/10.1090/s0002-9947-1952-0045702-9), *A Structure Theory of Lie Triple Systems*; [Pérez-Izquierdo 2005](https://doi.org/10.1016/j.jalgebra.2004.09.038), *An envelope for Bol algebras*


### Even Block Supermatrices, Schur Complements, and the Berezinian

`PaperLib.Algebra.Superalgebra.CategoricalSupergeometry.Berezinian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/CategoricalSupergeometry/Berezinian.lean) · 98 public theorems · 26 definitions · 1,425 lines

This module develops `(m | n) × (m | n)` block supermatrices, matrix supertraces, Schur complements, and Berezin's superdeterminant (the Berezinian) over a `ZMod 2`-graded ring or supercommutative `R₀`-superalgebra `A = 𝒜 0 ⊕ 𝒜 1` under standard Lean axioms, proving subalgebra closure, Koszul supertrace commutation, the invertibility criterion (`2` invertible in `R₀`), the dual Schur formula, multiplicativity, Jacobi dual-number linearization, and the `(1 | 1)` Grassmann off-diagonal witness.

**Main definitions**

- `PaperLib.Superalgebra.IsEvenSupermatrix`, `PaperLib.Superalgebra.IsOddSupermatrix`, `PaperLib.Superalgebra.evenSupermatrixSubalgebra`, `PaperLib.Superalgebra.EvenSupermatrix`, `PaperLib.Superalgebra.EvenSupermatrix.toMatrix`, `PaperLib.Superalgebra.EvenSupermatrix.swap`, `PaperLib.Superalgebra.EvenSupermatrix.blockDiag`, `PaperLib.Superalgebra.EvenSupermatrix.toSubalgebraAlgEquiv`, `PaperLib.Superalgebra.oddMulOdd`, `PaperLib.Superalgebra.evenOddMulLeft`, `PaperLib.Superalgebra.evenOddMulRight`.
- `PaperLib.Superalgebra.matrixSupertrace`, `PaperLib.Superalgebra.EvenSupermatrix.supertrace`, `PaperLib.Superalgebra.EvenSupermatrix.berezinian`, `PaperLib.Superalgebra.EvenSupermatrix.berezinianHom`.
- `PaperLib.Superalgebra.dualNumberPerturbation`, `PaperLib.Superalgebra.grassmannSupermatrix`.

**Main results**

- `PaperLib.Superalgebra.IsEvenSupermatrix.mul`, `PaperLib.Superalgebra.IsOddSupermatrix.mul`, `PaperLib.Superalgebra.trace_odd_mul_odd_comm`, `PaperLib.Superalgebra.matrixSupertrace_mul_comm`, `PaperLib.Superalgebra.matrixSupertrace_odd_mul_odd_comm`, `PaperLib.Superalgebra.EvenSupermatrix.supertrace_mul_comm`.
- `PaperLib.Superalgebra.EvenSupermatrix.isUnit_schurP_of_isUnit_P`, `PaperLib.Superalgebra.EvenSupermatrix.isUnit_schurS_of_isUnit_S`, `PaperLib.Superalgebra.EvenSupermatrix.isUnit_toMatrix_iff`, `PaperLib.Superalgebra.EvenSupermatrix.isUnit_iff`, `PaperLib.Superalgebra.EvenSupermatrix.isUnit_berezinian`, `PaperLib.Superalgebra.det_one_sub_oddMulOdd_mul_det_one_sub_oddMulOdd`, `PaperLib.Superalgebra.EvenSupermatrix.berezinian_eq_det_mul_inverse_schur`, `PaperLib.Superalgebra.EvenSupermatrix.berezinian_mul`, `PaperLib.Superalgebra.EvenSupermatrix.berezinian_swap`, `PaperLib.Superalgebra.EvenSupermatrix.berezinian_inv`.
- `PaperLib.Superalgebra.det_one_add_eps_smul`, `PaperLib.Superalgebra.berezinian_dualNumberPerturbation`, `PaperLib.Superalgebra.berezinian_grassmannSupermatrix`, `PaperLib.Superalgebra.berezinian_grassmannSupermatrix_ne_one`.

**Literature-linked results**

- *theorem, close match* — Proves Koszul supertrace commutation, Schur-complement invertibility, unit-valuedness and multiplicativity of the Berezinian homomorphism, and Jacobi's dual-number linearization Ber(I + eps X) = 1 + eps str(X). (7 declarations; Berezin 1987; Leites 1980; Carmeli, Caston & Fioresi 2011)

**Sources**: [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*; [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Carmeli, Caston & Fioresi 2011](https://doi.org/10.4171/097), *Mathematical Foundations of Supersymmetry*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*


### Supercommutative Algebra Categories, Super-Tensor Coproducts, and the Functor of Points

`PaperLib.Algebra.Superalgebra.CategoricalSupergeometry.FunctorOfPoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/CategoricalSupergeometry/FunctorOfPoints.lean) · 69 public theorems · 39 definitions · 1,055 lines

Grothendieck's functor-of-points formalism for affine superschemes and affine supergroups over a commutative ring `R` on the category `PaperLib.CommSuperAlgCat R` of bundled supercommutative `R`-superalgebras under standard Lean axioms:

1. **Even supermatrix functoriality (`PaperLib.Superalgebra.EvenSupermatrix.mapGradedAlgHom`)**: entrywise `R`-algebra homomorphism on `(m | n)` even supermatrices induced by any graded `R`-algebra homomorphism `φ : 𝒜 →ₐᵍ[R] ℬ`, and compatibility with `berezinian` on invertible blocks.
2. **Bundled category (`PaperLib.CommSuperAlgCat`) and the body-even adjoint triple**: `isIso_iff_bijective`, `evenFunctor`, fully faithful `purelyEvenFunctor`, `bodyFunctor`, and `bodyFunctor R ⊣ purelyEvenFunctor R ⊣ evenFunctor R`.
3. **Binary coproducts and the Grassmann envelope**: `binaryCofanIsColimit`, `instHasBinaryCoproducts`, `pointsTensorNatIso`, and `grassmannEnvelopeFunctor`.
4. **Contravariant Yoneda embedding and affine `(m | n)`-superspace**: full faithfulness of `pointsFunctor`, coordinate recovery `homOfPointsNatTrans` and `pointsNatTransEquiv`, corepresentability of `affineSuperspaceFunctor R m n` by `R[xᵢ : i ∈ m] \hat{⊗}_R Λ_R(Rⁿ)` when `2` is invertible in `R`, characteristic-`2` sharpness on `AddMonoidAlgebra (ZMod 2) (ZMod 2)`, and non-corepresentability of the constant empty functor.
5. **General linear supergroup functor and the Berezinian character**: `evenUnitsFunctor` (`𝔾_{m,ev}`), `generalLinearSupergroupFunctor` (`GL_{m|n}`), the group-valued natural transformation `berezinianNatTrans : GL_{m|n} ⟹ 𝔾_{m,ev}` when `2` is invertible in `R`, and its nontriviality witness over `ℚ` on `grassmannSupermatrix ℚ`.

**Main definitions**

- `PaperLib.Superalgebra.EvenSupermatrix.mapGradedAlgHom`: entrywise functoriality of even supermatrices along graded `R`-algebra homomorphisms.
- `PaperLib.CommSuperAlgCat`, `PaperLib.CommSuperAlgCat.Hom`, `PaperLib.CommSuperAlgCat.of`, `PaperLib.CommSuperAlgCat.ofHom`, `PaperLib.CommSuperAlgCat.isoMk`, `PaperLib.CommSuperAlgCat.isoOfBijective`: bundled category of supercommutative `R`-superalgebras and graded morphisms.
- `PaperLib.CommSuperAlgCat.evenFunctor`, `PaperLib.CommSuperAlgCat.purelyEvenFunctor`, `PaperLib.CommSuperAlgCat.purelyEvenFunctorFullyFaithful`, `PaperLib.CommSuperAlgCat.bodyFunctor`, `PaperLib.CommSuperAlgCat.bodyPurelyEvenHomEquiv`, `PaperLib.CommSuperAlgCat.purelyEvenEvenHomEquiv`, `PaperLib.CommSuperAlgCat.bodyPurelyEvenAdjunction`, `PaperLib.CommSuperAlgCat.purelyEvenEvenAdjunction`: even, purely even, and reduced body functors and `bodyFunctor ⊣ purelyEvenFunctor ⊣ evenFunctor`.
- `PaperLib.CommSuperAlgCat.tensorObj`, `PaperLib.CommSuperAlgCat.inl`, `PaperLib.CommSuperAlgCat.inr`, `PaperLib.CommSuperAlgCat.desc`, `PaperLib.CommSuperAlgCat.binaryCofan`, `PaperLib.CommSuperAlgCat.binaryCofanIsColimit`, `PaperLib.CommSuperAlgCat.tensorRightFunctor`, `PaperLib.CommSuperAlgCat.grassmannEnvelopeFunctor`: super-tensor binary coproducts and the `G`-Grassmann envelope functor.
- `PaperLib.CommSuperAlgCat.pointsFunctor`, `PaperLib.CommSuperAlgCat.pointsFunctorFullyFaithful`, `PaperLib.CommSuperAlgCat.IsAffineSuperscheme`, `PaperLib.CommSuperAlgCat.homOfPointsNatTrans`, `PaperLib.CommSuperAlgCat.pointsNatTransEquiv`, `PaperLib.CommSuperAlgCat.pointsTensorEquiv`, `PaperLib.CommSuperAlgCat.pointsProdFunctor`, `PaperLib.CommSuperAlgCat.pointsTensorNatIso`: contravariant Yoneda embedding and coordinate recovery.
- `PaperLib.CommSuperAlgCat.affineSuperspaceFunctor`, `PaperLib.CommSuperAlgCat.affineSuperspaceCoord`, `PaperLib.CommSuperAlgCat.mvPolynomialPurelyEvenHomEquiv`, `PaperLib.CommSuperAlgCat.affineSuperspaceCorepresentableBy`, `PaperLib.CommSuperAlgCat.affineSuperspaceNatIso`: affine `(m | n)`-superspace functor and its corepresenting coordinate superalgebra.
- `PaperLib.CommSuperAlgCat.evenUnitsFunctor`, `PaperLib.CommSuperAlgCat.generalLinearSupergroupFunctor`, `PaperLib.CommSuperAlgCat.berezinianNatTrans`: `𝔾_{m,ev}`, `GL_{m|n}`, and the Berezinian group character `GL_{m|n} ⟹ 𝔾_{m,ev}`.

**Main results**

- `PaperLib.Superalgebra.EvenSupermatrix.toMatrix_mapGradedAlgHom`, `PaperLib.Superalgebra.EvenSupermatrix.berezinian_mapGradedAlgHom`: ambient matrix and Berezinian naturality of `mapGradedAlgHom`.
- `PaperLib.CommSuperAlgCat.isIso_iff_bijective`, `PaperLib.CommSuperAlgCat.isIso_of_isIso_pointsFunctor_map`: isomorphism criteria in `CommSuperAlgCat R`.
- `PaperLib.CommSuperAlgCat.instHasBinaryCoproducts`, `PaperLib.CommSuperAlgCat.inl_desc`, `PaperLib.CommSuperAlgCat.inr_desc`, `PaperLib.CommSuperAlgCat.tensorObj_hom_ext`: binary coproducts via the Koszul super-tensor product.
- `PaperLib.CommSuperAlgCat.isAffineSuperscheme_pointsFunctor_obj`, `PaperLib.CommSuperAlgCat.not_isAffineSuperscheme_const_pempty`, `PaperLib.CommSuperAlgCat.isAffineSuperscheme_affineSuperspaceFunctor`: representability and non-representability results.
- `PaperLib.CommSuperAlgCat.subsingleton_exterior_hom_zmod_two`, `PaperLib.CommSuperAlgCat.isEmpty_exterior_hom_equiv_odd_zmod_two`: characteristic-`2` sharpness witnesses.
- `PaperLib.CommSuperAlgCat.berezinianNatTrans_app_exteriorProd_ne_one`, `PaperLib.CommSuperAlgCat.berezinianNatTrans_ne_one_rat`: nontriviality witnesses for the Berezinian character over nontrivial rings and `ℚ`.

**Literature-linked results**

- *theorem, close match* — Proves compatibility of supermatrix maps, representability of affine superspaces, construction of the general linear supergroup functor GL(m|n), and nontriviality of the Berezinian natural transformation. (7 declarations; Carmeli, Caston & Fioresi 2011; Leites 1980; Manin 1997)

**Sources**: [Carmeli, Caston & Fioresi 2011](https://doi.org/10.4171/097), *Mathematical Foundations of Supersymmetry*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*


### Bicharacter-Twisted Graded Braidings and Koszul Superobjects

`PaperLib.Algebra.Superalgebra.CategoricalSupergeometry.KoszulBraiding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/CategoricalSupergeometry/KoszulBraiding.lean) · 43 public theorems · 21 definitions · 1,170 lines

Multiplying the untwisted graded braiding on each summand `X i ⊗ Y j` in an `R`-linear braided monoidal category `C` by a multiplicative bicharacter `β : I → I → Rˣ` yields a coherent braided monoidal structure on `I`-graded objects (`PaperLib.CategoryTheory.GradedObject`), symmetric when `C` is symmetric and `β` is skew-involutive (`β i j * β j i = 1`). Specializing to `I = ZMod 2`, `R = ℤ`, and `Superalgebra.koszulSign` equips parity-graded objects in any preadditive symmetric monoidal category with their canonical Koszul symmetric monoidal structure (`PaperLib.CategoryTheory.GradedObject.SuperGradedObject`), identifying internal commutative monoid objects in `SuperGradedObject (ModuleCat R)` with supercommutative `R`-superalgebras, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.IsMulBicharacter`, `PaperLib.IsSkewInvolutiveBicharacter`: multiplicative and skew-involutive bicharacter mixins, closure instances, and Koszul sign instance `PaperLib.Superalgebra.instIsSkewInvolutiveBicharacterKoszulSign`.
- `PaperLib.CategoryTheory.GradedObject.Monoidal.twistedBraiding`: the `β`-twisted graded braiding `tensorObj X Y ≅ tensorObj Y X`.
- `PaperLib.CategoryTheory.GradedObject.BicharacterGradedObject`, `PaperLib.CategoryTheory.GradedObject.SuperGradedObject`: type synonyms carrying the bicharacter-twisted braided and Koszul symmetric monoidal category structures.
- `PaperLib.CategoryTheory.GradedObject.BicharacterGradedObject.homMul`, `PaperLib.CategoryTheory.GradedObject.BicharacterGradedObject.homOne`, `PaperLib.CategoryTheory.GradedObject.SuperGradedObject.binaryCofanIsColimit`: homogeneous algebra operations and binary coproducts in `CommMon (SuperGradedObject C)`.
- `PaperLib.Superalgebra.gradedAlgebraPiece`, `PaperLib.Superalgebra.gradedAlgebraSuperObj`, `PaperLib.Superalgebra.gradedAlgebraSuperMonObj`, `PaperLib.Superalgebra.gradedAlgebraSuperCommMon`, `PaperLib.Superalgebra.exteriorProdSuperCommMon`: internal monoid realization of `ZMod 2`-graded `R`-algebras in `SuperGradedObject (ModuleCat R)`.

**Main results**

- `PaperLib.IsMulBicharacter.map_zero_left`, `PaperLib.IsMulBicharacter.map_zero_right`, `PaperLib.IsSkewInvolutiveBicharacter.map_swap_eq_inv`, `PaperLib.Superalgebra.exists_not_isMulBicharacter_zmod2`, `PaperLib.Superalgebra.exists_isMulBicharacter_not_isSkewInvolutive`: zero normalizations and non-vacuity/separation witnesses.
- `PaperLib.CategoryTheory.GradedObject.Monoidal.twistedBraiding_one`, `PaperLib.CategoryTheory.GradedObject.Monoidal.twistedBraiding_naturality_left`, `PaperLib.CategoryTheory.GradedObject.Monoidal.twistedBraiding_naturality_right`, `PaperLib.CategoryTheory.GradedObject.Monoidal.twistedBraiding_hexagon_forward`, `PaperLib.CategoryTheory.GradedObject.Monoidal.twistedBraiding_hexagon_reverse`, `PaperLib.CategoryTheory.GradedObject.Monoidal.twistedBraiding_symmetry`: naturality, hexagon coherence, and involutivity of `twistedBraiding`.
- `PaperLib.CategoryTheory.GradedObject.BicharacterGradedObject.isCommMonObj_iff_homogeneous`, `PaperLib.CategoryTheory.GradedObject.SuperGradedObject.isCommMonObj_iff_homogeneous`: exact homogeneous characterizations of internal commutative monoid objects.
- `PaperLib.Superalgebra.isCommMonObj_gradedAlgebraSuperObj_iff_isSuperCommutative`: exact equivalence between `IsCommMonObj` in `SuperGradedObject (ModuleCat R)` and `Superalgebra.IsSuperCommutative`.
- `PaperLib.CategoryTheory.GradedObject.Monoidal.twistedBraiding_koszulSign_single_one_ne_braiding`, `PaperLib.Superalgebra.not_isCommMonObj_untwisted_exteriorProd`, `PaperLib.Superalgebra.isCommMonObj_super_and_not_untwisted_exteriorProd_int`: `[Nontrivial]` and `(2 : R) ≠ 0` separation witnesses against the untwisted grading.

**Literature-linked results**

- *theorem, close match* — Proves naturality and hexagon coherence of bicharacter-twisted braidings and identifies commutative monoid objects in the Koszul symmetric monoidal category with supercommutative algebras. (6 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015; Scheunert 1979; Varadarajan 2004)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; [Carmeli, Caston & Fioresi 2011](https://doi.org/10.4171/097), *Mathematical Foundations of Supersymmetry*


### Koszul Super-Tensor Products, Purely Even Morphism Bridges, and Odd Coordinate Lifts

`PaperLib.Algebra.Superalgebra.CategoricalSupergeometry.SuperTensorProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/CategoricalSupergeometry/SuperTensorProduct.lean) · 59 public theorems · 21 definitions · 937 lines

This module constructs the Koszul super-tensor product `A \hat{⊗}_R B` of `ZMod 2`-graded `R`-algebras on the underlying `R`-module `A ⊗[R] B`, proves its associative unital graded `R`-algebra structure, Koszul supercommutativity, universal graded lifting property, and explicit anticommutation / non-commutativity witnesses on `ExteriorAlgebra R R`, and establishes the algebraic homomorphism bridges for purely even superalgebras, reduced body quotients, and finite exterior odd coordinate tuples under standard Lean axioms.

**Main definitions**

- `PaperLib.Superalgebra.SuperTensorProduct`, `PaperLib.Superalgebra.SuperTensorProduct.tmul`, `PaperLib.Superalgebra.SuperTensorProduct.toTensorEquiv`, `PaperLib.Superalgebra.SuperTensorProduct.toTensorLinearEquiv`, `PaperLib.Superalgebra.SuperTensorProduct.mulBilin`, `PaperLib.Superalgebra.SuperTensorProduct.projTensor`, `PaperLib.Superalgebra.SuperTensorProduct.grading`, `PaperLib.Superalgebra.SuperTensorProduct.projGrading`, `PaperLib.Superalgebra.SuperTensorProduct.instRing`, `PaperLib.Superalgebra.SuperTensorProduct.instAlgebra`, `PaperLib.Superalgebra.SuperTensorProduct.instDecomposition`, `PaperLib.Superalgebra.SuperTensorProduct.instGradedAlgebra`, `PaperLib.Superalgebra.SuperTensorProduct.instIsSuperCommutative`: Koszul super-tensor product and its internal `ZMod 2`-grading.
- `PaperLib.Superalgebra.SuperTensorProduct.inl`, `PaperLib.Superalgebra.SuperTensorProduct.inr`, `PaperLib.Superalgebra.SuperTensorProduct.liftLinear`, `PaperLib.Superalgebra.SuperTensorProduct.lift`: canonical factor inclusions and universal lifting homomorphism.
- `PaperLib.Superalgebra.purelyEvenGradedAlgHom`, `PaperLib.Superalgebra.algHomToEvenOfPurelyEven`, `PaperLib.Superalgebra.gradedAlgHomOfEven`, `PaperLib.Superalgebra.gradedAlgHomOfBodyQuotient`, `PaperLib.Superalgebra.bodyQuotientAlgHomOfPurelyEven`: purely even and reduced body quotient morphism bridges.
- `PaperLib.Superalgebra.stdBasis`, `PaperLib.Superalgebra.exteriorPiEval`, `PaperLib.Superalgebra.exteriorPiLift`, `PaperLib.Superalgebra.exteriorPiGradedAlgHomEquiv`: exterior odd coordinate universal property.

**Main results**

- `PaperLib.Superalgebra.SuperTensorProduct.inductionOn`, `PaperLib.Superalgebra.SuperTensorProduct.mulBilin_tmul`, `PaperLib.Superalgebra.SuperTensorProduct.mulBilin_assoc`, `PaperLib.Superalgebra.SuperTensorProduct.tmul_mul_tmul_of_mem`, `PaperLib.Superalgebra.SuperTensorProduct.tmul_mem_grading`, `PaperLib.Superalgebra.SuperTensorProduct.mul_mem_grading`: Koszul multiplication and grading compatibility laws.
- `PaperLib.Superalgebra.SuperTensorProduct.lift_tmul`, `PaperLib.Superalgebra.SuperTensorProduct.lift_comp_inl`, `PaperLib.Superalgebra.SuperTensorProduct.lift_comp_inr`, `PaperLib.Superalgebra.SuperTensorProduct.hom_ext`: universal coproduct factorization and extensionality for supercommutative targets.
- `PaperLib.Superalgebra.SuperTensorProduct.inl_dualGrassmannGen_mul_inr_eq_neg`, `PaperLib.Superalgebra.SuperTensorProduct.inl_dualGrassmannGen_mul_inr_ne`, `PaperLib.Superalgebra.SuperTensorProduct.exists_mul_ne_mul_rat`: explicit Koszul anticommutation and non-commutativity witnesses on `ExteriorAlgebra R R`.

**Literature-linked results**

- *theorem, close match* — Proves associativity, grading compatibility, universal factorization of the Koszul super-tensor product, and an explicit non-commutativity witness on exterior algebras. (8 declarations; Varadarajan 2004; Carmeli, Caston & Fioresi 2011; Scheunert 1979)

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Carmeli, Caston & Fioresi 2011](https://doi.org/10.4171/097), *Mathematical Foundations of Supersymmetry*; [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*; [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*


### Categorical and Linear Supertraces and Superdimensions

`PaperLib.Algebra.Superalgebra.CategoricalSupergeometry.Supertrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/CategoricalSupergeometry/Supertrace.lean) · 122 public theorems · 18 definitions · 1,146 lines

This module formalizes parity twists, supertraces, and superdimensions in both preadditive pivotal monoidal categories and internally `ZMod 2`-graded `R`-modules (superspaces), proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.biprodParityInvolution`, `PaperLib.CategoryTheory.biprodParityInvolutionIso`: parity involution on a binary biproduct `X₀ ⊞ X₁`.
- `PaperLib.CategoryTheory.biprodLeftSupertrace`, `PaperLib.CategoryTheory.biprodRightSupertrace`, `PaperLib.CategoryTheory.biprodSupertrace`, `PaperLib.CategoryTheory.biprodLeftSuperdim`, `PaperLib.CategoryTheory.biprodRightSuperdim`, `PaperLib.CategoryTheory.biprodSuperdim`: pivotal and spherical biproduct supertraces and superdimensions.
- `PaperLib.CategoryTheory.gradedLeftSupertrace`, `PaperLib.CategoryTheory.gradedRightSupertrace`, `PaperLib.CategoryTheory.gradedLeftSuperdim`, `PaperLib.CategoryTheory.gradedRightSuperdim`: `ZMod 2`-graded pivotal supertraces and superdimensions.
- `PaperLib.Superalgebra.toProdLinearEquiv`, `PaperLib.Superalgebra.diagEnd`, `PaperLib.Superalgebra.prodGradingZeroEquiv`, `PaperLib.Superalgebra.prodGradingOneEquiv`, `PaperLib.Superalgebra.supertrace`, `PaperLib.Superalgebra.superdim`: superspace decomposition, diagonal endomorphisms, linear supertrace functional, and integer superdimension.

**Main results**

- `PaperLib.CategoryTheory.biprodLeftSupertrace_eq_sub`, `PaperLib.CategoryTheory.biprodRightSupertrace_eq_sub`, `PaperLib.CategoryTheory.biprodSupertrace_eq_sub`, `PaperLib.CategoryTheory.biprodLeftSupertrace_eq_zero_of_diag_eq_zero`, `PaperLib.CategoryTheory.biprodLeftSupertrace_comp_of_even`, `PaperLib.CategoryTheory.biprodLeftSupertrace_comp_of_odd`: diagonal expansion, odd vanishing, and Koszul supercyclicity in pivotal and spherical categories.
- `PaperLib.Superalgebra.supertrace_eq_sub_trace_diagEnd`, `PaperLib.Superalgebra.supertrace_id`, `PaperLib.Superalgebra.supertrace_prodGrading_prodMap`, `PaperLib.Superalgebra.superdim_prodGrading`: diagonal trace expansion and direct-product splitting.
- `PaperLib.Superalgebra.supertrace_eq_zero_of_isHomogeneous_one`, `PaperLib.Superalgebra.supertrace_eq_zero_of_isHomogeneous_one_of_invertible_two`, `PaperLib.Superalgebra.supertrace_comp_of_isHomogeneous`, `PaperLib.Superalgebra.supertrace_supercommutator`, `PaperLib.Superalgebra.supertrace_comp_eq_zero_of_ne`, `PaperLib.Superalgebra.supertrace_conj_of_map_mem`: odd vanishing, unconditional Koszul supercyclicity and supercommutator vanishing, and parity-preserving conjugation invariance.
- `PaperLib.Superalgebra.id_prod_ne_zero_and_supertrace_eq_zero`, `PaperLib.Superalgebra.supertrace_supercommutator_prodComm_int`, `PaperLib.Superalgebra.supertrace_proj_zero_prodGrading_int`: `[Nontrivial]` and `ℤ × ℤ` separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves cyclicity of categorical supertraces, agreement of biproduct and graded superdimensions, additivity of superdimension on direct sums, and vanishing of linear supertrace on supercommutators. (7 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015; Berezin 1987; Varadarajan 2004)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*


### Color Opposites, Color Commutators, and Scheunert Twisting of Graded Algebras

`PaperLib.Algebra.Superalgebra.ColorAlgebraTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/ColorAlgebraTwist.lean) · 33 public theorems · 8 definitions · 791 lines

This module develops graded algebra operations governed by multiplicative bicharacters and commutation factors, proved unconditionally under standard Lean axioms:

1. **Color opposite `PaperLib.ColorAlgebra.colorOp`**: for a commutation factor `ε : CommutationFactor Γ R` and bilinear map `B : M →ₗ[R] M →ₗ[R] N`, `(colorOp ℳ ε B) x y = (ε a b : R) • B y x` on homogeneous `x ∈ ℳ a`, `y ∈ ℳ b`, preserving evenness and satisfying `(B^{ε-op})^{ε-op} = B`.
2. **Color commutator `PaperLib.ColorAlgebra.colorCommutator`**: for an internally `Γ`-graded associative `R`-algebra `A = ⨁ a, 𝒜 a`, `[x, y]_ε = x * y - (ε a b : R) • (y * x)` is even bilinear, color skew-symmetric, and satisfies the color Jacobi identity.
3. **Scheunert algebra twist `PaperLib.ColorAlgebra.ScheunertTwist`**: twisting the multiplication of an internally `Γ`-graded algebra `A` by a bicharacter `β : Bicharacter Γ R` via `μ^β(x, y) = (β a b : R) • (x * y)` yields an internally `Γ`-graded associative unital `R`-algebra `(A, μ^β, 1_A)` whose `(ε * ε_β)`-commutator is the `β`-twist of `[·, ·]_ε`.
4. **Non-symmetric quantum-torus example**: twisting `AddMonoidAlgebra ℚ (ℤ × ℤ)` by `β((a₁, a₂), (b₁, b₂)) = 2 ^ (a₁ * b₂)` produces a non-commutative associative `ℚ`-algebra with vanishing `ε_β`-commutator for the non-symmetric factor `ε_β = skewExpIntProd 2`.

**Main definitions**

- `PaperLib.ColorAlgebra.colorOp`: the `ε`-opposite `B^{ε-op}` of a bilinear map out of an internally `Γ`-graded module.
- `PaperLib.ColorAlgebra.colorCommutator`: the `ε`-commutator `LinearMap.mul R A - colorOp ...` on an internally `Γ`-graded `R`-algebra `A`.
- `PaperLib.ColorAlgebra.scheunertTwistMul`: the bicharacter-twisted bilinear multiplication `μ^β` on an internally `Γ`-graded `R`-algebra `A`.
- `PaperLib.ColorAlgebra.ScheunertTwist`, `PaperLib.ColorAlgebra.ScheunertTwist.equiv`, `PaperLib.ColorAlgebra.ScheunertTwist.grade`, `PaperLib.ColorAlgebra.ScheunertTwist.decomposeFun`, `PaperLib.ColorAlgebra.ScheunertTwist.decompositionGrade`, `PaperLib.ColorAlgebra.ScheunertTwist.instSemiring`, `PaperLib.ColorAlgebra.ScheunertTwist.instAlgebra`, `PaperLib.ColorAlgebra.ScheunertTwist.instRing`, `PaperLib.ColorAlgebra.ScheunertTwist.instGradedAlgebra`: the Scheunert twisted graded algebra `A^β` and its transported `Γ`-grading.

**Main results**

- `PaperLib.ColorAlgebra.colorOp_of_mem`, `PaperLib.ColorAlgebra.IsEvenBilinear.colorOp`, `PaperLib.ColorAlgebra.colorOp_colorOp`: homogeneous evaluation, evenness preservation, and involutivity of `colorOp`.
- `PaperLib.ColorAlgebra.colorCommutator_isEvenBilinear`, `PaperLib.ColorAlgebra.colorCommutator_skew`, `PaperLib.ColorAlgebra.colorCommutator_jacobi`: evenness, color skew-symmetry, and the color Jacobi identity for `colorCommutator`.
- `PaperLib.ColorAlgebra.scheunertTwistMul_isEvenBilinear`, `PaperLib.ColorAlgebra.scheunertTwistMul_assoc`, `PaperLib.ColorAlgebra.scheunertTwistMul_one_left`, `PaperLib.ColorAlgebra.scheunertTwistMul_one_right`: graded closure, associativity, and unitality of `scheunertTwistMul`.
- `PaperLib.ColorAlgebra.ScheunertTwist.colorCommutator_scheunertTwist_of_mem`, `PaperLib.ColorAlgebra.ScheunertTwist.colorCommutator_scheunertTwist`: comparison identifying the `(ε * ε_β)`-commutator of `ScheunertTwist 𝒜 β` with the `β`-twist of `colorCommutator`.
- `PaperLib.ColorAlgebra.exists_not_isSymmetric_noncommutative_colorCommutator_eq_zero`: existence of a non-symmetric commutation factor `ε` and a non-commutative graded `ℚ`-algebra whose `ε`-commutator vanishes identically.

**Sources**: [Scheunert 1979](https://doi.org/10.1063/1.524113), *Generalized Lie algebras*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Commutation Factors on Abelian Groups

`PaperLib.Algebra.Superalgebra.CommutationFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/CommutationFactor.lean) · 130 public theorems · 35 definitions · 1,459 lines

Foundational theory of bicharacters and Scheunert commutation factors (skew-symmetric bicharacters) $\varepsilon : \Gamma \times \Gamma \to R^\times$ on an additive abelian group $\Gamma$ with values in the unit group $R^\times$ of a commutative semiring (or ring) $R$, together with their minimal axioms, basic algebraic identities, diagonal parity homomorphisms, functoriality in both $\Gamma$ and $R$, Scheunert's antisymmetrization and factorization on free abelian groups, canonical examples, and sharp criteria distinguishing symmetric from non-symmetric factors.

**Main declarations**

- `ColorAlgebra.Bicharacter`: multiplicative bicharacter $\Gamma \times \Gamma \to R^\times$, bridging `IsMulBicharacter`.
- `ColorAlgebra.CommutationFactor`: commutation factor $\Gamma \times \Gamma \to R^\times$ defined by reciprocity and left multiplicativity, deriving right multiplicativity and bridging `IsSkewInvolutiveBicharacter`.
- `ColorAlgebra.CommutationFactor.op`, `ColorAlgebra.CommutationFactor.IsSymmetric`, `ColorAlgebra.CommutationFactor.diagParity`, `ColorAlgebra.CommutationFactor.diagParityHom`, `ColorAlgebra.CommutationFactor.evenSubgroup`, `ColorAlgebra.CommutationFactor.oddSubset`, `ColorAlgebra.CommutationFactor.IsAlternating`: opposite factor, symmetry, diagonal parity homomorphism $\chi_\varepsilon : \Gamma \to \mu_2(R)$, even subgroup, odd subset, and alternating predicate, plus pointwise `CommGroup` structure.
- `ColorAlgebra.CommutationFactor.comapAddMonoidHom`, `ColorAlgebra.CommutationFactor.mapRingHom`, `ColorAlgebra.CommutationFactor.extProd`, `ColorAlgebra.CommutationFactor.ofBicharacter`, `ColorAlgebra.CommutationFactor.scheunert_factorization`: functoriality, external products, Scheunert's antisymmetrization, and factorization on free abelian groups.
- `ColorAlgebra.CommutationFactor.trivial`, `ColorAlgebra.CommutationFactor.koszulZMod2`, `ColorAlgebra.CommutationFactor.ofParityHom`, `ColorAlgebra.CommutationFactor.parityInt`, `ColorAlgebra.CommutationFactor.ofSymmBilinearInt`, `ColorAlgebra.CommutationFactor.ofSymmBilinearZMod2`, `ColorAlgebra.CommutationFactor.parityFinInt`, `ColorAlgebra.CommutationFactor.koszulFinZMod2`, `ColorAlgebra.CommutationFactor.parityIntProd`, `ColorAlgebra.CommutationFactor.skewExp`, `ColorAlgebra.CommutationFactor.skewExpIntProd`, `ColorAlgebra.CommutationFactor.heisenbergZMod`, `ColorAlgebra.CommutationFactor.symplecticZMod2`: canonical families.
- `ColorAlgebra.CommutationFactor.isSymmetric_of_isAddCyclic`, `ColorAlgebra.CommutationFactor.isSymmetric_of_units_sq_eq_one`, `ColorAlgebra.CommutationFactor.not_isSymmetric_skewExpIntProd`, `ColorAlgebra.CommutationFactor.not_isSymmetric_heisenbergZMod`, `ColorAlgebra.CommutationFactor.exists_not_isSymmetric_of_surj_intProd`, `ColorAlgebra.CommutationFactor.exists_not_isSymmetric_of_surj_zmodProd`: symmetry obstructions and non-symmetric witnesses.

**Sources**: [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Scheunert 1979](https://doi.org/10.1063/1.524113), *Generalized Lie algebras*; [Kleeman 1985](https://doi.org/10.1063/1.526756), *Commutation factors on generalized Lie algebras*


### Basic Properties, Functoriality, Reflection Identities, and Conformal Supercommutators

`PaperLib.Algebra.Superalgebra.ConformalSuperalgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/ConformalSuperalgebra/Basic.lean) · 30 public theorems · 3 definitions · 1,051 lines

Foundational structural results for conformal superalgebras over arbitrary commutative rings `R`:

1. **Extensionality, functoriality, and generator reduction**: homogeneous extensionality `conformalMap_ext_of_mem`, parity preservation of `conformalNegSub`, intertwining functoriality along `R[X]`-linear maps, `partialOp` shift formulas under `IsConformalSesquilinear`, and `R[X]`-generator-span criteria (`isEvenConformal_of_span`, `isCommutativeConformal_of_span`, `isSkewSymmConformal_of_span`, `isAssociativeConformal_of_span`, `isJacobiConformal_of_span`).
2. **Associative and commutative associative reflection identities**: `-∂ - λ` and `-∂ - μ` reflection identities (`IsAssociativeConformalSuperalgebra.assoc_neg_sub_right`, `assoc_neg_sub_left`, `assoc_neg_sub_both`) and Koszul left-commutativity (`IsCommAssocConformalSuperalgebra.left_comm`).
3. **Left-symmetric conformal superalgebras and the conformal supercommutator**: passage from associative to left-symmetric conformal superalgebras, the conformal supercommutator bracket `conformalCommBracket`, and the induced Lie conformal superalgebra structure `IsLeftSymmetricConformal.isLieConformalSuperalgebra_conformalCommBracket`.

**Main definitions**

- `PaperLib.ConformalSuperalgebra.conformalCommBracket`: the conformal supercommutator bracket `[a_λ b] = a *_λ b - (-1)^{ij} b *_{-∂ - λ} a`.

**Main results**

- `PaperLib.ConformalSuperalgebra.conformalMap_ext_of_mem`, `PaperLib.ConformalSuperalgebra.conformalCoeff_conformalNegSub_mem`, `PaperLib.ConformalSuperalgebra.conformalSubst_lTensor_hom`, `PaperLib.ConformalSuperalgebra.conformalNegSub_lTensor_hom`, `PaperLib.ConformalSuperalgebra.conformalRight_lTensor_hom`, `PaperLib.ConformalSuperalgebra.conformalLeft_lTensor_hom`.
- `PaperLib.ConformalSuperalgebra.isEvenConformal_of_span`, `PaperLib.ConformalSuperalgebra.isCommutativeConformal_of_span`, `PaperLib.ConformalSuperalgebra.isSkewSymmConformal_of_span`, `PaperLib.ConformalSuperalgebra.isAssociativeConformal_of_span`, `PaperLib.ConformalSuperalgebra.isJacobiConformal_of_span`.
- `PaperLib.ConformalSuperalgebra.IsAssociativeConformalSuperalgebra.assoc_swap`, `PaperLib.ConformalSuperalgebra.IsAssociativeConformalSuperalgebra.assoc_neg_sub_right`, `PaperLib.ConformalSuperalgebra.IsAssociativeConformalSuperalgebra.assoc_neg_sub_left`, `PaperLib.ConformalSuperalgebra.IsAssociativeConformalSuperalgebra.assoc_neg_sub_both`, `PaperLib.ConformalSuperalgebra.IsCommAssocConformalSuperalgebra.left_comm`.
- `PaperLib.ConformalSuperalgebra.IsAssociativeConformalSuperalgebra.isLeftSymmetricConformal`.
- `IsLeftSymmetricConformal.isLieConformalSuperalgebra_conformalCommBracket`, `IsAssociativeConformalSuperalgebra.isLieConformalSuperalgebra_conformalCommBracket` (in `PaperLib.ConformalSuperalgebra`).

**Sources**: [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [D'Andrea & Kac 1998](https://doi.org/10.1007/s000290050036), *Structure theory of finite conformal algebras*; [Fattori & Kac 2002](https://doi.org/10.1016/s0021-8693(02)00504-5), *Classification of finite simple Lie conformal superalgebras*


### Current, Direct-Sum, Free Rank-`1`, Rank-`(1+1)`, Virasoro, and Neveu–Schwarz Conformal Algebras

`PaperLib.Algebra.Superalgebra.ConformalSuperalgebra.Constructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/ConformalSuperalgebra/Constructions.lean) · 50 public theorems · 8 definitions · 1,340 lines

Universal constructions and canonical examples of conformal superalgebras over arbitrary commutative rings `R`:

1. **Current conformal superalgebras**: the current grading `currentGrading` and current `λ`-operation `currentConformalMap` on `R[X] ⊗[R] A`, producing Lie and commutative associative current conformal superalgebras.
2. **Direct sums of conformal superalgebras**: componentwise grading `biprodGrading` and operation `biprodConformalMap` on `L₁ × L₂` preserving conformal, commutative associative, and Lie conformal superalgebra structures.
3. **Free rank-`1` and rank-`(1 + 1)` classifications, Virasoro, and Neveu–Schwarz**: universal parameterizations `freeRankOneConformalMap` and `rankOneOneEvenConformalMap`, the centerless Virasoro Lie conformal algebra `virasoroBracket`, and the centerless `N = 1` Neveu–Schwarz Lie conformal superalgebra `neveuSchwarzBracket`.

**Main definitions**

- `PaperLib.ConformalSuperalgebra.currentGrading`, `PaperLib.ConformalSuperalgebra.currentConformalMap`, `PaperLib.ConformalSuperalgebra.biprodGrading`, `PaperLib.ConformalSuperalgebra.biprodConformalMap`, `PaperLib.ConformalSuperalgebra.freeRankOneConformalMap`, `PaperLib.ConformalSuperalgebra.rankOneOneEvenConformalMap`, `PaperLib.ConformalSuperalgebra.virasoroBracket`, `PaperLib.ConformalSuperalgebra.neveuSchwarzBracket`.

**Main results**

- `PaperLib.ConformalSuperalgebra.isConformalSuperalgebra_currentConformalMap`, `PaperLib.ConformalSuperalgebra.isLieConformalSuperalgebra_currentBracket`, `PaperLib.ConformalSuperalgebra.isCommAssocConformalSuperalgebra_currentMul`, `PaperLib.ConformalSuperalgebra.isCommAssocConformalSuperalgebra_currentAlgebraMul`.
- `PaperLib.ConformalSuperalgebra.IsConformalSuperalgebra.biprod`, `PaperLib.ConformalSuperalgebra.IsCommAssocConformalSuperalgebra.biprod`, `PaperLib.ConformalSuperalgebra.IsLieConformalSuperalgebra.biprod`.
- `PaperLib.ConformalSuperalgebra.eq_freeRankOneConformalMap`, `PaperLib.ConformalSuperalgebra.eq_rankOneOneEvenConformalMap`, `PaperLib.ConformalSuperalgebra.isConformalSuperalgebra_rankOneOneEvenConformalMap`.
- `PaperLib.ConformalSuperalgebra.isLieConformalSuperalgebra_virasoroBracket`, `PaperLib.ConformalSuperalgebra.virasoroBracket_ne_zero`, `PaperLib.ConformalSuperalgebra.isLieConformalSuperalgebra_neveuSchwarzBracket`, `PaperLib.ConformalSuperalgebra.neveuSchwarzBracket_ne_zero`.

**Sources**: [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [D'Andrea & Kac 1998](https://doi.org/10.1007/s000290050036), *Structure theory of finite conformal algebras*; [Bakalov, Kac & Voronov 1999](https://doi.org/10.1007/s002200050541), *Cohomology of Conformal Algebras*; [Boyallian, Kac & Liberati 2012](https://doi.org/10.1007/s00220-012-1623-8), *Classification of Finite Irreducible Modules over the Lie Conformal Superalgebra CK 6*


### Conformal Polynomial Calculus, Conformal Superalgebras, Varieties, and Derivations

`PaperLib.Algebra.Superalgebra.ConformalSuperalgebra.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/ConformalSuperalgebra/Defs.lean) · 155 public theorems · 30 definitions · 1,475 lines

Foundational algebraic framework for conformal superalgebras over arbitrary commutative rings `R` on internally `ZMod 2`-graded `R[X]`-modules `(L, ℒ)`:

1. **Conformal polynomial calculus**: the translation operator `partialOp` (`∂`), its extension `partialPoly` (`1 ⊗ ∂`) to `R[X] ⊗[R] L`, `λ`-coefficient extraction `conformalCoeff` and `conformalExt`, evaluation at `λ = 0` (`conformalEvalZero`), divided-power `n`-th products `conformalNthProduct`, multivariate polynomial operator actions `conformalAct`, spectral substitution `conformalSubst`, the involutive `-∂ - λ` transform `conformalNegSub`, left and right sesquilinear extensions `conformalExtend`, `conformalLeft`, `conformalRight`, and multivariate spectral specialization `conformalEvalMv`.
2. **Conformal superalgebras and algebraic varieties**: parity-preserving (`IsEvenConformal`) and sesquilinear (`IsConformalSesquilinear`) `λ`-operations (`IsConformalSuperalgebra`), Koszul commutativity (`IsCommutativeConformal`) and skew-symmetry (`IsSkewSymmConformal`), associative and commutative associative conformal superalgebras (`IsAssociativeConformal`, `IsAssociativeConformalSuperalgebra`, `IsCommAssocConformalSuperalgebra`), Lie and Hom-Lie conformal superalgebras (`IsJacobiConformal`, `IsLieConformalSuperalgebra`, `IsHomLieConformalSuperalgebra`), and left-symmetric and Novikov conformal superalgebras (`IsLeftSymmetricConformal`, `IsNovikovConformal`).
3. **Conformal linear maps and derivations**: conformal linear maps (`IsConformalLinearMap`), parity-`0` unary conformal maps (`IsEvenConformalUnary`), conformal `δ`-derivations and conformal derivations (`IsConformalDeltaDerivation`, `IsConformalDerivation`), and ordinary `R[X]`-linear conformal derivations (`IsOrdinaryConformalDerivation`).

**Main definitions**

- `PaperLib.ConformalSuperalgebra.partialOp`, `PaperLib.ConformalSuperalgebra.partialPoly`, `PaperLib.ConformalSuperalgebra.conformalCoeff`, `PaperLib.ConformalSuperalgebra.conformalEvalZero`, `PaperLib.ConformalSuperalgebra.conformalNthProduct`, `PaperLib.ConformalSuperalgebra.conformalAct`, `PaperLib.ConformalSuperalgebra.conformalSubst`, `PaperLib.ConformalSuperalgebra.conformalNegSub`, `PaperLib.ConformalSuperalgebra.conformalExtend`, `PaperLib.ConformalSuperalgebra.conformalLeft`, `PaperLib.ConformalSuperalgebra.conformalRight`, `PaperLib.ConformalSuperalgebra.conformalEvalMv`.
- `PaperLib.ConformalSuperalgebra.IsEvenConformal`, `PaperLib.ConformalSuperalgebra.IsEvenConformalUnary`, `PaperLib.ConformalSuperalgebra.IsConformalSesquilinear`, `PaperLib.ConformalSuperalgebra.IsConformalSuperalgebra`, `PaperLib.ConformalSuperalgebra.IsCommutativeConformal`, `PaperLib.ConformalSuperalgebra.IsSkewSymmConformal`, `PaperLib.ConformalSuperalgebra.IsAssociativeConformal`, `PaperLib.ConformalSuperalgebra.IsAssociativeConformalSuperalgebra`, `PaperLib.ConformalSuperalgebra.IsCommAssocConformalSuperalgebra`, `PaperLib.ConformalSuperalgebra.IsJacobiConformal`, `PaperLib.ConformalSuperalgebra.IsLieConformalSuperalgebra`, `PaperLib.ConformalSuperalgebra.IsHomLieConformalSuperalgebra`, `PaperLib.ConformalSuperalgebra.IsLeftSymmetricConformal`, `PaperLib.ConformalSuperalgebra.IsNovikovConformal`, `PaperLib.ConformalSuperalgebra.IsConformalLinearMap`, `PaperLib.ConformalSuperalgebra.IsConformalDeltaDerivation`, `PaperLib.ConformalSuperalgebra.IsConformalDerivation`, `PaperLib.ConformalSuperalgebra.IsOrdinaryConformalDerivation`.

**Main results**

- `PaperLib.ConformalSuperalgebra.conformalExt`, `PaperLib.ConformalSuperalgebra.conformal_eq_sum`, `PaperLib.ConformalSuperalgebra.conformalNegSub_conformalNegSub`, `PaperLib.ConformalSuperalgebra.conformalEvalMv_conformalRight`, `PaperLib.ConformalSuperalgebra.conformalEvalMv_conformalLeft`, `PaperLib.ConformalSuperalgebra.isEvenConformalUnary_smul_mk`, `PaperLib.ConformalSuperalgebra.isEvenConformalUnary_partialOp`, `PaperLib.ConformalSuperalgebra.IsConformalSuperalgebra.isOrdinaryConformalDerivation_partialOp`.

**Sources**: [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Fattori & Kac 2002](https://doi.org/10.1016/s0021-8693(02)00504-5), *Classification of finite simple Lie conformal superalgebras*; [D'Andrea & Kac 1998](https://doi.org/10.1007/s000290050036), *Structure theory of finite conformal algebras*


### Foundational Superlinear and Superalgebra Definitions

`PaperLib.Algebra.Superalgebra.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Defs.lean) · 59 public theorems · 11 definitions · 471 lines

This module introduces the Koszul sign bicharacter on `ZMod 2` valued in `ℤˣ`, homogeneous linear projections, parity twists, and parity involutions on internally `ZMod 2`-graded modules (superspaces), canonical binary direct-product and purely even superspace decompositions, Koszul supercommutators, graded superderivations, supercommutativity, the canonical body ideal, and the even-odd intersection (soul) ideal of an internally `ZMod 2`-graded algebra.

**Main declarations**

- `Superalgebra.eq_zero_or_eq_one`: every parity in `ZMod 2` equals `0` or `1`.
- `Superalgebra.koszulSign`: the multiplicative Koszul sign `(-1) ^ (i * j) : ℤˣ`.
- `Superalgebra.proj`: homogeneous `R`-linear projection onto `ℳ i` for an internal `ZMod 2` direct-sum decomposition `ℳ`.
- `Superalgebra.parityTwist`, `Superalgebra.parityInvolution`: the degree-`d` parity-twist endomorphism `π₀ + (-1) ^ (1 * d) • π₁` and parity involution `σ = π₀ - π₁`.
- `Superalgebra.prodGrading`, `Superalgebra.instDecompositionProdGrading`: canonical superspace grading `(M₀ × {0}) ⊕ ({0} × M₁)` on a binary Cartesian product `M₀ × M₁`.
- `Superalgebra.purelyEvenGrading`, `Superalgebra.instDecompositionPurelyEvenGrading`: purely even superspace grading `M ⊕ {0}` on any `R`-module `M`.
- `Superalgebra.supercommutator`: the Koszul supercommutator `x * y - (-1) ^ (i * j) • (y * x)`.
- `Superalgebra.IsSuperderivation`: homogeneous `R`-linear endomorphisms satisfying the Koszul graded Leibniz rule.
- `Superalgebra.IsSuperCommutative`: typeclass asserting Koszul commutation on homogeneous pieces.
- `Superalgebra.bodyIdeal`, `Superalgebra.evenOddIdeal`: the canonical left ideal generated by the odd submodule `𝒜 1` and its preimage inside the even subalgebra `𝒜 0`.

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*


### Parity-Zero Endomorphisms and Left Multiplication on Superalgebras

`PaperLib.Algebra.Superalgebra.EvenEndomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/EvenEndomorphism.lean) · 51 public theorems · 6 definitions · 732 lines

This module studies parity-zero (even) endomorphisms `IsEvenEnd` on `ZMod 2`-graded modules, their grade restrictions `evenGradeRestrict` and `oddGradeRestrict`, graded Fitting cores, ascent/descent decomposition via `superProdEquiv`, left/right multiplication operators on associative, supercommutative, and semi-alternative superalgebras, and concrete dual-number and idempotent-split superalgebra models.

**Main definitions**

- `PaperLib.Algebra.Superalgebra.IsEvenEnd`: parity-zero endomorphism predicate preserving each homogeneous component `ℳ i` (with `isEvenEnd_def`, `isEvenEnd_iff`, `isEvenEnd_iff_isHomogeneous_zero`, `IsEvenEnd.mapsTo`, `IsEvenEnd.pow`).
- `PaperLib.Algebra.Superalgebra.evenGradeRestrict`, `PaperLib.Algebra.Superalgebra.oddGradeRestrict`: restrictions of an even endomorphism to `ℳ 0` and `ℳ 1` (with `evenGradeRestrict_def`, `evenGradeRestrict_apply`, `oddGradeRestrict_def`, `oddGradeRestrict_apply`).
- `PaperLib.Algebra.Superalgebra.superProdEquiv`: canonical direct-sum equivalence `M ≃ₗ[R] ℳ 0 × ℳ 1` (with `superProdEquiv_def`, `superProdEquiv_symm_apply`).
- `PaperLib.Algebra.Superalgebra.dualSuperMul`, `PaperLib.Algebra.Superalgebra.idemSplitSuperMul`: dual-number and idempotent-projection superalgebra multiplications on `R × R` (with `_def` and `_apply` lemmas).

**Main results**

- **Graded ascent, descent, and Fitting cores**: `isEvenEnd_leftMul_of_mem_zero`, `isEvenEnd_rightMul_of_mem_zero`, `superProdEquiv_conjRingEquiv_isEvenEnd`, `ascent_isEvenEnd`, `descent_isEvenEnd`, `hasAscentAt_isEvenEnd_iff`, `hasDescentAt_isEvenEnd_iff`, `hasFiniteAscent_isEvenEnd_iff`, `hasFiniteDescent_isEvenEnd_iff`, `isGradedSubmodule_ker_pow_of_isEvenEnd`, `isGradedSubmodule_range_pow_of_isEvenEnd`, `isGradedSubmodule_fittingKernelCore`, `isGradedSubmodule_fittingRangeCore`, `evenSuperMul_leftEnd_finiteAscent_iff`, and `evenSuperMul_leftEnd_finiteDescent_iff`.
- **Associative, supercommutative, and semi-alternative multiplication laws**: `isAssociativeSuper_purelyEven_end_simp`, `isAssociativeSuper_purelyEven_leftMul_mul`, `isAssociativeSuper_purelyEven_end_iff`, `isAssociativeSuper_purelyEven_algMul`, `isAssociativeSuper_leftMul_mul`, `isAssociativeSuper_rightMul_mul`, `isAssociativeSuper_commute_leftMul_rightMul`, `isSuperCommutativeMul_leftMul_eq_rightMul_of_mem_zero`, `isAssociativeSuper_isSuperCommutativeMul_commute_leftMul_of_mem_zero`, `isAssociativeSuper_isSuperCommutativeMul_hasAscentAt_mul_of_mem_zero`, `isAssociativeSuper_isSuperCommutativeMul_hasDescentAt_mul_of_mem_zero`, `isSemiAlternativeSuper_isSuperCommutativeMul_hasAscentAt_mul_of_mem_zero`, `isAssociativeSuper_isSuperCommutativeMul_odd_leftMul_sq_eq_zero`, `isSemiAlternativeSuper_isSuperCommutativeMul_odd_leftMul_sq_eq_zero`, and `isNilpotent_leftMul_alg_iff`.
- **Concrete superalgebra models**: `isAssociativeSuper_dualSuperMul`, `isSuperCommutativeMul_dualSuperMul`, `isAssociativeSuper_idemSplitSuperMul`, `isSuperCommutativeMul_idemSplitSuperMul`, `dualNumber_leftMul_eps_sq_eq_zero`, and `dualNumber_leftMul_eps_ascent_descent`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.Algebra.Superalgebra.EvenEndomorphism`: Even endomorphisms of Z/2Z-graded modules, block-diagonal even and odd grade restrictions, Z/2Z-graded ascent and descent splitting, and dual-number and idempotent-split superalgebra endomorphism rings. (51 declarations; Varadarajan 2004; Lang 2002)

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Exterior Superalgebras, Odd Interior Contractions, and Low-Rank Grassmann Models

`PaperLib.Algebra.Superalgebra.Exterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Exterior.lean) · 50 public theorems · 8 definitions · 684 lines

This module develops the canonical supercommutative `R`-superalgebra structure on the exterior algebra `ExteriorAlgebra R M` of any `R`-module `M` over an arbitrary commutative ring `R` (without assuming `2` is invertible in `R`), realizes dual linear functionals as odd interior-contraction superderivations satisfying canonical anticommutation relations with left exterior multiplication, identifies the canonical body ideal with the kernel of the augmentation homomorphism to establish the reduced body ring isomorphism `(ExteriorAlgebra R M ⧸ bodyIdeal _) ≃ₐ[R] R`, and constructs low-rank Grassmann and supermatrix witnesses.

**Main declarations**

- `Superalgebra.instIsSuperCommutativeExteriorAlgebra`: Koszul supercommutativity of `ExteriorAlgebra R M` equipped with `CliffordAlgebra.evenOdd (0 : QuadraticForm R M)` over any commutative ring `R`.
- `Superalgebra.parityInvolution_exteriorAlgebra`, `Superalgebra.parityInvolutionAlgEquiv_exteriorAlgebra_apply`: agreement of the superspace parity involution on `ExteriorAlgebra R M` with the canonical grade involution `CliffordAlgebra.involute`.
- `Superalgebra.isSuperderivation_contractLeft`, `Superalgebra.eq_contractLeft_of_isSuperderivation`, `Superalgebra.existsUnique_isSuperderivation_apply_ι`: characterization of interior contraction `CliffordAlgebra.contractLeft φ` as the unique parity-`1` superderivation sending `ExteriorAlgebra.ι R m` to `algebraMap R _ (φ m)`.
- `Superalgebra.contractLeft_comp_self`, `Superalgebra.supercommutator_contractLeft_self`, `Superalgebra.isHomogeneous_one_mulLeft_ι`, `Superalgebra.supercommutator_mulLeft_ι_contractLeft`: square-zero property of interior contractions and canonical anticommutation `[ε_m, ι_φ]_s = φ m • id`.
- `Superalgebra.exteriorAugmentation`, `Superalgebra.bodyIdeal_exteriorAlgebra_eq_ker`, `Superalgebra.exteriorBodyQuotientAlgEquiv`: the augmentation `R`-algebra homomorphism `ExteriorAlgebra R M →ₐ[R] R`, equality of its kernel with `bodyIdeal`, and the canonical `R`-algebra equivalence `(ExteriorAlgebra R M ⧸ bodyIdeal _) ≃ₐ[R] R`.
- `Superalgebra.dualGrassmannGen`, `Superalgebra.dualGrassmannDeriv`, `Superalgebra.evenOddIdeal_exteriorAlgebra_self_eq_bot`: rank-one dual Grassmann model `ExteriorAlgebra R R` with vanishing soul ideal.
- `Superalgebra.grassmannTheta0`, `Superalgebra.grassmannTheta1`, `Superalgebra.grassmannTheta01`, `Superalgebra.grassmannTheta01Even`, `Superalgebra.evenOddIdeal_exteriorAlgebra_prod_ne_bot`: rank-two Grassmann model `ExteriorAlgebra R (R × R)` exhibiting a nonzero nilpotent even soul element over any nontrivial commutative ring `R`.
- `Superalgebra.exists_gradedAlgebra_not_isSuperCommutative`: packaged existential witness of a `ZMod 2`-graded `R`-superalgebra on `(R × R) →ₗ[R] (R × R)` that is not supercommutative.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*


### Homogeneous Grassmann Gradings and the Grassmann Grading Conjecture

`PaperLib.Algebra.Superalgebra.GrassmannConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/GrassmannConjecture.lean) · 42 public theorems · 11 definitions · 721 lines

This module formalizes the notion of a homogeneous $\mathbb{Z}/2\mathbb{Z}$-grading on an exterior algebra `ExteriorAlgebra F L`, states the canonical open Grassmann homogeneous grading conjecture of Fideles, Gomes, Grishkov, and Guimarães (2024, *Linear Algebra Appl.* 680, 93–107), proves its independence of the chosen countable-rank vector space, establishes base cases for standard gradings, and constructs an explicit sheared grading on `ExteriorAlgebra ℚ (ℕ+ →₀ ℚ)` witnessing sharpness of graded isomorphism versus equality.

**Main definitions**

- `Superalgebra.IsHomogeneousGrassmannGrading`: predicate characterizing `ZMod 2`-gradings on `ExteriorAlgebra F L` for which some vector-space basis of `L` consists of homogeneous linear generators.
- `Superalgebra.gradedAlgebraComapGrading`, `Superalgebra.gradedAlgEquivComapGrading`, `Superalgebra.exteriorAlgEquivOfLinearEquiv`: pullback of `GradedAlgebra` structures along algebra equivalences and functorial exterior-algebra equivalences induced by linear equivalences.
- `Superalgebra.GrassmannHomogeneousGradingConjectureAt`, `Superalgebra.GrassmannHomogeneousGradingConjecture`: canonical open conjecture that every `ZMod 2`-grading on the countably infinitely generated Grassmann algebra over a field of characteristic not `2` is graded-algebra isomorphic to a homogeneous Grassmann grading.
- `Superalgebra.grassmannTailProj`, `Superalgebra.grassmannShearLinMap`, `Superalgebra.grassmannShearHom`, `Superalgebra.grassmannShearAlgEquiv`, `Superalgebra.grassmannShearGrading`, `Superalgebra.instGradedAlgebraGrassmannShearGrading`: explicit unipotent shear automorphism and pulled-back grading on `ExteriorAlgebra ℚ (ℕ+ →₀ ℚ)`.

**Main results**

- `Superalgebra.IsHomogeneousGrassmannGrading.of_basis`, `Superalgebra.isHomogeneousGrassmannGrading_iff_exists_basis`, `Superalgebra.isHomogeneousGrassmannGrading_comap_iff`: basis characterizations and transport of homogeneous Grassmann gradings along linear equivalences.
- `Superalgebra.GrassmannHomogeneousGradingConjecture.at`, `Superalgebra.exists_gradedAlgEquiv_homogeneous_iff_of_linearEquiv`, `Superalgebra.grassmannHomogeneousGradingConjectureAt_iff_basis`, `Superalgebra.grassmannHomogeneousGradingConjectureAt_iff_nat`: specialization and invariance of the conjecture across arbitrary countable-basis spaces (`Module.Basis ℕ+ F L` and `ℕ →₀ F`).
- `Superalgebra.isHomogeneousGrassmannGrading_evenOdd`, `Superalgebra.isHomogeneousGrassmannGrading_purelyEvenGrading`, `Superalgebra.exists_gradedAlgEquiv_homogeneous_of_isHomogeneous`: base cases for canonical and homogeneous gradings.
- `Superalgebra.nonempty_gradedAlgEquiv_evenOdd_grassmannShearGrading`, `Superalgebra.mem_span_single_one_of_ι_mem_grassmannShearGrading`, `Superalgebra.not_isHomogeneousGrassmannGrading_grassmannShearGrading`, `Superalgebra.exists_gradedAlgebra_gradedAlgEquiv_evenOdd_not_isHomogeneous`: sharpness witness showing `grassmannShearGrading` is graded-algebra isomorphic to `CliffordAlgebra.evenOdd 0` yet not a homogeneous Grassmann grading.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Homogeneous Superalgebra Morphisms, Body Functoriality, and Graded Units

`PaperLib.Algebra.Superalgebra.Hom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Hom.lean) · 46 public theorems · 7 definitions · 677 lines

This module develops the morphism, unit-reflection, and Zariski-naturality theory of graded algebras and supercommutative `ZMod 2`-graded algebras (superalgebras):

1. Bridges between Mathlib's bundled graded algebra homomorphisms `𝒜 →ₐᵍ[R] ℬ` and `TauCeti`'s degree-`0` homogeneous linear map predicate `TauCeti.LinearMap.IsHomogeneous`, together with the functorial degree-`0` `R`-algebra restriction `PaperLib.GradedAlgHom.gradeZeroAlgHom`.
2. Reflection of units from an ambient `AddMonoid`-graded semiring `A` to its degree-`0` subsemiring `↥(𝒜 0)` (`PaperLib.GradedRing.isUnit_coe_gradeZero_iff`).
3. Functoriality of the canonical body ideal `Superalgebra.bodyIdeal`, the soul ideal `Superalgebra.evenOddIdeal`, and the reduced body quotients `A ⧸ Superalgebra.bodyIdeal 𝒜` as rings (`PaperLib.Superalgebra.bodyQuotientRingHom`) and `R`-algebras (`PaperLib.Superalgebra.bodyQuotientAlgHom`), commuting with `Superalgebra.evenToBodyQuotient`.
4. Characterizations of units in a supercommutative `R`-superalgebra with `2` invertible via even projections and via the reduced body quotient, naturality of the Zariski homeomorphism `Superalgebra.primeSpectrumBodyQuotientHomeomorph`, and equivalence of `IsLocalHom` across `A`, `↥(𝒜 0)`, and `A ⧸ Superalgebra.bodyIdeal 𝒜`.
5. Explicit `[Nontrivial]` positive and negative witnesses distinguishing graded and non-graded `R`-algebra automorphisms via `PaperLib.Superalgebra.parityInvolutionGradedAlgHom` and `PaperLib.Superalgebra.shearConjEndAlgEquiv` on `(R × R) →ₗ[R] (R × R)`.

**Main definitions**

- `PaperLib.GradedAlgHom.ofIsHomogeneousLinearMap`: constructs `𝒜 →ₐᵍ[R] ℬ` from an `R`-algebra homomorphism whose underlying linear map has degree `0`.
- `PaperLib.GradedAlgHom.gradeZeroAlgHom`: functorial `R`-algebra restriction `↥(𝒜 0) →ₐ[R] ↥(ℬ 0)` on degree-`0` subalgebras.
- `PaperLib.Superalgebra.bodyQuotientRingHom`, `PaperLib.Superalgebra.bodyQuotientAlgHom`: induced reduced body ring and `R`-algebra homomorphisms.
- `PaperLib.Superalgebra.parityInvolutionGradedAlgHom`: parity involution as a graded `R`-algebra endomorphism `𝒜 →ₐᵍ[R] 𝒜`.
- `PaperLib.Superalgebra.shearProdLinearEquiv`, `PaperLib.Superalgebra.shearConjEndAlgEquiv`: unipotent shear linear equivalence and induced conjugation `R`-algebra automorphism of `(R × R) →ₗ[R] (R × R)`.

**Main results**

- `PaperLib.GradedAlgHom.isHomogeneous_toLinearMap`: underlying linear map of `𝒜 →ₐᵍ[R] ℬ` has degree `0`.
- `PaperLib.GradedAlgHom.toRingHom_gradeZeroAlgHom`: compatibility of `gradeZeroAlgHom` with `gradedZeroRingHom`.
- `PaperLib.GradedRing.isUnit_coe_gradeZero_iff`: an element of `↥(𝒜 0)` is a unit in `A` iff it is a unit in `↥(𝒜 0)`.
- `PaperLib.Superalgebra.map_bodyIdeal_le`, `PaperLib.Superalgebra.bodyIdeal_le_comap`, `PaperLib.Superalgebra.map_mem_bodyIdeal`, `PaperLib.Superalgebra.map_evenOddIdeal_le`: functoriality of the body and soul ideals along graded morphisms.
- `PaperLib.Superalgebra.evenToBodyQuotient_comp_gradeZeroAlgHom`: naturality square relating `gradeZeroAlgHom` and `bodyQuotientAlgHom` via `evenToBodyQuotient`.
- `PaperLib.Superalgebra.isUnit_iff_isUnit_evenProj`, `PaperLib.Superalgebra.isUnit_evenToBodyQuotient_iff`, `PaperLib.Superalgebra.isUnit_iff_isUnit_bodyQuotientMk`: unit characterizations when `2` is invertible.
- `PaperLib.Superalgebra.primeSpectrumBodyQuotientHomeomorph_naturality`, `PaperLib.Superalgebra.isLocalHom_toRingHom_iff_gradeZero`, `PaperLib.Superalgebra.isLocalHom_bodyQuotientAlgHom_iff_gradeZero`: Zariski spectrum naturality and `IsLocalHom` equivalences when `2` is invertible.
- `PaperLib.Superalgebra.parityInvolutionGradedAlgHom_end_prodGrading_ne_id`, `PaperLib.Superalgebra.not_isHomogeneous_shearConjEndAlgEquiv`: nontrivial graded and non-graded algebra automorphism witnesses.

**Literature-linked results**

- *theorem, exact match* — Unit reflection from a graded ring to degree 0, functorial preservation of bodyIdeal and evenOddIdeal under graded morphisms, and involutivity of parityInvolutionGradedAlgHom. (46 declarations; Leites 1980; Varadarajan 2004; Bartocci, Bruzzo & Hernández Ruipérez 1991; Manin 1997)

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Bartocci, Bruzzo & Hernández Ruipérez 1991](https://doi.org/10.1007/978-94-011-3504-7), *The Geometry of Supermanifolds*; [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*


### Maximal Homogeneous Ideals, Graded-Local Rings, and Body-Ideal Correspondence

`PaperLib.Algebra.Superalgebra.HomogeneousIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/HomogeneousIdeal.lean) · 74 public theorems · 9 definitions · 942 lines

This module develops the lattice and localization-adjacent ideal theory of graded rings and supercommutative `ZMod 2`-graded algebras:

1. **Maximal homogeneous ideals and graded Krull's theorem**: coatoms `PaperLib.HomogeneousIdeal.IsMaximal` of `HomogeneousIdeal 𝒜`, compactness of `⊤`, coatomicity of `HomogeneousIdeal 𝒜`, the unbundled predicate `PaperLib.Ideal.IsMaximalHomogeneous`, and the canonical equivalence `PaperLib.HomogeneousIdeal.maximalEquiv`.
2. **Graded-local rings (`PaperLib.GradedRing.IsLocal`)**: graded rings possessing a unique maximal homogeneous ideal `PaperLib.GradedRing.maximalHomogeneousIdeal 𝒜`, bridges to `IsLocalRing` when the classical maximal ideal is homogeneous, and characterization of homogeneous nonunits.
3. **Purely even bridges and `[Nontrivial]` witnesses**: equivalence of homogeneous and ordinary maximality/locality under `Superalgebra.purelyEvenGrading`, together with positive and negative witnesses over fields, `ℤ`, and nontrivial product rings `R × R`.
4. **Supercommutative homogeneous ideals and lattice correspondence above `bodyIdeal 𝒜`**: two-sidedness of homogeneous ideals, quotient supercommutativity on `TauCeti.GradedAlgebra.quotientPiece`, contraction `PaperLib.Superalgebra.idealEvenPart` and lifting `PaperLib.Superalgebra.liftEvenIdeal`, and the order isomorphisms `PaperLib.Superalgebra.idealAboveBodyOrderIso` and `PaperLib.Superalgebra.idealAboveBodyEquivBodyQuotient`.

**Main definitions**

- `PaperLib.HomogeneousIdeal.IsMaximal`: bundled coatom predicate for maximal homogeneous ideals.
- `PaperLib.Ideal.IsMaximalHomogeneous`: unbundled maximal homogeneous ideal predicate.
- `PaperLib.HomogeneousIdeal.maximalEquiv`: equivalence between bundled and unbundled maximal homogeneous ideals.
- `PaperLib.GradedRing.IsLocal`, `PaperLib.GradedRing.maximalHomogeneousIdeal`: graded-local semirings and their unique maximal homogeneous ideal.
- `PaperLib.Superalgebra.idealEvenPart`, `PaperLib.Superalgebra.liftEvenIdeal`, `PaperLib.Superalgebra.idealAboveBodyOrderIso`, `PaperLib.Superalgebra.idealAboveBodyEquivBodyQuotient`: contraction, lifting, and order isomorphisms among ideals of `A` above `bodyIdeal 𝒜`, ideals of `↥(𝒜 0)` above `evenOddIdeal 𝒜`, and ideals of `A ⧸ bodyIdeal 𝒜`.

**Main results**

- `PaperLib.HomogeneousIdeal.isCompactElement_top`, `PaperLib.HomogeneousIdeal.instIsCoatomic`, `PaperLib.HomogeneousIdeal.exists_le_maximal`, `PaperLib.HomogeneousIdeal.exists_maximal`: compactness of `⊤`, coatomicity, and graded Krull's theorem.
- `PaperLib.HomogeneousIdeal.isMaximal_iff_isMaximalHomogeneous`, `PaperLib.Ideal.IsMaximal.isMaximalHomogeneous`, `PaperLib.Ideal.IsHomogeneous.exists_le_isMaximalHomogeneous`: bridges between bundled and unbundled maximal homogeneous ideals.
- `PaperLib.GradedRing.mem_maximalHomogeneousIdeal_iff_not_isUnit_of_mem`, `PaperLib.GradedRing.isLocal_of_isLocalRing_of_isHomogeneous`: unit criterion and local-ring bridges.
- `PaperLib.Superalgebra.isHomogeneous_purelyEvenGrading`, `PaperLib.Superalgebra.isMaximalHomogeneous_purelyEvenGrading_iff`, `PaperLib.Superalgebra.isLocal_purelyEvenGrading_iff`: purely even grading bridges and concrete witnesses.
- `PaperLib.Superalgebra.isTwoSided_of_isHomogeneous`, `PaperLib.Superalgebra.instIsSuperCommutativeQuotientPiece`, `PaperLib.Superalgebra.isHomogeneous_of_bodyIdeal_le`, `PaperLib.Superalgebra.isTwoSided_of_bodyIdeal_le`: two-sidedness of homogeneous ideals and supercommutativity of graded quotients.

**Literature-linked results**

- *theorem, exact match* — Coatomicity of HomogeneousIdeal (graded Krull theorem), homogeneous nonunit characterization of graded-local rings, and order isomorphism between ideals of A containing bodyIdeal and ideals of A_0 containing A_1^2. (77 declarations; Leites 1980; Varadarajan 2004; Bartocci, Bruzzo & Hernández Ruipérez 1991; Bourbaki 1998)

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Bartocci, Bruzzo & Hernández Ruipérez 1991](https://doi.org/10.1007/978-94-011-3504-7), *The Geometry of Supermanifolds*; [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*


### Superinvolutions, Graded Involutions, and Four-Subspace Decompositions

`PaperLib.Algebra.Superalgebra.Involution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Involution.lean) · 103 public theorems · 19 definitions · 1,003 lines

This module develops the general structure theory of superinvolutions and graded involutions (unified as `SharpKind`-indexed sharp involutions) on non-unital and unital associative `ZMod 2`-graded algebras over a commutative ring `R`, together with their canonical four-subspace eigenspace-parity decomposition when `2` is invertible in `R`, canonical parity superinvolutions on supercommutative algebras and exterior algebras, and `[Nontrivial]` separating witnesses.

**Main declarations**

- `Superalgebra.SharpKind`, `Superalgebra.sharpSign`: two-valued selector distinguishing superinvolutions (`.super`) from graded involutions (`.graded`) and its sign bicharacter on `ZMod 2`.
- `Superalgebra.IsSuperinvolution`, `Superalgebra.IsGradedInvolution`, `Superalgebra.IsSharpInvolution`: Koszul-signed superinvolutions, unsigned graded involutions, and their unified `SharpKind`-indexed predicate with `isSharpInvolution_iff` characterization.
- `Superalgebra.sharpComponent`, `Superalgebra.sharpPieceIndex`, `Superalgebra.sharpPiece`, `Superalgebra.sharpPieceParity`, `Superalgebra.sharpPieceSign`: joint parity and `±1`-eigenspace submodules `A_0^+`, `A_0^-`, `A_1^+`, `A_1^-` indexed both by `ZMod 2 × ZMod 2` and by `Fin 4`.
- `Superalgebra.sharpProj`, `Superalgebra.iSupIndep_sharpPiece`, `Superalgebra.iSup_sharpPiece_eq_top`, `Superalgebra.decompositionSharpPiece`, `Superalgebra.finrank_eq_sum_finrank_sharpPiece`: explicit `R`-linear projections onto the four sharp pieces when `IsUnit (2 : R)`, internal `Fin 4`-graded direct-sum decomposition, and finite rank additivity.
- `Superalgebra.subalgebraGrading`, `Superalgebra.decompositionSubalgebraGrading`, `Superalgebra.IsSharpInvolution.subalgebra_restriction`: induced `ZMod 2`-grading and restriction of a sharp involution to a homogeneous `h`-invariant `NonUnitalSubalgebra R A`.
- `Superalgebra.isSuperinvolution_parityInvolution_of_supercomm`, `Superalgebra.isSuperinvolution_parityInvolution`, `Superalgebra.isSuperinvolution_parityInvolution_exteriorAlgebra`: the canonical parity involution on any supercommutative graded ring (and on `ExteriorAlgebra R M`) is a superinvolution whose four sharp pieces are `𝒜 0`, `⊥`, `⊥`, `𝒜 1`.
- `Superalgebra.checkerboardGrading`, `Superalgebra.instGradedAlgebraCheckerboardGrading`, `Superalgebra.matrixTransposeLinearMap`: canonical checkerboard `ZMod 2`-superalgebra grading on `Matrix (Fin 2) (Fin 2) R` and `R`-linear matrix transpose.
- `Superalgebra.isSuperinvolution_and_not_isGradedInvolution_exteriorAlgebra_rat`, `Superalgebra.isGradedInvolution_and_not_isSuperinvolution_matrix_rat`, `Superalgebra.isSuperinvolution_and_isGradedInvolution_id_rat`: separating `[Nontrivial]` witnesses on `ExteriorAlgebra ℚ (Fin 2 → ℚ)`, `Matrix (Fin 2) (Fin 2) ℚ`, and `ℚ`.

**Sources**: [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Racine 1998](https://doi.org/10.1006/jabr.1997.7412), *Primitive Superalgebras with Superinvolution*


### Grassmann Envelopes, Jordan Superalgebras, and Kantor's Double Construction

`PaperLib.Algebra.Superalgebra.JordanKantor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/JordanKantor.lean) · 75 public theorems · 20 definitions · 919 lines

Grassmann-envelope theory of Jordan superalgebras over any commutative ring `R` (including characteristic `2`) and Kantor's vector-type Jordan superalgebra `KantorDouble R A D`.

**Main declarations**

- `Superalgebra.GrassmannAlgebra`, `Superalgebra.grassmannAlgebraGrading`, `Superalgebra.GrassmannTensor`, `Superalgebra.grassmannEnvelope`, `Superalgebra.IsJordanSuperalgebra`, `Superalgebra.isJordanSuperalgebra_iff_isCommJordan_grassmannEnvelope`, `Superalgebra.IsJordanSuperalgebra.super_comm`, `Superalgebra.isJordanSuperalgebra_iff_of_equiv`.
- `Superalgebra.IsNonUnitalDerivation`, `Superalgebra.KantorDouble`, `Superalgebra.KantorDouble.isJordanSuperalgebra`, `Superalgebra.KantorDouble.not_mul_assoc_polynomial_derivative`.

**Sources**: [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; [Kac 1977](https://doi.org/10.1080/00927877708822224), *Classification of simple Z-graded Lie superalgebras and simple Jordan superalgebras*; [King & McCrimmon 1992](https://doi.org/10.1080/00927879208824334), *The Kantor construction of Jordan superalgebras*


### Left-Symmetric, Novikov, and Balinsky–Novikov Superalgebras

`PaperLib.Algebra.Superalgebra.LeftSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/LeftSymmetric.lean) · 75 public theorems · 18 definitions · 1,060 lines

Foundational theory of left-symmetric superalgebras (LSSAs), Novikov superalgebras, and Balinsky–Novikov (BN) superalgebras over a commutative ring `R`, on an internally `ZMod 2`-graded `R`-module `ℳ : ZMod 2 → Submodule R M`:

1. **Left-symmetric superalgebras (`IsLeftSymmetricSuper`)**: even bilinear multiplications with `(x, y, z) = (-1)^{ij} (y, x, z)`, representation identity (`isLeftSymmetricSuper_iff_leftMul_comm`), Lie-admissibility (`toLieSuperalgebra`), even-part restriction (`evenMul`, `isLeftSymmetric_even`), purely even reduction, and compatibility (`IsCompatibleLSSA`).
2. **Novikov superalgebras (`IsNovikovSuper`)**: left-symmetric superalgebras satisfying right super-commutativity (`IsRightSuperCommMul`), compatibility (`IsCompatibleNovikov`), inclusion from associative supercommutative superalgebras, and homogeneous basis criteria.
3. **Balinsky–Novikov superalgebras (`IsBalinskyNovikovSuper`)**: graded Balinsky–Novikov axioms, the associated superbracket `bnBracket` (for `[Invertible (2 : R)]`), the induced `LieSuperalgebra R ℳ` (`IsBalinskyNovikovSuper.toLieSuperalgebra`), compatibility (`IsCompatibleBalinskyNovikov`), and homogeneous basis criterion.
4. **Non-vacuity and separation witnesses**: concrete `(1|1)`-dimensional products on `prodGrading R R R` (`novikovProdMul`, `leftUnitProdMul`, `bnOnlyProdMul`).

**Main declarations**

- `Superalgebra.evenMul`, `Superalgebra.IsLeftSymmetricSuper`, `Superalgebra.isLeftSymmetricSuper_iff_leftMul_comm`, `Superalgebra.IsLeftSymmetricSuper.isLieAdmissibleSuper`, `Superalgebra.IsLeftSymmetricSuper.toLieSuperalgebra`, `Superalgebra.IsLeftSymmetricSuper.isLeftSymmetric_even`, `Superalgebra.isLeftSymmetricSuper_purelyEvenGrading_iff`, `Superalgebra.IsCompatibleLSSA`.
- `Superalgebra.IsRightSuperCommMul`, `Superalgebra.IsNovikovSuper`, `Superalgebra.IsCompatibleNovikov`, `Superalgebra.IsAssociativeSuper.isNovikovSuper_of_isSuperCommutativeMul`, `Superalgebra.isLeftSymmetricSuper_of_basis`, `Superalgebra.isNovikovSuper_of_basis`.
- `Superalgebra.IsBalinskyNovikovSuper`, `Superalgebra.bnBracket`, `Superalgebra.IsBalinskyNovikovSuper.toLieSuperalgebra`, `Superalgebra.IsCompatibleBalinskyNovikov`, `Superalgebra.isBalinskyNovikovSuper_of_basis`.
- `Superalgebra.novikovProdMul`, `Superalgebra.leftUnitProdMul`, `Superalgebra.bnOnlyProdMul`.

**Sources**: [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; [Musson 2012](https://doi.org/10.1090/gsm/131), *Lie Superalgebras and Enveloping Algebras*; [Burde 2006](https://doi.org/10.2478/s11533-006-0014-9), *Left-symmetric algebras, or pre-Lie algebras in geometry and physics*; [Xu 1996](https://doi.org/10.1006/jabr.1996.0356), *On Simple Novikov Algebras and Their Irreducible Modules*


### Structure and Characterizations of Supercommutative Local Superalgebras

`PaperLib.Algebra.Superalgebra.Local` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Local.lean) · 34 public theorems · 3 definitions · 675 lines

This module develops the structure theory of maximal homogeneous ideals and local superalgebras for supercommutative `ZMod 2`-graded `R`-algebras when `2` is invertible in `R`:

1. **Maximal homogeneous ideal correspondence**: every maximal `ZMod 2`-homogeneous ideal `I` of a supercommutative `R`-superalgebra `A` with `2` invertible contains `bodyIdeal 𝒜` and `𝒜 1` and satisfies `I = liftEvenIdeal 𝒜 (idealEvenPart 𝒜 I)`. Contraction `idealEvenPart 𝒜` and lifting `liftEvenIdeal 𝒜` induce canonical bijections `PaperLib.Superalgebra.maximalHomogeneousIdealEquiv` and `PaperLib.Superalgebra.maximalHomogeneousIdealBundledEquiv` with the maximal ideals of `↥(𝒜 0)`.
2. **Four-way characterization of local superalgebras**: graded-locality `PaperLib.GradedRing.IsLocal 𝒜`, locality of the commutative even subring `IsLocalRing ↥(𝒜 0)`, locality of the commutative reduced body ring `IsLocalRing (A ⧸ bodyIdeal 𝒜)`, and noncommutative ring-theoretic locality `IsLocalRing A` are all equivalent (`PaperLib.Superalgebra.isLocal_tfae`).
3. **Maximal homogeneous ideal description, residue field isomorphism, and local morphisms**: in a local supercommutative `R`-superalgebra with `2` invertible, `PaperLib.GradedRing.maximalHomogeneousIdeal 𝒜` equals `liftEvenIdeal 𝒜 (IsLocalRing.maximalIdeal ↥(𝒜 0))` and coincides as a set with `nonunits A`; the quotient `A ⧸ (PaperLib.GradedRing.maximalHomogeneousIdeal 𝒜).toIdeal` is canonically `R`-algebra isomorphic via `PaperLib.Superalgebra.quotientMaximalIdealGradeZeroAlgEquiv` to the residue field `↥(𝒜 0) ⧸ IsLocalRing.maximalIdeal ↥(𝒜 0)` (`IsLocalRing.ResidueField ↥(𝒜 0)`); and a graded `R`-algebra homomorphism `φ : 𝒜 →ₐᵍ[R] ℬ` between local superalgebras is local (`IsLocalHom`) if and only if it maps `PaperLib.GradedRing.maximalHomogeneousIdeal 𝒜` into `PaperLib.GradedRing.maximalHomogeneousIdeal ℬ`.
4. **Exterior superalgebras over local rings**: for any commutative local ring `R` with `2` invertible and any `R`-module `M`, `ExteriorAlgebra R M` is a supercommutative local `R`-superalgebra whose unique maximal homogeneous ideal is the preimage of `IsLocalRing.maximalIdeal R` along `exteriorAugmentation R M`, with `ExteriorAlgebra R (R × R)` furnishing a `[Nontrivial]` noncommutative local superalgebra with nontrivial soul ideal.

**Main definitions**

- `PaperLib.Superalgebra.maximalHomogeneousIdealEquiv`, `PaperLib.Superalgebra.maximalHomogeneousIdealBundledEquiv`: bijective correspondence between unbundled/bundled maximal homogeneous ideals of `A` and maximal ideals of `↥(𝒜 0)`.
- `PaperLib.Superalgebra.quotientMaximalIdealGradeZeroAlgEquiv`: canonical `R`-algebra isomorphism from the residue field `↥(𝒜 0) ⧸ IsLocalRing.maximalIdeal ↥(𝒜 0)` to `A ⧸ (PaperLib.GradedRing.maximalHomogeneousIdeal 𝒜).toIdeal`.

**Main results**

- `PaperLib.Superalgebra.instIsTwoSidedToIdealHomogeneousIdeal`: automatic two-sidedness of `I.toIdeal` for bundled homogeneous ideals `I : HomogeneousIdeal 𝒜` on supercommutative superalgebras.
- `PaperLib.Superalgebra.bodyIdeal_le_of_isMaximalHomogeneous`, `PaperLib.Superalgebra.odd_le_of_isMaximalHomogeneous`, `PaperLib.Superalgebra.liftEvenIdeal_idealEvenPart_of_isMaximalHomogeneous`: inclusion of `bodyIdeal 𝒜` and `𝒜 1` in maximal homogeneous ideals and recovery via `liftEvenIdeal`.
- `PaperLib.Superalgebra.isMaximal_idealEvenPart_of_isMaximalHomogeneous`, `PaperLib.Superalgebra.isMaximalHomogeneous_liftEvenIdeal_of_isMaximal`: preservation of maximality under contraction and lifting.
- `PaperLib.Superalgebra.isLocal_iff_isLocalRing_gradeZero`, `PaperLib.Superalgebra.isLocalRing_gradeZero_iff_bodyQuotient`, `PaperLib.Superalgebra.isLocal_iff_isLocalRing_bodyQuotient`, `PaperLib.Superalgebra.isLocalRing_iff_gradeZero`, `PaperLib.Superalgebra.isLocal_iff_isLocalRing`, `PaperLib.Superalgebra.isLocal_tfae`: four-way local superalgebra equivalences and `List.TFAE` summary.
- `PaperLib.Superalgebra.isLocalRing_gradeZero_of_isLocal`, `PaperLib.Superalgebra.isLocalRing_bodyQuotient_of_isLocal`, `PaperLib.Superalgebra.isLocalRing_of_isLocal`: promotion helpers from `PaperLib.GradedRing.IsLocal 𝒜`.
- `PaperLib.Superalgebra.toIdeal_maximalHomogeneousIdeal_eq_liftEvenIdeal`, `PaperLib.Superalgebra.idealEvenPart_maximalHomogeneousIdeal`, `PaperLib.Superalgebra.mem_maximalHomogeneousIdeal_iff_evenProj_mem`, `PaperLib.Superalgebra.mem_maximalHomogeneousIdeal_iff_not_isUnit`, `PaperLib.Superalgebra.coe_maximalHomogeneousIdeal_eq_nonunits`: explicit descriptions of `PaperLib.GradedRing.maximalHomogeneousIdeal 𝒜`.
- `PaperLib.Superalgebra.isField_quotient_maximalHomogeneousIdeal`, `PaperLib.Superalgebra.isLocalHom_iff_map_maximalHomogeneousIdeal_le`, `PaperLib.Superalgebra.isLocalHom_iff_forall_mem_maximalHomogeneousIdeal`: field property of the quotient and `IsLocalHom` criteria on maximal homogeneous ideals.
- `PaperLib.Superalgebra.isLocal_exteriorAlgebra`, `PaperLib.Superalgebra.toIdeal_maximalHomogeneousIdeal_exteriorAlgebra`, `PaperLib.Superalgebra.exists_local_exteriorAlgebra_evenOddIdeal_ne_bot`: locality and maximal homogeneous ideal of `ExteriorAlgebra R M` and `[Nontrivial]` rank-two soul witness.

**Literature-linked results**

- *theorem, exact match* — Containment of odd elements in every maximal homogeneous ideal when 2 is a unit, equivalence of graded-locality of A, classical locality of A, locality of A_0, and locality of A / bodyIdeal, and nilpotence of finitely generated odd components. (35 declarations; Leites 1980; Varadarajan 2004; Bartocci, Bruzzo & Hernández Ruipérez 1991; Manin 1997)

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Bartocci, Bruzzo & Hernández Ruipérez 1991](https://doi.org/10.1007/978-94-011-3504-7), *The Geometry of Supermanifolds*; [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*


### Nilpotent Binomial Series, Laurent Superpowers, and Grassmann Pair Sums

`PaperLib.Algebra.Superalgebra.NilpotentBinomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/NilpotentBinomial.lean) · 39 public theorems · 12 definitions · 874 lines

Finite binomial series `(1 + y) ^ r` for nilpotent elements in algebras over binomial rings, half-integer Laurent and polynomial superpowers `(T^2 + y) ^ (n + 1/2)` with polynomiality criteria and double-factorial degree-one coefficients, power expansions and nonvanishing of the Grassmann pair sum `∑ i, θᵢ θ̄ᵢ` in `SemiFreeAlgebra`, and the quadratic differential Grassmann identity for even superderivations, all proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Algebra.Superalgebra.nilpotentBinomial`, `PaperLib.Algebra.Superalgebra.nilpotentBinomial_add`, `PaperLib.Algebra.Superalgebra.nilpotentBinomial_natCast`, `PaperLib.Algebra.Superalgebra.nilpotentBinomial_half_sq`, `PaperLib.Algebra.Superalgebra.nilpotentBinomial_half_int_sq`, `PaperLib.Algebra.Superalgebra.laurentSuperPower`, `PaperLib.Algebra.Superalgebra.laurentSuperPower_sq`, `PaperLib.Algebra.Superalgebra.laurentSuperPower_mem_range_toLaurent_iff`, `PaperLib.Algebra.Superalgebra.polySuperPower`, `PaperLib.Algebra.Superalgebra.toLaurent_polySuperPower`, `PaperLib.Algebra.Superalgebra.polySuperPower_sq`, `PaperLib.Algebra.Superalgebra.coeff_polySuperPower_one`, `PaperLib.Algebra.Superalgebra.grassmannPair`, `PaperLib.Algebra.Superalgebra.grassmannPairSum`, `PaperLib.Algebra.Superalgebra.grassmannPairSum_pow`, `PaperLib.Algebra.Superalgebra.grassmannPairSum_pow_succ_eq_zero`, `PaperLib.Algebra.Superalgebra.grassmannPairSum_pow_top`, `PaperLib.Algebra.Superalgebra.grassmannPairSum_pow_ne_zero`, `PaperLib.Algebra.Superalgebra.polySuperPower_grassmannPairSum_coeff_one`, `PaperLib.Algebra.Superalgebra.differential_grassmann_identity_of_sq_zero`, `PaperLib.Algebra.Superalgebra.differential_grassmann_identity`

**Sources**: [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*


### Functorial Odd Dual Extensions and Superconformal Coadjoint Calculus

`PaperLib.Algebra.Superalgebra.OddDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/OddDual.lean) · 58 public theorems · 13 definitions · 924 lines

Constructs the functorial odd dual superalgebra extension `PaperLib.Superalgebra.OddDual 𝒜` (`A[θ] / (θ²)`) of any `ZMod 2`-graded `R`-superalgebra `(A, 𝒜)`, its canonical `ZMod 2`-grading `oddDualGrading`, and its preservation of Koszul supercommutativity. Iterating the functor twice on a purely even commutative `R`-algebra constructs the four-component Grassmann algebra `PaperLib.Superalgebra.Grassmann2 R B` with two independent anticommuting odd generators `e₁, e₂` satisfying `e₁ * e₂ ≠ 0`. Equips `OddDual 𝒜` with the lifted even derivation `oddDualLiftDeriv`, the odd superderivative `superDeriv` (`D² = ∂`), the superconformal constraint `D x̃ = θ̃ * D θ̃`, the bosonic super-Schwarzian bridge to `Dynamics.schwarzian`, and the component expansion of the infinitesimal super-coadjoint operator, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Superalgebra.OddDual`, `PaperLib.Superalgebra.oddDualGrading`, `PaperLib.Superalgebra.instGradedAlgebraOddDual`, `PaperLib.Superalgebra.instIsSuperCommutativeOddDual`: functorial odd dual superalgebra extension.
- `PaperLib.Superalgebra.Grassmann2`, `PaperLib.Superalgebra.grassmann2Grading`, `PaperLib.Superalgebra.grassmann2Gen1`, `PaperLib.Superalgebra.grassmann2Gen2`: 4-component Grassmann extension with two independent odd generators.
- `PaperLib.Superalgebra.oddDualLiftDeriv`, `PaperLib.Superalgebra.superDeriv`: lifted even derivation and odd superderivative on `OddDual 𝒜`.
- `PaperLib.Superalgebra.superCoadjointOp`, `PaperLib.Superalgebra.SmoothRealFun`, `PaperLib.Superalgebra.smoothRealDeriv`, `PaperLib.Superalgebra.grassmann2SmoothDeriv`: infinitesimal super-coadjoint operator and smooth Grassmann calculus model.

**Main results**

- `PaperLib.Superalgebra.grassmann2Gen1_mul_gen2_ne_zero`: non-vanishing of `e₁ * e₂` in `Grassmann2 R B` over any nontrivial commutative `R`-algebra `B`.
- `PaperLib.Superalgebra.isSuperderivation_oddDualLiftDeriv`, `PaperLib.Superalgebra.isSuperderivation_superDeriv`, `PaperLib.Superalgebra.superDeriv_comp_self`: superderivation laws and `D² = ∂̂`.
- `PaperLib.Superalgebra.isSuperconformalPair_iff`: characterization of the superconformal constraint `D x̃ = θ̃ * D θ̃`.
- `PaperLib.Superalgebra.superCoadjointOp_components`, `PaperLib.Superalgebra.superCoadjointOp_oddCoeff_sub_naive`, `PaperLib.Superalgebra.smoothGrassmann2_coadjoint_discrepancy_ne_zero`: exact component expansion of `superCoadjointOp` and smooth Grassmann non-vanishing witness for the `ε ∂u` discrepancy.
- `PaperLib.Superalgebra.superSchwarzian_bosonic_eq_half_schwarzian`: bosonic super-Schwarzian reduction to `(1 / 2) * Dynamics.schwarzian`.

**Sources**: [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Ovsienko & Tabachnikov 2004](https://doi.org/10.1017/cbo9780511543142), *Projective Differential Geometry Old and New*


### Semi-Alternative, Assosymmetric, Perm, and Lie-Admissible Superalgebras

`PaperLib.Algebra.Superalgebra.SemiAlternative.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/SemiAlternative/Basic.lean) · 35 public theorems · 8 definitions · 638 lines

Variety predicates, Lie-admissible superalgebra bridges, the structural inclusion chain, and characteristic-sharp characterization theorems for non-associative superalgebras `(M, ℳ, mul)` over an arbitrary commutative ring `R`:

1. Core variety predicates: `IsAssociativeSuper`, `IsSuperCommutativeMul`, `IsSemiAlternativeSuper`, `IsAssosymmetricSuper`, `IsPermSuper`, and `IsLieAdmissibleSuper`, together with reductions to `LinearMap.IsAssociative`, `LinearMap.IsLieAdmissible`, and `Superalgebra.IsSuperCommutative`, and the Lie superalgebra constructions `IsLieAdmissibleSuper.toLieSuperalgebra` and `IsLieAdmissibleSuper.toNormLieSuperalgebra`.
2. Characteristic-free inclusion chain: `IsAssociativeSuper ∧ IsSuperCommutativeMul → IsPermSuper → IsAssociativeSuper → IsAssosymmetricSuper → IsSemiAlternativeSuper`, together with `IsAssosymmetricSuper → IsLieAdmissibleSuper`.
3. General expansion `superJacobiatorHom_unnormSuperComm` of the graded Jacobiator into six Koszul-signed associators, and the sharp `[Invertible (3 : R)]` characterizations:
- `isAssociativeSuper_of_isSemiAlternativeSuper_of_isSuperCommutativeMul`
- `isAssosymmetricSuper_iff_isSemiAlternativeSuper_and_isLieAdmissibleSuper`

**Main declarations**

- `Superalgebra.unnormSuperComm_purelyEvenGrading`: `unnormSuperComm` agrees with `LinearMap.commBracket` on `purelyEvenGrading`.
- `Superalgebra.IsAssociativeSuper`, `Superalgebra.IsSuperCommutativeMul`, `Superalgebra.IsSemiAlternativeSuper`, `Superalgebra.IsAssosymmetricSuper`, `Superalgebra.IsPermSuper`, `Superalgebra.IsLieAdmissibleSuper`, `Superalgebra.IsLieAdmissibleSuper.toLieSuperalgebra`, `Superalgebra.IsLieAdmissibleSuper.toNormLieSuperalgebra`: superalgebra variety predicates and Lie bridges.
- `Superalgebra.IsPermSuper.of_isAssociativeSuper_of_isSuperCommutativeMul`, `Superalgebra.IsPermSuper.isAssociativeSuper`, `Superalgebra.IsAssociativeSuper.isAssosymmetricSuper`, `Superalgebra.IsAssosymmetricSuper.isSemiAlternativeSuper`, `Superalgebra.IsAssosymmetricSuper.isLieAdmissibleSuper`: characteristic-free inclusions.
- `Superalgebra.superJacobiatorHom_unnormSuperComm`, `Superalgebra.isAssociativeSuper_of_isSemiAlternativeSuper_of_isSuperCommutativeMul`, `Superalgebra.isAssosymmetricSuper_iff_isSemiAlternativeSuper_and_isLieAdmissibleSuper`, `Superalgebra.isAssosymmetricSuper_iff_isSemiAlternativeSuper_and_superComm_jacobi`: six-associator expansion and `[Invertible (3 : R)]` characterizations.

**Sources**: [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Albert 1948](https://doi.org/10.1090/s0002-9947-1948-0027750-7), *Power-associative rings*; [Kleinfeld 1957](https://doi.org/10.1090/s0002-9939-1957-0089833-6), *Assosymmetric Rings*


### Even Equivalences, Superalgebra Transport, and Semi-Alternative Cocycles

`PaperLib.Algebra.Superalgebra.SemiAlternative.Cocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/SemiAlternative/Cocycle.lean) · 78 public theorems · 10 definitions · 720 lines

Equivariance and classification machinery for non-associative superalgebras `(M, ℳ, mul)` over a commutative ring `R`:

1. Even `R`-linear equivalences `IsEvenLinearEquiv ℳ 𝒩 e`, conjugation transport `conjugateBilin e` of bilinear operations, and invariance (`↔`) of every superalgebra variety predicate (`IsAssociativeSuper`, `IsSuperCommutativeMul`, `IsSemiAlternativeSuper`, `IsAssosymmetricSuper`, `IsPermSuper`, `IsLieAdmissibleSuper`, `IsMalcevSuperBracket`) and supercommutator / Jordan decomposition.
2. Bundled superalgebra isomorphisms `SuperAlgEquiv ℳ 𝒩 mulM mulN` with `EquivLike`, `LinearEquivClass`, `@[ext]`, `@[simp]`, `@[symm]`, `@[trans]`, and variety invariance.
3. The semi-alternative cocycle set `SuperSemiAltCocycle ℳ br` (`Z²(M, br)`), its expanded eight-term characterization `mem_superSemiAltCocycle_iff_expanded`, right action `cocycleAct`, invariance under even bracket automorphisms `cocycleAct_mem_superSemiAltCocycle`, reconstruction `jordanSuperProd_mem_superSemiAltCocycle`, and the orbit-isomorphism theorem `exists_superAlgEquiv_add_iff_exists_aut`.

**Main declarations**

- `Superalgebra.IsEvenLinearEquiv`, `Superalgebra.conjugateBilin`: parity-preserving `R`-linear equivalences and bilinear conjugation transport.
- `Superalgebra.SuperAlgEquiv`: bundled even `R`-linear isomorphisms of non-associative superalgebras.
- `Superalgebra.IsSuperSemiAltCocycle`, `Superalgebra.SuperSemiAltCocycle`, `Superalgebra.mem_superSemiAltCocycle_iff_expanded`, `Superalgebra.cocycleAct`, `Superalgebra.cocycleAct_mem_superSemiAltCocycle`, `Superalgebra.jordanSuperProd_mem_superSemiAltCocycle`, `Superalgebra.exists_superAlgEquiv_add_iff_exists_aut`: `Z²(A, A)` cocycle space and the orbit-isomorphism theorem.

**Sources**: [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Kleinfeld 1957](https://doi.org/10.1090/s0002-9939-1957-0089833-6), *Assosymmetric Rings*


### Super-Symmetry, Supercommutators, Jordan Superproducts, and Graded Sagle Identity

`PaperLib.Algebra.Superalgebra.SemiAlternative.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/SemiAlternative/Operators.lean) · 75 public theorems · 11 definitions · 948 lines

Foundational bilinear operators and Koszul-signed defect expressions on an arbitrary `R`-superspace `ℳ : ZMod 2 → Submodule R M` over a commutative ring `R`:

1. Super-symmetric (`IsSuperSymmBilin`) and super-skew-symmetric (`IsSuperSkewBilin`) bilinear maps, with closure rules and reductions on `purelyEvenGrading`.
2. Unnormalized supercommutator (`unnormSuperComm`) and Jordan superproduct (`unnormJordanSuperProd`) over any `[CommRing R]`, together with their normalized counterparts `superComm` and `jordanSuperProd` and the decomposition `superComm + jordanSuperProd = mul` when `[Invertible (2 : R)]`.
3. Homogeneous and projected graded Jacobiators (`superJacobiatorHom`, `superJacobiator`), the Koszul-signed four-variable Sagle defect (`superSagleDefectHom`, `superSagleDefect`), Malcev superbrackets (`IsMalcevSuperBracket`), and the characteristic-free embedding from super-Jacobi and `LieSuperalgebra R ℒ` into Malcev superbrackets (`superSagleDefectHom_eq_zero_of_superJacobi`, `LieSuperalgebra.isMalcevSuperBracket`).

**Main declarations**

- `Superalgebra.isHomogeneousBilinearMap_zero_purelyEvenGrading`: every `R`-bilinear map on `purelyEvenGrading R M` is even.
- `Superalgebra.IsSuperSymmBilin`, `Superalgebra.IsSuperSkewBilin`, `Superalgebra.unnormSuperComm`, `Superalgebra.unnormJordanSuperProd`, `Superalgebra.superComm`, `Superalgebra.jordanSuperProd`: bilinear supercommutator and Jordan superproduct decompositions.
- `Superalgebra.superJacobiatorHom`, `Superalgebra.superJacobiator`, `Superalgebra.superSagleDefectHom`, `Superalgebra.superSagleDefect`, `Superalgebra.IsMalcevSuperBracket`, `Superalgebra.superSagleDefectHom_eq_zero_of_superJacobi`, `Superalgebra.isMalcevSuperBracket_of_superJacobi`, `LieSuperalgebra.isMalcevSuperBracket`: graded Jacobiator, graded Sagle identity, and Lie embedding into Malcev superbrackets.

**Sources**: [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Sagle 1961](https://doi.org/10.1090/s0002-9947-1961-0143791-x), *Malcev algebras*


### Separation, Non-Vacuity, and Characteristic-`3` Sharpness Witnesses

`PaperLib.Algebra.Superalgebra.SemiAlternative.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/SemiAlternative/Witnesses.lean) · 17 public theorems · 7 definitions · 574 lines

Concrete `Nontrivial` families separating every step of the superalgebra inclusion chain and witnessing characteristic sharpness and cocycle reconstruction:

1. `dualGrassmannMul R`: associative, supercommutative, and nonzero `IsPermSuper` on `R × R`.
2. `rightDropMul R`: `IsAssociativeSuper` yet neither `IsPermSuper` nor `IsSuperCommutativeMul`.
3. `s14Mul R`: `IsAssosymmetricSuper` yet non-associative, plus a nonzero `SuperSemiAltCocycle` witness over any nontrivial commutative ring `R` in which `2` is invertible via `jordanSuperProd_mem_superSemiAltCocycle`.
4. `cyclicFiveMul R`: `IsSemiAlternativeSuper` everywhere, non-assosymmetric when `Nontrivial R`, non-Lie-admissible when `(3 : R) ≠ 0`, and Lie-admissible over `ZMod 3`.
5. `charThreeSuperCommMul`: `IsSuperCommutativeMul ∧ IsSemiAlternativeSuper ∧ ¬ IsAssociativeSuper` over `ZMod 3`.
6. `a05Bracket R`: `(1, 2)`-graded `IsMalcevSuperBracket` everywhere, non-Lie when `(2 : R) ≠ 0`.
7. `nonMalcevSkewBracket R`: even super-skew bracket failing Sagle's identity when `Nontrivial R`.

**Main declarations**

- `Superalgebra.dualGrassmannMul`, `Superalgebra.dualGrassmannMul_isPermSuper`
- `Superalgebra.rightDropMul`, `Superalgebra.rightDropMul_isAssociativeSuper_not_isPermSuper`
- `Superalgebra.s14Mul`, `Superalgebra.s14Mul_isAssosymmetricSuper_not_isAssociativeSuper`, `Superalgebra.s14Mul_jordanSuperProd_mem_superSemiAltCocycle`
- `Superalgebra.cyclicFiveMul`, `Superalgebra.cyclicFiveMul_isSemiAlternativeSuper_not_isAssosymmetricSuper`, `Superalgebra.cyclicFiveMul_not_isLieAdmissibleSuper`, `Superalgebra.cyclicFiveMul_zmod3_sharpness`
- `Superalgebra.charThreeSuperCommMul`, `Superalgebra.charThreeSuperCommMul_sharpness`
- `Superalgebra.a05Bracket`, `Superalgebra.a05Bracket_isMalcevSuperBracket`
- `Superalgebra.nonMalcevSkewBracket`, `Superalgebra.nonMalcevSkewBracket_not_isMalcevSuperBracket`

**Sources**: [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Kleinfeld 1957](https://doi.org/10.1090/s0002-9939-1957-0089833-6), *Assosymmetric Rings*; [Sagle 1961](https://doi.org/10.1090/s0002-9947-1961-0143791-x), *Malcev algebras*


### Square-Zero Superalgebras, Dual Grassmann Isomorphism, and Sharpness Witnesses

`PaperLib.Algebra.Superalgebra.SquareZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/SquareZero.lean) · 59 public theorems · 6 definitions · 1,059 lines

This module develops the characteristic-free superalgebra theory of trivial square-zero extensions `TrivSqZeroExt R M = R ⊕ M`, proves the graded `R`-algebra isomorphism between the rank-one exterior superalgebra `ExteriorAlgebra R R` and `DualNumber R`, and constructs separation and sharpness witnesses for homogeneous ideals and local superalgebras:

1. **Square-zero superalgebras (`PaperLib.TrivSqZeroExt.superGrading`)**: computable `ZMod 2` decomposition `(R × {0}) ⊕ ({0} × M)` and `GradedAlgebra` instance over `[CommSemiring R]`, Koszul supercommutativity over `[CommRing R]` without `[Invertible (2 : R)]`, degree-`0` equivalence `PaperLib.TrivSqZeroExt.gradeZeroAlgEquiv`, `bodyIdeal = kerIdeal R M`, `evenOddIdeal = ⊥`, and graded retraction `PaperLib.TrivSqZeroExt.evenProjGradedAlgHom`.
2. **Dual Grassmann isomorphism (`PaperLib.Superalgebra.exteriorSelfAlgEquiv`)**: equality of `bodyIdeal` on `DualNumber R` with `Ideal.span {DualNumber.eps}` and mutually inverse graded `R`-algebra homomorphisms `PaperLib.Superalgebra.exteriorSelfGradedAlgHom` and `PaperLib.Superalgebra.exteriorSelfSymmGradedAlgHom`.
3. **Characteristic-free local superalgebra structure**: over any `[CommRing R] [IsLocalRing R]`, homogeneity of `IsLocalRing.maximalIdeal`, `PaperLib.GradedRing.IsLocal`, and descriptions of `PaperLib.GradedRing.maximalHomogeneousIdeal` as `IsLocalRing.maximalIdeal`, `comap (fstHom R R M)`, and `Ideal.map (algebraMap R _) (IsLocalRing.maximalIdeal R) ⊔ kerIdeal`.
4. **Sharpness witnesses**: nonzero proper homogeneous, non-maximal homogeneous `⊥`, and non-homogeneous `(inl r + eps)` ideals in `DualNumber R`; non-locality of `DualNumber (R × R)` over `R × R`; and the group superalgebra `AddMonoidAlgebra K (ZMod 2)` over any field `K`, which is graded-local with maximal homogeneous ideal `⊥` and body ideal `⊤`, is neither supercommutative nor local when `(2 : K) ≠ 0`, and is supercommutative in characteristic `2`.

**Main definitions**

- `PaperLib.TrivSqZeroExt.superGrading`, `PaperLib.TrivSqZeroExt.instDecompositionSuperGrading`, `PaperLib.TrivSqZeroExt.instGradedAlgebraSuperGrading`, `PaperLib.TrivSqZeroExt.instIsSuperCommutativeSuperGrading`: canonical `ZMod 2`-superalgebra structure and characteristic-free supercommutativity on `TrivSqZeroExt R M`.
- `PaperLib.TrivSqZeroExt.gradeZeroAlgEquiv`, `PaperLib.TrivSqZeroExt.evenProjGradedAlgHom`: even subalgebra isomorphism and graded even projection on `TrivSqZeroExt R M`.
- `PaperLib.Superalgebra.exteriorSelfAlgEquiv`, `PaperLib.Superalgebra.exteriorSelfGradedAlgHom`, `PaperLib.Superalgebra.exteriorSelfSymmGradedAlgHom`: graded `R`-algebra isomorphism between `ExteriorAlgebra R R` and `DualNumber R`.

**Main results**

- `PaperLib.TrivSqZeroExt.bodyIdeal_superGrading_eq_kerIdeal`, `PaperLib.TrivSqZeroExt.evenOddIdeal_superGrading_eq_bot`, `PaperLib.TrivSqZeroExt.bodyIdeal_dualNumber_eq_span_eps`: body and soul ideals of square-zero superalgebras and dual numbers.
- `PaperLib.TrivSqZeroExt.isHomogeneous_maximalIdeal_trivSqZeroExt`, `PaperLib.TrivSqZeroExt.instIsLocalSuperGrading`, `PaperLib.TrivSqZeroExt.toIdeal_maximalHomogeneousIdeal_superGrading_eq_maximalIdeal`, `PaperLib.TrivSqZeroExt.toIdeal_maximalHomogeneousIdeal_superGrading_eq_comap`, `PaperLib.TrivSqZeroExt.toIdeal_maximalHomogeneousIdeal_superGrading_eq_sup`: characteristic-free local superalgebra structure on `TrivSqZeroExt R M`.
- `PaperLib.Superalgebra.exists_ne_bot_ne_top_isHomogeneous_dualNumber`, `PaperLib.Superalgebra.not_isMaximalHomogeneous_bot_dualNumber`, `PaperLib.Superalgebra.not_isHomogeneous_span_inl_add_eps`, `PaperLib.Superalgebra.not_isHomogeneous_span_two_add_eps_int`, `PaperLib.Superalgebra.not_isLocal_superGrading_dualNumber_prod`: dual-number ideal and product non-locality witnesses.
- `PaperLib.Superalgebra.isLocal_addMonoidAlgebra_zmod_two`, `PaperLib.Superalgebra.maximalHomogeneousIdeal_addMonoidAlgebra_zmod_two`, `PaperLib.Superalgebra.bodyIdeal_addMonoidAlgebra_zmod_two`, `PaperLib.Superalgebra.not_bodyIdeal_le_maximalHomogeneousIdeal_addMonoidAlgebra_zmod_two`, `PaperLib.Superalgebra.not_isSuperCommutative_addMonoidAlgebra_zmod_two`, `PaperLib.Superalgebra.not_isLocalRing_addMonoidAlgebra_zmod_two`, `PaperLib.Superalgebra.isSuperCommutative_addMonoidAlgebra_zmod_two_of_char_two`: group superalgebra `AddMonoidAlgebra K (ZMod 2)` sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Characteristic-free Koszul supercommutativity of TrivSqZeroExt R M, identification of its body ideal with {0} x M, graded algebra isomorphism Lambda_R(R) ~= R[eps]/(eps^2), and characteristic-2 sharpness counterexamples. (63 declarations; Leites 1980; Varadarajan 2004; Bartocci, Bruzzo & Hernández Ruipérez 1991; Bourbaki 1998)

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Bartocci, Bruzzo & Hernández Ruipérez 1991](https://doi.org/10.1007/978-94-011-3504-7), *The Geometry of Supermanifolds*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*


### Supercommutative Differential Graded Algebras, Semi-Free Models, and Augmentations

`PaperLib.Algebra.Superalgebra.SuperCDGA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/SuperCDGA.lean) · 89 public theorems · 29 definitions · 1,026 lines

`ZMod 2`-graded supercommutative differential graded algebras (super-CDGAs), cohomology and augmentations, canonical semi-free models `SemiFreeAlgebra R ι₀ ι₁`, coordinate shifts and linearized differentials, the finite-dimensional Nullstellensatz augmentation theorem, functoriality along generator maps, and a `ℤ`-graded counterexample.

**Main declarations**

- `IsSuperDGAlgebra`, `superCycles`, `superBoundaries`, `SuperCohomology`, `subsingleton_superCohomology_iff_one_mem_range`, `IsSuperAugmentation`, `nontrivial_superCohomology_of_isSuperAugmentation`, `IsSuperDGAlgebra.map_pow_of_mem_zero`, `IsSuperDGAlgebra.one_mem_range_of_map_eq_one_add_nilpotent`
- `SemiFreeAlgebra`, `semiFreeGrading`, `evenGen`, `oddGen`, `semiFreeBodyProj`, `semiFreeEvenIncl`, `ker_semiFreeBodyProj_eq_bodyIdeal`, `semiFreeEval`, `augmentationIdeal`, `augmentationLocus`, `mem_augmentationLocus_iff_isSuperAugmentation`
- `semiFreeShift`, `shiftedDiff`, `linearizedDiff`, `linearizedDiff_comp_self`, `tfae_semiFree_augmentation_finite`, `semiFreeMap`
- `intGradedCounterexampleAlgebra`, `intGradedCounterexampleDiff`, `not_exists_intGraded_augmentation_counterexample`

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological Algebra*; [Félix, Halperin & Thomas 2001](https://doi.org/10.1007/978-1-4613-0105-9), *Rational Homotopy Theory*


### Supercommutative Algebras, the Body Ideal, and the Reduced Prime Spectrum

`PaperLib.Algebra.Superalgebra.Supercommutative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Supercommutative.lean) · 43 public theorems · 5 definitions · 620 lines

This module develops the ring-theoretic and algebro-geometric foundations of supercommutative (Koszul-commutative) `ZMod 2`-graded rings and algebras. In a supercommutative graded ring `A = 𝒜 0 ⊕ 𝒜 1`, the even piece `𝒜 0` lies in the center of `A` and forms a commutative ring, whereas odd elements anticommute, satisfy `2 • x ^ 2 = 0`, and become square-zero (hence nilpotent) once `2` is invertible in a base scalar semiring.

**Main declarations**

- `Superalgebra.commute_of_mem_zero`, `Superalgebra.mem_center_of_mem_zero`: even homogeneous elements commute with all elements of `A` and lie in `Subalgebra.center R A`.
- `Superalgebra.instCommRingGradeZero`: canonical `CommRing` structure on the even subring `↥(𝒜 0)`.
- `Superalgebra.evenProj`: canonical `R`-linear retraction `A →ₗ[R] ↥(𝒜 0)` onto the even piece.
- `Superalgebra.odd_mul_odd_mem_zero`, `Superalgebra.odd_mul_odd_comm`, `Superalgebra.two_smul_sq_eq_zero_of_mem_one`: odd products lie in `𝒜 0`, odd elements anticommute, and `2 • x ^ 2 = 0` for `x ∈ 𝒜 1`.
- `Superalgebra.sq_eq_zero_of_mem_one`, `Superalgebra.isNilpotent_of_mem_one`, `Superalgebra.mul_odd_sq_eq_zero`: square-zero and nilpotency properties of odd elements when `2` is invertible.
- `Superalgebra.instIsSuperCommutativePurelyEvenGrading`, `Superalgebra.isSuperCommutative_parityGrading`: supercommutativity of purely even commutative rings and of parity coarsenings of Koszul-commutative `ℤ`-graded rings.
- `Superalgebra.isHomogeneous_bodyIdeal`, `Superalgebra.instIsTwoSidedBodyIdeal`, `Superalgebra.instCommRingQuotientBodyIdeal`: homogeneity and two-sidedness of `bodyIdeal 𝒜` and commutativity of the reduced body quotient `A ⧸ bodyIdeal 𝒜`.
- `Superalgebra.bodyQuotientMk`, `Superalgebra.evenToBodyQuotient`, `Superalgebra.evenBodyQuotientAlgEquiv`: canonical quotient `R`-algebra map, its surjective restriction `↥(𝒜 0) →ₐ[R] A ⧸ bodyIdeal 𝒜` with kernel `evenOddIdeal 𝒜`, and the induced `R`-algebra equivalence when `evenOddIdeal 𝒜 = ⊥`.
- `Superalgebra.isNilpotent_of_mem_bodyIdeal`, `Superalgebra.evenOddIdeal_le_nilradical`: nilpotency of `bodyIdeal 𝒜` and inclusion of `evenOddIdeal 𝒜` in `nilradical ↥(𝒜 0)` when `2` is invertible.
- `Superalgebra.isHomeomorph_comap_evenToBodyQuotient`, `Superalgebra.primeSpectrumBodyQuotientHomeomorph`: Zariski homeomorphism `PrimeSpectrum (A ⧸ bodyIdeal 𝒜) ≃ₜ PrimeSpectrum ↥(𝒜 0)` when `2` is invertible.
- `Superalgebra.not_isSuperCommutative_end_prodGrading`: non-supercommutativity witness on the endomorphism superalgebra of `R × R` over any nontrivial commutative ring `R`.

**Sources**: [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*


### Supercommutators, Endomorphism Lie Superalgebras, and Superderivations

`PaperLib.Algebra.Superalgebra.Supercommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Supercommutator.lean) · 50 public theorems · 3 definitions · 595 lines

This module establishes the graded Lie superalgebra identities of the Koszul supercommutator, degree additivity on graded rings and endomorphism superspaces, the submodule structure and scalar vanishing of graded superderivations, inner superderivations defined via parity twists, closure of superderivations under the endomorphism supercommutator, parity coarsening of integer-graded differential graded algebras, and explicit non-vacuity witnesses.

**Main declarations**

- `Superalgebra.supercommutator_skew`, `Superalgebra.koszulSign_smul_supercommutator_swap`: graded skew-symmetry of the Koszul supercommutator.
- `Superalgebra.supercommutator_mul_right`, `Superalgebra.supercommutator_mul_left`: graded left and right Poisson (Leibniz) identities for the supercommutator.
- `Superalgebra.supercommutator_jacobi`: the graded Jacobi identity.
- `Superalgebra.supercommutator_mem`, `Superalgebra.isHomogeneous_supercommutator`: homogeneity preservation of the supercommutator on graded rings and linear endomorphisms.
- `Superalgebra.superderivationSubmodule`: the `R`-submodule of parity-`d` superderivations.
- `Superalgebra.IsSuperderivation.map_one`, `Superalgebra.IsSuperderivation.map_algebraMap`: vanishing of superderivations on the unit and on scalars from the base semiring.
- `Superalgebra.innerSuperderivation`, `Superalgebra.isSuperderivation_innerSuperderivation`: the inner (adjoint) superderivation `b ↦ x * b - τ_d(b) * x` of a homogeneous element `x ∈ 𝒜 d`.
- `Superalgebra.IsSuperderivation.supercommutator`: closure of superderivations under the endomorphism supercommutator.
- `Superalgebra.isSuperderivation_parityGrading_of_isNonUnitalDGAlgebra`, `Superalgebra.isSuperderivation_parityGrading_of_isDGAlgebra`, `Superalgebra.supercommutator_eq_zero_of_isNonUnitalDGAlgebra`: parity reduction of `ℤ`-graded differential graded algebras to odd square-zero superderivations.
- `Superalgebra.oddNilpotentProdMap`, `Superalgebra.supercommutator_oddNilpotentProdMap_prodComm_ne_zero`, `Superalgebra.not_isSuperderivation_id_purelyEvenGrading`: nontrivial witnesses for odd endomorphism supercommutators and non-superderivations.

**Sources**: [Scheunert 1979](https://doi.org/10.1007/bfb0070929), *The Theory of Lie Superalgebras*; [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [Kac 1977](https://doi.org/10.1016/0001-8708(77)90017-2), *Lie superalgebras*


### Rectangular Supermatrices, Supertrace Cyclicity, and Parity-Flip Symmetry

`PaperLib.Algebra.Superalgebra.Supermatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Supermatrix/Basic.lean) · 84 public theorems · 8 definitions · 657 lines

This module develops rectangular `(m₁ | n₁) × (m₂ | n₂)` parity-block supermatrices `PaperLib.Superalgebra.RectSupermatrix 𝒜 m₁ n₁ m₂ n₂` over a `ZMod 2`-graded `R₀`-module `𝒜 : ZMod 2 → Submodule R₀ A`, together with heterogeneous matrix multiplication `hMul`, the square ring structure on `RectSupermatrix 𝒜 m n m n`, rectangular supertrace cyclicity, Wishart power-trace duality, and the parity-flip symmetry operator `parityFlip` / `parityFlipEven`.

**Main declarations**

- `PaperLib.Superalgebra.RectSupermatrix`: `@[ext]` structure of `(m₁ | n₁) × (m₂ | n₂)` parity-block supermatrices `(P, Q, R, S)`.
- `PaperLib.Superalgebra.RectSupermatrix.toMatrix`, `PaperLib.Superalgebra.RectSupermatrix.toMatrix_injective`, `PaperLib.Superalgebra.RectSupermatrix.instAddCommGroup`, `PaperLib.Superalgebra.RectSupermatrix.instModule`, `PaperLib.Superalgebra.RectSupermatrix.toEvenSupermatrix`: ambient block-matrix embedding, module structure, and linear equivalence with `PaperLib.Superalgebra.EvenSupermatrix`.
- `PaperLib.Superalgebra.RectSupermatrix.hMul`, `PaperLib.Superalgebra.RectSupermatrix.toMatrix_hMul`, `PaperLib.Superalgebra.RectSupermatrix.hMul_assoc`, `PaperLib.Superalgebra.RectSupermatrix.instRing`, `PaperLib.Superalgebra.RectSupermatrix.instAlgebra`: heterogeneous rectangular supermatrix multiplication, associativity, and square `R₀`-algebra structure.
- `PaperLib.Superalgebra.RectSupermatrix.rectSupertrace`, `PaperLib.Superalgebra.RectSupermatrix.supertrace`, `PaperLib.Superalgebra.RectSupermatrix.rectSupertrace_hMul_comm`, `PaperLib.Superalgebra.RectSupermatrix.supertrace_wishart_pow_eq`: rectangular supertrace, Koszul cyclicity `(M.hMul N).rectSupertrace = (N.hMul M).rectSupertrace`, and Wishart power-trace duality `((W.hMul V) ^ k).supertrace = ((V.hMul W) ^ k).supertrace` for `k ≥ 1`.
- `PaperLib.Superalgebra.RectSupermatrix.parityFlip`, `PaperLib.Superalgebra.EvenSupermatrix.parityFlipEven`, `PaperLib.Superalgebra.RectSupermatrix.parityFlip_parityFlip`, `PaperLib.Superalgebra.RectSupermatrix.parityFlip_hMul_of_bottom_zero`, `PaperLib.Superalgebra.EvenSupermatrix.parityFlipEven_berezinian`: parity-flip symmetry operator, anti-involutivity `M.parityFlip.parityFlip = -M`, bottom-zero multiplicativity, and the Berezinian inversion identity `(parityFlipEven M).berezinian = (-1) ^ |n| * M.berezinian⁻¹`.

**Sources**: [Varadarajan 2004](https://doi.org/10.1090/cln/011), *Supersymmetry for Mathematicians: An Introduction*; [DeWitt 1992](https://doi.org/10.1017/cbo9780511564000), *Supermanifolds*; [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*


### Berezin Integration, Grassmann Exponentials, and Smooth Berezin Taylor Calculus

`PaperLib.Algebra.Superalgebra.Supermatrix.BerezinIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Supermatrix/BerezinIntegral.lean) · 77 public theorems · 14 definitions · 1,148 lines

General algebraic body-soul decomposition, exterior degree filtration, even soul nilpotency, and Berezin integration by parts for `ExteriorAlgebra R M` over an arbitrary commutative ring `R`, specialized to canonical Berezin integration (`∫ ∏ p, θ_p^* θ_p = 1`), nilpotent Grassmann exponentials, Gaussian Berezin integrals, superdeterminant vanishing below top degree, and smooth Berezin Taylor calculus on `ComplexGrassmannAlgebra K = Λ_ℂ(ℂ^K ⊕ ℂ^K)` under standard Lean axioms.

**Main declarations**

- `PaperLib.Superalgebra.exteriorSoul`, `PaperLib.Superalgebra.exteriorDegLe`, `PaperLib.Superalgebra.pow_eq_zero_of_mem_evenOdd_zero_of_augmentation_eq_zero`, `PaperLib.Superalgebra.exteriorSoul_pow_eq_zero_of_mem_evenOdd_zero`, `PaperLib.Superalgebra.isNilpotent_exteriorSoul_of_mem_evenOdd_zero`: body-soul decomposition, degree filtration, and sharp even nilpotency on `ExteriorAlgebra R M` over an arbitrary commutative ring `R`.
- `PaperLib.Superalgebra.topIntegral_eq_zero_of_mem_exteriorDegLe`, `PaperLib.Superalgebra.topIntegral_contractLeft_eq_zero`, `PaperLib.Superalgebra.topIntegral_contractLeft_mul_add`, `PaperLib.Superalgebra.topIntegral_contractLeft_mul_of_even`, `PaperLib.Superalgebra.topIntegral_contractLeft_mul_of_odd`: sub-top vanishing and Berezin integration by parts for `Module.Basis.topIntegral` over an arbitrary commutative ring `R`.
- `PaperLib.Superalgebra.grassmannBody`, `PaperLib.Superalgebra.grassmannSoul`, `PaperLib.Superalgebra.grassmannDegLe`, `PaperLib.Superalgebra.isNilpotent_soul_of_mem_zero`: body-soul split, filtration, and `s^(K+1) = 0` on `ComplexGrassmannAlgebra K`.
- `PaperLib.Superalgebra.grassmannExp`, `PaperLib.Superalgebra.grassmannEvenExp`, `PaperLib.Superalgebra.grassmannExp_add`, `PaperLib.Superalgebra.grassmannEvenExp_add`: truncated and full even Grassmann exponentials.
- `PaperLib.Superalgebra.grassmannBasis`, `PaperLib.Superalgebra.berezinIntegral`, `PaperLib.Superalgebra.berezinIntegral_map`, `PaperLib.Superalgebra.berezinIntegral_contractLeft_eq_zero`, `PaperLib.Superalgebra.berezinIntegral_contractLeft_mul_add`: canonical Berezin integral (`∫ ∏ p, θ_p^* θ_p = 1`), determinant change of variables, and integration by parts.
- `PaperLib.Superalgebra.grassmann_oddPairs_pow_ne_zero`, `PaperLib.Superalgebra.berezinIntegral_exp_oddPairs`, `PaperLib.Superalgebra.berezinIntegral_exp_quadratic`, `PaperLib.Superalgebra.berezinIntegral_exp_quadratic_smul`, `PaperLib.Superalgebra.berezinIntegral_exp_quadratic_complex`: sharpness of even nilpotency and Gaussian Berezin integral formulas.
- `PaperLib.Superalgebra.berezinian_pow_mem_grassmannDegLe`, `PaperLib.Superalgebra.berezinIntegral_sdet_pow_eq_zero_of_lt`: Berezinian degree bound and vanishing.
- `PaperLib.Superalgebra.grassmannTaylorEval`, `PaperLib.Superalgebra.grassmannTaylorEval_exp`, `PaperLib.Superalgebra.grassmannTaylorEval_poly`, `PaperLib.Superalgebra.grassmannTaylorEval_mul`: Taylor evaluation and product rule.

**Sources**: [DeWitt 1992](https://doi.org/10.1017/cbo9780511564000), *Supermanifolds*; [Rogers 2007](https://doi.org/10.1142/1878), *Supermanifolds*; [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*


### Berezin Second-Kind Graded Involution, Complex Grassmann Algebra, and Supermatrix Adjoints

`PaperLib.Algebra.Superalgebra.Supermatrix.Conjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Supermatrix/Conjugation.lean) · 82 public theorems · 17 definitions · 850 lines

This module introduces Berezin's second-kind graded involution (`PaperLib.Superalgebra.SuperStarAlgebra`) on a `ZMod 2`-graded `R₀`-algebra `A = 𝒜 0 ⊕ 𝒜 1` over a `*`-commutative ring `R₀`, constructs the canonical `SuperStarAlgebra` instance on the complex Grassmann algebra `PaperLib.Superalgebra.ComplexGrassmannAlgebra K = Λ_ℂ(ℂ^K ⊕ ℂ^K)` via `ExteriorAlgebra.lift`, and defines supertransposition (`superTranspose`), entrywise conjugation (`conj`), and superadjoint (`superAdjoint`) on both `RectSupermatrix` and `EvenSupermatrix`.

**Main declarations**

- `PaperLib.Superalgebra.SuperStarAlgebra`, `PaperLib.Superalgebra.superStar`: typeclass for Berezin's second-kind graded involution (ring endomorphism, `R₀`-conjugate-linear, grade-preserving, involutive on `𝒜 0`, anti-involutive on `𝒜 1`).
- `PaperLib.Superalgebra.ComplexGrassmannAlgebra`, `PaperLib.Superalgebra.grassmannGrading`, `PaperLib.Superalgebra.grassmannGen`, `PaperLib.Superalgebra.grassmannConjGen`, `PaperLib.Superalgebra.instSuperStarAlgebraComplexGrassmannAlgebra`: the `2K`-generator complex Grassmann algebra, odd coordinate generators `θ_p` and `θ_p^*`, and canonical `SuperStarAlgebra` structure.
- `PaperLib.Superalgebra.RectSupermatrix.superTranspose`, `PaperLib.Superalgebra.RectSupermatrix.conj`, `PaperLib.Superalgebra.RectSupermatrix.superAdjoint`: supertranspose `⟨M.Pᵀ, M.Rᵀ, -M.Qᵀ, M.Sᵀ⟩`, entrywise conjugation, and superadjoint `M.conj.superTranspose` on rectangular supermatrices.
- `PaperLib.Superalgebra.RectSupermatrix.superAdjoint_superAdjoint`, `PaperLib.Superalgebra.RectSupermatrix.superAdjoint_hMul`, `PaperLib.Superalgebra.RectSupermatrix.parityFlip_conj`, `PaperLib.Superalgebra.RectSupermatrix.parityFlip_superAdjoint`, `PaperLib.Superalgebra.RectSupermatrix.superAdjoint_wishart_selfAdjoint`: involutivity of `superAdjoint`, anti-multiplicativity under `hMul`, commutation with `parityFlip`, and self-adjointness of Wishart products `W.hMul W.superAdjoint`.
- `PaperLib.Superalgebra.EvenSupermatrix.superTranspose`, `PaperLib.Superalgebra.EvenSupermatrix.conj`, `PaperLib.Superalgebra.EvenSupermatrix.superAdjoint`, `PaperLib.Superalgebra.EvenSupermatrix.superAdjoint_superAdjoint`, `PaperLib.Superalgebra.EvenSupermatrix.superAdjoint_mul`, `PaperLib.Superalgebra.EvenSupermatrix.parityFlipEven_conj`, `PaperLib.Superalgebra.EvenSupermatrix.parityFlipEven_superAdjoint`: square `EvenSupermatrix` counterparts.

**Sources**: [DeWitt 1992](https://doi.org/10.1017/cbo9780511564000), *Supermanifolds*; [Rogers 2007](https://doi.org/10.1142/1878), *Supermanifolds*; [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*


### Physics-Convention Bosonic Fourier Transform and Grassmann Dirac Kernel

`PaperLib.Algebra.Superalgebra.Supermatrix.GrassmannFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Supermatrix/GrassmannFourier.lean) · 18 public theorems · 9 definitions · 775 lines

Physics-convention bosonic Fourier transforms on scalar Schwartz functions and Grassmann-valued `SchwartzSuperfunction`s, Gaussian Fourier evaluation, and the Grassmann Fourier-Dirac kernel identity on `ComplexGrassmannAlgebra K` under standard Lean axioms.

**Main declarations**

- `PaperLib.Superalgebra.physFourier`, `PaperLib.Superalgebra.physFourierInv`, `PaperLib.Superalgebra.physFourierInv_physFourier`, `PaperLib.Superalgebra.physFourier_physFourierInv`, `PaperLib.Superalgebra.physFourier_gaussian`: physics-convention bosonic Fourier transform, inverse, inversion identities, and complex Gaussian evaluation on `𝓢(E, ℂ)`.
- `PaperLib.Superalgebra.physFourierSuper`, `PaperLib.Superalgebra.physFourierInvSuper`, `PaperLib.Superalgebra.physFourierInvSuper_physFourierSuper`, `PaperLib.Superalgebra.physFourierSuper_physFourierInvSuper`: coordinatewise Fourier transforms on `SchwartzSuperfunction E K`.
- `PaperLib.Superalgebra.grassmannDiracPair`, `PaperLib.Superalgebra.grassmannDiracKernel`, `PaperLib.Superalgebra.berezinIntegral_grassmannDiracKernel_tau`, `PaperLib.Superalgebra.berezinIntegral_grassmannDiracKernel`, `PaperLib.Superalgebra.berezinIntegral_grassmannDiracKernel_inv`, `PaperLib.Superalgebra.berezinIntegral_grassmannDiracKernel_self`: Grassmann Fourier-Dirac kernel and iterated Berezin reproducing identities.

**Sources**: [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*; Rudin 1991, *Functional Analysis*; [Rogers 2007](https://doi.org/10.1142/1878), *Supermanifolds*


### Schwartz Grassmann Superfunctions, Berezin-Lebesgue Integration, and Nilpotent Taylor Shifts

`PaperLib.Algebra.Superalgebra.Supermatrix.GrassmannSuperfunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Supermatrix/GrassmannSuperfunction.lean) · 98 public theorems · 16 definitions · 995 lines

Schwartz-class Grassmann-valued superfunctions `SchwartzSuperfunction E K` on a real normed space `E` taking values in `ComplexGrassmannAlgebra K`, Berezin-Lebesgue integration and integration by parts, and multivariable nilpotent Grassmann Taylor shifts under standard Lean axioms.

**Main declarations**

- `PaperLib.Superalgebra.SchwartzSuperfunction`: Schwartz-class `ComplexGrassmannAlgebra K`-valued superfunctions with coordinate coefficients in `𝓢(E, ℂ)`, point evaluation `eval`, products, directional derivatives `lineDerivOp`, Grassmann contractions `contractLeft`, and parity predicates `IsEven` and `IsOdd`.
- `PaperLib.Superalgebra.berezinLebesgueIntegral`: combined Berezin-Lebesgue integral on `E × Λ_{2K}`, translation invariance, bosonic integration by parts, and Grassmann integration by parts.
- `PaperLib.Superalgebra.prod_soul_eq_zero_of_length_gt`, `PaperLib.Superalgebra.prod_fin_soul_eq_zero_of_gt`, `PaperLib.Superalgebra.schwartzTaylorShift`, `PaperLib.Superalgebra.berezinLebesgueIntegral_schwartzTaylorShift_eq`: multivariable nilpotent Grassmann Taylor expansion and invariance of the Berezin-Lebesgue integral under soul shifts.

**Sources**: [Rogers 2007](https://doi.org/10.1142/1878), *Supermanifolds*; [DeWitt 1992](https://doi.org/10.1017/cbo9780511564000), *Supermanifolds*; [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*


### Holomorphic Berezin Superfunctions and Functorial Grassmann Evaluation

`PaperLib.Algebra.Superalgebra.Supermatrix.HolomorphicSuperfunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Superalgebra/Supermatrix/HolomorphicSuperfunction.lean) · 34 public theorems · 7 definitions · 506 lines

Functorial holomorphic Berezin superfunctions `HolomorphicSuperfunction N₀ M₁` with `N₀` complex even coordinates and `M₁` odd Grassmann coordinates, evaluated over `ComplexGrassmannAlgebra K` for any Grassmann rank `K : ℕ` via multivariable complex nilpotent Taylor expansion and ordered odd monomials, under standard Lean axioms.

**Main declarations**

- `PaperLib.Superalgebra.oddMonomial`: ordered exterior product of odd elements in `grassmannGrading K 1` indexed by `S : Finset (Fin M₁)`, with parity membership `oddMonomial_mem_grading`.
- `PaperLib.Superalgebra.evenOfScalar`: canonical scalar embedding `ℂ → ↥(grassmannGrading K 0)`.
- `PaperLib.Superalgebra.holomorphicEvenEval`: multivariable nilpotent complex Taylor evaluation of an entire function `f : (Fin N₀ → ℂ) → ℂ` on `z : Fin N₀ → ↥(grassmannGrading K 0)`, with `holomorphicEvenEval_mem_zero`, `holomorphicEvenEval_evenOfScalar`, and `grassmannBody_holomorphicEvenEval`.
- `PaperLib.Superalgebra.HolomorphicSuperfunction`: `@[ext]` structure of holomorphic Berezin superfunctions with `AddCommGroup` and `Module ℂ` instances, scalar lift `ofHolomorphic`, holomorphic multiplier `mulHolomorphic`, functorial evaluation `eval`, and non-vacuity witness.

**Sources**: [Manin 1997](https://doi.org/10.1007/978-3-662-07386-5), *Gauge Field Theory and Complex Geometry*; [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*; [Leites 1980](https://doi.org/10.1070/rm1980v035n01abeh001545), *Introduction to the theory of supermanifolds*


