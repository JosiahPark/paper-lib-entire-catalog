# Weak Galerkin

Area `PaperLib.NumericalAnalysis.WeakGalerkin` of DeepMind's PaperLib: 8 modules, 242 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CellSobolevApprox` | 6 | Cellwise Sobolev Polynomial Approximation and Velocity Oscillation Bounds |
| `LocalPoly` | 76 | Local Polynomial Spaces, $L^2$ Projections, Hyperplane Factorization, and Scaled Inverse Estimates |
| `Mesh` | 33 | Weak Galerkin Polytopal Partitions and Shape Regularity |
| `PartitionApprox` | 1 | Cellwise Poincaré--Wirtinger Inequality on Polytopal Partitions |
| `PartitionTrace` | 14 | Cell-to-Face Sobolev Traces, Velocity Face Traces, and Polytopal Gauss--Green |
| `TransportCalculus` | 63 | Transport Calculus: $W^{1,\infty} \times H^1$ Multiplication and Polyhedral Gauss--Green |
| `UpwindProj` | 24 | Upwind / Radau Face-Moment Projection $P_h^+$ and Non-Convex Sharpness |
| `WkpCellTools` | 25 | Cellwise Higher-Order Sobolev Spaces, Seminorms, and Polynomial Inverse Bounds |

### Cellwise Sobolev Polynomial Approximation and Velocity Oscillation Bounds

`PaperLib.NumericalAnalysis.WeakGalerkin.CellSobolevApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/WeakGalerkin/CellSobolevApprox.lean) · 6 public theorems · 6 definitions · 1,406 lines

Establishes higher-order cellwise Sobolev approximation theory on shape-regular $d$-dimensional Weak Galerkin polytopal partitions (`WeakGalerkin.PolytopalPartition`), together with cellwise $L^\infty$ constant velocity approximation and supporting-face geometry for polyhedral cells:

1. **Directional derivative seminorms and polynomial primitives**: contraction bounds for weak directional derivatives in $W^{m,2}(K)$ and multivariate polynomial coordinate primitives.
2. **Cellwise Bramble--Hilbert and $L^2$-projection approximation**: uniform polynomial approximation in all $W^{j,2}(K)$ seminorms (`exists_cell_poly_wkp_approx`) and $L^2$-orthogonal projection error bounds (`exists_projCell_sobolev_seminorm_approx`, `exists_projCell_l2_approx`, `exists_projCell_h1_approx`).
3. **Velocity approximation and supporting-face geometry**: cellwise $L^\infty$ constant approximation for $[W^{1,\infty}(\Omega)]^d$ vector fields (`exists_vec_const_linf_approx`) and supporting-face verification for convex polyhedra (`isInwardSupportingFace_of_openPolyhedron`).

**Main declarations**

- `WeakGalerkin.exists_cell_poly_wkp_approx`, `WeakGalerkin.exists_projCell_sobolev_seminorm_approx`, `WeakGalerkin.exists_projCell_l2_approx`, `WeakGalerkin.exists_projCell_h1_approx`
- `WeakGalerkin.exists_vec_const_linf_approx`, `WeakGalerkin.isInwardSupportingFace_of_openPolyhedron`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; Rudin 1991, *Functional Analysis*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Wang & Ye 2012](https://doi.org/10.1016/j.cam.2012.10.003), *A weak Galerkin finite element method for second-order elliptic problems*; [Bramble & Hilbert 1970](https://doi.org/10.1137/0707006), *Estimation of Linear Functionals on Sobolev Spaces with Application to Fourier Transforms and Spline Interpolation*


### Local Polynomial Spaces, $L^2$ Projections, Hyperplane Factorization, and Scaled Inverse Estimates

`PaperLib.NumericalAnalysis.WeakGalerkin.LocalPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/WeakGalerkin/LocalPoly.lean) · 76 public theorems · 14 definitions · 1,295 lines

Single-cell polynomial and $L^2$ projection theory for weak Galerkin finite element methods on bounded open domains `K : Opens (EuclideanSpace ℝ (Fin d))` and hyperplane faces `e : Set (EuclideanSpace ℝ (Fin d))`:

1. **Polynomial spaces and smoothness**: `polyFunSubmodulePred` (guarded at `k = 0` by `⊥`), `ContDiff ℝ (⊤ : ℕ∞)` smoothness (`contDiff_of_mem_polyFunSubmodule`), affine pullback invariance (`comp_affineMap_mem_polyFunSubmodule`), and directional derivative closure (`fderiv_apply_mem_polyFunSubmodulePred`).
2. **Local cell and face $L^2$ projections**: `polyToLpLM`, `polyToCellLp`, `cellPolySubmodule`, `cellPolyEquiv`, `cellPolyFun`, `projCell` ($Q_0$), `polyToFaceLp`, `facePolySubmodule`, and `projFace` ($Q_b$), with full orthogonality, idempotence, and best-approximation APIs.
3. **Hyperplane vanishing and Bézout factorization**: weighted and unweighted polynomial vanishing on convex hyperplane subsets of positive $(d - 1)$-dimensional Hausdorff measure (`eq_zero_on_hyperplane_of_setIntegral_mul_sq_eq_zero`, `eq_zero_on_hyperplane_of_setIntegral_sq_eq_zero`) and exact division by signed distance (`eq_zero_on_hyperplane_iff_exists_mul_signedDist`).
4. **Uniform scaled $L^2$ gradient inverse inequality**: `exists_poly_grad_l2_inverse_const`.

**Main declarations**

- `WeakGalerkin.polyFunSubmodulePred`, `WeakGalerkin.contDiff_of_mem_polyFunSubmodule`, `WeakGalerkin.fderiv_apply_mem_polyFunSubmodulePred`
- `WeakGalerkin.polyToLpLM`, `WeakGalerkin.polyToCellLp`, `WeakGalerkin.cellPolySubmodule`, `WeakGalerkin.cellPolyEquiv`, `WeakGalerkin.cellPolyFun`, `WeakGalerkin.projCell`
- `WeakGalerkin.polyToFaceLp`, `WeakGalerkin.facePolySubmodule`, `WeakGalerkin.projFace`
- `WeakGalerkin.eq_zero_on_hyperplane_of_setIntegral_mul_sq_eq_zero`, `WeakGalerkin.eq_zero_on_hyperplane_of_setIntegral_sq_eq_zero`, `WeakGalerkin.eq_zero_on_hyperplane_iff_exists_mul_signedDist`, `WeakGalerkin.eq_zero_on_hyperplane_iff_existsUnique_mul_signedDist`
- `WeakGalerkin.exists_poly_grad_l2_inverse_const`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; Rudin 1991, *Functional Analysis*; [Wang & Ye 2012](https://doi.org/10.1016/j.cam.2012.10.003), *A weak Galerkin finite element method for second-order elliptic problems*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Mu, Wang & Wang 2014](https://doi.org/10.1002/num.21905), *Shape regularity conditions for polygonal/polyhedral meshes, exemplified in a discontinuous Galerkin discretization*


### Weak Galerkin Polytopal Partitions and Shape Regularity

`PaperLib.NumericalAnalysis.WeakGalerkin.Mesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/WeakGalerkin/Mesh.lean) · 33 public theorems · 30 definitions · 1,459 lines

Formalizes $d$-dimensional Weak Galerkin polytopal partitions (`WeakGalerkin.PolytopalPartition`) on an open domain $\Omega \subseteq \mathbb{R}^d$ ($d \ge 1$) following Wang--Ye (2014), allowing non-convex polygons/polyhedra, $180^\circ$ internal angles, hanging nodes, and arbitrarily short edges via cellwise convex-polyhedral sub-decompositions; establishes derived mesh geometry, integral additivity, Wang--Ye shape regularity (`IsShapeRegular`), and `ofConvexCells`; and constructs the 2D uniform $N \times N$ anti-diagonal right-triangle partition (`uniformDiagTriPartition`) of $(0, 1)^2$ with mesh size $\sqrt{2}/N$ and uniform shape regularity.

**Main declarations**

- `WeakGalerkin.PolytopalPartition`, `PolytopalPartition.subPoly`, `PolytopalPartition.subPolyOpens`, `PolytopalPartition.subFacet`, `PolytopalPartition.cellDiam`, `PolytopalPartition.cellDiam_pos`, `PolytopalPartition.cellDiam_le_diam`, `PolytopalPartition.meshSize`, `PolytopalPartition.meshSize_pos`, `PolytopalPartition.cellDiam_le_meshSize`, `PolytopalPartition.meshSize_le_diam`, `PolytopalPartition.outNormal_int_neg`, `PolytopalPartition.sum_setIntegral_cell_eq`, `PolytopalPartition.sum_setIntegral_subPoly_eq`, `PolytopalPartition.face_hausdorff_lt_top`, `PolytopalPartition.IsShapeRegular`, `PolytopalPartition.ofConvexCells`
- `WeakGalerkin.unitSquareOpens`, `WeakGalerkin.DiagTriFace`, `WeakGalerkin.uniformDiagTriPartition`, `WeakGalerkin.cellDiam_uniformDiagTriPartition`, `WeakGalerkin.meshSize_uniformDiagTriPartition`, `WeakGalerkin.isShapeRegular_uniformDiagTriPartition`, `WeakGalerkin.exists_isShapeRegular_uniformDiagTriPartition`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; Rudin 1991, *Functional Analysis*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Mu, Wang & Wang 2014](https://doi.org/10.1002/num.21905), *Shape regularity conditions for polygonal/polyhedral meshes, exemplified in a discontinuous Galerkin discretization*


### Cellwise Poincaré--Wirtinger Inequality on Polytopal Partitions

`PaperLib.NumericalAnalysis.WeakGalerkin.PartitionApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/WeakGalerkin/PartitionApprox.lean) · 1 public theorems · 3 definitions · 1,217 lines

Establishes the uniform cellwise Poincaré--Wirtinger inequality (`WeakGalerkin.exists_cell_poincare_wirtinger_const`) on shape-regular $d$-dimensional Weak Galerkin polytopal partitions (`WeakGalerkin.PolytopalPartition`): on any potentially non-convex element $K$ of a shape-regular polytopal partition, $\|u - \overline{u}_K\|_{L^2(K)} \le C_P h_K \|\nabla u\|_{L^2(K)}$ for all $u \in W^{1,2}(K)$, proved by combining convex sub-polyhedron Poincaré--Wirtinger estimates, a radial Gauss--Green facet trace bound, interior trace continuity across shared sub-facets, and graph reachability across the sub-cell adjacency graph.

**Main declarations**

- `WeakGalerkin.exists_cell_poincare_wirtinger_const`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; Rudin 1991, *Functional Analysis*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Mu, Wang & Wang 2014](https://doi.org/10.1002/num.21905), *Shape regularity conditions for polygonal/polyhedral meshes, exemplified in a discontinuous Galerkin discretization*


### Cell-to-Face Sobolev Traces, Velocity Face Traces, and Polytopal Gauss--Green

`PaperLib.NumericalAnalysis.WeakGalerkin.PartitionTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/WeakGalerkin/PartitionTrace.lean) · 14 public theorems · 8 definitions · 1,477 lines

Flags: 1 formalization caveat

Constructs the cell-to-face $H^1(K) \to L^2(e)$ trace operator and single-valued transport velocity face trace on $d$-dimensional Weak Galerkin polytopal partitions (`PolytopalPartition`), establishes continuous boundary consistency, internal sub-facet trace continuity across shared sub-cell interfaces, interior mesh-face trace continuity across adjacent elements, normal velocity oscillation bounds under Wang--Ye shape regularity, cellwise polytopal Sobolev Gauss--Green integration by parts for $\mathrm{div}(\beta u)$, and the uniform scaled trace inequality $\|v\|_{L^2(e)}^2 \le C_{\mathrm{tr}}(h_K^{-1}\|v\|_{L^2(K)}^2 + h_K\|\nabla v\|_{L^2(K)}^2)$.

**Main declarations**

- `WeakGalerkin.cellFaceTrace`, `WeakGalerkin.cellFaceTrace_def`, `WeakGalerkin.cellFaceTrace_add`, `WeakGalerkin.cellFaceTrace_smul`, `WeakGalerkin.cellFaceTrace_zero`, `WeakGalerkin.cellFaceTrace_ae_eq_subFacetTrace`, `WeakGalerkin.cellFaceTrace_ae_eq_of_continuousOn`
- `WeakGalerkin.internalSubFacet_facetTrace_ae_eq`, `WeakGalerkin.cellFaceTrace_eq_of_isInteriorFace`
- `WeakGalerkin.faceVecTrace`, `WeakGalerkin.norm_faceVecTrace_le`, `WeakGalerkin.faceVecTrace_ae_eq_subPoly`, `WeakGalerkin.abs_inner_faceVecTrace_sub_le_on_subFacet`, `WeakGalerkin.exists_faceVelNormal_const_bound`
- `WeakGalerkin.setIntegral_cell_fluxWeakDiv_mul`, `WeakGalerkin.exists_cellFaceTrace_scaled_bound`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; Rudin 1991, *Functional Analysis*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Wang & Ye 2015](https://doi.org/10.1007/s10444-015-9415-2), *A weak Galerkin finite element method for the Stokes equations*; [Mu, Wang & Wang 2014](https://doi.org/10.1002/num.21905), *Shape regularity conditions for polygonal/polyhedral meshes, exemplified in a discontinuous Galerkin discretization*


### Transport Calculus: $W^{1,\infty} \times H^1$ Multiplication and Polyhedral Gauss--Green

`PaperLib.NumericalAnalysis.WeakGalerkin.TransportCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/WeakGalerkin/TransportCalculus.lean) · 63 public theorems · 14 definitions · 1,199 lines

Foundational Sobolev transport calculus on open domains $\Omega \subseteq \mathbb{R}^d$:

1. **$W^{1,\infty}(\Omega) \times H^1(\Omega)$ multiplication and transport operators**: `w1pInfMul` ($W^{1,\infty}(\Omega) \times W^{1,2}(\Omega) \to_L W^{1,2}(\Omega)$) with weak Leibniz gradient; `vecWeakDiv`, `vecW1InfSeminorm`, `vecLInfNorm`, `convectionDeriv`, `fluxWeakDiv`, exact product rule in $L^2(\Omega)$ and a.e., restriction compatibility under `TauCeti.W1p.restrictL`, and $C^1$ bridges (`w1pTopOfContDiffOn`, `w1pTopOfContDiff`, `w1pTwoOfContDiffOn`).
2. **Continuous convex-closure trace and polyhedral Sobolev Gauss--Green**: canonical Lipschitz extension `w1pInfClosureTrace` and vector trace `vecClosureTrace` onto $\overline{S}$ for open convex $S \subseteq \Omega$, sharp $L^\infty$/Lipschitz bounds, continuous consistency, interior overlap agreement, and `setIntegral_openPolyhedron_fluxWeakDiv_mul`.

**Main declarations**

- `WeakGalerkin.w1pInfMul`, `WeakGalerkin.value_w1pInfMul_ae`, `WeakGalerkin.gradient_w1pInfMul_ae`, `WeakGalerkin.restrictL_w1pInfMul`, `WeakGalerkin.vecWeakDiv`, `WeakGalerkin.vecW1InfSeminorm`, `WeakGalerkin.vecLInfNorm`, `WeakGalerkin.convectionDerivL`, `WeakGalerkin.convectionDeriv`, `WeakGalerkin.fluxWeakDivL`, `WeakGalerkin.fluxWeakDiv`, `WeakGalerkin.fluxWeakDiv_eq_vecWeakDiv_smul_add_convectionDeriv`, `WeakGalerkin.fluxWeakDiv_ae_eq`, `WeakGalerkin.w1pTopOfContDiffOn`, `WeakGalerkin.w1pTopOfContDiff`, `WeakGalerkin.w1pTwoOfContDiffOn`.
- `WeakGalerkin.w1pInfClosureTrace`, `WeakGalerkin.vecClosureTrace`, `WeakGalerkin.continuousOn_vecClosureTrace`, `WeakGalerkin.norm_vecClosureTrace_sub_le`, `WeakGalerkin.abs_inner_vecClosureTrace_sub_le`, `WeakGalerkin.norm_vecClosureTrace_le`, `WeakGalerkin.vecClosureTrace_eq_of_continuousOn`, `WeakGalerkin.vecClosureTrace_eq_of_mem_inter_closure`, `WeakGalerkin.setIntegral_openPolyhedron_fluxWeakDiv_mul`, `WeakGalerkin.unitCube_transport_witness`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; Rudin 1991, *Functional Analysis*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*


### Upwind / Radau Face-Moment Projection $P_h^+$ and Non-Convex Sharpness

`PaperLib.NumericalAnalysis.WeakGalerkin.UpwindProj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/WeakGalerkin/UpwindProj.lean) · 24 public theorems · 9 definitions · 1,283 lines

Single-cell upwind / Radau face-moment projection theory on bounded open cells `K ⊂ ℝ^d` with an inward-supporting hyperplane face `e ⊆ {x | ⟪x, ν⟫ = c}` (`K ⊆ {x | ⟪x, ν⟫ < c}`):

1. **Supporting-face geometry and unisolvence**: `IsInwardSupportingFace` and existence/uniqueness of `p ∈ Module.polyFunSubmodule (EuclideanSpace ℝ (Fin d)) k` matching interior moments against `polyFunSubmodulePred` and face moments against `Module.polyFunSubmodule` (`existsUnique_upwindCellProj`, `upwindCellProj`, and moment/reproduction APIs).
2. **Uniform $L^2(K)$ stability**: `exists_upwindCellProj_stability_const`, bounding `‖P_h^+(w, w_e)‖_{L^2(K)} ≤ C_stab * (‖w‖_{L^2(K)} + h_K ^ (1 / 2) * ‖w_e‖_{L^2(e)})` via tangential lifting from the inscribed `(d - 1)`-ball on `e` and signed-distance coercivity on `B(z₀, ρ₀ * h_K / 4)`.
3. **Sharpness on non-convex / straddling cells and benchmarks**: general mean-zero signed-distance kernel witness (`exists_nonzero_ker_upwind_of_integral_signedDist_eq_zero`), unit-cube supporting-face benchmark (`isInwardSupportingFace_unitCube`), and explicit 2D straddling-box non-uniqueness witness (`exists_straddling_box_ker_upwind_witness`).

**Main declarations**

- `WeakGalerkin.IsInwardSupportingFace`
- `WeakGalerkin.existsUnique_upwindCellProj`, `WeakGalerkin.upwindCellProj`
- `WeakGalerkin.upwindCellProj_spec_cell`, `WeakGalerkin.upwindCellProj_spec_face`, `WeakGalerkin.eq_upwindCellProj`, `WeakGalerkin.upwindCellProj_polyToCellLp_polyToFaceLp`
- `WeakGalerkin.exists_upwindCellProj_stability_const`
- `WeakGalerkin.exists_nonzero_ker_upwind_of_integral_signedDist_eq_zero`
- `WeakGalerkin.isInwardSupportingFace_unitCube`, `WeakGalerkin.exists_straddling_box_ker_upwind_witness`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Wang & Ye 2012](https://doi.org/10.1016/j.cam.2012.10.003), *A weak Galerkin finite element method for second-order elliptic problems*; [Mu, Wang & Wang 2014](https://doi.org/10.1002/num.21905), *Shape regularity conditions for polygonal/polyhedral meshes, exemplified in a discontinuous Galerkin discretization*


### Cellwise Higher-Order Sobolev Spaces, Seminorms, and Polynomial Inverse Bounds

`PaperLib.NumericalAnalysis.WeakGalerkin.WkpCellTools` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/WeakGalerkin/WkpCellTools.lean) · 25 public theorems · 3 definitions · 532 lines

Foundational tools for higher-order Sobolev spaces $W^{m,p}(\Omega)$ and $W^{m,2}(K)$ on polytopal cells `K` of a Weak Galerkin partition (`WeakGalerkin.PolytopalPartition`):

1. **Order-lowering maps and Sobolev seminorms**: `wkpLowerTo` ($W^{m,p}(\Omega) \to W^{j,p}(\Omega)$ for `j ≤ m`), `wkpSeminorm`, algebraic and restriction monotonicity properties, and cellwise $L^2$-seminorm additivity (`sum_cell_wkpSeminorm_sq_eq`).
2. **Smooth polynomial injection into $W^{m,2}(K)$ and inverse bounds**: `polyToCellWkp`, compatibility with `wkpLowerTo` and `polyToCellLp`, vanishing of the $m$-th seminorm on polynomials of degree `< m` (`wkpSeminorm_polyToCellWkp_eq_zero`), and uniform scaled $L^2$ iterated-gradient polynomial inverse bounds (`exists_poly_iterated_grad_l2_inverse_const`).

**Main declarations**

- `WeakGalerkin.wkpLowerTo`, `WeakGalerkin.wkpLowerTo_self`, `WeakGalerkin.wkpLowerTo_lt`, `WeakGalerkin.value_wkpLowerTo`, `WeakGalerkin.wkpLowerTo_zero`, `WeakGalerkin.wkpLowerTo_one_eq_firstOrder`, `WeakGalerkin.wkpLowerTo_trans`, `WeakGalerkin.wkpLowerTo_add`, `WeakGalerkin.wkpLowerTo_smul`, `WeakGalerkin.wkpLowerTo_sub`, `WeakGalerkin.wkpLowerTo_restrictL`
- `WeakGalerkin.wkpSeminorm`, `WeakGalerkin.wkpSeminorm_zero`, `WeakGalerkin.wkpSeminorm_one`, `WeakGalerkin.wkpSeminorm_succ`, `WeakGalerkin.wkpSeminorm_nonneg`, `WeakGalerkin.wkpSeminorm_add_le`, `WeakGalerkin.wkpSeminorm_smul`, `WeakGalerkin.wkpSeminorm_sub_le`, `WeakGalerkin.wkpSeminorm_restrictL_le`, `WeakGalerkin.sum_cell_wkpSeminorm_sq_eq`
- `WeakGalerkin.polyToCellWkp`, `WeakGalerkin.value_polyToCellWkp_ae`, `WeakGalerkin.value_polyToCellWkp_eq_polyToCellLp`, `WeakGalerkin.wkpLowerTo_polyToCellWkp`, `WeakGalerkin.polyToCellWkp_mono`, `WeakGalerkin.wkpSeminorm_polyToCellWkp_eq_zero`, `WeakGalerkin.exists_poly_iterated_grad_l2_inverse_const`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; Rudin 1991, *Functional Analysis*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Mu, Wang & Wang 2014](https://doi.org/10.1002/num.21905), *Shape regularity conditions for polygonal/polyhedral meshes, exemplified in a discontinuous Galerkin discretization*


