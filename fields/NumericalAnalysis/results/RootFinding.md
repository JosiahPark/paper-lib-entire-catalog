# Root Finding

Area `PaperLib.NumericalAnalysis.RootFinding` of DeepMind's PaperLib: 27 modules, 1,195 public theorems, 179 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Continuation/Bordering` | 58 | Augmented Jacobians and Keller Pseudo-Arclength Bordering |
| `Continuation/FoldBranch` | 42 | Banach-Space Fold Bifurcation, Bordered Desingularization, and Turning-Point Multiplicity |
| `Core/NewtonKantorovichSecant` | 35 | Newton--Kantorovich, Secant, and Halley Root-Finding Convergence Theory |
| `HalleyIteration` | 17 | Halley's Root-Finding Iteration and Local Cubic Convergence |
| `HomotopyContinuation/Basic` | 79 | Convex Homotopy Continuation, Arclength Curvature, and Euler Tangent Predictor Bounds |
| `HomotopyContinuation/NewtonTraceability` | 117 | Newton Iteration, Tangent Traceability Radii, and Safeguarded Monotone Correctors |
| `HouseholderSquareRoot` | 29 | Higher-Order Householder Iteration for Square Roots and Signed Chebyshev Polynomials |
| `ITP/Basic` | 65 | ITP Root-Finding Method: Core Step, Invariants, and Minmax Bounds |
| `ITP/Convergence` | 18 | ITP Root-Finding Method: Global Convergence, Superlinear Contraction, and Complexity |
| `IntervalNewton/Basic` | 117 | Midpoint-Radius Geometry, Zero-Avoiding Division, and Interval Extensions |
| `IntervalNewton/MooreNewton` | 54 | The Moore–Newton Interval Operator and Certified Zero Enclosure |
| `IntervalNewton/MultipointOrder` | 34 | Convergence Orders of Classical Newton, Two-Step Newton, and King--Ostrowski Solvers |
| `JetAsymptotics` | 64 | Asymptotic Taylor Jets and Local Convergence Order |
| `KantorovichAberthDurand/KantorovichSecantAberth` | 25 | Newton--Kantorovich, Secant, Halley, Durand--Kerner, and Aberth--Ehrlich Root-Finding |
| `ModifiedShawTraub` | 28 | Modified Shaw–Traub Triangular Polynomial and Derivative Evaluation |
| `Multisection/Basic` | 51 | General $N$-Section Root-Finding on Compact Intervals |
| `Multisection/BisectionRatio` | 31 | Error-Bound Linear Convergence and Cheng--Lu Bisection Ratio Analysis |
| `SchroederBranch` | 85 | Schröder Root Branches and Multiple-Zero Cofactor Calculus |
| `SchroederThreePoint` | 36 | Multiple-Zero Three-Point Schröder Root-Ratio Transfer |
| `SimultaneousHorner` | 33 | Horner Polynomial Derivatives and Simultaneous Synthetic-Division Horner Evaluation |
| `Steffensen/Basic` | 60 | Derivative-Free Steffensen Solvers, Memory Acceleration, and Polyak Steps |
| `Steffensen/Convergence` | 16 | Scalar Convergence and Derivative Analysis of Steffensen and Memory-Accelerated Methods |
| `Steffensen/NormBounds` | 13 | Local Lipschitz, Taylor, Divided-Difference, and Contraction Bounds |
| `Steffensen/OrderEstimator` | 10 | Approximated Computational Order of Convergence (ACOC) |
| `Steffensen/SystemConvergence` | 2 | Multidimensional Convergence of Steffensen and Polyak–Steffensen Methods |
| `ThreePoint` | 16 | Two-Weight Three-Point Simple-Zero Multipoint Root-Finding Methods |
| `TwoPoint` | 60 | Two-Point Multipoint Root-Finding Methods and Schröder Root-Ratio Transfer |

### Augmented Jacobians and Keller Pseudo-Arclength Bordering

`PaperLib.NumericalAnalysis.RootFinding.Continuation.Bordering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/Continuation/Bordering.lean) · 58 public theorems · 11 definitions · 1,361 lines

This module develops the functional-analytic and linear-algebraic foundations of Keller's pseudo-arclength continuation and bordering theory for parameter-dependent equations `F(u, λ) = 0` on real normed, Banach, and Hilbert spaces:

1. Parameter-augmented Jacobians `PaperLib.Bifurcation.augmentedJacobian A b : E × ℝ →L[ℝ] G` sending `(v, μ) ↦ A v + μ • b`, with exact kernel/range decompositions, Banach-space Fredholm index shift `(augmentedJacobian A b).index = A.index + 1`, the index-zero regular/fold dichotomy, finite-dimensional `EuclideanSpace ℝ (Fin N)` rank-`N` / 1D-nullspace specializations (plus the `N = 2`, `A = 0`, `b = e₀` sharpness counterexample), and Keller's simple-singular 2D-nullspace identity;
2. Keller's pseudo-arclength continuation map `PaperLib.Bifurcation.pseudoArclengthMap` and bordered linear operator `PaperLib.Bifurcation.borderedJacobian`, their Fréchet derivative bridge, Fredholm index preservation `(borderedJacobian A b du₀ dlam₀).index = A.index`, **Keller's Bordering Nonsingularity Theorem**, orientation-preserving tangent updates, regular Schur-complement bordering solves, and the higher-nullity / bifurcation **singular converse**;
3. Explicit finite- and infinite-dimensional regular, turning-point fold, and singular witnesses on `EuclideanSpace ℝ (Fin 2)` and `lp (fun _ : ℕ ↦ ℝ) 2`.

**Main declarations**

- `PaperLib.Bifurcation.augmentedJacobian`, `PaperLib.Bifurcation.isFredholm_augmentedJacobian`, `PaperLib.Bifurcation.index_augmentedJacobian`, `PaperLib.Bifurcation.finrank_ker_eq_one_and_range_augmentedJacobian_eq_top_iff`, `PaperLib.Bifurcation.finrank_range_augmentedJacobian_euclidean_eq_iff`, `PaperLib.Bifurcation.augmentedJacobian_zero_euclidean_fin_two_sharpness`, `PaperLib.Bifurcation.finrank_ker_augmentedJacobian_eq_two_iff`.
- `PaperLib.Bifurcation.pseudoArclengthMap`, `PaperLib.Bifurcation.borderedJacobian`, `PaperLib.Bifurcation.hasStrictFDerivAt_pseudoArclengthMap`, `PaperLib.Bifurcation.hasFDerivAt_pseudoArclengthMap`, `PaperLib.Bifurcation.isFredholm_borderedJacobian`, `PaperLib.Bifurcation.index_borderedJacobian`, `PaperLib.Bifurcation.isInvertible_borderedJacobian_iff`, `PaperLib.Bifurcation.borderedJacobian_tangent_update`, `PaperLib.Bifurcation.isInvertible_borderedJacobian_iff_schur_ne_zero`, `PaperLib.Bifurcation.borderedJacobian_eq_iff_schur_solve`, `PaperLib.Bifurcation.ker_borderedJacobian_ne_bot_of_singular`.
- `PaperLib.Bifurcation.planarCoordProjOne`, `PaperLib.Bifurcation.planarQuadraticFoldMap`, `PaperLib.Bifurcation.isInvertible_borderedJacobian_planar_regular`, `PaperLib.Bifurcation.l2CoordProj`, `PaperLib.Bifurcation.l2FoldOperator`, `PaperLib.Bifurcation.l2CorankTwoOperator`, `PaperLib.Bifurcation.isInvertible_borderedJacobian_l2_regular`.

**Literature-linked results**

- *theorem, exact match* — Fredholm index and nullity dichotomies for augmentedJacobian according to d_lambda F in range(d_u F), and Keller's bordering theorem characterizing linear isomorphism of borderedJacobian. (58 declarations; Allgower & Georg 2003; Crandall & Rabinowitz 1971; Ortega & Rheinboldt 2000)

**Sources**: [Allgower & Georg 2003](https://doi.org/10.1137/1.9780898719154), *Introduction to Numerical Continuation Methods*; [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*


### Banach-Space Fold Bifurcation, Bordered Desingularization, and Turning-Point Multiplicity

`PaperLib.NumericalAnalysis.RootFinding.Continuation.FoldBranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/Continuation/FoldBranch.lean) · 42 public theorems · 6 definitions · 1,458 lines

Analytical and operator-theoretic theory of codimension-one fold (saddle-node / turning-point) bifurcations for nonlinear parameter-dependent equations $F(u, \lambda) = 0$ on real Banach and Hilbert spaces $E$ and $Y$:

1. Fold-point predicate `PaperLib.Bifurcation.IsFoldPointAt`, Hilbert-space adjoint-kernel characterization `PaperLib.Bifurcation.isFoldPointAt_hilbert_iff`, existence and uniqueness of kernel and cokernel dual functionals `PaperLib.Bifurcation.IsFoldPointAt.exists_ker_and_coker_functionals`, and higher-order fold curve predicate `PaperLib.Bifurcation.IsFoldOfOrder`;
2. Invertibility of Keller's bordered desingularization operator `PaperLib.Bifurcation.isInvertible_kellerBorderedOp` and the Banach-space fold continuation and Hessian expansion theorem `PaperLib.Bifurcation.exists_banach_fold_branch` with explicit quadratic jets and uniform $O(|s|^3)$ Taylor remainder bounds;
3. Simple quadratic fold predicate `PaperLib.Bifurcation.IsSimpleQuadraticFoldAt`, equivalence with nonvanishing quadratic fold curvature $C_2 \ne 0$, and subcritical and supercritical local solution-multiplicity theorems (`0`, `1`, `2` solutions across the turning point);
4. Concrete infinite-dimensional $\ell^2(\mathbb{N})$ quadratic fold benchmarks and cubic order-$3$ fold sharpness witnesses.

**Main declarations**

- `PaperLib.Bifurcation.IsFoldPointAt`, `PaperLib.Bifurcation.isFoldPointAt_def`, `PaperLib.Bifurcation.isFoldPointAt_iff`, `PaperLib.Bifurcation.IsFoldPointAt.differentiableAt`, `PaperLib.Bifurcation.isFoldPointAt_hilbert_iff`, `PaperLib.Bifurcation.IsFoldPointAt.exists_ker_and_coker_functionals`, `PaperLib.Bifurcation.IsFoldPointAt.ker_eq_range_of_range_le_ker`.
- `PaperLib.Bifurcation.IsFoldOfOrder`, `PaperLib.Bifurcation.isFoldOfOrder_def`, `PaperLib.Bifurcation.isFoldOfOrder_iff`, `PaperLib.Bifurcation.IsFoldOfOrder.contDiffAt`, `PaperLib.Bifurcation.isFoldOfOrder_two_iff`, `PaperLib.Bifurcation.IsFoldOfOrder.eq_of_isFoldOfOrder`.
- `PaperLib.Bifurcation.kellerBorderedOp`, `PaperLib.Bifurcation.isInvertible_kellerBorderedOp`, `PaperLib.Bifurcation.exists_banach_fold_branch`.
- `PaperLib.Bifurcation.IsSimpleQuadraticFoldAt`, `PaperLib.Bifurcation.isSimpleQuadraticFoldAt_def`, `PaperLib.Bifurcation.isSimpleQuadraticFoldAt_iff`, `PaperLib.Bifurcation.IsSimpleQuadraticFoldAt.contDiffAt`, `PaperLib.Bifurcation.isSimpleQuadraticFoldAt_iff_notMem_range`, `PaperLib.Bifurcation.isSimpleQuadraticFoldAt_iff_c2_ne_zero`, `PaperLib.Bifurcation.exists_supercritical_fold_multiplicity`, `PaperLib.Bifurcation.exists_subcritical_fold_multiplicity`.
- `PaperLib.Bifurcation.l2FoldMap`, `PaperLib.Bifurcation.isFoldPointAt_l2FoldMap`, `PaperLib.Bifurcation.isSimpleQuadraticFoldAt_l2FoldMap_iff`, `PaperLib.Bifurcation.isSimpleQuadraticFoldAt_l2FoldMap_half`, `PaperLib.Bifurcation.isSimpleQuadraticFoldAt_l2FoldMap_one`, `PaperLib.Bifurcation.isFoldOfOrder_three_cube`, `PaperLib.Bifurcation.not_isFoldOfOrder_two_cube`.

**Literature-linked results**

- *theorem, exact match* — Fredholm index-zero and 1D kernel/cokernel characterizations of IsFoldPointAt, topological isomorphism of kellerBorderedOp at fold points, and quadratic turning-point nondegeneracy. (42 declarations; Crandall & Rabinowitz 1971; Allgower & Georg 2003)

**Sources**: [Allgower & Georg 2003](https://doi.org/10.1137/1.9780898719154), *Introduction to Numerical Continuation Methods*; [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*


### Newton--Kantorovich, Secant, and Halley Root-Finding Convergence Theory

`PaperLib.NumericalAnalysis.RootFinding.Core.NewtonKantorovichSecant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/Core/NewtonKantorovichSecant.lean) · 35 public theorems · 11 definitions · 1,491 lines

Quantitative semilocal and local convergence theory for three classical root-finding methods under standard Lean axioms:

1. **Kantorovich scalar majorant calculus**: `kantorovichMajorant`, `kantorovichMajorantDeriv`, `kantorovichMinorRoot`, `kantorovichMajorRoot`, `kantorovichMajorantSeq`, exact linear ($h=1/2$) and Gragg--Tapia ($h<1/2$) error formulas, and $t^* - t_k \le (\beta L 2^k)^{-1}(2h)^{2^k}$.
2. **Banach-space Newton--Kantorovich**: `newtonKantorovich_semilocal_convergence`, `newtonKantorovich_uniqueness_ball`, and `newtonKantorovich_uniqueness_closedBall_of_eq_half`.
3. **Secant method**: `secantStep`, `secantIter`, and `secant_goldenRatio_superlinear_order`.
4. **Halley's method**: `halleyStep`, `halleyIter`, and `halley_cubic_local_convergence`.
5. **Concrete non-degenerate witnesses** on real quadratic polynomials.

**Public declarations** (extracted from source; the module docstring lists none)

`kantorovichMajorant`, `kantorovichMajorant_def`, `kantorovichMajorantDeriv`, `kantorovichMajorantDeriv_def`, `kantorovichMinorRoot`, `kantorovichMinorRoot_def`, `kantorovichMajorRoot`, `kantorovichMajorRoot_def`, `kantorovichMajorantSeq`, `kantorovichMajorantSeq_zero`, `kantorovichMajorantSeq_succ`, `hasDerivAt_kantorovichMajorant`, `kantorovichMajorant_roots`, `kantorovichMajorantSeq_of_eta_zero`, `kantorovichMajorantSeq_lt_minorRoot`, `kantorovichMajorantSeq_le_minorRoot`, `mul_kantorovichMajorantSeq_lt_one`, `kantorovichMajorantSeq_nonneg`, `kantorovichMajorantSeq_mono`, `kantorovichMajorant_seq_succ_eq`, `kantorovichMajorRoot_sub_seq_succ`, `kantorovichMinorRoot_sub_seq_of_eq_half`, `kantorovichMinorRoot_sub_seq_of_lt_half`, `kantorovichMinorRoot_sub_seq_le`, `tendsto_kantorovichMajorantSeq`, `newtonKantorovich_semilocal_convergence`, `newtonKantorovich_uniqueness_ball`, `newtonKantorovich_uniqueness_closedBall_of_eq_half`, `secantStep`, `secantStep_def`, `secantIter`, `secantIter_zero`, `secantIter_one`, `secantIter_add_two`, `secant_goldenRatio_superlinear_order`, `halleyStep`, `halleyStep_def`, `halleyIter`, `halleyIter_zero`, `halleyIter_succ` …

**Literature-linked results**

- *theorem, exact match* — Semilocal Newton-Kantorovich existence and uniqueness-ball theorems, superlinear golden-ratio convergence of the secant method, and cubic local convergence of Halley's method. (4 declarations; Ortega & Rheinboldt 2000; Ostrowski 1973; Dennis & Schnabel 1996)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Dennis & Schnabel 1996](https://doi.org/10.1137/1.9781611971200), *Numerical Methods for Unconstrained Optimization and Nonlinear Equations*; [Ostrowski 1973](https://openalex.org/W1550563201), *Solution of Equations in Euclidean and Banach Spaces*


### Halley's Root-Finding Iteration and Local Cubic Convergence

`PaperLib.NumericalAnalysis.RootFinding.HalleyIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/HalleyIteration.lean) · 17 public theorems · 3 definitions · 423 lines

This module defines Halley's third-order root-finding iteration generically over fields, normed fields, and univariate polynomials, and proves its local cubic convergence and strict order-`3` sharpness around simple `C^3` zeros under standard Lean axioms by building on `PaperLib.NumericalAnalysis.RootFinding.Core.NewtonKantorovichSecant`:

1. **Halley update maps (`halleyEvalStep`, `halleyStep`, `halleyPolyStep`)**: generic rational step $r \mapsto r - 2 d_1 v / (2 d_1^2 - d_2 v)$ over any field, scalar analytic specialization `halleyStep f x`, univariate polynomial specialization `halleyPolyStep p r`, and exact agreement `halleyPolyStep_eq_halleyStep`.
2. **Scalar step monotonicity inequalities**: `halleyEvalStep_gt_self` and `halleyEvalStep_lt_self` over linearly ordered fields.
3. **Local cubic convergence (`halleyStep_eq_rootFinding`, `halleyStep_cubic_local_convergence`, `halleyStep_isBigO_cubic`, `exists_ball_iterate_tendsto_halleyStep`)**: bridge to `NumericalAnalysis.RootFinding.halley_cubic_local_convergence`, cubic `O((x - α)^3)` error bound, local ball invariance and cubic iterate contraction around simple `C^3` zeros on `ℝ`, and strict order-`3` sharpness on `x^2 - 1` at `α = 1` (`halleyStep_cubic_witness`, `not_isBigO_four_halleyStep_witness`).

**Main declarations**

- `NumericalAnalysis.halleyEvalStep`, `NumericalAnalysis.halleyEvalStep_def`, `NumericalAnalysis.halleyEvalStep_apply`, `NumericalAnalysis.halleyEvalStep_zero`, `NumericalAnalysis.halleyEvalStep_gt_self`, `NumericalAnalysis.halleyEvalStep_lt_self`.
- `NumericalAnalysis.halleyStep`, `NumericalAnalysis.halleyStep_def`, `NumericalAnalysis.halleyStep_apply`, `NumericalAnalysis.halleyStep_of_map_eq_zero`.
- `NumericalAnalysis.halleyPolyStep`, `NumericalAnalysis.halleyPolyStep_def`, `NumericalAnalysis.halleyPolyStep_apply`, `NumericalAnalysis.halleyPolyStep_eq_halleyStep`.
- `NumericalAnalysis.halleyStep_eq_rootFinding`, `NumericalAnalysis.halleyStep_cubic_local_convergence`, `NumericalAnalysis.halleyStep_isBigO_cubic`, `NumericalAnalysis.exists_ball_iterate_tendsto_halleyStep`, `NumericalAnalysis.halleyStep_cubic_witness`, `NumericalAnalysis.not_isBigO_four_halleyStep_witness`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of polynomial and derivative Halley steps, local cubic convergence, and explicit sharpness witness ruling out fourth-order convergence. (4 declarations; Scavo & Thoo 1995; Gander 1985)

**Sources**: [Traub 1964](https://openalex.org/W7019992027), *Iterative Methods for the Solution of Equations*; [Householder 1970](https://openalex.org/W1568760617), *The Numerical Treatment of a Single Nonlinear Equation*; [Scavo & Thoo 1995](https://doi.org/10.1080/00029890.1995.12004594), *On the Geometry of Halley's Method*; [Gander 1985](https://doi.org/10.1080/00029890.1985.11971554), *On Halley's Iteration Method*


### Convex Homotopy Continuation, Arclength Curvature, and Euler Tangent Predictor Bounds

`PaperLib.NumericalAnalysis.RootFinding.HomotopyContinuation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/HomotopyContinuation/Basic.lean) · 79 public theorems · 9 definitions · 943 lines

Coordinate-free analytical infrastructure for homotopy continuation and first-order Euler tangent predictor--corrector curve tracing on real modules, normed spaces, and inner product spaces:

- Convex and additive-regularization homotopy maps (`convexHomotopy`, `additiveHomotopy`) and their zero locus over `[0, 1]` (`homotopySolutionSet`), including endpoint reductions at `λ = 0` and `λ = 1`, stationary common-zero segments, reflection symmetry `λ ↦ 1 - λ`, and linear map / equivalence equivariance.
- State-space continuation Jacobians (`homotopyStateJacobian`), chain-rule differentiation of composite residuals along parameterized curves (`hasDerivAt_convexHomotopy_comp`), the implicit tangent equation (`homotopyStateJacobian_eq_of_eventually_zero`), and absence of simple turning/fold bifurcations (`lam_deriv_ne_zero_of_injective_jacobian`) together with the explicit inverse-Jacobian tangent formula (`state_deriv_eq_symm_of_equiv_jacobian`).
- Unit-speed arclength parameterizations (`IsUnitSpeedOn`), total curve curvature (`curveCurvature`), first-order Euler tangent predictors (`tangentPredictor`), velocity-- acceleration orthogonality (`inner_deriv_secondDeriv_eq_zero`), Hahn--Banach quadratic state error bounds (`norm_sub_tangentPredictor_le`), uniform arclength step scaling, Lipschitz and direct $C^2$ Taylor tangent-ray homotopy residual bounds, and curvature--basin admissible predictor step bounds on `WithLp 2 (E × ℝ)` (`fst_tangentPredictor_mem_closedBall`).
- Canonical zero-curvature affine-line and positive-curvature circular-arc benchmarks (`affineLine`, `circleArc`).

**Main declarations**

- `PaperLib.NumericalAnalysis.HomotopyContinuation.convexHomotopy`, `PaperLib.NumericalAnalysis.HomotopyContinuation.additiveHomotopy`, `PaperLib.NumericalAnalysis.HomotopyContinuation.additiveHomotopy_eq_convexHomotopy`, `PaperLib.NumericalAnalysis.HomotopyContinuation.homotopySolutionSet`.
- `PaperLib.NumericalAnalysis.HomotopyContinuation.homotopyStateJacobian`, `PaperLib.NumericalAnalysis.HomotopyContinuation.hasDerivAt_convexHomotopy_comp`, `PaperLib.NumericalAnalysis.HomotopyContinuation.homotopyStateJacobian_eq_of_eventually_zero`, `PaperLib.NumericalAnalysis.HomotopyContinuation.lam_deriv_ne_zero_of_injective_jacobian`, `PaperLib.NumericalAnalysis.HomotopyContinuation.state_deriv_eq_symm_of_equiv_jacobian`.
- `PaperLib.NumericalAnalysis.HomotopyContinuation.IsUnitSpeedOn`, `PaperLib.NumericalAnalysis.HomotopyContinuation.curveCurvature`, `PaperLib.NumericalAnalysis.HomotopyContinuation.tangentPredictor`, `PaperLib.NumericalAnalysis.HomotopyContinuation.inner_deriv_secondDeriv_eq_zero`, `PaperLib.NumericalAnalysis.HomotopyContinuation.norm_sub_tangentPredictor_le`, `PaperLib.NumericalAnalysis.HomotopyContinuation.norm_sub_tangentPredictor_le_of_contDiffOn`, `PaperLib.NumericalAnalysis.HomotopyContinuation.norm_sub_tangentPredictor_div_nat_le`, `PaperLib.NumericalAnalysis.HomotopyContinuation.norm_apply_tangentPredictor_le_of_lipschitzOn`, `PaperLib.NumericalAnalysis.HomotopyContinuation.norm_fderiv_apply_secondDeriv_le`, `norm_apply_tangentPredictor_le_of_norm_fderiv_fderiv_le` (in `PaperLib.NumericalAnalysis.HomotopyContinuation`), `PaperLib.NumericalAnalysis.HomotopyContinuation.fst_tangentPredictor_mem_closedBall`, `PaperLib.NumericalAnalysis.HomotopyContinuation.abs_div_nat_le_sqrt_of_ceil_le`.
- `PaperLib.NumericalAnalysis.HomotopyContinuation.affineLine`, `PaperLib.NumericalAnalysis.HomotopyContinuation.isUnitSpeedOn_affineLine`, `PaperLib.NumericalAnalysis.HomotopyContinuation.curveCurvature_affineLine`, `PaperLib.NumericalAnalysis.HomotopyContinuation.tangentPredictor_affineLine_exact`, `PaperLib.NumericalAnalysis.HomotopyContinuation.circleArc`, `PaperLib.NumericalAnalysis.HomotopyContinuation.isUnitSpeedOn_circleArc`, `PaperLib.NumericalAnalysis.HomotopyContinuation.curveCurvature_circleArc`.

**Sources**: [Allgower & Georg 2003](https://doi.org/10.1137/1.9780898719154), *Introduction to Numerical Continuation Methods*; [Sommese & Wampler 2005](https://doi.org/10.1142/5763), *The Numerical Solution of Systems of Polynomials Arising in Engineering and Science*; [Rheinboldt 1998](https://doi.org/10.1137/1.9781611970012), *Methods for Solving Systems of Nonlinear Equations*; [Li 1997](https://doi.org/10.1017/s0962492900002749), *Numerical solution of multivariate polynomial systems by homotopy continuation methods*


### Newton Iteration, Tangent Traceability Radii, and Safeguarded Monotone Correctors

`PaperLib.NumericalAnalysis.RootFinding.HomotopyContinuation.NewtonTraceability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/HomotopyContinuation/NewtonTraceability.lean) · 117 public theorems · 15 definitions · 1,008 lines

Flags: 1 formalization caveat

Analytical theory of operator and scalar Newton correctors, tangent predictor convergence radii and normalized progress metrics along homotopy continuation paths, global monotone convergence of scalar Newton's method on convex and concave equations versus S-shaped inflection cycling, and Appleyard step-chopping with box-clamping safeguards.

**Main declarations**

- `PaperLib.NumericalAnalysis.HomotopyContinuation.newtonOpStep`, `PaperLib.NumericalAnalysis.HomotopyContinuation.newtonOpIter`, `PaperLib.NumericalAnalysis.HomotopyContinuation.ConvergesNewtonOpToRoot`: operator-level Newton step, iterates, and root-convergence predicate on normed spaces, with closed-ball and linearized contraction theorems (`convergesNewtonOpToRoot_of_contraction`, `convergesNewtonOpToRoot_of_norm_id_sub_comp_le`).
- `PaperLib.NumericalAnalysis.HomotopyContinuation.scalarNewtonStep`, `PaperLib.NumericalAnalysis.HomotopyContinuation.scalarNewtonIter`, `PaperLib.NumericalAnalysis.HomotopyContinuation.ConvergesScalarNewtonToRoot`: scalar Newton map, iterates, and root-convergence predicate on `ℝ`.
- `PaperLib.NumericalAnalysis.HomotopyContinuation.admissibleStepSet`, `PaperLib.NumericalAnalysis.HomotopyContinuation.maxPredictorStep`, `PaperLib.NumericalAnalysis.HomotopyContinuation.normalizedConvMetric`, `PaperLib.NumericalAnalysis.HomotopyContinuation.signedConvMetric`, `PaperLib.NumericalAnalysis.HomotopyContinuation.literalConvRatio`: admissible tangent step set `𝒜(s)`, longest step size `r(s)`, and normalized versus signed/literal progress ratios toward `λ = 0`.
- `PaperLib.NumericalAnalysis.HomotopyContinuation.tendsto_scalarNewtonIter_of_convexOn`, `PaperLib.NumericalAnalysis.HomotopyContinuation.tendsto_scalarNewtonIter_of_concaveOn`, `PaperLib.NumericalAnalysis.HomotopyContinuation.sShapedFluxWitness`: global monotone scalar Newton convergence on convex/concave equations versus period-`2` cycling on `g(x) = x / √(1 + x²)`.
- `PaperLib.NumericalAnalysis.HomotopyContinuation.chopStep`, `PaperLib.NumericalAnalysis.HomotopyContinuation.clampInterval`, `PaperLib.NumericalAnalysis.HomotopyContinuation.safeguardedUpdate`: maximum-step Appleyard damping, `1`-Lipschitz interval projection onto `[a, b]`, and non-expansive safeguarded updates.

**Sources**: [Allgower & Georg 2003](https://doi.org/10.1137/1.9780898719154), *Introduction to Numerical Continuation Methods*; [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Deuflhard 2011](https://doi.org/10.1007/978-3-642-23899-4), *Newton Methods for Nonlinear Problems: Affine Invariance and Adaptive Algorithms*; [Keller 1978](https://doi.org/10.1016/b978-0-12-208360-0.50009-7), *Global Homotopies and Newton Methods*


### Higher-Order Householder Iteration for Square Roots and Signed Chebyshev Polynomials

`PaperLib.NumericalAnalysis.RootFinding.HouseholderSquareRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/HouseholderSquareRoot.lean) · 29 public theorems · 4 definitions · 649 lines

Develops the arbitrary-order Householder rational iteration for `f(x) = x^2 - N`, its closed-form expressions in terms of Chebyshev polynomials of all four kinds, and its algebraic equivalence with parity-signed Chebyshev evaluation on generalized Pell solutions, all verified under standard Lean axioms.

**Main declarations**

- Derivative denominator and numerator polynomials: `NumericalAnalysis.householderDenPoly`, `NumericalAnalysis.householderNumPoly`, `NumericalAnalysis.householderDenPolyX`, `NumericalAnalysis.eval_householderDenPolyX`, `NumericalAnalysis.householderDenPolyX_deriv`, `NumericalAnalysis.x_mul_denPoly_sub_eq_numPoly`, `NumericalAnalysis.householderDenPoly_add_four`, `NumericalAnalysis.householderNumPoly_add_four`.
- Chebyshev closed forms: `NumericalAnalysis.householderDenPoly_two_mul`, `NumericalAnalysis.householderNumPoly_two_mul`, `NumericalAnalysis.householderNumPoly_two_mul_add_one`, `NumericalAnalysis.householderDenPoly_two_mul_add_one`.
- Higher-order Householder step and Pell–Chebyshev equivalence: `NumericalAnalysis.iteratedDeriv_inv_sub_sq`, `NumericalAnalysis.householderStep`, `NumericalAnalysis.householderStep_def`, `NumericalAnalysis.householderStep_eq_div`, `NumericalAnalysis.householderStep_eq_chebyshev_even`, `NumericalAnalysis.householderStep_eq_chebyshev_odd`, `NumericalAnalysis.householderStep_pell_eq_signedChebyshev`, `NumericalAnalysis.householderStep_one_eq_newton`, `NumericalAnalysis.householderStep_two_eq_halley`, `NumericalAnalysis.householderSquareRoot_witness`.

**Literature-linked results**

- *theorem, exact match* — Closed-form rational and Chebyshev-polynomial expressions for Householder square-root iteration and recovery of Newton (d = 1) and Halley (d = 2) methods. (5 declarations; Householder 1970; Mason & Handscomb 2002)

**Sources**: [Householder 1970](https://openalex.org/W1568760617), *The Numerical Treatment of a Single Nonlinear Equation*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Hansen & Patrick 1976](https://doi.org/10.1007/bf01396176), *A family of root finding methods*


### ITP Root-Finding Method: Core Step, Invariants, and Minmax Bounds

`PaperLib.NumericalAnalysis.RootFinding.ITP.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/ITP/Basic.lean) · 65 public theorems · 9 definitions · 1,198 lines

Flags: 1 formalization caveat

This module formalizes the core bracketing step, invariants, and worst-case minmax complexity bounds of the Interpolate--Truncate--Project (ITP) scalar root-finding method (Oliveira and Takahashi, 2020) on compact real intervals $[a, b]$:

- **Interpolation (`PaperLib.NumericalAnalysis.itpRegulaFalsi`)**: total-value-guarded Regula Falsi point via `Optimization.secantStep` (defaulting to the midpoint when $f(a) = f(b)$), with algebraic sign and scale invariance, exact affine root recovery, and open/closed bracket containment.
- **Truncation (`PaperLib.NumericalAnalysis.itpTruncate`)**: overshoot perturbation toward the midpoint bounded by $\delta = \kappa_1 (b - a)^{\kappa_2}$, with exact midpoint-distance formulas and bracket containment.
- **Projection (`PaperLib.NumericalAnalysis.itpProject`)**: clamping onto the minmax ball $[x_{\mathrm{mid}} - r_+, x_{\mathrm{mid}} + r_+]$ with $r_+ = \max(r, 0)$, with exact radius bounds and bracket containment.
- **Minmax parameters & iteration (`PaperLib.NumericalAnalysis.itpMinmaxSteps`, `PaperLib.NumericalAnalysis.itpRadius`, `PaperLib.NumericalAnalysis.itpQueryPoint`, `PaperLib.NumericalAnalysis.itpStep`, `PaperLib.NumericalAnalysis.itpBracket`, `PaperLib.NumericalAnalysis.itpStopStep`)**: worst-case step count $n_{1/2} = \lceil \log_2((b - a)/\mu) \rceil$, dynamic projection radius $r_k = (\mu/2) 2^{n_{\max} - k} - (b_k - a_k)/2$, bracket updates, invariants, strict sign-change or exact-root preservation, exponential width bound $b_k - a_k \le \mu 2^{n_{\max} - k}$, minmax worst-case termination in at most $n_{1/2} + \lceil n_0 \rceil$ steps (and $n_{1/2}$ when $n_0 = 0$), intermediate-value root containment, and concrete linear witnesses on $f(x) = x - 1/3$ over $[0, 1]$.

**Main declarations**

- **Regula Falsi**: `PaperLib.NumericalAnalysis.itpRegulaFalsi`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_def`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_self`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_zero_fun`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_eq_secantStep`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_eq_weighted_avg`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_eq_midpoint`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_congr`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_symm`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_mem_Ioo`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_mem_Icc`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_neg`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_const_mul`, `PaperLib.NumericalAnalysis.itpRegulaFalsi_affine`.
- **Truncation & projection**: `PaperLib.NumericalAnalysis.itpTruncate`, `PaperLib.NumericalAnalysis.itpTruncate_def`, `PaperLib.NumericalAnalysis.itpTruncate_zero_left`, `PaperLib.NumericalAnalysis.itpTruncate_eq_midpoint`, `PaperLib.NumericalAnalysis.itpTruncate_midpoint`, `PaperLib.NumericalAnalysis.itpTruncate_abs_sub_midpoint_eq`, `PaperLib.NumericalAnalysis.itpTruncate_abs_sub_midpoint_le`, `PaperLib.NumericalAnalysis.itpTruncate_abs_sub_regulaFalsi_le`, `PaperLib.NumericalAnalysis.itpTruncate_mem_Icc`, `PaperLib.NumericalAnalysis.itpTruncate_mem_Ioo`, `PaperLib.NumericalAnalysis.itpProject`, `PaperLib.NumericalAnalysis.itpProject_def`, `PaperLib.NumericalAnalysis.itpProject_zero_right`, `PaperLib.NumericalAnalysis.itpProject_midpoint`, `PaperLib.NumericalAnalysis.itpProject_of_abs_le`, `PaperLib.NumericalAnalysis.itpProject_of_nonpos`, `PaperLib.NumericalAnalysis.itpProject_abs_sub_midpoint_le`, `PaperLib.NumericalAnalysis.itpProject_abs_sub_midpoint_le_abs`, `PaperLib.NumericalAnalysis.itpProject_mem_Icc`, `PaperLib.NumericalAnalysis.itpProject_mem_Ioo`.
- **Minmax parameters & iteration**: `PaperLib.NumericalAnalysis.itpMinmaxSteps`, `PaperLib.NumericalAnalysis.itpMinmaxSteps_def`, `PaperLib.NumericalAnalysis.itpMinmaxSteps_eq_logb`, `PaperLib.NumericalAnalysis.itpMinmaxSteps_of_sub_le`, `PaperLib.NumericalAnalysis.itpMinmaxSteps_lt_logb_add_one`, `PaperLib.NumericalAnalysis.b_sub_a_le_of_itpMinmaxSteps_le`, `PaperLib.NumericalAnalysis.itpRadius`, `PaperLib.NumericalAnalysis.itpRadius_def`, `PaperLib.NumericalAnalysis.itpRadius_two_mul`, `PaperLib.NumericalAnalysis.itpRadius_nonneg_iff`, `PaperLib.NumericalAnalysis.itpQueryPoint`, `PaperLib.NumericalAnalysis.itpQueryPoint_def`, `PaperLib.NumericalAnalysis.itpQueryPoint_self`, `PaperLib.NumericalAnalysis.itpQueryPoint_mem_Icc`, `PaperLib.NumericalAnalysis.itpQueryPoint_mem_Ioo`, `PaperLib.NumericalAnalysis.itpQueryPoint_abs_sub_midpoint_le`, `PaperLib.NumericalAnalysis.itpStep`, `PaperLib.NumericalAnalysis.itpStep_def`, `PaperLib.NumericalAnalysis.itpStep_of_eq_zero`, `PaperLib.NumericalAnalysis.itpStep_of_zero_lt`, `PaperLib.NumericalAnalysis.itpStep_of_lt_zero`, `PaperLib.NumericalAnalysis.itpStep_of_lt_zero_lt`, `PaperLib.NumericalAnalysis.itpStep_of_le_zero_lt`, `PaperLib.NumericalAnalysis.itpBracket`, `PaperLib.NumericalAnalysis.itpBracket_zero`, `PaperLib.NumericalAnalysis.itpBracket_succ`, `PaperLib.NumericalAnalysis.itpStopStep`, `PaperLib.NumericalAnalysis.itpStopStep_def`.
- **Invariants, minmax bounds, and root containment**: `PaperLib.NumericalAnalysis.itpBracket_invariants`, `PaperLib.NumericalAnalysis.itpBracket_nested`, `PaperLib.NumericalAnalysis.itpBracket_strict_sign_or_root`, `PaperLib.NumericalAnalysis.itpBracket_width_le_rpow`, `PaperLib.NumericalAnalysis.itpBracket_minmax_bound`, `PaperLib.NumericalAnalysis.itpBracket_minmax_bound_zero`, `PaperLib.NumericalAnalysis.itpBracket_itpStopStep_width_le`, `PaperLib.NumericalAnalysis.itpStopStep_lt_logb_add_one_of_zero`, `PaperLib.NumericalAnalysis.exists_root_mem_itpBracket`.
- **Witnesses**: `PaperLib.NumericalAnalysis.itpBracket_linear_one_step`, `PaperLib.NumericalAnalysis.itpBracket_zero_slack_bisection_eq`, `PaperLib.NumericalAnalysis.itpStopStep_zero_slack_bisection_eq`.

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Oliveira & Takahashi 2020](https://doi.org/10.1145/3423597), *An Enhancement of the Bisection Method Average Performance Preserving Minmax Optimality*


### ITP Root-Finding Method: Global Convergence, Superlinear Contraction, and Complexity

`PaperLib.NumericalAnalysis.RootFinding.ITP.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/ITP/Convergence.lean) · 18 public theorems · 2 definitions · 1,468 lines

Convergence and complexity theory of the Interpolate--Truncate--Project (ITP) scalar root-finding method (Oliveira and Takahashi, 2020) on compact real intervals $[a, b]$: unprojected ITP and its invariants, unconditional global convergence ($W_k^{\mathrm{unp}} \to 0$ and limit root existence), local quadratic Regula Falsi MVT bounds, two-step superlinear contraction for $\kappa_2 \in (1, 2]$ near a locally $C^{1,1}$ simple root, tolerance-uniform non-clipping threshold $N_*$, asymptotic $O(\log\log(1/\mu))$ worst-case-preserving complexity, a positive $C^2$ witness on $x^2 - 1/4$, and an insufficient-slack sharpness witness on $x^5 - (3/5)^5$.

**Main declarations**

- **Unprojected ITP**: `PaperLib.NumericalAnalysis.itpUnprojStep`, `PaperLib.NumericalAnalysis.itpUnprojStep_def`, `PaperLib.NumericalAnalysis.itpUnprojBracket`, `PaperLib.NumericalAnalysis.itpUnprojBracket_zero`, `PaperLib.NumericalAnalysis.itpUnprojBracket_succ`, `PaperLib.NumericalAnalysis.itpUnprojBracket_invariants`, `PaperLib.NumericalAnalysis.itpUnprojBracket_nested`, `PaperLib.NumericalAnalysis.itpUnprojBracket_width_step`.
- **Global convergence**: `PaperLib.NumericalAnalysis.tendsto_itpUnprojBracket_width_zero`, `PaperLib.NumericalAnalysis.exists_root_tendsto_itpUnprojBracket`.
- **Local Regula Falsi**: `PaperLib.NumericalAnalysis.abs_sub_deriv_mul_le_of_lipDeriv`, `PaperLib.NumericalAnalysis.abs_sub_ge_of_lipDeriv`, `PaperLib.NumericalAnalysis.abs_itpRegulaFalsi_sub_le_of_lipDeriv`.
- **Superlinear contraction & complexity**: `PaperLib.NumericalAnalysis.exists_two_step_contraction_itpUnprojBracket`, `PaperLib.NumericalAnalysis.exists_two_step_contraction_itpUnprojBracket_of_contDiff`, `PaperLib.NumericalAnalysis.exists_nonClipping_threshold_itpBracket`, `PaperLib.NumericalAnalysis.exists_itpStopStep_loglog_bound`, `PaperLib.NumericalAnalysis.exists_itpStopStep_loglog_bound_of_contDiff`.
- **Witnesses**: `PaperLib.NumericalAnalysis.itpStopStep_sq_sub_quarter_loglog`, `PaperLib.NumericalAnalysis.itpBracket_insufficient_slack_poly`.

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Quarteroni, Sacco & Saleri 2006](https://doi.org/10.1007/b98885), *Numerical Mathematics*; [Oliveira & Takahashi 2020](https://doi.org/10.1145/3423597), *An Enhancement of the Bisection Method Average Performance Preserving Minmax Optimality*


### Midpoint-Radius Geometry, Zero-Avoiding Division, and Interval Extensions

`PaperLib.NumericalAnalysis.RootFinding.IntervalNewton.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/IntervalNewton/Basic.lean) · 117 public theorems · 11 definitions · 1,070 lines

This module develops the foundational interval-arithmetic and range-enclosure infrastructure on `NonemptyInterval ℝ` underlying one-dimensional self-validated root-finding methods:

1. **Midpoint and semi-width (radius)** (`PaperLib.NonemptyInterval.midpoint`, `PaperLib.NonemptyInterval.radius`): endpoint reconstructions `X.fst = X.midpoint - X.radius` and `X.snd = X.midpoint + X.radius`, the metric membership characterization `x ∈ X ↔ |x - X.midpoint| ≤ X.radius`, algebraic rules under Minkowski addition, subtraction, negation, and scalar multiplication, and inclusion monotonicity `X ≤ Y → X.radius ≤ Y.radius`.
2. **Zero-avoiding interval reciprocal and quotients** (`PaperLib.NonemptyInterval.invInterval`, `PaperLib.NonemptyInterval.divInterval`, `PaperLib.NonemptyInterval.scalarDivInterval`): exactness of set-valued reciprocals and quotients under `(0 : ℝ) ∉ B`, involution and inclusion monotonicity, homogeneity under nonzero scalar actions (via `notMem_zero_smul_iff`), and sign-uniform midpoint and semi-width formulas `(invInterval B).midpoint = B.midpoint / (B.fst * B.snd)` and `(invInterval B).radius = B.radius / (B.fst * B.snd)`.
3. **Nonempty compact interval intersection** (`PaperLib.NonemptyInterval.inter`): intersection of two compact intervals with nonempty overlap, inclusion lattice laws, semi-width contraction, and compatibility with the meet `(A : Interval ℝ) ⊓ (B : Interval ℝ)` on the extended interval lattice `Interval ℝ`.
4. **Interval extensions, united range extensions, and monotone endpoint extensions** (`PaperLib.NonemptyInterval.IsIntervalExtensionOn`, `PaperLib.NonemptyInterval.IsIntervalExtension`, `PaperLib.NonemptyInterval.endpointExtension`, `PaperLib.NonemptyInterval.unitedExtensionOn`, `PaperLib.NonemptyInterval.unitedExtension`): inclusion-minimal united range extensions of continuous functions, endpoint extensions of monotone and antitone functions, and the cubic counterexample showing that strict monotonicity of a differentiable function `f` with `deriv f > 0` on `[0, 1]` does not make `endpointExtension (deriv f)` an interval extension of `deriv f`.

**Main definitions**

- `PaperLib.NonemptyInterval.midpoint`, `PaperLib.NonemptyInterval.radius`: midpoint and semi-width (radius) of a nonempty compact real interval.
- `PaperLib.NonemptyInterval.invInterval`, `PaperLib.NonemptyInterval.divInterval`, `PaperLib.NonemptyInterval.scalarDivInterval`: zero-avoiding interval reciprocal, interval quotient, and scalar-by-interval quotient.
- `PaperLib.NonemptyInterval.inter`: intersection of two overlapping nonempty compact real intervals.
- `PaperLib.NonemptyInterval.IsIntervalExtensionOn`, `PaperLib.NonemptyInterval.IsIntervalExtension`, `PaperLib.NonemptyInterval.endpointExtension`, `PaperLib.NonemptyInterval.unitedExtensionOn`, `PaperLib.NonemptyInterval.unitedExtension`: local and global interval extensions, monotone endpoint maps, and minimal united range extensions.

**Main results**

- `PaperLib.NonemptyInterval.fst_eq_midpoint_sub_radius`, `PaperLib.NonemptyInterval.snd_eq_midpoint_add_radius`, `PaperLib.NonemptyInterval.radius_pos_iff`, `PaperLib.NonemptyInterval.radius_eq_zero_iff_fst_eq_snd`, `PaperLib.NonemptyInterval.eq_pure_midpoint_iff_radius_eq_zero`, `PaperLib.NonemptyInterval.midpoint_mem`, `PaperLib.NonemptyInterval.mem_iff_abs_sub_midpoint_le_radius`, `PaperLib.NonemptyInterval.radius_mono`: endpoint reconstruction, membership characterization, and inclusion monotonicity of semi-width.
- `PaperLib.NonemptyInterval.notMem_zero_iff`, `PaperLib.NonemptyInterval.ne_zero_of_mem_of_notMem_zero`, `PaperLib.NonemptyInterval.fst_ne_zero_of_notMem_zero`, `PaperLib.NonemptyInterval.snd_ne_zero_of_notMem_zero`, `PaperLib.NonemptyInterval.fst_mul_snd_pos_of_notMem_zero`, `PaperLib.NonemptyInterval.fst_mul_snd_eq_abs_fst_mul_abs_snd_of_notMem_zero`, `PaperLib.NonemptyInterval.snd_inv_le_fst_inv_of_notMem_zero`, `PaperLib.NonemptyInterval.coe_invInterval_of_notMem_zero`, `PaperLib.NonemptyInterval.coe_divInterval_of_notMem_zero`, `PaperLib.NonemptyInterval.coe_scalarDivInterval_of_notMem_zero`, `PaperLib.NonemptyInterval.invInterval_smul`, `PaperLib.NonemptyInterval.scalarDivInterval_smul_right`, `PaperLib.NonemptyInterval.midpoint_invInterval_of_notMem_zero`, `PaperLib.NonemptyInterval.radius_invInterval_of_notMem_zero`, `PaperLib.NonemptyInterval.midpoint_scalarDivInterval_of_notMem_zero`, `PaperLib.NonemptyInterval.radius_scalarDivInterval_of_notMem_zero`: exact set-valued range, homogeneity, and sign-uniform midpoint/semi-width laws for interval reciprocals and quotients.
- `PaperLib.NonemptyInterval.coe_inter`, `PaperLib.NonemptyInterval.inter_le_left`, `PaperLib.NonemptyInterval.inter_le_right`, `PaperLib.NonemptyInterval.le_inter`, `PaperLib.NonemptyInterval.coe_inter_interval`: lattice properties and `Interval ℝ` compatibility for interval intersection.
- `PaperLib.NonemptyInterval.isIntervalExtensionOn_endpointExtension_of_monotoneOn`, `PaperLib.NonemptyInterval.isIntervalExtensionOn_endpointExtension_of_antitoneOn`, `PaperLib.NonemptyInterval.coe_endpointExtension_eq_image_of_monotoneOn`, `PaperLib.NonemptyInterval.coe_endpointExtension_eq_image_of_antitoneOn`, `PaperLib.NonemptyInterval.coe_unitedExtensionOn`, `PaperLib.NonemptyInterval.isIntervalExtensionOn_unitedExtensionOn`, `PaperLib.NonemptyInterval.unitedExtensionOn_le_of_isIntervalExtensionOn`, and `PaperLib.NonemptyInterval.exists_strictMono_deriv_pos_not_isIntervalExtensionOn_endpointExtension` (exactness, minimality of united range extensions, and non-monotone derivative sharpness).

**Literature-linked results**

- *theorem, exact match* — Inclusion optimality (sharpness) of the united extension among all interval extensions of a continuous real function. (3 declarations; Moore 1979; Moore, Kearfott & Cloud 2009)

**Sources**: [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*; [Alefeld & Herzberger 1983](https://doi.org/10.1016/c2009-0-21898-8), *Introduction to Interval Computations*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*


### The Moore–Newton Interval Operator and Certified Zero Enclosure

`PaperLib.NumericalAnalysis.RootFinding.IntervalNewton.MooreNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/IntervalNewton/MooreNewton.lean) · 54 public theorems · 4 definitions · 979 lines

This module develops the one-dimensional Moore–Newton interval root-finding operator and proves its all-step zero-enclosure, nestedness, and quadratic semi-width convergence theorems on `NonemptyInterval ℝ` and `Interval ℝ`:

1. **Isolated simple zeros under strict derivative sign** (`PaperLib.NonemptyInterval.fst_lt_snd_of_mul_neg`, `PaperLib.NonemptyInterval.notMem_zero_image_of_deriv_sign`, `PaperLib.NonemptyInterval.strictMonoOn_or_strictAntiOn_of_deriv_sign`, `PaperLib.NonemptyInterval.exists_zero_mem_Ioo_of_mul_neg_of_deriv_sign`, `PaperLib.NonemptyInterval.existsUnique_zero_of_mul_neg_of_deriv_sign`): if `f` has derivative `f'` within `X = [a, b]` at every point of `X`, `f a * f b < 0`, and `f'` has strict constant sign on `X`, then `a < b`, `0 ∉ f' '' X`, `f` is strictly monotone or strictly antitone on `X`, and `f` admits a unique root `xStar ∈ X`, which moreover lies in the open interval `(a, b)`. Specializations to `DifferentiableOn ℝ f X` (via `derivWithin`) and `Differentiable ℝ f` (via `deriv`) are provided alongside the general `HasDerivWithinAt` formulation.
2. **Point-centered Newton enclosure and the Moore–Newton operator** (`PaperLib.NonemptyInterval.newtonPointOp`, `PaperLib.NonemptyInterval.mooreNewtonOp`, `PaperLib.Interval.mooreNewtonStep`): the point-centered enclosure `pure x - scalarDivInterval (f x) (F' X)`, the midpoint-centered Moore–Newton operator, and the extended-lattice step `X ↦ (mooreNewtonOp f F' X : Interval ℝ) ⊓ (X : Interval ℝ)` sending `⊥` to `⊥`, together with exact set-range, endpoint, midpoint, and semi-width formulas when `0 ∉ F' X`.
3. **Mean-value inclusion and Moore–Newton zero enclosure** (`PaperLib.NonemptyInterval.exists_mvt_chord`, `PaperLib.NonemptyInterval.exists_mvt_newton_step`, `PaperLib.NonemptyInterval.mem_newtonPointOp_of_hasDerivAt`, `PaperLib.NonemptyInterval.mem_newtonPointOp_of_hasDerivWithinAt`, `PaperLib.NonemptyInterval.mem_mooreNewtonOp_of_hasDerivWithinAt`, `PaperLib.NonemptyInterval.mooreNewtonOp_inter_nonempty`, `PaperLib.Interval.mem_mooreNewtonStep_coe`, `PaperLib.Interval.mooreNewtonStep_coe_ne_bot`): Lagrange's mean value theorem around a zero `f xStar = 0` yields `xStar = x - f x / f' ξ` for an intermediate point `ξ`, certifying unconditional root membership `xStar ∈ newtonPointOp f F' x X` and `xStar ∈ mooreNewtonOp f F' X`, hence nonempty intersection with `X` at every step.
4. **All-step nestedness and quadratic semi-width convergence** (`PaperLib.NonemptyInterval.mooreNewtonSeq`, `PaperLib.NonemptyInterval.coe_mooreNewtonSeq_eq_iterate`, `PaperLib.NonemptyInterval.mem_mooreNewtonSeq`, `PaperLib.NonemptyInterval.mooreNewtonSeq_succ_le`, `PaperLib.NonemptyInterval.mooreNewtonSeq_antitone`, `PaperLib.NonemptyInterval.mooreNewtonSeq_le_init`, `PaperLib.NonemptyInterval.notMem_zero_mooreNewtonSeq`, `PaperLib.NonemptyInterval.abs_apply_midpoint_le_mul_radius`, `PaperLib.NonemptyInterval.radius_mooreNewtonOp_le_sq`, `PaperLib.NonemptyInterval.radius_inter_mooreNewtonOp_le_sq`, `PaperLib.NonemptyInterval.radius_mooreNewtonSeq_succ_le_sq`, `PaperLib.NonemptyInterval.mul_radius_mooreNewtonSeq_le_pow_two_pow`): certified recursive Moore–Newton iterates in `NonemptyInterval ℝ`, exact agreement with `(PaperLib.Interval.mooreNewtonStep f F')^[k] X₀`, the quadratic semi-width contraction `rad(X_{k+1}) ≤ (M₁ * L / m₀ ^ 2) * rad(X_k) ^ 2`, and the global doubly-exponential bound `C * rad(X_k) ≤ (C * rad(X₀)) ^ (2 ^ k)`.

**Main definitions**

- `PaperLib.NonemptyInterval.newtonPointOp`: point-centered interval Newton enclosure `pure x - scalarDivInterval (f x) (F' X)`.
- `PaperLib.NonemptyInterval.mooreNewtonOp`: midpoint-centered Moore–Newton interval operator.
- `PaperLib.Interval.mooreNewtonStep`: one Moore–Newton intersection step on the extended interval lattice `Interval ℝ`.
- `PaperLib.NonemptyInterval.mooreNewtonSeq`: certified recursive nested sequence of Moore–Newton iterates in `NonemptyInterval ℝ`.

**Main results**

- `PaperLib.NonemptyInterval.fst_lt_snd_of_mul_neg`, `PaperLib.NonemptyInterval.notMem_zero_image_of_deriv_sign`, `PaperLib.NonemptyInterval.strictMonoOn_or_strictAntiOn_of_deriv_sign`, `PaperLib.NonemptyInterval.exists_zero_mem_Ioo_of_mul_neg_of_deriv_sign`, `PaperLib.NonemptyInterval.existsUnique_zero_of_mul_neg_of_deriv_sign`, `PaperLib.NonemptyInterval.exists_zero_mem_Ioo_of_differentiableOn`, `PaperLib.NonemptyInterval.existsUnique_zero_of_differentiableOn`, `PaperLib.NonemptyInterval.exists_zero_mem_Ioo_of_differentiable`, `PaperLib.NonemptyInterval.existsUnique_zero_of_differentiable`: isolated simple root existence and uniqueness under strict derivative sign.
- `PaperLib.NonemptyInterval.newtonPointOp_of_eq_zero`, `PaperLib.NonemptyInterval.mooreNewtonOp_of_midpoint_eq_zero`, `PaperLib.NonemptyInterval.coe_newtonPointOp_of_notMem_zero`, `PaperLib.NonemptyInterval.coe_mooreNewtonOp_of_notMem_zero`, `PaperLib.NonemptyInterval.radius_newtonPointOp`, `PaperLib.NonemptyInterval.radius_mooreNewtonOp`, `PaperLib.NonemptyInterval.midpoint_newtonPointOp_of_notMem_zero`, `PaperLib.NonemptyInterval.radius_newtonPointOp_of_notMem_zero`, `PaperLib.NonemptyInterval.midpoint_mooreNewtonOp_of_notMem_zero`, `PaperLib.NonemptyInterval.radius_mooreNewtonOp_of_notMem_zero`, `PaperLib.Interval.mooreNewtonStep_le_self`, `PaperLib.Interval.coe_mooreNewtonStep_coe`: exact set-valued range, midpoint/semi-width formulas, and lattice contraction step.
- `PaperLib.NonemptyInterval.exists_mvt_chord`, `PaperLib.NonemptyInterval.exists_mvt_newton_step`, `PaperLib.NonemptyInterval.mem_newtonPointOp_of_hasDerivAt`, `PaperLib.NonemptyInterval.mem_newtonPointOp_of_hasDerivWithinAt`, `PaperLib.NonemptyInterval.mem_mooreNewtonOp_of_hasDerivWithinAt`, `PaperLib.NonemptyInterval.mooreNewtonOp_inter_nonempty`, `PaperLib.Interval.mem_mooreNewtonStep_coe`, `PaperLib.Interval.mooreNewtonStep_coe_ne_bot`: mean-value root enclosure and nonemptiness at every step.
- `PaperLib.NonemptyInterval.coe_mooreNewtonSeq_eq_iterate`, `PaperLib.NonemptyInterval.mem_mooreNewtonSeq`, `PaperLib.NonemptyInterval.mooreNewtonSeq_succ_le`, `PaperLib.NonemptyInterval.mooreNewtonSeq_antitone`, `PaperLib.NonemptyInterval.mooreNewtonSeq_le_init`, `PaperLib.NonemptyInterval.notMem_zero_mooreNewtonSeq`, `PaperLib.NonemptyInterval.mooreNewtonSeq_inter_nonempty`, `PaperLib.NonemptyInterval.abs_apply_midpoint_le_mul_radius`, `PaperLib.NonemptyInterval.radius_mooreNewtonOp_le_sq`, `PaperLib.NonemptyInterval.radius_inter_mooreNewtonOp_le_sq`, `PaperLib.NonemptyInterval.radius_mooreNewtonSeq_succ_le_sq`, `PaperLib.NonemptyInterval.mul_radius_mooreNewtonSeq_le_pow_two_pow`: all-step nestedness, lattice iteration compatibility, and quadratic / doubly-exponential semi-width convergence.

**Literature-linked results**

- *theorem, exact match* — Certified zero existence/uniqueness, nestedness of Moore-Newton iterates, and quadratic semi-width contraction. (4 declarations; Moore 1979; Moore, Kearfott & Cloud 2009)

**Sources**: [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*; [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*


### Convergence Orders of Classical Newton, Two-Step Newton, and King--Ostrowski Solvers

`PaperLib.NumericalAnalysis.RootFinding.IntervalNewton.MultipointOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/IntervalNewton/MultipointOrder.lean) · 34 public theorems · 6 definitions · 805 lines

This module develops real one-point and two-point root-finding iteration maps together with their ratio reformulations and asymptotic convergence orders around simple zeros of $C^3$ functions:

1. **Real one-point and two-point iteration maps**: classical Newton `newtonStep`, un-accelerated two-step Newton `twoStepNewton`, King's one-parameter fourth-order family `kingStep`, Ostrowski's fourth-order method `ostrowskiStep`, and the corrective factor `kingCorrectiveFactor` and weight `kingWeight` functions, together with fixed-point and reciprocal identities.
2. **Ratio reformulation of King's step**: expressing the rational weight in `kingStep` via `kingWeight β (f y / f x)` whenever `f x ≠ 0`, and characterizing when `kingCorrectiveFactor` equals `1`.
3. **Asymptotic convergence orders around simple zeros**: for $f : \mathbb{R} \to \mathbb{R}$ of class $C^3$ at a simple root $x^*$ ($f(x^*) = 0$, $f'(x^*) \ne 0$), quadratic order $2$ of `newtonStep`, exact cubic order $3$ of `twoStepNewton` (including failure of $O((x - x^*)^4)$ whenever $f''(x^*) \ne 0$), fourth-order convergence $O((x - x^*)^4)$ of `kingStep β` for every parameter $\beta \in \mathbb{R}$ (and hence of `ostrowskiStep`), and concrete benchmark instantiations on $x \mapsto x^2 - 4$ at $x^* = 2$.

**Main definitions**

- `PaperLib.RootFinding.newtonStep`: classical one-point Newton iteration $x - f(x) / f'(x)$.
- `PaperLib.RootFinding.twoStepNewton`: un-accelerated two-step Newton iteration $y - f(y) / f'(x)$ with $y = \Phi_{\mathrm{N}}(f, f'; x)$.
- `PaperLib.RootFinding.kingStep`: King's one-parameter fourth-order two-point family.
- `PaperLib.RootFinding.ostrowskiStep`: Ostrowski's fourth-order two-point method (`kingStep 0`).
- `PaperLib.RootFinding.kingCorrectiveFactor`, `PaperLib.RootFinding.kingWeight`: the corrective factor and reciprocal weight appearing in the ratio reformulation of King's family.

**Main results**

- `PaperLib.RootFinding.newtonStep_of_eq_zero`, `PaperLib.RootFinding.twoStepNewton_of_eq_zero`, `PaperLib.RootFinding.kingStep_of_eq_zero`, `PaperLib.RootFinding.ostrowskiStep_of_eq_zero`, `PaperLib.RootFinding.ostrowskiStep_eq_kingStep_zero`, `PaperLib.RootFinding.kingWeight_eq_inv_kingCorrectiveFactor`, `PaperLib.RootFinding.kingCorrectiveFactor_mul_kingWeight`, `PaperLib.RootFinding.kingWeight_mul_kingCorrectiveFactor`: fixed-point and reciprocal identities.
- `PaperLib.RootFinding.kingWeight_ratio`, `PaperLib.RootFinding.kingStep_eq_ratio_form`, `PaperLib.RootFinding.kingCorrectiveFactor_sub_one`, `PaperLib.RootFinding.kingCorrectiveFactor_eq_one_iff`, `PaperLib.RootFinding.kingCorrectiveFactor_ne_one`: ratio reformulation of King's step.
- `PaperLib.RootFinding.tendsto_newtonStep_sub_div_sq`, `PaperLib.RootFinding.isBigO_newtonStep_sub_sq`, `PaperLib.RootFinding.tendsto_newtonStep`: quadratic order of classical Newton iteration around simple $C^3$ zeros.
- `PaperLib.RootFinding.tendsto_twoStepNewton_sub_div_cube`, `PaperLib.RootFinding.isBigO_twoStepNewton_sub_cube`, `PaperLib.RootFinding.not_isBigO_twoStepNewton_sub_pow_four`, `PaperLib.RootFinding.tendsto_twoStepNewton`: exact cubic order of two-step Newton iteration.
- `PaperLib.RootFinding.isBigO_kingStep_sub_pow_four`, `PaperLib.RootFinding.isBigO_ostrowskiStep_sub_pow_four`, `PaperLib.RootFinding.tendsto_kingStep`, `PaperLib.RootFinding.tendsto_ostrowskiStep`: fourth-order convergence of King's family and Ostrowski's method around simple $C^3$ zeros.
- `PaperLib.RootFinding.isBigO_kingStep_sq_sub_four`, `PaperLib.RootFinding.not_isBigO_twoStepNewton_sq_sub_four`: concrete benchmark instantiations on $x \mapsto x^2 - 4$ at $x^* = 2$.

**Literature-linked results**

- *theorem, exact match* — Identification of Ostrowski's method as the beta = 0 case of King's family and asymptotic convergence orders 2, 3, and 4 around simple roots. (5 declarations; King 1973; Traub 1964; Petković, Neta, Petković & Dunić 2013)

**Sources**: [Traub 1964](https://openalex.org/W7019992027), *Iterative Methods for the Solution of Equations*; [Ostrowski 1973](https://openalex.org/W1550563201), *Solution of Equations in Euclidean and Banach Spaces*; [King 1973](https://doi.org/10.1137/0710072), *A Family of Fourth Order Methods for Nonlinear Equations*; [Petković, Neta, Petković & Dunić 2013](https://doi.org/10.1016/j.amc.2013.10.072), *Multipoint methods for solving nonlinear equations: A survey*


### Asymptotic Taylor Jets and Local Convergence Order

`PaperLib.NumericalAnalysis.RootFinding.JetAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/JetAsymptotics.lean) · 64 public theorems · 8 definitions · 1,407 lines

This module develops truncated polynomial algebra `truncPoly`, univariate asymptotic Taylor jets `HasJetAt` over nontrivially normed fields, jet extraction from analytic functions via iterated derivatives (`taylorJetPoly`) and iterated divided differences, algebraic, reciprocal, cancelled-power quotient, univariate, and bivariate composition closure of `HasJetAt`, and the local convergence-order and asymptotic error-constant theory (`HasConvergenceOrderAt`, `HasAsymptoticErrorConst`) for fixed-point root-finding iterations.

**Main declarations**

- **Polynomial truncation**: `PaperLib.NumericalAnalysis.truncPoly`, `PaperLib.NumericalAnalysis.truncPoly_def`, `PaperLib.NumericalAnalysis.coeff_truncPoly`, `PaperLib.NumericalAnalysis.truncPoly_zero`, `PaperLib.NumericalAnalysis.truncPoly_C`, `PaperLib.NumericalAnalysis.truncPoly_one`, `PaperLib.NumericalAnalysis.truncPoly_add`, `PaperLib.NumericalAnalysis.truncPoly_sum`, `PaperLib.NumericalAnalysis.truncPoly_neg`, `PaperLib.NumericalAnalysis.truncPoly_sub`, `PaperLib.NumericalAnalysis.truncPoly_smul`, `PaperLib.NumericalAnalysis.truncPoly_truncPoly_of_le`, `PaperLib.NumericalAnalysis.truncPoly_idem`, `PaperLib.NumericalAnalysis.truncPoly_eq_self`, `PaperLib.NumericalAnalysis.truncPoly_mul_left`, `PaperLib.NumericalAnalysis.truncPoly_mul_right`, `PaperLib.NumericalAnalysis.natDegree_truncPoly_le`.
- **Asymptotic Taylor jets**: `PaperLib.NumericalAnalysis.HasJetAt`, `PaperLib.NumericalAnalysis.hasJetAt_def`, `PaperLib.NumericalAnalysis.hasJetAt_truncPoly_iff`, `PaperLib.NumericalAnalysis.HasJetAt.of_le`, `PaperLib.NumericalAnalysis.HasJetAt.congr`, `PaperLib.NumericalAnalysis.HasJetAt.coeff_eq`, `PaperLib.NumericalAnalysis.HasJetAt.truncPoly_eq`, `PaperLib.NumericalAnalysis.HasJetAt.self_eq_coeff_zero`, `PaperLib.NumericalAnalysis.HasJetAt.tendsto_coeff_zero`, `PaperLib.NumericalAnalysis.HasJetAt.continuousAt`, `PaperLib.NumericalAnalysis.HasJetAt.apply_eq_coeff_zero`, `PaperLib.NumericalAnalysis.HasJetAt.isBigO_pow`.
- **Analytic jet extraction**: `PaperLib.NumericalAnalysis.taylorJetPoly`, `PaperLib.NumericalAnalysis.taylorJetPoly_def`, `PaperLib.NumericalAnalysis.coeff_taylorJetPoly`, `PaperLib.NumericalAnalysis.HasJetAt.of_analyticAt`.
- **Algebraic, quotient, and composition closure**: `PaperLib.NumericalAnalysis.HasJetAt.const`, `PaperLib.NumericalAnalysis.HasJetAt.sub_const_self`, `PaperLib.NumericalAnalysis.HasJetAt.id`, `PaperLib.NumericalAnalysis.HasJetAt.poly`, `PaperLib.NumericalAnalysis.HasJetAt.add`, `PaperLib.NumericalAnalysis.HasJetAt.neg`, `PaperLib.NumericalAnalysis.HasJetAt.sub`, `PaperLib.NumericalAnalysis.HasJetAt.const_mul`, `PaperLib.NumericalAnalysis.HasJetAt.sum`, `PaperLib.NumericalAnalysis.HasJetAt.mul_of_vanish`, `PaperLib.NumericalAnalysis.HasJetAt.mul`, `PaperLib.NumericalAnalysis.HasJetAt.pow`, `PaperLib.NumericalAnalysis.invJetPoly`, `PaperLib.NumericalAnalysis.invJetPoly_def`, `PaperLib.NumericalAnalysis.truncPoly_mul_invJetPoly`, `PaperLib.NumericalAnalysis.HasJetAt.inv`, `PaperLib.NumericalAnalysis.HasJetAt.div`, `PaperLib.NumericalAnalysis.HasJetAt.div_of_pow_mul`, `PaperLib.NumericalAnalysis.HasJetAt.comp_of_vanish`, `PaperLib.NumericalAnalysis.bivarPartialDeriv`, `PaperLib.NumericalAnalysis.bivarPartialDeriv_def`, `PaperLib.NumericalAnalysis.bivarPartialDeriv_zero_zero`, `PaperLib.NumericalAnalysis.bivarPartialDeriv_one_zero`, `PaperLib.NumericalAnalysis.bivarPartialDeriv_zero_one`, `PaperLib.NumericalAnalysis.HasJetAt.bivar_comp_of_analyticAt`.
- **Convergence order and local convergence**: `PaperLib.NumericalAnalysis.HasConvergenceOrderAt`, `PaperLib.NumericalAnalysis.hasConvergenceOrderAt_def`, `PaperLib.NumericalAnalysis.hasConvergenceOrderAt_iff`, `PaperLib.NumericalAnalysis.HasAsymptoticErrorConst`, `PaperLib.NumericalAnalysis.hasAsymptoticErrorConst_def`, `PaperLib.NumericalAnalysis.hasAsymptoticErrorConst_iff`, `PaperLib.NumericalAnalysis.HasAsymptoticErrorConst.hasConvergenceOrderAt`, `PaperLib.NumericalAnalysis.HasJetAt.hasAsymptoticErrorConst`, `PaperLib.NumericalAnalysis.HasJetAt.hasConvergenceOrderAt`, `PaperLib.NumericalAnalysis.HasAsymptoticErrorConst.not_hasConvergenceOrderAt_succ`, `PaperLib.NumericalAnalysis.HasConvergenceOrderAt.exists_ball_iterate_tendsto`, `PaperLib.NumericalAnalysis.hasAsymptoticErrorConst_newton_sq_sub`, `PaperLib.NumericalAnalysis.not_hasConvergenceOrderAt_newton_sq_sub_three`.

**Literature-linked results**

- *theorem, exact match* — Proves bivariate analytic composition closure for HasJetAt, transfers asymptotic Taylor jets to exact convergence orders and asymptotic error constants, proves local ball convergence of iterates, and verifies exact order 2 (not 3) for Newton's method on x² − c. (7 declarations; Ortega & Rheinboldt 2000)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Petković 2010](https://doi.org/10.1137/090758763), *On a General Class of Multipoint Root-Finding Methods of High Computational Efficiency*


### Newton--Kantorovich, Secant, Halley, Durand--Kerner, and Aberth--Ehrlich Root-Finding

`PaperLib.NumericalAnalysis.RootFinding.KantorovichAberthDurand.KantorovichSecantAberth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/KantorovichAberthDurand/KantorovichSecantAberth.lean) · 25 public theorems · 5 definitions · 1,115 lines

Unified quantitative convergence and algebraic fixed-point theory for scalar, Banach-space, and simultaneous polynomial root-finding algorithms:

1. **Banach-space Newton--Kantorovich (`newtonKantorovich_majorant_quadraticConv`, `newtonKantorovich_linearRate_of_eq_half`, `newtonKantorovich_quadraticRate_of_lt_half`, `newtonKantorovich_unique_in_majorBall`)**: existence and convergence of Newton iterates in $\overline{B}(x_0, t_*)$, uniqueness in $B(x_0, t_{**})$, critical-case linear rate $(\beta L \cdot 2^k)^{-1}$ at $h = 1/2$, unified quadratic majorant bound $(\beta L \cdot 2^k)^{-1} (2h)^{2^k}$, and exact Gragg--Tapia $\theta^{2^k}$ rate when $h < 1/2$.
2. **Scalar secant method (`secantMethod_goldenRatio_superlinearOrder`)**: exact Fibonacci error recurrence $K |x_k - x_*| \le q^{F_{k+1}}$ and golden-ratio superlinear convergence of order $\varphi = (1 + \sqrt{5})/2$.
3. **Halley's method (`halleyMethod_cubicConvergence_bound`)**: local cubic convergence $|x_{k+1} - x_*| \le C |x_k - x_*|^3$ and iterated bound $|x_0 - x_*| q^{(3^k - 1)/2}$.
4. **Durand--Kerner (Weierstrass) & Aberth--Ehrlich methods**: Lagrange--Weierstrass decomposition for monic complex polynomials, Vieta sum invariance, fixed-point equivalence with polynomial factorization, Gershgorin/Weierstrass inclusion discs, and the exact cubic-order Aberth--Ehrlich step error identity and norm bound.

**Main definitions**

- `PaperLib.NumericalAnalysis.RootFinding.monicOfRoots`: monic complex polynomial $\prod_{i=0}^{n-1} (X - z_i)$ associated with a root tuple `z : Fin n → ℂ`.
- `PaperLib.NumericalAnalysis.RootFinding.weierstrassCorrection`: Weierstrass (Durand--Kerner) correction $W_i(p, z) = p(z_i) / \prod_{j \ne i} (z_i - z_j)$.
- `PaperLib.NumericalAnalysis.RootFinding.durandKernerStep`: simultaneous Durand--Kerner update $z_i - W_i(p, z)$.
- `PaperLib.NumericalAnalysis.RootFinding.aberthEhrlichCorrection`: Aberth--Ehrlich correction $p(z_i) / (p'(z_i) - p(z_i) \sum_{j \ne i} (z_i - z_j)^{-1})$.
- `PaperLib.NumericalAnalysis.RootFinding.aberthEhrlichStep`: simultaneous Aberth--Ehrlich update $z_i - W_i^{\mathrm{AE}}(p, z)$.

**Main results**

- `PaperLib.NumericalAnalysis.RootFinding.newtonKantorovich_majorant_quadraticConv`, `PaperLib.NumericalAnalysis.RootFinding.newtonKantorovich_linearRate_of_eq_half`, `PaperLib.NumericalAnalysis.RootFinding.newtonKantorovich_quadraticRate_of_lt_half`, `PaperLib.NumericalAnalysis.RootFinding.newtonKantorovich_unique_in_majorBall`: Banach-space Newton--Kantorovich convergence, linear/quadratic/Gragg--Tapia rates, and major-ball uniqueness.
- `PaperLib.NumericalAnalysis.RootFinding.secantMethod_goldenRatio_superlinearOrder`, `PaperLib.NumericalAnalysis.RootFinding.halleyMethod_cubicConvergence_bound`: superlinear secant convergence of order $\varphi$ and local cubic convergence of Halley's method.
- `PaperLib.NumericalAnalysis.RootFinding.lagrangeWeierstrass_decomp`, `PaperLib.NumericalAnalysis.RootFinding.durandKerner_sum_eq_neg_coeff`, `PaperLib.NumericalAnalysis.RootFinding.durandKerner_vietaFixedPoint_polyRoots`, `PaperLib.NumericalAnalysis.RootFinding.weierstrass_gershgorin_partialFraction_ge_one`, `PaperLib.NumericalAnalysis.RootFinding.weierstrass_gershgorin_rootInclusion`, `PaperLib.NumericalAnalysis.RootFinding.weierstrass_sumDisc_rootInclusion`: Lagrange--Weierstrass decomposition, Vieta trace invariance, fixed-point characterization, and Gershgorin/Weierstrass root-inclusion discs.
- `PaperLib.NumericalAnalysis.RootFinding.aberthEhrlich_fixedPoint_iff_roots`, `PaperLib.NumericalAnalysis.RootFinding.aberthEhrlich_fixedPoint_iff_roots_of_denom_ne_zero`, `PaperLib.NumericalAnalysis.RootFinding.aberthEhrlich_cubic_error_identity`, `PaperLib.NumericalAnalysis.RootFinding.aberthEhrlich_cubic_error_bound`: Aberth--Ehrlich fixed-point equivalence, exact cubic-order step identity, and quantitative cubic norm bound.

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*


### Modified Shaw–Traub Triangular Polynomial and Derivative Evaluation

`PaperLib.NumericalAnalysis.RootFinding.ModifiedShawTraub` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/ModifiedShawTraub.lean) · 28 public theorems · 7 definitions · 508 lines

This module formalizes the modified Shaw–Traub triangular divided-power algorithm for evaluating a degree-`(n + 1)` polynomial `∑ k ∈ range (n + 2), C (c k) * X ^ k` and its first two derivatives over arbitrary commutative rings and fields:

1. **Precomputed powers and initial column (`shawTraubPow`, `shawTraubInit`)**: divided-power table initialization over any commutative ring `R`.
2. **Triangular difference table (`shawTraubTable`, `shawTraubVal`, `shawTraubDeriv1`, `shawTraubDeriv2`)**: recurrence $T_{i+1}^{j+1} = T_i^j + T_i^{j+1}$ with exact row closed forms `shawTraubTable_zero_eq`, `shawTraubTable_one_eq`, and `two_mul_shawTraubTable_two_eq`.
3. **Exactness and Halley bridge**: ring-level evaluation identities (`shawTraubVal_eq_eval`, `shawTraubTable_one_top`, `two_mul_shawTraubTable_two_top`) and field-level derivative identities (`shawTraubDeriv1_eq_eval_derivative`, `shawTraubDeriv2_eq_eval_derivative2`, `halleyPolyStep_eq_shawTraub`) for `r ≠ 0`.

**Main declarations**

- `NumericalAnalysis.shawTraubPow`, `NumericalAnalysis.shawTraubPow_def`, `NumericalAnalysis.shawTraubPow_zero`, `NumericalAnalysis.shawTraubPow_one`, `NumericalAnalysis.shawTraubPow_succ`, `NumericalAnalysis.shawTraubPow_eq_pow`.
- `NumericalAnalysis.shawTraubInit`, `NumericalAnalysis.shawTraubInit_def`, `NumericalAnalysis.shawTraubInit_of_lt`, `NumericalAnalysis.shawTraubInit_of_le`.
- `NumericalAnalysis.shawTraubTable`, `NumericalAnalysis.shawTraubTable_def`, `NumericalAnalysis.shawTraubTable_diag`, `NumericalAnalysis.shawTraubTable_zero_succ`, `NumericalAnalysis.shawTraubTable_succ_succ_of_lt`.
- `NumericalAnalysis.shawTraubVal`, `NumericalAnalysis.shawTraubVal_def`, `NumericalAnalysis.shawTraubVal_apply`, `NumericalAnalysis.shawTraubDeriv1`, `NumericalAnalysis.shawTraubDeriv1_def`, `NumericalAnalysis.shawTraubDeriv1_apply`, `NumericalAnalysis.shawTraubDeriv2`, `NumericalAnalysis.shawTraubDeriv2_def`, `NumericalAnalysis.shawTraubDeriv2_apply`.
- `NumericalAnalysis.shawTraubTable_zero_eq`, `NumericalAnalysis.shawTraubTable_zero_top`, `NumericalAnalysis.shawTraubTable_one_eq`, `NumericalAnalysis.shawTraubTable_one_top`, `NumericalAnalysis.two_mul_shawTraubTable_two_eq`, `NumericalAnalysis.two_mul_shawTraubTable_two_top`, `NumericalAnalysis.shawTraubVal_eq_eval`, `NumericalAnalysis.shawTraubDeriv1_eq_eval_derivative`, `NumericalAnalysis.shawTraubDeriv2_eq_eval_derivative2`, `NumericalAnalysis.halleyPolyStep_eq_shawTraub`.

**Literature-linked results**

- *theorem, exact match* — Exactness of the Shaw-Traub algorithm for polynomial value, first derivative, second derivative, and polynomial Halley iteration. (4 declarations; Shaw & Traub 1974)

**Sources**: [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Volume 2: Seminumerical Algorithms*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Shaw & Traub 1974](https://doi.org/10.1145/321796.321810), *On the Number of Multiplications for the Evaluation of a Polynomial and Some of Its Derivatives*


### General $N$-Section Root-Finding on Compact Intervals

`PaperLib.NumericalAnalysis.RootFinding.Multisection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/Multisection/Basic.lean) · 51 public theorems · 5 definitions · 764 lines

Flags: 1 formalization caveat

This module develops general $N$-section root-finding on compact real intervals $[a, b]$ under standard Lean axioms: equispaced partition nodes `multisectionNode`, least sign-change subinterval selection `multisectionIndex`, the single-step update `multisectionStep`, the iterative bracket sequence `multisectionBracket`, and the midpoint sequence `multisectionMidpoint`, together with invariant preservation, bisection ($N = 2$) specialization, intermediate-value root containment, geometric error estimates, unique-root convergence, exact logarithmic and integer-ceiling step counts, and concrete witnesses on $f(x) = x^2 - 2$ over $[1, 2]$.

**Main definitions**

- `PaperLib.NumericalAnalysis.multisectionNode`: equispaced $N$-section partition node $x_j = a + j (b - a) / N$.
- `PaperLib.NumericalAnalysis.multisectionIndex`: least subinterval index $j < N$ with $f(x_j) f(x_{j+1}) \le 0$.
- `PaperLib.NumericalAnalysis.multisectionStep`: single-step $N$-section bracket update.
- `PaperLib.NumericalAnalysis.multisectionBracket`: iterative $N$-section bracket sequence $(a_k, b_k)$.
- `PaperLib.NumericalAnalysis.multisectionMidpoint`: bracket midpoint sequence $p_k = (a_k + b_k) / 2$.

**Main results**

- **Partition nodes**: `PaperLib.NumericalAnalysis.multisectionNode_zero`, `PaperLib.NumericalAnalysis.multisectionNode_self`, `PaperLib.NumericalAnalysis.multisectionNode_sub`, `PaperLib.NumericalAnalysis.multisectionNode_succ_sub`, `PaperLib.NumericalAnalysis.multisectionNode_mono`, `PaperLib.NumericalAnalysis.multisectionNode_mem_Icc`.
- **Sign-change selection**: `PaperLib.NumericalAnalysis.exists_fin_mul_le_zero_of_mul_le_zero`, `PaperLib.NumericalAnalysis.multisectionIndex_lt`, `PaperLib.NumericalAnalysis.mul_multisectionNode_multisectionIndex_nonpos`, `PaperLib.NumericalAnalysis.multisectionIndex_le_of_nonpos`, `PaperLib.NumericalAnalysis.multisectionIndex_eq_iff`, `PaperLib.NumericalAnalysis.multisectionIndex_two_eq_zero_iff`, `PaperLib.NumericalAnalysis.multisectionIndex_two_eq_one_iff`.
- **Bracket and midpoint sequences**: `PaperLib.NumericalAnalysis.multisectionStep_of_pos`, `PaperLib.NumericalAnalysis.multisectionStep_length`, `PaperLib.NumericalAnalysis.multisectionStep_two_eq`, `PaperLib.NumericalAnalysis.multisectionBracket_zero`, `PaperLib.NumericalAnalysis.multisectionBracket_succ`, `PaperLib.NumericalAnalysis.multisectionBracket_length`, `PaperLib.NumericalAnalysis.multisectionBracket_invariants`, `PaperLib.NumericalAnalysis.multisectionBracket_nested`, `PaperLib.NumericalAnalysis.multisectionBracket_two_succ`, `PaperLib.NumericalAnalysis.multisectionMidpoint_mem_multisectionBracket`.
- **Convergence and step-count bounds**: `PaperLib.NumericalAnalysis.exists_root_mem_multisectionBracket`, `PaperLib.NumericalAnalysis.exists_root_forall_mem_multisectionBracket`, `PaperLib.NumericalAnalysis.abs_sub_le_width_of_mem_multisectionBracket`, `PaperLib.NumericalAnalysis.abs_multisectionMidpoint_sub_le_of_mem`, `PaperLib.NumericalAnalysis.exists_root_abs_multisectionMidpoint_sub_le`, `PaperLib.NumericalAnalysis.tendsto_width_div_pow_zero`, `PaperLib.NumericalAnalysis.exists_root_forall_abs_multisectionMidpoint_sub_le`, `PaperLib.NumericalAnalysis.tendsto_multisectionMidpoint_of_unique_root`, `PaperLib.NumericalAnalysis.div_rpow_le_iff_log_div_le`, `PaperLib.NumericalAnalysis.div_pow_le_iff_log_div_le`, `PaperLib.NumericalAnalysis.div_pow_le_iff_natCeil_le_real`, `PaperLib.NumericalAnalysis.isLeast_div_pow_le_real`, `PaperLib.NumericalAnalysis.natCeil_log_div_lt_add_one_real`, `PaperLib.NumericalAnalysis.div_pow_le_iff_natCeil_le`, `PaperLib.NumericalAnalysis.natCeil_log_div_lt_add_one`, `PaperLib.NumericalAnalysis.lt_div_pow_natCeil_sub_one`, `PaperLib.NumericalAnalysis.multisectionBracket_length_le_iff_natCeil_le`, `PaperLib.NumericalAnalysis.isLeast_multisectionBracket_length_le`.
- **Witnesses**: `PaperLib.NumericalAnalysis.multisectionBracket_sq_sub_two_two_one`, `PaperLib.NumericalAnalysis.multisectionBracket_sq_sub_two_three_one`, `PaperLib.NumericalAnalysis.tendsto_multisectionMidpoint_sq_sub_two`, `PaperLib.NumericalAnalysis.not_tendsto_multisectionMidpoint_sq_sub_two_one`.

**Literature-linked results**

- *theorem, exact match* — Proves existence of a sign-change subinterval in any N-section, characterizes the N = 2 bisection step, proves exact least iteration count ⌈log_N((b − a)/ε)⌉ for bracket length ≤ ε, and verifies convergence to √2 for N ≥ 2 vs. failure at N = 1. (8 declarations; Isaacson & Keller 1994)

**Sources**: Isaacson & Keller 1994, *Analysis of Numerical Methods*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*


### Error-Bound Linear Convergence and Cheng--Lu Bisection Ratio Analysis

`PaperLib.NumericalAnalysis.RootFinding.Multisection.BisectionRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/Multisection/BisectionRatio.lean) · 31 public theorems · 4 definitions · 902 lines

This module develops two complementary convergence aspects of bisection ($N = 2$) and general $N$-section root-finding under standard Lean axioms, built on `PaperLib.NumericalAnalysis.RootFinding.Multisection.Basic`:

1. **Geometric error-bound sequence $B_i = (b - a) / N^i$** (`PaperLib.NumericalAnalysis.multisectionBound`): exact recurrence $B_{i+1} = B_i / N$ (specializing to $B_{i+1} = \frac{1}{2} B_i$ for bisection $N = 2$), linear convergence of the upper bound $B_i \to 0$, and arbitrary prescribed precision $\forall 0 < \varepsilon, \exists i, B_i \le \varepsilon$.
2. **Cheng--Lu (1985) sparse dyadic counterexample** (`PaperLib.NumericalAnalysis.chengLuRoot`): the root $p = \sum_{k=1}^{\infty} 2^{-k^2} \in (0, 1)$, for which every continuous function $f : \mathbb{R} \to \mathbb{R}$ on $[0, 1]$ with $f(0)\,f(1) < 0$ and unique root $p$ produces exact bisection brackets matching binary truncations of $p$. Along $i = (n + 1)^2 - 1$, the actual error ratio $|p_{i+1} - p| / |p_i - p|$ exceeds $2^{2n + 1}$ while dropping below $1/2$ at the very next step, refuting eventual monotonicity of error ratios, eventual error decrease, and quotient-linear convergence, contrasted with exact constant ratio $1/2$ on $x - 1/3$ over $[0, 1]$.

**Main definitions**

- `PaperLib.NumericalAnalysis.multisectionBound`: worst-case $N$-section bracket error bound $B_i = (b - a) / N^i$.
- `PaperLib.NumericalAnalysis.chengLuTerm`: $k$-th term $2^{-(k+1)^2}$ of the sparse dyadic series.
- `PaperLib.NumericalAnalysis.chengLuRoot`: sparse dyadic root $p = \sum_{k=0}^\infty 2^{-(k+1)^2}$.
- `PaperLib.NumericalAnalysis.chengLuTrunc`: dyadic prefix sum $\sum_{k < \lfloor \sqrt{i} \rfloor} 2^{-(k+1)^2}$.

**Main results**

- **Worst-case error bound**: `PaperLib.NumericalAnalysis.multisectionBound_zero`, `PaperLib.NumericalAnalysis.multisectionBound_succ`, `PaperLib.NumericalAnalysis.multisectionBound_succ_two`, `PaperLib.NumericalAnalysis.multisectionBound_succ_le_half`, `PaperLib.NumericalAnalysis.multisectionBound_pos`, `PaperLib.NumericalAnalysis.multisectionBound_succ_div`, `PaperLib.NumericalAnalysis.exists_multisectionBound_le`, `PaperLib.NumericalAnalysis.tendsto_multisectionBound_zero`, `PaperLib.NumericalAnalysis.abs_multisectionMidpoint_sub_le_multisectionBound`, `PaperLib.NumericalAnalysis.exists_root_forall_abs_multisectionMidpoint_sub_le_multisectionBound`.
- **Cheng--Lu counterexample**: `PaperLib.NumericalAnalysis.summable_chengLuTerm`, `PaperLib.NumericalAnalysis.chengLuRoot_mem_Ioo`, `PaperLib.NumericalAnalysis.chengLuRoot_approx`, `PaperLib.NumericalAnalysis.multisectionBracket_chengLu_eq`, `PaperLib.NumericalAnalysis.multisectionMidpoint_chengLu_eq`, `PaperLib.NumericalAnalysis.multisectionMidpoint_chengLu_ne`, `PaperLib.NumericalAnalysis.abs_multisectionMidpoint_chengLu_sq_pred_lt`, `PaperLib.NumericalAnalysis.abs_multisectionMidpoint_chengLu_sq_gt`, `PaperLib.NumericalAnalysis.chengLu_error_ratio_gt`, `PaperLib.NumericalAnalysis.chengLu_error_ratio_succ_sq_lt`, `PaperLib.NumericalAnalysis.chengLu_not_eventually_antitone_ratio`, `PaperLib.NumericalAnalysis.chengLu_not_eventually_antitone_error`, `PaperLib.NumericalAnalysis.chengLu_not_quotient_linear`.
- **Linear-convergence contrast**: `PaperLib.NumericalAnalysis.bisection_sub_one_third_error_eq`, `PaperLib.NumericalAnalysis.bisection_sub_one_third_ratio_eq`.

**Literature-linked results**

- *theorem, exact match* — Proves R-linear convergence of multisectionBound to 0 and midpoint error bounded by B_i, proves exact binary-truncation brackets for p = ∑ 2^{−k²} causing error ratios to blow up past 2^{2n+1} and dip below 1/2 (disproving eventual monotonicity and Q-linearity), and contrasts with the constant ratio 1/2 for p = 1/3. (10 declarations; Kaufman & Lenker 1986)

**Sources**: [Kaufman & Lenker 1986](https://doi.org/10.1080/00029890.1986.11971744), *Linear Convergence and the Bisection Algorithm*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*


### Schröder Root Branches and Multiple-Zero Cofactor Calculus

`PaperLib.NumericalAnalysis.RootFinding.SchroederBranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/SchroederBranch.lean) · 85 public theorems · 9 definitions · 1,006 lines

This module develops the local analytic theory of multiple roots and the canonical Schröder $m$-th root branch underlying multipoint root-finding methods for roots of known multiplicity $m \ge 1$:

1. **Simple and multiple zero predicates and normalized Taylor ratios**: `IsSimpleZero`, `IsMultipleZero`, holomorphic neighborhood criteria over $\mathbb{C}$, and the normalized Taylor coefficient ratios `simpleTaylorRatio` ($d_r = f^{(r+1)}(\alpha) / ((r+1)!\,f'(\alpha))$) and `multipleTaylorRatio` ($c_r = (m! / (m+r)!) \, f^{(m+r)}(\alpha) / f^{(m)}(\alpha)$).
2. **Choice-free cofactor factorization via iterated `dslope`**: `multipleZeroCofactor` defined as the $m$-fold divided difference $(\mathrm{swap}\;\mathrm{dslope}\;\alpha)^{[m]} f$, yielding the global identity $f(x) = (x - \alpha)^m g(x)$ with $g(\alpha) = f^{(m)}(\alpha) / m! \neq 0$, normalized cofactor derivatives $g^{(r)}(\alpha) / (r!\,g(\alpha)) = c_r$, factored derivative representation, and punctured-neighborhood nonvanishing of $f$ and $f'$.
3. **Schröder algebraic bridge, exact Taylor ratios $(d_1, d_2, d_3)$, and the canonical complex branch `schroederRoot`**: field-level algebraic bridge identities relating Newton steps and two- and three-point function ratios of an $m$-th root branch $F$ ($F^m = f$) to those of $f$, closed-form expressions for $(d_1, d_2, d_3)$ of $F$ in terms of $(c_1, c_2, c_3)$ of $f$, and the slit-plane normalized branch `schroederRoot` on $\mathbb{C}$ with root-of-unity uniqueness and branch-independent function ratios $F(y) / F(x)$.
4. **Principal complex $m$-th root and real odd $m$-th root**: `principalRoot` on $\mathbb{C}$ with polar representation and principal-sector inversion on $(-\pi/m, \pi/m]$, together with `oddRealRoot` on $\mathbb{R}$ and its order isomorphism for odd $m$.

**Main declarations**

- **Zero predicates and Taylor ratios**: `IsSimpleZero`, `isSimpleZero_iff`, `IsMultipleZero`, `isMultipleZero_iff`, `isMultipleZero_one_iff_isSimpleZero`, `IsMultipleZero.of_eventually_differentiableAt`, `simpleTaylorRatio`, `simpleTaylorRatio_def`, `simpleTaylorRatio_zero`, `multipleTaylorRatio`, `multipleTaylorRatio_def`, `multipleTaylorRatio_zero`, `multipleTaylorRatio_one_eq_simpleTaylorRatio`.
- **Iterated `dslope` cofactor**: `multipleZeroCofactor`, `multipleZeroCofactor_def`, `IsMultipleZero.analyticAt_cofactor`, `IsMultipleZero.eq_pow_mul_cofactor`, `IsMultipleZero.cofactor_apply_self`, `IsMultipleZero.cofactor_ne_zero`, `IsMultipleZero.analyticOrderAt_eq`, `IsMultipleZero.iteratedDeriv_cofactor_div`, `IsMultipleZero.deriv_eq_pow_mul_of_differentiableAt`, `IsMultipleZero.deriv_eq_pow_mul`, `IsMultipleZero.eventually_ne_zero_nhdsNE`, `IsMultipleZero.eventually_deriv_ne_zero_nhdsNE`.
- **Schröder branch, algebraic bridge, and Taylor ratios**: `deriv_eq_of_eventually_pow_eq`, `deriv_ne_zero_of_eventually_pow_eq`, `schroeder_div_deriv_eq`, `schroeder_two_point_div_deriv_eq`, `schroeder_three_point_div_deriv_eq`, `schroeder_div_pow_eq`, `schroeder_three_point_div_eq`, `IsMultipleZero.isSimpleZero_of_pow_eq`, `IsMultipleZero.simpleTaylorRatio_one_of_pow_eq`, `IsMultipleZero.simpleTaylorRatio_two_of_pow_eq`, `IsMultipleZero.simpleTaylorRatio_three_of_pow_eq`, `schroederRoot`, `schroederRoot_def`, `schroederRoot_self`, `IsMultipleZero.isSimpleZero_schroederRoot`, `IsMultipleZero.deriv_schroederRoot`, `IsMultipleZero.schroederRoot_pow_eq_apply`, `IsMultipleZero.schroederRoot_pow_eq`, `IsMultipleZero.exists_root_of_unity_eq_mul_schroederRoot`, `IsMultipleZero.exists_nhds_div_eq_div_schroederRoot`, `IsMultipleZero.eventually_div_eq_div_schroederRoot`.
- **Principal complex root and real odd root**: `principalRoot`, `principalRoot_def`, `principalRoot_eq_polar`, `norm_principalRoot`, `arg_principalRoot`, `pow_principalRoot`, `principalRoot_pow_of_mem_sector`, `principalRoot_pow_of_abs_arg_lt`, `oddRealRoot`, `oddRealRoot_def`, `pow_oddRealRoot`, `oddRealRoot_pow`, `oddRealRootOrderIso`, `continuous_oddRealRoot`, `oddRealRoot_mul`, `isMultipleZero_cube_mul_exp`, `principalRoot_sq_neg_one_ne`, `oddRealRoot_sq_neg_one_ne`.

**Literature-linked results**

- *theorem, exact match* — Proves isolated-zero nonvanishing, coincidence of m = 1 multiplicity with simple zeros and Taylor ratios, algebraic/order properties of odd real roots, and concrete multiple-zero and branch-cut witnesses. (8 declarations; Stoer & Bulirsch 2002)

**Sources**: [Petković 2010](https://doi.org/10.1137/090758763), *On a General Class of Multipoint Root-Finding Methods of High Computational Efficiency*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*


### Multiple-Zero Three-Point Schröder Root-Ratio Transfer

`PaperLib.NumericalAnalysis.RootFinding.SchroederThreePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/SchroederThreePoint.lean) · 36 public theorems · 5 definitions · 735 lines

This module transfers the simple-zero two-weight three-point iteration theory from `PaperLib.NumericalAnalysis.RootFinding.ThreePoint` to analytic zeros of arbitrary known multiplicity `m ≥ 1` via Schröder `m`-th root branches:

1. **Branch-parametric step and eighth-order error constant**: `schroederThreePointBranchStep` and `schroederThreePointErrorConst`.
2. **Branch reduction and lower- and eighth-order error cascade**: neighborhood agreement with `threePointWeightStep P Q F` (handling `F y = 0` without auxiliary assumptions on `P` or `Q`), `IsMultipleZero.simpleThreePointErrorConst_eq_schroederThreePointErrorConst`, sixth- and seventh-order error constants, and sharp eighth-order convergence and ball contraction.
3. **Canonical complex step and principal-root realization**: `schroederThreePointStep` on `schroederRoot f α m`, branch-independence near `α`, `principalThreePointStep` on `ℂ`, global agreement at `m = 1`, and half-open and open principal-sector agreement.
4. **Real signed odd-root step**: `oddRealThreePointStep` on `ℝ` and unconditional sixth-, seventh-, and eighth-order convergence on two-sided real neighborhoods for odd `m`.

**Main declarations**

- **Branch-parametric step and error constant**: `schroederThreePointBranchStep`, `schroederThreePointBranchStep_def`, `schroederThreePointBranchStep_eq_twoPoint`, `schroederThreePointBranchStep_of_map_eq_zero`, `schroederThreePointErrorConst`, `schroederThreePointErrorConst_def`.
- **Branch reduction and cascade**: `schroederThreePointBranchStep_eq_threePointWeightStep`, `IsMultipleZero.simpleThreePointErrorConst_eq_schroederThreePointErrorConst`, `IsMultipleZero.hasAsymptoticErrorConst_schroederThreePointBranchStep_six`, `IsMultipleZero.hasAsymptoticErrorConst_schroederThreePointBranchStep_seven`, `IsMultipleZero.hasConvergenceOrderAt_schroederThreePointBranchStep_seven`, `IsMultipleZero.hasAsymptoticErrorConst_schroederThreePointBranchStep_seven_of_eq`, `IsMultipleZero.hasAsymptoticErrorConst_schroederThreePointBranchStep`, `IsMultipleZero.hasConvergenceOrderAt_schroederThreePointBranchStep`, `IsMultipleZero.exists_ball_iterate_tendsto_schroederThreePointBranchStep`.
- **Complex and principal-root steps**: `schroederThreePointStep`, `schroederThreePointStep_def`, `schroederThreePointStep_of_map_eq_zero`, `IsMultipleZero.eventually_schroederThreePointBranchStep_eq`, `IsMultipleZero.hasAsymptoticErrorConst_schroederThreePointStep_six`, `IsMultipleZero.hasAsymptoticErrorConst_schroederThreePointStep_seven`, `IsMultipleZero.hasConvergenceOrderAt_schroederThreePointStep_seven`, `IsMultipleZero.hasAsymptoticErrorConst_schroederThreePointStep_seven_of_eq`, `IsMultipleZero.hasAsymptoticErrorConst_schroederThreePointStep`, `IsMultipleZero.hasConvergenceOrderAt_schroederThreePointStep`, `IsMultipleZero.exists_ball_iterate_tendsto_schroederThreePointStep`, `principalThreePointStep`, `principalThreePointStep_def`, `principalThreePointStep_of_map_eq_zero`, `IsMultipleZero.principalThreePointStep_one_eq_schroederThreePointStep`, `IsMultipleZero.principalThreePointStep_eq_schroederThreePointStep_of_mem_sector`, `IsMultipleZero.principalThreePointStep_eq_schroederThreePointStep_of_abs_arg_lt`, `IsMultipleZero.principalRoot_three_point_div_eq`.
- **Real odd-multiplicity step**: `oddRealThreePointStep`, `oddRealThreePointStep_def`, `oddRealThreePointStep_of_map_eq_zero`, `IsMultipleZero.hasAsymptoticErrorConst_oddRealThreePointStep_six`, `IsMultipleZero.hasAsymptoticErrorConst_oddRealThreePointStep_seven_of_eq`, `IsMultipleZero.hasAsymptoticErrorConst_oddRealThreePointStep`, `IsMultipleZero.hasConvergenceOrderAt_oddRealThreePointStep`, `IsMultipleZero.exists_ball_iterate_tendsto_oddRealThreePointStep`.

**Literature-linked results**

- *theorem, exact match* — Reduces multiple-zero three-point steps to simple-zero three-point weight-function iterations on Schröder root branches, establishes exact sixth-, seventh-, and eighth-order asymptotic error constants and local ball contraction, and proves sectorial agreement with principal complex roots. (9 declarations; Džunić & Petković 2013)

**Sources**: [Džunić & Petković 2013](https://doi.org/10.1016/j.cam.2013.05.013), *On generalized biparametric multipoint root finding methods with memory*; [Petković 2011](https://doi.org/10.1137/100805340), *Remarks on “On a General Class of Multipoint Root-Finding Methods of High Computational Efficiency”*


### Horner Polynomial Derivatives and Simultaneous Synthetic-Division Horner Evaluation

`PaperLib.NumericalAnalysis.RootFinding.SimultaneousHorner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/SimultaneousHorner.lean) · 33 public theorems · 11 definitions · 628 lines

This module develops commutative-semiring and commutative-ring Horner evaluators for univariate polynomials and their first two derivatives:

1. **Horner polynomial and derivative bridges (`hornerPolyEval`, `hornerDeriv1Eval`, `hornerDeriv2Eval`)**: instantiates `NumericalAnalysis.hornerEval` from `PaperLib.NumericalAnalysis.IntervalArithmetic.Horner` to evaluate any `p : Polynomial R` along with `p.derivative` and `p.derivative.derivative` over arbitrary commutative semirings `R`, proving exact agreement (`hornerPolyEval_eq_eval`, `hornerDeriv1Eval_eq_eval_derivative`, `hornerDeriv2Eval_eq_eval_derivative2`).
2. **Simultaneous synthetic-division Horner evaluation (`simHornerF`, `simHornerDF`, `simHornerDDF`, `simHornerFinalF`, `simHornerVal`, `simHornerDeriv1`, `simHornerDeriv2`)**: single-pass simultaneous recurrence computing a degree-`(n + 1)` polynomial and its first two derivatives over any commutative ring `R`, with step-by-step closed-form loop invariants, exactness theorems for `2 ≤ n`, and agreement with `NumericalAnalysis.halleyPolyStep` over arbitrary fields.

**Main declarations**

- `NumericalAnalysis.hornerPolyEval`, `NumericalAnalysis.hornerPolyEval_def`, `NumericalAnalysis.hornerPolyEval_eq_eval`, `NumericalAnalysis.hornerDeriv1Eval`, `NumericalAnalysis.hornerDeriv1Eval_def`, `NumericalAnalysis.hornerDeriv1Eval_eq_eval_derivative`, `NumericalAnalysis.hornerDeriv2Eval`, `NumericalAnalysis.hornerDeriv2Eval_def`, `NumericalAnalysis.hornerDeriv2Eval_eq_eval_derivative2`.
- `NumericalAnalysis.simHornerF`, `NumericalAnalysis.simHornerF_def`, `NumericalAnalysis.simHornerF_zero`, `NumericalAnalysis.simHornerF_succ`, `NumericalAnalysis.simHornerDF`, `NumericalAnalysis.simHornerDF_def`, `NumericalAnalysis.simHornerDF_zero`, `NumericalAnalysis.simHornerDF_succ`, `NumericalAnalysis.simHornerDDF`, `NumericalAnalysis.simHornerDDF_def`, `NumericalAnalysis.simHornerDDF_zero`, `NumericalAnalysis.simHornerDDF_succ`, `NumericalAnalysis.simHornerFinalF`, `NumericalAnalysis.simHornerFinalF_def`, `NumericalAnalysis.simHornerFinalF_apply`, `NumericalAnalysis.simHornerVal`, `NumericalAnalysis.simHornerVal_def`, `NumericalAnalysis.simHornerVal_apply`, `NumericalAnalysis.simHornerDeriv1`, `NumericalAnalysis.simHornerDeriv1_def`, `NumericalAnalysis.simHornerDeriv1_apply`, `NumericalAnalysis.simHornerDeriv2`, `NumericalAnalysis.simHornerDeriv2_def`, `NumericalAnalysis.simHornerDeriv2_apply`.
- `NumericalAnalysis.simHornerF_eq`, `NumericalAnalysis.simHornerDF_eq`, `NumericalAnalysis.two_mul_simHornerDDF_eq`, `NumericalAnalysis.simHornerVal_eq_sum`, `NumericalAnalysis.simHornerDeriv1_eq_sum`, `NumericalAnalysis.simHornerDeriv2_eq_sum`, `NumericalAnalysis.simHornerVal_eq_eval`, `NumericalAnalysis.simHornerDeriv1_eq_eval_derivative`, `NumericalAnalysis.simHornerDeriv2_eq_eval_derivative2`, `NumericalAnalysis.halleyPolyStep_eq_simHorner`.

**Literature-linked results**

- *theorem, exact match* — Exactness of standalone and simultaneous Horner recurrences for polynomial value and derivatives up to order 2, yielding Halley's polynomial step. (5 declarations; Knuth 1981; Higham 2002)

**Sources**: [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Volume 2: Seminumerical Algorithms*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*


### Derivative-Free Steffensen Solvers, Memory Acceleration, and Polyak Steps

`PaperLib.NumericalAnalysis.RootFinding.Steffensen.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/Steffensen/Basic.lean) · 60 public theorems · 17 definitions · 761 lines

Derivative-free Steffensen divided-difference root-finding and system-solving operators on $\mathbb{R}$ and $\mathbb{R}^k$:

- **Scalar $g$-modified Steffensen scheme (`PaperLib.NumericalAnalysis.steffensenDerivEst`, `PaperLib.NumericalAnalysis.steffensenStep`, `PaperLib.NumericalAnalysis.steffensenIter`)**: divided-difference slope `dslope f x (x + g (f x))` avoiding division-by-zero degeneracy at roots via `deriv f x`, off-root quotient identity, root-limit derivative recovery, affine one-step exactness, and iterated fixed-point trajectories.
- **Constant-parameter and memory-accelerated schemes (`PaperLib.NumericalAnalysis.unifiedSteffensenKernel`, `PaperLib.NumericalAnalysis.constGammaSteffensenStep`, `PaperLib.NumericalAnalysis.accelSteffensenNext`, `PaperLib.NumericalAnalysis.accelSteffensenState`, `PaperLib.NumericalAnalysis.accelSteffensenIter`, `PaperLib.NumericalAnalysis.accelSteffensenGamma`)**: unified kernel $K_g(u, v) = g(u v)$, constant-gain step $g(y) = \gamma y$, two-state memory iteration $(x_{n+1}, \gamma_{n+1}) = (x_n - f(x_n)/\Gamma_n, -1/\Gamma_n)$, and root preservation under simple-root regularity.
- **Multidimensional Jacobian, system solver, and Polyak–Steffensen step (`PaperLib.NumericalAnalysis.steffensenPartialEst`, `PaperLib.NumericalAnalysis.steffensenJacobian`, `PaperLib.NumericalAnalysis.steffensenSystemStep`, `PaperLib.NumericalAnalysis.steffensenSystemIter`, `PaperLib.NumericalAnalysis.steffensenSystemEvalCount`, `PaperLib.NumericalAnalysis.steffensenGradEst`, `PaperLib.NumericalAnalysis.polyakSteffensenStep`, `PaperLib.NumericalAnalysis.polyakSteffensenIter`)**: coordinate divided-difference Jacobian matching `NumericalAnalysis.jacobianMatrix` at differentiable roots, $k^2 + k$ scalar component evaluation count, one-step exactness on invertible affine systems, derivative-free gradient estimate, and one-step hyperplane root projection for `PaperLib.NumericalAnalysis.polyakSteffensenStep`.

**Main declarations**

- **Scalar Steffensen**: `PaperLib.NumericalAnalysis.steffensenDerivEst`, `PaperLib.NumericalAnalysis.steffensenDerivEst_def`, `PaperLib.NumericalAnalysis.steffensenDerivEst_id`, `PaperLib.NumericalAnalysis.steffensenDerivEst_of_ne`, `PaperLib.NumericalAnalysis.steffensenDerivEst_of_root`, `PaperLib.NumericalAnalysis.steffensenDerivEst_const_mul`, `PaperLib.NumericalAnalysis.steffensenDerivEst_affine`, `PaperLib.NumericalAnalysis.steffensenStep`, `PaperLib.NumericalAnalysis.steffensenStep_def`, `PaperLib.NumericalAnalysis.steffensenStep_of_root`, `PaperLib.NumericalAnalysis.steffensenStep_affine`, `PaperLib.NumericalAnalysis.steffensenIter`, `PaperLib.NumericalAnalysis.steffensenIter_def`, `PaperLib.NumericalAnalysis.steffensenIter_zero`, `PaperLib.NumericalAnalysis.steffensenIter_succ`, `PaperLib.NumericalAnalysis.steffensenIter_of_root`.
- **Constant-gain and memory-accelerated Steffensen**: `PaperLib.NumericalAnalysis.unifiedSteffensenKernel`, `PaperLib.NumericalAnalysis.unifiedSteffensenKernel_def`, `PaperLib.NumericalAnalysis.unifiedSteffensenKernel_apply`, `PaperLib.NumericalAnalysis.constGammaSteffensenStep`, `PaperLib.NumericalAnalysis.constGammaSteffensenStep_def`, `PaperLib.NumericalAnalysis.constGammaSteffensenStep_eq_unified`, `PaperLib.NumericalAnalysis.constGammaSteffensenStep_of_root`, `PaperLib.NumericalAnalysis.constGammaSteffensenStep_affine`, `PaperLib.NumericalAnalysis.accelSteffensenNext`, `PaperLib.NumericalAnalysis.accelSteffensenNext_def`, `PaperLib.NumericalAnalysis.accelSteffensenState`, `PaperLib.NumericalAnalysis.accelSteffensenState_def`, `PaperLib.NumericalAnalysis.accelSteffensenState_zero`, `PaperLib.NumericalAnalysis.accelSteffensenState_succ`, `PaperLib.NumericalAnalysis.accelSteffensenIter`, `PaperLib.NumericalAnalysis.accelSteffensenIter_def`, `PaperLib.NumericalAnalysis.accelSteffensenGamma`, `PaperLib.NumericalAnalysis.accelSteffensenGamma_def`, `PaperLib.NumericalAnalysis.accelSteffensenIter_zero`, `PaperLib.NumericalAnalysis.accelSteffensenGamma_zero`, `PaperLib.NumericalAnalysis.accelSteffensenIter_succ`, `PaperLib.NumericalAnalysis.accelSteffensenIter_succ_eq_steffensenStep`, `PaperLib.NumericalAnalysis.accelSteffensenGamma_succ`, `PaperLib.NumericalAnalysis.accelSteffensenState_of_root`, `PaperLib.NumericalAnalysis.accelSteffensenGamma_of_root_succ`.
- **Multidimensional systems and Polyak–Steffensen**: `PaperLib.NumericalAnalysis.steffensenPartialEst`, `PaperLib.NumericalAnalysis.steffensenPartialEst_def`, `PaperLib.NumericalAnalysis.steffensenPartialEst_of_ne`, `PaperLib.NumericalAnalysis.steffensenPartialEst_of_root`, `PaperLib.NumericalAnalysis.steffensenJacobian`, `PaperLib.NumericalAnalysis.steffensenJacobian_def`, `PaperLib.NumericalAnalysis.steffensenJacobian_apply`, `PaperLib.NumericalAnalysis.steffensenJacobian_eq_jacobian_of_root`, `PaperLib.NumericalAnalysis.steffensenJacobian_linear`, `PaperLib.NumericalAnalysis.steffensenSystemStep`, `PaperLib.NumericalAnalysis.steffensenSystemStep_def`, `PaperLib.NumericalAnalysis.steffensenSystemStep_of_root`, `PaperLib.NumericalAnalysis.steffensenSystemStep_linear`, `PaperLib.NumericalAnalysis.steffensenSystemIter`, `PaperLib.NumericalAnalysis.steffensenSystemIter_def`, `PaperLib.NumericalAnalysis.steffensenSystemIter_zero`, `PaperLib.NumericalAnalysis.steffensenSystemIter_succ`, `PaperLib.NumericalAnalysis.steffensenSystemIter_of_root`, `PaperLib.NumericalAnalysis.steffensenSystemEvalCount`, `PaperLib.NumericalAnalysis.steffensenSystemEvalCount_def`, `PaperLib.NumericalAnalysis.steffensenSystemEvalCount_eq_mul_add_one`, `PaperLib.NumericalAnalysis.steffensenGradEst`, `PaperLib.NumericalAnalysis.steffensenGradEst_def`, `PaperLib.NumericalAnalysis.steffensenGradEst_apply`, `PaperLib.NumericalAnalysis.steffensenGradEst_of_ne`, `PaperLib.NumericalAnalysis.steffensenGradEst_of_root`, `PaperLib.NumericalAnalysis.steffensenGradEst_linear`, `PaperLib.NumericalAnalysis.polyakSteffensenStep`, `PaperLib.NumericalAnalysis.polyakSteffensenStep_def`, `PaperLib.NumericalAnalysis.polyakSteffensenStep_of_root`, `PaperLib.NumericalAnalysis.polyakSteffensenStep_linear`, `PaperLib.NumericalAnalysis.polyakSteffensenIter`, `PaperLib.NumericalAnalysis.polyakSteffensenIter_def`, `PaperLib.NumericalAnalysis.polyakSteffensenIter_zero`, `PaperLib.NumericalAnalysis.polyakSteffensenIter_succ`, `PaperLib.NumericalAnalysis.polyakSteffensenIter_of_root`.

**Literature-linked results**

- *theorem, exact match* — Proves exact derivative/Jacobian recovery at roots, one-step exactness on affine maps, evaluation-count formulas, and algebraic step identities for scalar, accelerated, and system Steffensen schemes. (9 declarations; Steffensen 1933; Petković, Neta, Petković & Dunić 2013; Grau-Sánchez, Grau & Noguera 2010; Ortega & Rheinboldt 2000)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Dennis & Schnabel 1996](https://doi.org/10.1137/1.9781611971200), *Numerical Methods for Unconstrained Optimization and Nonlinear Equations*; [Kelley 1995](https://doi.org/10.1137/1.9781611970944), *Iterative Methods for Linear and Nonlinear Equations*; [Steffensen 1933](https://doi.org/10.1080/03461238.1933.10419209), *Remarks on iteration.*; [Petković, Neta, Petković & Dunić 2013](https://doi.org/10.1016/j.amc.2013.10.072), *Multipoint methods for solving nonlinear equations: A survey*; [Grau-Sánchez, Noguera & Amat 2012](https://doi.org/10.1016/j.cam.2012.06.005), *On the approximation of derivatives using divided difference operators preserving the local convergence order of iterative methods*; [Grau-Sánchez, Grau & Noguera 2010](https://doi.org/10.1016/j.cam.2010.09.019), *Frozen divided difference scheme for solving systems of nonlinear equations*


### Scalar Convergence and Derivative Analysis of Steffensen and Memory-Accelerated Methods

`PaperLib.NumericalAnalysis.RootFinding.Steffensen.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/Steffensen/Convergence.lean) · 16 public theorems · 0 definitions · 842 lines

Local Q-quadratic convergence rates, exact integral and derivative formulas, Approximated Computational Order of Convergence (ACOC) recovery, and silver-ratio error decay for memory-accelerated Steffensen iterations on $\mathbb{R}$.

**Main declarations**

- `PaperLib.NumericalAnalysis.steffensenDerivEst_eq_integral`, `PaperLib.NumericalAnalysis.hasDerivAt_steffensenDerivEst`, `PaperLib.NumericalAnalysis.hasDerivAt_steffensenDerivEst_of_eq_zero`, `PaperLib.NumericalAnalysis.deriv_steffensenDerivEst_at_root`, `PaperLib.NumericalAnalysis.contDiffAt_steffensenDerivEst`, `PaperLib.NumericalAnalysis.contDiffAt_steffensenDerivEst_of_eq_zero`, `PaperLib.NumericalAnalysis.hasDerivAt_steffensenStep`, `PaperLib.NumericalAnalysis.deriv_steffensenStep_at_root`, `PaperLib.NumericalAnalysis.secondDeriv_steffensenStep`, `PaperLib.NumericalAnalysis.secondDeriv_steffensenStep_at_root`.
- `PaperLib.NumericalAnalysis.exists_quadratic_step_bound_steffensen`, `PaperLib.NumericalAnalysis.exists_quadratic_convergence_steffensenIter`, `PaperLib.NumericalAnalysis.tendsto_asymptotic_ratio_steffensenIter`, `PaperLib.NumericalAnalysis.tendsto_acocOrder_steffensenIter`.
- `PaperLib.NumericalAnalysis.exists_silverRatio_bound_accelSteffensenIter`.
- `PaperLib.NumericalAnalysis.steffensenStep_sq_sub_two_secondDeriv`.

**Literature-linked results**

- *theorem, exact match* — Proves exact root derivatives of the Steffensen iteration map, local Q-quadratic convergence, asymptotic error constant and ACOC = 2 limits, and silver-ratio (1 + sqrt(2)) R-order error bounds for memory-accelerated Steffensen. (9 declarations; Steffensen 1933; Petković, Neta, Petković & Dunić 2013; Cordero & Torregrosa 2007; Grau-Sánchez, Noguera & Amat 2012)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Quarteroni, Sacco & Saleri 2006](https://doi.org/10.1007/b98885), *Numerical Mathematics*; [Steffensen 1933](https://doi.org/10.1080/03461238.1933.10419209), *Remarks on iteration.*; [Petković, Neta, Petković & Dunić 2013](https://doi.org/10.1016/j.amc.2013.10.072), *Multipoint methods for solving nonlinear equations: A survey*; [Cordero & Torregrosa 2007](https://doi.org/10.1016/j.amc.2007.01.062), *Variants of Newton’s Method using fifth-order quadrature formulas*; [Grau-Sánchez, Noguera & Amat 2012](https://doi.org/10.1016/j.cam.2012.06.005), *On the approximation of derivatives using divided difference operators preserving the local convergence order of iterative methods*


### Local Lipschitz, Taylor, Divided-Difference, and Contraction Bounds

`PaperLib.NumericalAnalysis.RootFinding.Steffensen.NormBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/Steffensen/NormBounds.lean) · 13 public theorems · 0 definitions · 320 lines

Shared local analytic estimates on balls and closed intervals used across the convergence proofs for Steffensen-type methods: convex segment inclusion, Lipschitz perturbation bounds, first- and second-order $C^2$ Taylor remainder estimates on closed balls, integral slope Lipschitz bounds, and Q-quadratic contraction convergence.

**Main declarations**

- `PaperLib.NumericalAnalysis.uIcc_subset_of_convex`, `PaperLib.NumericalAnalysis.mul_div_add_one_le`, `PaperLib.NumericalAnalysis.perturbation_norm_le_of_lip`, `PaperLib.NumericalAnalysis.closedBall_half_fx_bound`, `PaperLib.NumericalAnalysis.sub_eq_integral_fderiv_closedBall`, `PaperLib.NumericalAnalysis.lip_of_norm_fderiv_le`, `PaperLib.NumericalAnalysis.exists_ball_norm_le_of_continuousAt`, `PaperLib.NumericalAnalysis.exists_closedBall_contDiff_bounds`, `PaperLib.NumericalAnalysis.dslope_symm`, `PaperLib.NumericalAnalysis.dslope_eq_integral_of_contDiffOn_uIcc`, `PaperLib.NumericalAnalysis.dslope_sub_dslope_le_of_lip_deriv`, `PaperLib.NumericalAnalysis.tendsto_of_quadratic_contraction`, `PaperLib.NumericalAnalysis.exists_lip_bound_at`.

**Literature-linked results**

- *theorem, exact match* — Proves integral mean-value and Taylor remainder estimates, divided-difference Lipschitz stability, and convergence of locally quadratically contracting sequences. (7 declarations; Ortega & Rheinboldt 2000; Dennis & Schnabel 1996; Grau-Sánchez, Noguera & Amat 2012)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Dennis & Schnabel 1996](https://doi.org/10.1137/1.9781611971200), *Numerical Methods for Unconstrained Optimization and Nonlinear Equations*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Grau-Sánchez, Noguera & Amat 2012](https://doi.org/10.1016/j.cam.2012.06.005), *On the approximation of derivatives using divided difference operators preserving the local convergence order of iterative methods*


### Approximated Computational Order of Convergence (ACOC)

`PaperLib.NumericalAnalysis.RootFinding.Steffensen.OrderEstimator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/Steffensen/OrderEstimator.lean) · 10 public theorems · 1 definitions · 594 lines

Flags: 1 formalization caveat

Asymptotic convergence-order theory for the root-independent Approximated Computational Order of Convergence (ACOC) estimator (Cordero and Torregrosa, 2007) on scalar sequences $x : \mathbb{N} \to \mathbb{R}$: $$\hat{p}_n = \frac{\ln(|x_{n+1} - x_n| / |x_n - x_{n-1}|)}{\ln(|x_n - x_{n-1}| / |x_{n-1} - x_{n-2}|)}.$$

**Main declarations**

- **Estimator and algebraic invariances**: `PaperLib.NumericalAnalysis.acocOrder`, `PaperLib.NumericalAnalysis.acocOrder_def`, `PaperLib.NumericalAnalysis.acocOrder_const`, `PaperLib.NumericalAnalysis.acocOrder_add_const`, `PaperLib.NumericalAnalysis.acocOrder_smul`.
- **Asymptotic order recovery**: `PaperLib.NumericalAnalysis.tendsto_acocOrder_of_rpow`, `PaperLib.NumericalAnalysis.tendsto_acocOrder_two`, `PaperLib.NumericalAnalysis.tendsto_acocOrder_one_of_linear`, `PaperLib.NumericalAnalysis.tendsto_acocOrder_silverRatio`.
- **Concrete witnesses**: `PaperLib.NumericalAnalysis.tendsto_acocOrder_geom_half`, `PaperLib.NumericalAnalysis.tendsto_acocOrder_quad_two_pow`.

**Literature-linked results**

- *theorem, exact match* — Proves affine invariance and asymptotic order recovery of the ACOC estimator for general order p, linear (p = 1), quadratic (p = 2), and silver-ratio (p = 1 + sqrt(2)) convergent sequences. (7 declarations; Cordero & Torregrosa 2007; Petković, Neta, Petković & Dunić 2013)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Quarteroni, Sacco & Saleri 2006](https://doi.org/10.1007/b98885), *Numerical Mathematics*; [Cordero & Torregrosa 2007](https://doi.org/10.1016/j.amc.2007.01.062), *Variants of Newton’s Method using fifth-order quadrature formulas*; [Petković, Neta, Petković & Dunić 2013](https://doi.org/10.1016/j.amc.2013.10.072), *Multipoint methods for solving nonlinear equations: A survey*


### Multidimensional Convergence of Steffensen and Polyak–Steffensen Methods

`PaperLib.NumericalAnalysis.RootFinding.Steffensen.SystemConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/Steffensen/SystemConvergence.lean) · 2 public theorems · 0 definitions · 666 lines

Local Q-quadratic convergence of the coordinate-difference Newton–Steffensen system method `PaperLib.NumericalAnalysis.steffensenSystemIter` near a nonsingular root of $f : \mathbb{R}^k \to \mathbb{R}^k$, and quadratic residual decay with trajectory convergence for the scalar-field Polyak–Steffensen method `PaperLib.NumericalAnalysis.polyakSteffensenIter` near a non-stationary root of $f : \mathbb{R}^k \to \mathbb{R}$.

**Main declarations**

- `PaperLib.NumericalAnalysis.exists_quadratic_convergence_steffensenSystemIter`, `PaperLib.NumericalAnalysis.exists_quadratic_residual_polyakSteffensenIter`.

**Literature-linked results**

- *theorem, exact match* — Proves local Q-quadratic convergence of the multidimensional coordinate-difference Steffensen solver near nonsingular roots and quadratic residual decay for the Polyak-Steffensen iteration. (2 declarations; Ortega & Rheinboldt 2000; Grau-Sánchez, Grau & Noguera 2010; Grau-Sánchez, Noguera & Amat 2012)

**Sources**: [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Dennis & Schnabel 1996](https://doi.org/10.1137/1.9781611971200), *Numerical Methods for Unconstrained Optimization and Nonlinear Equations*; [Kelley 1995](https://doi.org/10.1137/1.9781611970944), *Iterative Methods for Linear and Nonlinear Equations*; [Grau-Sánchez, Grau & Noguera 2010](https://doi.org/10.1016/j.cam.2010.09.019), *Frozen divided difference scheme for solving systems of nonlinear equations*; [Grau-Sánchez, Noguera & Amat 2012](https://doi.org/10.1016/j.cam.2012.06.005), *On the approximation of derivatives using divided difference operators preserving the local convergence order of iterative methods*


### Two-Weight Three-Point Simple-Zero Multipoint Root-Finding Methods

`PaperLib.NumericalAnalysis.RootFinding.ThreePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/ThreePoint.lean) · 16 public theorems · 5 definitions · 1,074 lines

This module develops the general two-weight three-point root-finding iteration without memory `threePointWeightStep p q f` for simple analytic zeros over nontrivially normed fields of characteristic zero, establishing its complete lower-order error cascade through orders `4, 5, 6` and `7`, the sharp eighth-order weight-jet characterization, local ball contraction, and the exact eighth-order asymptotic error constant `simpleThreePointErrorConst`:

1. **Three-point iteration map and eighth-order error constant**: `threePointWeightStep`, fixed-point and two-point corrector API, and `simpleThreePointErrorConst`.
2. **Division-free surrogate jet calculus and lower-order error cascade**: exact asymptotic error constants at orders `4, 5, 6, 7` under sequential vanishing of the bivariate weight jet conditions at `(0, 0)`, handling punctured-neighborhood vanishing of `f (newtonStep f x)` via isolated zeros of analytic functions without auxiliary nondegeneracy assumptions.
3. **Sharp eighth-order convergence theorem and necessity**: eighth-order asymptotic error constant `simpleThreePointErrorConst`, local ball invariance and octic iterate convergence, necessity and sufficiency of all six bivariate weight-jet conditions via cubic test polynomials, and an explicit polynomial weight realization achieving eighth-order convergence.

**Main declarations**

- All public declarations live in `namespace PaperLib.NumericalAnalysis`.
- **Iteration map and error constant**: `threePointWeightStep`, `threePointWeightStep_def`, `threePointWeightStep_eq_twoPointWeightStep_sub`, `threePointWeightStep_of_map_eq_zero`, `IsSimpleZero.threePointWeightStep_self`, `simpleThreePointErrorConst`, `simpleThreePointErrorConst_def`.
- **Lower-order error cascade**: `IsSimpleZero.hasAsymptoticErrorConst_threePointWeightStep_four`, `IsSimpleZero.hasAsymptoticErrorConst_threePointWeightStep_five`, `IsSimpleZero.hasAsymptoticErrorConst_threePointWeightStep_six`, `IsSimpleZero.hasAsymptoticErrorConst_threePointWeightStep_seven`, `IsSimpleZero.hasConvergenceOrderAt_threePointWeightStep_seven`, `IsSimpleZero.hasAsymptoticErrorConst_threePointWeightStep_seven_of_eq`.
- **Sharp eighth-order convergence and characterization**: `IsSimpleZero.hasAsymptoticErrorConst_threePointWeightStep`, `IsSimpleZero.hasConvergenceOrderAt_threePointWeightStep`, `IsSimpleZero.exists_ball_iterate_tendsto_threePointWeightStep`, `forall_hasConvergenceOrderAt_threePointWeightStep_iff`, `IsSimpleZero.hasConvergenceOrderAt_threePointWeightStep_poly`.

**Literature-linked results**

- *theorem, exact match* — Proves exact asymptotic error constants through orders 4, 5, 6, 7, and 8, proves local ball contraction, and establishes necessity and sufficiency of the bivariate weight-jet conditions at (0, 0) for universal eighth-order convergence. (9 declarations; Petković 2010)

**Sources**: [Petković 2010](https://doi.org/10.1137/090758763), *On a General Class of Multipoint Root-Finding Methods of High Computational Efficiency*; [Petković 2011](https://doi.org/10.1137/100805340), *Remarks on “On a General Class of Multipoint Root-Finding Methods of High Computational Efficiency”*


### Two-Point Multipoint Root-Finding Methods and Schröder Root-Ratio Transfer

`PaperLib.NumericalAnalysis.RootFinding.TwoPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RootFinding/TwoPoint.lean) · 60 public theorems · 11 definitions · 1,276 lines

This module develops two-point iterative root-finding methods without memory for simple and multiple analytic zeros, deriving exact fourth-order asymptotic Taylor jets, sharp weight-jet conditions, asymptotic error constants, local ball contraction, and multiple-zero root-ratio transfers:

1. **Newton's one-point method and predictor ratio jet (`newtonStep`)**: exact fourth-order Taylor jets of the Newton error `newtonStep f x - α` and the predictor-to-base ratio `f (newtonStep f x) / f x` at a simple zero `α`, quadratic asymptotic error constant `d₁`, and local quadratic ball convergence.
2. **Simple-zero two-point weight-function family (`twoPointWeightStep`)**: general fourth-order jet of `twoPointWeightStep p f x - α` in terms of `(d₁, d₂, d₃)` and `(p 0, p' 0, p'' 0)`, necessity and sufficiency of `p 0 = 1 ∧ deriv p 0 = 2` for fourth-order convergence across all simple-zero analytic functions, fourth-order asymptotic error constant `((-2 * d₁ * d₂ + (10 - p'' 0) * d₁ ^ 3) / 2)`, local quartic ball convergence, and King's one-parameter rational family `kingWeight`.
3. **Chun's reciprocal-weight two-point family (`chunStep`)**: global pointwise reduction `chunStep h f = twoPointWeightStep (fun u ↦ (h u)⁻¹) f`, general fourth-order jet under `h 0 = 1`, cubic error constant `(2 + h' 0) * d₁ ^ 2`, and sharp fourth-order convergence under `h 0 = 1 ∧ deriv h 0 = -2` with error constant `((-2 * d₁ * d₂ + (2 + h'' 0) * d₁ ^ 3) / 2)`.
4. **Multiple-zero Schröder step and two-point root-ratio transfer**: `schroederStep`, quadratic convergence and agreement with `newtonStep` on any analytic `m`-th root branch `F`, the branch-parametric step `schroederTwoPointBranchStep` and its local reduction to `twoPointWeightStep P F`, the fourth-order jet polynomial `schroederTwoPointJetPoly`, the canonical complex step `schroederTwoPointStep` with exact fourth-order `(S₂, S₃, S₄)` jet and error constant, sectorial agreement with the `α`-free `principalTwoPointStep` on `ℂ`, and full two-sided real neighborhood fourth-order convergence of `oddRealTwoPointStep` on `ℝ` for odd multiplicity `m`.

**Main declarations**

- All public declarations live in `namespace PaperLib.NumericalAnalysis`.
- **Newton's method**: `newtonStep`, `newtonStep_def`, `newtonStep_of_map_eq_zero`, `IsSimpleZero.hasJetAt_newtonStep_sub`, `IsSimpleZero.hasJetAt_newtonRatio`, `IsSimpleZero.hasAsymptoticErrorConst_newtonStep`, `IsSimpleZero.hasConvergenceOrderAt_newtonStep`, `IsSimpleZero.exists_ball_iterate_tendsto_newtonStep`.
- **Two-point weight-function family**: `twoPointWeightStep`, `twoPointWeightStep_def`, `twoPointWeightStep_of_map_eq_zero`, `IsSimpleZero.hasJetAt_twoPointWeightStep_sub`, `IsSimpleZero.hasAsymptoticErrorConst_twoPointWeightStep`, `IsSimpleZero.hasConvergenceOrderAt_twoPointWeightStep`, `IsSimpleZero.exists_ball_iterate_tendsto_twoPointWeightStep`, `forall_hasConvergenceOrderAt_twoPointWeightStep_iff`.
- **Chun's reciprocal-weight family**: `chunStep`, `chunStep_def`, `chunStep_of_map_eq_zero`, `chunStep_eq_twoPointWeightStep`, `IsSimpleZero.hasJetAt_chunStep_sub`, `IsSimpleZero.hasAsymptoticErrorConst_chunStep_three`, `IsSimpleZero.hasAsymptoticErrorConst_chunStep`, `IsSimpleZero.hasConvergenceOrderAt_chunStep`, `forall_hasConvergenceOrderAt_chunStep_iff`.
- **Multiple-zero Schröder & root-ratio two-point families**: `schroederStep`, `schroederStep_def`, `schroederStep_one_eq_newtonStep`, `schroederStep_of_map_eq_zero`, `schroederStep_eq_newtonStep_of_pow_eq`, `IsMultipleZero.hasAsymptoticErrorConst_schroederStep`, `IsMultipleZero.hasConvergenceOrderAt_schroederStep`, `schroederTwoPointBranchStep`, `schroederTwoPointBranchStep_def`, `schroederTwoPointBranchStep_eq_twoPointWeightStep`, `schroederTwoPointJetPoly`, `schroederTwoPointJetPoly_def`, `IsMultipleZero.hasJetAt_schroederTwoPointBranchStep_sub`, `schroederTwoPointStep`, `schroederTwoPointStep_def`, `IsMultipleZero.hasJetAt_schroederTwoPointStep_sub`, `IsMultipleZero.hasAsymptoticErrorConst_schroederTwoPointStep`, `IsMultipleZero.hasConvergenceOrderAt_schroederTwoPointStep`, `principalTwoPointStep`, `principalTwoPointStep_def`, `IsMultipleZero.principalTwoPointStep_one_eq_schroederTwoPointStep`, `IsMultipleZero.principalTwoPointStep_eq_schroederTwoPointStep_of_abs_arg_lt`, `oddRealTwoPointStep`, `oddRealTwoPointStep_def`, `IsMultipleZero.hasJetAt_oddRealTwoPointStep_sub`, `IsMultipleZero.hasAsymptoticErrorConst_oddRealTwoPointStep`, `IsMultipleZero.hasConvergenceOrderAt_oddRealTwoPointStep`, `kingWeight`, `IsSimpleZero.hasAsymptoticErrorConst_king`.

**Literature-linked results**

- *theorem, exact match* — Derives exact fourth-order Taylor jets for Newton's step and two-point weight-function iterations, proves fourth-order convergence and asymptotic error constants (including King's family), and transfers fourth-order convergence to multiplicity-m zeros. (9 declarations; Petković 2010)

**Sources**: [Petković 2010](https://doi.org/10.1137/090758763), *On a General Class of Multipoint Root-Finding Methods of High Computational Efficiency*; [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*


