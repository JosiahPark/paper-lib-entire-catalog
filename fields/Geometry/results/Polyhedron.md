# Polyhedron

Area `PaperLib.Geometry.Polyhedron` of DeepMind's PaperLib: 1 modules, 30 public theorems, 6 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 30 | Polyhedral Realizations, Congruence, and Continuous Flexes |

### Polyhedral Realizations, Congruence, and Continuous Flexes

`PaperLib.Geometry.Polyhedron.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polyhedron/Basic.lean) · 30 public theorems · 6 definitions · 732 lines

Foundational theory of barycentric polyhedral maps from the geometric realization `|K|` of an abstract simplicial complex `K` into Euclidean space `ℝ^d`, characterizations of polyhedra and embedded polyhedra, rigid-motion congruence, vertex determination of diameter, and continuous flexes.

**Main declarations**

- `AbstractSimplicialComplex.polyhedralMap`, `AbstractSimplicialComplex.polyhedralMap_vertex`, `AbstractSimplicialComplex.polyhedralMap_eq_sum`, `AbstractSimplicialComplex.continuous_polyhedralMap`, `AbstractSimplicialComplex.continuous_uncurry_polyhedralMap`: the barycentric polyhedral map `P_K(v)` and its continuity properties.
- `AbstractSimplicialComplex.simplexSet`, `AbstractSimplicialComplex.image_polyhedralMap_simplexSet`, `AbstractSimplicialComplex.image_polyhedralMap_range_faceInclusion`, `AbstractSimplicialComplex.injOn_polyhedralMap_simplexSet`, `AbstractSimplicialComplex.support_subset_of_polyhedralMap_mem_convexHull`: closed face sets, convex-hull images, and facewise injectivity.
- `AbstractSimplicialComplex.IsPolyhedron`, `AbstractSimplicialComplex.isPolyhedron_iff_eq_polyhedralMap`, `AbstractSimplicialComplex.isPolyhedron_polyhedralMap_iff`, `AbstractSimplicialComplex.IsEmbeddedPolyhedron`: facewise-affine nondegenerate polyhedra and injective (embedded) polyhedra.
- `Set.areCongruent_iff_exists_affineIsometryEquiv`, `Set.AreCongruent.diam_eq`, `AbstractSimplicialComplex.areCongruent_image_polyhedralMap_simplexSet_of_dist_eq`, `AbstractSimplicialComplex.range_polyhedralMap_subset_convexHull`, `AbstractSimplicialComplex.isBounded_range_polyhedralMap`, `AbstractSimplicialComplex.diam_range_polyhedralMap_eq_sup'`: global rigid-motion congruence, diameter invariance, and vertex determination of diameter.
- `AbstractSimplicialComplex.IsFlexOf`, `AbstractSimplicialComplex.IsFlexiblePolyhedron`, `AbstractSimplicialComplex.IsFlexOf.of_vertexFamily`, `AbstractSimplicialComplex.exists_isEmbeddedPolyhedron_fin3`: continuous flexes, flexible polyhedra, vertex-family constructor, and an embedded `ℝ³` witness.

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms: Linkages, Origami, Polyhedra*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Connelly 1977](https://doi.org/10.1007/bf02684342), *A counterexample to the rigidity conjecture for polyhedra*; [Gluck 1975](https://doi.org/10.1007/bfb0066118), *Almost all simply connected closed surfaces are rigid*


