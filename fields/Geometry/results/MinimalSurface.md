# Minimal Surface

Area `PaperLib.Geometry.MinimalSurface` of DeepMind's PaperLib: 27 modules, 1,162 public theorems, 195 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Allard/TiltExcessHarmonic` | 7 | Tilt-Excess Inequality, Lipschitz Approximation, and Harmonic Blow-Up |
| `Allard/TiltExcessHarmonicCore1` | 27 | Tilt-Excess Inequality, Lipschitz Approximation, and Vitali Covering |
| `Allard/VarifoldMonotonicity` | 2 | Stationary Varifolds, First Variation, and Monotonicity Formula |
| `Allard/VarifoldMonotonicityCore1` | 28 | Stationary Varifolds, First Variation, and Monotonicity Formula |
| `Basic` | 65 | Ambient Euclidean Projections, Cylindrical Radius, and Vertical Reflection |
| `CalibratedMinimal` | 16 | Calibrated Minimal Graphs and Special Lagrangian Bridges |
| `CatenoidGraph` | 84 | The Catenoid Profile and Catenoidal Minimal Graphs |
| `FractionalPerimeter/MinimalGraphs` | 24 | Nonlocal Minimal Graphs and DSV Stickiness Pillars |
| `HigherGradient` | 2 | Korevaar Interior Gradient Estimate for Minimal Graphs |
| `MaximumPrinciple` | 49 | Maximum and Comparison Principles for Minimal Graphs |
| `MinimalGraph` | 128 | Minimal Graphs over Planar Domains and Extrinsic Bridges |
| `MultiValuedGraph` | 127 | Multi-Valued Minimal Graphs and the Standard Helicoid |
| `PolarCover` | 118 | Polar Covering of the Punctured Plane |
| `PolarScaling` | 63 | Polar Rescaling Invariance for Multi-Valued Minimal Graphs |
| `Stability` | 77 | Divergence-Form Minimal Graph Equation, Area Calibration, and Logarithmic Cutoffs |
| `SubmanifoldMeanCurvature` | 33 | Ambient Second Fundamental Form, Mean Curvature, and Closed Minimal Submanifolds |
| `VolumeSpectrum` | 53 | Almgren–Pitts–Marques–Neves Volume Spectrum, Bumpiness, Weyl Law, and Equidistribution |
| `Weierstrass/Curvature` | 14 | Ambient Weierstrass Curvature Tensor and Gaussian Curvature |
| `Weierstrass/Frame` | 65 | Euclidean--Complex Bridge, Ambient Frame, Dyadic Outer Products, and Tangent Projectors |
| `Weierstrass/GaussMap` | 46 | Orthonormal Moving Frame and Stereographic Gauss Map |
| `Weierstrass/Immersion` | 22 | Weierstrass Minimal Immersions and Canonical Surfaces |
| `Weierstrass/Mobius` | 36 | Spherical Conformal Isometries and Area-Preserving Möbius Transformations |
| `Weierstrass/Rigidity` | 14 | Local-to-Global Spherical Conformal Rigidity and Spinor Equivariance |
| `Weierstrass/Tangents` | 29 | Weierstrass Null Integrand, Coordinate Tangents, and Isothermal Conformality |
| `WeierstrassFourSpace` | 31 | Weierstrass--Enneper Representation in Euclidean Four-Space |
| `WenteParameters` | 1 | Closing Parameters for Abresch's Family of Wente Tori |
| `WenteParametrization` | 1 | Abresch's Explicit Angle-Coordinate Parametrization of Wente's CMC Torus |

### Tilt-Excess Inequality, Lipschitz Approximation, and Harmonic Blow-Up

`PaperLib.Geometry.MinimalSurface.Allard.TiltExcessHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Allard/TiltExcessHarmonic.lean) · 7 public theorems · 3 definitions · 606 lines

Core regularity estimates for rectifiable varifolds with bounded generalized mean curvature:

1. The Caccioppoli / tilt-excess inequality bounding the tilt excess on a half-ball by the height excess and a mean-curvature term.
2. Lipschitz graph approximation of cone-bounded good sets via McShane extension, together with a Vitali covering measure estimate for the bad tilt-excess set.
3. Harmonic blow-up convergence for minimal surface graphs, quadratic excess decay from second-order Taylor bounds, and geometric excess-decay iteration.

**Public declarations** (extracted from source; the module docstring lists none)

`badTiltSet_measure_le`, `dirichletInner`, `IsWeaklyHarmonicOn`, `fnHeightExcess`, `blowup_isWeaklyHarmonic`, `harmonic_heightExcess_decay`, `excess_decay_iteration`

**Literature-linked results**

- *theorem, exact match* — Defines the pointwise Dirichlet inner product, weakly harmonic functions on balls, and normalized L2 height excess for graphs. (3 declarations; Allard 1972; Simon 1984)
- *theorem, exact match* — Proves the Vitali bad tilt-excess set measure bound, harmonic blow-up of minimal surface graphs, quadratic harmonic height-excess decay, and geometric excess-decay iteration. (7 declarations; Allard 1972; Simon 1984)

**Sources**: [Simon 1984](https://openalex.org/W1603289878), *Lectures on Geometric Measure Theory*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*


### Tilt-Excess Inequality, Lipschitz Approximation, and Vitali Covering

`PaperLib.Geometry.MinimalSurface.Allard.TiltExcessHarmonicCore1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Allard/TiltExcessHarmonicCore1.lean) · 27 public theorems · 6 definitions · 1,257 lines

Core regularity infrastructure for rectifiable `k`-varifolds in `ℝⁿ` with bounded generalized mean curvature:

1. Projections onto orthogonal complements, Hilbert–Schmidt norm, scale-invariant `L²` tilt and height excesses, and the Caccioppoli / tilt-excess inequality bounding tilt excess on a half-ball by height excess plus a mean-curvature term.
2. Lipschitz graph approximation of cone-bounded sets via coordinatewise McShane–Whitney extension.
3. The bad tilt-excess set and the finite Vitali `5r`-covering lemma in metric spaces.

**Main definitions**

- `perpProj`: orthogonal projection `P_P^⊥ = id - P_P` onto the orthogonal complement `Pᗮ`.
- `hsNormSq`: squared Hilbert–Schmidt norm of a continuous linear endomorphism of `ℝⁿ`.
- `tiltExcess`: scale-invariant `L²` tilt excess of a rectifiable varifold relative to a plane.
- `heightExcess`: scale-invariant `L²` height excess of a rectifiable varifold relative to a plane.
- `IsConeBounded`: cone-boundedness predicate for subsets over a linear subspace.
- `badTiltSet`: points in `B(x₀, r/2)` where the tilt excess exceeds `δ` at some scale in `(0, r/2]`.

**Main results**

- `hsNormSq_planeProj_sub_eq`: Hilbert–Schmidt identity `‖P_S - P_P‖_HS² = 2 ‖P_P^⊥ ∘ P_S‖_HS²` for subspaces of equal dimension.
- `caccioppoli_tiltExcess_inequality`: Caccioppoli / tilt-excess inequality for rectifiable varifolds with bounded generalized mean curvature.
- `stationary_tiltExcess_inequality`: specialization of the tilt-excess inequality to stationary varifolds.
- `exists_lipschitz_graph_of_isConeBounded`: McShane–Whitney Lipschitz graph approximation of cone-bounded sets.
- `finite_vitali_five_covering`: finite Vitali `5r`-covering lemma in pseudo-metric spaces.

**Literature-linked results**

- *theorem, exact match* — Defines orthogonal complement projections, squared Hilbert-Schmidt norm, scale-invariant tilt and height excesses, L-cone-bounded sets, and the bad tilt-excess set. (6 declarations; Allard 1972; Simon 1984)
- *theorem, exact match* — Proves orthogonal complement and Hilbert-Schmidt projection identities, the Caccioppoli tilt-excess inequality for bounded mean curvature and stationary varifolds, coordinatewise McShane-Whitney Lipschitz extension, Lipschitz graph approximation, and finite Vitali 5r-covering. (27 declarations; Allard 1972; Simon 1984)

**Sources**: [Simon 1984](https://openalex.org/W1603289878), *Lectures on Geometric Measure Theory*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*


### Stationary Varifolds, First Variation, and Monotonicity Formula

`PaperLib.Geometry.MinimalSurface.Allard.VarifoldMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Allard/VarifoldMonotonicity.lean) · 2 public theorems · 0 definitions · 324 lines

This module develops the foundational theory of rectifiable `k`-varifolds in `ℝⁿ`, their first variation `δV(X)`, generalized mean curvature `H`, and Allard's monotonicity formula:

1. Monotonicity of `ρ ↦ exp (Λ * ρ) * ρ⁻ᵏ * μ_V(B(x₀, ρ))` for varifolds with generalized mean curvature bounded by `Λ` (and exact monotonicity of `ρ⁻ᵏ * μ_V(B(x₀, ρ))` for stationary varifolds).
2. Existence and upper semicontinuity of the `k`-dimensional density `Θᵏ(μ_V, x)`.
3. Uniform local mass bounds, existence of conical tangent functionals via weak-* compactness, and vanishing of the rescaled first variation in the blow-up limit.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_tangentConeFunctional`, `tendsto_rescaled_firstVariation`

**Literature-linked results**

- *theorem, exact match* — Proves existence of nonnegative linear tangent cone functionals with exact conical mass bounds and vanishing of rescaled first variation in the blow-up limit. (2 declarations; Allard 1972; Simon 1984)

**Sources**: [Simon 1984](https://openalex.org/W1603289878), *Lectures on Geometric Measure Theory*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*


### Stationary Varifolds, First Variation, and Monotonicity Formula

`PaperLib.Geometry.MinimalSurface.Allard.VarifoldMonotonicityCore1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Allard/VarifoldMonotonicityCore1.lean) · 28 public theorems · 18 definitions · 1,420 lines

This module develops the foundational theory of rectifiable `k`-varifolds in `ℝⁿ`, their first variation `δV(X)`, generalized mean curvature `H`, and Allard's monotonicity formula:

1. Monotonicity of `ρ ↦ exp (Λ * ρ) * ρ⁻ᵏ * μ_V(B(x₀, ρ))` for varifolds with generalized mean curvature bounded by `Λ` (and exact monotonicity of `ρ⁻ᵏ * μ_V(B(x₀, ρ))` for stationary varifolds).
2. Existence and upper semicontinuity of the `k`-dimensional density `Θᵏ(μ_V, x)`.
3. Uniform local mass bounds, existence of conical tangent functionals via weak-* compactness, and vanishing of the rescaled first variation in the blow-up limit.

**Public declarations** (extracted from source; the module docstring lists none)

`Euc`, `planeProj`, `tangentialDiv`, `radialField`, `planeProj_def`, `planeProj_apply`, `planeProj_apply_eq_coe`, `planeProj_selfAdjoint`, `planeProj_idempotent`, `norm_planeProj_le`, `inner_planeProj_left`, `inner_planeProj_self`, `trace_planeProj`, `tangentialDiv_def`, `tangentialDiv_eq_sum`, `norm_sq_planeProj_add_perp`, `RectifiableVarifold`, `firstVariation`, `firstVariation_def`, `HasGeneralizedMeanCurvature`, `IsStationary`, `HasBoundedMeanCurvature`, `isStationary_iff`, `IsStationary.hasBoundedMeanCurvature_zero`, `diracVarifold`, `isStationary_diracVarifold`, `hermiteCutoff`, `smoothedMassRatio`, `massRatio`, `massRatio_def`, `massRatio_nonneg`, `massRatio_zero_measure`, `allard_monotonicity_formula`, `stationary_monotonicity_formula`, `density`, `tendsto_massRatio_density`, `upperSemicontinuous_density`, `rescaleMeasure`, `rescaleMeasure_def`, `CompactTestFun` …

**Literature-linked results**

- *theorem, exact match* — Defines orthogonal plane projections, tangential divergence, radial fields, rectifiable k-varifolds, first variation, generalized mean curvature, stationarity, mass ratios, k-dimensional density, rescaled measures, and tangent cone functionals. (18 declarations; Allard 1972; Simon 1984)
- *theorem, exact match* — Proves Allard monotonicity formula for bounded generalized mean curvature and stationary varifolds, existence and upper semicontinuity of density, Dirac 0-varifold stationarity, tangential divergence identities, and rescaled ball mass bounds. (28 declarations; Allard 1972; Simon 1984)

**Sources**: [Simon 1984](https://openalex.org/W1603289878), *Lectures on Geometric Measure Theory*; [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*


### Ambient Euclidean Projections, Cylindrical Radius, and Vertical Reflection

`PaperLib.Geometry.MinimalSurface.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Basic.lean) · 65 public theorems · 5 definitions · 393 lines

Baseline Euclidean ambient-space infrastructure on `ℝ³ = EuclideanSpace ℝ (Fin 3)` and the horizontal base plane `ℝ² = EuclideanSpace ℝ (Fin 2)` for minimal surface theory in `ℝ³`, built with bundled Mathlib continuous linear maps and linear isometries and bridged to `TauCeti.graphImmersion`, `TauCeti.graphUpwardNormal`, and `TauCeti.graphAreaElement`.

**Main declarations**

- `MinimalSurface.horizontalProj`: orthogonal projection `ℝ³ →L[ℝ] ℝ²`, `(x₀, x₁, x₂) ↦ (x₀, x₁)`.
- `MinimalSurface.heightCoord`: vertical coordinate functional `ℝ³ →L[ℝ] ℝ`, `x ↦ x 2`.
- `MinimalSurface.horizontalIncl`: isometric inclusion `ℝ² →ₗᵢ[ℝ] ℝ³`, `(x₀, x₁) ↦ (x₀, x₁, 0)`.
- `MinimalSurface.heightReflection`: involutive vertical reflection `ℝ³ ≃ₗᵢ[ℝ] ℝ³`, `(x₀, x₁, x₂) ↦ (x₀, x₁, -x₂)`.
- `MinimalSurface.cylindricalRadius`: horizontal distance `r(x) = ‖horizontalProj x‖` from the vertical `x₂`-axis, with Pythagorean decomposition `norm_sq_eq_cylindricalRadius_sq_add_heightCoord_sq`, scaling, reflection invariance, zero-locus characterization, and continuity.
- `MinimalSurface.eq_iff_horizontalProj_and_heightCoord`, `MinimalSurface.eq_horizontalIncl_add_heightCoord`: cylindrical extensionality and orthogonal decomposition in `ℝ³`.
- `MinimalSurface.graphImmersion_zero_of_eq_zero`: origin preservation for `TauCeti.graphImmersion u` when `u 0 = 0`.
- `MinimalSurface.witness_vertical_axis`, `MinimalSurface.witness_horizontal_plane`: nontrivial separating witnesses on `ℝ³`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.573), *The space of embedded minimal surfaces of fixed genus in a 3-manifold IV; Locally simply connected*; [Meeks & Rosenberg 2005](https://doi.org/10.4007/annals.2005.161.727), *The uniqueness of the helicoid*


### Calibrated Minimal Graphs and Special Lagrangian Bridges

`PaperLib.Geometry.MinimalSurface.CalibratedMinimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/CalibratedMinimal.lean) · 16 public theorems · 3 definitions · 310 lines

Theory under standard Lean axioms of the calibrated minimal-graph area excess, integral area comparison for divergence-free graph fluxes, calibrated special Lagrangian bases of arbitrary real phase, Harvey–Lawson calibration inequalities, and special Lagrangian gradient graphs.

**Main declarations**

- `PaperLib.Geometry.MinimalSurface.graphCalibrationExcess`, `PaperLib.Geometry.MinimalSurface.minimalGraph_calibrated_area_comparison`, `PaperLib.Geometry.MinimalSurface.isMinimalGraphOn_calibrated_excess`: pointwise calibrated area excess, nonnegativity, strict positivity off matching gradients, quantitative quadratic lower bound, integral comparison, and 2D minimal-graph specialization.
- `PaperLib.Geometry.MinimalSurface.IsCalibratedSpecialLagrangianBasis`, `PaperLib.Geometry.MinimalSurface.re_rotated_stdHolomorphicVolumeForm_le_one`, `PaperLib.Geometry.MinimalSurface.re_rotated_stdHolomorphicVolumeForm_eq_one_iff`, `PaperLib.Geometry.MinimalSurface.isCalibratedSpecialLagrangianBasis_iff_lagrangianAngle`, and PaperLib.Geometry.MinimalSurface.isCalibratedSpecialLagrangianBasis_stdRotatedLagrangianBasis_arctan for phase-$\theta$ calibrated special Lagrangian frames, Harvey–Lawson calibration inequality and equality characterization, Lagrangian angle equivalence, and rotated eigenbasis bridge.
- `PaperLib.Geometry.MinimalSurface.IsSpecialLagrangianGraph`, `PaperLib.Geometry.MinimalSurface.IsSpecialLagrangianGraph.specialLagrangian_pde_eq_zero`: $C^2$ special Lagrangian gradient graphs and polynomial special Lagrangian PDE.

**Literature-linked results**

- *theorem, close match* — Minimal-graph calibration excess inequalities and integral area comparison, Harvey-Lawson special Lagrangian calibration bounds and equality characterizations, and Lagrangian phase bridges. (16 declarations; Fischer-Colbrie & Schoen 1980; Harvey & Lawson 1982)

**Sources**: [Fischer-Colbrie & Schoen 1980](https://doi.org/10.1002/cpa.3160330206), *The structure of complete stable minimal surfaces in 3-manifolds of non-negative scalar curvature*; [Harvey & Lawson 1982](https://doi.org/10.1007/bf02392726), *Calibrated geometries*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Joyce 2007](https://doi.org/10.1093/oso/9780199215607.001.0001), *Riemannian Holonomy Groups and Calibrated Geometry*


### The Catenoid Profile and Catenoidal Minimal Graphs

`PaperLib.Geometry.MinimalSurface.CatenoidGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/CatenoidGraph.lean) · 84 public theorems · 4 definitions · 769 lines

Flags: 1 formalization caveat

Radial catenoid profile `u_c(ρ) = c * Real.log ((ρ + √(ρ ^ 2 - c ^ 2)) / c) = c * Real.arcosh (ρ / c)`, open waist-disk exterior `E_c = {x ∈ ℝ² | c < ‖x‖}`, and upper/lower catenoid minimal graphs `x ↦ ±u_c(‖x‖)` over `E_c`.

**Main declarations**

- `MinimalSurface.catenoidProfile`: radial profile bridged to `Real.arcosh` (`catenoidProfile_eq_mul_arcosh`), with scaling homogeneity, hyperbolic inversions (`cosh_catenoidProfile`, `sinh_catenoidProfile`, `catenoidProfile_cosh`), positivity, zero locus, strict monotonicity on `[c, ∞)`, continuity, `HasStrictDerivAt`/`HasDerivAt`, `C^n` smoothness (`contDiffOn_catenoidProfile`), two-sided logarithmic bounds (`catenoidProfile_log_bounds`), divergence to `+∞`, and radial slope decay (`tendsto_deriv_catenoidProfile_atTop`).
- `MinimalSurface.catenoidExterior`: open exterior domain `{x : ℝ² | c < ‖x‖}`, with membership characterization, openness, antitonicity, reflection, rotational / linear-isometry (`mem_catenoidExterior_iff_of_norm_eq`, `linearIsometry_mem_catenoidExterior_iff`, `linearIsometryEquiv_mem_catenoidExterior_iff`, `preimage_linearIsometry_catenoidExterior`, `preimage_linearIsometryEquiv_catenoidExterior`, `image_linearIsometryEquiv_catenoidExterior`), and scaling symmetry (`smul_mem_catenoidExterior_iff`, `image_smul_catenoidExterior`), nonemptiness, and positive/negative boundary witnesses.
- `MinimalSurface.catenoidGraph`: upper catenoid graph `x ↦ catenoidProfile c ‖x‖`, with parity, rotational / linear-isometry invariance (`catenoidGraph_eq_of_norm_eq`, `catenoidGraph_comp_linearIsometry`, `catenoidGraph_comp_linearIsometryEquiv`), dilation equivariance, hyperbolic inversion, continuity on `{‖x‖ ≥ c}`, `C^n` smoothness (`contDiffOn_catenoidGraph`), and logarithmic bounds (`catenoidGraph_log_bounds`, `catenoidGraph_ge_mul_log_two`).
- Closed-form derivatives, PDE, and curvatures on `catenoidExterior c`: `hasFDerivAt_catenoidGraph`, `partialX_catenoidGraph`, `partialY_catenoidGraph`, `gradient_catenoidGraph`, `graphGradSq_catenoidGraph`, `graphAreaElement_catenoidGraph`, `partialXX_catenoidGraph`, `partialXY_catenoidGraph`, `partialYY_catenoidGraph`, `laplacian_catenoidGraph`, `hessianDet_catenoidGraph`, `minimalGraphOp_catenoidGraph`, `isMinimalGraphOn_catenoid`, `isMinimalGraphOn_lowerCatenoid`, `graphMeanCurvature_catenoidGraph`, `meanCurvature_catenoidGraph`, `isMinimalAt_catenoidGraph`, `graphGaussCurvature2D_catenoidGraph`, `gaussCurvature_catenoidGraph`, `gaussCurvature_catenoidGraph_neg`.
- Separating and non-flatness witnesses: `witness_catenoidExterior_mem_and_notMem`, `witness_catenoidGraph_curved`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Meeks & Rosenberg 2005](https://doi.org/10.4007/annals.2005.161.727), *The uniqueness of the helicoid*; [Fischer-Colbrie & Schoen 1980](https://doi.org/10.1002/cpa.3160330206), *The structure of complete stable minimal surfaces in 3-manifolds of non-negative scalar curvature*


### Nonlocal Minimal Graphs and DSV Stickiness Pillars

`PaperLib.Geometry.MinimalSurface.FractionalPerimeter.MinimalGraphs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/FractionalPerimeter/MinimalGraphs.lean) · 24 public theorems · 2 definitions · 914 lines

Flags: **2 megatheorems** (stated, not proved) · 3 results depend on megatheorems

This module develops the `C^{1,α}` boundary regularity predicate `PaperLib.MeasureTheory.IsC1AlphaOn` under standard Lean axioms, its algebraic and invariance API, linear-isometry invariance of local fractional almost minimality, base-case witnesses and hypothesis-sharpness counterexamples under standard Lean axioms, and the canonical pillars of Dipierro--Savin--Valdinoci (2016, 2020), Lombardini (2018), Barrios--Figalli--Valdinoci (2014), and Cabré--Cozzi (2019) for two-dimensional nonlocal `s`-minimal graphs, deriving the genericity of stickiness from boundary `C^{1,η}` regularity, graph comparison, and the nonlocal Euler--Lagrange equation.

**Megatheorems (literature results taken as axioms)**

- `dipierro_savin_valdinoci_exists_minimalGraph` — Existence and interior smoothness of 2D nonlocal minimal graphs [Dipierro, Savin & Valdinoci 2016; Lombardini 2018; Barrios, Figalli & Valdinoci 2014; Cabré & Cozzi 2019]
- `dipierro_savin_valdinoci_cont_implies_diff` — Continuity at the boundary implies `C^{1,η}` regularity for 2D nonlocal minimal graphs [Dipierro, Savin & Valdinoci 2020; Dipierro, Savin & Valdinoci 2016]

**Main definitions**

- `PaperLib.MeasureTheory.IsC1AlphaOn`: proved under standard Lean axioms, the `C^{1,α}` regularity predicate `ContDiffOn ℝ 1 u S ∧ ∃ C : ℝ≥0, HolderOnWith C α.toNNReal (derivWithin u S) S`.

**Main results**

- `PaperLib.MeasureTheory.isC1AlphaOn_const`, `PaperLib.MeasureTheory.isC1AlphaOn_id`, `PaperLib.MeasureTheory.IsC1AlphaOn.smul`, `PaperLib.MeasureTheory.IsC1AlphaOn.neg`, `PaperLib.MeasureTheory.IsC1AlphaOn.add`, `PaperLib.MeasureTheory.IsC1AlphaOn.sub`, `PaperLib.MeasureTheory.IsC1AlphaOn.mono`, `PaperLib.MeasureTheory.IsC1AlphaOn.mono_exponent`, and `PaperLib.MeasureTheory.IsC1AlphaOn.comp_neg`: algebraic, restriction, reflection, and exponent-monotonicity API for `PaperLib.MeasureTheory.IsC1AlphaOn`.
- `PaperLib.MeasureTheory.nonlocalInteraction_preimage_linearIsometryEquiv`, `PaperLib.MeasureTheory.fractionalPerimeter_preimage_linearIsometryEquiv`, `PaperLib.MeasureTheory.IsFractionalAlmostMinimalOn.preimage_linearIsometryEquiv`, and `PaperLib.MeasureTheory.IsFractionalLocallyAlmostMinimal.preimage_linearIsometryEquiv`: linear-isometry invariance of nonlocal interaction, fractional perimeter, and fractional almost minimality.
- Base cases and hypothesis-sharpness counterexamples under standard Lean axioms: `PaperLib.MeasureTheory.isFractionalLocallyAlmostMinimal_const_subgraph`, `PaperLib.MeasureTheory.not_isC1AlphaOn_abs`, `PaperLib.MeasureTheory.not_isC1AlphaOn_step`, and `PaperLib.MeasureTheory.not_stickiness_of_zero_perturbation` (together with unnamed `example` witnesses for constant minimal graphs).
- Canonical `megatheorem`s and `@[megatheorem_corollary]` theorems:
- `PaperLib.MeasureTheory.dipierro_savin_valdinoci_exists_minimalGraph`
- `PaperLib.MeasureTheory.dipierro_savin_valdinoci_cont_implies_diff`
- `PaperLib.MeasureTheory.dipierro_savin_valdinoci_genericity_stickiness`
- `PaperLib.MeasureTheory.dipierro_savin_valdinoci_genericity_stickiness_right`

**Literature-linked results**

- *theorem, close match* — Algebraic closure and sharpness counterexamples for C^{1,alpha} regularity, linear-isometry invariance of local fractional almost minimality, and zero-perturbation non-stickiness. (22 declarations; Dipierro, Savin & Valdinoci 2016; Caffarelli, Roquejoffre & Savin 2010)
- *theorem, exact match* — Existence and interior C^{1,alpha} smoothness of two-dimensional locally s-minimal graphs for continuous exterior data. (1 declaration; Dipierro, Savin & Valdinoci 2016; Lombardini 2018; Barrios, Figalli & Valdinoci 2014; Cabré & Cozzi 2019)
- *theorem, exact match* — Boundary continuity implies C^{1,eta} regularity for every eta in (0, min(alpha, (1+s)/2)) across the boundary endpoint for two-dimensional locally s-minimal graphs. (1 declaration; Dipierro, Savin & Valdinoci 2020; Dipierro, Savin & Valdinoci 2016)
- *theorem, close match* — Genericity of left-endpoint and right-endpoint boundary stickiness under positive exterior perturbations, deduced from the DSV existence and boundary-regularity pillars. (2 declarations; Dipierro, Savin & Valdinoci 2020; Dipierro, Savin & Valdinoci 2016)

**Sources**: [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Bucur & Valdinoci 2016](https://doi.org/10.1007/978-3-319-28739-3), *Nonlocal Diffusion and Applications*; [Dipierro, Savin & Valdinoci 2016](https://doi.org/10.1007/s00526-016-1020-9), *Graph properties for nonlocal minimal surfaces*; [Barrios, Figalli & Valdinoci 2014](https://doi.org/10.2422/2036-2145.201202_007), *Bootstrap regularity for integro-differential operators and its application to nonlocal minimal surfaces*; [Caffarelli, Roquejoffre & Savin 2010](https://doi.org/10.1002/cpa.20331), *Nonlocal minimal surfaces*; [Lombardini 2018](https://doi.org/10.4171/ifb/402), *Approximation of sets of finite fractional perimeter by smooth sets and comparison of local and global s-minimal surfaces*; [Cabré & Cozzi 2019](https://doi.org/10.1215/00127094-2018-0052), *A gradient estimate for nonlocal minimal graphs*; [Dipierro, Savin & Valdinoci 2020](https://doi.org/10.1007/s00220-020-03771-8), *Nonlocal Minimal Graphs in the Plane are Generically Sticky*; [Dipierro, Savin & Valdinoci 2016](https://doi.org/10.1016/j.jfa.2016.11.016), *Boundary behavior of nonlocal minimal surfaces*


### Korevaar Interior Gradient Estimate for Minimal Graphs

`PaperLib.Geometry.MinimalSurface.HigherGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/HigherGradient.lean) · 2 public theorems · 2 definitions · 1,150 lines

This module proves the differential inequality for the graphical area element and the quantitative Korevaar (1986) interior gradient bound for classical `C³` solutions of the minimal graph equation `graphMeanCurvature u = 0` on a ball `Metric.ball x₀ r` in `EuclideanSpace ℝ (Fin n)`:

**Main declarations**

- `PaperLib.Geometry.MinimalSurface.two_mul_quad_fderiv_graphAreaElement_le`: fundamental differential inequality `2 ∑ g^{ij} v_i v_j ≤ v ∑ g^{ij} v_{ij}` for the graphical area element `v = √(1 + ‖∇ u‖²)`.
- `PaperLib.Geometry.MinimalSurface.norm_gradient_le_of_graphMeanCurvature_eq_zero`: Korevaar's interior gradient estimate on `EuclideanSpace ℝ (Fin n)`.

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Korevaar 1986](https://doi.org/10.1090/pspum/045.2/843597), *An easy proof of the interior gradient bound for solutions to the prescribed mean curvature equation*; [Bombieri, De Giorgi & Miranda 1969](https://doi.org/10.1007/bf00281503), *Una maggiorazione a priori relativa alle ipersuperfici minimali non parametriche*; [Trudinger 1972](https://doi.org/10.1073/pnas.69.4.821), *A New Proof of the Interior Gradient Bound for the Minimal Surface Equation in n Dimensions*


### Maximum and Comparison Principles for Minimal Graphs

`PaperLib.Geometry.MinimalSurface.MaximumPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/MaximumPrinciple.lean) · 49 public theorems · 0 definitions · 708 lines

Second-derivative local extremum tests, quasilinear elliptic comparison principles, Dirichlet uniqueness, affine and constant boundary barriers, and sharpness witnesses for minimal graphs `u : ℝ² → ℝ` over planar domains `Ω ⊆ ℝ²`.

**Main declarations**

- **Hessian & local extremum tests**: `fderiv_fderiv_apply_eq_partials`, `fderiv_fderiv_self_eq_partials`, `continuousOn_partials_of_contDiffOn`, linearity of second partials (`partial*_add`, `partial*_sub`, `partials_add_at`, `partials_sub_at`), first-derivative vanishing (`isLocalMin_partial*_eq_zero`, `isLocalMax_partial*_eq_zero`), `isLocalMin_hessian_nonneg`, `isLocalMax_hessian_nonpos`, and trace/determinant corollaries.
- **Comparison principles**: `minimalGraphOp_comparison_principle`, `minimalGraph_comparison_principle`, `minimalGraph_sub_le_of_frontier_sub_le`, `minimalGraph_abs_sub_le_of_frontier_abs_sub_le`, `subsolution_le_of_frontier_le`, `le_supersolution_of_le_frontier`.
- **Dirichlet uniqueness & barriers**: `minimalGraph_eq_of_eq_on_frontier`, affine barriers (`TauCeti.IsAffineGraphFunOn`, `TauCeti.IsAffineGraphFun`, explicit `a * x 0 + b * x 1 + c`), and constant, `Set.Icc m M`, and `|u x| ≤ M` bounds.
- **Witnesses**: `witness_scherk_saddle_at_zero`, `witness_paraboloid_localMin`, `witness_comparison_scherk_ball`, `witness_comparison_fails_unbounded`, `witness_comparison_fails_nonminimal`.

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Meeks & Rosenberg 2005](https://doi.org/10.4007/annals.2005.161.727), *The uniqueness of the helicoid*; [Fischer-Colbrie & Schoen 1980](https://doi.org/10.1002/cpa.3160330206), *The structure of complete stable minimal surfaces in 3-manifolds of non-negative scalar curvature*


### Minimal Graphs over Planar Domains and Extrinsic Bridges

`PaperLib.Geometry.MinimalSurface.MinimalGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/MinimalGraph.lean) · 128 public theorems · 10 definitions · 1,006 lines

Planar partial derivatives, the quasilinear minimal surface PDE operator `minimalGraphOp`, and the minimal graph predicate `IsMinimalGraphOn` for height functions `u : ℝ² → ℝ` over open planar domains `Ω ⊆ ℝ²`. Reuses `TauCeti.graphImmersion`, `TauCeti.graphAreaElement`, `TauCeti.graphUpwardNormal`, `TauCeti.graphMetricMatrix`, `TauCeti.graphMeanCurvature`, `TauCeti.graphGaussCurvature2D`, `TauCeti.IsAffineGraphFunOn`, `TauCeti.scherkSquare`, and `TauCeti.scherkSurfaceFun` directly without duplicating graph geometry carriers.

**Main declarations**

- `graphImage`: geometric graph `TauCeti.graphImmersion u '' Ω ⊆ ℝ³` with projection/height characterizations (`mem_graphImage_iff`, `mem_graphImage_iff_proj`, `graphImage_mono`).
- `partialX`, `partialY`, `partialXX`, `partialXY`, `partialYY`, `graphGradSq`: planar partial derivatives and squared gradient norm, bridged to `∇ u` and `TauCeti.graphAreaElement`, with Schwarz symmetry (`partialX_partialY_eq_partialXY`), second Fréchet derivative bridges, local congruence (`*_congr_nhds`, `partials_eq_of_eqOn_open`), regularity, algebraic laws, 1D slice derivatives (`partialX_eq_of_hasDerivAt`, `partialY_eq_of_hasDerivAt`), and separable derivatives.
- `minimalGraphOp`, `IsMinimalGraphOn`, `normalGraphCurvatureSq`: minimal surface PDE operator, `C²` minimal graph predicate on open domains, and Hessian Frobenius norm squared.
- Extrinsic bridges to `ParametricSurface` and `TauCeti`: `paramTangent`, `normalCross`, `unitNormal`, `firstFundForm`, `secondFundFormMat`, `gaussCurvature`, `graphMeanCurvature`, `meanCurvature`, and `IsMinimalAt` equivalences.
- Examples & separating witnesses: affine graphs (`isMinimalGraphOn_affine`, `isMinimalGraphOn_of_isAffineGraphFunOn`), Scherk's minimal surface (`isMinimalGraphOn_scherkSurfaceFun`, `isMinimalGraphOn_neg_scherkSurfaceFun`, `scherkSurfaceFun_curved_at_zero`), and the non-minimal paraboloid (`minimalGraphOp_paraboloid`, `four_le_minimalGraphOp_paraboloid`, `not_isMinimalGraphOn_paraboloid_of_nonempty`, `not_isMinimalGraphOn_paraboloid`).

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Fischer-Colbrie & Schoen 1980](https://doi.org/10.1002/cpa.3160330206), *The structure of complete stable minimal surfaces in 3-manifolds of non-negative scalar curvature*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.573), *The space of embedded minimal surfaces of fixed genus in a 3-manifold IV; Locally simply connected*


### Multi-Valued Minimal Graphs and the Standard Helicoid

`PaperLib.Geometry.MinimalSurface.MultiValuedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/MultiValuedGraph.lean) · 127 public theorems · 14 definitions · 1,058 lines

Flags: 2 formalization caveats

Polar coordinate differential calculus, the polar minimal surface PDE operator `polarMinimalGraphOp`, the exact polar-to-Cartesian PDE bridge with `minimalGraphOp`, sheet separation, embedded `N`-valued minimal graphs over planar annuli `A(r₁, r₂)`, and positive, negative, and sharpness witnesses (the standard helicoid, zero-pitch flat sheets, the radial paraboloid, and origin degeneracy of the polar inverse-radius weights).

**Main declarations**

- `polarRho`, `polarTheta`, `polarRhoRho`, `polarRhoTheta`, `polarThetaTheta`, `polarGradSq`: polar partials and intrinsic squared gradient norm `u_ρ² + ρ⁻² u_θ²` with `_def`, germ congruence, constant, negation, translation, linearity, product, slice, and Schwarz symmetry APIs.
- `polarMinimalGraphOp`, `IsPolarMinimalGraphOn`: polar minimal surface PDE operator and `C²` solution predicate on open `S ⊆ polarCover`, with `isPolarMinimalGraphOn_iff`, `.mono`, `.neg`, `.add_const`, and `.congr`.
- Polar-to-Cartesian bridge: `fderiv_polarMap_apply_{fst,snd}`, `polar*_comp_polarMap`, `polarGradSq_comp_polarMap`, `polarMinimalGraphOp_comp_polarMap`, `isPolarMinimalGraphOn_comp_polarMap`.
- `sheetSeparation`, `HasDisjointSheetsOn`, `polarNValuedDomain`, `MultiValuedMinimalGraph`, `EmbeddedMultiValuedMinimalGraph`: sheet separation `u (ρ, θ + 2π) - u (ρ, θ)`, analytic disjoint sheets, `(r₁, r₂) × (-π N, π N)`, and 3D injectivity equivalence `injOn_polarGraphPoint_iff`.
- `helicoidPolar`: standard helicoid `u_c(ρ, θ) = c θ` giving embedded `N`-valued minimal graphs (`c ≠ 0`), separating zero-pitch flat sheets (`c = 0`, `2 ≤ N`), the radial paraboloid `p ↦ p.1 ^ 2`, and origin-degeneracy sharpness witnesses for `p.1 ≠ 0`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.27), *The space of embedded minimal surfaces of fixed genus in a 3-manifolds I; Estimates off the axis for disks*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.69), *The space of embedded minimal surfaces of fixed genus in a 3-manifolds II; Multi-valued graphs in disks*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.523), *The space of embedded minimal surfaces of fixed genus in a 3-manifold III; Planar domains*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.573), *The space of embedded minimal surfaces of fixed genus in a 3-manifold IV; Locally simply connected*


### Polar Covering of the Punctured Plane

`PaperLib.Geometry.MinimalSurface.PolarCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/PolarCover.lean) · 118 public theorems · 9 definitions · 716 lines

Universal polar covering `𝒫 = (0, ∞) × ℝ` of the punctured horizontal plane `ℝ² \ {0}`, open planar annuli `A(r₁, r₂) = {x ∈ ℝ² | r₁ < ‖x‖ ∧ ‖x‖ < r₂}`, open and closed polar sector rectangles, and three-dimensional cylindrical graph lifts `polarGraphPoint` and `polarGraphImage`, bridged to `MinimalSurface.horizontalProj`, `MinimalSurface.heightCoord`, `MinimalSurface.horizontalIncl`, `MinimalSurface.heightReflection`, `MinimalSurface.cylindricalRadius`, and `TauCeti.graphImmersion`.

**Main declarations**

- `MinimalSurface.puncturedPlane`: punctured horizontal plane `{x : ℝ² | x ≠ 0}`, openness, norm characterization, and positive/negative witnesses.
- `MinimalSurface.planarAnnulus`: open planar annulus `{x : ℝ² | r₁ < ‖x‖ ∧ ‖x‖ < r₂}`, bridge to `Metric.ball 0 r₂ \ Metric.closedBall 0 r₁`, monotonicity, radial scaling, exact nonemptiness/emptiness characterizations, and witnesses.
- `MinimalSurface.polarCover`: universal polar cover `{p : ℝ × ℝ | 0 < p.1}`, openness, angular translation invariance, and witnesses.
- `MinimalSurface.polarCoords`: polar parameterization `(ρ, θ) ↦ (ρ cos θ, ρ sin θ) ∈ ℝ²`, norms, inner product, deck-transformation periodicity, exact positive-radius fiber characterization `polarCoords_eq_iff`, surjectivity angle lift `exists_angle_polarCoords`, and sharpness witnesses at zero and negative radii.
- `MinimalSurface.polarMap`: uncurried covering map `p ↦ polarCoords p.1 p.2`, mapping properties (`polarMap_mapsTo_puncturedPlane`, `polarMap_surjOn_puncturedPlane`, `image_polarMap_polarCover`, `polarMap_mapsTo_annulus`, `image_polarMap_radialStrip`), continuity, and smoothness `C^n`.
- `MinimalSurface.polarDomain`, `MinimalSurface.polarClosedDomain`: open and compact polar sector rectangles `(r₁, r₂) × (θ₁, θ₂)` and `[r₁, r₂] × [θ₁, θ₂]`, inclusion into `polarCover`, injectivity of `polarMap` on sectors of angular width `≤ 2π`, and witnesses.
- `MinimalSurface.polarGraphPoint`, `MinimalSurface.polarGraphImage`: 3D cylindrical lift `(ρ cos θ, ρ sin θ, u (ρ, θ))` and its image over a polar domain, bridged to `horizontalProj`, `heightCoord`, `horizontalIncl`, `heightReflection`, `cylindricalRadius`, `TauCeti.graphImmersion`, regularity (`ContinuousOn`, `Continuous`, `ContDiffOn`, `ContDiff`), and compactness of lifted images.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.27), *The space of embedded minimal surfaces of fixed genus in a 3-manifolds I; Estimates off the axis for disks*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.573), *The space of embedded minimal surfaces of fixed genus in a 3-manifold IV; Locally simply connected*


### Polar Rescaling Invariance for Multi-Valued Minimal Graphs

`PaperLib.Geometry.MinimalSurface.PolarScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/PolarScaling.lean) · 63 public theorems · 3 definitions · 556 lines

Flags: 2 formalization caveats

Homothety rescaling `rescalePolar μ u (ρ, θ) = μ * u (μ⁻¹ * ρ, θ)` and domain rescaling `rescalePolarDomain μ S = {(ρ, θ) | (μ⁻¹ * ρ, θ) ∈ S}` for multi-valued minimal graphs over the universal polar cover `polarCover = (0, ∞) × ℝ`.

**Main declarations**

- `rescalePolar`, `rescalePolarDomain`: polar homothety and domain rescaling with algebraic, composition/inverse, openness, `polarCover` invariance, and `polarDomain` / `polarClosedDomain` / `polarNValuedDomain` scaling APIs.
- Regularity & derivative scaling: `continuousOn_rescalePolar`, `contDiffOn_rescalePolar`, `polarRho_rescalePolar`, `polarTheta_rescalePolar`, `polarGradSq_rescalePolar`, `polarRhoRho_rescalePolar`, `polarRhoTheta_rescalePolar`, `polarThetaTheta_rescalePolar`, and `polarMinimalGraphOp_rescalePolar`.
- Geometry & PDE invariance: `sheetSeparation_rescalePolar`, `polarGraphPoint_rescalePolar`, `polarGraphImage_rescalePolar`, `HasDisjointSheetsOn.rescalePolar`, `IsPolarMinimalGraphOn.rescalePolar`, `MultiValuedMinimalGraph.rescalePolar`, `EmbeddedMultiValuedMinimalGraph.rescalePolar`, and their `_iff` equivalences.
- Witnesses & sharpness: `rescalePolar_helicoidPolar`, positive active witnesses, zero-scale (`μ ≠ 0`) and negative-scale (`0 < μ`) sharpness counterexamples.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.27), *The space of embedded minimal surfaces of fixed genus in a 3-manifolds I; Estimates off the axis for disks*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.523), *The space of embedded minimal surfaces of fixed genus in a 3-manifold III; Planar domains*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.573), *The space of embedded minimal surfaces of fixed genus in a 3-manifold IV; Locally simply connected*


### Divergence-Form Minimal Graph Equation, Area Calibration, and Logarithmic Cutoffs

`PaperLib.Geometry.MinimalSurface.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Stability.lean) · 77 public theorems · 3 definitions · 758 lines

Flags: 1 formalization caveat

Foundational analytic pillars for minimal graphs, calibrations, stability, and annular capacity estimates in arbitrary dimension, specialized to planar domains in `ℝ²`:

1. **Normalized horizontal graph flux (`graphFlux`) and divergence-form minimal graph PDE**: `X(u)(x) = (∇ u(x)) / √(1 + ‖∇ u(x)‖²)` assembled from `TauCeti.graphFluxCoord`, its strict unit-ball norm bound `‖X(u)(x)‖² = ‖∇ u(x)‖² / (1 + ‖∇ u(x)‖²) < 1`, the exact 2D divergence identity `∂_x (X₀(u)) + ∂_y (X₁(u)) = ℳ(u) / W³` derived via `TauCeti.graphMeanCurvature_eq_sum_fderiv_graphFluxCoord` and `graphMeanCurvature_eq_minimalGraphOp_div`, and `isMinimalGraphOn_iff_div_graphFlux_eq_zero`.
2. **Dimension-independent area density (`areaDensity`) and strict calibration inequality**: `A(p) = √(1 + ‖p‖²)` on any real seminormed additive group, bridged to `TauCeti.graphAreaElement`; smoothness, Fréchet derivative, gradient, quantitative coercivity lower bound `‖q - p‖² / (2 A(p)² A(q)) ≤ A(q) - A(p) - ⟪A(p)⁻¹ • p, q - p⟫_ℝ`, pointwise strict calibration inequality (`= 0 ↔ q = p`), and `n`-dimensional / 2D graphical corollaries.
3. **Logarithmic annular capacity cutoffs (`logCutoff`)**: radial cutoff `η_{r₀, R} : E → ℝ` equal to `1` for `‖x‖ ≤ r₀`, `log(R / ‖x‖) / log(R / r₀)` on `Metric.ball (0 : E) R \ Metric.closedBall 0 r₀`, and `0` for `R ≤ ‖x‖`, with bounds, scaling invariance, radial antitonicity, continuity, compact support (`[ProperSpace E]`), `C^n` smoothness, exact Fréchet derivative, gradient `-(‖x‖² log(R / r₀))⁻¹ • x`, gradient norm `(‖x‖ log(R / r₀))⁻¹`, and 2D specializations on `planarAnnulus`.

**Main declarations**

- `MinimalSurface.graphFlux`: flux vector field `X(u)(x) ∈ ℝⁿ` with norm bounds, affine flux, 2D divergence identities (`div_graphFlux_eq_of_contDiffAt`, `div_graphFlux_eq`, `div_graphFlux_eq_rpow`), and `isMinimalGraphOn_iff_div_graphFlux_eq_zero`.
- `MinimalSurface.areaDensity`: nonparametric area density `√(1 + ‖p‖²)`, regularity, derivatives, `areaDensity_calibration_lower_bound`, `areaDensity_calibration`, `graphAreaElement_calibration`, and `graphAreaElement_calibration_fin2`.
- `MinimalSurface.logCutoff`: radial logarithmic cutoff `η_{r₀, R}`, clamped representation `logCutoff_eq_clamped`, bounds, continuity, `hasCompactSupport_logCutoff`, `contDiffOn_logCutoff`, `hasFDerivAt_logCutoff`, `fderiv_logCutoff`, `gradient_logCutoff`, `norm_gradient_logCutoff`, and `planarAnnulus` API including `graphGradSq_logCutoff`.
- Witnesses: `witness_div_graphFlux_zero`, `witness_div_graphFlux_affine`, `witness_div_graphFlux_paraboloid`, `witness_areaDensity_calibration_strict`, `witness_areaDensity_calibration_eq`, `witness_logCutoff_values`, `witness_logCutoff_gradient`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Fischer-Colbrie & Schoen 1980](https://doi.org/10.1002/cpa.3160330206), *The structure of complete stable minimal surfaces in 3-manifolds of non-negative scalar curvature*; [Colding & Minicozzi 2004](https://doi.org/10.4007/annals.2004.160.573), *The space of embedded minimal surfaces of fixed genus in a 3-manifold IV; Locally simply connected*


### Ambient Second Fundamental Form, Mean Curvature, and Closed Minimal Submanifolds

`PaperLib.Geometry.MinimalSurface.SubmanifoldMeanCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/SubmanifoldMeanCurvature.lean) · 33 public theorems · 5 definitions · 912 lines

Theory (under standard Lean axioms) of the diagonal ambient second fundamental form and ambient mean curvature vector for smooth maps and isometric immersions between finite-dimensional Riemannian manifolds, built on `TauCeti.Manifold.maximalGeodesic` and `CovariantDerivative.acceleration` for the ambient Levi-Civita connection.

**Main declarations**

- `immersionSecondFundamentalFormDiag`, `immersionMeanCurvature` and their `_def`, orthogonality, zero, and constant map API lemmas.
- `immersionSecondFundamentalFormDiag_comp_isometry`, `immersionMeanCurvature_comp_isometry`, `immersionSecondFundamentalFormDiag_eq_zero_of_reflection`, `immersionMeanCurvature_eq_zero_of_reflection`, `immersionSecondFundamentalFormDiag_eq_zero_of_reflection_codim_one`, `immersionMeanCurvature_eq_zero_of_reflection_codim_one`.
- `immersionSecondFundamentalFormDiag_euclidean`, `not_forall_immersionMeanCurvature_eq_zero_euclidean`.
- `IsClosedMinimalSubmanifold`, `IsClosedConnectedMinimalSubmanifold` with `_iff`, `_of_isIsometricEmbedding`, `.isClosedMinimalSubmanifold`, `.isCompact`, `.isClosed`, `.nonempty`, `.isConnected`, `.image_isometry`, and `not_isClosedMinimalSubmanifold_euclidean`.
- `equatorSet`, `isClosedConnectedMinimalSubmanifold_equatorSet`, `not_isClosedMinimalSubmanifold_sphere_euclideanSpace`, `exists_immersionMeanCurvature_ne_zero_sphere_euclideanSpace`.

**Sources**: [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Jost 2017](https://doi.org/10.1007/978-3-319-61860-9), *Riemannian Geometry and Geometric Analysis*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*


### Almgren–Pitts–Marques–Neves Volume Spectrum, Bumpiness, Weyl Law, and Equidistribution

`PaperLib.Geometry.MinimalSurface.VolumeSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/VolumeSpectrum.lean) · 53 public theorems · 22 definitions · 1,499 lines

Flags: **2 megatheorems** (stated, not proved) · 5 results depend on megatheorems

Whitney $C^\infty$ metric topology, smooth two-sidedness, White's bumpiness (for both embedded and smoothly immersed closed minimal hypersurfaces, including finite and orientable double covers), Morse index, Euclidean-normalized Riemannian Hausdorff measure ($\mathcal{H}^d_g = (\omega_d / 2^d)\,\mu_H[d]$), mod-$2$ flat boundary cycles (`TauCeti.essentialBoundary`), sweepout $p$-widths on `Set M`, strict volume and $p$-width monotonicity, base-case witnesses, sharpness counterexamples, equidistribution-to-density bridge, and canonical Weyl law and equidistribution megatheorems with `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `liokumovich_marques_neves_weyl_law` — Liokumovich–Marques–Neves Weyl Law for the Volume Spectrum [Liokumovich, Marques & Neves 2018]
- `marques_neves_song_equidistribution` — Marques–Neves–Song Equidistribution of Minimal Hypersurfaces for Generic Metrics [Marques, Neves & Song 2019]

**Main definitions**

- Whitney $C^\infty$ topology & two-sidedness: `coordMetricRepr`, `IsCInfOpenMetricSet`, `IsCInfDenseMetricSet`, `IsCInfGenericMetricSet`, `IsTwoSidedHypersurface`.
- Area, bumpiness, Morse index & widths: `immersionVolume`, `riemannianHausdorffMeasure`, `riemannianArea`, `IsBumpyRiemannianMetric`, `minimalHypersurfaceMorseIndex`, `riemannianBall`, `essentialFrontier`, `IsModTwoFlatCycle`, `modTwoFlatDist`, `cubicalSubcomplex`, `simplexEdge`, `IsAdmissibleSweepoutAt`, `IsAdmissibleSweepout`, `almgrenPittsWidth`, `HasVolumeSpectrumWeylLawAt`, `volumeSpectrumWeylConstant`.

**Main results**

- Topology & monotonicity (standard Lean axioms): `IsCInfOpenMetricSet.inter`, `isCInfOpenMetricSet_iff_isOpen_chartCInfty`, `isCInfDenseMetricSet_iff_dense_chartCInfty`, `riemannianHausdorffMeasure_natCast`, `riemannianTotalVolume_lt_of_metric_le_of_ne`, `almgrenPittsWidth_mono_of_metric_le`, `dense_minimal_hypersurfaces_of_equidistributed`.
- Base-case witnesses & sharpness (standard Lean axioms): `isTwoSidedHypersurface_equator`, `not_isTwoSidedHypersurface_univ_real`, `riemannianTotalVolume_sphere_lt_rescale_two`, `not_isBumpyRiemannianMetric_real`, `not_isCInfDenseMetricSet_empty_euclidean`, `not_isCInfGenericMetricSet_empty_euclidean`, `not_isCInfOpenMetricSet_singleton_euclidean`.
- Atomic published `megatheorem`s: `liokumovich_marques_neves_weyl_law`, `marques_neves_song_equidistribution`.
- `@[megatheorem_corollary]` consequences: `volumeSpectrumWeylConstant_spec`, `irie_marques_neves_generic_density`, `liokumovich_marques_neves_weyl_and_equidistribution`, `generic_dense_and_equidistributed_minimal_hypersurfaces`, `spectral_metric_rigidity_of_almgrenPittsWidth`.

**Sources**: [Pitts 1981](https://doi.org/10.1515/9781400856459), *Existence and Regularity of Minimal Surfaces on Riemannian Manifolds. (MN-27)*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Liokumovich, Marques & Neves 2018](https://doi.org/10.4007/annals.2018.187.3.7), *Weyl law for the volume spectrum*; [Marques, Neves & Song 2019](https://doi.org/10.1007/s00222-018-00850-5), *Equidistribution of minimal hypersurfaces for generic metrics*; [White 2017](https://doi.org/10.1353/ajm.2017.0029), *On the bumpy metrics theorem for minimal submanifolds*; [Irie, Marques & Neves 2018](https://doi.org/10.4007/annals.2018.187.3.8), *Density of minimal hypersurfaces for generic metrics*; [Zhou 2020](https://doi.org/10.4007/annals.2020.192.3.3), *On the Multiplicity One Conjecture in min-max theory*; [Song 2023](https://doi.org/10.4007/annals.2023.197.3.1), *Existence of infinitely many minimal hypersurfaces in closed manifolds*


### Ambient Weierstrass Curvature Tensor and Gaussian Curvature

`PaperLib.Geometry.MinimalSurface.Weierstrass.Curvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Weierstrass/Curvature.lean) · 14 public theorems · 2 definitions · 320 lines

Flags: 2 formalization caveats

Branch-free dyadic ambient surface curvature tensor `weierstrassCurvatureMatrix` (representing $\nabla_{\mathrm{S}} \boldsymbol{\nu}$) and Gaussian curvature `weierstrassGaussCurvature` for Weierstrass minimal immersions:

1. **Ambient curvature tensor and Gaussian curvature**: `weierstrassCurvatureMatrix` and `weierstrassGaussCurvature`, with strict negativity `weierstrassGaussCurvature_neg` whenever `F w ≠ 0`.
2. **Symmetry and Weingarten action**: `isSymm_weierstrassCurvatureMatrix`, normal annihilation `weierstrassCurvatureMatrix_mulVec_normal`, action on `(e_u, e_v)`, and Weingarten derivative identities `weierstrassCurvatureMatrix_mulVec_tangentU` and `weierstrassCurvatureMatrix_mulVec_tangentV`.
3. **Trace, tangential determinant, Frobenius norm, and polar forms**: `trace_weierstrassCurvatureMatrix` ($2H = 0$), `tangentialDet_weierstrassCurvatureMatrix` ($K = \det_{\mathrm{tan}} \nabla_{\mathrm{S}}\boldsymbol{\nu}$), `frobeniusNormSq_weierstrassCurvatureMatrix` ($|\nabla_{\mathrm{S}}\boldsymbol{\nu}|^2 = -2 K$), and polar specializations for $F(w) = e^{\Phi + i\chi}$.

**Main declarations**

- `WeierstrassMinimalSurface.weierstrassCurvatureMatrix`, `WeierstrassMinimalSurface.weierstrassGaussCurvature`, `WeierstrassMinimalSurface.weierstrassGaussCurvature_neg`.
- `WeierstrassMinimalSurface.isSymm_weierstrassCurvatureMatrix`, `WeierstrassMinimalSurface.weierstrassCurvatureMatrix_mulVec_normal`, `WeierstrassMinimalSurface.weierstrassCurvatureMatrix_mulVec_tangentU`, `WeierstrassMinimalSurface.weierstrassCurvatureMatrix_mulVec_tangentV`.
- `WeierstrassMinimalSurface.trace_weierstrassCurvatureMatrix`, `WeierstrassMinimalSurface.tangentialDet_weierstrassCurvatureMatrix`, `WeierstrassMinimalSurface.frobeniusNormSq_weierstrassCurvatureMatrix`, `WeierstrassMinimalSurface.weierstrassCurvatureMatrix_eq_of_exp`, `WeierstrassMinimalSurface.weierstrassGaussCurvature_eq_of_exp`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hoffman & Osserman 1980](https://doi.org/10.1090/memo/0236), *The geometry of the generalized Gauss map*; [Fischer-Colbrie & Schoen 1980](https://doi.org/10.1002/cpa.3160330206), *The structure of complete stable minimal surfaces in 3-manifolds of non-negative scalar curvature*


### Euclidean--Complex Bridge, Ambient Frame, Dyadic Outer Products, and Tangent Projectors

`PaperLib.Geometry.MinimalSurface.Weierstrass.Frame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Weierstrass/Frame.lean) · 65 public theorems · 6 definitions · 372 lines

Foundational Euclidean ambient-space linear algebra for minimal surface theory in $\mathbb{R}^3$ and parameter plane identifications with $\mathbb{C}$:

1. **Euclidean--complex isometric bridge**: `complexEquivEuclidean2` (`ℂ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 2)`) with coordinate, basis, and inner-product identities.
2. **Standard orthonormal ambient frame**: `(e1, e2, e3)` in `EuclideanSpace ℝ (Fin 3)`, orthonormality (`orthonormal_e1_e2_e3`), oriented cross products (`cross_e1_e2`, etc.), and basis expansion identities.
3. **Dyadic outer products and orthogonal tangent projectors**: `dyad`, `tangentProjector`, transpose, matrix-vector action, composition, trace, idempotency, and Frobenius norm `frobeniusNormSq_tangentProjector`.

**Main declarations**

- `WeierstrassMinimalSurface.complexEquivEuclidean2`, `WeierstrassMinimalSurface.inner_complexEquivEuclidean2`.
- `WeierstrassMinimalSurface.e1`, `WeierstrassMinimalSurface.e2`, `WeierstrassMinimalSurface.e3`, `WeierstrassMinimalSurface.orthonormal_e1_e2_e3`.
- `WeierstrassMinimalSurface.dyad`, `WeierstrassMinimalSurface.dyad_mulVec`, `WeierstrassMinimalSurface.dyad_mul_dyad`, `WeierstrassMinimalSurface.trace_dyad`.
- `WeierstrassMinimalSurface.tangentProjector`, `WeierstrassMinimalSurface.tangentProjector_mulVec`, `WeierstrassMinimalSurface.tangentProjector_mul_self`, `WeierstrassMinimalSurface.trace_tangentProjector`, `WeierstrassMinimalSurface.sum_sq_eq_trace_mul_self`, `WeierstrassMinimalSurface.frobeniusNormSq_tangentProjector`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hoffman & Osserman 1980](https://doi.org/10.1090/memo/0236), *The geometry of the generalized Gauss map*; [Meeks & Rosenberg 2005](https://doi.org/10.4007/annals.2005.161.727), *The uniqueness of the helicoid*


### Orthonormal Moving Frame and Stereographic Gauss Map

`PaperLib.Geometry.MinimalSurface.Weierstrass.GaussMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Weierstrass/GaussMap.lean) · 46 public theorems · 4 definitions · 664 lines

Flags: 2 formalization caveats

Normalizations of the Weierstrass tangent vectors into an orthonormal Darboux--Gauss frame together with the stereographic Gauss normal map and its differential calculus:

1. **Orthonormal moving frame**: `weierstrassFrameU`, `weierstrassFrameV`, and `weierstrassNormal`, right-handed cross-product identities (`e_u × e_v = ν`, `ν × e_u = e_v`, `ν × e_v = -e_u`), orthonormality (`orthonormal_weierstrassFrame`), and dyadic decomposition `dyad_weierstrassFrame_add_eq_tangentProjector`.
2. **Stereographic Gauss map geometry**: `weierstrassNormal_ne_e3`, `weierstrassNormal_injective`, and `range_weierstrassNormal` (`Metric.sphere 0 1 \ {e3}`).
3. **Smoothness and conformal differential pullback**: `contDiff_weierstrassNormal`, `differentiable_weierstrassNormal`, `fderiv_weierstrassNormal_apply`, `inner_fderiv_weierstrassNormal`, `norm_fderiv_weierstrassNormal`, and coordinate normal derivatives `fderiv_weierstrassNormal_one`, `fderiv_weierstrassNormal_I` (with polar forms).

**Main declarations**

- `WeierstrassMinimalSurface.weierstrassFrameU`, `WeierstrassMinimalSurface.weierstrassFrameV`, `WeierstrassMinimalSurface.weierstrassNormal`, `WeierstrassMinimalSurface.norm_weierstrassNormal`, `WeierstrassMinimalSurface.cross_weierstrassTangentU_weierstrassTangentV`, `WeierstrassMinimalSurface.cross_weierstrassFrameU_weierstrassFrameV`, `WeierstrassMinimalSurface.orthonormal_weierstrassFrame`, `WeierstrassMinimalSurface.dyad_weierstrassFrame_add_eq_tangentProjector`.
- `WeierstrassMinimalSurface.weierstrassNormal_injective`, `WeierstrassMinimalSurface.range_weierstrassNormal`, `WeierstrassMinimalSurface.contDiff_weierstrassNormal`, `WeierstrassMinimalSurface.differentiable_weierstrassNormal`, `WeierstrassMinimalSurface.inner_fderiv_weierstrassNormal`, `WeierstrassMinimalSurface.norm_fderiv_weierstrassNormal`, `WeierstrassMinimalSurface.fderiv_weierstrassNormal_one`, `WeierstrassMinimalSurface.fderiv_weierstrassNormal_I`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hoffman & Osserman 1980](https://doi.org/10.1090/memo/0236), *The geometry of the generalized Gauss map*; [Fischer-Colbrie & Schoen 1980](https://doi.org/10.1002/cpa.3160330206), *The structure of complete stable minimal surfaces in 3-manifolds of non-negative scalar curvature*


### Weierstrass Minimal Immersions and Canonical Surfaces

`PaperLib.Geometry.MinimalSurface.Weierstrass.Immersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Weierstrass/Immersion.lean) · 22 public theorems · 6 definitions · 652 lines

Formalization of Weierstrass minimal immersions on open planar domains `Ω ⊆ ℂ`, bridges to `ParametricSurface` and `TauCeti.IsMinimalAt`, and canonical surface examples, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Weierstrass immersions and antiderivative constructor**: `IsWeierstrassImmersionOn`, `isWeierstrassImmersionOn_iff`, `weierstrassOfAntideriv`, and `isWeierstrassImmersionOn_weierstrassOfAntideriv`.
2. **Bridges to `ParametricSurface` and `TauCeti`**: `ContDiffOn ℝ ∞` smoothness, `IsConformalAt`, `firstFundForm`, `normalCross`, `unitNormal`, Cauchy--Riemann `IsHarmonicAt`, `TauCeti.IsMinimalAt`, vanishing scalar `meanCurvature`, and exact `ParametricSurface.gaussCurvature` bridge.
3. **Canonical Weierstrass minimal surfaces**: Enneper's surface (`enneperImmersion`), Bour's index-$3$ surface (`bourThreeImmersion`), and Bour's index-$1$ surface (`bourOneImmersion`).

**Main definitions**

- `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn`: predicate asserting that a parametrized surface `r : ℝ² → ℝ³` has coordinate tangents matching `weierstrassTangentU F` and `weierstrassTangentV F` on an open set `Ω ⊆ ℂ` for a nonvanishing holomorphic function `F`.
- `PaperLib.WeierstrassMinimalSurface.weierstrassOfAntideriv`: surface parametrization `p ↦ Re (G (p₀ + i p₁))` built from a holomorphic primitive `G : ℂ → Fin 3 → ℂ`.
- `PaperLib.WeierstrassMinimalSurface.enneperImmersion`: Enneper's minimal surface (`F = 1`).
- `PaperLib.WeierstrassMinimalSurface.bourThreeImmersion`: Bour's minimal surface of index `m = 3` (`F(w) = w` on `ℂ \ {0}`).
- `PaperLib.WeierstrassMinimalSurface.bourOneImmersion`: Bour's minimal surface of index `m = 1` (`F(w) = w⁻¹` on `Complex.slitPlane`).

**Main results**

- `PaperLib.WeierstrassMinimalSurface.isWeierstrassImmersionOn_weierstrassOfAntideriv`: any holomorphic antiderivative `G` of `weierstrassPhi F` on an open set `Ω` with `F ≠ 0` yields a Weierstrass minimal immersion (recovering holomorphicity of `F` on `Ω`).
- `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn.isConformalAt`, `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn.firstFundForm_eq`, `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn.normalCross_eq`, `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn.normalCross_ne_zero`, `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn.unitNormal_eq`: conformality, isothermal first fundamental form, regularity, and Gauss map bridge.
- `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn.contDiffOn`, `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn.isHarmonicAt`, `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn.isMinimalAt`, `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn.meanCurvature_eq_zero`, `PaperLib.WeierstrassMinimalSurface.IsWeierstrassImmersionOn.gaussCurvature_eq`: smoothness, harmonicity, minimality (`TauCeti.IsMinimalAt`), vanishing mean curvature, and Gaussian curvature formula.
- `PaperLib.WeierstrassMinimalSurface.isWeierstrassImmersionOn_enneper`, `PaperLib.WeierstrassMinimalSurface.isWeierstrassImmersionOn_bourThree`, `PaperLib.WeierstrassMinimalSurface.isWeierstrassImmersionOn_bourOne`: verification of the Enneper and Bour canonical surfaces.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hoffman & Osserman 1980](https://doi.org/10.1090/memo/0236), *The geometry of the generalized Gauss map*; [Meeks & Rosenberg 2005](https://doi.org/10.4007/annals.2005.161.727), *The uniqueness of the helicoid*


### Spherical Conformal Isometries and Area-Preserving Möbius Transformations

`PaperLib.Geometry.MinimalSurface.Weierstrass.Mobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Weierstrass/Mobius.lean) · 36 public theorems · 5 definitions · 586 lines

Flags: 2 formalization caveats

Spherical conformal isometry equation, general and $\mathrm{SU}(2)$ fractional linear transformations, and algebraic classification of area-preserving Möbius transformations:

1. **Spherical conformal isometry equation (`IsSphericalIsometryOn`)**: conformal factor identity `‖deriv h w‖ = (1 + ‖h w‖²) / (1 + ‖w‖²)`, derivative positivity and nonvanishing, monotonicity, identity, and composition closure under `Set.MapsTo`.
2. **General and $\mathrm{SU}(2)$ spherical Möbius transformations (`mobiusMap`, `su2Mobius`)**: explicit complex derivatives, norm formulas, Pythagorean numerator identity `‖cw + star a‖² + ‖aw - star c‖² = (‖a‖² + ‖c‖²)(1 + ‖w‖²)`, spherical isometry verification away from poles, radial normalization to `‖a'‖² + ‖c'‖² = 1`, group composition and inversion, and basepoint-centering maps `su2CenterFromZero` and `su2CenterToZero`.
3. **Classification of area-preserving Möbius transformations**: for `ad - bc = 1`, any Möbius transformation satisfying `IsSphericalIsometryOn` on a nonempty open pole-free set satisfies `d = star a`, `b = -star c`, and `‖a‖² + ‖c‖² = 1`; general unnormalized corollary for `ad - bc ≠ 0`.

**Main declarations**

- `WeierstrassMinimalSurface.IsSphericalIsometryOn`, `WeierstrassMinimalSurface.isSphericalIsometryOn_iff`, `WeierstrassMinimalSurface.IsSphericalIsometryOn.deriv_pos`, `WeierstrassMinimalSurface.IsSphericalIsometryOn.deriv_ne_zero`, `WeierstrassMinimalSurface.IsSphericalIsometryOn.mono`, `WeierstrassMinimalSurface.isSphericalIsometryOn_id`, `WeierstrassMinimalSurface.IsSphericalIsometryOn.comp`.
- `WeierstrassMinimalSurface.mobiusMap`, `WeierstrassMinimalSurface.hasDerivAt_mobiusMap`, `WeierstrassMinimalSurface.deriv_mobiusMap`, `WeierstrassMinimalSurface.differentiableOn_mobiusMap`.
- `WeierstrassMinimalSurface.su2Mobius`, `WeierstrassMinimalSurface.su2Mobius_eq_mobiusMap`, `WeierstrassMinimalSurface.hasDerivAt_su2Mobius`, `WeierstrassMinimalSurface.deriv_su2Mobius`, `WeierstrassMinimalSurface.norm_deriv_su2Mobius`, `WeierstrassMinimalSurface.norm_su2_denom_sq_add_num_sq`, `WeierstrassMinimalSurface.one_add_norm_su2Mobius_sq`, `WeierstrassMinimalSurface.isSphericalIsometryOn_su2Mobius`, `WeierstrassMinimalSurface.exists_normalized_su2Mobius`, `WeierstrassMinimalSurface.su2Mobius_comp`, `WeierstrassMinimalSurface.su2Mobius_inv_left`, `WeierstrassMinimalSurface.su2CenterFromZero`, `WeierstrassMinimalSurface.su2CenterToZero`.
- `WeierstrassMinimalSurface.eq_su2_of_normalized_mobius_sphericalIsometry`, `WeierstrassMinimalSurface.eq_su2_of_normalized_mobius_sphericalIsometry_compl`, `WeierstrassMinimalSurface.exists_su2Mobius_of_mobius_sphericalIsometry`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Hertrich-Jeromin 2003](https://doi.org/10.1017/cbo9780511546693), *Introduction to Möbius Differential Geometry*; [Hoffman & Osserman 1980](https://doi.org/10.1090/memo/0236), *The geometry of the generalized Gauss map*; [Wang 1998](https://doi.org/10.1007/s002290050080), *Moebius geometry of submanifolds in Sn*


### Local-to-Global Spherical Conformal Rigidity and Spinor Equivariance

`PaperLib.Geometry.MinimalSurface.Weierstrass.Rigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Weierstrass/Rigidity.lean) · 14 public theorems · 1 definitions · 725 lines

Local-to-global rigidity of spherical conformal isometries on preconnected open planar domains, the $\mathrm{SU}(2) \to \mathrm{SO}(3)$ spinor rotation matrix intertwining inverse stereographic projection and the Weierstrass isotropic vector, and benchmark witnesses:

1. **Local-to-global rigidity on preconnected open domains**: power-series order-of-contact proof at the origin (`eventuallyEq_id_of_sphericalIsometry_zero`) and analytic continuation (`isSphericalIsometryOn_iff_exists_su2Mobius`) characterizing all solutions on any preconnected open set `Ω ⊆ ℂ`.
2. **$\mathrm{SU}(2) \to \mathrm{SO}(3)$ spinor rotation matrix and equivariance (`su2RotationMatrix`)**: orthogonality scaling `Rᵀ * R = R * Rᵀ = (‖a‖² + ‖c‖²)² • 1`, determinant `det R = (‖a‖² + ‖c‖²)³`, membership in `Matrix.specialOrthogonalGroup (Fin 3) ℝ` when `‖a‖² + ‖c‖² = 1`, equivariance of inverse stereographic projection, and quadratic spinor transformation of the Weierstrass isotropic vector `ψ(w) = ((1/2)(1 - w²), (i/2)(1 + w²), w)`.
3. **Canonical positive and negative benchmark witnesses**: Cayley rotation (`a = 1, c = -1` on `{1}ᶜ`) versus Euclidean dilation `w ↦ 2 * w` and squaring `w ↦ w ^ 2` on `ℂ`.

**Main declarations**

- `WeierstrassMinimalSurface.eventuallyEq_id_of_sphericalIsometry_zero`, `WeierstrassMinimalSurface.isSphericalIsometryOn_iff_exists_su2Mobius`.
- `WeierstrassMinimalSurface.su2RotationMatrix`, `WeierstrassMinimalSurface.su2RotationMatrix_transpose_mul_self`, `WeierstrassMinimalSurface.su2RotationMatrix_mul_transpose_self`, `WeierstrassMinimalSurface.su2RotationMatrix_det`, `WeierstrassMinimalSurface.su2RotationMatrix_mem_specialOrthogonalGroup`, `WeierstrassMinimalSurface.su2RotationMatrix_mulVec_stereo`, `WeierstrassMinimalSurface.su2RotationMatrix_weierstrassQuad`.
- `WeierstrassMinimalSurface.isSphericalIsometryOn_cayley`, `WeierstrassMinimalSurface.not_isSphericalIsometryOn_mul_two`, `WeierstrassMinimalSurface.not_isSphericalIsometryOn_sq`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Hertrich-Jeromin 2003](https://doi.org/10.1017/cbo9780511546693), *Introduction to Möbius Differential Geometry*; [Hoffman & Osserman 1980](https://doi.org/10.1090/memo/0236), *The geometry of the generalized Gauss map*; [Wang 1998](https://doi.org/10.1007/s002290050080), *Moebius geometry of submanifolds in Sn*


### Weierstrass Null Integrand, Coordinate Tangents, and Isothermal Conformality

`PaperLib.Geometry.MinimalSurface.Weierstrass.Tangents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/Weierstrass/Tangents.lean) · 29 public theorems · 5 definitions · 339 lines

Local complex-analytic construction of the Weierstrass--Enneper coordinate tangent vectors from a holomorphic generator $F : \mathbb{C} \to \mathbb{C}$:

1. **Isotropic curve and null integrand**: `weierstrassPsi` and `weierstrassPhi`, complex isotropy (`sum_weierstrassPsi_sq = 0`, `sum_weierstrassPhi_sq = 0`), and Hermitian norm identities (`sum_norm_weierstrassPsi_sq`, `sum_norm_weierstrassPhi_sq`).
2. **Coordinate tangents and conformal factor**: `weierstrassTangentU`, `weierstrassTangentV`, and `weierstrassMetricFactor`, Cartesian and polar trigonometric expansions (`weierstrassTangentU_eq_of_exp`, `weierstrassTangentV_eq_of_exp`), and isothermal conformality (`norm_weierstrassTangentU`, `norm_weierstrassTangentV`, `inner_weierstrassTangentU_weierstrassTangentV`).

**Main declarations**

- `WeierstrassMinimalSurface.weierstrassPsi`, `WeierstrassMinimalSurface.weierstrassPhi`, `WeierstrassMinimalSurface.sum_weierstrassPsi_sq`, `WeierstrassMinimalSurface.sum_weierstrassPhi_sq`, `WeierstrassMinimalSurface.sum_norm_weierstrassPsi_sq`, `WeierstrassMinimalSurface.sum_norm_weierstrassPhi_sq`.
- `WeierstrassMinimalSurface.weierstrassTangentU`, `WeierstrassMinimalSurface.weierstrassTangentV`, `WeierstrassMinimalSurface.weierstrassMetricFactor`, `WeierstrassMinimalSurface.weierstrassTangentU_eq_of_exp`, `WeierstrassMinimalSurface.weierstrassTangentV_eq_of_exp`, `WeierstrassMinimalSurface.norm_weierstrassTangentU`, `WeierstrassMinimalSurface.norm_weierstrassTangentV`, `WeierstrassMinimalSurface.inner_weierstrassTangentU_weierstrassTangentV`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hoffman & Osserman 1980](https://doi.org/10.1090/memo/0236), *The geometry of the generalized Gauss map*; [Meeks & Rosenberg 2005](https://doi.org/10.4007/annals.2005.161.727), *The uniqueness of the helicoid*


### Weierstrass--Enneper Representation in Euclidean Four-Space

`PaperLib.Geometry.MinimalSurface.WeierstrassFourSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/WeierstrassFourSpace.lean) · 31 public theorems · 11 definitions · 705 lines

Foundational complex-analytic and extrinsic differential-geometric theory of conformal minimal immersions $\mathbb{R}^2 \to \mathbb{R}^4$ (`EuclideanSpace ℝ (Fin 2) → EuclideanSpace ℝ (Fin 4)`), bridging holomorphic null curves in $\mathbb{C}^4$ directly to `TauCeti.meanCurvatureVector` and `TauCeti.IsMinimalAt`:

1. **Conformal harmonic immersions in arbitrary codimension (`MinimalSurface.IsConformalAt2D`, `MinimalSurface.IsHarmonicAt2D`, `MinimalSurface.isMinimalAt_of_isConformalAt2D_isHarmonicAt2D`)**: coordinate conformality and harmonicity for planar parametrizations `X : ℝ² → E` into any real inner product space `E`, showing that `D X(p)` is injective whenever `∂₀X(p) ≠ 0` and that any `C²` regular conformal harmonic parametrization is minimal (`TauCeti.IsMinimalAt X p`).
2. **Kawakami--Watanabe and Toda--Güler Weierstrass--Enneper 1-forms (`MinimalSurface.kawakamiWatanabeForm`, `MinimalSurface.weierstrassFourForm`)**: explicit holomorphic 1-form coefficients in `ℂ⁴`, built-in isotropy / nullity `∑ k, Φ k ^ 2 = 0`, Hermitian norm-squared identity `∑ k, ‖Φ k‖ ^ 2 = (1 / 2) * ‖f‖ ^ 2 * (1 + 2 * ‖g‖ ^ 2 + 2 * ‖h‖ ^ 2 + ‖g ^ 2 + h ^ 2‖ ^ 2)`, and nonvanishing equivalence `weierstrassFourForm f g h ≠ 0 ↔ f ≠ 0`.
3. **Real-part minimal immersions and local primitives (`MinimalSurface.complexCurveRealPart`, `MinimalSurface.isMinimalAt_weierstrassFour`, `MinimalSurface.exists_weierstrassFourPrimitive_ball`)**: Cauchy--Riemann tangent formulas `∂₀X(p) - i ∂₁X(p) = Φ(ω)`, automatic conformality and harmonicity of real parts of holomorphic null curves, minimality at every point where `f(ω) ≠ 0`, and existence of holomorphic primitives on open disks via Morera's theorem.
4. **Integral-free Toda--Güler seed representation (`MinimalSurface.todaGulerSeedCurve`)**: holomorphic null curve generated from a single holomorphic seed `Φ` and complex parameter `λ`, differentiation to `weierstrassFourForm (Φ''' ω) ω (λ * ω)`, minimality away from `{Φ''' = 0}`, algebraic recovery of `Φ` when `1 + λ ^ 2 ≠ 0`, and planar `ℝ³` reduction at `λ = 0`.

**Main declarations**

- `MinimalSurface.IsConformalAt2D`, `MinimalSurface.IsHarmonicAt2D`, `MinimalSurface.injective_fderiv_of_isConformalAt2D`, `MinimalSurface.isMinimalAt_of_isConformalAt2D_isHarmonicAt2D`.
- `MinimalSurface.kawakamiWatanabeForm`, `MinimalSurface.kawakamiWatanabeForm_null`, `MinimalSurface.weierstrassFourForm`, `MinimalSurface.weierstrassFourForm_null`, `MinimalSurface.weierstrassFourForm_norm_sq`, `MinimalSurface.weierstrassFourForm_eq_zero_iff`.
- `MinimalSurface.r2ToComplex`, `MinimalSurface.complexCurveRealPart`, `MinimalSurface.paramTangent2D_complexCurveRealPart`, `MinimalSurface.isConformalAt2D_complexCurveRealPart_of_null`, `MinimalSurface.contDiffAt_and_isHarmonicAt2D_complexCurveRealPart`, `MinimalSurface.isMinimalAt_weierstrassFour`, `MinimalSurface.exists_weierstrassFourPrimitive_ball`.
- `MinimalSurface.todaGulerSeedCurve`, `MinimalSurface.hasDerivAt_todaGulerSeedCurve`, `MinimalSurface.isMinimalAt_todaGulerSeedCurve`, `MinimalSurface.todaGulerSeed_recovery`, `MinimalSurface.todaGulerSeedCurve_zero_three`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hoffman & Osserman 1980](https://doi.org/10.1090/memo/0236), *The geometry of the generalized Gauss map*; [Fischer-Colbrie & Schoen 1980](https://doi.org/10.1002/cpa.3160330206), *The structure of complete stable minimal surfaces in 3-manifolds of non-negative scalar curvature*


### Closing Parameters for Abresch's Family of Wente Tori

`PaperLib.Geometry.MinimalSurface.WenteParameters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/WenteParameters.lean) · 1 public theorems · 12 definitions · 714 lines

Establishes the existence of doubly-periodic closing parameters `(A₀, ν, k, m)` for Abresch's planar curvature-line family of constant-mean-curvature tori in `ℝ³` (Abresch 1987, *J. Reine Angew. Math.* 374, 169–192; Wente 1986, *Pacific J. Math.* 121, 193–243):

1. Solves the scalar `x`-periodicity equation `I_x(A₀) = 0` for `A₀ ∈ (0, 100)` via the intermediate value theorem on `[0, 100]`, using `I_x(0) > 0` and an elementary logarithmic lower bound showing `I_x(100) < 0`.
2. For `ν > 0` with `a(ν) = A₀ √ν`, shows that the quarter-period rotation angle `Δφ(ν)` is strictly positive, continuous on `(0, ∞)`, and satisfies `Δφ(ν) → 0` as `ν → 0⁺`, hence takes a rational multiple `2π k / m` (`k, m ≥ 1`) at some `ν > 0`.

**Main declarations**

- `PaperLib.MinimalSurface.exists_wente_closing_params`: existence of closing parameters `(A₀, ν, k, m)` with vanishing `2π`-integral for the `ζ₀` profile and rational `2π`-integral `2π k / m` for the azimuthal rotation angle `φ`.

**Sources**: [Abresch 1987](https://doi.org/10.1515/crll.1987.374.169), *Constant mean curvature tori in terms of elliptic functions*; [Wente 1986](https://doi.org/10.2140/pjm.1986.121.193), *Counterexample to a conjecture of H. Hopf*


### Abresch's Explicit Angle-Coordinate Parametrization of Wente's CMC Torus

`PaperLib.Geometry.MinimalSurface.WenteParametrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/MinimalSurface/WenteParametrization.lean) · 1 public theorems · 34 definitions · 1,368 lines

Given closing parameters `(A₀, ν, k, m)` from `PaperLib.MinimalSurface.exists_wente_closing_params`, constructs the doubly-periodic `C^2` angle-coordinate immersion `(Xr, Nr) : ℝ × ℝ → ℝ³ × ℝ³` following Abresch's planar curvature-line family of Wente constant-mean-curvature tori (Abresch 1987, *J. Reine Angew. Math.* 374, 169–192; Wente 1986, *Pacific J. Math.* 121, 193–243):

1. Defines the 1D building blocks `wf, wrx, wlx, wfp, wZeta0` and `wg, wry, wly, wgp, wrho, wPhi` and establishes their algebraic identities, strict positivity bounds, `C^2` regularity, and exact 1D derivatives.
2. Constructs the surface immersion `wX`, moving orthonormal frame `(wE1, wE2, wN)`, and principal curvatures `(wK1, wK2)` satisfying `wK1 + wK2 = 1` and the exact Weingarten identities `∂_θ wN = wK1 • ∂_θ wX` and `∂_ψ wN = wK2 • ∂_ψ wX`.
3. Proves `(2π, 2π)` periodicity of the rescaled maps `(θ, σ) ↦ (wX(θ, mσ), wN(θ, mσ))` and refutes sphericity of the image using the planar curvature line `σ = 0` tangent to `x₀ = -1`.

**Main declarations**

- `PaperLib.MinimalSurface.exists_wente_planar_parametrization`: existence of a doubly-periodic `C^2` angle-coordinate parametrization `(Xr, Nr)` with orthonormal moving frame `(E1r, E2r, Nr)`, Weingarten principal curvatures summing to `1`, and non-spherical image in `ℝ³`.

**Sources**: [Abresch 1987](https://doi.org/10.1515/crll.1987.374.169), *Constant mean curvature tori in terms of elliptic functions*; [Wente 1986](https://doi.org/10.2140/pjm.1986.121.193), *Counterexample to a conjecture of H. Hopf*


