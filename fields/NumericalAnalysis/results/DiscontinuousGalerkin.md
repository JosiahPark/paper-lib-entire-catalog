# Discontinuous Galerkin

Area `PaperLib.NumericalAnalysis.DiscontinuousGalerkin` of DeepMind's PaperLib: 24 modules, 1,100 public theorems, 226 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrokenHessianIP` | 22 | Fourth-Order Broken-Hessian Symmetric and Nonsymmetric Interior Penalty DG |
| `BrokenPolynomial` | 74 | Simplicial Broken Polynomial Spaces, Interface Traces, and Boundary Summation |
| `BrokenPolynomials` | 68 | One-Dimensional Broken Polynomial Spaces and Weighted Polynomial Gram Positivity |
| `BrokenSobolev` | 43 | Broken Fractional Sobolev Spaces and Mesh-Interface Trace Operators in One Dimension |
| `EntropyFlux` | 61 | Multi-Dimensional Entropy Fluxes, Uniformly Convex Entropies, and Lax–Friedrichs Brackets |
| `EntropyScaling` | 42 | Entropy Jensen Gaps and Multi-Entropy Cell-Average-Preserving Scaling Limiters |
| `FluxCorrectedTransport` | 20 | Zalesak Flux-Corrected Transport Limiting |
| `GaussCollocation` | 48 | Interior Gauss–Legendre Spectral-Element Collocation and Exact Diagonal Mass Matrices |
| `GaussRadauProjection` | 73 | One-Dimensional Gauss–Radau Polynomial Projections |
| `HarmonicPenalty` | 62 | Harmonic-Weighted DG Interface Operators, Affine Edge Norms, and Interior-Penalty Stability |
| `HermiteTaylorApprox` | 5 | Local Hermite--Taylor Approximation, Inverse Estimates, and Fourth-Order Broken IBP |
| `HessianDualityError` | 7 | Optimal `L²` Error Estimate for Fourth-Order Symmetric Broken-Hessian IPDG |
| `HessianEnergyError` | 11 | Enriched Continuity and Energy Error Estimate for Broken-Hessian IPDG |
| `IntervalBrokenPoly` | 16 | Broken Polynomial Spaces and Clamped Biharmonic 1D Regularity |
| `IntervalLDG` | 143 | One-Dimensional Uniform-Mesh LDG Discretizations and Gauss–Legendre Nodal Diagonalization |
| `ModalBasis` | 85 | Modal Polynomial Bases, Weighted Vandermonde–QR, and Pointwise Positivity Limiters |
| `NodalAdvection` | 91 | Nodal Discontinuous Galerkin Discretization of Planar Advection |
| `PolySobolevSeminorm` | 36 | Planar Multi-Index Polynomial Calculus and Local Sobolev Seminorms |
| `QuasiMonotonePoincare` | 56 | Harmonic-Weighted Graph Laplacians and Quasi-Monotone Discrete Poincaré Inequalities |
| `SimplexInverse` | 5 | Reference-Triangle Inverse Estimate and Planar Simplicial Sobolev Inverse Inequalities |
| `SimplexMesh` | 88 | Simplicial Discontinuous Galerkin Mesh Geometry, Outward Normals, and Interface Scales |
| `SimplexTraceSharpness` | 13 | Simplicial Polynomial Trace Inequalities and Inverse Scaling Sharpness |
| `SlopeLimiter` | 9 | Conservative Clip-and-Scale Slope Limiting |
| `SpectralElement` | 22 | Reference Gauss–Legendre Identities and Weak-to-Strong Spectral Element Operators |

### Fourth-Order Broken-Hessian Symmetric and Nonsymmetric Interior Penalty DG

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.BrokenHessianIP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/BrokenHessianIP.lean) · 22 public theorems · 8 definitions · 1,209 lines

This module develops the fourth-order broken-Hessian interior penalty discontinuous Galerkin (IPDG) method on arbitrary 1D strict interval subdivisions `x : Fin (N + 1) → ℝ` (`a = x_0 < … < x_N = b`) for the clamped fourth-order boundary-value problem `u'''' = f` in `(a, b)`, `u(a) = u'(a) = u(b) = u'(b) = 0`:

1. **Mesh-step quantities, DG energy norm `‖·‖_{DG}`, and IPDG bilinear form `B_h^ε`**: defining local element lengths `cellWidth hx i = x_{i+1} - x_i`, local interface length scale `nodeLengthScale hx n`, maximum mesh size `meshSize hx`, mesh quasi-uniformity ratio, the fourth-order broken-Hessian DG energy norm `dgBiharmonicNormSq hx σ₀ σ₁ v` combining cellwise `L²` second derivatives with `h_n^{-3} [v(x_n)]² + h_n^{-1} [v'(x_n)]²` jump penalties across all mesh nodes `x_0, …, x_N`, and the unified bilinear form `biharmonicIPBilinear hx ε σ₀ σ₁` parameterized by symmetry sign `ε ∈ ℝ` (`ε = -1` SIPG, `ε = 1` NIPG, `ε = 0` IIPG).
2. **Exact fourth-order consistency and Galerkin orthogonality**: proving via `sum_cell_fourthDeriv_mul_eq_bilinear_ibp` and vanishing interior jumps `nodeJump_brokenHsOfGlobal_interior_eq_zero` that every global solution `u ∈ IntervalHs a b s` (`s ≥ 4`) with clamped boundary traces `u(a) = u'(a) = u(b) = u'(b) = 0` satisfies `biharmonicIPBilinear hx ε σ₀ σ₁ (brokenHsOfGlobal hx u) v = ∑_i ∫_{I_i} u^{(4)} v` for all `v ∈ BrokenHs hx s`.
3. **Discrete coercivity on `BrokenHsPolySpace hx s k`**:
- unconditional coercivity `biharmonicIPBilinear hx 1 σ₀ σ₁ v v = dgBiharmonicNormSq hx σ₀ σ₁ v` for NIPG (`ε = 1`) whenever `σ₀, σ₁ > 0`,
- coercivity `biharmonicIPBilinear hx ε σ₀ σ₁ v v ≥ (1 / 2) * dgBiharmonicNormSq hx σ₀ σ₁ v` for general `ε` (including SIPG `ε = -1`) above an explicit inverse-trace threshold `σ₀ ≥ σ₀^*(k, ε)`, `σ₁ ≥ σ₁^*(k, ε)`, together with discrete well-posedness (existence and uniqueness of `u_h ∈ BrokenHsPolySpace hx s k`) and a sharp 1-cell cubic counterexample showing SIPG loses coercivity when `(σ₀, σ₁)` is too small.

**Main declarations**

- `cellWidth`, `nodeLengthScale`, `meshSize`, `dgBiharmonicNormSq`, `dgBiharmonicNorm`
- `biharmonicIPBilinear`
- `biharmonicIPBilinear_consistency`, `biharmonicIPBilinear_galerkin_orthogonality`
- `biharmonicIPBilinear_nipg_coercive`, `exists_biharmonicIPBilinear_coercive`, `existsUnique_discrete_biharmonicIP`, `sipg_not_coercive_small_penalty`

**Literature-linked results**

- *theorem, exact match* — Consistency, Galerkin orthogonality, NIPG unconditional coercivity, SIPG threshold coercivity, Lax–Milgram well-posedness, and small-penalty counterexample. (7 declarations; Baker 1977; Mozolevski, Süli & Bösing 2006)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Baker 1977](https://doi.org/10.1090/s0025-5718-1977-0431742-5), *Finite Element Methods for Elliptic Equations Using Nonconforming Elements*; [Mozolevski, Süli & Bösing 2006](https://doi.org/10.1007/s10915-006-9100-1), *hp-Version a priori Error Analysis of Interior Penalty Discontinuous Galerkin Finite Element Approximations to the Biharmonic Equation*


### Simplicial Broken Polynomial Spaces, Interface Traces, and Boundary Summation

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.BrokenPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/BrokenPolynomial.lean) · 74 public theorems · 14 definitions · 1,163 lines

Flags: 2 formalization caveats

Reusable mathematical infrastructure on `Vec2 = EuclideanSpace ℝ (Fin 2)` for simplicial discontinuous Galerkin (DG) and direct discontinuous Galerkin (DDG) discretizations over planar triangular meshes `mesh : Finset (Affine.Triangle ℝ Vec2)`:

1. **Broken polynomial spaces, closedness, and `FiniteElement` bridges**: the $L^2(\Omega)$ submodule `brokenPolySubmodule D mesh k` of elementwise polynomials of total degree at most `k`, its closedness (`isClosed_brokenPolySubmodule`) and `CompleteSpace` instance, equivalence with `FiniteElement.brokenPolySubmodule` (`mem_brokenPolySubmodule_iff_finiteElement`), unique cellwise polynomial representatives `cellPoly` (`cellPoly_eq_cellPolyRep`), the piecewise constructor `mkBrokenPoly` (`mkBrokenPoly_ae_eq_assembleBrokenPolyFun`), the linear isomorphism `brokenPolyEquivPi` onto `mesh → Module.polyFunSubmodule Vec2 k`, finite dimensionality, and elementwise $L^2$ inner-product and norm decompositions.
2. **Interface jump/average trace operators and edge-to-element summation**: one-sided traces `edgeMinusTrace` and `edgePlusTrace` (homogeneous exterior trace on boundary edges), interface jump `edgeJump` and arithmetic average `edgeAvg`, interior orientation-invariance identities, a genuine piecewise-constant jump witness on `uniformTriMesh 1 Nat.one_pos`, and combinatorial and 1D Hausdorff (`μHE[1]`) edge-to-element boundary summation formulas.

**Main declarations**

- Broken polynomial space, closedness, & bridges: `brokenPolySubmodule`, `brokenPolySubmodule_def`, `mem_brokenPolySubmodule_iff`, `mem_brokenPolySubmodule_iff_finiteElement`, `polyFunSubmodule_eq_of_ae_eq_interior`, `cellPoly`, `cellPoly_mem_polyFunSubmodule`, `cellPoly_eq_zero_of_notMem`, `ae_eq_cellPoly_on_interior`, `cellPoly_eq_iff`, `cellPoly_eq_cellPolyRep`, `ae_eq_cellPoly_on_closedInterior`, `cellPoly_zero`, `cellPoly_add`, `cellPoly_sub`, `cellPoly_smul`, `cellPolyLM`, `partialX_cellPoly_zero`, `partialY_cellPoly_zero`, `grad2D_cellPoly_zero`, `mkBrokenPoly`, `mkBrokenPoly_ae_eq_assembleBrokenPolyFun`, `cellPoly_mkBrokenPoly`, `brokenPolyEquivPi`, `finiteDimensional_brokenPolySubmodule`, `isClosed_brokenPolySubmodule`, `instCompleteSpaceBrokenPolySubmodule`, `inner_brokenPoly_eq_sum_closedInterior`, `norm_sq_brokenPoly_eq_integral`, `norm_sq_brokenPoly_eq_sum_closedInterior`.
- Interface traces, orientation invariance, & edge-to-element summation: `edgeMinusTrace`, `edgePlusTrace`, `edgeJump`, `edgeAvg`, `edgePlusTrace_eq_zero_of_none`, `edgeJump_eq_neg_of_none`, `edgeAvg_eq_half_of_none`, `edgePlusTrace_eq_of_some`, `edgeJump_eq_of_some`, `edgeAvg_eq_of_some`, `orientedJump`, `orientedAvg`, `orientedJump_swap`, `orientedAvg_swap`, `norm_orientedJump_swap`, `norm_sq_orientedJump_swap`, `orientedJump_smul_outwardNormal2D_swap`, `orientedJump_mul_skewFlux_swap`, `exists_brokenPoly_interior_edgeJump_sq_pos`, `localEdgeIdx`, `sum_mesh_sum_triangleEdge_eq_sum_meshEdges_incidentTriangles`, `sum_mesh_sum_fin3_eq_sum_meshEdges`, `sum_meshEdges_trace_eq_sum_frontier`, `sum_meshEdges_integral_add_trace_eq_sum_frontier`, `sum_meshEdges_weight_trace_le_sum_frontier`.

**Literature-linked results**

- *theorem, exact match* — Orientation symmetries of jumps/averages and global triangle-to-edge trace summation identities. (4 declarations; Arnold, Brezzi, Cockburn & Marini 2002)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Arnold, Brezzi, Cockburn & Marini 2002](https://doi.org/10.1137/s0036142901384162), *Unified Analysis of Discontinuous Galerkin Methods for Elliptic Problems*


### One-Dimensional Broken Polynomial Spaces and Weighted Polynomial Gram Positivity

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.BrokenPolynomials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/BrokenPolynomials.lean) · 68 public theorems · 11 definitions · 1,003 lines

Reusable mathematical infrastructure for one-dimensional discontinuous Galerkin (DG) discretizations: strictly monotone interval meshes, geometrically graded meshes, broken polynomial spaces with left/right cell traces and piecewise evaluation, weighted polynomial Gram positivity and finite-dimensional Riesz representation (including uniform and spherical `r^2` weights), and endpoint/orthogonality normalization of shifted Legendre polynomials.

**Main declarations**

- **Interval meshes, geometric grading, and broken polynomial spaces**: `IsIntervalMesh`, `meshCell`, `meshOpenCell`, `meshHalfOpenCell`, `meshStep`, `geomMesh`, `IsBrokenPoly`, `cellLeftTrace`, `cellRightTrace`, `evalBrokenPoly`, with telescoping cell lengths (`sum_meshStep`), interval integral splitting (`integral_eq_sum_meshCell`), geometric mesh steps (`geomMesh_zero`, `meshStep_geomMesh`, `isIntervalMesh_geomMesh`), broken-space algebraic closure, open-cell and endpoint evaluation (`evalBrokenPoly_eq_eval_of_mem_Ioo`, `evalBrokenPoly_left_trace`, `evalBrokenPoly_left_zero`, `evalBrokenPoly_right_last`), and cell quadrature identities (`integral_evalBrokenPoly_mul_eq`, `integral_evalBrokenPoly_mul_eq_of_mem_meshCell`, `intervalIntegrable_evalBrokenPoly_mul`, `integral_evalBrokenPoly_mul_eq_sum`).
- **Weighted polynomial Gram positivity and Riesz solvability**: `eq_zero_of_integral_sq_mul_weight_eq_zero`, `existsUnique_degreeLE_integral_mul_weight_eq`, with specializations to unit weight `w(r) = 1` (`eq_zero_of_integral_sq_eq_zero`, `existsUnique_degreeLE_integral_mul_eq`) and spherical radial weight `w(r) = r^2` on `0 ≤ a < b` (`eq_zero_of_integral_sq_mul_r_sq_eq_zero`, `existsUnique_degreeLE_integral_mul_r_sq_eq`).
- **Shifted Legendre normalization and affine scaling**: `eval_zero_shiftedLegendreReal`, `eval_one_shiftedLegendreReal`, `integral_shiftedLegendreReal_sq`, `scaledShiftedLegendre`, `eval_scaledShiftedLegendre`, `eval_left_scaledShiftedLegendre`, `eval_right_scaledShiftedLegendre`, `natDegree_scaledShiftedLegendre_le`, `scaledShiftedLegendre_mem_degreeLE`, `integral_scaledShiftedLegendre_sq`, `integral_scaledShiftedLegendre_mul_eq_zero_of_ne`, `integral_scaledShiftedLegendre_mul_eq_zero_of_mem_degreeLE`.

**Literature-linked results**

- *theorem, exact match* — Riesz representation on polynomial spaces and L²-orthonormality of scaled shifted Legendre bases. (3 declarations; Kopriva 2009)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Kopriva 2009](https://doi.org/10.1007/978-90-481-2261-5), *Implementing Spectral Methods for Partial Differential Equations*


### Broken Fractional Sobolev Spaces and Mesh-Interface Trace Operators in One Dimension

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.BrokenSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/BrokenSobolev.lean) · 43 public theorems · 27 definitions · 1,471 lines

This module develops one-dimensional scalar weak derivatives, continuous endpoint traces, fractional 1D Morrey--Campanato embeddings, real-order interval Sobolev spaces $H^s(a, b)$ ($s \ge 0$), broken Sobolev spaces $H^s(\mathcal{E}_h)$ on strict interval subdivisions, inter-element and boundary jump/average trace operators, and the element-boundary to mesh-interface summation identity.

**Main declarations**

- `wkpIntervalDerivStep`, `wkpIntervalDeriv`, `norm_sq_wkp_eq_sum_wkpIntervalDeriv`, `wkpIntervalTrace`, `wkpIntervalDeriv_ae_eq_wkpIntervalTrace`
- `fractionalMorreyConst1D`, `exists_holderRepresentative_of_slobodeckijEnergy1D`
- `IntervalHs`, `intervalHsNorm`, `intervalHsTrace`, `wkpIntervalDeriv_ae_eq_intervalHsTrace`
- `BrokenHs`, `brokenCell`, `brokenHsNorm`, `brokenCellTrace`, `nodeJump`, `nodeAvg`, `sum_cell_boundary_eq_jump_avg`

**Literature-linked results**

- *theorem, exact match* — 1D fractional Morrey–Hölder trace bound and the DG identity expressing cell-boundary sums via jumps and averages. (2 declarations; Maz'ya 2011; Arnold, Brezzi, Cockburn & Marini 2002)

**Sources**: [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Arnold, Brezzi, Cockburn & Marini 2002](https://doi.org/10.1137/s0036142901384162), *Unified Analysis of Discontinuous Galerkin Methods for Elliptic Problems*


### Multi-Dimensional Entropy Fluxes, Uniformly Convex Entropies, and Lax–Friedrichs Brackets

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.EntropyFlux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/EntropyFlux.lean) · 61 public theorems · 5 definitions · 785 lines

Reusable Layer 3 infrastructure for entropy-stable Discontinuous Galerkin (DG) discretizations of multi-dimensional hyperbolic conservation laws over real normed and inner product spaces.

**Main declarations**

- **Normal fluxes**: `normalFlux`, `normalEntropyFlux`, `hasFDerivAt_normalFlux`, `differentiableAt_normalFlux`, `fderiv_normalFlux`, `contDiffOn_normalFlux`, `hasFDerivAt_normalEntropyFlux`, `differentiableAt_normalEntropyFlux`, `fderiv_normalEntropyFlux`, `isSystemEntropyPairOn_normalFlux`, `isSystemEntropyPairOn_normalFlux_of_neZero`, `norm_fderiv_normalFlux_le`, `norm_normalFlux_sub_le`, `norm_flux_component_sub_le`.
- **Uniformly convex entropies**: `IsUniformlyConvexEntropyOn`, `isUniformlyConvexEntropyOn_iff`, `IsUniformlyConvexEntropyOn.norm_fderiv_fderiv_le`, `IsUniformlyConvexEntropyOn.norm_fderiv_sub_le`, `IsUniformlyConvexEntropyOn.bregmanDivergence_ge`, `IsUniformlyConvexEntropyOn.bregmanDivergence_le`, `IsUniformlyConvexEntropyOn.strongConvexOn`, `IsUniformlyConvexEntropyOn.convexOn`.
- **Relative & Lax–Friedrichs entropy fluxes**: `relativeEntropyFlux`, `abs_relativeEntropyFlux_le`, `abs_relativeEntropyFlux_le_bregman`, `abs_relativeEntropyFlux_le_half_alpha_bregman`, `laxFriedrichsEntropyFlux`, `laxFriedrichsEntropyFlux_conservation`, `laxFriedrichsEntropyFlux_normal_conservation`, `laxFriedrichsEntropyFlux_relative_split`, `laxFriedrichs_entropy_bracket_add_bounds`, `laxFriedrichs_entropy_bracket_sub_bounds`, `abs_laxFriedrichsEntropyFlux_sub_le`, `norm_sq_laxFriedrichsFlux_sub_le`.
- **Witnesses**: `isUniformlyConvexEntropyOn_half_norm_sq`, `isSystemEntropyPairOn_smul_half_norm_sq`, `not_isUniformlyConvexEntropyOn_neg_half_norm_sq`.

**Literature-linked results**

- *theorem, exact match* — Bregman-divergence relative entropy flux bound, conservation, and two-sided Lax–Friedrichs entropy bracket inequalities. (4 declarations; Tadmor 1987; Cockburn & Shu 1998)

**Sources**: [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Tadmor 1987](https://doi.org/10.1090/s0025-5718-1987-0890255-3), *The Numerical Viscosity of Entropy Stable Schemes for Systems of Conservation Laws. I*; [Cockburn & Shu 1998](https://doi.org/10.1006/jcph.1998.5892), *The Runge–Kutta Discontinuous Galerkin Method for Conservation Laws V*


### Entropy Jensen Gaps and Multi-Entropy Cell-Average-Preserving Scaling Limiters

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.EntropyScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/EntropyScaling.lean) · 42 public theorems · 5 definitions · 666 lines

Flags: 1 formalization caveat

Reusable Layer 3 mathematical infrastructure for finite-measure entropy Jensen gaps, two-sided quadratic variance bounds via Bregman divergences, and cell-average-preserving scaling limiters enforcing arbitrary (finite or infinite) families of convex entropy inequalities simultaneously.

**Main declarations**

- **Jensen gap and Bregman quadratic bounds**: `jensenGap`, `jensenGap_def`, `jensenGap_const`, `jensenGap_eq_setAverage_bregmanDivergence`, `jensenGap_ge_of_bregman_lower`, `jensenGap_le_of_bregman_upper`, `jensenGap_ge_div_measureReal`, `jensenGap_le_div_measureReal`, `jensenGap_nonneg_of_bregman_nonneg`.
- **Cell-average-preserving scaling path and profile**: `entropyScalingPath`, `entropyScalingPath_def`, `entropyScalingPath_apply`, `entropyScalingPath_zero`, `entropyScalingPath_one`, `entropyScalingPath_eq_convex_comb`, `entropyScalingPath_mem`, `setAverage_entropyScalingPath`, `entropyScalingProfile`, `entropyScalingProfile_def`, `entropyScalingProfile_one`, `entropyScalingProfile_zero`, `entropyScalingProfile_le_affine`.
- **Single- and multi-entropy scaling limiters**: `singleEntropyLimiterParam`, `singleEntropyLimiterParam_def`, `singleEntropyLimiterParam_eq_one_of_le`, `singleEntropyLimiterParam_eq_div_of_lt`, `singleEntropyLimiterParam_nonneg`, `singleEntropyLimiterParam_le_one`, `singleEntropyLimiterParam_mem_Icc`, `affine_bound_of_le_singleEntropyLimiterParam`, `affine_bound_singleEntropyLimiterParam`, `entropyScalingProfile_le_of_le_singleEntropyLimiterParam`, `entropyScalingProfile_singleEntropyLimiterParam_le`, `multiEntropyLimiterParam`, `multiEntropyLimiterParam_def`, `multiEntropyLimiterParam_eq_iInf`, `multiEntropyLimiterParam_of_isEmpty`, `multiEntropyLimiterParam_nonneg`, `multiEntropyLimiterParam_le_one`, `multiEntropyLimiterParam_mem_Icc`, `multiEntropyLimiterParam_le`, `entropyScalingPath_multiEntropyLimiterParam_mem`, `entropyScalingProfile_multiEntropyLimiterParam_le`.
- **Nontrivial positive and negative witnesses**: `singleEntropyLimiterParam_witness_fin2`, `multiEntropyLimiterParam_witness_fin2`, `singleEntropyLimiterParam_neg_witness_fin2`, `jensenGap_sign_witness_fin2`.

**Literature-linked results**

- *theorem, exact match* — Validity in [0, 1] and simultaneous satisfaction of all convex entropy budgets by the multi-entropy scaling limiter. (3 declarations; Zhang & Shu 2010; Tadmor 1987)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Zhang & Shu 2010](https://doi.org/10.1016/j.jcp.2009.12.030), *On maximum-principle-satisfying high order schemes for scalar conservation laws*; [Tadmor 1987](https://doi.org/10.1090/s0025-5718-1987-0890255-3), *The Numerical Viscosity of Entropy Stable Schemes for Systems of Conservation Laws. I*


### Zalesak Flux-Corrected Transport Limiting

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.FluxCorrectedTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/FluxCorrectedTransport.lean) · 20 public theorems · 6 definitions · 319 lines

Formalizes the multidimensional Zalesak flux-corrected transport (FCT) limiting algorithm on finite index sets, establishing bound preservation, global positivity preservation, and discrete conservation when nodal correction factors are shared across incident elements.

**Main declarations**

- `NumericalAnalysis.DiscontinuousGalerkin.zalesakPosSum`: sum of positive antidiffusive fluxes $P^+ = \sum_{p \in s} \max(0, f_p)$.
- `NumericalAnalysis.DiscontinuousGalerkin.zalesakNegSum`: sum of negative antidiffusive fluxes $P^- = \sum_{p \in s} \min(0, f_p)$.
- `NumericalAnalysis.DiscontinuousGalerkin.zalesakBoundRatioPos`: upper Zalesak bound ratio $R^+ = \min(1, Q^+ / P^+)$ (with $R^+ = 1$ when $P^+ \le 0$).
- `NumericalAnalysis.DiscontinuousGalerkin.zalesakBoundRatioNeg`: lower Zalesak bound ratio $R^- = \min(1, Q^- / P^-)$ (with $R^- = 1$ when $P^- \ge 0$).
- `NumericalAnalysis.DiscontinuousGalerkin.zalesakFactor`: nodal/face Zalesak correction factor $\alpha_p \in [0, 1]$.
- `NumericalAnalysis.DiscontinuousGalerkin.fctUpdate`: flux-corrected scalar update $u^{n+1} = u^L + \gamma^{-1} \sum_{p \in s} \alpha_p f_p$.
- `NumericalAnalysis.DiscontinuousGalerkin.fctUpdate_le_upper`: upper local bound preservation.
- `NumericalAnalysis.DiscontinuousGalerkin.lower_le_fctUpdate`: lower local bound preservation.
- `NumericalAnalysis.DiscontinuousGalerkin.fctUpdate_nonneg`: non-negativity preservation for non-negative low-order states.
- `NumericalAnalysis.DiscontinuousGalerkin.fctUpdate_pos`: strict positivity preservation for strictly positive low-order states.
- `NumericalAnalysis.DiscontinuousGalerkin.sum_fctUpdate_eq_of_nodal_zero`: global discrete conservation across elements sharing node-based correction factors.

**Literature-linked results**

- *theorem, exact match* — Discrete maximum principle (upper/lower bound and positivity preservation) and conservation of Zalesak's FCT update. (6 declarations; Zalesak 1979; Boris & Book 1973)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Zalesak 1979](https://doi.org/10.1016/0021-9991(79)90051-2), *Fully multidimensional flux-corrected transport algorithms for fluids*; [Boris & Book 1973](https://doi.org/10.1016/0021-9991(73)90147-2), *Flux-corrected transport. I. SHASTA, a fluid transport algorithm that works*


### Interior Gauss–Legendre Spectral-Element Collocation and Exact Diagonal Mass Matrices

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.GaussCollocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/GaussCollocation.lean) · 48 public theorems · 7 definitions · 693 lines

Paper-independent mathematical infrastructure for interior Gauss–Legendre (GL) spectral-element collocation on `[a, b]` and `[ax, bx] × [ay, by_]`: physical GL nodes and quadrature weights, affine polynomial quadrature exactness up to degree `2 * p + 1`, exact univariate and bivariate `L^2` orthogonality of Lagrange cardinal nodal bases (yielding an exact diagonal `L^2` Gram matrix without mass lumping, per Kopriva–Gassner 2010 and Gassner–Kopriva 2011), and diagonal Jacobian-area collocation moment transfer operators.

**Main declarations**

- **Physical Gauss–Legendre nodes and weights on `[a, b]`**: `glPhysNodes`, `glPhysWeights`, with strict interiority (`lt_glPhysNodes`, `glPhysNodes_lt`, `glPhysNodes_mem_Ioo`), closed-interval containment (`glPhysNodes_mem_Icc`), strict monotonicity (`strictMono_glPhysNodes`), injectivity (`injective_glPhysNodes`), strict weight positivity (`glPhysWeights_pos`), and weight sum (`sum_glPhysWeights`).
- **Affine polynomial quadrature exactness on `[a, b]`**: `integral_eval_poly_eq_sum_glPhysWeights` establishing exactness for all polynomials `P : ℝ[X]` of degree `P.natDegree ≤ 2 * p + 1` and all endpoints `a, b : ℝ`.
- **1D interior GL Lagrange cardinal basis and exact `L^2` orthogonality**: `glLagrange1D`, with cardinal Kronecker-delta evaluation (`eval_glLagrange1D_node`), partition of unity (`sum_eval_glLagrange1D`), degree bound (`natDegree_glLagrange1D_le`), exact `L^2` orthogonality (`integral_glLagrange1D_mul`), and weight-integral identity (`integral_glLagrange1D`).
- **2D tensor-product GL Lagrange basis, nodal expansion, and exact diagonal `L^2` Gram matrix**: `glTensorLagrange2D`, `glNodalExpansion2D`, `glExactMassMatrix2D`, with cardinal evaluation, partition of unity, constant reproduction, linearity, exact 2D `L^2` orthogonality (`integral_glTensorLagrange2D_mul`), Parseval inner-product and mean identities (`integral_glNodalExpansion2D_mul`, `integral_glNodalExpansion2D`), `L^2` norm faithfulness (`integral_glNodalExpansion2D_sq_eq_zero_iff`), diagonal factorization (`glExactMassMatrix2D_eq_diagonal`), symmetry (`isSymm_glExactMassMatrix2D`), positive definiteness (`posDef_glExactMassMatrix2D`), and determinant invertibility (`isUnit_det_glExactMassMatrix2D`).
- **Diagonal collocation subcell moment transfer and cubic (`p = 3`) witnesses**: `subcellMomentMap`, `toMatrix'_subcellMomentMap`, `det_toMatrix'_subcellMomentMap`, and concrete `p = 3` (`4 × 4 = 16` DOF) witnesses contrasting strict interiority `0 < glPhysNodes 0 1 3 0` with the Gauss–Lobatto boundary node `gllPhysNodes 0 1 3 0 = 0`.

**Literature-linked results**

- *theorem, exact match* — Exact diagonality and positive definiteness of the 2D GL mass matrix and nonsingularity of the subcell moment map. (3 declarations; Kopriva 2009)

**Sources**: [Kopriva 2009](https://doi.org/10.1007/978-90-481-2261-5), *Implementing Spectral Methods for Partial Differential Equations*; [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Patera 1984](https://doi.org/10.1016/0021-9991(84)90128-1), *A spectral element method for fluid dynamics: Laminar flow in a channel expansion*


### One-Dimensional Gauss–Radau Polynomial Projections

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.GaussRadauProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/GaussRadauProjection.lean) · 73 public theorems · 10 definitions · 1,300 lines

Reusable mathematical infrastructure for the Cockburn–Shu left and right Gauss–Radau polynomial projections on 1D interval cells and broken polynomial spaces: modal `L^2` projection, left/right Gauss–Radau polynomial definitions, degree bounds, exact endpoint interpolation, `L^2([a, b])`-orthogonality against `Polynomial.degreeLE ℝ (k - 1)`, uniqueness, polynomial reproduction, linearity, uniform `L^∞` stability, optimal `O((b - a)^{k+1})` approximation error bounds for `C^{k+1}` functions, explicit `k = 1` unit-interval formulas, and degree-`(k + 1)` sharpness witnesses.

**Main declarations**

- **Modal `L^2` and Gauss–Radau projection operators**: `polyL2Proj`, `gaussRadauLeftPoly`, `gaussRadauLeftProj`, `gaussRadauRightPoly`, `gaussRadauRightProj`, `brokenGaussRadauLeftProj`, `brokenGaussRadauRightProj`.
- **Characterization, uniqueness, reproduction, and broken-space traces**: `gaussRadauLeftPoly_mem_degreeLE`, `gaussRadauLeftProj_mem_degreeLE`, `natDegree_gaussRadauLeftPoly_le`, `natDegree_gaussRadauLeftProj_le`, `eval_left_gaussRadauLeftPoly`, `eval_left_gaussRadauLeftProj`, `integral_gaussRadauLeftPoly_mul_eq`, `integral_gaussRadauLeftProj_mul_eq`, `eq_gaussRadauLeftPoly_of_ortho_of_eval_left`, `gaussRadauLeftProj_poly_eq`, `gaussRadauRightPoly_mem_degreeLE`, `gaussRadauRightProj_mem_degreeLE`, `natDegree_gaussRadauRightPoly_le`, `natDegree_gaussRadauRightProj_le`, `eval_right_gaussRadauRightPoly`, `eval_right_gaussRadauRightProj`, `integral_gaussRadauRightPoly_mul_eq`, `integral_gaussRadauRightProj_mul_eq`, `eq_gaussRadauRightPoly_of_ortho_of_eval_right`, `gaussRadauRightProj_poly_eq`, `isBrokenPoly_brokenGaussRadauLeftProj`, `isBrokenPoly_brokenGaussRadauRightProj`, `cellLeftTrace_brokenGaussRadauLeftProj`, `cellRightTrace_brokenGaussRadauRightProj`.
- **Uniform `L^∞` stability and optimal `O((b - a)^{k+1})` error bounds**: `shiftedLegendreBound`, `gaussRadauConst`, `gaussRadauConst_pos`, `abs_eval_gaussRadauLeftProj_le`, `abs_eval_gaussRadauRightProj_le`, `abs_eval_gaussRadauLeftProj_sub_le`, `abs_eval_gaussRadauRightProj_sub_le`, `abs_eval_brokenGaussRadauLeftProj_sub_le`, `abs_eval_brokenGaussRadauRightProj_sub_le`.
- **Explicit `k = 1` formulas and degree-`(k + 1)` sharpness**: `gaussRadauLeftPoly_one_unit_eq`, `gaussRadauLeftProj_one_unit_sq`, `gaussRadauRightProj_one_unit_sq`, `gaussRadauLeftProj_pow_succ_ne`, `gaussRadauRightProj_pow_succ_ne`, `exists_eval_gaussRadauLeftProj_pow_succ_ne`.

**Literature-linked results**

- *theorem, exact match* — Exact endpoint trace reproduction and uniform error bounds for Gauss–Radau projections. (3 declarations; Castillo, Cockburn, Perugia & Schötzau 2000; Cockburn & Shu 1998)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Castillo, Cockburn, Perugia & Schötzau 2000](https://doi.org/10.1137/s0036142900371003), *An A Priori Error Analysis of the Local Discontinuous Galerkin Method for Elliptic Problems*; [Cockburn & Shu 1998](https://doi.org/10.1137/s0036142997316712), *The Local Discontinuous Galerkin Method for Time-Dependent Convection-Diffusion Systems*


### Harmonic-Weighted DG Interface Operators, Affine Edge Norms, and Interior-Penalty Stability

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.HarmonicPenalty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/HarmonicPenalty.lean) · 62 public theorems · 8 definitions · 600 lines

Mathematical infrastructure for weighted interior-penalty discontinuous Galerkin (DG) and discontinuous virtual element methods (DVEM) with heterogeneous diffusion coefficients.

**Main declarations**

- **Harmonic-weighted interface weights and averages**: `harmonicMean`, `harmonicWeightLeft`, `harmonicWeightRight`, `weightedAvg`, with symmetry (`harmonicMean_comm`, `weightedAvg_comm`), normalization (`harmonicWeightLeft_add_right`), flux-average identity (`weightedAvg_flux`), consistency (`weightedAvg_const`), two-sided minimum bounds (`min_le_harmonicMean`, `harmonicMean_le_two_mul_min`), square-root trace-weight bounds (`harmonicMean_sq_le_two_mul_left`, `harmonicMean_le_sqrt_two_mul_left`), and monotonicity (`harmonicMean_mono`).
- **Exact 1D affine ($P_1$) edge $L^2$ identity and norm equivalence**: `edgeAffine`, `edgeP1NormSq`, exact unit and physical interval integral formulas (`intervalIntegral_unit_affine_sq`, `intervalIntegral_edgeAffine_sq`, `three_mul_intervalIntegral_edgeAffine_sq`), two-sided discrete norm equivalence (`edgeP1NormSq_lower`, `edgeP1NormSq_upper`, `intervalIntegral_edgeAffine_sq_bounds`), and sharpness witnesses (`edgeP1NormSq_lower_eq`, `edgeP1NormSq_upper_eq`).
- **Partition-of-unity $P_1$ edge jump stability**: `sum_sq_le_one_of_nonneg_sum_one`, `sum_edgeP1NormSq_pou_le`, and `sum_intervalIntegral_edgeAffine_pou_le`.
- **Abstract symmetric interior-penalty (SIPG) coercivity and continuity**: `sipgBilinear`, `sipgEnergySq`, `sipgBilinear_symm`, `sipgBilinear_coercive`, `sipgBilinear_continuous`, together with nontrivial finite-dimensional witnesses on `Fin 2 → ℝ` demonstrating coercivity, continuity, and necessity of a sufficiently large penalty parameter (`sipg_fin2_witness`, `sipg_fin2_penalty_necessary`).

**Literature-linked results**

- *theorem, exact match* — Symmetry, coercivity, continuity, and penalty-threshold necessity for the harmonic-weighted SIPG bilinear form. (4 declarations; Dryja 2003; Arnold, Brezzi, Cockburn & Marini 2002)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Dryja 2003](https://doi.org/10.2478/cmam-2003-0007), *On Discontinuous Galerkin Methods for Elliptic Problems with Discontinuous Coefficients*; [Arnold, Brezzi, Cockburn & Marini 2002](https://doi.org/10.1137/s0036142901384162), *Unified Analysis of Discontinuous Galerkin Methods for Elliptic Problems*


### Local Hermite--Taylor Approximation, Inverse Estimates, and Fourth-Order Broken IBP

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.HermiteTaylorApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/HermiteTaylorApprox.lean) · 5 public theorems · 2 definitions · 1,465 lines

This module builds on `PaperLib.NumericalAnalysis.DiscontinuousGalerkin.IntervalBrokenPoly` and `PaperLib.NumericalAnalysis.FiniteElement.SpaceTimePrism.Inverse` to establish:

1. **Higher-order polynomial inverse estimates on `D_k(ℰ_h)`**: cellwise `L²`-seminorm and endpoint-trace inverse inequalities for arbitrary derivative orders `j ≥ 0` of polynomials in `Polynomial.degreeLE ℝ k` on `(a, b)`, induced by iterating the 1D `H¹ → L²` and `L^∞ → L²` inverse inequalities from `PaperLib.NumericalAnalysis.FiniteElement.SpaceTimePrism.Inverse`.
2. **Fourth-order broken integration by parts on `BrokenHs hx s` (`s ≥ 4`)**: proving for any `u, v ∈ BrokenHs hx s` with `s ≥ 4` the exact identity expressing `∑_i ∫_{I_i} u^{(4)} v` in terms of `∑_i ∫_{I_i} u'' v''` and mesh-interface jump/average pairings at `x_0, …, x_N`.
3. **Local Hermite--Taylor approximation on `(a, b)` for `s > 7/2` and `k ≥ 3`**: constructing for every `u ∈ IntervalHs a b s` a polynomial `P ∈ Polynomial.degreeLE ℝ k` that matches the endpoint traces `(u(a), u(b), u'(a), u'(b))` and satisfies optimal `h^{μ - j}` approximation bounds (`h = b - a`, `μ = min((k : ℝ) + 1, s)`) for derivative orders `j ≤ 3` in `L²(a, b)` and for endpoint trace derivatives `j ≤ 3`.

**Main declarations**

- `exists_setIntegral_Ioo_iteratedDeriv_poly_sq_le`, `exists_eval_iteratedDeriv_poly_sq_le`
- `sum_cell_fourthDeriv_mul_eq_bilinear_ibp`
- `exists_hermiteTaylorPoly_approx`

**Literature-linked results**

- *theorem, exact match* — Polynomial L²/trace inverse estimates, fourth-order broken IBP, and local Hermite–Taylor approximation error bounds. (4 declarations; Brenner & Scott 2002; Mozolevski, Süli & Bösing 2006)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Mozolevski, Süli & Bösing 2006](https://doi.org/10.1007/s10915-006-9100-1), *hp-Version a priori Error Analysis of Interior Penalty Discontinuous Galerkin Finite Element Approximations to the Biharmonic Equation*


### Optimal `L²` Error Estimate for Fourth-Order Symmetric Broken-Hessian IPDG

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.HessianDualityError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/HessianDualityError.lean) · 7 public theorems · 4 definitions · 831 lines

This module proves the Aubin--Nitsche duality `O(h^μ)` `L²(a, b)` error estimate `exists_sipg_L2_error_le` for fourth-order symmetric broken-Hessian interior penalty DG (`ε = -1`, `s ≥ 4`, `k ≥ 3`), together with the downward order-restriction linear map `brokenHsCast4 : BrokenHs hx s →ₗ[ℝ] BrokenHs hx 4` (`s ≥ 4`).

**Main declarations**

- `brokenHsCast4`, `brokenCell_brokenHsCast4`, `brokenCellTrace_brokenHsCast4`, `nodeJump_brokenHsCast4`, `dgBiharmonicNormSq_brokenHsCast4`, `nodeAvg_brokenHsCast4`, `biharmonicIPBilinear_brokenHsCast4`
- `exists_sipg_L2_error_le`

**Literature-linked results**

- *theorem, exact match* — Optimal L²(a, b) convergence rate for symmetric interior penalty DG on the 1D clamped biharmonic equation. (1 declaration; Mozolevski, Süli & Bösing 2006; Baker 1977)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Mozolevski, Süli & Bösing 2006](https://doi.org/10.1007/s10915-006-9100-1), *hp-Version a priori Error Analysis of Interior Penalty Discontinuous Galerkin Finite Element Approximations to the Biharmonic Equation*; [Baker 1977](https://doi.org/10.1090/s0025-5718-1977-0431742-5), *Finite Element Methods for Elliptic Equations Using Nonconforming Elements*


### Enriched Continuity and Energy Error Estimate for Broken-Hessian IPDG

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.HessianEnergyError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/HessianEnergyError.lean) · 11 public theorems · 0 definitions · 1,190 lines

This module proves enriched continuity of `biharmonicIPBilinear`, the global Hermite--Taylor broken-polynomial interpolant error bound, and the optimal `O(h^{μ - 2})` DG energy error estimate `exists_dgBiharmonic_energy_error_le`.

**Main declarations**

- `exists_biharmonicIPBilinear_cont_on_poly`
- `exists_clamped_hermiteInterpolant_approx`
- `dgBiharmonicNormSq_sub_le`
- `exists_dgBiharmonic_energy_error_le`

**Literature-linked results**

- *theorem, exact match* — Enriched continuity, global Hermite interpolant estimate, and optimal broken-Hessian DG energy-norm error bound. (3 declarations; Mozolevski, Süli & Bösing 2006; Baker 1977)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Mozolevski, Süli & Bösing 2006](https://doi.org/10.1007/s10915-006-9100-1), *hp-Version a priori Error Analysis of Interior Penalty Discontinuous Galerkin Finite Element Approximations to the Biharmonic Equation*; [Baker 1977](https://doi.org/10.1090/s0025-5718-1977-0431742-5), *Finite Element Methods for Elliptic Equations Using Nonconforming Elements*


### Broken Polynomial Spaces and Clamped Biharmonic 1D Regularity

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.IntervalBrokenPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/IntervalBrokenPoly.lean) · 16 public theorems · 13 definitions · 1,448 lines

This module builds on `PaperLib.NumericalAnalysis.DiscontinuousGalerkin.BrokenSobolev` to establish:

1. **Embedding of `C^m` functions and polynomials into `W^{m,2}(a, b)` and `IntervalHs a b s`**: every `f : ℝ → ℝ` with `ContDiff ℝ m f` (in particular every polynomial `P : ℝ[X]`) defines a canonical element of `W^{m,2}(a, b)` and `IntervalHs a b s` whose `j`-th weak derivative and continuous trace `intervalHsTrace hab j` agree with `iteratedDeriv j f` on `[a, b]`.
2. **Global Sobolev restriction `H^s(a, b) →ₗ[ℝ] H^s(ℰ_h)` and vanishing interior jumps**: restricting a global `u ∈ IntervalHs a b s` to a strict mesh `x` yields an element of `BrokenHs hx s` whose interior jumps `[∂^j u(x_n)]` (`1 ≤ n ≤ N - 1`) vanish whenever `(j : ℝ) + 1 / 2 < s`.
3. **Broken polynomial space `D_k(ℰ_h)` on a 1D mesh**: defined as a submodule of `BrokenHs hx s` consisting of classes agreeing on each cell `I_i` with a polynomial in `Polynomial.degreeLE ℝ k`, together with piecewise polynomial assembly from any tuple `P : Fin N → ℝ[X]` of cell polynomials of degree at most `k`, exact evaluation of `brokenCellTrace` as classical polynomial derivatives, linear isomorphism `(Fin N → Polynomial.degreeLE ℝ k) ≃ₗ[ℝ] BrokenHsPolySpace hx s k`, and `FiniteDimensional ℝ (BrokenHsPolySpace hx s k)`.
4. **Clamped biharmonic 1D boundary-value regularity (`u'''' = f` in `(a, b)`, `u(a) = u'(a) = u(b) = u'(b) = 0`)**: explicit Green/Hermite lifting showing that for every `f ∈ L²(a, b)` there exists a unique `u ∈ W^{4,2}(a, b)` with `wkpIntervalDeriv a b 4 4 u = f` and vanishing clamped endpoint traces at `a` and `b`, satisfying the elliptic regularity bound `‖u‖ ≤ clampedBiharmonicConst a b * ‖f‖`.

**Main declarations**

- `wkpOfContDiff`, `wkpIntervalDeriv_wkpOfContDiff_ae_eq`, `wkpIntervalTrace_wkpOfContDiff`
- `intervalHsOfContDiff`, `intervalHsOfPolynomial`, `intervalHsTrace_intervalHsOfPolynomial`
- `brokenHsOfGlobal`, `nodeJump_brokenHsOfGlobal_interior_eq_zero`
- `brokenHsPolySubmodule`, `BrokenHsPolySpace`, `brokenPolyOfTuple`, `brokenCellTrace_brokenPolyOfTuple`, `brokenPolyLinearEquiv`, `finiteDimensional_brokenPolySpace`
- `clampedBiharmonicConst`, `existsUnique_clampedBiharmonic_wkp4`

**Literature-linked results**

- *theorem, exact match* — Zero interior jumps for globally smooth functions and existence/uniqueness of W^{4,2} solutions to the 1D clamped biharmonic BVP. (2 declarations; Brenner & Scott 2002; Evans 2010)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### One-Dimensional Uniform-Mesh LDG Discretizations and Gauss–Legendre Nodal Diagonalization

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.IntervalLDG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/IntervalLDG.lean) · 143 public theorems · 29 definitions · 1,482 lines

Reusable infrastructure for 1D Local Discontinuous Galerkin (LDG) discretizations on uniform partitions of `[a, b]`: uniform cell partitions and affine cell mappings, the broken polynomial space `E_h` (`BrokenPolySpace`) with exact cellwise `L²` inner product and piecewise realization, the orthogonal nodal Gauss–Legendre basis with exact mass diagonalization and source quadrature, scalar Lax–Friedrichs fluxes, and alternating numerical fluxes (`A1` and `A2`).

**Main declarations**

- `uniformCellWidth`, `uniformVertex`, `cellAffineMap`, `cellInvAffineMap`, `cellInvAffinePoly`, `uniformCellWidth_pos`, `uniformVertex_zero`, `uniformVertex_nat_last`, `strictMono_uniformVertex`, `cellInvAffineMap_cellAffineMap`, `cellAffineMap_cellInvAffineMap`, `hasDerivAt_cellAffineMap`, `deriv_cellAffineMap`, `intervalIntegral_comp_cellAffineMap`.
- `BrokenPolySpace`, `finrank_brokenPolySpace`, `cellEval`, `cellDeriv`, `leftTrace`, `rightTrace`, `brokenPolyInner`, `brokenPolyInner_comm`, `brokenPolyInner_self_nonneg`, `brokenPolyInner_pos_of_ne_zero`, `brokenPolyToFun`, `integral_Ioc_brokenPolyToFun_mul`.
- `glRefNodes`, `glRefWeights`, `integral_ref_eq_sum_glRefWeights`, `glCellQuadrature`, `glBrokenBasis`, `cellEval_glBrokenBasis_at_node`, `brokenPolyToFun_glBrokenBasis_at_node`, `glBrokenBasis_linearIndependent`, `eq_sum_glBrokenBasis`, `brokenPolyInner_glBrokenBasis`.
- `ldgConvCell`, `ldgSourceCell`, `ldgDiffCell`, `ldgGradCell`, `ldgConvGlobal`, `ldgSourceGlobal`, `ldgDiffGlobal`, `ldgGradGlobal`, `glCellQuadrature_source_glBrokenBasis`, `ldgSourceCell_glBrokenBasis_eq_quad`, `ldgSourceGlobal_glBrokenBasis_of_poly`, `scalarLaxFriedrichsFlux`, `scalarLaxFriedrichsFlux_consistent`, `scalarLaxFriedrichsFlux_mono`, `leftInterfaceTrace`, `rightInterfaceTrace`, `altLeftRight`, `altRightLeft`, `ldgGradCell_eq_deriv_add_jump`, `ldgDiffCell_add_ldgGradCell`, `ldgDiffGlobal_add_ldgGradGlobal_altLeftRight`, `ldgDiffGlobal_add_ldgGradGlobal_altRightLeft`, `ldgDiffGlobal_nonpos_of_altLeftRight`, `ldgDiffGlobal_nonpos_of_altRightLeft`, `ldgDiffGlobal_const_nonpos_of_altLeftRight`, `ldgDiffGlobal_const_nonpos_of_altRightLeft`.
- `witness_finrank_two_one`, `witness_mass_diag_two_one`, `witness_alt_cancel_two_one`.

**Literature-linked results**

- *theorem, exact match* — Discrete integration-by-parts skew-adjointness and nonpositivity (L² energy stability) of alternating-flux LDG diffusion. (4 declarations; Cockburn & Shu 1998; Castillo, Cockburn, Perugia & Schötzau 2000)

**Sources**: [Kopriva 2009](https://doi.org/10.1007/978-90-481-2261-5), *Implementing Spectral Methods for Partial Differential Equations*; [Cockburn & Shu 1998](https://doi.org/10.1137/s0036142997316712), *The Local Discontinuous Galerkin Method for Time-Dependent Convection-Diffusion Systems*; [Castillo, Cockburn, Perugia & Schötzau 2000](https://doi.org/10.1137/s0036142900371003), *An A Priori Error Analysis of the Local Discontinuous Galerkin Method for Elliptic Problems*


### Modal Polynomial Bases, Weighted Vandermonde–QR, and Pointwise Positivity Limiters

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.ModalBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/ModalBasis.lean) · 85 public theorems · 13 definitions · 1,004 lines

Flags: 1 formalization caveat

Reusable Layer 3 infrastructure for modal discontinuous Galerkin (DG) methods on reference and physical elements: volume-normalized continuous and discrete $L^2$ inner products and cell-average modal recovery, bivariate total-degree ($P_p$) versus tensor-degree ($Q_p$) dimension formulas and the $[0, 1]^2$ orthonormal $P_1$ modal basis, quadrature-weighted Vandermonde–QR modal orthonormalization with constant-mode preservation and chain-rule gradient transformations, and Zhang–Shu pointwise positivity-preserving scaling limiters for concave functionals.

**Main declarations**

- `normalizedL2Inner`, `normalizedL2Inner_comm`, `normalizedL2Inner_add_left`, `normalizedL2Inner_add_right`, `normalizedL2Inner_smul_left`, `normalizedL2Inner_smul_right`, `normalizedL2Inner_self_nonneg`, `normalizedL2Inner_const_one`, `abs_eq_inv_sqrt_of_unnormalized_unit`, `modalExpansion`, `modalExpansion_zero`, `modalExpansion_add`, `modalExpansion_smul`, `modalExpansion_pi_apply`, `setAverage_modalExpansion_eq`, `discreteNormalizedInner`, `discreteNormalizedInner_comm`, `discreteNormalizedInner_add_left`, `discreteNormalizedInner_add_right`, `discreteNormalizedInner_smul_left`, `discreteNormalizedInner_smul_right`, `discreteNormalizedInner_self_nonneg`, `discreteNormalizedInner_const_one`, `discreteNormalizedInner_eq_normalizedL2Inner`.
- `finrank_restrictTotalDegree_fin2`, `finrank_restrictDegree_fin2`, `finrank_restrictTotalDegree_fin2_lt_restrictDegree_fin2`, `unitSqBasis`, `unitSqMvBasis`, `intervalIntegral_unitSqBasis_mul`, `linearIndependent_unitSqBasis`, `linearIndependent_unitSqMvBasis`, `unitSqRestrictTotalDegreeBasis`.
- `vandermondeMatrix`, `sqrtWeightDiag`, `invSqrtWeightDiag`, `invSqrtWeightDiag_mul_eq_mul_inv`, `transpose_mul_diagonal_mul_eq_one`, `sum_weight_mul_nodalModal_eq_ite`, `vandermonde_qr_diag_const_eq_one`, `vandermonde_qr_const_mode_eq_one`, `exists_weighted_vandermonde_qr`, `qrModalBasis`, `vandermondeMatrix_qrModalBasis`, `vandermondeMatrix_qrModalBasis_eq_nodal`, `bboxMap`, `bboxMap_mem_Icc`, `derivX_qrModalBasis_bboxMap`, `derivY_qrModalBasis_bboxMap`, `derivX_qrModalBasis_bboxMap_of_mem_Icc`, `derivY_qrModalBasis_bboxMap_of_mem_Icc`.
- `singlePositivityParam`, `pointwisePositivityParam`, `pointwisePositivityParam_mem_Icc`, `entropyScalingPath_pointwisePositivityParam_mem`, `le_pointwisePositivity_entropyScalingPath`, `setAverage_entropyScalingPath_pointwisePositivityParam`, `pointwisePositivityParam_eq_one_of_forall_le`, `pointwisePositivityLimiter_spec`, `pointwisePositivityParam_witness_fin2`, `pointwisePositivityParam_unactivated_witness_fin2`, `pointwisePositivityParam_nonconcave_counterexample`, `vandermonde_qr_witness_fin2`.

**Literature-linked results**

- *theorem, exact match* — Pointwise lower-bound enforcement and exact cell-average conservation of the Zhang–Shu positivity scaling limiter. (4 declarations; Zhang & Shu 2010)

**Sources**: [Kopriva 2009](https://doi.org/10.1007/978-90-481-2261-5), *Implementing Spectral Methods for Partial Differential Equations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Zhang & Shu 2010](https://doi.org/10.1016/j.jcp.2009.12.030), *On maximum-principle-satisfying high order schemes for scalar conservation laws*


### Nodal Discontinuous Galerkin Discretization of Planar Advection

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.NodalAdvection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/NodalAdvection.lean) · 91 public theorems · 17 definitions · 906 lines

Mathematical infrastructure for nodal discontinuous Galerkin (DG) discretizations of two-dimensional scalar advection on tensor-product rectangular elements using Gauss–Lobatto– Legendre (GLL) quadrature and local Lax–Friedrichs numerical fluxes.

**Main declarations**

- **Affine reference mappings and physical GLL nodes**: `affineFromUnit`, `affineFromRef`, `gllPhysNodes`, `gllRefWeights`, with strict monotonicity (`strictMono_gllPhysNodes`), injectivity (`injective_gllPhysNodes`), endpoint interpolation (`gllPhysNodes_zero`, `gllPhysNodes_last`), strict weight positivity (`gllRefWeights_pos`), and weight normalization (`sum_gllRefWeights`).
- **Tensor-product 2D Lagrange nodal basis and expansion**: `tensorLagrange2D`, `nodalExpansion2D`, with cardinal Kronecker-delta property (`tensorLagrange2D_node`), partition of unity (`sum_tensorLagrange2D`), nodal evaluation (`nodalExpansion2D_node`), and linearity.
- **1D and 2D GLL mass, differentiation, and stiffness matrices**: `massMatrix1D`, `massMatrix2D`, `refMassMatrix2D`, `diffMatrix1D`, `diffMatrix2DX`, `diffMatrix2DY`, `stiffnessMatrix2DX`, `stiffnessMatrix2DY`, with symmetry (`isSymm_massMatrix1D`, `isSymm_massMatrix2D`), positive definiteness (`posDef_massMatrix1D`, `posDef_massMatrix2D`, `posDef_massMatrix2D_gll`), explicit invertibility (`isUnit_det_massMatrix2D`, `isUnit_det_massMatrix2D_gll`), and zero row-sum property of `diffMatrix1D` (`sum_diffMatrix1D_row`).
- **Local Lax–Friedrichs numerical flux and inflow boundary**: `inflowBoundary`, `laxFriedrichsWaveSpeed`, `laxFriedrichsFlux`, with consistency (`laxFriedrichsFlux_consistent`), free-exit recovery (`laxFriedrichsFlux_freeExit`), normal flux conservation (`laxFriedrichsFlux_normal_conservative`), affine interior/exterior normal splitting (`laxFriedrichsFlux_normal_affine_split`), and exact upwinding on outflow and inflow faces (`laxFriedrichsFlux_normal_upwind_outflow`, `laxFriedrichsFlux_normal_upwind_inflow`).
- **Conservative/convective advection equivalence and rectangular integration by parts**: `conservativeAdvection_eq_convective_of_divFree`, `rect_advection_ibp_of_divFree`.
- **Non-vacuity and non-tautology witnesses**: explicit nontrivial witnesses for `inflowBoundary`, `laxFriedrichsFlux`, and `massMatrix2D` on `Fin 2 × Fin 2` (`N = 1`).

**Literature-linked results**

- *theorem, exact match* — Consistency and conservation of the local Lax–Friedrichs flux and rectangular integration by parts for divergence-free advection. (3 declarations; Kopriva 2009; Cockburn & Shu 1998)

**Sources**: [Kopriva 2009](https://doi.org/10.1007/978-90-481-2261-5), *Implementing Spectral Methods for Partial Differential Equations*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Patera 1984](https://doi.org/10.1016/0021-9991(84)90128-1), *A spectral element method for fluid dynamics: Laminar flow in a channel expansion*; [Cockburn & Shu 1998](https://doi.org/10.1006/jcph.1998.5892), *The Runge–Kutta Discontinuous Galerkin Method for Conservation Laws V*


### Planar Multi-Index Polynomial Calculus and Local Sobolev Seminorms

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.PolySobolevSeminorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/PolySobolevSeminorm.lean) · 36 public theorems · 5 definitions · 621 lines

Reusable mathematical foundation on `Vec2 = EuclideanSpace ℝ (Fin 2)` for simplicial discontinuous Galerkin (DG) and direct discontinuous Galerkin (DDG) Sobolev inverse and trace estimates:

1. **Iterated planar partial derivatives and multi-index calculus**: recursive multi-index partial differentiation `iteratedPartial2D`, exact correspondence with `MvPolynomial.pderiv` on `Module.polyFunSubmodule Vec2 k`, degree lowering into `Module.polyFunSubmodule Vec2 (k - l)` and vanishing for `k < l`, polynomial linearity and smoothness, multi-index splitting for `m ≤ l`, low-order quadratic sum identities (`l = 0, 1, 2`), and the pointwise directional Hessian Cauchy–Schwarz bound.
2. **Local polynomial and broken-polynomial Sobolev seminorms**: `polySobolevSeminorm2D` and `brokenSobolevSeminorm2D` for all `p : ℝ≥0∞` (using `Finset.univ.sup'` and `(p⁻¹).toReal`), nonnegativity, and exact $L^2$ (`p = 2`) characterizations.

**Main declarations**

- Multi-index calculus: `iteratedPartial2D`, `iteratedPartial2D_def`, `iteratedPartial2D_zero`, `iteratedPartial2D_succ`, `iteratedPartial2D_succ_zero`, `iteratedPartial2D_succ_one`, `iteratedPartial2D_zero_fun`, `iteratedPartial2D_mem_polyFunSubmodule_sub`, `iteratedPartial2D_mem_polyFunSubmodule`, `iteratedPartial2D_eq_zero_of_lt`, `iteratedPartial2D_add_poly`, `iteratedPartial2D_smul_poly`, `iteratedPartial2D_sub_poly`, `continuous_iteratedPartial2D_of_mem_polyFunSubmodule`, `contDiff_iteratedPartial2D_of_mem_polyFunSubmodule`, `exists_split_iteratedPartial2D_of_le`, `sum_sq_iteratedPartial2D_zero`, `sum_sq_iteratedPartial2D_one`, `sum_sq_iteratedPartial2D_two`, `norm_sq_hessianNormal_le_sum_sq_iteratedPartial2D_two`, `coordPartial2D`, `coordPartial2D_zero`, `coordPartial2D_one`, `coordPartial2D_mem_polyFunSubmodule`, `iteratedPartial2D_cons`, `coordPartial2D_iteratedPartial2D_comm`, `iteratedPartial2D_linear_comb`, `iteratedPartial2D_coordZero_pow_zeros`.
- Local Sobolev seminorms: `polySobolevSeminorm2D`, `polySobolevSeminorm2D_def`, `polySobolevSeminorm2D_top`, `polySobolevSeminorm2D_of_ne_top`, `polySobolevSeminorm2D_nonneg`, `polySobolevSeminorm2D_zero_fun`, `brokenSobolevSeminorm2D`, `brokenSobolevSeminorm2D_def`, `brokenSobolevSeminorm2D_nonneg`, `polySobolevSeminorm2D_sq_two`, `polySobolevSeminorm2D_zero_two_sq`, `polySobolevSeminorm2D_one_two_sq`.

**Literature-linked results**

- *theorem, close match* — Commutativity of polynomial partial derivatives and nonnegativity of local and broken Sobolev seminorms. (3 declarations; Brenner & Scott 2002)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*


### Harmonic-Weighted Graph Laplacians and Quasi-Monotone Discrete Poincaré Inequalities

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.QuasiMonotonePoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/QuasiMonotonePoincare.lean) · 56 public theorems · 19 definitions · 1,080 lines

General theory of harmonic-weighted discrete Poincaré inequalities on vertex patches of discontinuous Galerkin (DG) and virtual element (VEM) meshes with high-contrast diffusion coefficients: weighted variance and rank-one cycle/path Laplacians, generalized spectral gap characterization $\lambda_2(L_\rho, D_\rho)$, contrast-independent bounds ($C_{\mathrm{opt}} \le m^2$) under quasi-monotonicity, and exact sharpness theorems for checkerboard 4-cycles and 5-element closing-edge vs open-path patches.

**Main declarations**

- `weightedMean`, `weightedVariance`, `harmonicCycleEnergy`, `harmonicPathEnergy`, `edgeLaplacian`, `cycleLaplacian`, `pathLaplacian`, `diagWeight`, `weightedVariance_add_sq`, `weightedMean_minimizes`, `weightedMean_orth`, `dotProduct_cycleLaplacian`, `dotProduct_pathLaplacian`, `cycleLaplacian_mulVec_one`, `posSemidef_cycleLaplacian`, `weightedVariance_eq_dotProduct_diagWeight`.
- `harmonicCycleEnergy_eq_zero_iff`, `normalizedCycleLaplacian`, `cycleSpectralGap`, `cycleSpectralGap_pos`, `cycleSpectralGap_mul_weightedVariance_le`, `exists_generalized_eigenvector_cycleSpectralGap`, `weightedVariance_le_inv_cycleSpectralGap_mul`.
- `IsCycleAdj`, `IsPathAdj`, `IsQuasiMonotoneCycle`, `IsBoundaryQuasiMonotonePath`, `weightedVariance_le_sq_of_isQuasiMonotoneCycle`, `inv_sq_le_cycleSpectralGap_of_isQuasiMonotoneCycle`, `weightedSqSum_le_sq_of_isBoundaryQuasiMonotonePath`, `isBoundaryQuasiMonotonePath_fin2_witness`.
- `checkerboard4Weight`, `not_isQuasiMonotoneCycle_checkerboard4`, `checkerboard4_eigenpairs`, `weightedVariance_checkerboard4_le`, `weightedVariance_checkerboard4_attained`, `patch5Weight`, `patch5CycleConst`, `patch5PathConst`, `isQuasiMonotoneCycle_patch5`, `patch5CycleConst_le_one`, `weightedVariance_patch5_cycle_le`, `exists_weightedVariance_patch5_cycle_eq`, `weightedVariance_patch5_path_le`, `exists_weightedVariance_patch5_path_eq`, `patch5PathConst_ge_linear`.

**Literature-linked results**

- *theorem, exact match* — Contrast-independent Poincaré bound on quasi-monotone vertex patches versus contrast-dependent growth on non-quasi-monotone 4-cell checkerboards. (5 declarations; Petzoldt 2002; Dryja 2003)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Petzoldt 2002](https://doi.org/10.1023/a:1014221125034), *A Posteriori Error Estimators for Elliptic Equations with Discontinuous Coefficients*; [Dryja 2003](https://doi.org/10.2478/cmam-2003-0007), *On Discontinuous Galerkin Methods for Elliptic Problems with Discontinuous Coefficients*


### Reference-Triangle Inverse Estimate and Planar Simplicial Sobolev Inverse Inequalities

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.SimplexInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/SimplexInverse.lean) · 5 public theorems · 1 definitions · 1,426 lines

Reusable mathematical infrastructure on `Vec2 = EuclideanSpace ℝ (Fin 2)` proving the simplicial polynomial Sobolev inverse inequality and its broken-polynomial and quadratic $H^2 \to H^1$ corollaries:

1. **Reference right-isosceles triangle `FiniteElement.refTriangle2D`**: area, coordinate characterization (`mem_refTriangle2D_closedInterior_iff`), and finite-dimensional quotient norm equivalence yielding the uniform $W^{l,p}(\widehat{K}) \le C\,W^{m,r}(\widehat{K})$ bound for all orders `m ≤ l` and exponents `1 ≤ p, r ≤ ⊤`.
2. **Affine pullback (`FiniteElement.simplexChart`) and shape-regular scaling**: pullback along `FiniteElement.simplexChart K : FiniteElement.refTriangle2D → K`, exact Jacobian determinant `2 * triArea2D K`, forward and inverse column bounds in `σ_reg` and `inscribedDiam2D K`, and iterated chain-rule pullback bounds.
3. **Simplicial polynomial Sobolev inverse inequalities**: `exists_polySobolevSeminorm2D_inverse_ineq`, `exists_brokenSobolevSeminorm2D_inverse_ineq`, and `exists_sum_secondPartials_sq_le_grad_sq`.

**Main declarations**

- Reference triangle characterization & integrability: `mem_refTriangle2D_closedInterior_iff`, `integrableOn_abs_iteratedPartial2D_rpow`.
- Sobolev inverse inequalities: `exists_polySobolevSeminorm2D_inverse_ineq`, `exists_brokenSobolevSeminorm2D_inverse_ineq`, `exists_sum_secondPartials_sq_le_grad_sq`.

**Literature-linked results**

- *theorem, exact match* — Local and global broken polynomial Sobolev inverse inequalities on planar triangular meshes. (3 declarations; Brenner & Scott 2002; Warburton & Hesthaven 2003)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Warburton & Hesthaven 2003](https://doi.org/10.1016/s0045-7825(03)00294-9), *On the constants in hp-finite element trace inverse inequalities*


### Simplicial Discontinuous Galerkin Mesh Geometry, Outward Normals, and Interface Scales

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.SimplexMesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/SimplexMesh.lean) · 88 public theorems · 16 definitions · 1,284 lines

Flags: 1 formalization caveat

Reusable mathematical infrastructure on `Vec2 = EuclideanSpace ℝ (Fin 2)` for planar simplicial discontinuous Galerkin (DG) discretizations over `Affine.Triangle ℝ Vec2`, built directly on `FiniteElement.simplexFace`, `FiniteElement.simplexOutwardNormal`, `FiniteElement.simplexInradius`, `FiniteElement.IsShapeRegularSimplex`, `FiniteElement.IsConformingMesh`, and `FiniteElement.thinTriangle2D`:

1. **Planar triangle geometry & bridges**: `triArea2D`, closed edges `triangleEdge K i := FiniteElement.simplexFace K i` (`triangleEdge_eq_segment`), edge lengths, perimeter, and inscribed-circle diameter `inscribedDiam2D K := 2 * FiniteElement.simplexInradius K` (`= 4 * triArea2D K / triPerimeter2D K`).
2. **Outward normals & boundary decomposition**: `outwardNormal2D K i := FiniteElement.simplexOutwardNormal K i`, shared-edge normal reversal via `FiniteElement.simplexOutwardNormal_eq_neg_of_simplexFace_eq`, and 1D Euclidean Hausdorff (`μHE[1]`) boundary and segment integration.
3. **Mesh partitions, `edgeScale`, & orientation**: `IsTriangularPartition2D` (bridged from `FiniteElement.IsConformingMesh`), `IsShapeRegularMesh2D` (bridged to `FiniteElement.IsShapeRegularSimplex K (2 * σ_reg)`), `edgeScale`, and conforming orientation.
4. **Concrete witnesses**: `uniformTriMesh N hN` realizations via `isConformingMesh_uniformTriMesh`, and skinny-triangle shape-regularity counterexamples via `FiniteElement.thinTriangle2D`.

**Main declarations**

- Triangle geometry & bridges: `triArea2D`, `triArea2D_def`, `triArea2D_pos`, `isCompact_closedInterior`, `isClosed_closedInterior`, `measurableSet_closedInterior`, `interior_closedInterior_nonempty`, `volume_closedInterior_ne_top`, `volume_real_closedInterior_eq_triArea2D`, `volume_frontier_closedInterior_eq_zero`, `volume_interior_closedInterior_eq`, `triangleEdge`, `triangleEdge_eq_simplexFace`, `triangleEdge_eq_segment`, `triangleEdge_def`, `edgeLength2D`, `edgeLength2D_def`, `edgeLength2D_pos`, `edgeLength2D_le_diam_closedInterior`, `triPerimeter2D`, `triPerimeter2D_def`, `triPerimeter2D_pos`, `edgeLength2D_mul_simplexAltitude_eq_two_mul_triArea2D`, `inscribedDiam2D`, `inscribedDiam2D_eq_two_mul_simplexInradius`, `inscribedDiam2D_eq_four_mul_triArea2D_div_triPerimeter2D`, `inscribedDiam2D_def`, `inscribedDiam2D_pos`, `inscribedDiam2D_le_edgeLength2D`, `inscribedDiam2D_le_diam_closedInterior`.
- Outward normals & boundary: `outwardNormal2D`, `outwardNormal2D_eq_simplexOutwardNormal`, `outwardNormal2D_def`, `norm_outwardNormal2D`, `inner_outwardNormal2D_pos`, `inner_outwardNormal2D_edge_sub`, `inner_outwardNormal2D_le_zero_of_mem_closedInterior`, `inner_outwardNormal2D_lt_zero_of_mem_interior_closedInterior`, `frontier_closedInterior_eq_iUnion_triangleEdge`, `triangleEdge_inter_eq_singleton`, `subsingleton_triangleEdge_inter`, `triangleEdge_injective`, `triangleEdge_eq_iff`, `outwardNormal2D_eq_neg_of_shared_edge`.
- 1D Hausdorff (`μHE[1]`) integrals: `measure_segment_euclideanHausdorff1_ne_top`, `measureReal_segment_euclideanHausdorff1`, `setIntegral_segment_euclideanHausdorff1`, `integrableOn_segment_euclideanHausdorff1_of_continuousOn`, `setIntegral_frontier_closedInterior_eq_sum_triangleEdge`.
- Mesh partitions, `edgeScale`, & orientation: `IsTriangularPartition2D`, `isTriangularPartition2D_def`, `isTriangularPartition2D_iff`, `isTriangularPartition2D_of_isConformingMesh`, `volume_closure_diff_eq_zero_of_isTriangularPartition2D`, `volume_ne_top_of_isTriangularPartition2D`, `volume_pos_of_isTriangularPartition2D`, `integrableOn_iff_forall_closedInterior_of_isTriangularPartition2D`, `setIntegral_eq_sum_closedInterior_of_isTriangularPartition2D`, `IsShapeRegularMesh2D`, `isShapeRegularMesh2D_iff_isShapeRegularSimplex`, `isShapeRegularMesh2D_def`, `isShapeRegularMesh2D_iff`, `isShapeRegularMesh2D_of_isConformingMesh`, `one_le_of_isShapeRegularMesh2D`, `meshEdges`, `mem_meshEdges_iff`, `triangleEdge_mem_meshEdges`, `incidentTriangles`, `mem_incidentTriangles_iff`, `incidentTriangles_subset`, `incidentTriangles_nonempty_of_mem_meshEdges`, `card_incidentTriangles_eq_one_or_two`, `edgeScale`, `edgeScale_def`, `edgeScale_pos`, `edgeScale_eq_of_card_one`, `edgeScale_eq_of_card_two`, `edgeScale_eq_of_const_inscribedDiam2D`, `inscribedDiam2D_div_two_le_edgeScale`, `edgeScale_le_of_isShapeRegularMesh2D`, `edgeMinusTri`, `edgeMinusTri_mem`, `edgeMinusIdx`, `triangleEdge_edgeMinusTri_edgeMinusIdx`, `edgeMinusIdx_eq_iff`, `edgeNormal`, `edgeNormal_def`, `norm_edgeNormal`, `edgePlusTri?`, `edgeOrientation_of_isConformingTriangulation2D`.
- Concrete witnesses: `isTriangularPartition2D_uniformTriMesh`, `triArea2D_lowerTri`, `triArea2D_upperTri`, `triPerimeter2D_lowerTri`, `triPerimeter2D_upperTri`, `inscribedDiam2D_lowerTri`, `inscribedDiam2D_upperTri`, `inscribedDiam2D_of_mem_uniformTriMesh`, `edgeScale_uniformTriMesh`, `isShapeRegularMesh2D_uniformTriMesh`, `not_isShapeRegularMesh2D_thinTriangle2D`, `exists_thinTriangle2D_not_isShapeRegularMesh2D`.

**Literature-linked results**

- *theorem, exact match* — Unit norm of edge normals, shape-regularity of uniform triangulations, and thin-triangle counterexample. (3 declarations; Brenner & Scott 2002)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Arnold, Brezzi, Cockburn & Marini 2002](https://doi.org/10.1137/s0036142901384162), *Unified Analysis of Discontinuous Galerkin Methods for Elliptic Problems*


### Simplicial Polynomial Trace Inequalities and Inverse Scaling Sharpness

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.SimplexTraceSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/SimplexTraceSharpness.lean) · 13 public theorems · 1 definitions · 836 lines

Reusable mathematical infrastructure on `Vec2 = EuclideanSpace ℝ (Fin 2)` proving discrete polynomial trace inequalities and scaling sharpness on planar triangles:

1. **Discrete polynomial trace inequalities** (`\label{thm:dg-simplex-trace-ineq}`): boundary $L^2(\partial K, \mu_{\mathrm{HE}}^1)$ trace bound in `(inscribedDiam2D K)⁻¹` (`exists_frontier_sq_le_inscribedDiam2D_inv_integral_sq`), together with gradient and directional-Hessian trace corollaries (`exists_frontier_grad2D_sq_le`, `exists_frontier_hessianNormal_sq_le`).
2. **Necessity of `m ≤ l` and negative-power sharpness** (`\label{thm:dg-simplex-trace-sharpness}`): necessity of `m ≤ l` on every affine triangle (`not_exists_polySobolevSeminorm2D_inverse_of_lt`), and exact scaling ratios on `scaledRefTri τ hτ` (`diam_scaledRefTri_le`), refuting scale-free trace and Sobolev bounds (`trace_ratio_scaledRefTri_one`, `not_exists_scaleFree_polySobolevSeminorm2D_of_lt`).

**Main declarations**

- Discrete trace inequalities: `exists_frontier_sq_le_inscribedDiam2D_inv_integral_sq`, `exists_frontier_grad2D_sq_le`, `exists_frontier_hessianNormal_sq_le`.
- Necessity & sharpness: `not_exists_polySobolevSeminorm2D_inverse_of_lt`, `scaledRefTri`, `scaledRefTri_points_zero`, `scaledRefTri_points_one`, `scaledRefTri_points_two`, `triArea2D_scaledRefTri`, `triPerimeter2D_scaledRefTri`, `inscribedDiam2D_scaledRefTri`, `diam_scaledRefTri_le`, `trace_ratio_scaledRefTri_one`, `not_exists_scaleFree_polySobolevSeminorm2D_of_lt`.

**Literature-linked results**

- *theorem, exact match* — Discrete polynomial boundary trace inequalities on triangles and impossibility of scale-free inverse bounds. (4 declarations; Warburton & Hesthaven 2003; Brenner & Scott 2002)

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Warburton & Hesthaven 2003](https://doi.org/10.1016/s0045-7825(03)00294-9), *On the constants in hp-finite element trace inverse inequalities*


### Conservative Clip-and-Scale Slope Limiting

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.SlopeLimiter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/SlopeLimiter.lean) · 9 public theorems · 3 definitions · 252 lines

Formalizes the conservative clip-and-scale slope limiter on finite nodal stencils, proving unconditional zero-sum preservation for limited nodal fluctuations, weighted cell-average conservation, and local bound preservation when clipping bounds are centered at the cell average.

**Main declarations**

- `NumericalAnalysis.DiscontinuousGalerkin.clipInterval`: pointwise clipping $\tilde{H}_j = \max(H_j^{\min}, \min(H_j, H_j^{\max}))$.
- `NumericalAnalysis.DiscontinuousGalerkin.clipAndScaleFlux`: conservative rescaling of clipped fluctuations enforcing $\sum_{j \in s} H_j^* = 0$.
- `NumericalAnalysis.DiscontinuousGalerkin.clipAndScaleNode`: reconstructed limited nodal value $u_j^* = \bar{u} + H_j^* / m_j$.
- `NumericalAnalysis.DiscontinuousGalerkin.sum_clipAndScaleFlux_eq_zero`: exact zero-sum property $\sum_{j \in s} H_j^* = 0$.
- `NumericalAnalysis.DiscontinuousGalerkin.weighted_avg_clipAndScaleNode`: conservation of the mass-weighted cell average $\frac{1}{m} \sum_{j \in s} m_j u_j^* = \bar{u}$.
- `NumericalAnalysis.DiscontinuousGalerkin.clipAndScaleFlux_mem_Icc`: preservation of admissible fluctuation bounds $[H_j^{\min}, H_j^{\max}]$ containing $0$.
- `NumericalAnalysis.DiscontinuousGalerkin.clipAndScaleNode_mem_Icc`: local bound preservation $u_j^{\min} \le u_j^* \le u_j^{\max}$.

**Literature-linked results**

- *theorem, close match* — Conservation of weighted cell averages and local bound preservation under clip-and-scale slope limiting. (3 declarations; Kuzmin 2009; Zhang & Shu 2010)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Kuzmin 2009](https://doi.org/10.1016/j.cam.2009.05.028), *A vertex-based hierarchical slope limiter for p-adaptive discontinuous Galerkin methods*; [Zhang & Shu 2010](https://doi.org/10.1016/j.jcp.2009.12.030), *On maximum-principle-satisfying high order schemes for scalar conservation laws*


### Reference Gauss–Legendre Identities and Weak-to-Strong Spectral Element Operators

`PaperLib.NumericalAnalysis.DiscontinuousGalerkin.SpectralElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DiscontinuousGalerkin/SpectralElement.lean) · 22 public theorems · 2 definitions · 597 lines

Reusable Discontinuous Galerkin Spectral Element Method (DGSEM) infrastructure on the symmetric reference interval `[-1, 1]`, extending `NodalAdvection` and `SummationByParts.CurvilinearTensor`:

1. **Complementary symmetric reference Gauss–Legendre identities**: `glRefNodes_eq_two_mul_sub_one`, `glRefNodes_mem_Icc`, Lagrange-integral weight identity `glRefWeights_eq_integral_lagrange`, and explicit formulas for `N = 0, 1, 2` (`SummationByParts.glRefNodes` / `SummationByParts.glRefWeights`).
2. **Scaled nodal basis and weak-form collocation differentiation matrix**: `scaledLagrange` ($\hat{\ell}_i = \ell_i / \omega_i$) and `collocDiffMatrix` ($\hat{D}_{ij} = -(\omega_j / \omega_i)\,\ell'_i(\xi_j)$), expressed in terms of `diffMatrix1D`.
3. **Weak-to-strong summation-by-parts equivalence and free-stream preservation**: discrete integration-by-parts equivalence over any real module `E` for arbitrary distinct nodes and weights exact of degree `2 * N - 1`, exact derivative reproduction for polynomials of degree at most `N`, specialization to Gauss–Legendre (`SummationByParts.glRefNodes`, `SummationByParts.glRefWeights`) and GLL (`gllPhysNodes (-1) 1`, `gllRefWeights`) rules, constant free-stream metric identity, and non-vacuity / weight-ratio sharpness witnesses at `N = 2`.

**Main declarations**

- `NumericalAnalysis.SummationByParts.glRefNodes_eq_two_mul_sub_one`, `NumericalAnalysis.SummationByParts.glRefNodes_mem_Icc`, `NumericalAnalysis.SummationByParts.glRefWeights_eq_integral_lagrange`, `NumericalAnalysis.SummationByParts.glRefNodes_zero_zero`, `NumericalAnalysis.SummationByParts.glRefWeights_zero_zero`, `NumericalAnalysis.SummationByParts.glRefNodes_one_zero`, `NumericalAnalysis.SummationByParts.glRefNodes_one_one`, `NumericalAnalysis.SummationByParts.glRefWeights_one_zero`, `NumericalAnalysis.SummationByParts.glRefWeights_one_one`, `NumericalAnalysis.SummationByParts.glRefNodes_two`, `NumericalAnalysis.SummationByParts.glRefWeights_two`.
- `NumericalAnalysis.DiscontinuousGalerkin.scaledLagrange`, `NumericalAnalysis.DiscontinuousGalerkin.collocDiffMatrix`, `NumericalAnalysis.DiscontinuousGalerkin.collocDiffMatrix_eq_neg_div_mul_diffMatrix1D`, `NumericalAnalysis.DiscontinuousGalerkin.collocDiffMatrix_add_boundary_eq_diffMatrix1D`, `NumericalAnalysis.DiscontinuousGalerkin.collocDiffMatrix_add_boundary_poly`, `NumericalAnalysis.DiscontinuousGalerkin.collocDiffMatrix_add_boundary_eq_diffMatrix1D_gl`, `NumericalAnalysis.DiscontinuousGalerkin.collocDiffMatrix_add_boundary_eq_diffMatrix1D_gll`, `NumericalAnalysis.DiscontinuousGalerkin.sum_collocDiffMatrix_add_boundary_eq_zero`, `NumericalAnalysis.DiscontinuousGalerkin.sum_collocDiffMatrix_add_boundary_gl`, `NumericalAnalysis.DiscontinuousGalerkin.witness_freeStream_gl_two`, `NumericalAnalysis.DiscontinuousGalerkin.witness_not_freeStream_transposedRatio_gl_two`.

**Literature-linked results**

- *theorem, exact match* — Exact weak-to-strong SBP identity on GL and GLL nodes and constant free-stream preservation. (3 declarations; Kopriva 2009)

**Sources**: [Kopriva 2009](https://doi.org/10.1007/978-90-481-2261-5), *Implementing Spectral Methods for Partial Differential Equations*


