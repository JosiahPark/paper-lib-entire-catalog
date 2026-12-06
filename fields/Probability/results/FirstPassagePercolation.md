# First Passage Percolation

Area `PaperLib.Probability.FirstPassagePercolation` of DeepMind's PaperLib: 4 modules, 152 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 87 | First-Passage Percolation: Passage Times, Geodesic Rays, Limit Shapes, and Busemann Linearity |
| `BusemannExistence` | 32 | Damron–Hanson Exposed-Facet Busemann Geodesic Theorem, Base Cases, and Sharpness |
| `CycleObstructions` | 10 | Cycle Length Obstructions and CAT(0) Line Projections |
| `WeightedGraph` | 23 | Weighted Metric Graphs and First-Passage Realizations |

### First-Passage Percolation: Passage Times, Geodesic Rays, Limit Shapes, and Busemann Linearity

`PaperLib.Probability.FirstPassagePercolation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FirstPassagePercolation/Basic.lean) · 87 public theorems · 32 definitions · 1,082 lines

Flags: 2 formalization caveats

Foundational definitions and theorems for first-passage percolation (FPP) on undirected simple graphs and planar Euclidean lattices, including walk passage times, point-to-point passage pseudometrics, finite and semi-infinite geodesic rays, ray coalescence, asymptotic directions, limit shapes and exposed flat facets, Busemann functions and asymptotic linearity, and standard ergodic, finite-moment, lattice-symmetry, and upward finite-energy conditions.

**Main declarations**

- `PaperLib.ProbabilityTheory.fppPlanePt`, `PaperLib.ProbabilityTheory.intPlane`: canonical planar points and additive embedding `(Fin 2 → ℤ) →+ EuclideanSpace ℝ (Fin 2)`.
- `PaperLib.ProbabilityTheory.fppWalkTime`, `PaperLib.ProbabilityTheory.fppDist`, `PaperLib.ProbabilityTheory.IsFppGeodesic`, `PaperLib.ProbabilityTheory.fppRaySegment`, `PaperLib.ProbabilityTheory.IsFppRayGeodesic`, `PaperLib.ProbabilityTheory.HasFppUniqueSimplePathTimes`, `PaperLib.ProbabilityTheory.HasFppUniqueGeodesics`, `PaperLib.ProbabilityTheory.FppRayCoalesce`: passage times, finite geodesics, semi-infinite geodesic rays, simple-path passage-time distinctness, and ray coalescence on arbitrary simple graphs.
- `PaperLib.ProbabilityTheory.fppNormalize`, `PaperLib.ProbabilityTheory.fppRayDir`, `PaperLib.ProbabilityTheory.HasFppTimeConstant`, `PaperLib.ProbabilityTheory.fppLimitShape`, `PaperLib.ProbabilityTheory.fppLimitShapeBoundary`, `PaperLib.ProbabilityTheory.IsFppSeminorm`, `PaperLib.ProbabilityTheory.IsFppSeminorm.toSeminorm`, `PaperLib.ProbabilityTheory.HasFppPositiveTimeConstant`, `PaperLib.ProbabilityTheory.IsFppExposedFacet`: asymptotic directions, time constants, limit shapes, seminorms, and exposed flat facets.
- `PaperLib.ProbabilityTheory.HasFppBusemannLimit`, `PaperLib.ProbabilityTheory.fppBusemann`, `PaperLib.ProbabilityTheory.HasFppLinearBusemann`, `PaperLib.ProbabilityTheory.HasFppLinearBusemann.eq_of_intPlane`, `PaperLib.ProbabilityTheory.not_fppRayCoalesce_of_hasFppLinearBusemann_intPlane`: Busemann functions, asymptotic linearity, coalescence invariance, and uniqueness of supporting linear functionals.
- `PaperLib.ProbabilityTheory.IsFppTranslationErgodic`, `PaperLib.ProbabilityTheory.IsFppShiftEquivariant`, `PaperLib.ProbabilityTheory.HasFppFiniteMomentGt`, `PaperLib.ProbabilityTheory.IsFppErgodicFiniteMoment`, `PaperLib.ProbabilityTheory.IsFppSymmetryInvariant`, `PaperLib.ProbabilityTheory.IsFppSymmetryEquivariant`, `PaperLib.ProbabilityTheory.HasFppUniqueSimplePathTimesAE`, `PaperLib.ProbabilityTheory.IsFppOffBondEvent`, `PaperLib.ProbabilityTheory.HasFppUpwardFiniteEnergy`, `PaperLib.ProbabilityTheory.IsFppSymmetricFiniteEnergy`: ergodic, moment, symmetry-equivariance, simple-path uniqueness, and upward finite-energy conditions for random edge weights.

**Literature-linked results**

- *theorem, exact match* — Pseudometric and simple-path geodesic properties under positive weights, seminorm properties and convexity of the FPP limit shape, Busemann cocycle additivity, and invariance under ray coalescence. (87 declarations; Kesten 2006; Cox & Durrett 1981; Damron & Hanson 2014)

**Sources**: [Auffinger, Damron & Hanson 2017](https://doi.org/10.1090/ulect/068), *50 Years of First-Passage Percolation*; [Grimmett 1999](https://doi.org/10.1007/978-3-662-03981-6), *Percolation*; [Kesten 2006](https://doi.org/10.1007/bfb0074919), *Aspects of first passage percolation*; [Cox & Durrett 1981](https://doi.org/10.1214/aop/1176994364), *Some Limit Theorems for Percolation Processes with Necessary and Sufficient Conditions*; [Damron & Hanson 2014](https://doi.org/10.1007/s00220-013-1875-y), *Busemann Functions and Infinite Geodesics in Two-Dimensional First-Passage Percolation*


### Damron–Hanson Exposed-Facet Busemann Geodesic Theorem, Base Cases, and Sharpness

`PaperLib.Probability.FirstPassagePercolation.BusemannExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FirstPassagePercolation/BusemannExistence.lean) · 32 public theorems · 8 definitions · 744 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

Standard Lean axioms deterministic $\ell^1$ planar base cases, hypothesis-sharpness counterexamples, and the canonical Damron–Hanson (2014) exposed-facet Busemann geodesic existence theorem on the planar nearest-neighbor integer lattice `SimpleGraph.intLatticeGraph 2`, together with `@[megatheorem_corollary]` isomorphism-transport and multi-facet non-coalescence corollaries.

**Megatheorems (literature results taken as axioms)**

- `damron_hanson_facet_busemann_geodesic` — Damron–Hanson Exposed-Facet Busemann Geodesic Theorem [Damron & Hanson 2014]

**Main declarations**

- `ProbabilityTheory.planeL1Norm`, `ProbabilityTheory.planeFirstQuadFunctional`, `ProbabilityTheory.planeFirstQuadFacet`, `ProbabilityTheory.staircaseIntRay`, `ProbabilityTheory.eastIntRay`: deterministic planar $\ell^1$ limit-shape data, the first-quadrant staircase geodesic ray, and the eastward corner geodesic ray.
- `ProbabilityTheory.fppDist_intLatticeTwo_const_one`, `ProbabilityTheory.hasFppTimeConstant_intLatticeTwo_const_one`, `ProbabilityTheory.isFppExposedFacet_planeL1Norm_firstQuad`, `ProbabilityTheory.isFppRayGeodesic_const_one_staircaseIntRay`, `ProbabilityTheory.fppRayDir_staircaseIntRay`, `ProbabilityTheory.hasFppLinearBusemann_const_one_staircaseIntRay`: unmarked base-case (under standard Lean axioms) theorems verifying the exposed-facet Busemann geodesic conclusion on unit-weight $\mathbb{Z}^2$.
- `ProbabilityTheory.not_hasFppLinearBusemann_const_one_eastIntRay`, `ProbabilityTheory.not_isFppExposedFacet_planeL1Norm_eastCorner`, `ProbabilityTheory.not_hasFppUniqueSimplePathTimes_intLatticeTwo_const_one`: unmarked standard Lean axioms hypothesis-sharpness counterexamples showing that corner-directed rays fail linear Busemann asymptotics (`B(0, x) = x₀ - |x₁|`) and single-point corner intersections fail `IsFppExposedFacet`.
- `ProbabilityTheory.damron_hanson_facet_busemann_geodesic`: canonical `megatheorem` formalizing Damron and Hanson (*Comm. Math. Phys.* 325 (2014), 917–963, Theorem 1.11, Theorem 4.3, Corollary 4.7, and Proposition 5.1).
- `ProbabilityTheory.damron_hanson_facet_busemann_geodesic_of_iso`, `ProbabilityTheory.ae_exists_noncoalescing_facet_busemann_geodesics`: `@[megatheorem_corollary]` consequences transporting the theorem across additive graph isomorphisms and producing distinct, non-coalescing semi-infinite geodesics from distinct exposed facets.

**Literature-linked results**

- *theorem, exact match* — Damron-Hanson theorem establishing almost sure existence of semi-infinite `ℤ^2` geodesics directed into an exposed limit-shape facet with asymptotically linear Busemann function. (1 declaration; Damron & Hanson 2014)
- *theorem, close match* — Isomorphism transport of Damron-Hanson facet Busemann geodesics and almost sure existence of non-coalescing infinite geodesics across distinct exposed facets. (2 declarations; Damron & Hanson 2014; Hoffman 2008)
- *theorem, close match* — Explicit constant-weight `ℤ^2` limit-shape verification, exposed first-quadrant facet witnesses, and linear vs. non-linear Busemann limits along staircase and eastward rays. (30 declarations; Damron & Hanson 2014; Hoffman 2008)

**Sources**: [Auffinger, Damron & Hanson 2017](https://doi.org/10.1090/ulect/068), *50 Years of First-Passage Percolation*; [Grimmett 1999](https://doi.org/10.1007/978-3-662-03981-6), *Percolation*; [Damron & Hanson 2014](https://doi.org/10.1007/s00220-013-1875-y), *Busemann Functions and Infinite Geodesics in Two-Dimensional First-Passage Percolation*; [Hoffman 2008](https://doi.org/10.1214/07-aap510), *Geodesics in first passage percolation*


### Cycle Length Obstructions and CAT(0) Line Projections

`PaperLib.Probability.FirstPassagePercolation.CycleObstructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FirstPassagePercolation/CycleObstructions.lean) · 10 public theorems · 4 definitions · 1,101 lines

Develops contiguous walk subsegments (`SimpleGraph.Walk.subwalk`), deterministic cycle-length obstructions in Gromov $\delta$-hyperbolic spaces (`MetricGraph.edgeLen_le_eight_mul_of_isGromovHyperbolicWith`, `MetricGraph.exists_not_slim_triangle_of_cycle_edgeLen`) and in spaces quasi-isometric to $\mathrm{CAT}(0)$ metric spaces (`MetricGraph.edgeLen_le_of_quasiIsometry_catZero`), and unique $1$-Lipschitz nearest-point projections onto bi-infinite geodesic lines in $\mathrm{CAT}(0)$ metric spaces (`Metric.existsUnique_catZeroProj_isometry_real`, `Metric.lipschitzWith_one_catZeroProj_isometry_real`).

**Main declarations**

- `SimpleGraph.Walk.subwalk`, `SimpleGraph.Walk.length_subwalk`, `SimpleGraph.Walk.fppWalkTime_subwalk_add`, `SimpleGraph.Walk.IsPath.subwalk`: contiguous subwalk slicing and passage-time additivity.
- `MetricGraph.edgeLen_le_eight_mul_of_isGromovHyperbolicWith`, `MetricGraph.exists_not_slim_triangle_of_cycle_edgeLen`, `MetricGraph.edgeLen_le_of_quasiIsometry_catZero`: upper bounds on simple-cycle edge lengths under Gromov hyperbolicity and quasi-isometries into $\mathrm{CAT}(0)$ spaces.
- `Metric.isGeodesicallyConvex_range_of_isometry`, `Metric.existsUnique_catZeroProj_isometry_real`, `Metric.lipschitzWith_one_catZeroProj_isometry_real`: geodesic convexity and unique $1$-Lipschitz nearest-point projection onto a bi-infinite geodesic line in a $\mathrm{CAT}(0)$ metric space.

**Literature-linked results**

- *theorem, close match* — Suboptimality of subwalks, absence of geodesic loops under unique simple-path passage times, and uniqueness of subsegment geodesics. (10 declarations; Kesten 2006; Damron & Hanson 2014)

**Sources**: [Auffinger, Damron & Hanson 2017](https://doi.org/10.1090/ulect/068), *50 Years of First-Passage Percolation*; [Grimmett 1999](https://doi.org/10.1007/978-3-662-03981-6), *Percolation*; [Kesten 2006](https://doi.org/10.1007/bfb0074919), *Aspects of first passage percolation*; [Damron & Hanson 2014](https://doi.org/10.1007/s00220-013-1875-y), *Busemann Functions and Infinite Geodesics in Two-Dimensional First-Passage Percolation*


### Weighted Metric Graphs and First-Passage Realizations

`PaperLib.Probability.FirstPassagePercolation.WeightedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FirstPassagePercolation/WeightedGraph.lean) · 23 public theorems · 8 definitions · 893 lines

Flags: 1 formalization caveat

Develops weighted metric-graph realizations of simple graphs (`SimpleGraph.toWeightedMetricGraph`), exact vertex and edge distance formulas (`SimpleGraph.dist_toWeightedMetricGraph_vertex_vertex`), locally finite `MetricSpace` structures without uniform lower edge-length bounds (`MetricGraph.metricSpaceOfIsLocallyFinite`), and geodesic and properness criteria (`SimpleGraph.isGeodesicSpace_toWeightedMetricGraph`, `SimpleGraph.properSpace_toWeightedMetricGraph`).

**Main declarations**

- `ProbabilityTheory.fppEdgeWeight`: symmetric vertex-pair weight assignment induced by edge weights `ω : { p : Sym2 V // p ∈ G.edgeSet } → ℝ`.
- `SimpleGraph.toWeightedMetricGraph`: metric multigraph realization of a simple graph `G` whose edges have lengths given by `ω`.
- `SimpleGraph.dist_toWeightedMetricGraph_vertex_vertex`: agreement between intrinsic metric-graph distance and discrete first-passage time `PaperLib.ProbabilityTheory.fppDist` on vertices.
- `MetricGraph.metricSpaceOfIsLocallyFinite`: `MetricSpace` structure on any walk-preconnected locally finite metric multigraph without requiring a global positive infimum of edge lengths.
- `SimpleGraph.isGeodesicSpace_toWeightedMetricGraph`, `SimpleGraph.properSpace_toWeightedMetricGraph`: geodesic and properness criteria for weighted locally finite graphs satisfying a linear self-avoiding path lower bound.

**Literature-linked results**

- *theorem, close match* — Positivity, symmetry, triangle inequality, and existence of minimizing point-to-point geodesics in locally finite graphs with positive lower-bounded edge weights. (23 declarations; Kesten 2006; Cox & Durrett 1981)

**Sources**: [Auffinger, Damron & Hanson 2017](https://doi.org/10.1090/ulect/068), *50 Years of First-Passage Percolation*; [Grimmett 1999](https://doi.org/10.1007/978-3-662-03981-6), *Percolation*; [Kesten 2006](https://doi.org/10.1007/bfb0074919), *Aspects of first passage percolation*; [Cox & Durrett 1981](https://doi.org/10.1214/aop/1176994364), *Some Limit Theorems for Percolation Processes with Necessary and Sufficient Conditions*


