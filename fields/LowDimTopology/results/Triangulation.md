# Triangulation

Area `PaperLib.LowDimTopology.Triangulation` of DeepMind's PaperLib: 6 modules, 274 public theorems, 96 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HyperidealAngles` | 25 | Dihedral Angles, Polar Truncation Triangles, and Regular Hyperideal Tetrahedra |
| `HyperidealTetrahedron` | 68 | Beltrami–Klein Hyperideal Tetrahedra and Kojima Polar Truncation |
| `PachnerNormalSurfaceQ/Pachner14Subdivision` | 25 | Three-Dimensional Triangulation Euler Identity and Pachner `1 → 4` Subdivision |
| `PachnerNormalSurfaceQ/Pachner23Flip` | 7 | Gluing-Level Pachner `2 → 3` Bistellar Flip |
| `PachnerNormalSurfaceQ/PachnerNormalCone` | 92 | Kneser--Haken Normal Surface Matching Cone |
| `SolidTorusGluingInterop/SlopeLensBridge` | 57 | Solid-Torus Gluing Equivalence and Lens-Space Classification Bridge |

### Dihedral Angles, Polar Truncation Triangles, and Regular Hyperideal Tetrahedra

`PaperLib.LowDimTopology.Triangulation.HyperidealAngles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Triangulation/HyperidealAngles.lean) · 25 public theorems · 8 definitions · 821 lines

This module develops the dihedral-angle geometry of three-dimensional Beltrami–Klein hyperideal tetrahedra (`PaperLib.IdealTriangulation.HyperidealTetrahedron`) over `EuclideanSpace ℝ (Fin 3)`: interior face and edge dihedral angles, hyperboloid lifts of Kojima polar truncation points, the identification of each edge dihedral angle with the intrinsic hyperbolic vertex angle of the polar truncation triangle, strict vertex angle-sum and negative combinatorial-area inequalities (`∑ θᵢⱼ < π` and `∑ θᵢⱼ - π < 0`), and the explicit one-parameter regular hyperideal tetrahedron family including the `π / 4` witness.

**Main definitions**

- `PaperLib.IdealTriangulation.HyperidealTetrahedron.faceDihedralAngle`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.edgeDihedralAngle`: interior face and edge dihedral angles of a Beltrami–Klein hyperideal tetrahedron.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.truncationHyperboloidVertex`: hyperboloid lift of the Kojima polar truncation point along an edge.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.vertexAngleSum`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.vertexCombArea`: vertex dihedral angle sum and combinatorial normal-triangle area.
- `PaperLib.IdealTriangulation.regularHyperidealTetrahedron`, `PaperLib.IdealTriangulation.piDivFourHyperidealTetrahedron`: explicit regular one-parameter hyperideal tetrahedron family and the concrete `π / 4` witness.

**Main results**

- `PaperLib.IdealTriangulation.HyperidealTetrahedron.areIntersectingPolar_faceNormal`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.faceDihedralAngle_mem_Ioo`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.cos_faceDihedralAngle`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.edgeDihedralAngle_mem_Ioo`: intersecting face hyperplanes and strict `(0, π)` dihedral-angle bounds.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.edgeDihedralAngle_eq_hyperboloidAngle` (with noncollinearity of the polar truncation triangle): identification of edge dihedral angles with intrinsic hyperbolic vertex angles.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.vertexAngleSum_lt_pi`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.vertexCombArea_neg`: strict vertex angle-sum inequality and negative combinatorial area.
- `PaperLib.IdealTriangulation.cos_faceDihedralAngle_regularHyperidealTetrahedron`, `PaperLib.IdealTriangulation.faceDihedralAngle_piDivFourHyperidealTetrahedron`, `PaperLib.IdealTriangulation.vertexAngleSum_piDivFourHyperidealTetrahedron`, `PaperLib.IdealTriangulation.vertexCombArea_piDivFourHyperidealTetrahedron`: explicit dihedral angle evaluations on the regular family and the `π / 4` witness.

**Literature-linked results**

- *theorem, close match* — Interior dihedral angles θ_{ij} ∈ (0, π) of Beltrami–Klein hyperideal tetrahedra from outward Lorentzian face normals and identification with the intrinsic hyperbolic vertex angles of Kojima's orthogonal polar truncation triangle. (6 declarations; Kojima 2018)
- *theorem, close match* — Strict hyperbolic triangle angle-sum bound ∑ θ_{ij} &lt; π at every hyperideal vertex and the explicit 1-parameter family of regular hyperideal tetrahedra realizing dihedral angles such as π/4. (6 declarations; Frigerio & Petronio 2004)
- *theorem, related* — Strict negativity of the formal normal-triangle area ∑ θ_{ij} - π &lt; 0 induced by geometric hyperideal tetrahedra. (3 declarations; Luo & Tillmann 2008)

**Sources**: [Kojima 2018](https://doi.org/10.2969/aspm/02010093), *Polyhedral Decomposition of Hyperbolic 3-Manifolds with Totally Geodesic Boundary*; [Frigerio & Petronio 2004](https://doi.org/10.1090/s0002-9947-03-03378-6), *Construction and recognition of hyperbolic 3-manifolds with geodesic boundary*; [Luo & Tillmann 2008](https://doi.org/10.1090/s0002-9947-08-04301-8), *Angle structures and normal surfaces*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


### Beltrami–Klein Hyperideal Tetrahedra and Kojima Polar Truncation

`PaperLib.LowDimTopology.Triangulation.HyperidealTetrahedron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Triangulation/HyperidealTetrahedron.lean) · 68 public theorems · 8 definitions · 1,350 lines

This module develops the projective Beltrami–Klein and Lorentzian hyperboloid foundations of three-dimensional hyperideal tetrahedra over `EuclideanSpace ℝ (Fin 3)`, including exterior segment polarity, explicit polar edge truncation points, universe-polymorphic Lorentz-polar truncation cells, Kojima's polar orthogonality and uniqueness theorems, convexity, compactness, open-ball containment, nonempty topological interior, exact interior and frontier decomposition into hexagonal side faces and triangular polar truncation faces, and permutation invariance. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.IdealTriangulation.polarTruncationPoint`: intersection point of an exterior segment with the polar truncation hyperplane of its first endpoint.
- `PaperLib.IdealTriangulation.polarTruncationCell`: universe-polymorphic Lorentz-polar truncation cell intersecting a subset `K ⊆ E` with polar half-spaces of an exterior family.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron`: Beltrami–Klein hyperideal tetrahedron in `EuclideanSpace ℝ (Fin 3)` with four ultra-ideal vertices and outward unit spacelike face normals.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.ofVertices`: canonical construction from four affinely independent exterior vertices whose six open edges meet `Metric.ball 0 1`.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.reindex`: vertex and face reindexing by `Equiv.Perm (Fin 4)`.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.truncatedKleinRegion`: compact truncated Beltrami–Klein polyhedral region cut out by the four face and four polar half-spaces.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.hyperidealTruncationFace`: triangular polar truncation face cut out by `kleinHyperplane (polarUnitNormal (T.vertex i))`.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.hyperidealSideFace`: hexagonal side face cut out by `kleinHyperplane (T.faceNormal f)`.

**Main results**

- `PaperLib.IdealTriangulation.areUltraparallelPolar_polarUnitNormal_of_openSegment_meets_ball`: polar hyperplanes of exterior vertices joined by an edge meeting `Metric.ball 0 1` are ultraparallel.
- `PaperLib.IdealTriangulation.polarTruncationPoint_mem_ball`, `PaperLib.IdealTriangulation.polarTruncationPoint_mem_kleinHyperplane`: the polar truncation point lies on the polar hyperplane strictly inside `Metric.ball 0 1`.
- `PaperLib.IdealTriangulation.mem_polarTruncationCell`, `PaperLib.IdealTriangulation.convex_polarTruncationCell`, `PaperLib.IdealTriangulation.isCompact_polarTruncationCell`, `PaperLib.IdealTriangulation.polarTruncationCell_reindex`: inner-product characterization, convexity, compactness, monotonicity, and reindexing invariance of `polarTruncationCell`.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.faceNormal_eq_of_isSpacelikeUnit`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.ext`: uniqueness of outward face normals and extensionality on vertices.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.eq_polarUnitNormal_of_orthogonal_faces` (with polar orthogonality): Kojima's polar orthogonality and oriented uniqueness theorems.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.untruncatedKleinRegion_eq_convexHull`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.truncatedKleinRegion_eq_polarTruncationCell`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.convex_truncatedKleinRegion`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.isCompact_truncatedKleinRegion`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.truncatedKleinRegion_subset_ball`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.interior_truncatedKleinRegion_nonempty`: convexity, compactness, open-ball containment, and nonempty interior of the truncated region.
- `PaperLib.IdealTriangulation.HyperidealTetrahedron.hyperidealTruncationFace_pairwiseDisjoint`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.mem_interior_truncatedKleinRegion`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.frontier_truncatedKleinRegion_eq_union_faces`, `PaperLib.IdealTriangulation.HyperidealTetrahedron.truncatedKleinRegion_reindex`: pairwise disjointness of the four truncation faces, exact open-inequality interior characterization, frontier decomposition into side and truncation faces, and permutation equivariance.

**Literature-linked results**

- *theorem, close match* — Projective Beltrami–Klein hyperideal tetrahedra with ultra-ideal vertices outside the closed unit ball, Kojima's existence and uniqueness of the polar truncating hyperplane orthogonal to all three incident faces, and compactness/convexity inside B³. (12 declarations; Kojima 2018)
- *theorem, related* — Ultraparallelism of polar vertex hyperplanes when open ultra-ideal edges meet B³ and realization of the truncated tetrahedron as a compact geodesic polyhedron in B³. (2 declarations; Frigerio & Petronio 2004)
- *theorem, close match* — Universe-polymorphic Lorentz-polar truncation cells, hexagonal side faces and pairwise disjoint triangular polar truncation faces of Beltrami–Klein hyperideal tetrahedra, exact open-inequality interior characterization, frontier decomposition into the eight faces, and permutation equivariance. (8 declarations; Bao & Bonahon 2002; Fujii 1990; Ushijima 2006)

**Sources**: [Kojima 2018](https://doi.org/10.2969/aspm/02010093), *Polyhedral Decomposition of Hyperbolic 3-Manifolds with Totally Geodesic Boundary*; [Frigerio & Petronio 2004](https://doi.org/10.1090/s0002-9947-03-03378-6), *Construction and recognition of hyperbolic 3-manifolds with geodesic boundary*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Bao & Bonahon 2002](https://doi.org/10.24033/bsmf.2426), *Hyperideal polyhedra in hyperbolic 3-space*; [Fujii 1990](https://doi.org/10.3836/tjm/1270132267), *Hyperbolic 3-Manifolds with Totally Geodesic Boundary Which Are Decomposed into Hyperbolic Truncated Tetrahedra*; [Ushijima 2006](https://doi.org/10.1007/0-387-29555-0_13), *A Volume Formula for Generalised Hyperbolic Tetrahedra*


### Three-Dimensional Triangulation Euler Identity and Pachner `1 → 4` Subdivision

`PaperLib.LowDimTopology.Triangulation.PachnerNormalSurfaceQ.Pachner14Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Triangulation/PachnerNormalSurfaceQ/Pachner14Subdivision.lean) · 25 public theorems · 24 definitions · 1,464 lines

Combinatorial three-dimensional triangulation identities and the gluing-level Pachner `1 → 4` stellar subdivision on `LowDimTopology.GeneralisedTriangulation` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Three-dimensional Euler identity and vertex links**: codimension-one facet pairing `2 f₂(T) = 4 f₃(T)`, the vertex-link Euler sum `∑ v, χ(lk_T(v)) = 2 f₁(T) - 2 f₃(T)`, the vertex-link degree formula `f₀(lk_T(v)) = ∑ e, edgeEndpointCount T v e`, and `χ(T) = 0` when every vertex link has Euler characteristic `2`.
2. **Gluing-level Pachner `1 → 4` stellar subdivision**: explicit gluing construction `PaperLib.LowDimTopology.Triangulation.pachner14Subdivide`, preservation of `IsFacetClosed` and `IsFaceInjective`, exact $f$-vector transition `Δf = (1, 4, 6, 3)`, invariance of `χ` and spherical vertex links, and concrete `S³` triangulations `twoTetSphereThree` and `fiveTetSphereThree`.

**Main definitions**

- `PaperLib.LowDimTopology.Triangulation.cornerDelta`: indicator for a corner `(s, i)` lying in vertex equivalence class `v`.
- `PaperLib.LowDimTopology.Triangulation.subsimplexEndpointCount`, `PaperLib.LowDimTopology.Triangulation.edgeEndpointCount`: number of endpoints of a `1`-subsimplex or `1`-face lying in vertex equivalence class `v`.
- `PaperLib.LowDimTopology.Triangulation.pachner14Subdivide`: gluing-level Pachner `1 → 4` stellar subdivision replacing tetrahedron `s₀` by four tetrahedra around a new central vertex.
- `PaperLib.LowDimTopology.Triangulation.twoTetSphereThree`, `PaperLib.LowDimTopology.Triangulation.fiveTetSphereThree`: canonical two- and five-tetrahedron generalised triangulations of `S³`.

**Main results**

- `PaperLib.LowDimTopology.Triangulation.dim2_two_mul_faceNumber_one`, `PaperLib.LowDimTopology.Triangulation.eulerChar_dim2`, `PaperLib.LowDimTopology.Triangulation.eulerChar_dim2_add_subdiv`, `PaperLib.LowDimTopology.Triangulation.eulerChar_dim3`: two- and three-dimensional $f$-vector and Euler characteristic identities.
- `PaperLib.LowDimTopology.Triangulation.threeDim_two_mul_faceNumber_two`, `PaperLib.LowDimTopology.Triangulation.threeDim_faceNumber_two_eq_two_mul_three`, `PaperLib.LowDimTopology.Triangulation.threeDim_faceNumber_two_eq_two_mul`, `PaperLib.LowDimTopology.Triangulation.threeDim_sum_eulerChar_vertexLink`, `PaperLib.LowDimTopology.Triangulation.threeDim_eulerChar_eq_zero_of_vertexLink_sphere`: facet pairing, vertex-link Euler sum, and three-manifold Euler vanishing under spherical links.
- `PaperLib.LowDimTopology.Triangulation.vertexLink_faceNumber_zero_eq_sum_edgeEndpointCount`: identification of `f₀(lk_T(v))` with the sum of edge-endpoint multiplicities at `v`.
- `PaperLib.LowDimTopology.Triangulation.pachner14Subdivide_isFacetClosed`, `PaperLib.LowDimTopology.Triangulation.pachner14Subdivide_isFaceInjective`, `PaperLib.LowDimTopology.Triangulation.pachner14Move_fVector`, `PaperLib.LowDimTopology.Triangulation.pachner14Move_preservesEuler_linkSphere`: validity preservation, $f$-vector transition, and Euler/spherical-link invariance under the gluing-level `1 → 4` move.
- `PaperLib.LowDimTopology.Triangulation.twoTetSphereThree_fVector_and_eulerChar`, `PaperLib.LowDimTopology.Triangulation.twoTetSphereThree_vertexLink_eulerChar`, `PaperLib.LowDimTopology.Triangulation.fiveTetSphereThree_isFacetClosed`, `PaperLib.LowDimTopology.Triangulation.fiveTetSphereThree_isFaceInjective`, `PaperLib.LowDimTopology.Triangulation.fiveTetSphereThree_euler_and_links`: verification of `twoTetSphereThree` and `fiveTetSphereThree`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


### Gluing-Level Pachner `2 → 3` Bistellar Flip

`PaperLib.LowDimTopology.Triangulation.PachnerNormalSurfaceQ.Pachner23Flip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Triangulation/PachnerNormalSurfaceQ/Pachner23Flip.lean) · 7 public theorems · 17 definitions · 1,459 lines

Explicit gluing-level construction of the three-dimensional Pachner `2 → 3` bistellar flip on `LowDimTopology.GeneralisedTriangulation` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- `PaperLib.LowDimTopology.Triangulation.pachner23Flip`: replaces two distinct tetrahedra sharing a facet by three tetrahedra around a new central edge via outer-port conjugation and inner-facet swapping.
- Preservation of `IsFacetClosed` and `IsFaceInjective`.
- Exact $f$-vector transition `Δf = (0, 1, 2, 1)`, invariance of Euler characteristic and spherical vertex links, and the derived three-tetrahedron `S³` witness `threeTetSphereThree`.

**Main definitions**

- `PaperLib.LowDimTopology.Triangulation.pachner23Flip`: gluing-level Pachner `2 → 3` bistellar flip on a shared facet between two distinct tetrahedra.
- `PaperLib.LowDimTopology.Triangulation.threeTetSphereThree`: three-tetrahedron generalised triangulation of `S³` obtained from `twoTetSphereThree` via `pachner23Flip`.

**Main results**

- `PaperLib.LowDimTopology.Triangulation.pachner23Flip_isFacetClosed`, `PaperLib.LowDimTopology.Triangulation.pachner23Flip_isFaceInjective`: validity preservation under the gluing-level `2 → 3` flip.
- `PaperLib.LowDimTopology.Triangulation.pachner23Move_fVector`: exact $f$-vector transition `Δf = (0, 1, 2, 1)`.
- `PaperLib.LowDimTopology.Triangulation.pachner23Move_preservesEuler_linkSphere`: invariance of Euler characteristic and spherical vertex links, and `χ(T') = 0` for spherical links.
- `PaperLib.LowDimTopology.Triangulation.threeTetSphereThree_isFacetClosed`, `PaperLib.LowDimTopology.Triangulation.threeTetSphereThree_isFaceInjective`, `PaperLib.LowDimTopology.Triangulation.threeTetSphereThree_euler_and_links`: verification of `threeTetSphereThree`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


### Kneser--Haken Normal Surface Matching Cone

`PaperLib.LowDimTopology.Triangulation.PachnerNormalSurfaceQ.PachnerNormalCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Triangulation/PachnerNormalSurfaceQ/PachnerNormalCone.lean) · 92 public theorems · 22 definitions · 1,097 lines

Kneser--Haken normal surface theory on `LowDimTopology.GeneralisedTriangulation` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Seven-coordinate normal disk system (`PaperLib.LowDimTopology.Triangulation.NormalDiskType`, `PaperLib.LowDimTopology.Triangulation.NormalCoord`), normal matching cone (`PaperLib.LowDimTopology.Triangulation.normalMatchingCone`), and finite Hilbert basis generation via Dickson's lemma (`PaperLib.LowDimTopology.Triangulation.normalSurface_matchingCone_hilbertBasis`, `PaperLib.LowDimTopology.Triangulation.normalMatchingCone_fg`).
- Combinatorial normal Euler characteristic (`PaperLib.LowDimTopology.Triangulation.normalEulerChar`), evenness of double arc counts (`PaperLib.LowDimTopology.Triangulation.two_dvd_normalArcDoubleCount`), additivity of the normal Euler characteristic (`PaperLib.LowDimTopology.Triangulation.normalEulerChar_add`), quadrilateral compatibility (`PaperLib.LowDimTopology.Triangulation.QuadCompatible`, `PaperLib.LowDimTopology.Triangulation.QuadPairCompatible`), and Haken sum additivity (`PaperLib.LowDimTopology.Triangulation.quadrilateralCompatibility_disjointAdd`).
- Vertex-linking normal surfaces (`PaperLib.LowDimTopology.Triangulation.vertexLinkNormalCoord_spec`) and quadrilateral-bearing normal `2`-spheres on `twoTetSphereThree` (`PaperLib.LowDimTopology.Triangulation.twoTetQuadSphere_spec`).

**Main definitions**

- `PaperLib.LowDimTopology.Triangulation.NormalDiskType`, `PaperLib.LowDimTopology.Triangulation.NormalCoord`, `PaperLib.LowDimTopology.Triangulation.quadOfPair`, `PaperLib.LowDimTopology.Triangulation.normalArcWeight`: seven normal disk coordinates and arc weights.
- `PaperLib.LowDimTopology.Triangulation.normalMatchingCone`, `PaperLib.LowDimTopology.Triangulation.normalHilbertBasis`: normal matching cone and its additively indecomposable Hilbert basis.
- `PaperLib.LowDimTopology.Triangulation.normalEdgeWeight`, `PaperLib.LowDimTopology.Triangulation.normalFaceCount`, `PaperLib.LowDimTopology.Triangulation.normalEdgeCount`, `PaperLib.LowDimTopology.Triangulation.normalVertexCount`, `PaperLib.LowDimTopology.Triangulation.normalEulerChar`: combinatorial normal surface Euler characteristic.
- `PaperLib.LowDimTopology.Triangulation.QuadCompatible`, `PaperLib.LowDimTopology.Triangulation.QuadPairCompatible`, `PaperLib.LowDimTopology.Triangulation.vertexLinkNormalCoord`, `PaperLib.LowDimTopology.Triangulation.twoTetQuadSphere`: quadrilateral compatibility and vertex- linking / quadrilateral normal spheres.

**Main results**

- `PaperLib.LowDimTopology.Triangulation.normalSurface_matchingCone_hilbertBasis`, `PaperLib.LowDimTopology.Triangulation.normalMatchingCone_fg`: Gordan's lemma (finiteness and additive generation of `normalMatchingCone T` by `normalHilbertBasis T`, yielding `AddSubmonoid.FG`).
- `PaperLib.LowDimTopology.Triangulation.subsimplexNormalEdgeWeight_eq_of_faceRel`: gluing invariance of normal edge weights for vectors in the matching cone.
- `PaperLib.LowDimTopology.Triangulation.two_dvd_normalArcDoubleCount`, `PaperLib.LowDimTopology.Triangulation.normalEulerChar_add`: evenness of normal arc double counts and additivity of `normalEulerChar` on `normalMatchingCone T`.
- `PaperLib.LowDimTopology.Triangulation.quadrilateralCompatibility_disjointAdd`: compatibility and Euler characteristic additivity under disjoint Haken summation.
- `PaperLib.LowDimTopology.Triangulation.vertexLinkNormalCoord_spec`: vertex-linking normal surfaces lie in the matching cone and realize `χ(lk_T(v))`.
- `PaperLib.LowDimTopology.Triangulation.twoTetQuadSphere_spec`: concrete quadrilateral normal `2`-sphere and Haken summation on `twoTetSphereThree`.

**Sources**: [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


### Solid-Torus Gluing Equivalence and Lens-Space Classification Bridge

`PaperLib.LowDimTopology.Triangulation.SolidTorusGluingInterop.SlopeLensBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Triangulation/SolidTorusGluingInterop/SlopeLensBridge.lean) · 57 public theorems · 17 definitions · 1,214 lines

This module develops the algebraic and topological bridge between `GL₂(ℤ)` solid-torus-to-solid- torus gluing matrices, framing changes on solid-torus neighborhoods, and the homeomorphism symmetries of 3-dimensional lens spaces `L(p, q)` under standard Lean axioms.

**Main declarations**

- `SolidTorusGluingEquiv`, `equivalence_solidTorusGluingEquiv`, `solidTorusGluingEquiv_one_iff`: double-coset-and-inversion equivalence relation on `GL₂(ℤ)` modulo the meridian parabolic subgroup `PaperLib.LowDimTopology.SolidTorus.meridianParabolic`.
- `glMatrixOfCoprime`, `solidTorusGluingEquiv_iff_zmod`, `solidTorusGluingEquiv_glMatrixOfCoprime_iff`: coprime gluing matrix representing `Prod.swap ∘ torusGluing p q s t h` and the complete modular classification `q₂ ≡ ±q₁` or `q₁ q₂ ≡ ±1 (mod |p|)`.
- `lensSpaceScaleHomeomorph`, `lensSpaceSwapHomeomorph`, `lensSpaceInvHomeomorph`, `lensSlope_inverseModP_gluingEquiv`: orientation-preserving homeomorphism `L(p, q) ≃ₜ L(p, q⁻¹)` together with the corresponding gluing-matrix equivalence.
- `conjSndComplexProd`, `lensSpaceConjSndHomeomorph`, `lensSlope_negation_orientationReverse`, `nonempty_homeomorph_lensSpace_of_zmod_pm_inv`: orientation-reversing homeomorphism `L(p, q) ≃ₜ L(p, -q)`, core orientation reversal and slope negation under `SolidTorus.conjDisc`, and the combined topological consequence of the modular classification.
- `lensSpaceOneZeroHomeomorphSphereThree`, `unknotMeridianSurgery_sphereThree_witness`, `unknotZeroSurgery_circleProdSphere_witness`, `lensSpaceTwoOneHomeomorphRealProjectiveThree`, `unknotTwoSurgery_realProjectiveThree_witness`, `lensSpace_seven_two_four_homeomorph`, `not_solidTorusGluingEquiv_five_one_two`, `isEmpty_homeomorph_lensSpace_two_three`: explicit low-order realizations (`S³`, `S¹ × S²`, `ℝP³`) and positive/negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Complete classification of double cosets P \ GL_2(Z) / P up to matrix inversion: q2 ≡ ±q1^{±1} (mod p), matched with orientation-preserving modular inversion and orientation-reversing slope negation homeomorphisms of L(p, q). (11 declarations; Rolfsen 1976; Brody 1960; Reidemeister 1935)
- *theorem, exact match* — Unknot Dehn-surgery identifications L(1, 0) ~= S^3, L(0, 1) ~= S^1 x S^2, L(2, 1) ~= RP^3, positive witness L(7, 2) ~= L(7, 4), and algebraic/topological separation witnesses. (9 declarations; Rolfsen 1976)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*; [Brody 1960](https://doi.org/10.2307/1969884), *The Topological Classification of the Lens Spaces*; [Reidemeister 1935](https://doi.org/10.1007/bf02940717), *Homotopieringe und Linsenräume*


