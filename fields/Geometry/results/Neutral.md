# Neutral

Area `PaperLib.Geometry.Neutral` of DeepMind's PaperLib: 10 modules, 428 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Congruence` | 77 | Segment Midpoints, the Crossbar Theorem, Vertical Angles, and Triangle Congruence |
| `Dichotomy` | 37 | The Euclidean–Hyperbolic Dichotomy, Hyperbolic Neutral Laws, and Model Independence |
| `Equilateral` | 13 | Synthetic Equilateral Triangles and Median Center Ratios in Neutral Geometry |
| `ExteriorAngle` | 50 | The Exterior Angle Inequality, Metric Triangle Inequality, Perpendiculars, and Parallels |
| `HyperbolicPlane` | 41 | The Lorentzian Hyperboloid and Beltrami–Klein Neutral Plane Models |
| `LambertMonotonicity` | 18 | Lambert Monotonicity and the Right- and Acute-Angle Hypotheses |
| `ParallelPostulate` | 26 | Playfair's Parallel Postulate and Its Seven-Way Equivalence in Neutral Geometry |
| `Reflection` | 48 | Perpendicular Bisectors, Line Reflections, Lambert Folding, and the Angle of Parallelism |
| `Saccheri` | 64 | Angular Defect, the Saccheri–Legendre Theorem, and Saccheri and Lambert Quadrilaterals |
| `UpperHalfPlane` | 54 | The Poincaré Upper Half-Plane Model of Neutral and Hyperbolic Geometry |

### Segment Midpoints, the Crossbar Theorem, Vertical Angles, and Triangle Congruence

`PaperLib.Geometry.Neutral.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Neutral/Congruence.lean) · 77 public theorems · 5 definitions · 1,053 lines

Ray point-off laws, segment midpoints, opposite rays, half-plane separation, the Crossbar Theorem, vertical angles, same-side angle ordering, angle bisectors, and triangle congruence (SAS, ASA, Pons Asinorum and converse, and SSS) in `namespace BirkhoffGeometry`, with pullbacks and witnesses.

**Main declarations**

- `BirkhoffGeometry.IsMetricMidpoint`, `BirkhoffGeometry.OppositeSide`, `BirkhoffGeometry.IsAngleBisectorPoint`, `BirkhoffGeometry.AreCongruentTriangles`.
- `BirkhoffGeometry.IsMetricGeometry.existsUnique_mem_metricRay_dist_eq`, `BirkhoffGeometry.IsMetricGeometry.midpoint`, `BirkhoffGeometry.IsPaschGeometry.oppositeSide_iff_not_sameSide`, `BirkhoffGeometry.IsPaschGeometry.existsUnique_inter_openMetricSegment_of_mem_angleInterior`, `BirkhoffGeometry.IsProtractorGeometry.ang_eq_of_metricBetween_vertical`, `BirkhoffGeometry.IsProtractorGeometry.mem_angleInterior_iff_ang_lt`, `BirkhoffGeometry.IsProtractorGeometry.existsUnique_mem_openMetricSegment_isAngleBisectorPoint`.
- `BirkhoffGeometry.IsNeutralGeometry.areCongruentTriangles_of_sas`, `BirkhoffGeometry.IsNeutralGeometry.areCongruentTriangles_of_asa`, `BirkhoffGeometry.IsNeutralGeometry.dist_eq_iff_ang_eq`, `BirkhoffGeometry.IsNeutralGeometry.areCongruentTriangles_of_sss`.

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*; [Greenberg 2010](https://doi.org/10.4169/000298910x480063), *Old and New Results in the Foundations of Elementary Plane Euclidean and Non-Euclidean Geometries*


### The Euclidean–Hyperbolic Dichotomy, Hyperbolic Neutral Laws, and Model Independence

`PaperLib.Geometry.Neutral.Dichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Neutral/Dichotomy.lean) · 37 public theorems · 2 definitions · 487 lines

Euclidean and hyperbolic neutral geometries in `namespace BirkhoffGeometry`, establishing the universal dichotomy across all neutral geometries, unique parallels and $\pi$-angle sum in Euclidean neutral geometries, universal positive angular defect, acute Saccheri summit and Lambert fourth angles, AAA triangle congruence, and universal multiple parallels in hyperbolic neutral geometries, explicit Beltrami–Klein chord and metric formulas, and the axiomatic independence of Playfair's parallel postulate via the Euclidean, hyperboloid, and Beltrami–Klein plane models.

**Main declarations**

- `BirkhoffGeometry.IsEuclideanNeutralGeometry`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.existsUnique_areDisjointParallel_mem`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.triangleAngleSum_eq_pi`.
- `BirkhoffGeometry.IsNeutralGeometry.isEuclideanNeutralGeometry_or_isHyperbolicNeutralGeometry`, `BirkhoffGeometry.not_isEuclideanNeutralGeometry_and_isHyperbolicNeutralGeometry`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.angularDefect_pos`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.summit_ang_lt_pi_div_two_of_isSaccheriQuad`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.ang_lt_pi_div_two_of_isLambertQuad`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.satisfiesAAACongruence`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.exists_two_areDisjointParallel_mem`.
- `BirkhoffGeometry.not_areCollinear_hyperboloidPlane_stdTriple`, `BirkhoffGeometry.lorentzCross_mem_tangent_and_unit`, `BirkhoffGeometry.hyperboloidGeodesic_eq_param_set`, `BirkhoffGeometry.isRulerFor_arsinh_hyperboloidGeodesic`, `BirkhoffGeometry.kleinPlaneDist_apply`, `BirkhoffGeometry.mem_kleinPlaneLines_iff_chord`, `BirkhoffGeometry.isEuclideanNeutralGeometry_euclideanPlane`, `BirkhoffGeometry.isHyperbolicNeutralGeometry_hyperboloidPlane`, `BirkhoffGeometry.isHyperbolicNeutralGeometry_kleinPlane`, `BirkhoffGeometry.playfair_independent_of_neutralGeometry`.

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*; [Greenberg 2010](https://doi.org/10.4169/000298910x480063), *Old and New Results in the Foundations of Elementary Plane Euclidean and Non-Euclidean Geometries*


### Synthetic Equilateral Triangles and Median Center Ratios in Neutral Geometry

`PaperLib.Geometry.Neutral.Equilateral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Neutral/Equilateral.lean) · 13 public theorems · 3 definitions · 386 lines

Synthetic theory of equilateral triangles in `namespace BirkhoffGeometry` on any `IsNeutralGeometry L d ang`: definition and basic pullback/symmetry API for `IsEquilateralTriangle`, equiangularity (`π / 3` Euclidean vs. `< π / 3` hyperbolic), unique concurrency of the three perpendicular bisectors (equivalently medians) at the triangle center, median center ratios (`1 / 3` in Euclidean neutral geometry vs. `< 1 / 3` in hyperbolic neutral geometry), and Euclidean plane witnesses.

**Main declarations**

- `BirkhoffGeometry.IsEquilateralTriangle`, `BirkhoffGeometry.isEquilateralTriangle_def`, `BirkhoffGeometry.isEquilateralTriangle_iff`, `BirkhoffGeometry.isEquilateralTriangle_comap`, `BirkhoffGeometry.IsEquilateralTriangle.rot`.
- `BirkhoffGeometry.IsNeutralGeometry.ang_eq_of_isEquilateralTriangle`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.ang_eq_pi_div_three_of_isEquilateralTriangle`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.ang_lt_pi_div_three_of_isEquilateralTriangle`.
- `BirkhoffGeometry.IsNeutralGeometry.existsUnique_center_of_isEquilateralTriangle`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.center_median_ratio_eq_one_third`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.center_median_ratio_lt_one_third`.
- `BirkhoffGeometry.isEquilateralTriangle_euclideanPlane_witness`, `BirkhoffGeometry.not_isEquilateralTriangle_euclideanPlane_witness`, `BirkhoffGeometry.center_median_ratio_euclideanPlane_witness`.

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*; [Greenberg 2010](https://doi.org/10.4169/000298910x480063), *Old and New Results in the Foundations of Elementary Plane Euclidean and Non-Euclidean Geometries*


### The Exterior Angle Inequality, Metric Triangle Inequality, Perpendiculars, and Parallels

`PaperLib.Geometry.Neutral.ExteriorAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Neutral/ExteriorAngle.lean) · 50 public theorems · 3 definitions · 910 lines

Euclid's exterior angle inequality, the two-angle sum bound, Angle-Angle-Side (AAS) congruence, the scalene inequality, the global metric triangle inequality with exact betweenness equality characterization, perpendicular lines, erected and dropped perpendiculars, orthogonal feet and shortest-distance minimization, Hypotenuse-Leg (HL) congruence, and universal existence of disjoint parallels via alternate interior angles in `namespace BirkhoffGeometry`.

**Main declarations**

- `BirkhoffGeometry.ArePerpendicular`, `BirkhoffGeometry.IsPerpFoot`, `BirkhoffGeometry.IsNeutralGeometry.perpFoot`: perpendicular lines and canonical orthogonal feet.
- `BirkhoffGeometry.IsNeutralGeometry.ang_lt_exterior_left`, `BirkhoffGeometry.IsNeutralGeometry.ang_lt_exterior_right`, `BirkhoffGeometry.IsNeutralGeometry.ang_add_ang_lt_pi`, `BirkhoffGeometry.IsNeutralGeometry.areCongruentTriangles_of_aas`: exterior angle inequalities, two-angle sum bound, and AAS triangle congruence.
- `BirkhoffGeometry.IsNeutralGeometry.ang_lt_ang_of_dist_lt_dist`, `BirkhoffGeometry.IsNeutralGeometry.dist_lt_dist_iff_ang_lt_ang`, `BirkhoffGeometry.IsNeutralGeometry.dist_lt_add_of_not_areCollinear`, `BirkhoffGeometry.IsNeutralGeometry.dist_triangle`, `BirkhoffGeometry.IsNeutralGeometry.dist_eq_add_iff`: scalene and global metric triangle inequalities with equality criterion.
- `BirkhoffGeometry.IsProtractorGeometry.ang_eq_pi_div_two_of_arePerpendicular`, `BirkhoffGeometry.IsProtractorGeometry.existsUnique_arePerpendicular_mem`, `BirkhoffGeometry.IsNeutralGeometry.existsUnique_arePerpendicular_notMem`, `BirkhoffGeometry.IsNeutralGeometry.existsUnique_isPerpFoot`, `BirkhoffGeometry.IsNeutralGeometry.dist_lt_of_arePerpendicular`, `BirkhoffGeometry.IsNeutralGeometry.areCongruentTriangles_of_hl`: erected and dropped perpendiculars, foot minimization, and HL congruence.
- `BirkhoffGeometry.IsNeutralGeometry.areDisjointParallel_of_alternateInterior_eq`, `BirkhoffGeometry.IsNeutralGeometry.areDisjointParallel_of_arePerpendicular`, `BirkhoffGeometry.IsNeutralGeometry.exists_areDisjointParallel_mem`: alternate interior angles, common perpendiculars, and universal existence of disjoint parallels.

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*; [Greenberg 2010](https://doi.org/10.4169/000298910x480063), *Old and New Results in the Foundations of Elementary Plane Euclidean and Non-Euclidean Geometries*


### The Lorentzian Hyperboloid and Beltrami–Klein Neutral Plane Models

`PaperLib.Geometry.Neutral.HyperbolicPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Neutral/HyperbolicPlane.lean) · 41 public theorems · 8 definitions · 1,080 lines

Flags: 1 formalization caveat

Axiomatic neutral (absolute) geometry of the planar Lorentzian upper hyperboloid and projective Beltrami–Klein disk in `BirkhoffGeometry`: incidence, closed-form `arsinh` rulers, metric collinearity, Lorentzian half-planes, Pasch's axiom, protractor ray and angle-addition laws, Side-Angle-Side congruence, strict angular defect, and multiple disjoint parallels.

**Main declarations**

- `BirkhoffGeometry.hyperboloidPlaneLines`, `BirkhoffGeometry.hyperboloidPlaneAngle`, `BirkhoffGeometry.hyperboloidJoinNormal`, `BirkhoffGeometry.isSpacelikeUnit_hyperboloidJoinNormal`, `BirkhoffGeometry.lineThrough_hyperboloidPlane_eq`, `BirkhoffGeometry.kleinToHyperboloidEquiv`, `BirkhoffGeometry.kleinPlaneLines`, `BirkhoffGeometry.kleinPlaneDist`, `BirkhoffGeometry.kleinPlaneAngle`: hyperboloid and Beltrami–Klein lines, geodesic join normals, Cayley–Klein distance, vertex-middle angles, and gnomonic equivalence.
- `BirkhoffGeometry.isMetricGeometry_hyperboloidPlane`, `BirkhoffGeometry.areCollinear_hyperboloidPlaneLines_iff`, `BirkhoffGeometry.isPaschGeometry_hyperboloidPlane`, `BirkhoffGeometry.isProtractorGeometry_hyperboloidPlane`, `BirkhoffGeometry.satisfiesSAS_hyperboloidPlane`: hyperboloid metric, Pasch, protractor, and SAS.
- `BirkhoffGeometry.isNeutralGeometry_hyperboloidPlane`, `BirkhoffGeometry.isNeutralGeometry_kleinPlane`, `BirkhoffGeometry.exists_two_disjointParallels_hyperboloidPlane`, `BirkhoffGeometry.exists_two_disjointParallels_kleinPlane`, `BirkhoffGeometry.hyperboloidPlaneAngle_sum_lt_pi`, `BirkhoffGeometry.angularDefect_hyperboloidPlane_pos`: neutral geometry, multiple disjoint parallels, and strict angular defect positivity.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*; [Greenberg 2010](https://doi.org/10.4169/000298910x480063), *Old and New Results in the Foundations of Elementary Plane Euclidean and Non-Euclidean Geometries*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*


### Lambert Monotonicity and the Right- and Acute-Angle Hypotheses

`PaperLib.Geometry.Neutral.LambertMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Neutral/LambertMonotonicity.lean) · 18 public theorems · 7 definitions · 1,303 lines

Synthetic theory of Lambert's right-angle and acute-angle hypotheses in `namespace BirkhoffGeometry` on any `IsNeutralGeometry L d ang`: right-angle uniformity, equidistant Saccheri perpendiculars, tiled-rectangle constant intercept drop and transversal intersection; hyperbolic Lambert side dominance, dropped perpendicular monotonicity, superlinear equal-step increment growth, unbounded divergence, and disjoint elevated perpendiculars; and a hyperboloid plane witness.

**Main declarations**

- `BirkhoffGeometry.IsNeutralGeometry.isRectangle_of_exists_isRectangle`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.isRectangle_of_isLambertQuad`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.summit_ang_eq_pi_div_two_of_isSaccheriQuad`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.saccheri_dropped_perp_eq`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.saccheri_erected_perp_inter_eq`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.tiled_rectangle_intercept_lt_iff`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.tiled_rectangle_intercept_drop_const`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.exists_inter_opposite_side_of_acute_transversal`, `BirkhoffGeometry.IsEuclideanNeutralGeometry.exists_inter_opposite_side_of_obtuse_transversal`.
- `BirkhoffGeometry.IsHyperbolicNeutralGeometry.dist_lt_of_isLambertQuad`, `BirkhoffGeometry.IsNeutralGeometry.dropped_perp_foot_metricBetween`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.dropped_perp_strictMono`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.dropped_fourth_ang_strictAnti`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.dropped_perp_sub_lt_sub_of_eq_step`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.exists_dropped_perp_gt`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.exists_divergent_common_perp_lines`, `BirkhoffGeometry.IsHyperbolicNeutralGeometry.exists_elevated_perp_disjoint`.
- `BirkhoffGeometry.hyperbolic_lambert_hyperboloidPlane_witness`.

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*; [Greenberg 2010](https://doi.org/10.4169/000298910x480063), *Old and New Results in the Foundations of Elementary Plane Euclidean and Non-Euclidean Geometries*


### Playfair's Parallel Postulate and Its Seven-Way Equivalence in Neutral Geometry

`PaperLib.Geometry.Neutral.ParallelPostulate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Neutral/ParallelPostulate.lean) · 26 public theorems · 4 definitions · 962 lines

Playfair's parallel postulate, the converse alternate interior angle property, universal zero angular defect, and Angle-Angle-Angle (AAA) triangle congruence in `namespace BirkhoffGeometry`, together with bijective pullback transfers, the seven-way `List.TFAE` equivalence of Playfair's postulate across all neutral geometries, and separating witnesses on the Euclidean and Lorentzian hyperboloid planes.

**Main declarations**

- `BirkhoffGeometry.SatisfiesPlayfair`, `BirkhoffGeometry.SatisfiesConverseAlternateInterior`, `BirkhoffGeometry.HasZeroAngularDefect`, `BirkhoffGeometry.SatisfiesAAACongruence`.
- `BirkhoffGeometry.IsNeutralGeometry.parallel_postulate_tfae`, `BirkhoffGeometry.IsNeutralGeometry.satisfiesPlayfair_iff_hasZeroAngularDefect`, `BirkhoffGeometry.IsNeutralGeometry.satisfiesPlayfair_iff_exists_isRectangle`, `BirkhoffGeometry.IsNeutralGeometry.satisfiesPlayfair_iff_satisfiesConverseAlternateInterior`, `BirkhoffGeometry.IsNeutralGeometry.satisfiesPlayfair_iff_not_satisfiesAAACongruence`.
- `BirkhoffGeometry.satisfiesPlayfair_euclideanPlane`, `BirkhoffGeometry.not_satisfiesPlayfair_hyperboloidPlane`, `BirkhoffGeometry.satisfiesAAACongruence_hyperboloidPlane`, `BirkhoffGeometry.not_satisfiesAAACongruence_euclideanPlane`.

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*; [Greenberg 2010](https://doi.org/10.4169/000298910x480063), *Old and New Results in the Foundations of Elementary Plane Euclidean and Non-Euclidean Geometries*


### Perpendicular Bisectors, Line Reflections, Lambert Folding, and the Angle of Parallelism

`PaperLib.Geometry.Neutral.Reflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Neutral/Reflection.lean) · 48 public theorems · 6 definitions · 1,332 lines

Perpendicular bisectors, synthetic line reflections, Lambert–Saccheri folding/doubling/splitting, Lambert's birectangular perpendicular-bisector test, and the synthetic angle of parallelism with its Playfair characterization and hyperbolic Lobachevsky bridge in `namespace BirkhoffGeometry`.

**Main declarations**

- `BirkhoffGeometry.perpBisector`, `BirkhoffGeometry.perpBisector_comap`, `BirkhoffGeometry.IsMetricGeometry.midpoint_mem_perpBisector`, `BirkhoffGeometry.IsNeutralGeometry.perpBisector_mem`, `BirkhoffGeometry.IsNeutralGeometry.arePerpendicular_perpBisector`.
- `BirkhoffGeometry.IsNeutralGeometry.reflectLine`, `BirkhoffGeometry.IsNeutralGeometry.reflectLine_of_mem`, `BirkhoffGeometry.IsNeutralGeometry.reflectLine_involutive`, `BirkhoffGeometry.IsNeutralGeometry.reflectLine_oppositeSide`, `BirkhoffGeometry.IsNeutralGeometry.dist_reflectLine`, `BirkhoffGeometry.IsNeutralGeometry.reflectLine_image_lineThrough`, `BirkhoffGeometry.IsNeutralGeometry.reflectLine_image_line`, `BirkhoffGeometry.IsNeutralGeometry.sameSide_reflectLine_iff`, `BirkhoffGeometry.IsNeutralGeometry.ang_reflectLine`.
- `BirkhoffGeometry.IsNeutralGeometry.lambert_folding_along_base`, `BirkhoffGeometry.IsNeutralGeometry.lambert_doubling_along_side`, `BirkhoffGeometry.IsNeutralGeometry.saccheri_midline_split`.
- `BirkhoffGeometry.IsNeutralGeometry.existsUnique_birectangular_perpBisector_inter`, `BirkhoffGeometry.IsNeutralGeometry.birectangular_perpBisector_lt_iff`, `BirkhoffGeometry.IsNeutralGeometry.birectangular_perpBisector_eq_iff`, `BirkhoffGeometry.IsNeutralGeometry.birectangular_perpBisector_gt_iff`.
- `BirkhoffGeometry.angleOfParallelism`, `BirkhoffGeometry.IsNeutralGeometry.angleOfParallelism_pos`, `BirkhoffGeometry.IsNeutralGeometry.angleOfParallelism_le_pi_div_two`, `BirkhoffGeometry.IsNeutralGeometry.angleOfParallelism_eq_pi_div_two_iff`, `BirkhoffGeometry.angleOfParallelism_hyperboloidPlane_eq_lobachevskyAngle`.

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*; [Greenberg 2010](https://doi.org/10.4169/000298910x480063), *Old and New Results in the Foundations of Elementary Plane Euclidean and Non-Euclidean Geometries*


### Angular Defect, the Saccheri–Legendre Theorem, and Saccheri and Lambert Quadrilaterals

`PaperLib.Geometry.Neutral.Saccheri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Neutral/Saccheri.lean) · 64 public theorems · 5 definitions · 979 lines

Triangle angle sums, angular defect, Saccheri quadrilaterals, Lambert quadrilaterals, and rectangles in `namespace BirkhoffGeometry`, with defect additivity, the Saccheri–Legendre theorem, metric, angular, and midline properties of Saccheri and Lambert quadrilaterals and rectangles, bijective pullback transfers, and Euclidean plane witnesses.

**Main declarations**

- `BirkhoffGeometry.triangleAngleSum`, `BirkhoffGeometry.angularDefect`, `BirkhoffGeometry.IsSaccheriQuad`, `BirkhoffGeometry.IsLambertQuad`, `BirkhoffGeometry.IsRectangle`: triangle angle sum, angular defect, and classical quadrilaterals.
- `BirkhoffGeometry.IsProtractorGeometry.angularDefect_split`, `BirkhoffGeometry.IsNeutralGeometry.triangleAngleSum_le_pi`, `BirkhoffGeometry.IsNeutralGeometry.angularDefect_nonneg`: defect additivity and the Saccheri–Legendre theorem.
- `BirkhoffGeometry.IsNeutralGeometry.summit_ne_of_isSaccheriQuad`, `BirkhoffGeometry.IsNeutralGeometry.diag_dist_eq_of_isSaccheriQuad`, `BirkhoffGeometry.IsNeutralGeometry.summit_ang_eq_of_isSaccheriQuad`, `BirkhoffGeometry.IsNeutralGeometry.midline_arePerpendicular_base_of_isSaccheriQuad`, `BirkhoffGeometry.IsNeutralGeometry.midline_arePerpendicular_summit_of_isSaccheriQuad`, `BirkhoffGeometry.IsNeutralGeometry.summit_ang_le_pi_div_two_of_isSaccheriQuad`: properties of Saccheri quadrilaterals.
- `BirkhoffGeometry.IsNeutralGeometry.ang_le_pi_div_two_of_isLambertQuad`, `BirkhoffGeometry.IsNeutralGeometry.opposite_sides_eq_of_isRectangle`: properties of Lambert quadrilaterals and rectangles.

**Sources**: [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*; [Greenberg 2010](https://doi.org/10.4169/000298910x480063), *Old and New Results in the Foundations of Elementary Plane Euclidean and Non-Euclidean Geometries*


### The Poincaré Upper Half-Plane Model of Neutral and Hyperbolic Geometry

`PaperLib.Geometry.Neutral.UpperHalfPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Neutral/UpperHalfPlane.lean) · 54 public theorems · 11 definitions · 943 lines

Axiomatic neutral and hyperbolic plane geometry on Mathlib's `UpperHalfPlane` (`ℍ`) in `namespace BirkhoffGeometry`, constructed via an explicit isometric bijection to the planar Lorentzian upper hyperboloid `TauCeti.hyperboloid (EuclideanSpace ℝ (Fin 2))` and bridged directly to `TauCeti.UpperHalfPlane.geodesicLine` and conformal tangent angles `UpperHalfPlane.interiorAngle`.

**Main declarations**

- `BirkhoffGeometry.upperHalfPlaneToHyperboloid`, `BirkhoffGeometry.hyperboloidDist_upperHalfPlaneToHyperboloid`, `BirkhoffGeometry.comapDist_upperHalfPlaneToHyperboloid`: explicit isometric bijection between `UpperHalfPlane` and the planar Lorentzian hyperboloid.
- `BirkhoffGeometry.poincareVerticalLine`, `BirkhoffGeometry.poincareSemicircle`, `BirkhoffGeometry.poincarePlaneLines`, `BirkhoffGeometry.poincarePlaneLines_eq_comapLines`, `BirkhoffGeometry.poincarePlaneLines_eq_range_geodesicLine`: classical Poincaré lines (vertical half-lines and semicircles orthogonal to the real axis), identified both with pulled-back hyperboloid geodesics and with `PSL(2, ℝ)`-translates of the imaginary axis.
- `BirkhoffGeometry.poincareVerticalRuler`, `BirkhoffGeometry.poincareSemicircleRuler`, `BirkhoffGeometry.poincareVerticalParam`, `BirkhoffGeometry.poincareSemicircleParam`, `BirkhoffGeometry.isAmbientRulerFor_poincareVerticalRuler`, `BirkhoffGeometry.isAmbientRulerFor_poincareSemicircleRuler`, `BirkhoffGeometry.dist_eq_abs_log_div_of_re_eq`, `BirkhoffGeometry.dist_eq_abs_log_div_of_mem_poincareSemicircle`: explicit signed logarithmic rulers, unit-speed parametrizations, and closed-form logarithmic distance formulas.
- `BirkhoffGeometry.isHalfPlanePairFor_poincareVerticalLine`, `BirkhoffGeometry.isHalfPlanePairFor_poincareSemicircle`: explicit open half-plane pairs for vertical lines and orthogonal semicircles.
- `BirkhoffGeometry.poincarePlaneAngle`, `BirkhoffGeometry.cosh_dist_eq_law_of_cosines`, `BirkhoffGeometry.poincarePlaneAngle_eq_hyperboloidPlaneAngle`, `BirkhoffGeometry.isNeutralGeometry_poincarePlane`, `BirkhoffGeometry.not_satisfiesPlayfair_poincarePlane`, `BirkhoffGeometry.isHyperbolicNeutralGeometry_poincarePlane`: conformal tangent angles, the hyperbolic first law of cosines on `UpperHalfPlane`, agreement with hyperboloid angles, and verification that the Poincaré upper half-plane is a hyperbolic neutral geometry.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Hartshorne 2000](https://doi.org/10.1007/978-0-387-22676-7), *Geometry: Euclid and Beyond*; [Birkhoff 1932](https://doi.org/10.2307/1968336), *A Set of Postulates for Plane Geometry, Based on Scale and Protractor*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*; [Greenberg 2010](https://doi.org/10.4169/000298910x480063), *Old and New Results in the Foundations of Elementary Plane Euclidean and Non-Euclidean Geometries*


