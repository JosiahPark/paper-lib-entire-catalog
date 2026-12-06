# Integer Programming — Farkas – SplitBranchBound

Area `PaperLib.Optimization.IntegerProgramming` of DeepMind's PaperLib: 152 modules, 6,795 public theorems, 1,385 definitions. This file is part 2 of 3 (72 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Farkas` | 10 | Nonnegative Farkas Alternatives for Inequality, Equality, and Mixed Systems |
| `FormulationSymmetry` | 26 | Mixed-Integer Linear Programs and Formulation Symmetries |
| `GhouilaHouri` | 41 | Ghouila-Houri Equitable Bicoloring Characterization and Interval-Row Total Unimodularity |
| `GomoryMixedInteger` | 95 | Gomory Mixed-Integer Cuts and Stage-1/Stage-2 Cut Polynomials |
| `GraverBasis` | 65 | Graver Bases, Conformal Decompositions, and Separable Convex Augmentation |
| `GraverEdges` | 40 | Graver Primitivity, Polyhedral Edges, Monotone Trajectories, and Integer Rounding |
| `HalfspaceSystem` | 25 | Integer Half-Space Feasibility Systems, Polyhedral Bridges, and Base Cases |
| `IntegerHull/ConeDuality` | 11 | Rational Coordinate Points and Simultaneous `ℚ`/`ℝ` Weyl–Minkowski Cone Duality |
| `IntegerHull/Meyer` | 10 | Meyer's Theorem on Mixed-Integer and Pure Integer Hulls |
| `IntegerHull/MinkowskiWeyl` | 9 | Rational Affine Minkowski–Weyl Decomposition and Extreme-Point Attainment |
| `IntervalMatrix` | 22 | Interval Matrices and the Heller–Tompkins–Fulkerson–Gross Total Unimodularity Theorem |
| `KernelProximity` | 10 | Linear Programming Box-Equality Vertices and Minimal-Support Kernel Proximity |
| `KnapsackCover/BalasZemel` | 39 | Balas--Zemel Facet Characterization for Minimal Cover Inequalities |
| `KnapsackCover/Basic` | 70 | Knapsack Polytopes, Minimal Cover Cuts, Facets, and Balas Lifting |
| `KnapsackCover/SequenceIndependent` | 56 | Sequence-Independent Lifting for 0--1 Knapsack Cover Cuts |
| `LagrangianCut/Basic` | 39 | Binary Lagrangian Cuts, Zou--Ahmed--Sun Duality, and Finite Decomposition Convergence |
| `LagrangianCut/SquareMinCut` | 28 | Square-Minimization Cuts (SMCs) for Binary Lagrangian Decomposition |
| `LeftMatchingLP` | 51 | Left-Perfect Bipartite Matching Linear Program and Dual Integrality |
| `LexMonge` | 6 | Lexicographic 3D Monge Sequences and Slice-Wise Separation |
| `LogicBasedBenders` | 40 | Logic-Based Benders Decomposition: Bounding Functions, Cut Linearization, and Finite Termination |
| `LotSizing/CostModel` | 107 | Discrete-Time Lot-Sizing Cost Model with Quantity Discounts and Deterioration |
| `LotSizing/DynamicProgram` | 45 | General Interval-Separable Bellman Dynamic Programming |
| `LotSizing/MilpFormulation` | 25 | Uncapacitated Single-Item Lot-Sizing MILP and LP Relaxation |
| `LotSizing/Schedule` | 86 | Finite-Horizon Discrete Lot-Sizing Replenishment Schedules |
| `LovaszSchrijver` | 110 | Lovász–Schrijver Lift-and-Project Closures, Cook–Dash Face Preservation, and Orbit Barycenters |
| `MilpRepresentable` | 24 | MILP-Representable Sets, Finite Linear Attainment, and Parametric Semicontinuity |
| `MixedIntegerQuadratic/ConstraintStability` | 26 | Uniform Hoffman Error Bounds and Parametric MIQP Constraint Stability |
| `MixedIntegerQuadratic/Defs` | 120 | Parametric Mixed-Integer Quadratic Programming Definitions and Matrix Rationality |
| `MixedIntegerQuadratic/QuadraticAttainment` | 17 | Parametric MIQP Global Attainment and Integral-Rational Recession Cone Decomposition |
| `MixedIntegerQuadratic/QuadraticStability` | 20 | Parametric MIQP Sublevel Stability, Coercive & Bounded-Recession Criteria, and Counterexamples |
| `MixedIntegerQuadratic/QuadraticValue` | 14 | Parametric MIQP Value Semicontinuity and Joint Continuity |
| `MixedIntegerQuadratic/RecessionCone` | 25 | Recession-Cone Quadratic Decomposition and Indefinite Continuous QP Stability |
| `MixedIntegerRounding` | 39 | Mixed-Integer Rounding Inequalities and Complemented Knapsack Sets |
| `MixedIntegerRoundingExt` | 27 | Mixed-Integer Rounding Cuts and Dominance over Chvátal–Gomory Rounding |
| `Motzkin` | 20 | Gordan and Motzkin Theorems of the Alternative |
| `MultilinearEnvelope` | 38 | Polyhedral Marginal Envelopes, McCormick Equivalence, and Extended-Real Infima |
| `MultilinearGrid` | 32 | Rectangular Grids and Multilinear Interpolation of Lookup Tables |
| `Multiparametric/Basic` | 68 | Multiparametric 0--1 Combinatorial Optimization and Algorithm A-$Q$ |
| `Multiparametric/Interval` | 36 | Interval Objective-Space Multiparametric Reduction |
| `Multiparametric/Relaxation` | 29 | Totally Unimodular Binary Equality Polyhedra and Threshold Functions |
| `MultipleChoiceRLT` | 133 | Multiple-Choice RLT1 Bilinear Linearization and Guignard Row-Column Splitting |
| `NormalizedHilbertHeight` | 95 | Normalized Extreme-Ray Generators, Hilbert Basis Height, and Strong Hilbert Basis Conjecture |
| `PolyhedralLift` | 49 | Polyhedral Lifting for Interval-Bounded Variables and Conic Scaling |
| `PolyhedralSeparation` | 4 | Active-Coordinate Polyhedral Separation via Motzkin's Transposition Theorem |
| `PolyhedronFacetCount` | 10 | Polyhedral Facet Counts and Intrinsic Irredundant Presentations |
| `Presolve/Activity` | 76 | Matrix Incidence Bipartite Graphs, Row Activities, and Single-Row Propagation |
| `Presolve/Binarization` | 32 | Shifted Binary Expansion of Bounded Integer Variables |
| `PrimalIntegral` | 22 | Primal Gap and Primal Integral Metrics for Optimization Heuristics |
| `ProgressiveHedging` | 76 | Progressive Hedging Decomposition and Scenario Bundle Splitting |
| `QUBO` | 71 | Quadratic Unconstrained Binary Optimization and Ising Spin Models |
| `QuadraticFree/Basic` | 120 | Homogeneous Quadratic-Free Sets, Non-Expansive Sphere Maps, and Exposing Sequences |
| `QuadraticFree/HomogeneousCharacterization` | 10 | Characterization of Full-Dimensional Maximal Homogeneous Quadratic-Free Sets |
| `QuantileClosure` | 63 | Quantile Cuts and Iterated Quantile Closures for Finite-Support Chance Constraints |
| `RealPolyhedra` | 23 | Real Affine Minkowski–Weyl Decomposition, Finite Unions of Polyhedra, and Dini Exchange |
| `RectanglePacking/Basic` | 51 | Disjunctive Big-$M$ Formulations for Two-Dimensional Axis-Aligned Rectangle Packing |
| `RectanglePacking/BilinearProduct` | 49 | Glover–McCormick Linearization of Continuous-Binary Products |
| `ReducedCostFixing` | 101 | Reduced-Cost Variable Fixing and Overlapping Block Consistency Propagation |
| `RelaxationComplexity` | 33 | Polyhedral Relaxations, Relaxation Complexity, and the Discrete Standard Simplex |
| `RelaxationLowerBound` | 8 | Averkov–Schymura Lower Bound on Polyhedral Relaxation Complexity |
| `RowPartitionTU` | 24 | Row-Partitioned `{0, 1}` Total Unimodularity and Integral Linear Programming Attainment |
| `SOS2Grid` | 50 | Special Ordered Sets of Type 2 (`SOS2`) and One-Dimensional Breakpoint Grids |
| `SemiContinuous/Basic` | 39 | Semi-Continuous Variables: Polyhedral Geometry, Convex Hulls, and Jeroslow–Vielma Impossibility |
| `SemiContinuous/Formulations` | 22 | Big-$M$ and Indicator Formulations of Semi-Continuous Variables |
| `SequentialGmi` | 57 | Sequential Gomory Mixed-Integer Cuts and Degree-Exponential Sensitivity Pullbacks |
| `SetPartitioning` | 15 | Polyhedral 1-Skeletons, Quasi-Integrality, and Set-Partitioning Polyhedra |
| `SheraliAdams` | 100 | Sherali–Adams Lift-and-Project Hierarchy |
| `SignPartitionTU` | 9 | Ghouila–Houri Characterization, Laminar Incidence Matrices, and TU Integer LP Duality |
| `SimplexTruncation` | 14 | Linear Extrema on Finite Convex Hulls and Polytope Half-Space Truncation |
| `SmallSolution` | 9 | Integer Linear Programming Small-Solution Bounds and Extreme-Point Estimates |
| `Sos2/Basic` | 29 | Special Ordered Sets of Type 2 (SOS2) and Piecewise-Linear Breakpoint Graphs |
| `Sos2/Repair` | 34 | SOS2 Index-Interval Branching and Coordinate Repair |
| `SplitBranchBound` | 29 | General Split-Disjunction Branch-and-Bound Trees for Mixed-Integer Programs |

### Nonnegative Farkas Alternatives for Inequality, Equality, and Mixed Systems

`PaperLib.Optimization.IntegerProgramming.Farkas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/Farkas.lean) · 10 public theorems · 0 definitions · 356 lines

This module derives the standard nonnegative-variable forms of Farkas's lemma over an arbitrary linearly ordered field `K` from the Fourier–Motzkin feasibility alternative `Matrix.exists_mulVec_le_iff_not_exists_dual` in `PaperLib.Optimization.IntegerProgramming.Basic`.

**Main declarations**

- `Matrix.exists_nonneg_mulVec_le_iff`, `Matrix.exists_nonneg_mulVec_le_iff_vecMul`, `Matrix.xor_exists_nonneg_mulVec_le`: nonnegative Farkas alternative for `x ≥ 0, A *ᵥ x ≤ b`.
- `Matrix.exists_nonneg_mulVec_le_and_eq_iff`, `Matrix.xor_exists_nonneg_mulVec_le_and_eq`: nonnegative Farkas alternative for mixed systems `x ≥ 0, A *ᵥ x ≤ b, E *ᵥ x = d`.
- `Matrix.exists_nonneg_mulVec_eq_iff`, `Matrix.xor_exists_nonneg_mulVec_eq`: nonnegative Farkas alternative for standard-form equality systems `x ≥ 0, A *ᵥ x = b`.
- `Matrix.exists_nontrivial_nonneg_mulVec_le_separation`, `Matrix.exists_nontrivial_nonneg_mulVec_eq_separation`, `Matrix.exists_nontrivial_nonneg_mulVec_le_and_eq_separation`: explicit positive and negative separation witnesses on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence and exclusive-or nonnegative Farkas lemmas for inequality, mixed inequality-equality, and standard-form equality systems over arbitrary linearly ordered fields. (10 declarations; Dantzig & Curtis Eaves 1973; Bachem & Kern 1992; Mangasarian 1994)

**Sources**: [Bachem & Kern 1992](https://doi.org/10.1007/978-3-642-58152-6), *Linear Programming Duality*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Dantzig & Curtis Eaves 1973](https://doi.org/10.1016/0097-3165(73)90004-6), *Fourier-Motzkin elimination and its dual*


### Mixed-Integer Linear Programs and Formulation Symmetries

`PaperLib.Optimization.IntegerProgramming.FormulationSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/FormulationSymmetry.lean) · 26 public theorems · 7 definitions · 346 lines

Permutation symmetry groups of mixed-integer linear programs (`LinearMIP`), semantic MIP symmetries (`LinearMIP.IsSymmetry`) and syntactic formulation symmetries (`LinearMIP.IsFormulationSymmetry`) under standard Lean axioms, subgroup inclusion `formulationSymmetrySubgroup ≤ symmetrySubgroup`, and sharpness counterexamples showing strict inclusion under row scaling and the necessity of integrality-set invariance.

**Main declarations**

- **Linear MIPs and MIP symmetries**: `Optimization.LinearMIP`, `Optimization.LinearMIP.Feasible`, `Optimization.LinearMIP.feasibleSet`, `Optimization.LinearMIP.feasibleSet_eq_inter`, `Optimization.LinearMIP.feasible_iff_mem_inter`, `Optimization.LinearMIP.IsSymmetry`, `Optimization.LinearMIP.isSymmetry_one`, `Optimization.LinearMIP.IsSymmetry.mul`, `Optimization.LinearMIP.IsSymmetry.inv`, `Optimization.LinearMIP.symmetrySubgroup`, `Optimization.LinearMIP.IsSymmetry.vecPerm_inv_c`, `Optimization.LinearMIP.IsSymmetry.vecPerm_c`.
- **Formulation symmetries and soundness**: `Optimization.LinearMIP.IsFormulationSymmetry`, `Optimization.LinearMIP.isFormulationSymmetry_one`, `Optimization.LinearMIP.IsFormulationSymmetry.mul`, `Optimization.LinearMIP.IsFormulationSymmetry.inv`, `Optimization.LinearMIP.formulationSymmetrySubgroup`, `Optimization.LinearMIP.IsFormulationSymmetry.isSymmetry`, `Optimization.LinearMIP.formulationSymmetrySubgroup_le_symmetrySubgroup`.
- **Sharpness counterexamples**: `Optimization.exists_isSymmetry_not_isFormulationSymmetry`, `Optimization.exists_matrix_perm_not_isSymmetry_without_intVars`.

**Literature-linked results**

- *theorem, exact match* — Proves subgroup inclusion of formulation symmetries inside semantic MIP symmetries, objective invariance, and strict separation counterexamples under row scaling. (26 declarations; Margot 2009; Liberti 2010; Pfetsch & Rehn 2018)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Margot 2009](https://doi.org/10.1007/978-3-540-68279-0_17), *Symmetry in Integer Linear Programming*; [Liberti 2010](https://doi.org/10.1007/s10107-010-0351-0), *Reformulations in mathematical programming: automatic symmetry detection and exploitation*; [Pfetsch & Rehn 2018](https://doi.org/10.1007/s12532-018-0140-y), *A computational comparison of symmetry handling methods for mixed integer programs*


### Ghouila-Houri Equitable Bicoloring Characterization and Interval-Row Total Unimodularity

`PaperLib.Optimization.IntegerProgramming.GhouilaHouri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/GhouilaHouri.lean) · 41 public theorems · 7 definitions · 696 lines

This module proves Ghouila-Houri's equitable bicoloring characterization of totally unimodular integer matrices over arbitrary row and column index types together with the consecutive-ones (order-interval) total unimodularity theorem over arbitrary commutative rings:

- **Equitable column and row bicolorings**: `Matrix.HasEquitableColBicoloring A` asserts that every finite column subset `S : Finset n` admits a `±1` coloring `σ : n → ℤ` whose signed row sums `∑ j ∈ S, A i j * σ j` lie in `{-1, 0, 1}` for all `i : m`; `Matrix.HasEquitableRowBicoloring A` is the dual row formulation (`Aᵀ.HasEquitableColBicoloring`).
- **Ghouila-Houri theorem**: for any `A : Matrix m n ℤ`, `A.IsTotallyUnimodular ↔ A.HasEquitableColBicoloring` and `A.IsTotallyUnimodular ↔ A.HasEquitableRowBicoloring`. Sufficiency inducts on square minor order via cofactor signs, `mul_adjugate`, `adjugate_mul`, and parity of `y + σ`; necessity extracts an integer point of the rounded half-vector box polytope via Hoffman–Kruskal integer-hull exactness on each `F : Finset m` and lifts to `m` by finiteness of `S → Bool`.
- **Alternating signs and consecutive-ones total unimodularity**: `Matrix.alternatingSign S` assigns alternating `±1` signs along `S.sort (· ≤ ·)`, yielding sums in `{0, 1}` on lower sets and in `{-1, 0, 1}` on order-connected sets. Consequently, over any commutative ring `R`, every matrix whose rows satisfy `Matrix.IsIntervalRow` (or columns satisfy `Matrix.IsIntervalCol`) is totally unimodular.
- **Separation witnesses on `Fin 3`**: `Matrix.upperTriOnesFin3` satisfies `IsIntervalRow`, `HasEquitableColBicoloring`, and `IsTotallyUnimodular`, whereas `Matrix.cyclicOnesFin3` (`det = 2`) refutes all three properties.

**Main declarations**

- `Matrix.HasEquitableColBicoloring`, `Matrix.HasEquitableRowBicoloring`, `Matrix.hasEquitableRowBicoloring_iff_transpose`, `Matrix.HasEquitableColBicoloring.submatrix`, `Matrix.HasEquitableRowBicoloring.submatrix`.
- `Matrix.isTotallyUnimodular_iff_hasEquitableColBicoloring`, `Matrix.isTotallyUnimodular_iff_hasEquitableRowBicoloring`, `Matrix.isTotallyUnimodular_of_int_equitableColBicoloring`, `Matrix.isTotallyUnimodular_of_int_equitableRowBicoloring`.
- `Matrix.alternatingSign`, `Matrix.sum_alternatingSign_mem_zero_one`, `Matrix.sum_alternatingSign_mem_zero_one_of_isLowerSet`, `Matrix.sum_mul_alternatingSign_mem_zero_one_of_isLowerSet`, `Matrix.sum_alternatingSign_mem_of_ordConnected`.
- `Matrix.IsIntervalRow`, `Matrix.IsIntervalCol`, `Matrix.isTotallyUnimodular_of_intervalRows`, `Matrix.isTotallyUnimodular_of_intervalCols`.
- `Matrix.upperTriOnesFin3`, `Matrix.cyclicOnesFin3`, `Matrix.exists_ghouilaHouri_intervalRow_separation`.

**Literature-linked results**

- *theorem, exact match* — Proves Ghouila-Houri's equitable bicoloring equivalence for total unimodularity over arbitrary index types and deduces total unimodularity of order-interval matrices over any commutative ring. (41 declarations; Camion 1965; Fulkerson & Gross 1965; Hoffman & Kruskal 1957; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Camion 1965](https://doi.org/10.1090/s0002-9939-1965-0180568-2), *Characterization of Totally Unimodular Matrices*; [Fulkerson & Gross 1965](https://doi.org/10.2140/pjm.1965.15.835), *Incidence matrices and interval graphs*; [Hoffman & Kruskal 1957](https://doi.org/10.1515/9781400881987-014), *Integral Boundary Points of Convex Polyhedra*


### Gomory Mixed-Integer Cuts and Stage-1/Stage-2 Cut Polynomials

`PaperLib.Optimization.IntegerProgramming.GomoryMixedInteger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/GomoryMixedInteger.lean) · 95 public theorems · 30 definitions · 1,455 lines

Flags: 2 formalization caveats

This module develops Gomory mixed-integer (GMI) cutting planes, their Stage-1 hyperplane arrangement in dual multiplier space, degree-2 piecewise polynomial representations on arrangement cells, and simultaneous `K`-cut polynomial lifts:

- **GMI cut coefficients and validity**: fractional-form (`Optimization.gmiFracCoeff`, `Optimization.gmiCutFracCoeffs`, `Optimization.gmiCutFracRhs`), cleared-denominator (`Optimization.gmiClearedCoeff`, `Optimization.gmiClearedRhs`, `Optimization.gmiCutCoeffs`, `Optimization.gmiCutRhs`), halfspace `≤`-form (`Optimization.gmiCutLeCoeffs`, `Optimization.gmiCutLeRhs`), mixed-integer continuous coefficients (`Optimization.gmiMixedContCoeff`, `Optimization.gmiMixedClearedContCoeff`), equivalence after clearing `(1 - f₀) > 0`, global bounds `0 ≤ gmiClearedCoeff f₀ fᵢ ≤ gmiClearedRhs f₀ ≤ 1 / 4`, mixed-integer and pure-integer cut validity (`Optimization.gmiMixedCut_valid_of_eq`, `Optimization.gmiCut_valid_of_eq`), and slack-eliminated GMI cuts for integer inequality systems `A x ≤ b` (`Optimization.gmiSlackCutLeCoeffs`, `Optimization.gmiSlackCutLeRhs`, `Optimization.gmiCutSlack_valid_of_le`).
- **GMI hyperplane arrangement and degree-2 cell polynomials**: affine hyperplane polynomials (`Optimization.affinePoly`), the Stage-1 GMI hyperplane list (`Optimization.gmiHyperplanesList`, `Optimization.gmiHyperplanes`) with degree `≤ 1` and count `≤ 8 * (n + 1) * (⌈U⌉₊ + 1) ^ 2 * (⌈Matrix.maxColL1Norm A⌉₊ + 1) * (⌈Matrix.vecL1Norm b⌉₊ + 1)` (reusing `Matrix.vecL1Norm`, `Matrix.colL1Norm`, and `Matrix.maxColL1Norm`), sign-pattern invariance of floors and `fᵢ ≤ f₀` (`Optimization.gmi_floors_and_cmp_eq_of_signVector_eq`), degree-2 cell polynomials and packed substitution (`Optimization.packCutPolys`, `Optimization.gmiCellPolys`, `Optimization.gmiCutLeCellPolys`, `Optimization.gmiCutLeSubst`), and degree-`2d` pullback (`Optimization.totalDegree_bind₁_gmiCellPolys_le`).
- **Simultaneous multi-cut GMI lifts and witness**: simultaneous `K`-cut coordinate packing (`Optimization.simPackEquiv`, `Optimization.simPack`, `Optimization.simUnpack`), lifted hyperplanes (`Optimization.simGmiHyperplanes`) of degree `≤ 1`, degree-2 simultaneous cell substitutions (`Optimization.simGmiCellPolys`, `Optimization.simGmiCutLeSubst`) with degree-`2d` pullback (`Optimization.totalDegree_bind₁_simGmi_le`), and a concrete LP-vertex separation witness on `Fin 2` (`Optimization.gmiCut_separates_fin_two`).

**Main declarations**

- `Optimization.gmiFracCoeff`, `Optimization.gmiClearedCoeff`, `Optimization.gmiClearedRhs`, `Optimization.gmiMixedContCoeff`, `Optimization.gmiMixedClearedContCoeff`, `Optimization.gmiCutFracCoeffs`, `Optimization.gmiCutFracRhs`, `Optimization.gmiCutCoeffs`, `Optimization.gmiCutRhs`, `Optimization.gmiCutLeCoeffs`, `Optimization.gmiCutLeRhs`, `Optimization.gmiMixedCut_valid_of_eq`, `Optimization.gmiCut_valid_of_eq`, `Optimization.gmiSlackCutLeCoeffs`, `Optimization.gmiSlackCutLeRhs`, `Optimization.gmiCutSlack_valid_of_le`: GMI cut formulas, clearing, and validity.
- `Optimization.abs_dotProduct_le_mul_vecL1Norm`, `Optimization.affinePoly`, `Optimization.gmiHyperplanesList`, `Optimization.gmiHyperplanes`, `Optimization.gmiHyperplanes_length_le`, `Optimization.gmi_floors_and_cmp_eq_of_signVector_eq`, `Optimization.packCutPolys`, `Optimization.gmiCellPolys`, `Optimization.gmiCutLeCellPolys`, `Optimization.gmiCutLeSubst`, `Optimization.gmiCellPolys_eval_eq_of_sign_eq`, `Optimization.gmiCutLeSubst_eval_eq_of_sign_eq`, `Optimization.totalDegree_bind₁_gmiCellPolys_le`: Stage-1 hyperplanes and degree-`2d` pullback.
- `Optimization.simPackEquiv`, `Optimization.simPack`, `Optimization.simUnpack`, `Optimization.simGmiHyperplanes`, `Optimization.simGmiCellPolys`, `Optimization.simGmiCutLeSubst`, `Optimization.simGmiCutLeSubst_eval_eq_of_sign_eq`, `Optimization.totalDegree_bind₁_simGmi_le`: simultaneous `K`-cut GMI lifts.
- `Optimization.gmiCut_separates_fin_two`: concrete `Fin 2` separation witness.

**Literature-linked results**

- *theorem, close match* — Proves mixed-integer and pure-integer GMI cut validity, global coefficient bounds, cellwise degree-2 polynomial exactness off the fractionality hyperplane arrangement, and K-cut lift properties. (95 declarations; Gomory 2009; Cornuéjols 2007; Nemhauser & Wolsey 1990; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Gomory 2009](https://doi.org/10.1007/978-3-540-68279-0_4), *Outline of an Algorithm for Integer Solutions to Linear Programs and An Algorithm for the Mixed Integer Problem*; [Cornuéjols 2007](https://doi.org/10.1007/s10107-006-0086-0), *Valid inequalities for mixed integer linear programs*; [Nemhauser & Wolsey 1990](https://doi.org/10.1007/bf01585752), *A recursive procedure to generate all cuts for 0–1 mixed integer programs*


### Graver Bases, Conformal Decompositions, and Separable Convex Augmentation

`PaperLib.Optimization.IntegerProgramming.GraverBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/GraverBasis.lean) · 65 public theorems · 8 definitions · 1,424 lines

This module develops the general theory of conformal partial orders, orthant-Hilbert decompositions, Graver bases, Cook–Fonlupt–Schrijver and Sebő conformal cardinality bounds, test sets, separable convex optimality, and exact Graver-best augmentation for box-constrained linear integer systems:

- **Conformal partial order**: `ConformalLe`, `ConformalLt`, and `SameOrthant` over linearly ordered rings, coordinatewise monotonicity, $\ell_1$-norm strict monotonicity, and conformal partial-sum box containment.
- **Orthants and sign vectors**: `orthant` indexed by `n → Bool`, additive and nonnegative scaling closure, sign-vector covering, and conformal order characterization inside a fixed orthant.
- **Graver bases and Hilbert bases**: `Matrix.graverBasis` as $\sqsubseteq$-minimal nonzero elements of `LinearMap.ker A.mulVecLin`, the orthant-Hilbert decomposition `Matrix.graverBasis_eq_biUnion_hilbertBasis` reusing `Matrix.hilbertBasis`, and finiteness `Matrix.graverBasis_finite` via Dickson's lemma (`Set.IsPWO.pi`).
- **Unconditional conformal Graver decomposition and cardinality bounds**: `Matrix.exists_conformal_graver_sum`, the Cook–Fonlupt–Schrijver bound `Matrix.exists_conformal_graver_sum_card_le_two_mul_finrank_sub_one` ($r \le 2k - 1$), the Sebő bound `Matrix.exists_conformal_graver_sum_card_le_two_mul_sub_two` ($r \le 2n - 2$ for $n \ge 2$), and a sharp $n = 1$ counterexample showing $n \ge 2$ is necessary.
- **Box-constrained feasibility, test sets, separable convexity, and augmentation**: `Matrix.feasibleSet`, `IsTestSet`, finite kernel-box test sets, conformal bounded trajectory `Matrix.conformal_partial_sum_mem_feasibleSet`, Graver test-set optimality for separable convex objectives `Matrix.graverBasis_isTestSet_separable_convex`, exact well-founded Graver-best augmentation `graverBestAugment`, and nontrivial `Fin 2` separation witnesses.

**Main declarations**

- `ConformalLe`, `ConformalLt`, `SameOrthant`, `conformalLe_sum_of_conformalLe`, `add_sum_mem_Icc_of_conformalLe`: conformal partial order, sign compatibility, and box containment.
- `orthant`, `sameOrthant_iff_exists_orthant`, `conformalLe_iff_of_mem_orthant`: coordinate orthants and sign-vector covering.
- `Matrix.graverBasis`, `Matrix.graverBasis_eq_biUnion_hilbertBasis`, `Matrix.graverBasis_finite`: Graver basis, orthant-Hilbert identity, and Dickson finiteness.
- `Matrix.exists_conformal_graver_sum`, `Matrix.exists_conformal_graver_sum_card_le_two_mul_finrank_sub_one`, `Matrix.exists_conformal_graver_sum_card_le_two_mul_sub_two`, `Matrix.not_exists_conformal_graver_sum_card_le_two_mul_sub_two_fin_one`: conformal Graver decomposition, $2k - 1$ and $2n - 2$ bounds, and $n = 1$ sharpness.
- `Matrix.feasibleSet`, `IsTestSet`, `Matrix.conformal_partial_sum_mem_feasibleSet`, `Matrix.graverBasis_isTestSet_separable_convex`, `Matrix.graverBasis_inter_Icc_isTestSet_separable_convex`, `graverBestAugment`, `graverBestAugment_isMinOn`: test sets, separable convex optimality, and Graver-best augmentation.

**Literature-linked results**

- *theorem, exact match* — Proves orthant-Hilbert decomposition and Dickson finiteness of Graver bases, conformal Graver decomposition with Cook-Fonlupt-Schrijver / Sebo support bounds, and separable convex optimality of Graver augmentation. (65 declarations; Graver 1975; Cook, Fonlupt & Schrijver 1986; Hemmecke, Onn & Weismantel 2009; De Loera, Hemmecke & Köppe 2012)

**Sources**: [De Loera, Hemmecke & Köppe 2012](https://doi.org/10.1137/1.9781611972443), *Algebraic and Geometric Ideas in the Theory of Discrete Optimization*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Graver 1975](https://doi.org/10.1007/bf01681344), *On the foundations of linear and integer linear programming I*; [Hemmecke, Onn & Weismantel 2009](https://doi.org/10.1007/s10107-009-0276-7), *A polynomial oracle-time algorithm for convex integer minimization*; [Cook, Fonlupt & Schrijver 1986](https://doi.org/10.1016/0095-8956(86)90064-x), *An integer analogue of Carathéodory's theorem*


### Graver Primitivity, Polyhedral Edges, Monotone Trajectories, and Integer Rounding

`PaperLib.Optimization.IntegerProgramming.GraverEdges` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/GraverEdges.lean) · 40 public theorems · 4 definitions · 997 lines

This module connects Graver bases of integer matrices to polyhedral edge geometry, unimodular and totally unimodular extreme-point integrality, monotone conformal augmentation trajectories, and convex integer rounding.

**Main declarations**

- `Matrix.fromCols_neg_one_isTotallyUnimodular_iff`, `Matrix.IsTotallyUnimodular.fromCols_neg_one`, `Matrix.neg_one_fromCols_isTotallyUnimodular_iff`, `Matrix.IsTotallyUnimodular.neg_one_fromCols`.
- `Matrix.not_dvd_graverBasis_of_one_lt`, `Matrix.gcd_natAbs_eq_one_of_mem_graverBasis`, `Matrix.eq_zsmul_of_mem_graverBasis_of_smul_eq`, `Matrix.IsTotallyUnimodular.abs_le_one_of_mem_graverBasis`, `Matrix.graverBasis_unit_step_isMinOn_separable_convex`.
- `IsPolyhedronEdge`, `Matrix.standardPolyhedron`, `Matrix.eqBoxPolyhedron`, `Matrix.IsUnimodular`, `Matrix.exists_graverBasis_zsmul_of_isExtreme_segment_eqBoxPolyhedron`, `Matrix.exists_graverBasis_zsmul_of_isExtreme_segment_standardPolyhedron`, `Matrix.IsUnimodular.extremePoints_standardPolyhedron_subset_intPoints`, `Matrix.IsUnimodular.exists_graverBasis_zsmul_of_isPolyhedronEdge_standardPolyhedron`, `Matrix.IsTotallyUnimodular.extremePoints_standardPolyhedron_subset_intPoints`, `Matrix.IsTotallyUnimodular.extremePoints_eqBoxPolyhedron_subset_intPoints`, `Matrix.IsTotallyUnimodular.exists_graverBasis_zsmul_of_isPolyhedronEdge_standardPolyhedron`, `Matrix.IsTotallyUnimodular.exists_graverBasis_zsmul_of_isPolyhedronEdge_eqBoxPolyhedron`.
- `convexOn_sub_le_sub_of_sameSign`, `convexOn_int_le_of_min_on_Icc`, `Matrix.exists_monotone_conformal_graver_trajectory`, `convexOn_floor_le_or_ceil_le_of_int_min`, `exists_int_round_mem_Icc_sum_le`.

**Literature-linked results**

- *theorem, exact match* — Proves coprimality of Graver basis elements, collinearity of standard-form and box-equality polyhedral edges with Graver elements, unimodular/TU vertex integrality, and proximity rounding. (40 declarations; Graver 1975; Sturmfels & Thomas 1997; De Loera, Hemmecke & Köppe 2012; Hoffman & Kruskal 1957)

**Sources**: [De Loera, Hemmecke & Köppe 2012](https://doi.org/10.1137/1.9781611972443), *Algebraic and Geometric Ideas in the Theory of Discrete Optimization*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Graver 1975](https://doi.org/10.1007/bf01681344), *On the foundations of linear and integer linear programming I*; [Sturmfels & Thomas 1997](https://doi.org/10.1007/bf02614622), *Variation of cost functions in integer programming*; [Hoffman & Kruskal 1957](https://doi.org/10.1515/9781400881987-014), *Integral Boundary Points of Convex Polyhedra*


### Integer Half-Space Feasibility Systems, Polyhedral Bridges, and Base Cases

`PaperLib.Optimization.IntegerProgramming.HalfspaceSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/HalfspaceSystem.lean) · 25 public theorems · 9 definitions · 826 lines

This module formalizes finite-dimensional integer linear half-space feasibility problems `A *ᵥ x ≤ b` (`Optimization.IntHalfspaceProblem`), bridges them to rational polyhedra and integer hulls in `ℝ^n`, provides an equality-and-box system constructor (`ofEqAndBox`) and an injective prefix-free binary encoding (`encodeIntHalfspaceProblem`), and proves unconditional polynomial-time base cases (`numRows = 0` and `numVars = 0`) and an integrality-gap sharpness witness under standard Lean axioms.

**Main declarations**

- `Optimization.IntHalfspaceProblem`, `Optimization.IntHalfspaceProblem.IsFeasible`, `Optimization.IntHalfspaceProblem.realPolyhedron`, `Optimization.IntHalfspaceProblem.isRationalPolyhedron_realPolyhedron`, `Optimization.IntHalfspaceProblem.isFeasible_iff_realPolyhedron_inter_intPoints_nonempty`, `Optimization.IntHalfspaceProblem.isFeasible_iff_integerHull_nonempty`: integer half-space systems and equivalence with lattice-point nonemptiness and integer hulls of rational polyhedra.
- `Optimization.IntHalfspaceProblem.ofEqAndBox`, `Optimization.IntHalfspaceProblem.ofEqAndBox_toIntList`, `Optimization.IntHalfspaceProblem.isFeasible_ofEqAndBox_iff`: encoding integer linear equality systems `Aeq *ᵥ y = beq` with box bounds `ℓ ≤ y ≤ u` as half-space systems.
- `Optimization.IntHalfspaceProblem.toIntList`, `Optimization.encodeIntHalfspaceProblem`, `Optimization.encodeIntHalfspaceProblem_injective`, `Optimization.length_encodeIntHalfspaceProblem_le`, `Optimization.intHalfspaceFeasibleLanguage`: prefix-free binary encoding, injectivity, explicit logarithmic bit-length upper bound, and feasibility decision language.
- `Optimization.IntHalfspaceProblem.isFeasible_of_numRows_eq_zero`, `Optimization.intHalfspaceFeasibleZeroRows_inP`, `Optimization.IntHalfspaceProblem.isFeasible_of_numVars_eq_zero_iff`, `Optimization.intHalfspaceFeasibleZeroVars_inP`, `Optimization.exists_realPolyhedron_nonempty_and_not_isFeasible`: unconditional polynomial-time base cases and integrality-gap sharpness witness proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves equivalence between integer half-space feasibility and lattice points in Matrix.halfspacePolyhedron together with encoding injectivity and polynomial-time decoding. (25 declarations; Papadimitriou 1981; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Papadimitriou 1981](https://doi.org/10.1145/322276.322287), *On the complexity of integer programming*


### Rational Coordinate Points and Simultaneous `ℚ`/`ℝ` Weyl–Minkowski Cone Duality

`PaperLib.Optimization.IntegerProgramming.IntegerHull.ConeDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/IntegerHull/ConeDuality.lean) · 11 public theorems · 5 definitions · 476 lines

This module develops rational coordinate points (`ratPoints`) in `n → ℝ` and simultaneous rational/real Weyl–Minkowski polyhedral cone duality:

- Rational coordinate vectors (`ratPoints`) in `n → ℝ` and their algebraic closure properties (`intPoints_subset_ratPoints`, `zero_mem_ratPoints`, `add_mem_ratPoints`, `neg_mem_ratPoints`, `sub_mem_ratPoints`, `rat_smul_mem_ratPoints`).
- Simultaneous rational and real Minkowski cone generation (`exists_finset_int_pointedCone_hull_eq`): every homogeneous rational half-space cone `{z | A *ᵥ z ≤ 0}` is generated simultaneously over `ℚ` and over `ℝ` by a single finite set of integer vectors.
- Simultaneous rational and real Weyl cone representation (`exists_rat_matrix_pointedCone_hull_eq`): every finitely generated rational cone is cut out simultaneously over `ℚ` and over `ℝ` by a single finite rational linear inequality system `{z | H *ᵥ z ≤ 0}`.

**Main declarations**

- `ratPoints`, `ratPoints_def`, `mem_ratPoints_iff`, `ratCast_mem_ratPoints`, `intPoints_subset_ratPoints`, `zero_mem_ratPoints`, `add_mem_ratPoints`, `neg_mem_ratPoints`, `sub_mem_ratPoints`, `rat_smul_mem_ratPoints`: rational coordinate vectors in `n → ℝ`.
- `exists_finset_int_pointedCone_hull_eq`: simultaneous `ℚ`/`ℝ` Minkowski cone generation by integer rays.
- `exists_rat_matrix_pointedCone_hull_eq`: simultaneous `ℚ`/`ℝ` Weyl cone representation by rational half-spaces.

**Literature-linked results**

- *theorem, exact match* — Proves simultaneous Q/R Minkowski integer-vector generation of rational half-space cones and simultaneous Q/R Weyl inequality representation of finitely generated rational cones. (11 declarations; Conforti, Cornuéjols & Zambelli 2014; Ziegler 1995; Nemhauser & Wolsey 1988)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Meyer's Theorem on Mixed-Integer and Pure Integer Hulls

`PaperLib.Optimization.IntegerProgramming.IntegerHull.Meyer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/IntegerHull/Meyer.lean) · 10 public theorems · 0 definitions · 452 lines

This module proves Meyer's theorem on rational polyhedrality of mixed-integer and pure integer hulls of rational polyhedra in finite-dimensional coordinate spaces, together with `[Nontrivial]` separation and active witnesses:

- Mixed-integer Meyer's theorem (`isRationalPolyhedron_mixedIntegerHull`, `recessionCone_mixedIntegerHull`): for any finite coordinate type `n`, subset `I : Set n`, and rational polyhedron `P`, `mixedIntegerHull I P` is a rational polyhedron, and whenever `P ∩ mixedIntPoints I` is nonempty its recession cone coincides with `Set.recessionCone ℝ P`.
- Pure integer hull and product specializations (`isRationalPolyhedron_integerHull`, `recessionCone_integerHull`, `isRationalPolyhedron_mixedIntegerHull_sum`, `recessionCone_mixedIntegerHull_sum`).
- Non-vacuity and separation witnesses (`half_mem_ratPoints_fin_two`, `sqrt_two_notMem_ratPoints_fin_two`, `exists_nontrivial_ratPoints_separation`, `exists_nontrivial_integerHull_strict_subset_isRationalPolyhedron`).

**Main declarations**

- `isRationalPolyhedron_mixedIntegerHull`, `recessionCone_mixedIntegerHull`: Meyer's theorem for mixed-integer hulls.
- `isRationalPolyhedron_integerHull`, `recessionCone_integerHull`: Meyer's theorem for pure integer hulls.
- `isRationalPolyhedron_mixedIntegerHull_sum`, `recessionCone_mixedIntegerHull_sum`: product specialization on `n₁ ⊕ n₂`.
- `half_mem_ratPoints_fin_two`, `sqrt_two_notMem_ratPoints_fin_two`, `exists_nontrivial_ratPoints_separation`, `exists_nontrivial_integerHull_strict_subset_isRationalPolyhedron`: separation and active witnesses on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves Meyer's theorem that the mixed-integer hull and pure integer hull of any rational polyhedron are rational polyhedra sharing its recession cone whenever feasible. (10 declarations; Meyer 1974; Conforti, Cornuéjols & Zambelli 2014; Nemhauser & Wolsey 1988)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Meyer 1974](https://doi.org/10.1007/bf01585518), *On the existence of optimal solutions to integer and mixed-integer programming problems*


### Rational Affine Minkowski–Weyl Decomposition and Extreme-Point Attainment

`PaperLib.Optimization.IntegerProgramming.IntegerHull.MinkowskiWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/IntegerHull/MinkowskiWeyl.lean) · 9 public theorems · 1 definitions · 479 lines

This module establishes the rational affine Minkowski–Weyl decomposition for rational polyhedra in `n → ℝ`, together with bounded polytope specializations and rational extreme-point LP attainment:

- Forward and converse rational affine Minkowski–Weyl decomposition (`exists_finset_conv_add_cone_of_isRationalPolyhedron`, `isRationalPolyhedron_convexHull_add_cone`, `recessionCone_convexHull_add_cone`, `isRationalPolyhedron_nonempty_iff_exists_conv_add_cone`).
- Bounded rational polytopes (`exists_finset_convexHull_of_isRationalPolyhedron_of_isBounded`), finiteness and rationality of extreme points (`extremePoints_finite_of_isRationalPolyhedron`, `extremePoints_subset_ratPoints_of_isRationalPolyhedron`), Krein–Milman recovery (`convexHull_extremePoints_of_isRationalPolyhedron_of_isBounded`), and linear objective attainment at rational extreme points (`exists_mem_extremePoints_isMaxOn_of_isRationalPolyhedron`).

**Main declarations**

- `exists_finset_conv_add_cone_of_isRationalPolyhedron`, `isRationalPolyhedron_convexHull_add_cone`, `recessionCone_convexHull_add_cone`, `isRationalPolyhedron_nonempty_iff_exists_conv_add_cone`: rational affine Minkowski–Weyl decomposition and recession cone identification.
- `exists_finset_convexHull_of_isRationalPolyhedron_of_isBounded`, `extremePoints_finite_of_isRationalPolyhedron`, `extremePoints_subset_ratPoints_of_isRationalPolyhedron`, `convexHull_extremePoints_of_isRationalPolyhedron_of_isBounded`, `exists_mem_extremePoints_isMaxOn_of_isRationalPolyhedron`: bounded rational polytopes, extreme points, and linear objective attainment.

**Literature-linked results**

- *theorem, exact match* — Proves the rational affine Minkowski-Weyl decomposition P = conv(V) + cone(R), finiteness and rationality of extreme points, and linear objective attainment at rational extreme points. (9 declarations; Conforti, Cornuéjols & Zambelli 2014; Ziegler 1995; Nemhauser & Wolsey 1988)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Interval Matrices and the Heller–Tompkins–Fulkerson–Gross Total Unimodularity Theorem

`PaperLib.Optimization.IntegerProgramming.IntervalMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/IntervalMatrix.lean) · 22 public theorems · 4 definitions · 558 lines

This module develops row consecutive-ones matrices (`Matrix.HasRowConsecutiveOnes`), permutable interval matrices (`Matrix.IsIntervalMatrix`), the Heller–Tompkins (1956) and Fulkerson–Gross (1965) total unimodularity theorem via upper-bidiagonal column differencing, Hoffman–Kruskal integer-hull exactness for interval-matrix polyhedra, and separation witnesses against the odd-cycle edge-sum matrix:

- **Row consecutive-ones property**: `Matrix.HasRowConsecutiveOnes A` holds when every entry of `A : Matrix m (Fin d) R` belongs to `{0, 1}` and every row is order-convex on `1`-entries (`j₁ ≤ j ≤ j₂` and `A i j₁ = A i j₂ = 1` implies `A i j = 1`), proved closed under arbitrary row maps and monotone column submatrices (`Matrix.HasRowConsecutiveOnes.submatrix_monotone`) and equivalent to each row's `1`-support being empty or a `Finset.IsConsecutiveInterval` (`Matrix.hasRowConsecutiveOnes_iff_isConsecutiveInterval`).
- **Interval matrices**: `Matrix.IsIntervalMatrix A` holds when `A : Matrix m n R` admits a column bijection `σ : n ≃ Fin d` ordering each row's `1`s consecutively, closed under row submatrices (`Matrix.IsIntervalMatrix.submatrix_left`) and arbitrary row maps paired with column equivalences (`Matrix.IsIntervalMatrix.submatrix_equiv`).
- **Heller–Tompkins–Fulkerson–Gross total unimodularity**: over any commutative ring `R`, every `HasRowConsecutiveOnes` matrix (`Matrix.HasRowConsecutiveOnes.isTotallyUnimodular`) and every `IsIntervalMatrix` (`Matrix.IsIntervalMatrix.isTotallyUnimodular`) is totally unimodular. Any `k × k` minor with injective columns is reordered via `Finset.orderEmbOfFin` and a column permutation `τ : Equiv.Perm (Fin k)` (changing the determinant by `±1`) into a consecutive-ones square matrix `B`, whose product `B * D` with the unit upper-bidiagonal matrix `D` (`det D = 1`) has difference-or-unit rows (`Matrix.isTotallyUnimodular_of_differenceOrUnitRows`).
- **Integer hulls and separation witnesses**: integer-hull exactness for bounded half-space polyhedra and two-sided box-and-row systems of interval matrices, together with positive witnesses (`Matrix.prefixIntervalThree`) and negative separation from `oddCycleSumMatrix`.

**Main declarations**

- `Matrix.HasRowConsecutiveOnes`, `Matrix.hasRowConsecutiveOnes_def`, `Matrix.hasRowConsecutiveOnes_iff`, `Matrix.HasRowConsecutiveOnes.entry_eq_zero_or_one`, `Matrix.HasRowConsecutiveOnes.eq_one_of_le_of_le`, `Matrix.HasRowConsecutiveOnes.submatrix_monotone`, `Matrix.hasRowConsecutiveOnes_iff_isConsecutiveInterval`: row consecutive-ones `{0, 1}` matrices and characterization via `Finset.IsConsecutiveInterval`.
- `Matrix.IsIntervalMatrix`, `Matrix.isIntervalMatrix_def`, `Matrix.isIntervalMatrix_iff`, `Matrix.HasRowConsecutiveOnes.isIntervalMatrix`, `Matrix.IsIntervalMatrix.submatrix_left`, `Matrix.IsIntervalMatrix.submatrix_equiv`: column-permutable interval matrices.
- `Matrix.HasRowConsecutiveOnes.isTotallyUnimodular`, `Matrix.IsIntervalMatrix.isTotallyUnimodular`: Heller–Tompkins–Fulkerson–Gross total unimodularity theorem over arbitrary commutative rings.
- `Matrix.IsIntervalMatrix.integerHull_halfspacePolyhedron_eq`, `Matrix.IsIntervalMatrix.integerHull_box_inter_eq`: integer-hull exactness for interval-matrix systems.
- `Matrix.prefixIntervalThree`, `Matrix.prefixIntervalThree_def`, `Matrix.prefixIntervalThree_apply`, `Matrix.hasRowConsecutiveOnes_prefixIntervalThree`, `Matrix.isIntervalMatrix_prefixIntervalThree`, `Matrix.isTotallyUnimodular_prefixIntervalThree`, `Matrix.not_isIntervalMatrix_oddCycleSumMatrix`, `Matrix.exists_nontrivial_intervalMatrix_separation`: concrete positive, negative, and separation witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Proves the Heller-Tompkins-Fulkerson-Gross total unimodularity theorem for row consecutive-ones and interval matrices via bidiagonal column differencing and deduces integer-hull exactness. (22 declarations; Fulkerson & Gross 1965; Heller & Tompkins 1957; Hoffman & Kruskal 1957; Nemhauser & Wolsey 1988)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Fulkerson & Gross 1965](https://doi.org/10.2140/pjm.1965.15.835), *Incidence matrices and interval graphs*; [Heller & Tompkins 1957](https://doi.org/10.1515/9781400881987-015), *An Extension of a Theorem of Dantzig’s*; [Hoffman & Kruskal 1957](https://doi.org/10.1515/9781400881987-014), *Integral Boundary Points of Convex Polyhedra*


### Linear Programming Box-Equality Vertices and Minimal-Support Kernel Proximity

`PaperLib.Optimization.IntegerProgramming.KernelProximity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/KernelProximity.lean) · 10 public theorems · 6 definitions · 974 lines

This module develops combinatorial determinant representations, linear-independence minor extraction, computable rational vertex formulas for equality-and-box linear programs, and minimal-support integer kernel proximity bounds under standard Lean axioms.

**Main declarations**

- `Matrix.permInvCount`, `Matrix.permInvCount_def`, `Matrix.permInvCount_le`, `Matrix.det_eq_sum_injFun`: inversion count for finite-domain endomaps and expression of `Matrix.det` as the signed sum over injective functions `Fin r → Fin r`.
- `Matrix.exists_rows_det_ne_zero_of_linearIndependent`: over any field `K`, a matrix `B : Matrix (Fin k) (Fin r) K` with linearly independent columns satisfies `r ≤ k` and admits an `r × r` invertible submatrix `B.submatrix rows id`.
- `Optimization.boxVertexDenom`, `Optimization.boxVertexDenom_def`, `Optimization.boxVertexVec`, `Optimization.boxVertexVec_def`, `Optimization.boxVertexVec_apply`: computable Cramér denominator and numerator vector for box-constrained linear equality vertices using `List.finRange` operations.
- `Optimization.exists_boxEquality_rational_vertex`: existence of a small-minor rational vertex for any feasible rational box-equality system `(A.map Int.cast) *ᵥ y = b`, `ℓ ≤ y ≤ u`.
- `Optimization.exists_boxEquality_int_near_rational`: minimal-support integer kernel proximity bound around any scaled rational feasible point `v / Dpos`.
- `Optimization.exists_nontrivial_boxEquality_vertex_proximity`: concrete non-vacuity witness on a nontrivial `(2, 3)` system with fractional vertex denominator `D = 3 > 1` and nearby feasible integer point.

**Literature-linked results**

- *theorem, close match* — Proves explicit rational Cramer formulas for extreme points of equality-and-box linear programs and subdeterminant proximity bounds between LP vertices and integer solutions. (10 declarations; Cook, Gerards, Schrijver & Tardos 1986; Eisenbrand & Weismantel 2018; Papadimitriou 1981)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [De Loera, Hemmecke & Köppe 2012](https://doi.org/10.1137/1.9781611972443), *Algebraic and Geometric Ideas in the Theory of Discrete Optimization*; [Cook, Gerards, Schrijver & Tardos 1986](https://doi.org/10.1007/bf01582230), *Sensitivity theorems in integer linear programming*; [Eisenbrand & Weismantel 2018](https://doi.org/10.1137/1.9781611975031.52), *Proximity results and faster algorithms for Integer Programming using the Steinitz Lemma*; [Papadimitriou 1981](https://doi.org/10.1145/322276.322287), *On the complexity of integer programming*


### Balas--Zemel Facet Characterization for Minimal Cover Inequalities

`PaperLib.Optimization.IntegerProgramming.KnapsackCover.BalasZemel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/KnapsackCover/BalasZemel.lean) · 39 public theorems · 8 definitions · 826 lines

Polyhedral characterization of facets of the 0--1 knapsack polytope arising from lifting a minimal cover inequality (Balas and Zemel 1978; Conforti, Cornuéjols, and Zambelli 2014):

- `tierIndex`, `balasZemelJ`, `balasZemelI`: tier index $h(z)$ and partition $(I, J)$ of $\iota \setminus C$.
- `balasZemelSubsets`, `balasZemelMatrix`, `balasZemelRhs`, `balasZemelPolyhedron`: half-space polyhedron $T = \{\delta \in \mathbb{R}^J : M\delta \le r\}$ via `Matrix.halfspacePolyhedron` and `TauCeti.polyhedron`.
- `balasZemelOuterCoeffs`, `balasZemelLift_valid_knapsackPoints`, `balasZemelLift_valid_of_mem_polyhedron`, `balas_zemel_isFacet_iff`, `balas_zemel_facet_witness_fin_four`: validity, facet characterization, and `Fin 4` witness.

**Public declarations** (extracted from source; the module docstring lists none)

`tierIndex`, `tierIndex_lt_card`, `prefixSum_tierIndex_le`, `lt_prefixSum_tierIndex_succ`, `tierIndex_eq_iff`, `monotone_tierIndex`, `balasZemelJ`, `balasZemelI`, `liftingFn_eq_tierIndex_of_mem_balasZemelI`, `tierIndex_succ_lt_card_of_mem_balasZemelJ`, `liftingFn_eq_tierIndex_add_one_of_mem_balasZemelJ`, `balasZemelSubsets`, `balasZemelMatrix`, `balasZemelRhs`, `balasZemelPolyhedron`, `balasZemelPolyhedron_eq_tauCeti_polyhedron`, `convex_balasZemelPolyhedron`, `isClosed_balasZemelPolyhedron`, `mem_extremePoints_balasZemelPolyhedron_iff`, `balasZemelOuterCoeffs`, `balasZemelLift_valid_knapsackPoints`, `balasZemelLift_valid_of_mem_polyhedron`, `balas_zemel_isFacet_iff`, `balas_zemel_facet_witness_fin_four`

**Literature-linked results**

- *theorem, exact match* — Proves validity of Balas-Zemel lifted minimal cover cuts and the exact correspondence between facets of the 0-1 knapsack polytope lifted from a minimal cover and extreme points of balasZemelPolyhedron. (39 declarations; Balas & Zemel 1978; Balas 1975; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Balas & Zemel 1978](https://doi.org/10.1137/0134010), *Facets of the Knapsack Polytope From Minimal Covers*; [Balas 1975](https://doi.org/10.1007/bf01580440), *Facets of the knapsack polytope*


### Knapsack Polytopes, Minimal Cover Cuts, Facets, and Balas Lifting

`PaperLib.Optimization.IntegerProgramming.KnapsackCover.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/KnapsackCover/Basic.lean) · 70 public theorems · 12 definitions · 853 lines

Flags: 1 formalization caveat

Polyhedral and cutting-plane infrastructure for the 0--1 knapsack set over `ι → ℝ`:

- **0--1 knapsack polytope** (`knapsackPoints`, `knapsackPolytope`): finiteness, convexity, polytopality (`Convex.IsPolytope`), compactness, down-closure, `knapsackPolytope_linear_le`, and full-dimensionality (`affineSpan = ⊤`, `Convex.affineDim = Fintype.card ι`).
- **Hyperplane faces and facets** (`cutHyperplaneFace`, `tightKnapsackPoints`): convex-hull face representation and span/annihilator characterizations of `Convex.IsFacet`.
- **Minimal covers and cuts** (`IsCover`, `IsMinimalCover`, `liftedCutCoeffs`): nonemptiness, `2 ≤ C.card`, cover-cut validity on `knapsackPolytope`, and lifted cut coefficients.
- **Balas (1975) lifting theory** (`maxCoverPack`, `liftingFn`, `sortedWeights`, `prefixSum`, `coverExcess`): single-variable lifting optimality (`liftingFn_eq_sSup_valid`), closed forms `balas_liftingFn_eq_zero` / `balas_liftingFn_eq_of_mem_Ioc`, exact-lifting facet theorem (`isFacet_cutHyperplaneFace_of_eq_liftingFn`), and `minimalCover_separation_witness_fin_four`.

**Public declarations** (extracted from source; the module docstring lists none)

`knapsackPoints`, `knapsackPolytope`, `knapsackPolytope_linear_le`, `finite_knapsackPoints`, `convex_knapsackPolytope`, `isPolytope_knapsackPolytope`, `isCompact_knapsackPolytope`, `single_one_mem_knapsackPoints`, `indicator_mem_knapsackPoints_iff`, `knapsackPoints_down_closed`, `affineSpan_knapsackPolytope_eq_top`, `finrank_vectorSpan_knapsackPolytope`, `affineDim_knapsackPolytope`, `cutHyperplaneFace`, `tightKnapsackPoints`, `isFace_cutHyperplaneFace`, `cutHyperplaneFace_eq_convexHull_tightKnapsackPoints`, `isFacet_cutHyperplaneFace_iff_span_eq_top`, `isFacet_cutHyperplaneFace_iff_forall_eq_zero`, `IsCover`, `IsCover.nonempty`, `IsMinimalCover`, `IsMinimalCover.nonempty`, `IsMinimalCover.two_le_card`, `liftedCutCoeffs`, `sum_liftedCutCoeffs_mul`, `coverCut_valid_knapsackPoints`, `coverCut_valid_knapsackPolytope`, `maxCoverPack`, `exists_subset_sum_le_and_card_eq`, `liftingFn`, `liftingFn_nonneg`, `liftingFn_le_card_sub_one`, `monotone_liftingFn`, `liftingFn_mono`, `le_liftingFn_of_forall`, `liftingFn_single_valid_knapsackPoints`, `liftingFn_single_valid`, `liftingFn_eq_sSup_valid`, `sortedWeights` …

**Literature-linked results**

- *theorem, exact match* — Proves full-dimensionality of the 0-1 knapsack polytope, validity of minimal cover cuts, Balas's closed-form piecewise-constant formula for the lifting function, and facet-defining exact lifting. (70 declarations; Balas 1975; Conforti, Cornuéjols & Zambelli 2014; Nemhauser & Wolsey 1988)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Balas 1975](https://doi.org/10.1007/bf01580440), *Facets of the knapsack polytope*


### Sequence-Independent Lifting for 0--1 Knapsack Cover Cuts

`PaperLib.Optimization.IntegerProgramming.KnapsackCover.SequenceIndependent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/KnapsackCover/SequenceIndependent.lean) · 56 public theorems · 9 definitions · 833 lines

Flags: 1 formalization caveat

Sequence-independent superadditive lifting for 0--1 knapsack minimal cover cuts (Wolsey 1977; Gu--Nemhauser--Savelsbergh 2000).

**Public declarations** (extracted from source; the module docstring lists none)

`wolsey_superadditive_lifting_valid_knapsackPoints`, `wolsey_superadditive_lifting_valid`, `IsUndominatedLiftingFnOn`, `IsUndominatedLiftingFn`, `guRho`, `guRho_zero`, `guRho_antitone`, `guRho_le_sortedWeights`, `guRho_eq_zero_of_le`, `flatInterval`, `slopedInterval`, `slopedInterval_nonempty_iff`, `flatInterval_subset_Ioc_balas`, `slopedInterval_subset_Ioc_balas`, `flatInterval_subset_Ioc`, `slopedInterval_subset_Ioc`, `sortedWeights_pos_of_mem`, `prefixSum_strictMonoOn`, `flatInterval_disjoint_flatInterval`, `slopedInterval_disjoint_slopedInterval`, `flatInterval_disjoint_slopedInterval`, `exists_mem_flatInterval_or_slopedInterval_of_mem_Ioc`, `gnsLiftingFn`, `gnsLiftingFn_eq_of_mem_flatInterval`, `gnsLiftingFn_eq_of_mem_slopedInterval`, `gnsLiftingFn_le_liftingFn`, `gnsLiftingFn_nonneg`, `stepPrefixSum`, `stepLiftingFn`, `stepLiftingFn_eq_of_mem_flat`, `stepLiftingFn_eq_of_mem_sloped`, `stepLiftingFn_isSuperadditiveOn_of_v_zero`, `stepLiftingFn_isSuperadditiveOn`, `gnsLiftingFn_eq_stepLiftingFn`, `gnsStandardWeight`, `gnsLiftingFn_superadditiveOn_gns`, `gnsLiftingFn_undominated_gns`, `gns_lifting_valid`, `gns_lifting_witness_fin_four`

**Literature-linked results**

- *theorem, exact match* — Proves Wolsey's superadditive sequence-independent lifting validity theorem and superadditivity, undominatedness, and knapsack validity of the Gu-Nemhauser-Savelsbergh lifting function. (56 declarations; Wolsey 1977; Gu, Nemhauser & Savelsbergh 2000; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Wolsey 1977](https://doi.org/10.1287/moor.2.1.66), *Valid Inequalities and Superadditivity for 0–1 Integer Programs*; [Gu, Nemhauser & Savelsbergh 2000](https://doi.org/10.1023/a:1009841107478), *Sequence Independent Lifting in Mixed Integer Programming*


### Binary Lagrangian Cuts, Zou--Ahmed--Sun Duality, and Finite Decomposition Convergence

`PaperLib.Optimization.IntegerProgramming.LagrangianCut.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/LagrangianCut/Basic.lean) · 39 public theorems · 7 definitions · 840 lines

Optimization infrastructure over `ℝ` for two-stage stochastic mixed-integer programs with binary first-stage state variables (Zou--Ahmed--Sun 2019; Yang--Rhodes--Yang--Roald--Ntaimo 2023):

1. **Binary Lagrangian relaxation**: `lagrangianRelaxation f zHat lam` minimizing `f z + lam ⬝ᵥ (zHat - z)` over binary vectors `z : ι → ℝ`, establishing boundedness below, infimal characterization, attainment at a binary vector, weak-duality bound `lagrangianRelaxation f zHat lam ≤ f zHat`, concavity, and continuity in `lam`.
2. **Lagrangian optimality cuts & Zou--Ahmed--Sun strong duality**: `lagrangianCut v lam zHat z`, exactness at `zHat`, Benders cut validity (`IsBendersCut`) on `{z | IsBinaryVec z}`, the binary penalty identity `(fun i ↦ M * (2 * zHat i - 1)) ⬝ᵥ (zHat - z) = M * H` (`H` the binary Hamming gap), exactness and global dual optimality of the Zou--Ahmed--Sun penalty multiplier, supremum representation `sSup (Set.range (lagrangianRelaxation f zHat)) = f zHat`, and equivalence with the joint-space MILP Lagrangian relaxation via `infimalValue`.
3. **Multi-scenario Lagrangian master & finite binary decomposition convergence**: clean predicate `LagrangianMasterFeasible`, `masterCutFeasibleSet`, `lagrangianMasterObj`, `lagrangianMasterLowerBound`, lower-bound and cut-monotonicity properties, and finite convergence `lagrangian_decomposition_finite_termination` (monotone lower bounds, antitone upper bounds, non-repetition of non-terminal binary states, `nonterm.ncard ≤ 2 ^ card ι₀`, global optimality at a repeat index `T ≤ 2 ^ card ι₀`, and relative-gap inclusion).
4. **Wait-and-see, stochastic, and robust ordering**: `ws_le_stochastic_le_robust` ordering the wait-and-see expectation, two-stage stochastic optimum, and min-max robust optimum.
5. **Non-vacuity & sharpness witnesses**: `Fin 2` witnesses for nonconvex binary recourse with a strict `lam = 0` relaxation gap closed by the Zou--Ahmed--Sun multiplier, a concrete 2-step finite decomposition convergence trajectory, and strict `WS < SP < RO` separation.

**Main declarations**

- **Binary Lagrangian relaxation**: `lagrangianRelaxation`, `lagrangianRelaxation_def`, `lagrangianRelaxation_apply`, `bddBelow_lagrangianRelaxationImage`, `lagrangianRelaxation_le`, `le_lagrangianRelaxation`, `exists_isBinaryVec_lagrangianRelaxation_eq`, `lagrangianRelaxation_le_self`, `concaveOn_lagrangianRelaxation`, `continuous_lagrangianRelaxation`.
- **Lagrangian cuts & Zou--Ahmed--Sun strong duality**: `lagrangianCut`, `lagrangianCut_def`, `lagrangianCut_apply`, `lagrangianCut_self`, `isBendersCut_lagrangianCut`, `lagrangianCut_isBendersCut_of_le`, `binaryPenalty_dotProduct_sub`, `lagrangianRelaxation_binaryPenalty_eq`, `exists_lagrangianRelaxation_eq_self`, `sSup_range_lagrangianRelaxation_eq`, `bddBelow_lagrangianRelaxation_joint`, `lagrangianRelaxation_infimalValue_eq`.
- **Multi-scenario master & finite decomposition convergence**: `LagrangianMasterFeasible`, `lagrangianMasterFeasible_def`, `lagrangianMasterFeasible_iff`, `masterCutFeasibleSet`, `masterCutFeasibleSet_def`, `mem_masterCutFeasibleSet_iff`, `lagrangianMasterObj`, `lagrangianMasterObj_def`, `lagrangianMasterObj_apply`, `lagrangianMasterLowerBound`, `lagrangianMasterLowerBound_def`, `lagrangianMasterLowerBound_apply`, `lagrangianMasterFeasible_self`, `isMinOn_lagrangianMaster_le_true_obj`, `lagrangianMasterLowerBound_le_true_obj`, `lagrangianMasterLowerBound_mono_cuts`, `lagrangian_decomposition_finite_termination`.
- **Wait-and-see, stochastic, and robust bounds**: `waitAndSee_le_stochastic`, `stochastic_le_robust`, `ws_le_stochastic_le_robust`.
- **Non-vacuity & sharpness witnesses**: `exists_nontrivial_lagrangianRelaxation_strict_gap_and_exact`, `exists_nontrivial_lagrangian_decomposition_two_step`, `exists_nontrivial_ws_lt_stochastic_lt_robust`.

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Zou, Ahmed & Sun 2018](https://doi.org/10.1007/s10107-018-1249-5), *Stochastic dual dynamic integer programming*; [Benders 1962](https://doi.org/10.1007/bf01386316), *Partitioning procedures for solving mixed-variables programming problems*; [Laporte & Louveaux 1993](https://doi.org/10.1016/0167-6377(93)90002-x), *The integer L-shaped method for stochastic integer programs with complete recourse*


### Square-Minimization Cuts (SMCs) for Binary Lagrangian Decomposition

`PaperLib.Optimization.IntegerProgramming.LagrangianCut.SquareMinCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/LagrangianCut/SquareMinCut.lean) · 28 public theorems · 4 definitions · 504 lines

Flags: 1 formalization caveat

Optimization infrastructure over `ℝ` developing square-minimization cuts (SMCs; Yang--Rhodes--Yang--Roald--Ntaimo 2023) for binary two-stage stochastic mixed-integer programs:

1. **SMC feasible set and quadratic slope objective**: `smcFeasibleSet f zHat v₀`, the `δ`-tolerance superlevel set `smcDeltaFeasibleSet f zHat δ`, and the squared Euclidean slope norm `smcNormSq lam = ∑ i, lam i ^ 2`, with continuity, nonnegativity, and zero characterization.
2. **Convexity, closedness, nonemptiness, existence, and uniqueness**: `convex_smcFeasibleSet`, `isClosed_smcFeasibleSet`, `smcFeasibleSet_nonempty`, `smcDeltaFeasibleSet_nonempty`, `existsUnique_smc_minimizer` (and `existsUnique_smcDelta_minimizer`), equivalence with minimizing `Real.sqrt (smcNormSq lam)` (`isMinOn_sqrt_smcNormSq_iff`), and the canonical choice `smcMinimizer` with its `_spec`, `_mem`, `_isMinOn`, `_le`, `_eq_of_isMinOn`, and exact-dual dominance API.
3. **Cut validity, exactness at `δ = 0`, and finite decomposition convergence**: `isBendersCut_smc`, anchor exactness and global dual optimality `smc_tight_of_eq`, and finite termination `smc_delta_zero_finite_termination` of binary Lagrangian decomposition using SMC cuts at `δ = 0`.
4. **Sharpness and steep-vs-flat witnesses**: `exists_smc_not_tight_of_delta_pos` (`δ > 0` produces a unique SMC minimizer with strictly non-tight anchor cut height `(1 - δ) * f zHat`) and `exists_nontrivial_smc_strictly_flatter_than_steep` (on `Fin 1 → ℝ`, the SMC minimizer `![-17 / 10]` dominates a steeper exact multiplier `![-5]` in slope norm and recovers `f ![1]` exactly).

**Main declarations**

- **SMC feasible sets & objective**: `smcFeasibleSet`, `smcFeasibleSet_def`, `mem_smcFeasibleSet_iff`, `smcDeltaFeasibleSet`, `smcDeltaFeasibleSet_def`, `mem_smcDeltaFeasibleSet_iff`, `smcNormSq`, `smcNormSq_def`, `smcNormSq_apply`, `smcNormSq_nonneg`, `smcNormSq_eq_zero_iff`, `continuous_smcNormSq`.
- **Existence, uniqueness & canonical minimizer**: `convex_smcFeasibleSet`, `isClosed_smcFeasibleSet`, `smcFeasibleSet_nonempty`, `smcDeltaFeasibleSet_nonempty`, `isMinOn_sqrt_smcNormSq_iff`, `existsUnique_smc_minimizer`, `existsUnique_smcDelta_minimizer`, `smcMinimizer`, `smcMinimizer_def`, `smcMinimizer_spec`, `smcMinimizer_mem`, `smcMinimizer_isMinOn`, `smcMinimizer_le`, `smcMinimizer_le_of_lagrangianRelaxation_eq`, `smcMinimizer_eq_of_isMinOn`.
- **Cut validity, exactness & finite convergence**: `isBendersCut_smc`, `smc_tight_of_eq`, `smc_delta_zero_finite_termination`.
- **Sharpness & steep-vs-flat witnesses**: `exists_smc_not_tight_of_delta_pos`, `exists_nontrivial_smc_strictly_flatter_than_steep`.

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Zou, Ahmed & Sun 2018](https://doi.org/10.1007/s10107-018-1249-5), *Stochastic dual dynamic integer programming*; [Magnanti & Wong 1981](https://doi.org/10.1287/opre.29.3.464), *Accelerating Benders Decomposition: Algorithmic Enhancement and Model Selection Criteria*; [Laporte & Louveaux 1993](https://doi.org/10.1016/0167-6377(93)90002-x), *The integer L-shaped method for stochastic integer programs with complete recourse*


### Left-Perfect Bipartite Matching Linear Program and Dual Integrality

`PaperLib.Optimization.IntegerProgramming.LeftMatchingLP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/LeftMatchingLP.lean) · 51 public theorems · 15 definitions · 1,097 lines

Develops primal–dual linear programming, complementary slackness, integer-hull exactness, tight-edge dual slice bounds, and primal/dual integrality for maximum-weight left-perfect (`U`-perfect) bipartite matching on `G : SimpleGraph (U ⊕ V)` under standard Lean axioms.

**Main declarations**

- `Optimization.IsLeftPerfectMatching`, `Optimization.IsLeftPerfectMatchingLPFeasible`, `Optimization.IsLeftPerfectMatchingLPPrimalOptimal`, `Optimization.IsLeftPerfectMatchingLPDualFeasible`, `Optimization.IsLeftPerfectMatchingLPDualOptimal`.
- `Optimization.leftPerfectMatchingLP_weak_duality`, `Optimization.leftPerfectMatchingLP_complementary_slackness_iff`, `Optimization.leftPerfectMatchingSubgraphEquivBinaryFeasible`, `Optimization.integerHull_leftPerfectMatchingLP_eq`, `Optimization.exists_isLeftPerfectMatchingLPPrimalOptimal_and_dualOptimal`, `Optimization.exists_isLeftPerfectMatchingLPPrimalOptimal_indicator`.
- `Optimization.exists_bounded_isLeftPerfectMatchingLPDualOptimal`, `Optimization.exists_int_isLeftPerfectMatchingLPDualOptimal`, `Optimization.exists_leftPerfectMatching_and_int_dualOptimal`.
- `Optimization.witnessBipartiteGraph`, `Optimization.witnessNegWeights_leftPerfect_dual_witness`, `Optimization.witnessNegWeights_general_vs_leftPerfect_separation`, `Optimization.witnessPosWeights_primal_dual_witness`, `Optimization.witnessHalfFeasible_not_indicator`, `Optimization.not_exists_isLeftPerfectMatchingLPFeasible_fin3_fin2`, `Optimization.unboundedBelow_leftPerfectDual_fin3_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves weak/strong LP duality, complementary slackness, integer-hull exactness, and primal binary / dual integral attainment for maximum-weight left-perfect bipartite matching. (51 declarations; Kuhn 1955; Hoffman & Kruskal 1957; Nemhauser & Wolsey 1988)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Kuhn 1955](https://doi.org/10.1002/nav.3800020109), *The Hungarian method for the assignment problem*; [Hoffman & Kruskal 1957](https://doi.org/10.1515/9781400881987-014), *Integral Boundary Points of Convex Polyhedra*


### Lexicographic 3D Monge Sequences and Slice-Wise Separation

`PaperLib.Optimization.IntegerProgramming.LexMonge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/LexMonge.lean) · 6 public theorems · 2 definitions · 423 lines

This module defines the canonical lexicographic enumeration of `Fin l × Fin m × Fin n`, establishes an infinite family of 3-dimensional Monge sequences with quadratic cost arrays, and constructs a binary `2 × 2 × 2` counterexample separating fixed-coordinate 2D slice Monge sequences from the 3-dimensional Monge property and North-West-Up optimality. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Matrix.finProdLexList`: canonical lexicographic enumeration of `Fin l × Fin m × Fin n`.

**Main results**

- `Matrix.finProdLexList_def`, `Matrix.mem_finProdLexList`, `Matrix.nodup_finProdLexList`, `Matrix.idxOf_finProdLexList_lt_iff`: unfolding, completeness, duplicate-freeness, and order equivalence along `finProdLexList`.
- `Matrix.quadratic_lex_isThreeDimMongeSequence`: for all `l, m, n : ℕ`, `finProdLexList l m n` is a 3-dimensional Monge sequence for `c (i, j, k) = -(i * j + j * k + i * k)`.
- `Matrix.exists_not_isThreeDimMongeSequence_of_twoDimSliceMonge`: binary `2 × 2 × 2` separation witness whose 2D coordinate slices are all 2D Monge sequences, yet the 3D sequence fails `Matrix.IsThreeDimMongeSequence` and `Matrix.northWestUp` fails optimality on unit marginals.

**Literature-linked results**

- *theorem, close match* — Proves that lexicographic order forms a 3-dimensional Monge sequence for -(i*j + j*k + i*k) and constructs a 2 x 2 x 2 cost array whose 2D slices are Monge yet North-West-Up fails 3D optimality. (6 declarations; Burkard, Klinz & Rudolf 1996; Bein, Brucker, Park & Pathak 1995)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Burkard, Klinz & Rudolf 1996](https://doi.org/10.1016/0166-218x(95)00103-x), *Perspectives of Monge properties in optimization*; [Bein, Brucker, Park & Pathak 1995](https://doi.org/10.1016/0166-218x(93)e0121-e), *A Monge property for the d-dimensional transportation problem*


### Logic-Based Benders Decomposition: Bounding Functions, Cut Linearization, and Finite Termination

`PaperLib.Optimization.IntegerProgramming.LogicBasedBenders` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/LogicBasedBenders.lean) · 40 public theorems · 6 definitions · 727 lines

This module develops the foundational mathematical theory of Logic-Based Benders Decomposition (LBBD) for coupled optimization problems of the form $$\min_{x \in D_x,\, y \in D_y(x)} \bigl(f(x) + g(y)\bigr)$$ over arbitrary master and subproblem domains `X` and `Y`:

- **Valid bounding functions and feasibility cuts** (`Optimization.IsLBBDValidBoundingFunction`, `Optimization.IsLBBDFeasibilityCut`), establishing lower bounds on subproblem infimal values and infeasibility pruning rules.
- **Point indicator cuts and continuous linearization** (`Optimization.lbbdPointIndicatorCut`, `Optimization.lbbdLinearizedCutValue`, `Optimization.max_zero_lbbdLinearizedCutValue_eq`, `Optimization.lbbdLinearizedCutValue_le_iff`), proving exact epigraphical equivalence between the pointwise indicator cut and its continuous linear relaxation over binary indicator variables.
- **No-good binary feasibility cuts** (`Optimization.noGoodBinaryCut`, `Optimization.noGoodBinaryCut_iff_not_forall_one`, `Optimization.isLBBDFeasibilityCut_noGoodBinaryCut`), characterizing exclusion of all-one binary assignments on nonempty finite index sets.
- **Master relaxation lower bounds, optimality, and infeasibility certificates** (`Optimization.lbbdMasterLowerBound`, `Optimization.lbbdMasterLowerBound_of_cuts`, `Optimization.lbbdOptimality_of_zeroGap`, `Optimization.lbbdInfeasible_of_masterInfeasible`).
- **Finite convergence over finite master domains** (`Optimization.lbbdFiniteTermination_of_distinct_trials`, `Optimization.lbbdFiniteTermination`), together with concrete convergence and no-good separation witnesses on `Fin 2` and `Fin 3` (`Optimization.exists_lbbd_convergence_witness_fin2`, `Optimization.exists_noGoodBinaryCut_witness_fin3`).

**Main declarations**

- `Optimization.IsLBBDValidBoundingFunction`, `Optimization.isLBBDValidBoundingFunction_def`, `Optimization.isLBBDValidBoundingFunction_iff`, `Optimization.IsLBBDValidBoundingFunction.le_obj`, `Optimization.IsLBBDValidBoundingFunction.le_inf_subproblem`.
- `Optimization.IsLBBDFeasibilityCut`, `Optimization.isLBBDFeasibilityCut_def`, `Optimization.isLBBDFeasibilityCut_iff`.
- `Optimization.lbbdPointIndicatorCut`, `Optimization.lbbdPointIndicatorCut_def`, `Optimization.lbbdPointIndicatorCut_of_forall`, `Optimization.lbbdPointIndicatorCut_of_exists_ne`.
- `Optimization.lbbdLinearizedCutValue`, `Optimization.lbbdLinearizedCutValue_def`, `Optimization.lbbdLinearizedCutValue_apply`, `Optimization.max_zero_lbbdLinearizedCutValue_eq`, `Optimization.lbbdLinearizedCutValue_le_iff`.
- `Optimization.noGoodBinaryCut`, `Optimization.noGoodBinaryCut_def`, `Optimization.noGoodBinaryCut_iff`, `Optimization.noGoodBinaryCut_iff_not_forall_one`, `Optimization.isLBBDFeasibilityCut_noGoodBinaryCut`.
- `Optimization.lbbdMasterLowerBound`, `Optimization.lbbdMasterLowerBound_def`, `Optimization.lbbdMasterLowerBound_iff`, `Optimization.lbbdMasterLowerBound_of_cuts`, `Optimization.lbbdOptimality_of_zeroGap`, `Optimization.lbbdInfeasible_of_masterInfeasible`.
- `Optimization.lbbdFiniteTermination_of_distinct_trials`, `Optimization.lbbdFiniteTermination`.
- `Optimization.exists_lbbd_convergence_witness_fin2`, `Optimization.exists_noGoodBinaryCut_witness_fin3`.

**Literature-linked results**

- *theorem, exact match* — Proves exact binary linearization of indicator optimality cuts, validity of no-good combinatorial Benders cuts, master lower-bound validity, and finite exact termination over finite master domains. (40 declarations; Hooker & Ottosson 2003; Codato & Fischetti 2006; Hooker 2011)

**Sources**: [Hooker 2011](https://doi.org/10.1007/978-1-4614-1900-6), *Integrated Methods for Optimization*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Hooker & Ottosson 2003](https://doi.org/10.1007/s10107-003-0375-9), *Logic-based Benders decomposition*; [Codato & Fischetti 2006](https://doi.org/10.1287/opre.1060.0286), *Combinatorial Benders' Cuts for Mixed-Integer Linear Programming*


### Discrete-Time Lot-Sizing Cost Model with Quantity Discounts and Deterioration

`PaperLib.Optimization.IntegerProgramming.LotSizing.CostModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/LotSizing/CostModel.lean) · 107 public theorems · 20 definitions · 1,077 lines

Discrete-time finite-horizon lot-sizing cost model over `Fin N` with piecewise-constant all-units quantity discounts (`unitDiscountPrice`), linear inventory holding, fixed setup costs, and linear excess shelf-life deterioration penalties (`blockTotalCost`), together with composition-indexed and run-schedule-indexed cost functionals, their equivalence, Bellman DP bridges, and structural theorems. Concrete `ℚ` (`N = 3`) non-vacuity and sharpness witnesses are verified internally as `private` declarations.

**Main definitions**

- `unitDiscountPrice`: piecewise-constant all-units quantity-discount unit price.
- `blockDemand`, `blockHoldingTerm`, `blockAcqCost`, `blockDetTerm`, `blockTotalCost`: single-block demand, holding, discounted acquisition, deterioration, and total cost terms.
- `setupCostComp`, `holdingCostComp`, `acqCostComp`, `detCostComp`, `totalCostComp`: composition-indexed cost functionals.
- `setupCostRun`, `holdingCostRun`, `acqCostRun`, `detCostRun`, `totalCostRun`: run-schedule-indexed cost functionals.

**Main results**

- **Quantity discounts**: `unitDiscountPrice_def`, `unitDiscountPrice_zero`, `unitDiscountPrice_one`, `unitDiscountPrice_eq_of_le_zero`, `unitDiscountPrice_eq_of_lt_le`, `unitDiscountPrice_eq_of_bracket`, `unitDiscountPrice_eq_last_of_lt`, `unitDiscountPrice_antitone`, `unitDiscountPrice_bounds`, `unitDiscountPrice_nonneg`, `unitDiscountPrice_map`.
- **Block terms & costs**: `blockFinset_succ_self`, `_def`, empty/singleton/nonnegativity lemmas, `blockDetTerm_eq_zero_of_le`, and `RingHom` `_map` lemmas.
- **Schedule costs & DP bridge**: `*_runScheduleOfComp`, `totalCostComp_eq_intervalCompCost`, `dpMinCost_le_totalCostComp`, `totalCostComp_dpOptComp`, `lt_totalCostComp_of_ne_of_hasUniqueDPChain`, `totalCostComp_eq_dpMinCost_iff_of_hasUniqueDPChain`, `totalCostComp_map`.
- **Structural theorems**: `setupCostComp_mono_length`, `setupCostComp_strictMono_length`, `holdingCostComp_ones`, `holdingCostComp_nonneg`, `holdingCostComp_eq_zero_iff`, `detCostComp_nonneg`, `detCostComp_eq_zero_of_forall_blocks_le`, `detCostComp_pos_iff`, `acqCostComp_nonneg`, `sum_blockDemand_comp`, `acqCostComp_bounds`, `acqCostComp_zero_tiers`, `totalCostComp_nonneg`.
- **Internal witnesses (`N = 3` on `ℚ`)**: tier separation, quantity-discount separation, deterioration sharpness, and end-to-end DP optimality with strict uniqueness are verified internally as `private` declarations.

**Literature-linked results**

- *theorem, close match* — Proves antitonicity and bracket bounds of all-units quantity-discount prices, equivalence between composition and run-schedule cost functionals, and optimality of Bellman dynamic programming on the full cost model. (107 declarations; Pochet & Wolsey 2006)

**Sources**: [Pochet & Wolsey 2006](https://doi.org/10.1007/0-387-33477-7), *Production Planning by Mixed Integer Programming*


### General Interval-Separable Bellman Dynamic Programming

`PaperLib.Optimization.IntegerProgramming.LotSizing.DynamicProgram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/LotSizing/DynamicProgram.lean) · 45 public theorems · 15 definitions · 923 lines

Foundational theory for interval-separable Bellman dynamic programming over integer compositions `Composition N` in an ordered commutative additive monoid `R`:

- **Interval-separable composition cost**: `PaperLib.Optimization.LotSizing.intervalCompCost` assigns to `c : Composition N` the block sum `∑ r : Fin c.length, blockCost (c.sizeUpTo r) (c.sizeUpTo (r + 1))`, with boundary formulas (`intervalCompCost_zero`, `intervalCompCost_single`), cast and last-block append operations (`castComp`, `appendLast`, `intervalCompCost_appendLast`), a canonical last-block splitting decomposition (`exists_appendLast_of_pos`), and `AddMonoidHom` naturality (`intervalCompCost_map`).
- **Memoized `O(N^2)` dynamic program**: `PaperLib.Optimization.LotSizing.dpTable` (computed via the reversed prefix table `dpTableRev` and backward scan `dpBestScan`), scalar optimum `dpMinCost`, optimal predecessor `dpPred`, and constructive composition recovery `dpOptComp`, proving Bellman optimality (`dpMinCost_le_add`, `dpMinCost_pred_eq`, `dpMinCost_le_intervalCompCost`, `intervalCompCost_dpOptComp`, `isMin_dpOptComp`, `dpMinCost_eq_inf'`) and preservation under monotone / strictly monotone `AddMonoidHom`s (`dpMinCost_map`).
- **Strict uniqueness certificate**: computable certificate `PaperLib.Optimization.LotSizing.HasUniqueDPChain` (with `Decidable` instance `instDecidableHasUniqueDPChain`) guaranteeing strict global uniqueness of `dpOptComp` in any linearly ordered cancellative additive monoid (`lt_intervalCompCost_of_ne_of_hasUniqueDPChain`, `intervalCompCost_eq_dpMinCost_iff_of_hasUniqueDPChain`).
- **Non-vacuity and sharpness witnesses**: concrete 3-period non-linear interval-cost instances on `ℚ` (satisfying `HasUniqueDPChain`) and `ℕ` (admitting two distinct tied minimizers and refuting `HasUniqueDPChain`), verified internally as `private` declarations.

**Main definitions**

- `PaperLib.Optimization.LotSizing.intervalCompCost`, `PaperLib.Optimization.LotSizing.castComp`, `PaperLib.Optimization.LotSizing.appendLast`.
- `PaperLib.Optimization.LotSizing.dpBestScan`, `PaperLib.Optimization.LotSizing.dpTableRev`, `PaperLib.Optimization.LotSizing.dpTable`, `PaperLib.Optimization.LotSizing.dpMinCost`, `PaperLib.Optimization.LotSizing.dpPred`, `PaperLib.Optimization.LotSizing.dpBacktrackFuel`, `PaperLib.Optimization.LotSizing.dpOptComp`.
- `PaperLib.Optimization.LotSizing.HasUniqueDPChain`, `PaperLib.Optimization.LotSizing.instDecidableHasUniqueDPChain`.

**Main results**

- `PaperLib.Optimization.LotSizing.intervalCompCost_def`, `PaperLib.Optimization.LotSizing.intervalCompCost_zero`, `PaperLib.Optimization.LotSizing.intervalCompCost_single`, `PaperLib.Optimization.LotSizing.castComp_rfl`, `PaperLib.Optimization.LotSizing.intervalCompCost_castComp`, `PaperLib.Optimization.LotSizing.intervalCompCost_appendLast`, `PaperLib.Optimization.LotSizing.exists_appendLast_of_pos`, `PaperLib.Optimization.LotSizing.intervalCompCost_map`.
- `PaperLib.Optimization.LotSizing.dpMinCost_zero`, `PaperLib.Optimization.LotSizing.dpMinCost_le_add`, `PaperLib.Optimization.LotSizing.dpPred_lt`, `PaperLib.Optimization.LotSizing.dpMinCost_pred_eq`, `PaperLib.Optimization.LotSizing.dpMinCost_le_intervalCompCost`, `PaperLib.Optimization.LotSizing.intervalCompCost_dpOptComp`, `PaperLib.Optimization.LotSizing.isMin_dpOptComp`, `PaperLib.Optimization.LotSizing.dpMinCost_eq_inf'`, `PaperLib.Optimization.LotSizing.dpMinCost_map`.
- `PaperLib.Optimization.LotSizing.lt_intervalCompCost_of_ne_of_hasUniqueDPChain`, `PaperLib.Optimization.LotSizing.intervalCompCost_eq_dpMinCost_iff_of_hasUniqueDPChain`.

**Literature-linked results**

- *theorem, close match* — Proves Bellman recurrence optimality, exactness of backtracked optimal compositions over all compositions of N, and strict uniqueness under tie-free predecessor chains. (45 declarations; Pochet & Wolsey 2006)

**Sources**: [Pochet & Wolsey 2006](https://doi.org/10.1007/0-387-33477-7), *Production Planning by Mixed Integer Programming*; [Bellman & Dreyfus 1962](https://doi.org/10.1515/9781400874651), *Applied Dynamic Programming*


### Uncapacitated Single-Item Lot-Sizing MILP and LP Relaxation

`PaperLib.Optimization.IntegerProgramming.LotSizing.MilpFormulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/LotSizing/MilpFormulation.lean) · 25 public theorems · 7 definitions · 454 lines

This module formalizes the classical finite-horizon uncapacitated single-item lot-sizing mixed-integer linear program (MILP) and its linear programming relaxation over `n : ℕ` periods (`Fin n`):

- Cumulative demand `PaperLib.Optimization.LotSizing.cumDemand d i j = ∑ k ∈ Finset.Icc i j, d k`, together with single-period, empty-interval, prefix, suffix, and interval-splitting identities.
- Coordinate projections `PaperLib.Optimization.LotSizing.prodVar`, `PaperLib.Optimization.LotSizing.setupVar`, and constructor `PaperLib.Optimization.LotSizing.joinVars` on `(Fin n ⊕ Fin n) → ℝ`.
- Linear objective `PaperLib.Optimization.LotSizing.milpObj p f w = ∑ i, p i * prodVar w i + ∑ i, f i * setupVar w i`.
- LP relaxation feasible set `PaperLib.Optimization.LotSizing.lpRelaxSet d` (cumulative demand satisfaction, total production balance, variable setup upper bounds `x i ≤ cumDemand d i (last) * y i`, and box bounds `0 ≤ x i`, `0 ≤ y i ≤ 1`) and MILP feasible set `PaperLib.Optimization.LotSizing.milpFeasibleSet d = lpRelaxSet d ∩ mixedIntPoints (Set.range Sum.inr)`.
- Structural theorems: inclusion `milpFeasibleSet_subset_lpRelaxSet`, convexity `convex_lpRelaxSet`, lot-for-lot integer feasibility `lotForLot_mem_milpFeasibleSet`, and a 3-period fractional-setup integrality gap witness.

**Main definitions**

- `PaperLib.Optimization.LotSizing.cumDemand`: cumulative period demand `∑ k ∈ Finset.Icc i j, d k`.
- `PaperLib.Optimization.LotSizing.prodVar`, `PaperLib.Optimization.LotSizing.setupVar`, `PaperLib.Optimization.LotSizing.joinVars`, `PaperLib.Optimization.LotSizing.milpObj`: production/setup variable projections, constructor, and linear objective.
- `PaperLib.Optimization.LotSizing.lpRelaxSet`, `PaperLib.Optimization.LotSizing.milpFeasibleSet`: LP relaxation and MILP feasible sets.

**Main results**

- `PaperLib.Optimization.LotSizing.cumDemand_def`, `PaperLib.Optimization.LotSizing.cumDemand_self`, `PaperLib.Optimization.LotSizing.cumDemand_eq_zero_of_gt`, `PaperLib.Optimization.LotSizing.cumDemand_nonneg`: cumulative period demand properties.
- `PaperLib.Optimization.LotSizing.mem_lpRelaxSet_iff`, `PaperLib.Optimization.LotSizing.mem_milpFeasibleSet_iff`, `PaperLib.Optimization.LotSizing.milpFeasibleSet_subset_lpRelaxSet`, `PaperLib.Optimization.LotSizing.convex_lpRelaxSet`, `PaperLib.Optimization.LotSizing.lotForLot_mem_milpFeasibleSet`, `PaperLib.Optimization.LotSizing.milpFeasibleSet_nonempty_of_nonneg`, `PaperLib.Optimization.LotSizing.lpRelaxSet_nonempty_of_nonneg`: membership characterizations, convexity, and lot-for-lot feasibility.
- `PaperLib.Optimization.LotSizing.finThree_lp_witness_mem_lpRelaxSet`, `PaperLib.Optimization.LotSizing.finThree_lp_witness_obj_lt_milp`: 3-period fractional-setup integrality gap witness.

**Literature-linked results**

- *theorem, close match* — Proves convexity of the LP relaxation, inclusion of the MILP feasible set and lot-for-lot schedule, and strict LP-below-MILP relaxation gap witnesses. (25 declarations; Pochet & Wolsey 2006)

**Sources**: [Pochet & Wolsey 2006](https://doi.org/10.1007/0-387-33477-7), *Production Planning by Mixed Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Finite-Horizon Discrete Lot-Sizing Replenishment Schedules

`PaperLib.Optimization.IntegerProgramming.LotSizing.Schedule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/LotSizing/Schedule.lean) · 86 public theorems · 17 definitions · 1,342 lines

Foundational representations, equivalences, block-sum bridges, reverse-lexicographic enumeration, and three-period neighborhood flips for finite-horizon discrete lot-sizing replenishment schedules over `N` periods (`Fin N`), grounded in `Composition N` from `Mathlib.Combinatorics.Enumerative.Composition`.

**Main definitions**

- **Schedule predicates**: `PaperLib.Optimization.LotSizing.IsBinSchedule` and `PaperLib.Optimization.LotSizing.IsRunSchedule`, with constructive `DecidablePred` instances.
- **Canonical maps and equivalences**: `PaperLib.Optimization.LotSizing.binScheduleOfComp`, `PaperLib.Optimization.LotSizing.compOfBinSchedule`, `PaperLib.Optimization.LotSizing.compositionEquivBinSchedule`, `PaperLib.Optimization.LotSizing.runScheduleOfBin`, `PaperLib.Optimization.LotSizing.binOfRunSchedule`, `PaperLib.Optimization.LotSizing.binScheduleEquivRunSchedule`, `PaperLib.Optimization.LotSizing.runScheduleOfComp`, and `PaperLib.Optimization.LotSizing.compositionEquivRunSchedule`.
- **Order-period, enumeration, and neighborhood constructions**: `PaperLib.Optimization.LotSizing.blockFinset`, `PaperLib.Optimization.LotSizing.orderPeriodFinset`, `PaperLib.Optimization.LotSizing.binTailNat`, `PaperLib.Optimization.LotSizing.revLexEquiv`, and `PaperLib.Optimization.LotSizing.flipConsecThree`.

**Main results**

- **Exact enumeration**: `PaperLib.Optimization.LotSizing.card_binSchedule` and `PaperLib.Optimization.LotSizing.card_runSchedule`.
- **Order-period and block-sum bridges**: `PaperLib.Optimization.LotSizing.card_orderPeriodFinset_runScheduleOfComp`, `PaperLib.Optimization.LotSizing.runScheduleOfComp_sizeUpTo`, `PaperLib.Optimization.LotSizing.runScheduleOfComp_eq_zero_of_interior`, `PaperLib.Optimization.LotSizing.sum_orderPeriod_runScheduleOfComp`, and `PaperLib.Optimization.LotSizing.sum_double_blockFinset_runScheduleOfComp`.
- **Reverse-lexicographic characterization and endpoints**: `PaperLib.Optimization.LotSizing.binScheduleOfComp_revLexEquiv_symm`, `PaperLib.Optimization.LotSizing.binScheduleOfComp_revLexEquiv_symm_eq_true_iff`, `PaperLib.Optimization.LotSizing.binTailNat_binScheduleOfComp_revLexEquiv_symm`, `PaperLib.Optimization.LotSizing.revLexEquiv_symm_zero`, `PaperLib.Optimization.LotSizing.revLexEquiv_symm_last`, and `2 ≤ N` endpoint formulas for rows `1` and `2 ^ (N - 1) - 2`.
- **Consecutive three-period flip**: `PaperLib.Optimization.LotSizing.isBinSchedule_flipConsecThree`, `PaperLib.Optimization.LotSizing.flipConsecThree_involutive`, and `PaperLib.Optimization.LotSizing.flipConsecThree_ne_self`.

**Literature-linked results**

- *theorem, close match* — Proves pairwise bijections among compositions, binary schedules, and run-length schedules, 2^{N-1} schedule counts, block-partition identities, reverse-lexicographic boundary formulas, and involutivity of local schedule flips. (85 declarations; Maxwell 1964)

**Sources**: [Pochet & Wolsey 2006](https://doi.org/10.1007/0-387-33477-7), *Production Planning by Mixed Integer Programming*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Maxwell 1964](https://doi.org/10.1002/nav.3800110202), *The scheduling of economic lot sizes*


### Lovász–Schrijver Lift-and-Project Closures, Cook–Dash Face Preservation, and Orbit Barycenters

`PaperLib.Optimization.IntegerProgramming.LovaszSchrijver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/LovaszSchrijver.lean) · 110 public theorems · 10 definitions · 1,436 lines

Reusable optimization infrastructure for the Balas–Ceria–Cornuéjols and Lovász–Schrijver lift-and-project hierarchies over `ℝ`, Cook–Dash single-face integrality preservation, and permutation-group orbit barycenters:

- **Coordinate slices and Balas–Ceria–Cornuéjols steps**: `Optimization.coordSlice`, `Optimization.bccStep`, convexity, monotonicity, inclusion in convex sets, and the exact convex-combination decomposition `Optimization.mem_bccStep_iff_of_convex`.
- **Lift-and-project closures**: `Optimization.ls0Closure` and `Optimization.ls0Iter`, proving unconditional convexity, unit-hypercube containment, monotonicity, antitone nesting on convex sets, and containment of `integerHull P` for subsets of `[0, 1]^ι`.
- **Homogenized cone and matrix lift-and-project closures**: `Optimization.homogCone`, `Optimization.IsLS0Matrix`, `Optimization.ls0MatrixClosure`, `Optimization.lsClosure`, and `Optimization.lsIter`, establishing `ls0MatrixClosure P ⊆ ls0Closure P` unconditionally, `ls0Closure P = ls0MatrixClosure P` for convex `P`, and convexity, symmetry preservation, and `integerHull P ⊆ lsIter k P`.
- **Cook–Dash single-face integrality preservation and finite rank**: `Optimization.ls0Closure_inter_coordSlice_eq`, `Optimization.ls0Iter_inter_coordSlice_eq`, `Optimization.exists_coordSlice_of_mem_ls0Closure`, `Optimization.ls0Iter_card_eq_integerHull`, and `Optimization.lsIter_card_eq_integerHull`.
- **Permutation invariance and Reynolds orbit barycenters**: `PaperLib.Optimization.permVec` (from `PaperLib.Optimization.IntegerProgramming.BitPrecision.Symmetry`) compatibility with addition, scaling, and convex hulls, preservation of `ls0Closure`, `lsClosure`, `ls0Iter`, and `lsIter`, and `Optimization.orbitBarycenter` with fixed-point intersection equivalence `Optimization.nonempty_inter_fixed_iff_of_permInvariant`.
- **Nontrivial `Fin 2 → ℝ` witnesses**: positive membership and strict separation between `integerHull`, `lsClosure`, `ls0Closure`, and `P`, together with finite-step collapse and symmetric barycenter computation.

**Main declarations**

- `Optimization.coordSlice`, `Optimization.bccStep`, `Optimization.mem_bccStep_iff_of_convex`
- `Optimization.ls0Closure`, `Optimization.ls0Iter`, `Optimization.integerHull_subset_ls0Closure`, `Optimization.integerHull_subset_ls0Iter`
- `Optimization.homogCone`, `Optimization.IsLS0Matrix`, `Optimization.ls0MatrixClosure`, `Optimization.lsClosure`, `Optimization.lsIter`, `Optimization.ls0MatrixClosure_subset_ls0Closure`, `Optimization.ls0Closure_eq_ls0MatrixClosure`
- `Optimization.ls0Closure_inter_coordSlice_eq`, `Optimization.ls0Iter_inter_coordSlice_eq`, `Optimization.ls0Iter_succ_inter_coordSlice_eq`, `Optimization.exists_coordSlice_of_mem_ls0Closure`, `Optimization.ls0Iter_card_eq_integerHull`, `Optimization.lsIter_card_eq_integerHull`
- `Optimization.permVec_mem_ls0Closure`, `Optimization.permVec_mem_lsClosure`, `Optimization.permVec_mem_ls0Iter`, `Optimization.permVec_mem_lsIter`, `Optimization.orbitBarycenter`, `Optimization.orbitBarycenter_mem_of_convex`, `Optimization.permVec_orbitBarycenter_eq`, `Optimization.nonempty_inter_fixed_iff_of_permInvariant`
- `Optimization.ls_fin2_closure_witness`, `Optimization.ls_fin2_lsClosure_strict_subset_ls0Closure`

**Literature-linked results**

- *theorem, exact match* — Proves convexity, antitone nesting, disjunctive/matrix N_0 equivalence, and finite n-step 0-1 integer-hull convergence of Balas-Ceria-Cornuejols and Lovasz-Schrijver lift-and-project closures. (106 declarations; Lovász & Schrijver 1991; Balas, Ceria & Cornuéjols 1993; Conforti, Cornuéjols & Zambelli 2014)
- *theorem, close match* — Proves Cook-Dash single-face integrality preservation under lift-and-project closures and equivariance of permutation-orbit barycenters. (4 declarations; Cook & Dash 2001; Lovász & Schrijver 1991; Margot 2009)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Balas 2018](https://doi.org/10.1007/978-3-030-00148-3), *Disjunctive Programming*; [Lovász & Schrijver 1991](https://doi.org/10.1137/0801013), *Cones of Matrices and Set-Functions and 0–1 Optimization*; [Balas, Ceria & Cornuéjols 1993](https://doi.org/10.1007/bf01581273), *A lift-and-project cutting plane algorithm for mixed 0–1 programs*; [Cook & Dash 2001](https://doi.org/10.1287/moor.26.1.19.10593), *On the Matrix-Cut Rank of Polyhedra*; [Margot 2009](https://doi.org/10.1007/978-3-540-68279-0_17), *Symmetry in Integer Linear Programming*


### MILP-Representable Sets, Finite Linear Attainment, and Parametric Semicontinuity

`PaperLib.Optimization.IntegerProgramming.MilpRepresentable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MilpRepresentable.lean) · 24 public theorems · 1 definitions · 1,072 lines

This module builds the canonical theory of mixed-integer linear programming representable sets (`Optimization.IsMilpRepresentable`) on top of `PaperLib.Optimization.IntegerProgramming.RealPolyhedra` (which it re-exports), establishing universal finite linear attainment, algebraic/geometric constructors and closure rules, extended-real parametric lower semicontinuity under rational constraint matrices, the boundedness bridge to finite unions of real polyhedra, and concrete non-vacuity and sharpness witnesses.

**Main declarations**

- **MILP-representable sets**: `Optimization.IsMilpRepresentable`, `Optimization.isMilpRepresentable_def`, `Optimization.isMilpRepresentable_iff`.
- **Universal finite linear attainment**: `Optimization.IsMilpRepresentable.exists_finset_isLeast_dotProduct`, `Optimization.IsMilpRepresentable.exists_finset_sInf_eq_inf'`.
- **Constructors and closure**: `Optimization.isMilpRepresentable_empty`, `Optimization.isMilpRepresentable_univ`, `Optimization.isMilpRepresentable_halfspacePolyhedron`, `Optimization.isMilpRepresentable_mixedIntFeasibleSet`, `Optimization.isMilpRepresentable_Icc`, `Optimization.isMilpRepresentable_singleton`, `Optimization.isMilpRepresentable_nonnegOrthant`, `Optimization.isMilpRepresentable_unitCube`, `Optimization.isMilpRepresentable_binaryCube`, `Optimization.IsMilpRepresentable.inter_halfspacePolyhedron`, `Optimization.IsMilpRepresentable.inter`, `Optimization.IsMilpRepresentable.prod_sum`, `Optimization.IsMilpRepresentable.prod_unitCube`.
- **Parametric MILP extended-real lower semicontinuity**: `Optimization.isOpen_setOf_lt_sInf_dotProduct_mixedIntFeasibleSet`, `Optimization.lowerSemicontinuous_sInf_dotProduct_mixedIntFeasibleSet_ereal`.
- **Bridge to finite unions of real polyhedra**: `Optimization.IsMilpRepresentable.isFiniteUnionPolyhedra_of_isBounded`.
- **Non-vacuity and separation witnesses**: `Optimization.exists_nontrivial_isMilpRepresentable_nonConvex_fin_two`, `Optimization.not_isMilpRepresentable_pi_Ioo_zero_one_fin_two`, `Optimization.not_isFiniteUnionPolyhedra_intPoints_fin_one`, `Optimization.exists_nontrivial_isMilpRepresentable_separation_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence with finite unions of real polyhedra, closure under intersections/unions/Minkowski sums/linear images, finite linear attainment, and parametric lower semicontinuity. (24 declarations; Vielma 2015; Balas 1998; Meyer 1974; Rockafellar & Wets 1998)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Balas 2018](https://doi.org/10.1007/978-3-030-00148-3), *Disjunctive Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Balas 1998](https://doi.org/10.1016/s0166-218x(98)00136-x), *Disjunctive programming: Properties of the convex hull of feasible points*; [Meyer 1974](https://doi.org/10.1007/bf01585518), *On the existence of optimal solutions to integer and mixed-integer programming problems*


### Uniform Hoffman Error Bounds and Parametric MIQP Constraint Stability

`PaperLib.Optimization.IntegerProgramming.MixedIntegerQuadratic.ConstraintStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MixedIntegerQuadratic/ConstraintStability.lean) · 26 public theorems · 0 definitions · 1,334 lines

Uniform polyhedral Hoffman error bounds, bounded-plus-recession decompositions, continuous polyhedral constraint continuity without rationality, and Bank–Hansel stability theory for the parametric mixed-integer feasible set mapping $H(\eta) = \{y \in \mathbb{R}^\iota \mid A y \le \eta,\, y_i \in \mathbb{Z}\ \forall i \in S\}$:

1. **Uniform Hoffman error bound and bounded-plus-recession decomposition**:
- `PaperLib.Optimization.exists_uniform_hoffman_bound` and `PaperLib.Optimization.exists_uniform_hoffman_infDist_bound`: for a fixed real matrix `A : Matrix κ ι ℝ`, there is a single constant `C > 0` depending only on `A` such that for every feasible `η : κ → ℝ` and every `y : ι → ℝ`, `Metric.infDist y (A.halfspacePolyhedron η) ≤ C * √(∑ i, (max 0 ((A *ᵥ y) i - η i)) ^ 2)`.
- `PaperLib.Optimization.exists_uniform_hoffman_dist_rhs` and `PaperLib.Optimization.exists_uniform_hoffman_infDist_rhs`: uniform Lipschitz-Hoffman distance bound `C' * ‖η₁ - η₂‖` between feasible half-space polyhedra with varying right-hand sides.
- `PaperLib.Optimization.exists_bounded_add_recession_halfspacePolyhedron`: for any real matrix `A`, every `y ∈ A.halfspacePolyhedron η` decomposes as `y = p + d` with `p ∈ A.halfspacePolyhedron η`, `d ∈ A.halfspacePolyhedron 0`, and `‖p‖ ≤ C * ‖η‖` for a uniform constant `C > 0` depending only on `A`.
2. **Real continuous case (`S = ∅`)**:
- Without any rationality assumption on `A`, `A.halfspacePolyhedron` and `mixedIntFeasibleSet A ∅` are upper semicontinuous, lower semicontinuous, and continuous (`Dynamics.IsContinuousSetValuedOn`) on the feasible domain `mixedIntFeasibleDom A ∅`, and `mixedIntFeasibleDom A ∅` is closed (`PaperLib.Optimization.isClosed_mixedIntFeasibleDom_empty`).
3. **Bank–Hansel representation and constraint continuity**:
- For rational `A` (`IsRational A`) and any `S : Set ι`:
- Bounded-plus-zero decomposition `PaperLib.Optimization.exists_bounded_add_zero_of_isRational`, closedness of `mixedIntFeasibleDom A S` (`PaperLib.Optimization.isClosed_mixedIntFeasibleDom_of_isRational`), and compact nonempty upper semicontinuous representation `H(η) = K(η) + H(0)` on `Γ` (`PaperLib.Optimization.exists_compact_nonempty_usc_add_zero_of_isRational`).
- Upper semicontinuity of `mixedIntFeasibleSet A S` on `mixedIntFeasibleDom A S` (`PaperLib.Optimization.isUpperSemicontinuousSetValuedOn_mixedIntFeasibleSet`).
- For any real `A` and `S : Set ι`, `mixedIntFeasibleSet A S` is lower semicontinuous at `η₀` within `mixedIntProjSupersetDom A S η₀` ($\Gamma^*(\eta_0)$) and lower semicontinuous on `mixedIntProjEqDom A S η₀` ($\hat{\Gamma}(\eta_0)$).
- Sharp constraint continuity (in `namespace PaperLib.Optimization`: `isContinuousSetValuedWithinAt_mixedIntFeasibleSet_projSupersetDom`, `isContinuousSetValuedOn_mixedIntFeasibleSet_of_forall_mem_projSupersetDom`, `isContinuousSetValuedOn_mixedIntFeasibleSet_projEqDom`) and `Fin 2` sharpness counterexamples refuting global lower semicontinuity and continuity on `mixedIntFeasibleDom`.

**Main declarations**

- All main declarations live in `namespace PaperLib.Optimization`:
- `exists_uniform_hoffman_bound`, `exists_uniform_hoffman_infDist_bound`, `exists_uniform_hoffman_dist_rhs`, `exists_uniform_hoffman_infDist_rhs`, `exists_bounded_add_recession_halfspacePolyhedron`: uniform Hoffman error bounds and bounded-plus-recession decomposition for varying right-hand sides.
- `isUpperSemicontinuousSetValuedOn_halfspacePolyhedron`, `isLowerSemicontinuousSetValuedOn_halfspacePolyhedron`, `isContinuousSetValuedOn_halfspacePolyhedron`, `isContinuousSetValuedOn_mixedIntFeasibleSet_empty`, `isClosed_mixedIntFeasibleDom_empty`: real continuous (`S = ∅`) constraint continuity and domain closedness without rationality.
- `exists_bounded_add_zero_of_isRational`, `isClosed_mixedIntFeasibleDom_of_isRational`, `exists_compact_nonempty_usc_add_zero_of_isRational`, `isUpperSemicontinuousSetValuedOn_mixedIntFeasibleSet`: Bank–Hansel compact-slice representation, domain closedness, and upper semicontinuity on `mixedIntFeasibleDom A S`.
- `isLowerSemicontinuousSetValuedWithinAt_mixedIntFeasibleSet_projSupersetDom`, `isLowerSemicontinuousSetValuedOn_mixedIntFeasibleSet_projEqDom`: Bank–Hansel lower semicontinuity within `Γ*(η₀)` and on `Γ̂(η₀)`.
- `isContinuousSetValuedWithinAt_mixedIntFeasibleSet_projSupersetDom`, `isContinuousSetValuedOn_mixedIntFeasibleSet_of_forall_mem_projSupersetDom`, `isContinuousSetValuedOn_mixedIntFeasibleSet_projEqDom`: sharp Bank–Hansel constraint mapping continuity.
- `not_isLowerSemicontinuousSetValuedOn_mixedIntFeasibleDom_fin_two`, `not_isContinuousSetValuedOn_mixedIntFeasibleDom_fin_two`, `exists_isRational_not_isContinuousSetValuedOn_fin_two`, `exists_isContinuousSetValuedOn_projEqDom_nontrivial_fin_two`: `Fin 2` sharpness counterexample and nontriviality witness.

**Sources**: [Bank, Guddat, Klatte et al. 1982](https://doi.org/10.1007/978-3-0348-6328-5), *Non-Linear Parametric Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*; [Klatte & Li 1999](https://doi.org/10.1007/s10107980002a), *Asymptotic constraint qualifications and global error bounds for convex inequalities*


### Parametric Mixed-Integer Quadratic Programming Definitions and Matrix Rationality

`PaperLib.Optimization.IntegerProgramming.MixedIntegerQuadratic.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MixedIntegerQuadratic/Defs.lean) · 120 public theorems · 13 definitions · 947 lines

This module establishes foundational definitions, algebraic and topological APIs, and nontriviality witnesses for parametric mixed-integer quadratic programs (MIQPs) over finite coordinate types `ι` and `κ` with an arbitrary integer-constrained coordinate subset `S : Set ι`: $$\min_{y \in \mathbb{R}^\iota} \; y^\top Q y + c^\top y \qquad \text{subject to} \qquad A y \le \eta,\quad y_i \in \mathbb{Z}\ \forall i \in S.$$

**Main declarations**

- `PaperLib.Matrix.IsRational`, `PaperLib.Matrix.isRational_iff_forall_exists_rat`, `PaperLib.Matrix.IsRational.isRationalPolyhedron_halfspacePolyhedron`: matrix rationality predicate, entrywise characterization, algebraic/block closure rules, and rational-polyhedron bridge.
- `PaperLib.Optimization.mixedIntQuadObj`, `PaperLib.Optimization.mixedIntQuadObj_eq_qpObj`, `PaperLib.Optimization.mixedIntQuadObj_add`, `PaperLib.Optimization.continuous_mixedIntQuadObj`: MIQP quadratic-linear objective, `qpObj` bridge, symmetric increment identity, and continuity.
- `PaperLib.Optimization.mixedIntFeasibleSet`, `PaperLib.Optimization.mixedIntFeasibleDom`, `PaperLib.Optimization.isClosed_mixedIntPoints`, `PaperLib.Optimization.isClosed_mixedIntFeasibleSet`: feasible set mapping, feasible parameter domain, and closedness.
- `PaperLib.Optimization.mixedIntQuadVal`, `PaperLib.Optimization.mixedIntQuadDom`, `PaperLib.Optimization.mixedIntQuadSublevel`, `PaperLib.Optimization.mixedIntQuadSublevelDom`, `PaperLib.Optimization.isClosed_mixedIntQuadSublevel`: optimal value function, finiteness domain, and sublevel sets.
- `PaperLib.Optimization.mixedIntQuadEpsOptSet`, `PaperLib.Optimization.mixedIntQuadOptSet`, `PaperLib.Optimization.isClosed_mixedIntQuadEpsOptSet`, `PaperLib.Optimization.mixedIntQuadEpsOptSet_eq_empty_of_neg`: junk-free $\varepsilon$-optimal and exact optimal solution sets.
- `PaperLib.Optimization.mixedIntProjEqDom`, `PaperLib.Optimization.mixedIntProjSupersetDom`, `PaperLib.Optimization.mixedIntProjEqDom_subset_mixedIntProjSupersetDom`, `PaperLib.Optimization.mixedIntProjSupersetDom_empty`, `PaperLib.Optimization.mem_mixedIntProjSupersetDom_iff_fiber_nonempty`: Bank–Hansel projection domains.
- `PaperLib.Optimization.leadingCoords`, `PaperLib.Optimization.mem_mixedIntFeasibleSet_leadingCoords_iff`: leading-$s$-coordinate (`{i : Fin n | (i : ℕ) < s}`) specializations.
- `PaperLib.Optimization.not_isRational_sqrt_two_smul_one_fin_two`, `PaperLib.Optimization.mixedIntProjEqDom_ssubset_mixedIntProjSupersetDom_fin_two`: concrete `Fin 2` non-rationality and strict-inclusion counterexamples.

**Sources**: [Bank, Guddat, Klatte et al. 1982](https://doi.org/10.1007/978-3-0348-6328-5), *Non-Linear Parametric Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Dua, Bozinis & Pistikopoulos 2002](https://doi.org/10.1016/s0098-1354(01)00797-9), *A multiparametric programming approach for mixed-integer quadratic engineering problems*; [Bienstock 1996](https://doi.org/10.1007/bf02592208), *Computational study of a family of mixed-integer quadratic programming problems*; [Misener & Floudas 2012](https://doi.org/10.1007/s10898-012-9874-7), *GloMIQO: Global mixed-integer quadratic optimizer*


### Parametric MIQP Global Attainment and Integral-Rational Recession Cone Decomposition

`PaperLib.Optimization.IntegerProgramming.MixedIntegerQuadratic.QuadraticAttainment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MixedIntegerQuadratic/QuadraticAttainment.lean) · 17 public theorems · 2 definitions · 846 lines

Integral-rational recession cone decompositions, coercive and trivial-recession attainment, and Bank–Hansel global attainment for parametric mixed-integer quadratic programs (MIQPs): $$\min_{y \in \mathbb{R}^\iota} \; y^\top Q y + c^\top y \qquad \text{subject to} \qquad A y \le \eta,\quad y_i \in \mathbb{Z}\ \forall i \in S.$$

**Main declarations**

- `PaperLib.Optimization.copositive_halfspacePolyhedron_zero_of_mem_dom_of_isRational`: under rational `A`, boundedness below on a nonempty mixed-integer feasible set (`(c, η) ∈ mixedIntQuadDom Q A S`) forces `Q` to be copositive on the full continuous recession cone `A.halfspacePolyhedron 0`.
- `PaperLib.Optimization.exists_recession_quad_cone_decomp_of_isRational`: under rational `(Q, A)` and copositivity of `Q` on `A.halfspacePolyhedron 0`, decomposition of `A.halfspacePolyhedron 0` into a `γ`-coercive cone piece plus nonnegative combinations from finitely many finite sets `Z` of pairwise `((1 / 2) • (Q + Qᵀ))`-orthogonal integer zero-curvature recession rays (`z ∈ intPoints ι`).
- `PaperLib.Optimization.exists_isLeast_mixedIntQuadObj_of_coercive`, `PaperLib.Optimization.exists_isLeast_mixedIntQuadObj_of_recession_subset_zero`: global attainment under coercive `Q` (arbitrary real `A`) or trivial mixed-integer recession cone under rational `A`.
- `PaperLib.Optimization.exists_isLeast_mixedIntQuadObj_of_isRational`, `PaperLib.Optimization.nonempty_mixedIntQuadOptSet_iff_mem_dom_of_isRational`, `PaperLib.Optimization.mem_mixedIntQuadSublevelDom_val_add_of_isRational`, `PaperLib.Optimization.exists_isLeast_mixedIntQuadObj_zero_of_isRational`: Bank–Hansel global attainment for rational `(Q, A)` and for MILPs (`Q = 0`) under rational `A` alone.
- `PaperLib.Optimization.exists_con_isRational_not_attained_fin_two`: sharpness counterexample on `Fin 2` with irrational PSD `Q` and rational `A` where `(c, η) ∈ mixedIntQuadDom Q A Set.univ` yet `mixedIntQuadOptSet Q A Set.univ c η = ∅`.

**Sources**: [Bank, Guddat, Klatte et al. 1982](https://doi.org/10.1007/978-3-0348-6328-5), *Non-Linear Parametric Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*; [Bienstock 1996](https://doi.org/10.1007/bf02592208), *Computational study of a family of mixed-integer quadratic programming problems*


### Parametric MIQP Sublevel Stability, Coercive & Bounded-Recession Criteria, and Counterexamples

`PaperLib.Optimization.IntegerProgramming.MixedIntegerQuadratic.QuadraticStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MixedIntegerQuadratic/QuadraticStability.lean) · 20 public theorems · 1 definitions · 1,339 lines

Sublevel upper semicontinuity theory for parametric mixed-integer quadratic programs (MIQPs) over finite coordinate types `ι` and `κ` with an arbitrary integer-constrained coordinate subset `S : Set ι`: $$\min_{y \in \mathbb{R}^\iota} \; y^\top Q y + c^\top y \qquad \text{subject to} \qquad A y \le \eta,\quad y_i \in \mathbb{Z}\ \forall i \in S.$$

**Main declarations**

- All main declarations live in `namespace PaperLib.Optimization`:
- `isOuterSemicontinuousOn_mixedIntQuadSublevel`
- `isUpperSemicontinuousSetValuedWithinAt_mixedIntQuadSublevel_of_isRational`, `isUpperSemicontinuousSetValuedOn_mixedIntQuadSublevel_of_isRational`, `eventually_mixedIntQuadSublevel_subset_thickening_of_isRational`, `eventually_mixedIntQuadSublevel_subset_add_closedBall_of_isRational`
- Coercive & bounded-recession sublevel stability: `isCompact_mixedIntQuadSublevel_of_coercive`, `isLocallyBoundedSetValuedOn_mixedIntQuadSublevel_of_coercive`, `isUpperSemicontinuousSetValuedAt_mixedIntQuadSublevel_of_coercive`, `isUpperSemicontinuousSetValuedOn_mixedIntQuadSublevel_of_coercive`, `isCompact_mixedIntFeasibleSet_of_recession_subset_zero`, `isCompact_mixedIntQuadSublevel_of_recession_subset_zero`, `isLocallyBoundedSetValuedOn_mixedIntQuadSublevel_of_recession_subset_zero`, `isUpperSemicontinuousSetValuedAt_mixedIntQuadSublevel_of_recession_subset_zero`, `isUpperSemicontinuousSetValuedOn_mixedIntQuadSublevel_of_recession_subset_zero`
- `isUpperSemicontinuousSetValuedOn_mixedIntQuadSublevel_zero`, `isUpperSemicontinuousSetValuedOn_mixedIntQuadEpsOptSet_of_continuousOn_val`
- Counterexamples & witnesses (`Fin 2`): `not_eventually_mixedIntQuadSublevel_subset_thickening_irrational_fin_two`, `exists_con_isRational_not_isUpperSemicontinuousSetValuedOn_sublevel_fin_two`, `exists_coercive_irrational_sublevel_usc_fin_two`, `exists_recession_subset_zero_irrational_sublevel_usc_fin_two`

**Sources**: [Bank, Guddat, Klatte et al. 1982](https://doi.org/10.1007/978-3-0348-6328-5), *Non-Linear Parametric Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dua, Bozinis & Pistikopoulos 2002](https://doi.org/10.1016/s0098-1354(01)00797-9), *A multiparametric programming approach for mixed-integer quadratic engineering problems*


### Parametric MIQP Value Semicontinuity and Joint Continuity

`PaperLib.Optimization.IntegerProgramming.MixedIntegerQuadratic.QuadraticValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MixedIntegerQuadratic/QuadraticValue.lean) · 14 public theorems · 3 definitions · 934 lines

Joint lower semicontinuity under constraint rationality alone and joint value-function continuity on $\Gamma^*$-invariant domains for parametric mixed-integer quadratic programs (MIQPs): $$\min_{y \in \mathbb{R}^\iota} \; y^\top Q y + c^\top y \qquad \text{subject to} \qquad A y \le \eta,\quad y_i \in \mathbb{Z}\ \forall i \in S.$$

**Main declarations**

- `PaperLib.Optimization.lowerSemicontinuousOn_mixedIntQuadVal_of_isRational`: Bank–Hansel joint lower semicontinuity of `mixedIntQuadVal` on `mixedIntQuadDom Q A S` under `IsRational A` alone (arbitrary real `Q`).
- `PaperLib.Optimization.upperSemicontinuousWithinAt_mixedIntQuadVal_projSupersetDom`: pointwise upper semicontinuity of `mixedIntQuadVal` within `mixedIntProjSupersetDom A S η₀` for arbitrary real `Q`, `A`, and any `S : Set ι`.
- `PaperLib.Optimization.IsTwoPointProjSupersetDom`, `PaperLib.Optimization.IsLocallyProjSupersetDom`, `PaperLib.Optimization.isTwoPointProjSupersetDom_empty`, `PaperLib.Optimization.isTwoPointProjSupersetDom_projEqDom`, `PaperLib.Optimization.isLocallyProjSupersetDom_iff_metric`, `PaperLib.Optimization.IsTwoPointProjSupersetDom.isLocallyProjSupersetDom`: Bank–Hansel $\Gamma^*$-invariance predicates and API.
- `PaperLib.Optimization.continuousOn_mixedIntQuadVal_of_isLocallyProjSupersetDom`, `PaperLib.Optimization.continuousOn_mixedIntQuadVal_of_isTwoPointProjSupersetDom`: Bank–Hansel joint continuity of `mixedIntQuadVal` under `IsRational A` alone (arbitrary real `Q`).
- `PaperLib.Optimization.not_continuousOn_mixedIntQuadVal_diagonal_sameCost_fin_two`, `PaperLib.Optimization.exists_projSupersetDom_separation_fin_two`: sharpness counterexample for same-cost $\Gamma^*$ invariance and `[Nontrivial]` separation witnesses on `Fin 2`.

**Sources**: [Bank, Guddat, Klatte et al. 1982](https://doi.org/10.1007/978-3-0348-6328-5), *Non-Linear Parametric Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dua, Bozinis & Pistikopoulos 2002](https://doi.org/10.1016/s0098-1354(01)00797-9), *A multiparametric programming approach for mixed-integer quadratic engineering problems*


### Recession-Cone Quadratic Decomposition and Indefinite Continuous QP Stability

`PaperLib.Optimization.IntegerProgramming.MixedIntegerQuadratic.RecessionCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MixedIntegerQuadratic/RecessionCone.lean) · 25 public theorems · 3 definitions · 1,491 lines

Polyhedral recession-cone quadratic decomposition (`PaperLib.Optimization.exists_cone_decomp_of_step`, `PaperLib.Optimization.exists_recession_quad_cone_decomp_real`) and parametric stability for continuous (possibly indefinite, non-rational) quadratic programs (`S = ∅`) over arbitrary real matrices `Q : Matrix ι ι ℝ` and `A : Matrix κ ι ℝ`.

**Main declarations**

- `PaperLib.Optimization.mixedIntQuadGradVec`, `PaperLib.Optimization.mixedIntQuadObj_add_eq_gradVec`, `PaperLib.Optimization.dotProduct_mulVec_nonneg_of_mem_mixedIntQuadDom_empty`, `PaperLib.Optimization.dotProduct_mixedIntQuadGradVec_nonneg_of_mem_mixedIntQuadDom_empty`
- `PaperLib.Optimization.exists_pos_mul_norm_sq_le_of_recession_pos`, `PaperLib.Optimization.extend_cone_piece_by_zero_ray`, `PaperLib.Optimization.exists_cone_decomp_of_step`, `PaperLib.Optimization.exists_recession_quad_cone_decomp_real`
- `PaperLib.Optimization.exists_bounded_add_zero_ray_sum_empty`, `PaperLib.Optimization.exists_isLeast_mixedIntQuadObj_empty`, `PaperLib.Optimization.nonempty_mixedIntQuadOptSet_empty_iff`
- `PaperLib.Optimization.lowerSemicontinuousOn_mixedIntQuadVal_empty`, `PaperLib.Optimization.upperSemicontinuousOn_mixedIntQuadVal_empty`, `PaperLib.Optimization.continuousOn_mixedIntQuadVal_empty`, `PaperLib.Optimization.isClosed_mixedIntQuadDom_empty`
- `PaperLib.Optimization.isUpperSemicontinuousSetValuedWithinAt_mixedIntQuadSublevel_empty`, `PaperLib.Optimization.isUpperSemicontinuousSetValuedOn_mixedIntQuadSublevel_empty`, `PaperLib.Optimization.eventually_mixedIntQuadSublevel_empty_subset_thickening`, `PaperLib.Optimization.isUpperSemicontinuousSetValuedOn_mixedIntQuadEpsOptSet_empty`
- `PaperLib.Optimization.exists_indefinite_irrational_empty_qp_stability_fin_two`, `PaperLib.Optimization.exists_noncopositive_cone_empty_dom_fin_two`

**Sources**: [Bank, Guddat, Klatte et al. 1982](https://doi.org/10.1007/978-3-0348-6328-5), *Non-Linear Parametric Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*


### Mixed-Integer Rounding Inequalities and Complemented Knapsack Sets

`PaperLib.Optimization.IntegerProgramming.MixedIntegerRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MixedIntegerRounding.lean) · 39 public theorems · 4 definitions · 806 lines

Flags: 1 formalization caveat

This module develops the mixed-integer rounding (MIR) cut-generating function, the single-row mixed-integer knapsack set and its variable-complemented formulation, complemented MIR (c-MIR) inequality validity, the two-variable mixed-integer split-cut reduction, and concrete separation and sharpness examples:

- The scalar mixed-integer rounding function `Optimization.mirFun` ($G_f(d) = \lfloor d \rfloor + \frac{\max(\{d\} - f, 0)}{1 - f}$), its piecewise-linear formulas (`mirFun_eq_of_le`, `mirFun_eq_of_ge`), integer invariance (`mirFun_intCast`), upper and lower bounds (`floor_le_mirFun`, `mirFun_lt_floor_add_one`, `mirFun_le_self`), exact identity `mirFun_eq_sub_subaddTent` relating `mirFun f d` to `d - PaperLib.Optimization.SplitCuts.subaddTent f d`, monotonicity (`mirFun_mono`), superadditivity (`mirFun_le_add`, `mirFun_mul_natCast_le`, `mirFun_sum_le`), and right-hand-side linear bound (`mirFun_add_nonneg_le`).
- Single-row mixed-integer knapsack sets `Optimization.mixedKnapsackSet` and complemented single-row sets `Optimization.complKnapsackSet` parameterized by upper-bound complement index sets `T, U : Finset q`, together with `mixedKnapsackSet_subset_complKnapsackSet` and `complKnapsackSet_inter_le_eq_mixedKnapsackSet`.
- Validity of complemented mixed-integer rounding inequalities (`cmir_valid_complKnapsackSet`, `cmir_valid_mixedKnapsackSet`) and the uncomplemented MIR specialization (`mir_valid_mixedKnapsackSet`).
- The two-variable mixed-integer split set `Optimization.twoVarMixedSet`, validity of the fundamental MIR split inequality (`splitIneq_valid_twoVarMixedSet`), zero-slack separation (`splitIneq_cuts_zero_slack`, `splitIneq_cuts_zero_slack_iff`, `splitIneq_cuts_zero_slack_at_zero_iff`, `splitIneq_zeroSlack_violation_eq`), and antitonicity of the zero-slack violation and upper margin (`splitIneq_cutInterval_strictAnti`, `splitIneq_cutInterval_strictAntiOn`, `splitIneq_cutInterval_antitone`, `splitIneq_upperMargin_strictAnti`, `splitIneq_upperMargin_antitone`).
- Concrete `Fin 2` c-MIR separation of a fractional LP point (`cmir_separation_witness_fin2`) and `Fin 1` sharpness witnesses showing necessity of both the complemented upper bound `z j ≤ u j` (`cmir_sharpness_upperBound_fin1`) and integrality of `u` (`cmir_sharpness_nonintegral_upperBound_fin1`).

**Main definitions**

- `Optimization.mirFun`: the scalar mixed-integer rounding cut-generating function.
- `Optimization.mixedKnapsackSet`, `Optimization.complKnapsackSet`: single-row mixed-integer and complemented knapsack sets.
- `Optimization.twoVarMixedSet`: the canonical two-variable mixed-integer split set.

**Main results**

- `Optimization.mirFun_def`, `Optimization.mirFun_zero_left`, `Optimization.mirFun_eq_of_le`, `Optimization.mirFun_eq_of_ge`, `Optimization.mirFun_intCast`, `Optimization.mirFun_zero`, `Optimization.mirFun_le_self`, `Optimization.floor_le_mirFun`, `Optimization.mirFun_lt_floor_add_one`, `Optimization.mirFun_eq_sub_subaddTent`, `Optimization.mirFun_mono`, `Optimization.mirFun_le_add`, `Optimization.mirFun_mul_natCast_le`, `Optimization.mirFun_sum_le`, `Optimization.mirFun_add_nonneg_le`: algebraic, order, and superadditivity properties of `mirFun`.
- `Optimization.mixedKnapsackSet_def`, `Optimization.mem_mixedKnapsackSet_iff`, `Optimization.complKnapsackSet_def`, `Optimization.mem_complKnapsackSet_iff`, `Optimization.mixedKnapsackSet_subset_complKnapsackSet`, `Optimization.complKnapsackSet_inter_le_eq_mixedKnapsackSet`: membership and containment relations for mixed-integer and complemented knapsack sets.
- `Optimization.cmir_valid_complKnapsackSet`, `Optimization.cmir_valid_mixedKnapsackSet`, `Optimization.mir_valid_mixedKnapsackSet`: c-MIR and MIR inequality validity.
- `Optimization.twoVarMixedSet_def`, `Optimization.mem_twoVarMixedSet_iff`, `Optimization.splitIneq_valid_twoVarMixedSet`, `Optimization.splitIneq_cuts_zero_slack`, `Optimization.splitIneq_cuts_zero_slack_iff`, `Optimization.splitIneq_cuts_zero_slack_at_zero_iff`, `Optimization.splitIneq_zeroSlack_violation_eq`, `Optimization.splitIneq_cutInterval_strictAnti`, `Optimization.splitIneq_cutInterval_strictAntiOn`, `Optimization.splitIneq_cutInterval_antitone`, `Optimization.splitIneq_upperMargin_strictAnti`, `Optimization.splitIneq_upperMargin_antitone`: two-variable MIR split-cut reduction and separation monotonicity.
- `Optimization.cmir_separation_witness_fin2`, `Optimization.cmir_sharpness_upperBound_fin1`, `Optimization.cmir_sharpness_nonintegral_upperBound_fin1`: concrete separation and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves superadditivity of G_f, validity of MIR and complemented MIR (c-MIR) inequalities on mixed-integer knapsack sets, and fundamental split-inequality validity and separation. (37 declarations; Nemhauser & Wolsey 1990; Marchand & Wolsey 2001; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Nemhauser & Wolsey 1990](https://doi.org/10.1007/bf01585752), *A recursive procedure to generate all cuts for 0–1 mixed integer programs*; [Marchand & Wolsey 2001](https://doi.org/10.1287/opre.49.3.363.11211), *Aggregation and Mixed Integer Rounding to Solve MIPs*


### Mixed-Integer Rounding Cuts and Dominance over Chvátal–Gomory Rounding

`PaperLib.Optimization.IntegerProgramming.MixedIntegerRoundingExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MixedIntegerRoundingExt.lean) · 27 public theorems · 3 definitions · 471 lines

Flags: 2 formalization caveats

This module develops the single-row mixed-integer rounding (MIR) inequality of Marchand and Wolsey for mixed-integer linear systems over nonnegative variables:

- The integer-variable MIR coefficient function `Optimization.mirCoeff β a = ⌊a⌋ + min 1 (Int.fract a / Int.fract β)` and continuous-variable MIR coefficient function `Optimization.mirContCoeff β a = max 0 a / Int.fract β`, together with the mixed-coordinate selector `Optimization.mirMixedCoeff I β a j`.
- Exact algebraic identities and order bounds: evaluation at integers (`mirCoeff_intCast`), invariance under integer shifts of the right-hand side (`mirCoeff_add_intCast_left`), integer translation covariance in the coefficient (`mirCoeff_add_intCast_right`), bounds between `⌊a⌋` and `⌈a⌉` (`floor_le_mirCoeff`, `mirCoeff_le_ceil`), and nonpositivity on negated nonnegative arguments (`mirCoeff_neg_nonpos`).
- Marchand–Wolsey MIR cut validity (`Optimization.ceil_le_sum_mirMixedCoeff_mul`, `Optimization.ceil_le_mir_split_sum`, `Optimization.mixedIntegerHull_subset_mirHalfspace`) over `mixedIntPoints I` and `mixedIntegerHull I` whenever `0 < Int.fract β`.
- Dominance over nonnegative Chvátal–Gomory rounding (`Optimization.sum_mirCoeff_mul_le_sum_ceil`) and explicit separation and hypothesis-sharpness witnesses on `Fin 2 → ℝ`.

**Main declarations**

- `Optimization.mirCoeff`, `Optimization.mirContCoeff`, `Optimization.mirMixedCoeff`: MIR coefficient functions for integer, continuous, and mixed coordinate sets.
- `Optimization.mirCoeff_intCast`, `Optimization.mirCoeff_add_intCast_left`, `Optimization.mirCoeff_le_ceil`, `Optimization.mirCoeff_neg_nonpos`: algebraic and order laws of the MIR coefficient map.
- `Optimization.ceil_le_sum_mirMixedCoeff_mul`, `Optimization.ceil_le_mir_split_sum`, `Optimization.mixedIntegerHull_subset_mirHalfspace`: Marchand–Wolsey MIR cut validity on nonnegative mixed-integer points and their mixed-integer hull.
- `Optimization.exists_mir_strict_separation_fin_two`, `Optimization.exists_mir_invalid_of_fract_eq_zero`, `Optimization.exists_mir_invalid_of_not_mixedIntPoints`: separation and hypothesis-sharpness theorems.

**Literature-linked results**

- *theorem, exact match* — Proves validity of Marchand-Wolsey MIR inequalities on mixedIntegerHull whenever 0 &lt; Int.fract beta and strict dominance over nonnegative Chvatal-Gomory rounding. (27 declarations; Marchand & Wolsey 2001; Nemhauser & Wolsey 1990; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Marchand & Wolsey 2001](https://doi.org/10.1287/opre.49.3.363.11211), *Aggregation and Mixed Integer Rounding to Solve MIPs*; [Nemhauser & Wolsey 1990](https://doi.org/10.1007/bf01585752), *A recursive procedure to generate all cuts for 0–1 mixed integer programs*


### Gordan and Motzkin Theorems of the Alternative

`PaperLib.Optimization.IntegerProgramming.Motzkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/Motzkin.lean) · 20 public theorems · 1 definitions · 619 lines

This module establishes the vector-space and matrix forms of Gordan's theorem of the alternative and Motzkin's transposition theorem of the alternative over an arbitrary linearly ordered field `K`, deriving them algebraically from Tucker's theorem (`TauCeti.exists_nonneg_sum_smul_eq_zero_and_forall_coeff_add_dual_pos`) in `TauCeti.Geometry.Convex.Cone.Alternative` without topological completeness or finite-dimensionality assumptions on the ambient module.

**Main declarations**

- `Module.Dual.exists_forall_lt_zero_and_le_zero_iff`, `Module.Dual.xor_exists_forall_lt_zero_and_le_zero`: vector-space Motzkin theorem of the alternative in equivalence and exclusive-or forms.
- `Matrix.exists_forall_mulVec_lt_zero_iff`, `Matrix.exists_forall_mulVec_lt_zero_iff_vecMul`, `Matrix.xor_exists_forall_mulVec_lt_zero`, `Matrix.xor_exists_forall_mulVec_lt_zero_vecMul`: matrix Gordan theorem of the alternative in `mulVec` and `vecMul` forms.
- `Matrix.exists_forall_mulVec_lt_zero_and_le_zero_iff`, `Matrix.exists_forall_mulVec_lt_zero_and_le_zero_iff_vecMul`, `Matrix.xor_exists_forall_mulVec_lt_zero_and_le_zero`, `Matrix.xor_exists_forall_mulVec_lt_zero_and_le_zero_vecMul`: matrix Motzkin transposition theorem of the alternative in `mulVec` and `vecMul` forms.
- `Matrix.exists_neg_and_forall_mulVec_add_mul_lt_zero_iff`, `Matrix.exists_forall_mulVec_lt_iff`, `Matrix.xor_exists_forall_mulVec_lt`, `Matrix.exists_neg_and_forall_mulVec_add_mul_lt_zero_and_le_zero_iff`, `Matrix.exists_forall_mulVec_lt_and_le_zero_iff`, `Matrix.xor_exists_forall_mulVec_lt_and_le_zero`: block-column `[A | d]` homogenization equivalences via `η = (-ξ)⁻¹ • ζ` and inhomogeneous strict and mixed alternatives.
- `Matrix.exists_nontrivial_mulVec_lt_zero_separation_rat`, `Matrix.exists_nontrivial_mulVec_lt_zero_separation_real`, `Matrix.exists_nontrivial_mulVec_lt_zero_and_le_zero_separation_rat`, `Matrix.exists_nontrivial_mulVec_lt_zero_and_le_zero_separation_real`: explicit `Fin 2 → ℚ` and `Fin 2 → ℝ` primal and dual separation witnesses for Gordan and Motzkin.

**Literature-linked results**

- *theorem, exact match* — Proves vector-space and matrix forms of Gordan's theorem and Motzkin's homogeneous and inhomogeneous transposition theorems of the alternative over arbitrary linearly ordered fields. (20 declarations; Dantzig & Curtis Eaves 1973; Mangasarian 1994; Bachem & Kern 1992)

**Sources**: [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Bachem & Kern 1992](https://doi.org/10.1007/978-3-642-58152-6), *Linear Programming Duality*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Dantzig & Curtis Eaves 1973](https://doi.org/10.1016/0097-3165(73)90004-6), *Fourier-Motzkin elimination and its dual*


### Polyhedral Marginal Envelopes, McCormick Equivalence, and Extended-Real Infima

`PaperLib.Optimization.IntegerProgramming.MultilinearEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MultilinearEnvelope.lean) · 38 public theorems · 9 definitions · 913 lines

Reusable polyhedral and mixed-integer optimization infrastructure for marginal convex-hull relaxations of multilinear tensor-product weights over rectangular breakpoint grids:

1. **Product factorization vs. marginal constraints**: `IsProdFactorization` (`λ_k = ∏ j, ξ j (k j)`), `IsMarginalConstraints` (`ξ j i = ∑_{k j = i} λ_k`), proof that normalized `prodWeights` satisfy `IsMarginalConstraints`, axis-sum marginal invariance (`∑ k, λ_k = ∑ i, ξ j i`), automatic nonnegativity and `[0, 1]` bounds on `ξ`, and the exact sparsity bound `{k | λ_k ≠ 0}.ncard ≤ 2 ^ n` under per-axis `SOS2` constraints.
2. **Convex hull characterization and bivariate McCormick equivalence**: `multilinearVertexPair`, `marginalFace`, `marginalCellFace`, proving `convexHull ℝ (Set.range multilinearVertexPair) = marginalFace` and its cell-restricted refinement `convexHull ℝ ... = marginalCellFace` for every binary selector `ζ`, together with `IsMcCormickOn` and the exact equivalence `isMcCormickOn_iff_exists_marginal` on arbitrary `2 × 2` grid cells `[a₀, b₀] × [a₁, b₁]`.
3. **Extended-real infimal value API (`erealInf`)**: universe-polymorphic extended-real infima on `EReal` (`⊤` = empty/infeasible, `⊥` = unbounded below, finite coercion at global minimizers, pushforward monotonicity, and bridge to real `sInf`).
4. **Non-vacuity and separation witness**: explicit `2 × 2` `(ξ, λ)` pair satisfying `IsMarginalConstraints` and `SOS2` while violating `IsProdFactorization`.

**Main declarations**

- **Factorization & marginal sparsity**: `IsProdFactorization`, `isProdFactorization_def`, `isProdFactorization_iff`, `IsMarginalConstraints`, `isMarginalConstraints_def`, `isMarginalConstraints_iff`, `isMarginalConstraints_prodWeights`, `IsMarginalConstraints.sum_lam_eq_sum_axis`, `IsMarginalConstraints.sum_lam_eq_one`, `IsMarginalConstraints.nonneg_xi_of_nonneg_lam`, `IsMarginalConstraints.isUnitIntervalVec_xi`, `IsMarginalConstraints.ncard_support_le_two_pow`.
- **Convex hull & McCormick envelopes**: `multilinearVertexPair`, `marginalFace`, `marginalCellFace`, `convexHull_multilinearVertexPair_eq_marginalFace`, `convexHull_multilinearCellVertexPair_eq_marginalCellFace`, `IsMcCormickOn`, `isMcCormickOn_def`, `isMcCormickOn_iff`, `IsMcCormickOn.of_mul`, `isMcCormickOn_iff_exists_marginal`.
- **Extended-real infima**: `erealInf`, `erealInf_def`, `erealInf_empty`, `erealInf_eq_top_iff`, `erealInf_eq_bot_iff`, `erealInf_le`, `le_erealInf`, `erealInf_eq_coe_of_isMinOn`, `erealInf_le_erealInf_of_subset`, `erealInf_le_erealInf_of_map`, `erealInf_eq_coe_sInf`, `exists_nontrivial_marginalConstraints_not_isProdFactorization`.

**Literature-linked results**

- *theorem, exact match* — Proves convex-hull exactness of marginal vertex weights, 2^n support bounds under per-axis SOS2 constraints, and exact projection equivalence with McCormick's bivariate bilinear envelope. (38 declarations; McCormick 1976; Rikun 1997; Vielma, Ahmed & Nemhauser 2009)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*; [Rikun 1997](https://doi.org/10.1023/a:1008217604285), *A Convex Envelope Formula for Multilinear Functions*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*


### Rectangular Grids and Multilinear Interpolation of Lookup Tables

`PaperLib.Optimization.IntegerProgramming.MultilinearGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MultilinearGrid.lean) · 32 public theorems · 10 definitions · 715 lines

Reusable optimization and numerical-analysis infrastructure for non-uniform rectangular grids and multilinear interpolation over `ℝ`:

1. **Multidimensional rectangular grids and product weights**: `RectGrid n dims`, `MultiIdx dims`, bounding box `RectGrid.box`, grid vertices `RectGrid.vertex`, `prodWeights`, axis-sum factorization `sum_prodWeights`, coordinate moment identity `sum_prodWeights_mul_coord`, and separable product factorization `sum_prodWeights_mul_prod`.
2. **Multilinear and recursive interpolation**: `multilinearEval`, `multilinearInterp`, and recursive axis-by-axis interpolation `recInterp`. Proves `convexHull ℝ G.gridPoints = G.box`, nodal exactness `multilinearInterp_vertex`, global equality `multilinearInterp_eq_recInterp` across all dimensions (with `n = 1` and `n = 3` specializations), exactness on separable affine products and off-diagonal quadratic forms, table enclosure bounds, and continuity on `G.box`.
3. **Non-vacuity and separation witness**: explicit non-uniform `2 × 3` grid verifying exact bilinear interpolation on `x₀ * x₁` versus strict approximation gap on `x₀ ^ 2`.

**Main declarations**

- **Rectangular grids & product weights**: `RectGrid`, `MultiIdx`, `RectGrid.box`, `RectGrid.vertex`, `RectGrid.gridPoints`, `RectGrid.init`, `prodWeights`, `prodWeights_def`, `prodWeights_apply`, `sum_prodWeights`, `prodWeights_nonneg`, `sum_prodWeights_mul_coord`, `sum_prodWeights_mul_prod`.
- **Multilinear & recursive interpolation**: `multilinearEval`, `multilinearInterp`, `recInterp`, `convexHull_gridPoints_eq_box`, `multilinearInterp_vertex`, `multilinearInterp_eq_recInterp`, `multilinearInterp_fin_one`, `multilinearInterp_fin_three`, `multilinearInterp_of_linear_prod`, `multilinearInterp_add`, `multilinearInterp_const_mul`, `multilinearInterp_of_offDiagQuad`, `multilinearEval_mem_Icc`, `continuousOn_multilinearInterp`, `exists_nontrivial_nonuniform_interp_witness`.

**Literature-linked results**

- *theorem, close match* — Proves partition-of-unity and coordinate moment identities for product weights, nodal exactness, and global agreement between tensor-product multilinear interpolation and recursive 1D interpolation. (32 declarations; Vielma, Ahmed & Nemhauser 2009; Rikun 1997)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Rikun 1997](https://doi.org/10.1023/a:1008217604285), *A Convex Envelope Formula for Multilinear Functions*; [Beale & Forrest 1976](https://doi.org/10.1007/bf01580653), *Global optimization using special ordered sets*


### Multiparametric 0--1 Combinatorial Optimization and Algorithm A-$Q$

`PaperLib.Optimization.IntegerProgramming.Multiparametric.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/Multiparametric/Basic.lean) · 68 public theorems · 14 definitions · 1,017 lines

Flags: 1 formalization caveat

Foundational theory of Crema's separation-based multiparametric 0--1 combinatorial optimization framework over finite index types `ι`, formalized under standard Lean axioms:

1. **Binary vector sets (`PaperLib.Optimization.IsBinarySet`)**: `X ⊆ {0, 1}^ι`, finiteness (`PaperLib.Optimization.finite_of_isBinarySet`), and cardinality bound `2 ^ Fintype.card ι` (`PaperLib.Optimization.card_le_two_pow_of_forall_isBinary`).
2. **Combinatorial minimization (`PaperLib.Optimization.IsCombOptimal`, `PaperLib.Optimization.combOptVal`)**: parameterized problems `P(c) : min_{x ∈ X} c ⬝ᵥ x`, attainment, lower bounds, and existence for nonempty finite and binary sets.
3. **`(ε, Ω)`-optimal multiparametric solutions (`PaperLib.Optimization.IsEpsOMPS`)**: finite nonempty portfolios `S ⊆ X` within additive optimality gap `ε` across `Ω`, and `Finset.inf'` characterization (`PaperLib.Optimization.isEpsOMPS_iff_inf'_sub_le`).
4. **Separation problem `Q(S)` and Algorithm `A-Q`**: `PaperLib.Optimization.mpSepObj`, `PaperLib.Optimization.IsMpSepOptimal`, `PaperLib.Optimization.mpSepVal`, separation upper bounds, optimality of `x*` for `P(c*)`, non-membership `x* ∉ S`, existence on compact `Ω` and finite `X`, recursive solver `PaperLib.Optimization.aqIter` / `PaperLib.Optimization.aqSolve`, and step-relation termination `PaperLib.Optimization.isEpsOMPS_of_aqStep_terminates`.
5. **Exact Big-$M$ MILP linearization of `Q(S)`**: `PaperLib.Optimization.IsMpSepMILPFeasible`, `PaperLib.Optimization.mpSepMILPObj`, `PaperLib.Optimization.IsMpSepMILPOptimal`, feasible upper bound `PaperLib.Optimization.IsMpSepMILPFeasible.obj_le_mpSepObj`, exact optimality equivalence `PaperLib.Optimization.isMpSepMILPOptimal_iff`, and supremum equality `PaperLib.Optimization.mpSepMILPVal_eq_mpSepVal`.

**Main definitions**

- `PaperLib.Optimization.IsBinarySet`: predicate `X ⊆ {0, 1}^ι`.
- `PaperLib.Optimization.IsCombOptimal`, `PaperLib.Optimization.combOptVal`: optimality and optimal objective value for `P(c)`.
- `PaperLib.Optimization.IsEpsOMPS`: `(ε, Ω)`-optimal multiparametric solutions (`(ε, Ω)`-omps).
- `PaperLib.Optimization.mpSepObj`, `PaperLib.Optimization.IsMpSepOptimal`, `PaperLib.Optimization.mpSepVal`: separation problem `Q(S)` objective, optimality, and value.
- `PaperLib.Optimization.aqIter`, `PaperLib.Optimization.aqSolve`, `PaperLib.Optimization.IsAqStep`: recursive Algorithm `A-Q` and its step transition relation.
- `PaperLib.Optimization.IsMpSepMILPFeasible`, `PaperLib.Optimization.mpSepMILPObj`, `PaperLib.Optimization.IsMpSepMILPOptimal`, `PaperLib.Optimization.mpSepMILPVal`: Big-$M$ MILP linearization of `Q(S)`.

**Main results**

- `PaperLib.Optimization.finite_of_isBinarySet`, `PaperLib.Optimization.card_le_two_pow_of_forall_isBinary`, `PaperLib.Optimization.exists_isCombOptimal_of_finite`, `PaperLib.Optimization.IsBinarySet.exists_isCombOptimal`: finiteness, `2 ^ Fintype.card ι` cardinality bound, and attainment of optima for `P(c)`.
- `PaperLib.Optimization.isEpsOMPS_iff_inf'_sub_le`: `Finset.inf'` characterization of `IsEpsOMPS`.
- `PaperLib.Optimization.isEpsOMPS_of_forall_mpSepObj_le`, `PaperLib.Optimization.isEpsOMPS_of_mpSepVal_le`, `PaperLib.Optimization.IsMpSepOptimal.isCombOptimal`, `PaperLib.Optimization.IsMpSepOptimal.notMem_of_lt`, `PaperLib.Optimization.exists_isMpSepOptimal_of_isCompact`: separation bounds, optimality of `x*` for `P(c*)`, strict-separation non-membership, and existence on compact `Ω`.
- `PaperLib.Optimization.aqSolve_isEpsOMPS`, `PaperLib.Optimization.aqSolve_card_le`, `PaperLib.Optimization.aqSolve_card_le_two_pow`, `PaperLib.Optimization.isEpsOMPS_of_aqStep_terminates`: correctness and finite termination of Algorithm `A-Q`.
- `PaperLib.Optimization.IsMpSepMILPFeasible.obj_le_mpSepObj`, `PaperLib.Optimization.isMpSepMILPOptimal_iff`, `PaperLib.Optimization.mpSepMILPVal_eq_mpSepVal`: exact equivalence between the Big-$M$ MILP linearization and `Q(S)`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Evans & Steuer 1973](https://doi.org/10.1007/bf01580111), *A revised simplex method for linear multiple objective programs*; [Ehrgott, Ide & Schöbel 2014](https://doi.org/10.1016/j.ejor.2014.03.013), *Minmax robustness for multi-objective optimization problems*; [Dinkelbach 1967](https://doi.org/10.1287/mnsc.13.7.492), *On Nonlinear Fractional Programming*


### Interval Objective-Space Multiparametric Reduction

`PaperLib.Optimization.IntegerProgramming.Multiparametric.Interval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/Multiparametric/Interval.lean) · 36 public theorems · 9 definitions · 662 lines

Objective-space elimination for multiparametric 0--1 combinatorial optimization when the parameter domain is an interval box `Ω = Set.Icc L U` (`L, U : ι → ℝ`, `L ≤ U`), formalized under standard Lean axioms:

1. **Adversarial cost vector (`PaperLib.Optimization.worstCost`)**: `c⁺(x)_j = L_j x_j + U_j (1 - x_j)`, endpoint evaluations at `0` and `1`, interval-box containment `worstCost L U x ∈ Set.Icc L U`, and the binary dot-product identity `worstCost L U x ⬝ᵥ x = L ⬝ᵥ x`.
2. **Interval parameter optimality characterization (`PaperLib.Optimization.exists_isCombOptimal_Icc_iff_worstCost`)**: for binary `X ⊆ {0, 1}^ι`, `L ≤ U`, and `x ∈ X`, there exists `c ∈ Set.Icc L U` making `x` optimal for `P(c)` if and only if `x` is optimal for `P(worstCost L U x)`.
3. **Reduced separation problem `Q⁺(S)` (`PaperLib.Optimization.mpSepPlusObj`, `PaperLib.Optimization.IsMpSepPlusOptimal`, `PaperLib.Optimization.mpSepPlusVal`)**: objective-free separation over `X` alone and exact equivalence with `Q(S)` on `Ω = Set.Icc L U` whenever `S ⊆ [0, 1]^ι` (`PaperLib.Optimization.mpSepObj_le_mpSepPlusObj`, `PaperLib.Optimization.mpSepPlusVal_eq_mpSepVal_Icc`, `PaperLib.Optimization.IsMpSepOptimal.to_isMpSepPlusOptimal`, `PaperLib.Optimization.IsMpSepPlusOptimal.worstCost_isMpSepOptimal`).
4. **Pure `0-1` ILP reformulation of `Q⁺(S)` (`PaperLib.Optimization.mpSepPlusCoeff`, `PaperLib.Optimization.IsMpSepPlusMILPFeasible`, `PaperLib.Optimization.mpSepPlusMILPObj`, `PaperLib.Optimization.IsMpSepPlusMILPOptimal`, `PaperLib.Optimization.mpSepPlusMILPVal`)**: exact affine identity `worstCost L U x ⬝ᵥ y = U ⬝ᵥ y - mpSepPlusCoeff L U y ⬝ᵥ x`, feasible upper bound, canonical lifting, exact optimality equivalence (`PaperLib.Optimization.isMpSepPlusMILPOptimal_iff`), and supremum value equality (`PaperLib.Optimization.mpSepPlusMILPVal_eq_mpSepPlusVal`).

**Main definitions**

- `PaperLib.Optimization.worstCost`: adversarial cost vector `L j * x j + U j * (1 - x j)`.
- `PaperLib.Optimization.mpSepPlusObj`, `PaperLib.Optimization.IsMpSepPlusOptimal`, `PaperLib.Optimization.mpSepPlusVal`: reduced interval separation problem `Q⁺(S)` objective, optimality predicate, and optimal value.
- `PaperLib.Optimization.mpSepPlusCoeff`, `PaperLib.Optimization.IsMpSepPlusMILPFeasible`, `PaperLib.Optimization.mpSepPlusMILPObj`, `PaperLib.Optimization.IsMpSepPlusMILPOptimal`, `PaperLib.Optimization.mpSepPlusMILPVal`: pure `0-1` ILP reformulation of `Q⁺(S)`.

**Main results**

- `PaperLib.Optimization.worstCost_eq_L_of_eq_one`, `PaperLib.Optimization.worstCost_eq_U_of_eq_zero`, `PaperLib.Optimization.worstCost_mem_Icc_of_isBinary`, `PaperLib.Optimization.worstCost_dotProduct_self_of_isBinary`: endpoint, box-containment, and dot-product properties of `worstCost`.
- `PaperLib.Optimization.exists_isCombOptimal_Icc_iff_worstCost`: interval parameter optimality characterization over `Set.Icc L U`.
- `PaperLib.Optimization.IsMpSepPlusOptimal.mpSepPlusObj_eq_mpSepPlusVal`, `PaperLib.Optimization.mpSepObj_worstCost_eq_mpSepPlusObj`, `PaperLib.Optimization.mpSepObj_le_mpSepPlusObj`, `PaperLib.Optimization.mpSepPlusVal_eq_mpSepVal_Icc`, `PaperLib.Optimization.IsMpSepOptimal.to_isMpSepPlusOptimal`, `PaperLib.Optimization.IsMpSepPlusOptimal.worstCost_isMpSepOptimal`: exact equivalence between `Q(S)` on `Set.Icc L U` and `Q⁺(S)`.
- `PaperLib.Optimization.worstCost_dotProduct_eq`, `PaperLib.Optimization.IsMpSepPlusMILPFeasible.le_worstCost_dotProduct`, `PaperLib.Optimization.IsMpSepPlusMILPFeasible.obj_le_mpSepPlusObj`, `PaperLib.Optimization.isMpSepPlusMILPFeasible_canonical`, `PaperLib.Optimization.isMpSepPlusMILPOptimal_iff`, `PaperLib.Optimization.mpSepPlusMILPVal_eq_mpSepPlusVal`: exact pure `0-1` ILP reformulation of `Q⁺(S)`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Crema 2002](https://doi.org/10.1016/s0377-2217(01)00163-1), *The multiparametric 0–1-integer linear programming problem: A unified approach*; [Crema 2000](https://doi.org/10.1016/s0377-2217(99)00193-9), *An algorithm for the multiparametric 0–1-integer linear programming problem relative to the objective function*; [Ehrgott, Ide & Schöbel 2014](https://doi.org/10.1016/j.ejor.2014.03.013), *Minmax robustness for multi-objective optimization problems*


### Totally Unimodular Binary Equality Polyhedra and Threshold Functions

`PaperLib.Optimization.IntegerProgramming.Multiparametric.Relaxation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/Multiparametric/Relaxation.lean) · 29 public theorems · 4 definitions · 754 lines

Foundational relaxation and piecewise-linear threshold infrastructure for multiparametric robust combinatorial optimization:

1. **Totally unimodular binary equality polyhedra (`PaperLib.Optimization.binaryEqFeasible`, `PaperLib.Optimization.boxEqRelaxation`)**: binary equality feasible sets `{x ∈ {0, 1}^n | A x = b}` and their `[0, 1]^n` linear relaxations `{x ∈ [0, 1]^n | A x = b}` for integer matrices `A : Matrix m n ℤ` and integer right-hand sides `b : m → ℤ`. When `A` is totally unimodular over finite `m` and `n`, every extreme point of `boxEqRelaxation A b` (and every extreme point of any optimal face of `boxEqRelaxation A b`) lies in `binaryEqFeasible A b`, linear minimization over `boxEqRelaxation A b` attains its minimum at a binary extreme point, and the LP relaxation infimum equals the binary infimum. A concrete `1 × 2` totally unimodular sharpness theorem shows that non-extreme optimal solutions of `boxEqRelaxation A b` need not be binary.
2. **Piecewise-linear convex threshold functions (`PaperLib.Optimization.thresholdPiecewise`)**: continuous functions `π ↦ γ * π + ∑ j, u j * max 0 (v j - π)` arising from dualizing unit-box budgeted uncertainty sets, their global convexity on `ℝ` and `[0, ∞)` for `u ≥ 0`, exact piecewise affine representation and monotonicity of slopes on ordered breakpoints `v : Fin q → ℝ`, discrete minimum attainment over `{(0 : ℝ)} ∪ Set.range v` on `[0, ∞)` for `0 ≤ γ`, a private `Fin 2` corner witness, and a concrete `Fin 2` non-convexity result for negative weights.

**Main definitions**

- `PaperLib.Optimization.binaryEqFeasible`, `PaperLib.Optimization.boxEqRelaxation`: binary equality feasible set `{x ∈ {0, 1}^n | A x = b}` and its `[0, 1]^n` LP relaxation.
- `PaperLib.Optimization.thresholdPiecewise`: piecewise-linear threshold function `π ↦ γ * π + ∑ j, u j * max 0 (v j - π)`.

**Main results**

- **Binary equality feasible sets and box relaxations**: `PaperLib.Optimization.binaryEqFeasible_def`, `PaperLib.Optimization.mem_binaryEqFeasible_iff`, `PaperLib.Optimization.finite_binaryEqFeasible`, `PaperLib.Optimization.boxEqRelaxation_def`, `PaperLib.Optimization.mem_boxEqRelaxation_iff`, `PaperLib.Optimization.binaryEqFeasible_subset_boxEqRelaxation`, `PaperLib.Optimization.convex_boxEqRelaxation`, `PaperLib.Optimization.isClosed_boxEqRelaxation`, `PaperLib.Optimization.isCompact_boxEqRelaxation`, `PaperLib.Optimization.isBounded_boxEqRelaxation`.
- **Totally unimodular exactness and sharpness**: `PaperLib.Optimization.IsTotallyUnimodular.extremePoints_boxEqRelaxation_subset_binaryEqFeasible`, `PaperLib.Optimization.IsTotallyUnimodular.extremePoints_optimalFace_subset_binaryEqFeasible`, `PaperLib.Optimization.IsTotallyUnimodular.exists_mem_extremePoints_boxEqRelaxation_isLeast`, `PaperLib.Optimization.IsTotallyUnimodular.binaryEqFeasible_nonempty_iff`, `PaperLib.Optimization.IsTotallyUnimodular.sInf_boxEqRelaxation_eq_binaryEqFeasible`, `PaperLib.Optimization.IsTotallyUnimodular.exists_binary_optimal_of_boxEqRelaxation`, `PaperLib.Optimization.exists_nonbinary_optimal_boxEqRelaxation_fin2`.
- **Piecewise-linear threshold functions**: `PaperLib.Optimization.thresholdPiecewise_def`, `PaperLib.Optimization.thresholdPiecewise_apply`, `PaperLib.Optimization.continuous_thresholdPiecewise`, `PaperLib.Optimization.convexOn_thresholdPiecewise`, `PaperLib.Optimization.convexOn_Ici_thresholdPiecewise`, `PaperLib.Optimization.strictMono_cons_zero`, `PaperLib.Optimization.thresholdPiecewise_eq_piece`, `PaperLib.Optimization.thresholdPiecewise_eq_tail`, `PaperLib.Optimization.thresholdPiecewise_slope_mono`, `PaperLib.Optimization.thresholdPiecewise_slope_strictMono`, `PaperLib.Optimization.exists_mem_zero_union_range_isLeast_thresholdPiecewise`, `PaperLib.Optimization.not_convexOn_thresholdPiecewise_neg_weight_fin2`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Crema 2002](https://doi.org/10.1016/s0377-2217(01)00163-1), *The multiparametric 0–1-integer linear programming problem: A unified approach*; [Evans & Steuer 1973](https://doi.org/10.1007/bf01580111), *A revised simplex method for linear multiple objective programs*; [Radzik 1998](https://doi.org/10.1007/978-1-4613-0303-9_6), *Fractional Combinatorial Optimization*


### Multiple-Choice RLT1 Bilinear Linearization and Guignard Row-Column Splitting

`PaperLib.Optimization.IntegerProgramming.MultipleChoiceRLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/MultipleChoiceRLT.lean) · 133 public theorems · 14 definitions · 1,397 lines

Reusable optimization infrastructure over `ℝ` for bilinear multiple-choice programs, built on `Optimization.IsBinary`, `Optimization.IsBinaryVec`, `Optimization.IsUnitIntervalVec` (`PaperLib.Optimization.IntegerProgramming.BlockFixing`) and `PaperLib.UnitCommitment.rowSum`, `PaperLib.UnitCommitment.colSum`, `PaperLib.UnitCommitment.grandSum`, `PaperLib.UnitCommitment.IsBinaryMatrix`, `PaperLib.UnitCommitment.IsUnitBoxMatrix` (`PaperLib.Optimization.IntegerProgramming.UnitCommitment.MatrixSum`):

1. **Multiple-choice simplex and binary selection vectors**: `IsMultipleChoiceVec`, `IsBinaryMultipleChoiceVec`, index nonemptiness, unique active coordinate `activeCoord`, convexity and compactness of the simplex, finiteness, and canonical equivalence and cardinality `|A|` of binary multiple-choice vectors (`equivIsBinaryMultipleChoiceVec`, `card_isBinaryMultipleChoiceVec`).
2. **Outer products, bilinear pairings, and RLT1 coupling**: `outerProdMatrix`, `bilinearSum`, `IsRLTCoupled`, one-sided row and column relaxations `IsRLTRowRelaxed` and `IsRLTColRelaxed`, transposition duality, nonemptiness, convexity, closedness, and compactness.
3. **Sherali--Adams RLT1 exactness**: one-sided binary sufficiency (`eq_outerProdMatrix_of_binary_left`, `eq_outerProdMatrix_of_binary_right`), uniqueness (`isRLTCoupled_iff_eq_outerProdMatrix`), integrality and logical equivalences (`IsRLTCoupled.isBinaryMatrix`, `IsRLTCoupled.entry_eq_zero_iff`, `IsRLTCoupled.entry_eq_one_iff`), objective preservation, bundled equivalence `rltMultipleChoiceEquiv`, objective image and infimum equality (`rltMultipleChoice_image_eq`, `sInf_rltMultipleChoice_eq`), and global-minimizer equivalence (`isMinOn_rltMultipleChoice_iff`).
4. **Guignard symmetric row-column half-splitting**: exact half-split identity `bilinearSum_half_split`, explicit vertex minimizers `rowMinMatrix` and `colMinMatrix` attaining row- and column-relaxed minima with closed-form `Finset.inf'` values, and combined Guignard lower bounds `guignard_halfSplit_le` and `guignard_halfSplit_minMatrix_le`.
5. **Sharpness and benchmark witnesses**: `Fin 2` fractional RLT1 non-uniqueness and strict LP relaxation gap under `G = 1`, `Fin 1` infeasibility under inequality-choice weakening, and non-vacuous `Fin 2` binary RLT1 uniqueness.

**Main declarations**

- **Multiple-choice vectors**: `Optimization.IsMultipleChoiceVec`, `Optimization.IsBinaryMultipleChoiceVec`, `Optimization.IsMultipleChoiceVec.nonempty`, `Optimization.IsBinaryMultipleChoiceVec.existsUnique_eq_one`, `Optimization.activeCoord`, `Optimization.activeCoord_spec`, `Optimization.eq_zero_of_ne_activeCoord`, `Optimization.apply_eq_ite_activeCoord`, `Optimization.convex_isMultipleChoiceVec`, `Optimization.isCompact_isMultipleChoiceVec`, `Optimization.finite_isBinaryMultipleChoiceVec`, `Optimization.equivIsBinaryMultipleChoiceVec`, `Optimization.card_isBinaryMultipleChoiceVec`.
- **Outer products & RLT1 systems**: `Optimization.outerProdMatrix`, `Optimization.bilinearSum`, `Optimization.IsRLTCoupled`, `Optimization.IsRLTRowRelaxed`, `Optimization.IsRLTColRelaxed`, `Optimization.rowSum_outerProdMatrix`, `Optimization.colSum_outerProdMatrix`, `Optimization.bilinearSum_outerProdMatrix`, `Optimization.continuous_bilinearSum`, `Optimization.isRLTCoupled_outerProdMatrix`, `Optimization.nonempty_isRLTRowRelaxed`, `Optimization.nonempty_isRLTColRelaxed`, `Optimization.nonempty_isRLTCoupled`, `Optimization.convex_isRLTCoupled`, `Optimization.isCompact_isRLTCoupled`.
- **Sherali--Adams RLT1 exactness**: `Optimization.eq_outerProdMatrix_of_binary_left`, `Optimization.eq_outerProdMatrix_of_binary_right`, `Optimization.IsRLTCoupled.eq_outerProdMatrix_of_left`, `Optimization.IsRLTCoupled.eq_outerProdMatrix_of_right`, `Optimization.isRLTCoupled_iff_eq_outerProdMatrix`, `Optimization.IsRLTCoupled.isBinaryMatrix`, `Optimization.IsRLTCoupled.entry_eq_zero_iff`, `Optimization.IsRLTCoupled.entry_eq_one_iff`, `Optimization.IsRLTCoupled.bilinearSum_eq`, `Optimization.rltMultipleChoiceEquiv`, `Optimization.rltMultipleChoice_image_eq`, `Optimization.sInf_rltMultipleChoice_eq`, `Optimization.isMinOn_rltMultipleChoice_iff`.
- **Guignard half-split relaxation**: `Optimization.bilinearSum_half_split`, `Optimization.rowArgMin`, `Optimization.rowMinMatrix`, `Optimization.isRLTRowRelaxed_rowMinMatrix`, `Optimization.isBinaryMatrix_rowMinMatrix`, `Optimization.bilinearSum_rowMinMatrix`, `Optimization.bilinearSum_rowMinMatrix_le`, `Optimization.isMinOn_bilinearSum_rowMinMatrix`, `Optimization.colArgMin`, `Optimization.colMinMatrix`, `Optimization.isRLTColRelaxed_colMinMatrix`, `Optimization.isBinaryMatrix_colMinMatrix`, `Optimization.bilinearSum_colMinMatrix`, `Optimization.bilinearSum_colMinMatrix_le`, `Optimization.isMinOn_bilinearSum_colMinMatrix`, `Optimization.guignard_halfSplit_le`, `Optimization.guignard_halfSplit_minMatrix_le`, `Optimization.guignard_halfSplit_inf'_le`.
- **Sharpness & witnesses**: `Optimization.exists_fractional_rlt_nonunique_witness`, `Optimization.exists_rlt_strict_lp_gap_witness`, `Optimization.not_isRLTCoupled_ineq_choice_fin_one`, `Optimization.exists_binary_rlt_unique_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves Sherali-Adams RLT1 outer-product exactness when either factor is binary, extreme-point integrality of one-sided row/column relaxations, and Lagrangian splitting bounds. (133 declarations; Sherali & Adams 1990; Sherali & Adams 1994)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Balas 2018](https://doi.org/10.1007/978-3-030-00148-3), *Disjunctive Programming*; [Sherali & Adams 1990](https://doi.org/10.1137/0403036), *A Hierarchy of Relaxations between the Continuous and Convex Hull Representations for Zero-One Programming Problems*; [Sherali & Adams 1994](https://doi.org/10.1016/0166-218x(92)00190-w), *A hierarchy of relaxations and convex hull characterizations for mixed-integer zero—one programming problems*


### Normalized Extreme-Ray Generators, Hilbert Basis Height, and Strong Hilbert Basis Conjecture

`PaperLib.Optimization.IntegerProgramming.NormalizedHilbertHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/NormalizedHilbertHeight.lean) · 95 public theorems · 24 definitions · 1,309 lines

Flags: 3 formalization caveats · states conjecture(s)

This module develops normalized extreme-ray generators and Hilbert basis height for rational polyhedral cones defined by full-column-rank integer matrices, together with canonical formal statements of the Strong, Full-Dimensional Strong, and Weak Hilbert Basis Conjectures under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`nonnegPointedCone`, `nonnegCone`, `nonnegCone_eq_halfspacePolyhedron_neg`, `convex_nonnegCone`, `isClosed_nonnegCone`, `fg_nonnegPointedCone_intCast`, `salient_nonnegPointedCone_of_injective`, `mem_interior_nonnegCone_iff`, `coneDual`, `colMinorGcd`, `colMinorGcd_dvd_det_submatrix`, `dvd_colMinorGcd_iff`, `colMinorGcd_mul_right`, `colMinorGcd_pos_of_rank_eq`, `maxFullColMinor`, `maxFullColMinor_nonneg`, `abs_det_submatrix_le_maxFullColMinor`, `exists_abs_det_eq_maxFullColMinor`, `maxFullColMinor_mul_right`, `colMinorGcd_dvd_maxFullColMinor`, `maxFullColMinor_map_intCast`, `maxFullColMinor_map_ratCast`, `minInvColMinor`, `minInvColMinor_le_natAbs_det`, `minInvColMinor_pos_of_rank_eq`, `intVecGcd`, `intVecGcd_dvd`, `dvd_intVecGcd_iff`, `intVecGcd_eq_zero_iff`, `intVecGcd_pos_iff`, `intVecGcd_smul`, `intVecGcd_mul`, `intVecGcd_dvd_mulVec_apply`, `IsPrimitiveIntVec`, `IsPrimitiveIntVec.ne_zero`, `div_intVecGcd_isPrimitiveIntVec`, `IsPrimitiveIntVec.eq_of_real_smul`, `primitiveRayGens`, `exists_mem_primitiveRayGens_smul_eq`, `primitiveRayGens_finite` …

**Literature-linked results**

- *conjecture, exact match* — Formulates the Strong Hilbert Basis Conjecture asserting that for every full-column-rank integer matrix A, every Hilbert basis element of its nonnegative dual cone has generator height at most n - 1 with respect to the normalized extreme-ray generators. (1 declaration; Henk, Kuhlmann & Weismantel 2022; Bruns, Gubeladze, Henk et al. 1999; Henk & Weismantel 1997)
- *conjecture, exact match* — Formulates the Full-Dimensional Strong Hilbert Basis Conjecture restricting StrongHilbertBasisConjecture to pointed full-dimensional cones. (1 declaration; Henk, Kuhlmann & Weismantel 2022; Bruns, Gubeladze, Henk et al. 1999; Henk & Weismantel 1997)
- *conjecture, exact match* — Formulates the Weak Hilbert Basis Conjecture asserting a dimension-only upper bound B(n) on the normalized Hilbert basis height of every full-column-rank integer matrix cone in R^n. (1 declaration; Henk, Kuhlmann & Weismantel 2022; Bruns, Gubeladze, Henk et al. 1999; Henk & Weismantel 1997)
- *theorem, exact match* — Proves unimodular equivalence for normalized extreme rays, parallelotope height bounds, logical implications among the Strong, Full-Dimensional Strong, and Weak Hilbert Basis Conjectures, and unconditional 1D/2D/unimodular cases. (95 declarations; Henk, Kuhlmann & Weismantel 2022; Henk & Weismantel 1997; Cook, Fonlupt & Schrijver 1986; Bruns, Gubeladze, Henk et al. 1999)

**Sources**: [De Loera, Hemmecke & Köppe 2012](https://doi.org/10.1137/1.9781611972443), *Algebraic and Geometric Ideas in the Theory of Discrete Optimization*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Henk, Kuhlmann & Weismantel 2022](https://doi.org/10.1137/21m145416x), *On Lattice Width of Lattice-Free Polyhedra and Height of Hilbert Bases*; [Bruns, Gubeladze, Henk et al. 1999](https://doi.org/10.1515/crll.1999.045), *A counterexample to an integer analogue of Carathéodory's theorem*; [Henk & Weismantel 1997](https://doi.org/10.1007/bf03322141), *The height of minimal Hilbert bases*; [Cook, Fonlupt & Schrijver 1986](https://doi.org/10.1016/0095-8956(86)90064-x), *An integer analogue of Carathéodory's theorem*


### Polyhedral Lifting for Interval-Bounded Variables and Conic Scaling

`PaperLib.Optimization.IntegerProgramming.PolyhedralLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/PolyhedralLift.lean) · 49 public theorems · 6 definitions · 1,230 lines

This module formalizes two general polyhedral lifting principles in real vector spaces and their mixed-integer and rational polyhedrality specializations, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Interval-bounded variable lift (`PaperLib.Optimization.intervalLiftSet`)**: for `P : Set E` and linear maps `C D : E →ₗ[ℝ] (k → ℝ)` with `∀ x ∈ P, C x ≤ D x`, proves convexity, extreme-point characterization and projection, convex-hull lifting, `mixedIntegerHull` / `integerHull` / `Matrix k n ℝ` / graph-and-affine (`C = D`, `y = C x + c`) specializations, `prodSumEquiv` invariance, and `TauCeti.IsRationalPolyhedron` preservation.
2. **Conic right-hand-side scaling lift (`PaperLib.Optimization.conicScaleLiftSet`)**: for a convex cone `K : Set E` and nonempty `L : ι → Module.Dual ℝ E` with `0 ≤ L j x` and `(∀ j, L j x ≤ 0) → x = 0` on `K`, proves `0 ≤ p.2 ≤ 1`, extreme-point characterization (`(0, 0)` and `(x, 1)` for extreme points `x` of `unitSlice K L`), convex-hull lifting, `mixedIntegerHull` / `integerHull` invariance under `prodScalarSumEquiv`, and `TauCeti.IsRationalPolyhedron` preservation.
3. **Non-vacuity and sharpness witnesses on `Fin 2 → ℝ`**: positive witnesses and sharpness counterexamples when `∀ x ∈ P, C x ≤ D x`, `∀ x ∈ K, ∀ j, 0 ≤ L j x`, or `∀ x ∈ K, (∀ j, L j x ≤ 0) → x = 0` fails.

**Main definitions**

- `PaperLib.Optimization.prodSumEquiv`, `PaperLib.Optimization.prodScalarSumEquiv`: coordinate-sum linear equivalences `(n → ℝ) × (k → ℝ) ≃ₗ[ℝ] ((n ⊕ k) → ℝ)` and `(n → ℝ) × ℝ ≃ₗ[ℝ] ((n ⊕ Unit) → ℝ)`.
- `PaperLib.Optimization.intervalLiftSet`: interval-bounded variable lift `{p : E × (k → ℝ) | p.1 ∈ P ∧ C p.1 ≤ p.2 ∧ p.2 ≤ D p.1}`.
- `PaperLib.Optimization.unitSlice`: unit slice `{x ∈ K | ∀ j, L j x ≤ 1}` of `K`.
- `PaperLib.Optimization.conicScaleLiftSet`: conic right-hand-side scaling lift `{p : E × ℝ | p.1 ∈ K ∧ (∀ j, L j p.1 ≤ p.2) ∧ p.2 ≤ 1}`.

**Main results**

- `PaperLib.Optimization.convex_intervalLiftSet`, `PaperLib.Optimization.mem_extremePoints_intervalLiftSet_iff`, `PaperLib.Optimization.fst_mem_extremePoints_of_mem_extremePoints_intervalLiftSet`, `PaperLib.Optimization.fst_image_extremePoints_intervalLiftSet`, `PaperLib.Optimization.intervalLiftSet_eq_convexHull`, `PaperLib.Optimization.setOf_snd_eq_add_eq_convexHull`, `PaperLib.Optimization.mixedIntegerHull_image_prodSumEquiv_intervalLiftSet`, `PaperLib.Optimization.isRationalPolyhedron_image_prodSumEquiv_intervalLiftSet`: extreme-point characterization, convex-hull lifting, mixed-integer hull commutation, and rational polyhedrality for interval-bounded and affine-graph lifts.
- `PaperLib.Optimization.convex_conicScaleLiftSet`, `PaperLib.Optimization.zero_le_snd_and_snd_le_one_of_mem_conicScaleLiftSet`, `PaperLib.Optimization.mem_extremePoints_conicScaleLiftSet_iff`, `PaperLib.Optimization.conicScaleLiftSet_eq_convexHull`, `PaperLib.Optimization.mixedIntegerHull_image_prodScalarSumEquiv_conicScaleLiftSet`, `PaperLib.Optimization.integerHull_image_prodScalarSumEquiv_conicScaleLiftSet`, `PaperLib.Optimization.isRationalPolyhedron_image_prodScalarSumEquiv_conicScaleLiftSet`: scalar bounds, extreme-point characterization, convex-hull lifting, mixed-integer/integer hull commutation, and rational polyhedrality for conic right-hand-side scaling lifts.

**Literature-linked results**

- *theorem, close match* — Proves extreme-point characterizations, convex-hull and mixed-integer/integer-hull commutation, and preservation of rational polyhedrality for interval-bounded and conic-scaling lifts. (49 declarations; Conforti, Cornuéjols & Zambelli 2014; Balas 1998; Ziegler 1995)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Balas 2018](https://doi.org/10.1007/978-3-030-00148-3), *Disjunctive Programming*; [Balas 1998](https://doi.org/10.1016/s0166-218x(98)00136-x), *Disjunctive programming: Properties of the convex hull of feasible points*


### Active-Coordinate Polyhedral Separation via Motzkin's Transposition Theorem

`PaperLib.Optimization.IntegerProgramming.PolyhedralSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/PolyhedralSeparation.lean) · 4 public theorems · 0 definitions · 524 lines

This module derives active-coordinate polyhedral separation over arbitrary linearly ordered fields and in Euclidean standard-form polyhedra from Motzkin's transposition theorem of the alternative (`Matrix.exists_forall_mulVec_lt_zero_and_le_zero_iff` in `PaperLib.Optimization.IntegerProgramming.Motzkin`).

**Main declarations**

- `Matrix.exists_polyhedral_active_separation_of_subset`: per-subset active-coordinate Motzkin separation alternative over an arbitrary linearly ordered field `K`.
- `Matrix.exists_polyhedral_active_separation`: uniform-constant active-coordinate polyhedral separation lemma over `EuclideanSpace ℝ n`.
- `Matrix.exists_nontrivial_polyhedral_active_separation_witness`, `Matrix.exists_polyhedral_active_separation_slater_counterexample`: concrete nontrivial positive and Slater-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves quantitative active-coordinate separation dichotomies on standard-form polyhedra with a Slater interior point via Motzkin's transposition theorem. (4 declarations; Dantzig & Curtis Eaves 1973; Mangasarian 1994; Bachem & Kern 1992)

**Sources**: [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Bachem & Kern 1992](https://doi.org/10.1007/978-3-642-58152-6), *Linear Programming Duality*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Dantzig & Curtis Eaves 1973](https://doi.org/10.1016/0097-3165(73)90004-6), *Fourier-Motzkin elimination and its dual*


### Polyhedral Facet Counts and Intrinsic Irredundant Presentations

`PaperLib.Optimization.IntegerProgramming.PolyhedronFacetCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/PolyhedronFacetCount.lean) · 10 public theorems · 1 definitions · 556 lines

Flags: 1 formalization caveat

This module develops the general theory of facet counts and irredundant affine-inequality presentations of convex polyhedra in finite-dimensional real normed spaces:

- `polyhedronFacetCount P` counts the facets (`Convex.IsFacet P Q`) of any subset `P` of a real topological vector space, vanishing on `∅` and `Set.univ`.
- On any finite-dimensional real normed space, every convex polyhedron (`TauCeti.IsConvexPolyhedron P`) has finitely many facets bounded above by the number of defining affine inequalities (`polyhedronFacetCount_setOf_forall_le`, `polyhedronFacetCount_halfspacePolyhedron_le`).
- Every nonempty convex polyhedron `P` admits an intrinsic irredundant inequality description on `affineSpan ℝ P` with `m = polyhedronFacetCount P` continuous affine functionals that are strictly negative at an intrinsic-interior point, individually active at witness points, and in bijection with the facets of `P` (`exists_intrinsic_irredundant_of_isConvexPolyhedron`).
- Pulling back a convex polyhedron along any continuous affine map `A : E →ᴬ[ℝ] F` never increases its number of facets (`polyhedronFacetCount_preimage_le`), with equality for continuous linear equivalences (`polyhedronFacetCount_preimage_continuousLinearEquiv`).

**Main declarations**

- `Optimization.IntegerProgramming.polyhedronFacetCount`, `Optimization.IntegerProgramming.polyhedronFacetCount_empty`, `Optimization.IntegerProgramming.polyhedronFacetCount_univ`.
- `Optimization.IntegerProgramming.finite_setOf_isFacet_of_isConvexPolyhedron`, `Optimization.IntegerProgramming.polyhedronFacetCount_setOf_forall_le`, `Optimization.IntegerProgramming.polyhedronFacetCount_setOf_forall_le_card`, `Optimization.IntegerProgramming.polyhedronFacetCount_halfspacePolyhedron_le`.
- `Optimization.IntegerProgramming.exists_intrinsic_irredundant_of_isConvexPolyhedron`, `Optimization.IntegerProgramming.polyhedronFacetCount_preimage_le`, `Optimization.IntegerProgramming.polyhedronFacetCount_preimage_continuousLinearEquiv`.

**Literature-linked results**

- *theorem, exact match* — Proves finiteness of polyhedronFacetCount bounded by the number of defining inequalities, existence of intrinsic irredundant facet bijections on affineSpan P, and affine pullback monotonicity. (10 declarations; Ziegler 1995; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*


### Matrix Incidence Bipartite Graphs, Row Activities, and Single-Row Propagation

`PaperLib.Optimization.IntegerProgramming.Presolve.Activity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/Presolve/Activity.lean) · 76 public theorems · 14 definitions · 972 lines

Reusable mixed-integer linear programming presolve infrastructure in two parts:

1. **Variable–constraint incidence bipartite graphs (`namespace PaperLib.Matrix`)**: associates to any matrix `A : Matrix m n R` its bipartite simple graph `PaperLib.Matrix.incidenceBipartiteGraph` on vertex set `m ⊕ n` in which row vertex `Sum.inl i` and column vertex `Sum.inr j` are adjacent if and only if `A i j ≠ 0`. Connects vertex neighborhoods and degrees to `Matrix.rowSupport`, `Matrix.colSupport`, `Matrix.rowNnz`, and `Matrix.colNnz`, constructs the canonical bijection `PaperLib.Matrix.incidenceSupportEquivEdgeSet :` `A.supportPattern ≃ (PaperLib.Matrix.incidenceBipartiteGraph A).edgeSet`, and proves that the edge count equals `A.nnz`.
2. **Partial variable fixing, row activity bounds, redundancy, infeasibility, and single-row logical propagation (`namespace PaperLib.Optimization`)**: formalizes Savelsbergh's row-activity calculus over `ℝ` under partial fixing `x_j = x̂_j` (`j ∈ F`) with unfixed variable set `S`, establishing sharp unit-interval and binary row-activity bounds, exact `iff` characterizations of redundant and infeasible rows (`PaperLib.Optimization.IsRedundantRow`, `PaperLib.Optimization.IsInfeasibleRow`), exact `iff` characterizations and soundness of single-row logical variable fixing to zero and to one (`PaperLib.Optimization.RowFixesToZero`, `PaperLib.Optimization.RowFixesToOne`), monotone conservative soundness over supersets of negative row entries, and concrete `Fin 3` positive and negative benchmark witnesses.

**Main declarations**

- **Matrix incidence bipartite graph (`PaperLib.Matrix`)**: `PaperLib.Matrix.incidenceBipartiteGraph`, `PaperLib.Matrix.isBipartiteWith_incidenceBipartiteGraph`, `PaperLib.Matrix.isBipartite_incidenceBipartiteGraph`, `PaperLib.Matrix.neighborSet_incidenceBipartiteGraph_inl`, `PaperLib.Matrix.neighborSet_incidenceBipartiteGraph_inr`, `PaperLib.Matrix.degree_incidenceBipartiteGraph_inl`, `PaperLib.Matrix.degree_incidenceBipartiteGraph_inr`, `PaperLib.Matrix.incidenceSupportEquivEdgeSet`, `PaperLib.Matrix.natCard_edgeSet_incidenceBipartiteGraph_eq_nnz`, `PaperLib.Matrix.card_edgeFinset_incidenceBipartiteGraph_eq_nnz`, `PaperLib.Matrix.exists_incidenceBipartiteGraph_adj_and_nnz_fin_three`, `PaperLib.Matrix.exists_not_incidenceBipartiteGraph_adj_fin_three`.
- **Row activities and positive/negative supports (`PaperLib.Optimization`)**: `PaperLib.Optimization.fixedRowShift`, `PaperLib.Optimization.maxUnfixedActivity`, `PaperLib.Optimization.minUnfixedActivity`, `PaperLib.Optimization.posRowSupport`, `PaperLib.Optimization.negRowSupport`, `PaperLib.Optimization.disjoint_posRowSupport_negRowSupport`, `PaperLib.Optimization.maxUnfixedActivity_eq_sum_posRowSupport`, `PaperLib.Optimization.minUnfixedActivity_eq_sum_negRowSupport`, `PaperLib.Optimization.dotProduct_eq_fixedRowShift_add_sum`, `PaperLib.Optimization.minUnfixedActivity_le_sum`, `PaperLib.Optimization.sum_le_maxUnfixedActivity`, `PaperLib.Optimization.exists_isBinaryVec_sum_eq_maxUnfixedActivity`, `PaperLib.Optimization.exists_isBinaryVec_sum_eq_minUnfixedActivity`.
- **Redundant and infeasible rows (`PaperLib.Optimization`)**: `PaperLib.Optimization.IsRedundantRow`, `PaperLib.Optimization.IsInfeasibleRow`, `PaperLib.Optimization.isRedundantRow_iff_forall_unitInterval_on`, `PaperLib.Optimization.isRedundantRow_iff_forall_isBinary_on`, `PaperLib.Optimization.isInfeasibleRow_iff_not_exists_unitInterval_on`, `PaperLib.Optimization.isInfeasibleRow_iff_not_exists_isBinary_on`.
- **Single-row logical variable fixing (`PaperLib.Optimization`)**: `PaperLib.Optimization.RowFixesToZero`, `PaperLib.Optimization.RowFixesToOne`, `PaperLib.Optimization.rowFixesToOne_iff_sub`, `PaperLib.Optimization.rowFixesToOne_iff_erase`, `PaperLib.Optimization.rowFixesToZero_iff_not_exists_unitInterval_eq_one`, `PaperLib.Optimization.rowFixesToZero_iff_not_exists_isBinary_eq_one`, `PaperLib.Optimization.eq_zero_of_rowFixesToZero`, `PaperLib.Optimization.rowFixesToOne_iff_not_exists_unitInterval_eq_zero`, `PaperLib.Optimization.rowFixesToOne_iff_not_exists_isBinary_eq_zero`, `PaperLib.Optimization.eq_one_of_rowFixesToOne`, `PaperLib.Optimization.sum_le_sum_negRowSupport_of_superset_neg`, `PaperLib.Optimization.rowFixesToZero_of_superset_neg`, `PaperLib.Optimization.rowFixesToOne_of_superset_neg`, `PaperLib.Optimization.rowFixesToOne_of_superset_neg_erase`, `PaperLib.Optimization.exists_isRedundantRow_fin_three`, `PaperLib.Optimization.exists_not_isRedundantRow_fin_three`, `PaperLib.Optimization.exists_isInfeasibleRow_fin_three`, `PaperLib.Optimization.exists_rowFixesToZero_fin_three`, `PaperLib.Optimization.exists_not_rowFixesToZero_fin_three`, `PaperLib.Optimization.exists_rowFixesToOne_fin_three`, `PaperLib.Optimization.exists_not_rowFixesToOne_fin_three`.

**Sources**: [Savelsbergh 1994](https://doi.org/10.1287/ijoc.6.4.445), *Preprocessing and Probing Techniques for Mixed Integer Programming Problems*; [Achterberg, Bixby, Gu et al. 2019](https://doi.org/10.1287/ijoc.2018.0857), *Presolve Reductions in Mixed Integer Programming*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Shifted Binary Expansion of Bounded Integer Variables

`PaperLib.Optimization.IntegerProgramming.Presolve.Binarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/Presolve/Binarization.lean) · 32 public theorems · 7 definitions · 500 lines

Reusable mixed-integer presolve infrastructure for binarizing bounded integer variables `z ∈ [ℓ, u] ∩ ℤ` via shifted positional binary expansions `ℓ + ∑_{p=0}^{m-1} 2^p bx_p` of minimal logarithmic bit-width `m = ⌈log₂(u - ℓ + 1)⌉`.

**Main declarations**

- **Interval cardinality and logarithmic bit-width**: `PaperLib.Optimization.intIntervalLen`, `PaperLib.Optimization.intIntervalLen_eq_zero_of_lt`, `PaperLib.Optimization.intIntervalLen_pos`, `PaperLib.Optimization.intIntervalLen_cast`, `PaperLib.Optimization.card_Icc_int_eq_intIntervalLen`, `PaperLib.Optimization.intBitWidth`, `PaperLib.Optimization.intBitWidth_self`, `PaperLib.Optimization.intIntervalLen_le_two_pow_intBitWidth`, `PaperLib.Optimization.two_pow_pred_lt_intIntervalLen`.
- **Unshifted and shifted positional binary decoding and encoding**: `PaperLib.Optimization.unshiftedBinaryDecodeNat`, `PaperLib.Optimization.unshiftedBinaryDecodeReal`, `PaperLib.Optimization.unshiftedBinaryDecodeReal_nonneg`, `PaperLib.Optimization.unshiftedBinaryDecodeReal_le_two_pow_sub_one`, `PaperLib.Optimization.shiftedBinaryDecodeReal`, `PaperLib.Optimization.shiftedBinaryDecodeReal_zero`, `PaperLib.Optimization.shiftedBinaryEncode`, `PaperLib.Optimization.isBinaryVec_shiftedBinaryEncode`.
- **Bijection, uniqueness, and bundled equivalence**: `PaperLib.Optimization.shiftedBinaryDecodeReal_encode_of_lt`, `PaperLib.Optimization.shiftedBinaryDecodeReal_encode`, `PaperLib.Optimization.exists_int_eq_shiftedBinaryDecodeReal`, `PaperLib.Optimization.shiftedBinaryEncode_decode`, `PaperLib.Optimization.shiftedBinaryDecodeReal_injective_of_isBinaryVec`, `PaperLib.Optimization.existsUnique_int_mem_Icc_of_isBinaryVec_decode_le`, `PaperLib.Optimization.shiftedBinaryEquivIcc`, `PaperLib.Optimization.shiftedBinaryEquivIcc_coe_apply`, `PaperLib.Optimization.shiftedBinaryEquivIcc_symm_apply`.
- **Power-of-two exactness and sharpness witnesses**: `PaperLib.Optimization.forall_isBinaryVec_shiftedBinaryDecodeReal_le_iff`, `PaperLib.Optimization.exists_isBinaryVec_shiftedBinaryDecodeReal_gt_two`, `PaperLib.Optimization.not_exists_isBinaryVec_unshifted_mem_four_five`.

**Sources**: [Achterberg, Bixby, Gu et al. 2019](https://doi.org/10.1287/ijoc.2018.0857), *Presolve Reductions in Mixed Integer Programming*; [Savelsbergh 1994](https://doi.org/10.1287/ijoc.6.4.445), *Preprocessing and Probing Techniques for Mixed Integer Programming Problems*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Primal Gap and Primal Integral Metrics for Optimization Heuristics

`PaperLib.Optimization.IntegerProgramming.PrimalIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/PrimalIntegral.lean) · 22 public theorems · 5 definitions · 386 lines

Flags: 1 formalization caveat

This module formalizes Berthold's primal gap $\gamma$, primal gap function $p(t)$, and primal integral $P(T)$ for evaluating anytime optimization heuristics and integer programming solvers. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Optimization.IntegerProgramming.primalGap`: normalized relative distance $\gamma(u, v) \in [0, 1]$ between a reference/optimal objective value `u` and an incumbent objective value `v`.
- `Optimization.IntegerProgramming.primalGapFun`: time-indexed primal gap trajectory $p(t) \in [0, 1]$ taking value `1` before a feasible solution is found and `primalGap optVal v` once incumbent value `v` is available.
- `Optimization.IntegerProgramming.primalIntegral`: the Lebesgue interval integral $P(T) = \int_0^T p(t)\,dt$.
- `Optimization.IntegerProgramming.primalIntegralSum`: finite Riemann-step sum $\sum_{i=1}^{I} p(t_{i-1}) (t_i - t_{i-1})$ for piecewise-constant trajectories.
- `Optimization.IntegerProgramming.benchmarkPrimalIntegral`: average primal integral across a finite benchmark suite of instances.

**Main results**

- `Optimization.IntegerProgramming.primalGap_self`, `Optimization.IntegerProgramming.primalGap_comm`, `Optimization.IntegerProgramming.primalGap_nonneg`, `Optimization.IntegerProgramming.primalGap_le_one`, `Optimization.IntegerProgramming.primalGap_eq_zero_iff`, `Optimization.IntegerProgramming.primalGap_mono_of_le`: symmetry, $[0, 1]$ bounds, zero characterization, and monotonicity above the optimum.
- `Optimization.IntegerProgramming.primalGapFun_nonneg`, `Optimization.IntegerProgramming.primalGapFun_le_one`, `Optimization.IntegerProgramming.primalGapFun_antitone_of_improving`: $[0, 1]$ bounds and antitonicity of the primal gap trajectory for improving incumbents.
- `Optimization.IntegerProgramming.primalIntegral_eq_sum`, `Optimization.IntegerProgramming.primalIntegral_nonneg_and_le`: exact step-sum evaluation for piecewise-constant trajectories and $0 \le P(T) \le T$ bound.
- `Optimization.IntegerProgramming.benchmarkPrimalIntegral_mono`: monotonicity of the benchmark primal integral under pointwise trajectory dominance.

**Literature-linked results**

- *theorem, exact match* — Proves [0, 1] bounds, symmetry, and zero-gap optimality for primalGap together with monotonicity and the exact piecewise-constant step-sum formula for primalIntegral. (22 declarations; Berthold 2013)

**Sources**: [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Berthold 2013](https://doi.org/10.1016/j.orl.2013.08.007), *Measuring the impact of primal heuristics*


### Progressive Hedging Decomposition and Scenario Bundle Splitting

`PaperLib.Optimization.IntegerProgramming.ProgressiveHedging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/ProgressiveHedging.lean) · 76 public theorems · 22 definitions · 813 lines

Flags: 1 formalization caveat

Reusable optimization infrastructure over `ℝ` under standard Lean axioms for scenario-based and bundle-based Progressive Hedging (Rockafellar and Wets, 1991; Crainic, Hewitt, and Rei, 2014; Gade et al., 2016) on two-stage stochastic mixed-binary programs:

1. **Scenario probability weights, bundle partitions, and weighted averages**: `IsProbWeight`, `bundleWeight`, `IsBundlePartition`, `scenarioAvg`, normalization and zero-guarded conditional-expectation identities (`sum_bundleWeight_eq_one`, `sum_div_bundleWeight_eq_one`, `sum_bundleWeight_mul_cond_eq`), and linearity of `scenarioAvg`.
2. **Two-stage extensive form, bundle splitting, and relaxation bounds**: `extensiveObj` (via `PaperLib.Optimization.weightedRecourse`), `bundleObj`, `bundleRelaxObj`, `singleScenarioObj`, `IsNonAnticipative`, feasibility splitting (`extensiveFeasible_iff_bundleSplit`), objective reconstruction (`sum_bundleWeight_mul_bundleObj_eq_extensiveObj`), and the relaxation hierarchy `singleScenarioRelaxation ≤ bundleRelaxation ≤ extensive`.
3. **Progressive Hedging penalties, dual invariant, and consensus exactness**: `phQuadPenalty`, `phLinearPenalty`, `phQuadShift`, `phAvg`, and `phPriceUpdate` on any finite coordinate subset `S : Finset ι`; exact binary linearization (`phQuadPenalty_eq_phLinearPenalty_add`, `isMinOn_phQuad_iff_phLinear`) with a strict `Fin 1` fractional counterexample for `ρ > 0`; multi-step dual zero-sum invariance (`phPriceUpdate_weighted_sum_eq_zero`, `phPriceUpdate_iterate_weighted_sum_eq_zero`); Lagrangian dual lower bounds (`ph_dual_lower_bound`); consensus exactness (`ph_consensus_feasible_and_exact`); and $\varepsilon$-optimality gap certificates via `Optimization.relativeOptimalityGap`.
4. **Nontrivial `Fin 2` Progressive Hedging witness**: `exists_nontrivial_ph_fin2_witness`.

**Main declarations**

- **Weights, bundles & averages**: `IsProbWeight`, `bundleWeight`, `IsBundlePartition`, `scenarioAvg`, `bundleWeight_nonneg`, `sum_bundleWeight_eq_one`, `sum_div_bundleWeight_eq_one`, `sum_bundleWeight_mul_cond_eq`, `scenarioAvg_const`, `scenarioAvg_add`, `scenarioAvg_smul`.
- **Extensive form & splitting**: `extensiveObj`, `bundleObj`, `bundleRelaxObj`, `singleScenarioObj`, `IsNonAnticipative`, `ExtensiveFeasible`, `BundleFeasible`, `SingleScenarioFeasible`, `extensiveFeasible_iff_bundleSplit`, `sum_bundleWeight_mul_bundleObj_eq_extensiveObj`, `bundleRelaxation_le_extensive`, `sInf_bundleRelaxation_le_extensive`, `singleScenarioRelaxation_le_bundleRelaxation`, `sInf_singleScenarioRelaxation_le_bundleRelaxation`.
- **PH penalties, updates & duality**: `phQuadPenalty`, `phLinearPenalty`, `phQuadShift`, `phAvg`, `phPriceUpdate`, `phQuadPenalty_eq_phLinearPenalty_add`, `isMinOn_phQuad_iff_phLinear`, `exists_nonbinary_phQuad_not_isMinOn_phLinear`, `phPriceUpdate_weighted_sum_eq_zero`, `phPriceUpdate_iterate_weighted_sum_eq_zero`, `phPriceUpdate_natIterate_weighted_sum_eq_zero`, `ph_dual_lower_bound`, `ph_consensus_feasible_and_exact`, `ph_dual_relativeOptimalityGap`.
- **Witness**: `exists_nontrivial_ph_fin2_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves the single-scenario &lt;= bundle &lt;= extensive relaxation hierarchy, exact binary linearization of quadratic PH penalties, zero-expectation dual invariants, and Gade et al. lower bounds. (76 declarations; Rockafellar & Wets 1991; Gade, Hackebeil, Ryan et al. 2016; Watson & Woodruff 2010; Birge & Louveaux 2011)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Rockafellar & Wets 1991](https://doi.org/10.1287/moor.16.1.119), *Scenarios and Policy Aggregation in Optimization Under Uncertainty*; [Watson & Woodruff 2010](https://doi.org/10.1007/s10287-010-0125-4), *Progressive hedging innovations for a class of stochastic mixed-integer resource allocation problems*; [Gade, Hackebeil, Ryan et al. 2016](https://doi.org/10.1007/s10107-016-1000-z), *Obtaining lower bounds from the progressive hedging algorithm for stochastic mixed-integer programs*


### Quadratic Unconstrained Binary Optimization and Ising Spin Models

`PaperLib.Optimization.IntegerProgramming.QUBO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/QUBO.lean) · 71 public theorems · 21 definitions · 1,180 lines

This module develops the algebraic, combinatorial, and spectral theory of quadratic unconstrained binary optimization (QUBO) problems, classical Ising spin-glass objectives, exact quadratic penalty reductions for assignment (permutation-matrix) constraints, and the diagonal quantum Hamiltonian ground-state principle under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.boolBit`, `PaperLib.Optimization.boolSpin`: embedding of Boolean variables `Bool` into `{0, 1}` and Ising spins `{-1, 1}` in a ring `R`.
- `PaperLib.Optimization.QUBO`, `PaperLib.Optimization.QUBO.eval`: quadratic unconstrained binary objective `∑ i j, Q i j * z_i * z_j + ∑ i, c_i * z_i + c₀` over a finite index type `ι`.
- `PaperLib.Optimization.QUBO.extractDiag`, `PaperLib.Optimization.QUBO.absorbLinear`, `PaperLib.Optimization.QUBO.symmetrize`, `PaperLib.Optimization.QUBO.couplingGraph`: zero-diagonal and symmetric normal forms preserving `eval`, and the undirected quadratic interaction graph.
- `PaperLib.Optimization.IsingForm`, `PaperLib.Optimization.IsingForm.eval`, `PaperLib.Optimization.QUBO.toIsing`, `PaperLib.Optimization.IsingForm.toQUBO`: classical Ising spin model `∑ i j, J i j * σ_i * σ_j + ∑ i, h_i * σ_i + E₀` and exact objective-preserving translations between QUBO and Ising representations under `σ = 2 z - 1`.
- `PaperLib.Optimization.permOneHot`, `PaperLib.Optimization.IsAssignmentMatrix`, `PaperLib.Optimization.assignmentPenalty`, `PaperLib.Optimization.assignmentPenaltyQUBO`: one-hot permutation matrices, exact two-way assignment constraints, and the associated quadratic penalty function and QUBO representation.
- `PaperLib.Optimization.diagHamiltonian`, `PaperLib.Optimization.QUBO.hamiltonian`, `PaperLib.Optimization.IsingForm.hamiltonian`: diagonal Hermitian optimization Hamiltonians on `EuclideanSpace ℂ X`.

**Main results**

- `PaperLib.Optimization.QUBO.eval_toIsing`, `PaperLib.Optimization.IsingForm.eval_toQUBO`, `PaperLib.Optimization.QUBO.couplingGraph_toIsing`: pointwise objective equality and interaction-graph preservation under the QUBO–Ising correspondence.
- `PaperLib.Optimization.penalty_minimizer_feasible`, `PaperLib.Optimization.penalty_minimizer_optimal`: exact penalty theorem guaranteeing that global minimizers of `f + λ g` coincide with constrained minimizers of `f` on `{x | g x = 0}` above the sharp gap threshold `(f x₀ - m) < λ * δ`.
- `PaperLib.Optimization.isAssignmentMatrix_iff_existsUnique_perm`, `PaperLib.Optimization.assignmentPenalty_eq_zero_iff`, `PaperLib.Optimization.two_le_assignmentPenalty_of_not`, `PaperLib.Optimization.eval_assignmentPenaltyQUBO`: bijection between binary assignment matrices and permutations, sharp minimum infeasible penalty gap `2`, and exact QUBO realization.
- `PaperLib.Optimization.minEigenval_diagHamiltonian`, `PaperLib.Optimization.rayleighQuot_diagHamiltonian_eq_minEigenval_iff`, `PaperLib.Optimization.minEigenval_ising_eq_inf_qubo`: ground energy and ground-state support characterization of diagonal optimization and Ising Hamiltonians.

**Sources**: [Kochenberger, Hao, Glover et al. 2014](https://doi.org/10.1007/s10878-014-9734-0), *The unconstrained binary quadratic programming problem: a survey*; [Lucas 2014](https://doi.org/10.3389/fphy.2014.00005), *Ising formulations of many NP problems*; [Boros & Hammer 2002](https://doi.org/10.1016/s0166-218x(01)00341-9), *Pseudo-Boolean optimization*


### Homogeneous Quadratic-Free Sets, Non-Expansive Sphere Maps, and Exposing Sequences

`PaperLib.Optimization.IntegerProgramming.QuadraticFree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/QuadraticFree/Basic.lean) · 120 public theorems · 13 definitions · 1,456 lines

Foundational theory of homogeneous reverse-norm quadratic-free convex sets, sphere-nonexpansive maps, their associated intersection cones, and exposing sequences on real inner product spaces and their `ℓ₂`-products `WithLp 2 (E × F)`:

1. **Homogeneous reverse-norm cone (`quadCone`)**: `Q_h = {z ∈ E ×_2 F | ‖z.fst‖ ≤ ‖z.snd‖}`, its squared-norm characterization, closedness, conic and symmetry invariance, and topological interior `{z | ‖z.fst‖ < ‖z.snd‖}` when `E` is nontrivial.
2. **Quadratic-free closed convex sets (`IsQuadFree`, `IsMaximalQuadFree`, `IsFullDim`)**: equivalence with `Optimization.LatticeFree.IsLatticeFreeOn` and (in finite dimension) `Optimization.LatticeFree.IsMaximalLatticeFreeConvex`, affine-span characterization of full-dimensionality, and the reverse-norm characterization `∀ z ∈ K, ‖z.snd‖ ≤ ‖z.fst‖` of full-dimensional `Q_h`-free sets.
3. **Non-expansive sphere maps (`IsSphereNonexpansive`)**: Lipschitz-`1` equivalence, continuity, inner-product characterization `⟪β₁, β₂⟫ ≤ ⟪Γ β₁, Γ β₂⟫`, and conic norm contraction `‖∑ i, w i • β i‖ ≤ ‖∑ i, w i • Γ (β i)‖` for nonnegative weights.
4. **Sphere-map cones (`gammaConeSlice`, `gammaCone`)**: closedness, convexity, conic structure, `Q_h`-freeness whenever `∀ β, ‖Γ β‖ ≤ 1` and `F` is nontrivial, and the Hahn–Banach characterization `IsFullDim (gammaCone (Subtype.val ∘ Γ)) ↔ 0 ∉ convexHull ℝ (range Γ)` for non-expansive sphere maps in finite dimension.
5. **Exposing sequences (`IsExposingSeq`)**: monotonicity, closure and convex-hull invariance, constant boundary exposing sequences on half-spaces, Hahn–Banach validity transfer to convex supersets, and sufficient condition for maximality of `gammaCone Γ`.
6. **Non-vacuity and sharpness witnesses**: the orthogonal-pair map on `EuclideanSpace ℝ (Fin 2)` × `EuclideanSpace ℝ (Fin 1)` (satisfying `IsSphereNonexpansive`, `0 ∉ convexHull`, `IsFullDim`, `IsQuadFree`, `IsExposingSeq`, and `IsMaximalQuadFree`), paired with antipodal and non-contractive sharpness witnesses.

**Main declarations**

- `PaperLib.Optimization.QuadraticFree.quadCone`, `PaperLib.Optimization.QuadraticFree.interior_quadCone`
- `PaperLib.Optimization.QuadraticFree.IsQuadFree`, `PaperLib.Optimization.QuadraticFree.IsMaximalQuadFree`, `PaperLib.Optimization.QuadraticFree.IsFullDim`, `PaperLib.Optimization.QuadraticFree.isMaximalQuadFree_iff_isMaximalLatticeFreeConvex`, `PaperLib.Optimization.QuadraticFree.isFullDim_iff_affineSpan_eq_top`, `PaperLib.Optimization.QuadraticFree.isQuadFree_quadCone_iff_forall_norm_snd_le`
- `PaperLib.Optimization.QuadraticFree.IsSphereNonexpansive`, `PaperLib.Optimization.QuadraticFree.isSphereNonexpansive_iff_inner_le`, `PaperLib.Optimization.QuadraticFree.continuous_of_isSphereNonexpansive`
- `PaperLib.Optimization.QuadraticFree.gammaNormal`, `PaperLib.Optimization.QuadraticFree.gammaConeSlice`, `PaperLib.Optimization.QuadraticFree.gammaCone`, `PaperLib.Optimization.QuadraticFree.isQuadFree_gammaCone_of_norm_le_one`, `PaperLib.Optimization.QuadraticFree.isFullDim_gammaCone_iff_zero_notMem_convexHull`
- `PaperLib.Optimization.QuadraticFree.IsExposingSeq`, `PaperLib.Optimization.QuadraticFree.inner_le_of_isExposingSeq_of_notMem_interior`, `PaperLib.Optimization.QuadraticFree.isMaximalQuadFree_gammaCone_of_forall_isExposingSeq`
- `PaperLib.Optimization.QuadraticFree.orthogonalPairGamma`, `PaperLib.Optimization.QuadraticFree.isMaximalQuadFree_gammaCone_orthogonalPairGamma`

**Sources**: [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1287/moor.1100.0461), *Maximal Lattice-Free Convex Sets in Linear Subspaces*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*


### Characterization of Full-Dimensional Maximal Homogeneous Quadratic-Free Sets

`PaperLib.Optimization.IntegerProgramming.QuadraticFree.HomogeneousCharacterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/QuadraticFree/HomogeneousCharacterization.lean) · 10 public theorems · 2 definitions · 1,476 lines

Finite-dimensional characterization of full-dimensional maximal `quadCone E F`-free closed convex sets via non-expansive sphere maps (Muñoz, Paat, and Serrano 2025, Theorems 1.1 and 1.2), together with bounded-multiplier conic representation on compact subsets of the unit sphere:

1. **Cone structure and representation (`exists_isSphereNonexpansive_eq_gammaCone`)**: every full-dimensional maximal `quadCone E F`-free closed convex set `K` in `WithLp 2 (E × F)` (for finite-dimensional real inner product spaces with `Nontrivial F`) is a closed convex cone equal to `gammaCone (fun β ↦ (Γ β : E))` for a sphere-nonexpansive map `Γ : Metric.sphere (0 : F) 1 → Metric.sphere (0 : E) 1` satisfying `(0 : E) ∉ convexHull ℝ (Set.range (fun β ↦ (Γ β : E)))`.
2. **Exact characterization (`isMaximalQuadFree_gammaCone_iff`)**: for any sphere map `Γ : Metric.sphere (0 : F) 1 → Metric.sphere (0 : E) 1` on finite-dimensional real inner product spaces with `Nontrivial F`, `gammaCone (fun β ↦ (Γ β : E))` is a full-dimensional maximal `quadCone E F`-free set if and only if `IsSphereNonexpansive Γ` and `(0 : E) ∉ convexHull ℝ (Set.range (fun β ↦ (Γ β : E)))`. The sufficiency direction constructs explicit exposing sequences in `quadCone E F` for every exposed ray of the polar cone.
3. **Uniformly bounded conic representation** (`exists_finrank_conic_rep_of_isClosed_gammaConeSlice`): when `Γ : Metric.sphere (0 : F) 1 → E` is continuous and `gammaCone Γ` is full-dimensional, any valid linear inequality `⟪w, z⟫_ℝ ≤ 0` on `gammaConeSlice Γ J` (for closed `J ⊆ sphere 0 1`) is represented by at most `Module.finrank ℝ (WithLp 2 (E × F))` normals `gammaNormal Γ β_i` with `β_i ∈ J` and nonnegative weights bounded uniformly by `τ * ‖w‖`.
4. **Non-vacuity and sharpness witnesses**: confirmation of the maximal `orthogonalPairGamma` witness via `isMaximalQuadFree_gammaCone_iff`, failure of the representation when `F` is trivial (`EuclideanSpace ℝ (Fin 0)`), and failure of conic representation without continuity of `Γ` on `EuclideanSpace ℝ (Fin 2) × EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `PaperLib.Optimization.QuadraticFree.isCone_of_isMaximalQuadFree_quadCone`
- `PaperLib.Optimization.QuadraticFree.exists_finrank_conic_rep_of_isClosed_gammaConeSlice`
- `PaperLib.Optimization.QuadraticFree.exists_isExposingSeq_quadCone_of_isExposedRay_gammaNormal`
- `PaperLib.Optimization.QuadraticFree.exists_isSphereNonexpansive_eq_gammaCone`
- `PaperLib.Optimization.QuadraticFree.isMaximalQuadFree_gammaCone_of_isSphereNonexpansive`
- `PaperLib.Optimization.QuadraticFree.isSphereNonexpansive_of_isMaximalQuadFree_gammaCone`
- `PaperLib.Optimization.QuadraticFree.isMaximalQuadFree_gammaCone_iff`

**Sources**: [Basu, Conforti, Cornuéjols & Zambelli 2010](https://doi.org/10.1287/moor.1100.0461), *Maximal Lattice-Free Convex Sets in Linear Subspaces*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Quantile Cuts and Iterated Quantile Closures for Finite-Support Chance Constraints

`PaperLib.Optimization.IntegerProgramming.QuantileClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/QuantileClosure.lean) · 63 public theorems · 10 definitions · 985 lines

This module develops quantile cuts, minimal partial scenario covers, conjunctive convex-hull representations, and Hausdorff convergence of iterated quantile closures for finite-support chance-constrained sets over `ℝ`, following Xie and Ahmed, *Mathematical Programming* 172(1): 621–646 (2018):

1. **Feasible scenario subsets and minimal partial covers**: `Optimization.feasibleScenarioSubsets`, `Optimization.IsScenarioPartialCover`, `Optimization.IsMinimalScenarioPartialCover`, and `Optimization.minimalScenarioPartialCovers`, proving `|S''| ≥ p + 1` (`Optimization.isScenarioPartialCover_iff_card`) and `|S''| = p + 1` (`Optimization.minimalScenarioPartialCovers_eq_card`).
2. **SAA feasible region and conjunctive normal form**: `Optimization.saaFeasibleRegion`, violated-scenario cardinality characterization (`Optimization.mem_saaFeasibleRegion_iff_ncard_compl_le`), compactness, and conjunctive normal form (`Optimization.saaFeasibleRegion_eq_iInter_minimalScenarioPartialCovers`).
3. **Scenario optimal values, quantiles, quantile cuts, and iterated closures**: `Optimization.scenarioOptVal` and `Optimization.scenarioQuantile` in `EReal`, finite minimax duality (`Optimization.scenarioQuantile_eq_iSup_minimalScenarioPartialCovers`), `Optimization.quantileCutSet`, `Optimization.quantileClosureStep`, and `Optimization.iteratedQuantileClosure`.
4. **Conjunctive convex-hull representation**: exact duality between quantile cuts and convex hulls over minimal partial covers (`Optimization.quantileClosureStep_eq_iInter_convexHull`, `Optimization.iteratedQuantileClosure_succ_eq_iInter_convexHull`), compactness, convexity, and antitonicity.
5. **Exact limit and Hausdorff convergence**: fixed-point inclusion, extreme-point feasibility, exact limit (`Optimization.iInter_iteratedQuantileClosure_eq_convexHull`), Hausdorff convergence (`Optimization.tendsto_hausdorffDist_iteratedQuantileClosure`), and two-dimensional positive and sharpness witnesses on `Fin 2 → ℝ`.

**Main declarations**

- `Optimization.feasibleScenarioSubsets`, `Optimization.IsScenarioPartialCover`, `Optimization.isScenarioPartialCover_iff_card`, `Optimization.IsMinimalScenarioPartialCover`, `Optimization.minimalScenarioPartialCovers`, `Optimization.minimalScenarioPartialCovers_eq_card`.
- `Optimization.saaFeasibleRegion`, `Optimization.mem_saaFeasibleRegion_iff_ncard_compl_le`, `Optimization.isCompact_saaFeasibleRegion`, `Optimization.saaFeasibleRegion_eq_iInter_minimalScenarioPartialCovers`.
- `Optimization.scenarioOptVal`, `Optimization.exists_mem_eq_scenarioOptVal`, `Optimization.scenarioOptVal_eq_coe_sInf`, `Optimization.scenarioQuantile`, `Optimization.scenarioQuantile_eq_iSup_minimalScenarioPartialCovers`, `Optimization.quantileCutSet`, `Optimization.quantileClosureStep`, `Optimization.iteratedQuantileClosure`.
- `Optimization.quantileClosureStep_eq_iInter_convexHull`, `Optimization.iteratedQuantileClosure_succ_eq_iInter_convexHull`, `Optimization.isCompact_iteratedQuantileClosure`, `Optimization.convex_iteratedQuantileClosure_succ`, `Optimization.iteratedQuantileClosure_antitone_succ`, `Optimization.antitone_iteratedQuantileClosure`, `Optimization.convexHull_saaFeasibleRegion_subset_iteratedQuantileClosure`.
- `Optimization.iInter_iteratedQuantileClosure_subset_convexHull`, `Optimization.extremePoints_iInter_iteratedQuantileClosure_subset`, `Optimization.iInter_iteratedQuantileClosure_eq_convexHull`, `Optimization.tendsto_hausdorffDist_iteratedQuantileClosure`, `Optimization.exists_fin2_nonconvex_saa_quantileClosure_convergence`, `Optimization.exists_fin2_nonconvex_compact_iInter_ne_convexHull`.

**Literature-linked results**

- *theorem, exact match* — Proves minimal partial-cover conjunctive representations, equivalence between single-step quantile closures and intersections of convexified partial covers, and Hausdorff convergence of iterated quantile closures. (63 declarations; Xie & Ahmed 2017; Luedtke, Ahmed & Nemhauser 2008)

**Sources**: [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Xie & Ahmed 2017](https://doi.org/10.1007/s10107-017-1190-z), *On quantile cuts and their closure for chance constrained optimization problems*; [Luedtke, Ahmed & Nemhauser 2008](https://doi.org/10.1007/s10107-008-0247-4), *An integer programming approach for linear programs with probabilistic constraints*


### Real Affine Minkowski–Weyl Decomposition, Finite Unions of Polyhedra, and Dini Exchange

`PaperLib.Optimization.IntegerProgramming.RealPolyhedra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/RealPolyhedra.lean) · 23 public theorems · 1 definitions · 918 lines

This module develops the real (non-rational) affine Minkowski–Weyl decomposition for arbitrary real half-space polyhedra (allowing nontrivial lineality spaces), finite unions of real polyhedra (`Optimization.IsFiniteUnionPolyhedra`), universal finite linear attainment, extended-real lower semicontinuity for parametric real polyhedra and polyhedral unions, and the compact Dini minimax exchange theorem for monotone lower semicontinuous families valued in `EReal`.

**Main declarations**

- **Real affine Minkowski–Weyl decomposition**: `Optimization.exists_finset_conv_add_cone_of_halfspacePolyhedron`, `Optimization.exists_finset_conv_add_recession_of_halfspacePolyhedron`, `Optimization.exists_halfspacePolyhedron_of_conv_add_cone`, `Optimization.exists_halfspacePolyhedron_image_linearMap`, `Optimization.exists_finset_isLeast_dotProduct_of_halfspacePolyhedron`, `Optimization.exists_finset_sInf_eq_inf'_of_halfspacePolyhedron`.
- **Extended-real lower semicontinuity and compact Dini exchange**: `Optimization.lowerSemicontinuous_sInf_dotProduct_halfspacePolyhedron_ereal`, `Optimization.sInf_iSup_eq_iSup_sInf_of_isCompact_of_lsc`.
- **Finite unions of real polyhedra**: `Optimization.IsFiniteUnionPolyhedra`, `Optimization.isFiniteUnionPolyhedra_def`, `Optimization.isFiniteUnionPolyhedra_iff`, `Optimization.isFiniteUnionPolyhedra_empty`, `Optimization.isFiniteUnionPolyhedra_halfspacePolyhedron`, `Optimization.isFiniteUnionPolyhedra_of_finite`, `Optimization.IsFiniteUnionPolyhedra.union`, `Optimization.IsFiniteUnionPolyhedra.isClosed`, `Optimization.IsFiniteUnionPolyhedra.exists_finset_isLeast_dotProduct`, `Optimization.IsFiniteUnionPolyhedra.exists_finset_sInf_eq_inf'`, `Optimization.IsFiniteUnionPolyhedra.inter_halfspacePolyhedron`, `Optimization.IsFiniteUnionPolyhedra.prod_sum`, `Optimization.IsFiniteUnionPolyhedra.image_linearMap`, `Optimization.isFiniteUnionPolyhedra_mixedBinary`, `Optimization.lowerSemicontinuous_sInf_dotProduct_isFiniteUnionPolyhedra_inter_ereal`.

**Literature-linked results**

- *theorem, close match* — Proves the real affine Minkowski-Weyl decomposition with nontrivial lineality spaces, universal finite linear attainment, parametric lower semicontinuity, and compact Dini minimax exchange. (23 declarations; Rockafellar 1970; Rockafellar & Wets 1998; Ziegler 1995; Balas 1998)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Balas 1998](https://doi.org/10.1016/s0166-218x(98)00136-x), *Disjunctive programming: Properties of the convex hull of feasible points*; [Conforti & Wolsey 2007](https://doi.org/10.1007/s10107-007-0101-0), *Compact formulations as a union of polyhedra*


### Disjunctive Big-$M$ Formulations for Two-Dimensional Axis-Aligned Rectangle Packing

`PaperLib.Optimization.IntegerProgramming.RectanglePacking.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/RectanglePacking/Basic.lean) · 51 public theorems · 4 definitions · 814 lines

Algebraic and geometric theory of non-overlapping two-dimensional axis-aligned half-open rectangle packing in mixed-integer linear programming (MILP), modeling items of dimensions `(s i, l i)` placed at lower-left coordinates `(u i, v i)` inside a bounded container `[0, T) × [0, L)` via four-way disjunctive Big-$M$ linearizations over binary indicator matrices `σ, ψ : ι → ι → ℝ`, together with sharpness counterexamples for weakened container bounds and specialization to discrete unit-height parallel strips.

**Main declarations**

- **Axis-aligned half-open rectangles and container inscription**: `PaperLib.Optimization.axisRect`, `PaperLib.Optimization.mem_axisRect_iff`, `PaperLib.Optimization.axisRect_nonempty_iff`, `PaperLib.Optimization.axisRect_eq_empty_of_nonpos_left`, `PaperLib.Optimization.axisRect_eq_empty_of_nonpos_right`, `PaperLib.Optimization.axisRect_eq_empty_iff`, `PaperLib.Optimization.disjoint_Ico_of_sep`, `PaperLib.Optimization.disjoint_Ico_iff`, `PaperLib.Optimization.disjoint_axisRect_iff_disjoint_Ico`, `PaperLib.Optimization.disjoint_axisRect_of_sep`, `PaperLib.Optimization.disjoint_axisRect_iff`, `PaperLib.Optimization.FitsInBox2D`, `PaperLib.Optimization.fitsInBox2D_iff`, `PaperLib.Optimization.FitsInBox2D.axisRect_subset`, `PaperLib.Optimization.fitsInBox2D_of_axisRect_subset`, `PaperLib.Optimization.fitsInBox2D_iff_axisRect_subset`.
- **Four-way disjunctive Big-$M$ rectangle packing system**: `PaperLib.Optimization.IsRectPackingBigM`, `PaperLib.Optimization.isRectPackingBigM_iff`, `PaperLib.Optimization.IsRectPackingBigM.time_le_of_sigma_eq_one`, `PaperLib.Optimization.IsRectPackingBigM.pos_le_of_psi_eq_one`, `PaperLib.Optimization.IsRectPackingBigM.sigma_eq_zero_of_lt`, `PaperLib.Optimization.IsRectPackingBigM.psi_eq_zero_of_lt`, `PaperLib.Optimization.IsRectPackingBigM.not_sigma_both_eq_one`, `PaperLib.Optimization.IsRectPackingBigM.not_psi_both_eq_one`, `PaperLib.Optimization.IsRectPackingBigM.active_branch_of_ne`, `PaperLib.Optimization.isRectPackingBigM_swap_iff`, `PaperLib.Optimization.isRectPackingBigM_add_const_iff`, `PaperLib.Optimization.IsRectPackingBigM.mono_box`, `PaperLib.Optimization.isRectPackingBigM_comp_equiv_iff`, `PaperLib.Optimization.not_exists_diagonal_rect_indicators`.
- **Unconditional geometric soundness and exact completeness**: `PaperLib.Optimization.IsRectPackingBigM.sep_of_ne`, `PaperLib.Optimization.IsRectPackingBigM.disjoint_axisRect`, `PaperLib.Optimization.IsRectPackingBigM.pairwise_disjoint_axisRect`, `PaperLib.Optimization.exists_isRectPackingBigM_of_sep`, `PaperLib.Optimization.exists_isRectPackingBigM_iff_sep`, `PaperLib.Optimization.exists_isRectPackingBigM_iff_disjoint`.
- **Boundary-overflow and unbounded-top sharpness**: `PaperLib.Optimization.exists_rectPackingBigM_mem_Icc_overflow`, `PaperLib.Optimization.exists_disjoint_mem_Icc_not_rectPackingBigM`.
- **Unit-height discrete strip specialization**: `PaperLib.Optimization.IsUnitStripPackingBigM`, `PaperLib.Optimization.isUnitStripPackingBigM_iff`, `PaperLib.Optimization.isUnitStripPackingBigM_iff_isRectPackingBigM`, `PaperLib.Optimization.isUnitStripPackingBigM_iff_shifted_isRectPackingBigM`, `PaperLib.Optimization.isUnitStripPackingBigM_comp_equiv_iff`, `PaperLib.Optimization.unitStrip_space_inactive_of_mem_Icc`, `PaperLib.Optimization.IsUnitStripPackingBigM.time_sep_of_eq_strip`, `PaperLib.Optimization.IsUnitStripPackingBigM.disjoint_Ico_of_eq_strip`, `PaperLib.Optimization.exists_isUnitStripPackingBigM_iff_same_strip_sep`.

**Sources**: [Balas 2018](https://doi.org/10.1007/978-3-030-00148-3), *Disjunctive Programming*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Glover 1975](https://doi.org/10.1287/mnsc.22.4.455), *Improved Linear Integer Programming Formulations of Nonlinear Integer Problems*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*


### Glover–McCormick Linearization of Continuous-Binary Products

`PaperLib.Optimization.IntegerProgramming.RectanglePacking.BilinearProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/RectanglePacking/BilinearProduct.lean) · 49 public theorems · 4 definitions · 716 lines

Reusable mixed-integer linear programming infrastructure for linearizing bilinear products `g = s * w` between a bounded continuous scalar `s ∈ [L, U]` (and its nonnegative Glover specialization `s ∈ [0, M]`) and a binary indicator `w ∈ {0, 1}`, characterizing the continuous relaxation convex hull in `ℝ × ℝ × ℝ`, quantifying fractional LP-relaxation gaps and big-M bound inflation, and aggregating linearized mode products across finite `SOS1` binary-simplex constraints `∑ q ∈ Q, w q = 1`.

**Main declarations**

- **Two-sided McCormick and nonnegative Glover predicates**: `PaperLib.Optimization.IsMcCormickBinProduct`, `PaperLib.Optimization.IsNonnegBinProduct`, `PaperLib.Optimization.isNonnegBinProduct_iff_isMcCormickBinProduct`.
- **Binary exactness, implicit box bounds, uniqueness, and monotonicity**: `PaperLib.Optimization.IsMcCormickBinProduct.eq_mul_of_isBinary`, `PaperLib.Optimization.IsMcCormickBinProduct.mem_Icc_of_isBinary`, `PaperLib.Optimization.isMcCormickBinProduct_mul_iff`, `PaperLib.Optimization.isMcCormickBinProduct_iff_of_isBinary`, `PaperLib.Optimization.existsUnique_isMcCormickBinProduct`, `PaperLib.Optimization.IsNonnegBinProduct.nonneg_left`, `PaperLib.Optimization.IsNonnegBinProduct.eq_self_of_eq_one`, `PaperLib.Optimization.IsNonnegBinProduct.eq_zero_of_eq_zero`, `PaperLib.Optimization.IsNonnegBinProduct.eq_mul_of_isBinary`, `PaperLib.Optimization.IsNonnegBinProduct.mem_Icc_of_isBinary`, `PaperLib.Optimization.isNonnegBinProduct_mul_iff`, `PaperLib.Optimization.isNonnegBinProduct_iff_of_isBinary`, `PaperLib.Optimization.IsNonnegBinProduct.eq_of_isBinary`, `PaperLib.Optimization.existsUnique_isNonnegBinProduct`, `PaperLib.Optimization.IsNonnegBinProduct.mono_M`, `PaperLib.Optimization.IsNonnegBinProduct.mono_M_of_isBinary`.
- **Exact convex-hull characterization in `ℝ × ℝ × ℝ`**: `PaperLib.Optimization.binProductGraph`, `PaperLib.Optimization.mcCormickBinProductSet`, `PaperLib.Optimization.convex_mcCormickBinProductSet`, `PaperLib.Optimization.convexHull_binProductGraph_eq`, `PaperLib.Optimization.mem_convexHull_binProductGraph_iff`, `PaperLib.Optimization.mem_convexHull_nonnegBinProductGraph_iff`, `PaperLib.Optimization.convexHull_binProductGraph_eq_vertices`.
- **Fractional LP-relaxation gap and strict big-M enlargement**: `PaperLib.Optimization.isNonnegBinProduct_midpoint_and_ne_mul`, `PaperLib.Optimization.exists_fractional_isNonnegBinProduct_ne_mul`, `PaperLib.Optimization.isNonnegBinProduct_and_not_isNonnegBinProduct_of_lt`, `PaperLib.Optimization.exists_fractional_isNonnegBinProduct_gap`, `PaperLib.Optimization.isNonnegBinProduct_and_not_isNonnegBinProduct_mem_Icc_of_lt`, `PaperLib.Optimization.exists_fractional_isNonnegBinProduct_gap_mem_Icc`.
- **Finite `SOS1` binary-simplex selection and product-sum aggregation**: `PaperLib.Optimization.existsUnique_mem_eq_one_of_sum_binary_eq_one`, `PaperLib.Optimization.sum_binary_mul_eq_of_eq_one`, `PaperLib.Optimization.mem_Icc_of_isMcCormickBinProduct_of_sum_eq_one`, `PaperLib.Optimization.sum_eq_of_isMcCormickBinProduct_of_sum_eq_one`, `PaperLib.Optimization.sum_mul_eq_of_isMcCormickBinProduct`, `PaperLib.Optimization.sum_mul_eq_of_isMcCormickBinProduct_of_sum_eq_one`, `PaperLib.Optimization.sum_eq_of_isNonnegBinProduct_of_sum_eq_one`, `PaperLib.Optimization.sum_mul_eq_of_isNonnegBinProduct`, `PaperLib.Optimization.sum_mul_eq_of_isNonnegBinProduct_of_sum_eq_one`, `PaperLib.Optimization.existsUnique_eq_one_of_sum_binary_eq_one`, `PaperLib.Optimization.sum_univ_eq_of_isMcCormickBinProduct_of_sum_eq_one`, `PaperLib.Optimization.sum_univ_mul_eq_of_isMcCormickBinProduct`, `PaperLib.Optimization.sum_univ_mul_eq_of_isMcCormickBinProduct_of_sum_eq_one`, `PaperLib.Optimization.sum_univ_eq_of_isNonnegBinProduct_of_sum_eq_one`, `PaperLib.Optimization.sum_univ_mul_eq_of_isNonnegBinProduct`, `PaperLib.Optimization.sum_univ_mul_eq_of_isNonnegBinProduct_of_sum_eq_one`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*; [Glover 1975](https://doi.org/10.1287/mnsc.22.4.455), *Improved Linear Integer Programming Formulations of Nonlinear Integer Problems*


### Reduced-Cost Variable Fixing and Overlapping Block Consistency Propagation

`PaperLib.Optimization.IntegerProgramming.ReducedCostFixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/ReducedCostFixing.lean) · 101 public theorems · 9 definitions · 980 lines

Reusable optimization infrastructure for linear programming reduced-cost variable fixing, finite pairwise consistency propagation across overlapping blocks of local patterns, fractional overlap-mass support consistency, and closed-tree optimality certificates `[L, U]` on reduced master problems.

**Main declarations**

- **Standard-form minimization & maximization LP bridges**: `dualObj_add_dualSlack_mul_le_primalObj`, `eq_zero_of_isPrimalFeasible_of_lt_dualObj_add_dualSlack`, `eq_zero_of_isPrimalFeasible_of_isBinary_of_lt_dualObj_add_dualSlack`, `eq_zero_of_isPrimalFeasible_of_isBinaryVec_of_lt_dualObj_add_dualSlack`, `HasReducedCostBound`, `hasReducedCostBound_def`, `hasReducedCostBound_iff`, `HasReducedCostBound.rc_nonpos`, `HasReducedCostBound.obj_le_add_sum`, `HasReducedCostBound.obj_le`, `hasReducedCostBound_empty`, `dotProduct_eq_dualObj_add_sum_reducedCost`, `reducedCost_nonpos_iff_isDualFeasible_neg`, `hasReducedCostBound_mulVec_eq`, `hasReducedCostBound_mulVec_eq_of_isDualFeasible_neg`.
- **Dead coordinates & maximization reduced-cost fixing**: `IsDeadCoord`, `isDeadCoord_def`, `isDeadCoord_iff`, `isDeadCoord_iff_lt_neg_sub`, `deadCoords`, `deadCoords_def`, `mem_deadCoords_iff`, `deadCoords_eq_empty_of_forall_ge`, `deadCoords_mono`, `HasReducedCostBound.obj_le_add_mul_of_mem`, `HasReducedCostBound.obj_le_add_of_one_le`, `HasReducedCostBound.eq_zero_of_isDeadCoord_of_ge`, `HasReducedCostBound.eq_zero_of_isDeadCoord_of_lt`, `HasReducedCostBound.eq_zero_of_isBinary_of_isDeadCoord_of_ge`, `HasReducedCostBound.eq_zero_of_isBinary_of_isDeadCoord_of_lt`, `HasReducedCostBound.eq_zero_of_isBinaryVec_of_isDeadCoord_of_ge`, `HasReducedCostBound.eq_zero_of_isBinaryVec_of_isDeadCoord_of_lt`, `HasReducedCostBound.eq_zero_of_le_of_lt`, `HasReducedCostBound.eq_zero_of_isBinary_of_le_of_lt`, `HasReducedCostBound.eq_zero_of_isBinaryVec_of_le_of_lt`, `HasReducedCostBound.mono_set`, `IsDeadCoord.mono_threshold`.
- **Overlapping block consistency propagation & overlap-mass support**: `AgreeOnOverlap`, `agreeOnOverlap_def`, `agreeOnOverlap_iff`, `instDecidableAgreeOnOverlap`, `agreeOnOverlap_refl`, `agreeOnOverlap_symm`, `agreeOnOverlap_comm`, `agreeOnOverlap_inter`, `agreeOnOverlap_iff_inter_overlap`, `IsPairwiseConsistent`, `isPairwiseConsistent_def`, `isPairwiseConsistent_iff`, `isPairwiseConsistent_empty`, `pairwiseConsistentStep`, `pairwiseConsistentStep_def`, `mem_pairwiseConsistentStep_iff`, `pairwiseConsistentStep_empty`, `pairwiseConsistentStep_subset`, `pairwiseConsistentStep_mono`, `isPairwiseConsistent_iff_fixedPoint`, `pairwiseConsistentClosure`, `pairwiseConsistentClosure_def`, `pairwiseConsistentClosure_apply`, `pairwiseConsistentClosure_empty`, `mem_pairwiseConsistentStep_of_global`, `mem_iterate_pairwiseConsistentStep_of_global`, `mem_pairwiseConsistentClosure_of_global`, `pairwiseConsistentClosure_subset`, `isPairwiseConsistent_pairwiseConsistentClosure`, `pairwiseConsistentStep_pairwiseConsistentClosure`, `pairwiseConsistentClosure_mono`, `subset_pairwiseConsistentClosure_of_isPairwiseConsistent`, `pairwiseConsistentClosure_idem`, `pairwiseConsistentClosure_eq_self_of_isPairwiseConsistent`, `mem_pairwiseConsistentClosure_iff_exists_isPairwiseConsistent`, `posSupport`, `posSupport_def`, `mem_posSupport_iff`, `posSupport_subset`, `posSupport_zero`, `isPairwiseConsistent_posSupport_of_overlap_sum_eq`, `posSupport_subset_pairwiseConsistentClosure_of_overlap_sum_eq`.
- **Combined pruning & reduced-problem certificate intervals**: `survivingPatterns`, `survivingPatterns_def`, `survivingPatterns_apply`, `survivingPatterns_false`, `survivingPatterns_true`, `survivingPatterns_empty`, `survivingPatterns_subset`, `not_isDead_of_mem_survivingPatterns`, `isPairwiseConsistent_survivingPatterns`, `pairwiseConsistentStep_survivingPatterns`, `pairwiseConsistentClosure_survivingPatterns`, `mem_survivingPatterns_of_global`, `survivingPatterns_anti_isDead`, `survivingPatterns_mono_patterns`, `mem_survivingPatterns_isDeadCoord_of_ge`, `mem_survivingPatterns_isDeadCoord_of_lt`, `le_max_of_reduced_upperBound`, `le_of_reduced_upperBound`, `mem_Icc_of_reduced_certificate`, `le_threshold_of_no_improving_in_reduced`, `le_threshold_of_reduced_eq_empty`, `isMaxOn_of_no_improving_in_reduced`, `eq_and_isMaxOn_of_no_improving_in_reduced`, `isMaxOn_of_reduced_eq_empty`, `eq_and_isMaxOn_of_reduced_eq_empty`, `certificate_width_decomp`.
- **Non-vacuity & sharpness witnesses**: `exists_hasReducedCostBound_and_isDeadCoord_fin2`, `exists_not_hasReducedCostBound_fin2`, `exists_agreeOnOverlap_separation_fin3`, `exists_pairwiseConsistentClosure_strict_subset_fin3`, `exists_posSupport_overlap_sum_eq_fin3`, `exists_not_le_of_reduced_upperBound_lt_threshold_fin2`.

**Literature-linked results**

- *theorem, close match* — Proves soundness of minimization and maximization reduced-cost variable fixing, finite fixed-point stabilization of pairwise block consistency propagation, and [L, U] master optimality certificates. (101 declarations; Crowder, Johnson & Padberg 1983; Savelsbergh 1994; Barnhart, Johnson, Nemhauser et al. 1998; Nemhauser & Wolsey 1988)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Crowder, Johnson & Padberg 1983](https://doi.org/10.1287/opre.31.5.803), *Solving Large-Scale Zero-One Linear Programming Problems*; [Savelsbergh 1994](https://doi.org/10.1287/ijoc.6.4.445), *Preprocessing and Probing Techniques for Mixed Integer Programming Problems*; [Barnhart, Johnson, Nemhauser et al. 1998](https://doi.org/10.1287/opre.46.3.316), *Branch-and-Price: Column Generation for Solving Huge Integer Programs*


### Polyhedral Relaxations, Relaxation Complexity, and the Discrete Standard Simplex

`PaperLib.Optimization.IntegerProgramming.RelaxationComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/RelaxationComplexity.lean) · 33 public theorems · 5 definitions · 514 lines

This module develops the general theory of polyhedral relaxations of integer point sets, relative relaxation complexity, and the discrete standard simplex:

- **Polyhedral relaxations and relaxation complexity**: `IsPolyhedralRelaxation X P`, `IsRelativePolyhedralRelaxation X Y P`, `relaxationComplexity X`, and `relRelaxationComplexity X Y` (valued in `ℕ∞`, taking `⊤` precisely when no polyhedral relaxation exists), together with attainment characterizations, monotonicity in `Y`, pullback monotonicity along integer-preserving affine maps, coordinate-equivalence invariance, and an infeasibility witness (`relaxationComplexity ({0, 2} : Set (Fin 1 → ℤ)) = ⊤`).
- **Discrete standard simplex**: `stdDiscreteSimplex ι` ($\Delta_\iota = \{\mathbf{0}\} \cup \{\mathbf{e}_i : i \in \iota\}$), its linear-inequality characterization on `ι → ℤ`, affine dimension `Fintype.card ι`, relaxation by `TauCeti.coordinateSimplex ι` giving `relaxationComplexity (stdDiscreteSimplex ι) ≤ |ι| + 1`, and monotonicity of `d ↦ relaxationComplexity (stdDiscreteSimplex (Fin d))`.

**Main declarations**

- `Optimization.IntegerProgramming.IsPolyhedralRelaxation`, `Optimization.IntegerProgramming.IsRelativePolyhedralRelaxation`, `Optimization.IntegerProgramming.relaxationComplexity`, `Optimization.IntegerProgramming.relRelaxationComplexity`, `Optimization.IntegerProgramming.relRelaxationComplexity_univ`, `Optimization.IntegerProgramming.relRelaxationComplexity_le_relaxationComplexity`, `Optimization.IntegerProgramming.relaxationComplexity_preimage_le`, `Optimization.IntegerProgramming.relaxationComplexity_equiv`, `Optimization.IntegerProgramming.relaxationComplexity_pair_zero_two_eq_top`.
- `Optimization.IntegerProgramming.stdDiscreteSimplex`, `Optimization.IntegerProgramming.mem_stdDiscreteSimplex_iff_nonneg_sum_le_one`, `Optimization.IntegerProgramming.affineDim_stdDiscreteSimplex`, `Optimization.IntegerProgramming.isPolyhedralRelaxation_coordinateSimplex`, `Optimization.IntegerProgramming.relaxationComplexity_stdDiscreteSimplex_le`, `Optimization.IntegerProgramming.monotone_relaxationComplexity_stdDiscreteSimplex`.

**Literature-linked results**

- *theorem, exact match* — Proves attainment characterizations, integer-preserving affine pullback monotonicity, coordinate-equivalence invariance, non-existence witnesses, and the upper bound rc(Delta_d) &lt;= d + 1. (33 declarations; Kaibel & Weltge 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Kaibel & Weltge 2014](https://doi.org/10.1007/s10107-014-0855-0), *Lower bounds on the sizes of integer programs without additional variables*


### Averkov–Schymura Lower Bound on Polyhedral Relaxation Complexity

`PaperLib.Optimization.IntegerProgramming.RelaxationLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/RelaxationLowerBound.lean) · 8 public theorems · 0 definitions · 621 lines

This module establishes the general affine-dimension lower bound on the polyhedral relaxation complexity of finite integer point sets (Averkov and Schymura, 2022), together with logarithmic corollaries, specialization to the discrete standard simplex, and sharpness witnesses:

- **Facet-fiber dimension bound and exponential lower bound**: for any finite index type `ι`, any finite set `X ⊆ (ι → ℤ)`, and any polyhedral relaxation `P ⊆ (ι → ℝ)` of `X` with `m = polyhedronFacetCount P` facets, partitioning `X` by active facet subsets and applying Dirichlet's simultaneous Diophantine approximation on each positive-dimensional fiber yields `2 * Convex.affineDim (Pi.intCastAddMonoidHom ι '' X) ≤ m * 2 ^ m` (`averkov_schymura_two_mul_affineDim_le`, `averkov_schymura_two_mul_affineDim_le_of_le_natCast`).
- **Logarithmic relaxation-complexity bound**: whenever `X` is finite with affine dimension `d ≥ 1` and `relaxationComplexity X ≤ m`, one has `Real.log d / (2 * Real.log 2) ≤ m` (`averkov_schymura_log_le`), specializing on `stdDiscreteSimplex ι` to `Real.log (Fintype.card ι) / (2 * Real.log 2) ≤ m` (`averkov_schymura_log_card_le_of_stdDiscreteSimplex`).
- **Base-case evaluations and hypothesis sharpness**: exact values `relaxationComplexity (stdDiscreteSimplex (Fin 0)) = 0` and `relaxationComplexity (stdDiscreteSimplex (Fin 1)) = 2`, together with the full lattice witness `Set.univ : Set (Fin d → ℤ)` showing that finiteness of `X` is essential (`exists_infinite_affineDim_eq_relaxationComplexity_zero`).

**Main declarations**

- `Optimization.IntegerProgramming.averkov_schymura_two_mul_affineDim_le`, `Optimization.IntegerProgramming.averkov_schymura_two_mul_affineDim_le_of_le_natCast`, `Optimization.IntegerProgramming.averkov_schymura_log_le`.
- `Optimization.IntegerProgramming.averkov_schymura_two_mul_card_le_of_stdDiscreteSimplex`, `Optimization.IntegerProgramming.averkov_schymura_log_card_le_of_stdDiscreteSimplex`.
- `Optimization.IntegerProgramming.relaxationComplexity_stdDiscreteSimplex_fin_zero`, `Optimization.IntegerProgramming.relaxationComplexity_stdDiscreteSimplex_fin_one`, `Optimization.IntegerProgramming.exists_infinite_affineDim_eq_relaxationComplexity_zero`.

**Literature-linked results**

- *theorem, close match* — Proves the affine-dimension lower bound 2 * dim(X) &lt;= m * 2^m and logarithmic lower bound log(d) / (2 * log 2) &lt;= rc(X) on polyhedral relaxation complexity, specializing to the discrete standard simplex. (8 declarations; Kaibel & Weltge 2014; Averkov, Hojny & Schymura 2021)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Kaibel & Weltge 2014](https://doi.org/10.1007/s10107-014-0855-0), *Lower bounds on the sizes of integer programs without additional variables*; [Averkov, Hojny & Schymura 2021](https://doi.org/10.1007/s10107-021-01754-8), *Computational aspects of relaxation complexity: possibilities and limitations*


### Row-Partitioned `{0, 1}` Total Unimodularity and Integral Linear Programming Attainment

`PaperLib.Optimization.IntegerProgramming.RowPartitionTU` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/RowPartitionTU.lean) · 24 public theorems · 3 definitions · 637 lines

This module establishes the bipartite row-partition criterion for total unimodularity (Wolsey–Nemhauser, *Integer and Combinatorial Optimization*, Corollary 2.8) together with integral linear programming attainment over bounded totally unimodular polyhedra (Wolsey–Nemhauser Proposition 2.3):

1. **Row-partitioned `{0, 1}` total unimodularity (`Matrix.IsRowPartitionedBinary`)**: over any commutative ring `R`, any `{0, 1}` matrix `A : Matrix m n R` whose rows admit a bipartition `P : m → Bool` such that every column has at most one nonzero entry in each part is totally unimodular (`Matrix.isTotallyUnimodular_of_rowPartition`), proved via `ℤ`-lifting and Ghouila-Houri's equitable row-bicoloring characterization. Immediate corollaries cover stacked column-unique `{0, 1}` matrices `fromRows A₁ A₂` and appending arbitrary signed unit rows (`fromRows_unitlike`).
2. **Integer LP attainment over bounded totally unimodular polyhedra**: for `[Finite m] [Fintype n]` and totally unimodular `A : Matrix m n ℤ`, any linear objective `c : n → ℝ` on a nonempty bounded half-space polyhedron `P = {x | A *ᵥ x ≤ b}` (or two-sided box-and-row polyhedron) attains its minimum and maximum at an extreme point in `P ∩ intPoints n`, giving `sInf` equality between `P` and `P ∩ intPoints n` and binary attainment when `P ⊆ [0, 1]^n`.
3. **Positive and negative separation witnesses**: the `4 × 4` incidence matrix of `K_{2,2}` (`Matrix.k22IncidenceMatrix`) is row-partitioned binary, totally unimodular, and attains an integer/binary minimum on `[0, 1]^4 ∩ {x | A *ᵥ x ≤ 1}`, whereas the `3 × 3` cyclic matrix `Matrix.cyclicOnesFin3` admits no row bipartition (`∀ P : Fin 3 → Bool`), fails total unimodularity, and attains fractional LP value `-3/2` strictly below the integer minimum `-1` on `oddCycleFracPolytope`.

**Main declarations**

- `Matrix.IsRowPartitionedBinary`, `Matrix.isRowPartitionedBinary_def`, `Matrix.isRowPartitionedBinary_iff`, `Matrix.IsRowPartitionedBinary.submatrix`, `Matrix.IsRowPartitionedBinary.isTotallyUnimodular`, `Matrix.isTotallyUnimodular_of_rowPartition`, `Matrix.isTotallyUnimodular_fromRows_of_colUnique`, `Matrix.isTotallyUnimodular_fromRows_of_rowPartition_and_unit`.
- `Optimization.exists_int_isMinOn_halfspacePolyhedron`, `Optimization.exists_int_isMaxOn_halfspacePolyhedron`, `Optimization.sInf_halfspacePolyhedron_eq_intPoints`, `Optimization.exists_binary_isMinOn_halfspacePolyhedron`, `Optimization.sInf_halfspacePolyhedron_eq_binary`, `Optimization.exists_int_isMinOn_box_inter`, `Optimization.exists_binary_isMinOn_unitBox_inter`.
- `Matrix.k22IncidenceMatrix`, `Matrix.isRowPartitionedBinary_k22IncidenceMatrix`, `Matrix.isTotallyUnimodular_k22IncidenceMatrix`, `Matrix.not_isRowPartitionedBinary_cyclicOnesFin3`, `Optimization.oddCycleFracPolytope`, `Optimization.exists_binary_isMinOn_k22_matching`, `Optimization.oddCycleFracPolytope_lp_lt_int`, `Matrix.exists_nontrivial_rowPartition_tu_separation`.

**Literature-linked results**

- *theorem, exact match* — Proves total unimodularity of row-partitioned {0, 1} matrices and stacked unit-row extensions together with integral extreme-point LP attainment on bounded totally unimodular polyhedra. (24 declarations; Nemhauser & Wolsey 1988; Hoffman & Kruskal 1957; Heller & Tompkins 1957)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Heller & Tompkins 1957](https://doi.org/10.1515/9781400881987-015), *An Extension of a Theorem of Dantzig’s*; [Hoffman & Kruskal 1957](https://doi.org/10.1515/9781400881987-014), *Integral Boundary Points of Convex Polyhedra*


### Special Ordered Sets of Type 2 (`SOS2`) and One-Dimensional Breakpoint Grids

`PaperLib.Optimization.IntegerProgramming.SOS2Grid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SOS2Grid.lean) · 50 public theorems · 8 definitions · 953 lines

Flags: 1 formalization caveat

Reusable mixed-integer optimization infrastructure for Special Ordered Sets of type 2 (`SOS2`), binary `SOS2` selector families, and non-uniform one-dimensional breakpoint grids over `ℝ`:

1. **`SOS2` vectors and integer ceiling**: `IsSOS2` on `Fin m → ℝ`, adjacent-pair support bounds (`ncard ≤ 2`), coordinatewise integer ceiling `ceilVec`, least-binary-dominator property `ceilVec_le_of_le_isBinaryVec`, and binary domination characterization `IsUnitIntervalVec v ∧ IsSOS2 v ↔ ∃ ζ, IsBinaryVec ζ ∧ IsSOS2 ζ ∧ v ≤ ζ` for nonnegative `v`.
2. **Binary `SOS2` selector families**: `IsSOS2Selector`, finiteness of selector and joint selector-binary pools (`finite_sos2Selector`, `finite_sos2Selector_prod_binary`), and preservation under coordinatewise ceilings (`isSOS2Selector_ceilVec`).
3. **One-dimensional breakpoint grids and barycentric weights**: `BreakpointGrid m` storing strictly increasing breakpoints, `IsGridWeights g x ξ`, global existence and uniqueness of nonnegative `SOS2` barycentric weights on `[g.minPoint, g.maxPoint]`, canonical `BreakpointGrid.gridWeights` with nodal and affine segment formulas, continuity on `[g.minPoint, g.maxPoint]`, convex-hull identity `convexHull ℝ (Set.range g.point) = Set.Icc g.minPoint g.maxPoint`, and adjacent-cell localization under `ξ ≤ ζ`.
4. **Non-vacuity witness**: explicit `3`-breakpoint non-uniform grid `[0, 1, 4]` verifying unique fractional barycentric weights and `SOS2` binary ceiling at an interior point.

**Main declarations**

- **`SOS2` vectors & ceiling**: `IsSOS2`, `isSOS2_def`, `isSOS2_iff`, `isSOS2_zero`, `isSOS2_single`, `isSOS2_pair_succ`, `IsSOS2.exists_adjacent_pair`, `IsSOS2.exists_pair_lt`, `IsSOS2.ncard_support_le_two`, `ceilVec`, `ceilVec_def`, `ceilVec_apply`, `le_ceilVec`, `ceilVec_eq_ite_of_mem_Icc`, `isBinaryVec_ceilVec`, `ceilVec_le_of_le_isBinaryVec`, `isSOS2_ceilVec`, `isSOS2_iff_exists_binary_ge`.
- **Binary `SOS2` selectors**: `IsSOS2Selector`, `isSOS2Selector_def`, `isSOS2Selector_iff`, `finite_sos2Selector`, `finite_sos2Selector_prod_binary`, `isSOS2Selector_ceilVec`, `isSOS2Selector_has_one_of_sum_eq_one`, `IsSOS2Selector.exists_pair_succ`.
- **1D grids & weights**: `BreakpointGrid`, `BreakpointGrid.minPoint`, `BreakpointGrid.maxPoint`, `BreakpointGrid.minPoint_le_maxPoint`, `BreakpointGrid.point_mem_Icc`, `IsGridWeights`, `isGridWeights_def`, `isGridWeights_iff`, `IsGridWeights.unique`, `exists_isGridWeights_of_mem_Icc`, `existsUnique_isGridWeights_of_mem_Icc`, `BreakpointGrid.gridWeights`, `BreakpointGrid.gridWeights_def`, `isGridWeights_gridWeights`, `gridWeights_eq_of_isGridWeights`, `BreakpointGrid.gridWeights_point`, `gridWeights_segment`, `continuousOn_gridWeights`, `IsGridWeights.mem_cell_of_le_sos2`, `BreakpointGrid.convexHull_point_eq_Icc`, `exists_nontrivial_sos2_gridWeights_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence between IsSOS2 and binary adjacent-pair selector formulations together with existence, interval localization, and affine exactness of SOS2 barycentric grid weights. (50 declarations; Beale & Forrest 1976; Vielma, Ahmed & Nemhauser 2009)

**Sources**: [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Beale & Forrest 1976](https://doi.org/10.1007/bf01580653), *Global optimization using special ordered sets*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*


### Semi-Continuous Variables: Polyhedral Geometry, Convex Hulls, and Jeroslow–Vielma Impossibility

`PaperLib.Optimization.IntegerProgramming.SemiContinuous.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SemiContinuous/Basic.lean) · 39 public theorems · 7 definitions · 732 lines

Reusable optimization infrastructure for semi-continuous real variables `y ∈ {0} ∪ [s, u]` with strictly positive activation threshold `s > 0` and extended upper bound `u : WithTop ℝ` (`u = (U : ℝ)` for bounded `[s, U]` and `u = ⊤` for unbounded `[s, ∞)`).

**Main definitions**

- `PaperLib.Optimization.semiContDomain`: the semi-continuous domain `{0} ∪ [s, u]` for threshold `s : ℝ` and extended upper bound `u : WithTop ℝ`.
- `PaperLib.Optimization.IsBoundedSemiCont`, `PaperLib.Optimization.IsUnboundedSemiCont`: finiteness and infiniteness predicates on the extended upper bound `u : WithTop ℝ`.
- `PaperLib.Optimization.semiContCost`: discontinuous affine cost with fixed setup charge `e`.
- `PaperLib.Optimization.semiContLiftedSet`: lifted binary-activation graph in `ℝ × ℝ` coupling `y` with its binary indicator `z`.
- `PaperLib.Optimization.IsMixedBinaryLinearRepresentable`: mixed-binary linear representability of a subset `S ⊆ ℝ` via finitely many inequalities, continuous auxiliaries, and binary variables.

**Main results**

- **Domain and cost properties**: `PaperLib.Optimization.mem_semiContDomain_iff`, `PaperLib.Optimization.zero_mem_semiContDomain`, `PaperLib.Optimization.mem_semiContDomain_of_le`, `PaperLib.Optimization.semiContDomain_coe`, `PaperLib.Optimization.semiContDomain_top`, `PaperLib.Optimization.nonneg_of_mem_semiContDomain`, `PaperLib.Optimization.not_mem_semiContDomain_of_Ioo`, `PaperLib.Optimization.semiContDomain_one_one`, `PaperLib.Optimization.mem_semiContDomain_one_one_iff_isBinary`, `PaperLib.Optimization.isBoundedSemiCont_iff`, `PaperLib.Optimization.isBoundedSemiCont_coe`, `PaperLib.Optimization.isUnboundedSemiCont_iff`, `PaperLib.Optimization.isUnboundedSemiCont_top`, `PaperLib.Optimization.semiContCost_zero`, `PaperLib.Optimization.semiContCost_of_ne_zero`, `PaperLib.Optimization.semiContCost_of_pos`, `PaperLib.Optimization.semiContCost_of_le`, `PaperLib.Optimization.semiContCost_setup_zero`.
- **Polyhedral pieces, recession cones, and 1D convex hulls**: `PaperLib.Optimization.isConvexPolyhedron_Ici`, `PaperLib.Optimization.isConvexPolyhedron_Icc`, `PaperLib.Optimization.isConvexPolyhedron_singleton_zero`, `PaperLib.Optimization.recessionCone_singleton_zero`, `PaperLib.Optimization.recessionCone_Icc_eq_bot`, `PaperLib.Optimization.mem_recessionCone_Ici_iff`, `PaperLib.Optimization.recessionCone_Ici_ne_singleton_zero`, `PaperLib.Optimization.convexHull_semiContDomain_coe`, `PaperLib.Optimization.isConvexPolyhedron_convexHull_semiContDomain_coe`, `PaperLib.Optimization.convexHull_semiContDomain_top`.
- **Lifted `(y, z)` geometry and closedness vs. non-closedness of lifted convex hulls**: `PaperLib.Optimization.mem_semiContLiftedSet_iff`, `PaperLib.Optimization.fst_image_semiContLiftedSet`, `PaperLib.Optimization.convexHull_semiContLiftedSet_coe`, `PaperLib.Optimization.isConvexPolyhedron_convexHull_semiContLiftedSet_coe`, `PaperLib.Optimization.convexHull_semiContLiftedSet_top`, `PaperLib.Optimization.not_isClosed_convexHull_semiContLiftedSet_top`, `PaperLib.Optimization.not_isConvexPolyhedron_convexHull_semiContLiftedSet_top`.
- **Mixed-binary linear representability and Jeroslow–Vielma impossibility**: `PaperLib.Optimization.isMixedBinaryLinearRepresentable_iff`, `PaperLib.Optimization.isMixedBinaryLinearRepresentable_semiContDomain_coe`, `PaperLib.Optimization.no_mixedBinaryLinearFormulation_unbounded_semiCont`, `PaperLib.Optimization.not_isMixedBinaryLinearRepresentable_semiContDomain_top`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Jeroslow & Lowe 1984](https://doi.org/10.1007/bfb0121015), *Modelling with integer variables*


### Big-$M$ and Indicator Formulations of Semi-Continuous Variables

`PaperLib.Optimization.IntegerProgramming.SemiContinuous.Formulations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SemiContinuous/Formulations.lean) · 22 public theorems · 4 definitions · 370 lines

Reusable optimization infrastructure comparing Big-$M$ and indicator formulations (and their continuous LP relaxations) for semi-continuous variables `y ∈ semiContDomain s u`:

- **Big-$M$ formulation and LP relaxation** (`PaperLib.Optimization.SatisfiesSemiContBigM`, `PaperLib.Optimization.SatisfiesSemiContBigMLPRelax`): exact representation of `semiContDomain s (u : ℝ)` whenever `0 < s ≤ u ≤ M`, unique binary indicator recovery `z = if y = 0 then 0 else 1`, exact linearization of the discontinuous setup cost `semiContCost d e y`, artificial cutoff of valid solutions `y > M` under finite `M`, lower bound `y / M ≤ z` on the LP relaxation, and the numerical-precision phenomenon whereby an arbitrarily small positive indicator `z = ε > 0` permits arbitrarily large `y = M * ε ≥ T` when `M ≥ T / ε`.
- **Indicator formulation and LP relaxation** (`PaperLib.Optimization.SatisfiesSemiContInd`, `PaperLib.Optimization.SatisfiesSemiContIndLPRelax`): uniform exact representation of `semiContDomain s u` for both bounded (`u = (U : ℝ)`) and unbounded (`u = ⊤`) domains whenever `0 < s` and `(s : WithTop ℝ) ≤ u`, unique binary indicator recovery, exact setup-cost linearization, equivalence with Big-$M$ on bounded domains when `U ≤ M`, and complete characterization of the indicator LP relaxation showing that `z = 0` is feasible for *every* `y ∈ [0, u]`.
- **Strict relaxation weakness of indicator LP vs. Big-$M$ LP**: inclusion of the Big-$M$ LP relaxation inside the indicator LP relaxation, explicit feasibility of `(y, 0)` in the indicator LP relaxation (violating the Big-$M$ LP relaxation whenever `y > 0`), and strict LP objective gap `d * y + e * 0 < d * y + e * z` (with quantitative lower bound `d * y + e * (y / M)`) for any positive setup cost `e > 0`.

**Main definitions**

- `PaperLib.Optimization.SatisfiesSemiContBigM`: Big-$M$ mixed-binary formulation of a bounded semi-continuous variable.
- `PaperLib.Optimization.SatisfiesSemiContBigMLPRelax`: continuous LP relaxation of the Big-$M$ formulation.
- `PaperLib.Optimization.SatisfiesSemiContInd`: logical indicator formulation for bounded or unbounded semi-continuous variables.
- `PaperLib.Optimization.SatisfiesSemiContIndLPRelax`: continuous LP relaxation of the indicator formulation.

**Main results**

- **Big-$M$ formulation & LP relaxation**: `PaperLib.Optimization.satisfiesSemiContBigM_iff`, `PaperLib.Optimization.satisfiesSemiContBigMLPRelax_iff`, `PaperLib.Optimization.exists_satisfiesSemiContBigM_iff`, `PaperLib.Optimization.SatisfiesSemiContBigM.eq_indicator`, `PaperLib.Optimization.SatisfiesSemiContBigM.cost_eq`, `PaperLib.Optimization.not_exists_satisfiesSemiContBigM_of_lt`, `PaperLib.Optimization.SatisfiesSemiContBigM.lpRelax`, `PaperLib.Optimization.SatisfiesSemiContBigMLPRelax.div_le_z`, `PaperLib.Optimization.SatisfiesSemiContBigMLPRelax.mem_Icc_y`, `PaperLib.Optimization.exists_large_y_with_small_z_bigM`.
- **Indicator formulation & LP relaxation**: `PaperLib.Optimization.satisfiesSemiContInd_iff`, `PaperLib.Optimization.satisfiesSemiContIndLPRelax_iff`, `PaperLib.Optimization.exists_satisfiesSemiContInd_iff`, `PaperLib.Optimization.SatisfiesSemiContInd.eq_indicator`, `PaperLib.Optimization.SatisfiesSemiContInd.cost_eq`, `PaperLib.Optimization.satisfiesSemiContBigM_iff_satisfiesSemiContInd`, `PaperLib.Optimization.SatisfiesSemiContInd.lpRelax`, `PaperLib.Optimization.satisfiesSemiContIndLPRelax_zero_iff`, `PaperLib.Optimization.exists_satisfiesSemiContIndLPRelax_iff`.
- **LP relaxation comparison & objective gap**: `PaperLib.Optimization.SatisfiesSemiContBigMLPRelax.toIndLPRelax`, `PaperLib.Optimization.exists_indLPRelax_not_bigMLPRelax`, `PaperLib.Optimization.indLPRelax_obj_lt_bigMLPRelax_obj`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Belotti, Bonami, Fischetti et al. 2016](https://doi.org/10.1007/s10589-016-9847-8), *On handling indicator constraints in mixed integer programming*; [Frangioni & Gentile 2005](https://doi.org/10.1007/s10107-005-0594-3), *Perspective cuts for a class of convex 0-1 mixed integer programs*


### Sequential Gomory Mixed-Integer Cuts and Degree-Exponential Sensitivity Pullbacks

`PaperLib.Optimization.IntegerProgramming.SequentialGmi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SequentialGmi.lean) · 57 public theorems · 24 definitions · 1,493 lines

This module develops true sequential `K`-round Gomory mixed-integer (GMI) cutting planes incorporating continuous nonnegative slack variables from previously added cuts, together with their dual coordinate packing, uniform exponential norm bounds, discrete cell-tag polynomial representations, round-by-round Stage-1 hypersurface arrangements, and Stage-2 sensitivity pullback theorems:

1. **Sequential dual coordinate packing (`Optimization.seqDualDim`, `Optimization.seqCoordEquiv`, `Optimization.seqPack`, `Optimization.seqUnpack`)**: packs dependent `K`-round dual multiplier tuples `u : ∀ k : Fin K, Fin (m + k.1) → ℝ` (where round `k` has `m` multipliers for the original equality constraints and `k` multipliers for the continuous slacks of prior cuts) into Euclidean space `Fin (seqDualDim m K) → ℝ` of dimension `K * m + K * (K - 1) / 2`.
2. **True sequential GMI recurrence with continuous slacks (`Optimization.seqGmiStep`, `Optimization.seqGmiCuts`)**: applies `Optimization.gmiMixedCut_valid_of_eq` at each round `k` on the `(n + k)`-variable system with integer primal variables `x ∈ intPoints (Fin n)` and nonnegative continuous slack variables `s j = β_j - α_j ⬝ᵥ x ≥ 0` (`j < k`), eliminating the slacks to yield pure `x`-space halfspace cuts `(α_k, β_k)` satisfying `Optimization.seqGmiCuts_valid`. At `k = 0`, this agrees identically with `(gmiCutLeCoeffs, gmiCutLeRhs)` (`Optimization.seqGmiCuts_zero`).
3. **Exponential coefficient and combination bounds**: for multipliers in `[-U, U]`, every cut entry satisfies `|(seqGmiCuts A b u k).1 i| ≤ (1 / 4) * (1 + U) ^ k.1` and `|(seqGmiCuts A b u k).2| ≤ (1 / 4) * (1 + U) ^ k.1` (`Optimization.seqGmiCuts_abs_le`), bounding `|L_k|` and `|R_{k,i}|` along the entire sequence.
4. **Discrete cell tags, degree-`2^(k+2)-2` polynomial recurrence, and Stage-1/Stage-2 pullback**: `Optimization.SeqStepTag`, `Optimization.seqGmiCellPolys`, and `Optimization.seqGmiCutLeSubst` represent sequential GMI cuts on each arrangement cell as multivariate polynomials of degree `≤ 2 ^ (k.1 + 2) - 2` (`≤ 2 ^ (K + 1) - 2` across `K` rounds). Round-by-round Stage-1 hypersurfaces `Optimization.seqRoundPolys` and `Optimization.seqFullRoundPolys` (total degree `≤ 2 ^ K - 1` and explicit polynomial count bound) certify exact agreement with `packCuts (seqGmiCuts A b u)` across sign cells (`Optimization.seqGmiCutLeSubst_eval_eq_of_sign_eq`, `Optimization.image_signCell_seqGmi_overlay_subset`).
5. **Concrete `K = 2` sequential separation witness on `Fin 2`**: `Optimization.seqGmi_separates_fin_two` exercises a negative continuous slack multiplier `w_{1,0} = -2 < 0` in round 1 on `2 x₀ + x₁ = 3` (`x ≥ 0`), separating `![3 / 2, 0]` while preserving validity on all nonnegative integer solutions.

**Main declarations**

- `Optimization.seqDualDim`, `Optimization.seqCoordEquiv`, `Optimization.seqCoordVar`, `Optimization.seqPackEquiv`, `Optimization.seqPack`, `Optimization.seqUnpack`: sequential dual parameter packing.
- `Optimization.seqGmiStep`, `Optimization.seqGmiCuts`, `Optimization.seqGmiCuts_zero`, `Optimization.seqGmiStep_valid`, `Optimization.seqGmiCuts_valid`, `Optimization.seqGmiCuts_abs_le`: sequential GMI cut operator, slack-elimination validity, and `(1 + U)^k / 4` coefficient bounds.
- `Optimization.SeqStepTag`, `Optimization.seqTagAt`, `Optimization.seqLPoly`, `Optimization.seqRPoly`, `Optimization.seqGmiCellPolys`, `Optimization.seqGmiCutLeSubst`, `Optimization.totalDegree_seqGmiCellPolys_le`, `Optimization.totalDegree_seqGmiCutLeSubst_le`, `Optimization.totalDegree_bind₁_seqGmi_le`: cell-wise polynomial representation and exponential degree bounds.
- `Optimization.seqRoundPolys`, `Optimization.seqFullRoundList`, `Optimization.seqFullRoundPolys`, `Optimization.seqFullRoundPolys_totalDegree_le`, `Optimization.seqFullRoundList_length_le`, `Optimization.seqGmiCutLeSubst_eval_eq_of_sign_eq`, `Optimization.seqGmiCutLeSubst_eval_eq_of_mem_signCell`, `Optimization.image_signCell_seqGmi_overlay_subset`: Stage-1 sequential hypersurfaces and Stage-2 sensitivity pullback.
- `Optimization.seqGmi_separates_fin_two`: concrete `K = 2`, `Fin 2` sequential witness.

**Literature-linked results**

- *theorem, close match* — Proves validity of K-round sequential GMI cuts, exponential norm bounds (1/4)(1 + U)^k, cellwise degree-2^{k+1} polynomial representations, and Stage-2 sensitivity pullbacks. (57 declarations; Gomory 2009; Cornuéjols 2007; Nemhauser & Wolsey 1990; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Gomory 2009](https://doi.org/10.1007/978-3-540-68279-0_4), *Outline of an Algorithm for Integer Solutions to Linear Programs and An Algorithm for the Mixed Integer Problem*; [Cornuéjols 2007](https://doi.org/10.1007/s10107-006-0086-0), *Valid inequalities for mixed integer linear programs*; [Nemhauser & Wolsey 1990](https://doi.org/10.1007/bf01585752), *A recursive procedure to generate all cuts for 0–1 mixed integer programs*


### Polyhedral 1-Skeletons, Quasi-Integrality, and Set-Partitioning Polyhedra

`PaperLib.Optimization.IntegerProgramming.SetPartitioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SetPartitioning.lean) · 15 public theorems · 13 definitions · 771 lines

This module introduces polyhedral 1-skeleton graphs, integer-vertex 1-skeleton graphs, and quasi-integrality of polyhedra, and proves the Trubin (1969) / Balas–Padberg (1972) quasi-integrality theorem for set-partitioning polyhedra `{x ≥ 0 | A *ᵥ x = 1}` with `0/1` matrix `A`. All proofs use only the standard Lean axioms.

**Main declarations**

- `Optimization.polyhedronSkeletonGraph`, `Optimization.integerSkeletonGraph`, `Optimization.IsQuasiIntegral`: polyhedral and integer 1-skeleton graphs, quasi-integrality, connectedness, and equivalence with the full 1-skeleton when all extreme points are integral.
- `Matrix.mem_extremePoints_setPartitioning_eq_zero_or_one`, `Matrix.binary_mem_setPartitioning_mem_extremePoints`, `Matrix.mem_extremePoints_inter_intPoints_setPartitioning_iff`: binary characterization of integer extreme points of `0/1` set-partitioning polyhedra.
- `Matrix.isQuasiIntegral_setPartitioning`: Trubin's quasi-integrality theorem for every `0/1` set-partitioning polyhedron `A.standardPolyhedron (fun _ ↦ 1)` with `[Fintype n]`.
- `Matrix.setPartitioning_witness_fin_three_fin_four`, `Matrix.binary_mem_setPartitioning_not_mem_extremePoints_zero_col`, `Optimization.not_isQuasiIntegral_diamond_fin_two`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves binary characterization of integer extreme points and the Trubin / Balas-Padberg quasi-integrality theorem that every edge between integer vertices of a 0-1 set-partitioning polyhedron is an edge of the LP relaxation. (15 declarations; Balas & Padberg 1972; Balas & Padberg 1975; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Balas & Padberg 1972](https://doi.org/10.1287/opre.20.6.1152), *On the Set-Covering Problem*; [Balas & Padberg 1975](https://doi.org/10.1287/opre.23.1.74), *On the Set-Covering Problem: II. An Algorithm for Set Partitioning*


### Sherali–Adams Lift-and-Project Hierarchy

`PaperLib.Optimization.IntegerProgramming.SheraliAdams` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SheraliAdams.lean) · 100 public theorems · 8 definitions · 1,449 lines

Reusable optimization infrastructure for the Sherali–Adams multilinear lift-and-project hierarchy over `ℝ` on half-space polyhedra `A.halfspacePolyhedron b = {x : ι → ℝ | A *ᵥ x ≤ b}`:

- **Evaluators and relaxations**: `Optimization.saFactorEval`, `Optimization.saVecIneqEval`, `Optimization.saIneqEval`, `Optimization.saRelaxation`, and `Optimization.saProj`, with branching identities, downward nonnegativity, `[0, 1]` bounds, convexity, antitone nesting, and level-`0` coincidence with `A.halfspacePolyhedron b ∩ {x | IsUnitIntervalVec x}`.
- **Conditioning and characterization**: `Optimization.saCond` and `Optimization.saCondNorm`, cancellation, partition-of-unity summation, self-similarity, and `Optimization.mem_saRelaxation_iff_cond`.
- **Valid inequalities and polyhedral invariance**: `Optimization.saVecIneqEval_nonneg_of_valid` (via `Matrix.farkas_affine`), emptiness propagation, row append invariance, and `Optimization.saRelaxation_eq_of_halfspacePolyhedron_eq`.
- **Permutation invariance**: `Optimization.permSA`, equivariance, preservation of `saRelaxation`, and `Optimization.feasSymSubgroup_le_saProj`.
- **Hierarchy inclusions and finite rank**: `Optimization.integerHull_subset_saProj`, `Optimization.saProj_subset_lsIter`, and `Optimization.saProj_card_eq_integerHull`.
- **Nontrivial `Fin 2 → ℝ` witnesses**: `Optimization.sa_fin2_cropped_square_witness` and `Optimization.sa_fin2_empty_hull_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`saFactorEval`, `saFactorEval_eq_zero_of_mem`, `saFactorEval_eq_zero_of_not_disjoint`, `saFactorEval_insert_left`, `saFactorEval_prod`, `saVecIneqEval`, `saVecIneqEval_eq_zero_of_not_disjoint`, `saVecIneqEval_insert_left`, `saVecIneqEval_prod_of_isBinaryVec`, `saIneqEval`, `saIneqEval_eq_zero_of_not_disjoint`, `saIneqEval_insert_left`, `saRelaxation`, `convex_saRelaxation`, `saRelaxation_congr`, `saFactorEval_nonneg_of_mem_saRelaxation`, `saIneqEval_nonneg_of_mem_saRelaxation`, `saRelaxation_antitone`, `saRelaxation_succ_subset`, `saFactorEval_union_right_le_of_mem_saRelaxation`, `saRelaxation_anti_finset`, `saRelaxation_bounds`, `isUnitIntervalVec_of_mem_saRelaxation`, `mem_saRelaxation_zero_iff`, `saProj`, `convex_saProj`, `saProj_antitone`, `saProj_succ_subset`, `saProj_subset_unitInterval`, `saProj_subset_halfspacePolyhedron`, `saProj_zero_eq`, `saProj_zero_eq_of_subset`, `saCond`, `saCond_eq_zero_of_mem_left`, `saCond_insert_left`, `saCond_add_partition`, `saFactorEval_saCond`, `saVecIneqEval_saCond`, `saIneqEval_saCond`, `saCond_eq_zero_of_zero` …

**Literature-linked results**

- *theorem, exact match* — Proves polyhedral representation invariance via Farkas's lemma, conditioning characterizations, permutation equivariance, inclusion inside N_0 closures at level >= 1, and exact convex-hull convergence at level |iota|. (100 declarations; Sherali & Adams 1990; Sherali & Adams 1994; Lovász & Schrijver 1991; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Balas 2018](https://doi.org/10.1007/978-3-030-00148-3), *Disjunctive Programming*; [Sherali & Adams 1990](https://doi.org/10.1137/0403036), *A Hierarchy of Relaxations between the Continuous and Convex Hull Representations for Zero-One Programming Problems*; [Sherali & Adams 1994](https://doi.org/10.1016/0166-218x(92)00190-w), *A hierarchy of relaxations and convex hull characterizations for mixed-integer zero—one programming problems*; [Lovász & Schrijver 1991](https://doi.org/10.1137/0801013), *Cones of Matrices and Set-Functions and 0–1 Optimization*


### Ghouila–Houri Characterization, Laminar Incidence Matrices, and TU Integer LP Duality

`PaperLib.Optimization.IntegerProgramming.SignPartitionTU` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SignPartitionTU.lean) · 9 public theorems · 1 definitions · 665 lines

This module builds on `PaperLib.Optimization.IntegerProgramming.TotalUnimodularity` and `PaperLib.Optimization.LinearProgramming.StrongDuality` to establish three foundational results on totally unimodular integer matrices and integer linear programming under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ghouila–Houri sign-partition theorem** (`Matrix.isTotallyUnimodular_of_forall_rowSubset_sign`, `Matrix.isTotallyUnimodular_iff_forall_rowSubset_sign`): an integer matrix `A : Matrix m n ℤ` is totally unimodular if and only if every finite subset `W : Finset m` of rows admits signs `ε : m → ℤ` in `{-1, 1}` whose signed row sums `∑ k ∈ W, ε k * A k j` lie in `{-1, 0, 1}` for every column `j : n`.
2. **Laminar (forest-structured) incidence matrices** (`Matrix.finsetFamilyIncidence`, `Matrix.isTotallyUnimodular_finsetFamilyIncidence_of_laminar`): the `{0, 1}` row-incidence matrix of any laminar (pairwise nested or disjoint) family of finite sets is totally unimodular.
3. **Totally unimodular integer LP strong duality** (`Matrix.IsTotallyUnimodular.exists_int_ineqPrimalOptimal_and_ineqDualOptimal`): for any totally unimodular integer matrix `A : Matrix m n ℤ` and integer vectors `b : m → ℤ`, `c : n → ℤ`, whenever the inequality-form LP `min {c ⬝ᵥ x | A *ᵥ x ≥ b, x ≥ 0}` is both primal and dual feasible over `ℝ`, both the primal and the dual attain their common optimum at nonnegative integer vectors `x : n → ℤ` and `y : m → ℤ`.

**Main definitions**

- `Matrix.finsetFamilyIncidence`: `{0, 1}` row-incidence matrix of a family of finite sets.

**Main results**

- `Matrix.isTotallyUnimodular_of_forall_rowSubset_sign`, `Matrix.IsTotallyUnimodular.exists_rowSubset_sign`, `Matrix.isTotallyUnimodular_iff_forall_rowSubset_sign`: the Ghouila–Houri characterization of totally unimodular integer matrices.
- `Matrix.isTotallyUnimodular_finsetFamilyIncidence_of_laminar`: total unimodularity of incidence matrices of laminar (forest-structured) finite set families.
- `Matrix.IsTotallyUnimodular.exists_int_ineqPrimalOptimal_and_ineqDualOptimal`: integral primal-dual optimality for totally unimodular inequality-form LPs.
- `Matrix.isTotallyUnimodular_path3_finsetFamilyIncidence`, `Matrix.not_isTotallyUnimodular_triples_finsetFamilyIncidence`: non-laminar TU and non-TU set-family separation examples.

**Literature-linked results**

- *theorem, exact match* — Proves Ghouila-Houri's row-subset sign-partition theorem, total unimodularity of laminar family incidence matrices, and simultaneous primal and dual integral attainment in TU linear programming. (9 declarations; Camion 1965; Hoffman & Kruskal 1957; Conforti, Cornuéjols & Zambelli 2014; Nemhauser & Wolsey 1988)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Camion 1965](https://doi.org/10.1090/s0002-9939-1965-0180568-2), *Characterization of Totally Unimodular Matrices*; [Hoffman & Kruskal 1957](https://doi.org/10.1515/9781400881987-014), *Integral Boundary Points of Convex Polyhedra*


### Linear Extrema on Finite Convex Hulls and Polytope Half-Space Truncation

`PaperLib.Optimization.IntegerProgramming.SimplexTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SimplexTruncation.lean) · 14 public theorems · 1 definitions · 477 lines

Reusable convex-geometry infrastructure for linear optimization over finite convex hulls and vertex truncation of convex polytopes by a single closed half-space:

1. **Linear functional extrema and exposedness on finite convex hulls**: minimization of a linear functional on `convexHull ℝ (S : Set E)` is attained at a vertex of `S`, strictly unique vertex minimizers remain uniquely minimizing on the hull and are extreme points (with the dual corollary for strict maximizers), and strict lower bounds or strictly better vertices certify strict inequalities or non-minimality on the hull.
2. **Vertex truncation of a convex polytope by a closed half-space**: given a finite base `B : Finset E`, an apex `v : E`, and a linear functional `g : E →ₗ[ℝ] ℝ` with `∀ b ∈ B, g b ≤ r` and `r < g v`, the edge cut point `edgeCutPoint g r v b` is the unique point on the closed segment `[b, v]` where `g` equals `r`. Intersecting `convexHull ℝ (insert v (B : Set E))` with `{x | g x ≤ r}` equals the convex hull of `(B : Set E) ∪ (edgeCutPoint g r v '' (B : Set E))`, intersecting with `{x | g x = r}` equals the convex hull of `edgeCutPoint g r v '' (B : Set E)`, and all extreme points of the truncated polytope lie in `(B : Set E) ∪ (edgeCutPoint g r v '' (B : Set E))`.
3. **Concrete planar example**: a non-degenerate planar triangle truncation on `Fin 2 → ℝ` slicing off the apex `![0, 1]` at height `1 / 2`.

**Main definitions**

- `Optimization.edgeCutPoint`: intersection point of the affine line through `b` and `v` with the level hyperplane `{x | g x = r}`.

**Main results**

- `Optimization.convexHull_finset_min`, `Optimization.convexHull_finset_unique_min`, `Optimization.convexHull_finset_strict_gt`, `Optimization.convexHull_finset_not_min_of_exists_lt`, `Optimization.mem_extremePoints_convexHull_of_strict_min`, `Optimization.mem_extremePoints_convexHull_of_strict_max`.
- `Optimization.edgeCutPoint_def`, `Optimization.edgeCutPoint_eq_self_of_eq`, `Optimization.map_edgeCutPoint`, `Optimization.edgeCutPoint_mem_segment`.
- `Optimization.convexHull_insert_inter_halfspace_eq`, `Optimization.convexHull_insert_inter_hyperplane_eq`, `Optimization.extremePoints_convexHull_insert_inter_halfspace_subset`.
- `Optimization.unitTriangle_truncate_half`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Integer Linear Programming Small-Solution Bounds and Extreme-Point Estimates

`PaperLib.Optimization.IntegerProgramming.SmallSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SmallSolution.lean) · 9 public theorems · 0 definitions · 1,140 lines

This module establishes quantitative Cramer bounds on extreme points of integral half-space polyhedra, bounded-ILP solution bounds, and the universal and objective-preserving small-solution theorems for integer linear programming (`ILP ∈ NP`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Cramer extreme-point bounds**: any extreme point `x` of `{x | A *ᵥ x ≤ b}` for an integer system `(A, b)` with `|A i j|, |b i| ≤ B` satisfies Cramer's formula on an invertible `n × n` active integer submatrix and entry bound `|x j| ≤ n! * B ^ n`.
- **Bounded-ILP relaxation tightness**: if a nonempty integer linear feasible set `{z : Fin n → ℤ | A *ᵥ z ≤ b}` is bounded, then its LP relaxation is bounded and every feasible integer vector satisfies `|z j| ≤ n! * B ^ n`.
- **Line-free polyhedral Minkowski decomposition and universal ILP small-solution theorem**: any line-free real half-space polyhedron decomposes into `convexHull ℝ (extremePoints ℝ P)` plus its recession cone; whenever `A *ᵥ x₀ ≤ b` is feasible (and optionally `c ⬝ᵥ r ≥ 0` for integer recession directions `r`), there exists `xBar : Fin n → ℤ` with `A *ᵥ xBar ≤ b`, `c ⬝ᵥ xBar ≤ c ⬝ᵥ x₀`, and `|xBar j| ≤ (n + 2) * n! * B ^ n`, together with an explicit polynomial binary bit-length bound.

**Main results**

- Inside `PaperLib.Optimization.IntegerProgramming`:
- `exists_cramer_of_mem_extremePoints_halfspacePolyhedron`, `mem_extremePoints_halfspacePolyhedron_abs_le`: Cramer characterization and `n! * B ^ n` entry bound for extreme points of integral polyhedra.
- `isBounded_halfspacePolyhedron_of_isBounded_inter_intPoints`, `abs_le_of_mem_bounded_halfspacePolyhedron_inter_intPoints`: LP-relaxation boundedness and `n! * B ^ n` entry bound for bounded integer feasible sets.
- `exists_convexHull_extremePoints_add_recessionCone`: Minkowski decomposition of line-free half-space polyhedra.
- `exists_int_sol_dotProduct_le_and_abs_le`, `exists_int_sol_abs_le`, `exists_min_int_sol_abs_le`, `nat_bitLength_smallSolution_le`: universal, objective-preserving, and optimal ILP small-solution bounds and bit-length estimate.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*


### Special Ordered Sets of Type 2 (SOS2) and Piecewise-Linear Breakpoint Graphs

`PaperLib.Optimization.IntegerProgramming.Sos2.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/Sos2/Basic.lean) · 29 public theorems · 4 definitions · 727 lines

Reusable mixed-integer optimization infrastructure for Special Ordered Sets of Type 2 (SOS2) over finite ordered index sets `Fin (T + 1)` and their exact equivalence with planar piecewise-linear breakpoint graphs:

- **SOS2 predicate and support characterizations**: `PaperLib.Optimization.IsSos2`, `PaperLib.Optimization.isSos2_def`, `PaperLib.Optimization.isSos2_iff`, `PaperLib.Optimization.isSos2_iff_natAbs`, `PaperLib.Optimization.isSos2_iff_natAbs_le`, `PaperLib.Optimization.IsSos2.eq_zero_of_add_two_le`, `PaperLib.Optimization.IsSos2.eq_zero_of_ne_adj`, `PaperLib.Optimization.IsSos2.mono_support`, `PaperLib.Optimization.IsSos2.smul_nonneg`, canonical unit-vector (`PaperLib.Optimization.isSos2_single`) and adjacent-pair (`PaperLib.Optimization.isSos2_adjacentPair`) constructors, adjacent-pair support localization (`PaperLib.Optimization.IsSos2.exists_adjacent_support`, `PaperLib.Optimization.isSos2_iff_exists_adjacent_support`), and the two-point support cardinality bound (`PaperLib.Optimization.IsSos2.ncard_support_le_two`).
- **Piecewise-linear breakpoint graph and SOS2 equivalence**: convex-combination breakpoint evaluation (`PaperLib.Optimization.pwlEval`), single-segment membership (`PaperLib.Optimization.IsOnPwlSegment`), global breakpoint graph membership (`PaperLib.Optimization.IsOnPwlGraph`), exact SOS2 convex-combination equivalence (`PaperLib.Optimization.exists_isSos2_pwlEval_iff_isOnPwlGraph`), horizontal interval containment under monotone breakpoints (`PaperLib.Optimization.pwlEval_fst_mem_Icc`, `PaperLib.Optimization.isOnPwlGraph_fst_mem_Icc`), and single-valued vertical functionality under strictly monotone breakpoints (`PaperLib.Optimization.pwlEval_snd_eq_of_strictMono`, `PaperLib.Optimization.isOnPwlGraph_snd_eq_of_strictMono`).
- **Non-vacuity and LP-relaxation sharpness witnesses**: concrete `Fin 3` witnesses on a nonconvex tent function with breakpoints `[0, 1, 2]` and values `[0, 2, 0]` showing that `(1, 2)` lies on the PWL graph and is realized by SOS2 weights, while `(1, 0)` is realized by the non-SOS2 convex combination `(1 / 2, 0, 1 / 2)` and does not lie on the PWL graph.

**Main declarations**

- `PaperLib.Optimization.IsSos2`, `PaperLib.Optimization.isSos2_def`, `PaperLib.Optimization.isSos2_iff`, `PaperLib.Optimization.isSos2_iff_natAbs`, `PaperLib.Optimization.isSos2_iff_natAbs_le`, `PaperLib.Optimization.IsSos2.eq_zero_of_add_two_le`, `PaperLib.Optimization.IsSos2.eq_zero_of_ne_adj`, `PaperLib.Optimization.IsSos2.mono_support`, `PaperLib.Optimization.IsSos2.smul_nonneg`, `PaperLib.Optimization.isSos2_single`, `PaperLib.Optimization.isSos2_adjacentPair`, `PaperLib.Optimization.IsSos2.exists_adjacent_support`, `PaperLib.Optimization.isSos2_iff_exists_adjacent_support`, `PaperLib.Optimization.IsSos2.ncard_support_le_two`.
- `PaperLib.Optimization.pwlEval`, `PaperLib.Optimization.pwlEval_def`, `PaperLib.Optimization.pwlEval_apply`, `PaperLib.Optimization.pwlEval_single`, `PaperLib.Optimization.pwlEval_adjacentPair`, `PaperLib.Optimization.IsOnPwlSegment`, `PaperLib.Optimization.isOnPwlSegment_def`, `PaperLib.Optimization.isOnPwlSegment_iff`, `PaperLib.Optimization.isOnPwlSegment_castSucc`, `PaperLib.Optimization.isOnPwlSegment_succ`, `PaperLib.Optimization.IsOnPwlGraph`, `PaperLib.Optimization.isOnPwlGraph_def`, `PaperLib.Optimization.isOnPwlGraph_iff`, `PaperLib.Optimization.isOnPwlGraph_breakpoint`, `PaperLib.Optimization.exists_isSos2_pwlEval_iff_isOnPwlGraph`, `PaperLib.Optimization.pwlEval_fst_mem_Icc`, `PaperLib.Optimization.isOnPwlGraph_fst_mem_Icc`, `PaperLib.Optimization.pwlEval_snd_eq_of_strictMono`, `PaperLib.Optimization.isOnPwlGraph_snd_eq_of_strictMono`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Beale & Forrest 1976](https://doi.org/10.1007/bf01580653), *Global optimization using special ordered sets*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Keha, de Farias & Nemhauser 2003](https://doi.org/10.1016/s0167-6377(03)00059-2), *Models for representing piecewise linear cost functions*


### SOS2 Index-Interval Branching and Coordinate Repair

`PaperLib.Optimization.IntegerProgramming.Sos2.Repair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/Sos2/Repair.lean) · 34 public theorems · 5 definitions · 851 lines

Flags: 1 formalization caveat

Reusable mixed-integer optimization infrastructure for index-interval restrictions, Beale–Tomlin overlapping branching partitions, and primal coordinate clipping with adjacent-segment barycentric weight repair for Special Ordered Sets of Type 2 (SOS2):

- **Index-interval support restrictions and Beale–Tomlin branching**: discrete interval support `PaperLib.Optimization.IsSupportedInInterval`, monotonicity (`PaperLib.Optimization.isSupportedInInterval_mono`), full-range containment (`PaperLib.Optimization.isSupportedInInterval_zero_self`), automatic SOS2 satisfaction on width-one intervals (`PaperLib.Optimization.isSos2_of_isSupportedInInterval_sub_le_one`), exact overlapping branching dichotomy (`PaperLib.Optimization.isSos2_and_interval_split_iff`), and straddling-segment counterexamples to disjoint splitting (`PaperLib.Optimization.straddling_not_isSupportedInInterval_disjoint_split`).
- **Coordinate clipping and adjacent-segment barycentric repair**: interval clipping `PaperLib.Optimization.clampToInterval` (`PaperLib.Optimization.clampToInterval_mem_Icc`, `PaperLib.Optimization.clampToInterval_eq_self`, `PaperLib.Optimization.clampToInterval_eq_left`, `PaperLib.Optimization.clampToInterval_eq_right`), canonical active-segment locator `PaperLib.Optimization.sos2RepairIndex` (`PaperLib.Optimization.sos2RepairIndex_spec`), barycentric weight reconstruction `PaperLib.Optimization.sos2RepairWeights` and point evaluation `PaperLib.Optimization.sos2RepairPoint` with nonnegativity (`PaperLib.Optimization.sos2RepairWeights_nonneg`), partition of unity (`PaperLib.Optimization.sum_sos2RepairWeights_eq_one`), interval support (`PaperLib.Optimization.isSupportedInInterval_sos2RepairWeights`), SOS2 feasibility (`PaperLib.Optimization.isSos2_sos2RepairWeights`), clipped-abscissa recovery (`PaperLib.Optimization.pwlEval_sos2RepairWeights_fst`), PWL graph membership (`PaperLib.Optimization.isOnPwlSegment_sos2RepairPoint`, `PaperLib.Optimization.isOnPwlGraph_sos2RepairPoint`), segment-choice invariance at interior breakpoints (`PaperLib.Optimization.sos2RepairWeights_eq_of_mem_segment`, `PaperLib.Optimization.pwlEval_sos2RepairWeights_eq_of_mem_segment`), and exact idempotence on already-SOS2 interval-feasible weight vectors (`PaperLib.Optimization.sos2RepairWeights_eq_of_isSos2`, `PaperLib.Optimization.pwlEval_sos2RepairWeights_eq_of_isSos2`).
- **Non-vacuity and sharpness witnesses**: concrete `Fin 3` witnesses on a three-breakpoint nonconvex tent function with breakpoints `[0, 1, 2]` and nodal values `[0, 1, 0]` illustrating coordinate clipping, interior breakpoint invariance, and idempotence.

**Main declarations**

- `PaperLib.Optimization.IsSupportedInInterval`, `PaperLib.Optimization.isSupportedInInterval_def`, `PaperLib.Optimization.isSupportedInInterval_iff`, `PaperLib.Optimization.isSupportedInInterval_mono`, `PaperLib.Optimization.isSupportedInInterval_zero_self`, `PaperLib.Optimization.isSupportedInInterval_adjacentPair`, `PaperLib.Optimization.pwlEval_fst_mem_Icc_of_isSupportedInInterval`, `PaperLib.Optimization.isSos2_of_isSupportedInInterval_sub_le_one`, `PaperLib.Optimization.isSos2_and_interval_split_iff`, `PaperLib.Optimization.straddling_not_isSupportedInInterval_disjoint_split`.
- `PaperLib.Optimization.clampToInterval`, `PaperLib.Optimization.clampToInterval_def`, `PaperLib.Optimization.clampToInterval_apply`, `PaperLib.Optimization.clampToInterval_mem_Icc`, `PaperLib.Optimization.clampToInterval_eq_self`, `PaperLib.Optimization.clampToInterval_eq_left`, `PaperLib.Optimization.clampToInterval_eq_right`, `PaperLib.Optimization.sos2RepairIndex`, `PaperLib.Optimization.sos2RepairIndex_spec`, `PaperLib.Optimization.sos2RepairIndex_eq_of_lt_of_le`, `PaperLib.Optimization.sos2RepairWeights`, `PaperLib.Optimization.sos2RepairWeights_def`, `PaperLib.Optimization.sos2RepairWeights_apply`, `PaperLib.Optimization.sos2RepairWeights_castSucc`, `PaperLib.Optimization.sos2RepairWeights_succ`, `PaperLib.Optimization.sos2RepairPoint`, `PaperLib.Optimization.sos2RepairPoint_def`, `PaperLib.Optimization.sos2RepairPoint_apply`, `PaperLib.Optimization.sos2RepairWeights_nonneg`, `PaperLib.Optimization.sum_sos2RepairWeights_eq_one`, `PaperLib.Optimization.isSupportedInInterval_sos2RepairWeights`, `PaperLib.Optimization.isSos2_sos2RepairWeights`, `PaperLib.Optimization.pwlEval_sos2RepairWeights_fst`, `PaperLib.Optimization.isOnPwlSegment_sos2RepairPoint`, `PaperLib.Optimization.isOnPwlGraph_sos2RepairPoint`, `PaperLib.Optimization.sos2RepairWeights_eq_of_mem_segment`, `PaperLib.Optimization.pwlEval_sos2RepairWeights_eq_of_mem_segment`, `PaperLib.Optimization.sos2RepairWeights_eq_of_isSos2`, `PaperLib.Optimization.pwlEval_sos2RepairWeights_eq_of_isSos2`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Beale & Forrest 1976](https://doi.org/10.1007/bf01580653), *Global optimization using special ordered sets*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Johnson & Padberg 1981](https://doi.org/10.1016/0167-6377(81)90019-5), *A note of the knapsack problem with special ordered sets*


### General Split-Disjunction Branch-and-Bound Trees for Mixed-Integer Programs

`PaperLib.Optimization.IntegerProgramming.SplitBranchBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SplitBranchBound.lean) · 29 public theorems · 8 definitions · 536 lines

This module formalizes general split-disjunction branch-and-bound trees over coordinate spaces `n → ℝ` with an arbitrary integer-constrained coordinate subset `J : Set n`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Recursive branch-and-bound trees `Optimization.SplitBranchTree n` whose internal nodes branch on general integer split disjunctions `(\pi^\top x \le \pi_0) \lor (\pi^\top x \ge \pi_0 + 1)` via `Optimization.splitLeft` and `Optimization.splitRight`, together with the injective embedding `Optimization.SplitBranchTree.toBranchCutTree` into the canonical `BranchCutTree` carrier over split labels `(n → ℤ) × ℤ`.
- Leaf count `Optimization.SplitBranchTree.leafCount`, total node count `Optimization.SplitBranchTree.nodeCount` (factored onto `BranchCutTree.nodeCount`), and the exact full-binary-tree identity `2 * T.leafCount - 1 = T.nodeCount`.
- Recursive leaf polyhedral regions `Optimization.SplitBranchTree.leafRegions T P` over finite coordinate types `[Fintype n]`, preserving convexity and closedness and covering all mixed-integer feasible points `P ∩ mixedIntPoints J` whenever every branching vector satisfies `Optimization.IsSplitVector J π`.
- Leaf fathoming validity `Optimization.SplitBranchTree.SolvesMILP` and the convexity-pigeonhole leaf and node lower bounds (`Optimization.SplitBranchTree.card_le_leafCount_of_solvesMILP`, `Optimization.SplitBranchTree.two_mul_card_sub_one_le_nodeCount_of_solvesMILP`): if a finite set `S` of mixed-integer feasible points has the property that every pair of distinct points `u ≠ v` in `S` admits an LP-feasible point `m ∈ P` agreeing with the midpoint of `u` and `v` on `J` whose objective is strictly below `optVal`, then every leaf region contains at most one element of `S`, so `S.card ≤ T.leafCount` and `2 * S.card - 1 ≤ T.nodeCount`.
- Nontrivial concrete `Fin 2 → ℝ` witness `Optimization.SplitBranchTree.finTwoExampleTree`: a 2-leaf split branch-and-bound tree solving a mixed-binary program on `[0, 1]²`.

**Main definitions**

- `Optimization.SplitBranchTree`: binary branch-and-bound tree parameterized by split disjunctions `(π, π₀)`.
- `Optimization.SplitBranchTree.toBranchCutTree`: injective embedding into `BranchCutTree` over split labels `(n → ℤ) × ℤ`.
- `Optimization.SplitBranchTree.leafCount`, `Optimization.SplitBranchTree.nodeCount`: leaf and total node counts of split branch-and-bound trees.
- `Optimization.SplitBranchTree.BranchingSupportedOn`: support of all branching split vectors inside the integer-constrained coordinate set `J`.
- `Optimization.SplitBranchTree.leafRegions`: list of leaf subproblem feasible regions generated by branching on `splitLeft` and `splitRight`.
- `Optimization.SplitBranchTree.SolvesMILP`: fathoming validity of a split branch-and-bound tree for a minimization MILP `(P, J, obj, optVal)`.
- `Optimization.SplitBranchTree.finTwoExampleTree`: concrete 2-leaf split branch-and-bound tree on `Fin 2 → ℝ`.

**Main results**

- `Optimization.SplitBranchTree.toBranchCutTree_injective`: injectivity of `toBranchCutTree`.
- `Optimization.SplitBranchTree.one_le_leafCount`, `Optimization.SplitBranchTree.one_le_nodeCount`, `Optimization.SplitBranchTree.two_mul_leafCount_sub_one_eq_nodeCount`, `Optimization.SplitBranchTree.leafCount_le_nodeCount`: structural leaf and node count relations.
- `Optimization.SplitBranchTree.branchingSupportedOn_univ`: universal branching support when all coordinates are integer-constrained.
- `Optimization.SplitBranchTree.length_leafRegions`, `Optimization.SplitBranchTree.convex_of_mem_leafRegions`, `Optimization.SplitBranchTree.isClosed_of_mem_leafRegions`, `Optimization.SplitBranchTree.inter_mixedIntPoints_subset_iUnion_leafRegions`: leaf region count, convexity, closedness, and mixed-integer coverage.
- `Optimization.SplitBranchTree.mem_of_midpoint_agreeOn_of_mem_leafRegions`, `Optimization.SplitBranchTree.card_le_leafCount_of_solvesMILP`, `Optimization.SplitBranchTree.two_mul_card_sub_one_le_nodeCount_of_solvesMILP`: midpoint agreement invariance and convexity-pigeonhole leaf and node lower bounds.
- `Optimization.SplitBranchTree.finTwoExampleTree_leafCount`, `Optimization.SplitBranchTree.finTwoExampleTree_solvesMILP`: concrete `Fin 2 → ℝ` solvability and leaf-count verification.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial theory*


