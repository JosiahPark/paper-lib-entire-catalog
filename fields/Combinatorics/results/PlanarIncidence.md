# Planar Incidence

Area `PaperLib.Combinatorics.PlanarIncidence` of DeepMind's PaperLib: 25 modules, 626 public theorems, 150 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicCurveIncidence` | 33 | Point–Curve Incidences on Algebraic Plane Curves |
| `Beck` | 9 | Beck's Theorem in the Euclidean Plane |
| `BeckExt` | 23 | Low-Multiplicity Pairs, Affine Subspace Transport, and Beck's Planar Theorem |
| `CircleConfiguration` | 21 | Planar Unit-Circle Parametrization and Equally Spaced Circle Configurations |
| `ConvexCurveTranslates` | 28 | Incidence Bounds for Translates of Strictly Convex Planar Curves |
| `ConvexTranslate` | 33 | Convex-Curve Translate Incidences and the Elekes–Nathanson–Ruzsa Theorem |
| `CurveIncidence` | 17 | Planar Point–Curve Incidences and 1-Intersecting Curve Families |
| `DiracMotzkin` | 49 | Projective-to-Euclidean Realization, Beck's Weak Dirac Theorem, and the Dirac Conjectures |
| `DisjointSegmentsBound` | 1 | Three Pairwise Disjoint Edges in Straight-Line Drawings |
| `DotProductBounds` | 12 | Szemerédi–Trotter Supporting-Line Bounds and the Distinct Dot Products Conjecture |
| `DotProductSet` | 59 | Dot-Product Sets, Supporting Lines, and Supporting Circles |
| `GeometricCrossingPillars` | 11 | Straight-Line Crossing and Disjointness Theorems in the Euclidean Plane |
| `GeometricDrawing` | 49 | Straight-Line Graph Drawings, Segment Crossings, and Canonical Realizations |
| `GridIncidence` | 36 | Extremal Grid Configurations for Planar Point–Line Incidences |
| `MobiusIncidence` | 31 | Möbius Transformation Incidences and Dyadic Weight-Lifting |
| `PolygonalWinding` | 9 | Polygonal Winding Numbers and Edge-Midpoint Jordan Separation |
| `QuasiPlanarArrangement` | 33 | Planar Subdivision Graph of Quasi-Planar Straight-Line Drawings |
| `QuasiPlanarDischarging` | 2 | Linear Edge Bound for Quasi-Planar Straight-Line Drawings |
| `RadialConfiguration` | 14 | Radial Geometric Progressions and Line–Circle Dot-Product Bounds |
| `RichLines` | 33 | Spanned Lines, Point Pencils, and Rich Lines in the Euclidean Plane |
| `SpannedLines` | 84 | Spanned Lines, Incident-Line Numbers, and Ordinary Points in Affine Spaces |
| `StraightLineEuler` | 1 | Euler's Formula for Straight-Line Planar Rotation Schemes |
| `StraightLineRotation` | 6 | Straight-Line Planar Drawings and Geometric Counterclockwise Rotation Schemes |
| `SzemerediTrotter` | 22 | Szemerédi–Trotter Planar Point–Line Incidence Theorem |
| `WeightedIncidence` | 10 | Abstract Dyadic Weight-Lifting for Finite Incidences |

### Point–Curve Incidences on Algebraic Plane Curves

`PaperLib.Combinatorics.PlanarIncidence.AlgebraicCurveIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/AlgebraicCurveIncidence.lean) · 33 public theorems · 4 definitions · 1,377 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

Develops the combinatorial and algebro-geometric framework for incidences between finite point sets and finite families of affine algebraic plane curves of bounded degree, establishing unconditional Bézout, Kővári–Sós–Turán, Elekes, and Pach–Sharir real plane-curve bounds under standard Lean axioms alongside the published Sheffer–Szabó–Zahl complex plane-curve pillar and their heavy/light and real-point reductions to general (possibly reducible) plane curves.

**Megatheorems (literature results taken as axioms)**

- `sheffer_szabo_zahl_complex_irr_curve_incidences` — Sheffer–Szabó–Zahl complex algebraic plane-curve incidence theorem [Sheffer, Szabó & Zahl 2018; Tóth 2015]

**Main declarations**

- **Bipartite incidence and plane-curve carriers**: `PlanarIncidence.curveIncidences`, `PlanarIncidence.curveIncidences_def`, `PlanarIncidence.curveIncidences_empty_left`, `PlanarIncidence.curveIncidences_empty_right`, `PlanarIncidence.curveIncidences_singleton_left`, `PlanarIncidence.curveIncidences_singleton_right`, `PlanarIncidence.curveIncidences_eq_sum_points`, `PlanarIncidence.curveIncidences_eq_sum_curves`, `PlanarIncidence.curveIncidences_mono`, `PlanarIncidence.curveIncidences_union_left_le`, `PlanarIncidence.curveIncidences_union_right_le`, `PlanarIncidence.curveIncidences_le_card_mul_card`, `PlanarIncidence.HasCompleteBipartiteIncidences`, `PlanarIncidence.hasCompleteBipartiteIncidences_def`, `PlanarIncidence.hasCompleteBipartiteIncidences_iff`, `PlanarIncidence.HasCompleteBipartiteIncidences.mono`, `PlanarIncidence.HasCompleteBipartiteIncidences.mono_params`, `PlanarIncidence.IsIrreduciblePlaneCurveDegLe`, `PlanarIncidence.isIrreduciblePlaneCurveDegLe_def`, `PlanarIncidence.isIrreduciblePlaneCurveDegLe_iff`, `PlanarIncidence.IsIrreduciblePlaneCurveDegLe.mono_deg`, `PlanarIncidence.IsPlaneCurveDegLe`, `PlanarIncidence.isPlaneCurveDegLe_def`, `PlanarIncidence.isPlaneCurveDegLe_iff`, `PlanarIncidence.IsPlaneCurveDegLe.mono_deg`, `PlanarIncidence.IsIrreduciblePlaneCurveDegLe.isPlaneCurveDegLe`.
- **Unmarked theorems under standard Lean axioms**: `PlanarIncidence.not_isPlaneCurveDegLe_zero`, `PlanarIncidence.curveIncidences_eq_zero_of_deg_zero`, `PlanarIncidence.curveIncidences_le_card_curves_of_le_one`, `PlanarIncidence.not_hasCompleteBipartiteIncidences_of_irreducible_curves`, `PlanarIncidence.curveIncidences_le_kovari_sos_turan`, `PlanarIncidence.exists_reducible_deg_two_quadratic_incidences_without_K2M_free`, `PlanarIncidence.exists_elekes_line_incidences_lower_bound`, `PlanarIncidence.pach_sharir_real_irr_curve_incidences`, `PlanarIncidence.pach_sharir_real_curve_incidences`, `PlanarIncidence.pach_sharir_real_pts_complex_curve_incidences`.
- **Published external incidence pillar (`megatheorem`)**: `PlanarIncidence.sheffer_szabo_zahl_complex_irr_curve_incidences`.
- **General complex plane-curve corollary (`@[megatheorem_corollary]`)**: `PlanarIncidence.sheffer_szabo_zahl_complex_curve_incidences`.

**Literature-linked results**

- *theorem, exact match* — Unconditionally proves the Pach–Sharir point–curve incidence bound for finite point sets and irreducible real algebraic plane curves of bounded degree without complete bipartite incidence configurations under standard Lean axioms. (1 declaration; Pach & Sharir 1998; Székely 1997)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. States the Sheffer–Szabó–Zahl point–curve incidence bound for finite point sets and irreducible complex algebraic plane curves of bounded degree without complete bipartite incidence configurations. (1 declaration; Sheffer, Szabó & Zahl 2018; Tóth 2015)
- *theorem, close match* — Proves Bézout and Kővári–Sós–Turán incidence bounds together with reducible-curve and real-point corollaries of the Pach–Sharir and Sheffer–Szabó–Zahl theorems. (32 declarations; Pach & Sharir 1998; Sheffer, Szabó & Zahl 2018; Tóth 2015; Elekes 1997)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Pach & Sharir 1998](https://doi.org/10.1017/s0963548397003192), *On the Number of Incidences Between Points and Curves*; [Sheffer, Szabó & Zahl 2018](https://doi.org/10.1007/s00493-016-3441-7), *Point-Curve Incidences in the Complex Plane*; [Elekes 1997](https://doi.org/10.4064/aa-81-4-365-367), *On the number of sums and products*; [Székely 1997](https://doi.org/10.1017/s0963548397002976), *Crossing Numbers and Hard Erdős Problems in Discrete Geometry*; [Tóth 2015](https://doi.org/10.1007/s00493-014-2686-2), *The Szemerédi-Trotter theorem in the complex plane*


### Beck's Theorem in the Euclidean Plane

`PaperLib.Combinatorics.PlanarIncidence.Beck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/Beck.lean) · 9 public theorems · 4 definitions · 547 lines

Proves both the bipartite Beck theorem (for point pencils `AffineSubspace.planarPencilLines` and division-guarded non-vertical slopes) and Beck's two-extremes dichotomy theorem for finite point sets in `EuclideanSpace ℝ (Fin 2)` under standard Lean axioms, building on the Szemerédi–Trotter $t$-rich lines upper bound `AffineSubspace.card_planarRichPairLines_le`, together with parabola non-vacuity and collinear sharpness witnesses.

**Main declarations**

- **Explicit Beck constants**: `AffineSubspace.bipartiteBeckConst`, `AffineSubspace.bipartiteBeckConst_def`, `AffineSubspace.bipartiteBeckConst_pos`, `AffineSubspace.beckConst`, `AffineSubspace.beckConst_def`, `AffineSubspace.beckConst_pos`.
- **Bipartite Beck theorems**: `AffineSubspace.exists_card_planarPencilLines_ge_bipartiteBeck`, `AffineSubspace.exists_card_slopes_ge_bipartiteBeck`.
- **Beck's two-extremes dichotomy**: `AffineSubspace.exists_line_or_planarPencilLines_ge_beck`.
- **Non-vacuity and sharpness witnesses**: `AffineSubspace.exists_parabola_bipartiteBeck_witness`, `AffineSubspace.exists_collinear_counterexample_bipartiteBeck`.

**Literature-linked results**

- *theorem, exact match* — Proves bipartite Beck lower bounds on point pencils and slopes and Beck's two-extremes collinear-subset versus spanned-lines dichotomy theorem. (9 declarations; Beck 1983; Szemerédi & Trotter 1983)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Beck 1983](https://doi.org/10.1007/bf02579184), *On the lattice property of the plane and some problems of Dirac, Motzkin and Erdős in combinatorial geometry*; [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*


### Low-Multiplicity Pairs, Affine Subspace Transport, and Beck's Planar Theorem

`PaperLib.Combinatorics.PlanarIncidence.BeckExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/BeckExt.lean) · 23 public theorems · 4 definitions · 789 lines

Develops the combinatorics of low-multiplicity point pairs (`AffineSubspace.lowMultiplicityLinePairs`) and affine-equivalence pushforward of affine subspaces (`AffineSubspace.mapEquiv`), and proves Beck's planar theorem (both the pair-counting dichotomy and the two-extremes theorem) under standard Lean axioms from `AffineSubspace.pointLineIncidences_le_szemerediTrotter`.

**Main declarations**

- **Low-multiplicity point pairs and pair double counting**: `AffineSubspace.lowMultiplicityLinePairs`, `AffineSubspace.lowMultiplicityLinePairs_def`, `AffineSubspace.lowMultiplicityLinePairs_empty`, `AffineSubspace.lowMultiplicityLinePairs_singleton`, `AffineSubspace.lowMultiplicityLinePairs_zero`, `AffineSubspace.lowMultiplicityLinePairs_mono_left`, `AffineSubspace.lowMultiplicityLinePairs_le_card_mul_pred`, `AffineSubspace.lowMultiplicityLinePairs_eq_sum_filter`, `AffineSubspace.lowMultiplicityLinePairs_le_card_mul_sq`.
- **Affine-equivalence transport**: `AffineSubspace.mapEquiv`, `AffineSubspace.mapEquiv_apply`, `AffineSubspace.mapEquiv_symm`, `AffineSubspace.mapEquiv_refl`, `AffineSubspace.mapEquiv_trans`, `AffineSubspace.finrank_direction_map_toAffineMap`, `AffineSubspace.finrank_direction_mapEquiv`, `AffineSubspace.pointLineIncidences_map`, `AffineSubspace.pointLineIncidences_map_singleton`, `AffineSubspace.lowMultiplicityLinePairs_map`.
- **Beck's planar theorem (under standard Lean axioms)**: `AffineSubspace.exists_const_beck_pair_dichotomy`, `AffineSubspace.exists_const_beck_two_extremes`, `AffineSubspace.exists_const_beck_two_extremes_euclidean`, `AffineSubspace.exists_const_beck_two_extremes_prod`.
- **Non-vacuity and sharpness witnesses**: `AffineSubspace.exists_lowMultiplicityLinePairs_triangle_witness`, `AffineSubspace.exists_collinear_beck_sharpness_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves pair double-counting identities, affine invariance, and Beck's pair-counting and spanned-line dichotomy theorems from the Szemerédi–Trotter bound. (23 declarations; Beck 1983; Szemerédi & Trotter 1983)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Beck 1983](https://doi.org/10.1007/bf02579184), *On the lattice property of the plane and some problems of Dirac, Motzkin and Erdős in combinatorial geometry*; [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*


### Planar Unit-Circle Parametrization and Equally Spaced Circle Configurations

`PaperLib.Combinatorics.PlanarIncidence.CircleConfiguration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/CircleConfiguration.lean) · 21 public theorems · 5 definitions · 636 lines

Defines unit-circle angle vectors `unitCircleVec` and orthogonal actions in `EuclideanSpace ℝ (Fin 2)` together with equally spaced circle configurations `IsEquallySpacedOnOriginCircle`, proving the linear dot-product lower bound `|C| ≤ 2 |D(C)|` on origin-centered planar circles and the exact formula `|D(C)| = ⌊|C| / 2⌋ + 1` for equally spaced configurations. All results are proved under standard Lean axioms.

**Main declarations**

- **Unit circle and planar orthogonal maps**: `PlanarDotProducts.unitCircleVec`, `PlanarDotProducts.unitCircleVec_def`, `PlanarDotProducts.unitCircleVec_apply_zero`, `PlanarDotProducts.unitCircleVec_apply_one`, `PlanarDotProducts.norm_unitCircleVec`, `PlanarDotProducts.unitCircleVec_ne_zero`, `PlanarDotProducts.inner_unitCircleVec`, `PlanarDotProducts.unitCircleVec_add_two_pi`, `PlanarDotProducts.unitCircleVec_add_pi`, `PlanarDotProducts.exists_unitCircleVec_eq_of_norm_eq_one`, `PlanarDotProducts.exists_linearIsometryEquiv_map_eq_e0`, `PlanarDotProducts.linearIsometryEquiv_unitCircleVec`.
- **Equally spaced circle configurations and circle bounds**: `PlanarDotProducts.IsEquallySpacedOnOriginCircle`, `PlanarDotProducts.isEquallySpacedOnOriginCircle_def`, `PlanarDotProducts.isEquallySpacedOnOriginCircle_iff`, `PlanarDotProducts.isEquallySpacedOnOriginCircle_empty`, `PlanarDotProducts.isEquallySpacedOnOriginCircle_singleton`, `PlanarDotProducts.card_supportingCircles_le_one_of_isEquallySpacedOnOriginCircle`, `PlanarDotProducts.IsEquallySpacedOnOriginCircle.image_linearIsometryEquiv`, `PlanarDotProducts.IsEquallySpacedOnOriginCircle.image_smul`, `PlanarDotProducts.card_le_two_mul_card_dotProductSet_of_subset_sphere`, `PlanarDotProducts.card_dotProductSet_of_isEquallySpacedOnOriginCircle`, `PlanarDotProducts.isEquallySpacedOnOriginCircle_unitSquare_witness`.

**Literature-linked results**

- *theorem, close match* — Proves linear lower bounds on dot-product sets along origin-centered circles and exact dot-product counts for equally spaced circle configurations. (21 declarations; Hanson, Roche-Newton & Senger 2023; Pach & Sharir 1998)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Hanson, Roche-Newton & Senger 2023](https://doi.org/10.1112/jlms.12728), *Convexity, superquadratic growth, and dot products*; [Pach & Sharir 1998](https://doi.org/10.1017/s0963548397003192), *On the Number of Incidences Between Points and Curves*


### Incidence Bounds for Translates of Strictly Convex Planar Curves

`PaperLib.Combinatorics.PlanarIncidence.ConvexCurveTranslates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/ConvexCurveTranslates.lean) · 28 public theorems · 13 definitions · 1,151 lines

Establishes the single-intersection theorem and Szemerédi–Trotter-type planar incidence and rich-point bounds for translates of strictly convex graphs $y = f(x)$ in `EuclideanSpace ℝ (Fin 2)` under standard Lean axioms via Székely's Crossing Lemma argument built on `SimpleGraph.ncard_edgeSet_pow_three_le_pairCrossingNumber`.

**Main declarations**

- **Planar graph curves and strictly convex chord uniqueness**: `EuclideanSpace.planarGraphCurve`, `EuclideanSpace.planarGraphCurve_def`, `EuclideanSpace.planarGraphCurve_apply_zero`, `EuclideanSpace.planarGraphCurve_apply_one`, `EuclideanSpace.planarGraphCurve_injective`, `EuclideanSpace.continuous_planarGraphCurve`, `EuclideanSpace.planarGraphCurve_sub_eq_iff`.
- **Curve translates and single-intersection property**: `EuclideanSpace.IsOnCurveTranslate`, `EuclideanSpace.isOnCurveTranslate_def`, `EuclideanSpace.isOnCurveTranslate_iff`, `EuclideanSpace.isOnCurveTranslate_iff_exists`, `EuclideanSpace.eq_of_isOnCurveTranslate_of_ne`.
- **Curve-translate incidences, multiplicity, rich points, and combinatorial API**: `EuclideanSpace.curveTranslateIncidences`, `EuclideanSpace.curveTranslateIncidences_def`, `EuclideanSpace.curveTranslateMultiplicity`, `EuclideanSpace.curveTranslateMultiplicity_def`, `EuclideanSpace.richCurveTranslatePoints`, `EuclideanSpace.richCurveTranslatePoints_def`, `EuclideanSpace.mem_richCurveTranslatePoints_iff`, `EuclideanSpace.curveTranslateIncidences_empty_left`, `EuclideanSpace.curveTranslateIncidences_empty_right`, `EuclideanSpace.curveTranslateIncidences_singleton_left`, `EuclideanSpace.curveTranslateIncidences_singleton_right`, `EuclideanSpace.curveTranslateIncidences_eq_sum_points`, `EuclideanSpace.curveTranslateIncidences_eq_sum_curves`, `EuclideanSpace.curveTranslateIncidences_mono`, `EuclideanSpace.curveTranslateIncidences_union_left_le`, `EuclideanSpace.curveTranslateIncidences_union_right_le`, `EuclideanSpace.curveTranslateIncidences_le_card_mul_card`.
- **Székely curve-translate incidence theorem and rich-point bound**: `EuclideanSpace.curveTranslateIncidences_le`, `EuclideanSpace.card_richPoints_curveTranslate_le`.
- **Non-vacuity and sharpness witnesses**: `EuclideanSpace.exists_curveTranslateIncidences_parabola_witness`, `EuclideanSpace.exists_not_strictConvexOn_two_intersections`.

**Literature-linked results**

- *theorem, close match* — Proves single-intersection rigidity for distinct translates of strictly convex graphs and Szemerédi–Trotter incidence and rich-point bounds via Székely's Crossing Lemma. (28 declarations; Pach & Sharir 1998; Székely 1997; Elekes, Nathanson & Ruzsa 2000)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Pach & Sharir 1998](https://doi.org/10.1017/s0963548397003192), *On the Number of Incidences Between Points and Curves*; [Székely 1997](https://doi.org/10.1017/s0963548397002976), *Crossing Numbers and Hard Erdős Problems in Discrete Geometry*; [Elekes, Nathanson & Ruzsa 2000](https://doi.org/10.1006/jnth.1999.2386), *Convexity and Sumsets*


### Convex-Curve Translate Incidences and the Elekes–Nathanson–Ruzsa Theorem

`PaperLib.Combinatorics.PlanarIncidence.ConvexTranslate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/ConvexTranslate.lean) · 33 public theorems · 10 definitions · 1,198 lines

Develops the planar point–curve incidence theory for translates $\ell_{a, b} = \{(x, y) \in \mathbb{R}^2 : y = f(x + a) - b\}$ of globally strictly convex functions $f : \mathbb{R} \to \mathbb{R}$ (`StrictConvexOn ℝ Set.univ f`) in Lean with standard axioms. Via Székely's topological Crossing Lemma method on consecutive graph-arc drawings in `ℂ`, we prove the Szemerédi–Trotter incidence bound for translates of strictly convex curves and deduce the Elekes–Nathanson–Ruzsa (1999/2000) lower bounds on $|A + B|$, $|A - B|$, $|A + A|$, and $|A - A|$ for additively convex finite sets $A \subseteq \mathbb{R}$.

**Main declarations**

- **Convex translate curves and strict-convexity rigidity (`namespace Real`)**: `Real.convexTranslateCurve`, `Real.convexTranslateCurve_def`, `Real.mem_convexTranslateCurve_iff`, `Real.continuous_of_strictConvexOn`, `Real.strictMono_sub_of_strictConvexOn`, `Real.eq_of_mem_convexTranslateCurve`, `Real.convexTranslateCurve_injective`.
- **Set-incidence and convex-translate incidence APIs (`namespace Finset`)**: `Finset.setIncidences`, `Finset.setIncidences_def`, `Finset.setIncidences_empty_left`, `Finset.setIncidences_empty_right`, `Finset.setIncidences_singleton_left`, `Finset.setIncidences_singleton_right`, `Finset.setIncidences_eq_sum_sets`, `Finset.setIncidences_eq_sum_points`, `Finset.setIncidences_mono`, `Finset.setIncidences_union_left_le`, `Finset.setIncidences_union_right_le`, `Finset.setIncidences_le_card_mul_card`, `Finset.convexTranslateIncidences`, `Finset.convexTranslateIncidences_def`, `Finset.convexTranslateIncidences_empty_left`, `Finset.convexTranslateIncidences_empty_right`, `Finset.convexTranslateIncidences_eq_sum_params`, `Finset.convexTranslateIncidences_eq_sum_points`, `Finset.convexTranslateIncidences_mono`, `Finset.convexTranslateIncidences_le_card_mul_card`, `Finset.convexTranslateIncidences_eq_setIncidences_image`.
- **Szemerédi–Trotter bounds for convex curve translates (`namespace Finset`)**: `Finset.setIncidences_le_szemerediTrotter_of_strictConvexOn`, `Finset.convexTranslateIncidences_le_szemerediTrotter`.
- **Elekes–Nathanson–Ruzsa convex sumset and difference-set bounds (`namespace Finset`)**: `Finset.IsAddConvex.mul_rpow_half_le_card_add`, `Finset.IsAddConvex.mul_rpow_half_le_card_sub`, `Finset.IsAddConvex.mul_rpow_three_halves_le_card_sub`, `Finset.IsAddConvex.mul_rpow_three_halves_le_card_add`.
- **Non-vacuity and strict-convexity sharpness witnesses (`namespace Finset`)**: `Finset.exists_convexTranslateIncidences_witness`, `Finset.exists_convexOn_counterexample_without_strictConvexOn`.

**Literature-linked results**

- *theorem, exact match* — Proves Szemerédi–Trotter incidence bounds for translates of strictly convex curves and deduces the Elekes–Nathanson–Ruzsa sumset and difference-set lower bounds. (33 declarations; Elekes, Nathanson & Ruzsa 2000; Székely 1997; Elekes 1997)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Elekes, Nathanson & Ruzsa 2000](https://doi.org/10.1006/jnth.1999.2386), *Convexity and Sumsets*; [Székely 1997](https://doi.org/10.1017/s0963548397002976), *Crossing Numbers and Hard Erdős Problems in Discrete Geometry*; [Elekes 1997](https://doi.org/10.4064/aa-81-4-365-367), *On the number of sums and products*


### Planar Point–Curve Incidences and 1-Intersecting Curve Families

`PaperLib.Combinatorics.PlanarIncidence.CurveIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/CurveIncidence.lean) · 17 public theorems · 8 definitions · 1,011 lines

Establishes the planar point–curve incidence counter `ContinuousMap.pointCurveIncidences` on `(ℝ × ℝ) × C(ℝ, ℝ)` and proves the Szemerédi–Trotter incidence theorem for 1-intersecting families of continuous function graphs under standard Lean axioms via Székely's Crossing Lemma argument built on `SimpleGraph.ncard_edgeSet_pow_three_le_pairCrossingNumber`. Also establishes one-intersection criteria for translates of strictly convex functions and their order-isomorphic inverses.

**Main declarations**

- **Point–curve incidence counting API**: `ContinuousMap.pointCurveIncidences`, `ContinuousMap.pointCurveIncidences_def`, `ContinuousMap.pointCurveIncidences_empty_left`, `ContinuousMap.pointCurveIncidences_empty_right`, `ContinuousMap.pointCurveIncidences_singleton_left`, `ContinuousMap.pointCurveIncidences_singleton_right`, `ContinuousMap.pointCurveIncidences_eq_sum_curves`, `ContinuousMap.pointCurveIncidences_eq_sum_points`, `ContinuousMap.pointCurveIncidences_mono`, `ContinuousMap.pointCurveIncidences_le_card_mul_card`.
- **1-intersecting curve Szemerédi–Trotter theorem and witnesses (under standard Lean axioms)**: `ContinuousMap.pointCurveIncidences_le_szemerediTrotter`, `ContinuousMap.exists_pointCurveIncidences_witness`, `ContinuousMap.exists_curve_counterexample_without_subsingleton`.
- **Strict convexity and 1-intersecting curve families**: `StrictConvexOn.strictMono_sub_translate`, `StrictConvexOn.subsingleton_eq_translate`, `StrictConvexOn.strictConcaveOn_orderIso_symm`, `StrictConvexOn.strictAnti_orderIso_symm_sub`, `StrictConvexOn.subsingleton_add_orderIso_symm_eq`.

**Literature-linked results**

- *theorem, exact match* — Proves the Szemerédi–Trotter incidence bound for 1-intersecting families of continuous function graphs via Székely's Crossing Lemma method. (17 declarations; Székely 1997; Pach & Sharir 1998)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Székely 1997](https://doi.org/10.1017/s0963548397002976), *Crossing Numbers and Hard Erdős Problems in Discrete Geometry*; [Pach & Sharir 1998](https://doi.org/10.1017/s0963548397003192), *On the Number of Incidences Between Points and Curves*


### Projective-to-Euclidean Realization, Beck's Weak Dirac Theorem, and the Dirac Conjectures

`PaperLib.Combinatorics.PlanarIncidence.DiracMotzkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/DiracMotzkin.lean) · 49 public theorems · 10 definitions · 1,259 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops projective point–line incidence infrastructure, proves the projective-to-Euclidean realization lemma for finite arrangements in the real projective plane, establishes Beck's Weak Dirac theorem under standard Lean axioms from the Szemerédi–Trotter point–line incidence bound, and formulates the open Strong Dirac and Klee–Wagon conjectures together with their small-cardinality base cases, two-dimensional real affine invariance, linear lower-bound implications, and collinear sharpness witnesses.

**Main declarations**

- **Projective lines and spanned-line degrees** (`namespace Projectivization`): `Projectivization.Subspace.IsProjLine`, `Projectivization.Subspace.isProjLine_iff_finrank_submodule_eq_two`, `Projectivization.Subspace.IsProjLine.eq_of_mem`, `Projectivization.Subspace.IsProjLine.eq_span_pair`, `Projectivization.spannedProjLines`, `Projectivization.mem_spannedProjLines_iff_ncard`, `Projectivization.projIncidentSpannedLines`, `Projectivization.projIncidentLineCount`, `Projectivization.projMaxIncidentLines`.
- **Euclidean plane chart embedding and projective-to-Euclidean realization**: `Projectivization.euclideanPlaneChartEmbedding`, `Projectivization.isCollinear_image_euclideanPlaneChartEmbedding_iff`, `Projectivization.euclideanPlaneChartEmbedding_mem_span_pair_iff`, `Projectivization.exists_euclideanPlane_realization`.
- **Beck's Weak Dirac theorem** (`namespace AffineSubspace`): `AffineSubspace.exists_two_pow_neg_34_mul_card_le_incidentLineCount`, `AffineSubspace.exists_const_mul_card_le_incidentLineCount`, `AffineSubspace.exists_two_pow_neg_34_mul_card_le_incidentLineCount_of_finrank_two`.
- **Strong Dirac and Klee–Wagon open conjectures, base cases, invariance, and sharpness**: `AffineSubspace.StrongDiracConjecture`, `AffineSubspace.KleeWagonConjecture`, `AffineSubspace.exists_isOrdinaryPoint_of_card_le_four`, `AffineSubspace.ceil_card_div_three_le_maxIncidentLines_of_card_le_six`, `AffineSubspace.strongDiracConjecture_of_finrank_two_iff`, `AffineSubspace.kleeWagonConjecture_of_finrank_two_iff`, `AffineSubspace.inv_four_mul_ceil_add_one_mul_card_le_incidentLineCount`, `AffineSubspace.exists_const_mul_card_le_of_strongDiracConjecture`, `AffineSubspace.one_third_mul_card_le_of_kleeWagonConjecture`, `AffineSubspace.exists_collinear_card_eq_maxIncidentLines_eq_one`, `AffineSubspace.exists_collinear_lt_const_mul_card`, `AffineSubspace.exists_collinear_maxIncidentLines_lt_ceil_div_three`, `AffineSubspace.exists_collinear_maxIncidentLines_lt_ceil_div_two`.

**Literature-linked results**

- *conjecture, exact match* — Formulates the open Strong Dirac Conjecture asserting an universal additive-constant bound below half the point count for the maximum spanned-line incidence degree of any finite non-collinear planar point set. (1 declaration; Brass, Moser & Pach 2005; Beck 1983; Green & Tao 2013)
- *conjecture, exact match* — Formulates the open Klee–Wagon Conjecture asserting that every finite non-collinear planar point set contains a point incident with at least one third of the point count in spanned lines. (1 declaration; Klee & Wagon 1991; Brass, Moser & Pach 2005; Beck 1983)
- *theorem, close match* — Proves projective-to-Euclidean finite arrangement realization, Beck's Weak Dirac linear incident-line theorem, and base-case and affine-invariance properties of the Dirac and Klee–Wagon conjectures. (49 declarations; Beck 1983; Green & Tao 2013; Szemerédi & Trotter 1983)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Beck 1983](https://doi.org/10.1007/bf02579184), *On the lattice property of the plane and some problems of Dirac, Motzkin and Erdős in combinatorial geometry*; [Green & Tao 2013](https://doi.org/10.1007/s00454-013-9518-9), *On Sets Defining Few Ordinary Lines*; [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Klee & Wagon 1991](https://doi.org/10.1090/dol/011), *Old and New Unsolved Problems in Plane Geometry and Number Theory*


### Three Pairwise Disjoint Edges in Straight-Line Drawings

`PaperLib.Combinatorics.PlanarIncidence.DisjointSegmentsBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/DisjointSegmentsBound.lean) · 1 public theorems · 6 definitions · 564 lines

Proves the Goddard–Katchalski–Kleitman (1996) extremal threshold under standard Lean axioms: every straight-line drawing in general position of a finite simple graph with at least `3 * |V| + 1` edges contains three pairwise disconnected edges (equivalently, three pairwise disjoint closed edge segments).

**Main declarations**

- `SimpleGraph.exists_three_pairwise_edgesDisconnected_of_three_mul_add_one`: any general-position straight-line drawing of a finite graph `G` with `3 * Fintype.card V + 1 ≤ G.edgeSet.ncard` contains three pairwise `EdgesDisconnected` edges.

**Literature-linked results**

- *theorem, exact match* — Proves the Goddard–Katchalski–Kleitman theorem that every general-position straight-line drawing with at least 3|V| + 1 edges contains three pairwise disjoint edges. (1 declaration; Goddard, Katchalski & Kleitman 1996)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Goddard, Katchalski & Kleitman 1996](https://doi.org/10.1006/eujc.1996.0032), *Forcing Disjoint Segments in the Plane*


### Szemerédi–Trotter Supporting-Line Bounds and the Distinct Dot Products Conjecture

`PaperLib.Combinatorics.PlanarIncidence.DotProductBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/DotProductBounds.lean) · 12 public theorems · 3 definitions · 697 lines

Flags: states conjecture(s)

Proves the Hanson–Roche-Newton–Senger supporting-line bound (`exists_card_image_inner_ge_hanson` and `mul_card_supportingLines_le_sq_card_dotProductSet`) from the Szemerédi–Trotter point–line incidence theorem, derives the elementary `|P| ≤ 2 |D(P)|^2` and two-thirds-exponent `Ω(|P|^(2/3))` lower bounds, states `DistinctDotProductsConjecture` together with its uniform linear equivalence and small-set bounds, and provides non-vacuity and hypothesis-sharpness counterexamples. All results are proved under standard Lean axioms.

**Main declarations**

- **Hanson–Roche-Newton–Senger Lemma 3.1**: `PlanarDotProducts.exists_card_image_inner_ge_hanson`, `PlanarDotProducts.mul_card_supportingLines_le_sq_card_dotProductSet`.
- **Polynomial lower bounds and small-set bounds**: `PlanarDotProducts.card_le_two_mul_sq_card_dotProductSet`, `PlanarDotProducts.card_dotProductSet_ge_two_thirds`, `PlanarDotProducts.card_dotProductSet_ge_half_of_card_le_four`.
- **Distinct Dot Products Conjecture**: `PlanarDotProducts.DistinctDotProductsConjecture`, `PlanarDotProducts.distinctDotProductsConjecture_def`, `PlanarDotProducts.distinctDotProductsConjecture_iff`, `PlanarDotProducts.distinctDotProductsConjecture_iff_exists_pos`, `PlanarDotProducts.distinctDotProductsConjecture_iff_uniform`.
- **Non-vacuity and sharpness counterexamples**: `PlanarDotProducts.exists_hanson_dotProduct_witness`, `PlanarDotProducts.exists_counterexample_line_bound_finrank_two`, `PlanarDotProducts.exists_counterexample_geomProg_neg_one`.

**Literature-linked results**

- *conjecture, exact match* — Formulates the open Distinct Dot Products Conjecture in the Euclidean plane asserting a linear lower bound on the number of distinct pairwise inner products determined by n planar points. (1 declaration; Hanson, Roche-Newton & Senger 2023; Szemerédi & Trotter 1983)
- *theorem, exact match* — Proves the Hanson–Roche-Newton–Senger supporting-line inequality from Szemerédi–Trotter, two-thirds-exponent planar dot-product lower bounds, and equivalences for the Distinct Dot Products Conjecture. (12 declarations; Hanson, Roche-Newton & Senger 2023; Szemerédi & Trotter 1983)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Hanson, Roche-Newton & Senger 2023](https://doi.org/10.1112/jlms.12728), *Convexity, superquadratic growth, and dot products*; [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*


### Dot-Product Sets, Supporting Lines, and Supporting Circles

`PaperLib.Combinatorics.PlanarIncidence.DotProductSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/DotProductSet.lean) · 59 public theorems · 6 definitions · 697 lines

Core definitions, combinatorial APIs, orthogonal and scaling symmetry invariances, pigeonhole averaging bounds, and concrete planar benchmarks for pairwise inner-product sets, origin-centered supporting lines, and origin-centered supporting circles in real inner product spaces. All results are proved under standard Lean axioms.

**Main declarations**

- **Dot-product sets**: `PlanarDotProducts.dotProductSet`, `PlanarDotProducts.dotProductSet_def`, `PlanarDotProducts.mem_dotProductSet_iff`, `PlanarDotProducts.inner_mem_dotProductSet`, `PlanarDotProducts.norm_sq_mem_dotProductSet`, `PlanarDotProducts.dotProductSet_empty`, `PlanarDotProducts.dotProductSet_singleton`, `PlanarDotProducts.dotProductSet_eq_empty_iff`, `PlanarDotProducts.dotProductSet_nonempty_iff`, `PlanarDotProducts.dotProductSet_mono`, `PlanarDotProducts.card_dotProductSet_le_sq`, `PlanarDotProducts.card_image_inner_le_card_dotProductSet`, `PlanarDotProducts.dotProductSet_image_linearIsometryEquiv`, `PlanarDotProducts.card_dotProductSet_image_linearIsometryEquiv`, `PlanarDotProducts.dotProductSet_image_smul`, `PlanarDotProducts.card_dotProductSet_image_smul`, `PlanarDotProducts.dotProductSet_image_neg`.
- **Supporting lines**: `PlanarDotProducts.supportingLines`, `PlanarDotProducts.supportingLines_def`, `PlanarDotProducts.mem_supportingLines_iff`, `PlanarDotProducts.mem_supportingLines_of_mem_ne_zero`, `PlanarDotProducts.supportingLines_empty`, `PlanarDotProducts.supportingLines_singleton_zero`, `PlanarDotProducts.supportingLines_singleton_of_ne_zero`, `PlanarDotProducts.supportingLines_mono`, `PlanarDotProducts.finrank_eq_one_of_mem_supportingLines`, `PlanarDotProducts.supportingLines_nonempty_iff`, `PlanarDotProducts.one_le_card_supportingLines_of_two_le_card`, `PlanarDotProducts.card_supportingLines_le_card_filter`, `PlanarDotProducts.card_supportingLines_le_card`, `PlanarDotProducts.exists_popular_supportingLine`, `PlanarDotProducts.exists_popular_supportingLine_of_two_le_card`, `PlanarDotProducts.exists_popular_supportingLine_card`, `PlanarDotProducts.supportingLines_image_linearIsometryEquiv`, `PlanarDotProducts.card_supportingLines_image_linearIsometryEquiv`, `PlanarDotProducts.supportingLines_image_smul`, `PlanarDotProducts.card_supportingLines_image_smul`.
- **Supporting radii and circles**: `PlanarDotProducts.supportingRadii`, `PlanarDotProducts.supportingRadii_def`, `PlanarDotProducts.mem_supportingRadii_iff`, `PlanarDotProducts.supportingRadii_empty`, `PlanarDotProducts.supportingRadii_singleton`, `PlanarDotProducts.supportingRadii_mono`, `PlanarDotProducts.nonneg_of_mem_supportingRadii`, `PlanarDotProducts.card_supportingRadii_le_card`, `PlanarDotProducts.supportingCircles`, `PlanarDotProducts.supportingCircles_def`, `PlanarDotProducts.mem_supportingCircles_iff`, `PlanarDotProducts.supportingCircles_empty`, `PlanarDotProducts.supportingCircles_singleton`, `PlanarDotProducts.supportingCircles_mono`, `PlanarDotProducts.sphere_zero_eq_iff_of_nonneg`, `PlanarDotProducts.supportingCircles_eq_image_supportingRadii`, `PlanarDotProducts.card_supportingCircles_eq_card_supportingRadii`, `PlanarDotProducts.card_supportingCircles_le_card`, `PlanarDotProducts.card_supportingRadii_le_card_dotProductSet`, `PlanarDotProducts.card_supportingCircles_le_card_dotProductSet`, `PlanarDotProducts.exists_popular_supportingCircle`, `PlanarDotProducts.supportingRadii_image_linearIsometryEquiv`, `PlanarDotProducts.supportingCircles_image_linearIsometryEquiv`, `PlanarDotProducts.supportingRadii_image_smul`, `PlanarDotProducts.card_supportingCircles_image_smul`.
- **Planar benchmark witness**: `PlanarDotProducts.exists_supportingLines_supportingCircles_witness`.

**Literature-linked results**

- *theorem, close match* — Proves orthogonal and scaling symmetries, pigeonhole averaging inequalities, and planar benchmark formulas for dot-product sets and supporting lines/circles. (59 declarations; Hanson, Roche-Newton & Senger 2023; Szemerédi & Trotter 1983)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Hanson, Roche-Newton & Senger 2023](https://doi.org/10.1112/jlms.12728), *Convexity, superquadratic growth, and dot products*; [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*


### Straight-Line Crossing and Disjointness Theorems in the Euclidean Plane

`PaperLib.Combinatorics.PlanarIncidence.GeometricCrossingPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/GeometricCrossingPillars.lean) · 11 public theorems · 0 definitions · 536 lines

Unconditional theorems under standard Lean axioms for dense straight-line drawings in `EuclideanSpace ℝ (Fin 2)`, together with sorted-configuration consequences for convex parabola and two-parallel-line bipartite drawings, and base-case and sharpness witnesses.

**Main declarations**

- **Geometric crossing and disjointness theorems**:
- `SimpleGraph.aapps_three_pairwise_crossing`: Agarwal–Aronov–Pach–Pollack–Sharir (1997), *Combinatorica* 17(1):1–9, Theorem 1.1: any straight-line drawing of a nonempty finite graph with at least `c * |V|` edges (`c > 0` an absolute constant; proved here with `c = 11`) contains three pairwise crossing edges.
- `SimpleGraph.gkk_three_pairwise_disconnected`: Goddard–Katchalski–Kleitman (1996), *Eur. J. Comb.* 17(4):391–395, Theorem 1: any straight-line drawing of a finite graph with at least `3 * |V| + 1` edges contains three pairwise disconnected (closed-segment-disjoint) edges.
- **Sorted drawing corollaries**:
- `SimpleGraph.exists_three_pairwise_interleaving_parabola`: three pairwise interleaving chords `f u₁ < f u₂ < f u₃ < f v₁ < f v₂ < f v₃` in any parabola drawing with `c * |V|` edges.
- `SimpleGraph.exists_three_monotone_edges_twoLine`: three order-preserving edges `f u₁ < f u₂ < f u₃` and `f v₁ < f v₂ < f v₃` in any two-line bipartite drawing with at least `3 * |V| + 1` edges.
- `SimpleGraph.exists_three_antimonotone_edges_twoLine`: three order-reversing edges `f u₁ < f u₂ < f u₃` and `f v₃ < f v₂ < f v₁` in any two-line bipartite drawing with at least `c * |V|` edges.
- **Base cases and sharpness witnesses**:
- `SimpleGraph.eight_le_card_of_three_mul_card_add_one_le_ncard_edgeSet`: any simple graph with at least `3 * |V| + 1` edges has at least `8` vertices.
- `SimpleGraph.exists_completeGraph_fin6_three_pairwise_edgesCross`: `K_6` parabola witness with three pairwise crossing edges.
- `SimpleGraph.exists_completeGraph_fin8_three_pairwise_edgesDisconnected`: `K_8` parabola witness with `28 ≥ 3 * 8 + 1` edges and three pairwise disconnected edges.
- `SimpleGraph.not_aapps_without_nonempty`: sharpness refuting `aapps_three_pairwise_crossing` in every universe `u` if `[Nonempty V]` is omitted.
- `SimpleGraph.not_edgesDisconnected_three_of_constant_completeGraph_fin8`: sharpness refuting `gkk_three_pairwise_disconnected` when general-position `IsGeneralPositionDrawing` is dropped.
- `SimpleGraph.not_edgesCross_and_not_edgesDisconnected_three_of_completeBipartiteGraph_fin2`: straight-line drawings of `K_{2, m}` (`2 * (n - 2)` edges) avoiding both three pairwise crossing edges and three pairwise disconnected edges.

**Literature-linked results**

- *theorem, exact match* — Proves the Agarwal–Aronov–Pach–Pollack–Sharir linear threshold for three pairwise crossing edges, the Goddard–Katchalski–Kleitman threshold for three pairwise disjoint edges, and convex/parallel-line consequences. (11 declarations; Agarwal, Aronov, Pach et al. 1997; Goddard, Katchalski & Kleitman 1996)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Agarwal, Aronov, Pach et al. 1997](https://doi.org/10.1007/bf01196127), *Quasi-planar graphs have a linear number of edges*; [Goddard, Katchalski & Kleitman 1996](https://doi.org/10.1006/eujc.1996.0032), *Forcing Disjoint Segments in the Plane*


### Straight-Line Graph Drawings, Segment Crossings, and Canonical Realizations

`PaperLib.Combinatorics.PlanarIncidence.GeometricDrawing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/GeometricDrawing.lean) · 49 public theorems · 6 definitions · 768 lines

General-position straight-line drawings of undirected simple graphs in `EuclideanSpace ℝ (Fin 2)` under standard Lean axioms, with open-segment edge crossings, closed-segment edge disjointness, convex parabola drawings, two-parallel-lines bipartite drawings, and concrete witnesses.

**Main declarations**

- **Straight-line drawings**: `SimpleGraph.IsGeneralPositionDrawing` (`_def`, `_iff`, `.injective_vertex`, `.notMem_affineSpan`, `.mono`, `.comap`, `.induce`, `.comap_copy`).
- **Crossings & disjointness**: `SimpleGraph.EdgesCross` (`_def`, `_iff`, `.symm`, `.ne`, `.mem_left`, `.mem_right`, `edgesCross_mk_iff`, `IsGeneralPositionDrawing.disjoint_of_edgesCross`, `IsGeneralPositionDrawing.edgesCross_mk_iff`, `IsGeneralPositionDrawing.edgesCross_mk_iff_segment_inter`) and `SimpleGraph.EdgesDisconnected` (`_def`, `_iff`, `.symm`, `.ne`, `.mem_left`, `.mem_right`, `.disjoint_endpoints`, `.not_edgesCross`, `IsGeneralPositionDrawing.edgesDisconnected_mk_iff_disjoint_segment`).
- **Parabola drawings**: `SimpleGraph.parabolaPoint` (`_def`, `_apply_zero`, `_apply_one`, `_injective`), `SimpleGraph.notMem_affineSpan_parabolaPoint`, `SimpleGraph.isGeneralPositionDrawing_parabolaPoint`, `SimpleGraph.edgesCross_parabolaPoint_iff`, `SimpleGraph.edgesDisconnected_parabolaPoint_iff`.
- **Two-line bipartite drawings**: `SimpleGraph.parallelLinePoint` (`_def`, `_apply_zero`, `_apply_one`), `SimpleGraph.twoLinePlacement` (`_def`, `_apply_of_mem`, `_apply_of_notMem`), `SimpleGraph.isGeneralPositionDrawing_twoLinePlacement`, `SimpleGraph.edgesCross_twoLinePlacement_iff`, `SimpleGraph.edgesDisconnected_twoLinePlacement_iff`.
- **Witnesses**: `SimpleGraph.isGeneralPositionDrawing_completeGraph_fin4_parabola`, `SimpleGraph.exists_completeGraph_fin4_parabola_witness`, `SimpleGraph.isGeneralPositionDrawing_completeBipartiteGraph_fin2_twoLine`, `SimpleGraph.exists_completeBipartiteGraph_fin2_twoLine_witness`, `SimpleGraph.exists_collinear_incident_edgesCross`.

**Literature-linked results**

- *theorem, close match* — Proves general-position invariance, algebraic segment-crossing criteria, convex parabola interleaving equivalences, and two-parallel-line crossing/disjointness characterizations. (49 declarations; Agarwal, Aronov, Pach et al. 1997; Goddard, Katchalski & Kleitman 1996; Pach & Tóth 1997)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Agarwal, Aronov, Pach et al. 1997](https://doi.org/10.1007/bf01196127), *Quasi-planar graphs have a linear number of edges*; [Goddard, Katchalski & Kleitman 1996](https://doi.org/10.1006/eujc.1996.0032), *Forcing Disjoint Segments in the Plane*; [Pach & Tóth 1997](https://doi.org/10.1007/bf01215922), *Graphs drawn with few crossings per edge*


### Extremal Grid Configurations for Planar Point–Line Incidences

`PaperLib.Combinatorics.PlanarIncidence.GridIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/GridIncidence.lean) · 36 public theorems · 7 definitions · 697 lines

This module constructs explicit integer-grid point–line configurations in `EuclideanSpace ℝ (Fin 2)` using `AffineSubspace.innerEqLine` and proves the exact grid incidence formula together with the sharpness of the `4 / 3` exponent in the Szemerédi–Trotter point–line incidence theorem under standard Lean axioms.

**Main declarations**

- **Planar integer-grid point and line constructors**:
- `AffineSubspace.gridPoint`, `AffineSubspace.gridPoint_def`, `AffineSubspace.gridPoint_apply_zero`, `AffineSubspace.gridPoint_apply_one`, `AffineSubspace.gridPoint_injective`, `AffineSubspace.gridPoint_eq_iff`: canonical planar integer lattice point `(x, y) ∈ EuclideanSpace ℝ (Fin 2)`.
- `AffineSubspace.gridNormal`, `AffineSubspace.gridNormal_def`, `AffineSubspace.gridNormal_apply_zero`, `AffineSubspace.gridNormal_apply_one`, `AffineSubspace.gridNormal_ne_zero`: slope normal `(-a, 1) ∈ EuclideanSpace ℝ (Fin 2)`.
- `AffineSubspace.gridLine`, `AffineSubspace.gridLine_def`, `AffineSubspace.mem_gridLine_iff`, `AffineSubspace.gridPoint_mem_gridLine_iff`, `AffineSubspace.gridLine_nonempty`, `AffineSubspace.finrank_direction_gridLine`, `AffineSubspace.gridLine_injective`, `AffineSubspace.gridLine_eq_iff`: canonical slope–intercept affine line `{(u, v) | v - a u = b}` as an `AffineSubspace.innerEqLine`.
- `AffineSubspace.rectGridPoints`, `AffineSubspace.rectGridPoints_def`, `AffineSubspace.mem_rectGridPoints_iff`, `AffineSubspace.card_rectGridPoints`, `AffineSubspace.rectGridPoints_zero_left`, `AffineSubspace.rectGridPoints_zero_right`: finite rectangular point grid `{0, …, A - 1} × {0, …, 2 A B - 1}` of cardinality `2 A² B`.
- `AffineSubspace.slopeGridLines`, `AffineSubspace.slopeGridLines_def`, `AffineSubspace.mem_slopeGridLines_iff`, `AffineSubspace.card_slopeGridLines`, `AffineSubspace.finrank_direction_of_mem_slopeGridLines`, `AffineSubspace.slopeGridLines_zero_left`, `AffineSubspace.slopeGridLines_zero_right`: finite slope–intercept line family of `1`-dimensional affine lines with slopes `{0, …, B - 1}` and intercepts `{0, …, A B - 1}` of cardinality `A B²`.
- **Exact grid incidence formula**:
- `AffineSubspace.filter_mem_gridLine_rectGridPoints`, `AffineSubspace.card_filter_mem_gridLine_rectGridPoints`, `AffineSubspace.pointLineIncidences_rectGridPoints_slopeGridLines`, `AffineSubspace.pointLineIncidences_rectGridPoints_slopeGridLines_diag`: exact per-line intersection set of size `A` and exact total incidence count `I(P_{A, B}, L_{A, B}) = A² B²` (in particular `I(P_{A, A}, L_{A, A}) = A⁴` with `#P_{A, A} = 2 A³` and `#L_{A, A} = A³`).
- **Sharpness of the Szemerédi–Trotter `4 / 3` exponent and concrete witnesses**:
- `AffineSubspace.exists_szemerediTrotter_extremal_eq`, `AffineSubspace.exists_szemerediTrotter_extremal`: for every `m ≥ 1`, explicit `P` and `L` of `1`-dimensional affine lines in `EuclideanSpace ℝ (Fin 2)` with `#P = m`, `#L = m` (hence `#P ≤ m` and `#L ≤ m`), and `I(P, L) ≥ (1 / 8) * m ^ (4 / 3 : ℝ)`.
- `AffineSubspace.pointLineIncidences_rectGridPoints_two_two`, `AffineSubspace.pointLineIncidences_rectGridPoints_two_one`, `AffineSubspace.exists_rectGrid_pointLineIncidences_witness`: concrete finite grid witnesses.

**Literature-linked results**

- *theorem, close match* — Proves exact grid point–line incidence formulas and establishes asymptotic sharpness of the 4/3 exponent in the Szemerédi–Trotter theorem. (36 declarations; Szemerédi & Trotter 1983; Elekes 1997)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*; [Elekes 1997](https://doi.org/10.4064/aa-81-4-365-367), *On the number of sums and products*


### Möbius Transformation Incidences and Dyadic Weight-Lifting

`PaperLib.Combinatorics.PlanarIncidence.MobiusIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/MobiusIncidence.lean) · 31 public theorems · 5 definitions · 1,251 lines

This module develops the finite incidence theory of real Möbius transformations $y = (u_1 x + u_2) / (x + u_3)$ on product grids $X \times X \subseteq \mathbb{R}^2$, including $K_{2,3}$-free curve-pair rigidity, the unconditional Kővári–Sós–Turán bound, the canonical Sharir–Solomon incidence predicate, and Mudgal's unconditional (under standard Lean axioms) dyadic weight-lifting lemma.

**Main declarations**

- **Möbius transformation incidence API**: `Real.IsNondegenMobius`, `Real.isNondegenMobius_iff`, `Real.IsMobiusIncident`, `Real.isMobiusIncident_iff`, `Real.isMobiusIncident_iff_div`, `Finset.mobiusIncidences`, `Finset.mobiusIncidences_def`, `Finset.mobiusIncidences_empty_left`, `Finset.mobiusIncidences_empty_right`, `Finset.mobiusIncidences_mono`, `Finset.mobiusIncidences_eq_sum_curves`, `Finset.mobiusIncidences_eq_sum_points`, `Finset.mobiusIncidences_union_right_le`, `Finset.mobiusIncidences_le_card_mul_card`, `Finset.weightedMobiusIncidences`, `Finset.weightedMobiusIncidences_def`, `Finset.weightedMobiusIncidences_eq_sum_points`, `Finset.weightedMobiusIncidences_const_one`, `Finset.weightedMobiusIncidences_mono`, `Finset.weightedMobiusIncidences_union_right_le`, `Finset.weightedMobiusIncidences_empty_left`, `Finset.weightedMobiusIncidences_empty_right`.
- **$K_{2,3}$-free rigidity and Kővári–Sós–Turán bound**: `Finset.card_filter_mobiusIncident_pair_le_two`, `Finset.mobiusIncidences_le_kst`.
- **Canonical Sharir–Solomon predicate and witnesses**: `Finset.MobiusIncidenceBound`, `Finset.mobiusIncidenceBound_def`, `Finset.mobiusIncidenceBound_iff`, `Finset.MobiusIncidenceBound.pos`, `Finset.MobiusIncidenceBound.bound`, `Finset.MobiusIncidenceBound.mono`, `Finset.exists_mobiusIncidences_witness`, `Finset.not_mobiusIncidenceBound_of_le`, `Finset.exists_mobiusIncident_pair_three_without_nondegen`, `Finset.not_forall_mobiusIncidenceBound_without_nondegen`.
- **Mudgal dyadic weight-lifting and weighted Sharir–Solomon bound**: `Finset.sum_dyadicShell_rpow_le`, `Finset.weightedMobiusIncidences_le_of_mobiusIncidenceBound`.

**Literature-linked results**

- *theorem, close match* — Proves three-point rigidity (K2,3-freeness) of distinct real Möbius curves, unconditional Kővári–Sós–Turán incidence bounds, and dyadic weight-lifting for Möbius incidences. (31 declarations; Pach & Sharir 1998; Elekes 1997; Szemerédi & Trotter 1983)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Pach & Sharir 1998](https://doi.org/10.1017/s0963548397003192), *On the Number of Incidences Between Points and Curves*; [Elekes 1997](https://doi.org/10.4064/aa-81-4-365-367), *On the number of sums and products*; [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*


### Polygonal Winding Numbers and Edge-Midpoint Jordan Separation

`PaperLib.Combinatorics.PlanarIncidence.PolygonalWinding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/PolygonalWinding.lean) · 9 public theorems · 2 definitions · 514 lines

Flags: 1 formalization caveat

This module defines the locus of a closed polygonal curve in `ℂ` and its polygonal winding number (as a sum of signed turning angles), establishes that the winding number is a locally constant integer multiple of `2π` on the complement of the polygon, and proves an elementary edge-midpoint Jordan separation theorem showing that points on opposite sides of any simple edge have distinct winding numbers. All results are proved under standard Lean axioms.

**Main definitions**

- `Complex.polygonLocus`: the union of the closed line segments joining consecutive vertices of a closed polygon `w : Fin n → ℂ`.
- `Complex.polygonalWinding`: the sum of `Complex.arg ((w (i + 1) - z) / (w i - z))` over all edges `i : Fin n`.

**Main results**

- `Complex.div_sub_mem_slitPlane_of_notMem_segment`: for `z` outside the segment `[a, b]`, the quotient `(b - z) / (a - z)` lies in `Complex.slitPlane`.
- `Complex.exists_int_mul_two_pi_eq_polygonalWinding`: outside `polygonLocus w`, the polygonal winding number is an integer multiple of `2 * Real.pi`.
- `Complex.continuousOn_polygonalWinding`: `polygonalWinding w` is continuous on the complement of `polygonLocus w`.
- `Complex.polygonalWinding_eq_of_path`: `polygonalWinding w` is invariant along paths in the complement of `polygonLocus w`.
- `Complex.exists_pos_polygonalWinding_ne_across_edge`: points sufficiently close to the midpoint of an edge missed by all other edges, displaced along the two opposite unit normals, lie outside `polygonLocus w` and have distinct polygonal winding numbers.

**Literature-linked results**

- *theorem, close match* — Proves local constancy as integer multiples of 2*pi off the polygon locus and edge-midpoint winding-number separation across simple polygon edges. (9 declarations; Tutte 1963; Agarwal, Aronov, Pach et al. 1997)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Agarwal, Aronov, Pach et al. 1997](https://doi.org/10.1007/bf01196127), *Quasi-planar graphs have a linear number of edges*


### Planar Subdivision Graph of Quasi-Planar Straight-Line Drawings

`PaperLib.Combinatorics.PlanarIncidence.QuasiPlanarArrangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/QuasiPlanarArrangement.lean) · 33 public theorems · 11 definitions · 1,196 lines

Given a general-position straight-line drawing `ν : V → EuclideanSpace ℝ (Fin 2)` of a simple graph `G` with no three pairwise crossing edges, subdividing each edge at its crossing points yields a planar straight-line arrangement graph `SimpleGraph.arrangementGraph G ν` on `SimpleGraph.arrangementVertexSet G ν ⊆ ℂ`, developed completely under standard Lean axioms.

**Main declarations**

- `planarToComplex`, `crossingPointSet`, `arrangementVertexSet`, `edgeSubdivPoints`, `arrangementGraph` (with `_def` and `_iff` APIs).
- `unique_crossing_of_edgesCross`, `exists_unique_pair_of_mem_crossingPointSet`, `arrangementGraph_unique_parentEdge`.
- `finite_crossingPointSet`, `finite_arrangementVertexSet`, `disjoint_range_crossingPointSet`, `ncard_arrangementVertexSet`, `ncard_edgeSet_arrangementGraph`.
- `arrangementGraph_vertex_notMem_openSegment`, `arrangementGraph_disjoint_openSegment`.
- `arrangementGraph_ncard_neighborSet_original`, `arrangementGraph_degree_original`, `arrangementGraph_crossing_neighbors`, `arrangementGraph_ncard_neighborSet_crossing`, `not_arrangementGraph_crossing_triangle`.

**Literature-linked results**

- *theorem, close match* — Proves crossing uniqueness, vertex-edge count identities, and straight-line planarity of the subdivided arrangement graph of a geometric drawing. (33 declarations; Agarwal, Aronov, Pach et al. 1997; Pach & Tóth 1997)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Agarwal, Aronov, Pach et al. 1997](https://doi.org/10.1007/bf01196127), *Quasi-planar graphs have a linear number of edges*; [Pach & Tóth 1997](https://doi.org/10.1007/bf01215922), *Graphs drawn with few crossings per edge*


### Linear Edge Bound for Quasi-Planar Straight-Line Drawings

`PaperLib.Combinatorics.PlanarIncidence.QuasiPlanarDischarging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/QuasiPlanarDischarging.lean) · 2 public theorems · 12 definitions · 1,196 lines

This module proves under standard Lean axioms that any general-position straight-line drawing of a finite simple graph with no three pairwise crossing edges has at most `10 * |V|` edges, and consequently any drawing with at least `11 * |V|` edges on a nonempty vertex set contains three pairwise crossing edges (the Agarwal–Aronov–Pach–Pollack–Sharir linear threshold).

**Main declarations**

- `SimpleGraph.ncard_edgeSet_le_ten_mul_card_of_no_three_edgesCross`: a finite simple graph with a general-position straight-line drawing having no three pairwise crossing edges satisfies `G.edgeSet.ncard ≤ 10 * Fintype.card V`.
- `SimpleGraph.exists_three_pairwise_edgesCross_of_eleven_mul`: a finite simple graph on a nonempty vertex set with a general-position straight-line drawing and at least `11 * |V|` edges contains three pairwise crossing edges.

**Literature-linked results**

- *theorem, exact match* — Proves via planar arrangement Euler counting and quadrilateral-tunnel discharging that every 3-quasi-planar straight-line drawing has at most 10|V| edges. (2 declarations; Agarwal, Aronov, Pach et al. 1997)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Pach & Agarwal 1995](https://doi.org/10.1002/9781118033203), *Combinatorial Geometry*; [Agarwal, Aronov, Pach et al. 1997](https://doi.org/10.1007/bf01196127), *Quasi-planar graphs have a linear number of edges*


### Radial Geometric Progressions and Line–Circle Dot-Product Bounds

`PaperLib.Combinatorics.PlanarIncidence.RadialConfiguration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/RadialConfiguration.lean) · 14 public theorems · 2 definitions · 380 lines

Defines geometric progressions along origin lines `IsGeomProgOnOriginLine` in real inner product spaces, proves the linear lower bound `|L| ≤ |D(L)|` on `1`-dimensional subspaces and the exact formula `|D(L)| = 2 |L| - 1` for radial geometric progressions of ratio `r ∉ {0, 1, -1}`, and establishes the radial line–circle intersection bounds `|P ∩ ℓ| ≤ 2 |supportingCircles P|` and `|P| ≤ 2 |supportingLines P| |supportingCircles P|`. All results are proved under standard Lean axioms.

**Main declarations**

- **Radial geometric progressions**: `PlanarDotProducts.IsGeomProgOnOriginLine`, `PlanarDotProducts.isGeomProgOnOriginLine_def`, `PlanarDotProducts.isGeomProgOnOriginLine_iff`, `PlanarDotProducts.isGeomProgOnOriginLine_empty`, `PlanarDotProducts.isGeomProgOnOriginLine_singleton`, `PlanarDotProducts.card_supportingLines_le_one_of_isGeomProgOnOriginLine`, `PlanarDotProducts.IsGeomProgOnOriginLine.image_linearIsometryEquiv`, `PlanarDotProducts.IsGeomProgOnOriginLine.image_smul`.
- **Line dot-product bounds and radial line–circle intersections**: `PlanarDotProducts.card_image_inner_eq_card_of_subset_line`, `PlanarDotProducts.card_le_card_dotProductSet_of_subset_line`, `PlanarDotProducts.card_dotProductSet_of_isGeomProgOnOriginLine_ne`, `PlanarDotProducts.card_dotProductSet_of_isGeomProgOnOriginLine`, `PlanarDotProducts.card_filter_mem_line_le_two_mul_card_supportingCircles`, `PlanarDotProducts.card_le_two_mul_card_supportingLines_mul_card_supportingCircles`, `PlanarDotProducts.isGeomProgOnOriginLine_powTwo_witness`.

**Literature-linked results**

- *theorem, close match* — Proves linear dot-product lower bounds on origin lines, exact 2|L| - 1 dot-product counts for radial geometric progressions, and supporting-line by supporting-circle cardinality bounds. (14 declarations; Hanson, Roche-Newton & Senger 2023; Elekes 1997)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Hanson, Roche-Newton & Senger 2023](https://doi.org/10.1112/jlms.12728), *Convexity, superquadratic growth, and dot products*; [Elekes 1997](https://doi.org/10.4064/aa-81-4-365-367), *On the number of sums and products*


### Spanned Lines, Point Pencils, and Rich Lines in the Euclidean Plane

`PaperLib.Combinatorics.PlanarIncidence.RichLines` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/RichLines.lean) · 33 public theorems · 4 definitions · 616 lines

Develops pair-spanned affine lines, point pencils, and $t$-rich lines for finite point sets in `EuclideanSpace ℝ (Fin 2)` under standard Lean axioms, deduces the Szemerédi–Trotter upper bound $O(|S|^2 / t^3 + |S| / t)$ on the number of $t$-rich lines for $t \ge 2$ from `AffineSubspace.pointLineIncidences_le_szemerediTrotter`, establishes equivalences between line incidences and collinear subset bounds together with a division-guarded slope bijection for non-vertical pencils, and provides concrete triangle non-vacuity and singleton $t \ge 2$ sharpness witnesses.

**Main declarations**

- **Spanned pair lines, point pencils, and $t$-rich lines**: `AffineSubspace.planarPairLines`, `AffineSubspace.planarPencilLines`, `AffineSubspace.planarRichPairLines`, together with their definitional, empty/singleton, membership, direction-dimension, monotonicity, and `Set.ncard` theorems (`AffineSubspace.planarPairLines_def`, `AffineSubspace.mem_planarPairLines_iff`, `AffineSubspace.two_le_pointLineIncidences_of_mem_planarPairLines`, `AffineSubspace.planarPencilLines_def`, `AffineSubspace.mem_planarPencilLines_iff`, `AffineSubspace.card_planarPencilLines_eq_ncard_image_of_notMem`, `AffineSubspace.planarRichPairLines_def`, `AffineSubspace.mem_planarRichPairLines_iff`, `AffineSubspace.mem_planarRichPairLines_iff_pointLineIncidences_of_two_le`, `AffineSubspace.mem_planarRichPairLines_iff_ncard_of_two_le`).
- **Szemerédi–Trotter $t$-rich lines bound**: `AffineSubspace.card_planarRichPairLines_le`.
- **Collinearity and incidence equivalences**: `AffineSubspace.ncard_coe_inter_eq_pointLineIncidences_singleton`, `AffineSubspace.forall_pointLineIncidences_singleton_le_iff_forall_collinear_le`.
- **Guarded non-vertical slopes**: `AffineSubspace.planarLine_eq_iff_slope_eq`, `AffineSubspace.card_slopes_eq_card_planarPencilLines_filter`, `AffineSubspace.card_planarPencilLines_le_card_slopes_add_one`.
- **Non-vacuity and sharpness witnesses**: `AffineSubspace.exists_planarRichPairLines_triangle_witness`, `AffineSubspace.infinite_innerEqLines_through_singleton`.

**Literature-linked results**

- *theorem, exact match* — Proves the Szemerédi–Trotter O(|S|^2 / t^3 + |S| / t) upper bound on t-rich lines (t >= 2), slope bijections for non-vertical pencils, and sharpness witnesses. (33 declarations; Szemerédi & Trotter 1983; Székely 1997)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*; [Székely 1997](https://doi.org/10.1017/s0963548397002976), *Crossing Numbers and Hard Erdős Problems in Discrete Geometry*


### Spanned Lines, Incident-Line Numbers, and Ordinary Points in Affine Spaces

`PaperLib.Combinatorics.PlanarIncidence.SpannedLines` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/SpannedLines.lean) · 84 public theorems · 7 definitions · 953 lines

Flags: 1 formalization caveat

This module develops the affine-geometric and combinatorial theory of lines spanned by a finite point set $\mathcal{X}$ in an affine space $E$ modeled on a left vector space $V$ over a division ring $K$. It defines affine lines (`AffineSubspace.IsAffineLine`), spanned lines (`AffineSubspace.spannedLines`), point-incident spanned lines and their multiplicities (`AffineSubspace.incidentSpannedLines`, `AffineSubspace.incidentLineCount`), the maximum incident-line number (`AffineSubspace.maxIncidentLines`), ordinary lines (`AffineSubspace.IsOrdinaryLine`), and Motzkin's ordinary points (`AffineSubspace.IsOrdinaryPoint`), proving dimension characterizations, external-point fan bounds, affine equivalence invariance, non-collinear bounds, ordered-pair decomposition, collinear collapse, and planar benchmarks.

**Main declarations**

- **Affine lines**: `AffineSubspace.IsAffineLine` and its dimension, collinearity, and two-point uniqueness API (`AffineSubspace.isAffineLine_iff_finrank_direction_eq_one`, `AffineSubspace.IsAffineLine.eq_of_mem`, `AffineSubspace.isAffineLine_innerEqLine`).
- **Spanned lines**: `AffineSubspace.spannedLines` and its membership and cardinality characterizations (`AffineSubspace.mem_spannedLines_iff`, `AffineSubspace.mem_spannedLines_iff_ncard`, `AffineSubspace.mem_spannedLines_iff_card_filter`).
- **Incident spanned lines, degrees, and maximum incident-line number**: `AffineSubspace.incidentSpannedLines`, `AffineSubspace.incidentLineCount`, `AffineSubspace.maxIncidentLines`, double-counting identities with `AffineSubspace.pointLineIncidences`, and external-point fan bounds (`AffineSubspace.injOn_affineSpan_pair_of_notMem_of_collinear`, `AffineSubspace.IsAffineLine.ncard_inter_le_incidentLineCount`).
- **Ordinary lines and ordinary points**: `AffineSubspace.IsOrdinaryLine`, `AffineSubspace.isOrdinaryLine_affineSpan_pair_iff`, `AffineSubspace.IsOrdinaryPoint`, `AffineSubspace.isOrdinaryPoint_iff_div`, `AffineSubspace.isOrdinaryPoint_iff_le_two_mul`, `AffineSubspace.exists_isOrdinaryPoint_iff_le_maxIncidentLines`.
- **Affine equivalence invariance**: `AffineSubspace.isAffineLine_map_affineEquiv_iff`, `AffineSubspace.collinear_image_affineEquiv_iff`, `AffineSubspace.spannedLines_map_affineEquiv`, `AffineSubspace.incidentLineCount_map_affineEquiv`, `AffineSubspace.maxIncidentLines_map_affineEquiv`, `AffineSubspace.isOrdinaryLine_map_affineEquiv_iff`, `AffineSubspace.isOrdinaryPoint_map_affineEquiv_iff`.
- **Non-collinear bounds, ordered-pair decomposition, collinear collapse, and planar witnesses**: `AffineSubspace.three_le_card_of_not_collinear`, `AffineSubspace.nonempty_of_not_collinear`, `AffineSubspace.two_le_incidentLineCount_of_not_collinear`, `AffineSubspace.card_mul_card_sub_one_eq_sum_spannedLines`, `AffineSubspace.spannedLines_eq_singleton_of_subset_isAffineLine`, `AffineSubspace.maxIncidentLines_eq_one_of_subset_isAffineLine`, `AffineSubspace.exists_planar_triangle_ordinary_witness`, `AffineSubspace.exists_planar_collinear_triple_not_ordinaryPoint`.

**Literature-linked results**

- *theorem, close match* — Proves dimension characterizations, affine invariance, external-point fan bounds, ordered-pair decompositions, and non-collinear spanned-line bounds. (84 declarations; Beck 1983; Green & Tao 2013)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Beck 1983](https://doi.org/10.1007/bf02579184), *On the lattice property of the plane and some problems of Dirac, Motzkin and Erdős in combinatorial geometry*; [Green & Tao 2013](https://doi.org/10.1007/s00454-013-9518-9), *On Sets Defining Few Ordinary Lines*


### Euler's Formula for Straight-Line Planar Rotation Schemes

`PaperLib.Combinatorics.PlanarIncidence.StraightLineEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/StraightLineEuler.lean) · 1 public theorems · 4 definitions · 815 lines

This module proves under standard Lean axioms that the canonical counterclockwise angular `RotationScheme` (`SimpleGraph.geomCCWRotationScheme`) induced by any straight-line planar drawing of a finite simple graph in `ℂ` is a genus-0 planar map (`SimpleGraph.IsPlanarMap`).

**Main results**

- `SimpleGraph.isPlanarMap_geomCCWRotationScheme`: every straight-line planar drawing of a finite graph induces a genus-0 planar map.

**Literature-linked results**

- *theorem, close match* — Proves by bridge/chord induction and polygonal winding separation that the counterclockwise angular rotation scheme of any finite straight-line planar drawing forms a genus-zero planar map. (1 declaration; Tutte 1963; Felsner 2004)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Ellis-Monaghan & Moffatt 2013](https://doi.org/10.1007/978-1-4614-6971-1), *Graphs on Surfaces*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Felsner 2004](https://doi.org/10.37236/1768), *Lattice Structures from Planar Graphs*


### Straight-Line Planar Drawings and Geometric Counterclockwise Rotation Schemes

`PaperLib.Combinatorics.PlanarIncidence.StraightLineRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/StraightLineRotation.lean) · 6 public theorems · 7 definitions · 855 lines

This module defines straight-line planar drawings of simple graphs in the complex plane `ℂ`, constructs the canonical counterclockwise angular `RotationScheme` induced by a straight-line planar drawing of a finite graph, and establishes its cyclic angular characterization, edge-deletion compatibility, and degree-4 crossing alternation under standard Lean axioms.

**Main definitions**

- `SimpleGraph.IsStraightLinePlanarDrawing`: a drawing `pos : V → ℂ` of `G` with injective vertex positions, no vertex in the open segment of any edge, and disjoint open segments for distinct edges.
- `SimpleGraph.geomCCWRotationScheme`: the counterclockwise angular rotation system on a finite simple graph with a straight-line planar drawing.

**Main results**

- `SimpleGraph.geomCCWRotationScheme_rot_characterization`: no neighbor ray lies strictly counterclockwise between a dart and its image under `rot`.
- `SimpleGraph.geomCCWRotationScheme_deleteEdgeDart`: compatibility of the geometric rotation scheme with edge deletion.
- `SimpleGraph.geomCCWRotationScheme_crossing_four`: cyclic alternation at a degree-4 vertex formed by two transversely crossing straight-line segments.

**Literature-linked results**

- *theorem, close match* — Proves cyclic angular ordering characterizations, edge-deletion compatibility, and four-ray crossing alternation for straight-line rotation schemes. (6 declarations; Tutte 1963; Felsner 2004)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Tutte 1963](https://doi.org/10.1112/plms/s3-13.1.743), *How to Draw a Graph*; [Felsner 2004](https://doi.org/10.37236/1768), *Lattice Structures from Planar Graphs*


### Szemerédi–Trotter Planar Point–Line Incidence Theorem

`PaperLib.Combinatorics.PlanarIncidence.SzemerediTrotter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/SzemerediTrotter.lean) · 22 public theorems · 9 definitions · 987 lines

Establishes the affine point–line incidence counter `AffineSubspace.pointLineIncidences` and proves the Szemerédi–Trotter point–line incidence theorem on `EuclideanSpace ℝ (Fin 2)` in Lean with standard axioms via Székely's Crossing Lemma argument built on `SimpleGraph.ncard_edgeSet_pow_three_le_pairCrossingNumber`.

**Main declarations**

- **Point–line incidence counting API**: `AffineSubspace.pointLineIncidences`, `AffineSubspace.pointLineIncidences_def`, `AffineSubspace.pointLineIncidences_empty_left`, `AffineSubspace.pointLineIncidences_empty_right`, `AffineSubspace.pointLineIncidences_singleton_left`, `AffineSubspace.pointLineIncidences_singleton_right`, `AffineSubspace.pointLineIncidences_eq_sum_lines`, `AffineSubspace.pointLineIncidences_eq_sum_points`, `AffineSubspace.pointLineIncidences_mono`, `AffineSubspace.pointLineIncidences_union_left_le`, `AffineSubspace.pointLineIncidences_union_right_le`, `AffineSubspace.pointLineIncidences_le_card_mul_card`.
- **Affine line uniqueness and inner-product lines**: `AffineSubspace.eq_of_mem_of_finrank_direction_eq_one`, `AffineSubspace.innerEqLine`, `AffineSubspace.innerEqLine_def`, `AffineSubspace.mem_innerEqLine_iff`, `AffineSubspace.innerEqLine_nonempty`, `AffineSubspace.direction_innerEqLine`, `AffineSubspace.finrank_direction_innerEqLine`, `AffineSubspace.innerEqLine_injective_of_ne_zero`.
- **Szemerédi–Trotter theorem and inner-product corollary (under standard Lean axioms)**: `AffineSubspace.pointLineIncidences_le_szemerediTrotter` and `AffineSubspace.card_inner_eq_const_le_szemerediTrotter`.
- **Non-vacuity and sharpness witnesses**: `AffineSubspace.exists_planar_pointLineIncidences_witness` and `AffineSubspace.exists_planar_counterexample_without_finrank_one`.

**Literature-linked results**

- *theorem, exact match* — Proves the Szemerédi–Trotter O(|P|^(2/3)|L|^(2/3) + |P| + |L|) planar point–line incidence theorem under standard Lean axioms via Székely's Crossing Lemma argument. (22 declarations; Szemerédi & Trotter 1983; Székely 1997)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*; [Székely 1997](https://doi.org/10.1017/s0963548397002976), *Crossing Numbers and Hard Erdős Problems in Discrete Geometry*


### Abstract Dyadic Weight-Lifting for Finite Incidences

`PaperLib.Combinatorics.PlanarIncidence.WeightedIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/WeightedIncidence.lean) · 10 public theorems · 1 definitions · 642 lines

Flags: 1 formalization caveat

This module establishes abstract single-exponent and bi-exponent dyadic weight-lifting theorems for general finite incidence relations, lifting unweighted subset bounds on all nonempty subfamilies $H' \subseteq H$ to weighted incidence bounds without logarithmic loss on the point-only term. It builds directly on `Finset.sum_dyadicShell_rpow_le` and the Möbius incidence interface in `PaperLib.Combinatorics.PlanarIncidence.MobiusIncidence`, and records non-vacuity, exponent-sharpness, and totalized-division pole-guard witnesses.

**Main declarations**

- **Dyadic weight-lifting constant**: `Finset.dyadicWeightConst`, `Finset.dyadicWeightConst_def`, `Finset.dyadicWeightConst_pos`, `Finset.dyadicWeightConst_nonneg`.
- **Abstract dyadic weight-lifting theorems**: `Finset.sum_mul_le_of_biexponent_sum_subset_le`, `Finset.sum_mul_le_of_biexponentDyadicBound`, `Finset.sum_mul_le_of_dyadicWeightBound`.
- **Non-vacuity and sharpness witnesses**: `Finset.exists_dyadicWeightBound_witness`, `Finset.not_forall_dyadicWeightBound_at_half`.
- **Totalized-division pole guards for Möbius incidences**: `Real.not_isMobiusIncident_pole`, `Real.exists_pole_div_eq_not_isMobiusIncident`.

**Literature-linked results**

- *theorem, close match* — Proves abstract single-exponent and bi-exponent dyadic shell weight-lifting theorems upgrading unweighted subset incidence bounds to weighted incidence bounds without logarithmic loss. (10 declarations; Elekes 1997; Szemerédi & Trotter 1983)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Elekes 1997](https://doi.org/10.4064/aa-81-4-365-367), *On the number of sums and products*; [Szemerédi & Trotter 1983](https://doi.org/10.1007/bf02579194), *Extremal problems in discrete geometry*


