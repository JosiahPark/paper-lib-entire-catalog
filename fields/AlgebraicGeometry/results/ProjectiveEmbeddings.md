# Projective Embeddings

Area `PaperLib.AlgebraicGeometry.ProjectiveEmbeddings` of DeepMind's PaperLib: 12 modules, 433 public theorems, 78 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineJoin` | 46 | Affine Krull Dimension, Scale-Invariant Cones, Secant Cones, and Affine Joins |
| `FocalLocus` | 49 | Focal Loci, Characteristic Maps, and Projective-Differential Jet Calculus |
| `GenericSmoothness` | 18 | Irreducibility, Expected Secant Bounds, and Generic Smoothness |
| `LinearProjection` | 29 | Projective Joins, Higher Secant Loci, and Linear Projections |
| `RationalNormalCurve` | 51 | Rational Normal Curves, Projective General Position, and Hankel Determinantal Quadrics |
| `SecantVariety` | 85 | Projective Secant Varieties, Affine Cones, Dimension, and Terracini's Lemma |
| `Segre` | 33 | Segre Embeddings, Determinantal Zero Loci, Secant Rank Stratification, and Projective Spectra |
| `SurfaceProjection` | 34 | Projective Surface Projections, Secant Classification, and Projected Hyperplanes |
| `SymmetricEigenmap` | 33 | Symmetric Gradient-Determinant Maps and Eigenvector Characterizations |
| `Terracini` | 12 | General Terracini's Lemma and Secant Defectivity Criteria for Irreducible Varieties |
| `Veronese` | 24 | Veronese Embeddings, Veronese Subalgebras, and Projective Spectra |
| `VeryAmple` | 19 | Very Ample Line-Bundle Classes and Invertible Sheaves |

### Affine Krull Dimension, Scale-Invariant Cones, Secant Cones, and Affine Joins

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.AffineJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/AffineJoin.lean) · 46 public theorems · 5 definitions · 921 lines

This module develops an affine Krull dimension API `MvPolynomial.affineDim` for arbitrary subsets `S ⊆ (ι → K)` over any field `K` and finite coordinate type `ι`, together with scale-invariant cones, secant cones, and affine Zariski joins.

**Main declarations**

- `MvPolynomial.affineDim`, `MvPolynomial.affineDim_def`, `MvPolynomial.ringKrullDim_quotient_vanishingIdeal_eq_affineDim`, `MvPolynomial.affineDim_empty`, `MvPolynomial.affineDim_singleton`, `MvPolynomial.affineDim_zariskiClosure`, `MvPolynomial.affineDim_mono`, `MvPolynomial.affineDim_le_card`, `MvPolynomial.vanishingIdeal_ne_bot_of_affineDim_lt_card`, `MvPolynomial.affineDim_univ`: affine Krull dimension and basic properties.
- `MvPolynomial.affineDim_image_linearEquiv`, `MvPolynomial.affineDim_submodule`, `MvPolynomial.affineDim_union`, `MvPolynomial.affineDim_union_le`, `MvPolynomial.affineDim_image_poly_le`, `MvPolynomial.affineDim_image_linearMap_le`, `MvPolynomial.affineDim_prod_le`, `MvPolynomial.affineDim_add_le`, `MvPolynomial.affineDim_add_submodule_le`: invariance, union, functoriality, product, and subspace-sum dimension bounds.
- `MvPolynomial.IsScaleInvariantCone`, `MvPolynomial.isScaleInvariantCone_iff`, `MvPolynomial.IsScaleInvariantCone.zero_mem_of_nonempty`, `MvPolynomial.isScaleInvariantCone_zariskiClosure`, `MvPolynomial.isScaleInvariantCone_submodule`, `MvPolynomial.isScaleInvariantCone_union`, `MvPolynomial.isScaleInvariantCone_add`: scale-invariant cones.
- `MvPolynomial.secantCone`, `MvPolynomial.secantCone_def`, `MvPolynomial.mem_secantCone_iff`, `MvPolynomial.isScaleInvariantCone_secantCone`, `MvPolynomial.sub_subset_secantCone`, `MvPolynomial.ker_inter_secantCone_subset_zero_iff`, `MvPolynomial.injOn_iff_ker_inter_secantCone_subset_zero`: secant cones and secant criterion.
- `MvPolynomial.affineJoin`, `MvPolynomial.affineJoin_def`, `MvPolynomial.isClosed_zariskiClosure_affineJoin`, `MvPolynomial.isScaleInvariantCone_affineJoin`, `MvPolynomial.sub_subset_affineJoin`, `MvPolynomial.secantCone_subset_affineJoin`, `MvPolynomial.affineJoin_eq_zariskiClosure_add_of_isScaleInvariantCone`, `MvPolynomial.affineJoin_comm`, `MvPolynomial.affineJoin_mono`, `MvPolynomial.affineJoin_empty_left`, `MvPolynomial.affineJoin_empty_right`: affine joins.
- `MvPolynomial.affineDim_affineJoin_le_of_isScaleInvariantCone`, `MvPolynomial.affineDim_affineJoin_le`, `MvPolynomial.affineDim_secantCone_le`, `MvPolynomial.affineDim_secantCone_le_of_isScaleInvariantCone`: join and secant-cone bounds.
- `MvPolynomial.affineDim_affineJoin_coordAxes_real`, `MvPolynomial.affineDim_affineJoin_singletons_real`: sharpness and non-cone witnesses over `ℝ`.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Zak 2005](https://doi.org/10.1090/mmono/127), *Tangents and Secants of Algebraic Varieties*; [Russo 2016](https://doi.org/10.1007/978-3-319-26765-4), *On the Geometry of Some Special Projective Varieties*; [Ådlandsvik 1987](https://doi.org/10.7146/math.scand.a-12200), *Joins and higher secant varieties*


### Focal Loci, Characteristic Maps, and Projective-Differential Jet Calculus

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.FocalLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/FocalLocus.lean) · 49 public theorems · 5 definitions · 658 lines

Reusable homological, determinantal, and projective-differential foundations for focal loci of families of linear spaces over arbitrary rings and fields:

1. **Homological focal kernel equivalence (`LinearMap`)**: constructs the canonical `R`-linear equivalence `LinearMap.focalKernelEquiv : LinearMap.ker df ≃ₗ[R] LinearMap.ker χ` from a commutative ladder with exact top row `V₁ → V₂ → V₃ → 0`, left-exact bottom row `0 → W₁ → W₂ → W₃`, and bijective left vertical map `df₁ : V₁ → W₁`, deducing injectivity equivalence, finrank equality, and concrete `ℚ` witnesses.
2. **Homogeneous determinant degree (`MvPolynomial`)**: proves that the determinant of an `m × m` matrix of linear forms (or degree-`d` homogeneous polynomials) over a commutative ring `R` is homogeneous of degree `m` (resp. `m * d`), specializes to filling families of `k`-planes in `ℙʳ` (`m = r - k`), and provides nonvanishing and vanishing `ℚ` witnesses.
3. **Focal quadratic form of lines in `ℙ³` and 3rd-order jet calculus (`AlgebraicGeometry`)**: defines `lineFocalMatrix`, `lineFocalDet`, and `lineFocalPoly` using Mathlib's `dotProduct`, establishes degree and root bounds (`≤ 2`) over integral domains, proves the 3rd-order asymptotic Leibniz jet identities, double-focus multiplicity, and contact-order-3 vanishing, and gives `ℚ` witnesses.

**Main declarations**

- `LinearMap.focalKernelMap`, `LinearMap.focalKernelEquiv`, `LinearMap.injective_iff_injective_characteristic`, `LinearMap.finrank_ker_eq_finrank_ker_characteristic`, `LinearMap.exists_focalKernelEquiv_finrank_one_rat`, `LinearMap.exists_focalKernelEquiv_injective_rat`
- `MvPolynomial.isHomogeneous_det_of_degree`, `MvPolynomial.isHomogeneous_det_of_linear`, `MvPolynomial.totalDegree_det_eq_of_linear`, `MvPolynomial.isHomogeneous_focalDet_filling`, `MvPolynomial.exists_isHomogeneous_det_ne_zero_rat`, `MvPolynomial.exists_isHomogeneous_det_eq_zero_rat`
- `AlgebraicGeometry.lineFocalMatrix`, `AlgebraicGeometry.lineFocalDet`, `AlgebraicGeometry.lineFocalPoly`, `AlgebraicGeometry.eval_lineFocalPoly`, `AlgebraicGeometry.natDegree_lineFocalPoly_le_two`, `AlgebraicGeometry.card_roots_lineFocalPoly_le_two`, `AlgebraicGeometry.card_finset_isRoot_lineFocalPoly_le_two`
- `AlgebraicGeometry.dotProduct_eq_zero_of_tangency`, `AlgebraicGeometry.lineFocalDet_eq_zero_of_tangent`, `AlgebraicGeometry.isRoot_zero_lineFocalPoly_of_tangent`, `AlgebraicGeometry.asymptotic_leibniz_identities`, `AlgebraicGeometry.lineFocalDet_asymptotic`, `AlgebraicGeometry.lineFocalPoly_asymptotic`, `AlgebraicGeometry.lineFocalPoly_asymptotic_ne_zero`, `AlgebraicGeometry.rootMultiplicity_zero_lineFocalPoly_asymptotic`, `AlgebraicGeometry.lineFocalPoly_asymptotic_eq_zero_of_contact_three`, `AlgebraicGeometry.lineFocalPoly_eq_C_mul_X_sq_of_asymptotic_jets`, `AlgebraicGeometry.exists_lineFocalPoly_double_root_rat`, `AlgebraicGeometry.exists_lineFocalPoly_contact_three_zero_rat`

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Russo 2016](https://doi.org/10.1007/978-3-319-26765-4), *On the Geometry of Some Special Projective Varieties*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Chiantini & Ciliberto 2001](https://doi.org/10.1090/s0002-9947-01-02810-0), *Weakly defective varieties*; [Zak 2005](https://doi.org/10.1090/mmono/127), *Tangents and Secants of Algebraic Varieties*


### Irreducibility, Expected Secant Bounds, and Generic Smoothness

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.GenericSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/GenericSmoothness.lean) · 18 public theorems · 1 definitions · 1,390 lines

This module develops parametrization-free foundations for irreducible projective varieties `X ⊆ ℙ K (ι → K)` (modeled by `(MvPolynomial.vanishingIdeal K (affineCone X)).IsPrime`): primality of product and secant vanishing ideals, expected secant dimension upper bounds, function-field derivations, generic smoothness in characteristic zero, tangent-space dimension lower bounds, and local polynomial tangent bases.

**Main declarations**

- `MvPolynomial.isPrime_vanishingIdeal_prod`, `MvPolynomial.isPrime_vanishingIdeal_piFin`, `Projectivization.isPrime_vanishingIdeal_affineCone_secantVariety`, `Projectivization.isPrime_vanishingIdeal_affineCone_of_param`: primality of vanishing ideals of products, finite powers, higher secant varieties, and dense polynomial-cone parametrizations.
- `Projectivization.affineConeDim_secantVariety_le_mul`, `Projectivization.projDim_secantVariety_le_expectedSecantDim_of_isPrime`: arbitrary-field multiplicative cone dimension bound and expected secant dimension upper bound for irreducible projective varieties.
- `MvPolynomial.exists_generic_smooth_data`, `MvPolynomial.exists_notMem_vanishingIdeal_finrank_zariskiTangentSubspace_eq`, `MvPolynomial.ringKrullDim_le_finrank_zariskiTangentSubspace_of_isPrime`, `Projectivization.affineConeDim_le_finrank_affineTangentSpace_of_isPrime`, `MvPolynomial.exists_local_poly_tangentBasis_of_finrank_eq`: characteristic-zero generic smoothness, universal tangent dimension lower bound, and local polynomial tangent frames.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Projective Joins, Higher Secant Loci, and Linear Projections

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.LinearProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/LinearProjection.lean) · 29 public theorems · 3 definitions · 525 lines

This module develops projective join membership criteria, higher secant loci over division rings, and the fiber structure and secant avoidance criterion for linear projections of projective spaces, together with concrete positive and negative separation witnesses over `ℚ`.

**Main declarations**

- `Projectivization.Subspace.span_eq_projectivization_iSup`, `Projectivization.joinLine_eq_projectivization_sup`, `Projectivization.mem_joinLine_iff`, `Projectivization.mk_mem_joinLine_iff`, `Projectivization.mem_joinLine_iff_exists_smul_add`, `Projectivization.coe_span_singleton`, `Projectivization.coe_joinLine_self`, `Projectivization.secantSet`, `Projectivization.secantLocus`, `Projectivization.secantLocus_two`: projective spans, join membership API, secant sets, and higher `k`-secant loci over division rings.
- `Projectivization.mem_linearProjectionDomain_iff_disjoint`, `Projectivization.submodule_linearProjection`, `Projectivization.linearProjection_eq_iff`, `Projectivization.linearProjection_eq_iff_exists_units_sub_mem_ker`, `Projectivization.linearProjection_eq_iff_not_disjoint_joinLine`, `Projectivization.injOn_linearProjection_iff_disjoint_secantSet`: fiber characterizations and the secant avoidance criterion for `Projectivization.linearProjection`.
- `Projectivization.exists_nontrivial_injOn_linearProjection_rat`, `Projectivization.exists_nontrivial_not_injOn_linearProjection_rat`: concrete non-vacuity and separation witnesses over `ℚ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Zak 2005](https://doi.org/10.1090/mmono/127), *Tangents and Secants of Algebraic Varieties*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Roberts 1971](https://doi.org/10.2307/2373457), *Generic projections of algebraic varieties*


### Rational Normal Curves, Projective General Position, and Hankel Determinantal Quadrics

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.RationalNormalCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/RationalNormalCurve.lean) · 51 public theorems · 6 definitions · 956 lines

This module develops the degree-`d` rational normal curve `Projectivization.rationalNormalCurve K d : ℙ K (Fin 2 → K) → ℙ K (Fin (d + 1) → K)` over any field `K`, projective general position (`Projectivization.InCoordGeneralPosition`) in `ℙ K (Fin n → K)`, homogeneous Vandermonde general position, projective nondegeneracy, proper-subspace and hyperplane intersection bounds, secant disjointness and injective linear projection for `3 ≤ d`, and the `2 × d` Hankel quadric zero-locus theorem (including the twisted cubic at `d = 3`).

**Main declarations**

- `Projectivization.rationalNormalMonomials`, `Projectivization.rationalNormalCurve`, `Projectivization.veroneseTwoEquiv`, `Projectivization.veroneseDim_two`, `Projectivization.map_veronese_eq_rationalNormalCurve`: homogeneous binary monomials, rational normal curve map, chart formulas, injectivity, and binary Veronese coordinate-permutation bridge.
- `Projectivization.InCoordGeneralPosition`, `Projectivization.inGeneralPosition_iff_rep`, `Projectivization.inGeneralPosition_map_iff`, `Projectivization.independent_rationalNormalCurve_iff`, `Projectivization.inGeneralPosition_rationalNormalCurve_comp`, `Projectivization.inGeneralPosition_rationalNormalCurve_comp_iff`, `Projectivization.linearIndependent_rep_of_injOn_range_rationalNormalCurve`: projective general position, representative equivalence, automorphism invariance, and Vandermonde general position.
- `Projectivization.span_range_rationalNormalCurve_eq_top`, `Projectivization.finite_inter_range_rationalNormalCurve`, `Projectivization.ncard_inter_range_rationalNormalCurve_le_finrank`, `Projectivization.ncard_inter_range_rationalNormalCurve_le`, `Projectivization.disjoint_joinLine_of_mem_range_rationalNormalCurve`, `Projectivization.disjoint_joinLine_rationalNormalCurve`, `Projectivization.injOn_linearProjection_range_rationalNormalCurve`: nondegeneracy, proper subspace / hyperplane degree bounds, secant disjointness (`3 ≤ d`), and injective projection.
- `Projectivization.exists_inGeneralPosition_rat`, `Projectivization.exists_not_inGeneralPosition_rat`: concrete non-vacuity and separation witnesses in `ℙ ℚ (Fin 3 → ℚ)`.
- `MvPolynomial.hankelQuadric`, `MvPolynomial.eval_hankelQuadric`, `MvPolynomial.isHomogeneous_hankelQuadric`, `Projectivization.range_rationalNormalCurve_eq_zeroLocus_hankelQuadric`, `Projectivization.range_twistedCubic_eq_zeroLocus`: `2 × d` Hankel quadratic binomials, exact zero-locus characterization of `C_d` over every field `K` (`1 ≤ d`), and the three-quadric equations of the twisted cubic (`d = 3`).

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Projective Secant Varieties, Affine Cones, Dimension, and Terracini's Lemma

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.SecantVariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/SecantVariety.lean) · 85 public theorems · 19 definitions · 1,464 lines

This module develops affine cones, projective Zariski closures, Krull-theoretic affine cone and projective dimensions, higher projective secant varieties, affine and projective Zariski tangent spaces with `LinearEquiv` equivariance, Terracini's lemma (both supremum and Zariski-open orbit forms), expected secant dimension upper bounds, non-defectivity and Chiantini--Ciliberto defectivity criteria, and concrete non-defective and defective witnesses over `ℚ`.

**Main declarations**

- `Projectivization.affineCone`, `Projectivization.IsNondegenerate`, `Projectivization.affineCone_secantLocus_eq_range_sum`, `Projectivization.affineCone_image_map_linearEquiv`, `Projectivization.secantLocus_image_map_linearEquiv`: affine cone over a projective subset, projective nondegeneracy, `k`-fold sum description of the `k`-secant affine cone, and linear equivariance over division rings.
- `Projectivization.projZariskiClosure`, `Projectivization.affineConeDim`, `Projectivization.projDim`, `Projectivization.secantVariety`, `Projectivization.expectedSecantDim`, `Projectivization.HasExpectedSecantDim`, `Projectivization.IsSecantDefective`, `Projectivization.secantDefect`, `Projectivization.IsDefective`: projective Zariski closure, Krull-theoretic cone and projective dimensions, higher secant varieties, expected secant dimensions, and secant defectivity.
- `Projectivization.affineTangentSpace`, `Projectivization.projTangentSpace`, `Projectivization.IsSmoothPoint`, `Projectivization.rep_mem_affineTangentSpace`, `Projectivization.affineTangentSpace_image_map_linearEquiv`, `Projectivization.isSmoothPoint_image_map_linearEquiv`: affine and projective cone tangent spaces, smoothness, radial containment, and `LinearEquiv` equivariance.
- `Projectivization.paramAffineTangentSubspace`, `Projectivization.secantConeMap`, `Projectivization.terracini_affineConeDim_eq_sSup`, `Projectivization.terracini_projDim_eq_sSup`, `Projectivization.iSup_paramAffineTangentSubspace_le_affineTangentSpace`, `Projectivization.iSup_paramAffineTangentSubspace_eq_affineTangentSpace_of_isSmoothPoint`: parameterized cone tangent spaces and Terracini's lemma in characteristic zero.
- `Projectivization.projDim_secantVariety_le_expectedSecantDim`, `Projectivization.hasExpectedSecantDim_of_iSupIndep_paramAffineTangentSubspace`, `Projectivization.hasExpectedSecantDim_of_iSup_paramAffineTangentSubspace_eq_top`, `Projectivization.affineConeDim_secantVariety_le_of_forall_eval_ne_zero`, `Projectivization.affineConeDim_secantVariety_eq_of_forall_eval_ne_zero`, `Projectivization.projDim_secantVariety_eq_of_forall_eval_ne_zero`, `Projectivization.finrank_iSup_le_of_finrank_inf_ge_two`, `Projectivization.two_le_finrank_affineTangentSpace_inf_range_rnc`, `Projectivization.isSecantDefective_of_ne_zero_forall_exists_subspace_inf_ge_two`, `Projectivization.isSecantDefective_of_forall_exists_subspace_inf_ge_two`: expected secant dimension upper bound, non-defectivity criteria, Zariski-open Terracini dimension formulas, and the Chiantini--Ciliberto defectivity criterion.
- `Projectivization.hasExpectedSecantDim_rationalNormalConic_rat`, `Projectivization.isSecantDefective_veroneseSurface_rat`: concrete non-defective and defective witnesses over `ℚ`.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Zak 2005](https://doi.org/10.1090/mmono/127), *Tangents and Secants of Algebraic Varieties*; [Russo 2016](https://doi.org/10.1007/978-3-319-26765-4), *On the Geometry of Some Special Projective Varieties*; [Ådlandsvik 1987](https://doi.org/10.7146/math.scand.a-12200), *Joins and higher secant varieties*; [Dale 1984](https://doi.org/10.1112/plms/s3-49.2.329), *Terracini's lemma and the secant variety of a curve*


### Segre Embeddings, Determinantal Zero Loci, Secant Rank Stratification, and Projective Spectra

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.Segre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/Segre.lean) · 33 public theorems · 9 definitions · 702 lines

This module develops extrinsic and scheme-theoretic Segre embeddings: coordinate-free tensor and arbitrary-index coordinate Segre maps on `Projectivization` with standard affine-open slice left inverses; quadratic Segre binomials, `2 × 2` determinantal zero loci, and higher `k`-secant matrix rank stratification over arbitrary fields; and the scheme-theoretic Segre closed immersion, twisting-sheaf pullback isomorphisms, and determinantal subscheme isomorphism on `Proj` over arbitrary commutative rings.

**Main declarations**

- `Projectivization.segreTensor`, `Projectivization.segre`, `Projectivization.segreColSlice`, `Projectivization.segreRowSlice`, `Projectivization.segreTensor_injective`, `Projectivization.segre_injective`: tensor and coordinate Segre maps, slices, and injectivity.
- `MvPolynomial.segreBinomial`, `Projectivization.range_segre_eq_zeroLocus_segreBinomial`, `Projectivization.range_segre_eq_zeroLocus_determinantalIdeal`: quadratic Segre binomials and `2 × 2` determinantal zero loci.
- `Projectivization.mem_secantLocus_range_segre_iff_rank_le`, `Projectivization.mem_range_segre_iff_rank_eq_one`, `Projectivization.mem_secantSet_range_segre_iff_rank_le_two`, `Projectivization.exists_mem_and_notMem_range_segre_rat`: higher `k`-secant matrix-rank stratification and concrete separation witnesses over `ℚ`.
- `MvPolynomial.segreGradedAlgHom`, `AlgebraicGeometry.Proj.segreClosedImmersion`, `AlgebraicGeometry.Proj.segrePullbackTwistingSheafIso`, `AlgebraicGeometry.Proj.determinantalClosedImmersion`, `AlgebraicGeometry.Proj.segreDeterminantalIso`: scheme-theoretic Segre closed immersion, twisting-sheaf pullback, and determinantal subscheme isomorphism on `Proj`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Projective Surface Projections, Secant Classification, and Projected Hyperplanes

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.SurfaceProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/SurfaceProjection.lean) · 34 public theorems · 6 definitions · 1,462 lines

Reusable theory for linear projections of projective surfaces and hyperplanes over fields: general linear projections avoiding proper loci (`projDim K Z < r`), distinct projected hyperplanes through a center, surface `2`-secant dimension bounds and Severi's classification with Veronese, joint-satisfiability, and sharpness witnesses, and Zariski-open General Projection and Franchetta statements with the Steiner Roman surface sharpness witness.

**Main declarations**

- **General projection avoidance**: `Projectivization.vanishingIdeal_affineCone_ne_bot_of_projDim_lt`, `Projectivization.exists_notMem_iUnion_of_projDim_lt`, `Projectivization.exists_surjective_linearProjection_ker_eq`, `Projectivization.exists_surjective_linearProjection_avoiding_of_projDim_lt`, `Projectivization.exists_surjective_linearProjection_of_projDim_lt`.
- **Projected hyperplanes**: `Projectivization.map_ne_of_ker_le`, `Projectivization.finrank_map_add_finrank_ker`, `Projectivization.linearProjection_image_hyperplane_ne_of_ne`, `Projectivization.witness_linearProjection_image_hyperplane_rat`.
- **Surface secant dimension & Severi classification**: `Projectivization.projDim_secantVariety_surface_le_five`, `Projectivization.veroneseSurfaceChartRat`, `Projectivization.IsSecantDefectiveSurfaceInP5`, `Projectivization.veroneseSurface_secant_defective_rat`, `Projectivization.not_isSecantDefectiveSurfaceInP5_univ_rat`, `Projectivization.projZariskiClosure_range_veronese`, `Projectivization.isNondegenerate_range_veronese_three_two`, `Projectivization.isNondegenerate_image_map_linearEquiv`, `Projectivization.veronese_satisfies_severi_hypotheses`, `Projectivization.not_veronese_plane_in_P5`, `Projectivization.not_veronese_quarticCone_in_P5`, `Projectivization.severi_secant_classification`, `Projectivization.projDim_secantVariety_eq_five_of_not_veronese`.
- **General projection, Franchetta & Steiner Roman witness**: `Projectivization.GeneralProjectionHasOrdinarySingularities`, `Projectivization.exists_general_projection_ordinary_of_projDim_lt`, `Projectivization.FranchettaDoubleCurveIrreducible`, `Projectivization.steinerRomanPoly`, `Projectivization.steinerRoman_doubleCurve_reducible_rat`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Severi 1901](https://doi.org/10.1007/bf03017734), *Intorno ai punti doppi impropri di una superficie generale dello spazio a quattro dimensioni, e a' suoi punti tripli apparenti*; [Zak 2005](https://doi.org/10.1090/mmono/127), *Tangents and Secants of Algebraic Varieties*; [Roberts 1971](https://doi.org/10.2307/2373457), *Generic projections of algebraic varieties*; [Moishezon 1977](https://doi.org/10.1007/bfb0063355), *Complex Surfaces and Connected Sums of Complex Projective Planes*; [Ciliberto, Russo & Simis 2009](https://doi.org/10.1007/bf03191214), *A geometrical approach to Gordan-Noether's and Franchetta's contributions to a question posed by Hesse*; [Russo 2016](https://doi.org/10.1007/978-3-319-26765-4), *On the Geometry of Some Special Projective Varieties*


### Symmetric Gradient-Determinant Maps and Eigenvector Characterizations

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.SymmetricEigenmap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/SymmetricEigenmap.lean) · 33 public theorems · 12 definitions · 1,236 lines

This module develops the symmetric gradient-determinant map `f ↦ (x_i ∂_j f - x_j ∂_i f)_{i < j}` on multivariate polynomials, classifies its homogeneous kernel over characteristic-zero fields, characterizes symmetric tensor eigenvectors via gradient minors, and establishes unconditional non-uniqueness and sharpness witnesses in degree `2` and positive characteristic.

**Main declarations**

- **Monomial coordinates and gradient-determinant operators**: `AlgebraicGeometry.SymGradPairIdx`, `AlgebraicGeometry.HomogMonomIdx`, `AlgebraicGeometry.finite_homogMonomIdx`, `AlgebraicGeometry.nonempty_homogMonomIdx`, `AlgebraicGeometry.symPolyOfCoeffs`, `AlgebraicGeometry.coeff_symPolyOfCoeffs`, `AlgebraicGeometry.symPolyOfCoeffs_symm_apply`, `AlgebraicGeometry.isHomogeneous_symPolyOfCoeffs`, `AlgebraicGeometry.symGradDetTuple`, `AlgebraicGeometry.symGradDetTuple_def`, `AlgebraicGeometry.symGradDetTuple_apply`, `AlgebraicGeometry.symGradDetTuple_self`, `AlgebraicGeometry.symGradDetTuple_skew`, `AlgebraicGeometry.isHomogeneous_symGradDetTuple`, `AlgebraicGeometry.symGradDetLinearMap`, `AlgebraicGeometry.symGradDetLinearMap_def`, `AlgebraicGeometry.symGradDetLinearMap_apply`, `AlgebraicGeometry.symGradDetLinearMap_smul_ne_zero_iff`, `AlgebraicGeometry.symGradDetHomogLinearMap`, `AlgebraicGeometry.coe_symGradDetHomogLinearMap_apply`, `AlgebraicGeometry.sumSquaresPoly`, `AlgebraicGeometry.sumSquaresPoly_def`, `AlgebraicGeometry.isHomogeneous_sumSquaresPoly`, `AlgebraicGeometry.pderiv_sumSquaresPoly`, `AlgebraicGeometry.symGradDetLinearMap_C_mul_sumSquaresPoly_pow`, `AlgebraicGeometry.symGradDetLinearMap_sumSquaresPoly_pow`.
- **Kernel classification over characteristic-zero fields**: `AlgebraicGeometry.ker_symGradDetLinearMap_odd`, `AlgebraicGeometry.ker_symGradDetLinearMap_even`, `AlgebraicGeometry.mem_ker_symGradDetLinearMap_odd_iff`, `AlgebraicGeometry.mem_ker_symGradDetLinearMap_even_iff`.
- **Symmetric eigenvectors**: `AlgebraicGeometry.IsSymEigenvector`, `AlgebraicGeometry.isSymEigenvector_def`, `AlgebraicGeometry.isSymEigenvector_iff`, `AlgebraicGeometry.isSymEigenvector_smul_iff`, `AlgebraicGeometry.isSymEigenvector_iff_forall_symGradDetTuple_eval_eq_zero`, `AlgebraicGeometry.isSymEigenvector_iff_forall_symGradDetLinearMap_eval_eq_zero`.
- **Degree-`2`, positive-characteristic, and positive witnesses**: `AlgebraicGeometry.exists_deg_two_same_symEigenvectors_not_mem_span`, `AlgebraicGeometry.exists_symGradDetLinearMap_ker_ne_zero_charP`, `AlgebraicGeometry.exists_symGradDetLinearMap_even_ker_not_span_sumSquares_charTwo`, `AlgebraicGeometry.exists_symGradDetLinearMap_ker_odd_fin_one`, `AlgebraicGeometry.symGradDetLinearMap_witness_rat`.

**Sources**: [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Cartwright & Sturmfels 2013](https://doi.org/10.1016/j.laa.2011.05.040), *The number of eigenvalues of a tensor*; [Oeding & Ottaviani 2013](https://doi.org/10.1016/j.jsc.2012.11.005), *Eigenvectors of tensors and algorithms for Waring decomposition*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*


### General Terracini's Lemma and Secant Defectivity Criteria for Irreducible Varieties

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.Terracini` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/Terracini.lean) · 12 public theorems · 0 definitions · 1,307 lines

This module removes the polynomial-parametrization hypothesis from `PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.SecantVariety`, establishing Terracini's lemma, non-defectivity criteria, and the Chiantini--Ciliberto rational-normal-curve defectivity criterion for arbitrary nonempty irreducible projective varieties `X ⊆ ℙ K (ι → K)` in characteristic zero.

**Main declarations**

- `Projectivization.iSup_zariskiTangentSubspace_le_secantVariety`, `Projectivization.iSup_affineTangentSpace_le_secantVariety`, `Projectivization.finrank_iSup_affineTangentSpace_le_affineConeDim_secantVariety`: pointwise affine tangent inclusion and smooth-tuple dimension upper bound for higher secant varieties.
- `Projectivization.exists_notMem_vanishingIdeal_terracini`, `Projectivization.terracini_affineConeDim_eq_sSup_of_isPrime`, `Projectivization.terracini_projDim_eq_sSup_of_isPrime`: general Terracini's lemma on a nonempty Zariski-open locus of `k`-tuples and supremum formulas for affine cone and projective dimensions.
- `Projectivization.hasExpectedSecantDim_of_isPrime_of_iSupIndep`, `Projectivization.hasExpectedSecantDim_of_isPrime_of_iSup_eq_top`: non-defectivity criteria for irreducible projective varieties via independent or ambient-spanning smooth tangent spaces.
- `Projectivization.isSecantDefective_of_isPrime_of_notMem_vanishingIdeal_exists_subspace`, `Projectivization.two_le_finrank_affineTangentSpace_inf_range_rnc_of_mem`, `Projectivization.isSecantDefective_of_isPrime_rnc`: subspace-intersection and Chiantini--Ciliberto rational-normal-curve secant defectivity criteria for irreducible projective varieties.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Zak 2005](https://doi.org/10.1090/mmono/127), *Tangents and Secants of Algebraic Varieties*; [Ådlandsvik 1987](https://doi.org/10.7146/math.scand.a-12200), *Joins and higher secant varieties*; [Dale 1984](https://doi.org/10.1112/plms/s3-49.2.329), *Terracini's lemma and the secant variety of a curve*


### Veronese Embeddings, Veronese Subalgebras, and Projective Spectra

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.Veronese` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/Veronese.lean) · 24 public theorems · 10 definitions · 628 lines

This module develops extrinsic Veronese maps over arbitrary fields (cutting out the Veronese image via quadratic binomial relations and pulling back hyperplane sections to degree-`d` hypersurfaces) together with the intrinsic `ℕ`-graded theory of Veronese subalgebras `A^{(d)}`, degree-zero homogeneous localization isomorphisms `(A^{(d)})_{(f^d)} ≃ₐ[R] A_{(f)}`, the canonical Zariski homeomorphism `ProjectiveSpectrum 𝒜 ≃ₜ ProjectiveSpectrum (veroneseGrading 𝒜 d)`, and asymptotic degree-one generation and `Proj` closed immersions over commutative rings.

**Main declarations**

- `Projectivization.range_veronese_eq_zeroLocus`, `Projectivization.preimage_veronese_zeroLocus_veroneseLinearForm`: arbitrary-field Veronese quadratic binomial zero locus and hyperplane-hypersurface pullback.
- `GradedAlgebra.veroneseSubalgebra`, `GradedAlgebra.veroneseGrading`, `GradedAlgebra.veroneseGradingZeroAlgEquiv`, `GradedAlgebra.isInternal_veroneseGrading`, `GradedAlgebra.gradedAlgebraVeroneseGrading`: `d`-th Veronese subalgebras and internal rescaled `ℕ`-gradings.
- `HomogeneousLocalization.Away.veroneseToAlgHom`, `HomogeneousLocalization.Away.veroneseAlgEquiv`: canonical `R`-algebra isomorphism of degree-zero homogeneous localizations `(A^{(d)})_{(f^d)} ≃ₐ[R] A_{(f)}`.
- `ProjectiveSpectrum.veroneseGradingContract`, `ProjectiveSpectrum.veroneseGradingExpand`, `ProjectiveSpectrum.veroneseGradingHomeomorph`, `GradedAlgebra.adjoin_veroneseGrading_one_eq_top_of_grade_mul_eq_pow`, `GradedAlgebra.isClosedImmersion_proj_veroneseGrading_of_adjoin_eq_top`, `GradedAlgebra.exists_veroneseGrading_adjoin_one_and_isClosedImmersion`: Zariski homeomorphism of projective spectra and asymptotic degree-one generation / closed immersion into `Proj (Sym_R (𝒜^{(d)}_1))`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Landsberg 2011](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*


### Very Ample Line-Bundle Classes and Invertible Sheaves

`PaperLib.AlgebraicGeometry.ProjectiveEmbeddings.VeryAmple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveEmbeddings/VeryAmple.lean) · 19 public theorems · 2 definitions · 304 lines

This module defines relative very ampleness over a commutative ring `R` for line-bundle classes `TauCeti.AlgebraicGeometry.LineBundleClass` and invertible sheaves `TauCeti.AlgebraicGeometry.InvertibleSheaf`, proves the free-coordinate characterization via `Proj (Sym_R (Fin N → R))`, characterizes projective schemes over `R` by existence of a very ample line-bundle class, establishes ampleness, global generation, and closed-immersion pullback permanence (reusing `PaperLib.AlgebraicGeometry.Picard.Ample`), and exhibits concrete non-vacuity and strict separation witnesses on `ℙ¹_ℚ` and `𝔸¹_ℚ`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.LineBundleClass.IsVeryAmpleOver`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsVeryAmpleOver`, `TauCeti.AlgebraicGeometry.LineBundleClass.isVeryAmpleOver_iff_exists_fin`: relative very ample line-bundle classes and invertible sheaves over `Spec R` and their free-coordinate equivalence.
- `AlgebraicGeometry.Scheme.isProjectiveOver_iff_exists_isVeryAmpleOver`, `TauCeti.SymmetricAlgebra.isVeryAmpleOver_twistingSheaf_one`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsVeryAmpleOver.isProjectiveOver`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsVeryAmpleOver.isAmple`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsVeryAmpleOver.isAmple`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsVeryAmpleOver.isGloballyGenerated`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsVeryAmpleOver.pullback_of_isClosedImmersion`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsVeryAmpleOver.pullback_of_isClosedImmersion`: projectivity characterization, positivity, and pullback permanence.
- `TauCeti.AlgebraicGeometry.projectiveLine.isVeryAmpleOver_twistingSheaf_one`, `TauCeti.AlgebraicGeometry.projectiveLine.not_isVeryAmpleOver_one`, `TauCeti.AlgebraicGeometry.exists_isVeryAmpleOver_projectiveLine_rat`, `TauCeti.AlgebraicGeometry.not_isVeryAmpleOver_one_projectiveLine_rat`, `TauCeti.AlgebraicGeometry.not_isVeryAmpleOver_one_affineLine_rat`, `TauCeti.AlgebraicGeometry.exists_isAmple_and_isGloballyGenerated_and_not_isVeryAmpleOver_rat`: concrete non-vacuity and strict separation witnesses over `ℚ`.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*


