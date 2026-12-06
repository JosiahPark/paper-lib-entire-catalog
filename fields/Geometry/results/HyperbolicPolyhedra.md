# Hyperbolic Polyhedra

Area `PaperLib.Geometry.HyperbolicPolyhedra` of DeepMind's PaperLib: 8 modules, 681 public theorems, 132 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Circumcircle` | 26 | Conformal Reflection and Circumcircle Intersection Angles |
| `DistanceLike` | 86 | Hyperbolic Distance-Like Functions and Link-Triangle Angle Calculus |
| `EpsteinPenner` | 87 | Epstein–Penner Convex Hulls, De Sitter Lifting, and Discrete Conformal Equivalence |
| `Horosphere` | 111 | Horospheres, Signed Distances, and Ideal Triangle Horocycle Arcs on the Hyperboloid |
| `IdealTetrahedron` | 85 | Ideal Hyperbolic Tetrahedra, Anharmonic Symmetries, and Milnor's Angle-Sum Formula |
| `PrismVolume` | 124 | Semi-Ideal Prism Volume, Generalized Schläfli Variation, and Leibon Angle Structures |
| `SurfaceTriangulation` | 77 | Combinatorial Ideal Triangulations and Concave Variational Criteria |
| `TrapezoidPrism` | 85 | Hyperbolic Trapezoids, Semi-Ideal Prisms, and Dihedral Right Triangles |

### Conformal Reflection and Circumcircle Intersection Angles

`PaperLib.Geometry.HyperbolicPolyhedra.Circumcircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperbolicPolyhedra/Circumcircle.lean) · 26 public theorems · 7 definitions · 439 lines

Conformal reflection across chords and circumcircle intersection-angle characterizations of Delaunay convexity, strict convexity, and cocircularity on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `TauCeti.Hyperboloid.rot90H2`, `TauCeti.Hyperboloid.reflectAcrossDir`, `TauCeti.Hyperboloid.reflectAcrossLine`, `TauCeti.Hyperboloid.circumcircleChordAngle`, `TauCeti.Hyperboloid.circumcircleIntersectionAngle`, `TauCeti.Hyperboloid.circumcircleIntersectionAngle_le_pi_iff`: 2D conformal reflections and circumcircle intersection-angle characterizations of Delaunay convexity and cocircularity.

**Literature-linked results**

- *theorem, close match* — Delaunay empty-circumcircle characterization via circumcircle intersection angles &lt;= pi and cocircularity at = pi. (4 declarations; Bobenko, Pinkall & Springborn 2015; Rivin 1994)

**Sources**: [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Rivin 1994](https://doi.org/10.2307/2118572), *Euclidean Structures on Simplicial Surfaces and Hyperbolic Volume*; [Leibon 2002](https://doi.org/10.2140/gt.2002.6.361), *Characterizing the Delaunay decompositions of compact hyperbolic surfaces*


### Hyperbolic Distance-Like Functions and Link-Triangle Angle Calculus

`PaperLib.Geometry.HyperbolicPolyhedra.DistanceLike` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperbolicPolyhedra/DistanceLike.lean) · 86 public theorems · 11 definitions · 968 lines

Real-analytic infrastructure for hyperbolic distance-like profiles $\rho(x) = \mathrm{arsinh}(b \cosh(x - a))$, concave piecewise distance-like functions, lower-boundary profiles $\sigma(x) = \mathrm{artanh}(b \cosh(x - a))$, and Euclidean link-triangle angle calculus.

**Main declarations**

- `TauCeti.Hyperboloid.distanceLike`, `TauCeti.Hyperboloid.IsDistanceLike`: distance-like profiles, smoothness, derivative, $1$-Lipschitz bound, asymptotics at $\pm\infty$, non-periodicity, crossing uniqueness, derivative comparison, and shared-asymptotic comparison.
- `TauCeti.Hyperboloid.PiecewiseDistanceLike`, `TauCeti.Hyperboloid.PiecewiseDistanceLike.eval`, `TauCeti.Hyperboloid.PiecewiseDistanceLike.pieceClosedInterval`: concave piecewise distance-like functions, piece domination off intervals, and comparison/rigidity under shared asymptotics.
- `TauCeti.Hyperboloid.lowerDistanceLikeDomain`, `TauCeti.Hyperboloid.lowerDistanceLike`: lower-boundary profiles $\sigma(x) = \mathrm{artanh}(b \cosh(x - a))$, derivative, crossing uniqueness, and derivative ordering.
- `TauCeti.Hyperboloid.linkTriangleCos`, `TauCeti.Hyperboloid.linkTriangleAngle`: Euclidean triangle cosine and angle, angle-sum identity, cotangent partial derivatives, smoothness, and uniform small-angle upper bound.
- `TauCeti.Hyperboloid.exists_isDistanceLike`, `TauCeti.Hyperboloid.exists_not_isDistanceLike`, `TauCeti.Hyperboloid.examplePiecewiseDistanceLike`, `TauCeti.Hyperboloid.linkTriangleAngle_equilateral`: non-vacuity and non-tautology witnesses.

**Literature-linked results**

- *theorem, close match* — Angle-sum identity and smooth partial-derivative formulas for Euclidean horosphere link triangles. (4 declarations; Leibon 2002; Ratcliffe 2006)

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Thurston 1997](https://openalex.org/W1494599013), *Three-Dimensional Geometry and Topology*; [Leibon 2002](https://doi.org/10.2140/gt.2002.6.361), *Characterizing the Delaunay decompositions of compact hyperbolic surfaces*


### Epstein–Penner Convex Hulls, De Sitter Lifting, and Discrete Conformal Equivalence

`PaperLib.Geometry.HyperbolicPolyhedra.EpsteinPenner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperbolicPolyhedra/EpsteinPenner.lean) · 87 public theorems · 10 definitions · 1,259 lines

Lorentzian and combinatorial geometry for Epstein–Penner convex-hull decompositions in Minkowski space `ℝ × E`, de Sitter tangent-plane lifting into `ℝ × EuclideanSpace ℝ (Fin 3)`, discrete conformal vertex scalings on `HyperbolicSurface.IdealTriangulation`, and local finiteness.

**Main declarations**

- `HyperbolicSurface.epsteinPennerRaySet`, `HyperbolicSurface.epsteinPennerHull`, `HyperbolicSurface.epsteinPennerLightlikeBoundary`, `HyperbolicSurface.epsteinPennerTimelikeBoundary`: Epstein–Penner hull, light-like and time-like boundaries, 3-dimensionality, and unique timelike-ray intersection.
- `HyperbolicSurface.IsSupportingTimelikeNormal`, `HyperbolicSurface.supportingFace`, `HyperbolicSurface.triangleSupportingNormal`: supporting normals, supporting faces, Heron's timelike criterion, and unique supporting normal of a non-concentric triple.
- `HyperbolicSurface.deSitterLift`: de Sitter lifting `ℝ × ℝ² → ℝ × ℝ³`, half-space containment, signed-distance and geometric tangency/separation bridges, and common tangent-plane criteria.
- `HyperbolicSurface.IsVertexScaling`, `HyperbolicSurface.AreConformalOnTriangulation`, `HyperbolicSurface.upperLength_le_of_rho_ge`, `HyperbolicSurface.finite_edgeSets_of_rho_lower_bound`: discrete conformal equivalence, semi-ideal prism weight bridges, and local finiteness.

**Literature-linked results**

- *theorem, close match* — Penner-length invariance under vertex scaling and finiteness of bounded-length edge sets under discrete length spectra. (4 declarations; Epstein & Penner 1988; Bobenko, Pinkall & Springborn 2015)

**Sources**: [Epstein & Penner 1988](https://doi.org/10.4310/jdg/1214441650), *Euclidean decompositions of noncompact hyperbolic manifolds*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Thurston 1997](https://openalex.org/W1494599013), *Three-Dimensional Geometry and Topology*


### Horospheres, Signed Distances, and Ideal Triangle Horocycle Arcs on the Hyperboloid

`PaperLib.Geometry.HyperbolicPolyhedra.Horosphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperbolicPolyhedra/Horosphere.lean) · 111 public theorems · 17 definitions · 1,198 lines

Coordinate-free Lorentzian geometry of the positive light cone, horospheres, horoballs, signed hyperbolic distances (point–horosphere, point–hyperplane, hyperplane–horosphere, and horosphere–horosphere), explicit closest-point projections, and decorated ideal and semi-ideal triangle horocycle-arc lengths on `TauCeti.hyperboloid E` over any real inner product space `E`, together with the canonical isometric embedding `embedH2ToH3` of `ℝ × EuclideanSpace ℝ (Fin 2)` into `ℝ × EuclideanSpace ℝ (Fin 3)`.

**Main declarations**

- `TauCeti.Hyperboloid.positiveLightCone`, `TauCeti.Hyperboloid.AreNonConcentric`, `TauCeti.Hyperboloid.horosphere`, `TauCeti.Hyperboloid.horoball`, `TauCeti.Hyperboloid.openHoroball`: positive light cone, non-concentric directions, horospheres, and closed/open horoballs.
- `TauCeti.Hyperboloid.sdistPointHorosphere`, `TauCeti.Hyperboloid.horosphereProj`, `TauCeti.Hyperboloid.sdistPointPlane`, `TauCeti.Hyperboloid.sdistPlaneHorosphere`, `TauCeti.Hyperboloid.planeHorosphereProj`, `TauCeti.Hyperboloid.sdistHorosphere`, `TauCeti.Hyperboloid.horospherePerpPt`: signed hyperbolic distances, explicit projections, minimization, and horoball/horosphere intersection criteria.
- `TauCeti.Hyperboloid.idealTriangleHorocycleArcSq`, `TauCeti.Hyperboloid.semiIdealRayLightVec`, `TauCeti.Hyperboloid.idealTriangleHorocycleArcSq_eq_exp`, `TauCeti.Hyperboloid.semiIdealTriangle_horocycleArcSq_eq`: squared horocycle arc lengths in decorated ideal and semi-ideal hyperbolic triangles.
- `TauCeti.Hyperboloid.embedH2ToH3`, `TauCeti.Hyperboloid.embedHyperboloidH2ToH3`, `TauCeti.Hyperboloid.unitNormalH2`: canonical totally geodesic embedding of the hyperbolic plane into hyperbolic `3`-space and non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Orthogonality of embedded H^2 planes in H^3 and positivity witness for decorated ideal-triangle horocycle arc lengths. (3 declarations; Epstein & Penner 1988; Ratcliffe 2006)

**Sources**: [Epstein & Penner 1988](https://doi.org/10.4310/jdg/1214441650), *Euclidean decompositions of noncompact hyperbolic manifolds*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Thurston 1997](https://openalex.org/W1494599013), *Three-Dimensional Geometry and Topology*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*


### Ideal Hyperbolic Tetrahedra, Anharmonic Symmetries, and Milnor's Angle-Sum Formula

`PaperLib.Geometry.HyperbolicPolyhedra.IdealTetrahedron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperbolicPolyhedra/IdealTetrahedron.lean) · 85 public theorems · 7 definitions · 1,359 lines

Flags: 1 formalization caveat

Analytic theory of the Lobachevsky function $\Lambda(\theta)$, sixfold anharmonic $S_3$ symmetries and Milnor's angle-sum formula for the Bloch–Wigner dilogarithm $D(z)$, Gieseking's constant $V_0 = 3\,\Lambda(\pi / 3) = 2\,\Lambda(\pi / 6)$, cyclic cross-ratio parameters $z' = (1-z)^{-1}$ and $z'' = 1 - z^{-1}$ ($z z' z'' = -1$), upper-half-plane positivity and unique maximization of ideal tetrahedron volume at the regular ideal tetrahedron $e^{i\pi/3}$, and oriented volume `HyperbolicSurface.idealTetraVolume` on `OnePoint ℂ` with $\mathrm{PGL}(2, \mathbb{C})$ / $\mathrm{PSL}(2, \mathbb{C})$ invariance, inversion/conjugation reversal, and $S_4$ symmetry, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `HyperbolicSurface.blochWignerOnePoint`: continuous extension of `TauCeti.Polylog.blochWigner` to `OnePoint ℂ`, vanishing at `∞`.
- `HyperbolicSurface.idealTetraVolume`: oriented hyperbolic volume of an ideal hyperbolic tetrahedron with ideal vertices on `OnePoint ℂ`.
- `PaperLib.Geometry.HyperbolicPolyhedra.giesekingConstant`: Gieseking's constant $3\,\Lambda(\pi / 3)$, the volume of the regular ideal hyperbolic tetrahedron.
- `PaperLib.Geometry.HyperbolicPolyhedra.idealTetraAngleVolume`: Milnor angle-sum hyperbolic volume $\Lambda(\arg z) + \Lambda(\arg(1 - z^{-1})) + \Lambda(\arg((1 - z)^{-1}))$.
- `PaperLib.Geometry.HyperbolicPolyhedra.crossRatioPrime`, `PaperLib.Geometry.HyperbolicPolyhedra.crossRatioDoublePrime`: cyclic anharmonic cross-ratio parameters $z' = (1 - z)^{-1}$ and $z'' = 1 - z^{-1}$.

**Main results**

- `HyperbolicSurface.continuous_lobachevsky`, `HyperbolicSurface.blochWigner_exp_two_mul_I`, `HyperbolicSurface.lobachevsky_pi_div_two`, `HyperbolicSurface.lobachevsky_pi`, `HyperbolicSurface.lobachevsky_periodic`, `HyperbolicSurface.lobachevsky_pi_sub`, `HyperbolicSurface.lobachevsky_two_mul`, `HyperbolicSurface.strictConcaveOn_lobachevsky`, `HyperbolicSurface.lobachevsky_pos_of_mem_Ioo`, `HyperbolicSurface.lobachevsky_neg_of_mem_Ioo`, `HyperbolicSurface.lobachevsky_le_lobachevsky_pi_div_six`
- `TauCeti.Polylog.blochWigner_inv_one_sub`, `TauCeti.Polylog.blochWigner_one_sub_inv`, `TauCeti.Polylog.blochWigner_sub_one_div`, `TauCeti.Polylog.blochWigner_div_sub_one`, `TauCeti.Polylog.arg_add_arg_one_sub_inv_add_arg_inv_one_sub`, `TauCeti.Polylog.blochWigner_eq_lobachevsky_arg`, `TauCeti.Polylog.blochWigner_pos_iff`, `TauCeti.Polylog.blochWigner_neg_iff`, `TauCeti.Polylog.blochWigner_eq_zero_iff`, `TauCeti.Polylog.blochWigner_exp_pi_div_three_mul_I`, `TauCeti.Polylog.abs_blochWigner_le_three_mul_lobachevsky_pi_div_three`
- `HyperbolicSurface.continuous_blochWignerOnePoint`, `HyperbolicSurface.idealTetraVolume_coe_zero_one_infty`, `HyperbolicSurface.idealTetraVolume_coe_coe_infty`, `HyperbolicSurface.idealTetraVolume_coe`, `HyperbolicSurface.idealTetraVolume_eq_zero_of_not_injective`, `HyperbolicSurface.idealTetraVolume_smul`, `HyperbolicSurface.idealTetraVolume_gl_smul`, `HyperbolicSurface.idealTetraVolume_psl_smul`, `HyperbolicSurface.idealTetraVolume_conj`, `HyperbolicSurface.idealTetraVolume_unitCircleInversion`, `HyperbolicSurface.idealTetraVolume_perm`, `HyperbolicSurface.abs_idealTetraVolume_le`
- `PaperLib.Geometry.HyperbolicPolyhedra.giesekingConstant_pos`, `PaperLib.Geometry.HyperbolicPolyhedra.giesekingConstant_eq_two_mul_lobachevsky_pi_div_six`, `PaperLib.Geometry.HyperbolicPolyhedra.idealTetraAngleVolume_eq_blochWigner`, `PaperLib.Geometry.HyperbolicPolyhedra.idealTetrahedron_crossRatio_tripleProd`, `PaperLib.Geometry.HyperbolicPolyhedra.exp_pi_div_three_re`, `PaperLib.Geometry.HyperbolicPolyhedra.exp_pi_div_three_im`, `PaperLib.Geometry.HyperbolicPolyhedra.exp_pi_div_three_im_pos`, `PaperLib.Geometry.HyperbolicPolyhedra.exp_pi_div_three_sq_sub_add_one`, `PaperLib.Geometry.HyperbolicPolyhedra.arg_exp_pi_div_three`, `PaperLib.Geometry.HyperbolicPolyhedra.blochWigner_eq_three_mul_lobachevsky_pi_div_three_iff`, `PaperLib.Geometry.HyperbolicPolyhedra.idealTetraAngleVolume_pos_of_im_pos`, `PaperLib.Geometry.HyperbolicPolyhedra.idealTetraAngleVolume_le_giesekingConstant`, `PaperLib.Geometry.HyperbolicPolyhedra.idealTetraAngleVolume_eq_giesekingConstant_iff`, `PaperLib.Geometry.HyperbolicPolyhedra.idealTetraAngleVolume_exp_pi_div_three_mul_I`

**Literature-linked results**

- *theorem, exact match* — Alternating S_4 symmetry, orientation sign characterization, and Milnor-Haagerup-Munkholm maximality of the regular ideal tetrahedron volume. (4 declarations; Milnor 1982; Zagier 2007)
- *theorem, close match* — Cyclic cross-ratio triple product z*z'*z'' = -1, reciprocal relations, upper-half-plane preservation, angle sum pi, and Milnor angle-sum volume decomposition. (1 declaration; Thurston 1979; Thurston 1997)
- *theorem, close match* — Global upper bound idealTetraAngleVolume z &lt;= 3*Lambda(pi/3) and uniqueness of the regular ideal tetrahedron z = exp(i*pi/3) as volume maximizer. (3 declarations; Milnor 1982; Zagier 2007)
- *theorem, narrower than source* — In hyperbolic n-space a simplex has maximal volume if and only if it is ideal and regular; the Lean theorems specialize uniqueness to dimension 3. (2 declarations; Haagerup & Munkholm 1981)

**Sources**: [Milnor 1982](https://doi.org/10.1090/s0273-0979-1982-14958-8), *Hyperbolic geometry: The first 150 years*; [Neumann & Zagier 1985](https://doi.org/10.1016/0040-9383(85)90004-7), *Volumes of hyperbolic three-manifolds*; [Zagier 2007](https://doi.org/10.1007/978-3-540-30308-4_1), *The Dilogarithm Function*; [Thurston 1997](https://openalex.org/W1494599013), *Three-Dimensional Geometry and Topology*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Haagerup & Munkholm 1981](https://doi.org/10.1007/bf02392865), *Simplices of maximal volume in hyperbolic n-space*


### Semi-Ideal Prism Volume, Generalized Schläfli Variation, and Leibon Angle Structures

`PaperLib.Geometry.HyperbolicPolyhedra.PrismVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperbolicPolyhedra/PrismVolume.lean) · 124 public theorems · 34 definitions · 1,240 lines

Analytic and combinatorial geometry of semi-ideal hyperbolic prisms $A_1A_2A_3B_3B_2B_1$ in $\mathbb{H}^3$, horosphere link-triangle dihedral angle variations, the Lobachevsky function $\Lambda(\theta)$ and Rivin--Leibon generalized Schläfli formula, single-prism Hilbert--Einstein first variation and Legendre-dual Hessian negative definiteness, and Leibon angle structures.

**Main declarations**

- `HyperbolicSurface.SemiIdealPrism`: semi-ideal prism `(l₁₂, l₂₃, l₃₁, r₁, r₂, r₃)` with horocycle arcs, lower edges, `IsAdmissible`, dihedral angles (`omega₁..₃`, `phi₁..₃`), swap invariance (`upperDihedralCos_eq_of_swap`, `phi₃_eq_at_vertex₂`), angle sums (`omega₁_add_phi₂_add_phi₃`), partial derivatives (`hasDerivAt_omega₁_r₁/₂/₃`), and `deriv_omega₁_r₂_eq_deriv_omega₂_r₁`.
- `HyperbolicSurface.lobachevsky`, `HyperbolicSurface.hasDerivAt_lobachevsky`, `HyperbolicSurface.SemiIdealPrism.volume`, `HyperbolicSurface.SemiIdealPrism.hasDerivAt_volume_r₁`, `HyperbolicSurface.prismHilbertEinstein`, `HyperbolicSurface.hasDerivAt_prismHilbertEinstein_iff_schlafli`, `HyperbolicSurface.quadraticForm_neg_of_legendreDual_inv`.
- `HyperbolicSurface.IdealTriangulation.edgesOf`, `HyperbolicSurface.IsDelaunayAngle`, `HyperbolicSurface.IsNonSingularAngle`, `HyperbolicSurface.IsFeasibleAngle`, `HyperbolicSurface.IsLeibonAngleAssignment`, `HyperbolicSurface.equilateralSemiIdealPrism`, `HyperbolicSurface.balancedGenusTwoTwoCuspTriangulation`.

**Literature-linked results**

- *theorem, close match* — Characterization and asymmetry obstruction for Leibon angle assignments together with equilateral prism and genus-two witnesses. (4 declarations; Leibon 2002; Rivin 1994)

**Sources**: [Rivin 1994](https://doi.org/10.2307/2118572), *Euclidean Structures on Simplicial Surfaces and Hyperbolic Volume*; [Leibon 2002](https://doi.org/10.2140/gt.2002.6.361), *Characterizing the Delaunay decompositions of compact hyperbolic surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Milnor 1982](https://doi.org/10.1090/s0273-0979-1982-14958-8), *Hyperbolic geometry: The first 150 years*


### Combinatorial Ideal Triangulations and Concave Variational Criteria

`PaperLib.Geometry.HyperbolicPolyhedra.SurfaceTriangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperbolicPolyhedra/SurfaceTriangulation.lean) · 77 public theorems · 22 definitions · 960 lines

Reusable Layer 3 combinatorial and analytic foundations for ideal triangulations of punctured oriented surfaces $S_{g, n}$ ($g > 1$, $n > 0$), prescribed cusp curvatures and discrete Gauss--Bonnet identities, diagonally dominated negative-definite Hessians, strict concavity from negative directional second derivatives, and variational uniqueness of interior maxima.

**Main declarations**

- `HyperbolicSurface.eulerChar`, `HyperbolicSurface.absEulerChar`, `HyperbolicSurface.idealTriangleCount`, `HyperbolicSurface.idealEdgeCount`: Euler characteristic and face/edge counts of ideal triangulations of $S_{g, n}$, with `eulerChar_neg`, `neg_eulerChar_eq`, `three_mul_idealTriangleCount_eq_two_mul_idealEdgeCount`, `idealTriangleCount_sub_idealEdgeCount_eq_eulerChar`, `idealTriangleCount_sub_idealEdgeCount_eq_neg_eulerChar`, `idealEdgeCount_sub_idealTriangleCount_eq_neg_eulerChar`, `six_le_idealTriangleCount`, and `nine_le_idealEdgeCount`.
- `HyperbolicSurface.TriangleSide`, `HyperbolicSurface.IdealTriangulation`: bundled combinatorial ideal triangulation of $S_{g, n}$ (allowing loops, multiple edges, and self-glued faces), with `IdealTriangulation.orientedEdgeReverse`, `IdealTriangulation.sideEquivOrientedEdge`, oriented edge partitions (`orientedEdgesFrom`, `properOrientedEdgesFrom`, `loopOrientedEdgesAt`, `directedProperEdges`), `card_corners_at_le`, and `hessian_row_sum_orientedEdges_identity`.
- `HyperbolicSurface.IsAdmissibleCurvature`, `HyperbolicSurface.isAdmissibleCurvature_iff`, `HyperbolicSurface.isAdmissibleCurvature_iff_sum_coneAngle_lt`, `HyperbolicSurface.isAdmissibleCurvature_zero`, `HyperbolicSurface.IdealTriangulation.sum_curvature_eq_two_pi_euler_add_area`, `HyperbolicSurface.IdealTriangulation.isAdmissibleCurvature_of_pos_area`: admissible prescribed cusp curvatures and discrete Gauss--Bonnet.
- `HyperbolicSurface.quadraticForm_eq_sub_sq_add_rowSum`, `HyperbolicSurface.quadraticForm_neg_of_offDiag_nonneg_of_rowSum_neg`, `HyperbolicSurface.strictConcaveOn_univ_of_deriv2_neg`, `HyperbolicSurface.strictConcaveOn_univ_of_hasDerivAt2_neg`, `HyperbolicSurface.lt_of_strictConcaveOn_of_isMaxOn_interior`, `HyperbolicSurface.strictConcaveOn_sub_lt_fderiv`, `HyperbolicSurface.existsUnique_critical_of_strictConcaveOn_of_isMaxOn_interior`, `HyperbolicSurface.existsUnique_fderiv_zero_of_strictConcaveOn_of_isMaxOn_interior`: negative definiteness of diagonally dominated symmetric matrices, strict concavity, and uniqueness of interior critical points.
- `HyperbolicSurface.genusTwoTwoCuspTriangulation`, `HyperbolicSurface.genusTwoThreeCuspTriangulation`, `HyperbolicSurface.genusTwoThreeCuspTriangulation_directedProperEdges_zero_two`, `HyperbolicSurface.isAdmissibleCurvature_witness`, `HyperbolicSurface.not_isAdmissibleCurvature_of_ge_two_pi`, `HyperbolicSurface.not_isAdmissibleCurvature_of_sum_le`: explicit nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Strict-concavity critical-point uniqueness criteria for variational angle-structure functionals and discrete Gauss-Bonnet admissibility bounds. (4 declarations; Rivin 1994; Bobenko, Pinkall & Springborn 2015)

**Sources**: [Rivin 1994](https://doi.org/10.2307/2118572), *Euclidean Structures on Simplicial Surfaces and Hyperbolic Volume*; [Leibon 2002](https://doi.org/10.2140/gt.2002.6.361), *Characterizing the Delaunay decompositions of compact hyperbolic surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Thurston 1997](https://openalex.org/W1494599013), *Three-Dimensional Geometry and Topology*


### Hyperbolic Trapezoids, Semi-Ideal Prisms, and Dihedral Right Triangles

`PaperLib.Geometry.HyperbolicPolyhedra.TrapezoidPrism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HyperbolicPolyhedra/TrapezoidPrism.lean) · 85 public theorems · 24 definitions · 1,340 lines

Hyperbolic geometry of ultraparallel and semi-ideal trapezoids, dihedral right-angled triangles for intersecting planes in $\mathbb{H}^3$, and small hyperbolic triangle angle-sum defect bounds on `TauCeti.hyperboloid`.

**Main declarations**

- `TauCeti.Hyperboloid.baseNormalH2`, `TauCeti.Hyperboloid.fermiPointH2`, `TauCeti.Hyperboloid.fermiIdealLightH2`, `TauCeti.Hyperboloid.upperGeodesicPointH2`, `TauCeti.Hyperboloid.upperGeodesicIdealH2`, `TauCeti.Hyperboloid.upperGeodesicIdealOppH2`: Fermi coordinates and upper ultraparallel geodesics in $\mathbb{H}^2$.
- `TauCeti.Hyperboloid.SemiIdealTrapezoid`, `TauCeti.Hyperboloid.semiIdealLowerEdge`, `TauCeti.Hyperboloid.semiIdealMinDist`, `TauCeti.Hyperboloid.trapezoidHorocycleArcSq`, `TauCeti.Hyperboloid.trapezoidHorocycleArc`, `TauCeti.Hyperboloid.sinh_dist_upperGeodesicPointH2`, `TauCeti.Hyperboloid.exp_sdistPlaneHorosphere_upperGeodesicIdealH2`, `TauCeti.Hyperboloid.existsUnique_semiIdealTrapezoid_params`, `TauCeti.Hyperboloid.idealTriangleHorocycleArcSq_fermiIdealLightH2`: finite, one-ideal, and semi-ideal trapezoid formulas, uniqueness, horocycle arcs, and partial derivatives.
- `TauCeti.Hyperboloid.dihedralPlaneNormal`, `TauCeti.Hyperboloid.dihedralLineProj`, `TauCeti.Hyperboloid.dihedralPlanePoint`, `TauCeti.Hyperboloid.sinh_hyperboloidDist_dihedralPlaneProjM2`: intersecting-plane right-triangle law of sines and strict monotonicity in $\mathbb{H}^3$.
- `TauCeti.Hyperboloid.hyperbolicLawCosAngle`, `TauCeti.Hyperboloid.hyperbolicLawAngle`, `TauCeti.Hyperboloid.sin_half_hyperbolicLawAngle_defect`, `TauCeti.Hyperboloid.exists_delta_hyperbolicTriangle_angle_sum_gt_pi_sub`: Cagnoli's half-defect formula and uniform angle-sum lower bounds for small hyperbolic triangles.

**Literature-linked results**

- *theorem, exact match* — Hyperbolic law of cosines for angles, strict angle-sum defect (&lt; pi), and quantitative small-triangle angle-sum convergence to pi. (4 declarations; Ratcliffe 2006; Beardon 1983)

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Leibon 2002](https://doi.org/10.2140/gt.2002.6.361), *Characterizing the Delaunay decompositions of compact hyperbolic surfaces*; [Thurston 1997](https://openalex.org/W1494599013), *Three-Dimensional Geometry and Topology*


