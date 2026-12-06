# Finite Element — WeakGalerkin – WhitneyForm

Area `PaperLib.NumericalAnalysis.FiniteElement` of DeepMind's PaperLib: 256 modules, 11,497 public theorems, 2,580 definitions. This file is part 4 of 4 (10 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `WeakGalerkin/AveragedTaylor` | 16 | Star-Ball-Convex Polygonal Elements, Sobolev Seminorms, and Averaged Taylor Polynomials |
| `WeakGalerkin/BubbleStability` | 18 | Auto-Stabilized Bubbles, Separated Edge Lines, and Gradient Stability in Weak Galerkin |
| `WeakGalerkin/CellProjection` | 26 | Interior and Edge $L^2$-Orthogonal Polynomial Projections for Weak Galerkin Elements |
| `WeakGalerkin/DiscreteGradientNorm` | 1 | Cell-Wise Discrete Weak Gradient Norm Equivalence on Nonconvex Polygonal Elements |
| `WeakGalerkin/DupontScott` | 4 | Dupont–Scott Averaged Taylor Remainder Bounds on Star-Ball-Convex Polygons |
| `WeakGalerkin/PolygonalApproximation` | 4 | Polynomial Approximation and Weak Galerkin Projection Bounds on Star-Ball-Convex Polygons |
| `WeakGalerkin/PolygonalElement` | 37 | Simple Planar Polygonal Elements, Boundary Integrals, and Star-Ball Estimates |
| `WeakGalerkin/WeakGradient` | 40 | Weak Functions, Discrete Weak Gradients, and Commuting Projections |
| `WhitneyDeRham` | 22 | One-Dimensional Whitney Mixed Finite Element De Rham Complex and Discrete Hodge Laplacian |
| `WhitneyForm` | 87 | Whitney Forms, Simplicial Cochains, Barycentric Face Vectors, and Discrete de Rham Complexes |

### Star-Ball-Convex Polygonal Elements, Sobolev Seminorms, and Averaged Taylor Polynomials

`PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.AveragedTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/WeakGalerkin/AveragedTaylor.lean) · 16 public theorems · 6 definitions · 799 lines

Flags: 1 formalization caveat

This module develops star-ball-convex polygonal element geometry, higher-order Sobolev seminorms on polygonal interiors, and ball-averaged Taylor polynomials on `EuclideanSpace ℝ (Fin 2)`:

1. **Star-ball-convex polygonal elements**: `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.PolygonalElement.openInterior` and `IsStarBallConvex` (`B(x₀, ρ h_T) ⊆ T° ⊆ B(x₀, h_T)` with star-convexity of `T°` from every point of the inscribed ball), together with `IsStarBallConvex.of_convex` and diameter bounds.
2. **Higher-order Sobolev seminorms**: `sobolevTopSeminormSq` on `TauCeti.Wkp volume T.openInterior 2 (m + 1)` and `sobolevSeminormSqOfContDiff` for classical `C^{m+1}` functions, bridged via `sobolevTopSeminormSq_eq_sobolevSeminormSqOfContDiff`.
3. **Ball-averaged Taylor polynomial**: `avgTaylorPoly x₀ hT ρ m f` of degree `m`, membership `avgTaylorPoly_mem_polyFunSubmodule`, and directional derivative commute `fderiv_avgTaylorPoly_eq`.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.PolygonalElement.openInterior`, `IsStarBallConvex`, `sobolevTopSeminormSq`, `sobolevSeminormSqOfContDiff`, `sobolevTopSeminormSq_eq_sobolevSeminormSqOfContDiff`, `avgTaylorPoly`, `avgTaylorPoly_mem_polyFunSubmodule`, `fderiv_avgTaylorPoly_eq`.

**Sources**: [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Cicuttin, Ern & Pignet 2021](https://doi.org/10.1007/978-3-030-81477-9), *Hybrid High-Order Methods*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*


### Auto-Stabilized Bubbles, Separated Edge Lines, and Gradient Stability in Weak Galerkin

`PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.BubbleStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/WeakGalerkin/BubbleStability.lean) · 18 public theorems · 3 definitions · 943 lines

This module develops auto-stabilized interior and nonconvex edge polynomial bubble functions and cell-wise gradient stability on simple planar polygonal finite elements `T : PolygonalElement N` (`3 ≤ N`):

1. **Auto-stabilized interior and nonconvex edge bubbles**: `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.interiorBubble` (degree `2 * N`, vanishing on `∂T` and strictly positive on `B(x₀, ρ h_T / 2)`), `nonconvexEdgeBubble` (degree `2 * N - 2`, vanishing on all edges `e_j` with `j ≠ i`), and `HasSeparatedEdgeLines poly hT δ`.
2. **Cell-wise gradient stability (Wang 2025, Lemma 4.1)**: `exists_cell_grad_le_discreteWeakGrad` bounding `‖∇v_0‖_{T°}^2 ≤ C ‖∇_{w,r,T} v‖_{T°}^2` uniformly in `r ≥ 2 * N + k - 1` for `v_0 ∈ P_k(ℝ²)` without convexity assumptions on `T`.
3. **Non-vacuity witness**: `hasSeparatedEdgeLines_dartPolygon` verifying separated edge lines on the nonconvex 4-vertex dart quadrilateral `dartPolygon`.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.interiorBubble`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.interiorBubble_mem_polyFunSubmodule`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.continuous_interiorBubble`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.interiorBubble_eq_zero_on_edge`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.pow_le_interiorBubble_of_mem_half_ball`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.interiorBubble_pos_on_half_ball`.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.nonconvexEdgeBubble`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.nonconvexEdgeBubble_mem_polyFunSubmodule`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.continuous_nonconvexEdgeBubble`, `nonconvexEdgeBubble_eq_zero_on_edge_of_ne`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.HasSeparatedEdgeLines`.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.mul_mem_polyFunSubmodule`, `edgeSet_subset_closedBall_of_starBallRegular`, `normEdgeLinear_sq_le_four_of_mem_closedBall`.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.exists_cell_grad_le_discreteWeakGrad`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.hasSeparatedEdgeLines_dartPolygon`.

**Sources**: [Cicuttin, Ern & Pignet 2021](https://doi.org/10.1007/978-3-030-81477-9), *Hybrid High-Order Methods*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Wang 2025](https://doi.org/10.1016/j.cam.2025.116572), *Auto-stabilized weak Galerkin finite element methods on polytopal meshes without convexity constraints*; [Ye & Zhang 2019](https://doi.org/10.1016/j.cam.2019.112699), *A stabilizer-free weak Galerkin finite element method on polytopal meshes*; [Al-Taweel & Wang 2019](https://doi.org/10.1016/j.apnum.2019.10.009), *A note on the optimal degree of the weak gradient of the stabilizer free weak Galerkin finite element method*; [Mu, Wang & Ye 2015](https://doi.org/10.4208/ijnam.v12.n1.p31), *Weak Galerkin Finite Element Methods on Polytopal Meshes*


### Interior and Edge $L^2$-Orthogonal Polynomial Projections for Weak Galerkin Elements

`PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.CellProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/WeakGalerkin/CellProjection.lean) · 26 public theorems · 12 definitions · 893 lines

This module develops element-interior and edge $L^2$-orthogonal polynomial projection operators on simple planar polygonal finite elements `T : PolygonalElement N`:

1. **Scalar and vector $L^2(T^\circ)$ projections**: `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.cellScalarInner`, `cellScalarNormSq`, `ScalarPolyCell`, `scalarProjCell`, `inner_scalarProjCell_eq`, `cellScalarNormSq_sub_scalarProjCell_le`, `vecProjCell`, `inner_vecProjCell_eq`, `eq_vecProjCell`, `cellVecNormSq_sub_vecProjCell_le`, and the commuting projection identity `discreteWeakGrad_ofFun_eq_vecProjCell`.
2. **Edge $L^2(e_i)$ polynomial projection**: affine coordinate `edgeCoord T i`, affine/segment polynomial composition lemmas `affine_comp_mem_polyFunSubmodule` and `polyFunSubmodule_comp_segment_mem_degreeLE`, orthogonal edge projection `edgeProj T i q u`, `edgeProj_mem_polyFunSubmodule`, `edgeIntegral_edgeProj_mul_eq`, `edgeIntegral_sub_edgeProj_sq_le`, and `edgeProj_eq_self_on_edge`.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.cellScalarInner`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.cellScalarNormSq`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.ScalarPolyCell`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.scalarProjCell`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.inner_scalarProjCell_eq`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.cellScalarNormSq_sub_scalarProjCell_le`.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.vecProjCell`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.inner_vecProjCell_eq`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.eq_vecProjCell`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.cellVecNormSq_sub_vecProjCell_le`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.discreteWeakGrad_ofFun_eq_vecProjCell`.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.edgeCoord`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.affine_comp_mem_polyFunSubmodule`, `polyFunSubmodule_comp_segment_mem_degreeLE`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.edgeProj`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.edgeProj_mem_polyFunSubmodule`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.edgeIntegral_edgeProj_mul_eq`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.edgeIntegral_sub_edgeProj_sq_le`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.edgeProj_eq_self_on_edge`.

**Sources**: [Cicuttin, Ern & Pignet 2021](https://doi.org/10.1007/978-3-030-81477-9), *Hybrid High-Order Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Wang & Ye 2012](https://doi.org/10.1016/j.cam.2012.10.003), *A weak Galerkin finite element method for second-order elliptic problems*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Mu, Wang & Ye 2015](https://doi.org/10.4208/ijnam.v12.n1.p31), *Weak Galerkin Finite Element Methods on Polytopal Meshes*


### Cell-Wise Discrete Weak Gradient Norm Equivalence on Nonconvex Polygonal Elements

`PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.DiscreteGradientNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/WeakGalerkin/DiscreteGradientNorm.lean) · 1 public theorems · 2 definitions · 1,391 lines

This module establishes the two-sided cell-wise equivalence between the discrete weak gradient norm `‖∇_{w,r,T} v‖_{T°}^2` and the discrete $H^1$ seminorm `‖∇v_0‖_{T°}^2 + h_T^{-1} ‖v_0 - v_b‖_{∂T}^2` on simple planar polygonal finite elements `T : PolygonalElement N` (`3 ≤ N`) without convexity constraints (Wang 2025, Lemma 4.2):

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.exists_cell_discreteWeakGrad_equiv`: assuming `IsStarBallRegular` and `HasSeparatedEdgeLines T.poly hT δ`, for every `0 ≤ q ≤ k` and `r ≥ 2 * N + k - 1`, there exist constants `C₁ > 0` and `C₂ > 0` depending only on `N, k, ρ, δ, r` such that `C₁ (‖∇v_0‖_{T°}^2 + h_T^{-1} ‖v_0 - v_b‖_{∂T}^2) ≤ ‖∇_{w,r,T} v‖_{T°}^2 ≤ C₂ (‖∇v_0‖_{T°}^2 + h_T^{-1} ‖v_0 - v_b‖_{∂T}^2)` for all `v = {v_0, v_b}` with `v_0 ∈ P_k(ℝ²)` and `v_b|_{e_i} ∈ P_q(e_i)`.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.exists_cell_discreteWeakGrad_equiv`.

**Sources**: [Cicuttin, Ern & Pignet 2021](https://doi.org/10.1007/978-3-030-81477-9), *Hybrid High-Order Methods*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Wang 2025](https://doi.org/10.1016/j.cam.2025.116572), *Auto-stabilized weak Galerkin finite element methods on polytopal meshes without convexity constraints*; [Ye & Zhang 2019](https://doi.org/10.1016/j.cam.2019.112699), *A stabilizer-free weak Galerkin finite element method on polytopal meshes*; [Al-Taweel & Wang 2019](https://doi.org/10.1016/j.apnum.2019.10.009), *A note on the optimal degree of the weak gradient of the stabilizer free weak Galerkin finite element method*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*


### Dupont–Scott Averaged Taylor Remainder Bounds on Star-Ball-Convex Polygons

`PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.DupontScott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/WeakGalerkin/DupontScott.lean) · 4 public theorems · 2 definitions · 1,085 lines

Flags: 1 formalization caveat

This module establishes the quantitative $L^2(T^\circ)$ and $H^1(T^\circ)$ remainder bounds for the ball-averaged Taylor polynomial `avgTaylorPoly x₀ hT ρ m f` on star-ball-convex planar polygonal elements `T : PolygonalElement N` (Brenner–Scott, Lemma 4.3.8):

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.dupontScottConst`: explicit shape-dependent constant `C(m, ρ) > 0`.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.integral_sub_avgTaylorPoly_sq_le`: $L^2(T^\circ)$ remainder bound `∫ x in T.interiorSet, (f x - avgTaylorPoly x₀ hT ρ m f x) ^ 2 ≤ dupontScottConst m ρ * hT ^ (2 * (m + 1)) * sobolevSeminormSqOfContDiff T m f`.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.integral_gradVec_sub_avgTaylorPoly_sq_le`: $H^1(T^\circ)$ gradient remainder bound for `m ≥ 1`.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.dupontScottConst`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.integral_sub_avgTaylorPoly_sq_le`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.integral_gradVec_sub_avgTaylorPoly_sq_le`.

**Sources**: [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*; [Bramble & Hilbert 1970](https://doi.org/10.1137/0707006), *Estimation of Linear Functionals on Sobolev Spaces with Application to Fourier Transforms and Spline Interpolation*


### Polynomial Approximation and Weak Galerkin Projection Bounds on Star-Ball-Convex Polygons

`PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.PolygonalApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/WeakGalerkin/PolygonalApproximation.lean) · 4 public theorems · 3 definitions · 1,234 lines

This module combines the Dupont–Scott averaged Taylor remainder bounds with Meyers–Serrin density and star-ball polynomial trace inequalities to establish optimal-order $L^2(T^\circ)$, $H^1(T^\circ)$, and boundary $L^2(\partial T)$ approximation bounds on star-ball-convex planar polygonal elements `T : PolygonalElement N`:

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.exists_poly_approx_of_starBallConvex`: polynomial approximation in `Module.polyFunSubmodule Vec2 m` for Sobolev functions `u ∈ TauCeti.Wkp volume T.openInterior 2 (m + 1)`.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.exists_poly_approx_of_contDiff`: classical `C^{m+1}(\mathbb{R}^2)` version.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.frontierVecNormSq`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.exists_ortho_poly_approx_bound`: interior and boundary error bounds for $L^2(T^\circ)$-orthogonal scalar and vector polynomial projections `q₀ ∈ P_n(ℝ²)` and `q_r ∈ [P_r(ℝ²)]^2`.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.exists_poly_approx_of_starBallConvex`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.exists_poly_approx_of_contDiff`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.frontierVecNormSq`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.exists_ortho_poly_approx_bound`.

**Sources**: [Cicuttin, Ern & Pignet 2021](https://doi.org/10.1007/978-3-030-81477-9), *Hybrid High-Order Methods*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Mu, Wang & Ye 2015](https://doi.org/10.4208/ijnam.v12.n1.p31), *Weak Galerkin Finite Element Methods on Polytopal Meshes*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*; [Bramble & Hilbert 1970](https://doi.org/10.1137/0707006), *Estimation of Linear Functionals on Sobolev Spaces with Application to Fourier Transforms and Spline Interpolation*


### Simple Planar Polygonal Elements, Boundary Integrals, and Star-Ball Estimates

`PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.PolygonalElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/WeakGalerkin/PolygonalElement.lean) · 37 public theorems · 18 definitions · 1,169 lines

Flags: 2 formalization caveats

This module establishes the reusable planar polygonal finite-element geometry and local trace, inverse, and polynomial approximation infrastructure on `EuclideanSpace ℝ (Fin 2)` for Weak Galerkin (WG) finite element methods on general convex and nonconvex polygonal partitions:

1. **Simple planar polygonal elements & edge integrals**: `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.Vec2`, `vec2EquivComplex`, edge length `edgeLength`, unit tangent `edgeTangent`, right-hand unit normal `edgeRawNormal`, oriented outward unit normal `outNormal`, signed edge-line affine distance `edgeLineFunc`, 1D arc-length edge integral `edgeIntegral`, boundary integral `frontierIntegral`, boundary $L^2$ inner product `frontierInner`, and squared boundary $L^2$ norm `frontierNormSq` on simple polygons `poly : Polygon Vec2 N` (`poly.IsSimple ℝ`).
2. **Polygonal element carrier & Gauss–Green identity**: `PolygonalElement N` pairing a simple planar $N$-gon (`3 ≤ N`) with its canonical bounded open Jordan interior `interiorSet` (`poly.openEnclosedRegion`) and Jordan orientation sign `orientationSign` satisfying the facet-by-facet Gauss–Green divergence identity `gauss_green`, proved from TauCeti's polygonal Jordan Green theorem.
3. **Star-ball shape regularity, trace inequality & polynomial inverse inequality**: `IsStarBallRegular` ($B(x_0, \rho h_T) \subseteq T^\circ \subseteq B(x_0, h_T)$ with outward edge altitudes $\langle p_i - x_0, n_i\rangle \ge \rho h_T$), the star-ball trace inequality $\|\varphi\|_{\partial T}^2 \le C (h_T^{-1} \|\varphi\|_{T^\circ}^2 + h_T \|\nabla\varphi\|_{T^\circ}^2)$ proved via Gauss–Green on the radial vector field $\varphi(x)^2 (x - x_0)$, the polynomial inverse and boundary trace inequalities $\|\nabla p\|_{T^\circ}^2 \le C h_T^{-2} \|p\|_{T^\circ}^2$ and $\|p\|_{\partial T}^2 \le C h_T^{-1} \|p\|_{T^\circ}^2$, and a concrete nonconvex dart polygon witness `dartPolygon`.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.Vec2`, `vec2EquivComplex`, `edgeLength`, `edgeTangent`, `edgeRawNormal`, `edgeLineFunc`, `edgeIntegral`, `frontierIntegral`, `frontierInner`, `frontierNormSq`.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.PolygonalElement`, `PolygonalElement.interiorSet`, `PolygonalElement.isOpen_interiorSet`, `PolygonalElement.isBounded_interiorSet`, `PolygonalElement.orientationSign`, `PolygonalElement.orientationSign_sq`, `PolygonalElement.gauss_green`, `IsStarBallRegular`, `frontierNormSq_le_of_starBallRegular`, `exists_poly_grad_and_frontier_bound`, `dartPolygon`, `not_convex_dartPolygon`.

**Sources**: [Cicuttin, Ern & Pignet 2021](https://doi.org/10.1007/978-3-030-81477-9), *Hybrid High-Order Methods*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Mu, Wang & Ye 2015](https://doi.org/10.4208/ijnam.v12.n1.p31), *Weak Galerkin Finite Element Methods on Polytopal Meshes*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Cangiani, Georgoulis & Houston 2014](https://doi.org/10.1142/s0218202514500146), *hp-Version discontinuous Galerkin methods on polygonal and polyhedral meshes*; [Warburton & Hesthaven 2003](https://doi.org/10.1016/s0045-7825(03)00294-9), *On the constants in hp-finite element trace inverse inequalities*


### Weak Functions, Discrete Weak Gradients, and Commuting Projections

`PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.WeakGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/WeakGalerkin/WeakGradient.lean) · 40 public theorems · 15 definitions · 875 lines

Flags: 1 formalization caveat

This module develops the functional-analytic and polynomial-space framework of Weak Galerkin (WG) finite element methods on simple planar polygonal elements `T : PolygonalElement N`:

1. **Weak functions & vector polynomial test spaces**: `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.WeakFunction` representing interior-boundary function pairs `v = {v_0, v_b}`, the canonical trace embedding `WeakFunction.ofFun`, the vector-valued polynomial space `vecPolySubmodule r` ($[P_r(\mathbb{R}^2)]^2$), the elementwise $L^2(T^\circ)$ inner product `cellVecInner`, and the inner-product cell space `VecPolyCell T hne r`.
2. **Continuous weak gradient pairing & discrete weak gradient operator**: `weakGradPairing T v φ` implementing $-(v_0, \nabla \cdot \boldsymbol{\varphi})_{T^\circ} + \langle v_b, \boldsymbol{\varphi} \cdot \mathbf{n} \rangle_{\partial T}$, and the discrete weak gradient `discreteWeakGrad hne r v : VecPolyCell T hne r` defined via orthonormal basis expansion in $L^2(T^\circ)$ with uniqueness (`eq_discreteWeakGrad`), linearity (`discreteWeakGrad_add`, `discreteWeakGrad_smul`), the integration-by-parts identity `inner_discreteWeakGrad_eq_grad_add_boundary`, and the commuting $L^2$-projection identity `discreteWeakGrad_ofFun_eq_proj` ($\nabla_{w,r,T}\{u, u|_{\partial T}\} = Q_r \nabla u$).

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.WeakFunction`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.WeakFunction.ofFun`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.vecPolySubmodule`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.vecPolyEquivProd`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.cellVecInner`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.cellVecNormSq`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.gradVec`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.divVec`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.VecPolyCell`.
- `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.weakGradPairing`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.IsWeakGradIntegrable`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.discreteWeakGrad`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.inner_discreteWeakGrad_eq`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.eq_discreteWeakGrad`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.discreteWeakGrad_zero`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.discreteWeakGrad_add`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.discreteWeakGrad_smul`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.integral_divVec_eq_sum_edgeIntegral`, `inner_discreteWeakGrad_eq_grad_add_boundary`, `PaperLib.NumericalAnalysis.FiniteElement.WeakGalerkin.discreteWeakGrad_ofFun_eq_proj`.

**Sources**: [Cicuttin, Ern & Pignet 2021](https://doi.org/10.1007/978-3-030-81477-9), *Hybrid High-Order Methods*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Wang & Ye 2012](https://doi.org/10.1016/j.cam.2012.10.003), *A weak Galerkin finite element method for second-order elliptic problems*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Mu, Wang & Ye 2015](https://doi.org/10.4208/ijnam.v12.n1.p31), *Weak Galerkin Finite Element Methods on Polytopal Meshes*


### One-Dimensional Whitney Mixed Finite Element De Rham Complex and Discrete Hodge Laplacian

`PaperLib.NumericalAnalysis.FiniteElement.WhitneyDeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/WhitneyDeRham.lean) · 22 public theorems · 6 definitions · 800 lines

Flags: 2 formalization caveats

Paper-independent matrix and algebraic foundations for the lowest-order 1D Whitney de Rham pair $\mathrm{dg}\mathbf{P}_0 \times \mathbf{P}_1$ on a uniform mesh of $M$ subintervals of step size $h$: mass matrices $\mathbf{M}_{\mathcal{V}}$ and $\mathbf{M}_{\mathcal{Q}}$, oriented incidence matrix $\delta$, strong derivative matrix $\mathbf{D}$, cumulative right inverse $\mathbf{L}_1$ of $\delta$, discrete Hodge Laplacian $\mathbf{L} = \delta \mathbf{M}_{\mathcal{V}}^{-1} \delta^\top$, discrete Poincaré and inf-sup inequalities, and discrete Abel summation by parts.

**Main declarations**

- `FiniteElement.WhitneyDeRham.massVMatrix`, `FiniteElement.WhitneyDeRham.massQMatrix`, `FiniteElement.WhitneyDeRham.incidenceMatrix`, `FiniteElement.WhitneyDeRham.derivMatrix`, `FiniteElement.WhitneyDeRham.lowerCumSum`, `FiniteElement.WhitneyDeRham.hodgeLaplacian`: canonical finite element matrices for the 1D $\mathrm{dg}\mathbf{P}_0 \times \mathbf{P}_1$ pair.
- `FiniteElement.WhitneyDeRham.massQMatrix_mul_derivMatrix`: exact factorization $\mathbf{M}_{\mathcal{Q}} \mathbf{D} = \delta$.
- `FiniteElement.WhitneyDeRham.incidenceMatrix_mul_lowerCumSum`: exact right-inverse identity $\delta \mathbf{L}_1 = \mathbf{I}_M$.
- `FiniteElement.WhitneyDeRham.massVMatrix_posDef`, `FiniteElement.WhitneyDeRham.massVMatrix_inv_quad_ge`: symmetric positive definiteness and spectral quadratic bounds for $\mathbf{M}_{\mathcal{V}}$.
- `FiniteElement.WhitneyDeRham.hodgeLaplacian_posDef`, `FiniteElement.WhitneyDeRham.hodgeLaplacian_schur_solve`: symmetric positive definiteness and mixed Schur complement solve for $\mathbf{L}$.
- `FiniteElement.WhitneyDeRham.discrete_poincare_1d`, `FiniteElement.WhitneyDeRham.discrete_poincare_ineq`: mesh-independent discrete Poincaré inequality $\hat{u}^\top \mathbf{M}_{\mathcal{Q}} \hat{u} \le C_p \hat{u}^\top \mathbf{L} \hat{u}$ with $C_p = \frac{M+1}{2M}(Mh)^2$.
- `FiniteElement.WhitneyDeRham.discrete_inf_sup_1d`: explicit discrete inf-sup stability for $\delta$ with zero left boundary condition.
- `FiniteElement.WhitneyDeRham.abel_summation_p0_p1`: discrete Abel summation-by-parts identity pairing cell values and nodal differences.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Whitney 1957](https://doi.org/10.1515/9781400877577), *Geometric Integration Theory*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Arnold, Falk & Winther 2010](https://doi.org/10.1090/s0273-0979-10-01278-4), *Finite element exterior calculus: from Hodge theory to numerical stability*


### Whitney Forms, Simplicial Cochains, Barycentric Face Vectors, and Discrete de Rham Complexes

`PaperLib.NumericalAnalysis.FiniteElement.WhitneyForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/WhitneyForm.lean) · 87 public theorems · 30 definitions · 998 lines

Reusable finite-element infrastructure for simplicial Whitney forms and discrete de Rham complexes in three dimensions, built directly on `Mathlib`'s cross product (`⨯₃`), dot product (`⬝ᵥ`), alternating maps, matrix linear maps, and interval integrals:

1. **3D simplicial face vectors and barycentric subdivision**: `SimplicialFaceVector3`, `eulerChar_barycentricSubdivision`, `cubicalFiveTetFaceVector`, `cubicalFiveTetBoundaryFaces`, and `eulerChar_cubicalFiveTet`.
2. **Discrete simplicial cochains and ordered incidence**: `Cochain`, `cochainInner`, orthonormal `charCochain`, and ordered incidence `edgeVertexIncidence`, `faceEdgeIncidence`, `tetFaceIncidence` satisfying `∂² = 0`.
3. **Whitney 1- and 2-form vector fields, curl expansion, and 3D Hodge star**: `whitneyEdgeField`, `whitneyFaceField`, `whitneyEdgeCurl`, `sum_whitneyEdgeField_eq_grad`, `whitneyEdgeCurl_eq_sum_whitneyFaceField`, `linearIndependent_of_biorthogonal`, and `hodgeStar3LinearEquiv : (Fin 3 → ℝ) ≃ₗ[ℝ] ((Fin 3 → ℝ) [⋀^Fin 2]→ₗ[ℝ] ℝ)`.
4. **Discrete de Rham complex and rank–nullity obstruction**: `discreteDivFreeSubmodule`, `discreteKerDivSubmodule`, `discreteDivFreeSubmodule_le_ker`, `finrank_discreteDivFreeSubmodule_add_range_le`, `finrank_discreteDivFreeSubmodule_lt_card_edges`, and the explicit reference tetrahedron complex (`refTetD0`, `refTetD1`, `refTetD2`) with `finrank = 3 < 6`.
5. **Continuous $L^2(\Delta^2)$ and $L^2(\Delta^3)$ non-orthogonality**: exact iterated interval integrals proving nonzero off-diagonal Gram entries `1 / 6`, `1 / 24`, and `2 / 15`.

**Main declarations**

- `FiniteElement.SimplicialFaceVector3`, `FiniteElement.SimplicialFaceVector3.eulerChar`, `FiniteElement.SimplicialFaceVector3.barycentricSubdivision`, `FiniteElement.eulerChar_barycentricSubdivision`, `FiniteElement.cubicalFiveTetFaceVector`, `FiniteElement.cubicalFiveTetBoundaryFaces`, `FiniteElement.eulerChar_cubicalFiveTet`, `FiniteElement.refTetFaceVector`.
- `FiniteElement.Cochain`, `FiniteElement.cochainInner`, `FiniteElement.charCochain`, `FiniteElement.cochainInner_charCochain`, `FiniteElement.linearIndependent_charCochain`, `FiniteElement.edgeVertexIncidence`, `FiniteElement.faceEdgeIncidence`, `FiniteElement.tetFaceIncidence`, `FiniteElement.sum_edgeVertexIncidence_mul_faceEdgeIncidence_eq_zero`, `FiniteElement.sum_faceEdgeIncidence_mul_tetFaceIncidence_eq_zero`.
- `FiniteElement.whitneyEdgeField`, `FiniteElement.whitneyFaceField`, `FiniteElement.whitneyEdgeCurl`, `FiniteElement.sum_whitneyEdgeField_eq_grad`, `FiniteElement.whitneyEdgeCurl_eq_sum_whitneyFaceField`, `FiniteElement.whitneyEdgeCurl_eq_sum_whitneyFaceField_tet`, `FiniteElement.linearIndependent_of_biorthogonal`, `FiniteElement.hodgeStar3LinearEquiv`.
- `FiniteElement.discreteDivFreeSubmodule`, `FiniteElement.discreteKerDivSubmodule`, `FiniteElement.discreteDivFreeSubmodule_le_ker`, `FiniteElement.finrank_discreteDivFreeSubmodule_add_range_le`, `FiniteElement.finrank_discreteDivFreeSubmodule_lt_card_edges`, `FiniteElement.refTetD0`, `FiniteElement.refTetD1`, `FiniteElement.refTetD2`, `FiniteElement.finrank_discreteDivFreeSubmodule_refTetD1`.
- `FiniteElement.refTriBaryCoord`, `FiniteElement.refTriBaryGrad`, `FiniteElement.refTetBaryCoord`, `FiniteElement.refTetBaryGrad`, `FiniteElement.l2InnerRefTri`, `FiniteElement.l2InnerRefTet`, `FiniteElement.l2InnerRefTri_whitneyEdge_01_02`, `FiniteElement.l2InnerRefTet_whitneyEdge_01_02`, `FiniteElement.l2InnerRefTet_whitneyFace_012_013`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Whitney 1957](https://doi.org/10.1515/9781400877577), *Geometric Integration Theory*; [Rapetti & Bossavit 2009](https://doi.org/10.1137/070705489), *Whitney Forms of Higher Degree*; [Hiptmair 2002](https://doi.org/10.1017/s0962492902000041), *Finite elements in computational electromagnetism*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Arnold, Falk & Winther 2010](https://doi.org/10.1090/s0273-0979-10-01278-4), *Finite element exterior calculus: from Hodge theory to numerical stability*; [Monk 2003](https://doi.org/10.1093/acprof:oso/9780198508885.001.0001), *Finite Element Methods for Maxwell's Equations*


