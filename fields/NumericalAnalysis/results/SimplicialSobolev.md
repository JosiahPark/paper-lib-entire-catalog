# Simplicial Sobolev

Area `PaperLib.NumericalAnalysis.SimplicialSobolev` of DeepMind's PaperLib: 18 modules, 586 public theorems, 194 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineSobolev` | 38 | Invertible Affine Pullback and Two-Sided Sobolev Seminorm Scaling on Planar Domains |
| `ConformingPoissonError` | 9 | Global Simplicial Lagrange Approximation and Conforming Galerkin Poisson Error Bounds |
| `ConformingTriangulation` | 52 | Conforming Planar Triangulations, Edge Incidence Dichotomy, and Broken Polynomial Spaces |
| `GlobalRTInterp` | 3 | Global $H(\mathrm{div}; \Omega)$ Raviart–Thomas Interpolant |
| `GlobalRTProj` | 11 | Divergence-Constrained $H(\mathrm{div}; \Omega)$ Raviart–Thomas Projection |
| `GlobalRTSpace` | 14 | Global $H(\mathrm{div}; \Omega)$-Conforming Raviart–Thomas Space |
| `HDivSpace` | 82 | Planar $H(\mathrm{div}; \Omega)$ Hilbert Spaces and Coordinate-Free Raviart–Thomas Spaces |
| `LocalRTApprox` | 6 | Local Physical-Triangle Trace, Integration by Parts, and Raviart–Thomas Approximation |
| `PiolaRTInterp` | 20 | Physical-Triangle Piola Raviart–Thomas Interpolant and Scaled Bounds |
| `PoissonLifting` | 51 | Planar Raviart–Thomas Direct Sum, Weak-Poisson Gradient Lifting, and Morrey Continuity |
| `RTDualLift` | 2 | Reference and Physical-Triangle Raviart–Thomas Edge-Trace Dual Lifting |
| `ReferenceBrezziFortin` | 26 | Reference-Triangle Brezzi–Fortin Unisolvency, Trace Bounds, and Dual Stability |
| `ReferenceRTInterp` | 9 | Reference-Triangle Brezzi–Fortin $\mathrm{RT}_k$ Interpolant |
| `ReferenceSobolev` | 58 | Reference Triangle Polyhedron, Deny–Lions Approximation, and Sobolev–Morrey Embedding |
| `SimplicialLagrangeInterp` | 53 | Simplicial Degree-`k` Lagrange Interpolation and Conforming `H^1` / `H_0^1` Spaces |
| `TrianglePolyhedron` | 94 | Planar Triangle Polyhedral Geometry, 1D Facet Integrals, and Shape Regularity |
| `WeakGradient` | 32 | Edge Averages/Jumps and Elementwise Raviart–Thomas Weak Gradient $\nabla_w$ |
| `WeakGradientNorm` | 26 | Discrete Weak-Gradient Norm, Broken $H^1$ Seminorm Equivalence, and $V_h^0$ Definiteness |

### Invertible Affine Pullback and Two-Sided Sobolev Seminorm Scaling on Planar Domains

`PaperLib.NumericalAnalysis.SimplicialSobolev.AffineSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/AffineSobolev.lean) · 38 public theorems · 4 definitions · 668 lines

Develops the invertible affine Sobolev pullback operator and two-sided `sobolevSeminorm` scaling estimates on `EuclideanSpace ℝ (Fin 2)` (`Vec2`):

1. **Affine change of variables and polynomial pullback**: smoothness of `Φ : Vec2 ≃ᵃ[ℝ] Vec2`, boundedness of affine preimages, invariance of `Module.polyFunSubmodule Vec2 k` under precomposition (`comp_affineEquiv_mem_polyFunSubmodule`, `compAffineEquivPolyEquiv`), and `TauCeti.Wkp.IsChangeOfVariables` with sharp constants `‖Φ.linear.toContinuousLinearMap‖` and `|LinearMap.det Φ.linear|`.
2. **Invertible affine `W^{m, 2}` pullback (`compAffineEquivWkpL`)**: bounded linear pullback `W^{m, 2}(V) →L[ℝ] W^{m, 2}(U)` and Banach isomorphism `compAffineEquivWkpCLE` when `(U : Set Vec2) = Φ ⁻¹' (V : Set Vec2)`, with a.e. evaluation, uniqueness characterization, compatibility with `Wkp.lowerOrder`, `lowerOrderN`, `Wkp.firstOrder`, and `W1p.gradient` (via `Φ.linear.toContinuousLinearMap.adjoint`), functoriality, and polynomial compatibility.
3. **Two-sided operator-norm and shape-regular `sobolevSeminorm` scaling**: forward and reverse `H^r` seminorm inequalities (`0 ≤ r ≤ m`), explicit scaling constant `triangleScaleConst σ r`, and a scaled right-triangle non-vacuity witness for every `h > 0`.

**Main declarations**

- `FiniteElement.SimplicialSobolev.contDiff_affineEquiv`, `preimage_symm_of_eq_preimage`, `isBounded_preimage_affineEquiv`, `comp_affineEquiv_mem_polyFunSubmodule`, `compAffineEquivPolyEquiv`, `isChangeOfVariables_affineEquiv`.
- `FiniteElement.SimplicialSobolev.compAffineEquivWkpL`, `value_compAffineEquivWkpL_ae`, `compAffineEquivWkpL_eq_iff`, `lowerOrder_compAffineEquivWkpL`, `lowerOrderN_compAffineEquivWkpL`, `firstOrder_compAffineEquivWkpL`, `gradient_compAffineEquivWkpL_one_ae`, `gradient_firstOrder_compAffineEquivWkpL_ae`, `gradient_lowerOrderN_compAffineEquivWkpL_ae`, `compAffineEquivWkpL_refl`, `compAffineEquivWkpL_trans`, `compAffineEquivWkpL_symm_apply`, `compAffineEquivWkpCLE`, `compAffineEquivWkpL_smoothToWkp`, `compAffineEquivWkpL_polyFunToWkpLM`.
- `FiniteElement.SimplicialSobolev.sobolevSeminorm_compAffineEquivWkpL_le`, `sobolevSeminorm_compAffineEquivWkpL_le_rpow`, `sobolevSeminorm_le_compAffineEquivWkpL`, `triangleScaleConst`, `triangleScaleConst_pos`, `sobolevSeminorm_compAffineEquivWkpL_le_triangleScaleConst`, `sobolevSeminorm_compAffineEquivWkpL_le_triangleScaleConst_inv`, `sobolevSeminorm_le_triangleScaleConst_compAffineEquivWkpL`, `triangleScaleConst_inv_le_sobolevSeminorm_compAffineEquivWkpL`, `sobolevSeminorm_compAffineEquivWkpL_shapeRegular_bounds`, `exists_shapeRegular_affine_scaling_witness`.

**Literature-linked results**

- *theorem, exact match* — Invertible affine Sobolev pullback operator on planar domains, polynomial-subspace invariance, and sharp two-sided Sobolev seminorm scaling estimates. (38 declarations; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Global Simplicial Lagrange Approximation and Conforming Galerkin Poisson Error Bounds

`PaperLib.NumericalAnalysis.SimplicialSobolev.ConformingPoissonError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/ConformingPoissonError.lean) · 9 public theorems · 5 definitions · 1,086 lines

Develops global `L^2(Ω)` and `H^1(Ω)` interpolation error estimates and conforming degree-`k` (`1 ≤ k`) Galerkin finite element error analysis for the planar Dirichlet Poisson problem on `Vec2 = EuclideanSpace ℝ (Fin 2)`:

1. **Global simplicial Lagrange interpolation error bounds**: domain-independent `L^2(Ω)` and `H^1(Ω)` seminorm approximation bounds `exists_global_lagrangeInterp_approx_bound` on `σ`-shape-regular conforming triangulations of bounded Lipschitz regular-open planar domains.
2. **Conforming Galerkin Poisson well-posedness and optimal error estimates**: discrete Galerkin formulation `IsConformingPoissonSol` on `conformingLagrangeZeroSpace`, Lax–Milgram existence and uniqueness `existsUnique_isConformingPoissonSol`, Céa's `H^1` seminorm and full `W^{1, 2}(Ω)` error estimates `exists_conforming_poisson_h1_seminorm_error_bound` and `exists_conforming_poisson_h1_error_bound`, and the Aubin–Nitsche `L^2(Ω)` duality estimate `exists_conforming_poisson_l2_error_bound` under `H^2` elliptic regularity.

**Main declarations**

- `FiniteElement.SimplicialSobolev.exists_global_lagrangeInterp_approx_bound`, `FiniteElement.SimplicialSobolev.IsConformingPoissonSol`, `FiniteElement.SimplicialSobolev.isConformingPoissonSol_def`, `FiniteElement.SimplicialSobolev.isConformingPoissonSol_iff`, `FiniteElement.SimplicialSobolev.HasPoissonH2Regularity`, `FiniteElement.SimplicialSobolev.hasPoissonH2Regularity_def`, `FiniteElement.SimplicialSobolev.hasPoissonH2Regularity_iff`, `FiniteElement.SimplicialSobolev.existsUnique_isConformingPoissonSol`, `FiniteElement.SimplicialSobolev.exists_conforming_poisson_h1_seminorm_error_bound`, `FiniteElement.SimplicialSobolev.exists_conforming_poisson_h1_error_bound`, `FiniteElement.SimplicialSobolev.exists_conforming_poisson_l2_error_bound`.

**Literature-linked results**

- *theorem, exact match* — Global L²(Ω) and H¹(Ω) degree-k simplicial Lagrange interpolation error bounds on shape-regular triangulations and optimal conforming Galerkin Poisson convergence estimates. (9 declarations; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Conforming Planar Triangulations, Edge Incidence Dichotomy, and Broken Polynomial Spaces

`PaperLib.NumericalAnalysis.SimplicialSobolev.ConformingTriangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/ConformingTriangulation.lean) · 52 public theorems · 14 definitions · 1,464 lines

Develops the combinatorial, topological, and finite-element infrastructure for conforming planar triangulations $\mathcal{T}_h$ of bounded regular-open domains $\Omega \subset \mathbb{R}^2$:

1. **Regular-open domains, mesh edges, incidence, vertices, mesh size, and shape regularity**: `IsRegularOpen`, `meshEdges`, `incidentTriangles`, `boundaryEdges`, `interiorEdges`, `relintSegment`, `meshVertices`, `meshSize`, and `IsShapeRegularMesh` with unit-square uniform triangulation witnesses.
2. **Edge incidence dichotomy, boundary existence, and dual-graph connectivity**: proof that every edge in a conforming triangulation of a bounded regular-open planar domain belongs to `1` or `2` triangles, characterization of boundary vs. interior edges by incidence count (`1` vs. `2`), opposite unit normals and interior inclusion of open interior edges, exact representation $\partial\Omega = \bigcup_{e \in \mathcal{E}_h^{\partial}} e$, nonemptiness of boundary edges via the discrete divergence identity, and connectivity of the dual adjacency graph on connected domains.
3. **Broken piecewise-polynomial spaces and elementwise integration**: the broken space $\mathbb{P}_k(\mathcal{T}_h) \subset L^2(\Omega)$ (`brokenPolySpace`), canonical elementwise polynomial extraction `brokenPolyAt`, finite-dimensionality and completeness, elementwise Lebesgue integration `setIntegral_openTriangle_sum_eq`, $L^2(\Omega)$ inner product decomposition `inner_brokenPolySpace_eq_sum`, and edge-sum decomposition `sum_triangleEdge_eq_boundary_add_interior`.

**Main declarations**

- Mesh combinatorics & regularity: `IsRegularOpen`, `isRegularOpen_unitSquareOpen`, `meshEdges`, `incidentTriangles`, `boundaryEdges`, `interiorEdges`, `relintSegment`, `meshVertices`, `meshSize`, `triangleDiam_le_meshSize`, `meshSize_pos`, `meshSize_uniformTriMesh`, `IsShapeRegularMesh`, `isShapeRegularMesh_uniformTriMesh`.
- Edge incidence, boundary, & dual connectivity: `card_incidentTriangles_le_two`, `mem_boundaryEdges_iff_card_eq_one`, `mem_interiorEdges_iff_card_eq_two`, `exists_two_triangles_of_mem_interiorEdges`, `frontier_eq_biUnion_boundaryEdges`, `nonempty_boundaryEdges`, `MeshAdj`, `dual_graph_connected`.
- Broken polynomial spaces & integration: `brokenPolySpace`, `brokenPolyAt`, `brokenPolyAt_ae`, `brokenPolyAt_unique`, `brokenPolyAt_zero`, `brokenPolyAt_add`, `brokenPolyAt_smul`, `finiteDimensional_brokenPolySpace`, `instCompleteSpaceBrokenPolySpace`, `setIntegral_openTriangle_sum_eq`, `inner_brokenPolySpace_eq_sum`, `sum_triangleEdge_eq_boundary_add_interior`.

**Literature-linked results**

- *theorem, exact match* — Regular-open domains, conforming planar triangulations, interior/boundary edge incidence dichotomy, dual-graph connectivity, mesh size, shape regularity, broken polynomial spaces, and unit-square triangulation witnesses. (52 declarations; Brenner & Scott 2007; Mu, Wang & Wang 2014)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Lai & Schumaker 2007](https://doi.org/10.1017/cbo9780511721588), *Spline Functions on Triangulations*; [Mu, Wang & Wang 2014](https://doi.org/10.1002/num.21905), *Shape regularity conditions for polygonal/polyhedral meshes, exemplified in a discontinuous Galerkin discretization*


### Global $H(\mathrm{div}; \Omega)$ Raviart–Thomas Interpolant

`PaperLib.NumericalAnalysis.SimplicialSobolev.GlobalRTInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/GlobalRTInterp.lean) · 3 public theorems · 6 definitions · 1,350 lines

Constructs the global Brezzi–Fortin Raviart–Thomas interpolant `globalRTInterpL : (Fin 2 → TauCeti.W1p volume Omega 2) →L[ℝ] globalRTSpace Omega mesh k` on conforming triangulations `mesh` of bounded regular-open domains `Omega ⊆ ℝ²`, proves elementwise $\mathcal{P}_k$-divergence preservation, and establishes optimal global $O(h^m)$ $L^2(\Omega)$ approximation bounds (`1 ≤ m ≤ k + 1`).

**Main declarations**

- `FiniteElement.SimplicialSobolev.globalRTInterpL`, `FiniteElement.SimplicialSobolev.globalRTAt_globalRTInterpL`.
- `FiniteElement.SimplicialSobolev.setIntegral_div_globalRTInterpL_mul`, `FiniteElement.SimplicialSobolev.exists_global_rtInterp_approx_bound`.

**Literature-linked results**

- *theorem, exact match* — Global Brezzi–Fortin Raviart–Thomas interpolant globalRTInterpL, elementwise P_k-divergence preservation, and optimal global O(h^m) L²(Ω) approximation bounds (1 ≤ m ≤ k + 1). (3 declarations; Brezzi, Douglas & Marini 1985; Brezzi 1974; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Divergence-Constrained $H(\mathrm{div}; \Omega)$ Raviart–Thomas Projection

`PaperLib.NumericalAnalysis.SimplicialSobolev.GlobalRTProj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/GlobalRTProj.lean) · 11 public theorems · 12 definitions · 842 lines

Constructs higher-order coordinate partial derivative extractors `coordGradWkpL` on `TauCeti.Wkp volume Omega 2 (m + 1)` and the divergence-constrained $[L^2(\Omega)]^2$-orthogonal Raviart–Thomas projection `hDivRTProjL : HDiv2D Omega →L[ℝ] globalRTSpace Omega mesh k` ($\mathbb{Q}_h$) on conforming triangulations `mesh` of bounded regular-open domains `Omega ⊆ ℝ²`.

**Main declarations**

- `FiniteElement.SimplicialSobolev.coordGradWkpL`, `FiniteElement.SimplicialSobolev.value_coordGradWkpL`, `FiniteElement.SimplicialSobolev.lowerOrderN_one_coordGradWkpL`, `FiniteElement.SimplicialSobolev.sobolevSeminorm_coordGradWkpL_le`.
- `FiniteElement.SimplicialSobolev.globalRTDivZeroSpace`, `FiniteElement.SimplicialSobolev.mem_globalRTDivZeroSpace_iff`, `FiniteElement.SimplicialSobolev.div_eq_zero_of_mem_globalRTDivZeroSpace`.
- `FiniteElement.SimplicialSobolev.hDivRTProjL`, `FiniteElement.SimplicialSobolev.setIntegral_div_hDivRTProjL_mul`, `FiniteElement.SimplicialSobolev.inner_val_hDivRTProjL_eq`, `FiniteElement.SimplicialSobolev.norm_val_sub_hDivRTProjL_le`, `FiniteElement.SimplicialSobolev.exists_hDivRTProjL_approx_bound`, `FiniteElement.SimplicialSobolev.exists_hDivRTProjL_gradWkp_approx_bound`.

**Literature-linked results**

- *theorem, exact match* — Higher-order Sobolev partial-derivative extractors coordGradWkpL and divergence-constrained [L²(Ω)]²-orthogonal Raviart–Thomas projection hDivRTProjL. (11 declarations; Brezzi, Douglas & Marini 1985; Brezzi 1974; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Global $H(\mathrm{div}; \Omega)$-Conforming Raviart–Thomas Space

`PaperLib.NumericalAnalysis.SimplicialSobolev.GlobalRTSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/GlobalRTSpace.lean) · 14 public theorems · 3 definitions · 915 lines

Develops the global $H(\mathrm{div}; \Omega)$-conforming Raviart–Thomas finite element space $\mathrm{RT}_k(\mathcal{T}_h) \subset H(\mathrm{div}; \Omega)$ on conforming planar triangulations $\mathcal{T}_h$ of bounded regular-open domains $\Omega \subset \mathbb{R}^2$:

1. **Global Raviart–Thomas space (`globalRTSpace`)**: submodule of `HDiv2D Omega` whose vector fields agree almost everywhere on each open triangle `openTriangle T` (`T ∈ mesh`) with a polynomial field in `physicalRTSpace k`, with membership `mem_globalRTSpace_iff`.
2. **Canonical local polynomial extraction (`globalRTAt`)**: uniqueness and linearity of local restrictions, elementwise divergence compatibility `div_globalRTSpace_ae`, injective evaluation `globalRTEvalLM`, finite-dimensionality `finiteDimensional_globalRTSpace`, and Hilbert completeness `instCompleteSpaceGlobalRTSpace`.
3. **Normal-jump gluing theorem (`mem_globalRTSpace_iff_normal_jump_eq_zero`)**: broken elementwise Raviart–Thomas families belong to `globalRTSpace Omega mesh k` if and only if their normal component jumps vanish across all interior mesh edges.

**Main declarations**

- `FiniteElement.SimplicialSobolev.globalRTSpace`, `FiniteElement.SimplicialSobolev.globalRTSpace_def`, `FiniteElement.SimplicialSobolev.mem_globalRTSpace_iff`, `FiniteElement.SimplicialSobolev.physicalRTSpace_eq_of_aeEq_openTriangle`, `FiniteElement.SimplicialSobolev.globalRTAt`, `FiniteElement.SimplicialSobolev.globalRTAt_ae`, `FiniteElement.SimplicialSobolev.globalRTAt_unique`, `FiniteElement.SimplicialSobolev.globalRTAt_zero`, `FiniteElement.SimplicialSobolev.globalRTAt_add`, `FiniteElement.SimplicialSobolev.globalRTAt_smul`, `FiniteElement.SimplicialSobolev.div_globalRTSpace_ae`, `FiniteElement.SimplicialSobolev.globalRTEvalLM`, `FiniteElement.SimplicialSobolev.globalRTEvalLM_apply`, `FiniteElement.SimplicialSobolev.globalRTEvalLM_injective`, `FiniteElement.SimplicialSobolev.finiteDimensional_globalRTSpace`, `FiniteElement.SimplicialSobolev.instCompleteSpaceGlobalRTSpace`, `FiniteElement.SimplicialSobolev.mem_globalRTSpace_iff_normal_jump_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Global H(div; Ω)-conforming Raviart–Thomas space RT_k(T_h) on conforming planar triangulations and canonical local polynomial extraction. (14 declarations; Brezzi, Douglas & Marini 1985; Brezzi 1974; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Planar $H(\mathrm{div}; \Omega)$ Hilbert Spaces and Coordinate-Free Raviart–Thomas Spaces

`PaperLib.NumericalAnalysis.SimplicialSobolev.HDivSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/HDivSpace.lean) · 82 public theorems · 21 definitions · 1,025 lines

Constructs the planar domain $H(\mathrm{div}; \Omega)$ Hilbert space `HDiv2D Omega` on any open subset `Omega` of `EuclideanSpace ℝ (Fin 2)` as a closed submodule of the `L²` value-divergence jet space, embeds weak Poisson gradients and coordinate `W^{1,2}(\Omega)` pairs into `HDiv2D Omega`, and develops the coordinate-free planar Brezzi–Douglas–Marini (`physicalBDMSpace k`) and Raviart–Thomas (`physicalRTSpace k`) polynomial spaces with exact dimensions, `$[\mathcal{P}_k]^2 + x \mathcal{P}_k$` decomposition, classical divergence properties, contravariant Piola invariance, and hyperplane normal-component polynomial degree bound.

**Main declarations**

- `FiniteElement.HDiv2DJet`, `FiniteElement.hDivSubmodule`, `FiniteElement.HDiv2D`, `FiniteElement.HDiv2D.val`, `FiniteElement.HDiv2D.div`, `FiniteElement.HDiv2D.mk`, `FiniteElement.HDiv2D.ext_val`: Hilbert space $H(\mathrm{div}; \Omega)$, continuous projections, weak-divergence identity, and test-function density uniqueness.
- `FiniteElement.gradHDiv2D`, `FiniteElement.gradHDiv2DOfDirichlet`, `FiniteElement.smulConstW1p`, `FiniteElement.ofCoordW1p`: Sobolev constructors embedding weak Poisson gradients and coordinate `W^{1,2}(\Omega)` pairs into `HDiv2D Omega`.
- `FiniteElement.evalVec2LM`, `FiniteElement.physicalBDMSpace`, `FiniteElement.physicalRTSpace`, `FiniteElement.localRTSpaceEquivPhysicalRTSpace`, `FiniteElement.finrank_physicalRTSpace`, `FiniteElement.mem_physicalRTSpace_iff_polyFunSubmodule`: coordinate-free planar BDM/RT spaces, exact dimension `(k + 1) * (k + 3)`, and `$[\mathcal{P}_k]^2 + x \mathcal{P}_k$` characterization.
- `FiniteElement.contDiff_of_mem_physicalRTSpace`, `FiniteElement.divVec2`, `FiniteElement.divVec2_evalVec2LM`, `FiniteElement.divVec2RTSpaceLM`, `FiniteElement.mem_physicalBDMSpace_of_mem_physicalRTSpace_of_divVec2_eq_zero`: smoothness, classical trace divergence, and divergence-free $\mathrm{RT}_k \to \mathrm{BDM}_k$ inclusion.
- `FiniteElement.piolaPushVec2`, `FiniteElement.piolaPushPhysicalRTEquiv`, `FiniteElement.divVec2_piolaPushVec2`, `FiniteElement.exists_mem_polyFunSubmodule_inner_normal_of_mem_physicalRTSpace`, `FiniteElement.exists_mem_physicalRTSpace_inner_normal_not_mem_polyFunSubmodule`: contravariant Piola invariance, divergence scaling, and hyperplane normal-component degree bound with witness.

**Literature-linked results**

- *theorem, exact match* — Planar H(div; Ω) Hilbert space HDiv2D, embeddings of weak Poisson gradients and [W^{1,2}(Ω)]², coordinate-free planar BDM_k and RT_k polynomial spaces, [P_k]² + x P_k decomposition, exact dimensions, and contravariant Piola transforms. (82 declarations; Brezzi, Douglas & Marini 1985; Brenner & Scott 2007; Brezis 2010)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*


### Local Physical-Triangle Trace, Integration by Parts, and Raviart–Thomas Approximation

`PaperLib.NumericalAnalysis.SimplicialSobolev.LocalRTApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/LocalRTApprox.lean) · 6 public theorems · 8 definitions · 1,468 lines

Develops the physical-triangle edge trace, $W^{1,2}(T)$ integration by parts, contravariant Piola Sobolev pullbacks, and Raviart–Thomas interpolant `trianglePiolaRTInterpL` on any nondegenerate planar triangle `T : Affine.Triangle ℝ Vec2`:

1. **Physical-edge Sobolev trace (`triangleEdgeTrace`) and integration by parts**: bounded linear trace `TauCeti.W1p volume (openTriangleOpens T) 2 →L[ℝ] Lp ℝ 2 (μHE[1].restrict (triangleEdge T i))`, agreement with `ContinuousOn` boundary values (`triangleEdgeTrace_ae_eq_of_continuousOn`), and divergence-theorem integration by parts on `openTriangle T` (`setIntegral_openTriangle_fderiv_mul_add_inner_grad`).
2. **Contravariant Piola pullbacks (`trianglePiolaPullW1pL`, `trianglePiolaPullWkpL`)** and **local Raviart–Thomas interpolant (`trianglePiolaRTInterpL`)**: definition via `trianglePiolaPushRTEquiv` and `refRTInterpL`, edge normal-trace moment preservation (`setIntegral_triangleEdge_trianglePiolaRTInterpL_mul`), elementwise $\mathcal{P}_k$-divergence preservation (`setIntegral_divVec2_trianglePiolaRTInterpL_mul`), and $O(h_T^m)$ $L^2(T)$ approximation under $\sigma$-shape-regularity (`exists_trianglePiola_rtInterp_approx_bound`).

**Main declarations**

- `FiniteElement.SimplicialSobolev.triangleEdgeTrace`, `FiniteElement.SimplicialSobolev.triangleEdgeTrace_ae_eq_of_continuousOn`, `FiniteElement.SimplicialSobolev.setIntegral_openTriangle_fderiv_mul_add_inner_grad`.
- `FiniteElement.SimplicialSobolev.trianglePiolaPullW1pL`, `FiniteElement.SimplicialSobolev.trianglePiolaPullWkpL`, `FiniteElement.SimplicialSobolev.trianglePiolaRTInterpL`, `FiniteElement.SimplicialSobolev.trianglePiolaRTInterpL_def`.
- `FiniteElement.SimplicialSobolev.setIntegral_triangleEdge_trianglePiolaRTInterpL_mul`, `FiniteElement.SimplicialSobolev.setIntegral_divVec2_trianglePiolaRTInterpL_mul`, `FiniteElement.SimplicialSobolev.exists_trianglePiola_rtInterp_approx_bound`.

**Literature-linked results**

- *theorem, exact match* — Physical-triangle edge trace triangleEdgeTrace, W^{1,2}(T) divergence integration by parts, contravariant Piola Sobolev pullback, and local Piola Raviart–Thomas approximation bounds. (6 declarations; Brezzi, Douglas & Marini 1985; Brenner & Scott 2007; Brezis 2010)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*


### Physical-Triangle Piola Raviart–Thomas Interpolant and Scaled Bounds

`PaperLib.NumericalAnalysis.SimplicialSobolev.PiolaRTInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/PiolaRTInterp.lean) · 20 public theorems · 9 definitions · 1,459 lines

This module develops the contravariant Piola transform on physical triangles, physical-triangle shape-regular Brezzi–Fortin trace and dual bounds, and the local Piola Brezzi–Fortin Raviart–Thomas interpolant on conforming planar triangles:

1. **Triangle contravariant Piola transform and scaled Brezzi–Fortin bounds**: `trianglePiolaPush`, `trianglePiolaPull`, invariance of `physicalRTSpace k` (`trianglePiolaPush_mem_physicalRTSpace_iff`, `trianglePiolaPull_mem_physicalRTSpace_iff`), linear equivalence (`trianglePiolaPushRTEquiv`), volume divergence scaling (`setIntegral_openTriangle_divVec2_trianglePiolaPush_mul`), edge normal-trace scaling (`setIntegral_triangleEdge_inner_triangleNormal_trianglePiolaPush`), and physical-triangle shape-regular trace and dual norm bounds (`exists_triangle_rt_normal_trace_bound`, `exists_triangle_brezziFortin_dual_bound`).
2. **Local Piola Brezzi–Fortin interpolant (`localRTInterpL`)**: physical edge trace (`triangleFacetTrace`), coordinate Piola pullbacks (`piolaPullCoordW1pL`, `piolaPullCoordWkpL`), bounded linear local interpolant `localRTInterpL`, and edge normal-trace moment preservation (`setIntegral_triangleEdge_localRTInterpL_mul`).

**Main declarations**

- `FiniteElement.SimplicialSobolev.trianglePiolaPush`, `FiniteElement.SimplicialSobolev.trianglePiolaPush_def`, `FiniteElement.SimplicialSobolev.trianglePiolaPush_zero`, `FiniteElement.SimplicialSobolev.trianglePiolaPush_add`, `FiniteElement.SimplicialSobolev.trianglePiolaPush_smul`, `FiniteElement.SimplicialSobolev.trianglePiolaPull`, `FiniteElement.SimplicialSobolev.trianglePiolaPull_def`, `FiniteElement.SimplicialSobolev.trianglePiolaPull_zero`, `FiniteElement.SimplicialSobolev.trianglePiolaPull_add`, `FiniteElement.SimplicialSobolev.trianglePiolaPull_smul`, `FiniteElement.SimplicialSobolev.trianglePiolaPull_trianglePiolaPush`, `FiniteElement.SimplicialSobolev.trianglePiolaPush_trianglePiolaPull`, `FiniteElement.SimplicialSobolev.trianglePiolaPush_mem_physicalRTSpace_iff`, `FiniteElement.SimplicialSobolev.trianglePiolaPull_mem_physicalRTSpace_iff`, `FiniteElement.SimplicialSobolev.trianglePiolaPushRTEquiv`, `FiniteElement.SimplicialSobolev.coe_trianglePiolaPushRTEquiv_apply`, `FiniteElement.SimplicialSobolev.coe_trianglePiolaPushRTEquiv_symm_apply`.
- `FiniteElement.SimplicialSobolev.setIntegral_openTriangle_divVec2_trianglePiolaPush_mul`, `FiniteElement.SimplicialSobolev.setIntegral_triangleEdge_inner_triangleNormal_trianglePiolaPush`, `FiniteElement.SimplicialSobolev.exists_triangle_rt_normal_trace_bound`, `FiniteElement.SimplicialSobolev.exists_triangle_brezziFortin_dual_bound`.
- `FiniteElement.SimplicialSobolev.triangleFacetTrace`, `FiniteElement.SimplicialSobolev.piolaPullCoordW1pL`, `FiniteElement.SimplicialSobolev.piolaPullCoordWkpL`, `FiniteElement.SimplicialSobolev.localRTInterpL`, `FiniteElement.SimplicialSobolev.localRTInterpL_def`, `FiniteElement.SimplicialSobolev.setIntegral_triangleEdge_localRTInterpL_mul`.

**Literature-linked results**

- *theorem, exact match* — Physical-triangle contravariant Piola pushforward/pullback invariance of RT_k, volume-divergence scaling, shape-regular trace/dual bounds, and local Piola Raviart–Thomas interpolant. (20 declarations; Brezzi, Douglas & Marini 1985; Brezzi 1974; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Planar Raviart–Thomas Direct Sum, Weak-Poisson Gradient Lifting, and Morrey Continuity

`PaperLib.NumericalAnalysis.SimplicialSobolev.PoissonLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/PoissonLifting.lean) · 51 public theorems · 27 definitions · 1,241 lines

Completes the planar Raviart–Thomas polynomial algebra with its homogeneous radial complement and divergence surjectivity, constructs the continuous weak-Poisson $H(\mathrm{div}; \Omega)$ right inverse $\mathcal{L}_\Omega \colon L^2(\Omega) \to [W^{1,2}(\Omega)]^2 \subseteq H(\mathrm{div}; \Omega)$ on any bounded open planar domain via interior $H^2$-regularity on an enclosing ball and the Closed Graph Theorem, and establishes the bounded linear Morrey embedding $W^{2,2}(\Omega) \to C(\overline{\Omega}, \mathbb{R})$ on bounded planar Lipschitz domains.

**Main declarations**

- `FiniteElement.SimplicialSobolev.homogeneousRadialRTSpace`, `FiniteElement.SimplicialSobolev.homogeneousPolynomialEquivHomogeneousRadialRTSpace`, `FiniteElement.SimplicialSobolev.finrank_homogeneousRadialRTSpace`, `FiniteElement.SimplicialSobolev.disjoint_physicalBDMSpace_homogeneousRadialRTSpace`, `FiniteElement.SimplicialSobolev.physicalBDMSpace_sup_homogeneousRadialRTSpace`, `FiniteElement.SimplicialSobolev.divVec2RTSpaceLM_surjective`: homogeneous radial complement $\mathbf{x}\,\widetilde{\mathcal{P}}_k$ of dimension $k + 1$, internal direct-sum decomposition $\mathrm{RT}_k = [\mathcal{P}_k]^2 \oplus \mathbf{x}\,\widetilde{\mathcal{P}}_k$, and surjectivity of polynomial divergence $\mathrm{RT}_k \to \mathcal{P}_k(\mathbb{R}^2)$.
- `FiniteElement.SimplicialSobolev.coordGradW1pL`, `FiniteElement.SimplicialSobolev.smulConstW1pL`, `FiniteElement.SimplicialSobolev.gradWkpTwoHDiv2DL`: continuous linear coordinate first-derivative extractors $W^{2,2}(\Omega) \to W^{1,2}(\Omega)$ and gradient lifting into `HDiv2D Omega`.
- `FiniteElement.SimplicialSobolev.enclosingBall`, `FiniteElement.SimplicialSobolev.extendByZeroLpL`, `FiniteElement.SimplicialSobolev.weakPoissonPotentialL`, `FiniteElement.SimplicialSobolev.weakPoissonCoordL`, `FiniteElement.SimplicialSobolev.weakPoissonLiftingL`, `FiniteElement.SimplicialSobolev.div_weakPoissonLiftingL`: enclosing ball, $L^2$ zero-extension, Closed-Graph $W^{2,2}(\Omega)$ weak-Poisson potential operator, coordinate $W^{1,2}(\Omega)$ partial-derivative operators, and bounded linear right inverse of `HDiv2D.div`.
- `FiniteElement.SimplicialSobolev.vec2SplitLIE`, `FiniteElement.SimplicialSobolev.IsLipschitzPlanarDomain`, `FiniteElement.SimplicialSobolev.isLipschitzPlanarDomain_of_convex`, `FiniteElement.SimplicialSobolev.isLipschitzPlanarDomain_unitSquareOpen`, `FiniteElement.SimplicialSobolev.morreyContinuousL`, `FiniteElement.SimplicialSobolev.eq_morreyContinuousL_of_ae_eq`, `FiniteElement.SimplicialSobolev.morreyContinuousL_eq_of_continuousOn`: planar coordinate-split linear isometry, Lipschitz planar domains (including bounded open convex sets and the open unit square), and the bounded linear Morrey continuous-representative operator $W^{2,2}(\Omega) \to C(\overline{\Omega}, \mathbb{R})$ with uniqueness and continuous evaluation.

**Literature-linked results**

- *theorem, exact match* — Homogeneous radial RT_k complement and divergence surjectivity, continuous weak-Poisson H(div; Ω) lifting operator via interior H²-regularity and Closed Graph Theorem, and 2D Morrey continuity embedding. (51 declarations; Gilbarg & Trudinger 2001; Brezis 2010; Brenner & Scott 2007)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*


### Reference and Physical-Triangle Raviart–Thomas Edge-Trace Dual Lifting

`PaperLib.NumericalAnalysis.SimplicialSobolev.RTDualLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/RTDualLift.lean) · 2 public theorems · 5 definitions · 739 lines

Constructs the canonical Raviart–Thomas dual lifting $\tau \in \mathrm{RT}_k(T)$ on the reference triangle and on any $\sigma$-shape-regular physical triangle $T \subset \mathbb{R}^2$: given a polynomial trace datum $r \in \mathcal{P}_k(\mathbb{R}^2)$ on a prescribed edge $e_{T, i_0}$, the lifted field $\tau$ reproduces the edge-$i_0$ normal-trace moments against $\mathcal{P}_k$, has vanishing normal-trace moments on the other two edges and vanishing interior moments against $\mathrm{BDM}_{k-1}$ (for $k \ge 1$), and satisfies the scaled $L^2$ stability bound $\|\tau\|_{L^2(T)} \le C\,\sqrt{\mathrm{diam}(T)}\,\|r\|_{L^2(e_{T, i_0})}$.

**Main declarations**

- `FiniteElement.SimplicialSobolev.exists_ref_physicalRT_edge_trace_lift`: reference-triangle moment lifting from $\mathcal{P}_k(\hat{e}_{i_0})$ to $\mathrm{RT}_k(\hat{T})$.
- `FiniteElement.SimplicialSobolev.exists_physicalRT_edge_trace_lift`: shape-regular physical triangle Piola dual lifting from $\mathcal{P}_k(e_{T, i_0})$ to $\mathrm{RT}_k(T)$ with uniform $L^2(T)$ stability bound.

**Literature-linked results**

- *theorem, exact match* — Canonical reference and physical-triangle Raviart–Thomas edge-trace dual lifting reproducing normal-trace moments on a single edge with scaled L² stability. (2 declarations; Brezzi, Douglas & Marini 1985; Brezzi 1974; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Reference-Triangle Brezzi–Fortin Unisolvency, Trace Bounds, and Dual Stability

`PaperLib.NumericalAnalysis.SimplicialSobolev.ReferenceBrezziFortin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/ReferenceBrezziFortin.lean) · 26 public theorems · 9 definitions · 995 lines

This module develops the reference-triangle Brezzi–Fortin finite element unisolvency, trace inverse, $W^{1, 2}$ facet trace, and dual moment stability theory for `FiniteElement.physicalRTSpace k` on `refOpenPolyhedron`:

1. **Reference facets (`refFacet`)**: Cartesian descriptions of the three edges of `refOpenPolyhedron`, isometric 1D parameterizations, Hausdorff measure identifications, and pointwise vanishing of continuous nonnegative functions with zero $\mathcal{H}^1$ integral (`eqOn_zero_refFacet_of_setIntegral_eq_zero`).
2. **Brezzi–Fortin $\mathrm{RT}_k$ unisolvency (`eq_zero_of_ref_rt_moments_eq_zero`)**: vanishing edge normal moments against `Module.polyFunSubmodule Vec2 k` and interior $L^2$ moments against `physicalBDMSpace (k - 1)` (`1 ≤ k`) force `v = 0`.
3. **Trace inverse, $W^{1, 2}$ trace, and dual test bounds**: finite-dimensional trace inverse bounds (`exists_ref_poly_trace_bound`, `exists_ref_rt_normal_trace_bound`), $W^{1, 2}$ facet trace bound (`exists_ref_w12_facet_trace_bound`), and dual moment stability (`exists_ref_brezziFortin_dual_bound`).
4. **Witness**: nonzero element of `physicalRTSpace 1` with zero normal trace on all three edges (`exists_mem_physicalRTSpace_one_edge_moments_zero_ne_zero`).

**Main declarations**

- `FiniteElement.SimplicialSobolev.refFacet`, `FiniteElement.SimplicialSobolev.refFacet_zero`, `FiniteElement.SimplicialSobolev.refFacet_one`, `FiniteElement.SimplicialSobolev.refFacet_two`, `FiniteElement.SimplicialSobolev.eqOn_zero_refFacet_of_setIntegral_eq_zero`.
- `FiniteElement.SimplicialSobolev.eq_zero_of_ref_rt_moments_eq_zero`.
- `FiniteElement.SimplicialSobolev.exists_ref_poly_trace_bound`, `FiniteElement.SimplicialSobolev.exists_ref_rt_normal_trace_bound`, `FiniteElement.SimplicialSobolev.exists_ref_w12_facet_trace_bound`, `FiniteElement.SimplicialSobolev.exists_ref_brezziFortin_dual_bound`.
- `FiniteElement.SimplicialSobolev.exists_mem_physicalRTSpace_one_edge_moments_zero_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Reference-triangle facet geometry, Brezzi–Fortin RT_k unisolvency, trace inverse and W^{1,2} facet-trace inequalities, and dual moment stability. (26 declarations; Brezzi, Douglas & Marini 1985; Brezzi 1974; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Reference-Triangle Brezzi–Fortin $\mathrm{RT}_k$ Interpolant

`PaperLib.NumericalAnalysis.SimplicialSobolev.ReferenceRTInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/ReferenceRTInterp.lean) · 9 public theorems · 16 definitions · 1,056 lines

This module constructs and analyzes the reference-triangle Brezzi–Fortin Raviart–Thomas interpolant `FiniteElement.SimplicialSobolev.refRTInterpL k` mapping coordinate `Fin 2 → TauCeti.W1p volume refOpenPolyhedron 2` pairs into `FiniteElement.physicalRTSpace k`:

1. **Canonical polynomial embedding (`rtToCoordW1pLM`)**: embeds `physicalRTSpace k` into `Fin 2 → TauCeti.W1p volume refOpenPolyhedron 2` with almost-everywhere coordinate agreement `value_rtToCoordW1pLM_ae`.
2. **Brezzi–Fortin interpolant (`refRTInterpL`)**: continuous linear operator defined via the finite-dimensional moment isomorphism on `physicalRTSpace k`, preserving edge normal-trace moments against `Module.polyFunSubmodule Vec2 k` (`setIntegral_refFacet_refRTInterpL_mul`), preserving interior $L^2$ moments against `physicalBDMSpace (k - 1)` when `1 ≤ k` (`setIntegral_refOpenPolyhedron_refRTInterpL_inner`), uniquely characterized by its moments (`eq_refRTInterpL`), reproducing `physicalRTSpace k` (`refRTInterpL_rtToCoordW1pLM`), and commuting weak divergence against `Module.polyFunSubmodule Vec2 k` (`setIntegral_divVec2_refRTInterpL_mul`).
3. **Stability and optimal $W^{m, 2}$ approximation**: reference $H^1 \to L^2$ stability (`exists_ref_rtInterp_l2_bound`) and optimal $W^{m, 2}$ $L^2$ approximation for `1 ≤ m ≤ k + 1` (`exists_ref_rtInterp_approx_bound`).

**Main declarations**

- `FiniteElement.SimplicialSobolev.rtToCoordW1pLM`, `FiniteElement.SimplicialSobolev.value_rtToCoordW1pLM_ae`.
- `FiniteElement.SimplicialSobolev.refRTInterpL`, `FiniteElement.SimplicialSobolev.setIntegral_refFacet_refRTInterpL_mul`, `FiniteElement.SimplicialSobolev.setIntegral_refOpenPolyhedron_refRTInterpL_inner`, `FiniteElement.SimplicialSobolev.eq_refRTInterpL`, `FiniteElement.SimplicialSobolev.refRTInterpL_eq_of_value_ae_eq`, `FiniteElement.SimplicialSobolev.refRTInterpL_rtToCoordW1pLM`, `FiniteElement.SimplicialSobolev.setIntegral_divVec2_refRTInterpL_mul`.
- `FiniteElement.SimplicialSobolev.exists_ref_rtInterp_l2_bound`, `FiniteElement.SimplicialSobolev.exists_ref_rtInterp_approx_bound`.

**Literature-linked results**

- *theorem, exact match* — Reference-triangle Brezzi–Fortin RT_k interpolant refRTInterpL, normal-trace/interior moment identities, L² stability, and reference approximation error bound. (9 declarations; Brezzi, Douglas & Marini 1985; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*


### Reference Triangle Polyhedron, Deny–Lions Approximation, and Sobolev–Morrey Embedding

`PaperLib.NumericalAnalysis.SimplicialSobolev.ReferenceSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/ReferenceSobolev.lean) · 58 public theorems · 8 definitions · 1,340 lines

This module develops the reference-triangle Sobolev and polynomial approximation theory underlying conforming planar finite element analysis on `EuclideanSpace ℝ (Fin 2)`:

1. **Reference triangle polyhedral presentation**: outward unit normals `refNormal` and offsets `refOffset` cutting out the open unit right triangle `refOpenPolyhedron = {x ∈ ℝ² | 0 < x 0 ∧ 0 < x 1 ∧ x 0 + x 1 < 1}` and closed reference triangle `TauCeti.closedPolyhedron refNormal refOffset = {x ∈ ℝ² | 0 ≤ x 0 ∧ 0 ≤ x 1 ∧ x 0 + x 1 ≤ 1}`, together with compactness, convexity, preconnectedness, and closure/interior identifications.
2. **Canonical polynomial-to-Sobolev embedding**: smooth regularity, vanishing higher Fréchet derivatives, and the linear map `polyFunToWkpLM` embedding `Module.polyFunSubmodule Vec2 k` into `TauCeti.Wkp volume U 2 m` on bounded open planar domains `U`, with injectivity on nonempty `U` and vanishing `sobolevSeminorm` above degree `k`.
3. **Vanishing `m`-th weak derivative and reference Deny–Lions approximation**: characterization of functions in `W^{m, 2}(U)` (`m ≥ 1`) with zero `m`-th Sobolev seminorm on preconnected open planar sets as polynomials of total degree `≤ m - 1`, and the reference Deny–Lions / Poincaré quotient estimate on `refOpenPolyhedron` via Rellich–Kondrachov compactness and Peetre's compact-error estimate.
4. **Reference two-dimensional Sobolev–Morrey continuous representative**: bounded linear operators `refMorreyHolderL` into `C^{0, 1/2}(T̂)` and `refMorreyContinuousL` into `C(T̂, ℝ)` obtained by composing `W^{2, 2}(T̂) ↪ W^{1, 4}(T̂)` with Morrey's supercritical embedding, together with uniqueness, exact polynomial reproduction, and `H^1` frontier-trace consistency.
5. **Reference Bramble–Hilbert operator estimates and witnesses**: quantitative operator bounds for linear maps annihilating `P_{m-1}` and polynomial-reproducing operators on `W^{m, 2}(T̂)`, paired with quadratic non-vacuity and disconnected-domain counterexample witnesses.

**Main declarations**

- `FiniteElement.SimplicialSobolev.refNormal`, `FiniteElement.SimplicialSobolev.refOffset`, `FiniteElement.SimplicialSobolev.refOpenPolyhedron`, `FiniteElement.SimplicialSobolev.mem_openPolyhedron_refNormal_iff`, `FiniteElement.SimplicialSobolev.mem_closedPolyhedron_refNormal_iff`, `FiniteElement.SimplicialSobolev.isBounded_refOpenPolyhedron`, `FiniteElement.SimplicialSobolev.instCompactSpaceClosedPolyhedronRefNormal`.
- `FiniteElement.SimplicialSobolev.contDiff_of_mem_polyFunSubmodule`, `FiniteElement.SimplicialSobolev.iteratedFDeriv_eq_zero_of_mem_polyFunSubmodule`, `FiniteElement.SimplicialSobolev.polyFunToWkpLM`, `FiniteElement.SimplicialSobolev.value_polyFunToWkpLM_ae`, `FiniteElement.SimplicialSobolev.polyFunToWkpLM_injective`, `FiniteElement.SimplicialSobolev.sobolevSeminorm_polyFunToWkpLM_eq_zero`.
- `FiniteElement.SimplicialSobolev.exists_mem_polyFunSubmodule_of_sobolevSeminorm_eq_zero`, `FiniteElement.SimplicialSobolev.exists_eq_polyFunToWkpLM_of_sobolevSeminorm_eq_zero`, `FiniteElement.SimplicialSobolev.exists_ref_denyLions_const`.
- `FiniteElement.SimplicialSobolev.refMorreyHolderL`, `FiniteElement.SimplicialSobolev.refMorreyContinuousL`, `FiniteElement.SimplicialSobolev.refMorreyContinuousL_ae`, `FiniteElement.SimplicialSobolev.eq_refMorreyContinuousL`, `FiniteElement.SimplicialSobolev.refMorreyContinuousL_polyFunToWkpLM`, `FiniteElement.SimplicialSobolev.polyhedronFrontierTrace_firstOrder_ae_eq_refMorreyContinuousL`.
- `FiniteElement.SimplicialSobolev.norm_apply_le_of_eq_zero_on_polyFunToWkpLM`, `FiniteElement.SimplicialSobolev.exists_norm_apply_le_sobolevSeminorm_of_eq_zero`, `FiniteElement.SimplicialSobolev.sobolevSeminorm_sub_le_of_fixes_polyFunToWkpLM`, `FiniteElement.SimplicialSobolev.exists_ref_denyLions_quadratic_witness`, `FiniteElement.SimplicialSobolev.exists_not_isPreconnected_seminorm_zero_not_poly`.

**Literature-linked results**

- *theorem, exact match* — Polyhedral presentation of the planar reference triangle, Deny–Lions / Bramble–Hilbert polynomial approximation estimates, and reference Sobolev–Morrey embedding. (58 declarations; Brenner & Scott 2007; Brezis 2010)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Simplicial Degree-`k` Lagrange Interpolation and Conforming `H^1` / `H_0^1` Spaces

`PaperLib.NumericalAnalysis.SimplicialSobolev.SimplicialLagrangeInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/SimplicialLagrangeInterp.lean) · 53 public theorems · 17 definitions · 1,483 lines

Develops planar simplicial degree-`k` (`1 ≤ k`) Lagrange finite element interpolation and conforming `H^1(Ω)` / `H_0^1(Ω)` finite element spaces on `Vec2 = EuclideanSpace ℝ (Fin 2)`:

1. **Local simplicial degree-`k` Lagrange interpolation**: principal lattice nodes `refLagrangeNode` and dual basis `refLagrangeBasis` on the reference triangle `T̂`, affine pushforward nodes `triangleLagrangeNode` and interpolant `triangleLagrangeInterp`, affine invariance, polynomial reproduction, edge restriction uniqueness, Sobolev–Morrey interpolant `triangleLagrangeInterpWkp`, and local error bound `exists_local_lagrangeInterp_approx_bound`.
2. **Global Lagrange interpolant and conforming `H^1` / `H_0^1` spaces**: elementwise-pasted interpolant `globalLagrangeInterp` / `globalLagrangeInterpLp`, conforming spaces `conformingLagrangeSpace` and `conformingLagrangeZeroSpace` with inter-element edge continuity and boundary vanishing characterizations, and Sobolev interpolants `globalLagrangeInterpW1p` / `globalLagrangeInterpW1p0`.

**Main declarations**

- Local interpolation: `FiniteElement.SimplicialSobolev.refLagrangeNode`, `FiniteElement.SimplicialSobolev.refLagrangeBasis`, `FiniteElement.SimplicialSobolev.eq_sum_refLagrangeBasis`, `FiniteElement.SimplicialSobolev.triangleLagrangeNode`, `FiniteElement.SimplicialSobolev.triangleLagrangeInterp`, `FiniteElement.SimplicialSobolev.triangleLagrangeInterp_comp_triangleChart`, `FiniteElement.SimplicialSobolev.triangleLagrangeInterp_of_mem`, `FiniteElement.SimplicialSobolev.eqOn_triangleEdge_triangleLagrangeInterp`, `FiniteElement.SimplicialSobolev.triangleLagrangeInterpWkp`, `FiniteElement.SimplicialSobolev.exists_local_lagrangeInterp_approx_bound`.
- Global interpolant & conforming spaces: `FiniteElement.SimplicialSobolev.globalLagrangeInterp`, `FiniteElement.SimplicialSobolev.globalLagrangeInterpLp`, `FiniteElement.SimplicialSobolev.conformingLagrangeSpace`, `FiniteElement.SimplicialSobolev.mem_conformingLagrangeSpace_iff_eqOn_interiorEdge`, `FiniteElement.SimplicialSobolev.conformingLagrangeZeroSpace`, `FiniteElement.SimplicialSobolev.mem_conformingLagrangeZeroSpace_iff_eqOn_boundaryEdge`, `FiniteElement.SimplicialSobolev.globalLagrangeInterpW1p`, `FiniteElement.SimplicialSobolev.globalLagrangeInterpW1p0`.

**Literature-linked results**

- *theorem, exact match* — Principal-lattice Lagrange nodes and dual basis on reference and physical triangles, affine invariance, polynomial reproduction, edge-restriction uniqueness, and global conforming H¹/H¹_0 Lagrange finite element spaces. (53 declarations; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*


### Planar Triangle Polyhedral Geometry, 1D Facet Integrals, and Shape Regularity

`PaperLib.NumericalAnalysis.SimplicialSobolev.TrianglePolyhedron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/TrianglePolyhedron.lean) · 94 public theorems · 17 definitions · 1,494 lines

Develops the Euclidean, affine, and polyhedral geometry of nondegenerate planar triangles $T = (v_0, v_1, v_2)$ in `Vec2 = EuclideanSpace ℝ (Fin 2)` together with the 1D Hausdorff segment integration formula and scale-invariant shape-regularity bounds:

1. **Planar triangle geometry**: signed area `triangleSignedAreaPts`/`triangleSignedArea`, equivalence with affine independence, unsigned area `triangleArea`, quarter-turn `rot90Vec2`, open triangle `openTriangle`, edges `triangleEdge`, lengths `triangleEdgeLength`, outward unit normals `triangleNormal`, offsets `triangleOffset`, `refTriangle`, affine chart `triangleChart`, diameter `triangleDiam`, incenter `triangleIncenter`, inradius `triangleInradius`, and `IsShapeRegularTriangle`.
2. **Polyhedral identifications & 1D Hausdorff integrals**: identification of `openTriangle T` with `TauCeti.openPolyhedron`, `T.closedInterior` with `TauCeti.closedPolyhedron`, and facets with `triangleEdge T`; unit normals, distinctness, ridge `μHE[1]`-nullity, chart image laws, area `volume (openTriangle T) = volume T.closedInterior = ENNReal.ofReal (triangleArea T)`, and 1D Hausdorff segment integration on `[a, b] ⊂ ℝ²`.
3. **Shape-regularity bounds**: `2 * triangleInradius T ≤ triangleDiam T`, edge/area/operator-norm comparability under `IsShapeRegularTriangle σ T`, `5`-shape-regularity of `uniformTriMesh N hN` and `refTriangle`, and a negative separation witness `exists_not_isShapeRegularTriangle`.

**Main declarations**

- Geometry & regularity: `triangleSignedAreaPts`, `affineIndependent_iff_triangleSignedAreaPts_ne_zero`, `triangleSignedArea`, `triangleArea`, `triangleArea_pos`, `rot90Vec2`, `openTriangle`, `triangleEdge`, `triangleEdgeLength`, `triangleEdgeLength_pos`, `triangleEdge_injective`, `triangleNormal`, `triangleOffset`, `refTriangle`, `triangleChart`, `triangleDiam`, `triangleIncenter`, `triangleInradius`, `IsShapeRegularTriangle`.
- Polyhedral & 1D Hausdorff: `openTriangle_eq_openPolyhedron`, `closedInterior_eq_closedPolyhedron`, `polyhedronFacet_triangle_eq_triangleEdge`, `norm_triangleNormal`, `pairwise_ne_triangleNormal`, `euclideanHausdorffMeasure_triangleEdge_inter_eq_zero`, `triangleChart_image_refOpenPolyhedron`, `triangleChart_image_refClosedPolyhedron`, `volume_openTriangle`, `volume_closedInterior_triangle`, `setIntegral_segment_euclideanHausdorffMeasure_one`, `euclideanHausdorffMeasure_one_segment`.
- Bounds & witnesses: `two_mul_triangleInradius_le_triangleDiam`, `IsShapeRegularTriangle.two_div_mul_triangleDiam_le_edgeLength`, `IsShapeRegularTriangle.triangleDiam_sq_div_le_triangleArea`, `triangleArea_le_sqrt_three_div_four_mul_triangleDiam_sq`, `opNorm_triangleChart_linear_le`, `opNorm_triangleChart_symm_linear_le`, `IsShapeRegularTriangle.opNorm_triangleChart_symm_linear_le`, `isShapeRegularTriangle_uniformTriMesh`, `isShapeRegularTriangle_refTriangle`, `exists_not_isShapeRegularTriangle`.

**Literature-linked results**

- *theorem, exact match* — Signed/unsigned triangle area, affine independence, outward unit normals, 1D Hausdorff facet integration, and scale-invariant shape-regularity bounds on planar triangles. (94 declarations; Brenner & Scott 2007; Mu, Wang & Wang 2014)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Mu, Wang & Wang 2014](https://doi.org/10.1002/num.21905), *Shape regularity conditions for polygonal/polyhedral meshes, exemplified in a discontinuous Galerkin discretization*


### Edge Averages/Jumps and Elementwise Raviart–Thomas Weak Gradient $\nabla_w$

`PaperLib.NumericalAnalysis.SimplicialSobolev.WeakGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/WeakGradient.lean) · 32 public theorems · 10 definitions · 1,180 lines

Constructs canonical edge averages `avgBrokenEdge`, normal jumps `jumpBrokenEdge`, the boundary- vanishing broken polynomial subspace `brokenZeroSpace` ($V_h^0$), the local Raviart–Thomas weak gradient `weakGradElem` ($\nabla_w|_T \in \mathrm{RT}_k(T)$), and the continuous linear global weak gradient `weakGradL : brokenPolySpace Omega mesh k →L[ℝ] Lp Vec2 2 (volume.restrict ↑Omega)`. Establishes the conforming-divergence duality identity (`\label{lem:ss-weak-grad-div-duality}`) and agreement $\nabla_w v = \nabla v$ on conforming $H^1$ finite element functions (`\label{lem:ss-weak-grad-conforming}`).

**Main declarations**

- `FiniteElement.SimplicialSobolev.avgBrokenEdge`, `FiniteElement.SimplicialSobolev.jumpBrokenEdge`, `FiniteElement.SimplicialSobolev.avgBrokenEdge_mem_polyFunSubmodule`, `FiniteElement.SimplicialSobolev.avgBrokenEdge_interiorEdge`, `FiniteElement.SimplicialSobolev.avgBrokenEdge_boundaryEdge`, `FiniteElement.SimplicialSobolev.jumpBrokenEdge_interiorEdge`, `FiniteElement.SimplicialSobolev.jumpBrokenEdge_boundaryEdge`.
- `FiniteElement.SimplicialSobolev.brokenZeroSpace`, `FiniteElement.SimplicialSobolev.mem_brokenZeroSpace_iff`, `FiniteElement.SimplicialSobolev.eqOn_zero_brokenPolyAt_of_mem_brokenZeroSpace`, `FiniteElement.SimplicialSobolev.eqOn_zero_avgBrokenEdge_of_mem_brokenZeroSpace`, `FiniteElement.SimplicialSobolev.avgBrokenEdge_eq_of_mem_conformingLagrangeSpace`, `FiniteElement.SimplicialSobolev.jumpBrokenEdge_eq_zero_of_mem_conformingLagrangeSpace`, `FiniteElement.SimplicialSobolev.mem_brokenZeroSpace_of_mem_conformingLagrangeZeroSpace`.
- `FiniteElement.SimplicialSobolev.weakGradElem`, `FiniteElement.SimplicialSobolev.setIntegral_inner_weakGradElem`, `FiniteElement.SimplicialSobolev.weakGradElem_unique`, `FiniteElement.SimplicialSobolev.weakGradElem_zero`, `FiniteElement.SimplicialSobolev.weakGradElem_add`, `FiniteElement.SimplicialSobolev.weakGradElem_smul`, `FiniteElement.SimplicialSobolev.weakGradElem_sub`.
- `FiniteElement.SimplicialSobolev.weakGradL`, `FiniteElement.SimplicialSobolev.weakGradL_ae`, `FiniteElement.SimplicialSobolev.inner_weakGradL_eq_sum`, `FiniteElement.SimplicialSobolev.setIntegral_inner_weakGradL_eq`, `FiniteElement.SimplicialSobolev.sum_edge_avg_inner_normal_globalRT_eq_zero`, `FiniteElement.SimplicialSobolev.setIntegral_div_mul_broken_eq_inner_weakGrad`, `FiniteElement.SimplicialSobolev.weakGradElem_eq_gradient_of_mem_conformingLagrangeSpace`, `FiniteElement.SimplicialSobolev.weakGradL_eq_gradient_of_mem_conformingLagrangeSpace`.

**Literature-linked results**

- *theorem, exact match* — Edge averages and normal jumps on broken polynomial spaces, boundary-vanishing subspace V_h^0, elementwise and global Raviart–Thomas weak gradient ∇_w, conforming-divergence duality, and consistency ∇_w v = ∇v on conforming H¹ functions. (32 declarations; Wang & Ye 2012; Wang & Ye 2014; Brezzi, Douglas & Marini 1985)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Wang & Ye 2012](https://doi.org/10.1016/j.cam.2012.10.003), *A weak Galerkin finite element method for second-order elliptic problems*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*


### Discrete Weak-Gradient Norm, Broken $H^1$ Seminorm Equivalence, and $V_h^0$ Definiteness

`PaperLib.NumericalAnalysis.SimplicialSobolev.WeakGradientNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SimplicialSobolev/WeakGradientNorm.lean) · 26 public theorems · 3 definitions · 1,454 lines

Defines the discrete weak-gradient norm `weakGradNorm` ($\3bar v \3bar = \|\nabla_w v\|_{L^2(\Omega)}$) and the jump-augmented broken $H^1$ seminorm `brokenH1Norm` ($\|v\|_{1, h}$) on conforming planar triangulations, establishes the fundamental difference identity for $\nabla_w v|_T - \nabla(v|_T)$, proves the uniform two-sided norm equivalence $C_1 \|v\|_{1, h} \le \3bar v \3bar \le C_2 \|v\|_{1, h}$ with constants independent of mesh size, and deduces definiteness of `weakGradNorm` on the boundary-vanishing broken space `brokenZeroSpace` over connected regular-open planar domains.

**Main declarations**

- `FiniteElement.SimplicialSobolev.weakGradNorm`, `FiniteElement.SimplicialSobolev.weakGradNorm_def`, `FiniteElement.SimplicialSobolev.weakGradNorm_sq_eq`, `FiniteElement.SimplicialSobolev.weakGradNorm_nonneg`, `FiniteElement.SimplicialSobolev.weakGradNorm_zero`, `FiniteElement.SimplicialSobolev.weakGradNorm_neg`, `FiniteElement.SimplicialSobolev.weakGradNorm_smul`, `FiniteElement.SimplicialSobolev.weakGradNorm_add_le`, `FiniteElement.SimplicialSobolev.weakGradNorm_sub_le`.
- `FiniteElement.SimplicialSobolev.diam_segment`, `FiniteElement.SimplicialSobolev.diam_triangleEdge`, `FiniteElement.SimplicialSobolev.brokenH1NormSq`, `FiniteElement.SimplicialSobolev.brokenH1Norm`, `FiniteElement.SimplicialSobolev.brokenH1Norm_nonneg`, `FiniteElement.SimplicialSobolev.brokenH1Norm_sq_eq`, `FiniteElement.SimplicialSobolev.brokenH1Norm_zero`, `FiniteElement.SimplicialSobolev.brokenH1Norm_smul`, `FiniteElement.SimplicialSobolev.brokenH1Norm_neg`.
- `FiniteElement.SimplicialSobolev.setIntegral_inner_weakGradElem_sub_grad`, `FiniteElement.SimplicialSobolev.exists_weakGradNorm_le_brokenH1Norm`, `FiniteElement.SimplicialSobolev.exists_brokenH1Norm_le_weakGradNorm`, `FiniteElement.SimplicialSobolev.exists_weakGradNorm_equiv_brokenH1Norm`, `FiniteElement.SimplicialSobolev.eq_zero_of_weakGradNorm_eq_zero`, `FiniteElement.SimplicialSobolev.weakGradNorm_eq_zero_iff`, `FiniteElement.SimplicialSobolev.weakGradNorm_eq_norm_gradient_of_mem_conformingLagrangeSpace`, `FiniteElement.SimplicialSobolev.brokenH1Norm_eq_norm_gradient_of_mem_conformingLagrangeSpace`.

**Literature-linked results**

- *theorem, exact match* — Discrete weak-gradient norm ‖∇_w v‖_{L²(Ω)}, jump-augmented broken H¹ seminorm ‖v‖_{1,h}, mesh-independent two-sided norm equivalence, and definiteness on V_h^0 over connected meshes. (26 declarations; Wang & Ye 2012; Wang & Ye 2014; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Wang & Ye 2012](https://doi.org/10.1016/j.cam.2012.10.003), *A weak Galerkin finite element method for second-order elliptic problems*; [Wang & Ye 2014](https://doi.org/10.1090/s0025-5718-2014-02852-4), *A weak Galerkin mixed finite element method for second order elliptic problems*


