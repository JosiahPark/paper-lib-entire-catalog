# Variety

Area `PaperLib.AlgebraicGeometry.Variety` of DeepMind's PaperLib: 34 modules, 843 public theorems, 106 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineBezout` | 28 | Affine Variety Dimension, Degree, Dvir Hyperplane Slicing, and Affine Bézout's Theorem |
| `AffineDimension` | 23 | Krull Dimension of Classical Affine Varieties and Finite-Fiber Polynomial Images |
| `AffineDimensionFiber` | 1 | Algebraic Fiber-Dimension Lower Bound via Noether Normalization |
| `AffineOverField` | 70 | Classical Affine Varieties Over Arbitrary Fields, Dimension, and Hilbert Degree |
| `AffineProper` | 56 | Proper–Quasi-Affine Collapse, Finite-Scheme Rigidity, and Punctured Affine Models |
| `AffineZariski` | 43 | Classical Affine Zariski Topology, Density, and Irreducible Components |
| `AnalyticBranches` | 6 | Unramified Analytic and Algebraic Branches of Dominant Affine Projections |
| `Basic` | 76 | Algebraic Varieties over a Field: Hierarchy, Subvarieties, Krull Dimension, and Rational Points |
| `BorelOrbit` | 32 | Affine Orbit Closures, Parametrized Curves, and Borel Non-Degeneration Criteria |
| `ComplexAnalyticClosure` | 19 | Complex Analytic Refinement of the Affine Zariski Topology and Constructible Closures |
| `ComplexEuclideanDensity` | 12 | Euclidean and Zariski Closure of Constructible Sets over `ℂ` |
| `ComplexRationalFiber` | 4 | Euclidean Non-Isolation of Complex Rational Fibers under Jacobian Rank Deficiency |
| `ComplexZeroSet` | 8 | Zero Sets and Complements of Complex Multivariate Polynomials |
| `Constructible` | 37 | Affine Zariski Constructible Sets, Classical Chevalley's Theorem, and Nested Intersections |
| `DominantJacobian` | 13 | Dominant Polynomial Maps and the Characteristic-Zero Jacobian Criterion |
| `FiberConstancy` | 38 | Fiber Constancy and Purely Inseparable Rational Descent |
| `FiberDimension` | 13 | Zariski Continuity of Rational Maps, Constructible Density, and Fiber Dimension |
| `GenericFiber` | 3 | Algebraic Elimination and Generic Fiber Cardinality for Dominant Projections |
| `GenericSequence` | 23 | Generic Sequences, Countable-Subfield Descent, and Unbounded Height Sequences |
| `GeometricallyIntegral` | 49 | Geometrically Integral Varieties, Weil Regularity, Scalar Extensions, and Fiber Products |
| `HilbertPolynomial` | 19 | Graded Hilbert Functions, Hilbert Polynomials, and Affine Ideal Degree |
| `Homogenization` | 13 | Affine Ideal Homogenization API, Primality, and Krull Dimension Shift |
| `KernelBundle` | 26 | Constant-Rank Kernel Bundles and Poset Upper Semicontinuity |
| `ModuleZariski` | 22 | Vector-Space Zariski Topology and Chevalley Dominance on Principal Opens |
| `PolynomialImageDim` | 19 | Topological Krull Dimension of Polynomial Images and Jacobian Lower Bounds |
| `PolynomialImplicitization` | 7 | Polynomial Implicitization and Dimension-Drop Vanishing Ideals |
| `ProjectionDegree` | 8 | Dominant Coordinate Projections and Generic Fiber Degree for Affine Varieties |
| `ProjectiveRigidity` | 41 | Projective and Quasi-Projective Varieties, Projective Spaces, and Product Rigidity |
| `ProjectiveZariski` | 54 | Classical Projective Zariski Topology, Nullstellensatz, and Binomial Irreducibility |
| `RationalFiberDim` | 4 | Numerator Jacobian and One-Dimensional Fiber Components of Complex Rational Maps |
| `RationalImageDegree` | 11 | Dimension and Degree Bounds for Rational Map Images |
| `RationalImageDim` | 41 | Rational-Map Dimension Theorem, Jacobian Matroids, and Generic Identifiability |
| `SpecialLinearZariski` | 16 | Zariski Topology, Irreducibility, and Dimension of the Special Linear Locus |
| `SpreadingOutCount` | 8 | Uniform Spreading-Out Point Bounds over Prime Fields via Noether Normalization |

### Affine Variety Dimension, Degree, Dvir Hyperplane Slicing, and Affine Bézout's Theorem

`PaperLib.AlgebraicGeometry.Variety.AffineBezout` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/AffineBezout.lean) · 28 public theorems · 3 definitions · 804 lines

Flags: 1 formalization caveat

Prime-ideal hypersurface slicing over an arbitrary field `K`, together with classical affine variety dimension `varietyDim`, degree `varietyDegree`, Dvir's hyperplane slicing theorem, and Affine Bézout's theorem over an algebraically closed field `K`.

**Main declarations**

- `AlgebraicGeometry.idealDim_bot`, `AlgebraicGeometry.idealDegree_bot`, `AlgebraicGeometry.idealDim_vanishingIdeal_singleton`, `AlgebraicGeometry.idealDegree_vanishingIdeal_singleton`, `AlgebraicGeometry.coeff_le_coeff_of_eventually_eval_le`, `AlgebraicGeometry.hypersurface_slice_dim_and_degree`, `AlgebraicGeometry.hyperplane_slice_dim_and_degree`.
- `AlgebraicGeometry.IsAffineVariety`, `AlgebraicGeometry.varietyDim`, `AlgebraicGeometry.varietyDegree`, `AlgebraicGeometry.dvir_hyperplane_slice`, `AlgebraicGeometry.affineBezout`, `AlgebraicGeometry.varietyDegree_cross_finTwo`.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Heintz 1983](https://doi.org/10.1016/0304-3975(83)90002-6), *Definability and fast quantifier elimination in algebraically closed fields*; [Schmid 1995](https://doi.org/10.1007/bf02567819), *On the affine Bezout inequality*


### Krull Dimension of Classical Affine Varieties and Finite-Fiber Polynomial Images

`PaperLib.AlgebraicGeometry.Variety.AffineDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/AffineDimension.lean) · 23 public theorems · 1 definitions · 1,304 lines

Over an algebraically closed field `K` and finite coordinate index types `σ` and `τ`, this module establishes exact topological Krull dimension theorems for subsets of `σ → K` endowed with `AlgebraicGeometry.affineZariskiTopology K σ`:

1. **Coordinate-ring correspondence and locally closed / constructible invariance**: via the closed-point embedding `MvPolynomial.pointToPoint : (σ → K) → PrimeSpectrum (MvPolynomial σ K)` and Jacobson closed-point detection, `V(I)` has Zariski Krull dimension `ringKrullDim (MvPolynomial σ K ⧸ I)`, every Zariski-closed set `Z` has dimension `ringKrullDim (MvPolynomial σ K ⧸ MvPolynomial.vanishingIdeal K Z)`, every locally closed and constructible subset `S` has the same dimension as `MvPolynomial.zariskiClosure K S`, every nonempty open subset (in particular `D(h)` for `h ≠ 0`) has dimension `Nat.card σ`, and finite unions of closed sets satisfy the exact supremum formula.
2. **Jacobian-smooth complete-intersection loci**: if `g : τ → MvPolynomial σ K` is Jacobian-smooth (`MvPolynomial.IsJacobianSmoothAt g x`) at every point `x` of a nonempty locus `V(g) ∩ U` with `U` Zariski-open (`D(h)`, general `U`, or `Set.univ`), then the locus has exact Krull dimension `Fintype.card σ - Fintype.card τ`.
3. **Finite-fiber polynomial maps and products**: if `Z ⊆ σ → K` is Zariski-constructible and every fiber of a polynomial map on `Z` is finite, then its image and Zariski closure have the same Krull dimension as `Z`. Moreover, products `{z : (σ ⊕ τ) → K | z ∘ Sum.inl ∈ S ∧ z ∘ Sum.inr ∈ T}` satisfy `dim(S × T) = dim S + dim T`.
4. **Positive and sharpness witnesses over `ℂ`**: smooth hyperbola (`dim = 1`), non-reduced double line `(X 0 ^ 2)`, overdetermined singular `![X 0, X 0 ^ 2]`, away-from-origin nodal cubic, finite-fiber hyperbola projection, infinite-fiber drop, and product of two hyperbolas.

**Main declarations**

- `AlgebraicGeometry.topologicalKrullDim_closedPoints_eq`, `AlgebraicGeometry.topologicalKrullDim_inter_closedPoints_eq`, `AlgebraicGeometry.topologicalKrullDim_zeroLocus_eq_ringKrullDim`, `AlgebraicGeometry.topologicalKrullDim_eq_ringKrullDim_vanishingIdeal_of_isClosed`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_of_isLocallyClosed`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_of_isConstructible`, `AlgebraicGeometry.topologicalKrullDim_of_isOpen_nonempty`, `AlgebraicGeometry.topologicalKrullDim_basicOpen_eq`, `AlgebraicGeometry.topologicalKrullDim_iUnion_of_isClosed`.
- `AlgebraicGeometry.topologicalKrullDim_zeroLocus_inter_basicOpen_eq_of_jacobianSmooth`, `AlgebraicGeometry.topologicalKrullDim_zeroLocus_inter_open_eq_of_jacobianSmooth`, `AlgebraicGeometry.topologicalKrullDim_zeroLocus_eq_of_jacobianSmooth`.
- `AlgebraicGeometry.topologicalKrullDim_image_eq_of_finite_fibers`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_image_eq_of_finite_fibers`, `AlgebraicGeometry.topologicalKrullDim_prod_affineZariski`.
- Witnesses over `ℂ`: `AlgebraicGeometry.topologicalKrullDim_hyperbola_complex`, `AlgebraicGeometry.topologicalKrullDim_doubleLine_complex`, `AlgebraicGeometry.not_isJacobianSmoothAt_doubleLine_complex`, `AlgebraicGeometry.jacobianSmooth_sharpness_overdetermined_complex`, `AlgebraicGeometry.topologicalKrullDim_nodalCubic_away_complex`, `AlgebraicGeometry.topologicalKrullDim_proj_hyperbola_complex`, `AlgebraicGeometry.exists_polynomialMap_infinite_fiber_dim_drop_complex`, `AlgebraicGeometry.topologicalKrullDim_prod_hyperbola_complex`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*


### Algebraic Fiber-Dimension Lower Bound via Noether Normalization

`PaperLib.AlgebraicGeometry.Variety.AffineDimensionFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/AffineDimensionFiber.lean) · 1 public theorems · 0 definitions · 775 lines

Over an algebraically closed field `K` and finite coordinate index types `σ` and `τ`, this supporting module proves the irreducible algebraic core of the finite-fiber dimension preservation theorem: if `C ⊆ σ → K` is Zariski-closed and irreducible, `U₀ = C ∩ D(u₀)` is a nonempty basic open subset of `C`, and a polynomial map `f x j := MvPolynomial.aeval x (p j)` has finite fibers on `U₀`, then `ringKrullDim (MvPolynomial σ K ⧸ MvPolynomial.vanishingIdeal K C) ≤ ringKrullDim (MvPolynomial τ K ⧸ MvPolynomial.vanishingIdeal K (f '' U₀))`.

**Main declarations**

- `AlgebraicGeometry.ringKrullDim_le_of_finite_fibers_irreducible`: coordinate-ring Krull dimension lower bound for finite-fiber polynomial maps on nonempty basic open subsets of irreducible affine varieties.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Classical Affine Varieties Over Arbitrary Fields, Dimension, and Hilbert Degree

`PaperLib.AlgebraicGeometry.Variety.AffineOverField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/AffineOverField.lean) · 70 public theorems · 13 definitions · 1,352 lines

Flags: 2 formalization caveats

This module develops the classical theory of affine varieties over an arbitrary ground field `F` realized as Zariski-closed subsets of `σ → AlgebraicClosure F`, proved under standard Lean axioms.

**Main declarations**

- **Polynomial linear spans and polynomial maps (`MvPolynomial`)**: `polySpan`, `polySpan_def`, `one_mem_polySpan`, `apply_mem_polySpan`, `mem_polySpan_iff`, `polySpan_mono_range`, `polyMapEval`, `polyMapEval_def`, `polyMapEval_apply`, `polyMapEval_comp_algebraMap`, `aeval_polyMapEval`, `preimage_zeroLocus_polyMapEval`, `vanishingIdeal_image_polyMapEval`.
- **Relative affine Zariski topology (`AlgebraicGeometry`)**: `affineZariskiTopologyOver`, `isClosed_affineZariskiOver_iff`, `isClosed_affineZariskiOver_iff_zariskiClosure`, `isClosed_affineZariskiOver_zeroLocus`, `closure_affineZariskiOver_eq_zariskiClosure`, `affineZariskiTopologyOver_self`, `isClosed_affineZariski_of_isClosed_affineZariskiOver`, `isIrreducible_affineZariskiOver_iff_isPrime_vanishingIdeal`, `noetherianSpace_affineZariskiOver`, `affineZariskiOverIrreducibleComponents`, `affineZariskiOverIrreducibleComponents_def`, `mem_affineZariskiOverIrreducibleComponents_iff`, `affineZariskiOverIrreducibleComponents_self`, `finite_affineZariskiOverIrreducibleComponents`, `sUnion_affineZariskiOverIrreducibleComponents`, `isClosed_of_mem_affineZariskiOverIrreducibleComponents`, `affineZariskiOverIrreducibleComponents_of_isIrreducible`, `continuous_polyMapEval_affineZariskiOver`, `isIrreducible_zariskiClosure_image_polyMapEval`.
- **Affine varieties over a field (`AlgebraicGeometry`)**: `IsAffineVarietyOverField`, `isAffineVarietyOverField_def`, `isAffineVarietyOverField_iff`, `isAffineVarietyOverField_iff_zariskiClosure`, `isAffineVarietyOverField_zeroLocus`, `isAffineVarietyOverField_zariskiClosure`, `isAffineVarietyOverField_univ`, `isAffineVarietyOverField_empty`, `isAffineVarietyOverField_inter`, `isAffineVarietyOverField_union`, `affineRationalPoints`, `affineRationalPoints_def`, `mem_affineRationalPoints_iff`, `affineRationalPoints_univ`, `affineRationalPoints_empty`, `affineRationalPoints_inter`, `affineCoordinateRing`, `IsIrreducibleAffineVariety`, `isIrreducibleAffineVariety_def`, `isIrreducibleAffineVariety_iff`, `isIrreducibleAffineVariety_iff_isPrime_vanishingIdeal`, `IsAbsIrreducibleAffineVariety`, `isAbsIrreducibleAffineVariety_def`, `isAbsIrreducibleAffineVariety_iff`, `IsAbsIrreducibleAffineVariety.isIrreducible`, `isAbsIrreducibleAffineVariety_univ`.
- **Krull dimension (`AlgebraicGeometry`)**: `affineVarietyDim`, `affineVarietyDim_def`, `affineVarietyDim_empty`, `affineVarietyDim_univ`, `affineVarietyDim_mono`, `affineVarietyDim_zariskiClosure`, `affineVarietyDim_eq_trdeg`, `affineVarietyDim_singleton`, `affineVarietyDim_baseChange`.
- **Hilbert degree (`AlgebraicGeometry`)**: `affineIrredDegree`, `affineIrredDegree_def`, `affineIrredDegree_eq_of_hasHilbertDimDeg`, `affineIrredDegree_univ`, `affineIrredDegree_singleton`, `affineIrredDegree_zeroLocus_irreducible`, `affineVarietyDegree`, `affineVarietyDegree_def`, `affineVarietyDegree_empty`, `affineVarietyDegree_of_isAbsIrreducible`, `affineVarietyDegree_univ`, `affineVarietyDegree_singleton`, `affineVarietyDegree_finset`.
- **Concrete witnesses (`AlgebraicGeometry`)**: `witness_univ_finTwo_zmodThree`, `witness_zero_finTwo_zmodThree`.

**Sources**: [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*


### Proper–Quasi-Affine Collapse, Finite-Scheme Rigidity, and Punctured Affine Models

`PaperLib.AlgebraicGeometry.Variety.AffineProper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/AffineProper.lean) · 56 public theorems · 1 definitions · 962 lines

Global regular functions on a connected reduced scheme universally closed over a field `K` form a field (`AlgebraicGeometry.Scheme.isField_globalSections_of_isReduced_of_connectedSpace`). Combined with naturality of `X.toSpecΓ` and open-immersion injectivity for quasi-affine targets, this forces every `K`-morphism from a connected reduced universally closed `K`-scheme into a quasi-affine `K`-scheme to contract `X` to a single closed point and factor scheme-theoretically through its residue-field spectrum. Consequently, a `K`-scheme is proper and quasi-affine if and only if it is finite over `Spec K`, and every integral locally-finite-type `K`-scheme that is proper and quasi-affine collapses to dimension zero. Relative affine spaces `𝔸^n_K` and punctured affine spaces `𝔸^n_K \ {0}` (equipped with algebraic Hartogs global-section bijectivity in dimension `n ≥ 2`) furnish concrete separation models distinguishing proper, affine, and quasi-affine `K`-schemes across dimensions `0`, `1`, and `≥ 2`.

**Main declarations**

- `Scheme.subsingleton_range_of_universallyClosed_of_isQuasiAffine`, `Scheme.existsUnique_range_eq_singleton_and_lift_fromSpecResidueField`, `Scheme.existsUnique_range_eq_singleton_and_lift_fromSpecResidueField_over`, `Scheme.comp_section_comp_eq_of_universallyClosed_of_isQuasiAffine`, `Scheme.existsUnique_algHom_specMap_eq_of_universallyClosed`, `Scheme.existsUnique_const_homOfVector_eq_of_universallyClosed`: constancy, residue-field factorization, `K`-point factorization, and `Spec A` / `𝔸(ι; Spec K)` specializations.
- `Scheme.isIso_toSpecΓ_of_universallyClosed_of_isQuasiAffine`, `Scheme.isIso_toSpecΓ_of_isProper_of_isQuasiAffine`, `Scheme.isAffine_of_isProper_of_isQuasiAffine`, `Scheme.tfae_isProper_isQuasiAffine_isFinite`, `Scheme.isProper_and_isQuasiAffine_iff_isFinite`, `Scheme.isProper_and_isAffine_iff_isFinite`: equivalence of proper quasi-affine, proper affine, and finite morphisms into affine schemes.
- `Scheme.tfae_isProper_isQuasiAffine_zero_dim`, `Scheme.isProper_and_isQuasiAffine_iff_trdeg_toNat_eq_zero`, `Scheme.isProper_and_isQuasiAffine_iff_topologicalKrullDim_eq_zero`, `Scheme.isProper_and_isQuasiAffine_iff_subsingleton`, `Scheme.not_isQuasiAffine_of_isProper_of_topologicalKrullDim_pos`: zero-dimensional collapse and positive-dimension proper–quasi-affine obstruction.
- `Spec.mvPolynomialIsoAffineSpace`, `Spec.smoothOfRelativeDimension_mvPolynomial`, `Spec.geometricallyIntegral_mvPolynomial`, `Spec.topologicalKrullDim_mvPolynomial`, `Spec.varietyDim_mvPolynomial`, `Spec.isProper_mvPolynomial_iff`, `AffineSpace.topologicalKrullDim_fin`, `AffineSpace.varietyDim_fin`, `AffineSpace.isProper_fin_iff`: separation invariants on `Spec (MvPolynomial (Fin n) K)` and `𝔸(ULift (Fin n); Spec K)`.
- `PuncturedAffineSpace.nontrivial_left`, `PuncturedAffineSpace.isIntegral_left`, `PuncturedAffineSpace.isQuasiAffine_left`, `PuncturedAffineSpace.smoothOfRelativeDimension_hom`, `PuncturedAffineSpace.geometricallyIntegral_hom`, `PuncturedAffineSpace.topologicalKrullDim_left`, `PuncturedAffineSpace.varietyDim_left`, `PuncturedAffineSpace.not_isProper_hom`, `PuncturedAffineSpace.bijective_presheaf_map_leTop_of_two_le`, `PuncturedAffineSpace.isIso_toAffineSpace_appTop_of_two_le`, `PuncturedAffineSpace.not_isAffine_left_of_two_le`, `PuncturedAffineSpace.isAffine_left_fin_one`: punctured affine space models, Hartogs global-section rigidity, non-affineness for `n ≥ 2`, and affineness for `n = 1`.

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Classical Affine Zariski Topology, Density, and Irreducible Components

`PaperLib.AlgebraicGeometry.Variety.AffineZariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/AffineZariski.lean) · 43 public theorems · 2 definitions · 800 lines

Built directly on `TauCeti`'s `MvPolynomial.zariskiClosure` and Mathlib's `MvPolynomial.zeroLocus` and `MvPolynomial.vanishingIdeal`, this module endows `σ → K` (for an arbitrary ground field `K` and arbitrary coordinate index type `σ`) with the classical affine Zariski topology `AlgebraicGeometry.affineZariskiTopology K σ` as a non-instance `TopologicalSpace (σ → K)` so it never collides with Euclidean or order topologies on `σ → ℝ`.

**Main declarations**

- `MvPolynomial.zeroLocus_sup`, `MvPolynomial.zeroLocus_iSup`, `MvPolynomial.zeroLocus_sSup`, `MvPolynomial.zeroLocus_inf`, `MvPolynomial.zeroLocus_mul`, `MvPolynomial.vanishingIdeal_union`, `MvPolynomial.vanishingIdeal_iUnion`, `MvPolynomial.zariskiClosure_union`, `MvPolynomial.vanishingIdeal_univ`: lattice and product identities for polynomial zero loci and vanishing ideals over a field.
- `AlgebraicGeometry.affineZariskiTopology`: the classical affine Zariski topology on `σ → K` whose closed sets are `MvPolynomial.zeroLocus K I`, accompanied by `isClosed_affineZariski_iff`, `isClosed_affineZariski_iff_zariskiClosure`, `isClosed_affineZariski_zeroLocus`, `isOpen_affineZariski_iff`, `closure_affineZariski_eq_zariskiClosure`, `dense_affineZariski_iff_zariskiClosure_eq_univ`, `dense_affineZariski_of_vanishingIdeal_eq_bot`, `dense_affineZariski_iff_vanishingIdeal_eq_bot`, and `t1Space_affineZariski`.
- `MvPolynomial.vanishingIdeal_eq_bot_of_nonempty_interior`, `MvPolynomial.zariskiClosure_eq_univ_of_nonempty_interior`, `MvPolynomial.eval_eq_zero_of_eq_zero_on_nonempty_interior`, `MvPolynomial.eval_eq_of_eq_on_nonempty_interior`, `MvPolynomial.dense_affineZariski_of_nonempty_interior`: Zariski density of sets with nonempty interior in topological fields without isolated points (in particular `σ → ℝ`).
- `MvPolynomial.zariskiClosure_posOrthant_eq_univ`, `MvPolynomial.zariskiClosure_nonnegOrthant_eq_univ`, `MvPolynomial.dense_affineZariski_posOrthant`: Zariski density of the open positive and closed nonnegative orthants in ordered fields.
- `AlgebraicGeometry.isIrreducible_affineZariski_iff_isPrime_vanishingIdeal`, `AlgebraicGeometry.isIrreducible_affineZariski_of_zeroLocus_isPrime`, `AlgebraicGeometry.isClosed_affineZariski_submodule`, `AlgebraicGeometry.isIrreducible_affineZariski_submodule`: equivalence between Zariski irreducibility and primality of the vanishing ideal, and closedness/irreducibility of vector subspaces over infinite fields.
- `AlgebraicGeometry.affineZariskiIrreducibleComponents`, `AlgebraicGeometry.mem_affineZariskiIrreducibleComponents_iff`, `AlgebraicGeometry.affineZariskiIrreducibleComponents_eq_image_irreducibleComponents`, `AlgebraicGeometry.affineZariskiIrreducibleComponents_eq_range_of_cover`, `AlgebraicGeometry.irreducibleComponents_affineZariski_eq_range_of_cover`, `AlgebraicGeometry.affineZariskiIrreducibleComponents_of_isIrreducible`: maximal Zariski-irreducible subsets and exact component identification for finite incomparable covers.
- Witness theorems on `Fin 2 → ℝ` and `Fin 1 → ZMod 2` (`isClosed_affineZariski_xZeroEqZero_finTwo`, `isIrreducible_affineZariski_xZeroEqZero_finTwo`, `isClosed_affineZariski_cross_finTwo`, `not_isIrreducible_affineZariski_cross_finTwo`, `affineZariskiIrreducibleComponents_cross_finTwo`, `not_dense_affineZariski_xZeroEqZero_finTwo`, `vanishingIdeal_univ_zmodTwo_ne_bot`).

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*


### Unramified Analytic and Algebraic Branches of Dominant Affine Projections

`PaperLib.AlgebraicGeometry.Variety.AnalyticBranches` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/AnalyticBranches.lean) · 6 public theorems · 0 definitions · 795 lines

Building on `PaperLib.AlgebraicGeometry.Variety.GenericFiber`, this module constructs global analytic/algebraic branch parametrizations over simply connected complex domains and gives the parabola degree, fiber-size, and punctured-plane monodromy witnesses:

1. **Unramified analytic and algebraic branches**: over `ℂ`, outside a proper Zariski-closed locus `W ⊆ Fin d → ℂ` (`topologicalKrullDim W < d`), on every open simply connected domain `U ⊆ Fin d → ℂ` disjoint from `W`, covering-space lifting of the separable root space yields `m = affineProjDegree V κ` global analytic section maps `G : Fin m → (Fin d → ℂ) → (Fin n → ℂ)` whose coordinate functions are algebraic, parametrizing `{x ∈ V | x ∘ κ ∈ U}` with pairwise distinct values above each `z ∈ U`, together with the first-`d`-coordinates splitting `F : Fin m → (Fin d → ℂ) → (Fin (n - d) → ℂ)`.
2. **Sharpness and ramification witnesses**: the parabola `{x : Fin 2 → ℂ | x 1 ^ 2 = x 0}` has projection degree `2`, generic fiber size `2` for `z ≠ 0`, ramified fiber size `1` at `0`, and admits no continuous square-root branch over `{z : ℂ | z ≠ 0}` by monodromy.

**Main results**

- `AlgebraicGeometry.exists_analyticOnNhd_branches_of_dominant_proj`, `AlgebraicGeometry.exists_analyticOnNhd_branches_of_dominant_castLE`: global analytic and algebraic section branches over any open simply connected domain `U` disjoint from `W`.
- `AlgebraicGeometry.affineProjDegree_parabola_finTwo`, `AlgebraicGeometry.natCard_fiber_parabola_finTwo_of_ne_zero`, `AlgebraicGeometry.natCard_fiber_parabola_finTwo_zero`, `AlgebraicGeometry.not_exists_continuous_sq_eq_puncturedPlane`: parabola degree/fiber witnesses and punctured-plane monodromy obstruction.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*


### Algebraic Varieties over a Field: Hierarchy, Subvarieties, Krull Dimension, and Rational Points

`PaperLib.AlgebraicGeometry.Variety.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/Basic.lean) · 76 public theorems · 8 definitions · 1,011 lines

Flags: 1 formalization caveat

For an arbitrary ground field `K` and a scheme `X` equipped with a structure morphism `X ↘ Spec (.of K)`, an algebraic variety over `K` (`AlgebraicGeometry.Scheme.IsVarietyOver`) is an integral scheme whose structure morphism to `Spec (.of K)` is separated, locally of finite type, and quasi-compact. This module establishes the variety class hierarchy (affine, quasi-affine, proper, smooth, and smooth proper varieties over `K`), the algebraic dimension `X.varietyDim K` defined as the transcendence degree of `X.functionField` over `K`, invariance under `K`-isomorphisms, permanence along nonempty open immersions and integral closed immersions, Noetherianity and Jacobson structure, exact equality between `topologicalKrullDim X` and `X.varietyDim K`, closed-point and rational-point dimension and residue-degree formulas, relative dimension and regularity of smooth varieties, dominant function-field injections, and domain-authentic `[Nontrivial]` positive and negative witnesses over arbitrary fields.

**Main declarations**

- `AlgebraicGeometry.Scheme.IsVarietyOver`, `AlgebraicGeometry.Scheme.IsAffineVarietyOver`, `AlgebraicGeometry.Scheme.IsQuasiAffineVarietyOver`, `AlgebraicGeometry.Scheme.IsProperVarietyOver`, `AlgebraicGeometry.Scheme.IsSmoothVarietyOver`, `AlgebraicGeometry.Scheme.IsSmoothProperVarietyOver`: the structural hierarchy of varieties over a field `K`.
- `AlgebraicGeometry.Scheme.varietyDim`: the algebraic dimension `trdeg_K K(X) ∈ ℕ` of an integral `K`-scheme, accompanied by `trdeg_functionField_lt_aleph0`, `cast_varietyDim_eq_trdeg_functionField`, and `topologicalKrullDim_eq_varietyDim`.
- `Scheme.isAffineVarietyOver_iff_isIntegral_and_isAffine_and_locallyOfFiniteType`, `AlgebraicGeometry.Scheme.isAffineVarietyOver_spec_iff`, `AlgebraicGeometry.Scheme.isVarietyOver_spec_iff`, `AlgebraicGeometry.Scheme.isProperVarietyOver_iff_isIntegral_and_isProper`, `Scheme.isSmoothProperVarietyOver_iff_isSmoothVarietyOver_and_isProperVarietyOver`: coordinate and morphism characterizations of affine, proper, and smooth proper varieties.
- `AlgebraicGeometry.Scheme.isVarietyOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isAffineVarietyOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isQuasiAffineVarietyOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isProperVarietyOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isSmoothVarietyOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isSmoothProperVarietyOver_iff_of_iso`, `AlgebraicGeometry.Scheme.varietyDim_eq_of_iso`: invariance under `K`-scheme isomorphisms.
- `AlgebraicGeometry.Scheme.IsVarietyOver.of_isOpenImmersion`, `AlgebraicGeometry.Scheme.IsQuasiAffineVarietyOver.of_isOpenImmersion`, `AlgebraicGeometry.Scheme.IsSmoothVarietyOver.of_isOpenImmersion`, `AlgebraicGeometry.Scheme.IsVarietyOver.of_isClosedImmersion`, `AlgebraicGeometry.Scheme.IsAffineVarietyOver.of_isClosedImmersion`, `AlgebraicGeometry.Scheme.IsQuasiAffineVarietyOver.of_isClosedImmersion`, `AlgebraicGeometry.Scheme.IsProperVarietyOver.of_isClosedImmersion`: open and integral closed subvariety permanence (with open-subscheme instances on `V : X.Opens`).
- `AlgebraicGeometry.Scheme.IsVarietyOver.isNoetherian`, `AlgebraicGeometry.Scheme.IsVarietyOver.jacobsonSpace`, `AlgebraicGeometry.Scheme.IsVarietyOver.isSeparated_scheme`, `AlgebraicGeometry.Scheme.IsVarietyOver.exists_isClosed_singleton_mem`: topological and scheme-theoretic permanence of varieties over `K`.
- `AlgebraicGeometry.Scheme.Hom.functionFieldAlgEquivOfIsOpenImmersion`, `AlgebraicGeometry.Scheme.IsVarietyOver.topologicalKrullDim_eq_of_isOpenImmersion`, `AlgebraicGeometry.Scheme.varietyDim_eq_of_isOpenImmersion`, `AlgebraicGeometry.Scheme.varietyDim_lt_of_isClosedImmersion`: open-immersion birational invariance and strict dimension drop along proper integral closed immersions.
- `AlgebraicGeometry.Scheme.ringKrullDim_stalk_eq_varietyDim_of_isClosed`, `AlgebraicGeometry.Scheme.coheight_eq_varietyDim_of_isClosed`, `AlgebraicGeometry.Scheme.finiteDimensional_residueField_of_isClosed`, `AlgebraicGeometry.Scheme.coheight_section_closedPoint`: local dimension and residue degree at closed points and `K`-rational points (alongside Layer 2 `Hom.residueDegree_ne_zero_of_isClosed`, `TauCeti.AlgebraicGeometry.isClosed_singleton_of_section`, and `TauCeti.AlgebraicGeometry.residueDegree_eq_one_of_section`).
- `AlgebraicGeometry.Scheme.IsSmoothVarietyOver.smoothOfRelativeDimension`, `AlgebraicGeometry.Scheme.IsSmoothVarietyOver.isRegularLocalRing_stalk`, `AlgebraicGeometry.Scheme.IsSmoothVarietyOver.isRegular`, `AlgebraicGeometry.Scheme.IsSmoothVarietyOver.exists_finite_isSeparable_point`: relative dimension, stalk regularity, and separable closed points on smooth varieties.
- `AlgebraicGeometry.Scheme.Hom.functionFieldAlgHom_injective`, `AlgebraicGeometry.Scheme.varietyDim_le_of_isDominant`, `AlgebraicGeometry.Scheme.Hom.eq_iff_functionFieldAlgHom_eq`: dominant `K`-morphisms of varieties.
- `AlgebraicGeometry.Scheme.isAffineVarietyOver_spec_polynomial`, `AlgebraicGeometry.Scheme.instIsSmoothVarietyOverSpecPolynomial`, `AlgebraicGeometry.Scheme.not_isProperVarietyOver_spec_polynomial`, `AlgebraicGeometry.Scheme.instIsSmoothProperVarietyOverSpecSelf`, `AlgebraicGeometry.Scheme.not_isVarietyOver_spec_prod`, `AlgebraicGeometry.Scheme.not_isVarietyOver_spec_mvPolynomial_nat`: `[Nontrivial]` separation and non-vacuity witnesses over arbitrary fields.

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Affine Orbit Closures, Parametrized Curves, and Borel Non-Degeneration Criteria

`PaperLib.AlgebraicGeometry.Variety.BorelOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/BorelOrbit.lean) · 32 public theorems · 9 definitions · 1,464 lines

Built on `PaperLib.AlgebraicGeometry.Variety.AffineZariski`, this module develops algebraic degeneration, Zariski irreducibility, projective-line (`ℙ¹`) elimination, Borel saturation, and subspace openness criteria on affine point spaces `σ → K`:

1. **Parametrized polynomial, rational, and topological curve limits**: points obtained by evaluating polynomial or regular rational curves at `t₀` (in particular `t = 0`), as well as limits in topological rings along nontrivial filters, lie in `MvPolynomial.zariskiClosure`.
2. **Zariski irreducibility of polynomial and rational images**: polynomial maps are Zariski continuous, nonempty Zariski-open subsets of `τ → K` (over infinite fields) are Zariski irreducible, and regular rational images of Zariski-irreducible sets are Zariski irreducible (hence their Zariski closures are closed and irreducible).
3. **Projective-line (`ℙ¹`) elimination and `GL₂` Borel non-degeneration**: over an algebraically closed field `K`, the projection of a closed cone defined by polynomials homogeneous in `(u₀, u₁) ∈ K² \ {0}` is Zariski closed in `σ → K`. Combined with the Bruhat decomposition of `GL (Fin 2) K` and stability under the upper-triangular (or lower-triangular) Borel subgroup, the `GL₂(K)`-saturation of a Borel-stable Zariski-closed set is Zariski closed.
4. **Rigidity and subspace openness helpers**: criteria showing when a `G`-orbit is Zariski open in a finite closed cover, when its closure is an irreducible component, and when a degeneration obstructs Zariski openness.

**Main declarations**

- Curve and topological limits: `AlgebraicGeometry.mem_zariskiClosure_of_eval_poly`, `mem_zariskiClosure_of_eval_poly_zero`, `mem_zariskiClosure_of_eval_rat`, `mem_zariskiClosure_of_tendsto_rational`, `continuous_aeval`, `mem_zariskiClosure_of_tendsto`, `mem_zariskiClosure_of_tendsto_nhdsWithin`.
- Continuity and irreducibility: `AlgebraicGeometry.continuous_affineZariski_poly`, `isIrreducible_affineZariski_univ`, `isIrreducible_affineZariski_inter_open`, `isIrreducible_affineZariski_open_nonempty`, `isIrreducible_affineZariski_closure`, `isIrreducible_affineZariski_image_poly`, `isIrreducible_affineZariski_image_rat`.
- `ℙ¹` elimination and `GL₂` Borel non-degeneration: `isClosed_affineZariski_exists_homog_zero`, `upperBorelGL2`, `lowerBorelGL2`, `bruhatSwapGL2`, `bruhatShearGL2`, `gl2_bruhat_decomp`, `isClosed_affineZariski_gl2Action_of_borelStable`, `isClosed_affineZariski_gl2Action_of_lowerBorelStable`, `mem_gl2_orbit_of_mem_zariskiClosure_of_borelStable`.
- Subspace openness and rigidity: `not_isOpen_of_mem_zariskiClosure_disjoint`, `isOpen_affineZariski_subspace_of_disjoint`, `disjoint_orbit_of_closed_stable`, `isOpen_affineZariski_orbit_of_cover`, `zariskiClosure_mem_affineZariskiIrreducibleComponents_of_isOpen`.
- Witnesses: `isClosed_affineZariski_singular_finTwo_complex`, `not_isClosed_affineZariski_exists_homog_zero_real`, `mem_zariskiClosure_ratCurve_witness`.

**Sources**: [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*


### Complex Analytic Refinement of the Affine Zariski Topology and Constructible Closures

`PaperLib.AlgebraicGeometry.Variety.ComplexAnalyticClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/ComplexAnalyticClosure.lean) · 19 public theorems · 0 definitions · 1,009 lines

This module proves unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that for any finite coordinate index type `σ`, the standard Euclidean product topology on complex affine space `σ → ℂ` is an analytic refinement (`Topology.IsAnalyticRefinement`) of the classical affine Zariski topology `AlgebraicGeometry.affineZariskiTopology ℂ σ`:

1. **Product-topology refinement over topological fields**: over any `T₁` topological field `K`, every Zariski-closed (resp. Zariski-open) subset of `σ → K` is closed (resp. open) in the product topology, so the product closure of any subset is contained in its Zariski closure.
2. **Euclidean density of principal Zariski opens on irreducible complex varieties**: via Noether normalization (`exists_integral_inj_algHom_of_fg`), minimal polynomials over the integrally closed polynomial ring `MvPolynomial (Fin s) ℂ`, Cohen–Seidenberg lying-over, Hilbert's Nullstellensatz, and complex root bounds, every nonempty Zariski-open subset of an irreducible Zariski-closed variety `Z ⊆ (σ → ℂ)` is Euclidean-dense in `Z`.
3. **Constructible closure equality and openness/closedness comparison**: for every Zariski-constructible subset `E ⊆ (σ → ℂ)`, the Euclidean closure `closure E` coincides with `MvPolynomial.zariskiClosure ℂ E`; consequently `E` is Zariski-closed (resp. Zariski-open, Zariski-dense) if and only if it is Euclidean-closed (resp. Euclidean-open, Euclidean-dense).
4. **Sharpness witnesses**: positive density on `Fin 1 → ℂ`, failure for non-constructible semialgebraic half-spaces in `Fin 1 → ℝ` and `Fin 1 → ℂ`, and failure of analytic refinement over the non-algebraically closed field `ℝ` in `Fin 2 → ℝ` via the punctured acnode cubic `x₁² = x₀²(x₀ - 1)`.

**Main results**

- `AlgebraicGeometry.isClosed_of_isClosed_affineZariski`, `AlgebraicGeometry.isOpen_of_isOpen_affineZariski`, `AlgebraicGeometry.topologicalSpace_le_affineZariskiTopology`, `AlgebraicGeometry.closure_subset_zariskiClosure`: product-topology refinement of the affine Zariski topology over arbitrary `T₁` topological fields.
- `AlgebraicGeometry.subset_euclideanClosure_inter_ne_zero_of_isIrreducible_affineZariski`, `AlgebraicGeometry.euclideanClosure_inter_open_eq_of_isIrreducible_affineZariski`: Euclidean density of nonempty Zariski-open subsets in irreducible complex affine varieties.
- `AlgebraicGeometry.isAnalyticRefinement_affineZariski_complex`, `AlgebraicGeometry.euclideanClosure_eq_zariskiClosure_of_isTopConstructible`, `AlgebraicGeometry.euclideanClosure_eq_zariskiClosure_of_isConstructible`, `AlgebraicGeometry.isClosed_affineZariski_of_isConstructible_of_isClosed`, `AlgebraicGeometry.isClosed_affineZariski_iff_isClosed_of_isConstructible`, `AlgebraicGeometry.isOpen_affineZariski_of_isConstructible_of_isOpen`, `AlgebraicGeometry.isOpen_affineZariski_iff_isOpen_of_isConstructible`, `AlgebraicGeometry.dense_iff_dense_affineZariski_of_isConstructible`: analytic refinement and equality of Euclidean and Zariski closure, closedness, openness, and density on complex Zariski-constructible sets.
- `AlgebraicGeometry.isOpen_affineZariski_and_dense_ne_zero_finOne_complex`, `AlgebraicGeometry.not_isClosed_affineZariski_nonneg_finOne_real`, `AlgebraicGeometry.not_isClosed_affineZariski_nonnegRe_finOne_complex`, `AlgebraicGeometry.exists_isConstructible_isClosed_not_isClosed_affineZariski_real_finTwo`, `AlgebraicGeometry.not_isAnalyticRefinement_affineZariski_real_finTwo`: positive witness on `Fin 1 → ℂ` and sharpness counterexamples for constructibility and algebraic closedness.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Troisième partie)*


### Euclidean and Zariski Closure of Constructible Sets over `ℂ`

`PaperLib.AlgebraicGeometry.Variety.ComplexEuclideanDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/ComplexEuclideanDensity.lean) · 12 public theorems · 1 definitions · 1,187 lines

This module establishes Mumford's local Euclidean density theorem for Zariski-open subsets of irreducible Zariski-closed complex affine varieties and deduces the equality of Euclidean and Zariski closures for Zariski-constructible subsets of `σ → ℂ` (`[Finite σ]`), proved under standard Lean axioms.

**Main results**

- `AlgebraicGeometry.isClosed_euclidean_zeroLocus_complex`: every complex affine Zariski zero locus `MvPolynomial.zeroLocus ℂ I` is closed in the product (Euclidean) topology on `σ → ℂ`.
- `AlgebraicGeometry.subset_closure_inter_basicOpen_of_isIrreducible_affineZariski`, `AlgebraicGeometry.subset_closure_inter_of_isIrreducible_affineZariski`, `AlgebraicGeometry.closure_inter_eq_of_isIrreducible_affineZariski`: Mumford's theorem — for a Zariski-closed, Zariski-irreducible subset `V ⊆ σ → ℂ` (`Finite σ`) and a Zariski-open subset `U ⊆ σ → ℂ` meeting `V`, the Euclidean closure of `V ∩ U` equals `V`.
- `AlgebraicGeometry.closure_eq_zariskiClosure_of_isConstructible_complex`, `AlgebraicGeometry.isClosed_affineZariski_of_isConstructible_of_isClosed_complex`, `AlgebraicGeometry.isOpen_affineZariski_of_isConstructible_of_isOpen_complex`, `AlgebraicGeometry.dense_euclidean_of_dense_affineZariski_of_isConstructible_complex`, `AlgebraicGeometry.dense_euclidean_of_isOpen_affineZariski_complex`: the Euclidean closure of any Zariski-constructible subset `C ⊆ σ → ℂ` equals `MvPolynomial.zariskiClosure ℂ C`, with consequences for Euclidean-closed/open constructible sets and Euclidean density.
- `AlgebraicGeometry.closure_hyperbola_punctured_complex`, `AlgebraicGeometry.not_subset_closure_nodalCubic_punctured_real`, `AlgebraicGeometry.isConstructible_isClosed_not_isClosed_affineZariski_nodalCubic_real`: complex hyperbola witness and real sharpness via the nodal cubic over `ℝ`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*


### Euclidean Non-Isolation of Complex Rational Fibers under Jacobian Rank Deficiency

`PaperLib.AlgebraicGeometry.Variety.ComplexRationalFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/ComplexRationalFiber.lean) · 4 public theorems · 1 definitions · 660 lines

This module proves Euclidean non-isolation of points on 1-dimensional complex affine curves and on fibers of complex rational maps `x ↦ (num i (x) / den(x))ᵢ` whenever the quotient-rule numerator Jacobian `MvPolynomial.rationalNumJacobiAt` has rank strictly below `Fintype.card σ` at every regular point (`eval x den ≠ 0`), proved unconditionally under standard Lean axioms:

1. **Euclidean non-isolation on 1-dimensional complex curves**: Any point `x₀ ∈ MvPolynomial.zeroLocus ℂ p` on a 1-dimensional irreducible affine curve (`p` prime with `ringKrullDim (MvPolynomial σ ℂ ⧸ p) = 1`) is non-isolated in `σ → ℂ` (`MvPolynomial.exists_ne_norm_sub_lt_of_ringKrullDim_quotient_eq_one`).
2. **Main theorem and `Fin 2` witnesses**: Combining `MvPolynomial.exists_isPrime_lt_pointVanishingIdeal_ringKrullDim_eq_one` and curve non-isolation yields non-isolation in the rational fiber at every regular point `x₀` (`MvPolynomial.exists_ne_norm_sub_lt_eval_div_eq_of_rank_rationalNumJacobiAt_lt`), illustrated on `![X 0 * X 1, C 0]` with `den = 1` and shown sharp on `![X 0, X 1]` with `den = 1`.

**Main results**

- `MvPolynomial.exists_ne_norm_sub_lt_of_ringKrullDim_quotient_eq_one`: Euclidean non-isolation on 1-dimensional complex affine varieties.
- `MvPolynomial.exists_ne_norm_sub_lt_eval_div_eq_of_rank_rationalNumJacobiAt_lt`: main rational fiber non-isolation theorem under Jacobian rank deficiency.
- `MvPolynomial.complex_fiber_nonIsolation_fin_two_witness`: positive `Fin 2` witness on `![X 0 * X 1, C 0]`, `den = 1`.
- `MvPolynomial.complex_fiber_rank_sharpness_fin_two_witness`: sharpness witness on `![X 0, X 1]`, `den = 1`.

**Sources**: [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Zero Sets and Complements of Complex Multivariate Polynomials

`PaperLib.AlgebraicGeometry.Variety.ComplexZeroSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/ComplexZeroSet.lean) · 8 public theorems · 1 definitions · 223 lines

This module establishes the measure-theoretic and topological smallness of zero sets of nonzero complex multivariate polynomials `p : MvPolynomial σ ℂ`, together with the openness, empty interior of the zero locus, and path-connectedness of their complements `{x : σ → ℂ | MvPolynomial.eval x p ≠ 0}`:

1. Complex polynomial evaluation `fun x : σ → ℂ ↦ MvPolynomial.eval x p` is continuous everywhere on `σ → ℂ`, and over `[Fintype σ]` it is both `ℂ`-analytic and `ℝ`-analytic on `Set.univ` (`MvPolynomial.continuous_eval_complex`, `MvPolynomial.analyticOnNhd_eval_complex`, `MvPolynomial.analyticOnNhd_eval_real`).
2. For `[Fintype σ]` (both empty and nonempty `σ`) and `p ≠ 0`, the zero locus `{x : σ → ℂ | MvPolynomial.eval x p = 0}` has Lebesgue measure zero (`MvPolynomial.volume_setOf_eval_complex_eq_zero`) via Mityagin's Haar-measure zero-set theorem.
3. For any index type `σ` and `p ≠ 0`, `{x : σ → ℂ | MvPolynomial.eval x p = 0}` has empty interior (`MvPolynomial.interior_setOf_eval_eq_zero_eq_empty`), while its complement `{x : σ → ℂ | MvPolynomial.eval x p ≠ 0}` is open (`MvPolynomial.isOpen_setOf_eval_ne_zero`), dense (via `TauCeti`'s `MvPolynomial.dense_setOf_eval_ne_zero`), and path-connected (`MvPolynomial.isPathConnected_setOf_eval_ne_zero`).
4. A concrete `Fin 2` witness on `X 0 * X 1 - 1` verifies all conclusions simultaneously.

**Main declarations**

- `MvPolynomial.continuous_eval_complex`: continuity of `fun x : σ → ℂ ↦ MvPolynomial.eval x p`.
- `MvPolynomial.analyticOnNhd_eval_complex`, `MvPolynomial.analyticOnNhd_eval_real`: complex and real analyticity of complex polynomial evaluation on `Set.univ` over `[Fintype σ]`.
- `MvPolynomial.volume_setOf_eval_complex_eq_zero`: Lebesgue nullity of `{x : σ → ℂ | eval x p = 0}` for `p ≠ 0` over `[Fintype σ]`.
- `MvPolynomial.isOpen_setOf_eval_ne_zero`, `MvPolynomial.interior_setOf_eval_eq_zero_eq_empty`: openness of the nonvanishing locus and empty interior of the zero locus for `p ≠ 0`.
- `MvPolynomial.isPathConnected_setOf_eval_ne_zero`: path-connectedness of `{x : σ → ℂ | MvPolynomial.eval x p ≠ 0}` for `p ≠ 0`.
- `MvPolynomial.complex_hyperbola_zero_set_witness`: concrete `Fin 2` witness for `X 0 * X 1 - 1`.

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*


### Affine Zariski Constructible Sets, Classical Chevalley's Theorem, and Nested Intersections

`PaperLib.AlgebraicGeometry.Variety.Constructible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/Constructible.lean) · 37 public theorems · 3 definitions · 819 lines

This module develops Zariski-constructible subsets of classical affine space `σ → K` equipped with `AlgebraicGeometry.affineZariskiTopology K σ`: the topological embedding into `PrimeSpectrum (MvPolynomial σ K)` (Noetherianity and closed-point identification under `[IsAlgClosed K] [Finite σ]`), classical affine Chevalley's theorem for polynomial maps and coordinate restrictions, the nested constructible intersection theorem over uncountable algebraically closed fields (with `ℂ` specialization and countable inverse-system thread lifting), and positive/sharpness witnesses over `ℂ` and `AlgebraicClosure ℚ`.

**Public declarations** (extracted from source; the module docstring lists none)

`affineZariskiTopology_eq_induced_pointToPoint`, `isInducing_pointToPoint_affineZariski`, `continuous_pointToPoint_affineZariski`, `injective_pointToPoint`, `isEmbedding_pointToPoint_affineZariski`, `range_pointToPoint_eq_closedPoints`, `isConstructible_affineZariski_of_isOpen`, `isConstructible_affineZariski_of_isClosed`, `isConstructible_affineZariski_singleton`, `isConstructible_affineZariski_iff_exists_primeSpectrum`, `comap_aeval_pointToPoint`, `continuous_polynomialMap_affineZariski`, `isConstructible_affineZariski_preimage_polynomialMap`, `isConstructible_affineZariski_image_polynomialMap`, `continuous_precomp_affineZariski`, `isConstructible_affineZariski_preimage_precomp`, `isConstructible_affineZariski_image_precomp`, `nonempty_iInter_of_antitone_isConstructible_affineZariski`, `nonempty_iInter_of_antitone_isConstructible_complex`, `affineTransitionIndex`, `affineTransitionIndex_refl`, `affineTransitionIndex_succ_right`, `affineTransitionIndex_succ`, `affineTransitionIndex_trans`, `affineTransition`, `affineTransition_def`, `affineTransition_apply`, `affineTransition_refl`, `affineTransition_succ`, `affineTransition_trans`, `stabilizedAffineImage`, `stabilizedAffineImage_def`, `mem_stabilizedAffineImage_iff`, `stabilizedAffineImage_subset`, `stabilizedAffineImage_nonempty`, `image_precomp_stabilizedAffineImage`, `exists_compatible_seq_of_isConstructible_affineZariski`, `nonempty_iInter_compl_nat_complex`, `countable_algebraicClosure_rat`, `exists_antitone_isConstructible_empty_iInter_algebraicClosure_rat` …

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Troisième partie)*


### Dominant Polynomial Maps and the Characteristic-Zero Jacobian Criterion

`PaperLib.AlgebraicGeometry.Variety.DominantJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/DominantJacobian.lean) · 13 public theorems · 0 definitions · 669 lines

This module develops, under standard Lean axioms, the Zariski-openness of the full-rank Jacobian locus, the characteristic-zero algebraic Jacobian criterion for algebraically independent polynomial families, and the two-way equivalence between Zariski dominance on basic open sets and generic surjectivity of the Jacobian matrix, together with positive and characteristic-`2` sharpness witnesses.

**Main results**

- `AlgebraicGeometry.mulVec_surjective_iff_exists_det_submatrix_ne_zero`: over any field `K`, surjectivity of `M.mulVec` is equivalent to the existence of an invertible maximal column submatrix of `M`.
- `AlgebraicGeometry.isOpen_affineZariski_mulVec_surjective_jacobiMatrixAt`: over any field `K`, the locus `{v | (TauCeti.jacobiMatrixAt P v).mulVec.Surjective}` is Zariski open in `σ → K`.
- `AlgebraicGeometry.exists_det_submatrix_jacobiMatrix_ne_zero_of_algebraicIndependent`: over a field `K` of characteristic `0`, any algebraically independent family `P : τ → MvPolynomial σ K` has a nonzero maximal minor of its formal Jacobian matrix over `MvPolynomial σ K`.
- `AlgebraicGeometry.exists_nonempty_isOpen_subset_image_of_mulVec_surjective_jacobiMatrixAt`: over an algebraically closed field `K`, surjectivity of `jacobiMatrixAt P v` at a point of a nonempty basic open `{x | MvPolynomial.aeval x h ≠ 0}` implies that the image contains a nonempty basic Zariski-open subset.
- `AlgebraicGeometry.dense_image_basicOpen_of_mulVec_surjective_jacobiMatrixAt`: over an infinite field `K`, surjectivity of `jacobiMatrixAt P v` at a point of `{x | MvPolynomial.aeval x h ≠ 0}` (`h ≠ 0`) implies Zariski density of the image.
- `AlgebraicGeometry.exists_nonempty_isOpen_mulVec_surjective_jacobiMatrixAt_of_dense_image`: over a characteristic-`0` field `K`, Zariski density of the image of `{x | aeval x h ≠ 0}` (`h ≠ 0`) produces a nonempty Zariski-open subset `V ⊆ {x | aeval x h ≠ 0}` on which `jacobiMatrixAt P v` is surjective.
- `AlgebraicGeometry.dense_image_basicOpen_iff_exists_mulVec_surjective_jacobiMatrixAt` and `AlgebraicGeometry.dense_image_basicOpen_iff_exists_open_mulVec_surjective_jacobiMatrixAt`: over characteristic-`0` fields, two-way equivalence between Zariski density of `P(D(h))` and existence of a point (or nonempty Zariski-open subset) in `D(h)` with surjective Jacobian.
- Positive witness on `Fin 2 → ℚ` (`AlgebraicGeometry.mulVec_surjective_jacobiMatrixAt_shear_finTwo_rat`, `AlgebraicGeometry.dense_image_shear_basicOpen_finTwo_rat`) and characteristic-`2` sharpness witness on `AlgebraicClosure (ZMod 2)` (`AlgebraicGeometry.dense_range_sq_finOne_algClosure_zmodTwo`, `AlgebraicGeometry.not_mulVec_surjective_jacobiMatrixAt_sq_finOne_algClosure_zmodTwo`, `AlgebraicGeometry.algebraicIndependent_sq_finOne_algClosure_zmodTwo`).

**Sources**: [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*


### Fiber Constancy and Purely Inseparable Rational Descent

`PaperLib.AlgebraicGeometry.Variety.FiberConstancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/FiberConstancy.lean) · 38 public theorems · 1 definitions · 1,013 lines

For a dominant morphism $\varphi : X \to Y$ of affine varieties over an algebraically closed field $K$ of exponential characteristic $p$ (Borel, *Linear Algebraic Groups*, §AG.18.2; Humphreys, *Linear Algebraic Groups*, §4.6), a regular function $h \in \Gamma(X, \mathcal{O}_X)$ that is constant along every $K$-rational point fiber of $\varphi$ descends up to a $p^\alpha$-th power to a rational function pulled back from $Y$: its germ in $K(X)$ lies in the relative perfect closure of $\varphi^*(K(Y))$ inside $K(X)$, and therefore lies in $\varphi^*(K(Y))$ itself when $\mathrm{char}(K) = 0$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `AlgHom.IsFiberConstant`: predicate that an element `h : A` takes equal values at every pair of `K`-algebra homomorphisms `x, y : A →ₐ[K] K` lying in the same fiber (`x.comp f = y.comp f`) of a `K`-algebra homomorphism `f : B →ₐ[K] A`.

**Main results**

- `IntermediateField.mem_perfectClosure_iff_isNilpotent_tmul_sub`, `IntermediateField.mem_perfectClosure_iff_exists_pos_tmul_sub_pow_eq_zero`, `IntermediateField.perfectClosure_eq_bot_of_charZero`, `IntermediateField.mem_perfectClosure_iff_mem_range_algebraMap`, `IntermediateField.mem_range_algebraMap_iff_isNilpotent_tmul_sub`, `IntermediateField.mem_range_algebraMap_iff_exists_pos_tmul_sub_pow_eq_zero`: nilpotent tensor-difference characterization of the relative perfect closure (and field membership in characteristic zero).
- `Algebra.FiniteType.tensorProductOver`, `AlgHom.isFiberConstant_def`, `AlgHom.isFiberConstant_iff`, `AlgHom.isFiberConstant_zero`, `AlgHom.isFiberConstant_one`, `AlgHom.isFiberConstant_algebraMap`, `AlgHom.isFiberConstant_apply`, `AlgHom.IsFiberConstant.add`, `AlgHom.IsFiberConstant.mul`, `AlgHom.IsFiberConstant.pow`, `AlgHom.IsFiberConstant.smul`, `AlgHom.IsFiberConstant.neg`, `AlgHom.isFiberConstant_neg_iff`, `AlgHom.IsFiberConstant.sub`, `AlgHom.isFiberConstant_pow_expChar_pow_iff`: algebraic stability and Frobenius invariance of pointwise fiber constancy.
- `AlgHom.isFiberConstant_toAlgHom_iff_isNilpotent_tmul_sub`, `AlgHom.isFiberConstant_iff_isNilpotent_tmul_sub`, `AlgHom.mem_perfectClosure_fractionRing_of_isFiberConstant`, `AlgHom.mem_range_fractionRing_of_isFiberConstant`, `AlgHom.exists_mul_pow_expChar_pow_eq_of_isFiberConstant`, `AlgHom.exists_mul_eq_of_isFiberConstant`: Nullstellensatz tensor-difference equivalence and domain-level purely inseparable / characteristic-zero rational descent.
- `MvPolynomial.exists_aeval_mul_pow_expChar_pow_eq_of_eval_eq_on_fibers`, `MvPolynomial.exists_aeval_mul_eq_of_eval_eq_on_fibers`, `SymmetricAlgebra.exists_aeval_mul_pow_expChar_pow_eq_of_lift_dualEval_eq`, `SymmetricAlgebra.exists_aeval_mul_eq_of_lift_dualEval_eq`: polynomial-map and dual symmetric-algebra specializations.
- `AlgebraicGeometry.Scheme.germToFunctionField_mem_perfectClosure_of_appTop_eq`, `AlgebraicGeometry.Scheme.germToFunctionField_mem_range_of_appTop_eq`: dominant morphism descent on `IsAffineVarietyOver`.
- `AlgHom.isFiberConstant_X_zero_algClosure_rat`, `AlgHom.exists_mul_eq_X_zero_algClosure_rat`, `AlgHom.not_isFiberConstant_X_one_algClosure_rat`, `AlgHom.inseparable_frobenius_sharpness_algClosure_zmod_two`, `AlgHom.nonAlgClosed_cube_sharpness_rat`: positive and sharpness witnesses.

**Sources**: [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*


### Zariski Continuity of Rational Maps, Constructible Density, and Fiber Dimension

`PaperLib.AlgebraicGeometry.Variety.FiberDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/FiberDimension.lean) · 13 public theorems · 1 definitions · 1,335 lines

This module develops classical affine Zariski continuity for regular rational maps, exact topological Krull dimension of nonempty Zariski-open and dense constructible subsets, and the theorem on dimension of fibers for polynomial maps on basic open subsets:

1. **Zariski continuity of rational maps and matrix inversion**: clearing denominators on zero loci shows that any rational map `x ↦ (P(x) / Q(x))` with nonvanishing denominators on `S` is continuous for the subspace Zariski topology; in particular, matrix inversion on `GL_n(K)` is Zariski continuous via Cramer's rule.
2. **Exact Zariski dimension of opens and density characterization**: over an infinite field `K` with `[Finite σ]`, every nonempty Zariski-open subset has dimension `Nat.card σ`, non-dense subsets have strictly smaller coordinate-ring and subspace dimension, and a Zariski-constructible subset has dimension `Nat.card σ` if and only if it is Zariski dense.
3. **Fiber dimension theorem for polynomial maps on basic open sets**: for a polynomial map `f(x) = (P_j(x))` on a nonempty basic open set `U = {x | h(x) ≠ 0}` (`h ≠ 0`), there exists a polynomial `g ∉ vanishingIdeal K (f '' U)` such that for every `y ∈ f '' U` with `g(y) ≠ 0`, `dim (f⁻¹(y) ∩ U) + dim (K[Y] / vanishingIdeal K (f '' U)) ≤ Nat.card σ`. Consequently, a uniform fiber dimension lower bound `c` yields `dim (image) + c ≤ Nat.card σ`.
4. **Coordinate projection example on `ℚ`**: the projection `(x₀, x₁) ↦ x₀` on `Fin 2 → ℚ` has 1-dimensional fibers and image dimension `1`, attaining equality `1 + 1 = 2`.

**Main declarations**

- `AlgebraicGeometry.continuous_rationalMap_affineZariski`, `AlgebraicGeometry.continuous_matrixInv_affineZariski`: Zariski continuity of regular rational maps and matrix inversion.
- `AlgebraicGeometry.topologicalKrullDim_affineZariski_open_eq`, `AlgebraicGeometry.ringKrullDim_quotient_lt_of_not_dense`, `AlgebraicGeometry.topologicalKrullDim_lt_of_not_dense`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_lt_of_not_dense`, `AlgebraicGeometry.topologicalKrullDim_eq_natCard_iff_dense_of_isConstructible`: Zariski dimension of nonempty opens, non-density dimension drop, and constructible density characterization.
- `AlgebraicGeometry.exists_poly_notMem_vanishingIdeal_forall_topologicalKrullDim_fiber_le`, `AlgebraicGeometry.ringKrullDim_quotient_image_poly_basicOpen_add_le_of_fiber_ge`, `AlgebraicGeometry.topologicalKrullDim_image_poly_basicOpen_add_le_of_fiber_ge`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_image_poly_basicOpen_add_le_of_fiber_ge`: fiber dimension theorem and uniform fiber-bound corollaries.
- `AlgebraicGeometry.topologicalKrullDim_fiber_proj_finTwo_rat`, `AlgebraicGeometry.topologicalKrullDim_image_proj_finTwo_rat`: fiber and image dimension computation for the coordinate projection on `Fin 2 → ℚ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*


### Algebraic Elimination and Generic Fiber Cardinality for Dominant Projections

`PaperLib.AlgebraicGeometry.Variety.GenericFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/GenericFiber.lean) · 3 public theorems · 0 definitions · 853 lines

Building on `PaperLib.AlgebraicGeometry.Variety.ProjectionDegree`, this module proves algebraic elimination and generic `m`-to-`1` fiber cardinality for dominant coordinate projections of irreducible affine varieties over algebraically closed fields of characteristic `0`:

1. **Hypersurface dimension drop**: the zero locus of any nonzero polynomial `D` in `MvPolynomial (Fin d) K` over an algebraically closed field `K` has topological Zariski Krull dimension strictly less than `d`.
2. **Separable primitive-element fiber parametrization**: for a `d`-dimensional Zariski-closed irreducible variety `V ⊆ Fin n → K` over an algebraically closed field `K` of characteristic `0` and a dominant projection `κ : Fin d → Fin n`, there exists a nonzero discriminant polynomial `D_all` in `MvPolynomial (Fin d) K`, a separable elimination polynomial `M` of degree `affineProjDegree V κ`, rational reconstruction polynomials `H j / D_den`, a separating linear form/coordinate `P₀`, and coordinate minimal polynomials `Q_alg j`, parametrizing every fiber above `D_all w ≠ 0`.
3. **Generic `m`-to-`1` fiber cardinality**: outside the proper Zariski-closed subset `W = zeroLocus K {D_all}` (`topologicalKrullDim W < d`), every fiber `{x ∈ V | x ∘ κ = w}` is finite of exact cardinality `affineProjDegree V κ`.

**Main declarations**

- `AlgebraicGeometry.topologicalKrullDim_zeroLocus_singleton_lt`: strict dimension bound `< d` for the zero locus of any nonzero `D : MvPolynomial (Fin d) K`.
- `AlgebraicGeometry.exists_separable_fiber_parametrization`: primitive-element algebraic elimination parametrization of generic fibers above `D_all w ≠ 0`.
- `AlgebraicGeometry.exists_zariskiClosed_card_fiber_eq_affineProjDegree`: generic `m`-to-`1` fiber cardinality outside a proper Zariski-closed locus `W` (`topologicalKrullDim W < d`).

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*


### Generic Sequences, Countable-Subfield Descent, and Unbounded Height Sequences

`PaperLib.AlgebraicGeometry.Variety.GenericSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/GenericSequence.lean) · 23 public theorems · 3 definitions · 1,215 lines

This module develops the topological and classical affine-algebraic theory of generic sequences: sequences in a topological space (or a closed irreducible subset) that visit every proper closed subset only finitely many times.

**Main declarations**

- `Topology.IsGenericSequence`, `Topology.IsGenericSequenceIn`: generic sequences in a topological space `X` and in a subset `S ⊆ X`, with `@[simp]`/`_def`/`_iff` API lemmas `Topology.isGenericSequence_def`, `Topology.isGenericSequenceIn_def`, `Topology.isGenericSequence_iff_isGenericSequenceIn_univ`, `Topology.isGenericSequence_iff_forall_strictMono_dense`, `Topology.isGenericSequenceIn_iff_forall_strictMono_closure_eq`, `Topology.isGenericSequenceIn_iff_subtype`, `Topology.IsGenericSequence.comp_strictMono`, `Topology.IsGenericSequenceIn.comp_strictMono`.
- `Topology.eventually_of_forall_strictMono_exists_strictMono`, `Topology.tendsto_of_forall_strictMono_exists_strictMono`: the subsequence principle for eventually-holding predicates and filter convergence of sequences indexed by `ℕ`.
- `Topology.exists_strictMono_isGenericSequence_of_countable_closed`, `Topology.exists_strictMono_isGenericSequenceIn_of_countable_closed`: extraction of a generic subsequence from any dense sequence in an irreducible `T₁` space (or closed irreducible subset) having countably many closed subsets.
- `MvPolynomial.vanishingIdeal_image_algebraMap_eq_map_vanishingIdeal`, `MvPolynomial.vanishingIdeal_image_algebraMap_eq_of_vanishingIdeal_eq`: linear-algebraic base-change invariance of vanishing ideals under arbitrary field extensions `K / k`.
- `AlgebraicGeometry.noetherianSpace_affineZariski`, `AlgebraicGeometry.topologicalKrullDim_affineZariski_le`, `AlgebraicGeometry.topologicalKrullDim_affineZariski_lt_top`, `AlgebraicGeometry.exists_strictMono_isGenericSequenceIn_affineZariski`: Noetherianity, finite Krull dimension, and countable-subfield descent yielding generic subsequences of Zariski-dense sequences in arbitrary irreducible affine Zariski-closed subsets over any field `K`.
- `Topology.topologicalKrullDim_lt_top_iff_exists_bound_length`, `Topology.exists_isGenericSequence_tendsto_atTop`: existence of a generic sequence along which a real-valued function unbounded above on every nonempty open set tends to `+∞`, in any Noetherian irreducible space of finite topological Krull dimension satisfying hereditary generic subsequence extraction.
- `AlgebraicGeometry.exists_isGenericSequenceIn_affineZariski_tendsto_atTop`: specialization to arbitrary irreducible Zariski-closed subsets `V ⊆ σ → K` over any field `K` and finite coordinate type `σ`.
- Positive and negative witnesses on `Fin 1 → ℝ` (`AlgebraicGeometry.isGenericSequence_natCast_finOne`, `AlgebraicGeometry.not_isGenericSequence_const_finOne`).

**Sources**: [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*


### Geometrically Integral Varieties, Weil Regularity, Scalar Extensions, and Fiber Products

`PaperLib.AlgebraicGeometry.Variety.GeometricallyIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/GeometricallyIntegral.lean) · 49 public theorems · 10 definitions · 1,003 lines

Over a non-algebraically closed ground field `K`, an integral `K`-variety `X` can fail to remain integral after extending scalars along `L / K` because `X.functionField` contains nontrivial algebraic constants over `K` or fails to be geometrically reduced over `K`. Bridging Layer 3 Weil regular field extensions (`Algebra.IsRegularExtension` in `PaperLib.FieldTheory.Separable.Regular`), this module formalizes geometrically integral varieties (`AlgebraicGeometry.Scheme.IsGeometricallyIntegralVarietyOver`), scalar extensions (`scalarExtend`), fiber products (`prodOverField`), the four-way Weil regularity equivalence, perfect/smooth/section criteria, constant global sections on proper geometrically integral varieties, base-change and product permanence with dimension invariance and additivity, and `[Nontrivial]` obstruction models.

**Main declarations**

- `Scheme.IsGeometricallyIntegralVarietyOver`, `Scheme.scalarExtend`, `Scheme.prodOverField`, `Scheme.prodOverFieldSymmIso`, `Scheme.prodOverFieldLift`: geometrically integral varieties, scalar extensions, and fiber products over `K`.
- `Scheme.tfae_geometricallyIntegral_of_isIntegral`, `Scheme.tfae_isGeometricallyIntegralVarietyOver`, `Scheme.isGeometricallyIntegralVarietyOver_iff_isRegularExtension`, `Scheme.isGeometricallyIntegralVarietyOver_iff_of_perfectField`, `Scheme.IsVarietyOver.isGeometricallyIntegralVarietyOver_of_isAlgClosed`, `Scheme.isGeometricallyIntegralVarietyOver_iff_geometricallyConnected`, `Scheme.IsSmoothVarietyOver.isGeometricallyIntegralVarietyOver_of_section`, `Scheme.bijective_baseRingToGlobalSections_of_isProperVarietyOver`: Weil regularity criteria.
- `Scheme.instIsGeometricallyIntegralVarietyOverScalarExtend`, `Scheme.varietyDim_scalarExtend`, `Scheme.instIsVarietyOverProdOverFieldLeft`, `Scheme.varietyDim_prodOverField`, `Scheme.instIsGeometricallyIntegralVarietyOverProdOverField`: base change and fiber products.
- `Scheme.gaussianRatExt`, `Scheme.not_isGeometricallyIntegralVarietyOver_spec_gaussianRatExt`, `Scheme.insepExt`, `Scheme.not_geometricallyReduced_spec_insepExt`, `Scheme.not_isGeometricallyIntegralVarietyOver_spec_insepExt`: obstruction witnesses.

**Sources**: [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*


### Graded Hilbert Functions, Hilbert Polynomials, and Affine Ideal Degree

`PaperLib.AlgebraicGeometry.Variety.HilbertPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/HilbertPolynomial.lean) · 19 public theorems · 3 definitions · 798 lines

Flags: 3 formalization caveats

Extends `MvPolynomial.hilbertFunction` from `PaperLib.NumberTheory.DiophantineApproximation.ProjHilbertVeronese.Hilbert` with graded exactness lemmas, Noetherian-induction rational Hilbert polynomials, top-coefficient additivity over incomparable homogeneous primes, and affine ideal dimension and degree over an arbitrary field `K`.

**Main declarations**

- `AlgebraicGeometry.hilbertFunction_eq_finrank_quotientPiece`, `AlgebraicGeometry.hilbertFunction_top`, `AlgebraicGeometry.hilbertFunction_anti`, `AlgebraicGeometry.hilbertFunction_fin_succ_bot`, `AlgebraicGeometry.hilbertFunction_inf_add_sup`, `AlgebraicGeometry.hilbertFunction_mul_exact`.
- `AlgebraicGeometry.exists_hilbertPoly_of_isHomogeneous`, `AlgebraicGeometry.idealHilbertPoly`, `AlgebraicGeometry.eventually_hilbertFunction_eq_eval_idealHilbertPoly`, `AlgebraicGeometry.eq_idealHilbertPoly_of_eventually_eval`, `AlgebraicGeometry.idealHilbertPoly_inf_add_sup`, `AlgebraicGeometry.coeff_idealHilbertPoly_biInf_prime`.
- `AlgebraicGeometry.idealDim`, `AlgebraicGeometry.idealDegree`, `AlgebraicGeometry.exists_hilbertPoly_homogenization`, `AlgebraicGeometry.one_le_idealDegree_of_isPrime`, `AlgebraicGeometry.eq_idealDegree_of_hilbertPoly`.

**Sources**: [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Affine Ideal Homogenization API, Primality, and Krull Dimension Shift

`PaperLib.AlgebraicGeometry.Variety.Homogenization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/Homogenization.lean) · 13 public theorems · 0 definitions · 670 lines

This module extends TauCeti's canonical ideal homogenization `Ideal.homogenization` from `R[X₀, …, X_{n-1}]` into the standard `ℕ`-graded polynomial ring `R[X₀, …, X_n]`:

1. **Product homogeneous components and homogenization lattice/degree properties**: `AlgebraicGeometry.homogeneousComponent_mul_eq_sum`, `AlgebraicGeometry.projHomogenize_mem_homogenization_iff`, `AlgebraicGeometry.X_notMem_homogenization`, `AlgebraicGeometry.homogenization_mono`, `AlgebraicGeometry.homogenization_strictMono`, `AlgebraicGeometry.homogenization_top`, `AlgebraicGeometry.homogenization_bot`, `AlgebraicGeometry.homogenization_sup_span_projHomogenize_le`, and `AlgebraicGeometry.homogenization_biInf`.
2. **Primality, Krull dimension shift, and principal-slice dimension drop**: `AlgebraicGeometry.isPrime_homogenization`, `AlgebraicGeometry.ringKrullDim_quotient_homogenization_eq`, `AlgebraicGeometry.ringKrullDim_quotient_eq_natCast`, and `AlgebraicGeometry.ringKrullDim_quotient_sup_span_singleton`.

**Main declarations**

- `AlgebraicGeometry.homogeneousComponent_mul_eq_sum`, `AlgebraicGeometry.projHomogenize_mem_homogenization_iff`, `AlgebraicGeometry.X_notMem_homogenization`, `AlgebraicGeometry.homogenization_mono`, `AlgebraicGeometry.homogenization_strictMono`, `AlgebraicGeometry.homogenization_top`, `AlgebraicGeometry.homogenization_bot`, `AlgebraicGeometry.homogenization_sup_span_projHomogenize_le`, `AlgebraicGeometry.homogenization_biInf`.
- `AlgebraicGeometry.isPrime_homogenization`, `AlgebraicGeometry.ringKrullDim_quotient_homogenization_eq`, `AlgebraicGeometry.ringKrullDim_quotient_eq_natCast`, `AlgebraicGeometry.ringKrullDim_quotient_sup_span_singleton`.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Constant-Rank Kernel Bundles and Poset Upper Semicontinuity

`PaperLib.AlgebraicGeometry.Variety.KernelBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/KernelBundle.lean) · 26 public theorems · 4 definitions · 963 lines

Flags: 1 formalization caveat

This module develops four interconnected tools for families of linear maps over classical affine varieties (`AlgebraicGeometry.affineZariskiTopology`):

1. **Poset upper semicontinuity and generic minima on irreducible spaces**: for `f : X → P` into a preorder (or partial order) `P`, `IsUpperSemicontinuousPoset f` requires every upper superlevel `f ⁻¹' Set.Ici p` to be closed. On an irreducible subset `U ⊆ X` whose image `f '' U` is finite, `f` attains a unique minimum value `genericMinValue f U` on a nonempty relatively open subset of `U`, and this generic minimum is antitone with respect to closure inclusion (`U ⊆ closure V → genericMinValue f V ≤ genericMinValue f U`).
2. **Matrix rank lower semicontinuity and kernel nullity upper semicontinuity**: for a matrix `P : τ₁ → τ₂ → MvPolynomial σ K` of polynomials over a field `K`, the bounded-rank locus `{x | (evalMatrix P x).rank ≤ r}` is Zariski closed (cut out by all `(r + 1) × (r + 1)` minors), the strict lower-bound locus `{x | r < (evalMatrix P x).rank}` is Zariski open, and the kernel dimension `x ↦ Module.finrank K (LinearMap.ker (evalMatrix P x).mulVecLin)` is poset upper semicontinuous in `affineZariskiTopology K σ`.
3. **Affine-space product irreducibility**: over an infinite field `K`, if `B ⊆ σ → K` is Zariski irreducible, then its cylinder `{p : σ ⊕ τ → K | p ∘ Sum.inl ∈ B}` is Zariski irreducible in `affineZariskiTopology K (σ ⊕ τ)`.
4. **Constant-rank kernel bundles and irreducibility (Le Potier, Prop. 1.7.2)**: if `evalMatrix P x` has constant rank `r` on a base `B ⊆ σ → K`, then around every `x₀ ∈ B` the incidence locus `kernelBundleSet P B = {p | p ∘ Sum.inl ∈ B ∧ evalMatrix P (p ∘ Sum.inl) *ᵥ (p ∘ Sum.inr) = 0}` admits a regular rational local trivialization on a basic open `{Δ ≠ 0}` via Cramer's rule on an invertible `r × r` minor. Consequently, over an infinite field `K`, whenever `B` is Zariski irreducible and `evalMatrix P` has constant rank on `B`, `kernelBundleSet P B` is Zariski irreducible.

**Main declarations**

- Poset upper semicontinuity: `AlgebraicGeometry.IsUpperSemicontinuousPoset`, `isUpperSemicontinuousPoset_def`, `isUpperSemicontinuousPoset_iff`, `IsUpperSemicontinuousPoset.comp_continuous`, `IsUpperSemicontinuousPoset.prodMk`, `IsUpperSemicontinuousPoset.restrict`, `exists_unique_min_of_isUpperSemicontinuousPoset`, `isOpen_inter_eq_min_of_isUpperSemicontinuousPoset`, `genericMinValue`, `genericMinValue_spec`, `genericMinValue_mem_image`, `genericMinValue_le`, `exists_mem_eq_genericMinValue`, `genericMinValue_eq_of_mem_of_le`, `genericMinValue_anti_of_subset_closure`, `genericMinValue_eq_of_closure_eq`.
- Matrix rank and nullity semicontinuity: `AlgebraicGeometry.evalMatrix`, `evalMatrix_def`, `evalMatrix_apply`, `isClosed_affineZariski_rank_le`, `isOpen_affineZariski_lt_rank`, `isUpperSemicontinuousPoset_finrank_ker`.
- Affine-space cylinder irreducibility: `AlgebraicGeometry.isIrreducible_affineZariski_sum_preimage`.
- Constant-rank kernel bundles: `AlgebraicGeometry.kernelBundleSet`, `kernelBundleSet_def`, `mem_kernelBundleSet_iff`, `exists_local_trivialization_kernelBundleSet`, `isIrreducible_affineZariski_kernelBundleSet`.
- Positive and sharpness witnesses: `isIrreducible_affineZariski_kernelBundleSet_constRank_rat`, `not_isIrreducible_affineZariski_kernelBundleSet_jumpRank_rat`.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### Vector-Space Zariski Topology and Chevalley Dominance on Principal Opens

`PaperLib.AlgebraicGeometry.Variety.ModuleZariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/ModuleZariski.lean) · 22 public theorems · 2 definitions · 742 lines

Built directly on `AlgebraicGeometry.affineZariskiTopology` and `TauCeti`'s dominant polynomial map machinery (`TauCeti.RingTheory.MvPolynomial.Dominant`), this module develops:

1. **Chevalley dominance on principal open sets** over algebraically closed fields: the image of a nonempty principal open set `{x | h(x) ≠ 0}` under a polynomial map with algebraically independent components contains a nonempty principal open set `{y | g(y) ≠ 0}`.
2. **Basis-independent Zariski topology on finite-dimensional vector spaces**: `Module.zariskiTopology K V` (as a non-instance `TopologicalSpace V`), invariance under every linear equivalence `V ≃ₗ[K] (σ → K)` for finite `σ`, Zariski continuity of linear maps, openness and nonemptiness of principal opens and finite hyperplane complements, irreducibility, density, and linear-map rigidity over infinite fields.
3. **Zariski openness of three-subspace direct-sum transversality**: for subspaces `W₀, W₁, W₂` of a finite-dimensional vector space `V`, both the locus of invertible endomorphisms `f` with `iSupIndep ![W₀, W₁, W₂.map f]` and polynomial-matrix parameter loci where `W₀, W₁, A(x)(W₂)` are independent are controlled by maximal minors.

**Main declarations**

- `AlgebraicIndependent.exists_ne_zero_setOf_eval_ne_zero_subset_image_basicOpen`: Chevalley dominance on principal open sets over an algebraically closed field.
- `LinearMap.continuous_affineZariski`: every `K`-linear map `(σ → K) →ₗ[K] (τ → K)` with finite source index `σ` is continuous for `AlgebraicGeometry.affineZariskiTopology`.
- `Module.zariskiTopology`: the basis-independent Zariski topology on a finite-dimensional `K`-vector space `V` (non-instance), accompanied by `Module.zariskiTopology_def`, `Module.isHomeomorph_zariski_of_linearEquiv`, `Module.zariskiHomeomorph`, `Module.zariskiTopology_eq_induced`, and `LinearMap.continuous_zariski`.
- `Module.isOpen_zariski_principal`, `Module.nonempty_principal_of_ne_zero`, `Module.isOpen_zariski_ker_compl`, and `Module.isOpen_zariski_biInter_ker_compl`: openness and nonemptiness of principal opens and finite hyperplane complements.
- `Module.irreducibleSpace_zariski`, `Module.nonempty_inter_of_isOpen_zariski`, `Module.dense_of_isOpen_zariski`, and `LinearMap.eq_zero_of_eqOn_zero_isOpen_zariski`: irreducibility, nonempty intersection of opens, density, and vanishing rigidity over infinite fields.
- `Module.isOpen_zariski_isUnit_and_iSupIndep_three` and `Module.exists_poly_iSupIndep_three`: Zariski openness and polynomial-minor certification of three-subspace direct-sum transversality.
- Positive and negative witnesses on `Fin 2 → ℚ` (`isOpen_zariski_coordZero_ne_zero_finTwo_rat`, `nonempty_coordZero_ne_zero_finTwo_rat`, `dense_zariski_coordZero_ne_zero_finTwo_rat`, `not_isOpen_zariski_singleton_zero_finTwo_rat`).

**Sources**: [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Troisième partie)*


### Topological Krull Dimension of Polynomial Images and Jacobian Lower Bounds

`PaperLib.AlgebraicGeometry.Variety.PolynomialImageDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/PolynomialImageDim.lean) · 19 public theorems · 0 definitions · 867 lines

This module develops dimension upper and lower bounds for subsets and polynomial images in the classical affine Zariski topology `AlgebraicGeometry.affineZariskiTopology K σ` over an arbitrary ground field `K`:

1. **Topological Krull dimension of subspaces and finite closed covers**: monotonicity of `topologicalKrullDim` along subspace inclusions and a finite-closed-cover upper bound for arbitrary topological spaces.
2. **Coordinate-ring and polynomial-image upper bounds**: any subset `Z ⊆ τ → K` has subspace Zariski dimension at most the Krull dimension of its coordinate ring `MvPolynomial τ K ⧸ MvPolynomial.vanishingIdeal K Z`. Consequently, the polynomial image `P(S)` of any Zariski-irreducible subset `S ⊆ σ → K` (and its Zariski closure) has dimension at most `Nat.card σ`, including over `Set.univ` and nonempty basic open sets `{x | h(x) ≠ 0}` over infinite fields.
3. **Exact Zariski dimension of affine space and non-density criterion**: over an infinite field `K` and finite coordinate index `σ`, `topologicalKrullDim (σ → K) = Nat.card σ`, and any subset whose Zariski closure has strictly smaller dimension is not Zariski dense.
4. **Jacobian minor lower bound**: any invertible `d × d` matrix over a field admits a column permutation making every leading `i × i` principal minor (`0 ≤ i ≤ d`) nonzero. Applying this to a `d × d` nonvanishing Jacobian minor of a polynomial map `P` at a point `v` of a Zariski-open set `U` yields a strict chain of Zariski-irreducible closed subsets of length `d` inside both `P(U)` and its Zariski closure, proving `(d : WithBot ℕ∞) ≤ topologicalKrullDim`.

**Main declarations**

- `AlgebraicGeometry.topologicalKrullDim_subspace_mono`, `AlgebraicGeometry.topologicalKrullDim_iUnion_le`: subspace monotonicity and finite closed-cover upper bound for `topologicalKrullDim`.
- `AlgebraicGeometry.topologicalKrullDim_subspace_le_ringKrullDim_quotient`, `AlgebraicGeometry.ringKrullDim_quotient_vanishingIdeal_image_poly_le`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_image_poly_le`, `AlgebraicGeometry.topologicalKrullDim_image_poly_le`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_range_poly_le`, `AlgebraicGeometry.topologicalKrullDim_range_poly_le`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_image_poly_basicOpen_le`, `AlgebraicGeometry.topologicalKrullDim_image_poly_basicOpen_le`: coordinate-ring and polynomial-image upper bounds.
- `AlgebraicGeometry.isOpen_affineZariski_basicOpen`, `AlgebraicGeometry.topologicalKrullDim_affineZariski_eq`, `AlgebraicGeometry.not_dense_affineZariski_of_topologicalKrullDim_zariskiClosure_lt`: basic-open Zariski openness, exact affine dimension, and non-density criterion.
- `Matrix.exists_perm_forall_leading_det_ne_zero`, `AlgebraicGeometry.le_topologicalKrullDim_image_poly_of_det_submatrix_ne_zero`, `AlgebraicGeometry.le_topologicalKrullDim_zariskiClosure_image_poly_of_det_submatrix_ne_zero`: column-permutation leading-minor theorem and Jacobian minor dimension lower bounds.
- Positive and negative witnesses on `Fin 2 → ℚ` (`AlgebraicGeometry.topologicalKrullDim_image_line_finTwo_rat`, `AlgebraicGeometry.not_dense_affineZariski_image_line_finTwo_rat`, `AlgebraicGeometry.topologicalKrullDim_image_shear_basicOpen_finTwo_rat`).

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*


### Polynomial Implicitization and Dimension-Drop Vanishing Ideals

`PaperLib.AlgebraicGeometry.Variety.PolynomialImplicitization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/PolynomialImplicitization.lean) · 7 public theorems · 1 definitions · 179 lines

This module proves the algebraic polynomial implicitization theorem over an arbitrary field `K` and derives its geometric consequences for polynomial maps `K^τ → K^σ` when `|τ| < |σ|`, under standard Lean axioms:

1. **Algebraic relation for low-dimensional parametrizations** (`MvPolynomial.exists_nonzero_aeval_eq_zero_of_card_lt`): any polynomial map `f : σ → MvPolynomial τ K` with `Fintype.card τ < Fintype.card σ` admits a nonzero annihilating polynomial `F ∈ MvPolynomial σ K` satisfying `MvPolynomial.aeval f F = 0`, proved by comparing transcendence degrees via `MvPolynomial.trdeg_of_isDomain` and `AlgebraicIndependent.lift_cardinalMk_le_trdeg`.
2. **Proper hypersurface containment over infinite fields** (`MvPolynomial.range_polyMapEval_subset_zeroLocus`): when `K` is infinite, the image of `MvPolynomial.polyMapEval f : (τ → K) → (σ → K)` is contained in the zero locus of a nonzero polynomial `F` that does not vanish identically on `σ → K`.
3. **Nontriviality of the vanishing ideal** (`MvPolynomial.vanishingIdeal_range_polyMapEval_ne_bot`): over an arbitrary field `K`, the vanishing ideal of `Set.range (MvPolynomial.polyMapEval f)` is nonzero whenever `Fintype.card τ < Fintype.card σ`.
4. **Sharpness for equal dimensions** (`MvPolynomial.vanishingIdeal_range_polyMapEval_X_eq_bot`): over an infinite field `K`, the identity polynomial map on `σ → K` has trivial vanishing ideal `⊥`, showing that the strict inequality `Fintype.card τ < Fintype.card σ` is necessary.

**Main declarations**

- `MvPolynomial.exists_nonzero_aeval_eq_zero_of_card_lt`
- `MvPolynomial.range_polyMapEval_subset_zeroLocus`
- `MvPolynomial.vanishingIdeal_range_polyMapEval_ne_bot`
- `MvPolynomial.vanishingIdeal_range_polyMapEval_X_eq_bot`

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Dominant Coordinate Projections and Generic Fiber Degree for Affine Varieties

`PaperLib.AlgebraicGeometry.Variety.ProjectionDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/ProjectionDegree.lean) · 8 public theorems · 2 definitions · 587 lines

For an irreducible Zariski-closed affine variety `V ⊆ Fin n → K` over an algebraically closed field `K`, this module establishes existence of dominant `d`-coordinate projections and defines their generic fiber degree under standard Lean axioms:

1. **Exact coordinate-ring Krull dimension and dominant coordinate projections**: over any algebraically closed field `K`, a Zariski-closed subset `V ⊆ σ → K` has subspace Zariski Krull dimension equal to `ringKrullDim (MvPolynomial σ K ⧸ MvPolynomial.vanishingIdeal K V)`. When `V ⊆ Fin n → K` is also Zariski-irreducible of dimension `d`, selecting a transcendence basis among the coordinate functions yields an injective map `κ : Fin d → Fin n` whose coordinate projection `x ↦ (x ∘ κ)` is Zariski-dominant (`zariskiClosure = Set.univ`).
2. **Coordinate projection pullback and generic fiber degree**: the pullback `affineProjPullback V κ` embeds `MvPolynomial (Fin d) K` into the coordinate domain of `V` and induces a finite field extension of fraction fields of positive degree `m = affineProjDegree V κ`.

**Main declarations**

- `AlgebraicGeometry.topologicalKrullDim_subspace_eq_ringKrullDim_quotient`: exact equality between Zariski subspace Krull dimension and coordinate-ring Krull dimension over algebraically closed fields.
- `AlgebraicGeometry.exists_injective_zariskiClosure_image_proj_eq_univ`: existence of a dominant `d`-coordinate projection `κ : Fin d → Fin n` for a `d`-dimensional Zariski-closed irreducible affine variety.
- `AlgebraicGeometry.affineProjPullback`, `AlgebraicGeometry.affineProjPullback_def`, `AlgebraicGeometry.affineProjPullback_X`, `AlgebraicGeometry.affineProjPullback_injective_iff`: coordinate projection pullback `K`-algebra homomorphism.
- `AlgebraicGeometry.affineProjDegree`, `AlgebraicGeometry.affineProjDegree_eq_finrank_fractionRing`, `AlgebraicGeometry.finiteDimensional_fractionRing_of_dominant`, `AlgebraicGeometry.affineProjDegree_pos`: generic fiber degree, finiteness of the fraction-field extension, and strict positivity for dominant projections.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*


### Projective and Quasi-Projective Varieties, Projective Spaces, and Product Rigidity

`PaperLib.AlgebraicGeometry.Variety.ProjectiveRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/ProjectiveRigidity.lean) · 41 public theorems · 3 definitions · 1,022 lines

Over an arbitrary ground field `K`, this module connects the algebraic variety hierarchy to module-theoretic projective spectra `Proj (Sym_K M)`, quasi-projective schematic closures and quasi-affine embeddings, scalar-extension stability along field extensions `L / K`, exact smoothness and dimension formulas on `Proj (Sym_K M)`, one-dimensional proper curves, and product rigidity and projection factorization on `X ×_K Y` and `X ×_K T`.

**Main declarations**

- `AlgebraicGeometry.Scheme.IsProjectiveVarietyOver`, `AlgebraicGeometry.Scheme.IsSmoothProjectiveVarietyOver`, `AlgebraicGeometry.Scheme.IsQuasiProjectiveVarietyOver`: projective, smooth projective, and quasi-projective varieties over `K`, with `_iff` characterizations and hierarchy instances.
- `AlgebraicGeometry.Scheme.isProjectiveVarietyOver_iff_isIntegral_and_isProjectiveOver`, `isQuasiProjectiveVarietyOver_iff_isIntegral_quasiCompact_exists_isImmersion`, `isQuasiProjectiveVarietyOver_iff_exists_isOpenImmersion_isProjectiveVarietyOver`, `isQuasiProjectiveVarietyOver_iff_exists_isOpenImmersion_of_isIntegral`, `AlgebraicGeometry.Scheme.IsQuasiAffineVarietyOver.toIsQuasiProjectiveVarietyOver`: characterizations, schematic-closure equivalence, and quasi-affine projective embeddings.
- `AlgebraicGeometry.Scheme.isProjectiveVarietyOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isSmoothProjectiveVarietyOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isQuasiProjectiveVarietyOver_iff_of_iso`, `AlgebraicGeometry.Scheme.IsQuasiProjectiveVarietyOver.of_isOpenImmersion`, `AlgebraicGeometry.Scheme.IsProjectiveVarietyOver.of_isClosedImmersion`, `AlgebraicGeometry.Scheme.IsQuasiProjectiveVarietyOver.of_isClosedImmersion`, `AlgebraicGeometry.Scheme.instIsProjectiveVarietyOverScalarExtend`, `AlgebraicGeometry.Scheme.instIsSmoothProjectiveVarietyOverScalarExtend`, `AlgebraicGeometry.Scheme.instIsQuasiProjectiveVarietyOverScalarExtend`: isomorphism invariance, subvariety permanence, and scalar-extension stability.
- `TauCeti.SymmetricAlgebra.smoothOfRelativeDimension_proj`, `TauCeti.SymmetricAlgebra.geometricallyIntegral_proj`, `TauCeti.SymmetricAlgebra.instIsSmoothProjectiveVarietyOverProj`, `TauCeti.SymmetricAlgebra.instIsGeometricallyIntegralVarietyOverProj`, `TauCeti.SymmetricAlgebra.varietyDim_proj_add_one`, `TauCeti.SymmetricAlgebra.varietyDim_proj`, `TauCeti.SymmetricAlgebra.isAffine_proj_iff_finrank_eq_one`, `TauCeti.SymmetricAlgebra.isQuasiAffine_proj_iff_finrank_eq_one`: smoothness, geometric integrality, exact dimension, and affine collapse on `Proj (Sym_K M)`.
- `AlgebraicGeometry.Scheme.isProperVarietyOver_and_varietyDim_eq_one_iff_isCurveOver`, `AlgebraicGeometry.Scheme.eq_snd_comp_lift_comp_of_slice`, `AlgebraicGeometry.Scheme.existsUnique_snd_comp_eq_of_slice`, `AlgebraicGeometry.Scheme.isIso_pullbackSnd_app`, `AlgebraicGeometry.Scheme.exists_pullbackSnd_comp_eq_iff_factorsThrough`, `AlgebraicGeometry.Scheme.existsUnique_pullbackSnd_comp_eq_of_isQuasiAffine`, `AlgebraicGeometry.Scheme.existsUnique_pullbackSnd_comp_eq_over_of_isQuasiAffine`, `AlgebraicGeometry.Scheme.not_exists_pullbackSnd_comp_eq_fst_spec_polynomial`: curve bridge, pointed Mumford rigidity, universal quotient descent along `pr₂`, unpointed quasi-affine projection factorization, and `[Nontrivial]` affine-line sharpness witness.

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57956-1), *Basic Algebraic Geometry 2: Schemes and Complex Manifolds*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*


### Classical Projective Zariski Topology, Nullstellensatz, and Binomial Irreducibility

`PaperLib.AlgebraicGeometry.Variety.ProjectiveZariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/ProjectiveZariski.lean) · 54 public theorems · 4 definitions · 1,432 lines

Built directly on `Projectivization.affineCone`, `Projectivization.projZariskiClosure`, `Projectivization.projDim`, `Projectivization.zeroLocus`, `MvPolynomial.hypersurfaceLocus`, and `AlgebraicGeometry.affineZariskiTopology`, this module defines the projective vanishing ideal `Projectivization.projVanishingIdeal` and the non-instance classical projective Zariski topology `Projectivization.projZariskiTopology` on `ℙ K (ι → K)`, proves the homogeneous projective Nullstellensatz, characterizes irreducible projective hypersurfaces algebraically and via `Projectivization.projDim`, and establishes an exact irreducibility criterion for homogeneous binomials.

**Main declarations**

- **Projective vanishing ideal and cone–locus identities**: `Projectivization.projVanishingIdeal`, `projVanishingIdeal_def`, `mem_projVanishingIdeal_iff`, `projVanishingIdeal_anti_mono`, `projVanishingIdeal_projZariskiClosure`, `projVanishingIdeal_union`, `projVanishingIdeal_iUnion`, `projVanishingIdeal_empty`, `projVanishingIdeal_univ`, `homogeneousComponent_mem_projVanishingIdeal`, `affineCone_zeroLocus_of_isHomogeneous`, `affineCone_hypersurfaceLocus`, `projZariskiClosure_zeroLocus`, `projZariskiClosure_hypersurfaceLocus`, `projZariskiClosure_union`, `projZariskiClosure_biUnion_finset`, `projZariskiClosure_univ`, `projZariskiClosure_singleton`.
- **Classical projective Zariski topology and irreducibility**: `Projectivization.projZariskiTopology`, `isClosed_projZariski_iff`, `isClosed_projZariski_iff_isClosed_affineCone`, `isClosed_projZariski_zeroLocus`, `isClosed_projZariski_hypersurfaceLocus`, `isClosed_projZariski_singleton`, `isClosed_projZariski_projZariskiClosure`, `closure_projZariski_eq_projZariskiClosure`, `isClosed_projZariski_image_map_linearEquiv`, `isIrreducible_projZariski_iff_isPrime_projVanishingIdeal`, `isIrreducible_projZariski_iff_isIrreducible_affineCone`, `isIrreducible_projZariski_closure`, `isIrreducible_projZariski_image_map_linearEquiv`, `exists_subset_of_isIrreducible_projZariski_subset_biUnion`.
- **Projective Nullstellensatz and hypersurfaces**: `Projectivization.projVanishingIdeal_zeroLocus_eq_radical`, `projVanishingIdeal_hypersurfaceLocus_eq_span`, `hypersurfaceLocus_nonempty_of_isHomogeneous`, `isIrreducible_projZariski_hypersurfaceLocus`, `hypersurfaceLocus_subset_iff_dvd`, `hypersurfaceLocus_eq_iff_exists_C_mul`, `IsProjectiveHypersurface`, `IsIrreducibleHypersurface`, `isIrreducibleHypersurface_of_isProjectiveHypersurface_of_isIrreducible`, `eq_of_isIrreducibleHypersurface_subset_of_isIrreducible`, `isIrreducibleHypersurface_iff_projDim`.
- **Homogeneous binomial irreducibility**: `MvPolynomial.irreducible_monomial_sub_monomial`, `MvPolynomial.disjoint_and_gcd_eq_one_of_irreducible_monomial_sub_monomial`, `MvPolynomial.irreducible_monomial_sub_monomial_iff`.
- **Complex witnesses on `Fin 3`**: `Projectivization.isIrreducibleHypersurface_line_complex`, `MvPolynomial.not_irreducible_x0_sq_sub_x1_sq_complex`, `Projectivization.isIrreducibleHypersurface_quadric_binomial_complex`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*


### Numerator Jacobian and One-Dimensional Fiber Components of Complex Rational Maps

`PaperLib.AlgebraicGeometry.Variety.RationalFiberDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/RationalFiberDim.lean) · 4 public theorems · 5 definitions · 826 lines

This module establishes Steps 1 and 2 of the complex rational-fiber dimension theory:

1. **Numerator Jacobian (`MvPolynomial.rationalNumJacobiAt`)**: `(eval x den) • TauCeti.jacobiMatrixAt num x - (eval x (num i) * eval x (pderiv j den))ᵢⱼ`.
2. **Step 1 — Jacobian rank vs. coordinate-ring Krull dimension**: If `den ≠ 0` and `(rationalNumJacobiAt num den x).rank < Fintype.card σ` whenever `eval x den ≠ 0`, then the subalgebra `φ.range` of `Localization.Away den` generated by `num i / den` satisfies `ringKrullDim φ.range < Fintype.card σ` (`MvPolynomial.ringKrullDim_range_rationalMap_lt_card`).
3. **Step 2 — Positive-dimensional fiber component through `x₀`**: Under the same rank hypothesis, for every `x₀ : σ → ℂ` with `eval x₀ den ≠ 0`, there is a prime ideal `p < MvPolynomial.pointVanishingIdeal x₀` with `ringKrullDim (MvPolynomial σ ℂ ⧸ p) = 1`, `den ∉ p`, and `num i * C (eval x₀ den) - C (eval x₀ (num i)) * den ∈ p` for all `i` (`MvPolynomial.exists_isPrime_lt_pointVanishingIdeal_ringKrullDim_eq_one`).

**Main declarations**

- `MvPolynomial.rationalNumJacobiAt`, `MvPolynomial.rationalNumJacobiAt_def`, `MvPolynomial.rationalNumJacobiAt_apply`: quotient-rule numerator Jacobian matrix and its API.
- `MvPolynomial.ringKrullDim_range_rationalMap_lt_card`: Krull dimension bound on the image coordinate ring from everywhere-deficient numerator Jacobian rank.
- `MvPolynomial.exists_isPrime_lt_pointVanishingIdeal_ringKrullDim_eq_one`: existence of a 1-dimensional prime fiber component containing `x₀` and missing `den`.

**Sources**: [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Mumford 1999](https://doi.org/10.1007/b62130), *The Red Book of Varieties and Schemes*


### Dimension and Degree Bounds for Rational Map Images

`PaperLib.AlgebraicGeometry.Variety.RationalImageDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/RationalImageDegree.lean) · 11 public theorems · 5 definitions · 984 lines

Irreducibility, affine dimension upper bounds, and projective-closure degree upper bounds for the Zariski closures of single- and multi-denominator rational map images `K^d ⇢ K^n` over an infinite field `K`, together with a sharpness witness on the affine parabola `(t, t²)`, proved under standard Lean axioms.

**Main definitions**

- `AlgebraicGeometry.singleDenomRationalMap`: single-denominator rational map `x ↦ (N_i(x) / G(x))_{i < n}` from `K^d` to `K^n`.
- `AlgebraicGeometry.singleDenomDomain`: principal open regularity domain `{x ∈ K^d | G(x) ≠ 0}`.
- `AlgebraicGeometry.singleDenomPullback`: `K`-algebra pullback `K[X₀, …, X_{n-1}] →ₐ[K] Frac(K[T₀, …, T_{d-1}])` sending `X i ↦ N i / G`.

**Main results**

- `AlgebraicGeometry.nonempty_singleDenomDomain`: nonemptiness of `singleDenomDomain G` for `G ≠ 0` over an infinite field `K`.
- `AlgebraicGeometry.ker_singleDenomPullback_eq_vanishingIdeal`: the kernel of `singleDenomPullback N G` equals the vanishing ideal of the rational map image.
- `AlgebraicGeometry.isIrreducible_zariskiClosure_singleDenomRationalMap`: the Zariski closure of the image is a nonempty irreducible affine variety.
- `AlgebraicGeometry.varietyDim_zariskiClosure_singleDenomRationalMap_le`: dimension bound `varietyDim K V ≤ d`.
- `AlgebraicGeometry.varietyDegree_zariskiClosure_singleDenomRationalMap_le`: single-denominator degree bound `varietyDegree K V ≤ Δ ^ varietyDim K V`.
- `AlgebraicGeometry.singleDenom_rational_image_dim_and_degree`: combined irreducibility, dimension, and degree theorem for single-denominator rational map images.
- `AlgebraicGeometry.rational_image_dim_and_degree`: combined irreducibility, dimension, and degree theorem for multi-denominator rational map images with bound `(n * Δ) ^ varietyDim K V`.
- `AlgebraicGeometry.varietyDim_and_degree_parabola_finTwo`: sharpness witness showing the affine parabola `t ↦ (t, t²)` has dimension `1` and degree `2 = 2¹`.

**Sources**: [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Heintz 1983](https://doi.org/10.1016/0304-3975(83)90002-6), *Definability and fast quantifier elimination in algebraically closed fields*


### Rational-Map Dimension Theorem, Jacobian Matroids, and Generic Identifiability

`PaperLib.AlgebraicGeometry.Variety.RationalImageDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/RationalImageDim.lean) · 41 public theorems · 9 definitions · 1,456 lines

This module develops the Zariski dimension theory of rational maps `x ↦ (P j x / Q x)_{j ∈ τ}`, their symbolic Jacobian matroids over `FractionRing (MvPolynomial σ K)`, and the algebraic-matroid criterion for generic identifiability of model intersections:

1. **Rational evaluation and quotient-rule Jacobians**: `AlgebraicGeometry.ratEval`, `AlgebraicGeometry.ratJacobiMatrixAt`, `AlgebraicGeometry.ratFrac`, `AlgebraicGeometry.fracPDeriv`, `AlgebraicGeometry.ratSymJacobiMatrix`, `AlgebraicGeometry.ratJacobianMatroid`.
2. **Jacobian criterion for algebraic independence** (`[CharZero K]`): `AlgebraicGeometry.ratJacobianMatroid_indep_iff_algebraicIndependent`.
3. **Generic evaluation of the Jacobian matroid and rank**: `AlgebraicGeometry.ratJacobianMatroid_indep_of_ratJacobiMatrixAt_indep`, `AlgebraicGeometry.rank_ratJacobiMatrixAt_le`, `AlgebraicGeometry.exists_poly_ratJacobiMatrixAt_colMatroid_eq`.
4. **Rational-map dimension theorem** (Sullivant 2018, Thm. 16.1.7): `AlgebraicGeometry.vanishingIdeal_ratEval_image`, `AlgebraicGeometry.isIrreducible_zariskiClosure_ratEval_image`, `AlgebraicGeometry.ringKrullDim_quotient_vanishingIdeal_ratEval_image`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_ratEval_image_of_isOpen_zariski`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_ratEval_image_of_isOpen_topological`, `AlgebraicGeometry.topologicalKrullDim_zariskiClosure_ratEval_image_of_isOpen_real`.
5. **Matroid criterion for strict intersection dimension**: `AlgebraicGeometry.not_vanishingIdeal_le_iff_not_subset_of_isClosed`, `AlgebraicGeometry.topologicalKrullDim_inter_lt_of_matroid_witness`, `AlgebraicGeometry.topologicalKrullDim_inter_ratEval_lt_of_indep_not_indep`, `AlgebraicGeometry.topologicalKrullDim_inter_lt_max_of_ne`.

**Public declarations** (extracted from source; the module docstring lists none)

`ratEval`, `ratEval_def`, `ratEval_apply`, `ratEval_one`, `ratJacobiMatrixAt`, `ratJacobiMatrixAt_def`, `ratJacobiMatrixAt_apply`, `ratJacobiMatrixAt_one`, `ratFrac`, `ratFrac_def`, `ratFrac_apply`, `ratFrac_one`, `fracPDeriv`, `fracPDeriv_def`, `fracPDeriv_algebraMap`, `fracPDeriv_one`, `fracPDeriv_div`, `fracPDeriv_ratFrac`, `ratSymJacobiMatrix`, `ratSymJacobiMatrix_def`, `ratSymJacobiMatrix_apply`, `ratSymJacobiMatrix_one`, `ratJacobianMatroid`, `ratJacobianMatroid_def`, `ratJacobianMatroid_ground`, `ratJacobianMatroid_indep_iff`, `derivation_eq_sum_fracPDeriv`, `ratJacobianMatroid_indep_iff_algebraicIndependent`, `ratJacobianMatroid_indep_of_ratJacobiMatrixAt_indep`, `rank_ratJacobiMatrixAt_le`, `exists_poly_ratJacobiMatrixAt_colMatroid_eq`, `vanishingIdeal_ratEval_image`, `isIrreducible_affineZariski_ratEval_image`, `isIrreducible_zariskiClosure_ratEval_image`, `ringKrullDim_quotient_vanishingIdeal_ratEval_image`, `topologicalKrullDim_zariskiClosure_ratEval_image_of_isOpen_zariski`, `topologicalKrullDim_zariskiClosure_ratEval_image_of_isOpen_topological`, `topologicalKrullDim_zariskiClosure_ratEval_image_of_isOpen_real`, `not_vanishingIdeal_le_iff_not_subset_of_isClosed`, `topologicalKrullDim_inter_lt_of_matroid_witness` …

**Sources**: [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*


### Zariski Topology, Irreducibility, and Dimension of the Special Linear Locus

`PaperLib.AlgebraicGeometry.Variety.SpecialLinearZariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/SpecialLinearZariski.lean) · 16 public theorems · 8 definitions · 848 lines

This module establishes the classical affine Zariski geometry of the special linear locus `AlgebraicGeometry.specialLinearSet K n = {M : Fin n × Fin n → K | det M = 1}` inside affine matrix space `Fin n × Fin n → K` under standard Lean axioms:

1. **Irreducibility and primality of the shifted generic determinant polynomial**: for `n ≥ 1`, `Matrix.detPoly R n - 1` is irreducible over any commutative integral domain `R` and prime over any unique factorization domain `R`. Expanding along entry `(0, 0)` expresses `Matrix.detPoly R n - 1` as a degree-one polynomial `c * X (0, 0) + (d - 1)` over the polynomial ring in the remaining `n ^ 2 - 1` matrix variables, where `c` involves only rows `i ≥ 1` while specializing all off-diagonal row-`0` variables to `0` sends `d - 1` to `-1`.
2. **Zariski closedness and irreducibility**: over any field `K`, `specialLinearSet K n` is the zero locus of `Ideal.span {Matrix.detPoly K n - 1}` and hence Zariski closed; over an algebraically closed field `K` and `n ≥ 1`, Hilbert's Nullstellensatz together with primality of `Matrix.detPoly K n - 1` implies that `specialLinearSet K n` is Zariski irreducible.
3. **Topological Krull dimension**: over any infinite field `K` and `n ≥ 1`, multiplying the `n ^ 2 - 1` off-diagonal elementary transvections and `2 × 2` unit-determinant Cartan factors produces a polynomial map `(S → K) → (Fin n × Fin n → K)` (`S = {p | p ≠ (0, 0)}`) landing in `specialLinearSet K n` whose `(n ^ 2 - 1) × (n ^ 2 - 1)` Jacobian minor at `0` is nonsingular. Combined with the proper-closed-subset upper bound inside irreducible `n ^ 2`-dimensional affine matrix space, `specialLinearSet K n` has exact Zariski topological Krull dimension `n ^ 2 - 1`.

**Main definitions**

- `AlgebraicGeometry.specialLinearSet`: the special linear locus `{M : Fin n × Fin n → K | det M = 1}` in affine matrix space, with `AlgebraicGeometry.specialLinearSet_def` and `AlgebraicGeometry.mem_specialLinearSet_iff`.

**Main results**

- `Matrix.irreducible_detPoly_sub_one`, `Matrix.prime_detPoly_sub_one`, `Matrix.not_irreducible_detPoly_zero_sub_one`: irreducibility and primality of `Matrix.detPoly R n - 1` for `1 ≤ n`, and sharpness at `n = 0`.
- `AlgebraicGeometry.specialLinearSet_eq_zeroLocus`, `AlgebraicGeometry.isClosed_affineZariski_specialLinearSet`, `AlgebraicGeometry.isIrreducible_affineZariski_specialLinearSet`: principal zero-locus representation, Zariski closedness over arbitrary fields, and Zariski irreducibility over algebraically closed fields for `1 ≤ n`.
- `AlgebraicGeometry.le_topologicalKrullDim_specialLinearSet`, `AlgebraicGeometry.topologicalKrullDim_specialLinearSet_le`, `AlgebraicGeometry.topologicalKrullDim_specialLinearSet`: lower bound, upper bound, and exact formula `n ^ 2 - 1` for the subspace Zariski Krull dimension over infinite fields (`1 ≤ n`).
- `AlgebraicGeometry.mem_specialLinearSet_one`, `AlgebraicGeometry.not_mem_specialLinearSet_zero_of_one_le`, `AlgebraicGeometry.specialLinearSet_zero_eq_univ`, `AlgebraicGeometry.isIrreducible_affineZariski_specialLinearSet_zero`, `AlgebraicGeometry.specialLinearSet_one_eq_singleton`: non-vacuity and low-dimensional boundary witnesses.

**Sources**: [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*


### Uniform Spreading-Out Point Bounds over Prime Fields via Noether Normalization

`PaperLib.AlgebraicGeometry.Variety.SpreadingOutCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Variety/SpreadingOutCount.lean) · 8 public theorems · 2 definitions · 713 lines

This module establishes the classical spreading-out point-counting bound for systems of integer polynomial equations (and quasi-affine nonvanishing conditions) reduced modulo primes `p`: if the rational coordinate ring `ℚ[X₀, ..., X_{n-1}] / I_ℚ` has Krull dimension at most `d`, then there exists a uniform constant `C : ℕ` independent of `p` such that the number of `𝔽_p`-rational solutions is at most `C * p ^ d` for every prime `p`.

**Main declarations**

- `MvPolynomial.exists_const_card_commonZero_le_pow_of_ringKrullDim_le`: uniform `C * p ^ d` `Finset.card` bound on `𝔽_p`-solutions of an integer polynomial system whose rational quotient has Krull dimension at most `d`.
- `MvPolynomial.exists_const_natCard_commonZero_le_pow_of_ringKrullDim_le`: `Nat.card` form of the uniform `C * p ^ d` bound.
- `MvPolynomial.exists_const_card_commonZero_ne_le_pow_of_ringKrullDim_le`, `MvPolynomial.exists_const_natCard_commonZero_ne_le_pow_of_ringKrullDim_le`: quasi-affine corollaries for systems with an additional nonvanishing polynomial constraint `g ≠ 0` modeled via the Rabinowitsch relation `z * g - 1`.
- `MvPolynomial.ringKrullDim_quotient_hyperbola_le_one`, `MvPolynomial.card_commonZero_hyperbola_le`: positive witness for `X₀ * X₁ - 1 = 0` in `𝔸²`.
- `MvPolynomial.card_commonZero_x0_eq_prime`, `MvPolynomial.not_exists_const_card_commonZero_x0_le_pow_zero`: sharpness witness showing that the line `X₀ = 0` in `𝔸²` has `p` points over `𝔽_p` and cannot satisfy a `C * p ^ 0` bound.

**Sources**: [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Lang & Weil 1954](https://doi.org/10.2307/2372655), *Number of Points of Varieties in Finite Fields*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Troisième partie)*


