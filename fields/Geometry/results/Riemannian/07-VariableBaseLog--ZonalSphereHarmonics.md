# Riemannian — VariableBaseLog – ZonalSphereHarmonics

Area `PaperLib.Geometry.Riemannian` of DeepMind's PaperLib: 613 modules, 16,135 public theorems, 3,518 definitions. This file is part 7 of 7 (38 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `VariableBaseLog` | 20 | Variable-Base Exponential Diffeomorphism, Semicontinuity, and Log Regularity |
| `VarifoldBallBound` | 9 | Small-Ball Mass Lower Bounds for Stationary Integral Varifolds |
| `VectorFieldEnergy` | 29 | Vector-Field Dirichlet Energy Functional, Equivariant Criticality, and Gradient Lower Bounds |
| `VectorTransportRetraction` | 7 | Vector Transports and Induced Retractions on Tangent Bundles |
| `VolumeGrowth` | 15 | Controlled Ball-Volume Bounds and Riemannian Product Distances |
| `WangConjecture` | 33 | Wang and Guo–Wang Conjectures for Harmonic Functions with Nonlinear Neumann Boundary Condition |
| `WarpedBallCalculus` | 34 | Conformal Weight, Radial Derivative, and GHW Calculus on Smooth Warped Balls |
| `WarpedBallCurvature` | 22 | Curvature, Boundary Second Fundamental Form, and Boundary Sphere Isometry of Warped Balls |
| `WarpedClosedBall` | 76 | Smooth Warped-Product Riemannian Metrics on the Closed Ball |
| `WarpedIntervalSphere` | 24 | Warped-Product Riemannian Manifolds `[a, b] ×_f S^m` |
| `WarpedLaplacian` | 32 | Horizontal Laplacian, Spectral Curvature Identities, and Slice Volume Scaling on Warped Products |
| `WarpedReconstruction` | 14 | Local Warped-Product Reconstruction from a Unit Umbilic Foliation |
| `WarpedSlice/CantorBump` | 81 | Smooth Positive Periodic Cantor-Complement Bump Function |
| `WarpedSlice/SliceArea` | 10 | Slice Area Scaling, Monotonicity, and Sinusoidal Witnesses for Warped Fiber Slices |
| `WarpedSlice/SliceMinimal` | 33 | Extrinsic Geometry and Minimality of Fiber Slices in Warped Products |
| `WarpedSphereDiameter` | 25 | Intrinsic Distance Bounds, Slice Volumes, and Boundary Convexity on `[a, b] ×_f S^m` |
| `WarpedSurface` | 25 | Flat Circles and Two-Dimensional Warped Cylindrical Surfaces |
| `WeightedBishopGromov/SmoothCutoff` | 1 | Smooth Lipschitz Cutoff Functions on Geodesic Balls |
| `WeightedBishopGromov/VolumeComparison` | 17 | Weighted Bishop–Gromov Volume Comparison |
| `WeightedDistanceBarrier` | 6 | Calabi Smooth Distance Barriers under Bakry–Émery Ricci Lower Bounds |
| `WeightedPoincare` | 12 | Local Weighted `(1, 1)`-Poincaré Inequality on Geodesic Balls |
| `WeightedSantaloStability` | 16 | Weighted Santaló Stability Estimates and Unconditional Sign-Definite Uniqueness |
| `WeightedSobolevCompactness` | 14 | Compact Weighted Sobolev Embeddings on Riemannian Manifolds and Euclidean Space |
| `WeightedSplitting` | 4 | Weighted Riemannian Measure Splitting |
| `WeightedStiefel` | 144 | The Generalized $S$-Weighted Stiefel Manifold and Grassmannian Quotient |
| `WeightedStiefelExp` | 53 | Intrinsic Bases, Geodesic Exponentials, and Retractions on $\mathrm{St}_S$ and $\mathrm{Gr}_S$ |
| `WeylEigenvalueBounds` | 1 | Two-Sided Weyl Eigenvalue Bounds on Compact Riemannian Manifolds |
| `WeylRayleighUpper` | 4 | Spectral Rayleigh Inequalities and Upper Weyl Eigenvalue Bound on Compact Manifolds |
| `WeylSchouten` | 3 | The Weyl–Schouten Theorem on Smooth Manifolds |
| `Yamabe` | 27 | The Yamabe Theorem and Conformal Scalar Curvature Obstructions |
| `Yamabe/AubinSobolev` | 10 | Aubin's Almost-Sharp Sobolev Inequality and Subcritical Compactness |
| `Yamabe/EllipticBootstrap` | 2 | Elliptic Bootstrap and Positivity for Subcritical and Critical Conformal Equations |
| `Yamabe/SchauderBootstrap` | 5 | Euclidean `C¹` Regularity and Inductive Divergence-Form Schauder Bootstrap |
| `Yamabe/SubcriticalCompactness` | 4 | Trudinger–Aubin Subcritical Compactness and Aubin's Yamabe Theorem |
| `Yamabe/SubcriticalMinimizers` | 20 | Trudinger–Aubin Subcritical Yamabe Minimizers |
| `YamabeConformal` | 30 | The Conformal Yamabe Invariant, Trichotomy, and Orbifold Riemannian Metrics |
| `YanoIntegral` | 41 | Affine Killing Vector Fields and Yano's Integral Formula |
| `ZonalSphereHarmonics` | 25 | Volume-Normalized Ricci Flow, Gradient Lie Derivatives, and Zonal Harmonics on $S^3$ |

### Variable-Base Exponential Diffeomorphism, Semicontinuity, and Log Regularity

`PaperLib.Geometry.Riemannian.VariableBaseLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/VariableBaseLog.lean) · 20 public theorems · 1 definitions · 935 lines

This module develops the variable-base theory of normal neighborhoods, the pointwise injectivity radius `TauCeti.Manifold.injectivityRadiusAt`, and the canonical Riemannian ball logarithm `RiemannianGeometry.riemannianBallLog`:

1. **Variable-base local diffeomorphism**: on any smooth boundaryless finite-dimensional Hausdorff Riemannian manifold `M`, the tangent-bundle exponential map `(x, v) ↦ (x, exp_x v)` is a `C^∞` local diffeomorphism at every `(p, v₀)` with `v₀ ∈ injectivityBall I M p` (`RiemannianGeometry.isLocalDiffeomorphAt_prodMk_proj_riemannianExp`).
2. **Compact-neighborhood open-set injectivity**: a continuous map into a Hausdorff space that is injective on a compact set `K` and locally injective and continuous around every point of `K` is injective on an open neighborhood of `K` (`RiemannianGeometry.exists_isOpen_superset_injOn_of_isCompact`).
3. **Openness of normal-ball radii and lower semicontinuity**: on a complete boundaryless smooth Riemannian manifold, whenever `ENNReal.ofReal r < injectivityRadiusAt I M p` (`0 < r`), there exist `s₁ > r` and an open neighborhood `U` of `p` on which `Metric.ball 0 s₁` is a normal domain and `ENNReal.ofReal s₁ ≤ injectivityRadiusAt I M x` (`RiemannianGeometry.exists_mem_nhds_forall_isNormalDomain_ball_of_lt`). Consequently, `TauCeti.Manifold.injectivityRadiusAt` is lower semicontinuous (`RiemannianGeometry.lowerSemicontinuous_injectivityRadiusAt`).
4. **Joint smoothness and continuity of the variable-base logarithm**: on product neighborhoods `U ×ˢ Metric.ball p r` (`RiemannianGeometry.exists_isOpen_nhds_contMDiffOn_riemannianBallLog`) and at every `(p, q)` with `q ∈ Metric.eball p (injectivityRadiusAt I M p)`, the map `(x, y) ↦ ⟨x, riemannianBallLog I M x y⟩` into `TangentBundle I M` is `C^∞` smooth and jointly continuous (`RiemannianGeometry.contMDiffAt_riemannianBallLog_prod`, `RiemannianGeometry.continuousAt_riemannianBallLog_prod`), as are its coordinate representations in any smooth local orthonormal frame or normal orthonormal frame (`RiemannianGeometry.contMDiffAt_normalOrthonormalFrame_riemannianBallLog_prod`, `RiemannianGeometry.continuousAt_normalOrthonormalFrame_riemannianBallLog_prod`).
5. **Almost-everywhere convergence and Karcher optimality limits**: if a finite measure `P` is supported `P`-a.e. in `Metric.ball p r` (`ENNReal.ofReal r < injectivityRadiusAt I M p`) and `u k → p`, then `P`-a.e. `x` eventually lies in `Metric.eball (u k) (injectivityRadiusAt I M (u k))` with converging orthonormal-frame logarithm coordinates, and vanishing Karcher gradients `∫ x, riemannianBallLog I M (u k) x ∂P = 0` pass to the limit `∫ x, riemannianBallLog I M p x ∂P = 0` (`RiemannianGeometry.integral_riemannianBallLog_eq_zero_of_tendsto`).

**Main declarations**

- `RiemannianGeometry.isLocalDiffeomorphAt_prodMk_proj_riemannianExp`
- `RiemannianGeometry.exists_isOpen_superset_injOn_of_isCompact`
- `RiemannianGeometry.exists_mem_nhds_forall_isNormalDomain_ball_of_lt`
- `RiemannianGeometry.lowerSemicontinuous_injectivityRadiusAt`
- `RiemannianGeometry.ball_subset_eball_injectivityRadiusAt_of_le`
- `RiemannianGeometry.exists_isOpen_nhds_contMDiffOn_riemannianBallLog`
- `RiemannianGeometry.contMDiffAt_riemannianBallLog_prod`
- `RiemannianGeometry.continuousAt_riemannianBallLog_prod`
- `TauCeti.Manifold.IsNormalDomain.normalOrthonormalBasis`
- `TauCeti.Manifold.IsNormalDomain.normalOrthonormalBasis_apply`
- `TauCeti.Manifold.IsNormalDomain.normalOrthonormalBasis_repr_apply`
- `TauCeti.Manifold.IsNormalDomain.normalOrthonormalBasis_self`
- `TauCeti.Manifold.IsNormalDomain.isLocalFrameOn_normalOrthonormalBasis`
- `RiemannianGeometry.contMDiffAt_orthonormalBasis_riemannianBallLog_prod`
- `RiemannianGeometry.continuousAt_orthonormalBasis_riemannianBallLog_prod`
- `RiemannianGeometry.contMDiffAt_normalOrthonormalFrame_riemannianBallLog_prod`
- `RiemannianGeometry.continuousAt_normalOrthonormalFrame_riemannianBallLog_prod`
- `RiemannianGeometry.ae_eventually_mem_eball_and_tendsto_orthonormalBasis_riemannianBallLog`
- `RiemannianGeometry.ae_eventually_mem_eball_and_tendsto_normalOrthonormalFrame_riemannianBallLog`
- `RiemannianGeometry.integral_riemannianBallLog_eq_zero_of_tendsto`
- `RiemannianGeometry.integral_riemannianBallLog_eq_zero_of_isLocalMin_dist_sq_tendsto`

**Sources**: [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Karcher 1977](https://doi.org/10.1002/cpa.3160300502), *Riemannian center of mass and mollifier smoothing*


### Small-Ball Mass Lower Bounds for Stationary Integral Varifolds

`PaperLib.Geometry.Riemannian.VarifoldBallBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/VarifoldBallBound.lean) · 9 public theorems · 1 definitions · 1,351 lines

This module proves local normal-ball and uniform homogeneous / symmetric-space small-ball mass lower bounds for stationary integral `k`-varifolds on smooth Riemannian manifolds, together with Cartan's transitivity theorem for the Riemannian isometry group of any connected globally symmetric Riemannian manifold.

**Main declarations**

- `TauCeti.Manifold.stationaryVarifold_normalBall_mass_lower_bound`: explicit positive mass lower bound `‖S‖(B(x, r)) ≥ e^{-k b r₁² / 4} (r₁ / √2)^k ω_k` on any normal ball `B(x, r₀)` with radial sectional curvature bounded above by `b > 0` at a regular point `x` of a stationary integral `k`-varifold `S`.
- `TauCeti.Manifold.HasGeodesicSymmetries`, `TauCeti.Manifold.HasGeodesicSymmetries.isPretransitive_isom`: Cartan's transitivity theorem — on a connected Riemannian manifold admitting geodesic symmetries, `Isom I M` acts transitively on `M`.
- `TauCeti.Manifold.exists_stationaryVarifold_ball_lower_bound_of_isPretransitive`, `TauCeti.Manifold.exists_stationaryVarifold_ball_lower_bound_of_hasGeodesicSymmetries`, `TauCeti.Manifold.exists_stationaryVarifold_ball_lower_bound_of_rankOneHyperbolicType`: uniform positive lower bound `δ(r) > 0` for `‖S‖(B(x, r))` across all stationary integral `k`-varifolds `S` and regular points `x` on homogeneous, globally symmetric, or canonical rank-one symmetric spaces.
- `TauCeti.Manifold.euclideanSubspace_ball_lower_bound_witness`: concrete evaluation on `1`-planes in `ℝ²`.

**Sources**: [Allard 1972](https://doi.org/10.2307/1970868), *On the First Variation of a Varifold*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*


### Vector-Field Dirichlet Energy Functional, Equivariant Criticality, and Gradient Lower Bounds

`PaperLib.Geometry.Riemannian.VectorFieldEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/VectorFieldEnergy.lean) · 29 public theorems · 9 definitions · 1,061 lines

Flags: 1 formalization caveat

This module develops the Riemannian theory of the vector-field Dirichlet energy functional $$F(X) := \frac{\int_M \|\nabla X\|_{\mathrm{HS}}^2 \, dV_g}{\int_M \|X\|^2 \, dV_g}$$ on smooth Riemannian manifolds $(M, g)$:

1. **Dirichlet energy, $L^2$ norm, and Rayleigh quotient $F(X)$**: Defines `vectorFieldDirichletEnergy`, `vectorFieldL2NormSq`, and `vectorFieldEnergy` via the basis-independent Hilbert–Schmidt norm `tensorSqNorm` of the Levi-Civita covariant derivative $\nabla X$, together with scaling invariance, nonnegativity, and positivity on compact manifolds.
2. **Hilbert–Schmidt inner product, isometry invariance, and equivariant criticality**: Defines `tensorInner`, `vectorFieldDirichletInner`, `vectorFieldL2Inner`, `IsInvariantVectorField`, `IsVectorFieldEnergyCritical`, and `IsVectorFieldEnergyCriticalOnInvariant`, proves isometry invariance of the Dirichlet and $L^2$ pairings under `TauCeti.Isom I M`, and establishes Palais's symmetric criticality principle `isVectorFieldEnergyCritical_of_isInvariant` for finite isometric group actions.
3. **Bochner gradient energy inequality and equality rigidity**: Proves that for any nonzero smooth gradient field $V = \mathrm{grad}\, h$ on a compact boundaryless Riemannian $n$-manifold ($n \ge 2$), $$F(\mathrm{grad}\, h) \ge \frac{1}{(n - 1) \int_M \|\mathrm{grad}\, h\|^2 \, dV_g} \int_M \mathrm{Ric}_M(\mathrm{grad}\, h, \mathrm{grad}\, h) \, dV_g,$$ and characterizes equality under $\mathrm{Ric}_M \ge (n - 1) k g$ by the pointwise identities $(\Delta h)^2 = n |\mathrm{Hess}\, h|_{\mathrm{HS}}^2$ and $\mathrm{Ric}_M(\mathrm{grad}\, h, \mathrm{grad}\, h) = (n - 1) k \|\mathrm{grad}\, h\|^2$.

**Main declarations**

- `Riemannian.vectorFieldDirichletEnergy`, `Riemannian.vectorFieldL2NormSq`, `Riemannian.vectorFieldEnergy`
- `Riemannian.tensorInner`, `Riemannian.vectorFieldDirichletInner`, `Riemannian.vectorFieldL2Inner`
- `Riemannian.IsInvariantVectorField`, `Riemannian.IsVectorFieldEnergyCritical`, `Riemannian.IsVectorFieldEnergyCriticalOnInvariant`, `Riemannian.vectorFieldDirichletInner_mpullback`, `Riemannian.vectorFieldL2Inner_mpullback`, `Riemannian.isVectorFieldEnergyCritical_of_isInvariant`
- `Riemannian.vectorFieldEnergy_mgradient_ge`, `Riemannian.laplaceBeltrami_sq_eq_of_vectorFieldEnergy_mgradient_eq`

**Sources**: [Eells & Sampson 1964](https://doi.org/10.2307/2373037), *Harmonic Mappings of Riemannian Manifolds*; [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*


### Vector Transports and Induced Retractions on Tangent Bundles

`PaperLib.Geometry.Riemannian.VectorTransportRetraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/VectorTransportRetraction.lean) · 7 public theorems · 7 definitions · 1,152 lines

This module formalizes vector transports associated with a retraction `R : TM → M`, initial covariant stationarity `(D_t 𝒯_{x, tη}(v))|_{t=0} = 0`, and the induced candidate retraction `ℛ_{(x, v)}(ξ) = (R_x(ξ^hor), 𝒯_{x, ξ^hor}(v + ξ^ver))` on `T(TM)`.

**Main definitions and results**

- `RiemannianGeometry.IsVectorTransport`, `RiemannianGeometry.IsInitiallyParallelTransport`, and `RiemannianGeometry.tangentBundleRetraction`: `C^n` vector transports associated with `R`, initial covariant stationarity `(D_t 𝒯_{x, tη}(v))|_{t=0} = 0`, and the induced map `ℛ_{(x, v)}(ξ) = (R_x(ξ^hor), 𝒯_{x, ξ^hor}(v + ξ^ver))` on `T(TM)`.
- `RiemannianGeometry.horizontalProj_mfderiv_tangentBundleRetraction_zero` and `RiemannianGeometry.connectionConnector_mfderiv_tangentBundleRetraction_zero`: horizontal and vertical components of `(dℛ_z)_{0_z}(ξ)`.
- `RiemannianGeometry.isManifoldRetraction_tangentBundleRetraction_iff`: for a `C^n` retraction `R`, a `C^n` vector transport `𝒯`, and a locally `C^n` connection `∇`, `ℛ` is a `C^n` retraction on `TM` if and only if `𝒯` is initially parallel, accompanied by a sharpness counterexample on `ℝ` (`RiemannianGeometry.tangentBundleRetraction_scaling_counterexample`).

**Sources**: [Absil, Mahony & Sepulchre 2008](https://doi.org/10.1515/9781400830244), *Optimization Algorithms on Matrix Manifolds*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*


### Controlled Ball-Volume Bounds and Riemannian Product Distances

`PaperLib.Geometry.Riemannian.VolumeGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/VolumeGrowth.lean) · 15 public theorems · 1 definitions · 507 lines

This module proves under standard Lean axioms uniform two-sided ball-volume bounds on homogeneous metric measure spaces and Riemannian manifolds, stability under products and equivalent product metrics, and the comparison between the Riemannian product distance on `M × N` and the factor Riemannian distances.

**Main results**

- `PaperLib.Riemannian.measure_ball_eq_of_isometry_measurePreserving`, `PaperLib.Riemannian.uniform_ball_measure_bounds_of_isPretransitive`, `PaperLib.Riemannian.uniform_ball_measure_bounds_of_compact`, `PaperLib.Riemannian.riemannianVolume_ball_eq_of_isPretransitive_isom`, `PaperLib.Riemannian.uniform_ball_riemannianVolume_bounds_of_homogeneous`, `PaperLib.Riemannian.uniform_ball_riemannianVolume_bounds_of_compact`, `PaperLib.Riemannian.uniform_ball_volume_bounds_euclideanSpace`, `PaperLib.Riemannian.uniform_ball_riemannianVolume_bounds_upperHalfSpace`, `PaperLib.Riemannian.uniform_ball_measure_bounds_prod_max`, `PaperLib.Riemannian.uniform_ball_measure_bounds_of_le_add_of_max_le`: uniform positive lower and finite upper bounds on `r`-ball measures for homogeneous spaces, compact spaces, and products.
- `PaperLib.Riemannian.riemannianEDist_prod_ge_fst`, `PaperLib.Riemannian.riemannianEDist_prod_ge_snd`, `PaperLib.Riemannian.riemannianEDist_prod_le_add`: two-sided comparison of the Riemannian product distance with the factor distances.
- `PaperLib.Riemannian.isRiemannianManifold_prod_ofRiemannianMetric`, `PaperLib.Riemannian.completeSpace_prod_ofRiemannianMetric`: induced Riemannian distance and completeness on products.

**Sources**: [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Jost 1998](https://doi.org/10.1007/978-3-662-22385-7), *Riemannian Geometry and Geometric Analysis*; [Li & Yau 1986](https://doi.org/10.1007/bf02399203), *On the parabolic kernel of the Schrödinger operator*; [Buser 1982](https://doi.org/10.24033/asens.1426), *A note on the isoperimetric constant*


### Wang and Guo–Wang Conjectures for Harmonic Functions with Nonlinear Neumann Boundary Condition

`PaperLib.Geometry.Riemannian.WangConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WangConjecture.lean) · 33 public theorems · 15 definitions · 1,394 lines

Flags: 1 formalization caveat · states conjecture(s)

Formalization under standard Lean axioms of the open conjectures of Wang (2021) and Guo–Wang (2020) for positive harmonic functions solving `∂u/∂ν + λ u = u^q` on compact Riemannian `(n + 1)`-manifolds with boundary (`2 ≤ n`), the Escobar–Wang model bubble on `FlatClosedBall n`, its umbilic-Hessian classification, and curvature/rigidity verification on `FlatClosedBall n`. Following `Mathlib`'s `RiemannHypothesis` pattern, open conjectures are `Prop` predicates.

**Main declarations**

- `PaperLib.Geometry.Riemannian.IsPositiveHarmonicNonlinearNeumann`, `PaperLib.Geometry.Riemannian.HasBoundarySecondFundamentalFormGE`, `PaperLib.Geometry.Riemannian.HasNonnegRicci`, `PaperLib.Geometry.Riemannian.isPositiveHarmonicNonlinearNeumann_const`, `PaperLib.Geometry.Riemannian.isConvexBoundary_of_hasBoundarySecondFundamentalFormGE`, `PaperLib.Geometry.Riemannian.scalarCurvature_nonneg_of_hasNonnegRicci`
- `PaperLib.Geometry.Riemannian.modelBallHarmonicBubble`, `PaperLib.Geometry.Riemannian.isPositiveHarmonicNonlinearNeumann_modelBallHarmonicBubble`, `PaperLib.Geometry.Riemannian.not_const_modelBallHarmonicBubble_of_ne_zero`
- `PaperLib.Geometry.Riemannian.flatClosedBall_classification_of_umbilic_hessian`, `PaperLib.Geometry.Riemannian.flatClosedBall_classification_critical_of_umbilic_hessian`
- `PaperLib.Geometry.Riemannian.WangConjectureAt`, `PaperLib.Geometry.Riemannian.WangConjecture`, `PaperLib.Geometry.Riemannian.GuoWangConjectureAt`, `PaperLib.Geometry.Riemannian.GuoWangConjecture`, `PaperLib.Geometry.Riemannian.hasNonnegRicci_flatClosedBall`, `PaperLib.Geometry.Riemannian.exists_not_hasNonnegRicci`, `PaperLib.Geometry.Riemannian.hasBoundarySecondFundamentalFormGE_one_flatClosedBall`, `PaperLib.Geometry.Riemannian.hasBoundarySecondFundamentalFormGE_flatClosedBall_iff`, `PaperLib.Geometry.Riemannian.guoWangConjectureAt_of_wangConjectureAt`, `PaperLib.Geometry.Riemannian.guoWangConjectureAt_of_wangConjecture`, `PaperLib.Geometry.Riemannian.guoWangConjecture_of_wangConjecture`

**Literature-linked results**

- *conjecture, close match* — States Wang's open classification conjecture for positive harmonic functions solving the nonlinear Neumann boundary condition du/dnu + lambda u = u^q on a fixed compact (n + 1)-manifold with Ric >= 0 and II >= 1. (1 declaration; Escobar 1992; Escobar 1992; Hebey 2000)
- *conjecture, close match* — States the universally quantified form of Wang's open nonlinear Neumann harmonic classification conjecture in dimension n + 1 >= 3. (1 declaration; Escobar 1992; Escobar 1992; Hebey 2000)
- *conjecture, close match* — States the open Guo–Wang conjecture on the Euclidean closed unit ball FlatClosedBall n for positive harmonic solutions of the nonlinear Neumann problem. (1 declaration; Guo, Hang & Wang 2021; Escobar 1992; Escobar 1992; Hebey 2000)
- *conjecture, close match* — States the global Guo–Wang conjecture across all dimensions n >= 2 on Euclidean closed unit balls. (1 declaration; Guo, Hang & Wang 2021; Escobar 1992; Escobar 1992; Hebey 2000)

**Sources**: [Escobar 1992](https://doi.org/10.2307/2946545), *Conformal Deformation of a Riemannian Metric to a Scalar Flat Metric with Constant Mean Curvature on the Boundary*; [Escobar 1992](https://doi.org/10.4310/jdg/1214447805), *The Yamabe problem on manifolds with boundary*; [Hebey 2000](https://doi.org/10.1090/cln/005), *Nonlinear Analysis on Manifolds: Sobolev Spaces and Inequalities*; [Guo, Hang & Wang 2021](https://doi.org/10.4310/mrl.2021.v28.n5.a6), *Liouville-type theorems on manifolds with nonnegative curvature and strictly convex boundary*; [Aubin 1982](https://doi.org/10.1007/978-1-4612-5734-9), *Nonlinear Analysis on Manifolds. Monge-Ampère Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Conformal Weight, Radial Derivative, and GHW Calculus on Smooth Warped Balls

`PaperLib.Geometry.Riemannian.WarpedBallCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedBallCalculus.lean) · 34 public theorems · 3 definitions · 1,041 lines

This module under standard Lean axioms develops the radial and conformal-weight calculus on the smooth radially warped closed balls `WarpedClosedBall n hρ` constructed in `PaperLib.Geometry.Riemannian.WarpedClosedBall`:

1. **Polar preimages, origin approximation, and radial differential operators away from `0`**: Constructs polar preimages under `warpedBallPolarMap`, nonzero sequences tending to `warpedClosedBallOrigin`, and transfers radial gradients, Hessians, and Laplace--Beltrami operators away from the pole.
2. **Global smooth radial derivative `σ(x) = ρ'(r(x))` and closed conformal weight `w(x) = ∫_{r(x)}^R ρ(t) dt`**: Expresses both functions through the smooth even-variable factor `hρ.phi` evaluated at `R² ‖x‖²` so that `warpedRadialDeriv` and `warpedConformalWeight` are `C^∞` everywhere on `WarpedClosedBall n hρ` (including `x = 0`). Proves `0 ≤ w`, `w ≤ (R - r) ρ(R)`, `w = 0 ↔ x ∈ ∂M`, global gradient formulas `∇w = -ρ(r) ∂_r` (`= -ρ(R) ν` on `∂M`) and `∇σ = ρ''(r) ∂_r`, global closed-conformal Hessian and Laplace--Beltrami identities `Hess w = -σ g` and `Δw = -(n + 1) σ` everywhere on `WarpedClosedBall n hρ`, and the global zero-boundary divergence identity for `(σ - ρ'(R)) • X`.
3. **Distance-to-boundary GHW weight `w̃(x) = (R - r) - (R - r)² / 2`**: Computes the exact boundary gradient and Hessian of `warpedGHWWeight` away from the origin and proves `Hess w̃(X, X) ≤ -‖X‖²` under `ρ'' ≤ 0` and `1 ≤ ρ'(R) / ρ(R)`.

**Main declarations**

- `TauCeti.Manifold.exists_warpedBallPolarMap_preimage`, `TauCeti.Manifold.exists_tendsto_origin_ne_zero`, `TauCeti.Manifold.contMDiffAt_warpedClosedBallRadius_of_ne_zero`.
- `TauCeti.Manifold.warpedRadialDeriv`, `TauCeti.Manifold.warpedConformalWeight`, `TauCeti.Manifold.contMDiff_warpedRadialDeriv`, `TauCeti.Manifold.contMDiff_warpedConformalWeight`, `TauCeti.Manifold.mgradient_warpedConformalWeight`, `TauCeti.Manifold.mgradient_warpedConformalWeight_boundary`, `TauCeti.Manifold.hessian_warpedConformalWeight`, `TauCeti.Manifold.laplaceBeltrami_warpedConformalWeight`, `TauCeti.Manifold.divergence_warpedRadialDeriv_sub_smul`, `TauCeti.Manifold.integral_inner_mgradient_warpedRadialDeriv_eq`.
- `TauCeti.Manifold.warpedGHWWeight`, `TauCeti.Manifold.hessian_warpedGHWWeight_of_ne_zero`, `TauCeti.Manifold.hessian_warpedGHWWeight_le_neg_norm_sq`.

**Sources**: [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Chavel 2006](https://doi.org/10.1017/cbo9780511616822), *Riemannian Geometry*


### Curvature, Boundary Second Fundamental Form, and Boundary Sphere Isometry of Warped Balls

`PaperLib.Geometry.Riemannian.WarpedBallCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedBallCurvature.lean) · 22 public theorems · 4 definitions · 1,175 lines

This module under standard Lean axioms establishes the interior curvature formulas and boundary Riemannian geometry of the smooth radially warped closed balls `WarpedClosedBall n hρ` built in `PaperLib.Geometry.Riemannian.WarpedClosedBall` and `PaperLib.Geometry.Riemannian.WarpedBallCalculus`:

1. **O'Neill Ricci and radial sectional curvature (`n ≥ 1`)**: Transfers the O'Neill Ricci quadratic form and radial sectional curvature from `WarpedIntervalSphere` via `isLocalRiemannianIsometry_warpedBallPolarMap` away from the origin, proves necessity (`Ric ≥ 0 → ρ'' ≤ 0` on `[0, R]`) and global sufficiency (extending across the origin `warpedClosedBallOrigin` by continuity of `ricciTensor`), verifies `Ric ≥ 0` for the non-Euclidean cubic warped-ball family `ρ(r) = r - c * r ^ 3`, and establishes `sectionalCurvature x ∂_r X = -ρ''(r) / ρ(r)` for nonzero `X ⊥ ∂_r`.
2. **Umbilic boundary second fundamental form**: Computes `boundarySecondFundamentalForm hx v w = (ρ'(R) / ρ(R)) ⟪v, w⟫` on tangential vectors via the global smooth normal extension `-(ρ(R))⁻¹ • ∇w`, characterizes `IsConvexBoundary` and `II ≥ 1` (`1 ≤ n`), computes the boundary trace `n * (ρ'(R) / ρ(R))`, and deduces the geometric GHW Hessian bound under `Ric ≥ 0` and `II ≥ 1`.
3. **Boundary Riemannian isometry `∂M ≃ S^n(ρ(R))`**: Constructs `warpedBoundarySphereDiffeomorph`, `warpedClosedBallBoundaryMetric` (via `ContMDiffRiemannianMetric.restrictBoundaryTangentSpace`), and `RiemannianIsometry` equivalences with `WithMetric (sphereRoundMetricOfRadius (ρ R) _)`, transferring boundary integrals, total boundary volume `ρ(R)^n |S^n|`, boundary gradient norms, and boundary Laplacians.

**Main declarations**

- `TauCeti.Manifold.ricciTensor_warpedClosedBall_self`, `TauCeti.Manifold.ricciTensor_warpedClosedBall_radial`, `TauCeti.Manifold.deriv_deriv_nonpos_of_ricciTensor_nonneg`, `TauCeti.Manifold.ricciTensor_warpedClosedBall_nonneg_of_conc`, `TauCeti.Manifold.ricciTensor_cubicWarpedBall_nonneg`, `TauCeti.Manifold.sectionalCurvature_warpedClosedBall_radial`, `TauCeti.Manifold.sectionalCurvature_warpedClosedBall_radial_nonneg`.
- `TauCeti.Manifold.boundarySecondFundamentalForm_warpedClosedBall_of_tangent`, `TauCeti.Manifold.boundarySecondFundamentalForm_warpedClosedBall`, `TauCeti.Manifold.sum_boundarySecondFundamentalForm_warpedClosedBall_orth`, `TauCeti.Manifold.isConvexBoundary_warpedClosedBall_iff`, `TauCeti.Manifold.boundarySecondFundamentalForm_warpedClosedBall_ge_one_iff`, `TauCeti.Manifold.hessian_warpedGHWWeight_le_neg_norm_sq_of_ricci_boundary`.
- `TauCeti.Manifold.warpedBoundarySphereDiffeomorph`, `TauCeti.Manifold.warpedClosedBallBoundaryMetric`, `TauCeti.Manifold.warpedBoundarySphereIsometry`, `TauCeti.Manifold.warpedBoundaryWithMetricSphereIsometry`, `TauCeti.Manifold.integral_boundary_warpedClosedBall_eq_sphere`, `TauCeti.Manifold.riemannianTotalVolume_boundary_warpedClosedBall_eq`, `TauCeti.Manifold.riemannianTotalVolume_boundary_warpedClosedBall_eq_roundSphereVolume`, `TauCeti.Manifold.norm_sq_mgradient_boundary_warpedClosedBall_eq`, `TauCeti.Manifold.laplaceBeltrami_boundary_warpedClosedBall_eq`.

**Sources**: [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*


### Smooth Warped-Product Riemannian Metrics on the Closed Ball

`PaperLib.Geometry.Riemannian.WarpedClosedBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedClosedBall.lean) · 76 public theorems · 13 definitions · 1,406 lines

Flags: 1 formalization caveat

This module under standard Lean axioms models smooth radially warped Riemannian balls `(M^{n+1}, g) = ([0, R] × S^n, dr² + ρ(r)² g_{S^n})` canonically on the compact manifold with boundary `Metric.closedBall (0 : EuclideanSpace ℝ (Fin (n + 1))) 1` (modeled on `𝓡∂ (n + 1)`), via `TauCeti.WithMetric`.

**Main declarations**

- `TauCeti.Manifold.IsSmoothWarpedBallProfile`: smoothness predicate `ρ(r) = r * φ(r²)` with `φ(0) = 1`, `φ > 0` on `[0, R²]`, flat and cubic profile witnesses, a non-smooth-origin counterexample (`ρ(r) = r²`), and concavity/boundary ODE comparison bounds.
- `TauCeti.Manifold.warpedClosedBallMetric`, `TauCeti.Manifold.WarpedClosedBall`: smooth metric across the pole `x = 0`, topological/nontriviality instances, `warpedClosedBallVal`, `warpedClosedBallOrigin`, `warpedClosedBallRadius`, `warpedClosedBallRadialUnit`, boundary and outward-normal characterizations, and the global `RiemannianIsometry` `warpedClosedBallFlatIsometry` with `FlatClosedBall n` when `R = 1` and `ρ(r) = r` on `[0, 1]`.
- `TauCeti.Manifold.warpedBallPolarMap`, `TauCeti.Manifold.isLocalRiemannianIsometry_warpedBallPolarMap`: polar local Riemannian isometry from `WarpedIntervalSphere` on `[a, R] × S^n` (`0 < a < R`).

**Sources**: [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*


### Warped-Product Riemannian Manifolds `[a, b] ×_f S^m`

`PaperLib.Geometry.Riemannian.WarpedIntervalSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedIntervalSphere.lean) · 24 public theorems · 2 definitions · 1,487 lines

This module under standard Lean axioms constructs the canonical smooth warped-product Riemannian manifold `[a, b] ×_f S^m` (`a < b`, `m : ℕ`, smooth strictly positive warping function `f : ℝ → ℝ`) on top of the flat compact interval `WithMetric (flatIccMetric a b)` and the round unit sphere `Metric.sphere (0 : EuclideanSpace ℝ (Fin (m + 1))) 1`, equipped with the metric `dt² + f(t)² g_{S^m}` via `Bundle.ContMDiffRiemannianMetric.warpedProdTangentSpace` and `TauCeti.WithMetric`.

**Main declarations**

- **Metric & instances**: `warpedIntervalSphereMetric`, `warpedIntervalSphereMetric_inner`, `isWarpedProduct_warpedIntervalSphere`, `warpedTangentEquiv`, `inner_warpedIntervalSphere_eq`, `norm_sq_warpedIntervalSphere_eq`, `connectedSpace_warpedIntervalSphere`.
- **O'Neill Ricci curvature**: `ricciTensor_warpedIntervalSphere_eq`, `ricciTensor_warpedIntervalSphere_horizontal`, `ricciTensor_warpedIntervalSphere_horizontal_vertical`, `ricciTensor_warpedIntervalSphere_vertical`, `ricciTensor_warpedIntervalSphere_self`, `ricciTensor_warpedIntervalSphere_ge`.
- **Radial operators, volume & Rayleigh bound**: `mgradient_radial_warpedIntervalSphere`, `norm_mgradient_radial`, `hessian_radial_warpedIntervalSphere`, `laplaceBeltrami_radial`, `pLaplaceBeltrami_radial`, `sphere_volume_pos`, `integral_radial_warpedIntervalSphere`, `volume_warpedIntervalSphere`, `firstNeumannPLaplaceEigenvalue_warpedIntervalSphere_le`.

**Sources**: [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*


### Horizontal Laplacian, Spectral Curvature Identities, and Slice Volume Scaling on Warped Products

`PaperLib.Geometry.Riemannian.WarpedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedLaplacian.lean) · 32 public theorems · 1 definitions · 794 lines

On a Riemannian warped product `(M × N, g_M + f^2 g_N)` (`TauCeti.Manifold.IsWarpedProduct`), this module develops:

1. Reciprocal gradient/Laplacian rules, scaling invariance of `u⁻¹ Δu` and `u⁻² ‖∇u‖²`, and the 1-dimensional Hessian identity `Hess f(u, v) = Δf · ⟪u, v⟫`.
2. Horizontal (base-pulled-back) gradient, Hessian, and Laplace–Beltrami formulas for `φ ∘ Prod.fst`, together with the reciprocal warping Laplacian `Δ(f⁻¹ ∘ Prod.fst)`.
3. Exact 1D-base horizontal Ricci, spectral Ricci, and spectral scalar curvature identities for `u = f⁻¹ ∘ Prod.fst`, plus the exact vertical spectral Ricci identity and `iff` equivalence bridging vertical spectral Ricci lower bounds to intrinsic fibre Ricci lower bounds (valid in arbitrary base dimension).
4. Constant conformal slice volume scaling on compact fibres (`TauCeti.WithMetric`).
5. Concrete non-vacuous horospherical hyperbolic witnesses on `ℝ ×_{exp} EuclideanSpace ℝ (Fin m)`.

**Main declarations**

- `TauCeti.Manifold.mgradient_inv`, `TauCeti.Manifold.laplaceBeltrami_inv`, `TauCeti.Manifold.inv_mul_laplaceBeltrami_smul`, `TauCeti.Manifold.inv_sq_mul_norm_sq_mgradient_smul`, `TauCeti.Manifold.hessian_eq_laplaceBeltrami_mul_inner_of_finrank_eq_one`, `TauCeti.Manifold.hessian_eq_laplaceBeltrami_of_finrank_eq_one`.
- `TauCeti.Manifold.IsWarpedProduct.mgradient_comp_fst`, `TauCeti.Manifold.IsWarpedProduct.inner_mgradient_comp_fst`, `TauCeti.Manifold.IsWarpedProduct.norm_sq_mgradient_comp_fst`, `TauCeti.Manifold.IsWarpedProduct.norm_mgradient_comp_fst`, `TauCeti.Manifold.IsWarpedProduct.inv_sq_mul_norm_sq_mgradient_inv_comp_fst`, `TauCeti.Manifold.IsWarpedProduct.hessian_comp_fst`, `TauCeti.Manifold.IsWarpedProduct.laplaceBeltrami_comp_fst`, `TauCeti.Manifold.IsWarpedProduct.laplaceBeltrami_inv_comp_fst`.
- `TauCeti.Manifold.IsWarpedProduct.ricciTensor_horizontal_bilinear_of_finrank_eq_one`, `TauCeti.Manifold.IsWarpedProduct.ricciTensor_horizontal_of_finrank_eq_one`, `TauCeti.Manifold.IsWarpedProduct.spectralRicci_inv_horizontal_of_finrank_eq_one`, `TauCeti.Manifold.IsWarpedProduct.spectralRicci_inv_horizontal_eq_mgradient_of_finrank_eq_one`, `TauCeti.Manifold.IsWarpedProduct.spectralScalar_inv_of_finrank_eq_one`, `TauCeti.Manifold.IsWarpedProduct.spectralScalar_inv_eq_mgradient_of_finrank_eq_one`, `TauCeti.Manifold.IsWarpedProduct.spectralRicci_smul_inv_vertical`, `TauCeti.Manifold.IsWarpedProduct.ricciTensor_vertical_lower_bound_iff_spectralRicci`, `TauCeti.Manifold.IsWarpedProduct.ricciTensor_vertical_lower_bound_of_spectralRicci`, `TauCeti.Manifold.IsWarpedProduct.ricciTensor_vertical_lower_bound_of_spectralRicci_forall`.
- `TauCeti.WithMetric.riemannianTotalVolume_rescale_const_sq`, `TauCeti.WithMetric.inv_pow_mul_riemannianTotalVolume_rescale_const_sq`, `TauCeti.WithMetric.integral_inv_pow_rescale_const_sq`.
- `TauCeti.Manifold.horosphericalWarpedMetric`, `TauCeti.Manifold.horosphericalWarpedMetric_def`, `TauCeti.Manifold.horosphericalWarpedMetric_inner`, `TauCeti.Manifold.isWarpedProduct_horosphericalWarpedMetric`, `TauCeti.Manifold.horospherical_exp_identities`, `TauCeti.Manifold.horospherical_exp_fin_three`.

**Sources**: [Cheeger & Colding 1996](https://doi.org/10.2307/2118589), *Lower Bounds on Ricci Curvature and the Almost Rigidity of Warped Products*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*


### Local Warped-Product Reconstruction from a Unit Umbilic Foliation

`PaperLib.Geometry.Riemannian.WarpedReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedReconstruction.lean) · 14 public theorems · 7 definitions · 1,474 lines

Pure standard Lean axioms formalization of the local warped-product reconstruction theorem for smooth Riemannian manifolds carrying a unit-length totally umbilic foliation whose mean curvature is constant along orthogonal leaves, together with a non-flat curved witness on the punctured Euclidean plane `ℝ² \ {0}`.

**Main declarations**

- `Manifold.isWarpedProduct_warpedProdTangentSpace`: installing `g₁.warpedProdTangentSpace f hf hf₀ g₂` on `M × N` makes it an `IsWarpedProduct I J N f`.
- `Manifold.exists_local_warpedProduct_of_unit_umbilic_foliation`: given a smooth unit vector field `E₁` on an open set `W₀ ⊆ M` satisfying `∇_u E₁ = κ (u - ⟪u, E₁⟫ E₁)` and `dκ(u) = 0` for `u ⊥ E₁`, constructs an open interval `J = (a, b)` containing `0`, a connected smooth `n`-dimensional Hausdorff Riemannian manifold `(N, gN)`, a smooth positive warping function `μ : J → ℝ` with `μ(0) = 1`, an open neighborhood `W ⊆ W₀` of `p₀`, and a smooth Riemannian isometry `Φ : J ×_μ N ≃ W` sending `∂_t` to `E₁` and satisfying `μ'(t) / μ(t) = κ(Φ(t, y))`.
- `Manifold.puncturedEuclideanPlane`, `Manifold.radialUnitField`, `Manifold.radialMeanCurvature`, `Manifold.exists_local_warpedProduct_puncturedPlane`: concrete non-flat witness on `ℝ² \ {0}` (`E₁(x) = ‖x‖⁻¹ • x`, `κ(x) = ‖x‖⁻¹`).

**Sources**: [Nölker 1996](https://doi.org/10.1016/0926-2245(96)00004-6), *Isometric immersions of warped products*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*


### Smooth Positive Periodic Cantor-Complement Bump Function

`PaperLib.Geometry.Riemannian.WarpedSlice.CantorBump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedSlice/CantorBump.lean) · 81 public theorems · 18 definitions · 1,352 lines

Smooth positive `1`-periodic Cantor-complement bump function on `ℝ` and `AddCircle (1 : ℝ)`, critical-point classification, sidewise non-monotonicity at non-isolated critical points, Riemannian gradient characterization on `WithMetric (TauCeti.Manifold.flatAddCircleMetric 1)`, and Brouwer homeomorphism between its non-isolated critical locus and `cantorSet` (proved under standard Lean axioms).

**Main definitions**

- `PaperLib.Geometry.Riemannian.IsStrictLocalMin`, `PaperLib.Geometry.Riemannian.unitExpBump`: strict local minimum and standard unit exponential bump.
- `PaperLib.Geometry.Riemannian.cantorBranchLeft`, `PaperLib.Geometry.Riemannian.cantorGapMidpoint`, `PaperLib.Geometry.Riemannian.cantorGapRadius`, `PaperLib.Geometry.Riemannian.cantorGapInterval`: middle-third open gap intervals of the ternary Cantor set.
- `PaperLib.Geometry.Riemannian.cantorGapWeight`, `PaperLib.Geometry.Riemannian.cantorUnitDefect`, `PaperLib.Geometry.Riemannian.cantorPeriodicDefect`, `PaperLib.Geometry.Riemannian.cantorPeriodicBump`: smooth defect and positive `1`-periodic Cantor-complement bump function on `ℝ`.
- `PaperLib.Geometry.Riemannian.cantorCircleBump`, `PaperLib.Geometry.Riemannian.cantorCircleNonIsolatedCrit`, `PaperLib.Geometry.Riemannian.cantorCircleNonIsolatedCritHomeomorphCantorSet`: descent to `AddCircle (1 : ℝ)`, non-isolated critical locus, and Cantor homeomorphism.

**Main results**

- `PaperLib.Geometry.Riemannian.preCantorSet_eq_iUnion_Icc`, `PaperLib.Geometry.Riemannian.Icc_sub_cantorSet_eq_iUnion_cantorGapInterval`, `PaperLib.Geometry.Riemannian.exists_cantorGapInterval_subset_Ioo_of_mem_cantorSet`: middle-third gap decomposition and accumulation on `cantorSet`.
- `PaperLib.Geometry.Riemannian.contDiff_cantorPeriodicBump`, `PaperLib.Geometry.Riemannian.periodic_cantorPeriodicBump`, `PaperLib.Geometry.Riemannian.cantorPeriodicBump_pos`: smoothness, `1`-periodicity, and strict positivity of `cantorPeriodicBump`.
- `PaperLib.Geometry.Riemannian.deriv_cantorPeriodicBump_eq_zero_iff`, `PaperLib.Geometry.Riemannian.cantorPeriodicBump_crit_classification`, `PaperLib.Geometry.Riemannian.cantorPeriodicBump_not_monotoneOn_side`: critical-point classification and sidewise non-monotonicity at non-isolated critical points.
- `PaperLib.Geometry.Riemannian.contMDiff_cantorCircleBump`, `PaperLib.Geometry.Riemannian.mgradient_cantorCircleBump_eq_zero_iff`, `PaperLib.Geometry.Riemannian.cantorCircleNonIsolatedCrit_eq_image_cantorSet`, `PaperLib.Geometry.Riemannian.cantorCircleNonIsolatedCritHomeomorphCantorSet`: circle descent, Riemannian gradient vanishing criterion, and homeomorphism onto `cantorSet`.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Bishop & O'Neill 1969](https://doi.org/10.1090/s0002-9947-1969-0251664-4), *Manifolds of Negative Curvature*; [Cheeger & Colding 1996](https://doi.org/10.2307/2118589), *Lower Bounds on Ricci Curvature and the Almost Rigidity of Warped Products*; [Brendle 2013](https://doi.org/10.1007/s10240-012-0047-5), *Constant mean curvature surfaces in warped product manifolds*


### Slice Area Scaling, Monotonicity, and Sinusoidal Witnesses for Warped Fiber Slices

`PaperLib.Geometry.Riemannian.WarpedSlice.SliceArea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedSlice/SliceArea.lean) · 10 public theorems · 2 definitions · 829 lines

Hausdorff-measure scaling, codimension-one Riemannian area scaling and strict monotonicity, and concrete sinusoidal minimal/non-minimal hypersurface witnesses for vertical fiber slices $S_{x_0} = \{x_0\} \times N$ in warped products $M \times_f N$ and factor-swapped warped products $N \times M$ (proved under standard Lean axioms).

**Main definitions**

- `PaperLib.Geometry.Riemannian.sinusoidalAddCircleWarp`: smooth positive `1`-periodic sinusoidal warping function $f([t]) = 2 + \sin(2\pi t)$ on `AddCircle (1 : ℝ)`.

**Main results**

- `PaperLib.Geometry.Riemannian.riemannianHausdorffMeasure_warpedFiberSlice_eq`, `PaperLib.Geometry.Riemannian.riemannianArea_warpedFiberSlice_eq`: Hausdorff-measure and codimension-one area scaling $\mathcal{H}^d_{g_W}(S_{x_0}) = |f(x_0)|^d \mathcal{H}^d_{g_N}(N)$.
- `PaperLib.Geometry.Riemannian.riemannianArea_warpedFiberSlice_lt_of_lt`, `PaperLib.Geometry.Riemannian.riemannianArea_swappedWarpedFiberSlice_lt_of_lt`: strict slice area monotonicity from $0 < f(x_1) < f(x_2)$.
- `PaperLib.Geometry.Riemannian.sinusoidalAddCircleWarp_coe`, `PaperLib.Geometry.Riemannian.sinusoidalAddCircleWarp_pos`, `PaperLib.Geometry.Riemannian.sinusoidalAddCircleWarp_ne_zero`, `PaperLib.Geometry.Riemannian.contMDiff_sinusoidalAddCircleWarp`: smooth positivity API for the sinusoidal warping profile.
- `PaperLib.Geometry.Riemannian.isClosedConnectedMinimalSubmanifold_sinusoidalWarpedFiber_quarter`, `PaperLib.Geometry.Riemannian.not_isClosedMinimalSubmanifold_sinusoidalWarpedFiber_zero`: concrete minimal and non-minimal sinusoidal warped fiber slice witnesses.

**Sources**: [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Bishop & O'Neill 1969](https://doi.org/10.1090/s0002-9947-1969-0251664-4), *Manifolds of Negative Curvature*; [Cheeger & Colding 1996](https://doi.org/10.2307/2118589), *Lower Bounds on Ricci Curvature and the Almost Rigidity of Warped Products*; [Brendle 2013](https://doi.org/10.1007/s10240-012-0047-5), *Constant mean curvature surfaces in warped product manifolds*


### Extrinsic Geometry and Minimality of Fiber Slices in Warped Products

`PaperLib.Geometry.Riemannian.WarpedSlice.SliceMinimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedSlice/SliceMinimal.lean) · 33 public theorems · 7 definitions · 1,176 lines

Under standard Lean axioms, extrinsic geometry and sharp minimality characterization for vertical fiber slices $S_{x_0} = \{x_0\} \times N$ in warped products $M \times_f N$ and factor-swapped warped products $N \times M$.

**Main definitions**

- `PaperLib.Geometry.Riemannian.warpedFiberIncl`, `PaperLib.Geometry.Riemannian.warpedFiberSlice`, `PaperLib.Geometry.Riemannian.swappedWarpedFiberSlice`: slice inclusion `ι_{x₀}(y) = (x₀, y)`, vertical fiber slice `{x₀} × N`, and factor-swapped fiber slice `N × {x₀}`.
- `PaperLib.Geometry.Riemannian.rescaledFiberMetric`, `PaperLib.Geometry.Riemannian.warpedFiberEmbedding`: constantly rescaled fiber metric `f(x₀)^2 g_N` and smooth slice inclusion `(N, f(x₀)^2 g_N) → (M × N, g_M + f^2 g_N)`.
- `PaperLib.Geometry.Riemannian.swappedWarpedProdMetric`, `PaperLib.Geometry.Riemannian.swappedWarpedProdIsometry`: factor-swapped warped-product metric `f(q.2)^2 g_N(q.1) + g_M(q.2)` on `N × M` and global `RiemannianIsometry` onto `M ×_f N`.

**Main results**

- `PaperLib.Geometry.Riemannian.isIsometricEmbedding_warpedFiberEmbedding`, `PaperLib.Geometry.Riemannian.range_mfderiv_warpedFiberEmbedding`, `PaperLib.Geometry.Riemannian.orthogonal_range_mfderiv_warpedFiberEmbedding`: smooth isometric embedding property and tangent--normal splitting along `{x₀} × N`.
- `PaperLib.Geometry.Riemannian.tangentSpaceProdEquiv_immersionMeanCurvature_warpedFiber` and `PaperLib.Geometry.Riemannian.tangentSpaceProdEquiv_immersionSecondFundamentalFormDiag_warpedFiber` give the ambient mean curvature vector and diagonal second fundamental form of a warped slice.
- `PaperLib.Geometry.Riemannian.immersionSecondFundamentalFormDiag_comp_domain_localIsometry`, `PaperLib.Geometry.Riemannian.immersionMeanCurvature_comp_domain_localIsometry`: domain local-isometry invariance of the diagonal second fundamental form and mean curvature vector.
- `PaperLib.Geometry.Riemannian.isClosedMinimalSubmanifold_warpedFiberSlice_iff`, `PaperLib.Geometry.Riemannian.isClosedConnectedMinimalSubmanifold_warpedFiberSlice_iff`, `PaperLib.Geometry.Riemannian.isClosedMinimalSubmanifold_swappedWarpedFiberSlice_iff`, `PaperLib.Geometry.Riemannian.isClosedConnectedMinimalSubmanifold_swappedWarpedFiberSlice_iff`: sharp closed and closed connected minimal submanifold characterizations in `M ×_f N` and `N × M`.

**Sources**: [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Bishop & O'Neill 1969](https://doi.org/10.1090/s0002-9947-1969-0251664-4), *Manifolds of Negative Curvature*; [Brendle 2013](https://doi.org/10.1007/s10240-012-0047-5), *Constant mean curvature surfaces in warped product manifolds*; [Cheeger & Colding 1996](https://doi.org/10.2307/2118589), *Lower Bounds on Ricci Curvature and the Almost Rigidity of Warped Products*


### Intrinsic Distance Bounds, Slice Volumes, and Boundary Convexity on `[a, b] ×_f S^m`

`PaperLib.Geometry.Riemannian.WarpedSphereDiameter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedSphereDiameter.lean) · 25 public theorems · 2 definitions · 1,395 lines

This module under standard Lean axioms complements `PaperLib.Geometry.Riemannian.WarpedIntervalSphere` by establishing the intrinsic Riemannian distance and diameter bounds, slice volume formulas, and boundary second fundamental form / convexity criterion for the compact warped-product manifold `[a, b] ×_f S^m` (`a < b`, `m : ℕ`, smooth strictly positive warping function `f : ℝ → ℝ`).

**Main declarations**

- **Round sphere geodesic distance (`S^m`)**: `TauCeti.Manifold.exists_sphereGreatCircle_connecting`, `TauCeti.Manifold.arccos_le_riemannianEDist_sphere`, `TauCeti.Manifold.riemannianEDist_sphere_le_arccos`, `TauCeti.Manifold.riemannianEDist_sphere_eq_arccos`, `TauCeti.Manifold.riemannianEDist_sphere_le_pi`.
- **Intrinsic distance & diameter bounds on `[a, b] ×_f S^m`**: `TauCeti.Manifold.edist_flatIccCoord_le_riemannianEDist`, `TauCeti.Manifold.abs_flatIccCoord_sub_le_riemannianEDist_toReal`, `TauCeti.Manifold.pythagorean_le_riemannianEDist_warpedIntervalSphere`, `TauCeti.Manifold.riemannianEDist_warpedIntervalSphere_le`, `TauCeti.Manifold.riemannianEDist_warpedIntervalSphere_toReal_le_sqrt`, `TauCeti.Manifold.iSup_riemannianEDist_warpedIntervalSphere_ne_top`, `TauCeti.Manifold.iSup_riemannianEDist_warpedIntervalSphere_toReal_le`, `TauCeti.Manifold.sqrt_le_iSup_riemannianEDist_warpedIntervalSphere_toReal`, `TauCeti.Manifold.sub_lt_iSup_riemannianEDist_warpedIntervalSphere_toReal`.
- **Radial slice volume**: `TauCeti.Manifold.integral_radial_warpedIntervalSphere_indicator`, `TauCeti.Manifold.volume_warpedIntervalSphere_slice`.
- **Boundary second fundamental form & convexity criterion**: `TauCeti.Manifold.warpedVerticalField`, `TauCeti.Manifold.warpedOutwardNormal`, `TauCeti.Manifold.norm_warpedOutwardNormal`, `TauCeti.Manifold.inner_warpedOutwardNormal_vertical`, `TauCeti.Manifold.inner_leviCivitaConnection_warpedVerticalField_outwardNormal`, `TauCeti.Manifold.inner_leviCivitaConnection_warpedVerticalField_left`, `TauCeti.Manifold.inner_leviCivitaConnection_warpedVerticalField_right`, `TauCeti.Manifold.boundary_secondFundamentalForm_nonneg_iff`.

**Sources**: [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Cheeger & Ebin 2008](https://doi.org/10.1090/chel/365), *Comparison Theorems in Riemannian Geometry*; [Chavel 2006](https://doi.org/10.1017/cbo9780511616822), *Riemannian Geometry*


### Flat Circles and Two-Dimensional Warped Cylindrical Surfaces

`PaperLib.Geometry.Riemannian.WarpedSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WarpedSurface.lean) · 25 public theorems · 6 definitions · 1,456 lines

Smooth Riemannian geometry of the flat circle `AddCircle p = ℝ ⧸ pℤ` (`p > 0`) and two-dimensional warped cylindrical surfaces `ℝ ×_f AddCircle p` with metric `dx² + f(x)² dθ²` (`f > 0` smooth).

**Public declarations** (extracted from source; the module docstring lists none)

`flatAddCircleMetric`, `flatAddCircleMetric_inner`, `isLocalRiemannianIsometry_coe_flatAddCircle`, `mgradient_flatAddCircleMetric`, `norm_mgradient_flatAddCircleMetric`, `laplaceBeltrami_flatAddCircleMetric`, `map_ofWithMetric_riemannianVolume_flatAddCircle`, `volume_flatAddCircleMetric`, `integral_flatAddCircleMetric`, `hasSectionalCurvatureAt_of_linearIndependent_of_finrank_eq_two`, `warpedCylinderMetric`, `warpedCylinderMetric_inner`, `isWarpedProduct_warpedCylinderMetric`, `hasSectionalCurvatureAt_warpedCylinderMetric`, `hasConstantSectionalCurvature_warpedCylinderMetric_of_ode`, `flatCylinderMetric`, `hasConstantSectionalCurvature_flatCylinderMetric`, `hyperbolicCylinderMetric`, `hasConstantSectionalCurvature_hyperbolicCylinderMetric`, `hasConstantSectionalCurvature_rescale_hyperbolicCylinderMetric`, `norm_sq_mgradient_warpedCylinderMetric`, `laplaceBeltrami_warpedCylinderMetric`, `map_ofWithMetric_riemannianVolume_warpedCylinderMetric`, `integral_warpedCylinderMetric`, `integral_warpedCylinderMetric_intervalIntegral`, `integral_warpedCylinderMetric_of_hasCompactSupport`, `hasConstantSectionalCurvature_unitFlatCylinder`, `hasConstantSectionalCurvature_unitHyperbolicCylinder`, `unitHyperbolicCylinder_not_hasSectionalCurvatureAt_zero`

**Sources**: [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*


### Smooth Lipschitz Cutoff Functions on Geodesic Balls

`PaperLib.Geometry.Riemannian.WeightedBishopGromov.SmoothCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeightedBishopGromov/SmoothCutoff.lean) · 1 public theorems · 0 definitions · 391 lines

Constructs compactly supported $C^\infty$ cutoff functions on geodesic balls $B(z, r) \subset B(z, R)$ of arbitrary complete boundaryless smooth Riemannian manifolds $(M, g)$ (without curvature hypotheses), equal to $1$ on $B(z, r)$, supported in $B(z, R)$, and satisfying the quantitative gradient bound $\|\nabla \varphi\| \le 5 / (R - r)$ for any $r < R$.

**Main declarations**

- `TauCeti.Manifold.exists_smooth_cutoff_ball`: existence of compactly supported $C^\infty$ cutoffs on geodesic balls $B(z, r) \subset B(z, R)$ ($r < R$) with $|\nabla \varphi| \le 5 / (R - r)$ on any complete boundaryless smooth Riemannian manifold.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Qian 1997](https://doi.org/10.1093/qjmath/48.190.235), *Estimates for weighted volumes and applications*; [Wei & Wylie 2009](https://doi.org/10.4310/jdg/1261495336), *Comparison geometry for the Bakry-Emery Ricci tensor*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Weighted Bishop–Gromov Volume Comparison

`PaperLib.Geometry.Riemannian.WeightedBishopGromov.VolumeComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeightedBishopGromov/VolumeComparison.lean) · 17 public theorems · 6 definitions · 1,315 lines

Develops the weighted Riemannian measure $d\mu_h = e^{-h}\,dV_g$, real-dimension $N$-model ball volumes and their sharp hyperbolic ratio bound, and Qian's (1997) weighted radial area and Bishop–Gromov volume comparison theorems under synthetic $N$-Bakry–Émery Ricci curvature lower bounds $\mathrm{Ric}_h^{N-n} \ge -\kappa g$ ($\kappa \ge 0$, real $N \ge n = \dim M \ge 2$).

**Main declarations**

- `TauCeti.Manifold.weightedVolumeMeasure`, `TauCeti.Manifold.weightedVolumeMeasure_def`, `TauCeti.Manifold.weightedVolumeMeasure_zero`, `TauCeti.Manifold.weightedVolumeMeasure_const`, `TauCeti.Manifold.weightedVolumeMeasure_apply`, `TauCeti.Manifold.integral_weightedVolumeMeasure_eq`, `TauCeti.Manifold.integral_weightedVolumeMeasure_real_eq`, `TauCeti.Manifold.weightedVolumeMeasure_ball_pos`, `TauCeti.Manifold.weightedVolumeMeasure_ball_lt_top`, `TauCeti.Manifold.weightedVolumeMeasure_ball_eq_lintegral`: weighted Riemannian volume measure $e^{-h}\,dV_g$ and its integration, positivity, finiteness on balls, and polar-coordinate representation.
- `TauCeti.Manifold.modelBallVolumeReal`, `TauCeti.Manifold.modelBallVolumeReal_def`, `TauCeti.Manifold.modelBallVolumeReal_pos`, `TauCeti.Manifold.modelBallVolumeReal_zero_right`, `TauCeti.Manifold.modelBallVolumeReal_ratio_le`: real-dimension $N$-model ball volume integral $\int_0^{\rho_K(R)} s_K(r)^{N-1}\,dr$ and the sharp hyperbolic ratio bound for $K = -\kappa / (N - 1) \le 0$.
- `TauCeti.Manifold.antitoneOn_weightedRadialAreaDensity_div_modelSine_rpow`, `TauCeti.Manifold.weightedVolumeMeasure_ball_div_modelBallVolumeReal_antitoneOn`, `TauCeti.Manifold.weightedVolumeMeasure_ball_ratio_le`, `TauCeti.Manifold.weightedVolumeMeasure_ball_doubling_exp`: Qian's weighted radial area comparison, weighted Bishop–Gromov volume ratio monotonicity, sharp general ratio bound, and exponential volume doubling.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*; [Qian 1997](https://doi.org/10.1093/qjmath/48.190.235), *Estimates for weighted volumes and applications*; [Wei & Wylie 2009](https://doi.org/10.4310/jdg/1261495336), *Comparison geometry for the Bakry-Emery Ricci tensor*; [Lott & Villani 2009](https://doi.org/10.4007/annals.2009.169.903), *Ricci curvature for metric-measure spaces via optimal transport*


### Calabi Smooth Distance Barriers under Bakry–Émery Ricci Lower Bounds

`PaperLib.Geometry.Riemannian.WeightedDistanceBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeightedDistanceBarrier.lean) · 6 public theorems · 0 definitions · 1,437 lines

Constructs cut-locus-free `C^∞` upper support functions (Calabi barriers) for the Riemannian distance function `x ↦ dist x₀ x` at any point `p ≠ x₀` on a complete boundaryless smooth Riemannian manifold `(M, g)` with `C²` weight `φ : M → ℝ` satisfying the synthetic `m`-Bakry–Émery Ricci lower bound `Ric_φ^{m - n} ≥ -K g` (`K ≥ 0`, `m ≥ n = dim M`).

**Main declarations**

- `Geometry.Riemannian.exists_smooth_upperBarrier_dist_of_bakryEmeryRicciDim_ge`
- `Geometry.Riemannian.exists_smooth_upperBarrier_dist_of_bakryEmeryRicciDim_ge_on_closedBall`
- `Geometry.Riemannian.exists_smooth_upperBarrier_dist_add_sqrt_of_bakryEmeryRicciDim_ge`
- `exists_smooth_upperBarrier_dist_add_sqrt_of_bakryEmeryRicciDim_ge_on_closedBall`
- `Geometry.Riemannian.exists_smooth_upperBarrier_dist_euclidean_witness`
- `Geometry.Riemannian.not_exists_smooth_upperBarrier_dist_lt_euclidean`

**Sources**: [Wei & Wylie 2009](https://doi.org/10.4310/jdg/1261495336), *Comparison geometry for the Bakry-Emery Ricci tensor*; [Bakry, Gentil & Ledoux 2013](https://doi.org/10.1007/978-3-319-00227-9), *Analysis and Geometry of Markov Diffusion Operators*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*


### Local Weighted `(1, 1)`-Poincaré Inequality on Geodesic Balls

`PaperLib.Geometry.Riemannian.WeightedPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeightedPoincare.lean) · 12 public theorems · 6 definitions · 1,343 lines

Proves a local weighted `(1, 1)`-Poincaré inequality on geodesic balls $B(x, r)$ of complete boundaryless smooth Riemannian manifolds $(M, g)$ of dimension $n \ge 2$ satisfying the synthetic Bakry–Émery Ricci curvature lower bound $\mathrm{Ric}_h^{N-n} \ge -\kappa g$ ($\kappa \ge 0$, $N \ge n$, with $\nabla h \equiv 0$ when $N = n$) with respect to the weighted volume measure $d\mu_h = e^{-h}\,dV_g$.

**Main declarations**

- `TauCeti.Manifold.symmetric_geodesic_of_mem_cutDomain`, `TauCeti.Manifold.midpoint_eq_riemannianExp_half_of_mem_cutDomain`: symmetric uniqueness of minimizing geodesics and characterization of metric midpoints before the cut locus.
- `TauCeti.Manifold.weightedPoincareConst`, `TauCeti.Manifold.weightedPoincareConst_def`, `TauCeti.Manifold.weightedPoincareConst_pos`, `TauCeti.Manifold.weightedPoincareConst_zero_right`, `TauCeti.Manifold.weightedPoincareConst_mono_right`: dimensionless Poincaré constant $4^N \exp(2\sqrt{(N - 1) t})$.
- `TauCeti.Manifold.weightedVolumeMeasure_lintegral_abs_sub_le`: double `lintegral` oscillation bound on $B(x, r) \times B(x, r)$ by the gradient integral on $B(x, 2r)$.
- `TauCeti.Manifold.weightedVolumeMeasure_setAverage_abs_sub_setAverage_le_of_contMDiffOn`, `TauCeti.Manifold.weightedVolumeMeasure_setAverage_abs_sub_setAverage_le`, `TauCeti.Manifold.weightedVolumeMeasure_setAverage_abs_sub_setAverage_comp_le_of_contMDiffOn`, `TauCeti.Manifold.weightedVolumeMeasure_setAverage_abs_sub_setAverage_comp_le`: local weighted `(1, 1)`-Poincaré inequality on geodesic balls and its monotone $C^1$ composition corollaries.
- `TauCeti.Manifold.exists_weightedPoincare_witness_euclideanSpace`: `[Nontrivial]` non-vacuity witness on `EuclideanSpace ℝ (Fin 2)` with $h = 0$, $\kappa = 0$, $N = 2$.

**Sources**: [Wei & Wylie 2009](https://doi.org/10.4310/jdg/1261495336), *Comparison geometry for the Bakry-Emery Ricci tensor*; [Bakry, Gentil & Ledoux 2013](https://doi.org/10.1007/978-3-319-00227-9), *Analysis and Geometry of Markov Diffusion Operators*; [Heinonen, Koskela, Shanmugalingam & Tyson 2015](https://doi.org/10.1017/cbo9781316135914), *Sobolev Spaces on Metric Measure Spaces*; [Gray & Vanhecke 1979](https://doi.org/10.1007/bf02395060), *Riemannian geometry as determined by the volumes of small geodesic balls*


### Weighted Santaló Stability Estimates and Unconditional Sign-Definite Uniqueness

`PaperLib.Geometry.Riemannian.WeightedSantaloStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeightedSantaloStability.lean) · 16 public theorems · 0 definitions · 899 lines

Quantitative `L^1` and `L^2` continuity bounds and unconditional sign-definite / order-comparison uniqueness for the attenuated geodesic X-ray transform on Santaló geodesic ray bundles:

1. Uniform active exit-time bounds `TauCeti.Manifold.exists_exitTime_le_of_isNonTrappingDomain` and `TauCeti.Manifold.IsSantaloRayBundle.exists_exitTime_le`, together with pointwise optical-depth bounds `|Φ_atten(q, s)| ≤ C * s ≤ C * L` and two-sided exponential weight bounds `exp(-C * L) ≤ exp(-Φ_atten(q, s)) ≤ exp(C * L)`.
2. Joint Borel measurability of active geodesic velocity lifts on second-countable Riemannian manifolds, yielding explicit Bochner `Integrable` guarantees `TauCeti.Manifold.integrable_baseMeasure_of_bdd` and `TauCeti.Manifold.integrable_attenuatedXRayTransform_of_bdd` on every Santaló ray bundle.
3. The two-sided weighted Santaló `L^1` sandwich `TauCeti.Manifold.santalo_l1_sandwich_of_nonneg` for nonnegative bounded measurable sources, global `L^1 → L^1` continuity `TauCeti.Manifold.integral_abs_attenuatedXRayTransform_le`, and Cauchy–Schwarz `L^2 → L^2` continuity `TauCeti.Manifold.integral_sq_attenuatedXRayTransform_le`.
4. Unconditional sign-definite and order-comparison `L^∞` uniqueness `TauCeti.Manifold.IsSantaloRayBundle.ae_eq_zero_of_nonneg_of_attenuatedXRayTransform_ae_eq_zero` and `TauCeti.Manifold.IsSantaloRayBundle.ae_eq_of_ae_le_of_attenuatedXRayTransform_ae_eq` without conjugate-point or foliation hypotheses, pointwise closure vanishing for continuous nonnegative sources, and planar straight-line non-vacuity witnesses.

**Main declarations**

- `TauCeti.Manifold.exists_exitTime_le_of_isNonTrappingDomain`, `TauCeti.Manifold.IsSantaloRayBundle.exists_exitTime_le`, `TauCeti.Manifold.abs_geodesicOpticalDepth_le_mul`, `TauCeti.Manifold.abs_geodesicOpticalDepth_le_mul_of_exitTime_le`, `TauCeti.Manifold.exp_neg_mul_le_exp_neg_geodesicOpticalDepth`, `TauCeti.Manifold.exp_neg_geodesicOpticalDepth_le_exp_mul`, `TauCeti.Manifold.exp_neg_geodesicOpticalDepth_bounds`
- `TauCeti.Manifold.integrable_baseMeasure_of_bdd`, `TauCeti.Manifold.integrable_attenuatedXRayTransform_of_bdd`, `TauCeti.Manifold.santalo_l1_sandwich_of_nonneg`
- `TauCeti.Manifold.integral_abs_attenuatedXRayTransform_le`, `TauCeti.Manifold.integral_sq_attenuatedXRayTransform_le`
- `TauCeti.Manifold.IsSantaloRayBundle.ae_eq_zero_of_nonneg_of_attenuatedXRayTransform_ae_eq_zero`, `TauCeti.Manifold.IsSantaloRayBundle.ae_eq_of_ae_le_of_attenuatedXRayTransform_ae_eq`, `TauCeti.Manifold.IsSantaloRayBundle.eqOn_closureSet_of_nonneg_of_continuousOn`
- `TauCeti.Manifold.exists_weighted_opticalDepth_bounds_witness_euclidean2`

**Sources**: [Paternain, Salo & Uhlmann 2012](https://doi.org/10.1007/s00222-012-0432-1), *Tensor tomography on surfaces*; [Paternain, Salo & Uhlmann 2015](https://doi.org/10.1007/s00208-015-1169-0), *Invariant distributions, Beurling transforms and tensor tomography in higher dimensions*; [Paternain, Salo & Uhlmann 2023](https://doi.org/10.1017/9781009039901), *Geometric Inverse Problems*; [Paternain 1999](https://doi.org/10.1007/978-1-4612-1600-1), *Geodesic Flows*


### Compact Weighted Sobolev Embeddings on Riemannian Manifolds and Euclidean Space

`PaperLib.Geometry.Riemannian.WeightedSobolevCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeightedSobolevCompactness.lean) · 14 public theorems · 5 definitions · 668 lines

This module defines the geometric and potential hypotheses governing compact embeddings `H¹_V(M) ↪ L^q(M, dV)` (`q ∈ [2, 2*)`) for the weighted Sobolev space `WeightedSobolevH1 I M V` introduced in `PaperLib.Analysis.Sobolev.WeightedManifoldH1`, proves the two classical compactness theorems of Faraci–Farkas / Hebey and Benci–Fortunato unconditionally under standard Lean axioms, and establishes base-case and sharpness witnesses on `ℝ³`.

**Main definitions**

- `RiemannianSobolev.HasLocallyBoundedPotential`, `RiemannianSobolev.HasUniformUnitBallVolume`, `RiemannianSobolev.HasAsymptoticallyNonnegRicci`, `RiemannianSobolev.IsCoercivePotential`, `RiemannianSobolev.HasBenciFortunatoPotential`.

**Main results**

- `RiemannianSobolev.HasLocallyBoundedPotential.of_continuous`, `RiemannianSobolev.HasLocallyBoundedPotential.isAdmissiblePotential`, `RiemannianSobolev.HasAsymptoticallyNonnegRicci.exists_ricci_lower_bound`.
- `RiemannianSobolev.faraciFarkas_compactWeightedSobolevEmbedding_of_isAdmissible`, `RiemannianSobolev.faraciFarkas_compactWeightedSobolevEmbedding` (Faraci–Farkas 2019, Lemma 2.1; Hebey 2000, Theorem 3.2), `RiemannianSobolev.benciFortunato_compactWeightedSobolevEmbedding_of_isAdmissible`, `RiemannianSobolev.benciFortunato_compactWeightedSobolevEmbedding` (Benci–Fortunato 1978, Theorem 2.4).
- `RiemannianSobolev.harmonicPotential_satisfies_faraciFarkas_and_benciFortunato`, `RiemannianSobolev.not_hasCompactWeightedSobolevEmbedding_const_euclidean_three`.

**Sources**: [Benci & Fortunato 1978](https://doi.org/10.1016/0022-247x(78)90013-6), *Discreteness conditions of the spectrum of Schrödinger operators*; [Hebey 1996](https://doi.org/10.1007/bfb0092907), *Sobolev Spaces on Riemannian Manifolds*; [Hebey 2000](https://doi.org/10.1090/cln/005), *Nonlinear Analysis on Manifolds: Sobolev Spaces and Inequalities*


### Weighted Riemannian Measure Splitting

`PaperLib.Geometry.Riemannian.WeightedSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeightedSplitting.lean) · 4 public theorems · 1 definitions · 632 lines

Formalizes the additive potential splitting and multiplicative weighted measure splitting for smooth metric measure spaces $(M, g, e^{-f}\,dV_g)$ built on top of the curvature-free isometric splitting theorem in `PaperLib.Geometry.Riemannian.HessianSplitting`:

1. **Isometry naturality of the Bakry–Émery Ricci tensor**: local Riemannian isometries pull back $\mathrm{Ric}_f = \mathrm{Ric} + \mathrm{Hess}\,f$.
2. **Weighted Riemannian measure splitting**: on a complete, connected, Hausdorff, smooth, boundaryless $(n + 1)$-manifold $(M, g)$ with smooth potential $f : M \to \mathbb{R}$ satisfying $\mathrm{Ric}_f \ge K g$, if $\varphi : M \to \mathbb{R}$ is smooth, non-constant, satisfies $\mathrm{Hess}\,\varphi \equiv 0$, and saturates $\mathrm{Ric}_f(\nabla\varphi, \nabla\varphi) = K \|\nabla\varphi\|^2$ everywhere, then $(M, g)$ splits smoothly and isometrically as $\mathbb{R} \times N$ via $\Phi : \mathbb{R} \times N \xrightarrow{\sim} M$ ($N$ complete and connected), and $f(\Phi(r, w)) = f_1(r) + f_2(w)$ with $f_1'' \equiv K$ (quadratic) and $\mathrm{Ric}_{f_2}^N \ge K g_N$.
3. **Concrete Bakry–Émery witnesses**: positive quadratic saturation on $\mathbb{R}$ for every $K \in \mathbb{R}$ and a negative sharpness witness showing that saturation fails for $f(r) = r^2$ when $K = 0$.

**Public declarations** (extracted from source; the module docstring lists none)

`bakryEmeryRicci_comp_isLocalRiemannianIsometry`, `weighted_splitting_of_hessian_eq_zero`, `bakryEmeryRicci_quadratic_real_eq`, `not_bakryEmeryRicci_sq_real_zero_saturation`

**Sources**: [Wei & Wylie 2009](https://doi.org/10.4310/jdg/1261495336), *Comparison geometry for the Bakry-Emery Ricci tensor*; [Bakry, Gentil & Ledoux 2013](https://doi.org/10.1007/978-3-319-00227-9), *Analysis and Geometry of Markov Diffusion Operators*; [Cheeger & Colding 1996](https://doi.org/10.2307/2118589), *Lower Bounds on Ricci Curvature and the Almost Rigidity of Warped Products*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*


### The Generalized $S$-Weighted Stiefel Manifold and Grassmannian Quotient

`PaperLib.Geometry.Riemannian.WeightedStiefel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeightedStiefel.lean) · 144 public theorems · 23 definitions · 1,122 lines

Linear-algebraic and Riemannian geometry of $\mathrm{St}_S(d, N) = \{C \in \mathbb{R}^{d \times N} \mid C^\top S C = I_N\}$ and $\mathrm{Gr}_S(N, d) = \mathrm{St}_S(d, N) / \mathrm{O}(N)$ with the $S$-weighted Frobenius metric $\langle \mu, \mu' \rangle_S = \mathrm{tr}(\mu^\top S \mu')$.

**Main declarations**

- `Matrix.symPart`, `Matrix.skewPart`, `Matrix.trace_mul_eq_zero_of_isSymm_of_transpose_eq_neg`, `Matrix.frobenius_inner_symPart_skewPart`, `Matrix.frobenius_norm_sq_eq_symPart_add_skewPart`.
- `WeightedStiefel.weightedFrobInner`, `WeightedStiefel.weightedFrobNormSq`, `WeightedStiefel.weightedFrobNorm` with bilinearity, symmetry, `TauCeti` Frobenius bridges, and `Matrix.PosSemidef`/`Matrix.PosDef` nonnegativity and definiteness.
- `WeightedStiefel.IsWeightedStiefel`, `WeightedStiefel.WeightedStiefelSet`, bridges to `Matrix.IsOrthonormalCols` and `Matrix.stiefelMatrixSet`, `WeightedStiefel.IsInWeightedStiefelTangent`, `WeightedStiefel.weightedStiefelTangentSubmodule`, `WeightedStiefel.IsInWeightedStiefelNormal`, `WeightedStiefel.weightedStiefelProj`, `WeightedStiefel.weightedStiefelProjAlt`.
- `WeightedStiefel.WeightedGrassmannRel`, `WeightedStiefel.weightedGrassmannSetoid`, `WeightedStiefel.WeightedGrassmannian`, `WeightedStiefel.IsInWeightedGrassmannTangent`, `WeightedStiefel.weightedGrassmannTangentSubmodule`, `WeightedStiefel.IsInWeightedStiefelVertical`, `WeightedStiefel.weightedGrassmannProj`, `WeightedStiefel.edelman_arias_smith_decomp`, `WeightedStiefel.edelman_arias_smith_decomp_unique`, `WeightedStiefel.weightedFrobNormSq_edelman_arias_smith`.
- Explicit `[Nontrivial]` positive and negative witnesses on `Fin 3 × Fin 2` and `Fin 2`.

**Sources**: [Edelman, Arias & Smith 1998](https://doi.org/10.1137/s0895479895290954), *The Geometry of Algorithms with Orthogonality Constraints*; [Absil, Mahony & Sepulchre 2008](https://doi.org/10.1515/9781400830244), *Optimization Algorithms on Matrix Manifolds*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*


### Intrinsic Bases, Geodesic Exponentials, and Retractions on $\mathrm{St}_S$ and $\mathrm{Gr}_S$

`PaperLib.Geometry.Riemannian.WeightedStiefelExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeightedStiefelExp.lean) · 53 public theorems · 13 definitions · 1,001 lines

Companion module to `PaperLib.Geometry.Riemannian.WeightedStiefel` developing intrinsic dimensions and $S$-orthonormal bases for $T_C \mathrm{Gr}_S(N, d)$, $\mathcal{V}_C$, and $T_C \mathrm{St}_S(d, N)$, the Stiefel matrix-exponential geodesic and polar retraction, the Grassmannian thin-SVD geodesic, horizontal trajectory and quotient agreement, right $\mathrm{O}(N)$-invariant descent, and `[Nontrivial]` witnesses.

**Main declarations**

- Dimensions and bases (`namespace WeightedStiefel`): `WeightedStiefel.grassmannDim`, `WeightedStiefel.stiefelDim`, `WeightedStiefel.stiefelDim_eq_add_grassmannDim`, `WeightedStiefel.isInWeightedGrassmannTangent_iff_exists_mul_orth_compl`, `WeightedStiefel.grassmannBasisElem`, `WeightedStiefel.sum_smul_grassmannBasisElem`, `WeightedStiefel.weightedFrobInner_grassmannBasisElem`, `WeightedStiefel.stiefelVertBasisElem`, `WeightedStiefel.stiefelVertBasisElem_eq_inv_sqrt_two_smul_sub`, `WeightedStiefel.weightedFrobInner_stiefelVertBasisElem_of_lt`, `WeightedStiefel.stiefelIntrinsicBasis`, `WeightedStiefel.isInWeightedStiefelTangent_stiefelIntrinsicBasis`, `WeightedStiefel.weightedFrobInner_stiefelIntrinsicBasis`.
- Stiefel geodesic exponential and polar retraction: `WeightedStiefel.transpose_exp_smul_mul_exp_smul_of_skew`, `WeightedStiefel.stiefelExpBlock`, `WeightedStiefel.stiefelExpCurve`, `WeightedStiefel.weightedStiefelExp`, `WeightedStiefel.hasDerivAt_stiefelExpCurve_zero`, `WeightedStiefel.isWeightedStiefel_stiefelExpCurve`, `WeightedStiefel.stiefelExpCurve_of_isInWeightedGrassmannTangent`, `WeightedStiefel.stiefelPolarRetraction`, `WeightedStiefel.isWeightedStiefel_stiefelPolarRetraction`.
- Grassmannian thin-SVD geodesic and quotient compatibility: `WeightedStiefel.weightedGrassmannExpCurve`, `WeightedStiefel.weightedGrassmannExp`, `WeightedStiefel.hasDerivAt_weightedGrassmannExpCurve_zero`, `WeightedStiefel.isWeightedStiefel_weightedGrassmannExpCurve`, `WeightedStiefel.isInWeightedGrassmannTangent_svd_velocity`, `WeightedStiefel.stiefelExpCurve_eq_weightedGrassmannExpCurve`, `WeightedStiefel.IsRightOrthogonalInvariant`, `WeightedStiefel.descendToWeightedGrassmannian`, `WeightedStiefel.weightedGrassmannianMk_weightedStiefelExp_eq_weightedGrassmannExp`.
- Explicit `[Nontrivial]` witnesses on `Fin 3 × Fin 2` ($2 N > d$) and `Fin 2`.

**Sources**: [Edelman, Arias & Smith 1998](https://doi.org/10.1137/s0895479895290954), *The Geometry of Algorithms with Orthogonality Constraints*; [Absil, Mahony & Sepulchre 2008](https://doi.org/10.1515/9781400830244), *Optimization Algorithms on Matrix Manifolds*; [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*


### Two-Sided Weyl Eigenvalue Bounds on Compact Riemannian Manifolds

`PaperLib.Geometry.Riemannian.WeylEigenvalueBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeylEigenvalueBounds.lean) · 1 public theorems · 2 definitions · 1,240 lines

This module proves unconditionally under standard Lean axioms the two-sided Weyl eigenvalue law $c_1 k^{2/d} \le \lambda_k \le c_2 k^{2/d}$ ($k \ge 1$) for any Laplace--Beltrami spectral resolution on a connected compact smooth boundaryless Riemannian manifold of dimension $d \ge 1$.

**Main results**

- `PaperLib.Riemannian.weyl_eigenvalue_bounds`: two-sided Weyl bounds $c_1 k^{2/d} \le \lambda_k \le c_2 k^{2/d}$ ($k \ge 1$) for any `LaplaceBeltramiSpectralResolution I M` on a connected compact smooth boundaryless Riemannian manifold of positive dimension $d$.

**Sources**: [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*


### Spectral Rayleigh Inequalities and Upper Weyl Eigenvalue Bound on Compact Manifolds

`PaperLib.Geometry.Riemannian.WeylRayleighUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeylRayleighUpper.lean) · 4 public theorems · 2 definitions · 1,308 lines

This module proves unconditionally under standard Lean axioms the upper and lower spectral Rayleigh-quotient inequalities, strict positivity of the first nonzero Laplace--Beltrami eigenvalue $\lambda_1 > 0$ on connected compact smooth boundaryless Riemannian manifolds, and the upper Weyl eigenvalue bound $\lambda_k \le c_2 k^{2/d}$ ($k \ge 1$) via disjointly supported smooth bumps packed into a single coordinate cube.

**Main results**

- `PaperLib.Riemannian.eigenval_mul_integral_sq_le_integral_norm_sq_mgradient`: upper Rayleigh inequality $\lambda_k \int_M u^2\,dV \le \int_M \|\nabla u\|^2\,dV$ for $C^2$ real functions orthogonal to the first $k$ eigenfunctions.
- `PaperLib.Riemannian.integral_norm_sq_mgradient_le_eigenval_mul_integral_sq`: lower Rayleigh inequality and $L^2$ norm identity for finite linear combinations of the first $k + 1$ eigenfunctions.
- `PaperLib.Riemannian.eigenval_one_pos`: strict positivity $0 < \lambda_1$ on connected compact smooth boundaryless Riemannian manifolds.
- `PaperLib.Riemannian.weyl_eigenvalue_upper_bound`: upper Weyl eigenvalue bound $\lambda_k \le c_2 k^{2/d}$ ($k \ge 1$) on nonempty compact smooth boundaryless Riemannian manifolds of positive dimension $d$.

**Sources**: [Chavel 1984](https://doi.org/10.1016/s0079-8169(08)x6051-9), *Eigenvalues in Riemannian Geometry*; [Courant & Hilbert 1954](https://doi.org/10.1002/9783527617234), *Methods of Mathematical Physics*


### The Weyl–Schouten Theorem on Smooth Manifolds

`PaperLib.Geometry.Riemannian.WeylSchouten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/WeylSchouten.lean) · 3 public theorems · 0 definitions · 545 lines

This module lifts the model-space Weyl–Schouten conformal flatness characterizations of `TauCeti.Geometry.Manifold.VectorBundle.CovariantDerivative.Curvature.ConformallyFlat.ModelSpace` to arbitrary smooth finite-dimensional boundaryless manifolds.

**Main declarations**

- `isLocallyConformallyFlat_iff_weylTensor_and_cottonTensor_eq_zero_of_boundaryless`: characterization in dimension `n ≥ 3` by vanishing Weyl and Cotton tensors.
- `isLocallyConformallyFlat_iff_weylTensor_eq_zero_of_boundaryless`: Weyl–Schouten theorem in dimension `n ≥ 4`.
- `isLocallyConformallyFlat_iff_cottonTensor_eq_zero_of_boundaryless`: Weyl–Schouten theorem in dimension `n = 3`.

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Eisenhart 1950](https://doi.org/10.1515/9781400884216), *Riemannian Geometry*


### The Yamabe Theorem and Conformal Scalar Curvature Obstructions

`PaperLib.Geometry.Riemannian.Yamabe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/Yamabe.lean) · 27 public theorems · 7 definitions · 968 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

This module develops conformal scalar curvature sign obstructions and zero-scalar conformal rigidity on closed Riemannian manifolds of dimension `n ≥ 2` (under standard Lean axioms), states the canonical **Yamabe Theorem** in dimension `n ≥ 3` as a `megatheorem`, derives normalized, sign-uniqueness, prescribed-curvature, conformal-class, and diffeomorphism-transfer consequences of a constant-scalar-curvature representative (bundled in the `@[megatheorem_corollary]` theorem `yamabe_corollaries`), and constructs base-case and connectedness-sharpness witnesses (under standard Lean axioms).

**Megatheorems (literature results taken as axioms)**

- `exists_rescale_const_scalarCurvature_yamabe` — The Yamabe Theorem [Schoen 1984; Lee & Parker 1987; Yamabe 1960; Aubin 1982]

**Main definitions**

- `PaperLib.Geometry.Riemannian.Yamabe.flatTorusThreeProdMetric`: flat product Riemannian metric on `Circle × Circle × Circle` in product charts.
- `PaperLib.Geometry.Riemannian.Yamabe.torusThreeChartedSpace`: Euclidean `3`-manifold charted space structure on `Circle × Circle × Circle` (kept `@[instance_reducible]`).
- `PaperLib.Geometry.Riemannian.Yamabe.flatTorusThreeMetric`: flat Riemannian metric on `Circle × Circle × Circle` in the Euclidean `3`-manifold charts.

**Main results**

- Conformal scalar curvature sign obstructions, rigidity, and invariance (under standard Lean axioms):
- `PaperLib.Geometry.Riemannian.Yamabe.exists_ge_inv_mul_scalarCurvature_rescale`
- `PaperLib.Geometry.Riemannian.Yamabe.exists_le_inv_mul_scalarCurvature_rescale`
- `PaperLib.Geometry.Riemannian.Yamabe.not_forall_scalarCurvature_rescale_nonpos_of_pos`
- `PaperLib.Geometry.Riemannian.Yamabe.not_forall_scalarCurvature_rescale_nonneg_of_neg`
- `PaperLib.Geometry.Riemannian.Yamabe.eq_and_scalarCurvature_rescale_eq_zero_of_nonneg`
- `PaperLib.Geometry.Riemannian.Yamabe.eq_and_scalarCurvature_rescale_eq_zero_of_nonpos`
- `PaperLib.Geometry.Riemannian.Yamabe.conformal_const_scalarCurvature_sign_unique`
- `exists_rescale_scalarCurvature_eq_iff_of_mem_conformalClass` (in `PaperLib.Geometry.Riemannian.Yamabe`)
- `PaperLib.Geometry.Riemannian.Yamabe.exists_rescale_scalarCurvature_eq_pullback_iff`
- The Yamabe theorem (`megatheorem`) and its constant-scalar-curvature consequences:
- `PaperLib.Geometry.Riemannian.Yamabe.exists_rescale_const_scalarCurvature_yamabe`
- `PaperLib.Geometry.Riemannian.Yamabe.exists_rescale_const_scalarCurvature_normalized_of_const`
- `PaperLib.Geometry.Riemannian.Yamabe.existsUnique_yamabeSign_of_const`
- `exists_rescale_scalarCurvature_eq_of_yamabeSign_pos_of_const` (in `PaperLib.Geometry.Riemannian.Yamabe`)
- `exists_rescale_scalarCurvature_eq_of_yamabeSign_neg_of_const` (in `PaperLib.Geometry.Riemannian.Yamabe`)
- `PaperLib.Geometry.Riemannian.Yamabe.exists_mem_conformalClass_const_scalarCurvature_of_const`
- `exists_rescale_const_scalarCurvature_of_diffeomorph_of_const` (in `PaperLib.Geometry.Riemannian.Yamabe`)
- `PaperLib.Geometry.Riemannian.Yamabe.yamabe_corollaries` (`@[megatheorem_corollary]`)
- Base-case witnesses and connectedness-sharpness counterexamples (under standard Lean axioms):
- `PaperLib.Geometry.Riemannian.Yamabe.exists_rescale_const_scalarCurvature_sphere`
- `PaperLib.Geometry.Riemannian.Yamabe.exists_rescale_scalarCurvature_eq_of_pos_sphere`
- `PaperLib.Geometry.Riemannian.Yamabe.scalarCurvature_eq_zero_of_finrank_le_one`
- `PaperLib.Geometry.Riemannian.Yamabe.exists_rescale_const_scalarCurvature_of_finrank_le_one`
- `PaperLib.Geometry.Riemannian.Yamabe.scalarCurvature_flatTorusThreeProdMetric`
- `PaperLib.Geometry.Riemannian.Yamabe.exists_rescale_const_scalarCurvature_flatTorusThree`
- `PaperLib.Geometry.Riemannian.Yamabe.not_exists_rescale_const_scalarCurvature_sumTangentSpace`
- `PaperLib.Geometry.Riemannian.Yamabe.isManifold_torusThreeChartedSpace`
- `PaperLib.Geometry.Riemannian.Yamabe.scalarCurvature_flatTorusThreeMetric`
- `PaperLib.Geometry.Riemannian.Yamabe.not_connectedSpace_sphereThree_sum_torusThree`
- `not_exists_rescale_const_scalarCurvature_sphereThree_sum_flatTorusThree` (in `PaperLib.Geometry.Riemannian.Yamabe`)

**Literature-linked results**

- *theorem, exact match* — States the Yamabe–Trudinger–Aubin–Schoen theorem (megatheorem): every smooth Riemannian metric on a compact connected boundaryless manifold of dimension at least 3 is conformally equivalent to a metric of constant scalar curvature. (1 declaration; Schoen 1984; Lee & Parker 1987; Yamabe 1960; Aubin 1982)
- *theorem, exact match* — Proves maximum-principle conformal scalar-curvature sign obstructions, corollaries of the Yamabe theorem, and a disconnected S^3 + T^3 counterexample. (5 declarations; Schoen 1984; Lee & Parker 1987; Aubin 1982)

**Sources**: [Schoen 1984](https://doi.org/10.4310/jdg/1214439291), *Conformal deformation of a Riemannian metric to constant scalar curvature*; [Lee & Parker 1987](https://doi.org/10.1090/s0273-0979-1987-15514-5), *The Yamabe problem*; [Aubin 1982](https://doi.org/10.1007/978-1-4612-5734-9), *Nonlinear Analysis on Manifolds. Monge-Ampère Equations*; [Yamabe 1960](https://doi.org/10.18910/8577), *On a deformation of Riemannian structures on compact manifolds*; [Hebey 2000](https://doi.org/10.1090/cln/005), *Nonlinear Analysis on Manifolds: Sobolev Spaces and Inequalities*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*


### Aubin's Almost-Sharp Sobolev Inequality and Subcritical Compactness

`PaperLib.Geometry.Riemannian.Yamabe.AubinSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/Yamabe/AubinSobolev.lean) · 10 public theorems · 0 definitions · 1,399 lines

On a compact smooth boundaryless Riemannian manifold `(M, g)` of dimension `n = finrank ℝ E > 2`, let `pₙ = TauCeti.Yamabe.criticalExponent n = 2n / (n - 2)`, `aₙ = TauCeti.Yamabe.conformalCoefficient n = 4(n - 1) / (n - 2)`, and `Y(Sⁿ) = TauCeti.Yamabe.sphereYamabeConstant n` denote the Yamabe constant of the round sphere. This module establishes:

1. **Orthonormalized chart distortion** (`exists_orthonormalChart_distortion`): around every point `p ∈ M`, a coordinate diffeomorphism `ψ_p = (extChartAt I p).symm ∘ A_p` from an open ball in `ℝⁿ` with `1 - δ ≤ J_p ≤ 1 + δ` and `‖fderiv ℝ (w ∘ ψ_p) y‖ ≤ (1 + δ) ‖mgradient I w (ψ_p y)‖`.
2. **Quadratic smooth partition of unity** (`exists_quadratic_smoothPartitionOfUnity`): smooth functions `η_i` subordinate to a finite open cover with `∑_i η_i² = 1`.
3. **Aubin's `(1 + ε)`-Sobolev inequality** (`exists_aubin_sobolev_smooth`, `exists_aubin_sobolev_sobolevH1`), together with `H¹(M) ↪ L^q(M)` for `1 ≤ q ≤ pₙ` (`memLp_criticalExponent_of_sobolevH1`, `memLp_of_le_criticalExponent`) and the global critical Sobolev bound (`exists_critical_sobolev_bound_sobolevH1`).
4. **`L^q` continuity and subcritical Rellich–Kondrachov compactness**: continuity of `u ↦ eLpNorm (toLp u) (ofReal q) dV` and `u ↦ ∫ |toLp u|^q dV` for `1 ≤ q ≤ pₙ` (`continuous_eLpNorm_of_le_criticalExponent`, `continuous_integral_abs_rpow_of_le_criticalExponent`), and weak `H¹` / strong `L²` / strong `L^q` / a.e. subsequence extraction for bounded sequences in `H¹(M)` when `1 ≤ q < pₙ` (`exists_subseq_tendsto_weak_and_Lp_of_bounded`).

**Main results**

- `PaperLib.ConformalGeometry.exists_orthonormalChart_distortion`
- `PaperLib.ConformalGeometry.exists_quadratic_smoothPartitionOfUnity`
- `PaperLib.ConformalGeometry.exists_aubin_sobolev_smooth`
- `PaperLib.ConformalGeometry.memLp_criticalExponent_of_sobolevH1`
- `PaperLib.ConformalGeometry.memLp_of_le_criticalExponent`
- `PaperLib.ConformalGeometry.exists_aubin_sobolev_sobolevH1`
- `PaperLib.ConformalGeometry.exists_critical_sobolev_bound_sobolevH1`
- `PaperLib.ConformalGeometry.continuous_eLpNorm_of_le_criticalExponent`
- `PaperLib.ConformalGeometry.continuous_integral_abs_rpow_of_le_criticalExponent`
- `PaperLib.ConformalGeometry.exists_subseq_tendsto_weak_and_Lp_of_bounded`

**Literature-linked results**

- *theorem, close match* — Proves local orthonormalized chart distortion, quadratic smooth partitions of unity, Aubin's (1+epsilon)-Sobolev inequality on C^infty(M) and H^1(M), critical and subcritical L^q embeddings and continuity, and subcritical Rellich-Kondrachov compactness. (10 declarations; Aubin 1982; Lee & Parker 1987; Hebey 2000)

**Sources**: [Aubin 1982](https://doi.org/10.1007/978-1-4612-5734-9), *Nonlinear Analysis on Manifolds. Monge-Ampère Equations*; [Lee & Parker 1987](https://doi.org/10.1090/s0273-0979-1987-15514-5), *The Yamabe problem*; [Hebey 2000](https://doi.org/10.1090/cln/005), *Nonlinear Analysis on Manifolds: Sobolev Spaces and Inequalities*


### Elliptic Bootstrap and Positivity for Subcritical and Critical Conformal Equations

`PaperLib.Geometry.Riemannian.Yamabe.EllipticBootstrap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/Yamabe/EllipticBootstrap.lean) · 2 public theorems · 6 definitions · 1,499 lines

This module proves Hopf's strong minimum principle and $C^\infty$ elliptic regularity with strict positivity under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) for nonnegative nontrivial $H^1(M)$ weak solutions of subcritical and critical Yamabe-type semilinear elliptic equations on closed connected smooth Riemannian manifolds $(M, g)$ of dimension $n > 2$, building on `PaperLib.Geometry.Riemannian.Yamabe.SchauderBootstrap`.

**Main results**

- `PaperLib.ConformalGeometry.eq_zero_or_forall_pos_of_contMDiff_two_laplaceBeltrami_le`: Hopf strong minimum principle on connected boundaryless smooth Riemannian manifolds.
- `PaperLib.ConformalGeometry.exists_smooth_pos_of_weak_yamabe_subcritical_or_critical`: smooth strictly positive classical solutions from nonnegative nontrivial $H^1(M)$ weak solutions of $a_n D(u, \varphi) + \int_M R_g u \varphi \, dV_g = \lambda \int_M u^{p-1} \varphi \, dV_g$ for $2 < p \le p_n = 2n/(n-2)$, assuming the global critical Sobolev bound on $(M, g)$.

**Literature-linked results**

- *theorem, close match* — Hopf strong minimum principle on connected boundaryless Riemannian manifolds and C^infty regularity with strict positivity for nonnegative nontrivial H^1 weak solutions of subcritical and critical Yamabe equations. (2 declarations; Gilbarg & Trudinger 2001; Lee & Parker 1987; Aubin 1976)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Lee & Parker 1987](https://doi.org/10.1090/s0273-0979-1987-15514-5), *The Yamabe problem*; [Aubin 1976](https://doi.org/10.4310/jdg/1214433725), *Problèmes isopérimétriques et espaces de Sobolev*


### Euclidean `C¹` Regularity and Inductive Divergence-Form Schauder Bootstrap

`PaperLib.Geometry.Riemannian.Yamabe.SchauderBootstrap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/Yamabe/SchauderBootstrap.lean) · 5 public theorems · 2 definitions · 1,077 lines

This module establishes Euclidean weak-to-classical $C^1$ regularity and the inductive $C^{k,\alpha}_{\mathrm{loc}} \to C^{k+1,\alpha}_{\mathrm{loc}}$ ($k \ge 1$, $0 < \alpha < 1$) Schauder bootstrap for second-order divergence-form uniformly elliptic equations with smooth coefficients on open Euclidean domains, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.ConformalGeometry.contDiffOn_one_of_hasWeakFDerivOn`: $C^1$ regularity on an open Euclidean domain from a $W^{1,2}$ function admitting continuous value and weak-gradient representatives.
- `PaperLib.ConformalGeometry.exists_holderOnWith_iteratedFDeriv_of_contDiffOn_succ`: any $C^{k+1}$ map on an open domain has locally $\alpha$-Hölder $k$-th iterated Fréchet derivative for every $0 \le \alpha \le 1$.
- `PaperLib.ConformalGeometry.energyFormH1_eq_integral_w1p0_of_testFunction`: density extension of the weak divergence-form identity from test functions $\mathcal{D}(B, \mathbb{R})$ to $W_0^{1,2}(B)$.
- `PaperLib.ConformalGeometry.energyFormH1_restrictL_ofTestFunctionₗ`: compatibility of `energyFormH1` with `W1p.restrictL` and `TestFunction.monoCLM`.
- `PaperLib.ConformalGeometry.exists_contDiffOn_succ_of_energyFormH1`: inductive $C^{k,\alpha}_{\mathrm{loc}} \to C^{k+1,\alpha}_{\mathrm{loc}}$ ($k \ge 1$) Schauder bootstrap for divergence-form uniformly elliptic equations with smooth coefficients.

**Literature-linked results**

- *theorem, close match* — Proves C^1 weak-to-classical regularity, local Holder regularity of C^{k+1} iterated derivatives, W_0^{1,2} density and restriction identities for divergence-form energy, and the inductive C^{k,alpha} Schauder bootstrap. (5 declarations; Gilbarg & Trudinger 2001; Lee & Parker 1987)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Lee & Parker 1987](https://doi.org/10.1090/s0273-0979-1987-15514-5), *The Yamabe problem*


### Trudinger–Aubin Subcritical Compactness and Aubin's Yamabe Theorem

`PaperLib.Geometry.Riemannian.Yamabe.SubcriticalCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/Yamabe/SubcriticalCompactness.lean) · 4 public theorems · 0 definitions · 1,395 lines

On a compact connected smooth boundaryless Riemannian manifold `(M, g)` of dimension `n = finrank ℝ E > 2`, let `pₙ = criticalExponent n = 2n / (n - 2)`, `aₙ = conformalCoefficient n = 4(n - 1) / (n - 2)`, `Y(Sⁿ) = sphereYamabeConstant n`, and `Y(M, [g]) = yamabeInvariant I M`. Building on `PaperLib.Geometry.Riemannian.Yamabe.SubcriticalMinimizers`, `AubinSobolev`, `EllipticBootstrap`, and `YamabeConformal`, this module proves under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Upper semicontinuity of `subcriticalYamabeInf` as `p ↑ pₙ`** (`eventually_subcriticalYamabeInf_lt`): for every `δ > 0`, `μ_p(M, g) < Y(M, [g]) + δ` for all `p < pₙ` sufficiently close to `pₙ`.
2. **Trudinger–Aubin strict-inequality compactness theorem** (`exists_smooth_pos_yamabe_minimizer_of_lt_sphereYamabeConstant`): if `Y(M, [g]) < Y(Sⁿ)`, then there exists an everywhere-positive smooth minimizer `u ∈ C^∞(M)` with `yamabeQuotient I u = Y(M, [g])` solving `L_g u = Y(M, [g]) u^{pₙ - 1}`.
3. **Metric-level constant scalar curvature corollaries** (`exists_rescale_const_scalarCurvature_of_yamabeInvariant_lt_sphereYamabeConstant`, `exists_rescale_const_scalarCurvature_of_yamabeInvariant_nonpos`): if `Y(M, [g]) < Y(Sⁿ)`—and in particular whenever `Y(M, [g]) ≤ 0` (Trudinger's theorem)—then `g` admits a smooth positive conformal rescaling of constant scalar curvature `Y(M, [g])`.

**Main results**

- In `namespace PaperLib.ConformalGeometry`:
- `eventually_subcriticalYamabeInf_lt`
- `exists_smooth_pos_yamabe_minimizer_of_lt_sphereYamabeConstant`
- `exists_rescale_const_scalarCurvature_of_yamabeInvariant_lt_sphereYamabeConstant`
- `exists_rescale_const_scalarCurvature_of_yamabeInvariant_nonpos`

**Sources**: [Lee & Parker 1987](https://doi.org/10.1090/s0273-0979-1987-15514-5), *The Yamabe problem*; [Aubin 1982](https://doi.org/10.1007/978-1-4612-5734-9), *Nonlinear Analysis on Manifolds. Monge-Ampère Equations*; [Hebey 2000](https://doi.org/10.1090/cln/005), *Nonlinear Analysis on Manifolds: Sobolev Spaces and Inequalities*


### Trudinger–Aubin Subcritical Yamabe Minimizers

`PaperLib.Geometry.Riemannian.Yamabe.SubcriticalMinimizers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/Yamabe/SubcriticalMinimizers.lean) · 20 public theorems · 3 definitions · 1,193 lines

On a nonempty compact smooth boundaryless Riemannian manifold `(M, g)` of dimension `n = finrank ℝ E > 2`, let `aₙ = conformalCoefficient n = 4(n - 1)/(n - 2)` and `pₙ = criticalExponent n = 2n/(n - 2)`. For `u ∈ H¹(M)` and subcritical exponent `2 < p < pₙ`, this module defines:

- the **conformal energy** `conformalEnergy I u = aₙ D(u, u) + ∫ R_g (toLp u)² dV`,
- the **subcritical Yamabe quotient** `subcriticalYamabeQuotient I p u = conformalEnergy I u / (∫ |toLp u|^p dV)^{2/p}`, and
- the **subcritical Yamabe infimum** `subcriticalYamabeInf I M p = sInf { subcriticalYamabeQuotient I p u | toLp u ≠ 0 }`,

**Main definitions**

- `PaperLib.ConformalGeometry.conformalEnergy`
- `PaperLib.ConformalGeometry.subcriticalYamabeQuotient`
- `PaperLib.ConformalGeometry.subcriticalYamabeInf`

**Main results**

- `PaperLib.ConformalGeometry.conformalEnergy_ofSmooth`
- `PaperLib.ConformalGeometry.conformalEnergy_ofSmooth_eq_integral_mul_conformalLaplacian`
- `PaperLib.ConformalGeometry.conformalEnergy_smul`
- `PaperLib.ConformalGeometry.conformalEnergy_absH1_le`
- `PaperLib.ConformalGeometry.conformalEnergy_le_of_tendsto_weak_and_toLp`
- `PaperLib.ConformalGeometry.subcriticalYamabeQuotient_smul`
- `PaperLib.ConformalGeometry.subcriticalYamabeQuotient_ofSmooth_critical`
- `PaperLib.ConformalGeometry.integral_sq_le_of_integral_rpow_eq_one`
- `PaperLib.ConformalGeometry.bddBelow_subcriticalYamabeQuotient`
- `PaperLib.ConformalGeometry.neg_mul_rpow_le_subcriticalYamabeInf`
- `PaperLib.ConformalGeometry.subcriticalYamabeInf_eq_sInf_unit_sphere`
- `PaperLib.ConformalGeometry.subcriticalYamabeInf_le_subcriticalYamabeQuotient`
- `PaperLib.ConformalGeometry.exists_weak_subcritical_yamabe_minimizer`
- `PaperLib.ConformalGeometry.exists_smooth_pos_subcritical_yamabe_minimizer`

**Sources**: [Lee & Parker 1987](https://doi.org/10.1090/s0273-0979-1987-15514-5), *The Yamabe problem*; [Aubin 1982](https://doi.org/10.1007/978-1-4612-5734-9), *Nonlinear Analysis on Manifolds. Monge-Ampère Equations*; [Hebey 2000](https://doi.org/10.1090/cln/005), *Nonlinear Analysis on Manifolds: Sobolev Spaces and Inequalities*


### The Conformal Yamabe Invariant, Trichotomy, and Orbifold Riemannian Metrics

`PaperLib.Geometry.Riemannian.YamabeConformal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/YamabeConformal.lean) · 30 public theorems · 8 definitions · 1,484 lines

Flags: 1 formalization caveat

Develops the conformal Yamabe invariant on closed Riemannian manifolds and equivariant Riemannian metrics on Satake orbifold charts under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Defines `PaperLib.ConformalGeometry.yamabeInvariant` as the infimum of the Yamabe quotient over nonzero `C¹` functions and proves equality with the infimum over everywhere-positive `C^∞` functions via smooth positive regularization and partition-of-unity mollification.
- Derives conformal invariance (`yamabeInvariant_eq_of_mem_conformalClass`), Aubin's sphere upper bound (`yamabeInvariant_le_sphereYamabeConstant`), the scalar curvature sign trichotomy, `L^{n/2}` negative-part lower bound, nonpositive conformal uniqueness, and closed-manifold Tashiro rigidity bridges.
- Exhibits closed manifold witnesses of all three Yamabe signs: round spheres (`> 0`), the flat three-torus `S¹ × S¹ × S¹` (`= 0`), and compact hyperbolic manifolds (`< 0`).
- Defines `PaperLib.ConformalGeometry.OrbifoldRiemannianMetric` on `PaperLib.Geometry.OrbifoldChart`, its functorial pullbacks along smooth equivariant `PaperLib.Geometry.OrbifoldChartEmbedding`s, Euclidean witnesses, and `Equiv.Perm (Fin 2)` (`ℤ/2ℤ`)-invariant reflection-chart metrics on the half-line (`PaperLib.Geometry.OrbifoldChart.halfLineReflection` at radii `1` and `1 / 2`).

**Main declarations**

- `PaperLib.ConformalGeometry.yamabeInvariant`, `PaperLib.ConformalGeometry.sInf_yamabeQuotient_eq_sInf_smooth_pos`, `PaperLib.ConformalGeometry.yamabeInvariant_eq_of_mem_conformalClass`, `PaperLib.ConformalGeometry.yamabeInvariant_le_sphereYamabeConstant`.
- Scalar curvature sign trichotomy & `L^{n/2}` bound: `yamabeInvariant_pos_of_scalarCurvature_pos`, `yamabeInvariant_nonneg_of_scalarCurvature_nonneg`, `yamabeInvariant_nonpos_of_integral_scalarCurvature_nonpos`, `yamabeInvariant_neg_of_integral_scalarCurvature_neg`, `yamabeInvariant_eq_zero_of_scalarCurvature_eq_zero`, `neg_integral_scalarCurvature_negPart_rpow_le_yamabeInvariant`.
- Uniqueness & rigidity: `sign_yamabeInvariant_of_conformalLaplacian_eq_mul`, `yamabeInvariant_eq_const_of_scalarCurvature_nonpos_rescale`, `eq_of_mem_conformalClass_of_scalarCurvature_nonpos_of_volume_eq`, `laplaceBeltrami_eq_zero_of_compact_tracelessHessian`, `eq_const_of_compact_tracelessHessian`, `exists_riemannianIsometry_euclideanSpace_of_closed_tracelessHessian`.
- Sign witnesses: `yamabeInvariant_sphere_pos`, `yamabeInvariant_torus3_eq_zero`, `yamabeInvariant_hyperbolic_eq`, `yamabeInvariant_hyperbolic_neg`.
- Orbifold metrics: `OrbifoldRiemannianMetric`, `.pullback`, `.pullback_id`, `.pullback_comp`, `.euclidean`, `.halfLineZMod2Euclidean`, `.halfLineSubZMod2Euclidean`.

**Sources**: [Schoen 1984](https://doi.org/10.4310/jdg/1214439291), *Conformal deformation of a Riemannian metric to constant scalar curvature*; [Lee & Parker 1987](https://doi.org/10.1090/s0273-0979-1987-15514-5), *The Yamabe problem*; [Aubin 1982](https://doi.org/10.1007/978-1-4612-5734-9), *Nonlinear Analysis on Manifolds. Monge-Ampère Equations*; [Hebey 2000](https://doi.org/10.1090/cln/005), *Nonlinear Analysis on Manifolds: Sobolev Spaces and Inequalities*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*


### Affine Killing Vector Fields and Yano's Integral Formula

`PaperLib.Geometry.Riemannian.YanoIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/YanoIntegral.lean) · 41 public theorems · 3 definitions · 978 lines

This module develops affine Killing vector fields (infinitesimal affine transformations), the pointwise squared Hilbert–Schmidt norm of the Levi-Civita covariant derivative, Yano's 1952 pointwise divergence identity, and Yano's global integral formula and conformal rigidity theorems on closed Riemannian manifolds:

1. **Affine Killing vector fields**: smooth vector fields `V` along which the Lie derivative of the Levi-Civita connection vanishes (`[V, ∇_X Y] = ∇_{[V, X]} Y + ∇_X [V, Y]`), their real vector-space closure, tensorial equivalence to `lieDerivConnTensor I V = 0`, inclusion of Killing vector fields, parallelism `∇(𝓛_V g) = 0`, and Yano's conformal-affine integrability `dσ = 0` in dimension `n ≥ 1`.
2. **Covariant-derivative Hilbert–Schmidt norm `covDerivSqNorm`**: basis independence, nonnegativity, vanishing characterization `|∇V|² = 0 ↔ ∇V = 0`, trace Cauchy–Schwarz inequality `(div V)² ≤ n |∇V|²`, and smoothness/continuity for smooth vector fields.
3. **Yano's pointwise divergence identity and integral formula (1952)**: `div(∇_V V - (div V) V) = Ric(V, V) + (1 / 2) |𝓛_V g|² - |∇V|² - (div V)²`, its vanishing integral on compact boundaryless Riemannian manifolds, and Yano's conformal parallel and vanishing corollaries under nonpositive or strictly negative Ricci curvature.
4. **Euclidean benchmarks**: affine-linear vector fields on flat inner-product spaces, an anisotropic linear vector field on `EuclideanSpace ℝ (Fin 2)` separating affine Killing fields from conformal Killing fields, and quadratic and Kelvin vector fields on `EuclideanSpace ℝ (Fin 2)` that are not affine Killing.

**Main declarations**

- `TauCeti.Manifold.IsAffineKillingField`, `TauCeti.Manifold.isAffineKillingField_iff`, `TauCeti.Manifold.isAffineKillingField_zero`, `TauCeti.Manifold.IsAffineKillingField.add`, `TauCeti.Manifold.IsAffineKillingField.neg`, `TauCeti.Manifold.IsAffineKillingField.sub`, `TauCeti.Manifold.IsAffineKillingField.const_smul`: affine Killing vector fields and real vector-space closure.
- `TauCeti.Manifold.isAffineKillingField_iff_lieDerivConnTensor_eq_zero`, `TauCeti.Manifold.IsKillingField.isAffineKillingField`, `TauCeti.Manifold.IsAffineKillingField.derivBilinearTensor_lieDerivMetric_eq_zero`, `TauCeti.Manifold.IsAffineKillingField.mvfderiv_divergence_eq_zero`, `IsConformalKillingFieldWith.mvfderiv_conformalFactor_eq_zero_of_isAffineKillingField`, `TauCeti.Manifold.IsConformalKillingField.isHomotheticField_of_isAffineKillingField`: curvature characterization, parallelism of `𝓛_V g`, and Yano's conformal-affine integrability.
- `TauCeti.Manifold.covDerivSqNorm`, `TauCeti.Manifold.covDerivSqNorm_eq_sum`, `TauCeti.Manifold.covDerivSqNorm_eq_zero_iff`, `TauCeti.Manifold.divergence_sq_le_finrank_mul_covDerivSqNorm`, `TauCeti.Manifold.contMDiff_covDerivSqNorm`, `TauCeti.Manifold.continuous_covDerivSqNorm`: pointwise squared Hilbert–Schmidt norm of `∇V` and trace Cauchy–Schwarz inequality.
- `TauCeti.Manifold.divergence_leviCivita_self_sub_divergence_smul`, `TauCeti.Manifold.integral_yano_formula`, `TauCeti.Manifold.IsConformalKillingField.leviCivitaConnection_eq_zero_of_ricciTensor_nonpos`, `TauCeti.Manifold.IsConformalKillingField.eq_zero_of_ricciTensor_neg`: Yano's pointwise divergence identity, 1952 integral formula, and conformal parallel/vanishing theorems.
- `TauCeti.Manifold.isAffineKillingField_affineLinear_model_space`, `TauCeti.Manifold.euclideanAnisotropicLinearCLM`, `TauCeti.Manifold.euclideanAnisotropicLinearCLM_def`, `TauCeti.Manifold.euclideanAnisotropicLinearCLM_apply`, `TauCeti.Manifold.euclideanAnisotropicLinearCLM_apply_zero`, `TauCeti.Manifold.euclideanAnisotropicLinearCLM_apply_one`, `TauCeti.Manifold.isAffineKillingField_euclideanAnisotropicLinear`, `TauCeti.Manifold.not_isConformalKillingField_euclideanAnisotropicLinear`, `TauCeti.Manifold.exists_isAffineKillingField_not_isConformalKillingField_euclideanSpace`, `TauCeti.Manifold.not_isAffineKillingField_euclideanQuadratic`, `TauCeti.Manifold.not_isAffineKillingField_euclideanKelvin`: Euclidean witnesses.

**Sources**: [Yano & Bochner 1954](https://doi.org/10.1515/9781400882205), *Curvature and Betti Numbers*; [Bochner 1948](https://doi.org/10.2307/1969287), *Curvature and Betti Numbers*; [Petersen 1998](https://doi.org/10.1007/978-1-4757-6434-5), *Riemannian Geometry*


### Volume-Normalized Ricci Flow, Gradient Lie Derivatives, and Zonal Harmonics on $S^3$

`PaperLib.Geometry.Riemannian.ZonalSphereHarmonics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/ZonalSphereHarmonics.lean) · 25 public theorems · 3 definitions · 755 lines

Flags: 1 formalization caveat

This module develops three reusable components for Ricci flow and spectral analysis on spheres:

1. **Volume-normalized Ricci flow (`RiemannianGeometry`)**:
- `RiemannianGeometry.averageScalarCurvature`: the volume-averaged scalar curvature `r_g = (∫_M R_g dV_g) / Vol(M, g)` on a compact Riemannian manifold.
- `RiemannianGeometry.IsNormalizedRicciFlowOn`: the volume-normalized Ricci flow PDE `∂_t g(t) = -2 Ric_{g(t)} + (2 / n) r_{g(t)} g(t)`.
- `RiemannianGeometry.isNormalizedRicciFlowOn_const_of_einstein`: any constant Einstein metric with positive volume and positive dimension solves the volume-normalized Ricci flow.
2. **Lie derivative of gradient vector fields and Obata equation on `S^n` (`RiemannianGeometry`)**:
- `RiemannianGeometry.lieDerivMetric_mgradient_of_eq_inner`: `ℒ_{grad f} g = 2 Hess_g f` for a `ContMDiffRiemannianMetric` matching the installed `RiemannianBundle`.
- `RiemannianGeometry.hessian_height_sphere` and `RiemannianGeometry.lieDerivMetric_mgradient_height_sphere`: on the round unit sphere `S^n`, height functions `q ↦ ⟪a, q⟫` satisfy `Hess(h_a) = -h_a g` and `ℒ_{grad h_a} g = -2 h_a g`.
3. **Zonal spherical harmonics on `S^3` and polar radial Laplacian (`MvPolynomial` & `RiemannianGeometry`)**:
- `MvPolynomial.homogenizedChebyshev`: homogenized Chebyshev polynomials of the second kind `H_ℓ ∈ ℝ[X₀, X₁, X₂, X₃]`.
- `MvPolynomial.homogenizedChebyshev_mem_harmonicSubmodule`: `H_ℓ ∈ harmonicSubmodule (Fin 4) ℝ ℓ`.
- `MvPolynomial.eval_homogenizedChebyshev_polar`: polar evaluation `H_ℓ(sin ξ u₀, sin ξ u₁, sin ξ u₂, cos ξ) = sin((ℓ + 1) ξ) / sin ξ`.
- `MvPolynomial.laplaceBeltrami_homogenizedChebyshev_sphere`: spherical eigenvalue `Δ_{S³} H_ℓ = -ℓ (ℓ + 2) H_ℓ`.
- `RiemannianGeometry.laplaceBeltrami_zonal_sphere_fin_four` and `RiemannianGeometry.laplaceBeltrami_arccos_sphere_fin_four`: polar radial Laplace–Beltrami formula `Δ_{S³}(g(q₃)) = w''(ξ) + 2 cot ξ · w'(ξ)` where `w(θ) = g(cos θ)`, together with concrete witnesses for `ℓ = 0, 1, 2, 3`.

**Public declarations** (extracted from source; the module docstring lists none)

`averageScalarCurvature`, `averageScalarCurvature_def`, `averageScalarCurvature_eq_const`, `IsNormalizedRicciFlowOn`, `isNormalizedRicciFlowOn_iff`, `IsNormalizedRicciFlowOn.mono`, `isNormalizedRicciFlowOn_const_of_einstein`, `lieDerivMetric_mgradient_of_eq_inner`, `hessian_height_sphere`, `lieDerivMetric_mgradient_height_sphere`, `homogenizedChebyshev`, `homogenizedChebyshev_def`, `homogenizedChebyshev_zero`, `homogenizedChebyshev_one`, `homogenizedChebyshev_succ_succ`, `pderiv_three_homogenizedChebyshev`, `homogenizedChebyshev_isHomogeneous`, `laplacian_homogenizedChebyshev`, `homogenizedChebyshev_mem_harmonicSubmodule`, `eval_homogenizedChebyshev_polar`, `laplaceBeltrami_homogenizedChebyshev_sphere`, `laplaceBeltrami_zonal_sphere_fin_four`, `laplaceBeltrami_arccos_sphere_fin_four`, `laplaceBeltrami_homogenizedChebyshev_zero`, `laplaceBeltrami_homogenizedChebyshev_one`, `laplaceBeltrami_homogenizedChebyshev_two`, `laplaceBeltrami_homogenizedChebyshev_three`, `isNormalizedRicciFlowOn_sphereRoundMetric`

**Sources**: [Hamilton 1982](https://doi.org/10.4310/jdg/1214436922), *Three-manifolds with positive Ricci curvature*; [Chow & Knopf 2004](https://doi.org/10.1090/surv/110), *The Ricci Flow: An Introduction*; [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*


