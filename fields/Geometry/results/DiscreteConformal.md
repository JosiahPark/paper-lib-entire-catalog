# Discrete Conformal

Area `PaperLib.Geometry.DiscreteConformal` of DeepMind's PaperLib: 24 modules, 1,182 public theorems, 258 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DelaunayAsymptotics` | 7 | Spoke-Laplacian Delaunay Angle Asymptotics and Kouřimská Surface Energy Convergence |
| `DiscreteConformality` | 68 | Gu–Luo–Sun–Wu Discrete Conformality, Penner Delaunay Cones, and Uniformization Sharpness |
| `EquilateralPolyhedralSurface` | 32 | Canonical Equilateral Polyhedral Metrics and Multi-Vertex Surface Witnesses |
| `EuclideanDegen` | 41 | Degeneration Structure and Topology of Euclidean Discrete Conformal Triangles |
| `EuclideanExtension` | 32 | Continuous Angle Extension, Boundary Blowup, and Extended Ricci Energy of Euclidean Triangles |
| `EuclideanTriangle` | 80 | Euclidean Single-Triangle Discrete Conformal Geometry |
| `EuclideanTriangleEnergy` | 60 | Euclidean Vertex-Scaling Admissibility and Luo--Bobenko--Pinkall--Springborn Triangle Energy |
| `GeodesicEmbedding` | 54 | Geodesic Embeddings of Triangulated Surfaces |
| `GeodesicStar` | 16 | Local Star Geometry, Interior Flatness, and Global Geodesic Homeomorphisms |
| `HyperbolicCirclePacking` | 22 | Hyperbolic Circle-Packing Jacobian Signs, Asymptotics, and Angle Decay |
| `HyperbolicDegen` | 76 | Hyperbolic Discrete Conformal Degeneration Regions and Admissible Space Topology |
| `HyperbolicEnergy` | 21 | Extended Hyperbolic Ricci Energy, $C^1$ Concave Extension, and Global Rigidity |
| `HyperbolicExtension` | 57 | Continuous Angle Extension, Boundary Blowup, and Asymptotic Decay of Hyperbolic Triangles |
| `HyperbolicJacobian` | 29 | Hyperbolic Triangle Jacobian Positivity and Circle-Packing Admissibility |
| `HyperbolicTriangle` | 97 | Hyperbolic Single-Triangle Discrete Conformal Geometry |
| `Orientation` | 31 | Surface Orientation Compatibility and Conjugate Polyhedral Metrics |
| `PoincareGeodesic` | 59 | Poincaré Disc Geodesics, Beltrami–Klein Bridge, and Hyperbolic Triangulations |
| `PolyhedralSurface` | 68 | Marked Polyhedral Metrics and Geodesic Delaunay Triangulations |
| `PolyhedralSurfaceEnergy` | 37 | Polyhedral Gauss–Bonnet, Luo's Surface Energy, Cotangent Hessian, and Kouřimská Propagation |
| `Surface` | 99 | Combinatorial Triangulated Surfaces, Discrete Gauss--Bonnet, and Conformal Weights |
| `SurfaceCurvature` | 40 | Global Surface Curvature, Gauss--Bonnet, and Polytope Inequalities |
| `SurfaceExamples` | 20 | Canonical Closed Orientable Surface Triangulations Across Euler-Characteristic Regimes |
| `SurfaceJacobian` | 35 | Global Surface Jacobians, Glickenstein--Thomas Boundary Estimate, and Calabi Potentials |
| `VertexScaling` | 101 | Piecewise-Linear Surface Metrics, Vertex Scaling, and One-Ring Maximum Principle |

### Spoke-Laplacian Delaunay Angle Asymptotics and Kouřimská Surface Energy Convergence

`PaperLib.Geometry.DiscreteConformal.DelaunayAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/DelaunayAsymptotics.lean) · 7 public theorems · 0 definitions · 641 lines

This module proves spoke-Laplacian cosine-telescoping asymptotics for vertex-scaled geodesic triangulations satisfying `GeodesicTriangulation.IsDelaunayAt`, removing the angle-convergence hypothesis in Kouřimská's theorem (`\label{thm:delaunay-spoke-laplacian-asymptotics}`), with `[Nontrivial]` witnesses on `tetraRibbonGraph.Vertex`.

**Main declarations**

- `DiscreteConformal.cos_add_cos_nonneg_of_nonneg_of_add_le_pi`
- `DiscreteConformal.GeodesicTriangulation.cos_dartOppAngle_add_nonneg_of_isDelaunayAt` - `DiscreteConformal.GeodesicTriangulation.kourimska_dartCornerAngle_of_tendsto_atTop_of_isDelaunayAt`
- `DiscreteConformal.GeodesicTriangulation.kourimska_dartCornerAngle_tendsto_of_isDelaunayAt`
- `DiscreteConformal.GeodesicTriangulation.kourimska_sum_faceEnergy_tendsto_of_isDelaunayAt`
- `DiscreteConformal.exists_divergent_isDelaunayAt_tetraGeodesicTriangulation`
- `DiscreteConformal.exists_isAdmissible_not_isDelaunayAt_tetraGeodesicTriangulation`

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Gu, Luo, Sun & Wu 2018](https://doi.org/10.4310/jdg/1527040872), *A discrete uniformization theorem for polyhedral surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Penner 1987](https://doi.org/10.1007/bf01223515), *The decorated Teichmüller space of punctured surfaces*


### Gu–Luo–Sun–Wu Discrete Conformality, Penner Delaunay Cones, and Uniformization Sharpness

`PaperLib.Geometry.DiscreteConformal.DiscreteConformality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/DiscreteConformality.lean) · 68 public theorems · 11 definitions · 1,308 lines

This module formalizes the orientation-preserving Gu–Luo–Sun–Wu discrete conformality equivalence relation on marked polyhedral metrics, separates oriented from unoriented Delaunay vertex-scaling steps via conjugate polyhedral metrics, establishes Penner positive-orthant coordinates and polyhedral Delaunay cones together with non-compactness of shift-invariant conformal cells, and proves multi-vertex constant-curvature base cases and hypothesis-sharpness counterexamples for Euclidean discrete uniformization under standard Lean axioms.

**Main declarations**

- `DiscreteConformal.equilateralSurfaceCast`, `DiscreteConformal.GeodesicTriangulation.markingTransition`, `DiscreteConformal.IsDelaunayVertexStep`, `DiscreteConformal.IsDelaunayVertexStep.localOrientation_eq`, `DiscreteConformal.IsDiscreteConformal`, `DiscreteConformal.IsDiscreteConformal.setoid`, `DiscreteConformal.IsDiscreteConformal.localOrientation_eq`, `DiscreteConformal.not_isDiscreteConformal_conjPolyhedralMetric`
- `DiscreteConformal.IsUnorientedDelaunayVertexStep`, `DiscreteConformal.IsUnorientedDiscreteConformal`, `DiscreteConformal.isUnorientedDiscreteConformal_conjPolyhedralMetric`
- `DiscreteConformal.PositiveOrthant`, `DiscreteConformal.pennerCoord`, `DiscreteConformal.pennerHomeomorph`, `DiscreteConformal.IsPennerPolyhedralCone`
- `DiscreteConformal.not_isBounded_of_nonempty_add_const`, `DiscreteConformal.not_isCompact_of_nonempty_add_const`, `DiscreteConformal.isEmpty_homeomorph_compact_of_nonempty_add_const`
- `DiscreteConformal.tetra_constant_curvature_uniformization`, `DiscreteConformal.genusTwo_constant_curvature_uniformization`, `DiscreteConformal.not_exists_triangulated_metric_of_sum_ne_two_pi_eulerChar`, `DiscreteConformal.not_exists_polyhedralMetric_of_two_pi_le`, `DiscreteConformal.GeodesicTriangulation.two_sub_vertexDegree_mul_pi_lt_scaledCurvature`, `DiscreteConformal.tetra_exists_gaussBonnet_target_unachievable_without_retriangulation`

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Gu, Luo, Sun & Wu 2018](https://doi.org/10.4310/jdg/1527040872), *A discrete uniformization theorem for polyhedral surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Penner 1987](https://doi.org/10.1007/bf01223515), *The decorated Teichmüller space of punctured surfaces*; [Springborn 2019](https://doi.org/10.1007/s00454-019-00132-8), *Ideal Hyperbolic Polyhedra and Discrete Uniformization*


### Canonical Equilateral Polyhedral Metrics and Multi-Vertex Surface Witnesses

`PaperLib.Geometry.DiscreteConformal.EquilateralPolyhedralSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/EquilateralPolyhedralSurface.lean) · 32 public theorems · 12 definitions · 1,445 lines

This module constructs canonical marked equilateral polyhedral metrics and Delaunay geodesic triangulations from finite connected ribbon-graph triangulations, exhibits concrete multi-vertex triangulations across all three Euler-characteristic regimes ($\chi = 2$, $\chi = 0$, $\chi = -2$), establishes the face-orientation API and open-face flat realization for equilateral triangulations, and provides non-vacuity and non-tautology witnesses on `[Nontrivial]` carriers:

1. **Multi-vertex triangulations across $\chi \in \{2, 0, -2\}$**:
- `DiscreteConformal.tetraRibbonGraph` (`4` vertices, `6` edges, `4` faces, $\chi = 2$)
- `DiscreteConformal.torusTriRibbonGraph` (`2` vertices, `6` edges, `4` faces, $\chi = 0$)
- `DiscreteConformal.genusTwoTriRibbonGraph` (`2` vertices, `12` edges, `8` faces, $\chi = -2$)
2. **Equilateral polyhedral metrics, Delaunay triangulations, and face orientation**:
- `DiscreteConformal.equilateralVertexEmbed`
- `DiscreteConformal.equilateralPolyhedralMetric`
- `DiscreteConformal.equilateralGeodesicTriangulation`
- `DiscreteConformal.isDelaunay_equilateralGeodesicTriangulation`
- `PaperLib.DiscreteConformal.not_isFaceOrientationPreserving_and_reversing`
- `PaperLib.DiscreteConformal.faceBarycenter`
- `PaperLib.DiscreteConformal.triFacePoint_faceBarycenter`
- `PaperLib.DiscreteConformal.triFacePoint_facePerm`
- `PaperLib.DiscreteConformal.triEuclidPoint_ones_shift`
- `PaperLib.DiscreteConformal.openFaceFlatRealization_equilateral`
- `PaperLib.DiscreteConformal.isFaceOrientationPreserving_equilateralGeodesicTriangulation`
3. **Non-vacuity and non-tautology witnesses**:
- `DiscreteConformal.flatPlaneMetric`
- `DiscreteConformal.not_isMarkedIsometric_flatPlaneMetric_scale_two`
- `DiscreteConformal.exists_not_isAdmissible_tetraGeodesicTriangulation`

**Main declarations**

- `DiscreteConformal.tetraRibbonGraph`
- `DiscreteConformal.torusTriRibbonGraph`
- `DiscreteConformal.genusTwoTriRibbonGraph`
- `DiscreteConformal.equilateralPolyhedralMetric`
- `DiscreteConformal.equilateralGeodesicTriangulation`
- `DiscreteConformal.isDelaunay_equilateralGeodesicTriangulation`
- `PaperLib.DiscreteConformal.not_isFaceOrientationPreserving_and_reversing`
- `PaperLib.DiscreteConformal.faceBarycenter`
- `PaperLib.DiscreteConformal.triFacePoint_faceBarycenter`
- `PaperLib.DiscreteConformal.triFacePoint_facePerm`
- `PaperLib.DiscreteConformal.triEuclidPoint_ones_shift`
- `PaperLib.DiscreteConformal.openFaceFlatRealization_equilateral`
- `PaperLib.DiscreteConformal.isFaceOrientationPreserving_equilateralGeodesicTriangulation`
- `DiscreteConformal.flatPlaneMetric`
- `DiscreteConformal.not_isMarkedIsometric_flatPlaneMetric_scale_two`
- `DiscreteConformal.exists_not_isAdmissible_tetraGeodesicTriangulation`

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Gu, Luo, Sun & Wu 2018](https://doi.org/10.4310/jdg/1527040872), *A discrete uniformization theorem for polyhedral surfaces*; [Rivin 1994](https://doi.org/10.2307/2118572), *Euclidean Structures on Simplicial Surfaces and Hyperbolic Volume*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*


### Degeneration Structure and Topology of Euclidean Discrete Conformal Triangles

`PaperLib.Geometry.DiscreteConformal.EuclideanDegen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/EuclideanDegen.lean) · 41 public theorems · 7 definitions · 1,353 lines

This module analyzes the complement and boundary structure of the Euclidean single-triangle admissible conformal factor space `{u : Fin 3 → ℝ | IsEuclidTriAdmissible ε η u}` under the weight structure condition `EuclidTriStructCond`, establishing the sign trichotomy of edge weights, pairwise disjointness of closed degeneration regions, real-analytic implicit threshold graphs, nonemptiness, path-connectedness, and simple connectedness of the admissible domain, together with the exact kernel and rank of the single-triangle angle Jacobian `euclidTriJacobian`.

**Main declarations**

- `DiscreteConformal.euclidDegenCoeff`, `DiscreteConformal.euclidDegenIdx`, `DiscreteConformal.euclidDegenRegion`: degeneration coefficients $A_q = \eta_q^2 - \varepsilon_{q+1}\varepsilon_{q+2}$, active degeneration index set, and closed degeneration regions $V_q$.
- `DiscreteConformal.EuclidTriStructCond.sign_trichotomy`, `DiscreteConformal.EuclidTriStructCond.at_most_one_neg`: sign restrictions on negative edge weights under `EuclidTriStructCond`.
- `DiscreteConformal.euclidDegenRegion_nonempty_iff`, `DiscreteConformal.euclidDegenRegion_pairwise_disjoint`, `DiscreteConformal.compl_euclidTriAdmissible_eq_iUnion`: characterization of nonempty degeneration regions and decomposition of the non-admissible set as $\bigsqcup_{q \in \Lambda} V_q$.
- `DiscreteConformal.euclidDegenThreshold`, `DiscreteConformal.mem_euclidDegenRegion_iff_le_threshold`, `DiscreteConformal.contDiff_euclidDegenThreshold`, `DiscreteConformal.analyticOnNhd_euclidDegenThreshold`, `DiscreteConformal.mem_interior_euclidDegenRegion_iff`, `DiscreteConformal.mem_frontier_euclidDegenRegion_iff`: real-analytic threshold function $\varphi_q(u_{q+1}, u_{q+2})$ cutting out $V_q = \{u \mid u_q \le \varphi_q(u_{q+1}, u_{q+2})\}$.
- `DiscreteConformal.isEuclidTriAdmissible_nonempty`, `DiscreteConformal.isPathConnected_euclidTriAdmissible`, `DiscreteConformal.isSimplyConnected_euclidTriAdmissible`, `DiscreteConformal.simplyConnectedSpace_euclidTriAdmissible`: nonemptiness, path-connectedness, and simple connectedness of the Euclidean admissible domain.
- `DiscreteConformal.euclidTriJacobian_mulVec_eq_zero_iff`, `DiscreteConformal.euclidTriJacobian_ker_eq_span_const`, `DiscreteConformal.rank_euclidTriJacobian`: single-triangle Jacobian kernel $\mathbb{R}\mathbf{1}$ and rank $2$.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Bobenko, Schröder, Sullivan & Ziegler 2008](https://doi.org/10.1007/978-3-7643-8621-4), *Discrete Differential Geometry*; [Glickenstein & Thomas 2017](https://doi.org/10.1016/j.aim.2017.08.043), *Duality structures and discrete conformal variations of piecewise constant curvature surfaces*; [Luo 2004](https://doi.org/10.1142/s0219199704001501), *Combinatorial Yamabe flow on surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*


### Continuous Angle Extension, Boundary Blowup, and Extended Ricci Energy of Euclidean Triangles

`PaperLib.Geometry.DiscreteConformal.EuclideanExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/EuclideanExtension.lean) · 32 public theorems · 7 definitions · 1,432 lines

Flags: 1 formalization caveat

This module establishes the boundary blowup of the Euclidean single-triangle angle Jacobian along each degeneration frontier $\partial V_i$, constructs Xu's global continuous extension `euclidAngleExt` of the inner angles from the admissible domain to all of $\mathbb{R}^3$, and proves that the extended single-triangle Ricci energy `euclidTriEnergyExt` is a globally $C^1$ concave potential satisfying $\nabla \mathcal{E}^E = \widetilde{\theta}$ and the uniform conformal shift law $\mathcal{E}^E(u + c\mathbf{1}) = \mathcal{E}^E(u) + c\pi$.

**Main declarations**

- `DiscreteConformal.euclidEdgeWeightNum_pos_on_frontier_degen`, `DiscreteConformal.tendsto_euclidEdgeWeight_atTop_of_frontier`, `DiscreteConformal.tendsto_euclidTriJacobian_offDiag_atBot_of_frontier`, `DiscreteConformal.tendsto_euclidTriJacobian_diag_atTop_of_frontier`: positivity of adjacent edge-weight numerators on $\partial V_i$ and $\pm\infty$ Jacobian blowup along $\partial V_i$.
- `DiscreteConformal.euclidAngleExt`, `DiscreteConformal.euclidAngleExt_eq_arccos_cosAngle`, `DiscreteConformal.continuous_euclidAngleExt`, `DiscreteConformal.euclidAngleExt_sum_eq_pi`: continuous extension $\widetilde{\theta}_i : \mathbb{R}^3 \to [0, \pi]$ with angle sum $\pi$.
- `DiscreteConformal.euclidTriEnergyExt`, `DiscreteConformal.euclidTriEnergyExt_sub_eq_lineIntegral`, `DiscreteConformal.hasFDerivAt_euclidTriEnergyExt`, `DiscreteConformal.contDiff_euclidTriEnergyExt`, `DiscreteConformal.concaveOn_euclidTriEnergyExt`, `DiscreteConformal.euclidTriEnergyExt_add_const`: path-independent $C^1$ globally concave extended Ricci energy and uniform conformal shift law.
- `DiscreteConformal.euclidAngleExt_eq_imp_diff_const`, `DiscreteConformal.not_lipschitzOnWith_euclidAngleExt`: local conformal rigidity and non-Lipschitz boundary behavior along $\partial V_i$ (Xu Remark 2.15).

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Bobenko, Schröder, Sullivan & Ziegler 2008](https://doi.org/10.1007/978-3-7643-8621-4), *Discrete Differential Geometry*; [Luo 2004](https://doi.org/10.1142/s0219199704001501), *Combinatorial Yamabe flow on surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Glickenstein & Thomas 2017](https://doi.org/10.1016/j.aim.2017.08.043), *Duality structures and discrete conformal variations of piecewise constant curvature surfaces*


### Euclidean Single-Triangle Discrete Conformal Geometry

`PaperLib.Geometry.DiscreteConformal.EuclideanTriangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/EuclideanTriangle.lean) · 80 public theorems · 11 definitions · 1,476 lines

This module develops the single-triangle Euclidean discrete conformal geometry of Glickenstein, Thomas, Zhang--Guo--Zeng--Luo--Yau--Gu, and Xu on a triangle with vertex set `Fin 3`, vertex weights $\varepsilon : \mathrm{Fin}\, 3 \to \{0, 1\}$, edge weights $\eta : \mathrm{Fin}\, 3 \to \mathbb{R}$ (where $\eta_k$ labels the edge opposite vertex $k$), and logarithmic conformal factors $u : \mathrm{Fin}\, 3 \to \mathbb{R}$.

**Main declarations**

- `DiscreteConformal.euclidEdgeLenSq`, `DiscreteConformal.euclidEdgeLen`: squared and unsigned Euclidean discrete conformal edge lengths $l_k^2 = \varepsilon_{k+1} e^{2 u_{k+1}} + \varepsilon_{k+2} e^{2 u_{k+2}} + 2 \eta_k e^{u_{k+1} + u_{k+2}}$ opposite vertex $k \in \mathrm{Fin}\, 3$.
- `DiscreteConformal.EuclidTriStructCond`: the vertex, edge, and face weight structure condition $\varepsilon_i \in \{0, 1\}$, $\varepsilon_{k+1}\varepsilon_{k+2} + \eta_k > 0$, and $\varepsilon_k \eta_k + \eta_{k+1}\eta_{k+2} \ge 0$.
- `DiscreteConformal.IsEuclidTriAdmissible`, `DiscreteConformal.isOpen_euclidTriAdmissible`: admissibility of $u$ (positive squared edge lengths and strict triangle inequalities), characterized by positivity of Heron's squared-area quantity `DiscreteConformal.euclidHeronSq` and shown to define an open subset of $\mathbb{R}^3$.
- `DiscreteConformal.euclidAngle`, `DiscreteConformal.euclidAngleSum_eq_pi`, `DiscreteConformal.euclidAngle_add_const`: inner Euclidean angles $\theta_i \in (0, \pi)$, their sum $\sum_i \theta_i = \pi$, and invariance under uniform conformal shifts $u \mapsto u + c \mathbf{1}$.
- `DiscreteConformal.euclidTriJacobian`, `DiscreteConformal.hasFDerivAt_euclidAngle`, `DiscreteConformal.contDiffOn_euclidAngle`, `DiscreteConformal.contDiffOn_euclidTriJacobian`: the symmetric $3 \times 3$ single-triangle Jacobian $M_{ij} = -\partial \theta_i / \partial u_j$, Fréchet differentiability, and smoothness on the admissible domain.
- `DiscreteConformal.euclidTriJacobian_posSemidef`, `DiscreteConformal.euclidTriJacobian_quadForm_pos_of_not_const`: under `EuclidTriStructCond` on admissible $u$, `euclidTriJacobian` is positive semi-definite with kernel $\mathbb{R}\mathbf{1}$.
- `DiscreteConformal.isEuclidTriAdmissible_of_thurston`, `DiscreteConformal.isEuclidTriAdmissible_of_circlePacking`, `DiscreteConformal.euclidTriJacobian_offDiag_nonpos_of_thurston`, `DiscreteConformal.euclidTriJacobian_offDiag_neg_of_circlePacking`, `DiscreteConformal.euclidTriJacobian_diag_pos_of_circlePacking`: Euclidean circle-packing unconditional admissibility and off-diagonal / diagonal sign properties.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Luo 2004](https://doi.org/10.1142/s0219199704001501), *Combinatorial Yamabe flow on surfaces*; [Rivin 1994](https://doi.org/10.2307/2118572), *Euclidean Structures on Simplicial Surfaces and Hyperbolic Volume*


### Euclidean Vertex-Scaling Admissibility and Luo--Bobenko--Pinkall--Springborn Triangle Energy

`PaperLib.Geometry.DiscreteConformal.EuclideanTriangleEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/EuclideanTriangleEnergy.lean) · 60 public theorems · 12 definitions · 1,437 lines

This module specializes the Euclidean single-triangle discrete conformal geometry of `PaperLib.Geometry.DiscreteConformal.EuclideanTriangle` to Luo's vertex scaling ($\varepsilon = (0, 0, 0)$ and $\eta_k = \overline{l}_k^2 / 2$), establishes the global continuity and symmetry laws of Milnor's Lobachevsky function `HyperbolicSurface.lobachevsky`, proves that the admissible vertex-scaling domain $\Omega(\overline{l})$ is homeomorphic to the open convex metric triangle cone (hence contractible and simply connected), constructs Luo's explicit single-triangle energy $F_{\overline{l}}$ alongside the Bobenko--Pinkall--Springborn logarithmic cone $\Omega_{\mathrm{log}}$, potential $f_{\mathrm{BPS}}$, and building block $h_{\overline{l}}$, computes $\nabla F_{\overline{l}}(u) = -\Theta(\overline{l}, u)$ and the $C^1$ path-integral representation, and establishes Kou\v{r}imsk\'{a}-type single-triangle degeneration exclusions, uniform energy bounds, and corner-angle limits.

**Main declarations**

- `DiscreteConformal.continuous_lobachevsky`, `DiscreteConformal.lobachevsky_pi_div_two`, `DiscreteConformal.lobachevsky_pi`, `DiscreteConformal.lobachevsky_add_pi`, `DiscreteConformal.lobachevsky_pi_sub`: global continuity, special values, $\pi$-periodicity, and reflection symmetry of Milnor's Lobachevsky function.
- `DiscreteConformal.vertexScalingWeight`, `DiscreteConformal.IsVertexScalingAdmissible`, `DiscreteConformal.vertexScalingAngle`, `DiscreteConformal.luoTriangleEnergy`, `DiscreteConformal.IsLogEdgeAdmissible`, `DiscreteConformal.logEdgeAngle`, `DiscreteConformal.bpsTrianglePotential`, `DiscreteConformal.bpsScaledLogSqLen`, `DiscreteConformal.bpsVertexScalingBlock`: vertex-scaling weights, admissibility, Luo's single-triangle energy, and Bobenko--Pinkall--Springborn potentials with permutation equivariance.
- `DiscreteConformal.MetricTriangleCone`, `DiscreteConformal.vertexScalingHomeomorph`, `DiscreteConformal.admissibleHomeomorphMetricCone`, `DiscreteConformal.contractibleSpace_vertexScalingAdmissible`, `DiscreteConformal.simplyConnectedSpace_vertexScalingAdmissible`: homeomorphism with the open convex metric triangle cone, contractibility, and simple connectivity of $\Omega(\overline{l})$.
- `DiscreteConformal.luoTriangleEnergy_zero`, `DiscreteConformal.hasFDerivAt_luoTriangleEnergy`, `DiscreteConformal.contDiffOn_luoTriangleEnergy`, `DiscreteConformal.luoTriangleEnergy_add_const`, `DiscreteConformal.bpsVertexScalingBlock_sub_luoTriangleEnergy`, `DiscreteConformal.luoTriangleEnergy_eq_neg_integral_along_path`: smoothness, gradient $-\Theta(\overline{l}, u)$, shift identity, constant difference with $h_{\overline{l}}$, and path-integral formula.
- `DiscreteConformal.not_isVertexScalingAdmissible_of_one_bdd_two_atTop`, `DiscreteConformal.abs_luoTriangleEnergy_le_of_two_bounded`, `DiscreteConformal.tendsto_vertexScalingAngle_zero_and_mul_zero_of_atTop`, `DiscreteConformal.tendsto_luoTriangleEnergy_of_two_tendsto_and_atTop`: single-triangle degeneration exclusion, uniform boundedness of $F_{\overline{l}}$, and limit behavior when two corners converge and one diverges to $+\infty$.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Luo 2004](https://doi.org/10.1142/s0219199704001501), *Combinatorial Yamabe flow on surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Rivin 1994](https://doi.org/10.2307/2118572), *Euclidean Structures on Simplicial Surfaces and Hyperbolic Volume*


### Geodesic Embeddings of Triangulated Surfaces

`PaperLib.Geometry.DiscreteConformal.GeodesicEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/GeodesicEmbedding.lean) · 54 public theorems · 9 definitions · 1,054 lines

This module develops the geometry of straight-line geodesic embeddings and geodesic homeomorphisms $\varphi : |T| \to E$ of abstract simplicial complexes into real inner product spaces $E$, including realized open/closed simplices and stars, affine independence of triangles, induced piecewise-linear metrics, planar triangle convex hulls and interiors, and 2D Lebesgue area.

**Main declarations**

- `DiscreteConformal.openSimplex`, `DiscreteConformal.closedStar`, `DiscreteConformal.openStar`, `DiscreteConformal.isOpen_openStar`, `DiscreteConformal.isCompact_closedStar`, `DiscreteConformal.closedStar_eq_iUnion_closedSimplex`, `DiscreteConformal.connected_oneSkeleton_of_connectedSpace`.
- `DiscreteConformal.IsGeodesicEmbedding`, `DiscreteConformal.IsGeodesicHomeomorphism`, `DiscreteConformal.IsGeodesicHomeomorphism.toHomeomorph`, `DiscreteConformal.inducedMetric`.
- `DiscreteConformal.IsGeodesicEmbedding.affineIndependent_triangle`, `DiscreteConformal.IsGeodesicEmbedding.isPLMetric_inducedMetric`.
- `DiscreteConformal.triBaryPoint`, `DiscreteConformal.triBaryPoint_apply`, `DiscreteConformal.continuous_triBaryPoint`, `DiscreteConformal.IsGeodesicEmbedding.triangleDet_ne_zero`, `DiscreteConformal.IsGeodesicEmbedding.half_abs_triangleDet_eq_triArea`.
- `DiscreteConformal.IsGeodesicEmbedding.image_openSimplex_eq_interior_convexHull`, `DiscreteConformal.IsGeodesicEmbedding.image_closedSimplex_eq_convexHull`, `DiscreteConformal.IsGeodesicEmbedding.disjoint_interior_convexHull_of_ne`, `DiscreteConformal.IsGeodesicEmbedding.volume_image_closedSimplex`, `DiscreteConformal.IsGeodesicEmbedding.volume_image_edge_eq_zero`.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Gu, Luo, Sun & Wu 2018](https://doi.org/10.4310/jdg/1527040872), *A discrete uniformization theorem for polyhedral surfaces*; [Penner 1987](https://doi.org/10.1007/bf01223515), *The decorated Teichmüller space of punctured surfaces*; [Springborn 2019](https://doi.org/10.1007/s00454-019-00132-8), *Ideal Hyperbolic Polyhedra and Discrete Uniformization*


### Local Star Geometry, Interior Flatness, and Global Geodesic Homeomorphisms

`PaperLib.Geometry.DiscreteConformal.GeodesicStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/GeodesicStar.lean) · 16 public theorems · 2 definitions · 1,446 lines

This module continues `PaperLib.Geometry.DiscreteConformal.GeodesicEmbedding`, establishing counterclockwise link orientation, vanishing discrete Gaussian curvature at interior vertices, local star openness, uniform degree bounds, interior link characterization, global finiteness and connectivity consequences for planar geodesic homeomorphisms, and concrete `[Nontrivial]` witnesses.

**Main declarations**

- `DiscreteConformal.IsGeodesicEmbedding.exists_ccw_cyclic_enum`, `DiscreteConformal.IsGeodesicEmbedding.discreteCurvature_eq_zero`, `DiscreteConformal.IsGeodesicEmbedding.card_neighbors_le_two_pi_div`.
- `DiscreteConformal.IsGeodesicEmbedding.image_openStar_subset_interior_image_closedStar`, `DiscreteConformal.IsGeodesicEmbedding.vertex_mem_interior_image_closedStar`.
- `DiscreteConformal.IsGeodesicEmbedding.card_neighbors_le_two_pi_div_add_one`, `DiscreteConformal.IsGeodesicEmbedding.isLinkCycle_of_mem_interior_range`.
- `DiscreteConformal.IsGeodesicHomeomorphism.isLinkCycle_of_isLocallyFiniteSurface`, `DiscreteConformal.IsGeodesicHomeomorphism.card_neighbors_le_two_pi_div`, `DiscreteConformal.IsGeodesicHomeomorphism.finite_vertices_mem_closedBall`, `DiscreteConformal.IsGeodesicHomeomorphism.finite_vertices_mem_ball`, `DiscreteConformal.IsGeodesicHomeomorphism.nonempty_vertices`, `DiscreteConformal.IsGeodesicHomeomorphism.infinite_vertices`, `DiscreteConformal.IsGeodesicHomeomorphism.countable_vertices`, `DiscreteConformal.IsGeodesicHomeomorphism.connected_oneSkeleton`.
- `DiscreteConformal.diskSingleTriangle_geodesicEmbedding_witnesses`.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Gu, Luo, Sun & Wu 2018](https://doi.org/10.4310/jdg/1527040872), *A discrete uniformization theorem for polyhedral surfaces*; [Penner 1987](https://doi.org/10.1007/bf01223515), *The decorated Teichmüller space of punctured surfaces*; [Rivin 1994](https://doi.org/10.2307/2118572), *Euclidean Structures on Simplicial Surfaces and Hyperbolic Volume*


### Hyperbolic Circle-Packing Jacobian Signs, Asymptotics, and Angle Decay

`PaperLib.Geometry.DiscreteConformal.HyperbolicCirclePacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/HyperbolicCirclePacking.lean) · 22 public theorems · 0 definitions · 1,142 lines

Single-triangle Thurston hyperbolic circle-packing ($\varepsilon \equiv 1$, $\eta_k \in (-1, 1]$) off-diagonal Jacobian sign and vanishing characterizations, Glickenstein–Thomas row-sum and quadratic-form decompositions, uniform positive two-sided asymptotic bounds for $r_a \ge R > 0$ on $e^{-2(r_0 + r_1 + r_2)} G(u)$, edge area-derivative terms, and Jacobian row sums, and single-triangle interior angle decay as $r_i \to +\infty$.

**Main declarations**

- `DiscreteConformal.hyperEdgeWeight_nonneg_of_thurston`, `DiscreteConformal.hyperTriJacobian_offDiag_nonpos_of_thurston`, `DiscreteConformal.hyperEdgeWeight_eq_zero_iff_of_thurston`, `DiscreteConformal.hyperTriJacobian_offDiag_eq_zero_iff_of_thurston`: off-diagonal nonpositivity $M_{ij} \le 0$ and exact vanishing characterization $M_{ij} = 0 \iff \eta_k = 1 \wedge \eta_i + \eta_j = 0$, together with strict negativity corollaries (`hyperTriJacobian_offDiag_neg_of_thurston_lt_one`, `hyperTriJacobian_offDiag_neg_of_circlePacking`).
- `DiscreteConformal.hyperTriJacobian_rowSum_eq_sum_offDiag`, `DiscreteConformal.hyperTriJacobian_rowSum_pos_of_thurston`, `DiscreteConformal.hyperTriJacobian_quadForm_eq_rowSum_add_laplacian`, `DiscreteConformal.hyperTriJacobian_quadForm_le_mul_rowSum`: Glickenstein–Thomas row-sum representation $\sum_j M_{ij} = \sum_{j \ne i} (-M_{ij})(\cosh l_{ij} - 1) > 0$, quadratic-form splitting $L = A + B$, and uniform upper bound $L \le (1 + 3 / C_0) A$.
- `DiscreteConformal.exp_neg_two_sum_mul_hyperGramDet_ge_of_thurston`, `DiscreteConformal.exp_neg_two_sum_mul_hyperGramDet_le_of_thurston`: uniform positive two-sided bounds on $e^{-2(r_0 + r_1 + r_2)} G(u)$ when $r_a \ge R > 0$.
- `DiscreteConformal.neg_hyperTriJacobian_mul_cosh_sub_one_ge_of_thurston`, `DiscreteConformal.neg_hyperTriJacobian_mul_cosh_sub_one_le_of_thurston`, `DiscreteConformal.hyperTriJacobian_rowSum_ge_of_thurston`, `DiscreteConformal.hyperTriJacobian_rowSum_le_of_thurston`: uniform positive two-sided bounds on $(-M_{ij})(\cosh l_{ij} - 1)$ and $\sum_j M_{ij} = \frac{\partial\,\mathrm{Area}}{\partial u_i}$ when $r_a \ge R > 0$.
- `DiscreteConformal.exists_radius_hyperAngle_lt_of_thurston`: single-triangle angle decay ($\theta_i < \varepsilon_{\mathrm{ang}}$ once $\mathrm{hyperRadiusOfU}(u_i) > R_2$).

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Thurston 1997](https://doi.org/10.1515/9781400865321), *Three-Dimensional Geometry and Topology, Volume 1*; [Chow & Luo 2003](https://doi.org/10.4310/jdg/1080835659), *Combinatorial Ricci Flows on Surfaces*; [Colin de Verdière 1991](https://doi.org/10.1007/bf01245096), *Un principe variationnel pour les empilements de cercles*; [Glickenstein & Thomas 2017](https://doi.org/10.1016/j.aim.2017.08.043), *Duality structures and discrete conformal variations of piecewise constant curvature surfaces*


### Hyperbolic Discrete Conformal Degeneration Regions and Admissible Space Topology

`PaperLib.Geometry.DiscreteConformal.HyperbolicDegen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/HyperbolicDegen.lean) · 76 public theorems · 12 definitions · 1,385 lines

Flags: 1 formalization caveat

Unified coordinate diffeomorphism $f \in \mathbb{R}^3 \leftrightarrow \{u \mid \mathrm{HyperParamValid}\, \varepsilon\, u\}$ and geometric-topological decomposition of the hyperbolic single-triangle admissible space $\Omega^H_{ijk}(\eta)$ and its real-analytically bounded degenerate regions $V_q$ across all vertex weights $\varepsilon \in \{0, 1\}^3$.

**Main declarations**

- `DiscreteConformal.hyperUOfF`, `DiscreteConformal.hyperFOfU`, `DiscreteConformal.analyticOnNhd_hyperUOfF`, `DiscreteConformal.analyticOnNhd_hyperFOfU`, `DiscreteConformal.hyperUOfFHomeomorph`: real-analytic strictly monotone mutual inverses identifying $f \in \mathbb{R}$ with $\{u \mid \varepsilon = 1 \to u < 0\}$ and induced product homeomorphism `(Fin 3 → ℝ) ≃ₜ {u : Fin 3 → ℝ | HyperParamValid ε u}`.
- `DiscreteConformal.hyperDegenCoeff`, `DiscreteConformal.hyperDegenIdx`, `DiscreteConformal.hyperDegenRegion`, `DiscreteConformal.hyperDegenRegionF`, `DiscreteConformal.hyperDegenThreshF`, `DiscreteConformal.hyperDegenThreshU`, `DiscreteConformal.analyticOnNhd_hyperDegenThreshF`, `DiscreteConformal.analyticOnNhd_hyperDegenThreshU`: degeneracy coefficients, active index set, degenerate regions, and real-analytic threshold hypersurfaces.
- `DiscreteConformal.hyperDegenRegion_eq_empty_of_nonpos`, `DiscreteConformal.hyperDegenRegionF_eq_empty_of_nonpos`, `DiscreteConformal.hyperDegenRegion_nonempty_iff`, `DiscreteConformal.hyperDegenRegionF_nonempty_iff`, `DiscreteConformal.hyperDegenRegion_pairwise_disjoint`, `DiscreteConformal.hyperDegenRegionF_pairwise_disjoint`, `DiscreteConformal.hyperParamValid_diff_hyperTriAdmissible`, `DiscreteConformal.compl_hyperTriAdmissibleF_eq_iUnion`, `DiscreteConformal.isOpen_hyperTriAdmissibleF`, `DiscreteConformal.hyperTriAdmissibleF_eq_hypographComplement`, `DiscreteConformal.isHyperTriAdmissible_nonempty`, `DiscreteConformal.isHyperTriAdmissibleF_nonempty`, `DiscreteConformal.isPathConnected_hyperTriAdmissible`, `DiscreteConformal.isPathConnected_hyperTriAdmissibleF`, `DiscreteConformal.isSimplyConnected_hyperTriAdmissibleF`, `DiscreteConformal.simplyConnectedSpace_hyperTriAdmissibleF`, `DiscreteConformal.isSimplyConnected_hyperTriAdmissible`, `DiscreteConformal.simplyConnectedSpace_hyperTriAdmissible`: emptiness when $A_q \le 0$, disjointness, openness, complement decomposition, nonemptiness, path-connectedness, and simple connectedness in both unified $f$-coordinates and $u$-coordinates.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Gu, Guo, Luo et al. 2018](https://doi.org/10.4310/jdg/1531188190), *A discrete uniformization theorem for polyhedral surfaces II*; [Glickenstein & Thomas 2017](https://doi.org/10.1016/j.aim.2017.08.043), *Duality structures and discrete conformal variations of piecewise constant curvature surfaces*; [Chow & Luo 2003](https://doi.org/10.4310/jdg/1080835659), *Combinatorial Ricci Flows on Surfaces*


### Extended Hyperbolic Ricci Energy, $C^1$ Concave Extension, and Global Rigidity

`PaperLib.Geometry.DiscreteConformal.HyperbolicEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/HyperbolicEnergy.lean) · 21 public theorems · 4 definitions · 739 lines

Constructs the line-integral hyperbolic single-triangle Ricci energy `hyperTriEnergy` and its extended potential `hyperTriEnergyExt` on $U_\varepsilon = \{u \mid \mathrm{HyperParamValid}\,\varepsilon\,u\}$ (along with its pullback `hyperTriEnergyExtF` to $f \in \mathbb{R}^3$), proves Luo's $C^1$ concave extension theorem (`hasFDerivAt_hyperTriEnergyExt`, `contDiffOn_hyperTriEnergyExt`, `concaveOn_hyperTriEnergyExt`), establishes global monotonicity and strict global triangle rigidity (`hyperAngleExt_inner_sub_neg_of_admissible`, `eq_of_hyperAngle_eq_hyperAngleExt`, `eq_of_hyperAngle_eq_hyperAngleExtF`), local strict concavity on $\Omega_u^H$ (`strictConcaveOn_hyperTriEnergyExt_of_subset_admissible`), non-Lipschitz boundary behavior (`not_lipschitzOnWith_hyperAngleExt`), and sharpness witnesses.

**Main declarations**

- `DiscreteConformal.hyperTriEnergy`, `DiscreteConformal.hyperTriEnergyExt`, `DiscreteConformal.hyperTriEnergyExtF`.
- `DiscreteConformal.hyperTriEnergyExt_sub_eq_lineIntegral`, `DiscreteConformal.hyperTriEnergyExt_sub_eq_hyperTriEnergy`, `DiscreteConformal.hasFDerivAt_hyperTriEnergyExt`, `DiscreteConformal.contDiffOn_hyperTriEnergyExt`, `DiscreteConformal.concaveOn_hyperTriEnergyExt`.
- `DiscreteConformal.hyperAngleExt_inner_sub_nonpos`, `DiscreteConformal.hyperAngleExt_inner_sub_neg_of_admissible`, `DiscreteConformal.eq_of_hyperAngle_eq_hyperAngleExt`, `DiscreteConformal.eq_of_hyperAngle_eq_hyperAngleExtF`.
- `DiscreteConformal.strictConcaveOn_hyperTriEnergyExt_of_subset_admissible`, `DiscreteConformal.not_lipschitzOnWith_hyperAngleExt`.
- `DiscreteConformal.strictConcaveOn_hyperTriEnergyExt_tangential`, `DiscreteConformal.not_strictConcaveOn_hyperTriEnergyExt_vertexScaling`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Gu, Guo, Luo et al. 2018](https://doi.org/10.4310/jdg/1531188190), *A discrete uniformization theorem for polyhedral surfaces II*; [Colin de Verdière 1991](https://doi.org/10.1007/bf01245096), *Un principe variationnel pour les empilements de cercles*; [Chow & Luo 2003](https://doi.org/10.4310/jdg/1080835659), *Combinatorial Ricci Flows on Surfaces*


### Continuous Angle Extension, Boundary Blowup, and Asymptotic Decay of Hyperbolic Triangles

`PaperLib.Geometry.DiscreteConformal.HyperbolicExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/HyperbolicExtension.lean) · 57 public theorems · 8 definitions · 1,090 lines

Flags: 1 formalization caveat

Establishes the boundary blowup of the hyperbolic single-triangle angle Jacobian along each active degeneration frontier $\partial V_i \cap U_\varepsilon$, constructs Xu's continuous angle extension `hyperAngleExt` on $U_\varepsilon = \{u \mid \mathrm{HyperParamValid}\,\varepsilon\,u\}$ (and `hyperAngleExtF` on $\mathbb{R}^3$), proves Xu's general-$\varepsilon$ edge-cosine comparability and asymptotic inner-angle decay as $f_i \to +\infty$, and provides concrete frontier and admissible witnesses.

**Main declarations**

- `DiscreteConformal.hyperUDom`, `DiscreteConformal.hyperBasepoint`, `DiscreteConformal.hyperUAdm`, `DiscreteConformal.hyperCoordHomeomorph`, `DiscreteConformal.mem_interior_hyperDegenRegion_iff`, `DiscreteConformal.mem_frontier_hyperDegenRegion_iff`, `DiscreteConformal.mem_interior_hyperDegenRegionF_iff`, `DiscreteConformal.mem_frontier_hyperDegenRegionF_iff`, `DiscreteConformal.hyperUOfF_mem_frontier_hyperDegenRegion_iff`.
- `DiscreteConformal.hyperEdgeWeightNum_pos_on_frontier_degen`, `DiscreteConformal.tendsto_hyperEdgeWeight_atTop_of_frontier`, `DiscreteConformal.tendsto_hyperTriJacobian_offDiag_atBot_of_frontier`, `DiscreteConformal.tendsto_hyperTriJacobian_diag_atTop_of_frontier`, `DiscreteConformal.tendsto_hyperTriJacobian_offDiag_atBot_of_frontierF`, `DiscreteConformal.tendsto_hyperTriJacobian_diag_atTop_of_frontierF`.
- `DiscreteConformal.hyperAngleExt`, `DiscreteConformal.hyperAngleExtF`, `DiscreteConformal.continuousOn_hyperAngleExt`, `DiscreteConformal.continuous_hyperAngleExtF`, `DiscreteConformal.hyperAngleExt_sum_le_pi`, `DiscreteConformal.hyperAngleExt_sum_lt_pi_iff`.
- `DiscreteConformal.hyperCoshLowerConst`, `DiscreteConformal.hyperCoshEdgeLen_ge_mul_add`, `DiscreteConformal.hyperCoshEdgeLen_le_one_add_abs_mul`, `DiscreteConformal.exists_hyperAngle_lt_of_large_f`, `DiscreteConformal.exists_hyperAngleExtF_lt_of_large_f`, `DiscreteConformal.exists_hyperAngleExt_lt_of_near_zero`.
- `DiscreteConformal.mem_frontier_and_hyperAngleExt_vertexScaling_witness`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Gu, Guo, Luo et al. 2018](https://doi.org/10.4310/jdg/1531188190), *A discrete uniformization theorem for polyhedral surfaces II*; [Glickenstein & Thomas 2017](https://doi.org/10.1016/j.aim.2017.08.043), *Duality structures and discrete conformal variations of piecewise constant curvature surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*


### Hyperbolic Triangle Jacobian Positivity and Circle-Packing Admissibility

`PaperLib.Geometry.DiscreteConformal.HyperbolicJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/HyperbolicJacobian.lean) · 29 public theorems · 2 definitions · 1,001 lines

Strict positive definiteness (`Matrix.PosDef`) of the unified hyperbolic single-triangle Jacobian `DiscreteConformal.hyperTriJacobian` across all eight vertex-weight configurations $\varepsilon \in \{0, 1\}^3$, together with Thurston hyperbolic circle-packing ($\varepsilon \equiv 1$, $\eta_k \in (-1, 1]$) radius reparameterization, edge-length comparability, polynomial expansion of the hyperbolic Gram determinant, and unconditional admissibility for $u < 0$.

**Main declarations**

- `DiscreteConformal.hyperTriJacobian_posDef`: strict positive definiteness of `hyperTriJacobian ε η u` for every admissible conformal factor `u` under `HyperTriStructCond ε η`.
- `DiscreteConformal.hyperRadiusOfU`, `DiscreteConformal.hyperUOfRadius`, `DiscreteConformal.strictMonoOn_hyperRadiusOfU`, `DiscreteConformal.strictMonoOn_hyperUOfRadius`: monotone diffeomorphism between $u_i \in (-\infty, 0)$ and $r_i \in (0, +\infty)$ via $u_i = \log \tanh(r_i / 2)$.
- `DiscreteConformal.hyperCoshEdgeLen_one_ge_mul_add`, `DiscreteConformal.hyperCoshEdgeLen_one_le_add`, `DiscreteConformal.hyperCoshEdgeLen_one_le_one_add_abs_mul`, `DiscreteConformal.hyperCoshEdgeLen_one_sub_one_ge`, `DiscreteConformal.hyperCoshEdgeLen_one_sub_one_ge_of_radius_ge`: single-edge comparability and uniform $\cosh l_k - 1$ lower bounds.
- `DiscreteConformal.hyperGramDet_eq_vertexCoords`, `DiscreteConformal.hyperGramDet_one_ge_of_thurston`, `DiscreteConformal.hyperGramDet_one_le_of_thurston`, `DiscreteConformal.isHyperTriAdmissible_of_thurston`, `DiscreteConformal.isHyperTriAdmissible_of_circlePacking`: exact Gram polynomial expansion, quantitative lower/upper bounds, and unconditional Thurston admissibility.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Glickenstein & Thomas 2017](https://doi.org/10.1016/j.aim.2017.08.043), *Duality structures and discrete conformal variations of piecewise constant curvature surfaces*; [Chow & Luo 2003](https://doi.org/10.4310/jdg/1080835659), *Combinatorial Ricci Flows on Surfaces*; [Gu, Guo, Luo et al. 2018](https://doi.org/10.4310/jdg/1531188190), *A discrete uniformization theorem for polyhedral surfaces II*


### Hyperbolic Single-Triangle Discrete Conformal Geometry

`PaperLib.Geometry.DiscreteConformal.HyperbolicTriangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/HyperbolicTriangle.lean) · 97 public theorems · 18 definitions · 1,160 lines

Flags: 1 formalization caveat

Unified single-triangle hyperbolic discrete conformal geometry covering all eight vertex-weight configurations $\varepsilon \in \{0, 1\}^3$ (vertex scaling $\varepsilon \equiv 0$, Thurston hyperbolic circle packings $\varepsilon \equiv 1$, and mixed configurations) with edge weights $\eta : \mathrm{Fin}\, 3 \to \mathbb{R}$.

**Main declarations**

- `DiscreteConformal.triNext`, `DiscreteConformal.triPrev`, `DiscreteConformal.triOther`: cyclic vertex and opposite-edge indexing on `Fin 3`.
- `DiscreteConformal.HyperParamValid`, `DiscreteConformal.hyperVertexCosh`, `DiscreteConformal.hyperVertexSinh`: unified vertex coordinates $(C(\varepsilon_i, u_i), S(\varepsilon_i, u_i))$ with $C^2 - \varepsilon S^2 = 1$, $S' = SC$, and $C' = \varepsilon S^2$.
- `DiscreteConformal.hyperCoshEdgeLen`, `DiscreteConformal.hyperEdgeLen`, `DiscreteConformal.HyperTriStructCond`, `DiscreteConformal.hyperGramDet`, `DiscreteConformal.IsHyperTriAdmissible`: hyperbolic edge cosines/lengths, structural weights, Gram determinant, and strict triangle inequality characterization (`DiscreteConformal.isHyperTriAdmissible_iff_hyperGramDet_pos`, `DiscreteConformal.isOpen_hyperTriAdmissible`).
- `DiscreteConformal.hyperCosAngle`, `DiscreteConformal.hyperAngle`, `DiscreteConformal.hyperArea`: interior angles, Gauss–Bonnet area defect, and positivity (`DiscreteConformal.hyperArea_pos`).
- `DiscreteConformal.hyperEdgeWeightNum`, `DiscreteConformal.hyperEdgeWeight`, `DiscreteConformal.hyperTriJacobian`, `DiscreteConformal.hyperAngleFDeriv`: symmetric edge weights and single-triangle negative angle-variation Jacobian $L_{\triangle}^H(u)$.
- `DiscreteConformal.hasFDerivAt_hyperAngle`, `DiscreteConformal.contDiffOn_hyperAngle`, `DiscreteConformal.contDiffOn_hyperTriJacobian`: Fréchet differentiability and $C^1$ regularity on `{u | IsHyperTriAdmissible ε η u}`.
- `DiscreteConformal.hasFDerivAt_hyperArea`, `DiscreteConformal.fderiv_hyperArea_apply`: Glickenstein–Thomas hyperbolic area variation formula.
- `DiscreteConformal.hyperTriJacobian_isSymm`: symmetry of `hyperTriJacobian`. (Strict positive definiteness, radius coordinates, and Thurston circle-packing estimates live in `PaperLib.Geometry.DiscreteConformal.HyperbolicJacobian` and `PaperLib.Geometry.DiscreteConformal.HyperbolicCirclePacking`.)

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Gu, Guo, Luo et al. 2018](https://doi.org/10.4310/jdg/1531188190), *A discrete uniformization theorem for polyhedral surfaces II*; [Glickenstein & Thomas 2017](https://doi.org/10.1016/j.aim.2017.08.043), *Duality structures and discrete conformal variations of piecewise constant curvature surfaces*; [Chow & Luo 2003](https://doi.org/10.4310/jdg/1080835659), *Combinatorial Ricci Flows on Surfaces*


### Surface Orientation Compatibility and Conjugate Polyhedral Metrics

`PaperLib.Geometry.DiscreteConformal.Orientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/Orientation.lean) · 31 public theorems · 12 definitions · 1,465 lines

This module establishes the homological and pointwise local orientation API for marked Euclidean polyhedral metrics and geodesic triangulations, proves orientation preservation along Euclidean similarity and marked isometry homeomorphisms, exhibits multi-vertex orientation-compatible equilateral triangulations across positive, zero, and negative Euler characteristics, and constructs the orientation-reversed conjugate polyhedral metric and geodesic triangulation separating Delaunay admissibility from orientation compatibility:

1. **Surface, local, and ribbon-graph orientations**:
- `DiscreteConformal.PolyhedralMetric.homologicalOrientation`
- `DiscreteConformal.PolyhedralMetric.localOrientation`
- `DiscreteConformal.PolyhedralMetric.localOrientation_ne_neg`
- `DiscreteConformal.GeodesicTriangulation.ribbonOrientation`
- `DiscreteConformal.GeodesicTriangulation.IsOrientationCompatible`
- `DiscreteConformal.GeodesicTriangulation.isOrientationCompatible_iff_comap_eq`
- `DiscreteConformal.GeodesicTriangulation.isOrientationCompatible_iff_degree_eq_one`
2. **Orientation reversal under complex conjugation**:
- `DiscreteConformal.conjPolyhedralMetric`
- `DiscreteConformal.localOrientation_conjPolyhedralMetric`
- `DiscreteConformal.conjGeodesicTriangulation`
- `DiscreteConformal.not_isOrientationCompatible_conjGeodesicTriangulation`
3. **Orientation preservation along flat similarities and marked isometries**:
- `DiscreteConformal.localOrientation_map_of_flat_similarity`
- `DiscreteConformal.PolyhedralMetric.localOrientation_scale`
- `DiscreteConformal.localOrientation_map_of_flat_smul`
- `DiscreteConformal.GeodesicTriangulation.isOrientationCompatible_of_flat_smul`
- `DiscreteConformal.IsMarkedIsometric.localOrientation_eq`
- `DiscreteConformal.not_isMarkedIsometric_conjPolyhedralMetric_scale`
4. **Concrete orientation-compatible triangulation producers and separating witnesses**:
- `DiscreteConformal.isOrientationCompatible_equilateralGeodesicTriangulation`
- `DiscreteConformal.isOrientationCompatible_tetraGeodesicTriangulation`
- `DiscreteConformal.isOrientationCompatible_torusGeodesicTriangulation`
- `DiscreteConformal.isOrientationCompatible_genusTwoGeodesicTriangulation`
- `DiscreteConformal.tetra_conjGeodesicTriangulation_not_isOrientationCompatible`

**Main declarations**

- `DiscreteConformal.PolyhedralMetric.homologicalOrientation`
- `DiscreteConformal.PolyhedralMetric.localOrientation`
- `DiscreteConformal.GeodesicTriangulation.ribbonOrientation`
- `DiscreteConformal.GeodesicTriangulation.IsOrientationCompatible`
- `PaperLib.DiscreteConformal.IsOrientationPreserving`
- `DiscreteConformal.conjPolyhedralMetric`
- `DiscreteConformal.localOrientation_conjPolyhedralMetric`
- `DiscreteConformal.conjGeodesicTriangulation`
- `DiscreteConformal.not_isOrientationCompatible_conjGeodesicTriangulation`
- `DiscreteConformal.localOrientation_map_of_flat_similarity`
- `DiscreteConformal.PolyhedralMetric.localOrientation_scale`
- `DiscreteConformal.localOrientation_map_of_flat_smul`
- `DiscreteConformal.GeodesicTriangulation.isOrientationCompatible_of_flat_smul`
- `DiscreteConformal.IsMarkedIsometric.localOrientation_eq`
- `DiscreteConformal.not_isMarkedIsometric_conjPolyhedralMetric_scale`
- `DiscreteConformal.isOrientationCompatible_equilateralGeodesicTriangulation`
- `DiscreteConformal.isOrientationCompatible_tetraGeodesicTriangulation`
- `DiscreteConformal.isOrientationCompatible_torusGeodesicTriangulation`
- `DiscreteConformal.isOrientationCompatible_genusTwoGeodesicTriangulation`
- `DiscreteConformal.tetra_conjGeodesicTriangulation_not_isOrientationCompatible`

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Gu, Luo, Sun & Wu 2018](https://doi.org/10.4310/jdg/1527040872), *A discrete uniformization theorem for polyhedral surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*


### Poincaré Disc Geodesics, Beltrami–Klein Bridge, and Hyperbolic Triangulations

`PaperLib.Geometry.DiscreteConformal.PoincareGeodesic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/PoincareGeodesic.lean) · 59 public theorems · 9 definitions · 1,071 lines

This module builds curvature `-1` Poincaré disc distance, geodesic segments, the Beltrami–Klein homeomorphic embedding onto the open Euclidean unit disc, hyperbolic geodesic embeddings and homeomorphisms of triangulated surfaces `AbstractSimplicialComplex V`, induced piecewise-hyperbolic metrics, and the hyperbolic law of sines and cosines on `TauCeti.PoincareDisc`.

**Main declarations**

- `DiscreteConformal.poincareDist`, `DiscreteConformal.sinh_half_poincareDist_eq`, `DiscreteConformal.cosh_poincareDist_eq`: curvature `-1` hyperbolic distance on `𝔻` (`2 * TauCeti.hyperbolicDist`).
- `DiscreteConformal.poincareGeodesicSegment`, `DiscreteConformal.poincareToKlein`, `DiscreteConformal.isEmbedding_poincareToKlein`, `DiscreteConformal.image_poincareToKlein_poincareGeodesicSegment`: Beltrami–Klein projection from `TauCeti.PoincareDisc` onto `Metric.ball (0 : ℂ) 1` sending hyperbolic geodesics to Euclidean segments.
- `DiscreteConformal.IsHyperbolicGeodesicEmbedding`, `DiscreteConformal.IsHyperbolicGeodesicHomeomorphism`, `DiscreteConformal.inducedPHMetric`, `DiscreteConformal.IsHyperbolicGeodesicEmbedding.isGeodesicEmbedding_poincareToKlein`, `DiscreteConformal.IsHyperbolicGeodesicHomeomorphism.isLinkCycle_of_isLocallyFiniteSurface`: hyperbolic geodesic triangulations on `AbstractSimplicialComplex V`.
- `DiscreteConformal.sinh_mul_sin_hyperbolicLawAngle_eq`, `DiscreteConformal.hyperbolicLawAngle_eq_angle_centered`, `DiscreteConformal.poincare_sine_law`: hyperbolic sine law and centered-chart angle identification on `TauCeti.PoincareDisc`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Springborn 2019](https://doi.org/10.1007/s00454-019-00132-8), *Ideal Hyperbolic Polyhedra and Discrete Uniformization*; [Penner 1987](https://doi.org/10.1007/bf01223515), *The decorated Teichmüller space of punctured surfaces*


### Marked Polyhedral Metrics and Geodesic Delaunay Triangulations

`PaperLib.Geometry.DiscreteConformal.PolyhedralSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/PolyhedralSurface.lean) · 68 public theorems · 36 definitions · 1,496 lines

This module develops marked Euclidean polyhedral metrics on surfaces `(S, embed)` over `TauCeti.EuclideanConeSurface` and `PaperLib.RibbonGraph`, their positive rescalings and pullbacks, orientation-preserving marked isometries (homotopic to `id` relative to `Set.range embed`), open-edge and open-face flat-chart realizations, and geodesic Delaunay triangulations.

**Main declarations**

- `DiscreteConformal.PolyhedralMetric`
- `DiscreteConformal.PolyhedralMetric.vertexConeAngle`
- `DiscreteConformal.PolyhedralMetric.vertexCurvature`
- `DiscreteConformal.PolyhedralMetric.scale`
- `DiscreteConformal.PolyhedralMetric.comapHomeomorph`
- `DiscreteConformal.IsMarkedIsometric`
- `DiscreteConformal.two_card_edge_eq_three_card_face`
- `DiscreteConformal.two_eulerChar_eq_two_card_vert_sub_card_face`
- `DiscreteConformal.GeodesicTriangulation`
- `DiscreteConformal.GeodesicTriangulation.IsDelaunay`
- `DiscreteConformal.GeodesicTriangulation.IsAdmissible`
- `PaperLib.DiscreteConformal.openFaceSimplex`
- `PaperLib.DiscreteConformal.triFacePoint`
- `PaperLib.DiscreteConformal.triEuclidVert`
- `PaperLib.DiscreteConformal.triEuclidPoint`
- `PaperLib.DiscreteConformal.OpenFaceFlatRealization`
- `PaperLib.DiscreteConformal.IsFaceOrientationPreserving`
- `PaperLib.DiscreteConformal.IsFaceOrientationReversing`

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Gu, Luo, Sun & Wu 2018](https://doi.org/10.4310/jdg/1527040872), *A discrete uniformization theorem for polyhedral surfaces*; [Rivin 1994](https://doi.org/10.2307/2118572), *Euclidean Structures on Simplicial Surfaces and Hyperbolic Volume*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*


### Polyhedral Gauss–Bonnet, Luo's Surface Energy, Cotangent Hessian, and Kouřimská Propagation

`PaperLib.Geometry.DiscreteConformal.PolyhedralSurfaceEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/PolyhedralSurfaceEnergy.lean) · 37 public theorems · 7 definitions · 1,286 lines

This module develops the variational theory of discrete conformal vertex scaling on compact marked polyhedral surfaces with a geodesic triangulation (`DiscreteConformal.GeodesicTriangulation`):

1. **Combinatorial and topological polyhedral Gauss–Bonnet** (`\label{thm:polyhedral-gauss-bonnet-energy}(1)`):
- `DiscreteConformal.GeodesicTriangulation.scaledCurvature`
- `DiscreteConformal.GeodesicTriangulation.finiteCWType`
- `DiscreteConformal.GeodesicTriangulation.eulerChar_eq`
- `DiscreteConformal.GeodesicTriangulation.sum_scaledCurvature_eq_two_pi_mul_eulerChar`
- `DiscreteConformal.GeodesicTriangulation.sum_vertexCurvature_eq_two_pi_mul_eulerChar`
2. **Luo's surface energy $\mathbb{F}_{\mathcal{T}}$, gradient, cotangent Hessian, and shift law** (`\label{def:polyhedral-metric-triangulation}(4)`, `\label{thm:polyhedral-gauss-bonnet-energy}(2)`):
- `DiscreteConformal.GeodesicTriangulation.faceEnergy`
- `DiscreteConformal.GeodesicTriangulation.luoSurfaceEnergy`
- `DiscreteConformal.GeodesicTriangulation.luoSurfaceEnergy_zero`
- `DiscreteConformal.GeodesicTriangulation.luoSurfaceEnergy_add_const`
- `DiscreteConformal.GeodesicTriangulation.contDiffOn_luoSurfaceEnergy`
- `DiscreteConformal.GeodesicTriangulation.hasFDerivAt_luoSurfaceEnergy`
- `DiscreteConformal.GeodesicTriangulation.surfaceHessian`
- `DiscreteConformal.GeodesicTriangulation.hasFDerivAt_scaledCurvature`
- `DiscreteConformal.GeodesicTriangulation.surfaceHessian_posSemidef`
- `DiscreteConformal.GeodesicTriangulation.surfaceHessian_quadForm_eq_zero_iff`
- `DiscreteConformal.GeodesicTriangulation.surfaceHessian_offDiag_cot`
- `DiscreteConformal.GeodesicTriangulation.surfaceHessian_offDiag_nonpos_of_isDelaunayAt`
3. **Kouřimská propagation and surface triangle-energy asymptotics** (`\label{thm:polyhedral-gauss-bonnet-energy}(3)`):
- `DiscreteConformal.GeodesicTriangulation.kourimska_divergent_neighbor_convergent`
- `DiscreteConformal.GeodesicTriangulation.kourimska_face_two_convergent`
- `DiscreteConformal.GeodesicTriangulation.kourimska_sum_faceEnergy_bdd`
- `DiscreteConformal.GeodesicTriangulation.kourimska_sum_faceEnergy_tendsto`

**Main declarations**

- `DiscreteConformal.GeodesicTriangulation.scaledCurvature`
- `DiscreteConformal.GeodesicTriangulation.sum_vertexCurvature_eq_two_pi_mul_eulerChar`
- `DiscreteConformal.GeodesicTriangulation.sum_scaledCurvature_eq_two_pi_mul_eulerChar`
- `DiscreteConformal.GeodesicTriangulation.faceEnergy`
- `DiscreteConformal.GeodesicTriangulation.luoSurfaceEnergy`
- `DiscreteConformal.GeodesicTriangulation.hasFDerivAt_luoSurfaceEnergy`
- `DiscreteConformal.GeodesicTriangulation.luoSurfaceEnergy_add_const`
- `DiscreteConformal.GeodesicTriangulation.surfaceHessian`
- `DiscreteConformal.GeodesicTriangulation.surfaceHessian_posSemidef`
- `DiscreteConformal.GeodesicTriangulation.surfaceHessian_quadForm_eq_zero_iff`
- `DiscreteConformal.GeodesicTriangulation.surfaceHessian_offDiag_cot`
- `DiscreteConformal.GeodesicTriangulation.kourimska_divergent_neighbor_convergent`
- `DiscreteConformal.GeodesicTriangulation.kourimska_sum_faceEnergy_bdd`
- `DiscreteConformal.GeodesicTriangulation.kourimska_sum_faceEnergy_tendsto`

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Gu, Luo, Sun & Wu 2018](https://doi.org/10.4310/jdg/1527040872), *A discrete uniformization theorem for polyhedral surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Luo 2004](https://doi.org/10.1142/s0219199704001501), *Combinatorial Yamabe flow on surfaces*


### Combinatorial Triangulated Surfaces, Discrete Gauss--Bonnet, and Conformal Weights

`PaperLib.Geometry.DiscreteConformal.Surface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/Surface.lean) · 99 public theorems · 27 definitions · 1,385 lines

This module formalizes finite connected closed combinatorial triangulated surfaces $(M, \mathcal{T})$ with $\mathcal{T} = (V, E, F)$, canonical face-indexing and restriction maps, the Euclidean and hyperbolic discrete Gauss--Bonnet formulas, connectedness rigidity, opposite-vertex extraction, and discrete conformal weight / structure conditions bridging surface triangulations to single-triangle Euclidean and hyperbolic geometry (`EuclidTriStructCond`, `HyperTriStructCond`).

**Main declarations**

- `DiscreteConformal.vertexLinkGraph`, `DiscreteConformal.TriangulatedSurface`: vertex-link simple graph and bundled combinatorial closed connected triangulated surface on a finite vertex type `V` with canonical `Sym2 V` edges, 3-element `Finset V` faces, and connected vertex links.
- `DiscreteConformal.TriangulatedSurface.graph`, `DiscreteConformal.TriangulatedSurface.graph_adj_iff`, `DiscreteConformal.TriangulatedSurface.vertexLink`, `DiscreteConformal.TriangulatedSurface.vertexLink_connected`, `DiscreteConformal.TriangulatedSurface.vertexLink_degree_eq_two`, `DiscreteConformal.TriangulatedSurface.eulerChar`, `DiscreteConformal.TriangulatedSurface.two_mul_edges_eq_three_mul_faces`, `DiscreteConformal.TriangulatedSurface.facesAt_card_eq_degree`: 1-skeleton graph, 2-regular connected vertex-link cycle, Euler characteristic $\chi(M) = |V| - |E| + |F|$, double-counting $2|E| = 3|F|$, and vertex-degree identities.
- `DiscreteConformal.faceVerts`, `DiscreteConformal.faceVerts_equiv_perm`, `DiscreteConformal.face_symmetric_eq`, `DiscreteConformal.cornerAngle`, `DiscreteConformal.triVert`, `DiscreteConformal.triEdge`: canonical `Fin 3 ↪ V` triangle indexing and restriction of vertex and edge functions to a face.
- `DiscreteConformal.TriangulatedSurface.coneAngle`, `DiscreteConformal.TriangulatedSurface.combinatorialCurvature`, `DiscreteConformal.TriangulatedSurface.sum_combinatorialCurvature_eq_two_pi_eulerChar_add_defect`, `DiscreteConformal.TriangulatedSurface.sum_combinatorialCurvature_eq_two_pi_eulerChar`: general (area-defect) and Euclidean discrete Gauss--Bonnet identities.
- `DiscreteConformal.TriangulatedSurface.exists_const_of_eq_on_edges`, `DiscreteConformal.TriangulatedSurface.exists_const_of_eq_on_faces`, `DiscreteConformal.TriangulatedSurface.exists_opposite_vertices`, `DiscreteConformal.TriangulatedSurface.oppositeVerts`, `DiscreteConformal.TriangulatedSurface.four_le_card_verts`: connectedness rigidity and opposite-vertex extraction for adjacent triangles sharing an edge.
- `DiscreteConformal.IsBinaryWeight`, `DiscreteConformal.IsStructCond`, `DiscreteConformal.IsStructCond.euclidTriStructCond`, `DiscreteConformal.IsStructCond.hyperTriStructCond`, `DiscreteConformal.IsTangentialCirclePacking`, `DiscreteConformal.IsThurstonCirclePacking`, `DiscreteConformal.IsGeneralizedThurstonCirclePacking`, `DiscreteConformal.IsInversiveDistanceCirclePacking`, `DiscreteConformal.IsVertexScaling`: discrete conformal weights, circle-packing and vertex-scaling families, and single-triangle structure-condition bridges.
- `DiscreteConformal.tetrahedronSurface`, `DiscreteConformal.tetrahedronSurface_eulerChar`, `DiscreteConformal.not_exists_surface_openTetrahedronFaces`, `DiscreteConformal.not_exists_surface_pinchedTwoTetrahedra`: concrete `Fin 4` tetrahedron witness and non-manifold / pinched-vertex / structure-condition sharpness counterexamples.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Luo 2004](https://doi.org/10.1142/s0219199704001501), *Combinatorial Yamabe flow on surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Jungerman & Ringel 1980](https://doi.org/10.1007/bf02414187), *Minimal triangulations on orientable surfaces*


### Global Surface Curvature, Gauss--Bonnet, and Polytope Inequalities

`PaperLib.Geometry.DiscreteConformal.SurfaceCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/SurfaceCurvature.lean) · 40 public theorems · 13 definitions · 1,415 lines

Global discrete conformal geometry on finite closed connected triangulated surfaces $(M, \mathcal{T})$ with $\mathcal{T} = (V, E, F)$ in both hyperbolic and Euclidean background geometries:

1. **Conformal domains & radius reparameterizations**: `DiscreteConformal.hyperSurfaceUDom` ($\mathbb{R}_-^V$) and coordinate bijections `hyperSurfaceRadiusOfU`, `hyperSurfaceUOfRadius`, `euclidSurfaceRadiusOfU`, `euclidSurfaceUOfRadius`, together with the zero-sum linear hyperplane `DiscreteConformal.zeroSumSubspace`.
2. **Global surface curvature & polytope necessity**: `DiscreteConformal.hyperSurfaceCurvature` and `DiscreteConformal.euclidSurfaceCurvature`, discrete Gauss--Bonnet identities and inequalities, uniform upper bound $K_i < 2\pi$, Euclidean scale invariance, and the Bobenko--Springborn polytope inequalities (`hyperSurfaceCurvature_polytope_ineq`, `euclidSurfaceCurvature_polytope_ineq`) under the ideal angle condition $\mathbf{(C1)}$ (`DiscreteConformal.IsIdealAngleCond`).

**Main declarations**

- `DiscreteConformal.hyperSurfaceUDom`, `DiscreteConformal.convex_hyperSurfaceUDom`, `DiscreteConformal.nonempty_hyperSurfaceUDom`, `DiscreteConformal.isOpen_hyperSurfaceUDom`, `DiscreteConformal.hyperSurfaceRadiusOfU`, `DiscreteConformal.hyperSurfaceUOfRadius`, `DiscreteConformal.euclidSurfaceRadiusOfU`, `DiscreteConformal.euclidSurfaceUOfRadius`, `DiscreteConformal.zeroSumSubspace`
- `DiscreteConformal.hyperCornerKernel`, `DiscreteConformal.euclidCornerKernel`, `DiscreteConformal.hyperFaceCornerAngle`, `DiscreteConformal.euclidFaceCornerAngle`, `DiscreteConformal.hyperSurfaceCurvature`, `DiscreteConformal.euclidSurfaceCurvature`, `DiscreteConformal.IsIdealAngleCond`, `DiscreteConformal.IsIdealAngleCond.isGeneralizedThurston`
- `DiscreteConformal.hyperSurfaceCurvature_lt_two_pi`, `DiscreteConformal.euclidSurfaceCurvature_lt_two_pi`, `DiscreteConformal.sum_euclidSurfaceCurvature_eq_two_pi_eulerChar`, `DiscreteConformal.two_pi_eulerChar_lt_sum_hyperSurfaceCurvature`, `DiscreteConformal.euclidSurfaceCurvature_add_const`, `DiscreteConformal.hyperSurfaceCurvature_polytope_ineq`, `DiscreteConformal.euclidSurfaceCurvature_polytope_ineq`

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Regge 1961](https://doi.org/10.1007/bf02733251), *General relativity without coordinates*; [Luo 2004](https://doi.org/10.1142/s0219199704001501), *Combinatorial Yamabe flow on surfaces*; [Chow & Luo 2003](https://doi.org/10.4310/jdg/1080835659), *Combinatorial Ricci Flows on Surfaces*


### Canonical Closed Orientable Surface Triangulations Across Euler-Characteristic Regimes

`PaperLib.Geometry.DiscreteConformal.SurfaceExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/SurfaceExamples.lean) · 20 public theorems · 6 definitions · 367 lines

This module constructs concrete closed connected orientable combinatorial triangulated surfaces complementing `DiscreteConformal.tetrahedronSurface` ($\chi = 2 > 0$):

- `DiscreteConformal.csaszarTorus`: Császár's $6$-regular $7$-vertex torus triangulation on `Fin 7` ($|V| = 7$, $|E| = 21$, $|F| = 14$, $\chi = 0$, complete $1$-skeleton $K_7$).
- `DiscreteConformal.genusTwoSurface`: a $7$-regular $12$-vertex closed orientable genus-$2$ surface triangulation on `Fin 12` ($|V| = 12$, $|E| = 42$, $|F| = 28$, $\chi = -2$).

**Main declarations**

- `DiscreteConformal.csaszarEdges`, `DiscreteConformal.csaszarFaces`, `DiscreteConformal.csaszarTorus`, `DiscreteConformal.csaszarTorus_eulerChar`, `DiscreteConformal.mem_csaszarTorus_edges_iff`, `DiscreteConformal.csaszarTorus_facesAt_card`, `DiscreteConformal.isVertexScaling_csaszarTorus_zero_one`, `DiscreteConformal.isStructCond_csaszarTorus_zero_one`: Császár torus on `Fin 7` ($\chi = 0$).
- `DiscreteConformal.genusTwoEdges`, `DiscreteConformal.genusTwoFaces`, `DiscreteConformal.genusTwoSurface`, `DiscreteConformal.genusTwoSurface_eulerChar`, `DiscreteConformal.genusTwoSurface_facesAt_card`, `DiscreteConformal.isVertexScaling_genusTwo_zero_one`, `DiscreteConformal.isStructCond_genusTwo_zero_one`: $7$-regular genus-$2$ surface on `Fin 12` ($\chi = -2$).

**Sources**: [Ringel 1974](https://doi.org/10.1007/978-3-642-65759-7), *Map Color Theorem*; [Kühnel 1995](https://doi.org/10.1007/bfb0096341), *Tight Polyhedral Submanifolds and Tight Triangulations*; [Jungerman & Ringel 1980](https://doi.org/10.1007/bf02414187), *Minimal triangulations on orientable surfaces*; [Luo 2004](https://doi.org/10.1142/s0219199704001501), *Combinatorial Yamabe flow on surfaces*


### Global Surface Jacobians, Glickenstein--Thomas Boundary Estimate, and Calabi Potentials

`PaperLib.Geometry.DiscreteConformal.SurfaceJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/SurfaceJacobian.lean) · 35 public theorems · 8 definitions · 1,461 lines

Global differential and variational foundations for discrete conformal curvatures on finite closed connected triangulated surfaces $(M, \mathcal{T})$ with $\mathcal{T} = (V, E, F)$ in both hyperbolic and Euclidean background geometries:

1. **Global surface Jacobians & definiteness**: `DiscreteConformal.hyperSurfaceJacobian` and `DiscreteConformal.euclidSurfaceJacobian`, symmetry, face quadratic-form decompositions, strict positive definiteness in hyperbolic geometry (`hyperSurfaceJacobian_posDef`), positive semi-definiteness with kernel $\mathbb{R}\mathbf{1}$ and strict positive definiteness on the zero-sum hyperplane in Euclidean geometry (`euclidSurfaceJacobian_posSemidef`, `euclidSurfaceJacobian_mulVec_one`, `euclidSurfaceJacobian_quadForm_pos_of_mem_zeroSumSubspace`), and off-diagonal / diagonal sign properties (`hyperSurfaceJacobian_offDiag_nonpos`, `hyperSurfaceJacobian_offDiag_neg_of_adj`, `hyperSurfaceJacobian_diag_pos`).
2. **Smoothness & Glickenstein--Thomas boundary estimate**: Fréchet derivatives `hasFDerivAt_hyperSurfaceCurvature`, `hasFDerivAt_euclidSurfaceCurvature`, $C^\infty$ regularity (`contDiffOn_hyperSurfaceCurvature`, `contDiffOn_hyperSurfaceJacobian`, `contDiff_euclidSurfaceCurvature`, `contDiff_euclidSurfaceJacobian`), and the uniform boundary slope estimate (`exists_radius_hyperSurfaceJacobian_bound`).
3. **Calabi potentials, strict convexity & global injectivity**: `DiscreteConformal.hyperCalabiPotential` and `DiscreteConformal.euclidCalabiPotential`, exact gradients $K(u) - k$, $C^\infty$ regularity, strict convexity on $\mathbb{R}_-^V$ and on constant-sum hyperplanes $\Upsilon_d$, and global injectivity of the curvature maps (`hyperSurfaceCurvature_injective`, `euclidSurfaceCurvature_eq_iff_exists_add_const`).

**Main declarations**

- `DiscreteConformal.hyperSurfaceJacobian`, `DiscreteConformal.euclidSurfaceJacobian`, `DiscreteConformal.hyperSurfaceJacobian_isSymm`, `DiscreteConformal.euclidSurfaceJacobian_isSymm`, `DiscreteConformal.hyperSurfaceJacobian_posDef`, `DiscreteConformal.euclidSurfaceJacobian_posSemidef`, `DiscreteConformal.euclidSurfaceJacobian_mulVec_one`, `DiscreteConformal.euclidSurfaceJacobian_quadForm_pos_of_mem_zeroSumSubspace`, `DiscreteConformal.hyperSurfaceJacobian_offDiag_nonpos`, `DiscreteConformal.hyperSurfaceJacobian_offDiag_neg_of_adj`, `DiscreteConformal.hyperSurfaceJacobian_diag_pos`
- `DiscreteConformal.hasFDerivAt_hyperSurfaceCurvature`, `DiscreteConformal.contDiffOn_hyperSurfaceCurvature`, `DiscreteConformal.contDiffOn_hyperSurfaceJacobian`, `DiscreteConformal.hasFDerivAt_euclidSurfaceCurvature`, `DiscreteConformal.contDiff_euclidSurfaceCurvature`, `DiscreteConformal.contDiff_euclidSurfaceJacobian`, `DiscreteConformal.exists_radius_hyperSurfaceJacobian_bound`
- `DiscreteConformal.hyperCalabiPotential`, `DiscreteConformal.euclidCalabiPotential`, `DiscreteConformal.hasFDerivAt_hyperCalabiPotential`, `DiscreteConformal.contDiffOn_hyperCalabiPotential`, `DiscreteConformal.hasFDerivAt_euclidCalabiPotential`, `DiscreteConformal.contDiff_euclidCalabiPotential`, `DiscreteConformal.strictConvexOn_hyperCalabiPotential`, `DiscreteConformal.strictConvexOn_euclidCalabiPotential_on_hyperplane`, `DiscreteConformal.hyperSurfaceCurvature_injective`, `DiscreteConformal.euclidSurfaceCurvature_eq_iff_exists_add_const`

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Luo 2004](https://doi.org/10.1142/s0219199704001501), *Combinatorial Yamabe flow on surfaces*; [Glickenstein & Thomas 2017](https://doi.org/10.1016/j.aim.2017.08.043), *Duality structures and discrete conformal variations of piecewise constant curvature surfaces*; [Chow & Luo 2003](https://doi.org/10.4310/jdg/1080835659), *Combinatorial Ricci Flows on Surfaces*


### Piecewise-Linear Surface Metrics, Vertex Scaling, and One-Ring Maximum Principle

`PaperLib.Geometry.DiscreteConformal.VertexScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/DiscreteConformal/VertexScaling.lean) · 101 public theorems · 25 definitions · 1,464 lines

This module develops Luo's vertex-scaling discrete conformal geometry on triangulated two-dimensional surfaces `AbstractSimplicialComplex V` over an arbitrary (possibly infinite) vertex type `V`, building on `TauCeti` weak geometric realizations, `SurfaceTriangulation` link cycles, and `PaperLib.Geometry.DiscreteConformal.EuclideanTriangle`.

**Main declarations**

- `DiscreteConformal.IsTriangle`, `DiscreteConformal.IsLocallyFiniteSurface`, `DiscreteConformal.IsInnerVertex`, `DiscreteConformal.innerVertices`, `DiscreteConformal.boundaryVertices`, `DiscreteConformal.closedSimplex`.
- `DiscreteConformal.IsPLMetric`, `DiscreteConformal.conformalScale`, `DiscreteConformal.IsDiscretelyConformal`, `DiscreteConformal.triCosAngle`, `DiscreteConformal.triAngle`, `DiscreteConformal.triArea`, `DiscreteConformal.IsUniformlyNondegenerate`, `DiscreteConformal.IsDelaunay`, `DiscreteConformal.IsUniformlyDelaunay`.
- `DiscreteConformal.discreteCurvature`, `DiscreteConformal.cotanWeight`, `DiscreteConformal.IsStarAdmissible`, `DiscreteConformal.hasDerivAt_discreteCurvature`, `DiscreteConformal.contDiffAt_discreteCurvature`.
- `DiscreteConformal.oneRing_max_principle`, `DiscreteConformal.oneRing_min_principle`, `DiscreteConformal.oneRing_exists_ge_and_le`, `DiscreteConformal.isLinkCycle_max_principle`, `DiscreteConformal.isLinkCycle_min_principle`.

**Sources**: [Bobenko & Suris 2008](https://doi.org/10.1090/gsm/098), *Discrete Differential Geometry: Integrable Structure*; [Bobenko, Schröder, Sullivan & Ziegler 2008](https://doi.org/10.1007/978-3-7643-8621-4), *Discrete Differential Geometry*; [Luo 2004](https://doi.org/10.1142/s0219199704001501), *Combinatorial Yamabe flow on surfaces*; [Bobenko, Pinkall & Springborn 2015](https://doi.org/10.2140/gt.2015.19.2155), *Discrete conformal maps and ideal hyperbolic polyhedra*; [Campen, Capouellez, Shen et al. 2021](https://doi.org/10.1145/3478513.3480557), *Efficient and robust discrete conformal equivalence with boundary*; [Luo, Sun & Wu 2022](https://doi.org/10.2140/gt.2022.26.937), *Discrete conformal geometry of polyhedral surfaces and its convergence*


