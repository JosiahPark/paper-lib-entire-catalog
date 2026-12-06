# Big M

Area `PaperLib.Optimization.BigM` of DeepMind's PaperLib: 15 modules, 721 public theorems, 71 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbsDifference` | 23 | Binary-Complementarity Linearization of Bounded Absolute Differences |
| `AbsLinearization` | 7 | Unbounded-Domain Big-$M$ Linearization of Absolute Differences |
| `BilinearProduct` | 55 | Glover–McCormick Linearizations of Continuous–Binary Products |
| `Complementarity` | 62 | Big-$M$ Linearization of Complementarity Constraints |
| `ConditionalBox` | 69 | Conditional Fixed-or-Box Disjunctive Linearizations and Binary Selection Sums |
| `ForbiddenZone` | 46 | Disjunctive Two-Zone and Forbidden-Zone Linearizations |
| `IndicatorEq` | 76 | Big-$M$ Gated Affine Equalities and Monotone Binary Symmetry Chains |
| `IntervalIndicator` | 93 | Big-$M$ Linearizations of Half-Open Interval Indicators |
| `IntervalOverlap` | 47 | Big-$M$ Linearizations of Interval Partition Overlap Fractions |
| `MultiChoiceMerge` | 21 | Multi-Choice Big-$M$ Merging and Relaxation Tightening |
| `MultipleChoice` | 38 | Binary Multiple-Choice Disaggregation, Perspective Homogenization, and Secant Interpolation |
| `PositivePart` | 33 | Big-$M$ Linearization of the Positive Part |
| `ProductLinearization` | 43 | Fortet, McCormick, and Multilinear Binary-Product Linearizations |
| `SOS2` | 77 | Special Ordered Sets of Type 2 (SOS2) and Piecewise Surrogate Interpolation |
| `Sos1McCormick` | 31 | SOS1 and McCormick Linearization of Finite Minimization Problems |

### Binary-Complementarity Linearization of Bounded Absolute Differences

`PaperLib.Optimization.BigM.AbsDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/AbsDifference.lean) · 23 public theorems · 1 definitions · 322 lines

Reusable mixed-integer linear programming (MILP) infrastructure for exact linearization of `|ρ - lam|` and weighted sums over `[0, 1]²` (and more generally whenever `|ρ - lam| ≤ 1`) via binary branching `entry ∈ {0, 1}` and complementary directional slacks `νPos, νNeg ∈ [0, 1]`.

**Main declarations**

- **Linearized absolute difference**: `Optimization.IsAbsDiffLinearized`, `Optimization.isAbsDiffLinearized_def`, `Optimization.isAbsDiffLinearized_iff`, `Optimization.isAbsDiffLinearized_swap_iff`, `Optimization.IsAbsDiffLinearized.eq_zero_of_entry_eq_zero`, `Optimization.IsAbsDiffLinearized.eq_zero_of_entry_eq_one`, `Optimization.IsAbsDiffLinearized.mul_eq_zero`, `Optimization.IsAbsDiffLinearized.eq_max_zero`, `Optimization.IsAbsDiffLinearized.add_eq_abs`, `Optimization.IsAbsDiffLinearized.abs_sub_le_one`, `Optimization.IsAbsDiffLinearized.entry_eq_zero_of_lt`, `Optimization.IsAbsDiffLinearized.entry_eq_one_of_lt`.
- **Existence and exact inequality/equality equivalences**: `Optimization.exists_isAbsDiffLinearized_of_abs_sub_le_one`, `Optimization.exists_isAbsDiffLinearized_iff`, `Optimization.exists_isAbsDiffLinearized`, `Optimization.mul_abs_sub_ge_iff_exists`, `Optimization.mul_abs_sub_le_iff_exists`, `Optimization.mul_abs_sub_eq_iff_exists`.
- **Finite-sum linearizations**: `Optimization.sum_mul_abs_sub_eq_of_isAbsDiffLinearized`, `Optimization.finset_sum_mul_abs_sub_ge_iff_exists`, `Optimization.sum_mul_abs_sub_ge_iff_exists`, `Optimization.sum_mul_mul_abs_sub_ge_iff_exists`, `Optimization.sum_mul_abs_sub_le_iff_exists`, `Optimization.sum_mul_abs_sub_eq_iff_exists`.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Balas 1979](https://doi.org/10.1016/s0167-5060(08)70342-x), *Disjunctive Programming*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*


### Unbounded-Domain Big-$M$ Linearization of Absolute Differences

`PaperLib.Optimization.BigM.AbsLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/AbsLinearization.lean) · 7 public theorems · 1 definitions · 104 lines

Mixed-integer linear programming linearization `Optimization.IsBigMAbsLinearized U y z w ξ` of the absolute difference `w = |y - z|` over unbounded real operands `y, z : ℝ`, parameterized by a Big-$M$ constant `U : ℝ` and a binary orientation variable `ξ` (`Optimization.IsBinary ξ`).

**Main declarations**

- `Optimization.IsBigMAbsLinearized`, `Optimization.isBigMAbsLinearized_def`, `Optimization.isBigMAbsLinearized_iff`: Big-$M$ MILP predicate for `w = |y - z|` with `ξ ∈ {0, 1}`.
- `Optimization.IsBigMAbsLinearized.eq_abs`, `Optimization.IsBigMAbsLinearized.nonneg`, `Optimization.IsBigMAbsLinearized.isBinary_xi`: soundness properties for arbitrary `U : ℝ`.
- `Optimization.exists_xi_isBigMAbsLinearized_iff` and `Optimization.isBigMAbsLinearized_indicator`: exact existence characterization `w = |y - z| ∧ 2 * |y - z| ≤ U` and explicit indicator witness.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Balas 1979](https://doi.org/10.1016/s0167-5060(08)70342-x), *Disjunctive Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Glover–McCormick Linearizations of Continuous–Binary Products

`PaperLib.Optimization.BigM.BilinearProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/BilinearProduct.lean) · 55 public theorems · 3 definitions · 596 lines

Reusable mixed-integer optimization infrastructure for exclusive binary sums, two-sided box McCormick envelopes of continuous–binary products `w = u * δ`, their convex-hull characterization, and nonnegative Glover Big-$M$ product and complementary product linearizations over `ℝ`.

**Main declarations**

- **Exclusive binary finite sums**: `Optimization.isBinary_sum_of_le_one`, `Optimization.isBinary_sum_subset_of_le_one`, `Optimization.sum_eq_zero_iff_of_isBinary`, `Optimization.eq_zero_of_ne_of_sum_le_one`, `Optimization.sum_eq_one_iff_existsUnique_of_isBinary`.
- **Two-sided binary box McCormick envelopes**: `Optimization.IsBinaryBoxMcCormick`, `Optimization.isBinaryBoxMcCormick_one_sub_iff`, `Optimization.isBinaryBoxMcCormick_one_sub_sub_iff`, `Optimization.isBinaryBoxMcCormick_zero_iff`, `Optimization.isBinaryBoxMcCormick_one_iff`, `Optimization.IsBinaryBoxMcCormick.mem_Icc_box`, `Optimization.IsBinaryBoxMcCormick.eq_mul`, `Optimization.IsBinaryBoxMcCormick.mem_Icc`, `Optimization.isBinaryBoxMcCormick_iff_eq_mul`, `Optimization.isBinaryBoxMcCormick_mul_self`, `Optimization.existsUnique_isBinaryBoxMcCormick`, `Optimization.convex_isBinaryBoxMcCormick`, `Optimization.exists_isBinaryBoxMcCormick_iff_mem_Icc`, `Optimization.isBinaryBoxMcCormick_iff_exists_convex_comb`.
- **Nonnegative Glover Big-$M$ products and complements**: `Optimization.IsGloverBigM`, `Optimization.IsComplGloverBigM`, `Optimization.isGloverBigM_iff_isBinaryBoxMcCormick`, `Optimization.isComplGloverBigM_iff_isGloverBigM_one_sub`, `Optimization.isGloverBigM_zero_iff`, `Optimization.isGloverBigM_one_iff`, `Optimization.isComplGloverBigM_zero_iff`, `Optimization.isComplGloverBigM_one_iff`, `Optimization.IsGloverBigM.mono_bigM`, `Optimization.IsGloverBigM.mono_bigM_of_pos`, `Optimization.IsComplGloverBigM.mono_bigM`, `Optimization.IsComplGloverBigM.mono_bigM_of_pos`, `Optimization.IsGloverBigM.eq_mul`, `Optimization.IsGloverBigM.nonneg_left`, `Optimization.IsGloverBigM.le_bigM`, `Optimization.isGloverBigM_iff_eq_mul`, `Optimization.isGloverBigM_mul_self`, `Optimization.existsUnique_isGloverBigM`, `Optimization.IsComplGloverBigM.eq_mul_one_sub`, `Optimization.IsComplGloverBigM.nonneg_left`, `Optimization.IsComplGloverBigM.le_bigM`, `Optimization.isComplGloverBigM_iff_eq_mul_one_sub`, `Optimization.isComplGloverBigM_mul_one_sub_self`, `Optimization.existsUnique_isComplGloverBigM`, `Optimization.IsGloverBigM.add_eq_of_compl`, `Optimization.IsGloverBigM.mul_eq_zero_of_compl`, `Optimization.IsGloverBigM.sub_eq_mul_two_sub_one_of_compl`, `Optimization.IsGloverBigM.sub_eq_ite_of_compl`.
- **Sharpness and non-vacuity witnesses**: `Optimization.not_exists_isGloverBigM_of_lt`, `Optimization.not_exists_isGloverBigM_one_of_neg`, `Optimization.exists_isGloverBigM_fractional_gap`, `Optimization.not_isGloverBigM_mono_of_gt_one`, `Optimization.isGloverBigM_concrete_witness`.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Glover 1975](https://doi.org/10.1287/mnsc.22.4.455), *Improved Linear Integer Programming Formulations of Nonlinear Integer Problems*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*; [Balas 1998](https://doi.org/10.1016/s0166-218x(98)00136-x), *Disjunctive programming: Properties of the convex hull of feasible points*


### Big-$M$ Linearization of Complementarity Constraints

`PaperLib.Optimization.BigM.Complementarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/Complementarity.lean) · 62 public theorems · 4 definitions · 652 lines

This module develops the Fortuny-Amat and McCarl (1981) mixed-integer linear programming (MILP) Big-$M$ reformulation of scalar and finite-dimensional complementarity constraints `0 ≤ u`, `0 ≤ v`, `u * v = 0` over `ℝ`:

1. **Scalar Fortuny-Amat–McCarl Big-$M$ complementarity (`Optimization.SatisfiesComplBigM`)**: projection helpers, swap duality under `b ↦ 1 - b`, monotonicity in `(M₁, M₂)`, binary branch evaluations at `b = 0` and `b = 1`, unconditional soundness `u * v = 0` for arbitrary `M₁, M₂ : ℝ`, unconditional disjunctive characterization, canonical binary indicator witness `Optimization.complBigMBinary`, exact bounded equivalence under `0 ≤ M₁` and `0 ≤ M₂`, and strict-complementarity uniqueness (`0 < u + v`) versus degenerate ambiguity at `(u, v) = (0, 0)`.
2. **Vector / NCP / LCP and two-sided box KKT specializations**: coordinatewise lifting `Optimization.SatisfiesVecComplBigM`, soundness and bounded equivalence with `Complementarity.IsNCPSolution` and `Complementarity.IsLCPSolution`, explicit a priori matrix-entry slack Big-$M$ bounds `Optimization.lcpSlackBigM` on a primal box `0 ≤ x ≤ M₁`, and two-sided box-constraint KKT complementarity on `[lo, hi]` with natural primal Big-$M$ constant `hi - lo`, valid clique cut `bLo + bHi ≤ 1`, and dual multiplier orthogonality `μLo * μHi = 0` when `lo < hi`.
3. **Sharpness, LP relaxation gap, and failure-mode witnesses**: cutoff of valid complementary solutions under insufficient `M₁ < u` (`0 < u`), tight continuous LP relaxation product bound `u * v ≤ M₁ * M₂ / 4` on `b ∈ [0, 1]` attained at the fractional midpoint `(M₁ / 2, M₂ / 2, 1 / 2)`, sign-inverted unguarded Big-$M$ failure admitting `0 < u * v` at binary `b = 0`, and concrete numerical scalar and `Fin 2` LCP witnesses.

**Main declarations**

- **Scalar complementarity Big-$M$ system**: `Optimization.SatisfiesComplBigM`, `Optimization.satisfiesComplBigM_swap_iff`, `Optimization.SatisfiesComplBigM.mono`, `Optimization.satisfiesComplBigM_zero_iff`, `Optimization.satisfiesComplBigM_one_iff`, `Optimization.SatisfiesComplBigM.mul_eq_zero`, `Optimization.exists_isBinary_satisfiesComplBigM_iff_or`, `Optimization.exists_isBinary_satisfiesComplBigM_iff`.
- **Canonical binary witness, uniqueness, and degenerate ambiguity**: `Optimization.complBigMBinary`, `Optimization.isBinary_complBigMBinary`, `Optimization.satisfiesComplBigM_complBigMBinary`, `Optimization.SatisfiesComplBigM.eq_one_of_u_pos`, `Optimization.SatisfiesComplBigM.eq_zero_of_v_pos`, `Optimization.existsUnique_isBinary_satisfiesComplBigM_of_add_pos`, `Optimization.satisfiesComplBigM_zero_zero_zero`, `Optimization.satisfiesComplBigM_zero_zero_one`, `Optimization.satisfiesComplBigM_zero_zero_ambiguous`.
- **Vector NCP/LCP bridges and box KKT complementarity**: `Optimization.SatisfiesVecComplBigM`, `Optimization.isNCPSolution_of_satisfiesVecComplBigM`, `Optimization.exists_satisfiesVecComplBigM_iff_isNCPSolution`, `Optimization.isLCPSolution_of_satisfiesVecComplBigM`, `Optimization.exists_satisfiesVecComplBigM_iff_isLCPSolution`, `Optimization.lcpSlackBigM`, `Optimization.exists_satisfiesVecComplBigM_lcpSlackBigM_iff_isLCPSolution`, `Optimization.exists_isBinary_satisfiesComplBigM_sub_lo_iff`, `Optimization.exists_isBinary_satisfiesComplBigM_hi_sub_iff`, `Optimization.box_kkt_complBigM_add_binary_le_one`, `Optimization.box_kkt_complBigM_mul_multipliers_eq_zero`.
- **Sharpness and counterexample witnesses**: `Optimization.not_exists_satisfiesComplBigM_of_lt`, `Optimization.SatisfiesComplBigM.mul_le_quarter_of_mem_Icc`, `Optimization.exists_lp_relaxation_complBigM_mul_pos`, `Optimization.exists_sign_inverted_complBigM_mul_pos`, `Optimization.not_exists_satisfiesComplBigM_cutoff_witness`, `Optimization.exists_satisfiesVecComplBigM_fin_two_lcp_witness`.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Luo, Pang & Ralph 1996](https://doi.org/10.1017/cbo9780511983658), *Mathematical Programs with Equilibrium Constraints*; [Fortuny-Amat & McCarl 1981](https://doi.org/10.1057/jors.1981.156), *A Representation and Economic Interpretation of a Two-Level Programming Problem*


### Conditional Fixed-or-Box Disjunctive Linearizations and Binary Selection Sums

`PaperLib.Optimization.BigM.ConditionalBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/ConditionalBox.lean) · 69 public theorems · 4 definitions · 780 lines

Reusable mixed-integer optimization infrastructure for Balas conditional fixed-or-box disjunctive couplings (`z = 0 → x = xFix`, `z = 1 → x ∈ [l, u]`), their symmetric Big-$M$ specializations (`z = 1 → |x| ≤ M`), exact disjunctive convex hull characterizations on `z ∈ [0, 1]`, and finite-subset binary selection sums with discrete global minimum attainment.

**Main declarations**

- **Conditional fixed-or-box & symmetric couplings**: `Optimization.IsConditionalBox`, `Optimization.IsConditionalSymBox`, `Optimization.isConditionalSymBox_iff_isConditionalBox`, `Optimization.isConditionalBox_zero_fix_iff`, `Optimization.isConditionalBox_zero_iff`, `Optimization.IsConditionalBox.eq_of_zero`, `Optimization.isConditionalBox_self_zero`, `Optimization.isConditionalBox_one_iff`, `Optimization.IsConditionalBox.mem_Icc_of_one`, `Optimization.isConditionalBox_iff_of_isBinary`, `Optimization.isConditionalSymBox_zero_iff`, `Optimization.isConditionalSymBox_one_iff`, `Optimization.isConditionalSymBox_iff_of_isBinary`, `Optimization.IsConditionalBox.mem_Icc_div_of_pos`, `Optimization.not_isConditionalBox_one_of_lt`, `Optimization.IsConditionalBox.mono`, `Optimization.IsConditionalSymBox.mono`.
- **Balas disjunctive convex hull exactness & fractional interiority**: `Optimization.convex_conditionalBoxSet`, `Optimization.convex_conditionalBoxPairSet`, `Optimization.convexHull_conditionalBox_eq`, `Optimization.convexHull_conditionalBox_pair_eq`, `Optimization.conditionalBoxSet_eq_singleton_of_lt`, `Optimization.exists_isConditionalBox_half_ne_iff`, `Optimization.exists_fractional_isConditionalBox`, `Optimization.exists_isConditionalBox_half_notMem_Icc`.
- **Finite-subset binary selection sums & global attainment**: `Optimization.binarySelectionSum`, `Optimization.binarySelectionSum_zero`, `Optimization.binarySelectionSum_one`, `Optimization.binarySelectionSum_nonneg`, `Optimization.binarySelectionSum_le_card`, `Optimization.binarySelectionSum_mono`, `Optimization.binaryActiveSet`, `Optimization.binarySelectionSum_eq_card_binaryActiveSet`, `Optimization.binarySelectionSum_eq_card_filter`, `Optimization.binarySelectionSum_nat_val`, `Optimization.binarySelectionSum_eq_zero_iff`, `Optimization.one_le_binarySelectionSum_of_exists_ne_zero`, `Optimization.exists_isMinOn_binarySelectionSum`, `Optimization.lpRelax_binarySelectionSum_le`, `Optimization.isMinOn_binarySelectionSum_of_lpRelax`.
- **Non-vacuity & sharpness witnesses**: single-state and coupled two-state hull points, empty-box collapse, and a strict LP-to-IP minimum gap on coupled conditional-box systems.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Grossmann 2002](https://doi.org/10.1023/a:1021039126272), *Review of Nonlinear Mixed-Integer and Disjunctive Programming Techniques*; [Balas 1979](https://doi.org/10.1016/s0167-5060(08)70342-x), *Disjunctive Programming*; [Balas 1998](https://doi.org/10.1016/s0166-218x(98)00136-x), *Disjunctive programming: Properties of the convex hull of feasible points*


### Disjunctive Two-Zone and Forbidden-Zone Linearizations

`PaperLib.Optimization.BigM.ForbiddenZone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/ForbiddenZone.lean) · 46 public theorems · 4 definitions · 523 lines

Reusable optimization infrastructure for disjunctive two-zone operating-band constraints `x ∈ [a₀, b₀] ∪ [a₁, b₁]` separated by an open forbidden zone `(b₀, a₁)` in mixed-integer linear programming (MILP) over `ℝ`, covering non-convexity and convex hulls, exact binary linearizations `a₀ * (1 - κ) + a₁ * κ ≤ x ≤ b₀ * (1 - κ) + b₁ * κ` with `κ ∈ {0, 1}`, zero-anchored specializations (`a₀ = 0`), continuous LP-relaxation hull collapse and forbidden-zone leakage on `κ ∈ [0, 1]`, and monotone trajectory invariance under shared vs. endpoint-independent selectors.

**Main declarations**

- **Two-zone sets, forbidden zones, and convex hulls**: `Optimization.twoZoneSet`, `Optimization.mem_twoZoneSet_iff`, `Optimization.forbiddenZone`, `Optimization.mem_forbiddenZone_iff`, `Optimization.disjoint_twoZoneSet_forbiddenZone`, `Optimization.notMem_forbiddenZone_of_mem_twoZoneSet`, `Optimization.midpoint_mem_forbiddenZone`, `Optimization.not_convex_twoZoneSet`, `Optimization.twoZoneSet_subset_Icc`, `Optimization.convexHull_twoZoneSet`.
- **Binary two-zone and zero-anchored linearizations**: `Optimization.IsTwoZoneLinearized`, `Optimization.isTwoZoneLinearized_iff`, `Optimization.isTwoZoneLinearized_zero_iff`, `Optimization.isTwoZoneLinearized_one_iff`, `Optimization.IsZeroAnchoredTwoZone`, `Optimization.isZeroAnchoredTwoZone_iff`, `Optimization.isZeroAnchoredTwoZone_iff_isTwoZoneLinearized`, `Optimization.IsTwoZoneLinearized.mem_twoZoneSet`, `Optimization.IsTwoZoneLinearized.notMem_forbiddenZone`, `Optimization.exists_isBinary_isTwoZoneLinearized_iff`, `Optimization.exists_isBinary_isZeroAnchoredTwoZone_iff`, `Optimization.isTwoZoneLinearized_unique_of_lt`, `Optimization.existsUnique_isBinary_isTwoZoneLinearized`.
- **Continuous LP relaxation hull and forbidden-zone leakage**: `Optimization.exists_Icc_isTwoZoneLinearized_iff`, `Optimization.setOf_exists_Icc_isTwoZoneLinearized_eq_convexHull`, `Optimization.exists_lp_relaxation_in_forbiddenZone`.
- **Monotone trajectory invariance and regime crossing**: `Optimization.IsTwoZoneLinearized.of_mem_Icc_same_regime`, `Optimization.mem_twoZoneSet_of_Icc_same_regime`, `Optimization.notMem_forbiddenZone_of_Icc_same_regime`, `Optimization.sub_le_max_width_of_same_regime`, `Optimization.not_exists_same_regime_of_drop_gt`, `Optimization.exists_Icc_mem_forbiddenZone_of_regime_cross`.
- **Concrete numerical witnesses**: `Optimization.twoZone_symmetric_witnesses` on `[0, 1 / 4] ∪ [3 / 4, 1]` and `Optimization.twoZone_asymmetric_trajectory_witnesses` on `[0, 1 / 4] ∪ [3 / 4, 197 / 200]`.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Grossmann 2002](https://doi.org/10.1023/a:1021039126272), *Review of Nonlinear Mixed-Integer and Disjunctive Programming Techniques*; [Balas 1979](https://doi.org/10.1016/s0167-5060(08)70342-x), *Disjunctive Programming*; [Balas 1985](https://doi.org/10.1137/0606047), *Disjunctive Programming and a Hierarchy of Relaxations for Discrete Optimization Problems*; [Balas 1998](https://doi.org/10.1016/s0166-218x(98)00136-x), *Disjunctive programming: Properties of the convex hull of feasible points*


### Big-$M$ Gated Affine Equalities and Monotone Binary Symmetry Chains

`PaperLib.Optimization.BigM.IndicatorEq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/IndicatorEq.lean) · 76 public theorems · 9 definitions · 832 lines

Reusable disjunctive and mixed-integer linear programming infrastructure over `ℝ` for:

1. Big-$M$ gated nonnegative affine equalities (`IsGatedAffineBigM`), encoding `y = fval` in the active state `z = 1` and `y = 0` in the inactive state `z = 0`, together with the sharp inactive-intercept condition `|fval| ≤ M` and explicit active-valid / inactive-infeasible separation when `|c| > M`;
2. Two-sided Big-$M$ residual relaxations (`IsTwoSidedBigM`) of indicator equalities `z = 1 → res = 0`;
3. Non-decreasing (`IsNonDecrBinaryChain`) and non-increasing (`IsNonIncrBinaryChain`) monotone binary symmetry-breaking chains on `Fin m → ℝ`, adjacent-difference linearizations, finite enumerations, exact reduction from `2 ^ m` binary assignments to `m + 1` canonical chains, priority-direction separation on `Fin 2 → ℝ`, and global-optimality preservation under `Equiv.Perm (Fin m)` symmetry invariance.

**Main declarations**

- **Big-$M$ gated nonnegative affine equality**: `Optimization.IsGatedAffineBigM`, `Optimization.isGatedAffineBigM_one_iff`, `Optimization.isGatedAffineBigM_zero_iff`, `Optimization.isGatedAffineBigM_zero_iff_abs`, `Optimization.IsGatedAffineBigM.eq_zero_of_zero`, `Optimization.IsGatedAffineBigM.eq_of_one`, `Optimization.not_isGatedAffineBigM_zero_of_lt_abs`, `Optimization.isGatedAffineBigM_on_valid_off_infeasible`, `Optimization.exists_on_valid_off_infeasible_isGatedAffineBigM`, `Optimization.isGatedAffineBigM_iff_ite`, `Optimization.existsUnique_isGatedAffineBigM`.
- **Two-sided Big-$M$ residual relaxation**: `Optimization.IsTwoSidedBigM`, `Optimization.isTwoSidedBigM_one_iff`, `Optimization.isTwoSidedBigM_zero_iff`, `Optimization.isTwoSidedBigM_zero_iff_abs`, `Optimization.IsTwoSidedBigM.eq_zero_of_one`, `Optimization.IsTwoSidedBigM.abs_le_of_zero`, `Optimization.not_isTwoSidedBigM_zero_of_lt_abs`, `Optimization.isTwoSidedBigM_iff_eq_zero_of_one`, `Optimization.isGatedAffineBigM_iff_isTwoSidedBigM`.
- **Monotone binary symmetry-breaking chains & exact cardinality**: `Optimization.IsNonDecrBinaryChain`, `Optimization.isNonDecrBinaryChain_iff_succ`, `Optimization.IsNonIncrBinaryChain`, `Optimization.isNonIncrBinaryChain_iff_succ`, `Optimization.isNonIncrBinaryChain_iff_isSymmetryBroken`, `Optimization.binaryVecFinset`, `Optimization.mem_binaryVecFinset_iff`, `Optimization.card_binaryVecFinset`, `Optimization.nonDecrBinaryChainVec`, `Optimization.nonIncrBinaryChainVec`, `Optimization.sum_nonDecrBinaryChainVec`, `Optimization.sum_nonIncrBinaryChainVec`, `Optimization.nonDecrBinaryChainVec_injective`, `Optimization.nonIncrBinaryChainVec_injective`, `Optimization.isNonDecrBinaryChain_iff_exists_eq`, `Optimization.isNonIncrBinaryChain_iff_exists_eq`, `Optimization.nonDecrBinaryFinset`, `Optimization.nonIncrBinaryFinset`, `Optimization.mem_nonDecrBinaryFinset_iff`, `Optimization.card_nonDecrBinaryFinset`, `Optimization.mem_nonIncrBinaryFinset_iff`, `Optimization.card_nonIncrBinaryFinset`, `Optimization.card_nonDecrBinaryFinset_lt_binaryVecFinset`, `Optimization.card_nonIncrBinaryFinset_lt_binaryVecFinset`, `Optimization.nonIncr_vs_nonDecr_fin2_separation`, `Optimization.exists_perm_isNonIncrBinaryChain`, `Optimization.exists_perm_isNonDecrBinaryChain`, `Optimization.isMinOn_isNonIncrBinaryChain_comp_of_permInvariant`, `Optimization.isMinOn_isNonDecrBinaryChain_comp_of_permInvariant`, `Optimization.isMinOn_isNonIncrBinaryChain_of_permInvariant`, `Optimization.isMinOn_isNonDecrBinaryChain_of_permInvariant`.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Balas 1979](https://doi.org/10.1016/s0167-5060(08)70342-x), *Disjunctive Programming*


### Big-$M$ Linearizations of Half-Open Interval Indicators

`PaperLib.Optimization.BigM.IntervalIndicator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/IntervalIndicator.lean) · 93 public theorems · 8 definitions · 764 lines

Optimization infrastructure for modeling half-open interval membership `t ∈ [a, b)` in mixed-integer linear programs (MILPs) via $\varepsilon$-separated Big-$M$ inequalities and two-inequality Fortet conjunction linearizations over `ℝ`.

**Main declarations**

- **Binary scalars and Fortet conjunction**: `Optimization.IsBinary`, `Optimization.IsConjLinearized`, `Optimization.isConjLinearized_iff_eq_mul`, `Optimization.isConjLinearized_iff_eq_one`, `Optimization.isConjLinearized_iff_eq_zero`, `Optimization.isConjLinearized_unique`.
- **Lower and upper Big-$M$ systems**: `Optimization.SatisfiesLowerBigM`, `Optimization.SatisfiesUpperBigM`, `Optimization.satisfiesUpperBigM_iff_satisfiesLowerBigM_one_sub`, `Optimization.satisfiesLowerBigM_iff_eq_one_iff`, `Optimization.not_satisfiesLowerBigM_of_strip`, `Optimization.satisfiesLowerBigM_zero_eps_ambiguous`, `Optimization.satisfiesUpperBigM_iff_eq_one_iff`, `Optimization.not_satisfiesUpperBigM_of_strip`, `Optimization.satisfiesUpperBigM_zero_eps_ambiguous`.
- **Half-open interval indicator and combined Big-$M$ exactness**: `Optimization.intervalIndicator`, `Optimization.intervalIndicator_eq_setIndicator`, `Optimization.intervalIndicator_add_partition`, `Optimization.SatisfiesIntervalBigM`, `Optimization.SatisfiesIntervalBigM.eq_intervalIndicator`, `Optimization.satisfiesIntervalBigM_iff_eq_indicators`, `Optimization.existsUnique_satisfiesIntervalBigM`, `Optimization.boxBounds_sufficient`, `Optimization.upper_boxBound_le_lower_boxBound`.
- **Interval overlap and inevitable containment**: `Optimization.MayOverlap`, `Optimization.MustContain`, `Optimization.intervalIndicator_eq_zero_of_not_mayOverlap`, `Optimization.mayOverlap_and_lt_iff_exists_intervalIndicator_eq_one`, `Optimization.intervalIndicator_eq_one_of_mustContain`, `Optimization.mustContain_iff_forall_intervalIndicator_eq_one`, `Optimization.MustContain.mayOverlap`.
- **Non-vacuity and sharpness witnesses**: exact Big-$M$ satisfaction across all four regimes, fractional Fortet relaxation gap, lower/upper strip infeasibility, `ε = 0` dual-solution ambiguity at both endpoints, and positive/negative `MayOverlap` and `MustContain` witnesses.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Balas 1979](https://doi.org/10.1016/s0167-5060(08)70342-x), *Disjunctive Programming*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*


### Big-$M$ Linearizations of Interval Partition Overlap Fractions

`PaperLib.Optimization.BigM.IntervalOverlap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/IntervalOverlap.lean) · 47 public theorems · 3 definitions · 620 lines

Exact interval overlap lengths, overlap fractions across a monotone partition `B : Fin (F + 1) → ℝ`, and Big-$M$ mixed-integer linear programming (MILP) formulations over `ℝ`.

**Main declarations**

- **Exact interval overlap length and fraction**: `Optimization.exactOverlapLen`, `Optimization.exactOverlapFraction`, `Optimization.exactOverlapLen_nonneg`, `Optimization.exactOverlapLen_comm`, `Optimization.exactOverlapLen_le_sub`, `Optimization.exactOverlapLen_eq_zero_of_le_left`, `Optimization.exactOverlapLen_eq_zero_of_le_right`, `Optimization.exactOverlapLen_eq_sub_of_subset`, `Optimization.exactOverlapLen_eq_sub_max_min`, `Optimization.sum_exactOverlapLen_partition`, `Optimization.exactOverlapFraction_nonneg`, `Optimization.exactOverlapFraction_le_one`, `Optimization.sum_exactOverlapFraction_partition`.
- **Big-$M$ MILP interval-partition overlap linearization**: `Optimization.SatisfiesIntervalOverlapBigM`, `Optimization.SatisfiesIntervalOverlapBigM.mono_bigM`, `Optimization.SatisfiesIntervalOverlapBigM.mul_le_exactOverlapLen`, `Optimization.SatisfiesIntervalOverlapBigM.le_exactOverlapFraction`, `Optimization.eq_exactOverlapFraction_of_core`, `Optimization.SatisfiesIntervalOverlapBigM.eq_exactOverlapFraction`, `Optimization.SatisfiesIntervalOverlapBigM.phi_eq_one_of_overlap_pos`, `Optimization.SatisfiesIntervalOverlapBigM.phi_eq_zero_of_disjoint`, `Optimization.satisfiesIntervalOverlapBigM_canonical`, `Optimization.exists_satisfiesIntervalOverlapBigM`.
- **Non-vacuity and sharpness witnesses**: nontrivial `Fin 2` and `Fin 3` feasibility witnesses, boundary non-uniqueness of the binary activation vector `φ`, and sharpness counterexamples for dropping `ρ f ≤ φ f`, binary integrality `IsBinary (φ f)` (LP relaxation gap), the frame upper bound, the unit-sum conservation constraint, the Big-$M$ upper bound `B (Fin.last F) ≤ M`, and the nonnegativity lower bound `0 ≤ B 0`.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*


### Multi-Choice Big-$M$ Merging and Relaxation Tightening

`PaperLib.Optimization.BigM.MultiChoiceMerge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/MultiChoiceMerge.lean) · 21 public theorems · 4 definitions · 484 lines

Reusable optimization infrastructure for merging families of disjoint Big-$M$ inequalities over simplex/SOS1 selectors `y : ι → ℝ` (`0 ≤ y i`, `∑ i, y i = 1`) into a single multi-choice Big-$M$ inequality over a selected subset `K : Finset ι`.

**Main declarations**

- **Upper Big-$M$ systems**: `Optimization.SatisfiesMultiChoiceBigM`, `Optimization.satisfiesMultiChoiceBigM_def`, `Optimization.satisfiesMultiChoiceBigM_iff`, `Optimization.SatisfiesDisjointBigM`, `Optimization.satisfiesDisjointBigM_def`, `Optimization.satisfiesDisjointBigM_iff`, `Optimization.satisfiesMultiChoiceBigM_imp_disjoint_of_nonneg`, `Optimization.satisfiesMultiChoiceBigM_iff_disjoint_of_isSos1`, `Optimization.exists_satisfiesDisjointBigM_not_multiChoiceBigM`, `Optimization.multiChoiceBigM_binary_set_eq`, `Optimization.multiChoiceBigM_relax_set_ssubset`.
- **Lower Big-$M$ systems**: `Optimization.SatisfiesMultiChoiceLowerBigM`, `Optimization.satisfiesMultiChoiceLowerBigM_def`, `Optimization.satisfiesMultiChoiceLowerBigM_iff`, `Optimization.SatisfiesDisjointLowerBigM`, `Optimization.satisfiesDisjointLowerBigM_def`, `Optimization.satisfiesDisjointLowerBigM_iff`, `Optimization.satisfiesMultiChoiceLowerBigM_imp_disjoint_of_nonneg`, `Optimization.satisfiesMultiChoiceLowerBigM_iff_disjoint_of_isSos1`, `Optimization.exists_satisfiesDisjointLowerBigM_not_multiChoiceLowerBigM`, `Optimization.multiChoiceLowerBigM_binary_set_eq`, `Optimization.multiChoiceLowerBigM_relax_set_ssubset`.
- **Witnesses**: `Optimization.multiChoiceBigM_fin3_witness`, `Optimization.multiChoiceBigM_singleton_eq_witness`, `Optimization.multiChoiceBigM_small_M_sharpness_witness`.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Grossmann 2002](https://doi.org/10.1023/a:1021039126272), *Review of Nonlinear Mixed-Integer and Disjunctive Programming Techniques*; [Balas 1985](https://doi.org/10.1137/0606047), *Disjunctive Programming and a Hierarchy of Relaxations for Discrete Optimization Problems*


### Binary Multiple-Choice Disaggregation, Perspective Homogenization, and Secant Interpolation

`PaperLib.Optimization.BigM.MultipleChoice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/MultipleChoice.lean) · 38 public theorems · 12 definitions · 722 lines

Flags: 2 formalization caveats

Reusable mixed-integer linear programming (MILP) infrastructure for Balas–Jeroslow–Lowe– Vielma binary multiple-choice (disaggregated) representations over `ℝ`:

1. **Binary selector sum lemmas**: zero-sum vanishing (`eq_zero_of_isBinaryVec_sum_eq_zero`) and unique active coordinate selection (`existsUnique_eq_one_of_isBinaryVec_sum_eq_one`, `eq_zero_of_isBinaryVec_sum_eq_one_of_ne`) for `Optimization.IsBinaryVec`.
2. **Gated multiple-choice disaggregation and perspective homogenization**: `Optimization.IsMultipleChoiceBox`, `Optimization.IsHomogenizedPolytope`, and `Optimization.disaggAffineEval`; exact inactive collapse at `u = 0` for arbitrary variable bounds and arbitrary polyhedral offsets (`IsMultipleChoiceBox.eq_zero_of_gate_zero`, `isHomogenizedPolytope_zero`); unique active regime extraction at `u = 1` (`IsMultipleChoiceBox.existsUnique_active_of_gate_one`, `IsMultipleChoiceBox.disaggAffineEval_eq_of_active`, `IsHomogenizedPolytope.active_le_of_eq_one`); constructive unit-selector completeness (`exists_isMultipleChoice_of_active`); projected disjunctive equivalence (`exists_isMultipleChoice_iff`); and sharpness of perspective homogenization showing that unhomogenized constraints `A i *ᵥ w i + c i ≤ 0` fail at `u = 0` when a single regime excludes the origin (`not_exists_inhomogeneous_of_gate_zero`) and fail across *all* `u : ℝ` when at least two regimes exist and every regime excludes the origin (`not_exists_inhomogeneous_of_all_origin_excluded`).
3. **One-dimensional secant piecewise-linear interpolation**: `Optimization.secantSlope` and `Optimization.secantIntercept`, exact endpoint and affine-combination evaluation, odd-function symmetry under negated breakpoints and origin-symmetric segments, shared-breakpoint continuity, and equivalence with one-dimensional multiple-choice disaggregation across strictly increasing breakpoints.
4. **Non-vacuity and sharpness benchmarks**: concrete four-regime planar (`ι = Fin 4`, `d = Fin 2`, `m = Fin 3`) multiple-choice benchmark witnessing inactive feasibility, active regime evaluation, and total infeasibility of unhomogenized constraints, alongside symmetric secant witnesses.

**Main declarations**

- **Binary selector sums**: `Optimization.eq_zero_of_isBinaryVec_sum_eq_zero`, `Optimization.eq_zero_of_isBinaryVec_sum_eq_one_of_ne`, `Optimization.existsUnique_eq_one_of_isBinaryVec_sum_eq_one`.
- **Gated multiple-choice disaggregation & perspective homogenization**: `Optimization.IsMultipleChoiceBox`, `Optimization.isMultipleChoiceBox_def`, `Optimization.isMultipleChoiceBox_iff`, `Optimization.isMultipleChoiceBox_zero`, `Optimization.isMultipleChoiceBox_zero_iff`, `Optimization.IsHomogenizedPolytope`, `Optimization.isHomogenizedPolytope_def`, `Optimization.isHomogenizedPolytope_iff`, `Optimization.isHomogenizedPolytope_zero`, `Optimization.disaggAffineEval`, `Optimization.disaggAffineEval_def`, `Optimization.disaggAffineEval_zero`, `Optimization.IsMultipleChoiceBox.eq_zero_triple_of_gate_zero`, `Optimization.IsMultipleChoiceBox.eq_zero_of_gate_zero`, `Optimization.IsMultipleChoiceBox.active_of_eq_one`, `Optimization.IsMultipleChoiceBox.existsUnique_active_of_gate_one`, `Optimization.IsMultipleChoiceBox.disaggAffineEval_eq_of_active`, `Optimization.IsHomogenizedPolytope.active_le_of_eq_one`, `Optimization.exists_isMultipleChoice_of_active`, `Optimization.exists_isMultipleChoice_iff`, `Optimization.not_exists_inhomogeneous_of_gate_zero`, `Optimization.not_exists_inhomogeneous_of_all_origin_excluded`.
- **1D secant interpolation & PWL disaggregation**: `Optimization.secantSlope`, `Optimization.secantSlope_def`, `Optimization.secantSlope_apply`, `Optimization.secantIntercept`, `Optimization.secantIntercept_def`, `Optimization.secantIntercept_apply`, `Optimization.secant_eval_left`, `Optimization.secant_eval_right`, `Optimization.secant_eval_affine`, `Optimization.secant_eval_shared_breakpoint`, `Optimization.secantSlope_neg_endpoints`, `Optimization.secantIntercept_neg_endpoints`, `Optimization.secantSlope_symm_origin`, `Optimization.secantIntercept_symm_origin`, `Optimization.exists_isMultipleChoiceBox_secant_iff`, `Optimization.secant_unique_of_strictMono_breakpoints`.
- **Non-vacuity & sharpness benchmarks**: `Optimization.multipleChoice_quadrant_benchmark`, `Optimization.secant_symm_pwl_benchmark`.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Grossmann 2002](https://doi.org/10.1023/a:1021039126272), *Review of Nonlinear Mixed-Integer and Disjunctive Programming Techniques*; [Balas 1979](https://doi.org/10.1016/s0167-5060(08)70342-x), *Disjunctive Programming*; [Jeroslow & Lowe 1984](https://doi.org/10.1007/bfb0121015), *Modelling with integer variables*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*


### Big-$M$ Linearization of the Positive Part

`PaperLib.Optimization.BigM.PositivePart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/PositivePart.lean) · 33 public theorems · 1 definitions · 344 lines

Reusable mixed-integer linear programming infrastructure for modeling the piecewise-linear positive part `y = max x 0` in mixed-integer linear programs (MILPs) over `ℝ` via a binary sign indicator `δ ∈ {0, 1}` and a five-inequality Big-$M$ system.

**Main declarations**

- **Five-inequality Big-$M$ positive-part system**: `Optimization.SatisfiesPosPartBigM`, `Optimization.satisfiesPosPartBigM_def`, `Optimization.satisfiesPosPartBigM_iff`, `Optimization.SatisfiesPosPartBigM.isBinary`, `Optimization.SatisfiesPosPartBigM.nonneg`, `Optimization.SatisfiesPosPartBigM.le_add`, `Optimization.SatisfiesPosPartBigM.sub_le`, `Optimization.SatisfiesPosPartBigM.neg_mul_le`, `Optimization.SatisfiesPosPartBigM.le_mul`, `Optimization.SatisfiesPosPartBigM.y_le_mul`.
- **Unconditional soundness and structural bounds**: `Optimization.SatisfiesPosPartBigM.eq_max_zero`, `Optimization.SatisfiesPosPartBigM.eq_zero_of_delta_eq_zero`, `Optimization.SatisfiesPosPartBigM.eq_self_of_delta_eq_one`, `Optimization.SatisfiesPosPartBigM.nonpos_of_delta_eq_zero`, `Optimization.SatisfiesPosPartBigM.nonneg_of_delta_eq_one`, `Optimization.SatisfiesPosPartBigM.delta_eq_one_of_pos`, `Optimization.SatisfiesPosPartBigM.delta_eq_zero_of_neg`, `Optimization.SatisfiesPosPartBigM.abs_le_bigM`, `Optimization.SatisfiesPosPartBigM.bigM_nonneg`, `Optimization.SatisfiesPosPartBigM.mono_bigM`.
- **Canonical completeness and equivalence**: `Optimization.satisfiesPosPartBigM_canonical`, `Optimization.exists_satisfiesPosPartBigM_iff`, `Optimization.satisfiesPosPartBigM_zero_ambiguous`, `Optimization.existsUnique_delta_of_ne_zero`.
- **Realized-supply and lost-demand identities**: `Optimization.SatisfiesPosPartBigM.sub_eq_min`, `Optimization.SatisfiesPosPartBigM.lost_demand_eq_max_zero`, `Optimization.SatisfiesPosPartBigM.sub_nonneg_of_nonneg`.
- **LP relaxation gap, infeasibility, and sharpness witnesses**: `Optimization.exists_lpRelaxation_gap_posPart`, `Optimization.not_exists_satisfiesPosPartBigM_of_bigM_lt_abs`, `Optimization.exists_not_eq_max_zero_without_y_le_mul`, `Optimization.exists_not_eq_max_zero_without_le_mul`, `Optimization.satisfiesPosPartBigM_witnesses`.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Balas 1979](https://doi.org/10.1016/s0167-5060(08)70342-x), *Disjunctive Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Fortet, McCormick, and Multilinear Binary-Product Linearizations

`PaperLib.Optimization.BigM.ProductLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/ProductLinearization.lean) · 43 public theorems · 4 definitions · 559 lines

Reusable optimization infrastructure for mixed-integer linear programming (MILP) product linearizations over `ℝ`:

- **Fortet linearization of two binary variables**: `Optimization.IsFortetLinearized`, exactness on `{0, 1}` (`Optimization.isFortetLinearized_iff_eq_mul`), uniqueness (`Optimization.existsUnique_isFortetLinearized`), implication to `Optimization.IsConjLinearized`, and a fractional LP-relaxation gap witness (`Optimization.exists_isFortetLinearized_fractional`).
- **McCormick linearization of a binary and a bounded continuous variable**: `Optimization.IsMcCormickLinearized`, exactness (`Optimization.isMcCormickLinearized_iff_eq_mul`), uniqueness (`Optimization.existsUnique_isMcCormickLinearized`), bound monotonicity, and sharpness witnesses (`Optimization.exists_isMcCormickLinearized_fractional`, `Optimization.not_isMcCormickLinearized_of_gt_upper`).
- **Generalized Fortet / Adams–Sherali–Forrester multilinear binary products**: `Optimization.IsMultiBinaryLinearized`, redundancy of `z ≤ 1` for nonempty `s` (`Optimization.isMultiBinaryLinearized_of_nonempty`), exactness for arbitrary `s : Finset ι` including `s = ∅` (`Optimization.isMultiBinaryLinearized_iff_eq_prod`), uniqueness, and pair specialization (`Optimization.isMultiBinaryLinearized_pair_iff`).
- **Generalized McCormick / Adams–Forrester mixed continuous-binary products**: `Optimization.IsMultiMixedLinearized`, exactness for arbitrary `s : Finset ι` including `s = ∅` (`Optimization.isMultiMixedLinearized_iff_eq_mul_prod`), uniqueness, singleton reduction to McCormick (`Optimization.isMultiMixedLinearized_singleton_iff`), and a fractional gap witness (`Optimization.exists_isMultiMixedLinearized_fractional`).
- **Binary multilinear collapse and polynomial expansion**: `Optimization.prod_binary_eq_prod_image`, `Optimization.pow_sum_mul_binary`, and `Optimization.sum_mul_pow_sum_mul_binary`, reducing arbitrary powers and linear-form products of binary variables to linear combinations of squarefree binary monomials.

**Public declarations** (extracted from source; the module docstring lists none)

`IsFortetLinearized`, `isFortetLinearized_comm`, `IsFortetLinearized.nonneg`, `IsFortetLinearized.le_left`, `IsFortetLinearized.le_right`, `IsFortetLinearized.le_one_of_le_one`, `IsFortetLinearized.mem_Icc_of_le_one`, `IsFortetLinearized.isConjLinearized`, `isFortetLinearized_iff_eq_mul`, `IsFortetLinearized.isBinary_of_isBinary`, `existsUnique_isFortetLinearized`, `isFortetLinearized_mul`, `exists_isFortetLinearized_fractional`, `IsMcCormickLinearized`, `isMcCormickLinearized_iff_eq_mul`, `existsUnique_isMcCormickLinearized`, `isMcCormickLinearized_mul`, `IsMcCormickLinearized.nonneg_of_zero`, `IsMcCormickLinearized.le_upper_of_zero`, `IsMcCormickLinearized.mono_bounds`, `exists_isMcCormickLinearized_fractional`, `not_isMcCormickLinearized_of_gt_upper`, `IsMultiBinaryLinearized`, `isMultiBinaryLinearized_of_nonempty`, `isMultiBinaryLinearized_iff_eq_prod`, `existsUnique_isMultiBinaryLinearized`, `isMultiBinaryLinearized_prod`, `isMultiBinaryLinearized_pair_iff`, `IsMultiMixedLinearized`, `IsMultiMixedLinearized.le_upper`, `isMultiMixedLinearized_iff_eq_mul_prod`, `existsUnique_isMultiMixedLinearized`, `isMultiMixedLinearized_mul_prod`, `isMultiMixedLinearized_singleton_iff`, `exists_isMultiMixedLinearized_fractional`, `prod_binary_eq_prod_image`, `pow_sum_mul_binary`, `sum_mul_pow_sum_mul_binary`, `product_linearization_witnesses`

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*; [Adams & Sherali 1986](https://doi.org/10.1287/mnsc.32.10.1274), *A Tight Linearization and an Algorithm for Zero-One Quadratic Programming Problems*; [Glover 1975](https://doi.org/10.1287/mnsc.22.4.455), *Improved Linear Integer Programming Formulations of Nonlinear Integer Problems*


### Special Ordered Sets of Type 2 (SOS2) and Piecewise Surrogate Interpolation

`PaperLib.Optimization.BigM.SOS2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/SOS2.lean) · 77 public theorems · 6 definitions · 911 lines

Reusable optimization infrastructure for Beale–Tomlin Special Ordered Sets of Type 2 (SOS2) over `D = m + 2 ≥ 2` ordered anchors `Fin (m + 2)` and `D - 1 = m + 1` consecutive segments `Fin (m + 1)`, establishing mixed-integer polyhedral equivalence with adjacent-support simplex weights, affine segment parameterization, topological compactness, vector-space anchor interpolation, continuous surrogate maximization, and concrete three-anchor sharpness witnesses.

**Main declarations**

- **Beale–Tomlin mixed-integer SOS2 formulation**: `Optimization.IsSOS2Pair`, `Optimization.isSOS2Pair_iff`, `Optimization.IsSOS2Pair.lam_nonneg`, `Optimization.IsSOS2Pair.z_isBinary`, `Optimization.IsSOS2Pair.sum_lam_eq_one`, `Optimization.IsSOS2Pair.sum_z_eq_one`, `Optimization.IsSOS2Pair.lam_le_one`, `Optimization.IsSOS2Pair.mem_Icc_lam`, `Optimization.existsUnique_z_eq_one_of_isSOS2Pair`, `Optimization.IsSOS2Pair.z_eq_single_of_z_eq_one`, `Optimization.IsSOS2Pair.lam_eq_zero_of_ne`, `Optimization.IsSOS2Pair.lam_castSucc_add_succ_eq_one`, `Optimization.IsSOS2Pair.existsUnique_active_segment`.
- **Adjacent-support simplex weights and segment parameterization**: `Optimization.IsSOS2Weights`, `Optimization.isSOS2Weights_iff`, `Optimization.IsSOS2Pair.isSOS2Weights`, `Optimization.isSOS2Pair_single_of_support`, `Optimization.exists_isSOS2Pair_iff_isSOS2Weights`, `Optimization.sos2SegmentWeight`, `Optimization.isSOS2Pair_sos2SegmentWeight`, `Optimization.isSOS2Pair_sos2SegmentWeight_iff`, `Optimization.isSOS2Weights_sos2SegmentWeight`, `Optimization.isSOS2Weights_sos2SegmentWeight_iff`, `Optimization.IsSOS2Pair.eq_sos2SegmentWeight_of_z_eq_one`, `Optimization.isSOS2Pair_iff_exists_sos2SegmentWeight_succ`, `Optimization.isSOS2Pair_iff_exists_sos2SegmentWeight`, `Optimization.isSOS2Weights_iff_exists_sos2SegmentWeight`, `Optimization.isSOS2Weights_single`, `Optimization.exists_isSOS2Pair_single`, `Optimization.isSOS2Pair_single_zero_iff`, `Optimization.isSOS2Pair_single_last_iff`, `Optimization.isSOS2Pair_single_interior`.
- **Compactness, anchor interpolation, and continuous surrogate maximization**: `Optimization.sos2PairSet`, `Optimization.sos2WeightSet`, `Optimization.fst_image_sos2PairSet`, `Optimization.nonempty_sos2PairSet`, `Optimization.nonempty_sos2WeightSet`, `Optimization.isCompact_sos2PairSet`, `Optimization.isCompact_sos2WeightSet`, `Optimization.isClosed_sos2PairSet`, `Optimization.isClosed_sos2WeightSet`, `Optimization.sos2Interp`, `Optimization.sos2Interp_single`, `Optimization.sos2Interp_sos2SegmentWeight`, `Optimization.map_sos2Interp`, `Optimization.sos2Interp_mem_segment_of_isSOS2Weights`, `Optimization.sos2Interp_mem_of_convex`, `Optimization.IsSOS2Pair.sos2Interp_mem_of_convex`, `Optimization.exists_isMaxOn_sos2PairSet_of_continuousOn`, `Optimization.exists_isMaxOn_sos2PairSet`, `Optimization.exists_isMaxOn_sos2WeightSet_of_continuousOn`, `Optimization.exists_anchor_isMaxOn_sos2PairSet_linear`.
- **Non-vacuity and sharpness witnesses**: `Optimization.isSOS2Weights_of_simplex_zero`, `Optimization.not_isSOS2Weights_nonadjacent_midpoint`, `Optimization.sos2_lp_relaxation_gap_witness`, `Optimization.sos2_quadratic_strict_interior_improvement_witness`.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Beale & Forrest 1976](https://doi.org/10.1007/bf01580653), *Global optimization using special ordered sets*; [Vielma, Ahmed & Nemhauser 2009](https://doi.org/10.1287/opre.1090.0721), *Mixed-Integer Models for Nonseparable Piecewise-Linear Optimization: Unifying Framework and Extensions*


### SOS1 and McCormick Linearization of Finite Minimization Problems

`PaperLib.Optimization.BigM.Sos1McCormick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BigM/Sos1McCormick.lean) · 31 public theorems · 7 definitions · 456 lines

Reusable optimization infrastructure for reformulating nested finite minimization problems $\min_{x \in \Omega} \min_{k \in \iota} f_k(x)$ via Special Ordered Set of type 1 (SOS1) binary selectors and McCormick bilinear product linearizations over a finite nonempty index type $\iota$.

**Main declarations**

- **SOS1 selectors and McCormick bilinearization**: `Optimization.IsSos1`, `Optimization.isSos1_iff`, `Optimization.IsSos1.existsUnique_eq_one`, `Optimization.IsMcCormickBound`, `Optimization.isMcCormickBound_iff`, `Optimization.IsMcCormickBound.eq_mul_of_isBinary`, `Optimization.IsMcCormickBound.sum_eq_sum_mul`.
- **Feasible sets and optimality predicates**: `Optimization.IsMinMinSolution`, `Optimization.IsSos1BilinearFeasible`, `Optimization.IsSos1BilinearSolution`, `Optimization.IsMcCormickMinFeasible`, `Optimization.IsMcCormickMinSolution`.
- **Exact reformulation theorems**: `Optimization.isMinMinSolution_iff_exists_isSos1BilinearSolution`, `Optimization.isSos1BilinearSolution_iff_exists_isMcCormickMinSolution`, `Optimization.isMinMinSolution_iff_exists_isMcCormickMinSolution`, `Optimization.isMinMinSolution_iff_exists_isMcCormickMinSolution_eq_mul`.
- **Non-vacuity and sharpness witnesses**: concrete `Fin 2` witnesses for exact reformulation equivalence, LP relaxation gap when dropping binary integrality, and failure of exactness when the upper bound `f k x ≤ u k` is violated.

**Sources**: [Vielma 2015](https://doi.org/10.1137/130915303), *Mixed Integer Linear Programming Formulation Techniques*; [Tawarmalani & Sahinidis 2002](https://doi.org/10.1007/978-1-4757-3532-1), *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming*; [Beale & Forrest 1976](https://doi.org/10.1007/bf01580653), *Global optimization using special ordered sets*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*


