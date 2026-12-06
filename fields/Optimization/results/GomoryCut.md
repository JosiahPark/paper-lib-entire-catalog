# Gomory Cut

Area `PaperLib.Optimization.GomoryCut` of DeepMind's PaperLib: 4 modules, 285 public theorems, 59 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Disjunction` | 101 | Mixed-Integer Cutting Planes, Split Disjunctions, and Euclidean Cut Efficacy |
| `Hierarchy` | 22 | Four-Level Cutting-Plane Hierarchy and Strictness Witnesses |
| `Inequality` | 85 | Gomory Mixed-Integer Inequalities, Slack Reformulation, and Weak-GMI Dominance |
| `SimplexTableau` | 77 | Simplex Tableaux, Corner Polyhedra, Minkowski-Gauge Intersection Cuts, and GMI Efficacy |

### Mixed-Integer Cutting Planes, Split Disjunctions, and Euclidean Cut Efficacy

`PaperLib.Optimization.GomoryCut.Disjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GomoryCut/Disjunction.lean) · 101 public theorems · 20 definitions · 940 lines

Reusable optimization infrastructure for mixed-integer linear programming (MILP) relaxations, classical versus optimality-preserving cutting planes, polyhedral and split disjunctions, elementary fractional-coordinate splits, and Euclidean cut efficacy in `n → ℝ`:

1. **MILP feasible sets, LP relaxations, and optimal values** (`\label{def:milp_cutting_planes}`, `\label{prop:classical_vs_value_preserving_cut}`): `Optimization.lpRelaxSet`, `Optimization.milpFeasibleSet`, `Optimization.milpOptValue`, `Optimization.IsLPOptimal`, `Optimization.IsMILPOptimal`, `Optimization.cutHalfspace`, `Optimization.cutHyperplane`, `Optimization.IsClassicalCut`, and `Optimization.IsValuePreservingCut`, proving objective preservation for classical cuts and exhibiting a planar symmetry-breaking cut on `[0, 1]² ∩ {x₀ + x₁ ≥ 1}` that preserves the optimal value without being a classical cut.
2. **Polyhedral disjunctions, split disjunctions, and split cuts** (`\label{def:polyhedral_and_split_cuts}`, `\label{thm:split_disjunction_validity}`): `Optimization.IsPolyhedralDisjunction`, `Optimization.IsDisjunctiveCut`, `Optimization.IsSplitVector`, `Optimization.splitLeft`, `Optimization.splitRight`, `Optimization.splitOpenSet`, `Optimization.splitClosedSlab`, `Optimization.IsSplitCut`, and `Optimization.elemSplitVec`, proving lattice-freeness of `splitOpenSet` and of `interior (splitClosedSlab π π₀)` for `π ≠ 0`, split coverage of `P ∩ mixedIntPoints J`, inclusion of split cuts in disjunctive and classical cuts, and floor/ceiling elementary splits.
3. **Euclidean cut efficacy and exact hyperplane / half-space distance** (`\label{def:cut_efficacy}`, `\label{thm:cut_efficacy_infdist}`): `Optimization.cutEfficacy` and `Optimization.cutHyperplaneFoot`, proving strict positivity and positive-scaling invariance of `cutEfficacy` and identifying `|cutEfficacy α β x|` and `cutEfficacy α β x` with `Metric.infDist` in `EuclideanSpace ℝ n` to the cutting hyperplane and cutting half-space.

**Main declarations**

- `Optimization.lpRelaxSet`, `Optimization.milpFeasibleSet`, `Optimization.milpOptValue`, `Optimization.IsLPOptimal`, `Optimization.IsMILPOptimal`, `Optimization.lp_obj_le_milp_obj`, `Optimization.milpOptValue_anti`, `Optimization.milpOptValue_lpRelaxSet_le_milpFeasibleSet`.
- `Optimization.cutHalfspace`, `Optimization.cutHyperplane`, `Optimization.IsClassicalCut`, `Optimization.IsValuePreservingCut`, `Optimization.IsValuePreservingCut.milpOptValue_eq`, `Optimization.IsClassicalCut.isValuePreservingCut`, `Optimization.exists_isValuePreservingCut_not_isClassicalCut_fin_two`.
- `Optimization.IsPolyhedralDisjunction`, `Optimization.IsDisjunctiveCut`, `Optimization.IsDisjunctiveCut.isClassicalCut`, `Optimization.IsSplitVector`, `Optimization.splitLeft`, `Optimization.splitRight`, `Optimization.splitOpenSet`, `Optimization.splitClosedSlab`, `Optimization.IsSplitCut`, `Optimization.elemSplitVec`, `Optimization.interior_splitClosedSlab_eq_splitOpenSet`, `Optimization.IsSplitCut.isClassicalCut`, `Optimization.IsSplitCut.isDisjunctiveCut`, `Optimization.splitRight_elemSplitVec_floor_eq_ceil`.
- `Optimization.cutEfficacy`, `Optimization.cutHyperplaneFoot`, `Optimization.abs_cutEfficacy_eq_infDist_hyperplane`, `Optimization.dist_toLp_le_abs_cutEfficacy_iff`, `Optimization.dist_toLp_eq_infDist_hyperplane_iff`, `Optimization.cutEfficacy_eq_infDist_hyperplane`, `Optimization.cutEfficacy_eq_infDist_halfspace`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Cook, Kannan & Schrijver 1990](https://doi.org/10.1007/bf01580858), *Chvátal closures for mixed integer programming problems*; [Cornuéjols 2007](https://doi.org/10.1007/s10107-006-0086-0), *Valid inequalities for mixed integer linear programs*


### Four-Level Cutting-Plane Hierarchy and Strictness Witnesses

`PaperLib.Optimization.GomoryCut.Hierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GomoryCut/Hierarchy.lean) · 22 public theorems · 17 definitions · 959 lines

Complete inclusion chain and cut-polyhedron-distinct strictness witnesses for the four-level simplex cutting-plane hierarchy on standard-form mixed-integer linear programs `(A, b, J)`:

1. **Hierarchy predicates, finiteness, and unconditional inclusions**: `IsBFSGmiCut` (`finite_setOf_isBFSGmiCut`), `IsSplitIntersectionCut`, `IsPolyhedralIntersectionCut`, and `IsBFSGmiCut → IsSplitIntersectionCut → IsSplitCut`, `IsSplitIntersectionCut → IsPolyhedralIntersectionCut → IsIntersectionCut`, `IsPolyhedralIntersectionCut → IsDisjunctiveCut` (`[Finite m]`).
2. **Cut-polyhedron-distinct strictness theorems**:
- **BFS GMI vs. split cuts** (`exists_isSplitCut_not_isBFSGmiCut`, `exists_infinite_splitCuts_distinct_from_isBFSGmiCut`) on `Fin 2 × Fin 4`, `J = {0, 1}`.
- **Split vs. intersection cuts** (`exists_isIntersectionCut_not_isSplitCut`) via a `ℤ²`-lattice-free triangle in `Fin 2 × Fin 4`, `J = {0, 1}`.
- **Intersection vs. disjunctive cuts** (`exists_isDisjunctiveCut_not_isIntersectionCut`) via a four-branch disjunction on the standard-form pentagon in `Fin 3 × Fin 5`, `J = {0, 1}`.

**Main declarations**

- `Optimization.IsBFSGmiCut`, `Optimization.finite_setOf_isBFSGmiCut`, `Optimization.IsSplitIntersectionCut`, `Optimization.IsPolyhedralIntersectionCut`.
- `Optimization.IsBFSGmiCut.isSplitIntersectionCut`, `Optimization.IsSplitIntersectionCut.isSplitCut`, `Optimization.IsBFSGmiCut.isSplitCut`, `Optimization.IsSplitIntersectionCut.isPolyhedralIntersectionCut`, `Optimization.IsPolyhedralIntersectionCut.isIntersectionCut`, `Optimization.IsSplitIntersectionCut.isIntersectionCut`, `Optimization.IsBFSGmiCut.isPolyhedralIntersectionCut`, `Optimization.IsBFSGmiCut.isIntersectionCut`, `Optimization.IsPolyhedralIntersectionCut.isDisjunctiveCut`, `Optimization.IsSplitIntersectionCut.isDisjunctiveCut`, `Optimization.IsBFSGmiCut.isDisjunctiveCut`.
- `Optimization.exists_isSplitCut_not_isBFSGmiCut`, `Optimization.exists_infinite_splitCuts_distinct_from_isBFSGmiCut`, `Optimization.exists_isIntersectionCut_not_isSplitCut`, `Optimization.exists_isDisjunctiveCut_not_isIntersectionCut`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Cornuéjols 2007](https://doi.org/10.1007/s10107-006-0086-0), *Valid inequalities for mixed integer linear programs*; [Caprara & Letchford 2003](https://doi.org/10.1007/s10107-002-0320-3), *On the separation of split cuts and related inequalities*; [Andersen, Cornuéjols & Li 2005](https://doi.org/10.1287/mnsc.1050.0382), *Reduce-and-Split Cuts: Improving the Performance of Mixed-Integer Gomory Cuts*


### Gomory Mixed-Integer Inequalities, Slack Reformulation, and Weak-GMI Dominance

`PaperLib.Optimization.GomoryCut.Inequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GomoryCut/Inequality.lean) · 85 public theorems · 10 definitions · 948 lines

This module develops the algebraic and polyhedral foundations of Gomory mixed-integer (GMI) cutting planes for standard-form mixed-integer linear programs in finite-dimensional coordinate spaces `n → ℝ`:

1. **Standard-form MILPs and slack-variable equivalence**: `milpStdFeasibleSet A b J`, antitonicity in `J`, and the slack-variable reformulation (`slackStdMatrix A`, `slackStdFeasibleEquiv`) identifying `{x | A *ᵥ x ≤ b ∧ ∀ i, 0 ≤ x i} ∩ mixedIntPoints J` with equality-form MILPs on `n ⊕ m` while preserving linear objectives, LP optimality, and `milpOptValue`.
2. **GMI and weak-GMI inequalities**: coordinatewise formulas `gmiCoeff` and `weakGmiCoeff`, cut normal vectors `gmiCutVec` and `weakGmiCutVec`, cut functionals `gmiCutLhs` and `weakGmiCutLhs`, specialization at `J = ∅`, and four-sum and two-sum `Finset` decompositions.
3. **Step-by-step derivation and validity of the GMI inequality**: ceiling-fractional identity `ceil_add_fract_sub_one_eq`, strengthening inequality `gmi_strengthening_lt`, modular remainder coefficients `gmiRemainderCoeff` and integer-shift identity `exists_int_gmi_fract_sum_eq`, disjunctive branch bounds, maximum aggregation `one_le_dotProduct_max_of_or`, and global validity `one_le_gmiCutLhs_of_dotProduct_eq` and `one_le_gmiCutLhs_of_mem_milpStdFeasibleSet`.
4. **Orthant dominance, set antitonicity, nonvanishing, and strict witnesses**: nonnegativity `gmiCoeff_nonneg`, antitonicity `gmiCoeff_antitone`, dominance over `weakGmiCoeff` (`gmiCoeff_le_weakGmiCoeff`), strict strengthening outside `[Int.fract b - 1, Int.fract b]` (`gmiCoeff_lt_iff_notMem_Icc_of_mem_diff`, `gmiCoeff_lt_of_mem_diff`, `gmiCoeff_lt_of_mem_diff_of_gt`), cut-level orthant dominance, nonvanishing `gmiCutVec_ne_zero_of_exists_feasible`, and `Fin 2 → ℝ` strict-dominance witnesses.

**Main declarations**

- `Optimization.milpStdFeasibleSet`, `Optimization.slackStdMatrix`, `Optimization.slackStdFeasibleEquiv`, `Optimization.milpOptValue_slackStdMatrix_sumElim`, `Optimization.sumElim_sub_mulVec_mem_milpStdFeasibleSet_iff`, `Optimization.proj_inl_mem_of_mem_milpStdFeasibleSet`, `Optimization.sumElim_zero_dotProduct`.
- `Optimization.fract_pos_iff_notMem_range_intCast`, `Optimization.gmiCoeff`, `Optimization.gmiCutVec`, `Optimization.gmiCutLhs`, `Optimization.weakGmiCoeff`, `Optimization.weakGmiCutVec`, `Optimization.weakGmiCutLhs`, `Optimization.sum_gmi_four_parts_eq_gmiCutLhs`.
- `Optimization.ceil_add_fract_sub_one_eq`, `Optimization.gmi_strengthening_lt`, `Optimization.gmiRemainderCoeff`, `Optimization.exists_int_gmi_fract_sum_eq`, `Optimization.one_le_dotProduct_max_of_or`, `Optimization.one_le_gmiCutLhs_of_dotProduct_eq`, `Optimization.one_le_gmiCutLhs_of_mem_milpStdFeasibleSet`.
- `Optimization.gmiCoeff_nonneg`, `Optimization.gmiCoeff_antitone`, `Optimization.gmiCoeff_le_weakGmiCoeff`, `Optimization.gmiCoeff_lt_of_mem_diff`, `Optimization.gmiCutLhs_le_of_subset`, `Optimization.one_le_gmiCutLhs_of_subset`, `Optimization.gmiCutLhs_le_weakGmiCutLhs`, `Optimization.one_le_weakGmiCutLhs_of_one_le_gmiCutLhs`, `Optimization.gmiCutVec_ne_zero_of_exists_feasible`, `Optimization.exists_strict_dominance_gmiCutLhs_fin_two`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Gomory 1958](https://doi.org/10.1090/s0002-9904-1958-10224-4), *Outline of an algorithm for integer solutions to linear programs*; [Gomory 1960](https://openalex.org/W2103254960), *An Algorithm for the Mixed Integer Problem*; [Cornuéjols 2007](https://doi.org/10.1007/s10107-006-0086-0), *Valid inequalities for mixed integer linear programs*


### Simplex Tableaux, Corner Polyhedra, Minkowski-Gauge Intersection Cuts, and GMI Efficacy

`PaperLib.Optimization.GomoryCut.SimplexTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GomoryCut/SimplexTableau.lean) · 77 public theorems · 12 definitions · 1,025 lines

Flags: 1 formalization caveat

Polyhedral, conic, and metric theory of simplex-tableau cutting planes for standard-form MILPs:

1. **Simplex bases and corner polyhedra**: `SimplexBasis A`, `basicSol`, `tableauCoeff`, `tableauRowVec`, `cornerRay`, conic ray decompositions, BFS extreme points, `cornerPolyhedron`.
2. **Minkowski-gauge intersection cuts**: `intersectionCutCoeff`, `intersectionCutVec`, `intersectionCutLhs`, `IsIntersectionCut`, conic/MILP validity, and `IsDisjunctiveCut` inclusion.
3. **Tableau GMI and weak-GMI cuts as split intersection cuts**: `gauge_preimage_add_splitClosedSlab`, `gmiSplitVec`, and GMI / weak-GMI slab identities.
4. **Closed-form Euclidean efficacy**: inverse-norm efficacy at `basicSol`, strict positivity, and strengthened GMI dominance over weak-GMI efficacy.

**Main declarations**

- `Optimization.SimplexBasis`, `Optimization.SimplexBasis.basicSol`, `Optimization.SimplexBasis.tableauCoeff`, `Optimization.SimplexBasis.tableauRowVec`, `Optimization.SimplexBasis.cornerRay`, `Optimization.SimplexBasis.cornerPolyhedron`, `Optimization.SimplexBasis.cornerPolyhedron_eq_setOf_exists_nonneg_sum_cornerRay`, `Optimization.SimplexBasis.basicSol_mem_extremePoints_of_isPrimalFeasible`.
- `Optimization.SimplexBasis.intersectionCutVec`, `Optimization.IsIntersectionCut`, `Optimization.SimplexBasis.one_le_intersectionCutLhs_of_mem_cornerPolyhedron_diff`, `Optimization.SimplexBasis.isDisjunctiveCut_neg_intersectionCutVec_of_isConvexPolyhedron`.
- `Optimization.gauge_preimage_add_splitClosedSlab`, `Optimization.SimplexBasis.gmiSplitVec`, `Optimization.SimplexBasis.intersectionCutVec_splitClosedSlab_gmiSplitVec`, `Optimization.SimplexBasis.intersectionCutVec_splitClosedSlab_elemSplitVec`.
- `Optimization.SimplexBasis.cutEfficacy_neg_gmiCutVec_basicSol`, `Optimization.SimplexBasis.cutEfficacy_weakGmi_le_gmi_basicSol`, `Optimization.SimplexBasis.cutEfficacy_weakGmi_lt_gmi_basicSol_iff`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Gomory 1969](https://doi.org/10.1016/0024-3795(69)90017-2), *Some polyhedra related to combinatorial problems*; [Balas 1971](https://doi.org/10.1287/opre.19.1.19), *Intersection Cuts—A New Type of Cutting Planes for Integer Programming*; [Cornuéjols 2007](https://doi.org/10.1007/s10107-006-0086-0), *Valid inequalities for mixed integer linear programs*


