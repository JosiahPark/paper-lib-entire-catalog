# Hybrid High Order

Area `PaperLib.NumericalAnalysis.HybridHighOrder` of DeepMind's PaperLib: 10 modules, 502 public theorems, 133 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DiscretePoincare` | 14 | Discrete Poincaré Inequality on Geometric Polytopal Meshes |
| `DiscreteTraceTheory` | 23 | Discrete Trace Theory, Scaling Invariance, and Boundary Poincaré–Wirtinger |
| `DivergenceReconstruction` | 38 | Divergence-Preserving Velocity Reconstruction for Hybrid High-Order Methods |
| `GeometricMesh` | 90 | Geometric Polytopal Meshes, Hybrid Spaces, Local Trace Inequalities, and Homothetic Scaling |
| `GlobalSpace` | 52 | Global Hybrid High-Order Spaces, Assembled Stiffness, Stability, and Source Error Estimates |
| `KoszulPolynomial` | 52 | 3D Polynomial Differential Operators, Shifted Koszul Complex, and Piola Equivariance |
| `LocalOperator` | 60 | Local Hybrid High-Order (HHO) Operators, Stabilization, Stability, and Elliptic Projector |
| `Mesh` | 74 | Polytopal Meshes, HHO Polynomial Spaces, and Broken Sobolev Seminorms |
| `StaticCondensation` | 53 | Static Condensation for Hybrid High-Order (HHO) Methods |
| `SubmeshGradient` | 46 | Simplicial Submesh Refinements, Discrete Divergence, and Submesh Gradient Reconstruction |

### Discrete Poincaré Inequality on Geometric Polytopal Meshes

`PaperLib.NumericalAnalysis.HybridHighOrder.DiscretePoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/HybridHighOrder/DiscretePoincare.lean) · 14 public theorems · 2 definitions · 1,382 lines

Formalizes Droniou–Eymard–Gallouët–Herbin (2018) Lemma B.22 — the mesh-uniform discrete Poincaré inequality for piecewise constant cell and face functions on quasi-uniform regular polytopal meshes `PolytopalGeomMesh`, together with its HHO cell-mean corollary under local polynomial Poincaré–trace (`HasLocalPolyPoincareTrace`) — under standard Lean axioms.

**Main declarations**

- `PaperLib.NumericalAnalysis.HybridHighOrder.IsPolytopalGeomPartition`: geometric partition compatibility predicate for a `PolytopalGeomMesh` (open domain and cells covering `closure domain`, frontier-to-face identifications, hyperplane faces with null pairwise ridge intersections).
- `PaperLib.NumericalAnalysis.HybridHighOrder.discretePoincare_piecewiseConst_le`: discrete Poincaré inequality (DEGH 2018 Lemma B.22) with explicit mesh-independent constant `9 * 2 ^ (d - 1) / cGeom ^ 2`.
- `PaperLib.NumericalAnalysis.HybridHighOrder.sum_cellVol_mul_cellMean_sq_le`: HHO cell-mean $L^2$ estimate combining DEGH 2018 Lemma B.22 with interior and boundary cell-to-face jump bounds.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Di Pietro, Ern & Lemaire 2014](https://doi.org/10.1515/cmam-2014-0018), *An Arbitrary-Order and Compact-Stencil Discretization of Diffusion on General Meshes Based on Local Reconstruction Operators*; [Eymard, Gallouët & Herbin 2010](https://doi.org/10.1093/imanum/drn084), *Discretization of heterogeneous and anisotropic diffusion problems on general nonconforming meshes SUSHI: a scheme using stabilization and hybrid interfaces*


### Discrete Trace Theory, Scaling Invariance, and Boundary Poincaré–Wirtinger

`PaperLib.NumericalAnalysis.HybridHighOrder.DiscreteTraceTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/HybridHighOrder/DiscreteTraceTheory.lean) · 23 public theorems · 8 definitions · 1,480 lines

Discrete $H^1$-to-$H^{1/2}$ trace, bounded trace lifting, boundary face-annulus cardinality, boundary centroid separation, homothetic scaling invariance, unconditional boundary Poincaré–Wirtinger inequality, and a concrete 1-cell $k = 0$ unit-square realization on `PolytopalGeomMesh` under standard Lean axioms.

**Main declarations**

- `PaperLib.NumericalAnalysis.HybridHighOrder.PolytopalGeomMesh.faceAnnulusPair`, `PaperLib.NumericalAnalysis.HybridHighOrder.PolytopalGeomMesh.faceAnnulus`, `PaperLib.NumericalAnalysis.HybridHighOrder.PolytopalGeomMesh.mem_faceAnnulus_natFloor_succ`: boundary face-annulus slices around a boundary face at mesh scale `l`.
- `PaperLib.NumericalAnalysis.HybridHighOrder.HasBoundaryCentroidSeparation`, `PaperLib.NumericalAnalysis.HybridHighOrder.HasBoundaryCentroidSeparation.scale`: boundary centroid-separation predicate and its homothetic scaling invariance.
- `PaperLib.NumericalAnalysis.HybridHighOrder.DiscreteTraceTheoryHypothesis`: explicit hypothesis predicate packaging the discrete trace, lifting, boundary face-annulus cardinality, and scale-invariant boundary Poincaré–Wirtinger estimates.
- `PaperLib.NumericalAnalysis.HybridHighOrder.DiscreteTraceTheoryHypothesis.scale`: homothetic scaling invariance for `2 ≤ d`.
- `PaperLib.NumericalAnalysis.HybridHighOrder.boundary_poincare_wirtinger_le`: unconditional boundary Poincaré–Wirtinger inequality with explicit constant `2` for `1 ≤ d`.
- `PaperLib.NumericalAnalysis.HybridHighOrder.unitSquareSingleCellGeomMesh`, `PaperLib.NumericalAnalysis.HybridHighOrder.isQuasiUniformRegularMesh_unitSquareSingleCell`, `PaperLib.NumericalAnalysis.HybridHighOrder.hasBoundaryCentroidSeparation_unitSquareSingleCell`, `PaperLib.NumericalAnalysis.HybridHighOrder.hasLocalPolyPoincareTrace_unitSquareSingleCell`, `PaperLib.NumericalAnalysis.HybridHighOrder.discreteTraceTheoryHypothesis_unitSquareSingleCell_k0` and `PaperLib.NumericalAnalysis.HybridHighOrder.discreteTraceTheoryHypothesis_scaled_unitSquare_k0`: concrete 2D single-cell `k = 0` unit-square witness and its homothetic family.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Di Pietro & Ern 2015](https://doi.org/10.1016/j.cma.2014.09.009), *A hybrid high-order locking-free method for linear elasticity on general meshes*


### Divergence-Preserving Velocity Reconstruction for Hybrid High-Order Methods

`PaperLib.NumericalAnalysis.HybridHighOrder.DivergenceReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/HybridHighOrder/DivergenceReconstruction.lean) · 38 public theorems · 3 definitions · 941 lines

Local double saddle-point well-posedness, Galerkin orthogonality, divergence-preserving Raviart--Thomas velocity reconstruction, polynomial reproduction, local and global stability, optimal approximation, and polynomial consistency for Hybrid High-Order (HHO) discretizations:

- **Double saddle-point systems (`PaperLib.NumericalAnalysis.HybridHighOrder.IsDoubleSaddleSolution`)**: variational formulation on real inner product spaces `(V₀, Q₁, Q₂)`, unconditional primal uniqueness, full multiplier uniqueness under joint constraint surjectivity, finite-dimensional existence and uniqueness via orthonormal coordinates and block double saddle-point nonsingularity, and Galerkin orthogonality with best-approximation energy bounds.
- **Divergence-preserving velocity reconstruction (`PaperLib.NumericalAnalysis.HybridHighOrder.IsDivPreservingRecon`)**: boundary normal-trace matching, divergence matching, Koszul-complement matching, and bubble-kernel orthogonality; uniqueness and existence from double saddle-point solvers; polynomial reproduction; local `L^2` stability; optimal `h^{k+1}` approximation; and polynomial consistency via Koszul and gradient direct-sum recovery.
- **Global `L^r` stability aggregation (`PaperLib.NumericalAnalysis.HybridHighOrder.globalLrNorm`, `PaperLib.NumericalAnalysis.HybridHighOrder.global_lr_norm_le_of_local_bounds`, `PaperLib.NumericalAnalysis.HybridHighOrder.global_lr_norm_le_of_local_bounds_dim`)**: cellwise-to-global `L^r` aggregation for general `r ≥ 1` combining arbitrary inverse scaling (in particular `h_T^{1 + d(1/r - 1/2)}` in dimension `d`), `ℓ^2`-to-`ℓ^r` embedding, Hölder's inequality, and discrete Sobolev bounds.

**Main declarations**

- Double saddle-point well-posedness: `PaperLib.NumericalAnalysis.HybridHighOrder.IsDoubleSaddleSolution`, `PaperLib.NumericalAnalysis.HybridHighOrder.isDoubleSaddleSolution_def`, `PaperLib.NumericalAnalysis.HybridHighOrder.isDoubleSaddleSolution_iff`, `PaperLib.NumericalAnalysis.HybridHighOrder.IsDoubleSaddleSolution.fst_eq`, `PaperLib.NumericalAnalysis.HybridHighOrder.IsDoubleSaddleSolution.unique`, `PaperLib.NumericalAnalysis.HybridHighOrder.surjective_prod_iff`, `PaperLib.NumericalAnalysis.HybridHighOrder.existsUnique_doubleSaddleSolution`, `PaperLib.NumericalAnalysis.HybridHighOrder.IsDoubleSaddleSolution.inner_sub_eq`, `PaperLib.NumericalAnalysis.HybridHighOrder.IsDoubleSaddleSolution.norm_sub_le`.
- Divergence-preserving reconstruction: `PaperLib.NumericalAnalysis.HybridHighOrder.IsDivPreservingRecon`, `PaperLib.NumericalAnalysis.HybridHighOrder.isDivPreservingRecon_def`, `PaperLib.NumericalAnalysis.HybridHighOrder.isDivPreservingRecon_iff`, `PaperLib.NumericalAnalysis.HybridHighOrder.IsDivPreservingRecon.unique`, `PaperLib.NumericalAnalysis.HybridHighOrder.isDivPreservingRecon_of_doubleSaddle`, `PaperLib.NumericalAnalysis.HybridHighOrder.IsDivPreservingRecon.reproduces_poly`, `PaperLib.NumericalAnalysis.HybridHighOrder.IsDivPreservingRecon.norm_sub_le`, `PaperLib.NumericalAnalysis.HybridHighOrder.IsDivPreservingRecon.interp_error_le`, `PaperLib.NumericalAnalysis.HybridHighOrder.IsDivPreservingRecon.proj_eq_of_isCompl`.
- Global `L^r` aggregation: `PaperLib.NumericalAnalysis.HybridHighOrder.globalLrNorm`, `PaperLib.NumericalAnalysis.HybridHighOrder.globalLrNorm_def`, `PaperLib.NumericalAnalysis.HybridHighOrder.globalLrNorm_apply`, `PaperLib.NumericalAnalysis.HybridHighOrder.globalLrNorm_le_brokenNorm_of_two_le`, `PaperLib.NumericalAnalysis.HybridHighOrder.globalLrNorm_le_mul_brokenNorm_of_le_two`, `PaperLib.NumericalAnalysis.HybridHighOrder.global_lr_norm_le_of_local_bounds`, `PaperLib.NumericalAnalysis.HybridHighOrder.global_lr_norm_le_of_local_bounds_dim`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Di Pietro & Krell 2017](https://doi.org/10.1007/s10915-017-0512-x), *A Hybrid High-Order Method for the Steady Incompressible Navier–Stokes Problem*; [Castanon Quiroz & Di Pietro 2020](https://doi.org/10.1016/j.camwa.2019.12.005), *A Hybrid High-Order method for the incompressible Navier–Stokes problem robust for large irrotational body forces*


### Geometric Polytopal Meshes, Hybrid Spaces, Local Trace Inequalities, and Homothetic Scaling

`PaperLib.NumericalAnalysis.HybridHighOrder.GeometricMesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/HybridHighOrder/GeometricMesh.lean) · 90 public theorems · 29 definitions · 1,430 lines

Geometric polytopal meshes in $\mathbb{R}^d$ ($d \ge 1$), quasi-uniformity (`IsQuasiUniformRegularMesh`), local polynomial Poincaré–trace (`HasLocalPolyPoincareTrace`, proved on 2D open rectangles in `local_poly_poincare_trace_rect2D`), hybrid/boundary skeleton spaces, discrete $H^1$/$H^{1/2}$ seminorms, jump bounds, and homothetic scaling under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`PolytopalGeomMesh`, `cellVol`, `cellVol_def`, `cellVol_pos'`, `faceArea`, `faceArea_def`, `faceArea_pos'`, `centroidDist`, `centroidDist_def`, `centroidDist_self`, `centroidDist_comm`, `centroidDist_nonneg`, `cellFaceCentroidDist`, `cellFaceCentroidDist_def`, `dist_le_diamDomain`, `dist_le_diamBoundary`, `centroidDist_le_diamBoundary`, `card_le_of_pairwise_aeDisjoint_subset_measure`, `HybridSpace`, `BoundarySkeletonSpace`, `evalPoly`, `evalPoly_def`, `evalPoly_zero`, `evalPoly_add`, `evalPoly_sub`, `evalPoly_smul`, `evalPolyLM`, `evalPolyLM_apply`, `contDiff_evalPoly`, `continuous_evalPoly`, `differentiable_evalPoly`, `C_mem_polySpace`, `constPoly`, `constPoly_def`, `evalPoly_constPoly`, `constPoly_zero`, `constHybrid`, `constHybrid_def`, `constHybrid_fst`, `constHybrid_snd` …

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Di Pietro, Ern & Lemaire 2014](https://doi.org/10.1515/cmam-2014-0018), *An Arbitrary-Order and Compact-Stencil Discretization of Diffusion on General Meshes Based on Local Reconstruction Operators*


### Global Hybrid High-Order Spaces, Assembled Stiffness, Stability, and Source Error Estimates

`PaperLib.NumericalAnalysis.HybridHighOrder.GlobalSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/HybridHighOrder/GlobalSpace.lean) · 52 public theorems · 16 definitions · 830 lines

Global Layer 3 theory for Hybrid High-Order (HHO) discretizations on polytopal meshes: global assembly & norm equivalence, DG-to-HHO discrete Poincaré & `hatTh` stability, Strang 2nd lemma & global source error estimates, and a concrete 1D 2-cell `k = 0` HHO witness.

**Public declarations** (extracted from source; the module docstring lists none)

`globalBilinForm`, `globalEnergyNormSq`, `globalEnergyNorm`, `HasGlobalNormEquiv`, `globalBilinForm_def`, `globalBilinForm_apply`, `globalBilinForm_symm`, `globalBilinForm_self_nonneg`, `abs_globalBilinForm_le_sqrt`, `globalEnergyNormSq_def`, `globalEnergyNormSq_apply`, `globalEnergyNormSq_nonneg`, `globalEnergyNormSq_zero`, `globalEnergyNorm_def`, `globalEnergyNorm_nonneg`, `globalEnergyNorm_sq`, `globalEnergyNorm_zero`, `globalEnergyNorm_eq_brokenNorm`, `globalEnergyNorm_smul`, `hasGlobalNormEquiv_iff`, `hasGlobalNormEquiv_of_local`, `abs_globalBilinForm_le`, `brokenDGGradNormSq`, `brokenDGGradNorm`, `brokenDGGradNormSq_def`, `brokenDGGradNormSq_nonneg`, `brokenDGGradNorm_def`, `brokenDGGradNorm_nonneg`, `brokenDGGradNorm_sq`, `brokenDGGradNorm_le_of_jump_decomp`, `discretePoincare_of_dgPoincare`, `globalBilinForm_self_pos`, `globalEnergyNorm_le_of_source_eq`, `globalBilinCLM`, `globalBilinCLM_apply`, `isCoercive_globalBilinCLM`, `hatTh`, `globalBilinForm_hatTh`, `eq_hatTh`, `existsUnique_hatTh` …

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Di Pietro, Ern & Lemaire 2014](https://doi.org/10.1515/cmam-2014-0018), *An Arbitrary-Order and Compact-Stencil Discretization of Diffusion on General Meshes Based on Local Reconstruction Operators*; [Di Pietro & Ern 2014](https://doi.org/10.1016/j.crma.2014.10.013), *Hybrid high-order methods for variable-diffusion problems on general meshes*


### 3D Polynomial Differential Operators, Shifted Koszul Complex, and Piola Equivariance

`PaperLib.NumericalAnalysis.HybridHighOrder.KoszulPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/HybridHighOrder/KoszulPolynomial.lean) · 52 public theorems · 13 definitions · 1,069 lines

This module develops the three-dimensional polynomial de Rham complex, shifted Koszul operators centered at $x_0 \in \mathbb{R}^3$, the Koszul direct-sum decomposition of local $\mathrm{BDM}_k$ polynomial vector fields, an abstract recovery norm-equivalence inequality for direct-sum decompositions in finite-dimensional inner product spaces, and covariant Piola equivariance of shifted Koszul fields under affine transformations, all proved under standard Lean axioms.

**Main declarations**

- Differential operators and exact sequence: `HybridHighOrder.cross3`, `HybridHighOrder.polyGrad3`, `HybridHighOrder.polyCurl3`, `HybridHighOrder.polyDiv3`, `HybridHighOrder.polyDiv3_eq_polyDiv`, `HybridHighOrder.polyCurl3_polyGrad3`, `HybridHighOrder.polyDiv3_polyCurl3`, `HybridHighOrder.polyGrad3_mem_localBDMSpace`, `HybridHighOrder.polyCurl3_mem_localBDMSpace_pred`, `HybridHighOrder.polyDiv3_mem_polySpace_pred`.
- Shifted Koszul operators and subspaces: `HybridHighOrder.shiftedCoord`, `HybridHighOrder.shiftedDot`, `HybridHighOrder.koszulCross`, `HybridHighOrder.koszulSubmodule`, `HybridHighOrder.gradPolySubmodule`, `HybridHighOrder.koszulSubmodule_le_localBDMSpace`, `HybridHighOrder.gradPolySubmodule_le_localBDMSpace`.
- Shifted homotopy identity, Koszul decomposition, and recovery inequality: `HybridHighOrder.polyCurl3_koszulCross_eq`, `HybridHighOrder.disjoint_ker_polyCurl3_koszulSubmodule`, `HybridHighOrder.injOn_polyCurl3_koszulSubmodule`, `HybridHighOrder.ker_polyCurl3_inf_localBDMSpace`, `HybridHighOrder.isCompl_gradPolySubmodule_koszulSubmodule`, `HybridHighOrder.gradPolySubmodule_sup_koszulSubmodule`, `HybridHighOrder.disjoint_gradPolySubmodule_koszulSubmodule`, `HybridHighOrder.map_polyCurl3_koszulSubmodule`, `HybridHighOrder.map_polyCurl3_koszulSubmodule_one`, `HybridHighOrder.polyCurl3_surjOn_localBDMSpace`, `HybridHighOrder.polyCurl3_surjOn_localBDMSpace_zero`, `HybridHighOrder.norm_le_of_isCompl_orthogProj`, `HybridHighOrder.norm_add_le_of_isCompl`.
- Matrix cross-product identity and covariant Piola equivariance: `HybridHighOrder.transpose_mulVec_cross_eq`, `HybridHighOrder.invTranspose_mulVec_cross_eq`, `HybridHighOrder.covariantPiolaPushforward_koszulField`, `HybridHighOrder.covariantPiolaPushforward_koszulField_contravariant`, `HybridHighOrder.covariantPiolaPushforward_refKoszulField`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Brezzi, Douglas & Marini 1985](https://doi.org/10.1007/bf01389710), *Two families of mixed finite elements for second order elliptic problems*


### Local Hybrid High-Order (HHO) Operators, Stabilization, Stability, and Elliptic Projector

`PaperLib.NumericalAnalysis.HybridHighOrder.LocalOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/HybridHighOrder/LocalOperator.lean) · 60 public theorems · 21 definitions · 775 lines

Single-cell theory of Hybrid High-Order (HHO) discretizations on real inner product and Hilbert spaces: local Neumann potential reconstruction `p_K`, difference and bridged stabilization `S_∂K`, local bilinear form `â_K(η; ·, ·)` with Cauchy–Schwarz, local discrete energy seminorm and norm equivalence with `η > 0` scaling, the elliptic projector `e_K = p_K ∘ I_K` with full bilinear Pythagoras, and a concrete 1D `k = 0` HHO witness on `(0, h)` with sharpness at `η = 0`.

**Main declarations**

- Reconstruction: `IsGradForm`, `existsUnique_neumannPotential`, `existsUnique_localPotentialRecon`, `localPotentialRecon`, `localPotentialRecon_apply_poly`, `gradForm_sub_localPotentialRecon_eq_zero`.
- Stabilization & form: `localStabilization`, `localStabilization_eq_sub_bridge`, `localStabilization_apply_poly`, `localStabForm`, `localBilinForm`, `abs_localBilinForm_le_sqrt`.
- Stability: `localEnergyNormSq`, `localEnergyNorm`, `HasLocalNormEquiv`, `abs_localBilinForm_le`, `HasLocalNormEquiv.of_one`.
- Elliptic projector: `ellipticProjector`, `ellipticProjector_idem`, `gradForm_eq_ellipticProjector_add_sub`, `gradForm_self_eq_ellipticProjector_add_sub`.
- 1D `k = 0` witness: `isGradForm_oneDimP0GradForm`, `not_isGradForm_zero`, `oneDimP0Recon`, `oneDimP0Stab`, `hasLocalNormEquiv_oneDimP0`, `not_hasLocalNormEquiv_oneDimP0_zero`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Di Pietro, Ern & Lemaire 2014](https://doi.org/10.1515/cmam-2014-0018), *An Arbitrary-Order and Compact-Stencil Discretization of Diffusion on General Meshes Based on Local Reconstruction Operators*; [Di Pietro & Ern 2015](https://doi.org/10.1016/j.cma.2014.09.009), *A hybrid high-order locking-free method for linear elasticity on general meshes*


### Polytopal Meshes, HHO Polynomial Spaces, and Broken Sobolev Seminorms

`PaperLib.NumericalAnalysis.HybridHighOrder.Mesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/HybridHighOrder/Mesh.lean) · 74 public theorems · 18 definitions · 754 lines

Reusable Layer 3 foundations for Hybrid High-Order (HHO) methods on polytopal meshes:

- **Polytopal meshes**: `HybridHighOrder.PolytopalMesh`, interior/boundary face partitions, global mesh size `meshSize`, shape regularity `IsShapeRegular`, cell adjacency `faceCells`, and conforming partition conditions `IsConformingPartition`.
- **Canonical realizations & witnesses**: 1D `uniformIntervalMesh` (linked to `TauCeti.PDE.intervalDomain` and `TauCeti.openPolyhedronOpens`), 2D `cartesianSquareMesh` (linked to `TauCeti.polyhedronBox` and `TauCeti.openPolyhedronOpens`), anisotropic stretched witness `anisotropicRectMesh`, and nonconforming witness `nonconformingEmptyFaceMesh`.
- **HHO polynomial spaces & degrees**: `polySpace d k` via `MvPolynomial.restrictTotalDegree`, dimension `(d + k).choose k` via `MvPolynomial.finrank_restrictTotalDegree`, `FiniteDimensional`, monotonicity, `d = 0, 1, 2, 3` formulas, and `IsAdmissibleHHODegree`.
- **Broken Sobolev seminorms**: `brokenNormSq` and `brokenNorm`, basic norm properties, and cellwise-to-global `h^p` aggregation (`brokenNorm_le_of_pointwise`, `brokenNorm_le_mul_meshSize_rpow`).

**Main declarations**

- `HybridHighOrder.PolytopalMesh`, `HybridHighOrder.PolytopalMesh.isInteriorFace`, `HybridHighOrder.PolytopalMesh.boundaryFaces`, `HybridHighOrder.PolytopalMesh.meshSize`, `HybridHighOrder.PolytopalMesh.IsShapeRegular`, `HybridHighOrder.PolytopalMesh.faceCells`, `HybridHighOrder.PolytopalMesh.IsConformingPartition`.
- `HybridHighOrder.uniformIntervalMesh`, `HybridHighOrder.cartesianSquareMesh`, `HybridHighOrder.anisotropicRectMesh`, `HybridHighOrder.nonconformingEmptyFaceMesh`.
- `HybridHighOrder.polySpace`, `HybridHighOrder.finrank_polySpace`, `HybridHighOrder.finiteDimensional_polySpace`, `HybridHighOrder.polySpace_mono`, `HybridHighOrder.IsAdmissibleHHODegree`.
- `HybridHighOrder.brokenNormSq`, `HybridHighOrder.brokenNorm`, `HybridHighOrder.brokenNorm_le_of_pointwise`, `HybridHighOrder.brokenNorm_le_mul_meshSize_rpow`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Di Pietro, Ern & Lemaire 2014](https://doi.org/10.1515/cmam-2014-0018), *An Arbitrary-Order and Compact-Stencil Discretization of Diffusion on General Meshes Based on Local Reconstruction Operators*; [Burman, Cicuttin, Delay & Ern 2021](https://doi.org/10.1137/19m1285901), *An Unfitted Hybrid High-Order Method with Cell Agglomeration for Elliptic Interface Problems*


### Static Condensation for Hybrid High-Order (HHO) Methods

`PaperLib.NumericalAnalysis.HybridHighOrder.StaticCondensation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/HybridHighOrder/StaticCondensation.lean) · 53 public theorems · 13 definitions · 786 lines

Algebraic block-matrix and variational static condensation for Hybrid High-Order (HHO) methods. Given a positive-definite block stiffness matrix `A = fromBlocks A_KK A_KF A_FK A_FF` and cell mass matrix `M_KK`, cell elimination yields the source Schur complement `K_FF = A_FF - A_FK A_KK⁻¹ A_KF` and reversed face elimination yields the eigenvalue Schur complement `K_KK = A_KK - A_KF A_FF⁻¹ A_FK`, with positive definiteness proved via `TauCeti.Analysis.Matrix.SchurComplement`, exact linear/eigenvalue equivalences, and strict positivity of eigenvalues. On real Hilbert spaces `V_K × V_F0`, Lax--Milgram on the face block constructs `Z_{F,0}`, `Z_{F,0}^†`, `a_K`, and `T_K`, establishing energy minimization, `T̂_h = Z_{F,0}^† ∘ T_K`, symmetry, positivity, compactness, and the 3-way `List.TFAE` spectral equivalence.

**Main declarations**

- Algebraic: `sourceSchurMatrix`, `eigenSchurMatrix`, `posDef_sourceSchurMatrix`, `posDef_eigenSchurMatrix`, `fromBlocks_mulVec_eq_iff_sourceSchur`, `fromBlocks_eigenpair_iff_eigenSchur`, `eigenvalue_pos_of_fromBlocks_eigenpair`.
- Variational: `faceBilinForm`, `isCoercive_faceBilinForm`, `faceLift`, `a_hat_faceLift`, `eq_faceLift`, `norm_faceLift_apply_le`, `norm_faceLift_le`, `liftHybrid`, `condensedBilinForm`, `condensedBilinForm_eq_left`, `condensedBilinForm_symm`, `isCoercive_condensedBilinForm`, `condensedBilinForm_self_le`, `condensedBilinForm_self_eq_iff`.
- Solution operator & spectrum: `coupledSolutionOp`, `condensedSolutionOp`, `hatTh_eq_liftHybrid_TK`, `condensedSolutionOp_isSymmetric`, `condensedSolutionOp_isPositive`, `condensedSolutionOp_inner_pos`, `isCompactOperator_condensedSolutionOp`, `hhoEigenpair_tfae`.
- Concrete 1D `k = 0` example: `oneDimStaticBlockMatrix`, `posDef_oneDimStaticBlockMatrix`, `sourceSchurMatrix_oneDimStaticBlockMatrix`, `eigenSchurMatrix_oneDimStaticBlockMatrix`, `oneDimHybridForm`, `hhoEigenpair_tfae_oneDimWitness`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Cockburn, Di Pietro & Ern 2016](https://doi.org/10.1051/m2an/2015051), *Bridging the hybrid high-order and hybridizable discontinuous Galerkin methods*


### Simplicial Submesh Refinements, Discrete Divergence, and Submesh Gradient Reconstruction

`PaperLib.NumericalAnalysis.HybridHighOrder.SubmeshGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/HybridHighOrder/SubmeshGradient.lean) · 46 public theorems · 10 definitions · 809 lines

Foundations for Hybrid High-Order (HHO) mixed and submesh-stabilized discretizations on polytopal meshes under standard Lean axioms:

- **Simplicial submesh refinements**: `HybridHighOrder.SimplicialSubmesh` partitioning each polytopal cell `K` into subcells `S.subCells K` with interior subfaces `S.interiorSubFaces K` and boundary subfaces `S.boundarySubFaces F`, shape/submesh regularity `SimplicialSubmesh.IsSubmeshRegular`, the uniform 1D midpoint bisection refinement `bisectUniformIntervalSubmesh`, and the non-regular witness `unbalancedIntervalSubmesh`.
- **Interior subface jump calculus**: `subFaceJump` and `subFaceAvg`, algebraic linearity, vanishing on parent-cell-valued functions (`subFaceJump_const_parent`), and discrete flux and jump-average pairing identities (`sum_subFaceJump_pairing`, `sum_subFaceJump_avg_pairing`).
- **Abstract HHO discrete divergence**: `IsHHODivOp` characterizing `D_T^k` via cell-face integration by parts (Di Pietro–Ern 2015), uniqueness (`IsHHODivOp.unique`), discrete integration by parts (`IsHHODivOp.ibp`), and commuting diagram `D_T^k (π_V v, π_F v) = π_Q (div v)` (`IsHHODivOp.commutes_with_interp`).
- **Abstract submesh gradient reconstruction**: `IsSubmeshGradRecon` characterizing `G_{𝔗_T}^l`, equivalence with the interior subface jump-divergence identity (`IsSubmeshGradRecon.eq_jump_div_form`), orthogonal projection consistency `π_T (G_sub v̂) = G_T v̂` (`IsSubmeshGradRecon.proj_eq_cellGradRecon`), local discrete $H^1$ boundedness (`IsSubmeshGradRecon.norm_le`), and optimal $O(h_K^k)$ interpolation consistency (`IsSubmeshGradRecon.interp_error_le`).

**Main declarations**

- Submesh refinement: `HybridHighOrder.SimplicialSubmesh`, `HybridHighOrder.SimplicialSubmesh.disjoint_subCells`, `HybridHighOrder.SimplicialSubmesh.biUnion_subCells`, `HybridHighOrder.SimplicialSubmesh.subCellDiam_le_meshSize`, `HybridHighOrder.SimplicialSubmesh.IsSubmeshRegular`, `HybridHighOrder.bisectUniformIntervalSubmesh`, `HybridHighOrder.isSubmeshRegular_bisectUniformIntervalSubmesh`, `HybridHighOrder.unbalancedIntervalSubmesh`, `HybridHighOrder.not_isSubmeshRegular_unbalancedIntervalSubmesh`.
- Interior subface jumps: `HybridHighOrder.subFaceJump`, `HybridHighOrder.subFaceAvg`, `HybridHighOrder.subFaceJump_const_parent`, `HybridHighOrder.sum_subFaceJump_pairing`, `HybridHighOrder.sum_subFaceJump_avg_pairing`.
- HHO discrete divergence: `HybridHighOrder.IsHHODivOp`, `HybridHighOrder.IsHHODivOp.ibp`, `HybridHighOrder.IsHHODivOp.unique`, `HybridHighOrder.IsHHODivOp.commutes_with_interp`.
- Submesh gradient reconstruction: `HybridHighOrder.IsSubmeshGradRecon`, `HybridHighOrder.IsSubmeshGradRecon.unique`, `HybridHighOrder.IsSubmeshGradRecon.eq_jump_div_form`, `HybridHighOrder.IsSubmeshGradRecon.proj_eq_cellGradRecon`, `HybridHighOrder.localH1NormSq`, `HybridHighOrder.localH1Norm`, `HybridHighOrder.IsSubmeshGradRecon.norm_le`, `HybridHighOrder.IsSubmeshGradRecon.apply_interp_eq_proj_grad`, `HybridHighOrder.IsSubmeshGradRecon.interp_error_le`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Di Pietro, Ern & Lemaire 2014](https://doi.org/10.1515/cmam-2014-0018), *An Arbitrary-Order and Compact-Stencil Discretization of Diffusion on General Meshes Based on Local Reconstruction Operators*


