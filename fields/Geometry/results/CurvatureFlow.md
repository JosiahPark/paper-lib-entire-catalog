# Curvature Flow

Area `PaperLib.Geometry.CurvatureFlow` of DeepMind's PaperLib: 15 modules, 693 public theorems, 118 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexandrovReflection` | 140 | Alexandrov Reflection Geometry in Euclidean and Constant-Curvature Space Forms |
| `AsymptoticallySchwarzschild` | 58 | 3-Dimensional Asymptotically Schwarzschild Spaces and Circular-Domain Estimates |
| `CurvatureMoments` | 67 | Curvature Moments, Normal-Velocity Flows, and Scalar ODE Estimates |
| `EquifocalBMCF` | 82 | Backward Mean Curvature Flow for Equifocal Hypersurfaces |
| `FreeBoundaryWillmore` | 82 | Free-Boundary Willmore Flow, Boundary Operators, and Riemannian Barycenters |
| `KillingSoliton` | 19 | Killing Solitons of Mean Curvature Flow and Parallel-Gradient Rigidity |
| `LagrangianConcavity` | 13 | Ellipticity, Uniform Parabolicity, and Spectral Concavity of the Lagrangian Hessian Angle |
| `LagrangianMetric` | 34 | Graphical Lagrangian Metric and Spectral Hessian Angle |
| `LagrangianOscillation` | 4 | Scale-Invariant Evans–Krylov Oscillation Contraction for Potential Lagrangian Flow |
| `LagrangianPotential` | 15 | Global Smoothness and Variational Calculus of the Lagrangian Hessian Angle |
| `LagrangianPotentialRigidity` | 5 | Nguyen–Yuan Ancient Liouville Rigidity for Bounded Convex Potential Lagrangian Flow |
| `LagrangianQuadraticPotential` | 13 | Quadratic Translating Potentials and Ancient Potential Lagrangian Mean Curvature Flow |
| `ParabolicBarriers` | 39 | Symmetric-Matrix Principal-Curvature Pinching, Ecker–Huisken Weights, and Parabolic Barriers |
| `ShiftedCurvatureQuot` | 81 | Shifted Elementary Symmetric Curvatures, Outer-Parallel Expansions, and Conformal Formulas |
| `SurgeryTopology` | 41 | Sphere Bundles Over the Circle, Connected-Sum Closure, and Surgery Topology |

### Alexandrov Reflection Geometry in Euclidean and Constant-Curvature Space Forms

`PaperLib.Geometry.CurvatureFlow.AlexandrovReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/AlexandrovReflection.lean) · 140 public theorems · 25 definitions · 1,475 lines

This module develops (under standard Lean axioms) coordinate-free Alexandrov reflection geometry across Euclidean inner product spaces and the ambient linear models of the constant-curvature space forms: the unit sphere $S \subset \mathbb{R} \times E$ ($K = 1$) and the upper unit hyperboloid `TauCeti.hyperboloid E` $\subset \mathbb{R} \times E$ ($K = -1$).

**Main declarations**

- **Euclidean affine hyperplane reflections**: `TauCeti.affineHyperplane`, `TauCeti.affineHalfSpacePos`, `TauCeti.affineHalfSpaceNeg`, `TauCeti.affineReflect`, `TauCeti.inner_affineReflect`, `TauCeti.affineReflect_involutive`, `TauCeti.affineReflect_eq_self_iff`, `TauCeti.isometry_affineReflect`, `TauCeti.norm_affineReflect_sq`, `TauCeti.norm_affineReflect_lt_of_pos`.
- **Alexandrov reflection predicates**: `TauCeti.ReflectsAcross`, `TauCeti.ReflectsStrictlyAcross`, `TauCeti.ReflectsStrictlyUpTo`, `TauCeti.reflectsStrictlyAcross_ball`, `TauCeti.reflectsStrictlyUpTo_ball`, `TauCeti.exists_reflectsStrictlyUpTo`, `TauCeti.exists_not_reflectsAcross`.
- **Quantitative Chow radial comparison & tangential control**: `TauCeti.sq_norm_sub_sq_le_of_reflectsAcross`, `TauCeti.norm_sub_le_two_mul_of_reflectsAcross`, `TauCeti.inner_normal_nonneg_of_reflectsAcross`, `TauCeti.inner_tangent_le_of_reflectsAcross`, `TauCeti.tangential_norm_le_of_reflectsAcross`, `TauCeti.sq_norm_sub_sq_le_inner_normal_sq_of_reflectsAcross`.
- **Spherical linear-model reflections ($K = 1$)**: `TauCeti.sphereForm`, `TauCeti.unitSphereSet`, `TauCeti.sphereBasepoint`, `TauCeti.sphereGeodesic`, `TauCeti.sphereReflectNormal`, `TauCeti.sphereReflect`, `TauCeti.sphereDist`, `TauCeti.sphereDist_sphereReflect_basepoint_lt`, `TauCeti.SphereReflectsAcross`, `TauCeti.SphereReflectsStrictlyAcross`, `TauCeti.SphereReflectsStrictlyUpTo`, `TauCeti.sphereReflectsStrictlyAcross_ball`, `TauCeti.sphereReflectsStrictlyUpTo_ball`, `TauCeti.exists_sphereReflectsStrictlyUpTo`, `TauCeti.exists_not_sphereReflectsAcross`.
- **Hyperbolic linear-model reflections ($K = -1$)**: `TauCeti.hyperboloidBasepoint`, `TauCeti.hyperboloidGeodesic`, `TauCeti.hyperboloidReflectNormal`, `TauCeti.isSpacelikeUnit_hyperboloidReflectNormal`, `TauCeti.hyperboloidReflect`, `TauCeti.hyperboloidReflect_fst_pos`, `TauCeti.hyperboloidReflectMap`, `TauCeti.hyperboloidDist_hyperboloidReflectMap`, `TauCeti.hyperboloidDist_hyperboloidReflectMap_basepoint_lt`, `TauCeti.HyperboloidReflectsAcross`, `TauCeti.HyperboloidReflectsStrictlyAcross`, `TauCeti.HyperboloidReflectsStrictlyUpTo`, `TauCeti.hyperboloidReflectsStrictlyAcross_ball`, `TauCeti.hyperboloidReflectsStrictlyUpTo_ball`, `TauCeti.exists_hyperboloidReflectsStrictlyUpTo`, `TauCeti.exists_not_hyperboloidReflectsAcross`.

**Sources**: [Alexandrov 1962](https://doi.org/10.1007/bf02413056), *A characteristic property of spheres*; [Chow & Gulliver 1996](https://doi.org/10.1007/bf01254346), *Aleksandrov reflection and nonlinear evolution equations, I: The n-sphere and n-ball*; [Korevaar, Kusner & Solomon 1989](https://doi.org/10.4310/jdg/1214443598), *The structure of complete embedded surfaces with constant mean curvature*; [Chow 1997](https://doi.org/10.4310/cag.1997.v5.n2.a5), *Geometric aspects of Aleksandrov reflection and gradient estimates for parabolic equations*; [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### 3-Dimensional Asymptotically Schwarzschild Spaces and Circular-Domain Estimates

`PaperLib.Geometry.CurvatureFlow.AsymptoticallySchwarzschild` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/AsymptoticallySchwarzschild.lean) · 58 public theorems · 5 definitions · 1,078 lines

standard Lean axioms Layer 3 foundations for $3$-dimensional asymptotically Schwarzschild coordinate metrics and Riemannian ends, Huisken--Yau circular domains $\mathcal{B}_\sigma(B_1, B_2, B_3)$, coordinate-sphere area and radius comparison estimates, radial maximum-principle barrier algebra, quotient-ODE Poincaré algebra with exponential decay, and Huisken--Yau CMC uniqueness transfer. (Measure-theoretic mean-curvature variance identities and general scalar Grönwall ODE comparison live in `PaperLib.Geometry.CurvatureFlow.CurvatureMoments`.)

**Main declarations**

- Asymptotically Schwarzschild coordinate metrics and ends: `TauCeti.Manifold.asymptoticSchwarzschildConstant`, `TauCeti.Manifold.schwarzschildMetricPerturbation`, `TauCeti.Manifold.IsAsymptoticallySchwarzschildMetric`, `TauCeti.Manifold.isAsymptoticallySchwarzschildMetric_exact`, `TauCeti.Manifold.not_isAsymptoticallySchwarzschildMetric_euclidean`, `TauCeti.Manifold.not_isAsymptoticallySchwarzschildMetric_discontinuous`, `TauCeti.Manifold.IsAsymptoticallySchwarzschildEnd`, `TauCeti.Manifold.IsAsymptoticallySchwarzschildEnd.metric`, `TauCeti.Manifold.IsAsymptoticallySchwarzschildEnd.radius_pos`, `TauCeti.Manifold.IsAsymptoticallySchwarzschildEnd.mass_pos`, `TauCeti.Manifold.pulledBackMetricCoeff_schwarzschildExteriorChart`, `TauCeti.Manifold.isAsymptoticallySchwarzschildEnd_schwarzschild`, `TauCeti.Manifold.not_isAsymptoticallySchwarzschildEnd_euclidean`.
- Huisken--Yau circular domains: `TauCeti.Manifold.InCircularDomain`, `TauCeti.Manifold.InCircularDomain.radius_ge_tenth_sigma`, `TauCeti.Manifold.InCircularDomain.radius_ge_tenth_max`, `TauCeti.Manifold.inCircularDomain_sphere`, `TauCeti.Manifold.not_inCircularDomain_of_sigma_lt_one`, `TauCeti.Manifold.not_inCircularDomain_shifted_sphere`, `TauCeti.Manifold.not_inCircularDomain_of_neg_norm`.
- Area/radius comparison and radial maximum barrier algebra: `TauCeti.Manifold.abs_r0_sub_sigma_le_of_area_sq_diff`, `TauCeti.Manifold.abs_r0_sub_sigma_le_of_area_approx`, `TauCeti.Manifold.radial_max_product_expansion`, `TauCeti.Manifold.radial_max_product_lower_bound`, `TauCeti.Manifold.radial_max_barrier_le_of_constants`, `TauCeti.Manifold.radial_max_barrier_le`.
- Quotient-ODE Poincaré algebra and exponential decay: `TauCeti.Manifold.quotient_h0_h_poincare_eq`, `TauCeti.Manifold.quotient_h0_h_poincare_algebra`, `TauCeti.Manifold.quotient_h0_h_decay_ineq`, `TauCeti.Manifold.quotient_h0_h_exp_decay`.
- Huisken--Yau CMC uniqueness and center-of-mass transfer: `TauCeti.Manifold.cmc_uniqueness_transfer`, `TauCeti.Manifold.cmc_foliation_centerOfMass_tendsto`.

**Sources**: [Huisken & Yau 1996](https://doi.org/10.1007/s002220050054), *Definition of center of mass for isolated physical systems and unique foliations by stable spheres with constant mean curvature*; [Qing & Tian 2007](https://doi.org/10.1090/s0894-0347-07-00560-7), *On the uniqueness of the foliation of spheres of constant mean curvature in asymptotically flat 3-manifolds*; [Eichmair & Metzger 2013](https://doi.org/10.1007/s00222-013-0452-5), *Unique isoperimetric foliations of asymptotically flat manifolds in all dimensions*; [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Jost 2017](https://doi.org/10.1007/978-3-319-61860-9), *Riemannian Geometry and Geometric Analysis*


### Curvature Moments, Normal-Velocity Flows, and Scalar ODE Estimates

`PaperLib.Geometry.CurvatureFlow.CurvatureMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/CurvatureMoments.lean) · 67 public theorems · 7 definitions · 1,048 lines

Flags: 3 formalization caveats

This module develops (under standard Lean axioms) measure-theoretic curvature moments, normal-velocity curvature flow predicates, and scalar ODE comparison, doubling-time, Grönwall, and integrating-factor estimates using canonical `Mathlib` and `TauCeti` carriers (`MeasureTheory.Measure`, Bochner integrals, `HasDerivAt`, `TauCeti.Analysis.ODE.Gronwall`, and `TauCeti.Analysis.ODE.ScalarComparison`).

**Main declarations**

- **Measure-theoretic curvature moments and variance identities**:
- `TauCeti.meanCurvatureAvg`, `TauCeti.meanCurvatureAvg_def`, `TauCeti.meanCurvatureAvg_const`, `TauCeti.meanCurvatureAvg_sub_const`, `TauCeti.meanCurvatureAvg_nonneg`, `TauCeti.meanCurvatureAvg_pos`, `TauCeti.meanCurvatureAvg_mul_measure_real`, `TauCeti.meanCurvatureAvg_le_of_le`, `TauCeti.le_meanCurvatureAvg_of_le`.
- `TauCeti.areaPreservingCurvatureAvg`, `TauCeti.areaPreservingCurvatureAvg_def`, `TauCeti.areaPreservingCurvatureAvg_const`, `TauCeti.areaPreservingCurvatureAvg_nonneg`, `TauCeti.areaPreservingCurvatureAvg_pos`, `TauCeti.areaPreservingCurvatureAvg_mul_integral`, `TauCeti.integral_mul_areaPreservingCurvatureAvg_eq`, `TauCeti.meanCurvatureAvg_mul_sub_areaPreservingCurvatureAvg_eq`, `TauCeti.areaPreservingCurvatureAvg_le_of_le`, `TauCeti.le_areaPreservingCurvatureAvg_of_le`.
- `TauCeti.mccoyCurvatureAvg`, `TauCeti.mccoyCurvatureAvg_def`, `TauCeti.mccoyCurvatureAvg_const`, `TauCeti.mccoyCurvatureAvg_const_one`, `TauCeti.mccoyCurvatureAvg_self`, `TauCeti.mccoyCurvatureAvg_mul_integral`, `TauCeti.mccoyCurvatureAvg_le_of_le`, `TauCeti.le_mccoyCurvatureAvg_of_le`.
- `TauCeti.integral_sub_meanCurvatureAvg_eq_zero`, `TauCeti.integral_mul_sub_areaPreservingCurvatureAvg_eq_zero`, `TauCeti.integral_areaPreservingCurvatureAvg_sub_eq`, `TauCeti.integral_areaPreservingCurvatureAvg_sub_eq_div_mul_sub`, `TauCeti.integral_areaPreservingCurvatureAvg_sub_nonneg`, `TauCeti.integral_sq_sub_meanCurvatureAvg`, `TauCeti.integral_sq_sub_areaPreservingCurvatureAvg`, `TauCeti.meanCurvatureAvg_le_areaPreservingCurvatureAvg`, `TauCeti.meanCurvatureAvg_eq_areaPreservingCurvatureAvg_iff_integral_sq_eq_zero`, `TauCeti.meanCurvatureAvg_eq_areaPreservingCurvatureAvg_iff_ae_eq`.
- **Normal-velocity curvature flow predicates and non-vacuity witnesses**:
- `TauCeti.IsNormalVelocityFlow`, `TauCeti.isNormalVelocityFlow_iff`, `TauCeti.IsNormalVelocityFlow.mono`, `TauCeti.IsNormalVelocityFlow.congr_speed`.
- `TauCeti.IsVolumePreservingMCF`, `TauCeti.isVolumePreservingMCF_def`, `TauCeti.isVolumePreservingMCF_iff`.
- `TauCeti.IsAreaPreservingMCF`, `TauCeti.isAreaPreservingMCF_def`, `TauCeti.isAreaPreservingMCF_iff`.
- `TauCeti.IsMcCoyMixedVolumeFlow`, `TauCeti.isMcCoyMixedVolumeFlow_def`, `TauCeti.isMcCoyMixedVolumeFlow_iff`, `TauCeti.isMcCoyMixedVolumeFlow_const_one_iff`, `TauCeti.isMcCoyMixedVolumeFlow_self_iff`.
- `TauCeti.exists_isNormalVelocityFlow`, `TauCeti.exists_not_isNormalVelocityFlow`, `TauCeti.exists_isVolumePreservingMCF`, `TauCeti.exists_not_isVolumePreservingMCF`, `TauCeti.exists_isAreaPreservingMCF`, `TauCeti.exists_not_isAreaPreservingMCF`, `TauCeti.exists_isMcCoyMixedVolumeFlow`, `TauCeti.exists_not_isMcCoyMixedVolumeFlow`.
- **Scalar ODE comparison, doubling-time, Grönwall, and integrating-factor estimates**:
- `TauCeti.monoOn_of_hasDerivAt_nonneg`, `TauCeti.antitoneOn_of_hasDerivAt_nonpos`, `TauCeti.eq_initial_of_hasDerivAt_zero`.
- `TauCeti.le_add_mul_of_hasDerivAt_le_const`, `TauCeti.ge_sub_mul_of_hasDerivAt_ge_neg_const`, `TauCeti.le_mul_exp_of_hasDerivAt_le_mul`.
- `TauCeti.le_div_of_hasDerivAt_le_mul_sq`, `TauCeti.doubling_time_of_hasDerivAt_le_mul_sq`.
- `TauCeti.le_initial_add_exp_integral`, `TauCeti.ge_exp_integrating_factor_lower`, `TauCeti.le_exp_integrating_factor_upper`.
- `TauCeti.exists_lt_of_integral_le`, `TauCeti.quadratic_ode_trapping_exp_decay_of_step`, `TauCeti.quadratic_ode_trapping_exp_decay`.

**Sources**: [Huisken 1987](https://doi.org/10.1515/crll.1987.382.35), *The volume preserving mean curvature flow*; [McCoy 2003](https://doi.org/10.4310/ajm.2003.v7.n1.a2), *The surface area preserving mean curvature flow*; [McCoy 2004](https://doi.org/10.1007/s00209-003-0592-1), *The mixed volume preserving mean curvature flow*; [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Zhu 2002](https://doi.org/10.1090/amsip/032), *Lectures on Mean Curvature Flows*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Backward Mean Curvature Flow for Equifocal Hypersurfaces

`PaperLib.Geometry.CurvatureFlow.EquifocalBMCF` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/EquifocalBMCF.lean) · 82 public theorems · 14 definitions · 1,460 lines

Flags: 12 formalization caveats

Under standard Lean axioms, analytic theory of one-dimensional backward mean curvature flow (BMCF) for parallel families of equifocal hypersurfaces in a compact symmetric space of positive Einstein constant $\kappa > 0$. Taking raw focal parameters $(l, \kappa, g_F, m_1, m_2)$ directly, this module establishes:

1. Focal invariants $\delta_F, \varepsilon_F$, scaled angle $\bar{\theta}$, minimal angle $\theta_{\min}$, curvature functionals $H(\theta)$, $\|A(\theta)\|^2$, $\|\mathring{A}(\theta)\|^2$, and the Riccati law $(-H)'(\theta) = \|A(\theta)\|^2 + \kappa$.
2. Exact closed-form BMCF trajectory $\theta(t)$ for $t \ge 0$, ODE verification $\theta'(t) = H(\theta(t))$, uniqueness among interior solutions, and convergence $\theta(t) \to \theta_{\min}$.
3. Long-time asymptotics for $H(\theta(t))^2 e^{t / \varepsilon_F}$ and $\|A(\theta(t))\|^2$, ratio constancy and nonnegativity rigidity at $\varepsilon_F = (2\kappa)^{-1}$, global upper bounds and two-sided late-time pinching for $\|A(\theta(t))\|^2 / H(\theta(t))^2$, and five-case signed pinching estimates for $\|\mathring{A}(\theta(t))\|^2$ near $\theta_{\min}$.
4. Einstein-rescaled constants $\alpha, \beta, \gamma, \psi_F$, transfer corollaries, and the unit-sphere specialization $\varepsilon_F = (2 n g_F)^{-1}$.

**Main declarations**

- **Focal invariants & minimal angle**: `TauCeti.equifocalDelta`, `TauCeti.equifocalEpsilon`, `TauCeti.equifocalScaledAngle`, `TauCeti.equifocalMinimalScaledAngle`, `TauCeti.equifocalMinimalAngle`, `TauCeti.equifocalDelta_add_cos_eq_zero_iff`, `TauCeti.one_sub_equifocalDelta_sq_eq`, `TauCeti.one_add_abs_equifocalDelta`.
- **Curvature functionals & BMCF flow**: `TauCeti.equifocalMeanCurvature`, `TauCeti.equifocalShapeNormSq`, `TauCeti.equifocalTracelessNormSq`, `TauCeti.hasDerivAt_neg_equifocalMeanCurvature`, `TauCeti.equifocalBMCFCos`, `TauCeti.equifocalBMCFAngle`, `TauCeti.hasDerivAt_equifocalBMCFAngle`, `TauCeti.eq_equifocalBMCFAngle_of_hasDerivAt`, `TauCeti.tendsto_equifocalBMCFAngle`.
- **Asymptotics & pinching**: `TauCeti.tendsto_equifocalMeanCurvature_sq_mul_exp`, `TauCeti.tendsto_equifocalShapeNormSq`, `TauCeti.equifocalShapeNormSq_div_meanCurvature_sq_eq_of_eps_eq`, `TauCeti.equifocalDelta_eq_zero_of_shapeNormSq_nonneg_of_eps_eq`, `TauCeti.equifocalShapeNormSq_div_meanCurvature_sq_lt`, `TauCeti.exists_equifocalShapeNormSq_div_meanCurvature_sq_pinching`, `TauCeti.equifocalTracelessNormSq_sub_limit_eq`, `TauCeti.equifocalTracelessNormSq_pinching_zero`, `TauCeti.equifocalTracelessNormSq_pinching_pos`, `_pos_lt`, `_pos_gt`, `TauCeti.equifocalTracelessNormSq_pinching_neg`, `_neg_lt`, `_neg_gt`.
- **Einstein-rescaled constants & sphere specialization**: `TauCeti.equifocalAlpha`, `TauCeti.equifocalBeta`, `TauCeti.equifocalGamma`, `TauCeti.equifocalPsi`, `TauCeti.equifocalEpsilon_sphere`, `TauCeti.equifocal_nonvacuity_witnesses`.

**Sources**: [Terng & Thorbergsson 1995](https://doi.org/10.4310/jdg/1214457552), *Submanifold geometry in symmetric spaces*; [Christ 2002](https://doi.org/10.4310/jdg/1090425526), *Homogeneity of Equifocal Submanifolds*; [Koike 2011](https://doi.org/10.4310/ajm.2011.v15.n1.a6), *Collapse of the Mean Curvature Flow for Equifocal Submanifolds*; [Berndt, Console & Olmos 2003](https://doi.org/10.1201/9780203499153), *Submanifolds and Holonomy*; [Cecil & Ryan 2015](https://doi.org/10.1007/978-1-4939-3246-7), *Geometry of Hypersurfaces*; [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*


### Free-Boundary Willmore Flow, Boundary Operators, and Riemannian Barycenters

`PaperLib.Geometry.CurvatureFlow.FreeBoundaryWillmore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/FreeBoundaryWillmore.lean) · 82 public theorems · 20 definitions · 1,441 lines

Flags: 5 formalization caveats

Extrinsic boundary geometry, orthogonal free-boundary Willmore flows, normal `L²`-gradients, ambient geodesic exponential/logarithm maps, and Riemannian barycenters for immersed surfaces `f : 𝕊² → (ℝ³, g)` meeting the horizontal plane `ℝ² × {0}` or a smooth domain boundary `∂Ω`. Standard Lean axioms only.

**Main declarations**

- **Plane boundary geometry & operator (`PlaneBoundaryGeometry`)**: `planeInnerNormal`, `planeSecondFundamentalForm`, `conormalDeriv`, `conormalDerivVec`, `boundaryOp`, `boundaryOp_roundSphereInclusion_euclidean`, `metricInner_innerNormal_planeInnerNormal_eq_zero_iff`.
- **Free-boundary Willmore flow (`FreeBoundaryWillmoreFlow`)**: `IsOrthogonalFreeBoundaryImmersion`, `IsWillmoreCriticalPoint`, `IsAreaPreservingWillmoreFlow`, `IsNormalWillmoreFlow`, `isAreaPreservingWillmoreFlow_const_of_critical`, `isNormalWillmoreFlow_const_of_critical`, `isAreaPreservingWillmoreFlow_of_normal`, `upperHalfSpace3`, `boundarySecondFundamentalForm_upperHalfSpace3`, `isAreaPreservingWillmoreFlow_roundSphere_upperHalfSpace3`, `willmore_energy_dissipation_algebra`.
- **Normal `L²`-gradient, geodesics & barycenter (`NormalGradientAndBarycenter`)**: `HasNormalL2Gradient`, `hasNormalL2Gradient_radialSupport_roundSphere_euclidean`, `embedPlane`, `IsRiemannianPlaneProj`, `riemannianPlaneProj`, `riemannianPlaneProj_euclidean`, `IsAmbientGeodesic`, `ambientExp`, `ambientLog`, `isAmbientGeodesic_euclidean_iff`, `ambientExp_euclidean`, `ambientLog_euclidean`, `barycenterMap`, `IsRiemannianBarycenter`, `riemannianBarycenter`, `barycenterMap_roundSphere_euclidean_zero`, `isRiemannianBarycenter_roundSphere_euclidean`.

**Sources**: [Kuwert & Schätzle 2001](https://doi.org/10.4310/jdg/1090348128), *The Willmore Flow with Small Initial Energy*; [Kuwert & Schätzle 2002](https://doi.org/10.4310/cag.2002.v10.n2.a4), *Gradient flow for the Willmore functional*; [Karcher 1977](https://doi.org/10.1002/cpa.3160300502), *Riemannian center of mass and mollifier smoothing*; [Simon 1993](https://doi.org/10.4310/cag.1993.v1.n2.a4), *Existence of surfaces minimizing the Willmore functional*; [Willmore 1993](https://doi.org/10.1093/oso/9780198532538.001.0001), *Riemannian Geometry*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Jost 2017](https://doi.org/10.1007/978-3-319-61860-9), *Riemannian Geometry and Geometric Analysis*


### Killing Solitons of Mean Curvature Flow and Parallel-Gradient Rigidity

`PaperLib.Geometry.CurvatureFlow.KillingSoliton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/KillingSoliton.lean) · 19 public theorems · 2 definitions · 1,016 lines

Theory (under standard Lean axioms) of Killing solitons for the mean curvature flow: immersions $\varphi : M \to N$ into a Riemannian manifold $(N, g)$ whose ambient mean curvature vector $H_\varphi(x) \in (d\varphi_x(T_x M))^\perp$ equals the normal projection $X^\perp(\varphi(x))$ of an ambient Killing vector field $X \in \Gamma(TN)$.

**Main declarations**

- `Manifold.IsKillingSoliton` with `isKillingSoliton_def`, `isKillingSoliton_iff`, `isKillingSoliton_iff_starProjection_eq`, `isKillingSoliton_of_isMinimal_of_orthogonal`, `scalarMeanCurvature_eq_neg_inner_immersionMeanCurvature`, and `isKillingSoliton_iff_scalarMeanCurvature_eq`.
- `Manifold.isKillingField_mgradient_of_leviCivitaConnection_eq_zero`, `Manifold.laplaceBeltrami_comp_eq_inner_immersionMeanCurvature_of_parallel`, `Manifold.isMinimal_and_const_of_closed_killingSoliton_parallel_mgradient`, `Manifold.mgradient_comp_eq_zero_of_closed_killingSoliton_parallel_mgradient`, and `Manifold.exists_eq_const_of_closed_connected_killingSoliton_parallel_mgradient`: parallel-gradient Killing field rigidity on closed submanifolds.
- `Manifold.verticalTranslationField`, `Manifold.verticalTranslationField_def`, `Manifold.tangentSpaceProdEquiv_verticalTranslationField`, `Manifold.leviCivitaConnection_verticalTranslationField_eq_zero`, `Manifold.isKillingField_verticalTranslationField`, and `Manifold.not_isKillingSoliton_verticalTranslationField_of_closed_nonempty`: vertical translating solitons in Riemannian products $P \times \mathbb{R}$.
- `Manifold.isKillingSoliton_verticalTranslationField_verticalPlane`, `Manifold.not_isKillingSoliton_verticalTranslationField_paraboloid`, and `Manifold.not_isKillingSoliton_verticalTranslationField_sphere`: concrete `[Nontrivial]` positive and negative witnesses.

**Sources**: [Alías, de Lira & Rigoli 2019](https://doi.org/10.1007/s12220-019-00186-3), *Mean Curvature Flow Solitons in the Presence of Conformal Vector Fields*; [Hungerbühler & Smoczyk 2000](https://doi.org/10.57262/die/1356061128), *Soliton solutions for the mean curvature flow*; [Dajczer & Tojeiro 2019](https://doi.org/10.1007/978-1-4939-9644-5), *Submanifold Theory*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*


### Ellipticity, Uniform Parabolicity, and Spectral Concavity of the Lagrangian Hessian Angle

`PaperLib.Geometry.CurvatureFlow.LagrangianConcavity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/LagrangianConcavity.lean) · 13 public theorems · 0 definitions · 527 lines

This module establishes Loewner ellipticity, operator-norm and entrywise uniform parabolicity, positive-semidefinite spectral concavity, and $2 \times 2$ sharpness witnesses under standard Lean axioms for `CurvatureFlow.lagrangianHessianAngle`:

1. **Loewner monotonicity and degenerate ellipticity**: $\Theta(M) \le \Theta(N)$ whenever symmetric matrices satisfy $M \le N$, yielding `TauCeti.PDE.IsDegenerateEllipticOn` for $(t, x, r, p, M) \mapsto \Theta(M) - \Theta_0$ and $\Theta(M)$.
2. **Uniform parabolicity**: operator-norm bound $\lVert M \xi \rVert_2 \le \Lambda \lVert \xi \rVert_2$ implies `IsUniformlyParabolicMatrix ((1 + Λ ^ 2)⁻¹) 1 (graphicalLagrangianMetric M)⁻¹`, and entrywise bound $\lvert M_{ij} \rvert \le C$ on symmetric $M$ implies `IsUniformlyParabolicMatrix ((1 + (n : ℝ) ^ 2 * C ^ 2)⁻¹) 1` for `symPart (matrixPartialDeriv lagrangianHessianAngle M)`.
3. **Positive-semidefinite concavity and `Fin 2` witnesses**: concavity of $\Theta$ on the positive semidefinite cone (`ConcaveOn ℝ {M | M.PosSemidef} lagrangianHessianAngle`), the first-order trace inequality $\Theta(R') - \Theta(R) \le \mathrm{tr}((I + R^2)^{-1}(R' - R))$, strict midpoint concavity between $0$ and $I_2$, and failure of global concavity on general $2 \times 2$ symmetric matrices.

**Main declarations**

- **Ellipticity & parabolicity**: `CurvatureFlow.lagrangianHessianAngle_mono_of_le`, `CurvatureFlow.isDegenerateEllipticOn_lagrangianHessianAngle_sub`, `CurvatureFlow.isDegenerateEllipticOn_lagrangianHessianAngle`, `CurvatureFlow.isUniformlyParabolicMatrix_inv_graphicalLagrangianMetric`, `CurvatureFlow.isUniformlyParabolicMatrix_inv_one_add_sq`, `CurvatureFlow.isUniformlyParabolicMatrix_lagrangianHessianAngle_of_norm_le`, `CurvatureFlow.isUniformlyParabolicMatrix_lagrangianHessianAngle`.
- **Concavity & sharpness**: `CurvatureFlow.lagrangianHessianAngle_concave_posSemidef`, `CurvatureFlow.concaveOn_lagrangianHessianAngle_posSemidef`, `CurvatureFlow.lagrangianHessianAngle_sub_le_trace_of_posSemidef`, `CurvatureFlow.lagrangianHessianAngle_fin2_posSemidef_witness`, `CurvatureFlow.exists_isSymm_not_concave_lagrangianHessianAngle_fin2`, `CurvatureFlow.not_concaveOn_lagrangianHessianAngle_isSymm_fin2`.

**Sources**: [Yuan 2002](https://doi.org/10.1007/s00222-002-0232-0), *A Bernstein problem for special Lagrangian equations*; [Smoczyk & Wang 2002](https://doi.org/10.4310/jdg/1090950193), *Mean Curvature Flows of Lagrangian Submanifolds with Convex Potentials*; [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Krylov 1987](https://doi.org/10.1007/978-94-010-9557-0), *Nonlinear Elliptic and Parabolic Equations of the Second Order*


### Graphical Lagrangian Metric and Spectral Hessian Angle

`PaperLib.Geometry.CurvatureFlow.LagrangianMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/LagrangianMetric.lean) · 34 public theorems · 2 definitions · 508 lines

This module develops algebraic and spectral foundations under standard Lean axioms for the graphical Lagrangian metric $g(M) = I + M^{\mathsf{T}} M$ and the Lagrangian Hessian angle operator $\Theta(M) = \sum_i \arctan \lambda_i\bigl(\frac{1}{2}(M + M^{\mathsf{T}})\bigr)$:

1. **Graphical Lagrangian metric**: symmetry, Hermitian structure, positive definiteness, invertibility, determinant lower bound $1 \le \det g(M)$, spectral determinant identity $\det g(S) = \prod_i (1 + \lambda_i(S)^2)$, and symmetry and positive definiteness of $g(M)^{-1}$.
2. **Spectral Hessian angle and integral resolvent representation**: symmetrization and transpose invariance, spectral resolvent trace identity $\mathrm{tr}\bigl((I + s^2 S^2)^{-1} S\bigr) = \sum_i \frac{\lambda_i}{1 + s^2 \lambda_i^2}$, the singularity-free integral representation $\Theta(M) = \int_0^1 \mathrm{tr}\bigl((I + s^2 S^2)^{-1} S\bigr)\,ds$, oddness $\Theta(-M) = -\Theta(M)$, and diagonal and isotropic evaluations.
3. **Range bounds, positive-semidefinite nonnegativity, and planar benchmark**: global range bounds $\lvert \Theta(M) \rvert \le \lvert \iota \rvert \frac{\pi}{2}$ (strict when $\iota$ is nonempty), nonnegativity on the positive semidefinite cone, and explicit $2 \times 2$ determinant and angle witnesses.

**Main declarations**

- **Graphical metric**: `CurvatureFlow.graphicalLagrangianMetric`, `CurvatureFlow.graphicalLagrangianMetric_eq_one_add_sq`, `CurvatureFlow.graphicalLagrangianMetric_posDef`, `CurvatureFlow.isUnit_graphicalLagrangianMetric`, `CurvatureFlow.one_le_det_graphicalLagrangianMetric`, `CurvatureFlow.det_graphicalLagrangianMetric_of_isHermitian`, `CurvatureFlow.posDef_inv_graphicalLagrangianMetric`.
- **Spectral angle & resolvent**: `CurvatureFlow.lagrangianHessianAngle`, `CurvatureFlow.trace_inv_one_add_sq_mul_eq_sum_eigenvalues`, `CurvatureFlow.lagrangianHessianAngle_eq_integral`, `CurvatureFlow.lagrangianHessianAngle_neg`, `CurvatureFlow.lagrangianHessianAngle_diagonal`, `CurvatureFlow.abs_lagrangianHessianAngle_le`, `CurvatureFlow.abs_lagrangianHessianAngle_lt`, `CurvatureFlow.lagrangianHessianAngle_nonneg_of_posSemidef`, `CurvatureFlow.graphicalLagrangianMetric_fin2_witness`.

**Sources**: [Harvey & Lawson 1982](https://doi.org/10.1007/bf02392726), *Calibrated geometries*; [Smoczyk & Wang 2002](https://doi.org/10.4310/jdg/1090950193), *Mean Curvature Flows of Lagrangian Submanifolds with Convex Potentials*; [Yuan 2002](https://doi.org/10.1007/s00222-002-0232-0), *A Bernstein problem for special Lagrangian equations*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*


### Scale-Invariant Evans–Krylov Oscillation Contraction for Potential Lagrangian Flow

`PaperLib.Geometry.CurvatureFlow.LagrangianOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/LagrangianOscillation.lean) · 4 public theorems · 2 definitions · 784 lines

This module establishes homogeneous linearized parabolic supersolution inequalities and the scale-invariant Evans–Krylov oscillation contraction estimate under standard Lean axioms for smooth convex solutions of $\partial_t w(x, t) = \Theta(D^2_x w(x, t)) - \Theta_0$:

1. **Homogeneous linearized supersolutions**: negated second spatial finite differences and shifted time derivatives solve homogeneous linearized parabolic inequalities with zero drift and error.
2. **Scale-invariant oscillation contraction**: positive rank-one cone decomposition, parabolic weak Harnack, and sending $h \to 0^+$ give $\eta \in (0, 1)$ contracting oscillation at every radius $r > 0$.
3. **Planar witness on `Fin 2`**: verification on the anisotropic potential with Hessian $\mathrm{diag}(1, 2)$.

**Main declarations**

- `CurvatureFlow.second_diff_supersol_lagrangian`, `CurvatureFlow.time_deriv_supersol_lagrangian`, `CurvatureFlow.exists_homogeneous_lagrangian_osc_contraction`, `CurvatureFlow.second_diff_supersol_lagrangian_fin2_witness`.

**Sources**: [Smoczyk & Wang 2002](https://doi.org/10.4310/jdg/1090950193), *Mean Curvature Flows of Lagrangian Submanifolds with Convex Potentials*; [Chau, Chen & He 2011](https://doi.org/10.1007/s00526-011-0431-x), *Lagrangian mean curvature flow for entire Lipschitz graphs*; [Wang & Yuan 2014](https://doi.org/10.1353/ajm.2014.0009), *Hessian estimates for special Lagrangian equations with critical and supercritical phases in general dimensions*; [Krylov 1987](https://doi.org/10.1007/978-94-010-9557-0), *Nonlinear Elliptic and Parabolic Equations of the Second Order*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*; [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*


### Global Smoothness and Variational Calculus of the Lagrangian Hessian Angle

`PaperLib.Geometry.CurvatureFlow.LagrangianPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/LagrangianPotential.lean) · 15 public theorems · 1 definitions · 696 lines

This module establishes global $C^\infty$ smoothness and exact first- and second-variation formulas under standard Lean axioms for `CurvatureFlow.lagrangianHessianAngle`:

1. **Global $C^\infty$ smoothness**: differentiating the singularity-free resolvent integral $\Theta(M) = \int_0^1 \mathrm{tr}\bigl((I + s^2 S^2)^{-1} S\bigr)\,ds$ yields global smoothness `ContDiff ℝ ∞ lagrangianHessianAngle` across eigenvalue multiplicities.
2. **First variation**: directional Fréchet derivative $D\Theta(M)[H] = \mathrm{tr}\bigl(g(S)^{-1} H\bigr)$, symmetric specialization $D\Theta(M)[H] = \mathrm{tr}\bigl((I + M^2)^{-1} H\bigr)$, entrywise sum formulas, and `HasFDerivAt` certificate.
3. **Second variation and coordinate partial derivatives**: exact second variation $D^2\Theta(S)[H_1, H_2] = -\mathrm{tr}\bigl((I + S^2)^{-1}(S H_1 + H_1 S) (I + S^2)^{-1} H_2\bigr)$, orthogonal-eigenframe expansion, and identification of `TauCeti.PDE.matrixPartialDeriv lagrangianHessianAngle M` and its symmetric part with $g(S)^{-1}$.

**Main declarations**

- `CurvatureFlow.contDiff_lagrangianHessianAngle`, `CurvatureFlow.differentiable_lagrangianHessianAngle`, `CurvatureFlow.fderiv_lagrangianHessianAngle_apply`, `CurvatureFlow.fderiv_lagrangianHessianAngle_eq_trace_mul`, `CurvatureFlow.fderiv_lagrangianHessianAngle_eq_sum`, `CurvatureFlow.fderiv_lagrangianHessianAngle_of_isSymm`, `CurvatureFlow.fderiv_lagrangianHessianAngle_eq_sum_of_isSymm`, `CurvatureFlow.hasFDerivAt_lagrangianHessianAngle`.
- `CurvatureFlow.fderiv_fderiv_lagrangianHessianAngle_of_isSymm`, `CurvatureFlow.fderiv_fderiv_lagrangianHessianAngle_eq_sum_of_ortho`, `CurvatureFlow.fderiv_fderiv_lagrangianHessianAngle_eq_sum_eigenvalues`, `CurvatureFlow.matrixPartialDeriv_lagrangianHessianAngle`, `CurvatureFlow.matrixPartialDeriv_lagrangianHessianAngle_of_isSymm`, `CurvatureFlow.symPart_matrixPartialDeriv_lagrangianHessianAngle`, `CurvatureFlow.symPart_matrixPartialDeriv_lagrangianHessianAngle_of_isSymm`.

**Sources**: [Smoczyk & Wang 2002](https://doi.org/10.4310/jdg/1090950193), *Mean Curvature Flows of Lagrangian Submanifolds with Convex Potentials*; [Yuan 2002](https://doi.org/10.1007/s00222-002-0232-0), *A Bernstein problem for special Lagrangian equations*; [Harvey & Lawson 1982](https://doi.org/10.1007/bf02392726), *Calibrated geometries*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Krylov 1987](https://doi.org/10.1007/978-94-010-9557-0), *Nonlinear Elliptic and Parabolic Equations of the Second Order*


### Nguyen–Yuan Ancient Liouville Rigidity for Bounded Convex Potential Lagrangian Flow

`PaperLib.Geometry.CurvatureFlow.LagrangianPotentialRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/LagrangianPotentialRigidity.lean) · 5 public theorems · 2 definitions · 566 lines

This module establishes the **Nguyen–Yuan ancient Liouville rigidity theorem** under standard Lean axioms for smooth ancient solutions of the potential Lagrangian mean curvature flow $\partial_t u(t, x) = \Theta(D^2_x u(t, x)) - \Theta_0$ on $(-\infty, T_0] \times \mathbb{R}^n$:

1. **Ancient Liouville rigidity across all dimensions $n \ge 0$**: every smooth ancient solution `CurvatureFlow.IsAncientLagrangianPotentialFlow Θ₀ T₀ u` whose spatial Hessians are everywhere positive semidefinite and entrywise bounded by $\Lambda \ge 0$ has constant spatial Hessian $A$ across $(-\infty, T_0] \times \mathbb{R}^n$ and equals `lagrangianQuadraticPotential A b c Θ₀`. For $n \ge 1$, iterating the scale-invariant Evans–Krylov oscillation contraction at radii $(2 / \theta_s)^m \rho \to \infty$ forces $D^2_x u \equiv A$, and radial Taylor integration recovers $u = P_{A, b, c, \Theta_0}$; for $n = 0$, the spatial domain and Hessian matrix space are trivial and time integration recovers the affine drift.
2. **Unique parameter identification**: uniqueness of symmetric quadratic parameters $(A, b, c)$ on $(-\infty, T_0] \times \mathbb{R}^n$, yielding a unique symmetric positive-semidefinite triple $(A, b, c)$ representing any bounded convex ancient solution.
3. **Planar non-vacuity and PDE-necessity sharpness on `Fin 2`**: unique parameter recovery on an anisotropic strictly convex translating potential, and an explicit globally smooth convex non-quadratic function with bounded spatial Hessian $\mathrm{diag}((1 + x_0^2)^{-1}, 0)$ showing that the evolution equation cannot be omitted.

**Main declarations**

- `CurvatureFlow.nguyen_yuan_ancient_lagrangian_liouville`, `CurvatureFlow.eq_of_lagrangianQuadraticPotential_eq_on_Iic`, `CurvatureFlow.nguyen_yuan_ancient_lagrangian_liouville_unique`.
- `CurvatureFlow.nguyen_yuan_ancient_lagrangian_liouville_fin2_witness`, `CurvatureFlow.exists_convex_bounded_hessian_not_quadratic_fin2`.

**Sources**: [Yuan 2002](https://doi.org/10.1007/s00222-002-0232-0), *A Bernstein problem for special Lagrangian equations*; [Yuan 2005](https://doi.org/10.1090/s0002-9939-05-08081-0), *Global solutions to special Lagrangian equations*; [Smoczyk & Wang 2002](https://doi.org/10.4310/jdg/1090950193), *Mean Curvature Flows of Lagrangian Submanifolds with Convex Potentials*; [Chau, Chen & He 2011](https://doi.org/10.1007/s00526-011-0431-x), *Lagrangian mean curvature flow for entire Lipschitz graphs*; [Krylov 1987](https://doi.org/10.1007/978-94-010-9557-0), *Nonlinear Elliptic and Parabolic Equations of the Second Order*; [Caffarelli & Cabré 1995](https://doi.org/10.1090/coll/043), *Fully Nonlinear Elliptic Equations*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*


### Quadratic Translating Potentials and Ancient Potential Lagrangian Mean Curvature Flow

`PaperLib.Geometry.CurvatureFlow.LagrangianQuadraticPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/LagrangianQuadraticPotential.lean) · 13 public theorems · 2 definitions · 380 lines

This module formalizes quadratic translating potentials and classical smooth ancient solutions under standard Lean axioms for the potential Lagrangian mean curvature flow $\partial_t u(t, x) = \Theta(D^2_x u(t, x)) - \Theta_0$:

1. **Quadratic translating potentials**: explicit space-time quadratic potentials $P_{A, b, c, \Theta_0}(t, x) = c + \langle b, x \rangle + \frac{1}{2}\langle A x, x \rangle + (\Theta(A) - \Theta_0) t$, global $C^\infty$ smoothness, time derivative $\Theta(A) - \Theta_0$, spatial gradient $b$ at the origin, and constant spatial Hessian $A$ when $A$ is symmetric.
2. **Ancient potential Lagrangian mean curvature flow**: the smooth ancient solution predicate `CurvatureFlow.IsAncientLagrangianPotentialFlow` on $(-\infty, T_0] \times \mathbb{R}^n$, verification that every symmetric quadratic translating potential solves the ancient flow, and classical-to-viscosity consistency (`IsParabolicViscositySolutionOn`) on the open ancient slab $(-\infty, T_0) \times \mathbb{R}^n$.
3. **Planar witnesses on `Fin 2`**: explicit anisotropic positive-definite translating potential with strictly positive speed $\frac{\pi}{4} + \arctan 2 > 0$, and failure of the stationary convex paraboloid $\frac{1}{2}\lVert x \rVert^2$ when $\Theta_0 = 0$.

**Main declarations**

- **Quadratic potentials**: `CurvatureFlow.lagrangianQuadraticPotential`, `CurvatureFlow.lagrangianQuadraticPotential_def`, `CurvatureFlow.lagrangianQuadraticPotential_apply`, `CurvatureFlow.contDiff_lagrangianQuadraticPotential`, `CurvatureFlow.deriv_time_lagrangianQuadraticPotential`, `CurvatureFlow.gradient_lagrangianQuadraticPotential_zero`, `CurvatureFlow.spatialHessianMatrix_lagrangianQuadraticPotential`, `CurvatureFlow.hessianMatrix_lagrangianQuadraticPotential`.
- **Ancient potential flow & witnesses**: `CurvatureFlow.IsAncientLagrangianPotentialFlow`, `CurvatureFlow.isAncientLagrangianPotentialFlow_def`, `CurvatureFlow.isAncientLagrangianPotentialFlow_iff`, `CurvatureFlow.isAncientLagrangianPotentialFlow_lagrangianQuadraticPotential`, `CurvatureFlow.IsAncientLagrangianPotentialFlow.isParabolicViscositySolutionOn`, `CurvatureFlow.isAncientLagrangianPotentialFlow_fin2_witness`, `CurvatureFlow.not_isAncientLagrangianPotentialFlow_stationary_norm_sq_fin2`.

**Sources**: [Smoczyk & Wang 2002](https://doi.org/10.4310/jdg/1090950193), *Mean Curvature Flows of Lagrangian Submanifolds with Convex Potentials*; [Chau, Chen & He 2011](https://doi.org/10.1007/s00526-011-0431-x), *Lagrangian mean curvature flow for entire Lipschitz graphs*; [Yuan 2002](https://doi.org/10.1007/s00222-002-0232-0), *A Bernstein problem for special Lagrangian equations*; [Krylov 1987](https://doi.org/10.1007/978-94-010-9557-0), *Nonlinear Elliptic and Parabolic Equations of the Second Order*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*


### Symmetric-Matrix Principal-Curvature Pinching, Ecker–Huisken Weights, and Parabolic Barriers

`PaperLib.Geometry.CurvatureFlow.ParabolicBarriers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/ParabolicBarriers.lean) · 39 public theorems · 1 definitions · 1,034 lines

Flags: 1 formalization caveat

This module develops (under standard Lean axioms) algebraic and analytic infrastructure for curvature-flow maximum principles and pinching estimates:

1. **Symmetric-matrix principal-curvature pinching identities** for real symmetric matrices `A : Matrix (Fin n) (Fin n) ℝ` via `Mathlib.Analysis.Matrix.Spectrum` and `tracelessMatrix` (`PaperLib.Geometry.GeometricFlow.HypersurfacePinching`), expressing $\mathrm{tr}(A)$, $\|A\|^2$, $\mathrm{tr}(A^3)$, $\|\mathring{A}\|^2$, and the Huisken–Simons quartic invariant $H\,\mathrm{tr}(A^3) - \|A\|^4$ in terms of principal curvatures (eigenvalues), together with pinching-ratio identities.
2. **Ecker–Huisken weight function** $\varphi_k(s) = s / (1 - k s)$: positivity, monotonicity, first and second derivatives, derivative ratios, gradient combination identity, and the dimension-dependent threshold $k > \sqrt{n} / (1 + \sqrt{n})$.
3. **Compact-space parabolic maximum-principle barriers** on an arbitrary compact topological space `M`: strict upper barriers, coupled two-sided box barriers, Riccati smoothing barriers, and exponential-decay (Grönwall) upper barriers proved directly from compactness and left-hand difference-quotient signs with zero regularity gaps.
4. **Concrete non-vacuity and hypothesis-sharpness witnesses** on `Fin 2` and `Bool`.

**Main declarations**

- **Symmetric-matrix principal-curvature pinching**:
- `TauCeti.sum_eigenvalues_eq_trace`, `TauCeti.sum_eigenvalues_sq_eq_frobenius_norm_sq`, `TauCeti.sum_eigenvalues_cube_eq_trace_cube`.
- `TauCeti.sum_sq_sub_eigenvalues_eq`, `TauCeti.trace_mul_trace_cube_sub_frobenius_pow_four`, `TauCeti.mul_min_sq_mul_traceless_le_trace_mul_trace_cube_sub`.
- `TauCeti.one_sub_mul_pinchingRatio_eq`, `TauCeti.pinchingRatio_sub_inv_eq`, `TauCeti.inv_le_pinchingRatio`, `TauCeti.pinchingRatio_eq_inv_iff`.
- **Ecker–Huisken weight function and threshold**:
- `TauCeti.eckerHuiskenWeight`, `TauCeti.eckerHuiskenWeight_def`, `TauCeti.eckerHuiskenWeight_zero_right`, `TauCeti.eckerHuiskenWeight_zero_left`, `TauCeti.eckerHuiskenWeight_pos`, `TauCeti.eckerHuiskenWeight_nonneg`, `TauCeti.eckerHuiskenWeight_mono`.
- `TauCeti.hasDerivAt_eckerHuiskenWeight`, `TauCeti.hasDerivAt_eckerHuiskenWeight_deriv`, `TauCeti.eckerHuiskenWeight_deriv_ratio`, `TauCeti.eckerHuiskenWeight_second_deriv_ratio`, `TauCeti.eckerHuiskenWeight_mul_deriv_div`, `TauCeti.eckerHuiskenWeight_gradient_combination`.
- `TauCeti.two_mul_k_sub_sqrt_pos_iff`, `TauCeti.sqrt_div_one_add_sqrt_pos`, `TauCeti.sqrt_div_one_add_sqrt_lt_one`.
- **Compact-space parabolic maximum-principle barriers**:
- `TauCeti.strict_upper_barrier_Icc_of_compact`, `TauCeti.strict_upper_barrier_of_compact`, `TauCeti.coupled_strict_box_barrier_of_compact`, `TauCeti.riccati_smoothing_barrier_of_compact`, `TauCeti.exp_decay_upper_barrier_of_compact`.
- **Non-vacuity and sharpness witnesses**:
- `TauCeti.exists_isSymm_pinching_fin_two`, `TauCeti.exists_isSymm_neg_trace_mul_trace_cube_sub_fin_two`, `TauCeti.eckerHuiskenWeight_witness_four`, `TauCeti.coupled_strict_box_barrier_witness_bool`, `TauCeti.coupled_strict_box_barrier_sharp_no_lower_bool`, `TauCeti.riccati_smoothing_barrier_witness_bool`, `TauCeti.riccati_smoothing_barrier_sharp_large_linear_bool`, `TauCeti.exp_decay_upper_barrier_witness_bool`, `TauCeti.exp_decay_upper_barrier_sharp_neg_init_bool`.

**Sources**: [Ecker & Huisken 1989](https://doi.org/10.2307/1971452), *Mean Curvature Evolution of Entire Graphs*; [Ecker & Huisken 1991](https://doi.org/10.1007/bf01232278), *Interior estimates for hypersurfaces moving by mean curvature*; [Huisken 1984](https://doi.org/10.4310/jdg/1214438998), *Flow by mean curvature of convex surfaces into spheres*; [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Lieberman 1996](https://doi.org/10.1142/3302), *Second Order Parabolic Differential Equations*


### Shifted Elementary Symmetric Curvatures, Outer-Parallel Expansions, and Conformal Formulas

`PaperLib.Geometry.CurvatureFlow.ShiftedCurvatureQuot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/ShiftedCurvatureQuot.lean) · 81 public theorems · 14 definitions · 1,039 lines

Flags: 7 formalization caveats

Under standard Lean axioms, algebraic, combinatorial, and analytic theory for normalized and shifted elementary symmetric curvatures in $\mathbb{H}^{n+1}$, outer-parallel hypersurface curvature transformations (finite curvatures and generalized projective pairs encoding $\kappa_i \in [1, \infty]$), and the Poincaré-ball conformal inner-parallel curvature formula.

**Main declarations**

- **Shifted and generalized curvatures** (extending `normElemSymm` from `ShiftedCurvature`): `TauCeti.shiftedElemSymmCurv` (`_def`, `_zero`, `_one`, `_eq_zero_of_lt`, `_const`, `_const_one`, `_nonneg`, `_pos`), `TauCeti.shiftedCurvQuot` (`_def`, `_const`, `_nonneg`, `_pos`), `TauCeti.mccoyCurvatureAvg_shiftedCurvQuot`, `TauCeti.shiftedElemSymmCurv_eq_sum`, `TauCeti.normElemSymm_eq_sum_shifted`.
- **Newton–Maclaurin and derivative contractions**: `TauCeti.normElemSymm_newton`, `TauCeti.shiftedElemSymmCurv_newton`, `TauCeti.shiftedElemSymmCurv_step_ineq`, `TauCeti.normElemSymmDeriv` (`_def`, `_zero`, `_one`, `_nonneg`), `TauCeti.shiftedCurvQuotDeriv` (`_def`), `TauCeti.sum_normElemSymmDeriv`, `TauCeti.sum_mul_normElemSymmDeriv`, `TauCeti.sum_sq_mul_normElemSymmDeriv`, `TauCeti.shiftedCurv_reaction_identity`, `TauCeti.shiftedCurv_reaction_div_le`, `TauCeti.sum_shiftedCurvQuotDeriv_eq`, `TauCeti.sum_shiftedCurvQuotDeriv_bounds`, `TauCeti.sq_le_sum_sq_mul_shiftedCurvQuotDeriv`.
- **Outer-parallel curvatures and projective densities**: `TauCeti.parallelCurv` (`_def`, `_zero`, `_denom_pos`, `_sub_one`, `_lt_coth`, `_pullback_sff`, `_pullback_sff_sub`), `TauCeti.one_le_parallelCurv`, `TauCeti.genElemSymm` (`_def`, `_zero`, `_eq_zero_of_lt`, `_nonneg`, `_swap`, `_smul_left`, `_mul_eq_normElemSymm`, `_add_smul`, `_eq_sum_shifted`), `TauCeti.genShiftedElemSymm` (`_def`, `_zero`, `_eq_zero_of_lt`, `_eq_genElemSymm`, `_nonneg`, `_mul_eq_shiftedElemSymmCurv`, `_eq_sum`, `_parallelProj`), `TauCeti.parallelProjA` (`_def`, `_zero`, `_sub_parallelProjB`), `TauCeti.parallelProjB` (`_def`, `_zero`, `_eq_exp_add_sinh`), `TauCeti.abs_genShiftedElemSymm_parallelProj_sub_le`, `TauCeti.integral_abs_genShiftedElemSymm_parallelProj_sub_le`, `TauCeti.integral_abs_genShiftedElemSymm_parallelProj_sub_le_linear`, `TauCeti.curvWeight` (`_def`), `TauCeti.parallelCurvWeight` (`_def`), `TauCeti.parallelCurvJacobian` (`_def`), `TauCeti.parallelCurvJacobian_mul_weight_mul_shiftedElemSymmCurv`.
- **Poincaré-ball conformal formulas**: `TauCeti.poincareHypCurv` (`_def`, `_innerParallel_sub_eq`, `_innerParallel_sub_ge`), `TauCeti.euclInnerParallelCurv` (`_def`, `_zero`), `TauCeti.one_lt_of_one_le_poincareHypCurv`.
- **Concrete witnesses**: `TauCeti.shiftedElemSymmCurv_fin_two_witness`, `TauCeti.shiftedCurvQuot_fin_two_witness`, `TauCeti.genShiftedElemSymm_infinite_curv_witness`, `TauCeti.parallelCurv_witness`, `TauCeti.poincareHypCurv_witness`, `TauCeti.shiftedElemSymmCurv_neg_witness`.

**Sources**: [Andrews, Chen & Wei 2021](https://doi.org/10.4171/jems/1059), *Volume preserving flow and Alexandrov-Fenchel type inequalities in hyperbolic space*; [Hu, Li & Wei 2020](https://doi.org/10.1007/s00208-020-02076-4), *Locally constrained curvature flows and geometric inequalities in hyperbolic space*; [Wang & Xia 2014](https://doi.org/10.1016/j.aim.2014.01.024), *Isoperimetric type problems and Alexandrov-Fenchel type inequalities in the hyperbolic space*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Zhu 2002](https://doi.org/10.1090/amsip/032), *Lectures on Mean Curvature Flows*


### Sphere Bundles Over the Circle, Connected-Sum Closure, and Surgery Topology

`PaperLib.Geometry.CurvatureFlow.SurgeryTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CurvatureFlow/SurgeryTopology.lean) · 41 public theorems · 21 definitions · 1,470 lines

Pure differential-topological infrastructure for neck-surgery decompositions of closed smooth `n`-manifolds:

1. Canonical closed smooth `n`-manifolds (`[NeZero n]`): the trivial sphere bundle `CurvatureFlow.SphereProdCircle n` (`Sⁿ⁻¹ × S¹`) and the twisted sphere bundle `CurvatureFlow.TwistedSphereBundle n` (the smooth mapping torus of the coordinate-`0` reflection `CurvatureFlow.sphereReflection n` on `Sⁿ⁻¹`), equipped with `T2Space`, `CompactSpace`, `SecondCountableTopology`, `ChartedSpace (EuclideanSpace ℝ (Fin n))`, `IsManifold (𝓡 n) ∞`, `ConnectedSpace` (for `2 ≤ n`), explicit diffeomorphisms to their product and mapping-torus models, orientability of `CurvatureFlow.SphereProdCircle n`, non-orientability of `CurvatureFlow.TwistedSphereBundle n` (`2 ≤ n`), and non-diffeomorphism between the two.
2. The predicate `CurvatureFlow.IsSphereOrBundleSum n M` characterizing closed `n`-manifolds diffeomorphic to a finite connected sum of copies of `CurvatureFlow.SphereProdCircle n` and `CurvatureFlow.TwistedSphereBundle n` (with the empty sum being `Sⁿ`), proved closed under `TauCeti.IsConnectedSumOf (𝓡 n) ⊤ M A B` for closed connected Hausdorff smooth `n`-manifolds (`2 ≤ n`) via ball relocation, sphere-unit absorption, and associativity.
3. The neck-surgery transition system `CurvatureFlow.ClosedComponent n`, `CurvatureFlow.IsNeckSurgeryStep n`, and `CurvatureFlow.IsNeckSurgerySequence n`, proving that every closed connected smooth `n`-manifold (`2 ≤ n`) reducing to extinction (`[]`) satisfies `CurvatureFlow.IsSphereOrBundleSum n M`, together with positive witnesses and the disconnected sharpness counterexample `Sⁿ ⊔ Sⁿ`.

**Main declarations**

- `CurvatureFlow.SphereProdCircle`, `CurvatureFlow.sphereProdCircleDiffeomorph`, `CurvatureFlow.orientable_sphereProdCircle`.
- `CurvatureFlow.sphereReflection`, `CurvatureFlow.TwistedSphereBundle`, `CurvatureFlow.twistedSphereBundleDiffeomorph`, `CurvatureFlow.not_orientable_twistedSphereBundle`, `CurvatureFlow.isEmpty_sphereProdCircle_diffeomorph_twistedSphereBundle`.
- `CurvatureFlow.IsSphereOrBundleSum`, `CurvatureFlow.IsSphereOrBundleSum.diffeomorph_iff`, `CurvatureFlow.isSphereOrBundleSum_iff_disj`, `CurvatureFlow.isSphereOrBundleSum_iff_exists_isIteratedConnectedSum`, `CurvatureFlow.isSphereOrBundleSum_of_isConnectedSumOf`.
- `CurvatureFlow.ClosedComponent`, `CurvatureFlow.IsNeckSurgeryStep`, `CurvatureFlow.IsNeckSurgerySequence`, `CurvatureFlow.isSphereOrBundleSum_of_isNeckSurgerySequence_nil`, `CurvatureFlow.isSphereOrBundleSum_of_neckSurgeryExtinction`, `CurvatureFlow.exists_isNeckSurgerySequence_nil_connectedSum`, `CurvatureFlow.sharpness_sum_sphere_disconnected`.

**Sources**: [Huisken & Sinestrari 2008](https://doi.org/10.1007/s00222-008-0148-4), *Mean curvature flow with surgeries of two-convex hypersurfaces*; [Brendle & Huisken 2015](https://doi.org/10.1007/s00222-015-0599-3), *Mean curvature flow with surgery of mean convex surfaces in R^3 R 3*; [Kleiner & Lott 2008](https://doi.org/10.2140/gt.2008.12.2587), *Notes on Perelman's papers*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


