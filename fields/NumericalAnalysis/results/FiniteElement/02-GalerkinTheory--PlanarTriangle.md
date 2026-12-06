# Finite Element — GalerkinTheory – PlanarTriangle

Area `PaperLib.NumericalAnalysis.FiniteElement` of DeepMind's PaperLib: 256 modules, 11,497 public theorems, 2,580 definitions. This file is part 2 of 4 (86 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GalerkinTheory/BrezziSaddlePoint` | 28 | Babuška–Brezzi Inf–Sup Theory, Saddle-Point Systems, and Fortin's Criterion |
| `GalerkinTheory/CeaStrangDuality` | 36 | Abstract Finite Element Error Theory: Céa, Strang, and Aubin–Nitsche |
| `GaussLobatto1D/Assembly` | 34 | Assembled 1D Mass-Lumped GLL Matrices, Periodic Truncation PSD, and Nodal Basis |
| `GaussLobatto1D/Reference` | 36 | One-Dimensional Gauss–Lobatto–Legendre Mesh, Weights, and Reference Stiffness Matrix |
| `GhostPenalty` | 91 | Unfitted Active Submeshes, Cut-Ratio Weights, and Ghost Penalty Stabilization |
| `GoalWeightedResidual` | 80 | Goal-Weighted Residual Error Estimation, ERM Polarization, and Ball Mollifiers |
| `GradientDiscretisation/Basic` | 63 | Spatial Gradient Discretisations, Induced Hilbert Spaces, Poincaré Bounds, and Time Grids |
| `GradientDiscretisation/DualNorm` | 32 | Discrete Dual Norm, Discrete Poisson Operator, and Weighted Energy Norms |
| `GradientDiscretisation/PiecewiseConstant` | 23 | Piecewise-Constant Gradient Discretisations and Concrete Two-Cell Witness |
| `GradientRecovery/CartesianPPR` | 35 | Cartesian Polynomial-Preserving Gradient Recovery and Polynomial Preservation |
| `GradientRecovery/ErrorIndicator` | 41 | Recovery-Based A Posteriori Error Indicators, Superconvergence, and Asymptotic Exactness |
| `GradientRecovery/InterpolationError` | 11 | Sobolev Embedding and Tensor-Product `Q_r` Lagrange Interpolation Error Estimates |
| `GradientRecovery/LeastSquares` | 46 | Discrete Least-Squares Polynomial Fitting and Nodal Polynomial-Preserving Recovery |
| `GradientRecovery/PatchBoundedness` | 21 | Cell Super-Patches and Sobolev Boundedness of Cartesian Gradient Recovery |
| `GradientRecovery/RecoveryConsistency` | 3 | Sobolev `W^{r+2, ∞}` Consistency and Sharpness Witnesses for Cartesian PPR Gradient Recovery |
| `GradientRecovery/SmoothConsistency` | 6 | Smooth and Sobolev `H^{r+2}` Consistency of Cartesian PPR Gradient Recovery |
| `GradientRecovery/TensorLagrange` | 87 | Arbitrary-Degree Tensor-Product `Q_r` Lagrange Elements on Cartesian Hyperrectangles |
| `HilbertComplex/Basic` | 115 | Real Hilbert Complexes, Hodge Decomposition, and the Mixed Hodge–Laplacian |
| `HilbertComplex/CanonicalProjection` | 12 | Arnold–Li Generalized Canonical Projection |
| `HilbertComplex/DiscreteHodge` | 65 | Conforming Discrete Subcomplexes, Discrete Hodge Decomposition, and Cochain Projections |
| `HilbertComplex/RieszMass` | 19 | Riesz Mass Isomorphisms, Dual Discrete Differentials, and Weighted `L²` Pairings |
| `HilbertComplex/Subcomplex` | 30 | Coexact Consistency, Harmonic Gap, and Mixed Hodge–Laplacian Harmonic Error |
| `HybridizableDG/BrokenSpace` | 143 | Broken Polynomial Spaces, Trace Faithfulness, and Integration by Parts |
| `HybridizableDG/Mesh` | 52 | General Conforming Polyhedral Meshes for Hybridizable Discontinuous Galerkin Methods |
| `HybridizableDG/Postprocessing` | 26 | Local Elementwise Pressure Postprocessing and Skeleton Rigidity |
| `HyperrectangleSobolev/AnisotropicInverse` | 20 | Anisotropic Side Trace and Polynomial Inverse Inequalities on Hyperrectangles |
| `HyperrectangleSobolev/AnisotropicScaledTrace` | 15 | Scaled Anisotropic Rectangle Trace Error Estimates |
| `HyperrectangleSobolev/AnisotropicTrace` | 30 | Reference-Square Anisotropic Trace Error Bounds and Global Smooth Sobolev Density |
| `HyperrectangleSobolev/Approximation` | 28 | Polynomial Inverse Inequalities and Bramble–Hilbert Approximation on Hyperrectangles |
| `HyperrectangleSobolev/Basic` | 54 | Open Hyperrectangles, Reference Scaling, and Sobolev Seminorms |
| `HyperrectangleSobolev/BoxChain` | 7 | Chained Hyperrectangle Polynomial Approximation and Enlargement Estimates |
| `HyperrectangleSobolev/FacetGreen` | 79 | Weak Derivatives, Side Traces, and Sobolev Green Identities on Hyperrectangles |
| `HyperrectangleSobolev/PolyProjection` | 59 | Orthogonal Polynomial Projections on Hyperrectangles and Intervals |
| `HyperrectangleSobolev/TensorPolyProjection` | 29 | Tensor-Product Polynomial Projections and Directional Error Bounds |
| `IntervalEnergy/Basic` | 107 | Vector-Valued Interval Energy Sobolev Spaces |
| `IntervalEnergy/PiecewiseLinear` | 58 | Continuous Piecewise Linear (`P₁`) Finite Elements on Interval Energy Spaces |
| `IntervalHermite/GlobalSpace` | 52 | Global One-Dimensional `C¹` Cubic Hermite Finite Element Spaces |
| `IntervalHermite/Matrices` | 32 | Assembled Global Cubic Hermite Matrices and Euler–Bernoulli Beam Boundary Conditions |
| `IntervalHermite/Shape` | 88 | One-Dimensional Local Cubic Hermite Shape Functions on `[a, b]` |
| `IntervalLagrange/GlobalSpace` | 120 | Global One-Dimensional `P¹` and `P²` / `P²₀` Conforming Finite Element Spaces |
| `IntervalLagrange/Shape` | 123 | One-Dimensional Local `P¹` and `P²` Lagrange Shape Functions on `[a, b]` |
| `LagrangeInterpolation` | 15 | Global $P_1$ Nodal Lagrange Interpolation and Convex $H^2$ Dirichlet Coercivity |
| `LagrangeProjection` | 11 | High-Order $L^2$-Projection Error Estimates for Conforming Simplicial Spaces |
| `LagrangeSpace/Interval` | 21 | Univariate High-Order Conforming Lagrange Finite Element Spaces |
| `LagrangeSpace/Simplicial` | 46 | Multidimensional Conforming Simplicial Lagrange Finite Element Spaces |
| `LagrangeSpace/Triangulations` | 2 | Concrete Quasi-Uniform Shape-Regular Hyperrectangle Triangulations |
| `LumpedMassGershgorin/Basic` | 70 | Lumped-Mass Gershgorin Spectral Bounds and Explicit Diffusion CFL Stability |
| `LumpedMassGershgorin/StencilCFL` | 48 | Concrete Finite Element Stencil CFL Bounds (`P_1` 1D and Anisotropic `Q_1` 2D) |
| `MaximumAngle` | 46 | Maximum-Angle Condition and Anisotropic Planar Lagrange $P_1$ Interpolation |
| `MeshConditioning/JohnsonBounds` | 23 | Johnson Mass–Stiffness Conditioning, Weighted Mass, and Cubic Tensor Bounds |
| `MeshConditioning/LagrangeBasis` | 57 | Global Simplicial Lagrange Bases and Finite Element Quadratic Forms on Planar Meshes |
| `MeshConditioning/Spectral` | 8 | SPD Spectral Conditioning |
| `MeshConditioning/TriangleGeom` | 46 | Planar Triangle Geometry, Reference Affine Charts, and Inscribed Circle Bounds |
| `MeshConditioning/UniformSquare` | 64 | Uniform Diagonal-Split Triangulations on Axis-Aligned Planar Squares |
| `MeshOrientation` | 102 | Consistent Simplicial Mesh Orientations and Coordinate Lexicographical Ordering |
| `MidpointRefinement` | 82 | Planar Triangle Altitudes and Regular Midpoint Subdivision |
| `MimeticHistopolant/Basic` | 30 | 1D Mimetic Spectral Element Nodal and Edge Histopolant Bases |
| `MimeticHistopolant/DeRham` | 31 | Tensor-Product 3D Mimetic Spectral Element De Rham Complex |
| `MimeticHistopolant/DualBasis` | 51 | Algebraic Dual Polynomial Bases and 1D Mimetic Mass Matrices |
| `MiniElement` | 61 | General-Degree Taylor–Hood Spaces, Cubic Triangle Bubbles, and the Mini Finite Element |
| `MinimalResidual` | 80 | Preconditioned Minimal Residual Methods, Fortin Quasi-Optimality, and A Posteriori Error Control |
| `MixedCEM/CartesianIntegral` | 39 | Spatial Realizations and Bochner $L^2$ Bridge for Cartesian $\mathrm{RT}_0$–$\mathbb{P}_0$ |
| `MixedCEM/CartesianRT0` | 150 | Discrete Cartesian $\mathrm{RT}_0$–$\mathbb{P}_0$ Spaces, Weighted Forms, and Trace Bounds |
| `MixedCEM/NestedGrid` | 97 | Two-Level Nested 2D Cartesian Grids and Oversampled Coarse Patches |
| `MixedCEM/OversampledBasis` | 67 | Oversampled Constrained Energy Minimizing Mixed Basis and Global Coincidence |
| `MixedCEM/OversampledConvergence` | 16 | Oversampled Mixed CEM Inf-Sup Stability, Well-Posedness, and Contrast-Free Convergence |
| `MixedCEM/OversamplingCutoff` | 44 | Coarse Piecewise-Affine Patch Cutoffs and Constrained Spectral Cutoff Stability |
| `MixedCEM/OversamplingDecay` | 18 | Oversampling Exponential Decay and Basis Localization |
| `MixedCEM/PartitionOfUnity` | 31 | Coarse Bilinear Partition of Unity and Auxiliary Permeability Weight |
| `MixedCEM/RightInverse` | 76 | Local Row–Column Divergence Right-Inverse and Mixed Darcy Stability |
| `MixedCEM/SpectralFortin` | 68 | Local Generalized Mixed Spectral Auxiliary Spaces and Fortin Divergence Lifting |
| `MultiscaleVariational` | 38 | Variational Multiscale Orthogonal Decomposition and Heterogeneous Multiscale Equivalence |
| `Nedelec` | 47 | Nédélec First-Kind Finite Elements, Curved Element Maps, and Scale Resolution |
| `NitschePenalty` | 74 | Nitsche Boundary Penalty Coercivity, Trace Eigenvalue Bounds, and Shifted-Boundary Estimates |
| `NonlocalOperator/DualSupport` | 63 | Dual-Support Theory, Integration by Parts, and Vector Variational Lemma |
| `NonlocalOperator/LeastSquares` | 116 | Weighted Least-Squares Reconstruction, Shape Tensors, and Operator Energy |
| `NonsingularApprox` | 13 | Brezzi–Rappaz–Raviart Nonsingular Approximation Theory |
| `OptimalTest/Mixed` | 29 | Trial-to-Test Operator, Ideal Petrov–Galerkin, and Discrete Mixed Methods |
| `OptimalTest/Norm` | 14 | Optimal Test Norm and Optimal Test Riesz Map |
| `OptimalTest/Space` | 33 | Optimal Test Hilbert Space and Exact Unit Inf–Sup Duality |
| `OswaldErrorEstimate` | 10 | Oswald Nodal Averaging $L^2$ and $H^1$ Error Estimates |
| `OswaldNodalAveraging` | 15 | Oswald Nodal Averaging and Conforming Finite Element Error Bounds |
| `PetrovGalerkinLOD` | 26 | Petrov–Galerkin Localized Orthogonal Decomposition (PG–LOD) |
| `PiecewiseLinear` | 54 | One-Dimensional Uniform-Mesh `P₁` Interpolation and `L²` Galerkin Projection |
| `Piola` | 119 | Piola Pushforwards, Reference Cell Symmetries, and Sub-Entity Transformation Matrices |
| `PlanarTriangle` | 126 | Planar `P_1` Triangle Finite Elements and Discrete Surface Operators |

### Babuška–Brezzi Inf–Sup Theory, Saddle-Point Systems, and Fortin's Criterion

`PaperLib.NumericalAnalysis.FiniteElement.GalerkinTheory.BrezziSaddlePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GalerkinTheory/BrezziSaddlePoint.lean) · 28 public theorems · 7 definitions · 1,021 lines

This module develops abstract mixed saddle-point variational theory in the namespace `PaperLib.NumericalAnalysis.GalerkinFEM`, building on the saddle-point foundations of `PaperLib.NumericalAnalysis.FiniteElement.SaddlePoint`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.NumericalAnalysis.GalerkinFEM.IsSaddlePointSolution`: predicate asserting that `(u, p) : V × Q` solves the mixed saddle-point system `a u v + b v p = f v` and `b u q = g q`.
- `PaperLib.NumericalAnalysis.GalerkinFEM.KernelCoercive`: `α`-coercivity (`α > 0`) of `a` on the constraint kernel `ker B = {v ∈ V | ∀ q, b v q = 0}`.
- `PaperLib.NumericalAnalysis.GalerkinFEM.DiscreteInfSup`: discrete Ladyzhenskaya–Babuška–Brezzi inf–sup stability of `b` on subspaces `V_h ≤ V` and `Q_h ≤ Q` with constant `β > 0`.

**Main results**

- `PaperLib.NumericalAnalysis.GalerkinFEM.opNorm_strongDual_eq_sSup_pos`, `PaperLib.NumericalAnalysis.GalerkinFEM.discreteInfSup_iff_sSup`, `PaperLib.NumericalAnalysis.GalerkinFEM.continuous_infSup_iff_sSup`: signed dual-norm and textbook supremum characterizations of discrete and continuous LBB inf–sup stability.
- `PaperLib.NumericalAnalysis.GalerkinFEM.babuska_brezzi_existence_unique`, `PaperLib.NumericalAnalysis.GalerkinFEM.babuska_brezzi_apriori_stability`, `PaperLib.NumericalAnalysis.GalerkinFEM.babuska_brezzi_apriori_stability_of_bounds`, `PaperLib.NumericalAnalysis.GalerkinFEM.babuska_brezzi_discrete_wellPosed`: Brezzi's splitting theorem, sharp a priori stability estimates, and discrete subspace well-posedness.
- `PaperLib.NumericalAnalysis.GalerkinFEM.babuska_brezzi_mixed_error`, `PaperLib.NumericalAnalysis.GalerkinFEM.babuska_brezzi_mixed_error_decoupled_rhs`, `PaperLib.NumericalAnalysis.GalerkinFEM.babuska_brezzi_primal_error_kernel_conforming`: Brezzi–Falk quasi-optimal mixed FEM error bounds and pressure-robust kernel-conforming primal decoupling.
- `PaperLib.NumericalAnalysis.GalerkinFEM.fortin_operator_implies_discreteInfSup`, `PaperLib.NumericalAnalysis.GalerkinFEM.fortin_operator_implies_discreteInfSup_of_bound`, `PaperLib.NumericalAnalysis.GalerkinFEM.exists_fortin_operator_of_discreteInfSup`: Fortin's criterion (operator-norm and general bounded forms) and its Hilbert-space converse.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; [Girault & Raviart 1986](https://doi.org/10.1007/978-3-642-61623-5), *Finite Element Methods for Navier-Stokes Equations*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*; [Fortin 1977](https://doi.org/10.1051/m2an/1977110403411), *An analysis of the convergence of mixed finite element methods*; [Babuška 1973](https://doi.org/10.1007/bf01436561), *The finite element method with Lagrangian multipliers*; [Falk & Osborn 1980](https://doi.org/10.1051/m2an/1980140302491), *Error estimates for mixed methods*


### Abstract Finite Element Error Theory: Céa, Strang, and Aubin–Nitsche

`PaperLib.NumericalAnalysis.FiniteElement.GalerkinTheory.CeaStrangDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GalerkinTheory/CeaStrangDuality.lean) · 36 public theorems · 3 definitions · 931 lines

Flags: 1 formalization caveat

This module develops a unified abstract finite element error theory in the namespace `NumericalAnalysis.GalerkinFEM`, extending the Lax–Milgram and Galerkin foundations of `Mathlib.Analysis.InnerProductSpace.LaxMilgram`, `TauCeti.Analysis.InnerProductSpace.LaxMilgram`, and `PaperLib.NumericalAnalysis.FiniteElement.BrambleHilbert` (and its upstream `Galerkin` module):

1. **Energy norm, discrete well-posedness, and Galerkin orthogonality**: the energy seminorm/norm `energyNorm a v = √(a v v)` and its equivalence with the ambient norm, discrete Galerkin existence, uniqueness, and stability on closed subspaces, and abstract Galerkin orthogonality `galerkin_orthogonality`.
2. **Céa's lemma and exact symmetric energy-norm projection**: quasi-optimality `cea_quasiOptimality` (`‖u - u_h‖ ≤ (M / α) * infDist u V_h`), the energy-norm Pythagorean identity `energyNorm_pythagoras`, exact energy-norm best approximation `energyNorm_galerkin_bestApprox` (`‖u - u_h‖_a = ⨅ v_h ∈ V_h, ‖u - v_h‖_a`), and the sharper symmetric bound `cea_symmetric_sqrt_ratio` (`‖u - u_h‖ ≤ √(M / α) * infDist u V_h`).
3. **Strang's first lemma (variational crimes with quadrature and form perturbations)**: pointwise (`strang_first_lemma_pointwise`) and infimum (`strang_first_lemma`) error bounds in terms of the dual norms of `a - a_h` and `f - f_h` on `V_h`, together with the exact supremum characterization `opNorm_strongDual_eq_sSup`.
4. **Strang's second lemma (nonconforming finite elements)**: error control on an ambient broken space `X` containing `V_cont` and a nonconforming discrete space `V_h` (without `V_h ≤ V_cont`) via `strang_second_nonconforming_lemma`.
5. **Abstract Aubin–Nitsche pivot-space duality**: the adjoint approximation factor `adjointApproxFactor`, the sharp supremum duality bound `aubin_nitsche_pivot_l2_bound`, combined Céa + Aubin–Nitsche superlinear estimates, and a mesh-rate bridge.
6. **Non-vacuity and separation witnesses**: explicit finite-dimensional witnesses for symmetric energy-norm projection, genuinely nonconforming Strang's second lemma (`¬ V_h ≤ V_cont`), and Aubin–Nitsche pivot duality.

**Main declarations**

- `NumericalAnalysis.GalerkinFEM.energyNorm`, `NumericalAnalysis.GalerkinFEM.energyNorm_equivalence`
- `NumericalAnalysis.GalerkinFEM.discrete_galerkin_wellPosed`, `NumericalAnalysis.GalerkinFEM.galerkin_orthogonality`
- `NumericalAnalysis.GalerkinFEM.cea_quasiOptimality`, `NumericalAnalysis.GalerkinFEM.energyNorm_galerkin_bestApprox`, `NumericalAnalysis.GalerkinFEM.cea_symmetric_sqrt_ratio`
- `NumericalAnalysis.GalerkinFEM.opNorm_strongDual_eq_sSup`, `NumericalAnalysis.GalerkinFEM.strang_first_lemma_pointwise`, `NumericalAnalysis.GalerkinFEM.strang_first_lemma`
- `NumericalAnalysis.GalerkinFEM.strang_second_nonconforming_pointwise`, `NumericalAnalysis.GalerkinFEM.strang_second_nonconforming_lemma`
- `NumericalAnalysis.GalerkinFEM.adjointApproxFactor`, `NumericalAnalysis.GalerkinFEM.aubin_nitsche_pivot_l2_bound`, `NumericalAnalysis.GalerkinFEM.aubin_nitsche_combined_cea_bound`, `NumericalAnalysis.GalerkinFEM.aubin_nitsche_combined_symmetric_bound`
- `NumericalAnalysis.GalerkinFEM.exists_symmetric_energy_projection_witness`, `NumericalAnalysis.GalerkinFEM.exists_nonconforming_strang_second_witness`, `NumericalAnalysis.GalerkinFEM.exists_aubin_nitsche_pivot_witness`

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Céa 1964](https://doi.org/10.5802/aif.181), *Approximation variationnelle des problèmes aux limites*; [Aubin 1967](https://openalex.org/W2600341198), *Behavior of the error of the approximate solutions of boundary value problems for linear elliptic operators by Galerkin's and finite difference methods*; [Nitsche 1968](https://doi.org/10.1007/bf02166687), *Ein Kriterium für die Quasi-Optimalität des Ritzschen Verfahrens*; [Lax & Milgram 1955](https://doi.org/10.1515/9781400882182-010), *IX. Parabolic Equations*; [Strang 1972](https://zbmath.org/0264.65068), *Variational crimes in the finite element method*; [Berger, Scott & Strang 1972](https://zbmath.org/0266.73050), *Approximate boundary conditions in the finite element method*


### Assembled 1D Mass-Lumped GLL Matrices, Periodic Truncation PSD, and Nodal Basis

`PaperLib.NumericalAnalysis.FiniteElement.GaussLobatto1D.Assembly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GaussLobatto1D/Assembly.lean) · 34 public theorems · 13 definitions · 700 lines

Flags: 1 formalization caveat

Local-to-global degree-of-freedom maps, positive-definite diagonal lumped mass matrices, symmetric positive-semidefinite assembled stiffness matrices, `(2 k + 1)`-bandedness for Dirichlet and Neumann boundary conditions, unconditional positive semidefiniteness of the `(2 k + 1)`-banded periodic truncation across all `M ≥ 1`, global `P_k` nodal basis functions with Kronecker-delta evaluation and mass/stiffness inner-product identities, and a concrete two-element `P_1` witness on `[0, 1]`.

**Main declarations**

- `glLocalToGlobalNeumann`, `glLocalToGlobalPeriodic`, `glLocalToGlobalDirichlet`, `glLocalToGlobal`, `glDofNode`: local-to-global DOF maps and active DOF coordinates.
- `glMassDiag`, `glMassMatrix`, `glMassDiag_pos`, `posDef_glMassMatrix`: positive-definite diagonal lumped GLL mass matrices.
- `glStiffMatrix`, `isSymm_glStiffMatrix`, `posSemidef_glStiffMatrix`, `glStiffMatrix_dirichlet_eq_zero_of_dist_gt`, `glStiffMatrix_neumann_eq_zero_of_dist_gt`, `glStiffMatrix_periodic_offband`, `glStiffMatrixPeriodicBandedPart`, `posSemidef_glStiffMatrix_periodic_bandedPart`: assembled 1D stiffness matrices, `(2 k + 1)` bandedness, periodic wrap-around support, and unconditional PSD of the periodic banded part.
- `glElemBasisFun`, `glElemBasisFunDeriv`, `glBasisFun`, `glBasisFun_at_node`, `glMassMatrix_eq_lumpedInner`, `glStiffMatrix_eq_stiffInner`, `exists_gl1D_p1_twoElem_witness`: nodal `P_k` basis functions, inner-product representations, and two-element `P_1` witness across all three boundary conditions.

**Sources**: [Cohen 2002](https://doi.org/10.1007/978-3-662-04823-8), *Higher-Order Numerical Methods for Transient Wave Equations*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Hesthaven, Gottlieb & Gottlieb 2007](https://doi.org/10.1017/cbo9780511618352), *Spectral Methods for Time-Dependent Problems*; [Bernardi & Maday 1997](https://doi.org/10.1016/s1570-8659(97)80003-8), *Spectral methods*; [Cohen, Joly, Roberts & Tordjman 2001](https://doi.org/10.1137/s0036142997329554), *Higher Order Triangular Finite Elements with Mass Lumping for the Wave Equation*


### One-Dimensional Gauss–Lobatto–Legendre Mesh, Weights, and Reference Stiffness Matrix

`PaperLib.NumericalAnalysis.FiniteElement.GaussLobatto1D.Reference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GaussLobatto1D/Reference.lean) · 36 public theorems · 7 definitions · 881 lines

Uniform-mesh global Gauss–Lobatto–Legendre (GLL) nodes, assembled lumped quadrature weights, and reference `P_k` Lagrange element stiffness matrices on `[0, 1]` and `[a, b]` for `M ≥ 1` elements of polynomial degree `k ≥ 1` under homogeneous Dirichlet, homogeneous Neumann, and periodic boundary conditions.

**Main declarations**

- `BoundaryCondition`, `glDofCount`, `uniformMeshNode`, `glGlobalNode`, `strictMono_glGlobalNode`: boundary condition enumeration, active DOF counts, uniform partition vertices, and strictly increasing global GLL nodes on `[a, b]`.
- `glGlobalWeight`, `glGlobalWeight_pos`, `glPeriodicWeight`, `glPeriodicWeight_pos`: assembled global and periodic lumped GLL weights with explicit endpoint, interface, and interior formulas and strict positivity.
- `glRefStiffMatrix`, `glRefStiffMatrix_eq_quadrature`, `isSymm_glRefStiffMatrix`, `posSemidef_glRefStiffMatrix`, `glRefStiffMatrix_zero_last`, `posSemidef_glRefStiffMatrix_truncLastInterior`, `posSemidef_glRefStiffMatrix_blockLast`: reference `(k + 1) × (k + 1)` GLL stiffness matrix, exact `(k + 1)`-point quadrature identity, positive semidefiniteness, exact shifted Legendre endpoint coupling `glRefStiffMatrix k 0 (Fin.last k) = (-1) ^ k * 2 / (k * (k + 1))`, and positive semidefiniteness of its periodic bandwidth-truncation masks.

**Sources**: [Cohen 2002](https://doi.org/10.1007/978-3-662-04823-8), *Higher-Order Numerical Methods for Transient Wave Equations*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Hesthaven, Gottlieb & Gottlieb 2007](https://doi.org/10.1017/cbo9780511618352), *Spectral Methods for Time-Dependent Problems*; [Bernardi & Maday 1997](https://doi.org/10.1016/s1570-8659(97)80003-8), *Spectral methods*; [Cohen, Joly, Roberts & Tordjman 2001](https://doi.org/10.1137/s0036142997329554), *Higher Order Triangular Finite Elements with Mass Lumping for the Wave Equation*


### Unfitted Active Submeshes, Cut-Ratio Weights, and Ghost Penalty Stabilization

`PaperLib.NumericalAnalysis.FiniteElement.GhostPenalty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GhostPenalty.lean) · 91 public theorems · 21 definitions · 1,164 lines

Flags: 1 formalization caveat

Domain-agnostic mathematical infrastructure for unfitted / cut finite element methods (CutFEM) and Burman–Hansbo ghost penalty stabilization: active background submeshes and closed fictitious domains, cell cut volume ratios and Carathéodory two-subdomain partition additivity, exponential cut-ratio penalty weights $w(w_{\max}, \kappa) = \frac{1}{2} w_{\max}^{1 - 2\kappa}$ with exact range and complementary-cut duality, one-sided iterated normal-derivative jump inner products and weighted $\mathcal{P}_1$/$\mathcal{P}_2$ ghost-penalty forms, Burman's local 1D cut-cell polynomial norm-extension bounds, and concrete 2D kink/hinge separation witnesses on `ℝ²`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `FiniteElement.activeSubmesh`, `FiniteElement.activeDomain`: active background submesh and closed fictitious domain.
- `FiniteElement.cellCutRatio`: cell cut volume ratio $\kappa(K) = \mu_{\mathbb{R}}(K \cap \Omega_{\mathrm{sub}}) / \mu_{\mathbb{R}}(K)$.
- `FiniteElement.IsGhostPenaltyCellPair`, `FiniteElement.ghostPenaltyCellPairs`, `FiniteElement.ghostPenaltyFaces`: interior ghost-penalty cell pairs and shared facets.
- `FiniteElement.cutGhostWeight`: cut-dependent exponential ghost-penalty weight $w(w_{\max}, \kappa) = \frac{1}{2} w_{\max}^{1 - 2\kappa}$.
- `FiniteElement.cellNormalDeriv`, `FiniteElement.normalDerivJump`, `FiniteElement.faceNormalJumpInner`: one-sided iterated normal derivatives, jumps, and facet inner products.
- `FiniteElement.weightedGhostPenaltyP1`, `FiniteElement.weightedGhostPenaltyP2`: cut-weighted $\mathcal{P}_1$ and $\mathcal{P}_2$ ghost-penalty bilinear forms.
- `FiniteElement.PlanarPt`, `FiniteElement.planarLeftCell`, `FiniteElement.planarRightCell`, `FiniteElement.planarSharedFacet`, `FiniteElement.planarVerticalMeasure`, `FiniteElement.planarMesh`, `FiniteElement.planarCellPairs`, `FiniteElement.planarQuadraticKink`, `FiniteElement.planarLinearHinge`: concrete 2D separation witnesses.

**Main results**

- `FiniteElement.activeSubmesh_subset`, `FiniteElement.activeSubmesh_mono`, `FiniteElement.activeSubmesh_union`, `FiniteElement.isClosed_activeDomain`, `FiniteElement.subset_activeDomain_of_subset_biUnion`, `FiniteElement.activeDomain_mono`: set-theoretic and topological properties of active submeshes and fictitious domains.
- `FiniteElement.cellCutRatio_nonneg`, `FiniteElement.cellCutRatio_le_one`, `FiniteElement.cellCutRatio_mem_Icc`, `FiniteElement.cellCutRatio_eq_one_of_subset`, `FiniteElement.cellCutRatio_eq_zero_of_disjoint`, `FiniteElement.cellCutRatio_add_eq_one`: bounds and Carathéodory two-subdomain partition additivity for cut ratios.
- `FiniteElement.cutGhostWeight_one_left`, `FiniteElement.cutGhostWeight_half`, `FiniteElement.cutGhostWeight_pos`, `FiniteElement.continuous_cutGhostWeight`, `FiniteElement.antitone_cutGhostWeight`, `FiniteElement.strictAnti_cutGhostWeight`, `FiniteElement.image_cutGhostWeight_Icc`, `FiniteElement.cutGhostWeight_mul_one_sub`, `FiniteElement.one_le_cutGhostWeight_add_one_sub`: monotonicity, exact interval range, and complementary-cut duality for exponential weights.
- `FiniteElement.faceNormalJumpInner_symm`, `FiniteElement.faceNormalJumpInner_self_nonneg`, `FiniteElement.faceNormalJumpInner_swap_cells`, `FiniteElement.faceNormalJumpInner_neg_normal`, `FiniteElement.faceNormalJumpInner_smul_left`, `FiniteElement.faceNormalJumpInner_add_left`, `FiniteElement.faceNormalJumpInner_eq_zero_of_contDiff`, `FiniteElement.faceNormalJumpInner_two_eq_zero_of_eqOn_affine`: invariances, bilinearity, and consistency of facet jump inner products.
- `FiniteElement.weightedGhostPenaltyP1_bounds`, `FiniteElement.weightedGhostPenaltyP2_bounds`, `FiniteElement.weightedGhostPenaltyP1_eq_sum_halfPairs`, `FiniteElement.weightedGhostPenaltyP2_eq_sum_halfPairs`: uniform weight equivalence and unordered-facet recovery.
- `FiniteElement.integral_Icc_affine_sq_le`, `FiniteElement.burman_grad_extension_1d`, `FiniteElement.burman_mass_extension_1d`: Burman's local 1D polynomial norm-extension bounds.
- `FiniteElement.isGhostPenaltyCellPair_planarCells`, `FiniteElement.faceNormalJumpInner_one_planarQuadraticKink`, `FiniteElement.faceNormalJumpInner_two_planarQuadraticKink`, `FiniteElement.weightedGhostPenaltyP1_planarQuadraticKink_eq_zero`, `FiniteElement.weightedGhostPenaltyP2_planarQuadraticKink_pos`, `FiniteElement.faceNormalJumpInner_one_planarLinearHinge`, `FiniteElement.weightedGhostPenaltyP1_planarLinearHinge_pos`: 2D separation witnesses.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Di Pietro & Ern 2012](https://doi.org/10.1007/978-3-642-22980-0), *Mathematical Aspects of Discontinuous Galerkin Methods*; [Burman 2010](https://doi.org/10.1016/j.crma.2010.10.006), *Ghost penalty*; [Burman & Hansbo 2012](https://doi.org/10.1016/j.apnum.2011.01.008), *Fictitious domain finite element methods using cut elements: II. A stabilized Nitsche method*; [Burman, Claus, Hansbo et al. 2015](https://doi.org/10.1002/nme.4823), *CutFEM: Discretizing geometry and partial differential equations*


### Goal-Weighted Residual Error Estimation, ERM Polarization, and Ball Mollifiers

`PaperLib.NumericalAnalysis.FiniteElement.GoalWeightedResidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GoalWeightedResidual.lean) · 80 public theorems · 6 definitions · 959 lines

Flags: 1 formalization caveat

Domain-agnostic Layer 3 infrastructure for dual-weighted residual (DWR) error estimation, element residual method (ERM) parallelogram decompositions, and radial ball step-function mollifiers: primal–dual DWR Lagrangian & variational stationarity (`HasDerivAt`/`HasFDerivAt`), linear weak residual & Galerkin orthogonality collapse / enriched-space projection, sharp nonlinear quadratic DWR remainder bounds, coupled split two-space DWR Lagrangian, symmetric/scaled parallelogram identities & local ERM flux cancellation, radial ball step-function mollifier convergence as `σ → 0+`, and active `[Nontrivial]` witnesses on `EuclideanSpace ℝ (Fin 2)`, `ℝ`, and `EuclideanSpace ℝ (Fin 3)`.

**Main declarations**

- Definitions: `ContinuousLinearMap.dwrLagrangian`, `ContinuousLinearMap.weakResidual`, `ContinuousLinearMap.dwrRemainder`, `ContinuousLinearMap.coupledDwrLagrangian`, `ContinuousLinearMap.ermGoalIndicator`, `MeasureTheory.ballStepMollifier`.
- Stationarity & linear DWR: `forall_deriv_dwrLagrangian_primal_eq_zero_iff`, `forall_deriv_dwrLagrangian_dual_eq_zero_iff`, `forall_deriv_dwrLagrangian_primal_of_hasFDerivAt_iff`, `deriv_dwrLagrangian_weakResidual_eq_zero_iff`, `dwr_linear_error_eq_bilinear`, `dwr_linear_error_eq_weakResidual`, `galerkin_orthogonality_sub_right`, `dwr_linear_error_eq_weakResidual_sub`, `dwr_equal_space_collapse`, `weakResidual_enriched_projection`, `abs_weakResidual_le_sum`, `IsCoercive.dwr_error_solutionOfFunctional_sub_galerkinSolution`, `IsCoercive.dwr_equal_space_collapse_galerkinSolution`, `IsCoercive.weakResidual_galerkinSolution_sub_galerkinProjector`.
- Nonlinear, coupled & ERM: `dwr_nonlinear_error_eq`, `abs_sub_dwrLagrangian_le_half_mul_sq`, `abs_dwr_nonlinear_remainder_le`, `abs_dwr_linear_goal_nonlinear_res_remainder_le`, `forall_deriv_coupledDwrLagrangian_eq_zero_iff`, `dwr_coupled_linear_error_eq`, `parallelogram_eq`, `parallelogram_scaled_eq`, `abs_apply_le_sqrt_mul_sqrt`, `parallelogram_sum_eq`, `dwr_goal_error_eq_sum_ermGoalIndicator`, `ermGoalIndicator_eq_residual_add_flux`, `sum_ermGoalIndicator_eq_sum_residual_of_flux_cancel`, `abs_sum_ermGoalIndicator_le`.
- Mollifiers & witnesses: `measureReal_closedBall_pos`, `hasCompactSupport_ballStepMollifier`, `integrable_ballStepMollifier`, `integral_ballStepMollifier`, `integral_ballStepMollifier_mul`, `abs_integral_ballStepMollifier_mul_le_of_bound`, `abs_integral_ballStepMollifier_mul_le_l1`, `abs_integral_ballStepMollifier_mul_le_l2`, `tendsto_integral_ballStepMollifier_nhdsWithin_zero`, `tendsto_sum_integral_ballStepMollifier_nhdsWithin_zero`, `exists_dwr_collapse_vs_enriched_witness`, `exists_dwr_nonlinear_quadratic_sharpness_witness`, `ballStepMollifier_real_witness`, `ballStepMollifier_fin_three_witness`.

**Sources**: [Verfürth 2013](https://doi.org/10.1093/acprof:oso/9780199679423.001.0001), *A Posteriori Error Estimation Techniques for Finite Element Methods*; Bangerth & Rannacher 2003, *Adaptive Finite Element Methods for Differential Equations*; [Becker & Rannacher 2001](https://doi.org/10.1017/s0962492901000010), *An optimal control approach to a posteriori error estimation in finite element methods*; [Eriksson, Estep, Hansbo & Johnson 1995](https://doi.org/10.1017/s0962492900002531), *Introduction to Adaptive Methods for Differential Equations*; [Prudhomme & Oden 1999](https://doi.org/10.1016/s0045-7825(98)00343-0), *On goal-oriented error estimation for elliptic problems: Application to the control of pointwise errors*; Ainsworth & Oden 2000, *A Posteriori Error Estimation in Finite Element Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Spatial Gradient Discretisations, Induced Hilbert Spaces, Poincaré Bounds, and Time Grids

`PaperLib.NumericalAnalysis.FiniteElement.GradientDiscretisation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientDiscretisation/Basic.lean) · 63 public theorems · 14 definitions · 700 lines

Flags: 1 formalization caveat

Foundational abstractions for the Gradient Discretisation Method (GDM) on a spatial domain $\Theta \subseteq \mathbb{R}^d$ under homogeneous Dirichlet boundary conditions (Droniou–Eymard–Gallouët–Guichard–Herbin, *The Gradient Discretisation Method*, Springer 2018, Chapter 2):

1. **Spatial gradient discretisation (`PaperLib.NumericalAnalysis.GradientDiscretisation`)**: a finite-dimensional real space `X` equipped with linear reconstruction $\Pi_{\mathcal{D}} : X \to L^2(\Theta)$ and injective discrete gradient $\nabla_{\mathcal{D}} : X \to L^2(\Theta)^d$, together with the discrete gradient norm `gradNorm` and inner product `gradInner`.
2. **Induced Hilbert space (`GradSpace`)**: the type synonym carrying the inner product $\langle u, v \rangle_{\mathcal{D}} = \langle \nabla_{\mathcal{D}} u, \nabla_{\mathcal{D}} v \rangle_{L^2(\Theta)^d}$, its linear equivalence `toGradSpace`, continuous linear operators `reconstructCLM` and `gradCLM`, and complete finite-dimensional Hilbert space instances.
3. **Discrete Poincaré constant (`poincareConst`)**: the sharp constant $C_{\mathcal{D}} = \sup \{ \|\Pi_{\mathcal{D}} v\|_{L^2(\Theta)} \mid \|\nabla_{\mathcal{D}} v\|_{L^2(\Theta)^d} = 1 \}$ with boundedness, strict positivity when $\Pi_{\mathcal{D}} \neq 0$, and unconditional positive Poincaré witnesses.
4. **Uniform time grids (`UniformTimeGrid`) and space-time reconstructions**: time step $\delta t = T / N$, grid nodes $t_n = n \delta t$, and piecewise-constant space-time reconstructions `spaceTimeReconstruct` and `spaceTimeGrad`.

**Main definitions**

- `PaperLib.NumericalAnalysis.GradientDiscretisation`, `gradNorm`, `gradInner`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.GradSpace`, `toGradSpace`, `reconstructCLM`, `gradCLM`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.poincareConst`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.UniformTimeGrid`, `UniformTimeGrid.step`, `UniformTimeGrid.node`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.spaceTimeReconstruct`, `spaceTimeGrad`

**Main results**

- `PaperLib.NumericalAnalysis.GradientDiscretisation.gradNorm_nonneg`, `gradNorm_eq_zero_iff`, `gradNorm_add_le`, `gradInner_self_eq_sq`, `abs_gradInner_le`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.poincareConst_nonneg`, `norm_reconstruct_le`, `poincareConst_pos_of_reconstruct_ne_zero`, `exists_poincare_const`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.UniformTimeGrid.step_pos`, `strictMono_node`, `node_le_finalTime`, `existsUnique_mem_Ioc_node`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.spaceTimeReconstruct_zero`, `spaceTimeReconstruct_of_mem_Ioc`, `spaceTimeGrad_of_mem_Ioc`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Eymard, Gallouët & Herbin 2010](https://doi.org/10.1093/imanum/drn084), *Discretization of heterogeneous and anisotropic diffusion problems on general nonconforming meshes SUSHI: a scheme using stabilization and hybrid interfaces*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*


### Discrete Dual Norm, Discrete Poisson Operator, and Weighted Energy Norms

`PaperLib.NumericalAnalysis.FiniteElement.GradientDiscretisation.DualNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientDiscretisation/DualNorm.lean) · 32 public theorems · 3 definitions · 533 lines

Flags: 1 formalization caveat

Dual-norm and energy-norm infrastructure for spatial gradient discretisations `PaperLib.NumericalAnalysis.GradientDiscretisation` (Droniou–Eymard–Gallouët–Guichard–Herbin, *The Gradient Discretisation Method*, Springer 2018, Chapter 4, Definition 4.15 & Eq. (4.29)):

1. **Discrete dual norm (`dualNorm`)**: $\|f\|_{*, \mathcal{D}} = \sup \bigl(\{0\} \cup \{ \langle f, \Pi_{\mathcal{D}} w \rangle_{L^2} \mid \|\nabla_{\mathcal{D}} w\|_{L^2(\Theta)^d} = 1 \}\bigr)$, satisfying the norm axioms, the Poincaré bound $\|f\|_{*, \mathcal{D}} \le C_{\mathcal{D}} \|f\|$, the duality pairing inequality $|\langle f, \Pi_{\mathcal{D}} w \rangle| \le \|f\|_{*, \mathcal{D}} \|\nabla_{\mathcal{D}} w\|$, and definiteness on $\mathrm{im}(\Pi_{\mathcal{D}})$.
2. **Discrete Poisson operator (`discretePoisson`)**: via Fréchet–Riesz representation on `GradSpace D`, for each $f \in L^2(\Theta)$ there exists a unique $G \in D.X$ solving $\langle \nabla_{\mathcal{D}} G, \nabla_{\mathcal{D}} \psi \rangle = \langle f, \Pi_{\mathcal{D}} \psi \rangle$ for all $\psi \in D.X$, satisfying linearity, $\|\nabla_{\mathcal{D}} G\|_{L^2(\Theta)^d} = \|f\|_{*, \mathcal{D}}$, and $\langle f, \Pi_{\mathcal{D}} G \rangle = \|f\|_{*, \mathcal{D}}^2$.
3. **Weighted energy norm (`weightedEnergyNorm`)**: $\|v\|_{\alpha, \beta} = \sqrt{\alpha \|\Pi_{\mathcal{D}} v\|^2 + \beta \|\nabla_{\mathcal{D}} v\|^2}$ with triangle inequality, definiteness for $\alpha \ge 0, \beta > 0$, and component bounds.

**Main definitions**

- `PaperLib.NumericalAnalysis.GradientDiscretisation.dualNorm`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.discretePoisson`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.weightedEnergyNorm`

**Main results**

- `PaperLib.NumericalAnalysis.GradientDiscretisation.dualNorm_nonneg`, `dualNorm_smul`, `dualNorm_add_le`, `dualNorm_le_poincareConst_mul_norm`, `abs_inner_reconstruct_le_dualNorm_mul_norm_grad`, `dualNorm_eq_sSup_inner`, `dualNorm_reconstruct_eq_zero_iff`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.existsUnique_discretePoisson`, `discretePoisson_spec`, `discretePoisson_unique`, `norm_grad_discretePoisson`, `inner_reconstruct_discretePoisson`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.weightedEnergyNorm_sq`, `weightedEnergyNorm_eq_zero_iff`, `weightedEnergyNorm_add_le`, `norm_grad_le_of_weightedEnergyNorm`, `norm_reconstruct_le_of_weightedEnergyNorm`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Eymard, Gallouët & Herbin 2010](https://doi.org/10.1093/imanum/drn084), *Discretization of heterogeneous and anisotropic diffusion problems on general nonconforming meshes SUSHI: a scheme using stabilization and hybrid interfaces*


### Piecewise-Constant Gradient Discretisations and Concrete Two-Cell Witness

`PaperLib.NumericalAnalysis.FiniteElement.GradientDiscretisation.PiecewiseConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientDiscretisation/PiecewiseConstant.lean) · 23 public theorems · 11 definitions · 563 lines

Formalization of piecewise-constant function reconstructions on spatial gradient discretisations (Droniou–Eymard–Gallouët–Guichard–Herbin, *The Gradient Discretisation Method*, Springer 2018, Definition 2.1(ii), Equation (2.1), and Definition 2.13) together with a concrete non-degenerate 2-cell witness on $(0, 1) \subset \mathbb{R}^1$:

1. **`PiecewiseConstantGD`**: extends `PaperLib.NumericalAnalysis.GradientDiscretisation` with a finite cell index type `Idx`, coordinate isomorphism `coordEquiv : X ≃ₗ[ℝ] (Idx → ℝ)`, pairwise disjoint finite-measure measurable cells `cell i ⊆ Θ`, and the a.e. piecewise-constant representation $\Pi_{\mathcal{D}} u = \sum_{i} (\mathrm{coord}\,u)_i \mathbf{1}_{\Omega_i}$.
2. **Coordinatewise composition and $L^\infty$ embedding**: `applyFun` commutes with `reconstruct` a.e. whenever `g 0 = 0`, yields integral formulas for $\langle \Pi_{\mathcal{D}} (g_{\mathcal{D}}(v)), \Pi_{\mathcal{D}} w \rangle_{L^2}$ and differences $g_{\mathcal{D}}(v_1) - g_{\mathcal{D}}(v_2)$, and embeds `D.reconstruct u` into $L^\infty(\Theta)$ (`reconstructInf`).
3. **Concrete 2-cell witness (`unitIntervalTwoCellGD`)**: an explicit piecewise-constant gradient discretisation on $\Theta = (0, 1) \subset \mathbb{R}^1$ with `X = Fin 2 → ℝ` (`finrank = 2`), two half-interval cells $(0, 1/2)$ and $(1/2, 1)$, strictly positive discrete Poincaré constant $C_{\mathcal{D}} > 0$, and nontrivial discrete dual norm.

**Main definitions**

- `PaperLib.NumericalAnalysis.GradientDiscretisation.PiecewiseConstantGD`, `PiecewiseConstantGD.applyFun`, `PiecewiseConstantGD.reconstructInf`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.unitIntervalDom`, `unitIntervalTwoCellGD`

**Main results**

- `PaperLib.NumericalAnalysis.GradientDiscretisation.PiecewiseConstantGD.coordEquiv_applyFun`, `applyFun_zero_of_map_zero`, `applyFun_id`, `applyFun_comp`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.PiecewiseConstantGD.memLp_top_reconstruct`, `reconstructInf_coe_ae_eq`
- `PiecewiseConstantGD.reconstruct_applyFun_ae_eq`, `inner_reconstruct_applyFun`, `reconstruct_sub_applyFun_ae_eq`, `inner_reconstruct_sub_applyFun`
- `PaperLib.NumericalAnalysis.GradientDiscretisation.nontrivial_unitIntervalTwoCellGD`, `finrank_unitIntervalTwoCellGD`, `poincareConst_unitIntervalTwoCellGD_pos`, `dualNorm_unitIntervalTwoCellGD_pos`

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Eymard, Gallouët & Herbin 2000](https://doi.org/10.1016/s1570-8659(00)07005-8), *Finite volume methods*


### Cartesian Polynomial-Preserving Gradient Recovery and Polynomial Preservation

`PaperLib.NumericalAnalysis.FiniteElement.GradientRecovery.CartesianPPR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientRecovery/CartesianPPR.lean) · 35 public theorems · 11 definitions · 660 lines

Constructs the tensor-product Cartesian Polynomial-Preserving Recovery (`PPR`) gradient operator on `d`-dimensional hyperrectangle meshes of arbitrary Lagrange degree `r ≥ 1`, combining `2^d`-cell boundary-shifted vertex patches, local `Q_{r+1}` discrete least-squares polynomial fitting, and multilinear barycentric vertex weights. Establishes unisolvency of vertex patches, convexity and cell-corner support localization of the multilinear weights, `L^2(Ω)` operator embedding, exact `P_{r+1}` gradient preservation, and unit-square non-vacuity and cubic degree sharpness witnesses under standard Lean axioms.

**Main declarations**

- Patches & weights: `FiniteElement.CartesianVertexIdx`, `FiniteElement.CartesianPatchNodeIdx`, `FiniteElement.patchCellStart1D`, `FiniteElement.cartesianPatchNodeIdx`, `FiniteElement.cartesianPatchNode`, `FiniteElement.isNodallyInjective_cartesianPatchNode`, `FiniteElement.pprWeight1D`, `FiniteElement.pprVertexWeight`, `FiniteElement.sum_pprVertexWeight`, `FiniteElement.pprVertexWeight_eq_zero_of_not_cell_corner`.
- Operator & `P_{r+1}` preservation: `FiniteElement.cartesianPPR`, `FiniteElement.cartesianPPRLM`, `FiniteElement.cartesianPPRNodal`, `FiniteElement.cartesianPPRToLpLM`, `FiniteElement.coeFn_cartesianPPRToLpLM_ae`, `FiniteElement.cartesianPPR_interp_eq_gradient`, `FiniteElement.cartesianPPRToLpLM_interp_eq_iteratedGradient`.
- Witnesses: `FiniteElement.exists_cartesianPPR_unitSquare_witness`, `FiniteElement.exists_cartesianPPR_not_exact_cubic_witness`.

**Sources**: [Wahlbin 1995](https://doi.org/10.1007/bfb0096835), *Superconvergence in Galerkin Finite Element Methods*; [Babuška & Strouboulis 2001](https://doi.org/10.1093/oso/9780198502760.001.0001), *The Finite Element Method and its Reliability*; [Zhang & Naga 2005](https://doi.org/10.1137/s1064827503402837), *A New Finite Element Gradient Recovery Method: Superconvergence Property*; [Naga & Zhang 2004](https://doi.org/10.1137/s0036142903413002), *A Posteriori Error Estimates Based on the Polynomial Preserving Recovery*


### Recovery-Based A Posteriori Error Indicators, Superconvergence, and Asymptotic Exactness

`PaperLib.NumericalAnalysis.FiniteElement.GradientRecovery.ErrorIndicator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientRecovery/ErrorIndicator.lean) · 41 public theorems · 5 definitions · 594 lines

Develops the abstract Hilbert–Sobolev analysis of gradient-recovery a posteriori error indicators (Zienkiewicz–Zhu / Polynomial-Preserving Recovery type) for `H^1(Ω)` finite element approximations on open subsets `Ω ⊆ ℝ^d` and Cartesian hyperrectangle partitions `openBox a b`:

1. **Local & global recovery error indicators**: elementwise `L^2(K)` indicator `localErrorIndicator`, global `L^2(Ω)` indicator `globalErrorIndicator`, broken Cartesian mesh decomposition `globalErrorIndicator_sq_eq_sum_meshCell` and `globalErrorIndicator_eq_sqrt_sum_meshCell`, true `H^1` gradient error `gradientErrorNorm`, recovered gradient error `recoveredGradientErrorNorm`, and `effectivityIndex`.
2. **Superconvergence, two-sided reliability–efficiency & asymptotic exactness**: abstract superconvergence-from-supercloseness (`superconvergence_of_supercloseness`), two-sided error sandwich (`errorIndicator_two_sided_sandwich`, `abs_globalErrorIndicator_sub_gradientErrorNorm_le`, `errorIndicator_reliability_efficiency_of_ratio`), quantitative asymptotic exactness (`asymptotic_exactness_of_superconvergence`, `asymptotic_exactness_of_superconvergence_pow`), and filter convergence of the effectivity index to `1` (`tendsto_effectivityIndex_one_of_superconvergence`).

**Public declarations** (extracted from source; the module docstring lists none)

`localErrorIndicator`, `localErrorIndicator_def`, `localErrorIndicator_nonneg`, `localErrorIndicator_self_eq`, `localErrorIndicator_sq_eq_setIntegral`, `localErrorIndicator_mono`, `localErrorIndicator_eq_zero_iff`, `globalErrorIndicator`, `globalErrorIndicator_def`, `globalErrorIndicator_nonneg`, `globalErrorIndicator_eq_localErrorIndicator_self`, `localErrorIndicator_le_globalErrorIndicator`, `globalErrorIndicator_sq_eq_setIntegral`, `globalErrorIndicator_eq_zero_iff`, `globalErrorIndicator_sq_eq_sum_meshCell`, `globalErrorIndicator_eq_sqrt_sum_meshCell`, `gradientErrorNorm`, `gradientErrorNorm_def`, `gradientErrorNorm_nonneg`, `gradientErrorNorm_eq_norm_sub`, `gradientErrorNorm_self`, `gradientErrorNorm_comm`, `gradientErrorNorm_le_add`, `gradientErrorNorm_sq_eq_sum_meshCell`, `recoveredGradientErrorNorm`, `recoveredGradientErrorNorm_def`, `recoveredGradientErrorNorm_nonneg`, `recoveredGradientErrorNorm_self`, `recoveredGradientErrorNorm_gradient_self`, `recoveredGradientErrorNorm_le_add`, `recoveredGradientErrorNorm_le_globalErrorIndicator_add_gradientErrorNorm`, `effectivityIndex`, `effectivityIndex_def`, `effectivityIndex_nonneg`, `effectivityIndex_zero_left`, `effectivityIndex_zero_right`, `effectivityIndex_self`, `superconvergence_of_supercloseness`, `superconvergence_of_supercloseness_le_one`, `superconvergence_of_supercloseness_full_order` …

**Sources**: [Verfürth 2013](https://doi.org/10.1093/acprof:oso/9780199679423.001.0001), *A Posteriori Error Estimation Techniques for Finite Element Methods*; [Wahlbin 1995](https://doi.org/10.1007/bfb0096835), *Superconvergence in Galerkin Finite Element Methods*; [Babuška & Strouboulis 2001](https://doi.org/10.1093/oso/9780198502760.001.0001), *The Finite Element Method and its Reliability*; [Naga & Zhang 2004](https://doi.org/10.1137/s0036142903413002), *A Posteriori Error Estimates Based on the Polynomial Preserving Recovery*; [Bank & Xu 2003](https://doi.org/10.1137/s003614290139874x), *Asymptotically Exact A Posteriori Error Estimators, Part I: Grids with Superconvergence*; [Zhang & Zhu 1995](https://doi.org/10.1016/0045-7825(95)00780-5), *Analysis of the superconvergent patch recovery technique and a posteriori error estimator in the finite element method (I)*; [Zhang & Naga 2005](https://doi.org/10.1137/s1064827503402837), *A New Finite Element Gradient Recovery Method: Superconvergence Property*


### Sobolev Embedding and Tensor-Product `Q_r` Lagrange Interpolation Error Estimates

`PaperLib.NumericalAnalysis.FiniteElement.GradientRecovery.InterpolationError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientRecovery/InterpolationError.lean) · 11 public theorems · 0 definitions · 1,429 lines

Develops the supercritical Sobolev-to-$C^0$ embedding on the reference unit hypercube `(0, 1)^d` for `d < 2 * m`, Bramble–Hilbert / Ciarlet interpolation error bounds for arbitrary-degree tensor-product `Q_r` Lagrange elements on shape-regular Cartesian hyperrectangle meshes in both `L^2` and `H^1`, and a-priori nodal perturbation `H^1` interpolation bounds, together with non-vacuity and sharpness witnesses.

**Main declarations**

- Unit cube Sobolev embedding (`d < 2 * m`): `FiniteElement.exists_unitCube_sup_le_sobolevNorm_smooth`, `FiniteElement.exists_unitCube_sup_le_sobolevNorm`.
- Tensor-product `Q_r` interpolation error: `FiniteElement.exists_unitCube_tensorLagrangeInterp_error_const`, `FiniteElement.exists_tensorLagrangeInterp_cell_error_const`, `FiniteElement.exists_tensorLagrangeInterp_error_const`, `FiniteElement.exists_tensorLagrangeInterp_h1_error_const`.
- A-priori nodal perturbation `H^1` interpolation bounds: `FiniteElement.sobolevSeminorm_zero_tensorLagrangeInterp_sub_le`, `FiniteElement.exists_tensorLagrangeInterp_sub_h1_const`, `FiniteElement.exists_tensorLagrange_nodal_approx_h1_const`.
- Non-vacuity & sharpness witnesses: `FiniteElement.exists_interpolationError_unitSquare_witness`, `FiniteElement.exists_interpolation_vanishes_on_linear_witness`.

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Bramble & Hilbert 1970](https://doi.org/10.1137/0707006), *Estimation of Linear Functionals on Sobolev Spaces with Application to Fourier Transforms and Spline Interpolation*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*


### Discrete Least-Squares Polynomial Fitting and Nodal Polynomial-Preserving Recovery

`PaperLib.NumericalAnalysis.FiniteElement.GradientRecovery.LeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientRecovery/LeastSquares.lean) · 46 public theorems · 12 definitions · 938 lines

Develops discrete least-squares polynomial approximation (DLSPA) over finite nodal sample families in `EuclideanSpace ℝ (Fin d)` and the abstract nodal Polynomial-Preserving Recovery (PPR) gradient operator, proving existence, uniqueness, linearity, polynomial reproduction, reindexing and spatial pullback invariance of DLSPA, total-degree polynomial closure under directional derivatives and gradients, and exact polynomial gradient preservation of PPR.

**Main declarations**

- Discrete least-squares polynomial approximation (`DLSPA`): `FiniteElement.nodalEvalLM`, `FiniteElement.euclideanNodalEvalLM`, `FiniteElement.IsNodallyInjective`, `FiniteElement.isNodallyInjective_iff`, `FiniteElement.isNodallyInjective_mono`, `FiniteElement.isNodallyInjective_coordPolySubmodule_of_product`, `FiniteElement.IsDLSPA`, `FiniteElement.isDLSPA_iff_sum_sub_mul_eq_zero`, `FiniteElement.dlspaProj`, `FiniteElement.isDLSPA_dlspaProj`, `FiniteElement.isDLSPA_iff_eq_dlspaProj`, `FiniteElement.exists_unique_isDLSPA`, `FiniteElement.dlspaProj_nodalEvalLM`, `FiniteElement.dlspaProj_eval_eq`, `FiniteElement.dlspaProj_comp_equiv`, `FiniteElement.dlspaProj_comp_space`.
- Polynomial gradient closure & nodal PPR operator: `FiniteElement.const_mem_totalDegreePolySubmodule`, `FiniteElement.const_mem_coordPolySubmodule`, `FiniteElement.fderiv_apply_mem_totalDegreePolySubmodule`, `FiniteElement.gradient_coord_mem_totalDegreePolySubmodule`, `FiniteElement.nodalLagrangeInterp`, `FiniteElement.pprVertexFit`, `FiniteElement.pprVertexFitLM`, `FiniteElement.pprNodalGrad`, `FiniteElement.pprNodalGradLM`, `FiniteElement.pprRecoveredGrad`, `FiniteElement.pprRecoveredGradLM`, `FiniteElement.pprRecoveredGrad_eq_gradient_of_mem_totalDegreePolySubmodule`, `FiniteElement.pprRecoveredGrad_interp_eq_gradient`, `FiniteElement.pprRecoveredGrad_const_eq_zero`, `FiniteElement.pprRecoveredGrad_interp_const_eq_zero`.
- Non-vacuity & sharpness witnesses: `FiniteElement.exists_dlspa_quadratic_2d_witness`, `FiniteElement.exists_not_nodallyInjective_collinear_witness`.

**Sources**: [Wahlbin 1995](https://doi.org/10.1007/bfb0096835), *Superconvergence in Galerkin Finite Element Methods*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Zhang & Naga 2005](https://doi.org/10.1137/s1064827503402837), *A New Finite Element Gradient Recovery Method: Superconvergence Property*; [Zhang 1996](https://doi.org/10.1002/(sici)1098-2426(199607)12:4<507::aid-num6>3.0.co;2-q), *Mathematical analysis of Zienkiewicz–Zhu's derivative patch recovery technique*; [Naga & Zhang 2004](https://doi.org/10.1137/s0036142903413002), *A Posteriori Error Estimates Based on the Polynomial Preserving Recovery*


### Cell Super-Patches and Sobolev Boundedness of Cartesian Gradient Recovery

`PaperLib.NumericalAnalysis.FiniteElement.GradientRecovery.PatchBoundedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientRecovery/PatchBoundedness.lean) · 21 public theorems · 8 definitions · 1,235 lines

Establishes the cell super-patch geometry `Ω_{Q_α}`, `3^d` finite-overlap property, scale-invariant local nodal-to-gradient supremum bounds, local cell-to-super-patch `L^2`–`H^1` stability, and global `L^2`–`H^1` boundedness of the Cartesian Polynomial-Preserving Recovery (`PPR`) operator on aspect-ratio-bounded `d`-dimensional hyperrectangle meshes under standard Lean axioms.

**Main declarations**

- Cell super-patches & overlap: `FiniteElement.cellSuperPatchStart1D`, `FiniteElement.cellSuperPatchWidth1D`, `FiniteElement.cellSuperPatchLower`, `FiniteElement.cellSuperPatchUpper`, `FiniteElement.cellSuperPatch`, `FiniteElement.meshCell_le_cellSuperPatch`, `FiniteElement.cellSuperPatch_le`, `FiniteElement.cartesianPatchNode_mem_closure_cellSuperPatch`, `FiniteElement.cartesianPPR_cell_congr`, `FiniteElement.cellSuperPatch_overlap_card_le`.
- Local & global boundedness: `FiniteElement.exists_cartesianPPR_local_nodal_sup_const`, `FiniteElement.exists_cartesianPPR_local_bounded_const`, `FiniteElement.exists_cartesianPPR_bounded_const`.
- Witnesses: `FiniteElement.exists_cellSuperPatch_bounded_witness`, `FiniteElement.exists_cellSuperPatch_boundary_witness`.

**Sources**: [Wahlbin 1995](https://doi.org/10.1007/bfb0096835), *Superconvergence in Galerkin Finite Element Methods*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Zhang & Naga 2005](https://doi.org/10.1137/s1064827503402837), *A New Finite Element Gradient Recovery Method: Superconvergence Property*; [Naga & Zhang 2004](https://doi.org/10.1137/s0036142903413002), *A Posteriori Error Estimates Based on the Polynomial Preserving Recovery*; [Zhang 1996](https://doi.org/10.1002/(sici)1098-2426(199607)12:4<507::aid-num6>3.0.co;2-q), *Mathematical analysis of Zienkiewicz–Zhu's derivative patch recovery technique*


### Sobolev `W^{r+2, ∞}` Consistency and Sharpness Witnesses for Cartesian PPR Gradient Recovery

`PaperLib.NumericalAnalysis.FiniteElement.GradientRecovery.RecoveryConsistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientRecovery/RecoveryConsistency.lean) · 3 public theorems · 0 definitions · 1,220 lines

Establishes optimal `O(h^{r+1})` consistency of arbitrary-degree `r ≥ 1` Cartesian Polynomial-Preserving Recovery (`cartesianPPR`) on aspect-ratio-bounded `d`-dimensional hyperrectangle meshes for `W^{r+2, ∞}(Ω)` functions in every dimension `d ≥ 1` via inward homothety contraction and interior mollification limits, together with non-vacuity and polynomial sharpness witnesses on `(0, 1)^2` under standard Lean axioms.

**Main declarations**

- `W^{r+2, ∞}` consistency estimate: `FiniteElement.exists_cartesianPPR_wkpTop_consistency_const`.
- Non-vacuity & sharpness witnesses: `FiniteElement.exists_cartesianPPR_consistency_cubic_witness`, `FiniteElement.exists_cartesianPPR_exact_quadratic_zero_error_witness`.

**Sources**: [Wahlbin 1995](https://doi.org/10.1007/bfb0096835), *Superconvergence in Galerkin Finite Element Methods*; [Babuška & Strouboulis 2001](https://doi.org/10.1093/oso/9780198502760.001.0001), *The Finite Element Method and its Reliability*; [Zhang & Naga 2005](https://doi.org/10.1137/s1064827503402837), *A New Finite Element Gradient Recovery Method: Superconvergence Property*; [Naga & Zhang 2004](https://doi.org/10.1137/s0036142903413002), *A Posteriori Error Estimates Based on the Polynomial Preserving Recovery*


### Smooth and Sobolev `H^{r+2}` Consistency of Cartesian PPR Gradient Recovery

`PaperLib.NumericalAnalysis.FiniteElement.GradientRecovery.SmoothConsistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientRecovery/SmoothConsistency.lean) · 6 public theorems · 3 definitions · 1,035 lines

Establishes optimal `O(h^{r+1})` consistency estimates for arbitrary-degree `r ≥ 1` Cartesian Polynomial-Preserving Recovery (`cartesianPPR`) on aspect-ratio-bounded `d`-dimensional hyperrectangle meshes in the smooth `C^{r+2}` and supercritical `H^{r+2}` (`d < 2(r + 2)`) regimes:

1. `C^m` to `W^{m, 2}(U)` embedding helpers (`contDiffToWkp`, `value_contDiffToWkp_ae`, `contDiffToWkp_eq_smoothToWkp`, `iteratedGradient_zero_contDiffToWkp_ae`) on bounded open sets.
2. Global `C^{r+2}(\overline{Ω})` functions in every dimension `d ≥ 1` via cellwise super-patch multivariate Taylor polynomials (`exists_cartesianPPR_smooth_consistency_const`).
3. Sobolev `H^{r+2}(Ω)` functions in the supercritical regime `d < 2(r + 2)` via Bramble–Hilbert polynomial approximation and unit-cube `H^{r+2} ↪ C^0` embeddings on cell super-patches (`exists_cartesianPPR_h_consistency_const`).

**Main declarations**

- Smooth embedding helper: `FiniteElement.exists_wkp_of_contDiff_nat_of_isBounded`, `FiniteElement.contDiffToWkp`, `FiniteElement.value_contDiffToWkp_ae`, `FiniteElement.contDiffToWkp_eq_smoothToWkp`, `FiniteElement.iteratedGradient_zero_contDiffToWkp_ae`.
- Smooth & `H^{r+2}` consistency estimates: `FiniteElement.exists_cartesianPPR_smooth_consistency_const`, `FiniteElement.exists_cartesianPPR_h_consistency_const`.

**Sources**: [Wahlbin 1995](https://doi.org/10.1007/bfb0096835), *Superconvergence in Galerkin Finite Element Methods*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Zhang & Naga 2005](https://doi.org/10.1137/s1064827503402837), *A New Finite Element Gradient Recovery Method: Superconvergence Property*; [Naga & Zhang 2004](https://doi.org/10.1137/s0036142903413002), *A Posteriori Error Estimates Based on the Polynomial Preserving Recovery*; [Bramble & Hilbert 1970](https://doi.org/10.1137/0707006), *Estimation of Linear Functionals on Sobolev Spaces with Application to Fourier Transforms and Spline Interpolation*


### Arbitrary-Degree Tensor-Product `Q_r` Lagrange Elements on Cartesian Hyperrectangles

`PaperLib.NumericalAnalysis.FiniteElement.GradientRecovery.TensorLagrange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/GradientRecovery/TensorLagrange.lean) · 87 public theorems · 19 definitions · 1,457 lines

Flags: 1 formalization caveat

Develops the univariate reference and global continuous piecewise degree-`r` Lagrange basis on uniform interval partitions, its multidimensional Cartesian tensor-product `Q_r` extension on hyperrectangles `openBox a b` in `EuclideanSpace ℝ (Fin d)`, global `H^1(Ω)` conformity via Lipschitz regularity, measure-partition broken Sobolev norm decompositions, nodal `L^2` stability, and scale-invariant global `H^1`–`L^2` inverse inequalities.

**Main declarations**

- Univariate (`1D`): `FiniteElement.refNode1D`, `FiniteElement.refLagrangePoly`, `FiniteElement.refLebesgueConst`, `FiniteElement.uniformNode1D`, `FiniteElement.coarseKnot1D`, `FiniteElement.cellLagrangePoly1D`, `FiniteElement.globalLagrange1D`, `FiniteElement.globalLagrange1D_uniformNode1D`, `FiniteElement.globalLagrange1D_reproduce`, `FiniteElement.sum_abs_globalLagrange1D_le`, `FiniteElement.exists_lipschitzWith_globalLagrange1D`.
- Cartesian `Q_r` mesh & conformity: `FiniteElement.CartesianCellIdx`, `FiniteElement.CartesianNodeIdx`, `FiniteElement.cellLower`, `FiniteElement.cellUpper`, `FiniteElement.meshCell`, `FiniteElement.cartesianMeshSize`, `FiniteElement.closure_openBox`, `FiniteElement.volume_openBox_sdiff_iUnion_meshCell`, `FiniteElement.setIntegral_openBox_eq_sum_meshCell`, `FiniteElement.sobolevSeminorm_sq_eq_sum_meshCell`, `FiniteElement.cartesianNode`, `FiniteElement.tensorLagrangeBasis`, `FiniteElement.tensorLagrangeFun`, `FiniteElement.tensorLagrangeInterp`, `FiniteElement.cellCoordPoly`, `FiniteElement.tensorLagrangeToWkp`, `FiniteElement.restrictL_tensorLagrangeToWkp_eq_polyToWkp`, `FiniteElement.boxAffineMap_cartesianNode_unitCube`, `FiniteElement.tensorLagrangeFun_comp_boxAffineMap_cell`, `FiniteElement.tensorLagrangeInterp_comp_boxAffineMap_cell`.
- Stability & inverse inequality: `FiniteElement.sobolevSeminorm_zero_tensorLagrangeToWkp_le`, `FiniteElement.exists_tensorLagrange_inverse_ineq_const`.

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Georgoulis 2008](https://doi.org/10.1090/s0025-5718-07-02068-6), *Inverse-type estimates on hp-finite element spaces and applications*


### Real Hilbert Complexes, Hodge Decomposition, and the Mixed Hodge–Laplacian

`PaperLib.NumericalAnalysis.FiniteElement.HilbertComplex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HilbertComplex/Basic.lean) · 115 public theorems · 33 definitions · 1,495 lines

Foundational theory of real Hilbert complexes `W₀ →ₗ.[ℝ] W₁ →ₗ.[ℝ] W₂`: bounded embeddings, `graphL2`, `interDomainL2`, `IsCochainPair`, `HasPoincareBound`, `poincareLiftL`, Hodge decomposition projections, compactness criteria, mixed Hodge–Laplacian well-posedness (`HodgeMixedSpace`, `hodgeLaplacianSol`), and `[Nontrivial]` `EuclideanSpace ℝ (Fin 2)` witnesses. All theorems compile `sorry`-free under standard Lean axioms.

**Main declarations**

- `PaperLib.FiniteElement.HilbertComplex.toClosedLinearPMap`, `graphL2`, `mkGraphL2`, `graphFstL`, `graphApplyL`, `l1GraphNorm`, `interDomainL2`, `mkInterDomainL2`, `interFstL`, `interApplyL`, `interAdjointApplyL`.
- `PaperLib.FiniteElement.HilbertComplex.IsCochainPair`, `HasPoincareBound`, `isClosed_range_iff_exists_hasPoincareBound`, `poincareLiftEquiv`, `poincareLiftL`.
- `PaperLib.FiniteElement.HilbertComplex.cocycleSubmodule`, `exactSubmodule`, `coexactSubmodule`, `harmonicSubmodule`, `projExactL`, `projHarmonicL`, `projCocycleL`, `projCoexactL`, `eq_projExactL_add_projHarmonicL_add_projCoexactL`.
- `PaperLib.FiniteElement.HilbertComplex.finiteDimensional_harmonicSubmodule_of_isCompactOperator`, `exists_hasPoincareBound_of_isCompactOperator_interFstL`.
- `PaperLib.FiniteElement.HilbertComplex.HodgeMixedSpace`, `hodgeLaplacianBilin`, `hodgeInfSupConst`, `hodgeMixedRhs`, `hodgeLaplacianEquiv`, `hodgeLaplacianSol`, `existsUnique_hodgeLaplacianSol`, and witnesses.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Brüning & Lesch 1992](https://doi.org/10.1016/0022-1236(92)90147-b), *Hilbert complexes*; [Arnold, Falk & Winther 2010](https://doi.org/10.1090/s0273-0979-10-01278-4), *Finite element exterior calculus: from Hodge theory to numerical stability*


### Arnold–Li Generalized Canonical Projection

`PaperLib.NumericalAnalysis.FiniteElement.HilbertComplex.CanonicalProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HilbertComplex/CanonicalProjection.lean) · 12 public theorems · 1 definitions · 494 lines

Formalizes the construction of the Arnold–Li generalized canonical projection `Π_h : graphL2 d →L[ℝ] graphL2 d` for a closed densely defined operator `d` satisfying a Poincaré bound, a conforming discrete subcomplex step `(V₀, V₁)`, and a bounded cochain projection step `(π₀, π₁)`.

**Main declarations**

- `PaperLib.FiniteElement.HilbertComplex.canonicalProjL`: definition `Π_h w = P_{𝔷_h} w + R_{k,h}(P_{𝔅_h} (d w))`.
- `PaperLib.FiniteElement.HilbertComplex.graphFstL_canonicalProjL`, `graphApplyL_canonicalProjL`, `graphFstL_canonicalProjL_mem`, `projDiscreteCocycleL_canonicalProjL`.
- `PaperLib.FiniteElement.HilbertComplex.inner_graphApplyL_canonicalProjL`, `canonicalProjL_unique`, `canonicalProjL_of_mem`, `canonicalProjL_idem`.
- `PaperLib.FiniteElement.HilbertComplex.norm_canonicalProjL_le`, `norm_graphFstL_sub_canonicalProjL_le`, `abs_inner_sub_canonicalProjL_le_detailed`, `abs_inner_sub_canonicalProjL_le`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Arnold, Falk & Winther 2010](https://doi.org/10.1090/s0273-0979-10-01278-4), *Finite element exterior calculus: from Hodge theory to numerical stability*


### Conforming Discrete Subcomplexes, Discrete Hodge Decomposition, and Cochain Projections

`PaperLib.NumericalAnalysis.FiniteElement.HilbertComplex.DiscreteHodge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HilbertComplex/DiscreteHodge.lean) · 65 public theorems · 20 definitions · 971 lines

Foundational discrete Hilbert complex theory for conforming closed subcomplexes `V₀ ≤ D(d₀)`, `V₁ ≤ D(d₁)`, `V₂ ≤ W₂` of a real Hilbert complex `W₀ →ₗ.[ℝ] W₁ →ₗ.[ℝ] W₂`: orthogonal projections and best approximation on closed subspaces, bounded discrete differentials and codifferentials, discrete Hodge decomposition, bounded cochain projections, Céa quasi-optimality, dense-domain extension, and discrete Poincaré inequalities and lifts.

**Main declarations**

- `PaperLib.FiniteElement.HilbertComplex.projSubspaceL`, `bestApproxError`, `bestApproxError_eq_norm_sub_projSubspaceL`.
- `PaperLib.FiniteElement.HilbertComplex.IsDiscreteSubcomplexStep`, `IsDiscreteSubcomplex`, `discreteDiffL`, `discreteDiff`, `discreteCodiffL`, `discreteGraphL2Equiv`, `isCochainPair_discreteDiff`.
- `PaperLib.FiniteElement.HilbertComplex.discreteCocycleSubmodule`, `discreteExactSubmodule`, `discreteCoexactSubmodule`, `discreteHarmonicSubmodule`, `projDiscreteCocycleL`, `projDiscreteExactL`, `projDiscreteCoexactL`, `projDiscreteHarmonicL`, `discrete_hodge_decomposition`.
- `PaperLib.FiniteElement.HilbertComplex.IsBoundedCochainProjStep`, `IsBoundedCochainProj`, `cea_quasi_optimality`, `one_le_opNorm_of_fix_nontrivial`, `extendCochainProjL`, `extendCochainProjL_spec`.
- `PaperLib.FiniteElement.HilbertComplex.discrete_poincare_norm_le`, `discreteDiff_hasPoincareBound`, `isClosed_discreteExactSubmodule`, `discretePoincareLiftL`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*; [Falk & Winther 2014](https://doi.org/10.1090/s0025-5718-2014-02827-5), *Local bounded cochain projections*


### Riesz Mass Isomorphisms, Dual Discrete Differentials, and Weighted `L²` Pairings

`PaperLib.NumericalAnalysis.FiniteElement.HilbertComplex.RieszMass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HilbertComplex/RieszMass.lean) · 19 public theorems · 6 definitions · 313 lines

Dual-space operator calculus on conforming discrete Hilbert subcomplexes `V₀ → V₁ → V₂` and bounded-multiplier subspaces of real `L²(μ)` spaces: Riesz mass isomorphisms `rieszMass V : V ≃ₗᵢ[ℝ] StrongDual ℝ V`, strong-form dual differentials `dualDiffL`, weak-form dual codifferentials `dualCodiffL`, dual cochain exactness, and continuous `L²(μ)` weighted scalar/vector dual functionals `lpScalarMulDual`, `lpVecMulDual`, and `lpVecDotDual`.

**Main declarations**

- `PaperLib.FiniteElement.HilbertComplex.rieszMass`, `rieszMass_apply_apply`, `rieszMass_symm_apply`.
- `PaperLib.FiniteElement.HilbertComplex.dualDiffL`, `dualCodiffL`, `dualCodiffL_apply_eq_dualDiffL`, `dualCodiffL_rieszMass_symm_dualCodiffL_eq_zero`.
- `PaperLib.FiniteElement.HilbertComplex.lpScalarMulDual`, `lpScalarMulDual_symm`, `lpScalarMulDual_right_comm`, `lpVecMulDual`, `lpVecMulDual_self_adjoint`, `lpVecDotDual`, `lpVecMulDual_eq_lpVecDotDual`.
- `PaperLib.FiniteElement.HilbertComplex.rieszMassWitnessFinTwo`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; Rudin 1991, *Functional Analysis*; [Holst & Stern 2012](https://doi.org/10.1007/s10208-012-9119-7), *Geometric Variational Crimes: Hilbert Complexes, Finite Element Exterior Calculus, and Problems on Hypersurfaces*


### Coexact Consistency, Harmonic Gap, and Mixed Hodge–Laplacian Harmonic Error

`PaperLib.NumericalAnalysis.FiniteElement.HilbertComplex.Subcomplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HilbertComplex/Subcomplex.lean) · 30 public theorems · 9 definitions · 1,070 lines

Higher-level approximation theory for conforming discrete subcomplexes of a real Hilbert complex `W₀ →ₗ.[ℝ] W₁ →ₗ.[ℝ] W₂` (re-exporting `DiscreteHodge`): primal/dual lift errors and coexact consistency, exact projection error bounds, harmonic gap `μ_h = ‖(I - π₁) P_ℌ‖`, harmonic projection isomorphisms (`μ_h < 1`), discrete mixed Hodge–Laplacian harmonic error estimates, and `[Nontrivial]` `EuclideanSpace ℝ (Fin 2)` sharpness witnesses. All theorems compile `sorry`-free under standard Lean axioms.

**Main declarations**

- Re-exports `PaperLib.NumericalAnalysis.FiniteElement.HilbertComplex.DiscreteHodge`.
- `PaperLib.FiniteElement.HilbertComplex.primalLiftError`, `dualLiftError`, `coexactConsistencyConst`, `coexact_consistency`, `norm_sub_projDiscreteExactL_le`.
- `PaperLib.FiniteElement.HilbertComplex.harmonicGap`, `harmonicGap_eq_sSup`, `norm_projExactL_le_harmonicGap_of_mem_discreteHarmonic`, `norm_projDiscreteHarmonicL_nonconformity_le`, `harmonicProjRestrictEquiv`, `discreteHarmonicProjRestrictEquiv`, `finrank_discreteHarmonicSubmodule_eq`.
- `PaperLib.FiniteElement.HilbertComplex.discrete_hodgeLaplacianSol_harmonic_eq`, `mixed_hodgeLaplacian_harmonic_error`, `mixed_hodgeLaplacian_harmonic_error_of_mem_orthogonal`.
- `PaperLib.FiniteElement.HilbertComplex.harmonicSubcomplexZeroGapWitness`, `harmonicSubcomplexUnitGapWitness`, `nonSubcomplexStepWitness`, `nonCochainProjStepWitness`, `coexactConsistencyWitness`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Arnold, Falk & Winther 2010](https://doi.org/10.1090/s0273-0979-10-01278-4), *Finite element exterior calculus: from Hodge theory to numerical stability*; [Christiansen & Winther 2008](https://doi.org/10.1090/s0025-5718-07-02081-9), *Smoothed projections in finite element exterior calculus*


### Broken Polynomial Spaces, Trace Faithfulness, and Integration by Parts

`PaperLib.NumericalAnalysis.FiniteElement.HybridizableDG.BrokenSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HybridizableDG/BrokenSpace.lean) · 143 public theorems · 34 definitions · 1,470 lines

Formalizes multivariate bounded-degree polynomial spaces, ambient evaluation and differential operators, restricted polynomial spaces on cells and mesh facets, broken scalar/velocity and homogeneous-Dirichlet skeleton finite-element spaces on general conforming polyhedral meshes (`PolyhedralMesh`), cellwise and facetwise weighted $L^2$ trace faithfulness, exact finite-element dimension formulas (including the hyperplane-ideal restriction kernel dimension and low-dimensional specializations), constant-kernel characterization for the polynomial gradient, broken integration by parts, interior-facet flux conservation, and elementwise mass conservation.

**Main definitions**

- `PaperLib.HybridizableDG.mvPolySpace`, `polyEval`, `polyEvalLM`, `polyGrad`, `polyEvalVec`, `polyDiv`, `polyRestrictLM`, `restrictedPolySpace`, `polyRestrictTo`
- `PaperLib.HybridizableDG.BrokenScalarSpace`, `BrokenVelocitySpace`, `SkeletonSpace`, `singleIntFaceSkeleton`, `brokenGrad`, `brokenDiv`, `singleCellScalar`, `cellIndicatorScalar`, `singleCellVelocity`, `evalBrokenScalar`, `evalBrokenVelocity`, `extendFaceFun`, `evalSkeleton`, `volumeScalarPairing`, `volumeVecPairing`, `bdryPairing`, `velocityNormalTrace`

**Main results**

- `PaperLib.HybridizableDG.eq_zero_of_polyEval_eq_zero_on_isOpen`, `eq_zero_of_setIntegral_weight_sq_polyEval_eq_zero`, `eq_zero_of_setIntegral_cell_sq_polyEval_eq_zero`, `eq_zero_of_setIntegral_cell_norm_sq_polyEvalVec_eq_zero`, `mvPolySpaceEquivRestrictedOfIsOpen`, `brokenScalarEquivCellRestricted`, `brokenScalarEquivClosureCellRestricted`, `finrank_restrictedPolySpace_cell`, `finrank_brokenScalarSpace`, `finrank_brokenVelocitySpace`
- `PaperLib.HybridizableDG.eq_zero_on_face_of_setIntegral_weight_sq_eq_zero`, `eq_zero_of_setIntegral_face_weight_sq_eq_zero`, `finrank_restrictedPolySpace_face`, `skeletonSpaceEquivIntFaces`, `finrank_skeletonSpace`, `polyGrad_eq_zero_on_cell_iff_exists_const`, `finrank_ker_polyRestrictTo_face`
- `PaperLib.HybridizableDG.cell_integration_by_parts_poly`, `broken_integration_by_parts`, `bdryPairing_skeleton_eq_zero_iff_intFace_sum_eq_zero`, `sum_face_integral_eq_cell_integral_of_mass_balance`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Cohen & Pernet 2017](https://doi.org/10.1007/978-94-017-7761-2), *Finite Element and Discontinuous Galerkin Methods for Transient Wave Equations*; [Cockburn, Gopalakrishnan & Lazarov 2009](https://doi.org/10.1137/070706616), *Unified Hybridization of Discontinuous Galerkin, Mixed, and Continuous Galerkin Methods for Second Order Elliptic Problems*


### General Conforming Polyhedral Meshes for Hybridizable Discontinuous Galerkin Methods

`PaperLib.NumericalAnalysis.FiniteElement.HybridizableDG.Mesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HybridizableDG/Mesh.lean) · 52 public theorems · 16 definitions · 1,417 lines

Formalizes general conforming $d$-dimensional polyhedral finite-element meshes (`PolyhedralMesh`) on $\Omega \subseteq \mathbb{R}^d$ ($d \ge 1$) without two-point flux approximation (TPFA) cell-center orthogonality constraints, together with cellwise Gauss--Green and Green's identities, unconditional interior-facet component-to-boundary reachability, bridges from TPFA admissible meshes and non-uniform Cartesian grids, and a concrete non-Cartesian 2D simplicial right-triangle mesh on $(0, 1)^2$.

**Main definitions**

- `PaperLib.HybridizableDG.PolyhedralMesh`, `PolyhedralMesh.cellMeasure`, `PolyhedralMesh.faceMeasure`, `PolyhedralMesh.cellDiam`, `PolyhedralMesh.meshSize`, `PolyhedralMesh.incidentCells`, `PolyhedralMesh.faceCell`, `PolyhedralMesh.AdjInt`, `PolyhedralMesh.ofAdmissibleMesh`, `PolyhedralMesh.ofCartesianGrid`, `PaperLib.HybridizableDG.unitSquare2D`, `PaperLib.HybridizableDG.splitUnitSquareTriMesh`

**Main results**

- `PaperLib.HybridizableDG.PolyhedralMesh.isOpen_cell`, `PolyhedralMesh.convex_cell`, `PolyhedralMesh.measurableSet_cell`, `PolyhedralMesh.isCompact_closure_cell`, `PolyhedralMesh.isCompact_face`, `PolyhedralMesh.measurableSet_face`, `PolyhedralMesh.face_nonempty`, `PolyhedralMesh.cellFaces_nonempty`, `PolyhedralMesh.cellMeasure_pos`, `PolyhedralMesh.volume_cell_lt_top`, `PolyhedralMesh.euclideanHausdorffMeasure_face_lt_top`, `PolyhedralMesh.faceMeasure_pos`, `PolyhedralMesh.cellDiam_pos`, `PolyhedralMesh.cellDiam_le_meshSize`, `PolyhedralMesh.meshSize_pos`, `PolyhedralMesh.isBounded_closure_domain`, `PolyhedralMesh.isBounded_domain`, `PolyhedralMesh.volume_domain_lt_top`, `PolyhedralMesh.mem_intFaces_or_bdryFaces`, `PolyhedralMesh.not_mem_intFaces_iff_mem_bdryFaces`, `PolyhedralMesh.incidentCells_nonempty`, `PolyhedralMesh.mem_cellFaces_faceCell`, `PolyhedralMesh.otherCell_of_mem_intFaces`, `PolyhedralMesh.incidentCells_int`, `PolyhedralMesh.incidentCells_bdry`, `PolyhedralMesh.unique_cell_of_mem_bdryFaces`, `PolyhedralMesh.exists_polyhedronFacet_of_mem_cellFaces`, `PolyhedralMesh.outNormal_int_neg`
- `PaperLib.HybridizableDG.PolyhedralMesh.setIntegral_cell_trace_fderiv`, `PolyhedralMesh.setIntegral_cell_fderiv_apply`, `PolyhedralMesh.setIntegral_cell_grad_inner_add_div`
- `PaperLib.HybridizableDG.PolyhedralMesh.AdjInt.symm`, `PolyhedralMesh.exists_bdryFace_reachable`, `PolyhedralMesh.bdryFaces_nonempty`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Cohen & Pernet 2017](https://doi.org/10.1007/978-94-017-7761-2), *Finite Element and Discontinuous Galerkin Methods for Transient Wave Equations*; [Cockburn, Gopalakrishnan & Lazarov 2009](https://doi.org/10.1137/070706616), *Unified Hybridization of Discontinuous Galerkin, Mixed, and Continuous Galerkin Methods for Second Order Elliptic Problems*


### Local Elementwise Pressure Postprocessing and Skeleton Rigidity

`PaperLib.NumericalAnalysis.FiniteElement.HybridizableDG.Postprocessing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HybridizableDG/Postprocessing.lean) · 26 public theorems · 5 definitions · 726 lines

Formalizes cellwise and global local pressure postprocessing ($p_h^* \in W_h^{k+1}$) together with homogeneous-Dirichlet and mixed-Dirichlet skeleton rigidity on general conforming polyhedral meshes (`PaperLib.HybridizableDG.PolyhedralMesh`):

- **Cellwise postprocessing bilinear form** (`cellPostprocessForm`): the symmetric positive-definite form $B_K(r, q) = \int_K \langle \nabla r, \nabla q \rangle\,dx + (\int_K r\,dx)(\int_K q\,dx)$ on $\mathcal{P}_{k+1}(\mathbb{R}^d)$, strict definiteness (`cellPostprocessForm_self_eq_zero_iff`), and linear isomorphism onto the algebraic dual space (`bijective_cellPostprocessForm`, `cellPostprocessFormEquiv`).
- **Local elementwise pressure postprocessing** (`existsUnique_cellPostprocessedPressure`, `cellPostprocessedPressure`, `existsUnique_postprocessedPressure`, `postprocessedPressure`): unique solvability for any cellwise integrable vector field $\bm{w} = (\bm{w}_K)_K$ and cellwise integrable scalar field $p = (p_K)_K$, together with gradient orthogonality, cell-mean preservation, uniqueness characterization, and exact reproduction of degree-$(k+1)$ polynomials (`cellPostprocessedPressure_eq_of_exact`, `postprocessedPressure_eq_of_exact`).
- **Skeleton rigidity for gradient-free fields** (`brokenScalar_const_eq_along_reflTransGen_adjInt`, `eq_zero_of_brokenGrad_eq_zero_and_dirichlet_reachable`, `eq_zero_of_brokenGrad_eq_zero_and_trace_eq_skeleton`): elimination of cellwise constant modes along interior-facet chains reaching Dirichlet boundary facets, without global connectedness assumptions on $\Omega$, plus pure-Neumann sharpness when the Dirichlet facet set is empty (`exists_nonzero_of_empty_dirFaces`).

**Main definitions**

- `PaperLib.HybridizableDG.cellPostprocessForm`, `cellPostprocessFormEquiv`, `cellPostprocessedPressure`, `postprocessedPressure`

**Main results**

- `PaperLib.HybridizableDG.cellPostprocessForm_symm`, `cellPostprocessForm_self_nonneg`, `cellPostprocessForm_self_eq_zero_iff`, `bijective_cellPostprocessForm`
- `PaperLib.HybridizableDG.existsUnique_cellPostprocessedPressure`, `cellPostprocessedPressure_grad_spec`, `cellPostprocessedPressure_mean_spec`, `cellPostprocessedPressure_eq_iff`, `cellPostprocessedPressure_zero`, `cellPostprocessedPressure_eq_of_exact`
- `PaperLib.HybridizableDG.existsUnique_postprocessedPressure`, `postprocessedPressure_grad_spec`, `postprocessedPressure_mean_spec`, `postprocessedPressure_eq_iff`, `postprocessedPressure_zero`, `postprocessedPressure_eq_of_exact`, `integrableOn_cell_evalBrokenScalar`, `integrableOn_cell_evalBrokenVelocity`
- `PaperLib.HybridizableDG.brokenScalar_const_eq_along_reflTransGen_adjInt`, `eq_zero_of_brokenGrad_eq_zero_and_dirichlet_reachable`, `eq_zero_of_brokenGrad_eq_zero_and_trace_eq_skeleton`, `exists_nonzero_of_empty_dirFaces`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Cockburn, Dong & Guzmán 2008](https://doi.org/10.1090/s0025-5718-08-02123-6), *A superconvergent LDG-hybridizable Galerkin method for second-order elliptic problems*; [Cockburn, Gopalakrishnan & Sayas 2010](https://doi.org/10.1090/s0025-5718-10-02334-3), *A projection-based error analysis of HDG methods*


### Anisotropic Side Trace and Polynomial Inverse Inequalities on Hyperrectangles

`PaperLib.NumericalAnalysis.FiniteElement.HyperrectangleSobolev.AnisotropicInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HyperrectangleSobolev/AnisotropicInverse.lean) · 20 public theorems · 1 definitions · 912 lines

Establishes scale-exact anisotropic `L^2` side trace inequalities on nondegenerate planar open rectangles `openBox a b` in `EuclideanSpace ℝ (Fin 2)` that depend solely on the transverse side length `b (finTwoOther dir) - a (finTwoOther dir)` and the transverse weak partial derivative `wkpPartialDeriv (finTwoOther dir) 0 u`, proves directional chain-rule scaling under `boxAffineMap a b` together with anisotropic coordinate-polynomial inverse inequalities for weak partial derivatives and `L^2` side traces without shape-regularity hypotheses, and establishes exact scaling attainment on the nonzero constant polynomial `1` as well as sharpness theorems refuting scale-free bounds.

**Main declarations**

- `FiniteElement.norm_boxSideTrace_sq_le`, `FiniteElement.norm_boxSideTrace_le`, `FiniteElement.norm_boxSideTrace_sq_le_weighted`, `FiniteElement.norm_boxSideTrace_sq_le_scaled`
- `FiniteElement.partialDeriv_comp_boxAffineMap`, `FiniteElement.value_one_polyToWkp_eq_coordPolyLpMap`, `FiniteElement.norm_coordPolyLpMap_sq`, `FiniteElement.norm_wkpPartialDeriv_polyToWkp_sq`
- `FiniteElement.exists_anisotropicCoordPoly_deriv_le`, `FiniteElement.exists_anisotropicPoly_deriv_le`, `FiniteElement.exists_anisotropicCoordPoly_trace_le`, `FiniteElement.exists_anisotropicPoly_trace_le`
- `FiniteElement.const_one_mem_coordPolySubmodule`, `FiniteElement.constOneCoordPoly`, `FiniteElement.norm_coordPolyLpMap_constOneCoordPoly`, `FiniteElement.norm_coordPolyLpMap_constOneCoordPoly_pos`, `FiniteElement.norm_boxSideTrace_constOneCoordPoly`
- `FiniteElement.wkpPartialDeriv_polyToWkp_eq_zero_of_zero`, `FiniteElement.not_exists_scaleFree_anisotropicPoly_trace_le`, `FiniteElement.not_exists_scaleFree_anisotropicPoly_deriv_le`

**Sources**: [Apel 1999](https://openalex.org/W7017259226), *Anisotropic Finite Elements: Local Estimates and Applications*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Georgoulis 2008](https://doi.org/10.1090/s0025-5718-07-02068-6), *Inverse-type estimates on hp-finite element spaces and applications*; [Verfürth 1999](https://doi.org/10.1051/m2an:1999158), *Error estimates for some quasi-interpolation operators*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*


### Scaled Anisotropic Rectangle Trace Error Estimates

`PaperLib.NumericalAnalysis.FiniteElement.HyperrectangleSobolev.AnisotropicScaledTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HyperrectangleSobolev/AnisotropicScaledTrace.lean) · 15 public theorems · 5 definitions · 1,252 lines

Extends the reference-square trace estimates of `FiniteElement.AnisotropicTrace` to arbitrary nondegenerate planar open rectangles `openBox a b` via diagonal affine scaling along `boxAffineMap a b`.

**Main declarations**

- `FiniteElement.setIntegral_Ioo_boxSideEmbed_eq_mul_zero_one`, `FiniteElement.iteratedCoordDeriv_partialDeriv_comp_boxAffineMap`, `FiniteElement.norm_value_zero_wkpPartialDerivList_head_replicate_pullback`
- `FiniteElement.exists_smooth_openBox_coordPolyProj_trace_sq_le`, `FiniteElement.exists_smooth_openBox_coordPolyProj_tangentialDeriv_sq_le`, `FiniteElement.exists_smooth_openBox_coordPolyProj_normalDeriv_sq_le`
- `FiniteElement.exists_openBox_coordPolyProj_trace_sq_le`, `FiniteElement.exists_openBox_coordPolyProj_trace_le`, `FiniteElement.exists_openBox_coordPolyProj_tangentialDeriv_sq_le`, `FiniteElement.exists_openBox_coordPolyProj_tangentialDeriv_le`, `FiniteElement.exists_openBox_coordPolyProj_normalDeriv_sq_le`, `FiniteElement.exists_openBox_coordPolyProj_normalDeriv_le`
- `FiniteElement.exists_contDiff_openBox_coordPolyProj_trace_sq_le`, `FiniteElement.exists_contDiff_openBox_coordPolyProj_tangentialDeriv_sq_le`, `FiniteElement.exists_contDiff_openBox_coordPolyProj_normalDeriv_sq_le`

**Sources**: [Apel 1999](https://openalex.org/W7017259226), *Anisotropic Finite Elements: Local Estimates and Applications*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Georgoulis 2008](https://doi.org/10.1090/s0025-5718-07-02068-6), *Inverse-type estimates on hp-finite element spaces and applications*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*


### Reference-Square Anisotropic Trace Error Bounds and Global Smooth Sobolev Density

`PaperLib.NumericalAnalysis.FiniteElement.HyperrectangleSobolev.AnisotropicTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HyperrectangleSobolev/AnisotropicTrace.lean) · 30 public theorems · 10 definitions · 1,395 lines

Develops iterated weak coordinate derivatives `FiniteElement.wkpIterCoordDeriv` on `TauCeti.Wkp volume U 2 m`, global `C^∞(ℝ²)` Sobolev density on `(0, 1)²` and on arbitrary nondegenerate planar open rectangles `openBox a b`, affine scaling identities for `wkpIterCoordDeriv`, a 1D higher-order endpoint trace inequality, and the three unit-square anisotropic trace error estimates `(I1)`–`(I3)` for the `L²((0, 1)²)` orthogonal tensor-product polynomial projection `FiniteElement.coordPolyProj` onto `ℚ_k`: function trace (`1 ≤ m ≤ k + 1`), tangential derivative trace (`2 ≤ m ≤ k + 1`), and normal derivative trace (`2 ≤ m ≤ k + 1`).

**Main declarations**

- `FiniteElement.wkpIterCoordDeriv`, `FiniteElement.wkpIterCoordDerivL`, `FiniteElement.wkpPartialDerivListL`, `FiniteElement.wkpIterCoordDeriv_eq_wkpPartialDerivList`, `FiniteElement.value_wkpIterCoordDeriv_ae_of_contDiffOn`, `FiniteElement.norm_value_zero_wkpIterCoordDeriv_pullback`
- `FiniteElement.exists_smooth_unitSquare_approximation`, `FiniteElement.exists_smooth_openBox_approximation`
- `FiniteElement.exists_unit_endpoint_sq_le_of_iteratedDeriv`, `FiniteElement.exists_unitSquare_coordPolyProj_trace_sq_le`, `FiniteElement.exists_unitSquare_coordPolyProj_tangentialDeriv_sq_le`, `FiniteElement.exists_unitSquare_coordPolyProj_normalDeriv_sq_le`

**Sources**: [Apel 1999](https://openalex.org/W7017259226), *Anisotropic Finite Elements: Local Estimates and Applications*; [Maz'ya 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Georgoulis 2008](https://doi.org/10.1090/s0025-5718-07-02068-6), *Inverse-type estimates on hp-finite element spaces and applications*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*; [Bramble & Hilbert 1970](https://doi.org/10.1137/0707006), *Estimation of Linear Functionals on Sobolev Spaces with Application to Fourier Transforms and Spline Interpolation*


### Polynomial Inverse Inequalities and Bramble–Hilbert Approximation on Hyperrectangles

`PaperLib.NumericalAnalysis.FiniteElement.HyperrectangleSobolev.Approximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HyperrectangleSobolev/Approximation.lean) · 28 public theorems · 6 definitions · 1,412 lines

Develops multivariate coordinate-degree (`coordPolySubmodule`) and total-degree (`totalDegreePolySubmodule`) polynomial subspaces on `EuclideanSpace ℝ (Fin n)`, their canonical embeddings into `W^{m, 2}(U)`, scale-invariant `H^k`–`L^2` polynomial inverse inequalities on hyperrectangles, and uniform Deny–Lions / Bramble–Hilbert polynomial approximation estimates on aspect-ratio-bounded open hyperrectangles.

**Main declarations**

- `FiniteElement.monomialFun`, `FiniteElement.coordPolySubmodule`, `FiniteElement.totalDegreePolySubmodule`, `FiniteElement.smoothToWkp`, `FiniteElement.polyToWkp`, `FiniteElement.polyToWkpLM`
- `FiniteElement.polyToWkp_value_injective_zero_one`, `FiniteElement.exists_poly_inverse_ineq_unit_cube`, `FiniteElement.exists_poly_inverse_ineq_const`
- `FiniteElement.exists_unit_cube_poly_approx_const`, `FiniteElement.exists_box_poly_approx_const`, `FiniteElement.exists_box_coordPoly_approx_const`
- `FiniteElement.exists_box_sobolev_witness`, `FiniteElement.exists_not_hasBoundedAspectRatio_witness`

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Apel 1999](https://openalex.org/W7017259226), *Anisotropic Finite Elements: Local Estimates and Applications*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Bramble & Hilbert 1970](https://doi.org/10.1137/0707006), *Estimation of Linear Functionals on Sobolev Spaces with Application to Fourier Transforms and Spline Interpolation*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*; [Georgoulis 2008](https://doi.org/10.1090/s0025-5718-07-02068-6), *Inverse-type estimates on hp-finite element spaces and applications*


### Open Hyperrectangles, Reference Scaling, and Sobolev Seminorms

`PaperLib.NumericalAnalysis.FiniteElement.HyperrectangleSobolev.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HyperrectangleSobolev/Basic.lean) · 54 public theorems · 12 definitions · 845 lines

Flags: 1 formalization caveat

Defines axis-aligned open hyperrectangles `FiniteElement.openBox` in `EuclideanSpace ℝ (Fin n)`, mesh size `boxMeshSize`, shape-regular aspect ratio `HasBoundedAspectRatio`, reference-to-physical scaling maps `boxLinearEquiv` and `boxAffineMap`, iterated Sobolev order restrictions `lowerOrderN`, and `H^k` seminorms `sobolevSeminorm` on `TauCeti`'s weak Sobolev spaces `Wkp ℝ U m 2` with two-sided reference cube pullback scaling.

**Main declarations**

- `FiniteElement.openBox`, `FiniteElement.boxMeshSize`, `FiniteElement.HasBoundedAspectRatio`
- `FiniteElement.boxLinearEquiv`, `FiniteElement.boxAffineMap`, `FiniteElement.boxAffineMapInv`
- `FiniteElement.lowerOrderNL`, `FiniteElement.lowerOrderN`, `FiniteElement.sobolevSeminorm`
- `FiniteElement.norm_sq_eq_sum_sobolevSeminorm_sq`, `FiniteElement.sobolevSeminorm_restrictL_le`, `FiniteElement.sobolevSeminorm_of_contDiffOn`, `FiniteElement.qmp_affine_restrict`, `FiniteElement.exists_pullback_openBox`

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Maz'ya 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Apel 1999](https://openalex.org/W7017259226), *Anisotropic Finite Elements: Local Estimates and Applications*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*


### Chained Hyperrectangle Polynomial Approximation and Enlargement Estimates

`PaperLib.NumericalAnalysis.FiniteElement.HyperrectangleSobolev.BoxChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HyperrectangleSobolev/BoxChain.lean) · 7 public theorems · 2 definitions · 770 lines

Develops scale-invariant `L^2` polynomial norm-enlargement inequalities on axis-aligned open hyperrectangles, chains of aspect-ratio-bounded overlapping hyperrectangles inside general open domains, and single-polynomial coordinate-degree Sobolev approximation estimates propagated along bounded-length hyperrectangle chains, together with non-convex L-shaped and disconnected-domain sharpness witnesses.

**Main declarations**

- `FiniteElement.exists_poly_l2_enlarge_unit_cube`, `FiniteElement.exists_poly_l2_enlarge_const`
- `FiniteElement.IsBoundedBoxChain`, `FiniteElement.isBoundedBoxChain_def`, `FiniteElement.isBoundedBoxChain_iff`
- `FiniteElement.exists_chained_box_coordPoly_approx_const`
- `FiniteElement.exists_l_shaped_box_chain_witness`, `FiniteElement.exists_disconnected_two_boxes_no_const_approx`

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Maz'ya 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*; [Dekel & Leviatan 2004](https://doi.org/10.1137/s0036141002417589), *The Bramble–Hilbert Lemma for Convex Domains*; [Bramble & Hilbert 1970](https://doi.org/10.1137/0707006), *Estimation of Linear Functionals on Sobolev Spaces with Application to Fourier Transforms and Spline Interpolation*


### Weak Derivatives, Side Traces, and Sobolev Green Identities on Hyperrectangles

`PaperLib.NumericalAnalysis.FiniteElement.HyperrectangleSobolev.FacetGreen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HyperrectangleSobolev/FacetGreen.lean) · 79 public theorems · 14 definitions · 1,434 lines

Develops weak directional derivatives (`wkpLineDeriv`), coordinate weak partial derivatives (`wkpPartialDeriv`, `wkpPartialDerivList`), and the weak Laplacian (`wkpLaplacian`) on higher-order Hilbertian Sobolev spaces `TauCeti.Wkp volume U 2 m`, establishes isometric one-dimensional parameterizations (`boxSideEmbed`) and `L^2` side trace operators (`boxSideTrace`) for open rectangles `openBox a b` in `EuclideanSpace ℝ (Fin 2)` together with inter-element trace continuity and subbox zero-trace inheritance, and proves Sobolev integration by parts as well as Green's first and second identities on `openBox a b`.

**Main declarations**

- `FiniteElement.wkpLineDeriv`, `FiniteElement.wkpLineDerivL`, `FiniteElement.wkpPartialDeriv`, `FiniteElement.wkpPartialDerivL`, `FiniteElement.wkpPartialDerivList`, `FiniteElement.wkpLaplacian`, `FiniteElement.wkpLaplacianL`
- `FiniteElement.norm_value_zero_wkpPartialDerivList_le_sobolevSeminorm`, `FiniteElement.value_wkpPartialDeriv_ae_of_contDiffOn`, `FiniteElement.value_wkpLaplacian_ae_of_contDiffOn`, `FiniteElement.trace_iteratedGradient_ae_eq_value_wkpLaplacian`
- `FiniteElement.finTwoOther`, `FiniteElement.boxSideToSum`, `FiniteElement.boxSideNormal`, `FiniteElement.boxSideEmbed`, `FiniteElement.openBox_eq_polyhedronBox`, `FiniteElement.image_Icc_boxSideEmbed_eq_polyhedronFacet`, `FiniteElement.measurePreserving_boxSideEmbed`
- `FiniteElement.boxSideTrace`, `FiniteElement.boxSideTrace_ae_eq_of_continuousOn`, `FiniteElement.setIntegral_polyhedronFacet_eq_setIntegral_Ioo`, `FiniteElement.boxSideTrace_adjacent_eq`, `FiniteElement.boxSideTrace_adjacent_ae_eq`, `FiniteElement.boxSideTrace_subbox_eq_zero`
- `FiniteElement.setIntegral_openBox_partialDeriv_mul_add_mul_wkpPartialDeriv`, `FiniteElement.setIntegral_openBox_partialDeriv_mul_add_mul_wkpPartialDeriv_sub`, `FiniteElement.setIntegral_openBox_grad_inner`, `FiniteElement.setIntegral_openBox_wkpLaplacian_mul`

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Verfürth 1999](https://doi.org/10.1051/m2an:1999158), *Error estimates for some quasi-interpolation operators*


### Orthogonal Polynomial Projections on Hyperrectangles and Intervals

`PaperLib.NumericalAnalysis.FiniteElement.HyperrectangleSobolev.PolyProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HyperrectangleSobolev/PolyProjection.lean) · 59 public theorems · 14 definitions · 1,195 lines

Develops the $L^2(\mathrm{openBox}\;a\;b)$-orthogonal projection `FiniteElement.coordPolyProj` onto the tensor-product polynomial space `coordPolySubmodule p` (`ℚ_p`), affine equivariance via change of variables on `openBox a b`, the 1D interval projection `intervalPolyProj` onto univariate polynomials `intervalPolySubmodule k` (`ℙ_k`), orthonormal-basis expansions, inverse inequalities, and 1D $H^1((0, 1))$-stability of `intervalPolyProjCont`.

**Main declarations**

- `FiniteElement.polyToWkp_value_injective_openBox`, `FiniteElement.coordPolyLpMap`, `FiniteElement.coordPolyLpSubmodule`, `FiniteElement.coordPolyLpEquiv`, `FiniteElement.coordPolyLpProj`, `FiniteElement.coordPolyProj`, `FiniteElement.coordPolyProjWkp`
- `FiniteElement.integral_coordPolyProj_mul`, `FiniteElement.eq_coordPolyProj_of_integral_eq`, `FiniteElement.setIntegral_openBox_eq_mul_zero_one`, `FiniteElement.coordPolyProj_comp_boxAffineMap`
- `FiniteElement.intervalPolySubmodule`, `FiniteElement.intervalPolyLpMap`, `FiniteElement.intervalPolyLpSubmodule`, `FiniteElement.intervalPolyProj`, `FiniteElement.intervalPolyProjCont`, `FiniteElement.intervalPolyBasis`
- `FiniteElement.exists_iteratedDeriv_intervalPoly_unit_le`, `FiniteElement.exists_deriv_intervalPolyProj_unit_le`

**Sources**: [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Georgoulis 2008](https://doi.org/10.1090/s0025-5718-07-02068-6), *Inverse-type estimates on hp-finite element spaces and applications*


### Tensor-Product Polynomial Projections and Directional Error Bounds

`PaperLib.NumericalAnalysis.FiniteElement.HyperrectangleSobolev.TensorPolyProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/HyperrectangleSobolev/TensorPolyProjection.lean) · 29 public theorems · 7 definitions · 1,200 lines

Proves 1D polynomial Taylor–Poincaré approximation and $L^2((0, 1))$ / $H^1((0, 1))$ / $H^2((0, 1))$ error bounds for `FiniteElement.intervalPolyProjCont`, constructs the 1D coordinatewise fiber projection `FiniteElement.coordSliceProj` and iterated directional derivative `FiniteElement.iteratedCoordDeriv` on $\mathbb{R}^2$, proves tensor-product factorization of the 2D projection `FiniteElement.coordPolyProj` onto $\mathcal{Q}_k$, and deduces anisotropic directional $L^2((0, 1)^2)$ error bounds for function values, first partial derivatives, mixed second derivatives, and pure second derivatives.

**Main declarations**

- `FiniteElement.exists_intervalPoly_iteratedDeriv_sub_sq_le`, `FiniteElement.exists_iteratedDeriv_sub_intervalPolyProj_unit_sq_le`, `FiniteElement.exists_sub_intervalPolyProj_unit_sq_le`, `FiniteElement.exists_deriv_sub_intervalPolyProj_unit_sq_le`, `FiniteElement.exists_iteratedDeriv_two_sub_intervalPolyProj_unit_sq_le`, `FiniteElement.exists_iteratedDeriv_two_intervalPolyProj_unit_sq_le`
- `FiniteElement.coordUpdate`, `FiniteElement.iteratedCoordDeriv`, `FiniteElement.coordSliceProj`, `FiniteElement.coordPolyProj_unitSquare_eq_coordSliceProj`
- `FiniteElement.exists_unitSquare_sub_coordPolyProj_sq_le`, `FiniteElement.exists_unitSquare_partialDeriv_sub_coordPolyProj_sq_le`, `FiniteElement.exists_unitSquare_mixedDeriv_sub_coordPolyProj_sq_le`, `FiniteElement.exists_unitSquare_secondDeriv_sub_coordPolyProj_sq_le`

**Sources**: [Apel 1999](https://openalex.org/W7017259226), *Anisotropic Finite Elements: Local Estimates and Applications*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Georgoulis 2008](https://doi.org/10.1090/s0025-5718-07-02068-6), *Inverse-type estimates on hp-finite element spaces and applications*; [Bernardi & Maday 1997](https://doi.org/10.1016/s1570-8659(97)80003-8), *Spectral methods*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*


### Vector-Valued Interval Energy Sobolev Spaces

`PaperLib.NumericalAnalysis.FiniteElement.IntervalEnergy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/IntervalEnergy/Basic.lean) · 107 public theorems · 32 definitions · 1,465 lines

Flags: 1 formalization caveat

For a real Hilbert space `H` and endpoints `a, b : ℝ`, `FiniteElement.IntervalEnergySpace H a b` models the vector-valued Sobolev space `H¹(a, b; H)` of trajectories `u ∈ L²(a, b; H)` with weak time derivative `u' ∈ L²(a, b; H)` on `(a, b)`, wrapping `TauCeti.EvolutionSpace (ContinuousLinearMap.id ℝ H) a b`. When `a < b` (`[Fact (a < b)]`), it carries the initial-value energy inner product `⟪u, v⟫_ℝ = ∫ t in Ioo a b, ⟪u'(t), v'(t)⟫_ℝ + ⟪u(a), v(a)⟫_ℝ` and norm `‖u‖ ^ 2 = ‖u'‖_{L²} ^ 2 + ‖u(a)‖_H ^ 2`, under which the Volterra primitive `(f, g) ↦ (t ↦ g + ∫ s in a..t, f s)` is a linear isometric isomorphism from `L²(a, b; H) ×₂ H`.

**Main declarations**

- Carrier & Volterra isometry: `FiniteElement.IntervalEnergySpace`, `toEvolutionSpaceLinearEquiv`, `energyJetEquiv`, `energyJetLIE`, `volterraPrimitiveLIE`, `volterraPrimitiveCLM`, `toEvolutionSpaceCLE`.
- Projections & calculus: `weakDerivL`, `toContinuousMapL`, `evalAtL`, `evalLeftL`, `evalRightL`, `toL2L`, `inner_eq_add`, `inner_eq_integral_add`, `norm_sq_eq`, `inner_volterraPrimitive_left`, `evalAtL_sub_evalAtL`, `toL2L_ae_eq_toContinuousMapL`, `toContinuousMapL_injective`, `toL2L_injective`, `integral_inner_weakDerivL_eq_sub`.
- Sharp embeddings & compactness: `exists_pos_h1Norm_equiv`, `norm_toContinuousMapL_le`, `norm_toContinuousMapL_eq`, `norm_toL2L_le`, `sqrt_sub_le_norm_toL2L`, `norm_toL2L_pos`, `isCompactOperator_toL2L`.
- Curve constructors, composition & `H²`: `absolutelyContinuousOnInterval_toContinuousMapL`, `ofAbsolutelyContinuous`, `ofContDiffOn`, `compContDiff`, `FiniteElement.intervalH2Submodule`, `FiniteElement.secondWeakDeriv`, `FiniteElement.hasWeakLineDerivOn_secondWeakDeriv`, `FiniteElement.secondWeakDeriv_eq_iff`, `FiniteElement.secondWeakDerivLinear`, `FiniteElement.firstDerivOfMemH2`, `FiniteElement.volterraPrimitive_toL2L_mem_intervalH2Submodule`, `FiniteElement.volterraPrimitive_mem_intervalH2Submodule`.
- Unit-interval witnesses: `FiniteElement.unitAffineEnergyWitness`, `FiniteElement.norm_toContinuousMapL_unitAffineEnergyWitness`, `FiniteElement.unitRampEnergyWitness`, `FiniteElement.unitRampEnergyWitness_notMem_intervalH2Submodule`.

**Sources**: [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Thomée 1997](https://doi.org/10.1007/978-3-662-03359-3), *Galerkin Finite Element Methods for Parabolic Problems*; [Douglas & Dupont 1970](https://doi.org/10.1137/0707048), *Galerkin Methods for Parabolic Equations*; [Wheeler 1973](https://doi.org/10.1137/0710062), *A Priori L2 Error Estimates for Galerkin Approximations to Parabolic Partial Differential Equations*


### Continuous Piecewise Linear (`P₁`) Finite Elements on Interval Energy Spaces

`PaperLib.NumericalAnalysis.FiniteElement.IntervalEnergy.PiecewiseLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/IntervalEnergy/PiecewiseLinear.lean) · 58 public theorems · 10 definitions · 1,420 lines

For a real Hilbert space `H`, endpoints `a < b`, and a strict finite subdivision `P : IntervalSubdivision a b` (`hP : StrictMono P.pts`), this module develops the vector-valued continuous piecewise linear (`P₁`) finite element subspace `p1Submodule P hP` of `FiniteElement.IntervalEnergySpace H a b`, its nodal interpolation operator `p1Interp P hP`, its energy-orthogonal projection `(p1Submodule P hP).starProjection`, optimal `H²` interpolation and Aubin–Nitsche `L²` error estimates, and strong energy-norm convergence as `P.mesh → 0`.

**Main declarations**

- Nodal parametrization, basis & subspace: `evalNodesCLM`, `p1DerivLp`, `p1OfNodes`, `p1Submodule`, `p1NodesCLE`, `isClosed_p1Submodule`, `instCompleteSpace_p1Submodule`, `instHasOrthogonalProjection_p1Submodule`, `hatBasisEnergy`, `p1OfNodes_eq_sum_hatBasisEnergy`, `span_hatBasisEnergy_eq_p1Submodule`.
- Nodal `P₁` interpolant: `p1Interp`, `p1Interp_mem_p1Submodule`, `evalAtL_p1Interp_pts`, `evalLeftL_p1Interp`, `evalRightL_p1Interp`, `toContinuousMapL_p1Interp_apply`, `p1Interp_eq_self_of_mem`, `isIdempotentElem_p1Interp`, `norm_weakDerivL_p1Interp_le`, `norm_sub_p1Interp_eq`.
- `H²` interpolation & projection estimates: `norm_weakDerivL_sub_p1Interp_le`, `norm_sub_p1Interp_le`, `norm_sub_starProjection_p1Submodule_le`, `norm_toL2L_sub_p1Interp_le_div_sqrt_two`, `norm_toL2L_sub_p1Interp_le`.
- Aubin–Nitsche duality & `L²` projection estimate: `backwardVolterra`, `aubinNitscheDual`, `aubinNitscheDual_mem_intervalH2Submodule`, `secondWeakDeriv_aubinNitscheDual`, `norm_secondWeakDeriv_aubinNitscheDual`, `inner_aubinNitscheDual_left`, `norm_toL2L_sub_starProjection_p1Submodule_le`.
- Strong convergence as mesh size vanishes: `tendsto_sub_p1Interp`, `tendsto_sub_starProjection_p1Submodule`, `tendsto_sub_starProjection_p1Submodule_uniform`.
- Unit-interval witness: `unitQuadraticEnergyWitness`, `unitQuadraticEnergyWitness_mem_intervalH2Submodule`, `unitQuadraticEnergyWitness_notMem_p1Submodule_two`, `unitQuadraticEnergyWitness_p1_error_bounds`.

**Sources**: [Thomée 1997](https://doi.org/10.1007/978-3-662-03359-3), *Galerkin Finite Element Methods for Parabolic Problems*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Douglas & Dupont 1970](https://doi.org/10.1137/0707048), *Galerkin Methods for Parabolic Equations*; [Wheeler 1973](https://doi.org/10.1137/0710062), *A Priori L2 Error Estimates for Galerkin Approximations to Parabolic Partial Differential Equations*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*


### Global One-Dimensional `C¹` Cubic Hermite Finite Element Spaces

`PaperLib.NumericalAnalysis.FiniteElement.IntervalHermite.GlobalSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/IntervalHermite/GlobalSpace.lean) · 52 public theorems · 6 definitions · 1,379 lines

Global `C¹`-conforming cubic Hermite finite element spaces on an arbitrary strict interval subdivision `y : Fin (N + 2) → ℝ` of `[a, b]` (`Order.IsStrictIntervalSubdivision y a b`):

1. **Local-to-global DOF indexing** (`hermiteLocalToGlobal`): maps `(e, r) : Fin (N + 1) × Fin 4` to `2 * e + r : Fin (2 * N + 4)` (even indices for nodal values, odd indices for nodal slopes), identifying shared value and derivative DOFs across adjacent elements.
2. **Global `C¹` cubic Hermite basis & derivatives** (`globalCubicHermiteBasis`, `globalCubicHermiteBasisDeriv`): cellwise cubic Hermite shape restrictions, nodal value and slope Kronecker deltas at every vertex `y i`, value partition of unity, `C¹`-conformity on `[a, b]` and `(a, b)`, full `HasDerivAt` at all points of `(a, b)` including interior mesh vertices, `HasDerivWithinAt` on `[a, b]`, global complex expansion `globalCubicHermiteExpansion`, conforming submodule `cubicHermiteSubmodule`, canonical `ℂ`-basis `hermiteBasis` of dimension `2 * N + 4`, piecewise-cubic `C¹` characterization `mem_cubicHermiteSubmodule_iff_piecewise_poly`, and full `H²` Sobolev conformity via `TauCeti.IsInH1Interval`.
- Boundary derivative note: for raw `deriv (globalCubicHermiteBasis y k)`, the endpoint slope functions `k = 1` (at `a`) and `k = 2 * N + 3` (at `b`) are non-differentiable at the boundary because extending by `0` outside `[a, b]` has one-sided derivative `0` outside and `1` inside; using `derivWithin _ (Icc a b)` and `globalCubicHermiteBasisDeriv` avoids this boundary jump for all `k`, while raw `deriv` lies in `H¹(a, b; ℂ)` whenever `k.val ≠ 1` and `k.val ≠ 2 * N + 3`.

**Main declarations (namespace `FiniteElement`)**

- Indexing: `hermiteLocalToGlobal`, `hermiteLocalToGlobal_injective`, `hermiteLocalToGlobal_two_eq_succ_zero`, `hermiteLocalToGlobal_three_eq_succ_one`.
- Basis & regularity: `globalCubicHermiteBasis`, `globalCubicHermiteBasisDeriv`, `globalCubicHermiteBasis_eq_zero_of_notMem`, `globalCubicHermiteBasis_eq_cubicHermiteShape`, `globalCubicHermiteBasisDeriv_eq_cubicHermiteShapeDeriv`, `globalCubicHermiteBasis_eq_zero_of_ne_nodes`, `globalCubicHermiteBasis_knot`, `globalCubicHermiteBasisDeriv_knot`, `sum_even_globalCubicHermiteBasis`, `sum_even_globalCubicHermiteBasisDeriv`, `continuousOn_globalCubicHermiteBasis`, `continuousOn_globalCubicHermiteBasisDeriv`, `hasDerivAt_globalCubicHermiteBasis_of_mem_Ioo`, `deriv_globalCubicHermiteBasis_of_mem_Ioo`, `hasDerivWithinAt_globalCubicHermiteBasis_Icc`, `derivWithin_globalCubicHermiteBasis_Icc`, `deriv_deriv_globalCubicHermiteBasis_of_mem_Ioo`, `contDiffOn_globalCubicHermiteBasis_Icc`, `contDiffOn_globalCubicHermiteBasis_Ioo`.
- Global space & Sobolev `H²`: `globalCubicHermiteExpansion`, `cubicHermiteSubmodule`, `mem_cubicHermiteSubmodule_iff_exists_expansion`, `mem_cubicHermiteSubmodule_iff_piecewise_poly`, `linearIndependent_globalCubicHermiteBasis_complex`, `hermiteBasis`, `finrank_cubicHermiteSubmodule`, `isInH1Interval_globalCubicHermiteBasis`, `isInH1Interval_globalCubicHermiteBasisDeriv`, `isInH1Interval_derivWithin_globalCubicHermiteBasis`, `isInH1Interval_deriv_globalCubicHermiteBasis`, `not_isInH1Interval_deriv_globalCubicHermiteBasis_one`, `isInH1Interval_globalCubicHermiteExpansion`, `isInH1Interval_derivWithin_globalCubicHermiteExpansion`, `cubicHermiteSubmodule_le_h1IntervalSubmodule`.

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*


### Assembled Global Cubic Hermite Matrices and Euler–Bernoulli Beam Boundary Conditions

`PaperLib.NumericalAnalysis.FiniteElement.IntervalHermite.Matrices` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/IntervalHermite/Matrices.lean) · 32 public theorems · 3 definitions · 811 lines

Assembled global real mass, gradient stiffness, and Euler–Bernoulli bending matrices for the 1D `C¹` cubic Hermite finite element space on an arbitrary strict interval subdivision `y : Fin (N + 2) → ℝ`:

1. **Assembled global matrices** (`hermiteMassMatrix`, `hermiteStiffnessMatrix`, `hermiteBendingMatrix`): exact integral formulas, element-by-element assembly identities, symmetry, positive definiteness of `hermiteMassMatrix`, positive semidefiniteness and constant kernel of `hermiteStiffnessMatrix`, and positive semidefiniteness with exact two-dimensional global affine kernel (`v_{2i} = v_0 + v_1 (y_i - y_0)`, `v_{2i+1} = v_1`) of `hermiteBendingMatrix`.
2. **Euler–Bernoulli boundary-constrained submatrices**: general positivity criterion `posDef_hermiteBendingMatrix_submatrix`, positive definiteness for clamped–clamped (`posDef_hermiteBendingMatrix_clamped`), simply–supported (`posDef_hermiteBendingMatrix_simplySupported`), and cantilever (`posDef_hermiteBendingMatrix_cantilever`) boundary conditions, plus the singular Neumann-only (zero-slope) obstruction `not_posDef_hermiteBendingMatrix_neumann`.
3. **Unit-interval examples** on `[0, 1]`.

**Main definitions**

- `PaperLib.FiniteElement.hermiteMassMatrix`: assembled global `C¹` cubic Hermite mass matrix.
- `PaperLib.FiniteElement.hermiteStiffnessMatrix`: assembled global `C¹` cubic Hermite gradient stiffness matrix.
- `PaperLib.FiniteElement.hermiteBendingMatrix`: assembled global Euler–Bernoulli cubic Hermite bending matrix.

**Main results**

- Assembly and definiteness: `PaperLib.FiniteElement.hermiteMassMatrix_eq_sum_elem`, `PaperLib.FiniteElement.hermiteMassMatrix_apply_eq_integral`, `PaperLib.FiniteElement.hermiteMassMatrix_isSymm`, `PaperLib.FiniteElement.transpose_hermiteMassMatrix`, `PaperLib.FiniteElement.dotProduct_hermiteMassMatrix_mulVec_eq_sum_elem`, `PaperLib.FiniteElement.posDef_hermiteMassMatrix`, `PaperLib.FiniteElement.hermiteStiffnessMatrix_apply_eq_integral`, `PaperLib.FiniteElement.hermiteStiffnessMatrix_eq_sum_elem`, `PaperLib.FiniteElement.hermiteStiffnessMatrix_isSymm`, `PaperLib.FiniteElement.transpose_hermiteStiffnessMatrix`, `PaperLib.FiniteElement.dotProduct_hermiteStiffnessMatrix_mulVec_eq_sum_elem`, `PaperLib.FiniteElement.posSemidef_hermiteStiffnessMatrix`, `PaperLib.FiniteElement.dotProduct_hermiteStiffnessMatrix_mulVec_eq_zero_iff`, `PaperLib.FiniteElement.hermiteBendingMatrix_apply_eq_integral`, `PaperLib.FiniteElement.hermiteBendingMatrix_eq_sum_elem`, `PaperLib.FiniteElement.hermiteBendingMatrix_isSymm`, `PaperLib.FiniteElement.transpose_hermiteBendingMatrix`, `PaperLib.FiniteElement.dotProduct_hermiteBendingMatrix_mulVec_eq_sum_elem`, `PaperLib.FiniteElement.posSemidef_hermiteBendingMatrix`, `PaperLib.FiniteElement.dotProduct_hermiteBendingMatrix_mulVec_eq_zero_iff`.
- Beam boundary conditions: `PaperLib.FiniteElement.posDef_hermiteBendingMatrix_submatrix`, `PaperLib.FiniteElement.posDef_hermiteBendingMatrix_clamped`, `PaperLib.FiniteElement.posDef_hermiteBendingMatrix_simplySupported`, `PaperLib.FiniteElement.posDef_hermiteBendingMatrix_cantilever`, `PaperLib.FiniteElement.not_posDef_hermiteBendingMatrix_neumann`.
- Unit-interval examples: `PaperLib.FiniteElement.isStrictIntervalSubdivision_unitHermite`, `PaperLib.FiniteElement.hermiteBendingMatrix_unitInterval`, `PaperLib.FiniteElement.hermiteBendingMatrix_simplySupported_unitInterval`, `PaperLib.FiniteElement.hermiteBendingMatrix_cantilever_unitInterval`.

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*


### One-Dimensional Local Cubic Hermite Shape Functions on `[a, b]`

`PaperLib.NumericalAnalysis.FiniteElement.IntervalHermite.Shape` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/IntervalHermite/Shape.lean) · 88 public theorems · 6 definitions · 1,242 lines

Element-local 1D $C^1$ cubic Hermite finite element shape functions on an arbitrary interval `[a, b]`:

1. **Local cubic Hermite shape functions and derivatives** (`cubicHermiteShape`, `cubicHermiteShapeDeriv`, `cubicHermiteShapeSecondDeriv`): value and derivative Kronecker deltas at the endpoints `a` and `b`, partition of unity (`H₀ + H₂ = 1`, `H'₀ + H'₂ = 0`, `H''₀ + H''₂ = 0`), linear reproduction (`a H₀ + H₁ + b H₂ + H₃ = t`), `C^∞` regularity, pointwise `HasDerivAt`, and `@[simp] deriv` identities.
2. **Polynomial reproduction and linear independence**: exact reproduction of real and complex polynomials of degree `≤ 3` (`eval_eq_cubicHermiteShape`, `eval_complex_eq_cubicHermiteShape`), and linear independence over `ℝ` and `ℂ` (both on `ℝ` for `a ≠ b` and restricted to `[a, b]` for `a < b`).
3. **Element `4 × 4` mass, gradient stiffness, and Euler–Bernoulli bending matrices**: `elementHermiteMassMatrix`, `elementHermiteStiffnessMatrix`, and `elementHermiteBendingMatrix`, with symmetry, Hermitian property, quadratic-form integral identities, positive definiteness of the mass matrix (`a < b`), explicit `4 × 4` closed forms, positive semidefiniteness of the gradient stiffness and bending matrices (`a < b`), and exact affine kernel characterization `v ⬝ᵥ (elementHermiteBendingMatrix a b *ᵥ v) = 0 ↔ v 2 = v 0 + (b - a) * v 1 ∧ v 3 = v 1`.
4. **Non-vacuity and sharpness witnesses** on `[0, 1]`.

**Main declarations (namespace `FiniteElement`)**

- Shape & derivatives: `cubicHermiteShape`, `cubicHermiteShapeDeriv`, `cubicHermiteShapeSecondDeriv`, `cubicHermiteShape_left`, `cubicHermiteShape_right`, `cubicHermiteShapeDeriv_left`, `cubicHermiteShapeDeriv_right`, `cubicHermiteShape_zero_add_two`, `cubicHermiteShapeDeriv_zero_add_two`, `cubicHermiteShapeSecondDeriv_zero_add_two`, `linear_reproduction_cubicHermiteShape`, `contDiff_cubicHermiteShape`, `continuous_cubicHermiteShape`, `hasDerivAt_cubicHermiteShape`, `deriv_cubicHermiteShape`, `contDiff_cubicHermiteShapeDeriv`, `continuous_cubicHermiteShapeDeriv`, `hasDerivAt_cubicHermiteShapeDeriv`, `deriv_cubicHermiteShapeDeriv`, `deriv_deriv_cubicHermiteShape`, `contDiff_cubicHermiteShapeSecondDeriv`, `continuous_cubicHermiteShapeSecondDeriv`.
- Reproduction & independence: `eval_eq_cubicHermiteShape`, `eval_complex_eq_cubicHermiteShape`, `linearIndependent_cubicHermiteShape`, `linearIndependent_cubicHermiteShape_complex`, `linearIndependent_cubicHermiteShape_restrict`, `linearIndependent_cubicHermiteShape_complex_restrict`.
- Element matrices: `elementHermiteMassMatrix`, `elementHermiteMassMatrix_isSymm`, `elementHermiteMassMatrix_isHermitian`, `dotProduct_elementHermiteMassMatrix_mulVec`, `integral_sq_sum_cubicHermiteShape_eq_zero_iff`, `posDef_elementHermiteMassMatrix`, `elementHermiteMassMatrix_eq`, `elementHermiteStiffnessMatrix`, `elementHermiteStiffnessMatrix_isSymm`, `elementHermiteStiffnessMatrix_isHermitian`, `dotProduct_elementHermiteStiffnessMatrix_mulVec`, `elementHermiteStiffnessMatrix_eq`, `posSemidef_elementHermiteStiffnessMatrix`, `elementHermiteStiffnessMatrix_mulVec_const`, `dotProduct_elementHermiteStiffnessMatrix_mulVec_eq_zero_iff`, `elementHermiteBendingMatrix`, `elementHermiteBendingMatrix_isSymm`, `elementHermiteBendingMatrix_isHermitian`, `dotProduct_elementHermiteBendingMatrix_mulVec`, `elementHermiteBendingMatrix_eq`, `dotProduct_elementHermiteBendingMatrix_mulVec_eq`, `posSemidef_elementHermiteBendingMatrix`, `elementHermiteBendingMatrix_mulVec_affine`, `dotProduct_elementHermiteBendingMatrix_mulVec_eq_zero_iff`.
- Witnesses: `exists_elementHermite_unitInterval_witness`, `not_posDef_elementHermiteMassMatrix_degenerate`, `exists_cubicHermite_not_reproduce_quartic`.

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*


### Global One-Dimensional `P¹` and `P²` / `P²₀` Conforming Finite Element Spaces

`PaperLib.NumericalAnalysis.FiniteElement.IntervalLagrange.GlobalSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/IntervalLagrange/GlobalSpace.lean) · 120 public theorems · 21 definitions · 1,469 lines

Global conforming finite element bases, polynomial submodules, Sobolev `H¹` / `H₀¹` conformity, and element-assembled real mass and stiffness matrices on an arbitrary strict interval subdivision `y : Fin (N + 2) → ℝ` of `[a, b]` (`Order.IsStrictIntervalSubdivision y a b`) and arbitrary interior node family `c : Fin (N + 1) → ℝ` (`IsInteriorNodeFamily y c`). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations (`namespace PaperLib.FiniteElement`)**

- Nodes & cells: `IsInteriorNodeFamily`, `midpointNodes`, `elemCell`, `iUnion_elemCell`, `p1LocalToGlobal`, `quadLocalToGlobal`, `quadGlobalNode`, `quadInteriorNode`, `strictMono_quadGlobalNode`, `strictMono_quadInteriorNode`.
- Global `P¹` (using `FreeKnotSpline.hatBasis` directly): `hatBasis_eq_linearLagrangeShape`, `hasDerivAt_hatBasis_of_mem_Ioo`, `globalHatExpansion`, `p1Submodule`, `linearIndependent_hatBasis_complex`, `p1Basis`, `finrank_p1Submodule`, `mem_p1Submodule_iff_exists_expansion`, `mem_p1Submodule_iff_piecewise_poly`, `isInH1Interval_hatBasis`, `isInH1Interval_globalHatExpansion`, `p1Submodule_le_h1IntervalSubmodule`.
- Global `P²` / `P²₀`: `globalQuadBasis`, `globalQuadBasis_eq_quadLagrangeShape`, `globalQuadInteriorBasis`, `globalQuadInteriorExpansion`, `quadZeroPad`, `p2ZeroSubmodule`, `mem_p2ZeroSubmodule_iff_exists_expansion`, `mem_p2ZeroSubmodule_iff_piecewise_poly`, `p2ZeroSubmodule_eq_of_isInteriorNodeFamily`, `p2ZeroBasis`, `finrank_p2ZeroSubmodule`, `derivWithin_globalQuadBasis_left`, `derivWithin_derivWithin_globalQuadBasis_left`, `derivWithin_globalQuadBasis_right`, `derivWithin_derivWithin_globalQuadBasis_right`, `isInH1ZeroInterval_globalQuadInteriorBasis`, `isInH1ZeroInterval_globalQuadInteriorExpansion`, `p2ZeroSubmodule_le_h1ZeroIntervalSubmodule`.
- Matrices: `p1MassMatrix`, `posDef_p1MassMatrix`, `p1StiffnessMatrix`, `posSemidef_p1StiffnessMatrix`, `p1StiffnessMatrix_mulVec_one`, `p2ZeroMassMatrix`, `posDef_p2ZeroMassMatrix`, `p2ZeroStiffnessMatrix`, `posDef_p2ZeroStiffnessMatrix`.

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Courant 1943](https://doi.org/10.1090/s0002-9904-1943-07818-4), *Variational methods for the solution of problems of equilibrium and vibrations*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Wathen 1987](https://doi.org/10.1093/imanum/7.4.449), *Realistic Eigenvalue Bounds for the Galerkin Mass Matrix*


### One-Dimensional Local `P¹` and `P²` Lagrange Shape Functions on `[a, b]`

`PaperLib.NumericalAnalysis.FiniteElement.IntervalLagrange.Shape` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/IntervalLagrange/Shape.lean) · 123 public theorems · 11 definitions · 1,479 lines

Element-local 1D Lagrange finite element shape functions on an arbitrary interval `[a, b]`:

1. **Local `P¹` (2-node affine)** (`linearNodes`, `linearLagrangeShape`, `linearLagrangeShapeDeriv`): Kronecker delta at endpoints, partition of unity, `[0, 1]` bounds on `[a, b]`, `C^∞` regularity, derivatives summing to `0`, polynomial reproduction (`natDegree ≤ 1`) and linear independence over `ℝ` and `ℂ`, exact element integrals, positive-definite `elementP1MassMatrix`, and positive-semidefinite `elementP1StiffnessMatrix` (`![1, 1]` kernel).
2. **Local `P²` (3-node quadratic, arbitrary interior node `c`)** (`quadNodes`, `quadLagrangeShape`, `quadLagrangeShapeDeriv`, `quadLagrangeShapeSecondDeriv`): Kronecker delta at `(a, c, b)`, partition of unity, `C^∞` regularity, first and second derivatives summing to `0`, polynomial reproduction (`natDegree ≤ 2`) and linear independence over `ℝ` and `ℂ` (including restricted to `[a, b]`), strict `L²` faithfulness for any `a < c < b`, positive-definite `elementP2MassMatrix`, and positive-semidefinite `elementP2StiffnessMatrix` (`mulVec ![1, 1, 1] = 0`).
3. **Midpoint `c = (a + b) / 2` closed forms**: bubble `4 (t - a) (b - t) / (b - a)²`, derivatives, second derivative `-8 / (b - a)²`, exact `L²` and `H¹` bubble integrals `8 (b - a) / 15` and `16 / (3 (b - a))`, cross-integrals with `P¹` shape functions `(b - a) / 3` and `± 2 / 3`, and exact `3 × 3` midpoint element mass and stiffness matrices.
4. **Non-vacuity and sharpness witnesses** on `[0, 1]` (`c = 1 / 2` and `c = 1 / 3`).

**Main declarations (namespace `FiniteElement`)**

- `P¹`: `linearNodes`, `linearLagrangeShape`, `linearLagrangeShapeDeriv`, `linearLagrangeShape_linearNodes`, `sum_linearLagrangeShape`, `linearLagrangeShape_nonneg`, `linearLagrangeShape_le_one`, `contDiff_linearLagrangeShape`, `hasDerivAt_linearLagrangeShape`, `deriv_linearLagrangeShape`, `sum_linearLagrangeShapeDeriv`, `eval_eq_linearLagrangeShape`, `eval_complex_eq_linearLagrangeShape`, `linearIndependent_linearLagrangeShape`, `linearIndependent_linearLagrangeShape_complex`, `integral_linearLagrangeShape_mul`, `integral_linearLagrangeShapeDeriv_mul`, `elementP1MassMatrix`, `elementP1MassMatrix_eq`, `posDef_elementP1MassMatrix`, `elementP1StiffnessMatrix`, `elementP1StiffnessMatrix_eq`, `posSemidef_elementP1StiffnessMatrix`, `elementP1StiffnessMatrix_mulVec_one`, `elementP1StiffnessMatrix_mulVec_eq_zero_iff`.
- `P²`: `quadNodes`, `quadLagrangeShape`, `quadLagrangeShapeDeriv`, `quadLagrangeShapeSecondDeriv`, `quadLagrangeShape_quadNodes`, `sum_quadLagrangeShape`, `contDiff_quadLagrangeShape`, `hasDerivAt_quadLagrangeShape`, `deriv_quadLagrangeShape`, `sum_quadLagrangeShapeDeriv`, `hasDerivAt_quadLagrangeShapeDeriv`, `deriv_quadLagrangeShapeDeriv`, `deriv_deriv_quadLagrangeShape`, `sum_quadLagrangeShapeSecondDeriv`, `eval_eq_sum_quadLagrangeShape`, `eval_complex_eq_sum_quadLagrangeShape`, `linearIndependent_quadLagrangeShape`, `linearIndependent_quadLagrangeShape_complex`, `linearIndependent_quadLagrangeShape_restrict`, `linearIndependent_quadLagrangeShape_complex_restrict`, `integral_sq_sum_quadLagrangeShape_eq_zero_iff`, `integral_sq_sum_quadLagrangeShape_pos`, `elementP2MassMatrix`, `posDef_elementP2MassMatrix`, `elementP2StiffnessMatrix`, `posSemidef_elementP2StiffnessMatrix`, `elementP2StiffnessMatrix_mulVec_one`, `dotProduct_elementP2StiffnessMatrix_mulVec_eq_zero_iff`.
- Midpoint `c = (a + b) / 2`: `quadLagrangeShape_midpoint_one`, `quadLagrangeShapeDeriv_midpoint_one`, `quadLagrangeShapeSecondDeriv_midpoint_one`, `quadLagrangeShape_midpoint_one_nonneg`, `quadLagrangeShape_midpoint_one_le_one`, `integral_midpoint_bubble`, `integral_midpoint_bubble_sq`, `integral_midpoint_bubbleDeriv_sq`, `integral_linearLagrangeShape_mul_midpoint_bubble`, `integral_linearLagrangeShape_mul_midpoint_bubbleDeriv_zero`, `integral_linearLagrangeShape_mul_midpoint_bubbleDeriv_one`, `integral_linearLagrangeShape_mul_midpoint_bubbleDeriv`, `elementP2MassMatrix_midpoint_eq`, `elementP2StiffnessMatrix_midpoint_eq`.
- Witnesses: `exists_elementP1_unitInterval_witness`, `not_posDef_elementP1MassMatrix_degenerate`, `exists_elementP2_midpoint_witness`, `exists_elementP2_nonmidpoint_witness`, `exists_quadLagrangeShape_neg_on_unitInterval`, `exists_linearLagrange_not_reproduce_quadratic`, `exists_quadLagrange_not_reproduce_cubic`, `not_posDef_elementP2MassMatrix_degenerate`.

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*


### Global $P_1$ Nodal Lagrange Interpolation and Convex $H^2$ Dirichlet Coercivity

`PaperLib.NumericalAnalysis.FiniteElement.LagrangeInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/LagrangeInterpolation.lean) · 15 public theorems · 3 definitions · 1,352 lines

This module develops four interconnected finite-element and elliptic-regularity results on conforming shape-regular simplicial meshes in $\mathbb{R}^d$ ($1 \le d \le 3$), proved entirely under standard Lean axioms:

1. **Conforming $P_1$ Dirichlet subspace $V_h \subseteq H^1_0(\Omega)$**: `FiniteElement.scalarFEToW1p0` embeds conforming scalar Lagrange elements vanishing on all boundary facets injectively into `TauCeti.W1p0 volume ⟨Ω, hmesh.isOpen⟩ 2`. Its degree-1 image `FiniteElement.p1DirichletSubmodule` is finite-dimensional and complete, and is spanned by the interior Courant nodal hat functions `FiniteElement.p1DirichletNodalHat`, whose $L^2(\Omega)$ values are linearly independent.
2. **Global $P_1$ nodal Lagrange interpolation error estimates ($1 \le d \le 3$)**: For $W \in H^2(\Omega)$ admitting a continuous representative $w \in C(\overline{\Omega})$ with $w|_{\partial\Omega} = 0$, the global $P_1$ nodal interpolant $I_h w \in V_h$ satisfies $$\|W - I_h w\|_{L^2(\Omega)}^2 \le C h^4 |W|_{H^2(\Omega)}^2, \qquad \|\nabla W - \nabla(I_h w)\|_{L^2(\Omega)}^2 \le C h^2 |W|_{H^2(\Omega)}^2,$$ with $C = C(d, \sigma) > 0$ depending only on the dimension and shape-regularity constant (`FiniteElement.exists_p1_lagrangeInterp_error_bounds`).
3. **Continuous vanishing-boundary representative and convex $P_1$ interpolation ($d = 3$)**: On a convex conforming polyhedral domain $\Omega \subset \mathbb{R}^3$, every $W \in H^2(\Omega) \cap H^1_0(\Omega)$ admits a continuous representative on $\overline{\Omega}$ vanishing identically on $\partial\Omega$ (`FiniteElement.exists_continuousOn_closure_zero_frontier_of_wkp_two_convex`), yielding unconditional $P_1$ interpolation bounds in $H^1_0(\Omega)$ (`FiniteElement.exists_p1_lagrangeInterp_error_bounds_convex`).
4. **Global convex-domain $H^2$ Dirichlet coercivity in $\mathbb{R}^3$**: Every weak solution $u \in H^1_0(\Omega)$ of $-\Delta u = f \in L^2(\Omega)$ on a bounded open convex domain $\Omega \subset \mathbb{R}^3$ lifts to $W \in H^2(\Omega)$ with $|W|_{H^2(\Omega)}^2 \le c_3 \|f\|_{L^2(\Omega)}^2$ (`FiniteElement.exists_wkp_two_hessian_le_of_convex`).

**Public declarations** (extracted from source; the module docstring lists none)

`scalarFEToW1p0`, `coe_scalarFEToW1p0`, `value_scalarFEToW1p0_ae`, `gradient_scalarFEToW1p0_ae`, `scalarFEToW1p0_injective`, `p1DirichletSubmodule`, `p1DirichletSubmodule_def`, `mem_p1DirichletSubmodule_iff`, `p1DirichletNodalHat`, `p1DirichletNodalHat_def`, `p1DirichletNodalHat_mem`, `linearIndependent_value_p1DirichletNodalHat`, `span_p1DirichletNodalHat_eq`, `exists_p1_lagrangeInterp_error_bounds`, `exists_continuousOn_closure_zero_frontier_of_wkp_two_convex`, `exists_p1_lagrangeInterp_error_bounds_convex`, `exists_wkp_two_hessian_le_of_convex`, `refSimplex3_wkp_two_witness`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*


### High-Order $L^2$-Projection Error Estimates for Conforming Simplicial Spaces

`PaperLib.NumericalAnalysis.FiniteElement.LagrangeProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/LagrangeProjection.lean) · 11 public theorems · 3 definitions · 1,471 lines

Develops the Hilbert orthogonal projection API for `SimplicialTriangulation.lagrangeL2Proj`, a quantitative Bramble–Hilbert polynomial approximation estimate on bounded convex open domains `FiniteElement.exists_convex_poly_approx_smooth`, and optimal $O(h^{s+1})$ $L^2(\Omega)$ orthogonal projection error bounds on conforming simplicial Lagrange spaces under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`SimplicialTriangulation.lagrangeL2Proj_mem`, `SimplicialTriangulation.inner_sub_lagrangeL2Proj_eq_zero`, `SimplicialTriangulation.lagrangeL2Proj_of_mem`, `SimplicialTriangulation.lagrangeL2Proj_idem`, `SimplicialTriangulation.norm_lagrangeL2Proj_le`, `exists_convex_poly_approx_smooth`, `SimplicialTriangulation.exists_lagrangeL2Proj_error_le`, `SimplicialTriangulation.exists_lagrangeL2Proj_norm_error_le`, `exists_uniformIntervalTriangulation_lagrangeL2Proj_error_le`, `exists_uniformRectangleTriangulation_lagrangeL2Proj_error_le`, `exists_lagrangeL2Proj_error_witness`

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*


### Univariate High-Order Conforming Lagrange Finite Element Spaces

`PaperLib.NumericalAnalysis.FiniteElement.LagrangeSpace.Interval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/LagrangeSpace/Interval.lean) · 21 public theorems · 9 definitions · 513 lines

Flags: 1 formalization caveat

Develops the univariate $P_r$ $C^0$-conforming Lagrange finite element space on a partitioned closed interval $[a, b]$ under standard Lean axioms: equispaced reference nodes `FiniteElement.refEquispacedNode`, cardinal Lagrange basis polynomials `FiniteElement.refLagrangePoly` with Kronecker delta, degree bound, and partition of unity, partition mesh size `FiniteElement.intervalMeshSize`, conforming piecewise polynomial submodule `FiniteElement.intervalLagrangeSubmodule`, global nodes `FiniteElement.globalIntervalNode`, global cardinal basis `FiniteElement.intervalLagrangeBasisFun`, spanning and linear independence theorems, and the exact dimension identity `FiniteElement.finrank_intervalLagrangeSubmodule` ($\dim V_h^r = r N + 1$).

**Public declarations** (extracted from source; the module docstring lists none)

`refEquispacedNode`, `refEquispacedNode_def`, `refEquispacedNode_apply`, `refEquispacedNode_zero`, `refEquispacedNode_last`, `refEquispacedNode_strictMono`, `refEquispacedNode_injective`, `refEquispacedNode_mem_Icc`, `intervalMeshSize`, `intervalMeshSize_def`, `sub_le_intervalMeshSize`, `intervalMeshSize_pos`, `intervalLagrangeSubmodule`, `mem_intervalLagrangeSubmodule_iff`, `globalIntervalNode`, `globalIntervalNode_def`, `globalIntervalNode_apply`, `globalIntervalNode_strictMono`, `globalIntervalNode_injective`, `globalIntervalNode_mem_Icc`, `intervalLagrangeBasisFun`, `intervalLagrangeBasisFun_mem`, `intervalLagrangeBasisFun_node`, `linearIndependent_intervalLagrangeBasisFun`, `span_intervalLagrangeBasisFun`, `finrank_intervalLagrangeSubmodule`

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*


### Multidimensional Conforming Simplicial Lagrange Finite Element Spaces

`PaperLib.NumericalAnalysis.FiniteElement.LagrangeSpace.Simplicial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/LagrangeSpace/Simplicial.lean) · 46 public theorems · 18 definitions · 1,014 lines

Develops multidimensional $C^0$-conforming high-order Lagrange finite element spaces on conforming simplicial triangulations and their $L^2(\Omega)$-orthogonal projections under standard Lean axioms:

1. **Simplicial triangulations and barycentric geometry**: `FiniteElement.SimplicialTriangulation` with element diameters, mesh size `SimplicialTriangulation.meshSize`, quasi-uniform shape regularity `SimplicialTriangulation.IsQuasiUniformShapeRegular`, continuous affine barycentric coordinates `FiniteElement.simplexBaryCoord`, falling-factorial local Lagrange basis `FiniteElement.simplexLagrangeFun`, polynomial reproduction `FiniteElement.eq_sum_simplexLagrangeFun`, and inter-element face trace compatibility `FiniteElement.sum_simplexLagrangeFun_eq_of_mem_inter`.
2. **Global conforming space and $L^2(\Omega)$ projection**: `SimplicialTriangulation.lagrangeSubmodule`, global node finset `SimplicialTriangulation.lagrangeNodeFinset`, global nodal interpolant `SimplicialTriangulation.lagrangeNodalInterp`, global cardinal nodal basis `SimplicialTriangulation.lagrangeNodalBasis`, membership of constants and hypervolume monomials, canonical embedding `FiniteElement.continuousClosureToL2`, finite-dimensional closed subspace `SimplicialTriangulation.lagrangeL2Submodule`, and orthogonal projector `SimplicialTriangulation.lagrangeL2Proj`.

**Public declarations** (extracted from source; the module docstring lists none)

`totalDegreePolySubmodule_eq_polyFunSubmodule`, `SimplicialTriangulation`, `SimplicialTriangulation.elemDiam`, `SimplicialTriangulation.elemDiam_def`, `SimplicialTriangulation.elemDiam_apply`, `SimplicialTriangulation.meshSize`, `SimplicialTriangulation.meshSize_def`, `SimplicialTriangulation.le_meshSize`, `SimplicialTriangulation.meshSize_pos`, `SimplicialTriangulation.IsQuasiUniformShapeRegular`, `SimplicialTriangulation.isQuasiUniformShapeRegular_iff`, `simplexBaryCoord`, `simplexBaryCoord_points`, `sum_simplexBaryCoord`, `affineCombination_simplexBaryCoord`, `simplexBaryCoord_affineCombination`, `mem_closedInterior_iff_simplexBaryCoord_nonneg`, `isClosed_closedInterior_euclidean`, `mem_interior_closedInterior_iff_simplexBaryCoord_pos`, `principalBaryTuple`, `principalBaryTuple_castSucc`, `principalBaryTuple_last`, `sum_principalBaryTuple`, `simplexLagrangeFun`, `simplexLagrangeFun_def`, `simplexLagrangeFun_apply`, `simplexLagrangeFun_eq_eval_simplicialRefLagrange`, `simplexLagrangeFun_mem_totalDegreePolySubmodule`, `simplexLagrangeFun_principalNode`, `eq_sum_simplexLagrangeFun`, `sum_simplexLagrangeFun_eq_one`, `sum_simplexLagrangeFun_eq_of_mem_inter`, `SimplicialTriangulation.lagrangeSubmodule`, `SimplicialTriangulation.mem_lagrangeSubmodule_iff`, `SimplicialTriangulation.lagrangeNodeFinset`, `SimplicialTriangulation.mem_lagrangeNodeFinset_iff`, `SimplicialTriangulation.lagrangeNode_mem_closure`, `SimplicialTriangulation.lagrangeNodalInterp`, `SimplicialTriangulation.lagrangeNodalInterp_apply_of_mem`, `SimplicialTriangulation.lagrangeNodalInterp_mem` …

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*


### Concrete Quasi-Uniform Shape-Regular Hyperrectangle Triangulations

`PaperLib.NumericalAnalysis.FiniteElement.LagrangeSpace.Triangulations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/LagrangeSpace/Triangulations.lean) · 2 public theorems · 3 definitions · 519 lines

Constructs explicit families of conforming, quasi-uniform, shape-regular simplicial triangulations on bounded open hyperrectangles `FiniteElement.openBox a b` in one and two dimensions under standard Lean axioms:

1. **1D uniform subinterval triangulation**: `FiniteElement.uniformIntervalTriangulation` partitioning `(a 0, b 0)` into $N$ equal 1-simplices, together with exact mesh size $(b_0 - a_0) / N$ and quasi-uniform shape regularity (`1, 1, 1 / 2`) in `FiniteElement.isQuasiUniformShapeRegular_uniformIntervalTriangulation`.
2. **2D uniform rectangular triangulation**: `FiniteElement.uniformRectangleTriangulation` pushing forward the Kuhn triangulation of $(0, 1)^2$ via `FiniteElement.boxAffineMap a b`, together with quasi-uniform shape regularity independent of $N$ in `FiniteElement.isQuasiUniformShapeRegular_uniformRectangleTriangulation`.

**Public declarations** (extracted from source; the module docstring lists none)

`uniformIntervalTriangulation`, `isQuasiUniformShapeRegular_uniformIntervalTriangulation`, `uniformRectangleTriangulation`, `isQuasiUniformShapeRegular_uniformRectangleTriangulation`

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Courant 1943](https://doi.org/10.1090/s0002-9904-1943-07818-4), *Variational methods for the solution of problems of equilibrium and vibrations*


### Lumped-Mass Gershgorin Spectral Bounds and Explicit Diffusion CFL Stability

`PaperLib.NumericalAnalysis.FiniteElement.LumpedMassGershgorin.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/LumpedMassGershgorin/Basic.lean) · 70 public theorems · 10 definitions · 906 lines

Flags: 1 formalization caveat

Finite-dimensional matrix analysis for lumped-mass weighted inner products, inverse-weighted stiffness operators, Myers–Gershgorin generalized eigenvalue bounds, Rayleigh quadratic upper bounds, explicit forward-Euler CFL contractivity and supercritical blow-up, and discrete maximum principles for lumped-mass diffusion systems `M u' = -K u`.

**Main declarations**

- `Matrix.lumpedMassInner`, `Matrix.lumpedMassNorm`, `Matrix.abs_lumpedMassInner_le`, `Matrix.lumpedMassNorm_add_le`.
- `Matrix.lumpedInvStiffness`, `Matrix.lumpedMassInner_lumpedInvStiffness_mulVec`, `Matrix.mulVec_eq_smul_diagonal_iff`.
- `Matrix.lumpedGershgorinRowBound`, `Matrix.lumpedGershgorinMaxRate`, `Matrix.gershgorinSafeStep`, `Matrix.abs_le_lumpedGershgorinMaxRate_of_mulVec_eq_smul`, `Matrix.dotProduct_mulVec_le_lumpedGershgorinMaxRate_mul`.
- `Matrix.lumpedDiffusionEulerStep`, `Matrix.IsLumpedEulerContractive`, `Matrix.isLumpedEulerContractive_of_mul_lumpedGershgorinMaxRate_le_two`, `Matrix.isLumpedEulerContractive_of_le_two_mul_gershgorinSafeStep`, `Matrix.IsLumpedEulerContractive.lumpedMassNorm_iterate_le`, `Matrix.not_isLumpedEulerContractive_of_two_lt_mul`, `Matrix.tendsto_lumpedMassNorm_iterate_atTop_of_two_lt_mul`, `Matrix.inf'_le_lumpedDiffusionEulerStep`, `Matrix.lumpedDiffusionEulerStep_le_sup'`.
- `Matrix.twoNodeLaplacian`, `Matrix.posSemidef_twoNodeLaplacian`, `Matrix.gershgorinSafeStep_twoNodeLaplacian`, `Matrix.isLumpedEulerContractive_twoNodeLaplacian_one`, `Matrix.not_isLumpedEulerContractive_twoNodeLaplacian_two`.

**Sources**: [Varga 2004](https://doi.org/10.1007/978-3-642-17798-9), *Geršgorin and His Circles*; [Thomée 1997](https://doi.org/10.1007/978-3-662-03359-3), *Galerkin Finite Element Methods for Parabolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Myers 1978](https://doi.org/10.1115/1.3450485), *The Critical Time Step for Finite-Element Solutions to Two-Dimensional Heat-Conduction Transients*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Courant, Friedrichs & Lewy 1967](https://doi.org/10.1147/rd.112.0215), *On the Partial Difference Equations of Mathematical Physics*; [Cohen, Joly, Roberts & Tordjman 2001](https://doi.org/10.1137/s0036142997329554), *Higher Order Triangular Finite Elements with Mass Lumping for the Wave Equation*


### Concrete Finite Element Stencil CFL Bounds (`P_1` 1D and Anisotropic `Q_1` 2D)

`PaperLib.NumericalAnalysis.FiniteElement.LumpedMassGershgorin.StencilCFL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/LumpedMassGershgorin/StencilCFL.lean) · 48 public theorems · 6 definitions · 690 lines

Concrete Myers–Gershgorin safe time-step formulas, explicit forward-Euler CFL contractivity corollaries, and exact `O(h²)` mesh-spacing scaling laws for standard Lagrange finite element diffusion discretizations:

1. **1D `P_1` Dirichlet Poisson stencil**: exact interior and endpoint off-diagonal row sums for `Matrix.poissonP1Stiffness`, the uniform lumped mass `h = 1 / (m + 1)`, the exact safe step `c / (4 (m + 1)²)` for `m ≥ 3` (with sharp small-grid formulas `c / 8` and `c / 27` at `m = 1` and `m = 2`), and explicit forward-Euler contractivity for `0 ≤ τ ≤ 1 / (2 (m + 1)²)`.
2. **2D bilinear `Q_1` rectangular element matrices**: consistent element mass `q1ElemMass2D`, row-sum lumped mass `q1ElemLumpedMass2D`, and anisotropic stiffness `q1ElemStiffness2D` on `Fin 2 × Fin 2`, with symmetry, row-sum conservation, explicit sum-of-squares positive semidefiniteness, exact quadratic mesh-scaling (`h ↦ α h` scales safe steps by `α²`), and closed Myers–Gershgorin safe steps and CFL contractivity in both the strongly anisotropic square regime (`2 d_y ≤ d_x`, safe step `c h² / (4 d_x)`) and the isotropic square regime (`d_x = d_y = d`, safe step `3 c h² / (16 d)`).
3. **Assembled 9-point interior `Q_1` patch stencil**: the 4-element assembled interior nodal row `q1InteriorRow2D` on `Fin 3 × Fin 3` and its `ℓ₁` norm `q1InteriorRowL1Sum2D`, proving zero row sum, exact `ℓ₁` norms `4 d_x` (for `2 d_y ≤ d_x`) and `16 d / 3` (isotropic), and exact equality with the element-level Myers–Gershgorin safe steps.

**Main declarations**

- `Matrix.poissonP1LumpedMass`, `Matrix.offDiagRowSum_poissonTridiag`, `Matrix.offDiagRowSum_poissonP1Stiffness`, `Matrix.offDiagRowSum_poissonP1Stiffness_le`, `Matrix.gershgorinSafeStep_poissonP1Stiffness`, `Matrix.isLumpedEulerContractive_poissonP1Stiffness`.
- `Matrix.q1ElemMass2D`, `Matrix.q1ElemLumpedMass2D`, `Matrix.q1ElemStiffness2D`, `Matrix.sum_q1ElemMass2D_eq_lumpedMass`, `Matrix.isSymm_q1ElemMass2D`, `Matrix.isSymm_q1ElemStiffness2D`, `Matrix.sum_q1ElemStiffness2D_eq_zero`, `Matrix.dotProduct_mulVec_q1ElemStiffness2D`, `Matrix.posSemidef_q1ElemStiffness2D`, `Matrix.gershgorinSafeStep_q1Elem_quadratic_scaling`.
- `Matrix.diag_add_offDiagRowSum_q1ElemStiffness2D_of_two_mul_le`, `Matrix.gershgorinSafeStep_q1ElemStiffness2D_of_two_mul_le`, `Matrix.isLumpedEulerContractive_q1ElemStiffness2D_of_two_mul_le`, `Matrix.gershgorinSafeStep_q1ElemStiffness2D_iso`, `Matrix.isLumpedEulerContractive_q1ElemStiffness2D_iso`.
- `Matrix.q1InteriorRow2D`, `Matrix.q1InteriorRowL1Sum2D`, `Matrix.sum_q1InteriorRow2D_eq_zero`, `Matrix.q1InteriorRowL1Sum2D_of_two_mul_le`, `Matrix.q1InteriorGershgorinStep_of_two_mul_le`, `Matrix.q1InteriorRowL1Sum2D_iso`, `Matrix.q1InteriorGershgorinStep_iso`.

**Sources**: [Varga 2004](https://doi.org/10.1007/978-3-642-17798-9), *Geršgorin and His Circles*; [Thomée 1997](https://doi.org/10.1007/978-3-662-03359-3), *Galerkin Finite Element Methods for Parabolic Problems*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Myers 1978](https://doi.org/10.1115/1.3450485), *The Critical Time Step for Finite-Element Solutions to Two-Dimensional Heat-Conduction Transients*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Courant, Friedrichs & Lewy 1967](https://doi.org/10.1147/rd.112.0215), *On the Partial Difference Equations of Mathematical Physics*; [Wathen 1987](https://doi.org/10.1093/imanum/7.4.449), *Realistic Eigenvalue Bounds for the Galerkin Mass Matrix*


### Maximum-Angle Condition and Anisotropic Planar Lagrange $P_1$ Interpolation

`PaperLib.NumericalAnalysis.FiniteElement.MaximumAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MaximumAngle.lean) · 46 public theorems · 10 definitions · 1,478 lines

This module develops the Babuška–Aziz and Jamet maximum-angle condition and anisotropic $H^1$–$H^2$ Lagrange $P_1$ nodal interpolation error estimates on planar triangles under standard Lean axioms:

1. **Planar triangle interior angles and maximum angle**: `triangleInteriorAngle`, `maxTriangleAngle`, $0 < \alpha_i(K) < \pi$, $\sum_{i=0}^2 \alpha_i(K) = \pi$, $\pi / 3 \le \alpha_{\max}(K) < \pi$, and uniform lower bounds on $\sin \alpha_{\max}(K)$.
2. **Two-dimensional $H^2$ continuous representative up to vertices**: Morrey $C^0$ bound, continuous embedding `h2TriangleRepCLM`, canonical representative `h2TriangleRep`, uniqueness, global $C^\infty$ density in $H^2$, and nodal Lagrange $P_1$ interpolant `h2LagrangeP1Interp`.
3. **Babuška–Aziz maximum-angle $H^1$–$H^2$ interpolation error theorem**: anisotropic reference edge-average Poincaré bound, directional affine transport from a maximal-angle vertex, unit-frame reconstruction, and density passage governed solely by `maxAngleInterpConst α₀`.
4. **Needle-triangle uniformity and obtuse cap-triangle blow-up**: uniform $\alpha_{\max} = \pi/2$ bound on degenerating right needle triangles `thinTriangle2D`, contrasted with $O(\varepsilon^{-1/2})$ gradient error blow-up on obtuse cap triangles `capTriangle2D`.

**Public declarations** (extracted from source; the module docstring lists none)

`triangleInteriorAngle`, `triangleInteriorAngle_def`, `triangleInteriorAngle_pos`, `triangleInteriorAngle_lt_pi`, `sin_triangleInteriorAngle_pos`, `sum_triangleInteriorAngle`, `maxTriangleAngle`, `maxTriangleAngle_def`, `triangleInteriorAngle_le_maxTriangleAngle`, `exists_triangleInteriorAngle_eq_maxTriangleAngle`, `pi_div_three_le_maxTriangleAngle`, `maxTriangleAngle_pos`, `maxTriangleAngle_lt_pi`, `sin_maxTriangleAngle_pos`, `sin_pos_of_maxTriangleAngle_le`, `min_le_sin_maxTriangleAngle_of_le`, `exists_c0_sq_le_contDiffOn_triangle`, `h2TriangleRepCLM`, `h2TriangleRep`, `h2TriangleRep_def`, `h2TriangleRep_eq_zero_of_notMem`, `continuousOn_h2TriangleRep`, `h2TriangleRep_ae_eq`, `h2TriangleRep_eq_of_continuousOn`, `h2TriangleRep_zero`, `h2TriangleRep_add`, `h2TriangleRep_sub`, `h2TriangleRep_smul`, `tendsto_h2TriangleRep_apply`, `exists_contDiff_approx_wkp_triangle`, `h2LagrangeP1Interp`, `h2LagrangeP1Interp_def`, `h2LagrangeP1Interp_apply`, `h2LagrangeP1Interp_vertex`, `gradient_h2LagrangeP1Interp`, `maxAngleInterpConst`, `maxAngleInterpConst_def`, `maxAngleInterpConst_pos`, `setIntegral_norm_gradient_sub_lagrangeP1_sq_le_of_contDiff`, `setIntegral_norm_gradient_sub_h2LagrangeP1_sq_le` …

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Babuška & Aziz 1976](https://doi.org/10.1137/0713021), *On the Angle Condition in the Finite Element Method*; [Jamet 1976](https://doi.org/10.1051/m2an/197610r100431), *Estimations d'erreur pour des éléments finis droits presque dégénérés*


### Johnson Mass–Stiffness Conditioning, Weighted Mass, and Cubic Tensor Bounds

`PaperLib.NumericalAnalysis.FiniteElement.MeshConditioning.JohnsonBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MeshConditioning/JohnsonBounds.lean) · 23 public theorems · 10 definitions · 1,106 lines

Positive definiteness of the global simplicial Lagrange mass matrix, Johnson's two-sided mass and inverse stiffness-to-mass and nodal stiffness Rayleigh bounds under quasi-uniformity and Ciarlet shape-regularity, explicit Euclidean condition-number bounds for reaction–diffusion–stiffness systems `c₁ • M + c₂ • M_w + c₃ • K`, nodal `L^∞` and cubic finite element tensor bounds, and exact `P₁` mass-matrix invariants and condition number `4` on `{stdRefTriangle2D}`.

**Main declarations**

- `FiniteElement.johnsonMassLowerConst`, `FiniteElement.johnsonUpperConst`, `FiniteElement.posDef_meshMassMatrix`, `FiniteElement.posSemidef_meshStiffnessMatrix`, `FiniteElement.johnson_mass_bounds`, `FiniteElement.l2CondNumber_meshMassMatrix_le`, `FiniteElement.johnson_stiffness_le_mass`, `FiniteElement.johnson_stiffness_le_nodal`.
- `FiniteElement.posSemidef_meshWeightedMassMatrix`, `FiniteElement.weighted_mass_bounds`, `FiniteElement.posDef_reactionDiffusionMatrix`, `FiniteElement.l2CondNumber_reactionDiffusionMatrix_le`, `FiniteElement.refBasisSupSum`, `FiniteElement.abs_lagrangeExpansion_le`, `FiniteElement.cubicMassConst`, `FiniteElement.abs_dotProduct_mulVec_meshWeightedMassMatrix_lagrangeExpansion_le`.
- `FiniteElement.isConformingTriangulation2D_singleton`, `FiniteElement.setIntegral_refLagrangeBasis_one_mul`, `FiniteElement.meshMassMatrix_singleton_stdRefTriangle2D_one_apply`, `FiniteElement.l2CondNumber_meshMassMatrix_singleton_stdRefTriangle2D_one`.

**Sources**: Johnson 1987, *Numerical Solution of Partial Differential Equations by the Finite Element Method*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Fried 1972](https://doi.org/10.1016/0022-460x(72)90452-x), *Bounds on the extremal eigenvalues of the finite element stiffness and mass matrices and their spectral condition number*; [Wathen 1987](https://doi.org/10.1093/imanum/7.4.449), *Realistic Eigenvalue Bounds for the Galerkin Mass Matrix*; [Ern & Guermond 2006](https://doi.org/10.1051/m2an:2006006), *Evaluation of the condition number in linear systems arising in finite element approximations*; [Fried 1973](https://doi.org/10.1016/0020-7683(73)90013-9), *Bounds on the spectral and maximum norms of the finite element stiffness, flexibility and mass matrices*


### Global Simplicial Lagrange Bases and Finite Element Quadratic Forms on Planar Meshes

`PaperLib.NumericalAnalysis.FiniteElement.MeshConditioning.LagrangeBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MeshConditioning/LagrangeBasis.lean) · 57 public theorems · 13 definitions · 1,079 lines

Global degree-`r` conforming Lagrange finite element nodes, area-packing nodal valence bounds, cardinal basis functions, and global mass, stiffness, and weighted mass matrices with their integral quadratic-form identities on planar conforming triangulations over `TaylorHood.Vec2`.

**Main declarations**

- `FiniteElement.meshDomain`, `FiniteElement.meshCells`, `FiniteElement.lagrangeNodeFinset`, `FiniteElement.LagrangeNode`, `FiniteElement.localNode`, `FiniteElement.nodalValence`, `FiniteElement.nodalValence_pos`, `FiniteElement.volume_closedInterior_diff_interior`, `FiniteElement.abs_det_triChart_ge`, `FiniteElement.nodalValence_le`.
- `FiniteElement.refLagrangeBasis`, `FiniteElement.lagrangeBasis`, `FiniteElement.lagrangeExpansion`, `FiniteElement.refLagrangeBasis_one_eq`, `FiniteElement.lagrangeBasis_eq_sum_refLagrangeBasis`, `FiniteElement.lagrangeExpansion_eq_sum_refLagrangeBasis`, `FiniteElement.lagrangeBasis_node`, `FiniteElement.lagrangeExpansion_node`, `FiniteElement.lagrangeBasis_mem_lagrangeFESubmodule`, `FiniteElement.lagrangeExpansion_mem_lagrangeFESubmodule`, `FiniteElement.sum_lagrangeBasis`, `FiniteElement.lagrangeBasis_one_nonneg`.
- `FiniteElement.meshMassMatrix`, `FiniteElement.meshStiffnessMatrix`, `FiniteElement.meshWeightedMassMatrix`, `FiniteElement.setIntegral_eq_setIntegral_meshDomain`, `FiniteElement.setIntegral_meshDomain_eq_sum`, `FiniteElement.grad2D_lagrangeExpansion_of_mem_interior`, `FiniteElement.integrableOn_inner_grad2D_lagrangeBasis_mul`, `FiniteElement.dotProduct_mulVec_meshWeightedMassMatrix`, `FiniteElement.dotProduct_mulVec_meshMassMatrix`, `FiniteElement.dotProduct_mulVec_meshStiffnessMatrix`.

**Sources**: Johnson 1987, *Numerical Solution of Partial Differential Equations by the Finite Element Method*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Ern & Guermond 2006](https://doi.org/10.1051/m2an:2006006), *Evaluation of the condition number in linear systems arising in finite element approximations*; [Fried 1973](https://doi.org/10.1016/0020-7683(73)90013-9), *Bounds on the spectral and maximum norms of the finite element stiffness, flexibility and mass matrices*


### SPD Spectral Conditioning

`PaperLib.NumericalAnalysis.FiniteElement.MeshConditioning.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MeshConditioning/Spectral.lean) · 8 public theorems · 0 definitions · 333 lines

For real symmetric positive definite matrices on finite index types, this module connects the `L2Operator` condition number `Matrix.l2CondNumber` with the spectral condition number `Matrix.PosDef.spectralCond = λ_max(A) / λ_min(A)`, derives two-sided Rayleigh quotient bounds for `l2CondNumber` and for positively weighted sums `c₁ • M + c₂ • K` and `c₁ • M + c₂ • T + c₃ • K` of SPD and positive semidefinite matrices, and provides a `Fin 2` non-vacuity and strict separation witness.

**Main declarations**

- `Matrix.posDef_transpose_mul_self` and `Matrix.l2CondNumber_eq_sqrt_eigenvalues_transpose_mul_self`: `Aᵀ * A` is SPD for nonsingular `A`, and `A.l2CondNumber = √(λ_max(Aᵀ * A)) / √(λ_min(Aᵀ * A))`.
- `Matrix.PosDef.l2CondNumber_eq_spectralCond`: `A.l2CondNumber = hA.spectralCond` for real SPD matrices `A` on a nonempty finite index type.
- `Matrix.PosDef.l2CondNumber_le_of_rayleigh_bounds`: two-sided Rayleigh quotient upper bound `A.l2CondNumber ≤ hi / lo`.
- `Matrix.PosDef.spectralCond_add_posSemidef_le`: Rayleigh upper bound on the spectral condition number of `c₁ • M + c₂ • K` for `M` SPD and `K` positive semidefinite.
- `Matrix.PosDef.spectralCond_posSemidef_enclosure_le` and `Matrix.PosDef.spectralCond_weighted_add_posSemidef_le`: general and factored three-term Rayleigh upper bounds on the spectral condition number of `c₁ • M + c₂ • T + c₃ • K` for `M` SPD and `T`, `K` positive semidefinite.
- `Matrix.exists_posDef_add_posSemidef_cond_witness`: concrete `Fin 2` witness computing `l2CondNumber = spectralCond = 5` on `diagonal ![1, 5]` and strictly separating the actual condition number of `2 • M + 1 • K` from the additive Rayleigh bound.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Fried 1972](https://doi.org/10.1016/0022-460x(72)90452-x), *Bounds on the extremal eigenvalues of the finite element stiffness and mass matrices and their spectral condition number*; [Wathen 1987](https://doi.org/10.1093/imanum/7.4.449), *Realistic Eigenvalue Bounds for the Galerkin Mass Matrix*; [Ern & Guermond 2006](https://doi.org/10.1051/m2an:2006006), *Evaluation of the condition number in linear systems arising in finite element approximations*


### Planar Triangle Geometry, Reference Affine Charts, and Inscribed Circle Bounds

`PaperLib.NumericalAnalysis.FiniteElement.MeshConditioning.TriangleGeom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MeshConditioning/TriangleGeom.lean) · 46 public theorems · 6 definitions · 760 lines

Planar triangle geometry and Ciarlet shape-regularity bounds on `TaylorHood.Vec2 = EuclideanSpace ℝ (Fin 2)`: the canonical unit right reference triangle `stdRefTriangle2D`, the affine reference chart `triChart T` sending `stdRefTriangle2D` onto `T`, planar triangle perimeter (`triPerimeter`), bridges to canonical `BarycentricCalculus.Basic` edge lengths and `SimplicialTrace` inscribed-circle invariants (`simplexInradius`, `simplexIncenter`), shape-regularity determinant and inverse-Jacobian operator norm bounds, mesh-level quasi-uniformity and shape-regularity predicates (`IsQuasiUniformMesh2D`, `IsShapeRegularMesh2D`) over `ConformingMesh.Basic.simplexMeshDiam`, and concrete witnesses on `stdRefTriangle2D`.

**Main declarations**

- `stdRefTriangle2D`, `mem_stdRefTriangle2D_closedInterior_iff`, `mem_interior_stdRefTriangle2D_closedInterior_iff`, `isCompact_stdRefTriangle2D_closedInterior`, `measurableSet_stdRefTriangle2D_closedInterior`, `volume_real_stdRefTriangle2D_closedInterior`.
- `triChart`, `triChart_points`, `triChart_image_closedInterior`, `triChart_image_interior`.
- `triArea_eq_abs_triSignedArea2D`, `triArea_eq_volume_real`, `abs_det_triChart_linear`, `triPerimeter`, `triPerimeter_pos`, `edgeLength_le_diam_closedInterior`, `diam_closedInterior_eq_max_edgeLength`, `two_mul_diam_closedInterior_lt_triPerimeter`, `triPerimeter_le_three_mul_diam_closedInterior`, `two_mul_simplexInradius_eq`, `simplexIncenter_eq_sum_edgeLength_div_triPerimeter`.
- `two_mul_simplexInradius_mul_diam_le_abs_det`, `abs_det_le_diam_sq`, `opNorm_triChart_symm_le`, `IsQuasiUniformMesh2D`, `IsShapeRegularMesh2D`, `isShapeRegularMesh2D_iff_isShapeRegularSimplex`, `IsConformingMesh.isQuasiUniformMesh2D`, `IsConformingMesh.isShapeRegularMesh2D`.
- `triArea_stdRefTriangle2D`, `diam_closedInterior_stdRefTriangle2D`, `triPerimeter_stdRefTriangle2D`, `simplexInradius_stdRefTriangle2D`.

**Sources**: Johnson 1987, *Numerical Solution of Partial Differential Equations by the Finite Element Method*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*


### Uniform Diagonal-Split Triangulations on Axis-Aligned Planar Squares

`PaperLib.NumericalAnalysis.FiniteElement.MeshConditioning.UniformSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MeshConditioning/UniformSquare.lean) · 64 public theorems · 10 definitions · 637 lines

Constructs and analyzes the uniform `N × N` diagonal-split triangulation `uniformSquareMesh` on any axis-aligned planar square `(a₀, a₀ + L) × (a₁, a₁ + L)` (`0 < L`, `1 ≤ N`) in `TaylorHood.Vec2 = EuclideanSpace ℝ (Fin 2)` by transporting `TaylorHood.uniformTriMesh` along the affine scaling equivalence `squareScaleEquiv a hL : y ↦ a + L • y`. Establishes domain openness, closure, Lebesgue volume, boundary null measure, mesh cardinality `2 * N ^ 2`, exact planar conformity (`TaylorHood.IsConformingTriangulation2D`), closed-form triangle invariants (`triArea`, `triPerimeter`, `Metric.diam`, `simplexInradius`, and aspect ratio `√2 - 1`), exact mesh diameter `simplexMeshDiam = √2 * (L / N)`, `1`-quasi-uniformity, Ciarlet shape-regularity with constants `√2 - 1` and `(2 - √2) / 2`, specializations to `(0, 1)²` and `(-1, 1)²`, and opposite-corner triangle separation for `2 ≤ N` (with `N = 1` sharpness).

**Main declarations**

- `squareOpen`, `squareClosed`, `isOpen_squareOpen`, `isClosed_squareClosed`, `closure_squareOpen`, `volume_squareOpen`, `volume_squareClosed`, `volume_squareClosed_diff_squareOpen`.
- `squareScaleEquiv`, `squareScaleTri`, `squareLowerTri`, `squareUpperTri`, `uniformSquareMesh`, `uniformSquareMesh_nonempty`, `card_uniformSquareMesh`, `isConformingTriangulation2D_uniformSquareMesh`.
- `triArea_of_mem_uniformSquareMesh`, `triPerimeter_of_mem_uniformSquareMesh`, `diam_closedInterior_of_mem_uniformSquareMesh`, `simplexInradius_of_mem_uniformSquareMesh`, `two_mul_simplexInradius_div_diam_of_mem_uniformSquareMesh`.
- `simplexMeshDiam_uniformSquareMesh`, `isQuasiUniformMesh2D_uniformSquareMesh`, `isShapeRegularMesh2D_uniformSquareMesh`, `isShapeRegularMesh2D_uniformSquareMesh_half`, `uniformSquareMesh_zero_one`, `isQuasiUniformMesh2D_uniformTriMesh`, `isShapeRegularMesh2D_uniformTriMesh`, `isShapeRegularMesh2D_uniformTriMesh_half`.
- `symSquareOpen`, `symSquareClosed`, `uniformSymSquareMesh`, `simplexMeshDiam_uniformSymSquareMesh`, `isQuasiUniformMesh2D_uniformSymSquareMesh`, `isShapeRegularMesh2D_uniformSymSquareMesh`, `isShapeRegularMesh2D_uniformSymSquareMesh_half`, `corners_not_mem_common_closedInterior_uniformSquareMesh`, `corners_mem_common_closedInterior_uniformSquareMesh_one`.

**Sources**: Johnson 1987, *Numerical Solution of Partial Differential Equations by the Finite Element Method*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Ciarlet 1991](https://doi.org/10.1016/s1570-8659(05)80039-0), *Basic error estimates for elliptic problems*; [Courant 1943](https://doi.org/10.1090/s0002-9904-1943-07818-4), *Variational methods for the solution of problems of equilibrium and vibrations*


### Consistent Simplicial Mesh Orientations and Coordinate Lexicographical Ordering

`PaperLib.NumericalAnalysis.FiniteElement.MeshOrientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MeshOrientation.lean) · 102 public theorems · 24 definitions · 1,480 lines

Formalizes simplicial and tetrahedral vertex-ordering orientations, the unique affine equivalence mapping an oriented affinely independent tetrahedron onto the unit reference tetrahedron, global mesh orientation consistency across shared edges and faces, total-order orientations, strict coordinate lexicographical ordering on `EuclideanSpace ℝ (Fin 3)` with translation invariance, and concrete geometric positive and negative witnesses.

**Main declarations**

- `PaperLib.FiniteElement.SimplexOrientation`, `PaperLib.FiniteElement.TetraOrientation`, `PaperLib.FiniteElement.orientationTuple`, `PaperLib.FiniteElement.simplexOfOrientation`: vertex-ordering orientations of `(d + 1)`-vertex simplices and `4`-vertex tetrahedra.
- `PaperLib.FiniteElement.refSimplexVertex`, `PaperLib.FiniteElement.simplexRefAffineEquiv`, `PaperLib.FiniteElement.tetraRefAffineEquiv`, `PaperLib.FiniteElement.existsUnique_affineMap_tetraRef`: unit reference vertices and the unique affine equivalence onto the reference simplex/tetrahedron, bridged to `Affine.Simplex.refAffineEquiv`.
- `PaperLib.FiniteElement.tetraJacobianMatrix`, `PaperLib.FiniteElement.tetraJacobianDet`, `PaperLib.FiniteElement.tetraJacobianDet_eq_linearMap_det`: signed Jacobian matrix and determinant of an oriented tetrahedron in `EuclideanSpace ℝ (Fin 3)`.
- `PaperLib.FiniteElement.IsConsistentOrientation`, `PaperLib.FiniteElement.isConsistentOrientation_iff_two_clause`, `PaperLib.FiniteElement.isConsistentOrientation_iff_edge_or_face`, `PaperLib.FiniteElement.sharedLocalIndices`, `PaperLib.FiniteElement.sharedLocalEmb`, `PaperLib.FiniteElement.sharedInterfaceEquiv`, `PaperLib.FiniteElement.IsConsistentOrientation.sharedEdge_vertex_eq`, `PaperLib.FiniteElement.IsConsistentOrientation.sharedFace_vertex_eq`, `PaperLib.FiniteElement.IsConsistentOrientation.sharedInterfaceEquiv_eq_refl`: global mesh orientation consistency, equivalence with the two-clause shared-simplex condition, and identity interface matching on shared edges and faces.
- `PaperLib.FiniteElement.totalOrderOrientation`, `PaperLib.FiniteElement.totalOrderOrientation_isConsistent`, `PaperLib.FiniteElement.orientationTuple_totalOrderOrientation_eq_of_eq`, `PaperLib.FiniteElement.exists_reindex_after_vertex_deletion_flips_totalOrderOrientation`: global consistency from any linear vertex order, submesh stability, and vertex-deletion reindexing non-invariance witness.
- `PaperLib.FiniteElement.coordLexLt`, `PaperLib.FiniteElement.coordLexLe`, `PaperLib.FiniteElement.CoordLex3`, `PaperLib.FiniteElement.equivCoordLex3`, `PaperLib.FiniteElement.coordLexOrientation`, `PaperLib.FiniteElement.coordLexOrientation_isConsistent`, `PaperLib.FiniteElement.orientationTuple_coordLexOrientation_map_add_right`: coordinate lexicographical strict total order on `EuclideanSpace ℝ (Fin 3)`, consistent tetrahedral orientation, and strict translation invariance.
- `PaperLib.FiniteElement.mirrorPosTet`, `PaperLib.FiniteElement.mirrorNegTet`, `PaperLib.FiniteElement.mirrorTet_coordLexOrientation_consistent`, `PaperLib.FiniteElement.oppositeSignTet_coordLexOrientation_consistent`, `PaperLib.FiniteElement.mirrorTet_cyclic_not_consistent`: concrete shared-face mirror witnesses demonstrating global consistency with negative/opposite-sign Jacobian determinants and cyclic face-permutation inconsistency.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Kopriva 2009](https://doi.org/10.1007/978-90-481-2261-5), *Implementing Spectral Methods for Partial Differential Equations*; [Ciarlet & Raviart 1972](https://doi.org/10.1007/bf00252458), *General Lagrange and Hermite interpolation in Rn with applications to finite element methods*; [Patera 1984](https://doi.org/10.1016/0021-9991(84)90128-1), *A spectral element method for fluid dynamics: Laminar flow in a channel expansion*


### Planar Triangle Altitudes and Regular Midpoint Subdivision

`PaperLib.NumericalAnalysis.FiniteElement.MidpointRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MidpointRefinement.lean) · 82 public theorems · 4 definitions · 1,120 lines

This module develops metric altitude identities and regular four-triangle midpoint (red) refinement for nondegenerate planar triangles `T : Affine.Triangle ℝ (EuclideanSpace ℝ (Fin 2))`:

1. **Planar triangle altitudes and minimum altitude**: exact identity `T.height i = 2 * triArea T / edgeLength T i` connecting `Affine.Simplex.height` to unsigned Lebesgue area `triArea` and opposite edge length `edgeLength`, the altitude-foot displacement `T.altitudeFoot i - T.points i = T.height i • edgeOutwardNormal T i`, barycentric gradient norm `‖affineGrad (barycentricCoord T i)‖ = (T.height i)⁻¹`, and the minimum element altitude `minTriHeight T > 0`.
2. **Homothety scaling, corner subtriangles, medial triangle, and 4-child subdivision**: homothety transformation laws for signed/unsigned area, orientation, edge lengths, altitudes, and `minTriHeight`; the three vertex-centered homothetic corner subtriangles `cornerTriangle T i` connected to `midpoint` and `crFaceBarycenter`; identification of `T.medial` with the centroid-centered homothety of ratio `-1 / 2`; and the unified four-child family `midpointChild T : Fin 4 → Affine.Triangle ℝ (EuclideanSpace ℝ (Fin 2))`.
3. **Closed-simplex partition and Bochner integral conservation**: barycentric characterizations of `(cornerTriangle T i).closedSimplex` and `T.medial.closedSimplex`, exact union covering `⋃ s : Fin 4, (midpointChild T s).closedSimplex = T.closedSimplex`, pairwise disjointness of open subtriangles, pairwise Lebesgue `AEDisjoint`ness of closed subtriangles, and exact finite additivity of Bochner set integrals over the four midpoint children.
4. **Iterated `m`-level midpoint refinement and reference-triangle benchmarks**: recursive `m`-level subdivision `iterMidpointChild T m` with geometric scaling `4⁻ᵐ` for area and `2⁻ᵐ` for edge lengths and altitudes, `m`-level closed-simplex covering and integral conservation, and explicit evaluations on `refTriangle2D`.

**Main declarations**

- `FiniteElement.barycentricCoord_altitudeFoot_self`, `FiniteElement.altitudeFoot_sub_point_eq`, `FiniteElement.triHeight_eq_two_mul_triArea_div_edgeLength`, `FiniteElement.edgeLength_mul_triHeight`, `FiniteElement.triArea_eq_half_edgeLength_mul_triHeight`, `FiniteElement.norm_affineGrad_barycentricCoord_eq_inv_triHeight`, `FiniteElement.minTriHeight`, `FiniteElement.minTriHeight_pos`, `FiniteElement.minTriHeight_le_height`, `FiniteElement.le_minTriHeight_iff`, `FiniteElement.norm_affineGrad_barycentricCoord_le_inv_minTriHeight`.
- `FiniteElement.cornerTriangle`, `FiniteElement.cornerTriangle_points`, `FiniteElement.cornerTriangle_points_self`, `FiniteElement.cornerTriangle_points_of_ne`, `FiniteElement.triSignedArea_cornerTriangle`, `FiniteElement.triArea_cornerTriangle`, `FiniteElement.isPositivelyOriented_cornerTriangle_iff`, `FiniteElement.edgeLength_cornerTriangle`, `FiniteElement.triHeight_cornerTriangle`, `FiniteElement.minTriHeight_cornerTriangle`, `FiniteElement.medial_eq_map_homothety`, `FiniteElement.triSignedArea_medial`, `FiniteElement.triArea_medial`, `FiniteElement.isPositivelyOriented_medial_iff`, `FiniteElement.edgeLength_medial`, `FiniteElement.triHeight_medial`, `FiniteElement.minTriHeight_medial`, `FiniteElement.midpointChild`, `FiniteElement.sum_triArea_midpointChild`.
- `FiniteElement.barycentricCoord_cornerTriangle_self`, `FiniteElement.barycentricCoord_cornerTriangle_of_ne`, `FiniteElement.barycentricCoord_medial`, `FiniteElement.mem_cornerTriangle_closedSimplex_iff`, `FiniteElement.mem_medial_closedSimplex_iff`, `FiniteElement.midpointChild_closedSimplex_subset`, `FiniteElement.iUnion_midpointChild_closedSimplex`, `FiniteElement.pairwise_disjoint_midpointChild_openSimplex`, `FiniteElement.pairwise_aeDisjoint_midpointChild_closedSimplex`, `FiniteElement.sum_setIntegral_midpointChild_closedSimplex`.
- `FiniteElement.iterMidpointChild`, `FiniteElement.triArea_iterMidpointChild`, `FiniteElement.triHeight_iterMidpointChild`, `FiniteElement.minTriHeight_iterMidpointChild`, `FiniteElement.iUnion_iterMidpointChild_closedSimplex`, `FiniteElement.sum_setIntegral_iterMidpointChild_closedSimplex`, `FiniteElement.minTriHeight_refTriangle2D`, `FiniteElement.minTriHeight_iterMidpointChild_refTriangle2D`.

**Sources**: [Verfürth 2013](https://doi.org/10.1093/acprof:oso/9780199679423.001.0001), *A Posteriori Error Estimation Techniques for Finite Element Methods*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Bey 1995](https://doi.org/10.1007/bf02238487), *Tetrahedral grid refinement*; [Bey 2000](https://doi.org/10.1007/s002110050475), *Simplicial grid refinement: on Freudenthal's algorithm and the optimal number of congruence classes*


### 1D Mimetic Spectral Element Nodal and Edge Histopolant Bases

`PaperLib.NumericalAnalysis.FiniteElement.MimeticHistopolant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MimeticHistopolant/Basic.lean) · 30 public theorems · 5 definitions · 594 lines

Construction (under standard Lean axioms) of 1D mimetic spectral element nodal Lagrange polynomials $l_i$ and associated edge (histopolant) polynomials $e_i$ on any injective node set (and canonically on symmetric Gauss–Lobatto–Legendre nodes in $[-1, 1]$), together with the fundamental derivative, histopolation Kronecker-delta, partition-of-unity, linear-independence, and discrete-incidence identities underlying compatible mimetic finite elements.

**Main declarations**

- `FiniteElement.symmGLLNodes`, `FiniteElement.strictMono_symmGLLNodes`, `FiniteElement.injective_symmGLLNodes`, `FiniteElement.symmGLLNodes_zero`, `FiniteElement.symmGLLNodes_last`, `FiniteElement.symmGLLNodes_mem_Icc`: Gauss–Lobatto–Legendre nodes rescaled to $[-1, 1]$ from `Quadrature.gaussLobattoUnitNodes`.
- `FiniteElement.nodalPoly`, `FiniteElement.nodalPoly_eval`, `FiniteElement.nodalPoly_natDegree_le`, `FiniteElement.sum_nodalPoly`, `FiniteElement.nodalPoly_linearIndependent`, `FiniteElement.nodalPoly_reproduce`: Lagrange nodal polynomials on `Fin (p + 1) → ℝ`.
- `FiniteElement.edgePoly`, `FiniteElement.edgePoly_natDegree_le`, `FiniteElement.edgePoly_integral`, `FiniteElement.sum_edgePoly`, `FiniteElement.edgePoly_linearIndependent`, `FiniteElement.edgePoly_reproduce`, `FiniteElement.derivative_nodalPoly_eq_edgePoly`: mimetic edge (histopolant) polynomials $e_i = -\sum_{k=0}^i l_k'$, their exact subinterval histopolation $\int_{\xi_j}^{\xi_{j+1}} e_i = \delta_{ij}$, partition-of-unity weighted sum $\sum_{i=0}^{p-1} (\xi_{i+1} - \xi_i) e_i = 1$, and exact derivative–incidence identity $l_k' = e_{k-1} - e_k$.
- `FiniteElement.incidence1D`, `FiniteElement.derivative_nodal_expansion`: the $p \times (p + 1)$ 1D coboundary incidence matrix $E^{(1,0)}$ and exact discrete differentiation $\frac{d}{d\xi}\sum_j \alpha_j l_j = \sum_i (E^{(1,0)} \alpha)_i e_i$.
- `FiniteElement.symmGLLNodes_one_edgePoly`, `FiniteElement.edgePoly_integral_offdiag_witness`: explicit low-order ($p = 1, 2$) non-vacuity and orthogonality witnesses.

**Sources**: [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Gerritsma 2011](https://doi.org/10.1007/978-3-642-15337-2_17), *Edge functions for spectral element methods*; [Palha, Rebelo, Hiemstra et al. 2014](https://doi.org/10.1016/j.jcp.2013.08.005), *Physics-compatible discretization techniques on single and dual grids, with application to the Poisson equation of volume forms*; [Bochev & Hyman 2006](https://zbmath.org/1110.65103), *Principles of mimetic discretizations of differential operators*; [Kreeft & Gerritsma 2013](https://doi.org/10.1016/j.jcp.2012.10.043), *Mixed mimetic spectral element method for Stokes flow: A pointwise divergence-free solution*


### Tensor-Product 3D Mimetic Spectral Element De Rham Complex

`PaperLib.NumericalAnalysis.FiniteElement.MimeticHistopolant.DeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MimeticHistopolant/DeRham.lean) · 31 public theorems · 18 definitions · 631 lines

Algebraic discrete de Rham complex on a 3D tensor-product spectral element of anisotropic polynomial degrees $(p_x, p_y, p_z)$: discrete 0-form (nodal), 1-form (edge), 2-form (face), and 3-form (volume) coefficient spaces, topological coboundary incidence operators $\mathbf{E}^{(1,0)}$ (gradient), $\mathbf{E}^{(2,1)}$ (curl), and $\mathbf{E}^{(3,2)}$ (divergence), exact cochain complex identities $\mathbf{E}^{(2,1)} \mathbf{E}^{(1,0)} = 0$ and $\mathbf{E}^{(3,2)} \mathbf{E}^{(2,1)} = 0$, exactness of the tensor-product complex on a single reference brick (trivial cohomology $H^0 = \mathbb{R}$, $H^1 = 0$, $H^2 = 0$, $H^3 = 0$), horizontal–vertical $(2 + 1)$ block decompositions of $\mathbf{E}^{(1,0)}$, $\mathbf{E}^{(2,1)}$, and $\mathbf{E}^{(3,2)}$ (including exact vanishing of the $(\perp, \perp)$ curl block), and concrete non-vacuity separation witnesses.

**Main declarations**

- `FiniteElement.TensorNodeIdx`, `FiniteElement.TensorEdgeIdx`, `FiniteElement.TensorFaceIdx`, `FiniteElement.TensorCellIdx`: index types for 0-, 1-, 2-, and 3-form degrees of freedom on an anisotropic $(p_x, p_y, p_z)$ reference spectral element.
- `FiniteElement.tensorGrad`, `FiniteElement.tensorCurl`, `FiniteElement.tensorDiv`: discrete gradient, curl, and divergence incidence operators acting on tensor-product cochains.
- `FiniteElement.tensorGradHoriz`, `FiniteElement.tensorGradVert`, `FiniteElement.tensorGrad_eq_horiz_add_vert`, `FiniteElement.tensorCurlHorizHoriz`, `FiniteElement.tensorCurlHorizVert`, `FiniteElement.tensorCurlVertHoriz`, `FiniteElement.tensorCurl_eq_blocks`, `FiniteElement.tensorCurl_vert_snd_snd_eq_zero`, `FiniteElement.tensorDivHoriz`, `FiniteElement.tensorDivVert`, `FiniteElement.tensorDiv_eq_horiz_add_vert`: horizontal–vertical $(2 + 1)$ block decompositions of discrete gradient, curl, and divergence.
- `FiniteElement.tensorCurl_tensorGrad`, `FiniteElement.tensorDiv_tensorCurl`: exact discrete de Rham cochain identities $\nabla_h \times (\nabla_h \alpha) = 0$ and $\nabla_h \cdot (\nabla_h \times \beta) = 0$.
- `FiniteElement.tensorGrad_eq_zero_iff`, `FiniteElement.tensorDiv_surjective`, `FiniteElement.tensorCurl_exact`, `FiniteElement.tensorDiv_exact`: full discrete Poincaré exactness on the 3D tensor-product reference element for arbitrary anisotropic degrees $(p_x, p_y, p_z)$.
- `FiniteElement.exists_tensorCurl_ne_zero`, `FiniteElement.exists_tensorDiv_ne_zero`: nontrivial separation witnesses for discrete curl and divergence on `px = py = pz = 1`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Bochev & Hyman 2006](https://zbmath.org/1110.65103), *Principles of mimetic discretizations of differential operators*; [Palha, Rebelo, Hiemstra et al. 2014](https://doi.org/10.1016/j.jcp.2013.08.005), *Physics-compatible discretization techniques on single and dual grids, with application to the Poisson equation of volume forms*; [Kreeft & Gerritsma 2013](https://doi.org/10.1016/j.jcp.2012.10.043), *Mixed mimetic spectral element method for Stokes flow: A pointwise divergence-free solution*; [Arnold, Falk & Winther 2006](https://doi.org/10.1017/s0962492906210018), *Finite element exterior calculus, homological techniques, and applications*


### Algebraic Dual Polynomial Bases and 1D Mimetic Mass Matrices

`PaperLib.NumericalAnalysis.FiniteElement.MimeticHistopolant.DualBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MimeticHistopolant/DualBasis.lean) · 51 public theorems · 6 definitions · 775 lines

Construction (under standard Lean axioms) of $L^2([a, b])$ polynomial Gram (mass) matrices and algebraic dual polynomial bases $\widetilde{\Psi} = \Psi M^{-1}$ for finite linearly independent polynomial families in $\mathbb{R}[X]$, specialized on $[-1, 1]$ to the 1D mimetic spectral element nodal Lagrange basis $l_i$ and edge histopolant basis $e_i$, together with exact $L^2$ Kronecker-delta biorthogonality, dual mass-matrix inversion, span preservation, metric-free discrete derivative pairing, and explicit degree-$1$ Gauss–Lobatto–Legendre benchmark formulas.

**Main declarations**

- **General $L^2([a, b])$ polynomial mass matrices**: `FiniteElement.polyMassMatrix`, `FiniteElement.polyMassMatrix_def`, `FiniteElement.polyMassMatrix_apply`, `FiniteElement.isSymm_polyMassMatrix`, `FiniteElement.mulVec_polyMassMatrix_apply`, `FiniteElement.dotProduct_mulVec_polyMassMatrix`, `FiniteElement.posSemidef_polyMassMatrix`, `FiniteElement.posDef_polyMassMatrix`, `FiniteElement.isUnit_polyMassMatrix`, `FiniteElement.isUnit_det_polyMassMatrix`.
- **Algebraic dual polynomial family**: `FiniteElement.dualPoly`, `FiniteElement.dualPoly_def`, `FiniteElement.eval_dualPoly`, `FiniteElement.natDegree_dualPoly_le`, `FiniteElement.integral_mul_dualPoly`, `FiniteElement.integral_dualPoly_mul`, `FiniteElement.integral_expansion_mul_dualExpansion`, `FiniteElement.polyMassMatrix_dualPoly`, `FiniteElement.linearIndependent_dualPoly`, `FiniteElement.span_dualPoly_eq`.
- **1D mimetic nodal and edge dual bases on $[-1, 1]$**: `FiniteElement.nodalMass1D`, `FiniteElement.edgeMass1D`, `FiniteElement.dualEdgePoly`, `FiniteElement.dualNodalPoly`, `FiniteElement.isSymm_nodalMass1D`, `FiniteElement.isSymm_edgeMass1D`, `FiniteElement.posDef_nodalMass1D`, `FiniteElement.posDef_edgeMass1D`, `FiniteElement.isUnit_nodalMass1D`, `FiniteElement.isUnit_edgeMass1D`, `FiniteElement.integral_nodalPoly_mul_dualEdgePoly`, `FiniteElement.integral_dualEdgePoly_mul_nodalPoly`, `FiniteElement.integral_edgePoly_mul_dualNodalPoly`, `FiniteElement.integral_dualNodalPoly_mul_edgePoly`, `FiniteElement.integral_nodalExpansion_mul_dualEdgeExpansion`, `FiniteElement.integral_edgeExpansion_mul_dualNodalExpansion`, `FiniteElement.integral_derivative_nodalExpansion_mul_dualNodalExpansion`, `FiniteElement.polyMassMatrix_dualEdgePoly`, `FiniteElement.polyMassMatrix_dualNodalPoly`, `FiniteElement.linearIndependent_dualEdgePoly`, `FiniteElement.linearIndependent_dualNodalPoly`, `FiniteElement.span_dualEdgePoly_eq`, `FiniteElement.span_dualNodalPoly_eq`, `FiniteElement.natDegree_dualEdgePoly_le`, `FiniteElement.natDegree_dualNodalPoly_le`.
- **Degree-$1$ Gauss–Lobatto–Legendre benchmark formulas**: `FiniteElement.edgeMass1D_symmGLLNodes_one`, `FiniteElement.dualNodalPoly_symmGLLNodes_one`, `FiniteElement.nodalMass1D_symmGLLNodes_one`, `FiniteElement.dualEdgePoly_symmGLLNodes_one`.

**Sources**: [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Jain, Zhang, Palha & Gerritsma 2020](https://doi.org/10.1016/j.camwa.2020.09.022), *Construction and application of algebraic dual polynomial representations for finite element methods on quadrilateral and hexahedral meshes*; [Gerritsma 2011](https://doi.org/10.1007/978-3-642-15337-2_17), *Edge functions for spectral element methods*; [Palha, Rebelo, Hiemstra et al. 2014](https://doi.org/10.1016/j.jcp.2013.08.005), *Physics-compatible discretization techniques on single and dual grids, with application to the Poisson equation of volume forms*


### General-Degree Taylor–Hood Spaces, Cubic Triangle Bubbles, and the Mini Finite Element

`PaperLib.NumericalAnalysis.FiniteElement.MiniElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MiniElement.lean) · 61 public theorems · 9 definitions · 843 lines

Under standard Lean axioms, this module develops reusable finite element infrastructure on `Vec2 = EuclideanSpace ℝ (Fin 2)` extending `PaperLib.NumericalAnalysis.FiniteElement.TaylorHood` and `PaperLib.NumericalAnalysis.FiniteElement.SimplexLattice`:

- General-degree conforming Taylor–Hood `P_{k+1}`–`P_k` velocity and pressure submodules (`PaperLib.FiniteElement.TaylorHood.taylorHoodVelocitySubmoduleDeg`, `PaperLib.FiniteElement.TaylorHood.taylorHoodPressureSubmoduleDeg`), monotone in `k` and recovering `taylorHoodVelocitySubmodule` and `taylorHoodPressureSubmodule` at `k = 1`.
- Canonical barycentric coordinates (`PaperLib.FiniteElement.TaylorHood.triangleBaryCoord`) and the cubic interior bubble (`PaperLib.FiniteElement.TaylorHood.triangleBubble`) on any nondegenerate planar affine triangle `T : Affine.Triangle ℝ Vec2`, including polynomial membership, continuity, Kronecker vertex evaluation, convex-hull and interior characterizations, vanishing on all three edges and the topological frontier, nonnegativity on `T.closedInterior`, and barycenter value `1 / 27`.
- The local bubble-enriched Mini-element space `P_{1,b}(T) = P_1 ⊕ ℝ · b_T` (`PaperLib.FiniteElement.TaylorHood.miniLocalSubmodule`) of exact dimension `4`, the global conforming scalar and vector Mini-element spaces (`PaperLib.FiniteElement.TaylorHood.miniScalarFESubmodule`, `PaperLib.FiniteElement.TaylorHood.miniVelocitySubmodule`) sandwiched between `P_1` and `P_3`, and the globally continuous zero-extended local bubble (`PaperLib.FiniteElement.TaylorHood.localBubbleExt`) belonging to `miniScalarFESubmodule` on any conforming triangulation while lying outside `P_1` (strictly separating `P_1 < P_{1,b}`).

**Main definitions**

- `PaperLib.FiniteElement.TaylorHood.taylorHoodVelocitySubmoduleDeg`: degree-`(k + 1)` conforming Taylor–Hood velocity space.
- `PaperLib.FiniteElement.TaylorHood.taylorHoodPressureSubmoduleDeg`: degree-`k` conforming Taylor–Hood pressure space.
- `PaperLib.FiniteElement.TaylorHood.triangleBaryCoord`: canonical barycentric coordinates on a planar affine triangle `T`.
- `PaperLib.FiniteElement.TaylorHood.triangleBubble`: cubic interior triangle bubble `b_T`.
- `PaperLib.FiniteElement.TaylorHood.miniLocalSubmodule`: local bubble-enriched space `P_{1,b}(T)`.
- `PaperLib.FiniteElement.TaylorHood.meshCells`: closed triangle cell set induced by a finite triangular mesh.
- `PaperLib.FiniteElement.TaylorHood.miniScalarFESubmodule`: global conforming scalar Mini-element space `P_{1,b}(D, mesh)`.
- `PaperLib.FiniteElement.TaylorHood.miniVelocitySubmodule`: global conforming vector Mini-element velocity space `Vʰ_{1,b}(D, mesh)`.
- `PaperLib.FiniteElement.TaylorHood.localBubbleExt`: zero-extended globally continuous local cubic bubble.

**Main results**

- `PaperLib.FiniteElement.TaylorHood.taylorHoodVelocitySubmoduleDeg_mono`, `PaperLib.FiniteElement.TaylorHood.taylorHoodPressureSubmoduleDeg_mono`, `PaperLib.FiniteElement.TaylorHood.taylorHoodVelocitySubmoduleDeg_one_eq`, `PaperLib.FiniteElement.TaylorHood.taylorHoodPressureSubmoduleDeg_one_eq`: monotonicity and `k = 1` specialization of general-degree Taylor–Hood spaces.
- `PaperLib.FiniteElement.TaylorHood.triangleBaryCoord_mem_polyFunSubmodule`, `PaperLib.FiniteElement.TaylorHood.continuous_triangleBaryCoord`, `PaperLib.FiniteElement.TaylorHood.sum_triangleBaryCoord_eq_one`, `PaperLib.FiniteElement.TaylorHood.triangleBaryCoord_point`, `PaperLib.FiniteElement.TaylorHood.sum_triangleBaryCoord_smul_point`, `PaperLib.FiniteElement.TaylorHood.mem_closedInterior_iff_triangleBaryCoord_nonneg`, `PaperLib.FiniteElement.TaylorHood.mem_interior_closedInterior_iff_triangleBaryCoord_pos`, `PaperLib.FiniteElement.TaylorHood.triangleBaryCoord_eq_zero_of_mem_edge`, `PaperLib.FiniteElement.TaylorHood.exists_triangleBaryCoord_eq_zero_of_mem_frontier`: affine polynomial, partition-of-unity, and geometric characterizations of `triangleBaryCoord`.
- `PaperLib.FiniteElement.TaylorHood.triangleBubble_mem_polyFunSubmodule`, `PaperLib.FiniteElement.TaylorHood.continuous_triangleBubble`, `PaperLib.FiniteElement.TaylorHood.triangleBubble_point`, `PaperLib.FiniteElement.TaylorHood.triangleBubble_eq_zero_of_mem_edge`, `PaperLib.FiniteElement.TaylorHood.triangleBubble_eq_zero_of_mem_frontier`, `PaperLib.FiniteElement.TaylorHood.triangleBubble_nonneg_of_mem_closedInterior`, `PaperLib.FiniteElement.TaylorHood.triangleBubble_barycenter`: polynomial, vanishing, nonnegativity, and barycenter properties of the cubic triangle bubble.
- `PaperLib.FiniteElement.TaylorHood.polyFunSubmodule_one_le_miniLocalSubmodule`, `PaperLib.FiniteElement.TaylorHood.miniLocalSubmodule_le_polyFunSubmodule_three`, `PaperLib.FiniteElement.TaylorHood.mem_miniLocalSubmodule_iff`, `PaperLib.FiniteElement.TaylorHood.triangleBubble_notMem_polyFunSubmodule_one`, `PaperLib.FiniteElement.TaylorHood.finrank_miniLocalSubmodule`: local Mini-element sandwiching and exact dimension `4`.
- `PaperLib.FiniteElement.TaylorHood.lagrangeFESubmodule_one_le_miniScalarFESubmodule`, `PaperLib.FiniteElement.TaylorHood.miniScalarFESubmodule_le_lagrangeFESubmodule_three`, `PaperLib.FiniteElement.TaylorHood.continuous_localBubbleExt`, `PaperLib.FiniteElement.TaylorHood.localBubbleExt_mem_miniScalarFESubmodule`, `PaperLib.FiniteElement.TaylorHood.localBubbleExt_notMem_lagrangeFESubmodule_one`, `PaperLib.FiniteElement.TaylorHood.lagrangeFESubmodule_one_lt_miniScalarFESubmodule`: global conforming Mini-element embedding and strict enrichment over `P_1`.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; [Girault & Raviart 1986](https://doi.org/10.1007/978-3-642-61623-5), *Finite Element Methods for Navier-Stokes Equations*; [Arnold, Brezzi & Fortin 1984](https://doi.org/10.1007/bf02576171), *A stable finite element for the Stokes equations*; [Taylor & Hood 1973](https://doi.org/10.1016/0045-7930(73)90027-3), *A numerical solution of the Navier-Stokes equations using the finite element technique*; [Boffi 1997](https://doi.org/10.1137/s0036142994270193), *Three-Dimensional Finite Element Methods for the Stokes Problem*


### Preconditioned Minimal Residual Methods, Fortin Quasi-Optimality, and A Posteriori Error Control

`PaperLib.NumericalAnalysis.FiniteElement.MinimalResidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MinimalResidual.lean) · 80 public theorems · 15 definitions · 1,430 lines

Flags: 1 formalization caveat

Abstract Hilbert-space theory of preconditioned and exact minimal residual finite element discretizations for coupled operator equations `B_e u = (B u, γ₀ u) = (f, u₀)` and the homogeneous `γ₀ = 0` specialization: SPD Riesz preconditioners, Schur complement / mixed saddle-point four-way `List.TFAE` equivalence and Lax–Milgram well-posedness, Kato–Szyld projection bound and Fortin quasi-best approximation, two-sided a posteriori error control with data oscillation, and concrete `[Nontrivial]` witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsRieszPreconditioner`, `IsRieszPreconditioner.cauchy_schwarz_sq`, `rieszDualNorm`, `IsRieszPreconditioner.mul_norm_le_rieszDualNorm`, `IsRieszPreconditioner.rieszDualNorm_le_mul_norm`, `IsRieszPreconditioner.rieszDualNorm_add_le`, `IsRieszPreconditioner.congr`, `realInnerForm`, `isRieszPreconditioner_toDual_symm`, `rieszDualNorm_toDual_symm`, `IsRieszPreconditioner.norm_apply_le`, `IsRieszPreconditioner.toEquiv`, `IsRieszPreconditioner.toEquiv_apply`, `IsRieszPreconditioner.apply_toEquiv_symm`, `IsRieszPreconditioner.toEquiv_symm_apply_self`, `IsRieszPreconditioner.toEquiv_symm_symm`, `IsRieszPreconditioner.norm_toEquiv_symm_apply_le`, `IsRieszPreconditioner.toEquiv_symm_apply_self_bounds`, `toEquiv_symm_toDual_symm`, `schurOp`, `schurRhs`, `minResFunctional`, `schurOp_symm`, `isCoercive_schurOp_of_bound`, `minResFunctional_toDual_symm`, `minResFunctional_expand`, `minResFunctional_pythagoras`, `tfae_minRes`, `tfae_minRes_exact`, `tfae_minRes_subspace`, `minResSolution`, `schurOp_minResSolution`, `minResMultiplier`, `existsUnique_schurOp_eq`, `existsUnique_minResFunctional_minimizer`, `existsUnique_minResSaddlePoint`, `norm_sub_apply_le_of_idempotent`, `norm_le_mul_bilinearComp_of_fortin`, `schurOp_coercive_bound_of_fortin`, `isCoercive_schurOp_of_fortin` …

**Sources**: [Bochev & Gunzburger 2009](https://doi.org/10.1007/b13382), *Least-Squares Finite Element Methods*; Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Demkowicz & Gopalakrishnan 2010](https://doi.org/10.1016/j.cma.2010.01.003), *A class of discontinuous Petrov–Galerkin methods. Part I: The transport equation*; [Demkowicz & Gopalakrishnan 2010](https://doi.org/10.1002/num.20640), *A class of discontinuous Petrov–Galerkin methods. II. Optimal test functions*; [Cohen, Dahmen & Welper 2012](https://doi.org/10.1051/m2an/2012003), *Adaptivity and variational stabilization for convection-diffusion equations*; [Fortin 1977](https://doi.org/10.1051/m2an/1977110403411), *An analysis of the convergence of mixed finite element methods*; [Kato 1960](https://doi.org/10.1007/bf01386205), *Estimation of Iterated Matrices, with application to the von Neumann condition*; [Szyld 2006](https://doi.org/10.1007/s11075-006-9046-2), *The many proofs of an identity on the norm of oblique projections*


### Spatial Realizations and Bochner $L^2$ Bridge for Cartesian $\mathrm{RT}_0$–$\mathbb{P}_0$

`PaperLib.NumericalAnalysis.FiniteElement.MixedCEM.CartesianIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MixedCEM/CartesianIntegral.lean) · 39 public theorems · 4 definitions · 855 lines

Constructs the spatial embeddings `P0Space.toFun` ($Q_h \to L^2(\Omega)$) and `RT0Space.toField` ($V_h \to H(\mathrm{div}; \Omega)$) on two-level nested 2D rectangular partitions (`NestedGrid2D`), establishes almost-everywhere decomposition of the open domain $\Omega$ into pairwise disjoint open fine cells together with exact planar Lebesgue measure formulas, and proves that the discrete algebraic forms `darcyFormOn`, `l2FluxFormOn`, `l2PressureFormOn`, `bFormOn`, and `sFormOn` equal the exact two-dimensional Lebesgue–Bochner set integrals of their spatial realizations over both arbitrary cell unions and the full domain $\Omega$. All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteElement.MixedCEM.P0Space.toFun`, `FiniteElement.MixedCEM.RT0Space.toField`: spatial piecewise-constant and piecewise-affine Raviart–Thomas realizations on $\mathbb{R}^2$.
- `FiniteElement.MixedCEM.RT0Space.norm_sq_toField_le_of_mem_fineCellSet`: cellwise convex combination bound on the Euclidean norm squared of `RT0Space.toField`.
- `FiniteElement.MixedCEM.NestedGrid2D.domain_ae_eq_iUnion_fineCellSet`, `FiniteElement.MixedCEM.NestedGrid2D.volume_real_fineCellSet`, `FiniteElement.MixedCEM.NestedGrid2D.volume_real_biUnion_fineCellSet`, `FiniteElement.MixedCEM.NestedGrid2D.volume_real_domain`: almost-everywhere cell partition of $\Omega$ and exact planar Lebesgue measure identities.
- `FiniteElement.MixedCEM.darcyFormOn_subset_eq_setIntegral`, `FiniteElement.MixedCEM.l2FluxFormOn_subset_eq_setIntegral`, `FiniteElement.MixedCEM.l2PressureFormOn_subset_eq_setIntegral`, `FiniteElement.MixedCEM.bFormOn_subset_eq_setIntegral`, `FiniteElement.MixedCEM.sFormOn_subset_eq_setIntegral`: exact Bochner set-integral identities over arbitrary unions of open fine cells.
- `FiniteElement.MixedCEM.darcyFormOn_eq_setIntegral`, `FiniteElement.MixedCEM.l2FluxFormOn_eq_setIntegral`, `FiniteElement.MixedCEM.l2PressureFormOn_eq_setIntegral`, `FiniteElement.MixedCEM.bFormOn_eq_setIntegral`, `FiniteElement.MixedCEM.sFormOn_eq_setIntegral`: exact Bochner $L^2(\Omega)$ set-integral representations on `G.fullCells`.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; [Girault & Raviart 1986](https://doi.org/10.1007/978-3-642-61623-5), *Finite Element Methods for Navier-Stokes Equations*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1007/s10596-018-9719-7), *Constraint energy minimizing generalized multiscale finite element method in the mixed formulation*; [Weiser & Wheeler 1988](https://doi.org/10.1137/0725025), *On Convergence of Block-Centered Finite Differences for Elliptic Problems*


### Discrete Cartesian $\mathrm{RT}_0$–$\mathbb{P}_0$ Spaces, Weighted Forms, and Trace Bounds

`PaperLib.NumericalAnalysis.FiniteElement.MixedCEM.CartesianRT0` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MixedCEM/CartesianRT0.lean) · 150 public theorems · 19 definitions · 1,292 lines

Develops lowest-order rectangular Raviart–Thomas normal-flux spaces (`RT0Space`), cellwise piecewise-constant pressure spaces (`P0Space`), exact discrete divergence (`RT0Space.divOp`), patch zero-flux bubble submodules (`patchBubbleSubmodule`, `globalNoFlowSubmodule`), weighted Darcy and spectral bilinear forms (`l2FluxFormOn`, `darcyFormOn`, `bFormOn`, `l2PressureFormOn`, `sFormOn`) with bilinearity and Cauchy–Schwarz inequalities, sharp two-sided $\mathrm{RT}_0$ trace and cell-midpoint bounds, discrete inverse trace inequalities, discrete Gauss–Green orthogonality against constants, and strict Darcy coercivity on bubble spaces. All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteElement.MixedCEM.RT0Space`, `RT0Space.cellMidFlux1`, `RT0Space.cellMidFlux2`, `FiniteElement.MixedCEM.P0Space`, `RT0Space.divOp`.
- `FiniteElement.MixedCEM.patchBubbleSubmodule`, `FiniteElement.MixedCEM.globalNoFlowSubmodule`.
- `FiniteElement.MixedCEM.cellFluxInner`, `FiniteElement.MixedCEM.l2FluxFormOn`, `FiniteElement.MixedCEM.darcyFormOn`, `FiniteElement.MixedCEM.bFormOn`, `FiniteElement.MixedCEM.l2PressureFormOn`, `FiniteElement.MixedCEM.sFormOn`, and induced norms.
- `FiniteElement.MixedCEM.abs_darcyFormOn_le_mul_darcyNormOn`, `FiniteElement.MixedCEM.darcyNormOn_add_le`, `FiniteElement.MixedCEM.abs_l2PressureFormOn_le`, `FiniteElement.MixedCEM.abs_sFormOn_le`.
- `FiniteElement.MixedCEM.cellFluxInner_le_half_area_mul_edgeFluxSq`, `FiniteElement.MixedCEM.area_mul_cellMidFluxSq_le_cellFluxInner`, `FiniteElement.MixedCEM.cellEdgeFluxSq_le_six_div_width_mul_cellFluxInner`.
- `FiniteElement.MixedCEM.bFormOn_const_eq_zero_of_mem_patchBubble`, `FiniteElement.MixedCEM.darcyNormSqOn_pos_of_mem_patchBubble`.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Raviart & Thomas 1977](https://doi.org/10.1007/bfb0064470), *A mixed finite element method for 2nd order elliptic problems*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1007/s10596-018-9719-7), *Constraint energy minimizing generalized multiscale finite element method in the mixed formulation*; [Weiser & Wheeler 1988](https://doi.org/10.1137/0725025), *On Convergence of Block-Centered Finite Differences for Elliptic Problems*; [Arbogast, Wheeler & Yotov 1997](https://doi.org/10.1137/s0036142994262585), *Mixed Finite Elements for Elliptic Problems with Tensor Coefficients as Cell-Centered Finite Differences*


### Two-Level Nested 2D Cartesian Grids and Oversampled Coarse Patches

`PaperLib.NumericalAnalysis.FiniteElement.MixedCEM.NestedGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MixedCEM/NestedGrid.lean) · 97 public theorems · 32 definitions · 809 lines

Develops two-level nested 2D rectangular partitions (`FiniteElement.MixedCEM.NestedGrid2D`) in which an $N_1 \times N_2$ coarse grid is refined blockwise into $m_1 \times m_2$ fine subcells of arbitrary strictly positive widths, together with grid-aligned rectangular fine-cell sub-patches (`FineSubRect`), coarse blocks (`coarseRect`), and $\ell$-layer oversampled coarse patches (`patchRect`). All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteElement.MixedCEM.NestedGrid2D`, `NestedGrid2D.toFineCartesianGrid`, `NestedGrid2D.toCoarseCartesianGrid`: two-scale 2D Cartesian grid specification and canonical realizations as `PaperLib.NumericalAnalysis.TPFA.CartesianGrid 2`.
- `FiniteElement.MixedCEM.NestedGrid2D.coarseNode1_eq_fineNode1`, `FiniteElement.MixedCEM.NestedGrid2D.coarseNode2_eq_fineNode2`: exact node nestedness of the coarse partition inside the fine partition.
- `FiniteElement.MixedCEM.NestedGrid2D.coarseMeshSize`, `NestedGrid2D.coarseMinWidth`, `NestedGrid2D.fineMeshSize`, `NestedGrid2D.fineMinWidth`: mesh-width extrema and bounds.
- `FiniteElement.MixedCEM.FineSubRect`, `NestedGrid2D.fullRect`, `NestedGrid2D.coarseRect`, `NestedGrid2D.patchRect`: rectangular cell patches, coarse blocks, and $\ell$-layer oversampled patches with monotonicity and partition properties.

**Sources**: Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1007/s10596-018-9719-7), *Constraint energy minimizing generalized multiscale finite element method in the mixed formulation*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1016/j.cma.2018.04.010), *Constraint Energy Minimizing Generalized Multiscale Finite Element Method*; [Efendiev, Galvis & Hou 2013](https://doi.org/10.1016/j.jcp.2013.04.045), *Generalized multiscale finite element methods (GMsFEM)*


### Oversampled Constrained Energy Minimizing Mixed Basis and Global Coincidence

`PaperLib.NumericalAnalysis.FiniteElement.MixedCEM.OversampledBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MixedCEM/OversampledBasis.lean) · 67 public theorems · 20 definitions · 1,449 lines

Develops coarse-aligned rectangular sub-patches (`IsCoarseAligned`), the divergence-constrained graph norm (`graphNormSqOn`, `graphNormOn`), the auxiliary-orthogonal velocity kernel (`divOrthSubmodule`), the saddle-point constrained energy minimizing (CEM) multiscale basis operators on arbitrary coarse-aligned patches (`cemBasisMap`, `cemBasisVel`, `cemBasisPress`), the global and oversampled CEM velocity spaces (`globalCemSubmodule`, `oversampledCemSubmodule`), the global weighted-projected source identity (`sProjSource`, `IsMixedCemGalerkinSol`), contrast-free a priori velocity error bounds via the spectral Fortin lifting, and the Céa best-approximation and Pythagorean orthogonality theorems. All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteElement.MixedCEM.IsCoarseAligned`, `FiniteElement.MixedCEM.graphNormSqOn`, `FiniteElement.MixedCEM.graphNormOn`, `FiniteElement.MixedCEM.divOrthSubmodule`: coarse-aligned sub-rectangles, constrained graph norm, and auxiliary-orthogonal velocity kernel.
- `FiniteElement.MixedCEM.cemBasisMap`, `FiniteElement.MixedCEM.cemBasisVel`, `FiniteElement.MixedCEM.cemBasisPress`, `FiniteElement.MixedCEM.globalCemBasisVel`, `FiniteElement.MixedCEM.localCemBasisVel`, `FiniteElement.MixedCEM.globalCemSubmodule`, `FiniteElement.MixedCEM.oversampledCemSubmodule`: CEM basis saddle-point well-posedness, energy stability, and oversampled/global basis spaces.
- `FiniteElement.MixedCEM.sProjSource`, `FiniteElement.MixedCEM.IsMixedCemGalerkinSol`, `FiniteElement.MixedCEM.exists_unique_globalCemGalerkinSol`, `FiniteElement.MixedCEM.darcyNormOn_sub_globalCem_le`, `FiniteElement.MixedCEM.darcyNormOn_sub_globalCem_auxWeight_le`, `FiniteElement.MixedCEM.darcyNormOn_sub_globalCem_auxWeight_le_l2`: global CEM Galerkin coincidence and contrast-free global error bounds.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1007/s10596-018-9719-7), *Constraint energy minimizing generalized multiscale finite element method in the mixed formulation*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1016/j.cma.2018.04.010), *Constraint Energy Minimizing Generalized Multiscale Finite Element Method*; [Målqvist & Peterseim 2014](https://doi.org/10.1090/s0025-5718-2014-02868-8), *Localization of elliptic multiscale problems*


### Oversampled Mixed CEM Inf-Sup Stability, Well-Posedness, and Contrast-Free Convergence

`PaperLib.NumericalAnalysis.FiniteElement.MixedCEM.OversampledConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MixedCEM/OversampledConvergence.lean) · 16 public theorems · 6 definitions · 1,168 lines

Establishes the discrete inf-sup stability, saddle-point well-posedness, and contrast-free a priori Darcy velocity convergence rate $O(H \Lambda^{-1/2})$ for the $\ell$-layer oversampled mixed CEM method whenever $\ell \ge \ell_0(\kappa_{\max}/\kappa_{\min}, \Lambda, G)$, together with full-oversampling exactness ($\ell \ge \max(N_{c,1}, N_{c,2})$) and a $\ell = 0$ no-oversampling counterexample witnessing inf-sup collapse against coarse zero-mean pressures. All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteElement.MixedCEM.κInvL2Norm`, `FiniteElement.MixedCEM.κInvL2Norm_le_inv_sqrt_mul_l2`, `FiniteElement.MixedCEM.l2PressureNormOn_le_sqrt_mul_κInvL2Norm`: weighted $L^2$ source norm $\|\kappa^{-1/2} F\|_{L^2(\Omega)}$ and two-sided $L^2(\Omega)$ bounds.
- `FiniteElement.MixedCEM.oversamplingAuxScale`, `FiniteElement.MixedCEM.oversamplingInfSupScale`, `FiniteElement.MixedCEM.oversamplingLocScale`, `FiniteElement.MixedCEM.exists_oversamplingLevel`: explicit stability constants and existence of the oversampling threshold $\ell_0 \ge 1$.
- `FiniteElement.MixedCEM.exists_unique_oversampledCemGalerkinSol`, `FiniteElement.MixedCEM.darcyNormOn_sub_oversampledCem_le`, `FiniteElement.MixedCEM.darcyNormOn_sub_oversampledCem_le_l2`: oversampled mixed CEM Galerkin well-posedness and contrast-free velocity convergence.
- `FiniteElement.MixedCEM.oversampledCemGalerkinSol_eq_global_of_full`, `FiniteElement.MixedCEM.oversampledCem_zero_annihilates_coarse_zeroMean`: full-oversampling coincidence with global CEM and $\ell = 0$ coarse inf-sup sharpness.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1007/s10596-018-9719-7), *Constraint energy minimizing generalized multiscale finite element method in the mixed formulation*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1016/j.cma.2018.04.010), *Constraint Energy Minimizing Generalized Multiscale Finite Element Method*; [Målqvist & Peterseim 2014](https://doi.org/10.1090/s0025-5718-2014-02868-8), *Localization of elliptic multiscale problems*


### Coarse Piecewise-Affine Patch Cutoffs and Constrained Spectral Cutoff Stability

`PaperLib.NumericalAnalysis.FiniteElement.MixedCEM.OversamplingCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MixedCEM/OversamplingCutoff.lean) · 44 public theorems · 12 definitions · 1,459 lines

Constructs coarse piecewise-affine rectangular cutoff weights (`patchCutoff1D`, `patchCutoffX`, `patchCutoffY`) separating an inner oversampled patch `G.patchRect I₀ J₀ k` from the next layer `G.patchRect I₀ J₀ (k + 1)`, defines the unconstrained $\mathrm{RT}_0$ cutoff operator `rt0PatchCutoff` with its exact divergence product-rule identity (`divOp_rt0PatchCutoff`) and energy stability bounds in the auxiliary weight `auxWeight G κ`, and constructs the divergence- constrained spectral cutoff operator `constrainedPatchCutoff` preserving `divOrthSubmodule`, bubble support on `G.patchRect I₀ J₀ (k + 1)`, exact coincidence on `G.patchRect I₀ J₀ k`, and graph-norm stability `8 + 4 * Λ⁻¹` (`cutoffStabilityConst`) on the annular patch ring `patchRing G I₀ J₀ k`. All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteElement.MixedCEM.patchCutoff1D`, `FiniteElement.MixedCEM.patchCutoffX`, `FiniteElement.MixedCEM.patchCutoffY`, `FiniteElement.MixedCEM.patchCutoffXMid`, `FiniteElement.MixedCEM.patchCutoffYMid`, `FiniteElement.MixedCEM.patchCutoffDX`, `FiniteElement.MixedCEM.patchCutoffDY`: coarse piecewise-affine patch cutoff weights and cell slopes/midpoints.
- `FiniteElement.MixedCEM.rt0PatchCutoff`, `FiniteElement.MixedCEM.divOp_rt0PatchCutoff`, `FiniteElement.MixedCEM.rt0PatchCutoff_mem_patchBubble`: unconstrained $\mathrm{RT}_0$ patch cutoff operator, exact discrete divergence identity, and bubble support.
- `FiniteElement.MixedCEM.patchRing`, `FiniteElement.MixedCEM.cutoffStabilityConst`, `FiniteElement.MixedCEM.constrainedPatchCutoff`: annular patch ring, stability factor `8 + 4 * Λ⁻¹`, and constrained Fortin-corrected patch cutoff operator.
- `FiniteElement.MixedCEM.constrainedPatchCutoff_mem_divOrthSubmodule`, `FiniteElement.MixedCEM.constrainedPatchCutoff_mem_patchBubble`, `FiniteElement.MixedCEM.graphNormSqOn_patchRing_constrainedPatchCutoff_le`, `FiniteElement.MixedCEM.graphNormSqOn_patchRing_sub_constrainedPatchCutoff_le`, `FiniteElement.MixedCEM.graphNormSqOn_patchRect_constrainedPatchCutoff_le`: auxiliary-orthogonality preservation, patch bubble localization, inner exactness, and graph-norm ring stability estimates.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1007/s10596-018-9719-7), *Constraint energy minimizing generalized multiscale finite element method in the mixed formulation*; [Målqvist & Peterseim 2014](https://doi.org/10.1090/s0025-5718-2014-02868-8), *Localization of elliptic multiscale problems*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1016/j.cma.2018.04.010), *Constraint Energy Minimizing Generalized Multiscale Finite Element Method*


### Oversampling Exponential Decay and Basis Localization

`PaperLib.NumericalAnalysis.FiniteElement.MixedCEM.OversamplingDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MixedCEM/OversamplingDecay.lean) · 18 public theorems · 3 definitions · 717 lines

Establishes the graph-form orthogonality of CEM basis functions against the auxiliary-orthogonal velocity kernel `divOrthSubmodule`, the Caccioppoli ring decay estimate showing exponential decay of global CEM basis functions outside `G.patchRect I₀ J₀ k` with contraction rate `decayFactor Λ`, and the resulting coarse-block and global Schur-overlap basis localization bounds via `localCemSumMap` and `oversamplingDecayFactor`. All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteElement.MixedCEM.graphFormOn_cemBasisVel_eq_bFormOn`, `FiniteElement.MixedCEM.graphFormOn_globalCemBasisVel_sub_localCemBasisVel_eq_zero`, `FiniteElement.MixedCEM.decayFactor`: graph-form CEM orthogonality and contraction rate.
- `FiniteElement.MixedCEM.graphNormSqOn_outer_globalCemBasisVel_le`, `FiniteElement.MixedCEM.graphNormSqOn_globalCemBasisVel_sub_localCemBasisVel_le`: Caccioppoli exponential decay and local-vs-global basis localization error.
- `FiniteElement.MixedCEM.graphNormSqOn_coarseRect_globalCem_sub_localCem_le`, `FiniteElement.MixedCEM.localCemSumMap`, `FiniteElement.MixedCEM.oversamplingDecayFactor`, `FiniteElement.MixedCEM.graphNormOn_globalCemBasisVel_sub_localCemSumMap_le`: coarse-block localization, oversampled sum operator, geometric-series overlap factor tending to `0`, and global sum approximation error.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1007/s10596-018-9719-7), *Constraint energy minimizing generalized multiscale finite element method in the mixed formulation*; [Målqvist & Peterseim 2014](https://doi.org/10.1090/s0025-5718-2014-02868-8), *Localization of elliptic multiscale problems*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1016/j.cma.2018.04.010), *Constraint Energy Minimizing Generalized Multiscale Finite Element Method*


### Coarse Bilinear Partition of Unity and Auxiliary Permeability Weight

`PaperLib.NumericalAnalysis.FiniteElement.MixedCEM.PartitionOfUnity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MixedCEM/PartitionOfUnity.lean) · 31 public theorems · 9 definitions · 768 lines

Constructs the coarse bilinear ($Q_1$) nodal partition of unity (`coarseHat1`, `coarseHat2`, `coarseQ1Basis`) on two-level nested 2D Cartesian grids (`NestedGrid2D`), its pointwise squared gradient sum (`pouGradSq`) and exact fine-cellwise integral average (`pouGradSqCellAvg`), the exact 1D quadratic midpoint-to-average Jensen identity (`quadMid_le_quadCellAvg`) and 2D barycenter gradient bound (`pouGradSqMid_le_pouGradSqCellAvg`), two-sided coarse-mesh enclosures, and the auxiliary permeability weight (`auxWeight`). All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteElement.MixedCEM.coarseHat1`, `FiniteElement.MixedCEM.coarseHat2`, `FiniteElement.MixedCEM.coarseQ1Basis`: 1D coarse nodal hat functions and 2D coarse $Q_1$ nodal partition of unity.
- `FiniteElement.MixedCEM.coarseQ1Basis_nonneg`, `FiniteElement.MixedCEM.coarseQ1Basis_le_one`, `FiniteElement.MixedCEM.sum_coarseQ1Basis_eq_one`: partition-of-unity bounds on $[0, L_1] \times [0, L_2]$.
- `FiniteElement.MixedCEM.pouGradSq`, `FiniteElement.MixedCEM.pouGradSq_eq_of_mem_Ioo`, `FiniteElement.MixedCEM.pouGradSqCellAvg`, `FiniteElement.MixedCEM.setIntegral_pouGradSq_eq_cellArea_mul_pouGradSqCellAvg`: squared gradient sum and exact cellwise average.
- `FiniteElement.MixedCEM.quadMid_le_quadCellAvg`, `FiniteElement.MixedCEM.pouGradSqMid_le_pouGradSqCellAvg`: midpoint-Jensen lower bound for the cellwise average gradient squared.
- `FiniteElement.MixedCEM.coarseWidth_sq_inv_le_pouGradSqCellAvg`, `FiniteElement.MixedCEM.two_div_coarseMeshSize_sq_le_pouGradSqCellAvg`, `FiniteElement.MixedCEM.pouGradSqCellAvg_le_four_div_coarseMinWidth_sq`, `FiniteElement.MixedCEM.auxWeight`, `FiniteElement.MixedCEM.auxWeight_pos`, `FiniteElement.MixedCEM.two_div_coarseMeshSize_sq_mul_le_auxWeight`, `FiniteElement.MixedCEM.auxWeight_le_four_div_coarseMinWidth_sq_mul`: uniform two-sided coarse-mesh enclosures for `pouGradSqCellAvg` and `auxWeight`.

**Sources**: [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1007/s10596-018-9719-7), *Constraint energy minimizing generalized multiscale finite element method in the mixed formulation*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1016/j.cma.2018.04.010), *Constraint Energy Minimizing Generalized Multiscale Finite Element Method*; [Efendiev, Galvis & Hou 2013](https://doi.org/10.1016/j.jcp.2013.04.045), *Generalized multiscale finite element methods (GMsFEM)*


### Local Row–Column Divergence Right-Inverse and Mixed Darcy Stability

`PaperLib.NumericalAnalysis.FiniteElement.MixedCEM.RightInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MixedCEM/RightInverse.lean) · 76 public theorems · 17 definitions · 1,387 lines

Constructs local piecewise-constant pressure subspaces (`rectPressureSubmodule`), cellwise integrals and means (`rectIntegral`, `rectMean`), zero-mean pressure subspaces and projections (`zeroMeanSubmodule`, `zeroMeanProj`), an explicit mesh-independent row–column divergence right-inverse (`rightInverseOp`) into the zero-flux Raviart–Thomas patch bubble space on arbitrary non-uniform Cartesian sub-rectangles, discrete Ladyzhenskaya–Babuška–Brezzi inf-sup bounds, and finite-dimensional mixed Darcy saddle-point existence, uniqueness, constrained energy minimization, and explicit permeability-weighted stability estimates (`mixedDarcyMap`, `mixedDarcyVel`, `mixedDarcyPress`). All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteElement.MixedCEM.rectPressureSubmodule`, `FiniteElement.MixedCEM.restrictPressure`, `FiniteElement.MixedCEM.rectArea`, `FiniteElement.MixedCEM.rectIntegral`, `FiniteElement.MixedCEM.rectMean`, `FiniteElement.MixedCEM.zeroMeanSubmodule`, `FiniteElement.MixedCEM.zeroMeanProj`.
- `FiniteElement.MixedCEM.colAvg`, `FiniteElement.MixedCEM.rowRem`, `FiniteElement.MixedCEM.rightInverseOp`.
- `FiniteElement.MixedCEM.rightInverseOp_mem_patchBubble`, `FiniteElement.MixedCEM.divOp_rightInverseOp_of_zeroMean`, `FiniteElement.MixedCEM.bFormOn_rightInverseOp_of_zeroMean`, `FiniteElement.MixedCEM.l2FluxNormSqOn_rightInverseOp_le`, `FiniteElement.MixedCEM.l2FluxNormOn_rightInverseOp_le`, `FiniteElement.MixedCEM.darcyNormOn_rightInverseOp_le`.
- `FiniteElement.MixedCEM.RT0Space.equivProd`, `FiniteElement.MixedCEM.RT0Space.instFiniteDimensional`, `FiniteElement.MixedCEM.mixedDarcyMap`, `FiniteElement.MixedCEM.ker_mixedDarcyMap_eq_bot`.
- `FiniteElement.MixedCEM.mixedDarcyVel`, `FiniteElement.MixedCEM.mixedDarcyPress`, `FiniteElement.MixedCEM.darcyFormOn_mixedDarcyVel_eq`, `FiniteElement.MixedCEM.bFormOn_mixedDarcyVel_eq_of_zeroMean`, `FiniteElement.MixedCEM.eq_mixedDarcy_of_equations`, `FiniteElement.MixedCEM.darcyNormOn_mixedDarcyVel_le_of_bFormOn_eq`, `FiniteElement.MixedCEM.darcyNormOn_mixedDarcyVel_le`, `FiniteElement.MixedCEM.l2PressureNormOn_mixedDarcyPress_le`.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; [Girault & Raviart 1986](https://doi.org/10.1007/978-3-642-61623-5), *Finite Element Methods for Navier-Stokes Equations*; [Raviart & Thomas 1977](https://doi.org/10.1007/bfb0064470), *A mixed finite element method for 2nd order elliptic problems*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1007/s10596-018-9719-7), *Constraint energy minimizing generalized multiscale finite element method in the mixed formulation*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Local Generalized Mixed Spectral Auxiliary Spaces and Fortin Divergence Lifting

`PaperLib.NumericalAnalysis.FiniteElement.MixedCEM.SpectralFortin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MixedCEM/SpectralFortin.lean) · 68 public theorems · 28 definitions · 1,423 lines

Flags: 2 formalization caveats

Solves the local generalized mixed Darcy spectral problem on each coarse block $K_{I,J}$ for arbitrary strictly positive permeability `κ` and auxiliary weight `w` (`localBubbleLift`, `localSchurForm`, `localEigenval`, `localEigenPress`, `localEigenVel`) with the normalized coarse-block indicator explicitly placed as the zero-eigenvalue ground mode, assembles the global multiscale auxiliary pressure space (`auxPressureSubmodule`) and $s$-orthogonal projector (`sProj`), and constructs the local spectral Fortin divergence lifting (`spectralGap`, `localSpectralLift`, `spectralFortinLift`) with sharp inverse-eigenvalue Darcy stability bounds. All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteElement.MixedCEM.rectIndicator`, `FiniteElement.MixedCEM.coarseIndicator`, `FiniteElement.MixedCEM.sum_coarseIndicator_eq_one`, `FiniteElement.MixedCEM.localBubbleLift`, `FiniteElement.MixedCEM.localSchurForm`: coarse-block indicator partition of unity and local Darcy Schur-complement form.
- `FiniteElement.MixedCEM.localEigenval`, `FiniteElement.MixedCEM.localEigenPress`, `FiniteElement.MixedCEM.localEigenVel`, `FiniteElement.MixedCEM.localAuxSubmodule`: $s_{I,J}$-orthonormal generalized mixed eigenpairs on coarse block $K_{I,J}$ with $\lambda_{I,J,0} = 0 < \lambda_{I,J,1} \le \cdots$.
- `FiniteElement.MixedCEM.auxPressureSubmodule`, `FiniteElement.MixedCEM.localSProj`, `FiniteElement.MixedCEM.sProj`: global auxiliary pressure space $Q_{\mathrm{ms}}$ and its $s$-orthogonal projector $\pi_s$.
- `FiniteElement.MixedCEM.spectralGap`, `FiniteElement.MixedCEM.localSpectralLift`, `FiniteElement.MixedCEM.spectralFortinLift`: explicit local spectral Fortin divergence lifting on $Q_{\mathrm{ms}}^{\perp_s}$ with sharp Darcy stability estimates.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Chung, Efendiev & Leung 2018](https://doi.org/10.1007/s10596-018-9719-7), *Constraint energy minimizing generalized multiscale finite element method in the mixed formulation*; [Efendiev, Galvis & Hou 2013](https://doi.org/10.1016/j.jcp.2013.04.045), *Generalized multiscale finite element methods (GMsFEM)*; [Fortin 1977](https://doi.org/10.1051/m2an/1977110403411), *An analysis of the convergence of mixed finite element methods*


### Variational Multiscale Orthogonal Decomposition and Heterogeneous Multiscale Equivalence

`PaperLib.NumericalAnalysis.FiniteElement.MultiscaleVariational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/MultiscaleVariational.lean) · 38 public theorems · 11 definitions · 848 lines

This module develops the abstract Hilbert-space and Gelfand-triple framework for variational multiscale (VMS) orthogonal decompositions, localized orthogonal decomposition (LOD) reconstruction operators, and heterogeneous multiscale method (HMM) constrained energy minimization.

**Main declarations**

- `FiniteElement.coarseL2Proj`: continuous linear `H`-orthogonal projection `V →L[ℝ] V_h`.
- `FiniteElement.fineScaleSubmodule`: closed fine-scale kernel `ker (coarseL2Proj ...)`.
- `FiniteElement.fineScaleCorrector`: fine-scale `a`-orthogonal corrector `V →L[ℝ] V_f`.
- `FiniteElement.lodReconstruct`: homogeneous LOD reconstruction `V_h →L[ℝ] V` mapping `v_h` to `v_h + fineScaleCorrector v_h`.
- `FiniteElement.idealMultiscaleSpace`: closed ideal multiscale range `LinearMap.range lodReconstruct`.
- `FiniteElement.fineScaleRiesz`: fine-scale Lax–Milgram Riesz lift `StrongDual ℝ V →L[ℝ] V_f`.
- `FiniteElement.hmmReconstruct`: constrained Dirichlet-energy reconstruction `v_h ↦ R(v_h)`.
- `FiniteElement.hmmMacroEnergy`: macroscopic HMM energy `v_h ↦ J(R(v_h))`.
- `FiniteElement.hmmReconstruct_eq_lodReconstruct_add`: additive splitting `R(v_h) = R_h(v_h) + R_f(ℓ)`.
- `FiniteElement.hmmMacroEnergy_eq_lod_add_fineScale`: exact energy decoupling `J(R(v_h)) = J(R_h(v_h)) + J(R_f(ℓ))`.
- `FiniteElement.hmmMacroEnergy_minimizer_iff_lod_minimizer`: equivalence of macroscopic minimizers.
- `FiniteElement.energyNorm_solutionOfFunctional_sub_galerkinSolution_le_of_fineScale_bound`: energy-norm convergence bound `√(a(u - u_h^ms, u - u_h^ms)) ≤ C_P * (h / √α) * ‖f‖`.

**Sources**: [Målqvist & Peterseim 2021](https://doi.org/10.1137/1.9781611976458), *Numerical Homogenization by Localized Orthogonal Decomposition*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [E & Engquist 2003](https://doi.org/10.4310/cms.2003.v1.n1.a8), *The Heterogeneous Multiscale Methods*; [E, Ming & Zhang 2005](https://doi.org/10.1090/s0894-0347-04-00469-2), *Analysis of the heterogeneous multiscale method for elliptic homogenization problems*; [Målqvist & Peterseim 2014](https://doi.org/10.1090/s0025-5718-2014-02868-8), *Localization of elliptic multiscale problems*; [Hughes & Sangalli 2007](https://doi.org/10.1137/050645646), *Variational Multiscale Analysis: the Fine‐scale Green’s Function, Projection, Optimization, Localization, and Stabilized Methods*


### Nédélec First-Kind Finite Elements, Curved Element Maps, and Scale Resolution

`PaperLib.NumericalAnalysis.FiniteElement.Nedelec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/Nedelec.lean) · 47 public theorems · 8 definitions · 732 lines

This module formalizes three-dimensional polynomial differential operators (`polyGrad`, `polyCurl`) and the Koszul cross-product operator (`polyCrossX`) on `MvPolynomial (Fin 3) ℝ`, the local Nédélec finite element spaces of the first kind $\boldsymbol{\mathcal{N}}^{\mathrm{I}}_p(\widehat{K}) = [\mathcal{P}_p]^3 + \mathbf{x} \times [\mathcal{P}_p]^3$, the polynomial de Rham complex identities and degree bounds linking $\mathcal{P}_{p+1}$, $\boldsymbol{\mathcal{N}}^{\mathrm{I}}_p$, $\mathrm{BDM}_p$, and $\mathrm{RT}_p$, normalizable curved element-map decompositions $F_K = R_K \circ A_K$ with analytic derivative bounds, and the wavenumber scale-resolution condition.

**Main declarations**

- `FiniteElement.polyGrad`, `FiniteElement.polyCurl`, `FiniteElement.polyCrossX`, `FiniteElement.polyCurl_polyGrad`, `FiniteElement.polyDiv_polyCurl`, `FiniteElement.polyCurl_polyCrossX_apply`, `FiniteElement.polyCurl_polyCrossX_of_isHomogeneous`, `FiniteElement.polyGrad_mem_localBDMSpace`, `FiniteElement.polyCurl_mem_localBDMSpace_pred`, `FiniteElement.polyCrossX_mem_localBDMSpace_succ`.
- `FiniteElement.localNedelecFirstKind`, `FiniteElement.localBDMSpace_le_localNedelecFirstKind`, `FiniteElement.localNedelecFirstKind_le_localBDMSpace_succ`, `FiniteElement.localNedelecFirstKind_mono`, `FiniteElement.polyGrad_mem_localNedelecFirstKind`, `FiniteElement.polyCurl_mem_localBDMSpace_of_mem_localNedelecFirstKind`, `FiniteElement.polyCurl_mem_localRTSpace_of_mem_localNedelecFirstKind`, `FiniteElement.localBDMSpace_lt_localNedelecFirstKind`, `FiniteElement.localNedelecFirstKind_lt_localBDMSpace_succ`.
- `FiniteElement.NormalizableElementMap`, `FiniteElement.NormalizableElementMap.toMap`, `FiniteElement.IsNormalizableElementMap`, `FiniteElement.isNormalizableElementMap_of_analyticPart_id`, `FiniteElement.isNormalizableElementMap_refTetrahedron_id`, `FiniteElement.not_isNormalizableElementMap_of_elementSize_nonpos`.
- `FiniteElement.SatisfiesScaleResolution`, `FiniteElement.SatisfiesScaleResolution.mono_h`, `FiniteElement.SatisfiesScaleResolution.mono_p`, `FiniteElement.SatisfiesScaleResolution.mono_c₁`, `FiniteElement.SatisfiesScaleResolution.mono_c₂`, `FiniteElement.satisfiesScaleResolution_one_half_one`, `FiniteElement.satisfiesScaleResolution_two_half_one`, `FiniteElement.not_satisfiesScaleResolution_zero`.

**Sources**: [Monk 2003](https://doi.org/10.1093/acprof:oso/9780198508885.001.0001), *Finite Element Methods for Maxwell's Equations*; [Arnold 2018](https://doi.org/10.1137/1.9781611975543), *Finite Element Exterior Calculus*; [Nédélec 1980](https://doi.org/10.1007/bf01396415), *Mixed finite elements in R^3*; [Nédélec 1986](https://doi.org/10.1007/bf01389668), *A new family of mixed finite elements in R^3*; [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; [Melenk & Sauter 2010](https://doi.org/10.1090/s0025-5718-10-02362-8), *Convergence analysis for finite element discretizations of the Helmholtz equation with Dirichlet-to-Neumann boundary conditions*; [Melenk & Sauter 2011](https://doi.org/10.1137/090776202), *Wavenumber Explicit Convergence Analysis for Galerkin Discretizations of the Helmholtz Equation*; [Ciarlet & Raviart 1972](https://doi.org/10.1016/0045-7825(72)90006-0), *Interpolation theory over curved elements, with applications to finite element methods*


### Nitsche Boundary Penalty Coercivity, Trace Eigenvalue Bounds, and Shifted-Boundary Estimates

`PaperLib.NumericalAnalysis.FiniteElement.NitschePenalty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/NitschePenalty.lean) · 74 public theorems · 15 definitions · 1,468 lines

Flags: 4 formalization caveats

Reusable mathematical infrastructure for Nitsche boundary-penalty finite element formulations, discrete generalized trace eigenvalue problems, and Shifted Boundary Method (SBM) geometric projections and Taylor consistency bounds:

1. **Planar Nitsche boundary-penalty bilinear form and energy norm** (`nitscheBulkGradInner`, `nitscheEnergyNormSq`, `nitscheBilinear`): Frobenius gradient inner product, weighted bulk-plus- boundary energy norm squared, and symmetric Nitsche boundary-penalty bilinear form on `Vec2` with symmetry, diagonal energy identity, and scaling properties.
2. **Young's inequality and Nitsche coercivity** (`two_mul_le_inv_mul_add_mul`, `two_mul_integral_inner_normalDeriv_le`, `nitscheBilinear_coercive`, `nitscheBilinear_coercive_optimal`): weighted Young absorption of boundary normal-derivative cross terms yielding both the rational coercivity constant `(lam - C) / (2 * lam)` and the optimal coercivity constant `1 - Real.sqrt (C / lam)` whenever `0 < C < lam`.
3. **Non-coercivity and optimal-threshold sharpness witnesses** (`exists_nitscheBilinear_not_coercive_of_le`, `exists_nitscheBilinear_optimal_attained`): explicit planar linear divergence-free Couette witnesses demonstrating loss of coercivity for `0 ≤ lam ≤ C` and exact attainment of `1 - Real.sqrt (C / lam)` for `0 < C < lam`.
4. **Generalized symmetric trace eigenproblem** (`IsGeneralizedEigenpair`, `generalizedRayleighQuotient`, `maxGeneralizedEigenvalue`, `rayleighQuotient_le_of_isGeneralizedEigenpair`, `traceQuadForm_le_maxEigenvalue`, `penalty_gt_maxGeneralizedEigenvalue`): spectral congruence reduction via the positive-definite matrix square root showing `K v = Λ M v` has nonnegative eigenvalues bounded by `C = max Λ` and guaranteeing coercivity for `lam = γ * C > C` when `γ > 1` and `C > 0`.
5. **Shifted Boundary Method projection and linear Taylor remainder** (`shiftedDistanceVec`, `shiftedLinearTaylor`, `norm_sub_shiftedLinearTaylor_le`, `normalProjectionStep`, `dampedNormalStep`, `dampedNormalStep_eq_self_iff`, `abs_dampedNormalStep_le`): second-order `O(‖d‖²)` Taylor remainder bound via the integral remainder, fixed-point equivalence of damped normal projection with the zero level set, and linear/quadratic signed-distance residual decay.

**Main declarations**

- Nitsche forms: `nitscheBulkGradInner`, `nitscheEnergyNormSq`, `nitscheBilinear`, `nitscheBilinear_symm`, `nitscheBilinear_self_eq`.
- Coercivity bounds: `two_mul_le_inv_mul_add_mul`, `two_mul_abs_inner_le_inv_mul_add_mul`, `two_mul_integral_inner_normalDeriv_le`, `nitscheBilinear_coercive`, `nitscheBilinear_coercive_optimal`, `nitscheCoercivityConst_pos`, `nitscheOptimalCoercivityConst_pos`, `nitscheCoercivityConst_lt_optimal`.
- Sharpness witnesses: `nitscheTestDomain`, `nitscheTestBoundary`, `nitscheTestBoundaryMeasure`, `nitscheTestNormal`, `exists_nitscheBilinear_not_coercive_of_le`, `exists_nitscheBilinear_optimal_attained`.
- Generalized trace eigenproblem: `IsGeneralizedEigenpair`, `generalizedRayleighQuotient`, `maxGeneralizedEigenvalue`, `rayleighQuotient_le_of_isGeneralizedEigenpair`, `generalizedRayleighQuotient_le_maxGeneralizedEigenvalue`, `traceQuadForm_le_maxEigenvalue`, `euclideanTraceQuadForm_le_maxEigenvalue`, `penalty_gt_maxGeneralizedEigenvalue`, `nitscheCoercive_of_traceEigenvalue`, `exists_traceEigenproblem_fin_two`.
- Shifted Boundary Method: `shiftedDistanceVec`, `shiftedLinearTaylor`, `sub_shiftedLinearTaylor_eq_integral`, `norm_sub_shiftedLinearTaylor_le`, `norm_sub_shiftedLinearTaylor_distanceVec_le`, `normalProjectionStep`, `dampedNormalStep`, `dampedNormalStep_eq_relaxedStep`, `dampedNormalStep_eq_self_iff`, `norm_dampedNormalStep_sub_self`, `shiftedLinearTaylor_dampedNormalStep`, `abs_dampedNormalStep_le`, `abs_dampedNormalStep_le_of_norm_gradient_eq_one`, `abs_dampedNormalStep_le_contract`, `abs_dampedNormalStep_one_le_quadratic`, `dampedNormalStep_affine_eq`, `exists_dampedNormalStep_disk_witness`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Di Pietro & Ern 2012](https://doi.org/10.1007/978-3-642-22980-0), *Mathematical Aspects of Discontinuous Galerkin Methods*; [Nitsche 1971](https://doi.org/10.1007/bf02995904), *Über ein Variationsprinzip zur Lösung von Dirichlet-Problemen bei Verwendung von Teilräumen, die keinen Randbedingungen unterworfen sind*; [Stenberg 1995](https://doi.org/10.1016/0377-0427(95)00057-7), *On some techniques for approximating boundary conditions in the finite element method*; [Main & Scovazzi 2018](https://doi.org/10.1016/j.jcp.2017.10.026), *The shifted boundary method for embedded domain computations. Part I: Poisson and Stokes problems*; [Parlett 1998](https://doi.org/10.1137/1.9781611971163), *The Symmetric Eigenvalue Problem*


### Dual-Support Theory, Integration by Parts, and Vector Variational Lemma

`PaperLib.NumericalAnalysis.FiniteElement.NonlocalOperator.DualSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/NonlocalOperator/DualSupport.lean) · 63 public theorems · 5 definitions · 1,040 lines

This module develops the set-theoretic, finite-discrete, and continuum measure-theoretic dual-support calculus for asymmetric directed interaction neighborhoods, together with the vector-valued Du Bois–Reymond fundamental lemma of the calculus of variations:

1. **Set-theoretic dual support**: `dualSupport S i = {j | i ∈ S j}`, involution `dualSupport_dualSupport`, symmetry characterization `dualSupport_eq_self_iff`, monotonicity, and symmetric metric-ball / variable-horizon radius formulas (`dualSupport_ball`, `mem_dualSupport_ball_radius`).
2. **Finite discrete dual support**: `dualFinsetSupport Ω S i = Ω.filter (fun j ↦ i ∈ S j)`, involution and symmetry criteria (`dualFinsetSupport_dualFinsetSupport`, `dualFinsetSupport_eq_self_iff`), and discrete double-sum swap `sum_sum_dualFinsetSupport`.
3. **Work-conjugate discrete IBP and scatter-add equivalence**: bilinear work-conjugate identities (`sum_sum_sub_eq_dualFinsetSupport`, `sum_sum_sub_eq_dualFinsetSupport_bilin`, `sum_sum_sub_eq_dualFinsetSupport_inner`, `sum_sum_sub_eq_dualFinsetSupport_mul`), the strong nodal residual `dualSupportStrongResidual`, per-bond particle assembly `scatterAddForce`, exact equivalence `scatterAddForce_eq_dualSupportStrongResidual`, and total-force conservation `sum_scatterAddForce_eq_zero`.
4. **Continuum measure-theoretic dual-support IBP**: Fubini double-integral swap `integral_integral_dualSupport`, set-integral variants on measurable domains `Ω`, and continuous-bilinear work-conjugate IBP `integral_integral_sub_eq_dualSupport` (plus symmetric- support, inner-product, and scalar `ℝ` specializations).
5. **Vector-valued and scalar fundamental lemma of the calculus of variations**: `ae_eq_zero_of_integral_inner_contDiff_eq_zero`, `eqOn_zero_of_continuousOn_integral_inner_contDiff_eq_zero`, and their set-integral and scalar multiplication counterparts.
6. **Non-vacuity and separation witnesses**: explicit asymmetric 4-particle discrete witness (`asymmetricFourSupport`, `dualFinsetSupport_asymmetricFourSupport_ne`), symmetric constant-radius and asymmetric variable-radius Euclidean witnesses, and a 1D asymmetric interval continuum dual-support witness.

**Main definitions**

- `PaperLib.NumericalAnalysis.NonlocalOperator.dualSupport`, `PaperLib.NumericalAnalysis.NonlocalOperator.dualFinsetSupport`, `PaperLib.NumericalAnalysis.NonlocalOperator.dualSupportStrongResidual`, `PaperLib.NumericalAnalysis.NonlocalOperator.scatterAddForce`, `PaperLib.NumericalAnalysis.NonlocalOperator.asymmetricFourSupport`.

**Main results**

- `PaperLib.NumericalAnalysis.NonlocalOperator.dualSupport_dualSupport`, `PaperLib.NumericalAnalysis.NonlocalOperator.dualSupport_eq_self_iff`, `PaperLib.NumericalAnalysis.NonlocalOperator.dualSupport_ball`.
- `PaperLib.NumericalAnalysis.NonlocalOperator.dualFinsetSupport_dualFinsetSupport`, `PaperLib.NumericalAnalysis.NonlocalOperator.sum_sum_dualFinsetSupport`, `PaperLib.NumericalAnalysis.NonlocalOperator.sum_sum_sub_eq_dualFinsetSupport`.
- `PaperLib.NumericalAnalysis.NonlocalOperator.scatterAddForce_eq_dualSupportStrongResidual`, `PaperLib.NumericalAnalysis.NonlocalOperator.sum_scatterAddForce_eq_zero`.
- `PaperLib.NumericalAnalysis.NonlocalOperator.integral_integral_dualSupport`, `PaperLib.NumericalAnalysis.NonlocalOperator.setIntegral_setIntegral_dualSupport`, `PaperLib.NumericalAnalysis.NonlocalOperator.integral_integral_sub_eq_dualSupport`, `PaperLib.NumericalAnalysis.NonlocalOperator.setIntegral_setIntegral_sub_eq_dualSupport`.
- `PaperLib.NumericalAnalysis.NonlocalOperator.ae_eq_zero_of_integral_inner_contDiff_eq_zero`, `eqOn_zero_of_continuousOn_integral_inner_contDiff_eq_zero`, `ae_eq_zero_of_integral_mul_contDiff_eq_zero`, `eqOn_zero_of_continuousOn_integral_mul_contDiff_eq_zero`.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Ren, Zhuang & Rabczuk 2019](https://doi.org/10.1016/j.cma.2019.112621), *A nonlocal operator method for solving partial differential equations*; [Du, Gunzburger, Lehoucq & Zhou 2012](https://doi.org/10.1142/s0218202512500546), *A nonlocal vector calculus, nonlocal volume-constrained problems, and nonlocal balance laws*; [Du, Gunzburger, Lehoucq & Zhou 2012](https://doi.org/10.1137/110833294), *Analysis and Approximation of Nonlocal Diffusion Problems with Volume Constraints*


### Weighted Least-Squares Reconstruction, Shape Tensors, and Operator Energy

`PaperLib.NumericalAnalysis.FiniteElement.NonlocalOperator.LeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/NonlocalOperator/LeastSquares.lean) · 116 public theorems · 18 definitions · 1,482 lines

Flags: 4 formalization caveats

Discrete (finite-sum) and continuum (measure-theoretic) weighted moving-least-squares (MLS) reconstruction and nonlocal operator (hourglass) energy calculus over `p : ι → Fin k → ℝ`:

1. Weighted shape tensors (`discreteShapeTensor`, `measureShapeTensor`), symmetry, quadratic forms, positive semidefiniteness, unisolvency (`PosDef`, `IsUnit`), and inverse positivity.
2. Moment vectors, MLS gradients, biorthogonal shape kernels, exact polynomial reproduction, residual error identities, and vector-field lifts (`discreteMLSVecGrad`, `measureMLSVecGrad`).
3. Operator (hourglass) energies (`discreteOperatorEnergy`, `measureOperatorEnergy`), normal equations, excess-square identities, global `IsLeast` optimality, `HasGateauxDerivAt` stationarity, first-variation elimination of the reconstructed variation, and global dual-support / scatter-add domain reduction.
4. Concrete 1D stencil examples illustrating unisolvency on quadratic/cubic stencils and rank deficiency on singleton stencils.

**Main definitions**

- `PaperLib.NumericalAnalysis.NonlocalOperator.discreteShapeTensor`, `measureShapeTensor`, `discreteMomentVec`, `discreteMLSGrad`, `discreteShapeKernel`, `discreteMLSVecGrad`, `measureMomentVec`, `measureMLSGrad`, `measureShapeKernel`, `measureMLSVecGrad`, `discreteOperatorEnergy`, `measureOperatorEnergy`, `discreteMinOperatorEnergy`, `discreteHourglassBondForce`, `measureMinOperatorEnergy`, `measureHourglassBondForce`.

**Main results**

- Shape tensors: `posSemidef_discreteShapeTensor`, `posDef_discreteShapeTensor_iff`, `posSemidef_measureShapeTensor`, `posDef_measureShapeTensor_iff`.
- MLS reconstruction: `discreteMLSGrad_eq_sum_kernel`, `sum_discreteShapeKernel_mul_basis`, `discreteMLSGrad_dotProduct_eq`, `discreteMLSGrad_sub_eq`, `measureMLSGrad_eq_integral_kernel`, `integral_measureShapeKernel_mul_basis`, `measureMLSGrad_dotProduct_eq`, `measureMLSGrad_sub_eq`.
- Energy & first variation: `discreteMLSGrad_normal_eq`, `isLeast_discreteOperatorEnergy`, `hasGateauxDerivAt_discreteOperatorEnergy_eq_zero`, `hasDerivAt_discreteMinOperatorEnergy`, `hasDerivAt_sum_discreteMinOperatorEnergy_dualFinsetSupport`, `hasDerivAt_sum_discreteMinOperatorEnergy_scatterAdd`, `hasDerivAt_integral_measureMinOperatorEnergy_dualSupport`.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Ren, Zhuang & Rabczuk 2019](https://doi.org/10.1016/j.cma.2019.112621), *A nonlocal operator method for solving partial differential equations*; [Lancaster & Šalkauskas 1981](https://doi.org/10.1090/s0025-5718-1981-0616367-1), *Surfaces Generated by Moving Least Squares Methods*


### Brezzi–Rappaz–Raviart Nonsingular Approximation Theory

`PaperLib.NumericalAnalysis.FiniteElement.NonsingularApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/NonsingularApprox.lean) · 13 public theorems · 1 definitions · 818 lines

This module formalizes the abstract Banach-space approximation theory of Brezzi, Rappaz, and Raviart (1980) and Girault and Raviart (1986, Chapter IV, Theorem 3.3) for nonsingular solutions of nonlinear operator equations $u + T(G(u)) = 0$ by discrete problems $u_h + T_h(G(u_h)) = 0$.

**Main declarations**

- `FiniteElement.tendsto_opNorm_comp_of_isCompactOperator`, `FiniteElement.tendsto_opNorm_comp_of_isCompactOperator_nat`: operator-norm convergence of `S i ∘L ι_emb` to `0` from pointwise convergence and uniform bounds (or Banach–Steinhaus on sequences) against a compact operator `ι_emb`.
- `FiniteElement.neumannPerturbEquiv`, `FiniteElement.neumannPerturbEquiv_toContinuousLinearMap`, `FiniteElement.neumannPerturbEquiv_apply`, `FiniteElement.norm_neumannPerturbEquiv_symm_le`, `FiniteElement.continuousLinearEquiv_of_norm_sub_mul_lt_one`, `FiniteElement.exists_cle_of_norm_sub_mul_le_half`: Neumann-series invertibility and explicit inverse-norm bounds for perturbations of continuous linear isomorphisms.
- `FiniteElement.lipschitzOnWith_fderiv_of_norm_fderiv2_le`, `FiniteElement.lipschitzOnWith_nnreal_fderiv_of_norm_fderiv2_le`: local Lipschitz continuity of the Fréchet derivative of a `C²` map with bounded second Fréchet derivative on a closed ball.
- `FiniteElement.existsUnique_approx_zero_of_nonsingular_equiv`, `FiniteElement.existsUnique_approx_zero_of_nonsingular`, `FiniteElement.existsUnique_approx_zero_of_contDiff_compact`, `FiniteElement.existsUnique_approx_zero_of_contDiff_compact_nat`: the Brezzi–Rappaz–Raviart / Girault–Raviart nonsingular approximation theorem establishing local existence, uniqueness on every shrinking ball, optimal a priori error bounds, and convergence of discrete solutions.

**Sources**: [Girault & Raviart 1986](https://doi.org/10.1007/978-3-642-61623-5), *Finite Element Methods for Navier-Stokes Equations*; [Bochev & Gunzburger 2009](https://doi.org/10.1007/b13382), *Least-Squares Finite Element Methods*; [Brezzi, Rappaz & Raviart 1980](https://doi.org/10.1007/bf01395985), *Finite dimensional approximation of nonlinear problems*


### Trial-to-Test Operator, Ideal Petrov–Galerkin, and Discrete Mixed Methods

`PaperLib.NumericalAnalysis.FiniteElement.OptimalTest.Mixed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/OptimalTest/Mixed.lean) · 29 public theorems · 4 definitions · 721 lines

Hilbert-space theory of the trial-to-test operator, ideal Petrov–Galerkin discretizations, and discrete mixed / minimal-residual Petrov–Galerkin formulations:

1. **Trial-to-test operator and ideal Petrov–Galerkin**: `ContinuousLinearMap.trialToTest`, completeness and discrete Nečas–Babuška well-posedness of the ideal test subspace `U_h.map B.trialToTest`, residual optimality and exact `U`-orthogonal best approximation under the optimal test norm (`idealPG_orthogonal_optimalTest`, `idealPG_best_approx_optimalTest`).
2. **Discrete mixed Petrov–Galerkin formulation (`IsDiscreteMixedSol`)**: unique solvability (`existsUnique_discreteMixedSol`), minimal-residual equivalence (`isDiscreteMixedSol_iff_minRes`), norm identity (`norm_eq_of_isDiscreteMixedSol`), ideal PG equivalence at `V_h = ⊤` (`isDiscreteMixedSol_top_iff_idealPG`), Petrov–Galerkin collapse in equal finite dimensions (`isDiscreteMixedSol_iff_discretePG_of_finrank_eq`), and Fortin quasi-optimality (`norm_sub_le_of_isDiscreteMixedSol_of_fortin`, `norm_sub_le_of_isDiscreteMixedSol_of_fortin_necasBabuska`).
3. **Domain-authentic `[Nontrivial]` witnesses on `EuclideanSpace ℝ (Fin 2)`**: anisotropic bilinear form `diagAnisoWitness` separating the optimal test norm from the ambient Euclidean norm, exhibiting dual isometry, and showing both `ψ_h ≠ 0` when `finrank ℝ V_h > finrank ℝ U_h` and `ψ_h = 0` when `V_h = U_h.map B.trialToTest`.

**Main declarations**

- `ContinuousLinearMap.trialToTest`, `ContinuousLinearMap.completeSpace_map_trialToTest`, `ContinuousLinearMap.satisfiesInfSupWith_idealTest`, `ContinuousLinearMap.isAdjointNondegenerate_idealTest`, `ContinuousLinearMap.idealPG_trialToTest_orthogonal`, `ContinuousLinearMap.idealPG_residual_le`, `ContinuousLinearMap.idealPG_orthogonal_optimalTest`, `ContinuousLinearMap.idealPG_best_approx_optimalTest`.
- `ContinuousLinearMap.IsDiscreteMixedSol`, `ContinuousLinearMap.existsUnique_discreteMixedSol`, `ContinuousLinearMap.isDiscreteMixedSol_iff_minRes`, `ContinuousLinearMap.norm_eq_of_isDiscreteMixedSol`, `ContinuousLinearMap.isDiscreteMixedSol_top_iff_idealPG`, `ContinuousLinearMap.isDiscreteMixedSol_iff_discretePG_of_finrank_eq`, `ContinuousLinearMap.norm_sub_le_of_isDiscreteMixedSol_of_fortin`, `ContinuousLinearMap.norm_sub_le_of_isDiscreteMixedSol_of_fortin_necasBabuska`.
- `ContinuousLinearMap.diagAnisoWitness`, `ContinuousLinearMap.exists_optimalTest_and_discreteMixed_witnesses`.

**Sources**: Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Brenner & Scott 2002](https://doi.org/10.1007/978-1-4757-3658-8), *The Mathematical Theory of Finite Element Methods*; [Demkowicz & Gopalakrishnan 2010](https://doi.org/10.1016/j.cma.2010.01.003), *A class of discontinuous Petrov–Galerkin methods. Part I: The transport equation*; [Demkowicz & Gopalakrishnan 2010](https://doi.org/10.1002/num.20640), *A class of discontinuous Petrov–Galerkin methods. II. Optimal test functions*; [Gopalakrishnan & Qiu 2014](https://doi.org/10.1090/s0025-5718-2013-02721-4), *An analysis of the practical DPG method*; [Cohen, Dahmen & Welper 2012](https://doi.org/10.1051/m2an/2012003), *Adaptivity and variational stabilization for convection-diffusion equations*; [Broersen & Stevenson 2014](https://doi.org/10.1016/j.camwa.2014.06.019), *A robust Petrov–Galerkin discretisation of convection–diffusion equations*


### Optimal Test Norm and Optimal Test Riesz Map

`PaperLib.NumericalAnalysis.FiniteElement.OptimalTest.Norm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/OptimalTest/Norm.lean) · 14 public theorems · 2 definitions · 192 lines

Normed-space and Hilbert-space foundations of the operator-induced optimal test norm and its Riesz representative for a continuous bilinear form `B : U →L[ℝ] V →L[ℝ] ℝ`:

1. **Optimal test norm (`ContinuousLinearMap.optimalTestNorm`)**: `‖v‖_{V,opt} = ‖B.flip v‖ = sup_{‖u‖ ≤ 1} |B u v|`, closed unit-ball and nonzero-ray supremum characterizations (`optimalTestNorm_eq_sSup_closedBall`, `optimalTestNorm_eq_sSup_unit`), seminorm estimates (`optimalTestNorm_nonneg`, `optimalTestNorm_le`, `optimalTestNorm_add_le`, `optimalTestNorm_smul`), and definiteness under `B.IsAdjointNondegenerate` (`optimalTestNorm_eq_zero_iff`).
2. **Optimal test Riesz map (`ContinuousLinearMap.optimalTestRiesz`)**: bounded linear operator `V →L[ℝ] U` sending `v` to the Fréchet–Riesz representative in `U` of `u ↦ B u v`, satisfying `⟪B.optimalTestRiesz v, u⟫_ℝ = B u v` and `‖B.optimalTestRiesz v‖ = B.optimalTestNorm v`.

**Main declarations**

- `ContinuousLinearMap.optimalTestNorm`, `ContinuousLinearMap.optimalTestNorm_def`, `ContinuousLinearMap.optimalTestNorm_apply`, `ContinuousLinearMap.optimalTestNorm_nonneg`, `ContinuousLinearMap.optimalTestNorm_le`, `ContinuousLinearMap.optimalTestNorm_add_le`, `ContinuousLinearMap.optimalTestNorm_smul`, `ContinuousLinearMap.optimalTestNorm_eq_zero_iff`, `ContinuousLinearMap.optimalTestNorm_eq_sSup_closedBall`, `ContinuousLinearMap.optimalTestNorm_eq_sSup_unit`.
- `ContinuousLinearMap.optimalTestRiesz`, `ContinuousLinearMap.optimalTestRiesz_def`, `ContinuousLinearMap.inner_optimalTestRiesz`, `ContinuousLinearMap.inner_optimalTestRiesz_right`, `ContinuousLinearMap.norm_optimalTestRiesz`, `ContinuousLinearMap.norm_optimalTestRiesz_eq`.

**Sources**: Rudin 1991, *Functional Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Demkowicz & Gopalakrishnan 2010](https://doi.org/10.1002/num.20640), *A class of discontinuous Petrov–Galerkin methods. II. Optimal test functions*; [Demkowicz & Gopalakrishnan 2011](https://doi.org/10.1137/100809799), *Analysis of the DPG Method for the Poisson Equation*; [Cohen, Dahmen & Welper 2012](https://doi.org/10.1051/m2an/2012003), *Adaptivity and variational stabilization for convection-diffusion equations*; [Broersen & Stevenson 2014](https://doi.org/10.1016/j.camwa.2014.06.019), *A robust Petrov–Galerkin discretisation of convection–diffusion equations*


### Optimal Test Hilbert Space and Exact Unit Inf–Sup Duality

`PaperLib.NumericalAnalysis.FiniteElement.OptimalTest.Space` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/OptimalTest/Space.lean) · 33 public theorems · 10 definitions · 589 lines

This module constructs the optimal test inner-product space `OptimalTestSpace B`, proves topological equivalence and completeness under transpose inf–sup stability or invertibility, and establishes the exact `α = 1` Nečas–Babuška duality isometry `optimalTestDualEquiv`:

1. **Optimal test Hilbert space `OptimalTestSpace B`**: one-field wrapper carrier carrying the optimal inner product `⟪B.optimalTestRiesz x.val, B.optimalTestRiesz y.val⟫_ℝ`, isometric embedding `OptimalTestSpace.toUₗᵢ`, bounded map `OptimalTestSpace.fromV`, topological equivalence `OptimalTestSpace.equivVOfFlip` under `B.flip.SatisfiesInfSupWith α`, completeness (`completeSpace_optimalTestSpace_of_flip`, `completeSpace_optimalTestSpace_of_isInvertible`), and `isInvertible_flip_of_isInvertible`.
2. **Optimal duality pairing and exact unit Nečas–Babuška constant**: `optimalTestBilin`, norm preservation `‖B.optimalTestBilin u‖ = ‖u‖` whenever `B.ker = ⊥`, exact `α = 1` inf–sup stability (`optimalTestBilin_satisfiesInfSupWith_one`), adjoint nondegeneracy, linear isometry onto the dual (`optimalTestLinearIsometry`, `optimalTestDualEquiv`, `optimalTestDualEquivOfFlip`), and norm-preserving unique solvability (`existsUnique_of_optimalTestNorm`, `existsUnique_of_optimalTestNorm_of_flip`).

**Main declarations**

- `ContinuousLinearMap.OptimalTestSpace`, `ContinuousLinearMap.OptimalTestSpace.of_val`, `ContinuousLinearMap.optimalTestCore`, `ContinuousLinearMap.OptimalTestSpace.inner_eq`, `ContinuousLinearMap.OptimalTestSpace.norm_eq`, `ContinuousLinearMap.OptimalTestSpace.toUₗᵢ`, `ContinuousLinearMap.OptimalTestSpace.fromV`, `ContinuousLinearMap.OptimalTestSpace.toVOfFlip`, `ContinuousLinearMap.OptimalTestSpace.equivVOfFlip`, `ContinuousLinearMap.completeSpace_optimalTestSpace_of_flip`, `ContinuousLinearMap.isAdjointNondegenerate_of_flip`, `ContinuousLinearMap.isInvertible_flip_of_isInvertible`, `ContinuousLinearMap.completeSpace_optimalTestSpace_of_isInvertible`.
- `ContinuousLinearMap.optimalTestBilin`, `ContinuousLinearMap.norm_optimalTestBilin_le`, `ContinuousLinearMap.norm_optimalTestBilin_eq`, `ContinuousLinearMap.optimalTestBilin_satisfiesInfSupWith_one`, `ContinuousLinearMap.optimalTestBilin_isAdjointNondegenerate`, `ContinuousLinearMap.optimalTestLinearIsometry`, `ContinuousLinearMap.optimalTestDualEquiv`, `ContinuousLinearMap.optimalTestDualEquivOfFlip`, `ContinuousLinearMap.existsUnique_of_optimalTestNorm`, `ContinuousLinearMap.existsUnique_of_optimalTestNorm_of_flip`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; Ern & Guermond 2004, *Theory and Practice of Finite Elements*; [Demkowicz & Gopalakrishnan 2010](https://doi.org/10.1002/num.20640), *A class of discontinuous Petrov–Galerkin methods. II. Optimal test functions*; [Nečas 1962](https://openalex.org/W2897405630), *Sur une méthode pour résoudre les équations aux dérivées partielles du type elliptique, voisine de la variationnelle*; [Babuška 1971](https://doi.org/10.1007/bf02165003), *Error-bounds for finite element method*; [Demkowicz & Gopalakrishnan 2011](https://doi.org/10.1137/100809799), *Analysis of the DPG Method for the Poisson Equation*


### Oswald Nodal Averaging $L^2$ and $H^1$ Error Estimates

`PaperLib.NumericalAnalysis.FiniteElement.OswaldErrorEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/OswaldErrorEstimate.lean) · 10 public theorems · 3 definitions · 1,312 lines

This module establishes the local and global $L^2$ and $H^1$ interpolation error estimates for the conforming Oswald nodal averaging operator `oswaldDirichletAvg` (`OswaldNodalAveraging`) on shape-regular conforming simplicial meshes in `EuclideanSpace ℝ (Fin d)`, under standard Lean axioms:

1. **Facet-connected patches**: `FacetStepAt`, `IsFacetConnectedAt`, `patchNodeFacets`, and singleton mesh witnesses.
2. **Nodal-to-face-$L^2$ and cell-$H^1$/nodal bounds**: `exists_node_sq_le_face_sq`, `exists_poly_l2_h1_le_sum_principalNode_sq`, and facet-to-cell diameter comparability `diam_le_mul_diam_simplexFace` (`2 ≤ d`).
3. **Oswald error estimates**: `exists_oswald_local_error_bound_diam` (`d ≥ 1`), `exists_oswald_local_error_bound` (`d ≥ 2`, facet-diameter scaling `h_F^{1 - 2j}`), and `exists_oswald_global_error_bound` (`d ≥ 2`), all with constants depending only on `(d, k, σ)` and independent of mesh size `h` and quasi-uniformity ratio `Q`.
4. **Concrete witness on `refTriangle2D`**: facet-connectivity and local Oswald error witness.

**Public declarations** (extracted from source; the module docstring lists none)

`FacetStepAt`, `IsFacetConnectedAt`, `isFacetConnectedAt_singleton`, `patchNodeFacets`, `mem_patchNodeFacets_iff`, `exists_node_sq_le_face_sq`, `exists_poly_l2_h1_le_sum_principalNode_sq`, `diam_le_mul_diam_simplexFace`, `diam_simplexFace_le_diam`, `exists_oswald_local_error_bound_diam`, `exists_oswald_local_error_bound`, `exists_oswald_global_error_bound`, `exists_oswald_local_error_bound_refTriangle2D`

**Sources**: [Di Pietro & Ern 2012](https://doi.org/10.1007/978-3-642-22980-0), *Mathematical Aspects of Discontinuous Galerkin Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Karakashian & Pascal 2003](https://doi.org/10.1137/s0036142902405217), *A Posteriori Error Estimates for a Discontinuous Galerkin Approximation of Second-Order Elliptic Problems*; [Burman & Ern 2007](https://doi.org/10.1090/s0025-5718-07-01951-5), *Continuous interior penalty hp-finite element methods for advection and advection-diffusion equations*; [Ern & Guermond 2017](https://doi.org/10.1051/m2an/2016066), *Finite element quasi-interpolation and best approximation*; [Oswald 1993](https://doi.org/10.1007/bf02243847), *On a BPX-preconditioner for P1 elements*


### Oswald Nodal Averaging and Conforming Finite Element Error Bounds

`PaperLib.NumericalAnalysis.FiniteElement.OswaldNodalAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/OswaldNodalAveraging.lean) · 15 public theorems · 7 definitions · 910 lines

This module develops the conforming Oswald nodal averaging (quasi-interpolation) operator on shape-regular conforming simplicial meshes in `EuclideanSpace ℝ (Fin d)` (`[NeZero d]`), under standard Lean axioms:

1. **Global Lagrange nodes and shape-regular patch valence**: `meshLagrangeNodes mesh k`, `nodePatch mesh s`, and the uniform `Q`-independent valence bound `(nodePatch mesh s).card ≤ Nat.floor ((2 * σ) ^ d)` via ray-cone volume packing.
2. **Face-to-face conformity and `ConformingScalarFE` assembly**: `IsFaceToFaceMesh mesh`, `assembleConformingLagrangeFE`, pure `oswaldNodalAvg` (with polynomial reproduction on conforming elements), and Dirichlet-clamped `oswaldDirichletAvg`.
3. **Oswald $L^2$ and $H^1$ interpolation error bounds**: facet-connectivity predicate `IsFacetConnectedAt`, nodal-to-face-$L^2$ trace bounds, local cellwise error bounds in terms of interior jumps and Dirichlet boundary residuals, and global mesh-summed error bounds with constants independent of mesh size `h` and quasi-uniformity ratio `Q`.
4. **Concrete witnesses on `refTriangle2D`**: singleton face-to-face conformity, facet connectivity, and exact Oswald reproduction.

**Public declarations** (extracted from source; the module docstring lists none)

`meshLagrangeNodes`, `mem_meshLagrangeNodes_iff`, `nodePatch`, `mem_nodePatch_iff`, `card_nodePatch_le`, `IsFaceToFaceMesh`, `isFaceToFaceMesh_singleton`, `eqOn_inter_of_eq_on_principalNodes`, `eqOn_simplexFace_zero_of_eq_on_principalNodes`, `exists_principalNode_eq_of_mem_inter`, `localLagrangeInterp`, `localLagrangeInterp_mem`, `localLagrangeInterp_apply_principalNode`, `localLagrangeInterp_of_mem`, `assembleConformingLagrangeFE`, `assembleConformingLagrangeFE_eqOn_cell`, `assembleConformingLagrangeFE_apply_principalNode`, `assembleConformingLagrangeFE_mem_zeroOnFacets`, `oswaldNodalAvg`, `oswaldDirichletAvg`, `oswaldNodalAvg_eq_self`, `oswaldNodalAvg_singleton_refTriangle2D_repro`

**Sources**: [Di Pietro & Ern 2012](https://doi.org/10.1007/978-3-642-22980-0), *Mathematical Aspects of Discontinuous Galerkin Methods*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Oswald 1993](https://doi.org/10.1007/bf02243847), *On a BPX-preconditioner for P1 elements*; [Karakashian & Pascal 2003](https://doi.org/10.1137/s0036142902405217), *A Posteriori Error Estimates for a Discontinuous Galerkin Approximation of Second-Order Elliptic Problems*; [Ern & Guermond 2017](https://doi.org/10.1051/m2an/2016066), *Finite element quasi-interpolation and best approximation*


### Petrov–Galerkin Localized Orthogonal Decomposition (PG–LOD)

`PaperLib.NumericalAnalysis.FiniteElement.PetrovGalerkinLOD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/PetrovGalerkinLOD.lean) · 26 public theorems · 9 definitions · 950 lines

This module develops the Petrov–Galerkin formulation of Localized Orthogonal Decomposition (LOD) on real inner product spaces, building on `FiniteElement.TwoScaleLOD`, `SaddlePoint.PetrovGalerkin`, and `Matrix.galerkinStiffness`:

1. **PG–LOD bilinear form and matrix assembly**: `FiniteElement.pgLodForm`, `FiniteElement.pgLodLocalMatrix`, and `FiniteElement.pgLodMatrix`, together with element-wise additive assembly (`FiniteElement.pgLodMatrix_eq_sum`), matrix-vector action, and invertibility (`FiniteElement.isUnit_pgLodMatrix`).
2. **Coercivity and inf-sup stability**: ideal symmetry collapse (`FiniteElement.pgLodForm_ideal_eq`), ideal PG–LOD coercivity and inf-sup stability (`FiniteElement.pgLodForm_ideal_isCoercive`), and perturbation stability under localized correctors (`FiniteElement.pgLodForm_isCoercive_of_perturbation`, `FiniteElement.pgLodForm_energy_infSup_of_perturbation`).
3. **PG–LOD solutions and a priori error estimates**: `FiniteElement.pgLodCoarseSol`, `FiniteElement.pgLodMultiscaleSol`, perturbation error against ideal PG–LOD, comparison with Galerkin LOD (`FiniteElement.energyNorm_galerkin_sub_pgLodIdeal_le`), and the full `O(H + ε) ‖f‖` convergence estimate (`FiniteElement.pgLod_convergence_of_perturbation`).
4. **Non-vacuity witness**: `FiniteElement.exists_petrovGalerkinLOD_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`pgLodForm`, `pgLodForm_def`, `pgLodForm_apply`, `pgLodLocalMatrix`, `pgLodLocalMatrix_def`, `pgLodLocalMatrix_apply`, `pgLodMatrix`, `pgLodMatrix_def`, `pgLodMatrix_apply`, `pgLodMatrix_eq_sum`, `pgLodMatrix_mulVec_apply`, `dotProduct_pgLodMatrix_mulVec`, `isUnit_pgLodMatrix`, `pgLodForm_ideal_eq`, `coarse_norm_le_of_projector`, `pgLodForm_ideal_coercive`, `pgLodForm_ideal_isCoercive`, `pgLodForm_coercive_of_perturbation`, `pgLodForm_isCoercive_of_perturbation`, `pgLodForm_energy_infSup_of_perturbation`, `pgLodCoarseSol`, `pgLodCoarseSol_def`, `apply_pgLodCoarseSol_eq`, `eq_pgLodCoarseSol`, `pgLodMultiscaleSol`, `pgLodMultiscaleSol_def`, `norm_pgLodCoarseSol_le`, `energyNorm_pgLodMultiscaleSol_ideal_sub_le`, `energyNorm_galerkin_sub_pgLodIdeal_le`, `pgLod_convergence_of_perturbation`, `exists_petrovGalerkinLOD_witness`

**Sources**: [Målqvist & Peterseim 2021](https://doi.org/10.1137/1.9781611976458), *Numerical Homogenization by Localized Orthogonal Decomposition*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Elfverson, Georgoulis, Målqvist & Peterseim 2013](https://doi.org/10.1137/120900113), *Convergence of a Discontinuous Galerkin Multiscale Method*; [Henning & Målqvist 2014](https://doi.org/10.1137/130933198), *Localized Orthogonal Decomposition Techniques for Boundary Value Problems*; [Hellman & Målqvist 2017](https://doi.org/10.1137/16m1100460), *Contrast Independent Localization of Multiscale Problems*


### One-Dimensional Uniform-Mesh `P₁` Interpolation and `L²` Galerkin Projection

`PaperLib.NumericalAnalysis.FiniteElement.PiecewiseLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/PiecewiseLinear.lean) · 54 public theorems · 8 definitions · 966 lines

Flags: 2 formalization caveats

Reusable one-dimensional uniform-mesh piecewise-linear (`P₁`) nodal interpolation on `C(Set.Icc a b, ℝ)` and `L²`-orthogonal Galerkin projection on `MeasureTheory.Lp ℝ 2 (MeasureTheory.volume.restrict (Set.Icc a b))`:

1. **Grid & hat basis**: step `FiniteElement.p1Step`, nodes `FiniteElement.p1Node`, and hat basis `FiniteElement.p1HatFun` (`x ↦ max 0 (1 - |x - x_i| / h)`), with nonnegativity, cardinal Lagrange duality, and partition of unity.
2. **`P₁` interpolator on `C([a, b], ℝ)`**: `FiniteElement.p1InterpCLM` via `IntegralEquation.lagrangeProjectorCLM`, with nodal exactness, idempotence, norm `1`, and cell-wise `AffineMap.lineMap` formula.
3. **Modulus & sharp `C²` uniform error**: `FiniteElement.uniformModulus`, uniform convergence on `C([a, b], ℝ)`, and Rolle-theorem `h² / 8 * M` bound `FiniteElement.norm_sub_p1InterpCLM_le_sq` with exact sharpness witness on `[-1, 1]`.
4. **`L²([a, b])` `P₁` Galerkin projection**: dense injective embedding `FiniteElement.continuousToL2Icc`, `(n + 1)`-dimensional subspace `FiniteElement.p1L2Submodule`, orthogonal projector `FiniteElement.p1OrthProjCLM` (`‖p1OrthProjCLM‖ = 1`), minimization, modulus and `C²` quadratic `L²` error bounds, and strong convergence on all of `L²([a, b])`.

**Main declarations**

- `FiniteElement.p1Step`, `FiniteElement.p1Node`, `FiniteElement.p1HatFun`, `FiniteElement.p1HatFun_nonneg`, `FiniteElement.isCardinalLagrangeBasis_p1HatFun`, `FiniteElement.sum_p1HatFun_eq_one`.
- `FiniteElement.p1InterpCLM`, `FiniteElement.p1InterpCLM_def`, `FiniteElement.p1InterpCLM_apply_node`, `FiniteElement.p1InterpCLM_comp_self`, `FiniteElement.norm_p1InterpCLM_eq_one`, `FiniteElement.p1InterpCLM_eq_lineMap`.
- `FiniteElement.uniformModulus`, `FiniteElement.uniformModulus_def`, `FiniteElement.uniformModulus_nonneg`, `FiniteElement.tendsto_uniformModulus_zero`, `FiniteElement.norm_sub_p1InterpCLM_le_uniformModulus`, `FiniteElement.tendsto_p1InterpCLM`, `FiniteElement.abs_sub_lineMap_le_of_iteratedDeriv_two`, `FiniteElement.norm_sub_p1InterpCLM_le_sq`, `FiniteElement.norm_sub_p1InterpCLM_le_sq_of_contDiffOn`, `FiniteElement.norm_sub_p1InterpCLM_sq_sharp_witness`.
- `FiniteElement.continuousToL2Icc`, `FiniteElement.opNorm_continuousToL2Icc_le`, `FiniteElement.norm_continuousToL2Icc_le`, `FiniteElement.continuousToL2Icc_injective`, `FiniteElement.denseRange_continuousToL2Icc`, `FiniteElement.p1L2Submodule`, `FiniteElement.finiteDimensional_p1L2Submodule`, `FiniteElement.finrank_p1L2Submodule`, `FiniteElement.nontrivial_p1L2Submodule`, `FiniteElement.p1OrthProjCLM`, `FiniteElement.p1OrthProjCLM_def`, `FiniteElement.norm_p1OrthProjCLM_eq_one`, `FiniteElement.norm_sub_p1OrthProjCLM_le`, `FiniteElement.norm_sub_p1OrthProjCLM_le_uniformModulus`, `FiniteElement.tendsto_p1OrthProjCLM`, `FiniteElement.norm_sub_p1OrthProjCLM_le_sq`, `FiniteElement.norm_sub_p1OrthProjCLM_le_sq_of_contDiffOn`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*; [Larson & Bengzon 2013](https://doi.org/10.1007/978-3-642-33287-6), *The Finite Element Method: Theory, Implementation, and Applications*


### Piola Pushforwards, Reference Cell Symmetries, and Sub-Entity Transformation Matrices

`PaperLib.NumericalAnalysis.FiniteElement.Piola` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/Piola.lean) · 119 public theorems · 15 definitions · 945 lines

This module develops finite-element nodal dual pairs and their equivalence with Ciarlet unisolvency (`Submodule.IsUnisolvent`), matrix actions on basis tuples and contravariantly functorial sub-entity transformation matrices (with finite-order inverse and transpose-inverse identities), bundled linear identity, covariant, and contravariant Piola pushforward operators with tangential and normal-flux preservation, and canonical reference finite element polytopes with affine symmetry generators and dihedral group relations.

**Main declarations**

- `FiniteElement.IsNodalDualPair`, `FiniteElement.IsNodalDualPair.linearIndependent`, `FiniteElement.IsNodalDualPair.eq_sum_of_mem_span`, `FiniteElement.IsNodalDualPair.isUnisolvent_span`, `FiniteElement.isNodalDualPair_nodalBasis`, `FiniteElement.isUnisolvent_iff_exists_isNodalDualPair_span`.
- `FiniteElement.matrixActTuple`, `FiniteElement.subEntityTransformMatrix`, `FiniteElement.matrixActTuple_subEntityTransformMatrix`, `FiniteElement.subEntityTransformMatrix_comp`, `FiniteElement.subEntityTransformMatrix_pow`, `FiniteElement.mul_pow_sub_one_eq_one_of_pow_eq_one`, `FiniteElement.pow_sub_one_mul_eq_one_of_pow_eq_one`, `FiniteElement.isUnit_of_pow_eq_one`, `FiniteElement.inv_eq_pow_sub_one_of_pow_eq_one`, `FiniteElement.transpose_mul_transpose_pow_sub_one_of_pow_eq_one`, `FiniteElement.inv_transpose_eq_transpose_inv_of_pow_eq_one`, `FiniteElement.subEntityTransformMatrix_inv_eq_pow_sub_one`.
- `FiniteElement.idPushforward`, `FiniteElement.covariantPiolaPushforward`, `FiniteElement.dotProduct_covariantPiolaPushforward`, `FiniteElement.contravariantPiolaPushforward`, `FiniteElement.dotProduct_contravariantPiolaPushforward_covariantPiolaPushforward`, `FiniteElement.dotProduct_contravariantPiolaPushforward`, `FiniteElement.dotProduct_contravariantPiolaPushforward_adjugate`.
- `FiniteElement.refInterval`, `FiniteElement.refTriangle`, `FiniteElement.refQuadrilateral`, `FiniteElement.refTetrahedron`, `FiniteElement.intervalRefl`, `FiniteElement.triangleRot`, `FiniteElement.triangleRefl`, `FiniteElement.quadRot`, `FiniteElement.quadRefl`.
- `FiniteElement.exists_isNodalDualPair_fin_two`, `FiniteElement.exists_not_isNodalDualPair_fin_two`, `FiniteElement.exists_covariantPiolaPushforward_ne_idPushforward_triangleRot`.

**Sources**: [Boffi, Brezzi & Fortin 2013](https://doi.org/10.1007/978-3-642-36519-5), *Mixed Finite Element Methods and Applications*; [Ern & Guermond 2021](https://doi.org/10.1007/978-3-030-56341-7), *Finite Elements I: Approximation and Interpolation*; [Scroggs, Dokken, Richardson & Wells 2022](https://doi.org/10.1145/3524456), *Construction of Arbitrary Order Finite Element Degree-of-Freedom Maps on Polygonal and Polyhedral Cell Meshes*; [Rognes, Kirby & Logg 2009](https://doi.org/10.1137/08073901x), *Efficient Assembly of H(div) and H(curl) Conforming Finite Elements*; Ciarlet 1978, *The Finite Element Method for Elliptic Problems*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*


### Planar `P_1` Triangle Finite Elements and Discrete Surface Operators

`PaperLib.NumericalAnalysis.FiniteElement.PlanarTriangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/PlanarTriangle.lean) · 126 public theorems · 29 definitions · 1,007 lines

Flags: 3 formalization caveats

Planar `P_1` triangle finite element geometry and discrete surface mesh operators on canonical `Mathlib` types (`Fin 3 → ℝ × ℝ`, `Matrix`, `ℂ`): quarter-turn rotation, opposite edges, signed area, orientation predicates, exact `P_1` gradients with affine reproduction, generalized elliptic stiffness matrices, skew-symmetric discrete signed-area matrices and block pairings, area-weighted dual face-graph Laplacians with explicit Euler `L^2` stability under a CFL bound, and discrete edge metrics / vertex Gaussian curvature.

**Main declarations**

- `FiniteElement.PlanarTriangle.rot90`, `oppositeEdge`, `signedArea`, `IsNondegenerate`, `IsPositivelyOriented`, `unitRightTriangle`, `signedArea_eq_zero_of_eq`.
- `unnormalizedP1Grad`, `p1Grad`, `p1GradBasis`, `p1Grad_affine`, `p1Grad_dot_sub_eq`.
- `quadForm2`, `localStiffnessEntry`, `ellipticStiffnessMatrix`, `isSymm_ellipticStiffnessMatrix`, `dotProduct_ellipticStiffnessMatrix_mulVec`, `ellipticStiffnessMatrix_quadForm_nonneg`, `posSemidef_ellipticStiffnessMatrix`, `dotProduct_ellipticStiffnessMatrix_one_mulVec`.
- `localSignedAreaForm`, `localSignedAreaForm_eq_signedArea`, `localAreaEntry`, `signedAreaMatrix`, `areaBlockMatrix`, `transpose_signedAreaMatrix`, `isSymm_areaBlockMatrix`, `dotProduct_areaBlockMatrix_signedAreaMatrix`.
- `dualLaplacian`, `dualLaplacianComplex`, `dualDirichletEnergy`, `dualDirichletEnergyComplex`, `dualEulerStep`, `dualEulerIter`, `dualEulerStepComplex`, `dualEulerIterComplex`, `sum_area_mul_dualLaplacian_eq_zero`, `sum_area_mul_mul_dualLaplacian_eq_neg_energy`, `sum_area_mul_dualEulerIterComplex_eq`, `sum_area_mul_norm_sq_dualEulerStepComplex`, `sum_area_mul_norm_sq_dualEulerStepComplex_le`, `sum_area_mul_norm_sq_dualEulerIterComplex_le_of_cfl`.
- `IsDiscreteEdgeMetric`, `discreteGaussianCurvature`, `IsFlatDiscreteCurvature`, `sum_discreteGaussianCurvature_eq`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Larson & Bengzon 2013](https://doi.org/10.1007/978-3-642-33287-6), *The Finite Element Method: Theory, Implementation, and Applications*; [Pinkall & Polthier 1993](https://doi.org/10.1080/10586458.1993.10504266), *Computing Discrete Minimal Surfaces and Their Conjugates*; [Duffin 1959](https://doi.org/10.1512/iumj.1959.8.58051), *Distributed and Lumped Networks*


