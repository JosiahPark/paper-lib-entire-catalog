# Linear Programming — AnalyticCenter – FourierMotzkin

Area `PaperLib.Optimization.LinearProgramming` of DeepMind's PaperLib: 91 modules, 3,765 public theorems, 937 definitions. This file is part 1 of 2 (46 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticCenter` | 48 | Analytic Centers of Convex Polyhedra |
| `BarrierCentralPath` | 47 | Logarithmic-Barrier Central Path for Inequality Linear Programs |
| `BasicFeasible` | 51 | Basic Feasible Solutions, Matrix Tucker Theorem, and Minimal Infeasibility |
| `BasicSolutions` | 66 | Row Bases, Row-Exchange Identities, Mixed Farkas Alternatives, and Basic Solutions |
| `BilinearVertex` | 12 | Cartesian Products of Polyhedra and Separable Bilinear Vertex Attainment |
| `BlockAngular` | 98 | Block-Angular Linear Systems, Linear Programs, and Matrix Block Partitioning |
| `BoxQuadratic/ConicDuality` | 23 | Conic Slater Strong Duality and Semidefinite KKT Optimality for SDP-RLT |
| `BoxQuadratic/Covariance` | 17 | Covariance Perturbations and Pointwise Exactness for RLT and SDP-RLT |
| `BoxQuadratic/Defs` | 64 | Box-Constrained Quadratic Programs: Feasible Set, Vertices, and Optimality Conditions |
| `BoxQuadratic/Duality` | 13 | Linear Programming Duality and KKT Optimality for RLT Relaxations |
| `BoxQuadratic/Relaxations` | 71 | RLT and SDP-RLT Relaxations and Induced Convex Underestimators |
| `Canonical/StrongDuality` | 88 | Canonical Linear Programming: Strong Duality, Complementary Slackness, and Trichotomy |
| `Canonical/VerticesTotalUnimod` | 52 | Canonical Linear Programming: Vertices, Basic Feasible Solutions, and Total Unimodularity |
| `CapacityPooling` | 48 | Complementary Integer Splits, Greedy Capacity Pooling, and Redistribution |
| `ColumnGeneration` | 93 | Multiple-Choice Master Linear Programs, Column Generation, and Fractionality Bounds |
| `ColumnGeneration/Basic` | 85 | Column Generation: Master Problem, Restricted Master Duality, and Lagrangian Bounds |
| `ColumnGeneration/Defs` | 77 | Set-Partitioning Reformulation and Master Programs for Column Generation |
| `ColumnGeneration/DiscreteBranching` | 65 | Generalized Discrete Branching, Tri-Partite Disjunction, and Node LP Duality |
| `ColumnGeneration/Duality` | 40 | Restricted Master LP Duality, Reduced Costs, and Column Generation Convergence |
| `ColumnGeneration/PriceBranch` | 50 | Column Generation: Pricing Filter Pool and Price-and-Branch Integrality |
| `ColumnGeneration/TripartiteBranching` | 10 | Tri-Partite Branch-and-Price Search Tree and Exact Finite Convergence |
| `Complementarity/ParametricPencil` | 33 | Uni-Parametric Sufficient LCPs, Polynomial Lifting, and Component Bounds |
| `Complementarity/PrincipalPivoting` | 26 | Principal Pivoting Methods for P-Matrix Linear Complementarity Problems |
| `Complementarity/QuadraticProgramKKT` | 38 | KKT-to-LCP Equivalence for Nonnegativity-Constrained Convex Quadratic Programs |
| `CoveringLP` | 29 | Single-Constraint Covering Linear Programs and Standard-Form Duality |
| `CramerExtreme` | 63 | Polyhedral Sensitivity, Extreme-Point Cramer Formulae, and Cut Polynomials |
| `CrissCross` | 18 | Non-Strict Finite-Subset Lexicographic Order and the Criss-Cross Pivot Rule |
| `DantzigWolfe` | 65 | Dantzig–Wolfe Convex-Combination Master Programs and Delayed Column Generation |
| `DantzigWolfe/BasicFeasible` | 79 | Basic Feasible Solutions, Polyhedral Extreme Points, and Carathéodory Purification |
| `DantzigWolfe/ColumnGeneration` | 121 | Dantzig–Wolfe Master Reformulation, Column Generation, and Basic Sparsity |
| `DantzigWolfe/ExtremeHull` | 38 | Extreme-Point Convex Hulls of Polyhedra and Mixed-Binary Sets |
| `EllipsoidComplexity` | 5 | Polynomial-Time Certificates for Exact Rational Linear Programming |
| `EllipsoidFeasibility` | 9 | Khachiyan's Theorem: Polynomial-Time Linear Programming and Halfspace Consistency |
| `EllipsoidLP` | 15 | Exact Rational Linear Programming via the Finite-Precision Ellipsoid Method |
| `EllipsoidMethod/Basic` | 45 | The Ellipsoid Method with Approximate Subgradients |
| `EllipsoidPolyTime` | 13 | Polynomial-Time Certificates for the Finite-Precision Rational Ellipsoid Method |
| `EllipsoidUpdate` | 18 | Euclidean Ellipsoids, Loewner Monotonicity, and Khachiyan's Rank-One Update |
| `EntropicConvergence` | 44 | Polyhedral Extreme Points, Basic-Solution Sparsity, and Entropic LP Convergence |
| `EntropicDuality` | 40 | Entropic Linear Programming Duality, Smoothness, and Strict-Feasibility Attainment |
| `ExactRegularization` | 57 | Exact Convex and Quadratic Regularization of Polyhedral Programs and Basis Pursuit |
| `ExtremePointSupport` | 6 | Standard-Form Linear Programming Feasible Polyhedra and Extreme-Point Support Bounds |
| `ExtremePoints` | 35 | Extreme Points, Extreme Rays, and Point-and-Ray Representation of Standard-Form Polyhedra |
| `FourierMotzkin/Elimination` | 58 | Fourier--Motzkin Elimination: Single-Step Projection, Back-Substitution, and Growth Bounds |
| `FourierMotzkin/ProjectionCone` | 7 | Projection Cones and Extremal-Ray Support Bounds |
| `FourierMotzkin/Redundancy` | 51 | Redundancy Removal in Fourier--Motzkin Elimination: LP Pruning and Imbert's Theorem |
| `FourierMotzkin/SupportBound` | 24 | Singly Exponential Projection Complexity of Fourier--Motzkin Elimination |

### Analytic Centers of Convex Polyhedra

`PaperLib.Optimization.LinearProgramming.AnalyticCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/AnalyticCenter.lean) · 48 public theorems · 11 definitions · 1,334 lines

Flags: 2 formalization caveats

Foundational theory of the logarithmic barrier and analytic center for finite-dimensional half-space polyhedra $P(A, b) = \{x \in \mathbb{R}^n \mid A x \le b\}$:

1. **Strict interior and logarithmic barrier potential**: `PaperLib.Optimization.polyhedronStrictInterior`, `PaperLib.Optimization.logBarrierPotential`, continuity, convexity (`PaperLib.Optimization.convexOn_logBarrierPotential`), strict convexity under boundedness (`PaperLib.Optimization.strictConvexOn_logBarrierPotential`), and explicit Fréchet derivative / gradient (`PaperLib.Optimization.hasFDerivAt_logBarrierPotential`).
2. **Full-dimensional analytic center**: `PaperLib.Optimization.IsAnalyticCenter`, first-order gradient characterization (`PaperLib.Optimization.isAnalyticCenter_iff_grad_eq_zero`), existence and uniqueness on nonempty bounded polyhedra with nonempty strict interior (`PaperLib.Optimization.existsUnique_isAnalyticCenter`), and canonical selector `PaperLib.Optimization.analyticCenter`.
3. **Intrinsic (relative-interior) analytic center**: `PaperLib.Optimization.nonTightRows`, `PaperLib.Optimization.intrinsicLogBarrier`, `PaperLib.Optimization.IsIntrinsicAnalyticCenter`, unconditional existence and uniqueness on every nonempty bounded polyhedron—including lower-dimensional faces and singletons (`PaperLib.Optimization.existsUnique_isIntrinsicAnalyticCenter`, `PaperLib.Optimization.intrinsicAnalyticCenter`)—singleton coincidence, and separation from extreme points when non-singleton (`PaperLib.Optimization.intrinsicAnalyticCenter_notMem_extremePoints`).
4. **Invariances and formulation dependence**: invariance under positive row scaling, equivariance under invertible affine transformations, exact computation on $[0, 1]$, and the redundant-inequality shift phenomenon.

**Main declarations**

- `PaperLib.Optimization.polyhedronStrictInterior`, `PaperLib.Optimization.logBarrierPotential`, `PaperLib.Optimization.convexOn_logBarrierPotential`, `PaperLib.Optimization.strictConvexOn_logBarrierPotential`, `PaperLib.Optimization.hasFDerivAt_logBarrierPotential`.
- `PaperLib.Optimization.IsAnalyticCenter`, `PaperLib.Optimization.isAnalyticCenter_iff_grad_eq_zero`, `PaperLib.Optimization.existsUnique_isAnalyticCenter`, `PaperLib.Optimization.analyticCenter`.
- `PaperLib.Optimization.nonTightRows`, `PaperLib.Optimization.intrinsicLogBarrier`, `PaperLib.Optimization.IsIntrinsicAnalyticCenter`, `PaperLib.Optimization.existsUnique_isIntrinsicAnalyticCenter`, `PaperLib.Optimization.intrinsicAnalyticCenter`, `PaperLib.Optimization.intrinsicAnalyticCenter_eq_of_subsingleton`, `PaperLib.Optimization.intrinsicAnalyticCenter_notMem_extremePoints`, `PaperLib.Optimization.isIntrinsicAnalyticCenter_of_directional_grad_zero`.
- `PaperLib.Optimization.isAnalyticCenter_rowScale_iff`, `PaperLib.Optimization.isAnalyticCenter_affineMap_iff`, `PaperLib.Optimization.isAnalyticCenter_unitInterval_fin_one`, `PaperLib.Optimization.exists_redundant_inequality_analyticCenter_shift_fin_one`.

**Sources**: [Nesterov & Nemirovskii 1994](https://doi.org/10.1137/1.9781611970791), *Interior-Point Polynomial Algorithms in Convex Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Sonnevend 2006](https://doi.org/10.1007/bfb0043914), *An "Analytical Centre" for Polyhedrons and New Classes of Global Algorithms for Linear (Smooth, Convex) Programming*; [Renegar 1988](https://doi.org/10.1007/bf01580724), *A polynomial-time algorithm, based on Newton's method, for linear programming*; [Goffin & Vial 2002](https://doi.org/10.1080/1055678021000060829a), *Convex nondifferentiable optimization: A survey focused on the analytic center cutting plane method*


### Logarithmic-Barrier Central Path for Inequality Linear Programs

`PaperLib.Optimization.LinearProgramming.BarrierCentralPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/BarrierCentralPath.lean) · 47 public theorems · 10 definitions · 1,387 lines

Flags: 2 formalization caveats

Foundational definitions and theorems for the logarithmic-barrier central path of sign-unrestricted inequality linear programs $\min_{z \in \mathbb{R}^n} \{c^\top z \mid A z \le b\}$:

1. **Central path & KKT formulations (`IsIneqCentralPathPoint`, `IsIneqCentralPathKKT`)**: perturbed KKT conditions $c + A^\top \lambda = 0$, $\lambda > 0$, $A z < b$, $\lambda_i (b_i - (A z)_i) = \mu$, equivalence with nonnegative KKT equations for $\mu > 0$, bridge to `LinearProgramming.IsUnrestrictedIneqPrimalOptimal` / `DualOptimal` on `(-A, -b)`, exact duality-gap identity `c ⬝ᵥ z - (-b) ⬝ᵥ lam = m * μ`, and row-rescaling invariance.
2. **Logarithmic barrier calculus (`logBarrierObj`)**: openness and convexity of the strict interior `{z | A z < b}`, $C^k$ regularity, exact Fréchet derivative, strict convexity under full column rank (`Function.Injective (A *ᵥ ·)`), and first-order KKT optimality characterization.
3. **Existence, uniqueness, and convergence (`existsUnique_isIneqCentralPathPoint`)**: coercivity and compact sublevel sets from strict primal feasibility, dual strict feasibility, and full column rank; unique central-path primal and dual selectors (`centralPathPrimal`, `centralPathDual`); $O(\tau)$ primal value convergence as $\tau \to 0^+$; uniform dual boundedness under primal strict feasibility; and dual convergence to a unique dual optimal point.
4. **KKT Jacobian invertibility and parametric smoothness (`contDiffOn_centralPath`)**: Schur complement nonsingularity of the $(n \oplus m) \times (n \oplus m)$ KKT Jacobian `centralPathKKTMatrix` and global $C^k$ smoothness of `q ↦ (centralPathPrimal, centralPathDual)` under `ContDiffOn` parameter dependence via the implicit function theorem.

**Main declarations**

- `LinearProgramming.IneqPrimalStrictSet`, `LinearProgramming.IsIneqCentralPathPoint`, `LinearProgramming.IsIneqCentralPathKKT`, `LinearProgramming.isIneqCentralPathKKT_iff_isIneqCentralPathPoint`, `LinearProgramming.isIneqCentralPathPoint_diagonal_mul_iff`.
- `LinearProgramming.logBarrierObj`, `LinearProgramming.contDiffOn_logBarrierObj`, `LinearProgramming.hasFDerivAt_logBarrierObj`, `LinearProgramming.strictConvexOn_logBarrierObj`, `LinearProgramming.isMinOn_logBarrierObj_iff_exists_isIneqCentralPathPoint`.
- `LinearProgramming.existsUnique_isIneqCentralPathPoint`, `LinearProgramming.centralPathPrimal`, `LinearProgramming.centralPathDual`, `LinearProgramming.tendsto_dotProduct_centralPathPrimal`, `LinearProgramming.sum_centralPathDual_le`, `LinearProgramming.tendsto_centralPathDual_of_unique_dualOptimal`.
- `LinearProgramming.centralPathKKTMatrix`, `LinearProgramming.isUnit_centralPathKKTMatrix`, `LinearProgramming.centralPathKKTMap`, `LinearProgramming.contDiffOn_centralPath`.
- Non-vacuity and sharpness witnesses on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves strict convexity of the logarithmic barrier, existence and uniqueness of central-path points, duality-gap bound m * tau, convergence to primal-dual optima, and C^infinity smoothness of the central path. (47 declarations; Boyd & Vandenberghe 2004)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*


### Basic Feasible Solutions, Matrix Tucker Theorem, and Minimal Infeasibility

`PaperLib.Optimization.LinearProgramming.BasicFeasible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/BasicFeasible.lean) · 51 public theorems · 4 definitions · 869 lines

This module develops three foundational pillars of combinatorial linear programming over arbitrary linearly ordered fields `K` (and commutative or ordered semirings/rings where field division or total order is not required):

1. **Basic solutions, basic feasible solutions, and Carathéodory–Adler attainment (`namespace LinearProgramming`)**: `IsBasicSolution`, equivalence with `PaperLib.LinearProgramming.IsBasicFeasible` (`IsBasicFeasible.isBasicSolution`, `isBasicFeasible_iff_isBasicSolution_and_nonneg`), nullspace characterization (`isBasicSolution_iff_eq_zero_of_mulVec_eq_zero`), support uniqueness (`eq_of_isBasicSolution_of_support_subset`), support cardinality bounds (`card_support_le`, `ncard_support_le`), finiteness of basic solutions over any commutative ring without finiteness of the row index (`finite_setOf_isBasicSolution`), and direct finite-induction Carathéodory–Adler basic feasible attainment without strong LP duality (`exists_isBasicFeasible_dotProduct_le_of_bddBelow`, `exists_isBasicFeasible_and_isPrimalOptimal_of_bddBelow`, `isLeast_basicFeasible_and_primalFeasible`).
2. **Matrix and skew-symmetric Tucker theorems (`namespace Matrix`)**: matrix Tucker's lemma and theorem (`Matrix.exists_tucker_lemma_at`, `Matrix.exists_tucker_pair`), and skew-symmetric Tucker's lemma and theorem (`Matrix.exists_nonneg_mulVec_nonpos_sub_pos_at_of_transpose_eq_neg`, `Matrix.exists_nonneg_mulVec_nonpos_sub_pos_of_transpose_eq_neg`).
3. **Minimally infeasible linear systems (`namespace Matrix`)**: `IsMinimallyInfeasibleEq`, `IsMinimallyInfeasibleIneq`, `IsMinimallyInfeasibleMixed`, the pure linear-algebraic Fredholm alternative (`Matrix.not_exists_mulVec_eq_iff`), uniqueness of equality dual certificates (`IsMinimallyInfeasibleEq.existsUnique_vecMul_eq_zero_and_dotProduct_eq_neg_one`), the Conforti–Di Summa–Zambelli theorem (`IsMinimallyInfeasibleIneq.isMinimallyInfeasibleMixed`, `IsMinimallyInfeasibleIneq.isMinimallyInfeasibleEq`, `IsMinimallyInfeasibleIneq.exists_gt_and_forall_ne_eq`), and Adler's unique strictly positive dual certificate (`IsMinimallyInfeasibleIneq.exists_pos_vecMul_eq_zero_and_dotProduct_eq_neg_one`, `IsMinimallyInfeasibleIneq.existsUnique_pos_vecMul_eq_zero_and_dotProduct_eq_neg_one`).

**Main declarations**

- `LinearProgramming.IsBasicSolution`, `LinearProgramming.IsBasicFeasible.isBasicSolution`, `LinearProgramming.isBasicFeasible_iff_isBasicSolution_and_nonneg`, `LinearProgramming.isBasicSolution_iff_eq_zero_of_mulVec_eq_zero`, `LinearProgramming.eq_of_isBasicSolution_of_support_subset`, `LinearProgramming.finite_setOf_isBasicSolution`, `LinearProgramming.IsBasicSolution.card_support_le`, `LinearProgramming.IsBasicSolution.ncard_support_le`, `LinearProgramming.exists_isBasicFeasible_dotProduct_le_of_bddBelow`, `LinearProgramming.exists_isBasicFeasible_and_isPrimalOptimal_of_bddBelow`, `LinearProgramming.isLeast_basicFeasible_and_primalFeasible`.
- `Matrix.exists_tucker_lemma_at`, `Matrix.exists_tucker_pair`, `Matrix.exists_nonneg_mulVec_nonpos_sub_pos_at_of_transpose_eq_neg`, `Matrix.exists_nonneg_mulVec_nonpos_sub_pos_of_transpose_eq_neg`.
- `Matrix.IsMinimallyInfeasibleIneq`, `Matrix.IsMinimallyInfeasibleEq`, `Matrix.IsMinimallyInfeasibleMixed`, `Matrix.not_exists_mulVec_eq_iff`, `Matrix.IsMinimallyInfeasibleEq.existsUnique_vecMul_eq_zero_and_dotProduct_eq_neg_one`, `Matrix.IsMinimallyInfeasibleIneq.isMinimallyInfeasibleMixed`, `Matrix.IsMinimallyInfeasibleIneq.isMinimallyInfeasibleEq`, `Matrix.IsMinimallyInfeasibleIneq.exists_gt_and_forall_ne_eq`, `Matrix.IsMinimallyInfeasibleIneq.exists_pos_vecMul_eq_zero_and_dotProduct_eq_neg_one`, `Matrix.IsMinimallyInfeasibleIneq.existsUnique_pos_vecMul_eq_zero_and_dotProduct_eq_neg_one`.

**Literature-linked results**

- *theorem, close match* — Proves finiteness and support-cardinality bounds for basic solutions, basic-feasible optimal attainment when bounded below, Tucker's skew-symmetric theorem, and Farkas multiplier uniqueness for minimally infeasible systems. (51 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*


### Row Bases, Row-Exchange Identities, Mixed Farkas Alternatives, and Basic Solutions

`PaperLib.Optimization.LinearProgramming.BasicSolutions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/BasicSolutions.lean) · 66 public theorems · 12 definitions · 1,216 lines

This module develops the finite-dimensional linear algebra, algebraic duality alternatives, and basic-solution theory for mixed equality–inequality linear programs $\min \{c \cdot x \mid A_i \cdot x = b_i\ (i \in E),\; A_i \cdot x \ge b_i\ (i \in I)\}$:

1. **Row-basis and row-exchange linear algebra over any field `K`**: row bases (`IsRowBasis`), induced bases (`IsRowBasis.rowBasis`), unique row-coordinate maps (`IsRowBasis.rowCoords`), the row-evaluation isomorphism (`IsRowBasis.mulVecEquiv`), unique basic solutions (`IsRowBasis.basicSol`), the row-exchange basis theorem (`IsRowBasis.exchange`), exact pivoted coordinate updates (`IsRowBasis.rowCoords_exchange_enter`, `IsRowBasis.rowCoords_exchange_old`, `IsRowBasis.rowCoords_exchange_leaving_enter`, `IsRowBasis.rowCoords_exchange_leaving_old`), and basic-solution linear-functional pivot formulas (`IsRowBasis.dotProduct_basicSol_exchange_sub`, `IsRowBasis.row_leaving_dotProduct_basicSol_exchange`).
2. **Farkas alternatives for general and mixed systems over any linearly ordered field `K`**: homogeneous nonnegativity alternative (`xor_exists_mulVec_nonneg_dotProduct_neg`), mixed equality–inequality Farkas alternatives in matrix form (`xor_mixed_farkas_le`, `xor_mixed_farkas_ge`) and finset-indexed row form (`xor_finset_farkas_le`, `xor_finset_farkas_ge`).
3. **Mixed equality–inequality linear programs and the Fundamental Theorem of LP**: mixed feasibility (`IsMixedFeasible`), mixed basic feasibility (`IsMixedBasicFeasible`), mixed optimality (`IsMixedOptimal`), mixed basic optimality (`IsMixedBasicOptimal`), dual-cone optimality sufficiency (`isMixedOptimal_of_dual_cone`), and attainment of basic feasible and basic optimal solutions on line-free mixed polyhedra (`exists_isMixedBasicFeasible_of_isMixedFeasible`, `exists_isMixedBasicOptimal_of_isMixedOptimal`).
4. **Nontrivial `Fin 2 → ℝ` witnesses**: positive and sharp negative separation witnesses for every predicate and row-exchange witness on `Fin 2 → ℝ`.

**Main declarations**

- `LinearProgramming.IsRowBasis`, `LinearProgramming.IsRowBasis.rowBasis`, `LinearProgramming.IsRowBasis.rowCoords`, `LinearProgramming.IsRowBasis.mulVecEquiv`, `LinearProgramming.IsRowBasis.basicSol`, `LinearProgramming.IsRowBasis.basicSol_spec`, `LinearProgramming.IsRowBasis.dotProduct_basicSol`.
- `LinearProgramming.IsRowBasis.exchange`, `LinearProgramming.IsRowBasis.rowCoords_exchange_enter`, `LinearProgramming.IsRowBasis.rowCoords_exchange_old`, `LinearProgramming.IsRowBasis.rowCoords_exchange_leaving_enter`, `LinearProgramming.IsRowBasis.rowCoords_exchange_leaving_old`, `LinearProgramming.IsRowBasis.dotProduct_basicSol_exchange_sub`, `LinearProgramming.IsRowBasis.row_leaving_dotProduct_basicSol_exchange`.
- `LinearProgramming.xor_exists_mulVec_nonneg_dotProduct_neg`, `LinearProgramming.xor_mixed_farkas_le`, `LinearProgramming.xor_mixed_farkas_ge`, `LinearProgramming.xor_finset_farkas_le`, `LinearProgramming.xor_finset_farkas_ge`.
- `LinearProgramming.IsMixedFeasible`, `LinearProgramming.IsMixedBasicFeasible`, `LinearProgramming.IsMixedOptimal`, `LinearProgramming.IsMixedBasicOptimal`, `LinearProgramming.isMixedOptimal_of_dual_cone`, `LinearProgramming.exists_isMixedBasicFeasible_of_isMixedFeasible`, `LinearProgramming.exists_isMixedBasicOptimal_of_isMixedOptimal`.

**Literature-linked results**

- *theorem, close match* — Establishes row-exchange coordinate and objective update identities, mixed equality-inequality Farkas alternatives, and existence of basic feasible and basic optimal solutions for mixed linear programs. (66 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*


### Cartesian Products of Polyhedra and Separable Bilinear Vertex Attainment

`PaperLib.Optimization.LinearProgramming.BilinearVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/BilinearVertex.lean) · 12 public theorems · 1 definitions · 354 lines

Reusable finite-dimensional theory over `ℝ` for extreme points of Cartesian product polyhedra and Konno's separable bilinear polyhedral vertex-attainment theorem. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Optimization.prodPolyhedronEquiv`: coordinate-splitting linear equivalence identifying `(n₁ ⊕ n₂) → ℝ` with `(n₁ → ℝ) × (n₂ → ℝ)`.

**Main results**

- `Optimization.extremePoints_prod`, `Optimization.mem_extremePoints_prod`: extreme points commute with Cartesian products.
- `Optimization.prodPolyhedronEquiv_def`, `Optimization.prodPolyhedronEquiv_apply`, `Optimization.prodPolyhedronEquiv_symm_apply`, `Optimization.image_prodPolyhedronEquiv_fromBlocks`, `Optimization.image_extremePoints_prodPolyhedronEquiv_fromBlocks`: block-diagonal half-space polyhedron and extreme-point transport under `prodPolyhedronEquiv`.
- `Optimization.isLineFreeMatrix_fromBlocks_iff`, `Optimization.isLineFreeMatrix_fromBlocks`: characterization of line-freeness for block-diagonal matrices `Matrix.fromBlocks A₁ 0 0 A₂`.
- `Optimization.exists_extremePoint_isMaxOn_bilinear_prod`, `Optimization.exists_extremePoint_isMaxOn_bilinear_sum`, `Optimization.sSup_bilinear_prod_eq_extremePoints`: Konno's separable bilinear polyhedral vertex-attainment theorem in product, sum-indexed block, and supremum forms.

**Literature-linked results**

- *theorem, close match* — Proves that extreme points of a Cartesian product of polyhedra factor as pairs of extreme points and establishes Konno's separable bilinear polyhedral vertex-attainment theorem. (13 declarations; Konno 1976)

**Sources**: [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Konno 1976](https://doi.org/10.1007/bf01580367), *A cutting plane algorithm for solving bilinear programs*


### Block-Angular Linear Systems, Linear Programs, and Matrix Block Partitioning

`PaperLib.Optimization.LinearProgramming.BlockAngular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/BlockAngular.lean) · 98 public theorems · 24 definitions · 915 lines

Block-angular linear systems and Schur complement reduction, primal-dual block-angular linear programs and two-stage stochastic linear programs, and matrix-support block partitioning into linking versus local columns and rows inside `namespace LinearProgramming`.

**Main declarations**

- **Block-angular linear systems & Schur complement**: `LinearProgramming.IsBlockAngularSol`, `LinearProgramming.IsBlockInvertible`, `LinearProgramming.schurComplement`, `LinearProgramming.schurRhs`, `LinearProgramming.blockBackSub`, `LinearProgramming.IsBlockAngularSol.eq_blockBackSub`, `LinearProgramming.IsBlockAngularSol.mulVec_schurComplement_eq_schurRhs`, `LinearProgramming.isBlockAngularSol_of_mulVec_schurComplement_eq_schurRhs`, `LinearProgramming.schurComplement_system_iff`, `LinearProgramming.isSymm_schurComplement`, `LinearProgramming.schurComplement_zero_linking`, `LinearProgramming.schurRhs_zero_linking`, `LinearProgramming.blockBackSub_zero_linking`, `LinearProgramming.isBlockAngularSol_zero_linking_iff`.
- **Block-angular LPs & two-stage stochastic LPs**: `LinearProgramming.blockAngularPrimalObj`, `LinearProgramming.blockAngularDualObj`, `LinearProgramming.IsBlockAngularPrimalFeasible`, `LinearProgramming.IsBlockAngularDualFeasible`, `LinearProgramming.blockAngularLinkingDualSlack`, `LinearProgramming.blockAngularBlockDualSlack`, `LinearProgramming.IsBlockAngularPrimalOptimal`, `LinearProgramming.IsBlockAngularDualOptimal`, `LinearProgramming.blockAngularPrimalObj_sub_dualObj_eq`, `LinearProgramming.blockAngular_weak_duality`, `LinearProgramming.blockAngular_complementary_slackness_iff`, `LinearProgramming.isBlockAngularPrimalOptimal_of_complementary_slackness`, `LinearProgramming.isBlockAngularDualOptimal_of_complementary_slackness`, `LinearProgramming.isBlockAngularPrimalFeasible_zero_linking_iff`, `LinearProgramming.isBlockAngularDualFeasible_zero_linking_iff`, `LinearProgramming.TwoStageStochasticLP`, `LinearProgramming.TwoStageStochasticLP.expectedObj`, `LinearProgramming.TwoStageStochasticLP.IsPrimalFeasible`, `LinearProgramming.twoStageExtVars`, `LinearProgramming.twoStageExtConstraints`, `LinearProgramming.twoStageExtVars_const`, `LinearProgramming.twoStageExtConstraints_const`.
- **Matrix-support block partitioning**: `LinearProgramming.colBlockSpan`, `LinearProgramming.rowBlockSpan`, `LinearProgramming.IsLinkingCol`, `LinearProgramming.IsLocalBlockCol`, `LinearProgramming.IsLinkingRow`, `LinearProgramming.IsLocalBlockRow`, `LinearProgramming.not_isLinkingCol_of_isLocalBlockCol`, `LinearProgramming.not_isLinkingRow_of_isLocalBlockRow`, `LinearProgramming.not_isLinkingCol_iff_exists_local`, `LinearProgramming.not_isLinkingRow_iff_exists_local`.

**Literature-linked results**

- *theorem, close match* — Proves Schur-complement equivalence for block-angular linear systems, primal-dual weak duality and complementary slackness for block-angular LPs, equivalence with two-stage stochastic LPs, and local/linking row-column characterizations. (98 declarations; Birge & Louveaux 2011)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*


### Conic Slater Strong Duality and Semidefinite KKT Optimality for SDP-RLT

`PaperLib.Optimization.LinearProgramming.BoxQuadratic.ConicDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/BoxQuadratic/ConicDuality.lean) · 23 public theorems · 16 definitions · 1,324 lines

This module develops conic semidefinite duality, Slater strong duality, simultaneous primal–dual attainment, and semidefinite Karush–Kuhn–Tucker (`KKT`) optimality for the `SDP-RLT` relaxation `(RS)` of box-constrained quadratic programs over a finite index type `ι`:

1. **Dual arrow matrix and complementary-slackness orthogonality**: `PaperLib.Optimization.dualArrowMatrix`, trace pairing `PaperLib.Optimization.trace_unitArrowMatrix_mul_dualArrowMatrix`, matrix-product annihilation `PaperLib.Optimization.dualArrowMatrix_mul_unitArrowMatrix_eq_zero_of_trace_eq_zero`, `PaperLib.Optimization.trace_mul_sub_vecMulVec_eq_zero_of_trace_eq_zero`, and rank-one recovery `PaperLib.Optimization.eq_self_and_vecMulVec_of_posDef_trace_eq_zero` when `H` is positive definite.
2. **SDP-RLT dual `(RS-D)` and weak duality**: `PaperLib.Optimization.sdpRltDualObj`, `PaperLib.Optimization.IsSDPRLTDualFeasible`, `PaperLib.Optimization.sdpRltDualVal`, `PaperLib.Optimization.IsSDPRLTKKT`, exact conic Lagrangian gap identity `PaperLib.Optimization.sdpRlt_duality_gap_eq`, and weak duality `PaperLib.Optimization.sdpRlt_weak_duality`.
3. **Primal Slater strong duality, attainment, and semidefinite KKT characterization**: `PaperLib.Optimization.exists_sdpRltDualFeasible_eq_sdpRltVal`, `PaperLib.Optimization.isMinOn_sdpRltFeasibleSet_iff_kkt`, `PaperLib.Optimization.sdpRlt_strong_duality_and_attainment`, `PaperLib.Optimization.sdpRltDualVal_eq_sdpRltVal`, together with a `Fin 2` non-vacuity and strict-separation check.

**Main definitions**

- `PaperLib.Optimization.dualArrowMatrix`, `PaperLib.Optimization.sdpRltDualObj`, `PaperLib.Optimization.IsSDPRLTDualFeasible`, `PaperLib.Optimization.sdpRltDualVal`, `PaperLib.Optimization.IsSDPRLTKKT`.

**Main results**

- `PaperLib.Optimization.trace_unitArrowMatrix_mul_dualArrowMatrix`, `PaperLib.Optimization.dualArrowMatrix_mul_unitArrowMatrix_eq_zero_of_trace_eq_zero`, `PaperLib.Optimization.trace_mul_sub_vecMulVec_eq_zero_of_trace_eq_zero`, `PaperLib.Optimization.eq_self_and_vecMulVec_of_posDef_trace_eq_zero`.
- `PaperLib.Optimization.sdpRlt_duality_gap_eq`, `PaperLib.Optimization.sdpRlt_weak_duality`.
- `PaperLib.Optimization.exists_sdpRltDualFeasible_eq_sdpRltVal`, `PaperLib.Optimization.isMinOn_sdpRltFeasibleSet_iff_kkt`, `PaperLib.Optimization.sdpRlt_strong_duality_and_attainment`, `PaperLib.Optimization.sdpRltDualVal_eq_sdpRltVal`.

**Sources**: [Anstreicher 2009](https://doi.org/10.1007/s10898-008-9372-0), *Semidefinite programming versus the reformulation-linearization technique for nonconvex quadratically constrained quadratic programming*; [Burer & Vandenbussche 2008](https://doi.org/10.1007/s10107-006-0080-6), *A finite branch-and-bound algorithm for nonconvex quadratic programming via semidefinite relaxations*; [Ben-Tal & Nemirovski 2001](https://doi.org/10.1137/1.9780898718829), *Lectures on Modern Convex Optimization*; [Wolkowicz, Saigal & Vandenberghe 2000](https://doi.org/10.1007/978-1-4615-4381-7), *Handbook of Semidefinite Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Covariance Perturbations and Pointwise Exactness for RLT and SDP-RLT

`PaperLib.Optimization.LinearProgramming.BoxQuadratic.Covariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/BoxQuadratic/Covariance.lean) · 17 public theorems · 2 definitions · 643 lines

This module develops covariance-perturbation decompositions and pointwise exactness characterizations for the Reformulation–Linearization Technique (`RLT`) and Semidefinite–RLT (`SDP-RLT`) convex underestimators of box-constrained quadratic programs over an index type `ι`:

1. **Covariance perturbation sets**: `PaperLib.Optimization.rltCovSet` ($\mathcal{M}_R$) and `PaperLib.Optimization.sdpRltCovSet` ($\mathcal{M}_{RS}$), fiber decompositions `PaperLib.Optimization.mem_rltSlice_iff_exists_rltCovSet` and `PaperLib.Optimization.mem_sdpRltSlice_iff_exists_sdpRltCovSet`, off-interior rank-one rigidity `PaperLib.Optimization.rltFeasibleSet_apply_eq_mul_of_notMem_interior`, and vertex singleton collapse `PaperLib.Optimization.rltSlice_eq_singleton_of_mem_unitBoxVertices` and `PaperLib.Optimization.sdpRltSlice_eq_singleton_of_mem_unitBoxVertices`.
2. **Underestimator decompositions and pointwise exactness**: `PaperLib.Optimization.rltUnderest_eq_add_cov` and `PaperLib.Optimization.sdpRltUnderest_eq_add_cov`, exactness equivalences `PaperLib.Optimization.rltUnderest_eq_boxQuadObj_iff` ($x \in V \vee Q_{\mathbb{B}\mathbb{B}} = 0$) and `PaperLib.Optimization.sdpRltUnderest_eq_boxQuadObj_iff` and local-minimizer corollaries `PaperLib.Optimization.sdpRltUnderest_eq_boxQuadObj_of_posSemidef` and `PaperLib.Optimization.sdpRltUnderest_eq_boxQuadObj_of_isLocalMinOn`.

**Main definitions**

- `PaperLib.Optimization.rltCovSet`, `PaperLib.Optimization.sdpRltCovSet`.

**Main results**

- `PaperLib.Optimization.zero_mem_rltCovSet`, `PaperLib.Optimization.zero_mem_sdpRltCovSet`, `PaperLib.Optimization.mem_rltSlice_iff_exists_rltCovSet`, `PaperLib.Optimization.mem_sdpRltSlice_iff_exists_sdpRltCovSet`, `PaperLib.Optimization.rltFeasibleSet_apply_eq_mul_of_notMem_interior`, `PaperLib.Optimization.rltSlice_eq_singleton_of_mem_unitBoxVertices`, `PaperLib.Optimization.sdpRltSlice_eq_singleton_of_mem_unitBoxVertices`.
- `PaperLib.Optimization.rltUnderest_eq_add_cov`, `PaperLib.Optimization.sdpRltUnderest_eq_add_cov`, `PaperLib.Optimization.rltUnderest_eq_boxQuadObj_iff`, `PaperLib.Optimization.sdpRltUnderest_eq_boxQuadObj_iff`, `PaperLib.Optimization.sdpRltUnderest_eq_boxQuadObj_of_posSemidef`, `PaperLib.Optimization.sdpRltUnderest_eq_boxQuadObj_of_isLocalMinOn`.

**Sources**: [Anstreicher 2009](https://doi.org/10.1007/s10898-008-9372-0), *Semidefinite programming versus the reformulation-linearization technique for nonconvex quadratically constrained quadratic programming*; [Burer & Letchford 2009](https://doi.org/10.1137/080729529), *On Nonconvex Quadratic Programming with Box Constraints*; [Sherali & Adams 1999](https://doi.org/10.1007/978-1-4757-4388-3), *A Reformulation-Linearization Technique for Solving Discrete and Continuous Nonconvex Problems*; [Wolkowicz, Saigal & Vandenberghe 2000](https://doi.org/10.1007/978-1-4615-4381-7), *Handbook of Semidefinite Programming*


### Box-Constrained Quadratic Programs: Feasible Set, Vertices, and Optimality Conditions

`PaperLib.Optimization.LinearProgramming.BoxQuadratic.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/BoxQuadratic/Defs.lean) · 64 public theorems · 12 definitions · 1,233 lines

This module develops the foundational theory of finite-dimensional quadratic programs with unit-box constraints: $$\ell^* = \min_{x \in \mathbb{R}^\iota} \left\{ \tfrac{1}{2} x^\top Q x + c^\top x : 0 \le x \le e \right\},$$ where $Q \in \mathbb{R}^{\iota \times \iota}$ is symmetric and $c \in \mathbb{R}^\iota$:

1. **Unit hypercube and vertex characterization**: `PaperLib.Optimization.unitHypercube`, `PaperLib.Optimization.unitBoxVertices`, `PaperLib.Optimization.indicatorVertex`, convexity, compactness, closedness, Krein–Milman vertex convex-hull representation `PaperLib.Optimization.unitHypercube_eq_convexHull_vertices`, and extreme-point equivalence `PaperLib.Optimization.mem_extremePoints_unitHypercube_iff`.
2. **Active and interior index partition**: `PaperLib.Optimization.boxLowerActive`, `PaperLib.Optimization.boxInteriorIdx`, and `PaperLib.Optimization.boxUpperActive`, pairwise disjointness, exhaustiveness on `PaperLib.Optimization.unitHypercube`, and vertex characterization via empty interior index set.
3. **Quadratic objective, Weierstrass attainment, and concave vertex attainment**: `PaperLib.Optimization.boxQuadObj`, `PaperLib.Optimization.boxQuadVal`, Taylor increment formulas, convexity and strict convexity under `PosSemidef` and `PosDef`, attainment `PaperLib.Optimization.exists_isMinOn_boxQuadObj_unitHypercube`, and vertex attainment for concave objectives `PaperLib.Optimization.exists_mem_unitBoxVertices_isMinOn_of_neg_posSemidef`.
4. **First-order KKT and second-order optimality conditions**: `PaperLib.Optimization.IsBoxQPKKT`, `PaperLib.Optimization.boxCriticalCone`, `PaperLib.Optimization.IsBoxQPSecondOrder`, KKT and second-order necessity (`PaperLib.Optimization.exists_isBoxQPKKT_of_isLocalMinOn`, `PaperLib.Optimization.isBoxQPSecondOrder_of_isLocalMinOn`), principal interior submatrix positive semidefiniteness `PaperLib.Optimization.posSemidef_submatrix_boxInteriorIdx_of_isLocalMinOn`, Majthay's complete first- and second-order local minimizer equivalence `PaperLib.Optimization.isLocalMinOn_boxQuadObj_iff_kkt_and_secondOrder`, and `Fin 2` witnesses.

**Main definitions**

- `PaperLib.Optimization.unitHypercube`, `PaperLib.Optimization.unitBoxVertices`, `PaperLib.Optimization.indicatorVertex`.
- `PaperLib.Optimization.boxLowerActive`, `PaperLib.Optimization.boxInteriorIdx`, `PaperLib.Optimization.boxUpperActive`.
- `PaperLib.Optimization.boxQuadObj`, `PaperLib.Optimization.boxQuadVal`.
- `PaperLib.Optimization.IsBoxQPKKT`, `PaperLib.Optimization.boxCriticalCone`, `PaperLib.Optimization.IsBoxQPSecondOrder`.

**Main results**

- `PaperLib.Optimization.unitHypercube_eq_convexHull_vertices`, `PaperLib.Optimization.mem_extremePoints_unitHypercube_iff`, `PaperLib.Optimization.mem_unitBoxVertices_iff_boxInteriorIdx_eq_empty`.
- `PaperLib.Optimization.exists_isMinOn_boxQuadObj_unitHypercube`, `PaperLib.Optimization.exists_mem_unitBoxVertices_isMinOn_of_neg_posSemidef`.
- `PaperLib.Optimization.exists_isBoxQPKKT_of_isLocalMinOn`, `PaperLib.Optimization.isBoxQPSecondOrder_of_isLocalMinOn`, `PaperLib.Optimization.posSemidef_submatrix_boxInteriorIdx_of_isLocalMinOn`, `PaperLib.Optimization.isLocalMinOn_boxQuadObj_iff_kkt_and_secondOrder`.

**Sources**: [Mangasarian & Fromovitz 1967](https://doi.org/10.1016/0022-247x(67)90163-1), *The Fritz John necessary optimality conditions in the presence of equality and inequality constraints*; [Hiriart-Urruty, Strodiot & Nguyen 1984](https://doi.org/10.1007/bf01442169), *Generalized Hessian matrix and second-order optimality conditions for problems with C1,1 data*; [Burer & Vandenbussche 2008](https://doi.org/10.1007/s10107-006-0080-6), *A finite branch-and-bound algorithm for nonconvex quadratic programming via semidefinite relaxations*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Fletcher 2000](https://doi.org/10.1002/9781118723203), *Practical Methods of Optimization*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*


### Linear Programming Duality and KKT Optimality for RLT Relaxations

`PaperLib.Optimization.LinearProgramming.BoxQuadratic.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/BoxQuadratic/Duality.lean) · 13 public theorems · 7 definitions · 567 lines

This module establishes linear programming duality, attainment, and complementary-slackness Karush–Kuhn–Tucker (`KKT`) optimality for the `RLT` relaxation `(R)` and its dual `(R-D)` over a finite index type `ι`:

1. **RLT dual `(R-D)` and KKT conditions**: `PaperLib.Optimization.rltDualObj`, `PaperLib.Optimization.IsRLTDualFeasible`, `PaperLib.Optimization.rltDualVal`, and `PaperLib.Optimization.IsRLTKKT`.
2. **Lagrangian duality gap, weak duality, and LP strong duality**: `PaperLib.Optimization.trace_transpose_mul_eq_sum`, `PaperLib.Optimization.rlt_duality_gap_eq`, `PaperLib.Optimization.rlt_weak_duality`, `PaperLib.Optimization.isMinOn_rltFeasibleSet_iff_kkt`, `PaperLib.Optimization.rlt_strong_duality_and_attainment`, and `PaperLib.Optimization.rltDualVal_eq_rltVal`.

**Main definitions**

- `PaperLib.Optimization.rltDualObj`, `PaperLib.Optimization.IsRLTDualFeasible`, `PaperLib.Optimization.rltDualVal`, `PaperLib.Optimization.IsRLTKKT`.

**Main results**

- `PaperLib.Optimization.trace_transpose_mul_eq_sum`, `PaperLib.Optimization.rlt_duality_gap_eq`, `PaperLib.Optimization.rlt_weak_duality`, `PaperLib.Optimization.isMinOn_rltFeasibleSet_iff_kkt`, `PaperLib.Optimization.rlt_strong_duality_and_attainment`, `PaperLib.Optimization.rltDualVal_eq_rltVal`.

**Sources**: [Sherali & Adams 1999](https://doi.org/10.1007/978-1-4757-4388-3), *A Reformulation-Linearization Technique for Solving Discrete and Continuous Nonconvex Problems*; [Anstreicher 2009](https://doi.org/10.1007/s10898-008-9372-0), *Semidefinite programming versus the reformulation-linearization technique for nonconvex quadratically constrained quadratic programming*; [Bachem & Kern 1992](https://doi.org/10.1007/978-3-642-58152-6), *Linear Programming Duality*


### RLT and SDP-RLT Relaxations and Induced Convex Underestimators

`PaperLib.Optimization.LinearProgramming.BoxQuadratic.Relaxations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/BoxQuadratic/Relaxations.lean) · 71 public theorems · 11 definitions · 909 lines

This module develops the Reformulation–Linearization Technique (`RLT`) and Semidefinite–RLT (`SDP-RLT`) convex relaxations of box-constrained quadratic programs over a finite index type `ι`:

1. **Lifted quadratic objective and feasible sets**: `PaperLib.Optimization.liftedQuadObj`, `PaperLib.Optimization.liftedBoxSet` ($\mathcal{F}$), `PaperLib.Optimization.rltFeasibleSet` ($\mathcal{F}_R$, both in McCormick bound form and matrix-inequality form), and `PaperLib.Optimization.sdpRltFeasibleSet` ($\mathcal{F}_{RS}$), together with inclusions, convexity, compactness, and the unit-arrow Schur complement equivalence `PaperLib.Optimization.posSemidef_unitArrowMatrix_iff`.
2. **Relaxation optimal values and induced convex underestimators**: `PaperLib.Optimization.rltVal` ($\ell^*_R$), `PaperLib.Optimization.sdpRltVal` ($\ell^*_{RS}$), parametrized fiber slices `PaperLib.Optimization.rltSlice` and `PaperLib.Optimization.sdpRltSlice`, induced convex underestimators `PaperLib.Optimization.rltUnderest` ($\ell_R$) and `PaperLib.Optimization.sdpRltUnderest` ($\ell_{RS}$), convexity, continuity, reduced formulations, and the piecewise-linear closed form `PaperLib.Optimization.rltUnderest_eq_closed_form` / `PaperLib.Optimization.rltUnderest_eq_filter_sum`.

**Main definitions**

- `PaperLib.Optimization.liftedBoxSet`, `PaperLib.Optimization.rltFeasibleSet`, `PaperLib.Optimization.sdpRltFeasibleSet`, `PaperLib.Optimization.unitArrowMatrix`.
- `PaperLib.Optimization.rltSlice`, `PaperLib.Optimization.sdpRltSlice`, `PaperLib.Optimization.liftedQuadObj`.
- `PaperLib.Optimization.rltVal`, `PaperLib.Optimization.sdpRltVal`, `PaperLib.Optimization.rltUnderest`, `PaperLib.Optimization.sdpRltUnderest`.

**Main results**

- `PaperLib.Optimization.mem_rltFeasibleSet_iff_matrix_ineq`, `PaperLib.Optimization.convex_rltFeasibleSet`, `PaperLib.Optimization.convex_sdpRltFeasibleSet`, `PaperLib.Optimization.isCompact_rltFeasibleSet`, `PaperLib.Optimization.isCompact_sdpRltFeasibleSet`, `PaperLib.Optimization.posSemidef_unitArrowMatrix_iff`.
- `PaperLib.Optimization.rltVal_le_sdpRltVal`, `PaperLib.Optimization.sdpRltVal_le_boxQuadVal`, `PaperLib.Optimization.convexOn_rltUnderest`, `PaperLib.Optimization.convexOn_sdpRltUnderest`.
- `PaperLib.Optimization.rltVal_eq_sInf_rltUnderest`, `PaperLib.Optimization.sdpRltVal_eq_sInf_sdpRltUnderest`, `PaperLib.Optimization.rltUnderest_eq_closed_form`, `PaperLib.Optimization.rltUnderest_eq_filter_sum`, `PaperLib.Optimization.continuousOn_rltUnderest`, `PaperLib.Optimization.exists_isMinOn_rltUnderest`, `PaperLib.Optimization.exists_isMinOn_sdpRltUnderest`.

**Sources**: [Anstreicher 2009](https://doi.org/10.1007/s10898-008-9372-0), *Semidefinite programming versus the reformulation-linearization technique for nonconvex quadratically constrained quadratic programming*; [Burer & Letchford 2009](https://doi.org/10.1137/080729529), *On Nonconvex Quadratic Programming with Box Constraints*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*; [Sherali & Adams 1999](https://doi.org/10.1007/978-1-4757-4388-3), *A Reformulation-Linearization Technique for Solving Discrete and Continuous Nonconvex Problems*; [Wolkowicz, Saigal & Vandenberghe 2000](https://doi.org/10.1007/978-1-4615-4381-7), *Handbook of Semidefinite Programming*


### Canonical Linear Programming: Strong Duality, Complementary Slackness, and Trichotomy

`PaperLib.Optimization.LinearProgramming.Canonical.StrongDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/Canonical/StrongDuality.lean) · 88 public theorems · 21 definitions · 868 lines

This module provides a unified, universe-polymorphic API for linear programming in both **standard form** \[ \min \{ c^\top x : A x = b,\; x \ge 0 \} \quad \longleftrightarrow \quad \max \{ b^\top y : A^\top y \le c \} \] and **inequality form** \[ \min \{ c^\top x : A x \ge b \} \quad \longleftrightarrow \quad \max \{ b^\top y : A^\top y = c,\; y \ge 0 \} \] over any linearly ordered field `F` (`[Field F] [LinearOrder F] [IsStrictOrderedRing F]`, covering `ℚ` and `ℝ` simultaneously), bridging directly to `LinearProgramming` predicates.

**Main declarations**

- `Optimization.CanonicalLP.StandardLP`: bundled standard-form linear program `(A, b, c)` with primal/dual objectives, feasibility, optimality, dual slack, and unboundedness predicates.
- `Optimization.CanonicalLP.InequalityLP`: bundled inequality-form linear program `(A, b, c)` with sign-unrestricted primal variables and nonnegative dual multipliers.
- `Optimization.CanonicalLP.farkas_cone_separation`, `Optimization.CanonicalLP.farkas_cone_alternative`, `Optimization.CanonicalLP.farkas_inequality_separation`, `Optimization.CanonicalLP.farkas_unrestricted_separation`: polyhedral cone separation theorems (Farkas lemmas) over linearly ordered fields.
- `Optimization.CanonicalLP.lp_weak_duality`, `Optimization.CanonicalLP.lp_duality_gap_eq`, `Optimization.CanonicalLP.lp_complementary_slackness_gap_iff`, `Optimization.CanonicalLP.lp_complementary_slackness_iff`, `Optimization.CanonicalLP.lp_complementary_slackness_or_iff`: standard-form weak duality and complementary slackness.
- `Optimization.CanonicalLP.lp_strong_duality`, `Optimization.CanonicalLP.lp_strong_duality_of_bddBelow`, `Optimization.CanonicalLP.lp_strong_duality_sInf_eq_sSup`, `Optimization.CanonicalLP.lp_trichotomy`, `Optimization.CanonicalLP.lp_trichotomy_xor`, `Optimization.CanonicalLP.lp_dual_trichotomy`, `Optimization.CanonicalLP.lp_primal_dual_classification`: unconditional standard-form strong duality, primal/dual trichotomy, and the four-case primal–dual classification.
- `Optimization.CanonicalLP.ineqLP_weak_duality`, `Optimization.CanonicalLP.ineqLP_complementary_slackness_iff`, `Optimization.CanonicalLP.ineqLP_strong_duality`, `Optimization.CanonicalLP.ineqLP_trichotomy`, `Optimization.CanonicalLP.ineqLP_dual_trichotomy`: inequality-form weak duality, complementary slackness, strong duality, and trichotomy.

**Literature-linked results**

- *theorem, close match* — Proves Farkas cone separation and alternatives, weak and unconditional strong duality, complementary slackness, and the complete primal-dual feasibility/unboundedness trichotomy in both standard and inequality forms. (88 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Dantzig 1963](https://doi.org/10.7249/r366), *Linear Programming and Extensions*


### Canonical Linear Programming: Vertices, Basic Feasible Solutions, and Total Unimodularity

`PaperLib.Optimization.LinearProgramming.Canonical.VerticesTotalUnimod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/Canonical/VerticesTotalUnimod.lean) · 52 public theorems · 6 definitions · 828 lines

This module develops the polyhedral geometry and integrality foundations of canonical linear programming over arbitrary linearly ordered fields `F` and over `ℤ`/`ℝ`:

1. **Canonical polyhedra**: standard-form polyhedra `{x | A *ᵥ x = b ∧ 0 ≤ x}`, general half-space polyhedra `{x | A *ᵥ x ≤ b}`, and nonnegative half-space polyhedra `{x | 0 ≤ x ∧ A *ᵥ x ≤ b}` over any ordered commutative semiring/field, with convexity and canonical bridges to `Matrix.halfspacePolyhedron` over `ℝ`.
2. **Basic feasible solutions and extreme points**: `IsBasicFeasibleSol`, the exact vertex equivalence `isExtremePoint_iff_isBasicFeasibleSol` (extreme points of `{x | A *ᵥ x = b ∧ 0 ≤ x}` coincide with feasible points whose positive-support columns are linearly independent), finiteness of extreme points, and vertex attainment for every feasible standard-form LP bounded from below (`exists_optimal_basicFeasibleSol`, `exists_optimal_extremePoint_standardLP`).
3. **Total unimodularity**: `IsTotallyUnimodular (A : Matrix m n ℤ)` (every square submatrix has determinant in `{-1, 0, 1}`), exact equivalence with Mathlib's `Matrix.IsTotallyUnimodular`, closure under transpose, negation, row/column reindexing (permutation), appending identity rows or columns, and total unimodularity of bipartite graph and digraph incidence matrices.
4. **Hoffman–Kruskal theorem (both directions)**: `hoffman_kruskal_integral_vertices` proves that an integer matrix `A : Matrix m n ℤ` is totally unimodular if and only if for every integer right-hand side `b : m → ℤ`, every extreme point of `{x : n → ℝ | 0 ≤ x ∧ A *ᵥ x ≤ b}` is integral (`∈ intPoints n`), together with integral LP attainment and non-vacuity / sharpness witnesses (including the fractional vertex `(1/2, 1/2, 1/2)` of the 3-cycle incidence matrix).

**Main declarations**

- `Optimization.CanonicalLP.standardPolyhedron`, `Optimization.CanonicalLP.halfspacePolyhedron`, `Optimization.CanonicalLP.nonnegHalfspacePolyhedron`.
- `Optimization.CanonicalLP.IsBasicFeasibleSol`, `Optimization.CanonicalLP.isExtremePoint_iff_isBasicFeasibleSol`, `Optimization.CanonicalLP.finite_extremePoints_standardPolyhedron`, `Optimization.CanonicalLP.exists_basicFeasibleSol_of_nonempty`, `Optimization.CanonicalLP.exists_optimal_basicFeasibleSol`, `Optimization.CanonicalLP.exists_optimal_basicFeasibleSol_of_bddBelow`, `Optimization.CanonicalLP.exists_optimal_extremePoint_standardLP`.
- `Optimization.CanonicalLP.IsTotallyUnimodular`, `Optimization.CanonicalLP.isTotallyUnimodular_iff_matrix`, `Optimization.CanonicalLP.IsTotallyUnimodular.transpose`, `Optimization.CanonicalLP.IsTotallyUnimodular.neg`, `Optimization.CanonicalLP.IsTotallyUnimodular.reindex`, `Optimization.CanonicalLP.isTotallyUnimodular_fromRows_one_iff`, `Optimization.CanonicalLP.isTotallyUnimodular_fromCols_one_iff`, `Optimization.CanonicalLP.isTotallyUnimodular_bipartite_incMatrix`, `Optimization.CanonicalLP.isTotallyUnimodular_incMatrix_iff_isBipartite`, `Optimization.CanonicalLP.isTotallyUnimodular_digraph_incMatrix`.
- `Optimization.CanonicalLP.hoffman_kruskal_integral_vertices`, `Optimization.CanonicalLP.hoffman_kruskal_integral_lp_min`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence of extreme points and basic feasible solutions, total unimodularity of bipartite and digraph incidence matrices, the Hoffman-Kruskal integral-vertex theorem, and half-integral odd-cycle witnesses. (52 declarations; Hoffman & Kruskal 2009)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Hoffman & Kruskal 2009](https://doi.org/10.1007/978-3-540-68279-0_3), *Integral Boundary Points of Convex Polyhedra*


### Complementary Integer Splits, Greedy Capacity Pooling, and Redistribution

`PaperLib.Optimization.LinearProgramming.CapacityPooling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/CapacityPooling.lean) · 48 public theorems · 6 definitions · 623 lines

Reusable single-constraint capacity-pooling linear programming, sequential greedy allocation, integrality, complementary floor/ceiling partitioning, and integer budget redistribution.

**Main declarations**

- **Complementary integer splits**: `Optimization.ceil_one_sub_mul_add_floor_mul`, `Optimization.natCeil_one_sub_mul_add_natFloor_mul`.
- **Capacity-pooling LP**: `Optimization.excessDemand`, `Optimization.excessDemand_def`, `Optimization.excessDemand_apply`, `Optimization.excessDemand_nonneg`, `Optimization.IsPoolingFeasible`, `Optimization.isPoolingFeasible_def`, `Optimization.isPoolingFeasible_iff`, `Optimization.sum_excessDemand_sub_le_sum_surge`, `Optimization.mul_max_sum_excessDemand_sub_le_sum_mul`.
- **Sequential greedy allocation and integrality**: `Optimization.greedyPrefixSum`, `Optimization.greedyStep`, `Optimization.greedyPrefixSum_eq_min`, `Optimization.greedyPool`, `Optimization.greedySurge`, `Optimization.greedyPool_apply_eq_ite`, `Optimization.sum_greedyPool_eq`, `Optimization.sum_greedySurge_eq`, `Optimization.isPoolingFeasible_greedyPool`, `Optimization.greedyPool_isOptimal`, `Optimization.sum_greedySurge_perm_invariant`, `Optimization.sum_mul_greedySurge_perm_invariant`, `Optimization.greedyPool_exists_natCast`, `Optimization.greedySurge_exists_natCast`, `Optimization.exists_integral_optimal_pooling`.
- **Integer budget redistribution**: `Optimization.exists_nat_le_sum_eq_min_of_finset`, `Optimization.exists_pooling_transfer_of_budget_shift`, `Optimization.exists_isPoolingFeasible_of_budget_shift`, `Optimization.exists_pooling_transfer_of_sharing_le`.

**Literature-linked results**

- *theorem, close match* — Proves feasibility, LP optimality, integrality under integer capacities and demands, permutation invariance of total surge cost under uniform penalties, and floor/ceiling complementary split identities. (51 declarations; Nemhauser & Wolsey 1988)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*


### Multiple-Choice Master Linear Programs, Column Generation, and Fractionality Bounds

`PaperLib.Optimization.LinearProgramming.ColumnGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ColumnGeneration.lean) · 93 public theorems · 25 definitions · 1,398 lines

This module develops Dantzig–Wolfe / multiple-choice master linear programs `(MP)`, finite restricted master problems `(RMP)`, column-generation pricing optimality and improvement certificates over arbitrary (possibly infinite or uncountable) column families, extreme-point optimal attainment, and sharp extreme-point fractionality bounds:

1. **Multiple-choice master LP `(MP)` and pure (`{0, 1}`) policy relaxation**: finitely supported master weights `x : ∀ j, K j →₀ ℝ` over arbitrary column types `K : J → Type*`, master objective `LinearProgramming.MultipleChoice.masterObj`, linking resource consumption `LinearProgramming.MultipleChoice.masterResource`, master feasibility and optimality (`LinearProgramming.MultipleChoice.IsMasterFeasible`, `LinearProgramming.MultipleChoice.IsMasterOptimal`), pure policy embedding `LinearProgramming.MultipleChoice.pureToMaster`, LP relaxation lower bounds `LinearProgramming.MultipleChoice.IsMasterOptimal.le_pureMasterObj`, and binary exactness (`LinearProgramming.MultipleChoice.exists_pureToMaster_of_isBinaryMasterSol`, `LinearProgramming.MultipleChoice.IsMasterOptimal.exists_isPureMasterOptimal`).
2. **Column-generation pricing, weak duality, and `(RMP)` strong duality**: master dual objective `LinearProgramming.MultipleChoice.masterDualObj`, reduced cost `LinearProgramming.MultipleChoice.reducedCost`, exact master duality-gap identity `LinearProgramming.MultipleChoice.masterObj_sub_masterDualObj_eq`, unconditional master weak duality `LinearProgramming.MultipleChoice.masterDualObj_le_masterObj` across arbitrary `K j`, finite restricted master problems (`LinearProgramming.MultipleChoice.rmpObj`, `LinearProgramming.MultipleChoice.rmpResource`, `LinearProgramming.MultipleChoice.IsRestrictedMasterFeasible`, `LinearProgramming.MultipleChoice.rmpFeasibleSet`, `LinearProgramming.MultipleChoice.IsRestrictedMasterOptimal`), `Finsupp` lifting `LinearProgramming.MultipleChoice.rmpToMaster` and subset monotonicity `LinearProgramming.MultipleChoice.rmpEmbed`, `(RMP)` strong duality via slack reduction (`LinearProgramming.MultipleChoice.exists_rmpOptimal_and_dual_of_feasible`, `LinearProgramming.MultipleChoice.IsRestrictedMasterOptimal.exists_dual_eq`), the global `(MP)` optimality certificate from nonnegative reduced costs `LinearProgramming.MultipleChoice.isMasterOptimal_rmpToMaster_of_nonneg_reducedCost`, and negative reduced cost necessity `LinearProgramming.MultipleChoice.exists_reducedCost_lt_zero_of_lt`.
3. **Compactness, extreme-point attainment, and fractionality bounds**: convexity and compactness of `rmpFeasibleSet`, extreme-point optimal attainment `LinearProgramming.MultipleChoice.exists_mem_extremePoints_isRestrictedMasterOptimal`, fractional blocks `LinearProgramming.MultipleChoice.IsFractionalBlock`, standard-form extreme-point lifting, the joint fractional-block plus strict-slack bound `LinearProgramming.MultipleChoice.card_fractionalBlocks_add_card_slack_le`, the global fractional-block bound `LinearProgramming.MultipleChoice.card_fractionalBlocks_le` (`≤ Fintype.card m`), the per-block active-column bound `LinearProgramming.MultipleChoice.card_support_block_le` (`≤ Fintype.card m + 1`), single-resource specializations (`Fintype.card m ≤ 1` and `[Unique m]`), and nontrivial `Fin 2` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`masterObj`, `masterResource`, `IsMasterFeasible`, `IsMasterFeasible.masterResource_le`, `IsMasterFeasible.sum_eq_one`, `IsMasterFeasible.nonneg`, `IsMasterFeasible.le_one`, `IsMasterOptimal`, `IsMasterOptimal.isMasterFeasible`, `IsMasterOptimal.le_masterObj`, `IsPureMasterFeasible`, `pureMasterObj`, `IsPureMasterOptimal`, `pureToMaster`, `masterResource_pureToMaster`, `masterObj_pureToMaster`, `isMasterFeasible_pureToMaster_iff`, `IsMasterOptimal.le_pureMasterObj`, `IsBinaryMasterSol`, `isBinaryMasterSol_pureToMaster`, `exists_pureToMaster_of_isBinaryMasterSol`, `IsMasterOptimal.exists_isPureMasterOptimal`, `masterDualObj`, `reducedCost`, `IsMasterDualFeasible`, `IsMasterDualFeasible.eta_nonpos`, `IsMasterDualFeasible.reducedCost_nonneg`, `masterObj_sub_masterDualObj_eq`, `masterDualObj_le_masterObj`, `isMasterOptimal_of_masterDualObj_eq`, `rmpToMaster`, `rmpEmbed`, `rmpToMaster_rmpEmbed`, `rmpObj`, `rmpResource`, `IsRestrictedMasterFeasible`, `IsRestrictedMasterFeasible.rmpResource_le`, `IsRestrictedMasterFeasible.sum_eq_one`, `IsRestrictedMasterFeasible.nonneg`, `IsRestrictedMasterFeasible.le_one` …

**Literature-linked results**

- *theorem, close match* — Proves master weak/strong pricing optimality via nonnegative reduced costs, monotone improvement across restricted master problems, extreme-point attainment, and sharp bounds on the number of fractional blocks. (93 declarations; Barnhart, Johnson, Nemhauser et al. 1998)

**Sources**: [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Barnhart, Johnson, Nemhauser et al. 1998](https://doi.org/10.1287/opre.46.3.316), *Branch-and-Price: Column Generation for Solving Huge Integer Programs*


### Column Generation: Master Problem, Restricted Master Duality, and Lagrangian Bounds

`PaperLib.Optimization.LinearProgramming.ColumnGeneration.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ColumnGeneration/Basic.lean) · 85 public theorems · 20 definitions · 1,241 lines

Foundational theory for Dantzig–Wolfe column generation on linear programs with linking capacity constraints, per-block convexity constraints, and per-block dummy slack variables:

1. **Master LP (`MP`), Restricted Master LP (`RMP(S)`), and dual formulations**: primal objective (`PaperLib.Optimization.cgPrimalObj`), full and restricted primal feasibility and optimality (`PaperLib.Optimization.IsCGPrimalFeasible`, `PaperLib.Optimization.IsCGRMPFeasible`, `PaperLib.Optimization.IsCGPrimalOptimal`, `PaperLib.Optimization.IsCGRMPOptimal`), dual objective (`PaperLib.Optimization.cgDualObj`), column reduced costs (`PaperLib.Optimization.cgReducedCost`), and full and restricted dual feasibility and optimality (`PaperLib.Optimization.IsCGRMPDualFeasible`, `PaperLib.Optimization.IsCGDualFeasible`, `PaperLib.Optimization.IsCGRMPDualOptimal`, `PaperLib.Optimization.IsCGDualOptimal`).
2. **Dummy feasibility, exact duality gap, weak duality, complementary slackness, and strong LP duality**: dummy primal feasibility (`PaperLib.Optimization.isCGPrimalFeasible_dummy`, `PaperLib.Optimization.isCGRMPFeasible_dummy`, `PaperLib.Optimization.cgPrimalObj_dummy`), zero dual feasibility (`PaperLib.Optimization.isCGRMPDualFeasible_zero`, `PaperLib.Optimization.isCGDualFeasible_zero`), exact duality gap decomposition (`PaperLib.Optimization.cgPrimalObj_sub_cgDualObj_eq`), weak duality and complementary slackness (`PaperLib.Optimization.cg_rmp_weak_duality`, `PaperLib.Optimization.cg_weak_duality`, `PaperLib.Optimization.cg_rmp_complementary_slackness_iff`, `PaperLib.Optimization.cg_complementary_slackness_iff`), mutual optimality certificates, and unconditional strong LP duality for finite `RMP(S)` over linearly ordered fields (`PaperLib.Optimization.exists_isCGRMPOptimal_and_dualOptimal_of_feasible`, `PaperLib.Optimization.exists_isCGRMPOptimal_and_dualOptimal_of_nonneg`, `PaperLib.Optimization.exists_isCGPrimalOptimal_and_dualOptimal_of_feasible`).
3. **Global Master optimality, Lagrangian lower bounds, and dual-invariance stopping**: global `MP` primal and dual optimality from nonnegative reduced costs (`PaperLib.Optimization.isCGPrimalOptimal_of_rmp_eq_dual_and_reducedCost_nonneg`, `PaperLib.Optimization.isCGDualOptimal_of_rmp_eq_dual_and_reducedCost_nonneg`), Dantzig–Wolfe / Lagrangian lower bounds and monotonic updates (`PaperLib.Optimization.cgDualObj_add_sum_min_le_cgPrimalObj`, `PaperLib.Optimization.cgPrimalObj_add_sum_min_le_cgPrimalObj`, `PaperLib.Optimization.max_lagrangian_bound_le_cgPrimalObj`, `PaperLib.Optimization.isCGPrimalOptimal_of_lower_bound_eq`, `PaperLib.Optimization.isCGPrimalOptimal_of_lagrangian_bound_eq`), and strict dual infeasibility and dual change upon adjoining a negative-reduced-cost column (`PaperLib.Optimization.cgAdjoinCol`, `PaperLib.Optimization.notMem_of_isCGRMPDualFeasible_of_reducedCost_neg`, `PaperLib.Optimization.not_isCGRMPDualFeasible_cgAdjoinCol_of_reducedCost_neg`, `PaperLib.Optimization.dual_ne_of_isCGRMPDualFeasible_cgAdjoinCol`).

**Main definitions**

- `PaperLib.Optimization.cgPrimalObj`, `PaperLib.Optimization.IsCGPrimalFeasible`, `PaperLib.Optimization.IsCGRMPFeasible`, `PaperLib.Optimization.IsCGPrimalOptimal`, `PaperLib.Optimization.IsCGRMPOptimal`.
- `PaperLib.Optimization.cgDualObj`, `PaperLib.Optimization.cgReducedCost`, `PaperLib.Optimization.IsCGRMPDualFeasible`, `PaperLib.Optimization.IsCGDualFeasible`, `PaperLib.Optimization.IsCGRMPDualOptimal`, `PaperLib.Optimization.IsCGDualOptimal`.
- `PaperLib.Optimization.cgAdjoinCol`.

**Main results**

- `PaperLib.Optimization.isCGPrimalFeasible_dummy`, `PaperLib.Optimization.isCGRMPFeasible_dummy`, `PaperLib.Optimization.cgPrimalObj_dummy`, `PaperLib.Optimization.isCGRMPDualFeasible_zero`, `PaperLib.Optimization.isCGDualFeasible_zero`.
- `PaperLib.Optimization.cgPrimalObj_sub_cgDualObj_eq`, `PaperLib.Optimization.cg_rmp_weak_duality`, `PaperLib.Optimization.cg_weak_duality`, `PaperLib.Optimization.cg_rmp_complementary_slackness_iff`, `PaperLib.Optimization.cg_complementary_slackness_iff`, `PaperLib.Optimization.isCGRMPOptimal_of_eq_dual`, `PaperLib.Optimization.isCGRMPDualOptimal_of_eq_primal`, `PaperLib.Optimization.isCGPrimalOptimal_of_eq_dual`, `PaperLib.Optimization.isCGDualOptimal_of_eq_primal`.
- `PaperLib.Optimization.exists_isCGRMPDualOptimal_of_isCGRMPOptimal`, `PaperLib.Optimization.exists_isCGRMPOptimal_and_dualOptimal_of_feasible`, `PaperLib.Optimization.exists_isCGRMPOptimal_and_dualOptimal_of_nonneg`, `PaperLib.Optimization.exists_isCGPrimalOptimal_and_dualOptimal_of_feasible`.
- `PaperLib.Optimization.isCGPrimalOptimal_of_rmp_eq_dual_and_reducedCost_nonneg`, `PaperLib.Optimization.isCGDualOptimal_of_rmp_eq_dual_and_reducedCost_nonneg`, `PaperLib.Optimization.cgDualObj_add_sum_min_le_cgPrimalObj`, `PaperLib.Optimization.cgPrimalObj_add_sum_min_le_cgPrimalObj`, `PaperLib.Optimization.max_lagrangian_bound_le_cgPrimalObj`, `PaperLib.Optimization.isCGPrimalOptimal_of_lower_bound_eq`, `PaperLib.Optimization.isCGPrimalOptimal_of_lagrangian_bound_eq`.
- `PaperLib.Optimization.notMem_of_isCGRMPDualFeasible_of_reducedCost_neg`, `PaperLib.Optimization.not_isCGRMPDualFeasible_cgAdjoinCol_of_reducedCost_neg`, `PaperLib.Optimization.dual_ne_of_isCGRMPDualFeasible_cgAdjoinCol`.

**Sources**: [Desaulniers, Desrosiers & Solomon 2005](https://doi.org/10.1007/b135457), *Column Generation*; [Dantzig & Wolfe 1960](https://doi.org/10.1287/opre.8.1.101), *Decomposition Principle for Linear Programs*; [Lübbecke & Desrosiers 2005](https://doi.org/10.1287/opre.1050.0234), *Selected Topics in Column Generation*


### Set-Partitioning Reformulation and Master Programs for Column Generation

`PaperLib.Optimization.LinearProgramming.ColumnGeneration.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ColumnGeneration/Defs.lean) · 77 public theorems · 17 definitions · 1,051 lines

This module develops the foundational definitions and exact set-partitioning reformulation for multi-segment, multi-epoch block-allocation programs decomposed by segment trajectory plans.

**Main definitions**

- `PaperLib.Optimization.ColumnGeneration.SegmentPlan`: composite trajectory plans across epochs, with `Fintype`, `DecidableEq`, and `@[ext]` instances.
- `PaperLib.Optimization.ColumnGeneration.BlockAllocationProgram`: multi-segment, multi-epoch block-allocation mixed-integer programs with linear coupling constraints and non-separable trajectory costs.
- `PaperLib.Optimization.ColumnGeneration.IsPrimalFeasible`, `PaperLib.Optimization.ColumnGeneration.primalObjective`, `PaperLib.Optimization.ColumnGeneration.IsPrimalOptimal`: natural-variable mixed-integer formulation.
- `PaperLib.Optimization.ColumnGeneration.planCost`, `PaperLib.Optimization.ColumnGeneration.naturalAlloc`, `PaperLib.Optimization.ColumnGeneration.IsRestrictedLPFeasible`, `PaperLib.Optimization.ColumnGeneration.IsMasterLPFeasible`, `PaperLib.Optimization.ColumnGeneration.IsMasterIntFeasible`, `PaperLib.Optimization.ColumnGeneration.masterObjective`, `PaperLib.Optimization.ColumnGeneration.IsRestrictedLPOptimal`, `PaperLib.Optimization.ColumnGeneration.IsMasterLPOptimal`, `PaperLib.Optimization.ColumnGeneration.IsMasterIntOptimal`: restricted and full master LP relaxations and the binary set-partitioning master formulation.
- `PaperLib.Optimization.ColumnGeneration.toMasterPlan`, `PaperLib.Optimization.ColumnGeneration.toMasterWeights`, `PaperLib.Optimization.ColumnGeneration.fromMasterPlan`: bidirectional maps between natural allocations and composite plan weights.

**Main results**

- `PaperLib.Optimization.ColumnGeneration.exists_unique_plan_of_isMasterIntFeasible`: unique plan selection under binary convexity constraints.
- `PaperLib.Optimization.ColumnGeneration.isMasterIntFeasible_toMasterWeights`, `PaperLib.Optimization.ColumnGeneration.masterObjective_toMasterWeights`, `PaperLib.Optimization.ColumnGeneration.isPrimalFeasible_fromMasterPlan`, `PaperLib.Optimization.ColumnGeneration.primalObjective_fromMasterPlan`: feasibility and exact objective preservation across the reformulation maps.
- `PaperLib.Optimization.ColumnGeneration.isPrimalOptimal_iff_isMasterIntOptimal`: exact equivalence of optimal solutions between natural-variable and set-partitioning master mixed-integer formulations.
- `PaperLib.Optimization.ColumnGeneration.sInf_primalObjective_eq_sInf_masterObjective`: equality of real infimal optimal values.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Barnhart, Johnson, Nemhauser et al. 1998](https://doi.org/10.1287/opre.46.3.316), *Branch-and-Price: Column Generation for Solving Huge Integer Programs*; [Vanderbeck 2000](https://doi.org/10.1287/opre.48.1.111.12453), *On Dantzig-Wolfe Decomposition in Integer Programming and ways to Perform Branching in a Branch-and-Price Algorithm*; [Lübbecke & Desrosiers 2005](https://doi.org/10.1287/opre.1050.0234), *Selected Topics in Column Generation*


### Generalized Discrete Branching, Tri-Partite Disjunction, and Node LP Duality

`PaperLib.Optimization.LinearProgramming.ColumnGeneration.DiscreteBranching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ColumnGeneration/DiscreteBranching.lean) · 65 public theorems · 18 definitions · 1,073 lines

This module develops generalized coordinate floor/ceiling operators on finite subsets of $\mathbb{R}^d$, non-Cartesian stalling of bi-partite coordinate branching versus Cartesian coordinate separation, the tri-partite branching disjunction with incumbent elimination and integer partitioning, and branch-and-bound node formulations with LP attainment.

**Main definitions**

- `PaperLib.Optimization.ColumnGeneration.discreteFloor`, `PaperLib.Optimization.ColumnGeneration.discreteCeil`: generalized coordinate floor and ceiling operators on finite subsets of $\mathbb{R}^d$.
- `PaperLib.Optimization.ColumnGeneration.subAllocPlans`, `PaperLib.Optimization.ColumnGeneration.filterSubAlloc`: plan subsets restricted to filtered local allocation sets.
- `PaperLib.Optimization.ColumnGeneration.BranchSubproblem`, `PaperLib.Optimization.ColumnGeneration.BranchSolution`, `PaperLib.Optimization.ColumnGeneration.rootNode`: branch-and-bound node and solution structures.
- `PaperLib.Optimization.ColumnGeneration.IsNodeLPFeasible`, `PaperLib.Optimization.ColumnGeneration.IsNodeIntFeasible`, `PaperLib.Optimization.ColumnGeneration.IsNodeLPOptimal`, `PaperLib.Optimization.ColumnGeneration.IsNodeIntOptimal`: node-level LP and mixed-integer feasibility and optimality predicates.

**Main results**

- `PaperLib.Optimization.ColumnGeneration.exists_nonCartesian_bipartite_stall`, `PaperLib.Optimization.ColumnGeneration.exists_coord_not_mem_image_of_not_mem_piFinset`, `PaperLib.Optimization.ColumnGeneration.image_piFinset_eq_of_nonempty`: non-Cartesian stalling counterexample versus Cartesian coordinate separation.
- `PaperLib.Optimization.ColumnGeneration.exists_tripartite_pivot_of_fractional_plan`, `PaperLib.Optimization.ColumnGeneration.exists_tripartite_pivot_of_not_mem_allocSet`, `PaperLib.Optimization.ColumnGeneration.tripartite_active_lt_and_gt_nonempty`, `PaperLib.Optimization.ColumnGeneration.card_tripartite_left_lt`, `PaperLib.Optimization.ColumnGeneration.card_tripartite_mid_lt`, `PaperLib.Optimization.ColumnGeneration.card_tripartite_right_lt`: tri-partite pivot existence and strict local cardinality reduction across all three children.
- `PaperLib.Optimization.ColumnGeneration.tripartite_eliminates_incumbent_left`, `PaperLib.Optimization.ColumnGeneration.tripartite_eliminates_incumbent_mid`, `PaperLib.Optimization.ColumnGeneration.tripartite_eliminates_incumbent_right`, `PaperLib.Optimization.ColumnGeneration.tripartite_partition_intFeasible`, `PaperLib.Optimization.ColumnGeneration.tripartite_partition_masterIntFeasible`: incumbent elimination and exact integer-feasibility partitioning.
- `PaperLib.Optimization.ColumnGeneration.exists_nodeLPOptimal_of_bddBelow`, `PaperLib.Optimization.ColumnGeneration.bddBelow_nodeLP_of_master`: node LP attainment from boundedness below.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Barnhart, Johnson, Nemhauser et al. 1998](https://doi.org/10.1287/opre.46.3.316), *Branch-and-Price: Column Generation for Solving Huge Integer Programs*; [Vanderbeck 2000](https://doi.org/10.1287/opre.48.1.111.12453), *On Dantzig-Wolfe Decomposition in Integer Programming and ways to Perform Branching in a Branch-and-Price Algorithm*; [Vanderbeck 2010](https://doi.org/10.1007/s10107-009-0334-1), *Branching in branch-and-price: a generic scheme*


### Restricted Master LP Duality, Reduced Costs, and Column Generation Convergence

`PaperLib.Optimization.LinearProgramming.ColumnGeneration.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ColumnGeneration/Duality.lean) · 40 public theorems · 18 definitions · 1,413 lines

This module develops primal–dual linear programming theory and exact finite-convergence guarantees for column generation on block-allocation programs (`PaperLib.Optimization.ColumnGeneration.BlockAllocationProgram`).

**Main definitions**

- `PaperLib.Optimization.ColumnGeneration.reducedCost`: reduced cost of a composite segment plan relative to coupling and convexity dual multipliers.
- `PaperLib.Optimization.ColumnGeneration.IsRestrictedDualFeasible`, `PaperLib.Optimization.ColumnGeneration.IsFullDualFeasible`, `PaperLib.Optimization.ColumnGeneration.masterDualObjective`, `PaperLib.Optimization.ColumnGeneration.IsRestrictedDualOptimal`, `PaperLib.Optimization.ColumnGeneration.IsFullDualOptimal`: restricted and full master LP dual feasibility, objective, and optimality.

**Main results**

- `PaperLib.Optimization.ColumnGeneration.rmp_objective_sub_dualObjective_eq`, `PaperLib.Optimization.ColumnGeneration.rmp_weak_duality`, `PaperLib.Optimization.ColumnGeneration.rmp_complementary_slackness`: exact primal–dual gap identity, weak duality, and complementary slackness for the restricted master LP.
- `PaperLib.Optimization.ColumnGeneration.exists_rmp_dualOptimal_of_isRestrictedLPOptimal`, `PaperLib.Optimization.ColumnGeneration.exists_rmp_primalOptimal_and_dualOptimal_of_bddBelow`, `PaperLib.Optimization.ColumnGeneration.exists_rmp_primalOptimal_and_dualOptimal_of_feasible`: unconditional strong LP duality for the restricted master problem via embedding into sign-unrestricted inequality linear programs.
- `PaperLib.Optimization.ColumnGeneration.isMasterLPOptimal_of_nonneg_reducedCost`, `PaperLib.Optimization.ColumnGeneration.isFullDualOptimal_of_nonneg_reducedCost`, `PaperLib.Optimization.ColumnGeneration.not_mem_subPlans_of_neg_reducedCost`, `PaperLib.Optimization.ColumnGeneration.columnGeneration_finite_convergence`: global master LP optimality criterion, pricing-pivot exclusion, and finite-step column generation convergence.

**Sources**: [Desaulniers, Desrosiers & Solomon 2005](https://doi.org/10.1007/b135457), *Column Generation*; [Dantzig & Wolfe 1960](https://doi.org/10.1287/opre.8.1.101), *Decomposition Principle for Linear Programs*; [Lübbecke & Desrosiers 2005](https://doi.org/10.1287/opre.1050.0234), *Selected Topics in Column Generation*; [Barnhart, Johnson, Nemhauser et al. 1998](https://doi.org/10.1287/opre.46.3.316), *Branch-and-Price: Column Generation for Solving Huge Integer Programs*


### Column Generation: Pricing Filter Pool and Price-and-Branch Integrality

`PaperLib.Optimization.LinearProgramming.ColumnGeneration.PriceBranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ColumnGeneration/PriceBranch.lean) · 50 public theorems · 14 definitions · 752 lines

Pricing-filter pool design, finite-column termination cardinality bounds, `{0, 1}` price-and-branch (P&B) integer master and restricted master formulations, and exclusive per-block column selection:

1. **Pricing filter pool, fallback global optimality, and finite-column termination**: congested linking constraints (`PaperLib.Optimization.cgCongestedConstraint`, `PaperLib.Optimization.cgCongestedFinset`), filtered block pool (`PaperLib.Optimization.cgFilteredPool`, `PaperLib.Optimization.cgFilteredPoolFinset`), fresh-column and strict dual-change guarantees on filtered pools, fallback full-pass global optimality (`PaperLib.Optimization.isCGPrimalOptimal_of_filtered_fallback`, `PaperLib.Optimization.isCGDualOptimal_of_filtered_fallback`), and strict active-column cardinality increase bounded by `Fintype.card (Σ p : P, V p)` (`PaperLib.Optimization.cgActiveCard`, `PaperLib.Optimization.cgActiveCard_le_card`, `PaperLib.Optimization.cgActiveCard_lt_cgAdjoinCol_of_reducedCost_neg`).
2. **Price-and-Branch (`P&B`) integrality, unique selection, and optimality sandwich**: `{0, 1}` integrality (`PaperLib.Optimization.IsCGIntegral`), full integer Master LP and restricted P&B feasibility and optimality (`PaperLib.Optimization.IsCGIntegerFeasible`, `PaperLib.Optimization.IsCGIntegerOptimal`, `PaperLib.Optimization.IsCGPBFeasible`, `PaperLib.Optimization.IsCGPBOptimal`), guaranteed dummy P&B feasibility (`PaperLib.Optimization.isCGPBFeasible_dummy`, `PaperLib.Optimization.exists_isCGPBFeasible_of_nonneg`), exclusive per-block dummy-or-unique-column `{0, 1}` selection (`PaperLib.Optimization.IsCGIntegerFeasible.dummy_or_unique_col`), relaxation lower-bound sandwich (`PaperLib.Optimization.lb_le_cgPrimalObj_of_isCGIntegerFeasible`, `PaperLib.Optimization.cgPrimalObj_le_of_isCGIntegerOptimal_of_isCGPBFeasible`), and zero-gap global integer optimality (`PaperLib.Optimization.isCGIntegerOptimal_of_isCGPBFeasible_le_lb`).

**Main definitions**

- `PaperLib.Optimization.cgCongestedConstraint`, `PaperLib.Optimization.cgCongestedFinset`, `PaperLib.Optimization.cgFilteredPool`, `PaperLib.Optimization.cgFilteredPoolFinset`, `PaperLib.Optimization.cgActiveCard`.
- `PaperLib.Optimization.IsCGIntegral`, `PaperLib.Optimization.IsCGIntegerFeasible`, `PaperLib.Optimization.IsCGIntegerOptimal`, `PaperLib.Optimization.IsCGPBFeasible`, `PaperLib.Optimization.IsCGPBOptimal`.

**Main results**

- `PaperLib.Optimization.notMem_of_cgFilteredPool_of_reducedCost_neg`, `PaperLib.Optimization.dual_ne_of_cgFilteredPool_of_reducedCost_neg`, `PaperLib.Optimization.isCGPrimalOptimal_of_filtered_fallback`, `PaperLib.Optimization.isCGDualOptimal_of_filtered_fallback`.
- `PaperLib.Optimization.cgActiveCard_le_card`, `PaperLib.Optimization.cgActiveCard_cgAdjoinCol_eq_add_one`, `PaperLib.Optimization.cgActiveCard_lt_cgAdjoinCol_of_reducedCost_neg`.
- `PaperLib.Optimization.isCGIntegral_dummy`, `PaperLib.Optimization.isCGIntegerFeasible_dummy`, `PaperLib.Optimization.isCGPBFeasible_dummy`, `PaperLib.Optimization.exists_isCGPBFeasible_of_nonneg`, `PaperLib.Optimization.IsCGIntegerFeasible.dummy_or_unique_col`, `PaperLib.Optimization.lb_le_cgPrimalObj_of_isCGIntegerFeasible`, `PaperLib.Optimization.cgPrimalObj_le_of_isCGIntegerOptimal_of_isCGPBFeasible`, `PaperLib.Optimization.isCGIntegerOptimal_of_isCGPBFeasible_le_lb`.

**Sources**: [Desaulniers, Desrosiers & Solomon 2005](https://doi.org/10.1007/b135457), *Column Generation*; [Lübbecke & Desrosiers 2005](https://doi.org/10.1287/opre.1050.0234), *Selected Topics in Column Generation*; [Barnhart, Johnson, Nemhauser et al. 1998](https://doi.org/10.1287/opre.46.3.316), *Branch-and-Price: Column Generation for Solving Huge Integer Programs*


### Tri-Partite Branch-and-Price Search Tree and Exact Finite Convergence

`PaperLib.Optimization.LinearProgramming.ColumnGeneration.TripartiteBranching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ColumnGeneration/TripartiteBranching.lean) · 10 public theorems · 17 definitions · 1,286 lines

This module constructs the finite termination measure and well-founded recursive tri-partite branch-and-price solver, establishing exponential search-tree size upper bounds and exact finite convergence to a global mixed-integer optimum.

**Main definitions**

- `PaperLib.Optimization.ColumnGeneration.nodeMeasure`: finite natural-number termination measure of a branch-and-bound subproblem node.
- `PaperLib.Optimization.ColumnGeneration.BranchSubproblem.branchYLeft`, `PaperLib.Optimization.ColumnGeneration.BranchSubproblem.branchYRight`, `PaperLib.Optimization.ColumnGeneration.BranchSubproblem.filterAlloc`: child subproblem constructors for integer-variable and local-allocation branching.
- `PaperLib.Optimization.ColumnGeneration.combineOptSolutions`, `PaperLib.Optimization.ColumnGeneration.branchAndPriceSolveWithCount`, `PaperLib.Optimization.ColumnGeneration.branchAndPriceSolve`, `PaperLib.Optimization.ColumnGeneration.branchAndPriceTreeSize`: recursive branch-and-price solver and explored-node counter.

**Main results**

- `PaperLib.Optimization.ColumnGeneration.nodeMeasure_strict_decrease`, `PaperLib.Optimization.ColumnGeneration.nodeMeasure_strict_decrease_y`, `PaperLib.Optimization.ColumnGeneration.nodeMeasure_strict_decrease_bipartite`, `PaperLib.Optimization.ColumnGeneration.nodeMeasure_strict_decrease_tripartite`: strict termination measure decrease across integer, bi-partite, and tri-partite branching rules.
- `PaperLib.Optimization.ColumnGeneration.branchAndPriceTreeSize_le`: exponential tree-size upper bound `3 ^ nodeMeasure node`.
- `PaperLib.Optimization.ColumnGeneration.branchAndPriceSolve_subproblem_exact`, `PaperLib.Optimization.ColumnGeneration.branchAndPriceSolve_exact`, `PaperLib.Optimization.ColumnGeneration.branchAndPriceSolve_exact_noGlobalInt`: exact finite convergence of tri-partite branch-and-price to a global mixed-integer optimum or infeasibility certificate.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Barnhart, Johnson, Nemhauser et al. 1998](https://doi.org/10.1287/opre.46.3.316), *Branch-and-Price: Column Generation for Solving Huge Integer Programs*; [Vanderbeck 2000](https://doi.org/10.1287/opre.48.1.111.12453), *On Dantzig-Wolfe Decomposition in Integer Programming and ways to Perform Branching in a Branch-and-Price Algorithm*; [Vanderbeck 2010](https://doi.org/10.1007/s10107-009-0334-1), *Branching in branch-and-price: a generic scheme*


### Uni-Parametric Sufficient LCPs, Polynomial Lifting, and Component Bounds

`PaperLib.Optimization.LinearProgramming.Complementarity.ParametricPencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/Complementarity/ParametricPencil.lean) · 33 public theorems · 7 definitions · 1,373 lines

For a finite index type `ι`, this module develops the polynomial-lifting framework for uni-parametric linear complementarity problems `LCP(M₀ + θ • M₁, q₀ + θ • q₁)` (`θ : ℝ`) and connected-component bounds for univariate real semi-algebraic polynomial sets:

1. **Affine pencils and polynomial lifting**: polynomial lifts `Complementarity.polyLiftMatrix`, `Complementarity.polyLiftVec`, and `Complementarity.polyLiftBasisMatrix` into `R[X]`, basis determinant polynomial `Complementarity.basisDetPoly`, adjugate basic-vector polynomial `Complementarity.basisAdjugateVecPoly`, evaluation compatibility (`Complementarity.eval_basisDetPoly`, `Complementarity.eval_basisAdjugateVecPoly`), weak sign invariance across `P₀`- and `P`-matrix loci (`Complementarity.complementaryBasisSign_mul_det_pencil_eq_principalMinor`, `Complementarity.complementaryBasisSign_mul_det_pencil_nonneg_of_isP0Matrix`, `Complementarity.complementaryBasisSign_mul_det_pencil_pos_of_isP0Matrix_of_ne_zero`, `Complementarity.complementaryBasisSign_mul_det_pencil_pos_of_isPMatrix`), uniform degree bounds `≤ Fintype.card ι` (`Complementarity.natDegree_basisDetPoly_le`, `Complementarity.natDegree_basisAdjugateVecPoly_le`), and rational adjugate basic-solution representation on `{θ | (basisDetPoly M₀ M₁ B τ).eval θ ≠ 0}` (`Complementarity.basicSolVec_eq_smul_eval_basisAdjugateVecPoly`, `Complementarity.isLCPSolution_basicPairZ_pencil_iff`).
2. **Odd-multiplicity root separation and connected-component bounds**: existence of an odd-multiplicity root on `(a, b)` when `p.eval a * p.eval b < 0` (`Complementarity.exists_odd_multiplicity_root_of_eval_mul_lt_zero`), the `n / 2 + 1` bound on connected components of univariate real polynomial sublevel/superlevel sets on intervals (`Complementarity.ncard_connectedComponents_nonneg_le`, `Complementarity.ncard_connectedComponents_pos_le`, `Complementarity.ncard_connectedComponents_nonpos_le`, `Complementarity.ncard_connectedComponents_neg_le`), the `c₁ + c₂ - 1` intersection bound (`Complementarity.ncard_connectedComponents_inter_le`), the `(Fintype.card ι + 1) * (Fintype.card ι / 2) + 1` bound for the nonsingular basic-solution locus (`Complementarity.nonsingBasicLocus`, `Complementarity.ncard_connectedComponents_nonsingBasicLocus_le`), single-polynomial sharpness (`Complementarity.sharpness_nonneg_connectedComponents`), and a `Fin 2` monotone `P`-matrix pencil exhibiting `3 > 2 / 2 + 1` connected components (`Complementarity.exists_nonsingBasicLocus_three_components_fin_two`).

**Main declarations**

- `Complementarity.polyLiftMatrix`, `Complementarity.polyLiftMatrix_def`, `Complementarity.polyLiftMatrix_apply`, `Complementarity.polyLiftMatrix_map_eval`, `Complementarity.polyLiftVec`, `Complementarity.polyLiftVec_def`, `Complementarity.polyLiftVec_apply`, `Complementarity.eval_polyLiftVec`, `Complementarity.polyLiftBasisMatrix`, `Complementarity.polyLiftBasisMatrix_def`, `Complementarity.polyLiftBasisMatrix_apply_inl`, `Complementarity.polyLiftBasisMatrix_apply_inr`, `Complementarity.basisDetPoly`, `Complementarity.basisDetPoly_def`, `Complementarity.basisAdjugateVecPoly`, `Complementarity.basisAdjugateVecPoly_def`, `Complementarity.basisAdjugateVecPoly_apply`, `Complementarity.eval_basisDetPoly`, `Complementarity.eval_basisAdjugateVecPoly`, `Complementarity.complementaryBasisSign_mul_det_pencil_eq_principalMinor`, `Complementarity.complementaryBasisSign_mul_det_pencil_nonneg_of_isP0Matrix`, `Complementarity.complementaryBasisSign_mul_det_pencil_pos_of_isP0Matrix_of_ne_zero`, `Complementarity.complementaryBasisSign_mul_det_pencil_pos_of_isPMatrix`, `Complementarity.natDegree_basisDetPoly_le`, `Complementarity.natDegree_basisAdjugateVecPoly_le`, `Complementarity.basicSolVec_eq_smul_eval_basisAdjugateVecPoly`, `Complementarity.isLCPSolution_basicPairZ_pencil_iff`.
- `Complementarity.exists_odd_multiplicity_root_of_eval_mul_lt_zero`, `Complementarity.ncard_connectedComponents_nonneg_le`, `Complementarity.ncard_connectedComponents_pos_le`, `Complementarity.ncard_connectedComponents_nonpos_le`, `Complementarity.ncard_connectedComponents_neg_le`, `Complementarity.ncard_connectedComponents_inter_le`, `Complementarity.nonsingBasicLocus`, `Complementarity.nonsingBasicLocus_def`, `Complementarity.mem_nonsingBasicLocus_iff`, `Complementarity.ncard_connectedComponents_nonsingBasicLocus_le`, `Complementarity.sharpness_nonneg_connectedComponents`, `Complementarity.exists_nonsingBasicLocus_three_components_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves principal-minor sign identities for P- and P_0-matrix pencils, Cramer adjugate characterizations of parametric LCP basic solutions, and sharp connected-component bounds for polynomial sign loci. (33 declarations; Cottle, Pang & Stone 2009)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*


### Principal Pivoting Methods for P-Matrix Linear Complementarity Problems

`PaperLib.Optimization.LinearProgramming.Complementarity.PrincipalPivoting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/Complementarity/PrincipalPivoting.lean) · 26 public theorems · 6 definitions · 584 lines

Active-set basic iterates, Murty's least-index principal pivoting algorithm, finite termination via Fiedler–Pták acyclicity, block exchange repair, and bound-constrained strictly convex quadratic programming reduction.

**Main declarations**

- `PaperLib.Complementarity.basicPrincipalSubmatrix`, `PaperLib.Complementarity.isUnit_basicPrincipalSubmatrix_of_isPMatrix`, `PaperLib.Complementarity.basicComplementZ`, `PaperLib.Complementarity.basicComplementW`, `PaperLib.Complementarity.basicComplementZ_eq_zero_of_notMem`, `PaperLib.Complementarity.basicComplementW_eq_zero_of_mem`, `PaperLib.Complementarity.eq_basicComplementZ_of_spec`.
- `PaperLib.Complementarity.offendingSet`, `PaperLib.Complementarity.isLCPSolution_basicComplement_iff_offendingSet_empty`, `PaperLib.Complementarity.murtyPivotStep`, `PaperLib.Complementarity.blockExchangeStep`, `PaperLib.Complementarity.blockExchangeStep_eq_self_iff`.
- `PaperLib.Complementarity.murtyPivotStep_acyclic_of_isPMatrix`, `PaperLib.Complementarity.exists_le_card_pow_murtyPivotStep_offendingSet_eq_empty`, `PaperLib.Complementarity.exists_isLCPSolution_of_murtyPivotStep`.
- `PaperLib.Complementarity.isLCPSolution_inv_iff_isQPKKT_lowerBound`, `PaperLib.Complementarity.exists_kkt_via_murtyPivotStep_of_posDef_lowerBound`.
- `PaperLib.Complementarity.exists_not_isUnit_basicPrincipalSubmatrix_psd_fin2`, `PaperLib.Complementarity.exists_blockExchangeStep_cycle_fin2`.

**Sources**: [Cottle 1990](https://doi.org/10.1007/bf01582264), *The principal pivoting method revisited*; [Graves 1967](https://doi.org/10.1287/opre.15.3.482), *A Principal Pivoting Simplex Algorithm for Linear and Quadratic Programming*; [Júdice & Pires 1994](https://doi.org/10.1016/0305-0548(94)90106-6), *A block principal pivoting algorithm for large-scale strictly monotone linear complementarity problems*; [Fiedler & Pták 1962](https://doi.org/10.21136/cmj.1962.100526), *On matrices with non-positive off-diagonal elements and positive principal minors*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*


### KKT-to-LCP Equivalence for Nonnegativity-Constrained Convex Quadratic Programs

`PaperLib.Optimization.LinearProgramming.Complementarity.QuadraticProgramKKT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/Complementarity/QuadraticProgramKKT.lean) · 38 public theorems · 4 definitions · 708 lines

For finite index types `ι` and `κ`, this module develops the Karush--Kuhn--Tucker (KKT) equivalence between nonnegativity-constrained convex quadratic (and linear, via `Q = 0`) programs and linear complementarity problems (LCPs) over saddle-point block matrices, under standard Lean axioms:

1. **KKT--LCP saddle-point systems**: the upper-bounded block matrix `PaperLib.Complementarity.kktLCPMatrixLe Q A = Matrix.fromBlocks Q Aᵀ (-A) 0` and vector `PaperLib.Complementarity.kktLCPVecLe c b = Sum.elim c b` for `A *ᵥ x ≤ b` and `0 ≤ x`, together with the lower-bounded counterparts `PaperLib.Complementarity.kktLCPMatrixGe` and `PaperLib.Complementarity.kktLCPVecGe` for `b ≤ A *ᵥ x` and `0 ≤ x`, block-entry evaluation lemmas, sign-conversion bridges, `mulVec` residual identities, and monotonicity/sufficiency for `Q.PosSemidef`.
2. **Exact KKT equivalence, global optimality, and basic solutions (`A *ᵥ x ≤ b`, `0 ≤ x`)**: exact characterization `PaperLib.Complementarity.isLCPSolution_kktLCP_le_iff` of `LCP(kktLCPMatrixLe Q A, kktLCPVecLe c b)` solutions `Sum.elim x y` as primal-dual KKT pairs for `min (1/2) x ⬝ᵥ (Q *ᵥ x) + c ⬝ᵥ x` subject to `A *ᵥ x ≤ b` and `0 ≤ x`; global primal optimality sufficiency when `Q.PosSemidef`, necessity when `Q.IsSymm`, combined equivalence under `Q.PosSemidef`, and existence of a nonsingular complementary basic KKT solution via Frank--Wolfe quadratic attainment and sufficient-matrix basis extension whenever `Q.PosSemidef` and the objective is feasible and bounded below.
3. **Lower-bounded inequality form (`b ≤ A *ᵥ x`, `0 ≤ x`)**: exact KKT equivalence, global optimality sufficiency and necessity, and nonsingular complementary basic solution existence for `LCP(kktLCPMatrixGe Q A, kktLCPVecGe c b)` by reduction to the `≤` system with `(-A, -b)`.

**Main definitions**

- `PaperLib.Complementarity.kktLCPMatrixLe`, `PaperLib.Complementarity.kktLCPVecLe`: saddle-point KKT block matrix and vector for `A *ᵥ x ≤ b`, `0 ≤ x`.
- `PaperLib.Complementarity.kktLCPMatrixGe`, `PaperLib.Complementarity.kktLCPVecGe`: saddle-point KKT block matrix and vector for `b ≤ A *ᵥ x`, `0 ≤ x`.

**Main results**

- `PaperLib.Complementarity.kktLCPMatrixLe_mulVec`, `PaperLib.Complementarity.kktLCPMatrixLe_mulVec_add_kktLCPVecLe`, `PaperLib.Complementarity.kktLCPMatrixGe_mulVec`, `PaperLib.Complementarity.kktLCPMatrixGe_mulVec_add_kktLCPVecGe`, `PaperLib.Complementarity.kktLCPMatrixGe_eq_kktLCPMatrixLe_neg`, `PaperLib.Complementarity.kktLCPVecGe_eq_kktLCPVecLe_neg`, `PaperLib.Complementarity.kktLCPMatrixLe_transpose`, `PaperLib.Complementarity.kktLCPMatrixGe_transpose`, `PaperLib.Complementarity.isMonotoneMatrix_kktLCPMatrixLe`, `PaperLib.Complementarity.isSufficient_kktLCPMatrixLe`, `PaperLib.Complementarity.isMonotoneMatrix_kktLCPMatrixGe`, `PaperLib.Complementarity.isSufficient_kktLCPMatrixGe`.
- `PaperLib.Complementarity.isLCPSolution_kktLCP_le_iff`, `PaperLib.Complementarity.isQPPrimalOpt_nonneg_of_isLCPSolution_kktLCP_le`, `PaperLib.Complementarity.isMinOn_qpObj_nonneg_le_of_isLCPSolution_kktLCP_le`, `PaperLib.Complementarity.exists_isLCPSolution_kktLCP_le_of_isQPPrimalOpt`, `PaperLib.Complementarity.exists_isLCPSolution_kktLCP_le_of_isMinOn_qpObj`, `PaperLib.Complementarity.isQPPrimalOpt_nonneg_iff_exists_isLCPSolution_kktLCP_le`, `PaperLib.Complementarity.exists_nonsingular_basic_kktLCP_le_of_bddBelow`.
- `PaperLib.Complementarity.isLCPSolution_kktLCP_ge_iff`, `PaperLib.Complementarity.isQPPrimalOpt_nonneg_of_isLCPSolution_kktLCP_ge`, `PaperLib.Complementarity.isMinOn_qpObj_nonneg_ge_of_isLCPSolution_kktLCP_ge`, `PaperLib.Complementarity.exists_isLCPSolution_kktLCP_ge_of_isQPPrimalOpt`, `PaperLib.Complementarity.exists_isLCPSolution_kktLCP_ge_of_isMinOn_qpObj`, `PaperLib.Complementarity.isQPPrimalOpt_nonneg_iff_exists_isLCPSolution_kktLCP_ge`, `PaperLib.Complementarity.exists_nonsingular_basic_kktLCP_ge_of_bddBelow`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Single-Constraint Covering Linear Programs and Standard-Form Duality

`PaperLib.Optimization.LinearProgramming.CoveringLP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/CoveringLP.lean) · 29 public theorems · 7 definitions · 488 lines

This module develops the theory of single-constraint covering linear programs \[ \min \Bigl\{ \sum_{r \in \iota} C_r x_r : x \ge 0,\; \sum_{r \in \iota} B_r x_r \ge 1 \Bigr\} \] over ordered commutative rings and linearly ordered fields, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Covering objective, feasibility, and optimality**: linear objective `unitFlowCost`, feasibility predicate `IsUnitFlowCoveringFeasible`, and optimality predicate `IsUnitFlowCoveringOptimal` over partially ordered commutative semirings.
2. **Standard-form slack reformulation and weak duality**: embedding into `LinearProgramming` via the `1 × Option ι` slack constraint matrix `unitFlowMatrix`, augmented cost `unitFlowCostAug`, and augmented primal vector `unitFlowPrimalAug`, proving exact primal/dual feasibility characterizations and `unitFlowCovering_weak_duality` directly from `LinearProgramming.weak_duality`.
3. **Ratio optimal value and single-coordinate optimality**: over any linearly ordered field `F` (covering both `ℚ` and `ℝ`), `unitFlowCoveringOptVal C B` equals the infimal active cost-to-coefficient ratio $\inf \{C_r / B_r : 0 < B_r\}$ in `WithTop F` (taking `⊤` when `∀ r, B r ≤ 0`). Feasibility holds if and only if `∃ r, 0 < B r` (with no nonnegativity assumption on `B`). Whenever `∀ r, 0 ≤ C r`, `unitFlowCoveringOptVal C B` coincides with the covering LP optimal value and is attained by a single-coordinate vector `Pi.single r₀ (1 / B r₀)`. By contrast, negative costs (`C r < 0`) on coordinates with `B r ≤ 0` can make the covering LP unbounded below even while `unitFlowCoveringOptVal C B` is finite.

**Main definitions**

- `PaperLib.Optimization.unitFlowCost`: linear objective `∑ r, C r * x r`.
- `PaperLib.Optimization.IsUnitFlowCoveringFeasible`: feasibility predicate `(∀ r, 0 ≤ x r)` and `1 ≤ ∑ r, B r * x r`.
- `PaperLib.Optimization.IsUnitFlowCoveringOptimal`: optimality predicate minimizing `unitFlowCost C` over covering-feasible vectors.
- `PaperLib.Optimization.unitFlowMatrix`: standard-form `Unit × Option ι` constraint matrix with slack coefficient `-1` at `none` and `B r` at `some r`.
- `PaperLib.Optimization.unitFlowCostAug`: augmented cost vector `0` at `none` and `C r` at `some r`.
- `PaperLib.Optimization.unitFlowPrimalAug`: augmented primal vector `(∑ r, B r * x r) - 1` at `none` and `x r` at `some r`.
- `PaperLib.Optimization.unitFlowCoveringOptVal`: infimal active cost-to-coefficient ratio `inf { C r / B r | 0 < B r }` in `WithTop F` (and `⊤` when `∀ r, B r ≤ 0`).

**Main results**

- `PaperLib.Optimization.isDualFeasible_unitFlowMatrix_iff`, `PaperLib.Optimization.unitFlowCostAug_dotProduct_unitFlowPrimalAug`, `PaperLib.Optimization.isUnitFlowCoveringFeasible_iff_isPrimalFeasible`, `PaperLib.Optimization.isUnitFlowCoveringFeasible_comp_some_of_isPrimalFeasible`, `PaperLib.Optimization.unitFlowCovering_weak_duality`: standard-form slack equivalence and weak duality.
- `PaperLib.Optimization.unitFlowCoveringOptVal_eq_top_iff`, `PaperLib.Optimization.unitFlowCoveringOptVal_le_coe_of_pos`, `PaperLib.Optimization.le_unitFlowCoveringOptVal_iff`: order characterization of `unitFlowCoveringOptVal`.
- `PaperLib.Optimization.isUnitFlowCoveringFeasible_single`, `PaperLib.Optimization.exists_isUnitFlowCoveringFeasible_iff`: exact covering feasibility criterion without sign assumptions on `B`.
- `PaperLib.Optimization.le_unitFlowCost_of_isUnitFlowCoveringFeasible`, `PaperLib.Optimization.isUnitFlowCoveringOptimal_single`, `PaperLib.Optimization.exists_single_isUnitFlowCoveringOptimal`, `PaperLib.Optimization.unitFlowCoveringOptVal_le_coe_unitFlowCost`, `PaperLib.Optimization.IsUnitFlowCoveringOptimal.coe_unitFlowCost_eq_unitFlowCoveringOptVal`: dual ratio lower bound, single-coordinate optimality, attainment, and value coincidence under nonnegative costs `0 ≤ C`.

**Literature-linked results**

- *theorem, close match* — Proves standard-form slack equivalence, weak LP duality, exact feasibility criteria without nonnegativity on covering coefficients, and single-coordinate optimality and optimal-value attainment under nonnegative costs. (29 declarations; Schrijver 2003; Bachem & Kern 1992; Dantzig 1963; Korte & Vygen 2012)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Bachem & Kern 1992](https://doi.org/10.1007/978-3-642-58152-6), *Linear Programming Duality*; [Dantzig 1963](https://doi.org/10.7249/r366), *Linear Programming and Extensions*; [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*


### Polyhedral Sensitivity, Extreme-Point Cramer Formulae, and Cut Polynomials

`PaperLib.Optimization.LinearProgramming.CramerExtreme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/CramerExtreme.lean) · 63 public theorems · 17 definitions · 1,185 lines

This module develops extreme-point foundations, representation-independent lexicographic LP tie breaking, and multivariate Cramer sensitivity polynomials for bounded real polyhedral linear programs under finite linear cut families `cuts : Fin K → (Fin n → ℝ) × ℝ`:

- Characterization of nonempty bounded half-space polyhedra `A.halfspacePolyhedron b`: trivial kernel of `A`, spanning of `Fin n → ℝ` by the rows of `A`, the minimal constraint count `1 ≤ n → n + 1 ≤ m` (`halfspacePolyhedron_nonempty_bounded_span`, `halfspacePolyhedron_nonempty_bounded_card_rows`), and sharpness `fin_two_two_rows_unbounded`.
- Cramer representation and cardinality bound `≤ m ^ n` for extreme points of any real half-space polyhedron via invertible `n × n` row submatrices (`exists_emb_cramer_of_mem_extremePoints_halfspacePolyhedron`, `ncard_extremePoints_halfspacePolyhedron_le`), building on upstream `Matrix.finite_extremePoints_halfspacePolyhedron` and `Matrix.convexHull_extremePoints_halfspacePolyhedron`.
- Representation-independent lexicographic LP tie-breaking selector `polytopeLexOpt` with key `polytopeLexKey c x = toLex (c ⬝ᵥ x, toLex x)`, achieving maximum objective and lexicographic key across the entire polytope.
- Explicit coordinate packing `packCutsEquiv` / `packCuts` / `unpackCuts` and multivariate polynomials (`augDetPoly`, `augCramerPoly`, `edgeFeasPoly`, `objDiffPoly`, `coordDiffPoly`, `cutSepPoly`, `optObjDiffPoly`, `optCoordDiffPoly`) with exact evaluation and `totalDegree` bounds.

**Main declarations**

- `Optimization.halfspacePolyhedron_nonempty_bounded_span`, `Optimization.halfspacePolyhedron_nonempty_bounded_card_rows`, `Optimization.fin_two_two_rows_unbounded`, `Optimization.exists_emb_cramer_of_mem_extremePoints_halfspacePolyhedron`, `Optimization.ncard_extremePoints_halfspacePolyhedron_le`: boundedness, row-count sharpness, and extreme-point Cramer representations for real half-space polyhedra.
- `Optimization.polytopeLexKey`, `Optimization.polytopeLexOpt`, `Optimization.polytopeLexOpt_mem_extremePoints`, `Optimization.polytopeLexOpt_isMaxOn_objective`, `Optimization.polytopeLexOpt_isMaxOn_lex`, `Optimization.polytopeLexOpt_eq_of_eq`: representation-independent lexicographic optimal vertex selector.
- `Optimization.packCutsEquiv`, `Optimization.packCuts`, `Optimization.unpackCuts`, `Optimization.augMatrix`, `Optimization.augRhs`, `Optimization.augDetPoly`, `Optimization.augCramerPoly`, `Optimization.edgeFeasPoly`, `Optimization.objDiffPoly`, `Optimization.coordDiffPoly`, `Optimization.cutSepPoly`, `Optimization.optObjDiffPoly`, `Optimization.optCoordDiffPoly`: stacked Cramer polynomial API.

**Literature-linked results**

- *theorem, close match* — Proves full-rank and row-count criteria for nonempty bounded half-space polyhedra, uniqueness and extreme-point attainment of lexicographic LP optima, and total-degree bounds for cut-augmented Cramer polynomials. (63 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Gal 1994](https://doi.org/10.1515/9783110871203), *Postoptimal Analyses, Parametric Programming, and Related Topics*


### Non-Strict Finite-Subset Lexicographic Order and the Criss-Cross Pivot Rule

`PaperLib.Optimization.LinearProgramming.CrissCross` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/CrissCross.lean) · 18 public theorems · 3 definitions · 448 lines

This module develops two general combinatorial and linear-programming components for pivot-based optimization and reverse search:

1. **Non-strict lexicographic order and sorted-list / minimum API on finite subsets (`Finset.lexLe`, `Finset.lexLt_iff_exists_forall_lt`, `Finset.lexLt_iff_sorted_list_lex`, `Finset.existsUnique_lexMin_of_nonempty`)**: building on `Finset.lexLt` from `PaperLib.Combinatorics.SetFamily.LexInitialSegment`, establishes the set-difference bound characterization `Finset.lexLt_iff_exists_forall_lt`, the reflexive closure `Finset.lexLe` with its total-order laws, equivalence of `Finset.lexLt` with `List.Lex (· < ·)` on sorted lists of equal-cardinality finite sets, and existence and uniqueness of the `Finset.lexLe`-minimum element in any nonempty finite family.
2. **The classical Terlaky–Wang Criss-Cross pivot-selection rule (`LinearProgramming.ccInfeasibleSet`, `LinearProgramming.crissCrossSelect`)**: deterministic minimum-index primal/dual pivot selection on `LinearProgramming.ObjectiveDictionary`, its exact primal/dual selection characterization, pivotability of selected pairs, termination at optimal dictionaries, and concrete `Fin 3` primal and dual selection witnesses over `ℚ`.

**Main declarations**

- `Finset.lexLt_iff_exists_forall_lt`, `Finset.lexLe`, `Finset.lexLe_def`, `Finset.lexLe_iff`, `Finset.lexLe_refl`, `Finset.lexLe_antisymm`, `Finset.lexLe_trans`, `Finset.lexLe_total`, `Finset.lexLt_iff_sorted_list_lex`, `Finset.existsUnique_lexMin_of_nonempty`: set-difference bound and sorted-list characterizations of `Finset.lexLt`, reflexive closure `Finset.lexLe`, and unique minimum existence.
- `LinearProgramming.ccInfeasibleSet`, `LinearProgramming.mem_ccInfeasibleSet`, `LinearProgramming.ccInfeasibleSet_eq_empty_iff`: infeasible variable index set and optimality characterization.
- `LinearProgramming.crissCrossSelect`, `LinearProgramming.crissCrossSelect_eq_some_iff`, `LinearProgramming.isPivotable_of_crissCrossSelect_eq_some`, `LinearProgramming.crissCrossSelect_eq_none_of_isOptimalDict`, `LinearProgramming.exists_crissCrossSelect_primal_fin3`, `LinearProgramming.exists_crissCrossSelect_dual_fin3`: the Criss-Cross selection rule, its selection equivalence, and concrete `Fin 3` rational witnesses.

**Literature-linked results**

- *theorem, close match* — Proves total-order and unique-minimum properties of finite-subset lexicographic order and shows that the criss-cross rule selects a valid pivot whenever a dictionary is non-optimal and returns none at optimality. (18 declarations; Terlaky 1985)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Terlaky 1985](https://doi.org/10.1080/02331938508843067), *A convergent criss-cross method*


### Dantzig–Wolfe Convex-Combination Master Programs and Delayed Column Generation

`PaperLib.Optimization.LinearProgramming.DantzigWolfe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/DantzigWolfe.lean) · 65 public theorems · 15 definitions · 975 lines

Foundational theory for Dantzig–Wolfe convex-combination master linear programs, pricing reduced costs, weak and unconditional strong duality, restricted master column generation, Lagrangian pricing upper bounds, finite termination, and exact decomposition of separable multi-agent pricing subproblems inside `namespace LinearProgramming`:

1. **Convex-combination master problem**: simplex weights (`IsSimplexWeight`), master objective (`masterObj`), aggregated linking-constraint usage (`masterUsage`), master primal feasibility and optimality (`IsDWMasterFeasible`, `IsDWMasterOptimal`), convexity of the feasible set, and exact identification of binary simplex weights with single-column selection (`Pi.single`).
2. **Dantzig–Wolfe dual, reduced cost, and duality**: dual objective (`dwDualObj`), maximization reduced cost (`dwReducedCost`), dual feasibility and optimality (`IsDWDualFeasible`, `IsDWDualOptimal`), exact duality-gap identity (`dwDualObj_sub_masterObj_eq`), weak duality (`dw_weak_duality`), complementary slackness (`dw_complementary_slackness_iff`), automatic dual feasibility on nonempty finite column pools (`exists_isDWDualFeasible_of_nonempty`), and unconditional strong duality over any linearly ordered field `K` via slack-variable reduction to `LinearProgramming.StrongDuality`.
3. **Restricted master problem and delayed column generation**: restricted feasibility and optimality on a column subset `S : Finset Q` (`IsDWRestrictedFeasible`, `IsDWRestrictedOptimal`), monotonicity under column insertion, pricing optimality certification (`isDWMasterOptimal_of_restricted_pricing`), Lagrangian upper bound from maximal reduced cost (`dw_lagrangian_upper_bound`), and strict pool-size growth / finite-iteration bound whenever a positive-reduced-cost column is priced out.
4. **Separable multi-agent pricing decomposition**: exact reduction of the global pricing objective and reduced cost over a product of local agent plan spaces to independent per-agent subproblems.
5. **Nontrivial `Fin 2` / `Fin 3` witnesses**: positive and negative witnesses for master feasibility, dual feasibility, pricing termination, and strict improvement via column generation.

**Main declarations**

- `LinearProgramming.IsSimplexWeight`, `LinearProgramming.masterObj`, `LinearProgramming.masterUsage`, `LinearProgramming.IsDWMasterFeasible`, `LinearProgramming.IsDWMasterOptimal`, `LinearProgramming.existsUnique_eq_single_of_binary`, `LinearProgramming.le_masterObj_of_isDWMasterOptimal_of_single`.
- `LinearProgramming.dwDualObj`, `LinearProgramming.dwReducedCost`, `LinearProgramming.IsDWDualFeasible`, `LinearProgramming.IsDWDualOptimal`, `LinearProgramming.dwDualObj_sub_masterObj_eq`, `LinearProgramming.dw_weak_duality`, `LinearProgramming.dw_complementary_slackness_iff`, `LinearProgramming.isDWMasterOptimal_of_complementary_slackness`, `LinearProgramming.isDWDualOptimal_of_complementary_slackness`, `LinearProgramming.exists_isDWDualFeasible_of_nonempty`, `LinearProgramming.exists_isDWDualOptimal_of_isDWMasterOptimal`, `LinearProgramming.exists_isDWMasterOptimal_and_isDWDualOptimal_of_feasible`, `LinearProgramming.isDWMasterOptimal_iff_exists_isDWDualFeasible_eq`.
- `LinearProgramming.IsDWRestrictedFeasible`, `LinearProgramming.IsDWRestrictedOptimal`, `LinearProgramming.IsDWRestrictedFeasible.mono`, `LinearProgramming.isDWMasterOptimal_of_restricted_pricing`, `LinearProgramming.isDWDualOptimal_of_restricted_pricing`, `LinearProgramming.dw_lagrangian_upper_bound`, `LinearProgramming.not_mem_of_pos_dwReducedCost`, `LinearProgramming.card_insert_of_pos_dwReducedCost`, `LinearProgramming.columnGeneration_steps_le_card_sub`.
- `LinearProgramming.dwSeparableSubproblemObj`, `LinearProgramming.dwReducedCost_separable_eq`, `LinearProgramming.forall_dwReducedCost_le_of_local_max`, `LinearProgramming.exists_separable_pricing_maximizer`.
- `LinearProgramming.exists_isDWMasterOptimal_and_columnGeneration_witness_fin3`.

**Literature-linked results**

- *theorem, close match* — Proves weak and unconditional strong duality for Dantzig-Wolfe master programs, Lagrangian pricing upper bounds, finite column-generation termination bounds, and exact decomposition of separable pricing subproblems. (65 declarations; Dantzig & Wolfe 1960)

**Sources**: [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Dantzig 1963](https://doi.org/10.7249/r366), *Linear Programming and Extensions*; [Dantzig & Wolfe 1960](https://doi.org/10.1287/opre.8.1.101), *Decomposition Principle for Linear Programs*


### Basic Feasible Solutions, Polyhedral Extreme Points, and Carathéodory Purification

`PaperLib.Optimization.LinearProgramming.DantzigWolfe.BasicFeasible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/DantzigWolfe/BasicFeasible.lean) · 79 public theorems · 7 definitions · 1,384 lines

This module develops the algebraic and polyhedral theory of basic feasible solutions and basic optimal solutions for linear programs over linearly ordered fields `K`, forming the geometric backbone of simplex bases and Dantzig–Wolfe column generation:

1. **Positive-coordinate support (`posCoords`) and unit simplex**: finite support `{j | 0 < x j}` of strictly positive entries, vanishing criteria and positive/convex-combination support union on the nonnegative orthant, unit-simplex coordinate bounds and nonemptiness, bidirectional singleton-support and extreme-point characterizations on the unit simplex, and block cardinality additivity under `Sum.elim`.
2. **Basic feasible and basic optimal solutions (`IsBasicFeasible`, `IsBasicOptimal`)**: column linear independence over `{j // 0 < x j}`, nullspace characterization (`A *ᵥ w = 0` on the positive support implies `w = 0`), and basic optimality.
3. **Polyhedral extreme-point equivalence, rank sparsity, and binomial bounds**: equivalence between `IsBasicFeasible A b x`, membership in `Set.extremePoints K {x | IsPrimalFeasible A b x}`, and midpoint extremality; rank and dimension sparsity `(posCoords x).card ≤ A.rank ≤ min (Fintype.card m) (Fintype.card n)`; injectivity of `posCoords` on basic feasible solutions; and finiteness with explicit binomial sum and `2 ^ Fintype.card n` cardinality bounds.
4. **Carathéodory purification and the fundamental theorem of LP**: single-step nullspace support reduction (`exists_purification_step_of_not_isBasicFeasible`), strong-induction purification under support-restricted or global objective lower bounds (`exists_isBasicFeasible_subset_of_bddBelow_on_posCoords`, `exists_isBasicFeasible_subset_of_bddBelow`), basic feasibility from primal feasibility (`exists_isBasicFeasible_of_isPrimalFeasible`), purification of primal optimal solutions (`exists_isBasicOptimal_of_isPrimalOptimal`), and attainment of a basic optimal solution under boundedness below (`exists_isBasicOptimal_of_bddBelow`).
5. **Mixed equality/inequality slack bijection, tight-row sparsity, and LP attainment**: mixed primal feasibility (`IsMixedPrimalFeasible`), standard-form surplus matrix (`mixedSlackMatrix`), extreme-point equivalence (`mem_extremePoints_mixedFeasible_iff`), joint primal-plus-surplus and tight-inequality row sparsity (`card_posCoords_add_slack_le_of_mem_extremePoints_mixedFeasible`, `card_posCoords_le_of_mem_extremePoints_mixedFeasible`, `card_posCoords_le_add_tight_of_mem_extremePoints_mixedFeasible`), finiteness, and attainment of an extreme-point minimizer (`exists_mem_extremePoints_mixedFeasible_isMinOn_of_bddBelow`).
6. **Nontrivial `Fin 2` / `Fin 3` benchmarks**: separation between primal feasibility and basic feasibility on the unit simplex, and sharpness witnesses attaining `(posCoords x).card = 2`.

**Main declarations**

- `PaperLib.LinearProgramming.posCoords`, `PaperLib.LinearProgramming.posCoords_eq_empty_iff_of_nonneg`, `PaperLib.LinearProgramming.posCoords_smul_add_smul`, `PaperLib.LinearProgramming.posCoords_one_sub_smul_add_smul`, `PaperLib.LinearProgramming.posCoords_nonempty_of_sum_pos`, `PaperLib.LinearProgramming.posCoords_nonempty_of_sum_eq_one`, `PaperLib.LinearProgramming.le_one_of_nonneg_of_sum_eq_one`, `PaperLib.LinearProgramming.eq_one_of_card_posCoords_eq_one`, `PaperLib.LinearProgramming.sum_smul_eq_of_card_posCoords_eq_one`, `PaperLib.LinearProgramming.posCoords_single_one`, `PaperLib.LinearProgramming.card_posCoords_eq_one_iff_existsUnique_eq_one`, `PaperLib.LinearProgramming.card_posCoords_eq_one_iff_existsUnique_single`, `PaperLib.LinearProgramming.mem_extremePoints_unitSimplex_iff`, `PaperLib.LinearProgramming.extremePoints_unitSimplex_eq_range_single`, `PaperLib.LinearProgramming.card_posCoords_sumElim`.
- `PaperLib.LinearProgramming.IsBasicFeasible`, `PaperLib.LinearProgramming.isBasicFeasible_iff_ker_zero`, `PaperLib.LinearProgramming.IsBasicOptimal`.
- `PaperLib.LinearProgramming.isBasicFeasible_iff_mem_extremePoints`, `PaperLib.LinearProgramming.isBasicFeasible_iff_midpoint_extreme`, `PaperLib.LinearProgramming.IsBasicFeasible.card_posCoords_le_rank`, `PaperLib.LinearProgramming.rank_le_min_card`, `PaperLib.LinearProgramming.IsBasicFeasible.card_posCoords_le_min`, `PaperLib.LinearProgramming.IsBasicFeasible.card_posCoords_le`, `PaperLib.LinearProgramming.card_posCoords_le_of_mem_extremePoints`, `PaperLib.LinearProgramming.injOn_posCoords_setOf_isBasicFeasible`, `PaperLib.LinearProgramming.finite_setOf_isBasicFeasible`, `PaperLib.LinearProgramming.ncard_setOf_isBasicFeasible_le`, `PaperLib.LinearProgramming.ncard_setOf_isBasicFeasible_le_two_pow`, `PaperLib.LinearProgramming.finite_extremePoints_setOf_isPrimalFeasible`, `PaperLib.LinearProgramming.ncard_extremePoints_setOf_isPrimalFeasible_le`, `PaperLib.LinearProgramming.ncard_extremePoints_setOf_isPrimalFeasible_le_two_pow`.
- `PaperLib.LinearProgramming.exists_purification_step_of_not_isBasicFeasible`, `PaperLib.LinearProgramming.exists_isBasicFeasible_subset_of_bddBelow_on_posCoords`, `PaperLib.LinearProgramming.exists_isBasicFeasible_subset_of_bddBelow`, `PaperLib.LinearProgramming.exists_isBasicFeasible_of_isPrimalFeasible`, `PaperLib.LinearProgramming.exists_isBasicOptimal_of_isPrimalOptimal`, `PaperLib.LinearProgramming.exists_isBasicOptimal_of_bddBelow`.
- `PaperLib.LinearProgramming.IsMixedPrimalFeasible`, `PaperLib.LinearProgramming.mixedSlackMatrix`, `PaperLib.LinearProgramming.isPrimalFeasible_mixedSlackMatrix_iff`, `PaperLib.LinearProgramming.mem_extremePoints_mixedFeasible_iff`, `PaperLib.LinearProgramming.card_posCoords_add_slack_le_of_mem_extremePoints_mixedFeasible`, `PaperLib.LinearProgramming.card_posCoords_le_of_mem_extremePoints_mixedFeasible`, `PaperLib.LinearProgramming.card_posCoords_le_add_tight_of_mem_extremePoints_mixedFeasible`, `PaperLib.LinearProgramming.finite_extremePoints_mixedFeasible`, `PaperLib.LinearProgramming.exists_mem_extremePoints_mixedFeasible_isMinOn_of_bddBelow`.

**Sources**: [Bertsimas & Tsitsiklis 2023](https://doi.org/10.1142/13457), *Introduction to Linear Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Dantzig & Wolfe 1960](https://doi.org/10.1287/opre.8.1.101), *Decomposition Principle for Linear Programs*; [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*


### Dantzig–Wolfe Master Reformulation, Column Generation, and Basic Sparsity

`PaperLib.Optimization.LinearProgramming.DantzigWolfe.ColumnGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/DantzigWolfe/ColumnGeneration.lean) · 121 public theorems · 32 definitions · 1,378 lines

Optimization infrastructure for block-separable programs, convexified Master Problem (MP) and Restricted Master Problem (RMP) reformulations, reduced-cost pricing subproblems, Lagrangian dual lower bounds, exact column-generation optimality certificates, Bertsekas–Shapley–Folkman basic-solution sparsity, and block-independent binary fractionality bounds over `ℝ`.

**Main declarations**

- **Block-separable, Master, and RMP formulations**: `PaperLib.LinearProgramming.dwObj`, `PaperLib.LinearProgramming.IsDWOrigFeasible`, `PaperLib.LinearProgramming.IsDWHullMasterFeasible`, `PaperLib.LinearProgramming.IsDWOrigOptimal`, `PaperLib.LinearProgramming.IsDWHullMasterOptimal`, `PaperLib.LinearProgramming.IsDWIneqOrigFeasible`, `PaperLib.LinearProgramming.IsDWIneqMasterFeasible`, `PaperLib.LinearProgramming.IsDWIneqOrigOptimal`, `PaperLib.LinearProgramming.IsDWIneqMasterOptimal`, `PaperLib.LinearProgramming.dwAggregate`, `PaperLib.LinearProgramming.dwRMPObj`, `PaperLib.LinearProgramming.IsDWRMPFeasible`, `PaperLib.LinearProgramming.IsDWIneqRMPFeasible`, `PaperLib.LinearProgramming.dwRMPMatrix`, `PaperLib.LinearProgramming.dwRMPRhs`, `PaperLib.LinearProgramming.dwRMPCost`, `PaperLib.LinearProgramming.dwUncurry`, `PaperLib.LinearProgramming.dwCurry`, `PaperLib.LinearProgramming.IsDWRMPBasicFeasible`, `PaperLib.LinearProgramming.IsDWRMPOptimal`, `PaperLib.LinearProgramming.IsDWRMPDualOptimal`, `PaperLib.LinearProgramming.dwRMPConvMatrix`, `PaperLib.LinearProgramming.dwRMPLinkMatrix`, `PaperLib.LinearProgramming.IsDWIneqRMPOptimal`, `PaperLib.LinearProgramming.IsDWIneqRMPDualOptimal`.
- **Pricing, Lagrangian dual, and column generation**: `PaperLib.LinearProgramming.dwReducedCostVec`, `PaperLib.LinearProgramming.dwPricingVal`, `PaperLib.LinearProgramming.dwLagrangianDual`, `PaperLib.LinearProgramming.concaveOn_dwPricingVal`, `PaperLib.LinearProgramming.concaveOn_dwLagrangianDual`, `PaperLib.LinearProgramming.dwLagrangianDual_le_dwObj_of_isDWHullMasterFeasible`, `PaperLib.LinearProgramming.dwLagrangianDual_le_dwObj_of_isDWIneqMasterFeasible`, `PaperLib.LinearProgramming.sInf_dwReducedCostVec_convexHull`, `PaperLib.LinearProgramming.exists_isDWRMPBasicOptimal_and_isDWRMPDualOptimal`, `PaperLib.LinearProgramming.dwPricingVal_le_of_zero_duality_gap`, `PaperLib.LinearProgramming.isDWHullMasterOptimal_dwAggregate_of_pricing_ge`, `PaperLib.LinearProgramming.exists_neg_reducedCost_of_not_masterOptimal`.
- **Bertsekas–Shapley–Folkman sparsity & binary fractionality**: `PaperLib.LinearProgramming.dwActiveCols`, `PaperLib.LinearProgramming.dwMultiColBlocks`, `PaperLib.LinearProgramming.dwSingleColBlocks`, `PaperLib.LinearProgramming.card_dwMultiColBlocks_le_of_sum_le`, `PaperLib.LinearProgramming.existsUnique_eq_one_of_mem_dwSingleColBlocks`, `PaperLib.LinearProgramming.dw_rmp_basic_sparsity_of_isDWRMPBasicFeasible`, `PaperLib.LinearProgramming.dw_rmp_basic_sparsity_of_mem_extremePoints_ineqRMP`, `PaperLib.LinearProgramming.dwAggregateBin`, `PaperLib.LinearProgramming.card_fractionalCoords_dwAggregateBin_le`, `PaperLib.LinearProgramming.card_fractionalCoords_dwAggregateBin_le_of_isDWRMPBasicFeasible`, `PaperLib.LinearProgramming.card_fractionalCoords_dwAggregateBin_le_of_mem_extremePoints_ineqRMP`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Dantzig & Wolfe 1960](https://doi.org/10.1287/opre.8.1.101), *Decomposition Principle for Linear Programs*; [Barnhart, Johnson, Nemhauser et al. 1998](https://doi.org/10.1287/opre.46.3.316), *Branch-and-Price: Column Generation for Solving Huge Integer Programs*; [Lübbecke & Desrosiers 2005](https://doi.org/10.1287/opre.1050.0234), *Selected Topics in Column Generation*; [Vanderbeck 2000](https://doi.org/10.1287/opre.48.1.111.12453), *On Dantzig-Wolfe Decomposition in Integer Programming and ways to Perform Branching in a Branch-and-Price Algorithm*


### Extreme-Point Convex Hulls of Polyhedra and Mixed-Binary Sets

`PaperLib.Optimization.LinearProgramming.DantzigWolfe.ExtremeHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/DantzigWolfe/ExtremeHull.lean) · 38 public theorems · 2 definitions · 917 lines

This module develops the real polyhedral and mixed-binary convexification foundations for Dantzig–Wolfe master reformulations and column generation:

1. **Finite-support convex-combination representations**: exact barycentric coordinate characterizations `mem_convexHull_finset_iff`, `mem_convexHull_of_finite_iff`, and `mem_convexHull_toFinset_iff` over `S : Finset E` and finite sets `T : Set E` in any real vector space `E`.
2. **Bounded real half-space polyhedra (`Matrix.halfspacePolyhedron`)**: closedness, compactness under boundedness, nonemptiness and `2 ^ Fintype.card m` cardinality bound for extreme points, the Minkowski–Carathéodory identity `convexHull ℝ (Set.extremePoints ℝ (A.halfspacePolyhedron b)) = A.halfspacePolyhedron b`, and linear objective attainment at an extreme point.
3. **Mixed-binary polyhedral sets (`mixedBinaryPolyhedron`, `mixedBinarySlice`)**: slice identification with `Matrix.halfspacePolyhedron`, closedness and compactness of `mixedBinaryPolyhedron D d` and `convexHull ℝ (mixedBinaryPolyhedron D d)` under boundedness, the exposed-face binary slice theorem showing every binary-coordinate fiber of `convexHull ℝ (mixedBinaryPolyhedron D d)` coincides with `mixedBinarySlice D d z ×ˢ {z}` and is an exposed (hence extreme) face, exact slice-wise decomposition and finiteness of extreme points, coincidence `Set.extremePoints ℝ (convexHull ℝ X) = Set.extremePoints ℝ X`, the convex-hull identity `convexHull ℝ (Set.extremePoints ℝ X) = convexHull ℝ X`, and simultaneous linear objective attainment on `X` and `convexHull ℝ X` at an extreme point of `X`.
4. **Concrete benchmarks and hypothesis-sharpness witnesses**: a nontrivial two-dimensional `mixedBinaryPolyhedron` exhibiting a strict convexification gap `X ⊂ convexHull ℝ X` and a non-extreme slice point, a ternary-integer counterexample `{0, 1, 2}` showing binarity `{0, 1}^m` is essential for slice-point extremality and exposed fibers, and an unbounded half-line counterexample showing boundedness is essential for `convexHull` recovery from extreme points.

**Main declarations**

- **Finite-support convex combinations**: `PaperLib.LinearProgramming.mem_convexHull_finset_iff`, `PaperLib.LinearProgramming.mem_convexHull_of_finite_iff`, `PaperLib.LinearProgramming.mem_convexHull_toFinset_iff`.
- **Bounded real half-space polyhedra**: `PaperLib.LinearProgramming.isClosed_halfspacePolyhedron`, `PaperLib.LinearProgramming.isCompact_halfspacePolyhedron_of_isBounded`, `PaperLib.LinearProgramming.extremePoints_halfspacePolyhedron_nonempty`, `PaperLib.LinearProgramming.ncard_extremePoints_halfspacePolyhedron_le`, `PaperLib.LinearProgramming.convexHull_extremePoints_halfspacePolyhedron`, `PaperLib.LinearProgramming.exists_mem_extremePoints_isMinOn_halfspacePolyhedron`.
- **Mixed-binary polyhedral sets & exposed slices**: `PaperLib.LinearProgramming.mixedBinaryPolyhedron`, `PaperLib.LinearProgramming.mixedBinaryPolyhedron_def`, `PaperLib.LinearProgramming.mem_mixedBinaryPolyhedron_iff`, `PaperLib.LinearProgramming.mixedBinarySlice`, `PaperLib.LinearProgramming.mixedBinarySlice_def`, `PaperLib.LinearProgramming.mem_mixedBinarySlice_iff`, `PaperLib.LinearProgramming.mulVec_sumElim_eq`, `PaperLib.LinearProgramming.mixedBinarySlice_eq_halfspacePolyhedron`, `PaperLib.LinearProgramming.convex_mixedBinarySlice`, `PaperLib.LinearProgramming.isClosed_mixedBinarySlice`, `PaperLib.LinearProgramming.mixedBinaryPolyhedron_eq_biUnion`, `PaperLib.LinearProgramming.isBounded_mixedBinarySlice_of_isBounded`, `PaperLib.LinearProgramming.isCompact_mixedBinarySlice_of_isBounded`, `PaperLib.LinearProgramming.isClosed_mixedBinaryPolyhedron`, `PaperLib.LinearProgramming.isCompact_mixedBinaryPolyhedron_of_isBounded`, `PaperLib.LinearProgramming.isCompact_convexHull_mixedBinaryPolyhedron_of_isBounded`, `PaperLib.LinearProgramming.isUnitIntervalVec_snd_of_mem_convexHull_mixedBinaryPolyhedron`, `PaperLib.LinearProgramming.mem_mixedBinaryPolyhedron_of_mem_convexHull_of_isBinaryVec`, `PaperLib.LinearProgramming.convexHull_mixedBinaryPolyhedron_inter_snd_eq`, `PaperLib.LinearProgramming.isExposed_convexHull_mixedBinaryPolyhedron_slice`, `PaperLib.LinearProgramming.isExtreme_convexHull_mixedBinaryPolyhedron_slice`.
- **Mixed-binary extreme-hull theorem & LP attainment**: `PaperLib.LinearProgramming.extremePoints_mixedBinaryPolyhedron_eq_biUnion`, `PaperLib.LinearProgramming.extremePoints_convexHull_mixedBinaryPolyhedron_eq`, `PaperLib.LinearProgramming.finite_extremePoints_mixedBinaryPolyhedron`, `PaperLib.LinearProgramming.finite_extremePoints_convexHull_mixedBinaryPolyhedron`, `PaperLib.LinearProgramming.convexHull_extremePoints_mixedBinaryPolyhedron`, `PaperLib.LinearProgramming.convexHull_extremePoints_convexHull_mixedBinaryPolyhedron`, `PaperLib.LinearProgramming.exists_mem_extremePoints_isMinOn_mixedBinaryPolyhedron`.
- **Concrete benchmarks & sharpness witnesses**: `PaperLib.LinearProgramming.exists_nontrivial_mixedBinaryPolyhedron_gap`, `PaperLib.LinearProgramming.exists_ternary_int_slice_not_extreme`, `PaperLib.LinearProgramming.exists_unbounded_halfspacePolyhedron_convexHull_ne`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Dantzig & Wolfe 1960](https://doi.org/10.1287/opre.8.1.101), *Decomposition Principle for Linear Programs*; [Vanderbeck 2000](https://doi.org/10.1287/opre.48.1.111.12453), *On Dantzig-Wolfe Decomposition in Integer Programming and ways to Perform Branching in a Branch-and-Price Algorithm*; [Balas, Ceria & Cornuéjols 1993](https://doi.org/10.1007/bf01581273), *A lift-and-project cutting plane algorithm for mixed 0–1 programs*


### Polynomial-Time Certificates for Exact Rational Linear Programming

`PaperLib.Optimization.LinearProgramming.EllipsoidComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/EllipsoidComplexity.lean) · 5 public theorems · 7 definitions · 786 lines

This module proves unconditional multi-tape Turing machine polynomial-time computability (`Turing.MultiTapeTM.ComputableInPolyTime`) for the exact rational linear programming decision, feasible-point, and optimization algorithms in `PaperLib.Optimization.LinearProgramming.EllipsoidLP`:

- `lpFeasible` (Khachiyan's ellipsoid feasibility test) is computable in polynomial time, yielding `Cslib.Complexity.LPFeasibility ∈ Cslib.Complexity.P LPFeasibility.encSystem`.
- `lpSolveFeasible` (iterative tightening + Bareiss–Jordan linear solving via `Cslib.LinearAlgebra.ratSolve`) is computable in polynomial time.
- `lpMinimize` (exact rational LP optimization via the strong-duality primal–dual system) is computable in polynomial time.

**Main results**

- `PaperLib.Optimization.EllipsoidLP.computableInPolyTime_lpFeasible`: polynomial-time certificate for `lpFeasible`.
- `PaperLib.Optimization.EllipsoidLP.lpFeasibility_mem_P`: `LPFeasibility ∈ P encSystem`.
- `PaperLib.Optimization.EllipsoidLP.computableInPolyTime_lpSolveFeasible`: polynomial-time certificate for `lpSolveFeasible`.
- `PaperLib.Optimization.EllipsoidLP.computableInPolyTime_lpMinimize`: polynomial-time certificate for `lpMinimize`.

**Sources**: Schrijver 1986, *Theory of Linear and Integer Programming*


### Khachiyan's Theorem: Polynomial-Time Linear Programming and Halfspace Consistency

`PaperLib.Optimization.LinearProgramming.EllipsoidFeasibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/EllipsoidFeasibility.lean) · 9 public theorems · 25 definitions · 1,376 lines

This module combines the fixed-precision rounded ellipsoid step with Cramer basic-solution bounds and integer Farkas certificates to prove Khachiyan's theorem (1979) on deterministic multi-tape Turing machines under standard Lean axioms: rational linear-programming feasibility belongs to the complexity class `P`, and exact consistent integer linear-threshold classifiers for realizable Boolean samples are computable in deterministic polynomial time.

**Main definitions**

- `PaperLib.Optimization.solvePerturbedLP`: polynomial-time dyadic ellipsoid solver producing a Farkas-safe perturbed rational solution iff an integer linear inequality system is feasible.
- `PaperLib.Optimization.decideLPFeasibility`: polynomial-time decision procedure for `Cslib.Complexity.LPFeasibility`.
- `PaperLib.Optimization.evalIntHalfspace`, `PaperLib.Optimization.solveBoolHalfspace`: evaluation and deterministic polynomial-time exact consistency solver for Boolean halfspaces.

**Main results**

- `PaperLib.Optimization.solvePerturbedLP_sound`, `PaperLib.Optimization.solvePerturbedLP_isSome_iff`, `PaperLib.Optimization.computableInPolyTime_solvePerturbedLP`: soundness, completeness, and polynomial-time computability of the rounded dyadic ellipsoid solver.
- `PaperLib.Optimization.lpFeasibility_mem_P`: Khachiyan's theorem `LPFeasibility ∈ P LPFeasibility.encSystem`.
- `PaperLib.Optimization.solveBoolHalfspace_sound`, `PaperLib.Optimization.solveBoolHalfspace_complete`, `PaperLib.Optimization.computableInPolyTime_solveBoolHalfspace`: soundness, completeness, and deterministic polynomial-time computability of exact Boolean halfspace consistency.

**Sources**: Schrijver 1986, *Theory of Linear and Integer Programming*


### Exact Rational Linear Programming via the Finite-Precision Ellipsoid Method

`PaperLib.Optimization.LinearProgramming.EllipsoidLP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/EllipsoidLP.lean) · 15 public theorems · 15 definitions · 1,424 lines

This module builds a completely exact rational linear programming decision, feasibility-finding, and optimization engine on top of the finite-precision rational central-cut ellipsoid runner (`PaperLib.Optimization.LinearProgramming.RationalEllipsoidRun`), small basic-solution and Farkas certificate bounds (`CslibFrontier.Foundations.LinearAlgebra.Matrix.BasicSolution`), strong LP duality (`CslibFrontier.Foundations.LinearAlgebra.Matrix.LinearProgramming`), and fraction-free Bareiss–Jordan linear solving (`CslibFrontier.Algorithms.LinearAlgebra.BareissElimination`):

1. **Khachiyan feasibility decision (`lpFeasible`)**: perturbs an integer inequality system `A x ≤ b` by a dyadic tolerance `ε` strictly smaller than `1 / (2 m K₁)` (where `K₁` bounds any integer Farkas certificate) inside the box `[-K₀ - 1, K₀ + 1]^n` (where `K₀` bounds a basic solution), so the perturbed polytope is empty when `A x ≤ b` is infeasible and contains an explicit ball of radius `r` when feasible.
2. **Exact feasible point extraction (`lpSolveFeasible`)**: adds the bounding box `± K₀`, iteratively tightens every inequality that can be forced to equality while preserving feasibility via `lpFeasible`, and solves the resulting full-column-rank equality system via `Cslib.LinearAlgebra.ratSolve`.
3. **Exact linear optimization (`lpMinimize`)**: reduces minimizing `cᵀ x` subject to `A x ≤ b` directly to a single `lpSolveFeasible` call on the strong-duality primal–dual system.

**Main definitions**

- `PaperLib.Optimization.EllipsoidLP.lpFeasible`: exact boolean feasibility decider for integer systems `A x ≤ b`.
- `PaperLib.Optimization.EllipsoidLP.lpSolveFeasible`: exact rational feasible-point solver.
- `PaperLib.Optimization.EllipsoidLP.lpMinimize`: exact rational LP minimizer via strong duality.

**Main results**

- `PaperLib.Optimization.EllipsoidLP.lpFeasible_eq_true_iff`, `PaperLib.Optimization.EllipsoidLP.lpFeasible_eq_true_iff_rat`: soundness and completeness of Khachiyan's ellipsoid feasibility test over `ℝ` and `ℚ`.
- `PaperLib.Optimization.EllipsoidLP.lpSolveFeasible_spec`: exact feasibility of the returned rational vector and completeness whenever `A x ≤ b` is feasible.
- `PaperLib.Optimization.EllipsoidLP.lpMinimize_spec`: exact feasibility and global optimality of the rational vector returned by `lpMinimize` whenever the LP is feasible and bounded below.

**Sources**: Schrijver 1986, *Theory of Linear and Integer Programming*


### The Ellipsoid Method with Approximate Subgradients

`PaperLib.Optimization.LinearProgramming.EllipsoidMethod.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/EllipsoidMethod/Basic.lean) · 45 public theorems · 6 definitions · 1,176 lines

Flags: 1 formalization caveat

Reusable optimization infrastructure for approximate $\delta$-subgradients on real inner product spaces and the Yudin–Nemirovski–Shor ellipsoid method with inexact subgradient cuts on `EuclideanSpace ℝ (Fin n)`:

1. **Approximate $\delta$-subgradients (`PaperLib.Optimization.IsApproxSubgradOn`)**: set-relative $\delta$-subgradients `f x + ⟪w, y - x⟫_ℝ - δ ≤ f y` with nonnegativity, tolerance and domain monotonicity, zero-subgradient optimality, strict half-space separation, exact convex-gradient conversion via `ConvexOn.add_inner_le_of_hasFDerivAt`, and inexact-gradient conversion on Euclidean closed balls with slack `2 * R * δ₁`.
2. **Yudin–Nemirovski–Shor ellipsoid step geometry**: identification of `Matrix.quadraticEllipsoid` with scaled identity matrices as Euclidean closed balls, center and shape-matrix updates `PaperLib.Optimization.ellipsoidCenterStep` and `PaperLib.Optimization.ellipsoidMatrixStep`, explicit Sherman–Morrison inverse, hereditary positive definiteness for `2 ≤ n`, and half-ellipsoid containment.
3. **Determinant contraction and Lebesgue volume**: exact rank-one determinant update `PaperLib.Optimization.det_ellipsoidMatrixStep`, strict exponential contraction `det H⁺ < exp (-1 / n) * det H` for `2 ≤ n` and `w ≠ 0`, and the Cholesky-based Lebesgue volume formula `PaperLib.Optimization.volume_quadraticEllipsoid` via `Matrix.quadraticEllipsoid_eq_factorizedEllipsoid` and `Measure.addHaar_image_linearMap`.
4. **Feasibility-cut rollout, convergence rate, and 3D complexity**: `PaperLib.Optimization.ellipsoidCut`, `PaperLib.Optimization.ellipsoidIter`, `PaperLib.Optimization.ellipsoidBestPoint`, global convergence rate `B * exp (-N / (2 * n ^ 2)) + δ` (`PaperLib.Optimization.ellipsoidBestPoint_sub_le`), logarithmic 3D complexity `N ≥ max 1 ⌈18 * log (2 * B / ε)⌉₊` (`PaperLib.Optimization.ellipsoidBestPoint_fin_three_sub_le_eps`), a concrete `EuclideanSpace ℝ (Fin 3)` witness, and sharpness counterexamples for the `+ δ` error floor and `2 ≤ n`.

**Main declarations**

- `PaperLib.Optimization.IsApproxSubgradOn`, `PaperLib.Optimization.isApproxSubgradOn_def`, `PaperLib.Optimization.isApproxSubgradOn_iff`, `PaperLib.Optimization.IsApproxSubgradOn.nonneg`, `PaperLib.Optimization.IsApproxSubgradOn.le_apply`, `PaperLib.Optimization.IsApproxSubgradOn.mono_delta`, `PaperLib.Optimization.IsApproxSubgradOn.mono_set`, `PaperLib.Optimization.IsApproxSubgradOn.sub_le_of_zero`, `PaperLib.Optimization.IsApproxSubgradOn.halfspace_of_le`, `PaperLib.Optimization.IsApproxSubgradOn.halfspace_of_gt`, `PaperLib.Optimization.isApproxSubgradOn_of_convexOn_univ_hasFDerivAt`, `PaperLib.Optimization.isApproxSubgradOn_of_convexOn_hasFDerivAt`, `PaperLib.Optimization.isApproxSubgradOn_of_norm_sub_le`, `PaperLib.Optimization.isApproxSubgradOn_closedBall_of_norm_sub_le`.
- `PaperLib.Optimization.quadraticEllipsoid_smul_one`, `PaperLib.Optimization.ellipsoidCenterStep`, `PaperLib.Optimization.ellipsoidMatrixStep`, `PaperLib.Optimization.inv_ellipsoidMatrixStep`, `PaperLib.Optimization.posDef_ellipsoidMatrixStep`, `PaperLib.Optimization.mem_quadraticEllipsoid_ellipsoidStep`.
- `PaperLib.Optimization.det_ellipsoidMatrixStep`, `PaperLib.Optimization.det_ellipsoidMatrixStep_lt`, `PaperLib.Optimization.volume_quadraticEllipsoid`.
- `PaperLib.Optimization.ellipsoidCut`, `PaperLib.Optimization.ellipsoidIter`, `PaperLib.Optimization.ellipsoidBestPoint`, `PaperLib.Optimization.ellipsoidBestPoint_mem_closedBall`, `PaperLib.Optimization.apply_ellipsoidBestPoint_le`, `PaperLib.Optimization.apply_ellipsoidBestPoint_le_center`, `PaperLib.Optimization.ellipsoidBestPoint_sub_le`, `PaperLib.Optimization.ellipsoidBestPoint_fin_three_sub_le_eps`.
- `PaperLib.Optimization.exists_ellipsoidBestPoint_sub_eq_delta_fin_three`, `PaperLib.Optimization.not_ellipsoidBestPoint_sub_le_of_lt_delta`, `PaperLib.Optimization.not_posDef_ellipsoidMatrixStep_fin_one`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in LinearProgramming.EllipsoidMethod.Basic (The Ellipsoid Method with Approximate Subgradients). (15 declarations; Bland, Goldfarb & Todd 1981; Ben-Tal, El Ghaoui & Nemirovski 2009)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in LinearProgramming.EllipsoidMethod.Basic (The Ellipsoid Method with Approximate Subgradients). (15 declarations; Bland, Goldfarb & Todd 1981; Ben-Tal, El Ghaoui & Nemirovski 2009)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in LinearProgramming.EllipsoidMethod.Basic (The Ellipsoid Method with Approximate Subgradients). (14 declarations; Bland, Goldfarb & Todd 1981; Ben-Tal, El Ghaoui & Nemirovski 2009)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in LinearProgramming.EllipsoidMethod.Basic (The Ellipsoid Method with Approximate Subgradients). (1 declaration; Bland, Goldfarb & Todd 1981; Ben-Tal, El Ghaoui & Nemirovski 2009)

**Sources**: [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bland, Goldfarb & Todd 1981](https://doi.org/10.1287/opre.29.6.1039), *Feature Article—The Ellipsoid Method: A Survey*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*


### Polynomial-Time Certificates for the Finite-Precision Rational Ellipsoid Method

`PaperLib.Optimization.LinearProgramming.EllipsoidPolyTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/EllipsoidPolyTime.lean) · 13 public theorems · 0 definitions · 1,009 lines

This module proves unconditional `ComputableInPolyTime` certificates for every operation of the finite-precision rational ellipsoid runner in `PaperLib.Optimization.LinearProgramming.RationalEllipsoid` and `PaperLib.Optimization.LinearProgramming.RationalEllipsoidRun`:

- List-level rational arithmetic (`qSum`, `qDot`, `qMulVec`, `qRound`, `qCeilSqrt`, `qNormalizeCut`, `qSymRoundAddDiag`, `rationalCutUpdate`).
- Parameter and initial-state builders (`mkParams`, `initState`, `withinBound`).
- Main bounded-iteration theorem `computableInPolyTime_run` via `ComputableInPolyTime.iterateWith`.

**Main results**

- `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_qSum`, `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_qDot`, `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_qMulVec`, `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_qRound`, `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_qCeilSqrt`, `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_qNormalizeCut`, `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_qSymRoundAddDiag`, `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_rationalCutUpdate`: polynomial-time certificates for the finite-precision central-cut step.
- `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_mkParams`, `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_initState`, `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_withinBound`, `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_run`: polynomial-time certificates for the bounded rational ellipsoid runner.

**Sources**: [Grötschel, Lovász & Schrijver 1984](https://doi.org/10.1016/b978-0-12-566780-7.50016-7), *Geometric Methods in Combinatorial Optimization*


### Euclidean Ellipsoids, Loewner Monotonicity, and Khachiyan's Rank-One Update

`PaperLib.Optimization.LinearProgramming.EllipsoidUpdate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/EllipsoidUpdate.lean) · 18 public theorems · 3 definitions · 889 lines

This module develops the finite-dimensional matrix-analytic and geometric theory of Euclidean ellipsoids underlying Khachiyan's ellipsoid algorithm for linear programming, proved strictly under standard Lean axioms without measure theory.

**Main definitions**

- `PaperLib.Optimization.ellipsoidSet`: closed Euclidean ellipsoid `{x | (x - c)ᵀ E⁻¹ (x - c) ≤ 1}`.
- `PaperLib.Optimization.exactEllipsoidCenter`: Khachiyan half-ellipsoid center update.
- `PaperLib.Optimization.exactEllipsoidMatrix`: Khachiyan half-ellipsoid shape-matrix update.

**Main results**

- `PaperLib.Optimization.posDef_det_le_det`, `PaperLib.Optimization.posDef_inv_quad_anti`: Loewner monotonicity of `Matrix.det` and antitonicity of `v ↦ v ⬝ᵥ (A⁻¹ *ᵥ v)` on real symmetric positive definite matrices.
- `PaperLib.Optimization.pow_le_det_of_ball_subset_ellipsoidSet`: if a Euclidean ball of radius `r > 0` lies in `ellipsoidSet c E`, then `r ^ (2 * n) ≤ E.det`.
- `PaperLib.Optimization.exactEllipsoidMatrix_quad_bounds`, `PaperLib.Optimization.exactEllipsoidMatrix_posDef`: two-sided quadratic-form bounds and positive definiteness of `exactEllipsoidMatrix E a`.
- `PaperLib.Optimization.mem_exactEllipsoidSet_of_halfspace`: half-ellipsoid containment `{x ∈ ellipsoidSet c E | a ⬝ᵥ x ≤ a ⬝ᵥ c} ⊆ ellipsoidSet c' F`.
- `PaperLib.Optimization.det_exactEllipsoidMatrix_le`, `PaperLib.Optimization.ellipsoid_shrink_factor_le`: exact and inflated multiplicative determinant contraction bounds for `n ≥ 2`.
- `PaperLib.Optimization.symm_quad_perturbation_le`, `PaperLib.Optimization.posDef_entry_abs_le`, `PaperLib.Optimization.posDef_center_shift_quad_le`: quadratic-form perturbation, entrywise magnitude, and center-shift bounds for rounded ellipsoid updates.

**Sources**: Schrijver 1986, *Theory of Linear and Integer Programming*


### Polyhedral Extreme Points, Basic-Solution Sparsity, and Entropic LP Convergence

`PaperLib.Optimization.LinearProgramming.EntropicConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/EntropicConvergence.lean) · 44 public theorems · 6 definitions · 1,360 lines

This module establishes the polyhedral, linear-algebraic, and convex-analytic foundations for entropically regularized linear programming, culminating in Weed's (2018) exponential $\ell_1$ convergence rate:

1. **Polyhedra extreme points & Minkowski–Carathéodory**: injectivity of `TauCeti.activeSet` on the extreme points of `TauCeti.polyhedron` over any linearly ordered field, finiteness of extreme points for finitely many half-spaces, extreme-point membership of unique linear minimizers and maximizers, closedness, compactness under boundedness, and the finite-vertex Minkowski–Carathéodory representation in finite-dimensional real normed spaces.
2. **Basic-solution support bounds**: rank–nullity dimension bound between active-constraint nullspaces and dual constraint subspaces (`finrank_le_finrank_of_extremePoint_polyhedron`), coordinate support bound (`ncard_support_le_finrank_of_extremePoint_polyhedron`), and matrix nonzero count bound (`nnz_le_finrank_of_extremePoint_polyhedron`) via `Matrix.nnz`.
3. **Coordinate negative entropy & splitting inequalities**: `lpNegEntropy`, continuity and strict convexity on the nonnegative orthant, the scalar and entropic splitting bounds `mul_log_add_mul_log_le_add_mul_log`, `neg_one_sub_mul_log_one_sub_le`, `lpNegEntropy_combo_ge`, and `lpNegEntropy_sub_combo_le`.
4. **Entropic LP objective & Weed's (2018) convergence bound**: `lpEntropicObj`, existence and uniqueness of the regularized minimizer on compact convex nonnegative domains, optimal/non-optimal vertex partitioning (`lpOptVal`, `lpOptVertices`, `lpNonOptVertices`, `lpVertexGap`), face-split decomposition (`exists_opt_nonOpt_split_of_mem_convexHull`), and exponential $\ell_1$ convergence `entropicLP_l1_dist_to_optFace_le`, `entropicLP_l1_dist_to_unique_opt_le`, and their `lpVertexGap` corollaries.
5. **Non-vacuity and sharpness witnesses**: exact closed-form Boltzmann optimizer and Weed bound verification on the $\mathbb{R}^2$ simplex, $\mathbb{R}^3$ simplex basic-solution sparsity with a non-extreme interior counterexample, and a $2 \times 2$ doubly stochastic matrix witness.

**Main declarations**

- `LinearProgramming.injOn_activeSet_extremePoints_polyhedron`, `LinearProgramming.finite_extremePoints_polyhedron`, `LinearProgramming.mem_extremePoints_of_unique_isMinOn`, `LinearProgramming.mem_extremePoints_of_unique_isMaxOn`, `LinearProgramming.isClosed_polyhedron`, `LinearProgramming.isCompact_polyhedron`, `LinearProgramming.convexHull_extremePoints_polyhedron`, `LinearProgramming.exists_finset_extremePoints_polyhedron`.
- `LinearProgramming.finrank_le_finrank_of_extremePoint_polyhedron`, `LinearProgramming.ncard_support_le_finrank_of_extremePoint_polyhedron`, `LinearProgramming.nnz_le_finrank_of_extremePoint_polyhedron`.
- `LinearProgramming.lpNegEntropy`, `LinearProgramming.lpNegEntropy_def`, `LinearProgramming.lpNegEntropy_zero`, `LinearProgramming.continuous_lpNegEntropy`, `LinearProgramming.convexOn_lpNegEntropy`, `LinearProgramming.strictConvexOn_lpNegEntropy`, `LinearProgramming.mul_log_add_mul_log_le_add_mul_log`, `LinearProgramming.neg_one_sub_mul_log_one_sub_le`, `LinearProgramming.lpNegEntropy_combo_ge`, `LinearProgramming.lpNegEntropy_sub_combo_le`.
- `LinearProgramming.lpEntropicObj`, `LinearProgramming.lpEntropicObj_def`, `LinearProgramming.continuous_lpEntropicObj`, `LinearProgramming.strictConvexOn_lpEntropicObj`, `LinearProgramming.existsUnique_isMinOn_lpEntropicObj`, `LinearProgramming.lpOptVal`, `LinearProgramming.lpOptVal_def`, `LinearProgramming.lpOptVal_le_of_mem_convexHull`, `LinearProgramming.lpOptVertices`, `LinearProgramming.lpOptVertices_def`, `LinearProgramming.mem_lpOptVertices`, `LinearProgramming.lpOptVertices_nonempty`, `LinearProgramming.lpNonOptVertices`, `LinearProgramming.lpNonOptVertices_def`, `LinearProgramming.mem_lpNonOptVertices`, `LinearProgramming.lpVertexGap`, `LinearProgramming.lpVertexGap_def`, `LinearProgramming.lpVertexGap_pos`, `LinearProgramming.lpOptVal_add_lpVertexGap_le`, `LinearProgramming.exists_opt_nonOpt_split_of_mem_convexHull`, `LinearProgramming.entropicLP_l1_dist_to_optFace_le`, `LinearProgramming.entropicLP_l1_dist_to_unique_opt_le`, `LinearProgramming.entropicLP_l1_dist_to_optFace_le_gap`, `LinearProgramming.entropicLP_l1_dist_to_unique_opt_le_gap`.
- `LinearProgramming.boltzmann_isMinOn_simplexTwo`, `LinearProgramming.entropicLP_simplexTwo_witness`, `LinearProgramming.exists_basicSupport_witness_finThree`, `LinearProgramming.exists_nnz_witness_matrixTwo`.

**Literature-linked results**

- *theorem, close match* — Proves extreme-point support bounds, strict convexity and unique attainment of entropically regularized LPs, and Weed's exponential l_1 convergence bound to the optimal face in terms of the vertex gap. (44 declarations; Weed 2018)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Weed 2018](https://arxiv.org/abs/1806.01879), *An explicit analysis of the entropic penalty in linear programming*


### Entropic Linear Programming Duality, Smoothness, and Strict-Feasibility Attainment

`PaperLib.Optimization.LinearProgramming.EntropicDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/EntropicDuality.lean) · 40 public theorems · 7 definitions · 1,377 lines

This module develops Fang's (1992) unconstrained dual theory for entropically regularized standard-form linear programs $$\min_{z \ge 0,\; M z = b} \langle c, z \rangle + \eta^{-1} H(z),$$ building directly on `LinearProgramming.lpNegEntropy` and `LinearProgramming.lpEntropicObj`:

1. **Feasibility, Lagrangian, Gibbs recovery, and weak duality**: `entropicLpFeasible`, `entropicLpStrictFeasible`, `entropicLpLagrangian`, `entropicLpGibbs`, and `entropicLpDual`, together with the exact relative-entropy duality-gap identity `entropicLpLagrangian_sub_entropicLpDual_eq`, weak duality `entropicLpDual_le_lpEntropicObj`, and zero-gap optimality characterization `entropicLpDual_eq_lpEntropicObj_iff`.
2. **Concavity, exact gradient, and negative-(semi)definite Hessian**: global concavity (`concaveOn_entropicLpDual`), exact Fréchet derivatives (`hasFDerivAt_entropicLpDual`, `hasFDerivAt_entropicLpDualGrad`) with `entropicLpDualGrad` and `entropicLpDualHessian`, directional derivatives, first-order optimality (`isMaxOn_entropicLpDual_iff_grad_eq_zero`, `isMaxOn_entropicLpDual_sumElim_right_iff`), unconditional negative semidefiniteness of the Hessian (`posSemidef_neg_entropicLpDualHessian`), and strict negative definiteness (`posDef_neg_entropicLpDualHessian`) and invertibility (`isUnit_entropicLpDualHessian`) whenever `Mᵀ` is injective.
3. **Unconditional strong duality and strict-feasibility attainment**: Fenchel–Rockafellar strong duality `sInf_lpEntropicObj_eq_sSup_entropicLpDual` for every nonempty feasible polytope (without Slater conditions), dual attainment equivalence `exists_isMaxOn_entropicLpDual_iff`, and joint primal–dual Gibbs attainment (`exists_isMaxOn_entropicLpDual_and_gibbs_isMinOn`) under strict feasibility.
4. **Non-vacuity and sharpness witnesses**: exact closed-form Boltzmann primal–dual attainment on the $\mathbb{R}^2$ simplex (`entropicLp_simplexTwo_duality_witness`) and a degenerate equality-constrained simplex (`entropicLp_boundary_nonattainment_counterexample`) where strong duality holds while dual attainment fails because strict feasibility fails.

**Main declarations**

- `LinearProgramming.entropicLpFeasible`, `LinearProgramming.entropicLpStrictFeasible`, `LinearProgramming.entropicLpLagrangian`, `LinearProgramming.entropicLpGibbs`, `LinearProgramming.entropicLpDual`, `LinearProgramming.entropicLpDualGrad`, `LinearProgramming.entropicLpDualHessian`, `LinearProgramming.entropicLpDualHessian_eq`.
- `LinearProgramming.convex_entropicLpFeasible`, `LinearProgramming.isClosed_entropicLpFeasible`, `LinearProgramming.entropicLpLagrangian_sub_entropicLpDual_eq`, `LinearProgramming.entropicLpDual_le_lpEntropicObj`, `LinearProgramming.isMinOn_entropicLpLagrangian_gibbs`, `LinearProgramming.entropicLpDual_eq_lpEntropicObj_iff`.
- `LinearProgramming.concaveOn_entropicLpDual`, `LinearProgramming.hasFDerivAt_entropicLpDual`, `LinearProgramming.hasFDerivAt_entropicLpDualGrad`, `LinearProgramming.hasDerivAt_entropicLpDual_line`, `LinearProgramming.hasDerivAt_entropicLpDualGrad_dotProduct_line`, `LinearProgramming.isMaxOn_entropicLpDual_iff_grad_eq_zero`, `LinearProgramming.isMaxOn_entropicLpDual_sumElim_right_iff`, `LinearProgramming.posSemidef_neg_entropicLpDualHessian`, `LinearProgramming.posDef_neg_entropicLpDualHessian`, `LinearProgramming.isUnit_entropicLpDualHessian`.
- `LinearProgramming.bddBelow_lpEntropicObj_image`, `LinearProgramming.bddAbove_range_entropicLpDual`, `LinearProgramming.sInf_lpEntropicObj_eq_sSup_entropicLpDual`, `LinearProgramming.exists_isMaxOn_entropicLpDual_iff`, `LinearProgramming.exists_isMaxOn_entropicLpDual_and_gibbs_isMinOn`.
- `LinearProgramming.entropicLp_simplexTwo_duality_witness`, `LinearProgramming.entropicLp_boundary_nonattainment_counterexample`.

**Literature-linked results**

- *theorem, close match* — Proves Gibbs minimization of the Lagrangian, zero duality gap sInf = sSup, negative semidefiniteness of the dual Hessian, equivalence of dual attainment with strict primal feasibility, and boundary non-attainment counterexamples. (40 declarations; Fang 1992)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Fang 1992](https://doi.org/10.1007/bf01417214), *An unconstrained convex programming view of linear programming*


### Exact Convex and Quadratic Regularization of Polyhedral Programs and Basis Pursuit

`PaperLib.Optimization.LinearProgramming.ExactRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ExactRegularization.lean) · 57 public theorems · 9 definitions · 1,325 lines

Mangasarian–Meyer and Friedlander–Tseng exact convex and quadratic regularization for polyhedral linear and conic programs, together with exact Tikhonov regularization of Basis Pursuit via epigraph conic reduction:

1. **Polyhedral feasible sets, cones, and regularized optimality**: `LinearProgramming.polyhedronSet`, `LinearProgramming.polyhedralCone`, `LinearProgramming.polyhedronOptSet`, `LinearProgramming.IsRegPolyhedronMin`, convexity and closedness, and unconditional LP attainment `LinearProgramming.exists_mem_polyhedronOptSet_of_bddBelow` from strong duality.
2. **Exact convex regularization of polyhedral linear and conic programs**:
- Subgradient form (`LinearProgramming.exists_exactRegularization_polyhedron`): given an LP solution `xStar` and a supporting subgradient `g` satisfying first-order optimality on `polyhedronOptSet`, affine Farkas duality produces a finite threshold `δBar > 0` below which `xStar` minimizes `c ⬝ᵥ x + (δ / 2) * φ x`, every regularized minimizer belongs to `polyhedronOptSet`, and for `0 < δ ≤ δBar` every regularized minimizer minimizes `φ` over `polyhedronOptSet`.
- Differentiable convex and bounded-sublevel corollaries (`LinearProgramming.exists_exactRegularization_polyhedron_of_convexOn_hasFDerivAt`, `LinearProgramming.exists_exactRegularization_polyhedron_of_convexOn_differentiableAt`, `LinearProgramming.exists_exactRegularization_polyhedron_of_bdd_sublevel`).
- Polyhedral conic specialization `LinearProgramming.exists_exactRegularization_polyhedralCone` (`d = 0`) and quadratic specialization `LinearProgramming.exists_exactRegularization_polyhedralCone_vecL2NormSq`.
3. **Exact Tikhonov regularization of Basis Pursuit**:
- `LinearProgramming.IsBasisPursuitMin` and `LinearProgramming.IsRegBasisPursuitMin` (built on `Matrix.vecL1Norm` and `Matrix.vecL2NormSq`).
- Epigraph inequality `LinearProgramming.vecL1Norm_add_vecL2NormSq_le_epigraph`, equality at `|x|`, epigraph conic program equivalence `LinearProgramming.isRegPolyhedronMin_epigraph_iff` (evaluating the conic regularizer `(1 / 4) * (‖x‖₂² + ‖t‖₂²)` at weight `2 * δ` so that `(δ / 4) * (‖x‖₂² + ‖t‖₂²) = (δ / 2) * ‖x‖₂²` at `t = |x|`), existence of Basis Pursuit minimizers `LinearProgramming.exists_isBasisPursuitMin_of_feasible`, uniqueness of regularized Basis Pursuit minimizers for `δ > 0` (`LinearProgramming.IsRegBasisPursuitMin.eq_of_pos`), and exact Tikhonov regularization `LinearProgramming.exists_exactRegularization_basisPursuit`.
4. **Concrete non-vacuity and sharpness witnesses**:
- Positive and negative `Fin 2` witnesses for all polyhedral predicates.
- Symmetric `Fin 2` Basis Pursuit witness (`A = [[1, 1]]`, `b = [1]`) with optimal segment `{(t, 1 - t) | t ∈ [0, 1]}` and unique regularized selection `(1/2, 1/2)` for all `δ > 0`.
- Threshold-sharpness witness (`A = [[1, 2]]`, `b = [2]`, `δ = 4`) where `(0, 1)` is the unique unregularized Basis Pursuit minimizer yet fails regularized optimality at `δ = 4`, showing that a finite upper threshold `δBar` is strictly necessary.

**Main declarations**

- `LinearProgramming.polyhedronSet`, `LinearProgramming.polyhedralCone`, `LinearProgramming.polyhedronOptSet`, `LinearProgramming.IsRegPolyhedronMin`.
- `LinearProgramming.exists_mem_polyhedronOptSet_of_bddBelow`, `LinearProgramming.exists_exactRegularization_polyhedron`, `LinearProgramming.exists_exactRegularization_polyhedron_of_convexOn_hasFDerivAt`, `LinearProgramming.exists_exactRegularization_polyhedron_of_convexOn_differentiableAt`, `LinearProgramming.exists_exactRegularization_polyhedron_of_bdd_sublevel`, `LinearProgramming.exists_exactRegularization_polyhedralCone`, `LinearProgramming.exists_exactRegularization_polyhedralCone_vecL2NormSq`.
- `LinearProgramming.IsBasisPursuitMin`, `LinearProgramming.IsRegBasisPursuitMin`, `LinearProgramming.bpEpigraphMatrix`, `LinearProgramming.bpEpigraphConeMatrix`, `LinearProgramming.bpEpigraphCost`, `LinearProgramming.vecL1Norm_add_vecL2NormSq_le_epigraph`, `LinearProgramming.isRegPolyhedronMin_epigraph_iff`, `LinearProgramming.exists_isBasisPursuitMin_of_feasible`, `LinearProgramming.IsRegBasisPursuitMin.eq_of_pos`, `LinearProgramming.exists_exactRegularization_basisPursuit`.
- `LinearProgramming.basisPursuit_segment_witness_fin2`, `LinearProgramming.exists_regBasisPursuit_threshold_sharpness_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves Mangasarian-Meyer / Friedlander-Tseng finite-threshold exact convex and quadratic regularization on polyhedra and polyhedral cones. (36 declarations; Mangasarian & Meyer 1979)
- *theorem, close match* — Establishes existence of basis-pursuit minimizers and finite-threshold exact l_2 regularization of basis pursuit via polyhedral epigraph reduction, together with threshold sharpness. (22 declarations; Chen, Donoho & Saunders 1998)

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Friedlander & Tseng 2007](https://doi.org/10.1137/060675320), *Exact Regularization of Convex Programs*; [Mangasarian & Meyer 1979](https://doi.org/10.1137/0317052), *Nonlinear Perturbation of Linear Programs*; [Chen, Donoho & Saunders 1998](https://doi.org/10.1137/s1064827596304010), *Atomic Decomposition by Basis Pursuit*


### Standard-Form Linear Programming Feasible Polyhedra and Extreme-Point Support Bounds

`PaperLib.Optimization.LinearProgramming.ExtremePointSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ExtremePointSupport.lean) · 6 public theorems · 1 definitions · 206 lines

This module develops the polyhedral geometry and support cardinality bounds for extreme points (basic feasible solutions) of standard-form linear programs `{x : n → ℝ | A *ᵥ x = b ∧ 0 ≤ x}`:

1. **Primal feasible polyhedron**: `LinearProgramming.primalFeasibleSet`, convexity (`LinearProgramming.convex_primalFeasibleSet`), and topological closedness (`LinearProgramming.isClosed_primalFeasibleSet`).
2. **Extreme-point column linear independence**: `x : n → ℝ` lies in `(primalFeasibleSet A b).extremePoints ℝ` if and only if `x` is primal feasible and the active columns `fun i : m ↦ A i j.1` indexed by `{j : n // x j ≠ 0}` are linearly independent over `ℝ` (`LinearProgramming.mem_extremePoints_primalFeasibleSet_iff`).
3. **Basic feasible support bound**: over finite constraint and variable index types `m` and `n`, any extreme point `x` of `primalFeasibleSet A b` has at most `Fintype.card m` nonzero coordinates (`LinearProgramming.card_support_le_of_mem_extremePoints_primalFeasibleSet`).

**Main declarations**

- `LinearProgramming.primalFeasibleSet`, `LinearProgramming.primalFeasibleSet_def`, `LinearProgramming.mem_primalFeasibleSet_iff`.
- `LinearProgramming.convex_primalFeasibleSet`, `LinearProgramming.isClosed_primalFeasibleSet`.
- `LinearProgramming.mem_extremePoints_primalFeasibleSet_iff`.
- `LinearProgramming.card_support_le_of_mem_extremePoints_primalFeasibleSet`.

**Literature-linked results**

- *theorem, close match* — Proves convexity and closedness of the standard-form feasible polyhedron, equivalence of extreme points with basic feasible solutions, and the support-cardinality upper bound |supp(x)| &lt;= m. (6 declarations; Bazaraa, Jarvis & Sherali 2009)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*


### Extreme Points, Extreme Rays, and Point-and-Ray Representation of Standard-Form Polyhedra

`PaperLib.Optimization.LinearProgramming.ExtremePoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ExtremePoints.lean) · 35 public theorems · 6 definitions · 984 lines

This module establishes the polyhedral and basic-feasible-solution theory for standard-form linear programming feasible sets $P(A, b) = \{x \in K^n : A x = b,\; x \ge 0\}$ and unrestricted-variable inequality dual polyhedra $Z(A, c) = \{y \in K^m : A^\top y = c,\; y \ge 0\}$ over linearly ordered fields:

1. **Feasible and recession sets**: `primalPolyhedron`, `primalRecessionSet`, `unrestrictedIneqDualFeasibleSet`, and `unrestrictedIneqDualRecessionSet`, together with convexity, equivalence over `ℝ` (`primalPolyhedron_eq_primalFeasibleSet`), and `Set.recessionCone` identification (`recessionCone_primalPolyhedron_eq`, `recessionCone_unrestrictedIneqDualFeasibleSet_eq`).
2. **Basic feasible solutions and finiteness of extreme points**: characterization of extreme points by column (resp. row) linear independence over `Function.support` (`mem_extremePoints_primalPolyhedron_iff_linearIndepOn_support`, `mem_extremePoints_unrestrictedIneqDualFeasibleSet_iff_linearIndepOn_support`), injectivity of the support map, finiteness, and `2 ^ |n|` / `2 ^ |m|` cardinality bounds (`injOn_support_extremePoints_primalPolyhedron`, `finite_extremePoints_primalPolyhedron`, `ncard_extremePoints_primalPolyhedron_le`, `injOn_support_extremePoints_unrestrictedIneqDualFeasibleSet`, `finite_extremePoints_unrestrictedIneqDualFeasibleSet`, `ncard_extremePoints_unrestrictedIneqDualFeasibleSet_le`).
3. **Minkowski–Weyl point-and-ray decomposition, Farkas ray feasibility, and extreme-point attainment**: cone homogenization yielding finite extreme-ray generators and exact decomposition $P(A, b) = \mathrm{conv}(\mathrm{ext}\,P(A, b)) + \mathrm{rec}(A)$ (`exists_finset_extremeRays_primalRecessionSet`, `exists_finset_primalRecessionSet_decomp`, `primalPolyhedron_eq_convexHull_extremePoints_add_recession`, `extremePoints_primalPolyhedron_nonempty_of_nonempty`), standard-form extreme-point attainment (`exists_mem_extremePoints_isPrimalOptimal_of_bddBelow`), Farkas dual-ray primal feasibility (`exists_isUnrestrictedIneqPrimalFeasible_iff_forall_recession_nonpos`), and unrestricted-dual extreme-point attainment (`exists_mem_extremePoints_isUnrestrictedIneqDualOptimal_of_feasible`, `sInf_unrestrictedIneqPrimalObj_eq_sup_extremePoints`, `sSup_unrestrictedIneqDualObj_eq_sup_extremePoints`).
4. **Sharpness and unbounded polyhedron examples**: an unbounded `Fin 2` polyhedron with unique extreme point and nontrivial recession ray (`exists_unbounded_primalPolyhedron_witness_fin2`) and failure of dual optimality under a positive recession inner product (`exists_not_isUnrestrictedIneqDualOptimal_of_pos_recession_fin2`).

**Main declarations**

- `LinearProgramming.primalPolyhedron`, `LinearProgramming.primalPolyhedron_eq_primalFeasibleSet`, `LinearProgramming.primalRecessionSet`, `LinearProgramming.unrestrictedIneqDualFeasibleSet`, `LinearProgramming.unrestrictedIneqDualRecessionSet`.
- `LinearProgramming.convex_primalPolyhedron`, `LinearProgramming.recessionCone_primalPolyhedron_eq`, `LinearProgramming.convex_unrestrictedIneqDualFeasibleSet`, `LinearProgramming.recessionCone_unrestrictedIneqDualFeasibleSet_eq`.
- `LinearProgramming.mem_extremePoints_primalPolyhedron_iff_linearIndepOn_support`, `LinearProgramming.mem_extremePoints_unrestrictedIneqDualFeasibleSet_iff_linearIndepOn_support`, `LinearProgramming.injOn_support_extremePoints_primalPolyhedron`, `LinearProgramming.finite_extremePoints_primalPolyhedron`, `LinearProgramming.ncard_extremePoints_primalPolyhedron_le`, `LinearProgramming.injOn_support_extremePoints_unrestrictedIneqDualFeasibleSet`, `LinearProgramming.finite_extremePoints_unrestrictedIneqDualFeasibleSet`, `LinearProgramming.ncard_extremePoints_unrestrictedIneqDualFeasibleSet_le`.
- `LinearProgramming.exists_finset_extremeRays_primalRecessionSet`, `LinearProgramming.exists_finset_primalRecessionSet_decomp`, `LinearProgramming.primalPolyhedron_eq_convexHull_extremePoints_add_recession`, `LinearProgramming.extremePoints_primalPolyhedron_nonempty_of_nonempty`, `LinearProgramming.exists_mem_extremePoints_isPrimalOptimal_of_bddBelow`, `LinearProgramming.exists_isUnrestrictedIneqPrimalFeasible_iff_forall_recession_nonpos`, `LinearProgramming.exists_mem_extremePoints_isUnrestrictedIneqDualOptimal_of_feasible`, `LinearProgramming.sInf_unrestrictedIneqPrimalObj_eq_sup_extremePoints`, `LinearProgramming.sSup_unrestrictedIneqDualObj_eq_sup_extremePoints`.
- `LinearProgramming.exists_unbounded_primalPolyhedron_witness_fin2`, `LinearProgramming.exists_not_isUnrestrictedIneqDualOptimal_of_pos_recession_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves finiteness and binomial upper bounds on extreme points, Minkowski-Weyl point-plus-ray decomposition of standard-form polyhedra, and extreme-point primal/dual LP attainment. (35 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Fourier--Motzkin Elimination: Single-Step Projection, Back-Substitution, and Growth Bounds

`PaperLib.Optimization.LinearProgramming.FourierMotzkin.Elimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/FourierMotzkin/Elimination.lean) · 58 public theorems · 16 definitions · 1,022 lines

Single-step and multi-step Fourier--Motzkin elimination for finite linear inequality systems over variable index type `V` and linearly ordered field `K`, covering single-step and global projection correctness, reverse-order back-substitution, and doubly exponential growth bounds.

**Main definitions**

- `PaperLib.Optimization.FourierMotzkin.LinearInequality`, `PaperLib.Optimization.FourierMotzkin.LinearInequality.Holds`, `PaperLib.Optimization.FourierMotzkin.solutionSet`, `PaperLib.Optimization.FourierMotzkin.ImpliedBy`, `PaperLib.Optimization.FourierMotzkin.Irredundant`.
- `PaperLib.Optimization.FourierMotzkin.posRows`, `PaperLib.Optimization.FourierMotzkin.negRows`, `PaperLib.Optimization.FourierMotzkin.zeroRows`, `PaperLib.Optimization.FourierMotzkin.upperBound`, `PaperLib.Optimization.FourierMotzkin.lowerBound`, `PaperLib.Optimization.FourierMotzkin.combinePair`, `PaperLib.Optimization.FourierMotzkin.elimVar`, `PaperLib.Optimization.FourierMotzkin.dropCoords`, `PaperLib.Optimization.FourierMotzkin.elimList`, `PaperLib.Optimization.FourierMotzkin.InStageInterval`, `PaperLib.Optimization.FourierMotzkin.backSubstituteFrom`.

**Main results**

- `PaperLib.Optimization.FourierMotzkin.update_mem_solutionSet_iff`, `PaperLib.Optimization.FourierMotzkin.mem_solutionSet_elimVar_iff`, `PaperLib.Optimization.FourierMotzkin.image_dropCoords_singleton_elimVar`.
- `PaperLib.Optimization.FourierMotzkin.mem_solutionSet_elimList_iff`, `PaperLib.Optimization.FourierMotzkin.image_dropCoords_elimList`, `PaperLib.Optimization.FourierMotzkin.nonempty_solutionSet_iff_forall_bound_nonneg`, `PaperLib.Optimization.FourierMotzkin.mem_solutionSet_iff_forall_inStageInterval`, `PaperLib.Optimization.FourierMotzkin.exists_backSubstitution_of_nonempty`.
- `PaperLib.Optimization.FourierMotzkin.length_elimVar_le`, `PaperLib.Optimization.FourierMotzkin.length_elimList_mul_pow_le`, `PaperLib.Optimization.FourierMotzkin.length_elimList_le_field`.

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Dantzig & Curtis Eaves 1973](https://doi.org/10.1016/0097-3165(73)90004-6), *Fourier-Motzkin elimination and its dual*; [Williams 1976](https://doi.org/10.1016/0097-3165(76)90055-8), *Fourier-Motzkin elimination extension to integer programming problems*; [Zhen, den Hertog & Sim 2018](https://doi.org/10.1287/opre.2017.1714), *Adjustable Robust Optimization via Fourier–Motzkin Elimination*; [Jing, Moreno-Maza & Talaashrafi 2020](https://doi.org/10.1007/978-3-030-60026-6_16), *Complexity Estimates for Fourier-Motzkin Elimination*


### Projection Cones and Extremal-Ray Support Bounds

`PaperLib.Optimization.LinearProgramming.FourierMotzkin.ProjectionCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/FourierMotzkin/ProjectionCone.lean) · 7 public theorems · 2 definitions · 577 lines

This module defines the Fourier--Motzkin projection cone $\Lambda_D(A)$ associated to a matrix $A \in \mathbb{K}^{M \times V}$ and an eliminated-variable subset $D \subseteq V$ over a linearly ordered field $\mathbb{K}$, and establishes its polyhedrality, salience, and extremal-ray support bounds:

1. **Projection cone and basic properties**: `PaperLib.Optimization.FourierMotzkin.projectionCone` models $\Lambda_D(A) = \{\lambda \in \mathbb{K}^M : \lambda \ge 0 \text{ and } (A^\top \lambda)_v = 0 \text{ for all } v \in D\}$, together with `PaperLib.Optimization.FourierMotzkin.projectionCone_def`, `PaperLib.Optimization.FourierMotzkin.mem_projectionCone_iff`, salience (`PaperLib.Optimization.FourierMotzkin.projectionCone_salient`), and finite generation via Minkowski--Weyl duality (`PaperLib.Optimization.FourierMotzkin.projectionCone_fg`).
2. **Extremal-ray support bound and ray uniqueness**: every nonzero extremal ray generator $\rho$ of $\Lambda_D(A)$ satisfies $|\mathrm{supp}(\rho)| \le |D| + 1$ (`PaperLib.Optimization.FourierMotzkin.card_support_le_of_isFaceOf_projectionCone`), proved via rank--nullity on the restricted column map $\mathbb{K}^S \to \mathbb{K}^D$ and an $\varepsilon$-perturbation argument; moreover, two nonzero extremal ray generators with identical support are positive scalar multiples of one another (`PaperLib.Optimization.FourierMotzkin.exists_pos_smul_eq_of_isFaceOf_projectionCone`).
3. **Singly exponential generator bound**: deduplicating a minimal extremal-ray generating set by support yields a finite generating set $E$ of $\Lambda_D(A)$ injected into nonempty subsets of $M$ of size at most $|D| + 1$, giving $|E| \le \sum_{k=1}^{|D|+1} \binom{|M|}{k}$ (`PaperLib.Optimization.FourierMotzkin.exists_finset_generators_projectionCone`).

**Main definitions**

- `PaperLib.Optimization.FourierMotzkin.projectionCone`: the Fourier--Motzkin projection cone $\Lambda_D(A)$ as a `PointedCone K (M → K)`.

**Main results**

- `PaperLib.Optimization.FourierMotzkin.projectionCone_def`: carrier equality for `projectionCone A D`.
- `PaperLib.Optimization.FourierMotzkin.mem_projectionCone_iff`: membership characterization for `projectionCone A D`.
- `PaperLib.Optimization.FourierMotzkin.projectionCone_salient`: salience of `projectionCone A D`.
- `PaperLib.Optimization.FourierMotzkin.projectionCone_fg`: finite generation of `projectionCone A D`.
- `PaperLib.Optimization.FourierMotzkin.card_support_le_of_isFaceOf_projectionCone`: every nonzero extremal ray generator of `projectionCone A D` has support size at most `D.card + 1`.
- `PaperLib.Optimization.FourierMotzkin.exists_pos_smul_eq_of_isFaceOf_projectionCone`: two nonzero extremal ray generators with the same support are positive scalar multiples of each other.
- `PaperLib.Optimization.FourierMotzkin.exists_finset_generators_projectionCone`: singly exponential bound on a finite generating set of `projectionCone A D`.

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Dantzig & Curtis Eaves 1973](https://doi.org/10.1016/0097-3165(73)90004-6), *Fourier-Motzkin elimination and its dual*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Jing, Moreno-Maza & Talaashrafi 2020](https://doi.org/10.1007/978-3-030-60026-6_16), *Complexity Estimates for Fourier-Motzkin Elimination*


### Redundancy Removal in Fourier--Motzkin Elimination: LP Pruning and Imbert's Theorem

`PaperLib.Optimization.LinearProgramming.FourierMotzkin.Redundancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/FourierMotzkin/Redundancy.lean) · 51 public theorems · 12 definitions · 1,422 lines

This module formalizes two classical redundancy-removal mechanisms for finite systems of linear inequalities under Fourier--Motzkin elimination over a linearly ordered field $\mathbb{K}$:

1. **Sequential linear-programming pruning** (`PaperLib.Optimization.FourierMotzkin.lpPrune`): scans an ordered system of inequalities, dropping each inequality semantically implied by the remaining kept and unvisited inequalities. We prove solution-set preservation, irredundancy of the pruned output, sublist inclusion, and fixed-point invariance on irredundant systems.
2. **Imbert's derivation metadata and pruning criterion**: tracks the root history $H_i$ (`PaperLib.Optimization.FourierMotzkin.DerivedInequality.history`), explicitly eliminated variable set $E_i$ (`PaperLib.Optimization.FourierMotzkin.DerivedInequality.explicitVars`), and implicitly eliminated variable set $I_i$ (`PaperLib.Optimization.FourierMotzkin.implicitVars`), defining Imbert's criterion (`PaperLib.Optimization.FourierMotzkin.SatisfiesImbert`) and step-by-step Imbert-pruned elimination (`PaperLib.Optimization.FourierMotzkin.elimImbertList`).
3. **Imbert's redundancy theorem**: establishes history-restricted equivalence between Imbert-pruned and unpruned elimination by projection-cone extremal-ray generation, yielding both unpruned redundancy of any Imbert-violating row and global soundness of step-by-step Imbert pruning.

**Main definitions**

- `PaperLib.Optimization.FourierMotzkin.lpPruneAux`, `PaperLib.Optimization.FourierMotzkin.lpPrune`
- `PaperLib.Optimization.FourierMotzkin.DerivedInequality`, `PaperLib.Optimization.FourierMotzkin.initDerived`, `PaperLib.Optimization.FourierMotzkin.implicitVars`, `PaperLib.Optimization.FourierMotzkin.SatisfiesImbert`
- `PaperLib.Optimization.FourierMotzkin.elimDerivedStep`, `PaperLib.Optimization.FourierMotzkin.elimDerivedList`, `PaperLib.Optimization.FourierMotzkin.imbertFilter`, `PaperLib.Optimization.FourierMotzkin.elimImbertStep`, `PaperLib.Optimization.FourierMotzkin.elimImbertAux`, `PaperLib.Optimization.FourierMotzkin.elimImbertList`

**Main results**

- `PaperLib.Optimization.FourierMotzkin.solutionSet_lpPruneAux`, `PaperLib.Optimization.FourierMotzkin.solutionSet_lpPrune`, `PaperLib.Optimization.FourierMotzkin.irredundant_lpPrune`, `PaperLib.Optimization.FourierMotzkin.lpPrune_sublist`, `PaperLib.Optimization.FourierMotzkin.length_lpPrune_le`, `PaperLib.Optimization.FourierMotzkin.lpPrune_eq_self_of_irredundant`
- `PaperLib.Optimization.FourierMotzkin.filter_history_elimDerivedStep`, `PaperLib.Optimization.FourierMotzkin.filter_history_elimDerivedList`, `PaperLib.Optimization.FourierMotzkin.nonnegCombIneq_holds`, `PaperLib.Optimization.FourierMotzkin.exists_nonnegCombIneq_of_mem_elimDerivedList`, `PaperLib.Optimization.FourierMotzkin.mem_elimDerivedList_of_mem_elimImbertList`, `PaperLib.Optimization.FourierMotzkin.exists_nonnegCombIneq_of_mem_elimImbertList`
- `PaperLib.Optimization.FourierMotzkin.solutionSet_elimImbertList_restrict_eq`, `PaperLib.Optimization.FourierMotzkin.impliedBy_eraseIdx_of_not_satisfiesImbert`, `PaperLib.Optimization.FourierMotzkin.solutionSet_elimImbertList_eq`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Dantzig & Curtis Eaves 1973](https://doi.org/10.1016/0097-3165(73)90004-6), *Fourier-Motzkin elimination and its dual*; [Zhen, den Hertog & Sim 2018](https://doi.org/10.1287/opre.2017.1714), *Adjustable Robust Optimization via Fourier–Motzkin Elimination*; [Jing, Moreno-Maza & Talaashrafi 2020](https://doi.org/10.1007/978-3-030-60026-6_16), *Complexity Estimates for Fourier-Motzkin Elimination*


### Singly Exponential Projection Complexity of Fourier--Motzkin Elimination

`PaperLib.Optimization.LinearProgramming.FourierMotzkin.SupportBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/FourierMotzkin/SupportBound.lean) · 24 public theorems · 5 definitions · 1,022 lines

While unpruned Fourier--Motzkin elimination can produce doubly exponentially many inequalities, a polyhedron defined by $m$ linear inequalities in $V$ projected onto $V \setminus D$ admits an exact description of singly exponential size at most $\sum_{k=1}^{|D|+1} \binom{m}{k}$, and every full-dimensional irredundant description of the projection satisfies this bound.

**Main definitions**

- `PaperLib.Optimization.FourierMotzkin.systemMatrix`, `PaperLib.Optimization.FourierMotzkin.systemRhs`: matrix presentation of a finite linear inequality list `S`.
- `PaperLib.Optimization.FourierMotzkin.nonnegCombIneq`: row-combination inequality formed from `S` and a multiplier vector `lam`.
- `PaperLib.Optimization.FourierMotzkin.liftIneq`, `PaperLib.Optimization.FourierMotzkin.restrictIneq`: coordinate lift and restriction between `V` and `{v : V // v ∉ D}`.

**Main results**

- `PaperLib.Optimization.FourierMotzkin.mulVec_systemMatrix_le_systemRhs_iff`: matrix-vector characterization of `solutionSet S`.
- `PaperLib.Optimization.FourierMotzkin.nonnegCombIneq_impliedBy`, `PaperLib.Optimization.FourierMotzkin.impliedBy_image_dropCoords_iff`: validity of nonnegative row combinations and lifted inequalities under coordinate projection.
- `PaperLib.Optimization.FourierMotzkin.exists_comb_card_support_le_of_impliedBy`: decomposition of any eliminated-variable-free valid inequality into a nonnegative combination of at most $\sum_{k=1}^{|D|+1} \binom{|S|}{k}$ extremal projection-cone combinations of support size at most $|D| + 1$.
- `PaperLib.Optimization.FourierMotzkin.exists_projection_system_card_le`: existence of a projected inequality list `P_sys` defining `dropCoords D '' solutionSet S` with length at most $\sum_{k=1}^{|D|+1} \binom{|S|}{k}$.
- `PaperLib.Optimization.FourierMotzkin.length_le_of_irredundant_affineSpan_eq_top`: any irredundant system `Q` defining a full-dimensional projection `dropCoords D '' solutionSet S` satisfies `Q.length ≤ ∑ k ∈ Finset.Icc 1 (D.card + 1), Nat.choose S.length k`.

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Dantzig & Curtis Eaves 1973](https://doi.org/10.1016/0097-3165(73)90004-6), *Fourier-Motzkin elimination and its dual*; [Jing, Moreno-Maza & Talaashrafi 2020](https://doi.org/10.1007/978-3-030-60026-6_16), *Complexity Estimates for Fourier-Motzkin Elimination*; [Zhen, den Hertog & Sim 2018](https://doi.org/10.1287/opre.2017.1714), *Adjustable Robust Optimization via Fourier–Motzkin Elimination*


