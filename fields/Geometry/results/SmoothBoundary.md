# Smooth Boundary

Area `PaperLib.Geometry.SmoothBoundary` of DeepMind's PaperLib: 24 modules, 728 public theorems, 92 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 51 | Compact Smooth-Boundary Domains, Unit Normals, Gauss–Green, and De Giorgi Perimeter |
| `BoundaryConnected` | 9 | Interior and Boundary Connectedness of Compact Smooth-Boundary Domains |
| `C1DomainCharts` | 20 | `C¹` Bounded Defining Domains, Graph Charts, and Outward Normals |
| `C1DomainGreen` | 3 | Gauss–Green Divergence Theorem on `C¹` Bounded Defining Domains |
| `C1Domains` | 35 | `C¹`-Boundary Euclidean Domains, Regularity, and Criteria |
| `C1Normals` | 15 | Dimension-Free `C¹` Inward and Outward Unit Normals |
| `ChordMoments` | 36 | Closed-Ray Chord Lengths, Power-Chord Moments, and Compact-Domain Bridges |
| `ChordSantalo` | 22 | Chord Lengths and the Liouville–Santaló Kinematic Formula |
| `CkDomain` | 73 | $C^k$ Bounded Domains, Local Graph Charts, and Rescaled Tubular Metrics |
| `Comparison` | 13 | Boundary Mean-Curvature Comparison Principle and Connected Exterior Complements |
| `ConvexSublevelSeparation` | 6 | Convex Sublevel Separation and Radial Sphere Homeomorphism |
| `EvolvingTransport` | 14 | Evolving Smooth Boundaries, Material Derivatives, and Transport Identities |
| `FirstVariation` | 10 | Surface Divergence Theorem and First Variation of Volume and De Giorgi Perimeter |
| `GreenRepresentation` | 42 | Three-Dimensional Laplace Layer Potentials and Green's Representation Identities |
| `HypersurfaceGeodesic` | 33 | Induced Riemannian Geometry and Geodesics on Smooth Boundary Hypersurfaces |
| `LevelSetSeparation` | 11 | Jordan–Brouwer Separation for Bounded `C¹` Regular Level Hypersurfaces |
| `MeanCurvature` | 106 | Tangential Calculus, Shape Operator, and Scalar Boundary Mean Curvature |
| `NansonJacobian` | 16 | Nanson's Surface Jacobian and Diffeomorphic Surface Integration on Smooth Boundaries |
| `ObstacleEnergyConjecture` | 13 | Obstacle Energy Minimizer Non-Uniqueness Locus and Hausdorff Dimension Conjecture |
| `OuterMinimizing` | 48 | Outer-Minimizing and Strictly Outer-Minimizing Domains |
| `Santalo` | 53 | Unit-Sphere Hausdorff Measure, Hemisphere Moments, and Inward Sphere Bundles |
| `Stationarity` | 21 | Boundary Variational Lemmas, Outer-Minimizing Mean Convexity, and Constant Mean Curvature |
| `SurfaceIntegration` | 41 | Tangential Matrix Operators and Closed-Surface Integration by Parts |
| `TangentialOperators` | 37 | Tangential Gradient, Intrinsic Surface Laplacian, and Tangential Matrix Gradient |

### Compact Smooth-Boundary Domains, Unit Normals, Gauss–Green, and De Giorgi Perimeter

`PaperLib.Geometry.SmoothBoundary.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/Basic.lean) · 51 public theorems · 3 definitions · 1,191 lines

Flags: 1 formalization caveat

This module develops the foundational differential and geometric-measure-theoretic API for compact subsets `Ω ⊆ ℝⁿ` with smooth `(n - 1)`-dimensional boundary (`IsCompactSmoothDomain`), building on the open-domain smooth boundary theory (`IsSmoothBoundedDomain`, `HasInwardUnitNormalAt`, `surfaceMeasure`, `divVec`, and `gaussGreen_smoothDomain`) in `TauCeti.PDE`:

1. **Compact smooth-boundary domains**: `IsCompactSmoothDomain Ω` characterizes regular-closed sets `Ω = closure (interior Ω)` whose interior is a smooth bounded domain (`IsSmoothBoundedDomain`), establishing compactness, frontier alignment `frontier (interior Ω) = frontier Ω`, invariance under affine isometries, closure under disjoint unions, and explicit round-ball and spherical-shell instances (`isCompactSmoothDomain_closedBall`, `isCompactSmoothDomain_annulus`, `interior_annulus`, `frontier_annulus`) alongside sharpness witnesses (`isCompactSmoothDomain_empty`, `not_isCompactSmoothDomain_singleton`, `not_isCompactSmoothDomain_closedHalfSpace`).
2. **Inward/outward unit normals, outward Gauss–Green, and De Giorgi perimeter**: `boundaryInwardUnitNormal` and `boundaryOutwardUnitNormal` assign total canonical unit normal vector fields supported on `frontier (interior Ω)`, prove existence of global `C^∞` vector-field extensions (`exists_smoothOutwardNormalExtension`) and continuity along `frontier Ω`, derive the outward-normal Gauss–Green divergence formula `gaussGreen_outward`, identify De Giorgi's distributional `TauCeti.perimeter volume ⊤ Ω` with `(surfaceMeasure (interior Ω)) univ` (`perimeter_eq_surfaceMeasure`), and evaluate normals and surface measures on round balls and spherical shells (`boundaryOutwardUnitNormal_closedBall`, `boundaryOutwardUnitNormal_annulus_outer`, `boundaryOutwardUnitNormal_annulus_inner`, `surfaceMeasure_closedBall`, `surfaceMeasure_annulus`).

**Main declarations**

- `TauCeti.PDE.IsCompactSmoothDomain`
- `TauCeti.PDE.interior_closedBall_eq_ball`
- `TauCeti.PDE.frontier_closedBall_eq_sphere`
- `TauCeti.PDE.isCompactSmoothDomain_closedBall`
- `TauCeti.PDE.isCompactSmoothDomain_annulus`
- `TauCeti.PDE.interior_annulus`
- `TauCeti.PDE.frontier_annulus`
- `TauCeti.PDE.boundaryInwardUnitNormal`
- `TauCeti.PDE.boundaryOutwardUnitNormal`
- `TauCeti.PDE.gaussGreen_outward`
- `TauCeti.PDE.perimeter_eq_surfaceMeasure`
- `TauCeti.PDE.boundaryOutwardUnitNormal_closedBall`
- `TauCeti.PDE.boundaryOutwardUnitNormal_annulus_outer`
- `TauCeti.PDE.boundaryOutwardUnitNormal_annulus_inner`
- `TauCeti.PDE.surfaceMeasure_closedBall`
- `TauCeti.PDE.surfaceMeasure_annulus`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Basic (Compact Smooth-Boundary Domains, Unit Normals, Gauss–Green, and De Giorgi Perimeter). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Basic (Compact Smooth-Boundary Domains, Unit Normals, Gauss–Green, and De Giorgi Perimeter). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Basic (Compact Smooth-Boundary Domains, Unit Normals, Gauss–Green, and De Giorgi Perimeter). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Basic (Compact Smooth-Boundary Domains, Unit Normals, Gauss–Green, and De Giorgi Perimeter). (6 declarations; Foote 1984; Federer 1959; Verchota 1984)

**Sources**: [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*


### Interior and Boundary Connectedness of Compact Smooth-Boundary Domains

`PaperLib.Geometry.SmoothBoundary.BoundaryConnected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/BoundaryConnected.lean) · 9 public theorems · 0 definitions · 727 lines

This module establishes the topological connectedness relations between a compact smooth-boundary domain `Ω ⊆ ℝⁿ`, its open interior `interior Ω`, its exterior complement `Ωᶜ`, and its smooth boundary `frontier Ω` in `TauCeti.PDE`:

1. **Interior and closure connectedness (`IsCompactSmoothDomain.isPreconnected_interior_iff`, `IsCompactSmoothDomain.isConnected_interior_iff`)**: for any compact smooth-boundary domain `Ω ⊆ ℝⁿ`, `interior Ω` is preconnected (respectively connected) if and only if `Ω` is preconnected (respectively connected), proved by gluing local open epigraph neighborhoods in smooth boundary graph charts.
2. **Boundary connectedness (`IsCompactSmoothDomain.isConnected_frontier_of_isConnected_of_isConnected_compl`, `IsCompactSmoothDomain.isConnected_frontier_of_isConnected_of_isMeanConvex`, `IsCompactSmoothDomain.isConnected_frontier_of_isConnected_of_isStrictlyMeanConvex`)**: if `Ω` and `Ωᶜ` are connected, then `frontier Ω` is connected, proved under standard Lean axioms by constructing a globally smooth closed `1`-form from a smooth bump separator of any putative boundary clopen splitting and integrating it via the radial Poincaré primitive. Combining this with exterior connectedness (`isConnected_compl_of_isMeanConvex`) shows that every connected mean-convex compact smooth-boundary domain in `ℝⁿ` (`n ≥ 2`) has connected boundary.
3. **Disjoint-union mean convexity and sharpness counterexamples (`IsCompactSmoothDomain.isMeanConvex_union_of_disjoint`, `IsCompactSmoothDomain.isStrictlyMeanConvex_union_of_disjoint`, `not_isConnected_frontier_closedBall_one`, `not_isConnected_frontier_union_closedBalls`)**: neither the dimension bound `n ≥ 2` nor connectedness of `Ω` can be omitted: in `ℝ¹`, the connected interval `closedBall 0 1` has disconnected two-point boundary, while in `ℝⁿ` (`n ≥ 2`), the union of two strictly separated closed balls is strictly mean-convex with connected exterior complement yet has disconnected domain and disconnected boundary.

**Main declarations**

- `TauCeti.PDE.IsCompactSmoothDomain.isPreconnected_interior_iff`
- `TauCeti.PDE.IsCompactSmoothDomain.isConnected_interior_iff`
- `TauCeti.PDE.IsCompactSmoothDomain.isConnected_frontier_of_isConnected_of_isConnected_compl`
- `TauCeti.PDE.IsCompactSmoothDomain.isConnected_frontier_of_isConnected_of_isMeanConvex`
- `TauCeti.PDE.IsCompactSmoothDomain.isConnected_frontier_of_isConnected_of_isStrictlyMeanConvex`
- `TauCeti.PDE.IsCompactSmoothDomain.isMeanConvex_union_of_disjoint`
- `TauCeti.PDE.IsCompactSmoothDomain.isStrictlyMeanConvex_union_of_disjoint`
- `TauCeti.PDE.not_isConnected_frontier_closedBall_one`
- `TauCeti.PDE.not_isConnected_frontier_union_closedBalls`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.BoundaryConnected (Interior and Boundary Connectedness of Compact Smooth-Boundary Domains). (9 declarations; Lima 1988; Foote 1984)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Lima 1988](https://doi.org/10.1080/00029890.1988.11971963), *The Jordan-Brouwer Separation Theorem for Smooth Hypersurfaces*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*


### `C¹` Bounded Defining Domains, Graph Charts, and Outward Normals

`PaperLib.Geometry.SmoothBoundary.C1DomainCharts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/C1DomainCharts.lean) · 20 public theorems · 2 definitions · 1,029 lines

Flags: 1 formalization caveat

This module develops `C¹` bounded defining domains `Ω ⊆ ℝⁿ` (`n ≥ 2`), local `C¹` boundary graph charts, the chart-independent outward unit normal, and finiteness/positivity of the `(n - 1)`-dimensional surface measure `TauCeti.PDE.surfaceMeasure Ω`:

1. **`C¹` bounded defining domains (`SmoothBoundary.IsC1DefiningDomain`)**: open bounded sets in `EuclideanSpace ℝ (Fin n)` locally cut out by `{φ < 0}` with `φ ∈ C¹`, `φ x₀ = 0`, and `∇φ x₀ ≠ 0` along `frontier Ω`.
2. **Local `C¹` graph charts (`SmoothBoundary.exists_c1GraphChart_of_definingFunction`)** and tangent curves (`SmoothBoundary.exists_c1_frontier_curve`).
3. **Chart-independent outward unit normal (`SmoothBoundary.c1DefiningOutwardNormal`)**: uniqueness across overlapping defining functions, unit norm and continuity on `frontier Ω`, and finiteness/positivity of `TauCeti.PDE.surfaceMeasure Ω`.

**Main declarations**

- `SmoothBoundary.IsC1DefiningDomain`, `SmoothBoundary.isC1DefiningDomain_def`, `SmoothBoundary.isC1DefiningDomain_iff`
- `SmoothBoundary.exists_c1GraphChart_of_definingFunction`, `SmoothBoundary.exists_c1_frontier_curve`
- `SmoothBoundary.c1DefiningOutwardNormal`, `SmoothBoundary.c1DefiningOutwardNormal_eq_of_defining`, `SmoothBoundary.norm_c1DefiningOutwardNormal`, `SmoothBoundary.continuousOn_c1DefiningOutwardNormal`
- `SmoothBoundary.surfaceMeasure_c1DefiningDomain_lt_top`, `SmoothBoundary.surfaceMeasure_c1DefiningDomain_ball_pos`
- `SmoothBoundary.isC1DefiningDomain_ball`, `SmoothBoundary.not_isC1DefiningDomain_empty`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.C1DomainCharts (C¹ Bounded Defining Domains, Graph Charts, and Outward Normals). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.C1DomainCharts (C¹ Bounded Defining Domains, Graph Charts, and Outward Normals). (5 declarations; Foote 1984; Federer 1959; Verchota 1984)

**Sources**: [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*


### Gauss–Green Divergence Theorem on `C¹` Bounded Defining Domains

`PaperLib.Geometry.SmoothBoundary.C1DomainGreen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/C1DomainGreen.lean) · 3 public theorems · 1 definitions · 1,071 lines

This module proves the Gauss–Green divergence theorem (`SmoothBoundary.gaussGreen_c1DefiningDomain`) for `C¹` bounded defining domains `Ω ⊆ ℝⁿ` (`n ≥ 2`) from `SmoothBoundary.C1DomainCharts`, together with the tangential second fundamental form identity (`SmoothBoundary.inner_normal_fderiv_tangential`).

**Main declarations**

- `SmoothBoundary.gaussGreen_c1DefiningDomain`
- `SmoothBoundary.inner_normal_fderiv_tangential`
- `SmoothBoundary.gaussGreen_c1DefiningDomain_ball_id`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.C1DomainGreen (Gauss–Green Divergence Theorem on C¹ Bounded Defining Domains). (3 declarations; Foote 1984; Federer 1959; Verchota 1984)

**Sources**: [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*


### `C¹`-Boundary Euclidean Domains, Regularity, and Criteria

`PaperLib.Geometry.SmoothBoundary.C1Domains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/C1Domains.lean) · 35 public theorems · 4 definitions · 658 lines

This module develops the geometric API for bounded open `C¹` Euclidean domains `Ω ⊆ ℝⁿ` and extends the inward and outward unit normal theory of `PaperLib.Geometry.SmoothBoundary.Basic` to arbitrary `C¹` defining functions in **all** ambient dimensions `n : ℕ` (including `n = 1`):

1. **`C¹`-bounded and `C¹`-connected domains** (`EuclideanDomain.IsC1BoundedDomain`, `EuclideanDomain.IsC1ConnectedDomain`): open bounded sets locally cut out along `frontier Ω` as strict sublevel sets `{y | φ y < 0}` of `C¹` defining functions with nonvanishing gradient, proving compact closure, regular openness (`interior (closure Ω) = Ω`), frontier invariance (`frontier (interior Ω) = frontier Ω`), and positive finite Lebesgue measure in the connected case.
2. **Smooth bridges, criteria, invariance, and separating witnesses**: inclusions `IsSmoothBoundedDomain.isC1BoundedDomain` and `IsSmoothConnectedDomain.isC1ConnectedDomain`, global `C¹` sublevel criterion (`isC1BoundedDomain_of_sublevel`), Euclidean balls, 1D open intervals, spherical shells, disjoint-closure unions, affine-isometry invariance, negative witnesses (`∅`, closed balls, open half-spaces), and an explicit `C¹` connected planar domain `c1NonSmoothDomain` that fails `IsSmoothBoundedDomain`.
3. **Dimension-free `C¹` inward and outward unit normals**: the `C¹` inverse-function-theorem characterization `hasInwardUnitNormalAt_iff_of_c1DefiningFunction` valid for every `n : ℕ`, uniqueness and existence of `boundaryInwardUnitNormal` and `boundaryOutwardUnitNormal` along `frontier Ω`, continuity of both unit normal fields on `frontier Ω`, and explicit boundary normal formulas on Euclidean balls (`n ≥ 1`) and one-dimensional open intervals (`n = 1`).

**Main declarations**

- `EuclideanDomain.IsC1BoundedDomain`, `EuclideanDomain.IsC1ConnectedDomain`
- `EuclideanDomain.IsC1BoundedDomain.interior_closure`, `EuclideanDomain.IsC1BoundedDomain.frontier_interior`
- `EuclideanDomain.isC1BoundedDomain_of_isSmoothBoundedDomain`, `EuclideanDomain.isC1ConnectedDomain_of_isSmoothConnectedDomain`
- `EuclideanDomain.isC1BoundedDomain_of_sublevel`, `EuclideanDomain.isC1BoundedDomain_ball`, `EuclideanDomain.isC1ConnectedDomain_ball`, `EuclideanDomain.isC1ConnectedDomain_Ioo_oneDim`, `EuclideanDomain.isC1BoundedDomain_ball_diff_closedBall`
- `EuclideanDomain.c1NonSmoothDomain`, `EuclideanDomain.isC1ConnectedDomain_c1NonSmoothDomain`, `EuclideanDomain.not_isSmoothBoundedDomain_c1NonSmoothDomain`
- `EuclideanDomain.hasInwardUnitNormalAt_iff_of_c1DefiningFunction`
- `EuclideanDomain.IsC1BoundedDomain.hasInwardUnitNormalAt_unique`, `EuclideanDomain.IsC1BoundedDomain.hasInwardUnitNormalAt_boundaryInwardUnitNormal`, `EuclideanDomain.IsC1BoundedDomain.hasInwardUnitNormalAt_iff_eq_boundaryInwardUnitNormal`, `EuclideanDomain.IsC1BoundedDomain.norm_boundaryInwardUnitNormal`, `EuclideanDomain.IsC1BoundedDomain.norm_boundaryOutwardUnitNormal`, `EuclideanDomain.IsC1BoundedDomain.boundaryOutwardUnitNormal_eq_of_definingFunction`, `EuclideanDomain.IsC1BoundedDomain.continuousOn_boundaryOutwardUnitNormal`
- `EuclideanDomain.boundaryOutwardUnitNormal_ball_of_pos`, `EuclideanDomain.frontier_Ioo_oneDim`, `EuclideanDomain.boundaryOutwardUnitNormal_Ioo_oneDim_left`, `EuclideanDomain.boundaryOutwardUnitNormal_Ioo_oneDim_right`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.C1Domains (C¹-Boundary Euclidean Domains, Regularity, and Criteria). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.C1Domains (C¹-Boundary Euclidean Domains, Regularity, and Criteria). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.C1Domains (C¹-Boundary Euclidean Domains, Regularity, and Criteria). (5 declarations; Foote 1984; Federer 1959; Verchota 1984)

**Sources**: [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*


### Dimension-Free `C¹` Inward and Outward Unit Normals

`PaperLib.Geometry.SmoothBoundary.C1Normals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/C1Normals.lean) · 15 public theorems · 1 definitions · 977 lines

This module characterizes inward and outward unit normal vector fields on `C¹`-bounded domains `Ω ⊆ ℝⁿ` in **all** ambient dimensions `n : ℕ` (including `n = 1`), proves uniqueness, existence, and boundary continuity of `boundaryInwardUnitNormal` and `boundaryOutwardUnitNormal` along `frontier Ω`, computes explicit normals on Euclidean balls and 1D intervals, and proves that `c1NonSmoothDomain` is not a smooth bounded domain (`IsSmoothBoundedDomain`).

**Main declarations**

- `EuclideanDomain.hasInwardUnitNormalAt_iff_of_c1DefiningFunction`
- `EuclideanDomain.IsC1BoundedDomain.hasInwardUnitNormalAt_unique`, `EuclideanDomain.IsC1BoundedDomain.hasInwardUnitNormalAt_boundaryInwardUnitNormal`, `EuclideanDomain.IsC1BoundedDomain.hasInwardUnitNormalAt_iff_eq_boundaryInwardUnitNormal`, `EuclideanDomain.IsC1BoundedDomain.norm_boundaryInwardUnitNormal`, `EuclideanDomain.IsC1BoundedDomain.norm_boundaryOutwardUnitNormal`, `EuclideanDomain.IsC1BoundedDomain.boundaryOutwardUnitNormal_eq_of_definingFunction`, `EuclideanDomain.IsC1BoundedDomain.continuousOn_boundaryOutwardUnitNormal`, `EuclideanDomain.IsC1BoundedDomain.continuousOn_boundaryInwardUnitNormal`
- `EuclideanDomain.boundaryOutwardUnitNormal_ball_of_pos`, `EuclideanDomain.boundaryOutwardUnitNormal_closedBall_of_pos`, `EuclideanDomain.frontier_Ioo_oneDim`, `EuclideanDomain.boundaryOutwardUnitNormal_Ioo_oneDim_left`, `EuclideanDomain.boundaryOutwardUnitNormal_Ioo_oneDim_right`
- `EuclideanDomain.not_isSmoothBoundedDomain_c1NonSmoothDomain`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.C1Normals (Dimension-Free C¹ Inward and Outward Unit Normals). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)

**Sources**: [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*


### Closed-Ray Chord Lengths, Power-Chord Moments, and Compact-Domain Bridges

`PaperLib.Geometry.SmoothBoundary.ChordMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/ChordMoments.lean) · 36 public theorems · 1 definitions · 942 lines

Flags: 1 formalization caveat

Standard Lean axioms integral-geometric closed-chord theory, `(α + 1)` power-chord moment reductions, and `IsCompactSmoothDomain` bridges on smooth bounded domains in `EuclideanSpace ℝ (Fin n)` (`n ≥ 2`), building on `PaperLib.Geometry.SmoothBoundary.Basic` and `PaperLib.Geometry.SmoothBoundary.ChordSantalo`:

1. **Directed closed-ray chord length (`closedChordLength`)**: closed-ray chord length `closedChordLength K (x, σ)` of a closed set `K` (matching Chodosh–Ruohoniemi's `ℓ(p, v) = sup {t ≥ 0 : p + [0, t] v ⊆ M}`), membership on `[0, closedChordLength K u]`, diameter bound, comparison `chordLength Ω u ≤ closedChordLength (closure Ω) u`, shift identity along closed rays, upper semicontinuity off `σ = 0`, and unconditional Borel measurability.
2. **Closed-vs-open chord almost-everywhere equality and `(α + 1)` power-chord moments**: almost-everywhere agreement `closedChordLength (closure Ω) = chordLength Ω` under both `(volume.restrict Ω).prod (unitSphereMeasure n)` and `inwardBundleMeasure Ω`, together with the `ℝ≥0∞` and Bochner `1`-dimensional Riesz/chord power moment identities (`α > -1`) `∫_{Ω × S^{n-1}} d(z, σ)^α = (α + 1)⁻¹ ∫_{U⁺} d(x, σ)^{α + 1} dμ_{U⁺}` and explicit round-ball boundary chord evaluations (`chordLength_ball_sphere`, `closedChordLength_closedBall_sphere`).
3. **Compact smooth-boundary domain (`IsCompactSmoothDomain`) bridges**: frontier volume nullity `volume (frontier Ω) = 0`, interior almost-everywhere equality `interior Ω =ᵐ[volume] Ω`, inward unit normal alignment on `frontier Ω`, and direct specializations of Santaló's kinematic, volume, and `(α + 1)` power-chord moment identities to `closedChordLength Ω` on `Ω = closure (interior Ω)`.

**Main declarations**

- `TauCeti.PDE.closedChordLength`, `TauCeti.PDE.closedChordLength_def`, `TauCeti.PDE.closedChordLength_nonneg`, `TauCeti.PDE.closedChordLength_of_notMem`, `TauCeti.PDE.closedChordLength_empty`, `TauCeti.PDE.closedChordLength_of_zero_dir`, `TauCeti.PDE.mem_of_le_closedChordLength`, `TauCeti.PDE.closedChordLength_le_of_notMem`, `TauCeti.PDE.closedChordLength_le_diam`, `TauCeti.PDE.chordLength_le_closedChordLength_closure`, `TauCeti.PDE.closedChordLength_shift`, `TauCeti.PDE.upperSemicontinuousOn_closedChordLength`, `TauCeti.PDE.measurable_closedChordLength`.
- `TauCeti.PDE.ae_closedChordLength_closure_eq_chordLength`, `TauCeti.PDE.ae_inwardBundleMeasure_closedChordLength_eq_chordLength`, `TauCeti.PDE.santalo_integral_closedChordLength`, `TauCeti.PDE.santalo_lintegral_rpow_chordLength`, `TauCeti.PDE.santalo_lintegral_rpow_closedChordLength`, `TauCeti.PDE.santalo_integral_rpow_chordLength`, `TauCeti.PDE.santalo_integral_rpow_closedChordLength`, `TauCeti.PDE.chordLength_ball_sphere`, `TauCeti.PDE.closedChordLength_closedBall_sphere`.
- `TauCeti.PDE.inwardUnitNormal_interior`, `TauCeti.PDE.IsCompactSmoothDomain.volume_frontier_eq_zero`, `TauCeti.PDE.IsCompactSmoothDomain.ae_interior_eq`, `TauCeti.PDE.IsCompactSmoothDomain.volume_restrict_interior_eq`, `TauCeti.PDE.IsCompactSmoothDomain.volume_interior_eq`, `TauCeti.PDE.IsCompactSmoothDomain.volume_real_interior_eq`, `TauCeti.PDE.IsCompactSmoothDomain.inwardUnitNormal_interior_eq`, `TauCeti.PDE.IsCompactSmoothDomain.ae_closedChordLength_eq_chordLength_interior`, `IsCompactSmoothDomain.ae_inwardBundleMeasure_closedChordLength_eq_chordLength_interior`, `TauCeti.PDE.IsCompactSmoothDomain.santalo_integral`, `TauCeti.PDE.IsCompactSmoothDomain.santalo_integral_closedChordLength`, `TauCeti.PDE.IsCompactSmoothDomain.santalo_volume_eq_integral_closedChordLength`, `TauCeti.PDE.IsCompactSmoothDomain.santalo_volume_eq_integral_closedChordLength_three`, `TauCeti.PDE.IsCompactSmoothDomain.santalo_lintegral_rpow_closedChordLength`, `TauCeti.PDE.IsCompactSmoothDomain.santalo_integral_rpow_closedChordLength`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.ChordMoments (Closed-Ray Chord Lengths, Power-Chord Moments, and Compact-Domain Bridges). (15 declarations; Zhang 1991; Mazzolo, Roesslinger & Gille 2003; Muratov & Knüpfer 2013; Federer 1959)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.ChordMoments (Closed-Ray Chord Lengths, Power-Chord Moments, and Compact-Domain Bridges). (15 declarations; Zhang 1991; Mazzolo, Roesslinger & Gille 2003; Muratov & Knüpfer 2013; Federer 1959)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.ChordMoments (Closed-Ray Chord Lengths, Power-Chord Moments, and Compact-Domain Bridges). (6 declarations; Zhang 1991; Mazzolo, Roesslinger & Gille 2003; Muratov & Knüpfer 2013; Federer 1959)

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Zhang 1991](https://doi.org/10.1007/bf00182294), *Restricted chord projection and affine inequalities*; [Mazzolo, Roesslinger & Gille 2003](https://doi.org/10.1063/1.1622446), *Properties of chord length distributions of nonconvex bodies*; [Muratov & Knüpfer 2013](https://doi.org/10.1002/cpa.21479), *On an Isoperimetric Problem with a Competing Nonlocal Term II: The General Case*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*


### Chord Lengths and the Liouville–Santaló Kinematic Formula

`PaperLib.Geometry.SmoothBoundary.ChordSantalo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/ChordSantalo.lean) · 22 public theorems · 4 definitions · 1,310 lines

Flags: 1 formalization caveat

Standard Lean axioms integral-geometric chord theory on smooth bounded domains `Ω ⊆ EuclideanSpace ℝ (Fin n)` (`n ≥ 2`), building on `PaperLib.Geometry.SmoothBoundary.Santalo`:

1. **Directed open-ray chord length (`chordLength`)**: first-exit forward chord length `chordLength Ω (x, σ)` of an open domain `Ω`, positivity on interior points and on the inward unit-sphere bundle `inwardSphereBundle Ω`, frontier exit characterization, shift identity `chordLength Ω (x + t • σ, σ) = chordLength Ω (x, σ) - t` along interior rays, lower semicontinuity on `Ω ×ˢ univ`, and unconditional Borel measurability via an `F_{σδ}` compact-interval tube representation.
2. **Liouville–Santaló kinematic formula (`santalo_direction_lintegral`, `santalo_integral`)**: grazing-ray tube nullity (`volume_grazingTube_eq_zero`), directional ray-chart decomposition, `ℝ≥0∞` Tonelli pushforward (`santalo_lintegral_of_measurable`, `map_rayParamMap_inwardBundleMeasure`), Banach-space integrability transfer (`santalo_integrable_iff`), Bochner Fubini kinematic formula (`santalo_integral`), and the Crofton–Santaló volume identities (`santalo_volume_eq_integral_chordLength`, `santalo_volume_eq_integral_chordLength_three`).

**Main declarations**

- `TauCeti.PDE.chordLength`, `TauCeti.PDE.chordLength_def`, `TauCeti.PDE.chordLength_nonneg`, `TauCeti.PDE.chordLength_empty`, `TauCeti.PDE.chordLength_of_zero_dir`, `TauCeti.PDE.chordLength_of_notMem_closure`.
- `TauCeti.PDE.mem_domain_of_lt_chordLength`, `TauCeti.PDE.chordLength_le_of_notMem`, `TauCeti.PDE.chordLength_pos_of_mem_open`, `TauCeti.PDE.chordLength_pos_of_inwardSphereBundle`, `TauCeti.PDE.exit_mem_frontier_of_chordLength_pos`, `TauCeti.PDE.chordLength_le_diam_closure`, `TauCeti.PDE.chordLength_shift`.
- `TauCeti.PDE.lowerSemicontinuousOn_chordLength`, `TauCeti.PDE.measurable_chordLength`.
- `TauCeti.PDE.volume_grazingTube_eq_zero`, `TauCeti.PDE.santalo_direction_lintegral`, `TauCeti.PDE.santalo_lintegral_of_measurable`, `TauCeti.PDE.map_rayParamMap_inwardBundleMeasure`, `TauCeti.PDE.santalo_integrable_iff`, `TauCeti.PDE.santalo_integral`, `TauCeti.PDE.santalo_volume_eq_integral_chordLength`, `TauCeti.PDE.santalo_volume_eq_integral_chordLength_three`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.ChordSantalo (Chord Lengths and the Liouville–Santaló Kinematic Formula). (15 declarations; Zhang 1991; Mazzolo, Roesslinger & Gille 2003; Muratov & Knüpfer 2013; Federer 1959)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.ChordSantalo (Chord Lengths and the Liouville–Santaló Kinematic Formula). (7 declarations; Zhang 1991; Mazzolo, Roesslinger & Gille 2003; Muratov & Knüpfer 2013; Federer 1959)

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Zhang 1991](https://doi.org/10.1007/bf00182294), *Restricted chord projection and affine inequalities*; [Mazzolo, Roesslinger & Gille 2003](https://doi.org/10.1063/1.1622446), *Properties of chord length distributions of nonconvex bodies*; [Muratov & Knüpfer 2013](https://doi.org/10.1002/cpa.21479), *On an Isoperimetric Problem with a Competing Nonlocal Term II: The General Case*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*


### $C^k$ Bounded Domains, Local Graph Charts, and Rescaled Tubular Metrics

`PaperLib.Geometry.SmoothBoundary.CkDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/CkDomain.lean) · 73 public theorems · 21 definitions · 1,225 lines

Flags: 1 formalization caveat

This module establishes (under standard Lean axioms) the geometric foundations for $C^k$ bounded Euclidean domains, three-dimensional cylinders, local boundary graph charts, tubular coordinates, and rescaled pullback metrics:

1. **$C^n$ bounded domains** (`SmoothBoundary.IsCkBoundedDomain`): local $C^n$ defining-function regularity on `EuclideanSpace ℝ (Fin d)`, equivalence at $n = \infty$ with `TauCeti.PDE.IsSmoothBoundedDomain`, monotonicity in regularity, compactness of closure and frontier, open Euclidean balls, and closed-ball non-example.
2. **Disks and cylinders** (`SmoothBoundary.disk2`, `SmoothBoundary.closedDisk2`, `SmoothBoundary.cylinder3`, `SmoothBoundary.openCylinder3`, `SmoothBoundary.openCylinder3Opens`): closedness, openness, boundedness, compactness, convexity, closure identity, and containment of the unit sphere.
3. **Orthonormal frames, local graph charts, and curvature** (`SmoothBoundary.IsOrthonormalFrameAt`, `SmoothBoundary.proj2CLM`, `SmoothBoundary.proj2`, `SmoothBoundary.localGraphMap`, `SmoothBoundary.localTubularChart`, `SmoothBoundary.rescaledTubularChart`, `SmoothBoundary.IsLocalGraphChart`, `SmoothBoundary.boundarySecondFundamentalForm`, `SmoothBoundary.localSecondFundamentalForm`, `SmoothBoundary.localMeanCurvature`, `SmoothBoundary.IsNondegenerateCriticalPointOn`): positively oriented orthonormal frames, local boundary graph coordinates, inward normal identification via `TauCeti.PDE.boundaryInwardUnitNormal`, boundary second fundamental form, local second fundamental form, mean curvature, and nondegenerate boundary critical points.
4. **Rescaled pullback metric and first-order variation** (`SmoothBoundary.pullbackMetricMatrix`, `SmoothBoundary.rescaledPullbackMetric`, `SmoothBoundary.explicitRescaledMetric`, `SmoothBoundary.firstOrderMetricVariation`): exact derivative of the rescaled tubular chart, closed-form matrix formula for the rescaled pullback metric, symmetry, positive definiteness, first-order linearization at $\lambda = 0$ in terms of the second fundamental form, and the quadratic paraboloid curvature check.

**Main declarations**

- `SmoothBoundary.IsCkBoundedDomain`, `SmoothBoundary.isCkBoundedDomain_top_iff`, `SmoothBoundary.isCkBoundedDomain_ball`, `SmoothBoundary.not_isCkBoundedDomain_closedBall`.
- `SmoothBoundary.disk2`, `SmoothBoundary.closedDisk2`, `SmoothBoundary.cylinder3`, `SmoothBoundary.openCylinder3`, `SmoothBoundary.openCylinder3Opens`, `SmoothBoundary.isCompact_cylinder3`, `SmoothBoundary.convex_openCylinder3`, `SmoothBoundary.closure_openCylinder3_eq`, `SmoothBoundary.sphere_subset_cylinder3`.
- `SmoothBoundary.IsOrthonormalFrameAt`, `SmoothBoundary.proj2CLM`, `SmoothBoundary.proj2`, `SmoothBoundary.localGraphMap`, `SmoothBoundary.localTubularChart`, `SmoothBoundary.rescaledTubularChart`, `SmoothBoundary.IsLocalGraphChart`, `SmoothBoundary.boundarySecondFundamentalForm`, `SmoothBoundary.localSecondFundamentalForm`, `SmoothBoundary.localMeanCurvature`, `SmoothBoundary.IsNondegenerateCriticalPointOn`.
- `SmoothBoundary.pullbackMetricMatrix`, `SmoothBoundary.rescaledPullbackMetric`, `SmoothBoundary.explicitRescaledMetric`, `SmoothBoundary.firstOrderMetricVariation`, `SmoothBoundary.fderiv_rescaledTubularChart_single`, `SmoothBoundary.rescaledPullbackMetric_eq_explicit`, `SmoothBoundary.explicitRescaledMetric_posDef`, `SmoothBoundary.hasDerivAt_rescaledPullbackMetric_zero`, `SmoothBoundary.localSecondFundamentalForm_paraboloid`, `SmoothBoundary.localMeanCurvature_paraboloid`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.CkDomain (C^k Bounded Domains, Local Graph Charts, and Rescaled Tubular Metrics). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.CkDomain (C^k Bounded Domains, Local Graph Charts, and Rescaled Tubular Metrics). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.CkDomain (C^k Bounded Domains, Local Graph Charts, and Rescaled Tubular Metrics). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.CkDomain (C^k Bounded Domains, Local Graph Charts, and Rescaled Tubular Metrics). (15 declarations; Foote 1984; Federer 1959; Verchota 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.CkDomain (C^k Bounded Domains, Local Graph Charts, and Rescaled Tubular Metrics). (13 declarations; Foote 1984; Federer 1959; Verchota 1984)

**Sources**: [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*


### Boundary Mean-Curvature Comparison Principle and Connected Exterior Complements

`PaperLib.Geometry.SmoothBoundary.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/Comparison.lean) · 13 public theorems · 0 definitions · 907 lines

This module develops the geometric maximum-principle consequences for boundary mean curvature on compact smooth-boundary domains `Ω ⊆ ℝⁿ` (`n ≥ 2`) in `TauCeti.PDE`:

1. **Geometric tangency comparison (`inner_boundaryShapeOperator_le_of_subset`, `boundaryMeanCurvature_le_of_subset`)**: if `Ω₁ ⊆ Ω₂` are compact smooth-boundary domains sharing a boundary point `x₀ ∈ frontier Ω₁ ∩ frontier Ω₂`, then their inward and outward unit normals agree at `x₀`, the outward shape operators satisfy `⟪boundaryShapeOperator Ω₂ x₀ v, v⟫_ℝ ≤ ⟪boundaryShapeOperator Ω₁ x₀ v, v⟫_ℝ` for every `v ∈ ℝⁿ`, and `boundaryMeanCurvature Ω₂ x₀ ≤ boundaryMeanCurvature Ω₁ x₀`.
2. **Circumscribing-ball lower bound and strictly mean-convex boundary points (`div_le_boundaryMeanCurvature_of_subset_closedBall`, `exists_mem_frontier_div_le_boundaryMeanCurvature`, `exists_mem_frontier_boundaryMeanCurvature_pos`)**: every nonempty compact smooth-boundary domain `Ω ⊆ closedBall c R` satisfies `0 < R` and admits `x ∈ frontier Ω` with `((n : ℝ) - 1) / R ≤ boundaryMeanCurvature Ω x`, and in particular every nonempty compact smooth-boundary domain admits `x ∈ frontier Ω` with `0 < boundaryMeanCurvature Ω x`.
3. **Connectedness of the exterior complement (`IsCompactSmoothDomain.isPreconnected_compl_of_isMeanConvex`, `isConnected_compl_of_isMeanConvex`) and spherical-shell sharpness**: if `Ω` is a compact smooth-boundary domain with `IsMeanConvex Ω`, then `Ωᶜ` cannot trap any bounded connected cavity component, so `Ωᶜ` is connected; conversely, spherical shells `closedBall c r₂ \ ball c r₁` (`0 < r₁ < r₂`) fail `IsMeanConvex` and have disconnected exterior complements.

**Main declarations**

- `TauCeti.PDE.boundaryInwardUnitNormal_eq_of_subset`
- `TauCeti.PDE.boundaryOutwardUnitNormal_eq_of_subset`
- `TauCeti.PDE.inner_boundaryShapeOperator_le_of_subset`
- `TauCeti.PDE.boundaryMeanCurvature_le_of_subset`
- `TauCeti.PDE.div_le_boundaryMeanCurvature_of_subset_closedBall`
- `TauCeti.PDE.exists_mem_frontier_div_le_boundaryMeanCurvature`
- `TauCeti.PDE.exists_mem_frontier_boundaryMeanCurvature_pos`
- `TauCeti.PDE.IsCompactSmoothDomain.isPreconnected_compl_of_isMeanConvex`
- `TauCeti.PDE.isConnected_compl_of_isMeanConvex`
- `TauCeti.PDE.annulus_nonempty`
- `TauCeti.PDE.not_isPreconnected_compl_annulus`
- `TauCeti.PDE.not_isConnected_compl_annulus`
- `TauCeti.PDE.exists_isCompactSmoothDomain_not_isConnected_compl`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Comparison (Boundary Mean-Curvature Comparison Principle and Connected Exterior Complements). (13 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*; [Huisken 1984](https://doi.org/10.4310/jdg/1214438998), *Flow by mean curvature of convex surfaces into spheres*; [Yau 1974](https://doi.org/10.2307/2373638), *Submanifolds with Constant Mean Curvature*; [Koufogiorgos & Hasanis 1977](https://doi.org/10.1090/s0002-9939-1977-0487927-7), *A characteristic property of the sphere*


### Convex Sublevel Separation and Radial Sphere Homeomorphism

`PaperLib.Geometry.SmoothBoundary.ConvexSublevelSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/ConvexSublevelSeparation.lean) · 6 public theorems · 0 definitions · 604 lines

This module establishes topological and differential-geometric properties of convex sets and regular sublevel sets of $C^1$/$C^2$ convex functions in `EuclideanSpace ℝ (Fin n)` (`n ≥ 2`):

1. **Boundary sphere homeomorphism (`SmoothBoundary.convex_frontier_homeomorph_sphere`, `SmoothBoundary.isConnected_frontier_of_convex`)**: for any nonempty bounded open convex set `U ⊆ ℝⁿ` (`n ≥ 2`), radial projection from any `x₀ ∈ U` is a homeomorphism `frontier U ≃ₜ Metric.sphere 0 1`, making `frontier U` compact and connected.
2. **Hessian positivity and strict convexity (`SmoothBoundary.strictConvexOn_of_hessianBilin_pos`, `SmoothBoundary.critical_unique_of_hessianBilin_pos`)**: positive definiteness of the second Fréchet derivative on a convex set implies strict convexity and uniqueness of critical points.
3. **Convex sublevel separation (`SmoothBoundary.convex_sublevel_separation`)**: a bounded open convex domain `M` and a convex `C¹` function `q` whose boundary values strictly exceed `t` and interior minimum is `< t` determine a regular level hypersurface `S = M ∩ {q = t}` equal to a connected component of `{q = t}` with `levelSetEnclosed S = M ∩ {q < t}`.
4. **Sphere witness (`SmoothBoundary.levelSetEnclosed_sphere`)**: non-vacuity computation showing `levelSetEnclosed (Metric.sphere 0 1) = Metric.ball 0 1` in `ℝ²`.

**Public declarations** (extracted from source; the module docstring lists none)

`convex_frontier_homeomorph_sphere`, `isConnected_frontier_of_convex`, `strictConvexOn_of_hessianBilin_pos`, `critical_unique_of_hessianBilin_pos`, `convex_sublevel_separation`, `levelSetEnclosed_sphere`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.ConvexSublevelSeparation (Convex Sublevel Separation and Radial Sphere Homeomorphism). (6 declarations; Lima 1988; Foote 1984)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Lima 1988](https://doi.org/10.1080/00029890.1988.11971963), *The Jordan-Brouwer Separation Theorem for Smooth Hypersurfaces*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*


### Evolving Smooth Boundaries, Material Derivatives, and Transport Identities

`PaperLib.Geometry.SmoothBoundary.EvolvingTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/EvolvingTransport.lean) · 14 public theorems · 7 definitions · 1,402 lines

This module develops intrinsic material and normal time derivatives, Reynolds' evolving-domain transport theorem, the evolving-boundary surface transport theorem, smooth spacetime outward normal extensions, and the commutator between the material derivative and the tangential gradient on compact smooth-boundary Euclidean domains `Ω₀ ⊆ ℝⁿ`:

1. **Material and normal time derivatives (`SmoothBoundary.circMaterialDeriv`, `SmoothBoundary.normalTimeDeriv`)**: intrinsic boundary invariance along `frontier (Φ s '' Ω₀)` and spacetime extension formulas (`circMaterialDeriv_eq_of_extension`, `normalTimeDeriv_eq_of_extension`).
2. **Reynolds and evolving surface transport (`SmoothBoundary.reynoldsTransport_evolvingDomain`, `SmoothBoundary.surfaceTransport_evolvingBoundary`, `SmoothBoundary.surfaceTransport_evolvingBoundary_smooth`)**: differentiation of volume and surface integrals over `Ω(t) = Φ(t)(Ω₀)` in terms of Eulerian divergence and tangential divergence.
3. **Spacetime normal extensions and tangential-gradient commutator (`SmoothBoundary.exists_evolvingOutwardNormalExtension`, `SmoothBoundary.circMaterialDeriv_tangentialGrad_comm`)**: construction of `C¹` spacetime unit normal extensions near `{t₀} ×ˢ frontier (Φ t₀ '' Ω₀)` and the exact commutator formula for `∂^∘ (∇_{∂Ω} ψ) - ∇_{∂Ω(t₀)} (∂^∘ ψ)`.

**Main declarations**

- `SmoothBoundary.circMaterialDeriv`, `SmoothBoundary.circMaterialDeriv_def`, `SmoothBoundary.circMaterialDeriv_apply`, `SmoothBoundary.circMaterialDeriv_eq_of_eqOn_evolvingBoundary`, `SmoothBoundary.circMaterialDeriv_eq_add_fderiv`, `SmoothBoundary.circMaterialDeriv_eq_of_extension`
- `SmoothBoundary.normalTimeDeriv`, `SmoothBoundary.normalTimeDeriv_def`, `SmoothBoundary.normalTimeDeriv_apply`, `SmoothBoundary.normalTimeDeriv_eq_of_eqOn_evolvingBoundary`, `SmoothBoundary.normalTimeDeriv_eq_of_extension`
- `SmoothBoundary.reynoldsTransport_evolvingDomain`, `SmoothBoundary.surfaceTransport_evolvingBoundary`, `SmoothBoundary.surfaceTransport_evolvingBoundary_smooth`
- `SmoothBoundary.exists_evolvingOutwardNormalExtension`, `SmoothBoundary.circMaterialDeriv_tangentialGrad_comm`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.EvolvingTransport (Evolving Smooth Boundaries, Material Derivatives, and Transport Identities). (14 declarations; Dziuk & Elliott 2013; Allard 1972; Huisken 1984)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*; [Huisken 1984](https://doi.org/10.4310/jdg/1214438998), *Flow by mean curvature of convex surfaces into spheres*


### Surface Divergence Theorem and First Variation of Volume and De Giorgi Perimeter

`PaperLib.Geometry.SmoothBoundary.FirstVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/FirstVariation.lean) · 10 public theorems · 2 definitions · 1,254 lines

This module develops the surface divergence theorem and the first-variation calculus of enclosed volume and De Giorgi perimeter along ambient deformations `Φ_t(x) = x + t • X x` of compact smooth-boundary Euclidean domains `Ω ⊆ ℝⁿ` (`IsCompactSmoothDomain`) in `TauCeti.PDE`:

1. **Surface divergence theorem (`integrable_boundaryTangentialDiv`, `integral_boundaryTangentialDiv_eq`, `integral_boundaryTangentialDiv_eq_zero_of_tangential`, `integral_boundaryMeanCurvature_mul_inner_self`)**: for `n ≥ 2` and `X ∈ C²(ℝⁿ, ℝⁿ)`, integrating `boundaryTangentialDiv Ω X` over `surfaceMeasure (interior Ω)` yields the boundary integral of `boundaryMeanCurvature Ω * ⟪X, boundaryOutwardUnitNormal Ω⟫_ℝ`. In particular, tangential `C²` fields have zero boundary integral of tangential divergence, and setting `X = id` yields Minkowski's first integral identity `∫ H_{∂Ω} ⟪x, ν_out⟫ dσ = (n - 1) σ(∂Ω)`.
2. **Ambient deformation geometry (`eventually_frontier_deformation`, `eventually_isCompactSmoothDomain_deformation`)**: for `X ∈ C¹(ℝⁿ, ℝⁿ)`, small-time ambient maps `x ↦ x + t • X x` preserve topological frontiers `frontier (Φ_t '' Ω) = Φ_t '' frontier Ω`, and for `X ∈ C^∞(ℝⁿ, ℝⁿ)` they preserve `IsCompactSmoothDomain`.
3. **First variation of enclosed volume and De Giorgi perimeter (`hasDerivAt_volume_real_deformation`, `hasDerivAt_volume_real_deformation_eq_boundary_integral`, `hasDerivAt_perimeter_toReal_deformation`, `hasDerivAt_perimeter_toReal_deformation_eq_meanCurvature`)**: differentiating Jacobian determinants and Piola cofactor pullbacks of unit-ball test vector fields under the integral sign establishes both the divergence and boundary-normal forms of `(d/dt)|_{t=0} |Φ_t(Ω)|` and `(d/dt)|_{t=0} P(Φ_t(Ω))`.

**Main declarations**

- `TauCeti.PDE.integrable_boundaryTangentialDiv`
- `TauCeti.PDE.integral_boundaryTangentialDiv_eq`
- `TauCeti.PDE.integral_boundaryTangentialDiv_eq_zero_of_tangential`
- `TauCeti.PDE.integral_boundaryMeanCurvature_mul_inner_self`
- `TauCeti.PDE.eventually_frontier_deformation`
- `TauCeti.PDE.eventually_isCompactSmoothDomain_deformation`
- `TauCeti.PDE.hasDerivAt_volume_real_deformation`
- `TauCeti.PDE.hasDerivAt_volume_real_deformation_eq_boundary_integral`
- `TauCeti.PDE.hasDerivAt_perimeter_toReal_deformation`
- `TauCeti.PDE.hasDerivAt_perimeter_toReal_deformation_eq_meanCurvature`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.FirstVariation (Surface Divergence Theorem and First Variation of Volume and De Giorgi Perimeter). (10 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*; [Huisken 1984](https://doi.org/10.4310/jdg/1214438998), *Flow by mean curvature of convex surfaces into spheres*; [Yau 1974](https://doi.org/10.2307/2373638), *Submanifolds with Constant Mean Curvature*; [Koufogiorgos & Hasanis 1977](https://doi.org/10.1090/s0002-9939-1977-0487927-7), *A characteristic property of the sphere*


### Three-Dimensional Laplace Layer Potentials and Green's Representation Identities

`PaperLib.Geometry.SmoothBoundary.GreenRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/GreenRepresentation.lean) · 42 public theorems · 6 definitions · 1,465 lines

This module develops classical potential-theoretic boundary layer operators and Green's second and third representation identities on compact smooth-boundary domains in `ℝ³` (`TauCeti.PDE.IsCompactSmoothDomain`), building on the outward Gauss–Green divergence theorem (`TauCeti.PDE.gaussGreen_outward`) and the Euclidean Newtonian fundamental solution (`TauCeti.newtonianKernel 3`):

1. **Boundary normal derivative and 3D Laplace layer potentials**: `boundaryNormalDeriv`, `laplaceSingleLayer`, `laplaceDoubleLayerKernel`, and `laplaceDoubleLayer` for complex-valued fields and boundary densities with respect to `TauCeti.PDE.surfaceMeasure`, together with explicit `1 / (4π ‖x - y‖)` and `⟪x - y, ν(y)⟫ / (4π ‖x - y‖³)` kernel formulas.
2. **Smooth domain-surgery operations in `ℝⁿ`**: excising a strictly interior open ball (`isCompactSmoothDomain_sdiff_ball`) and truncating an exterior region by an enclosing closed ball (`isCompactSmoothDomain_closedBall_sdiff_interior`), with explicit formulas for interiors, frontiers, additive surface measures, and outward unit normals on each boundary component.
3. **Interior and exterior Green's second and third identities**: representation formulas for twice continuously differentiable harmonic functions `u : ℝ³ → ℂ` on interior domains (`greenSecondIdentity_interior`, `greenThirdIdentity_interior`), Gauss's law for constant densities (`laplaceDoubleLayer_const_interior`, `laplaceDoubleLayer_const_exterior`), exterior domains under `O(‖y‖⁻¹)` / `O(‖y‖⁻²)` decay at infinity (`greenSecondIdentity_exterior`, `greenThirdIdentity_exterior`), and a point-source fundamental-solution witness (`laplaceDoubleLayer_sub_singleLayer_newtonianKernel_exterior`).

**Main declarations**

- `MeasureTheory.boundaryNormalDeriv`
- `MeasureTheory.laplaceSingleLayer`
- `MeasureTheory.laplaceDoubleLayerKernel`
- `MeasureTheory.laplaceDoubleLayerKernel_eq_of_ne`
- `MeasureTheory.laplaceDoubleLayer`
- `MeasureTheory.isCompactSmoothDomain_sdiff_ball`
- `MeasureTheory.surfaceMeasure_sdiff_ball`
- `MeasureTheory.isCompactSmoothDomain_closedBall_sdiff_interior`
- `MeasureTheory.surfaceMeasure_closedBall_sdiff_interior`
- `MeasureTheory.greenSecondIdentity_interior`
- `MeasureTheory.greenThirdIdentity_interior`
- `MeasureTheory.laplaceDoubleLayer_const_interior`
- `MeasureTheory.laplaceDoubleLayer_const_exterior`
- `MeasureTheory.greenSecondIdentity_exterior`
- `MeasureTheory.greenThirdIdentity_exterior`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.GreenRepresentation (Three-Dimensional Laplace Layer Potentials and Green's Representation Identities). (15 declarations; Verchota 1984; Koufogiorgos & Hasanis 1977)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.GreenRepresentation (Three-Dimensional Laplace Layer Potentials and Green's Representation Identities). (15 declarations; Verchota 1984; Koufogiorgos & Hasanis 1977)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.GreenRepresentation (Three-Dimensional Laplace Layer Potentials and Green's Representation Identities). (12 declarations; Verchota 1984; Koufogiorgos & Hasanis 1977)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Kress 1989](https://doi.org/10.1007/978-3-642-97146-4), *Linear Integral Equations*; [Verchota 1984](https://doi.org/10.1016/0022-1236(84)90066-1), *Layer potentials and regularity for the Dirichlet problem for Laplace's equation in Lipschitz domains*; [Koufogiorgos & Hasanis 1977](https://doi.org/10.1090/s0002-9939-1977-0487927-7), *A characteristic property of the sphere*


### Induced Riemannian Geometry and Geodesics on Smooth Boundary Hypersurfaces

`PaperLib.Geometry.SmoothBoundary.HypersurfaceGeodesic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/HypersurfaceGeodesic.lean) · 33 public theorems · 8 definitions · 1,196 lines

For a smooth bounded domain `Ω ⊆ ℝⁿ` (`n ≥ 2`), this module equips the boundary `frontier Ω`— packaged as the carrier `EuclideanGeometry.SmoothBoundaryHypersurface hn hΩ`—with its canonical `(n - 1)`-dimensional smooth manifold structure and first-fundamental-form Riemannian metric induced by the ambient Euclidean space, and proves the Gauss--Weingarten submanifold geodesic equations under standard Lean axioms:

1. **Boundary hypersurface carrier and topology (`SmoothBoundaryHypersurface`, `SmoothBoundaryHypersurface.homeomorphFrontier`, `SmoothBoundaryHypersurface.isClosedEmbedding_val`)**: `SmoothBoundaryHypersurface hn hΩ` is a compact, Hausdorff, regular, `T₃`, second-countable space homeomorphic to `frontier Ω`, preconnected whenever `frontier Ω` is connected, and nonempty whenever `Ω` is nonempty.
2. **Smooth manifold and induced Riemannian metric (`SmoothBoundaryHypersurface.instChartedSpace`, `SmoothBoundaryHypersurface.instIsManifold`, `SmoothBoundaryHypersurface.isSmoothEmbedding_val`, `SmoothBoundaryHypersurface.riemannianMetric`, `SmoothBoundaryHypersurface.range_mvfderiv_val`)**: using a global smooth defining function for `Ω`, `SmoothBoundaryHypersurface hn hΩ` is a smooth boundaryless `(n - 1)`-manifold whose ambient inclusion `val` is a smooth embedding with tangent image equal to the orthogonal complement of `TauCeti.PDE.boundaryOutwardUnitNormal Ω x.val`.
3. **Curve regularity, arc length, Hopf--Rinow completeness, and Gauss--Weingarten geodesic characterizations (`SmoothBoundaryHypersurface.contMDiffOn_iff_contDiffOn_val`, `SmoothBoundaryHypersurface.toReal_pathELength_eq_integral_norm_derivWithin`, `SmoothBoundaryHypersurface.isGeodesicallyCompleteAt`, `SmoothBoundaryHypersurface.exists_minimizing_geodesic_of_isConnected_frontier`, `SmoothBoundaryHypersurface.isGeodesicCurveOn_Icc_iff`, `SmoothBoundaryHypersurface.derivWithin_derivWithin_eq_neg_inner_shapeOperator_smul_normal`)**: a curve `γ` on `[a, b]` (`a < b`) is an intrinsic geodesic if and only if its ambient composite `val ∘ γ` is `C²` on `[a, b]` and has vanishing tangential second derivative, equivalently satisfies `(val ∘ γ)'' = -⟪S((val ∘ γ)'), (val ∘ γ)'⟫ • N` via the outward shape operator.
4. **Sharpness witnesses on the unit sphere (`SmoothBoundaryHypersurface.unitBallEquatorialArc`, `SmoothBoundaryHypersurface.isGeodesicCurveOn_unitBallEquatorialArc`, `SmoothBoundaryHypersurface.unitBallLatitudeArc`, `SmoothBoundaryHypersurface.not_isGeodesicCurveOn_unitBallLatitudeArc`)**: equatorial great-circle arcs on `∂B(0, 1) ⊆ ℝⁿ` (`n ≥ 2`) are geodesics, whereas non-equatorial latitude circles on `∂B(0, 1) ⊆ ℝ³` fail the geodesic equation.

**Main declarations**

- `EuclideanGeometry.SmoothBoundaryHypersurface`
- `EuclideanGeometry.SmoothBoundaryHypersurface.homeomorphFrontier`
- `EuclideanGeometry.SmoothBoundaryHypersurface.isClosedEmbedding_val`
- `EuclideanGeometry.SmoothBoundaryHypersurface.preconnectedSpace_of_isConnected_frontier`
- `EuclideanGeometry.SmoothBoundaryHypersurface.nonempty_of_nonempty`
- `EuclideanGeometry.SmoothBoundaryHypersurface.instChartedSpace`
- `EuclideanGeometry.SmoothBoundaryHypersurface.instIsManifold`
- `EuclideanGeometry.SmoothBoundaryHypersurface.isSmoothEmbedding_val`
- `EuclideanGeometry.SmoothBoundaryHypersurface.riemannianMetric`
- `EuclideanGeometry.SmoothBoundaryHypersurface.inner_tangentSpace_eq`
- `EuclideanGeometry.SmoothBoundaryHypersurface.norm_tangentSpace_eq`
- `EuclideanGeometry.SmoothBoundaryHypersurface.range_mvfderiv_val`
- `EuclideanGeometry.SmoothBoundaryHypersurface.contMDiffOn_iff_contDiffOn_val`
- `EuclideanGeometry.SmoothBoundaryHypersurface.mvfderiv_val_curveVelocityWithin`
- `EuclideanGeometry.SmoothBoundaryHypersurface.norm_curveVelocityWithin_eq_norm_derivWithin`
- `EuclideanGeometry.SmoothBoundaryHypersurface.toReal_pathELength_eq_integral_norm_derivWithin`
- `EuclideanGeometry.SmoothBoundaryHypersurface.isGeodesicallyCompleteAt`
- `EuclideanGeometry.SmoothBoundaryHypersurface.exists_minimizing_geodesic_of_isConnected_frontier`
- `EuclideanGeometry.SmoothBoundaryHypersurface.isGeodesicCurveOn_Icc_iff`
- `EuclideanGeometry.SmoothBoundaryHypersurface.isGeodesicCurveOn_unitBallEquatorialArc`
- `EuclideanGeometry.SmoothBoundaryHypersurface.not_isGeodesicCurveOn_unitBallLatitudeArc`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.HypersurfaceGeodesic (Induced Riemannian Geometry and Geodesics on Smooth Boundary Hypersurfaces). (15 declarations; Wolter 1979; Foote 1984; Itoh & Tanaka 1998)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.HypersurfaceGeodesic (Induced Riemannian Geometry and Geodesics on Smooth Boundary Hypersurfaces). (15 declarations; Wolter 1979; Foote 1984; Itoh & Tanaka 1998)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.HypersurfaceGeodesic (Induced Riemannian Geometry and Geodesics on Smooth Boundary Hypersurfaces). (3 declarations; Wolter 1979; Foote 1984; Itoh & Tanaka 1998)

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Wolter 1979](https://doi.org/10.1007/bf01238473), *Distance function and cut loci on a complete Riemannian manifold*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*; [Itoh & Tanaka 1998](https://doi.org/10.2748/tmj/1178224899), *The dimension of a cut locus on a smooth Riemannian manifold*


### Jordan–Brouwer Separation for Bounded `C¹` Regular Level Hypersurfaces

`PaperLib.Geometry.SmoothBoundary.LevelSetSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/LevelSetSeparation.lean) · 11 public theorems · 1 definitions · 1,491 lines

This module proves, under standard Lean axioms, the elementary Lima (1988) Jordan–Brouwer separation theorem for compact connected `C¹` regular level hypersurfaces `S ⊆ {x | ρ x = t}` in `EuclideanSpace ℝ (Fin n)` (`n ≥ 2`), together with `C¹` defining-domain regularity:

1. **Enclosed region (`SmoothBoundary.levelSetEnclosed`)**: union of all bounded connected components of `Sᶜ`.
2. **Separation & regularity (`SmoothBoundary.isC1DefiningDomain_levelSetEnclosed`, `SmoothBoundary.frontier_levelSetEnclosed`, `SmoothBoundary.isConnected_levelSetEnclosed`, `SmoothBoundary.levelSetEnclosed_normal_eq_pm`)**: `Sᶜ` has exactly two connected components, one unbounded and one bounded (`levelSetEnclosed S`), with `frontier (levelSetEnclosed S) = S`, `IsC1DefiningDomain n (levelSetEnclosed S)`, outward unit normal `±‖∇ρ‖⁻¹ • ∇ρ` (constant global sign on `S`), and an interior critical point `x₀ ∈ levelSetEnclosed S` with `∇ρ x₀ = 0`.

**Main declarations**

- `SmoothBoundary.levelSetEnclosed`, `SmoothBoundary.levelSetEnclosed_def`
- `SmoothBoundary.isOpen_levelSetEnclosed`, `SmoothBoundary.isBounded_levelSetEnclosed`
- `SmoothBoundary.isConnected_levelSetEnclosed`, `SmoothBoundary.frontier_levelSetEnclosed`
- `SmoothBoundary.closure_levelSetEnclosed`, `SmoothBoundary.isC1DefiningDomain_levelSetEnclosed`
- `SmoothBoundary.levelSetEnclosed_normal_eq_pm`, `SmoothBoundary.exists_levelSetEnclosed_mem_extremum`
- `SmoothBoundary.levelSetEnclosed_eq_of_bounded_component`
- `SmoothBoundary.levelSetEnclosed_empty`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.LevelSetSeparation (Jordan–Brouwer Separation for Bounded C¹ Regular Level Hypersurfaces). (11 declarations; Lima 1988; Foote 1984)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Lima 1988](https://doi.org/10.1080/00029890.1988.11971963), *The Jordan-Brouwer Separation Theorem for Smooth Hypersurfaces*; [Foote 1984](https://doi.org/10.1090/s0002-9939-1984-0749908-9), *Regularity of the distance function*


### Tangential Calculus, Shape Operator, and Scalar Boundary Mean Curvature

`PaperLib.Geometry.SmoothBoundary.MeanCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/MeanCurvature.lean) · 106 public theorems · 8 definitions · 1,470 lines

Flags: 1 formalization caveat

This module develops the extrinsic boundary differential geometry of smooth Euclidean domains `Ω ⊆ ℝⁿ` (`n ≥ 2`) in `TauCeti.PDE`, adopting the geometric-analysis convention in which scalar boundary mean curvature is the trace of the outward shape operator (`(n - 1) / r` on `ball c r`):

1. **Tangential projection (`boundaryTangentialProj`)**: orthogonal projection onto `(ℝ ∙ ν_out(x))ᗮ`, symmetry, idempotence, contractivity, and trace `n - 1` along `∂(interior Ω)`.
2. **Tangential calculus (`boundaryTangentialDeriv`, `boundaryTangentialDiv`)**: tangential Fréchet derivative and divergence, intrinsic boundary invariance, and reduction to `divVec`.
3. **Outward shape operator and mean curvature (`boundaryShapeOperator`, `boundaryMeanCurvature`, `IsMeanConvex`, `IsStrictlyMeanConvex`)**: extension independence, symmetry, continuity along `frontier Ω`, `surfaceMeasure` integrability, and implicit defining-function formulas.
4. **Rigid-motion invariance**: covariance and invariance under `ℝⁿ ≃ᵃⁱ[ℝ] ℝⁿ`.
5. **Balls and spherical shells**: explicit pointwise curvatures and boundary integrals on `closedBall c r` and `closedBall c r₂ \ ball c r₁`, including 3D Minkowski sharpness witnesses.

**Main declarations**

- `TauCeti.PDE.boundaryTangentialProj`, `TauCeti.PDE.boundaryTangentialDeriv`, `TauCeti.PDE.boundaryTangentialDiv`
- `TauCeti.PDE.IsOutwardNormalExtensionAt`, `TauCeti.PDE.boundaryShapeOperator`, `TauCeti.PDE.boundaryMeanCurvature`, `TauCeti.PDE.IsMeanConvex`, `TauCeti.PDE.IsStrictlyMeanConvex`
- `TauCeti.PDE.continuousOn_boundaryMeanCurvature`, `TauCeti.PDE.integrable_boundaryMeanCurvature`, `TauCeti.PDE.boundaryMeanCurvature_affineIsometryEquiv_image`
- `TauCeti.PDE.boundaryMeanCurvature_closedBall`, `TauCeti.PDE.integral_boundaryMeanCurvature_closedBall`, `TauCeti.PDE.boundaryMeanCurvature_annulus_outer`, `TauCeti.PDE.boundaryMeanCurvature_annulus_inner`, `TauCeti.PDE.integral_boundaryMeanCurvature_annulus`, `TauCeti.PDE.integral_boundaryMeanCurvature_annulus_three`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.MeanCurvature (Tangential Calculus, Shape Operator, and Scalar Boundary Mean Curvature). (15 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.MeanCurvature (Tangential Calculus, Shape Operator, and Scalar Boundary Mean Curvature). (15 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.MeanCurvature (Tangential Calculus, Shape Operator, and Scalar Boundary Mean Curvature). (15 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.MeanCurvature (Tangential Calculus, Shape Operator, and Scalar Boundary Mean Curvature). (15 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.MeanCurvature (Tangential Calculus, Shape Operator, and Scalar Boundary Mean Curvature). (15 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.MeanCurvature (Tangential Calculus, Shape Operator, and Scalar Boundary Mean Curvature). (15 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.MeanCurvature (Tangential Calculus, Shape Operator, and Scalar Boundary Mean Curvature). (15 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.MeanCurvature (Tangential Calculus, Shape Operator, and Scalar Boundary Mean Curvature). (1 declaration; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*; [Huisken 1984](https://doi.org/10.4310/jdg/1214438998), *Flow by mean curvature of convex surfaces into spheres*; [Yau 1974](https://doi.org/10.2307/2373638), *Submanifolds with Constant Mean Curvature*; [Koufogiorgos & Hasanis 1977](https://doi.org/10.1090/s0002-9939-1977-0487927-7), *A characteristic property of the sphere*


### Nanson's Surface Jacobian and Diffeomorphic Surface Integration on Smooth Boundaries

`PaperLib.Geometry.SmoothBoundary.NansonJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/NansonJacobian.lean) · 16 public theorems · 2 definitions · 764 lines

Flags: 1 formalization caveat

This module develops Nanson's linear-algebra Jacobian identity, Nanson's surface-area Jacobian, and diffeomorphic transport of boundaries, outward unit normals, Hausdorff surface measure, and Bochner surface integrals on compact smooth-boundary Euclidean domains `Ω ⊆ ℝⁿ` (`n ≥ 2`):

1. **Nanson linear-algebra identity (`LinearMap.normDet_comp_of_orthogonal_unit`)**: relates `(e ∘ₗ T).normDet` to `|det e| * ‖(e⁻¹)* ν‖ * T.normDet` for any unit normal `ν ⊥ range T`.
2. **Surface Jacobian (`SmoothBoundary.surfaceJacobian`)**: defines `|(fderiv ℝ Φ x).det| * ‖(Ring.inverse (fderiv ℝ Φ x)).adjoint (boundaryOutwardUnitNormal Ω x)‖` along with `_def`, `_apply`, `_interior`, `_nonneg`, and `_id` APIs.
3. **Diffeomorphic domain and normal pushforward (`SmoothBoundary.isCompactSmoothDomain_diffeomorph_image`, `SmoothBoundary.boundaryOutwardUnitNormal_diffeomorph_image`)**: preservation of `IsSmoothBoundedDomain` and `IsCompactSmoothDomain` under `C^∞` diffeomorphisms, frontier commutation, nonvanishing of the cofactor normal, and the exact unit-normal pushforward law.
4. **Diffeomorphic surface-measure and integral pushforward (`SmoothBoundary.map_surfaceMeasure_withDensity_surfaceJacobian`, `SmoothBoundary.integrable_surfaceMeasure_diffeomorph_image_iff`, `SmoothBoundary.integral_surfaceMeasure_diffeomorph_image`)**: pushforward of Hausdorff surface measure `surfaceMeasure Ω` weighted by `surfaceJacobian D Ω` to `surfaceMeasure (D '' Ω)` via smooth graph charts and the area formula, yielding Bochner change of variables for `C¹` diffeomorphisms.

**Main declarations**

- `LinearMap.normDet_comp_of_orthogonal_unit`
- `SmoothBoundary.surfaceJacobian`, `SmoothBoundary.surfaceJacobian_def`, `SmoothBoundary.surfaceJacobian_apply`, `SmoothBoundary.surfaceJacobian_interior`, `SmoothBoundary.surfaceJacobian_nonneg`, `SmoothBoundary.surfaceJacobian_id`
- `SmoothBoundary.interior_diffeomorph_image`, `SmoothBoundary.frontier_diffeomorph_image`
- `SmoothBoundary.isSmoothBoundedDomain_diffeomorph_image`, `SmoothBoundary.isCompactSmoothDomain_diffeomorph_image`, `SmoothBoundary.isCompactSmoothDomain_diffeomorph_image_iff`
- `SmoothBoundary.norm_adjoint_ringInverse_fderiv_pos`, `SmoothBoundary.boundaryOutwardUnitNormal_diffeomorph_image`
- `SmoothBoundary.map_surfaceMeasure_withDensity_surfaceJacobian`, `SmoothBoundary.integrable_surfaceMeasure_diffeomorph_image_iff`, `SmoothBoundary.integral_surfaceMeasure_diffeomorph_image`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.NansonJacobian (Nanson's Surface Jacobian and Diffeomorphic Surface Integration on Smooth Boundaries). (15 declarations; Dziuk & Elliott 2013; Allard 1972; Huisken 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.NansonJacobian (Nanson's Surface Jacobian and Diffeomorphic Surface Integration on Smooth Boundaries). (1 declaration; Dziuk & Elliott 2013; Allard 1972; Huisken 1984)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*; [Huisken 1984](https://doi.org/10.4310/jdg/1214438998), *Flow by mean curvature of convex surfaces into spheres*


### Obstacle Energy Minimizer Non-Uniqueness Locus and Hausdorff Dimension Conjecture

`PaperLib.Geometry.SmoothBoundary.ObstacleEnergyConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/ObstacleEnergyConjecture.lean) · 13 public theorems · 6 definitions · 403 lines

Flags: states conjecture(s)

This module defines the canonical obstacle-avoiding `H¹` Dirichlet energy problem for curves in `EuclideanSpace ℝ (Fin n)` outside a domain `O`, states the open Hausdorff-dimension conjecture of Lee and Lee (2023) for the non-uniqueness endpoint locus `S₂`, and establishes unconditional base cases under standard Lean axioms when connecting line segments avoid the obstacle `O`:

1. `EuclideanGeometry.obstacleCurveEnergy`, `EuclideanGeometry.obstacleAdmissibleSet`, `EuclideanGeometry.IsObstacleEnergyMinimizer`, `EuclideanGeometry.obstacleNonUniqueMinimizerSet`: Dirichlet energy functional, `H¹(I, ℝⁿ)` exterior-admissible curves, energy minimizers, and non-uniqueness endpoint locus.
2. `EuclideanGeometry.NonUniqueMinimizerHausdorffDimConjecture`: for `2 ≤ n`, a smooth connected convex bounded domain `O ⊆ ℝⁿ`, and `p ∈ (closure O)ᶜ`, the non-uniqueness locus satisfies `dimH (obstacleNonUniqueMinimizerSet O p) ≤ n - 1`.
3. `EuclideanGeometry.not_mem_obstacleNonUniqueMinimizerSet_of_disjoint_segment`, `EuclideanGeometry.obstacleNonUniqueMinimizerSet_eq_empty_of_forall_disjoint`, `EuclideanGeometry.dimH_obstacleNonUniqueMinimizerSet_le_of_forall_disjoint`, `EuclideanGeometry.dimH_obstacleNonUniqueMinimizerSet_empty_le`: unconditional proofs when joining segments are disjoint from `O` (in particular for `O = ∅`).

**Main declarations**

- `EuclideanGeometry.obstacleCurveEnergy`
- `EuclideanGeometry.obstacleAdmissibleSet`
- `EuclideanGeometry.IsObstacleEnergyMinimizer`
- `EuclideanGeometry.obstacleNonUniqueMinimizerSet`
- `EuclideanGeometry.NonUniqueMinimizerHausdorffDimConjecture`
- `EuclideanGeometry.not_mem_obstacleNonUniqueMinimizerSet_of_disjoint_segment`
- `EuclideanGeometry.obstacleNonUniqueMinimizerSet_eq_empty_of_forall_disjoint`
- `EuclideanGeometry.dimH_obstacleNonUniqueMinimizerSet_le_of_forall_disjoint`
- `EuclideanGeometry.dimH_obstacleNonUniqueMinimizerSet_empty_le`

**Literature-linked results**

- *conjecture, exact match* — Statement of the open Lee-Lee Hausdorff-dimension conjecture for the endpoint non-uniqueness locus of obstacle-avoiding Dirichlet energy minimizers outside a smooth bounded convex domain. (1 declaration; Lee & Lee 2023)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.ObstacleEnergyConjecture (Obstacle Energy Minimizer Non-Uniqueness Locus and Hausdorff Dimension Conjecture). (13 declarations; Alexander, Berg & Bishop 1987; Itoh & Tanaka 1998; Wolter 1979)

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Lee & Lee 2023](https://doi.org/10.48550/arxiv.2306.07511), *On the uniqueness of energy-minimizing curves in constrained spaces*; [Alexander, Berg & Bishop 1987](https://doi.org/10.1215/ijm/1255989406), *The Riemannian obstacle problem*; [Itoh & Tanaka 1998](https://doi.org/10.2748/tmj/1178224899), *The dimension of a cut locus on a smooth Riemannian manifold*; [Wolter 1979](https://doi.org/10.1007/bf01238473), *Distance function and cut loci on a complete Riemannian manifold*


### Outer-Minimizing and Strictly Outer-Minimizing Domains

`PaperLib.Geometry.SmoothBoundary.OuterMinimizing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/OuterMinimizing.lean) · 48 public theorems · 2 definitions · 889 lines

This module develops the variational and geometric-measure-theoretic theory of outer-minimizing and strictly outer-minimizing subsets `Ω` of a finite-dimensional real inner product space `E` with respect to De Giorgi's distributional perimeter `TauCeti.perimeter volume ⊤`:

1. **Definitions, null-measurable upgrades, and almost-everywhere invariance**: `IsOuterMinimizing Ω` requires `P(Ω) ≤ P(F)` for every measurable competitor `F ⊇ Ω` with `volume (F \ Ω) ≠ ⊤`; `IsStrictlyOuterMinimizing Ω` additionally forces `volume (F \ Ω) = 0` whenever `P(F) ≤ P(Ω)`. Both properties extend automatically to `NullMeasurableSet` competitors (`IsOuterMinimizing.perimeter_le_of_nullMeasurableSet`, `IsStrictlyOuterMinimizing.measure_diff_eq_zero_of_nullMeasurableSet`), are invariant under almost-everywhere set equality (`isOuterMinimizing_congr_ae`, `isStrictlyOuterMinimizing_congr_ae`), and satisfy sharp characterizations on `∅` and `univ` (`isOuterMinimizing_empty`, `isStrictlyOuterMinimizing_empty`, `not_isStrictlyOuterMinimizing_empty_of_subsingleton`).
2. **Bounded-competitor equivalence, symmetries, submodular closure, and `univ` sharpness**: for bounded `Ω`, testing against finite-excess competitors `volume (F \ Ω) ≠ ⊤` is equivalent to testing against bounded-excess competitors (`isOuterMinimizing_iff_isBounded`, `isStrictlyOuterMinimizing_iff_isBounded`), via convex ball truncation. Both predicates are preserved under affine isometries (`isOuterMinimizing_affineIsometryEquiv_image_iff`, `isStrictlyOuterMinimizing_affineIsometryEquiv_image_iff`), positive dilations (`isOuterMinimizing_smul_iff`, `isStrictlyOuterMinimizing_smul_iff`), and finite-perimeter intersections (`IsOuterMinimizing.inter`, `IsStrictlyOuterMinimizing.inter`). By contrast, the finiteness condition `volume (F \ Ω) ≠ ⊤` cannot be dropped (`perimeter_univ_lt_perimeter_ball`, `perimeter_univ_lt_perimeter_closedBall`).
3. **Convex sets, Euclidean balls, 1D sharpness, and non-outer-minimizing spherical shells**: every finite-volume convex set is outer-minimizing (`Convex.isOuterMinimizing`, `IsCompactSmoothDomain.isOuterMinimizing_of_convex`), every Euclidean ball `ball c r` and `closedBall c r` (`r > 0`) in dimension `≥ 2` is strictly outer-minimizing via the sharp De Giorgi isoperimetric inequality (`isStrictlyOuterMinimizing_ball`, `isStrictlyOuterMinimizing_closedBall`) whereas 1D balls fail strict outer-minimality (`not_isStrictlyOuterMinimizing_ball_of_finrank_eq_one`, `not_isStrictlyOuterMinimizing_ball_euclideanSpace_one`), and every concentric spherical shell `closedBall c r₂ \ ball c r₁` (`0 < r₁ < r₂`, `n ≥ 2`) is a compact smooth-boundary domain that is not outer-minimizing (`perimeter_annulus`, `not_isOuterMinimizing_annulus`).

**Main declarations**

- `TauCeti.PDE.IsOuterMinimizing`
- `TauCeti.PDE.IsStrictlyOuterMinimizing`
- `TauCeti.PDE.IsOuterMinimizing.perimeter_le_of_nullMeasurableSet`
- `TauCeti.PDE.IsStrictlyOuterMinimizing.measure_diff_eq_zero_of_nullMeasurableSet`
- `TauCeti.PDE.isOuterMinimizing_congr_ae`
- `TauCeti.PDE.isStrictlyOuterMinimizing_congr_ae`
- `TauCeti.PDE.isOuterMinimizing_iff_isBounded`
- `TauCeti.PDE.isStrictlyOuterMinimizing_iff_isBounded`
- `TauCeti.PDE.IsOuterMinimizing.inter`
- `TauCeti.PDE.IsStrictlyOuterMinimizing.inter`
- `TauCeti.PDE.isOuterMinimizing_affineIsometryEquiv_image_iff`
- `TauCeti.PDE.isStrictlyOuterMinimizing_affineIsometryEquiv_image_iff`
- `TauCeti.PDE.isOuterMinimizing_smul_iff`
- `TauCeti.PDE.isStrictlyOuterMinimizing_smul_iff`
- `TauCeti.PDE.perimeter_univ_lt_perimeter_ball`
- `TauCeti.PDE.perimeter_univ_lt_perimeter_closedBall`
- `Convex.isOuterMinimizing`
- `TauCeti.PDE.IsCompactSmoothDomain.isOuterMinimizing_of_convex`
- `TauCeti.PDE.isStrictlyOuterMinimizing_ball`
- `TauCeti.PDE.isStrictlyOuterMinimizing_closedBall`
- `TauCeti.PDE.not_isStrictlyOuterMinimizing_ball_of_finrank_eq_one`
- `TauCeti.PDE.not_isStrictlyOuterMinimizing_ball_euclideanSpace_one`
- `TauCeti.PDE.perimeter_annulus`
- `TauCeti.PDE.not_isOuterMinimizing_annulus`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.OuterMinimizing (Outer-Minimizing and Strictly Outer-Minimizing Domains). (15 declarations; Agostiniani, Fogagnolo & Mazzieri 2022; Huisken & Ilmanen 2001; Huisken 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.OuterMinimizing (Outer-Minimizing and Strictly Outer-Minimizing Domains). (15 declarations; Agostiniani, Fogagnolo & Mazzieri 2022; Huisken & Ilmanen 2001; Huisken 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.OuterMinimizing (Outer-Minimizing and Strictly Outer-Minimizing Domains). (15 declarations; Agostiniani, Fogagnolo & Mazzieri 2022; Huisken & Ilmanen 2001; Huisken 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.OuterMinimizing (Outer-Minimizing and Strictly Outer-Minimizing Domains). (3 declarations; Agostiniani, Fogagnolo & Mazzieri 2022; Huisken & Ilmanen 2001; Huisken 1984)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Agostiniani, Fogagnolo & Mazzieri 2022](https://doi.org/10.1007/s00205-022-01756-6), *Minkowski Inequalities via Nonlinear Potential Theory*; [Huisken & Ilmanen 2001](https://doi.org/10.4310/jdg/1090349447), *The Inverse Mean Curvature Flow and the Riemannian Penrose Inequality*; [Huisken 1984](https://doi.org/10.4310/jdg/1214438998), *Flow by mean curvature of convex surfaces into spheres*


### Unit-Sphere Hausdorff Measure, Hemisphere Moments, and Inward Sphere Bundles

`PaperLib.Geometry.SmoothBoundary.Santalo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/Santalo.lean) · 53 public theorems · 4 definitions · 991 lines

Standard Lean axioms integral-geometric boundary foundations on smooth bounded domains `Ω ⊆ EuclideanSpace ℝ (Fin n)` (`n ≥ 2`):

1. **Unit-sphere Hausdorff measure and hemisphere moments** (`TauCeti.PDE.unitSphereMeasure`): total mass `2 π ^ (n / 2) / Γ(n / 2)` (`4 π` in `ℝ³`), isometric/antipodal invariance, equator nullity, full-sphere quadratic moment `|S^{n-1}| / n`, and hemisphere `0`th, `1`st, and `2`nd cosine moments (`|S^{n-1}| / 2`, `ω_{n-1}`, and `|S^{n-1}| / (2 n)`).
2. **Canonical inward unit normal, inward sphere bundle, and Liouville boundary measure** (`TauCeti.PDE.inwardUnitNormal`, `TauCeti.PDE.inwardSphereBundle`, `TauCeti.PDE.inwardBundleMeasure`): canonical boundary inward normal, measurable inward bundle `U⁺ = {(x, σ) ∈ ∂Ω × S^{n-1} : ⟪σ, ν_Ω(x)⟫_ℝ > 0}`, cosine-weighted boundary measure, and boundary projection identities for unweighted, linear-cosine, and quadratic-cosine weights.

**Main declarations**

- `TauCeti.PDE.unitSphereMeasure`, `TauCeti.PDE.unitSphereMeasure_univ`, `TauCeti.PDE.setIntegral_hemisphere_one`, `TauCeti.PDE.setIntegral_hemisphere_inner`, `TauCeti.PDE.integral_inner_sq_unitSphereMeasure`, `TauCeti.PDE.setIntegral_hemisphere_inner_sq`.
- `TauCeti.PDE.inwardUnitNormal`, `TauCeti.PDE.inwardUnitNormal_ball`, `TauCeti.PDE.inwardSphereBundle`, `TauCeti.PDE.nontrivial_inwardSphereBundle_ball`, `TauCeti.PDE.inwardBundleMeasure`, `TauCeti.PDE.integral_inwardBundleMeasure_fst`, `TauCeti.PDE.setIntegral_inwardSphereBundle_fst`, `TauCeti.PDE.setIntegral_inwardSphereBundle_mul_inner_sq`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Santalo (Unit-Sphere Hausdorff Measure, Hemisphere Moments, and Inward Sphere Bundles). (15 declarations; Zhang 1991; Mazzolo, Roesslinger & Gille 2003; Muratov & Knüpfer 2013; Federer 1959)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Santalo (Unit-Sphere Hausdorff Measure, Hemisphere Moments, and Inward Sphere Bundles). (15 declarations; Zhang 1991; Mazzolo, Roesslinger & Gille 2003; Muratov & Knüpfer 2013; Federer 1959)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Santalo (Unit-Sphere Hausdorff Measure, Hemisphere Moments, and Inward Sphere Bundles). (15 declarations; Zhang 1991; Mazzolo, Roesslinger & Gille 2003; Muratov & Knüpfer 2013; Federer 1959)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Santalo (Unit-Sphere Hausdorff Measure, Hemisphere Moments, and Inward Sphere Bundles). (8 declarations; Zhang 1991; Mazzolo, Roesslinger & Gille 2003; Muratov & Knüpfer 2013; Federer 1959)

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Zhang 1991](https://doi.org/10.1007/bf00182294), *Restricted chord projection and affine inequalities*; [Mazzolo, Roesslinger & Gille 2003](https://doi.org/10.1063/1.1622446), *Properties of chord length distributions of nonconvex bodies*; [Muratov & Knüpfer 2013](https://doi.org/10.1002/cpa.21479), *On an Isoperimetric Problem with a Competing Nonlocal Term II: The General Case*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*


### Boundary Variational Lemmas, Outer-Minimizing Mean Convexity, and Constant Mean Curvature

`PaperLib.Geometry.SmoothBoundary.Stationarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/Stationarity.lean) · 21 public theorems · 2 definitions · 805 lines

This module establishes the fundamental boundary calculus-of-variations lemmas, mean-convexity and exterior connectedness of smooth outer-minimizing domains, converse and two-way boundary connectedness characterizations, and the Euler–Lagrange characterizations of unconstrained and volume-constrained perimeter-stationary smooth domains in `TauCeti.PDE`:

1. **Fundamental boundary calculus-of-variations lemmas (`eq_zero_on_frontier_of_integral_mul_eq_zero`, `exists_const_on_frontier_of_integral_mul_inner_eq_zero`)**: on any compact smooth-boundary domain `Ω ⊆ ℝⁿ` (`n ≥ 2`), a continuous `surfaceMeasure`-integrable function `g` on `frontier Ω` orthogonal to all smooth compactly supported test functions vanishes identically on `frontier Ω`, and if `∫ g ⟪X, ν_out⟫ dσ = 0` for every `X ∈ C^∞(ℝⁿ, ℝⁿ)` with zero normal flux `∫ ⟪X, ν_out⟫ dσ = 0`, then `g` is constant on `frontier Ω`.
2. **Outer-minimizing mean convexity and exterior connectedness (`IsCompactSmoothDomain.isMeanConvex_of_isOuterMinimizing`, `IsCompactSmoothDomain.isConnected_compl_of_isOuterMinimizing`)**: every outer-minimizing compact smooth-boundary domain in `ℝⁿ` (`n ≥ 2`) satisfies `IsMeanConvex Ω` and has connected exterior `Ωᶜ`.
3. **Converse and two-way frontier connectedness (`IsCompactSmoothDomain.isConnected_of_isConnected_frontier`, `IsCompactSmoothDomain.isConnected_frontier_iff_isConnected_of_isConnected_compl`, `IsCompactSmoothDomain.isConnected_frontier_iff_isConnected_of_isMeanConvex`)**: for `n ≥ 1`, connectedness of `frontier Ω` implies connectedness of `Ω` (since any clopen component of `Ω` missing `frontier Ω` would be nonempty, bounded, and clopen in `ℝⁿ`), yielding `↔` characterizations whenever `Ωᶜ` is connected or (`n ≥ 2`) `IsMeanConvex Ω`.
4. **Unconstrained and volume-constrained perimeter stationarity and CMC characterization (`IsAreaStationarySmoothDomain`, `isAreaStationarySmoothDomain_iff_meanCurvature_eq_zero`, `not_isAreaStationarySmoothDomain_of_nonempty`, `IsVolumeConstrainedStationarySmoothDomain`, `isVolumeConstrainedStationarySmoothDomain_iff_c2_tangentialDiv`, `isVolumeConstrainedStationarySmoothDomain_iff_exists_constant_meanCurvature`)**, together with empty-set, round-ball, unequal disjoint two-ball, and spherical-shell witnesses.

**Main declarations**

- `TauCeti.PDE.eq_zero_on_frontier_of_integral_mul_eq_zero`
- `TauCeti.PDE.exists_const_on_frontier_of_integral_mul_inner_eq_zero`
- `TauCeti.PDE.IsCompactSmoothDomain.isMeanConvex_of_isOuterMinimizing`
- `TauCeti.PDE.IsCompactSmoothDomain.isConnected_compl_of_isOuterMinimizing`
- `TauCeti.PDE.IsCompactSmoothDomain.isConnected_of_isConnected_frontier`
- `TauCeti.PDE.IsCompactSmoothDomain.isConnected_frontier_iff_isConnected_of_isConnected_compl`
- `TauCeti.PDE.IsCompactSmoothDomain.isConnected_frontier_iff_isConnected_of_isMeanConvex`
- `TauCeti.PDE.IsAreaStationarySmoothDomain`
- `TauCeti.PDE.isAreaStationarySmoothDomain_iff_meanCurvature_eq_zero`
- `TauCeti.PDE.not_isAreaStationarySmoothDomain_of_nonempty`
- `TauCeti.PDE.IsVolumeConstrainedStationarySmoothDomain`
- `TauCeti.PDE.isVolumeConstrainedStationarySmoothDomain_iff_c2_tangentialDiv`
- `TauCeti.PDE.isVolumeConstrainedStationarySmoothDomain_iff_exists_constant_meanCurvature`
- `TauCeti.PDE.isAreaStationarySmoothDomain_empty`
- `TauCeti.PDE.not_isAreaStationarySmoothDomain_closedBall`
- `TauCeti.PDE.isVolumeConstrainedStationarySmoothDomain_closedBall`
- `TauCeti.PDE.not_isVolumeConstrainedStationarySmoothDomain_union_closedBalls`
- `TauCeti.PDE.not_isVolumeConstrainedStationarySmoothDomain_annulus`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Stationarity (Boundary Variational Lemmas, Outer-Minimizing Mean Convexity, and Constant Mean Curvature). (15 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.Stationarity (Boundary Variational Lemmas, Outer-Minimizing Mean Convexity, and Constant Mean Curvature). (6 declarations; Allard 1972; Huisken 1984; Yau 1974; Koufogiorgos & Hasanis 1977)

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*; [Huisken 1984](https://doi.org/10.4310/jdg/1214438998), *Flow by mean curvature of convex surfaces into spheres*; [Yau 1974](https://doi.org/10.2307/2373638), *Submanifolds with Constant Mean Curvature*; [Koufogiorgos & Hasanis 1977](https://doi.org/10.1090/s0002-9939-1977-0487927-7), *A characteristic property of the sphere*


### Tangential Matrix Operators and Closed-Surface Integration by Parts

`PaperLib.Geometry.SmoothBoundary.SurfaceIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/SurfaceIntegration.lean) · 41 public theorems · 5 definitions · 1,416 lines

This module develops tangential matrix differential operators and closed-surface integration by parts on compact smooth-boundary domains `Ω ⊆ ℝⁿ` (`n ≥ 2`, `IsCompactSmoothDomain Ω`) under standard Lean axioms:

1. **Product rules for `boundaryTangentialDiv`**: scalar-vector product rule `boundaryTangentialDiv_smul` and matrix-vector Frobenius product rule `boundaryTangentialDiv_transpose_mulVec`.
2. **Tangential matrix gradient (`tangentialMatrixGrad`)**: `[∇_∂Ω u]_{ij} = ∂^Γ_j u_i`, matrix action via `Matrix.toEuclideanLin`, projection factorization `gradMatrix u x * (I - ν ⊗ ν)`, intrinsic boundary invariance, continuity, and integrability.
3. **Surface matrix divergence (`surfaceMatrixDiv`)**: row-wise tangential divergence of a matrix field, algebraic linearity, scalar-matrix and rank-one product rules, intrinsic boundary invariance, continuity, and integrability.
4. **Tangential divergence of `∇_∂Ω ψ ⊗ ∇_∂Ω ψ` (`surfaceGradOuterDiv`)**: extension-independent formulation along `∂Ω`, agreement with `surfaceMatrixDiv` of any local normal-projected extension, normal component `-⟨S ∇_∂Ω ψ, ∇_∂Ω ψ⟩`, half-squared-norm gradient formula, intrinsic invariance, continuity, and integrability.
5. **Closed-surface integration by parts**: `C¹`-regularity upgrade of the surface divergence theorem via compactly supported smooth cutoffs and test-function mollification, Green's surface identity for `surfaceLaplacian`, scalar and Frobenius matrix integration by parts, integration by parts for `surfaceGradOuterDiv`, and a round-sphere evaluation on `closedBall 0 1`.

**Main declarations**

- `SmoothBoundary.boundaryTangentialDiv_smul`, `SmoothBoundary.boundaryTangentialDiv_transpose_mulVec`
- `SmoothBoundary.tangentialMatrixGrad`, `SmoothBoundary.tangentialMatrixGrad_mulVec`, `SmoothBoundary.tangentialMatrixGrad_eq_gradMatrix_mul`, `SmoothBoundary.tangentialMatrixGrad_eq_of_eqOn_frontier`, `SmoothBoundary.continuousOn_tangentialMatrixGrad`, `SmoothBoundary.integrable_tangentialMatrixGrad`
- `SmoothBoundary.surfaceMatrixDiv`, `SmoothBoundary.surfaceMatrixDiv_smul_fun`, `SmoothBoundary.surfaceMatrixDiv_vecMulVec`, `SmoothBoundary.surfaceMatrixDiv_eq_of_eqOn_frontier`, `SmoothBoundary.continuousOn_surfaceMatrixDiv`, `SmoothBoundary.integrable_surfaceMatrixDiv`
- `SmoothBoundary.surfaceGradOuterDiv`, `SmoothBoundary.surfaceGradOuterDiv_eq_surfaceMatrixDiv_extension`, `SmoothBoundary.inner_surfaceGradOuterDiv_outwardUnitNormal`, `SmoothBoundary.surfaceGradOuterDiv_eq_tangentialGrad_half_sq`, `SmoothBoundary.surfaceGradOuterDiv_eq_of_eqOn_frontier`, `SmoothBoundary.continuousOn_surfaceGradOuterDiv`, `SmoothBoundary.integrable_surfaceGradOuterDiv`
- `SmoothBoundary.integrable_boundaryTangentialDiv_of_contDiffOn`, `SmoothBoundary.integral_boundaryTangentialDiv_eq_of_contDiffOn`, `SmoothBoundary.integral_tangentialGrad_mul_eq_neg_surfaceLaplacian`, `SmoothBoundary.integral_tangentialGrad_inner_eq_neg_div`, `SmoothBoundary.integral_inner_surfaceMatrixDiv_eq_neg_frobenius`, `SmoothBoundary.integral_inner_surfaceGradOuterDiv_eq_neg`
- `SmoothBoundary.inner_surfaceGradOuterDiv_outwardUnitNormal_coord_closedBall`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.SurfaceIntegration (Tangential Matrix Operators and Closed-Surface Integration by Parts). (15 declarations; Dziuk & Elliott 2013; Allard 1972; Huisken 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.SurfaceIntegration (Tangential Matrix Operators and Closed-Surface Integration by Parts). (15 declarations; Dziuk & Elliott 2013; Allard 1972; Huisken 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.SurfaceIntegration (Tangential Matrix Operators and Closed-Surface Integration by Parts). (11 declarations; Dziuk & Elliott 2013; Allard 1972; Huisken 1984)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*; [Huisken 1984](https://doi.org/10.4310/jdg/1214438998), *Flow by mean curvature of convex surfaces into spheres*


### Tangential Gradient, Intrinsic Surface Laplacian, and Tangential Matrix Gradient

`PaperLib.Geometry.SmoothBoundary.TangentialOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SmoothBoundary/TangentialOperators.lean) · 37 public theorems · 2 definitions · 801 lines

This module develops intrinsic, extension-independent first- and second-order tangential differential operators on compact smooth-boundary Euclidean domains `Ω ⊆ ℝⁿ` (`n ≥ 2`, `IsCompactSmoothDomain Ω`):

1. **Tangential gradient (`tangentialGrad`)**: `P_∂Ω(∇f)`, linearity, product and chain rules, orthogonality to `boundaryOutwardUnitNormal`, intrinsic boundary invariance along `frontier Ω`, and compactly supported smooth ambient extensions.
2. **Surface Laplacian (`surfaceLaplacian`)**: extension-independent Laplace–Beltrami operator `Δf - ⟨D(∇f) ν_out, ν_out⟩ - H_out ⟨∇f, ν_out⟩`, proven equal to `div_∂Ω` of any `C¹` extension of `∇_∂Ω f`, intrinsically invariant along `frontier Ω`, continuous and integrable on compact smooth boundaries.
3. **Explicit round-sphere evaluations** on `closedBall 0 1`.

**Main declarations**

- `SmoothBoundary.tangentialGrad`, `SmoothBoundary.tangentialGrad_eq_of_eqOn_frontier`
- `SmoothBoundary.exists_smooth_tangentialGradExtension`
- `SmoothBoundary.surfaceLaplacian`, `SmoothBoundary.surfaceLaplacian_eq_of_eqOn_frontier`
- `SmoothBoundary.continuousOn_surfaceLaplacian`, `SmoothBoundary.integrable_surfaceLaplacian`
- `SmoothBoundary.tangentialGrad_coord_closedBall`
- `SmoothBoundary.surfaceLaplacian_coord_closedBall`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.TangentialOperators (Tangential Gradient, Intrinsic Surface Laplacian, and Tangential Matrix Gradient). (15 declarations; Dziuk & Elliott 2013; Allard 1972; Huisken 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.TangentialOperators (Tangential Gradient, Intrinsic Surface Laplacian, and Tangential Matrix Gradient). (15 declarations; Dziuk & Elliott 2013; Allard 1972; Huisken 1984)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SmoothBoundary.TangentialOperators (Tangential Gradient, Intrinsic Surface Laplacian, and Tangential Matrix Gradient). (7 declarations; Dziuk & Elliott 2013; Allard 1972; Huisken 1984)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*; [Huisken 1984](https://doi.org/10.4310/jdg/1214438998), *Flow by mean curvature of convex surfaces into spheres*


