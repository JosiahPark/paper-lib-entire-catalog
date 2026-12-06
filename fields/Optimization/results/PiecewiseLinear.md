# Piecewise Linear

Area `PaperLib.Optimization.PiecewiseLinear` of DeepMind's PaperLib: 13 modules, 648 public theorems, 86 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptiveRefinement` | 35 | Adaptive Piecewise-Linear Grid Refinement and Finite Termination |
| `Approximation` | 23 | Uniform Piecewise-Linear Approximation on Compact Intervals |
| `BoxActivation` | 134 | Box Extremal Bounds, Normalized Coordinate Splitting, and Piecewise-Affine Activations |
| `BoxMinCost` | 56 | Box-Constrained Linear Minimization, Convex Piecewise-Linear Cost, and Linear Epigraphs |
| `ConvexCombination` | 70 | Convex-Combination Piecewise-Linear Envelopes and MILP Relaxations |
| `ConvexLowerEnvelope` | 44 | Convex Lower Envelopes and Nonnegative Monotone Convex Piecewise-Linear Functions |
| `Epigraph` | 68 | Piecewise-Linear Convex Delay Functions, Linear Epigraphs, and BPR Lower Envelopes |
| `MaxMinLattice` | 21 | Max-Min Lattice Representations and Convex Covering Lower Bounds |
| `MeritOrder` | 49 | Merit-Order Greedy Allocation and Binary Stairstep MILP Reformulation |
| `ReLUBounds` | 25 | Polyhedral Convex Hull, Sorted-Prefix Separation, and Big-M Exactness for Shifted ReLU |
| `SatLinHull` | 30 | Polyhedral Convex Hull of the Saturated Linear Unit over a Box |
| `SoftThresholdHull` | 36 | Exact Polyhedral Convex Hull of Soft-Thresholding on a Box |
| `SymmetricEpigraph` | 57 | Symmetric Absolute-Value Piecewise-Linear Functions and Epigraph KKT Exactness |

### Adaptive Piecewise-Linear Grid Refinement and Finite Termination

`PaperLib.Optimization.PiecewiseLinear.AdaptiveRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/AdaptiveRefinement.lean) · 35 public theorems · 5 definitions · 1,094 lines

Reusable optimization infrastructure for adaptive piecewise-linear (PWL) grid refinement over finite interval subdivisions `IntervalSubdivision a b`: equidistant single-cell subdivision `subdivideCell`, constructive cell-count potential `refinableCellCount`, uniform-continuity cell-length error thresholds, finite termination of adaptive MILP refinement chains, and MILP output optimality and approximation guarantees.

**Main declarations**

- **Equidistant cell subdivision**: `Optimization.subdivideCell`, `Optimization.subdivideCell_def`, `Optimization.subdivideCell_n`, `Optimization.subdivideCell_pts_left`, `Optimization.subdivideCell_pts_mid`, `Optimization.subdivideCell_pts_right`, `Optimization.subdivideCell_cell_len_left`, `Optimization.subdivideCell_cell_len_mid`, `Optimization.subdivideCell_cell_len_right`, `Optimization.subdivideCell_strictMono`, `Optimization.subdivideCell_node_subset`, `Optimization.range_pts_subset_subdivideCell`.
- **Constructive cell-count potential**: `Optimization.refinableCellCount`, `Optimization.refinableCellCount_def`, `Optimization.refinableCellCount_antitone`, `Optimization.refinableCellCount_nonpos`, `Optimization.refinableCellCount_zero`, `Optimization.refinableCellCount_mul_le`, `Optimization.refinableCellCount_le_floor`, `Optimization.refinableCellCount_subdivideCell_eq`.
- **Uniform-continuity error thresholds**: `Optimization.exists_cell_len_bound_of_continuousOn`, `Optimization.exists_fin_cell_len_bound_of_continuousOn`, `Optimization.cell_len_ge_of_satisfiesPwlEnvelopeMILP_gt`.
- **Adaptive MILP refinement & termination**: `Optimization.IsAdaptiveRefinementStep`, `Optimization.isAdaptiveRefinementStep_def`, `Optimization.isAdaptiveRefinementStep_iff`, `Optimization.adaptiveRefinement_step_bound_of_modulus`, `Optimization.adaptiveRefinement_step_bound`, `Optimization.not_infinite_adaptiveRefinement`, `Optimization.forall_abs_sub_le_of_not_isAdaptiveRefinementStep`, `Optimization.IsOptimalAdaptiveRefinementStep`, `Optimization.isOptimalAdaptiveRefinementStep_def`, `Optimization.isOptimalAdaptiveRefinementStep_iff`, `Optimization.IsOptimalAdaptiveRefinementStep.to_isAdaptiveRefinementStep`, `Optimization.optimalAdaptiveRefinement_step_bound`, `Optimization.not_infinite_optimalAdaptiveRefinement`, `Optimization.adaptiveRefinement_ensure_bounds`, `Optimization.exists_terminating_optimalAdaptiveRefinement`.
- **Sharpness**: `Optimization.not_terminates_at_zero_tol`.

**Sources**: [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Ferris 1991](https://doi.org/10.1007/bf01594944), *Finite termination of the proximal point algorithm*; [Horst & Tuy 1996](https://doi.org/10.1007/978-3-662-03199-5), *Global Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*


### Uniform Piecewise-Linear Approximation on Compact Intervals

`PaperLib.Optimization.PiecewiseLinear.Approximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/Approximation.lean) · 23 public theorems · 2 definitions · 257 lines

Reusable piecewise-linear approximation infrastructure for continuous univariate functions on compact real intervals and separable continuous functions on compact finite-dimensional boxes: the uniform absolute approximation predicate `Optimization.IsAbsApproxOn` (and global `Optimization.IsAbsApprox`) with its complete order, congruence, and algebraic calculus, and uniform $\delta$-approximation by `IntervalSubdivision.piecewiseLinear` and `TauCeti.IsPLOn` / `TauCeti.IsPiecewiseAffineOn` interpolants on `[a, b]` and product boxes.

**Main declarations**

- **Uniform absolute approximation**: `Optimization.IsAbsApproxOn`, `Optimization.isAbsApproxOn_def`, `Optimization.isAbsApproxOn_iff`, `Optimization.IsAbsApprox`, `Optimization.isAbsApprox_def`, `Optimization.isAbsApprox_iff`, `Optimization.isAbsApproxOn_empty`, `Optimization.isAbsApproxOn_self`, `Optimization.IsAbsApproxOn.nonneg`, `Optimization.IsAbsApproxOn.mono`, `Optimization.IsAbsApproxOn.mono_bound`, `Optimization.IsAbsApproxOn.of_eqOn`, `Optimization.IsAbsApproxOn.congr`, `Optimization.IsAbsApproxOn.symm`, `Optimization.IsAbsApproxOn.trans`, `Optimization.IsAbsApproxOn.add`, `Optimization.IsAbsApproxOn.sub`, `Optimization.IsAbsApproxOn.neg`, `Optimization.IsAbsApproxOn.smul`, `Optimization.IsAbsApproxOn.const_add`, `Optimization.IsAbsApproxOn.sum`, `Optimization.IsAbsApproxOn.comp`.
- **Uniform piecewise-linear approximation theorems**: `Optimization.exists_intervalSubdivision_isAbsApproxOn_Icc`, `Optimization.exists_pwl_isAbsApproxOn_Icc`, `Optimization.exists_separable_pwl_isAbsApproxOn_box`.

**Sources**: [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Horst & Tuy 1996](https://doi.org/10.1007/978-3-662-03199-5), *Global Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Box Extremal Bounds, Normalized Coordinate Splitting, and Piecewise-Affine Activations

`PaperLib.Optimization.PiecewiseLinear.BoxActivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/BoxActivation.lean) · 134 public theorems · 18 definitions · 1,275 lines

Flags: 1 formalization caveat

Reusable finite-dimensional optimization infrastructure for axis-aligned boxes, sign-oriented extremal corners, subset linear bounds, normalized coordinates along sorted index permutations, universal two-point convex splittings, and piecewise-affine scalar activations (`relu`, `softThreshold`, `satLin`) together with their graphs on boxes.

**Main declarations**

- **Boxes and extremal corners**: `Optimization.box`, `Optimization.box_def`, `Optimization.mem_box`, `Optimization.box_eq_Icc`, `Optimization.le_of_mem_box`, `Optimization.convex_box`, `Optimization.box_nonempty_iff`, `Optimization.lowerCorner`, `Optimization.upperCorner`, `Optimization.lowerCorner_mem_box`, `Optimization.upperCorner_mem_box`, `Optimization.mul_upperCorner_sub_lowerCorner`, `Optimization.mul_lowerCorner_le_mul`, `Optimization.mul_le_mul_upperCorner`, `Optimization.mul_sub_lowerCorner_nonneg`, `Optimization.mul_sub_upperCorner_nonpos`, `Optimization.neg_mul_lowerCorner_neg`, `Optimization.neg_mul_upperCorner_neg`.
- **Subset linear bounds and box extrema**: `Optimization.subsetLowerBound`, `Optimization.subsetUpperBound`, `Optimization.boxMin`, `Optimization.boxMax`, `Optimization.subsetLowerBound_empty_eq_boxMax`, `Optimization.subsetUpperBound_empty_eq_boxMin`, `Optimization.subsetLowerBound_neg_eq_neg_subsetUpperBound`, `Optimization.subsetUpperBound_neg_eq_neg_subsetLowerBound`, `Optimization.boxMin_neg`, `Optimization.boxMax_neg`, `Optimization.boxMin_le_dotProduct`, `Optimization.dotProduct_le_boxMax`, `Optimization.dotProduct_eq_subsetLowerBound_add`, `Optimization.subsetLowerBound_anti`, `Optimization.subsetUpperBound_mono`, `Optimization.subsetLowerBound_sub_insert`, `Optimization.subsetLowerBound_sub_insert_eq_abs`, `Optimization.nondegenerate_of_subsetLowerBound_insert_lt`, `Optimization.nondegenerate_of_subsetUpperBound_lt_insert`.
- **Normalized coordinates, sorted prefix chains, and two-point splitting**: `Optimization.normCoord`, `Optimization.normCoord_nonneg`, `Optimization.normCoord_le_one`, `Optimization.mul_sub_lowerCorner_eq_abs_mul_normCoord`, `Optimization.mul_sub_upperCorner_eq_neg_abs_mul_one_sub_normCoord`, `Optimization.div_upperCorner_sub_lowerCorner_mul_eq`, `Optimization.IsActiveSorted`, `Optimization.isActiveSorted_of_monotone`, `Optimization.isActiveSorted_neg_revPerm`, `Optimization.exists_equiv_monotone_normCoord`, `Optimization.prefixFinset`, `Optimization.suffixFinset`, `Optimization.prefixFinset_revPerm_eq_suffixFinset`, `Optimization.sortedThreshold`, `Optimization.exists_crossing_between`, `Optimization.lowerSplit`, `Optimization.upperSplit`, `Optimization.lowerSplit_mem_box`, `Optimization.upperSplit_mem_box`, `Optimization.convex_combo_lowerSplit_upperSplit`, `Optimization.one_sub_mul_dotProduct_lowerSplit_of_split`, `Optimization.mul_dotProduct_upperSplit_of_split`, `Optimization.dotProduct_lowerSplit_le_subsetLowerBound`.
- **Piecewise-affine activations and graphs**: `Optimization.relu`, `Optimization.softThreshold`, `Optimization.softThreshold_eq_relu_sub`, `Optimization.softThreshold_neg`, `Optimization.monotone_softThreshold`, `Optimization.satLin`, `Optimization.satLin_eq_cases`, `Optimization.satLin_neg`, `Optimization.monotone_satLin`, `Optimization.graphOnBox`, `Optimization.mem_convexHull_graphOnBox_of_between`, `Optimization.mem_convexHull_graphOnBox_of_split`, `Optimization.mem_convexHull_graphOnBox_neg_iff`.

**Sources**: [Anderson, Huchette, Ma et al. 2020](https://doi.org/10.1007/s10107-020-01474-5), *Strong mixed-integer programming formulations for trained neural networks*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*


### Box-Constrained Linear Minimization, Convex Piecewise-Linear Cost, and Linear Epigraphs

`PaperLib.Optimization.PiecewiseLinear.BoxMinCost` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/BoxMinCost.lean) · 56 public theorems · 4 definitions · 874 lines

Flags: 1 formalization caveat

Reusable convex-optimization infrastructure for box-constrained linear minimization problems (fractional knapsack / separable piecewise-linear capacity allocation): given a finite index set `s : Finset ι`, unit costs `c : ι → ℝ`, capacities `cap : ι → ℝ`, and a target load `o : ℝ`, we study the box-sum feasible set `{φ : ι → ℝ | (∀ j ∈ s, 0 ≤ φ j ∧ φ j ≤ cap j) ∧ ∑ j ∈ s, φ j = o}`, its supporting dual affine lines `boxMinLine`, its exact optimal value function `boxMinCost`, its extended-real domain-guarded version `boxMinCostTop`, and its linear epigraph characterizations.

**Main declarations**

- **Box-sum feasibility**: `Optimization.IsBoxSumFeasible`, `Optimization.isBoxSumFeasible_def`, `Optimization.isBoxSumFeasible_iff`, `Optimization.IsBoxSumFeasible.nonneg`, `Optimization.IsBoxSumFeasible.le_cap`, `Optimization.IsBoxSumFeasible.sum_eq`, `Optimization.IsBoxSumFeasible.load_nonneg`, `Optimization.IsBoxSumFeasible.load_le_sum_cap`, `Optimization.IsBoxSumFeasible.congr`, `Optimization.isBoxSumFeasible_zero`, `Optimization.isBoxSumFeasible_cap`, `Optimization.exists_isBoxSumFeasible_iff`.
- **Supporting dual affine lines and weak duality**: `Optimization.boxMinLine`, `Optimization.boxMinLine_def`, `Optimization.boxMinLine_empty`, `Optimization.boxMinLine_congr`, `Optimization.sum_mul_sub_boxMinLine`, `Optimization.boxMinLine_le_sum_mul`, `Optimization.boxMinLine_eq_sum_mul_iff`, `Optimization.boxMinLine_convexOn`, `Optimization.boxMinLine_mono`, `Optimization.boxMinLine_continuous`, `Optimization.boxMinLine_antitone_cap`.
- **Box-constrained minimum cost, strong duality, and regularity**: `Optimization.boxMinCost`, `Optimization.boxMinCost_def`, `Optimization.boxMinCost_empty`, `Optimization.boxMinCost_of_nonempty`, `Optimization.boxMinCost_singleton`, `Optimization.boxMinLine_le_boxMinCost`, `Optimization.exists_boxMinCost_eq`, `Optimization.boxMinCost_le_iff`, `Optimization.boxMinCost_le_iff_nonneg`, `Optimization.boxMinCost_le_sum_mul`, `Optimization.exists_isBoxSumFeasible_cost_eq_boxMinCost`, `Optimization.boxMinLine_le_boxMinCost_of_mem_Icc`, `Optimization.boxMinCost_eq_sInf`, `Optimization.boxMinCost_zero`, `Optimization.boxMinCost_sum_cap`, `Optimization.boxMinCost_convexOn`, `Optimization.boxMinCost_mono`, `Optimization.boxMinCost_nonneg`, `Optimization.boxMinCost_continuous`, `Optimization.boxMinCost_congr`, `Optimization.boxMinCost_antitone_cap`, `Optimization.boxMinCost_mono_cost`.
- **Extended-real domain guard**: `Optimization.boxMinCostTop`, `Optimization.boxMinCostTop_def`, `Optimization.boxMinCostTop_of_mem_Icc`, `Optimization.boxMinCostTop_eq_top_of_gt`, `Optimization.boxMinCostTop_eq_top_of_neg`, `Optimization.boxMinCostTop_eq_top_iff`, `Optimization.boxMinCostTop_zero`, `Optimization.boxMinCostTop_le_sum_mul`, `Optimization.boxMinCostTop_mono_of_nonneg`, `Optimization.monotoneOn_boxMinCostTop_Ici`, `Optimization.boxMinCostTop_antitone_cap`.
- **Non-vacuity, multi-piece evaluation, and sharpness witnesses**: `Optimization.boxMinCost_twoItem_witness`, `Optimization.boxMinCost_twoItem_epigraph_witness`, `Optimization.boxMinCost_threeItem_witness`, `Optimization.not_monotone_boxMinCost_neg_cost_witness`.

**Sources**: [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Bachem & Kern 1992](https://doi.org/10.1007/978-3-642-58152-6), *Linear Programming Duality*


### Convex-Combination Piecewise-Linear Envelopes and MILP Relaxations

`PaperLib.Optimization.PiecewiseLinear.ConvexCombination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/ConvexCombination.lean) · 70 public theorems · 10 definitions · 1,264 lines

Flags: 3 formalization caveats

Reusable optimization infrastructure for cellwise affine interpolation, exact uniform underestimator/overestimator cell approximation errors, and mixed-integer linear programming (MILP) convex-combination (SOS2) envelope relaxations of continuous scalar nonlinearities over finite interval subdivisions `IntervalSubdivision a b`.

**Main declarations**

- **Cell interpolants & approximation errors**: `Optimization.cellInterpolant`, `Optimization.underestimatorErr`, `Optimization.overestimatorErr`, with `_def`/`_iff`/`_self`/ `_const`/`_congr`/`_nonneg`/`_le_iff` APIs, `Optimization.cellInterpolant_mem_Icc_min_max`, `Optimization.exists_mem_Icc_eq_underestimatorErr`, `Optimization.exists_mem_Icc_eq_overestimatorErr`, and oscillation bounds (`Optimization.underestimatorErr_le_of_oscillation`, `Optimization.overestimatorErr_le_of_oscillation`).
- **Convex-combination MILP & localization**: `Optimization.SatisfiesPwlEnvelopeMILP` (`_def`, `_iff`, `_adjacency_iff`, `_iff_threeCase`), `Optimization.existsUnique_activeCell_of_satisfiesPwlEnvelopeMILP`, `Optimization.abs_sub_le_of_satisfiesPwlEnvelopeMILP`, `Optimization.exists_satisfiesPwlEnvelopeMILP_exact`.
- **MINLP-to-MILP relaxation soundness & attainment**: `Optimization.pwlLinearObj`, `Optimization.IsMinlpFeasible`, `Optimization.IsMilpPwlRelaxFeasible`, `Optimization.IsOptimalMilpPwlRelax`, `Optimization.minlpObjSet`, `Optimization.milpPwlObjSet`, `Optimization.exists_isMilpPwlRelaxFeasible_of_isMinlpFeasible`, `Optimization.milpPwlRelax_obj_le_minlp_obj`, `Optimization.sInf_milpPwlObjSet_le_minlp_obj`, `Optimization.sInf_milpPwlObjSet_le_sInf_minlpObjSet`, `Optimization.abs_pwlLinearObj_sub_le_of_isMilpPwlRelaxFeasible`, `Optimization.isCompact_satisfiesPwlEnvelopeMILP_set`, `Optimization.isCompact_milpPwlEnvelope_prodSet`, `Optimization.exists_isOptimalMilpPwlRelax_of_feasible`, `Optimization.exists_isOptimalMilpPwlRelax`.
- **Non-vacuity and sharpness witnesses**: `Optimization.pwlEnvelopeMILP_quad_twoCell_witness`, `Optimization.exists_pwlMILP_failure_without_nonneg`, `Optimization.minlpToMilpPwlRelax_quad_witness`.

**Sources**: [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Horst & Tuy 1996](https://doi.org/10.1007/978-3-662-03199-5), *Global Optimization*


### Convex Lower Envelopes and Nonnegative Monotone Convex Piecewise-Linear Functions

`PaperLib.Optimization.PiecewiseLinear.ConvexLowerEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/ConvexLowerEnvelope.lean) · 44 public theorems · 4 definitions · 549 lines

Flags: 1 formalization caveat

This module develops the one-dimensional convex-analytic theory of finite max-affine functions, nonnegative monotone convex piecewise-linear functions, and the greatest convex minorant meet operation under standard Lean axioms (Rockafellar, *Convex Analysis*, §§5, 12, 23–24):

1. **Finite max-affine evaluation (`Optimization.maxAffineEval`)**: pointwise supremum of finitely many affine functions `x ↦ a k * x + b k` over a nonempty `Finset`, with upper-bound characterization, attainment, monotonicity for nonnegative slopes, convexity, and continuity.
2. **Nonnegative monotone convex piecewise-linear cone (`Optimization.IsMonoConvexPWL`)**: regularity (`nonneg`, `monotone`, `convexOn`, `continuous`) and closure under zero, nonnegative constants, addition, finite sums, nonnegative scalar multiplication, binary maximum, hinge functions, nonnegative-slope affine precomposition, and functional composition.
3. **Convex lower envelope meet (`Optimization.convexLowerMeet`)**: greatest common affine-minorant envelope of `f₁, f₂ : ℝ → ℝ`, proving nonnegativity, pointwise minorization, commutativity, convexity, monotonicity inheritance, and the greatest convex minorant universal property (`le_convexLowerMeet_of_convexOn`) via monotone secant slopes.
4. **Semilattice carrier and affine-piece touch rigidity (`Optimization.NonnegConvexFun`)**: meet-semilattice structure on bundled nonnegative convex functions, affine rigidity across closed intervals around interior contact points (`convexLowerMeet_eq_affine_on_Icc_of_touch`), and an explicit hinge counterexample where the pointwise minimum fails convexity while `convexLowerMeet` recovers `x ↦ max x 0` globally (`not_convexOn_min_and_convexLowerMeet_eq`).

**Main declarations**

- `Optimization.maxAffineEval`, `Optimization.maxAffineEval_le_iff`, `Optimization.monotone_maxAffineEval`, `Optimization.convexOn_maxAffineEval`, `Optimization.continuous_maxAffineEval`.
- `Optimization.IsMonoConvexPWL`, `Optimization.IsMonoConvexPWL.add`, `Optimization.IsMonoConvexPWL.smul_nonneg`, `Optimization.IsMonoConvexPWL.max`, `Optimization.isMonoConvexPWL_hinge`, `Optimization.IsMonoConvexPWL.comp_affine`, `Optimization.IsMonoConvexPWL.comp`, `Optimization.isMonoConvexPWL_finset_sum`.
- `Optimization.convexLowerMeet`, `Optimization.convexOn_convexLowerMeet`, `Optimization.monotone_convexLowerMeet`, `Optimization.le_convexLowerMeet_of_convexOn`, `Optimization.convexLowerMeet_self`, `Optimization.convexLowerMeet_mono`.
- `Optimization.NonnegConvexFun`, `Optimization.convexLowerMeet_eq_affine_on_Icc_of_touch`, `Optimization.not_convexOn_min_and_convexLowerMeet_eq`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Piecewise-Linear Convex Delay Functions, Linear Epigraphs, and BPR Lower Envelopes

`PaperLib.Optimization.PiecewiseLinear.Epigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/Epigraph.lean) · 68 public theorems · 6 definitions · 760 lines

Flags: 2 formalization caveats

Reusable convex-optimization infrastructure for finite piecewise-linear congestion/delay functions, their linear epigraph reformulations and additive exactness, and Bureau of Public Roads (BPR) quartic latency functions together with their global tangent lower envelopes.

**Main declarations**

- **Finite piecewise-linear delay functions**: `Optimization.pwlDelay`, `Optimization.pwlDelay_def`, `Optimization.pwlDelay_empty`, `Optimization.pwlDelay_nonneg`, `Optimization.le_pwlDelay_of_mem`, `Optimization.pwlDelay_le_iff`, `Optimization.lt_pwlDelay_iff`, `Optimization.exists_pwlDelay_eq`, `Optimization.pwlDelay_singleton`, `Optimization.pwlDelay_insert`, `Optimization.pwlDelay_union`, `Optimization.pwlDelay_mono_finset`, `Optimization.pwlDelay_congr`, `Optimization.pwlDelay_eq_zero_iff`, `Optimization.pwlDelay_pos_iff`, `Optimization.pwlDelay_add_shift`, `Optimization.pwlDelay_smul_nonneg`, `Optimization.monotone_pwlDelay`, `Optimization.convexOn_pwlDelay`, `Optimization.abs_pwlDelay_sub_le`, `Optimization.continuous_pwlDelay`.
- **Linear epigraph reformulation and additive exactness**: `Optimization.IsPwlEpigraph`, `Optimization.isPwlEpigraph_def`, `Optimization.isPwlEpigraph_iff`, `Optimization.isPwlEpigraph_iff_pwlDelay_le`, `Optimization.isPwlEpigraph_pwlDelay`, `Optimization.isPwlEpigraph_mono`, `Optimization.isPwlEpigraph_add_shift`, `Optimization.convex_isPwlEpigraph`, `Optimization.isClosed_isPwlEpigraph`, `Optimization.pwlDelay_eq_sInf_epigraph`, `Optimization.sum_pwlDelay_le_sum_epigraph`, `Optimization.sum_pwlDelay_eq_sum_epigraph_iff`, `Optimization.weighted_sum_pwlDelay_le_sum_epigraph`, `Optimization.weighted_sum_pwlDelay_eq_sum_epigraph_iff`.
- **Bureau of Public Roads (BPR) latency and tangent lower envelopes**: `Optimization.bprLatency`, `Optimization.bprDelay`, `Optimization.bprTangentSlope`, `Optimization.bprTangentThreshold`, `Optimization.bprLatency_eq_add_bprDelay`, `Optimization.bprDelay_nonneg`, `Optimization.hasDerivAt_bprDelay`, `Optimization.continuous_bprDelay`, `Optimization.monotoneOn_bprDelay`, `Optimization.strictMonoOn_bprDelay`, `Optimization.monotoneOn_bprLatency`, `Optimization.convexOn_bprDelay`, `Optimization.convexOn_bprDelay_Ici`, `Optimization.strictConvexOn_bprDelay`, `Optimization.convexOn_bprLatency`, `Optimization.bprTangent_eq_bprDelay_self`, `Optimization.bprDelay_sub_bprTangent`, `Optimization.bprTangent_le_bprDelay`, `Optimization.bprTangent_lt_bprDelay`, `Optimization.bprTangent_eq_bprDelay_iff`, `Optimization.pwlDelay_bprTangent_le_bprDelay`, `Optimization.pwlDelay_bprTangent_eq_bprDelay_of_mem`, `Optimization.isPwlEpigraph_bprDelay`, `Optimization.monotone_pwlDelay_bprTangent`, `Optimization.pwlDelay_bprTangent_eq_zero_iff`, `Optimization.bprDelay_sub_pwlDelay_le_of_mem_Icc`.
- **Non-vacuity and sharpness witnesses**: `Optimization.pwlDelay_twoPiece_values`, `Optimization.isPwlEpigraph_twoPiece_witness`, `Optimization.sum_pwlDelay_lt_sum_epigraph_witness`, `Optimization.bprTangent_pwlDelay_twoPoint_witness`, `Optimization.not_monotone_pwlDelay_bprTangent_neg_witness`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Max-Min Lattice Representations and Convex Covering Lower Bounds

`PaperLib.Optimization.PiecewiseLinear.MaxMinLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/MaxMinLattice.lean) · 21 public theorems · 2 definitions · 773 lines

Reusable convex-analytic and piecewise-linear optimization infrastructure providing affine/linear component reduction on closures, Ovchinnikov's max-min and min-max lattice representation theorems on convex domains, pairwise-superadditive convex covering lower bounds, and concrete witnesses on `Fin 2 → ℝ`.

**Main declarations**

- `Optimization.IsAffineComponentOn`, `Optimization.IsLinearComponentOn`, `Optimization.exists_mem_affineComponent_of_mem_closure`, `Optimization.exists_mem_linearComponent_of_mem_closure`.
- `Optimization.exists_affine_separator_of_continuousOn_convex`, `Optimization.exists_max_min_affine_of_continuousOn_convex`, `Optimization.exists_min_max_affine_of_continuousOn_convex`, `Optimization.exists_min_max_linear_of_open_closure`.
- `Optimization.card_le_of_pairwise_superadditive_min_convex`, `Optimization.card_le_of_pairwise_superadditive_inf_convex`, `Optimization.normalized_mem_sublevel`, `Optimization.normalized_combo_mem_segment_not_sublevel`, `Optimization.card_le_of_pairwise_superadditive_sublevel_convex_cover`.
- `Optimization.piecewiseLinear_components_witness`, `Optimization.superadditive_min_convex_sharp_witness`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Johansson 2002](https://doi.org/10.1007/3-540-36801-9), *Piecewise Linear Control Systems*


### Merit-Order Greedy Allocation and Binary Stairstep MILP Reformulation

`PaperLib.Optimization.PiecewiseLinear.MeritOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/MeritOrder.lean) · 49 public theorems · 5 definitions · 1,076 lines

Reusable convex-optimization and mixed-integer linear programming (MILP) infrastructure for box-constrained ordered linear minimization over a finite ordered index set `Fin n`: given nonnegative item capacities `cap : Fin n → ℝ`, monotone unit costs `c : Fin n → ℝ`, and a target aggregate load `o : ℝ`, we characterize merit-order greedy allocations, connect them to `Optimization.IsBoxSumFeasible` and `Optimization.boxMinCost`, establish optimality and uniqueness (for strictly increasing costs), and prove equivalence with a cumulative binary stairstep MILP formulation reusing `Optimization.IsBinary`.

**Main declarations**

- **Merit-order predicate and prefix capacities**: `Optimization.IsMeritOrder`, `Optimization.isMeritOrder_def`, `Optimization.isMeritOrder_iff`, `Optimization.IsMeritOrder.eq_cap`, `Optimization.prefixCapacity`, `Optimization.prefixCapacity_def`, `Optimization.prefixCapacity_apply`, `Optimization.prefixCapacity_zero`, `Optimization.prefixCapacity_succ`, `Optimization.prefixCapacity_add_one`, `Optimization.prefixCapacity_nonneg`, `Optimization.prefixCapacity_add_cap_le_sum`, `Optimization.monotone_prefixCapacity`, `Optimization.prefixCapacity_add_cap_le_prefixCapacity`.
- **Canonical greedy merit-order allocation**: `Optimization.meritOrderAlloc`, `Optimization.meritOrderAlloc_def`, `Optimization.meritOrderAlloc_apply`, `Optimization.meritOrderAlloc_nonneg`, `Optimization.meritOrderAlloc_le_cap`, `Optimization.sum_filter_lt_meritOrderAlloc`, `Optimization.sum_meritOrderAlloc_eq_min`, `Optimization.isBoxSumFeasible_meritOrderAlloc`, `Optimization.isMeritOrder_meritOrderAlloc`.
- **Optimality, duality, and uniqueness**: `Optimization.sum_mul_eq_boxMinCost_of_isMeritOrder`, `Optimization.sum_mul_le_of_isBoxSumFeasible_isMeritOrder`, `Optimization.sum_mul_meritOrderAlloc_eq_boxMinCost`, `Optimization.eq_meritOrderAlloc_of_isBoxSumFeasible_isMeritOrder`, `Optimization.eq_of_isBoxSumFeasible_isMeritOrder`, `Optimization.isMeritOrder_of_sum_mul_le_of_strictMono`, `Optimization.isMinOn_boxSum_iff_isMeritOrder`, `Optimization.isMinOn_boxSum_iff_eq_meritOrderAlloc`.
- **Binary stairstep MILP reformulation**: `Optimization.IsMeritOrderMILP`, `Optimization.isMeritOrderMILP_def`, `Optimization.isMeritOrderMILP_iff`, `Optimization.IsMeritOrderMILP.sum_eq`, `Optimization.IsMeritOrderMILP.isBinary`, `Optimization.IsMeritOrderMILP.mul_cap_le`, `Optimization.IsMeritOrderMILP.zero_le`, `Optimization.IsMeritOrderMILP.le_cap`, `Optimization.IsMeritOrderMILP.le_prev`, `Optimization.IsMeritOrderMILP.le_prev_mul_cap`, `Optimization.IsMeritOrderMILP.u_le_of_le`, `Optimization.IsMeritOrderMILP.isBoxSumFeasible`, `Optimization.IsMeritOrderMILP.isMeritOrder`, `Optimization.meritOrderBinaryIndicator`, `Optimization.meritOrderBinaryIndicator_def`, `Optimization.meritOrderBinaryIndicator_eq_one_iff`, `Optimization.meritOrderBinaryIndicator_eq_zero_iff`, `Optimization.isBinary_meritOrderBinaryIndicator`, `Optimization.exists_isMeritOrderMILP_iff`, `Optimization.exists_isMeritOrderMILP_iff_optimal`.
- **Non-vacuity and sharpness witnesses**: `Optimization.meritOrder_zeroCap_witness`, `Optimization.meritOrder_milp_integrality_gap_witness`, `Optimization.meritOrder_tied_cost_witness`.

**Sources**: [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Balas, Ceria & Cornuéjols 1993](https://doi.org/10.1007/bf01581273), *A lift-and-project cutting plane algorithm for mixed 0–1 programs*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Polyhedral Convex Hull, Sorted-Prefix Separation, and Big-M Exactness for Shifted ReLU

`PaperLib.Optimization.PiecewiseLinear.ReLUBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/ReLUBounds.lean) · 25 public theorems · 4 definitions · 716 lines

Exact polyhedral convex hull characterization, active-sorted prefix separation, and binary Big-$M$ linearization exactness for the shifted rectified linear unit `y ↦ relu (dotProduct a y + d)` over an axis-aligned box `box lb ub`.

**Main declarations**

- **Shifted ReLU convex-hull polytope**: `Optimization.reluCutBound`, `Optimization.reluCutBound_def`, `Optimization.IsReLUHullPolytope`, `Optimization.isReLUHullPolytope_def`, `Optimization.isReLUHullPolytope_iff`, `Optimization.convex_isReLUHullPolytope`, `Optimization.relu_le_reluCutBound`, `Optimization.isReLUHullPolytope_relu`, `Optimization.graphOnBox_relu_subset_isReLUHullPolytope`, `Optimization.convexHull_graphOnBox_relu_subset_isReLUHullPolytope`, `Optimization.isReLUHullPolytope_subset_convexHull_graphOnBox_relu`, `Optimization.mem_convexHull_graphOnBox_relu_iff`.
- **Sorted-prefix separation**: `Optimization.exists_prefix_crossing_relu`, `Optimization.prefix_crossing_relu_mem_convexHull`, `Optimization.isReLUHullPolytope_iff_prefix_cut`, `Optimization.IsReLUPrefixPolytope`, `Optimization.isReLUPrefixPolytope_def`, `Optimization.isReLUPrefixPolytope_iff`, `Optimization.isReLUHullPolytope_iff_isReLUPrefixPolytope`.
- **Big-$M$ exactness for shifted ReLU**: `Optimization.IsReLUBigM`, `Optimization.isReLUBigM_def`, `Optimization.isReLUBigM_iff`, `Optimization.IsReLUBigM.eq_relu`, `Optimization.isReLUBigM_of_bounds`, `Optimization.exists_isReLUBigM_iff`, `Optimization.exists_isReLUBigM_box_iff`.

**Sources**: [Anderson, Huchette, Ma et al. 2020](https://doi.org/10.1007/s10107-020-01474-5), *Strong mixed-integer programming formulations for trained neural networks*; [Balas, Ceria & Cornuéjols 1993](https://doi.org/10.1007/bf01581273), *A lift-and-project cutting plane algorithm for mixed 0–1 programs*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Sherali & Adams 1999](https://doi.org/10.1007/978-1-4757-4388-3), *A Reformulation-Linearization Technique for Solving Discrete and Continuous Nonconvex Problems*


### Polyhedral Convex Hull of the Saturated Linear Unit over a Box

`PaperLib.Optimization.PiecewiseLinear.SatLinHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/SatLinHull.lean) · 30 public theorems · 6 definitions · 1,288 lines

Exact polyhedral convex hull characterization, sorted-prefix separation, mixed-integer big-$M$ exactness, and sharpness witnesses for the saturated linear unit `satLin b c (dotProduct a y)` over an axis-aligned box `box lb ub`.

**Main declarations**

- **Envelope predicates and polytope**: `Optimization.IsSatLinUpperEnvelope`, `Optimization.isSatLinUpperEnvelope_def`, `Optimization.isSatLinUpperEnvelope_iff`, `Optimization.isSatLinUpperEnvelope_mono`, `Optimization.IsSatLinLowerEnvelope`, `Optimization.isSatLinLowerEnvelope_def`, `Optimization.isSatLinLowerEnvelope_neg`, `Optimization.isSatLinLowerEnvelope_iff`, `Optimization.isSatLinLowerEnvelope_mono`, `Optimization.IsSatLinHullPolytope`, `Optimization.isSatLinHullPolytope_def`, `Optimization.isSatLinHullPolytope_iff`, `Optimization.isSatLinHullPolytope_neg_iff`, `Optimization.convex_isSatLinUpperEnvelope`, `Optimization.convex_isSatLinLowerEnvelope`, `Optimization.convex_isSatLinHullPolytope`.
- **Soundness, completeness, and convex hull characterization**: `Optimization.isSatLinUpperEnvelope_satLin`, `Optimization.isSatLinLowerEnvelope_satLin`, `Optimization.graphOnBox_satLin_subset_isSatLinHullPolytope`, `Optimization.convexHull_graphOnBox_satLin_subset`, `Optimization.isSatLinHullPolytope_subset_convexHull_graphOnBox_satLin`, `Optimization.mem_convexHull_graphOnBox_satLin_iff`.
- **Branch simplifications and sorted-prefix separation**: `Optimization.isSatLinHullPolytope_iff_eq_left_of_boxMax_le`, `Optimization.isSatLinHullPolytope_iff_eq_right_of_le_boxMin`, `Optimization.isSatLinHullPolytope_iff_eq_dotProduct_of_box_subset`, `Optimization.isSatLinUpperEnvelope_iff_prefix`, `Optimization.isSatLinLowerEnvelope_iff_suffix`.
- **Big-$M$ formulation**: `Optimization.IsSatLinBigM`, `Optimization.isSatLinBigM_def`, `Optimization.isSatLinBigM_iff`, `Optimization.exists_isSatLinBigM_iff`.
- **Non-vacuity and sharpness witnesses**: `Optimization.satLin_twoDim_midpoint_mem_convexHull`, `Optimization.satLin_twoDim_cut_separation_witness`, `Optimization.satLin_twoDim_bigM_witness`.

**Sources**: [Anderson, Huchette, Ma et al. 2020](https://doi.org/10.1007/s10107-020-01474-5), *Strong mixed-integer programming formulations for trained neural networks*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*


### Exact Polyhedral Convex Hull of Soft-Thresholding on a Box

`PaperLib.Optimization.PiecewiseLinear.SoftThresholdHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/SoftThresholdHull.lean) · 36 public theorems · 12 definitions · 1,351 lines

Exact halfspace characterization, single-branch reductions, sign-splitting separation, sorted-prefix separation equivalence, mixed-integer big-M exactness, and sharpness witnesses for the graph of `y ↦ softThreshold lam (dotProduct a y)` over an axis-aligned box `box lb ub`.

**Main declarations**

- **Envelope predicates, duality, and convexity**: `Optimization.IsSoftThreshUpperEnvelope`, `Optimization.isSoftThreshUpperEnvelope_def`, `Optimization.isSoftThreshUpperEnvelope_iff`, `Optimization.IsSoftThreshUpperEnvelope.mono_le`, `Optimization.IsSoftThreshLowerEnvelope`, `Optimization.isSoftThreshLowerEnvelope_def`, `Optimization.isSoftThreshLowerEnvelope_iff`, `Optimization.IsSoftThreshLowerEnvelope.mono_ge`, `Optimization.IsSoftThreshHullPolytope`, `Optimization.isSoftThreshHullPolytope_def`, `Optimization.isSoftThreshHullPolytope_iff`, `Optimization.isSoftThreshHullPolytope_neg_iff`, `Optimization.convex_isSoftThreshUpperEnvelope`, `Optimization.convex_isSoftThreshLowerEnvelope`, `Optimization.convex_isSoftThreshHullPolytope`.
- **Soundness, completeness, and exact convex hull**: `Optimization.isSoftThreshUpperEnvelope_softThreshold`, `Optimization.isSoftThreshLowerEnvelope_softThreshold`, `Optimization.isSoftThreshHullPolytope_softThreshold`, `Optimization.graphOnBox_softThreshold_subset_isSoftThreshHullPolytope`, `Optimization.convexHull_graphOnBox_softThreshold_subset`, `Optimization.isSoftThreshHullPolytope_subset_convexHull_graphOnBox_softThreshold`, `Optimization.mem_convexHull_graphOnBox_softThreshold_iff`.
- **Branch simplifications, sign-splitting, and sorted-prefix separation**: `Optimization.isSoftThreshHullPolytope_iff_of_le_boxMin`, `Optimization.mem_convexHull_graphOnBox_softThreshold_iff_of_le_boxMin`, `Optimization.isSoftThreshHullPolytope_iff_of_boxMax_le_neg`, `Optimization.mem_convexHull_graphOnBox_softThreshold_iff_of_boxMax_le_neg`, `Optimization.isSoftThreshHullPolytope_iff_of_neg_le_boxMin_of_boxMax_le`, `Optimization.mem_convexHull_graphOnBox_softThreshold_iff_of_neg_le_boxMin_of_boxMax_le`, `Optimization.isSoftThreshUpperEnvelope_of_nonpos_of_le_add`, `Optimization.isSoftThreshLowerEnvelope_of_nonneg_of_sub_le`, `Optimization.isSoftThreshHullPolytope_iff_sign_split`, `Optimization.isSoftThreshUpperEnvelope_iff_prefix`, `Optimization.isSoftThreshLowerEnvelope_iff_suffix`.
- **Big-M mixed-integer formulation and sharpness witnesses**: `Optimization.IsSoftThreshBigM`, `Optimization.isSoftThreshBigM_def`, `Optimization.isSoftThreshBigM_iff`, `Optimization.exists_isSoftThreshBigM_iff`, `Optimization.exists_isSoftThreshBigM_box_iff`, `Optimization.softThresholdHull_fin2_tight_witness`, `Optimization.softThresholdHull_fin2_secant_sharpness_witness`.

**Sources**: [Anderson, Huchette, Ma et al. 2020](https://doi.org/10.1007/s10107-020-01474-5), *Strong mixed-integer programming formulations for trained neural networks*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Sherali & Adams 1999](https://doi.org/10.1007/978-1-4757-4388-3), *A Reformulation-Linearization Technique for Solving Discrete and Continuous Nonconvex Problems*


### Symmetric Absolute-Value Piecewise-Linear Functions and Epigraph KKT Exactness

`PaperLib.Optimization.PiecewiseLinear.SymmetricEpigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/PiecewiseLinear/SymmetricEpigraph.lean) · 57 public theorems · 8 definitions · 708 lines

Reusable convex-optimization and mixed-integer linear programming (MILP) infrastructure for even (symmetric) quadratic and piecewise-linear functions of `|f|`, breakpoint-continuous `K`-segment envelopes, symmetric two-inequality and multi-segment linear epigraph KKT exactness under positive prices, and Big-$M$ directional flow decompositions reusing `Optimization.IsBinary`.

**Main declarations**

- **Symmetric quadratic and linear absolute-value functions**: `Optimization.quadAbs`, `Optimization.quadAbs_def`, `Optimization.quadAbs_neg`, `Optimization.quadAbs_zero`, `Optimization.quadAbs_nonneg`, `Optimization.monotoneOn_quadAbs_Ici`, `Optimization.convexOn_quadAbs`, `Optimization.linearAbs`, `Optimization.linearAbs_def`, `Optimization.linearAbs_neg`, `Optimization.linearAbs_zero`, `Optimization.linearAbs_eq_max`, `Optimization.monotoneOn_linearAbs_Ici`, `Optimization.convexOn_linearAbs`, `Optimization.continuous_linearAbs`, `Optimization.quadAbs_ge_tangent`, `Optimization.quadAbs_eq_tangent_of_abs_eq`, `Optimization.quadAbs_le_secant`, `Optimization.quadAbs_eq_secant_of_abs_eq_left`, `Optimization.quadAbs_eq_secant_of_abs_eq_right`.
- **General `K`-segment symmetric piecewise-linear envelopes**: `Optimization.symmPwlMax`, `Optimization.symmPwlMax_def`, `Optimization.symmPwlMax_neg`, `Optimization.le_symmPwlMax`, `Optimization.symmPwlMax_le_iff`, `Optimization.exists_symmPwlMax_eq`, `Optimization.symmPwlMax_le_iff_signed`, `Optimization.convexOn_symmPwlMax`, `Optimization.monotoneOn_symmPwlMax_Ici`, `Optimization.continuous_symmPwlMax`, `Optimization.affineAbs_le_of_breakpoints`, `Optimization.symmPwlMax_eq_of_breakpoints`.
- **Symmetric linear and multi-segment epigraph KKT exactness**: `Optimization.IsSymmLinearEpigraph`, `Optimization.isSymmLinearEpigraph_def`, `Optimization.isSymmLinearEpigraph_iff`, `Optimization.isSymmLinearEpigraph_iff_linearAbs_le`, `Optimization.isSymmLinearEpigraph_linearAbs`, `Optimization.isSymmLinearEpigraph_neg_flow`, `Optimization.convex_isSymmLinearEpigraph`, `Optimization.IsSymmLinearEpigraphKKT`, `Optimization.isSymmLinearEpigraphKKT_def`, `Optimization.isSymmLinearEpigraphKKT_iff`, `Optimization.IsSymmLinearEpigraphKKT.eq_linearAbs_of_pos`, `Optimization.IsSymmLinearEpigraphKKT.eq_pos_branch_of_pos_flow`, `Optimization.IsSymmLinearEpigraphKKT.eq_neg_branch_of_neg_flow`, `Optimization.IsSymmLinearEpigraphKKT.not_of_neg_price`, `Optimization.IsSymmPwlEpigraph`, `Optimization.isSymmPwlEpigraph_def`, `Optimization.isSymmPwlEpigraph_iff`, `Optimization.isSymmPwlEpigraph_iff_symmPwlMax_le`, `Optimization.isSymmPwlEpigraph_symmPwlMax`, `Optimization.isSymmPwlEpigraph_neg_flow`, `Optimization.convex_isSymmPwlEpigraph`, `Optimization.IsSymmPwlEpigraphKKT`, `Optimization.isSymmPwlEpigraphKKT_def`, `Optimization.isSymmPwlEpigraphKKT_iff`, `Optimization.IsSymmPwlEpigraphKKT.eq_symmPwlMax_of_pos`, `Optimization.IsSymmPwlEpigraphKKT.not_of_neg_price`.
- **Big-$M$ directional flow decomposition**: `Optimization.IsDirectionalSplit`, `Optimization.isDirectionalSplit_def`, `Optimization.isDirectionalSplit_iff`, `Optimization.IsDirectionalSplit.mul_eq_zero`, `Optimization.IsDirectionalSplit.add_eq_abs`, `Optimization.IsDirectionalSplit.eq_max_zero`, `Optimization.exists_isDirectionalSplit_iff`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*


