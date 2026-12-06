# Multiobjective

Area `PaperLib.Optimization.Multiobjective` of DeepMind's PaperLib: 48 modules, 2,619 public theorems, 347 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdjustableRobust` | 98 | Multiobjective Adjustable Robust Optimization (MARO) |
| `ApproximateProperEfficiency` | 58 | Approximate Proper Efficiency and Benson's Geometric Characterization |
| `AttainmentFunction` | 55 | Empirical Attainment Functions and Single-Objective Best-So-Far Trajectories |
| `Basic` | 116 | Multiobjective Optimization, Pareto Dominance, and Scalarization |
| `BiobjectiveContinuation` | 43 | Bi-Objective Continuation, $\lambda$-Singularities, and Crossing Formulas |
| `BiobjectiveGeometry` | 36 | Planar Pareto Ordering, Chord Slopes, and Sorted Extreme Frontier |
| `BiobjectiveSearch` | 35 | Biobjective Dichotomic Search Algorithm and Completeness |
| `Domination` | 42 | Domination Property, Ideal Points, Upper Setless Order, and Robust Counterparts |
| `EpsilonConstraint` | 42 | Epsilon-Constraint Scalarization and Non-Convex Completeness |
| `ExternalStability` | 29 | Ehrgott's External Stability Theorem and Ideal Points on Compact Sets |
| `ExtremeSupported` | 87 | Extreme Supported Nondominated Points and Lower Convex Hull Representation |
| `Hypervolume` | 83 | Hypervolume Indicator and Min–Max Criterion Scaling |
| `HypervolumeIndicator` | 90 | Non-Dominated Sorting and the Hypervolume Indicator |
| `IntervalOrder` | 46 | Closed Bounded Intervals, Interval Arithmetic, and Lower-Upper Pareto Orders |
| `JacobianDescent` | 66 | Jacobian Descent and Unconflicting Projection of Gradients (UPGrad) |
| `KuhnTucker` | 45 | Inequality-Constrained Multiobjective Kuhn–Tucker Optimality |
| `Lexicographic` | 88 | Lexicographic Optimization, Non-Archimedean Scalarization, and Big-M Equivalence |
| `LexicographicCone` | 70 | Lexicographic Cones, Induced Lexicographic Orders, and Cone-Ordered Biobjective Efficiency |
| `LexicographicMax` | 40 | Lexicographic Maximization, Sorting Order, and Algorithmic Stability |
| `LexminAttainment` | 14 | Order-Statistic Characterization and Unique Lexmin Attainment |
| `LexminOrder` | 39 | Weighted Lexicographic Minimax Order and Midpoint Improvement |
| `Linear/ExtremePoints` | 27 | Compactness Existence and Extreme-Point Efficiency in Multiobjective Linear Optimization |
| `Linear/Scalarization` | 43 | Pareto Maximization and Evans–Steuer Positive Scalarization on Polyhedra |
| `LocalCriticality` | 72 | Local Pareto Efficiency, Pareto Criticality, and Chebyshev Scalarization |
| `LowerConvexBoundary` | 22 | Piecewise-Linear Lower Convex Boundary and Weighted-Sum Classification |
| `MeritFunction` | 35 | Extended-Real Multiobjective Merit Function `u₀` and Convex Criticality |
| `MinimalDomination` | 13 | Cone-Minimal Sets and Jahn's Domination Property |
| `NonDominatedSorting` | 73 | Non-Dominated Sorting, Crowding Distance, and Environmental Selection |
| `NonsmoothCriticality` | 19 | Nonsmooth Clarke Pareto Criticality and Multiobjective KKT Necessity |
| `OutcomeEpigraph` | 36 | Outcome Epigraphs, Normal Sets, and Boundary Attainment in Multiobjective Optimization |
| `PolynomialRecession` | 61 | Polynomial Recession, Euclidean Coefficient Spaces, and Sequential Asymptotic Cones |
| `ProperEfficiency` | 49 | Proper Efficiency, Weighted-Sum Scalarization, and Convex Alternatives |
| `ReferencePoint/Basic` | 79 | Reference Point Goal Programming and Signed Achievement Scalarization |
| `ReferencePoint/MaxScenario` | 80 | Maximization Reference Point Goal Programming and Scenario Attainment |
| `ReferencePointNiching` | 33 | Reference-Point Niching and NSGA-III Environmental Selection |
| `RobustWeightedSum` | 88 | Box-Simplex Weight Uncertainty and Robust Weighted-Sum Scalarization |
| `SetInvariance` | 31 | Singleton Reductions, External-Stability Invariance, and Separation of Set Relations |
| `SetOrder` | 85 | Cone Orders, Kuroiwa Set Relations, and Scalar Extended-Real Characterizations |
| `SetPreorders` | 87 | Kuroiwa–Eichfelder Set-Optimization Preorders and Cone Characterizations |
| `ShiftedWeightedConstraint` | 51 | Reference-Shifted Weighted-Constraint Scalarization and Pareto Filtering |
| `SimplexRatioTransport` | 13 | Open Probability Simplex and Hausdorff-Negligible Ratio Charts |
| `Simplicial` | 70 | Simplicial Multiobjective Optimization and the Hamada–Ichiki Theorem |
| `SteepestDescent` | 37 | Multiobjective Steepest Descent (MGDA), Primal-Dual Geometry, and Convergence |
| `StrictEfficiency` | 50 | Strict Pareto Efficiency, Maximizing Nondominance, and Ordering Cones |
| `StrictSetOrder` | 33 | Strict Lower Set Order, Weakly Minimal Cone Elements, and Compact Domination |
| `Topsis` | 101 | TOPSIS Multi-Criteria Selection on Pareto Fronts |
| `TradeoffInvariance` | 53 | Trade-Off Invariance Principle for Regularized Functionals |
| `WeightedConstraint` | 56 | Weighted-Constraint Scalarization |

### Multiobjective Adjustable Robust Optimization (MARO)

`PaperLib.Optimization.Multiobjective.AdjustableRobust` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/AdjustableRobust.lean) · 98 public theorems · 33 definitions · 976 lines

Flags: 3 formalization caveats

This module develops foundational structures and order-theoretic properties for multiobjective adjustable robust optimization (MARO) over arbitrary here-and-now decision spaces `X`, wait-and-see recourse spaces `Y`, uncertainty spaces `U`, objective index types `ι`, and inequality constraint index types `κ`, together with reference box and ellipsoid scenario discretizations:

- **Program carrier and equality-constraint embedding**: `Multiobjective.AdjustableRobustProgram` and `Multiobjective.AdjustableRobustProgram.ofEqConstraints`, embedding equality constraints `h(x, y, u) = 0` alongside inequality constraints `g(x, y, u) ≤ 0`.
- **Scenario-specific and nominal problems**: feasible sets, objectives, Pareto and weak Pareto efficiency, and Pareto fronts for fixed scenarios `u : U` and the nominal scenario `P.nominal`.
- **Continuous MARO**: scenario-wise wait-and-see feasibility `wsvFeasibleAt`, policy feasibility `maroPolicyFeasibleOn`, policy worst-case objective `maroPolicyObjOn`, tri-level coordinatewise minimax objective `maroMinimaxObjOn`, monotonicity, dominance `maroMinimaxObjOn ≤ maroPolicyObjOn`, exact equality under common recourse minimizers and in the single-objective regime `[Unique ι]`, and upper-image bounds for parametric decision-rule ansätze specialized to `PaperLib.Optimization.affineDecisionRule`.
- **Discretized replicated MARO**: finite-scenario replicated formulation over `S : Finset U` in both functional policy (`X × (U → Y)`) and finite tuple (`X × (↥S → Y)`) representations, exact efficiency equivalence via `restrictToTuple`, and upper-image/scenario lower bounds.
- **Static MRO embedding and HNV-only criteria**: embedding of non-adjustable multiobjective robust optimization (`mroFeasibleOn`, `mroReplicatedObj`, `mroToMaro`) into MARO with upper-image inclusion `upperImage_mro_subset_maro`, and scenario-invariance for here-and-now-only criteria (`IsHnvOnlyCriterion`).
- **Reference scenario discretizations**: `Optimization.boxRefDiscretization` (3-level grid per coordinate) and `Optimization.ellipsoidRefDiscretization` (center, coordinate piercing points, and space-diagonal piercing points), with inclusion in `PaperLib.Optimization.boxUncertaintySet` and `PaperLib.Optimization.ellipsoidUncertaintySet`.

**Public declarations** (extracted from source; the module docstring lists none)

`AdjustableRobustProgram`, `wsvFeasibleAt`, `wsvFeasibleAt_def`, `mem_wsvFeasibleAt_iff`, `ofEqConstraints`, `ofEqConstraints_hnvSet`, `ofEqConstraints_wsvSet`, `ofEqConstraints_uncertaintySet`, `ofEqConstraints_nominal`, `ofEqConstraints_obj`, `ofEqConstraints_constraint_inl`, `ofEqConstraints_constraint_inr_inl`, `ofEqConstraints_constraint_inr_inr`, `mem_wsvFeasibleAt_ofEqConstraints_iff`, `scenarioFeasibleSet`, `scenarioFeasibleSet_def`, `mem_scenarioFeasibleSet_iff`, `mem_scenarioFeasibleSet_iff_wsvFeasibleAt`, `scenarioObj`, `scenarioObj_def`, `scenarioObj_apply`, `nominalFeasibleSet`, `nominalFeasibleSet_def`, `mem_nominalFeasibleSet_iff`, `nominalObj`, `nominalObj_def`, `nominalObj_apply`, `IsScenarioEfficient`, `isScenarioEfficient_def`, `isScenarioEfficient_iff`, `IsScenarioWeaklyEfficient`, `isScenarioWeaklyEfficient_def`, `isScenarioWeaklyEfficient_iff`, `scenarioParetoFront`, `scenarioParetoFront_def`, `mem_scenarioParetoFront_iff`, `IsNominalEfficient`, `isNominalEfficient_def`, `isNominalEfficient_iff`, `IsNominalWeaklyEfficient` …

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Ehrgott, Ide & Schöbel 2014](https://doi.org/10.1016/j.ejor.2014.03.013), *Minmax robustness for multi-objective optimization problems*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*


### Approximate Proper Efficiency and Benson's Geometric Characterization

`PaperLib.Optimization.Multiobjective.ApproximateProperEfficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/ApproximateProperEfficiency.lean) · 58 public theorems · 5 definitions · 1,162 lines

This module develops approximate efficiency and approximate proper efficiency for multiobjective optimization problems, together with radial-conic and closed-conic characterizations:

- **Radial conic hull**: `radialCone D`, closure identification `closure_radialCone_eq_projectedCone`, basic cone properties (`subset_radialCone`, `zero_mem_radialCone`, `smul_mem_radialCone`, `radialCone_mono`, `convex_radialCone`), identification with `PointedCone.hull ℝ D` on nonempty convex sets (`radialCone_eq_pointedCone_hull_of_convex`, `projectedCone_eq_closure_pointedCone_of_convex`), and closedness criteria (`radialCone_eq_projectedCone_of_isClosed`, `isClosed_radialCone_of_isCompact`).
- **Cone preorder and `e`-efficiency**: `ConeLE`, preorder properties (`coneLE_refl`, `coneLE_trans`, `coneLE_antisymm_of_isSalient`), approximate efficiency `IsApproxEfficient`, subset restriction, and coordinatewise specializations to `ProperCone.nonnegOrthant ι` on `EuclideanSpace ℝ ι` (`coneLE_nonnegOrthant_iff`, `isApproxEfficient_nonnegOrthant_iff`, `isApproxEfficient_zero_nonnegOrthant_iff`).
- **Radial-cone characterizations of `e`-efficiency**: `isApproxEfficient_iff_radialCone_inter_neg_eq_singleton`, `radialCone_add_inter_neg_eq_singleton_iff`, and `isApproxEfficient_iff_radialCone_add_inter_neg_eq_singleton`.
- **Approximate Geoffrion proper efficiency**: `IsApproxGeoffrionProperlyEfficient`, quotient trade-off characterization `isApproxGeoffrionProperlyEfficient_iff_div`, subset restriction, exact collapse at `ε = 0` (`isApproxGeoffrionProperlyEfficient_zero_iff`), and trade-off ratio unboundedness (`not_isApproxGeoffrionProperlyEfficient_iff`).
- **Closed conic hull invariance and Benson–Geoffrion characterization**: `projectedCone_add_inter_neg_eq_singleton_iff` for salient proper cones in finite-dimensional normed spaces, general `e`-Benson proper efficiency `IsBensonApproxProperlyEfficient`, its specialization to `ProperCone.nonnegOrthant ι`, and the unconditional finite-dimensional equivalence `isApproxGeoffrionProperlyEfficient_iff_isBensonApproxProperlyEfficient`.
- **Concrete witnesses on `EuclideanSpace ℝ (Fin 2)`**: a non-degenerate positive witness and a half-plane separation witness showing `!₂[0, 0]` is `IsApproxEfficient` for `ε = !₂[1, 0]` yet fails both `IsBensonApproxProperlyEfficient` and `IsApproxGeoffrionProperlyEfficient`.

**Main declarations**

- `Multiobjective.radialCone`, `Multiobjective.closure_radialCone_eq_projectedCone`, `Multiobjective.radialCone_eq_pointedCone_hull_of_convex`, `Multiobjective.projectedCone_eq_closure_pointedCone_of_convex`, `Multiobjective.radialCone_eq_projectedCone_of_isClosed`.
- `Multiobjective.ConeLE`, `Multiobjective.IsApproxEfficient`, `Multiobjective.coneLE_nonnegOrthant_iff`, `Multiobjective.isApproxEfficient_nonnegOrthant_iff`, `Multiobjective.isApproxEfficient_zero_nonnegOrthant_iff`.
- `Multiobjective.isApproxEfficient_iff_radialCone_inter_neg_eq_singleton`, `Multiobjective.radialCone_add_inter_neg_eq_singleton_iff`, `Multiobjective.isApproxEfficient_iff_radialCone_add_inter_neg_eq_singleton`.
- `Multiobjective.IsApproxGeoffrionProperlyEfficient`, `Multiobjective.isApproxGeoffrionProperlyEfficient_iff_div`, `Multiobjective.isApproxGeoffrionProperlyEfficient_zero_iff`, `Multiobjective.not_isApproxGeoffrionProperlyEfficient_iff`.
- `Multiobjective.projectedCone_add_inter_neg_eq_singleton_iff`, `Multiobjective.IsBensonApproxProperlyEfficient`, `Multiobjective.IsBensonApproxProperlyEfficient.isApproxEfficient`, `Multiobjective.isBensonApproxProperlyEfficient_iff_projectedCone_sub_inter_neg_eq_singleton`, `Multiobjective.isApproxGeoffrionProperlyEfficient_iff_isBensonApproxProperlyEfficient`, `Multiobjective.isBensonApproxProperlyEfficient_zero_nonnegOrthant_iff`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Luc 1989](https://doi.org/10.1007/978-3-642-50280-4), *Theory of Vector Optimization*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*


### Empirical Attainment Functions and Single-Objective Best-So-Far Trajectories

`PaperLib.Optimization.Multiobjective.AttainmentFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/AttainmentFunction.lean) · 55 public theorems · 6 definitions · 678 lines

This module develops order-theoretic attainment predicates, first-order and second-order empirical attainment functions (EAFs) over arbitrary preorders, Pareto-minimal archive invariance, dominated-region bridges on `ι → ℝ`, and single-objective best-so-far trajectory graphs on `ℝ × ℝ` in `namespace PaperLib.Optimization.Multiobjective`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.Multiobjective.Attains`: order-theoretic attainment `∃ s ∈ S, s ≤ y` over an arbitrary preorder `[Preorder α]`.
- `PaperLib.Optimization.Multiobjective.empiricalAttainment`: first-order empirical attainment function giving the fraction of runs in a finite index type `κ` attaining a target `y`.
- `PaperLib.Optimization.Multiobjective.secondOrderAttainment`: second-order empirical attainment function measuring the fraction of runs jointly attaining targets `y₁` and `y₂`.
- `PaperLib.Optimization.Multiobjective.bestSoFar`: running minimum objective value over the first `t` evaluations (`1 ≤ t`) of a 0-indexed sequence `v : ℕ → ℝ` (`0` at `t = 0`).
- `PaperLib.Optimization.Multiobjective.trajectoryGraph`: two-dimensional runtime-quality trace `{(t, bestSoFar v t) | 1 ≤ t ≤ tMax}` in `ℝ × ℝ`.

**Main results**

- `PaperLib.Optimization.Multiobjective.Attains.mono`, `PaperLib.Optimization.Multiobjective.Attains.of_subset`, `PaperLib.Optimization.Multiobjective.attains_paretoMinimalFinset_iff`, `PaperLib.Optimization.Multiobjective.attains_image_orderEmbedding_iff`, `PaperLib.Optimization.Multiobjective.mem_dominatedRegion_iff_attains`: monotonicity, Pareto-minimal archive invariance, order-embedding invariance, and bridge to `PaperLib.Optimization.Multiobjective.dominatedRegion` on `ι → ℝ`.
- `PaperLib.Optimization.Multiobjective.empiricalAttainment_nonneg`, `PaperLib.Optimization.Multiobjective.empiricalAttainment_le_one`, `PaperLib.Optimization.Multiobjective.empiricalAttainment_mono`, `PaperLib.Optimization.Multiobjective.empiricalAttainment_mono_subset`, `PaperLib.Optimization.Multiobjective.empiricalAttainment_paretoMinimalFinset`, `PaperLib.Optimization.Multiobjective.empiricalAttainment_comp_equiv`, `PaperLib.Optimization.Multiobjective.empiricalAttainment_eq_zero_iff`, `PaperLib.Optimization.Multiobjective.empiricalAttainment_pos_iff`, `PaperLib.Optimization.Multiobjective.empiricalAttainment_eq_one_iff`: `[0, 1]` bounds, target and subset monotonicity, Pareto-minimal invariance, re-indexing invariance, and boundary characterizations of the first-order EAF.
- `PaperLib.Optimization.Multiobjective.secondOrderAttainment_nonneg`, `PaperLib.Optimization.Multiobjective.secondOrderAttainment_le_min`, `PaperLib.Optimization.Multiobjective.secondOrderAttainment_mono`, `PaperLib.Optimization.Multiobjective.secondOrderAttainment_comm`, `PaperLib.Optimization.Multiobjective.secondOrderAttainment_paretoMinimalFinset`: nonnegativity, marginal minimum upper bound, symmetry, monotonicity, and archive invariance of the second-order EAF.
- `PaperLib.Optimization.Multiobjective.bestSoFar_succ`, `PaperLib.Optimization.Multiobjective.le_bestSoFar_iff`, `PaperLib.Optimization.Multiobjective.bestSoFar_antitone`, `PaperLib.Optimization.Multiobjective.attains_trajectoryGraph_iff`, `PaperLib.Optimization.Multiobjective.empiricalAttainment_trajectoryGraph`: running-minimum recurrence, antitonicity, and exact reduction of single-objective best-so-far curves to two-dimensional empirical attainment.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Multiobjective Optimization, Pareto Dominance, and Scalarization

`PaperLib.Optimization.Multiobjective.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/Basic.lean) · 116 public theorems · 6 definitions · 889 lines

Flags: 1 formalization caveat

This module develops order-theoretic Pareto dominance, weighted-sum and normalized weighted-sum scalarization over `ℝ`, comonotone objective alignment, and separating witnesses over a decision space `U`, feasible set `S : Set U`, criterion index type `ι`, and objective map `J : U → ι → α`:

- **Order-theoretic Pareto dominance**: `StronglyDominates`, `IsEfficient`, and `IsWeaklyEfficient` over `[LT α]` / `[Preorder α]`, partial-order and linear-order characterizations, `IsEfficient.isWeaklyEfficient` (`[Nonempty ι]`), single-coordinate weak efficiency (`isWeaklyEfficient_of_isMinOn_coord`), pullback/image/order-embedding/index-bijection invariance, and collapse to scalar `IsMinOn` on `[Subsingleton ι]` and `[Unique ι]`.
- **Weighted-sum and normalized weighted-sum scalarization (`[Fintype ι]`)**: `weightedObj`, `normalizedWeightedObj`, algebraic linearity and positive-scalar rescaling invariance (`0 < c`), dominance strict monotonicity, Pareto efficiency under positive weights or nonnegative unique minimizers, and weak efficiency under nonnegative nonzero weights.
- **Coordinatewise and comonotone alignment**: `IsComonotoneOn` relative to a reference index `i₀`, monotone and nonnegative affine sufficiency, and simultaneous minimization of all nonnegative scalarizations together with `IsEfficient`.
- **Separating witnesses and sharpness counterexamples**: strictly nonzero witnesses on `Fin 2 → ℝ` and `ℝ` separating `IsWeaklyEfficient` from `IsEfficient`, an explicit non-scalarizable Pareto optimum on `{(1, 5), (5, 1), (4, 4)}`, positive and negative witnesses for all predicates, and an `ι = Empty` counterexample showing sharpness of `[Nonempty ι]`.

**Main declarations**

- `Multiobjective.StronglyDominates`, `Multiobjective.IsEfficient`, `Multiobjective.IsWeaklyEfficient`, `Multiobjective.IsEfficient.isWeaklyEfficient`, `Multiobjective.isEfficient_preimage_iff`, `Multiobjective.isEfficient_iff_mem_and_isMinOn_unique`.
- `Multiobjective.weightedObj`, `Multiobjective.normalizedWeightedObj`, `Multiobjective.normalizedWeightedObj_eq_weightedObj`, `Multiobjective.isEfficient_of_isMinOn_weightedObj`, `Multiobjective.isWeaklyEfficient_of_isMinOn_weightedObj`, `Multiobjective.isEfficient_of_unique_isMinOn_weightedObj`, `Multiobjective.isEfficient_of_isMinOn_normalizedWeightedObj`, `Multiobjective.isWeaklyEfficient_of_isMinOn_normalizedWeightedObj`.
- `Multiobjective.IsComonotoneOn`, `Multiobjective.isEfficient_of_forall_isMinOn`, `Multiobjective.IsComonotoneOn.isEfficient`, `Multiobjective.IsComonotoneOn.isMinOn_weightedObj`, `Multiobjective.IsComonotoneOn.isMinOn_normalizedWeightedObj`.
- `Multiobjective.exists_isWeaklyEfficient_not_isEfficient`, `Multiobjective.isEfficient_nonscalarizable_fin_two`, `Multiobjective.not_isMinOn_weightedObj_nonscalarizable_fin_two`, `Multiobjective.exists_isEfficient_not_isWeaklyEfficient_empty`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Luc 1989](https://doi.org/10.1007/978-3-642-50280-4), *Theory of Vector Optimization*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*


### Bi-Objective Continuation, $\lambda$-Singularities, and Crossing Formulas

`PaperLib.Optimization.Multiobjective.BiobjectiveContinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/BiobjectiveContinuation.lean) · 43 public theorems · 6 definitions · 1,009 lines

This module formalizes weighted-sum continuation for bi-objective optimization, same-sign gap obstructions, equal-derivative singularities at infinity, implicit branch differentiation with angular tangent regularization, and in-situ infinity-crossing asymptotics.

**Main declarations**

- `PaperLib.Multiobjective.biobjWeight`, `PaperLib.Multiobjective.biobjScalarized`, `PaperLib.Multiobjective.biobjScalarized_eq_weightedObj`, `PaperLib.Multiobjective.biobjStationary`, `PaperLib.Multiobjective.biobjStationary_iff_gradient`, `PaperLib.Multiobjective.biobjCriticalManifold`, `PaperLib.Multiobjective.biobjAngularStationary`, `PaperLib.Multiobjective.biobjAngularStationary_iff_biobjStationary_tan`, `PaperLib.Multiobjective.biobjAngularStationary_iff_fderiv_eq`, `PaperLib.Multiobjective.biobjCritical_iff_isParetoCritical`, `PaperLib.Multiobjective.IsLocallyWeaklyEfficient.exists_mem_Icc_biobjStationary`, `PaperLib.Multiobjective.IsEfficient.exists_mem_Icc_biobjStationary`, `PaperLib.Multiobjective.exists_biobjStationary_Icc_not_isEfficient`, `PaperLib.Multiobjective.biobjStationary_real_iff`, `PaperLib.Multiobjective.biobjStationary_real_collinear`, `PaperLib.Multiobjective.biobjStationary_real_eq_div`, `PaperLib.Multiobjective.not_mem_Icc_of_mul_pos`, `PaperLib.Multiobjective.not_isLocallyWeaklyEfficient_of_deriv_mul_pos`, `PaperLib.Multiobjective.not_exists_biobjStationary_of_deriv_eq_ne_zero`, `PaperLib.Multiobjective.tendsto_abs_div_sub_atTop`, `PaperLib.Multiobjective.exists_implicit_biobjBranch_lambda`, `PaperLib.Multiobjective.tendsto_sq_mul_inv_deriv_of_tendsto_cocompact`, `PaperLib.Multiobjective.tendsto_angular_cancellation_ratio`, `PaperLib.Multiobjective.exists_implicit_biobjBranch_theta`, `PaperLib.Multiobjective.exists_implicit_theta_of_deriv_ne_zero`, `PaperLib.Multiobjective.exists_contDiffAt_theta_of_deriv_ne_zero`, `PaperLib.Multiobjective.singularitySlope`, `PaperLib.Multiobjective.tendsto_asymptotic_lambda`, `PaperLib.Multiobjective.hasDerivAt_inv_lambda_rescaled`, `PaperLib.Multiobjective.reflection_inv_linear`.

**Literature-linked results**

- *theorem, close match* — Proves same-sign derivative obstructions to weak efficiency, implicit continuation branches in weight and angular coordinates, asymptotic singularity limits, and explicit crossing witnesses. (6 declarations; Miettinen 1998; Das & Dennis 1998; Fliege & Svaiter 2000; Allgower & Georg 2003)

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Allgower & Georg 2003](https://doi.org/10.1137/1.9780898719154), *Introduction to Numerical Continuation Methods*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Das & Dennis 1998](https://doi.org/10.1137/s1052623496307510), *Normal-Boundary Intersection: A New Method for Generating the Pareto Surface in Nonlinear Multicriteria Optimization Problems*; [Fliege & Svaiter 2000](https://doi.org/10.1007/s001860000043), *Steepest descent methods for multicriteria optimization*


### Planar Pareto Ordering, Chord Slopes, and Sorted Extreme Frontier

`PaperLib.Optimization.Multiobjective.BiobjectiveGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/BiobjectiveGeometry.lean) · 36 public theorems · 3 definitions · 710 lines

Flags: 1 formalization caveat

This module develops the foundational planar geometry for biobjective dichotomic search on objective images `Y : Set (Fin 2 → ℝ)`:

- **Opposite Pareto coordinate ordering**: strict first-coordinate vs reverse second-coordinate order on `paretoFrontSet Y`, coordinate injectivity, and Pareto trichotomy.
- **Chord normal weights and edge slopes**: `chordNormal yl yr` (`![yl 1 - yr 1, yr 0 - yl 0]`) and `edgeSlope u v` (`(u 1 - v 1) / (v 0 - u 0)`), equality at endpoints, strict positivity, and equivalence between slope comparisons and `chordNormal` inner-product comparisons.
- **Strict interiority of dichotomic split points**: any positively weighted minimizer strictly improving on a supported Pareto chord lies in `supportedNondominatedSet Y` and strictly inside the open coordinate box `(yl 0, yr 0) × (yr 1, yl 1)`.
- **Sorted finite Pareto enumerations and edge slopes**: `exists_strictMono_enum_of_subset_paretoFrontSet`, `sortedESN`, finite convex-hull representation `mem_convexHull_range_iff_exists_fin`, lexicographic boundary uniqueness (`isLexMinLeft_e_zero`, `isLexMinRight_e_last`), strictly decreasing edge slopes along sorted extreme supported points (`edgeSlope_strictAnti`), and consecutive weighted-sum difference identity (`weighted_diff_eq_slope_diff`).

**Main declarations**

- `Multiobjective.pareto_lt_fst_iff_gt_snd`, `Multiobjective.pareto_fst_inj`, `Multiobjective.pareto_snd_inj`, `Multiobjective.pareto_trichotomy`.
- `Multiobjective.chordNormal`, `Multiobjective.edgeSlope`, `Multiobjective.edgeSlope_lt_iff_chordNormal_dot_lt`, `Multiobjective.strict_split_between_of_isMinOn`.
- `Multiobjective.exists_strictMono_enum_of_subset_paretoFrontSet`, `Multiobjective.sortedESN`, `Multiobjective.sortedESN_range`, `Multiobjective.sortedESN_strictMono_fst`, `Multiobjective.sortedESN_strictAnti_snd`, `Multiobjective.mem_convexHull_range_iff_exists_fin`, `Multiobjective.isLexMinLeft_e_zero`, `Multiobjective.isLexMinRight_e_last`, `Multiobjective.edgeSlope_step_lt`, `Multiobjective.edgeSlope_strictAnti`, `Multiobjective.weighted_diff_eq_slope_diff`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Evans & Steuer 1973](https://doi.org/10.1007/bf01580111), *A revised simplex method for linear multiple objective programs*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*


### Biobjective Dichotomic Search Algorithm and Completeness

`PaperLib.Optimization.Multiobjective.BiobjectiveSearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/BiobjectiveSearch.lean) · 35 public theorems · 6 definitions · 1,269 lines

Formalization of the biobjective dichotomic search (Aneja--Nair) algorithm on planar image sets `Y := J '' S ⊆ Fin 2 → ℝ`, covering lexicographic boundary minima (`IsLexMinLeft`, `IsLexMinRight`), the collinear-corner filter (`dichotomicCornerFilter`), queue transition predicates (`IsDichotomicInit`, `IsDichotomicStep`, `IsDichotomicRun`), correctness and complexity bounds (`dichotomicSearch_correctness_of_convexHull`, `dichotomicSearch_correctness`, `exists_dichotomicRun`), and a worked 5-point witness (`dichotomicSearch_fourPoint_midpoint_witness`).

**Main declarations**

- `Multiobjective.IsLexMinLeft`, `Multiobjective.IsLexMinRight`, `Multiobjective.exists_isLexMinLeft_of_isCompact`, `Multiobjective.exists_isLexMinRight_of_isCompact`.
- `Multiobjective.dichotomicCornerFilter`, `Multiobjective.dichotomicCornerFilter_eq_esn`.
- `Multiobjective.IsDichotomicInit`, `Multiobjective.IsDichotomicStep`, `Multiobjective.IsDichotomicRun`.
- `Multiobjective.dichotomicSearch_correctness_of_convexHull`, `Multiobjective.dichotomicSearch_correctness`, `Multiobjective.exists_dichotomicRun`, `Multiobjective.exists_dichotomicRun_from_init`, `Multiobjective.dichotomicSearch_fourPoint_midpoint_witness`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Evans & Steuer 1973](https://doi.org/10.1007/bf01580111), *A revised simplex method for linear multiple objective programs*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*


### Domination Property, Ideal Points, Upper Setless Order, and Robust Counterparts

`PaperLib.Optimization.Multiobjective.Domination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/Domination.lean) · 42 public theorems · 4 definitions · 576 lines

Flags: 1 formalization caveat

This module develops Henig's domination property, existence of ideal points, the upper setless preorder on objective sets, and the point-based minmax robust objective `robustObj` over a decision space `U`, uncertainty space `Ξ`, criterion index type `ι`, feasible set `S : Set U`, and uncertainty set `Uset : Set Ξ`:

- **Core predicates and robust objective**: `HasDominationProperty`, `HasIdealPoint`, `UpperSetlessLe` (reflexivity, transitivity, subset monotonicity), and `robustObj` with guarded monotonicity `robustObj_le_of_subset` and supremum characterization lemmas.
- **Henig's domination and ideal-point theorems**: finite and compact–continuous existence theorems (`hasIdealPoint_of_finite`, `hasDominationProperty_of_finite`, `hasIdealPoint_of_isCompact`, `hasDominationProperty_of_isCompact`).
- **Robust multiobjective continuity, domination, and setless bounds**: continuity of `robustObj` for finite or compact uncertainty sets (`continuousOn_robustObj_of_finite`, `continuousOn_robustObj_of_isCompact`), worst-case scenario attainment (`exists_eq_robustObj_of_isCompact`, `exists_eq_robustObj_of_finite`), all four finite/compact regimes for `HasDominationProperty` and `HasIdealPoint` of `robustObj f Uset`, and the two-sided optimization–pessimization upper setless bounds `upperSetlessLe_robustObj_bounds`.
- **Nontrivial `Fin 2 → ℝ` witnesses and sharpness**: positive witnesses on `[0, 1] × [0, 1]` and a negative/sharpness witness on `Set.Ioc (0 : ℝ) 1` failing both `HasDominationProperty` and `HasIdealPoint`.

**Main declarations**

- `Multiobjective.HasDominationProperty`, `Multiobjective.HasIdealPoint`, `Multiobjective.UpperSetlessLe`, `Multiobjective.robustObj`, `Multiobjective.robustObj_le_of_subset`.
- `Multiobjective.hasIdealPoint_of_finite`, `Multiobjective.hasDominationProperty_of_finite`, `Multiobjective.hasIdealPoint_of_isCompact`, `Multiobjective.hasDominationProperty_of_isCompact`.
- `Multiobjective.continuousOn_robustObj_of_finite`, `Multiobjective.continuousOn_robustObj_of_isCompact`, `Multiobjective.exists_eq_robustObj_of_isCompact`, `Multiobjective.exists_eq_robustObj_of_finite`, `Multiobjective.hasDominationProperty_robustObj_of_isCompact_isCompact`, `Multiobjective.hasIdealPoint_robustObj_of_isCompact_isCompact`, `Multiobjective.hasDominationProperty_robustObj_of_finite_isCompact`, `Multiobjective.hasIdealPoint_robustObj_of_finite_isCompact`, `Multiobjective.hasDominationProperty_robustObj_of_isCompact_finite`, `Multiobjective.hasIdealPoint_robustObj_of_isCompact_finite`, `Multiobjective.hasDominationProperty_robustObj_of_finite_finite`, `Multiobjective.hasIdealPoint_robustObj_of_finite_finite`, `Multiobjective.upperSetlessLe_robustObj_bounds`.
- `Multiobjective.hasDominationProperty_unitSquare_witness`, `Multiobjective.hasIdealPoint_unitSquare_witness`, `Multiobjective.upperSetlessLe_unitSquare_witness`, `Multiobjective.not_hasDominationProperty_Ioc_witness`, `Multiobjective.not_hasIdealPoint_Ioc_witness`.

**Sources**: [Luc 1989](https://doi.org/10.1007/978-3-642-50280-4), *Theory of Vector Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Ehrgott, Ide & Schöbel 2014](https://doi.org/10.1016/j.ejor.2014.03.013), *Minmax robustness for multi-objective optimization problems*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*


### Epsilon-Constraint Scalarization and Non-Convex Completeness

`PaperLib.Optimization.Multiobjective.EpsilonConstraint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/EpsilonConstraint.lean) · 42 public theorems · 1 definitions · 647 lines

This module develops Haimes–Lasdon–Wismer $\varepsilon$-constraint scalarization and Miettinen's non-convex completeness theory for multiobjective optimization over a decision space `U`, feasible set `S : Set U`, criterion index type `ι`, and objective map `J : U → ι → α`:

- **$\varepsilon$-constraint feasible sets**: `epsilonConstraintSet S J i₀ ε`, defined as `{u ∈ S | ∀ i, i ≠ i₀ → J u i ≤ ε i}`, together with feasibility inclusion, threshold congruence and monotonicity, self-membership `uStar ∈ epsilonConstraintSet S J i₀ (J uStar)` over `[LE α] [Std.Refl (· ≤ ·)]`, downward objective heredity, single-objective collapse, and bi-objective `Fin 2` reductions at `i₀ = 0` and `i₀ = 1`.
- **Topological, convexity, and Weierstrass permanence**: preservation of `IsClosed` and `IsCompact` under continuous off-`i₀` objectives into `[ClosedIicTopology α]` (without separation axioms on `U`), preservation of `Convex 𝕜` under convex off-`i₀` objectives, and Weierstrass attainment of `ε`-constraint minimizers (`exists_isMinOn_epsilonConstraintSet`).
- **Pareto efficiency, tie-breaking, completeness, and value antitonicity**: equivalence of `IsEfficient` and `IsWeaklyEfficient` between `epsilonConstraintSet S J i₀ ε` and `S` at feasible points, weak Pareto efficiency of arbitrary `ε`-constraint minimizers, full Pareto efficiency under uniqueness, additive tie-breaking (`∑ i, J u i`), or bi-objective lexicographic tie-breaking, Miettinen's non-convex completeness characterizations over `[Preorder α]` and `[LinearOrder α]`, and guarded optimal-value antitonicity (`csInf_image_epsilonConstraintSet_anti`).
- **Non-convex recovery and separation witnesses**: unique `ε`-constraint recovery of the non-scalarizable Pareto point `![4, 4]` on `{(1, 5), (5, 1), (4, 4)} ⊆ Fin 2 → ℝ`, separation of `IsWeaklyEfficient` from `IsEfficient` under tied `ε`-constraint minimizers, and sharpness of `[LinearOrder α]` against non-linear partial orders in Miettinen completeness.

**Main declarations**

- All declarations below reside in `namespace PaperLib.Optimization.Multiobjective`:
- `epsilonConstraintSet`, `mem_epsilonConstraintSet_iff`, `epsilonConstraintSet_subset`, `mem_epsilonConstraintSet_self`, `epsilonConstraintSet_mono`, `epsilonConstraintSet_fin_two_zero`, `epsilonConstraintSet_fin_two_one`.
- `isClosed_epsilonConstraintSet`, `isCompact_epsilonConstraintSet`, `convex_epsilonConstraintSet`, `exists_isMinOn_epsilonConstraintSet`, `exists_isMinOn_epsilonConstraintSet_of_isCompact`.
- `isWeaklyEfficient_epsilonConstraintSet_iff`, `isEfficient_epsilonConstraintSet_iff`, `isWeaklyEfficient_of_isMinOn_epsilonConstraintSet`, `isEfficient_of_unique_isMinOn_epsilonConstraintSet`, `isEfficient_of_isMinOn_epsilonConstraintSet_and_sum`, `isEfficient_fin_two_of_isMinOn_epsilonConstraintSet_zero_and_snd_le`, `isMinOn_epsilonConstraintSet_self_of_isEfficient`, `isEfficient_iff_forall_isMinOn_epsilonConstraintSet`, `csInf_image_epsilonConstraintSet_anti`.
- `nonconvex_pareto_recovered_by_epsilonConstraintSet`, `exists_isMinOn_epsilonConstraintSet_isWeaklyEfficient_not_isEfficient`, `exists_isEfficient_not_isMinOn_epsilonConstraintSet_partialOrder`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Haimes, Lasdon & Wismer 1971](https://doi.org/10.1109/tsmc.1971.4308298), *On a Bicriterion Formulation of the Problems of Integrated System Identification and System Optimization*


### Ehrgott's External Stability Theorem and Ideal Points on Compact Sets

`PaperLib.Optimization.Multiobjective.ExternalStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/ExternalStability.lean) · 29 public theorems · 3 definitions · 476 lines

This module develops Ehrgott's external stability (domination) theorem on compact feasible sets with extended-real infimum invariance, together with ideal and anti-ideal (utopia) coordinate bounds in `namespace Multiobjective` (part of PaperLib). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Multiobjective.idealPoint`: coordinatewise infimum vector of a subset `A : Set (ι → ℝ)`.
- `Multiobjective.antiIdealPoint`: coordinatewise supremum vector of `A : Set (ι → ℝ)`.
- `Multiobjective.planarSegment`: compact planar trade-off segment `{(1 + t, 4 - 2 * t) | t ∈ [0, 1]}` in `Fin 2 → ℝ`.

**Main results**

- `Multiobjective.exists_isEfficient_le_of_isCompact`, `Multiobjective.nonempty_paretoSet_of_isCompact`: Ehrgott's external stability (domination) theorem and Pareto-set nonemptiness on compact sets with finitely many continuous objectives.
- `Multiobjective.iInf_paretoSet_eq_iInf_of_monotone`, `Multiobjective.iInf_weightedObj_paretoSet_eq`, `Multiobjective.epsilonConstraintSet_paretoSet_eq`, `Multiobjective.iInf_epsilonConstraintSet_paretoSet_eq`: complete-lattice, nonnegative weighted-sum `EReal`, and `ε`-constraint infimum invariance under Pareto reduction.
- `Multiobjective.idealPoint_le_of_mem`, `Multiobjective.le_antiIdealPoint_of_mem`, `Multiobjective.idealPoint_le_antiIdealPoint`, `Multiobjective.idealPoint_le_of_isCompact`, `Multiobjective.le_antiIdealPoint_of_isCompact`, `Multiobjective.idealPoint_le_antiIdealPoint_of_isCompact`: guarded and compact coordinatewise bounds between ideal and anti-ideal points.
- `Multiobjective.exists_mem_eq_idealPoint_coord`, `Multiobjective.exists_mem_eq_antiIdealPoint_coord`, `Multiobjective.idealPoint_anti`, `Multiobjective.antiIdealPoint_mono`, `Multiobjective.idealPoint_le_iSup_iInf_and_le_antiIdealPoint`: coordinatewise compact attainment, subset monotonicity, and two-stage minimax-min sandwich bounds.
- `Multiobjective.paretoSet_Ioo_linear_eq_empty`, `Multiobjective.exists_not_externalStability_noncompact`, `Multiobjective.idealPoint_planarSegment`, `Multiobjective.antiIdealPoint_planarSegment`, `Multiobjective.idealPoint_notMem_and_antiIdealPoint_notMem_planarSegment`: compactness sharpness and planar segment separation witnesses.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Extreme Supported Nondominated Points and Lower Convex Hull Representation

`PaperLib.Optimization.Multiobjective.ExtremeSupported` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/ExtremeSupported.lean) · 87 public theorems · 13 definitions · 1,386 lines

Flags: 1 formalization caveat

This module develops supported and extreme supported nondominated points, their decision-space counterparts, representative sets, equivalent convex-hull and weighted-sum characterizations, recursive lexicographic existence on compact sets, the lower-convex-hull representation theorem for compact objective images with finitely many extreme supported nondominated points, and explicit `Fin 2 → ℝ` positive and sharpness witnesses:

- **Image-space Pareto front and supported/extreme supported definitions**: `paretoFrontSet` and its bridge to `paretoFront` and `UpperSetlessLe`, `IsSupportedNondominated`, `IsExtremeSupportedNondominated`, `supportedNondominatedSet`, `extremeSupportedNondominatedSet`, inclusion lemmas, `Fin m` / `Finset` convex-combination equivalences, `IsSupportedEfficient`, `IsExtremeSupportedEfficient`, `IsRepresentativeSet`, and `IsExtremeSupportedRepresentativeSet`.
- **Characterizations and lexicographic existence**: sufficiency of strictly positive weighted-sum minimizers and unique minimizers (`isSupportedNondominated_of_isMinOn_weighted`, `isExtremeSupportedNondominated_of_unique_isMinOn_weighted`), domination-property convex-hull equivalences (`isExtremeSupportedNondominated_iff_not_exists_le_convexHull`, `isSupportedNondominated_iff_not_exists_lt_convexHull`), and recursive lexicographic minima (`lexMinSet`, `lexMinPoint`, `exists_mem_extremeSupportedNondominatedSet_of_isCompact`).
- **Lower-convex-hull representation theorem**: for compact `Y : Set (ι → ℝ)` (`[Finite ι]`) with finite nonempty `extremeSupportedNondominatedSet Y`, the inclusion `Y ⊆ convexHull ℝ (extremeSupportedNondominatedSet Y) + {d : ι → ℝ | 0 ≤ d}`, strict convex-combination domination outside `extremeSupportedNondominatedSet Y`, and strict positive weighted-sum support for every extreme supported nondominated point via `geometric_hahn_banach_compact_closed`.
- **Nontrivial `Fin 2 → ℝ` witnesses and sharpness**: concrete positive witness on `{(0, 4), (1, 2), (2, 1), (4, 0)}` and a sharpness counterexample on the lower-left circular arc `{(Real.cos θ, Real.sin θ) | θ ∈ [π, 3π/2]}` showing that finiteness of `extremeSupportedNondominatedSet Y` cannot be dropped for strictly positive weighted-sum support.

**Main declarations**

- `Multiobjective.paretoFrontSet`, `Multiobjective.paretoFront_eq_paretoFrontSet`, `Multiobjective.hasDominationProperty_iff_upperSetlessLe_paretoFrontSet`.
- `Multiobjective.IsSupportedNondominated`, `Multiobjective.IsExtremeSupportedNondominated`, `Multiobjective.supportedNondominatedSet`, `Multiobjective.extremeSupportedNondominatedSet`, `Multiobjective.IsSupportedEfficient`, `Multiobjective.IsExtremeSupportedEfficient`, `Multiobjective.IsRepresentativeSet`, `Multiobjective.IsExtremeSupportedRepresentativeSet`.
- `Multiobjective.isSupportedNondominated_of_isMinOn_weighted`, `Multiobjective.isExtremeSupportedNondominated_of_unique_isMinOn_weighted`, `Multiobjective.isExtremeSupportedNondominated_iff_not_exists_le_convexHull`, `Multiobjective.isSupportedNondominated_iff_not_exists_lt_convexHull`, `Multiobjective.lexMinSet`, `Multiobjective.lexMinPoint`, `Multiobjective.exists_mem_extremeSupportedNondominatedSet_of_isCompact`.
- `Multiobjective.subset_convexHull_extremeSupportedNondominatedSet_add_orthant`, `Multiobjective.exists_convexHull_extremeSupportedNondominatedSet_le`, `Multiobjective.exists_pos_weights_strictMin_of_mem_extremeSupportedNondominatedSet`, `Multiobjective.exists_pos_weights_strictMin_on_of_mem_extremeSupportedNondominatedSet`.
- `Multiobjective.esnFourPointSet`, `Multiobjective.extremeSupportedNondominatedSet_esnFourPointSet_eq`, `Multiobjective.lowerLeftArc`, `Multiobjective.isCompact_lowerLeftArc`, `Multiobjective.negOne_zero_mem_extremeSupportedNondominatedSet_lowerLeftArc`, `Multiobjective.not_exists_pos_weights_isMinOn_lowerLeftArc`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Evans & Steuer 1973](https://doi.org/10.1007/bf01580111), *A revised simplex method for linear multiple objective programs*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*


### Hypervolume Indicator and Min–Max Criterion Scaling

`PaperLib.Optimization.Multiobjective.Hypervolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/Hypervolume.lean) · 83 public theorems · 10 definitions · 899 lines

Flags: 1 formalization caveat

This module develops finite Pareto filtering, external stability, the Zitzler–Thiele hypervolume indicator via Lebesgue measure on `ι → ℝ`, finite-set min–max criterion scaling, and an explicit two-dimensional reference-point rank-reversal witness:

- **Finite Pareto filter and external stability**: `paretoFinset` over any `[Preorder α]`, set-coercion compatibility with `Multiobjective.paretoSet`, finite external stability `exists_mem_paretoFinset_le` by strong induction on strict-dominator counts, nonemptiness equivalence `paretoFinset_nonempty_iff`, and divide-and-conquer pre-filtering invariance `paretoFinset_biUnion_paretoFinset`.
- **Dominated region and Zitzler–Thiele hypervolume indicator**: `objImageFinset`, `paretoFrontFinset` (with coercion compatibility with `Multiobjective.paretoFront`), `dominatedRegion` as a finite union of axis-aligned boxes `Set.Icc y ref`, measurability under `[Countable ι]`, finiteness of Lebesgue volume under `[Fintype ι]`, real-valued `hypervolume`, singleton box-product formulas, dominance/subset/reference monotonicity, exact Pareto-front invariance `hypervolume_paretoFrontFinset`, strong-dominance positivity `hypervolume_pos_iff`, lower-bound box enclosure `hypervolume_le_box_of_forall_le`, two-point inclusion–exclusion `hypervolume_pair`, and positive coordinatewise affine scaling `hypervolume_affine_pos`.
- **Min–max criterion scaling and reference-point sensitivity**: `minMaxMin`, `minMaxMax`, and `minMaxScale` mapping any nonempty finite set `Y : Finset (ι → ℝ)` into `[0, 1]^ι` while unconditionally preserving product `≤`, strict `<`, and `IsEfficient` on `Y`, two-sided scaled hypervolume bounds `prod_sub_one_le_hypervolume_minMaxScale` and `hypervolume_minMaxScale_le_prod`, and the Pareto-incomparable 2D fronts `hvSensitivityFrontA` and `hvSensitivityFrontB` exhibiting rank reversal between reference points `![6 / 5, 6 / 5]` and `![2, 2]`.

**Main declarations**

- `Multiobjective.paretoFinset`, `Multiobjective.coe_paretoFinset`, `Multiobjective.exists_mem_paretoFinset_le`, `Multiobjective.paretoFinset_nonempty_iff`, `Multiobjective.paretoFinset_biUnion_paretoFinset`.
- `Multiobjective.objImageFinset`, `Multiobjective.paretoFrontFinset`, `Multiobjective.coe_paretoFrontFinset`, `Multiobjective.dominatedRegion`, `Multiobjective.dominatedRegion_paretoFrontFinset`, `Multiobjective.measurableSet_dominatedRegion`, `Multiobjective.volume_dominatedRegion_lt_top`.
- `Multiobjective.hypervolume`, `Multiobjective.hypervolume_singleton`, `Multiobjective.hypervolume_paretoFrontFinset`, `Multiobjective.hypervolume_pos_iff`, `Multiobjective.hypervolume_le_box_of_forall_le`, `Multiobjective.hypervolume_pair`, `Multiobjective.hypervolume_objImageFinset_pair`, `Multiobjective.hypervolume_affine_pos`.
- `Multiobjective.minMaxMin`, `Multiobjective.minMaxMax`, `Multiobjective.minMaxScale`, `Multiobjective.minMaxScale_le_iff`, `Multiobjective.minMaxScale_lt_iff`, `Multiobjective.isEfficient_minMaxScale_iff`, `Multiobjective.prod_sub_one_le_hypervolume_minMaxScale`, `Multiobjective.hypervolume_minMaxScale_le_prod`, `Multiobjective.hvSensitivityFrontA`, `Multiobjective.hvSensitivityFrontB`, `Multiobjective.exists_paretoFronts_hypervolume_rank_reversal`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Burachik, Kaya & Rizvi 2013](https://doi.org/10.1007/s10957-013-0346-0), *A New Scalarization Technique to Approximate Pareto Fronts of Problems with Disconnected Feasible Sets*


### Non-Dominated Sorting and the Hypervolume Indicator

`PaperLib.Optimization.Multiobjective.HypervolumeIndicator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/HypervolumeIndicator.lean) · 90 public theorems · 9 definitions · 1,082 lines

This module develops finite Pareto minimal sets over arbitrary preorders, Deb's NSGA-II non-dominated sorting front hierarchy, and the Lebesgue dominated hypervolume indicator on `ι → ℝ` in `namespace PaperLib.Optimization.Multiobjective`:

- **Finite Pareto minimal sets (`paretoMinimalFinset`)**: classical `DecidableRel`-free filtering of non-dominated elements of `A : Finset β` over `[Preorder β]`, partial-order characterization, external stability (`exists_mem_paretoMinimalFinset_le`, `exists_mem_paretoMinimalFinset_lt`), nonemptiness equivalence, idempotence, and exact bridge to `Multiobjective.IsEfficient` on `P.image J`.
- **Deb's NSGA-II non-dominated sorting (`remainingAfterFronts`, `nonDominatedFront`)**: iterated peeling of Pareto minimal fronts without `[DecidableEq β]`, pairwise disjointness across front ranks, strict cardinality descent and residual cardinality bound (`card_remainingAfterFronts_le_sub`), vanishing beyond `A.card`, partition of `A` into `Finset.range A.card` fronts, and strict inter-front dominance (`exists_mem_prev_nonDominatedFront_lt`, `exists_mem_nonDominatedFront_lt_of_lt`).
- **Lebesgue dominated hypervolume indicator (`dominatedBox`, `dominatedRegion`, `hypervolume`)**: reference-bounded dominated boxes and finite unions in `ι → ℝ`, measurability, closedness, compactness, exact box and singleton Lebesgue volumes, finite-subadditivity bounds, positivity characterization (`hypervolume_singleton_pos_iff`), finiteness `< ⊤`, Pareto-front reduction invariance (`hypervolume_paretoMinimalFinset`), set-dominance and reference-point monotonicity, strict Pareto compliance (`hypervolume_lt_of_forall_exists_le_and_strict`), two-point inclusion-exclusion (`hypervolume_pair_eq_add_sub_sup`), planar `Fin 2 → ℝ` formulas, and explicit planar and non-convex front benchmarks.

**Main declarations**

- `PaperLib.Optimization.Multiobjective.paretoMinimalFinset`, `PaperLib.Optimization.Multiobjective.mem_paretoMinimalFinset_iff`, `PaperLib.Optimization.Multiobjective.mem_paretoMinimalFinset_iff_eq_of_le`, `PaperLib.Optimization.Multiobjective.exists_mem_paretoMinimalFinset_le`, `PaperLib.Optimization.Multiobjective.exists_mem_paretoMinimalFinset_lt`, `PaperLib.Optimization.Multiobjective.paretoMinimalFinset_nonempty_iff`, `PaperLib.Optimization.Multiobjective.paretoMinimalFinset_idem`, `PaperLib.Optimization.Multiobjective.mem_paretoMinimalFinset_image_iff`.
- `PaperLib.Optimization.Multiobjective.remainingAfterFronts`, `PaperLib.Optimization.Multiobjective.nonDominatedFront`, `PaperLib.Optimization.Multiobjective.disjoint_nonDominatedFront`, `PaperLib.Optimization.Multiobjective.card_remainingAfterFronts_succ_lt`, `PaperLib.Optimization.Multiobjective.card_remainingAfterFronts_le_sub`, `PaperLib.Optimization.Multiobjective.remainingAfterFronts_eq_empty_of_card_le`, `PaperLib.Optimization.Multiobjective.nonDominatedFront_eq_empty_of_card_le`, `PaperLib.Optimization.Multiobjective.biUnion_range_nonDominatedFront`, `PaperLib.Optimization.Multiobjective.exists_mem_prev_nonDominatedFront_lt`, `PaperLib.Optimization.Multiobjective.exists_mem_nonDominatedFront_lt_of_lt`.
- `PaperLib.Optimization.Multiobjective.dominatedBox`, `PaperLib.Optimization.Multiobjective.dominatedRegion`, `PaperLib.Optimization.Multiobjective.hypervolume`, `PaperLib.Optimization.Multiobjective.volume_dominatedRegion_lt_top`, `PaperLib.Optimization.Multiobjective.hypervolume_le_sum_singleton`, `PaperLib.Optimization.Multiobjective.hypervolume_le_sum_prod_max`, `PaperLib.Optimization.Multiobjective.hypervolume_singleton`, `PaperLib.Optimization.Multiobjective.hypervolume_singleton_pos_iff`, `PaperLib.Optimization.Multiobjective.hypervolume_paretoMinimalFinset`, `PaperLib.Optimization.Multiobjective.hypervolume_le_of_forall_exists_le`, `PaperLib.Optimization.Multiobjective.hypervolume_lt_of_forall_exists_le_and_strict`, `PaperLib.Optimization.Multiobjective.hypervolume_pair_eq_add_sub_sup`, `PaperLib.Optimization.Multiobjective.hypervolume_planar_pair_fin_two`, `PaperLib.Optimization.Multiobjective.hypervolume_planar_triple_fin_two`, `PaperLib.Optimization.Multiobjective.hypervolume_nonconvex_pair_lt_triple_fin_two`, `PaperLib.Optimization.Multiobjective.hypervolume_planarFrontTwo`, `PaperLib.Optimization.Multiobjective.hypervolume_planarFrontTwo_lt_planarFrontThree`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Guerreiro, Fonseca & Paquete 2021](https://doi.org/10.1145/3453474), *The Hypervolume Indicator*


### Closed Bounded Intervals, Interval Arithmetic, and Lower-Upper Pareto Orders

`PaperLib.Optimization.Multiobjective.IntervalOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/IntervalOrder.lean) · 46 public theorems · 16 definitions · 476 lines

Flags: 1 formalization caveat

Closed bounded intervals $\mathcal{K}_c = \{[a^L, a^U] : a^L \le a^U\}$, interval arithmetic operations (addition, subtraction, scalar multiplication, and interval division away from zero), lower-upper ($LU$) interval order relations ($\le_{LU}$, $<_{LU}$, $<^s_{LU}$), and four $LU$-Pareto efficiency notions for interval-valued multiobjective optimization:

1. **Closed intervals and interval arithmetic**: `Multiobjective.ClosedInterval`, `ClosedInterval.add`, `ClosedInterval.sub`, `ClosedInterval.smul`, `ClosedInterval.div`, and the explicit nonneg-numerator / positive-denominator formula `ClosedInterval.div_of_nonneg_of_pos`.
2. **Lower-upper interval order relations**: `ClosedInterval.leLU`, `ClosedInterval.ltLU` (with its three-case endpoint characterization `ClosedInterval.ltLU_iff_cases`), and `ClosedInterval.strictLtLU`.
3. **Interval-valued multiobjective Pareto efficiency**: `Multiobjective.IntervalVecLeLU`, `Multiobjective.IntervalVecStrictLtLU`, `Multiobjective.IsType1Pareto`, `Multiobjective.IsType2Pareto`, `Multiobjective.IsType1WeaklyPareto`, and `Multiobjective.IsType2WeaklyPareto`, together with their inclusion hierarchy and endpoint-pair reductions to `Multiobjective.IsEfficient` and `Multiobjective.IsWeaklyEfficient`.

**Main declarations**

- `Multiobjective.ClosedInterval`, `Multiobjective.ClosedInterval.div`, `Multiobjective.ClosedInterval.div_of_nonneg_of_pos`.
- `Multiobjective.ClosedInterval.leLU`, `Multiobjective.ClosedInterval.ltLU`, `Multiobjective.ClosedInterval.ltLU_iff_cases`, `Multiobjective.ClosedInterval.strictLtLU`.
- `Multiobjective.IntervalVecLeLU`, `Multiobjective.IntervalVecStrictLtLU`, `Multiobjective.IsType1Pareto`, `Multiobjective.IsType2Pareto`, `Multiobjective.IsType1WeaklyPareto`, `Multiobjective.IsType2WeaklyPareto`.
- `Multiobjective.IsType1Pareto.isType2Pareto`, `Multiobjective.IsType2Pareto.isType2WeaklyPareto`, `Multiobjective.IsType1Pareto.isType1WeaklyPareto`, `Multiobjective.IsType1WeaklyPareto.isType2WeaklyPareto`.
- `Multiobjective.isType1Pareto_iff_isEfficient_endpointObj`, `Multiobjective.isType2WeaklyPareto_iff_isWeaklyEfficient_endpointObj`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Gutiérrez, Jiménez, Miglierina & Molho 2014](https://doi.org/10.1007/s10898-014-0179-x), *Scalarization in set optimization with solid and nonsolid ordering cones*; [Ehrgott, Ide & Schöbel 2014](https://doi.org/10.1016/j.ejor.2014.03.013), *Minmax robustness for multi-objective optimization problems*


### Jacobian Descent and Unconflicting Projection of Gradients (UPGrad)

`PaperLib.Optimization.Multiobjective.JacobianDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/JacobianDescent.lean) · 66 public theorems · 5 definitions · 911 lines

This module develops the coordinate-free Hilbert-space theory of Jacobian descent aggregators and the Quinton–Rey (2024) Unconflicting Projection of Gradients (`upgradDir`) alongside its finite-dimensional matrix Jacobian specialization (`upgradMatrixAggregator`, `jacobianDescentUpdate`):

- **Non-conflicting dual cone and Hilbert cone-projection geometry**: for any indexed family of objective gradients `g : ι → E` in a real inner product space `E`, `nonconflictingCone g` is the closed convex cone `{v : E | ∀ i, 0 ≤ ⟪g i, v⟫}` of non-conflicting directions, complete whenever `E` is complete. For any complete convex cone `K ⊆ E`, `GameTheory.hilbertProjection` satisfies exact residual orthogonality `⟪z - u, u⟫ = 0`, `⟪z, u⟫ = ‖u‖ ^ 2`, the Pythagorean identity `‖z - u‖ ^ 2 + ‖u‖ ^ 2 = ‖z‖ ^ 2`, norm contraction `‖u‖ ≤ ‖z‖`, nonnegative homogeneity, and the polar-cone vanishing criterion `u = 0 ↔ ∀ y ∈ K, ⟪z, y⟫ ≤ 0`.
- **UPGrad projected components, aggregator, and matrix Jacobian interface**: `upgradComponent g i` projects `g i` onto `nonconflictingCone g`, `upgradDir g = ∑ i, upgradComponent g i` aggregates the projected components over `[Fintype ι]`, and `upgradMatrixAggregator` / `jacobianDescentUpdate` specialize to column-gradient Jacobians `J : Matrix (Fin P) (Fin r) ℝ` on `EuclideanSpace ℝ (Fin P)`.
- **Unconflicting non-ascendancy, componentwise descent bound, homogeneity, and exact vanishing**: `upgradDir g ∈ nonconflictingCone g`, `‖upgradComponent g i‖ ^ 2 ≤ ⟪g i, upgradDir g⟫`, `∑ i, ‖upgradComponent g i‖ ^ 2 ≤ ⟪∑ i, g i, upgradDir g⟫`, nonnegative and per-objective positive homogeneity, and the infinite-dimensional equivalences characterizing `upgradDir g = 0` by `∀ i, upgradComponent g i = 0`, `∀ v ∈ nonconflictingCone g, ∀ i, ⟪g i, v⟫ = 0`, and absence of any weak-dominating descent direction `d` (`(∀ j, ⟪g j, d⟫ ≤ 0) ∧ (∃ i, ⟪g i, d⟫ < 0)`), together with the implication `upgradDir g = 0 → steepestDescentDir g = 0`.
- **First-order strict descent and `K`-smooth quadratic decrease**: strict step-size descent under `HasGradientAt` whenever `upgradComponent g i₀ ≠ 0` (yielding `StronglyDominates` when every component projection is nonzero), and explicit quadratic decrease bounds under `TauCeti.HasLipschitzGrad`.
- **Concrete separation and benchmark witnesses on `EuclideanSpace ℝ (Fin 2)`**: zero-gradient stall separation between `steepestDescentDir g = 0` and `upgradDir g = EuclideanSpace.single 0 1 ≠ 0`, explicit obtuse-angle conflicting projection (`(4 / 5, 2 / 5)` and `(0, 2)` summing to `(4 / 5, 12 / 5)`), and antipodal opposing-gradients equilibrium (`upgradDir g = 0`).

**Main declarations**

- `Multiobjective.nonconflictingCone`, `Multiobjective.nonconflictingCone_def`, `Multiobjective.mem_nonconflictingCone_iff`, `Multiobjective.zero_mem_nonconflictingCone`, `Multiobjective.nonconflictingCone_nonempty`, `Multiobjective.smul_mem_nonconflictingCone`, `Multiobjective.add_mem_nonconflictingCone`, `Multiobjective.sum_mem_nonconflictingCone`, `Multiobjective.convex_nonconflictingCone`, `Multiobjective.isClosed_nonconflictingCone`, `Multiobjective.isComplete_nonconflictingCone`.
- `Multiobjective.inner_sub_hilbertProjection_cone_eq_zero`, `Multiobjective.inner_hilbertProjection_cone_eq_norm_sq`, `Multiobjective.norm_sub_hilbertProjection_cone_sq_add_norm_sq`, `Multiobjective.norm_hilbertProjection_cone_le`, `Multiobjective.hilbertProjection_cone_smul`, `Multiobjective.hilbertProjection_cone_eq_zero_iff`.
- `Multiobjective.upgradComponent`, `Multiobjective.upgradDir`, `Multiobjective.upgradMatrixAggregator`, `Multiobjective.jacobianDescentUpdate`.
- `Multiobjective.upgradComponent_mem_nonconflictingCone`, `Multiobjective.upgradDir_mem_nonconflictingCone`, `Multiobjective.inner_upgradComponent_eq_norm_sq`, `Multiobjective.norm_upgradComponent_sq_le_inner_upgradDir`, `Multiobjective.sum_norm_upgradComponent_sq_le_inner_sum_upgradDir`, `Multiobjective.upgradComponent_smul`, `Multiobjective.upgradDir_smul`, `Multiobjective.upgradDir_eq_zero_iff`, `Multiobjective.upgradDir_eq_zero_iff_forall_inner_eq_zero`, `Multiobjective.upgradDir_eq_zero_iff_no_dominating_dir`, `Multiobjective.steepestDescentDir_eq_zero_of_upgradDir_eq_zero`.
- `Multiobjective.exists_upgrad_strict_descent`, `Multiobjective.exists_upgrad_stronglyDominates`, `Multiobjective.smooth_upgrad_step_le`, `Multiobjective.smooth_upgrad_optimal_step_le`.
- `Multiobjective.exists_steepestDescentDir_eq_zero_and_upgradDir_ne_zero`, `Multiobjective.upgradDir_conflicting_fin2_witness`, `Multiobjective.upgradDir_opposing_eq_zero_fin2`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Fliege & Svaiter 2000](https://doi.org/10.1007/s001860000043), *Steepest descent methods for multicriteria optimization*; [Désidéri 2012](https://doi.org/10.1016/j.crma.2012.03.014), *Multiple-gradient descent algorithm (MGDA) for multiobjective optimization*


### Inequality-Constrained Multiobjective Kuhn–Tucker Optimality

`PaperLib.Optimization.Multiobjective.KuhnTucker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/KuhnTucker.lean) · 45 public theorems · 15 definitions · 963 lines

This module develops inequality-constrained feasible sets, active inequality index sets, the Kuhn–Tucker and Abadie constraint qualifications, concrete geometric constraint-qualification criteria, multiobjective Kuhn–Tucker stationarity, first-order necessity for local weak Pareto efficiency, and positive and hypothesis-sharpness witnesses:

- **Inequality-constrained feasible sets and active sets**: `ineqFeasibleSet` and `activeIneqSet` over arbitrary decision spaces, strict negativity of inactive constraints at feasible points, and local upper semicontinuity `eventually_activeIneqSet_subset` for finite families of continuous inequality constraints.
- **Kuhn–Tucker and Abadie constraint qualifications**: `HasKuhnTuckerCQ` via $C^1$-at-$0^+$ feasible arcs (Kuhn and Tucker, 1951; Mangasarian, 1969, §7.3.3; Giorgi, Guerraggio, and Thierfelder, 2004, Definition 4.2.5) and `HasAbadieCQ` via the Bouligand positive tangent cone `tangentConeAt ℝ≥0 (ineqFeasibleSet X g) x`, their Hilbert-space gradient characterizations, the implication `HasKuhnTuckerCQ.hasAbadieCQ`, and unconditional domain instantiations for unconstrained open sets (`hasKuhnTuckerCQ_of_isEmpty`), affine inequality systems (`hasKuhnTuckerCQ_of_affine`), and $C^2$ active Mangasarian–Fromovitz / linearized Slater descent (`hasKuhnTuckerCQ_of_strictActiveDescent_c2`).
- **Multiobjective Kuhn–Tucker stationarity and first-order necessity**: `IsKuhnTuckerTriple`, projections, positive weight scaling, normalization into probability weights (`∑ i, lam i = 1`) and `stdSimplexSet`, active-constraint filter-sum and Hilbert-space gradient characterizations, and first-order necessity for locally weakly Pareto-efficient decisions under `HasAbadieCQ` and `HasKuhnTuckerCQ` (`exists_isKuhnTuckerTriple_of_isLocallyWeaklyEfficient_hasAbadieCQ`, `exists_isKuhnTuckerTriple_of_isLocallyWeaklyEfficient_hasKuhnTuckerCQ`).
- **Concrete witnesses and sharpness counterexample**: a nonlinear unit-disk witness on `EuclideanSpace ℝ (Fin 2)` satisfying `HasKuhnTuckerCQ`, global Pareto efficiency, and `IsKuhnTuckerTriple` with strictly positive multipliers, contrasted with the degenerate quadratic constraint $g_0(x) = x_0^2 \le 0$ on `EuclideanSpace ℝ (Fin 1)` where $x^* = 0$ is globally Pareto efficient yet fails `HasAbadieCQ`, `HasKuhnTuckerCQ`, and existence of any Kuhn–Tucker multiplier pair.

**Main declarations**

- `Multiobjective.ineqFeasibleSet`, `Multiobjective.activeIneqSet`, `Multiobjective.neg_of_mem_ineqFeasibleSet_not_mem_activeIneqSet`, `Multiobjective.eventually_activeIneqSet_subset`.
- `Multiobjective.HasKuhnTuckerCQ`, `Multiobjective.hasKuhnTuckerCQ_iff_gradient`, `Multiobjective.HasAbadieCQ`, `Multiobjective.hasAbadieCQ_iff_gradient`, `Multiobjective.HasKuhnTuckerCQ.hasAbadieCQ`, `Multiobjective.hasKuhnTuckerCQ_of_isEmpty`, `Multiobjective.hasKuhnTuckerCQ_of_affine`, `Multiobjective.hasKuhnTuckerCQ_of_strictActiveDescent_c2`.
- `Multiobjective.IsKuhnTuckerTriple`, `Multiobjective.isKuhnTuckerTriple_iff_active_sum`, `Multiobjective.isKuhnTuckerTriple_iff_gradient`, `Multiobjective.isKuhnTuckerTriple_iff_gradient_active_sum`, `Multiobjective.IsKuhnTuckerTriple.smul_pos`, `Multiobjective.IsKuhnTuckerTriple.normalize`, `Multiobjective.exists_isKuhnTuckerTriple_of_isLocallyWeaklyEfficient_hasAbadieCQ`, `Multiobjective.exists_isKuhnTuckerTriple_of_isLocallyWeaklyEfficient_hasKuhnTuckerCQ`, `Multiobjective.exists_stdSimplexSet_isKuhnTuckerTriple_of_hasAbadieCQ`, `Multiobjective.exists_stdSimplexSet_isKuhnTuckerTriple_of_hasKuhnTuckerCQ`.
- `Multiobjective.hasKuhnTuckerCQ_unitDisk_negOne_zero`, `Multiobjective.isEfficient_unitDisk_kuhnTucker_witness`, `Multiobjective.isKuhnTuckerTriple_unitDisk_witness`, `Multiobjective.exists_hasKuhnTuckerCQ_isKuhnTuckerTriple_fin2`, `Multiobjective.isEfficient_cusp_sharpness_fin1`, `Multiobjective.not_hasAbadieCQ_cusp_sharpness_fin1`, `Multiobjective.not_hasKuhnTuckerCQ_cusp_sharpness_fin1`, `Multiobjective.not_exists_isKuhnTuckerTriple_cusp_sharpness_fin1`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Maeda 1994](https://doi.org/10.1007/bf02207776), *Constraint qualifications in multiobjective optimization problems: Differentiable case*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*


### Lexicographic Optimization, Non-Archimedean Scalarization, and Big-M Equivalence

`PaperLib.Optimization.Multiobjective.Lexicographic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/Lexicographic.lean) · 88 public theorems · 10 definitions · 1,405 lines

This module develops order-theoretic lexicographic minimization, sequential level-set reduction, non-Archimedean and hyperreal scalarizations, two-level heterogeneous lexicographic optimality, and Sherali's (1982) exact Big-M scalarization over linearly strict ordered rings in `namespace PaperLib.Optimization.Multiobjective`:

- **Order-theoretic lexicographic optimality (`[LinearOrder α]`)**: `IsLexMinOn` for `J : U → Fin n → α`, structural and reparameterization API, degenerate and bi-objective reductions, and Pareto efficiency hierarchy (`IsLexMinOn.isEfficient`, `IsLexMinOn.isWeaklyEfficient`, `IsLexMinOn.isMinOn_coord_zero`).
- **Sequential prefix characterization and recursive level sets**: `IsSequentialLexMinOn` and recursive `lexLevelSet`, with exact equivalences `isLexMinOn_iff_isSequentialLexMinOn` and `mem_lexLevelSet_iff_isLexMinOn`.
- **Non-Archimedean and hyperreal weighted-sum scalarization**: `nonArchWeightedObj` over an ordered semiring `K` with `φ : ℝ →+*o K`, transitive infinitesimal ratio propagation, strict lexicographic monotonicity, unconditional scalarization equivalence `isMinOn_nonArchWeightedObj_iff_isLexMinOn`, and specializations `hyperrealWeightedObj` and `epsilonWeightedObj` over `ℝ*`.
- **Two-level lexicographic optimality and Sherali's Big-M scalarization**: `IsTwoLevelLexMinOn` over `[Preorder β] [Preorder γ]`, sequential `IsMinOn` equivalence over `[PartialOrder β]`, value uniqueness, finite attainment, bridge `isTwoLevelLexMinOn_iff_isLexMinOn` to `Fin 2`, `sheraliObj M f g`, integer-primary `sheraliIntObj M f g`, exact Big-M equivalences `isMinOn_sheraliObj_iff_isLexMinOn` and `isMinOn_sheraliIntObj_iff_isLexMinOn`, `[0, U]` box-bound specialization, and finite Big-M existence.

**Main definitions**

- `PaperLib.Optimization.Multiobjective.IsLexMinOn`: lexicographic minimality of `J : U → Fin n → α` on `S : Set U`.
- `PaperLib.Optimization.Multiobjective.IsSequentialLexMinOn`: sequential prefix-slice minimality.
- `PaperLib.Optimization.Multiobjective.lexLevelSet`: recursive lexicographic level-set filtration.
- `PaperLib.Optimization.Multiobjective.nonArchWeightedObj`: non-Archimedean weighted sum `∑ i, w i * φ (J u i)`.
- `PaperLib.Optimization.Multiobjective.hyperrealWeightedObj`: hyperreal weighted-sum objective.
- `PaperLib.Optimization.Multiobjective.epsilonWeightedObj`: infinitesimal-power scalarization with weights `Hyperreal.epsilon ^ (i : ℕ)`.
- `PaperLib.Optimization.Multiobjective.IsTwoLevelLexMinOn`: two-level lexicographic optimality for `(f : α → β, g : α → γ)` on `F : Set α`.
- `PaperLib.Optimization.Multiobjective.sheraliObj`: Sherali Big-M scalarization `g x + M * f x`.
- `PaperLib.Optimization.Multiobjective.sheraliIntObj`: integer-primary Big-M scalarization `g x + M * (f x : β)`.

**Main results**

- `PaperLib.Optimization.Multiobjective.IsLexMinOn.isEfficient`, `PaperLib.Optimization.Multiobjective.IsLexMinOn.isWeaklyEfficient`, `PaperLib.Optimization.Multiobjective.isLexMinOn_iff_isSequentialLexMinOn`, `PaperLib.Optimization.Multiobjective.mem_lexLevelSet_iff_isLexMinOn`.
- `PaperLib.Optimization.Multiobjective.archimedeanClassMk_div_pos_of_succ`, `PaperLib.Optimization.Multiobjective.nonArchWeightedObj_strictMono_lex`, `PaperLib.Optimization.Multiobjective.isMinOn_nonArchWeightedObj_iff_isLexMinOn`, `PaperLib.Optimization.Multiobjective.isMinOn_hyperrealWeightedObj_iff_isLexMinOn`, `PaperLib.Optimization.Multiobjective.isMinOn_epsilonWeightedObj_iff_isLexMinOn`.
- `PaperLib.Optimization.Multiobjective.isTwoLevelLexMinOn_iff_isMinOn_and`, `PaperLib.Optimization.Multiobjective.isTwoLevelLexMinOn_iff_isLexMinOn`, `PaperLib.Optimization.Multiobjective.exists_isTwoLevelLexMinOn_of_finite`, `PaperLib.Optimization.Multiobjective.isMinOn_sheraliObj_iff_isLexMinOn`, `PaperLib.Optimization.Multiobjective.isMinOn_sheraliIntObj_iff_isLexMinOn`, `PaperLib.Optimization.Multiobjective.isMinOn_sheraliIntObj_iff_isLexMinOn_of_nonneg_le`, `PaperLib.Optimization.Multiobjective.exists_sheraliIntObj_iff_isLexMinOn_of_finite`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Luc 1989](https://doi.org/10.1007/978-3-642-50280-4), *Theory of Vector Optimization*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*


### Lexicographic Cones, Induced Lexicographic Orders, and Cone-Ordered Biobjective Efficiency

`PaperLib.Optimization.Multiobjective.LexicographicCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/LexicographicCone.lean) · 70 public theorems · 6 definitions · 844 lines

This module develops the real lexicographic cone `K_lex^m` on `Fin m → ℝ`, its induced lexicographic order via `Pi.Lex`, lexicographic cylinder decompositions, and cone-ordered biobjective `(ℝ_+, K_lex^m)` Pareto efficiency with strict lexicographic `ε`-constraint tie-breaking and iterative Pareto enumeration. The main components are:

- **Lexicographic cone and `Pi.Lex` bridges**: `Multiobjective.lexCone`, coordinate characterizations `Multiobjective.toLex_lt_iff` and `Multiobjective.toLex_le_iff`, and exact equivalences `Multiobjective.sub_mem_lexCone_iff` and `Multiobjective.intCast_sub_mem_lexCone_iff`.
- **Geometric and topological properties**: closure under addition and nonnegative scaling, convexity, pointedness, totality, failure of openness (`1 ≤ m`) and closedness (`2 ≤ m`), and sharpness at `m = 0, 1`.
- **Cylinder decomposition**: `Multiobjective.lexCylinderEq` and `Multiobjective.lexCylinderLt`, pairwise disjointness, strict and weak level-set decompositions, cross-index dominance, and integer box-constraint reformulation.
- **Biobjective `(ℝ_+, K_lex^m)` efficiency and strict `ε`-constraint method**: `Multiobjective.IsBiobjEfficient`, `Multiobjective.IsBiobjWeaklyEfficient`, cone-order characterizations, `Multiobjective.strictSecondConstraintSet`, tie-breaking efficiency, smallest-index cylinder slice tie-breaking, and iterative frontier step dominance.
- **Separation counterexamples on `Fin 2 → ℝ`**: coordinatewise-vs-lexicographic efficiency separation and strict `ε`-constraint tie-breaking sharpness.

**Main definitions**

- `Multiobjective.lexCone`: the lexicographic cone `K_lex^m` in `Fin m → ℝ`.
- `Multiobjective.lexCylinderEq`: the equality cylinder `{x | x = μ}` in `ι → α`.
- `Multiobjective.lexCylinderLt`: the `k`-th strict lexicographic cylinder `{x | (∀ i < k, x i = μ i) ∧ x k < μ k}`.
- `Multiobjective.IsBiobjEfficient`: biobjective Pareto efficiency on `S` for `(g, η)`.
- `Multiobjective.IsBiobjWeaklyEfficient`: weak biobjective Pareto efficiency on `S` for `(g, η)`.
- `Multiobjective.strictSecondConstraintSet`: strict secondary-constraint feasible set `{u ∈ S | η u < μ}`.

**Main results**

- `Multiobjective.toLex_lt_iff`, `Multiobjective.toLex_le_iff`, `Multiobjective.sub_mem_lexCone_iff`, `Multiobjective.intCast_sub_mem_lexCone_iff`: coordinatewise characterizations and cone-order equivalences on `Fin m → ℝ` and `Fin m → ℤ`.
- `Multiobjective.add_mem_lexCone`, `Multiobjective.smul_mem_lexCone`, `Multiobjective.convex_lexCone`, `Multiobjective.pointed_lexCone`, `Multiobjective.total_lexCone`: convex, pointed, and total cone properties of `lexCone m`.
- `Multiobjective.not_isOpen_lexCone`, `Multiobjective.not_isClosed_lexCone`, `Multiobjective.isOpen_lexCone_zero`, `Multiobjective.isClosed_lexCone_zero`, `Multiobjective.isClosed_lexCone_one`: exact dimension thresholds for openness and closedness.
- `Multiobjective.pairwise_disjoint_lexCylinderLt`, `Multiobjective.disjoint_lexCylinderEq_lexCylinderLt`, `Multiobjective.setOf_toLex_lt_eq_iUnion_lexCylinderLt`, `Multiobjective.setOf_toLex_le_eq_lexCylinderEq_union_iUnion`, `Multiobjective.toLex_lt_of_lexCylinderLt`, `Multiobjective.mem_lexCylinderLt_int_iff`: disjoint cylinder partitions of lexicographic sublevel sets and cross-cylinder dominance.
- `Multiobjective.isBiobjEfficient_toLex_real_iff_lexCone`, `Multiobjective.isBiobjEfficient_toLex_int_iff_lexCone`, `Multiobjective.isBiobjWeaklyEfficient_of_isMinOn_strictSecondConstraintSet`, `Multiobjective.isBiobjEfficient_of_isMinOn_strictSecondConstraintSet`, `Multiobjective.isBiobjEfficient_of_isMinOn_lexCylinder_slices`, `Multiobjective.isBiobjEfficient_of_isMinOn_and_minOn_second`, `Multiobjective.iterative_strictSecondConstraintSet_step`, `Multiobjective.isMinOn_Iic_of_isBiobjEfficient`: `(ℝ_+, K_lex^m)` cone-efficiency characterizations, strict `ε`-constraint tie-breaking, and iterative frontier progression.

**Sources**: [Luc 1989](https://doi.org/10.1007/978-3-642-50280-4), *Theory of Vector Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*


### Lexicographic Maximization, Sorting Order, and Algorithmic Stability

`PaperLib.Optimization.Multiobjective.LexicographicMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/LexicographicMax.lean) · 40 public theorems · 8 definitions · 874 lines

This module develops order-sorted coordinate functions on finite-dimensional vectors, the lexicographic dominance preorder on sorted vectors, lexicographic maxima, asymmetric lexicographic distortion, progressive-filling (iterative) approximate lexicographic maximization, and lexicographic stability under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Order-sorted coordinates and Lipschitz continuity**: `Multiobjective.sortedCoord` maps a vector `x : Fin n → α` (for `[LinearOrder α]`) to its nondecreasingly sorted coordinate `x (Tuple.sort x i)`. Over `ℝ`, `Multiobjective.abs_sortedCoord_sub_le` proves the uniform Lipschitz bound `|sortedCoord x i - sortedCoord y i| ≤ 3 * ‖x - y‖`.
2. **Lexicographic dominance, maxima, and asymmetric distortion**: `Multiobjective.lexSortedLe` orders vectors by comparing their sorted coordinate tuples lexicographically; `Multiobjective.lexmaxSet X` collects all lexicographic maxima of `X : Set (Fin n → ℝ)`; and `Multiobjective.lexDistort I x y` measures the one-sided coordinatewise shortfall `max_{k ∈ I} max(0, sortedCoord x k - sortedCoord y k)`.
3. **Existence and uniqueness of lexicographic maxima**: `Multiobjective.lexmaxSet_nonempty_of_isCompact` proves that every nonempty compact subset of `Fin n → ℝ` admits a lexicographic maximum, and `Multiobjective.lexmaxSet_subsingleton_of_convex` proves that any convex subset has at most one lexicographic maximum.
4. **Progressive filling and lexicographic stability**: `Multiobjective.lexPrefixConstraintSet` models the nested lower-bound constraint sets `X_k(x)`, `Multiobjective.iterativeLexMaxSet X ε` models the set of possible outputs of the `n`-round progressive filling procedure with tolerance `ε`, `Multiobjective.iterativeLexMaxSet_zero_eq_lexmaxSet` proves equality with `lexmaxSet X` at `ε = 0`, `Multiobjective.mem_iterativeLexMaxSet_iff_forall_le` characterizes valid outputs in `X`, and `Multiobjective.IsLexStable X` formalizes stability of `X` as `ε → 0`.

**Main declarations**

- `Multiobjective.sortedCoord`, `Multiobjective.monotone_sortedCoord`, `Multiobjective.sortedCoord_eq_of_monotone`, `Multiobjective.sortedCoord_comp_perm`, `Multiobjective.lt_card_le_iff_sortedCoord_le`, `Multiobjective.lt_card_lt_iff_sortedCoord_lt`, `Multiobjective.exists_notMem_le_sortedCoord`, `Multiobjective.abs_sortedCoord_sub_le`, `Multiobjective.lipschitzWith_sortedCoord`, `Multiobjective.continuous_sortedCoord`.
- `Multiobjective.lexSortedLe`, `Multiobjective.lexmaxSet`, `Multiobjective.lexDistort`, `Multiobjective.lexDistort_nonneg`, `Multiobjective.lexDistort_le_iff`, `Multiobjective.lexDistort_eq_zero_iff`, `Multiobjective.lexDistort_eq_zero_iff_mem_lexmaxSet`.
- `Multiobjective.lexmaxSet_nonempty_of_isCompact`, `Multiobjective.lexmaxSet_subsingleton_of_convex`.
- `Multiobjective.lexPrefixConstraintSet`, `Multiobjective.iterativeLexMaxSet`, `Multiobjective.iterativeLexMaxSet_zero_eq_lexmaxSet`, `Multiobjective.mem_iterativeLexMaxSet_iff_forall_le`, `Multiobjective.IsLexStable`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Evans & Steuer 1973](https://doi.org/10.1007/bf01580111), *A revised simplex method for linear multiple objective programs*


### Order-Statistic Characterization and Unique Lexmin Attainment

`PaperLib.Optimization.Multiobjective.LexminAttainment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/LexminAttainment.lean) · 14 public theorems · 3 definitions · 632 lines

Reusable optimization theory in `namespace PaperLib.Optimization` for the `(k + 1)`-st largest normalized ratio functional, weighted lexicographic minimax ("lexmin") minimizers, unique attainment on nonempty closed convex nonnegative subsets of finite-dimensional real coordinate spaces `ι → ℝ`, and sharpness counterexamples. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.kthLargestRatio`: the `(k + 1)`-st largest weighted coordinate ratio, expressed as a finite supremum of finite infima over `(k + 1)`-element subsets.
- `PaperLib.Optimization.IsLexminMin`: weighted lexicographic minimax ("lexmin") minimizer of a feasible set `K : Set (ι → ℝ)` with respect to weights `lam : ι → ℝ`.

**Main results**

- `PaperLib.Optimization.le_kthLargestRatio_iff`, `PaperLib.Optimization.kthLargestRatio_antitone`, `PaperLib.Optimization.continuous_kthLargestRatio`, `PaperLib.Optimization.forall_levelSetSize_eq_iff_forall_kthLargestRatio_eq`, `PaperLib.Optimization.lexminLt_iff_exists_kthLargestRatio_lt`: superlevel characterization, antitonicity, continuity, and exact equivalence with `Optimization.LexminLt`.
- `PaperLib.Optimization.IsLexminMin.unique`, `PaperLib.Optimization.existsUnique_isLexminMin`: uniqueness on arbitrary feasible sets and existence and uniqueness on nonempty closed convex nonnegative subsets `K ⊆ ι → ℝ` when `∀ i, 0 < lam i`.
- `PaperLib.Optimization.not_exists_isLexminMin_fin1_Ioo`, `PaperLib.Optimization.not_exists_isLexminMin_fin2_nonconvex`, `PaperLib.Optimization.not_exists_isLexminMin_fin1_nonpos`, `PaperLib.Optimization.not_existsUnique_isLexminMin_fin1_zero_weight`: sharpness counterexamples demonstrating the necessity of closedness, convexity, nonnegativity, and strictly positive weights.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*


### Weighted Lexicographic Minimax Order and Midpoint Improvement

`PaperLib.Optimization.Multiobjective.LexminOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/LexminOrder.lean) · 39 public theorems · 3 definitions · 741 lines

Flags: 1 formalization caveat

Reusable optimization theory for normalized ratio vectors, superlevel counting functions, and the weighted lexicographic minimax ("lexmin") strict order on real coordinate spaces `ι → ℝ`:

1. **Normalized ratio vectors (`Optimization.ratioVec`)**: coordinatewise ratio `ratioVec lam x i = x i / lam i`, linearity (`ratioVec_add`, `ratioVec_smul`, `ratioVec_midpoint`), continuity (`continuous_ratioVec`), and injectivity under nonzero or strictly positive weights (`ratioVec_injective_of_ne_zero`, `ratioVec_injective_of_pos`).
2. **Superlevel counting (`Optimization.levelSetSize`)**: the number `levelSetSize lam x z` of coordinates with `z ≤ ratioVec lam x i`, antitonicity (`levelSetSize_antitone`), vanishing and saturation characterizations, equivalence invariance (`levelSetSize_comp_equiv`), and sum-type additivity (`levelSetSize_sum`).
3. **Lexicographic minimax strict order (`Optimization.LexminLt`)**: strict order defined by the highest threshold `z` where the superlevel counts differ (`isStrictOrder_lexminLt`), total trichotomy up to equal superlevel counts (`exists_eq_or_lexminLt`), permutation-equivalence characterization of equal level-set counts (`levelSetSize_eq_iff_exists_perm`), and strict midpoint improvement between distinct tied vectors (`lexminLt_midpoint_of_not_lexminLt`).
4. **Coordinate splitting and restriction**: invariance of `LexminLt` when right/left sum coordinates or complementary subtype coordinates agree (`lexminLt_sum_iff_of_eq_right`, `lexminLt_sum_iff_of_eq_left`, `lexminLt_subtype_iff_of_eq`).

**Main declarations**

- `Optimization.ratioVec`, `Optimization.ratioVec_def`, `Optimization.ratioVec_apply`, `Optimization.ratioVec_zero`, `Optimization.ratioVec_add`, `Optimization.ratioVec_sub`, `Optimization.ratioVec_neg`, `Optimization.ratioVec_smul`, `Optimization.ratioVec_midpoint`, `Optimization.ratioVec_comp`, `Optimization.ratioVec_nonneg_of_nonneg`, `Optimization.ratioVec_injective_of_ne_zero`, `Optimization.ratioVec_injective_of_pos`, `Optimization.continuous_ratioVec`.
- `Optimization.levelSetSize`, `Optimization.levelSetSize_def`, `Optimization.levelSetSize_eq`, `Optimization.levelSetSize_le_card`, `Optimization.levelSetSize_antitone`, `Optimization.levelSetSize_eq_zero_of_lt`, `Optimization.levelSetSize_eq_zero_iff`, `Optimization.levelSetSize_pos_iff`, `Optimization.levelSetSize_eq_card_of_le`, `Optimization.levelSetSize_eq_card_iff`, `Optimization.levelSetSize_congr_ratioVec`, `Optimization.levelSetSize_comp_equiv`, `Optimization.levelSetSize_sum`.
- `Optimization.LexminLt`, `Optimization.lexminLt_def`, `Optimization.lexminLt_iff`, `Optimization.lexminLt_irrefl`, `Optimization.lexminLt_asymm`, `Optimization.lexminLt_trans`, `Optimization.isStrictOrder_lexminLt`, `Optimization.lexminLt_comp_equiv`, `Optimization.exists_eq_or_lexminLt`, `Optimization.levelSetSize_eq_iff_exists_perm`, `Optimization.lexminLt_midpoint_of_not_lexminLt`, `Optimization.lexminLt_midpoint_of_not_lexminLt_midpoint`.
- `Optimization.lexminLt_sum_iff_of_eq_right`, `Optimization.lexminLt_sum_iff_of_eq_left`, `Optimization.lexminLt_subtype_iff_of_eq`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*


### Compactness Existence and Extreme-Point Efficiency in Multiobjective Linear Optimization

`PaperLib.Optimization.Multiobjective.Linear.ExtremePoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/Linear/ExtremePoints.lean) · 27 public theorems · 1 definitions · 548 lines

This module establishes compactness-based existence of Geoffrion-proper and Pareto-efficient solutions, the Bauer extreme-point principle on nonempty compact sets in Hausdorff locally convex topological vector spaces, the Evans–Steuer extreme-point Pareto efficiency theorem for continuous linear criteria and bounded matrix polyhedra, the characterization of the extreme points of the standard probability simplex `stdSimplexSet n`, and sharpness witnesses:

- **Yu–Benson compactness existence**: nonemptiness of Geoffrion-proper and Pareto-efficient solution sets whenever `S.Nonempty` and `IsCompact (J '' S)` (or `IsCompact S` with coordinatewise continuous objectives), together with vector-maximization (`-J`) corollaries.
- **Bauer extreme-point principle in Hausdorff LCTVS**: every continuous linear functional `l : E →L[ℝ] ℝ` attains both its maximum and its minimum over any nonempty compact subset `S : Set E` at an extreme point in `S.extremePoints ℝ`, without convexity or finite-dimensionality assumptions on `S` or `E`.
- **Evans–Steuer extreme-point Pareto efficiency & simplex vertices**: existence of Geoffrion-proper and Pareto-efficient extreme points for finite families of continuous linear functionals on nonempty compact sets in Hausdorff LCTVS, specializations to nonempty bounded polyhedra `A.matrixPolyhedron b`, identification of `(stdSimplexSet n).extremePoints ℝ` with the canonical basis vectors `Pi.single j 1`, and existence of a Pareto-efficient canonical basis vector for any multiobjective linear program over `stdSimplexSet n` (`[NeZero n]`).
- **Sharpness counterexample & private benchmark witness**: an unbounded pointed matrix polyhedron on `Fin 2 → ℝ` with nonempty feasible and extreme-point sets whose Pareto set is empty, paired with a private non-degenerate bounded polyhedron witness on `Fin 2 → ℝ`.

**Main results**

- `PaperLib.Multiobjective.exists_isGeoffrionProperlyEfficient_of_isCompact_image`, `PaperLib.Multiobjective.exists_isEfficient_of_isCompact_image`, `PaperLib.Multiobjective.paretoSet_nonempty_of_isCompact_image`, `PaperLib.Multiobjective.exists_isGeoffrionProperlyEfficient_of_isCompact`, `PaperLib.Multiobjective.exists_isEfficient_of_isCompact`, `PaperLib.Multiobjective.paretoSet_nonempty_of_isCompact`, `PaperLib.Multiobjective.exists_isEfficient_neg_of_isCompact_image`, `PaperLib.Multiobjective.exists_isEfficient_neg_of_isCompact`.
- `PaperLib.Multiobjective.exists_mem_extremePoints_isMaxOn_of_isCompact`, `PaperLib.Multiobjective.exists_mem_extremePoints_isMinOn_of_isCompact`.
- `PaperLib.Multiobjective.exists_mem_extremePoints_isGeoffrionProperlyEfficient_of_isCompact`, `PaperLib.Multiobjective.exists_mem_extremePoints_isEfficient_of_isCompact`, `PaperLib.Multiobjective.exists_mem_extremePoints_isEfficient_neg_of_isCompact`, `PaperLib.Multiobjective.isCompact_matrixPolyhedron_of_isBounded`, `PaperLib.Multiobjective.exists_mem_extremePoints_matrixPolyhedron_isGeoffrionProperlyEfficient`, `PaperLib.Multiobjective.exists_mem_extremePoints_matrixPolyhedron_isEfficient`, `PaperLib.Multiobjective.exists_mem_extremePoints_matrixPolyhedron_isEfficient_neg`, `PaperLib.Multiobjective.convexHull_range_single_eq_stdSimplexSet`, `PaperLib.Multiobjective.extremePoints_stdSimplexSet`, `PaperLib.Multiobjective.exists_single_isGeoffrionProperlyEfficient_stdSimplexSet`, `PaperLib.Multiobjective.exists_single_isEfficient_stdSimplexSet`, `PaperLib.Multiobjective.exists_single_isEfficient_neg_stdSimplexSet`, `PaperLib.Multiobjective.paretoSet_stdSimplexSet_nonempty`, `PaperLib.Multiobjective.paretoSet_neg_stdSimplexSet_nonempty`.
- `PaperLib.Multiobjective.exists_nonempty_matrixPolyhedron_paretoSet_eq_empty`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Evans & Steuer 1973](https://doi.org/10.1007/bf01580111), *A revised simplex method for linear multiple objective programs*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*


### Pareto Maximization and Evans–Steuer Positive Scalarization on Polyhedra

`PaperLib.Optimization.Multiobjective.Linear.Scalarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/Linear/Scalarization.lean) · 43 public theorems · 4 definitions · 705 lines

This module develops order-dual Pareto maximization and the Evans–Steuer positive weighted-sum scalarization theory for multiple objective linear programming over linearly ordered fields and real polyhedra:

- **Pareto maximization and order-dual scalarization**: `StronglyMaxDominates`, `IsMaxEfficient`, `IsWeaklyMaxEfficient`, and `maxParetoSet` over general preorders and partial orders, bridges to minimization via `OrderDual.toDual` and additive negation `-J`, and positive-weight, nonnegative-nonzero, and unique-maximizer sufficiency theorems for `weightedObj`.
- **Evans–Steuer positive scalarization over linearly ordered fields**: algebraic characterization of Pareto efficiency and Pareto maximization efficiency for `x ↦ C *ᵥ x` on half-space polyhedra `A.matrixPolyhedron b = {x | A *ᵥ x ≤ b}` and mixed inequality-equality polyhedra `{x | A *ᵥ x ≤ b ∧ E *ᵥ x = d}` over any linearly ordered field `K`, proved via affine Farkas duality (`Matrix.farkas_affine`).
- **Real polyhedra, proper efficiency collapse, and probability simplices**: `weightedObj` `IsMinOn`/`IsMaxOn` characterizations on `A.matrixPolyhedron b`, equivalence of Pareto efficiency with Geoffrion and Benson proper efficiency on real polyhedra, and specializations to the standard probability simplex `stdSimplexSet n`.
- **Private polyhedral witness and compact convex sharpness**: an explicit private two-criterion `Fin 2 → ℝ` polyhedral witness separating minimization and maximization efficiency, alongside a nonempty compact convex non-polyhedral counterexample (the closed Euclidean unit disk) where a Pareto efficient point admits no strictly positive scalarizing weights.

**Main definitions**

- `PaperLib.Multiobjective.StronglyMaxDominates`, `PaperLib.Multiobjective.IsWeaklyMaxEfficient`, `PaperLib.Multiobjective.IsMaxEfficient`, `PaperLib.Multiobjective.maxParetoSet`.

**Main results**

- `PaperLib.Multiobjective.isMaxEfficient_iff_isEfficient_toDual`, `PaperLib.Multiobjective.isMaxEfficient_iff_isEfficient_neg`, `PaperLib.Multiobjective.maxParetoSet_eq_paretoSet_neg`.
- `PaperLib.Multiobjective.weightedObj_neg_right`, `PaperLib.Multiobjective.isMaxOn_weightedObj_iff_isMinOn_neg`, `PaperLib.Multiobjective.isMaxEfficient_of_isMaxOn_weightedObj`, `PaperLib.Multiobjective.isWeaklyMaxEfficient_of_isMaxOn_weightedObj`, `PaperLib.Multiobjective.isMaxEfficient_of_unique_isMaxOn_weightedObj`.
- `PaperLib.Multiobjective.isEfficient_matrixPolyhedron_iff_exists_pos_weights`, `PaperLib.Multiobjective.isMaxEfficient_matrixPolyhedron_iff_exists_pos_weights`, `PaperLib.Multiobjective.isEfficient_mixedPolyhedron_iff_exists_pos_weights`, `PaperLib.Multiobjective.isMaxEfficient_mixedPolyhedron_iff_exists_pos_weights`.
- `PaperLib.Multiobjective.isEfficient_matrixPolyhedron_iff_exists_pos_weights_isMinOn`, `PaperLib.Multiobjective.isMaxEfficient_matrixPolyhedron_iff_exists_pos_weights_isMaxOn`, `PaperLib.Multiobjective.isGeoffrionProperlyEfficient_iff_isEfficient_matrixPolyhedron`, `PaperLib.Multiobjective.isBensonProperlyEfficient_iff_isEfficient_matrixPolyhedron`, `PaperLib.Multiobjective.isEfficient_stdSimplexSet_iff_exists_pos_weights`, `PaperLib.Multiobjective.isMaxEfficient_stdSimplexSet_iff_exists_pos_weights`.
- `PaperLib.Multiobjective.exists_isCompact_convex_isEfficient_not_exists_pos_weights`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Evans & Steuer 1973](https://doi.org/10.1007/bf01580111), *A revised simplex method for linear multiple objective programs*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*


### Local Pareto Efficiency, Pareto Criticality, and Chebyshev Scalarization

`PaperLib.Optimization.Multiobjective.LocalCriticality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/LocalCriticality.lean) · 72 public theorems · 8 definitions · 938 lines

This module develops Pareto fronts, weak Pareto sets and fronts, local Pareto optimality, first-order Pareto criticality (KKT stationarity), weighted Chebyshev scalarization (WCS) with unconditional non-convex completeness, and explicit separating and non-vacuity witnesses:

- **Pareto fronts and weak Pareto sets/fronts**: `paretoFront`, `weakParetoSet`, `weakParetoFront`, reusing `Multiobjective.paretoSet` from `PaperLib.Optimization.Multiobjective.Simplicial`, with subset inclusions `paretoSet_subset_weakParetoSet` and `paretoFront_subset_weakParetoFront`.
- **Local optimality and convex global collapse**: `IsLocallyEfficient` and `IsLocallyWeaklyEfficient` over arbitrary topological spaces, open-ball characterizations on `[PseudoMetricSpace U]`, and global collapse `IsLocallyEfficient.isEfficient_of_convex` and `IsLocallyWeaklyEfficient.isWeaklyEfficient_of_convex` over real topological vector spaces.
- **Pareto criticality and first-order KKT necessity**: `IsParetoCritical` and `paretoCriticalSet`, gradient and convex-hull characterizations, first-order necessity `IsLocallyWeaklyEfficient.isParetoCritical` via the Fan–Glicksberg–Hoffman convex alternative from `PaperLib.Optimization.Multiobjective.ProperEfficiency`, and weighted-sum criticality and local weak efficiency criteria.
- **Weighted Chebyshev scalarization (WCS)**: `chebyshevObj`, dominance monotonicity, weak and unique-minimizer Pareto efficiency, and unconditional non-convex completeness `exists_pos_weights_isMinOn_chebyshevObj_of_isEfficient` with reciprocal weights `w i = (J uStar i - zStar i)⁻¹`.
- **Non-convex Pareto arc and separating witnesses**: the continuous parabolic arc `t ↦ (t, 1 - t ^ 2)` on `[0, 1]` separating weighted-sum from Chebyshev scalarization, a local-vs-global separation witness on `Set.univ`, and `[Nontrivial]` witnesses.

**Main declarations**

- `Multiobjective.paretoFront`, `Multiobjective.weakParetoSet`, `Multiobjective.weakParetoFront`, `Multiobjective.paretoSet_subset_weakParetoSet`, `Multiobjective.paretoFront_subset_weakParetoFront`.
- `Multiobjective.IsLocallyEfficient`, `Multiobjective.IsLocallyWeaklyEfficient`, `Multiobjective.isLocallyEfficient_iff_exists_ball_pos`, `Multiobjective.isLocallyWeaklyEfficient_iff_exists_ball_pos`, `Multiobjective.IsLocallyEfficient.isEfficient_of_convex`, `Multiobjective.IsLocallyWeaklyEfficient.isWeaklyEfficient_of_convex`.
- `Multiobjective.IsParetoCritical`, `Multiobjective.paretoCriticalSet`, `Multiobjective.isParetoCritical_iff_gradient`, `Multiobjective.isParetoCritical_iff_mem_convexHull_fderiv`, `Multiobjective.isParetoCritical_iff_mem_convexHull_gradient`, `Multiobjective.IsLocallyWeaklyEfficient.isParetoCritical`, `Multiobjective.isParetoCritical_of_fderiv_weightedObj_eq_zero`, `Multiobjective.isParetoCritical_of_isLocalMin_weightedObj`, `Multiobjective.isLocallyWeaklyEfficient_of_isLocalMinOn_weightedObj`.
- `Multiobjective.chebyshevObj`, `Multiobjective.chebyshevObj_eq_sup'_sub`, `Multiobjective.isWeaklyEfficient_of_isMinOn_chebyshevObj`, `Multiobjective.isEfficient_of_unique_isMinOn_chebyshevObj`, `Multiobjective.exists_pos_weights_isMinOn_chebyshevObj_of_isEfficient`, `Multiobjective.isWeaklyEfficient_iff_exists_pos_weights_isMinOn_chebyshevObj`.
- `Multiobjective.isEfficient_parabola_arc`, `Multiobjective.not_isMinOn_weightedObj_parabola_arc`, `Multiobjective.isMinOn_chebyshevObj_parabola_arc`, `Multiobjective.exists_isLocallyEfficient_not_isEfficient`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Fliege & Svaiter 2000](https://doi.org/10.1007/s001860000043), *Steepest descent methods for multicriteria optimization*; [Désidéri 2012](https://doi.org/10.1016/j.crma.2012.03.014), *Multiple-gradient descent algorithm (MGDA) for multiobjective optimization*; [Maeda 1994](https://doi.org/10.1007/bf02207776), *Constraint qualifications in multiobjective optimization problems: Differentiable case*


### Piecewise-Linear Lower Convex Boundary and Weighted-Sum Classification

`PaperLib.Optimization.Multiobjective.LowerConvexBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/LowerConvexBoundary.lean) · 22 public theorems · 1 definitions · 1,079 lines

This module builds the lower convex boundary geometry for sorted finite extreme supported nondominated sets `e : Fin r → Fin 2 → ℝ` in `Fin 2 → ℝ`:

- **Weighted-sum monotonicity and minimizer classification**: strict antitonicity to the left of a slope (`weighted_sum_strictAnti_left`), strict monotonicity to the right (`weighted_sum_strictMono_right`), and full characterization of positive weighted-sum minimizers as either a unique extreme point or a closed edge (`weighted_sum_minimizer_classification`).
- **Piecewise-linear lower convex boundary `lowerBoundarySet`**: definition, singleton and segment-union characterizations, convex hull containment, decomposition into corners and disjoint open edges, lower-hull chord-normal optimality (`isMinOn_chordNormal_convexHull_add_nonneg`), and projection onto `lowerBoundarySet` (`exists_mem_lowerBoundarySet_le_of_mem_convexHull`).
- **Chord-slope dominance and disjointness**: coordinate injectivity along `lowerBoundarySet`, left/right/facet chord-slope comparisons (`edgeSlope_gt_of_mem_lowerBoundarySet_left`, `edgeSlope_lt_of_mem_lowerBoundarySet_right`, `edgeSlope_eq_of_mem_lowerBoundarySet_segment`), and open-edge disjointness.
- **Concrete planar witnesses and sharpness**: worked four-point sorted slope witness and sharpness of strict improvement in dichotomic splitting.

**Main declarations**

- `Multiobjective.weighted_sum_strictAnti_left`, `Multiobjective.weighted_sum_strictMono_right`, `Multiobjective.weighted_sum_minimizer_classification`.
- `Multiobjective.lowerBoundarySet`, `Multiobjective.lowerBoundarySet_def`, `Multiobjective.lowerBoundarySet_one`, `Multiobjective.mem_lowerBoundarySet_iff_of_two_le`, `Multiobjective.mem_lowerBoundarySet_self`, `Multiobjective.lowerBoundarySet_subset_convexHull`, `Multiobjective.lowerBoundarySet_eq_range_union_openSegment`.
- `Multiobjective.isMinOn_chordNormal_convexHull_add_nonneg`, `Multiobjective.exists_mem_lowerBoundarySet_le_of_mem_convexHull`, `Multiobjective.mem_segment_of_mem_lowerBoundarySet_between`, `Multiobjective.fst_bounds_of_mem_lowerBoundarySet`, `Multiobjective.lowerBoundarySet_fst_inj`, `Multiobjective.edgeSlope_gt_of_mem_lowerBoundarySet_left`, `Multiobjective.edgeSlope_lt_of_mem_lowerBoundarySet_right`, `Multiobjective.edgeSlope_eq_of_mem_lowerBoundarySet_segment`.
- `Multiobjective.fst_bounds_of_mem_openSegment`, `Multiobjective.disjoint_range_openSegment`, `Multiobjective.disjoint_openSegment_of_ne`, `Multiobjective.esnFourPointSet_sorted_witness`, `Multiobjective.lowerBoundarySet_twoPoint_sharpness_witness`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Evans & Steuer 1973](https://doi.org/10.1007/bf01580111), *A revised simplex method for linear multiple objective programs*


### Extended-Real Multiobjective Merit Function `u₀` and Convex Criticality

`PaperLib.Optimization.Multiobjective.MeritFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/MeritFunction.lean) · 35 public theorems · 2 definitions · 512 lines

This module develops the parameter-free multiobjective merit function `u₀` introduced by Tanabe, Fukuda, and Yamashita for unconstrained and constrained multiobjective optimization, valued in the extended real line `EReal` so that unbounded improvement gaps take the exact value `⊤` rather than collapsing to real supremum junk defaults:

- **Pairwise objective improvement functional (`meritStepGap`)**: `meritStepGap J x z = min_{i ∈ ι} (J x i - J z i)`, coordinate upper bounds, order-level characterizations, equivalence of `0 < meritStepGap J x z` with strong dominance `StronglyDominates (J z) (J x)`, subadditive supremum difference bounds, and continuity in each argument under coordinatewise continuous objectives.
- **Extended-real `u₀` merit function (`meritU0`)**: `meritU0 S J x = ⨆ z ∈ S, (meritStepGap J x z : EReal)` over a feasible set `S : Set U`, nonnegativity on `S` (`0 ≤ meritU0 S J x` for `x ∈ S`) and non-bottomness on nonempty sets, and exact weak Pareto optimality characterization (`meritU0 S J x = 0 ↔ IsWeaklyEfficient S J x` for `x ∈ S`).
- **Lower semicontinuity, cluster-point optimality, and real `iSup` bridges**: pointwise supremum lower semicontinuity `lowerSemicontinuous_meritU0` under continuous coordinates, weak Pareto optimality of every iterate cluster point along sequences driving `meritU0 S J (x k) → 0` on closed feasible sets, and finite real upper-bound bridges between `meritU0 Set.univ J x ≤ (B : EReal)`, `BddAbove`, and real `⨆ z : U, meritStepGap J x z ≤ B`.
- **Smooth convex Pareto criticality equivalence (`P ⊆ P_w = P_c`)**: equivalence of unconstrained weak Pareto efficiency and first-order KKT Pareto criticality `IsWeaklyEfficient Set.univ J x ↔ IsParetoCritical J x` (hence `weakParetoSet Set.univ J = paretoCriticalSet J`) for Fréchet-differentiable convex objectives on real normed spaces, together with concrete benchmark and hypothesis-sharpness witnesses.

**Main declarations**

- `Multiobjective.meritStepGap`, `Multiobjective.meritStepGap_def`, `Multiobjective.meritStepGap_apply`, `Multiobjective.meritStepGap_self`, `Multiobjective.zero_lt_meritStepGap_iff_stronglyDominates`, `Multiobjective.meritStepGap_sub_meritStepGap_le_sup'`, `Multiobjective.continuous_meritStepGap_left`.
- `Multiobjective.meritU0`, `Multiobjective.meritU0_def`, `Multiobjective.meritU0_apply`, `Multiobjective.meritU0_nonneg`, `Multiobjective.meritU0_univ_nonneg`, `Multiobjective.meritU0_ne_bot`, `Multiobjective.meritU0_eq_zero_iff_isWeaklyEfficient`, `Multiobjective.meritU0_univ_eq_zero_iff_isWeaklyEfficient`, `Multiobjective.zero_lt_meritU0_iff_not_isWeaklyEfficient`.
- `Multiobjective.lowerSemicontinuous_meritU0`, `Multiobjective.isWeaklyEfficient_of_tendsto_meritU0_zero_of_mapClusterPt`, `Multiobjective.isWeaklyEfficient_univ_of_tendsto_meritU0_zero_of_mapClusterPt`, `Multiobjective.meritU0_le_coe_iff`, `Multiobjective.bddAbove_and_iSup_le_of_meritU0_univ_le_coe`, `Multiobjective.meritU0_univ_le_coe_of_forall_le`.
- `Multiobjective.isWeaklyEfficient_univ_iff_isParetoCritical_of_convex`, `Multiobjective.weakParetoSet_univ_eq_paretoCriticalSet_of_convex`, `Multiobjective.paretoSet_univ_subset_paretoCriticalSet`.
- `Multiobjective.meritU0_univ_linear_fin_one_eq_top`, `Multiobjective.meritU0_univ_biobjective_quad_eq_zero_iff`, `Multiobjective.paretoCriticalSet_biobjective_quad`, `Multiobjective.exists_isParetoCritical_not_isWeaklyEfficient_nonconvex`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Fliege & Svaiter 2000](https://doi.org/10.1007/s001860000043), *Steepest descent methods for multicriteria optimization*; [Désidéri 2012](https://doi.org/10.1016/j.crma.2012.03.014), *Multiple-gradient descent algorithm (MGDA) for multiobjective optimization*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*


### Cone-Minimal Sets and Jahn's Domination Property

`PaperLib.Optimization.Multiobjective.MinimalDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/MinimalDomination.lean) · 13 public theorems · 1 definitions · 261 lines

This module defines the set of cone-minimal elements `PaperLib.Multiobjective.minimalSet C B` of a subset `B ⊆ Z` and proves Jahn's domination property for compact subsets relative to proper convex cones in real topological vector spaces:

1. **Minimal set**: `PaperLib.Multiobjective.minimalSet C B := {y : Z | IsConeMinimal C B y}`, with `minimalSet_def`, `@[simp, grind =] mem_minimalSet_iff`, `minimalSet_subset`, and the salient-cone intersection equivalence `B ∩ ({y} - C) = {y}` (`mem_minimalSet_iff_inter_sub_eq_singleton`).
2. **Existence and Jahn's domination property**: for every proper cone `K : ProperCone ℝ E` in a real topological vector space `E` and every compact subset `B ⊆ E`, every `b ∈ B` is dominated with respect to `K` by some minimal element `m ∈ minimalSet (K : Set E) B` (`exists_minimalSet_coneLe_of_isCompact`). Consequently, `minimalSet (K : Set E) B` is nonempty when `B` is nonempty (`minimalSet_nonempty_of_isCompact`) and satisfies Jahn's domination identities `(K : Set E) + minimalSet (K : Set E) B = (K : Set E) + B` and `minimalSet (K : Set E) B + (K : Set E) = B + (K : Set E)`.
3. **Witnesses and sharpness**: on `ℝ` ordered by `nonnegRealCone`, `minimalSet` of `[1, 2]` is `{1}` satisfying the domination equality, whereas on the noncompact set `(0, ∞)` one has `minimalSet nonnegRealCone (0, ∞) = ∅`, demonstrating sharpness of compactness in Jahn's theorem.

**Main declarations**

- `PaperLib.Multiobjective.minimalSet`, `PaperLib.Multiobjective.minimalSet_def`, `PaperLib.Multiobjective.mem_minimalSet_iff`, `PaperLib.Multiobjective.minimalSet_subset`, `PaperLib.Multiobjective.mem_minimalSet_iff_eq_of_salient`, `PaperLib.Multiobjective.mem_minimalSet_iff_inter_sub_eq_singleton`.
- `PaperLib.Multiobjective.exists_minimalSet_coneLe_of_isCompact`, `PaperLib.Multiobjective.minimalSet_nonempty_of_isCompact`, `PaperLib.Multiobjective.subset_minimalSet_add_of_isCompact`, `PaperLib.Multiobjective.add_minimalSet_eq_add_of_isCompact`, `PaperLib.Multiobjective.minimalSet_add_eq_add_of_isCompact`.
- `PaperLib.Multiobjective.minimalSet_nonnegRealCone_Icc`, `PaperLib.Multiobjective.minimalSet_nonnegRealCone_Ioi`, `PaperLib.Multiobjective.not_add_minimalSet_eq_add_Ioi`.

**Literature-linked results**

- *theorem, close match* — Proves salient-cone singleton intersection characterizations and Jahn's compact domination theorem B + K = minimalSet K B + K on Hausdorff topological vector spaces, with open-ray sharpness counterexamples. (13 declarations; Chen & Jahn 1998; Hernández & Rodríguez-Marín 2006)

**Sources**: [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Chen & Jahn 1998](https://doi.org/10.1007/s001860050021), *Optimality conditions for set-valued optimization problems*; [Hernández & Rodríguez-Marín 2006](https://doi.org/10.1016/j.jmaa.2006.01.033), *Nonconvex scalarization in set optimization with set-valued maps*


### Non-Dominated Sorting, Crowding Distance, and Environmental Selection

`PaperLib.Optimization.Multiobjective.NonDominatedSorting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/NonDominatedSorting.lean) · 73 public theorems · 12 definitions · 1,187 lines

Flags: 2 formalization caveats

Order-theoretic NSGA-II non-dominated sorting over finite populations in preordered spaces, Deb et al. (2002) crowding distance in `WithTop ℝ`, and crowded-comparison selection:

- `frontZero`: Pareto-minimal front of `P : Finset U` (`mem_frontZero_iff_isEfficient`, `frontZero_antichain`, `frontZero_nonempty_of_nonempty`, `frontZero_eq_self_iff`).
- `nonDominatedLayers`, `nonDominatedRank`: recursive layer peeling by `P.card`, pairwise disjointness, `nonDominatedLayers_biUnion_eq`, `exists_dom_in_prev_layer`, and `nonDominatedRank_lt_of_lt`.
- `coordCrowding`, `crowdingDistance`: deterministic lexicographic sort refined by `[LinearOrder U]`, `⊤` boundaries, zero-range guard, nonnegativity, strict extremality/interior finiteness, and `crowdingDistance_affine_invariant`.
- `layerCrowding`, `nsga2Le`, `nsga2Select`: within-layer crowding, `(rank, -crowding, u)` order, `card_nsga2Select`, `frontZero_subset_nsga2Select`, `nsga2Select_subset_frontZero`, and `frontZero_nsga2Select_eq_of_le`.
- Concrete `Fin 4` bi-objective witnesses: 3-layer decomposition, `⊤` vs finite crowding distances, zero-range guard, elitism, and `N < (frontZero R J).card` sharpness.

**Main declarations**

- `Multiobjective.frontZero`, `Multiobjective.mem_frontZero_iff`, `Multiobjective.mem_frontZero_iff_isEfficient`, `Multiobjective.frontZero_subset`, `Multiobjective.frontZero_antichain`, `Multiobjective.frontZero_nonempty_of_nonempty`, `Multiobjective.frontZero_eq_self_iff`, `Multiobjective.nonDominatedLayers`, `Multiobjective.nonDominatedRank`, `Multiobjective.nonDominatedLayers_empty`, `Multiobjective.nonDominatedLayers_nonempty_mem`, `Multiobjective.nonDominatedLayers_pairwise_disjoint`, `Multiobjective.nonDominatedLayers_biUnion_eq`, `Multiobjective.nonDominatedLayers_antichain`, `Multiobjective.nonDominatedLayers_head?`, `Multiobjective.exists_dom_in_prev_layer`, `Multiobjective.nonDominatedRank_eq_zero_iff`, `Multiobjective.nonDominatedRank_lt_of_lt`, `Multiobjective.coordSorted`, `Multiobjective.coordCrowding`, `Multiobjective.crowdingDistance`, `Multiobjective.crowdingDistance_nonneg`, `Multiobjective.crowdingDistance_eq_top_of_strictMin`, `Multiobjective.crowdingDistance_eq_top_of_strictMax`, `Multiobjective.crowdingDistance_lt_top_of_strictInterior`, `Multiobjective.crowdingDistance_affine_invariant`, `Multiobjective.layerCrowding`, `Multiobjective.nsga2Le`, `Multiobjective.nsga2Select`, `Multiobjective.nsga2Select_subset`, `Multiobjective.card_nsga2Select`, `Multiobjective.frontZero_subset_nsga2Select`, `Multiobjective.nsga2Select_subset_frontZero`, `Multiobjective.frontZero_nsga2Select_eq_of_le`, `Multiobjective.witnessThreeLayerJ`, `Multiobjective.witnessCrowdingJ`, `Multiobjective.nonDominatedLayers_witnessThreeLayerJ`, `Multiobjective.ranks_witnessThreeLayerJ`, `Multiobjective.elitism_witnessThreeLayerJ`, `Multiobjective.sharpness_witnessThreeLayerJ`, `Multiobjective.crowdingDistance_witnessCrowdingJ_zero`, `Multiobjective.crowdingDistance_witnessCrowdingJ_one`, `Multiobjective.crowdingDistance_witnessCrowdingJ_two`, `Multiobjective.crowdingDistance_witnessCrowdingJ_three`, `Multiobjective.nsga2Select_witnessCrowdingJ_three`, `Multiobjective.coordCrowding_const_witness`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*


### Nonsmooth Clarke Pareto Criticality and Multiobjective KKT Necessity

`PaperLib.Optimization.Multiobjective.NonsmoothCriticality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/NonsmoothCriticality.lean) · 19 public theorems · 2 definitions · 767 lines

This module develops first-order nonsmooth Pareto criticality (Clarke KKT stationarity) for locally Lipschitz multiobjective optimization problems `J : E → ι → ℝ` on real normed and inner product spaces:

1. **Clarke Pareto criticality**: `Multiobjective.IsClarkeParetoCritical` (`0 ∈ convexHull ℝ (⋃ i, ∂_C J_i(x))`) and `Multiobjective.clarkeParetoCriticalSet`, together with convex-union simplex multiplier decompositions on normed spaces and generalized/limiting gradient characterizations on real Hilbert spaces.
2. **Smooth collapse**: equivalence with smooth Pareto criticality `Multiobjective.IsParetoCritical` whenever every coordinate objective is strictly Fréchet differentiable at `x`.
3. **Nonsmooth Clarke KKT necessity**: unconstrained local weak Pareto efficiency (hence local efficiency, global weak efficiency, and global efficiency) implies Clarke Pareto criticality, proved via max-improvement Fermat optimality, weak*-compactness of the convex hull in `WeakDual ℝ E`, and geometric Hahn–Banach separation.
4. **Weighted-sum Clarke stationarity**: Clarke stationarity (and unconstrained local minimality) of nonnegative simplex scalarizations implies Clarke Pareto criticality.

**Main definitions**

- `Multiobjective.IsClarkeParetoCritical`: first-order Clarke Pareto criticality `0 ∈ convexHull ℝ (⋃ i, ∂_C J_i(x))` for `J : E → ι → ℝ`.
- `Multiobjective.clarkeParetoCriticalSet`: the set `{x | IsClarkeParetoCritical J x}` of Clarke Pareto-critical points.

**Main results**

- `Multiobjective.mem_convexHull_iUnion_iff_exists_weights`, `Multiobjective.isClarkeParetoCritical_of_exists_weights`, `Multiobjective.isClarkeParetoCritical_iff_exists_weights`: finite simplex multiplier characterizations of Clarke Pareto criticality.
- `Multiobjective.isClarkeParetoCritical_iff_convexHull_clarkeGradSubdiff`, `Multiobjective.isClarkeParetoCritical_of_exists_weights_grad`, `Multiobjective.isClarkeParetoCritical_iff_exists_weights_grad`, `Multiobjective.convexHull_limitingGrad_eq_clarkeGradSubdiff`: Hilbert-space generalized gradient and finite-dimensional limiting gradient characterizations.
- `Multiobjective.IsParetoCritical.isClarkeParetoCritical_of_hasStrictFDerivAt`, `Multiobjective.isClarkeParetoCritical_iff_isParetoCritical_of_hasStrictFDerivAt`: collapse to smooth Pareto criticality under strict Fréchet differentiability.
- `Multiobjective.IsLocallyWeaklyEfficient.isClarkeParetoCritical`, `Multiobjective.IsLocallyEfficient.isClarkeParetoCritical`, `Multiobjective.IsWeaklyEfficient.isClarkeParetoCritical`, `Multiobjective.IsEfficient.isClarkeParetoCritical`: nonsmooth Clarke KKT necessity for unconstrained local and global Pareto efficiency.
- `Multiobjective.isClarkeParetoCritical_of_zero_mem_clarkeSubdiff_weightedObj`, `Multiobjective.isClarkeParetoCritical_of_isLocalMin_weightedObj`: weighted-sum Clarke stationarity sufficiency.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Fliege & Svaiter 2000](https://doi.org/10.1007/s001860000043), *Steepest descent methods for multicriteria optimization*; [Maeda 1994](https://doi.org/10.1007/bf02207776), *Constraint qualifications in multiobjective optimization problems: Differentiable case*


### Outcome Epigraphs, Normal Sets, and Boundary Attainment in Multiobjective Optimization

`PaperLib.Optimization.Multiobjective.OutcomeEpigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/OutcomeEpigraph.lean) · 36 public theorems · 2 definitions · 778 lines

This module develops orthant-normal sets in the objective space `ι → ℝ`, automatic isotonicity of continuous strictly dominance-monotone functions on upper (reverse-normal / free-disposal) sets, the algebraic and topological boundary structure of the outcome epigraph `Multiobjective.upperImage` (`J '' S + Set.Ici 0`), and Tuy-type boundary attainment and optimal-set equivalence under standard Lean axioms:

- **Nonnegative orthant and orthant-normal sets**: closedness of `Set.Ici (0 : ι → ℝ)` (`isClosed_Ici_zero`), `IsNormalInNonneg` (downward-closed subsets truncated at the nonnegative orthant in monotonic optimization), origin-anchored box normality `isNormalInNonneg_Icc_zero`, shifted-box downward closure `mem_Icc_of_le`, positive-lower-bound failure `not_isNormalInNonneg_Icc_of_pos`, and emptiness of untruncated lower sets inside `Set.Ici 0` (`eq_empty_of_subset_Ici_zero_of_isLowerSet`).
- **Strict dominance monotonicity and automatic isotonicity**: `IsStrictlyMonotoneDomOn`, coordinate evaluation `isStrictlyMonotoneDomOn_eval`, failure on constant maps `not_isStrictlyMonotoneDomOn_const`, and `IsStrictlyMonotoneDomOn.monotoneOn_of_continuousOn`, establishing that every continuous strictly dominance-monotone real-valued function on an upper set `IsUpperSet H` is automatically monotone with respect to the componentwise product order.
- **Outcome epigraph structure and boundary characterization**: reduction to image sets `upperImage_eq_upperImage_image`, upper-set property `isUpperSet_upperImage`, idempotence `upperImage_id_idem`, Minkowski-sum representations `upperImage_id_eq_add` and `upperImage_eq_image_add`, closedness `isClosed_upperImage_id_of_isCompact` and `isClosed_upperImage_of_isCompact`, weak-Pareto trace identities `weakParetoSet_upperImage_id_inter` and `weakParetoSet_upperImage_inter_image`, boundary inclusion `weakParetoSet_subset_frontier`, boundary identity `frontier_eq_weakParetoSet_of_isClosed_isUpperSet` for closed upper sets over finite index types, and the open-ray sharpness counterexample `not_isClosed_upperImage_Ioi`.
- **Boundary attainment and optimal-solution-set equivalence**: diagonal-ray boundary projection `exists_mem_weakParetoSet_le_of_isClosed_isUpperSet`, equality of global minimizer sets over `weakParetoSet H id ∩ Q` and `H ∩ Q` for orthant-normal sets (`minSet_weakParetoSet_inter_eq_of_isNormalInNonneg`) and untruncated lower sets (`minSet_weakParetoSet_inter_eq_of_isLowerSet`), and compact dominance descent to the Pareto and weak Pareto sets (`exists_mem_paretoSet_le_of_isCompact` and `exists_mem_weakParetoSet_le_of_isCompact`).

**Main declarations**

- `Multiobjective.isClosed_Ici_zero`, `Multiobjective.IsNormalInNonneg`, `Multiobjective.isNormalInNonneg_Icc_zero`, `Multiobjective.mem_Icc_of_le`, `Multiobjective.not_isNormalInNonneg_Icc_of_pos`, `Multiobjective.eq_empty_of_subset_Ici_zero_of_isLowerSet`.
- `Multiobjective.IsStrictlyMonotoneDomOn`, `Multiobjective.isStrictlyMonotoneDomOn_eval`, `Multiobjective.not_isStrictlyMonotoneDomOn_const`, `Multiobjective.IsStrictlyMonotoneDomOn.monotoneOn_of_continuousOn`.
- `Multiobjective.subset_upperImage_id`, `Multiobjective.upperImage_eq_upperImage_image`, `Multiobjective.isUpperSet_upperImage`, `Multiobjective.upperImage_id_idem`, `Multiobjective.upperImage_subset_Ici_zero`, `Multiobjective.upperImage_id_subset_Ici_zero`, `Multiobjective.upperImage_id_eq_add`, `Multiobjective.upperImage_eq_image_add`, `Multiobjective.isClosed_upperImage_id_of_isCompact`, `Multiobjective.isClosed_upperImage_of_isCompact`, `Multiobjective.weakParetoSet_image_id`, `Multiobjective.weakParetoSet_upperImage_id_inter`, `Multiobjective.weakParetoSet_upperImage_inter_image`, `Multiobjective.weakParetoSet_subset_frontier`, `Multiobjective.frontier_eq_weakParetoSet_of_isClosed_isUpperSet`, `Multiobjective.not_isClosed_upperImage_Ioi`.
- `Multiobjective.exists_mem_weakParetoSet_le_of_isClosed_isUpperSet`, `Multiobjective.minSet_weakParetoSet_inter_eq_of_isNormalInNonneg`, `Multiobjective.minSet_weakParetoSet_inter_eq_of_isLowerSet`, `Multiobjective.exists_mem_paretoSet_le_of_isCompact`, `Multiobjective.exists_mem_weakParetoSet_le_of_isCompact`.

**Sources**: [Luc 1989](https://doi.org/10.1007/978-3-642-50280-4), *Theory of Vector Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*


### Polynomial Recession, Euclidean Coefficient Spaces, and Sequential Asymptotic Cones

`PaperLib.Optimization.Multiobjective.PolynomialRecession` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/PolynomialRecession.lean) · 61 public theorems · 7 definitions · 1,118 lines

This module develops the recession polynomial (leading homogeneous part) of multivariate polynomials, asymptotic division-by-power limit theorems over `ℝ`, the Euclidean `ℓ₂` coefficient space `MvPolynomial.BoundedDegreePoly` of real polynomials of bounded total degree, Euler's homogeneous identity for Euclidean Fréchet derivatives and gradients, and sequential/compactness characterizations of `asymptoticCone ℝ K` in finite-dimensional real normed spaces:

- **Recession polynomials**: `MvPolynomial.recessionPoly p := homogeneousComponent p.totalDegree p`, identification `recessionPoly_eq_weightInitialForm_one` with `MvPolynomial.weightInitialForm 1`, homogeneity, nonvanishing equivalence, degree invariance, scaling homogeneity `eval (t • x) (recessionPoly p) = t ^ p.totalDegree * eval x (recessionPoly p)`, vanishing at the origin in positive degree, and stability under lower-degree perturbation.
- **Asymptotic limit theorems over `ℝ`**: sequential and filter-general convergence of `eval (x k) (pSeq k) / (t k) ^ d` to `eval v (homogeneousComponent d p)` when `t → +∞`, `(t k)⁻¹ • x k → v`, and `pSeq → p` coefficientwise with uniformly bounded degree `≤ d`, yielding the constant-polynomial recession limit, the Definition-style `t • x` ray limit, joint polynomial-point convergence, and homogeneous-component stability.
- **Euclidean coefficient space `BoundedDegreePoly σ d`**: bundled polynomials of total degree at most `d` over `ℝ`, equipped with canonical `AddCommGroup`, `Module ℝ`, finite-dimensional `ℓ₂` coefficient `NormedAddCommGroup` / `InnerProductSpace ℝ` / `ProperSpace` structure (via `EuclideanSpace ℝ {m : σ →₀ ℕ // m.degree ≤ d}`), exact dimension `(d + |σ| choose |σ|)`, coefficientwise convergence equivalence, joint continuity of evaluation, and openness of the maximal-degree locus `{p | p.toPoly.totalDegree = d}`.
- **Euclidean Euler identities**: `MvPolynomial.hasFDerivAt_eval_euclidean`, `MvPolynomial.differentiable_eval_euclidean`, `MvPolynomial.fderiv_eval_isHomogeneous_self`, `MvPolynomial.fderiv_eval_recessionPoly_self`, and `MvPolynomial.inner_gradient_eval_recessionPoly_self`.
- **Sequential asymptotic cones and boundedness**: `Multiobjective.mem_asymptoticCone_iff_exists_seq`, `Multiobjective.exists_unit_asymptotic_dir_of_not_isBounded`, and `Multiobjective.isBounded_iff_asymptoticCone_eq_singleton_zero`.

**Main declarations**

- `MvPolynomial.recessionPoly`, `MvPolynomial.recessionPoly_eq_weightInitialForm_one`, `MvPolynomial.isHomogeneous_recessionPoly`, `MvPolynomial.recessionPoly_ne_zero_iff`, `MvPolynomial.totalDegree_recessionPoly`, `MvPolynomial.recessionPoly_eq_self_of_isHomogeneous`, `MvPolynomial.eval_recessionPoly_smul`, `MvPolynomial.recessionPoly_add_of_totalDegree_lt`.
- `MvPolynomial.tendsto_eval_div_pow_homogeneousComponent`, `MvPolynomial.tendsto_eval_div_pow_recessionPoly`, `MvPolynomial.tendsto_eval_smul_div_pow_recessionPoly`, `MvPolynomial.tendsto_eval_seq`, `MvPolynomial.tendsto_eval_homogeneousComponent_div_pow`.
- `MvPolynomial.BoundedDegreePoly`, `MvPolynomial.BoundedDegreePoly.norm_eq_sqrt_sum_sq`, `MvPolynomial.BoundedDegreePoly.tendsto_iff_coeff`, `MvPolynomial.BoundedDegreePoly.continuous_coeff`, `MvPolynomial.BoundedDegreePoly.continuous_eval`, `MvPolynomial.BoundedDegreePoly.isOpen_totalDegree_eq`, `MvPolynomial.BoundedDegreePoly.recessionPoly_eq_homogeneousComponent`.
- `MvPolynomial.hasFDerivAt_eval_euclidean`, `MvPolynomial.differentiable_eval_euclidean`, `MvPolynomial.fderiv_eval_isHomogeneous_self`, `MvPolynomial.fderiv_eval_recessionPoly_self`, `MvPolynomial.inner_gradient_eval_recessionPoly_self`.
- `Multiobjective.mem_asymptoticCone_iff_exists_seq`, `Multiobjective.exists_unit_asymptotic_dir_of_not_isBounded`, `Multiobjective.isBounded_iff_asymptoticCone_eq_singleton_zero`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*


### Proper Efficiency, Weighted-Sum Scalarization, and Convex Alternatives

`PaperLib.Optimization.Multiobjective.ProperEfficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/ProperEfficiency.lean) · 49 public theorems · 4 definitions · 882 lines

This module develops Geoffrion and Benson proper efficiency for real-valued multiobjective optimization over a decision space `U`, feasible set `S : Set U`, criterion index type `ι`, and objective map `J : U → ι → ℝ`, together with the closed convex cone supporting-hyperplane lemma and the Fan–Glicksberg–Hoffman / Rockafellar theorem of the alternative for convex systems:

- **Upper images and projected cones**: `upperImage S J`, `projectedCone K`, closedness, positive homogeneity, and convexity under convex feasible sets and componentwise convex objectives.
- **Geoffrion and Benson proper efficiency**: `IsGeoffrionProperlyEfficient`, `IsBensonProperlyEfficient`, division-form equivalence, monotonicity under feasible restriction, single-objective collapse, and the general (nonconvex) finite-dimensional equivalence `isGeoffrionProperlyEfficient_iff_isBensonProperlyEfficient`.
- **Weighted-sum scalarization and cone separation**: strictly positive supporting vectors for closed convex cones disjoint from the nonpositive orthant (`{0}` intersection), unconditional sufficiency of positive weighted-sum minimizers for Geoffrion proper efficiency, and full necessity-and-sufficiency characterization in the convex regime.
- **Convex theorem of the alternative and weak-efficiency scalarization**: the Fan–Glicksberg–Hoffman / Rockafellar alternative `not_exists_lt_iff_exists_nonneg_sum_one_nonneg` and its immediate corollary characterizing convex weak Pareto efficiency via nonnegative normalized weighted sums.
- **Separation and sharpness witnesses**: explicit witnesses on the unit disk in `ℝ²` separating Pareto efficiency from Geoffrion/Benson proper efficiency, together with a nonconvex witness showing sharpness of convexity in Geoffrion's weighted-sum necessity theorem.

**Main declarations**

- `Multiobjective.upperImage`, `Multiobjective.convex_upperImage`, `Multiobjective.projectedCone`, `Multiobjective.isClosed_projectedCone`, `Multiobjective.smul_mem_projectedCone`, `Multiobjective.convex_projectedCone`.
- `Multiobjective.IsGeoffrionProperlyEfficient`, `Multiobjective.IsBensonProperlyEfficient`, `Multiobjective.isGeoffrionProperlyEfficient_iff_div`, `Multiobjective.IsBensonProperlyEfficient.isEfficient`, `Multiobjective.isGeoffrionProperlyEfficient_iff_isBensonProperlyEfficient`.
- `Multiobjective.exists_pos_weights_forall_sum_nonneg_of_closed_convex_cone`, `Multiobjective.isGeoffrionProperlyEfficient_of_isMinOn_weightedObj`, `Multiobjective.exists_pos_weights_isMinOn_weightedObj_of_isBensonProperlyEfficient`, `Multiobjective.exists_pos_weights_isMinOn_weightedObj_of_isGeoffrionProperlyEfficient`, `Multiobjective.isGeoffrionProperlyEfficient_iff_exists_pos_weights_isMinOn`, `Multiobjective.isGeoffrionProperlyEfficient_iff_exists_pos_weights_sum_one_isMinOn`.
- `Multiobjective.exists_nonneg_sum_one_forall_nonneg_of_forall_not_lt`, `Multiobjective.not_exists_lt_iff_exists_nonneg_sum_one_nonneg`, `Multiobjective.isWeaklyEfficient_iff_exists_nonneg_sum_one_isMinOn`.
- `Multiobjective.exists_isEfficient_not_isGeoffrionProperlyEfficient`, `Multiobjective.exists_isGeoffrionProperlyEfficient_not_isMinOn_weightedObj`, `Multiobjective.exists_nontrivial_isGeoffrionProperlyEfficient`, `Multiobjective.exists_nontrivial_isBensonProperlyEfficient`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Luc 1989](https://doi.org/10.1007/978-3-642-50280-4), *Theory of Vector Optimization*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*


### Reference Point Goal Programming and Signed Achievement Scalarization

`PaperLib.Optimization.Multiobjective.ReferencePoint.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/ReferencePoint/Basic.lean) · 79 public theorems · 4 definitions · 1,016 lines

This module develops Wierzbicki–Ogryczak signed achievement scalarization, augmented reference point goal programming (`rgpObj`), exact linear epigraph reformulation, and Pareto / proper efficiency characterizations over a decision space `U`, feasible set `S : Set U`, finite nonempty criterion index type `ι`, objective map `J : U → ι → ℝ`, weights `w : ι → ℝ`, and reference point `g : ι → ℝ`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Multiobjective.achievementObj`: signed Wierzbicki–Ogryczak achievement scalarization `max_{i ∈ ι} w i * (J u i - g i)`.
- `Multiobjective.rgpObj`: augmented reference point goal programming scalarization `achievementObj w g J u + ε * ∑ i, w i * (J u i - g i)`.
- `Multiobjective.IsRgpEpigraphFeasible`, `Multiobjective.rgpEpigraphObj`: linear-programming epigraph feasibility predicate and objective for reference point goal programming.

**Main results**

- `Multiobjective.achievementObj_le_chebyshevObj`, `Multiobjective.achievementObj_mono`, `Multiobjective.rgpObj_mono`, `Multiobjective.rgpObj_lt_of_stronglyDominates`, `Multiobjective.rgpObj_lt_of_lt`: Chebyshev comparison and unconditional dominance monotonicity.
- `Multiobjective.isWeaklyEfficient_of_isMinOn_achievementObj`, `Multiobjective.isEfficient_of_unique_isMinOn_achievementObj`, `Multiobjective.isWeaklyEfficient_of_isMinOn_rgpObj`, `Multiobjective.isEfficient_of_isMinOn_rgpObj`, `Multiobjective.isGeoffrionProperlyEfficient_of_isMinOn_rgpObj`, `Multiobjective.isBensonProperlyEfficient_of_isMinOn_rgpObj`: weak, strict, Geoffrion, and Benson proper efficiency of signed achievement and RGP minimizers.
- `Multiobjective.isWeaklyEfficient_iff_isMinOn_achievementObj_self`, `Multiobjective.isMinOn_achievementObj_inv_sub_of_isWeaklyEfficient`, `Multiobjective.isGeoffrionProperlyEfficient_iff_exists_eps_pos_isMinOn_rgpObj_self`, `Multiobjective.isBensonProperlyEfficient_iff_exists_eps_pos_isMinOn_rgpObj_self`: unconditional non-convex completeness characterizations.
- `Multiobjective.rgpObj_le_rgpEpigraphObj`, `Multiobjective.isRgpEpigraphFeasible_and_isMinOn_rgpEpigraphObj_iff`, `Multiobjective.isGeoffrionProperlyEfficient_of_isMinOn_rgpEpigraph`, `Multiobjective.isBensonProperlyEfficient_of_isMinOn_rgpEpigraph`: exact RGP epigraph LP minimizer equivalence and efficiency transfer.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Burachik, Kaya & Rizvi 2013](https://doi.org/10.1007/s10957-013-0346-0), *A New Scalarization Technique to Approximate Pareto Fronts of Problems with Disconnected Feasible Sets*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*


### Maximization Reference Point Goal Programming and Scenario Attainment

`PaperLib.Optimization.Multiobjective.ReferencePoint.MaxScenario` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/ReferencePoint/MaxScenario.lean) · 80 public theorems · 15 definitions · 1,069 lines

This module develops Pareto trade-offs, maximization Geoffrion proper efficiency, negation duality (`J ↔ -J`), maximization signed achievement and augmented reference point goal programming (`maxRgpObj`), exact linear epigraph reformulation with its sign-reversal counterexample, and scenario-based multiobjective efficiency and attainment regions over a decision space `U`, feasible set `S : Set U`, criterion index type `ι`, and scenario index type `Ω`, building on `StronglyMaxDominates`, `IsWeaklyMaxEfficient`, and `IsMaxEfficient` from `PaperLib.Optimization.Multiobjective.Linear.Scalarization`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Multiobjective.IsMaxTradeOff`: coordinatewise incomparability predicate `¬ y ≤ z ∧ ¬ z ≤ y`.
- `Multiobjective.IsMaxGeoffrionProperlyEfficient`: maximization Pareto efficiency together with a uniform trade-off bound `M > 0`.
- `Multiobjective.maxAchievementObj`, `Multiobjective.maxRgpObj`: maximization signed achievement `max_{i ∈ ι} w i * (g i - J u i)` and augmented RGP scalarization.
- `Multiobjective.IsMaxRgpEpigraphFeasible`, `Multiobjective.maxRgpEpigraphSet`, `Multiobjective.maxRgpEpigraphObj`: linear-programming epigraph feasibility predicate, feasible set, and objective for maximization RGP.
- `Multiobjective.uncurryScenarioObj`, `Multiobjective.IsScenarioEfficient`, `Multiobjective.IsScenarioMaxEfficient`: uncurried scenario objectives and cross-scenario minimization/maximization Pareto efficiency.
- `Multiobjective.scenarioAttainmentSet`, `Multiobjective.bestAttainmentRegion`, `Multiobjective.worstAttainmentRegion`, `Multiobjective.scenarioAttainmentCount`: scenario-based attainment sets, counts, and best/worst attainment regions.

**Main results**

- `Multiobjective.stronglyMaxDominates_neg_iff`, `Multiobjective.isMaxGeoffrionProperlyEfficient_iff_neg`: negation duality identifying maximization efficiency of `J` with minimization efficiency of `-J`.
- `Multiobjective.isWeaklyMaxEfficient_of_isMinOn_maxRgpObj`, `Multiobjective.isMaxGeoffrionProperlyEfficient_of_isMinOn_maxRgpObj`, `Multiobjective.isMaxEfficient_of_isMinOn_maxRgpObj`: weak, strict, and Geoffrion proper efficiency of feasible `maxRgpObj` minimizers without convexity.
- `Multiobjective.isMinOn_maxRgpEpigraph_iff`, `Multiobjective.mem_and_isMinOn_maxRgpObj_iff_epigraph`, `Multiobjective.isMaxGeoffrionProperlyEfficient_of_isMinOn_maxRgpEpigraph`: exact maximization RGP epigraph minimizer equivalence and efficiency transfer.
- `Multiobjective.maxRgp_signReversal_wrongSign_uniqueMin`, `Multiobjective.maxRgp_signReversal_rightSign_uniqueMin`: sign-reversal counterexample showing that using `J u i - δ i = g i` for maximization selects a strongly dominated decision, whereas `J u i + δ i = g i` recovers the unique Geoffrion properly efficient maximizer.
- `Multiobjective.isScenarioMaxEfficient_of_isMinOn_maxRgpObj`, `Multiobjective.worstAttainmentRegion_subset_bestAttainmentRegion`, `Multiobjective.mem_worstAttainmentRegion_singleton_iff_le_inf'`: scenario RGP efficiency and attainment region calculus.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Ehrgott, Ide & Schöbel 2014](https://doi.org/10.1016/j.ejor.2014.03.013), *Minmax robustness for multi-objective optimization problems*; [Burachik, Kaya & Rizvi 2013](https://doi.org/10.1007/s10957-013-0346-0), *A New Scalarization Technique to Approximate Pareto Fronts of Problems with Disconnected Feasible Sets*


### Reference-Point Niching and NSGA-III Environmental Selection

`PaperLib.Optimization.Multiobjective.ReferencePointNiching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/ReferencePointNiching.lean) · 33 public theorems · 11 definitions · 991 lines

Flags: 2 formalization caveats

Euclidean reference-ray projection, perpendicular distance, adaptive reference-point perturbation, nearest-ray niche association, and Deb–Jain (2014) NSGA-III reference-point niching environmental selection over finite populations:

- `toObjEuclidean`: canonical embedding of `Fin m → ℝ` into `EuclideanSpace ℝ (Fin m)`.
- `refLineProj`, `perpRefDist`: orthogonal projection `(⟪y, r⟫_ℝ / ‖r‖ ^ 2) • r` onto the ray spanned by `r`, orthogonal residual `inner ℝ (y - refLineProj y r) r = 0`, Pythagorean decomposition `‖y‖ ^ 2 = ‖refLineProj y r‖ ^ 2 + perpRefDist y r ^ 2`, and nonzero scalar ray invariance `refLineProj y (c • r) = refLineProj y r` and `perpRefDist y (c • r) = perpRefDist y r`.
- `perturbRefPoint`, `adaptRefPoints`: additive reference-point perturbation `r + Δr` and adaptive reference set augmentation `Rset ∪ Rset.image fun r ↦ perturbRefPoint r (delta r)`.
- `associatedRefPoint`, `nicheCount`: nearest reference-point selection under `perpRefDist` and fiberwise niche occupancy count `ρ_r` satisfying `∑ r ∈ Rset, nicheCount Rset obj S r = S.card`.
- `nsga3Select`: environmental selection combining `Multiobjective.nonDominatedLayers` with minimum niche-count reference-point selection on the critical front (`nsga3Select_subset`, `card_nsga3Select`, `nsga3Select_empty`, `nsga3Select_of_card_le`, `frontZero_subset_nsga3Select`, `nsga3Select_subset_frontZero`, `frontZero_nsga3Select_eq_of_le`).
- `nsga3_niche_diversity_witness`: concrete non-degenerate `Fin 3` / `Fin 2` witness demonstrating perpendicular projection, ray scale invariance, elitism, and niche-preserving selection across distinct reference rays.

**Main declarations**

- `Multiobjective.toObjEuclidean`, `Multiobjective.toObjEuclidean_def`, `Multiobjective.toObjEuclidean_apply`, `Multiobjective.refLineProj`, `Multiobjective.refLineProj_def`, `Multiobjective.refLineProj_zero`, `Multiobjective.inner_sub_refLineProj_self`, `Multiobjective.refLineProj_smul_right`, `Multiobjective.perpRefDist`, `Multiobjective.perpRefDist_def`, `Multiobjective.perpRefDist_nonneg`, `Multiobjective.perpRefDist_zero`, `Multiobjective.norm_sq_eq_refLineProj_add_perpRefDist_sq`, `Multiobjective.perpRefDist_smul_right`, `Multiobjective.perturbRefPoint`, `Multiobjective.perturbRefPoint_def`, `Multiobjective.perturbRefPoint_apply`, `Multiobjective.adaptRefPoints`, `Multiobjective.adaptRefPoints_def`, `Multiobjective.mem_adaptRefPoints_iff`, `Multiobjective.subset_adaptRefPoints`, `Multiobjective.adaptRefPoints_nonempty`, `Multiobjective.associatedRefPoint`, `Multiobjective.associatedRefPoint_def`, `Multiobjective.associatedRefPoint_empty`, `Multiobjective.associatedRefPoint_mem`, `Multiobjective.perpRefDist_associatedRefPoint_le`, `Multiobjective.nicheCount`, `Multiobjective.nicheCount_def`, `Multiobjective.nicheCount_empty`, `Multiobjective.nicheCount_singleton`, `Multiobjective.sum_nicheCount_eq_card`, `Multiobjective.nsga3Select`, `Multiobjective.nsga3Select_subset`, `Multiobjective.card_nsga3Select`, `Multiobjective.nsga3Select_empty`, `Multiobjective.nsga3Select_of_card_le`, `Multiobjective.frontZero_subset_nsga3Select`, `Multiobjective.nsga3Select_subset_frontZero`, `Multiobjective.frontZero_nsga3Select_eq_of_le`, `Multiobjective.nsga3_niche_diversity_witness`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Burachik, Kaya & Rizvi 2013](https://doi.org/10.1007/s10957-013-0346-0), *A New Scalarization Technique to Approximate Pareto Fronts of Problems with Disconnected Feasible Sets*


### Box-Simplex Weight Uncertainty and Robust Weighted-Sum Scalarization

`PaperLib.Optimization.Multiobjective.RobustWeightedSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/RobustWeightedSum.lean) · 88 public theorems · 8 definitions · 1,078 lines

Flags: 1 formalization caveat

This module develops box-constrained simplex weight uncertainty sets, empirical order-statistic nonemptiness via pigeonhole counting, and minimax robust weighted-sum (McRow) scalarization over a decision space `U`, feasible set `S : Set U`, finite criterion index type `ι`, and objective map `J : U → ι → ℝ`:

- **Box-constrained simplex weight uncertainty (`boxUncertaintySet`)**: equivalence with `BoxProjection.boxSimplexSet` via effective lower bounds `fun i ↦ max 0 (l i)`, explicit interpolation witness `boxUncertaintyWitness`, nonemptiness characterization, convexity, compactness, closedness, finite polyhedral representation via `TauCeti.polyhedron`, extreme-point finiteness via `TauCeti.mem_extremePoints_polyhedron_iff`, and exact Krein–Milman convex-hull recovery `convexHull ℝ (Set.extremePoints ℝ (boxUncertaintySet l u)) = boxUncertaintySet l u`.
- **Empirical counting and order-statistic nonemptiness**: pigeonhole bounds showing that whenever fewer than `K` samples violate lower (resp. upper) coordinate bounds across all criteria, the lower-bound sum is at most `1` (resp. upper-bound sum is at least `1`); order-statistic nonemptiness using `TauCeti.orderStatistic` under `∑ i, (lo i : ℕ) < K` and `∑ i, (K - 1 - (hi i : ℕ)) < K`; and a sharp `Fin 3` (`K = 3`) counterexample at equality.
- **Robust weighted-sum scalarization (`worstWeightedObj`)**: guarded supremum API, compactness attainment, convex-hull vertex reduction and finite vertex attainment, exact epigraph reformulation (`robustEpigraph`), and Pareto / weak Pareto efficiency of robust minimizers.
- **Bi-objective interval reduction, break-even switching, and performance metrics**: reduction of `worstWeightedObj` on `weightInterval L U` to the maximum of the two endpoints, exact break-even switching threshold `Δc / (Δw + Δc) ∈ (0, 1)`, sample-mean linearity of `weightedObj`, and guarded nonnegativity of relative mean loss and worst-case gain.
- **Separating witnesses and non-lower-convex-hull selection**: positive and negative witnesses for `boxUncertaintySet` and `robustEpigraph` on `Fin 2 → ℝ`, sharpness of the pigeonhole bound at `Fin 3`, and an explicit three-point set `{![0, 1], ![1, 0], ![3 / 5, 3 / 5]}` whose midpoint minimizes no fixed nonnegative nonzero weighted sum yet is the unique McRow minimizer over the full simplex `weightInterval 0 1`.

**Main declarations**

- `Multiobjective.boxUncertaintySet`, `Multiobjective.boxUncertaintyWitness`, `Multiobjective.boxUncertaintySet_nonempty_iff`, `Multiobjective.convex_boxUncertaintySet`, `Multiobjective.isCompact_boxUncertaintySet`, `Multiobjective.boxUncertaintySet_eq_polyhedron`, `Multiobjective.finite_extremePoints_boxUncertaintySet`, `Multiobjective.convexHull_extremePoints_boxUncertaintySet`.
- `Multiobjective.sum_lower_le_one_of_card_lt`, `Multiobjective.one_le_sum_upper_of_card_lt`, `Multiobjective.exists_mem_boxUncertaintySet_of_card_lt`, `Multiobjective.boxUncertaintySet_nonempty_of_orderStatistic`, `Multiobjective.boxUncertaintySet_nonempty_of_orderStatistic_uniform`.
- `Multiobjective.worstWeightedObj`, `Multiobjective.robustEpigraph`, `Multiobjective.worstWeightedObj_eq_of_convexHull_eq`, `Multiobjective.exists_mem_vertex_eq_worstWeightedObj`, `Multiobjective.exists_extremePoint_eq_worstWeightedObj_boxUncertaintySet`, `Multiobjective.isMinOn_worstWeightedObj_iff_epigraph`, `Multiobjective.isWeaklyEfficient_of_isMinOn_worstWeightedObj`, `Multiobjective.isEfficient_of_unique_isMinOn_worstWeightedObj`.
- `Multiobjective.weightInterval`, `Multiobjective.worstWeightedObj_weightInterval`, `Multiobjective.breakEven_mem_Ioo`, `Multiobjective.breakEven_lt_iff`, `Multiobjective.mean_weightedObj_eq_weightedObj_mean`, `Multiobjective.mean_weightedObj_relativeLoss_nonneg`, `Multiobjective.worstWeightedObj_gain_nonneg`.
- `Multiobjective.orderStatistic_sharpness_sum_eq`, `Multiobjective.not_isMinOn_weightedObj_nonConvexHullSet_mid`, `Multiobjective.isUniqueMinOn_worstWeightedObj_nonConvexHullSet_mid`.

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Ehrgott, Ide & Schöbel 2014](https://doi.org/10.1016/j.ejor.2014.03.013), *Minmax robustness for multi-objective optimization problems*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*


### Singleton Reductions, External-Stability Invariance, and Separation of Set Relations

`PaperLib.Optimization.Multiobjective.SetInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/SetInvariance.lean) · 31 public theorems · 0 definitions · 355 lines

This module establishes singleton reductions, external-stability congruence theorems, and planar separation witnesses for Kuroiwa–Eichfelder set-optimization relations.

**Main results**

- `Multiobjective.setUpperLe_singleton_iff`, `Multiobjective.setUpperLt_singleton_iff`, `Multiobjective.setLowerLe_singleton_iff`, `Multiobjective.setLowerLt_singleton_iff`, `Multiobjective.SetOrderSpec.le_upper_singleton_iff`, `Multiobjective.SetOrderSpec.lt_upper_singleton_iff`, `Multiobjective.SetOrderSpec.le_lower_singleton_iff`, `Multiobjective.SetOrderSpec.lt_lower_singleton_iff`, `Multiobjective.setMapLe_upper_singleton_iff`, `Multiobjective.setMapLe_lower_singleton_iff`: exact singleton collapse for upper and lower set relations and scenario-wise map dominance.
- `Multiobjective.setScalarMinLe_singleton_iff`, `Multiobjective.setScalarMinLt_singleton_iff`, `Multiobjective.setScalarMinLe_singleton_of_le`, `Multiobjective.setScalarMinLe_singleton_of_zero_lt`, `Multiobjective.setMapLe_scalarMin_singleton_of_le`, `Multiobjective.setScalarMinLt_singleton_of_stronglyDominates`, `Multiobjective.setScalarMinLt_singleton_of_ne_zero_of_stronglyDominates`, `Multiobjective.setScalarMinLt_singleton_counterexample_fin_two`, `Multiobjective.setScalarMinLe_singleton_counterexample_fin_two`, `Multiobjective.exists_setScalarMinLt_singleton_not_stronglyDominates`, `Multiobjective.exists_setScalarMinLe_singleton_not_le`: scalar-minimum singleton equivalences, forward monotonicity implications, and planar irreversibility witnesses.
- `Multiobjective.setLowerLe_congr_of_externalStability`, `Multiobjective.setLowerLt_congr_of_externalStability`, `Multiobjective.setScalarMinVal_eq_of_externalStability`, `Multiobjective.setScalarMinLe_congr_of_externalStability`, `Multiobjective.setScalarMinLt_congr_of_externalStability`, `Multiobjective.exists_externalStability_not_setUpperLe_congr`: external-stability invariance for lower and scalar-minimum relations and failure for the upper set relation.
- `Multiobjective.setUpperLe_not_setLowerLe_fin_two`, `Multiobjective.setLowerLe_not_setUpperLe_fin_two`, `Multiobjective.exists_compact_setUpperLe_not_setLowerLe`, `Multiobjective.exists_compact_setLowerLe_not_setUpperLe`: planar and compact separation between `SetUpperLe` and `SetLowerLe`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Cone Orders, Kuroiwa Set Relations, and Scalar Extended-Real Characterizations

`PaperLib.Optimization.Multiobjective.SetOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/SetOrder.lean) · 85 public theorems · 13 definitions · 847 lines

This module develops the order-theoretic and scalar extended-real foundations of set-valued optimization:

1. **Cone-induced orders, pointed minimality, and the nonnegative real cone**: `coneLe`, `nonnegRealCone`, and `IsConeMinimal` over additive groups and `ℝ`, with reflexivity, transitivity, pointed antisymmetry, compatibility with `ProperCone.ConeLe`, and scalar characterizations on `[0, ∞)`.
2. **Kuroiwa lower and upper set-order relations**: `SetLeL`, `SetLeU`, `IsLMinimalElem`, and `IsUMinimalElem` via Minkowski algebraic sums `B ⊆ A + C` and `A ⊆ B - C`, together with quantifier characterizations, preorder laws, negation duality, singleton order embeddings, and explicit non-antisymmetry witnesses on `ℝ`.
3. **Global and local solution concepts**: `IsGlobalVectorSol`, `IsGlobalLMinimalSol`, `IsGlobalUMinimalSol`, `IsLocalVectorSol`, `IsLocalLMinimalSol`, and `IsLocalUMinimalSol`, with seminormed ball characterizations and global-to-local implications.
4. **Scalar extended-real (`EReal`) calculus**: universal infimum and supremum monotonicity across arbitrary (possibly empty or unbounded) subsets of `ℝ`, strict-inequality converses, attainment and non-attainment criteria, closed-set equivalences, non-closedness counterexamples, and scalar optimality bridges.

**Main declarations**

- `PaperLib.Multiobjective.coneLe`, `PaperLib.Multiobjective.nonnegRealCone`, `PaperLib.Multiobjective.IsConeMinimal`.
- `PaperLib.Multiobjective.SetLeL`, `PaperLib.Multiobjective.SetLeU`, `PaperLib.Multiobjective.IsLMinimalElem`, `PaperLib.Multiobjective.IsUMinimalElem`.
- `PaperLib.Multiobjective.IsGlobalVectorSol`, `PaperLib.Multiobjective.IsGlobalLMinimalSol`, `PaperLib.Multiobjective.IsGlobalUMinimalSol`, `PaperLib.Multiobjective.IsLocalVectorSol`, `PaperLib.Multiobjective.IsLocalLMinimalSol`, `PaperLib.Multiobjective.IsLocalUMinimalSol`.
- `PaperLib.Multiobjective.sInf_coe_le_of_setLeL_Ici_zero`, `PaperLib.Multiobjective.sSup_coe_le_of_setLeU_Ici_zero`, `PaperLib.Multiobjective.setLeL_Ici_zero_of_sInf_coe_lt`, `PaperLib.Multiobjective.setLeU_Ici_zero_of_sSup_coe_lt`, `PaperLib.Multiobjective.setLeL_Ici_zero_of_sInf_coe_le_of_isClosed`, `PaperLib.Multiobjective.setLeU_Ici_zero_of_sSup_coe_le_of_isClosed`.

**Literature-linked results**

- *theorem, close match* — Establishes preorder and pointed-antisymmetry laws, Minkowski duality between lower and upper set orders, seminormed local optimality characterizations, and extended-real infimum/supremum equivalences. (85 declarations; Hernández & Rodríguez-Marín 2006; Chen & Jahn 1998)

**Sources**: [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Göpfert, Riahi, Tammer & Zălinescu 2003](https://doi.org/10.1007/b97568), *Variational Methods in Partially Ordered Spaces*; [Hernández & Rodríguez-Marín 2006](https://doi.org/10.1016/j.jmaa.2006.01.033), *Nonconvex scalarization in set optimization with set-valued maps*; [Chen & Jahn 1998](https://doi.org/10.1007/s001860050021), *Optimality conditions for set-valued optimization problems*


### Kuroiwa–Eichfelder Set-Optimization Preorders and Cone Characterizations

`PaperLib.Optimization.Multiobjective.SetPreorders` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/SetPreorders.lean) · 87 public theorems · 11 definitions · 727 lines

This module develops Kuroiwa–Eichfelder upper-type and lower-type set relations over ordered criterion spaces, extended-real weighted scalar-minimum set relations over `Set (ι → ℝ)`, unified set-order dispatch (`SetOrderSpec`) and scenario-wise set-valued map dominance (`SetMapLe`), preorder structure, strict-to-weak hierarchy, and Minkowski cone-sum characterizations:

- **Set relations and unified order dispatch**: `SetUpperLe`, `SetUpperLt`, `SetLowerLe`, `SetLowerLt`, `setScalarMinVal` (valued in `EReal` so empty sets evaluate to `⊤`), `SetScalarMinLe`, `SetScalarMinLt`, compact attainment `exists_isMinOn_setScalarMinVal`, `SetOrderSpec`, and scenario-wise map dominance `SetMapLe`.
- **Preorder structure, strict-to-weak hierarchy, and cone characterizations**: `IsPreorder` instances on `Set (ι → α)` / `Set (ι → ℝ)` and `α → Set (ι → ℝ)`, unconditional strict-to-weak implications (`SetOrderSpec.le_of_lt`), subset/empty monotonicity, Minkowski cone-sum equivalences (`A ⊆ B - K` for upper relations, `B ⊆ A + K` for lower relations), and non-antisymmetry witnesses (`exists_setUpperLe_symm_ne`, `exists_setLowerLe_symm_ne`).

**Main declarations**

- `Multiobjective.SetUpperLe`, `Multiobjective.SetUpperLt`, `Multiobjective.SetLowerLe`, `Multiobjective.SetLowerLt`.
- `Multiobjective.setScalarMinVal`, `Multiobjective.exists_isMinOn_setScalarMinVal`, `Multiobjective.SetScalarMinLe`, `Multiobjective.SetScalarMinLt`.
- `Multiobjective.SetOrderSpec`, `Multiobjective.SetOrderSpec.le`, `Multiobjective.SetOrderSpec.lt`, `Multiobjective.SetMapLe`.
- `Multiobjective.instIsPreorderSetOrderSpecLe`, `Multiobjective.SetOrderSpec.le_of_lt`, `Multiobjective.setUpperLe_iff_subset_sub`, `Multiobjective.setUpperLt_iff_subset_sub`, `Multiobjective.setLowerLe_iff_subset_add`, `Multiobjective.setLowerLt_iff_subset_add`, `Multiobjective.SetUpperLt.irrefl_of_isCompact`, `Multiobjective.SetLowerLt.irrefl_of_isCompact`, `Multiobjective.exists_isMinOn_setScalarMin_iff_of_isCompact`, `Multiobjective.exists_setUpperLe_symm_ne`, `Multiobjective.exists_setLowerLe_symm_ne`.

**Sources**: [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Luc 1989](https://doi.org/10.1007/978-3-642-50280-4), *Theory of Vector Optimization*; [Gutiérrez, Jiménez, Miglierina & Molho 2014](https://doi.org/10.1007/s10898-014-0179-x), *Scalarization in set optimization with solid and nonsolid ordering cones*; [Ehrgott, Ide & Schöbel 2014](https://doi.org/10.1016/j.ejor.2014.03.013), *Minmax robustness for multi-objective optimization problems*


### Reference-Shifted Weighted-Constraint Scalarization and Pareto Filtering

`PaperLib.Optimization.Multiobjective.ShiftedWeightedConstraint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/ShiftedWeightedConstraint.lean) · 51 public theorems · 4 definitions · 1,031 lines

Flags: 1 formalization caveat

This module develops the reference-shifted weighted-constraint scalarization method (`P_w^k`) of Burachik, Kaya, and Rizvi for finite-criterion multiobjective optimization over a decision space `U`, feasible set `S : Set U`, finite criterion index type `ι`, and objective map `J : U → ι → ℝ` with an arbitrary reference vector `zStar : ι → ℝ`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Sector feasible sets and shifted subproblem objectives**: `weightedConstraintSector`, `shiftedWeightedObj`, and `IsShiftedWeightedConstraintOpt`, together with positive scalar rescaling invariance (`0 < c`) and two-criterion (`Fin 2`) reductions.
- **Covering, topology, and Chebyshev equivalence**: finite sector covering `iUnion_weightedConstraintSector`, closedness and compactness permanence (without separation axioms on `U`), Weierstrass attainment (`exists_isShiftedWeightedConstraintOpt_of_isCompact`), and sector–Chebyshev equivalence characterizing global minimizers of `chebyshevObj w zStar J` as cross-sector minimal solutions of `P_w^k` whenever `zStar ≤ J u` on `S`.
- **Strong-dominance transfer, bi-objective filtering, and general cross-sector filtering**: proving (for arbitrary `zStar : ι → ℝ`) that any feasible point strongly dominating a `P_w^k` sector optimum lies strictly outside sector `k` and yields strictly smaller shifted objective in its own sector `j ≠ k`; in the bi-objective case (`Fin 2`), any solution of `(P_w^0)` or `(P_w^1)` not strongly dominated by an optimal solution of the complementary sector is globally weakly Pareto efficient on `S`, while for arbitrary finite `ι` cross-sector minimal solutions are globally weakly Pareto efficient (and Pareto efficient under objective uniqueness). A 3-criterion counterexample demonstrates that pairwise dominance comparison among `{sol k}` alone does not suffice when `|ι| ≥ 3`.
- **Non-convex Pareto completeness**: exact recovery of every weakly Pareto-efficient and Pareto- efficient point via normalized strictly positive reciprocal weights `reciprocalSimplexWeights zStar J uStar ∈ posSimplexSet ι` under a strict lower utopia bound `zStar < J u`.
- **Separating counterexamples and non-convex recovery**: concrete finite counterexamples on `Fin 2 → ℝ`, `Fin 3 → ℝ`, and `[0, 1]` demonstrating dominated single-sector solutions, tied weak-vs-strict Pareto boundaries, 3-criterion pairwise-filtering failure, and recovery of non-scalarizable Pareto points on `{(1, 5), (5, 1), (4, 4)}` and the parabolic arc.

**Main definitions**

- `Multiobjective.weightedConstraintSector`: `k`-th reference-shifted weighted-constraint sector `{u ∈ S | ∀ i, w i * (J u i - zStar i) ≤ w k * (J u k - zStar k)}`.
- `Multiobjective.shiftedWeightedObj`: shifted scalar subproblem objective `u ↦ w k * (J u k - zStar k)`.
- `Multiobjective.IsShiftedWeightedConstraintOpt`: optimality predicate for `(P_w^k)`.
- `Multiobjective.reciprocalSimplexWeights`: normalized positive reciprocal weights `(J uStar i - zStar i)⁻¹ / ∑ j, (J uStar j - zStar j)⁻¹`.

**Main results**

- `Multiobjective.posSimplexSet_nonempty_iff`, `Multiobjective.uniformWeights_mem_posSimplexSet`, `Multiobjective.mem_posSimplexSet_fin_two_iff`.
- `Multiobjective.iUnion_weightedConstraintSector`, `Multiobjective.isClosed_weightedConstraintSector`, `Multiobjective.isCompact_weightedConstraintSector`, `Multiobjective.exists_isShiftedWeightedConstraintOpt_of_isCompact`.
- `Multiobjective.isMinOn_chebyshevObj_iff_exists_isShiftedWeightedConstraintOpt`, `Multiobjective.isWeaklyEfficient_of_isShiftedWeightedConstraintOpt_minimal`, `Multiobjective.isEfficient_of_isShiftedWeightedConstraintOpt_unique`.
- `Multiobjective.not_mem_sector_of_stronglyDominates_opt`, `Multiobjective.shiftedWeightedObj_lt_of_stronglyDominates_sector`, `Multiobjective.stronglyDominates_fin_two_sectorOpt_of_stronglyDominates`, `Multiobjective.isWeaklyEfficient_of_isShiftedWeightedConstraintOpt_value_le`, `Multiobjective.isWeaklyEfficient_fin_two_of_not_stronglyDominates`.
- `PaperLib.Multiobjective.isShiftedWeightedConstraintOpt_reciprocalSimplexWeights`, `PaperLib.Multiobjective.isShiftedWeightedConstraintOpt_reciprocalSimplexWeights_strict`, `Multiobjective.exists_posSimplexSet_isShiftedWeightedConstraintOpt_of_isWeaklyEfficient`, `Multiobjective.exists_posSimplexSet_isShiftedWeightedConstraintOpt_of_isEfficient`.
- `Multiobjective.exists_isShiftedWeightedConstraintOpt_stronglyDominated_witness`, `Multiobjective.exists_isShiftedWeightedConstraintOpt_weakly_not_efficient_witness`, `Multiobjective.exists_fin_three_pairwise_filter_fails`, `Multiobjective.isShiftedWeightedConstraintOpt_nonscalarizable_fin_two`, `PaperLib.Multiobjective.isShiftedWeightedConstraintOpt_nonscalarizable_fin_two_all`, `Multiobjective.isShiftedWeightedConstraintOpt_parabola_arc`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Burachik, Kaya & Rizvi 2013](https://doi.org/10.1007/s10957-013-0346-0), *A New Scalarization Technique to Approximate Pareto Fronts of Problems with Disconnected Feasible Sets*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*


### Open Probability Simplex and Hausdorff-Negligible Ratio Charts

`PaperLib.Optimization.Multiobjective.SimplexRatioTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/SimplexRatioTransport.lean) · 13 public theorems · 4 definitions · 332 lines

Flags: 2 formalization caveats

This module develops the open probability simplex $\Delta_\kappa^\circ \subset (0, +\infty)^\kappa$, canonical ray normalization, the projective ratio coordinate chart $\Phi_k(\lambda) = (\lambda_i / \lambda_k)_{i \ne k}$ and its inverse $\Psi_k$, global Lipschitz continuity of $\Psi_k$ on $(0, +\infty)^{\kappa \setminus \{k\}}$, and preservation of Lebesgue-negligible sets with respect to the $(\lvert\kappa\rvert - 1)$-dimensional Hausdorff measure on $\Delta_\kappa^\circ$.

**Main declarations**

- `Multiobjective.openSimplexSet`, `Multiobjective.measurableSet_openSimplexSet`.
- `Multiobjective.simplexNormalize`, `Multiobjective.simplexNormalize_mem_openSimplexSet`.
- `Multiobjective.simplexRatioChart`, `Multiobjective.simplexRatioInv`, `Multiobjective.simplexPullback_eq_image_simplexRatioInv`.
- `Multiobjective.lipschitzOnWith_simplexRatioInv`, `Multiobjective.hausdorffMeasure_simplexRatioInv_image_eq_zero`, `Multiobjective.hausdorffMeasure_openSimplexSet_pos`.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Burachik, Kaya & Rizvi 2013](https://doi.org/10.1007/s10957-013-0346-0), *A New Scalarization Technique to Approximate Pareto Fronts of Problems with Disconnected Feasible Sets*


### Simplicial Multiobjective Optimization and the Hamada–Ichiki Theorem

`PaperLib.Optimization.Multiobjective.Simplicial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/Simplicial.lean) · 70 public theorems · 14 definitions · 1,435 lines

Flags: 1 formalization caveat

This module develops $C^r$ weakly simplicial and $C^r$ simplicial multiobjective optimization problems over standard probability simplices (`r : ℕ∞`, covering `r = 0`, finite `r ≥ 1`, and `r = ⊤`), strong convexity and weighted-sum scalarization, and the Hamada–Ichiki simpliciality theorem on finite-dimensional real inner product spaces.

**Main declarations**

- Simplices & subproblems: `stdSimplexSet`, `simplexFace`, `simplexFaceTangent`, `paretoSet`, `subproblemObj`, `isCompact_stdSimplexSet`, `convex_stdSimplexSet`, `stdSimplexSet_eq_range_weights`.
- `C^r` simpliciality: `IsCrMapOnSimplexFace`, `IsCrImmersionOnSimplexFace`, `IsCrDiffeoOntoFromSimplexFace`, `IsCrWeaklySimplicial`, `IsCrSimplicial`, `IsCrSimplicial.isCrWeaklySimplicial`, `IsCrSimplicial.mono_regularity`, `IsCrSimplicial.homeomorph_paretoSet`, `IsCrSimplicial.homeomorph_paretoFront`.
- Strong convexity & scalarization: `IsStronglyConvexMap`, `strongConvexOn_iff_convex_sub_half_norm_sq`, `isStronglyConvexMap_iff_convex_sub_half_norm_sq`, `IsStronglyConvexMap.add_continuousLinearMap`, `weightedMinimizer`, `paretoSet_subproblemObj_eq_image_weightedMinimizer`, `paretoSet_eq_image_weightedMinimizer`, `injOn_paretoSet_subproblemObj`, `continuousOn_weightedMinimizer`.
- Hamada–Ichiki theorem: `finrank_range_fderiv_le_of_mem_paretoSet`, `injOn_weightedMinimizer_of_le_finrank`, `IsStronglyConvexMap.isCrWeaklySimplicial`, `IsStronglyConvexMap.isCrSimplicial_of_le_finrank`, `IsStronglyConvexMap.isCrSimplicial`.
- Nontrivial witnesses: `exists_nontrivial_stronglyConvex_not_isCrSimplicial`, `exists_nontrivial_stronglyConvex_isCrSimplicial`, `exists_nontrivial_not_isStronglyConvexMap`, `exists_nontrivial_not_isCrWeaklySimplicial`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Fliege & Svaiter 2000](https://doi.org/10.1007/s001860000043), *Steepest descent methods for multicriteria optimization*; [Maeda 1994](https://doi.org/10.1007/bf02207776), *Constraint qualifications in multiobjective optimization problems: Differentiable case*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*


### Multiobjective Steepest Descent (MGDA), Primal-Dual Geometry, and Convergence

`PaperLib.Optimization.Multiobjective.SteepestDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/SteepestDescent.lean) · 37 public theorems · 2 definitions · 835 lines

This module develops the coordinate-free theory of multiobjective steepest descent (the Fliege–Svaiter / Désidéri Multiple Gradient Descent Algorithm, MGDA) on real inner product spaces:

- **Simplex characterization of the gradient convex hull**: exact representation of `convexHull ℝ (Set.range g)` as simplex combinations `∑ i, α i • g i`, compactness and closedness, and invariance of `0 ∈ convexHull ℝ (Set.range g)` under positive per-objective rescaling (`zero_mem_convexHull_smul_iff`).
- **Steepest-descent quadratic subproblem and primal-dual geometry**: the regularized minimax subproblem `steepestDescentSubObj g v = max_i ⟪g i, v⟫ + (1 / 2) * ‖v‖ ^ 2`, its unique minimizer `steepestDescentDir g` identified with `-u*` where `u*` is the minimum-norm element of `convexHull ℝ (Set.range g)`, the exact quadratic lower bound `steepestDescentSubObj g d + (1 / 2) * ‖v - d‖ ^ 2 ≤ steepestDescentSubObj g v`, common-descent inner-product bounds, optimality value `-(1 / 2) * ‖d‖ ^ 2`, simplex duality, stationarity characterizations, and `1`-Lipschitz stability of `g ↦ ‖steepestDescentDir g‖`.
- **Armijo descent, `L`-smooth sufficient decrease, and MGDA convergence**: finite-step Armijo backtracking and strong Pareto dominance (`StronglyDominates`) at non-critical points, exact quadratic decrease bounds under `TauCeti.HasLipschitzGrad`, summability of squared direction norms, convergence `‖steepestDescentDir ...‖ → 0`, and Pareto criticality `0 ∈ convexHull ℝ (Set.range fun i ↦ g i xStar)` at every cluster point.
- **Concrete `EuclideanSpace ℝ (Fin 2)` witnesses**: positive and negative `[Nontrivial]` witnesses for `steepestDescentDir g = 0` vs `steepestDescentDir g ≠ 0`, and an explicit gradient-scaling distortion witness contrasting unnormalized gradients `(100, 1)` and `(0, -1)` against their unit-normalized counterparts.

**Main declarations**

- `Multiobjective.convexHull_range_eq_simplex`, `Multiobjective.mem_convexHull_range_iff_simplex`, `Multiobjective.isCompact_convexHull_range`, `Multiobjective.isClosed_convexHull_range`, `Multiobjective.zero_mem_convexHull_smul_iff`.
- `Multiobjective.steepestDescentSubObj`, `Multiobjective.steepestDescentSubObj_def`, `Multiobjective.steepestDescentSubObj_apply`, `Multiobjective.exists_min_norm_convexHull_range`, `Multiobjective.steepestDescentDir`, `Multiobjective.steepestDescentSubObj_ge_add_half_norm_sub_sq`, `Multiobjective.isMinOn_steepestDescentSubObj`, `Multiobjective.steepestDescentDir_unique`, `Multiobjective.isMinOn_steepestDescentSubObj_iff`, `Multiobjective.inner_le_neg_norm_sq_steepestDescentDir`, `Multiobjective.steepestDescentSubObj_steepestDescentDir`, `Multiobjective.exists_simplex_steepestDescentDir`, `Multiobjective.steepestDescentDir_eq_zero_iff`, `Multiobjective.steepestDescentDir_eq_zero_iff_simplex`, `Multiobjective.steepestDescentDir_eq_iff`, `Multiobjective.lipschitzWith_norm_steepestDescentDir`.
- `Multiobjective.exists_armijo_steepestDescent`, `Multiobjective.smooth_steepestDescent_step_le`, `Multiobjective.smooth_steepestDescent_inv_step_le`, `Multiobjective.summable_norm_sq_steepestDescentDir_of_sufficient_decrease`, `Multiobjective.tendsto_norm_steepestDescentDir_zero_of_sufficient_decrease`, `Multiobjective.mem_convexHull_of_clusterPt_mgda`, `Multiobjective.mem_convexHull_of_subseq_mgda`.
- `Multiobjective.steepestDescentDir_eq_zero_witness`, `Multiobjective.steepestDescentDir_ne_zero_witness`, `Multiobjective.steepestDescentDir_scaling_distortion_witness`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Fliege & Svaiter 2000](https://doi.org/10.1007/s001860000043), *Steepest descent methods for multicriteria optimization*; [Désidéri 2012](https://doi.org/10.1016/j.crma.2012.03.014), *Multiple-gradient descent algorithm (MGDA) for multiobjective optimization*; [Maeda 1994](https://doi.org/10.1007/bf02207776), *Constraint qualifications in multiobjective optimization problems: Differentiable case*


### Strict Pareto Efficiency, Maximizing Nondominance, and Ordering Cones

`PaperLib.Optimization.Multiobjective.StrictEfficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/StrictEfficiency.lean) · 50 public theorems · 9 definitions · 494 lines

This module develops strict Pareto efficiency, maximizing nondominance, standard ordering cones, and restricted function dominance in `Multiobjective`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Multiobjective.IsStrictlyEfficient`, `Multiobjective.strictParetoSet`: strict Pareto efficiency and the strict Pareto set over `[LE α]`.
- `Multiobjective.IsMaxNondominated`, `Multiobjective.maxNondominatedSet`: maximizing nondominance over `[Preorder α]` via `OrderDual` and its real-valued negation set.
- `Multiobjective.nonnegCone`, `Multiobjective.semiPosCone`, `Multiobjective.posCone`: the nonnegative orthant, semipositive, and strictly positive ordering cones in `ι → ℝ`.
- `Multiobjective.FnWeaklyDominatesOn`, `Multiobjective.FnDominatesOn`: pointwise weak and strict dominance of vector-valued functions restricted to a domain subset `A : Set α`.

**Main results**

- `Multiobjective.IsStrictlyEfficient.isEfficient`, `Multiobjective.IsStrictlyEfficient.isWeaklyEfficient`: the strict-to-Pareto-to-weak efficiency hierarchy.
- `Multiobjective.isStrictlyEfficient_iff_isEfficient_and_eq`, `Multiobjective.isStrictlyEfficient_of_injOn_iff`, `Multiobjective.isStrictlyEfficient_of_injective_iff`, `Multiobjective.strictParetoSet_id_eq_paretoSet`: partial-order fiber-uniqueness decomposition and collapse to `IsEfficient` under injectivity.
- `Multiobjective.isStrictlyEfficient_of_strictMinOn_weightedObj`: sufficiency of strict nonnegative weighted-sum minimization for strict Pareto efficiency.
- `Multiobjective.exists_isEfficient_not_isStrictlyEfficient`: planar separation between Pareto efficiency and strict Pareto efficiency when the objective is not injective.
- `Multiobjective.isMaxNondominated_iff_isEfficient_neg`, `Multiobjective.mem_maxNondominatedSet_id_iff`: characterization of maximizing nondominance via negation over ordered commutative groups and on `ℝ`.
- `Multiobjective.stdSimplexSet_subset_semiPosCone`, `Multiobjective.le_iff_mem_sub_nonnegCone`, `Multiobjective.le_iff_mem_add_nonnegCone`, `Multiobjective.lt_iff_mem_sub_semiPosCone`, `Multiobjective.lt_iff_mem_add_semiPosCone`, `Multiobjective.stronglyDominates_iff_mem_sub_posCone`, `Multiobjective.stronglyDominates_iff_mem_add_posCone`: ordering-cone inclusions and Minkowski cone-difference characterizations of `≤`, `<`, and `StronglyDominates`.
- `Multiobjective.fnWeaklyDominatesOn_iff_domRestrict_le`, `Multiobjective.fnDominatesOn_iff_domRestrict_lt`: characterizations of restricted function dominance via the `Pi` order on `↥A → ι → β`.

**Sources**: [Luc 1989](https://doi.org/10.1007/978-3-642-50280-4), *Theory of Vector Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Benson 1979](https://doi.org/10.1016/0022-247x(79)90226-9), *An improved definition of proper efficiency for vector maximization with respect to cones*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*


### Strict Lower Set Order, Weakly Minimal Cone Elements, and Compact Domination

`PaperLib.Optimization.Multiobjective.StrictSetOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/StrictSetOrder.lean) · 33 public theorems · 7 definitions · 507 lines

Flags: 1 formalization caveat

This module extends `PaperLib.Optimization.Multiobjective.SetOrder` and `PaperLib.Optimization.SetOptimization.ConeCompact` with strict cone-interior set orders, weakly minimal elements, compact domination identities, and the Gerstewitz set infimum:

1. **Cone-minimal and weakly minimal sets**: `PaperLib.Multiobjective.coneMinimalSet` (reusing `PaperLib.Multiobjective.IsConeMinimal`), `PaperLib.Multiobjective.IsConeWeakMinimal`, and `PaperLib.Multiobjective.coneWeakMinimalSet`, with `coneMinimalSet ⊆ coneWeakMinimalSet` when `E ≠ {0}` and `K` is salient.
2. **Compact domination property**: `PaperLib.Multiobjective.isConeMinimal_nonempty_of_isCompact`, `PaperLib.Multiobjective.subset_coneMinimalSet_add`, and `PaperLib.Multiobjective.add_cone_eq_coneMinimalSet_add` (`A + K = coneMinimalSet K A + K`) for compact subsets of finite-dimensional real inner product spaces ordered by a salient proper cone `K`.
3. **Strict lower set order and weak set minimality**: `PaperLib.Multiobjective.SetLtL` (`B ⊆ A + interior K`), `SetLtL.setLeL` into `PaperLib.Multiobjective.SetLeL`, mixed strict–weak transitivity over `[ContinuousAdd E]` via `ProperCone.interior_add_cone_eq` and `ProperCone.add_interior_eq`, and `PaperLib.Multiobjective.IsSetWeaklyMinimal` / `PaperLib.Multiobjective.IsSetLocallyWeaklyMinimal`.
4. **Gerstewitz set infimum**: `PaperLib.Multiobjective.gerstewitzInf` with monotonicity under `PaperLib.Multiobjective.SetLeL`, equality on `coneMinimalSet K A` for nonempty compact sets, and translation equivariance under shifting by `c • e`.
5. **Planar witnesses**: non-vacuity and separation checks on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `PaperLib.Multiobjective.coneMinimalSet`, `PaperLib.Multiobjective.IsConeWeakMinimal`, `PaperLib.Multiobjective.coneWeakMinimalSet`, `PaperLib.Multiobjective.coneMinimalSet_subset`, `PaperLib.Multiobjective.coneWeakMinimalSet_subset`, `PaperLib.Multiobjective.coneMinimalSet_subset_coneWeakMinimalSet`.
- `PaperLib.Multiobjective.isConeMinimal_nonempty_of_isCompact`, `PaperLib.Multiobjective.subset_coneMinimalSet_add`, `PaperLib.Multiobjective.add_cone_eq_coneMinimalSet_add`.
- `PaperLib.Multiobjective.SetLtL`, `PaperLib.Multiobjective.SetLtL.setLeL`, `PaperLib.Multiobjective.SetLtL.trans_setLeL`, `PaperLib.Multiobjective.SetLeL.trans_setLtL`, `PaperLib.Multiobjective.SetLtL.trans`, `PaperLib.Multiobjective.IsSetWeaklyMinimal`, `PaperLib.Multiobjective.IsSetLocallyWeaklyMinimal`.
- `PaperLib.Multiobjective.gerstewitzInf`, `PaperLib.Multiobjective.gerstewitzInf_mono`, `PaperLib.Multiobjective.gerstewitzInf_eq_coneMinimalSet`, `PaperLib.Multiobjective.gerstewitzInf_add_smul`.

**Literature-linked results**

- *theorem, close match* — Proves finite-dimensional compact domination, mixed strict-weak transitivity of lower set orders, monotonicity of the Gerstewitz set infimum under SetLeL, and equality on minimal sets of nonempty compact sets. (33 declarations; Hernández & Rodríguez-Marín 2006; Gerth & Weidner 1990)

**Sources**: [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Hernández & Rodríguez-Marín 2006](https://doi.org/10.1016/j.jmaa.2006.01.033), *Nonconvex scalarization in set optimization with set-valued maps*; [Gerth & Weidner 1990](https://doi.org/10.1007/bf00940478), *Nonconvex separation theorems and some applications in vector optimization*


### TOPSIS Multi-Criteria Selection on Pareto Fronts

`PaperLib.Optimization.Multiobjective.Topsis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/Topsis.lean) · 101 public theorems · 10 definitions · 1,056 lines

Flags: 2 formalization caveats

This module develops the Hwang–Yoon Technique for Order of Preference by Similarity to Ideal Solution (TOPSIS) under minimization of all criteria over a finite candidate type `α` and criterion index type `ι`:

- **Vector normalization, ideal vectors, separation distances, and relative closeness**: `topsisColNorm`, `topsisNorm`, `topsisWeighted`, coordinatewise utopia and nadir vectors `topsisIdealPos` and `topsisIdealNeg` (`[Nonempty α]`), Euclidean separation distances `topsisDistPos` and `topsisDistNeg` (`[Fintype ι]`) with bridges to `EuclideanSpace ℝ ι` (`WithLp.toLp 2`), and relative closeness score `topsisScore`.
- **Unit-norm columns, score bounds, triangle-inequality positivity, and extremal cases**: column positivity `topsisColNorm_pos_iff`, unit Euclidean column norm `sum_sq_topsisNorm_eq_one` for nonzero columns, unconditional score bounds `0 ≤ topsisScore M w a ≤ 1`, the Euclidean triangle inequality `dist_idealPos_idealNeg_le_add`, strict denominator positivity `topsisDistNeg_add_topsisDistPos_pos_of_weighted_ne` and `topsisDistNeg_add_topsisDistPos_pos`, and characterizations `topsisScore_eq_one_iff` and `topsisScore_eq_zero_iff`.
- **Scale invariance, uniform-weight invariance, strict Pareto monotonicity, and `Finset` API**: positive per-criterion scale invariance (`topsisNorm_scale_pos`, `topsisWeighted_scale_pos`, `topsisScore_scale_pos`), positive weight rescaling and uniform-weight invariance (`topsisScore_smul_weight_pos`, `topsisScore_const_weight_pos`), strict Pareto monotonicity (`topsisDistPos_lt_of_lt`, `topsisDistNeg_lt_of_lt`, `topsisScore_lt_of_lt`) and maximizer Pareto efficiency (`isEfficient_of_isMaxOn_topsisScore`, `exists_isMaxOn_and_isEfficient_topsisScore`) over arbitrary real-valued evaluation tables `M : α → ι → ℝ` (since `0 ≤ topsisColNorm M i` holds regardless of the sign of `M`), and the finite-subset wrapper `finsetTopsisScore`.
- **Convex Pareto-front knee witness and sharpness counterexamples**: exact rational scores on `![![1, 5], ![2, 2], ![5, 1]]` where the knee `![2, 2]` achieves `topsisScore = 3 / 4 > 1 / 2` and uniquely maximizes `topsisScore`, together with zero-weight, negative-weight, zero-column, and negative-scale counterexamples establishing sharpness of all positivity hypotheses.

**Main declarations**

- `Multiobjective.topsisColNorm`, `Multiobjective.topsisNorm`, `Multiobjective.topsisWeighted`, `Multiobjective.topsisIdealPos`, `Multiobjective.topsisIdealNeg`, `Multiobjective.topsisDistPos`, `Multiobjective.topsisDistNeg`, `Multiobjective.topsisScore`.
- `Multiobjective.topsisDistPos_eq_dist_toLp`, `Multiobjective.topsisDistNeg_eq_dist_toLp`, `Multiobjective.sum_sq_topsisNorm_eq_one`, `Multiobjective.topsisScore_mem_Icc`, `Multiobjective.dist_idealPos_idealNeg_le_add`, `Multiobjective.topsisDistNeg_add_topsisDistPos_pos`, `Multiobjective.topsisScore_eq_one_iff`, `Multiobjective.topsisScore_eq_zero_iff`.
- `Multiobjective.topsisNorm_scale_pos`, `Multiobjective.topsisScore_scale_pos`, `Multiobjective.topsisScore_const_weight_pos`, `Multiobjective.topsisDistPos_lt_of_lt`, `Multiobjective.topsisDistNeg_lt_of_lt`, `Multiobjective.topsisScore_lt_of_lt`, `Multiobjective.isEfficient_of_isMaxOn_topsisScore`, `Multiobjective.exists_isMaxOn_and_isEfficient_topsisScore`.
- `Multiobjective.finsetTopsisScore`, `Multiobjective.finsetTopsisScore_const_weight_pos`, `Multiobjective.finsetTopsisScore_lt_of_lt`, `Multiobjective.isEfficient_of_isMaxOn_finsetTopsisScore`, `Multiobjective.exists_isMaxOn_and_isEfficient_finsetTopsisScore`, `Multiobjective.topsisKneeWitness`, `Multiobjective.topsisScore_topsisKneeWitness_one`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Burachik, Kaya & Rizvi 2013](https://doi.org/10.1007/s10957-013-0346-0), *A New Scalarization Technique to Approximate Pareto Fronts of Problems with Disconnected Feasible Sets*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*


### Trade-Off Invariance Principle for Regularized Functionals

`PaperLib.Optimization.Multiobjective.TradeoffInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/TradeoffInvariance.lean) · 53 public theorems · 15 definitions · 1,432 lines

This module develops the Trade-Off Invariance Principle of Fornasier, Klemenc, and Scagliotti (2026) for anchored regularized functionals $$H_\alpha(u) = F(u) + \sum_{j \in \iota} \alpha_j G_j(u), \qquad \alpha \in (0, +\infty)^\iota,$$ where $U$ is an arbitrary nonempty type and $F, G_j : U \to \mathbb{R} \cup \{+\infty\}$ have jointly nonempty effective domain.

**Main declarations**

- Extended-real arithmetic & anchored functionals: `Multiobjective.posSMulWithTop`, `Multiobjective.withTopToEReal`, `Multiobjective.erealMulPosOrderIso`, `Multiobjective.tendsto_ereal_mul_pos_iff`, `Multiobjective.tendsto_withTopToEReal_coe_iff`, `Multiobjective.anchoredDomain`, `Multiobjective.anchoredObj`, `Multiobjective.anchoredValueFun`, `Multiobjective.anchoredMinimizers`, `Multiobjective.IsAnchoredMinSeq`, `Multiobjective.posOrthantSet`.
- One-parameter Trade-Off Invariance: `Multiobjective.countable_exceptional_one_param`.
- Multi-parameter Trade-Off Invariance: `Multiobjective.volume_exceptional_multi_param`.
- Sharpness witness: `Multiobjective.exists_nonunique_minimizer_tradeoff_at_one`.

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Burachik, Kaya & Rizvi 2013](https://doi.org/10.1007/s10957-013-0346-0), *A New Scalarization Technique to Approximate Pareto Fronts of Problems with Disconnected Feasible Sets*; [Beck & Teboulle 2009](https://doi.org/10.1137/080716542), *A Fast Iterative Shrinkage-Thresholding Algorithm for Linear Inverse Problems*


### Weighted-Constraint Scalarization

`PaperLib.Optimization.Multiobjective.WeightedConstraint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Multiobjective/WeightedConstraint.lean) · 56 public theorems · 5 definitions · 670 lines

Flags: 1 formalization caveat

This module develops the Burachik–Kaya–Rizvi weighted-constraint scalarization theory (Burachik, Kaya, and Rizvi, *Journal of Optimization Theory and Applications* 162(2), 428–446, 2014) for real-valued multiobjective optimization over a decision space `U`, feasible set `S : Set U`, criterion index type `ι`, and objective map `J : U → ι → ℝ`:

- **Positive open simplex**: `posSimplexSet ι`, subset inclusion into `stdSimplexSet ℓ`, two-criterion characterization on `Fin 2`, convexity, and nonemptiness via the uniform barycenter on `[Nonempty ι]`.
- **Weighted-constraint feasible sets and subproblem optimality**: `weightedConstraintSet S J w i` and `IsWeightedConstraintOpt S J w i uStar`, two-criterion reductions on `Fin 2`, positive scalar rescaling invariance (`0 < c`), finite covering `(⋃ i, weightedConstraintSet S J w i) = S`, diagonal equalization on `⋂ k, weightedConstraintSet S J w k`, and the zero-reference Chebyshev bridge `chebyshevObj_zero_eq_of_mem_weightedConstraintSet` for nonnegative objectives.
- **Burachik–Kaya–Rizvi sufficiency**: zero-reference Chebyshev minimization on nonnegative objectives, together with unconditional weak Pareto efficiency and unique-minimizer Pareto efficiency without convexity or sign hypotheses on `J`.
- **Reciprocal simplex weights and non-convex completeness**: `reciprocalSimplexWeight`, positivity and simplex normalization, reciprocal product equalization, non-convex completeness under strict target positivity `∀ i, 0 < J uStar i`, and utopia-shifted completeness via `shiftedObj z₀ J` under `∀ i, z₀ i < J uStar i`.
- **Separating and sharpness witnesses**: exact unique recovery of `![4, 4]` on the disconnected non-scalarizable three-point set `{![1, 5], ![5, 1], ![4, 4]}`, sharpness of subproblem uniqueness in every coordinate on `{![2, 2], ![2, 1]}`, and sharpness of strict target positivity `0 < J uStar i` on `{![1, 0], ![2, 1]}`.

**Main declarations**

- `Multiobjective.posSimplexSet`, `Multiobjective.posSimplexSet_subset_stdSimplexSet`, `Multiobjective.convex_posSimplexSet`, `Multiobjective.posSimplexSet_nonempty`.
- `Multiobjective.weightedConstraintSet`, `Multiobjective.iUnion_weightedConstraintSet_eq`, `Multiobjective.mul_eq_mul_of_mem_iInter_weightedConstraintSet`, `Multiobjective.chebyshevObj_zero_eq_of_mem_weightedConstraintSet`, `Multiobjective.IsWeightedConstraintOpt`, `Multiobjective.isWeightedConstraintOpt_smul_pos_iff`.
- `Multiobjective.isMinOn_chebyshevObj_zero_of_forall_isWeightedConstraintOpt`, `Multiobjective.isWeaklyEfficient_of_forall_isWeightedConstraintOpt`, `Multiobjective.isEfficient_of_forall_unique_obj_isWeightedConstraintOpt`, `Multiobjective.isEfficient_of_forall_unique_isWeightedConstraintOpt`.
- `Multiobjective.reciprocalSimplexWeight`, `Multiobjective.reciprocalSimplexWeight_mem_posSimplexSet`, `Multiobjective.forall_isWeightedConstraintOpt_reciprocalSimplexWeight_of_isWeaklyEfficient`, `Multiobjective.isWeaklyEfficient_iff_exists_posSimplexSet_forall_isWeightedConstraintOpt`, `Multiobjective.exists_posSimplexSet_forall_isWeightedConstraintOpt_of_isEfficient`, `Multiobjective.shiftedObj`, `Multiobjective.isWeaklyEfficient_iff_exists_posSimplexSet_shiftedObj`.
- `Multiobjective.exists_unique_isWeightedConstraintOpt_not_isMinOn_weightedObj`, `Multiobjective.forall_isWeightedConstraintOpt_sharpness_uniqueness`, `Multiobjective.not_mem_weightedConstraintSet_sharpness_positivity`.

**Sources**: [Miettinen 1998](https://doi.org/10.1007/978-1-4615-5563-6), *Nonlinear Multiobjective Optimization*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Burachik, Kaya & Rizvi 2013](https://doi.org/10.1007/s10957-013-0346-0), *A New Scalarization Technique to Approximate Pareto Fronts of Problems with Disconnected Feasible Sets*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Maeda 1994](https://doi.org/10.1007/bf02207776), *Constraint qualifications in multiobjective optimization problems: Differentiable case*


