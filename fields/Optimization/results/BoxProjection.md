# Box Projection

Area `PaperLib.Optimization.BoxProjection` of DeepMind's PaperLib: 14 modules, 742 public theorems, 103 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 97 | Box-Constrained Simplex Projections, Water-Filling Duality, and KKT Saddle Points |
| `BasisPursuit` | 51 | Extended-Box Weighted Basis Pursuit, Weighted Lasso, and KKT Strong Duality |
| `BudgetSimplex` | 74 | Inequality-Budget Simplex Projections and Held–Wolfe–Crowder Sorted Thresholds |
| `CappedSimplex` | 51 | Euclidean Projection onto Budget-Capped Nonnegative Orthants (Capped Simplices) |
| `ExtendedBox` | 58 | Extended-Real Hyperrectangle Projections in Euclidean Space |
| `ExtremePoints` | 44 | Extreme Points, Combinatorial Equivalence, and Symmetry of the Uniform Bounded Simplex |
| `LpBox` | 69 | Measure-Space $L^2$ Extended-Real Box Projections and Fiber Minimizers |
| `MaxSmoothing` | 60 | Smoothing Functions for $\max(t, 0)$ and Extended Box Projections |
| `MeasureL2` | 92 | Measure-Space $L^2$ Box-Simplex Projections and Water-Filling Duality |
| `Partition` | 24 | Longest-Edge Hyperbox Partition Trees and Branch-and-Bound Complexity |
| `SimplexWaterfill` | 23 | Probability Simplex Projection, Quadratic Water-Filling, and Closed-Form k-NN Weights |
| `SlackProjection` | 43 | Unconditional Functions, Slack Elimination, and Generalized Slack Projections |
| `TruncatedSimplex` | 35 | Truncated Probability Simplices, Euclidean Clipping, and Uniform Mixing |
| `Waterfilling` | 21 | Box-Constrained Weighted Logarithmic Water-Filling |

### Box-Constrained Simplex Projections, Water-Filling Duality, and KKT Saddle Points

`PaperLib.Optimization.BoxProjection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/Basic.lean) · 97 public theorems · 14 definitions · 1,018 lines

Flags: 1 formalization caveat

Euclidean projection onto box-constrained budget hyperplanes (bounded simplices) in `EuclideanSpace ℝ ι`, unifying water-filling interval clipping (`Set.projIcc`), Intermediate Value Theorem dual root resolution, `GameTheory.hilbertProjection`, Stampacchia variational inequalities, explicit KKT multipliers, `TauCeti.IsKKTPairOn` / `TauCeti.IsLagrangianSaddleOn`, the Cauchy–Schwarz `1`-Lipschitz non-expansiveness chain, and nonzero `Fin 3` witnesses.

**Main declarations**

- `BoxProjection.IsBoxSimplexFeasible`, `BoxProjection.boxSimplexSet`, `BoxProjection.IsUniformBoxSimplexFeasible`, `BoxProjection.uniformBoxSimplexSet`, `BoxProjection.boxSimplexWitness`, `BoxProjection.exists_isBoxSimplexFeasible_iff`, `BoxProjection.convex_boxSimplexSet`, `BoxProjection.isCompact_boxSimplexSet`: box-simplex feasible sets, guarded interpolation witness, and geometric permanence.
- `BoxProjection.waterFillVec`, `BoxProjection.waterFillVec_apply_eq_projIcc`, `BoxProjection.waterFillSum`, `BoxProjection.exists_waterFillSum_eq`, `BoxProjection.waterFillDualRoot`, `BoxProjection.boxSimplexProj`: water-filling map, IVT dual root, and box-simplex projection.
- `BoxProjection.inner_waterFillVec_le_zero`, `BoxProjection.boxSimplexProj_eq_hilbertProjection`, `BoxProjection.IsBoxSimplexKKT`, `BoxProjection.budgetHyperplane`, `BoxProjection.boxIneqConstraint`, `BoxProjection.isKKTPairOn_of_isBoxSimplexKKT`, `BoxProjection.isLagrangianSaddleOn_of_isBoxSimplexKKT`: Hilbert projection, KKT, and `TauCeti` saddle equivalence.
- `BoxProjection.norm_boxSimplexProj_sub_sq_le_inner`, `BoxProjection.inner_boxSimplexProj_sub_le_norm_mul_norm`, `BoxProjection.norm_boxSimplexProj_sub_sq_le`, `BoxProjection.lipschitzWith_one_boxSimplexProj`, `BoxProjection.boxSimplexProj_add`, `BoxProjection.boxSimplexProj_smul`: Cauchy–Schwarz non-expansiveness chain and affine equivariance.
- `BoxProjection.exists_isBoxSimplexFeasible_fin3`, `BoxProjection.boxSimplexProj_fin3_witness`, `BoxProjection.exists_isBoxSimplexKKT_fin3`: strictly nonzero `Fin 3` witnesses.

**Sources**: [Held, Wolfe & Crowder 1974](https://doi.org/10.1007/bf01580223), *Validation of subgradient optimization*; [Condat 2016](https://doi.org/10.1007/s10107-015-0946-6), *Fast projection onto the simplex and the l1 ball*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Extended-Box Weighted Basis Pursuit, Weighted Lasso, and KKT Strong Duality

`PaperLib.Optimization.BoxProjection.BasisPursuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/BasisPursuit.lean) · 51 public theorems · 14 definitions · 692 lines

Variational attainment, consistency comparison bounds, and unconditional Karush–Kuhn–Tucker strong-duality theory for diagonal-weighted $\ell^1$ minimization (basis pursuit) and quadratically penalized weighted $\ell^1$ recovery (weighted Lasso) over `BoxProjection.extendedBox 0 (fun _ ↦ s)` in `EuclideanSpace ℝ n`.

**Main declarations**

- `BoxProjection.isCompact_extendedBox_coe`, `BoxProjection.extendedBox_mono_right`, `BoxProjection.mem_extendedBox_zero_const_iff`, `BoxProjection.extendedBox_zero_top`, `BoxProjection.mem_extendedBox_zero_coe_iff`, `BoxProjection.mem_extendedBox_zero_const_of_nonneg_of_norm_le`: compactness of finite hyperrectangles and upper-box characterizations on `BoxProjection.extendedBox`.
- `Optimization.IsBoxBasisPursuitFeasible`, `Optimization.IsBoxBasisPursuitSol`, `Optimization.IsBoxBasisPursuitSol.eq_sInf`, `Optimization.exists_isBoxBasisPursuitSol_of_feasible`: extended-box weighted basis pursuit and unconditional attainment across all `s : EReal`.
- `Optimization.boxWeightedLassoObj`, `Optimization.convexOn_boxWeightedLassoObj`, `Optimization.continuous_boxWeightedLassoObj`, `Optimization.IsBoxWeightedLassoMin`, `Optimization.IsBoxWeightedLassoMin.diagWeightedL1_le_of_eq`, `Optimization.IsBoxWeightedLassoMin.norm_sub_sq_le_of_eq`, `Optimization.exists_isBoxWeightedLassoMin`: extended-box weighted Lasso objective, consistency comparison bounds, and coercive attainment for `w > 0`, `α > 0`, and `s ≥ 0`.
- `Optimization.IsNonnegBasisPursuitKKT`, `Optimization.isBoxBasisPursuitSol_top_iff_exists_kkt`: nonnegative basis pursuit Karush–Kuhn–Tucker system and unconditional strong-duality equivalence.
- `Optimization.exists_isNonnegBasisPursuitKKT_fin3`, `Optimization.exists_isBoxBasisPursuitSol_one_and_top_fin3`, `Optimization.exists_feasible_not_isBoxBasisPursuitSol_fin3`, `Optimization.exists_feasible_not_isNonnegBasisPursuitKKT_fin3`, `Optimization.exists_isBoxWeightedLassoMin_and_not_zero_fin2`: nondegenerate separation witnesses in `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)`.

**Sources**: [Chen, Donoho & Saunders 1998](https://doi.org/10.1137/s1064827596304010), *Atomic Decomposition by Basis Pursuit*; [Chen, Donoho & Saunders 2001](https://doi.org/10.1137/s003614450037906x), *Atomic Decomposition by Basis Pursuit*; [Tibshirani 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x), *Regression Shrinkage and Selection Via the Lasso*; [Candès, Wakin & Boyd 2008](https://doi.org/10.1007/s00041-008-9045-x), *Enhancing Sparsity by Reweighted l1 Minimization*; [van den Berg & Friedlander 2008](https://doi.org/10.1137/080714488), *Probing the Pareto Frontier for Basis Pursuit Solutions*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Inequality-Budget Simplex Projections and Held–Wolfe–Crowder Sorted Thresholds

`PaperLib.Optimization.BoxProjection.BudgetSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/BudgetSimplex.lean) · 74 public theorems · 9 definitions · 855 lines

Flags: 1 formalization caveat

Euclidean metric projection onto the inequality-budget simplex `budgetSimplexSet c = {f : EuclideanSpace ℝ ι | (∀ i, 0 ≤ f i) ∧ ∑ i, f i ≤ c}` via one-sided water-filling `(f - μ • 1)₊`, canonical least-multiplier duality (`isLeast_budgetSimplexDualMult`) covering both strictly positive budgets and the `c = 0` boundary ray, active boundary reduction to `BoxProjection.boxSimplexProj`, the exact finite-step sorted-threshold formula of Held, Wolfe, and Crowder (1974) (`hwcPrefixAvg`, `hwcThresholdSet`, `hwcThresholdMult`, `budgetSortedDualMult`), and concrete `Fin 3` witnesses across inactive, active, and zero-budget boundary regimes.

**Main declarations**

- `BoxProjection.budgetSimplexSet`, `BoxProjection.mem_budgetSimplexSet_iff`, `BoxProjection.budgetSimplexSet_nonempty_iff`, `BoxProjection.convex_budgetSimplexSet`, `BoxProjection.isClosed_budgetSimplexSet`, `BoxProjection.isBounded_budgetSimplexSet`, `BoxProjection.isCompact_budgetSimplexSet`, `BoxProjection.isComplete_budgetSimplexSet`: inequality-budget simplex geometry and boundary box-simplex inclusion.
- `BoxProjection.budgetPosSum`, `BoxProjection.budgetPosSum_antitone`, `BoxProjection.continuous_budgetPosSum`, `BoxProjection.budgetPosSum_eq_zero_of_le`, `BoxProjection.exists_budgetPosSum_eq`, `BoxProjection.budgetSimplexDualMult`, `BoxProjection.budgetSimplexDualMult_nonneg`, `BoxProjection.budgetPosSum_budgetSimplexDualMult_eq`, `BoxProjection.isLeast_budgetSimplexDualMult`: shifted positive-part sum and canonical least nonnegative dual multiplier.
- `BoxProjection.budgetSimplexProj`, `BoxProjection.budgetSimplexProj_mem`, `BoxProjection.inner_sub_budgetSimplexProj_nonpos`, `BoxProjection.budgetSimplexProj_eq_hilbertProjection`, `BoxProjection.eq_budgetSimplexProj_iff`, `BoxProjection.eq_budgetSimplexProj_of_eq_max`, `BoxProjection.budgetSimplexProj_eq_self`, `BoxProjection.budgetSimplexProj_idem`, `BoxProjection.lipschitzWith_one_budgetSimplexProj`, `BoxProjection.budgetSimplexProj_eq_boxSimplexProj`: Euclidean metric projection onto `budgetSimplexSet c`, KKT characterization, `1`-Lipschitz continuity, and box-simplex reduction.
- `BoxProjection.hwcPrefixAvg`, `BoxProjection.hwcThresholdSet`, `BoxProjection.hwcThresholdMult`, `BoxProjection.zero_mem_hwcThresholdSet`, `BoxProjection.sub_hwcThresholdMult_pos_iff`, `BoxProjection.sum_max_sub_hwcThresholdMult_eq`, `BoxProjection.hwcThresholdMult_pos`, `BoxProjection.budgetSortedTuple`, `BoxProjection.budgetSortedDualMult`, `BoxProjection.budgetSortedDualMult_eq_budgetSimplexDualMult`, `BoxProjection.budgetSimplexProj_apply_eq_sorted`: Held–Wolfe–Crowder (1974) sorted-threshold algorithm and exact coordinate projection formula.
- `BoxProjection.budgetSimplex_fin3_inside_witness`, `BoxProjection.budgetSimplex_fin3_over_witness`, `BoxProjection.budgetSimplex_fin3_zero_budget_witness`: three-regime `Fin 3` witnesses and `0 < c` boundary sharpness.

**Sources**: [Held, Wolfe & Crowder 1974](https://doi.org/10.1007/bf01580223), *Validation of subgradient optimization*; [Duchi, Shalev-Shwartz, Singer & Chandra 2008](https://doi.org/10.1145/1390156.1390191), *Efficient projections onto the l1-ball for learning in high dimensions*; [Condat 2016](https://doi.org/10.1007/s10107-015-0946-6), *Fast projection onto the simplex and the l1 ball*; [Michelot 1986](https://doi.org/10.1007/bf00938486), *A finite algorithm for finding the projection of a point onto the canonical simplex of R^n*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Euclidean Projection onto Budget-Capped Nonnegative Orthants (Capped Simplices)

`PaperLib.Optimization.BoxProjection.CappedSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/CappedSimplex.lean) · 51 public theorems · 4 definitions · 724 lines

Euclidean projection onto the budget-capped nonnegative orthant (capped simplex / simplex ball) $\Delta_{\le B}^\iota = \{x \in \mathbb{R}^\iota : (\forall i,\, 0 \le x_i) \wedge \sum_i x_i \le B\}$ in `EuclideanSpace ℝ ι`:

1. **Capped simplex geometry**: `Optimization.cappedSimplex` with nonemptiness threshold `0 ≤ B` (`Optimization.cappedSimplex_nonempty_iff`), convexity, closedness, boundedness, compactness, completeness, and hyperplane intersection with `BoxProjection.budgetHyperplane`.
2. **Closed-form water-filling projection**: `Optimization.projCappedSimplex`, clipping via `BoxProjection.waterFillVec` at dual variable `0` when the unshifted clipped sum `BoxProjection.waterFillSum` is at most `B`, and delegating to `BoxProjection.boxSimplexProj` with strictly positive dual root `BoxProjection.waterFillDualRoot` otherwise.
3. **Variational, Hilbert, and non-expansiveness theory**: feasibility (`projCappedSimplex_mem`), Stampacchia variational inequality (`isVariationalInequalitySol_projCappedSimplex`), identification with `GameTheory.hilbertProjection` (`projCappedSimplex_eq_hilbertProjection`) and `Optimization.metricProj`, fixed-point characterization (`projCappedSimplex_eq_self`), unconditional idempotence (`projCappedSimplex_idem`), quadratic strong-convexity optimality, firm non-expansiveness, and unconditional global `1`-Lipschitz continuity (`lipschitzWith_one_projCappedSimplex`).
4. **Boyle–Dykstra alternating projection convergence**: splitting `cappedSimplex ι B` into `ProperCone.nonnegOrthant ι` and `Optimization.budgetHalfspace ι B`, closed-form halfspace projection (`Optimization.metricProj_budgetHalfspace_apply`), and strong norm convergence of `PaperLib.Optimization.dykstraPoint` iterates (`Optimization.dykstra_cappedSimplex_tendsto`).
5. **Two-dimensional witnesses**: concrete `EuclideanSpace ℝ (Fin 2)` interior fixed-point (`projCappedSimplex_fin2_fixed_witness`) and trace-saturating exterior projection (`projCappedSimplex_fin2_saturated_eval`, `projCappedSimplex_fin2_saturated_witness`).

**Main declarations**

- `Optimization.cappedSimplex`, `Optimization.cappedSimplex_def`, `Optimization.mem_cappedSimplex_iff`, `Optimization.zero_mem_cappedSimplex`, `Optimization.coord_le_of_mem_cappedSimplex`, `Optimization.cappedSimplex_nonempty_iff`, `Optimization.convex_cappedSimplex`, `Optimization.isClosed_cappedSimplex`, `Optimization.isBounded_cappedSimplex`, `Optimization.isCompact_cappedSimplex`, `Optimization.isComplete_cappedSimplex`, `Optimization.cappedSimplex_inter_budgetHyperplane_eq`.
- `Optimization.projCappedSimplex`, `Optimization.projCappedSimplex_def`, `Optimization.projCappedSimplex_of_waterFillSum_le`, `Optimization.projCappedSimplex_of_lt_waterFillSum`, `Optimization.projCappedSimplex_apply_of_waterFillSum_le`, `Optimization.projCappedSimplex_apply_of_lt_waterFillSum`, `Optimization.waterFillDualRoot_pos_of_lt_waterFillSum`, `Optimization.projCappedSimplex_nonneg`, `Optimization.sum_projCappedSimplex_le`, `Optimization.projCappedSimplex_mem`, `Optimization.projCappedSimplex_le_budget`, `Optimization.inner_sub_projCappedSimplex_le_zero`, `Optimization.isVariationalInequalitySol_projCappedSimplex`, `Optimization.projCappedSimplex_eq_hilbertProjection`, `Optimization.projCappedSimplex_eq_metricProj`, `Optimization.projCappedSimplex_eq_self`, `Optimization.projCappedSimplex_eq_self_iff`, `Optimization.projCappedSimplex_idem`, `Optimization.norm_projCappedSimplex_sub_sq_add_le`, `Optimization.isMinOn_half_norm_sq_projCappedSimplex`, `Optimization.norm_projCappedSimplex_sub_le_norm`, `Optimization.eq_projCappedSimplex_of_norm_sub_le`, `Optimization.norm_projCappedSimplex_sub_sq_le_inner`, `Optimization.lipschitzWith_one_projCappedSimplex`, `Optimization.norm_projCappedSimplex_sub_le`, `Optimization.continuous_projCappedSimplex`.
- `Optimization.budgetHalfspace`, `Optimization.budgetHalfspace_def`, `Optimization.mem_budgetHalfspace_iff`, `Optimization.zero_mem_budgetHalfspace`, `Optimization.convex_budgetHalfspace`, `Optimization.isClosed_budgetHalfspace`, `Optimization.metricProj_budgetHalfspace_apply`, `Optimization.cappedSimplexPair`, `Optimization.cappedSimplexPair_def`, `Optimization.cappedSimplexPair_zero`, `Optimization.cappedSimplexPair_one`, `Optimization.iInter_cappedSimplexPair`, `Optimization.dykstra_cappedSimplex_tendsto`, `Optimization.dykstraCycleEnd_cappedSimplex_tendsto`.
- `Optimization.projCappedSimplex_fin2_fixed_witness`, `Optimization.projCappedSimplex_fin2_saturated_eval`, `Optimization.projCappedSimplex_fin2_saturated_witness`.

**Sources**: [Duchi, Shalev-Shwartz, Singer & Chandra 2008](https://doi.org/10.1145/1390156.1390191), *Efficient projections onto the l1-ball for learning in high dimensions*; [Condat 2016](https://doi.org/10.1007/s10107-015-0946-6), *Fast projection onto the simplex and the l1 ball*; [Michelot 1986](https://doi.org/10.1007/bf00938486), *A finite algorithm for finding the projection of a point onto the canonical simplex of R^n*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Extended-Real Hyperrectangle Projections in Euclidean Space

`PaperLib.Optimization.BoxProjection.ExtendedBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/ExtendedBox.lean) · 58 public theorems · 6 definitions · 781 lines

Euclidean metric projection onto extended-real coordinate hyperrectangles $\Omega = \{x \in \mathbb{R}^\iota : l_i \le x_i \le u_i\}$ with bounds $l, u : \iota \to \overline{\mathbb{R}}$ permitting finite, half-infinite, and unbounded coordinates:

1. **Extended scalar intervals and hyperrectangles**: `BoxProjection.IsExtendedBox`, `BoxProjection.IsStrictExtendedBox`, `BoxProjection.extendedScalarInterval`, and `BoxProjection.extendedBox`, with nonemptiness characterizations, convexity, closedness, and completeness in `EuclideanSpace ℝ ι`.
2. **Coordinatewise and Euclidean box projections**: `BoxProjection.extendedScalarBoxProj` and `BoxProjection.extendedEuclideanBoxProj`, exact positive-part (`max · 0`) and `Set.projIcc` identities, identification with `GameTheory.hilbertProjection` and `GameTheory.IsVariationalInequalitySol`, firm non-expansiveness, and global `1`-Lipschitz continuity.
3. **Interior smoothness and boundary nondifferentiability**: local identity and $C^\infty$ regularity on the open interior $\{x : \forall i, l_i < x_i < u_i\}$ with Fréchet derivative `ContinuousLinearMap.id`, contrasted with failure of differentiability at every active finite boundary coordinate.
4. **Mixed-bound three-dimensional witnesses**: concrete positive and negative witnesses on `EuclideanSpace ℝ (Fin 3)` combining finite, half-infinite $[0, \infty)$, and unbounded $(-\infty, \infty)$ coordinates.

**Main declarations**

- `BoxProjection.IsExtendedBox`, `BoxProjection.IsStrictExtendedBox`, `BoxProjection.IsStrictExtendedBox.isExtendedBox`, `BoxProjection.extendedScalarInterval`, `BoxProjection.extendedBox`, `BoxProjection.convex_extendedBox`, `BoxProjection.isClosed_extendedBox`, `BoxProjection.isComplete_extendedBox`, `BoxProjection.nonempty_extendedBox_iff`.
- `BoxProjection.extendedScalarBoxProj`, `BoxProjection.extendedScalarBoxProj_coe_top_eq_add_max`, `BoxProjection.extendedScalarBoxProj_bot_coe_eq_sub_max`, `BoxProjection.extendedScalarBoxProj_coe_coe_eq_add_max_sub_max`, `BoxProjection.extendedScalarBoxProj_coe_coe_eq_projIcc`, `BoxProjection.extendedEuclideanBoxProj`, `BoxProjection.extendedEuclideanBoxProj_mem`, `BoxProjection.extendedEuclideanBoxProj_eq_self`, `BoxProjection.extendedEuclideanBoxProj_idem`, `BoxProjection.extendedEuclideanBoxProj_eq_hilbertProjection`, `BoxProjection.isVariationalInequalitySol_extendedEuclideanBoxProj`, `BoxProjection.norm_extendedEuclideanBoxProj_sub_sq_le_inner`, `BoxProjection.lipschitzWith_one_extendedEuclideanBoxProj`.
- `BoxProjection.contDiffOn_extendedEuclideanBoxProj_interior`, `BoxProjection.fderiv_extendedEuclideanBoxProj_of_strict`, `BoxProjection.not_differentiableAt_max_zero_zero`, `BoxProjection.not_differentiableAt_extendedScalarBoxProj_left`, `BoxProjection.not_differentiableAt_extendedScalarBoxProj_right`, `BoxProjection.not_differentiableAt_extendedEuclideanBoxProj_of_active_bound`.
- `BoxProjection.exists_isExtendedBox_fin3`, `BoxProjection.exists_not_isExtendedBox_fin3`, `BoxProjection.exists_isStrictExtendedBox_fin3`, `BoxProjection.exists_not_isStrictExtendedBox_fin3`, `BoxProjection.extendedEuclideanBoxProj_fin3_mixed_witness`, `BoxProjection.not_differentiableAt_extendedEuclideanBoxProj_fin3_mixed`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Extreme Points, Combinatorial Equivalence, and Symmetry of the Uniform Bounded Simplex

`PaperLib.Optimization.BoxProjection.ExtremePoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/ExtremePoints.lean) · 44 public theorems · 3 definitions · 809 lines

Extreme-point geometry, combinatorial representation, Minkowski–Carathéodory convex-hull reconstruction, permutation symmetry, and facet-asymmetry witnesses for the `[0, 1]`-bounded budget simplex `uniformBoxSimplexSet (ι := ι) 0 1 (k : ℝ)` in `EuclideanSpace ℝ ι`:

1. **Hypersimplex bridge & binary indicators**: equivalence with `Matroid.hypersimplex ι k` and `(Matroid.unif k n).basePolytope`, `BoxProjection.binarySetIndicator S`, injectivity, sum, feasibility, and Hamming Euclidean distance `√(2 * (S \ T).card)`.
2. **Extreme points & convex hull**: `z ∈ Set.extremePoints ℝ (uniformBoxSimplexSet 0 1 k)` iff `z ∈ {0, 1}^ι` and `∑ i, z i = k`, explicit equivalence with `{S : Finset ι // S.card = k}`, vertex count `Nat.choose (Fintype.card ι) k`, and `IsCompact.convexHull_extremePoints`.
3. **Permutation symmetry & vertex-transitivity**: `BoxProjection.permLinearIsometry`, invariance of feasibility and extreme points, and transitive `Equiv.Perm ι` action on extreme points.
4. **Facet counts & concrete polytopes**: coordinate-facet vertex counts `C(|ι| - 1, k)` and `C(|ι| - 1, k - 1)`, `Fin 3` equilateral triangles (`k = 1, 2`, side `√2`) and singleton (`k = 3`), and `Fin 5, k = 2` facet asymmetry (`4 ≠ 6`).

**Main declarations**

- `BoxProjection.convex_uniformBoxSimplexSet`, `BoxProjection.isCompact_uniformBoxSimplexSet`, `BoxProjection.mem_uniformBoxSimplexSet_zero_one_iff_hypersimplex`, `BoxProjection.mem_uniformBoxSimplexSet_zero_one_iff_basePolytope_unif`.
- `BoxProjection.binarySetIndicator`, `BoxProjection.binarySetIndicator_apply`, `BoxProjection.binarySetIndicator_injective`, `BoxProjection.sum_binarySetIndicator`, `BoxProjection.binarySetIndicator_mem_uniformBoxSimplexSet_iff`, `BoxProjection.dist_sq_binarySetIndicator`, `BoxProjection.dist_binarySetIndicator_of_card_eq`.
- `BoxProjection.mem_extremePoints_uniformBoxSimplexSet_iff`, `BoxProjection.extremePoints_uniformBoxSimplexSet_eq_image`, `BoxProjection.kSubsetEquivExtremePoints`, `BoxProjection.ncard_extremePoints_uniformBoxSimplexSet`, `BoxProjection.convexHull_extremePoints_uniformBoxSimplexSet`.
- `BoxProjection.permLinearIsometry`, `BoxProjection.permLinearIsometry_apply`, `BoxProjection.permLinearIsometry_mem_uniformBoxSimplexSet_iff`, `BoxProjection.permLinearIsometry_mem_extremePoints_iff`, `BoxProjection.exists_permLinearIsometry_eq_of_mem_extremePoints`.
- `BoxProjection.ncard_extremePoints_uniformBoxSimplexSet_inter_coord_eq_zero`, `BoxProjection.ncard_extremePoints_uniformBoxSimplexSet_inter_coord_eq_one`, `BoxProjection.ncard_extremePoints_uniformBoxSimplexSet_fin3_one`, `BoxProjection.dist_eq_sqrt_two_of_mem_extremePoints_fin3_one`, `BoxProjection.uniformBoxSimplexSet_fin3_three_eq_singleton`, `BoxProjection.ncard_extremePoints_uniformBoxSimplexSet_fin5_two_inter_zero`, `BoxProjection.ncard_extremePoints_uniformBoxSimplexSet_fin5_two_inter_one`.

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*


### Measure-Space $L^2$ Extended-Real Box Projections and Fiber Minimizers

`PaperLib.Optimization.BoxProjection.LpBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/LpBox.lean) · 69 public theorems · 9 definitions · 1,203 lines

Hilbert-space projection onto extended-real boxes $\{v \in L^2(\mu) : l(x) \le v(x) \le u(x)\}$ in `Lp ℝ 2 μ` over arbitrary measure spaces `(α, μ)` and exact inverse-projection fiber minimization $\arg\min \{ \|w - h\|_{L^2}^2 : P_{L^2}(l, u; w) = u_0 \}$:

1. **Scalar extended-box variational inequality and fiber projection**: `BoxProjection.max_min_eq_min_max_of_le`, `BoxProjection.extendedScalarBoxProj_vi_le_zero`, `BoxProjection.measurable_extendedScalarBoxProj`, `BoxProjection.aestronglyMeasurable_extendedScalarBoxProj`, `BoxProjection.scalarBoxFiberL`, `BoxProjection.scalarBoxFiberU`, `BoxProjection.scalarBoxFiberProj`, and the exact scalar fiber equivalence `BoxProjection.extendedScalarBoxProj_eq_iff_mem_fiber`.
2. **$L^2(\mu)$ extended-real box geometry and projection**: `BoxProjection.lpBoxSet`, convexity, closedness, completeness (`BoxProjection.convex_lpBoxSet`, `BoxProjection.isClosed_lpBoxSet`, `BoxProjection.isComplete_lpBoxSet`), `BoxProjection.lpBoxProj`, Hilbert projection equivalence (`BoxProjection.lpBoxProj_eq_hilbertProjection`), Stampacchia variational inequality, strong-convexity optimality gap, firm non-expansiveness, `1`-Lipschitz continuity, and constant-box lattice clipping specializations (`max · r`, `min (max · r) s`).
3. **$L^2(\mu)$ fiber minimizer**: `BoxProjection.lpBoxFiberSet`, `BoxProjection.boxFiberMinLp`, fiber identification with `lpBoxSet` over `(scalarBoxFiberL, scalarBoxFiberU)`, squared-$L^2$ strong-convexity gap (`BoxProjection.norm_boxFiberMinLp_sub_sq_add_le`), `IsMinOn` optimality, uniqueness, and Hilbert metric projection equivalence.
4. **Infinite-dimensional $L^2((0, 1))$ witnesses and target-shift sharpness**: `BoxProjection.not_finiteDimensional_L2_Ioo`, `BoxProjection.lpBox_fiber_witness_Ioo`, and `BoxProjection.exists_fiber_omitted_resolvent_not_min_Ioo`.

**Main declarations**

- `BoxProjection.max_min_eq_min_max_of_le`, `BoxProjection.extendedScalarBoxProj_vi_le_zero`, `BoxProjection.measurable_extendedScalarBoxProj`, `BoxProjection.aestronglyMeasurable_extendedScalarBoxProj`.
- `BoxProjection.scalarBoxFiberL`, `BoxProjection.scalarBoxFiberU`, `BoxProjection.scalarBoxFiberProj`, `BoxProjection.extendedScalarBoxProj_eq_iff_mem_fiber`, `BoxProjection.extendedScalarBoxProj_scalarBoxFiberProj`, `BoxProjection.scalarBoxFiberProj_sq_sub_add_le`, `BoxProjection.isMinOn_scalarBoxFiberProj`.
- `BoxProjection.lpBoxSet`, `BoxProjection.convex_lpBoxSet`, `BoxProjection.isClosed_lpBoxSet`, `BoxProjection.isComplete_lpBoxSet`, `BoxProjection.lpBoxProj`, `BoxProjection.memLp_extendedScalarBoxProj_of_nonempty`, `BoxProjection.lpBoxProj_ae_eq`, `BoxProjection.lpBoxProj_mem`, `BoxProjection.lpBoxProj_eq_self`, `BoxProjection.lpBoxProj_idem`, `BoxProjection.lpBoxProj_eq_hilbertProjection`, `BoxProjection.isVariationalInequalitySol_lpBoxProj`, `BoxProjection.norm_lpBoxProj_sub_sq_add_le`, `BoxProjection.isMinOn_norm_sq_lpBoxProj`, `BoxProjection.eq_lpBoxProj_of_norm_sub_sq_le`, `BoxProjection.lipschitzWith_one_lpBoxProj`, `BoxProjection.lpBoxProj_const_coe_top_eq_sup`, `BoxProjection.lpBoxProj_const_zero_top_eq_sup`, `BoxProjection.lpBoxProj_const_coe_coe_eq_sup_inf`.
- `BoxProjection.lpBoxFiberSet`, `BoxProjection.boxFiberMinLp`, `BoxProjection.lpBoxFiberSet_eq_lpBoxSet`, `BoxProjection.boxFiberMinLp_ae_eq`, `BoxProjection.lpBoxProj_boxFiberMinLp`, `BoxProjection.norm_boxFiberMinLp_sub_sq_add_le`, `BoxProjection.isMinOn_boxFiberMinLp`, `BoxProjection.eq_boxFiberMinLp_of_norm_sub_sq_le`, `BoxProjection.boxFiberMinLp_eq_hilbertProjection`.
- `BoxProjection.not_finiteDimensional_L2_Ioo`, `BoxProjection.lpBox_fiber_witness_Ioo`, `BoxProjection.exists_fiber_omitted_resolvent_not_min_Ioo`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ekeland & Témam 1999](https://doi.org/10.1137/1.9781611971088), *Convex Analysis and Variational Problems*; [Brezis 2011](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Smoothing Functions for $\max(t, 0)$ and Extended Box Projections

`PaperLib.Optimization.BoxProjection.MaxSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/MaxSmoothing.lean) · 60 public theorems · 13 definitions · 1,021 lines

Clarke subdifferential of $t \mapsto \max(t, 0)$, Chen's smoothing framework, all four classical smoothing kernels, Bian–Chen's five-piece compactly supported quadratic-spline smoothing kernel, and the induced $C^1$ / $C^{1,1}$ smoothed extended box projections in $\mathbb{R}$ and `EuclideanSpace ℝ ι`.

**Public declarations** (extracted from source; the module docstring lists none)

`clarkeSubdiff_max_zero_zero`, `clarkeSubdiff_max_zero_of_pos`, `clarkeSubdiff_max_zero_of_neg`, `IsMaxZeroSmoothingWith`, `isMaxZeroSmoothingWith_iff`, `IsMaxZeroSmoothing`, `isMaxZeroSmoothing_iff`, `IsMaxZeroSmoothingWith.isMaxZeroSmoothing`, `logExpMaxZeroSmoothing`, `logExpMaxZeroSmoothing_def`, `hasDerivAt_logExpMaxZeroSmoothing`, `deriv_logExpMaxZeroSmoothing_mem_Icc`, `abs_logExpMaxZeroSmoothing_sub_max_le`, `isMaxZeroSmoothingWith_logExpMaxZeroSmoothing`, `chksMaxZeroSmoothing`, `chksMaxZeroSmoothing_def`, `hasDerivAt_chksMaxZeroSmoothing`, `deriv_chksMaxZeroSmoothing_mem_Icc`, `abs_chksMaxZeroSmoothing_sub_max_le`, `isMaxZeroSmoothingWith_chksMaxZeroSmoothing`, `huberMaxZeroSmoothing`, `huberMaxZeroSmoothing_def`, `hasDerivAt_huberMaxZeroSmoothing`, `deriv_huberMaxZeroSmoothing_mem_Icc`, `abs_huberMaxZeroSmoothing_sub_max_le`, `isMaxZeroSmoothingWith_huberMaxZeroSmoothing`, `doubleExpMaxZeroSmoothing`, `doubleExpMaxZeroSmoothing_def`, `hasDerivAt_doubleExpMaxZeroSmoothing`, `deriv_doubleExpMaxZeroSmoothing_mem_Icc`, `abs_doubleExpMaxZeroSmoothing_sub_max_le`, `isMaxZeroSmoothingWith_doubleExpMaxZeroSmoothing`, `splineMaxZeroSmoothing`, `splineMaxZeroSmoothing_def`, `splineMaxZeroSmoothingDeriv`, `splineMaxZeroSmoothingDeriv_def`, `splineMaxZeroSmoothing_eq_max_of_le_zero`, `splineMaxZeroSmoothing_eq_max_of_ge`, `hasDerivAt_splineMaxZeroSmoothing`, `deriv_splineMaxZeroSmoothing` …

**Sources**: [Chen 2012](https://doi.org/10.1007/s10107-012-0569-0), *Smoothing methods for nonsmooth, nonconvex minimization*; [Chen & Mangasarian 1996](https://doi.org/10.1007/bf00249052), *A class of smoothing functions for nonlinear and mixed complementarity problems*; [Bian & Chen 2013](https://doi.org/10.1137/120864908), *Worst-Case Complexity of Smoothing Quadratic Regularization Methods for Non-Lipschitzian Optimization*; [Chen & Ye 1999](https://doi.org/10.1137/s0363012997315907), *On Homotopy-Smoothing Methods for Box-Constrained Variational Inequalities*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Measure-Space $L^2$ Box-Simplex Projections and Water-Filling Duality

`PaperLib.Optimization.BoxProjection.MeasureL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/MeasureL2.lean) · 92 public theorems · 12 definitions · 1,250 lines

Flags: 2 formalization caveats

Hilbert-space projection onto box-constrained integral-budget sets in the real Lebesgue space `Lp ℝ 2 μ` over a finite measure space `(α, μ)`:

1. **Feasible set and Hilbert geometry**: `BoxProjection.IsLpBoxSimplexFeasible`, `BoxProjection.lpBoxSimplexSet`, the guarded interpolation witness `BoxProjection.lpBoxSimplexWitness`, exact nonemptiness characterization `BoxProjection.exists_isLpBoxSimplexFeasible_iff`, continuity of integration on `Lp ℝ 2 μ`, convexity, closedness, completeness, affine permanence, and singleton characterizations at the boundary budgets `B = ∫ l` and `B = ∫ u`.
2. **Water-filling dual operator in `Lp ℝ 2 μ`**: pointwise water-filling `BoxProjection.waterFillFun`, lattice lift `BoxProjection.waterFillLp`, dual integral functional `BoxProjection.waterFillIntegral`, antitonicity, global Lipschitz continuity (`√(μ.real univ)` in `Lp` and `μ.real univ` for the integral), dominated-convergence limits at `+∞` and `-∞`, and unconditional Intermediate Value Theorem dual-root existence on the strict interior budget range `∫ l < B < ∫ u`.
3. **Hilbert projection, Stampacchia VI, KKT, and non-expansiveness**: `BoxProjection.lpBoxSimplexProj`, identification with `GameTheory.hilbertProjection` and `GameTheory.IsVariationalInequalitySol`, primal optimality and quadratic strong-convexity gap for `‖v - h‖ ^ 2`, explicit `Lp` KKT multipliers (`BoxProjection.IsLpBoxSimplexKKT`), boundary endpoint projections, firm non-expansiveness, and `1`-Lipschitz continuity.
4. **Nontrivial discrete and infinite-dimensional witnesses**: strictly nonzero `Fin 3` counting-measure witnesses separating feasibility, three-regime water-filling projection, and KKT stationarity, together with an infinite-dimensional $L^2(0, 1)$ sharpness witness showing that the boundary budget `B = ∫ l` admits no finite dual multiplier when `h` is unbounded.

**Main declarations**

- `BoxProjection.IsLpBoxSimplexFeasible`, `BoxProjection.lpBoxSimplexSet`, `BoxProjection.lpBoxSimplexWitness`, `BoxProjection.exists_isLpBoxSimplexFeasible_iff`, `BoxProjection.convex_lpBoxSimplexSet`, `BoxProjection.isClosed_lpBoxSimplexSet`, `BoxProjection.isComplete_lpBoxSimplexSet`, `BoxProjection.lpBoxSimplexSet_eq_singleton_lower`, `BoxProjection.lpBoxSimplexSet_eq_singleton_upper`.
- `BoxProjection.waterFillFun`, `BoxProjection.memLp_waterFillFun`, `BoxProjection.waterFillLp`, `BoxProjection.waterFillLp_ae_eq`, `BoxProjection.waterFillIntegral`, `BoxProjection.antitone_waterFillIntegral`, `BoxProjection.lipschitzWith_waterFillIntegral`, `BoxProjection.continuous_waterFillIntegral`, `BoxProjection.tendsto_waterFillIntegral_atTop`, `BoxProjection.tendsto_waterFillIntegral_atBot`, `BoxProjection.exists_waterFillIntegral_eq`, `BoxProjection.waterFillDualRootLp`.
- `BoxProjection.lpBoxSimplexProj`, `BoxProjection.inner_waterFillLp_le_zero`, `BoxProjection.isVariationalInequalitySol_waterFillLp`, `BoxProjection.waterFillLp_eq_hilbertProjection`, `BoxProjection.lpBoxSimplexProj_eq_hilbertProjection`, `BoxProjection.lpBoxSimplexProj_eq_waterFillLp_dualRoot`, `BoxProjection.norm_lpBoxSimplexProj_sub_sq_add_le`, `BoxProjection.isMinOn_norm_sq_lpBoxSimplexProj`, `BoxProjection.eq_waterFillLp_of_norm_sub_sq_le`, `BoxProjection.IsLpBoxSimplexKKT`, `BoxProjection.isLpBoxSimplexKKT_waterFillLp`, `BoxProjection.lipschitzWith_one_lpBoxSimplexProj`.
- `BoxProjection.exists_isLpBoxSimplexFeasible_fin3_count`, `BoxProjection.exists_not_isLpBoxSimplexFeasible_fin3_count`, `BoxProjection.lpBoxSimplexProj_fin3_count_witness`, `BoxProjection.exists_boundary_no_finite_waterFillDualRoot_Ioo`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ekeland & Témam 1999](https://doi.org/10.1137/1.9781611971088), *Convex Analysis and Variational Problems*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Longest-Edge Hyperbox Partition Trees and Branch-and-Bound Complexity

`PaperLib.Optimization.BoxProjection.Partition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/Partition.lean) · 24 public theorems · 5 definitions · 508 lines

Quantitative coordinate widths, support-restricted volume conservation, longest-edge bisection partition chains, and worst-case split complexity bounds for axis-aligned hyperboxes `Optimization.Hyperbox n`:

1. **Coordinate widths and support volume**: `Hyperbox.width`, `Hyperbox.maxWidth`, `Hyperbox.supportVol`, bisection width formulas (`Hyperbox.bisectLeft_width`, `Hyperbox.bisectRight_width`, `Hyperbox.bisectLeft_width_longestEdge`, `Hyperbox.bisectRight_width_longestEdge`), and additive volume conservation under bisection (`Hyperbox.supportVol_bisect_add`).
2. **Longest-edge bisection partition chains**: `Hyperbox.BisectChain` tracking `t` sequential splits of leaves with `ω < B.maxWidth`, leaf count `t + 1` (`BisectChain.length_eq`), covering invariant (`BisectChain.union_eq`), coordinate width bounds (`BisectChain.width_le`, `BisectChain.width_ge`), and active-coordinate support volume conservation (`BisectChain.sum_supportVol_eq`).
3. **Worst-case partition complexity**: `Hyperbox.bisectComplexityBound`, the chain step bound `BisectChain.steps_lt_bisectComplexityBound`, `one_le_bisectComplexityBound`, and the general active-sublist branch-and-bound iteration bound (`exists_bisectChain_of_active`, `steps_lt_bisectComplexityBound_of_active`).
4. **Non-vacuity and sharpness witnesses**: concrete 2D `[0, 3] × [0, 1]` (`ω = 2`) and 1D `[0, 3 / 2]` (`ω = 1`) witnesses (`bisectComplexityBound_witness_fin_two`, `bisectComplexityBound_witness_fin_one`).

**Main declarations**

- `Optimization.Hyperbox.width`, `Optimization.Hyperbox.width_def`, `Optimization.Hyperbox.width_nonneg`, `Optimization.Hyperbox.bisectLeft_width`, `Optimization.Hyperbox.bisectRight_width`.
- `Optimization.Hyperbox.maxWidth`, `Optimization.Hyperbox.maxWidth_def`, `Optimization.Hyperbox.width_le_maxWidth`, `Optimization.Hyperbox.maxWidth_nonneg`, `Optimization.Hyperbox.bisectLeft_width_longestEdge`, `Optimization.Hyperbox.bisectRight_width_longestEdge`.
- `Optimization.Hyperbox.supportVol`, `Optimization.Hyperbox.supportVol_def`, `Optimization.Hyperbox.supportVol_nonneg`, `Optimization.Hyperbox.supportVol_bisect_add`.
- `Optimization.Hyperbox.BisectChain`, `Optimization.Hyperbox.BisectChain.length_eq`, `Optimization.Hyperbox.BisectChain.union_eq`, `Optimization.Hyperbox.BisectChain.width_le`, `Optimization.Hyperbox.BisectChain.width_ge`, `Optimization.Hyperbox.BisectChain.sum_supportVol_eq`.
- `Optimization.Hyperbox.bisectComplexityBound`, `Optimization.Hyperbox.bisectComplexityBound_def`, `Optimization.Hyperbox.BisectChain.steps_lt_bisectComplexityBound`, `Optimization.Hyperbox.one_le_bisectComplexityBound`, `Optimization.Hyperbox.exists_bisectChain_of_active`, `Optimization.Hyperbox.steps_lt_bisectComplexityBound_of_active`.
- `Optimization.Hyperbox.bisectComplexityBound_witness_fin_two`, `Optimization.Hyperbox.bisectComplexityBound_witness_fin_one`.

**Sources**: [Horst & Tuy 1996](https://doi.org/10.1007/978-3-662-03199-5), *Global Optimization*


### Probability Simplex Projection, Quadratic Water-Filling, and Closed-Form k-NN Weights

`PaperLib.Optimization.BoxProjection.SimplexWaterfill` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/SimplexWaterfill.lean) · 23 public theorems · 4 definitions · 519 lines

Flags: 1 formalization caveat

Foundational theory for strictly convex quadratic projection onto the finite probability simplex `{s : ι → ℝ | ProbabilityTheory.IsProbDist s}`:

1. **Quadratic water-filling operator and Lagrangian duality**: `simplexWaterfill d γ η j = max (-d j / (2 * γ) + η) 0`, Intermediate Value Theorem existence and strict-monotonicity uniqueness `existsUnique_simplexWaterfill_sum_eq_one` of the normalized multiplier `η`, and algebraic KKT optimality and uniqueness `isUniqueMinOn_simplexWaterfill` for `s ↦ ∑ j, (d j * s j + γ * s j ^ 2)` over `{s : ι → ℝ | ProbabilityTheory.IsProbDist s}`.
2. **Closed-form $k$-nearest-neighbor simplex weights**: `knnRowParam`, `knnMultiplier`, and `knnSimplexWeights`, together with `knnSimplexWeights_eq_ite`, `knnSimplexWeights_spec`, and individual feasibility, $k$-sparsity, and global optimality theorems (`knnRowParam_pos_iff`, `isProbDist_knnSimplexWeights`, `knnSimplexWeights_eq_zero_of_le`, `isUniqueMinOn_knnSimplexWeights`).
3. **Concrete `Fin 3` witnesses**: explicit verification of `knnSimplexWeights` on `![0, 1, 3]` with `k = 2` and `simplexWaterfill` with active zero clipping on `![-2, -1, 4]`.

**Main declarations**

- `Optimization.BoxProjection.simplexWaterfill`, `Optimization.BoxProjection.simplexWaterfill_def`, `Optimization.BoxProjection.simplexWaterfill_apply`, `Optimization.BoxProjection.simplexWaterfill_nonneg`, `Optimization.BoxProjection.simplexWaterfill_eq_zero_of_le`, `Optimization.BoxProjection.simplexWaterfill_eq_of_nonneg`, `Optimization.BoxProjection.simplexWaterfill_monotone`, `Optimization.BoxProjection.continuous_simplexWaterfill`, `Optimization.BoxProjection.existsUnique_simplexWaterfill_sum_eq_one`, `Optimization.BoxProjection.isUniqueMinOn_simplexWaterfill`
- `Optimization.BoxProjection.knnRowParam`, `Optimization.BoxProjection.knnRowParam_def`, `Optimization.BoxProjection.knnMultiplier`, `Optimization.BoxProjection.knnMultiplier_def`, `Optimization.BoxProjection.knnSimplexWeights`, `Optimization.BoxProjection.knnSimplexWeights_def`, `Optimization.BoxProjection.knnSimplexWeights_apply`, `Optimization.BoxProjection.knnRowParam_nonneg`, `Optimization.BoxProjection.knnRowParam_pos_iff`, `Optimization.BoxProjection.knnSimplexWeights_eq_ite`, `Optimization.BoxProjection.knnSimplexWeights_eq_zero_of_le`, `Optimization.BoxProjection.sum_knnSimplexWeights_eq_one`, `Optimization.BoxProjection.isProbDist_knnSimplexWeights`, `Optimization.BoxProjection.isUniqueMinOn_knnSimplexWeights`, `Optimization.BoxProjection.knnSimplexWeights_spec`
- `Optimization.BoxProjection.fin3_knnSimplexWeights_witness`, `Optimization.BoxProjection.fin3_simplexWaterfill_witness`

**Sources**: [Michelot 1986](https://doi.org/10.1007/bf00938486), *A finite algorithm for finding the projection of a point onto the canonical simplex of R^n*; [Duchi, Shalev-Shwartz, Singer & Chandra 2008](https://doi.org/10.1145/1390156.1390191), *Efficient projections onto the l1-ball for learning in high dimensions*; [Condat 2016](https://doi.org/10.1007/s10107-015-0946-6), *Fast projection onto the simplex and the l1 ball*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Unconditional Functions, Slack Elimination, and Generalized Slack Projections

`PaperLib.Optimization.BoxProjection.SlackProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/SlackProjection.lean) · 43 public theorems · 5 definitions · 873 lines

General theory of coordinatewise sign-flip invariance (unconditional functions), absolute monotonicity, extended box projection residuals, infimal-convolution slack elimination, and the generalized slack projection operator on `EuclideanSpace ℝ p`:

1. **Coordinate sign flips and unconditional functions**: `BoxProjection.signFlip` and `BoxProjection.IsUnconditional`, norm preservation, sign-reversal invariance, and **absolute monotonicity** (`BoxProjection.IsUnconditional.le_of_abs_le`) for proper convex epigraph unconditional functionals.
2. **Extended box projection residual**: `BoxProjection.extendedBoxResidual`, zero-set characterization on `extendedBox l u`, coordinatewise distance dominance against feasible points (`BoxProjection.abs_extendedBoxResidual_le_abs_sub`), coordinatewise and global `1`-Lipschitz regularity, and continuity.
3. **Relaxed box indicator and slack elimination**: `BoxProjection.relaxedBoxIndicator` defined as the infimal convolution of `Phi` with `VariationalAnalysis.charIndicator (extendedBox l u)`, exact slack elimination `relaxedBoxIndicator l u Phi z = Phi (-extendedBoxResidual l u z) = Phi (extendedBoxResidual l u z)` with explicit attainment, properness, lower semicontinuity, and epigraphical convexity.
4. **Generalized slack projection**: `BoxProjection.generalizedSlackProj`, zero-residual box containment of the proximal step (`BoxProjection.proximalMap_mem_zeroResidualBox`), exact box projection and residual invariance, and exact identification with `TauCeti.proximalMap (relaxedBoxIndicator l u Phi) (Real.toNNReal rho⁻¹)`.
5. **Non-vacuity and counterexamples**: nontrivial sign-flip separation on `[Nontrivial (EuclideanSpace ℝ p)]` and a counterexample showing `IsExtendedBox` is necessary for exact slack elimination.

**Main declarations**

- `BoxProjection.signFlip`, `BoxProjection.IsUnconditional`, `BoxProjection.isUnconditional_iff_forall_sq_eq_one`, `BoxProjection.IsUnconditional.apply_neg`, `BoxProjection.IsUnconditional.comp_norm`, `BoxProjection.IsUnconditional.le_of_abs_le`.
- `BoxProjection.extendedBoxResidual`, `BoxProjection.extendedBoxResidual_eq_zero_of_mem`, `BoxProjection.extendedBoxResidual_eq_zero_iff`, `BoxProjection.abs_extendedBoxResidual_le_abs_sub`, `BoxProjection.abs_extendedBoxResidual_sub_le`, `BoxProjection.lipschitzWith_one_extendedBoxResidual`, `BoxProjection.continuous_extendedBoxResidual`.
- `BoxProjection.relaxedBoxIndicator`, `BoxProjection.relaxedBoxIndicator_eq_iInf_mem`, `BoxProjection.relaxedBoxIndicator_eq_apply_residual`, `BoxProjection.relaxedBoxIndicator_eq_apply_neg_residual`, `BoxProjection.relaxedBoxIndicator_attained_neg_residual`, `BoxProjection.relaxedBoxIndicator_eq_zero_of_mem`, `BoxProjection.isProper_relaxedBoxIndicator`, `BoxProjection.lowerSemicontinuous_relaxedBoxIndicator`, `BoxProjection.convex_epigraph_relaxedBoxIndicator`.
- `BoxProjection.generalizedSlackProj`, `BoxProjection.proximalMap_mem_zeroResidualBox`, `BoxProjection.extendedEuclideanBoxProj_generalizedSlackProj`, `BoxProjection.extendedBoxResidual_generalizedSlackProj`, `BoxProjection.proximalMap_relaxedBoxIndicator_eq_generalizedSlackProj`, `BoxProjection.isMinOn_relaxedBoxIndicator_add_half_mul_norm_sq_iff`.
- `BoxProjection.exists_isUnconditional_and_not`, `BoxProjection.exists_not_isExtendedBox_relaxedBoxIndicator_ne`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Truncated Probability Simplices, Euclidean Clipping, and Uniform Mixing

`PaperLib.Optimization.BoxProjection.TruncatedSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/TruncatedSimplex.lean) · 35 public theorems · 3 definitions · 575 lines

Geometry and projection theory for the lower-bounded (truncated) probability simplex `Δ_δ = {u : ι → ℝ | (∀ i, δ ≤ u i) ∧ ∑ i, u i = 1}` over a finite index type `ι`, proved under standard Lean axioms on top of `BoxProjection.boxSimplexProj`, `ProbabilityTheory.IsProbDist`, `GameTheory.l1NormVec`, and `Convexity.truncatedSimplex`.

**Main declarations**

- `BoxProjection.truncatedSimplexSet`, `BoxProjection.truncatedSimplexSet_zero_eq_isProbDist`, `BoxProjection.truncatedSimplexSet_eq_truncatedSimplex_of_pos`, `BoxProjection.truncatedSimplexSet_subset_isProbDist`, `BoxProjection.truncatedSimplexSet_nonempty_iff`, `BoxProjection.convex_truncatedSimplexSet`, `BoxProjection.isClosed_truncatedSimplexSet`, `BoxProjection.isCompact_truncatedSimplexSet`, `BoxProjection.uniform_mem_truncatedSimplexSet`: truncated probability simplex geometry.
- `BoxProjection.truncatedSimplexClip`, `BoxProjection.truncatedSimplexClip_mem`, `BoxProjection.isProbDist_truncatedSimplexClip`, `BoxProjection.le_truncatedSimplexClip`, `BoxProjection.truncatedSimplexClip_eq_self`, `BoxProjection.truncatedSimplexClip_zero_of_isProbDist`, `BoxProjection.isMinOn_sum_sq_truncatedSimplexClip`, `BoxProjection.sum_sq_truncatedSimplexClip_sub_le`, `BoxProjection.continuous_truncatedSimplexClip`, `BoxProjection.l1NormVec_truncatedSimplexClip_sub_le`, `BoxProjection.tendsto_truncatedSimplexClip`: Euclidean clipping projection, quadratic optimality, non-expansiveness, `ℓ¹`-perturbation bound, and joint continuity in `(δ, u)`.
- `BoxProjection.uniformMix`, `BoxProjection.uniformMix_zero`, `BoxProjection.uniformMix_one`, `BoxProjection.isProbDist_uniformMix`, `BoxProjection.le_uniformMix`, `BoxProjection.uniformMix_mem_truncatedSimplexSet`, `BoxProjection.l1NormVec_uniformMix_sub_le`, `BoxProjection.continuous_uniformMix`: uniform-mixing (`ε`-greedy) operator on probability simplices.
- `BoxProjection.truncatedSimplexClip_fin2_witness`, `BoxProjection.truncatedSimplexClip_fin3_witness`, `BoxProjection.uniformMix_fin2_witness`, `BoxProjection.truncatedSimplexSet_fin2_empty`: non-degenerate `Fin 2` and `Fin 3` witnesses.

**Sources**: [Condat 2016](https://doi.org/10.1007/s10107-015-0946-6), *Fast projection onto the simplex and the l1 ball*; [Held, Wolfe & Crowder 1974](https://doi.org/10.1007/bf01580223), *Validation of subgradient optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Box-Constrained Weighted Logarithmic Water-Filling

`PaperLib.Optimization.BoxProjection.Waterfilling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BoxProjection/Waterfilling.lean) · 21 public theorems · 2 definitions · 643 lines

Flags: 1 formalization caveat

Box-constrained weighted logarithmic water-filling over finite index sets `s : Finset ι`:

1. **Allocation and Total Budget Definitions**:
- `Optimization.boxWaterfillingAlloc` and `Optimization.boxWaterLevelTotal`: closed-form box-clamped water-filling policy `min (u k) (max 0 (w k / lam - 1 / g k))` with nonnegativity, upper-cap bounds, and budget-set membership.
2. **Saturated-Cap Regime (`∑ k ∈ s, u k ≤ P`)**:
- `Optimization.isMaxOn_boxWaterfilling_cap_log`, `Optimization.eq_on_of_isMaxOn_boxWaterfilling_cap`, `Optimization.isMaxOn_boxWaterfilling_cap_logb`, and `Optimization.eq_on_of_isMaxOn_boxWaterfilling_cap_logb`: global optimality and uniqueness on `s` of the upper-cap vector `u` when the total upper bound fits within the budget `P`.
3. **Water-Filling Regime (`0 < P < ∑ k ∈ s, u k`)**:
- `Optimization.exists_boxWaterLevel`: Intermediate Value Theorem existence of a positive water level `lam > 0` satisfying `boxWaterLevelTotal w g u s lam = P`.
- `Optimization.isMaxOn_boxWaterfilling_log`, `Optimization.isMaxOn_boxWaterfilling_logb`, `Optimization.eq_on_of_isMaxOn_boxWaterfilling`, and `Optimization.eq_on_of_isMaxOn_boxWaterfilling_logb`: global optimality and uniqueness on `s` over the box-constrained budget-capped orthant `{p | (∀ k ∈ s, 0 ≤ p k ∧ p k ≤ u k) ∧ ∑ k ∈ s, p k ≤ P}`.
- `Optimization.boxWaterfillingAlloc_eq_on_of_sum_eq`: primal uniqueness on `s` across any two positive water levels achieving the same budget total.
- `Optimization.unique_boxWaterLevel_of_exists_strict`: uniqueness of the positive water level whenever at least one coordinate in `s` lies strictly between `0` and `u k₀`.
4. **Concrete `Fin 2` Witnesses**:
- `Optimization.exists_boxWaterfilling_witness_fin2` and `Optimization.exists_nonunique_boxWaterLevel_witness_fin2`.

**Main declarations**

- `Optimization.boxWaterfillingAlloc`, `Optimization.boxWaterfillingAlloc_def`, `Optimization.boxWaterfillingAlloc_apply`, `Optimization.boxWaterfillingAlloc_nonneg`, `Optimization.boxWaterfillingAlloc_le`.
- `Optimization.boxWaterLevelTotal`, `Optimization.boxWaterLevelTotal_def`, `Optimization.boxWaterLevelTotal_empty`, `Optimization.sum_boxWaterfillingAlloc`, `Optimization.boxWaterfillingAlloc_mem_feasible`.
- `Optimization.isMaxOn_boxWaterfilling_cap_log`, `Optimization.eq_on_of_isMaxOn_boxWaterfilling_cap`, `Optimization.isMaxOn_boxWaterfilling_cap_logb`, `Optimization.eq_on_of_isMaxOn_boxWaterfilling_cap_logb`.
- `Optimization.exists_boxWaterLevel`, `Optimization.isMaxOn_boxWaterfilling_log`, `Optimization.isMaxOn_boxWaterfilling_logb`, `Optimization.eq_on_of_isMaxOn_boxWaterfilling`, `Optimization.eq_on_of_isMaxOn_boxWaterfilling_logb`, `Optimization.boxWaterfillingAlloc_eq_on_of_sum_eq`, `Optimization.unique_boxWaterLevel_of_exists_strict`.
- `Optimization.exists_boxWaterfilling_witness_fin2`, `Optimization.exists_nonunique_boxWaterLevel_witness_fin2`.

**Sources**: [Xing, Jing, Wang et al. 2020](https://doi.org/10.1109/tsp.2020.2973488), *New Viewpoint and Algorithms for Water-Filling Solutions in Wireless Communications*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Ben-Tal & Nemirovski 2001](https://doi.org/10.1137/1.9780898718829), *Lectures on Modern Convex Optimization*


