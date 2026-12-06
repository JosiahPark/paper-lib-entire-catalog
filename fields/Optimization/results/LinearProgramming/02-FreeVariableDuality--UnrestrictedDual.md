# Linear Programming — FreeVariableDuality – UnrestrictedDual

Area `PaperLib.Optimization.LinearProgramming` of DeepMind's PaperLib: 91 modules, 3,765 public theorems, 937 definitions. This file is part 2 of 2 (45 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FreeVariableDuality` | 70 | Free-Variable Inequality Linear Programming, Strong Duality, and Active Extreme Bases |
| `HoffmanBound` | 18 | Closed Halfspaces, Polyhedral Intersections, and Hoffman's Error Bound |
| `IndexAggregation` | 60 | Conservative Index-Aggregation Operators and Partition-Overlap Matrices |
| `MatrixMultLP` | 34 | Box-Constrained Linear Programming and Two-Bank Real-RAM Encodings |
| `MatrixMultPillar` | 2 | Linear Program Solving in Matrix Multiplication Time (Pillar) |
| `MdpSimplex` | 15 | Equivalence of MDP Policy Iteration and the Simplex Method |
| `MixedForm` | 54 | Mixed Equality--Inequality Linear Programming Duality and Bilevel Reformulation |
| `MixedRationalLP` | 17 | Mixed Strict and Non-Strict Rational Linear Programming |
| `MotzkinAlternative` | 9 | Motzkin's Theorem of the Alternative |
| `MultiParametricLinear` | 45 | Right-Hand-Side Multi-Parametric Linear Programming |
| `NormalEquations` | 103 | Linear Programming Normal Equations, Dense-Column Fill-In, and Solver Portfolios |
| `Parametric` | 6 | Multi-Parametric Linear Programming: Optimal-Solution Graph and Critical Regions |
| `ParametricLP` | 75 | Multiparametric Linear Programming: Active-Set Sensitivity and Critical Regions |
| `ParametricRHS` | 19 | Parametric Right-Hand-Side Linear Programming and Piecewise-Affine Value Functions |
| `ParametricRHSBreakpoints` | 4 | One-Dimensional Non-Increasing Piecewise-Affine Breakpoints |
| `ParametricRhs` | 16 | Parametric Right-Hand-Side Linear Programming |
| `ParametricSensitivity` | 27 | Parametric Linear and Convex Matrix-Perturbation Sensitivity |
| `ParametricSubgradient` | 55 | Parametric Right-Hand-Side Linear Programming Value Functions and Supergradients |
| `PivotDictionary` | 73 | Simplex Pivot Dictionaries, Solution Invariance, and the Pivot Involution |
| `PolyhedralVertex` | 22 | Line-Free Matrix Polyhedra and Extreme-Point LP Attainment |
| `RankLemma` | 8 | Polyhedral Rank Lemma for Extreme Points |
| `RationalEllipsoid` | 21 | Finite-Precision Rational Central-Cut Ellipsoid Method |
| `RationalEllipsoidRun` | 7 | Bounded Finite-Precision Rational Ellipsoid Runner |
| `RhsSensitivity` | 32 | Right-Hand-Side Sensitivity for Linear Programs: Uniform Hoffman and Mangasarian–Shiau Bounds |
| `RobustDuality` | 80 | Matrix Polyhedra, Vectorization, and Robust Linear Programming Duality |
| `RobustFeasibility` | 37 | Radius of Robust Feasibility for Uncertain Linear Inequality Systems |
| `RoundedEllipsoidStep` | 5 | Fixed-Precision Dyadic Rounding of Khachiyan's Ellipsoid Step |
| `SensitivityStrata` | 55 | Polyhedral Sensitivity Sign Strata and Piecewise Closed-Form LP Optima |
| `SimplexMethod` | 67 | Basis Theory, Pivot Directions, and Classical Pivot Rules for the Simplex Method |
| `SparseAggregation` | 75 | Sparse Row Aggregation, Weighted $\ell_0$/$\ell_1$ Formulations, and LP Attainment |
| `SparseCoveringSolver/BaseSolver` | 7 | Unconditional Base-Case Sparse Covering Solver and Sharpness Obstructions |
| `SparseCoveringSolver/Basic` | 39 | Sparse Covering Linear Programs: Carrier, Attainment, and Real-RAM Encoding |
| `SparseCoveringSolver/SingleConstraint` | 5 | Single-Constraint Sparse Covering Solver on a Two-Bank Real-RAM |
| `SparseCoveringSolver/SolverPillar` | 1 | Width-Independent Sparse Covering Linear Program Solver |
| `StandardForm` | 94 | Standard-Form Linear Programming, Central Path, and Inexact Primal–Dual Bounds |
| `StorageDispatch/Aggregation` | 53 | Disaggregation and Temporal Aggregation for Storage Co-Scheduling |
| `StorageDispatch/Duality` | 4 | Strong KKT Duality and Multi-Period Witnesses for Storage Co-Scheduling |
| `StorageDispatch/ExactAggregation` | 17 | Active Constraint Sets and Dual-Preserving Exact Aggregation |
| `StorageDispatch/Submodel` | 99 | Time-Coupled Energy Storage Co-Scheduling Linear Programs |
| `StrictComplementarity` | 73 | Polyhedral Implicit Equalities, Relative Interiors, and Goldman–Tucker Strict Complementarity |
| `StrongDuality` | 49 | Strong Linear Programming Duality in Standard and Inequality Forms |
| `Transportation` | 51 | Balanced Transportation Linear Programming, Total Unimodularity, and Monge Matrices |
| `TuckerDuality` | 27 | Tucker's Skew-Symmetric Duality Theorem and Homogeneous Alternatives |
| `TwoLevelLP` | 17 | Two-Level Lexicographic Linear Programming, Basis Containment, and Piecewise Affinity |
| `UnrestrictedDual` | 63 | Unrestricted-Variable Inequality Linear Programming Duality |

### Free-Variable Inequality Linear Programming, Strong Duality, and Active Extreme Bases

`PaperLib.Optimization.LinearProgramming.FreeVariableDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/FreeVariableDuality.lean) · 70 public theorems · 10 definitions · 1,282 lines

This module develops duality, complementary slackness, polyhedral optimal-face geometry, and active extreme-point basis structure for inequality-form linear programs with free decision variables $\min \{c^\top x \mid A x \ge b\}$ ($x \in K^n$) and their equality-constrained duals $\max \{b^\top y \mid A^\top y = c,\; y \ge 0\}$ ($y \in K^m$):

1. **Feasibility, optimality, and strict conic hull**: `IsFreeIneqPrimalFeasible`, `IsFreeIneqPrimalOptimal`, `IsFreeIneqDualFeasible`, `IsFreeIneqDualOptimal`, `freeIneqFeasibleSet`, `freeIneqOptSet`, and `strictConicHull`, with `_def`, `@[simp, grind =]` characterization, and projection APIs.
2. **Polyhedral bridges, algebraic duality, and strong duality**: identification of `freeIneqFeasibleSet A b` with `(-A).halfspacePolyhedron (-b)` and `Optimization.LatticeFree.halfspaceInter`, weak duality over ordered commutative semirings, complementary slackness, exact bijection with standard-form LP `(Aᵀ, c, -b)`, and unconditional strong duality over arbitrary linearly ordered fields `K` (plus real `sInf`/`sSup` identities).
3. **Compact polyhedral optimal faces and Bauer maximization**: for nonempty bounded `freeIneqFeasibleSet A b` over `ℝ`, every optimal set `freeIneqOptSet A b c` is a nonempty compact polyhedral face equal to the convex hull of its extreme points, and any convex function attains its maximum over `freeIneqOptSet A b c` at an extreme point of `freeIneqFeasibleSet A b`.
4. **Active extreme bases, strict conic perturbation, and row lower bound**: without nondegeneracy assumptions, every extreme point `x` paired with an active nonnegative representation `Aᵀ *ᵥ y = c` admits a cardinality-`n` linearly independent active row basis `I : Finset m` supporting a nonnegative dual vector `μ` for `c` (in particular for any optimal extreme point), strict conic combinations over such a basis admit `L¹`-unit perturbations making `x` the unique optimal solution, and every nonempty bounded free-variable polyhedron in `n → ℝ` with `Nonempty n` has at least `Fintype.card n + 1` inequality constraints.
5. **Nontrivial `Fin 2` witnesses**: positive and negative witnesses on `Fin 2 → ℝ`.

**Main declarations**

- `LinearProgramming.IsFreeIneqPrimalFeasible`, `LinearProgramming.IsFreeIneqPrimalOptimal`, `LinearProgramming.IsFreeIneqDualFeasible`, `LinearProgramming.IsFreeIneqDualOptimal`, `LinearProgramming.freeIneqFeasibleSet`, `LinearProgramming.freeIneqOptSet`, `LinearProgramming.strictConicHull`.
- `LinearProgramming.freeIneqFeasibleSet_eq_halfspacePolyhedron`, `LinearProgramming.freeIneqFeasibleSet_eq_halfspaceInter_neg`, `LinearProgramming.convex_freeIneqFeasibleSet`, `LinearProgramming.isClosed_freeIneqFeasibleSet`.
- `LinearProgramming.freeIneq_weak_duality`, `LinearProgramming.freeIneq_primalObj_sub_dualObj_eq`, `LinearProgramming.freeIneq_complementary_slackness_iff`, `LinearProgramming.exists_isFreeIneqDualFeasible_of_isFreeIneqPrimalOptimal`, `LinearProgramming.exists_isFreeIneqDualOptimal_of_isFreeIneqPrimalOptimal`, `LinearProgramming.exists_isFreeIneqPrimalFeasible_of_isFreeIneqDualOptimal`, `LinearProgramming.exists_isFreeIneqPrimalOptimal_of_isFreeIneqDualOptimal`, `LinearProgramming.isFreeIneqPrimalOptimal_iff_exists_isFreeIneqDualFeasible_eq`, `LinearProgramming.exists_isFreeIneqPrimalOptimal_and_isFreeIneqDualOptimal_of_feasible`, `LinearProgramming.exists_isFreeIneqPrimalOptimal_and_isFreeIneqDualOptimal_of_bddBelow`, `LinearProgramming.sInf_freeIneqPrimalObj_eq_sSup_freeIneqDualObj_of_feasible`.
- `LinearProgramming.isCompactPolyhedron_freeIneqFeasibleSet`, `LinearProgramming.isFace_freeIneqOptSet`, `LinearProgramming.isCompactPolyhedron_freeIneqOptSet`, `LinearProgramming.exists_isExtreme_and_isMaxOn_freeIneqOptSet_of_convexOn`.
- `LinearProgramming.exists_basis_active_of_mem_extremePoints`, `LinearProgramming.exists_basis_active_and_nonneg_mulVec_of_isExtreme`, `LinearProgramming.exists_basis_active_and_dual_of_mem_extremePoints_optSet`, `LinearProgramming.exists_strictPos_mulVec_of_basis_active`, `LinearProgramming.exists_unitL1_strictPos_mulVec_of_basis_active`, `LinearProgramming.freeIneqOptSet_eq_singleton_of_strictConicHull_basis`, `LinearProgramming.card_add_one_le_rows_of_nonempty_isBounded`.

**Literature-linked results**

- *theorem, close match* — Proves unconditional strong duality and complementary slackness for free-variable inequality LPs, face and Minkowski-Caratheodory structure of optimal sets, and active-row basis characterizations at optimal extreme points. (70 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Closed Halfspaces, Polyhedral Intersections, and Hoffman's Error Bound

`PaperLib.Optimization.LinearProgramming.HoffmanBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/HoffmanBound.lean) · 18 public theorems · 3 definitions · 574 lines

This module formalizes closed affine halfspaces and finite polyhedral intersections in real inner product spaces together with Hoffman's polyhedral error bound (Hoffman, 1952) in finite-dimensional real Hilbert spaces under standard Lean axioms:

1. **Halfspaces and polyhedral intersections**: closed halfspaces `Optimization.halfspace a b = {x | ⟪a, x⟫_ℝ - b ≤ 0}`, closedness, convexity, nonemptiness for `a ≠ 0`, exact distance `Metric.infDist x (halfspace a b) = max (⟪a, x⟫_ℝ - b) 0 / ‖a‖`, and intersections `Optimization.halfspaceInter a b = ⋂ i, halfspace (a i) (b i)`.
2. **Hoffman's polyhedral error bound**: for any finite family `a : ι → E` in a finite-dimensional real inner product space `E`, there exist constants `c > 0` and `β > 0` depending only on `a` (independent of `b : ι → ℝ`) such that whenever `halfspaceInter a b` is nonempty, every `x : E` satisfies `Metric.infDist x (halfspaceInter a b) ≤ c * ∑ i, max (⟪a i, x⟫_ℝ - b i) 0` and `Metric.infDist x (halfspaceInter a b) ≤ β * ∑ i, Metric.infDist x (halfspace (a i) (b i))`.
3. **Sharpness and boundary witnesses in `ℝ²`**: acute planar wedges parameterized by `ε > 0` forcing any Hoffman distance constant `β` (including `hoffmanConst`) to satisfy `1 / ε ≤ β`, and an inconsistent pair of nonempty parallel halfspaces whose intersection is empty.

**Main declarations**

- `Optimization.halfspace`, `Optimization.halfspace_def`, `Optimization.mem_halfspace_iff`, `Optimization.isClosed_halfspace`, `Optimization.convex_halfspace`, `Optimization.nonempty_halfspace`, `Optimization.infDist_halfspace_eq`.
- `Optimization.halfspaceInter`, `Optimization.halfspaceInter_def`, `Optimization.mem_halfspaceInter_iff`, `Optimization.isClosed_halfspaceInter`, `Optimization.convex_halfspaceInter`.
- `Optimization.exists_hoffman_residual_bound`, `Optimization.exists_hoffman_infDist_bound`, `Optimization.hoffmanConst`, `Optimization.hoffmanConst_def`, `Optimization.hoffmanConst_pos`, `Optimization.infDist_halfspaceInter_le_hoffmanConst_mul_sum`.
- `Optimization.one_div_le_of_planar_wedge_infDist_bound`, `Optimization.one_div_le_hoffmanConst_planar_wedge`, `Optimization.halfspaceInter_inconsistent_planar_eq_empty`.

**Literature-linked results**

- *theorem, close match* — Proves exact Euclidean distance formulas to single halfspaces, Hoffman's global polyhedral residual error bound in finite-dimensional Hilbert spaces, and planar small-angle conditioning lower bounds. (18 declarations; Hoffman 1952)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*


### Conservative Index-Aggregation Operators and Partition-Overlap Matrices

`PaperLib.Optimization.LinearProgramming.IndexAggregation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/IndexAggregation.lean) · 60 public theorems · 8 definitions · 645 lines

Reusable optimization infrastructure for positive-support matrix aggregation operators, conservative (column-stochastic) index-aggregation matrices, and canonical partition-overlap matrices built over `Mathlib` matrices and `Optimization.exactOverlapFraction`.

**Main declarations**

- **Positive-support index sets**: `PaperLib.Optimization.aggRowSupport`, `PaperLib.Optimization.aggColSupport`, `PaperLib.Optimization.aggActivePairs`, `PaperLib.Optimization.mem_aggRowSupport`, `PaperLib.Optimization.mem_aggColSupport`, `PaperLib.Optimization.mem_aggActivePairs`, `PaperLib.Optimization.mem_aggRowSupport_iff_mem_aggColSupport`, `PaperLib.Optimization.aggRowSupport_transpose`, `PaperLib.Optimization.aggColSupport_transpose`.
- **Filtered aggregation operators**: `PaperLib.Optimization.aggRow`, `PaperLib.Optimization.aggCol`, algebraic linearity (`PaperLib.Optimization.aggRow_zero`, `PaperLib.Optimization.aggCol_zero`, `PaperLib.Optimization.aggRow_add`, `PaperLib.Optimization.aggCol_add`, `PaperLib.Optimization.aggRow_sub`, `PaperLib.Optimization.aggCol_sub`, `PaperLib.Optimization.aggRow_neg`, `PaperLib.Optimization.aggCol_neg`, `PaperLib.Optimization.aggRow_smul`, `PaperLib.Optimization.aggCol_smul`), order preservation (`PaperLib.Optimization.aggRow_nonneg`, `PaperLib.Optimization.aggCol_nonneg`, `PaperLib.Optimization.aggRow_mono`, `PaperLib.Optimization.aggCol_mono`), bridges to `Matrix.mulVec` and `Matrix.vecMul` (`PaperLib.Optimization.aggRow_eq_mulVec`, `PaperLib.Optimization.aggCol_eq_vecMul`), superset filter invariance (`PaperLib.Optimization.sum_filter_pos_eq_aggRow`), and the adjoint pairing identity (`PaperLib.Optimization.sum_mul_aggRow_eq_sum_aggCol_mul`).
- **Conservative index-aggregation matrices**: `PaperLib.Optimization.IsConservativeAgg`, `PaperLib.Optimization.IsConservativeAgg.nonneg`, `PaperLib.Optimization.IsConservativeAgg.colSum_eq_one`, `PaperLib.Optimization.IsConservativeAgg.le_one`, `PaperLib.Optimization.sum_aggRow_eq_sum_of_isConservativeAgg`, `PaperLib.Optimization.sum_rowSum_eq_card_of_isConservativeAgg`, `PaperLib.Optimization.aggCol_one_of_isConservativeAgg`, `PaperLib.Optimization.convex_isConservativeAgg`, `PaperLib.Optimization.IsConservativeAgg.mul`, `PaperLib.Optimization.isConservativeAgg_one`.
- **Canonical partition-overlap matrices and uniform grids**: `PaperLib.Optimization.partitionOverlapMatrix`, `PaperLib.Optimization.partitionOverlapMatrix_nonneg`, `PaperLib.Optimization.partitionOverlapMatrix_le_one`, `PaperLib.Optimization.isConservativeAgg_partitionOverlapMatrix`, `PaperLib.Optimization.sum_aggRow_partitionOverlapMatrix`, `PaperLib.Optimization.uniformPartition`, `PaperLib.Optimization.uniformPartition_strictMono`, `PaperLib.Optimization.uniformPartition_mono`, `PaperLib.Optimization.uniformPartition_zero`, `PaperLib.Optimization.uniformPartition_last`, `PaperLib.Optimization.isConservativeAgg_partitionOverlapMatrix_uniform`.
- **Non-vacuity and sharpness witnesses**: private exact `3 × 4` inhomogeneous uniform partition-overlap matrix witness, non-unit column sum failure (`PaperLib.Optimization.not_isConservativeAgg_const_one`), negative-entry column-sum-one failure (`PaperLib.Optimization.not_isConservativeAgg_neg_entry`), and horizon-coverage sharpness (`PaperLib.Optimization.sharpness_partitionOverlap_uncovered`).

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Sinkhorn 1964](https://doi.org/10.1214/aoms/1177703591), *A Relationship Between Arbitrary Positive Matrices and Doubly Stochastic Matrices*


### Box-Constrained Linear Programming and Two-Bank Real-RAM Encodings

`PaperLib.Optimization.LinearProgramming.MatrixMultLP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/MatrixMultLP.lean) · 34 public theorems · 21 definitions · 1,108 lines

Flags: 1 formalization caveat

This module formalizes box-constrained linear programming (`BoxLP`), its canonical two-bank Real-RAM memory encoding (`encodeBoxLP`) and vector output decoding (`decodeVector`), compactness and optimal-value attainment under standard Lean axioms, finite-index transport (`transportBoxLP`), an unconditional linear-time Real-RAM solver (`zeroBaseProg`) for instances with $b \le 0$ and $c \ge 0$, and sharpness obstructions for feasibility, approximate-feasibility objective shift, and dimension dependence. All declarations in this module are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.LinearProgramming.BoxLP`, `PaperLib.Optimization.LinearProgramming.BoxLP.ambientDim`, `PaperLib.Optimization.LinearProgramming.BoxLP.feasibleSet`, `PaperLib.Optimization.LinearProgramming.BoxLP.approxFeasibleSet`, `PaperLib.Optimization.LinearProgramming.BoxLP.IsAdmissible`, `PaperLib.Optimization.LinearProgramming.BoxLP.optVal`: box-constrained linear programs, feasibility and $\delta$-approximate feasibility, admissibility, and optimal value.
- `PaperLib.Optimization.LinearProgramming.encodeBoxLP`, `PaperLib.Optimization.LinearProgramming.decodeVector`: canonical two-bank Real-RAM memory encoding and $n$-dimensional real output vector decoding.
- `PaperLib.Optimization.LinearProgramming.AdmissibleLPInstance`, `PaperLib.Optimization.LinearProgramming.encodeAdmissibleLP`, `PaperLib.Optimization.LinearProgramming.vectorOutputSpec`, `PaperLib.Optimization.LinearProgramming.lpStepBudget`, `PaperLib.Optimization.LinearProgramming.transportBoxLP`, `PaperLib.Optimization.LinearProgramming.zeroBaseProg`, `PaperLib.Optimization.LinearProgramming.idBoxLP`.

**Main results**

- `PaperLib.Optimization.LinearProgramming.BoxLP.isCompact_feasibleSet`, `PaperLib.Optimization.LinearProgramming.BoxLP.exists_isMinOn_optVal`, `PaperLib.Optimization.LinearProgramming.BoxLP.IsAdmissible.complexity_pos_bounds`: compactness, objective bounds, attainment of $\mathrm{OPT}$, and parameter lower bounds.
- `PaperLib.Optimization.LinearProgramming.eq_of_encodeBoxLP_eq`: injectivity of the canonical two-bank LP encoding on instances with $m, n \ge 1$.
- `PaperLib.Optimization.LinearProgramming.transportBoxLP_ambientDim`, `PaperLib.Optimization.LinearProgramming.transportBoxLP_optVal`: index-transport identities over arbitrary finite types.
- `PaperLib.Optimization.LinearProgramming.zeroBaseProg_correct`: unconditional $O(n)$-step Real-RAM solver for $b \le 0$, $c \ge 0$ proved under standard Lean axioms.
- `PaperLib.Optimization.LinearProgramming.idBoxLP_steps_lower_bound`, `PaperLib.Optimization.LinearProgramming.not_exists_dimension_independent_boxLP_solver`: dimension-dependence lower bound and impossibility of dimension-independent solvers under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Compactness, objective bounds, OPT attainment, parameter bounds, canonical encoding readback/injectivity, finite-index transport lemmas, unconditional O(n) base-case solver, and dimension-dependence sharpness theorems proved under standard Lean axioms. (34 declarations; Schrijver 1986; Preparata & Shamos 1985)

**Sources**: Schrijver 1986, *Theory of Linear and Integer Programming*; [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Lee & Sidford 2014](https://doi.org/10.1109/focs.2014.52), *Path Finding Methods for Linear Programming: Solving Linear Programs in O(sqrt(rank)) Iterations and Faster Algorithms for Maximum Flow*; [Preparata & Shamos 1985](https://doi.org/10.1007/978-1-4612-1098-6), *Computational Geometry: An Introduction*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*


### Linear Program Solving in Matrix Multiplication Time (Pillar)

`PaperLib.Optimization.LinearProgramming.MatrixMultPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/MatrixMultPillar.lean) · 2 public theorems · 0 definitions · 213 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module isolates the peer-reviewed `megatheorem` for deterministic box-constrained linear program solving in matrix multiplication time on a two-bank Real-RAM (`matrixMultTime_boxLP_solver`), together with its `@[megatheorem_corollary]` consequences (`matrixMultTime_boxLP_computableInTime` and `matrixMultTime_boxLP_solver_equiv`) over the pure standard-Lean-axiom carriers in `PaperLib.Optimization.LinearProgramming.MatrixMultLP`.

**Megatheorems (literature results taken as axioms)**

- `matrixMultTime_boxLP_solver` — Deterministic Box-Constrained Linear Program Solving in Matrix Multiplication Time [Lee & Sidford 2014; Wright 1997]

**Main results**

- `PaperLib.Optimization.LinearProgramming.matrixMultTime_boxLP_solver`: deterministic matrix-multiplication-time Real-RAM LP solver (`megatheorem`).
- `PaperLib.Optimization.LinearProgramming.matrixMultTime_boxLP_computableInTime`: asymptotic `RealRAM.ComputableInTime` formulation (`@[megatheorem_corollary]`).
- `PaperLib.Optimization.LinearProgramming.matrixMultTime_boxLP_solver_equiv`: universe-polymorphic transfer to arbitrary finite constraint and variable index types (`@[megatheorem_corollary]`).

**Literature-linked results**

- *theorem, related* — Peer-reviewed megatheorem matrixMultTime_boxLP_solver (and @[megatheorem_corollary] consequences matrixMultTime_boxLP_computableInTime and matrixMultTime_boxLP_solver_equiv): deterministic box-constrained LP solver in O(d^{2.373} (log_2(R/delta) + 1)^2) two-bank Real-RAM steps combining M. B. Cohen, Y. T. Lee, and Z. Song (STOC 2019, doi:10.1145/3313276.3316303; J. ACM 68(1), 2021, doi:10.1145/3424305, arXiv:1810.07896), J. van den Brand (SODA 2020, doi:10.1137/1.9781611975994.19, ISBN 978-1-61197-599-4, arXiv:1910.11957), and J. Alman and V. Vassilevska Williams (SODA 2021, doi:10.1137/1.9781611976465.32, ISBN 978-1-61197-646-5, arXiv:2010.05846), building on Wright (1997) and Lee-Sidford (2014). (3 declarations; Lee & Sidford 2014; Wright 1997)

**Sources**: Schrijver 1986, *Theory of Linear and Integer Programming*; [Lee & Sidford 2014](https://doi.org/10.1109/focs.2014.52), *Path Finding Methods for Linear Programming: Solving Linear Programs in O(sqrt(rank)) Iterations and Faster Algorithms for Maximum Flow*; [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*


### Equivalence of MDP Policy Iteration and the Simplex Method

`PaperLib.Optimization.LinearProgramming.MdpSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/MdpSimplex.lean) · 15 public theorems · 8 definitions · 907 lines

This module formalizes the classical correspondence between positional policies of a finite absorbing Markov Decision Process and basic feasible dictionaries of its primal occupation-measure Linear Program ([Puterman1994], [Hansen2012], [FearnleySavani2015]), using the simplex dictionaries and Bland / Dantzig pivoting rules of `CslibFrontier.Algorithms.Lean.Simplex`.

**Main definitions**

- `PaperLib.Optimization.LinearProgramming.NonSink`: non-sink states of a `AbsorbingMDP`.
- `PaperLib.Optimization.LinearProgramming.ActionVar`: state-action variables `Σ s : NonSink M, A s`.
- `PaperLib.Optimization.LinearProgramming.mdpMatrix`, `PaperLib.Optimization.LinearProgramming.mdpRhs`, `PaperLib.Optimization.LinearProgramming.mdpObj`: the primal MDP LP `(J - P)ᵀ x = e`, `x ≥ 0`, `max cᵀ x`.
- `PaperLib.Optimization.LinearProgramming.policyDictionary`: the simplex dictionary associated with a proper positional policy `π`.

**Main results**

- `PaperLib.Optimization.LinearProgramming.policyDictionary_represents`: `policyDictionary M π` represents the primal MDP LP.
- `PaperLib.Optimization.LinearProgramming.policyDictionary_feasible`: `policyDictionary M π` is strictly feasible (`1 ≤ rhs i` for all basic `i`).
- `PaperLib.Optimization.LinearProgramming.policyDictionary_pivot_eq`: switching an improving action `a` at non-sink state `s` is the unique minimum-ratio pivot of `policyDictionary M π` and yields `policyDictionary M (Function.update π s a)`.
- `PaperLib.Optimization.LinearProgramming.blandStep_policyDictionary`: Bland's rule on `policyDictionary M π` chooses the smallest improving `(s, a)` and pivots to the updated policy.
- `PaperLib.Optimization.LinearProgramming.dantzigStep_policyDictionary`: Dantzig's rule on `policyDictionary M π` chooses the `(s, a)` maximizing `appeal π s a - val π s` and pivots to the updated policy.

**Sources**: [Fearnley & Savani 2015](https://doi.org/10.1145/2746539.2746558), *The Complexity of the Simplex Method*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*


### Mixed Equality--Inequality Linear Programming Duality and Bilevel Reformulation

`PaperLib.Optimization.LinearProgramming.MixedForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/MixedForm.lean) · 54 public theorems · 9 definitions · 1,022 lines

This module develops primal–dual linear programming theory for mixed equality- and inequality-constrained linear programs with sign-unrestricted primal variables $\min \{c^\top x : A_{\mathrm{eq}} x = b_{\mathrm{eq}},\; A_{\mathrm{ineq}} x \ge b_{\mathrm{ineq}}\}$ ($x \in K^n$) and dual $\max \{b_{\mathrm{eq}}^\top y_{\mathrm{eq}} + b_{\mathrm{ineq}}^\top y_{\mathrm{ineq}} : A_{\mathrm{eq}}^\top y_{\mathrm{eq}} + A_{\mathrm{ineq}}^\top y_{\mathrm{ineq}} = c,\; y_{\mathrm{ineq}} \ge 0\}$ ($y_{\mathrm{eq}} \in K^{m_1}$, $y_{\mathrm{ineq}} \in K^{m_2}$), together with single-level strong-duality reformulations of parametric bilevel mixed LPs:

1. **Primal–dual definitions and API**: mixed-form primal feasibility (`IsMixedLPPrimalFeasible`), primal optimality (`IsMixedLPPrimalOptimal`), dual feasibility (`IsMixedLPDualFeasible`), and dual optimality (`IsMixedLPDualOptimal`), with `_def`, `@[simp, grind =] _iff`, field projections, and pure-inequality / pure-equality specializations.
2. **Weak duality, gap identity, and complementary slackness**: weak duality over ordered commutative semirings (`mixedLP_weak_duality`), exact duality-gap identities over commutative rings (`mixedLP_primalObj_sub_dualObj_eq`, `mixedLP_primalObj_sub_dualObj_eq_of_feasible`), and complementary slackness characterizations (`mixedLP_complementary_slackness_iff`, `isMixedLPPrimalOptimal_of_complementary_slackness`, `isMixedLPDualOptimal_of_complementary_slackness`).
3. **Unconditional strong duality over linearly ordered fields**: block-row reduction to `UnrestrictedDual` via `Matrix.fromRows (Matrix.fromRows A_eq (-A_eq)) A_ineq` and `Sum.elim (Sum.elim b_eq (-b_eq)) b_ineq`, yielding universal lower-bound duality (`forall_le_dotProduct_iff_exists_isMixedLPDualFeasible`), primal/dual optimality transfer, zero-gap characterizations (`isMixedLPPrimalOptimal_iff_exists_isMixedLPDualFeasible_eq`, `isMixedLPDualOptimal_iff_exists_isMixedLPPrimalFeasible_eq`), simultaneous attainment from joint feasibility or boundedness below, and real `sInf`/`sSup` optimal-value identities.
4. **Parametric bilevel mixed-LP strong-duality reformulation**: exact equivalence between bilevel feasibility with a mixed-LP lower-level problem and single-level primal–dual zero-gap (or complementary-slackness) feasibility (`mixedLP_bilevel_feasible_iff_exists_strongDual`, `mixedLP_bilevel_feasible_iff_exists_kkt`), equality of upper-level objective images (`mixedLP_bilevel_objImage_eq_strongDual_objImage`), and real infimal-value equality (`sInf_mixedLP_bilevel_eq_sInf_strongDual`).
5. **Nontrivial `Fin 2` witnesses and hypothesis sharpness**: a coupled `Fin 2` mixed-LP strong-duality witness realizing strictly negative primal and equality-dual coordinates (`exists_mixedLPStrongDuality_neg_coord_witness_fin2`), and sharpness counterexamples showing that omitting `0 ≤ y_ineq i` breaks weak duality (`b_eq ⬝ᵥ y_eq + b_ineq ⬝ᵥ y_ineq > c ⬝ᵥ x`).

**Main declarations**

- `LinearProgramming.IsMixedLPPrimalFeasible`, `LinearProgramming.IsMixedLPPrimalOptimal`, `LinearProgramming.IsMixedLPDualFeasible`, `LinearProgramming.IsMixedLPDualOptimal`.
- `LinearProgramming.mixedLP_weak_duality`, `LinearProgramming.mixedLP_primalObj_sub_dualObj_eq`, `LinearProgramming.mixedLP_primalObj_sub_dualObj_eq_of_feasible`, `LinearProgramming.mixedLP_complementary_slackness_iff`, `LinearProgramming.isMixedLPPrimalOptimal_of_complementary_slackness`, `LinearProgramming.isMixedLPDualOptimal_of_complementary_slackness`.
- `LinearProgramming.exists_isMixedLPDualFeasible_le_dotProduct_of_forall_le`, `LinearProgramming.forall_le_dotProduct_iff_exists_isMixedLPDualFeasible`, `LinearProgramming.exists_isMixedLPDualFeasible_of_isMixedLPPrimalOptimal`, `LinearProgramming.exists_isMixedLPDualOptimal_of_isMixedLPPrimalOptimal`, `LinearProgramming.exists_isMixedLPPrimalFeasible_of_isMixedLPDualOptimal`, `LinearProgramming.exists_isMixedLPPrimalOptimal_of_isMixedLPDualOptimal`, `LinearProgramming.isMixedLPPrimalOptimal_iff_exists_isMixedLPDualFeasible_eq`, `LinearProgramming.isMixedLPDualOptimal_iff_exists_isMixedLPPrimalFeasible_eq`, `LinearProgramming.exists_isMixedLPPrimalOptimal_and_dualOptimal_of_feasible`, `LinearProgramming.exists_isMixedLPPrimalOptimal_and_dualOptimal_of_bddBelow`, `LinearProgramming.IsMixedLPPrimalOptimal.dotProduct_eq_sInf`, `LinearProgramming.IsMixedLPDualOptimal.dotProduct_eq_sSup`, `LinearProgramming.sInf_mixedLPPrimalObj_eq_sSup_mixedLPDualObj_of_feasible`, `LinearProgramming.sInf_mixedLPPrimalObj_eq_sSup_mixedLPDualObj_of_bddBelow`.
- `LinearProgramming.mixedLP_bilevel_feasible_iff_exists_strongDual`, `LinearProgramming.mixedLP_bilevel_feasible_iff_exists_kkt`, `LinearProgramming.mixedLP_bilevel_objImage_eq_strongDual_objImage`, `LinearProgramming.mixedLP_bilevel_image_eq_strongDual_image`, `LinearProgramming.sInf_mixedLP_bilevel_eq_sInf_strongDual`, `LinearProgramming.sInf_mixedLP_bilevel_image_eq_sInf_strongDual_image`.
- `LinearProgramming.exists_mixedLPStrongDuality_neg_coord_witness_fin2`, `LinearProgramming.exists_mixedLP_weak_duality_violation_of_neg_dualIneq_fin2`, `LinearProgramming.exists_mixedLP_weak_duality_violation_of_neg_dualIneq_fin2_rat`, `LinearProgramming.exists_mixedLP_weak_duality_violation_of_neg_dualIneq_fin2_real`.

**Literature-linked results**

- *theorem, close match* — Proves weak and unconditional strong duality and complementary slackness for mixed linear programs together with exact single-level strong-dual/KKT reformulations of optimistic bilevel LPs. (54 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Dantzig 1963](https://doi.org/10.7249/r366), *Linear Programming and Extensions*


### Mixed Strict and Non-Strict Rational Linear Programming

`PaperLib.Optimization.LinearProgramming.MixedRationalLP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/MixedRationalLP.lean) · 17 public theorems · 15 definitions · 822 lines

This module formalizes rational linear programs combining strict inequalities (`<`, `>`), weak inequalities (`≤`, `≥`), and equalities (`=`), proves the polynomial bit-size bound on rational solutions of feasible mixed linear programs via homogenization and basic solutions under standard Lean axioms, and establishes that mixed rational linear-programming feasibility lies in `NP`.

**Main definitions**

- `PaperLib.MixedRationalLP.Rel`: comparison relations `<`, `≤`, `=`, `≥`, `>` on `ℚ`.
- `PaperLib.MixedRationalLP.Constraint`: a rational linear constraint with coefficient list, comparison relation, and right-hand side bound.
- `PaperLib.MixedRationalLP.encConstraint`, `PaperLib.MixedRationalLP.encMixedLP`: binary encodings of constraints and mixed linear programs.
- `PaperLib.MixedRationalLP.MixedLPFeasibility`: the decision problem of feasibility of a finite system of mixed rational linear constraints.
- `PaperLib.MixedRationalLP.ratListSum`: exact polynomial-time summation of rational lists via common denominators.

**Main results**

- `PaperLib.MixedRationalLP.computableInPolyTime_ratListSum`: summing a list of encoded rationals is computable in polynomial time.
- `PaperLib.MixedRationalLP.exists_poly_size_solution`: every feasible mixed rational linear program admits a rational solution vector whose binary representation size is bounded by a fixed polynomial in the encoded size of the program.
- `PaperLib.MixedRationalLP.mem_NP`: `MixedLPFeasibility` belongs to `NP`.

**Sources**: [Korte & Vygen 2018](https://doi.org/10.1007/978-3-662-56039-6), *Combinatorial Optimization*; Schrijver 1986, *Theory of Linear and Integer Programming*


### Motzkin's Theorem of the Alternative

`PaperLib.Optimization.LinearProgramming.MotzkinAlternative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/MotzkinAlternative.lean) · 9 public theorems · 0 definitions · 451 lines

Classical homogeneous and inhomogeneous (affine) forms of Motzkin's theorem of the alternative for strict and non-strict finite systems of linear inequalities over linearly ordered fields and finite-dimensional real inner product spaces.

**Main declarations**

- `LinearProgramming.exists_forall_lt_zero_and_le_zero_iff`: homogeneous Motzkin theorem of the alternative over a linearly ordered field `K`.
- `LinearProgramming.exists_dual_of_not_exists_lt_zero_and_le_zero`: extracting dual multipliers $(\lambda, \mu) \ge 0$ with $\lambda \ne 0$ and $A^\top \lambda + C^\top \mu = 0$ from infeasibility of $Ax < 0, Cx \le 0$.
- `LinearProgramming.xor_exists_mulVec_lt_zero_and_le_zero`: exclusive-or form of homogeneous Motzkin's theorem.
- `LinearProgramming.exists_mulVec_add_lt_zero_and_le_zero_iff`: inhomogeneous (affine) Motzkin theorem of the alternative for $Ax + b < 0, Cx + d \le 0$ assuming feasibility of $Cx + d \le 0$.
- `LinearProgramming.exists_dual_of_not_exists_add_lt_zero_and_le_zero`: extracting affine Motzkin multipliers.
- `LinearProgramming.exists_nonneg_dual_sum_of_not_exists_inner_lt_zero_and_le_zero`, `LinearProgramming.exists_nonneg_dual_sum_of_not_exists_inner_add_lt_zero_and_le_zero`: homogeneous and inhomogeneous Motzkin alternatives in finite-dimensional real inner product spaces.
- `LinearProgramming.exists_homogeneous_motzkin_witness_fin2`, `LinearProgramming.exists_affine_motzkin_sharpness_witness`: non-vacuity and hypothesis sharpness witnesses showing necessity of the `C *ᵥ x₀ + d ≤ 0` feasibility assumption.

**Literature-linked results**

- *theorem, close match* — Proves homogeneous and inhomogeneous Motzkin theorems of the alternative over linearly ordered fields and real inner product spaces, together with planar witnesses. (9 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Right-Hand-Side Multi-Parametric Linear Programming

`PaperLib.Optimization.LinearProgramming.MultiParametricLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/MultiParametricLinear.lean) · 45 public theorems · 13 definitions · 1,027 lines

Flags: 1 formalization caveat

Foundational theory of right-hand-side multi-parametric linear programming ($\mathrm{MPLP}$) over finite-dimensional spaces: $$\min_{y \in K^n} \; a \cdot y \qquad \text{subject to} \qquad A y \le b + F \theta \qquad (\theta \in \Theta \subseteq K^p).$$

**Main declarations**

- `PaperLib.Optimization.mplpFeasible`, `PaperLib.Optimization.mplpFeasible_def`, `PaperLib.Optimization.mem_mplpFeasible_iff`, `PaperLib.Optimization.convex_mplpFeasible`, `PaperLib.Optimization.smul_add_smul_mem_mplpFeasible`.
- `PaperLib.Optimization.mplpDualFeasible`, `PaperLib.Optimization.mplpDualFeasible_def`, `PaperLib.Optimization.mem_mplpDualFeasible_iff`, `PaperLib.Optimization.mplp_weak_duality`, `PaperLib.Optimization.mplp_complementary_slackness_iff`.
- `PaperLib.Optimization.IsMplpOptimal`, `PaperLib.Optimization.isMplpOptimal_def`, `PaperLib.Optimization.isMplpOptimal_iff`, `PaperLib.Optimization.mplpOptSet`, `PaperLib.Optimization.mplpOptSet_def`, `PaperLib.Optimization.mem_mplpOptSet_iff`, `PaperLib.Optimization.convex_mplpOptSet`.
- `PaperLib.Optimization.mplpOptVal`, `PaperLib.Optimization.mplpOptVal_def`, `PaperLib.Optimization.mplpOptVal_le_of_mem`, `PaperLib.Optimization.IsMplpOptimal.dotProduct_eq_mplpOptVal`, `PaperLib.Optimization.exists_mplpDualOptimal_of_isMplpOptimal`, `PaperLib.Optimization.exists_isMplpOptimal_of_feasible_bddBelow`, `PaperLib.Optimization.exists_mplpOptSet_nonempty_of_feasible_bddBelow`.
- `PaperLib.Optimization.mplpActiveSet`, `PaperLib.Optimization.mplpActiveSet_def`, `PaperLib.Optimization.mem_mplpActiveSet_iff`, `PaperLib.Optimization.mplpInactiveSet`, `PaperLib.Optimization.mplpInactiveSet_def`, `PaperLib.Optimization.mem_mplpInactiveSet_iff`, `PaperLib.Optimization.mplpActiveSet_disjoint_inactiveSet`, `PaperLib.Optimization.mplpActiveSet_union_inactiveSet`, `PaperLib.Optimization.mplpCriticalRegion`, `PaperLib.Optimization.mplpCriticalRegion_def`, `PaperLib.Optimization.mem_mplpCriticalRegion_iff`, `PaperLib.Optimization.pairwise_disjoint_mplpCriticalRegion`, `PaperLib.Optimization.iUnion_mplpCriticalRegion_eq`, `PaperLib.Optimization.convex_mplpCriticalRegion_of_strictComp`, `PaperLib.Optimization.convex_mplpCriticalRegion_of_strictComp_real`.
- `PaperLib.Optimization.convexOn_mplpOptVal`, `PaperLib.Optimization.exists_affineMap_eqOn_mplpCriticalRegion`, `PaperLib.Optimization.exists_finset_affineMap_sup'_eq_mplpOptVal`, `PaperLib.Optimization.continuousOn_mplpOptVal`.

**Literature-linked results**

- *theorem, exact match* — Proves Gal–Nedoma and Borrelli–Bemporad–Morari MPLP theorems: strong duality, affine linearity on critical regions, piecewise-affine convexity, and continuity of the optimal value function. (5 declarations; Gal & Nedoma 1972; Borrelli, Bemporad & Morari 2003)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Gal & Nedoma 1972](https://doi.org/10.1287/mnsc.18.7.406), *Multiparametric Linear Programming*; [Borrelli, Bemporad & Morari 2003](https://doi.org/10.1023/b:jota.0000004869.66331.5c), *Geometric Algorithm for Multiparametric Linear Programming*


### Linear Programming Normal Equations, Dense-Column Fill-In, and Solver Portfolios

`PaperLib.Optimization.LinearProgramming.NormalEquations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/NormalEquations.lean) · 103 public theorems · 12 definitions · 735 lines

Flags: 2 formalization caveats

This module develops two reusable foundations for linear programming algorithms and empirical benchmark analysis:

1. **Row/column support counts and interior-point normal-equations fill-in (`namespace Matrix`)**: built directly on `Matrix.supportPattern`, `Matrix.nnz`, and `Matrix.colSparsity` from `PaperLib.NumericalAnalysis.LinearAlgebra.Sparsity.Subspaces`, providing row/column supports and nonzero counts (`Matrix.colSupport`, `Matrix.rowSupport`, `Matrix.colNnz`, `Matrix.rowNnz`), double-counting identities and heavy-tail density bounds, the interior-point normal-equations matrix `Matrix.normalMatrix A d = A * Matrix.diagonal d * Aᵀ`, and the dense-column clique fill-in theorem `(A.colNnz j₀) ^ 2 ≤ (A.normalMatrix d).nnz` when `d > 0` and `A ≥ 0`.
2. **Solver portfolios, virtual best runtime, and speedup metrics (`namespace Optimization`)**: solver termination outcomes (`Optimization.SolverOutcome`, `Optimization.IsOptimalOutcome`), portfolio solvability (`Optimization.IsSolvedByPortfolio`), the guarded virtual-best (oracle portfolio) runtime operator `Optimization.virtualBestTime`, strict virtual-best dominance under non-dominance, geometric mean constraint dimension (`Optimization.geomMeanDim`), relative speedup (`Optimization.relativeSpeedup`), and relative deviation (`Optimization.relDeviation`).

**Main declarations**

- **Row/column supports and double counting (`Matrix`)**: `Matrix.colSupport`, `Matrix.rowSupport`, `Matrix.colNnz`, `Matrix.rowNnz`, `Matrix.sum_rowNnz_eq_nnz`, `Matrix.sum_colNnz_eq_nnz`, `Matrix.sum_rowNnz_eq_sum_colNnz`, `Matrix.card_mul_le_nnz_of_rowNnz`, `Matrix.card_mul_le_nnz_of_colNnz`.
- **Normal-equations matrix and dense-column fill-in (`Matrix`)**: `Matrix.normalMatrix`, `Matrix.isSymm_normalMatrix`, `Matrix.normalMatrix_pos_of_mem_colSupport`, `Matrix.colSupport_prod_subset_supportPattern_normalMatrix`, `Matrix.supportPattern_normalMatrix_eq_iUnion`, `Matrix.colNnz_sq_le_nnz_normalMatrix`, `Matrix.nnz_normalMatrix_eq_card_sq_of_forall_ne_zero`, `Matrix.exists_normalMatrix_full_clique_fill_in_fin_two`, `Matrix.exists_normalMatrix_cancellation_lt_colNnz_sq_fin_two`.
- **Solver portfolios and benchmark metrics (`Optimization`)**: `Optimization.SolverOutcome`, `Optimization.IsOptimalOutcome`, `Optimization.IsSolvedByPortfolio`, `Optimization.virtualBestTime`, `Optimization.exists_virtualBestTime_lt_of_no_dominant`, `Optimization.sum_virtualBestTime_lt_sum_of_no_dominant`, `Optimization.geomMeanDim`, `Optimization.relativeSpeedup`, `Optimization.relDeviation`, `Optimization.exists_isOptimalOutcome_fin_two`, `Optimization.exists_not_isOptimalOutcome_fin_two`, `Optimization.exists_isSolvedByPortfolio_fin_two`, `Optimization.exists_not_isSolvedByPortfolio_fin_two`, `Optimization.exists_virtualBestTime_strictly_better_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves row/column nonzero counting identities, symmetry and diagonal nonnegativity of A * A^T, and quadratic clique fill-in lower bounds nnz(A * A^T) >= colNnz(A, j)^2 for nonnegative matrices. (43 declarations; Wright 1997)
- *theorem, close match* — Establishes monotonicity and strict dominance of virtual-best portfolio runtimes, logarithmic speedup identities, and relative-deviation tolerance equivalences. (60 declarations; Dolan & Moré 2002)

**Sources**: [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Dolan & Moré 2002](https://doi.org/10.1007/s101070100263), *Benchmarking optimization software with performance profiles*


### Multi-Parametric Linear Programming: Optimal-Solution Graph and Critical Regions

`PaperLib.Optimization.LinearProgramming.Parametric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/Parametric.lean) · 6 public theorems · 6 definitions · 695 lines

Structural polyhedral theory for right-hand-side multi-parametric standard-form linear programs $\min \{c^\top x \mid A x = b(\theta),\; x \ge 0\}$ parameterized by $\theta \in \mathbb{R}^m$ through a continuous affine map $b : \mathbb{R}^m \to \mathbb{R}^p$ (Borrelli, Bemporad, and Morari, 2017, Chapter 6):

1. **Lifted primal optimal-solution graph (`LinearProgramming.isPrimalOptimalGraph`)**: the set of primal-parameter pairs `(x, θ) ∈ (Fin q → ℝ) × (Fin m → ℝ)` such that `x` is primal optimal for `(A, bMap θ, c)`.
2. **Finite polyhedral union decomposition of the optimal graph (`LinearProgramming.exists_finiteUnion_isConvexPolyhedron_isPrimalOptimalGraph`)**: partitioning by active zero sets `J ⊆ Fin q` via Karush--Kuhn--Tucker strong-duality optimality conditions and eliminating the dual multipliers `λ ∈ ℝ^p` by Fourier--Motzkin projection expresses the lifted optimal-solution graph as a finite union of `TauCeti.IsConvexPolyhedron` sets.
3. **Critical regions and piecewise-affine optimal selection (`LinearProgramming.exists_finset_criticalRegions_isPrimalOptimal`)**: restricting to active sets `J` whose complementary columns are linearly independent and reducing arbitrary primal optimal solutions to basic optimal solutions via null-space support elimination yields a finite collection of convex polyhedral critical regions `K i ⊆ Fin m → ℝ` together with continuous affine optimal policies `xAffine i : (Fin m → ℝ) →ᴬ[ℝ] (Fin q → ℝ)` covering the entire feasible parameter set.
4. **Concrete non-vacuity witnesses (`LinearProgramming.exists_parametricLP_criticalRegions_witness` and `LinearProgramming.exists_parametricLP_twoRegion_witness`)**: explicit single-region and two-region multi-parametric linear programs on `p = 1, q = 2, m = 1`.

**Main declarations**

- `LinearProgramming.isPrimalOptimalGraph`: lifted primal optimal-solution graph of a multi-parametric standard-form linear program.
- `LinearProgramming.isPrimalOptimalGraph_def`, `LinearProgramming.mem_isPrimalOptimalGraph_iff`: definitional and membership API.
- `LinearProgramming.exists_finiteUnion_isConvexPolyhedron_isPrimalOptimalGraph`: finite convex polyhedral union decomposition of `isPrimalOptimalGraph A c bMap`.
- `LinearProgramming.exists_finset_criticalRegions_isPrimalOptimal`: finite polyhedral critical region decomposition with continuous affine optimal selectors on the feasible parameter set.
- `LinearProgramming.exists_parametricLP_criticalRegions_witness`: concrete `1 × 2` witness with a half-line critical region and infeasible parameter.
- `LinearProgramming.exists_parametricLP_twoRegion_witness`: concrete `1 × 2` witness splitting `Fin 1 → ℝ` into two overlapping polyhedral critical regions.

**Literature-linked results**

- *theorem, close match* — Proves that the mpLP optimal-solution graph is a finite union of convex polyhedra and that its parameter projection decomposes into finitely many polyhedral critical regions. (6 declarations; Borrelli, Bemporad & Morari 2017)

**Sources**: [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Gal 1994](https://doi.org/10.1515/9783110871203), *Postoptimal Analyses, Parametric Programming, and Related Topics*


### Multiparametric Linear Programming: Active-Set Sensitivity and Critical Regions

`PaperLib.Optimization.LinearProgramming.ParametricLP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ParametricLP.lean) · 75 public theorems · 24 definitions · 1,250 lines

Reusable optimization infrastructure for unconstrained-variable inequality linear programs and right-hand-side multiparametric linear programs (RHS mp-LP) over linearly ordered fields `K` and `ℝ`:

1. **Unconstrained-variable inequality LP duality (`min {d ⬝ᵥ y | G *ᵥ y ≤ β}`)**: primal and dual feasibility and optimality (`IsFeasible`, `IsOptimal`, `IsDualFeasible`, `IsDualOptimal`), KKT pairs (`IsKKTPair`), gap identity, weak duality, complementary slackness, and unconditional strong duality from primal optimality or bounded feasibility via `Matrix.farkas_affine` and `Matrix.exists_mulVec_le_iff_not_exists_dual`.
2. **Right-hand-side multiparametric LPs and invertible active sets**: `RhsParametricLP`, active constraint submatrix `activeSubmatrix`, active-basis LICQ invertibility `HasInvertibleActiveSet`, explicit coordinate-free inverse `activeInv` via `LinearMap.toMatrix'`, affine policy matrix `policyMatrix`, offset `policyOffset`, and unique active-equality selection `policy`.
3. **Critical regions and the Basic Sensitivity Theorem**: polyhedral critical regions `criticalRegion`, half-space matrix representation via `Matrix.halfspacePolyhedron`, closedness, convexity, `TauCeti.IsConvexPolyhedron`, constant-multiplier sensitivity optimality, strict-multiplier uniqueness, topological interior persistence under strict inactive slack, global convexity of the optimal value function `valueFun` via `PaperLib.Optimization.convexOn_infimalValue`, and the `2 ^ Fintype.card m` active-set bound.
4. **Two-dimensional witnesses and sharpness counterexamples**: nondegenerate `Fin 2 → ℝ` joint-satisfiability witness together with boundary-infeasibility, multiplier-support, and non-LICQ non-uniqueness counterexamples.

**Main declarations**

- `PaperLib.Optimization.ParametricLP.IsFeasible`, `PaperLib.Optimization.ParametricLP.IsOptimal`, `PaperLib.Optimization.ParametricLP.IsDualFeasible`, `PaperLib.Optimization.ParametricLP.IsDualOptimal`, `PaperLib.Optimization.ParametricLP.IsKKTPair`, `PaperLib.Optimization.ParametricLP.primalObj_add_dualObj_eq`, `PaperLib.Optimization.ParametricLP.weak_duality`, `PaperLib.Optimization.ParametricLP.complementary_slackness_iff`, `PaperLib.Optimization.ParametricLP.exists_isDualOptimal_of_isOptimal`, `PaperLib.Optimization.ParametricLP.exists_isOptimal_and_isDualOptimal_of_feasible`, `PaperLib.Optimization.ParametricLP.exists_isOptimal_and_isDualOptimal_of_bddBelow`.
- `PaperLib.Optimization.ParametricLP.RhsParametricLP`, `PaperLib.Optimization.ParametricLP.activeSubmatrix`, `PaperLib.Optimization.ParametricLP.HasInvertibleActiveSet`, `PaperLib.Optimization.ParametricLP.activeInv`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.effRhs`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.policyMatrix`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.policyOffset`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.policy`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.policy_eq_iff_activeSubmatrix_mulVec`.
- `PaperLib.Optimization.ParametricLP.RhsParametricLP.criticalRegion`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.criticalRegion_eq_halfspacePolyhedron`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.rhsConst_sub_policyOffset_active_eq_zero`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.policyMatrix_sub_rhsParam_active_eq_zero`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.mem_criticalRegion_iff_inactive`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.criticalRegionSet`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.ncard_criticalRegionSet_le`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.convex_criticalRegion`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.isClosed_criticalRegion`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.isConvexPolyhedron_criticalRegion`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.isOptimal_policy_of_mem_criticalRegion`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.isDualOptimal_const_of_mem_criticalRegion`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.eq_policy_of_isOptimal_of_pos`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.mem_interior_criticalRegion`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.feasibleParamSet`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.valueFun`, `PaperLib.Optimization.ParametricLP.RhsParametricLP.convexOn_valueFun`.

**Sources**: [Luenberger & Ye 2008](https://doi.org/10.1007/978-0-387-74503-9), *Linear and Nonlinear Programming*; [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Gal & Nedoma 1972](https://doi.org/10.1287/mnsc.18.7.406), *Multiparametric Linear Programming*; [Borrelli, Bemporad & Morari 2003](https://doi.org/10.1023/b:jota.0000004869.66331.5c), *Geometric Algorithm for Multiparametric Linear Programming*; [Mangasarian & Shiau 1987](https://doi.org/10.1137/0325033), *Lipschitz continuity of solutions of linear inequalities, programs and complementarity problems*


### Parametric Right-Hand-Side Linear Programming and Piecewise-Affine Value Functions

`PaperLib.Optimization.LinearProgramming.ParametricRHS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ParametricRHS.lean) · 19 public theorems · 7 definitions · 616 lines

Flags: 1 formalization caveat

Foundational theory of multiparametric right-hand-side (mpLP) linear programs $$\min_{z \in \mathbb{R}^{\iota_z}} \; c^\top z \qquad \text{subject to} \qquad G z \le W + S x$$ built on `PaperLib.Optimization.IsMPQPFeasible`, `PaperLib.Optimization.mpqpFeasibleSet`, and `PaperLib.Optimization.mpqpFeasibleParams` from `PaperLib.Optimization.NonlinearProgramming.ParametricQuadratic.Basic`:

1. **Parametric RHS optimal value and optimality**: primal optimality predicate `LinearProgramming.IsRHSOptimal` and optimal value function `LinearProgramming.rhsLPVal`.
2. **Polyhedral epigraph, primal attainment, and finite affine supremum representation**: epigraph polyhedrality (`LinearProgramming.isConvexPolyhedron_rhsLPEpigraph`), primal optimal attainment whenever `rhsLPVal` is bounded below (`LinearProgramming.exists_isRHSOptimal_of_bddBelow`), representation of `rhsLPVal` as a finite pointwise maximum of affine functions (`LinearProgramming.exists_finset_affine_sup_eq_rhsLPVal`), convexity (`LinearProgramming.convexOn_rhsLPVal`), and continuity (`LinearProgramming.continuousOn_rhsLPVal`), together with uniform dual-feasibility lower bounds (`LinearProgramming.bddBelow_rhsLP_of_dualFeasible`).
3. **Concrete non-vacuity and sharpness witnesses**: an explicit two-variable 1D parametric LP ($\min \{z_0 + 2 z_1 : z_0 + z_1 \ge x,\; z_0 \ge 0,\; z_1 \ge 0\}$) with piecewise-affine value function $\max(0, x)$, and a sharpness witness showing that `BddBelow` is required for attainment.

**Main declarations**

- `LinearProgramming.rhsLPVal`, `rhsLPVal_def`, `LinearProgramming.IsRHSOptimal`, `isRHSOptimal_def`, `isRHSOptimal_iff`, `IsRHSOptimal.feasible`, `IsRHSOptimal.le_of_feasible`, `rhsLPVal_le_of_isMPQPFeasible`, `rhsLPVal_eq_of_isRHSOptimal`.
- `LinearProgramming.rhsLPEpigraph`, `rhsLPEpigraph_def`, `mem_rhsLPEpigraph_iff`, `LinearProgramming.isConvexPolyhedron_rhsLPEpigraph`, `LinearProgramming.exists_isRHSOptimal_of_bddBelow`, `LinearProgramming.exists_finset_affine_sup_eq_rhsLPVal`, `LinearProgramming.convexOn_rhsLPVal`, `LinearProgramming.continuousOn_rhsLPVal`, `LinearProgramming.bddBelow_rhsLP_of_dualFeasible`, `LinearProgramming.convexOn_rhsLPVal_of_dualFeasible`, `LinearProgramming.continuousOn_rhsLPVal_of_dualFeasible`.
- `LinearProgramming.rhsLPVal_twoVar_witness`, `LinearProgramming.not_exists_isRHSOptimal_unbounded_fin1`.

**Literature-linked results**

- *theorem, close match* — Proves polyhedrality of the mpLP epigraph and establishes convexity, continuity, and finite pointwise-maximum-of-affines representation of the optimal value function. (19 declarations; Bemporad, Morari, Dua & Pistikopoulos 2002)

**Sources**: [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Gal 1994](https://doi.org/10.1515/9783110871203), *Postoptimal Analyses, Parametric Programming, and Related Topics*; [Bemporad, Morari, Dua & Pistikopoulos 2002](https://doi.org/10.1016/s0005-1098(01)00174-1), *The explicit linear quadratic regulator for constrained systems*


### One-Dimensional Non-Increasing Piecewise-Affine Breakpoints

`PaperLib.Optimization.LinearProgramming.ParametricRHSBreakpoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ParametricRHSBreakpoints.lean) · 4 public theorems · 0 definitions · 944 lines

This module establishes the finite breakpoint decomposition and complete nonnegative minimizer characterization for upper envelopes of finite families of non-increasing affine functions on $[0, \infty)$ that are bounded below by a horizontal line (Gal's one-dimensional parametric right-hand-side breakpoint structure).

**Main declarations**

- `LinearProgramming.minimizer_iff_of_nonincreasing_pwl_breakpoints`: characterization of nonnegative minimizers of $x \mapsto f(x) + q x$ on $[0, \infty)$ across all four slope regimes ($q \in (q_{k-1}, q_k)$, $q > q_K$, $q = q_k$, and $q = 0$) from a threshold-slope and breakpoint representation.
- `LinearProgramming.exists_nonincreasing_pwl_breakpoints`: constructive strong-induction existence of finitely many strictly increasing threshold slopes $0 = q_0 < q_1 < \dots < q_K$, strictly decreasing breakpoints $x_0 > x_1 > \dots > x_K = 0$, and intercepts $s_0, \dots, s_K$ representing $f(x) = \max_{(a, b) \in J} (a x + b)$ on $[0, \infty)$ whenever $a \le 0$ for all $(a, b) \in J$ and $a = 0$ for at least one $(a, b) \in J$.
- `LinearProgramming.nonincreasing_pwl_oneBreakpoint_witness` and `LinearProgramming.not_bddBelow_strictly_decreasing_pwl`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves finite breakpoint decomposition and asymptotic flat-tail attainment for upper envelopes of non-increasing affine functions bounded below on [0, infty). (4 declarations; Gal 1994)

**Sources**: [Gal 1994](https://doi.org/10.1515/9783110871203), *Postoptimal Analyses, Parametric Programming, and Related Topics*; [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*


### Parametric Right-Hand-Side Linear Programming

`PaperLib.Optimization.LinearProgramming.ParametricRhs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ParametricRhs.lean) · 16 public theorems · 8 definitions · 614 lines

Flags: 1 formalization caveat

This module develops sensitivity and epigraph geometry for linear programs parameterized by a scalar right-hand-side budget $D \in \mathbb{R}$: \[ v(D) \coloneqq \inf \bigl\{\langle c, x \rangle \;\big|\; A x = b,\ \langle a, x \rangle \le D,\ x \ge 0\bigr\}. \]

**Main definitions**

- `PaperLib.LinearProgramming.IsParamRhsFeasible`: primal feasibility predicate for a parametric right-hand-side linear program.
- `PaperLib.LinearProgramming.paramRhsOptVal`: real-valued optimal objective `v(D)` defined via `sInf`.

**Main results**

- `PaperLib.LinearProgramming.isParamRhsFeasible_iff`, `PaperLib.LinearProgramming.IsParamRhsFeasible.mulVec_eq`, `PaperLib.LinearProgramming.IsParamRhsFeasible.dotProduct_le`, `PaperLib.LinearProgramming.IsParamRhsFeasible.nonneg`, `PaperLib.LinearProgramming.IsParamRhsFeasible.mono_rhs`: characterization and basic API for parametric right-hand-side feasibility.
- `PaperLib.LinearProgramming.paramRhsOptVal_le_of_feasible`, `PaperLib.LinearProgramming.exists_isParamRhsFeasible_dotProduct_eq`, `PaperLib.LinearProgramming.bddBelow_paramRhs_of_feasible`: attainment and uniform lower boundedness of the primal objective across all budgets.
- `PaperLib.LinearProgramming.exists_finset_affine_eq_paramRhsOptVal`, `PaperLib.LinearProgramming.convex_paramRhsFeasibleSet`, `PaperLib.LinearProgramming.convexOn_paramRhsOptVal`, `PaperLib.LinearProgramming.antitoneOn_paramRhsOptVal`, `PaperLib.LinearProgramming.continuousOn_paramRhsOptVal`, `PaperLib.LinearProgramming.exists_affine_mem_eq_paramRhsOptVal`: finite antitone affine envelope representation, convexity, antitonicity, continuity, and piecewise-affine selection on the feasible budget domain.

**Literature-linked results**

- *theorem, close match* — Proves convexity, antitonicity, continuity, and finite piecewise-affine representation of the scalar right-hand-side LP value function. (16 declarations; Gal 1994)

**Sources**: [Gal 1994](https://doi.org/10.1515/9783110871203), *Postoptimal Analyses, Parametric Programming, and Related Topics*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Parametric Linear and Convex Matrix-Perturbation Sensitivity

`PaperLib.Optimization.LinearProgramming.ParametricSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ParametricSensitivity.lean) · 27 public theorems · 5 definitions · 963 lines

This module develops parametric sensitivity analysis under linear coefficient-matrix perturbations $A(\alpha) = A + \alpha G$ inside `namespace LinearProgramming`:

1. **Convex differentiable matrix-perturbation envelope theorem**: KKT optimality predicates (`PerturbedConvexPrimalFeasible`, `PerturbedConvexKKT`), strong-duality-to-KKT bridge, exact convex-tangent difference-quotient sandwich inequalities, directional right/left envelope derivatives from convergent multiplier sequences (`hasDerivWithinAt_of_perturbedConvexKKT`), and two-sided envelope derivatives (`hasDerivAt_of_perturbedConvexKKT`).
2. **Freund postoptimal LP matrix-perturbation sensitivity**: exact finite-difference sandwich bounds (`freund_diff_lower`, `freund_diff_upper`, `freund_quot_mem_Icc_of_lt`, `freund_quot_mem_Icc_of_gt`), directional and two-sided derivative characterizations, and local smoothness and exact derivative formula at any nondegenerate optimal LP basis (`IsNondegenerateOptimalBasis`, `hasDerivAt_perturbedLP_of_isNondegenerateOptimalBasis`).
3. **Nontrivial `Fin 2` witnesses and hypothesis sharpness**: a concrete `Fin 2` LP perturbation witness verifying the exact Freund derivative and a `Fin 2` kink counterexample demonstrating that two-sided differentiability fails without uniqueness or differentiability hypotheses.

**Main declarations**

- `LinearProgramming.PerturbedConvexPrimalFeasible`, `LinearProgramming.PerturbedConvexKKT`, `LinearProgramming.perturbedConvexKKT_of_strongDuality`, `LinearProgramming.perturbedConvexKKT_diff_sandwich_of_lt`, `LinearProgramming.derivWithin_eq_of_perturbedConvexKKT_right`, `LinearProgramming.derivWithin_eq_of_perturbedConvexKKT_left`, `LinearProgramming.hasDerivWithinAt_right_of_perturbedConvexKKT`, `LinearProgramming.hasDerivAt_of_perturbedConvexKKT`.
- `LinearProgramming.freund_diff_lower`, `LinearProgramming.freund_diff_upper`, `LinearProgramming.freund_quot_mem_Icc_of_lt`, `LinearProgramming.freund_quot_mem_Icc_of_gt`, `LinearProgramming.deriv_eq_neg_dotProduct_mulVec_of_hasDerivAt`, `LinearProgramming.IsNondegenerateOptimalBasis`, `LinearProgramming.hasDerivAt_perturbedLP_of_isNondegenerateOptimalBasis`.

**Literature-linked results**

- *theorem, close match* — Proves difference-quotient sandwich bounds and Freund's derivative formula v'(0) = -y^T G x for optimal value functions under linear constraint-matrix perturbations, plus degenerate kink non-differentiability. (27 declarations; Freund 1985)

**Sources**: [Gal 1994](https://doi.org/10.1515/9783110871203), *Postoptimal Analyses, Parametric Programming, and Related Topics*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Freund 1985](https://doi.org/10.1007/bfb0121039), *Postoptimal analysis of a linear program under simultaneous changes in matrix coefficients*


### Parametric Right-Hand-Side Linear Programming Value Functions and Supergradients

`PaperLib.Optimization.LinearProgramming.ParametricSubgradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/ParametricSubgradient.lean) · 55 public theorems · 11 definitions · 892 lines

Flags: 1 formalization caveat

Duality, effective domains, concavity, and exact supergradient characterizations for parametric right-hand-side linear programs $\max \{c^\top z : A z \le B x + b,\; z \ge 0\}$ ($z \in K^\ell$, $x \in K^m$):

1. **Parametric primal–dual predicates and effective domain**: `LinearProgramming.ParamLPPrimalFeasible`, `LinearProgramming.ParamLPPrimalOptimal`, `LinearProgramming.ParamLPDualFeasible`, `LinearProgramming.ParamLPDualOptimal`, and `LinearProgramming.ParamLPDomain`, with `_def`, `_iff`, projection APIs, and bridges to `PaperLib.Optimization.LinearProgramming.StrongDuality`.
2. **Weak duality, complementary slackness, and strong duality**: `LinearProgramming.paramLP_weak_duality`, `LinearProgramming.paramLP_complementary_slackness_iff`, `LinearProgramming.exists_paramLPPrimalOptimal_and_dualOptimal_of_mem_domain`, `LinearProgramming.mem_paramLPDomain_iff_exists_feasible_and_dualFeasible`, and `LinearProgramming.convex_paramLPDomain`.
3. **Real optimal value function and concavity**: `LinearProgramming.paramLPValue`, `LinearProgramming.paramLPValue_def`, `LinearProgramming.ParamLPPrimalOptimal.dotProduct_eq_paramLPValue`, `LinearProgramming.ParamLPDualOptimal.dotProduct_eq_paramLPValue`, and `LinearProgramming.concaveOn_paramLPValue`.
4. **Exact supergradient characterization and specializations**: `LinearProgramming.mem_supergrad_paramLPValue_iff`, `LinearProgramming.mem_supergrad_paramLPValue_euclideanSpace_iff`, `LinearProgramming.neg_mem_subdifferential_neg_paramLPValue_iff`, and nonnegative-orthant specializations.

**Main declarations**

- `LinearProgramming.ParamLPPrimalFeasible`, `LinearProgramming.ParamLPPrimalOptimal`, `LinearProgramming.ParamLPDualFeasible`, `LinearProgramming.ParamLPDualOptimal`, `LinearProgramming.ParamLPDomain`, `LinearProgramming.paramLPValue`.
- `LinearProgramming.paramLP_weak_duality`, `LinearProgramming.paramLP_complementary_slackness_iff`, `LinearProgramming.isParamLPPrimalOptimal_of_complementary_slackness`, `LinearProgramming.isParamLPDualOptimal_of_complementary_slackness`, `LinearProgramming.paramLP_optimality_of_feasible_eq`, `LinearProgramming.mem_paramLPDomain_of_feasible_of_dualFeasible`, `LinearProgramming.exists_paramLPPrimalOptimal_and_dualOptimal_of_mem_domain`, `LinearProgramming.mem_paramLPDomain_iff_exists_feasible_and_dualFeasible`, `LinearProgramming.convex_paramLPDomain`, `LinearProgramming.concaveOn_paramLPValue`.
- `LinearProgramming.mem_supergrad_paramLPValue_iff`, `LinearProgramming.mem_supergrad_paramLPValue_euclideanSpace_iff`, `LinearProgramming.neg_mem_subdifferential_neg_paramLPValue_iff`, `LinearProgramming.nonnegOrthant_subset_paramLPDomain`, `LinearProgramming.paramLPDomain_eq_nonnegOrthant_of_nonneg`, `LinearProgramming.mem_orthantSupergrad_paramLPValue_iff`.

**Literature-linked results**

- *theorem, close match* — Proves convexity of the effective domain, concavity of the maximization value function, and exact equivalence between supergradients of the value function at x and dual optimal solutions B^T y. (55 declarations; Rockafellar 1970)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*


### Simplex Pivot Dictionaries, Solution Invariance, and the Pivot Involution

`PaperLib.Optimization.LinearProgramming.PivotDictionary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/PivotDictionary.lean) · 73 public theorems · 17 definitions · 874 lines

This module develops finite-dimensional simplex pivot dictionaries (with and without an objective row) over a finite variable index type `ι` and ground field `K`, establishing solution-set invariance under Schur-complement pivoting, the exact pivot involution, primal and dual feasibility and optimality predicates, and reverse-pivot predicates for deterministic pivot-selection rules.

**Main declarations**

- `LinearProgramming.Dictionary`, `LinearProgramming.Dictionary.basis`, `LinearProgramming.Dictionary.ext`, `LinearProgramming.Dictionary.mk'`: normalized objective-free simplex pivot dictionaries with complement basis, extensionality on active entries, and zero-normalizing smart constructor.
- `LinearProgramming.SatisfiesDict`, `LinearProgramming.basicSol`, `LinearProgramming.satisfiesDict_basicSol`: linear dictionary equations and basic solution.
- `LinearProgramming.IsPivotable`, `LinearProgramming.Dictionary.pivot`, `LinearProgramming.satisfiesDict_pivot_iff`, `LinearProgramming.isPivotable_pivot_symm`, `LinearProgramming.Dictionary.pivot_pivot`: pivot admissibility, Schur-complement pivot update, solution-set invariance, symmetry, and involution.
- `LinearProgramming.ObjectiveDictionary`, `LinearProgramming.SatisfiesObjDict`, `LinearProgramming.ObjectiveDictionary.pivot`, `LinearProgramming.satisfiesObjDict_pivot_iff`, `LinearProgramming.ObjectiveDictionary.pivot_pivot`: objective-equipped simplex dictionaries, solution-set invariance, and pivot involution.
- `LinearProgramming.IsPrimalFeasibleDict`, `LinearProgramming.IsDualFeasibleDict`, `LinearProgramming.IsOptimalDict`, `LinearProgramming.IsReversePivotFor`, `LinearProgramming.IsObjReversePivotFor`: feasibility, optimality, and reverse-pivot predicates, accompanied by concrete `Fin 3` rational witnesses.

**Literature-linked results**

- *theorem, close match* — Proves exact solution-set and objective invariance across dictionary pivots, the exact pivot involution, and reverse-pivot characterizations. (73 declarations; Bland 1977)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Dantzig 1963](https://doi.org/10.7249/r366), *Linear Programming and Extensions*; [Bland 1977](https://doi.org/10.1287/moor.2.2.103), *New Finite Pivoting Rules for the Simplex Method*


### Line-Free Matrix Polyhedra and Extreme-Point LP Attainment

`PaperLib.Optimization.LinearProgramming.PolyhedralVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/PolyhedralVertex.lean) · 22 public theorems · 1 definitions · 656 lines

Reusable finite-dimensional theory over `ℝ` for line-free matrix half-space polyhedra and extreme-point linear programming attainment:

1. **Line-free matrix polyhedra (`namespace LinearProgramming`)**:
- `LinearProgramming.IsLineFreeMatrix`: kernel-triviality condition `∀ w, A *ᵥ w = 0 → w = 0`, recession-cone lineality characterization (`isLineFreeMatrix_iff_recession`), and sufficient conditions via `-1` identity rows (`isLineFreeMatrix_of_nonneg_rows`, `isLineFreeMatrix_fromRows_neg_one`, `isLineFreeMatrix_neg_one`, `isLineFreeMatrix_fromRows_left`, `isLineFreeMatrix_fromRows_right`).
2. **LP extreme-point attainment (`namespace LinearProgramming`)**:
- Existence of global maximizers and minimizers of linear objectives over bounded-objective nonempty half-space polyhedra (`exists_isMaxOn_halfspacePolyhedron`, `exists_isMinOn_halfspacePolyhedron`) via sign-unrestricted inequality LP strong duality.
- Extreme-point attainment for bounded linear programs on nonempty line-free half-space polyhedra (`exists_extremePoint_isMaxOn_halfspacePolyhedron`, `exists_extremePoint_isMinOn_halfspacePolyhedron`, `nonempty_extremePoints_of_isLineFreeMatrix`), extreme-point `sSup`/`sInf` identities (`sSup_halfspacePolyhedron_eq_extremePoints`, `sInf_halfspacePolyhedron_eq_extremePoints`), and specializations to nonnegative inequality-form primal and dual LPs (`setOf_isIneqPrimalFeasible_eq_halfspacePolyhedron`, `setOf_isIneqDualFeasible_eq_halfspacePolyhedron`, `exists_extremePoint_isIneqPrimalOptimal`, `exists_extremePoint_isIneqDualOptimal`).
3. **Non-vacuity and sharpness witnesses**:
- Coupled `Fin 2 → ℝ` LP extreme-point attainment witness together with a strictly suboptimal non-extreme interior point (`exists_coupled_lp_extremePoint_and_interior_witness_fin2`).
- Sharpness counterexamples on `Fin 2 → ℝ` when line-freeness is dropped (`exists_not_isLineFreeMatrix_empty_extremePoints_fin2`) and when upper boundedness is dropped (`exists_not_bddAbove_no_max_fin2`).

**Main declarations**

- `LinearProgramming.IsLineFreeMatrix`, `LinearProgramming.isLineFreeMatrix_def`, `LinearProgramming.isLineFreeMatrix_iff`, `LinearProgramming.isLineFreeMatrix_iff_recession`, `LinearProgramming.isLineFreeMatrix_of_nonneg_rows`, `LinearProgramming.isLineFreeMatrix_fromRows_neg_one`, `LinearProgramming.isLineFreeMatrix_neg_one`, `LinearProgramming.isLineFreeMatrix_fromRows_left`, `LinearProgramming.isLineFreeMatrix_fromRows_right`.
- `LinearProgramming.exists_isMaxOn_halfspacePolyhedron`, `LinearProgramming.exists_isMinOn_halfspacePolyhedron`, `LinearProgramming.exists_extremePoint_isMaxOn_halfspacePolyhedron`, `LinearProgramming.exists_extremePoint_isMinOn_halfspacePolyhedron`, `LinearProgramming.nonempty_extremePoints_of_isLineFreeMatrix`, `LinearProgramming.sSup_halfspacePolyhedron_eq_extremePoints`, `LinearProgramming.sInf_halfspacePolyhedron_eq_extremePoints`, `LinearProgramming.setOf_isIneqPrimalFeasible_eq_halfspacePolyhedron`, `LinearProgramming.setOf_isIneqDualFeasible_eq_halfspacePolyhedron`, `LinearProgramming.exists_extremePoint_isIneqPrimalOptimal`, `LinearProgramming.exists_extremePoint_isIneqDualOptimal`.
- `LinearProgramming.exists_coupled_lp_extremePoint_and_interior_witness_fin2`, `LinearProgramming.exists_not_isLineFreeMatrix_empty_extremePoints_fin2`, `LinearProgramming.exists_not_bddAbove_no_max_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence of ker(A) = {0} with line-freeness of the recession cone, existence of extreme points on nonempty line-free polyhedra, and extreme-point attainment of bounded linear programs. (22 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Polyhedral Rank Lemma for Extreme Points

`PaperLib.Optimization.LinearProgramming.RankLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/RankLemma.lean) · 8 public theorems · 4 definitions · 347 lines

This module proves the polyhedral Rank Lemma (Lau, Ravi, and Singh, Lemma 2.1.4) directly on top of `TauCeti.polyhedron` and `TauCeti.mem_extremePoints_polyhedron_iff`:

- At every extreme point `x` of a finitely constrained polyhedron `TauCeti.polyhedron f c` in a finite-dimensional vector space `E`, the active linear functionals `f '' TauCeti.activeSet f c x` span `Module.Dual 𝕜 E`; consequently, their span has dimension `Module.finrank 𝕜 E`, every linearly independent subfamily of active constraints has cardinality at most `Module.finrank 𝕜 E`, and every maximal linearly independent subfamily of active constraints has cardinality exactly `Module.finrank 𝕜 E`.
- For a nonnegative polyhedron `P = {x : n → 𝕜 | (∀ j, c j ≤ f j x) ∧ (∀ i, 0 ≤ x i)}`:
- At any strictly positive extreme point (`∀ i, 0 < x i`), the active non-coordinate constraints `f j x = c j` alone span `(n → 𝕜)*`, so every maximal linearly independent set of active constraints has size `Fintype.card n`.
- At an arbitrary extreme point `x` with support `S = Finset.univ.filter (fun i ↦ x i ≠ 0)`, the support-restricted active constraints span `(S → 𝕜)*`, so every maximal linearly independent set of support-restricted active constraints has size `S.card`, and the full-space active constraints have rank at least `S.card`.

**Main definitions**

- `PaperLib.Optimization.nonnegPolyhedron`: the nonnegative polyhedron `{x : n → 𝕜 | (∀ j, c j ≤ f j x) ∧ (∀ i, 0 ≤ x i)}`.
- `PaperLib.Optimization.supportRestrictDual`: restriction of a linear functional on `n → 𝕜` to the support subspace `S → 𝕜` by zero-extension outside `S`.

**Main results**

- `PaperLib.Optimization.span_activeSet_eq_top_of_mem_extremePoints`: active functionals at an extreme point of `TauCeti.polyhedron f c` span `Module.Dual 𝕜 E`.
- `PaperLib.Optimization.card_eq_finrank_of_maximal_linearIndependent_active`: every maximal linearly independent set of active constraints at an extreme point has cardinality `Module.finrank 𝕜 E`.
- `PaperLib.Optimization.rankLemma_pos`: for a strictly positive extreme point of `nonnegPolyhedron f c`, every maximal linearly independent set of active constraints `f j x = c j` has cardinality `Fintype.card n`.
- `PaperLib.Optimization.rankLemma_support`: for any extreme point `x` of `nonnegPolyhedron f c` with support `S`, every maximal linearly independent set of support-restricted active constraints has cardinality `S.card`, and `S.card ≤ Module.finrank 𝕜 (Submodule.span 𝕜 (f '' activeSet f c x))`.

**Sources**: Schrijver 1986, *Theory of Linear and Integer Programming*


### Finite-Precision Rational Central-Cut Ellipsoid Method

`PaperLib.Optimization.LinearProgramming.RationalEllipsoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/RationalEllipsoid.lean) · 21 public theorems · 10 definitions · 1,477 lines

This module formalizes the finite-precision rational central-cut ellipsoid method [Grötschel–Lovász–Schrijver 1988, Section 3.2] on top of the exact real geometry in `Cslib.Algorithms.Ellipsoid` (`Matrix.centralCutShape`, `Matrix.centralCutCenter`, `Matrix.ellipsoid_inter_halfspace_subset`, `Matrix.det_centralCutShape`, `Matrix.volume_ellipsoid`).

**Main definitions**

- `PaperLib.Optimization.RationalEllipsoid.toVec`, `PaperLib.Optimization.RationalEllipsoid.toMat`: real semantics of list-encoded rational vectors and matrices.
- `PaperLib.Optimization.RationalEllipsoid.qRound`, `PaperLib.Optimization.RationalEllipsoid.qCeilSqrt`, `PaperLib.Optimization.RationalEllipsoid.qNormalizeCut`, `PaperLib.Optimization.RationalEllipsoid.rationalCutUpdate`: finite-precision rational cut step.
- `PaperLib.Optimization.RationalEllipsoid.Params`, `PaperLib.Optimization.RationalEllipsoid.State`, `PaperLib.Optimization.RationalEllipsoid.run`: explicit parameter calculation and bounded ellipsoid runner.

**Main results**

- `PaperLib.Optimization.RationalEllipsoid.loewner_inv_le`, `PaperLib.Optimization.RationalEllipsoid.loewner_det_le`: Loewner-order inverse reversal and determinant monotonicity for positive definite real matrices.
- `PaperLib.Optimization.RationalEllipsoid.ball_subset_ellipsoid_loewner_lower`: any ellipsoid containing a ball of radius `r` satisfies `r² • I ⪯ A`.
- `PaperLib.Optimization.RationalEllipsoid.ellipsoid_inter_halfspace_subset_rationalCutUpdate`: exact half-ellipsoid containment under finite-precision rounding.
- `PaperLib.Optimization.RationalEllipsoid.volume_rationalCutUpdate_le`: per-step volume shrinkage by `exp (-1 / (4 (d + 1)))`.
- `PaperLib.Optimization.RationalEllipsoid.finds_point_of_ball_subset`: correctness of the finite-precision rational ellipsoid method under a generalized separation oracle.
- `PaperLib.Optimization.RationalEllipsoid.computableInPolyTime_run`: polynomial-time certificate for the rational ellipsoid runner with any polynomial-time separation oracle.

**Sources**: [Grötschel, Lovász & Schrijver 1984](https://doi.org/10.1016/b978-0-12-566780-7.50016-7), *Geometric Methods in Combinatorial Optimization*


### Bounded Finite-Precision Rational Ellipsoid Runner

`PaperLib.Optimization.LinearProgramming.RationalEllipsoidRun` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/RationalEllipsoidRun.lean) · 7 public theorems · 8 definitions · 748 lines

This module builds the bounded finite-precision rational ellipsoid runner and its correctness proof on top of `PaperLib.Optimization.RationalEllipsoid.rationalCutUpdate_spec`:

- Explicit rational-to-natural parameter calculation (`Params`, `mkParams`) computing unary step count `N`, dyadic precisions `p, s`, and entrywise safety bound `M_bound` from `(d, r, R, c₀)`.
- Bounded iteration (`boundedStep`, `run`) that preserves entrywise bounds and dyadic denominators on all inputs while never triggering the safety guard whenever `B(z, r) ⊆ P ⊆ B(c₀, R)`.
- Generalized separation oracle correctness (`finds_point_of_ball_subset`): if `P` contains a ball of radius `r` and lies in the ball of radius `R` around `c₀`, the runner finds a rational center accepted by the separation oracle (`sep z = none`) within `N` steps.

**Main definitions**

- `PaperLib.Optimization.RationalEllipsoid.IsGeneralizedSepOracle`: generalized separation oracle contract permitting approximate-value acceptance.
- `PaperLib.Optimization.RationalEllipsoid.Params`, `PaperLib.Optimization.RationalEllipsoid.mkParams`: explicit parameters for the rational ellipsoid method.
- `PaperLib.Optimization.RationalEllipsoid.State`, `PaperLib.Optimization.RationalEllipsoid.initState`, `PaperLib.Optimization.RationalEllipsoid.boundedStep`, `PaperLib.Optimization.RationalEllipsoid.run`: bounded rational ellipsoid state and runner.

**Main results**

- `PaperLib.Optimization.RationalEllipsoid.run_eq_some_spec`: every returned point is accepted by the oracle.
- `PaperLib.Optimization.RationalEllipsoid.finds_point_of_ball_subset`: the runner finds an accepted rational point whenever `B(z, r) ⊆ P ⊆ B(c₀, R)`.

**Sources**: [Grötschel, Lovász & Schrijver 1984](https://doi.org/10.1016/b978-0-12-566780-7.50016-7), *Geometric Methods in Combinatorial Optimization*


### Right-Hand-Side Sensitivity for Linear Programs: Uniform Hoffman and Mangasarian–Shiau Bounds

`PaperLib.Optimization.LinearProgramming.RhsSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/RhsSensitivity.lean) · 32 public theorems · 3 definitions · 862 lines

Flags: 1 formalization caveat

This module develops right-hand-side perturbation theory for linear inequality systems and box-constrained maximization linear programs over finite index types under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Uniform Hoffman error bound** (Hoffman 1952): for a finite family of constraint normals `a : ι → E` in a finite-dimensional real inner product space `E`, there exists a constant `C > 0` depending only on `a` (independent of the right-hand side `b : ι → ℝ`) such that for every `b` with nonempty half-space polyhedron `P = {x : E | ∀ i, ⟪a i, x⟫ ≤ b i}` and every `x : E`, the distance from `x` to its Hilbert projection onto `P` is bounded by `C` times the `ℓ²` constraint violation.
2. **Box-constrained maximization linear programs**: feasibility (`PaperLib.LinearProgramming.boxMaxFeasible`), optimality (`PaperLib.LinearProgramming.boxMaxOptimal`), optimal value (`PaperLib.LinearProgramming.boxMaxVal`), compactness and attainment (`isCompact_boxMaxFeasible`, `exists_boxMaxOptimal`), monotonicity in capacities and box bounds (`boxMaxVal_mono_c`, `boxMaxVal_mono_h`), Lagrangian weak and strong duality (`dotProduct_le_of_dual`, `boxMaxVal_le_of_dual`, `exists_boxMax_dual_opt`), and Lipschitz continuity of the optimal value in the box upper bounds (`boxMaxVal_sub_le_of_nonneg`, `boxMaxVal_lipschitz_rhs`).
3. **Mangasarian–Shiau right-hand-side solution sensitivity** (Mangasarian–Shiau 1987): for any entrywise nonnegative constraint matrix `A` and reward vector `r`, there exists `α > 0` depending only on `A` and `r` such that every optimal solution `zHat` under upper bounds `h'` lies within `ℓ∞`-distance `α * ‖h - h'‖_∞` of an optimal solution `zStar` under upper bounds `h` (`PaperLib.LinearProgramming.exists_boxMax_rhs_lipschitz_solution`).
4. **Dual ratio bound for capacity perturbations**: when `r j ≤ q * A i j` whenever `A i j > 0`, clamping an optimal dual multiplier to `[0, q]` yields `boxMaxVal A r (c + Δ) h - boxMaxVal A r c h ≤ q * ∑ i, Δ i` (`PaperLib.LinearProgramming.boxMaxVal_sub_le_mul_of_ratio`).

**Main definitions**

- `PaperLib.LinearProgramming.boxMaxFeasible`: feasibility predicate `A *ᵥ z ≤ c` and `0 ≤ z ≤ h`.
- `PaperLib.LinearProgramming.boxMaxOptimal`: optimality predicate for maximizing `r ⬝ᵥ z`.
- `PaperLib.LinearProgramming.boxMaxVal`: supremum optimal value of the box-constrained LP.

**Main results**

- `PaperLib.LinearProgramming.exists_uniform_hoffman_bound`
- `PaperLib.LinearProgramming.isCompact_boxMaxFeasible`, `PaperLib.LinearProgramming.exists_boxMaxOptimal_of_nonempty`, `PaperLib.LinearProgramming.exists_boxMaxOptimal`, `PaperLib.LinearProgramming.boxMaxOptimal.dotProduct_eq_boxMaxVal`, `PaperLib.LinearProgramming.dotProduct_le_boxMaxVal`, `PaperLib.LinearProgramming.boxMaxVal_mono_c`, `PaperLib.LinearProgramming.boxMaxVal_mono_h`, `PaperLib.LinearProgramming.boxMaxVal_le_boxMaxVal_of_le_c`, `PaperLib.LinearProgramming.boxMaxVal_le_boxMaxVal_of_le_h`, `PaperLib.LinearProgramming.boxMaxVal_zero_reward`, `PaperLib.LinearProgramming.boxMaxVal_empty`, `PaperLib.LinearProgramming.boxMaxVal_nonneg`, `PaperLib.LinearProgramming.boxMaxVal_smul_nonneg`, `PaperLib.LinearProgramming.dotProduct_le_of_dual`, `PaperLib.LinearProgramming.boxMaxVal_le_of_dual`, `PaperLib.LinearProgramming.exists_boxMax_dual_opt`, `PaperLib.LinearProgramming.boxMaxVal_sub_le_of_nonneg`, `PaperLib.LinearProgramming.boxMaxVal_lipschitz_rhs`
- `PaperLib.LinearProgramming.exists_boxMax_rhs_lipschitz_solution`
- `PaperLib.LinearProgramming.boxMaxVal_sub_le_mul_of_ratio`

**Literature-linked results**

- *theorem, close match* — Establishes the uniform RHS Hoffman error bound across all right-hand sides for a fixed finite family of constraint normals. (1 declaration; Hoffman 1952)
- *theorem, close match* — Proves compactness, strong-dual value bounds, and Mangasarian-Shiau Lipschitz sensitivity of optimal values and solutions for box-constrained maximization LPs under RHS perturbations. (31 declarations; Mangasarian & Shiau 1987)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Gal 1994](https://doi.org/10.1515/9783110871203), *Postoptimal Analyses, Parametric Programming, and Related Topics*; [Mangasarian & Shiau 1987](https://doi.org/10.1137/0325033), *Lipschitz continuity of solutions of linear inequalities, programs and complementarity problems*; [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*


### Matrix Polyhedra, Vectorization, and Robust Linear Programming Duality

`PaperLib.Optimization.LinearProgramming.RobustDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/RobustDuality.lean) · 80 public theorems · 15 definitions · 852 lines

This module develops foundational tools for polyhedral uncertainty sets, matrix vectorization, block-diagonal horizon stacking, and Ben-Tal–El Ghaoui–Nemirovski robust linear programming strong duality:

1. **Matrix polyhedra and affine images**: half-space polyhedra `Matrix.matrixPolyhedron G g` (`{s | G *ᵥ s ≤ g}`), their bridge to `TauCeti.polyhedron`, affine matrix images `Matrix.affineMatrixPolyhedron G g Y y`, convexity, and topological closedness.
2. **Row-major and column-major vectorization with Kronecker disturbance matrices**: `Matrix.vecRow`, `Matrix.unvecRow`, `Matrix.vecRowLinearEquiv`, `Matrix.vecCol`, `Matrix.unvecCol`, `Matrix.vecColLinearEquiv`, `Matrix.disturbanceRowMatrix`, `Matrix.disturbanceColMatrix`, exact identities `disturbanceRowMatrix s *ᵥ vecRow Y = Y *ᵥ s` and `disturbanceColMatrix s *ᵥ vecCol Y = Y *ᵥ s`, submatrix-swap conversion, subsingleton coincidence, and `Fin 2` separation counterexamples showing `disturbanceRowMatrix s *ᵥ vecCol Y` fails `= Y *ᵥ s`.
3. **Horizon vector stacking and block-diagonal repetition**: `Matrix.stackVec`, `Matrix.stackVecLinearEquiv`, `Matrix.stackRepeat`, `Matrix.blockDiagMatrixSeq`, `Matrix.blockDiagRepeat`, and product-polyhedron equivalence `Matrix.stackVec_mem_matrixPolyhedron_iff`.
4. **Robust linear programming strong duality**: weak sufficiency over ordered commutative rings and strong scalar, affine-objective, matrix-valued, and polyhedral-precursor (Borrelli–Bemporad–Morari) robust LP duality over linearly ordered fields via `Matrix.farkas_affine`, plus empty-polyhedron sharpness and `Fin 2 → ℚ` witnesses.

**Main declarations**

- `Matrix.matrixPolyhedron`, `Matrix.matrixPolyhedron_eq_tauCeti_polyhedron`, `Matrix.affineMatrixPolyhedron`, `Matrix.convex_matrixPolyhedron`, `Matrix.convex_affineMatrixPolyhedron`, `Matrix.isClosed_matrixPolyhedron`.
- `Matrix.vecRow`, `Matrix.unvecRow`, `Matrix.vecRowLinearEquiv`, `Matrix.vecCol`, `Matrix.unvecCol`, `Matrix.vecColLinearEquiv`, `Matrix.disturbanceRowMatrix`, `Matrix.disturbanceColMatrix`, `Matrix.disturbanceRowMatrix_mulVec_vecRow`, `Matrix.disturbanceColMatrix_mulVec_vecCol`, `Matrix.disturbanceColMatrix_submatrix_swap`, `Matrix.exists_vecRow_ne_vecCol_fin_two`, `Matrix.exists_disturbanceRowMatrix_mulVec_vecCol_ne_mulVec`.
- `Matrix.stackVec`, `Matrix.stackVecLinearEquiv`, `Matrix.stackRepeat`, `Matrix.blockDiagMatrixSeq`, `Matrix.blockDiagRepeat`, `Matrix.stackVec_mem_matrixPolyhedron_iff`, `Matrix.matrixPolyhedron_blockDiagRepeat_nonempty`.
- `Matrix.forall_mem_matrixPolyhedron_dotProduct_le_of_exists_nonneg`, `Matrix.forall_mem_matrixPolyhedron_mulVec_add_le_of_exists_nonneg`, `Matrix.forall_mem_matrixPolyhedron_dotProduct_le_iff`, `Matrix.forall_mem_matrixPolyhedron_dotProduct_mulVec_add_le_iff`, `Matrix.forall_mem_matrixPolyhedron_mulVec_add_le_iff`, `Matrix.forall_mem_matrixPolyhedron_add_mulVec_mem_matrixPolyhedron_iff`, `Matrix.exists_forall_mem_matrixPolyhedron_not_exists_dual_of_empty`.

**Literature-linked results**

- *theorem, close match* — Proves linear-equivalence properties of row/column vectorizations and horizon stacking together with exact LP-duality reformulations of robust scalar, vector, and polyhedral-inclusion constraints over nonempty polyhedral uncertainty sets. (80 declarations; Ben-Tal & Nemirovski 1999)

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Ben-Tal & Nemirovski 1999](https://doi.org/10.1016/s0167-6377(99)00016-4), *Robust solutions of uncertain linear programs*


### Radius of Robust Feasibility for Uncertain Linear Inequality Systems

`PaperLib.Optimization.LinearProgramming.RobustFeasibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/RobustFeasibility.lean) · 37 public theorems · 4 definitions · 970 lines

Flags: 1 formalization caveat

This module develops robust counterpart feasibility and the Chuong–Jeyakumar (2017) exact radius of robust feasibility (RRF) formula for uncertain linear inequality systems `⟪a i + α • z.1, x⟫_ℝ ≤ b i + α * z.2` (`i : ι`, `z ∈ Z ⊆ E × ℝ`) in real inner product spaces:

1. **Robust counterpart and RRF**: `LinearProgramming.robustCounterpartFeasible`, `robustCounterpartFeasible_zero`, `antitone_robustCounterpartFeasible`, `convex_robustCounterpartFeasible`, `isClosed_robustCounterpartFeasible`, and `LinearProgramming.radiusRobustFeas`.
2. **Hypographical set**: `LinearProgramming.hypographSet`, membership, nonemptiness, convexity, and closedness for `[Finite ι]` via `Set.Finite.isCompact_convexHull` and `IsClosed.add_left_of_isCompact`.
3. **Chuong–Jeyakumar exact RRF formula**: upper bound `le_gauge_of_mem_robustCounterpartFeasible`, lower bound `nonempty_robustCounterpartFeasible_of_lt_sInf_gauge` via `geometric_hahn_banach_compact_closed` and `InnerProductSpace.toDual`, exact identity `radiusRobustFeas_eq_sInf_gauge`, Euclidean product closed ball `eucProdClosedBall` (`Convex.IsCenteredSymmetricConvexBody`, gauge `√(‖z.1‖ ^ 2 + z.2 ^ 2)`), SOCP reformulation, and `EuclideanSpace ℝ (Fin n)` specialization.
4. **Non-vacuity and sharpness witnesses**: unit-interval RRF (`1`), asymmetric box RRF (`1 / 2`, unattained at the supremum), `EuclideanSpace ℝ (Fin 2)` triangle RRF (`2 / √17`), infeasible nominal system (`x ≤ 0`, `-x ≤ -1`) with `radiusRobustFeas = 0 = sInf`, and strict separations for `0 ∈ interior Z` and `IsCompact Z`.

**Main declarations**

- `LinearProgramming.robustCounterpartFeasible`, `LinearProgramming.robustCounterpartFeasible_zero`, `LinearProgramming.antitone_robustCounterpartFeasible`, `LinearProgramming.convex_robustCounterpartFeasible`, `LinearProgramming.isClosed_robustCounterpartFeasible`, `LinearProgramming.radiusRobustFeas`, `LinearProgramming.radiusRobustFeas_nonneg`.
- `LinearProgramming.hypographSet`, `LinearProgramming.nonempty_hypographSet`, `LinearProgramming.convex_hypographSet`, `LinearProgramming.isClosed_hypographSet`.
- `LinearProgramming.le_gauge_of_mem_robustCounterpartFeasible`, `LinearProgramming.nonempty_robustCounterpartFeasible_of_lt_sInf_gauge`, `LinearProgramming.radiusRobustFeas_eq_sInf_gauge`.
- `LinearProgramming.eucProdClosedBall`, `LinearProgramming.convex_eucProdClosedBall`, `LinearProgramming.isCompact_eucProdClosedBall`, `LinearProgramming.zero_mem_interior_eucProdClosedBall`, `LinearProgramming.isCenteredSymmetricConvexBody_eucProdClosedBall`, `LinearProgramming.gauge_eucProdClosedBall`, `LinearProgramming.mem_robustCounterpartFeasible_eucProdClosedBall_iff`, `LinearProgramming.radiusRobustFeas_eucProdClosedBall_eq_sInf`, `LinearProgramming.radiusRobustFeas_euclidean_eq_sInf`.
- Witnesses: `LinearProgramming.radiusRobustFeas_unitInterval_eq_one`, `LinearProgramming.radiusRobustFeas_asymmetricBox_eq_half`, `LinearProgramming.robustCounterpartFeasible_asymmetricBox_half_eq_empty`, `LinearProgramming.radiusRobustFeas_euclideanTriangle_eq`, `LinearProgramming.radiusRobustFeas_infeasibleNominal_eq_zero`, `LinearProgramming.sInf_gauge_lt_radiusRobustFeas_of_notMem_interior`, `LinearProgramming.radiusRobustFeas_lt_sInf_gauge_of_not_isCompact`.

**Literature-linked results**

- *theorem, close match* — Proves the Chuong-Jeyakumar exact formula expressing the radius of robust feasibility as the infimum of Minkowski gauges over the hypograph complement, together with closed-form ball/box formulas and compactness/interior sharpness counterexamples. (37 declarations; Chuong & Jeyakumar 2017)

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Chuong & Jeyakumar 2017](https://doi.org/10.1007/s10957-017-1067-6), *An Exact Formula for Radius of Robust Feasibility of Uncertain Linear Programs*


### Fixed-Precision Dyadic Rounding of Khachiyan's Ellipsoid Step

`PaperLib.Optimization.LinearProgramming.RoundedEllipsoidStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/RoundedEllipsoidStep.lean) · 5 public theorems · 6 definitions · 845 lines

This module formalizes bounded binary-search integer square roots and a single fixed-precision dyadic rounded step of Khachiyan's ellipsoid method (Grötschel, Lovász, and Schrijver 1988, Theorem 3.2.1), proved strictly under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.isqrtBounded`: bounded binary-search integer square root.
- `PaperLib.Optimization.dyadicListToVec`, `PaperLib.Optimization.dyadicListToMat`: real vector and matrix interpretations of integer lists at dyadic scale `2 ^ (-p)`.
- `PaperLib.Optimization.dyadicEllipsoidCenterUpdate`, `PaperLib.Optimization.dyadicEllipsoidMatUpdate`: fixed-precision integer updates for the center and shape matrix of a rounded Khachiyan half-ellipsoid step.

**Main results**

- `PaperLib.Optimization.isqrtBounded_eq_sqrt`, `PaperLib.Optimization.computableInPolyTime_isqrtBounded`: correctness and multi-tape Turing machine polynomial-time computability of bounded binary-search integer square root.
- `PaperLib.Optimization.dyadicEllipsoidStep_spec`: spectral invariants, entrywise magnitude bounds, multiplicative determinant contraction, and half-ellipsoid containment for one rounded step.

**Sources**: [Grötschel, Lovász & Schrijver 1984](https://doi.org/10.1016/b978-0-12-566780-7.50016-7), *Geometric Methods in Combinatorial Optimization*


### Polyhedral Sensitivity Sign Strata and Piecewise Closed-Form LP Optima

`PaperLib.Optimization.LinearProgramming.SensitivityStrata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/SensitivityStrata.lean) · 55 public theorems · 15 definitions · 1,363 lines

This module develops (under standard Lean axioms) the semialgebraic sign-stratum decomposition of linear-cut sensitivity for bounded polyhedral linear programs:

1. **Polyhedra with linear cuts**: `Optimization.polyhedronWithCuts`, `Optimization.augConstraintsMatrix`, `Optimization.augConstraintsRhs`, `Optimization.polyhedronWithCuts_eq_halfspacePolyhedron`, convexity, closedness, and boundedness.
2. **Cut-feasibility polynomials**: `Optimization.cutFeasPoly`, `Optimization.eval_cutFeasPoly`, `Optimization.totalDegree_cutFeasPoly_le`, `Optimization.totalDegree_cutFeasPoly_le_of_notMem`.
3. **Extreme-point Cramer representation**: `Optimization.exists_cramer_of_mem_extremePoints_polyhedronWithCuts`, `Optimization.exists_k_one_cramer_of_cut_active`, `Optimization.cramer_eq_polytopeLexOpt_of_cuts`, `Optimization.cramer_k_one_eq_polytopeLexOpt_of_separated`.
4. **Sensitivity arrangement and piecewise closed-form LP optima**: `Optimization.LPCand`, `Optimization.LPSensIdx`, `Optimization.lpSensitivityPolys`, `Optimization.card_lpcand_eq_choose`, `Optimization.card_lpsensIdx_le`, `Optimization.lpSensitivityPolys_totalDegree_le`, `Optimization.totalDegree_lpSensitivityPolys_lowDeg_singleCut_le`, `Optimization.finite_signCells_lpSensitivityPolys`, `Optimization.card_ternarySignPatterns_lpSensitivityPolys_le`, `Optimization.lpSensitivity_piecewise_closed_form`, `Optimization.lpSensitivity_signCell_piecewise_closed_form`, `Optimization.lpSensitivity_singleCut_piecewise_closed_form`, `Optimization.lpSensitivity_singleCut_signCell_piecewise_closed_form`.

**Public declarations** (extracted from source; the module docstring lists none)

`polyhedronWithCuts`, `polyhedronWithCuts_subset_halfspacePolyhedron`, `augConstraintsMatrix`, `augConstraintsRhs`, `polyhedronWithCuts_eq_halfspacePolyhedron`, `convex_polyhedronWithCuts`, `isClosed_polyhedronWithCuts`, `isBounded_polyhedronWithCuts`, `cutFeasPoly`, `eval_cutFeasPoly`, `totalDegree_cutFeasPoly_le`, `totalDegree_cutFeasPoly_le_of_notMem`, `exists_cramer_of_mem_extremePoints_polyhedronWithCuts`, `exists_k_one_cramer_of_cut_active`, `cramer_eq_polytopeLexOpt_of_cuts`, `cramer_k_one_eq_polytopeLexOpt_of_separated`, `LPCand`, `LPCand.rowEmb`, `LPCand.cutEmb`, `LPCand.ofEmb`, `card_lpcand_eq_choose`, `LPSensIdx`, `LPSensIdx.isLowDeg`, `lpsensIdxEquivSum`, `lpSensitivityPolys`, `totalDegree_lpSensitivityPolys_cutSep_le`, `totalDegree_lpSensitivityPolys_augDet_le`, `totalDegree_lpSensitivityPolys_edgeFeas_le`, `totalDegree_lpSensitivityPolys_cutFeas_le`, `totalDegree_lpSensitivityPolys_objDiff_le`, `totalDegree_lpSensitivityPolys_coordDiff_le`, `totalDegree_lpSensitivityPolys_lowDeg_le`, `totalDegree_lpSensitivityPolys_lowDeg_singleCut_le`, `lpSensitivityPolys_totalDegree_le`, `lpSensitivityPolys_totalDegree_le'`, `card_lpsensIdx_le`, `card_lpsensIdx_lowDeg_le`, `card_lpsensIdx_highDeg_eq`, `finite_signCells_lpSensitivityPolys`, `card_ternarySignPatterns_lpSensitivityPolys_le` …

**Literature-linked results**

- *theorem, close match* — Proves total-degree and cardinality bounds on LP sensitivity polynomials and establishes piecewise closed-form Cramer rational expressions for optimal values and solutions on each sign stratum. (55 declarations; Gal 1994)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Gal 1994](https://doi.org/10.1515/9783110871203), *Postoptimal Analyses, Parametric Programming, and Related Topics*


### Basis Theory, Pivot Directions, and Classical Pivot Rules for the Simplex Method

`PaperLib.Optimization.LinearProgramming.SimplexMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/SimplexMethod.lean) · 67 public theorems · 17 definitions · 871 lines

Flags: 3 formalization caveats

Finite-dimensional linear-algebraic and combinatorial foundations of the primal simplex method for standard-form maximization linear programs $\max \{c^\top x \mid A x = b,\; x \ge 0\}$ (equivalently minimizing $(-c)^\top x$ in the convention of `PaperLib.Optimization.LinearProgramming.StandardForm`), under standard Lean axioms:

1. **Bases and basic solutions**: `basisMap`, `IsLPBasis`, `IsLPBasis.card_eq`, `IsLPBasis.equiv`, `basicSolution`, `IsFeasibleBasis`, and `IsNondegenerateBasis`.
2. **Simplex multipliers, reduced costs, and optimality**: `IsLPBasis.transpose_mulVecLin_bijective`, `simplexDual`, `simplexReducedCost`, and `IsFeasibleBasis.isPrimalOptimal_neg_of_forall_le_zero`.
3. **Entering variables, pivot directions, and nondegenerate uniqueness**: `IsEnteringVar`, `pivotDirection`, `IsSimplexPivot`, `IsPrimalSimplexPivot`, `IsNondegenerateBasis.isPrimalSimplexPivot_iff_isSimplexPivot`, `IsNondegenerateBasis.dotProduct_lt_of_isSimplexPivot`, and `eq_of_isSimplexPivot_of_isNondegenerateBasis`.
4. **Classical pivot rules and execution traces**: `IsBlandSimplexPivot`, `IsFullBlandSimplexPivot`, `IsFullBlandSimplexPivot.unique`, `IsDantzigSimplexPivot`, `IsLargestIncreaseSimplexPivot`, `IsCombinedSimplexPivot`, and `IsSimplexRun`.
5. **Concrete `Fin 1` / `Fin 2` witnesses**: `exists_nondegenerate_simplex_pivot_witness_fin2` and `exists_not_isLPBasis_fin2`.

**Public declarations** (extracted from source; the module docstring lists none)

`basisMap`, `IsLPBasis`, `IsLPBasis.equiv`, `IsLPBasis.basisMap_equiv_symm`, `IsLPBasis.equiv_symm_basisMap`, `IsLPBasis.card_eq`, `basicSolution`, `IsLPBasis.mulVec_basicSolution`, `IsLPBasis.eq_basicSolution_of_support`, `IsFeasibleBasis`, `IsFeasibleBasis.isLPBasis`, `IsFeasibleBasis.basicSolution_nonneg`, `IsFeasibleBasis.isPrimalFeasible`, `IsNondegenerateBasis`, `IsNondegenerateBasis.isFeasibleBasis`, `IsNondegenerateBasis.basicSolution_pos`, `IsLPBasis.transpose_mulVecLin_bijective`, `simplexDual`, `IsLPBasis.transpose_mulVec_simplexDual`, `IsLPBasis.eq_simplexDual`, `simplexReducedCost`, `IsLPBasis.simplexReducedCost_eq_zero_of_mem`, `IsLPBasis.dotProduct_basicSolution_eq`, `IsLPBasis.dotProduct_sub_basicSolution_eq`, `IsFeasibleBasis.le_dotProduct_basicSolution_of_forall_le_zero`, `IsFeasibleBasis.isPrimalOptimal_neg_of_forall_le_zero`, `IsEnteringVar`, `IsLPBasis.notMem_of_isEnteringVar`, `pivotDirection`, `IsLPBasis.mulVec_pivotDirection`, `IsLPBasis.dotProduct_pivotDirection`, `IsLPBasis.eq_add_smul_pivotDirection`, `IsSimplexPivot`, `IsSimplexPivot.isFeasibleBasis_left`, `IsSimplexPivot.isEnteringVar`, `IsSimplexPivot.isFeasibleBasis_right`, `IsNondegenerateBasis.dotProduct_lt_of_isSimplexPivot`, `eq_of_isSimplexPivot_of_isNondegenerateBasis`, `IsBlandSimplexPivot`, `IsDantzigSimplexPivot` …

**Literature-linked results**

- *theorem, close match* — Proves reduced-cost optimality criteria, strict objective increase and anti-cycling on nondegenerate simplex pivots, unification under combined pivot rules, and primal optimality of terminal simplex runs. (67 declarations; Bland 1977)

**Sources**: [Dantzig 1963](https://doi.org/10.7249/r366), *Linear Programming and Extensions*; [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Bland 1977](https://doi.org/10.1287/moor.2.2.103), *New Finite Pivoting Rules for the Simplex Method*


### Sparse Row Aggregation, Weighted $\ell_0$/$\ell_1$ Formulations, and LP Attainment

`PaperLib.Optimization.LinearProgramming.SparseAggregation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/SparseAggregation.lean) · 75 public theorems · 12 definitions · 998 lines

Foundational theory for linear constraint aggregation (surrogate row generation), weighted $\ell_0$ cosparsity and $\ell_1$ lasso formulations for sparse row aggregation, unconditional LP attainment via epigraph reduction, and equality-row splitting:

1. **Surrogate row aggregation and sparsity bounds**: `surrogateRow A lam = Aᵀ *ᵥ lam` and `surrogateRhs b lam = lam ⬝ᵥ b`, validity of nonnegative linear combinations of inequality rows (`surrogateRow_valid`), exact slack identity (`surrogate_slack_eq`), support containment inside the union of active row supports (`support_surrogateRow_subset`), and the row-nonzero cardinality bound (`card_support_surrogateRow_le_sum_rowNnz`).
2. **Weighted $\ell_0$ cosparsity and $\ell_1$ lasso formulations**: aggregation-factor normalization `IsAggrFactor i₀ lam` (`lam ≥ 0` and `1 ≤ lam i₀`), weighted $\ell_0$ and $\ell_1$ objectives (`weightedL0`, `weightedL1`), cosparsity and lasso aggregation objectives (`cosparsityObj`, `regCosparsityObj`, `lassoAggrObj`), lifted-variable equivalences with `μ = Aᵀ *ᵥ lam` (`regCosparsity_lifted_equiv`, `lassoAggr_lifted_equiv`), LP attainment of a global minimizer for `lassoAggrObj` and its unregularized reweighted special case whenever `w ≥ 0` and `w' ≥ 0` (`exists_isLeast_lassoAggrObj`, `exists_isLeast_reweightedAggrObj`), and the equality-row splitting cancellation lemma (`eqRow_split_sub_min`, `lassoAggrObj_eqRow_split_lt`).
3. **Nontrivial `Fin 3 × Fin 2` witnesses**: a dense rank-2 `3 × 2` system where `exists_isLeast_lassoAggrObj` attains a sparse zero-objective solution, together with a negative witness showing unboundedness below when `w` has a negative entry.

**Main declarations**

- `LinearProgramming.surrogateRow`, `LinearProgramming.surrogateRhs`, `LinearProgramming.surrogateRow_dotProduct`, `LinearProgramming.surrogateRow_valid`, `LinearProgramming.surrogate_slack_eq`, `LinearProgramming.support_surrogateRow_subset`, `LinearProgramming.l0Encard_surrogateRow_le`, `LinearProgramming.card_support_surrogateRow_le_sum_rowNnz_of_subset`, `LinearProgramming.card_support_surrogateRow_le_sum_rowNnz`.
- `LinearProgramming.IsAggrFactor`, `LinearProgramming.weightedL0`, `LinearProgramming.weightedL1`, `LinearProgramming.cosparsityObj`, `LinearProgramming.regCosparsityObj`, `LinearProgramming.lassoAggrObj`, `LinearProgramming.weightedL1_eq_sum_of_nonneg`, `LinearProgramming.regCosparsity_lifted_equiv`, `LinearProgramming.lassoAggr_lifted_equiv`, `LinearProgramming.sInf_regCosparsity_eq_lifted`, `LinearProgramming.sInf_lassoAggr_eq_lifted`, `LinearProgramming.exists_isLeast_lassoAggrObj`, `LinearProgramming.exists_isLeast_reweightedAggrObj`, `LinearProgramming.eqRow_split_sub_min`, `LinearProgramming.lassoAggrObj_eqRow_split_le`, `LinearProgramming.lassoAggrObj_eqRow_split_lt`.
- `LinearProgramming.exists_isLeast_lassoAggrObj_zero_witness_fin32`, `LinearProgramming.exists_lassoAggrObj_unbounded_neg_weight_fin32`.

**Literature-linked results**

- *theorem, close match* — Proves validity and support bounds for surrogate rows, exact epigraph LP equivalence and unconditional minimizer attainment for weighted l_1 sparse row aggregation, and equality-row splitting reductions. (75 declarations; Foucart & Rauhut 2013)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*


### Unconditional Base-Case Sparse Covering Solver and Sharpness Obstructions

`PaperLib.Optimization.LinearProgramming.SparseCoveringSolver.BaseSolver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/SparseCoveringSolver/BaseSolver.lean) · 7 public theorems · 8 definitions · 564 lines

This module constructs an explicit fixed zero-parameter Real-RAM program `baseSolverProg` solving all zero-right-hand-side, zero-entry, and single-constraint sparse covering linear programs unconditionally in linear time $O(m + n + N)$, and establishes sharpness obstructions for all core hypotheses, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Base-case Real-RAM program**: `baseSolverProg` decomposed via the relocatable combinators `seq`, `ifZero`, and `whileNZ` of `PaperLib.Computability.RealRAM`, scanning `b` for positive entries, handling `b = 0`, rejecting `N = 0` when some `b_i > 0`, and delegating `m = 1` to `singleConstraintProg`.
2. **Correctness and linear step bound**: `baseSolverProg_correct` and `exists_baseSolverProg_correct`, proving `HaltsIn` within `60 * (m + n + N)` steps (and hence also within the logarithmic target bound for `0 < eps ≤ 1`).
3. **Hypothesis sharpness**: `infeasible_instance_not_rowSupport`, `not_eps_zero_step_bound`, `unbounded_below_of_neg_cost`, and `infeasible_of_neg_entry`.

**Public declarations** (extracted from source; the module docstring lists none)

`scanBInit`, `scanBBody`, `scanBNorm`, `scanBProg`, `zeroRhsProg`, `baseSolverProg`, `baseSolverStepFactor`, `baseSolverProg_correct`, `exists_baseSolverProg_correct`, `infeasibleLP`, `infeasible_instance_not_rowSupport`, `not_eps_zero_step_bound`, `unbounded_below_of_neg_cost`, `infeasible_of_neg_entry`

**Literature-linked results**

- *theorem, close match* — Unconditional linear-time correctness of baseSolverProg and sharpness counterexamples for row support, eps > 0, c > 0, and a_{ij} > 0 under standard Lean axioms. (7 declarations; Schrijver 2003; Preparata & Shamos 1985; Floyd 1967)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Preparata & Shamos 1985](https://doi.org/10.1007/978-1-4612-1098-6), *Computational Geometry: An Introduction*; [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Floyd 1967](https://doi.org/10.1090/psapm/019/0235771), *Assigning meanings to programs*


### Sparse Covering Linear Programs: Carrier, Attainment, and Real-RAM Encoding

`PaperLib.Optimization.LinearProgramming.SparseCoveringSolver.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/SparseCoveringSolver/Basic.lean) · 39 public theorems · 13 definitions · 816 lines

This module develops the foundational mathematical carrier, feasibility and attainment theory, and canonical two-bank Real-RAM memory encoding for sparse covering linear programs \[ \min \bigl\{ c^\top x : A(L) x \ge b,\; x \ge 0 \bigr\}, \] proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Sparse covering LP carrier and matrix assembly**: `SparseEntry`, `SparseCoveringLP`, `SparseCoveringLP.assembledMatrix`, `SparseCoveringLP.objective`, `SparseCoveringLP.IsPrimalFeasible`, `SparseCoveringLP.HasRowSupport`, and `SparseCoveringLP.optVal`.
2. **Assembled matrix properties**: nonnegativity, exact distinct-index evaluation, and entry/row positivity characterizations.
3. **Feasibility, attainment, and base cases**: row-support feasibility equivalence, compactness-based attainment of `optVal`, zero-right-hand-side triviality, single-constraint ratio attainment, and a concrete non-degenerate $2 \times 2$ instance.
4. **Canonical Real-RAM input/output encoding**: `encI`, `encR`, `feasibleFlag`, `decodePrimal`, exact readback lemmas, and global injectivity `enc_injective`.

**Public declarations** (extracted from source; the module docstring lists none)

`SparseEntry`, `SparseCoveringLP`, `assembledMatrix`, `objective`, `IsPrimalFeasible`, `HasRowSupport`, `feasibleObjectives`, `optVal`, `assembledMatrix_nonneg`, `assembledMatrix_eq_of_distinct`, `assembledMatrix_eq_zero_of_forall_ne`, `assembledMatrix_pos_iff`, `exists_assembledMatrix_pos_iff`, `exists_isPrimalFeasible_iff`, `objective_nonneg_of_isPrimalFeasible`, `nonempty_feasibleObjectives`, `bddBelow_feasibleObjectives`, `optVal_nonneg`, `optVal_le_objective`, `exists_isPrimalFeasible_objective_eq_optVal`, `hasRowSupport_of_b_eq_zero`, `isPrimalFeasible_zero_of_b_eq_zero`, `optVal_eq_zero_of_b_eq_zero`, `singleRow_hasRowSupport_iff`, `singleRow_attainment`, `twoByTwoCoveringLP`, `twoByTwoCoveringLP_optVal`, `encI`, `encR`, `feasibleFlag`, `decodePrimal`, `enc_injective`

**Literature-linked results**

- *theorem, close match* — Proves matrix assembly nonnegativity and distinct-index evaluation, row-support feasibility characterization, compactness-based optimal-value attainment, zero-RHS and single-row attainment, and Real-RAM encoding readback and injectivity. (39 declarations; Schrijver 2003; Dantzig 1963; Korte & Vygen 2012; Preparata & Shamos 1985)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Dantzig 1963](https://doi.org/10.7249/r366), *Linear Programming and Extensions*; [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Preparata & Shamos 1985](https://doi.org/10.1007/978-1-4612-1098-6), *Computational Geometry: An Introduction*


### Single-Constraint Sparse Covering Solver on a Two-Bank Real-RAM

`PaperLib.Optimization.LinearProgramming.SparseCoveringSolver.SingleConstraint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/SparseCoveringSolver/SingleConstraint.lean) · 5 public theorems · 25 definitions · 1,499 lines

This module constructs and verifies the single-constraint sparse covering LP solver fragment `singleConstraintProg` (together with the shared `zeroLoop` and `infeasibleProg` fragments) on the two-bank Real-RAM, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Program fragments**: `zeroInit`, `zeroBody`, `infeasibleProg`, `setupBase`, `zeroAccBody`, `setupAndZeroAccProg`, `accumInit`, `accumBody`, `accumEntriesProg`, `findBestInit`, `loadAandTest`, `computeRatio`, `updateBestBody`, `checkBetterBody`, `posABody`, `stepJ`, `findBestBody`, `findBestJProg`, `saveXStar`, `writeBestStep`, `writeBest`, `emitFeasProg`, `emitSingleResultProg`, and `singleConstraintProg`.
2. **Compositional correctness and linear step bounds**: `zeroLoop_exitsAt`, `setupAndZeroAccProg_exitsAt`, `accumEntriesProg_exitsAt`, `findBestJProg_exitsAt`, and `singleConstraintProg_exitsAt`.

**Public declarations** (extracted from source; the module docstring lists none)

`zeroInit`, `zeroBody`, `infeasibleProg`, `setupBase`, `zeroAccBody`, `setupAndZeroAccProg`, `accumInit`, `accumBody`, `accumEntriesProg`, `findBestInit`, `loadAandTest`, `computeRatio`, `updateBestBody`, `checkBetterBody`, `posABody`, `stepJ`, `findBestBody`, `findBestJProg`, `saveXStar`, `writeBestStep`, `writeBest`, `emitFeasProg`, `emitSingleResultProg`, `singleConstraintProg`, `zeroLoop_exitsAt`, `singleConstraintProg_exitsAt`

**Literature-linked results**

- *theorem, close match* — Floyd-style loop invariants, linear step-count bounds, and exact optimality of singleConstraintProg for single-row sparse covering LPs. (5 declarations; Floyd 1967; Schrijver 2003)

**Sources**: [Preparata & Shamos 1985](https://doi.org/10.1007/978-1-4612-1098-6), *Computational Geometry: An Introduction*; [Floyd 1967](https://doi.org/10.1090/psapm/019/0235771), *Assigning meanings to programs*; Knuth 1997, *The art of computer programming. Vol. 1: Fundamental algorithms*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*


### Width-Independent Sparse Covering Linear Program Solver

`PaperLib.Optimization.LinearProgramming.SparseCoveringSolver.SolverPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/SparseCoveringSolver/SolverPillar.lean) · 1 public theorems · 0 definitions · 141 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

This module declares the canonical peer-reviewed megatheorem for width-independent $(1 + \varepsilon)$-approximate sparse covering linear programming on a two-bank Real-RAM, together with its immediate corollaries derived under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) modulo that single pillar:

1. **Main solver pillar**: `widthIndependentSparseCoveringSolver` (Allen-Zhu & Orecchia, *Math. Program.* 2019; Wang, Rao, & Mahoney, ICALP 2016), asserting a fixed Real-RAM program `P` and universal constants `C > 0`, `k ≥ 1` solving arbitrary sparse covering LPs to relative accuracy `1 + eps` (or certifying infeasibility via `imem[0] = 0`) in `C * (m + n + N) * eps⁻¹ * (log₂(m + n + N) + log₂(1 / eps) + 1)^k` steps.
2. **Corollaries**: `widthIndependentSparseCoveringSolver_corollaries`, extracting the executed step counter bound `st.steps ≤ ...`, the relative cost comparison against every primal feasible vector `x'`, and the distinct-entry sparse matrix specialization.

**Megatheorems (literature results taken as axioms)**

- `widthIndependentSparseCoveringSolver` — Width-Independent Sparse Covering Linear Program Solver on a Two-Bank Real-RAM [Schrijver 2003; Korte & Vygen 2012; Preparata & Shamos 1985]

**Public declarations** (extracted from source; the module docstring lists none)

`widthIndependentSparseCoveringSolver`, `widthIndependentSparseCoveringSolver_corollaries`

**Literature-linked results**

- *theorem, related* — Covering LP and Real-RAM exposition (Schrijver 2003; Korte & Vygen 2012; Preparata & Shamos 1985) supporting the published megatheorem widthIndependentSparseCoveringSolver (Z. Allen-Zhu and L. Orecchia, Math. Program. 2019, doi:10.1007/s10107-018-1244-x; D. Wang, S. Rao, and M. W. Mahoney, ICALP 2016, doi:10.4230/LIPIcs.ICALP.2016.50) and its @[megatheorem_corollary] consequences. (2 declarations; Schrijver 2003; Korte & Vygen 2012; Preparata & Shamos 1985)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Preparata & Shamos 1985](https://doi.org/10.1007/978-1-4612-1098-6), *Computational Geometry: An Introduction*; [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*


### Standard-Form Linear Programming, Central Path, and Inexact Primal–Dual Bounds

`PaperLib.Optimization.LinearProgramming.StandardForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/StandardForm.lean) · 94 public theorems · 12 definitions · 777 lines

This module develops the algebraic, conic, interior-point, and inexact primal–dual foundations of standard-form linear programming $\min \{c^\top x : A x = b,\; x \ge 0\}$:

1. **Standard-form LP duality**: primal feasibility (`IsPrimalFeasible`), strict primal feasibility (`IsStrictPrimalFeasible`), dual slack (`dualSlack`), dual feasibility (`IsDualFeasible`), primal and dual optimality (`IsPrimalOptimal`, `IsDualOptimal`), exact duality gap (`primalObj_sub_dualObj_eq`), weak duality (`weak_duality`), and complementary slackness (`complementary_slackness_iff`, `isPrimalOptimal_of_complementary_slackness`, `isDualOptimal_of_complementary_slackness`).
2. **Conic orthant bridge**: exact equivalence between standard-form LP primal, strict primal, and dual feasibility over `ℝ` and conic LP membership over `ProperCone.nonnegOrthant`.
3. **Interior-point central path and quadratic residual convergence**: central-path points (`IsCentralPathPoint`), exact duality gap `n μ` (`IsCentralPathPoint.dualityGap_eq`), primal suboptimality (`IsCentralPathPoint.suboptimality_le`), and quadratic residual sequences (`IsQuadraticResidualSeq`, `IsQuadraticResidualSeq.mul_le_pow_two_pow`).
4. **Inexact primal–dual LP solutions and ergodic $O(1/N)$ splitting bounds**: primal/dual residuals (`primalResidual`, `dualResidual`), complementarity gap (`compSlackGap`), inexact primal–dual solutions (`IsInexactPrimalDualSol`), exact inexact duality-gap decomposition (`inexact_duality_gap_identity`), suboptimality bounds (`inexact_primal_dual_suboptimality_le`, `IsInexactPrimalDualSol.suboptimality_le`), and telescoping ergodic $O(1/N)$ rates (`sum_le_sub_of_step_bound`, `ergodic_gap_le_of_step_bound`, `ergodic_gap_le_tol_of_natCeil_le`).
5. **Nontrivial `Fin 2` witnesses**: positive and negative witnesses on `Fin 2` for every predicate.

**Main declarations**

- `LinearProgramming.IsPrimalFeasible`, `LinearProgramming.IsStrictPrimalFeasible`, `LinearProgramming.dualSlack`, `LinearProgramming.IsDualFeasible`, `LinearProgramming.IsPrimalOptimal`, `LinearProgramming.IsDualOptimal`.
- `LinearProgramming.primalObj_sub_dualObj_eq`, `LinearProgramming.weak_duality`, `LinearProgramming.complementary_slackness_iff`, `LinearProgramming.isPrimalOptimal_of_complementary_slackness`, `LinearProgramming.isDualOptimal_of_complementary_slackness`.
- `LinearProgramming.isPrimalFeasible_iff_mem_nonnegOrthant_primalFeasible`, `LinearProgramming.isStrictPrimalFeasible_iff_mem_interior_nonnegOrthant`, `LinearProgramming.isDualFeasible_iff_mem_nonnegOrthant_dualFeasible`.
- `LinearProgramming.IsCentralPathPoint`, `LinearProgramming.IsCentralPathPoint.dualityGap_eq`, `LinearProgramming.IsCentralPathPoint.suboptimality_le`, `LinearProgramming.IsQuadraticResidualSeq`, `LinearProgramming.IsQuadraticResidualSeq.mul_le_pow_two_pow`.
- `LinearProgramming.primalResidual`, `LinearProgramming.dualResidual`, `LinearProgramming.compSlackGap`, `LinearProgramming.IsInexactPrimalDualSol`, `LinearProgramming.inexact_duality_gap_identity`, `LinearProgramming.inexact_primal_dual_suboptimality_le`, `LinearProgramming.IsInexactPrimalDualSol.suboptimality_le`, `LinearProgramming.sum_le_sub_of_step_bound`, `LinearProgramming.ergodic_gap_le_of_step_bound`, `LinearProgramming.ergodic_gap_le_tol_of_natCeil_le`.

**Literature-linked results**

- *theorem, close match* — Proves weak duality, complementary slackness, central-path duality-gap identity n * mu, superlinear two-power decay of quadratic residual sequences, and explicit suboptimality bounds for inexact primal-dual iterates. (94 declarations; Wright 1997)

**Sources**: [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*


### Disaggregation and Temporal Aggregation for Storage Co-Scheduling

`PaperLib.Optimization.LinearProgramming.StorageDispatch.Aggregation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/StorageDispatch/Aggregation.lean) · 53 public theorems · 18 definitions · 1,335 lines

General disaggregation and temporal aggregation theory for time-coupled multi-period energy storage co-scheduling linear programs over linearly ordered fields:

1. **Contiguous horizon partitions & submodel disaggregation**: `HorizonPartition`, `HorizonPartition.IsContiguous`, block index bijections (`blockLen`, `globalIdx`, `blockEnd`, `findBlock`, `findLocalIdx`, `sum_horizonPartition_eq`), submodel restriction (`subHorizon`, `restrictSchedule`), schedule concatenation (`concatSchedule`), subadditivity (`isDispatchPrimalFeasible_concatSchedule`, `objective_concatSchedule`), and exact disaggregation across `socMin` boundary periods (`exact_disaggregation_of_socMin_boundaries`).
2. **Consecutive empty-storage cut construction**: `disaggPartitionOfSplits` from interior split periods with consecutive empty state of charge, proving contiguity, `socMin` interior boundaries, single-period unlinked block isolation, exact disaggregation (`exact_disaggregation_of_consecutive_empty`), and zero storage operation at split periods.
3. **Chronological block aggregation & unconditional lower bound**: `aggregateHorizon`, `aggregateSchedule`, objective preservation (`objective_aggregateSchedule`), primal feasibility via state-of-charge telescoping (`isDispatchPrimalFeasible_aggregateSchedule`), and the unconditional optimal-value lower bound (`aggregate_optObj_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`HorizonPartition`, `HorizonPartition.eta`, `HorizonPartition.IsContiguous`, `HorizonPartition.isContiguous_def`, `HorizonPartition.isContiguous_iff`, `IsContiguous.bound_zero`, `IsContiguous.bound_last`, `IsContiguous.strictMono`, `IsContiguous.monotone`, `IsContiguous.bound_le`, `blockLen`, `blockLen_def`, `blockLen_eq`, `IsContiguous.blockLen_pos`, `globalIdx`, `globalIdx_val`, `blockEnd`, `blockEnd_eq_globalIdx`, `blockEnd_val`, `globalIdx_zero_zero`, `globalIdx_succ_val`, `globalIdx_succ_zero_val`, `blockEnd_last`, `globalIdx_injective`, `findBlock`, `findLocalIdx`, `globalIdx_findBlock`, `findBlock_globalIdx`, `findLocalIdx_globalIdx_val`, `sigmaEquiv`, `IsContiguous.sum_blockLen`, `sum_horizonPartition_eq`, `subHorizon`, `IsContiguous.subHorizon_isWellPosed`, `restrictSchedule`, `concatSchedule`, `concatSchedule_globalIdx_genVRE`, `concatSchedule_globalIdx_genTherm`, `concatSchedule_globalIdx_nsp`, `concatSchedule_globalIdx_charge` …

**Literature-linked results**

- *theorem, close match* — Concatenation feasibility and objective additivity, exact disaggregation across minimum-state-of-charge boundaries and consecutive empty-storage cuts, and unconditional lower bounds from chronological block aggregation. (53 declarations; Zipkin 1980; Rogers, Plante, Wong & Evans 1991; Kotzur, Markewitz, Robinius & Stolten 2017)

**Sources**: [Taylor 2015](https://doi.org/10.1017/cbo9781139924672), *Convex Optimization of Power Systems*; [Dantzig 1963](https://doi.org/10.1515/9781400884179), *Linear Programming and Extensions*; [Zipkin 1980](https://doi.org/10.1287/opre.28.2.403), *Bounds on the Effect of Aggregating Variables in Linear Programs*; [Rogers, Plante, Wong & Evans 1991](https://doi.org/10.1287/opre.39.4.553), *Aggregation and Disaggregation Techniques and Methodology in Optimization*; [Kotzur, Markewitz, Robinius & Stolten 2017](https://doi.org/10.1016/j.renene.2017.10.017), *Impact of different time series aggregation methods on optimal energy system design*


### Strong KKT Duality and Multi-Period Witnesses for Storage Co-Scheduling

`PaperLib.Optimization.LinearProgramming.StorageDispatch.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/StorageDispatch/Duality.lean) · 4 public theorems · 15 definitions · 1,164 lines

Unconditional Karush–Kuhn–Tucker (KKT) strong duality for time-coupled multi-period energy storage co-scheduling linear programs over linearly ordered fields, together with an explicit concrete three-period (`R = 3`) instance over `ℝ`:

1. **Unconditional strong KKT existence**: variable-splitting and row-stacked inequality LP equivalence (`exists_dispatch_kkt_of_isPrimalOptimal`, `isDispatchPrimalOptimal_iff_exists_kkt`), showing that every primal optimal schedule `x` admits dual feasible multipliers `d` satisfying complementary slackness, dual optimality, and zero duality gap `d.objective P H = x.objective P H`.
2. **Concrete three-period (`R = 3`) instance over `ℝ`**: explicit non-degenerate multi-period co-scheduling parameters, horizon, and primal–dual schedules (`threePeriodStorageDispatchParams`, `threePeriodStorageDispatchHorizon`, `threePeriodStorageDispatchPrimal`, `threePeriodStorageDispatchDual`) exhibiting inter-temporal solar-to-thermal storage arbitrage, active charging capacity shadow prices, and verified primal and dual optimality.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_dispatch_kkt_of_isPrimalOptimal`, `isDispatchPrimalOptimal_iff_exists_kkt`, `threePeriodStorageDispatchParams`, `threePeriodStorageDispatchHorizon`, `threePeriodStorageDispatchPrimal`, `threePeriodStorageDispatchDual`, `threePeriodStorageDispatchParams_isPhysical`, `threePeriodStorageDispatchHorizon_isWellPosed`

**Literature-linked results**

- *theorem, close match* — Unconditional KKT multiplier existence, complementary slackness, and zero duality gap for primal optimal storage dispatch schedules over arbitrary linearly ordered fields, with verified three-period arbitrage witness. (4 declarations; Zipkin 1980; Rogers, Plante, Wong & Evans 1991; Kotzur, Markewitz, Robinius & Stolten 2017)

**Sources**: [Taylor 2015](https://doi.org/10.1017/cbo9781139924672), *Convex Optimization of Power Systems*; [Dantzig 1963](https://doi.org/10.1515/9781400884179), *Linear Programming and Extensions*; [Zipkin 1980](https://doi.org/10.1287/opre.28.2.403), *Bounds on the Effect of Aggregating Variables in Linear Programs*; [Kotzur, Markewitz, Robinius & Stolten 2017](https://doi.org/10.1016/j.renene.2017.10.017), *Impact of different time series aggregation methods on optimal energy system design*; [Rogers, Plante, Wong & Evans 1991](https://doi.org/10.1287/opre.39.4.553), *Aggregation and Disaggregation Techniques and Methodology in Optimization*


### Active Constraint Sets and Dual-Preserving Exact Aggregation

`PaperLib.Optimization.LinearProgramming.StorageDispatch.ExactAggregation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/StorageDispatch/ExactAggregation.lean) · 17 public theorems · 10 definitions · 1,495 lines

Active bound indicator sets, dual aggregation and disaggregation, and exact primal–dual aggregation theorems for time-coupled and unlinked storage co-scheduling linear programs:

1. **Period active constraint sets**: `PeriodActiveSet`, `periodActiveSet`, and exact preservation of active bound sets under chronological block aggregation on active-set homogeneous blocks (`HorizonPartition.periodActiveSet_aggregateSchedule`).
2. **Chronological dual aggregation & disaggregation**: weight-normalized constant block duals (`HorizonPartition.IsConstantBlockDuals`), `HorizonPartition.aggregateDuals`, dual feasibility preservation (`HorizonPartition.isDispatchDualFeasible_aggregateDuals`), complementary slackness preservation (`HorizonPartition.isDispatchComplementarySlack_aggregate`), exact chronological aggregation (`HorizonPartition.exact_chronological_aggregation_of_constant_duals`), and dual disaggregation (`HorizonPartition.disaggregateDuals`, `HorizonPartition.isDispatchDualFeasible_disaggregateDuals`, `HorizonPartition.objective_disaggregateDuals`).
3. **Arbitrary cluster aggregation for unlinked storage**: non-contiguous cluster aggregation (`clusterAggregateHorizon`, `clusterAggregateSchedule`, `clusterAggregateDuals`), unconditional primal feasibility and lower bound for zero-energy-capacity (`socMin = socMax`) storage (`isDispatchPrimalFeasible_clusterAggregateSchedule`, `clusterAggregate_optObj_le`), and exact primal–dual aggregation under constant cluster duals (`exact_unlinked_aggregation_of_constant_duals`).

**Public declarations** (extracted from source; the module docstring lists none)

`PeriodActiveSet`, `PeriodActiveSet.eta`, `periodActiveSet`, `HorizonPartition.periodActiveSet_aggregateSchedule`, `HorizonPartition.IsConstantBlockDuals`, `HorizonPartition.isConstantBlockDuals_def`, `HorizonPartition.isConstantBlockDuals_iff`, `HorizonPartition.aggregateDuals`, `HorizonPartition.disaggregateDuals`, `HorizonPartition.isDispatchDualFeasible_aggregateDuals`, `HorizonPartition.isDispatchComplementarySlack_aggregate`, `HorizonPartition.exact_chronological_aggregation_of_constant_duals`, `HorizonPartition.isDispatchDualFeasible_disaggregateDuals`, `HorizonPartition.objective_disaggregateDuals`, `clusterAggregateHorizon`, `clusterAggregateHorizon_weight_pos`, `clusterAggregateHorizon_isWellPosed`, `clusterAggregateSchedule`, `objective_clusterAggregateSchedule`, `isDispatchPrimalFeasible_clusterAggregateSchedule`, `clusterAggregate_optObj_le`, `IsConstantClusterDuals`, `isConstantClusterDuals_def`, `isConstantClusterDuals_iff`, `clusterMuSoc`, `clusterAggregateDuals`, `exact_unlinked_aggregation_of_constant_duals`

**Literature-linked results**

- *theorem, close match* — Preservation of active bound indicators, dual feasibility, and complementary slackness under weight-normalized constant block duals, exact chronological aggregation, and exact non-contiguous cluster aggregation for unlinked systems. (17 declarations; Zipkin 1980; Zipkin 1980; Rogers, Plante, Wong & Evans 1991; Kotzur, Markewitz, Robinius & Stolten 2017)

**Sources**: [Taylor 2015](https://doi.org/10.1017/cbo9781139924672), *Convex Optimization of Power Systems*; [Dantzig 1963](https://doi.org/10.1515/9781400884179), *Linear Programming and Extensions*; [Zipkin 1980](https://doi.org/10.1287/opre.28.2.403), *Bounds on the Effect of Aggregating Variables in Linear Programs*; [Zipkin 1980](https://doi.org/10.1287/opre.28.4.903), *Bounds for Row-Aggregation in Linear Programming*; [Rogers, Plante, Wong & Evans 1991](https://doi.org/10.1287/opre.39.4.553), *Aggregation and Disaggregation Techniques and Methodology in Optimization*; [Kotzur, Markewitz, Robinius & Stolten 2017](https://doi.org/10.1016/j.renene.2017.10.017), *Impact of different time series aggregation methods on optimal energy system design*


### Time-Coupled Energy Storage Co-Scheduling Linear Programs

`PaperLib.Optimization.LinearProgramming.StorageDispatch.Submodel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/StorageDispatch/Submodel.lean) · 99 public theorems · 30 definitions · 1,496 lines

Multi-period time-coupled energy storage co-scheduling linear programs and their Karush–Kuhn–Tucker (KKT) duality theory over ordered rings and linearly ordered fields:

1. **Canonical carriers**: `StorageUnit`, `DispatchParameters`, `DispatchHorizon`, `DispatchSchedule`, and `DispatchDuals` with physical well-posedness predicates.
2. **Primal formulation & single-period unlinking**: `DispatchSchedule.objective`, `multiDispatchObjective`, power balance, box and inter-period state-of-charge constraints, `IsDispatchPrimalFeasible`, `IsDispatchPrimalOptimal`, unlinked single-period (`R = 1`) zero storage operation theorems, objective nonnegativity, and `nspDispatchSchedule` feasibility.
3. **Dual formulation, weak duality & KKT sufficiency**: `nextSocMultiplier`, `IsDispatchDualNonneg`, `IsDispatchStationary`, `IsDispatchDualFeasible`, `DispatchDuals.objective`, `IsDispatchComplementarySlack`, `IsDispatchDualOptimal`, `dispatch_duality_gap_eq`, `dispatch_weak_duality`, and KKT optimality sufficiency (`isDispatchPrimalOptimal_of_kkt`, `isDispatchDualOptimal_of_kkt`). Strong KKT existence (`exists_dispatch_kkt_of_isPrimalOptimal`) and concrete multi-period witnesses live in `PaperLib.Optimization.LinearProgramming.StorageDispatch.Duality`.

**Public declarations** (extracted from source; the module docstring lists none)

`StorageUnit`, `StorageUnit.eta`, `StorageUnit.IsPhysical`, `StorageUnit.isPhysical_def`, `StorageUnit.isPhysical_iff`, `StorageUnit.IsPhysical.maxCharge_nonneg`, `StorageUnit.IsPhysical.maxDischarge_nonneg`, `StorageUnit.IsPhysical.effCharge_pos`, `StorageUnit.IsPhysical.effDischarge_pos`, `StorageUnit.IsPhysical.socMin_le_socMax`, `DispatchParameters`, `DispatchParameters.eta`, `DispatchParameters.IsPhysical`, `DispatchParameters.isPhysical_def`, `DispatchParameters.isPhysical_iff`, `DispatchParameters.IsPhysical.maxPowerVRE_nonneg`, `DispatchParameters.IsPhysical.maxPowerTherm_nonneg`, `DispatchParameters.IsPhysical.storage_isPhysical`, `DispatchHorizon`, `DispatchHorizon.eta`, `DispatchHorizon.IsWellPosed`, `DispatchHorizon.isWellPosed_def`, `DispatchHorizon.isWellPosed_iff`, `DispatchHorizon.IsWellPosed.weight_pos`, `DispatchHorizon.IsWellPosed.demand_nonneg`, `DispatchHorizon.IsWellPosed.capFactor_nonneg`, `DispatchSchedule`, `DispatchSchedule.eta`, `DispatchDuals`, `DispatchDuals.eta`, `DispatchSchedule.objective`, `DispatchSchedule.objective_def`, `DispatchSchedule.objective_eq`, `multiDispatchObjective`, `multiDispatchObjective_def`, `multiDispatchObjective_eq`, `IsPowerBalanced`, `isPowerBalanced_def`, `isPowerBalanced_iff`, `IsThermWithinBounds` …

**Literature-linked results**

- *theorem, close match* — Single-period unlinked zero-storage optimality, primal feasibility of non-served-power fallback, exact Lagrangian duality-gap decomposition, weak LP duality, and KKT primal-dual optimality sufficiency. (99 declarations; Kotzur, Markewitz, Robinius & Stolten 2017; Zipkin 1980; Rogers, Plante, Wong & Evans 1991)

**Sources**: [Taylor 2015](https://doi.org/10.1017/cbo9781139924672), *Convex Optimization of Power Systems*; [Dantzig 1963](https://doi.org/10.1515/9781400884179), *Linear Programming and Extensions*; [Kotzur, Markewitz, Robinius & Stolten 2017](https://doi.org/10.1016/j.renene.2017.10.017), *Impact of different time series aggregation methods on optimal energy system design*; [Zipkin 1980](https://doi.org/10.1287/opre.28.2.403), *Bounds on the Effect of Aggregating Variables in Linear Programs*; [Rogers, Plante, Wong & Evans 1991](https://doi.org/10.1287/opre.39.4.553), *Aggregation and Disaggregation Techniques and Methodology in Optimization*


### Polyhedral Implicit Equalities, Relative Interiors, and Goldman–Tucker Strict Complementarity

`PaperLib.Optimization.LinearProgramming.StrictComplementarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/StrictComplementarity.lean) · 73 public theorems · 12 definitions · 1,463 lines

This module develops the algebraic and polyhedral-geometric theory of implicit equalities, relative interiors, Tucker's skew-symmetric theorem of the alternative, and Goldman–Tucker strict complementarity for standard-form and inequality-form linear programs:

1. **Implicit equalities and relative interiors**: `Matrix.implicitEqRows`, simultaneous strict feasibility, Schrijver's Farkas and `affineSpan` theorems over linearly ordered fields, and unconditional `intrinsicInterior`, `intrinsicFrontier`, and `interior` theorems over `ℝ`.
2. **Tucker skew-symmetric and dual-cone strict complementarity**: over linearly ordered fields for subspaces, homogeneous Farkas dual cones, and skew-symmetric matrices `Mᵀ = -M`.
3. **Goldman–Tucker strict complementarity and optimal faces**: `IsStrictlyComplementary` and `IsIneqStrictlyComplementary`, existence over linearly ordered fields, canonical optimal support partition, maximal-support and optimal-face/`affineSpan` characterizations, and unconditional `intrinsicInterior` characterizations over `ℝ`.
4. **Sharpness counterexamples**: demonstrating necessity of `[Finite m]`, nonzero rows, skew-symmetry, joint feasibility, and relative-interior selection under extreme-point degeneracy.

**Main declarations**

- `Matrix.implicitEqRows`, `Matrix.exists_mem_matrixPolyhedron_forall_lt`, `Matrix.mem_implicitEqRows_iff_exists_pos_transpose_mulVec_eq_zero`, `Matrix.affineSpan_matrixPolyhedron_eq`, `Matrix.mem_intrinsicInterior_matrixPolyhedron_iff`, `Matrix.intrinsicFrontier_matrixPolyhedron_eq`.
- `Submodule.exists_nonneg_mem_and_orthogonal_pos`, `Matrix.exists_nonneg_mulVec_eq_zero_and_transpose_mulVec_pos`, `Matrix.exists_nonneg_add_mulVec_pos_of_transpose_eq_neg`.
- `LinearProgramming.IsStrictlyComplementary`, `LinearProgramming.IsIneqStrictlyComplementary`, `LinearProgramming.primalOptimalSet`, `LinearProgramming.dualOptimalSet`, `LinearProgramming.primalSupportSet`, `LinearProgramming.dualSupportSet`.
- `LinearProgramming.exists_isIneqStrictlyComplementary_of_feasible`, `LinearProgramming.exists_isStrictlyComplementary_of_feasible`, `LinearProgramming.isStrictlyComplementary_iff_optimal_and_supports_eq`, `LinearProgramming.affineSpan_primalOptimalSet_eq`, `LinearProgramming.affineSpan_dualOptimalSet_eq`, `LinearProgramming.isStrictlyComplementary_iff_mem_intrinsicInterior`, `LinearProgramming.mem_intrinsicInterior_prod_optimalSet_iff`.

**Literature-linked results**

- *theorem, close match* — Proves affine-span and relative-interior characterizations via implicit equalities, Goldman-Tucker existence of strictly complementary optimal pairs whenever an LP has an optimum, and disjointness/exhaustiveness of optimal primal-dual supports. (73 declarations; Tucker 1957)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Wright 1997](https://doi.org/10.1137/1.9781611971453), *Primal-Dual Interior-Point Methods*; [Tucker 1957](https://doi.org/10.1515/9781400881987-002), *Dual Systems of Homogeneous Linear Relations*


### Strong Linear Programming Duality in Standard and Inequality Forms

`PaperLib.Optimization.LinearProgramming.StrongDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/StrongDuality.lean) · 49 public theorems · 6 definitions · 742 lines

Unconditional strong linear programming duality (without Slater conditions) for standard-form and inequality-form linear programs over arbitrary linearly ordered fields `K`, together with `ℝ`-valued optimal-value characterizations (`sInf` / `sSup`):

1. **Standard-form LP strong duality over linearly ordered fields**: lower-bound dual feasibility, primal/dual optimality transfer, zero-gap optimality characterizations, simultaneous primal and dual attainment from joint feasibility or primal boundedness below, and real `sInf`/`sSup` optimal-value equality.
2. **Inequality-form LP duality (`min {c ⬝ᵥ x | A *ᵥ x ≥ b, x ≥ 0}` and `max {b ⬝ᵥ y | Aᵀ *ᵥ y ≤ c, y ≥ 0}`)**: feasibility, optimality, weak duality, complementary slackness, slack-variable reduction to standard form, strong duality, and real `sInf`/`sSup` optimal-value equalities.
3. **Nontrivial `Fin 2` witnesses**: positive and negative witnesses on `Fin 2 → ℝ` for every inequality-form predicate and explicit coupled strong-duality witnesses.

**Main declarations**

- `LinearProgramming.exists_isDualFeasible_le_dotProduct_of_forall_le`, `LinearProgramming.exists_isDualFeasible_of_isPrimalOptimal`, `LinearProgramming.exists_isDualOptimal_of_isPrimalOptimal`, `LinearProgramming.exists_isPrimalFeasible_of_isDualOptimal`, `LinearProgramming.exists_isPrimalOptimal_of_isDualOptimal`, `LinearProgramming.exists_isPrimalOptimal_and_isDualOptimal_of_feasible`, `LinearProgramming.exists_isPrimalOptimal_and_isDualOptimal_eq_of_bddBelow`, `LinearProgramming.isPrimalOptimal_iff_exists_isDualFeasible_eq`, `LinearProgramming.isDualOptimal_iff_exists_isPrimalFeasible_eq`, `LinearProgramming.IsDualOptimal.dotProduct_eq_sSup`, `LinearProgramming.sInf_primalObj_eq_sSup_dualObj_of_feasible`.
- `LinearProgramming.IsIneqPrimalFeasible`, `LinearProgramming.IsIneqPrimalOptimal`, `LinearProgramming.IsIneqDualFeasible`, `LinearProgramming.IsIneqDualOptimal`, `LinearProgramming.ineq_weak_duality`, `LinearProgramming.ineq_primalObj_sub_dualObj_eq`, `LinearProgramming.ineq_complementary_slackness_iff`, `LinearProgramming.isIneqPrimalOptimal_of_complementary_slackness`, `LinearProgramming.isIneqDualOptimal_of_complementary_slackness`, `LinearProgramming.exists_isIneqDualFeasible_of_isIneqPrimalOptimal`, `LinearProgramming.exists_isIneqDualOptimal_of_isIneqPrimalOptimal`, `LinearProgramming.exists_isIneqPrimalOptimal_and_isIneqDualOptimal_of_feasible`, `LinearProgramming.exists_isIneqPrimalOptimal_and_isIneqDualOptimal_of_bddBelow`, `LinearProgramming.isIneqPrimalOptimal_iff_exists_isIneqDualFeasible_eq`, `LinearProgramming.IsIneqPrimalOptimal.dotProduct_eq_sInf`, `LinearProgramming.IsIneqDualOptimal.dotProduct_eq_sSup`, `LinearProgramming.sInf_ineqPrimalObj_eq_sSup_ineqDualObj_of_feasible`.

**Literature-linked results**

- *theorem, close match* — Proves unconditional strong duality, mutual primal-dual optimal attainment, and real sInf = sSup optimal-value equality for both standard-form and nonnegative inequality-form linear programs. (49 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*


### Balanced Transportation Linear Programming, Total Unimodularity, and Monge Matrices

`PaperLib.Optimization.LinearProgramming.Transportation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/Transportation.lean) · 51 public theorems · 6 definitions · 956 lines

This module develops classical Hitchcock–Kantorovich balanced transportation linear programming, total unimodularity and Hoffman–Kruskal integer optimal attainment on `Matrix.transportPolytope`, and Monge cost matrices under standard Lean axioms:

1. **Transportation incidence matrix**: `Matrix.transportIncMatrix` on `(ι ⊕ κ) × (ι × κ)`, its row-sum and column-sum `mulVec` action, its coboundary transpose `(Aᵀ *ᵥ y) (i, j) = u i + v j`, and compatibility with `Int.cast`.
2. **Transport polytope feasibility and nonemptiness**: equivalence between `LinearProgramming.IsPrimalFeasible` for `Matrix.transportIncMatrix` and membership in `Matrix.transportPolytope`, and characterization of `(Matrix.transportPolytope s d).Nonempty` by nonnegative marginals of equal total mass.
3. **Transportation LP duality and complementary slackness**: primal objective `Matrix.transportCost`, dual feasibility `Matrix.IsTransportDualFeasible`, primal and dual optimality `Matrix.IsTransportPrimalOptimal` and `Matrix.IsTransportDualOptimal`, opposite-shift gauge invariance, weak duality, complementary slackness, and simultaneous primal-dual attainment with zero duality gap.
4. **Total unimodularity and integer optimal attainment**: total unimodularity of `Matrix.transportIncMatrix` over any commutative ring via the Heller–Tompkins row-bipartition criterion, Hoffman–Kruskal extreme-point integrality and integer-hull exactness for integer marginals, and attainment of an entrywise nonnegative integer optimal transportation plan.
5. **Monge cost matrices**: `Matrix.IsMonge`, convex-cone closure (`add`, nonnegative `smul`, `transpose`), equivalence with product-lattice submodularity `TauCeti.IsSubmodular`, adjacent `2 × 2` minor characterization on `Fin p × Fin q`, and opposite-monotonicity product construction.

**Main declarations**

- `Matrix.transportIncMatrix`, `Matrix.transportIncMatrix_def`, `Matrix.transportIncMatrix_inl_apply`, `Matrix.transportIncMatrix_inr_apply`, `Matrix.map_intCast_transportIncMatrix`, `Matrix.mulVec_transportIncMatrix_inl`, `Matrix.mulVec_transportIncMatrix_inr`, `Matrix.transpose_mulVec_transportIncMatrix_apply`.
- `Matrix.isPrimalFeasible_transportIncMatrix_iff`, `Matrix.nonempty_transportPolytope_iff`, `Matrix.transportPolytope_eq_empty_of_sum_ne`.
- `Matrix.transportCost`, `Matrix.IsTransportDualFeasible`, `Matrix.IsTransportPrimalOptimal`, `Matrix.IsTransportDualOptimal`, `Matrix.transport_weak_duality`, `Matrix.transport_complementary_slackness_iff`, `Matrix.isTransportPrimalOptimal_of_complementary_slackness`, `Matrix.isTransportDualOptimal_of_complementary_slackness`, `Matrix.exists_isTransportPrimalOptimal_and_isTransportDualOptimal`.
- `Matrix.isTotallyUnimodular_transportIncMatrix`, `Matrix.extremePoints_transportPolytope_int_subset`, `Matrix.exists_int_matrix_of_mem_extremePoints_transportPolytope`, `Matrix.integerHull_transportPolytope_int_eq`, `Matrix.exists_int_isTransportPrimalOptimal`.
- `Matrix.IsMonge`, `Matrix.isMonge_iff_isSubmodular_uncurry`, `Matrix.isMonge_fin_iff_adjacent`, `Matrix.isMonge_of_antitone_monotone_mul`.

**Literature-linked results**

- *theorem, close match* — Proves balanced-supply feasibility, transportation strong duality and complementary slackness, total unimodularity of the transportation incidence matrix, and integer optimal attainment. (42 declarations; Hoffman & Kruskal 2009)
- *theorem, close match* — Establishes cone closure, submodularity equivalence, and adjacent 2x2 characterizations of Monge cost matrices. (9 declarations; Burkard, Klinz & Rudolf 1996)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Burkard, Klinz & Rudolf 1996](https://doi.org/10.1016/0166-218x(95)00103-x), *Perspectives of Monge properties in optimization*; [Hoffman & Kruskal 2009](https://doi.org/10.1007/978-3-540-68279-0_3), *Integral Boundary Points of Convex Polyhedra*


### Tucker's Skew-Symmetric Duality Theorem and Homogeneous Alternatives

`PaperLib.Optimization.LinearProgramming.TuckerDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/TuckerDuality.lean) · 27 public theorems · 3 definitions · 503 lines

This module develops A. W. Tucker's (1956) skew-symmetric linear programming duality theorem and its homogeneous theorems of the alternative over arbitrary linearly ordered fields `K`:

1. **Skew-symmetric bilinear vanishing and transpose decomposition (`namespace Matrix`)**: vanishing of the quadratic form `x ⬝ᵥ (M *ᵥ x) = 0` for skew-symmetric matrices `Mᵀ = -M` (`Matrix.dotProduct_mulVec_eq_zero_of_transpose_eq_neg`), coordinatewise orthogonality of nonnegative `x` and `M *ᵥ x` (`Matrix.mul_mulVec_eq_zero_of_transpose_eq_neg_of_nonneg`, `Matrix.xor_pos_of_transpose_eq_neg_of_nonneg_of_add_pos`), and the symmetric/skew-symmetric transpose splitting `M = M.transposeSymmPart + M.transposeSkewPart` over fields of characteristic zero (`Matrix.transposeSymmPart`, `Matrix.transposeSkewPart`).
2. **Tucker's skew-symmetric duality theorem (`namespace Matrix`)**: via the nonnegative Farkas lemma `Matrix.exists_nonneg_mulVec_le_iff`, every skew-symmetric matrix `M : Matrix n n K` over a linearly ordered field admits per-coordinate nonnegative witnesses with strictly positive `i₀`-th coordinate of `x + M *ᵥ x` (`Matrix.exists_nonneg_mulVec_nonneg_and_coord_pos_of_transpose_eq_neg`), and summing these coordinate witnesses yields a global vector `x ≥ 0` with `M *ᵥ x ≥ 0` and strict positivity `(x + M *ᵥ x) i > 0` for all `i : n` (`Matrix.exists_nonneg_mulVec_nonneg_and_add_pos_of_transpose_eq_neg`), together with the `Fin n → ℝ` specialization `Matrix.exists_tucker_skewSymmetric_real`.
3. **Tucker's homogeneous theorems of the alternative (`namespace LinearProgramming`)**: applying skew-symmetric Tucker duality to the `2 × 2` skew-symmetric block matrix `Matrix.fromBlocks 0 (-A) Aᵀ 0` yields strictly complementary primal–dual inequality pairs (`LinearProgramming.exists_tucker_ineq_pair`), and row-stacking `Matrix.fromRows A (-A)` yields Tucker's homogeneous alternative `x ≥ 0`, `A *ᵥ x = 0`, `Aᵀ *ᵥ u ≥ 0`, and `x + Aᵀ *ᵥ u > 0` (`LinearProgramming.exists_tucker_homogeneous`, `LinearProgramming.exists_tucker_homogeneous_xor_pos`).
4. **Nontrivial benchmarks and hypothesis sharpness (`namespace Matrix`)**: the `3 × 3` Rock–Paper–Scissors skew-symmetric payoff matrix `Matrix.rpsMatrix` on `Fin 3 → ℝ`, for which no standard basis vector `Pi.single i 1` satisfies `0 ≤ rpsMatrix *ᵥ Pi.single i 1` whereas the all-ones vector `fun _ ↦ 1` witnesses Tucker's conclusion, alongside the symmetric negative identity `-(1 : Matrix (Fin 2) (Fin 2) ℝ)` demonstrating sharpness of `Mᵀ = -M`.

**Main declarations**

- `Matrix.dotProduct_mulVec_eq_zero_of_transpose_eq_neg`, `Matrix.mul_mulVec_eq_zero_of_transpose_eq_neg_of_nonneg`, `Matrix.xor_pos_of_transpose_eq_neg_of_nonneg_of_add_pos`, `Matrix.transposeSymmPart`, `Matrix.transposeSkewPart`, `Matrix.transpose_transposeSymmPart`, `Matrix.isSymm_transposeSymmPart`, `Matrix.transpose_transposeSkewPart`, `Matrix.transposeSkewPart_eq_half_sub`, `Matrix.transposeSymmPart_add_transposeSkewPart`, `Matrix.transposeSkewPart_add_transposeSymmPart`.
- `Matrix.exists_nonneg_mulVec_nonneg_and_coord_pos_of_transpose_eq_neg`, `Matrix.exists_nonneg_mulVec_nonneg_and_add_pos_of_transpose_eq_neg`, `Matrix.exists_tucker_skewSymmetric_real`.
- `LinearProgramming.exists_tucker_ineq_pair`, `LinearProgramming.exists_tucker_homogeneous`, `LinearProgramming.exists_tucker_homogeneous_xor_pos`.
- `Matrix.rpsMatrix`, `Matrix.transpose_rpsMatrix`, `Matrix.not_nonneg_rpsMatrix_mulVec_single`, `Matrix.rpsMatrix_mulVec_ones`, `Matrix.rpsMatrix_tucker_ones_witness`, `Matrix.neg_one_fin2_not_skew_and_not_exists_tucker`.

**Literature-linked results**

- *theorem, close match* — Proves Tucker's skew-symmetric duality theorem (existence of w >= 0 with M w >= 0 and w + M w > 0 for M^T = -M), homogeneous linear inequality alternatives, and Rock-Paper-Scissors witnesses. (27 declarations; Tucker 1957)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Dantzig 1963](https://doi.org/10.7249/r366), *Linear Programming and Extensions*; [Tucker 1957](https://doi.org/10.1515/9781400881987-002), *Dual Systems of Homogeneous Linear Relations*


### Two-Level Lexicographic Linear Programming, Basis Containment, and Piecewise Affinity

`PaperLib.Optimization.LinearProgramming.TwoLevelLP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/TwoLevelLP.lean) · 17 public theorems · 6 definitions · 1,378 lines

This module develops two-level (lexicographic) linear programming duality, basis structure, and parametric bounded-polyhedral continuity/piecewise-affinity inside `namespace LinearProgramming`:

1. **Two-level (lexicographic) standard-form LP & Combined LP**: `IsLexPrimalOptimal`, `IsCombinedLPFeasible`, `IsCombinedLPOptimal`, exact equivalence between two-level optimality and the strong-duality-constrained Combined LP (`exists_isCombinedLPOptimal_iff_isLexPrimalOptimal`), and weak/strong duality and nondegenerate-basis dual formula for the Combined LP Dual (`IsCombinedLPDualFeasible`, `IsCombinedLPDualOptimal`, `exists_isCombinedLPDualOptimal_of_nondegenerateBasis`).
2. **Basis containment & closedness of optimal basis intervals**: `combinedStdMatrix` and proof that every invertible basis of the standard-form Combined LP contains an invertible column-basis of the Primal LP (`exists_basis_subset_of_combinedStdMatrix_basis`), plus closedness of Combined-LP-optimal Primal-LP basis intervals (`isLexPrimalOptimal_basisPrimalVec_Icc_of_Ioo`).
3. **Bounded polyhedral parametric two-level piecewise-affinity and continuity**: via Minkowski–Weyl (`PointedCone.DualFG.fg`), every bounded polyhedron is a finite convex hull, yielding convexity, piecewise-affinity (`TauCeti.IsPiecewiseAffineOn`), and continuity (via `TauCeti.IsPiecewiseAffineOn.continuousOn`) for both single-level and two-level parametric linear programs (`twoLevelPolyhedral_isPiecewiseAffineOn_and_continuousOn`).

**Main declarations**

- `LinearProgramming.IsLexPrimalOptimal`, `LinearProgramming.IsCombinedLPFeasible`, `LinearProgramming.IsCombinedLPOptimal`, `LinearProgramming.exists_isCombinedLPFeasible_iff_isPrimalOptimal`, `LinearProgramming.exists_isCombinedLPOptimal_iff_isLexPrimalOptimal`.
- `LinearProgramming.IsCombinedLPDualFeasible`, `LinearProgramming.IsCombinedLPDualOptimal`, `LinearProgramming.combinedLP_weak_duality`, `LinearProgramming.exists_isCombinedLPDualOptimal_of_nondegenerateBasis`.
- `LinearProgramming.combinedStdMatrix`, `LinearProgramming.exists_basis_subset_of_combinedStdMatrix_basis`, `LinearProgramming.isLexPrimalOptimal_basisPrimalVec_Icc_of_Ioo`.
- `LinearProgramming.polyhedral_eq_convexHull_finset_of_bounded`, `LinearProgramming.lowerEnvelope_isPiecewiseAffineOn_of_finset`, `LinearProgramming.twoLevelPolyhedral_isPiecewiseAffineOn_and_continuousOn`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence of two-level lexicographic LP optimality with combined LP optimality, basis containment under small objective weights, and continuity/piecewise-affinity of bounded polyhedral value functions. (17 declarations; Fortuny-Amat & McCarl 1981)

**Sources**: [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Gal 1994](https://doi.org/10.1515/9783110871203), *Postoptimal Analyses, Parametric Programming, and Related Topics*; [Fortuny-Amat & McCarl 1981](https://doi.org/10.1057/jors.1981.156), *A Representation and Economic Interpretation of a Two-Level Programming Problem*


### Unrestricted-Variable Inequality Linear Programming Duality

`PaperLib.Optimization.LinearProgramming.UnrestrictedDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/LinearProgramming/UnrestrictedDual.lean) · 63 public theorems · 9 definitions · 897 lines

This module develops primal–dual linear programming theory for inequality-constrained linear programs with **sign-unrestricted** primal variables $\min \{c^\top x : A x \ge b\}$ ($x \in K^n$) and dual $\max \{b^\top y : A^\top y = c,\; y \ge 0\}$ ($y \in K^m$):

1. **Primal–dual definitions and row-stacked decompositions**: sign-unrestricted inequality primal feasibility (`IsUnrestrictedIneqPrimalFeasible`), primal optimality (`IsUnrestrictedIneqPrimalOptimal`), dual feasibility (`IsUnrestrictedIneqDualFeasible`), and dual optimality (`IsUnrestrictedIneqDualOptimal`), together with two-block `Matrix.fromRows` characterizations (`isUnrestrictedIneqPrimalFeasible_fromRows_iff`, `fromRows_transpose_mulVec`, `isUnrestrictedIneqDualFeasible_fromRows_iff`) and Sigma-indexed scenario row stacking (`sigmaRowMatrix`, `isUnrestrictedIneqPrimalFeasible_sigmaRowMatrix_iff`, `sigmaRowMatrix_transpose_mulVec`, `sigma_dotProduct`, `isUnrestrictedIneqDualFeasible_sigmaRowMatrix_iff`).
2. **Weak duality and complementary slackness**: weak duality over ordered commutative semirings (`unrestrictedIneq_weak_duality`), exact duality-gap identities (`unrestrictedIneq_primalObj_sub_dualObj_eq`, `unrestrictedIneq_primalObj_sub_dualObj_eq_of_transpose_mulVec_eq`), and complementary slackness optimality characterizations (`unrestrictedIneq_complementary_slackness_iff`, `isUnrestrictedIneqPrimalOptimal_of_complementary_slackness`, `isUnrestrictedIneqDualOptimal_of_complementary_slackness`).
3. **Unconditional strong duality over linearly ordered fields**: variable-splitting reduction $x = x^+ - x^-$ (`Matrix.fromCols A (-A)`, `Sum.elim c (-c)`) and dual standard-form transposition yielding lower-bound dual feasibility (`exists_isUnrestrictedIneqDualFeasible_le_dotProduct_of_forall_le`), universal lower-bound duality (`forall_le_dotProduct_iff_exists_isUnrestrictedIneqDualFeasible`), primal/dual optimality transfer, zero-gap characterizations, simultaneous attainment from joint feasibility or boundedness below, and `ℝ`-valued `sInf`/`sSup` optimal-value identities.
4. **Nontrivial `Fin 2` witnesses and hypothesis sharpness**: positive and negative witnesses on `Fin 2 → ℝ` for all four predicates, an explicit coupled `2 × 2` strong-duality witness whose primal optimal vector has a strictly negative coordinate (`exists_unrestrictedIneqStrongDuality_neg_coord_witness_fin2`), and sharpness counterexamples on `Fin 2 → ℚ` and `Fin 2 → ℝ` when primal feasibility is omitted.

**Main declarations**

- `LinearProgramming.IsUnrestrictedIneqPrimalFeasible`, `LinearProgramming.IsUnrestrictedIneqPrimalOptimal`, `LinearProgramming.IsUnrestrictedIneqDualFeasible`, `LinearProgramming.IsUnrestrictedIneqDualOptimal`.
- `LinearProgramming.isUnrestrictedIneqPrimalFeasible_fromRows_iff`, `LinearProgramming.fromRows_transpose_mulVec`, `LinearProgramming.isUnrestrictedIneqDualFeasible_fromRows_iff`, `LinearProgramming.sigmaRowMatrix`, `LinearProgramming.isUnrestrictedIneqPrimalFeasible_sigmaRowMatrix_iff`, `LinearProgramming.sigmaRowMatrix_transpose_mulVec`, `LinearProgramming.sigma_dotProduct`, `LinearProgramming.isUnrestrictedIneqDualFeasible_sigmaRowMatrix_iff`.
- `LinearProgramming.unrestrictedIneq_weak_duality`, `LinearProgramming.unrestrictedIneq_primalObj_sub_dualObj_eq`, `LinearProgramming.unrestrictedIneq_primalObj_sub_dualObj_eq_of_transpose_mulVec_eq`, `LinearProgramming.unrestrictedIneq_complementary_slackness_iff`, `LinearProgramming.isUnrestrictedIneqPrimalOptimal_of_complementary_slackness`, `LinearProgramming.isUnrestrictedIneqDualOptimal_of_complementary_slackness`.
- `LinearProgramming.exists_isUnrestrictedIneqDualFeasible_le_dotProduct_of_forall_le`, `LinearProgramming.forall_le_dotProduct_iff_exists_isUnrestrictedIneqDualFeasible`, `LinearProgramming.exists_isUnrestrictedIneqDualFeasible_of_isUnrestrictedIneqPrimalOptimal`, `LinearProgramming.exists_isUnrestrictedIneqDualOptimal_of_isUnrestrictedIneqPrimalOptimal`, `LinearProgramming.exists_isUnrestrictedIneqPrimalFeasible_of_isUnrestrictedIneqDualOptimal`, `LinearProgramming.exists_isUnrestrictedIneqPrimalOptimal_of_isUnrestrictedIneqDualOptimal`, `LinearProgramming.isUnrestrictedIneqPrimalOptimal_iff_exists_isUnrestrictedIneqDualFeasible_eq`, `LinearProgramming.isUnrestrictedIneqDualOptimal_iff_exists_isUnrestrictedIneqPrimalFeasible_eq`, `LinearProgramming.exists_isUnrestrictedIneqPrimalOptimal_and_dualOptimal_of_feasible`, `LinearProgramming.exists_isUnrestrictedIneqPrimalOptimal_and_dualOptimal_of_bddBelow`, `LinearProgramming.IsUnrestrictedIneqPrimalOptimal.dotProduct_eq_sInf`, `LinearProgramming.IsUnrestrictedIneqDualOptimal.dotProduct_eq_sSup`, `LinearProgramming.sInf_unrestrictedIneqPrimalObj_eq_sSup_unrestrictedIneqDualObj_of_feasible`, `LinearProgramming.sInf_unrestrictedIneqPrimalObj_eq_sSup_unrestrictedIneqDualObj_of_bddBelow`.
- `LinearProgramming.exists_unrestrictedIneqStrongDuality_neg_coord_witness_fin2`, `LinearProgramming.exists_forall_le_not_exists_isUnrestrictedIneqDualFeasible_fin2`, `LinearProgramming.exists_forall_le_not_exists_isUnrestrictedIneqDualFeasible_fin2_rat`, `LinearProgramming.exists_forall_le_not_exists_isUnrestrictedIneqDualFeasible_fin2_real`.

**Literature-linked results**

- *theorem, close match* — Proves weak and unconditional strong duality, complementary slackness, inhomogeneous Farkas characterization of affine lower bounds, and sInf = sSup equality for unrestricted inequality LPs. (63 declarations; Schrijver 2003)

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


