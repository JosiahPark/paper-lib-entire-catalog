# Geodesic Quasi Isometry

Area `PaperLib.Topology.GeodesicQuasiIsometry` of DeepMind's PaperLib: 1 modules, 60 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GeodesicQuasiIsometry` | 60 | Geodesic Quasi-Isometry Invariance, Unit-Edge Metric Graphs, Hyperbolic Groups, and $\mathbb{H}^2$ |

### Geodesic Quasi-Isometry Invariance, Unit-Edge Metric Graphs, Hyperbolic Groups, and $\mathbb{H}^2$

`PaperLib.Topology.GeodesicQuasiIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/GeodesicQuasiIsometry.lean) · 60 public theorems · 14 definitions · 1,247 lines

Bridges connecting `TauCeti.IsGeodesicSpace`, `Metric.IsRoughlyGeodesic`, Gromov/Rips/thickening hyperbolicity, unit-edge metric graphs (`SimpleGraph.toUnitMetricGraph`), `TauCeti.IsWordHyperbolicGroup`, `TauCeti.IsCATZeroGroup`, and the isometry `UpperHalfPlane ≃ᵢ HyperboloidSpace (EuclideanSpace ℝ (Fin 2))`.

**Main declarations**

- **§1**: `TauCeti.IsGeodesicSpace.{isRoughlyGeodesicWith_one, toIsRoughlyGeodesic}`.
- **§2**: `Metric.{isGromovHyperbolicWith_iff_isDeltaHyperbolic, isGromovHyperbolic_iff_isGromovHyperbolicSpace, isGromovHyperbolic_iff_exists_isRipsHyperbolic, isGromovHyperbolic_iff_exists_nonneg_isRipsHyperbolic, isGromovHyperbolic_iff_exists_thickening_slim, isGromovHyperbolic_iff_exists_image_subset_thickening}`, `Metric.{IsQuasiIsometricEmbedding, IsQuasiIsometry, IsQuasiIsometric}.*_of_isGeodesicSpace`.
- **§3**: `SimpleGraph.{toUnitMetricGraph, dist_toUnitMetricGraph_vertex_vertex, dist_toUnitMetricGraph_edgeMap_eq_abs_sub, dist_toUnitMetricGraph_edge_of_notMem_openEdgeSet, dist_toUnitMetricGraph_vertex_edge, exists_segWalk_length_eq_dist_toUnitMetricGraph, instIsGeodesicSpaceToUnitMetricGraph, toUnitMetricGraphVertex, isometry_toUnitMetricGraphVertex, isQuasiIsometry_toUnitMetricGraphVertex_half, isQuasiIsometry_toUnitMetricGraphVertex, isGromovHyperbolic_withGraphDist_iff_toUnitMetricGraph}`.
- **§4**: `Group.IsFiniteSymmGenSet.{connected_mulCayley, dist_mulCayley_eq_cayleyWordDist, wordMetricEquivWithWordDist, wordMetricEquivWithGraphDist, isRoughlyGeodesicWith_zero, isGromovHyperbolic_iff_of_isFiniteSymmGenSet}`, `MulEquiv.{isWordHyperbolicGroup_iff, isCATZeroGroup_iff}`, `TauCeti.{IsWordHyperbolicGroup.isGromovHyperbolic, isWordHyperbolicGroup_iff_of_isFiniteSymmGenSet, isWordHyperbolicGroup_of_isQuasiIsometricEmbedding, not_isWordHyperbolicGroup_of_isQuasiIsometricEmbedding, isWordHyperbolicGroup_iff_toUnitMetricGraph_mulCayley, isWordHyperbolicGroup_iff_exists_unitMetricGraph_mulCayley}`.
- **§5**: `UpperHalfPlane.{toPoincareBall, dist_toPoincareBall, isoHyperboloidSpace, instIsGeodesicSpace, isGromovHyperbolicWith_arcosh, instIsGromovHyperbolic}`, `HyperboloidSpace.{isoUpperHalfPlane, instIsGromovHyperbolic}`.
- **§6**: `Metric.{isRoughlyGeodesicWith_one_and_isGromovHyperbolic_real, isRoughlyGeodesic_and_not_isGromovHyperbolic_euclideanSpace_fin_two}`, `Group.{intProdSymmGenSet, cayleyWordLength_intProdSymmGenSet}`, `TauCeti.{not_isWordHyperbolicGroup_multiplicative_int_prod, not_isWordHyperbolicGroup_prod_multiplicative_int}`.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*


