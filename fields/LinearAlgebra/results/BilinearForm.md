# Bilinear Form

Area `PaperLib.LinearAlgebra.BilinearForm` of DeepMind's PaperLib: 45 modules, 2,487 public theorems, 455 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Adjoint` | 131 | Adjoint Anti-Automorphisms and Riehm's Canonical Asymmetry Operator |
| `AnisotropicCore` | 21 | Milnor–Husemoller Anisotropic Core Decomposition, Cancellation, and Uniqueness |
| `BarbellTransvection` | 106 | Rank-Two Barbell Transvections and Cyclic Cover Shifts |
| `BidegreeForm` | 99 | Bidegree Splitting of Real Bilinear Forms, Sesquilinear Correspondence, and the Levi Form |
| `BinaryEllipticQuadric` | 21 | Binary Symplectic Subquotients, Lagrangian `1`-Ovoids, and Elliptic Quadrics |
| `BinaryHeisenberg` | 95 | Skew-Symmetric Matrices over $\mathbb{F}_2$, Boolean Heisenberg Groups, and Kerdock Bases |
| `BinaryPolarSpace` | 47 | Binary Symplectic Polar Spaces and Quadratic Refinements |
| `CartanInvolution` | 45 | Linear Cartan Involutions, Weyl Unitary Slices, and Real Polar Path-Conjugacy |
| `CharTwo` | 27 | Symmetric and Alternating Bilinear Forms in Characteristic Two |
| `CotangentLagrangian` | 77 | Algebraic Lagrangian Submodules and Cotangent Graphs |
| `DirectSum` | 41 | Orthogonal Submodule Decompositions and Operator Splittings |
| `DiscriminantModuleInterop/FiniteQuadraticGaussSumBridge` | 43 | Finite Quadratic Gauss-Sum Bridge and Symmetric Bilinear Form Interoperability |
| `FiniteFieldRegularity` | 43 | Bilinear Rank, Subspace Regularity, and Counting over Finite Fields |
| `FormVariation` | 128 | Form Variations of Symmetric Bilinear Forms |
| `FrobeniusNormalForm` | 22 | Frobenius Normal Form of Integral Alternating Bilinear Forms |
| `GramBasis` | 47 | Triangular Invertibility, Gram Matrix Basis Criteria, and Group Algebra Dot Products |
| `GramDeterminant` | 17 | Gram Matrices, Gram Determinants, and Orthogonal Projections for Bilinear Forms |
| `HyperbolicSignature` | 27 | Aleksandrov–Fenchel Hyperbolic Bilinear Forms |
| `HyperbolicSplitting` | 23 | Hyperbolic Inertia Splitting for Symmetric Bilinear Forms |
| `IsotropicCount` | 13 | Isotropic Subspace Enumeration and Isotropic Homomorphism Congruences |
| `IsotropicFibration` | 72 | Isotropic Subspaces, Induced Dual Morphisms, and Weighted Averaging |
| `Kerdock` | 64 | Kerdock Sets, Calderbank–Cameron–Kantor–Seidel Construction, and Projective $2$-Designs |
| `KneserExtension` | 13 | Kneser's Extension Theorem over Local Domains and Discrete Valuation Rings |
| `LorentzianIsometry` | 55 | Classification of Orthochronous Lorentzian Isometries |
| `LorentzianParabolic` | 14 | Parabolic Lorentzian Dynamics, Stabilizers, and Classification Witnesses |
| `LorentzianSpectrum` | 72 | Spectral Properties of Real and Integral Lorentzian Isometries |
| `Metabolic` | 120 | Metabolic Bilinear Spaces, Split Recognition, and Tensor Absorption |
| `NullPolarity` | 25 | Null Polarities and the Alternating Bilinear Representation Theorem |
| `OrthogonalProjection` | 58 | Orthogonal Projections onto Definite Subspaces and Sherman–Morrison Dual Frames |
| `OrthogonalScaling` | 28 | Orthogonality-Preserving Equivalences, Symplectic Similitudes, and Finite-Field Automorphisms |
| `Otsuki` | 16 | Otsuki's Bilinear Lemma and the Gauss–Otsuki Curvature Inequality |
| `ProductSymplectic` | 30 | Product Symplectic Bilinear Forms, Tower Dimensions, and Goursat Duality |
| `QuadraticRefinement` | 79 | Integral Quadratic Refinements, Transvection Stabilizers, and Primitive Orbit Transitivity |
| `RealClosedSpectral` | 56 | Spectral Theorem and Rayleigh Quotients over Real Closed Fields |
| `RealSlice` | 68 | Real Slices, Compact Real Slices, Compatible Triples, and Orthogonal Lie Real Forms |
| `Reflexive` | 105 | Skew-Symmetric Bilinear Maps, Artin's Reflexivity Theorem, and Symmetric Squares |
| `SaekiSequence` | 54 | Isometries Rel Boundary, Boyer's Characteristic Permutation, and Saeki's Exact Sequence |
| `SpectralAlignment` | 45 | Hermitian Spectral Alignment of Real Slices and Mixed Tensor Action |
| `SubquotientReduction` | 84 | Bilinear and Symplectic Subquotient Reduction |
| `SubspaceDegeneracy` | 38 | Grassmannian Degeneracy Loci of Real Bilinear Forms |
| `SymplecticModule` | 101 | Symplectic Modules, Hyperbolic Splitting, and Symplectic Matrix Stabilization |
| `SymplecticRadicalBasis` | 45 | Symplectic-Radical Bases and Alternating Matrix Congruence Normal Forms |
| `SymplecticSplitting` | 52 | Symplectic Submodules, Isotropic Complements, and Adjoint Splittings |
| `Transvection` | 60 | Symplectic Transvections and Artin's Generation of the Symplectic Group |
| `WittExtension` | 60 | Radical Splittings and Witt's Extension Theorem for Bilinear Spaces |

### Adjoint Anti-Automorphisms and Riehm's Canonical Asymmetry Operator

`PaperLib.LinearAlgebra.BilinearForm.Adjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/Adjoint.lean) · 131 public theorems · 8 definitions · 1,007 lines

For a perfect pairing `B : LinearMap.BilinForm R M` without symmetry or skew-symmetry assumptions, every endomorphism `f : Module.End R M` admits distinct left and right adjoints governed by Riehm's canonical isometric asymmetry automorphism `B.asymmetry : M ≃ₗ[R] M` (also called the Nakayama automorphism of `B`). This module develops the algebraic calculus of left and right adjoints, Riehm's asymmetry operator, symmetry/skew-symmetry/center criteria, isometry equivariance, Gram-matrix formulas, determinant-one membership in `B.specialIsometryGroup`, and the reciprocal characteristic polynomial identity for `B.asymmetry`.

**Main declarations**

- `LinearMap.BilinForm.isPerfPair_iff_nondegenerate`, `LinearMap.BilinForm.Nondegenerate.isPerfPair`, `LinearMap.BilinForm.toPerfPair_eq_toDual`: equivalence between `B.IsPerfPair` and `B.Nondegenerate` on finite-dimensional vector spaces.
- `LinearMap.BilinForm.leftAdjoint`, `LinearMap.BilinForm.rightAdjoint`, `LinearMap.BilinForm.asymmetry`: left adjoint, right adjoint, and Riehm's canonical asymmetry automorphism `B.toPerfPair.trans B.flip.toPerfPair.symm` of a perfect pairing `B`.
- `LinearMap.BilinForm.leftAdjointAlgEquiv`, `LinearMap.BilinForm.rightAdjointAlgEquiv`, `LinearMap.BilinForm.asymmetryIsometryEquiv`: mutually inverse `R`-algebra anti-isomorphisms `Module.End R M ≃ₐ[R] (Module.End R M)ᵐᵒᵖ` and self-isometry equivalence `B.IsometryEquiv B`.
- `LinearMap.BilinForm.asymmetry_eq_refl_iff`, `LinearMap.BilinForm.asymmetry_toLinearMap_eq_neg_id_iff`, `LinearMap.BilinForm.forall_leftAdjoint_eq_rightAdjoint_iff_mem_center`, `LinearMap.BilinForm.autCongr_asymmetry`: symmetry, skew-symmetry, endomorphism-center, and isometry-equivariance characterizations of `B.asymmetry`.
- `LinearMap.BilinForm.isUnit_toMatrix`, `LinearMap.BilinForm.toMatrix_mul_toMatrix_asymmetry`, `LinearMap.BilinForm.det_asymmetry`, `LinearMap.BilinForm.asymmetry_mem_specialIsometryGroup`, `LinearMap.BilinForm.charpoly_asymmetry_symm`: Gram-matrix formula `G * Θ = Gᵀ`, determinant one, membership in `B.specialIsometryGroup`, isometric invariance of `det`/`trace`/`charpoly`, and the reciprocal characteristic polynomial identity on finite free modules.
- `LinearMap.BilinForm.upperTriBilinFinTwo`, `LinearMap.BilinForm.dotBilinFinTwo`, `LinearMap.BilinForm.exists_not_isPerfPair`: explicit asymmetric, symmetric, and non-perfect pairing witnesses.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Riehm 1974](https://doi.org/10.1016/0021-8693(74)90004-0), *The equivalence of bilinear forms*


### Milnor–Husemoller Anisotropic Core Decomposition, Cancellation, and Uniqueness

`PaperLib.LinearAlgebra.BilinearForm.AnisotropicCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/AnisotropicCore.lean) · 21 public theorems · 5 definitions · 638 lines

Over an arbitrary field `K` (including characteristic `2`, where orthogonal Witt cancellation fails for general symmetric bilinear spaces), Milnor and Husemoller proved that every finite-dimensional nondegenerate symmetric bilinear space `(V, B)` splits orthogonally into a nondegenerate symmetric anisotropic core `(A, B|_A)` and a metabolic complement `(M, B|_M)`, that metabolic summands cancel inside metabolic spaces, and that the anisotropic core is unique up to isometric equivalence.

**Main declarations**

- `LinearMap.BilinForm.exists_metabolic_plane_of_isotropic_ne_zero`: any nonzero isotropic vector `x` (`B x x = 0`) splits off a `2`-dimensional nondegenerate metabolic plane `P = K x ⊕ K y` with `1`-dimensional Lagrangian `K ∙ x` and `IsCompl P (B.orthogonal P)`.
- `LinearMap.BilinForm.exists_anisotropic_metabolic_decomposition`: existence of an orthogonal decomposition `V = A ⊕ B.orthogonal A` into an anisotropic core `A` and a metabolic summand `B.orthogonal A`.
- `LinearMap.BilinForm.IsSymm.anisotropicCoreSubmodule`, `LinearMap.BilinForm.IsSymm.anisotropicCoreForm`, `LinearMap.BilinForm.IsSymm.metabolicPartSubmodule`, `LinearMap.BilinForm.IsSymm.metabolicPartForm`, `LinearMap.BilinForm.IsSymm.anisotropicCoreDecomposition`: canonical extracted anisotropic core submodule, restricted form, metabolic complement, and isometric equivalence `B.IsometryEquiv ((hSymm.anisotropicCoreForm hnd).prod (hSymm.metabolicPartForm hnd))`.
- `LinearMap.BilinForm.isMetabolic_prod_iff_of_isMetabolic_right`, `LinearMap.BilinForm.isMetabolic_prod_iff_of_isMetabolic_left`: metabolic cancellation of metabolic orthogonal summands.
- `LinearMap.BilinForm.isMetabolic_prod_neg_iff_equivalent_of_isAnisotropic`, `LinearMap.BilinForm.exists_metabolic_prod_equivalent_iff_equivalent_of_isAnisotropic`, `LinearMap.BilinForm.exists_metabolic_prod_equivalent_iff_isMetabolic_prod_neg_of_isAnisotropic`: Milnor–Husemoller uniqueness of the anisotropic core up to isometric equivalence.

**Sources**: [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Rank-Two Barbell Transvections and Cyclic Cover Shifts

`PaperLib.LinearAlgebra.BilinearForm.BarbellTransvection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/BarbellTransvection.lean) · 106 public theorems · 14 definitions · 900 lines

Coordinate-free theory of rank-two alternating ("barbell") transvections on `R`-modules over a commutative ring, direct-sum splitting obstructions, left-shift group modules, and cyclic-cover pairing obstructions excluding symmetric pair vectors from meridian spans.

**Main declarations**

- `LinearMap.IsCuffOrthogonal`, `LinearMap.barbellTubingMap`, `LinearMap.barbellTransvectionEquiv`, `LinearMap.barbellTransvectionHom`, `LinearMap.barbellTransvectionIntHom`, `LinearMap.det_barbellTransvectionEquiv`: cuff-orthogonal pairs, rank-two barbell transvections `x ↦ x + φ₂ x • c₁ - φ₁ x • c₂`, one-parameter subgroup laws, rank-one factorization, and determinant `1`.
- `LinearMap.barbellTransvection_isometry_of_isSymm`, `LinearMap.barbellTransvectionEquiv_mem_isometryGroup`, `LinearMap.barbellTransvectionEquiv_mem_specialIsometryGroup`: symmetric bilinear form isometry.
- `LinearMap.apply_inl_not_mem_range_inl_of_snd_ne_zero`, `LinearMap.ne_prodCongr_of_snd_apply_inl_ne_zero`, `LinearMap.barbellTransvectionEquiv_apply_inl_not_mem_range_inl`, `LinearMap.barbellTransvectionEquiv_ne_prodCongr_of_inl`: direct-sum splitting obstructions.
- `LinearMap.not_mem_span_singleton_of_dual_pair`, `Finsupp.shiftLeftEquiv`, `Finsupp.shiftLeftHom`, `Finsupp.barbellShiftVec`, `Finsupp.barbellShiftCombo`, `Finsupp.barbellShiftEquiv`: left-shift group action and barbell-shifted vector independence.
- `Finsupp.cyclicPairVec`, `Finsupp.cyclicPairVec_not_mem_span_meridian`, `Finsupp.cyclicPairVec_add_not_mem_span_meridian`, `Finsupp.cyclicPairVec_sub_not_mem_span_meridian`, `Finsupp.support_cyclicPairVec`, `Finsupp.support_cyclicPairVec_add`, `Finsupp.cyclicPairVec_two_mul_eq_zero_of_charTwo`: cyclic symmetric pair vectors, meridian span exclusion, support detection, and char-`2` sharpness.
- `LinearMap.stdSplitSymmFinFour`, `LinearMap.barbellWitnessFinFour`, `LinearMap.barbellWitnessProdFinTwo`: `[Nontrivial R]` and `[CharZero R]` witnesses.

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Bidegree Splitting of Real Bilinear Forms, Sesquilinear Correspondence, and the Levi Form

`PaperLib.LinearAlgebra.BilinearForm.BidegreeForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/BidegreeForm.lean) · 99 public theorems · 19 definitions · 1,076 lines

For a complex vector space `V` equipped with a compatible real scalar action (`[AddCommGroup V] [Module ℝ V] [Module ℂ V] [IsScalarTower ℝ ℂ V]`), simultaneous rotation of both arguments by `Complex.I` defines an `ℝ`-linear involution `PaperLib.LinearMap.BilinForm.complexRotate` on `LinearMap.BilinForm ℝ V`. Its `+1`-eigenspace `PaperLib.LinearMap.BilinForm.oneOneSubmodule V` (`I`-invariant forms of pure bidegree `(1, 1)`) and `-1`-eigenspace `PaperLib.LinearMap.BilinForm.antiInvariantSubmodule V` (`I`-anti-invariant forms of type `(2, 0) + (0, 2)`) split `LinearMap.BilinForm ℝ V` without finite-dimensionality assumptions:

1. Every real bilinear form `B` splits uniquely as `B = oneOnePart B + antiInvariantPart B`, preserving symmetry and alternation, with `(oneOnePart B).leviForm = B.leviForm` and `(antiInvariantPart B).leviForm = 0`.
2. Scaling the real part of a complex sesquilinear form by `2` gives an `ℝ`-linear isomorphism `PaperLib.LinearMap.sesqEquivOneOneSubmodule : (V →ₗ⋆[ℂ] V →ₗ[ℂ] ℂ) ≃ₗ[ℝ] oneOneSubmodule V` inverse to `LinearMap.BilinForm.leviForm`, matching Hermitian (`IsSymm`) forms with symmetric `(1, 1)`-forms and skew-Hermitian (`IsSkewHermitian`) forms with alternating `(1, 1)`-forms.
3. Taking the real part of a complex bilinear form gives an `ℝ`-linear isomorphism `PaperLib.LinearMap.BilinForm.complexBilinEquivAntiInvariantSubmodule` from `LinearMap.BilinForm ℂ V` onto `antiInvariantSubmodule V` with inverse `(v, w) ↦ B v w - I * B v (I • w)`, preserving symmetry and alternation.
4. Combining both pieces yields the full bidegree `ℝ`-linear isomorphism `PaperLib.LinearMap.BilinForm.realBilinEquivSesqProdComplexBilin` between `LinearMap.BilinForm ℝ V` and `(V →ₗ⋆[ℂ] V →ₗ[ℂ] ℂ) × LinearMap.BilinForm ℂ V`.

**Main declarations**

- `PaperLib.LinearMap.BilinForm.complexRotate`, `PaperLib.LinearMap.BilinForm.IsComplexInvariant`, `PaperLib.LinearMap.BilinForm.IsComplexAntiInvariant`: complex-rotation involution and `(1, 1)` vs `(2, 0) + (0, 2)` invariance predicates.
- `PaperLib.LinearMap.BilinForm.oneOneSubmodule`, `PaperLib.LinearMap.BilinForm.antiInvariantSubmodule`, `PaperLib.LinearMap.BilinForm.oneOnePart`, `PaperLib.LinearMap.BilinForm.antiInvariantPart`, `PaperLib.LinearMap.BilinForm.oneOnePartLinearMap`, `PaperLib.LinearMap.BilinForm.antiInvariantPartLinearMap`, `PaperLib.LinearMap.BilinForm.bidegreeSplitEquiv`: bidegree submodules, projections, uniqueness, and direct-sum equivalence.
- `PaperLib.LinearMap.sesqRealPart`, `PaperLib.LinearMap.sesqImagPart`, `PaperLib.LinearMap.sesqEquivOneOneSubmodule`: real and imaginary parts of complex sesquilinear forms and the `ℝ`-linear isomorphism with `oneOneSubmodule V` inverse to `LinearMap.BilinForm.leviForm`.
- `PaperLib.LinearMap.BilinForm.complexRealPart`, `PaperLib.LinearMap.BilinForm.IsComplexAntiInvariant.toComplexBilinForm`, `PaperLib.LinearMap.BilinForm.toComplexBilinForm`, `PaperLib.LinearMap.BilinForm.complexBilinEquivAntiInvariantSubmodule`: real-part isomorphism between complex bilinear forms and `I`-anti-invariant real bilinear forms.
- `PaperLib.LinearMap.BilinForm.realBilinEquivSesqProdComplexBilin`: full bidegree `ℝ`-linear isomorphism `LinearMap.BilinForm ℝ V ≃ₗ[ℝ] (V →ₗ⋆[ℂ] V →ₗ[ℂ] ℂ) × LinearMap.BilinForm ℂ V`.

**Literature-linked results**

- *theorem, exact match* — J-invariant (1, 1) and J-anti-invariant (2, 0)+(0, 2) real bilinear forms, bidegree projections, sesquilinear-to-(1, 1) equivalence, and full ℝ-linear decomposition BilinForm ℝ V ≃ₗ[ℝ] Sesq(V) × BilinForm ℂ V. (15 declarations; Huybrechts 2005; Wells 2008)
- *theorem, exact match* — Involutivity of complex rotation, characterization of (2, 0)+(0, 2) forms as the kernel of the Levi form, correspondence between symmetric/alternating (1, 1)-forms and Hermitian/skew-Hermitian forms, and symmetry/alternation splitting across bidegrees. (10 declarations; Huybrechts 2005; Wells 2008)

**Sources**: [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry: An Introduction*; [Wells 2008](https://doi.org/10.1007/978-0-387-73892-5), *Differential Analysis on Complex Manifolds*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Binary Symplectic Subquotients, Lagrangian `1`-Ovoids, and Elliptic Quadrics

`PaperLib.LinearAlgebra.BilinearForm.BinaryEllipticQuadric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/BinaryEllipticQuadric.lean) · 21 public theorems · 8 definitions · 1,056 lines

Combinatorial and projective geometry of binary symplectic polar spaces `W(2n - 1, 2)` and elliptic quadrics `Q^-(2n - 1, 2)` over `ZMod 2`, proved strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Symplectic Subquotient (`LinearMap.BilinForm.OrthoSubquotient`)**: induced nondegenerate alternating form `orthoSubquotientForm`, order isomorphism `isotropicContainingEquiv`, Lagrangian bijection `lagrangianContainingEquiv`, and Lagrangian counts `natCard_isLagrangian_eq` and `natCard_isLagrangian_mem_eq`.
2. **Pairwise Non-Orthogonal Sets and Lagrangian `1`-Ovoids (`IsLagrangianOvoid`)**: rank bound `card_pairwise_nonortho_le` (`≤ 2 * n + 1`), ovoid cardinality `2 ^ n + 1`, nonexistence for `3 ≤ n` (`not_exists_isLagrangianOvoid_of_three_le`), and the `n = 2` elliptic ovoid `isLagrangianOvoid_ellipticQuadric_two`.
3. **Universal Linear Extension on Elliptic Quadrics**: unique extension of orthogonally additive maps on the zero locus of an elliptic quadratic refinement for `3 ≤ n` (`existsUnique_dual_extending_ellipticQuadric`), with sharpness counterexample at `n = 2` (`exists_not_extendable_ellipticQuadric_two`).

**Main definitions**

- `LinearMap.BilinForm.OrthoSubquotient`: the symplectic subquotient `v^\perp / span{v}` at `v`.
- `LinearMap.BilinForm.orthoSubquotientForm`: the induced alternating bilinear form on `OrthoSubquotient B v`.
- `LinearMap.BilinForm.isotropicContainingEquiv`: order isomorphism between `B`-isotropic subspaces containing `v` and isotropic subspaces of `OrthoSubquotient B v`.
- `LinearMap.BilinForm.lagrangianContainingEquiv`: bijection between Lagrangian subspaces containing `v ≠ 0` and Lagrangians of `OrthoSubquotient B v`.
- `LinearMap.BilinForm.IsLagrangianOvoid`: predicate for a Lagrangian `1`-ovoid `O ⊆ V \ {0}`.

**Main results**

- `LinearMap.BilinForm.isAlt_orthoSubquotientForm`, `LinearMap.BilinForm.nondegenerate_orthoSubquotientForm`, `LinearMap.BilinForm.finrank_orthoSubquotient_add_two`, `LinearMap.BilinForm.finrank_isotropicContainingEquiv`, `LinearMap.BilinForm.isLagrangian_isotropicContainingEquiv_iff`, `LinearMap.BilinForm.IsIsotropic.exists_le_isLagrangian`, `LinearMap.BilinForm.natCard_isLagrangian_eq`, `LinearMap.BilinForm.natCard_isLagrangian_mem_eq`.
- `LinearMap.BilinForm.finrank_span_pairwise_nonortho_eq_of_even`, `LinearMap.BilinForm.card_sub_one_le_finrank_span_pairwise_nonortho`, `LinearMap.BilinForm.card_pairwise_nonortho_le`, `LinearMap.BilinForm.IsLagrangianOvoid.apply_eq_one_of_ne`, `LinearMap.BilinForm.IsLagrangianOvoid.ncard_eq`, `LinearMap.BilinForm.not_exists_isLagrangianOvoid_of_three_le`, `LinearMap.BilinForm.isLagrangianOvoid_ellipticQuadric_two`.
- `LinearMap.BilinForm.existsUnique_dual_extending_ellipticQuadric`, `LinearMap.BilinForm.exists_not_extendable_ellipticQuadric_two`.

**Sources**: [Taylor 1992](https://openalex.org/W1530075677), *The Geometry of the Classical Groups*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*


### Skew-Symmetric Matrices over $\mathbb{F}_2$, Boolean Heisenberg Groups, and Kerdock Bases

`PaperLib.LinearAlgebra.BilinearForm.BinaryHeisenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/BinaryHeisenberg.lean) · 95 public theorems · 17 definitions · 1,311 lines

This module develops the finite-field bilinear and representation-theoretic foundations for Kerdock-type mutually unbiased orthonormal bases on `EuclideanSpace ℝ (Fin k → ZMod 2)`:

1. **Skew-symmetric `ZMod 2` matrices and upper-triangular quadratic forms** (`namespace Matrix`): alternating (`IsSkewSymmZModTwo`) matrices `M : Matrix (Fin k) (Fin k) (ZMod 2)` with `M.IsSymm` and vanishing diagonal, equivalence with `LinearMap.IsAlt (Matrix.toBilin' M)`, the strict upper-triangular part `Matrix.upperPart`, and the associated quadratic form `Matrix.skewQuadForm`, together with its polarization identity and isotropy.
2. **The Boolean Heisenberg group** (`BinaryHeisenberg.HeisenbergZModTwo k`): triples `(p, q, ε)` with group law `(p, q, ε) * (p', q', ε') = (p + p', q + q', ε + ε' + q ⬝ᵥ p')`, commutator formula, identification at `k = 1` with `TauCeti.HeisenbergGroup (ZMod 2)`, isomorphism `mulEquivExtraspecialPlus` with `ExtraspecialPlus 2 k`, extraspecial `2`-group verification for `1 ≤ k` (and negative witness at `k = 0`), and Lagrangian homomorphisms `BinaryHeisenberg.HeisenbergZModTwo.lagrangianHom` associated to skew-symmetric matrices.
3. **Schrödinger representation and Kerdock projections** (`namespace InnerProductGeometry`): translation and phase operators `shiftOp` and `phaseOp` (using `AlgebraicGeometry.zmod2Sign`) on `EuclideanSpace ℝ (Fin k → ZMod 2)`, Weyl commutation `phaseOp_comp_shiftOp`, trace orthogonality `trace_shiftOp_comp_phaseOp`, the unitary/isometric representation `schrodingerRep`, and rank-one orthogonal projections `kerdockProj M w`.
4. **Kerdock vectors and mutually unbiased orthonormal bases** (`namespace InnerProductGeometry`): the vectors `kerdockVec M w`, eigenvector invariance `schrodingerRep_lagrangian_kerdockVec`, projection identification `kerdockProj_eq_rankOne`, inner-product kernel formula `inner_kerdockVec_sq_eq_sum_ker`, orthonormality (`orthonormal_kerdockVec`, `kerdockOrthonormalBasis`), unbiasedness (`areUnbiased_kerdockVec_of_isUnit`, `areUnbiased_euclideanBasis_kerdockVec`), and concrete `k = 2` witnesses.

**Main declarations**

- `Matrix.IsSkewSymmZModTwo`, `Matrix.isSkewSymmZModTwo_iff_isAlt_toBilin'`, `Matrix.upperPart`, `Matrix.upperPart_add_transpose_eq`, `Matrix.skewQuadForm`, `Matrix.skewQuadForm_add`, `Matrix.skewQuadForm_zero`, `Matrix.dotProduct_mulVec_self_eq_zero_of_isSkewSymmZModTwo`
- `BinaryHeisenberg.HeisenbergZModTwo`, `BinaryHeisenberg.HeisenbergZModTwo.commutatorElement_eq`, `BinaryHeisenberg.heisenbergZModTwoFinOneEquiv`, `BinaryHeisenberg.HeisenbergZModTwo.mulEquivExtraspecialPlus`, `BinaryHeisenberg.HeisenbergZModTwo.isExtraspecialPGroup`, `BinaryHeisenberg.HeisenbergZModTwo.not_isExtraspecialPGroup_zero`, `BinaryHeisenberg.HeisenbergZModTwo.lagrangianMap`, `BinaryHeisenberg.HeisenbergZModTwo.lagrangianHom`
- `InnerProductGeometry.shiftOp`, `InnerProductGeometry.phaseOp`, `InnerProductGeometry.phaseOp_comp_shiftOp`, `InnerProductGeometry.sum_zmod2Sign_dotProduct`, `InnerProductGeometry.trace_shiftOp_comp_phaseOp`, `InnerProductGeometry.schrodingerRep`, `InnerProductGeometry.schrodingerEndHom`, `InnerProductGeometry.kerdockProj`, `InnerProductGeometry.kerdockProj_mul_kerdockProj`, `InnerProductGeometry.isSymmetric_kerdockProj`, `InnerProductGeometry.trace_kerdockProj`
- `InnerProductGeometry.kerdockVec`, `InnerProductGeometry.schrodingerRep_lagrangian_kerdockVec`, `InnerProductGeometry.kerdockProj_eq_rankOne`, `InnerProductGeometry.inner_kerdockVec_sq_eq_trace_kerdockProj`, `InnerProductGeometry.inner_kerdockVec_sq_eq_sum_ker`, `InnerProductGeometry.orthonormal_kerdockVec`, `InnerProductGeometry.kerdockOrthonormalBasis`, `InnerProductGeometry.areUnbiased_kerdockVec_of_isUnit`, `InnerProductGeometry.areUnbiased_euclideanBasis_kerdockVec`, `InnerProductGeometry.areUnbiased_kerdockVec_zero_skewSwapZModTwo`, `InnerProductGeometry.not_areUnbiased_kerdockVec_zero_zero`

**Sources**: [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Calderbank, Cameron, Kantor & Seidel 1997](https://doi.org/10.1112/s0024611597000403), *Z4-Kerdock Codes, Orthogonal Spreads, and Extremal Euclidean Line-Sets*; [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*


### Binary Symplectic Polar Spaces and Quadratic Refinements

`PaperLib.LinearAlgebra.BilinearForm.BinaryPolarSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/BinaryPolarSpace.lean) · 47 public theorems · 13 definitions · 1,222 lines

Flags: 1 formalization caveat

Linear-algebraic theory of alternating bilinear forms and quadratic refinements over `ZMod 2`, proved strictly under standard Lean axioms:

1. **Standard Binary Symplectic Space (`stdBinarySymplecticForm`)**: nondegenerate alternating `BilinForm (ZMod 2)` of rank `2 * n` classifying finite-dimensional binary symplectic spaces.
2. **Quadratic Refinements (`IsModTwoRefinement`) and Orthogonally Additive Maps (`IsOrthoAdditive`)**: affine torsor structure, linear restrictions on isotropic subspaces, and decomposition `g v = α v + c * q₀ v` (unique when `V` is nontrivial).
3. **Witt Index (`refinementWittIndex`), Arf Canonical Forms, and Zero-Locus Counts**: isometric classification into `AlgebraicGeometry.arfInvariant n` (Witt index `n`, zero locus `2 ^ (2 * n - 1) + 2 ^ (n - 1)`) and `stdEllipticRefinement n` (Witt index `n - 1`, zero locus `2 ^ (2 * n - 1) - 2 ^ (n - 1)`), with hyperplane kernels on every Lagrangian.

**Public declarations** (extracted from source; the module docstring lists none)

`stdBinarySymplecticForm`, `stdBinarySymplecticForm_def`, `stdBinarySymplecticForm_apply`, `stdBinarySymplecticForm_eq_symplecticPairing2`, `isAlt_stdBinarySymplecticForm`, `nondegenerate_stdBinarySymplecticForm`, `finrank_stdBinarySymplecticSpace`, `IsAlt.exists_isometryEquiv_stdBinarySymplecticForm`, `IsModTwoRefinement`, `isModTwoRefinement_def`, `isModTwoRefinement_iff`, `IsModTwoRefinement.map_zero`, `isModTwoRefinement_stdBinarySymplecticForm_iff`, `isModTwoRefinement_arfInvariant`, `isModTwoRefinement_mumfordQuadForm`, `IsModTwoRefinement.toLinearOnIsotropic`, `IsModTwoRefinement.toLinearOnIsotropic_def`, `IsModTwoRefinement.toLinearOnIsotropic_apply`, `IsometryEquiv.isModTwoRefinement_comp_iff`, `isModTwoRefinement_iff_existsUnique_add_dual`, `isModTwoRefinement_iff_existsUnique_add_bilin`, `IsOrthoAdditive`, `isOrthoAdditive_def`, `isOrthoAdditive_iff`, `IsometryEquiv.isOrthoAdditive_comp_iff`, `isOrthoAdditive_linear_add_smul_refinement`, `isOrthoAdditive_iff_exists_linear_add_refinement`, `existsUnique_linear_add_refinement_of_isOrthoAdditive`, `refinementWittIndex`, `refinementWittIndex_def`, `IsometryEquiv.refinementWittIndex_comp`, `stdEllipticRefinement`, `stdEllipticRefinement_def`, `stdEllipticRefinement_apply`, `isModTwoRefinement_stdEllipticRefinement`, `exists_isometryEquiv_arfInvariant_of_even`, `exists_isometryEquiv_stdEllipticRefinement_of_odd`, `IsLagrangian.finrank_eq`, `natCard_zeroLocus_of_exists_isLagrangian`, `natCard_zeroLocus_stdEllipticRefinement` …

**Sources**: [Taylor 1992](https://openalex.org/W1530075677), *The Geometry of the Classical Groups*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Linear Cartan Involutions, Weyl Unitary Slices, and Real Polar Path-Conjugacy

`PaperLib.LinearAlgebra.BilinearForm.CartanInvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/CartanInvolution.lean) · 45 public theorems · 15 definitions · 853 lines

This module develops linear Cartan involutions of real symmetric bilinear forms, their `±1` eigenspace decompositions and signature formulas, existence on finite-dimensional nondegenerate symmetric bilinear spaces, the Weyl unitary trick in `ℂ ⊗[ℝ] V`, and real spectral polar path-conjugacy inside the identity path component of `g.isometryGroup`.

**Main declarations**

- `LinearMap.BilinForm.IsCartanInvolution`, `LinearMap.BilinForm.posEigen`, `LinearMap.BilinForm.negEigen`: linear Cartan involutions, complementary `g`-orthogonal `±1` eigenspaces, positive/negative definiteness on `posEigen`/`negEigen`, and inertia-index formulas `finrank ℝ (posEigen θ) = sigPos g.toQuadraticMap` and `finrank ℝ (negEigen θ) = sigNeg g.toQuadraticMap`.
- `LinearMap.BilinForm.exists_isCartanInvolution`, `LinearMap.BilinForm.realEmbeddedSlice`, `LinearMap.BilinForm.weylUnitarySlice`, `LinearMap.BilinForm.IsCartanInvolution.isCompactRealSlice_weylUnitarySlice`: existence of linear Cartan involutions and the Weyl unitary compact real slice `posEigen θ ⊕ i • negEigen θ` inside `(ℂ ⊗[ℝ] V, g.baseChange ℂ)` compatible with `1 ⊗ V`.
- `LinearMap.BilinForm.polarPath`, `LinearMap.BilinForm.joined_one_polarPath`, `LinearMap.BilinForm.polarPath_neg_half_comp_comp_polarPath_half`, `LinearMap.BilinForm.polarPath_map_bilin`: continuous one-parameter subgroup `t ↦ (θ₁ ∘ θ₂)^t` inside `g.isometryGroup` joining `1` to `θ₁ ∘ θ₂`, conjugating `θ₁` to `θ₂` at `t = 1 / 2`, and preserving any bilinear multiplication preserved by both `θ₁` and `θ₂`.

**Sources**: [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*


### Symmetric and Alternating Bilinear Forms in Characteristic Two

`PaperLib.LinearAlgebra.BilinearForm.CharTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/CharTwo.lean) · 27 public theorems · 4 definitions · 1,188 lines

This module develops normal forms, the Frobenius characteristic vector, and totally isotropic orthonormal extension theory for nondegenerate symmetric bilinear forms over fields of characteristic `2` in which every element is a square (such as algebraically closed or finite fields of characteristic `2`).

**Main declarations**

- ### Block-hyperbolic normal form matrix
- `Matrix.finSumEquivTwoMul`, `Matrix.finSumEquivTwoMul_inl`, `Matrix.finSumEquivTwoMul_inr`, `Matrix.finSumEquivTwoMul_symm_apply`: pairing-wise reindexing `Fin m ⊕ Fin m ≃ Fin (2 * m)` interleaving `(inl k, inr k)` as `(2 * k, 2 * k + 1)`.
- `Matrix.blockHyperbolic`, `Matrix.blockHyperbolic_def`, `Matrix.blockHyperbolic_apply`, `Matrix.isSymm_blockHyperbolic`, `Matrix.blockHyperbolic_mul_self`, `Matrix.isUnit_blockHyperbolic`, `Matrix.toBilin'_blockHyperbolic_apply`, `Matrix.isAlt_toBilin'_blockHyperbolic`, `Matrix.nondegenerate_toBilin'_blockHyperbolic`, `Matrix.reindex_J_eq_blockHyperbolic`: the `(2 * m) × (2 * m)` block-diagonal matrix of `2 × 2` hyperbolic blocks `[[0, 1], [1, 0]]`, its symmetry, involutivity, nondegeneracy, alternation when `2 = 0`, and reindexing equivalence with `Matrix.J (Fin m) R`.
- ### Frobenius characteristic vector in characteristic `2`
- `LinearMap.BilinForm.IsSymm.existsUnique_apply_self_eq_sq`: existence and uniqueness of the characteristic vector `w` satisfying `B x x = (B w x) ^ 2` for all `x`.
- `LinearMap.BilinForm.IsSymm.charVector`, `IsSymm.charVector_spec`, `IsSymm.charVector_eq`, `IsSymm.charVector_eq_zero_iff_isAlt`, `IsSymm.apply_self_eq_zero_iff_apply_charVector_eq_zero`, `IsSymm.charVector_eq_sum_of_toMatrix_eq_one`, `IsSymm.isometryEquiv_map_charVector`: API for the canonical characteristic vector.
- ### Classification and isotropic orthonormal extension
- `LinearMap.BilinForm.IsSymm.exists_basis_toMatrix_eq_one_or_blockHyperbolic`: over a field of characteristic `2` where every element is a square, a finite-dimensional nondegenerate symmetric form has either an orthonormal basis (when non-alternating) or even dimension and a `Matrix.blockHyperbolic` basis (when alternating).
- `LinearMap.BilinForm.IsSymm.exists_orthonormal_pair_spanning_isotropic`: unconditional partial orthonormal embedding of any totally isotropic subspace `W` of dimension `h` via pairwise sums `u (2 * k) + u (2 * k + 1)`.
- `LinearMap.BilinForm.IsSymm.isAlt_and_even_finrank_orthogonal_of_charVector_mem`, `LinearMap.BilinForm.IsSymm.exists_orthonormal_basis_extending_isotropic_iff`: sharp global orthonormal extension criterion: completion to an orthonormal basis of `V` holds iff `charVector ∉ W ∨ 2 * finrank K W = finrank K V`; when `charVector ∈ W` and `2 * finrank K W < finrank K V`, the orthogonal complement of the `2 * h`-dimensional orthonormal subspace is alternating of even positive dimension `finrank K V - 2 * finrank K W`.
- ### Explicit `ZMod 2` witnesses
- `LinearMap.BilinForm.not_isAlt_charTwoDotForm`, `LinearMap.BilinForm.charVector_charTwoDotForm`, `LinearMap.BilinForm.not_exists_orthonormal_basis_extending_charTwoIsotropicVec₂`, `LinearMap.BilinForm.exists_orthonormal_basis_extending_charTwoIsotropicVec₁`: explicit `[Nontrivial]` counterexample on `Fin 4 → ZMod 2` refuting unrestricted global orthonormal extension when `charVector ∈ W`, paired with a positive extension witness.

**Sources**: [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Algebraic Lagrangian Submodules and Cotangent Graphs

`PaperLib.LinearAlgebra.BilinearForm.CotangentLagrangian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/CotangentLagrangian.lean) · 77 public theorems · 8 definitions · 883 lines

For a bilinear form `B` on an `R`-module `M` over a commutative semiring `R`, every submodule `L ≤ M` has a right orthogonal complement `B.orthogonal L = {x : M | ∀ y ∈ L, B y x = 0}`. This module develops the algebraic theory of isotropic (`L ≤ B.orthogonal L`), coisotropic (`B.orthogonal L ≤ L`), and Lagrangian (`B.orthogonal L = L`) submodules at their natural semiring, commutative-ring, and finite-dimensional field generality, together with the canonical alternating pairing on the algebraic cotangent space `M × Module.Dual R M` and the classification of Lagrangian submodules transverse to the cotangent fiber as graphs of symmetric bilinear forms.

**Main declarations**

- `PaperLib.LinearMap.BilinForm.IsIsotropic`, `PaperLib.LinearMap.BilinForm.IsCoisotropic`, `PaperLib.LinearMap.BilinForm.IsLagrangian`: isotropic, coisotropic, and Lagrangian submodules of a bilinear space over a commutative semiring.
- `PaperLib.LinearMap.BilinForm.IsometryEquiv.orthogonal_map`, `PaperLib.LinearMap.BilinForm.IsometryEquiv.isIsotropic_map_iff`, `PaperLib.LinearMap.BilinForm.IsometryEquiv.isCoisotropic_map_iff`, `PaperLib.LinearMap.BilinForm.IsometryEquiv.isLagrangian_map_iff`: invariance under isometric equivalences of bilinear forms.
- `PaperLib.LinearMap.BilinForm.orthogonal_prod`, `PaperLib.LinearMap.BilinForm.isIsotropic_prod_iff`, `PaperLib.LinearMap.BilinForm.isCoisotropic_prod_iff`, `PaperLib.LinearMap.BilinForm.isLagrangian_prod_iff`: componentwise orthogonal complements and isotropic, coisotropic, and Lagrangian criteria on orthogonal direct sums `B₁.prod B₂`.
- `PaperLib.LinearMap.BilinForm.IsLagrangian.maximal_isIsotropic`, `PaperLib.LinearMap.BilinForm.maximal_isIsotropic_iff_isLagrangian`: maximality of Lagrangian submodules among isotropic submodules, and exact equivalence for alternating forms over commutative rings.
- `PaperLib.LinearMap.BilinForm.IsLagrangian.two_mul_finrank`, `PaperLib.LinearMap.BilinForm.IsIsotropic.isLagrangian_of_two_mul_finrank_eq`, `PaperLib.LinearMap.BilinForm.IsCoisotropic.isLagrangian_of_two_mul_finrank_eq`: half-dimension characterizations over finite-dimensional vector spaces.
- `PaperLib.LinearMap.BilinForm.isIsotropic_toBilinForm_iff`, `PaperLib.LinearMap.BilinForm.isCoisotropic_toBilinForm_iff`, `PaperLib.LinearMap.BilinForm.isLagrangian_toBilinForm_iff`, `PaperLib.LinearMap.BilinForm.toBilinForm_cotangentSymplecticForm`: bridges to `TauCeti`'s real symplectic-form and cotangent-space API.
- `PaperLib.LinearMap.BilinForm.cotangent`, `PaperLib.LinearMap.BilinForm.cotangentZeroSection`, `PaperLib.LinearMap.BilinForm.cotangentFiber`: canonical alternating bilinear form `((v, α), (w, β)) ↦ β v - α w`, zero section `M × {0}`, and cotangent fiber `{0} × M*` on `M × Module.Dual R M`.
- `PaperLib.LinearMap.BilinForm.orthogonal_cotangent_graph`, `PaperLib.LinearMap.BilinForm.isIsotropic_cotangent_graph_iff`, `PaperLib.LinearMap.BilinForm.isCoisotropic_cotangent_graph_iff`, `PaperLib.LinearMap.BilinForm.isLagrangian_cotangent_graph_iff`: exact identity `(cotangent R M).orthogonal (LinearMap.graph A) = LinearMap.graph A.flip` and symmetry criteria for graphs of bilinear forms.
- `PaperLib.LinearMap.BilinForm.isCompl_graph_cotangentFiber`, `PaperLib.LinearMap.BilinForm.isCompl_cotangentFiber_iff_existsUnique_graph`, `PaperLib.LinearMap.BilinForm.isLagrangian_and_isCompl_cotangentFiber_iff`: classification of submodules transverse to the cotangent fiber as graphs of bilinear forms, and of transverse Lagrangian submodules as graphs of symmetric bilinear forms.
- `PaperLib.LinearMap.BilinForm.cotangentSymmWitness`, `PaperLib.LinearMap.BilinForm.cotangentAsymmWitness`, `PaperLib.LinearMap.BilinForm.isLagrangian_graph_cotangentSymmWitness`, `PaperLib.LinearMap.BilinForm.not_isIsotropic_graph_cotangentAsymmWitness`, `PaperLib.LinearMap.BilinForm.exists_isLagrangian_cotangent_graph_ne_zeroSection`, `PaperLib.LinearMap.BilinForm.exists_not_isIsotropic_cotangent_graph`: nontrivial positive and negative separation witnesses on `Fin 2 → R` over any nontrivial commutative ring `R`.
- `PaperLib.LinearMap.BilinForm.subsingleton_dual_int_zmod_two`, `PaperLib.LinearMap.BilinForm.orthogonal_cotangentFiber_int_zmod_two`, `PaperLib.LinearMap.BilinForm.not_isLagrangian_cotangentFiber_int_zmod_two`, `PaperLib.LinearMap.BilinForm.not_maximal_isIsotropic_cotangentFiber_int_zmod_two`: torsion-module witness (`R = ℤ`, `M = ZMod 2`) where `cotangentFiber ℤ (ZMod 2)` is isotropic yet neither maximal isotropic nor Lagrangian.

**Sources**: [McDuff & Salamon 1995](https://doi.org/10.1093/oso/9780198511779.001.0001), *Introduction to Symplectic Topology*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Weinstein 1971](https://doi.org/10.1016/0001-8708(71)90020-x), *Symplectic manifolds and their Lagrangian submanifolds*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Orthogonal Submodule Decompositions and Operator Splittings

`PaperLib.LinearAlgebra.BilinearForm.DirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/DirectSum.lean) · 41 public theorems · 8 definitions · 817 lines

This module develops submodule orthogonality, internal orthogonal direct-sum decompositions, basis-partition decompositions, component projections and invariant endomorphism splittings, isometry equivalence of decompositions, and concrete asymmetric bilinear witnesses on `Fin 3 → ℝ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `LinearMap.BilinForm.IsOrthoSubmodules`: elementwise submodule orthogonality `∀ u ∈ U, ∀ w ∈ W, B u w = 0` without assuming symmetry or reflexivity.
- `LinearMap.BilinForm.IsOrthogonalDirectSum`: internal direct-sum decomposition `DirectSum.IsInternal U` with pairwise `B`-orthogonal summands.
- `LinearMap.BilinForm.componentProj`: canonical `R`-linear projection onto the `i`-th summand of an internal direct-sum decomposition over an arbitrary index type.
- `LinearMap.BilinForm.componentEnd`: `i`-th component endomorphism `f ∘ₗ componentProj hU i`.
- `LinearMap.BilinForm.AreEquivalentDecompositions`: equivalence of indexed submodule decompositions under self-isometries `B.IsometryEquiv B` and index bijections.
- `LinearMap.BilinForm.asymFinThreeBilin`: concrete asymmetric, non-reflexive bilinear form on `Fin 3 → ℝ`.

**Main results**

- `LinearMap.BilinForm.isOrthoSubmodules_iff_le_orthogonal`, `LinearMap.BilinForm.isOrthoSubmodules_bot_left`, `LinearMap.BilinForm.isOrthoSubmodules_bot_right`, `LinearMap.BilinForm.isOrthoSubmodules_span_iff`, `LinearMap.BilinForm.Isometry.isOrthoSubmodules_map`, `LinearMap.BilinForm.IsometryEquiv.isOrthoSubmodules_map_iff`: lattice, generator, and isometric functoriality characterizations of submodule orthogonality.
- `LinearMap.BilinForm.isOrthogonalDirectSum_cond_iff`, `LinearMap.BilinForm.IsOrthogonalDirectSum.map`: two-term `Bool` characterization requiring orthogonality in both orders, and transport under self-isometries.
- `LinearMap.BilinForm.isInternal_span_partition`, `LinearMap.BilinForm.isOrthogonalDirectSum_span_partition`: arbitrary-index basis-partition internal and orthogonal direct-sum decompositions.
- `LinearMap.BilinForm.componentProj_apply_of_mem`, `LinearMap.BilinForm.componentProj_apply_of_mem_ne`, `LinearMap.BilinForm.componentProj_apply_of_mem_iSup_ne`, `LinearMap.BilinForm.finsum_componentProj_apply`, `LinearMap.BilinForm.componentEnd_apply_of_mem`, `LinearMap.BilinForm.componentEnd_mem_of_invariant`, `LinearMap.BilinForm.componentEnd_apply_of_mem_ne`, `LinearMap.BilinForm.componentEnd_apply_of_mem_iSup_ne`, `LinearMap.BilinForm.hasFiniteSupport_componentEnd`, `LinearMap.BilinForm.finsum_componentEnd_apply`, `LinearMap.BilinForm.sum_componentEnd_of_fintype`: component projections, invariant summand preservation, and finite-support / finite-index operator reconstructions.
- `LinearMap.BilinForm.areEquivalentDecompositions_refl`, `LinearMap.BilinForm.areEquivalentDecompositions_symm`, `LinearMap.BilinForm.areEquivalentDecompositions_trans`, `LinearMap.BilinForm.IsOrthogonalDirectSum.of_areEquivalentDecompositions`: equivalence relation properties and preservation of `IsOrthogonalDirectSum`.
- `LinearMap.BilinForm.asymFinThree_positive_witness`, `LinearMap.BilinForm.asymFinThree_negative_witnesses`: concrete positive and negative witnesses exhibiting chirality, failure of one-sided orthogonality, invariant splitting, and non-equivalence of `(2, 1)` and `(3, 0)` decompositions.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Finite Quadratic Gauss-Sum Bridge and Symmetric Bilinear Form Interoperability

`PaperLib.LinearAlgebra.BilinearForm.DiscriminantModuleInterop.FiniteQuadraticGaussSumBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/DiscriminantModuleInterop/FiniteQuadraticGaussSumBridge.lean) · 43 public theorems · 3 definitions · 833 lines

Flags: 1 formalization caveat

This module bridges the finite bilinear/quadratic module stack (`TauCeti.FiniteBilinearModule`, `TauCeti.FiniteQuadraticModule`) and the symmetric bilinear form stack (`LinearMap.BilinForm` over `ZMod m` and finite prime fields `ZMod p`, including perfect-pairing adjoints and Milnor–Husemoller anisotropic cores).

**Main declarations**

- **Pontryagin duality, orthogonal complements, and Lagrangian bounds**: `finiteBilinear_nondeg_iff_bijective_pairing`, `finiteBilinear_card_dual_eq`, `finiteBilinear_nondeg_iff_card_dualIso`, `finiteBilinear_card_mul_card_orthogonalComplement`, `finiteBilinear_orthogonalComplement_involutive`, `isotropicSubgroup_card_sq_le_of_nondeg`, `isotropicSubgroup_card_le_sqrt_of_nondeg`, `lagrangian_card_sq_eq_module_card`, `finiteBilinear_isLagrangian_iff_isIsotropic_and_card_sq`, and `finiteQuadratic_isLagrangian_iff_isIsotropic_and_card_sq`.
- **Normalized Milgram Gauss sum**: `milgramGaussSum_finiteQuadraticModule` together with its `_def`, `_eq_sum`, `_eq_rpow`, isometry invariance, negation conjugation, orthogonal-product and indexed-product multiplicativity, vanishing-phase evaluation on Lagrangians and metabolic modules, unit norm, eighth-root-of-unity law, `expCircle` Gauss-sign formula, isotropic orthogonal-quotient invariance, and anisotropic-core invariance.
- **Cross-stack `LinearMap.BilinForm` bridge over `ZMod`**: `finiteBilinearOfSymmBilinFormZMod` and `finiteQuadraticOfSymmBilinFormZMod`, connecting nondegeneracy to `IsPerfPair`, orthogonal complements and Lagrangians, `FiniteBilinearModule.adjoint` to `LinearMap.BilinForm.leftAdjoint`, and Milgram Gauss sums of metabolic spaces and Milnor–Husemoller anisotropic cores (`AnisotropicCore.lean`).
- **Non-vacuity witnesses**: concrete witnesses on `zmodStandard 3`, `hyperbolic (ZMod 3)`, `(zmodStandard 2).prod (zmodStandard 2)`, `LinearMap.mul (ZMod 3) (ZMod 3)`, and `dyadicCyclic 1 1`.
- All results are proved purely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Sources**: [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Bilinear Rank, Subspace Regularity, and Counting over Finite Fields

`PaperLib.LinearAlgebra.BilinearForm.FiniteFieldRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/FiniteFieldRegularity.lean) · 43 public theorems · 3 definitions · 1,068 lines

This module develops bilinear rank (`LinearMap.bilinRank`), subspace restriction bounds, the bilinear regularity lemma, and the bilinear counting lemma over `ZMod 2`:

1. **Bilinear rank**: `Module.finrank K (LinearMap.range β)`, agreeing with representing linear maps via nondegenerate pairings (`bilinRank_eq_finrank_range_of_nondegenerate`), invariant under transposition (`bilinRank_flip`), nonzero scaling, negation, and linear equivalences.
2. **Rank-one decompositions**: `bilinRank_le_iff_exists_sum_mul` and exact determination `bilinRank_eq_of_linearIndependent` for linearly independent functional families.
3. **Low-rank annihilation and restriction**: `exists_submodule_restrict_eq_zero` and the codimension bounds `bilinRank_le_comp_subtype_add_codim` and `bilinRank_le_compl₁₂_subtype_add_codim`.
4. **Bilinear regularity lemma (`LinearMap.bilRegularityLemma`)**: over any field `K`, passing to a bounded-codimension subspace `U'` where every `(β j)|_{U'×U'}` is spanned by `ρ|_{U'×U'}` and forms `α` whose nontrivial combinations have rank `≥ m`.
5. **Exponential sums and counting over `ZMod 2`**: `expect_neg_one_pow_bilinForm` and `bilCountingLemma` (via `Finset.norm_avg_prod_pow_le_boxNormAvg_re`) with surjectivity.

**Main declarations**

- `LinearMap.bilinRank`, `LinearMap.bilinRank_def`, `LinearMap.bilinRank_eq_finrank_range_of_nondegenerate`, `LinearMap.bilinRank_zero`, `LinearMap.bilinRank_smul`, `LinearMap.bilinRank_smul_le`, `LinearMap.bilinRank_neg`, `LinearMap.bilinRank_congr`, `LinearMap.bilinRank_add_le`, `LinearMap.bilinRank_sum_le`, `LinearMap.bilinRank_comp_le`, `LinearMap.bilinRank_compl₂_le`, `LinearMap.bilinRank_compl₁₂_le`, `LinearMap.bilinRank_flip`
- `LinearMap.bilinRank_le_of_exists_sum_mul`, `LinearMap.bilinRank_eq_of_linearIndependent`, `LinearMap.bilinRank_le_iff_exists_sum_mul`
- `LinearMap.finrank_quotient_ker_eq_bilinRank`, `LinearMap.finrank_ker_add_bilinRank`, `LinearMap.exists_submodule_restrict_eq_zero`, `LinearMap.exists_submodule_compl₁₂_eq_zero`, `LinearMap.exists_submodule_bilin_eq_zero_two_sided`, `LinearMap.bilinRank_le_comp_subtype_add_codim`, `LinearMap.sub_codim_le_bilinRank_comp_subtype`, `LinearMap.bilinRank_le_compl₁₂_subtype_add_codim_left_right`, `LinearMap.bilinRank_le_compl₁₂_subtype_add_codim`
- `LinearMap.bilRegularityLemma`
- `LinearMap.neg_one_pow_zmod_two_add`, `LinearMap.sum_neg_one_pow_linearMap`, `LinearMap.expect_neg_one_pow_bilinForm`, `LinearMap.expect_neg_one_pow_bilinForm_complex`
- `LinearMap.bilCountingLemma_of_pow_lt`, `LinearMap.bilCountingLemma`, `LinearMap.bilCountingLemma_card_filter`, `LinearMap.exists_mem_coset_bilin_eq_of_lt`, `LinearMap.exists_mem_submodule_bilin_eq_of_lt`
- `LinearMap.dotBilinForm`, `LinearMap.dotBilinForm_def`, `LinearMap.dotBilinForm_apply`, `LinearMap.bilinRank_dotBilinForm`, `LinearMap.bilinRank_dotBilinForm_fin_two_zmod_two`, `LinearMap.expect_neg_one_pow_dotBilinForm_fin_two_zmod_two`, `LinearMap.bilRegularityLemma_fin_five_zmod_two_witness`, `LinearMap.bilCountingLemma_fin_nine_zmod_two_witness`, `LinearMap.exists_dotBilinForm_fin_nine_zmod_two_eq`

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/142), *Higher Order Fourier Analysis*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Form Variations of Symmetric Bilinear Forms

`PaperLib.LinearAlgebra.BilinearForm.FormVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/FormVariation.lean) · 128 public theorems · 18 definitions · 988 lines

Given a finite free `R`-module `P` over a commutative ring `R` and a symmetric bilinear form `α : LinearMap.BilinForm R P`, a *form variation* of `(P, α)` is an `R`-linear map `V : Module.Dual R P →ₗ[R] P` satisfying `V + V* = V ∘ₗ α ∘ₗ V*`, where `V* = LinearMap.dualToModuleTranspose V` composes `Module.Dual.transpose V` with `(Module.evalEquiv R P).symm`. Form variations model homology-variation groups of manifolds with boundary whose group structure and map to `α.isometryGroup` depend only on `(P, α)`.

**Main declarations**

- `LinearMap.dualToModuleTranspose`, `LinearMap.dualToModuleTransposeEquiv`, `LinearMap.dualSkewSymmSubmodule`: reflexive transpose `V* : P* →ₗ[R] P`, involutive linear equivalence, and dual-skew-symmetric submodule `{V | V + V* = 0}`.
- `LinearMap.BilinForm.IsFormVariation`, `LinearMap.BilinForm.FormVariation`: unbundled predicate and bundled type of form variations `V + V* = V ∘ₗ α ∘ₗ V*`.
- `LinearMap.BilinForm.FormVariation.toEnd`, `LinearMap.BilinForm.FormVariation.dualEnd`, `LinearMap.BilinForm.FormVariation.instGroup`, `LinearMap.BilinForm.FormVariation.toIsometryEquiv`, `LinearMap.BilinForm.FormVariation.toIsometryGroupHom`, `LinearMap.BilinForm.FormVariation.toIsometryGroupHom_injective_of_surjective`, `LinearMap.BilinForm.FormVariation.toIsometryGroupHom_injective`: mutually inverse automorphisms, group structure, self-isometries, homomorphism to `α.isometryGroup`, and unimodular injectivity.
- `LinearMap.BilinForm.FormVariation.congr`, `LinearMap.BilinForm.FormVariation.inlProd`, `LinearMap.BilinForm.FormVariation.zeroMulEquiv`, `LinearMap.BilinForm.FormVariation.ofNormTwo`, `LinearMap.BilinForm.hypPlaneIntProd`, `LinearMap.BilinForm.hypPlaneFormVariationIntProd`, `LinearMap.BilinForm.zeroFormVariationIntProd`, `LinearMap.BilinForm.not_injective_toIsometryGroupHom_zero_int_prod`: functoriality, orthogonal stabilization, zero-form `Multiplicative` isomorphism, reflections, and `ℤ × ℤ` witnesses.

**Sources**: [Wall 1999](https://doi.org/10.1090/surv/069), *Surgery on Compact Manifolds*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Boyer 1986](https://doi.org/10.1090/s0002-9947-1986-0857447-6), *Simply-Connected 4-Manifolds with a given Boundary*


### Frobenius Normal Form of Integral Alternating Bilinear Forms

`PaperLib.LinearAlgebra.BilinearForm.FrobeniusNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/FrobeniusNormalForm.lean) · 22 public theorems · 6 definitions · 760 lines

Let `L` be a finitely generated free `ℤ`-module equipped with a nondegenerate alternating `ℤ`-bilinear form `E : LinearMap.BilinForm ℤ L`. Frobenius's theorem states that `L` has even rank `2 * g` and admits a `ℤ`-basis `b : Module.Basis (Fin g ⊕ Fin g) ℤ L` in which `E` has the skew-symmetric block matrix `frobeniusBlock d`, where `d : Fin g → ℤ` satisfies `0 < d i` for every `i` and `d i ∣ d j` whenever `i ≤ j`. Moreover, the invariant factors `d` are uniquely determined by `E`.

**Main declarations**

- `LinearMap.BilinForm.frobeniusBlock`: the `2g × 2g` alternating normal-form block matrix `Matrix.fromBlocks 0 (Matrix.diagonal d) (-Matrix.diagonal d) 0`.
- `LinearMap.BilinForm.frobeniusBlock_def`, `frobeniusBlock_inl_inl`, `frobeniusBlock_inl_inr`, `frobeniusBlock_inr_inl`, `frobeniusBlock_inr_inr`, `frobeniusBlock_transpose`, `toMatrix_eq_frobeniusBlock_iff`: evaluation and characterization API for `frobeniusBlock`.
- `LinearMap.BilinForm.frobeniusBlock_det`: determinant formula `(frobeniusBlock d).det = (∏ i : Fin g, d i) ^ 2`.
- `LinearMap.BilinForm.IsAlt.exists_frobenius_normal_form`: existence of a Frobenius normal-form basis `(e_i, f_i)` with positive divisibility chain `d : Fin g → ℤ` and `2 * g = finrank ℤ L`.
- `LinearMap.BilinForm.IsAlt.even_finrank_int`: evenness of `Module.finrank ℤ L` for any nondegenerate alternating `ℤ`-bilinear form on a finite free `ℤ`-module.
- `LinearMap.BilinForm.IsAlt.frobenius_normal_form_unique`: uniqueness of the invariant factors `d` via `GL_{2g}(ℤ)`-equivalence to Smith normal form.
- `LinearMap.BilinForm.witnessAltFormInt4`, `witnessAltBasisInt4`, `witnessAltFormInt4_isAlt`, `witnessAltFormInt4_nondegenerate`, `witnessAltFormInt4_toMatrix`, `witnessAltFormInt4_det`, `witnessAltFormInt4_invariantFactors`, `exists_nontrivial_frobenius_normal_form_witness`: concrete `[Nontrivial]` rank-`4` witness on `ℤ × ℤ × ℤ × ℤ` with invariant factors `![2, 6]`.

**Sources**: [Birkenhake & Lange 2004](https://doi.org/10.1007/978-3-662-06307-1), *Complex Abelian Varieties*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


### Triangular Invertibility, Gram Matrix Basis Criteria, and Group Algebra Dot Products

`PaperLib.LinearAlgebra.BilinearForm.GramBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/GramBasis.lean) · 47 public theorems · 9 definitions · 639 lines

This module develops three reusable linear-algebraic tools over arbitrary commutative rings:

1. **Triangular matrix invertibility (`Matrix`)**: determinant formulas for lower- and upper-triangular matrices over any finite linearly ordered index set, and the resulting invertibility criterion in terms of diagonal units.
2. **Gram matrix basis criteria (`LinearMap.BilinForm`)**: the square pair Gram matrix `pairGramMatrix f u v` of a bilinear form `f` on two indexed families `u, v : I → V`, its congruence factorization relative to a basis, the Gram basis criterion (if `pairGramMatrix f u v` is a unit in `Matrix I I R`, then both `u` and `v` are bases of `V`), and strong nondegeneracy (`IsPerfectBilin`).
3. **Group algebra dot product (`MonoidAlgebra`)**: the canonical symmetric dot product `groupDotBilin R G` on a finite group algebra `MonoidAlgebra R G`, its four antipode-trace identities via `MonoidAlgebra.invLinearEquiv`, its perfection, its left/right `G`-invariance and multiplication adjointness, and its orthogonal complement `groupDotOrth`.

**Main declarations**

- `Matrix.det_of_eq_zero_of_lt`, `Matrix.det_of_eq_zero_of_gt`
- `Matrix.isUnit_of_lowerTriangular`, `Matrix.isUnit_of_upperTriangular`
- `LinearMap.BilinForm.pairGramMatrix`, `LinearMap.BilinForm.pairGramMatrix_eq_mul_transpose`
- `LinearMap.BilinForm.basisLeftOfIsUnitPairGramMatrix`, `LinearMap.BilinForm.basisRightOfIsUnitPairGramMatrix`
- `LinearMap.BilinForm.isBasis_left_of_isUnit_pairGramMatrix`, `LinearMap.BilinForm.isBasis_right_of_isUnit_pairGramMatrix`, `LinearMap.BilinForm.isUnit_pairGramMatrix_basis`
- `LinearMap.BilinForm.IsPerfectBilin`, `LinearMap.BilinForm.isPerfectBilin_of_isUnit_pairGramMatrix`
- `MonoidAlgebra.groupDotBilin`, `MonoidAlgebra.groupDotBilin_eq_coeff_one_inv_mul`, `MonoidAlgebra.groupDotBilin_isPerfectBilin`, `MonoidAlgebra.groupDotOrth`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Gram Matrices, Gram Determinants, and Orthogonal Projections for Bilinear Forms

`PaperLib.LinearAlgebra.BilinearForm.GramDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/GramDeterminant.lean) · 17 public theorems · 4 definitions · 414 lines

This module develops Gram matrices, Gram determinants, nondegeneracy criteria, orthogonal direct-sum projections, Schur-complement determinant factorizations, and row-shift invariance for bilinear forms `LinearMap.BilinForm`.

**Main declarations**

- `LinearMap.BilinForm.familyGramMatrix`, `LinearMap.BilinForm.familyGramMatrix_apply`, `LinearMap.BilinForm.familyGramMatrix_def`: the `n × n` Gram matrix `(B (p i) (p j))_{i, j}` of a finite family `p : Fin n → M` with respect to a bilinear form `B`.
- `LinearMap.BilinForm.gramDet`, `LinearMap.BilinForm.gramDet_def`: the Gram determinant `det (familyGramMatrix B p)` over a commutative ring.
- `LinearMap.BilinForm.linearIndependent_of_gramDet_ne_zero`, `LinearMap.BilinForm.gramDet_eq_zero_of_finrank_lt`: linear independence from nonvanishing Gram determinant and vanishing of Gram determinants of families longer than `Module.finrank K V`.
- `LinearMap.BilinForm.restrict_nondegenerate_of_gramDet_ne_zero`, `LinearMap.BilinForm.isCompl_orthogonal_of_gramDet_ne_zero`: nondegeneracy of the restriction of a symmetric bilinear form to `Submodule.span K (Set.range p)` and the resulting orthogonal direct-sum decomposition when `gramDet B p ≠ 0`.
- `LinearMap.BilinForm.orthPar`, `LinearMap.BilinForm.orthPar_def`, `LinearMap.BilinForm.orthPar_apply`, `LinearMap.BilinForm.orthPerp`, `LinearMap.BilinForm.orthPerp_def`, `LinearMap.BilinForm.orthPerp_apply`, `LinearMap.BilinForm.orthPar_add_orthPerp`, `LinearMap.BilinForm.orthPerp_mem_orthogonal`, `LinearMap.BilinForm.orthPar_orthPerp_eq_of_decomp`: orthogonal projections onto `Submodule.span K (Set.range p)` and its `B`-orthogonal complement.
- `LinearMap.BilinForm.gramDet_snoc_of_decomp`, `LinearMap.BilinForm.gramDet_snoc_eq_mul_orthPerp`: Schur-complement Gram determinant factorizations for appended vectors.
- `LinearMap.BilinForm.gramDet_snoc_shift`: invariance of bordered Gram determinants under row shifts by multiples of the final vector.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Aleksandrov–Fenchel Hyperbolic Bilinear Forms

`PaperLib.LinearAlgebra.BilinearForm.HyperbolicSignature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/HyperbolicSignature.lean) · 27 public theorems · 3 definitions · 453 lines

This module develops the coordinate-free theory of Aleksandrov–Fenchel hyperbolic symmetric bilinear forms on arbitrary real vector spaces (without any finite-dimensionality assumption), establishing the equivalence between the reversed Cauchy–Schwarz inequality on nonnegative vectors, negative semidefiniteness on the orthogonal complement of a single vector, negative semidefiniteness on a coatomic hyperplane, and negative semidefiniteness on the kernel of a nonzero linear functional, together with Cauchy–Schwarz radical extraction on the orthogonal hyperplane and the finite-dimensional bridge to `sigPos B.toQuadraticMap ≤ 1`.

**Main declarations**

- `Submodule.isCoatom_iff_exists_ne_zero_ker`, `Submodule.exists_isCoatom`: characterization of coatomic subspaces of a real vector space as kernels of nonzero linear functionals, and existence of a coatomic subspace when `[Nontrivial X]`.
- `LinearMap.BilinForm.IsHyperbolicForm`, `LinearMap.BilinForm.isHyperbolicForm_def`, `LinearMap.BilinForm.isHyperbolicForm_iff`: Aleksandrov–Fenchel hyperbolicity predicate `∀ x y, 0 ≤ B y y → B x x * B y y ≤ (B x y) ^ 2` and invariance API.
- `LinearMap.BilinForm.IsSymm.aleksandrovFenchel_tfae`: four-way `List.TFAE` equivalence on a nontrivial real vector space between `IsHyperbolicForm`, negative semidefiniteness on a one-vector orthogonal complement, negative semidefiniteness on a coatomic hyperplane, and negative semidefiniteness on the kernel of a nonzero linear functional.
- `LinearMap.BilinForm.IsSymm.mul_self_le_sq_of_exists_coatom_nonpos`, `LinearMap.BilinForm.IsSymm.mul_self_le_sq_of_nonpos_ker`, `LinearMap.BilinForm.IsSymm.exists_nonpos_orthogonal_of_forall_mul_self_le_sq`, `LinearMap.BilinForm.IsSymm.exists_coatom_nonpos_of_forall_mul_self_le_sq`: one-step directional corollaries of the Aleksandrov–Fenchel equivalence.
- `LinearMap.BilinForm.IsSymm.eq_zero_of_nonpos_ker_of_self_eq_zero`: Cauchy–Schwarz radical extraction showing that an isotropic vector orthogonal to a strictly positive vector whose orthogonal complement is negative semidefinite lies in the radical of `B`.
- `LinearMap.BilinForm.IsSymm.sigPos_toQuadraticMap_le_one_iff_isHyperbolicForm`: finite-dimensional bridge `sigPos B.toQuadraticMap ≤ 1 ↔ B.IsHyperbolicForm`.
- `LinearMap.BilinForm.minkowskiFinTwoBilin`, `LinearMap.BilinForm.euclideanFinTwoBilin`, `LinearMap.BilinForm.isHyperbolicForm_minkowskiFinTwoBilin`, `LinearMap.BilinForm.not_isHyperbolicForm_euclideanFinTwoBilin`: `[Nontrivial]` positive and negative witnesses on `Fin 2 → ℝ`.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Hyperbolic Inertia Splitting for Symmetric Bilinear Forms

`PaperLib.LinearAlgebra.BilinearForm.HyperbolicSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/HyperbolicSplitting.lean) · 23 public theorems · 12 definitions · 1,424 lines

Flags: 1 formalization caveat

This module formalizes the radical, nullity, negative inertia (Morse) index, codimension-one positive-definite inertia criterion, and Witt-type hyperbolic isotropic-extension theorem for symmetric bilinear forms on arbitrary real vector spaces:

- **Radical, nullity, and negative inertia index** (`LinearMap.BilinForm.radicalOn`, `LinearMap.BilinForm.nullityOn`, `LinearMap.BilinForm.negInertiaIndexOn`, and variational monotonicity `LinearMap.BilinForm.negInertiaIndexOn_le_of_le`).
- **Codimension-one positive-definite inertia criterion** (`LinearMap.BilinForm.bddAbove_negDef_of_codim_one_posDef`, `LinearMap.BilinForm.negInertiaIndexOn_eq_one_of_codim_one_posDef`, `LinearMap.BilinForm.radicalOn_eq_bot_of_codim_one_posDef`, `LinearMap.BilinForm.nullityOn_eq_zero_of_codim_one_posDef`).
- **Hyperbolic isotropic-extension theorem** (`LinearMap.BilinForm.bddAbove_negDef_hyperbolic_extension`, `LinearMap.BilinForm.negInertiaIndexOn_hyperbolic_extension`, `LinearMap.BilinForm.radicalOnHyperbolicEquiv`, `LinearMap.BilinForm.radicalOnHyperbolicEquiv_apply_of_decomp`, `LinearMap.BilinForm.nullityOn_hyperbolic_extension`).
- **Concrete witnesses** (`LinearMap.BilinForm.hyperbolicPlaneBilin`, `LinearMap.BilinForm.posSemidefDegBilin`, and their inertia/nullity evaluations).

**Main declarations**

- `LinearMap.BilinForm.radicalOn`: radical subspace `{ u ∈ U | ∀ v ∈ U, S u v = 0 }` of a bilinear form `S` restricted to a subspace `U`.
- `LinearMap.BilinForm.nullityOn`: nullity `Module.finrank ℝ (S.radicalOn U)`.
- `LinearMap.BilinForm.negInertiaIndexOn`: supremum of dimensions of finite-dimensional subspaces of `U` on which `S` is strictly negative definite.
- `LinearMap.BilinForm.negInertiaIndexOn_le_of_le`: variational monotonicity of the negative inertia index under diagonal comparison `S₁ u u ≤ S₂ u u`.
- `LinearMap.BilinForm.negInertiaIndexOn_eq_one_of_codim_one_posDef`, `LinearMap.BilinForm.radicalOn_eq_bot_of_codim_one_posDef`: codimension-one positive-definite inertia and nondegeneracy criteria.
- `LinearMap.BilinForm.negInertiaIndexOn_hyperbolic_extension`, `LinearMap.BilinForm.radicalOnHyperbolicEquiv`, `LinearMap.BilinForm.nullityOn_hyperbolic_extension`: exact index jump by `finrank J₀` and radical isomorphism under nondegenerate hyperbolic pairing between an isotropic subspace `J₀` and a complementary subspace `P`.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Isotropic Subspace Enumeration and Isotropic Homomorphism Congruences

`PaperLib.LinearAlgebra.BilinearForm.IsotropicCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/IsotropicCount.lean) · 13 public theorems · 5 definitions · 896 lines

Flags: 2 formalization caveats

For a finite field `F` of cardinality `q = Nat.card F`, a finite-dimensional `F`-vector space `A` of dimension `a`, and a finite-dimensional `F`-vector space `V` of dimension `r` equipped with a nondegenerate alternating bilinear form `B`, this module enumerates:

1. **Surjective linear maps (`surjectiveLinearMapCount`)**: `I_d = ∏ j ∈ Finset.range d, (q ^ a - q ^ j)` counts surjective `F`-linear maps `A →ₗ[F] W` onto a `d`-dimensional space `W`, and satisfies the universal congruence `(surjectiveLinearMapCount q a d : ℤ) ≡ (-1) ^ d * q ^ (d.choose 2) [ZMOD q ^ a]` for all `1 ≤ q` and `a, d : ℕ`.
2. **Isotropic subspaces (`isotropicSubspaceCount` and `isotropicSubspaceTerm`)**: `M_d` counts `d`-dimensional `B`-isotropic subspaces `U ≤ V` (`d ≤ r / 2`), satisfies the exact clearing-denominator product identity `isotropicSubspaceCount q r d * ∏ j ∈ Finset.range d, (q ^ d - q ^ j) = ∏ j ∈ Finset.range d, (q ^ (r - j) - q ^ j)` and the Gaussian `q²`-binomial factorization `isotropicSubspaceTerm q r d = q ^ (d.choose 2) * qBinom (q ^ 2) (r / 2) d * ∏ j ∈ Finset.range d, (q ^ (j + 1) + 1)`, and its weighted sequence `a(d) = q ^ (d.choose 2) * M_d` is strictly increasing on `0 ≤ d ≤ r / 2` whenever `2 ≤ q` and `Even r`.
3. **Isotropic linear maps and `q ^ a`-congruences (`isotropicHomLimit`)**: Partitioning `{φ : A →ₗ[F] V | B.comp φ φ = 0}` by `LinearMap.range φ` yields `Nat.card {φ : A →ₗ[F] V | B.comp φ φ = 0} = ∑ d ∈ Finset.range (min a (r / 2) + 1), surjectiveLinearMapCount q a d * isotropicSubspaceCount q r d`. Whenever `r / 2 ≤ a` (in particular `2 * r ≤ a`), reducing modulo `q ^ a` gives `(Nat.card {φ : A →ₗ[F] V | B.comp φ φ = 0} : ℤ) ≡ isotropicHomLimit q r [ZMOD q ^ a]`, where `isotropicHomLimit q r ≠ 0` has sign `(-1) ^ (r / 2)` for `2 ≤ q` and `Even r`, pinning down `padicValNat p` when `Nat.card F = p` and `padicValNat p (isotropicHomLimit p r).natAbs < a`.

**Main declarations**

- `LinearMap.BilinForm.surjectiveLinearMapCount`, `surjectiveLinearMapCount_def`, `surjectiveLinearMapCount_zero`, `surjectiveLinearMapCount_succ`, `surjectiveLinearMapCount_eq_zero_of_lt`, `natCard_surjective_linearMap_eq`, `surjectiveLinearMapCount_modEq`: closed-form product for surjective linear maps, exact `Nat.card` enumeration, and `q ^ a` congruence.
- `LinearMap.BilinForm.isotropicSubspaceCount`, `isotropicSubspaceCount_def`, `isotropicSubspaceCount_zero`, `isotropicSubspaceCount_eq_zero_of_gt`, `isotropicSubspaceCount_mul_prod_eq`, `natCard_isotropicSubspace_eq`: isotropic Grassmannian count, product identity, vanishing above `r / 2`, and exact `Nat.card` enumeration on any finite-dimensional nondegenerate alternating space.
- `LinearMap.BilinForm.isotropicSubspaceTerm`, `isotropicSubspaceTerm_def`, `isotropicSubspaceTerm_zero`, `isotropicSubspaceTerm_mul_pow_sub_one`, `isotropicSubspaceTerm_eq_qBinom_mul_prod`, `strictMonoOn_isotropicSubspaceTerm`: weighted term `q ^ (d.choose 2) * M_d`, step recurrence, Gaussian `q²`-binomial identity, and strict monotonicity.
- `LinearMap.BilinForm.isotropicHomLimit`, `isotropicHomLimit_def`, `isotropicHomLimit_zero`, `isotropicHomLimit_two`, `sign_mul_isotropicHomLimit_pos`, `isotropicHomLimit_ne_zero`, `natCard_isotropic_linearMap_pos`, `natCard_isotropic_linearMap_eq_sum`, `natCard_isotropic_linearMap_modEq`, `natCard_isotropic_linearMap_modEq_of_two_mul_le`, `padicValNat_natCard_isotropic_linearMap_eq`: alternating `q`-adic limit integer `C(q, r)`, strict positivity after sign normalization, nonvanishing, positivity and exact sum decomposition of isotropic homomorphisms, `q ^ a` congruence, and `p`-adic valuation stabilization.
- `LinearMap.BilinForm.stdSymplecticFinTwoZModThree`, `LinearMap.BilinForm.natCard_isotropicSubspace_stdSymplecticFinTwoZModThree_one`, `LinearMap.BilinForm.natCard_isotropic_linearMap_stdSymplecticFinTwoZModThree`, `LinearMap.BilinForm.padicValNat_natCard_isotropic_linearMap_stdSymplecticFinTwoZModThree`: concrete computations on `Fin 2 → ZMod 3` (`a = 4`, `r = 2`).

**Sources**: [Taylor 1992](https://openalex.org/W1530075677), *The Geometry of the Classical Groups*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*


### Isotropic Subspaces, Induced Dual Morphisms, and Weighted Averaging

`PaperLib.LinearAlgebra.BilinearForm.IsotropicFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/IsotropicFibration.lean) · 72 public theorems · 4 definitions · 843 lines

For a bilinear form `B : LinearMap.BilinForm R E` over a commutative ring `R` and an isotropic submodule `V ≤ E` (reusing `LinearMap.BilinForm.IsIsotropic`), the pairing `(v, e) ↦ B v e` descends to an `R`-linear morphism `B.isotropicInducedMap hV : V →ₗ[R] Module.Dual R (E ⧸ V)`. On a split product `V × W`, the mixed coupling blocks define `B.splitInducedMap : V →ₗ[R] Module.Dual R W` and `B.splitDualMap : W →ₗ[R] Module.Dual R V`.

**Main declarations**

- `LinearMap.BilinForm.isIsotropic_zero`, `LinearMap.BilinForm.isIsotropic_add`, `LinearMap.BilinForm.isIsotropic_smul`, `LinearMap.BilinForm.isIsotropic_sum`, `LinearMap.BilinForm.isIsotropic_restrict_iff`, `LinearMap.BilinForm.isAlt_comp`, `LinearMap.BilinForm.isAlt_sum`: linear-combination and restriction closure laws for `IsIsotropic` and `IsAlt`.
- `LinearMap.BilinForm.isotropicInducedMap`, `LinearMap.BilinForm.isotropicInducedMap_def`, `LinearMap.BilinForm.isotropicInducedMap_apply_mk`, `LinearMap.BilinForm.isIsotropic_add_comp_mkQ`, `LinearMap.BilinForm.isotropicInducedMap_add_comp_mkQ`, `LinearMap.BilinForm.isotropicInducedMap_injective`: induced dual morphism `V →ₗ[R] Module.Dual R (E ⧸ V)` for an isotropic submodule `V ≤ E`, base-pullback invariance, and ring-level injectivity under nondegeneracy.
- `LinearMap.BilinForm.splitInducedMap`, `LinearMap.BilinForm.splitDualMap`, `LinearMap.BilinForm.splitDualMap_apply_eq_neg_splitInducedMap`, `LinearMap.BilinForm.isIsotropic_range_inl_add_comp_snd`, `LinearMap.BilinForm.splitInducedMap_add_comp_snd`: mixed coupling maps on `V × W`, alternating skew-duality, and base-pullback invariance.
- `LinearMap.BilinForm.separatingLeft_of_isIsotropic_range_inl_of_injective`, `LinearMap.BilinForm.nondegenerate_of_isIsotropic_range_inl_of_injective`, `LinearMap.BilinForm.nondegenerate_of_isIsotropic_range_inl_of_bijective`, `LinearMap.BilinForm.nondegenerate_of_bijective_isotropicInducedMap`, `LinearMap.BilinForm.nondegenerate_iff_bijective_splitInducedMap_of_finrank_eq`, `LinearMap.BilinForm.nondegenerate_iff_bijective_isotropicInducedMap_of_finrank_eq`, `LinearMap.BilinForm.nondegenerate_iff_bijective_splitInducedMap_of_isIsotropic_range_inr`: ring-level, projective-module, and finite-dimensional nondegeneracy criteria and equivalences.
- `LinearMap.BilinForm.splitInducedMap_weighted_sum`, `LinearMap.BilinForm.nondegenerate_weighted_sum_split`, `LinearMap.BilinForm.nondegenerate_weighted_sum_split_of_sum_eq_one`, `LinearMap.BilinForm.isotropicInducedMap_weighted_sum`, `LinearMap.BilinForm.nondegenerate_weighted_sum_isotropic`, `LinearMap.BilinForm.nondegenerate_weighted_sum_isotropic_of_sum_eq_one`: weighted averaging of alternating forms preserving nondegeneracy.
- `LinearMap.BilinForm.splitInducedMap_cotangent`, `LinearMap.BilinForm.bijective_splitInducedMap_cotangent`, `LinearMap.BilinForm.nondegenerate_cotangent_add_comp_snd`, `LinearMap.BilinForm.unequalRankSymplecticForm`, `LinearMap.BilinForm.unequalRankSymplecticForm_counterexample`, `LinearMap.BilinForm.exists_nontrivial_weighted_sum_nondegenerate`: canonical cotangent coupling, equal-rank sharpness counterexample on `(Fin 1 → ℚ) × (Fin 3 → ℚ)`, and positive `[Nontrivial]` weighted-averaging witness on `Fin 2 → ℚ`.

**Sources**: [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Kerdock Sets, Calderbank–Cameron–Kantor–Seidel Construction, and Projective $2$-Designs

`PaperLib.LinearAlgebra.BilinearForm.Kerdock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/Kerdock.lean) · 64 public theorems · 9 definitions · 1,025 lines

This module develops, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), the theory of binary Kerdock sets of skew-symmetric matrices over `ZMod 2`, their parity obstruction, the induced maximal systems of `2 ^ (k - 1) + 1` real mutually unbiased orthonormal bases and projective `2`-designs in `EuclideanSpace ℝ (Fin k → ZMod 2)`, and the explicit Galois-field construction of Calderbank, Cameron, Kantor, and Seidel (CCKS):

1. **Kerdock sets, upper bounds, and odd-dimension nonexistence** (`namespace Matrix`): the predicate `Matrix.IsKerdockSet` for families of `2 ^ (k - 1)` skew-symmetric `k × k` matrices over `ZMod 2` with pairwise invertible sums, the universal cardinality upper bound `Matrix.card_le_two_pow_sub_one_of_isSkewSymmZModTwo` (`S.card ≤ 2 ^ (k - 1)` for `1 ≤ k`), the singularity of skew-symmetric `ZMod 2` matrices in odd dimension (`Matrix.not_isUnit_of_isSkewSymmZModTwo_of_odd`), and the nonexistence of Kerdock sets for odd `k ≥ 3` (`Matrix.not_isKerdockSet_of_odd`).
2. **Kerdock mutually unbiased bases and projective `2`-designs** (`namespace InnerProductGeometry`): the `Option K`-indexed family `kerdockMUBFamily K` combining the standard coordinate basis with the Kerdock bases `{kerdockVec M}`, mutual unbiasedness `isMutuallyUnbiasedBases_kerdockMUBFamily`, and the projective `2`-design theorem `isProjectiveDesign_two_kerdockMUBFamily`.
3. **Standard Calderbank–Cameron–Kantor–Seidel (CCKS) construction** (`namespace Matrix`): Frobenius invariance `trace_sq_eq_trace` of the finite-field trace to `ZMod 2`, the symmetric nondegenerate pairing `ccksPairing` and linear operators `ccksMap s` on `GaloisField 2 (k - 1) × ZMod 2`, isotropy `ccksPairing_self_ccksMap`, self-adjointness `ccksPairing_ccksMap_symm`, kernel triviality `ker_ccksMap_sub_eq_bot` for `r ≠ s` when `k ≥ 2` is even, the basis-indexed matrices `ccksMatrix B s` and Kerdock sets `ccksKerdockSet B` (`isKerdockSet_ccksKerdockSet`), and the canonical `standardKerdockSet` (`isKerdockSet_standardKerdockSet`).
4. **Concrete positive and negative classifications** at `k = 2` and `k = 3`: identification `standardKerdockSet 2 _ = {0, skewSwapZModTwo}` yielding `3` mutually unbiased bases (`12` unit vectors) forming a projective `2`-design in `ℝ⁴`, non-vacuity and uniqueness on `Fin 2`, and universal nonexistence `not_isKerdockSet_fin_three` at `k = 3`.

**Main definitions**

- `Matrix.IsKerdockSet`: predicate for a `Finset` of `2 ^ (k - 1)` skew-symmetric `k × k` matrices over `ZMod 2` whose pairwise sums are units.
- `InnerProductGeometry.kerdockMUBFamily`: the `Option K`-indexed system of `|K| + 1` orthonormal bases combining the standard basis with `{kerdockVec M.1}`.
- `Matrix.ccksPairing`: the symmetric nondegenerate `ZMod 2`-bilinear pairing `(x, α) ⬝ (y, β) = Algebra.trace (ZMod 2) _ (x * y) + α * β` on `GaloisField 2 (k - 1) × ZMod 2`.
- `Matrix.ccksMap`: the `ZMod 2`-linear operator `(x, α) ↦ (s ^ 2 * x + tr(s * x) • s + α • s, tr(s * x))`.
- `Matrix.ccksMatrix`: Gram-adjoint matrix `(B i) ⬝ (ccksMap s (B j))` relative to an `𝔽₂`-basis `B` of `GaloisField 2 (k - 1) × ZMod 2`.
- `Matrix.ccksKerdockSet`, `Matrix.ccksBasis`, `Matrix.standardKerdockSet`: the CCKS family of matrices and its canonical `ccksBasis` realization.
- `Matrix.kerdockSetFinTwo`: the explicit `2`-element Kerdock set `{0, skewSwapZModTwo}` at `k = 2`.

**Main results**

- `Matrix.card_le_two_pow_sub_one_of_isSkewSymmZModTwo`: any pairwise invertible family of skew-symmetric `k × k` matrices over `ZMod 2` (`1 ≤ k`) has cardinality at most `2 ^ (k - 1)`.
- `Matrix.not_isUnit_of_isSkewSymmZModTwo_of_odd`, `Matrix.not_isKerdockSet_of_odd`: parity obstruction ruling out invertible skew-symmetric matrices in odd dimension and Kerdock sets for odd `k ≥ 3`.
- `InnerProductGeometry.isMutuallyUnbiasedBases_kerdockMUBFamily`, `InnerProductGeometry.isProjectiveDesign_two_kerdockMUBFamily`: every Kerdock set yields `2 ^ (k - 1) + 1` real mutually unbiased orthonormal bases forming a projective `2`-design.
- `Matrix.trace_sq_eq_trace`, `Matrix.trace_one_galoisField_two`, `Matrix.finrank_ccksSpace`: Frobenius invariance of the finite-field trace over `ZMod 2`, odd-degree `tr(1) = 1`, and dimension of the CCKS space.
- `Matrix.isSymm_ccksPairing`, `Matrix.nondegenerate_ccksPairing`, `Matrix.ccksPairing_self_ccksMap`, `Matrix.ccksPairing_ccksMap_symm`, `Matrix.ker_ccksMap_sub_eq_bot`, `Matrix.injective_ccksMap`: algebraic and kernel properties of the CCKS operators.
- `Matrix.isSkewSymmZModTwo_ccksMatrix`, `Matrix.injective_ccksMatrix`, `Matrix.isUnit_ccksMatrix_add`, `Matrix.isKerdockSet_ccksKerdockSet`, `Matrix.isKerdockSet_standardKerdockSet`: proof that `ccksKerdockSet B` and `standardKerdockSet k hk2` are Kerdock sets for every even `k ≥ 2`.
- `InnerProductGeometry.isMutuallyUnbiasedBases_standardKerdockSet`, `InnerProductGeometry.isProjectiveDesign_two_standardKerdockSet`: explicit MUBs and projective `2`-designs in every even dimension `k ≥ 2`.
- `Matrix.isKerdockSet_kerdockSetFinTwo`, `Matrix.eq_kerdockSetFinTwo_of_isKerdockSet`, `Matrix.standardKerdockSet_two_eq`, `Matrix.not_isKerdockSet_fin_three`, `Matrix.not_isKerdockSet_standardKerdockSet_three`, `InnerProductGeometry.isProjectiveDesign_two_standardKerdockSet_two`: classification at `k = 2` and sharpness/impossibility results at `k = 3`.

**Sources**: [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Taylor 1992](https://openalex.org/W1530075677), *The Geometry of the Classical Groups*; [Calderbank, Cameron, Kantor & Seidel 1997](https://doi.org/10.1112/s0024611597000403), *Z4-Kerdock Codes, Orthogonal Spreads, and Extremal Euclidean Line-Sets*


### Kneser's Extension Theorem over Local Domains and Discrete Valuation Rings

`PaperLib.LinearAlgebra.BilinearForm.KneserExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/KneserExtension.lean) · 13 public theorems · 8 definitions · 974 lines

This module establishes **Kneser's extension theorem** (Kitaoka, *Arithmetic of Quadratic Forms*, Theorem 1.2.2) over arbitrary local integral domains (uniformly valid in all residue and fraction field characteristics, including `2`) and derives the local orbit classification for saturated embeddings into dual lattices over discrete valuation rings.

**Main declarations**

- ### Single-vector and multi-vector Kneser extension over local domains
- `QuadraticMap.exists_isometryEquiv_single_kneser`: single-vector Kneser step over a local commutative ring `R` with fraction field `F`. Given `R`-submodules `H, L` of an `F`-vector space `U` with `Q(H) ⊆ R` and `B(L, H) ⊆ R`, equal-norm vectors `x, y ∈ L` with `y - x ∈ H` agreeing on a submodule `S` and admitting dual vectors `u₁, u₂ ∈ H ∩ S⊥`, there exists `g : Q.IsometryEquiv Q` sending `x` to `y`, fixing `S` pointwise, and satisfying `g z - z ∈ H` and `g.symm z - z ∈ H` for all `z ∈ L`.
- `QuadraticMap.exists_isometryEquiv_kneser_extension`: full multi-vector Kneser extension theorem for finite tuples `x, y : Fin r → U` in `L` with matching Gram and quadratic values, `y i - x i ∈ H`, and dual basis vectors in `H`.
- `QuadraticMap.exists_isometryEquiv_kneser_extension_dual`: strengthens `exists_isometryEquiv_kneser_extension` when `H` is the polar dual of `L`, concluding in addition that `g` and `g.symm` preserve `H`.
- ### Dual-lattice saturation and local orbit classification over PIDs and DVRs
- `QuadraticMap.isLattice_dualSubmodule_polarBilin`: for a full `R`-lattice `H` over a PID `R` with nondegenerate `Q.polarBilin`, its dual `LinearMap.BilinForm.dualSubmodule Q.polarBilin H` is again a full `R`-lattice (hence finite free).
- `QuadraticMap.dualSubmodule_dualSubmodule_polarBilin`: double duality for the symmetric polar bilinear form `Q.polarBilin` on a full `R`-lattice over a PID `R`.
- `QuadraticMap.exists_dual_vectors_of_isTorsionFree_quotient_range`: for a saturated `R`-linear embedding `X : (Fin r → R) →ₗ[R] L_dual` into the dual lattice `L_dual` of a full lattice `H` over a PID `R`, there exist dual vectors `u : Fin r → U` in `H` satisfying `Q.polarBilin (X (Pi.single i 1)) (u j) = if i = j then 1 else 0`.
- `QuadraticMap.exists_isometryEquiv_local_orbit_iff`: local orbit criterion over a DVR `R`: two saturated embeddings `X, Y : (Fin r → R) →ₗ[R] LinearMap.BilinForm.dualSubmodule Q.polarBilin H` lie in the same orbit of the congruence subgroup of `Q.IsometryEquiv Q` preserving `H` and acting trivially on `L_dual / H` if and only if `∀ a, Q (X a) = Q (Y a) ∧ (X a : U) - (Y a : U) ∈ H`.
- ### Concrete `[Nontrivial]` positive and negative witnesses
- `QuadraticMap.hyperbolicRatForm`, `QuadraticMap.hyperbolicRatForm_def`: the binary hyperbolic quadratic form `Q(a, b) = a * b` on `Fin 2 → ℚ`.
- `QuadraticMap.twoPrimeIdeal`, `QuadraticMap.TwoLocal`: the dyadic DVR `Localization.AtPrime (Ideal.span {(2 : ℤ)})` of residue characteristic `2`.
- `QuadraticMap.exists_isometryEquiv_local_orbit_twoLocal_witness`: positive witness over `ℤ_(2)` exhibiting distinct saturated rank-`1` embeddings mapped to each other by an `H`-preserving congruence isometry.
- `QuadraticMap.not_exists_isometryEquiv_local_orbit_norm_mismatch_witness` and `QuadraticMap.not_exists_isometryEquiv_local_orbit_coset_mismatch_witness`: negative witnesses over `ℤ_(2)` showing sharpness of both the quadratic-value and modulo-`H` congruence conditions.

**Sources**: [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Kneser 2002](https://doi.org/10.1007/978-3-642-56380-5), *Quadratische Formen*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Classification of Orthochronous Lorentzian Isometries

`PaperLib.LinearAlgebra.BilinearForm.LorentzianIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/LorentzianIsometry.lean) · 55 public theorems · 7 definitions · 1,121 lines

For a symmetric bilinear form $B$ on a real vector space $V$ satisfying `LinearMap.BilinForm.HasHodgeIndexAt` at a timelike vector $h$, building on `PaperLib.LinearAlgebra.BilinearForm.LorentzianSpectrum`, this module establishes:

1. Future positive cone `posConeAt`, orthochronous isometries `IsOrthochronousAt`, cone invariance, and `orthochronousSubgroup`.
2. Elliptic, parabolic, and loxodromic predicates, mutual exclusivity, conjugation, unique parabolic isotropic eigenray, and `HasHodgeIndexAt.trichotomy_of_isOrthochronousAt`.
3. Unit-circle spectra, complex semisimplicity dichotomy, infinite order and integral isotropic eigenrays of parabolic isometries, and the Eichler projection `eichlerProj`.

**Main declarations**

- `posConeAt`, `IsOrthochronousAt`, `orthochronousSubgroup`, `IsEllipticLorentz`, `IsLoxodromicLorentz`, `IsParabolicLorentz`, `HasHodgeIndexAt.trichotomy_of_isOrthochronousAt`, `HasHodgeIndexAt.exists_unique_ray_of_isParabolicLorentz`, `HasHodgeIndexAt.isParabolicLorentz_iff_unique_isotropic_ray`.
- `HasHodgeIndexAt.iSup_eigenspace_baseChange_eq_top_of_isEllipticLorentz`, `HasHodgeIndexAt.iSup_eigenspace_baseChange_eq_top_of_isLoxodromicLorentz`, `HasHodgeIndexAt.iSup_eigenspace_baseChange_ne_top_of_isParabolicLorentz`, `HasHodgeIndexAt.pow_ne_id_of_isParabolicLorentz`, `isOfFinOrder_of_isEllipticLorentz_int`, `exists_fixed_isotropic_int_of_isParabolicLorentz`, `eichlerProj`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; Bourbaki 2007, *Algèbre. Chapitre IX*; [McMullen 2002](https://doi.org/10.1007/s102400200001), *Coxeter groups, Salem numbers and the Hilbert metric*


### Parabolic Lorentzian Dynamics, Stabilizers, and Classification Witnesses

`PaperLib.LinearAlgebra.BilinearForm.LorentzianParabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/LorentzianParabolic.lean) · 14 public theorems · 2 definitions · 809 lines

Building on `PaperLib.LinearAlgebra.BilinearForm.LorentzianIsometry`, this module proves:

1. **Quadratic projective attraction**: for a parabolic isometry `f` fixing a nonzero isotropic vector `x`, positive scalar multiples of `f ^ m z` converge to `x` whenever `0 < B x z` (in particular for every `z` in `B.posConeAt h` when `0 < B h x`).
2. **Virtual abelianity of integral isotropic stabilizers**: every subgroup `G` of integral `B`-isometries preserving a nonzero isotropic real ray `ℝ ∙ ((1 : ℝ) ⊗ₜ[ℤ] x)` contains a normal finite-index abelian subgroup.
3. **Non-vacuity and sharpness witnesses**: `-id` failing orthochronicity, elliptic rotation and loxodromic hyperbolic witnesses, integral parabolic Eichler transvection `lorentzParabolicWitness`, and `not_isParabolicLorentz_lorentzForm_one`.

**Main declarations**

- `HasHodgeIndexAt.exists_pos_smul_tendsto_of_isParabolicLorentz`, `HasHodgeIndexAt.exists_pos_smul_tendsto_of_isParabolicLorentz_of_mem_posConeAt`.
- `orthochronousIsotropicStabilizer`, `mem_orthochronousIsotropicStabilizer_iff`, `exists_normal_finiteIndex_comm_isotropicStabilizer_int`.
- `not_isOrthochronousAt_neg_id_lorentzForm`, `isEllipticLorentz_baseChange_lorentzRotationWitness`, `isLoxodromicLorentz_baseChange_lorentzHyperbolicWitness`, `lorentzParabolicWitness`, `isParabolicLorentz_baseChange_lorentzParabolicWitness`, `not_isParabolicLorentz_lorentzForm_one`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [McMullen 2002](https://doi.org/10.1007/s102400200001), *Coxeter groups, Salem numbers and the Hilbert metric*


### Spectral Properties of Real and Integral Lorentzian Isometries

`PaperLib.LinearAlgebra.BilinearForm.LorentzianSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/LorentzianSpectrum.lean) · 72 public theorems · 9 definitions · 1,455 lines

A real symmetric bilinear form $B$ on a finite-dimensional real vector space $V$ satisfying the Hodge index condition `LinearMap.BilinForm.HasHodgeIndexAt` at a timelike vector $h$ (signature $(1, \dim V - 1)$) strongly constrains the complex spectrum of every isometry $f$ of $B$. Built on `HasHodgeIndexAt` (`PaperLib.AlgebraicGeometry.K3Surface.Severi`), sesquilinear complexification (`TauCeti.LinearAlgebra.BilinearForm.Complexification`), and Kronecker's theorem / Salem numbers (`PaperLib.NumberTheory.AlgebraicIntegers.PisotSalem`), this module develops:

1. Standard Lorentzian form `lorentzForm` on $R \times (\mathrm{Fin}\,n \to R)$ and base-change isometry `lorentzFormBaseChangeEquiv`.
2. Hodge-index geometry: nondegeneracy, timelike rebasing `HasHodgeIndexAt.of_self_pos`, absence of 2D isotropic subspaces, future-cone pairing positivity, and positive-definite `timelikeCompanionForm`.
3. Self-reciprocal characteristic polynomials for isometries of left-separating forms on finite free modules over integral domains.
4. Real Lorentzian spectrum: off-unit-circle roots are real with isotropic eigenvectors, at most one root lies outside (and one inside) the unit circle (simple, $> 1$ when orthochronous), and fixing a nonzero isotropic or timelike vector puts all roots on the unit circle (with complex diagonalizability in the timelike case).
5. Integral Lorentzian isometries: Galois conjugacy of $a$ and $a^{-1}$, the Salem-or-root-of-unity dichotomy, Salem criterion, and finite order when fixing a timelike vector (general and specialized to `lorentzForm ℤ n`).
6. Non-vacuity and sharpness witnesses on `lorentzForm ℤ 2` and signature-$(2, 2)$ space.

**Main declarations**

- `lorentzForm`, `isSymm_lorentzForm`, `nondegenerate_lorentzForm`, `hasHodgeIndexAt_lorentzForm`, `lorentzFormBaseChangeEquiv`, `HasHodgeIndexAt.of_self_pos`, `HasHodgeIndexAt.exists_smul_eq_of_isotropic`, `HasHodgeIndexAt.pairing_pos_of_pos_of_nonneg`, `timelikeCompanionForm`, `HasHodgeIndexAt.posDef_timelikeCompanionForm`.
- `det_eq_one_or_neg_one_of_isIsometry`, `charpoly_eq_reverse_of_isIsometry`, `aeval_inv_charpoly_eq_zero`.
- `HasHodgeIndexAt.exists_isotropic_eigenvector_of_norm_ne_one`, `HasHodgeIndexAt.eq_of_aeval_charpoly_of_one_lt_norm`, `HasHodgeIndexAt.rootMultiplicity_charpoly_eq_one_of_norm_ne_one`, `HasHodgeIndexAt.one_lt_re_of_orthochronous`, `HasHodgeIndexAt.norm_eq_one_of_fixed_isotropic`, `HasHodgeIndexAt.norm_eq_one_of_fixed_timelike`, `HasHodgeIndexAt.iSup_eigenspace_baseChange_eq_top_of_fixed_timelike`.
- `inv_mem_rootSet_minpoly_rat_of_lorentzian_int`, `minpoly_int_inv_eq_of_lorentzian_int`, `isOfFinOrder_or_exists_real_gt_one_conjugate_of_lorentzian_int`, `isSalem_re_of_lorentzian_int_of_orthochronous`, `isOfFinOrder_of_fixed_timelike_int`, `isOfFinOrder_of_fixed_timelike_lorentzForm_int`.
- `lorentzHyperbolicWitness`, `lorentzRotationWitness`, `signatureTwoTwoForm`, `signatureTwoTwoIso`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; Bourbaki 2007, *Algèbre. Chapitre IX*; [McMullen 2002](https://doi.org/10.1007/s102400200001), *Coxeter groups, Salem numbers and the Hilbert metric*


### Metabolic Bilinear Spaces, Split Recognition, and Tensor Absorption

`PaperLib.LinearAlgebra.BilinearForm.Metabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/Metabolic.lean) · 120 public theorems · 25 definitions · 1,097 lines

Following Knebusch and Milnor–Husemoller, the trivial objects of symmetric bilinear Witt theory in arbitrary characteristic are *metabolic* spaces: nondegenerate symmetric bilinear spaces admitting a Lagrangian submodule `L = B.orthogonal L`. This module develops structural `IsometryEquiv` combinators, core definitions (`HasLagrangian`, `IsMetabolic`, `IsAnisotropic`, `splitMetabolic`, `symmHyperbolic`, `symmHyperbolicPlane`), split-metabolic duality, shear trivialization when `2` is invertible vs. `ZMod 2` counterexample, closure rules, opposite-form diagonal Lagrangians, tensor-product absorption, and split recognition over arbitrary fields.

**Main declarations**

- `IsometryEquiv.prod`, `IsometryEquiv.prodComm`, `IsometryEquiv.prodAssoc`, `IsometryEquiv.prodLeftComm`, `IsometryEquiv.prodZeroRight`, `IsometryEquiv.prodZeroLeft`, `IsometryEquiv.smul`, `IsometryEquiv.neg`, `neg_prod`, `IsometryEquiv.prodRestrictOrthogonal`, `IsometryEquiv.tmul`, `IsometryEquiv.prodTmul`, `IsometryEquiv.tmulProd`, `IsometryEquiv.tmulComm`, `IsometryEquiv.tmulAssoc`, `neg_tmul`, `tmul_neg`: structural isometric equivalences and sign laws.
- `HasLagrangian`, `IsMetabolic`, `IsAnisotropic`, `splitMetabolic`, `symmHyperbolic`, `symmHyperbolicPlane`, `isLagrangian_neg_iff`: predicates, negation invariance, and canonical split-metabolic / symmetric-hyperbolic forms.
- `isSymm_splitMetabolic`, `instIsPerfPairSplitMetabolic`, `symmHyperbolicShearEquiv`, `not_equivalent_splitMetabolic_mul_symmHyperbolic_zmod_two`, `diagonalSubmodule`, `isMetabolic_prod_neg`, `IsLagrangian.tmul_right`, `IsMetabolic.tmul_right`, `isMetabolic_iff_exists_isometryEquiv_splitMetabolic`, `exists_isometryEquiv_symmHyperbolic_iff_exists_isCompl_isLagrangian`, `exists_isCompl_isLagrangian_iff_isAlt_of_two_eq_zero`: split-metabolic structure, diagonal Lagrangians, tensor absorption, and split recognition.

**Sources**: [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Baeza 1978](https://doi.org/10.1007/bfb0070341), *Quadratic Forms Over Semilocal Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Null Polarities and the Alternating Bilinear Representation Theorem

`PaperLib.LinearAlgebra.BilinearForm.NullPolarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/NullPolarity.lean) · 25 public theorems · 3 definitions · 1,060 lines

This module formalizes abstract null polarities on vector spaces over arbitrary fields (including characteristic `2`) and proves the bidirectional correspondence between null polarities and nondegenerate alternating bilinear forms under standard Lean axioms.

**Main declarations**

- **Null polarity predicate & basic API**: `LinearMap.BilinForm.IsNullPolarity`, `LinearMap.BilinForm.isNullPolarity_def`, `LinearMap.BilinForm.isNullPolarity_iff`, `LinearMap.BilinForm.IsNullPolarity.finrank_add_one`, `LinearMap.BilinForm.IsNullPolarity.le_self`, `LinearMap.BilinForm.IsNullPolarity.le_comm`, `LinearMap.BilinForm.IsNullPolarity.eq_of_eq`, `LinearMap.BilinForm.IsNullPolarity.congr`, `LinearMap.BilinForm.IsNullPolarity.finiteDimensional`, `LinearMap.BilinForm.IsNullPolarity.ne_one_finrank`.
- **Alternating forms & isotropic planes**: `LinearMap.BilinForm.IsAlt.isNullPolarity_orthogonal`, `LinearMap.BilinForm.IsAlt.isIsotropic_sup_iff_le_orthogonal`, `LinearMap.BilinForm.IsAlt.orthogonal_eq_biUnion_isotropic_planes`, `LinearMap.BilinForm.isEmpty_isotropic_planes_of_finrank_eq_two`, `LinearMap.BilinForm.nondegenerate_skewSymmFinTwo`.
- **Representation theorem & parity**: `LinearMap.BilinForm.exists_isAlt_nondegenerate_of_isNullPolarity`, `LinearMap.BilinForm.isNullPolarity_iff_exists_isAlt_nondegenerate`, `LinearMap.BilinForm.IsNullPolarity.even_finrank`.
- **Benchmarks**: `LinearMap.BilinForm.symplecticFinFour`, `LinearMap.BilinForm.isAlt_symplecticFinFour`, `LinearMap.BilinForm.nondegenerate_symplecticFinFour`, `LinearMap.BilinForm.isNullPolarity_orthogonal_symplecticFinFour`, `LinearMap.BilinForm.isNullPolarity_orthogonal_symplecticFinFour_zmod_two`, `LinearMap.BilinForm.exists_isNullPolarity_fin_four_zmod_two`, `LinearMap.BilinForm.not_exists_isNullPolarity_fin_three_zmod_two`.

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*; [Taylor 1992](https://openalex.org/W1530075677), *The Geometry of the Classical Groups*


### Orthogonal Projections onto Definite Subspaces and Sherman–Morrison Dual Frames

`PaperLib.LinearAlgebra.BilinearForm.OrthogonalProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/OrthogonalProjection.lean) · 58 public theorems · 9 definitions · 940 lines

This module develops coordinate-free orthogonal projections onto positive-definite subspaces of indefinite real symmetric bilinear spaces, together with exact Sherman–Morrison rank-1 Gram perturbations and biorthogonal dual frames, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Orthogonal projections onto definite subspaces**: For a symmetric real bilinear form `B` on a finite-dimensional space `V` and a positive-definite subspace `H ≤ V`, `H` and `B.orthogonal H` are complementary, yielding `LinearMap.BilinForm.orthoProj` onto `H` along `B.orthogonal H` and Pythagoras' identity. When `B` is negative definite on `B.orthogonal H`, any equal-rank positive-definite subspace `P ≤ V` maps isomorphically onto `H` via `LinearMap.BilinForm.orthoProjEquiv`, and every nonzero nonnegative vector `c` (`0 ≤ B c c`) has nonzero projection onto `H`.
2. **Sherman–Morrison rank-1 Gram perturbation and exact dual frames**: Over any symmetric real bilinear space `(V, B)`, given an orthonormal family `θ : ι → V`, an orthogonal `-2`-root `δ`, unit `x : ι → ℝ` (`∑ i, x i ^ 2 = 1`), and `ε : ℝ`, `LinearMap.BilinForm.perturbedFrame` has rank-1 perturbed Gram entries `(if i = j then 1 else 0) - (ε ^ 2 / 2) * (x i * x j)`, invariant image under any linear map killing `δ`, positive-definite span for `ε ^ 2 < 2` (with sharp isotropic failure at `ε = √2`), and an explicit biorthogonal dual frame `LinearMap.BilinForm.dualFrame` for `ε ^ 2 ≠ 2` with exact root-wall pairings and non-root stability.
3. **Concrete signature `(3, 1)` witnesses**: `[Nontrivial]` witnesses on `Fin 4 → ℝ` with the Lorentzian form of signature `(3, 1)` and `x` on the unit 2-sphere `S^2`.

**Main definitions**

- `LinearMap.BilinForm.orthoProj`: the `B`-orthogonal projection `V →ₗ[ℝ] H` onto a positive-definite subspace `H` along `B.orthogonal H`.
- `LinearMap.BilinForm.orthoProjEquiv`: the comparison linear equivalence `P ≃ₗ[ℝ] H` between two equal-rank positive-definite subspaces when `B.orthogonal H` is negative definite.
- `LinearMap.BilinForm.perturbedFrame`: rank-1 perturbed frame `ω i = θ i - (ε / 2) • (x i • δ)`.
- `LinearMap.BilinForm.dualFrame`: exact Sherman–Morrison biorthogonal dual frame `ω^* j` for `ε ^ 2 ≠ 2`.
- `LinearMap.BilinForm.dualFrameStabilityThreshold`: quantitative threshold `ε₀(α) > 0` for non-root stability.
- `LinearMap.BilinForm.lorentzThreeOneBilin`, `LinearMap.BilinForm.lorentzThreeOnePosSubspace`, `LinearMap.BilinForm.lorentzThreeOneOrthoBasis`, `LinearMap.BilinForm.lorentzThreeOneRoot`: standard signature `(3, 1)` bilinear form, 3-plane, orthonormal frame, and `-2`-root on `Fin 4 → ℝ`.

**Main results**

- `LinearMap.BilinForm.isCompl_orthogonal_of_posDef`, `LinearMap.BilinForm.orthoProj_apply_mem`, `LinearMap.BilinForm.orthoProj_apply_of_mem_orthogonal`, `LinearMap.BilinForm.ker_orthoProj`, `LinearMap.BilinForm.apply_sub_orthoProj_eq_zero`, `LinearMap.BilinForm.apply_orthoProj_self_add_sub`, `LinearMap.BilinForm.inf_orthogonal_eq_bot_of_posDef_of_negDef`, `LinearMap.BilinForm.orthoProj_ne_zero_of_nonneg`: orthogonal direct-sum decomposition, Pythagoras' identity, definiteness separation, and non-vanishing of projections.
- `LinearMap.BilinForm.perturbedFrame_pairing`, `LinearMap.BilinForm.perturbedFrame_orthoProj`, `LinearMap.BilinForm.perturbedFrame_quadForm`, `LinearMap.BilinForm.mul_le_perturbedFrame_quadForm`, `LinearMap.BilinForm.linearIndependent_perturbedFrame`, `LinearMap.BilinForm.posDef_restrict_span_perturbedFrame`, `LinearMap.BilinForm.not_posDef_restrict_span_perturbedFrame_sqrt_two`: Sherman–Morrison rank-1 frame perturbation, positive-definiteness criterion, and `√2` sharpness counterexample.
- `LinearMap.BilinForm.perturbedFrame_dualFrame_pairing`, `LinearMap.BilinForm.dualFrame_mem_span`, `LinearMap.BilinForm.eq_sum_pairing_dualFrame_smul_of_mem_span`, `LinearMap.BilinForm.existsUnique_mem_span_pairing_eq`, `LinearMap.BilinForm.apply_root_perturbedFrame`, `LinearMap.BilinForm.apply_root_dualFrame`, `LinearMap.BilinForm.sum_dualFrame_mul_theta_pos_of_mem_Ioo`: exact biorthogonality, span uniqueness, root-wall formulas, and quantitative non-root stability.
- `LinearMap.BilinForm.posDef_perturbedFrame_lorentzThreeOne`, `LinearMap.BilinForm.not_posDef_perturbedFrame_lorentzThreeOne_sqrt_two`, `LinearMap.BilinForm.lorentzThreeOne_concrete_sphere_witness`: concrete `S^2` and signature `(3, 1)` witnesses on `Fin 4 → ℝ`.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Orthogonality-Preserving Equivalences, Symplectic Similitudes, and Finite-Field Automorphisms

`PaperLib.LinearAlgebra.BilinearForm.OrthogonalScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/OrthogonalScaling.lean) · 28 public theorems · 2 definitions · 581 lines

For a nondegenerate alternating bilinear form `B₁` over a field `K`, any alternating form `B₂` whose orthogonality relation contains that of `B₁` (`∀ u v, B₁ u v = 0 → B₂ u v = 0`) is a scalar multiple `c • B₁` (with `c ∈ Kˣ` unique whenever `B₂ ≠ 0`). Pulling back along a semilinear equivalence `e : V ≃ₛₗ[σ] W` over an isomorphism of fields shows that every orthogonality-preserving semilinear equivalence between alternating spaces (with `B₁` nondegenerate and `B₂ ≠ 0`) is a semilinear symplectic similitude `B₂ (e u) (e v) = c * σ (B₁ u v)` for a unique unit `c`, and in particular every `K`-linear orthogonality-preserving automorphism of `(V, B)` lies in `similitudeAutSubgroup B`.

**Main definitions**

- `FiniteField.ringEquivMulEquivAlgEquiv`: multiplicative isomorphism `(R ≃+* R) ≃* (R ≃ₐ[ZMod p] R)` for any `(ZMod p)`-algebra `R`, with API lemmas `FiniteField.ringEquivMulEquivAlgEquiv_def`, `FiniteField.coe_ringEquivMulEquivAlgEquiv_apply`, `FiniteField.coe_ringEquivMulEquivAlgEquiv_symm_apply`, and `FiniteField.toRingEquiv_ringEquivMulEquivAlgEquiv`.

**Main results**

- `LinearMap.BilinForm.IsAlt.exists_smul_eq_of_orthogonal_subset`, `LinearMap.BilinForm.IsAlt.existsUnique_smul_eq_of_orthogonal_subset`, `LinearMap.BilinForm.IsAlt.exists_unit_smul_eq_of_orthogonal_subset`, `LinearMap.BilinForm.IsAlt.existsUnique_unit_smul_eq_of_orthogonal_subset`: proportionality of alternating bilinear forms from inclusion of orthogonality relations, with unit upgrade and uniqueness.
- `LinearMap.BilinForm.IsAlt.exists_unit_smul_of_semilinear_orthogonal`, `LinearMap.BilinForm.IsAlt.exists_unit_isSimilitudeWith_of_orthogonal`, `LinearMap.BilinForm.IsAlt.mem_similitudeAutSubgroup_of_orthogonal`: semilinear symplectic similitude characterization of orthogonality-preserving equivalences, specialization to `PaperLib.LinearMap.BilinForm.IsSimilitudeWith`, and membership in `similitudeAutSubgroup B`.
- `Matrix.isAlt_toBilin'_J`, `Matrix.nondegenerate_toBilin'_J`, `Matrix.vecMul_dotProduct_J_mulVec_eq`, `Matrix.isSymplecticSimilitude_iff_vecMul_dotProduct`, `Matrix.IsSymplecticSimilitude.vecMul_dotProduct_J_mulVec`, `Matrix.isSymplecticSimilitude_of_vecMul_orthogonal`, `Matrix.existsUnique_isSymplecticSimilitude_of_vecMul_orthogonal`: matrix `vecMul` characterization of `PaperLib.SymplecticMatrix.IsSymplecticSimilitude` from `J`-orthogonality preservation.
- `FiniteField.natCard_ringEquiv_eq_finrank_of_algebra`, `FiniteField.natCard_ringEquiv_eq_finrank`: Galois cardinality formula `Nat.card (F ≃+* F) = Module.finrank (ZMod p) F`.
- `Matrix.siegelDiag_finTwo_rat_isUnit`, `Matrix.siegelDiag_finTwo_rat_vecMul_orthogonal`, `Matrix.isSymplecticSimilitude_siegelDiag_finTwo_rat`, `Matrix.siegelDiag_finTwo_rat_not_mem_symplecticGroup`, `Matrix.isUnit_fromBlocks_diag_two_one_rat`, `Matrix.not_vecMul_orthogonal_fromBlocks_diag_two_one_rat`, `Matrix.not_isSymplecticSimilitude_fromBlocks_diag_two_one_rat`, `FiniteField.natCard_ringEquiv_galoisField_two_two`: explicit non-isometry and non-similitude examples over `ℚ`, and the automorphism count of `GaloisField 2 2`.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Otsuki's Bilinear Lemma and the Gauss–Otsuki Curvature Inequality

`PaperLib.LinearAlgebra.BilinearForm.Otsuki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/Otsuki.lean) · 16 public theorems · 5 definitions · 779 lines

This module develops Otsuki's bilinear lemma for anisotropic symmetric bilinear maps `β : V →ₗ[ℝ] V →ₗ[ℝ] W` from a finite-dimensional real inner product space `V` into a finite-dimensional real vector space `W` with `2 ≤ Module.finrank ℝ V` and `Module.finrank ℝ W ≤ Module.finrank ℝ V - 1`: there exist linearly independent orthogonal vectors `X, Y : V` satisfying `‖Y‖ = 1`, `1 ≤ ‖X‖`, `β X X = β Y Y`, and `β X Y = 0`. It also specializes the existence theorem to `EuclideanSpace ℝ (Fin k)` and `EuclideanSpace ℝ (Fin q)`, proves the Gauss–Otsuki sectional curvature lower bound when `W` carries a real inner product and `c * ‖v‖ ^ 2 ≤ ‖β v v‖`, and illustrates the theorem and the necessity of anisotropy on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 1)`.

**Main declarations**

- `LinearMap.BilinMap.IsAnisotropicSymm`, `LinearMap.BilinMap.isAnisotropicSymm_def`, `LinearMap.BilinMap.isAnisotropicSymm_iff`, `LinearMap.BilinMap.IsAnisotropicSymm.symm`, `LinearMap.BilinMap.IsAnisotropicSymm.ne_zero_of_ne_zero`, `LinearMap.BilinMap.IsAnisotropicSymm.restrict`, `LinearMap.BilinMap.IsAnisotropicSymm.comp`: anisotropic symmetric real bilinear maps and their basic API.
- `LinearMap.BilinMap.exists_orthogonal_otsuki_pair`: Otsuki's bilinear lemma for any finite-dimensional real inner product space `V` and vector space `W` with `2 ≤ Module.finrank ℝ V` and `Module.finrank ℝ W ≤ Module.finrank ℝ V - 1`.
- `LinearMap.BilinMap.exists_otsuki_pair_euclideanSpace`: specialization to `EuclideanSpace ℝ (Fin k)` and `EuclideanSpace ℝ (Fin q)`.
- `LinearMap.BilinMap.le_div_sub_sq_of_otsuki_pair`: the Gauss–Otsuki algebraic curvature inequality for an Otsuki pair when `β` has uniformly bounded-below diagonal norm.
- `LinearMap.BilinMap.stdInnerBilinFinTwoToOne`, `LinearMap.BilinMap.isAnisotropicSymm_stdInnerBilinFinTwoToOne`, `LinearMap.BilinMap.exists_otsuki_pair_stdInnerBilinFinTwoToOne`, `LinearMap.BilinMap.le_div_sub_sq_stdInnerBilinFinTwoToOne`, `LinearMap.BilinMap.hyperbolicBilinFinTwoToOne`, `LinearMap.BilinMap.not_isAnisotropicSymm_hyperbolicBilinFinTwoToOne`, `LinearMap.BilinMap.not_exists_otsuki_pair_hyperbolicBilinFinTwoToOne`: concrete examples on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 1)` illustrating the main theorems and the necessity of anisotropy.

**Sources**: [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry*; [Otsuki 1953](https://doi.org/10.3792/pja/1195570690), *On the existence of solutions of a system of quadratic equations and its geometrical application*


### Product Symplectic Bilinear Forms, Tower Dimensions, and Goursat Duality

`PaperLib.LinearAlgebra.BilinearForm.ProductSymplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/ProductSymplectic.lean) · 30 public theorems · 5 definitions · 870 lines

This module develops product symplectic bilinear forms `prodSymplectic`, the symplectic coordinate swap `symplecticSwap`, the characteristic-free alternating four-layer tower dimension formulas, and the Goursat subquotient duality of orthogonal complements under `prodSymplectic`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.LinearMap.BilinForm.prodSymplectic`: product symplectic bilinear form on `M × M` sending `((a, b), (c, d))` to `B b c - B a d`.
- `PaperLib.LinearMap.BilinForm.symplecticSwap`: linear automorphism `(M × M) ≃ₗ[R] (M × M)` sending `(a, b)` to `(b, -a)`.
- `PaperLib.LinearMap.BilinForm.orthogonalQuotEquiv`: canonical identification of `B.orthogonal N ⧸ (B.orthogonal E).submoduleOf (B.orthogonal N)` with `Module.Dual K (E ⧸ N.submoduleOf E)` for `N ≤ E` when `B` is symmetric and nondegenerate.
- `PaperLib.LinearMap.BilinForm.orthogonalQuotBasisEquiv`: basis-induced identification of `B.orthogonal N ⧸ (B.orthogonal E).submoduleOf (B.orthogonal N)` with `E ⧸ N.submoduleOf E`.

**Main results**

- `PaperLib.LinearMap.BilinForm.orthogonal_prod_bilin`: componentwise orthogonal complement `(B₁.prod B₂).orthogonal (W₁.prod W₂) = (B₁.orthogonal W₁).prod (B₂.orthogonal W₂)` for the orthogonal direct sum `B₁.prod B₂` from `TauCeti`.
- `PaperLib.LinearMap.BilinForm.isAlt_prodSymplectic_iff`, `PaperLib.LinearMap.BilinForm.nondegenerate_prodSymplectic`, `PaperLib.LinearMap.BilinForm.orthogonal_prod_prodSymplectic`: alternating criterion, nondegeneracy from nondegeneracy of `B`, and swapped orthogonal complements.
- `PaperLib.LinearMap.BilinForm.prod_symplecticSwap_symplecticSwap`, `PaperLib.LinearMap.BilinForm.prod_symplecticSwap_left`, `PaperLib.LinearMap.BilinForm.prodSymplectic_symplecticSwap_right`, `PaperLib.LinearMap.BilinForm.prodSymplectic_symplecticSwap_symplecticSwap`, `PaperLib.LinearMap.BilinForm.orthogonal_map_symplecticSwap_prod`, `PaperLib.LinearMap.BilinForm.orthogonal_map_symplecticSwap_prodSymplectic`, `PaperLib.LinearMap.BilinForm.orthogonal_prodSymplectic_eq_orthogonal_map_symplecticSwap`, `PaperLib.LinearMap.BilinForm.orthogonal_prod_eq_orthogonal_map_symplecticSwap`: isometry and orthogonal-complement intertwining identities connecting `B.prod B` and `prodSymplectic B`.
- `PaperLib.LinearMap.BilinForm.IsAlt.even_finrank_quot_inf_orthogonal`, `PaperLib.LinearMap.BilinForm.IsAlt.even_finrank_sup_orthogonal_quot`, `PaperLib.LinearMap.BilinForm.IsAlt.tower_finrank_formulas`: characteristic-free even-dimension and four-layer tower dimension formulas relative to an arbitrary subspace `H ≤ V`.
- `PaperLib.LinearMap.BilinForm.orthogonal_prodSymplectic_relKer`, `PaperLib.LinearMap.BilinForm.orthogonal_prodSymplectic_relIndet`, `PaperLib.LinearMap.BilinForm.orthogonal_prodSymplectic_relDom`, `PaperLib.LinearMap.BilinForm.orthogonal_prodSymplectic_relRange`, `PaperLib.LinearMap.BilinForm.orthogonal_prodSymplectic_goursat_spec`: kernel, indeterminacy, domain, range, and Goursat duality specification for `(prodSymplectic B).orthogonal H`.
- `PaperLib.LinearMap.BilinForm.exists_isAlt_nondegenerate_even_finrank_zmod_two`, `PaperLib.LinearMap.BilinForm.exists_isSymm_not_isAlt_nondegenerate_odd_finrank_zmod_two`: characteristic-`2` witnesses for nondegenerate alternating `prodSymplectic` spaces versus non-alternating odd-dimensional symmetric spaces.

**Sources**: [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Integral Quadratic Refinements, Transvection Stabilizers, and Primitive Orbit Transitivity

`PaperLib.LinearAlgebra.BilinearForm.QuadraticRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/QuadraticRefinement.lean) · 79 public theorems · 17 definitions · 1,487 lines

Quadratic refinements `q : M → ZMod 2` of alternating bilinear forms `B : LinearMap.BilinForm ℤ M` over `ℤ`, radical-quotient descent to `hB.quotientKer`, symplectic transvection transformation laws, mod-`2` theta-characteristic / Arf invariant bridge and normal forms on `stdSymplecticBilin g`, stabilizer separation, non-invariance for `g ≥ 2`, primitive orbit transitivity and invariant subgroup classification for `g ≥ 3`, and `g = 1` sharpness witnesses, proved under standard Lean axioms.

**Main declarations**

- `PaperLib.LinearMap.BilinForm.IsQuadraticRefinement`, `IsQuadraticRefinement.kerHom`, `IsQuadraticRefinement.subHom`, `IsQuadraticRefinement.subQuotientKerHom`, `IsQuadraticRefinement.add_hom`, `IsQuadraticRefinement.descendQuotientKer`, `IsQuadraticRefinement.descends_quotientKer_iff`.
- `PaperLib.LinearMap.BilinForm.symplecticQuadStabilizer`, `IsAlt.symplecticTransvectionElem`, `IsQuadraticRefinement.map_symplecticTransvection`, `IsQuadraticRefinement.symplecticTransvectionElem_mem_quadStabilizer_iff`, `IsQuadraticRefinement.transvection_one_mem_quadStabilizer_iff_of_odd`.
- `PaperLib.LinearMap.BilinForm.stdSymplecticBilin`, `isAlt_stdSymplecticBilin`, `isPerfPair_stdSymplecticBilin`, `stdSymplecticMod2`, `stdQuadraticRefinement`, `stdSymplecticChar`, `stdSymplecticArf`, `exists_isometryGroup_comp_normalForm`, `exists_isometryGroup_comp_eq_normalFormZero`, `exists_isometryGroup_comp_eq_normalFormOne`.
- `PaperLib.LinearMap.BilinForm.symplecticQuadStabilizer_ne_of_ne`, `PaperLib.LinearMap.BilinForm.symplecticQuadStabilizer_eq_of_le`, `PaperLib.LinearMap.BilinForm.symplecticQuadStabilizer_ne_top_of_two_le`, `PaperLib.LinearMap.BilinForm.stdSymplectic_exists_mem_quadStabilizer_apply_eq`, `PaperLib.LinearMap.BilinForm.addSubgroup_eq_zsmul_top_of_symplecticQuadStabilizer_invariant`, `PaperLib.LinearMap.BilinForm.symplecticQuadStabilizer_odd_one_eq_top`, `PaperLib.LinearMap.BilinForm.exists_invariant_addSubgroup_ne_smul_top_one`.

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Arf 1941](https://doi.org/10.1515/crll.1941.183.148), *Untersuchungen über quadratische Formen in Körpern der Charakteristik 2. (Teil I.)*; [Johnson 1980](https://doi.org/10.1112/jlms/s2-22.2.365), *Spin Structures and Quadratic Forms on Surfaces*


### Spectral Theorem and Rayleigh Quotients over Real Closed Fields

`PaperLib.LinearAlgebra.BilinearForm.RealClosedSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/RealClosedSpectral.lean) · 56 public theorems · 10 definitions · 1,013 lines

Flags: 1 formalization caveat

Over an arbitrary real closed field `K` (where metric completeness and unit-sphere compactness are unavailable), this module develops, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), the induced `K`-valued bilinear seminorm, reality of characteristic roots via `QuadraticAlgebra K (-1) 0`, the finite-dimensional sorted orthonormal spectral theorem, orthogonal-complement Rayleigh-quotient bounds, and sharpness counterexamples for endomorphisms self-adjoint with respect to a positive definite symmetric `K`-bilinear form:

1. **Algebraic Cauchy–Schwarz and `nonnegSqrt` seminorm**: squared Cauchy–Schwarz and isotropic kernel characterization over strictly linearly ordered commutative rings, together with the `K`-valued seminorm `LinearMap.IsPosSemidef.bilinNorm` (`u ↦ √(B u u)` via `TauCeti.RealClosure.nonnegSqrt`), absolute homogeneity, Cauchy–Schwarz, subadditivity, and point separation under `LinearMap.IsPosDef`.
2. **Reality of characteristic roots and unit eigenvectors**: over `QuadraticAlgebra K (-1) 0`, every root of `T.charpoly` has zero imaginary part, `T.charpoly` splits completely in `K[X]`, and every nontrivial finite-dimensional space admits a `B`-unit eigenvector of `T`.
3. **Sorted orthonormal spectral decomposition**: `LinearMap.IsPosDef.eigenvalues` (monotone on `Fin (Module.finrank K V)`) and `LinearMap.IsPosDef.eigenbasis` (`B`-orthonormal eigenbasis of `T`), Fourier coordinate and Parseval expansions, characteristic-polynomial and trace formulas, and equality of geometric and algebraic multiplicities.
4. **Rayleigh quotient and variational bounds**: scale invariance of `LinearMap.rayleighQuotient`, evaluation on `eigenbasis`, and `IsLeast` / `IsGreatest` characterizations of the `k`-th eigenvalue on the `B`-orthogonal complements of the lower and upper spectral subspaces.
5. **Weighted witness and hypothesis-sharpness counterexamples**: a non-Euclidean weighted witness on `Fin 2 → K` over any real closed field `K` with irrational eigenvalues `1 ∓ √2`, paired with the symmetric reflection `Matrix.of ![![1, 1], ![1, -1]]` over `ℚ` (`¬ IsRealClosed ℚ`) and the skew-symmetric rotation `Matrix.of ![![0, -1], ![1, 0]]` over `ℝ` (`¬ IsAdjointPair`).

**Main definitions**

- `LinearMap.IsPosSemidef.bilinNorm`: the `K`-valued seminorm `u ↦ √(B u u)` induced by a positive semidefinite symmetric bilinear form over a real closed field `K`.
- `LinearMap.IsPosDef.eigenvalues`, `LinearMap.IsPosDef.eigenbasis`: the nondecreasing eigenvalue tuple and matching `B`-orthonormal eigenbasis of a `B`-self-adjoint endomorphism.
- `LinearMap.rayleighQuotient`: the Rayleigh quotient `B (T u) u / B u u`.
- `LinearMap.weightedRCFBilinFinTwo`, `LinearMap.weightedRCFSymmEndFinTwo`, `LinearMap.ratReflectionMatrix`, `LinearMap.realRotationMatrix`: concrete weighted real-closed witness and sharpness counterexample operators.

**Main results**

- `LinearMap.IsPosSemidef.sq_apply_le_mul_self`, `LinearMap.IsPosSemidef.bilin_self_eq_zero_iff_mem_ker`, `LinearMap.IsPosSemidef.bilinNorm_smul`, `LinearMap.IsPosSemidef.abs_apply_le_mul_bilinNorm`, `LinearMap.IsPosSemidef.bilinNorm_add_le`, `LinearMap.IsPosDef.bilinNorm_eq_zero_iff`, `LinearMap.IsPosDef.bilinNorm_pos_of_ne_zero`: algebraic Cauchy–Schwarz inequality and `K`-valued `nonnegSqrt` seminorm API.
- `LinearMap.IsPosDef.im_eq_zero_of_isRoot_charpoly`, `LinearMap.IsPosDef.splits_charpoly`, `LinearMap.IsPosDef.exists_unit_eigenvector`: reality of roots in `QuadraticAlgebra K (-1) 0`, linear splitting of `T.charpoly`, and existence of `B`-unit eigenvectors.
- `LinearMap.IsPosDef.monotone_eigenvalues`, `LinearMap.IsPosDef.eigenbasis_apply_bilin`, `LinearMap.IsPosDef.apply_eigenbasis`, `LinearMap.IsPosDef.eq_sum_bilin_smul_eigenbasis`, `LinearMap.IsPosDef.bilin_eq_sum_mul`, `LinearMap.IsPosDef.bilin_apply_operator_eq_sum`, `LinearMap.IsPosDef.charpoly_eq_prod_eigenvalues`, `LinearMap.IsPosDef.trace_eq_sum_eigenvalues`, `LinearMap.IsPosDef.hasEigenvalue_iff_exists_eigenvalues`, `LinearMap.IsPosDef.finrank_eigenspace_eq_count`, `LinearMap.IsPosDef.finrank_eigenspace_eq_rootMultiplicity`: sorted orthonormal spectral theorem and multiplicity dictionary.
- `LinearMap.rayleighQuotient_smul`, `LinearMap.IsPosDef.rayleighQuotient_eigenbasis`, `LinearMap.IsPosDef.eigenvalues_le_rayleighQuotient_of_orthogonal_lt`, `LinearMap.IsPosDef.rayleighQuotient_le_eigenvalues_of_orthogonal_gt`, `LinearMap.IsPosDef.isLeast_rayleighQuotient_orthogonal_lt`, `LinearMap.IsPosDef.isGreatest_rayleighQuotient_orthogonal_gt`: Rayleigh quotient and orthogonal-complement variational bounds.
- `LinearMap.eigenvalues_weightedRCFSymmEndFinTwo`, `LinearMap.not_isRealClosed_rat`, `LinearMap.not_hasEigenvalue_ratReflectionMatrix`, `LinearMap.not_hasEigenvalue_realRotationMatrix`: weighted real-closed witness and sharpness counterexamples.

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Real Slices, Compact Real Slices, Compatible Triples, and Orthogonal Lie Real Forms

`PaperLib.LinearAlgebra.BilinearForm.RealSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/RealSlice.lean) · 68 public theorems · 14 definitions · 971 lines

This module develops real slices and compact real slices of complex bilinear spaces `(E, gℂ)`, compatible pairs and triples of real forms and real slices, the positive-definite Hermitian inner product `CompactSliceSpace` induced by a compact real slice, and the induced real forms and compatible triples inside `skewAdjointLieSubalgebra gℂ`.

**Main declarations**

- `Submodule.AreCompatibleRealForms`, `LinearMap.BilinForm.IsRealSlice`, `LinearMap.BilinForm.realSliceForm`, `LinearMap.BilinForm.IsCompactRealSlice`, `LinearMap.BilinForm.hermitianSesqForm`, `LinearMap.BilinForm.CompactSliceSpace`, `LinearMap.BilinForm.IsCompatibleRealSliceTriple`: real and compact real slices, restricted real bilinear forms, conjugation characterizations, nondegeneracy descent, Hermitian inner-product spaces, and compatible triples.
- `LinearMap.BilinForm.skewAdjointConj`, `LinearMap.BilinForm.skewAdjointRealLieSubalgebra`, `LinearMap.BilinForm.skewAdjointRealLieEquiv`, `LinearMap.BilinForm.skewAdjointTraceForm`, `LinearMap.BilinForm.IsCompatibleRealSliceTriple.skewAdjoint`: induced real-form conjugations, real orthogonal Lie algebra equivalences, trace bilinear form, and compatible triples of orthogonal Lie subalgebras.

**Sources**: [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; Bourbaki 2005, *Lie groups and Lie algebras. Chapters 7--9*


### Skew-Symmetric Bilinear Maps, Artin's Reflexivity Theorem, and Symmetric Squares

`PaperLib.LinearAlgebra.BilinearForm.Reflexive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/Reflexive.lean) · 105 public theorems · 12 definitions · 827 lines

This module develops skew-symmetric bilinear maps and forms, Artin's classification of reflexive bilinear forms over integral domains, zero-divisor counterexamples and normal-form dichotomies, and the universal isomorphism between symmetric-square linear maps and symmetric bilinear maps.

**Main declarations**

- `LinearMap.BilinMap.IsSkewSymm`, `LinearMap.BilinForm.IsSkewSymm`, `LinearMap.BilinMap.skewSymmSubmodule`: skew-symmetry predicates and `R`-submodule.
- `LinearMap.IsAlt.isSkewSymm`, `LinearMap.BilinMap.altSubmodule_le_skewSymmSubmodule`, `LinearMap.BilinMap.isAlt_iff_isSkewSymm_of_two_nsmul_eq_zero`, `LinearMap.BilinMap.altSubmodule_eq_skewSymmSubmodule`, `LinearMap.BilinForm.isAlt_iff_isSkewSymm_of_isLeftRegular`: alternating/skew-symmetric bridges.
- `LinearMap.BilinMap.isCompl_symmSubmodule_altSubmodule`, `LinearMap.BilinMap.symmProdAltEquiv`, `LinearMap.BilinMap.symmProdAltEquivOfIsUnit`: symmetrization/alternation direct-sum decomposition when `2` is invertible.
- `LinearMap.BilinForm.IsRefl.mul_apply_eq_mul_apply`, `LinearMap.BilinForm.IsRefl.isSymm_or_isAlt`, `LinearMap.BilinForm.isRefl_iff_isSymm_or_isAlt`: three-vector identity and Artin's theorem.
- `LinearMap.BilinForm.reflNonSymmNonAltIntProd`, `LinearMap.BilinForm.exists_isRefl_and_not_isSymm_and_not_isAlt_int_prod`, `LinearMap.BilinForm.IsRefl.exists_basis_toMatrix_eq_J_or_toMatrix_eq_one`: `ℤ × ℤ` counterexample and normal-form dichotomy.
- `MultilinearMap.symmBilinSubmoduleEquiv`, `SymmetricPower.symmBilinSubmoduleEquiv`, `SymmetricPower.symmBilinSubmoduleEquivULift`, `SymmetricPower.symmBilinFormDualEquiv`: universal symmetric-square `R`-linear equivalences.

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Isometries Rel Boundary, Boyer's Characteristic Permutation, and Saeki's Exact Sequence

`PaperLib.LinearAlgebra.BilinearForm.SaekiSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/SaekiSequence.lean) · 54 public theorems · 17 definitions · 999 lines

For a symmetric bilinear form `α : LinearMap.BilinForm R P` on a finite free `R`-module `P`, we characterize the kernel and image of `LinearMap.BilinForm.FormVariation.toIsometryGroupHom`: `saekiSkewHom` identifies skew-symmetric forms on `Module.Dual R P ⧸ LinearMap.range α` with `(toIsometryGroupHom (α := α)).ker`, `autBoundarySubgroup α` equals `{φ | ∃ V₀, id - φ = V₀ ∘ₗ α}`, and over `ℤ` Boyer's permutation `boyerCharPerm` of `modTwoCharSet α` cuts out `autBoundaryFixSubgroup α = (toIsometryGroupHom (α := α)).range` (equal to `autBoundarySubgroup α` for even forms, strictly smaller on `oddBilinIntProd3`, and isomorphic to `FormVariation α` when `Module.rank ℚ (ℚ ⊗[ℤ] (Module.Dual ℤ P ⧸ LinearMap.range α)) ≤ 1` or `rank ℤ (ker α) ≤ 1`).

**Main declarations**

- `LinearMap.BilinForm.saekiLinearMap`, `LinearMap.BilinForm.saekiSkewHom`, `LinearMap.BilinForm.kerToIsometryGroupHomEquiv`, `LinearMap.BilinForm.kerToIsometryGroupHomAltEquiv`: Saeki's homomorphism and kernel isomorphisms.
- `LinearMap.BilinForm.IsRelBoundaryIsometry`, `LinearMap.BilinForm.autBoundarySubgroup`, `LinearMap.BilinForm.mem_autBoundarySubgroup_iff_exists_comp`: isometries rel boundary.
- `LinearMap.BilinForm.IsModTwoCharVec`, `LinearMap.BilinForm.modTwoCharSet`, `LinearMap.BilinForm.boyerCharPermHom`, `LinearMap.BilinForm.autBoundaryFixSubgroup`, `LinearMap.BilinForm.autBoundaryFixSubgroup_eq_autBoundarySubgroup_of_even`, `LinearMap.BilinForm.autBoundaryFixSubgroup_lt_autBoundarySubgroup_oddBilinIntProd3`.
- `LinearMap.BilinForm.FormVariation.range_toIsometryGroupHom_eq_autBoundaryFixSubgroup`, `LinearMap.BilinForm.rank_baseChange_rat_coker_eq_rank_ker`, `LinearMap.BilinForm.FormVariation.mulEquivAutBoundaryFixOfRankCokerLeOne`, `LinearMap.BilinForm.FormVariation.mulEquivAutBoundaryFixOfRankKerLeOne`.

**Sources**: [Wall 1999](https://doi.org/10.1090/surv/069), *Surgery on Compact Manifolds*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Boyer 1986](https://doi.org/10.1090/s0002-9947-1986-0857447-6), *Simply-Connected 4-Manifolds with a given Boundary*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Hermitian Spectral Alignment of Real Slices and Mixed Tensor Action

`PaperLib.LinearAlgebra.BilinearForm.SpectralAlignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/SpectralAlignment.lean) · 45 public theorems · 17 definitions · 1,476 lines

Given a complex symmetric bilinear space `(E, gℂ)` (`[FiniteDimensional ℂ E]`) together with a real slice `V` (intrinsic conjugation `σ`) and a compact real slice `W` (intrinsic conjugation `τ`, positive-definite Hermitian space `CompactSliceSpace hgℂ hW`), the composition `N = σ ∘ τ` is a `ℂ`-linear self-adjoint operator with nonzero real eigenvalues on `CompactSliceSpace hgℂ hW`. Its spectral power `P^t = |N|^t` (`alignmentPower`) and sign involution `J = sign(N)` (`alignmentSign`) satisfy:

1. `alignmentCartanInvolution`: `J` restricts to a linear Cartan involution of `(V, gℂ.realSliceForm V)`.
2. `alignmentPower (-1 / 2)` is a `ℂ`-linear `gℂ`-isometry carrying `V` to a real slice compatible with `W` (and `alignmentPower (1 / 2)` carries `W` to a compact real slice compatible with `V`).
3. Any `(k, m)` mixed tensor in `(⨂^k E) ⊗ (⨂^m E^*)` fixed by both `mixedTensorConj σ` and `mixedTensorConj τ` is invariant under `mixedTensorAut (alignmentPower t)` for all `t : ℝ` (yielding invariance of vectors, endomorphisms, bilinear forms, `(1, 2)`-, and `(1, 3)`-maps).
4. **Abelian triple alignment**: any pair of compatible real slices `(V₁, V₂)` can be mapped by a simultaneous `ℂ`-linear `gℂ`-isometry into a compatible real-slice triple `(φ(V₁), φ(V₂), W)`.
5. Concrete nondegenerate witnesses on `ℝ × ℝ` (`minkowskiTwoForm` / `shearedInvolution`) and `Fin 3 → ℂ` (`lorentzThreeRealSlice`, `euclideanThreeRealSlice`).

**Main declarations**

- `PiTensorProduct.conjMap`, `Module.Dual.conjMap`, `TensorProduct.mixedAut`, `TensorProduct.mixedConj`
- `LinearMap.BilinForm.alignmentPower`, `LinearMap.BilinForm.alignmentSign`, `LinearMap.BilinForm.alignmentCartanInvolution`, `LinearMap.BilinForm.isCartanInvolution_alignmentCartanInvolution`, `LinearMap.BilinForm.alignmentPower_neg_half_isRealSlice_and_compatible`, `LinearMap.BilinForm.alignmentPower_half_isCompactRealSlice_and_compatible`, `LinearMap.BilinForm.alignmentPower_mixedTensorAut`, `LinearMap.BilinForm.alignmentSign_mixedTensorAut`, `LinearMap.BilinForm.alignmentPower_apply_eq_self`, `LinearMap.BilinForm.alignmentPower_conj_endomorphism`, `LinearMap.BilinForm.exists_isCompatibleRealSliceTriple_map`
- `LinearMap.BilinForm.minkowskiTwoForm`, `LinearMap.BilinForm.shearedInvolution`, `LinearMap.BilinForm.not_isCartanInvolution_shearedInvolution`, `LinearMap.BilinForm.lorentzThreeComplexForm`, `LinearMap.BilinForm.lorentzThreeRealSlice`, `LinearMap.BilinForm.euclideanThreeRealSlice`

**Sources**: [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Bilinear and Symplectic Subquotient Reduction

`PaperLib.LinearAlgebra.BilinearForm.SubquotientReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/SubquotientReduction.lean) · 84 public theorems · 14 definitions · 1,178 lines

Given a bilinear form `B : LinearMap.BilinForm R M` over a commutative ring `R`, a submodule `W ≤ M`, and a submodule `K ≤ M` that annihilates `W` on both sides under `B`, restricting `B` to `W` and descending to the quotient `W ⧸ K.comap W.subtype` yields a canonical subquotient bilinear form `B.subquotientForm W K hKl hKr`. When `B` is reflexive, one-sided annihilation suffices and nondegeneracy of the descended form on `W ⧸ K.comap W.subtype` holds if and only if the radical `W ⊓ B.orthogonal W` is contained in `K`.

**Main declarations**

- `LinearMap.BilinForm.quotientForm`, `LinearMap.BilinForm.quotientFormOfRefl`: quotient descent of a bilinear form `B : LinearMap.BilinForm R W` modulo a two-sided (or reflexive) radical submodule `K ≤ W`, preserving and reflecting `IsAlt`, `IsSymm`, and `IsRefl`.
- `LinearMap.BilinForm.orthogonal_quotientForm_map_mkQ`, `LinearMap.BilinForm.isIsotropic_quotientForm_map_mkQ_iff`, `LinearMap.BilinForm.isCoisotropic_quotientForm_map_mkQ_iff`, `LinearMap.BilinForm.isLagrangian_quotientForm_map_mkQ_iff`, `LinearMap.BilinForm.separatingLeft_quotientForm_iff`: ring-level orthogonal, isotropic, coisotropic, Lagrangian, and radical-nondegeneracy characterizations on `W ⧸ K`.
- `LinearMap.BilinForm.isConformalMap_quotientEquivOfIsCompl_symm`, `LinearMap.BilinForm.quotientSplittingIsometryEquiv`: isometric identification of `B.quotientForm K hKl hKr` with `B.restrict V₀` for any complement `IsCompl K V₀`.
- `LinearMap.BilinForm.subquotientForm`, `LinearMap.BilinForm.subquotientFormOfRefl`, `LinearMap.BilinForm.coisotropicSubquotientForm`: ambient subquotient reduction on `W ⧸ K.comap W.subtype` and the coisotropic specialization on `B.orthogonal K ⧸ K.comap (B.orthogonal K).subtype`.
- `LinearMap.BilinForm.isLagrangian_subquotientForm_of_two_mul_finrank`, `LinearMap.BilinForm.nondegenerate_coisotropicSubquotientForm`, `LinearMap.BilinForm.isLagrangian_coisotropicSubquotientForm_of_two_mul_finrank`: finite-dimensional half-dimension Lagrangian reduction criteria for general subquotients and coisotropic quotients.
- `LagrangianGrassmannian.quotientFormEquiv`, `LagrangianGrassmannian.quotientSplittingEquiv`, `LagrangianGrassmannian.coisotropicSubquotientEquiv`, `LagrangianGrassmannian.ofQuotientFinrank`, `LagrangianGrassmannian.ofSubquotientFinrank`, `LagrangianGrassmannian.ofCoisotropicFinrank`: bundled Lagrangian Grassmannian equivalences and finite-dimensional constructors.
- `LinearMap.BilinForm.cyclicSkewFinThree`, `LinearMap.BilinForm.cyclicSkewRadical`: concrete rank-`2` alternating witness on `Fin 3 → ℚ` demonstrating radical nondegeneracy, Lagrangian quotient reduction, complementary splitting, and necessity of the inclusion `K ≤ U`.

**Sources**: [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Marsden & Weinstein 1974](https://doi.org/10.1016/0034-4877(74)90021-4), *Reduction of symplectic manifolds with symmetry*


### Grassmannian Degeneracy Loci of Real Bilinear Forms

`PaperLib.LinearAlgebra.BilinearForm.SubspaceDegeneracy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/SubspaceDegeneracy.lean) · 38 public theorems · 5 definitions · 501 lines

Develops the Grassmannian degeneracy stratification for real bilinear forms on arbitrary real vector spaces, inner product subspaces, and finite-dimensional Euclidean spaces. All results are proved unconditionally under standard Lean axioms.

**Main declarations**

- **Degeneracy loci & stratification**: `PaperLib.LinearMap.BilinForm.subspaceDegeneracyExact`, `PaperLib.LinearMap.BilinForm.subspaceDegeneracyGe`, `PaperLib.LinearMap.BilinForm.nullityOn_le_finrank`, `PaperLib.LinearMap.BilinForm.nullityOn_submodule_le`, `PaperLib.LinearMap.BilinForm.disjoint_subspaceDegeneracyExact`, `PaperLib.LinearMap.BilinForm.subspaceDegeneracyGe_eq_exact_union_succ`, `PaperLib.LinearMap.BilinForm.iUnion_subspaceDegeneracyExact`, and `PaperLib.LinearMap.BilinForm.subspaceDegeneracyGe_eq_biUnion_exact`.
- **Restricted operator & spectrum**: `PaperLib.LinearMap.BilinForm.restrictSelfAdjointOp`, `PaperLib.LinearMap.BilinForm.inner_restrictSelfAdjointOp_left`, `PaperLib.LinearMap.BilinForm.isSymmetric_restrictSelfAdjointOp`, `PaperLib.LinearMap.BilinForm.nullityOn_eq_finrank_ker_restrictSelfAdjointOp`, `PaperLib.LinearMap.BilinForm.card_filter_eigenvalues_zero_eq_nullityOn`, and `PaperLib.LinearMap.BilinForm.span_eigenvectorBasis_zero_eq_ker`.
- **Gram matrix criteria**: `PaperLib.LinearMap.BilinForm.gramMatrix`, `PaperLib.LinearMap.BilinForm.gramMatrix_eq_toMatrix`, `PaperLib.LinearMap.BilinForm.nullityOn_add_rank_gramMatrix`, `PaperLib.LinearMap.BilinForm.nullityOn_eq_sub_rank_gramMatrix`, `PaperLib.LinearMap.BilinForm.nullityOn_eq_zero_iff_gramMatrix_det_ne_zero`, and `PaperLib.LinearMap.BilinForm.one_le_nullityOn_iff_gramMatrix_det_eq_zero`.
- **Euclidean matrix bilinear forms**: `PaperLib.LinearMap.BilinForm.toEuclideanBilin`, `PaperLib.LinearMap.BilinForm.toEuclideanBilin_apply`, `PaperLib.LinearMap.BilinForm.toEuclideanBilin_one_apply`, `PaperLib.LinearMap.BilinForm.toEuclideanBilin_diagonal_apply`, `PaperLib.LinearMap.BilinForm.isSymm_toEuclideanBilin_iff`, and `PaperLib.LinearMap.BilinForm.nondegenerate_toEuclideanBilin_iff_det_ne_zero`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Harris & Tu 1984](https://doi.org/10.1016/0040-9383(84)90026-0), *On symmetric and skew-symmetric determinantal varieties*


### Symplectic Modules, Hyperbolic Splitting, and Symplectic Matrix Stabilization

`PaperLib.LinearAlgebra.BilinearForm.SymplecticModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/SymplecticModule.lean) · 101 public theorems · 48 definitions · 1,468 lines

Over a commutative ring `R`, a *symplectic module* is a finitely generated projective `R`-module `P` equipped with an alternating bilinear form `form : LinearMap.BilinForm R P` that is a perfect pairing (`form.IsPerfPair`, equivalently `Function.Bijective form` by alternation). This module develops the algebraic and matrix-theoretic foundations of symplectic modules over arbitrary commutative rings under standard Lean axioms: bundled symplectic modules and their dual equivalences, symplectic isometries, scalar extension, evenness of localized stalk ranks `Module.rankAtStalk`, isomorphism and constant-rank bundle classes with unconditional rank-`0` rigidity, orthogonal direct sums, the hyperbolic plane and standard hyperbolic spaces, universal hyperbolic pair splitting, the hyperbolic homomorphism `SL_l(R) →* Sp_{2l}(R)` with its `J`-conjugation and `Abelianization` identities, injective block stabilization, and integral `[Nontrivial]` separation witnesses.

**Main declarations**

- `PaperLib.LinearMap.BilinForm.isAlt_prod_iff`, `PaperLib.LinearMap.BilinForm.IsAlt.isPerfPair_of_bijective`, `PaperLib.LinearMap.BilinForm.IsAlt.isPerfPair_iff_bijective`, `PaperLib.LinearMap.BilinForm.IsAlt.baseChange`, `PaperLib.LinearMap.BilinForm.IsAlt.isPerfPair_baseChange`: alternating perfect-pairing lemmas.
- `PaperLib.SymplecticModule`, `PaperLib.SymplecticModule.adjEquiv`, `PaperLib.SymplecticModule.isSkewSymm_form`, `PaperLib.SymplecticModule.isRefl_form`, `PaperLib.SymplecticModule.nondegenerate_form`: bundled symplectic projective modules and their fundamental bilinear properties.
- `PaperLib.SymplecticModule.IsometryEquiv`, `PaperLib.SymplecticModule.baseChange`, `PaperLib.SymplecticModule.even_rankAtStalk`, `PaperLib.SymplecticModule.HasConstantRank`, `PaperLib.SymplecticIsoClass`, `PaperLib.SymplecticBundleClass`, `PaperLib.SymplecticModule.HasConstantRank.subsingleton`, `PaperLib.instSubsingletonSymplecticBundleClassZero`: symplectic isometries, base change, stalk-rank evenness, isomorphism classes, and unconditional rank-`0` uniqueness.
- `PaperLib.SymplecticModule.zero`, `PaperLib.SymplecticModule.orthSum`, `PaperLib.SymplecticModule.hyperbolicPlane`, `PaperLib.SymplecticModule.hyperbolicSpace`, `PaperLib.SymplecticModule.hyperbolicSpaceZeroEquiv`, `PaperLib.SymplecticModule.hyperbolicSpaceOneEquiv`, `PaperLib.SymplecticModule.hyperbolicSpaceAddEquiv`, `PaperLib.SymplecticBundleClass.stabilize`, `PaperLib.SymplecticBundleClass.stabilize_zero_injective`: orthogonal sums, standard hyperbolic models, and stabilization.
- `PaperLib.SymplecticModule.IsHyperbolicPair`, `PaperLib.SymplecticModule.IsHyperbolicPair.splitModule`, `PaperLib.SymplecticModule.IsHyperbolicPair.splitEquiv`, `PaperLib.SymplecticModule.exists_orthSum_hyperbolicPlane_iff`, `PaperLib.SymplecticModule.HasConstantRank.exists_orthSum_hyperbolicPlane_iff`, `PaperLib.SymplecticBundleClass.mem_range_stabilize_iff`: universal hyperbolic plane splitting.
- `PaperLib.Matrix.SymplecticGroup.hyperbolicHom`, `PaperLib.SymplecticGroup.toSL`, `PaperLib.Matrix.SpecialLinearGroup.blockDiagHom`, `PaperLib.Matrix.SpecialLinearGroup.blockStabilize`, `PaperLib.Matrix.SpecialLinearGroup.inrBlockHom`, `PaperLib.Matrix.SpecialLinearGroup.symJ`, `PaperLib.Matrix.SpecialLinearGroup.symJ_mul_blockStabilize_mul_inv`, `PaperLib.Matrix.SpecialLinearGroup.abelianization_of_blockDiagHom_eq_blockStabilize_mul`, `PaperLib.Matrix.SymplecticGroup.abelianization_of_toSL_hyperbolicHom`, `PaperLib.SymplecticGroup.blockStabilize`, `PaperLib.SymplecticGroup.blockStabilize_injective`: hyperbolic matrix homomorphism, `J`-conjugation, abelianization identities, and block stabilization.
- `PaperLib.nontrivial_symplecticIsoClass_int`, `PaperLib.LinearMap.BilinForm.doubleHyperbolicPlaneInt`, `PaperLib.LinearMap.BilinForm.exists_isAlt_nondegenerate_not_isPerfPair_int_prod`: nontrivial integral separation witnesses.

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Vaseršteĭn 1970](https://doi.org/10.1070/sm1970v010n03abeh001673), *Stabilization of unitary and orthogonal groups over a ring with involution*


### Symplectic-Radical Bases and Alternating Matrix Congruence Normal Forms

`PaperLib.LinearAlgebra.BilinearForm.SymplecticRadicalBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/SymplecticRadicalBasis.lean) · 45 public theorems · 9 definitions · 708 lines

For a possibly degenerate alternating bilinear form `B : LinearMap.BilinForm R M` over a commutative ring `R`, a **symplectic-radical basis** consists of `k` hyperbolic pairs `(e i, f i)` (`B (e i) (f j) = δ_{i j}`, `B (e i) (e j) = B (f i) (f j) = 0`) together with `d` vectors `h l ∈ LinearMap.ker B` whose combined family forms a basis of `M`. Over any field `K`, we prove that every finite-dimensional alternating bilinear space admits a symplectic-radical basis by splitting `LinearMap.ker B` and pulling back a symplectic basis from the nondegenerate quotient `V ⧸ LinearMap.ker B`, and deduce Lang's matrix congruence normal form `Sᵀ * M * S = J_{k, d}` for alternating matrices in arbitrary characteristic (along with characteristic-`2` and `ZMod 2` specializations and a rank-`2` degenerate example on `Fin 3 → ZMod 2`).

**Main declarations**

- `LinearMap.BilinForm.symplecticRadicalFamily`, `LinearMap.BilinForm.IsSymplecticRadicalBasis`, `LinearMap.BilinForm.IsSymplecticRadicalBasis.basis`, `LinearMap.BilinForm.IsSymplecticRadicalBasis.kerBasis`, `LinearMap.BilinForm.IsSymplecticRadicalBasis.apply_f_e`, `LinearMap.BilinForm.IsSymplecticRadicalBasis.span_range_eq_ker`, `LinearMap.BilinForm.IsSymplecticRadicalBasis.finrank_ker_eq`, `LinearMap.BilinForm.IsSymplecticRadicalBasis.finrank_eq`: symplectic-radical families and bases, coordinate extraction, radical span equality, and dimension formulas.
- `LinearMap.BilinForm.IsAlt.exists_isSymplecticRadicalBasis`: existence of symplectic-radical bases on finite-dimensional alternating bilinear spaces over any field.
- `Matrix.altBlock`, `Matrix.altNormalForm`, `Matrix.altNormalForm_submatrix_two_by_two_charTwo`, `Matrix.exists_isUnit_det_transpose_mul_self_eq_altNormalForm`, `Matrix.exists_isUnit_det_transpose_mul_self_eq_altNormalForm_of_charTwo`, `Matrix.exists_det_eq_one_transpose_mul_self_eq_altNormalForm_zmod2`: alternating block-diagonal normal-form matrices and matrix congruence normal form theorems.
- `Matrix.degAltMatrixFin3ZMod2`, `Matrix.degAltCongrFin3ZMod2`, `Matrix.degAltCongrFin3ZMod2_transpose_mul_eq_altNormalForm`, `LinearMap.BilinForm.isSymplecticRadicalBasis_degAltMatrixFin3ZMod2`: concrete degenerate rank-`2` example on `Fin 3 → ZMod 2` with `k = 1, d = 1`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Symplectic Submodules, Isotropic Complements, and Adjoint Splittings

`PaperLib.LinearAlgebra.BilinearForm.SymplecticSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/SymplecticSplitting.lean) · 52 public theorems · 5 definitions · 895 lines

For a bilinear form `B : LinearMap.BilinForm R M`, a submodule `W ≤ M` is *symplectic* (or *nondegenerate*) when `Disjoint W (B.orthogonal W)`. This module develops:

1. The general predicate `LinearMap.BilinForm.IsSymplecticSubmodule` with invariance under `IsometryEquiv`, equivalence with `(B.restrict W).Nondegenerate` for reflexive forms, finite-dimensional equivalence with `IsCompl W (B.orthogonal W)`, and orthogonal-sum closure.
2. Radical–symplectic splittings for arbitrary submodules `W` of a reflexive bilinear space: the radical `W ⊓ B.orthogonal W` is isotropic and equals `(LinearMap.ker (B.restrict W)).map W.subtype`, while every complement `S ≤ W` of the radical inside `W` is symplectic and splits orthogonally in finite dimension.
3. Characteristic-free isotropic dual-partner construction (`IsAlt.exists_isIsotropic_compl_of_isIsotropic`) and the canonical four-summand orthogonal decomposition (`IsAlt.exists_symplectic_isotropic_decomp`) of a finite-dimensional nondegenerate alternating space relative to any subspace `W`, with `IsCompl`/`DirectSum.IsInternal` bridges.
4. Adjoint splitting of `Module.End R M` into `B.selfAdjointSubmodule` and `B.skewAdjointSubmodule` when `2` is invertible and `B` is a symmetric or skew-symmetric perfect pairing, together with inverse-flat uniqueness `apply_toDual_symm` for `B.toDual`.
5. Explicit `[Nontrivial]` positive and negative witnesses separating symplectic submodules from isotropic ones and certifying nontrivial self-adjoint and skew-adjoint components.

**Main declarations**

- `IsSymplecticSubmodule`, `isSymplecticSubmodule_def`, `isSymplecticSubmodule_iff`, `IsometryEquiv.isSymplecticSubmodule_map_iff`, `isSymplecticSubmodule_iff_nondegenerate_restrict`, `isSymplecticSubmodule_iff_isCompl_orthogonal`, `isSymplecticSubmodule_sup`: symplectic-submodule predicate, normal forms, isometric invariance, nondegeneracy and orthogonal-complement characterizations, and stability under orthogonal sums.
- `isIsotropic_inf_orthogonal`, `ker_restrict_map_eq_inf_orthogonal`, `IsRefl.isSymplecticSubmodule_compl_of_inf_orthogonal`, `IsRefl.nondegenerate_restrict_compl_of_inf_orthogonal`, `IsRefl.isCompl_orthogonal_compl_of_inf_orthogonal`, `IsRefl.nondegenerate_restrict_orthogonal_compl_of_inf_orthogonal`, `exists_compl_inf_orthogonal`: radical isotropy, kernel identification, and symplectic properties of radical complements.
- `isInternal_finTwo_iff_isCompl`, `isInternal_finThree_of_isCompl`, `isInternal_finFour_of_isCompl`, `IsometryEquiv.prodRestrictOfIsCompl`: convenience bridges between `IsCompl`, `DirectSum.IsInternal`, and orthogonal product isometries.
- `IsAlt.exists_isIsotropic_compl_of_isIsotropic`, `IsAlt.exists_symplectic_isotropic_decomp`: characteristic-free dual isotropic complement (with `R' ≃ₗ[K] Module.Dual K R` via `B`) and canonical orthogonal decomposition `V = S ⊕ (R ⊕ R') ⊕ T` adapted to `W = S ⊕ R` with `B.orthogonal W = R ⊕ T`.
- `apply_toDual_symm`, `eq_toDual_symm_iff`, `selfAdjointPart`, `skewAdjointPart`, `mem_selfAdjointSubmodule_iff_leftAdjoint_eq`, `mem_skewAdjointSubmodule_iff_leftAdjoint_eq`, `selfAdjointPart_mem_selfAdjointSubmodule`, `skewAdjointPart_mem_skewAdjointSubmodule`, `selfAdjointPart_add_skewAdjointPart`, `isCompl_selfAdjointSubmodule_skewAdjointSubmodule`, `selfAdjointSkewAdjointEquiv`: inverse-flat uniqueness and canonical splitting of `Module.End R M` into self-adjoint and skew-adjoint endomorphisms.
- `exists_isSymplecticSubmodule_and_not_isSymplecticSubmodule`, `exists_selfAdjointPart_ne_zero_and_skewAdjointPart_ne_zero`: nontrivial positive and negative separation witnesses.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*


### Symplectic Transvections and Artin's Generation of the Symplectic Group

`PaperLib.LinearAlgebra.BilinearForm.Transvection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/Transvection.lean) · 60 public theorems · 9 definitions · 790 lines

Coordinate-free symplectic transvections on modules carrying an alternating bilinear form over an arbitrary commutative ring, and Artin's theorem that symplectic transvections generate the full symplectic isometry group of any finite-dimensional nondegenerate alternating space over any field.

**Main declarations**

- `LinearMap.BilinForm.symplecticTransvectionMap`, `LinearMap.BilinForm.IsAlt.symplecticTransvection`, `LinearMap.BilinForm.IsAlt.transvectionSubgroup`: unbundled and bundled symplectic transvections `τ_{v, c}` (`x ↦ x + (c * B v x) • v`) and their generated subgroup.
- `LinearMap.BilinForm.IsAlt.symplecticTransvectionHom`, `LinearMap.BilinForm.IsAlt.symplecticTransvectionMulHom`: bundled one-parameter subgroup homomorphisms into `B.isometryGroup`.
- `LinearMap.BilinForm.autCongr_symplecticTransvection`, `LinearMap.BilinForm.transvectionSubgroup_comap_normal`, `LinearMap.BilinForm.transvectionSubgroup_le_specialIsometryGroup`: isometry equivariance, normality in `B.isometryGroup`, and determinant-one membership in `B.specialIsometryGroup`.
- `LinearMap.BilinForm.stdAltFinTwo`, `LinearMap.BilinForm.cycleFinTwo`, `LinearMap.BilinForm.exists_mem_specialIsometryGroup_symplecticTransvection_ne_one`, `LinearMap.BilinForm.exists_mem_specialIsometryGroup_not_symplecticTransvection`, `LinearMap.BilinForm.transvectionSubgroup_zero_lt_specialIsometryGroup`: `[Nontrivial R]` witnesses on `Fin 2 → R`.
- `LinearMap.BilinForm.exists_mul_symplecticTransvection_apply_eq`, `LinearMap.BilinForm.exists_list_symplecticTransvection_hyperbolic_pair`, `LinearMap.BilinForm.transvectionSubgroup_eq_isometryGroup`, `LinearMap.BilinForm.isometryGroup_eq_specialIsometryGroup_of_isAlt`: transitivity on nonzero vectors and hyperbolic pairs, and Artin's generation theorem over arbitrary fields.

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Radical Splittings and Witt's Extension Theorem for Bilinear Spaces

`PaperLib.LinearAlgebra.BilinearForm.WittExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BilinearForm/WittExtension.lean) · 60 public theorems · 8 definitions · 993 lines

For a reflexive bilinear form `B : LinearMap.BilinForm R M` over a commutative ring `R`, `B` descends along `LinearMap.ker B` to `LinearMap.BilinForm.IsRefl.quotientKer` on `M ⧸ LinearMap.ker B`, and every complement `W` to `LinearMap.ker B` splits `(M, B)` as `(LinearMap.ker B, 0) ⊥ (M ⧸ LinearMap.ker B, hB.quotientKer)`. We then establish **Witt's extension theorem** from arbitrary subspaces in both the characteristic-free alternating setting and the symmetric setting away from characteristic `2`, paired with an explicit characteristic-`2` counterexample on `Fin 4 → ZMod 2`.

**Main declarations**

- `LinearMap.BilinForm.IsRefl.quotientKer`, `IsRefl.quotientKer_def`, `isRefl_quotientKer`, `nondegenerate_quotientKer`, `isSymm_quotientKer_iff`, `isAlt_quotientKer_iff`, `restrictComplKerIsometryEquiv`, `restrictComplKerIsometryEquiv_def`, `kerProdQuotientKerIsometryEquiv`, `kerProdQuotientKerIsometryEquiv_def`, `equivalent_zero_prod_quotientKer`, `equivalent_iff_quotientKer_equivalent`, `IsometryEquiv.quotientKer`, `IsometryEquiv.quotientKer_def`, `Equivalent.quotientKer`.
- `LinearMap.BilinForm.IsAlt.exists_isometryEquiv_extend`, `exists_isometryEquiv_extend_self`, `exists_isometryGroup_extend`, `exists_isometryEquiv_extend_restrict`, `exists_isometryGroup_extend_restrict`.
- `LinearMap.BilinForm.IsSymm.exists_isometryEquiv_extend_self`, `exists_isometryGroup_extend`, `exists_isometryEquiv_extend`, `exists_isometryEquiv_extend_restrict`, `exists_isometryGroup_extend_restrict`, `exists_isometryEquiv_extend_self_of_ringChar_ne_two`, `exists_isometryGroup_extend_of_ringChar_ne_two`, `exists_isometryEquiv_extend_of_ringChar_ne_two`.
- `LinearMap.BilinForm.charTwoDotForm`, `charTwoDotForm_def`, `charTwoIsotropicVec₁`, `charTwoIsotropicVec₁_def`, `charTwoIsotropicVec₂`, `charTwoIsotropicVec₂_def`, `charTwoDotForm_restrict_span_vec₁`, `charTwoDotForm_restrict_span_vec₂`, `isometryEquiv_charTwoDotForm_vec₂`, `isometryGroup_charTwoDotForm_vec₂`, `charTwoIsotropicLineMap`, `charTwoIsotropicLineMap_def`, `not_exists_isometryEquiv_charTwoDotForm_vec₁_eq_vec₂`, `not_exists_isometryGroup_charTwoDotForm_vec₁_eq_vec₂`, `not_exists_isometryEquiv_extend_charTwoIsotropicLineMap`, `not_exists_isometryGroup_extend_charTwoIsotropicLineMap`, `exists_deg_symm_nontrivial_quotientKer_int`.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; Bourbaki 2007, *Algèbre. Chapitre IX*


