# Affine

Area `PaperLib.Geometry.Affine` of DeepMind's PaperLib: 15 modules, 950 public theorems, 127 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CentroaffinePlaneCurve` | 103 | Centro-Equiaffine and Centro-Affine Plane Curves |
| `CevaMenelausFundamental/AffineCevaMenelaus` | 36 | Signed Affine Division Ratios, Menelaus, Ceva, Desargues, and Pappus |
| `CubeSimplexChainInterop/CubeSimplexIntegral` | 47 | Cube-to-Simplex Parameterizations, Affine Smooth Simplices, and Chain Integrals |
| `Galilean/Basic` | 88 | Coordinate Algebra, Isotropic Subspace, and Affine Plane Dichotomy in Galilean Three-Space |
| `Galilean/FrenetCurve` | 105 | Admissible Curves, Orthonormal Trihedra, and Galilean Frenet Equations |
| `Galilean/Helix` | 68 | Euclidean Circles, Circular Cylinders, Straight Lines, and Galilean Helices |
| `Galilean/KillingField` | 48 | Flat Directional Connection and Galilean Killing Vector Fields |
| `Galilean/Metric` | 73 | Galilean Scalar Product, Norm, Unit Vectors, and Cross Product |
| `OrderedAffine/AxiomIndependence` | 17 | Independence and Minimality of Directed-Line Axioms |
| `OrderedAffine/Basic` | 64 | Directed Lines in Constructive Ordered Affine Geometry |
| `OrderedAffine/PlaneModel` | 35 | Directed Affine Lines in Ordered-Field Planes |
| `PseudoGalilean/Basic` | 79 | Pseudo-Galilean Metric, Cross Product, Causal Classification, and Motion Group |
| `PseudoGalilean/FrenetCurve` | 90 | Pseudo-Galilean Trihedra, Admissible Curves, Serret–Frenet Equations, and Reconstruction |
| `ToricNewtonFanInterop/NewtonFanOrbit` | 33 | Newton Polyhedron Dual Fan and Affine Cone Orbit Stratification Bridge |
| `TorusOrbitSaturationInterop/OrbitBoundarySaturation` | 64 | Affine Orbit Boundaries, Translation Actions, and Orbit Saturations |

### Centro-Equiaffine and Centro-Affine Plane Curves

`PaperLib.Geometry.Affine.CentroaffinePlaneCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/CentroaffinePlaneCurve.lean) · 103 public theorems · 13 definitions · 1,325 lines

Flags: 2 formalization caveats

Centro-equiaffine ($\mathrm{SL}(2, \mathbb{R})$-invariant) and centro-affine ($\mathrm{GL}(2, \mathbb{R})$-invariant) differential geometry for curves $C : \mathbb{R} \to V$ in a real normed space $V$ with alternating two-form $\omega : V [\bigwedge^{\mathrm{Fin}\,2}] \to_{\ell[\mathbb{R}]} \mathbb{R}$:

1. **Centro-equiaffine invariants**: `Affine.centroEquiaffineSpeed`, `Affine.IsStarShapedAt`, `Affine.IsRegularCentroaffineAt`, `Affine.IsCentroEquiaffineArcLengthOn`, `Affine.centroEquiaffineCurvature`, `Affine.centroEquiaffineArea`, scaling laws, and $\mu(\sigma)\,C(\sigma) + C''(\sigma) = 0$.
2. **Centro-affine invariants**: `Affine.centroaffineRatio`, `Affine.centroaffineSign`, `Affine.centroaffineSpeed`, `Affine.centroaffineArcLength`, `Affine.IsCentroaffineArcLengthOn`, `Affine.centroaffineCurvature`, reparametrization and $\mathrm{GL}(2, \mathbb{R})$ invariance, conversion under centro-equiaffine arc length, logarithmic density derivative identity, and $\int_0^T \varphi \cdot v = 0$ on periodic curves.
3. **Ellipses, classification, and isoperimetric Cauchy–Schwarz bridge**: `Affine.planarEllipse`, strictly super-$2\pi$ arc length of off-center ellipses enclosing the origin, classification of $\varphi \equiv 0$ ($\varepsilon = 1$) as centered ellipses, $L \le 2\pi$ with equality characterization, and separating witnesses.

**Main declarations**

- `Affine.centroEquiaffineSpeed`, `Affine.IsStarShapedAt`, `Affine.IsRegularCentroaffineAt`, `Affine.IsCentroEquiaffineArcLengthOn`, `Affine.centroEquiaffineCurvature`, `Affine.centroEquiaffineArea`, `Affine.centroEquiaffineSpeed_comp`, `Affine.centroEquiaffineSpeed_linearMap_comp`, `Affine.alternating_self_deriv_deriv_eq_zero`, `Affine.deriv_deriv_add_centroEquiaffineCurvature_smul_eq_zero`, `Affine.centroEquiaffineArea_eq_half_sub_of_isCentroEquiaffineArcLengthOn`.
- `Affine.centroaffineRatio`, `Affine.centroaffineSign`, `Affine.centroaffineSpeed`, `Affine.centroaffineArcLength`, `Affine.IsCentroaffineArcLengthOn`, `Affine.centroaffineCurvature`, `Affine.centroaffineCurvature_of_abs_centroaffineRatio_eq_one`, `Affine.centroaffineRatio_comp`, `Affine.centroaffineSign_comp`, `Affine.centroaffineSpeed_comp`, `Affine.centroaffineArcLength_comp`, `Affine.centroaffineCurvature_comp`, `Affine.centroaffineCurvature_linearMap_comp`, `Affine.centroaffineSign_of_isCentroEquiaffineArcLengthOn`, `Affine.centroaffineSpeed_of_isCentroEquiaffineArcLengthOn`, `Affine.centroaffineCurvature_of_isCentroEquiaffineArcLengthOn`, `Affine.hasDerivAt_log_centroaffineDensity`, `Affine.integral_centroaffineCurvature_mul_centroaffineSpeed_eq_zero`, `Affine.integral_centroaffineCurvature_eq_zero_of_isCentroaffineArcLengthOn`.
- `Affine.planarEllipse`, `Affine.two_mul_pi_lt_centroaffineArcLength_planarEllipse`, `Affine.centroaffineCurvature_eq_zero_iff_eq_cos_smul_add_sin_smul`, `Affine.centroaffineArcLength_le_two_mul_pi_of_isCentroEquiaffineArcLengthOn`, `Affine.centroaffineArcLength_eq_two_mul_pi_iff_of_isCentroEquiaffineArcLengthOn`.

**Literature-linked results**

- *theorem, narrower than source* — Hill-type ODE C'' + μ C = 0 under centro-equiaffine arc length, centered ellipse classification, and the sharp 2π centro-affine arc-length inequality. (6 declarations; Nomizu & Sasaki 1994; Li, Simon & Zhao 1993)

**Sources**: [Nomizu & Sasaki 1994](https://openalex.org/W1524512723), *Affine Differential Geometry: Geometry of Affine Immersions*; [Li, Simon & Zhao 1993](https://doi.org/10.1515/9783110870428), *Global Affine Differential Geometry of Hypersurfaces*; [Sapiro & Tannenbaum 1993](https://doi.org/10.1007/bf01420591), *Affine invariant scale-space*


### Signed Affine Division Ratios, Menelaus, Ceva, Desargues, and Pappus

`PaperLib.Geometry.Affine.CevaMenelausFundamental.AffineCevaMenelaus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/CevaMenelausFundamental/AffineCevaMenelaus.lean) · 36 public theorems · 4 definitions · 1,337 lines

Flags: 1 formalization caveat

This module develops the affine theory of signed division ratios, triangle barycentric coordinates, bidirectional Menelaus and Ceva theorems over arbitrary fields, Euclidean concurrency corollaries, and parallel affine formulations of Desargues's and Pappus's theorems:

- `collinearSignedRatio K A B X`: signed division ratio $AX/XB$ along `line[K, A, B]`, preserved by injective affine maps and affine equivalences.
- `triangleBaryCoord K hABC i`: barycentric coordinates on `affineSpan K (Set.range ![A, B, C])`, opposite-sideline characterization, `mem_triangleSpan_of_mem_side`, and cevian ratio formula.
- `menelaus_collinear_iff_prod_eq_negOne`, `ceva_concurrent_or_parallel_iff_prod_eq_one`, `ceva_concurrent_iff_prod_eq_one`, `not_collinear_and_concurrent_of_char_ne_two`, and concurrency of Euclidean medians (`centroid_concurrent_medians_via_ceva`), internal angle bisectors (`incenter_concurrent_angleBisectors_via_ceva`), and altitudes (`orthocenter_concurrent_altitudes_via_ceva`).
- `affine_desargues_parallel_sides`, `affine_desargues_perspective_parallel`, `affine_pappus_parallel`, and non-degenerate witnesses over `ℚ`, `ℝ²`, and `ZMod 5`.

**Public declarations** (extracted from source; the module docstring lists none)

`collinearSignedRatio`, `collinearSignedRatio_def`, `vsub_eq_collinearSignedRatio_smul`, `collinearSignedRatio_eq_iff`, `collinearSignedRatio_self_left`, `collinearSignedRatio_self_right`, `collinearSignedRatio_ne_zero`, `one_add_collinearSignedRatio_ne_zero`, `lineMap_collinearSignedRatio`, `collinearSignedRatio_lineMap`, `collinearSignedRatio_mul_symm`, `collinearSignedRatio_midpoint`, `collinearSignedRatio_affineMap_injective`, `collinearSignedRatio_affineEquiv_inv`, `triangleBaryCoord`, `triangleBaryCoord_def`, `triangleBaryCoord_vertex_zero`, `triangleBaryCoord_vertex_one`, `triangleBaryCoord_vertex_two`, `sum_triangleBaryCoord`, `affineCombination_triangleBaryCoord`, `triangleBaryCoord_affineCombination`, `mem_line_opposite_iff_triangleBaryCoord_eq_zero`, `mem_triangleSpan_of_mem_side`, `collinearSignedRatio_cevianFoot_eq_div`, `menelaus_collinear_iff_prod_eq_negOne`, `ceva_concurrent_or_parallel_iff_prod_eq_one`, `ceva_concurrent_iff_prod_eq_one`, `not_collinear_and_concurrent_of_char_ne_two`, `centroid_concurrent_medians_via_ceva`, `incenter_concurrent_angleBisectors_via_ceva`, `orthocenter_concurrent_altitudes_via_ceva`, `affine_desargues_parallel_sides`, `affine_desargues_perspective_parallel`, `affine_pappus_parallel`, `exists_rational_ceva_menelaus_witness`, `exists_euclidean_ceva_witness`, `exists_zmod5_desargues_pappus_witness`

**Literature-linked results**

- *theorem, exact match* — Bidirectional Menelaus and Ceva theorems over arbitrary fields, concurrency of Euclidean triangle centers, and parallel affine Desargues and Pappus theorems. (10 declarations; Berger 1987; Audin 2003)

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Audin 2003](https://doi.org/10.1007/978-3-642-56127-6), *Geometry*


### Cube-to-Simplex Parameterizations, Affine Smooth Simplices, and Chain Integrals

`PaperLib.Geometry.Affine.CubeSimplexChainInterop.CubeSimplexIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/CubeSimplexChainInterop/CubeSimplexIntegral.lean) · 47 public theorems · 10 definitions · 974 lines

Interoperability bridge linking `Convexity.StdSimplex.ofCube` and `Cube.boundary` (`TauCeti.Geometry.Convex.ConvexSpace.Cube`, `TauCeti.Topology.Homotopy.Cube.Basic`) with `TauCeti.fullSimplex` (`TauCeti.Geometry.Convex.FullSimplex`), smooth singular affine simplices and chains (`TauCeti.Geometry.Manifold.SmoothSingular.{Basic,Integral,Chains}`), and the 2-dimensional Euclidean Hodge--de Rham pairing (`PaperLib.Geometry.DiscreteDifferential.DeRhamHodgeCochainInterop.ChainHodgePairing`). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.cubeToFullSimplex`: continuous surjection `(Fin n → unitInterval) → fullSimplex n` factoring through `Convexity.StdSimplex.ofCube`.
- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.barycentricLinearMap`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.barycentricAffineMap`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.affineSmoothSimplex`: affine smooth `p`-simplices in any normed real vector space `E : Type u` determined by `p + 1` vertices.
- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.unitSquareLowerSimplex`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.unitSquareUpperSimplex`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.unitCubeTwoChain`: triangulation of the unit square `[0, 1]²` into two oriented affine `2`-simplices.

**Main results**

- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.cubeToFullSimplex_mem_interior_iff`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.stdSimplex_ofCube_boundaryWeights_iff`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.injOn_cubeToFullSimplex`: interior characterization, boundary-weight equivalence, and off-boundary injectivity for `cubeToFullSimplex`.
- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.δ_affineSmoothSimplex`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.smoothSingularSubcomplexMap_app_affineSmoothSimplex`: commutation of affine smooth simplices with simplicial face operators `δ` and continuous affine pushforwards.
- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.chainIntegral_linearComb_ofCube_simp`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.integral_affineSmoothSimplex_one`: explicit evaluation of `TauCeti.chainIntegral` on `ofCube`-weighted linear combinations and affine `p`-simplices.
- `PaperLib.Geometry.DeRhamSimplexHodgeInterop.volume_real_fullSimplex_two`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.integral_affineSmoothSimplex_euclideanTwo_areaForm`, `PaperLib.Geometry.DeRhamSimplexHodgeInterop.unitSquare_diagonal_face_eq`: exact area of `fullSimplex 2`, determinant formula for affine `2`-simplex area integrals, and diagonal face cancellation on `[0, 1]²`.

**Literature-linked results**

- *theorem, narrower than source* — Interior injectivity of cube-to-simplex maps, compatibility of affine smooth simplices with simplicial face operators, and 2-chain area pairing. (5 declarations; Spivak 2018; Bott & Tu 1982; Lee 2012)

**Sources**: [Spivak 2018](https://doi.org/10.1201/9780429501906), *Calculus on Manifolds*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Coordinate Algebra, Isotropic Subspace, and Affine Plane Dichotomy in Galilean Three-Space

`PaperLib.Geometry.Affine.Galilean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/Galilean/Basic.lean) · 88 public theorems · 13 definitions · 652 lines

This module develops the foundational coordinate, linear-algebraic, and affine-plane structures on three-dimensional Galilean space $\mathbb{G}_3$, represented canonically on $\mathrm{Fin}\, 3 \to \mathbb{R}$:

- Explicit coordinate constructor `PaperLib.GalileanSpace.vec3`, standard basis vectors `PaperLib.GalileanSpace.e₁`, `PaperLib.GalileanSpace.e₂`, `PaperLib.GalileanSpace.e₃`, basis expansion, and coordinatewise calculus bridges (`PaperLib.GalileanSpace.hasDerivAt_vec3`, `PaperLib.GalileanSpace.deriv_vec3`, `PaperLib.GalileanSpace.contDiff_vec3_iff`).
- Isotropic and non-isotropic vectors (`PaperLib.GalileanSpace.IsIsotropicVec`, `PaperLib.GalileanSpace.IsNonIsotropicVec`), the two-dimensional isotropic $\mathbb{R}$-submodule `PaperLib.GalileanSpace.isotropicSubmodule`, and its canonical $\mathbb{R}$-linear equivalence `PaperLib.GalileanSpace.isotropicLinearEquivEuclidean2` with `EuclideanSpace ℝ (Fin 2)`.
- The exclusive dichotomy of affine planes (`PaperLib.GalileanSpace.IsAffinePlane`) into Euclidean planes (`PaperLib.GalileanSpace.IsEuclideanPlane`) and isotropic planes (`PaperLib.GalileanSpace.IsIsotropicPlane`).

**Main definitions**

- `PaperLib.GalileanSpace.vec3`, `PaperLib.GalileanSpace.e₁`, `PaperLib.GalileanSpace.e₂`, `PaperLib.GalileanSpace.e₃`: coordinate constructor and standard basis of $\mathbb{G}_3$.
- `PaperLib.GalileanSpace.IsIsotropicVec`, `PaperLib.GalileanSpace.IsNonIsotropicVec`, `PaperLib.GalileanSpace.isotropicSubmodule`, `PaperLib.GalileanSpace.isotropicLinearEquivEuclidean2`: vector isotropy dichotomy and canonical identification of the isotropic subspace with $\mathbb{E}^2$.
- `PaperLib.GalileanSpace.affinePlane`, `PaperLib.GalileanSpace.euclideanPlaneAt`, `PaperLib.GalileanSpace.IsAffinePlane`, `PaperLib.GalileanSpace.IsEuclideanPlane`, `PaperLib.GalileanSpace.IsIsotropicPlane`: affine coordinate planes, Euclidean planes, and isotropic planes in $\mathbb{G}_3$.

**Main results**

- `PaperLib.GalileanSpace.eq_smul_basis`, `PaperLib.GalileanSpace.hasDerivAt_vec3`, `PaperLib.GalileanSpace.deriv_vec3`, `PaperLib.GalileanSpace.contDiff_vec3_iff`: standard basis expansion and coordinatewise calculus bridges.
- `PaperLib.GalileanSpace.isIsotropicVec_or_isNonIsotropicVec`, `PaperLib.GalileanSpace.not_isIsotropicVec_and_isNonIsotropicVec`, `PaperLib.GalileanSpace.sub_mem_isotropicSubmodule_of_mem_euclideanPlaneAt`: vector isotropy dichotomy and displacement isotropy within Euclidean planes.
- `PaperLib.GalileanSpace.not_isEuclideanPlane_and_isIsotropicPlane`, `PaperLib.GalileanSpace.isAffinePlane_iff_isEuclideanPlane_or_isIsotropicPlane`: exclusive plane dichotomy in $\mathbb{G}_3$.

**Literature-linked results**

- *theorem, close match* — Coordinate calculus bridges, isotropic submodule characterization, and the exclusive dichotomy partitioning affine planes in Galilean 3-space into Euclidean and isotropic planes. (88 declarations; Divjak & Milin Šipuš 2002; Milin Šipuš & Divjak 2011; Milin Šipuš 2008)

**Sources**: [Yaglom 1979](https://doi.org/10.1007/978-1-4612-6135-3), *A Simple Non-Euclidean Geometry and Its Physical Basis*; [Sachs 1990](https://doi.org/10.1007/978-3-322-83785-1), *Isotrope Geometrie des Raumes*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Divjak & Milin Šipuš 2002](https://doi.org/10.1023/a:1022821824927), *Special curves on ruled surfaces in Galilean and pseudo-Galilean spaces*; [Milin Šipuš & Divjak 2011](https://doi.org/10.3336/gm.46.2.14), *Translation surfaces in the Galilean space*; [Milin Šipuš 2008](https://doi.org/10.1007/s10998-008-6213-6), *Ruled Weingarten surfaces in the Galilean space*


### Admissible Curves, Orthonormal Trihedra, and Galilean Frenet Equations

`PaperLib.Geometry.Affine.Galilean.FrenetCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/Galilean/FrenetCurve.lean) · 105 public theorems · 11 definitions · 926 lines

Flags: 2 formalization caveats

This module develops the differential geometry of admissible curves, Galilean arc-length parameterizations, orthonormal moving trihedra, and the Galilean Frenet–Serret equations in three-dimensional Galilean space $\mathbb{G}_3$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.GalileanSpace.IsAdmissibleCurve`, `PaperLib.GalileanSpace.galileanSpeed`, `PaperLib.GalileanSpace.arcCurve`, `PaperLib.GalileanSpace.IsArcLengthCurve`: admissible curves, Galilean speed, and Galilean arc-length parameterization in $\mathbb{G}_3$.
- `PaperLib.GalileanSpace.galileanCurvature`, `PaperLib.GalileanSpace.galileanTorsion`, `PaperLib.GalileanSpace.frenetTangent`, `PaperLib.GalileanSpace.frenetNormal`, `PaperLib.GalileanSpace.frenetBinormal`: Galilean curvature, torsion, and Frenet frame vectors.
- `PaperLib.GalileanSpace.IsGalileanOrthonormalTrihedron`, `PaperLib.GalileanSpace.galileanFrenetMatrix`: positively oriented Galilean orthonormal trihedra and the $3 \times 3$ Galilean Frenet matrix.

**Main results**

- `PaperLib.GalileanSpace.IsAdmissibleCurve.galileanSpeed_pos`, `PaperLib.GalileanSpace.isArcLengthCurve_iff_eq_arcCurve`, `PaperLib.GalileanSpace.deriv_arcCurve`, `PaperLib.GalileanSpace.deriv_deriv_arcCurve`, `PaperLib.GalileanSpace.deriv_deriv_deriv_arcCurve`: positivity of Galilean speed and first, second, and third jet formulas for coordinate arc-length curves.
- `PaperLib.GalileanSpace.galileanCurvature_arcCurve`, `PaperLib.GalileanSpace.galileanTorsion_arcCurve`, `PaperLib.GalileanSpace.IsGalileanOrthonormalTrihedron.det_eq_one`, `PaperLib.GalileanSpace.isGalileanOrthonormalTrihedron_frenet_arcCurve`: coordinate curvature and torsion formulas, trihedron unimodularity and cyclic cross-product relations, and Frenet trihedron orthonormality.
- `PaperLib.GalileanSpace.hasDerivAt_frenetTangent_arcCurve`, `PaperLib.GalileanSpace.hasDerivAt_frenetNormal_arcCurve`, `PaperLib.GalileanSpace.hasDerivAt_frenetBinormal_arcCurve`: calculus-level Galilean Frenet differential equations along $C^2$ and $C^3$ arc-length curves.

**Literature-linked results**

- *theorem, exact match* — Jet formulas for arc-length curves, Galilean orthonormality of the moving trihedron, and the Galilean Frenet-Serret derivative equations. (105 declarations; Divjak & Milin Šipuš 2002; Milin Šipuš 2008; Milin Šipuš & Divjak 2011)

**Sources**: [Yaglom 1979](https://doi.org/10.1007/978-1-4612-6135-3), *A Simple Non-Euclidean Geometry and Its Physical Basis*; [Sachs 1990](https://doi.org/10.1007/978-3-322-83785-1), *Isotrope Geometrie des Raumes*; [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Divjak & Milin Šipuš 2002](https://doi.org/10.1023/a:1022821824927), *Special curves on ruled surfaces in Galilean and pseudo-Galilean spaces*; [Milin Šipuš 2008](https://doi.org/10.1007/s10998-008-6213-6), *Ruled Weingarten surfaces in the Galilean space*; [Milin Šipuš & Divjak 2011](https://doi.org/10.3336/gm.46.2.14), *Translation surfaces in the Galilean space*


### Euclidean Circles, Circular Cylinders, Straight Lines, and Galilean Helices

`PaperLib.Geometry.Affine.Galilean.Helix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/Galilean/Helix.lean) · 68 public theorems · 8 definitions · 907 lines

This module develops the differential and metric geometry of Euclidean circles, non-isotropic straight lines, circular cylinders, and Galilean general and circular helices in three-dimensional Galilean space $\mathbb{G}_3$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.GalileanSpace.galileanEuclideanCircle`, `PaperLib.GalileanSpace.nonIsotropicLine`, `PaperLib.GalileanSpace.galileanCylinder`: Euclidean circles, non-isotropic straight lines, and circular cylinders in $\mathbb{G}_3$.
- `PaperLib.GalileanSpace.IsGalileanHelix`, `PaperLib.GalileanSpace.IsGalileanCircularHelix`: Galilean general and circular helices.
- `PaperLib.GalileanSpace.cylindricalHelixCoord`, `PaperLib.GalileanSpace.cylindricalHelix`, `PaperLib.GalileanSpace.galileanTwistedCubic`: parametric cylindrical helices and the Galilean twisted cubic.

**Main results**

- `PaperLib.GalileanSpace.galileanCylinder_inter_euclideanPlaneAt`, `PaperLib.GalileanSpace.galileanCurvature_arcCurve_eq_zero_iff_exists_nonIsotropicLine`: cylinder cross-sections and the vanishing-curvature characterization of non-isotropic lines.
- `PaperLib.GalileanSpace.hasDerivAt_frenetTangent_add_smul_frenetBinormal_arcCurve`, `PaperLib.GalileanSpace.galileanLancretAxis_tfae`, `PaperLib.GalileanSpace.isGalileanHelix_arcCurve_iff_exists_lancretAxis`: the Galilean Lancret axis characterization theorem for general helices.
- `PaperLib.GalileanSpace.galileanCurvature_cylindricalHelix`, `PaperLib.GalileanSpace.galileanTorsion_cylindricalHelix`, `PaperLib.GalileanSpace.lancretAxis_cylindricalHelix`, `PaperLib.GalileanSpace.exists_isGalileanHelix_not_isGalileanCircularHelix`: cylindrical helix invariants and separation witnesses between general helices, circular helices, and non-helices.

**Literature-linked results**

- *theorem, close match* — Zero-curvature characterization of non-isotropic lines, Lancret-type constant curvature-to-torsion ratio theorems, and cylindrical helix invariants in G3. (68 declarations; Divjak & Milin Šipuš 2002; Milin Šipuš 2008; Milin Šipuš & Divjak 2011)

**Sources**: [Yaglom 1979](https://doi.org/10.1007/978-1-4612-6135-3), *A Simple Non-Euclidean Geometry and Its Physical Basis*; [Sachs 1990](https://doi.org/10.1007/978-3-322-83785-1), *Isotrope Geometrie des Raumes*; [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Divjak & Milin Šipuš 2002](https://doi.org/10.1023/a:1022821824927), *Special curves on ruled surfaces in Galilean and pseudo-Galilean spaces*; [Milin Šipuš 2008](https://doi.org/10.1007/s10998-008-6213-6), *Ruled Weingarten surfaces in the Galilean space*; [Milin Šipuš & Divjak 2011](https://doi.org/10.3336/gm.46.2.14), *Translation surfaces in the Galilean space*


### Flat Directional Connection and Galilean Killing Vector Fields

`PaperLib.Geometry.Affine.Galilean.KillingField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/Galilean/KillingField.lean) · 48 public theorems · 6 definitions · 525 lines

This module develops the canonical flat directional connection and infinitesimal symmetries (Galilean Killing vector fields) on three-dimensional Galilean space $\mathbb{G}_3$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.GalileanSpace.galileanCovDeriv`: flat directional covariant derivative on $\mathbb{G}_3$.
- `PaperLib.GalileanSpace.IsGalileanKillingField`, `PaperLib.GalileanSpace.killingFieldSubmodule`: Galilean Killing vector fields and the $\mathbb{R}$-submodule $\mathfrak{k}_{\mathbb{G}}$.
- `PaperLib.GalileanSpace.galileanShearRotationCLM`, `PaperLib.GalileanSpace.galileanShearRotationField`, `PaperLib.GalileanSpace.spatialDilation`: six-parameter Galilean shear-rotation generators and spatial dilation.

**Main results**

- `PaperLib.GalileanSpace.hasDerivAt_comp_galileanCovDeriv`, `PaperLib.GalileanSpace.deriv_comp_eq_galileanCovDeriv`: curve chain rule for the flat directional covariant derivative.
- `PaperLib.GalileanSpace.IsGalileanKillingField.isIsotropicVec_galileanCovDeriv`, `PaperLib.GalileanSpace.IsGalileanKillingField.add`, `PaperLib.GalileanSpace.IsGalileanKillingField.smul`: automatic isotropy of Killing covariant derivatives and $\mathbb{R}$-vector-space closure of Galilean Killing vector fields.
- `PaperLib.GalileanSpace.isGalileanKillingField_const`, `PaperLib.GalileanSpace.isGalileanKillingField_galileanShearRotationField`, `PaperLib.GalileanSpace.not_isGalileanKillingField_id`, `PaperLib.GalileanSpace.not_isGalileanKillingField_spatialDilation`: Killing invariance of constant and shear-rotation fields and non-Killing counterexamples.

**Literature-linked results**

- *theorem, close match* — Linearity and curve chain rules for the flat directional connection, automatic isotropy of Killing derivatives, and Lie-algebraic structure of Galilean Killing fields. (48 declarations; Julia & Nicolai 1995; Divjak & Milin Šipuš 2002)

**Sources**: [Yaglom 1979](https://doi.org/10.1007/978-1-4612-6135-3), *A Simple Non-Euclidean Geometry and Its Physical Basis*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Julia & Nicolai 1995](https://doi.org/10.1016/0550-3213(94)00584-2), *Null-Killing vector dimensional reduction and Galilean geometrodynamics*; [Divjak & Milin Šipuš 2002](https://doi.org/10.1023/a:1022821824927), *Special curves on ruled surfaces in Galilean and pseudo-Galilean spaces*


### Galilean Scalar Product, Norm, Unit Vectors, and Cross Product

`PaperLib.Geometry.Affine.Galilean.Metric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/Galilean/Metric.lean) · 73 public theorems · 4 definitions · 696 lines

Flags: 1 formalization caveat

This module develops the piecewise Galilean scalar product, Galilean norm, unit vectors, and Galilean cross product on three-dimensional Galilean space $\mathbb{G}_3$:

- The piecewise Galilean scalar product `PaperLib.GalileanSpace.galileanInner`, Galilean norm `PaperLib.GalileanSpace.galileanNorm`, unit Galilean vectors `PaperLib.GalileanSpace.IsUnitGalileanVec`, isometric restriction to `EuclideanSpace ℝ (Fin 2)` on `PaperLib.GalileanSpace.isotropicSubmodule`, unconditional Galilean Cauchy–Schwarz (`PaperLib.GalileanSpace.abs_galileanInner_le_mul_galileanNorm`), and a counterexample to global additivity (`PaperLib.GalileanSpace.galileanInner_e₁_add_e₂_e₂_ne`).
- The piecewise Galilean cross product `PaperLib.GalileanSpace.galileanCross`, anticommutativity, scalar homogeneity, explicit coordinate and basis formulas, squared-norm Lagrange and mixed identities (`PaperLib.GalileanSpace.galileanNorm_galileanCross_sq_of_isotropic`, `PaperLib.GalileanSpace.galileanNorm_galileanCross_sq_of_nonIsotropic_of_isotropic`), unconditional left and right Galilean orthogonality, and a counterexample to global additivity (`PaperLib.GalileanSpace.galileanCross_e₁_add_e₂_e₃_ne`).

**Main definitions**

- `PaperLib.GalileanSpace.galileanInner`, `PaperLib.GalileanSpace.galileanNorm`, `PaperLib.GalileanSpace.IsUnitGalileanVec`: piecewise Galilean scalar product, Galilean norm, and unit Galilean vectors.
- `PaperLib.GalileanSpace.galileanCross`: piecewise Galilean cross product on $\mathbb{G}_3$.

**Main results**

- `PaperLib.GalileanSpace.galileanInner_comm`, `PaperLib.GalileanSpace.galileanInner_self_nonneg`, `PaperLib.GalileanSpace.galileanInner_self_eq_zero_iff`, `PaperLib.GalileanSpace.inner_isotropicLinearEquivEuclidean2`, `PaperLib.GalileanSpace.galileanInner_e₁_add_e₂_e₂_ne`: symmetry, positive definiteness, Euclidean restriction, and failure of global additivity for the Galilean scalar product.
- `PaperLib.GalileanSpace.norm_isotropicLinearEquivEuclidean2`, `PaperLib.GalileanSpace.abs_galileanInner_le_mul_galileanNorm`, `PaperLib.GalileanSpace.isUnitGalileanVec_inv_galileanNorm_smul`: Euclidean norm identification, unconditional Galilean Cauchy–Schwarz inequality, and normalization.
- `PaperLib.GalileanSpace.galileanCross_anticomm`, `PaperLib.GalileanSpace.galileanNorm_galileanCross_sq_of_isotropic`, `PaperLib.GalileanSpace.galileanNorm_galileanCross_sq_of_nonIsotropic_of_isotropic`, `PaperLib.GalileanSpace.galileanInner_galileanCross_left`, `PaperLib.GalileanSpace.galileanInner_galileanCross_right`, `PaperLib.GalileanSpace.galileanCross_e₁_add_e₂_e₃_ne`: anticommutativity, squared-norm identities, unconditional orthogonality, and failure of global additivity for the cross product.

**Literature-linked results**

- *theorem, close match* — Euclidean isometric restriction on the isotropic plane, unconditional Galilean Cauchy-Schwarz inequality, non-additivity counterexamples, and Galilean cross-product identities. (73 declarations; Divjak & Milin Šipuš 2002; Milin Šipuš 2008; Milin Šipuš & Divjak 2011)

**Sources**: [Yaglom 1979](https://doi.org/10.1007/978-1-4612-6135-3), *A Simple Non-Euclidean Geometry and Its Physical Basis*; [Sachs 1990](https://doi.org/10.1007/978-3-322-83785-1), *Isotrope Geometrie des Raumes*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Divjak & Milin Šipuš 2002](https://doi.org/10.1023/a:1022821824927), *Special curves on ruled surfaces in Galilean and pseudo-Galilean spaces*; [Milin Šipuš 2008](https://doi.org/10.1007/s10998-008-6213-6), *Ruled Weingarten surfaces in the Galilean space*; [Milin Šipuš & Divjak 2011](https://doi.org/10.3336/gm.46.2.14), *Translation surfaces in the Galilean space*


### Independence and Minimality of Directed-Line Axioms

`PaperLib.Geometry.Affine.OrderedAffine.AxiomIndependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/OrderedAffine/AxiomIndependence.lean) · 17 public theorems · 5 definitions · 294 lines

Sharp finite models establishing the mutual logical independence of von Plato's constructive directed-line axioms I.5, I.6, I.7, and I.8 on carriers of cardinalities `1`, `3`, and `4`, together with finite-cardinality minimality theorems proving that each carrier size is optimal, proved under standard Lean axioms.

**Main definitions**

- Finite axiom-independence models: `unitTrueUndir`, `unitFalseUndir`, `fin3SepI7Rev`, `fin4SepI6Undir`, `fin4SepI6Rev`.

**Main results**

- Axiom separation theorems: `unitTrueUndir_separates_axiomI5` (`|L| = 1`, refuting I.5), `unitFalseUndir_separates_axiomI8` (`|L| = 1`, refuting I.8), `fin3SepI7_separates_axiomI7` (`|L| = 3`, refuting I.7), `fin4SepI6_separates_axiomI6` (`|L| = 4`, refuting I.6).
- Cardinality minimality theorems: `not_axiomI5_of_subsingleton_of_axiomI8` (`|L| ≥ 2` required for `I.5 ∧ I.8`), `isVonPlatoDirected_of_card_le_two` (`|L| ≥ 3` required to separate I.7 from `{I.5, I.6, I.8}`), `axiomI6_of_card_le_three` (`|L| ≥ 4` required to separate I.6 from `{I.5, I.7, I.8}`).

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [von Plato 1998](https://doi.org/10.1016/s0019-3577(98)80034-7), *A constructive theory of ordered affine geometry*; [von Plato 1995](https://doi.org/10.1016/0168-0072(95)00005-2), *The axioms of constructive geometry*


### Directed Lines in Constructive Ordered Affine Geometry

`PaperLib.Geometry.Affine.OrderedAffine.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/OrderedAffine/Basic.lean) · 64 public theorems · 12 definitions · 574 lines

Foundational axiomatics and relational calculus for directed lines in von Plato's constructive ordered affine geometry (Jan von Plato, "A constructive theory of ordered affine geometry," *Indag. Mathem.*, N.S. 9(4), 549–562, 1998), parameterized over a carrier `L` of directed lines equipped with the primitive binary relation `Undir : L → L → Prop` of unequal direction and the line-reversal operation `rev : L → L`, proved under standard Lean axioms.

**Main definitions**

- Derived relations: `Con`, `Inopp`, `Dir`, `Opp`.
- Directed-line axioms: `AxiomI5`, `AxiomI6`, `AxiomI7`, `AxiomI8`, and `IsVonPlatoDirected`.
- Equivalence pullback: `comapUndir`, `comapRev`.
- Canonical oriented-slope model: `orientedSlopeRev`.

**Main results**

- Relational reformulations: `axiomI7_iff_con`, `axiomI8_iff_inopp`, `axiomI8_iff_not_dir_and_opp`.
- Directed-line calculus: `undir_symm_of_axiomI5_axiomI6`, `dir_refl_of_axiomI5`, `dir_symm_of_axiomI5_axiomI6`, `dir_trans_of_axiomI5_axiomI6`, `dir_equivalence_of_axiomI5_axiomI6`, `not_con_self_of_axiomI5`, `con_symm_of_axiomI5_axiomI7`, `undir_rev_self_of_axiomI5_axiomI8`, `rev_ne_self_of_axiomI5_axiomI8`, `dir_rev_of_axiomI5_axiomI6_axiomI7`, `dir_rev_rev_self_of_axiomI5_axiomI6_axiomI7`, `opp_of_opp_and_dir_of_axiomI5_axiomI6_axiomI7`, `opp_symm_of_axiomI5_axiomI6_axiomI7`, `inopp_symm_of_axiomI5_axiomI6_axiomI7`, `con_rev_right_iff_of_axiomI5_axiomI6_axiomI7`, `con_rev_left_iff_of_axiomI5_axiomI6_axiomI7`.
- Equivalence invariance: `con_comap_iff`, `inopp_comap_iff`, `dir_comap_iff`, `opp_comap_iff`, `axiomI5_comap_iff`, `axiomI6_comap_iff`, `axiomI7_comap_iff`, `axiomI8_comap_iff`, `isVonPlatoDirected_comap_iff`.
- Model construction and non-vacuity: `orientedSlopeRev_orientedSlopeRev`, `con_orientedSlope_iff`, `isVonPlatoDirected_orientedSlope`.

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [von Plato 1995](https://doi.org/10.1016/0168-0072(95)00005-2), *The axioms of constructive geometry*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*


### Directed Affine Lines in Ordered-Field Planes

`PaperLib.Geometry.Affine.OrderedAffine.PlaneModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/OrderedAffine/PlaneModel.lean) · 35 public theorems · 8 definitions · 606 lines

Canonical geometric models of von Plato's constructive directed-line axioms inside affine spaces over linearly ordered fields, planar characterization of convergence via unique intersection, dimension sharpness, and concrete Euclidean plane witnesses, proved under standard Lean axioms.

**Main definitions**

- Direction ray spans: `raySpan`.
- Directed affine lines: `DirectedAffineLine`, `DirectedAffineLine.rev`, `DirectedAffineLine.Undir`.
- Euclidean plane witnesses: `xAxisLine`, `shiftedXAxisLine`, `revXAxisLine`, `yAxisLine`.

**Main results**

- Ray-span properties: `raySpan_rayOfNeZero`, `raySpan_neg`, `raySpan_ne_bot`, `finrank_raySpan`, `raySpan_eq_iff`.
- Relational characterizations and axioms: `dir_directedAffineLine_iff`, `opp_directedAffineLine_iff`, `con_directedAffineLine_iff_direction_ne`, `axiomI5_directedAffineLine`, `axiomI6_directedAffineLine`, `axiomI7_directedAffineLine`, `axiomI8_directedAffineLine`, `isVonPlatoDirected_directedAffineLine`.
- Planar convergence and dimension sharpness: `con_of_existsUnique_mem`, `con_directedAffineLine_iff_existsUnique_mem`, `not_con_of_finrank_le_one`, `exists_con_and_disjoint_of_three_le_finrank`.
- Euclidean plane witness results: `isVonPlatoDirected_euclideanPlane`, `disjoint_xAxisLine_shiftedXAxisLine`, `dir_xAxisLine_shiftedXAxisLine`, `opp_xAxisLine_revXAxisLine`, `con_xAxisLine_yAxisLine`, `inter_xAxisLine_yAxisLine_eq_singleton_zero`, `existsUnique_mem_xAxisLine_yAxisLine`.

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [von Plato 1998](https://doi.org/10.1016/s0019-3577(98)80034-7), *A constructive theory of ordered affine geometry*; [von Plato 1995](https://doi.org/10.1016/0168-0072(95)00005-2), *The axioms of constructive geometry*


### Pseudo-Galilean Metric, Cross Product, Causal Classification, and Motion Group

`PaperLib.Geometry.Affine.PseudoGalilean.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/PseudoGalilean/Basic.lean) · 79 public theorems · 10 definitions · 586 lines

This module develops the foundational metric, causal, cross-product, and symmetry structures on three-dimensional pseudo-Galilean space $\mathbb{G}_3^1$, represented on `Fin 3 → ℝ` using coordinate triples `PaperLib.GalileanSpace.vec3`:

- Causal classification of isotropic vectors ($X_0 = 0$) into spacelike ($X_1^2 - X_2^2 > 0$), timelike ($X_1^2 - X_2^2 < 0$), and lightlike ($X_1^2 - X_2^2 = 0$) vectors.
- The piecewise pseudo-Galilean scalar product `PaperLib.PseudoGalileanSpace.pgInner`, pseudo-Galilean norm `PaperLib.PseudoGalileanSpace.pgNorm`, unit vectors `PaperLib.PseudoGalileanSpace.IsUnitPGVec`, and an explicit counterexample to global additivity of `pgInner`.
- The globally $\mathbb{R}$-bilinear pseudo-Galilean cross product `PaperLib.PseudoGalileanSpace.pgCross`, anticommutativity, isotropic-valuedness, and unconditional left/right orthogonality with respect to `pgInner`.
- The six-parameter pseudo-Galilean rigid motion group `PaperLib.PseudoGalileanSpace.pgMotion`, exact inversion, and invariance of `pgInner` and `pgNorm` on displacements.

**Main definitions**

- `PaperLib.PseudoGalileanSpace.isoLorentz`, `PaperLib.PseudoGalileanSpace.IsSpacelikeIsoVec`, `PaperLib.PseudoGalileanSpace.IsTimelikeIsoVec`, `PaperLib.PseudoGalileanSpace.IsLightlikeIsoVec`: isotropic $(1, 1)$-Lorentzian pairing and causal trichotomy predicates.
- `PaperLib.PseudoGalileanSpace.pgInner`, `PaperLib.PseudoGalileanSpace.pgNorm`, `PaperLib.PseudoGalileanSpace.IsUnitPGVec`: piecewise pseudo-Galilean metric, norm, and unit vectors.
- `PaperLib.PseudoGalileanSpace.pgCross`, `PaperLib.PseudoGalileanSpace.pgCrossBilin`: pseudo-Galilean cross product and bundled bilinear map.
- `PaperLib.PseudoGalileanSpace.pgMotion`: six-parameter pseudo-Galilean rigid motion group.

**Main results**

- `PaperLib.PseudoGalileanSpace.isSpacelike_or_timelike_or_lightlike`: causal trichotomy for isotropic vectors.
- `PaperLib.PseudoGalileanSpace.pgInner_e₁_add_e₂_e₂_ne`, `PaperLib.PseudoGalileanSpace.pgNorm_eq_zero_iff`, `PaperLib.PseudoGalileanSpace.pgNorm_smul`: non-additivity of `pgInner`, norm vanishing criterion, and absolute homogeneity.
- `PaperLib.PseudoGalileanSpace.pgInner_pgCross_left`, `PaperLib.PseudoGalileanSpace.pgInner_pgCross_right`: unconditional left and right orthogonality of the cross product.
- `PaperLib.PseudoGalileanSpace.pgInner_pgMotion_sub`, `PaperLib.PseudoGalileanSpace.pgNorm_pgMotion_sub`: invariance of `pgInner` and `pgNorm` under pseudo-Galilean rigid motions.

**Sources**: [Kupeli 1996](https://doi.org/10.1007/978-94-015-8761-7), *Singular Semi-Riemannian Geometry*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Divjak & Milin Šipuš 2002](https://doi.org/10.1023/a:1022821824927), *Special curves on ruled surfaces in Galilean and pseudo-Galilean spaces*; [Ballesteros, Herranz, del Olmo & Santander 1993](https://doi.org/10.1088/0305-4470/26/21/019), *Quantum structure of the motion groups of the two-dimensional Cayley-Klein geometries*; [Struve & Struve 2010](https://doi.org/10.1007/s00022-010-0053-z), *Non-euclidean geometries: the Cayley-Klein approach*; [Divjak & Milin Šipuš 2007](https://doi.org/10.1007/s10474-007-6171-x), *Some special surfaces in the pseudo-Galilean space*


### Pseudo-Galilean Trihedra, Admissible Curves, Serret–Frenet Equations, and Reconstruction

`PaperLib.Geometry.Affine.PseudoGalilean.FrenetCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/PseudoGalilean/FrenetCurve.lean) · 90 public theorems · 14 definitions · 1,344 lines

Flags: 3 formalization caveats

This module develops the moving-frame differential geometry of curves in three-dimensional pseudo-Galilean space $\mathbb{G}_3^1$:

- Positively oriented pseudo-Galilean $\varepsilon$-orthonormal trihedra (`PaperLib.PseudoGalileanSpace.IsPGOrthonormalTrihedron`, $\varepsilon \in \{1, -1\}$), orthogonality, unimodularity $\det(T, N, B) = 1$, cross-product relations, and unique coordinate expansion.
- Admissible curves (`PaperLib.PseudoGalileanSpace.IsPGAdmissibleOn`), arc-length parameterizations (`PaperLib.GalileanSpace.arcCurve`, `PaperLib.PseudoGalileanSpace.IsPGArcLengthOn`), spacelike and timelike curves (`PaperLib.PseudoGalileanSpace.IsPGSpacelikeOn`, `PaperLib.PseudoGalileanSpace.IsPGTimelikeOn`), pseudo-Galilean curvature (`PaperLib.PseudoGalileanSpace.pgCurvature`), torsion (`PaperLib.PseudoGalileanSpace.pgTorsion`), and Frenet vectors (`pgFrenetTangent`, `pgFrenetNormal`, `pgFrenetBinormal`).
- The pseudo-Galilean Serret–Frenet equations (`T' = κ N`, `N' = τ B`, `B' = τ N`) along $C^3$ arc-length curves on open sets (`hasDerivAt_pgFrenetTangent_arcCurve`, `hasDerivAt_pgFrenetNormal_arcCurve`, `hasDerivAt_pgFrenetBinormal_arcCurve`), the Frenet matrix (`PaperLib.PseudoGalileanSpace.pgFrenetMatrix`), and the intrinsic integral reconstruction theorem (`PaperLib.PseudoGalileanSpace.intrinsicSpacelikeCurve`).
- Non-isotropic lines, pseudo-Galilean spheres $S_\varepsilon^2(c, r)$, non-existence of admissible curves on spheres on nonempty open sets (`PaperLib.PseudoGalileanSpace.not_mem_pgSphere_of_isPGAdmissibleOn`), and concrete curve witnesses.

**Main definitions**

- `PaperLib.PseudoGalileanSpace.IsPGOrthonormalTrihedron`: positively oriented $\varepsilon$-orthonormal trihedra in $\mathbb{G}_3^1$.
- `PaperLib.PseudoGalileanSpace.IsPGAdmissibleOn`, `PaperLib.PseudoGalileanSpace.IsPGArcLengthOn`, `PaperLib.PseudoGalileanSpace.IsPGSpacelikeOn`, `PaperLib.PseudoGalileanSpace.IsPGTimelikeOn`, `PaperLib.PseudoGalileanSpace.pgCausalSign`, `PaperLib.PseudoGalileanSpace.pgCurvature`, `PaperLib.PseudoGalileanSpace.pgTorsion`, `PaperLib.PseudoGalileanSpace.pgFrenetTangent`, `PaperLib.PseudoGalileanSpace.pgFrenetNormal`, `PaperLib.PseudoGalileanSpace.pgFrenetBinormal`: local invariants and Frenet frame on subsets $I \subseteq \mathbb{R}$.
- `PaperLib.PseudoGalileanSpace.pgFrenetMatrix`, `PaperLib.PseudoGalileanSpace.intrinsicSpacelikeCurve`, `PaperLib.PseudoGalileanSpace.pgSphere`: Frenet matrix, intrinsic spacelike curve reconstruction, and pseudo-Galilean spheres.

**Main results**

- `PaperLib.PseudoGalileanSpace.IsPGOrthonormalTrihedron.det_eq_one`, `PaperLib.PseudoGalileanSpace.IsPGOrthonormalTrihedron.B_eq_smul_pgCross`, `PaperLib.PseudoGalileanSpace.IsPGOrthonormalTrihedron.coord_eq_of_eq_comb`, `PaperLib.PseudoGalileanSpace.IsPGOrthonormalTrihedron.eq_comb`, `PaperLib.PseudoGalileanSpace.IsPGOrthonormalTrihedron.linearIndependent`: trihedron unimodularity, cross-product relation, and coordinate expansion.
- `PaperLib.PseudoGalileanSpace.isPGOrthonormalTrihedron_pgFrenet_arcCurve`, `PaperLib.PseudoGalileanSpace.hasDerivAt_pgFrenetTangent_arcCurve`, `PaperLib.PseudoGalileanSpace.hasDerivAt_pgFrenetNormal_arcCurve`, `PaperLib.PseudoGalileanSpace.hasDerivAt_pgFrenetBinormal_arcCurve`: pseudo-Galilean Serret–Frenet equations along $C^3$ arc-length curves.
- `PaperLib.PseudoGalileanSpace.contDiffOn_intrinsicSpacelikeCurve`, `PaperLib.PseudoGalileanSpace.intrinsicSpacelikeCurve_invariants`: $C^3$ regularity and intrinsic integral reconstruction of spacelike curves from $\kappa > 0$ and $\tau$.
- `PaperLib.PseudoGalileanSpace.pgCurvature_nonIsotropicLine`, `PaperLib.PseudoGalileanSpace.not_mem_pgSphere_of_isPGAdmissibleOn`, `PaperLib.PseudoGalileanSpace.exists_isPGSpacelikeOn`, `PaperLib.PseudoGalileanSpace.nullAccelCurve_pgCurvature_eq_zero`: straight lines, non-existence of admissible spherical curves, and spacelike/null-acceleration witnesses.

**Sources**: [Kupeli 1996](https://doi.org/10.1007/978-94-015-8761-7), *Singular Semi-Riemannian Geometry*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Divjak & Milin Šipuš 2002](https://doi.org/10.1023/a:1022821824927), *Special curves on ruled surfaces in Galilean and pseudo-Galilean spaces*; [Divjak & Milin Šipuš 2007](https://doi.org/10.1007/s10474-007-6171-x), *Some special surfaces in the pseudo-Galilean space*; [Milin Šipuš & Divjak 2012](https://doi.org/10.1155/2012/375264), *Surfaces of Constant Curvature in the Pseudo-Galilean Space*


### Newton Polyhedron Dual Fan and Affine Cone Orbit Stratification Bridge

`PaperLib.Geometry.Affine.ToricNewtonFanInterop.NewtonFanOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/ToricNewtonFanInterop/NewtonFanOrbit.lean) · 33 public theorems · 4 definitions · 1,034 lines

Bridges the real Newton polyhedron dual-fan theory (`PaperLib.Geometry.Toric.NewtonPolyhedron`) with the complex analytic affine toric cone orbit theory (`TauCeti.Toric`), proved entirely under standard Lean axioms:

- **Support-function superadditivity and minimizing-face additivity**: `dualSupportMin` is superadditive (equivalently, `-dualSupportMin` is sublinear) and positively homogeneous on `orthant n`, antitone in the exponent support `B`, and additive on a pair `(v, w)` if and only if their minimizing faces intersect, in which case `newtonFaceOfVector P (v + w)` equals the intersection.
- **Exposed-face and dual-cone Galois order isomorphism**: `PaperLib.Geometry.ToricNewtonFanInterop.exposedFaceOfCone` and `newtonDualCone` form an order-reversing bijection `PaperLib.Geometry.ToricNewtonFanInterop.newtonExposedFaceOrderIsoCone` between nonempty exposed faces of `Γ(B)` (ordered by reverse inclusion) and cones of `newtonDualFan hB`.
- **Exact tangent-normal orthogonality and complementary dimensions**: for every nonempty exposed face `F` of `Γ(B)`, the tangent direction subspace equals the dot-product orthogonal complement of `newtonDualCone Γ F`, giving `dim(F) + dim(newtonDualCone Γ F) = n`; in particular, every vertex normal cone is full-dimensional (`finrank = n`) and contains every exposing vector in its topological interior.
- **Affine cone orbit codimension and Newton face dimension match**: for any regular cone `σ` of an integral lattice `i : N →+ V` and face `F : σ.Face`, the complex dimension of the orbit model space and the real span dimension of `F` sum to `finrank ℤ N`, linking directly to `affineConeOrbitHomeomorph` and `affineConeOrbitAmbient`. When `σ ∈ (newtonDualFan hB).cones` is regular, the complex orbit dimension equals the real dimension of `exposedFaceOfCone Γ F`.
- **Order-preserving orbit stratification by Newton faces**: for a regular cone `σ ∈ (newtonDualFan hB).cones`, `PaperLib.Geometry.ToricNewtonFanInterop.newtonFaceToConeFace` identifies exposed faces of `Γ(B)` containing `exposedFaceOfCone Γ σ` (with reverse inclusion) with `σ.Face`, yielding a pairwise disjoint torus-orbit stratification of the affine toric chart whose closure order agrees with face inclusion (`O(E₁) ⊆ closure (O(E₂)) ↔ E₁ ⊆ E₂`).

**Main definitions**

- `PaperLib.Geometry.ToricNewtonFanInterop.exposedFaceOfCone`: exposed face of `P ⊆ ℝⁿ` cut out by a pointed cone `σ`.
- `PaperLib.Geometry.ToricNewtonFanInterop.newtonExposedFaceOrderIsoCone`: order isomorphism between nonempty exposed faces of `Γ(B)` (with reverse inclusion) and cones of `newtonDualFan hB`.
- `PaperLib.Geometry.ToricNewtonFanInterop.newtonFaceToConeFace`: order isomorphism between exposed faces of `Γ(B)` containing `exposedFaceOfCone Γ σ` (with reverse inclusion) and `σ.Face`.

**Main results**

- `PaperLib.Geometry.ToricNewtonFanInterop.dualSupportMin_sublinear_add`, `PaperLib.Geometry.ToricNewtonFanInterop.dualSupportMin_zero`, `PaperLib.Geometry.ToricNewtonFanInterop.dualSupportMin_smul`, `PaperLib.Geometry.ToricNewtonFanInterop.dualSupportMin_mono_subset`, `PaperLib.Geometry.ToricNewtonFanInterop.dualSupportMin_add_eq_iff`, `PaperLib.Geometry.ToricNewtonFanInterop.dualSupportMin_add_eq_of_mem_dualConeOfPoint`, `PaperLib.Geometry.ToricNewtonFanInterop.newtonFaceOfVector_add_eq_inter_of_nonempty`: support-function superadditivity, homogeneity, monotonicity, and face-sum identities.
- `PaperLib.Geometry.ToricNewtonFanInterop.exposedFace_orderReversing_dualCone`, `PaperLib.Geometry.ToricNewtonFanInterop.exposedFaceOfCone_newtonDualCone`, `PaperLib.Geometry.ToricNewtonFanInterop.newtonDualCone_exposedFaceOfCone`, `PaperLib.Geometry.ToricNewtonFanInterop.isExposedFace_exposedFaceOfCone`, `PaperLib.Geometry.ToricNewtonFanInterop.exposedFace_eq_iff_newtonDualCone_eq`: Galois inversion and order-reversing correspondence between exposed faces and dual cones.
- `PaperLib.Geometry.ToricNewtonFanInterop.exposedFace_tangentSpan_eq_dualCone_orth`, `PaperLib.Geometry.ToricNewtonFanInterop.exposedFace_dim_add_dualCone_dim`, `PaperLib.Geometry.ToricNewtonFanInterop.vertexNormalCone_mem_interior`, `PaperLib.Geometry.ToricNewtonFanInterop.vertexNormalCone_span_eq_top`, `PaperLib.Geometry.ToricNewtonFanInterop.vertexNormalCone_fullDimensional`: exact tangent-normal orthogonality, complementary dimensions, and full-dimensional vertex normal cones.
- `PaperLib.Geometry.ToricNewtonFanInterop.affineConeOrbit_dim_add_faceSpanDim`, `PaperLib.Geometry.ToricNewtonFanInterop.affineConeOrbit_codim_eq_coneSpanDim`, `PaperLib.Geometry.ToricNewtonFanInterop.affineConeOrbitAmbient_isOpenEmbedding_and_codim`, `PaperLib.Geometry.ToricNewtonFanInterop.affineConeOrbit_dim_eq_newtonFace_dim`, `PaperLib.Geometry.ToricNewtonFanInterop.newtonDualFan_coneOrbit_stratification`: regular affine cone orbit codimension, Newton face dimension match, and orbit stratification.
- `PaperLib.Geometry.ToricNewtonFanInterop.dualSupportMin_trinomialWitness_strict_superadd`, `PaperLib.Geometry.ToricNewtonFanInterop.vertexNormalCone_fullDimensional_trinomialWitness_11`, `PaperLib.Geometry.ToricNewtonFanInterop.exposedFace_orderReversing_trinomialWitness_11_12`, `PaperLib.Geometry.ToricNewtonFanInterop.orthantWitness_affineConeOrbit_codim_and_stratification`: planar trinomial and regular 2D orthant non-vacuity theorems.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*


### Affine Orbit Boundaries, Translation Actions, and Orbit Saturations

`PaperLib.Geometry.Affine.TorusOrbitSaturationInterop.OrbitBoundarySaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Affine/TorusOrbitSaturationInterop/OrbitBoundarySaturation.lean) · 64 public theorems · 5 definitions · 1,287 lines

This module bridges scheme-theoretic group actions (`TauCeti.SchemeAction`) and point-set orbit saturation (`MulAction.orbitSaturation`) under standard Lean axioms.

**Main themes**

- **Orbit, orbit closure, and orbit boundary decomposition (`TauCeti.SchemeAction`)**: disjoint union decomposition `orbit G x ∪ orbitBoundary G x = orbitClosure G x`, translation invariance under `[GrpObj G]`, and equivariant morphism transport along general, injective, closed, and homeomorphic equivariant morphisms.
- **General `MulAction.orbitSaturation` API**: Galois closure laws, idempotence, set-algebraic identities, `G`-equivariance and image transport along surjective homomorphisms, saturation with respect to geometric quotients (`PaperLib.Set.IsSaturated`), and openness, closedness, and closure preservation under topological actions.
- **Unification of `TauCeti.SchemeAction` orbits with `translationMulAction` and `MulAction.orbitSaturation`**: invariance and saturation fixed-point equations for `orbit`, `orbitClosure`, and `orbitBoundary`, containment of `translationMulAction` orbits, identification of closed points of a geometric orbit over an algebraically closed field with the `translationMulAction`-orbit of the base rational point, and closure equality via `JacobsonSpace.closure_inter_closedPoints_eq_closure`.
- **Concrete non-vacuity and separation witnesses**: positive and negative witnesses on `ℝ` under `ℤˣ` and `Multiplicative (ZMod 2)`, together with a concrete scheme-action witness over an algebraically closed field (`𝔾_{m, k}` scaling `𝔸¹_k`) exhibiting an open non-closed dense orbit with nonempty closed boundary alongside a closed orbit.

**Literature-linked results**

- *theorem, close match* — Decomposition of orbit closures into orbits and orbit boundaries, equivariant morphism transport, and orbit saturation fixed-point identities. (8 declarations; Mumford, Fogarty & Kirwan 1994; Borel 1991; Cox, Little & Schenck 2011)

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*


