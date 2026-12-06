# Simplex Spline

Area `PaperLib.NumericalAnalysis.SimplexSpline` of DeepMind's PaperLib: 11 modules, 460 public theorems, 117 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BernsteinDomainPoints` | 64 | Simplicial Domain Points, Global Bernstein--Bézier Spline Coordinates, and Determining Sets |
| `BernsteinSimplex` | 79 | Simplicial Bernstein--Bézier Polynomials and Face Restriction |
| `Bivariate` | 60 | Planar Bivariate Simplex Splines via Micchelli's Recurrence |
| `CofactorCriterion` | 20 | Billera's Smoothing Cofactor Criterion and Hereditary Simplicial Complexes |
| `CrossCut` | 9 | Pure Cross-Cut Spline Spaces and Dimension Formula |
| `MacroElement` | 42 | Planar Conformal Triangulations, $C^m$ Edge Gluing, and Vertex–Edge Macro-Element Assembly |
| `PiecewiseSpline` | 53 | Piecewise Polynomial Spline Spaces on Simplicial Complexes |
| `SmoothingCofactor` | 45 | Truncated Powers, Smoothing Cofactors, and Line Syzygy-Freeness |
| `Smoothness` | 17 | Local Polynomiality and Cross-Knotline Smoothness of Bivariate Simplex Splines |
| `TriangularBezier` | 26 | Triangular Bézier Patches and Bivariate Bernstein Basis on the Standard 2-Simplex |
| `Volumetric` | 45 | Volumetric Slice Simplex Splines |

### Simplicial Domain Points, Global Bernstein--Bézier Spline Coordinates, and Determining Sets

`PaperLib.NumericalAnalysis.SimplexSpline.BernsteinDomainPoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/BernsteinDomainPoints.lean) · 64 public theorems · 16 definitions · 1,316 lines

Flags: 1 formalization caveat

Domain-point geometry and minimal determining sets for simplicial Bernstein--Bézier splines in arbitrary finite dimension under standard Lean axioms: simplicial domain points and intrinsic face coordinates (`Affine.Simplex`), complex domain points and the global spline coordinate map (`Geometry.SimplicialComplex.bernsteinSplineCoeff`), the $C^0$ isomorphism (`c0BernsteinEquiv`), and minimal determining sets (`IsMinimalDeterminingSet`).

**Main declarations**

- `Module.polyFunCompAffineLM`, `Affine.Simplex.bernsteinDomainPoint`, `Affine.Simplex.bernsteinDomainPoint_injective`, `Affine.Simplex.bernsteinDomainPoint_mem_face_iff`, `Affine.Simplex.isUnisolvent_polyFunSubmodule_bernsteinDomainPoint`, `Affine.Simplex.stdRefSimplex`, `Affine.Simplex.embedAffineMap`, `Affine.Simplex.faceBernsteinCoeff`
- `Geometry.SimplicialComplex.exists_facet_superset_of_finite`, `Geometry.SimplicialComplex.space_eq_biUnion_facets_of_finite`, `Geometry.SimplicialComplex.faceDomainPoints`, `Geometry.SimplicialComplex.domainPoints`, `Geometry.SimplicialComplex.bernsteinSplineCoeff`, `Geometry.SimplicialComplex.bernsteinSplineCoeff_injective`, `Geometry.SimplicialComplex.moduleFinite_splineSpace_of_finite`, `Geometry.SimplicialComplex.c0BernsteinEquiv`, `Geometry.SimplicialComplex.IsDeterminingSet`, `Geometry.SimplicialComplex.IsMinimalDeterminingSet`, `Geometry.SimplicialComplex.isMinimalDeterminingSet_iff_isDeterminingSet_and_card_eq_finrank`, `Geometry.SimplicialComplex.exists_isMinimalDeterminingSet`, `Geometry.SimplicialComplex.isMinimalDeterminingSet_map_affineEquiv_iff`, `Geometry.SimplicialComplex.isMinimalDeterminingSet_singleton_of_facets_eq_singleton`

**Literature-linked results**

- *theorem, exact match* — Simplicial domain points, intrinsic face coordinates, global Bernstein–Bézier spline coefficient map, C⁰ spline isomorphism, and minimal determining sets. (64 declarations; Lai & Schumaker 2007; Alfeld & Schumaker 1987)

**Sources**: [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [de Boor 1978](https://doi.org/10.1007/978-1-4612-6333-3), *A Practical Guide to Splines*; [Alfeld & Schumaker 1987](https://doi.org/10.1007/bf01890563), *The dimension of bivariate spline spaces of smoothness r for degree d ≥ 4r + 1*


### Simplicial Bernstein--Bézier Polynomials and Face Restriction

`PaperLib.NumericalAnalysis.SimplexSpline.BernsteinSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/BernsteinSimplex.lean) · 79 public theorems · 14 definitions · 960 lines

Arbitrary-dimension simplicial Bernstein--Bézier representation on a `k`-dimensional real vector space `E` equipped with `S : Affine.Simplex ℝ E k` (`Module.finrank ℝ E = k`): simplicial multi-indices and face support, affine barycentric coordinates and Bernstein polynomials, the Bernstein--Bézier basis and face-restriction characterization, permutation and affine covariance, and explicit quadratic planar triangle examples.

**Main declarations**

- `SimplexSpline.SimplexMultiIndex`, `SimplexSpline.simplexMultiIndexEquivPrincipalLattice`, `SimplexSpline.card_simplexMultiIndex`, `SimplexSpline.SimplexMultiIndex.IsSupportedOn`, `SimplexSpline.SimplexMultiIndex.supportedEquiv`, `Module.polyFunPullbackEquiv`
- `Affine.Simplex.toAffineBasis`, `Affine.Simplex.barycentricCoordAffine`, `Affine.Simplex.bernsteinPoly`, `Affine.Simplex.bernsteinBasis`, `Affine.Simplex.bernsteinCoeff`, `Affine.Simplex.eq_sum_bernsteinCoeff_mul_bernsteinPoly`, `Affine.Simplex.eqOn_zero_convexHull_image_points_iff_bernsteinCoeff_eq_zero`, `Affine.Simplex.eqOn_convexHull_image_points_iff_bernsteinCoeff_eq`, `Affine.Simplex.stdPlanarTriangle`, `Affine.Simplex.stdPlanarTriangle_edge_restriction_benchmark`

**Literature-linked results**

- *theorem, exact match* — Simplicial multi-indices and principal lattices, affine barycentric coordinates, Bernstein–Bézier polynomial basis, face-restriction characterization, affine/permutation covariance, and planar triangle benchmarks. (79 declarations; Lai & Schumaker 2007)

**Sources**: [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [de Boor 1978](https://doi.org/10.1007/978-1-4612-6333-3), *A Practical Guide to Splines*


### Planar Bivariate Simplex Splines via Micchelli's Recurrence

`PaperLib.NumericalAnalysis.SimplexSpline.Bivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/Bivariate.lean) · 60 public theorems · 17 definitions · 1,390 lines

Flags: 2 formalization caveats

Reusable Layer 3 theory of planar bivariate simplex splines $M[\boldsymbol{K}]$ and area-normalized splines $Q_A[\boldsymbol{K}] = A \cdot M[\boldsymbol{K}]$ on `EuclideanSpace ℝ (Fin 2)`: signed and unsigned triangle area, Lebesgue volume bridge, half-open triangles via parabolic perturbation $x + \varepsilon e_0 + \varepsilon^2 e_1$, the 4-point half-open signed-triangle identity, Micchelli's recurrence, $\mathfrak{S}_{d+3}$ symmetry, convex-hull support, nonnegativity, off-knotline affine covariance, knot insertion, directional derivative recurrence, and degree $0,1$ witnesses.

**Main declarations**

- Planar area & volume bridge: `SimplexSpline.signedArea`, `SimplexSpline.triArea`, `SimplexSpline.signedArea_affineMap`, `SimplexSpline.triArea_affineMap`, `SimplexSpline.triArea_eq_volume_real_convexHull`, `SimplexSpline.triArea_eq_volume_real`, `SimplexSpline.sum_signedArea_div`, `SimplexSpline.sum_signedArea_smul`.
- Half-open triangles & parabolic perturbation: `SimplexSpline.halfPlanePos`, `SimplexSpline.halfPlanePos_iff_eventually_parabolic`, `SimplexSpline.memHalfOpenTriangle`, `SimplexSpline.memHalfOpenTriangle_iff_eventually_openSimplex`, `SimplexSpline.mem_convexHull_of_memHalfOpenTriangle`, `SimplexSpline.memHalfOpenTriangle_of_pos_barycentric`.
- Base spline & 4-point identity: `SimplexSpline.baseSpline`, `SimplexSpline.four_point_halfOpenTriangle_identity`, `SimplexSpline.hasPositiveArea`.
- Bivariate & area-normalized simplex splines: `SimplexSpline.bivSpline`, `SimplexSpline.areaSpline`, `SimplexSpline.bivSpline_sum_zero`, `SimplexSpline.bivSpline_recurrence`, `SimplexSpline.areaSpline_recurrence`, `SimplexSpline.bivSpline_comp_perm`, `SimplexSpline.areaSpline_comp_perm`, `SimplexSpline.bivSpline_eq_zero_of_notMem_convexHull`, `SimplexSpline.bivSpline_nonneg`, `SimplexSpline.areaSpline_nonneg`, `SimplexSpline.bivSpline_affineEquiv`, `SimplexSpline.areaSpline_affineEquiv`, `SimplexSpline.bivSpline_knotInsertion`, `SimplexSpline.hasDerivAt_bivSpline`.
- Witnesses: `SimplexSpline.stdTriangleKnots`, `SimplexSpline.linearWitnessKnots`, `SimplexSpline.exists_degree_zero_witness`, `SimplexSpline.exists_degree_one_witness`.

**Literature-linked results**

- *theorem, exact match* — Planar bivariate simplex splines via Micchelli's (1979) recurrence, half-open triangles via parabolic perturbation, signed-triangle identity, knot symmetry, convex-hull support, nonnegativity, knot insertion, and directional derivative recurrence. (60 declarations; Micchelli 1979; Dahmen 1979; Grandine 1988; Cohen, Lyche & Riesenfeld 1987)

**Sources**: [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [de Boor 1978](https://doi.org/10.1007/978-1-4612-6333-3), *A Practical Guide to Splines*; [Micchelli 1979](https://doi.org/10.1007/978-3-0348-6289-9_14), *On a numerically efficient method for computing multivariate B-splines*; [Dahmen 1979](https://doi.org/10.1007/978-3-0348-6289-9_5), *Multivariate B-Splines — Recurrence Relations and Linear Combinations of Truncated Powers*; [Grandine 1988](https://doi.org/10.1090/s0025-5718-1988-0917827-2), *The stable evaluation of multivariate simplex splines*; [Cohen, Lyche & Riesenfeld 1987](https://doi.org/10.1007/bf01890559), *Cones and recurrence relations for simplex splines*


### Billera's Smoothing Cofactor Criterion and Hereditary Simplicial Complexes

`PaperLib.NumericalAnalysis.SimplexSpline.CofactorCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/CofactorCriterion.lean) · 20 public theorems · 7 definitions · 798 lines

This module defines hereditary geometric simplicial complexes, proves existence and scalar uniqueness of ridge-defining affine functionals, establishes unconditional necessity and Leibniz sufficiency of polynomial smoothing cofactors across interior $(k - 1)$-ridges, proves Billera's multivariate smoothing cofactor characterization of $S^r_d(\Delta)$ on finite pure hereditary complexes in every ambient dimension $k \in \mathbb{N}$, and constructs the planar bow-tie complex demonstrating sharpness when the hereditary hypothesis is omitted, under standard Lean axioms.

**Main declarations**

- `Geometry.SimplicialComplex.IsHereditary`, `Geometry.SimplicialComplex.exists_ridge_affineMap`, `Geometry.SimplicialComplex.ridge_affineMap_eq_smul_of_ker`
- `Geometry.SimplicialComplex.exists_ridge_cofactor_of_iteratedFDeriv_eq`, `Geometry.SimplicialComplex.exists_ridge_cofactor_of_mem_splineSpace`
- `Geometry.SimplicialComplex.mem_range_facetPolyLM_iff_ridge_cofactor`, `Geometry.SimplicialComplex.mem_range_facetPolyLM_iff_exists_ridge_cofactor`
- `Geometry.SimplicialComplex.bowTieComplex`, `Geometry.SimplicialComplex.not_isHereditary_bowTieComplex`, `Geometry.SimplicialComplex.bowTieComplex_cofactor_counterexample_c0`, `Geometry.SimplicialComplex.bowTieComplex_cofactor_counterexample_c1`

**Literature-linked results**

- *theorem, exact match* — Hereditary geometric simplicial complexes, ridge-defining affine functionals, Billera's (1988) multivariate smoothing cofactor characterization of S^r_d(Δ) in arbitrary dimension, and planar bow-tie non-hereditary counterexample. (20 declarations; Billera 1988; Chui & Wang 1983; Lai & Schumaker 2007)

**Sources**: [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [Billera 1988](https://doi.org/10.1090/s0002-9947-1988-0965757-9), *Homology of smooth splines: generic triangulations and a conjecture of Strang*; [Chui & Wang 1983](https://doi.org/10.1090/s0025-5718-1983-0701629-1), *On smooth multivariate spline functions*


### Pure Cross-Cut Spline Spaces and Dimension Formula

`PaperLib.NumericalAnalysis.SimplexSpline.CrossCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/CrossCut.lean) · 9 public theorems · 5 definitions · 1,273 lines

This module defines the pure cross-cut bivariate spline space `crossCutSplineSpace Ω ℓ d r` on a planar domain `Ω` cut by `L` affine lines `ℓ : Fin L → (EuclideanSpace ℝ (Fin 2) →ᵃ[ℝ] ℝ)` and constructs the truncated-power synthesis map `crossCutMap`. Under the Chui--Wang pure cross-cut hypotheses (`r < d`, `2 * d ≤ 3 * r + 1`, convex nonempty open `Ω`, pairwise linearly independent line directions, and at most 3 lines concurrent at any point of `Ω`), `crossCutMap` is a linear isomorphism `crossCutEquiv`, yielding the exact dimension formula `finrank ℝ (crossCutSplineSpace Ω ℓ d r) = (d + 2).choose 2 + L * (d - r + 1).choose 2`.

**Main declarations**

- `SimplexSpline.crossCutSplineSpace`, `SimplexSpline.mem_crossCutSplineSpace_iff`: the `ℝ`-linear subspace of `C^r` piecewise degree-`≤ d` polynomial splines on `Ω` relative to cross-cut lines.
- `SimplexSpline.crossCutMap`, `SimplexSpline.crossCutMap_def`, `SimplexSpline.crossCutMap_apply`: the truncated-power synthesis map `(p, q) ↦ p + ∑ i, q i * (ℓ i)_+^(r + 1)`.
- `SimplexSpline.crossCutMap_injective`, `SimplexSpline.crossCutMap_surjective`: injectivity and surjectivity of `crossCutMap` via smoothing cofactors and 2- and 3-line syzygy-freeness.
- `SimplexSpline.crossCutEquiv`, `SimplexSpline.crossCutEquiv_apply`, `SimplexSpline.finrank_crossCutSplineSpace`: linear equivalence and exact Chui--Wang dimension formula for pure cross-cut spline spaces.
- `SimplexSpline.exists_one_line_crossCut_witness`, `SimplexSpline.exists_three_concurrent_lines_crossCut_witness`: concrete nontrivial 1-line and 3-concurrent-line witnesses verifying exact dimensions and non-polynomial splines.

**Literature-linked results**

- *theorem, exact match* — Pure cross-cut bivariate spline spaces, truncated-power synthesis isomorphism crossCutEquiv, and the exact Chui–Wang dimension formula. (9 declarations; Chui & Wang 1983; Chui & Wang 1983; Lai & Schumaker 2007)

**Sources**: [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [Chui & Wang 1983](https://doi.org/10.1016/0022-247x(83)90014-8), *Multivariate spline spaces*; [Chui & Wang 1983](https://doi.org/10.1090/s0025-5718-1983-0701629-1), *On smooth multivariate spline functions*


### Planar Conformal Triangulations, $C^m$ Edge Gluing, and Vertex–Edge Macro-Element Assembly

`PaperLib.NumericalAnalysis.SimplexSpline.MacroElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/MacroElement.lean) · 42 public theorems · 15 definitions · 939 lines

Conformal planar triangulations (`Sym2` edges) and refinement preservation, analytic $C^m$ edge gluing, general vertex–edge Hermite macro-element assembly ($\dim = k_V |\mathcal{V}| + k_E |\mathcal{E}|$), univariate Hermite edge-determination, and `[Nontrivial]` witnesses.

**Main declarations (`namespace SimplexSpline`)**

- `triVertexSet`, `triEdgeSet`, `triVertices`, `triEdges`, `triDomain`, `IsConformalTriangulation`, `openSimplex_disjoint_of_ne`, `isCompact_triDomain`, `isClosed_triDomain`, `card_triVertexSet_eq_three`, `card_triEdgeSet_eq_three`, `refine_isConformalTriangulation`, `triDomain_refine`.
- `contDiffOn_of_iteratedFDeriv_eq_on_inter`, `contDiffOn_of_iteratedFDeriv_eq_on_edge`, `iteratedFDeriv_eq_on_edge_of_contDiffOn`.
- `localDofMap`, `globalMacroSpace`, `globalMacroEquiv`, `finrank_globalMacroSpace`, `globalMacroFunEquiv`, `finrank_globalMacroFun`, `poly_eq_zero_of_two_point_derivs`, `poly_eq_zero_of_endpoint_derivs`, `stdSquareTriangulation`, `tJunctionTriangulation`, `p1AffineSubmodule`, `finrank_p1_stdSquareTriangulation`.

**Literature-linked results**

- *theorem, exact match* — Conformal planar triangulations, refinement preservation, analytic C^m edge gluing, univariate Hermite edge determination, and vertex–edge macro-element assembly isomorphism (dim = k_V |V| + k_E |E|). (42 declarations; Lai & Schumaker 2007; Dong 1991; Alfeld & Schumaker 1987)

**Sources**: [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Dong 1991](https://doi.org/10.1007/bf02907546), *Spaces of bivariate spline functions over triangulation*; [Alfeld & Schumaker 1987](https://doi.org/10.1007/bf01890563), *The dimension of bivariate spline spaces of smoothness r for degree d ≥ 4r + 1*


### Piecewise Polynomial Spline Spaces on Simplicial Complexes

`PaperLib.NumericalAnalysis.SimplexSpline.PiecewiseSpline` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/PiecewiseSpline.lean) · 53 public theorems · 8 definitions · 813 lines

This module develops graded piecewise polynomial spline spaces $S^r_d(\Delta)$ and ungraded total spline spaces $S^r(\Delta)$ on finite pure $k$-dimensional geometric simplicial complexes $\Delta$ in any $k$-dimensional real normed space $E$ under standard Lean axioms. It proves polynomial smoothness and open-set identity on `Module.polyFunSubmodule E d`, establishes facet polynomial uniqueness, finite-dimensionality, the unconditional closed-cover pairwise jet-matching characterization, and affine covariance, and computes exact benchmark dimensions on single-facet complexes and degree-zero spaces with a shared point across facets.

**Main declarations**

- `Module.contDiff_of_mem_polyFunSubmodule`, `Module.eq_zero_of_mem_polyFunSubmodule_of_eqOn_open`, `Module.comp_affineEquiv_mem_polyFunSubmodule`, `Module.mem_polyFunSubmodule_zero_iff`: smoothness, open-set identity, affine pullback stability, and degree-zero characterization.
- `Geometry.SimplicialComplex.splineSpace`, `Geometry.SimplicialComplex.totalSplineSpace`: graded spline spaces $S^r_d(\Delta)$ and ungraded total spline spaces $S^r(\Delta)$.
- `Geometry.SimplicialComplex.facetPoly`, `Geometry.SimplicialComplex.facetPolyLM`, `Geometry.SimplicialComplex.facetPolyLM_injective`, `Geometry.SimplicialComplex.moduleFinite_splineSpace`, `Geometry.SimplicialComplex.mem_range_facetPolyLM_iff`, `Geometry.SimplicialComplex.splineSpaceAffineEquiv`, `Geometry.SimplicialComplex.totalSplineSpaceAffineEquiv`: facet polynomial extraction, finite-dimensionality, pairwise jet-matching equivalence, and affine covariance.
- `Geometry.SimplicialComplex.splineSpaceEquivOfFacetsEqSingleton`, `Geometry.SimplicialComplex.finrank_splineSpace_of_facets_eq_singleton`, `Geometry.SimplicialComplex.splineSpaceZeroEquivOfCommonPoint`, `Geometry.SimplicialComplex.finrank_splineSpace_zero_of_common_point`: single-facet polynomial isomorphism and degree-zero constant-spline dimension benchmarks.

**Literature-linked results**

- *theorem, exact match* — Graded spline spaces S^r_d(Δ) and total spline spaces S^r(Δ) on finite pure k-dimensional simplicial complexes, facet polynomial uniqueness, finite-dimensionality, pairwise jet-matching characterization, affine covariance, and single-facet/degree-0 benchmarks. (53 declarations; Lai & Schumaker 2007; Billera 1988; Dong 1991)

**Sources**: [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [de Boor 1978](https://doi.org/10.1007/978-1-4612-6333-3), *A Practical Guide to Splines*; [Billera 1988](https://doi.org/10.1090/s0002-9947-1988-0965757-9), *Homology of smooth splines: generic triangulations and a conjecture of Strang*; [Dong 1991](https://doi.org/10.1007/bf02907546), *Spaces of bivariate spline functions over triangulation*


### Truncated Powers, Smoothing Cofactors, and Line Syzygy-Freeness

`PaperLib.NumericalAnalysis.SimplexSpline.SmoothingCofactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/SmoothingCofactor.lean) · 45 public theorems · 11 definitions · 1,064 lines

This module develops the analytic and algebraic foundations of bivariate cross-cut splines: univariate truncated powers `posPow`, the finite-dimensional space `polyFun2 d` of bivariate polynomial functions on `EuclideanSpace ℝ (Fin 2)`, affine polynomial coordinate changes `affineAlgEquiv2`, the Wang--Chui--Wang smoothing cofactor theorem across a planar line, and syzygy-freeness for 2 and 3 concurrent planar lines.

**Main declarations**

- `SimplexSpline.posPow`, `SimplexSpline.hasDerivAt_posPow_succ`, `SimplexSpline.contDiff_posPow_succ`, and `SimplexSpline.contDiff_mul_posPow_affine`: univariate truncated powers `(t)_+^k`, their explicit derivatives, and global `C^r` smoothness of `x ↦ p x * posPow (r + 1) (ℓ x)`.
- `SimplexSpline.polyEval2`, `SimplexSpline.polyEval2_eq_zero_of_eq_zero_on_nonempty_open`, `SimplexSpline.polyEval2_injective`, `SimplexSpline.polyFun2`, `SimplexSpline.polyEval2Equiv`, `SimplexSpline.finrank_polyFun2`, and `SimplexSpline.contDiff_of_mem_polyFun2`: bivariate polynomial evaluation, the bivariate identity theorem on nonempty open sets, and exact dimension `(d + 2).choose 2`.
- `SimplexSpline.affineToMvPoly`, `SimplexSpline.euclidean2_basis_expand`, `SimplexSpline.affineToMvPoly_ne_zero`, `SimplexSpline.affineAlgEquiv2`, `SimplexSpline.eval_affineAlgEquiv2`, `SimplexSpline.totalDegree_affineAlgEquiv2`, `SimplexSpline.translate_affineToMvPoly`, and `SimplexSpline.totalDegree_mul_affineToMvPoly_pow`: polynomial representation of planar affine functionals and degree-preserving affine coordinate changes on `MvPolynomial (Fin 2) ℝ`.
- `SimplexSpline.dvd_pow_of_contDiffOn_piecewise_line`, `SimplexSpline.eq_zero_of_contDiffOn_piecewise_line_of_le`, and `SimplexSpline.existsUnique_cofactor_of_contDiffOn_piecewise_line`: the Wang--Chui--Wang smoothing cofactor theorem across a line `ℓ = 0`.
- `SimplexSpline.eq_zero_of_mul_add_one_pow_middle_zero`, `SimplexSpline.linearIndependent_pair_iff_det_ne_zero`, `SimplexSpline.syzygy_free_two_lines`, `SimplexSpline.syzygy_free_three_lines`, `SimplexSpline.syzygy_free_concurrent_two`, and `SimplexSpline.syzygy_free_concurrent_three`: 2-line (`d ≤ 2 * r + 1`) and 3-line (`0 < r`, `2 * d ≤ 3 * r + 1`) syzygy-freeness for concurrent planar lines.
- `SimplexSpline.posPow_two_witness`, `SimplexSpline.smoothing_cofactor_witness`, and `SimplexSpline.syzygy_two_lines_sharpness_witness`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Truncated powers posPow, bivariate polynomial spaces and affine coordinate changes, Wang–Chui–Wang smoothing cofactor theorem across a planar line, and syzygy-freeness for 2 and 3 concurrent lines. (45 declarations; Chui & Wang 1983; Chui & Wang 1983; Lai & Schumaker 2007)

**Sources**: [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [de Boor 1978](https://doi.org/10.1007/978-1-4612-6333-3), *A Practical Guide to Splines*; [Chui & Wang 1983](https://doi.org/10.1016/0022-247x(83)90014-8), *Multivariate spline spaces*; [Chui & Wang 1983](https://doi.org/10.1090/s0025-5718-1983-0701629-1), *On smooth multivariate spline functions*


### Local Polynomiality and Cross-Knotline Smoothness of Bivariate Simplex Splines

`PaperLib.NumericalAnalysis.SimplexSpline.Smoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/Smoothness.lean) · 17 public theorems · 11 definitions · 799 lines

Reusable Layer 3 regularity theory for planar bivariate simplex splines `bivSpline K` and area-normalized splines `areaSpline A K` (Micchelli 1979; Cohen--Lyche--Riesenfeld 2013): off-knotline local degree-`≤ d` polynomiality and $C^\infty$ smoothness, two-sided polynomial representation across an isolated knotline `{ℓ = 0}`, and exact $C^{d + 1 - m}$ ($C^{d - m + 1}$) cross-knotline smoothness when $m = \mathrm{knotCountOnLine}(K, \ell) \le d + 1$, proved via Micchelli's recurrence and the Wang--Chui--Wang smoothing cofactor theorem.

**Main declarations**

- `SimplexSpline.IsOffKnotLines`, `SimplexSpline.IsOffKnotLines_def`, `SimplexSpline.isOffKnotLines_iff`, `SimplexSpline.IsOffKnotLines.comp_succAbove`: predicate characterizing points off all knotlines spanned by distinct knot pairs.
- `SimplexSpline.bivSpline_eq_polyEval2_on_ball_off_knotlines`, `SimplexSpline.contDiffAt_bivSpline_of_isOffKnotLines`, `SimplexSpline.contDiffAt_areaSpline_of_isOffKnotLines`: local polynomiality and $C^\infty$ regularity at off-knotline points.
- `SimplexSpline.exists_poly_two_sides_across_line`: two-sided degree-`≤ d` polynomial representation on the two open half-balls across an isolated knotline.
- `SimplexSpline.knotCountOnLine`, `SimplexSpline.knotCountOnLine_def`, `SimplexSpline.knotCountOnLine_comp_succAbove_of_eq_zero`, `SimplexSpline.knotCountOnLine_comp_succAbove_of_ne_zero`, `SimplexSpline.contDiffOn_bivSpline_across_line`, `SimplexSpline.contDiffOn_areaSpline_across_line`: knot multiplicity on a line and exact $C^{d + 1 - m}$ smoothness across a knotline containing $m \le d + 1$ knots.
- `SimplexSpline.xAxisLine`, `SimplexSpline.crossLineDegreeOneKnots`, `SimplexSpline.crossLineDegreeTwoKnots`, `SimplexSpline.exists_degree_one_cross_line_witness`, `SimplexSpline.exists_degree_two_cross_line_witness`: concrete nontrivial degree-$1$ ($C^0$) and degree-$2$ ($C^1$) cross-knotline witnesses with $m = 2$ and strictly positive value on the line.

**Literature-linked results**

- *theorem, exact match* — Off-knotline local polynomiality and C^∞ smoothness, two-sided representation across isolated knotlines, and exact C^{d+1-m} cross-knotline smoothness of planar bivariate simplex splines. (17 declarations; Micchelli 1979; Dahmen 1979; Chui & Wang 1983; Lai & Schumaker 2007)

**Sources**: [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [de Boor 1978](https://doi.org/10.1007/978-1-4612-6333-3), *A Practical Guide to Splines*; [Micchelli 1979](https://doi.org/10.1007/978-3-0348-6289-9_14), *On a numerically efficient method for computing multivariate B-splines*; [Dahmen 1979](https://doi.org/10.1007/978-3-0348-6289-9_5), *Multivariate B-Splines — Recurrence Relations and Linear Combinations of Truncated Powers*; [Chui & Wang 1983](https://doi.org/10.1090/s0025-5718-1983-0701629-1), *On smooth multivariate spline functions*


### Triangular Bézier Patches and Bivariate Bernstein Basis on the Standard 2-Simplex

`PaperLib.NumericalAnalysis.SimplexSpline.TriangularBezier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/TriangularBezier.lean) · 26 public theorems · 3 definitions · 445 lines

Bivariate Bernstein basis polynomials `Polynomial.triBernstein` on the standard 2-simplex `Polynomial.stdSimplex2D`, partition-of-unity and non-negativity properties, triangular Bézier patch evaluation `Polynomial.triBezierPatch` in arbitrary real vector spaces, affine equivariance, convex-hull containment, boundary-curve reductions to univariate Bernstein polynomials, and explicit degree-`2` evaluation.

**Main declarations**

- `Polynomial.stdSimplex2D`, `Polynomial.mem_stdSimplex2D`, `Polynomial.eta_zero_mem_stdSimplex2D_iff`, `Polynomial.xi_zero_mem_stdSimplex2D_iff`, `Polynomial.diag_mem_stdSimplex2D_iff`: standard 2-simplex in `\mathbb{R} \times \mathbb{R}` and its three boundary edges.
- `Polynomial.triBernstein`, `Polynomial.triBernstein_def`, `Polynomial.triBernstein_apply`, `Polynomial.triBernstein_of_sum_ne`, `Polynomial.triBernstein_eq_choose_mul`, `Polynomial.triBernstein_nonneg`, `Polynomial.sum_triBernstein_eq_one`, `Polynomial.triBernstein_two_apply`: bivariate Bernstein basis polynomials of total degree `d`.
- `Polynomial.triBezierPatch`, `Polynomial.triBezierPatch_def`, `Polynomial.triBezierPatch_apply`, `Polynomial.triBezierPatch_const`, `Polynomial.triBezierPatch_map`, `Polynomial.triBezierPatch_affineMap`, `Polynomial.triBezierPatch_mem_convexHull`, `Polynomial.triBezierPatch_zero_zero`, `Polynomial.triBezierPatch_one_zero`, `Polynomial.triBezierPatch_zero_one`, `Polynomial.triBezierPatch_edge_eta_zero`, `Polynomial.triBezierPatch_edge_xi_zero`, `Polynomial.triBezierPatch_edge_diag`, `Polynomial.triBezierPatch_two_apply`: triangular Bézier patch evaluation and boundary properties.

**Literature-linked results**

- *theorem, exact match* — Standard 2-simplex, bivariate Bernstein basis polynomials, partition of unity and nonnegativity, triangular Bézier patch evaluation, affine equivariance, convex-hull property, boundary-curve reductions, and quadratic example. (26 declarations; Lai & Schumaker 2007)

**Sources**: [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [de Boor 1978](https://doi.org/10.1007/978-1-4612-6333-3), *A Practical Guide to Splines*


### Volumetric Slice Simplex Splines

`PaperLib.NumericalAnalysis.SimplexSpline.Volumetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplexSpline/Volumetric.lean) · 45 public theorems · 10 definitions · 852 lines

This module develops multivariate volumetric slice simplex splines $M_\sigma(x) = \mathrm{vol}_d(\{y \in \mathbb{R}^d \mid (x, y) \in \Delta(\sigma)\}) / \mathrm{vol}_{s+d}(\Delta(\sigma))$ for an $(s + d)$-simplex $\sigma \subset \mathbb{R}^{s + d}$ under orthogonal coordinate projection $\pi : \mathbb{R}^{s + d} \to \mathbb{R}^s$. We establish the volume-preserving product split $\mathbb{R}^{s + d} \simeq_m \mathbb{R}^s \times \mathbb{R}^d$, exact simplex volumes, nonnegativity, convex-hull support containment, Bochner integrability, the Peano / Hermite–Genocchi integral identity via `Lagrange.simplexAverage`, unit normalization, lift and knot-permutation invariance, the degree-0 indicator base case, and three concrete classical examples (univariate linear and quadratic `BSpline.basis` bridges and a bivariate tent spline).

**Main declarations**

- `SimplexSpline.projSlice`, `SimplexSpline.projFiber`, `SimplexSpline.liftCoord`, `SimplexSpline.sliceSet`, `SimplexSpline.splitEquiv`, `SimplexSpline.measurePreserving_splitEquiv`: coordinate projection, vertical lift, fiber slices, and volume-preserving product splitting of `EuclideanSpace ℝ (Fin (s + d))`.
- `SimplexSpline.volSimplexSpline`, `SimplexSpline.volume_real_closedSimplex`, `SimplexSpline.volume_real_closedSimplex_pos`, `SimplexSpline.volSimplexSpline_nonneg`, `SimplexSpline.volSimplexSpline_eq_zero_of_notMem_convexHull`: volumetric simplex spline, simplex volume positivity, nonnegativity, and convex-hull support containment.
- `SimplexSpline.integrable_mul_volSimplexSpline`, `SimplexSpline.integrable_volSimplexSpline`, `SimplexSpline.integral_mul_volSimplexSpline`, `SimplexSpline.integral_volSimplexSpline_eq_one`, `SimplexSpline.integral_mul_volSimplexSpline_eq_of_proj_perm`, `SimplexSpline.volSimplexSpline_degree_zero`: Bochner integrability, Peano / Hermite–Genocchi integral identity, unit integral, lift/permutation invariance, and degree-0 base case.
- `SimplexSpline.exists_volSimplexSpline_pos`, `SimplexSpline.exists_volSimplexSpline_zero`: non-vacuity and non-tautology witnesses in general dimension.
- `SimplexSpline.linearBSplineSimplex`, `SimplexSpline.volSimplexSpline_linearBSplineSimplex`, `SimplexSpline.quadraticBSplineSimplex`, `SimplexSpline.volSimplexSpline_quadraticBSplineSimplex`, `SimplexSpline.bivariateTentSimplex`, `SimplexSpline.volSimplexSpline_bivariateTentSimplex`, `SimplexSpline.volSimplexSpline_bivariateTentSimplex_peak`, `SimplexSpline.volSimplexSpline_bivariateTentSimplex_outside`: classical concrete examples.

**Literature-linked results**

- *theorem, exact match* — Multivariate volumetric slice simplex splines M_σ(x), orthogonal product split, exact simplex volumes, convex-hull support, Bochner integrability, Peano / Hermite–Genocchi identity, and degree-1/2 univariate Cox–de Boor B-spline matches. (45 declarations; Micchelli 1979; Dahmen 1979; Cohen, Lyche & Riesenfeld 1987; de Boor 1978)

**Sources**: [de Boor 1978](https://doi.org/10.1007/978-1-4612-6333-3), *A Practical Guide to Splines*; [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [Micchelli 1979](https://doi.org/10.1007/978-3-0348-6289-9_14), *On a numerically efficient method for computing multivariate B-splines*; [Dahmen 1979](https://doi.org/10.1007/978-3-0348-6289-9_5), *Multivariate B-Splines — Recurrence Relations and Linear Combinations of Truncated Powers*; [Cohen, Lyche & Riesenfeld 1987](https://doi.org/10.1007/bf01890559), *Cones and recurrence relations for simplex splines*


