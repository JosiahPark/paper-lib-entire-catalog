# Wachspress

Area `PaperLib.Geometry.Wachspress` of DeepMind's PaperLib: 1 modules, 88 public theorems, 10 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 88 | Wachspress Generalized Barycentric Coordinates on Convex Polygons |

### Wachspress Generalized Barycentric Coordinates on Convex Polygons

`PaperLib.Geometry.Wachspress.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Wachspress/Basic.lean) · 88 public theorems · 10 definitions · 1,316 lines

Wachspress's rational generalized barycentric coordinates on strictly positively convex planar polygons (`Polygon.IsStrictlyPosConvex`) in Floater's edge-height formulation:

- **Oriented edge heights, corner area factors, and Wachspress weights**: `Polygon.edgeHeight`, `Polygon.wachspressAreaFactor`, `Polygon.wachspressWeight`, and `Polygon.wachspressWeightSum`, with cyclic relabelling symmetries, affine interpolation along segments, continuity, and explicit Fréchet derivatives.
- **Two-dimensional Plücker identity and affine reproduction**: `Polygon.areaForm_plucker` yields the vertex-weight telescoping identity `Polygon.wachspressWeight_smul_sub_eq` and the fundamental telescoping identity `Polygon.sum_wachspressWeight_smul_sub_eq_zero` unconditionally for `3 ≤ n`.
- **Positivity, boundary interpolation, and Fréchet smoothness**: on every strictly positively convex polygon, `Polygon.wachspressWeight` is nonnegative on `poly.hull ℝ`, strictly positive on `interior (poly.hull ℝ)`, satisfies vertex Kronecker delta and interior-edge positivity properties, and has strictly positive denominator `0 < poly.wachspressWeightSum o x` on all of `poly.hull ℝ`. Normalized `Polygon.wachspressCoord` forms a nonnegative partition of unity reproducing `x ∈ poly.hull ℝ` with linear edge interpolation and Fréchet derivative `Polygon.wachspressCoordFDeriv` summing to zero.
- **Concrete planar witnesses**: centered regular `n`-gons `Polygon.regular n 0 r θ₀` (`3 ≤ n`, `0 < r`, including `n = 12` and `n = 16`) have `wachspressCoord ... j 0 = (n : ℝ)⁻¹` and strictly positive denominator on the hull; `Polygon.unitSquarePolygon` has unit denominator `1`; while the non-convex `Polygon.bowtiePolygon`, the collinear `3`-gon `Polygon.collinearThreePolygon`, and an exterior point off `Polygon.rightTrapezoidPolygon` witness vanishing or negative denominators when convexity or hull membership fails.

**Main declarations**

- `Polygon.edgeHeight`, `Polygon.edgeHeight_def`, `Polygon.edgeHeight_apply`, `Polygon.edgeHeight_nonneg_iff`, `Polygon.edgeHeight_pos_iff`, `Polygon.edgeHeight_self`, `Polygon.edgeHeight_finRotate_self`, `Polygon.edgeHeight_edgePath`, `Polygon.hasFDerivAt_edgeHeight`.
- `Polygon.wachspressAreaFactor`, `Polygon.wachspressAreaFactor_pos`, `Polygon.wachspressWeight`, `Polygon.wachspressWeight_def`, `Polygon.wachspressWeight_apply`, `Polygon.wachspressWeightFDeriv`, `Polygon.hasFDerivAt_wachspressWeight`, `Polygon.continuous_wachspressWeight`.
- `Polygon.wachspressWeightSum`, `Polygon.wachspressWeightSum_def`, `Polygon.wachspressWeightSumFDeriv`, `Polygon.hasFDerivAt_wachspressWeightSum`, `Polygon.continuous_wachspressWeightSum`.
- `Polygon.areaForm_plucker`, `Polygon.wachspressWeight_smul_sub_eq`, `Polygon.sum_wachspressWeight_smul_sub_eq_zero`, `Polygon.sum_wachspressWeight_smul_eq`.
- `Polygon.wachspressWeight_nonneg_of_mem_hull`, `Polygon.wachspressWeight_pos_of_mem_interior`, `Polygon.wachspressWeight_vertex`, `Polygon.wachspressWeight_edgePath`, `Polygon.wachspressWeightSum_pos_of_mem_hull`.
- `Polygon.wachspressCoord`, `Polygon.wachspressCoord_def`, `Polygon.wachspressCoord_apply`, `Polygon.wachspressCoord_nonneg_of_mem_hull`, `Polygon.wachspressCoord_le_one_of_mem_hull`, `Polygon.sum_wachspressCoord_of_sum_ne_zero`, `Polygon.sum_wachspressCoord_of_mem_hull`, `Polygon.sum_wachspressCoord_smul_of_mem_hull`, `Polygon.wachspressCoord_vertex`, `Polygon.wachspressCoord_edgePath`, `Polygon.wachspressCoord_rotate`, `Polygon.continuousOn_wachspressCoord_hull`, `Polygon.wachspressCoordFDeriv`, `Polygon.hasFDerivAt_wachspressCoord`, `Polygon.hasFDerivAt_wachspressCoord_of_mem_hull`, `Polygon.differentiableOn_wachspressCoord_hull`, `Polygon.sum_wachspressCoordFDeriv_eq_zero`.
- `Polygon.wachspressCoord_regular_zero`, `Polygon.wachspressCoord_regular_twelve`, `Polygon.wachspressCoord_regular_sixteen`, `Polygon.wachspressWeightSum_pos_regular`, `Polygon.wachspressWeightSum_unitSquarePolygon`, `Polygon.wachspressWeightSum_bowtiePolygon`, `Polygon.wachspressWeightSum_bowtiePolygon_zero`, `Polygon.collinearThreePolygon`, `Polygon.wachspressWeightSum_collinearThreePolygon`, `Polygon.rightTrapezoidPolygon`, `Polygon.wachspressWeightSum_rightTrapezoidPolygon_exterior_zero`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Wachspress 1975](https://doi.org/10.1016/s0076-5392(09)x6007-8), *A Rational Finite Element Basis*; [Floater, Hormann & Kós 2006](https://doi.org/10.1007/s10444-004-7611-6), *A general construction of barycentric coordinates over convex polygons*


