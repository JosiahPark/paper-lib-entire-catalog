# Edge Concave

Area `PaperLib.Optimization.EdgeConcave` of DeepMind's PaperLib: 1 modules, 74 public theorems, 11 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EdgeConcave` | 74 | Edge-Concave Functions, Longest-Edge Bisection, and Interval Hausdorff Distance |

### Edge-Concave Functions, Longest-Edge Bisection, and Interval Hausdorff Distance

`PaperLib.Optimization.EdgeConcave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/EdgeConcave.lean) · 74 public theorems · 11 definitions · 932 lines

Euclidean hyperbox geometry, longest-edge bisection, coordinatewise edge-concavity, Tardella's vertex-minimum theorem, and exact Hausdorff distance between compact real intervals:

1. **Axis-aligned Euclidean boxes**: `Optimization.closedBox`, `Optimization.Hyperbox`, midpoints, vertices (`Hyperbox.vertex`, `Hyperbox.vertexFinset`, `Hyperbox.vertexSet`), convexity, closedness, boundedness, compactness, `UniqueDiffOn` regularity, Euclidean diameter identities, midpoint radius bounds, and `2 ^ n` vertex cardinality.
2. **Longest-edge bisection**: `Hyperbox.longestEdge`, `Hyperbox.bisectLeft`, `Hyperbox.bisectRight`, bisection partition `Hyperbox.bisect_union_eq`, strictness preservation, and squared-diameter contraction `1 - 3 / (4 * n)`.
3. **Edge-concavity and Tardella's vertex-minimum theorem**: `Optimization.IsEdgeConcaveOn`, ray equivalence `Optimization.isEdgeConcaveOn_iff_line`, closure laws (`isEdgeConcaveOn_const`, `isEdgeConcaveOn_affine`, `IsEdgeConcaveOn.add`, `IsEdgeConcaveOn.smul_nonneg`, `ConcaveOn.isEdgeConcaveOn`, `isEdgeConcaveOn_neg_norm_cube`), and vertex minimum attainment (`IsEdgeConcaveOn.exists_vertex_le`, `Hyperbox.exists_vertex_le`, `IsEdgeConcaveOn.exists_isMinOn_vertex`, `IsEdgeConcaveOn.sInf_eq_inf'_vertex`).
4. **Compact interval Hausdorff distance**: `Metric.hausdorffDist_Icc` and `Metric.hausdorffDist_Icc_of_subset`.
5. **Non-vacuity and sharpness witnesses**: `Optimization.isEdgeConcaveOn_bilinear_fin_two`, `Optimization.not_concaveOn_bilinear_fin_two`, `Optimization.not_isEdgeConcaveOn_sq_fin_two`, and `Optimization.hausdorffDist_Icc_witness`.

**Main declarations**

- `Optimization.closedBox`, `Optimization.closedBox_def`, `Optimization.mem_closedBox_iff`, `Optimization.convex_closedBox`, `Optimization.isClosed_closedBox`, `Optimization.isBounded_closedBox`, `Optimization.isCompact_closedBox`, `Optimization.nonempty_closedBox`, `Optimization.midpoint_mem_closedBox`, `Optimization.uniqueDiffOn_closedBox`, `Optimization.diam_closedBox_eq`, `Optimization.diam_closedBox_eq_sqrt`, `Optimization.diam_closedBox_pos`, `Optimization.norm_sub_midpoint_le_half_diam`, `Optimization.sSup_norm_sub_midpoint_eq`.
- `Optimization.Hyperbox`, `Optimization.mem_hyperbox_iff`, `Optimization.Hyperbox.IsStrict`, `Optimization.Hyperbox.midpoint`, `Optimization.Hyperbox.vertex`, `Optimization.Hyperbox.vertexFinset`, `Optimization.Hyperbox.vertexSet`, `Optimization.Hyperbox.card_vertexFinset_eq_two_pow`, `Optimization.Hyperbox.longestEdge`, `Optimization.Hyperbox.le_longestEdge_width`, `Optimization.Hyperbox.bisectLeft`, `Optimization.Hyperbox.bisectRight`, `Optimization.Hyperbox.bisect_union_eq`, `Optimization.Hyperbox.IsStrict.bisectLeft`, `Optimization.Hyperbox.IsStrict.bisectRight`, `Optimization.Hyperbox.diam_bisectLeft_sq_le`, `Optimization.Hyperbox.diam_bisectRight_sq_le`.
- `Optimization.IsEdgeConcaveOn`, `Optimization.isEdgeConcaveOn_iff`, `Optimization.isEdgeConcaveOn_iff_line`, `Optimization.isEdgeConcaveOn_const`, `Optimization.isEdgeConcaveOn_affine`, `Optimization.IsEdgeConcaveOn.add`, `Optimization.IsEdgeConcaveOn.smul_nonneg`, `ConcaveOn.isEdgeConcaveOn`, `Optimization.isEdgeConcaveOn_neg_norm_cube`, `Optimization.IsEdgeConcaveOn.exists_vertex_le`, `Optimization.Hyperbox.exists_vertex_le`, `Optimization.IsEdgeConcaveOn.exists_isMinOn_vertex`, `Optimization.IsEdgeConcaveOn.sInf_eq_inf'_vertex`.
- `Metric.hausdorffDist_Icc`, `Metric.hausdorffDist_Icc_of_subset`, `Optimization.isEdgeConcaveOn_bilinear_fin_two`, `Optimization.not_concaveOn_bilinear_fin_two`, `Optimization.not_isEdgeConcaveOn_sq_fin_two`, `Optimization.hausdorffDist_Icc_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Optimization.EdgeConcave` covering axis-aligned Euclidean hyperboxes, longest-edge bisection diameter contraction, coordinatewise edge-concave functions, vertex-minimum attainment, and interval Hausdorff distances. (74 declarations; Meyer & Floudas 2005; Misener & Floudas 2012)

**Sources**: [Horst & Tuy 1992](https://openalex.org/W1499399028), *Global Optimization: Deterministic Approaches*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Meyer & Floudas 2005](https://doi.org/10.1007/s10107-005-0580-9), *Convex envelopes for edge-concave functions*; [Misener & Floudas 2012](https://doi.org/10.1007/s10107-012-0555-6), *Global optimization of mixed-integer quadratically-constrained quadratic programs (MIQCQP) through piecewise-linear and edge-concave relaxations*


