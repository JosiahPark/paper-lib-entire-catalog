# Convex Boundary

Area `PaperLib.Geometry.ConvexBoundary` of DeepMind's PaperLib: 13 modules, 258 public theorems, 27 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConvexLipschitz` | 10 | Lipschitz Regularity, Inradius–Perimeter Inequalities, and Cone Bounds for Convex Domains |
| `ConvexPerimeter` | 22 | Perimeter and Boundary Hausdorff Measure of Convex Sets |
| `InnerParallelCoarea` | 22 | Boundary-Distance Pushforward, Fenchel--Bonnesen Bound, and Pólya Volume Pushforward |
| `InnerParallelGeometry` | 26 | Inner Parallel Sets and Boundary Coarea Theory |
| `LipschitzCover` | 21 | Lipschitz Graph Covers of Convex Boundaries |
| `PlanarAngleLift` | 6 | Polar Angle Lift and Supporting Half-Planes for Planar Convex Curves |
| `PlanarCauchyBoxing` | 8 | Planar Cauchy Width--Perimeter Bounds and Orientation-Preserving Rigid Boxing |
| `PlanarConvexCurve` | 25 | Planar Convex Arc-Length Curves |
| `PlanarTurnVariation` | 3 | Universal 2π Derivative Variation Bound for Planar Convex Curves |
| `ProductPerimeter` | 13 | Product Perimeter Formula, Orthogonal Ratio Additivity, and Convex Surface-Area Bounds |
| `ProjectionGraph` | 57 | Vertical Projection Graph Decomposition of Open Convex Sets |
| `WeightedBoundaryIntegral` | 22 | Weighted Power-of-Norm Integrals on Boundaries of Open Convex Sets |
| `WeightedGraphIntegral` | 23 | Weighted Power-of-Norm Integrals on Euclidean Spaces and Lipschitz Graphs |

### Lipschitz Regularity, Inradius–Perimeter Inequalities, and Cone Bounds for Convex Domains

`PaperLib.Geometry.ConvexBoundary.ConvexLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/ConvexLipschitz.lean) · 10 public theorems · 0 definitions · 648 lines

This module establishes three foundational geometric inequalities for convex domains in `EuclideanSpace ℝ (Fin n)` (`n ≥ 2`):

1. **Bounded open convex domains are Lipschitz domains**: every nonempty bounded open convex set `Ω ⊆ EuclideanSpace ℝ (Fin n)` satisfies `Ω.IsLipschitzDomain (EuclideanSpace ℝ (Fin (n - 1)))`, and its image under `TauCeti.PDE.euclideanSplitEquiv` satisfies `Set.IsLipschitzDomainWith L` for some uniform Lipschitz constant `L : ℝ≥0`.
2. **Cheeger-type inradius–volume–perimeter inequality**: every nonempty bounded open convex set `Ω ⊆ EuclideanSpace ℝ (Fin n)` has strictly positive boundary `(n - 1)`-dimensional Euclidean Hausdorff measure and satisfies `inradius Ω * (μHE[n - 1] (frontier Ω)).toReal ≤ n * volume.real Ω`, equivalently `inradius Ω ≤ n * volume.real Ω / (μHE[n - 1] (frontier Ω)).toReal`.
3. **Cone volume lower bound and uniform boundedness**: if a convex set `K` of finite volume contains `closedBall 0 r` (`r > 0`) and `x ∈ K`, then `(ω_{n - 1} * r ^ (n - 1) / n) * ‖x‖ ≤ volume.real K`, where `ω_{n - 1}` is the volume of the unit ball in `EuclideanSpace ℝ (Fin (n - 1))`. Consequently, convex domains containing a fixed ball with uniformly bounded volume or uniformly bounded boundary Hausdorff measure lie in a fixed closed ball, and diverging diameters force boundary Hausdorff measure to diverge to `+∞`.
4. **Concrete non-vacuity witnesses** on the open unit disk `Metric.ball 0 1` in `EuclideanSpace ℝ (Fin 2)` confirming Lipschitz regularity, `inradius = 1`, exact attainment of the Cheeger-type inequality, and the cone volume bound.

**Main declarations**

- `Convex.isLipschitzDomain_of_isOpen_isBounded`
- `Convex.exists_isLipschitzDomainWith_image_euclideanSplitEquiv`
- `Convex.euclideanHausdorffMeasure_frontier_pos_of_isOpen_isBounded`
- `Convex.inradius_mul_euclideanHausdorffMeasure_frontier_le`
- `Convex.inradius_le_finrank_mul_volumeReal_div_euclideanHausdorffMeasure_frontier`
- `Convex.cone_volumeReal_le`
- `Convex.subset_closedBall_of_closedBall_subset_of_volumeReal_le`
- `Convex.subset_closedBall_of_closedBall_subset_of_euclideanHausdorffMeasure_frontier_le`
- `Convex.tendsto_euclideanHausdorffMeasure_frontier_atTop_of_tendsto_diam_atTop`
- `Convex.unitBall_euclideanFinTwo_witness`

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*


### Perimeter and Boundary Hausdorff Measure of Convex Sets

`PaperLib.Geometry.ConvexBoundary.ConvexPerimeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/ConvexPerimeter.lean) · 22 public theorems · 0 definitions · 1,043 lines

This module identifies the De Giorgi distributional perimeter `TauCeti.perimeter volume U Ω` of any open convex set `Ω` (bounded or unbounded, in any finite-dimensional real inner product space `E`) with the `(dim E - 1)`-dimensional Euclidean Hausdorff measure `μHE[dim E - 1] (frontier Ω ∩ U)` of its topological boundary, and deduces inclusion monotonicity of boundary Hausdorff measure, upper Ahlfors regularity on balls, equality of the essential and topological boundaries, and identification of the distributional variation measure `|Dχ_Ω|` with `μHE[dim E - 1].restrict (frontier Ω)`.

**Main declarations**

- `frontier_inter_isOpen_subset`, `frontier_inter_isOpen_inter_eq`: frontier localization under intersection with an open set.
- `MeasureTheory.perimeter_eq_zero_of_disjoint_frontier`, `MeasureTheory.perimeter_congr_of_inter_frontier_eq`: De Giorgi perimeter depends only on the intersection of the open domain with `frontier s`.
- `Convex.essentialBoundary_eq_frontier`, `Convex.essentialBoundary_eq_frontier_of_nonempty_interior`: the essential boundary of a convex set with nonempty interior (or any open convex set) equals its topological frontier.
- `Convex.perimeter_eq_euclideanHausdorffMeasure_frontier_inter`, `Convex.perimeter_eq_euclideanHausdorffMeasure_frontier`, `Convex.perimeter_eq_euclideanHausdorffMeasure_frontier_inter_of_nonempty_interior`, `Convex.perimeter_eq_euclideanHausdorffMeasure_frontier_of_nonempty_interior`: exact identity `TauCeti.perimeter volume U Ω = μHE[finrank ℝ E - 1] (frontier Ω ∩ U)`.
- `Convex.map_variationMeasure_eq_euclideanHausdorffMeasure_restrict_frontier`: identification of the distributional perimeter measure `|Dχ_Ω|` with `μHE[finrank ℝ E - 1].restrict (frontier Ω)`.
- `Convex.euclideanHausdorffMeasure_frontier_le_of_subset`, `Convex.euclideanHausdorffMeasure_frontier_le_of_isOpen_of_subset`: monotonicity of boundary Hausdorff measure under convex inclusion.
- `Convex.euclideanHausdorffMeasure_frontier_inter_ball_le_frontier_ball`, `Convex.euclideanHausdorffMeasure_frontier_inter_ball_le_sphere`, `Convex.euclideanHausdorffMeasure_frontier_inter_ball_le`, `Convex.euclideanHausdorffMeasure_frontier_inter_ball_lt_top`: upper Ahlfors regularity and local finiteness of `μHE[finrank ℝ E - 1]` on convex boundaries.
- `Convex.perimeter_eq_euclideanHausdorffMeasure_frontier_ball_euclideanFinTwo`, `Convex.euclideanHausdorffMeasure_frontier_halfSpace_inter_ball_le_euclideanFinTwo`, `Convex.not_perimeter_eq_euclideanHausdorffMeasure_frontier_segment_euclideanFinTwo`: non-vacuity and sharpness witnesses in `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*


### Boundary-Distance Pushforward, Fenchel--Bonnesen Bound, and Pólya Volume Pushforward

`PaperLib.Geometry.ConvexBoundary.InnerParallelCoarea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/InnerParallelCoarea.lean) · 22 public theorems · 2 definitions · 1,104 lines

Building on `PaperLib.Geometry.ConvexBoundary.InnerParallelGeometry`, this module develops the one-dimensional boundary-distance pushforward, inner parallel volume calculus, Fenchel--Bonnesen lower bound, and Pólya volume pushforward for bounded open convex sets `Ω ⊆ E` in a finite-dimensional real inner product space `E`:

1. **Boundary-distance pushforward and radial coarea formulas**:
- `ConvexBoundary.map_boundaryDist_volume_restrict`: `Measure.map (Metric.boundaryDist Ω) (volume.restrict Ω)` equals `(volume.restrict (Ioo 0 R)).withDensity (fun t ↦ TauCeti.perimeter volume ⊤ (Ω_t))`, where `R = TauCeti.PDE.domainInradius Ω`.
- `ConvexBoundary.setLIntegral_comp_boundaryDist_eq_setLIntegral_perimeter`, `ConvexBoundary.integrableOn_comp_boundaryDist_of_integrableOn`, and `ConvexBoundary.setIntegral_comp_boundaryDist_eq_intervalIntegral_perimeter`: exact coarea identities for functions of `Metric.boundaryDist Ω`.
2. **Inner parallel volume and Fenchel--Bonnesen lower bound**:
- `ConvexBoundary.innerParallelVolume`: `μ(t) = volume.real (innerParallelSet Ω t)`, expressed as `∫ s in t..R, (TauCeti.perimeter volume ⊤ (innerParallelSet Ω s)).toReal` (`ConvexBoundary.innerParallelVolume_eq_intervalIntegral_perimeter`), Lipschitz continuous on `ℝ` (`ConvexBoundary.lipschitzWith_innerParallelVolume`), and strictly antitone on `[0, R]` (`ConvexBoundary.strictAntiOn_innerParallelVolume`).
- `ConvexBoundary.volumeReal_le_perimeter_toReal_mul_domainInradius`: the Fenchel--Bonnesen lower bound `volume.real Ω ≤ (TauCeti.perimeter volume ⊤ Ω).toReal * TauCeti.PDE.domainInradius Ω`.
3. **Pólya volume pushforward / layer-cake reduction**:
- `ConvexBoundary.map_innerParallelVolume_withDensity_perimeter`: pushing forward `(volume.restrict (Ioo 0 R)).withDensity (P(innerParallelSet Ω ·))` under `t ↦ innerParallelVolume Ω t` yields `volume.restrict (Ioo 0 (volume.real Ω))`.
- `ConvexBoundary.setLIntegral_innerParallelVolume_mul_perimeter` and `ConvexBoundary.intervalIntegral_innerParallelVolume_mul_perimeter`: change-of-variables identities replacing `∫_{0}^{R} φ(μ(t)) P(Ω_t) dt` by `∫_{0}^{vol Ω} φ(u) du`.
4. **Non-vacuity and sharpness witnesses**: exact computations on the planar open unit disk `ball 0 1` (Cauchy equality `π * w_K = P(K)`) and thinning open rectangles `(0, 1) × (0, a)` (strict inequality `π * w < P` and asymptotic sharpness `vol / (P * R) → 1` as `a → 0⁺`).

**Main declarations**

- `ConvexBoundary.map_boundaryDist_volume_restrict`, `ConvexBoundary.setLIntegral_comp_boundaryDist_eq_setLIntegral_perimeter`, `ConvexBoundary.integrableOn_comp_boundaryDist_of_integrableOn`, `ConvexBoundary.setIntegral_comp_boundaryDist_eq_intervalIntegral_perimeter`.
- `ConvexBoundary.innerParallelVolume`, `ConvexBoundary.innerParallelVolume_def`, `ConvexBoundary.innerParallelVolume_eq_intervalIntegral_perimeter`, `ConvexBoundary.innerParallelVolume_sub_eq_intervalIntegral_perimeter`, `ConvexBoundary.lipschitzWith_innerParallelVolume`, `ConvexBoundary.continuous_innerParallelVolume`, `ConvexBoundary.strictAntiOn_innerParallelVolume`, `ConvexBoundary.volumeReal_le_perimeter_toReal_mul_domainInradius`.
- `ConvexBoundary.map_innerParallelVolume_withDensity_perimeter`, `ConvexBoundary.setLIntegral_innerParallelVolume_mul_perimeter`, `ConvexBoundary.intervalIntegral_innerParallelVolume_mul_perimeter`.
- `ConvexBoundary.unitDisk_innerParallel_and_cauchy_witness`, `ConvexBoundary.thinRectangle_sharpness_witness`.

**Sources**: [Pólya & Szegő 1951](https://doi.org/10.1515/9781400882663), *Isoperimetric Inequalities in Mathematical Physics*; [Bonnesen & Fenchel 1934](https://doi.org/10.1007/978-3-642-47404-0), *Theorie der Konvexen Körper*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*


### Inner Parallel Sets and Boundary Coarea Theory

`PaperLib.Geometry.ConvexBoundary.InnerParallelGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/InnerParallelGeometry.lean) · 26 public theorems · 2 definitions · 757 lines

This module develops the metric, convex-geometric, and BV-coarea foundations of inner parallel sets `ConvexBoundary.innerParallelSet Ω t = {x ∈ Ω | t < Metric.boundaryDist Ω x}` in metric spaces, real normed spaces, and finite-dimensional real inner product spaces `E`, using the canonical inradius `TauCeti.PDE.domainInradius`:

1. **Inner parallel sets and inradius transitions** (`ConvexBoundary.innerParallelSet`, `ConvexBoundary.innerParallelOpen`): closed-ball characterization, closure and frontier inclusion (`frontier (Ω_t) ⊆ Ω` and `δ_Ω = t` on `frontier (Ω_t)` for `t > 0`), preservation of convexity (`ConvexBoundary.convex_innerParallelSet`), antitonicity of De Giorgi perimeter (`ConvexBoundary.perimeter_innerParallelSet_anti`), and emptiness/nonemptiness transitions across `t = TauCeti.PDE.domainInradius Ω`.
2. **Eikonal equation and variation measure of `Metric.boundaryDist`** (`ConvexBoundary.norm_fderiv_boundaryDist_ae_eq_one`, `ConvexBoundary.variationMeasure_boundaryDist_eq`): `‖D δ_Ω‖ = 1` a.e. on `Ω`, identifying the variation measure `|D δ_Ω|` on `Ω` with the subtype pullback `volume.comap ((↑) : Ω → E)`.
3. **General boundary coarea formulas**: for bounded open convex `Ω ⊆ E` with `Ωᶜ.Nonempty` and `R = TauCeti.PDE.domainInradius Ω`, both the nonnegative `∫⁻` coarea formula (`ConvexBoundary.lintegral_eq_setLIntegral_boundary_innerParallelSet`) and the Bochner `IntegrableOn` coarea formula (`ConvexBoundary.setIntegral_eq_intervalIntegral_frontier_innerParallelSet`) integrating over `frontier (innerParallelSet Ω t)` against `μHE[dim E - 1]` for `t ∈ (0, R)`.

**Main declarations**

- `ConvexBoundary.innerParallelSet`, `ConvexBoundary.innerParallelSet_def`, `ConvexBoundary.mem_innerParallelSet`, `ConvexBoundary.innerParallelOpen`, `ConvexBoundary.coe_innerParallelOpen`, `ConvexBoundary.mem_innerParallelOpen`.
- `ConvexBoundary.mem_innerParallelSet_iff_exists_closedBall`, `ConvexBoundary.closedBall_subset_of_mem_innerParallelSet`, `ConvexBoundary.closure_innerParallelSet_subset`, `ConvexBoundary.frontier_innerParallelSet_subset`, `ConvexBoundary.boundaryDist_eq_of_mem_frontier_innerParallelSet`.
- `ConvexBoundary.innerParallelSet_eq_empty_of_domainInradius_le`, `ConvexBoundary.innerParallelSet_nonempty_of_lt_domainInradius`.
- `ConvexBoundary.convex_innerParallelSet`, `ConvexBoundary.perimeter_innerParallelSet_anti`, `ConvexBoundary.perimeter_innerParallelSet_antitoneOn`, `ConvexBoundary.perimeter_innerParallelSet_le`, `ConvexBoundary.euclideanHausdorffMeasure_frontier_innerParallelSet_le`.
- `ConvexBoundary.norm_fderiv_boundaryDist_ae_eq_one`, `ConvexBoundary.enorm_fderiv_boundaryDist_ae_eq_one`, `ConvexBoundary.variationMeasure_boundaryDist_eq`, `ConvexBoundary.lintegral_eq_setLIntegral_boundary_innerParallelSet`, `ConvexBoundary.setIntegral_eq_intervalIntegral_frontier_innerParallelSet`.

**Sources**: [Pólya & Szegő 1951](https://doi.org/10.1515/9781400882663), *Isoperimetric Inequalities in Mathematical Physics*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*


### Lipschitz Graph Covers of Convex Boundaries

`PaperLib.Geometry.ConvexBoundary.LipschitzCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/LipschitzCover.lean) · 21 public theorems · 4 definitions · 1,020 lines

Every boundary point of an open convex set `Ω ⊆ EuclideanSpace ℝ (Fin (n + 1))` admits a unit outward supporting normal `ν`, so by pigeonhole on `∑ i, (ν i) ^ 2 = 1`, some axis `i` satisfies `|ν i| ≥ 1 / √(n + 1)`. Partitioning `frontier Ω` by axis and sign gives `2 * (n + 1)` closed steep domains `ConvexBoundary.lowerChartDomain Ω i L` and `ConvexBoundary.upperChartDomain Ω i L` over which the vertical graph functions from `ProjectionGraph` are `L`-Lipschitz and cover `frontier Ω` exactly whenever `L ≥ √n`.

**Main declarations**

- `ConvexBoundary.lowerChartDomain`, `ConvexBoundary.upperChartDomain`, `ConvexBoundary.lowerChartDomain_mono`, `ConvexBoundary.upperChartDomain_mono`, `ConvexBoundary.isClosed_lowerChartDomain`, `ConvexBoundary.isClosed_upperChartDomain`: steep-normal chart domains and closedness.
- `ConvexBoundary.lipschitzOnWith_toReal_lowerGraph_lowerChartDomain`, `ConvexBoundary.lipschitzOnWith_toReal_upperGraph_upperChartDomain`, `ConvexBoundary.frontier_eq_iUnion_lowerChart_union_upperChart`, `ConvexBoundary.exists_exact_lipschitzCover`: `L`-Lipschitz regularity and exact covering of `frontier Ω` for `L ≥ √n`.
- `ConvexBoundary.volume_lowerChartDomain_sdiff_interior_eq_zero`, `ConvexBoundary.volume_upperChartDomain_sdiff_interior_eq_zero`, `ConvexBoundary.exists_lipschitzCover_nonempty_interior`: `μHE[n]`-almost-everywhere cover by at most `2 * (n + 1)` nonempty-interior closed domains.
- `ConvexBoundary.unitBall_mem_lowerChartDomain_and_upperChartDomain`, `ConvexBoundary.lowerHalfSpace_chartDomains`: non-vacuity, non-membership, and omitted-chart witnesses in `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Polar Angle Lift and Supporting Half-Planes for Planar Convex Curves

`PaperLib.Geometry.ConvexBoundary.PlanarAngleLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/PlanarAngleLift.lean) · 6 public theorems · 3 definitions · 906 lines

Continuous polar angle lifting, winding number `±2π` monotonicity, and left supporting-half-plane characterization at points of differentiability for closed unit-speed boundaries of planar convex bodies (`Convex.PlanarConvexCurve`).

**Main declarations**

- `Convex.planarToComplex`, `Convex.planarToComplex_apply`, `Convex.norm_planarToComplex`, `Convex.planarToComplex_injective`: continuous `ℝ`-linear isometry `EuclideanSpace ℝ (Fin 2) →L[ℝ] ℂ`.
- `Convex.PlanarConvexCurve.norm_sub_interior_ge`: lower bound on boundary distance from an inscribed ball center.
- `Convex.PlanarConvexCurve.exists_monotone_angle_lift`: existence of a strictly monotone continuous polar angle lift around an interior point with total change `±2π`.
- `Convex.PlanarConvexCurve.supporting_halfplane_of_strictMonoOn`: supporting left half-plane at every differentiability point of a positively oriented planar convex boundary.

**Sources**: [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Bonnesen & Fenchel 1934](https://doi.org/10.1007/978-3-642-47404-0), *Theorie der Konvexen Körper*


### Planar Cauchy Width--Perimeter Bounds and Orientation-Preserving Rigid Boxing

`PaperLib.Geometry.ConvexBoundary.PlanarCauchyBoxing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/PlanarCauchyBoxing.lean) · 8 public theorems · 1 definitions · 532 lines

This module establishes planar width--perimeter and diameter--perimeter inequalities for convex bodies and bounded open convex sets in `EuclideanSpace ℝ (Fin 2)`, together with an orientation-preserving Euclidean rigid-motion boxing theorem:

1. **Planar Cauchy minimal-width bound** (`ConvexBody.pi_mul_minimalWidth_le_perimeter`): combining Cauchy's surface area formula (`ConvexBody.cauchySurfaceAreaFormula`) with planar projection--width duality (`ConvexBody.projArea_eq_innerWidth_planarRot90`), we prove `π * K.minimalWidth ≤ (TauCeti.perimeter volume ⊤ (K : Set _)).toReal` for every planar convex body `K` (including degenerate bodies with empty interior, for which `K.minimalWidth = 0`).
2. **Planar chord, directional-width, and diameter bounds** (`ConvexBody.two_mul_dist_le_perimeter`, `ConvexBody.two_mul_innerWidth_le_perimeter`, `ConvexBody.two_mul_diam_le_perimeter`, `ConvexBoundary.two_mul_diam_le_perimeter_of_isOpen`): for every planar convex body `K` with nonempty interior (and every bounded nonempty open convex set `Ω ⊆ ℝ²`), `2 * dist a b ≤ P(K).toReal`, `2 * K.innerWidth v ≤ P(K).toReal` (`‖v‖ = 1`), and `2 * Metric.diam Ω ≤ P(Ω).toReal`.
3. **Orientation-preserving rigid boxing** (`ConvexBoundary.exists_affineIsometry_boxing_perimeter_minimalWidth`): every bounded nonempty open convex set `Ω ⊆ EuclideanSpace ℝ (Fin 2)` can be mapped by an orientation-preserving affine isometry `x ↦ R x + c` (`LinearMap.det R.toLinearMap = 1`) into the centered box `[-diam(Ω)/2, diam(Ω)/2] × [-w_K/2, w_K/2] ⊆ [-P(Ω)/4, P(Ω)/4] × [-w_K/2, w_K/2]`.

**Main declarations**

- `ConvexBody.minimalWidth_le_innerWidth`: `K.minimalWidth ≤ K.innerWidth u` for unit `u`.
- `ConvexBody.pi_mul_minimalWidth_le_perimeter`: `π * K.minimalWidth ≤ P(K).toReal`.
- `ConvexBody.two_mul_dist_le_perimeter`, `ConvexBody.two_mul_innerWidth_le_perimeter`, `ConvexBody.two_mul_diam_le_perimeter`: planar chord, directional-width, and diameter bounds.
- `ConvexBoundary.two_mul_diam_le_perimeter_of_isOpen`, `ConvexBoundary.pi_mul_minimalWidth_closure_le_perimeter_of_isOpen`: open bounded convex corollaries.
- `ConvexBoundary.exists_affineIsometry_boxing_perimeter_minimalWidth`: orientation-preserving rigid boxing in `ℝ²`.

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Bonnesen & Fenchel 1934](https://doi.org/10.1007/978-3-642-47404-0), *Theorie der Konvexen Körper*; [Eggleston 1958](https://doi.org/10.1017/cbo9780511566172), *Convexity*


### Planar Convex Arc-Length Curves

`PaperLib.Geometry.ConvexBoundary.PlanarConvexCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/PlanarConvexCurve.lean) · 25 public theorems · 3 definitions · 473 lines

Closed unit-speed curves `Convex.PlanarConvexCurve D` in `EuclideanSpace ℝ (Fin 2)` parameterizing the topological boundary `frontier convexBody` of a full-dimensional compact convex body `convexBody ⊆ D` (`Convex.IsConvexBody convexBody`), together with regularity, domain monotonicity, explicit circle parameterizations `Convex.PlanarConvexCurve.circle`, and open-domain existence.

**Main declarations**

- `Convex.PlanarConvexCurve`: closed unit-speed planar boundary curves enclosing a full-dimensional convex body `Convex.IsConvexBody convexBody` inside `D`.
- `Convex.PlanarConvexCurve.isCompact_convexBody`, `Convex.PlanarConvexCurve.convex_convexBody`, `Convex.PlanarConvexCurve.nonempty_interior_convexBody`: convex-body projections.
- `Convex.PlanarConvexCurve.mapsTo`, `Convex.PlanarConvexCurve.lipschitzOnWith`, `Convex.PlanarConvexCurve.continuousOn`, `Convex.PlanarConvexCurve.eVariationOn_eq`, `Convex.PlanarConvexCurve.mono`: mapping, `1`-Lipschitz regularity, total variation, and domain monotonicity.
- `Convex.PlanarConvexCurve.circle`, `Convex.PlanarConvexCurve.circle_eDerivVariationOn_le`, `Convex.PlanarConvexCurve.circle_eDerivVariationOn_lt_top`, `Convex.PlanarConvexCurve.exists_of_isOpen`: unit-speed circles and open-domain existence.

**Sources**: [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Bonnesen & Fenchel 1934](https://doi.org/10.1007/978-3-642-47404-0), *Theorie der Konvexen Körper*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*


### Universal 2π Derivative Variation Bound for Planar Convex Curves

`PaperLib.Geometry.ConvexBoundary.PlanarTurnVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/PlanarTurnVariation.lean) · 3 public theorems · 3 definitions · 1,052 lines

Proof of the universal `2 * π` upper bound on the derivative total variation of any closed unit-speed planar convex curve `r : PlanarConvexCurve D` (`Analysis.eDerivVariationOn r.curve 0 r.T ≤ ENNReal.ofReal (2 * Real.pi)` and `Analysis.derivVariationOn r.curve 0 r.T ≤ 2 * Real.pi`).

**Main declarations**

- `Convex.PlanarConvexCurve.eDerivVariationOn_le_two_pi`: extended derivative total variation bound `Analysis.eDerivVariationOn r.curve 0 r.T ≤ ENNReal.ofReal (2 * Real.pi)`.
- `Convex.PlanarConvexCurve.eDerivVariationOn_lt_top`: finiteness of the extended derivative total variation along any planar convex curve.
- `Convex.PlanarConvexCurve.derivVariationOn_le_two_pi`: real-valued derivative total variation bound `Analysis.derivVariationOn r.curve 0 r.T ≤ 2 * Real.pi`.

**Sources**: [Milnor 1950](https://doi.org/10.2307/1969467), *On the Total Curvature of Knots*; [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Bonnesen & Fenchel 1934](https://doi.org/10.1007/978-3-642-47404-0), *Theorie der Konvexen Körper*


### Product Perimeter Formula, Orthogonal Ratio Additivity, and Convex Surface-Area Bounds

`PaperLib.Geometry.ConvexBoundary.ProductPerimeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/ProductPerimeter.lean) · 13 public theorems · 2 definitions · 1,263 lines

This module proves the exact De Giorgi perimeter formula for products of open finite-volume sets in Euclidean $L^2$ products `WithLp 2 (E₁ × E₂)`, deduces orthogonal subspace perimeter and surface-area-to-volume ratio additivity, establishes the linear-equivalence distortion bound for surface-area-to-volume ratios, and proves the inradius upper bound `P(K) / vol(K) ≤ dim E / R` for compact convex sets containing a ball of radius `R`.

**Main declarations**

- `MeasureTheory.perimeter_prod`: exact product perimeter formula `P(O × G) = P(O) * vol(G) + vol(O) * P(G)` for open finite-volume sets `O ⊆ E₁`, `G ⊆ E₂`.
- `MeasureTheory.perimeter_add_of_orthogonal`: orthogonal subspace decomposition of perimeter for open finite-volume subsets of `Vᗮ` and `V`.
- `MeasureTheory.volume_add_of_orthogonal`: volume factorization for orthogonal sums of subsets of `Vᗮ` and `V`.
- `Convex.perimeter_toReal_div_volumeReal_add_of_orthogonal` and `Convex.euclideanHausdorffMeasure_frontier_add_of_orthogonal`: exact additivity of the perimeter-to-volume and boundary-Hausdorff-to-volume ratios for orthogonal sums of convex bodies with nonempty interior.
- `MeasureTheory.perimeter_image_continuousLinearEquiv_mul_le`: perimeter distortion under any continuous linear equivalence `T : E₁ ≃L[ℝ] E₂`.
- `Convex.perimeter_toReal_div_volumeReal_linearEquiv_le` and `Convex.euclideanHausdorffMeasure_frontier_div_volumeReal_linearEquiv_le`: ratio distortion bounds under `T : E₁ ≃L[ℝ] E₂`.
- `Convex.perimeter_toReal_div_volumeReal_le_of_closedBall_subset` and `Convex.euclideanHausdorffMeasure_frontier_div_volumeReal_le_of_closedBall_subset`: inradius surface-area ratio bound `P(K) / vol(K) ≤ dim E / R`.
- `MeasureTheory.perimeter_prod_rectangle_witness` and `MeasureTheory.not_perimeter_prod_of_infinite_volume`: non-vacuity and sharpness witnesses.

**Sources**: [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*


### Vertical Projection Graph Decomposition of Open Convex Sets

`PaperLib.Geometry.ConvexBoundary.ProjectionGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/ProjectionGraph.lean) · 57 public theorems · 3 definitions · 1,056 lines

Given a normed real vector space `E` and a set `Ω ⊆ WithLp 2 (ℝ × E)`, the vertical fibers of `closure Ω` over each base point `x' : E` define extended-real lower and upper graph functions `ConvexBoundary.lowerGraph Ω : E → EReal` and `ConvexBoundary.upperGraph Ω : E → EReal`. This module develops the structural theory of these graph functions for open convex sets together with the coordinate-axis splitting linear isometry equivalence `ConvexBoundary.coordSplitEquiv` on `EuclideanSpace ℝ (Fin (n + 1))`:

- **Extended-real vertical graph functions**: `ConvexBoundary.lowerGraph` and `ConvexBoundary.upperGraph`, their order and domain characterizations, monotonicity, and membership of finite graph points in `closure Ω` and `frontier Ω`.
- **Finiteness dichotomy**: for convex `Ω`, `lowerGraph Ω` is either finite on the entire projected closure `K := WithLp.snd '' closure Ω` or identically `⊥` on `K` (`ConvexBoundary.lowerGraph_ne_bot_iff_forall`, `ConvexBoundary.lowerGraph_eq_bot_or_forall_ne_bot`), and dually for `upperGraph Ω` (`ConvexBoundary.upperGraph_ne_top_iff_forall`, `ConvexBoundary.upperGraph_eq_top_or_forall_ne_top`).
- **Repaired open-set graph characterization**: for open convex `Ω`, the projection of `Ω` equals the interior of the projection of `closure Ω` (`ConvexBoundary.snd_image_eq_interior_snd_image_closure`), and `p ∈ Ω ↔ p.snd ∈ WithLp.snd '' Ω ∧ lowerGraph Ω p.snd < p.fst ∧ p.fst < upperGraph Ω p.snd` (`ConvexBoundary.mem_iff_mem_snd_image_and_lowerGraph_lt_lt_upperGraph`).
- **Convexity and concavity**: whenever `lowerGraph Ω` (resp. `upperGraph Ω`) is finite on `K := WithLp.snd '' closure Ω`, its real part `fun x' ↦ (lowerGraph Ω x').toReal` is convex (resp. concave) on `K` (`ConvexBoundary.convexOn_toReal_lowerGraph`, `ConvexBoundary.concaveOn_toReal_upperGraph`).
- **Supporting-hyperplane finiteness and frontier membership**: in a real inner product space, a supporting half-space `∀ y ∈ Ω, ⟪y - x₀, ν⟫_ℝ ≤ 0` with `ν.fst < 0` (resp. `0 < ν.fst`) yields an explicit affine lower bound for `lowerGraph Ω` (resp. upper bound for `upperGraph Ω`), forces finiteness on `K`, identifies `lowerGraph Ω x₀.snd = x₀.fst` when `x₀ ∈ closure Ω`, and places every graph point over `K` in `frontier Ω` when `Ω` is open.
- **Coordinate-axis splitting**: `ConvexBoundary.coordSplitEquiv n i` isometrically splits `EuclideanSpace ℝ (Fin (n + 1))` into `WithLp 2 (ℝ × EuclideanSpace ℝ (Fin n))` by extracting coordinate `i` via `Fin.removeNth` and reinserting it via `Fin.insertNth`.
- **Non-vacuity and sharpness witnesses**: finite two-sided graphs for the open unit ball in `EuclideanSpace ℝ (Fin 2)`, one-sided infinite lower graph for an open lower half-space, and the open-square counterexample certifying the `P(Ω)` versus `P(closure Ω)` repair.

**Main declarations**

- `ConvexBoundary.lowerGraph`, `ConvexBoundary.upperGraph`, `ConvexBoundary.lowerGraph_def`, `ConvexBoundary.upperGraph_def`, `ConvexBoundary.lowerGraph_ne_top_of_mem_snd_closure`, `ConvexBoundary.upperGraph_ne_bot_of_mem_snd_closure`: extended-real vertical graph functions.
- `ConvexBoundary.lowerGraph_ne_bot_iff_forall`, `ConvexBoundary.upperGraph_ne_top_iff_forall`, `ConvexBoundary.lowerGraph_eq_bot_or_forall_ne_bot`, `ConvexBoundary.upperGraph_eq_top_or_forall_ne_top`: finiteness dichotomy on `WithLp.snd '' closure Ω`.
- `ConvexBoundary.snd_image_eq_interior_snd_image_closure`, `ConvexBoundary.mem_iff_mem_snd_image_and_lowerGraph_lt_lt_upperGraph`: repaired open-set graph characterization.
- `ConvexBoundary.convexOn_toReal_lowerGraph`, `ConvexBoundary.concaveOn_toReal_upperGraph`: convexity of the real lower graph and concavity of the real upper graph on `WithLp.snd '' closure Ω`.
- `ConvexBoundary.lowerGraph_ge_of_inner_le`, `ConvexBoundary.lowerGraph_ne_bot_of_inner_le`, `ConvexBoundary.lowerGraph_eq_of_mem_closure_of_inner_le`, `ConvexBoundary.toLp_toReal_lowerGraph_mem_frontier_of_inner_le`, `ConvexBoundary.upperGraph_le_of_inner_le`, `ConvexBoundary.upperGraph_ne_top_of_inner_le`, `ConvexBoundary.upperGraph_eq_of_mem_closure_of_inner_le`, `ConvexBoundary.toLp_toReal_upperGraph_mem_frontier_of_inner_le`: supporting-hyperplane finiteness and frontier membership criteria.
- `ConvexBoundary.coordSplitEquiv`, `ConvexBoundary.coordSplitEquiv_apply_fst`, `ConvexBoundary.coordSplitEquiv_apply_snd`, `ConvexBoundary.coordSplitEquiv_symm_toLp`: coordinate-axis splitting linear isometry equivalence.
- `ConvexBoundary.unitBall_lowerGraph_zero`, `ConvexBoundary.lowerHalfSpace_lowerGraph_and_upperGraph`, `ConvexBoundary.openSquare_mem_closure_projection_not_mem`: non-vacuity and sharpness witnesses.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*


### Weighted Power-of-Norm Integrals on Boundaries of Open Convex Sets

`PaperLib.Geometry.ConvexBoundary.WeightedBoundaryIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/WeightedBoundaryIntegral.lean) · 22 public theorems · 2 definitions · 766 lines

This module establishes global weighted power-of-norm boundary integral estimates for arbitrary open convex sets `Ω ⊆ EuclideanSpace ℝ (Fin (n + 1))` with respect to `n`-dimensional Euclidean Hausdorff measure `μHE[n]`.

**Main declarations**

- `ConvexBoundary.symm_coordSplitEquiv_normalGraphEmbedding`, `ConvexBoundary.symm_coordSplitEquiv_image_normalGraphEmbedding`, `ConvexBoundary.symm_coordSplitEquiv_image_normalGraphEmbedding_subset_range`, `ConvexBoundary.setLIntegral_le_sum_of_subset_iUnion_union`, `ConvexBoundary.setLIntegral_ofReal_norm_rpow_eq_setLIntegral_norm_rpow`: chart–graph bridge, finite-cover `lintegral` bound, and `ofReal` power equivalence.
- `ConvexBoundary.weightedBoundaryConstant`, `ConvexBoundary.weightedBoundaryConstant_def`, `ConvexBoundary.weightedBoundaryConstant_pos`, `ConvexBoundary.weightedBoundaryConstant_lt_top`, `ConvexBoundary.setLIntegral_norm_rpow_frontier_subset_le_const`, `ConvexBoundary.setLIntegral_norm_rpow_frontier_subset_le`, `ConvexBoundary.setLIntegral_ofReal_norm_rpow_frontier_subset_le`: universal weighted boundary integral inequality for `0 ≤ β < n`.
- `ConvexBoundary.exteriorBoundaryConstant`, `ConvexBoundary.exteriorBoundaryConstant_def`, `ConvexBoundary.exteriorBoundaryConstant_pos`, `ConvexBoundary.exteriorBoundaryConstant_lt_top`, `ConvexBoundary.setLIntegral_norm_rpow_frontier_sdiff_ball_le_const`, `ConvexBoundary.setLIntegral_norm_rpow_frontier_sdiff_ball_le`, `ConvexBoundary.setLIntegral_ofReal_norm_rpow_frontier_sdiff_ball_le`: exterior ball-complement weighted integral bound for `n < β`.
- `ConvexBoundary.setLIntegral_norm_rpow_frontier_inter_ball_le`, `ConvexBoundary.setLIntegral_ofReal_norm_rpow_frontier_inter_ball_le`: interior unit-ball weighted integral bound for `β < n`.
- `ConvexBoundary.halfSpace_weighted_boundary_integral_witness`, `ConvexBoundary.unitBall_weighted_boundary_integral_witness`, `ConvexBoundary.halfSpace_weighted_boundary_integral_critical_eq_top`: non-vacuity and critical-exponent sharpness witnesses.

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


### Weighted Power-of-Norm Integrals on Euclidean Spaces and Lipschitz Graphs

`PaperLib.Geometry.ConvexBoundary.WeightedGraphIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ConvexBoundary/WeightedGraphIntegral.lean) · 23 public theorems · 2 definitions · 1,101 lines

This module provides reusable Layer 3 weighted integral estimates for negative powers `‖x‖ ^ (-β)` with respect to Lebesgue measure on `EuclideanSpace ℝ (Fin n)` and `n`-dimensional Euclidean Hausdorff measure `μHE[n]` on Lipschitz coordinate graphs in `EuclideanSpace ℝ (Fin (n + 1))`.

**Main declarations**

- `ConvexBoundary.setLIntegral_norm_rpow_le`: sharp Hardy–Littlewood rearrangement bound on `EuclideanSpace ℝ (Fin n)` for `0 ≤ β < n`.
- `ConvexBoundary.graphMap`, `ConvexBoundary.graphMap_def`, `ConvexBoundary.graphMap_injective`, `ConvexBoundary.norm_le_norm_graphMap`, `ConvexBoundary.lipschitzWith_graphMap`, `ConvexBoundary.volume_preimage_le_hausdorffMeasure_graphMap`, `ConvexBoundary.hausdorffMeasure_graphMap_image_le`: coordinate graph map API and Hausdorff measure bounds.
- `ConvexBoundary.setLIntegral_norm_rpow_le_graphMap_pullback`, `ConvexBoundary.setLIntegral_norm_rpow_le_of_subset_range_graphMap`: layer-cake pullback and single Lipschitz graph weighted integral bound for `0 ≤ β < n`.
- `ConvexBoundary.exteriorGraphConstant`, `ConvexBoundary.exteriorGraphConstant_def`, `ConvexBoundary.exteriorGraphConstant_lt_top`, `ConvexBoundary.exteriorGraphConstant_pos`, `ConvexBoundary.setLIntegral_norm_rpow_range_graphMap_sdiff_ball_le`: exterior ball-complement weighted integral bound for `n < β`.
- `ConvexBoundary.flatLine_graphMap_weighted_integral_witness`, `ConvexBoundary.setLIntegral_norm_rpow_neg_dim_ball_eq_top`, `ConvexBoundary.setLIntegral_norm_rpow_neg_dim_range_graphMap_zero_sdiff_ball_eq_top`: non-vacuity and critical-exponent sharpness witnesses.

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


