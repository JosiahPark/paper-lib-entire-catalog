# Finite Volume — ActiveFlux – UltraBee

Area `PaperLib.NumericalAnalysis.FiniteVolume` of DeepMind's PaperLib: 81 modules, 3,697 public theorems, 662 definitions. This file is part 1 of 2 (71 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActiveFlux/GaussLobattoInterp` | 119 | Symmetric Gauss–Lobatto–Legendre Interpolation and Biased Interface Derivatives |
| `BarotropicLaxFriedrichs` | 27 | Scalar Lax–Friedrichs Difference Schemes and Barotropic CFL Stability |
| `BarycentricBox` | 49 | Planar Barycentric Dual-Box Geometry and Cellwise Finite-Volume Flux Identities |
| `CartesianGrid` | 66 | Two-Dimensional Uniform Cartesian Finite-Volume Grids and Conservation |
| `CentralUpwind` | 87 | Generalized Minmod Reconstruction, Characteristic Limiting, and Central-Upwind Fluxes |
| `Compactness1D` | 1 | 1D Space-Time BV Sequential Compactness for Conservative Finite-Volume Schemes |
| `CrandallTartarFlux` | 8 | Crandall–Tartar Numerical Entropy Flux and Monotone Three-Point Schemes |
| `DerivativeWeno` | 41 | Arbitrary-Order Central WENO Derivative Reconstruction and Cell-Average Primitives |
| `DiscreteVelocityLattice` | 39 | Discrete Velocity Lattices and BGK Quadrature |
| `DualTimeStepping` | 43 | Local Dual Time Stepping for Flux-Bounded Finite-Volume Schemes |
| `ENOSignPreserving` | 40 | Cell-Average ENO Reconstruction and Sign-Preserving Interface Jumps |
| `EntropyResidual1D` | 2 | Discrete-to-Continuous Entropy Residual Inequality for 1D Finite-Volume Schemes |
| `Euler1DRoe` | 57 | One-Dimensional Ideal-Gas Compressible Euler Equations and Roe's Riemann Solver |
| `FluxCorrectedTransport` | 45 | Zalesak Multidimensional Flux-Corrected Transport |
| `GeneralizedMinmod` | 37 | $\ell^\infty$ Regularity of Generalized Minmod and Synchronized Divergence-Free Slope Scaling |
| `GodunovFlux` | 47 | Godunov's Exact Riemann Numerical Flux and CFL / TVD Finite-Volume Stability |
| `GridReconstruction` | 22 | 1D Finite-Volume Grid Reconstruction, BV Control, and Time-Lipschitz Bounds |
| `HybridMimetic/Compactness` | 9 | Discrete Rellich Compactness for HMM Schemes on General Polytopal Meshes |
| `HybridMimetic/DiscreteSobolev` | 65 | Discrete Sobolev Norms, Mollification BV Engine, and Mesh-Uniform Inequalities |
| `HybridMimetic/Estimates` | 15 | Gradient Stability, Diffusive Coercivity, and Discrete Poincaré Inequalities |
| `HybridMimetic/Gradient` | 75 | Consistent and Stabilized HMM Discrete Gradients |
| `HybridMimetic/Mesh` | 115 | Polytopal Meshes with Face Barycenters, Half-Diamonds, and Gauss--Green |
| `IntervalMesh1D` | 60 | One-Dimensional Finite-Volume Interval Meshes and Staggered Dual Half-Cells |
| `Isoparametric/ConstrainedLeastSquares` | 48 | Constrained Linear Least Squares and Cell-Average Polynomial Reconstruction |
| `Isoparametric/LagrangeEdge` | 94 | Equidistant Isoparametric Lagrange Edges and Segment Chains |
| `Isoparametric/PositivityLimiter` | 70 | Zhang–Shu Positivity-Preserving Limiter and Conservative Partition Remapping |
| `KineticFlux` | 104 | Kinetic Flux Splitting, Hydrostatic Reconstruction, and Finite-Volume Stability |
| `LatticeBoltzmann/D2Q5Wave` | 54 | D2Q5 Lattice Boltzmann Model for the Two-Dimensional Discrete Wave Equation |
| `LatticeBoltzmann/Equilibrium` | 85 | LBM and LKS Equilibria, Spatial Operators, and Macroscopic Moment Identities |
| `LatticeBoltzmann/Stencil` | 29 | Isotropic Lattice Velocity Stencils and Canonical Models |
| `LaxFriedrichs` | 83 | Uniform Finite-Volume Grids, Lax–Friedrichs Fluxes, and Derivative Selectors |
| `LaxFriedrichsConvergence` | 2 | Uniqueness of Subsequential Limits for the 1D Global Lax–Friedrichs Scheme |
| `MayBergerStep` | 32 | Flux-Bounded Explicit-Implicit Upwind Advection Solver |
| `MayBergerTVD` | 12 | Monotonicity and Total-Variation Stability of Flux-Bounded Advection |
| `MomentReconstruction` | 60 | Constrained k-Exact Polynomial Reconstruction on Unstructured Meshes |
| `MonotoneConvergence` | 1 | Crandall–Majda Convergence of Monotone Finite-Volume Schemes |
| `MusclTVD` | 31 | Van Leer's MC Slope Limiter and Jin–Xin MUSCL TVD Theory |
| `NonuniformGrid` | 58 | Nonuniform Finite-Volume Grids, Moving Cells, and Flux Bounding |
| `ParabolicRecon` | 161 | Third-Order Parabolic Reconstruction, Desingularization, and Entropy-Fix Splitting |
| `PathConservative` | 80 | Path-Conservative Central-Upwind Schemes, Exact Nonconservative Quadrature, and Invariance |
| `PathConservative/Defs` | 31 | Dal Maso–LeFloch–Murat Path Families and Nonconservative Products |
| `PathConservative/Fluctuations` | 43 | Path-Conservative Fluctuations, Toumi–Roe Linearizations, and Rusanov Schemes |
| `PolytopalDiscretization` | 7 | Polytopal Space-Time Discretization Error Bounds |
| `PolytopalLaxWendroff` | 4 | Shi–Shu Polytopal Lax–Wendroff Weak Convergence Theorem |
| `PolytopalOscillation` | 13 | Cell-Average Oscillation and Polytopal Finite-Volume Helpers |
| `RiemannSolver` | 52 | HLL / HLLC Approximate Riemann Solvers and Godunov's Order-Barrier Theorem |
| `RoeSolver` | 41 | Roe Matrices, Roe Numerical Fluxes, and Harten–Hyman Entropy Fixes |
| `ScalarRiemannEntropy` | 70 | Scalar Riemann-Fan Invariant Domains and Entropy Inequalities for 3-Point Monotone Schemes |
| `SimplicialDual/SimplexGeometry` | 85 | Directed-Area Vectors, Signed Volumes, and Median-Dual Faces of 2D/3D Simplices |
| `SimplicialDual/TetrahedralMesh` | 36 | Conforming Tetrahedral Meshes, Face-Only Lumped Normals, and Exact Affine-Flux Closure |
| `SimplicialDual/TriangularMesh` | 39 | Conforming Two-Dimensional Triangular Meshes, Face-Only Metrics, and Affine-Flux Exactness |
| `SlopeLimiter` | 101 | Minmod Slope Limiters, Vertical Layer Partitions, and Galerkin Projections |
| `SpaceTimeSimpson` | 25 | Unsplit 2D Periodic Cartesian Conservation and Space-Time Simpson Flux Quadrature |
| `StateRedistribution` | 53 | Weighted State Redistribution for Cut-Cell Finite Volumes |
| `SystemDiscretization` | 2 | Polytopal Spatial Discretization Bounds for Conservation-Law Systems |
| `SystemLaxWendroff` | 3 | Polytopal Lax–Wendroff Weak Convergence for Hyperbolic Conservation-Law Systems |
| `SystemWeakConservation` | 21 | Systems of Hyperbolic Conservation Laws and Polytopal Convergence |
| `TENO` | 92 | Jiang–Shu Power-Weighted WENO, Targeted ENO Selection, and Multidimensional Smoothness Indicators |
| `TPFA/CartesianGrid` | 18 | Non-Uniform Cartesian Grid Realization of Admissible TPFA Meshes |
| `TPFA/DiamondGradient` | 82 | TPFA Diamond-Cell Discrete Gradient and Droniou--Eymard Rank-1 Reconstruction |
| `TPFA/DiamondWeakLimit` | 5 | TPFA Discrete-to-Continuous IBP Defect and Weak $L^2 \to H^1$ / $V$ Identification |
| `TPFA/DiscretePoincare` | 2 | Mesh-Uniform Discrete Poincaré Inequalities on Admissible TPFA Meshes |
| `TPFA/DiscretePoincareBase` | 3 | Ray-Exit and Convex Poincaré--Wirtinger Inequalities on Admissible TPFA Meshes |
| `TPFA/DiscreteSobolev` | 46 | Discrete Sobolev Spaces, Lipschitz Projections, and Discrete Poincaré Coercivity |
| `TPFA/DiscreteTranslation` | 6 | Spatial Translation Equicontinuity on Admissible TPFA Meshes |
| `TPFA/Mesh` | 73 | Admissible TPFA Polyhedral Finite-Volume Mesh |
| `TPFA/MeshCalculus` | 14 | Cellwise Gauss--Green, Subdomain Adaptation, and Discrete Summation by Parts |
| `TPFA/Upwind` | 54 | Symmetric Two-Point Upwind Mobility, Flux Calculus, and Conductance Networks |
| `TadmorEntropyFlux` | 72 | Tadmor Numerical Entropy Flux, Cell Entropy Dissipation, and LeFloch–Mercier–Rohde Combinations |
| `ThreeArgMinmod` | 38 | Three-Argument Minmod Extensions, Generalized MUSCL Bounds, and Finite-Cell Conservation |
| `UltraBee` | 40 | The Ultra-Bee Anti-Dissipative Finite-Volume Scheme |

### Symmetric Gauss–Lobatto–Legendre Interpolation and Biased Interface Derivatives

`PaperLib.NumericalAnalysis.FiniteVolume.ActiveFlux.GaussLobattoInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/ActiveFlux/GaussLobattoInterp.lean) · 119 public theorems · 18 definitions · 1,478 lines

Flags: 3 formalization caveats

Symmetric reference Gauss–Lobatto–Legendre (GLL) nodes, weights, Lagrange shape functions, and module-valued nodal reconstructions on $[-1/2, 1/2]$ and uniform finite-volume cells $K_j = [x_{j-1/2}, x_{j+1/2}]$, together with arbitrary-order left- and right-biased interface derivative operators at $x_{j+1/2}$ and closed-form specializations for degrees $r = 2, 3, 4$.

**Main declarations**

- `PaperLib.NumericalAnalysis.ActiveFlux.symmGLLNode`, `PaperLib.NumericalAnalysis.ActiveFlux.symmGLLWeight`, `PaperLib.NumericalAnalysis.ActiveFlux.cellGLLNode`, `PaperLib.NumericalAnalysis.ActiveFlux.cellGLLWeight`, `PaperLib.NumericalAnalysis.ActiveFlux.cellGLLQuad`: symmetric GLL nodes in $[-1/2, 1/2]$, unit-sum positive weights, affine physical-cell GLL nodes and weights on $K_j$, and module-valued cell quadrature exact for polynomials of degree at most $2r - 1$ (`1 ≤ r`).
- `PaperLib.NumericalAnalysis.ActiveFlux.symmGLLBasis`, `PaperLib.NumericalAnalysis.ActiveFlux.symmGLLReconstruct`, `PaperLib.NumericalAnalysis.ActiveFlux.cellGLLReconstruct`: symmetric GLL Lagrange basis polynomials and module-valued reference and physical-cell nodal reconstructions with nodal interpolation, constant reproduction, and degree-$r$ polynomial reproduction.
- `PaperLib.NumericalAnalysis.ActiveFlux.leftBiasedGLLDiff`, `PaperLib.NumericalAnalysis.ActiveFlux.rightBiasedGLLDiff`: arbitrary-order left- and right-biased GLL finite-difference derivative operators at interface $x_{j+1/2}$, with linearity, reflection duality, exact vanishing on constants, degree-$r$ polynomial derivative exactness, and quantitative $O(\Delta x^r)$ consistency bounds for $C^{r+1}$ functions on $K_j$ and $K_{j+1}$.
- `PaperLib.NumericalAnalysis.ActiveFlux.gllLagrange3`, `PaperLib.NumericalAnalysis.ActiveFlux.gllLagrange4`, `PaperLib.NumericalAnalysis.ActiveFlux.gllLagrange5`, `PaperLib.NumericalAnalysis.ActiveFlux.gllDiff4Coeff1`, `PaperLib.NumericalAnalysis.ActiveFlux.gllDiff4Coeff2`, `PaperLib.NumericalAnalysis.ActiveFlux.gllDiff5Coeff3`, `PaperLib.NumericalAnalysis.ActiveFlux.gllDiff5Coeff4`: explicit GLL nodes, Lagrange basis polynomials, and one-sided interface derivative stencils for $r = 2, 3, 4$.

**Sources**: [Golub & Meurant 2009](https://doi.org/10.1515/9781400833887), *Matrices, Moments and Quadrature with Applications*; [Fornberg 1996](https://doi.org/10.1017/cbo9780511626357), *A Practical Guide to Pseudospectral Methods*; [Gautschi 2004](https://doi.org/10.1093/oso/9780198506720.001.0001), *Orthogonal Polynomials*; [Barsukow, Hohm, Klingenberg & Roe 2019](https://doi.org/10.1007/s10915-019-01031-z), *The Active Flux Scheme on Cartesian Grids and Its Low Mach Number Limit*; [Roe 2017](https://doi.org/10.1007/s10915-017-0555-z), *Is Discontinuous Reconstruction Really a Good Idea?*; [Eymann & Roe 2011](https://doi.org/10.2514/6.2011-382), *Active Flux Schemes*; [Helzel, Kerkmann & Scandurra 2019](https://doi.org/10.1007/s10915-019-00988-1), *A New ADER Method Inspired by the Active Flux Method*; [Abgrall 2022](https://doi.org/10.1007/s42967-021-00175-w), *A Combination of Residual Distribution and the Active Flux Formulations or a New Class of Schemes That Can Combine Several Writings of the Same Hyperbolic Problem: Application to the 1D Euler Equations*; [Gautschi 1996](https://doi.org/10.1017/s0962492900002622), *Orthogonal polynomials: applications and computation*


### Scalar Lax–Friedrichs Difference Schemes and Barotropic CFL Stability

`PaperLib.NumericalAnalysis.FiniteVolume.BarotropicLaxFriedrichs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/BarotropicLaxFriedrichs.lean) · 27 public theorems · 5 definitions · 468 lines

Flags: 4 formalization caveats

This module analyzes the three-point conservative Lax–Friedrichs finite-volume difference scheme on the integer lattice $\mathbb{Z}$, proving monotonicity, invariant-interval preservation, periodic $\ell^1$-contraction via Crandall–Tartar decomposition, steady-state flux consistency, and an exact characterization of barotropic stencil CFL stability under standard Lean axioms.

**Main declarations**

- **Three-point Lax–Friedrichs stencil and discrete conservation**: `lfStencilLeft`, `lfStencilCenter`, `lfStencilRight`, `lfStencil_sum_eq_one`, `scalarLaxFriedrichsUpdate`, `scalarLaxFriedrichsUpdate_affine_eq_stencil`, `scalarLaxFriedrichsUpdate_eq_convex_split`, `scalarLaxFriedrichsUpdate_mono`, `scalarLaxFriedrichsUpdate_mem_Icc`, `scalarLaxFriedrichsUpdate_l1_contraction_periodic`, and `scalarLaxFriedrichsUpdate_l1_contraction_periodic_Ico`.
- **Barotropic stencil CFL stability and steady-state consistency**: `IsBarotropicLFStencilStable`, `barotropicLaxFriedrichs_cflStability_iff`, `satisfiesCFLCondition_barotropicWaveSpeedBound_iff`, `satisfiesCFLCondition_cflTimeStep_barotropic`, `scalarLaxFriedrichsUpdate_steadyResidual`, `mem_solutionSet_steadyMomentumFluxResidual_iff_const_scalarLaxFriedrichsUpdate`, `barotropicCFL_stability_example`, and `barotropicCFL_violation_example`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural properties for scalar conservative Lax-Friedrichs finite-volume updates, discrete l1 contraction, and barotropic CFL stencil stability. (15 declarations; LeVeque 1992; Tadmor 1984; Crandall & Tartar 1980)
- *theorem, close match* — Proved theorems and structural properties for scalar conservative Lax-Friedrichs finite-volume updates, discrete l1 contraction, and barotropic CFL stencil stability. (12 declarations; LeVeque 1992; Tadmor 1984; Crandall & Tartar 1980)

**Sources**: [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Tadmor 1984](https://doi.org/10.1090/s0025-5718-1984-0758188-8), *The Large-Time Behavior of the Scalar, Genuinely Nonlinear Lax-Friedrichs Scheme*; [Crandall & Tartar 1980](https://doi.org/10.1090/s0002-9939-1980-0553381-x), *Some Relations Between Nonexpansive and Order Preserving Mappings*


### Planar Barycentric Dual-Box Geometry and Cellwise Finite-Volume Flux Identities

`PaperLib.NumericalAnalysis.FiniteVolume.BarycentricBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/BarycentricBox.lean) · 49 public theorems · 11 definitions · 589 lines

This module develops the classical Bank–Rose (1987) and Hackbusch (1989) barycentric dual-box geometry and cellwise flux identities on an arbitrary nondegenerate planar triangle `T : Affine.Triangle ℝ (EuclideanSpace ℝ (Fin 2))`:

1. **Simplex interior equivalence and area**: `closedSimplex_eq_closedInterior` identifies `σ.closedSimplex` with `σ.closedInterior` on every nondegenerate Euclidean `d`-simplex `σ`, yielding `volume_real_closedInterior_eq_triArea` on planar triangles.
2. **Barycentric dual-box segments and outward unit normals**: for each corner `i : Fin 3`, the two-segment dual-box boundary inside `T` connects the adjacent edge midpoints `dualSegStart T i` and `dualSegEnd T i` through `FiniteElement.simplexBarycenter T` with nonzero segment vectors `dualSeg1Vec T i`, `dualSeg2Vec T i`, affine parameterizations `dualSeg1Param T i`, `dualSeg2Param T i`, and orientation-invariant outward unit normals `dualSeg1Normal T i`, `dualSeg2Normal T i` pointing strictly away from `T.points i`. Their length-weighted normal sum satisfies `dualSeg_normal_sum_eq_neg_triArea_smul_affineGrad`.
3. **Dual-box cell flux and Hackbusch's cellwise identity**: the parameterized line-integral flux `dualBoxCellFluxField T i F` evaluates on constant fields `w` to `-FiniteElement.triArea T * ⟪w, ∇λ_i⟫_ℝ`, yielding Hackbusch's cellwise equivalence `setIntegral_inner_barycentricGrad_eq_neg_dualBoxCellFlux`, its anisotropic permeability corollary `setIntegral_permeability_affineGrad_eq_neg_dualBoxCellFlux`, and local flux conservation `sum_dualBoxCellFluxField_const_eq_zero`.
4. **Exact half-edge line integrals and reference-triangle witness**: `halfEdgeIntegralLeft` and `halfEdgeIntegralRight` evaluate exact linear edge-flux contributions `(3/8, 1/8)` and `(1/8, 3/8)` summing to the trapezoidal rule, followed by an explicit nondegenerate evaluation on `FiniteElement.refTriangle2D`.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.closedSimplex_eq_closedInterior`, `NumericalAnalysis.FiniteVolume.volume_real_closedInterior_eq_triArea`.
- `NumericalAnalysis.FiniteVolume.dualSegStart`, `NumericalAnalysis.FiniteVolume.dualSegEnd`, `NumericalAnalysis.FiniteVolume.dualSegStart_eq_midpoint`, `NumericalAnalysis.FiniteVolume.dualSegEnd_eq_midpoint`, `NumericalAnalysis.FiniteVolume.dualSegEnd_sub_dualSegStart`.
- `NumericalAnalysis.FiniteVolume.dualSeg1Vec`, `NumericalAnalysis.FiniteVolume.dualSeg2Vec`, `NumericalAnalysis.FiniteVolume.dualSeg1Vec_ne_zero`, `NumericalAnalysis.FiniteVolume.dualSeg2Vec_ne_zero`, `NumericalAnalysis.FiniteVolume.dualSeg1Param`, `NumericalAnalysis.FiniteVolume.dualSeg2Param`, `NumericalAnalysis.FiniteVolume.dualSeg1Normal`, `NumericalAnalysis.FiniteVolume.dualSeg2Normal`, `NumericalAnalysis.FiniteVolume.norm_dualSeg1Normal`, `NumericalAnalysis.FiniteVolume.norm_dualSeg2Normal`, `NumericalAnalysis.FiniteVolume.inner_dualSeg1Normal_vec`, `NumericalAnalysis.FiniteVolume.inner_dualSeg2Normal_vec`, `NumericalAnalysis.FiniteVolume.inner_dualSeg1Normal_vertex_sub_neg`, `NumericalAnalysis.FiniteVolume.inner_dualSeg2Normal_vertex_sub_neg`, `NumericalAnalysis.FiniteVolume.dualSeg_normal_sum_eq_neg_triArea_smul_affineGrad`.
- `NumericalAnalysis.FiniteVolume.dualBoxCellFluxField`, `NumericalAnalysis.FiniteVolume.dualBoxCellFluxField_const`, `NumericalAnalysis.FiniteVolume.dualBoxCellFluxField_const_add`, `NumericalAnalysis.FiniteVolume.dualBoxCellFluxField_const_smul`, `NumericalAnalysis.FiniteVolume.setIntegral_inner_barycentricGrad_eq_neg_dualBoxCellFlux`, `NumericalAnalysis.FiniteVolume.setIntegral_permeability_affineGrad_eq_neg_dualBoxCellFlux`, `NumericalAnalysis.FiniteVolume.sum_dualBoxCellFluxField_const_eq_zero`.
- `NumericalAnalysis.FiniteVolume.halfEdgeIntegralLeft`, `NumericalAnalysis.FiniteVolume.halfEdgeIntegralRight`, `NumericalAnalysis.FiniteVolume.halfEdgeIntegralLeft_eq`, `NumericalAnalysis.FiniteVolume.halfEdgeIntegralRight_eq`, `NumericalAnalysis.FiniteVolume.halfEdgeIntegralLeft_add_right`, `NumericalAnalysis.FiniteVolume.dualBoxCellFluxField_refTriangle2D_witness`.

**Literature-linked results**

- *theorem, exact match* — Exact cellwise Green-Gauss flux identities and conservation for planar barycentric box schemes. (7 declarations; Bank & Rose 1987; Hackbusch 1989; Eymard, Gallouët & Herbin 2000)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Bank & Rose 1987](https://doi.org/10.1137/0724050), *Some Error Estimates for the Box Method*; [Hackbusch 1989](https://doi.org/10.1007/bf02241218), *On first and second order box schemes*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*


### Two-Dimensional Uniform Cartesian Finite-Volume Grids and Conservation

`PaperLib.NumericalAnalysis.FiniteVolume.CartesianGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/CartesianGrid.lean) · 66 public theorems · 8 definitions · 684 lines

Flags: 1 formalization caveat

Reusable 2D Cartesian finite-volume infrastructure built directly on `PaperLib.NumericalAnalysis.FiniteVolume.LaxFriedrichs`, `ℝ`, `ℤ`, and real vector spaces. All definitions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **2D uniform cell geometry on `ℤ × ℤ`**: cell centers `cellCenter2D`, half-open rectangular cells `cellRect2D`, membership predicate `IsCellIndex2D`, explicit floor selector `cellIndex2D`, partition existence and uniqueness, and positive, boundary, and negative witnesses.
2. **2D exact cell averages over normed real vector spaces**: iterated Bochner interval average `cellAverage2DInt`, reduction to iterated 1D `cellAverageInt`, scaling and additivity, constant exactness, and centered affine/bilinear exactness (`cellAverage2DInt_bilinear_centered`).
3. **2D conservative flux divergence, update, and exact telescoping**: `conservativeDiv2D` and `conservativeUpdate2D` over real modules (`F j k` across `(j + 1/2, k)`, `G j k` across `(j, k + 1/2)`), axis-transpose symmetries, 1D reductions (`G = 0` and `F = 0`), nested and product `Finset.Icc` telescoping, and matching-boundary discrete mass conservation.
4. **2D split CFL stability condition**: `SatisfiesCFL2D`, projections, directional and total Courant bounds, 1D reduction (`bMax = 0`), and positive and negative sharpness witnesses.

**Main definitions**

- `NumericalAnalysis.FiniteVolume.cellCenter2D`: 2D uniform cell center $(x_j, y_k)$.
- `NumericalAnalysis.FiniteVolume.cellRect2D`: half-open Cartesian cell $[x_{j - 1/2}, x_{j + 1/2}) \times [y_{k - 1/2}, y_{k + 1/2})$.
- `NumericalAnalysis.FiniteVolume.IsCellIndex2D`: predicate testing whether $p \in \mathbb{R}^2$ lies in cell $(j, k)$.
- `NumericalAnalysis.FiniteVolume.cellIndex2D`: explicit floor-based 2D cell index selector.
- `NumericalAnalysis.FiniteVolume.cellAverage2DInt`: exact iterated Bochner cell average on cell $(j, k)$.
- `NumericalAnalysis.FiniteVolume.conservativeDiv2D`: discrete 2D conservative flux divergence.
- `NumericalAnalysis.FiniteVolume.conservativeUpdate2D`: explicit forward-Euler 2D conservative finite-volume update.
- `NumericalAnalysis.FiniteVolume.SatisfiesCFL2D`: standard 2D split Courant–Friedrichs–Lewy (CFL) stability condition.

**Main results**

- **2D grid geometry and partition**: `NumericalAnalysis.FiniteVolume.mem_cellRect2D_iff`, `NumericalAnalysis.FiniteVolume.cellCenter2D_mem_cellRect2D`, `NumericalAnalysis.FiniteVolume.isCellIndex2D_iff_mem_cellRect2D`, `NumericalAnalysis.FiniteVolume.isCellIndex2D_cellIndex2D`, `NumericalAnalysis.FiniteVolume.eq_cellIndex2D_of_isCellIndex2D`, `NumericalAnalysis.FiniteVolume.isCellIndex2D_iff_eq_cellIndex2D`, `NumericalAnalysis.FiniteVolume.isCellIndex2D_cellCenter2D`, `NumericalAnalysis.FiniteVolume.cellIndex2D_cellCenter2D`, `NumericalAnalysis.FiniteVolume.isCellIndex2D_one_one_zero`, `NumericalAnalysis.FiniteVolume.not_isCellIndex2D_rightEdge`, `NumericalAnalysis.FiniteVolume.not_isCellIndex2D_topEdge`, `NumericalAnalysis.FiniteVolume.not_isCellIndex2D_one_one_one_zero`.
- **2D cell-average calculus**: `NumericalAnalysis.FiniteVolume.cellAverage2DInt_eq_iterated`, `NumericalAnalysis.FiniteVolume.dx_mul_dy_smul_cellAverage2DInt`, `NumericalAnalysis.FiniteVolume.cellAverage2DInt_const`, `NumericalAnalysis.FiniteVolume.cellAverage2DInt_smul`, `NumericalAnalysis.FiniteVolume.cellAverage2DInt_add`, `NumericalAnalysis.FiniteVolume.cellAverage2DInt_bilinear_centered`.
- **2D conservative updates and telescoping**: `NumericalAnalysis.FiniteVolume.conservativeUpdate2D_eq_sub`, `NumericalAnalysis.FiniteVolume.conservativeDiv2D_const`, `NumericalAnalysis.FiniteVolume.conservativeUpdate2D_const`, `NumericalAnalysis.FiniteVolume.conservativeUpdate2D_const_flux`, `NumericalAnalysis.FiniteVolume.conservativeDiv2D_swap`, `NumericalAnalysis.FiniteVolume.conservativeUpdate2D_swap`, `NumericalAnalysis.FiniteVolume.conservativeDiv2D_zero_right`, `NumericalAnalysis.FiniteVolume.conservativeUpdate2D_zero_right`, `NumericalAnalysis.FiniteVolume.conservativeUpdate2D_zero_left`, `NumericalAnalysis.FiniteVolume.sum_Icc_conservativeDiv2D`, `NumericalAnalysis.FiniteVolume.sum_Icc_prod_conservativeDiv2D`, `NumericalAnalysis.FiniteVolume.sum_Icc_conservativeUpdate2D`, `NumericalAnalysis.FiniteVolume.sum_Icc_prod_conservativeUpdate2D`, `NumericalAnalysis.FiniteVolume.sum_Icc_conservativeUpdate2D_eq_of_flux_eq`.
- **2D split CFL bounds and witnesses**: `NumericalAnalysis.FiniteVolume.SatisfiesCFL2D.div_mul_le_nu`, `NumericalAnalysis.FiniteVolume.SatisfiesCFL2D.div_mul_le_one`, `NumericalAnalysis.FiniteVolume.SatisfiesCFL2D.div_mul_left_le_nu`, `NumericalAnalysis.FiniteVolume.SatisfiesCFL2D.div_mul_right_le_nu`, `NumericalAnalysis.FiniteVolume.SatisfiesCFL2D.swap`, `NumericalAnalysis.FiniteVolume.SatisfiesCFL2D.mono_nu`, `NumericalAnalysis.FiniteVolume.SatisfiesCFL2D.to_cfl1d`, `NumericalAnalysis.FiniteVolume.satisfiesCFL2D_reduction_1d`, `NumericalAnalysis.FiniteVolume.satisfiesCFL2D_quarter_one_one`, `NumericalAnalysis.FiniteVolume.not_satisfiesCFL2D_exceed_bound`.

**Literature-linked results**

- *theorem, exact match* — Partition uniqueness, telescoping discrete 2D conservation, and CFL reduction properties on uniform Cartesian meshes. (8 declarations; LeVeque 2002; Godlewski & Raviart 1996)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*


### Generalized Minmod Reconstruction, Characteristic Limiting, and Central-Upwind Fluxes

`PaperLib.NumericalAnalysis.FiniteVolume.CentralUpwind` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/CentralUpwind.lean) · 87 public theorems · 14 definitions · 828 lines

Reusable high-resolution finite-volume infrastructure directly on `ℝ`, `ℤ → ℝ`, and `Fin m → ℝ` (zero proxy structs):

1. **Three-argument `minmod3` limiter** (`\label{def:gen-minmod-muscl}`): `minmod3 a b c = minmod (minmod a b) c`, piecewise sign-matching characterization (`minmod3_eq_ite`), symmetries (`minmod3_comm_left`, `minmod3_comm_right`), idempotence, zeros, oddness, positive homogeneity, contraction bounds (`abs_minmod3_le`, `abs_minmod3_le_left`, `abs_minmod3_le_mid`, `abs_minmod3_le_right`), sign/one-sided bounds, and concrete witnesses.
2. **Generalized $\theta$-minmod slope and MUSCL reconstruction** (`\label{def:gen-minmod-muscl}`, `\label{thm:gen-minmod-muscl}`): `genMinmodSlope`, `genMinmodInterp`, `genMusclLeftPlus`, `genMusclRightMinus`, reduction at $\theta = 1$ to `minmodSlope` / `musclLeftPlus` / `musclRightMinus`, cell-edge evaluation, exact cell-integral conservation (`intervalIntegral_genMinmodInterp_cell`), constant/affine exactness ($1 \le \theta$), extremum clipping, invariant-interval bounds for $0 \le \theta \le 2$ (`genMusclLeftPlus_mem_Icc`, `genMusclRightMinus_mem_Icc`), nonnegativity preservation, and the sharpness counterexample for $\theta > 2$ (`exists_genMusclRightMinus_gt_max_of_two_lt`).
3. **Componentwise and local-characteristic reconstruction on `Fin m → ℝ`** (`\label{def:char-minmod}`, `\label{thm:char-minmod}`): `piMinmod`, `piGenMinmodSlope`, `piGenMusclLeftPlus`, `piGenMusclRightMinus`, `charMusclLeftPlus`, `charMusclRightMinus`, midpoint conservation (`charMuscl_midpoint_eq`), and exactness on constant and affine vector states (`charMuscl_const`, `charMuscl_affine`).
4. **Kurganov–Lin (2007) central-upwind numerical flux and SSP-RK3 semi-discrete conservation** (`\label{def:cu-flux}`, `\label{thm:cu-flux-properties}`): built-in anti-diffusion `cuAntiDiffusion`, central-upwind flux `cuFlux`, semi-discrete finite-volume right-hand side `cuSemiDiscreteRhs`, HLL decomposition `cuFlux_eq_hllStarFlux_sub`, consistency `cuFlux_self`, sonic-boundary limits (`cuFlux_zero_left`, `cuFlux_zero_right`), exact reflection anti-symmetry (`cuFlux_reverse`), half-jump anti-diffusion bound (`abs_cuAntiDiffusion_le_half`), discrete conservation (`sum_Icc_cuSemiDiscreteRhs`, `sum_Icc_cuSemiDiscreteRhs_eq_zero_of_flux_eq`), and 3-stage SSP-RK3 semi-discrete mass conservation (`shuOsherRK3_cuSemiDiscrete_sum_eq`).

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `minmod3`, `minmod3_def`, `minmod3_eq_ite`, `minmod3_comm_left`, `minmod3_comm_right`, `minmod3_self`, `minmod3_zero_left`, `minmod3_zero_mid`, `minmod3_zero_right`, `minmod3_neg`, `minmod3_mul_of_nonneg`, `minmod3_div_of_pos`, `abs_minmod3_le`, `abs_minmod3_le_left`, `abs_minmod3_le_mid`, `abs_minmod3_le_right`, `minmod3_nonneg_of_nonneg`, `minmod3_nonpos_of_nonpos`, `minmod3_le_left_of_nonneg`, `minmod3_le_right_of_nonneg`, `left_le_minmod3_of_nonpos`, `right_le_minmod3_of_nonpos`, `minmod3_one_two_three`, `minmod3_one_neg_one_two`, `genMinmodSlope`, `genMinmodInterp`, `genMusclLeftPlus`, `genMusclRightMinus`, `dx_mul_genMinmodSlope`, `genMinmodSlope_one_eq_minmodSlope`, `genMusclLeftPlus_one_eq_musclLeftPlus`, `genMusclRightMinus_one_eq_musclRightMinus`, `genMinmodInterp_cellLeftEdge`, `genMinmodInterp_cellRightEdge`, `genMusclLeftPlus_add_genMusclRightMinus_div_two`, `intervalIntegral_genMinmodInterp_cell`, `genMinmodSlope_const`, `genMinmodInterp_const`, `genMusclLeftPlus_const`, `genMusclRightMinus_const`, `genMinmodSlope_affine`, `genMinmodInterp_affine`, `genMusclLeftPlus_affine`, `genMusclRightMinus_affine`, `genMinmodSlope_eq_zero_of_extremum`, `genMusclLeftPlus_eq_of_extremum`, `genMusclRightMinus_eq_of_extremum`, `genMusclLeftPlus_mem_Icc`, `genMusclRightMinus_mem_Icc`, `genMusclLeftPlus_nonneg`, `genMusclRightMinus_nonneg`, `exists_genMusclRightMinus_gt_max_of_two_lt`, `piMinmod`, `piGenMinmodSlope`, `piGenMusclLeftPlus`, `piGenMusclRightMinus`, `charMusclLeftPlus`, `charMusclRightMinus`, `charMuscl_midpoint_eq`, `charMuscl_const`, `charMuscl_affine`, `cuAntiDiffusion`, `cuFlux`, `cuSemiDiscreteRhs`, `cuFlux_eq_hllStarFlux_sub`, `cuFlux_self`, `cuFlux_zero_left`, `cuFlux_zero_right`, `cuFlux_reverse`, `abs_cuAntiDiffusion_le_half`, `sum_Icc_cuSemiDiscreteRhs`, `sum_Icc_cuSemiDiscreteRhs_eq_zero_of_flux_eq`, `shuOsherRK3_cuSemiDiscrete_sum_eq`.

**Literature-linked results**

- *theorem, exact match* — Sign-preserving bounds for generalized minmod reconstruction, consistency and reduced dissipation of central-upwind fluxes, and SSP-RK3 semi-discrete conservation. (10 declarations; Kurganov, Noelle & Petrova 2001; Kurganov & Lin 2007; Gottlieb, Shu & Tadmor 2001)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Hesthaven 2018](https://doi.org/10.1137/1.9781611975109), *Numerical Methods for Conservation Laws*; [Kurganov, Noelle & Petrova 2001](https://doi.org/10.1137/s1064827500373413), *Semidiscrete Central-Upwind Schemes for Hyperbolic Conservation Laws and Hamilton–Jacobi Equations*; [Kurganov & Lin 2007](https://doi.org/10.4208/cicp.2007.v2.p141), *On the Reduction of Numerical Dissipation in Central-Upwind Schemes*; [Nessyahu & Tadmor 1990](https://doi.org/10.1016/0021-9991(90)90260-8), *Non-oscillatory central differencing for hyperbolic conservation laws*; [Kurganov & Tadmor 2000](https://doi.org/10.1006/jcph.2000.6459), *New High-Resolution Central Schemes for Nonlinear Conservation Laws and Convection–Diffusion Equations*; [Gottlieb, Shu & Tadmor 2001](https://doi.org/10.1137/s003614450036757x), *Strong Stability-Preserving High-Order Time Discretization Methods*


### 1D Space-Time BV Sequential Compactness for Conservative Finite-Volume Schemes

`PaperLib.NumericalAnalysis.FiniteVolume.Compactness1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/Compactness1D.lean) · 1 public theorems · 2 definitions · 839 lines

Establishes global 1D space-time BV sequential compactness (`exists_subseq_tendsto_fvTimeSpaceApprox`) directly on canonical `ℝ`, `ℤ → ℝ`, and `ℕ → ℤ → ℝ` carriers via `PaperLib.NumericalAnalysis.FiniteVolume.GridReconstruction`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): under uniform $L^\infty$ bounds, uniform spatial discrete total variation, uniform flux variation, and initial $L^1_{\mathrm{loc}}$ convergence, extracts a strictly increasing subsequence $\varphi : \mathbb{N} \to \mathbb{N}$ whose piecewise-constant reconstructions $U_{\varphi(k)}$ converge in $C([0, \infty); L^1_{\mathrm{loc}}(\mathbb{R}))$ and almost everywhere on $(0, \infty) \times \mathbb{R}$ to a bounded measurable limit matching the initial datum $u_0$.

**Main results**

- `NumericalAnalysis.FiniteVolume.exists_subseq_tendsto_fvTimeSpaceApprox`: global 1D space-time BV sequential compactness for piecewise-constant conservative finite-volume reconstructions.

**Literature-linked results**

- *theorem, exact match* — Global 1D space-time BV sequential compactness extracting an L¹_loc-convergent subsequence of piecewise-constant finite-volume approximations. (1 declaration; Crandall & Majda 1980; Godlewski & Raviart 1996; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Crandall & Majda 1980](https://doi.org/10.1090/s0025-5718-1980-0551288-3), *Monotone Difference Approximations for Scalar Conservation Laws*


### Crandall–Tartar Numerical Entropy Flux and Monotone Three-Point Schemes

`PaperLib.NumericalAnalysis.FiniteVolume.CrandallTartarFlux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/CrandallTartarFlux.lean) · 8 public theorems · 2 definitions · 291 lines

Reusable definitions and discrete entropy inequalities for monotone three-point finite-volume schemes in one spatial dimension on canonical `ℝ` carriers:

1. **Crandall–Tartar numerical entropy flux** (`crandallTartarFlux`): $G_k(a, b) = F(a \vee k, b \vee k) - F(a \wedge k, b \wedge k)$, consistency with the Kružkov entropy flux `TauCeti.PDE.kruzkovFlux` (`crandallTartarFlux_diag`), and Lipschitz continuity (`abs_crandallTartarFlux_sub_kruzkovFlux_le`).
2. **Monotone three-point schemes** (`IsMonotoneThreePointOn`): componentwise monotonicity on $[a, b]$, invariant-interval preservation (`IsMonotoneThreePointOn.mem_Icc`), the discrete Crandall–Tartar Kružkov entropy inequality (`discrete_crandall_tartar_entropy_ineq`), and monotonicity of the global Lax–Friedrichs scheme under subcharacteristic and CFL conditions (`laxFriedrichs_isMonotoneThreePointOn`).

**Main declarations**

- `NumericalAnalysis.FiniteVolume.crandallTartarFlux`, `NumericalAnalysis.FiniteVolume.crandallTartarFlux_diag`, `NumericalAnalysis.FiniteVolume.abs_crandallTartarFlux_sub_kruzkovFlux_le`.
- `NumericalAnalysis.FiniteVolume.IsMonotoneThreePointOn`, `NumericalAnalysis.FiniteVolume.isMonotoneThreePointOn_iff`, `NumericalAnalysis.FiniteVolume.IsMonotoneThreePointOn.mono`, `NumericalAnalysis.FiniteVolume.IsMonotoneThreePointOn.mem_Icc`, `NumericalAnalysis.FiniteVolume.discrete_crandall_tartar_entropy_ineq`, `NumericalAnalysis.FiniteVolume.laxFriedrichs_isMonotoneThreePointOn`.

**Literature-linked results**

- *theorem, exact match* — Consistency and Lipschitz continuity of the Crandall–Tartar entropy flux, discrete Kružkov entropy inequality for monotone three-point schemes, and monotonicity of Lax–Friedrichs. (6 declarations; Crandall & Majda 1980; Crandall & Tartar 1980; Lax 1954)

**Sources**: [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Crandall & Majda 1980](https://doi.org/10.1090/s0025-5718-1980-0551288-3), *Monotone Difference Approximations for Scalar Conservation Laws*; [Crandall & Tartar 1980](https://doi.org/10.1090/s0002-9939-1980-0553381-x), *Some Relations Between Nonexpansive and Order Preserving Mappings*; [Kružkov 1970](https://doi.org/10.1070/sm1970v010n02abeh002156), *First order quasilinear equations in several independent variables*; [Lax 1954](https://doi.org/10.1002/cpa.3160070112), *Weak solutions of nonlinear hyperbolic equations and their numerical computation*


### Arbitrary-Order Central WENO Derivative Reconstruction and Cell-Average Primitives

`PaperLib.NumericalAnalysis.FiniteVolume.DerivativeWeno` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/DerivativeWeno.lean) · 41 public theorems · 9 definitions · 1,396 lines

Reusable finite-volume infrastructure for arbitrary-order Central WENO (CWENO) derivative reconstruction, cell-average primitive reconstruction, smoothness indicators, and nonlinear weights on canonical `Polynomial ℝ`, `Fin r → K`, and `MeasureTheory.volume` interval integrals:

1. **Ideal linear weights and substencil geometry** (`cwenoDerivIdealWeight`, `cwenoSubstencilNodes`, `cwenoCentralNodes`): for arbitrary order parameter `r ≥ 1`, the squared-binomial ideal weights $c_k^r = \binom{r-1}{k}^2 / \binom{2r-2}{r-1}$ form a strictly positive partition of unity (`sum_cwenoDerivIdealWeight_eq_one`, `cwenoDerivIdealWeight_pos`, `cwenoDerivIdealWeight_lt_one`). Over any characteristic-zero field `K`, for `r ≥ 2` and nonzero mesh spacing `h ≠ 0`, the ideal weighted combination of first derivatives at `x₀` of the `r` substencil Lagrange interpolants reproduces the derivative of the `(2r - 1)`-node central Lagrange interpolant (`cwenoDeriv_substencil_combination`).
2. **Constructive cell-average polynomials and primitive bridge** (`cwenoInterfaceNodes`, `cwenoCumSum`, `cwenoCellAvgPoly`): builds the degree-`< r` polynomial `p` whose cell averages over `[x_j - h/2, x_j + h/2]` on substencil `k` equal `f j` (`cwenoCellAvgPoly_degree_lt`, `cwenoCellAvgPoly_integral_eq`), as the formal derivative of the `(r + 1)`-node interface interpolant of cumulative sums. Any antiderivative `P` of `p` satisfies the exact primitive-to- interpolant difference identity (`cwenoPrimitive_diff_eq_interpolant`).
3. **1D derivative smoothness indicators and nonlinear weights** (`cwenoDerivSmoothnessIndicator`, `cwenoDerivRawWeight`, `cwenoDerivNonlinearWeight`): nonnegativity (`cwenoDerivSmoothnessIndicator_nonneg`), vanishing on constants (`cwenoDerivSmoothnessIndicator_C`), constant-shift invariance (`cwenoDerivSmoothnessIndicator_add_C`), simplex partition of unity (`cwenoDerivNonlinearWeight_pos`, `cwenoDerivNonlinearWeight_lt_one`, `sum_cwenoDerivNonlinearWeight_eq_one`), smooth recovery (`cwenoDerivNonlinearWeight_eq_ideal_of_const_si`), and relative discontinuity suppression.
4. **Concrete witnesses**: closed-form ideal weights for `r = 2, 3, 4` and a step-discontinuity nonlinear weight suppression witness.

**Main declarations**

- Ideal weights & substencil nodes: `NumericalAnalysis.FiniteVolume.cwenoDerivIdealWeight`, `NumericalAnalysis.FiniteVolume.cwenoSubstencilNodes`, `NumericalAnalysis.FiniteVolume.cwenoCentralNodes`, `NumericalAnalysis.FiniteVolume.sum_cwenoDerivIdealWeight_eq_one`, `NumericalAnalysis.FiniteVolume.cwenoDerivIdealWeight_pos`, `NumericalAnalysis.FiniteVolume.cwenoDerivIdealWeight_lt_one`, `NumericalAnalysis.FiniteVolume.cwenoDeriv_substencil_combination`.
- Cell-average primitives & bridge: `NumericalAnalysis.FiniteVolume.cwenoInterfaceNodes`, `NumericalAnalysis.FiniteVolume.cwenoCumSum`, `NumericalAnalysis.FiniteVolume.cwenoCellAvgPoly`, `NumericalAnalysis.FiniteVolume.cwenoCellAvgPoly_degree_lt`, `NumericalAnalysis.FiniteVolume.cwenoCellAvgPoly_integral_eq`, `NumericalAnalysis.FiniteVolume.cwenoPrimitive_diff_eq_interpolant`.
- Smoothness indicators & nonlinear weights: `NumericalAnalysis.FiniteVolume.cwenoDerivSmoothnessIndicator`, `NumericalAnalysis.FiniteVolume.cwenoDerivRawWeight`, `NumericalAnalysis.FiniteVolume.cwenoDerivNonlinearWeight`, `NumericalAnalysis.FiniteVolume.cwenoDerivSmoothnessIndicator_nonneg`, `NumericalAnalysis.FiniteVolume.cwenoDerivSmoothnessIndicator_C`, `NumericalAnalysis.FiniteVolume.cwenoDerivSmoothnessIndicator_add_C`, `NumericalAnalysis.FiniteVolume.cwenoDerivNonlinearWeight_pos`, `NumericalAnalysis.FiniteVolume.cwenoDerivNonlinearWeight_lt_one`, `NumericalAnalysis.FiniteVolume.sum_cwenoDerivNonlinearWeight_eq_one`, `NumericalAnalysis.FiniteVolume.cwenoDerivNonlinearWeight_eq_ideal_of_const_si`.
- Concrete witnesses: `NumericalAnalysis.FiniteVolume.cwenoDerivIdealWeight_two`, `NumericalAnalysis.FiniteVolume.cwenoDerivIdealWeight_three`, `NumericalAnalysis.FiniteVolume.cwenoDerivIdealWeight_four`, `NumericalAnalysis.FiniteVolume.cwenoDerivNonlinearWeight_step_witness`.

**Literature-linked results**

- *theorem, exact match* — Exact substencil derivative combination, cell-average primitive interpolation bridge, and simplex/consistency properties of CWENO nonlinear weights. (7 declarations; Levy, Puppo & Russo 1999; Jiang & Shu 1996; Shu 2020)

**Sources**: [Hesthaven 2018](https://doi.org/10.1137/1.9781611975109), *Numerical Methods for Conservation Laws*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Levy, Puppo & Russo 1999](https://doi.org/10.1051/m2an:1999152), *Central WENO schemes for hyperbolic systems of conservation laws*; [Levy, Puppo & Russo 2000](https://doi.org/10.1137/s1064827599359461), *Compact Central WENO Schemes for Multidimensional Conservation Laws*; [Jiang & Shu 1996](https://doi.org/10.1006/jcph.1996.0130), *Efficient Implementation of Weighted ENO Schemes*; [Shu 1998](https://doi.org/10.1007/bfb0096355), *Essentially non-oscillatory and weighted essentially non-oscillatory schemes for hyperbolic conservation laws*; [Shu 2020](https://doi.org/10.1017/s0962492920000057), *Essentially non-oscillatory and weighted essentially non-oscillatory schemes*


### Discrete Velocity Lattices and BGK Quadrature

`PaperLib.NumericalAnalysis.FiniteVolume.DiscreteVelocityLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/DiscreteVelocityLattice.lean) · 39 public theorems · 17 definitions · 662 lines

Defines finite isotropic discrete velocity quadrature lattices `DiscreteVelocityLattice d ι` in `EuclideanSpace ℝ (Fin d)` satisfying zeroth- through third-order Gauss–Hermite moment conditions, together with linear advection-diffusion and quadratic Navier–Stokes BGK equilibrium distributions, Bhatnagar–Gross–Krook (BGK) collision-streaming steps, and the standard textbook `D1Q3`, `D2Q9`, and `D3Q15` lattices.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.DiscreteVelocityLattice`: discrete velocity set with rest index, velocities, weights, positive sound speed, and isotropy moment identities up to third order.
- `NumericalAnalysis.FiniteVolume.linearEquilibrium`: linear BGK equilibrium distribution $\omega_i (\varphi + \mathbf{c}_i \cdot \mathbf{u} / c_s^2)$ and its zeroth, first, and second velocity moments.
- `NumericalAnalysis.FiniteVolume.quadVelocityWeight`: quadratic Navier–Stokes velocity weight $s_i(\mathbf{u})$ and its zeroth and first moments.
- `NumericalAnalysis.FiniteVolume.bgkCollisionStep`: single-relaxation-time BGK collision-streaming update with primary and auxiliary source terms.
- `NumericalAnalysis.FiniteVolume.bgkDiffusivity`: transport diffusivity $\delta t (\tau - 1/2) c_s^2$.
- `NumericalAnalysis.FiniteVolume.d1q3`, `d2q9`, `d3q15`: standard one-, two-, and three-dimensional discrete velocity lattices.

**Literature-linked results**

- *theorem, exact match* — Isotropic moment conservation identities for linear and quadratic Maxwellian equilibria and positivity of BGK diffusivity. (8 declarations; Qian, d'Humières & Lallemand 1992; He & Luo 1997; Succi 2001)

**Sources**: [Succi 2001](https://doi.org/10.1093/oso/9780198503989.001.0001), *The Lattice Boltzmann Equation for Fluid Dynamics and Beyond*; [Perthame 2002](https://doi.org/10.1093/oso/9780198509134.001.0001), *Kinetic Formulation of Conservation Laws*; [Qian, d'Humières & Lallemand 1992](https://doi.org/10.1209/0295-5075/17/6/001), *Lattice BGK Models for Navier-Stokes Equation*; [Bhatnagar, Gross & Krook 1954](https://doi.org/10.1103/physrev.94.511), *A Model for Collision Processes in Gases. I. Small Amplitude Processes in Charged and Neutral One-Component Systems*; [He & Luo 1997](https://doi.org/10.1103/physreve.56.6811), *Theory of the lattice Boltzmann method: From the Boltzmann equation to the lattice Boltzmann equation*


### Local Dual Time Stepping for Flux-Bounded Finite-Volume Schemes

`PaperLib.NumericalAnalysis.FiniteVolume.DualTimeStepping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/DualTimeStepping.lean) · 43 public theorems · 9 definitions · 708 lines

Implicit finite-volume residuals, semi-implicit local pseudo-time stepping, two-part flux-bounded conservation restoration on stationary and moving meshes, and unconditional pseudo-time geometric convergence for small-cell upwind advection (A. Jameson, AIAA Paper 91-1596 (1991); S. May and M. J. Berger, *J. Sci. Comput.* 71 (2017), 919–943).

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `implicitFVResidual`, `implicitFVResidual_eq_zero_iff`, `movingImplicitFVResidual`, `movingImplicitFVResidual_eq_zero_iff`, `localDualTimeStep`, `localDualTimeStep_eq_iff_semiImplicit`, `one_add_div_smul_localDualTimeStep_sub`, `localDualTimeStep_eq_self_iff_residual`, `localDualTimeStep_eq_self_iff_nonuniformUpdate`, `movingLocalDualTimeStep`, `one_add_div_smul_movingLocalDualTimeStep_sub`, `movingLocalDualTimeStep_eq_self_iff_residual`, `movingLocalDualTimeStep_eq_self_iff_movingGridUpdate`, `dualTimeNeighborhoodStep`, `movingDualTimeNeighborhoodStep`, `dualTimeFluxBoundedStep`, `movingDualTimeFluxBoundedStep`, `sum_Icc_smul_dualTimeFluxBoundedStep`, `sum_Icc_smul_movingDualTimeFluxBoundedStep`, `dualTimeFluxBoundedStep_eq_of_fixedPoint`, `exists_part1_dualTime_nonconservative`, `advectionDualTimeStep`, `advectionDualTimeStep_iterate_maxError_le_of_cfl`, `advectionDualTimeStep_iterate_weightedError_le_of_nonneg`, `tendsto_advectionDualTimeStep_of_nonneg`, `tendsto_dualTimeNeighborhoodStep_mayBerger`, `one_add_div_inv_lt_of_lt`, `local_damping_factor_lt_smallCell`.

**Literature-linked results**

- *theorem, exact match* — Fixed-point equivalence with implicit updates, exact flux-bounded conservation, and unconditional geometric convergence of local dual time stepping to the May–Berger small-cell solution. (7 declarations; May & Berger 2017)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [May & Berger 2017](https://doi.org/10.1007/s10915-016-0326-2), *An Explicit Implicit Scheme for Cut Cells in Embedded Boundary Meshes*


### Cell-Average ENO Reconstruction and Sign-Preserving Interface Jumps

`PaperLib.NumericalAnalysis.FiniteVolume.ENOSignPreserving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/ENOSignPreserving.lean) · 40 public theorems · 9 definitions · 1,442 lines

This module develops greedy cell-average Essentially Non-Oscillatory (ENO) polynomial reconstruction on uniform one-dimensional grids `ℤ → ℝ` and establishes the Fjordholm--Mishra--Tadmor (2013) sign-preserving property across cell interfaces for orders `k = 1, 2, 3, 4`.

**Main declarations**

- **Iterated forward differences & greedy ENO stencil selection**: `NumericalAnalysis.FiniteVolume.enoIterDiff`, `NumericalAnalysis.FiniteVolume.enoStencilStep`, `NumericalAnalysis.FiniteVolume.enoStencilLoop`, `NumericalAnalysis.FiniteVolume.enoStencilStart`, along with shift-equivariance (`enoIterDiff_shift`, `enoStencilStart_shift`), bounds (`enoStencilStart_le`, `le_enoStencilStart_add`), and adjacent-stencil monotonicity (`enoStencilStart_mono`).
- **Newton-primitive cell-average polynomial & edge values**: `NumericalAnalysis.FiniteVolume.enoPrimPoly`, `NumericalAnalysis.FiniteVolume.enoCellPoly`, `NumericalAnalysis.FiniteVolume.enoReconRight`, `NumericalAnalysis.FiniteVolume.enoReconLeft`, `NumericalAnalysis.FiniteVolume.enoJump`, constant reproduction (`enoReconRight_const`, `enoReconLeft_const`, `enoJump_const`), and exact cell-average conservation (`intervalIntegral_enoCellPoly`).
- **Sign-preserving interface jumps (Fjordholm--Mishra--Tadmor 2013)**: `NumericalAnalysis.FiniteVolume.enoJump_mul_nonneg_one`, `NumericalAnalysis.FiniteVolume.enoJump_mul_nonneg_two`, `NumericalAnalysis.FiniteVolume.enoJump_mul_nonneg_three`, `NumericalAnalysis.FiniteVolume.enoJump_mul_nonneg_four`, and `NumericalAnalysis.FiniteVolume.enoJump_mul_nonneg_of_le_four`, together with jump-ratio upper bounds and non-vacuity / sign-reversal sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Monotonicity of greedy ENO stencils, exact cell-average preservation, and the Fjordholm–Mishra–Tadmor sign-preserving and upper-bound properties of ENO interface jumps through order 4. (8 declarations; Fjordholm, Mishra & Tadmor 2012; Harten, Engquist, Osher & Chakravarthy 1987)

**Sources**: [Hesthaven 2018](https://doi.org/10.1137/1.9781611975109), *Numerical Methods for Conservation Laws*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Harten, Engquist, Osher & Chakravarthy 1987](https://doi.org/10.1016/0021-9991(87)90031-3), *Uniformly high order accurate essentially non-oscillatory schemes, III*; [Shu & Osher 1988](https://doi.org/10.1016/0021-9991(88)90177-5), *Efficient implementation of essentially non-oscillatory shock-capturing schemes*; [Fjordholm, Mishra & Tadmor 2012](https://doi.org/10.1007/s10208-012-9117-9), *ENO Reconstruction and ENO Interpolation Are Stable*; [Shu 1998](https://doi.org/10.1007/bfb0096355), *Essentially non-oscillatory and weighted essentially non-oscillatory schemes for hyperbolic conservation laws*


### Discrete-to-Continuous Entropy Residual Inequality for 1D Finite-Volume Schemes

`PaperLib.NumericalAnalysis.FiniteVolume.EntropyResidual1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/EntropyResidual1D.lean) · 2 public theorems · 0 definitions · 1,298 lines

Establishes the Lax–Wendroff / Crandall–Majda discrete-to-continuous entropy residual inequality: if a sequence of bounded-TV piecewise-constant finite-volume approximations $U_m = \mathrm{fvTimeSpaceApprox}(\Delta t_m, \Delta x_m, u_m)$ satisfies a discrete entropy inequality $$\eta(u_m^{n+1}(j)) \le \eta(u_m^n(j)) - \frac{\Delta t_m}{\Delta x_m}(G_m^n(j) - G_m^n(j-1))$$ for a continuous entropy–entropy-flux pair $(\eta, q)$ with consistent numerical entropy flux $|G_m^n(j) - q(u_m^n(j))| \le L_G |u_m^n(j+1) - u_m^n(j)|$, and converges a.e. on $(0, \infty) \times \mathbb{R}$ to $u \in L^\infty((0, \infty) \times \mathbb{R})$ as $\Delta t_m, \Delta x_m \to 0^+$, then the weak entropy production residual against every nonnegative smooth compactly supported test function on $(0, \infty) \times \mathbb{R}$ is nonnegative.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.test_zero_on_boundary_of_isNonnegSmoothCompactTestOn`: a smooth compactly supported test function on $(0, \infty) \times \mathbb{R}$ vanishes at $t = 0$.
- `NumericalAnalysis.FiniteVolume.entropy_residual_nonneg`: nonnegativity of the weak entropy residual in the mesh refinement limit $\Delta t_m, \Delta x_m \to 0^+$.

**Literature-linked results**

- *theorem, exact match* — Passage from discrete cellwise entropy inequalities with consistent numerical entropy fluxes to nonnegativity of the weak entropy production residual in the mesh refinement limit. (2 declarations; Lax & Wendroff 1960; Crandall & Majda 1980; Kružkov 1970; Lax 1971)

**Sources**: [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Lax & Wendroff 1960](https://doi.org/10.1002/cpa.3160130205), *Systems of conservation laws*; [Crandall & Majda 1980](https://doi.org/10.1090/s0025-5718-1980-0551288-3), *Monotone Difference Approximations for Scalar Conservation Laws*; [Kružkov 1970](https://doi.org/10.1070/sm1970v010n02abeh002156), *First order quasilinear equations in several independent variables*; [Lax 1971](https://doi.org/10.1016/b978-0-12-775850-3.50018-2), *Shock Waves and Entropy*


### One-Dimensional Ideal-Gas Compressible Euler Equations and Roe's Riemann Solver

`PaperLib.NumericalAnalysis.FiniteVolume.Euler1DRoe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/Euler1DRoe.lean) · 57 public theorems · 16 definitions · 838 lines

This module develops the one-dimensional ideal-gas compressible Euler equations ($\gamma > 1$), their canonical embedding into the three-dimensional compressible Euler PDE system (`TauCeti.PDE.CompressibleEuler`), and Roe's (1981) approximate Riemann solver bridged to the general Roe solver framework (`NumericalAnalysis.FiniteVolume.RoeSolver`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `NumericalAnalysis.FiniteVolume.euler1DPressure`, `NumericalAnalysis.FiniteVolume.euler1DPrimToCons`, `NumericalAnalysis.FiniteVolume.euler1DConsToPrim`, `NumericalAnalysis.FiniteVolume.euler1DFlux`, `NumericalAnalysis.FiniteVolume.euler1DIsPhysical`: 1D ideal-gas pressure, primitive/conservative variable transformations, physical flux, and physical admissibility.
- `NumericalAnalysis.FiniteVolume.embed1DTo3D`: canonical embedding of 1D conservative states $(\rho, \rho u, \rho E)$ into 3D states $(\rho, \rho u, 0, 0, \rho E)$.
- `NumericalAnalysis.FiniteVolume.euler1DRoeSpeed`, `NumericalAnalysis.FiniteVolume.euler1DRoeEnthalpy`, `NumericalAnalysis.FiniteVolume.euler1DRoeSoundSpeedSq`, `NumericalAnalysis.FiniteVolume.euler1DRoeSoundSpeed`: Roe square-root-averaged velocity, total specific enthalpy, and acoustic speed.
- `NumericalAnalysis.FiniteVolume.euler1DRoeWaveSpeeds`, `NumericalAnalysis.FiniteVolume.euler1DRoeWaveStrengths`, `NumericalAnalysis.FiniteVolume.euler1DRoeRightEigenvectors`, `NumericalAnalysis.FiniteVolume.euler1DRoeMatrix`, `NumericalAnalysis.FiniteVolume.euler1DRoeDissip`, `NumericalAnalysis.FiniteVolume.euler1DRoeFlux`: Roe characteristic wave speeds, wave strengths, right eigenvectors, Jacobian matrix, numerical dissipation, and numerical flux.

**Main results**

- `NumericalAnalysis.FiniteVolume.pressure_euler1DPrimToCons`, `NumericalAnalysis.FiniteVolume.euler1DPrimToCons_consToPrim`, `NumericalAnalysis.FiniteVolume.euler1DConsToPrim_primToCons`, `NumericalAnalysis.FiniteVolume.isPhysical_euler1DPrimToCons_iff`, `NumericalAnalysis.FiniteVolume.euler1DFlux_primToCons`: mutual-inverse primitive/conservative identities, admissibility equivalence, and primitive flux formula.
- `NumericalAnalysis.FiniteVolume.embed1DTo3D_primToCons`, `NumericalAnalysis.FiniteVolume.embed1DTo3D_consToPrim`, `NumericalAnalysis.FiniteVolume.pressure_embed1DTo3D`, `NumericalAnalysis.FiniteVolume.isPhysical_embed1DTo3D_iff`, `NumericalAnalysis.FiniteVolume.eulerFlux_zero_embed1DTo3D`, `NumericalAnalysis.FiniteVolume.isClassicalEulerSolution_embed1DTo3D`: exact 1D-to-3D compatibility and lifting of smooth 1D classical solutions to 3D classical Euler solutions.
- `NumericalAnalysis.FiniteVolume.euler1DRoeSoundSpeedSq_pos`: strict positivity of the Roe squared sound speed $\tilde{c}^2 > 0$ between arbitrary physically admissible states.
- `NumericalAnalysis.FiniteVolume.sum_euler1DRoeWaveStrengths_smul_rightEigenvector`, `NumericalAnalysis.FiniteVolume.euler1DRoeMatrix_mulVec_sub`, `NumericalAnalysis.FiniteVolume.sum_euler1DRoeWaveStrengths_mul_speed_smul_rightEigenvector`, `NumericalAnalysis.FiniteVolume.isConservativeRoeMatrix_euler1DRoeMatrix`: exact Roe state and Rankine–Hugoniot flux jump decompositions (Property U / Toro's Property (C)).
- `NumericalAnalysis.FiniteVolume.euler1DRoeFlux_eq_left_of_nonneg`, `NumericalAnalysis.FiniteVolume.euler1DRoeFlux_eq_right_of_nonpos`: supersonic upwind reductions of the 1D Euler Roe numerical flux.

**Literature-linked results**

- *theorem, exact match* — Positivity of the Roe-averaged sound speed, exact wave decomposition, Roe property (Property U) for the 1D Euler flux, and supersonic upwinding. (9 declarations; Roe 1981; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Roe 1981](https://doi.org/10.1016/0021-9991(81)90128-5), *Approximate Riemann solvers, parameter vectors, and difference schemes*


### Zalesak Multidimensional Flux-Corrected Transport

`PaperLib.NumericalAnalysis.FiniteVolume.FluxCorrectedTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/FluxCorrectedTransport.lean) · 45 public theorems · 12 definitions · 991 lines

This module formalizes Zalesak's multidimensional Flux-Corrected Transport (FCT) algorithm on arbitrary finite cell–edge meshes over `ℝ`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Oriented cell–edge divergence, explicit flux updates, and upwind fluxes**: semi-discrete divergence `fvEdgeDiv`, explicit forward-Euler update `fvEdgeUpdate`, weak and strict upwind donor selectors and fluxes (`upwindCell`, `upwindCellStrict`, `upwindEdgeFlux`, `upwindEdgeFluxStrict`), unconditional equivalence on incident edges, exact global weighted conservation, upwind cell-swap invariance, general outgoing-CFL positivity, and the discrete maximum principle under discrete incompressibility and outgoing CFL.
2. **Zalesak antidiffusive fluxes, worst-case extrema, and multidimensional edge limiters**: antidiffusive correction `fctAntidiffusiveFlux`, worst-case undershoot and overshoot states `fctPlusState` and `fctMinusState`, Zalesak edge normalization factor `zalesakEdgeFactor`, blended limited flux `fctLimitedFlux`, FCT update `zalesakUpdate`, convex-combination equivalence, non-vanishing denominators, `[0, 1]` bounds, cell-pair symmetry, exact global mass conservation, and the multidimensional discrete maximum principle and positivity.
3. **Sharpness on a periodic 3-cell ring**: concrete `Fin 3` periodic advection benchmark demonstrating strict negative undershoot `-1 / 4 < 0` for the unlimited centered flux alongside `[0, 1]` range preservation and unit mass conservation for the Zalesak FCT update.

**Main definitions**

- `NumericalAnalysis.FiniteVolume.fvEdgeDiv`, `NumericalAnalysis.FiniteVolume.fvEdgeUpdate`: semi-discrete finite-volume edge-flux divergence and explicit forward-Euler update.
- `NumericalAnalysis.FiniteVolume.upwindCell`, `NumericalAnalysis.FiniteVolume.upwindCellStrict`, `NumericalAnalysis.FiniteVolume.upwindEdgeFlux`, `NumericalAnalysis.FiniteVolume.upwindEdgeFluxStrict`: weak- and strict-sign first-order upwind donor cell selectors and scalar edge fluxes.
- `NumericalAnalysis.FiniteVolume.fctAntidiffusiveFlux`, `NumericalAnalysis.FiniteVolume.fctLimitedFlux`: antidiffusive edge-flux correction and blended flux-limited edge flux.
- `NumericalAnalysis.FiniteVolume.fctPlusState`, `NumericalAnalysis.FiniteVolume.fctMinusState`, `NumericalAnalysis.FiniteVolume.zalesakEdgeFactor`, `NumericalAnalysis.FiniteVolume.zalesakUpdate`: worst-case outgoing/incoming extrema, Zalesak's multidimensional edge normalization factor, and the antidiffusive correction step.

**Main results**

- `NumericalAnalysis.FiniteVolume.upwindEdgeFluxStrict_eq_upwindEdgeFlux`, `NumericalAnalysis.FiniteVolume.sigma_mul_upwindEdgeFluxStrict_eq`, `NumericalAnalysis.FiniteVolume.upwindEdgeFlux_swap`: equivalence of weak and strict upwind fluxes and cell-swap invariance across oppositely oriented interior edges.
- `NumericalAnalysis.FiniteVolume.sum_mul_fvEdgeDiv_eq_zero`, `NumericalAnalysis.FiniteVolume.sum_mul_fvEdgeUpdate_eq`: exact global weighted conservation of the finite-volume divergence and explicit flux update.
- `NumericalAnalysis.FiniteVolume.fvEdgeUpdate_upwind_eq_outflow_inflow`, `NumericalAnalysis.FiniteVolume.fvEdgeUpdate_upwind_nonneg`, `NumericalAnalysis.FiniteVolume.fvEdgeUpdate_upwind_mem_Icc`: outflow–inflow decomposition, general outgoing-CFL positivity, and the discrete maximum principle for first-order upwind.
- `NumericalAnalysis.FiniteVolume.zalesakUpdate_eq_fvEdgeUpdate_fctLimitedFlux`, `NumericalAnalysis.FiniteVolume.zalesakEdgeFactor_eq_swap_of_ne_zero`, `NumericalAnalysis.FiniteVolume.zalesakEdgeFactor_mul_eq_swap`, `NumericalAnalysis.FiniteVolume.fctLimitedFlux_zalesakEdgeFactor_swap`, `NumericalAnalysis.FiniteVolume.zalesakEdgeFactor_mem_Icc_of_ne_zero`: convex-combination form, cell-pair symmetry, non-vanishing denominators, and `[0, 1]` admissibility of Zalesak factors.
- `NumericalAnalysis.FiniteVolume.sum_mul_zalesakUpdate_eq`, `NumericalAnalysis.FiniteVolume.zalesakUpdate_mem_Icc`, `NumericalAnalysis.FiniteVolume.zalesakUpdate_nonneg`, `NumericalAnalysis.FiniteVolume.zalesakUpdate_edgePair_mem_Icc`: exact global mass conservation, multidimensional discrete maximum principle, non-negativity, and global edge-pair corollary.
- `NumericalAnalysis.FiniteVolume.fctRing3_unlimited_undershoot_and_limited_bounds`: sharpness benchmark on the periodic 3-cell ring contrasting unlimited centered undershoot against Zalesak FCT range preservation and mass conservation.

**Literature-linked results**

- *theorem, exact match* — Discrete mass conservation, admissibility of Zalesak's edge limiting factors, and discrete maximum principle / nonnegativity preservation for multidimensional FCT. (7 declarations; Zalesak 1979; Boris & Book 1973; Kuzmin, Löhner & Turek 2005)

**Sources**: [Kuzmin, Löhner & Turek 2005](https://doi.org/10.1007/b138754), *Flux-Corrected Transport*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Zalesak 1979](https://doi.org/10.1016/0021-9991(79)90051-2), *Fully multidimensional flux-corrected transport algorithms for fluids*; [Boris & Book 1973](https://doi.org/10.1016/0021-9991(73)90147-2), *Flux-corrected transport. I. SHASTA, a fluid transport algorithm that works*; [Book, Boris & Hain 1975](https://doi.org/10.1016/0021-9991(75)90002-9), *Flux-corrected transport II: Generalizations of the method*


### $\ell^\infty$ Regularity of Generalized Minmod and Synchronized Divergence-Free Slope Scaling

`PaperLib.NumericalAnalysis.FiniteVolume.GeneralizedMinmod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/GeneralizedMinmod.lean) · 37 public theorems · 2 definitions · 480 lines

Extensions to `PaperLib.NumericalAnalysis.FiniteVolume.CentralUpwind` (`minmod`, `minmod3`, `genMinmodSlope`) and synchronized divergence-free slope scaling directly on `ℝ` (zero proxy structs):

1. **Associativity, cancellation, and sharp $\ell^\infty$ $1$-Lipschitz regularity of `minmod` and `minmod3`** (`\label{thm:generalized-minmod-lipschitz-sync}`): right-nested reduction `minmod3_eq_minmod_right`, outer transposition `minmod3_comm_13`, opposite-sum cancellation, pairwise sign-conflict vanishing, and sharp $\ell^\infty$ $1$-Lipschitz bounds `abs_minmod_sub_le`, `abs_minmod_add_le`, `abs_minmod3_sub_le`, `abs_minmod3_add_le`.
2. **Extensions for `genMinmodSlope`** (`\label{thm:generalized-minmod-lipschitz-sync}`): sharpness counterexample `genMinmodSlope_half_not_affine` at $\theta = 1/2$, oddness, opposite-sum cancellation, quantitative Lipschitz sum bound `abs_dx_mul_genMinmodSlope_add_le` for ODE invariance, and $\Delta x$-scaled cell-edge monotone range and positivity preservation (`genMinmod_left_mem_Icc`, `genMinmod_right_mem_Icc`, `genMinmod_left_pos`, `genMinmod_right_pos`).
3. **Synchronized divergence-free slope scaling** (`\label{def:generalized-minmod-sync}`, `\label{thm:generalized-minmod-lipschitz-sync}`): one-dimensional clamping ratio `syncSlopeRatio` and two-component synchronized factor `syncDivFreeFactor`, $[0, 1]$ range bounds, magnitude clamping, sign preservation, exact discrete divergence factorization and vanishing when $\bar{a} + \bar{b} = 0$, and concrete witnesses across all three regimes ($1$, $\in (0, 1)$, and $0$).

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `minmod3_eq_minmod_right`, `minmod3_comm_13`, `minmod3_add_eq_zero_of_add_eq_zero`, `minmod3_eq_zero_of_mul_nonpos_12`, `minmod3_eq_zero_of_mul_nonpos_23`, `minmod3_eq_zero_of_mul_nonpos_13`, `abs_minmod_sub_le`, `abs_minmod_add_le`, `abs_minmod3_sub_le`, `abs_minmod3_add_le`, `genMinmodSlope_half_not_affine`, `genMinmodSlope_neg`, `genMinmodSlope_add_eq_zero_of_add_eq_zero`, `abs_dx_mul_genMinmodSlope_add_le`, `genMinmod_left_mem_Icc`, `genMinmod_right_mem_Icc`, `genMinmod_left_pos`, `genMinmod_right_pos`, `syncSlopeRatio`, `syncSlopeRatio_def`, `syncDivFreeFactor`, `syncDivFreeFactor_def`, `syncSlopeRatio_zero_left`, `syncSlopeRatio_zero_right`, `syncSlopeRatio_mem_Icc`, `syncDivFreeFactor_mem_Icc`, `syncDivFreeFactor_nonneg`, `syncDivFreeFactor_le_one`, `syncDivFreeFactor_le_left`, `syncDivFreeFactor_le_right`, `abs_syncSlopeRatio_mul_le`, `abs_syncDivFreeFactor_mul_left_le`, `abs_syncDivFreeFactor_mul_right_le`, `syncSlopeRatio_mul_mul_nonneg`, `syncDivFreeFactor_mul_add`, `syncDivFreeFactor_mul_add_eq_zero`, `syncDivFreeFactor_witness_one`, `syncDivFreeFactor_witness_half`, `syncDivFreeFactor_witness_zero`.

**Literature-linked results**

- *theorem, exact match* — 1-Lipschitz ℓ∞ regularity of two- and three-argument minmod limiters, range preservation, and exact discrete divergence preservation under synchronized scaling. (8 declarations; Kurganov & Tadmor 2000; Nessyahu & Tadmor 1990; Sweby 1984)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Kurganov & Tadmor 2000](https://doi.org/10.1006/jcph.2000.6459), *New High-Resolution Central Schemes for Nonlinear Conservation Laws and Convection–Diffusion Equations*; [Kurganov, Noelle & Petrova 2001](https://doi.org/10.1137/s1064827500373413), *Semidiscrete Central-Upwind Schemes for Hyperbolic Conservation Laws and Hamilton–Jacobi Equations*; [Sweby 1984](https://doi.org/10.1137/0721062), *High Resolution Schemes Using Flux Limiters for Hyperbolic Conservation Laws*; [Nessyahu & Tadmor 1990](https://doi.org/10.1016/0021-9991(90)90260-8), *Non-oscillatory central differencing for hyperbolic conservation laws*


### Godunov's Exact Riemann Numerical Flux and CFL / TVD Finite-Volume Stability

`PaperLib.NumericalAnalysis.FiniteVolume.GodunovFlux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/GodunovFlux.lean) · 47 public theorems · 5 definitions · 974 lines

Flags: 1 formalization caveat

Develops Osher's variational formulation of Godunov's exact Riemann numerical flux `godunovFlux` on `ℝ`, closed-form formulas for convex and concave quadratic Burgers fluxes, and conservative finite-volume time-stepping schemes `godunovFVStep` on `ℤ → ℝ` and `godunovPeriodicStep` on `ZMod N → ℝ`, establishing discrete mass conservation, sharp Courant–Friedrichs–Lewy (CFL) monotonicity, invariant-interval / discrete maximum principles, Harten total-variation-diminishing (TVD) stability, and transonic rarefaction and CFL-violation sharpness witnesses.

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `godunovFlux`, `godunovFlux_def`, `godunovFlux_of_le`, `godunovFlux_of_lt`, `godunovFlux_of_ge`, `godunovFlux_self`, `exists_mem_uIcc_eq_godunovFlux`, `godunovFlux_neg`, `godunovFlux_const_mul`, `godunovFlux_add_const`, `godunovFlux_of_monotoneOn`, `godunovFlux_of_antitoneOn`, `godunovFlux_mul_left`, `godunovFlux_mono_left`, `godunovFlux_anti_right`, `abs_godunovFlux_sub_left_le`, `abs_godunovFlux_sub_right_le`, `godunovFlux_sq_eq`, `godunovFlux_convexBurgers_eq`, `godunovFlux_concaveBurgers_eq`, `abs_convexBurgers_sub_le`, `abs_concaveBurgers_sub_le`, `lipschitzOnWith_convexBurgers`, `lipschitzOnWith_concaveBurgers`, `godunovFVStep`, `godunovFVStep_def`, `godunovFVStep_apply`, `godunovFVStep_const`, `godunovPeriodicStep`, `godunovPeriodicStep_def`, `godunovPeriodicStep_apply`, `godunovPeriodicStep_const`, `sum_godunovPeriodicStep_eq`, `godunovFVStep_mono`, `godunovPeriodicStep_mono`, `godunovFVStep_mem_Icc`, `godunovPeriodicStep_mem_Icc`, `abs_godunovPeriodicStep_le`, `hasBoundedDiscreteTV_godunovFVStep`, `discreteTotalVariation_godunovFVStep_le`, `sum_abs_sub_godunovPeriodicStep_le`, `abs_godunovFVStep_concaveBurgers_le`, `abs_godunovPeriodicStep_concaveBurgers_le`, `hasBoundedDiscreteTV_godunovFVStep_concaveBurgers`, `discreteTotalVariation_godunovFVStep_concaveBurgers_le`, `sum_abs_sub_godunovPeriodicStep_concaveBurgers_le`, `godunovFlux_concaveBurgers_transonic`, `godunovFlux_concaveBurgers_transonic_ne_endpoint`, `godunovPeriodicStep_cfl_counterexample`, `godunovPeriodicStep_concaveBurgers_cfl_counterexample`.

**Literature-linked results**

- *theorem, exact match* — Monotonicity, consistency, exact Burgers formulas, mass conservation, discrete maximum principle, and Harten TVD stability of Godunov's scheme under sharp CFL. (9 declarations; Osher 1984; Harten 1983; Crandall & Majda 1980; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Osher 1984](https://doi.org/10.1137/0721016), *Riemann Solvers, the Entropy Condition, and Difference Approximations*; [Harten 1983](https://doi.org/10.1016/0021-9991(83)90136-5), *High resolution schemes for hyperbolic conservation laws*; [Crandall & Majda 1980](https://doi.org/10.1090/s0025-5718-1980-0551288-3), *Monotone Difference Approximations for Scalar Conservation Laws*


### 1D Finite-Volume Grid Reconstruction, BV Control, and Time-Lipschitz Bounds

`PaperLib.NumericalAnalysis.FiniteVolume.GridReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/GridReconstruction.lean) · 22 public theorems · 3 definitions · 1,048 lines

Reusable finite-volume grid reconstruction and convergence infrastructure directly on canonical `ℝ`, `ℤ → ℝ`, and `ℕ → ℤ → ℝ` (zero proxy structs):

1. **1D piecewise-constant finite-volume reconstruction** (`fvSpaceApprox`, `fvTimeSpaceApprox`): measurability, uniform `L^∞` bounds, cell-average identification, and `L^1_loc` time-Lipschitz bounds from conservative flux updates (`setLIntegral_fvTimeSpaceApprox_time_step_le`).
2. **BV control**: exact bound `TauCeti.totalVariationOn volume Ω (fvSpaceApprox dx u) ≤ ENNReal.ofReal (discreteTotalVariation u)` via cellwise integration by parts and `TestFunction.divergenceCLM_apply_eq_deriv`, together with rational-time diagonal $L^1_{\mathrm{loc}}$ extraction (`exists_subseq_tendsto_rational_l1`) for BV compactness.
3. **1D scalar weak conservation solutions** (`IsWeakConservationSolution1D`): equivalence with `IsWeakConservationSolution` at `d = 1` via `ContinuousLinearEquiv.funUnique (Fin 1) ℝ ℝ`, plus constant-state positive and negative witnesses.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.fvSpaceApprox`, `NumericalAnalysis.FiniteVolume.fvTimeSpaceApprox`, `NumericalAnalysis.FiniteVolume.measurable_fvSpaceApprox`, `NumericalAnalysis.FiniteVolume.aestronglyMeasurable_fvSpaceApprox`, `NumericalAnalysis.FiniteVolume.measurable_fvTimeSpaceApprox`, `NumericalAnalysis.FiniteVolume.aestronglyMeasurable_fvTimeSpaceApprox`, `NumericalAnalysis.FiniteVolume.abs_fvSpaceApprox_le`, `NumericalAnalysis.FiniteVolume.abs_fvTimeSpaceApprox_le`, `NumericalAnalysis.FiniteVolume.fvSpaceApprox_eq_of_mem_Ico`, `NumericalAnalysis.FiniteVolume.fvTimeSpaceApprox_eq_of_mem_Ico`, `NumericalAnalysis.FiniteVolume.setLIntegral_fvTimeSpaceApprox_time_step_le`.
- `NumericalAnalysis.FiniteVolume.totalVariationOn_fvSpaceApprox_le`, `NumericalAnalysis.FiniteVolume.exists_subseq_tendsto_rational_l1`.
- `NumericalAnalysis.FiniteVolume.IsWeakConservationSolution1D`, `NumericalAnalysis.FiniteVolume.isWeakConservationSolution1D_iff`, `NumericalAnalysis.FiniteVolume.isWeakConservationSolution1D_iff_fin1`, `NumericalAnalysis.FiniteVolume.isWeakConservationSolution1D_const`, `NumericalAnalysis.FiniteVolume.not_isWeakConservationSolution1D_const_mismatch`.

**Literature-linked results**

- *theorem, exact match* — L∞ and BV control, L¹_loc time-Lipschitz step bounds, and rational-time L¹ diagonal subsequence extraction for 1D conservative schemes. (6 declarations; Godlewski & Raviart 1996; Crandall & Majda 1980; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Holden & Risebro 2011](https://doi.org/10.1007/978-3-642-23911-3), *Front Tracking for Hyperbolic Conservation Laws*; [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Lax 1954](https://doi.org/10.1002/cpa.3160070112), *Weak solutions of nonlinear hyperbolic equations and their numerical computation*; [Crandall & Majda 1980](https://doi.org/10.1090/s0025-5718-1980-0551288-3), *Monotone Difference Approximations for Scalar Conservation Laws*


### Discrete Rellich Compactness for HMM Schemes on General Polytopal Meshes

`PaperLib.NumericalAnalysis.FiniteVolume.HybridMimetic.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/HybridMimetic/Compactness.lean) · 9 public theorems · 0 definitions · 1,460 lines

Proves discrete Rellich compactness (`discrete_rellich_compactness`) in Lean under standard Lean axioms for Hybrid Mimetic Mixed (HMM) discretizations on general $d$-dimensional polytopal meshes (`PaperLib.NumericalAnalysis.HybridMimetic.PolytopalMesh`, $d \ge 1$) with vanishing mesh size $h_{\mathcal{T}_m} \to 0$ and uniformly bounded interior face ratio $\frac{d_{K\sigma}}{d_{L\sigma}} \le \theta$:

1. **Global $L^2(\mathbb{R}^d)$ translation equicontinuity**: combining the unconditional $L^1$ translation bound (`PolytopalMesh.integral_abs_cellInterp_add_sub_le`), the mesh-uniform discrete Sobolev inequality (`exists_uniform_eLpNorm_discreteSobolev`) at a supercritical exponent $p_0 > 2$, and log-convex $L^p$ interpolation (`eLpNorm_le_eLpNorm_rpow_mul_eLpNorm_rpow`) yields uniform $L^2(\mathbb{R}^d)$ translation equicontinuity and Fréchet--Kolmogorov relative compactness (`exists_delta_eLpNorm_two_cellInterp_add_sub_le`, `exists_subseq_tendsto_cellInterp_two`).
2. **Discrete-to-continuous integration-by-parts residual estimate**: for homogeneous Dirichlet face values `M.IsDiscreteZeroDir q`, cellwise Gauss--Green and face-barycenter consistency give $\bigl|\int_\Omega (u_{\mathcal{T}}\,\mathrm{div}\,\Phi + \langle \overline{\nabla}_{\mathcal{D}} q, \Phi \rangle)\,dx\bigr| \le 2 L h_{\mathcal{T}} \sqrt{d\,\mathrm{vol}(\Omega)}\,\|q\|_{1,\mathcal{D}}$ (`abs_setIntegral_cellInterp_div_add_consistentGrad_le`, `abs_integral_cellInterp_lineDeriv_add_consistentGrad_le`).
3. **Subsequential strong $L^r(\Omega)$ and weak $L^2(\Omega)^d$ convergence into $W^{1,2}(\Omega)$ and $W^{1,2}_0(\Omega)$**: extracts a single subsequence converging strongly in $L^r(\Omega)$ for all subcritical exponents ($r \in [1, \infty)$ for $d \le 2$, $r \in [1, 2d/(d-2))$ for $d \ge 3$) and whose consistent discrete gradients converge weakly in $L^2(\Omega)^d$ to $\nabla c$ for a limit $c \in W^{1,2}(\Omega)$ (and $c \in W^{1,2}_0(\Omega)$ whenever $\Omega$ is a bounded Lipschitz domain).

**Main declarations**

- `PaperLib.NumericalAnalysis.HybridMimetic.PolytopalMesh.isBounded_domain`
- `PaperLib.NumericalAnalysis.HybridMimetic.exists_delta_eLpNorm_two_cellInterp_add_sub_le`
- `PaperLib.NumericalAnalysis.HybridMimetic.exists_subseq_tendsto_cellInterp_two`
- `PaperLib.NumericalAnalysis.HybridMimetic.abs_setIntegral_cellInterp_div_add_consistentGrad_le`
- `PaperLib.NumericalAnalysis.HybridMimetic.abs_integral_cellInterp_lineDeriv_add_consistentGrad_le`
- `PaperLib.NumericalAnalysis.HybridMimetic.exists_w1p_of_tendsto_weak_consistentGrad`
- `PaperLib.NumericalAnalysis.HybridMimetic.discrete_rellich_compactness`
- `PaperLib.NumericalAnalysis.HybridMimetic.discrete_rellich_compactness_integral`
- `PaperLib.NumericalAnalysis.HybridMimetic.tendsto_toWeakSpace_L2_iff_forall_setIntegral_inner`

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Eymard, Gallouët & Herbin 2010](https://doi.org/10.1093/imanum/drn084), *Discretization of heterogeneous and anisotropic diffusion problems on general nonconforming meshes SUSHI: a scheme using stabilization and hybrid interfaces*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*


### Discrete Sobolev Norms, Mollification BV Engine, and Mesh-Uniform Inequalities

`PaperLib.NumericalAnalysis.FiniteVolume.HybridMimetic.DiscreteSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/HybridMimetic/DiscreteSobolev.lean) · 65 public theorems · 10 definitions · 1,488 lines

Develops discrete $L^2$ and $H^1$ functional analysis on $d$-dimensional general polytopal finite-volume meshes (`PaperLib.NumericalAnalysis.HybridMimetic.PolytopalMesh`) without mesh orthogonality assumptions: piecewise-constant reconstruction (`cellInterp`), discrete norms (`discreteL2Norm`, `discreteH1Norm`), smooth mollification BV estimates (`integral_norm_fderiv_cellInterp_convolution_le`), unconditional $L^1(\mathbb{R}^d)$-translation equicontinuity (`integral_abs_cellInterp_add_sub_le`), mesh-uniform discrete Sobolev inequalities across all dimensions (`d ≥ 3` critical exponent $r = 2d/(d-2)$, `d = 2` for $1 \le r < \infty$, `d = 1` $L^\infty$/$L^r$) with explicit mesh-independent constants.

**Main declarations**

- `PolytopalMesh.cellInterp`, `PolytopalMesh.discreteL2NormSq`, `PolytopalMesh.discreteL2Norm`, `PolytopalMesh.discreteH1NormSq`, `PolytopalMesh.discreteH1Norm`
- `PolytopalMesh.sum_cell_face_faceMeasure_mul_abs_sub_le`, `PolytopalMesh.contDiff_cellInterp_convolution`, `PolytopalMesh.hasCompactSupport_cellInterp_convolution`, `PolytopalMesh.integral_norm_fderiv_cellInterp_convolution_le`, `PolytopalMesh.integral_abs_cellInterp_add_sub_le`
- `gnsConst`, `sobolevConstHigh`, `sobolevConst2D`, `sobolevConst1D`
- `exists_uniform_discreteSobolev_dim_ge_three`, `exists_uniform_discreteSobolev_dim_two`, `exists_uniform_discreteSobolev_dim_one`, `exists_uniform_discreteSobolev`, `exists_uniform_eLpNorm_discreteSobolev`

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Eymard, Gallouët & Herbin 2010](https://doi.org/10.1093/imanum/drn084), *Discretization of heterogeneous and anisotropic diffusion problems on general nonconforming meshes SUSHI: a scheme using stabilization and hybrid interfaces*


### Gradient Stability, Diffusive Coercivity, and Discrete Poincaré Inequalities

`PaperLib.NumericalAnalysis.FiniteVolume.HybridMimetic.Estimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/HybridMimetic/Estimates.lean) · 15 public theorems · 5 definitions · 820 lines

Establishes the mesh-dependent and mesh-uniform functional estimates for Hybrid Mimetic Mixed (HMM) discretizations on general $d$-dimensional polytopal meshes (`PolytopalMesh`, $d \ge 1$):

1. Unconditional $L^2(\Omega)$ stability of the consistent discrete gradient $\|\overline{\nabla}_{\mathcal{D}} q\|_{L^2(\Omega)}^2 \le d\,\|q\|_{1,\mathcal{D}}^2$, and stability of the stabilized gradient $\nabla_{\mathcal{D}} q$ under full mesh regularity $\mathrm{reg}_{\mathrm{full}}(\mathcal{T}) \le \theta$.
2. Discrete coercivity of $\|\nabla_{\mathcal{D}} q\|_{L^2(\Omega)}^2$ and of symmetric uniformly coercive cellwise diffusion forms $\sum_K \int_K \langle \Lambda_K \nabla_{\mathcal{D}} q, \nabla_{\mathcal{D}} q\rangle\,dx$ under full regularity.
3. Mesh-uniform discrete Poincaré inequalities for $q \in X_{\mathcal{D},0}$ in every dimension $d \ge 1$ (combining `DiscreteSobolev` with $r = 2$ and Hölder's inequality for $d \ge 3$), and the stabilized-gradient Poincaré bound under full regularity.

**Main declarations**

- `PolytopalMesh.cellMeasure_mul_norm_sq_cellConsistentGrad_le`, `PolytopalMesh.consistentGrad_norm_sq_le`, `PolytopalMesh.consistentGrad_norm_le`, `PolytopalMesh.stabGrad_norm_sq_le`, `PolytopalMesh.stabGrad_norm_le`.
- `PolytopalMesh.discreteH1NormSq_le_stabGrad`, `PolytopalMesh.discreteH1Norm_le_stabGrad`, `PolytopalMesh.discreteH1NormSq_le_symm_stabGrad`.
- `poincareConst`, `poincareConst_pos`, `PolytopalMesh.discreteL2Norm_le_of_intFaceRatio`, `exists_uniform_discretePoincare`, `PolytopalMesh.discreteL2Norm_le_stabGrad`, `PolytopalMesh.discreteL2NormSq_le_stabGrad`, `exists_uniform_discretePoincare_stabGrad`.

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Eymard, Gallouët & Herbin 2010](https://doi.org/10.1093/imanum/drn084), *Discretization of heterogeneous and anisotropic diffusion problems on general nonconforming meshes SUSHI: a scheme using stabilization and hybrid interfaces*; [Cangiani, Manzini & Russo 2009](https://doi.org/10.1137/080717560), *Convergence Analysis of the Mimetic Finite Difference Method for Elliptic Problems*


### Consistent and Stabilized HMM Discrete Gradients

`PaperLib.NumericalAnalysis.FiniteVolume.HybridMimetic.Gradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/HybridMimetic/Gradient.lean) · 75 public theorems · 9 definitions · 979 lines

Develops the hybrid discrete space $X_{\mathcal{D}} = \mathbb{R}^{\mathcal{M}} \times \mathbb{R}^{\mathcal{E}}$, homogeneous Dirichlet subspace $X_{\mathcal{D},0}$, cellwise and piecewise-constant consistent discrete gradients $\overline{\nabla}_K q$, $\overline{\nabla}_{\mathcal{D}} q$, half-diamond stabilization $S_{K,\sigma}(q)$ and $S_K(q)$, and the stabilized HMM discrete gradient $\nabla_{\mathcal{D}} q$ on general $d$-dimensional polytopal meshes (`PaperLib.NumericalAnalysis.HybridMimetic.PolytopalMesh`), together with $L^2$ orthogonality of the stabilization against cellwise constants, symmetric diffusion tensor splitting, and affine exactness.

**Main declarations**

- `PaperLib.NumericalAnalysis.HybridMimetic.PolytopalMesh.DiscreteSpace`, `IsDiscreteZeroDir`, `zeroDirichletSubspace`, `mem_zeroDirichletSubspace_iff`.
- `PolytopalMesh.cellConsistentGrad`, `consistentGrad`, `inner_cellConsistentGrad`, `setIntegral_cell_consistentGrad_inner`, `setIntegral_cell_norm_sq_consistentGrad`, `setIntegral_domain_norm_sq_consistentGrad`.
- `PolytopalMesh.faceStab`, `cellStab`, `stabGrad`, `inner_faceStab_outNormal`, `norm_sq_faceStab`, `volume_real_halfDiamond_mul_norm_sq_faceStab`, `ae_restrict_halfDiamond_cellStab`, `setIntegral_cell_comp_cellStab`, `setIntegral_cell_inner_cellStab`, `setIntegral_cell_norm_sq_cellStab`.
- `PolytopalMesh.integral_cell_cellStab_inner_eq_zero`, `integral_cell_stabGrad_const`, `integral_cell_stabGrad_inner`, `integral_cell_symm_stabGrad_const`, `integral_cell_symm_stabGrad_inner`, `setIntegral_domain_norm_sq_stabGrad`.
- `PolytopalMesh.cellConsistentGrad_affine`, `faceStab_affine`, `cellStab_affine`, `stabGrad_affine`.
- `PaperLib.NumericalAnalysis.HybridMimetic.PolytopalMesh.exists_nontrivial_zeroDir_stabGrad_pos`.

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Eymard, Gallouët & Herbin 2010](https://doi.org/10.1093/imanum/drn084), *Discretization of heterogeneous and anisotropic diffusion problems on general nonconforming meshes SUSHI: a scheme using stabilization and hybrid interfaces*; [Lipnikov, Manzini & Svyatskiy 2011](https://doi.org/10.1016/j.jcp.2010.12.039), *Analysis of the monotonicity conditions in the mimetic finite difference method for elliptic problems*


### Polytopal Meshes with Face Barycenters, Half-Diamonds, and Gauss--Green

`PaperLib.NumericalAnalysis.FiniteVolume.HybridMimetic.Mesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/HybridMimetic/Mesh.lean) · 115 public theorems · 18 definitions · 1,479 lines

Formalizes $d$-dimensional general polytopal finite-volume meshes (`PolytopalMesh`) on $\Omega \subseteq \mathbb{R}^d$ ($d \ge 1$) with interior/exterior face partition, face barycenters, half-diamond partitions, regularity parameters, cellwise Gauss--Green divergence identities, and a non-uniform Cartesian grid realization for Hybrid Mimetic Mixed (HMM) methods.

**Main declarations**

- `PaperLib.NumericalAnalysis.HybridMimetic.PolytopalMesh`, `cellMeasure`, `faceMeasure`, `distCellFace`, `distFace`, `incidentCells`, `otherCell`, `faceCell`, `meshSize`, `halfDiamond`, `intFaceRatio`, `extRegularity`, `fullRegularity`, `IsExtRegular`, `IsRegular`.
- `PolytopalMesh.outNormal_int_neg`, `distFace_int_eq_add`, `distCellFace_pos`, `distCellFace_lt_diam`, `dist_faceCenter_center_le_diam`, `volume_frontier_cell_eq_zero`, `volume_real_halfDiamond`, `volume_inter_halfDiamond_eq_zero`, `iUnion_halfDiamond_eq_closure_cell`, `ae_eq_iUnion_halfDiamond`, `ae_eq_iUnion_cell`, `sum_volume_real_halfDiamond_eq_cellMeasure`, `sum_faceMeasure_mul_distCellFace_eq`, `sum_cell_face_comm`, `sum_cellMeasure_eq_volume_real`, `setIntegral_cell_trace_fderiv`, `setIntegral_cell_fderiv_apply`, `integral_face_inner_sub_center`.
- `PolytopalMesh.IsRegular.pos`, `IsRegular.distCellFace_div_le`, `IsRegular.diam_div_distCellFace_le`, `IsRegular.card_cellFaces_le`, `IsRegular.diam_le_mul_distCellFace`, `extRegularity_le_fullRegularity`.
- `PaperLib.NumericalAnalysis.HybridMimetic.gridFaceCenter`, `PaperLib.NumericalAnalysis.HybridMimetic.toHybridPolytopalMesh`, `PaperLib.NumericalAnalysis.HybridMimetic.exists_nontrivial_polytopalMesh_2D`.

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Eymard, Gallouët & Herbin 2010](https://doi.org/10.1093/imanum/drn084), *Discretization of heterogeneous and anisotropic diffusion problems on general nonconforming meshes SUSHI: a scheme using stabilization and hybrid interfaces*


### One-Dimensional Finite-Volume Interval Meshes and Staggered Dual Half-Cells

`PaperLib.NumericalAnalysis.FiniteVolume.IntervalMesh1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/IntervalMesh1D.lean) · 60 public theorems · 15 definitions · 609 lines

Textbook geometry and integral calculus on one-dimensional finite-volume interval meshes and their vertex-centered staggered dual half-cells under standard Lean axioms:

1. **Primal interval mesh (`IntervalMesh1D`)**: strictly increasing node coordinates $x_0 < x_1 < \dots < x_I$ ($I \ge 1$), primal cell widths $\Delta x_k = x_{k+1} - x_k > 0$, telescoping domain length $\sum_k \Delta x_k = x_I - x_0$, strictly increasing cell midpoints $x_{k+1/2} = (x_k + x_{k+1}) / 2$, and uniform partitions `IntervalMesh1D.uniform`.
2. **Staggered dual half-cells**: one-sided adjacent cell widths `leftCellWidth` and `rightCellWidth`, dual widths `halfCellWidth` ($\Delta x_{i+1/2} = (\Delta x_{i+1} + \Delta x_i) / 2$ at interior nodes and half cell widths at $i = 0, I$), and dual endpoints `halfCellLeft` and `halfCellRight` with $x_{i-1/2} \le x_i \le x_{i+1/2}$.
3. **Cell averages and extended nodal-plus-cell grid vectors**: extended indexing `cellExtIdx`, integral cell averages `intervalCellAvg` (linearity, constant reproduction, nonnegativity, positivity, and midpoint exactness for affine functions), and `fvNodeAndAvgGrid`.
4. **Width-weighted dual half-cell averages and piecewise-constant integration**: one-sided cell coefficients `leftCellCoeff` and `rightCellCoeff`, width-weighted averages `halfCellAvg`, exact integration `integral_piecewiseConst_halfCell`, and a non-degenerate witness on the nonuniform two-cell mesh $[0, 1, 3]$.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.IntervalMesh1D`, `IntervalMesh1D.cellWidth`, `IntervalMesh1D.cellMid`, `IntervalMesh1D.leftCellWidth`, `IntervalMesh1D.rightCellWidth`, `IntervalMesh1D.halfCellWidth`, `IntervalMesh1D.halfCellLeft`, `IntervalMesh1D.halfCellRight`, `IntervalMesh1D.uniform`.
- `NumericalAnalysis.FiniteVolume.cellExtIdx`, `NumericalAnalysis.FiniteVolume.intervalCellAvg`, `NumericalAnalysis.FiniteVolume.fvNodeAndAvgGrid`, `NumericalAnalysis.FiniteVolume.leftCellCoeff`, `NumericalAnalysis.FiniteVolume.rightCellCoeff`, `NumericalAnalysis.FiniteVolume.halfCellAvg`, `NumericalAnalysis.FiniteVolume.integral_piecewiseConst_halfCell`, `NumericalAnalysis.FiniteVolume.exists_intervalMesh1D_halfCellAvg_witness`.

**Literature-linked results**

- *theorem, exact match* — Telescoping primal and dual mesh geometry and exact integral conservation across staggered dual half-cells. (7 declarations; Eymard, Gallouët & Herbin 2000; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*


### Constrained Linear Least Squares and Cell-Average Polynomial Reconstruction

`PaperLib.NumericalAnalysis.FiniteVolume.Isoparametric.ConstrainedLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/Isoparametric/ConstrainedLeastSquares.lean) · 48 public theorems · 8 definitions · 901 lines

Equality-constrained linear least-squares approximation on arbitrary real vector spaces, its specialization to Lebesgue cell-integral reconstruction on planar polynomial spaces `MvPolynomial.restrictTotalDegree (Fin 2) ℝ k`, and concrete `P_1` uniqueness and non-uniqueness sharpness witnesses on planar cells `Fin 2 → ℝ`.

**Main declarations**

- General constrained linear least squares:
- `PaperLib.NumericalAnalysis.Isoparametric.lsObjective`, `lsObjective_def`, `lsObjective_empty`, `lsObjective_singleton`, `lsObjective_nonneg`, `lsObjective_eq_zero_iff`, `lsObjective_add`
- `PaperLib.NumericalAnalysis.Isoparametric.IsConstrainedLS`, `isConstrainedLS_def`, `isConstrainedLS_iff`, `isConstrainedLS_iff_normal`
- `PaperLib.NumericalAnalysis.Isoparametric.exists_isConstrainedLS`, `exists_isConstrainedLS_of_ne_zero`, `unique_isConstrainedLS_of_injOn_ker`, `existsUnique_isConstrainedLS`, `unique_isConstrainedLS_of_injective`, `existsUnique_isConstrainedLS_of_injective`, `isConstrainedLS_exact`, `eq_of_isConstrainedLS_exact`, `apply_sum_smul_eq`
- Cell-average functionals on `MvPolynomial.restrictTotalDegree (Fin 2) ℝ k`:
- `PaperLib.NumericalAnalysis.Isoparametric.mem_restrictTotalDegree_C`, `constRestrictTotalDegree`, `constRestrictTotalDegree_def`, `coe_constRestrictTotalDegree`, `integrableOn_mvPolynomial_of_isBounded`
- `PaperLib.NumericalAnalysis.Isoparametric.cellIntegralLM`, `cellIntegralLM_def`, `cellIntegralLM_apply`, `cellIntegralLM_C`, `cellIntegralLM_const`
- `PaperLib.NumericalAnalysis.Isoparametric.exists_isConstrainedLS_cellAvg`, `exists_isConstrainedLS_cellAvg_of_measure`, `existsUnique_isConstrainedLS_cellAvg`, `isConstrainedLS_cellAvg_exact`, `eq_of_isConstrainedLS_cellAvg_exact`, `isConstrainedLS_cellAvg_const`, `eq_const_of_isConstrainedLS_cellAvg`
- Planar `P_1` non-vacuity and sharpness witnesses:
- `PaperLib.NumericalAnalysis.Isoparametric.rectCell`, `rectCell_def`, `isBounded_rectCell`, `volume_real_rectCell`, `affinePoly`, `coe_affinePoly`, `exists_eq_affinePoly`, `cellIntegralLM_rectCell_affinePoly`
- `PaperLib.NumericalAnalysis.Isoparametric.fourSquareCell`, `fourSquareCell_def`, `existsUnique_isConstrainedLS_planarP1_fourSquare`, `collinearSquareCell`, `collinearSquareCell_def`, `exists_not_unique_isConstrainedLS_planarP1_collinear`, `not_exists_isConstrainedLS_of_zero_functional`, `not_exists_isConstrainedLS_cellAvg_of_empty`

**Sources**: [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*


### Equidistant Isoparametric Lagrange Edges and Segment Chains

`PaperLib.NumericalAnalysis.FiniteVolume.Isoparametric.LagrangeEdge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/Isoparametric/LagrangeEdge.lean) · 94 public theorems · 10 definitions · 1,413 lines

This module develops equidistant isoparametric Lagrange curves of arbitrary degree `k + 1` on `[0, 1]` valued in real modules and normed spaces, explicit quadratic (`k = 1`) and cubic (`k = 2`) curved edge parametrizations with analytic derivatives, piecewise-`C¹` closed segment chains on `ℂ` with exact Green circulation sums, and non-straight parabolic and unit-square witnesses.

**Main declarations**

- Equidistant isoparametric Lagrange edges: `isoLagrangeNode`, `isoLagrangeBasis`, `isoLagrangeEdge`, `eval_isoLagrangeBasis_self`, `eval_isoLagrangeBasis_of_ne`, `sum_isoLagrangeBasis`, `sum_eval_isoLagrangeBasis`, `eval_isoLagrangeBasis_one_sub`, `isoLagrangeEdge_node`, `isoLagrangeEdge_zero`, `isoLagrangeEdge_one`, `isoLagrangeEdge_const`, `isoLagrangeEdge_straight_eq_lineMap`, `isoLagrangeEdge_comp_one_sub`, `isoLagrangeEdge_affineMap`, `contDiff_isoLagrangeEdge`, `isPiecewiseC1On_isoLagrangeEdge`, `absolutelyContinuousOnInterval_isoLagrangeEdge`, `addHaar_image_isoLagrangeEdge_eq_zero`, `volume_image_isoLagrangeEdge_eq_zero`, `volume_image_isoLagrangeEdge_euclidean_eq_zero`.
- Explicit quadratic and cubic curved edges: `quadEdge`, `quadEdgeDeriv`, `quadEdge_eq_isoLagrangeEdge`, `quadEdge_zero`, `quadEdge_half`, `quadEdge_one`, `quadEdge_const`, `quadEdge_straight`, `quadEdgeDeriv_straight`, `quadEdge_comp_one_sub`, `quadEdgeDeriv_comp_one_sub`, `hasDerivAt_quadEdge`, `deriv_quadEdge`, `contDiff_quadEdge`, `isPiecewiseC1On_quadEdge`, `absolutelyContinuousOnInterval_quadEdge`, `volume_image_quadEdge_eq_zero`, `cubicEdge`, `cubicEdgeDeriv`, `cubicEdge_eq_isoLagrangeEdge`, `cubicEdge_zero`, `cubicEdge_oneThird`, `cubicEdge_twoThirds`, `cubicEdge_one`, `cubicEdge_const`, `cubicEdge_straight`, `cubicEdgeDeriv_straight`, `cubicEdge_comp_one_sub`, `cubicEdgeDeriv_comp_one_sub`, `hasDerivAt_cubicEdge`, `deriv_cubicEdge`, `contDiff_cubicEdge`, `isPiecewiseC1On_cubicEdge`, `absolutelyContinuousOnInterval_cubicEdge`, `volume_image_cubicEdge_eq_zero`.
- Piecewise-`C¹` segment chains on `ℂ`: `segmentChain`, `segmentChain_eqOn_Ico`, `segmentChain_eqOn_Ioo`, `segmentChain_zero`, `segmentChain_nat`, `segmentChain_length`, `segmentChain_closed`, `isPiecewiseC1On_segmentChain`, `absolutelyContinuousOnInterval_segmentChain`, `volume_image_segmentChain_eq_zero`, `intervalIntegrable_circulationFun_segmentChain`, `integral_circulationFun_segmentChain`.
- Witnesses: `unitSquareVertices`, `unitSquareSegmentChain`, `unitSquareSegmentChain_closed`, `isPiecewiseC1On_unitSquareSegmentChain`, `absolutelyContinuousOnInterval_unitSquareSegmentChain`, `volume_image_unitSquareSegmentChain_eq_zero`, `integral_circulationFun_unitSquareSegmentChain`.

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Gautschi 2011](https://doi.org/10.1007/978-0-8176-8259-0), *Numerical Analysis*; [Lenoir 1986](https://doi.org/10.1137/0723036), *Optimal Isoparametric Finite Elements and Error Estimates for Domains Involving Curved Boundaries*


### Zhang–Shu Positivity-Preserving Limiter and Conservative Partition Remapping

`PaperLib.NumericalAnalysis.FiniteVolume.Isoparametric.PositivityLimiter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/Isoparametric/PositivityLimiter.lean) · 70 public theorems · 4 definitions · 1,157 lines

Flags: 2 formalization caveats

Reusable numerical analysis infrastructure for Zhang–Shu cell-average-preserving positivity-preserving polynomial/functional limiters and intersection-based conservative partition remapping over finite measurable a.e.-disjoint partitions:

1. **Zhang–Shu positivity-preserving limiter** (`zhangShuTheta`, `zhangShuThetaRaw`, `zhangShuLimit`):
- Safe thresholded parameter `zhangShuTheta uBar ε m` (returning `1` when `ε ≤ m` to avoid the `0 / 0` singularity at constant states `uBar = m`) alongside the raw formula `zhangShuThetaRaw uBar ε m = min 1 (|uBar - ε| / |uBar - m|)` and agreement `zhangShuTheta_eq_raw_of_lt` when `m < ε`.
- Linear module convex-scaling operator `zhangShuLimit c₁ uBar θ u = θ • u + (1 - θ) • (uBar • c₁)` over arbitrary `[AddCommGroup E] [Module ℝ E]`, exact preservation of linear functionals (`zhangShuLimit_map_linear`, `map_zhangShuLimit_eq_of_map_eq`) and cell averages (`setIntegral_zhangShuLimit_eq`, `setAverage_zhangShuLimit`).
- Positivity/lower-bound preservation for both `zhangShuTheta` and `zhangShuThetaRaw` (`le_zhangShuLimit_of_ge_min`, `le_zhangShuLimit_zhangShuThetaRaw_of_ge_min`, `le_map_zhangShuLimit_of_ge_min`), weighted-average minimum bounds (`min_le_avg_of_pos_weights`, `min_le_avg_of_strictPos_weights`, `min_le_sum_of_pos_weights_eq_one`), subcell quadrature lower bounds (`zhangShuLimit_subcell_sum_ge`, `zhangShuLimit_subcell_linear_sum_ge`), exact undershoot sharpness (`zhangShuLimit_at_min_eq_of_lt_of_le`, `zhangShuLimit_lt_of_gt_zhangShuTheta`), and accuracy perturbation bounds (`one_sub_zhangShuTheta_le_div_add`, `one_sub_zhangShuTheta_le`, `norm_zhangShuLimit_sub_le`).
2. **Conservative and positivity-preserving partition remapping** (`partitionRemappedAvg`):
- Exact intersection-based remapped cell average on an arbitrary measurable space `(E, μ)`.
- Mass conservation across two finite measurable a.e.-disjoint partitions covering the same domain a.e. (`partitionRemappedAvg_conservation`, `partitionRemappedAvg_conservation_avg`, `partitionRemappedAvg_conservation_integral`), exact field average preservation (`partitionRemappedAvg_field`), constant-state reproduction (`partitionRemappedAvg_const`), and lower/upper-bound preservation from intersection integral bounds (`le_partitionRemappedAvg_of_inter_ge`, `le_partitionRemappedAvg_of_mem_ge`, `partitionRemappedAvg_le_of_inter_le`, `partitionRemappedAvg_nonneg_of_inter_nonneg`).
3. **Private non-vacuity and sharpness witnesses**:
- Undershoot-limiting sharpness, boundary and singularity comparison between `zhangShuTheta` and `zhangShuThetaRaw`, two-cell non-matching Lebesgue remapping, and non-conservation under overlapping or incomplete target partitions.

**Main declarations**

- `PaperLib.NumericalAnalysis.Isoparametric.zhangShuTheta`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuTheta_def`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuThetaRaw`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuThetaRaw_def`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuLimit`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuLimit_def`.
- `PaperLib.NumericalAnalysis.Isoparametric.zhangShuTheta_eq_one_of_le`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuTheta_eq_raw_of_lt`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuTheta_mem_Icc`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuThetaRaw_mem_Icc`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuLimit_map_linear`, `PaperLib.NumericalAnalysis.Isoparametric.le_zhangShuLimit_of_ge_min`, `PaperLib.NumericalAnalysis.Isoparametric.le_zhangShuLimit_zhangShuThetaRaw_of_ge_min`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuLimit_le_of_le_theta`, `PaperLib.NumericalAnalysis.Isoparametric.min_le_avg_of_pos_weights`, `PaperLib.NumericalAnalysis.Isoparametric.min_le_avg_of_strictPos_weights`, `PaperLib.NumericalAnalysis.Isoparametric.min_le_sum_of_pos_weights_eq_one`, `PaperLib.NumericalAnalysis.Isoparametric.zhangShuLimit_subcell_sum_ge`, `PaperLib.NumericalAnalysis.Isoparametric.one_sub_zhangShuTheta_le_div_add`, `PaperLib.NumericalAnalysis.Isoparametric.one_sub_zhangShuTheta_le`, `PaperLib.NumericalAnalysis.Isoparametric.norm_zhangShuLimit_sub_le`.
- `PaperLib.NumericalAnalysis.Isoparametric.partitionRemappedAvg`, `PaperLib.NumericalAnalysis.Isoparametric.partitionRemappedAvg_def`, `PaperLib.NumericalAnalysis.Isoparametric.partitionRemappedAvg_conservation`, `PaperLib.NumericalAnalysis.Isoparametric.partitionRemappedAvg_conservation_avg`, `PaperLib.NumericalAnalysis.Isoparametric.partitionRemappedAvg_conservation_integral`, `PaperLib.NumericalAnalysis.Isoparametric.partitionRemappedAvg_field`, `PaperLib.NumericalAnalysis.Isoparametric.partitionRemappedAvg_const`, `PaperLib.NumericalAnalysis.Isoparametric.le_partitionRemappedAvg_of_inter_ge`, `PaperLib.NumericalAnalysis.Isoparametric.le_partitionRemappedAvg_of_mem_ge`, `PaperLib.NumericalAnalysis.Isoparametric.partitionRemappedAvg_le_of_inter_le`.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Zhang & Shu 2010](https://doi.org/10.1016/j.jcp.2009.12.030), *On maximum-principle-satisfying high order schemes for scalar conservation laws*; [Zhang & Shu 2010](https://doi.org/10.1016/j.jcp.2010.08.016), *On positivity-preserving high order discontinuous Galerkin schemes for compressible Euler equations on rectangular meshes*; [Dukowicz & Kodis 1987](https://doi.org/10.1137/0908037), *Accurate Conservative Remapping (Rezoning) for Arbitrary Lagrangian-Eulerian Computations*


### Kinetic Flux Splitting, Hydrostatic Reconstruction, and Finite-Volume Stability

`PaperLib.NumericalAnalysis.FiniteVolume.KineticFlux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/KineticFlux.lean) · 104 public theorems · 18 definitions · 918 lines

Reusable kinetic finite-volume theory for hyperbolic shallow-water and multilayer conservation laws on $\mathbb{R}$: kinetic kernels, Gibbs--Maxwellian velocity moments, half-line kinetic mass and momentum flux splitting, exact uniform-kernel closed forms across all three Mach regimes, upwind interfacial fluxes, Audusse--Perthame hydrostatic reconstruction, CFL positivity, and the 5-point discrete maximum principle (DMP).

**Main declarations**

- `IsKineticKernel`, `uniformKineticKernel`, `isKineticKernel_uniformKineticKernel`, `not_isKineticKernel_zero`, `not_isKineticKernel_unitBox`
- `gibbsMaxwellian`, `integral_gibbsMaxwellian`, `integral_mul_gibbsMaxwellian`, `integral_sq_mul_gibbsMaxwellian`
- `kineticFluxPos`, `kineticFluxNeg`, `kineticTotalMassFlux`, `kineticMomFluxPos`, `kineticMomFluxNeg`, `kineticFluxPos_nonneg`, `kineticFluxNeg_nonpos`, `kineticFluxPos_add_kineticFluxNeg`, `kineticMomFluxPos_add_kineticMomFluxNeg`
- `kineticFluxPos_uniform_subsonic`, `kineticFluxNeg_uniform_subsonic`, `kineticFluxPos_uniform_supersonic_right`, `kineticFluxNeg_uniform_supersonic_right`, `kineticFluxPos_uniform_supersonic_left`, `kineticFluxNeg_uniform_supersonic_left`
- `upwindInterfacialFlux`, `upwindInterfacialFlux_eq_max_min`, `upwindInterfacialFlux_neg_flux`
- `hydrostaticDepthLeft`, `hydrostaticDepthRight`, `hydrostaticSourceLeft`, `hydrostaticSourceRight`, `hydrostaticCellSource`, `hydrostaticDepth_lake_at_rest`, `hydrostaticPressure_sub_eq_cellSource_lake_at_rest`, `hydrostaticCellSource_eq_wet_consistent`
- `fvMassUpdate`, `fvCellMassUpdate`, `fvTracerMassUpdate`, `fvTracerUpdate`, `fvMassUpdate_kinetic_nonneg`, `fvTracerUpdate_eq_convex_comb`, `min_le_fvTracerUpdate`, `fvTracerUpdate_le_max`, `fvTracerUpdate_nonneg`

**Literature-linked results**

- *theorem, exact match* — Exact lake-at-rest well-balancing of hydrostatic reconstruction, CFL nonnegativity of kinetic mass updates, and discrete maximum principle for passive tracers. (7 declarations; Perthame & Simeoni 2001; Audusse, Bouchut, Bristeau et al. 2004; Bouchut 2004)

**Sources**: [Perthame 2002](https://doi.org/10.1093/oso/9780198509134.001.0001), *Kinetic Formulation of Conservation Laws*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Perthame & Simeoni 2001](https://doi.org/10.1007/s10092-001-8181-3), *A kinetic scheme for the Saint-Venant system with a source term*; [Audusse, Bouchut, Bristeau et al. 2004](https://doi.org/10.1137/s1064827503431090), *A Fast and Stable Well-Balanced Scheme with Hydrostatic Reconstruction for Shallow Water Flows*


### D2Q5 Lattice Boltzmann Model for the Two-Dimensional Discrete Wave Equation

`PaperLib.NumericalAnalysis.FiniteVolume.LatticeBoltzmann.D2Q5Wave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/LatticeBoltzmann/D2Q5Wave.lean) · 54 public theorems · 13 definitions · 550 lines

Flags: 2 formalization caveats

Formalizes Chopard's two-dimensional five-velocity (`D2Q5`) Lattice Boltzmann model for the linear wave equation on `ℤ × ℤ`: opposite-direction involution, lattice velocity shifts and moment identities, local wave equilibrium, parameter admissibility, BGK collision at `τ = Δt / 2`, exact involutivity, and derivation of the second-order finite-difference wave equation in lattice and physical units.

**Main definitions**

- `PaperLib.NumericalAnalysis.LatticeBoltzmann.d2q5Opp`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.d2q5OppEquiv`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.d2q5Shift`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.d2q5Vel`: D2Q5 opposite-direction involution, integer lattice shifts, and Euclidean velocities.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.d2q5WaveStencil`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.waveEqDist`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.waveEqDistOf`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.IsWaveEqAdmissible`: D2Q5 quadrature stencil, local wave equilibrium, and parameter admissibility.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.waveBgkCollision`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.IsD2Q5WaveSolution`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.discreteLaplacian2D`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.waveSpeedFromParam`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.d2q5WaveEvolve`: BGK collision operator, discrete solution predicate, five-point discrete Laplacian, physical wave speed, and recursive time-evolution operator.

**Main results**

- `PaperLib.NumericalAnalysis.LatticeBoltzmann.macroDensity_waveEqDist`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.macroVelocity_waveEqDist`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.secondMoment_waveEqDist`: zeroth-, first-, and isotropic second-order moment identities for `waveEqDist`.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.macroDensity_waveBgkCollision`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.macroVelocity_waveBgkCollision`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.waveBgkCollision_chopard_involutive`: mass and momentum conservation of the BGK collision operator, opposite-direction reduction at `τ = Δt / 2`, and exact involutivity.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.chopard_discrete_wave_equation`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.chopard_discrete_wave_equation_scaled`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.isD2Q5WaveSolution_d2q5WaveEvolve`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.exists_nontrivial_isD2Q5WaveSolution`: discrete 2D wave equation in lattice and physical units with wave speed `c_w = (Δh / Δt) √(2a)` and nontrivial constructive trajectory.

**Literature-linked results**

- *theorem, close match* — Equilibrium moment conservation, exact involutivity of BGK collision at τ = Δt/2, and exact derivation of the second-order discrete 2D wave equation in lattice and physical units. (6 declarations; Yan 2000; Succi 2001; Qian, d'Humières & Lallemand 1992)

**Sources**: [Succi 2001](https://doi.org/10.1093/oso/9780198503989.001.0001), *The Lattice Boltzmann Equation for Fluid Dynamics and Beyond*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Yan 2000](https://doi.org/10.1006/jcph.2000.6486), *A Lattice Boltzmann Equation for Waves*; [Qian, d'Humières & Lallemand 1992](https://doi.org/10.1209/0295-5075/17/6/001), *Lattice BGK Models for Navier-Stokes Equation*


### LBM and LKS Equilibria, Spatial Operators, and Macroscopic Moment Identities

`PaperLib.NumericalAnalysis.FiniteVolume.LatticeBoltzmann.Equilibrium` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/LatticeBoltzmann/Equilibrium.lean) · 85 public theorems · 15 definitions · 918 lines

Reusable equilibrium distributions, macroscopic moments, Fréchet coordinate differential operators on `EuclideanSpace ℝ (Fin d)`, and LKS transport-coefficient relations for Lattice Boltzmann methods (LBM) and the Lattice Kinetic Scheme (LKS).

**Main definitions**

- `PaperLib.NumericalAnalysis.LatticeBoltzmann.macroDensity`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.macroPressure`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.macroVelocity`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.macroTemp`: discrete macroscopic moments of particle distributions `f, g : Fin Q → ℝ`.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.coordPartial`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.HasCoordPartialsAt`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.symVelGrad`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.spatialDiv`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.spatialGrad`: Fréchet-based coordinate partial derivatives, differentiability regularity guard, symmetric velocity-gradient tensor, divergence, and gradient on `EuclideanSpace ℝ (Fin d)`.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.lbmHydroEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.lbmThermalEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.lksHydroEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.lksThermalEq`: standard LBM and gradient-augmented LKS hydrodynamic and thermal local equilibrium distributions.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.lksKinematicViscosity`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.lksThermalDiffusivity`: LKS kinematic viscosity and thermal diffusivity functions.

**Main results**

- `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_lbmHydroEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_vel_mul_lbmHydroEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_vel_mul_vel_mul_lbmHydroEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_lbmThermalEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_vel_mul_lbmThermalEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_lksHydroEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_lksHydroEq_eq_of_trace_eq_zero`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_vel_mul_lksHydroEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_vel_mul_vel_mul_lksHydroEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_lksThermalEq`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_vel_mul_lksThermalEq`: full LBM and LKS equilibrium moment theorems for every fourth-order isotropic lattice stencil.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.lksKinematicViscosity_pos_iff`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.lksThermalDiffusivity_pos_iff`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.lksKinematicViscosity_eq_iff`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.lksThermalDiffusivity_eq_iff`: positivity characterizations and unique parameter inversions for LKS viscosity and thermal diffusivity.

**Literature-linked results**

- *theorem, exact match* — Zeroth-, first-, and second-order hydrodynamic/thermal equilibrium moment identities for LBM and divergence-free LKS distributions, plus positivity and inversion of LKS viscosity/diffusivity parameters. (8 declarations; Qian, d'Humières & Lallemand 1992; Inamuro 2002; Succi 2001)

**Sources**: [Succi 2001](https://doi.org/10.1093/oso/9780198503989.001.0001), *The Lattice Boltzmann Equation for Fluid Dynamics and Beyond*; [Qian, d'Humières & Lallemand 1992](https://doi.org/10.1209/0295-5075/17/6/001), *Lattice BGK Models for Navier-Stokes Equation*; [Inamuro 2002](https://doi.org/10.1098/rsta.2001.0942), *A lattice kinetic scheme for incompressible viscous flows with heat transfer*


### Isotropic Lattice Velocity Stencils and Canonical Models

`PaperLib.NumericalAnalysis.FiniteVolume.LatticeBoltzmann.Stencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/LatticeBoltzmann/Stencil.lean) · 29 public theorems · 11 definitions · 914 lines

Reusable quadrature infrastructure for Lattice Boltzmann methods (LBM) and Lattice Kinetic Schemes (LKS) on `EuclideanSpace ℝ (Fin d)` ($d \ge 1$). Defines discrete $DdQq$ velocity quadrature stencils `LatticeStencil d Q`, the fourth-order isotropy mixin `IsIsotropicStencil` at sound speed squared $c_{\mathrm{s}}^2 = 1/3$, tensor-product composition of isotropic stencils, the canonical `d1q3`, `d2q9`, `d3q19`, and `d3q27` lattices with weight positivity, and a sharp counterexample showing that dropping the diagonal weights in `d2q9` preserves zeroth- through third-order moments while violating fourth-order isotropy.

**Main definitions**

- `PaperLib.NumericalAnalysis.LatticeBoltzmann.LatticeStencil`: discrete velocity–weight quadrature pair `(vel, weight)` on `EuclideanSpace ℝ (Fin d)` indexed by `Fin Q`.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.IsIsotropicStencil`: fourth-order isotropy typeclass at sound speed squared $c_{\mathrm{s}}^2 = 1/3$.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.LatticeStencil.tensorProd`: tensor product of quadrature stencils concatenating velocities and multiplying weights.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.d1q3`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.d2q9`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.d3q19`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.d3q27`: canonical one-, two-, and three-dimensional lattice stencils.

**Main results**

- `PaperLib.NumericalAnalysis.LatticeBoltzmann.isIsotropicStencil_def`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.isIsotropicStencil_iff`: unfolding characterizations of fourth-order isotropy.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_weight`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_weight_mul_vel`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_weight_mul_vel_mul_vel`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_weight_mul_vel_three`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.sum_weight_mul_vel_four`: `@[simp]` moment API lemmas for isotropic stencils.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.instIsIsotropicStencilTensorProd`: tensor product of fourth-order isotropic stencils is fourth-order isotropic.
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.instIsIsotropicStencilD1q3`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.instIsIsotropicStencilD2q9`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.instIsIsotropicStencilD3q19`, `PaperLib.NumericalAnalysis.LatticeBoltzmann.instIsIsotropicStencilD3q27`: fourth-order isotropy instances for the canonical lattices, with strict weight positivity (`d1q3_weight_pos`, `d2q9_weight_pos`, `d3q19_weight_pos`, `d3q27_weight_pos`).
- `PaperLib.NumericalAnalysis.LatticeBoltzmann.exists_not_isIsotropicStencil_d2q9Weights`: sharpness witness retaining `d2q9.vel` with weights `(1/3, 1/6, 1/6, 1/6, 1/6, 0, 0, 0, 0)` that satisfies zeroth- through third-order moments yet fails fourth-order isotropy.

**Literature-linked results**

- *theorem, exact match* — Isotropy moment identities up to rank four, strict weight positivity for D1Q3/D2Q9/D3Q19/D3Q27, and sharpness witness showing dropping D2Q9 diagonals breaks fourth-order isotropy. (8 declarations; Qian, d'Humières & Lallemand 1992; Succi 2001)

**Sources**: [Succi 2001](https://doi.org/10.1093/oso/9780198503989.001.0001), *The Lattice Boltzmann Equation for Fluid Dynamics and Beyond*; [Qian, d'Humières & Lallemand 1992](https://doi.org/10.1209/0295-5075/17/6/001), *Lattice BGK Models for Navier-Stokes Equation*


### Uniform Finite-Volume Grids, Lax–Friedrichs Fluxes, and Derivative Selectors

`PaperLib.NumericalAnalysis.FiniteVolume.LaxFriedrichs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/LaxFriedrichs.lean) · 83 public theorems · 15 definitions · 663 lines

Flags: 3 formalization caveats

Reusable 1D finite-volume infrastructure directly on canonical `ℝ`, `ℤ`, `ℕ`, and real vector space carriers (zero proxy structs):

1. **1D uniform cell geometry on $\mathbb{Z}$** (`\label{def:fv-uniform-grid-cfl}`): cell edges `cellLeftEdge`, `cellRightEdge`, cell centers `cellCenter`, exact cell averages `cellAverageInt` on normed real vector spaces, discrete time levels `timePoint`, and cell membership predicate `IsCellIndex` with explicit floor selector `cellIndex` and uniqueness.
2. **Conservative finite-volume updates and exact discrete conservation** (`\label{thm:fv-conservative-telescoping}`): `conservativeUpdate` over arbitrary real modules, integer interval telescoping `sum_Icc_sub_pred_int`, exact discrete conservation over finite index intervals `sum_Icc_conservativeUpdate`, periodic/matching-boundary mass conservation, and constant-state preservation.
3. **Global Lax–Friedrichs numerical flux and CFL stability** (`\label{def:fv-lax-friedrichs}`, `\label{def:fv-uniform-grid-cfl}`): `laxFriedrichsFlux` on arbitrary real modules, consistency `laxFriedrichsFlux_self`, constant-state preservation `conservativeUpdate_laxFriedrichsFlux_const`, explicit CFL time step `cflTimeStep`, and `SatisfiesCFLCondition` with projections, monotonicity, and positive/negative witnesses.
4. **Finite-difference derivative selectors** (`\label{thm:fv-diff-selectors}`): `forwardDiff`, `backwardDiff`, and `centralDiff` on arbitrary real modules, exactness on constant, affine, and quadratic profiles (`centralDiff_quadratic_eq_deriv`), and the minimum-magnitude derivative selector `minAbsDerivSelector` (which, unlike `minmod`, retains the smaller-magnitude one-sided derivative even across opposite signs).

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `cellLeftEdge`, `cellRightEdge`, `cellCenter`, `cellRightEdge_sub_cellLeftEdge`, `cellRightEdge_eq_succ_cellLeftEdge`, `cellLeftEdge_lt_cellRightEdge`, `cellCenter_mem_Ico`, `cellAverageInt`, `cellAverageInt_const`, `dx_smul_cellAverageInt_add_succ`, `timePoint`, `timePoint_zero`, `timePoint_one`, `timePoint_succ`, `IsCellIndex`, `cellIndex`, `isCellIndex_cellIndex`, `eq_cellIndex_of_isCellIndex`, `isCellIndex_one_zero`, `not_isCellIndex_rightEdge`, `not_isCellIndex_one_one_zero`, `conservativeUpdate`, `sum_Icc_sub_pred_int`, `sum_Icc_conservativeUpdate`, `sum_Icc_conservativeUpdate_eq_of_flux_eq`, `conservativeUpdate_const`, `laxFriedrichsFlux`, `laxFriedrichsFlux_self`, `conservativeUpdate_laxFriedrichsFlux_const`, `cflTimeStep`, `cflTimeStep_pos`, `cflTimeStep_mul_eq`, `cflTimeStep_mul_le_dx`, `SatisfiesCFLCondition`, `SatisfiesCFLCondition.div_mul_le`, `satisfiesCFLCondition_cflTimeStep`, `satisfiesCFLCondition_half_one_one_half`, `not_satisfiesCFLCondition_exceed_bound`, `forwardDiff`, `backwardDiff`, `centralDiff`, `backwardDiff_eq_forwardDiff_sub_one`, `centralDiff_eq_avg_forward_backward`, `forwardDiff_const`, `backwardDiff_const`, `centralDiff_const`, `forwardDiff_affine`, `backwardDiff_affine`, `centralDiff_affine`, `centralDiff_quadratic_eq_deriv`, `minAbsDerivSelector`, `abs_minAbsDerivSelector_eq_min`, `abs_minAbsDerivSelector_le_left`, `abs_minAbsDerivSelector_le_right`, `minAbsDerivSelector_self`, `minAbsDerivSelector_zero_left`, `minAbsDerivSelector_zero_right`, `minAbsDerivSelector_forwardDiff_backwardDiff_affine`, `minAbsDerivSelector_forwardDiff_backwardDiff_const`.

**Literature-linked results**

- *theorem, exact match* — Grid partition properties, CFL step admissibility, and exactness of finite-difference and minimum-modulus derivative selectors. (7 declarations; Lax 1954; LeVeque 2002; Godlewski & Raviart 1996)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Lax 1954](https://doi.org/10.1002/cpa.3160070112), *Weak solutions of nonlinear hyperbolic equations and their numerical computation*


### Uniqueness of Subsequential Limits for the 1D Global Lax–Friedrichs Scheme

`PaperLib.NumericalAnalysis.FiniteVolume.LaxFriedrichsConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/LaxFriedrichsConvergence.lean) · 2 public theorems · 0 definitions · 187 lines

Combines Crandall–Majda monotone finite-volume convergence (`NumericalAnalysis.FiniteVolume.tendsto_isKruzkovEntropySolution1D_of_monotoneFV`) with Kružkov's $L^1$ uniqueness theorem (`TauCeti.PDE.kruzkov1D_uniqueness_ae`) to deduce almost-everywhere uniqueness at every $t \ge 0$ of subsequential limits of the bounded-TV global Lax–Friedrichs scheme under subcharacteristic and CFL conditions. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `NumericalAnalysis.FiniteVolume.isKruzkovEntropySolution1D_laxFriedrichs_subseq`: any subsequential a.e. limit of the bounded-TV global Lax–Friedrichs scheme is a 1D Kružkov entropy solution.
- `NumericalAnalysis.FiniteVolume.tendsto_isKruzkovEntropySolution1D_laxFriedrichs_ae_unique`: any two subsequential a.e. limits of the bounded-TV global Lax–Friedrichs scheme agree a.e. at every $t \ge 0$.

**Literature-linked results**

- *theorem, exact match* — Combination of Crandall–Majda monotone convergence and Kružkov L¹ uniqueness proving a.e. uniqueness of global Lax–Friedrichs subsequential limits. (1 declaration; Lax 1954; Kružkov 1970; Crandall & Majda 1980)

**Sources**: [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Lax 1954](https://doi.org/10.1002/cpa.3160070112), *Weak solutions of nonlinear hyperbolic equations and their numerical computation*; [Kružkov 1970](https://doi.org/10.1070/sm1970v010n02abeh002156), *First order quasilinear equations in several independent variables*; [Crandall & Majda 1980](https://doi.org/10.1090/s0025-5718-1980-0551288-3), *Monotone Difference Approximations for Scalar Conservation Laws*


### Flux-Bounded Explicit-Implicit Upwind Advection Solver

`PaperLib.NumericalAnalysis.FiniteVolume.MayBergerStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/MayBergerStep.lean) · 32 public theorems · 2 definitions · 634 lines

Closed-form triangular solver, fixed-point existence and uniqueness, exact weighted discrete mass conservation, and small-cell-independent invariant-domain range preservation for the May–Berger mixed explicit-implicit first-order upwind advection scheme on `singleSmallCellWidth` under standard Lean axioms (S. May and M. J. Berger, *J. Sci. Comput.* 71 (2017), 919–943):

1. **First-order upwind advection flux** (`\label{def:fv-mbstep-upwind-flux}`, `\label{prop:fv-mbstep-upwind-properties}`): `upwindAdvectionFlux`, sign-branch evaluations, diagonal consistency, zero-speed vanishing, orientation reversal `upwindAdvectionFlux_neg`, and numerical-viscosity decomposition `upwindAdvectionFlux_eq_central_sub_viscosity`.
2. **May–Berger advection step** (`\label{def:fv-mbstep-solver}`, `\label{prop:fv-mbstep-cell-formulas}`): decoupled triangular solver `mayBergerAdvectionStep` at `c ≥ 0` and index-reflected extension `σ_k(j) = 2 * k - j` at `c < 0`, cell evaluations on `k - 1`, `k`, `k + 1`, and outer cells, zero-step identity, and constant-state preservation.
3. **Fixed-point existence, uniqueness, and discrete conservation** (`\label{thm:fv-mbstep-fixed-point-conservation}`): `mayBergerAdvectionStep_fixedPoint`, `eq_mayBergerAdvectionStep_of_fixedPoint`, `fixedPoint_iff_eq_mayBergerAdvectionStep`, and exact weighted conservation `sum_Icc_smul_mayBergerAdvectionStep` over `[jMin, jMax]`.
4. **Invariant-domain range preservation and sharpness** (`\label{thm:fv-mbstep-range-preservation}`): `mayBergerAdvectionStep_mem_Icc` under `dt * |c| ≤ h` for all `α > 0`, tiny-cell (`α = 10⁻⁷`) separation from explicit upwind `mayBergerAdvectionStep_smallCell_range_witness`, and Courant-bound necessity `exists_mayBergerAdvectionStep_not_mem_Icc_of_cfl_violated`.

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `upwindAdvectionFlux`, `upwindAdvectionFlux_neg`, `upwindAdvectionFlux_eq_central_sub_viscosity`, `mayBergerAdvectionStep`, `mayBergerAdvectionStep_pred`, `mayBergerAdvectionStep_center`, `mayBergerAdvectionStep_succ`, `mayBergerAdvectionStep_outer`, `mayBergerAdvectionStep_zero_dt`, `mayBergerAdvectionStep_const`, `mayBergerAdvectionStep_fixedPoint`, `eq_mayBergerAdvectionStep_of_fixedPoint`, `fixedPoint_iff_eq_mayBergerAdvectionStep`, `sum_Icc_smul_mayBergerAdvectionStep`, `sum_Icc_smul_mayBergerAdvectionStep_eq_of_flux_eq`, `mayBergerAdvectionStep_mem_Icc`, `mayBergerAdvectionStep_smallCell_range_witness`, `exists_mayBergerAdvectionStep_not_mem_Icc_of_cfl_violated`.

**Literature-linked results**

- *theorem, exact match* — Fixed-point uniqueness, exact weighted discrete conservation, and small-cell-independent invariant-interval range preservation for the May–Berger advection scheme. (6 declarations; May & Berger 2017)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [May & Berger 2017](https://doi.org/10.1007/s10915-016-0326-2), *An Explicit Implicit Scheme for Cut Cells in Embedded Boundary Meshes*


### Monotonicity and Total-Variation Stability of Flux-Bounded Advection

`PaperLib.NumericalAnalysis.FiniteVolume.MayBergerTVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/MayBergerTVD.lean) · 12 public theorems · 2 definitions · 667 lines

Small-cell-independent monotonicity, antitonicity, and total-variation-diminishing (TVD) stability for the May–Berger mixed explicit-implicit first-order upwind advection solver on `singleSmallCellWidth`, together with tiny-cell realizations and sharp Courant–Friedrichs–Lewy counterexamples under standard Lean axioms (S. May and M. J. Berger, *J. Sci. Comput.* 71 (2017), 919–943):

1. **Monotonicity and antitonicity preservation** (`\label{thm:fv-mbtvd-monotonicity}`): nonnegative forward-difference operator representation of `mayBergerAdvectionStep` at `0 ≤ c`, index-reflection duality at `c < 0`, and single-step and `n`-step preservation of `Monotone` and `Antitone` profiles for all `α > 0` up to the background Courant bound `dt * |c| ≤ h`.
2. **Total-variation-diminishing stability independent of `α > 0`** (`\label{thm:fv-mbtvd-tvd}`): exact zero-sum perturbation identity across `[k - 2, k + 1]` relative to explicit background upwind differences, reflection invariance of `HasBoundedDiscreteTV` and `discreteTotalVariation`, and single-step and `n`-step TVD bounds `discreteTotalVariation (mayBergerAdvectionStep c dt h α k u) ≤ discreteTotalVariation u`.
3. **Tiny-cell realization and sharpness of the background Courant bound** (`\label{thm:fv-mbtvd-sharpness}`): concrete `α = 10⁻⁷` monotone TVD realization at `dt * |c| = h / 2` (`mayBergerAdvectionStep_smallCell_tvd_monotone_witness`), and explicit monotone bounded-variation initial data violating both monotonicity and the TVD inequality whenever `h < dt * |c|` (`exists_cfl_exceeded_nonmonotone_tv_increase`, `not_monotone_mayBergerAdvectionStep_of_cfl_exceeded`, `not_tvd_mayBergerAdvectionStep_of_cfl_exceeded`).

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `monotone_mayBergerAdvectionStep`, `antitone_mayBergerAdvectionStep`, `monotone_iterate_mayBergerAdvectionStep`, `antitone_iterate_mayBergerAdvectionStep`, `hasBoundedDiscreteTV_mayBergerAdvectionStep`, `discreteTotalVariation_mayBergerAdvectionStep_le`, `hasBoundedDiscreteTV_iterate_mayBergerAdvectionStep`, `discreteTotalVariation_iterate_mayBergerAdvectionStep_le`, `mayBergerAdvectionStep_smallCell_tvd_monotone_witness`, `exists_cfl_exceeded_nonmonotone_tv_increase`, `not_monotone_mayBergerAdvectionStep_of_cfl_exceeded`, `not_tvd_mayBergerAdvectionStep_of_cfl_exceeded`.

**Literature-linked results**

- *theorem, exact match* — Unconditional small-cell monotonicity, iterated TVD stability under background-grid CFL, and sharp counterexamples when the background CFL limit is exceeded. (8 declarations; May & Berger 2017; Harten 1983)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [May & Berger 2017](https://doi.org/10.1007/s10915-016-0326-2), *An Explicit Implicit Scheme for Cut Cells in Embedded Boundary Meshes*; [Harten 1983](https://doi.org/10.1016/0021-9991(83)90136-5), *High resolution schemes for hyperbolic conservation laws*


### Constrained k-Exact Polynomial Reconstruction on Unstructured Meshes

`PaperLib.NumericalAnalysis.FiniteVolume.MomentReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/MomentReconstruction.lean) · 60 public theorems · 12 definitions · 1,028 lines

Constrained $k$-exact polynomial reconstruction on $d$-dimensional control-volume stencils (Barth and Frederickson, 1990; Ollivier-Gooch and Van Altena, 2002) on `Fin d → ℝ`, `MvPolynomial (Fin d) ℝ`, `MeasureTheory.volume`, and Euclidean Moore–Penrose least-squares operators (`Matrix.pinv`, `Matrix.IsLeastSquaresSol`).

**Main declarations**

- Monomials and moments (`NumericalAnalysis.FiniteVolume`): `shiftedMonomial`, `shiftedMonomialPoly`, `eval_shiftedMonomialPoly`, `shiftedMonomial_zero`, `shiftedMonomial_self_of_pos`, `totalDegree_shiftedMonomialPoly_le`, `cellMonomialMoment`, `meanZeroMonomial`, `kExactConstCoeff`, `kExactRecon`, `kExactReconPoly`, `kExactRecon_eq_constCoeff_add_sum`, `eval_kExactReconPoly`.
- Conservation and symmetry (`NumericalAnalysis.FiniteVolume`): `cellMonomialMoment_zero`, `cellMonomialMoment_eq_zero_of_centralSymm_of_odd`, `cellMonomialMoment_single_eq_zero_of_centralSymm`, `setIntegral_meanZeroMonomial_eq_zero`, `cellAvg_kExactRecon_eq`.
- Stencil system and $k$-exactness (`NumericalAnalysis.FiniteVolume`): `invSqDistWeight`, `invSqDistWeight_pos`, `invSqDistWeight_comm`, `invSqDistWeight_smul`, `kExactMatrix`, `kExactRHS`, `kExact_gaussian_elimination_iff`, `isUnit_transpose_mul_self_kExactMatrix_iff`, `nonConstMultiIndices`, `card_nonConstMultiIndices`, `exists_shiftedMonomialPoly_expansion_of_totalDegree_le`, `kExactRecon_pinv_eq_eval_of_surjOn`, `kExactRecon_pinv_eq_eval_of_totalDegree_le`.
- Rectangular divergence moments and sharpness (`NumericalAnalysis.FiniteVolume`): `setIntegral_prod_Icc_pow_sub_eq_flux_diff`, `setIntegral_shiftedMonomial_rect2D`, `cellMonomialMoment_rect2D`, `finTwoEquivNonConstMultiIndicesOne`, `kExactMatrix_col_zero_and_not_kExact_of_horizSymm`, `exists_collinear_stencil_not_injective_and_not_kExact`, `exists_planar_stencil_injective_and_kExact`.

**Literature-linked results**

- *theorem, exact match* — Exact conservation on the reference cell, normal-equation invertibility, and exact k-exactness of Moore–Penrose least-squares polynomial reconstruction. (6 declarations; Barth & Frederickson 1990; Ollivier-Gooch & Van Altena 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Hesthaven 2018](https://doi.org/10.1137/1.9781611975109), *Numerical Methods for Conservation Laws*; [Barth & Frederickson 1990](https://doi.org/10.2514/6.1990-13), *Higher order solution of the Euler equations on unstructured grids using quadratic reconstruction*; [Ollivier-Gooch & Van Altena 2002](https://doi.org/10.1006/jcph.2002.7159), *A High-Order-Accurate Unstructured Mesh Finite-Volume Scheme for the Advection–Diffusion Equation*; [Barth & Ohlberger 2004](https://doi.org/10.1002/0470091355.ecm010), *Finite Volume Methods: Foundation and Analysis*


### Crandall–Majda Convergence of Monotone Finite-Volume Schemes

`PaperLib.NumericalAnalysis.FiniteVolume.MonotoneConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/MonotoneConvergence.lean) · 1 public theorems · 0 definitions · 365 lines

Using the discrete Crandall–Tartar Kružkov entropy inequality (`discrete_crandall_tartar_entropy_ineq` from `PaperLib.NumericalAnalysis.FiniteVolume.CrandallTartarFlux`) and the discrete-to-continuous entropy residual inequality (`entropy_residual_nonneg` from `PaperLib.NumericalAnalysis.FiniteVolume.EntropyResidual1D`), this module establishes Crandall–Majda convergence of monotone, consistent, locally Lipschitz, bounded-TV three-point finite-volume schemes to 1D Kružkov entropy solutions (`TauCeti.PDE.IsKruzkovEntropySolution1D`).

**Main declarations**

- `NumericalAnalysis.FiniteVolume.tendsto_isKruzkovEntropySolution1D_of_monotoneFV`: Crandall–Majda convergence of bounded-TV monotone finite-volume schemes to `TauCeti.PDE.IsKruzkovEntropySolution1D`.

**Literature-linked results**

- *theorem, exact match* — Crandall–Majda convergence of consistent, monotone, locally Lipschitz, bounded-TV three-point finite-volume schemes to 1D Kružkov entropy solutions. (1 declaration; Crandall & Majda 1980; Kružkov 1970; Godlewski & Raviart 1996)

**Sources**: [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Holden & Risebro 2011](https://doi.org/10.1007/978-3-642-23911-3), *Front Tracking for Hyperbolic Conservation Laws*; [Crandall & Majda 1980](https://doi.org/10.1090/s0025-5718-1980-0551288-3), *Monotone Difference Approximations for Scalar Conservation Laws*; [Kružkov 1970](https://doi.org/10.1070/sm1970v010n02abeh002156), *First order quasilinear equations in several independent variables*


### Van Leer's MC Slope Limiter and Jin–Xin MUSCL TVD Theory

`PaperLib.NumericalAnalysis.FiniteVolume.MusclTVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/MusclTVD.lean) · 31 public theorems · 6 definitions · 736 lines

Reusable second-order finite-volume slope-limiting and total-variation-diminishing (TVD) infrastructure directly on `ℝ` and `ℤ → ℝ`. This module formalizes van Leer's Monotonized Central (MC) slope limiter, Sweby TVD slope admissibility, the Jin–Xin characteristic decomposition and second-order MUSCL conservative flux and time update, Harten's incremental representation, total variation diminishing stability under $\lambda\,\Delta t \le \Delta x / 2$, the discrete maximum principle under $\lambda\,\Delta t \le \Delta x / 4$, and non-vacuity and separation witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `NumericalAnalysis.FiniteVolume.mcLimiterSlope`: van Leer's Monotonized Central (MC) slope limiter via iterated two-argument `minmod`.
- `NumericalAnalysis.FiniteVolume.IsSwebyAdmissibleSlope`: Sweby TVD admissibility predicate for a cell slope in terms of $[0, 2]$-ratios against backward and forward differences.
- `NumericalAnalysis.FiniteVolume.jinXinCharPlus`, `NumericalAnalysis.FiniteVolume.jinXinCharMinus`: forward and backward Jin–Xin characteristic variables $(f(u) \pm \lambda u) / 2$ at local equilibrium.
- `NumericalAnalysis.FiniteVolume.jinXinMusclFlux`: second-order Jin–Xin MUSCL interface flux.
- `NumericalAnalysis.FiniteVolume.jinXinMusclStep`: explicit conservative second-order Jin–Xin MUSCL time update on `ℤ → ℝ`.

**Main results**

- **MC limiter and Sweby admissibility**: `NumericalAnalysis.FiniteVolume.minmod_nest_eq_ite`, `NumericalAnalysis.FiniteVolume.dx_mul_mcLimiterSlope`, `NumericalAnalysis.FiniteVolume.mcLimiterSlope_const`, `NumericalAnalysis.FiniteVolume.mcLimiterSlope_affine`, `NumericalAnalysis.FiniteVolume.mcLimiterSlope_eq_zero_of_extremum`, `NumericalAnalysis.FiniteVolume.isSwebyAdmissibleSlope_zero`, `NumericalAnalysis.FiniteVolume.isSwebyAdmissibleSlope_mcLimiterSlope`.
- **Characteristic monotonicity and MUSCL flux properties**: `NumericalAnalysis.FiniteVolume.jinXinCharPlus_add_jinXinCharMinus`, `NumericalAnalysis.FiniteVolume.jinXinCharPlus_sub_jinXinCharMinus`, `NumericalAnalysis.FiniteVolume.lipschitz_of_subcharacteristic`, `NumericalAnalysis.FiniteVolume.jinXinCharPlus_mono`, `NumericalAnalysis.FiniteVolume.jinXinCharMinus_anti`, `NumericalAnalysis.FiniteVolume.abs_jinXinCharPlus_sub_add_abs_jinXinCharMinus_sub`, `NumericalAnalysis.FiniteVolume.jinXinMusclFlux_const`, `NumericalAnalysis.FiniteVolume.jinXinMusclFlux_zero_slopes`, `NumericalAnalysis.FiniteVolume.jinXinMusclStep_eq_conservativeUpdate`, `NumericalAnalysis.FiniteVolume.jinXinMusclStep_mc_const`, `NumericalAnalysis.FiniteVolume.abs_jinXinMusclFlux_sub_le`.
- **Harten incremental TVD and maximum principle**: `NumericalAnalysis.FiniteVolume.jinXinMusclStep_eq_char_increments`, `NumericalAnalysis.FiniteVolume.jinXinMusclStep_hartenIncremental`, `NumericalAnalysis.FiniteVolume.hasBoundedDiscreteTV_jinXinMusclStep`, `NumericalAnalysis.FiniteVolume.discreteTotalVariation_jinXinMusclStep_le`, `NumericalAnalysis.FiniteVolume.jinXinMusclStep_bounds`.
- **Non-vacuity and separation witnesses**: `NumericalAnalysis.FiniteVolume.isSwebyAdmissibleSlope_witness_affine`, `NumericalAnalysis.FiniteVolume.not_isSwebyAdmissibleSlope_unlimited_jump`.

**Literature-linked results**

- *theorem, exact match* — Affine exactness and Sweby admissibility of the MC limiter, characteristic monotonicity under the subcharacteristic condition, and Harten incremental TVD stability. (8 declarations; van Leer 1979; Sweby 1984; Jin & Xin 1995; Harten 1983)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [van Leer 1977](https://doi.org/10.1016/0021-9991(77)90095-x), *Towards the ultimate conservative difference scheme. IV. A new approach to numerical convection*; [van Leer 1979](https://doi.org/10.1016/0021-9991(79)90145-1), *Towards the ultimate conservative difference scheme. V. A second-order sequel to Godunov's method*; [Sweby 1984](https://doi.org/10.1137/0721062), *High Resolution Schemes Using Flux Limiters for Hyperbolic Conservation Laws*; [Jin & Xin 1995](https://doi.org/10.1002/cpa.3160480303), *The relaxation schemes for systems of conservation laws in arbitrary space dimensions*; [Harten 1983](https://doi.org/10.1016/0021-9991(83)90136-5), *High resolution schemes for hyperbolic conservation laws*


### Nonuniform Finite-Volume Grids, Moving Cells, and Flux Bounding

`PaperLib.NumericalAnalysis.FiniteVolume.NonuniformGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/NonuniformGrid.lean) · 58 public theorems · 6 definitions · 552 lines

Flags: 3 formalization caveats

Reusable one-dimensional finite-volume infrastructure on canonical integer grids `ℤ`, real edge sequences `ℤ → ℝ`, Bochner-integrable profiles `ℝ → E`, and real modules `[AddCommGroup E] [Module ℝ E]` for nonuniform meshes, time-varying or newly created grid cells, and explicit-implicit flux bounding under standard Lean axioms:

1. **Nonuniform Bochner cell averages** (`\label{def:fv-nonuniform-cell-average}`, `\label{prop:fv-nonuniform-cell-average}`): `nonuniformCellAverageInt`, width scaling, constant preservation, two-cell additivity, and uniform-grid specialization.
2. **Fixed nonuniform updates** (`\label{def:fv-nonuniform-moving-update}`, `\label{thm:fv-nonuniform-moving-conservation}`): `nonuniformUpdate`, constant-state and uniform-grid (`conservativeUpdate`) reductions, and weighted conservation.
3. **Moving and newly created cells** (`\label{def:fv-nonuniform-moving-update}`, `\label{thm:fv-nonuniform-moving-conservation}`): `movingGridUpdate` from `hOld` to `hNew` (including newly created cells with `hOld j = 0`), stationary reduction, and conservation.
4. **Single-small-cell grid & flux bounding** (`\label{def:fv-nonuniform-flux-bounding}`, `\label{thm:fv-nonuniform-flux-bounded-conservation}`): `singleSmallCellWidth`, interface-indexed `fluxBoundedIndexedFlux` and uniform `fluxBoundedInterfaceFlux`, coupled triple updates, global conservation over intervals enclosing `[k - 1, k + 1]`, and witnesses.

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `nonuniformCellAverageInt`, `nonuniformUpdate`, `movingGridUpdate`, `singleSmallCellWidth`, `fluxBoundedIndexedFlux`, `fluxBoundedInterfaceFlux`, `width_smul_nonuniformCellAverageInt_add_succ`, `nonuniformCellAverageInt_uniform_eq_cellAverageInt`, `sum_Icc_smul_nonuniformUpdate`, `sum_Icc_smul_movingGridUpdate`, `sum_Icc_smul_nonuniformUpdate_fluxBoundedIndexed`, `sum_Icc_smul_movingGridUpdate_fluxBoundedIndexed`, `sum_Icc_smul_nonuniformUpdate_fluxBounded`, `sum_Icc_smul_movingGridUpdate_fluxBounded`, `movingGridUpdate_createdCell_conservation_witness`, `exists_nonconservation_without_fluxBounding`.

**Literature-linked results**

- *theorem, exact match* — Weighted mass conservation on nonuniform and moving grids and exact conservation restoration under flux bounding across cut cells. (6 declarations; May & Berger 2017; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [May & Berger 2017](https://doi.org/10.1007/s10915-016-0326-2), *An Explicit Implicit Scheme for Cut Cells in Embedded Boundary Meshes*


### Third-Order Parabolic Reconstruction, Desingularization, and Entropy-Fix Splitting

`PaperLib.NumericalAnalysis.FiniteVolume.ParabolicRecon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/ParabolicRecon.lean) · 161 public theorems · 12 definitions · 1,118 lines

Reusable finite-volume and residual-distribution analytical primitives directly on canonical real modules `[AddCommGroup E] [Module ℝ E]` and `ℝ`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Parabolic cell-average basis and interpolant**: `parabBasisLeft`, `parabBasisCenter`, `parabBasisRight`, partition of unity, moments `(0, 1, 0)`, derivatives, and `parabRecon` with dyadic evaluations (`1/2`, `1/4`, `3/4`), linearity, constant and quadratic reproduction, unit-interval average conservation, cubic sharpness, and duality with `Quadrature.simpsonAvg`.
2. **Parabolic derivative stencils**: `parabDerivLeft`, `parabDerivRight`, `parabDerivCenter`, linearity, affine and quadratic derivative exactness, agreement with `deriv (parabRecon ...)`, and cubic truncation sharpness.
3. **Threshold quotient desingularization**: `desingularize`, numerator linearity, product recovery `mul_desingularize_of_le`, sharp uniform bound `abs_desingularize_le`, and non-negativity.
4. **Smooth rational diffusion switch**: `smoothSwitch`, range `[0, 1)`, complementarity `one_sub_smoothSwitch`, monomial bound `smoothSwitch_le_pow` (under `0 ≤ C * η` and `Even m`), continuity, strict monotonicity on `[0, ∞)`, and limits at `0` and `+∞`.
5. **Harten–Yee entropy-fix modulus and upwind split weights**: `hartenYeeAbs`, `upwindWeightPos`, `upwindWeightNeg` with continuity, positivity `δ / 2 ≤ hartenYeeAbs δ lam`, vanishing characterization, simplex partition in `[0, 1]`, flux-splitting identities, and exact recovery of `max lam 0 / lam` and `min lam 0 / lam` outside `[-δ, δ]`.

**Main definitions**

- `NumericalAnalysis.FiniteVolume.parabBasisLeft`, `NumericalAnalysis.FiniteVolume.parabBasisCenter`, `NumericalAnalysis.FiniteVolume.parabBasisRight`, `NumericalAnalysis.FiniteVolume.parabRecon`: quadratic point-average basis and third-order parabolic interpolant on `[0, 1]`.
- `NumericalAnalysis.FiniteVolume.parabDerivLeft`, `NumericalAnalysis.FiniteVolume.parabDerivRight`, `NumericalAnalysis.FiniteVolume.parabDerivCenter`: three-point parabolic endpoint and centered midpoint derivative stencils.
- `NumericalAnalysis.FiniteVolume.desingularize`: threshold quotient desingularization.
- `NumericalAnalysis.FiniteVolume.smoothSwitch`: rational smooth numerical diffusion switch `(C * η) ^ m / (1 + (C * η) ^ m)`.
- `NumericalAnalysis.FiniteVolume.hartenYeeAbs`, `NumericalAnalysis.FiniteVolume.upwindWeightPos`, `NumericalAnalysis.FiniteVolume.upwindWeightNeg`: Harten–Yee entropy-fix modulus and regularized upwind split weights.

**Main results**

- `parabBasis_sum_eq_one`, `integral_parabBasisLeft`, `integral_parabBasisCenter`, `integral_parabBasisRight`, `parabRecon_quadratic`, `integral_parabRecon`, `simpsonAvg_midpoint_recovery`, `parabRecon_simpsonAvg_half`, `simpson_combination_parabRecon_half`.
- `avg_parabDerivLeft_parabDerivRight`, `parabDerivLeft_quadratic`, `parabDerivCenter_quadratic`, `parabDerivRight_quadratic`, `deriv_parabRecon_zero`, `deriv_parabRecon_half`, `deriv_parabRecon_one`.
- `mul_desingularize_of_le`, `abs_desingularize_le`, `desingularize_nonneg`.
- `smoothSwitch_nonneg`, `smoothSwitch_lt_one`, `one_sub_smoothSwitch`, `smoothSwitch_le_pow`, `strictMonoOn_smoothSwitch`, `tendsto_smoothSwitch_nhds_zero`, `tendsto_smoothSwitch_atTop`.
- `half_le_hartenYeeAbs`, `abs_le_hartenYeeAbs`, `hartenYeeAbs_eq_zero_iff`, `continuous_hartenYeeAbs`, `upwindWeightPos_add_upwindWeightNeg`, `upwindWeightPos_nonneg`, `upwindWeightPos_le_one`, `upwindWeightPos_eq_max_div`, `upwindWeightNeg_eq_min_div`, `continuous_upwindWeightPos`, `continuous_upwindWeightNeg`.

**Literature-linked results**

- *theorem, exact match* — Partition of unity and exact cell-average moments of the parabolic active-flux basis and continuity/partition identities for Harten–Yee upwind splitting. (8 declarations; Colella & Woodward 1984; Eymann & Roe 2011; Yee 1987)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Hesthaven 2018](https://doi.org/10.1137/1.9781611975109), *Numerical Methods for Conservation Laws*; [Colella & Woodward 1984](https://doi.org/10.1016/0021-9991(84)90143-8), *The Piecewise Parabolic Method (PPM) for gas-dynamical simulations*; [Eymann & Roe 2011](https://doi.org/10.2514/6.2011-382), *Active Flux Schemes*; [Abgrall 2022](https://doi.org/10.1007/s42967-021-00175-w), *A Combination of Residual Distribution and the Active Flux Formulations or a New Class of Schemes That Can Combine Several Writings of the Same Hyperbolic Problem: Application to the 1D Euler Equations*; [Yee 1987](https://doi.org/10.1016/0021-9991(87)90049-0), *Construction of explicit and implicit symmetric TVD schemes and their applications*; [Harten 1983](https://doi.org/10.1016/0021-9991(83)90136-5), *High resolution schemes for hyperbolic conservation laws*


### Path-Conservative Central-Upwind Schemes, Exact Nonconservative Quadrature, and Invariance

`PaperLib.NumericalAnalysis.FiniteVolume.PathConservative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/PathConservative.lean) · 80 public theorems · 12 definitions · 1,042 lines

This module develops finite-volume and time-integration theory for multidimensional path-conservative central-upwind (PCCU) schemes on real vector spaces (`[AddCommGroup E] [Module ℝ E]`, `[NormedAddCommGroup E] [NormedSpace ℝ E]`), `ℝ`, and `Fin n → ℝ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `NumericalAnalysis.FiniteVolume.reconEast`, `NumericalAnalysis.FiniteVolume.reconWest`, `NumericalAnalysis.FiniteVolume.reconNorth`, `NumericalAnalysis.FiniteVolume.reconSouth`: East, West, North, and South cell-interface reconstructions from cell-center states and slopes.
- `NumericalAnalysis.FiniteVolume.linearCellRecon1D`, `NumericalAnalysis.FiniteVolume.linearCellRecon2D`, `NumericalAnalysis.FiniteVolume.linearPath`: 1D/2D affine cell reconstructions and unit-interval linear segment path.
- `NumericalAnalysis.FiniteVolume.affineRatioCellQuad`, `NumericalAnalysis.FiniteVolume.affineRatioPathQuad`: exact logarithmic quadrature formulas for ratios of affine cell reconstructions and linear paths.
- `NumericalAnalysis.FiniteVolume.pccuDirBalance`, `NumericalAnalysis.FiniteVolume.pccuRHS2D`: directional and 2D semi-discrete path-conservative central-upwind balance operators.
- `NumericalAnalysis.FiniteVolume.shuOsherRK3Step`: optimal 3-stage, 3rd-order SSP Shu–Osher Runge–Kutta time-step operator.

**Main results**

- **Affine reconstruction & path derivatives**: midpoint/jump identities, uniform-grid edge identities, `ℝ`-linear map equivariance, and exact derivatives `hasDerivAt_linearCellRecon1D`, `hasDerivAt_linearPath`.
- **Exact polynomial and logarithmic nonconservative quadrature**: `intervalIntegral_linearCellRecon1D`, `intervalIntegral_mul_linearCellRecon1D`, `intervalIntegral_dot_linearCellRecon1D` (with uniform-grid `_cell` wrappers), `intervalIntegral_linearPath`, `intervalIntegral_mul_linearPath`, `intervalIntegral_dot_linearPath`, exact ratio quadratures `intervalIntegral_div_linearCellRecon1D` and `intervalIntegral_div_linearPath`, and removable-singularity continuity `tendsto_affineRatioCellQuad_zero`, `tendsto_affineRatioPathQuad_self`.
- **Central-upwind flux bridge & PCCU linear invariance**: `map_hllStarFlux`, `map_hllStarFlux_eq_zero`, the sharp wave-speed-enclosed advection bound `abs_hllStarFlux_advection_le`, well-balanced vanishing (`pccuDirBalance_eq_zero`, `pccuRHS2D_eq_zero`), and `ℝ`-linear map equivariance (`map_pccuDirBalance`, `map_pccuRHS2D`, `map_pccuDirBalance_eq_zero`, `map_pccuRHS2D_eq_zero`).
- **SSP Runge–Kutta subspace invariance & ODE zero-invariance**: `forwardEulerStep_mem_submodule`, `shuOsherStages_mem_submodule`, `shuOsherRK3Step_mem_submodule`, `iterate_shuOsherRK3Step_mem_submodule`, continuous-time dyadic mean-value zero-invariance `eq_zero_of_hasDerivWithinAt_abs_le` and `eq_zero_of_hasDerivWithinAt_abs_le_fintype`, and initial-value sharpness `exists_nonzero_of_hasDerivWithinAt_abs_le_without_init`.

**Literature-linked results**

- *theorem, exact match* — Exact path-integral quadratures, linear-involution preservation of the 2D PCCU operator, and invariance of linear subspaces under SSP-RK3 time integration. (8 declarations; Parés 2006; Castro Díaz, Kurganov & Morales de Luna 2019; Gottlieb, Shu & Tadmor 2001)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Parés 2006](https://doi.org/10.1137/050628052), *Numerical methods for nonconservative hyperbolic systems: a theoretical framework*; [Castro, Morales de Luna & Parés 2017](https://doi.org/10.1016/bs.hna.2016.10.002), *Well-Balanced Schemes and Path-Conservative Numerical Methods*; [Castro Díaz, Kurganov & Morales de Luna 2019](https://doi.org/10.1051/m2an/2018077), *Path-conservative central-upwind schemes for nonconservative hyperbolic systems*; [Dal Maso, LeFloch & Murat 1995](https://openalex.org/W115528814), *Definition and weak stability of nonconservative products*; [Gottlieb, Shu & Tadmor 2001](https://doi.org/10.1137/s003614450036757x), *Strong Stability-Preserving High-Order Time Discretization Methods*


### Dal Maso–LeFloch–Murat Path Families and Nonconservative Products

`PaperLib.NumericalAnalysis.FiniteVolume.PathConservative.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/PathConservative/Defs.lean) · 31 public theorems · 7 definitions · 805 lines

Reusable mathematical infrastructure for nonconservative hyperbolic systems $\partial_t \mathbf{u} + \mathcal{A}(\mathbf{u})\,\partial_x \mathbf{u} = 0$ directly on `Fin N → ℝ` and `Matrix (Fin N) (Fin N) ℝ`:

1. **DLM path families** (`IsDLMPathFamily`, `straightSegmentPath`, `isDLMPathFamily_straightSegmentPath_of_convex`): Lipschitz-continuous path families connecting states in $\Omega \subseteq \mathbb{R}^N$ satisfying endpoint and diagonal-stationarity axioms.
2. **Nonconservative path integrals and dashed integrals** (`ncPathIntegral`, `ncDashedIntegral`, `IsGeneralizedRankineHugoniot`): Dal Maso–LeFloch–Murat integral along a path $\Phi$, generalized Rankine–Hugoniot jump condition, and vanishing on identical states.
3. **Conservative path independence and nonconservative path dependence**: when $\mathcal{A}(\mathbf{w}) = DF(\mathbf{w})$ on $\Omega$ (`ncPathIntegral_eq_sub_of_fderiv`), the DLM path integral depends only on endpoints (`F uR - F uL`) for every $C^1$ DLM path; conversely, `ncPathIntegral_path_dependent_example` exhibits a concrete $2 \times 2$ nonconservative system where two valid DLM path families yield distinct integrals.
4. **Parabolic regularization and viscous profiles**: `IsParabolicRegularizationSol`, `IsViscousProfileODE`, `isViscousProfileODE_iff_travelingWave`, and `rankineHugoniot_of_viscousProfile_conservative`.

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteVolume.IsDLMPathFamily`, `PaperLib.NumericalAnalysis.FiniteVolume.isDLMPathFamily_def`, `PaperLib.NumericalAnalysis.FiniteVolume.isDLMPathFamily_iff`, `PaperLib.NumericalAnalysis.FiniteVolume.straightSegmentPath`, `PaperLib.NumericalAnalysis.FiniteVolume.straightSegmentPath_def`, `PaperLib.NumericalAnalysis.FiniteVolume.isDLMPathFamily_straightSegmentPath_of_convex`, `PaperLib.NumericalAnalysis.FiniteVolume.isDLMPathFamily_straightSegmentPath_univ`, `PaperLib.NumericalAnalysis.FiniteVolume.ncPathIntegral`, `PaperLib.NumericalAnalysis.FiniteVolume.ncPathIntegral_def`, `PaperLib.NumericalAnalysis.FiniteVolume.ncPathIntegral_self`, `PaperLib.NumericalAnalysis.FiniteVolume.ncPathIntegral_straightSegmentPath`, `PaperLib.NumericalAnalysis.FiniteVolume.ncDashedIntegral`, `PaperLib.NumericalAnalysis.FiniteVolume.ncDashedIntegral_def`, `PaperLib.NumericalAnalysis.FiniteVolume.IsGeneralizedRankineHugoniot`, `PaperLib.NumericalAnalysis.FiniteVolume.isGeneralizedRankineHugoniot_iff`, `PaperLib.NumericalAnalysis.FiniteVolume.ncPathIntegral_eq_sub_of_fderiv`, `PaperLib.NumericalAnalysis.FiniteVolume.linear_functional_ncPathIntegral_eq_sub`, `PaperLib.NumericalAnalysis.FiniteVolume.ncPathIntegral_path_dependent_example`, `PaperLib.NumericalAnalysis.FiniteVolume.IsParabolicRegularizationSol`, `PaperLib.NumericalAnalysis.FiniteVolume.IsViscousProfileODE`, `PaperLib.NumericalAnalysis.FiniteVolume.isViscousProfileODE_iff_travelingWave`, `PaperLib.NumericalAnalysis.FiniteVolume.rankineHugoniot_of_viscousProfile_conservative`.

**Literature-linked results**

- *theorem, exact match* — Establishes the formal characterizations, bounds, and theorems for Dal Maso–LeFloch–Murat (DLM) Lipschitz path families, nonconservative Borel measure products, and generalized Rankine–Hugoniot conditions. (31 declarations; Dal Maso, LeFloch & Murat 1995; Parés 2006)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Dal Maso, LeFloch & Murat 1995](https://openalex.org/W115528814), *Definition and weak stability of nonconservative products*; [Parés 2006](https://doi.org/10.1137/050628052), *Numerical methods for nonconservative hyperbolic systems: a theoretical framework*


### Path-Conservative Fluctuations, Toumi–Roe Linearizations, and Rusanov Schemes

`PaperLib.NumericalAnalysis.FiniteVolume.PathConservative.Fluctuations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/PathConservative/Fluctuations.lean) · 43 public theorems · 15 definitions · 798 lines

Flags: 2 formalization caveats

Reusable theory of Parés (2006) path-conservative finite-volume schemes, conservative flux equivalences, Toumi (1992) Roe linearizations, spectral positive/negative splittings, and path-conservative Rusanov fluctuations on `Fin N → ℝ` and `Matrix (Fin N) (Fin N) ℝ`:

1. **Path-conservative fluctuations and updates** (`IsPathConservativeFluctuation`, `pathConservativeUpdate`, `pathConservativeUpdate_const`): consistency `D⁻ u u = D⁺ u u = 0` and path compatibility `D⁻ uL uR + D⁺ uL uR = ncPathIntegral A Φ uL uR`.
2. **Conservative equivalence & conserved-functional telescoping**: `conservative_of_pathConservative`, `pathConservativeUpdate_eq_conservativeUpdate`, and `sum_Icc_linear_functional_pathConservativeUpdate` for conserved scalar combinations $\boldsymbol{\alpha} \cdot \mathbf{u}$.
3. **Godunov path-conservative fluctuations** (`godunovFluctuationMinus`, `godunovFluctuationPlus`, `isPathConservativeFluctuation_godunov_of_additive`).
4. **Toumi–Roe linearizations and spectral splitting** (`IsRoeLinearization`, `spectralMatrix`, `roePosPart`, `roeNegPart`, `roePosPart_add_roeNegPart`, basis-independence theorems `roePosPart_eq_of_hasRealEigenDecomp` / `roeNegPart_eq_of_hasRealEigenDecomp`, `roeFluctuationMinus`, `roeFluctuationPlus`, `isPathConservativeFluctuation_roe`, `roeFluctuation_upwind_of_shock`).
5. **Path-conservative Rusanov fluctuations** (`maxAbsEigenvalue`, `rusanovFluctuationMinus`, `rusanovFluctuationPlus`, `isPathConservativeFluctuation_rusanov`, `rusanovNumericalFlux_eq_laxFriedrichsFlux`).

**Main declarations**

- `PaperLib.NumericalAnalysis.FiniteVolume.IsPathConservativeFluctuation`, `PaperLib.NumericalAnalysis.FiniteVolume.pathConservativeUpdate`, `PaperLib.NumericalAnalysis.FiniteVolume.pathConservativeUpdate_const`, `PaperLib.NumericalAnalysis.FiniteVolume.fluxOfPathConservative`, `PaperLib.NumericalAnalysis.FiniteVolume.conservative_of_pathConservative`, `PaperLib.NumericalAnalysis.FiniteVolume.pathConservativeUpdate_eq_conservativeUpdate`, `PaperLib.NumericalAnalysis.FiniteVolume.sum_Icc_linear_functional_pathConservativeUpdate`, `PaperLib.NumericalAnalysis.FiniteVolume.godunovFluctuationMinus`, `PaperLib.NumericalAnalysis.FiniteVolume.godunovFluctuationPlus`, `PaperLib.NumericalAnalysis.FiniteVolume.isPathConservativeFluctuation_godunov_of_additive`, `PaperLib.NumericalAnalysis.FiniteVolume.HasRealEigenDecomp`, `PaperLib.NumericalAnalysis.FiniteVolume.IsRoeLinearization`, `PaperLib.NumericalAnalysis.FiniteVolume.spectralMatrix`, `PaperLib.NumericalAnalysis.FiniteVolume.spectralMatrix_add`, `PaperLib.NumericalAnalysis.FiniteVolume.spectralMatrix_comp_mulVec_of_eigenvector`, `PaperLib.NumericalAnalysis.FiniteVolume.spectralMatrix_comp_eq_of_hasRealEigenDecomp`, `PaperLib.NumericalAnalysis.FiniteVolume.roePosPart`, `PaperLib.NumericalAnalysis.FiniteVolume.roeNegPart`, `PaperLib.NumericalAnalysis.FiniteVolume.roePosPart_add_roeNegPart`, `PaperLib.NumericalAnalysis.FiniteVolume.roePosPart_eq_of_hasRealEigenDecomp`, `PaperLib.NumericalAnalysis.FiniteVolume.roeNegPart_eq_of_hasRealEigenDecomp`, `PaperLib.NumericalAnalysis.FiniteVolume.roePosPart_mulVec_col`, `PaperLib.NumericalAnalysis.FiniteVolume.roeNegPart_mulVec_col`, `PaperLib.NumericalAnalysis.FiniteVolume.roeFluctuationMinus`, `PaperLib.NumericalAnalysis.FiniteVolume.roeFluctuationPlus`, `PaperLib.NumericalAnalysis.FiniteVolume.isPathConservativeFluctuation_roe`, `PaperLib.NumericalAnalysis.FiniteVolume.roeFluctuation_upwind_of_shock`, `PaperLib.NumericalAnalysis.FiniteVolume.maxAbsEigenvalue`, `PaperLib.NumericalAnalysis.FiniteVolume.rusanovFluctuationMinus`, `PaperLib.NumericalAnalysis.FiniteVolume.rusanovFluctuationPlus`, `PaperLib.NumericalAnalysis.FiniteVolume.isPathConservativeFluctuation_rusanov`, `PaperLib.NumericalAnalysis.FiniteVolume.rusanovNumericalFlux_eq_laxFriedrichsFlux`.

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Parés 2006](https://doi.org/10.1137/050628052), *Numerical methods for nonconservative hyperbolic systems: a theoretical framework*; [Toumi 1992](https://doi.org/10.1016/0021-9991(92)90378-c), *A weak formulation of Roe's approximate Riemann solver*; [Castro, Morales de Luna & Parés 2017](https://doi.org/10.1016/bs.hna.2016.10.002), *Well-Balanced Schemes and Path-Conservative Numerical Methods*; [Muñoz-Ruiz & Parés 2010](https://doi.org/10.1007/s10915-010-9425-7), *On the Convergence and Well-Balanced Property of Path-Conservative Numerical Schemes for Systems of Balance Laws*


### Polytopal Space-Time Discretization Error Bounds

`PaperLib.NumericalAnalysis.FiniteVolume.PolytopalDiscretization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/PolytopalDiscretization.lean) · 7 public theorems · 0 definitions · 1,354 lines

Reusable Layer 3 space-time slab discretization error estimates for conservative finite-volume schemes on shape-regular polytopal partitions of `Fin d → ℝ`, separating the temporal summation-by-parts error (`temporal_discretization_error`) and spatial cell-averaged flux divergence error (`spatial_divergence_error`) from the main Shi–Shu Lax–Wendroff theorem.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.sum_cells_eq_integral`
- `NumericalAnalysis.FiniteVolume.sum_cell_volume_le`
- `NumericalAnalysis.FiniteVolume.temporal_discretization_error`
- `NumericalAnalysis.FiniteVolume.spatial_divergence_error`

**Literature-linked results**

- *theorem, exact match* — Temporal summation-by-parts and spatial flux-divergence discretization error bounds on polytopal meshes. (6 declarations; Shi & Shu 2018; Eymard, Gallouët & Herbin 2000; Lax & Wendroff 1960)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Shi & Shu 2018](https://doi.org/10.1016/j.compfluid.2017.06.018), *On local conservation of numerical methods for conservation laws*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Lax & Wendroff 1960](https://doi.org/10.1002/cpa.3160130205), *Systems of conservation laws*


### Shi–Shu Polytopal Lax–Wendroff Weak Convergence Theorem

`PaperLib.NumericalAnalysis.FiniteVolume.PolytopalLaxWendroff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/PolytopalLaxWendroff.lean) · 4 public theorems · 0 definitions · 1,499 lines

This module proves the multidimensional **Shi–Shu (2018) polytopal Lax–Wendroff weak convergence theorem** (`tendsto_isWeakConservationSolution_of_conservativeScheme`) on canonical Euclidean coordinate spaces `Fin d → ℝ`, building on the weak-solution and cell Gauss–Green foundations in `PaperLib.NumericalAnalysis.FiniteVolume.WeakConservation` and the local $L^1$ cell-oscillation bounds in `PaperLib.NumericalAnalysis.FiniteVolume.PolytopalOscillation`.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.tendsto_isWeakConservationSolution_of_l1OscillationFlux`
- `NumericalAnalysis.FiniteVolume.tendsto_isWeakConservationSolution_of_conservativeScheme`
- `NumericalAnalysis.FiniteVolume.isWeakConservationSolution_const_of_uniformGrid2D`
- `NumericalAnalysis.FiniteVolume.exists_oscillatory_spike_counterexample`

**Literature-linked results**

- *theorem, exact match* — Shi–Shu multidimensional Lax–Wendroff weak convergence on shape-regular polytopal meshes and oscillatory-spike sharpness witness. (4 declarations; Shi & Shu 2018; Lax & Wendroff 1960; Eymard, Gallouët & Herbin 2000)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Shi & Shu 2018](https://doi.org/10.1016/j.compfluid.2017.06.018), *On local conservation of numerical methods for conservation laws*; [Lax & Wendroff 1960](https://doi.org/10.1002/cpa.3160130205), *Systems of conservation laws*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*


### Cell-Average Oscillation and Polytopal Finite-Volume Helpers

`PaperLib.NumericalAnalysis.FiniteVolume.PolytopalOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/PolytopalOscillation.lean) · 13 public theorems · 2 definitions · 1,281 lines

Flags: 1 formalization caveat

Reusable Layer 3 finite-volume discretization primitives (`cellAvg`, `piecewiseTimeApprox`) and analytical $L^1$ cell-oscillation estimates on shape-regular polytopal partitions of `Fin d → ℝ`, supporting the Shi–Shu (2018) polytopal Lax–Wendroff weak convergence theorem.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.cellAvg`, `NumericalAnalysis.FiniteVolume.cellAvg_def`, `NumericalAnalysis.FiniteVolume.cellAvg_zero`, `NumericalAnalysis.FiniteVolume.cellAvg_const`, `NumericalAnalysis.FiniteVolume.piecewiseTimeApprox`, `NumericalAnalysis.FiniteVolume.piecewiseTimeApprox_def`, `NumericalAnalysis.FiniteVolume.piecewiseTimeApprox_eq_of_mem_Ico`, `NumericalAnalysis.FiniteVolume.sum_temporal_ibp`, `NumericalAnalysis.FiniteVolume.sum_involution_antisym`,
- `NumericalAnalysis.FiniteVolume.volume_real_closedBall_pi`, `NumericalAnalysis.FiniteVolume.abs_cellAvg_le`, `NumericalAnalysis.FiniteVolume.cellAvg_swap_error`, `NumericalAnalysis.FiniteVolume.tendsto_prod_l1_spatial_osc_zero`, `NumericalAnalysis.FiniteVolume.cell_l1_oscillation_bound`.

**Literature-linked results**

- *theorem, exact match* — Discrete temporal summation by parts, antisymmetric face-flux cancellation, and L¹ cell-oscillation estimates for polytopal schemes. (5 declarations; Shi & Shu 2018; Eymard, Gallouët & Herbin 2000)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Shi & Shu 2018](https://doi.org/10.1016/j.compfluid.2017.06.018), *On local conservation of numerical methods for conservation laws*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*


### HLL / HLLC Approximate Riemann Solvers and Godunov's Order-Barrier Theorem

`PaperLib.NumericalAnalysis.FiniteVolume.RiemannSolver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/RiemannSolver.lean) · 52 public theorems · 8 definitions · 821 lines

Reusable finite-volume Riemann-solver and linear-advection stencil theory directly on canonical real vector spaces (`[AddCommGroup E] [Module ℝ E]`) and `ℤ → ℝ` (zero proxy structs):

1. **Harten–Lax–van Leer (HLL) two-wave Riemann solver**: intermediate integral-average state `hllState`, intermediate flux `hllStarFlux`, full piecewise numerical flux `hllFlux`, Rankine–Hugoniot jump identities across both bounding waves (`hllStarFlux_sub_left`, `hllStarFlux_sub_right`) and uniqueness (`eq_hllState_and_hllStarFlux_of_rankineHugoniot`), diagonal consistency (`hllState_self`, `hllStarFlux_self`, `hllFlux_self`), wave-boundary continuity (`hllStarFlux_zero_left`, `hllStarFlux_zero_right`), exact reflection anti-symmetry (`hllStarFlux_reverse`, `hllFlux_reverse`), reduction to the Lax–Friedrichs / Rusanov flux (`hllStarFlux_symm`, `hllFlux_symm_eq_laxFriedrichsFlux`, `hllFlux_symm_eq_rusanovFlux`), Bouchut–Toro convex-combination decomposition (`hllState_eq_convex_comb`), and scalar invariant-domain bounds (`hllState_mem_Icc_min_max`).
2. **Harten–Lax–van Leer–Contact (HLLC) three-wave Riemann solver**: star-region Rankine–Hugoniot flux `hllcStarFlux`, three-wave numerical flux `hllcFlux`, wave-jump identity (`hllcStarFlux_rankineHugoniot`), diagonal consistency (`hllcFlux_self`), integral-consistency equivalence with the contact Rankine–Hugoniot jump (`hllc_integral_consistency_iff_contact_rankineHugoniot`), collapse to HLL when `uStarL = uStarR` (`hllcStarFlux_eq_hllStarFlux_of_integral_consistency`, `hllcFlux_eq_hllFlux_of_integral_consistency`), and exact reflection anti-symmetry (`hllcFlux_reverse`).
3. **Godunov's order-barrier theorem for linear finite-stencil schemes on `ℤ → ℝ`**: linear finite-stencil update `linearStencilStep`, monotonicity predicate `IsMonotoneLinearStencil` (with positive/negative witnesses and equivalence `isMonotoneLinearStencil_iff_nonneg`), second-order advection consistency predicate `IsSecondOrderAdvectionStencil` (with Lax–Wendroff positive witness and first-order upwind negative witness), the unit-sum TVD equivalence on `ℤ → ℝ` (`isTVD_iff_nonneg_of_sum_eq_one`, `isTVD_iff_isMonotoneLinearStencil_of_sum_eq_one`), **Godunov's order-barrier theorem** (`godunov_order_barrier`, `not_monotone_and_secondOrder_of_mem_Ioo`), and its **TVD order-barrier corollary** (`godunov_tvd_order_barrier`).

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `hllState`, `hllState_def`, `hllStarFlux`, `hllStarFlux_def`, `hllFlux`, `hllFlux_def`, `hllFlux_of_nonneg_left`, `hllFlux_of_nonpos_right`, `hllFlux_of_neg_of_pos`, `smul_hllState`, `smul_hllStarFlux`, `hllStarFlux_sub_left`, `hllStarFlux_sub_right`, `eq_hllState_and_hllStarFlux_of_rankineHugoniot`, `hllState_self`, `hllStarFlux_self`, `hllFlux_self`, `hllStarFlux_zero_left`, `hllStarFlux_zero_right`, `hllStarFlux_reverse`, `hllFlux_reverse`, `hllStarFlux_symm`, `hllFlux_symm_eq_laxFriedrichsFlux`, `hllFlux_symm_eq_rusanovFlux`, `laxFriedrichsFlux_eq_rusanovFlux`, `hllState_eq_convex_comb`, `hllState_mem_Icc_min_max`, `hllcStarFlux`, `hllcStarFlux_def`, `hllcFlux`, `hllcFlux_def`, `hllcStarFlux_rankineHugoniot`, `hllcStarFlux_self`, `hllcStarFlux_zero_speed`, `hllcStarFlux_reverse`, `hllcFlux_self`, `hllcStarFlux_eq_hllStarFlux_of_integral_consistency`, `hllc_integral_consistency_iff_contact_rankineHugoniot`, `hllcFlux_eq_hllFlux_of_integral_consistency`, `hllcFlux_reverse`, `linearStencilStep`, `linearStencilStep_def`, `IsMonotoneLinearStencil`, `isMonotoneLinearStencil_def`, `isMonotoneLinearStencil_iff`, `isMonotoneLinearStencil_upwind`, `not_isMonotoneLinearStencil_laxWendroff_half`, `isMonotoneLinearStencil_iff_nonneg`, `IsSecondOrderAdvectionStencil`, `isSecondOrderAdvectionStencil_def`, `isSecondOrderAdvectionStencil_iff`, `isSecondOrderAdvectionStencil_laxWendroff`, `not_isSecondOrderAdvectionStencil_upwind_half`, `godunov_order_barrier`, `not_monotone_and_secondOrder_of_mem_Ioo`, `hasBoundedDiscreteTV_linearStencilStep_unitStep`, `discreteTotalVariation_linearStencilStep_unitStep`, `isTVD_iff_nonneg_of_sum_eq_one`, `isTVD_iff_isMonotoneLinearStencil_of_sum_eq_one`, `godunov_tvd_order_barrier`.

**Literature-linked results**

- *theorem, exact match* — Rankine–Hugoniot consistency of HLL/HLLC fluxes, symmetric-wave equivalence with Rusanov/Lax–Friedrichs, and Godunov's monotone/TVD linear order-barrier theorems. (9 declarations; Harten, Lax & van Leer 1983; Rusanov 1962; Harten 1983; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Harten, Lax & van Leer 1983](https://doi.org/10.1137/1025002), *On Upstream Differencing and Godunov-Type Schemes for Hyperbolic Conservation Laws*; [Rusanov 1962](https://doi.org/10.1016/0041-5553(62)90062-9), *The calculation of the interaction of non-stationary shock waves and obstacles*; [Harten 1983](https://doi.org/10.1016/0021-9991(83)90136-5), *High resolution schemes for hyperbolic conservation laws*


### Roe Matrices, Roe Numerical Fluxes, and Harten–Hyman Entropy Fixes

`PaperLib.NumericalAnalysis.FiniteVolume.RoeSolver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/RoeSolver.lean) · 41 public theorems · 19 definitions · 582 lines

Reusable theory for Roe-type approximate Riemann solvers on one-dimensional hyperbolic conservation and balance-law systems $\partial_t u + \partial_x f(u) = s(u)$ on $\mathbb{R}^n$ (Toro 2013, Chapter 11; Harten–Hyman 1983):

1. **Toro's Roe Jacobian Matrix Criteria (`IsRoeMatrix`)** (`\label{def:roe-matrix-properties}`): diagonalizability over $\mathbb{R}$ (`IsHyperbolicMatrixAt`, `IsHyperbolicRoeMatrix`), diagonal consistency with the exact flux Jacobian `PaperLib.Analysis.PDE.HyperbolicGTV.jacobianMatrix` (`IsConsistentRoeMatrix`), and exact Rankine–Hugoniot jump consistency across discontinuities (`IsConservativeRoeMatrix`), together with biorthogonal construction `isHyperbolicMatrixAt_of_biorthogonal` and strict-hyperbolicity lifting `isHyperbolicMatrixAt_of_isStrictlyHyperbolicAt`.
2. **Roe Numerical Fluxes & Spectral Decomposition** (`\label{def:roe-numerical-flux}`, `\label{thm:roe-flux-equivalence}`): centered matrix-jump flux `roeCenteredMatrixFlux`, characteristic wave-strength flux `roeWaveFlux`, right/left eigenvector matrix factors `roeEigenMatrix`, `roeLeftMatrix`, and `roeSpectralMatrix` ($R D L$), diagonal consistency, inversion identity $L R = I$, spectral matrix reconstruction, and exact equality between matrix dissipation and wave-sum dissipation.
3. **Harten–Hyman Entropy Fix & Two-Step Source Splitting** (`\label{def:roe-harten-hyman-split}`, `\label{prop:roe-split-conservation}`): wave-speed regularization `hartenHymanDelta` and `hartenHymanSpeed` with nonnegativity and exact zero-threshold collapse, and two-step source-splitting conservative update `splitConservativeUpdate` built on `NumericalAnalysis.FiniteVolume.conservativeUpdate`, proving exact periodic discrete conservation for the homogeneous step and steady-state equilibrium preservation.
4. **Canonical Witnesses** (`\label{prop:roe-witnesses}`): positive witnesses for constant linear diagonal hyperbolic systems and the inviscid Burgers Roe average, plus a sharp negative witness showing that the arithmetic midpoint Jacobian of $f(u) = u^3$ is hyperbolic and consistent yet violates `IsConservativeRoeMatrix`.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.IsHyperbolicMatrixAt`, `NumericalAnalysis.FiniteVolume.isHyperbolicMatrixAt_of_biorthogonal`, `NumericalAnalysis.FiniteVolume.isHyperbolicMatrixAt_of_isStrictlyHyperbolicAt`, `NumericalAnalysis.FiniteVolume.IsHyperbolicRoeMatrix`, `NumericalAnalysis.FiniteVolume.IsConsistentRoeMatrix`, `NumericalAnalysis.FiniteVolume.IsConservativeRoeMatrix`, `NumericalAnalysis.FiniteVolume.IsRoeMatrix`, `NumericalAnalysis.FiniteVolume.roeCenteredMatrixFlux`, `NumericalAnalysis.FiniteVolume.roeCenteredMatrixFlux_self`, `NumericalAnalysis.FiniteVolume.roeWaveFlux`, `NumericalAnalysis.FiniteVolume.roeWaveFlux_self`, `NumericalAnalysis.FiniteVolume.roeEigenMatrix`, `NumericalAnalysis.FiniteVolume.roeLeftMatrix`, `NumericalAnalysis.FiniteVolume.roeSpectralMatrix`, `NumericalAnalysis.FiniteVolume.roeLeftMatrix_mul_roeEigenMatrix_eq_one`, `NumericalAnalysis.FiniteVolume.roeSpectralMatrix_mulVec`, `NumericalAnalysis.FiniteVolume.roeSpectralMatrix_mulVec_of_sum`, `NumericalAnalysis.FiniteVolume.roeCenteredMatrixFlux_roeSpectralMatrix_eq_roeWaveFlux`, `NumericalAnalysis.FiniteVolume.eq_roeSpectralMatrix_of_rightEigenpair`, `NumericalAnalysis.FiniteVolume.hartenHymanDelta`, `NumericalAnalysis.FiniteVolume.hartenHymanSpeed`, `NumericalAnalysis.FiniteVolume.hartenHymanDelta_nonneg`, `NumericalAnalysis.FiniteVolume.hartenHymanSpeed_nonneg`, `NumericalAnalysis.FiniteVolume.abs_le_hartenHymanSpeed`, `NumericalAnalysis.FiniteVolume.hartenHymanSpeed_zero_delta`, `NumericalAnalysis.FiniteVolume.splitConservativeUpdate`, `NumericalAnalysis.FiniteVolume.sum_Icc_splitConservativeUpdate_zero_source_eq_of_flux_eq`, `NumericalAnalysis.FiniteVolume.splitConservativeUpdate_const_equilibrium`, `NumericalAnalysis.FiniteVolume.linDiagFlux`, `NumericalAnalysis.FiniteVolume.linDiagMat`, `NumericalAnalysis.FiniteVolume.isRoeMatrix_diagLinear`, `NumericalAnalysis.FiniteVolume.scalarBurgersFlux`, `NumericalAnalysis.FiniteVolume.scalarBurgersRoe`, `NumericalAnalysis.FiniteVolume.isRoeMatrix_burgersMidpoint`, `NumericalAnalysis.FiniteVolume.scalarCubicFlux`, `NumericalAnalysis.FiniteVolume.scalarCubicMidJac`, `NumericalAnalysis.FiniteVolume.not_isConservativeRoeMatrix_cubicMidpoint`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of centered matrix and wave-decomposition Roe fluxes, nonnegativity and domination of the Harten–Hyman entropy-fixed wave speed, and Burgers vs. cubic Roe-matrix characterization. (7 declarations; Roe 1981; Harten & Hyman 1983)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Roe 1981](https://doi.org/10.1016/0021-9991(81)90128-5), *Approximate Riemann solvers, parameter vectors, and difference schemes*; [Harten & Hyman 1983](https://doi.org/10.1016/0021-9991(83)90066-9), *Self adjusting grid methods for one-dimensional hyperbolic conservation laws*


### Scalar Riemann-Fan Invariant Domains and Entropy Inequalities for 3-Point Monotone Schemes

`PaperLib.NumericalAnalysis.FiniteVolume.ScalarRiemannEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/ScalarRiemannEntropy.lean) · 70 public theorems · 7 definitions · 1,407 lines

Develops scalar invariant-domain and discrete entropy theory for directional finite-volume Riemann averages and Godlewski–Raviart three-point monotone conservative schemes with flux `f : ℝ → EuclideanSpace ℝ (Fin d)` (`d : ℕ`):

1. **Harten–Lax–van Leer / Lax–Friedrichs Riemann-fan averages** (`\label{sre-sec-riemann-fan}`): `riemannFanAvg`, extremum/domain preservation (`riemannFanAvg_mem_uIcc`, `riemannFanAvg_mem_Icc`), Kružkov inequalities (`riemannFanAvg_kruzkov_le`), and convex entropy inequalities (`riemannFanAvg_entropy_le_of_*`).
2. **Godlewski–Raviart 3-point monotone conservative schemes** (`\label{sre-sec-three-point}`): `IsMonotoneConservativeFlux` (`L₁, L₂` Lipschitz bounds, duality `neg`, `continuousOn_diag`), `threePointStep`, sharp-CFL monotonicity and invariant domains under `L₁ + L₂ ≤ 2 * α`, `kruzkovNumericalFlux` (`threePointStep_kruzkov_le`), and `numericalEntropyFlux` for $C^2$ convex entropies (`threePointStep_entropy_le`).
3. **Directional Godunov / Rusanov bridges and sharpness witnesses** (`\label{sre-sec-examples}`): `godunovDirFlux`, `rusanovDirFlux`, `threePointStep_rusanovDirFlux_eq`, 2D Burgers dissipation witness, and CFL-violation counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`riemannFanAvg`, `riemannFanAvg_def`, `riemannFanAvg_self`, `riemannFanAvg_neg_dir`, `riemannFanAvg_mem_uIcc_of_mul_le`, `riemannFanAvg_mem_Icc_of_mul_le`, `riemannFanAvg_mem_uIcc`, `riemannFanAvg_mem_Icc`, `riemannFanAvg_kruzkov_le_of_mul_le`, `riemannFanAvg_kruzkov_le`, `riemannFanAvg_posPart_kruzkov_le_of_mul_le`, `riemannFanAvg_entropy_le_of_hasDerivWithinAt`, `riemannFanAvg_entropy_le_of_hasDerivAt`, `riemannFanAvg_entropy_le_of_contDiffOn`, `riemannFanAvg_entropy_le_of_contDiff`, `riemannFanAvg_entropy_le_of_ibp`, `IsMonotoneConservativeFlux`, `isMonotoneConservativeFlux_iff`, `nonneg_left`, `nonneg_right`, `consistent`, `conservative`, `mono_left`, `anti_right`, `lip_left`, `lip_right`, `mono_lip`, `mono_Icc`, `neg`, `continuousOn_diag`, `threePointStep`, `threePointStep_def`, `threePointStep_apply`, `threePointStep_const`, `threePointStep_mono`, `threePointStep_mono_of_le`, `threePointStep_mem_uIcc_stencil`, `threePointStep_mem_Icc`, `threePointStep_mem_Icc_of_le`, `kruzkovNumericalFlux` …

**Literature-linked results**

- *theorem, exact match* — Invariant-domain preservation and discrete Kružkov / general convex entropy inequalities for directional Riemann-fan averages and three-point monotone schemes. (7 declarations; Guermond & Popov 2016; Crandall & Majda 1980; Godlewski & Raviart 1996; Osher 1984)

**Sources**: [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Harten, Lax & van Leer 1983](https://doi.org/10.1137/1025002), *On Upstream Differencing and Godunov-Type Schemes for Hyperbolic Conservation Laws*; [Guermond & Popov 2016](https://doi.org/10.1137/16m1074291), *Invariant Domains and First-Order Continuous Finite Element Approximation for Hyperbolic Systems*; [Crandall & Majda 1980](https://doi.org/10.1090/s0025-5718-1980-0551288-3), *Monotone Difference Approximations for Scalar Conservation Laws*; [Rusanov 1962](https://doi.org/10.1016/0041-5553(62)90062-9), *The calculation of the interaction of non-stationary shock waves and obstacles*; [Osher 1984](https://doi.org/10.1137/0721016), *Riemann Solvers, the Entropy Condition, and Difference Approximations*


### Directed-Area Vectors, Signed Volumes, and Median-Dual Faces of 2D/3D Simplices

`PaperLib.NumericalAnalysis.FiniteVolume.SimplicialDual.SimplexGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/SimplicialDual/SimplexGeometry.lean) · 85 public theorems · 19 definitions · 1,086 lines

Reusable Euclidean simplex geometry on canonical `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)` carriers for node-centered finite-volume and edge-based discretizations:

- **2D triangles (`Simplex2D`)**: quarter-turn directed-area edge vectors (`edgeNormal2D`), outward directed-area vectors of faces opposite each vertex (`faceNormal2D`), signed area (`signedArea2D`), element centroid (`centroid2D`), edge midpoint (`midpoint2D`), median-dual face directed-area vector (`dualFaceNormal2D`), face-vector closure, the local directed-area decomposition $n_{jk}^E = \frac{1}{3}(n_j^E + \frac{1}{2} n_r^E)$, edge-reversal antisymmetry, the exact $\frac{1}{3} V_E$ median-dual sub-volume identity, and the divergence-theorem flux identity on a single triangle.
- **3D tetrahedra (`Simplex3D`)**: cross-product face directed-area vectors (`triNormal3D`), outward directed-area vectors of triangular faces opposite each vertex (`faceNormal3D`) and their explicit cross-product representations (`two_smul_faceNormal3D_fst`, `two_smul_faceNormal3D_snd`), signed volume (`signedVolume3D`), element centroid (`centroid3D`), face centroid (`faceCentroid3D`), edge midpoint (`midpoint3D`), the two triangular median-dual faces per edge (`dualFaceNormal3DL`, `dualFaceNormal3DR`, `dualFaceNormal3D`), Minkowski face-vector closure, the sub-tetrahedron face-normal identity `triNormal3D_midpoint_eq_six_smul_neg_dualFaceNormal3D`, the local directed-area decomposition $n_{jk}^{E,L} + n_{jk}^{E,R} = \frac{1}{6}(n_j^E + \frac{1}{2}(n_\ell^E + n_r^E))$, edge-reversal antisymmetry, coplanarity of the dual quadrilateral $(m, R, E, L)$, the exact $\frac{1}{4} V_E$ median-dual sub-volume identity, and the divergence-theorem flux identity on a single tetrahedron.
- **Concrete witnesses**: standard unit right triangle and unit right tetrahedron verifying strict positivity of signed volumes, nonzero directed-area vectors, and orientation-reversal sharpness.

**Main declarations**

- `NumericalAnalysis.SimplicialDual.edgeNormal2D`, `NumericalAnalysis.SimplicialDual.signedArea2D`, `NumericalAnalysis.SimplicialDual.faceNormal2D`, `NumericalAnalysis.SimplicialDual.centroid2D`, `NumericalAnalysis.SimplicialDual.midpoint2D`, `NumericalAnalysis.SimplicialDual.dualFaceNormal2D`, `NumericalAnalysis.SimplicialDual.dualFaceNormal2D_eq_faceNormal2D`, `NumericalAnalysis.SimplicialDual.sum_faceNormal2D_eq_zero`, `NumericalAnalysis.SimplicialDual.dualVolume2D_eq_one_third_signedArea2D`.
- `NumericalAnalysis.SimplicialDual.triNormal3D`, `NumericalAnalysis.SimplicialDual.signedVolume3D`, `NumericalAnalysis.SimplicialDual.faceNormal3D`, `NumericalAnalysis.SimplicialDual.centroid3D`, `NumericalAnalysis.SimplicialDual.faceCentroid3D`, `NumericalAnalysis.SimplicialDual.midpoint3D`, `NumericalAnalysis.SimplicialDual.dualFaceNormal3DL`, `NumericalAnalysis.SimplicialDual.dualFaceNormal3DR`, `NumericalAnalysis.SimplicialDual.dualFaceNormal3D`, `NumericalAnalysis.SimplicialDual.two_smul_faceNormal3D_fst`, `NumericalAnalysis.SimplicialDual.two_smul_faceNormal3D_snd`, `NumericalAnalysis.SimplicialDual.triNormal3D_midpoint_eq_six_smul_neg_dualFaceNormal3D`, `NumericalAnalysis.SimplicialDual.triNormal3D_midpoint_eq_six_smul_dualFaceNormal3D`, `NumericalAnalysis.SimplicialDual.dualFaceNormal3D_eq_faceNormal3D`, `NumericalAnalysis.SimplicialDual.sum_faceNormal3D_eq_zero`, `NumericalAnalysis.SimplicialDual.dualQuad3D_coplanar`, `NumericalAnalysis.SimplicialDual.dualVolume3D_eq_one_fourth_signedVolume3D`.
- `NumericalAnalysis.SimplicialDual.unitTriangle2D`, `NumericalAnalysis.SimplicialDual.unitTetrahedron3D`.

**Literature-linked results**

- *theorem, exact match* — Closedness of primal and median-dual control-volume face normals, 3D dual-quad coplanarity, and exact 1/3 (2D) and 1/4 (3D) dual volume partitions. (8 declarations; Selmin 1993; Haselbacher & Blazek 2000; Barth & Ohlberger 2004)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Selmin 1993](https://doi.org/10.1016/0045-7825(93)90143-l), *The node-centred finite volume approach: Bridge between finite differences and finite elements*; [Haselbacher & Blazek 2000](https://doi.org/10.2514/2.871), *Accurate and Efficient Discretization of Navier-Stokes Equations on Mixed Grids*; [Barth & Ohlberger 2004](https://doi.org/10.1002/0470091355.ecm010), *Finite Volume Methods: Foundation and Analysis*


### Conforming Tetrahedral Meshes, Face-Only Lumped Normals, and Exact Affine-Flux Closure

`PaperLib.NumericalAnalysis.FiniteVolume.SimplicialDual.TetrahedralMesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/SimplicialDual/TetrahedralMesh.lean) · 36 public theorems · 15 definitions · 938 lines

Global three-dimensional theory of median-dual metrics for node-centered edge-based finite-volume discretizations on conforming oriented tetrahedral meshes in `EuclideanSpace ℝ (Fin 3)`:

- **Local 3D affine-flux identities (`local_affine_flux_3D`, `local_closed_affine_flux_3D`)**: on any tetrahedron $p = (p_0, p_1, p_2, p_3)$, the edge-midpoint linear-flux sum over the three incident edges plus the $\frac{1}{24}$-weighted side-face pairings equals $\frac{1}{4}(\mathrm{tr}\,A) V_E$, and closing with the $(\frac{6}{8}, \frac{1}{8}, \frac{1}{8})$ boundary quadrature on $\frac{1}{3}\mathbf{n}_s^E$ recovers $\frac{1}{4}(\mathrm{tr}\,A) V_E$.
- **Conforming oriented tetrahedral meshes (`TetrahedralMesh3D`)**: finite vertex, element, and boundary-triangle index types with coordinates, injective incidences, and the shared-face cancellation law matching interior opposite-face normals and exterior boundary normals.
- **Face-only lumped directed-area assembly and closure**: exact equality `lumpedNormalTrad_eq_eff` for all $j \ne k$, interior-edge reduction `lumpedNormalTrad_eq_int_of_interior`, symmetry/antisymmetry (`lumpedNormalBoundary_symm`, `lumpedNormalTrad_rev`, `lumpedNormalEff_rev`), and nodal closure (`sum_lumpedNormal_add_boundary_eq_zero`, `sum_lumpedNormal_eq_zero_of_interior`).
- **Median-dual volume equivalence, partition, and affine-flux exactness**: `dualVolumeEdge_eq_elm`, `sum_dualVolumeEdge_eq_totalVolume`, `closedFluxBalance_affine_eq_trace_mul_dualVolume`, and `midpointFluxBalance_affine_eq_trace_mul_dualVolume`.

**Main declarations**

- `NumericalAnalysis.SimplicialDual.local_affine_flux_3D`, `NumericalAnalysis.SimplicialDual.local_closed_affine_flux_3D`, `NumericalAnalysis.SimplicialDual.oppositeFaceIndices3D`, `NumericalAnalysis.SimplicialDual.TetrahedralMesh3D`.
- `TetrahedralMesh3D.lumpedNormalTrad`, `TetrahedralMesh3D.lumpedNormalInt`, `TetrahedralMesh3D.lumpedNormalBoundary`, `TetrahedralMesh3D.lumpedNormalEff`, `TetrahedralMesh3D.lumpedNormalBoundary_symm`, `TetrahedralMesh3D.lumpedNormalTrad_rev`, `TetrahedralMesh3D.lumpedNormalTrad_eq_eff`, `TetrahedralMesh3D.lumpedNormalEff_rev`, `TetrahedralMesh3D.lumpedNormalTrad_eq_int_of_interior`, `TetrahedralMesh3D.sum_lumpedNormal_add_boundary_eq_zero`, `TetrahedralMesh3D.sum_lumpedNormal_eq_zero_of_interior`.
- `TetrahedralMesh3D.dualVolumeEdge`, `TetrahedralMesh3D.dualVolumeElm`, `TetrahedralMesh3D.dualVolumeEdge_eq_elm`, `TetrahedralMesh3D.sum_dualVolumeEdge_eq_totalVolume`, `TetrahedralMesh3D.bdryLinearQuadFlux`, `TetrahedralMesh3D.bdryLinearQuadFlux_eq_zero_of_interior`, `TetrahedralMesh3D.closedFluxBalance_affine_eq_trace_mul_dualVolume`, `TetrahedralMesh3D.midpointFluxBalance_affine_eq_trace_mul_dualVolume`.

**Literature-linked results**

- *theorem, exact match* — Global 3D dual-normal closure, edge-to-element dual volume equivalence, and exact affine-flux divergence preservation on conforming tetrahedral meshes. (8 declarations; Selmin 1993; Haselbacher & Blazek 2000; Barth & Ohlberger 2004)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Selmin 1993](https://doi.org/10.1016/0045-7825(93)90143-l), *The node-centred finite volume approach: Bridge between finite differences and finite elements*; [Haselbacher & Blazek 2000](https://doi.org/10.2514/2.871), *Accurate and Efficient Discretization of Navier-Stokes Equations on Mixed Grids*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Barth & Ohlberger 2004](https://doi.org/10.1002/0470091355.ecm010), *Finite Volume Methods: Foundation and Analysis*


### Conforming Two-Dimensional Triangular Meshes, Face-Only Metrics, and Affine-Flux Exactness

`PaperLib.NumericalAnalysis.FiniteVolume.SimplicialDual.TriangularMesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/SimplicialDual/TriangularMesh.lean) · 39 public theorems · 22 definitions · 1,397 lines

Global metric assembly, dual-area conservation, and affine-flux divergence exactness for node-centered edge-based finite-volume discretizations on conforming oriented triangular meshes (`TriangularMesh2D`) in `EuclideanSpace ℝ (Fin 2)`:

- **Local affine-flux divergence on a triangle**: `local_affine_flux_2D` and `local_closed_affine_flux_2D` establish the exact decomposition of the edge-midpoint affine flux balance into $\frac{1}{3}(\mathrm{tr}\,A)\,V_E$ and the $\frac{1}{12}$ side-edge remainder closed by the asymmetric linear boundary quadrature $\frac{5}{6} F(p_j) + \frac{1}{6} F(p_a)$ against each half-edge outward normal $\frac{1}{2}\mathbf{n}_s^E$.
- **Conforming oriented triangular meshes**: `TriangularMesh2D` models finite vertex, element, and boundary-edge index sets with Euclidean coordinates, injective element incidences, non-degenerate boundary-edge incidences, and the shared-edge normal cancellation law.
- **Face-only lumped directed-area assembly and closure**: `TriangularMesh2D.lumpedNormalTrad_eq_eff` proves $\mathbf{n}_{jk}^{\mathrm{trad}} = \frac{1}{3}\sum_{E \ni \{j,k\}} \mathbf{n}_j^E + \frac{1}{6}\sum_{B \ni \{j,k\}} \mathbf{n}_B$ for all $j \neq k$, reducing to `lumpedNormalInt` on interior edges (`lumpedNormalTrad_eq_int_of_interior`), together with `lumpedNormalBoundary_symm`, `lumpedNormalTrad_rev`, `lumpedNormalEff_rev`, `sum_lumpedNormal_add_boundary_eq_zero`, and `sum_lumpedNormal_eq_zero_of_interior`.
- **Median-dual area equivalence and global partition**: `TriangularMesh2D.dualVolumeEdge_eq_elm` and `TriangularMesh2D.sum_dualVolumeEdge_eq_totalArea`.
- **Exact divergence of affine fluxes at boundary-closed and interior nodes**: `TriangularMesh2D.closedFluxBalance_affine_eq_trace_mul_dualVolume` (valid at every mesh vertex, interior or boundary) and its interior-node corollary `TriangularMesh2D.midpointFluxBalance_affine_eq_trace_mul_dualVolume`.
- **Double-cone 3D suspension bridge**: `TriangularMesh2D.suspension3D` lifts any conforming 2D triangular mesh in $\mathbb{R}^2 \times \{0\}$ to a conforming `TetrahedralMesh3D` over apexes $(0, 0, \pm 1)$, scaling element volumes by $\frac{1}{3}$ (`suspension3D_elemVolume`), preserving interior nodes (`suspension3D_isInteriorNode_iff`), bridging `IsInteriorEdge2D` to `TetrahedralMesh3D.IsInteriorEdge` on distinct vertex pairs (`suspension3D_isInteriorEdge_iff`), and exhibiting their exact diagonal divergence (`isInteriorEdge2D_self`, `suspension3D_isInteriorEdge_self_iff`).

**Main declarations**

- `NumericalAnalysis.SimplicialDual.local_affine_flux_2D`, `NumericalAnalysis.SimplicialDual.local_closed_affine_flux_2D`.
- `NumericalAnalysis.SimplicialDual.TriangularMesh2D`: `TriangularMesh2D.elemCoords`, `TriangularMesh2D.bdryNormal`, `TriangularMesh2D.elemArea`, `TriangularMesh2D.IsInteriorEdge2D`, `TriangularMesh2D.IsInteriorEdge` (compatibility alias for `IsInteriorEdge2D`), `TriangularMesh2D.IsInteriorNode`, `TriangularMesh2D.lumpedNormalTrad`, `TriangularMesh2D.lumpedNormalInt`, `TriangularMesh2D.lumpedNormalBoundary`, `TriangularMesh2D.lumpedNormalEff`, `TriangularMesh2D.dualVolumeEdge`, `TriangularMesh2D.dualVolumeElm`, `TriangularMesh2D.bdryLinearQuadFlux`.
- `TriangularMesh2D.lumpedNormalBoundary_symm`, `TriangularMesh2D.lumpedNormalTrad_rev`, `TriangularMesh2D.lumpedNormalTrad_eq_eff`, `TriangularMesh2D.lumpedNormalEff_rev`, `TriangularMesh2D.lumpedNormalTrad_eq_int_of_interior`, `TriangularMesh2D.sum_lumpedNormal_add_boundary_eq_zero`, `TriangularMesh2D.sum_lumpedNormal_eq_zero_of_interior`, `TriangularMesh2D.dualVolumeEdge_eq_elm`, `TriangularMesh2D.sum_dualVolumeEdge_eq_totalArea`, `TriangularMesh2D.closedFluxBalance_affine_eq_trace_mul_dualVolume`, `TriangularMesh2D.midpointFluxBalance_affine_eq_trace_mul_dualVolume`.
- `TriangularMesh2D.isInteriorEdge2D_self`, `TriangularMesh2D.isInteriorEdge2D_iff_not_subset`, `TriangularMesh2D.suspension3D`, `TriangularMesh2D.suspension3D_elemVolume`, `TriangularMesh2D.suspension3D_isInteriorNode_iff`, `TriangularMesh2D.suspension3D_isInteriorEdge_iff`, `TriangularMesh2D.suspension3D_isInteriorEdge_self_iff`.

**Literature-linked results**

- *theorem, exact match* — Global 2D dual-normal closure, dual-area conservation, and exact affine-flux divergence preservation on conforming triangular meshes. (8 declarations; Selmin 1993; Haselbacher & Blazek 2000; Barth & Ohlberger 2004)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Selmin 1993](https://doi.org/10.1016/0045-7825(93)90143-l), *The node-centred finite volume approach: Bridge between finite differences and finite elements*; [Haselbacher & Blazek 2000](https://doi.org/10.2514/2.871), *Accurate and Efficient Discretization of Navier-Stokes Equations on Mixed Grids*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Barth & Ohlberger 2004](https://doi.org/10.1002/0470091355.ecm010), *Finite Volume Methods: Foundation and Analysis*


### Minmod Slope Limiters, Vertical Layer Partitions, and Galerkin Projections

`PaperLib.NumericalAnalysis.FiniteVolume.SlopeLimiter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/SlopeLimiter.lean) · 101 public theorems · 10 definitions · 743 lines

Reusable finite-volume infrastructure directly on `ℝ` and `Fin N → ℝ` (zero proxy structs):

1. **Minmod slope limiter and 1D MUSCL reconstruction** (`\label{def:minmod-muscl}`, `\label{thm:muscl-monotone-affine}`): `minmod`, `minmodSlope`, `musclLeftPlus`, `musclRightMinus`, exactness on constant/affine states, extremum clipping, positive homogeneity, midpoint bounds, monotone range preservation, and nonnegativity preservation.
2. **Positive simplex vertical layer partitions** (`\label{def:layer-partition}`): telescoping sums (`sum_Iio_fin_succ_sub_castSucc`, `sum_fin_succ_sub_castSucc`), `IsLayerWeights` directly on `l : Fin N → ℝ` (uniform positive and zero negative witnesses), `cumLayerWeight`, `layerInterface`, `layerThickness`, `layerInterval`, pairwise disjointness, monotonicity, and moving-interface derivatives.
3. **Piecewise-constant vertical Galerkin projection** (`\label{thm:galerkin-projection-integral}`): `galerkinProjection`, interior evaluation, linearity, interval integrability, and exact layer, partial-layer, lower-column, full-column, and upper-column integrals.
4. **Moving-boundary Leibniz and vertical IBP wrappers** (`\label{thm:vertical-ibp-and-leibniz}`): parameter-first Leibniz rules built on `intervalIntegral.hasDerivAt_integral_of_continuousOn` (`PaperLib.MeasureTheory.Integral.MovingBoundaryLeibniz`), vertical integration by parts (`intervalIntegral_mul_deriv_eq`), first-moment integration by parts (`intervalIntegral_id_mul_deriv_eq`), and `intervalIntegral_id_layer`.

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `minmod`, `minmod_def`, `minmod_comm`, `minmod_self`, `minmod_zero_left`, `minmod_zero_right`, `minmod_neg`, `minmod_mul_of_nonneg`, `minmod_div_of_pos`, `minmod_eq_zero_of_mul_nonpos`, `abs_minmod_le_min`, `abs_minmod_le_left`, `abs_minmod_le_right`, `minmod_nonneg_of_nonneg`, `minmod_nonpos_of_nonpos`, `minmod_le_left_of_nonneg`, `minmod_ge_left_of_nonpos`, `minmodSlope`, `musclLeftPlus`, `musclRightMinus`, `musclLeftPlus_const`, `musclRightMinus_const`, `musclLeftPlus_affine`, `musclRightMinus_affine`, `musclLeftPlus_eq_of_extremum`, `musclRightMinus_eq_of_extremum`, `musclLeftPlus_mem_uIcc_midpoint`, `musclRightMinus_mem_uIcc_midpoint`, `musclLeftPlus_mem_range`, `musclRightMinus_mem_range`, `sum_Iio_fin_succ_sub_castSucc`, `sum_fin_succ_sub_castSucc`, `IsLayerWeights`, `isLayerWeights_uniform`, `not_isLayerWeights_zero`, `cumLayerWeight`, `layerInterface`, `layerThickness`, `layerInterval`, `pairwise_disjoint_layerInterval`, `hasDerivAt_layerInterface`, `galerkinProjection`, `galerkinProjection_of_mem`, `intervalIntegrable_galerkinProjection`, `intervalIntegral_galerkinProjection_layer`, `intervalIntegral_galerkinProjection_to_upper`, `intervalIntegral_galerkinProjection_lower`, `intervalIntegral_galerkinProjection_full`, `intervalIntegral_galerkinProjection_upper`, `intervalIntegral_galerkinProjection_const`, `hasDerivAt_verticalIntegral`, `hasDerivAt_verticalIntegral_of_continuous`, `hasDerivAt_layerIntegral`, `integral_deriv_eq_deriv_sub_boundary`, `intervalIntegral_mul_deriv_eq`, `intervalIntegral_id_mul_deriv_eq`, `intervalIntegral_id_layer`.

**Literature-linked results**

- *theorem, exact match* — Contraction and extremum-clipping properties of minmod MUSCL slopes and vertical integral / Leibniz-rule identities for multilayer Galerkin projections. (8 declarations; van Leer 1979; Sweby 1984; Audusse, Bouchut, Bristeau et al. 2004)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [van Leer 1979](https://doi.org/10.1016/0021-9991(79)90145-1), *Towards the ultimate conservative difference scheme. V. A second-order sequel to Godunov's method*; [Sweby 1984](https://doi.org/10.1137/0721062), *High Resolution Schemes Using Flux Limiters for Hyperbolic Conservation Laws*; [Audusse, Bouchut, Bristeau et al. 2004](https://doi.org/10.1137/s1064827503431090), *A Fast and Stable Well-Balanced Scheme with Hydrostatic Reconstruction for Shallow Water Flows*


### Unsplit 2D Periodic Cartesian Conservation and Space-Time Simpson Flux Quadrature

`PaperLib.NumericalAnalysis.FiniteVolume.SpaceTimeSimpson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/SpaceTimeSimpson.lean) · 25 public theorems · 4 definitions · 478 lines

Unsplit two-dimensional periodic Cartesian finite-volume cell-average updates and nine-point tensor-product space-time Simpson interface flux quadrature on real modules and scalar functions (cf. LeVeque, *Finite Volume Methods for Hyperbolic Problems*, Cambridge Univ. Press, 2002; Toro, *Riemann Solvers and Numerical Methods for Fluid Dynamics*, 3rd ed., Springer, 2009; Davis and Rabinowitz, *Methods of Numerical Integration*, 2nd ed., Academic Press, 1984):

1. **Vector-valued 1D and 9-point space-time Simpson flux averages**: `simpsonEdgeFlux1D`, `spaceTimeSimpsonFlux`, and `spaceTimeSimpsonAvg` over an arbitrary real module `E`, with constant-value preservation, symmetry, and linearity.
2. **Unsplit 2D periodic Cartesian cell-average update on `ZMod Nx → ZMod Ny → E`**: `conservativeCellAvgStep`, zero-time-step and constant / shift-invariant flux preservation (`conservativeCellAvgStep_const`, `conservativeCellAvgStep_of_shift_eq`), exact discrete global periodic conservation (`sum_conservativeCellAvgStep`), and a non-trivial 2D periodic flux redistribution witness (`conservativeCellAvgStep_nontrivial_witness`).
3. **Bridge to `Quadrature.simpsonAvg` and sharp fourth-order space-time accuracy**: tensor-product factorization and space-time symmetry (`simpsonEdgeFlux1D_eq_simpsonAvg`, `spaceTimeSimpsonFlux_eq_simpsonAvg`, `spaceTimeSimpsonAvg_eq_simpsonAvg`, `spaceTimeSimpsonAvg_comm_simpsonAvg`), the fourth-order error bound $(dt^4 / 2880) M_t + (h^4 / 2880) M_s$ (`abs_spaceTimeSimpson_sub_doubleIntegral_le`), bi-cubic polynomial exactness (`spaceTimeSimpsonAvg_bicubic_eq_doubleIntegral`), and the quartic sharpness witness $t^4 + s^4$ (`abs_spaceTimeSimpson_sub_doubleIntegral_pow_four_eq`).

**Main declarations**

- **Simpson flux operators**: `NumericalAnalysis.FiniteVolume.simpsonEdgeFlux1D`, `NumericalAnalysis.FiniteVolume.spaceTimeSimpsonFlux`, `NumericalAnalysis.FiniteVolume.spaceTimeSimpsonAvg`.
- **2D periodic conservative cell-average update**: `NumericalAnalysis.FiniteVolume.conservativeCellAvgStep`, `NumericalAnalysis.FiniteVolume.conservativeCellAvgStep_zero_dt`, `NumericalAnalysis.FiniteVolume.conservativeCellAvgStep_const`, `NumericalAnalysis.FiniteVolume.conservativeCellAvgStep_of_shift_eq`, `NumericalAnalysis.FiniteVolume.sum_conservativeCellAvgStep`, `NumericalAnalysis.FiniteVolume.conservativeCellAvgStep_nontrivial_witness`.
- **Quadrature bridge, $O(dt^4 + h^4)$ error bound, exactness & sharpness**: `NumericalAnalysis.FiniteVolume.simpsonEdgeFlux1D_eq_simpsonAvg`, `NumericalAnalysis.FiniteVolume.spaceTimeSimpsonFlux_eq_simpsonAvg`, `NumericalAnalysis.FiniteVolume.spaceTimeSimpsonAvg_eq_simpsonAvg`, `NumericalAnalysis.FiniteVolume.spaceTimeSimpsonAvg_comm_simpsonAvg`, `NumericalAnalysis.FiniteVolume.abs_spaceTimeSimpson_sub_doubleIntegral_le`, `NumericalAnalysis.FiniteVolume.spaceTimeSimpsonAvg_bicubic_eq_doubleIntegral`, `NumericalAnalysis.FiniteVolume.abs_spaceTimeSimpson_sub_doubleIntegral_pow_four_eq`.

**Literature-linked results**

- *theorem, exact match* — Exact 2D periodic mass conservation, bicubic exactness, and fourth-order error bound with sharpness witness for tensor-product space-time Simpson quadrature. (4 declarations; Davis & Rabinowitz 1984; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*


### Weighted State Redistribution for Cut-Cell Finite Volumes

`PaperLib.NumericalAnalysis.FiniteVolume.StateRedistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/StateRedistribution.lean) · 53 public theorems · 6 definitions · 904 lines

Flags: 1 formalization caveat

Finite-volume theory for Berger–Giuliani weighted state redistribution (SRD) on cut-cell meshes over arbitrary finite-cell index types `ι` and real modules `E` (`[AddCommMonoid E] [Module ℝ E]`, zero proxy structs):

1. **Weighted neighborhood averages, redistribution, and conservation** (`\label{def:srd-operators}`, `\label{thm:srd-conservation}`): `weightedNeighborhoodVol`, `neighborhoodAvg`, `stateRedistribute`, linearity and constant-state preservation, scalar `[lo, hi]` bounds (`neighborhoodAvg_mem_Icc`, `stateRedistribute_mem_Icc`, `stateRedistribute_neighborhoodAvg_mem_Icc`), and exact discrete conservation (`sum_smul_stateRedistribute`, `sum_smul_stateRedistribute_neighborhoodAvg`, `sum_mul_stateRedistribute_neighborhoodAvg`).
2. **Threshold redistribution weights** (`\label{def:srd-threshold-weights}`, `\label{prop:srd-threshold-weights}`): `thresholdRedistWeight` with singleton reduction, unit-sum partition of unity (`sum_thresholdRedistWeight_eq_one`), `[0, 1]` bounds on `[0, αTarget]` (`thresholdRedistWeight_nonneg`, `thresholdRedistWeight_le_one`), shutoff at `α j = αTarget` (`thresholdRedistWeight_eq_zero_of_eq_target`), and 2- and 3-cell formulas (`thresholdRedistWeight_two`, `thresholdRedistWeight_three`).
3. **Rest neighborhood averages and linear advection update decomposition** (`\label{def:srd-rest-avg}`, `\label{thm:srd-advection-decomp}`): `restStateRedistribute` and `restNeighborhoodAvg` handling `w i j = 1` cleanly (`restStateRedistribute_eq_zero_of_one_sub_eq_zero`, `smul_restNeighborhoodAvg`, `stateRedistribute_eq_add_smul_restNeighborhoodAvg`), scalar `[lo, hi]` bounds (`restNeighborhoodAvg_mem_Icc`), neighborhood-average advection decomposition (`sum_smul_advectStep_eq`, `neighborhoodAvg_advectStep_eq`, `neighborhoodAvg_advectStep_eq_restAvg`), and invariant-domain `[lo, hi]` stability (`neighborhoodAvg_advectStep_mem_Icc`).
4. **Cut-cell realization and sharpness witnesses** (`\label{prop:srd-witnesses}`): positive 1D merge-right witness on `Fin 2` (`fin2MergeRight_threshold_witness`) and negative separation witnesses (`exists_not_conservation_of_sum_ne_one`, `exists_thresholdRedistWeight_neg_of_gt_target`, `exists_nonmonotone_unguarded_weight_vs_threshold`).

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `weightedNeighborhoodVol`, `weightedNeighborhoodVol_def`, `weightedNeighborhoodVol_zero_vol`, `weightedNeighborhoodVol_zero_weight`, `weightedNeighborhoodVol_nonneg`, `weightedNeighborhoodVol_pos`, `neighborhoodAvg`, `neighborhoodAvg_def`, `neighborhoodAvg_zero`, `weightedNeighborhoodVol_smul_neighborhoodAvg`, `neighborhoodAvg_const`, `neighborhoodAvg_add`, `neighborhoodAvg_smul`, `stateRedistribute`, `stateRedistribute_def`, `stateRedistribute_zero`, `stateRedistribute_const`, `stateRedistribute_add`, `stateRedistribute_smul`, `neighborhoodAvg_mem_Icc`, `stateRedistribute_mem_Icc`, `stateRedistribute_neighborhoodAvg_mem_Icc`, `sum_smul_stateRedistribute`, `sum_smul_stateRedistribute_neighborhoodAvg`, `sum_mul_stateRedistribute_neighborhoodAvg`, `thresholdRedistWeight`, `thresholdRedistWeight_def`, `thresholdRedistWeight_of_notMem`, `thresholdRedistWeight_of_mem_ne`, `thresholdRedistWeight_self`, `thresholdRedistWeight_singleton`, `sum_thresholdRedistWeight_eq_one`, `thresholdRedistWeight_nonneg`, `thresholdRedistWeight_le_one`, `thresholdRedistWeight_eq_zero_of_eq_target`, `thresholdRedistWeight_two`, `thresholdRedistWeight_three`, `restStateRedistribute`, `restStateRedistribute_def`, `restStateRedistribute_zero`, `restNeighborhoodAvg`, `restNeighborhoodAvg_def`, `restNeighborhoodAvg_zero`, `restStateRedistribute_eq_zero_of_one_sub_eq_zero`, `stateRedistribute_eq_add_restStateRedistribute`, `stateRedistribute_eq_add_restStateRedistribute_of_notMem`, `smul_restNeighborhoodAvg`, `stateRedistribute_eq_add_smul_restNeighborhoodAvg`, `stateRedistribute_eq_add_smul_restNeighborhoodAvg_of_notMem`, `restNeighborhoodAvg_of_notMem`, `restNeighborhoodAvg_mem_Icc`, `sum_smul_advectStep_eq`, `neighborhoodAvg_advectStep_eq`, `neighborhoodAvg_advectStep_eq_restAvg`, `neighborhoodAvg_advectStep_mem_Icc`, `fin2MergeRight_threshold_witness`, `exists_not_conservation_of_sum_ne_one`, `exists_thresholdRedistWeight_neg_of_gt_target`, `exists_nonmonotone_unguarded_weight_vs_threshold`.

**Literature-linked results**

- *theorem, exact match* — Exact weighted volume-fraction mass conservation, convex range preservation, and threshold-weight admissibility of Berger–Giuliani state redistribution. (7 declarations; Berger & Giuliani 2021)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Berger & Giuliani 2021](https://doi.org/10.1016/j.jcp.2020.109820), *A state redistribution algorithm for finite volume schemes on cut cell meshes*


### Polytopal Spatial Discretization Bounds for Conservation-Law Systems

`PaperLib.NumericalAnalysis.FiniteVolume.SystemDiscretization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/SystemDiscretization.lean) · 2 public theorems · 0 definitions · 1,001 lines

Reusable spatial flux-divergence discretization error bounds for $N$-component systems of hyperbolic conservation laws $\partial_t u + \sum_{i=1}^d \partial_{x_i} f_i(u) = 0$ on shape-regular polytopal partitions of `Fin d → ℝ` with state space `Fin N → ℝ`, extending `PaperLib.NumericalAnalysis.FiniteVolume.PolytopalDiscretization`.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.system_spatial_divergence_error`: spatial divergence discretization error on polytopal partitions for vector fluxes `f : (Fin N → ℝ) → Fin d → (Fin N → ℝ)` at each component `r : Fin N`.
- `NumericalAnalysis.FiniteVolume.system_flux_gauss_green_error`: Gauss–Green numerical-flux cancellation and cell-oscillation error bound for $N$-component conservative schemes on shape-regular polytopal partitions.

**Literature-linked results**

- *theorem, exact match* — Vector-valued spatial flux-divergence and cell Gauss–Green discretization bounds for N-component conservation-law systems on polytopal meshes. (2 declarations; Shi & Shu 2018; Eymard, Gallouët & Herbin 2000; Lax & Wendroff 1960)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Zheng 2001](https://doi.org/10.1007/978-1-4612-0141-0), *Systems of Conservation Laws*; [Shi & Shu 2018](https://doi.org/10.1016/j.compfluid.2017.06.018), *On local conservation of numerical methods for conservation laws*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Lax & Wendroff 1960](https://doi.org/10.1002/cpa.3160130205), *Systems of conservation laws*


### Polytopal Lax–Wendroff Weak Convergence for Hyperbolic Conservation-Law Systems

`PaperLib.NumericalAnalysis.FiniteVolume.SystemLaxWendroff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/SystemLaxWendroff.lean) · 3 public theorems · 0 definitions · 1,250 lines

Multidimensional Shi–Shu (2018) polytopal Lax–Wendroff weak convergence theorems for $N$-component systems of hyperbolic conservation laws $\partial_t u + \sum_{i=1}^d \partial_{x_i} f_i(u) = 0$ on $(0, \infty) \times \mathbb{R}^d$ with state space `Fin N → ℝ`, extending the scalar theory in `PaperLib.NumericalAnalysis.FiniteVolume.PolytopalLaxWendroff`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `NumericalAnalysis.FiniteVolume.tendsto_isWeakConservationSystemSolution_of_l1OscillationFlux`: measure-invariant $L^1$ cell-oscillation formulation of polytopal Lax–Wendroff convergence for `N`-component conservative schemes.
- `NumericalAnalysis.FiniteVolume.tendsto_isWeakConservationSystemSolution_of_conservativeScheme`: full Shi–Shu polytopal Lax–Wendroff convergence theorem under local $L^\infty(B_K)$ flux Lipschitz continuity (on `‖c‖ ≤ M_u`) and local $L^\infty$–$L^1$ cell stability.
- `NumericalAnalysis.FiniteVolume.isWeakConservationSystemSolution_const_of_uniformGrid2D`: 2D uniform-grid constant-state realization witness for arbitrary component count `N`.

**Literature-linked results**

- *theorem, exact match* — Shi–Shu polytopal Lax–Wendroff weak convergence for hyperbolic conservation-law systems. (3 declarations; Shi & Shu 2018; Lax & Wendroff 1960; Eymard, Gallouët & Herbin 2000)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Zheng 2001](https://doi.org/10.1007/978-1-4612-0141-0), *Systems of Conservation Laws*; [Shi & Shu 2018](https://doi.org/10.1016/j.compfluid.2017.06.018), *On local conservation of numerical methods for conservation laws*; [Lax & Wendroff 1960](https://doi.org/10.1002/cpa.3160130205), *Systems of conservation laws*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*


### Systems of Hyperbolic Conservation Laws and Polytopal Convergence

`PaperLib.NumericalAnalysis.FiniteVolume.SystemWeakConservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/SystemWeakConservation.lean) · 21 public theorems · 3 definitions · 925 lines

Flags: 1 formalization caveat

Reusable finite-volume foundations for $N$-component hyperbolic conservation-law systems $\partial_t u + \sum_{i = 1}^d \partial_{x_i} f_i(u) = 0$ on $(0, \infty) \times \mathbb{R}^d$ with state space `Fin N → ℝ`, extending the scalar theory in `WeakConservation`, `PolytopalOscillation`, `PolytopalDiscretization`, and `PolytopalLaxWendroff`.

**Main declarations**

- `NumericalAnalysis.FiniteVolume.IsWeakConservationSystemSolution`, `NumericalAnalysis.FiniteVolume.isWeakConservationSystemSolution_def`, `NumericalAnalysis.FiniteVolume.isWeakConservationSystemSolution_iff`, `NumericalAnalysis.FiniteVolume.isWeakConservationSystemSolution_fin1_iff`, `NumericalAnalysis.FiniteVolume.isWeakConservationSystemSolution_of_vectorTest`, `NumericalAnalysis.FiniteVolume.isWeakConservationSystemSolution_iff_vectorTest`, `NumericalAnalysis.FiniteVolume.isWeakConservationSystemSolution_const`, `NumericalAnalysis.FiniteVolume.not_isWeakConservationSystemSolution_const_mismatch`, `NumericalAnalysis.FiniteVolume.isWeakConservationSystemSolution_of_classical`, `NumericalAnalysis.FiniteVolume.isWeakConservationSystemSolution_coupled2D_smooth_witness`.
- `NumericalAnalysis.FiniteVolume.cellAvgVec`, `NumericalAnalysis.FiniteVolume.cellAvgVec_def`, `NumericalAnalysis.FiniteVolume.cellAvgVec_zero`, `NumericalAnalysis.FiniteVolume.cellAvgVec_const`, `NumericalAnalysis.FiniteVolume.cellAvgVec_apply`, `NumericalAnalysis.FiniteVolume.cellAvgVec_apply_of_bdd`, `NumericalAnalysis.FiniteVolume.norm_cellAvgVec_le`, `NumericalAnalysis.FiniteVolume.norm_cellAvgVec_sub_le`, `NumericalAnalysis.FiniteVolume.setIntegral_norm_sub_cellAvgVec_le`, `NumericalAnalysis.FiniteVolume.piecewiseTimeApproxVec`, `NumericalAnalysis.FiniteVolume.piecewiseTimeApproxVec_def`, `NumericalAnalysis.FiniteVolume.piecewiseTimeApproxVec_apply`, `NumericalAnalysis.FiniteVolume.piecewiseTimeApproxVec_eq_of_mem_Ico`, `NumericalAnalysis.FiniteVolume.aestronglyMeasurable_piecewiseTimeApproxVec`.

**Literature-linked results**

- *theorem, exact match* — Vector-test equivalence, classical-to-weak soundness, and vector cell-average oscillation estimates for conservation-law systems. (5 declarations; Lax & Wendroff 1960; Godlewski & Raviart 1996; Dafermos 2009)

**Sources**: [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Bressan 2000](https://doi.org/10.1093/oso/9780198507000.001.0001), *Hyperbolic Systems of Conservation Laws*; [Lax 1973](https://doi.org/10.1137/1.9781611970562), *Hyperbolic Systems of Conservation Laws and the Mathematical Theory of Shock Waves*; [Lax & Wendroff 1960](https://doi.org/10.1002/cpa.3160130205), *Systems of conservation laws*


### Jiang–Shu Power-Weighted WENO, Targeted ENO Selection, and Multidimensional Smoothness Indicators

`PaperLib.NumericalAnalysis.FiniteVolume.TENO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TENO.lean) · 92 public theorems · 14 definitions · 1,278 lines

Finite-volume reconstruction infrastructure built directly on canonical stencil vectors `Fin n → ℝ`, arbitrary real modules `Module ℝ E`, multivariate polynomials `MvPolynomial (Fin d) ℝ`, and $d$-dimensional Lebesgue measure `MeasureTheory.volume` (zero proxy structures):

1. **Classical Jiang–Shu power-`p` WENO weights and last-central CWENO-JS reconstruction** (Jiang–Shu, Levy–Puppo–Russo, Dumbser–Käser): unnormalized weights `wenoJSRawWeight`, normalized simplex weights `wenoJSWeight`, and last-index central compact reconstruction `cwenoLastOpt` / `cwenoLastRecon` (`0 .. K - 1` directional stencils via `Fin.castSucc` and `Fin.last K` central stencil). We prove simplex partition of unity, relative-weight antitonicity, power-`p` shock suppression, exact characterization of linear-weight recovery `wenoJSWeight_eq_linear_iff_const_si` and central-weight deviation `wenoJSWeight_last_ne_linear_of_uniform_small`, optimal recovery, and linear-functional conservation.
2. **Targeted ENO (TENO) strong scale separation, sharp cut-off selection, and two-stage reconstruction** (Fu–Hu–Adams, Fu, Ji–Fu): `tenoScaleSep`, `tenoNormIndicator`, `tenoCutoff`, `tenoEqualWeight`, `tenoSmallBlend`, and `tenoTwoStageRecon`. We prove strict exponent monotonicity `tenoScaleSep_ratio_strictMono_exp`, pigeonhole survival (`exists_ge_inv_card_of_sum_eq_one`, `tenoNormIndicator_ge_inv_of_min`, `exists_tenoCutoff_eq_one`, `one_le_sum_tenoCutoff`), threshold sharpness `sum_tenoCutoff_const_eq_zero_of_gt`, exact smooth-regime restoration `tenoTwoStageRecon_eq_pLarge_of_ratio_bound`, sharp Stage 1 & 2 shock exclusion (`tenoTwoStageRecon_eq_smallBlend_of_shock`, `tenoEqualWeight_eq_zero_of_shock`), unconditional conservation (`tenoTwoStageRecon_const`, `tenoTwoStageRecon_map_linear`), and directional permutation invariance (`tenoSmallBlend_perm`, `tenoTwoStageRecon_perm`).
3. **Multidimensional ($d$-variate) Jiang–Shu smoothness indicator on `MvPolynomial (Fin d) ℝ`**: multi-index formal partial derivatives `mvPolyMultiPartial` and the $d$-dimensional $L^2$ smoothness indicator `mvSmoothnessIndicator`, establishing nonnegativity, constant annihilation, shift invariance, quadratic homogeneity, and the exact $d$-dimensional affine closed form `mvSmoothnessIndicator_affine`.

**Main declarations**

- Classical Jiang–Shu WENO & CWENO-JS: `NumericalAnalysis.FiniteVolume.wenoJSRawWeight`, `NumericalAnalysis.FiniteVolume.wenoJSWeight`, `NumericalAnalysis.FiniteVolume.cwenoLastOpt`, `NumericalAnalysis.FiniteVolume.cwenoLastRecon`, `NumericalAnalysis.FiniteVolume.wenoJSWeight_pos`, `NumericalAnalysis.FiniteVolume.sum_wenoJSWeight_eq_one`, `NumericalAnalysis.FiniteVolume.wenoJSWeight_mul_pow_eq`, `NumericalAnalysis.FiniteVolume.wenoJSWeight_div_linear_le_of_le`, `NumericalAnalysis.FiniteVolume.wenoJSWeight_div_linear_lt_of_lt`, `NumericalAnalysis.FiniteVolume.wenoJSWeight_le_ratio_pow`, `NumericalAnalysis.FiniteVolume.wenoJSWeight_of_const_si`, `NumericalAnalysis.FiniteVolume.wenoJSWeight_eq_linear_iff_const_si`, `NumericalAnalysis.FiniteVolume.wenoJSWeight_last_ne_linear_of_uniform_small`, `NumericalAnalysis.FiniteVolume.cwenoLast_optimal_combination`, `NumericalAnalysis.FiniteVolume.cwenoLastOpt_const`, `NumericalAnalysis.FiniteVolume.cwenoLastOpt_map_linear`, `NumericalAnalysis.FiniteVolume.cwenoLastRecon_const`, `NumericalAnalysis.FiniteVolume.cwenoLastRecon_map_linear`, `NumericalAnalysis.FiniteVolume.cwenoLastRecon_eq_pLarge_of_const_si`, `NumericalAnalysis.FiniteVolume.cwenoLastRecon_sub_pLarge`.
- Targeted ENO (TENO): `NumericalAnalysis.FiniteVolume.tenoScaleSep`, `NumericalAnalysis.FiniteVolume.tenoNormIndicator`, `NumericalAnalysis.FiniteVolume.tenoCutoff`, `NumericalAnalysis.FiniteVolume.tenoEqualWeight`, `NumericalAnalysis.FiniteVolume.tenoSmallBlend`, `NumericalAnalysis.FiniteVolume.tenoTwoStageRecon`, `NumericalAnalysis.FiniteVolume.tenoScaleSep_ratio_strictMono_exp`, `NumericalAnalysis.FiniteVolume.exists_ge_inv_card_of_sum_eq_one`, `NumericalAnalysis.FiniteVolume.tenoNormIndicator_ge_inv_of_min`, `NumericalAnalysis.FiniteVolume.exists_tenoCutoff_eq_one`, `NumericalAnalysis.FiniteVolume.one_le_sum_tenoCutoff`, `NumericalAnalysis.FiniteVolume.sum_tenoCutoff_const_eq_zero_of_gt`, `NumericalAnalysis.FiniteVolume.sum_tenoEqualWeight_eq_one`, `NumericalAnalysis.FiniteVolume.tenoEqualWeight_eq_zero_iff`, `NumericalAnalysis.FiniteVolume.tenoTwoStageRecon_eq_pLarge_of_ratio_bound`, `NumericalAnalysis.FiniteVolume.tenoTwoStageRecon_eq_pLarge_of_le`, `NumericalAnalysis.FiniteVolume.tenoTwoStageRecon_eq_smallBlend_of_shock`, `NumericalAnalysis.FiniteVolume.tenoEqualWeight_eq_zero_of_shock`, `NumericalAnalysis.FiniteVolume.tenoTwoStageRecon_const`, `NumericalAnalysis.FiniteVolume.tenoTwoStageRecon_map_linear`, `NumericalAnalysis.FiniteVolume.tenoSmallBlend_perm`, `NumericalAnalysis.FiniteVolume.tenoTwoStageRecon_perm`, `NumericalAnalysis.FiniteVolume.teno_vs_wenoJS_benchmark_witness`.
- Multidimensional smoothness indicator: `NumericalAnalysis.FiniteVolume.mvPolyMultiPartial`, `NumericalAnalysis.FiniteVolume.mvSmoothnessIndicator`, `NumericalAnalysis.FiniteVolume.mvPolyMultiPartial_C`, `NumericalAnalysis.FiniteVolume.mvPolyMultiPartial_X_single`, `NumericalAnalysis.FiniteVolume.mvPolyMultiPartial_X_of_ne`, `NumericalAnalysis.FiniteVolume.mvSmoothnessIndicator_nonneg`, `NumericalAnalysis.FiniteVolume.mvSmoothnessIndicator_C`, `NumericalAnalysis.FiniteVolume.mvSmoothnessIndicator_add_C`, `NumericalAnalysis.FiniteVolume.mvSmoothnessIndicator_smul`, `NumericalAnalysis.FiniteVolume.mvSmoothnessIndicator_affine`, `NumericalAnalysis.FiniteVolume.ofReal_mvSmoothnessIndicator_affine`, `NumericalAnalysis.FiniteVolume.mvSmoothnessIndicator_affine_pos`, `NumericalAnalysis.FiniteVolume.mvSmoothnessIndicator_affine_unitCube`.

**Literature-linked results**

- *theorem, exact match* — Simplex normalization and consistency of WENO-JS and CWENO weights, permutation invariance of TENO two-stage reconstruction, and nonnegativity/affine evaluation of multidimensional smoothness indicators. (8 declarations; Jiang & Shu 1996; Fu, Hu & Adams 2016; Dumbser & Käser 2007)

**Sources**: [Hesthaven 2018](https://doi.org/10.1137/1.9781611975109), *Numerical Methods for Conservation Laws*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Jiang & Shu 1996](https://doi.org/10.1006/jcph.1996.0130), *Efficient Implementation of Weighted ENO Schemes*; [Fu, Hu & Adams 2016](https://doi.org/10.1016/j.jcp.2015.10.037), *A family of high-order targeted ENO schemes for compressible-fluid simulations*; [Dumbser & Käser 2007](https://doi.org/10.1016/j.jcp.2006.06.043), *Arbitrary high order non-oscillatory finite volume schemes on unstructured meshes for linear hyperbolic systems*; [Levy, Puppo & Russo 1999](https://doi.org/10.1051/m2an:1999152), *Central WENO schemes for hyperbolic systems of conservation laws*


### Non-Uniform Cartesian Grid Realization of Admissible TPFA Meshes

`PaperLib.NumericalAnalysis.FiniteVolume.TPFA.CartesianGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TPFA/CartesianGrid.lean) · 18 public theorems · 27 definitions · 977 lines

Constructs an admissible $d$-dimensional TPFA polyhedral finite-volume mesh (`AdmissibleMesh`) on a rectangular domain $\Omega = \prod_{k=1}^d (0, y_{k, N_k})$ from arbitrary positive grid widths $w_{k, j} > 0$ ($0 \le j < N_k$) and any Dirichlet/Neumann selection on the $2d$ coordinate sides, together with a concrete 2D non-uniform mixed-boundary nontrivial witness (`cartesianWitness2D`).

**Main declarations**

- `PaperLib.NumericalAnalysis.TPFA.CartesianGrid`: specification of a $d$-dimensional non-uniform Cartesian grid with positive widths and Dirichlet/Neumann side selection.
- `PaperLib.NumericalAnalysis.TPFA.CartesianGrid.node`, `CartesianGrid.domain`, `CartesianGrid.dirBoundary`, `CartesianGrid.neuBoundary`, `CartesianGrid.toAdmissibleMesh`
- `PaperLib.NumericalAnalysis.TPFA.cartesianWitness2D`, `PaperLib.NumericalAnalysis.TPFA.exists_nontrivial_admissibleMesh_2D`

**Literature-linked results**

- *theorem, exact match* — Proves strict monotonicity of Cartesian grid nodes, positive (d-1)-Hausdorff face measures, pairwise disjoint polyhedral cells, and existence of a nontrivial 2D mixed-boundary admissible TPFA mesh. (6 declarations; Eymard, Gallouët & Herbin 2000; Droniou, Eymard, Gallouët & Herbin 2010)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Droniou, Eymard, Gallouët & Herbin 2010](https://doi.org/10.1142/s0218202510004222), *A unified approach to mimetic finite difference, hybrid finite volume and mixed finite volume methods*


### TPFA Diamond-Cell Discrete Gradient and Droniou--Eymard Rank-1 Reconstruction

`PaperLib.NumericalAnalysis.FiniteVolume.TPFA.DiamondGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TPFA/DiamondGradient.lean) · 82 public theorems · 11 definitions · 1,120 lines

Develops the diamond-cell finite-volume discrete gradient, face-diamond piecewise-constant interpolation, and rank-1 adjusted test-function gradient reconstruction on admissible TPFA polyhedral meshes (`PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh`):

1. **Diamond geometry and domain integral splitting**: compactness, measurability, diameter bound `2 * M.meshSize`, null cell frontiers, and `setIntegral_domain_eq_sum_cell` / `setIntegral_domain_eq_sum_diamond`.
2. **Piecewise-constant cell, face-diamond, and diamond-gradient reconstructions**: `AdmissibleMesh.cellRecon`, `AdmissibleMesh.faceInterpSub`, `AdmissibleMesh.faceInterp`, `AdmissibleMesh.diamondGradVec`, `AdmissibleMesh.diamondGradOn`, `AdmissibleMesh.diamondGrad` with orientation independence, vanishing on Neumann diamonds, measurability/$L^p$ membership, exact face-interpolation integrals, and the exact $L^2$-norm identities $\int_\Omega \|G_{\mathcal{E}, S}(u)\|^2\,\mathrm{d}x = d \sum_{\sigma \in S} a_\sigma (u_{K_\sigma,\sigma} - u_{K_\sigma})^2$.
3. **Droniou--Eymard rank-1 adjusted test-function gradient reconstruction**: `AdmissibleMesh.cellSample`, `AdmissibleMesh.dirSample`, `AdmissibleMesh.rankOneGradVec`, `AdmissibleMesh.rankOneGradOn`, `AdmissibleMesh.rankOneGrad` with affine exactness, exact facewise/integral pairing identities against `diamondGradOn` and `faceInterp`, and uniform convergence to $\nabla \varphi$ as $\mathrm{size}_{\mathcal{T}} \to 0$.

**Main declarations**

- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_domain_eq_sum_cell`, `AdmissibleMesh.setIntegral_domain_eq_sum_diamond`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.cellRecon`, `AdmissibleMesh.faceInterpSub`, `AdmissibleMesh.faceInterp`, `AdmissibleMesh.diamondGradVec`, `AdmissibleMesh.diamondGradOn`, `AdmissibleMesh.diamondGrad`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_faceInterpSub_eq_sum`, `AdmissibleMesh.setIntegral_sq_faceInterpSub_eq_sum`, `AdmissibleMesh.setIntegral_abs_faceInterpSub_eq_sum`, `AdmissibleMesh.setIntegral_norm_sq_diamondGradOn`, `AdmissibleMesh.setIntegral_norm_sq_diamondGrad`, `AdmissibleMesh.setIntegral_norm_sq_diamondGrad_split`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.cellSample`, `AdmissibleMesh.dirSample`, `AdmissibleMesh.rankOneGradVec`, `AdmissibleMesh.rankOneGradOn`, `AdmissibleMesh.rankOneGrad`, `AdmissibleMesh.sum_volume_real_diamond_inner_diamondGradVec_rankOneGradVec`, `AdmissibleMesh.setIntegral_weighted_inner_diamondGradOn_rankOneGradOn`, `AdmissibleMesh.setIntegral_inner_diamondGradOn_rankOneGradOn`, `AdmissibleMesh.setIntegral_faceInterp_inner_diamondGrad_const`, `AdmissibleMesh.rankOneGradVec_affine`, `AdmissibleMesh.norm_rankOneGradVec_sub_gradient_le`, `AdmissibleMesh.tendsto_rankOneGrad_uniform`

**Literature-linked results**

- *theorem, exact match* — Proves domain integral splitting over cells and diamonds, exact L^2 norm scaling of the diamond gradient, affine consistency and dual orthogonality of the rank-1 gradient, and uniform convergence to smooth gradients. (8 declarations; Droniou & Eymard 2006; Droniou, Eymard, Gallouët & Herbin 2010; Eymard, Gallouët & Herbin 2000; Eymard & Gallouët 2003)

**Sources**: [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Droniou & Eymard 2006](https://doi.org/10.1007/s00211-006-0034-1), *A mixed finite volume scheme for anisotropic diffusion problems on any grid*; [Droniou, Eymard, Gallouët & Herbin 2010](https://doi.org/10.1142/s0218202510004222), *A unified approach to mimetic finite difference, hybrid finite volume and mixed finite volume methods*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Eymard & Gallouët 2003](https://doi.org/10.1137/s0036142901397083), *H-Convergence and Numerical Schemes for Elliptic Problems*


### TPFA Discrete-to-Continuous IBP Defect and Weak $L^2 \to H^1$ / $V$ Identification

`PaperLib.NumericalAnalysis.FiniteVolume.TPFA.DiamondWeakLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TPFA/DiamondWeakLimit.lean) · 5 public theorems · 0 definitions · 930 lines

Companion module to `PaperLib.NumericalAnalysis.FiniteVolume.TPFA.DiamondGradient` establishing:

1. **Cellwise discrete-to-continuous IBP defect estimates** (Eymard--Gallouët / Chainais-Hillairet--Liu--Peng): `AdmissibleMesh.abs_integral_cellRecon_div_add_diamondGrad_le` (global mixed-BC domain) and `AdmissibleMesh.abs_integral_cellRecon_div_add_diamondGradOn_sub_le` (adapted subdomains).
2. **Space-time weak $L^2 \to H^1$ and mixed-Dirichlet $L^2 \to V$ limit identification**: `hasSpaceTimeWeakGrad_of_tendsto_diamondGrad`, `hasSpaceTimeWeakGrad_of_tendsto_diamondGradOn_sub`, and `memBochnerL2V_of_tendsto_diamondGrad_zeroDir`.

**Main declarations**

- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.abs_integral_cellRecon_div_add_diamondGrad_le`, `AdmissibleMesh.abs_integral_cellRecon_div_add_diamondGradOn_sub_le`
- `PaperLib.NumericalAnalysis.TPFA.hasSpaceTimeWeakGrad_of_tendsto_diamondGrad`, `PaperLib.NumericalAnalysis.TPFA.hasSpaceTimeWeakGrad_of_tendsto_diamondGradOn_sub`, `PaperLib.NumericalAnalysis.TPFA.memBochnerL2V_of_tendsto_diamondGrad_zeroDir`

**Literature-linked results**

- *theorem, exact match* — Proves cellwise discrete-to-continuous integration-by-parts defect bounds and identifies space-time weak L^2 limits of TPFA diamond gradients as weak H^1 and mixed-Dirichlet V gradients. (5 declarations; Eymard & Gallouët 2003; Chainais-Hillairet, Liu & Peng 2003; Eymard, Gallouët & Herbin 2000; Droniou & Eymard 2006)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; Rudin 1991, *Functional Analysis*; [Eymard & Gallouët 2003](https://doi.org/10.1137/s0036142901397083), *H-Convergence and Numerical Schemes for Elliptic Problems*; [Chainais-Hillairet, Liu & Peng 2003](https://doi.org/10.1051/m2an:2003028), *Finite volume scheme for multi-dimensional drift-diffusion equations and convergence analysis*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Droniou & Eymard 2006](https://doi.org/10.1007/s00211-006-0034-1), *A mixed finite volume scheme for anisotropic diffusion problems on any grid*


### Mesh-Uniform Discrete Poincaré Inequalities on Admissible TPFA Meshes

`PaperLib.NumericalAnalysis.FiniteVolume.TPFA.DiscretePoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TPFA/DiscretePoincare.lean) · 2 public theorems · 0 definitions · 1,265 lines

Establishes the mesh-uniform mixed-Dirichlet discrete Poincaré inequality (`[EGH00, Lemma 9.1 / 10.2]`) on any connected bounded Lipschitz domain $\Omega \subseteq \mathbb{R}^d$ ($d > 0$) with closed Dirichlet boundary $\Gamma^{\mathrm{D}} \subseteq \partial\Omega$ satisfying $\mathcal{H}^{d-1}(\Gamma^{\mathrm{D}}) > 0$, together with a concrete 2D mixed-boundary witness on `cartesianWitness2D`, building on the ray-to-Dirichlet and convex Poincaré--Wirtinger estimates exported by `PaperLib.NumericalAnalysis.FiniteVolume.TPFA.DiscretePoincareBase`.

**Main declarations**

- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_sq_cellInterp_le_of_rayExit` (re-exported)
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_sq_cellInterp_le_of_neuFaces_empty` (re-exported)
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_sq_cellInterp_sub_avg_le_of_convex` (re-exported)
- `PaperLib.NumericalAnalysis.TPFA.exists_uniform_discretePoincare_of_isBoundedLipschitzDomain`
- `PaperLib.NumericalAnalysis.TPFA.exists_uniform_discretePoincare_witness_2D`

**Literature-linked results**

- *theorem, exact match* — Proves the mesh-uniform mixed-Dirichlet discrete Poincare inequality on connected bounded Lipschitz domains with positive-measure Dirichlet boundary and verifies a 2D mixed-boundary witness. (2 declarations; Eymard, Gallouët & Herbin 2000; Vohralík 2005; Eymard & Gallouët 2003)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Vohralík 2005](https://doi.org/10.1080/01630560500444533), *On the Discrete Poincaré–Friedrichs Inequalities for Nonconforming Approximations of the Sobolev Space H 1*; [Eymard & Gallouët 2003](https://doi.org/10.1137/s0036142901397083), *H-Convergence and Numerical Schemes for Elliptic Problems*


### Ray-Exit and Convex Poincaré--Wirtinger Inequalities on Admissible TPFA Meshes

`PaperLib.NumericalAnalysis.FiniteVolume.TPFA.DiscretePoincareBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TPFA/DiscretePoincareBase.lean) · 3 public theorems · 1 definitions · 1,031 lines

Develops mesh-uniform discrete Poincaré and Poincaré--Wirtinger inequalities (`[EGH00, Lemma 9.1 / 10.2]`) on $d$-dimensional admissible TPFA polyhedral finite-volume meshes (`PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh`), where every constant depends only on the domain geometry $(\Omega, \Gamma^{\mathrm{D}}, d)$ and is completely independent of the mesh $\mathcal{T}$, its mesh size $\mathrm{size}_{\mathcal{T}}$, and its regularity $\mathrm{reg}_{\mathcal{T}}$:

1. **Ray-to-Dirichlet $L^2$ bound** (`AdmissibleMesh.setIntegral_sq_cellInterp_le_of_rayExit`): if rays in a fixed unit direction $e$ from a measurable subset $S \subseteq \Omega$ exit $\Omega$ through the Dirichlet boundary $\Gamma^{\mathrm{D}}$ within distance $R$, then $\int_S (u_{\mathcal{T}})^2 \le (\mathrm{diam}\,\Omega)\, R \, |u|_{1, \mathcal{T}}^2$ (zero Dirichlet trace), using direct telescoping of face crossings along rays.
2. **Full-Dirichlet discrete Poincaré inequality (`[EGH00, Lemma 9.1]`)** (`AdmissibleMesh.setIntegral_sq_cellInterp_le_of_neuFaces_empty`): when $\partial\Omega \subseteq \Gamma^{\mathrm{D}}$ (in particular whenever $\mathcal{E}^{\mathrm{N}} = \emptyset$ and $\partial\Omega = \Gamma^{\mathrm{D}} \cup \overline{\Gamma^{\mathrm{N}}}$) on an open bounded domain $\Omega$, $\int_\Omega (u_{\mathcal{T}})^2 \le (\mathrm{diam}\,\Omega)^2 |u|_{1, \mathcal{T}}^2$.
3. **Convex Poincaré--Wirtinger inequality** (`AdmissibleMesh.setIntegral_sq_cellInterp_sub_avg_le_of_convex`): on any bounded measurable convex subset $U \subseteq \Omega$ with $\mathrm{vol}(U) > 0$, averaging the spatial translation estimate of `DiscreteTranslation` yields a uniform bound on $\int_U (u_{\mathcal{T}} - \bar u_U)^2$ depending only on $\mathrm{diam}\,U$, $\mathrm{diam}\, \Omega$, and $\mathrm{vol}(U)$.

**Main declarations**

- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_sq_cellInterp_le_of_rayExit`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_sq_cellInterp_le_of_neuFaces_empty`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_sq_cellInterp_sub_avg_le_of_convex`

**Literature-linked results**

- *theorem, exact match* — Proves mesh-uniform ray-to-Dirichlet, pure-Dirichlet, and convex Poincare-Wirtinger discrete L^2 inequalities on admissible d-dimensional TPFA polyhedral meshes. (3 declarations; Eymard, Gallouët & Herbin 2000; Vohralík 2005)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Vohralík 2005](https://doi.org/10.1080/01630560500444533), *On the Discrete Poincaré–Friedrichs Inequalities for Nonconforming Approximations of the Sobolev Space H 1*


### Discrete Sobolev Spaces, Lipschitz Projections, and Discrete Poincaré Coercivity

`PaperLib.NumericalAnalysis.FiniteVolume.TPFA.DiscreteSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TPFA/DiscreteSobolev.lean) · 46 public theorems · 7 definitions · 1,114 lines

Develops the discrete $L^p$ / $H^1$ functional analysis on $d$-dimensional admissible TPFA polyhedral finite-volume meshes (`PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh`):

- Piecewise-constant cell reconstruction (`cellInterp`), cell and face integral averages (`cellAvg`, `faceAvg`), discrete $H^1$ seminorms (`discreteH1SeminormSq`) and adapted subdomain discrete $H^1$ seminorms (`subDiscreteH1SeminormSq`).
- Stability of cell/face integral averages and center/mirror-center evaluations of Lipschitz functions in the discrete $H^1$ seminorm with exact constant $(d / \mathrm{reg}_{\mathcal{T}}^2)\,\mathrm{vol}(\Omega) L^2$ (`discreteH1SeminormSq_cellAvg_le`, `discreteH1SeminormSq_center_le`, `[EGH00, Lemma 9.4]`, `[ACM17, §4.4]`).
- Discrete Poincaré coercivity on connected Dirichlet meshes (`exists_discretePoincare_of_connected_dirichlet`, `[EGH00, Lemma 9.1]`), plus `[Nontrivial]` positive and sharpness witnesses on 2D non-uniform Cartesian grids (`exists_nonzero_zero_discreteH1_of_empty_dir`).

**Main declarations**

- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.cellInterp`, `AdmissibleMesh.cellAvg`, `AdmissibleMesh.faceAvg`, `AdmissibleMesh.discreteH1SeminormSq`, `AdmissibleMesh.subDiscreteH1SeminormSq`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_cellInterp_eq_sum`, `AdmissibleMesh.setIntegral_sq_cellInterp_eq_sum`, `AdmissibleMesh.setIntegral_abs_cellInterp_eq_sum`, `AdmissibleMesh.cellInterp_comp_ae_eq`, `AdmissibleMesh.cellInterp_comp_ae_eq_subDomain`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.discreteH1SeminormSq_eq_sum_univ`, `AdmissibleMesh.discreteH1SeminormSq_comp_lipschitz_le`, `AdmissibleMesh.subDiscreteH1SeminormSq_comp_lipschitz_le`, `AdmissibleMesh.discreteH1SeminormSq_cellAvg_le`, `AdmissibleMesh.discreteH1SeminormSq_center_le`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.exists_discretePoincare_of_connected_dirichlet`
- `PaperLib.NumericalAnalysis.TPFA.exists_nonzero_zero_discreteH1_of_empty_dir`

**Literature-linked results**

- *theorem, exact match* — Proves Lipschitz composition stability, discrete H^1 stability of cell-average and center projections of Lipschitz functions, and discrete Poincare coercivity on connected Dirichlet meshes. (5 declarations; Eymard, Gallouët & Herbin 2000; Vohralík 2005; Chainais-Hillairet, Liu & Peng 2003)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Vohralík 2005](https://doi.org/10.1080/01630560500444533), *On the Discrete Poincaré–Friedrichs Inequalities for Nonconforming Approximations of the Sobolev Space H 1*; [Droniou, Eymard, Gallouët & Herbin 2010](https://doi.org/10.1142/s0218202510004222), *A unified approach to mimetic finite difference, hybrid finite volume and mixed finite volume methods*; [Chainais-Hillairet, Liu & Peng 2003](https://doi.org/10.1051/m2an:2003028), *Finite volume scheme for multi-dimensional drift-diffusion equations and convergence analysis*


### Spatial Translation Equicontinuity on Admissible TPFA Meshes

`PaperLib.NumericalAnalysis.FiniteVolume.TPFA.DiscreteTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TPFA/DiscreteTranslation.lean) · 6 public theorems · 2 definitions · 992 lines

Develops the Eymard--Gallouët--Herbin (`[EGH00, Lemma 9.3]`) spatial $L^2$ and $L^1$ translation equicontinuity estimates on $d$-dimensional admissible TPFA polyhedral finite-volume meshes (`PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh`), both globally on $\Omega$ and locally on adapted subdomains $\Omega_i$:

- Swept-face prism sets (`faceSweep`) and their exact $d$-dimensional Lebesgue volume formula $\mathrm{vol}(S_\sigma(\xi)) = |\langle \xi, \nu_\sigma \rangle|\, m_\sigma$ (`volume_real_faceSweep`).
- Segment-crossing face decomposition and telescoping along generic segments inside $\Omega$, yielding sharp global and subdomain $L^2$ translation bounds with constant $|\xi|(|\xi| + 2\,\mathrm{size}_{\mathcal{T}})$ independent of both ambient dimension $d$ and mesh regularity (`setIntegral_sq_cellInterp_add_sub_le`, `setIntegral_sq_cellInterp_add_sub_le_subDiscrete`).
- $L^1$ translation bounds on compact subsets via Cauchy--Schwarz (`setIntegral_abs_cellInterp_add_sub_le`, `setIntegral_abs_cellInterp_add_sub_le_subDiscrete`).

**Main declarations**

- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.faceSweep`, `AdmissibleMesh.volume_real_faceSweep`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_sq_cellInterp_add_sub_le`, `AdmissibleMesh.setIntegral_sq_cellInterp_add_sub_le_subDiscrete`, `AdmissibleMesh.setIntegral_abs_cellInterp_add_sub_le`, `AdmissibleMesh.setIntegral_abs_cellInterp_add_sub_le_subDiscrete`

**Literature-linked results**

- *theorem, exact match* — Proves the exact swept-face Lebesgue volume formula and Eymard-Gallouet-Herbin global and subdomain L^2 and L^1 spatial translation equicontinuity estimates. (5 declarations; Eymard, Gallouët & Herbin 2000; Chainais-Hillairet, Liu & Peng 2003; Eymard & Gallouët 2003)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Chainais-Hillairet, Liu & Peng 2003](https://doi.org/10.1051/m2an:2003028), *Finite volume scheme for multi-dimensional drift-diffusion equations and convergence analysis*; [Eymard & Gallouët 2003](https://doi.org/10.1137/s0036142901397083), *H-Convergence and Numerical Schemes for Elliptic Problems*


### Admissible TPFA Polyhedral Finite-Volume Mesh

`PaperLib.NumericalAnalysis.FiniteVolume.TPFA.Mesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TPFA/Mesh.lean) · 73 public theorems · 16 definitions · 1,277 lines

Formalizes $d$-dimensional admissible two-point flux approximation (TPFA) polyhedral finite-volume meshes (`AdmissibleMesh`) on $\Omega \subseteq \mathbb{R}^d$ ($d \ge 1$) with mixed Dirichlet/Neumann boundary partition $(\Gamma^{\mathrm{D}}, \Gamma^{\mathrm{N}})$: control volumes, faces, outward normals, distances, transmissivities, mesh size/regularity, mirror values, and half-diamonds/diamonds with exact $d$-dimensional volumes. (Cellwise Gauss--Green, subdomain adaptation, and discrete summation by parts live in `MeshCalculus.lean`; the non-uniform Cartesian grid realization and mixed-boundary witness live in `CartesianGrid.lean`.)

**Main declarations**

- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh`, `AdmissibleMesh.cellMeasure`, `AdmissibleMesh.faceMeasure`, `AdmissibleMesh.distCellFace`, `AdmissibleMesh.distFace`, `AdmissibleMesh.transmissivity`, `AdmissibleMesh.meshSize`, `AdmissibleMesh.regularity`, `AdmissibleMesh.mirror`, `AdmissibleMesh.mirrorCenter`, `AdmissibleMesh.halfDiamond`, `AdmissibleMesh.diamond`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.outNormal_int_neg`, `AdmissibleMesh.distFace_int_eq_add`, `AdmissibleMesh.distFace_int_eq_dist`, `AdmissibleMesh.distFace_le_two_mul_meshSize`, `AdmissibleMesh.regularity_pos`, `AdmissibleMesh.regularity_le_one`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.volume_real_halfDiamond`, `AdmissibleMesh.volume_real_diamond`, `AdmissibleMesh.diamond_eq_convexHull_of_inter_nonempty`, `AdmissibleMesh.sum_volume_real_halfDiamond_eq_cellMeasure`, `AdmissibleMesh.sum_volume_real_diamond_eq_volume_real`

**Literature-linked results**

- *theorem, exact match* — Proves TPFA orthogonality between cell-center displacements and face normals, exact d-dimensional half-diamond and diamond volumes, transmissivity-volume relations, and cell-face summation exchange. (8 declarations; Eymard, Gallouët & Herbin 2000; Droniou & Eymard 2006; Droniou, Eymard, Gallouët & Herbin 2010)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Droniou & Eymard 2006](https://doi.org/10.1007/s00211-006-0034-1), *A mixed finite volume scheme for anisotropic diffusion problems on any grid*; [Droniou, Eymard, Gallouët & Herbin 2010](https://doi.org/10.1142/s0218202510004222), *A unified approach to mimetic finite difference, hybrid finite volume and mixed finite volume methods*


### Cellwise Gauss--Green, Subdomain Adaptation, and Discrete Summation by Parts

`PaperLib.NumericalAnalysis.FiniteVolume.TPFA.MeshCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TPFA/MeshCalculus.lean) · 14 public theorems · 7 definitions · 373 lines

Develops the calculus and discrete algebraic identities on admissible TPFA polyhedral meshes (`PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh`):

- Cellwise Gauss--Green divergence bridge for $C^1$ vector fields and scalar directional derivatives (`setIntegral_cell_trace_fderiv`, `setIntegral_cell_fderiv_apply`).
- Subdomain adaptation and weighted harmonic face permeabilities (`IsAdaptedToSubdomains`, `subIdx`, `subCells`, `interfaceFaces`, `subFaces`, `edgePerm`, `subPerm`, `edgePerm_subPerm_of_mem_subFaces`, `edgePerm_pos`).
- Discrete summation by parts for conservative fluxes (homogeneous and inhomogeneous Dirichlet traces) and the TPFA discrete energy identity (`sum_cell_flux_mul_eq_sum_face`, `sum_cell_flux_mul_eq_sum_face_inhomog`, `sum_cell_tpfa_flux_mul_eq_sum_face`).

**Main declarations**

- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_cell_trace_fderiv`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.setIntegral_cell_fderiv_apply`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.IsAdaptedToSubdomains`, `AdmissibleMesh.subIdx`, `AdmissibleMesh.subCells`, `AdmissibleMesh.interfaceFaces`, `AdmissibleMesh.subFaces`, `AdmissibleMesh.edgePerm`, `AdmissibleMesh.subPerm`, `AdmissibleMesh.edgePerm_subPerm_of_mem_subFaces`, `AdmissibleMesh.edgePerm_pos`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.sum_cell_flux_mul_eq_sum_face`, `AdmissibleMesh.sum_cell_flux_mul_eq_sum_face_inhomog`, `AdmissibleMesh.sum_cell_tpfa_flux_mul_eq_sum_face`

**Literature-linked results**

- *theorem, exact match* — Proves cellwise Gauss-Green identities for C^1 fields, positivity of harmonic-weighted face permeabilities, and discrete summation by parts for conservative and inhomogeneous TPFA fluxes. (6 declarations; Eymard, Gallouët & Herbin 2000; Eymard & Gallouët 2003; Droniou, Eymard, Gallouët & Herbin 2010)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Droniou, Eymard, Gallouët & Herbin 2010](https://doi.org/10.1142/s0218202510004222), *A unified approach to mimetic finite difference, hybrid finite volume and mixed finite volume methods*; [Eymard & Gallouët 2003](https://doi.org/10.1137/s0036142901397083), *H-Convergence and Numerical Schemes for Elliptic Problems*


### Symmetric Two-Point Upwind Mobility, Flux Calculus, and Conductance Networks

`PaperLib.NumericalAnalysis.FiniteVolume.TPFA.Upwind` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TPFA/Upwind.lean) · 54 public theorems · 9 definitions · 1,373 lines

Reusable TPFA upwind mobility and flux calculus, min/max-mobility dissipation bounds, connected Dirichlet conductance network coercivity and bijectivity, graph-path pressure bounds, Schaefer homotopy existence, and Crandall--Tartar monotone uniqueness on arbitrary finite cell and Dirichlet boundary-face index types.

**Main declarations (`PaperLib.NumericalAnalysis.TPFA`)**

- **Upwind calculus**: `upwindMobility`, `upwindFlux`, regime/symmetry/bound/affine/pos-part lemmas, `continuous_upwindFlux`, `exists_no_upwind_solution_of_discontinuous`, `monotone_upwindFlux_left`, `antitone_upwindFlux_right`.
- **Min/max dissipation**: `isGreatest_image_uIcc_of_monotone`, `isLeast_image_uIcc_of_monotone`, `upwindMobility_eq_hardy`, `upwindMobility_mul_eq_hardy`, `max_mobility_mul_le_upwindMobility_mul`, `max_mobility_sq_le_upwindMobility_mul_add`, `max_mobility_sq_le_upwindMobility_sq_add`.
- **Conductance networks**: `IsConnectedDirichletNetwork`, `lumpedDirWeight`, `dirichletEnergy`, `dirichletLaplacian`, `sum_mul_dirichletLaplacian_eq_dirichletEnergy`, `exists_coercive_const_dirichletEnergy`, `dirichletLaplacianEquiv`, `dirichletLaplacianContinuousEquiv`.
- **Bounds, existence, uniqueness**: `exists_lower_bound_of_edge_dissipation`, `exists_upper_bound_of_edge_dissipation`, `upwindResidual`, `upwindResidual_homotopy_eq`, `exists_upwindSolution_of_homotopy_bound`, `norm_le_of_homotopy_solution`, `eq_of_upwindSolution`.
- **Witnesses**: `isConnectedDirichletNetwork_finTwo`, `not_isConnectedDirichletNetwork_zeroDir_finTwo`, `exists_nonunique_pureNeumann_saturated_finTwo`.

**Literature-linked results**

- *theorem, exact match* — Proves continuity, skew-symmetry, and monotonicity of the upwind two-point flux, coercivity of connected Dirichlet networks, Schaefer homotopy existence, and Crandall-Tartar monotone uniqueness. (7 declarations; Eymard, Gallouët & Herbin 2000; Chainais-Hillairet, Liu & Peng 2003; Schaefer 1955; Crandall & Tartar 1980)

**Sources**: [Zeidler 1986](https://doi.org/10.1007/978-1-4612-4838-5), *Nonlinear Functional Analysis and its Applications*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*; [Chainais-Hillairet, Liu & Peng 2003](https://doi.org/10.1051/m2an:2003028), *Finite volume scheme for multi-dimensional drift-diffusion equations and convergence analysis*; [Schaefer 1955](https://doi.org/10.1007/bf01362380), *Über die Methode der a priori-Schranken*; [Crandall & Tartar 1980](https://doi.org/10.1090/s0002-9939-1980-0553381-x), *Some Relations Between Nonexpansive and Order Preserving Mappings*


### Tadmor Numerical Entropy Flux, Cell Entropy Dissipation, and LeFloch–Mercier–Rohde Combinations

`PaperLib.NumericalAnalysis.FiniteVolume.TadmorEntropyFlux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/TadmorEntropyFlux.lean) · 72 public theorems · 9 definitions · 890 lines

Reusable finite-volume infrastructure on scalar (`ℝ`) and system (`Fin m → ℝ` / `EuclideanSpace ℝ (Fin m)`) state spaces: attained scalar Godunov Riemann interface states and entropy fluxes, Osher–Tadmor and Lax staggered cell entropy inequalities, Tadmor's system numerical entropy flux and cell-entropy-dissipative flux pairs, and LeFloch–Mercier–Rohde $2p$-point conservative flux combinations.

**Main declarations**

- **Scalar Godunov interface states & regularity**: `isConsistentFlux_godunovFlux`, `godunovInterfaceState`, `godunovInterfaceState_def`, `godunovInterfaceState_self`, `godunovInterfaceState_mem_uIcc`, `apply_godunovInterfaceState_eq_godunovFlux`, `godunovFlux_le_of_le`, `le_godunovFlux_of_le`, `godunovFlux_neg_swap`, `abs_godunovFlux_sub_le`, `lipschitzOnWith_godunovFlux`, `locallyLipschitz_godunovFlux`, `godunovFlux_half_sq`, `godunovFlux_half_sq_two_zero`, `godunovFlux_half_sq_neg_one_one`.
- **Scalar entropy inequalities**: `godunovEntropyFlux`, `godunovEntropyFlux_def`, `godunovEntropyFlux_self`, `isConsistentFlux_godunovEntropyFlux`, `godunov_halfCell_entropy_right`, `godunov_halfCell_entropy_left`, `godunov_cell_entropy_ineq`, `godunov_semidiscrete_entropy_le`, `staggeredLaxFriedrichs_entropy_ineq`.
- **System Tadmor flux & cell-dissipative pairs**: `tadmorNumericalEntropyFlux`, `tadmorNumericalEntropyFlux_def`, `tadmorNumericalEntropyFlux_apply`, `tadmorNumericalEntropyFlux_eq_fluxPotential`, `tadmorNumericalEntropyFlux_halfCell_right_sub`, `tadmorNumericalEntropyFlux_halfCell_left_sub`, `tadmorNumericalEntropyFlux_self_of_isConsistentFlux`, `tadmorNumericalEntropyFlux_halfCell_right_of_ec`, `tadmorNumericalEntropyFlux_halfCell_left_of_ec`, `tadmorNumericalEntropyFlux_three_point_of_ec`, `isConsistentFlux_tadmorNumericalEntropyFlux`, `isSymmetricFlux_tadmorNumericalEntropyFlux`, `IsCellEntropyDissipativePair`, `isCellEntropyDissipativePair_def`, `isCellEntropyDissipativePair_iff`, `isCellEntropyDissipativePair_iff_halfCell`, `isCellEntropyDissipativePair_of_isEntropyStableFlux`, `isCellEntropyDissipativePair_of_isEntropyConservativeFlux`, `isEntropyStableFlux_iff_exists_cellEntropyDissipativePair`, `isCellEntropyDissipativePair_scalarGodunov`, `laxFriedrichs_halfCell_entropy_right`, `laxFriedrichs_halfCell_entropy_left`, `isCellEntropyDissipativePair_laxFriedrichs_pi`, `isCellEntropyDissipativePair_laxFriedrichs`, `isCellEntropyDissipativePair_laxFriedrichs_advection`.
- **LeFloch–Mercier–Rohde combinations**: `lmrFlux`, `lmrFlux_def`, `lmrFlux_zero`, `lmrFlux_const_eq`, `lmrFlux_const`, `lmrFlux_const_of_isConsistentFlux`, `lmrFlux_sub_pred_eq`, `lmrFlux_sub_lmrFlux_pred`, `IsLMROrderCoeffs`, `isLMROrderCoeffs_def`, `isLMROrderCoeffs_iff`, `lmrCoeffs2`, `lmrCoeffs2_def`, `lmrCoeffs3`, `lmrCoeffs3_def`, `lmrCoeffs4`, `lmrCoeffs4_def`, `isLMROrderCoeffs_lmrCoeffs2`, `isLMROrderCoeffs_lmrCoeffs3`, `isLMROrderCoeffs_lmrCoeffs4`, `exists_neg_of_isLMROrderCoeffs`, `lmrFlux_entropy_conservation`, `sum_Icc_lmrFlux_entropy_conservation`.

**Literature-linked results**

- *theorem, exact match* — Godunov and staggered Lax–Friedrichs cell entropy inequalities, equivalence of Tadmor entropy stability with cell-entropy dissipation, and high-order entropy conservation of LeFloch–Mercier–Rohde fluxes. (11 declarations; Tadmor 1987; Tadmor 2003; Osher 1984; Lax 1971)

**Sources**: [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Godlewski & Raviart 1996](https://doi.org/10.1007/978-1-4612-0713-9), *Numerical Approximation of Hyperbolic Systems of Conservation Laws*; [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Tadmor 1987](https://doi.org/10.1090/s0025-5718-1987-0890255-3), *The Numerical Viscosity of Entropy Stable Schemes for Systems of Conservation Laws. I*; [Tadmor 2003](https://doi.org/10.1017/s0962492902000156), *Entropy stability theory for difference approximations of nonlinear conservation laws and related time-dependent problems*; [Osher 1984](https://doi.org/10.1137/0721016), *Riemann Solvers, the Entropy Condition, and Difference Approximations*; [LeFloch, Mercier & Rohde 2002](https://doi.org/10.1137/s003614290240069x), *Fully Discrete, Entropy Conservative Schemes of Arbitrary Order*; [Lax 1971](https://doi.org/10.1016/b978-0-12-775850-3.50018-2), *Shock Waves and Entropy*


### Three-Argument Minmod Extensions, Generalized MUSCL Bounds, and Finite-Cell Conservation

`PaperLib.NumericalAnalysis.FiniteVolume.ThreeArgMinmod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/ThreeArgMinmod.lean) · 38 public theorems · 1 definitions · 516 lines

Reusable one-dimensional finite-volume extensions built directly on the canonical carriers `minmod3`, `genMinmodSlope`, `genMusclLeftPlus`, and `genMusclRightMinus` from `PaperLib.NumericalAnalysis.FiniteVolume.CentralUpwind`, together with finite-cell discrete conservation on `Fin M` (`finCellFluxDiff`):

1. **Additional `minmod3` algebraic and ordering lemmas** (`\label{prop:tam-minmod3-ext}`): right-associated composition `minmod3_eq_minmod_minmod`, outer transposition `minmod3_comm_outer`, pairwise opposite-sign vanishing (`minmod3_eq_zero_of_mul_nonpos_left`, `minmod3_eq_zero_of_mul_nonpos_right`, `minmod3_eq_zero_of_mul_nonpos_outer`), middle-argument one-sided bounds (`minmod3_le_mid_of_nonneg`, `mid_le_minmod3_of_nonpos`), and collinear amplification (`minmod3_mul_self_of_one_le`).
2. **Additional generalized $\theta$-MUSCL properties** (`\label{thm:tam-theta-muscl-ext}`): mesh-width slope equivalences (`genMusclRightMinus_eq_of_genMinmodSlope`, `genMusclLeftPlus_eq_of_genMinmodSlope`), stencil-swap reflection duality (`genMusclLeftPlus_eq_genMusclRightMinus_swap`, `genMusclRightMinus_eq_genMusclLeftPlus_swap`), positive-scaling and translation equivariance (`genMusclRightMinus_const_mul`, `genMusclLeftPlus_const_mul`, `genMusclRightMinus_add_const`, `genMusclLeftPlus_add_const`), unrestricted-$\theta$ extremum clipping, `[lo, hi]` box invariance (`genMusclRightMinus_mem_Icc_box`, `genMusclLeftPlus_mem_Icc_box`), and componentwise vector-sum bounds on `ι → ℝ` (`sum_genMusclRightMinus_nonneg`, `sum_genMusclLeftPlus_nonneg`, `sum_genMusclRightMinus_le_add`, `sum_genMusclLeftPlus_le_add`).
3. **Finite-cell conservative flux differences and summation by parts on `Fin M`** (`\label{thm:tam-fin-noflux-conservation}`): `finCellFluxDiff`, full grid telescoping (`sum_finCellFluxDiff`), zero-boundary conservation (`sum_finCellFluxDiff_eq_zero`), contiguous cluster telescoping (`sum_Icc_finCellFluxDiff`), and scalar and `dotProduct` discrete summation by parts with boundary terms and under no-flux boundary conditions (`sum_mul_finCellFluxDiff_eq_neg_sum`, `sum_dotProduct_finCellFluxDiff_eq_neg_sum`).
4. **Sharpness counterexamples and multicomponent overshoot witnesses** (`\label{prop:tam-theta-muscl-witnesses}`): loss of second-order affine exactness when $\theta < 1$ (`genMusclRightMinus_affine_lt_of_lt_one`), universal unit-interval overshoot when $\theta > 2$ (`exists_genMusclRightMinus_gt_one_mem_Icc_of_two_lt`), and two-species unit-simplex sum overshoot under independent componentwise reconstruction (`exists_sum_genMusclRightMinus_gt_one_fin_two`).

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `minmod3_eq_minmod_minmod`, `minmod3_comm_outer`, `minmod3_eq_zero_of_mul_nonpos_left`, `minmod3_eq_zero_of_mul_nonpos_right`, `minmod3_eq_zero_of_mul_nonpos_outer`, `minmod3_le_mid_of_nonneg`, `mid_le_minmod3_of_nonpos`, `minmod3_mul_self_of_one_le`, `genMusclRightMinus_eq_of_genMinmodSlope`, `genMusclLeftPlus_eq_of_genMinmodSlope`, `genMusclLeftPlus_eq_genMusclRightMinus_swap`, `genMusclRightMinus_eq_genMusclLeftPlus_swap`, `genMusclRightMinus_const_mul`, `genMusclLeftPlus_const_mul`, `genMusclRightMinus_add_const`, `genMusclLeftPlus_add_const`, `genMinmodSlope_eq_zero_of_extremum_unrestricted`, `genMusclLeftPlus_eq_of_extremum_unrestricted`, `genMusclRightMinus_eq_of_extremum_unrestricted`, `genMusclRightMinus_mem_Icc_box`, `genMusclLeftPlus_mem_Icc_box`, `sum_genMusclRightMinus_nonneg`, `sum_genMusclLeftPlus_nonneg`, `sum_genMusclRightMinus_le_add`, `sum_genMusclLeftPlus_le_add`, `finCellFluxDiff`, `sum_finCellFluxDiff`, `sum_finCellFluxDiff_eq_zero`, `sum_Icc_finCellFluxDiff`, `sum_mul_finCellFluxDiff`, `sum_mul_finCellFluxDiff_eq_neg_sum`, `sum_dotProduct_finCellFluxDiff`, `sum_dotProduct_finCellFluxDiff_eq_neg_sum`, `genMusclRightMinus_affine_lt_of_lt_one`, `one_lt_genMusclRightMinus_of_two_lt`, `exists_genMusclRightMinus_gt_one_mem_Icc_of_two_lt`, `exists_sum_genMusclRightMinus_gt_one_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Box-preservation and nonnegativity of generalized θ-MUSCL reconstructions and discrete summation-by-parts / conservation identities for finite-cell flux differences. (8 declarations; Kurganov & Tadmor 2000; Nessyahu & Tadmor 1990; Sweby 1984)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Kurganov & Tadmor 2000](https://doi.org/10.1006/jcph.2000.6459), *New High-Resolution Central Schemes for Nonlinear Conservation Laws and Convection–Diffusion Equations*; [Nessyahu & Tadmor 1990](https://doi.org/10.1016/0021-9991(90)90260-8), *Non-oscillatory central differencing for hyperbolic conservation laws*; [Sweby 1984](https://doi.org/10.1137/0721062), *High Resolution Schemes Using Flux Limiters for Hyperbolic Conservation Laws*


### The Ultra-Bee Anti-Dissipative Finite-Volume Scheme

`PaperLib.NumericalAnalysis.FiniteVolume.UltraBee` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteVolume/UltraBee.lean) · 40 public theorems · 9 definitions · 627 lines

Formalization of the Ultra-Bee (`UB`) anti-dissipative finite-volume scheme (Després–Lagoutière 2001; Bokanowski–Zidani 2007) on uniform one-dimensional grids `ℤ → ℝ`:

1. **Positive- and negative-CFL Ultra-Bee numerical fluxes**: lower/upper limiter bounds `ubLowerPos`, `ubUpperPos`, `ubLowerNeg`, `ubUpperNeg`, clamped interface fluxes `ubFluxPos` (at $x_{j+1/2}$ for $\nu \ge 0$) and `ubFluxNeg` (at $x_{j-1/2}$ for $\nu < 0$), exact spatial reflection duality `ubFluxNeg_eq_ubFluxPos_reflect`, and the Després–Lagoutière flux limiter bridge `ubFluxLimiter`.
2. **Flux consistency and local/global $L^\infty$-stability**: proof that for all $|\nu| \le 1$, each interface flux lies in the closed interval between its two adjacent cell averages (`ubFluxPos_mem_Icc_adj`, `ubFluxNeg_mem_Icc_adj`), and both the scalar advection step `ubAdvectStep` and the two-speed Hamilton–Jacobi step `ubHJStep` preserve adjacent cell min-max intervals (`ubAdvectStep_mem_Icc`, `ubHJStep_mem_Icc`) and uniform $L^\infty$ bounds (`abs_ubAdvectStep_le`).
3. **Harten incremental form and unconditional TVD**: explicit nonnegative backward/forward incremental coefficients (`ubAdvectStep_eq_hartenIncremental_pos`, `ubAdvectStep_eq_hartenIncremental_neg`) yielding summability (`hasBoundedDiscreteTV_ubAdvectStep`) and total variation diminution (`discreteTotalVariation_ubAdvectStep_le`) via `discreteTotalVariation_le_of_hartenIncremental`.
4. **Exact step-function transport and CFL sharpness**: concrete witness of exact propagation of a discrete step function at $\nu = 1/2$ (`ubAdvectStep_unitStep_half_exact`) and a CFL $> 1$ instability counterexample (`not_ubAdvectStep_mem_Icc_of_two`).

**Main declarations**

- `NumericalAnalysis.FiniteVolume`: `ubLowerPos`, `ubUpperPos`, `ubFluxPos`, `ubLowerNeg`, `ubUpperNeg`, `ubFluxNeg`, `ubAdvectStep`, `ubHJStep`, `ubFluxLimiter`, `ubLowerPos_le_self`, `self_le_ubUpperPos`, `ubLowerPos_le_ubUpperPos`, `ubFluxPos_mem_Icc_bounds`, `ubFluxPos_mem_Icc_adj`, `ubFluxPos_const`, `ubFluxNeg_eq_ubFluxPos_reflect`, `ubFluxNeg_mem_Icc_adj`, `ubFluxNeg_const`, `ubAdvectStep_eq_reflect`, `ubAdvectStep_const`, `ubAdvectStep_mem_Icc`, `ubAdvectStep_mem_Icc_global`, `abs_ubAdvectStep_le`, `ubHJStep_mem_Icc`, `ubAdvectStep_eq_hartenIncremental_pos`, `ubAdvectStep_eq_hartenIncremental_neg`, `hasBoundedDiscreteTV_ubAdvectStep`, `discreteTotalVariation_ubAdvectStep_le`, `ubFluxLimiter_eq_ubFluxPos`, `ubAdvectStep_unitStep_half_exact`, `not_ubAdvectStep_mem_Icc_of_two`.

**Literature-linked results**

- *theorem, exact match* — Reflection duality, discrete maximum principle, Harten TVD stability, limiter equivalence, and exact diffusion-free propagation of unit step profiles by Ultra-Bee. (7 declarations; Després & Lagoutière 2001; Bokanowski & Zidani 2005; Harten 1983)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Bouchut 2004](https://doi.org/10.1007/b93802), *Nonlinear Stability of Finite Volume Methods for Hyperbolic Conservation Laws*; [Roe 1985](https://openalex.org/W3043295670), *Some contributions to the modelling of discontinuous flows*; [Després & Lagoutière 2001](https://doi.org/10.1023/a:1013298408777), *Contact Discontinuity Capturing Schemes for Linear Advection and Compressible Gas Dynamics*; [Bokanowski & Zidani 2005](https://doi.org/10.1007/s10915-005-9017-0), *Anti-Dissipative Schemes for Advection and Application to Hamilton–Jacobi–Bellmann Equations*; [Harten 1983](https://doi.org/10.1016/0021-9991(83)90136-5), *High resolution schemes for hyperbolic conservation laws*


