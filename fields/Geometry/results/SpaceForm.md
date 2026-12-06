# Space Form

Area `PaperLib.Geometry.SpaceForm` of DeepMind's PaperLib: 30 modules, 681 public theorems, 211 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlaschkeRolling/Hyperbolic` | 6 | Blaschke's Rolling Theorem in Hyperbolic Space Forms |
| `BlaschkeRolling/HyperbolicLocal` | 22 | Local $\lambda$-Convexity and Beltrami–Klein Support Geometry in Hyperbolic Space |
| `BlaschkeRolling/HyperbolicPlanar` | 1 | Two-Dimensional Polar Support Analysis and Planar Hyperbolic Blaschke Rolling |
| `BlaschkeRolling/Sphere` | 11 | Blaschke's Rolling Theorem in Spherical Space Forms |
| `BlaschkeRolling/SphereLocal` | 30 | Local $\lambda$-Convexity and Local Support Geometry on Spherical Space Forms |
| `CutoffVariation` | 30 | Spherical Cutoff Integrals, Layer-Cake Comparison, and Cutoff Variation in Space Forms |
| `LambdaBall` | 52 | Unified $\lambda$-Balls, Metric Inradius, and Carathéodory Touching Lemmas in Space Forms |
| `LambertProjection` | 49 | Lambert Azimuthal Equal-Area Projections of Constant-Curvature Surfaces |
| `ModelMetric` | 60 | Constant-Curvature Space-Form Metric Models, Geodesic Convexity, and Isometries |
| `Quermassintegral/BallCurvatures` | 16 | Space-Form Quermassintegrals: Smoothness and Curvatures of Euclidean and Spherical Balls |
| `Quermassintegral/BeltramiBoost` | 8 | Space-Form Quermassintegrals: Beltrami-Boost Invariance |
| `Quermassintegral/BeltramiBoostVol` | 2 | Space-Form Quermassintegrals: De Sitter Warped-Product Volume Invariance under Beltrami Boosts |
| `Quermassintegral/BoundaryChart` | 7 | Space-Form Quermassintegrals: Boundary Chart Reparametrization and Spectral Bounds |
| `Quermassintegral/Defs` | 83 | Space-Form Quermassintegrals, Polar Duals, Mean Radii, and De Sitter Conjecture |
| `Quermassintegral/DualBalls` | 3 | Space-Form Quermassintegrals: Hyperbolic and de Sitter Polar Duality of Balls and Slices |
| `Quermassintegral/EuclideanFirey` | 5 | Space-Form Quermassintegrals: Euclidean Firey and Heil–Lutwak Blaschke–Santaló Inequalities |
| `Quermassintegral/HyperbolicProfiles` | 30 | Space-Form Quermassintegrals: Hyperbolic & de Sitter Profiles and Double-Factorial Limits |
| `Quermassintegral/ModelBalls` | 26 | Space-Form Quermassintegrals: Model Balls, Beltrami Boosts, and Volumes |
| `Quermassintegral/Sharpness` | 7 | Space-Form Quermassintegrals: Conjecture Consequences and Sharpness Witnesses |
| `Quermassintegral/SliceCurvatures` | 5 | Space-Form Quermassintegrals: Smoothness and Curvatures of Hyperbolic Balls and de Sitter Slices |
| `Quermassintegral/SphereContraction` | 17 | Projective Gnomonic Contraction Family in $\mathbb{S}^{n+1}$ |
| `Quermassintegral/SphereContractionFamily` | 7 | Smooth Contraction Family, Curvature Bounds, and Positivity of Volume & Area in $\mathbb{S}^{n+1}$ |
| `Quermassintegral/SphereContractionLimits` | 2 | Asymptotic Contraction Limits of Spherical Volume, Area, and Curvature Integrals |
| `Quermassintegral/SphereGnomonicDuality` | 23 | Space-Form Quermassintegrals: Spherical Isometry Invariance & Projective Contraction |
| `Quermassintegral/SphereProfiles` | 21 | Space-Form Quermassintegrals: Curvature Integrals, Profiles, and Duality |
| `Quermassintegral/VariationalAlgebra` | 21 | Space-Form Quermassintegrals: Variational Algebra, Recurrence Expansions, and Duality Constants |
| `RadialArea/Conformal` | 3 | Conformal Hausdorff Measure and Weighted Radial Integrals |
| `RadialArea/Hyperbolic` | 23 | Hyperbolic Radial Volume, Surface Area, and Radial Angle Comparison |
| `RadialArea/Sphere` | 20 | Spherical Radial Parametrization, Volume, Surface Area, and Angle Comparison |
| `RadialCalculus` | 91 | Radial Calculus for Constant-Curvature Space Forms |

### Blaschke's Rolling Theorem in Hyperbolic Space Forms

`PaperLib.Geometry.SpaceForm.BlaschkeRolling.Hyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/BlaschkeRolling/Hyperbolic.lean) · 6 public theorems · 2 definitions · 799 lines

Higher-dimensional slice reduction, curvature rescaling, Blaschke's rolling theorem, and explicit examples and counterexamples in constant-curvature hyperbolic spaces `SpaceForm.HyperbolicSpace n c` ($c < 0$, $n \ge 2$, $\lambda > 0$), proved uniformly across all three hyperbolic $\lambda$-ball regimes (geodesic balls $\lambda > \sqrt{-c}$, horoballs $\lambda = \sqrt{-c}$, and equidistant regions $0 < \lambda < \sqrt{-c}$).

**Main declarations**

- `SpaceForm.subset_hyperbolicLambdaBall_of_isLocallyLambdaConvex`, `SpaceForm.blaschke_rolling_hyperbolic`, `SpaceForm.isLocallyLambdaConvexHyperbolic_iff_isGloballyLambdaConvex`.
- `SpaceForm.hyperbolic_geodesicBall_blaschke_witness`, `SpaceForm.hyperbolic_largeBall_not_isLocallyLambdaConvex`, `SpaceForm.hyperbolic_horoballLens_blaschke_witness`: explicit examples and counterexamples on `HyperbolicSpace 2 (-1)` for geodesic balls, balls of strictly larger radius, and horoball lenses.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Howard 1999](https://doi.org/10.1007/s002290050186), *Blaschke's rolling theorem for manifolds with boundary*; [Koutroufiotis 1972](https://doi.org/10.1007/bf01304948), *On Blaschke's rolling theorems*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*


### Local $\lambda$-Convexity and Beltrami–Klein Support Geometry in Hyperbolic Space

`PaperLib.Geometry.SpaceForm.BlaschkeRolling.HyperbolicLocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/BlaschkeRolling/HyperbolicLocal.lean) · 22 public theorems · 3 definitions · 1,015 lines

Local and global $\lambda$-convexity definitions in constant-curvature hyperbolic spaces `SpaceForm.HyperbolicSpace n c` ($c < 0$, $n \ge 2$, $\lambda > 0$), Lorentz-isometry invariance, equivalence between local frontier containment and local body containment inside a supporting hyperbolic $\lambda$-ball, the Beltrami–Klein homeomorphism onto the open Euclidean unit ball, and local quadratic separation and unique Euclidean support points in Beltrami–Klein coordinates.

**Main declarations**

- `SpaceForm.IsLocallyLambdaConvexHyperbolic`, `SpaceForm.isLocallyLambdaConvexHyperbolic_def`, `SpaceForm.isLocallyLambdaConvexHyperbolic_iff`: local $\lambda$-convexity in `HyperbolicSpace n c`.
- `SpaceForm.IsGloballyLambdaConvexHyperbolic`, `SpaceForm.isGloballyLambdaConvexHyperbolic_def`, `SpaceForm.isGloballyLambdaConvexHyperbolic_iff`, `SpaceForm.IsGloballyLambdaConvexHyperbolic.isLocallyLambdaConvex`: global $\lambda$-convexity and its implication to local $\lambda$-convexity for closed sets.
- `SpaceForm.exists_unit_orth_one`, `SpaceForm.lorentzForm_ofLorentz`, `SpaceForm.isLocallyLambdaConvexHyperbolic_ofLorentz_image`: orthogonal unit tangent vectors and Lorentz-isometry invariance of `TauCeti.lorentzForm` and `IsLocallyLambdaConvexHyperbolic`.
- `SpaceForm.hyperbolicKleinHomeomorph`, `SpaceForm.hyperbolicKleinHomeomorph_def`, `SpaceForm.coe_hyperbolicKleinHomeomorph`, `SpaceForm.coe_toHyperboloid_hyperbolicKleinHomeomorph_symm`: Beltrami–Klein homeomorphism `HyperbolicSpace n (-1) ≃ₜ Metric.ball 0 1`.
- `SpaceForm.isLocallyLambdaConvexHyperbolic_iff_local_body`, `SpaceForm.closure_interior_eq_hyperbolic`: equivalence of local frontier and local body containment, and regularity `closure (interior K) = K` of hyperbolic convex bodies.
- `SpaceForm.mem_hyperbolicLambdaBall_klein`, `SpaceForm.klein_normal_and_strict_local`, `SpaceForm.inner_le_zero_of_klein_local`, `SpaceForm.linear_support_mem_frontier_euc`, `SpaceForm.klein_frontier_mem_hyperbolic_frontier`, `SpaceForm.strict_support_unique_klein`, `SpaceForm.supportPoint_continuousAt_euc`, `SpaceForm.lorentz_parseval_polar`, `SpaceForm.polar_master_w0_identity`: Beltrami–Klein quadratic support geometry, unique Euclidean support points, and Lorentz-polar Parseval and height-comparison identities.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Howard 1999](https://doi.org/10.1007/s002290050186), *Blaschke's rolling theorem for manifolds with boundary*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*; [Koutroufiotis 1972](https://doi.org/10.1007/bf01304948), *On Blaschke's rolling theorems*


### Two-Dimensional Polar Support Analysis and Planar Hyperbolic Blaschke Rolling

`PaperLib.Geometry.SpaceForm.BlaschkeRolling.HyperbolicPlanar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/BlaschkeRolling/HyperbolicPlanar.lean) · 1 public theorems · 5 definitions · 1,436 lines

Two-dimensional polar support-function calculus in Beltrami–Klein coordinates on `SpaceForm.HyperbolicSpace 2 (-1)` ($\mu > 0$), Lorentz Parseval and curvature-comparison identities, countable-exception Dini-slope monotonicity along the boundary support map, and the planar hyperbolic Blaschke rolling theorem across all three regimes (geodesic balls $\mu > 1$, horoballs $\mu = 1$, and equidistant regions $0 < \mu < 1$).

**Main declarations**

- `SpaceForm.subset_hyperbolicLambdaBall_finTwo`: two-dimensional unit-curvature hyperbolic Blaschke rolling containment theorem (`K ⊆ hyperbolicLambdaBall (-1) μ w`).

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Koutroufiotis 1972](https://doi.org/10.1007/bf01304948), *On Blaschke's rolling theorems*; [Howard 1999](https://doi.org/10.1007/s002290050186), *Blaschke's rolling theorem for manifolds with boundary*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*


### Blaschke's Rolling Theorem in Spherical Space Forms

`PaperLib.Geometry.SpaceForm.BlaschkeRolling.Sphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/BlaschkeRolling/Sphere.lean) · 11 public theorems · 7 definitions · 1,209 lines

Two-dimensional gnomonic rolling proof, higher-dimensional slice reduction, curvature rescaling, the full spherical Blaschke rolling theorem for spherical convex bodies in `SpaceForm.SphereSpace n c` ($n \ge 2$, $c > 0$, $\lambda > 0$), and examples and counterexamples (spherical $\lambda$-balls and lenses) on `SpaceForm.SphereSpace 2 1`.

**Main declarations**

- `SpaceForm.subset_sphereLambdaBall_of_isLocallyLambdaConvex`, `SpaceForm.blaschke_rolling_sphere`, `SpaceForm.isLocallyLambdaConvexSphere_iff_isGloballyLambdaConvex`: the spherical Blaschke rolling theorem for spherical convex bodies in `SphereSpace n c` ($n \ge 2$, $c > 0$, $\lambda > 0$).
- `SpaceForm.isGloballyLambdaConvexSphere_sphereLambdaBall`, `SpaceForm.isLocallyLambdaConvexSphere_sphereLambdaBall`, `SpaceForm.not_isLocallyLambdaConvexSphere_closedBall_gt`, `SpaceForm.isGloballyLambdaConvexSphere_inter_sphereLambdaBall`, `SpaceForm.isLocallyLambdaConvexSphere_inter_sphereLambdaBall`, `SpaceForm.sphereLambdaLens`, `SpaceForm.isGloballyLambdaConvexSphere_lens_sphereSpace`, `SpaceForm.isLocallyLambdaConvexSphere_lens_sphereSpace`, `SpaceForm.lens_sphereSpace_isLambdaConvexBody`: examples and counterexamples (spherical $\lambda$-balls, intersections, and lenses) on `SphereSpace 2 1`.

**Sources**: [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Koutroufiotis 1972](https://doi.org/10.1007/bf01304948), *On Blaschke's rolling theorems*; [Howard 1999](https://doi.org/10.1007/s002290050186), *Blaschke's rolling theorem for manifolds with boundary*; [Dekster 1995](https://doi.org/10.1007/bf01874495), *The Jung Theorem for spherical and hyperbolic spaces*


### Local $\lambda$-Convexity and Local Support Geometry on Spherical Space Forms

`PaperLib.Geometry.SpaceForm.BlaschkeRolling.SphereLocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/BlaschkeRolling/SphereLocal.lean) · 30 public theorems · 5 definitions · 790 lines

Local and global $\lambda$-convexity definitions, unit-sphere coordinate and curvature-rescaling helpers, equivalence between local frontier support and local body support, and local quadratic support convexity on `SpaceForm.SphereSpace n c` ($n \ge 2$, $c > 0$, $\lambda > 0$).

**Main declarations**

- `SpaceForm.IsLocallyLambdaConvexSphere`, `SpaceForm.isLocallyLambdaConvexSphere_def`, `SpaceForm.isLocallyLambdaConvexSphere_iff`: local $\lambda$-convexity on `SphereSpace n c`.
- `SpaceForm.IsGloballyLambdaConvexSphere`, `SpaceForm.isGloballyLambdaConvexSphere_def`, `SpaceForm.isGloballyLambdaConvexSphere_iff`, `SpaceForm.IsGloballyLambdaConvexSphere.isLocallyLambdaConvex`: global $\lambda$-convexity and its implication to local $\lambda$-convexity.
- `SpaceForm.projSphere`, `SpaceForm.coe_val_projSphere`, `SpaceForm.continuous_mkSphere`, `SpaceForm.continuous_sphereSpace_coe_val`, `SpaceForm.tendsto_sphereSpace_of_val`: unit-sphere projection and continuity helpers.
- `SpaceForm.toUnitSphere`, `SpaceForm.dist_toUnitSphere`, `SpaceForm.sphereLambdaRadius_one_div_sqrt`, `SpaceForm.toUnitSphere_sphereLambdaBall`, `SpaceForm.isSphereConvexBody_toUnitSphere_image`, `SpaceForm.isLocallyLambdaConvexSphere_toUnitSphere_image`: curvature rescaling to `SphereSpace n 1`.
- `SpaceForm.isLocallyLambdaConvexSphere_iff_local_body`: equivalence between local frontier and local body containment in a supporting spherical $\lambda$-ball.
- `SpaceForm.closure_interior_eq_of_isSphereConvexBody`: every spherical convex body equals the closure of its interior.
- `SpaceForm.inner_ge_cos_mul_of_local_sphereBall`: linearized support inequality implied by local containment in a supporting spherical $\lambda$-ball.
- `SpaceForm.convexOn_of_local_quadratic_support`, `SpaceForm.antitoneOn_of_convexOn_bddAbove_Ici`: convexity from local quadratic lower support and asymptotic monotonicity.

**Sources**: [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Koutroufiotis 1972](https://doi.org/10.1007/bf01304948), *On Blaschke's rolling theorems*; [Howard 1999](https://doi.org/10.1007/s002290050186), *Blaschke's rolling theorem for manifolds with boundary*; [Dekster 1995](https://doi.org/10.1007/bf01874495), *The Jung Theorem for spherical and hyperbolic spaces*


### Spherical Cutoff Integrals, Layer-Cake Comparison, and Cutoff Variation in Space Forms

`PaperLib.Geometry.SpaceForm.CutoffVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/CutoffVariation.lean) · 30 public theorems · 3 definitions · 1,464 lines

Flags: 1 formalization caveat

This module connects the radial cutoff surface-area and volume functionals `SpaceForm.cutoffArea` and `SpaceForm.cutoffVol` to spherical integrals against `(volume : Measure E).toSphere`, proves the Fubini layer-cake comparison engine for superlevel-dominated radial angle functions, and establishes the exact `s`-derivatives, lens area monotonicity, unique cutoff threshold `SpaceForm.cutoffThreshold`, and strict monotonicity of the area-constrained cutoff volume `SpaceForm.cutoffVolAtArea`.

**Main declarations**

- `SpaceForm.cutoffDist`, `SpaceForm.integral_areaDensity_cutoffDist_eq_cutoffArea`, `SpaceForm.integral_volDensity_cutoffDist_eq_cutoffVol`: spherical cutoff distance and exact spherical integral representations of `cutoffArea` and `cutoffVol`.
- `SpaceForm.integral_comp_eq_add_integral_superlevel`, `SpaceForm.cutoffVol_sub_ratioFn_mul_cutoffArea_le`, `SpaceForm.key_comparison_of_superlevel_le`: Fubini layer-cake formula and unified key comparison theorem for superlevel-dominated measurable angle functions (covering both `b(s) > 0` and the equidistant endpoint `b(s) = 0`).
- `SpaceForm.hasDerivAt_volDensity_s_antideriv`, `SpaceForm.hasDerivAt_areaDensity_s_antideriv`, `SpaceForm.hasDerivAt_cutoffArea_s`, `SpaceForm.hasDerivAt_cutoffVol_s`, `SpaceForm.strictMonoOn_cutoffArea_pi_div_two`, `SpaceForm.continuousOn_cutoffArea_pi_div_two`: total-derivative identities, exact `s`-derivatives of `cutoffArea` and `cutoffVol`, and continuity/strict monotonicity of lens surface area in the inradius.
- `SpaceForm.existsUnique_cutoffThreshold`, `SpaceForm.cutoffThreshold`, `SpaceForm.cutoffVolAtArea`, `SpaceForm.hasDerivAt_cutoffThreshold`, `SpaceForm.hasDerivAt_cutoffVolAtArea`, `SpaceForm.strictMonoOn_cutoffVolAtArea`: unique area-matching cutoff threshold, its derivative, and strict monotonicity of the area-constrained cutoff volume.

**Sources**: [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*


### Unified $\lambda$-Balls, Metric Inradius, and Carathéodory Touching Lemmas in Space Forms

`PaperLib.Geometry.SpaceForm.LambdaBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/LambdaBall.lean) · 52 public theorems · 13 definitions · 1,357 lines

Unified $\lambda$-balls across all three constant-curvature space forms ($\mathbb{R}^n$, $\mathbb{S}^n(c)$ for $c > 0$, and $\mathbb{H}^n(c)$ for $c < 0$), their three hyperbolic regimes (geodesic balls, horoballs, equidistant regions), geodesic ball closures, metric inradius and existence of inscribed balls, and the Carathéodory touching lemmas for maximal inscribed balls.

**Main declarations**

- Euclidean & spherical $\lambda$-balls: `SpaceForm.euclideanLambdaRadius`, `SpaceForm.euclideanLambdaBall`, `SpaceForm.curvatureCosine_zero_euclideanLambdaRadius`, `SpaceForm.sphereLambdaRadius`, `SpaceForm.sphereLambdaRadius_pos`, `SpaceForm.sphereLambdaRadius_lt_pi_div_two_sqrt`, `SpaceForm.curvatureCosine_sphereLambdaRadius`, `SpaceForm.sphereLambdaBall`, `SpaceForm.mem_sphereLambdaBall_iff_inner`, `SpaceForm.isSphereConvex_sphereLambdaBall`, `SpaceForm.isSphereConvexBody_sphereLambdaBall`, `SpaceForm.SphereSpace.ofLinearIsometryEquiv_sphereLambdaBall`.
- Hyperbolic $\lambda$-balls (three regimes & Lorentz invariance): `SpaceForm.IsHyperbolicLambdaParam`, `SpaceForm.hyperbolicLambdaBall`, `SpaceForm.isClosed_hyperbolicLambdaBall`, `SpaceForm.isHyperbolicConvex_hyperbolicLambdaBall`, `SpaceForm.hyperbolicLambdaRadius`, `SpaceForm.equidistantRadius`, `SpaceForm.curvatureCosine_hyperbolicLambdaRadius`, `SpaceForm.frontier_hyperbolicLambdaBall`, `SpaceForm.hyperbolicLambdaBall_eq_closedBall`, `SpaceForm.closedBall_eq_hyperbolicLambdaBall`, `SpaceForm.hyperbolicLambdaBall_horoball_iff`, `SpaceForm.hyperbolicLambdaBall_equidistant_iff`, `SpaceForm.HyperbolicSpace.isHyperbolicLambdaParam_ofLorentz`, `SpaceForm.HyperbolicSpace.ofLorentz_image_hyperbolicLambdaBall`.
- Metric inradius, ball closures, and inscribed balls: `SpaceForm.inradius`, `SpaceForm.inradius_nonneg`, `SpaceForm.inradius_mono`, `SpaceForm.le_inradius_of_closedBall_subset`, `SpaceForm.inradius_image_isometryEquiv`, `SpaceForm.bddAbove_inradius_set_of_ne_univ`, `SpaceForm.exists_inscribed_openBall`, `SpaceForm.exists_inscribed_ball`, `SpaceForm.closure_ball_eq_closedBall_sphereSpace`, `SpaceForm.closure_ball_eq_closedBall_hyperbolicSpace`.
- Carathéodory touching lemmas & non-vacuity witnesses: `SpaceForm.exists_finset_not_subset_openHemisphere`, `SpaceForm.exists_finset_touching_euclidean`, `SpaceForm.sphereEquatorialLift`, `SpaceForm.sphereNorthExp`, `SpaceForm.exists_finset_touching_sphere`, `SpaceForm.hyperbolicOriginExp`, `SpaceForm.exists_finset_touching_hyperbolic`, `SpaceForm.sphereLambdaBall_witness`, `SpaceForm.hyperbolicLambdaBall_three_regimes_witness`, `SpaceForm.inradius_closedBall_hyperbolic_witness`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Böröczky, Jr 2004](https://doi.org/10.1017/cbo9780511546587), *Finite Packing and Covering*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*; [Dekster 1995](https://doi.org/10.1007/bf01874495), *The Jung Theorem for spherical and hyperbolic spaces*; [Howard 1999](https://doi.org/10.1007/s002290050186), *Blaschke's rolling theorem for manifolds with boundary*


### Lambert Azimuthal Equal-Area Projections of Constant-Curvature Surfaces

`PaperLib.Geometry.SpaceForm.LambertProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/LambertProjection.lean) · 49 public theorems · 11 definitions · 1,484 lines

Flags: 4 formalization caveats

Explicit spherical and hyperbolic Lambert azimuthal equal-area projections between the Euclidean plane `EuclideanSpace ℝ (Fin 2)` and the two-dimensional constant-curvature model spaces `SpaceForm.SphereSpace 2 c` ($c > 0$) and `SpaceForm.HyperbolicSpace 2 c` ($c < 0$), together with explicit inverses, geodesic radial distance formulas, $\mathrm{O}(2)$-equivariance, exact $2$-dimensional Euclidean Hausdorff measure preservation on all measurable subsets via factorization through stereographic/Poincaré conformal charts and Jacobian cancellation, and flat curvature limits as $c \to 0$.

**Main declarations**

- **Spherical Lambert projection (`c > 0`)**: `SpaceForm.sphereLambert`, `SpaceForm.sphereLambert_def`, `SpaceForm.coe_val_sphereLambert`, `SpaceForm.sphereLambert_zero`, `SpaceForm.sphereLambert_ne_northPole`, `SpaceForm.sphereLambertInv`, `SpaceForm.sphereLambertInv_def`, `SpaceForm.sphereLambertInv_neg_northPole`, `SpaceForm.norm_sphereLambertInv_lt`, `SpaceForm.sphereLambertInv_sphereLambert`, `SpaceForm.sphereLambert_sphereLambertInv`, `SpaceForm.injectiveOn_sphereLambert`, `SpaceForm.continuousOn_sphereLambert`, `SpaceForm.continuousOn_sphereLambertInv`, `SpaceForm.measurable_sphereLambert`, `SpaceForm.measurable_sphereLambertInv`, `SpaceForm.dist_neg_northPole_sphereLambert`, `SpaceForm.sphereEquatorialIsometry`, `SpaceForm.sphereLambert_ofLinearIsometryEquiv`, `SpaceForm.euclideanHausdorffMeasure_sphereLambert_image`, `SpaceForm.map_volume_restrict_sphereLambert`.
- **Hyperbolic Lambert projection (`c < 0`)**: `SpaceForm.hyperbolicLambert`, `SpaceForm.hyperbolicLambert_def`, `SpaceForm.coe_toHyperboloid_hyperbolicLambert`, `SpaceForm.hyperbolicLambert_zero`, `SpaceForm.hyperbolicLambertInv`, `SpaceForm.hyperbolicLambertInv_def`, `SpaceForm.hyperbolicLambertInv_origin`, `SpaceForm.hyperbolicLambertInv_hyperbolicLambert`, `SpaceForm.hyperbolicLambert_hyperbolicLambertInv`, `SpaceForm.hyperbolicLambertEquiv`, `SpaceForm.dist_origin_hyperbolicLambert`, `SpaceForm.dist_origin_hyperbolicLambert_eq_arcosh`, `SpaceForm.hyperbolicLambert_ofSpatialIsometry`, `SpaceForm.euclideanHausdorffMeasure_hyperbolicLambert_image`, `SpaceForm.map_volume_hyperbolicLambert`.
- **Curvature $c \to 0$ limits**: `SpaceForm.tendsto_toScaledSphere_sphereLambert`, `SpaceForm.tendsto_hyperbolicLambert_zero`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*; [Dekster 1995](https://doi.org/10.1007/bf01874495), *The Jung Theorem for spherical and hyperbolic spaces*


### Constant-Curvature Space-Form Metric Models, Geodesic Convexity, and Isometries

`PaperLib.Geometry.SpaceForm.ModelMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/ModelMetric.lean) · 60 public theorems · 21 definitions · 1,281 lines

Intrinsic constant-curvature metric models `SpaceForm.SphereSpace n c` ($\mathbb{S}^n(c)$, $c > 0$) and `SpaceForm.HyperbolicSpace n c` ($\mathbb{H}^n(c)$, $c < 0$), their Hausdorff measure identifications, geodesic convexity and convex bodies, and transitive isometries.

**Main declarations**

- `SpaceForm.SphereSpace`, `SpaceForm.SphereSpace.scale`, `SpaceForm.SphereSpace.northPole`, `SpaceForm.SphereSpace.cos_sqrt_mul_dist`, `SpaceForm.SphereSpace.dist_le_pi_div_sqrt`, `SpaceForm.SphereSpace.toSphereHomeomorph`, `SpaceForm.SphereSpace.toScaledSphere`, `SpaceForm.euclideanHausdorffMeasure_sphereSpace_eq`.
- `SpaceForm.HyperbolicSpace`, `SpaceForm.HyperbolicSpace.scale`, `SpaceForm.HyperbolicSpace.origin`, `SpaceForm.HyperbolicSpace.toHyperboloid`, `SpaceForm.HyperbolicSpace.cosh_sqrt_neg_mul_dist`, `SpaceForm.HyperbolicSpace.homeomorphEuclidean`, `SpaceForm.HyperbolicSpace.continuous_coe_toHyperboloid`, `SpaceForm.HyperbolicSpace.toUnitHyperbolic`, `SpaceForm.euclideanHausdorffMeasure_hyperbolicSpace_eq`.
- `SpaceForm.sphereGeodesicSegment`, `SpaceForm.IsSphereConvex`, `SpaceForm.IsSphereConvexBody`, `SpaceForm.sphereGnomonic`, `SpaceForm.isSphereConvex_iff_convex_gnomonic`, `SpaceForm.hyperbolicGeodesicSegment`, `SpaceForm.IsHyperbolicConvex`, `SpaceForm.isHyperbolicConvex_iff_convex_klein`, `SpaceForm.IsHyperbolicConvexBody`.
- `SpaceForm.SphereSpace.ofLinearIsometryEquiv`, `SpaceForm.SphereSpace.exists_isometry_to_northPole`, `SpaceForm.SphereSpace.isSphereConvex_ofLinearIsometryEquiv_image`, `SpaceForm.HyperbolicSpace.ofLorentz`, `SpaceForm.HyperbolicSpace.ofSpatialIsometry`, `SpaceForm.HyperbolicSpace.exists_isometry_to_origin`, `SpaceForm.HyperbolicSpace.isHyperbolicConvex_ofLorentz_image`.
- `SpaceForm.isSphereConvex_closedBall`, `SpaceForm.isSphereConvexBody_closedBall`, `SpaceForm.isHyperbolicConvex_closedBall`, `SpaceForm.isHyperbolicConvexBody_closedBall`, and non-vacuity witnesses on `SphereSpace 2 1` and `HyperbolicSpace 2 (-1)`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*; [Dekster 1995](https://doi.org/10.1007/bf01874495), *The Jung Theorem for spherical and hyperbolic spaces*


### Space-Form Quermassintegrals: Smoothness and Curvatures of Euclidean and Spherical Balls

`PaperLib.Geometry.SpaceForm.Quermassintegral.BallCurvatures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/BallCurvatures.lean) · 16 public theorems · 1 definitions · 1,037 lines

Proofs under standard Lean axioms of shared differential-geometric chart helpers and that geodesic balls in $\mathbb{R}^{n+1}$ and $\mathbb{S}^{n+1}$ are smooth bounded domains with constant principal curvatures equal to $r^{-1}$ and $\cot r$, respectively.

**Main declarations**

- `SpaceForm.isSmoothEuclideanDomain_geodesicBall`, `SpaceForm.euclideanPrincipalCurvatures_geodesicBall`.
- `SpaceForm.isSmoothSphereDomain_geodesicBall`, `SpaceForm.spherePrincipalCurvatures_geodesicBall`.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Reilly 1973](https://doi.org/10.4310/jdg/1214431802), *Variational properties of functions of the mean curvatures for hypersurfaces in space forms*; [do Carmo & Warner 1970](https://doi.org/10.4310/jdg/1214429378), *Rigidity and convexity of hypersurfaces in spheres*


### Space-Form Quermassintegrals: Beltrami-Boost Invariance

`PaperLib.Geometry.SpaceForm.Quermassintegral.BeltramiBoost` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/BeltramiBoost.lean) · 8 public theorems · 0 definitions · 929 lines

Proofs under standard Lean axioms that Beltrami Lorentz boosts $L_{\tilde{z}} \in \mathrm{SO}^+(1, n + 1)$:

1. Preserve smoothness, connectedness, principal curvatures, and all hyperbolic quermassintegrals $W_m$ ($0 \le m \le n$) on smooth bounded domains in $\mathbb{H}^{n+1}$;
2. Act Lorentz-equivariantly on the upper boundary graph of the hyperbolic-to-de Sitter polar dual $\mathrm{hypDeSitterDual}(K)$ when both $e_0$ and $z$ lie in $\mathrm{int}(K)$.

**Main declarations**

- `SpaceForm.hypPrincipalCurvatures_eq_of_isHypBoundaryChart`: chart-independence of `hypPrincipalCurvatures`.
- `SpaceForm.isHypStrictConvex_beltramiBoostHyp_image`, `SpaceForm.hypCurvIntegral_beltramiBoostHyp_image`, `SpaceForm.hypQuermass_beltramiBoostHyp_image`: hyperbolic strict convexity, curvature-integral, and quermassintegral invariance under `beltramiBoostHyp`.
- `SpaceForm.deSitterUpperGraph_hypDeSitterDual_beltramiBoostHyp`: Lorentz-equivariance of the upper boundary of `hypDeSitterDual` when both `origin` and `z` lie in `interior K`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Gerhardt 2011](https://doi.org/10.4310/jdg/1335207376), *Inverse curvature flows in hyperbolic space*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*; [Andrews, Hu & Li 2020](https://doi.org/10.1016/j.aim.2020.107393), *Harmonic mean curvature flow and geometric inequalities*


### Space-Form Quermassintegrals: De Sitter Warped-Product Volume Invariance under Beltrami Boosts

`PaperLib.Geometry.SpaceForm.Quermassintegral.BeltramiBoostVol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/BeltramiBoostVol.lean) · 2 public theorems · 3 definitions · 1,492 lines

Proof under standard Lean axioms that the de Sitter warped-product volume $\mathrm{deSitterVol}$ of a smooth spacelike coordinate slab is invariant whenever its upper boundary graph is mapped to another smooth spacelike graph by a Beltrami boost $L_w \in \mathrm{SO}^+(1, n + 1)$ ($n \ge 1$).

**Main declarations**

- `SpaceForm.integral_toSphere_fderiv_sub_nsmul_eq_zero`: spherical tangential divergence identity.
- `SpaceForm.deSitterVol_eq_of_upperGraph_beltramiBoost`: invariance of `deSitterVol` between smooth spacelike coordinate slabs whose upper graphs are related by `beltramiBoost`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Gerhardt 2011](https://doi.org/10.4310/jdg/1335207376), *Inverse curvature flows in hyperbolic space*; [Solanes & Teufel 2005](https://doi.org/10.1007/s00229-005-0588-8), *Integral geometry in constant curvature Lorentz spaces*


### Space-Form Quermassintegrals: Boundary Chart Reparametrization and Spectral Bounds

`PaperLib.Geometry.SpaceForm.Quermassintegral.BoundaryChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/BoundaryChart.lean) · 7 public theorems · 0 definitions · 832 lines

Shared differential-geometric and linear-algebraic utilities (under standard Lean axioms) for constructing orthonormal-at-0 spherical and hyperbolic boundary charts (`IsSphereBoundaryChart`, `IsHypBoundaryChart`) from smooth hypersurface immersions and for bounding principal curvatures under congruent second fundamental forms.

**Main declarations**

- `SpaceForm.orthonormalizeLinearMap`: orthonormalizes an injective linear map from `EuclideanSpace ℝ (Fin n)` into a finite-dimensional inner product space.
- `SpaceForm.isSphereBoundaryChart_of_immersion`: constructs an `IsSphereBoundaryChart` from a smooth spherical hypersurface immersion and unit normal field.
- `SpaceForm.isHypBoundaryChart_of_immersion`: constructs an `IsHypBoundaryChart` from a smooth hyperbolic hypersurface immersion and unit normal field.
- `SpaceForm.pos_eigenvalues_of_congruent_form`, `SpaceForm.eigenvalues_le_of_quad_le`: positivity and upper bounds for eigenvalues of self-adjoint operators under congruent forms.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Reilly 1973](https://doi.org/10.4310/jdg/1214431802), *Variational properties of functions of the mean curvatures for hypersurfaces in space forms*; [do Carmo & Warner 1970](https://doi.org/10.4310/jdg/1214429378), *Rigidity and convexity of hypersurfaces in spheres*


### Space-Form Quermassintegrals, Polar Duals, Mean Radii, and De Sitter Conjecture

`PaperLib.Geometry.SpaceForm.Quermassintegral.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/Defs.lean) · 83 public theorems · 90 definitions · 1,187 lines

Flags: 8 formalization caveats · states conjecture(s)

Foundational canonical definitions for smooth bounded domains, outward/future unit normals, Weingarten operators, principal curvatures, Gårding convexity cones, inductive quermassintegrals $W_k$, model ball/slice profiles $f_k$, mean radii $\zeta_k$, Beltrami boosts, polar duals, smooth 1-parameter families, and the open de Sitter quermassintegral conjecture across $\mathbb{S}^{n+1}$, $\mathbb{R}^{n+1}$, $\mathbb{H}^{n+1}$, and $\mathbb{S}_+^{n,1}$.

**Main declarations**

- **Ambient spaces & model regions**: `SpaceForm.SphereAmbient`, `SpaceForm.HypAmbient`, `SpaceForm.EuclideanAmbient`, `SpaceForm.DeSitterAmbient`, `SpaceForm.deSitterUpper`, `SpaceForm.deSitterUpperClosure`, `SpaceForm.deSitterCauchySlice`, `SpaceForm.deSitterCoordPt`, `SpaceForm.deSitterCoordSlab`, `SpaceForm.deSitterUpperGraph`, `SpaceForm.deSitterCoordSlabConst`, `SpaceForm.deSitterCoordSlice`, `SpaceForm.sphereOpenHemisphere`, `SpaceForm.sphereGeodesicBall`, `SpaceForm.hypGeodesicBall`, `SpaceForm.euclideanGeodesicBall`, `SpaceForm.beltramiBoost`.
- **Smooth domains, Weingarten operators, principal curvatures, and convexity**: `SpaceForm.lorentzWeingarten`, `SpaceForm.IsEuclideanBoundaryChart`, `SpaceForm.IsSphereBoundaryChart`, `SpaceForm.IsHypBoundaryChart`, `SpaceForm.IsDeSitterGraphChart`, `SpaceForm.IsSmoothEuclideanDomain`, `SpaceForm.IsSmoothSphereDomain`, `SpaceForm.IsSmoothHypDomain`, `SpaceForm.IsSmoothDeSitterGraph`, `SpaceForm.IsSmoothDeSitterDomain`, `SpaceForm.euclideanUnitNormal`, `SpaceForm.sphereUnitNormal`, `SpaceForm.hypUnitNormal`, `SpaceForm.deSitterGraphUnitNormal`, `SpaceForm.deSitterUnitNormal`, `SpaceForm.euclideanPrincipalCurvatures`, `SpaceForm.spherePrincipalCurvatures`, `SpaceForm.hypPrincipalCurvatures`, `SpaceForm.deSitterPrincipalCurvatures`, `SpaceForm.IsInGardingCone`, `SpaceForm.IsEuclideanMConvex`, `SpaceForm.IsEuclideanStrictConvex`, `SpaceForm.IsSphereMConvex`, `SpaceForm.IsSphereStrictConvex`, `SpaceForm.IsHypMConvex`, `SpaceForm.IsHypStrictConvex`, `SpaceForm.IsHypHConvex`, `SpaceForm.IsHypStarshaped`, `SpaceForm.IsDeSitterMConvex`, `SpaceForm.IsDeSitterStrictConvex`, `SpaceForm.IsDeSitterSubUnitConvex`.
- **Measures, curvature integrals, quermassintegrals, profiles, and mean radii**: `SpaceForm.euclideanVol`, `SpaceForm.euclideanArea`, `SpaceForm.euclideanCurvIntegral`, `SpaceForm.euclideanQuermass`, `SpaceForm.sphereVol`, `SpaceForm.sphereArea`, `SpaceForm.sphereCurvIntegral`, `SpaceForm.sphereQuermass`, `SpaceForm.hypVol`, `SpaceForm.hypArea`, `SpaceForm.hypCurvIntegral`, `SpaceForm.hypQuermass`, `SpaceForm.deSitterRadialHeight`, `SpaceForm.sphereRadialExt`, `SpaceForm.sphereGradNorm`, `SpaceForm.deSitterTilt`, `SpaceForm.deSitterVol`, `SpaceForm.deSitterArea`, `SpaceForm.deSitterCurvIntegral`, `SpaceForm.deSitterQuermass`, `SpaceForm.euclideanBallProfile`, `SpaceForm.sphereBallProfile`, `SpaceForm.hypBallProfile`, `SpaceForm.deSitterSliceProfile`, `SpaceForm.euclideanMeanRadius`, `SpaceForm.sphereMeanRadius`, `SpaceForm.hypMeanRadius`, `SpaceForm.deSitterMeanRadius`.
- **Polar duals, benchmark predicates, smooth families, and open conjecture**: `SpaceForm.sphereDual`, `SpaceForm.hypDeSitterDual`, `SpaceForm.deSitterHypDual`, `SpaceForm.euclideanDual`, `SpaceForm.IsEuclideanGeodesicBall`, `SpaceForm.IsSphereGeodesicBall`, `SpaceForm.IsHypGeodesicBall`, `SpaceForm.IsIsometricDeSitterSlice`, `SpaceForm.IsSmoothEuclideanFamily`, `SpaceForm.IsSmoothSphereFamily`, `SpaceForm.IsSmoothHypFamily`, `SpaceForm.IsSmoothDeSitterFamily`, `SpaceForm.DeSitterQuermassConjectureAt`, `SpaceForm.DeSitterQuermassConjecture`.

**Literature-linked results**

- *conjecture, exact match* — Open de Sitter quermassintegral conjecture at fixed indices (n, l, k) bounding W_k(K) &lt;= f_k(zeta_l(K)) with coordinate-slice rigidity for (k - 1)-convex spacelike domains. (1 declaration; Hu & Li 2022; Gerhardt 2011)
- *conjecture, exact match* — Open global de Sitter quermassintegral conjecture asserting DeSitterQuermassConjectureAt n l k across all dimensions n >= 1 and orders 0 &lt;= l &lt; k &lt;= n. (1 declaration; Hu & Li 2022; Gerhardt 2011)

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Andrews, Chow, Guenther & Langford 2020](https://doi.org/10.1090/gsm/206), *Extrinsic Geometric Flows*; [Hu & Li 2022](https://doi.org/10.1090/tran/8628), *Geometric inequalities for static convex domains in hyperbolic space*; [Gerhardt 2011](https://doi.org/10.4310/jdg/1335207376), *Inverse curvature flows in hyperbolic space*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*; [Guan & Li 2009](https://doi.org/10.1016/j.aim.2009.03.005), *The quermassintegral inequalities for k-convex starshaped domains*


### Space-Form Quermassintegrals: Hyperbolic and de Sitter Polar Duality of Balls and Slices

`PaperLib.Geometry.SpaceForm.Quermassintegral.DualBalls` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/DualBalls.lean) · 3 public theorems · 0 definitions · 507 lines

Characterizations (under standard Lean axioms) of the polar duals `hypDeSitterDual` and `deSitterHypDual` on hyperbolic geodesic balls and isometric de Sitter slices.

**Main declarations**

- `SpaceForm.hypDeSitterDual_geodesicBall_origin`, `SpaceForm.hypDeSitterDual_geodesicBall`
- `SpaceForm.deSitterHypDual_of_isIsometricSlice`

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Gerhardt 2011](https://doi.org/10.4310/jdg/1335207376), *Inverse curvature flows in hyperbolic space*; [Hu & Li 2022](https://doi.org/10.1090/tran/8628), *Geometric inequalities for static convex domains in hyperbolic space*


### Space-Form Quermassintegrals: Euclidean Firey and Heil–Lutwak Blaschke–Santaló Inequalities

`PaperLib.Geometry.SpaceForm.Quermassintegral.EuclideanFirey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/EuclideanFirey.lean) · 5 public theorems · 4 definitions · 768 lines

Unconditional formalization (under standard Lean axioms) of the Euclidean Firey critical-sum Blaschke–Santaló inequality ($i + j = n$) and the supercritical Heil–Lutwak Blaschke–Santaló inequality ($i + j \ge n$) via orthogonal projection averaging, polar duality, Kubota's formula, and Alexandrov–Fenchel log-concavity of mixed quermassintegrals.

**Main declarations**

- `SpaceForm.zero_mem_interior_neg_vadd`, `SpaceForm.euclideanPolarAt`, `SpaceForm.euclideanPolarAt_def`, `SpaceForm.coe_euclideanPolarAt`: Euclidean polar dual `K_z^*` as a bundled `ConvexBody`.
- `SpaceForm.firey_quermass_blaschkeSantalo`: Euclidean Firey critical-sum Blaschke–Santaló inequality ($i + j = n$).
- `SpaceForm.heilLutwak_quermass_blaschkeSantalo`: Heil–Lutwak supercritical Euclidean Blaschke–Santaló inequality ($i + j \ge n$).

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Firey 1961](https://doi.org/10.4153/cjm-1961-037-0), *Polar Means of Convex Bodies and a Dual to the Brunn-Minkowski Theorem*; [Lutwak 1975](https://doi.org/10.2140/pjm.1975.58.531), *Dual mixed volumes*


### Space-Form Quermassintegrals: Hyperbolic & de Sitter Profiles and Double-Factorial Limits

`PaperLib.Geometry.SpaceForm.Quermassintegral.HyperbolicProfiles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/HyperbolicProfiles.lean) · 30 public theorems · 2 definitions · 1,194 lines

Derivations under standard Lean axioms of derivatives, continuity, strict monotonicity, asymptotic limits, center/isometry invariance, and inverse mean-radius evaluations for the hyperbolic geodesic-ball profiles `hypBallProfile` and de Sitter coordinate-slice profiles `deSitterSliceProfile`, together with the closed-form double-factorial limit constants `sphereHalfLimit` and `deSitterZeroLimit`.

**Main declarations**

- **Hyperbolic profiles & mean radii**: `SpaceForm.hasDerivAt_hypBallProfile`, `SpaceForm.continuousOn_hypBallProfile`, `SpaceForm.strictMonoOn_hypBallProfile`, `SpaceForm.tendsto_hypBallProfile_atTop`, `SpaceForm.hypQuermass_geodesicBall`, `SpaceForm.hypMeanRadius_geodesicBall`, `SpaceForm.apply_hypBallProfile_meanRadius`, `SpaceForm.hasDerivWithinAt_hypMeanRadius`, `SpaceForm.hasDerivAt_hypMeanRadius`, `SpaceForm.tendsto_hypMeanRadius_zero`.
- **De Sitter profiles & mean radii**: `SpaceForm.hasDerivAt_deSitterSliceProfile`, `SpaceForm.continuousOn_deSitterSliceProfile`, `SpaceForm.strictMonoOn_deSitterSliceProfile`, `SpaceForm.tendsto_deSitterSliceProfile_atTop`, `SpaceForm.deSitterQuermass_coordSlabConst`, `SpaceForm.deSitterMeanRadius_coordSlabConst`, `SpaceForm.apply_deSitterSliceProfile_meanRadius`.
- **Double-factorial limits**: `SpaceForm.roundSphereVolume_succ_div`, `SpaceForm.sphereHalfLimit`, `SpaceForm.tendsto_sphereBallProfile_nhdsLT_pi_div_two`, `SpaceForm.deSitterZeroLimit`, `SpaceForm.tendsto_deSitterSliceProfile_nhdsGT_zero`.

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*; [Gerhardt 2011](https://doi.org/10.4310/jdg/1335207376), *Inverse curvature flows in hyperbolic space*; [Hu & Li 2022](https://doi.org/10.1090/tran/8628), *Geometric inequalities for static convex domains in hyperbolic space*


### Space-Form Quermassintegrals: Model Balls, Beltrami Boosts, and Volumes

`PaperLib.Geometry.SpaceForm.Quermassintegral.ModelBalls` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/ModelBalls.lean) · 26 public theorems · 3 definitions · 749 lines

Foundational theory (under standard Lean axioms) for geodesic balls and coordinate slabs in `PaperLib.Geometry.SpaceForm.Quermassintegral.Defs`: algebraic properties of Beltrami boosts, and exact volumes and surface areas of geodesic balls in $\mathbb{R}^{n+1}$, $\mathbb{S}^{n+1}$, and $\mathbb{H}^{n+1}$ and coordinate slabs in $\overline{\mathbb{S}_+^{n,1}}$.

**Main declarations**

- **Beltrami boosts**: `SpaceForm.hypReflect`, `SpaceForm.lorentzForm_beltramiBoost`, `SpaceForm.beltramiBoost_mem_deSitterSpace_iff`, `SpaceForm.beltramiBoost_mem_hyperboloid_iff`, `SpaceForm.beltramiBoost_comp_hypReflect`, `SpaceForm.beltramiBoost_origin`, `SpaceForm.beltramiBoostHyp`, `SpaceForm.beltramiBoostHyp_image_geodesicBall_origin`.
- **Volumes and areas of balls and slabs**: `SpaceForm.roundSphereVolume_eq_unitSphereArea`, `SpaceForm.toSphere_volume_univ_toReal`, `SpaceForm.euclideanVol_geodesicBall`, `SpaceForm.euclideanArea_geodesicBall`, `SpaceForm.sphereVol_geodesicBall`, `SpaceForm.sphereArea_geodesicBall`, `SpaceForm.hypVol_geodesicBall`, `SpaceForm.hypArea_geodesicBall`, `SpaceForm.deSitterRadialHeight_coordSlab`, `SpaceForm.deSitterVol_coordSlabConst`, `SpaceForm.deSitterArea_coordSlabConst`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*; [Gerhardt 2011](https://doi.org/10.4310/jdg/1335207376), *Inverse curvature flows in hyperbolic space*


### Space-Form Quermassintegrals: Conjecture Consequences and Sharpness Witnesses

`PaperLib.Geometry.SpaceForm.Quermassintegral.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/Sharpness.lean) · 7 public theorems · 2 definitions · 596 lines

Conditional monotonicity/specialization theorems (under standard Lean axioms) for `SpaceForm.DeSitterQuermassConjecture` paired with exact base-case and sharpness counterexamples:

- Closed-hemisphere spherical dual degeneracy (`sphereDual B_{π/2} = {-z}` of zero volume) and emptiness of `sphereDual B_r` for `r ∈ (π/2, π)`.
- Dimension sharpness (`n < 3` precludes `3 ≤ n` and truncates `n - 3` to `0`).
- Smooth non-convex spacelike curve $\rho(\theta) = \frac{1}{10} + \frac{1}{20}\cos(10\theta)$ in $\mathbb{S}_+^{1,1}$ satisfying `IsSmoothDeSitterGraph ρ` yet $W_1(K) < \pi = f_1(0)$.

**Main declarations**

- `SpaceForm.deSitterQuermassConjecture_at`, `SpaceForm.deSitterQuermassConjectureAt_of_stronger_convexity`: conditional (in Lean with standard axioms) consequences of `SpaceForm.DeSitterQuermassConjecture`.
- `SpaceForm.sphereDual_closedHemisphere_sharpness`, `SpaceForm.sphereDual_gt_pi_div_two_empty`, `SpaceForm.dimension_sharpness_lt_three`: spherical dual and dimension sharpness witnesses.
- `SpaceForm.wavyDeSitterNonConvexProfile`, `SpaceForm.isSmoothDeSitterGraph_wavyDeSitterNonConvexProfile`, `SpaceForm.deSitterQuermass_one_wavyDeSitterNonConvex_lt`: non-convex spacelike area-threshold counterexample in $\mathbb{S}_+^{1,1}$.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Gerhardt 2000](https://doi.org/10.1512/iumj.2000.49.1861), *Hypersurfaces of prescribed curvature in Lorentzian manifolds*; [Hu & Li 2022](https://doi.org/10.1090/tran/8628), *Geometric inequalities for static convex domains in hyperbolic space*; [Solanes & Teufel 2005](https://doi.org/10.1007/s00229-005-0588-8), *Integral geometry in constant curvature Lorentz spaces*


### Space-Form Quermassintegrals: Smoothness and Curvatures of Hyperbolic Balls and de Sitter Slices

`PaperLib.Geometry.SpaceForm.Quermassintegral.SliceCurvatures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/SliceCurvatures.lean) · 5 public theorems · 0 definitions · 703 lines

Proofs under standard Lean axioms that geodesic balls in $\mathbb{H}^{n+1}$ and constant-height coordinate slabs in $\overline{\mathbb{S}_+^{n,1}}$ are smooth bounded domains with constant principal curvatures equal to $\coth r$ and $\tanh s$, respectively.

**Main declarations**

- `SpaceForm.isSmoothHypDomain_geodesicBall`, `SpaceForm.hypPrincipalCurvatures_geodesicBall`.
- `SpaceForm.isSmoothDeSitterGraph_const`, `SpaceForm.isSmoothDeSitterDomain_coordSlabConst`, `SpaceForm.deSitterPrincipalCurvatures_coordSlabConst`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Gerhardt 2011](https://doi.org/10.4310/jdg/1335207376), *Inverse curvature flows in hyperbolic space*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*


### Projective Gnomonic Contraction Family in $\mathbb{S}^{n+1}$

`PaperLib.Geometry.SpaceForm.Quermassintegral.SphereContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/SphereContraction.lean) · 17 public theorems · 2 definitions · 1,472 lines

Flags: 1 formalization caveat

For a smooth strictly convex body $K_0$ contained in the open northern hemisphere $\mathcal{H}(e_{\mathrm{last}}) \subset \mathbb{S}^{n+1}$ with interior point $x_0 = g^{-1}(y_0) \in \mathrm{int}(K_0)$, the projective contraction maps $f_s(x) = \|L_{s, y_0}(x)\|^{-1} L_{s, y_0}(x)$ ($s = 1 - t \in (0, 1]$) form a smooth 1-parameter family $K_t = f_{1 - t}(K_0)$ on $[0, 1)$ preserving strict convexity and having strictly inward normal velocity everywhere on $\partial K_t$.

**Main declarations**

- **Radial normalization**: `SpaceForm.sphereNormalizeVec`, `SpaceForm.norm_sphereNormalizeVec`, `SpaceForm.contDiffAt_sphereNormalizeVec`, `SpaceForm.fderiv_sphereNormalizeVec`, `SpaceForm.injective_fderiv_sphereNormalizeVec_comp`.
- **Projective gnomonic contraction**: `SpaceForm.sphereProjectiveContract`, `SpaceForm.sphereGnomonicNorth_sphereProjectiveContract`, `SpaceForm.sphereProjectiveContract_inv`, `SpaceForm.isSphereBoundaryChart_and_curv_image_sphereProjectiveContract`, `SpaceForm.isSphereStrictConvex_image_sphereProjectiveContract`.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [do Carmo & Warner 1970](https://doi.org/10.4310/jdg/1214429378), *Rigidity and convexity of hypersurfaces in spheres*; [Gerhardt 2015](https://doi.org/10.4310/jdg/1430744123), *Curvature flows in the sphere*


### Smooth Contraction Family, Curvature Bounds, and Positivity of Volume & Area in $\mathbb{S}^{n+1}$

`PaperLib.Geometry.SpaceForm.Quermassintegral.SphereContractionFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/SphereContractionFamily.lean) · 7 public theorems · 0 definitions · 1,322 lines

For a smooth strictly convex spherical domain $K_1 \subset \mathcal{H}(e_{\mathrm{last}}) \subset \mathbb{S}^{n+1}$, this module proves under standard Lean axioms:

1. Uniform upper bound on the principal curvatures `spherePrincipalCurvatures K₀ p i` over the compact boundary `frontier K₀` (`SpaceForm.exists_upper_bound_spherePrincipalCurvatures`).
2. That the projective gnomonic contraction family $K_t = \mathrm{sphereProjectiveContract}(1 - t, y_0)(K_1)$ ($t \in [0, 1)$) forms a smooth 1-parameter spherical family (`SpaceForm.isSmoothSphereFamily_sphereProjectiveContract`) satisfying the interior and complement continuity conditions at every $t_0 \in [0, 1)$.
3. Geodesic convexity of hemisphere-contained polar-dual bodies (`SpaceForm.isSphereConvex_of_hemisphere_dual_hemisphere`) and strict positivity of spherical volume (`SpaceForm.sphereVol_pos_of_nonempty_interior`) and surface area (`SpaceForm.sphereArea_pos_of_hemisphere`).

**Main declarations**

- `SpaceForm.exists_upper_bound_spherePrincipalCurvatures`: uniform principal curvature upper bound on compact smooth spherical boundaries.
- `SpaceForm.isSmoothSphereFamily_sphereProjectiveContract`: `IsSmoothSphereFamily` and setwise continuity for projective gnomonic contractions on `Ico 0 1`.
- `SpaceForm.isSphereConvex_of_hemisphere_dual_hemisphere`: spherical convexity from double-dual identity and hemisphere containment.
- `SpaceForm.sphereVol_pos_of_nonempty_interior`, `SpaceForm.sphereArea_pos_of_hemisphere`: positivity of spherical volume and surface area under standard Lean axioms.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [do Carmo & Warner 1970](https://doi.org/10.4310/jdg/1214429378), *Rigidity and convexity of hypersurfaces in spheres*; [Gerhardt 2015](https://doi.org/10.4310/jdg/1430744123), *Curvature flows in the sphere*


### Asymptotic Contraction Limits of Spherical Volume, Area, and Curvature Integrals

`PaperLib.Geometry.SpaceForm.Quermassintegral.SphereContractionLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/SphereContractionLimits.lean) · 2 public theorems · 0 definitions · 1,201 lines

For a smooth strictly convex spherical domain $K_1 \subset \mathcal{H}(e_{\mathrm{last}}) \subset \mathbb{S}^{n+1}$ ($n \ge 1$) with $x_0 \in \mathrm{int}(K_1)$ ($y_0 = g(x_0)$), this module proves under standard Lean axioms the asymptotic limits along the projective gnomonic contraction $K_t = \mathrm{sphereProjectiveContract}(1 - t, y_0)(K_1)$ as $t \to 1^-$:

- $\mathrm{sphereVol}(K_t) \to 0$, $\mathrm{sphereArea}(K_t) = O((1 - t)^n) \to 0$, and $\mathrm{sphereCurvIntegral}\, j(K_t) \to 0$ for all $j < n$;
- $\mathrm{sphereVol}(K_t^*) \to \omega_{n+1} / 2$ and $\mathrm{sphereArea}(K_t^*) \to \omega_n = \mathrm{unitSphereArea}(n)$.

**Main declarations**

- `SpaceForm.norm_fderiv_radialExt_le`: quantitative gradient bound `‖fderiv ℝ (Convex.radialExt K) u‖ ≤ R ^ 2 / r` on the unit sphere when `closedBall 0 r ⊆ K ⊆ closedBall 0 R`.
- `SpaceForm.tendsto_sphereProjectiveContract_limits`: primal and polar-dual volume, area, and curvature-integral limits as $t \to 1^-$.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [do Carmo & Warner 1970](https://doi.org/10.4310/jdg/1214429378), *Rigidity and convexity of hypersurfaces in spheres*; [Gerhardt 2015](https://doi.org/10.4310/jdg/1430744123), *Curvature flows in the sphere*


### Space-Form Quermassintegrals: Spherical Isometry Invariance & Projective Contraction

`PaperLib.Geometry.SpaceForm.Quermassintegral.SphereGnomonicDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/SphereGnomonicDuality.lean) · 23 public theorems · 4 definitions · 1,310 lines

Proofs under standard Lean axioms of:

1. Orthogonal isometry invariance (`EuclideanSpace ℝ (Fin (n + 2)) ≃ₗᵢ[ℝ] _`) for `sphereDual`, `IsSphereBoundaryChart`, `spherePrincipalCurvatures`, `IsSphereStrictConvex`, `sphereVol`, `sphereArea`, and `sphereCurvIntegral`.
2. Connectedness of `frontier (sphereDual K)` for any compact domain `K ⊂ 𝕊^{n+1}` ($n \ge 1$) with nonempty interior satisfying `K ⊆ sphereOpenHemisphere z` and `sphereDual K ⊆ sphereOpenHemisphere (-z)`, via northern gnomonic projection and `Convex.range_radialBoundaryMap_of_isStarBody`.
3. Projective linear lift `sphereGnomonicContractLin s y₀` on $\mathbb{R}^{n+2}$ realizing the gnomonic affine contraction $y \mapsto s y + (1 - s) y_0$ ($s > 0$) on the open northern hemisphere of $\mathbb{S}^{n+1}$, together with its inverse and transpose inverse.

**Main declarations**

- `SpaceForm.exists_sphereLinearIsometryEquiv_northPole`: orthogonal transformation mapping `northPole` to any `z : SphereAmbient n`.
- `SpaceForm.sphereDual_image_linearIsometry`, `SpaceForm.isSphereStrictConvex_image_linearIsometry`, `SpaceForm.sphereCurvIntegral_image_linearIsometry` (invariance of spherical volume, boundary area, and all curvature integrals).
- `SpaceForm.isConnected_frontier_sphereDual_of_hemisphere`: connectedness of `frontier (sphereDual K)` for hemisphere-contained spherical domains ($n \ge 1$).
- `SpaceForm.sphereGnomonicContractLin`, `SpaceForm.sphereGnomonicContractLin_inv`, `SpaceForm.sphereGnomonicContractLinAdjInv`: projective linear contraction operators on $\mathbb{R}^{n+2}$.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [do Carmo & Warner 1970](https://doi.org/10.4310/jdg/1214429378), *Rigidity and convexity of hypersurfaces in spheres*; [Gerhardt 2015](https://doi.org/10.4310/jdg/1430744123), *Curvature flows in the sphere*


### Space-Form Quermassintegrals: Curvature Integrals, Profiles, and Duality

`PaperLib.Geometry.SpaceForm.Quermassintegral.SphereProfiles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/SphereProfiles.lean) · 21 public theorems · 0 definitions · 1,180 lines

Computation of exact normalized curvature integrals on Euclidean, spherical, and hyperbolic geodesic balls and constant-height de Sitter coordinate slabs, together with derivatives, continuity, strict monotonicity, and mean-radius evaluations for Euclidean and spherical model profiles $f_k$, and explicit polar duality for spherical geodesic balls.

**Main declarations**

- **Exact curvature integrals**: `SpaceForm.euclideanCurvIntegral_geodesicBall`, `SpaceForm.sphereCurvIntegral_geodesicBall`, `SpaceForm.hypCurvIntegral_geodesicBall`, `SpaceForm.deSitterCurvIntegral_coordSlabConst`.
- **Euclidean and spherical profile derivatives, monotonicity, and mean radii**: `SpaceForm.euclideanBallProfile_eq_of_pos`, `SpaceForm.hasDerivAt_euclideanBallProfile`, `SpaceForm.continuousOn_euclideanBallProfile`, `SpaceForm.strictMonoOn_euclideanBallProfile`, `SpaceForm.euclideanMeanRadius_geodesicBall`, `SpaceForm.hasDerivAt_sphereBallProfile`, `SpaceForm.continuousOn_sphereBallProfile`, `SpaceForm.strictMonoOn_sphereBallProfile`, `SpaceForm.sphereBallProfile_lt_pi_div_two`, `SpaceForm.apply_sphereBallProfile_meanRadius_of_exists`, `SpaceForm.sphereQuermass_geodesicBall`, `SpaceForm.sphereMeanRadius_geodesicBall`.
- **Spherical polar duality**: `SpaceForm.sphereDual_geodesicBall`.

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Chen & Sun 2022](https://doi.org/10.1016/j.aim.2022.108203), *Alexandrov-Fenchel type inequalities in the sphere*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*; [do Carmo & Warner 1970](https://doi.org/10.4310/jdg/1214429378), *Rigidity and convexity of hypersurfaces in spheres*


### Space-Form Quermassintegrals: Variational Algebra, Recurrence Expansions, and Duality Constants

`PaperLib.Geometry.SpaceForm.Quermassintegral.VariationalAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/Quermassintegral/VariationalAlgebra.lean) · 21 public theorems · 2 definitions · 487 lines

Pure under standard Lean axioms algebraic and variational calculus infrastructure for space-form quermassintegrals across $\mathbb{R}^{n+1}$, $\mathbb{S}^{n+1}$, $\mathbb{H}^{n+1}$, and $\mathbb{S}_+^{n,1}$:

- Polar curvature duality $E_{n-k}(\kappa^{-1}) = E_k(\kappa) / E_n(\kappa)$;
- Inductive first-variation propagation (`SpaceForm.hasDerivWithinAt_quermassRec`) and dual conservation combinations (`SpaceForm.hasDerivWithinAt_quermass_dual_combo`);
- Double-factorial unit-sphere area ratios, closed-form hemisphere/$\Sigma_0$ limit formulas, and the Hu–Li spherical and hyperbolic/de Sitter duality constants `SpaceForm.sphereDualConst` and `SpaceForm.hypDualConst`.

**Main declarations**

- `SpaceForm.euclideanCurvIntegral_zero`, `SpaceForm.sphereCurvIntegral_zero`, `SpaceForm.hypCurvIntegral_zero`, `SpaceForm.normElemSymm_sub_inv`.
- `SpaceForm.hasDerivWithinAt_quermassRec`, `SpaceForm.hasDerivWithinAt_quermass_dual_combo`, `SpaceForm.eq_of_hasDerivWithinAt_zero_Ico`, `SpaceForm.strictAntiOn_tendsto_lt`, `SpaceForm.tendsto_quermassRec`, `SpaceForm.deSitterCoordSlab_radialHeight_eq_self`.
- `SpaceForm.unitSphereArea_zero`, `SpaceForm.unitSphereArea_one`, `SpaceForm.unitSphereArea_add_two`, `SpaceForm.unitSphereArea_succ_div`, `SpaceForm.sphereHalfLimit_eq`, `SpaceForm.sphereDualConst`, `SpaceForm.sphereDualConst_eq`, `SpaceForm.deSitterZeroLimit_eq`, `SpaceForm.hypDualConst`, `SpaceForm.hypDualConst_eq`, `SpaceForm.dualConst_one_examples`.

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Reilly 1973](https://doi.org/10.4310/jdg/1214431802), *Variational properties of functions of the mean curvatures for hypersurfaces in space forms*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*; [Hu & Li 2022](https://doi.org/10.1090/tran/8628), *Geometric inequalities for static convex domains in hyperbolic space*


### Conformal Hausdorff Measure and Weighted Radial Integrals

`PaperLib.Geometry.SpaceForm.RadialArea.Conformal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/RadialArea/Conformal.lean) · 3 public theorems · 0 definitions · 715 lines

Shared measure-theoretic and geometric-measure-theoretic infrastructure for radial volume and surface area formulas in constant-curvature space forms:

- **Conformal Hausdorff measure change-of-variables**: exact `k`-dimensional Euclidean Hausdorff measure of the image `φ '' S` under a locally conformal injective continuous map `φ : X → Y` on a compact set `S ⊆ X` with continuous positive local dilation factor `lam : X → ℝ`.
- **Weighted polar-coordinate volume integral**: `n`-dimensional Euclidean Hausdorff lintegral of a radial weight `w ‖x‖ ^ n` over a measurable star-shaped set `S ⊆ ℝⁿ` in terms of its radial function `ρ` on the unit sphere.
- **Weighted radial frontier area integral**: `(n - 1)`-dimensional Euclidean Hausdorff lintegral of a radial weight `w ‖y‖ ^ (n - 1)` over the `C¹`-radially-rescaled boundary `u ↦ h (Convex.radialFun K' u) • u` of a compact convex body `K' ⊆ ℝⁿ` with `0 ∈ interior K'`.

**Main declarations**

- `SpaceForm.euclideanHausdorffMeasure_conformal_eq_lintegral`
- `SpaceForm.weighted_radial_volume_lintegral`
- `SpaceForm.weighted_radial_frontier_lintegral`

**Sources**: [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*


### Hyperbolic Radial Volume, Surface Area, and Radial Angle Comparison

`PaperLib.Geometry.SpaceForm.RadialArea.Hyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/RadialArea/Hyperbolic.lean) · 23 public theorems · 6 definitions · 1,475 lines

Exact radial volume formulas, exact radial surface area formulas, and uniform radial angle comparison (`Eq:ModelAVComparison`, `Eq:ModelRAC`) for geodesically convex bodies in constant negative-curvature hyperbolic space `SpaceForm.HyperbolicSpace n c` ($c < 0$, $n \ge 2$), uniformly across all three hyperbolic $\lambda$-ball regimes (geodesic balls, horoballs, and equidistant regions).

**Main declarations**

- **Beltrami–Klein chart**: `SpaceForm.hyperbolicKleinMap` (`_def`, `_origin`, `_hyperbolicOriginExp`), `SpaceForm.norm_hyperbolicKleinMap_lt_one`, `SpaceForm.injective_hyperbolicKleinMap`, `SpaceForm.dist_origin_hyperbolicOriginExp`, `SpaceForm.isCompact_convex_zero_mem_interior_hyperbolicKleinMap`.
- **Hyperbolic radial function & radial angle cosine**: `SpaceForm.hyperbolicRadialFun` (`_def`, `_pos`), `SpaceForm.tanh_sqrt_neg_mul_hyperbolicRadialFun`, `SpaceForm.continuous_hyperbolicRadialFun`, `SpaceForm.hyperbolicOriginExp_mem_iff_le_hyperbolicRadialFun`, `SpaceForm.range_hyperbolicOriginExp_radialFun`, `SpaceForm.hyperbolicRadialCosAngle` (`_def`, `_of_differentiableAt`, `_pos_and_le_one`).
- **Exact radial volume, surface area & comparison**: `SpaceForm.euclideanHausdorffMeasure_hyperbolic_eq_lintegral_radial` (`_integral_radial`), `SpaceForm.euclideanHausdorffMeasure_frontier_hyperbolic_eq_lintegral_radial` (`_integral_radial`), `SpaceForm.hyperbolicRadialCosAngle_ge_cosPhi`, `SpaceForm.hyperbolicRadialCosAngle_closedBall_fin_two`, `SpaceForm.euclideanHausdorffMeasure_frontier_hyperbolic_closedBall_fin_two`.

**Sources**: [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*; [Dekster 1995](https://doi.org/10.1007/bf01874495), *The Jung Theorem for spherical and hyperbolic spaces*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*


### Spherical Radial Parametrization, Volume, Surface Area, and Angle Comparison

`PaperLib.Geometry.SpaceForm.RadialArea.Sphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/RadialArea/Sphere.lean) · 20 public theorems · 8 definitions · 1,483 lines

Northern gnomonic coordinates, exact spherical radial volume and surface area formulas, and the spherical radial angle comparison theorem for geodesically convex bodies in `SpaceForm.SphereSpace n c` ($c > 0$, $n \ge 2$).

**Main declarations**

- **Northern gnomonic chart**: `SpaceForm.sphereGnomonicNorth`, `SpaceForm.sphereGnomonicNorth_def`, `SpaceForm.sphereGnomonicNorthInv`, `SpaceForm.coe_sphereGnomonicNorthInv`, `SpaceForm.sphereGnomonicNorth_northPole`, `SpaceForm.sphereGnomonicNorthInv_zero`, `SpaceForm.sphereGnomonicNorth_inv`, `SpaceForm.sphereGnomonicNorthInv_gnomonic`, `SpaceForm.sphereGnomonicNorth_sphereNorthExp`, `SpaceForm.dist_northPole_sphereNorthExp`, `SpaceForm.isCompact_convex_zero_mem_interior_sphereGnomonicNorth`.
- **Spherical radial function & angle cosine**: `SpaceForm.sphereRadialFun`, `SpaceForm.sphereRadialFun_def`, `SpaceForm.sphereRadialFun_pos_and_lt`, `SpaceForm.sphereNorthExp_mem_iff_le_sphereRadialFun`, `SpaceForm.sphereRadialCosAngle`, `SpaceForm.sphereRadialCosAngle_def`, `SpaceForm.sphereRadialCosAngle_of_differentiableAt`, `SpaceForm.sphereRadialCosAngle_pos_and_le_one`.
- **Exact spherical radial volume & surface area formulas**: `SpaceForm.euclideanHausdorffMeasure_sphere_eq_integral_radial`, `SpaceForm.euclideanHausdorffMeasure_frontier_sphere_eq_integral_radial`.
- **Spherical radial angle comparison**: `SpaceForm.sphereRadialCosAngle_ge_cosPhi`.
- **Non-vacuity witnesses**: `SpaceForm.sphereRadialCosAngle_closedBall_fin_two`, `SpaceForm.euclideanHausdorffMeasure_frontier_sphere_closedBall_fin_two`.

**Sources**: [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Dekster 1995](https://doi.org/10.1007/bf01874495), *The Jung Theorem for spherical and hyperbolic spaces*; [do Carmo & Warner 1970](https://doi.org/10.4310/jdg/1214429378), *Rigidity and convexity of hypersurfaces in spheres*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*


### Radial Calculus for Constant-Curvature Space Forms

`PaperLib.Geometry.SpaceForm.RadialCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SpaceForm/RadialCalculus.lean) · 91 public theorems · 14 definitions · 1,465 lines

Unified radial calculus for supporting `λ`-spheres tangent to a geodesic ball of radius `s` in a constant-curvature space form `Mⁿ(c)` (`c ∈ ℝ`, `λ > 0`, `n ≥ 2`).

**Public declarations** (extracted from source; the module docstring lists none)

`radialA`, `radialA_def`, `radialB`, `radialB_def`, `radialA_zero`, `radialB_zero`, `hasDerivAt_radialA`, `hasDerivAt_radialB`, `continuous_radialA`, `continuous_radialB`, `radialB_sq_add_c_mul_radialA_sq`, `lambdaBallRadius`, `lambdaBallRadius_def`, `lambdaBallRadius_pos`, `lambdaBallRadius_lt_pi_div_two_sqrt`, `radialA_lambdaBallRadius`, `radialA_eq_curvatureSine_sub_div`, `equidistantCritRadius`, `equidistantCritRadius_def`, `equidistantCritRadius_pos`, `radialA_radialB_equidistant`, `radialB_equidistantCritRadius`, `radialA_equidistantCritRadius`, `radialB_pos_of_lt_equidistantCritRadius`, `radialB_neg_of_gt_equidistantCritRadius`, `AdmissibleRadius`, `admissibleRadius_iff`, `admissibleRadius_of_le`, `exists_admissibleRadius`, `exists_not_admissibleRadius`, `radialA_pos`, `radialB_pos_of_add_nonneg`, `equidistant_of_radialB_nonpos`, `radialA_lt_one_of_radialB_nonneg`, `radialB_strictAnti_of_neg`, `radialB_pos_of_lt`, `thetaMax`, `thetaMax_def`, `thetaMax_of_radialB_nonneg`, `thetaMax_equidistant` …

**Sources**: [Burago & Zalgaller 1988](https://doi.org/10.1007/978-3-662-07441-1), *Geometric Inequalities*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Borisenko & Miquel 1999](https://doi.org/10.1215/ijm/1255985337), *Total curvatures of convex hypersurfaces in hyperbolic space*; [Dekster 1995](https://doi.org/10.1007/bf01874495), *The Jung Theorem for spherical and hyperbolic spaces*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*


