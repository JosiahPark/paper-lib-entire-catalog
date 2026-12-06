# Robust

Area `PaperLib.Optimization.Robust` of DeepMind's PaperLib: 28 modules, 904 public theorems, 159 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptiveRobust/ConicCuts` | 44 | Second-Order Cone Tangential Linear Cuts and Cosine Parallel Filtering |
| `AdaptiveRobust/Defs` | 115 | Affine Decision Rules and Canonical Uncertainty Sets for Adaptive Robust Optimization |
| `AdaptiveRobust/Duality` | 24 | Static Dominance and Exact Primal--Dual Robust Counterparts |
| `AdaptiveRobust/Probabilistic` | 39 | Probabilistic Guarantees, Almost-Sure Counterparts, and Asymptotic Regularization |
| `AdaptiveRobust/ScenarioMaster` | 55 | Two-Stage Adaptive Robust Scenario Master and Column-and-Constraint Generation |
| `AssortmentOptimization` | 58 | Robust Assortment Optimization Under Ranking-Based Choice Models |
| `AssortmentReformulation` | 34 | Tuple-Indexed Linear Reformulation and Dominance-Closure Structure for Robust Assortment |
| `BudgetedUncertainty/Basic` | 31 | Budgeted Polytopes and Bertsimas--Sim Uncertainty Sets |
| `BudgetedUncertainty/DiscreteReduction` | 35 | Discrete Budgeted Uncertainty Reduction and Lee--Kwon Index Reduction |
| `BudgetedUncertainty/ExtremePoints` | 17 | Budgeted Polytopes: Extreme Points, Enumeration, and Attainment |
| `BudgetedUncertainty/MaximizationReduction` | 9 | Lee--Kwon Discrete Maximization Reduction for Budgeted Uncertainty |
| `BudgetedUncertainty/Symmetric` | 26 | Symmetric Budgeted Polytopes and Robust Counterpart Duality |
| `DRO/WassersteinFDivergence` | 32 | Ben-Tal–den Hertog $f$-Divergence and Wasserstein Distributionally Robust Optimization |
| `EntropicGibbsPushforwardInterop/SchrodingerSinkhornBridge` | 35 | Interoperability Bridge: Schrödinger Duality, Gibbs Kernels, Pushforwards, and Sinkhorn |
| `KLDuality/Basic` | 54 | Finite Kullback–Leibler Balls, Worst-Case Expectation, and Exact Dual Attainment |
| `KLDuality/Regularity` | 35 | Implicit-Function Regularity, Derivative Continuity, and Boundary Blowup for KL Duality |
| `NestedAssortmentLP` | 30 | Tuple-Space and Compact Layered-Flow Linear Programs for Robust Nested Assortment Optimization |
| `NestedAssortmentMILP` | 27 | Layered Revenue-State DAG and Path-Tuple Bridge for Nested Assortment Optimization |
| `NestedAssortmentPenalty` | 24 | Big-M Linearization, Polynomial DAG Bounds, and Dual LP Definitions for Nested Assortment Flows |
| `NestedFlowDuality` | 8 | Weak and Strong Linear Programming Duality for Penalized Nested Assortment Flows |
| `NestedFlowForm` | 4 | Standard-Form LP Encoding and Strong Duality Attainment for Penalized Nested Assortment Flows |
| `NestedParetoMILP` | 18 | Mixed-Integer Linear Reformulation for Nested Pareto Assortment Experimentation |
| `NestedParetoMatrix` | 2 | Polynomial-Size Matrix MILP Formulation for Pareto Experimentation |
| `NestedRobustMILP` | 22 | Mixed-Integer Linear Reformulation for Nested Robust Assortment Optimization |
| `RobustCounterpart/Basic` | 34 | Support Functions and Tractable Robust Linear Counterparts |
| `RobustCounterpart/HybridNorm` | 17 | Hybrid `ℓ₁ + ℓ∞` and Weighted-Sum `ℓ_p` Norm Balls for Robust Counterparts |
| `SegmentLscHull` | 50 | Segment Lower Semicontinuity, Effective Domains, and Worst-Case Suprema |
| `WassersteinDuality` | 25 | Empirical Wasserstein Distributionally Robust Optimization Duality |

### Second-Order Cone Tangential Linear Cuts and Cosine Parallel Filtering

`PaperLib.Optimization.Robust.AdaptiveRobust.ConicCuts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/AdaptiveRobust/ConicCuts.lean) · 44 public theorems · 7 definitions · 544 lines

This module develops tangential linear outer-approximation cuts for Lorentz second-order cones and Jabr rotated second-order cones over arbitrary real inner product spaces, together with normal-vector cosine $\varepsilon$-non-parallel cut filtering and its finite spherical packing bound in finite-dimensional Hilbert spaces:

1. **Lorentz SOC and Jabr rotated-SOC tangential linear cuts**: `PaperLib.Optimization.SatisfiesSocLinearCut` over any real inner product space `E`, alongside the Jabr rotated-SOC Euclidean norm `PaperLib.Optimization.jabrRotatedNorm`, rotated feasibility predicate `PaperLib.Optimization.IsJabrRotatedFeasible`, and tangential cut predicate `PaperLib.Optimization.SatisfiesRotatedSocLinearCut` on `ℝ⁴`.
2. **Outer validity, polyhedral intersection exactness, and strict self-separation**: universal Cauchy–Schwarz validity over `ProperCone.secondOrderCone E`, exact intersection over all nonzero cut generators (with automatic nonnegativity `0 ≤ t` when `[Nontrivial E]`), strict self-separation of infeasible points, equivalence between the hyperbolic inequality `u ^ 2 + v ^ 2 ≤ c₁ * c₂` and `PaperLib.Optimization.IsJabrRotatedFeasible`, and rotated-SOC validity and strict self-separation via Euclidean embedding into `EuclideanSpace ℝ (Fin 3)`.
3. **Cosine $\varepsilon$-non-parallel normal filtering and finite cut-pool packing**: `PaperLib.Optimization.IsEpsNonParallel` and `PaperLib.Optimization.IsPairwiseEpsNonParallel`, symmetry and positive ray scaling invariance, the unit-sphere chordal lower bound `2 * ε ≤ ‖‖a‖⁻¹ • a - ‖b‖⁻¹ • b‖ ^ 2`, and finiteness of every pairwise $\varepsilon$-non-parallel subset of `H \ {0}` in a finite-dimensional real inner product space `H` (`PaperLib.Optimization.finite_of_isPairwiseEpsNonParallel`).
4. **Non-vacuity and sharpness benchmarks**: pairwise `1`-non-parallelism of the standard orthonormal basis in `EuclideanSpace ℝ (Fin d)`, parameter-regime sharpness at `ε = 0` and `2 < ε`, and concrete Jabr rotated-SOC feasibility, separation, and `0 ≤ c₁ + c₂` boundary witnesses.

**Main declarations**

- `PaperLib.Optimization.SatisfiesSocLinearCut`, `PaperLib.Optimization.jabrRotatedNorm`, `PaperLib.Optimization.IsJabrRotatedFeasible`, `PaperLib.Optimization.SatisfiesRotatedSocLinearCut`, `PaperLib.Optimization.satisfiesRotatedSocLinearCut_iff_sub_nonpos`.
- `PaperLib.Optimization.satisfiesSocLinearCut_of_norm_le`, `PaperLib.Optimization.satisfiesSocLinearCut_of_mem_secondOrderCone`, `PaperLib.Optimization.norm_le_iff_forall_ne_zero_satisfiesSocLinearCut`, `PaperLib.Optimization.nonneg_and_norm_le_of_forall_ne_zero_satisfiesSocLinearCut`, `PaperLib.Optimization.ne_zero_and_not_satisfiesSocLinearCut_self`.
- `PaperLib.Optimization.sq_add_sq_le_mul_iff_two_sq`, `PaperLib.Optimization.sq_add_sq_le_mul_iff_isJabrRotatedFeasible`, `PaperLib.Optimization.sq_add_sq_le_mul_iff_isJabrRotatedFeasible_of_nonneg`, `PaperLib.Optimization.IsJabrRotatedFeasible.satisfiesRotatedSocLinearCut`, `PaperLib.Optimization.pos_and_not_satisfiesRotatedSocLinearCut_self`.
- `PaperLib.Optimization.IsEpsNonParallel`, `PaperLib.Optimization.IsPairwiseEpsNonParallel`, `PaperLib.Optimization.IsEpsNonParallel.symm`, `PaperLib.Optimization.isEpsNonParallel_comm`, `PaperLib.Optimization.isEpsNonParallel_smul_iff`, `PaperLib.Optimization.two_mul_le_norm_unit_sub_sq_of_isEpsNonParallel`, `PaperLib.Optimization.sqrt_two_mul_le_norm_unit_sub_of_isEpsNonParallel`, `PaperLib.Optimization.unit_ne_of_isEpsNonParallel`, `PaperLib.Optimization.finite_of_isPairwiseEpsNonParallel`.
- `PaperLib.Optimization.single_one_ne_zero`, `PaperLib.Optimization.isEpsNonParallel_one_single`, `PaperLib.Optimization.isPairwiseEpsNonParallel_one_range_single`, `PaperLib.Optimization.isEpsNonParallel_zero`, `PaperLib.Optimization.isPairwiseEpsNonParallel_zero`, `PaperLib.Optimization.not_isEpsNonParallel_of_two_lt`, `PaperLib.Optimization.isJabrRotatedFeasible_three_four_five`, `PaperLib.Optimization.not_satisfiesRotatedSocLinearCut_three_four_two`, `PaperLib.Optimization.exists_sq_add_sq_le_mul_and_not_isJabrRotatedFeasible`.

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Jabr 2006](https://doi.org/10.1109/tpwrs.2006.879234), *Radial Distribution Load Flow Using Conic Programming*; [Ben-Tal, Goryashko, Guslitzer & Nemirovski 2004](https://doi.org/10.1007/s10107-003-0454-y), *Adjustable robust solutions of uncertain linear programs*


### Affine Decision Rules and Canonical Uncertainty Sets for Adaptive Robust Optimization

`PaperLib.Optimization.Robust.AdaptiveRobust.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/AdaptiveRobust/Defs.lean) · 115 public theorems · 13 definitions · 1,337 lines

Flags: 1 formalization caveat

Foundational definitions and geometric/topological APIs for affinely adjustable robust linear optimization over arbitrary finite decision and perturbation index types `n` and `p`:

1. **Affine decision rules (`PaperLib.Optimization.affineDecisionRule`)**: affine recourse policies `u ↦ z + V *ᵥ u`, evaluation at zero recourse or zero perturbation, perturbation additivity, and inner-product rearrangements isolating the effective sensitivity vector `Vᵀ *ᵥ a - d`.
2. **Static and affine robust constraint feasibility and worst-case linear objective**: constraint-wise static feasibility (`PaperLib.Optimization.IsStaticConstraintFeasible`), affine recourse feasibility (`PaperLib.Optimization.IsAffineConstraintFeasible`), coordinatewise non-negativity recourse feasibility (`PaperLib.Optimization.IsAffineNonnegFeasible`), and guarded `sInf` worst-case linear objective evaluation (`PaperLib.Optimization.worstCaseLinearObjective`).
3. **Canonical uncertainty sets in `Set (p → ℝ)`**: box, upper-box, and lower-box sets (`PaperLib.Optimization.boxUncertaintySet`, `PaperLib.Optimization.upperBoxUncertaintySet`, `PaperLib.Optimization.lowerBoxUncertaintySet`), Euclidean balls (`PaperLib.Optimization.l2BallUncertaintySet`), positive-definite ellipsoids via operator square roots (`PaperLib.Optimization.ellipsoidUncertaintySet`), ball-box intersections (`PaperLib.Optimization.ballBoxUncertaintySet`), and symmetric `ℓ_∞ ∩ ℓ_1` budgeted sets (`PaperLib.Optimization.symmetricBudgetUncertaintySet`), together with nonemptiness, convexity, closedness, compactness, regime reductions, and bridges to `PaperLib.Optimization.budgetPolytope`.

**Main declarations**

- **Affine decision rules**: `PaperLib.Optimization.affineDecisionRule`, `PaperLib.Optimization.affineDecisionRule_def`, `PaperLib.Optimization.affineDecisionRule_apply`, `PaperLib.Optimization.affineDecisionRule_zero_matrix`, `PaperLib.Optimization.affineDecisionRule_zero_perturbation`, `PaperLib.Optimization.affineDecisionRule_add_perturbation`, `PaperLib.Optimization.dotProduct_affineDecisionRule`, `PaperLib.Optimization.dotProduct_affineDecisionRule_sub`.
- **Feasibility predicates and worst-case objective**: `PaperLib.Optimization.IsStaticConstraintFeasible`, `PaperLib.Optimization.IsAffineConstraintFeasible`, `PaperLib.Optimization.isAffineConstraintFeasible_zero_matrix_iff`, `PaperLib.Optimization.isAffineConstraintFeasible_iff_dotProduct_le`, `PaperLib.Optimization.isAffineConstraintFeasible_iff_ereal_sSup_le`, `PaperLib.Optimization.isAffineConstraintFeasible_iff_sSup_le`, `PaperLib.Optimization.convex_isAffineConstraintFeasible`, `PaperLib.Optimization.isClosed_isAffineConstraintFeasible`, `PaperLib.Optimization.IsAffineNonnegFeasible`, `PaperLib.Optimization.isAffineNonnegFeasible_zero_matrix_iff`, `PaperLib.Optimization.isAffineNonnegFeasible_iff_forall_constraint`, `PaperLib.Optimization.worstCaseLinearObjective`, `PaperLib.Optimization.worstCaseLinearObjective_zero_matrix`, `PaperLib.Optimization.bddBelow_image_dotProduct_affineDecisionRule`, `PaperLib.Optimization.bddBelow_image_dotProduct_affineDecisionRule_iff`, `PaperLib.Optimization.worstCaseLinearObjective_eq_add_sInf`, `PaperLib.Optimization.worstCaseLinearObjective_le_of_mem`, `PaperLib.Optimization.le_worstCaseLinearObjective`, `PaperLib.Optimization.le_worstCaseLinearObjective_iff_isAffineConstraintFeasible`, `PaperLib.Optimization.convex_bddBelow_worstCaseLinearObjective`, `PaperLib.Optimization.concaveOn_worstCaseLinearObjective`, `PaperLib.Optimization.upperSemicontinuousOn_worstCaseLinearObjective`, `PaperLib.Optimization.concaveOn_univ_worstCaseLinearObjective`, `PaperLib.Optimization.upperSemicontinuous_worstCaseLinearObjective`, `PaperLib.Optimization.worstCaseLinearObjective_anti_set`.
- **Canonical uncertainty sets**: `PaperLib.Optimization.boxUncertaintySet`, `PaperLib.Optimization.upperBoxUncertaintySet`, `PaperLib.Optimization.lowerBoxUncertaintySet`, `PaperLib.Optimization.boxUncertaintySet_self`, `PaperLib.Optimization.isBounded_boxUncertaintySet`, `PaperLib.Optimization.not_isBounded_upperBoxUncertaintySet`, `PaperLib.Optimization.not_isBounded_lowerBoxUncertaintySet`, `PaperLib.Optimization.l2BallUncertaintySet`, `PaperLib.Optimization.ellipsoidUncertaintySet`, `PaperLib.Optimization.isUnit_cfc_sqrt_of_posDef`, `PaperLib.Optimization.mem_ellipsoidUncertaintySet_iff_exists_l2Ball`, `PaperLib.Optimization.ellipsoidUncertaintySet_zero_radius`, `PaperLib.Optimization.ellipsoidUncertaintySet_nonempty_iff`, `PaperLib.Optimization.isClosed_ellipsoidUncertaintySet`, `PaperLib.Optimization.ballBoxUncertaintySet`, `PaperLib.Optimization.ballBoxUncertaintySet_eq_inter`, `PaperLib.Optimization.ballBoxUncertaintySet_eq_l2BallUncertaintySet`, `PaperLib.Optimization.ballBoxUncertaintySet_eq_boxUncertaintySet`, `PaperLib.Optimization.ballBoxUncertaintySet_zero`, `PaperLib.Optimization.symmetricBudgetUncertaintySet`, `PaperLib.Optimization.symmetricBudgetUncertaintySet_eq_boxUncertaintySet`, `PaperLib.Optimization.abs_mem_budgetPolytope_of_mem_symmetricBudgetUncertaintySet`, `PaperLib.Optimization.mem_symmetricBudgetUncertaintySet_one_iff_abs`, `PaperLib.Optimization.image_abs_symmetricBudgetUncertaintySet_one`, `PaperLib.Optimization.mem_symmetricBudgetUncertaintySet_iff_div`, `PaperLib.Optimization.symmetricBudgetUncertaintySet_eq_smul_image`.

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Ben-Tal, Goryashko, Guslitzer & Nemirovski 2004](https://doi.org/10.1007/s10107-003-0454-y), *Adjustable robust solutions of uncertain linear programs*; [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*


### Static Dominance and Exact Primal--Dual Robust Counterparts

`PaperLib.Optimization.Robust.AdaptiveRobust.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/AdaptiveRobust/Duality.lean) · 24 public theorems · 2 definitions · 994 lines

Exact primal--dual reformulations and static-versus-adaptive comparisons for affinely adjustable robust linear constraints over canonical uncertainty sets in `Set (p → ℝ)`:

1. **Static dominance, box collapse, and strict adaptive gain**: zero-recourse embedding of static decisions (`PaperLib.Optimization.exists_affine_dominates_static`), collapse of static feasibility under single-coordinate sensitivities on `PaperLib.Optimization.symmetricBudgetUncertaintySet` to the full box (`PaperLib.Optimization.isStaticConstraintFeasible_symmetricBudget_single_iff_box`, `PaperLib.Optimization.isStaticConstraintFeasible_symmetricBudget_single_iff_le`), and strict worst-case objective improvement of diagonal affine decision rules over every statically feasible vector on `Fin p` (`PaperLib.Optimization.strict_adaptive_improvement_symmetricBudget`).
2. **Bounded and semi-bounded box counterparts**: polyhedral dual feasibility (`PaperLib.Optimization.IsBoxDualFeasible`), weak and strong duality and primal attainment over `PaperLib.Optimization.boxUncertaintySet` (`PaperLib.Optimization.isAffineConstraintFeasible_boxUncertaintySet_iff`, `PaperLib.Optimization.isGreatest_dotProduct_boxUncertaintySet`), semi-bounded orthant specializations (`PaperLib.Optimization.isAffineConstraintFeasible_upperBoxUncertaintySet_iff`, `PaperLib.Optimization.isAffineConstraintFeasible_lowerBoxUncertaintySet_iff`), and the `ℓ_1`-norm counterpart for symmetric `ℓ_∞` boxes (`PaperLib.Optimization.isAffineConstraintFeasible_symmetricBox_iff`).
3. **Euclidean ball and positive-definite ellipsoid counterparts**: negative-radius vacuity, `ℓ_2` support-function attainment (`PaperLib.Optimization.isGreatest_dotProduct_l2BallUncertaintySet`), and exact second-order cone counterparts over `PaperLib.Optimization.l2BallUncertaintySet` and `PaperLib.Optimization.ellipsoidUncertaintySet` (`PaperLib.Optimization.isAffineConstraintFeasible_l2BallUncertaintySet_iff`, `PaperLib.Optimization.isAffineConstraintFeasible_ellipsoidUncertaintySet_iff`).
4. **Ball--box infimal-convolution counterpart**: weak and strong infimal-convolution duality via soft-thresholding clamping (`PaperLib.Optimization.exists_ballBox_primal_dual_eq`, `PaperLib.Optimization.isAffineConstraintFeasible_ballBoxUncertaintySet_iff`), collapse to the pure-ball counterpart when `0 ≤ ρ ≤ 1` (`PaperLib.Optimization.isAffineConstraintFeasible_ballBoxUncertaintySet_iff_l2Ball_rc`), and an explicit `Fin 2` strict-conservatism check at `ρ = 5 / 4`.
5. **Symmetric budget set counterpart**: exact `(ℓ_∞, ℓ_1)` infimal-convolution counterpart over `PaperLib.Optimization.symmetricBudgetUncertaintySet` proved via Bertsimas--Sim linear programming strong duality (`PaperLib.Optimization.isAffineConstraintFeasible_symmetricBudgetUncertaintySet_iff`) and its unit-box specialization (`PaperLib.Optimization.isAffineConstraintFeasible_unitSymmetricBudget_iff`).

**Main declarations**

- **Static vs. adaptive comparison**: `PaperLib.Optimization.exists_affine_dominates_static`, `PaperLib.Optimization.isStaticConstraintFeasible_symmetricBudget_single_iff_box`, `PaperLib.Optimization.isStaticConstraintFeasible_symmetricBudget_single_iff_le`, `PaperLib.Optimization.strict_adaptive_improvement_symmetricBudget`.
- **Box and semi-bounded box counterparts**: `PaperLib.Optimization.IsBoxDualFeasible`, `PaperLib.Optimization.isBoxDualFeasible_def`, `PaperLib.Optimization.isBoxDualFeasible_iff`, `PaperLib.Optimization.isAffineConstraintFeasible_boxUncertaintySet_of_dual`, `PaperLib.Optimization.isGreatest_dotProduct_boxUncertaintySet`, `PaperLib.Optimization.isAffineConstraintFeasible_boxUncertaintySet_iff`, `PaperLib.Optimization.isAffineConstraintFeasible_upperBoxUncertaintySet_iff`, `PaperLib.Optimization.isAffineConstraintFeasible_lowerBoxUncertaintySet_iff`, `PaperLib.Optimization.isAffineConstraintFeasible_symmetricBox_iff`.
- **Ball and ellipsoid counterparts**: `PaperLib.Optimization.isAffineConstraintFeasible_l2BallUncertaintySet_of_neg`, `PaperLib.Optimization.isAffineConstraintFeasible_ellipsoidUncertaintySet_of_neg`, `PaperLib.Optimization.isGreatest_dotProduct_l2BallUncertaintySet`, `PaperLib.Optimization.isAffineConstraintFeasible_l2BallUncertaintySet_iff`, `PaperLib.Optimization.isAffineConstraintFeasible_ellipsoidUncertaintySet_iff`.
- **Ball--box infimal-convolution counterpart**: `PaperLib.Optimization.isAffineConstraintFeasible_ballBoxUncertaintySet_of_dual`, `PaperLib.Optimization.exists_ballBox_primal_dual_eq`, `PaperLib.Optimization.isAffineConstraintFeasible_ballBoxUncertaintySet_iff`, `PaperLib.Optimization.isAffineConstraintFeasible_ballBoxUncertaintySet_of_l2Ball_rc`, `PaperLib.Optimization.isAffineConstraintFeasible_ballBoxUncertaintySet_iff_l2Ball_rc`.
- **Symmetric budget counterpart**: `PaperLib.Optimization.isAffineConstraintFeasible_symmetricBudgetUncertaintySet_iff`, `PaperLib.Optimization.isAffineConstraintFeasible_unitSymmetricBudget_iff`.

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Ben-Tal, Goryashko, Guslitzer & Nemirovski 2004](https://doi.org/10.1007/s10107-003-0454-y), *Adjustable robust solutions of uncertain linear programs*; [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*


### Probabilistic Guarantees, Almost-Sure Counterparts, and Asymptotic Regularization

`PaperLib.Optimization.Robust.AdaptiveRobust.Probabilistic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/AdaptiveRobust/Probabilistic.lean) · 39 public theorems · 2 definitions · 973 lines

Probabilistic chance-constraint counterparts, sub-Gaussian Hoeffding tail guarantees, almost-sure support counterparts, and high-confidence asymptotic regularization for affinely adjustable robust linear optimization over finite decision and perturbation index types `n` and `p`:

1. **Exact Gaussian chance-constraint counterpart and ellipsoidal equivalence**: quadratic-form identification of `‖WithLp.toLp 2 (CFC.sqrt S *ᵥ q.ofLp)‖`, exact standard-Gaussian quantile characterization of `1 - ε ≤ (multivariateGaussian μ S).real {u | a ⬝ᵥ x(u) ≤ b + d ⬝ᵥ u}`, equivalence with `IsAffineConstraintFeasible (ellipsoidUncertaintySet μ S z_{1-ε})` for `S.PosDef` and `ε ∈ (0, 1 / 2]`, emptiness of the quantile ellipsoid for `ε ∈ (1 / 2, 1)`, and an explicit `Fin 2` counterexample at `ε = 3 / 4`.
2. **Hoeffding sub-Gaussian tail bounds**: sub-Gaussian moment-generating bound with parameter `‖WithLp.toLp 2 v‖ ^ 2` for inner products against independent mean-zero `[-1, 1]`-valued coordinates, exponential tail guarantees `1 - exp (-ρ ^ 2 / 2)` and `1 - ε` for ball-box and Euclidean-ball counterparts, and `1 - exp (-Γ ^ 2 / (2 * card p))` and `1 - ε` guarantees for unit-box symmetric budget counterparts.
3. **Almost-sure satisfaction under bounded and semi-bounded supports**: almost-everywhere and probability-one constraint satisfaction under `IsAffineConstraintFeasible` on an almost-sure support set `S`, as well as under primal-dual certificates for bounded boxes, upper-bounded boxes, and lower-bounded boxes.
4. **Norm-bound regularization, Chernoff quantile comparison, and asymptotic static collapse**: norm-bound reformulation of the `ℓ_2`-ball counterpart, positivity and strict Chernoff upper bound `0 < z_{1-ε} < √(2 * log (1 / ε))` on `(0, 1 / 2)`, positivity, comparison, continuity, strict decrease, and zero endpoint limits of `gaussianAdaptivityBound` and `distFreeAdaptivityBound` on `(1 / 2, 1)`, asymptotic sensitivity matching `Vᵀ *ᵥ a = d` as `ρ(ε) → +∞`, spanning-normal characterization of `V = 0`, and static collapse `z ≥ 0 ∧ V = 0` under asymptotically regularized robust non-negativity.

**Main declarations**

- **Gaussian chance constraints and ellipsoidal equivalence**: `PaperLib.Optimization.norm_cfc_sqrt_mulVec_eq_sqrt_inner`, `PaperLib.Optimization.measureReal_affineConstraint_multivariateGaussian_ge_iff`, `PaperLib.Optimization.measureReal_affineConstraint_multivariateGaussian_iff_ellipsoid`, `PaperLib.Optimization.ellipsoidUncertaintySet_quantile_eq_empty_of_gt_half`, `PaperLib.Optimization.fin2_gaussian_ellipsoid_counterexample_gt_half`.
- **Hoeffding sub-Gaussian tail guarantees**: `PaperLib.Optimization.hasSubgaussianMGF_dotProduct_of_mem_Icc_neg_one_one`, `PaperLib.Optimization.measureReal_affineConstraint_ge_of_ballBox_dual`, `PaperLib.Optimization.measureReal_affineConstraint_ge_of_l2Ball_rc`, `PaperLib.Optimization.measureReal_affineConstraint_ge_one_sub_of_ballBox_dual`, `PaperLib.Optimization.measureReal_affineConstraint_ge_one_sub_of_l2Ball_rc`, `PaperLib.Optimization.measureReal_affineConstraint_ge_of_unitSymmetricBudget_dual`, `PaperLib.Optimization.measureReal_affineConstraint_ge_one_sub_of_unitSymmetricBudget_dual`.
- **Almost-sure support satisfaction**: `PaperLib.Optimization.ae_affineConstraint_of_isAffineConstraintFeasible`, `PaperLib.Optimization.measureReal_affineConstraint_eq_one_of_isAffineConstraintFeasible`, `PaperLib.Optimization.ae_affineConstraint_of_box_dual`, `PaperLib.Optimization.measureReal_affineConstraint_eq_one_of_box_dual`, `PaperLib.Optimization.ae_affineConstraint_of_upperBox_dual`, `PaperLib.Optimization.measureReal_affineConstraint_eq_one_of_upperBox_dual`, `PaperLib.Optimization.ae_affineConstraint_of_lowerBox_dual`, `PaperLib.Optimization.measureReal_affineConstraint_eq_one_of_lowerBox_dual`.
- **Norm-bound regularization, quantile comparison, and asymptotic static collapse**: `PaperLib.Optimization.l2Ball_rc_iff_norm_le_div`, `PaperLib.Optimization.quantile_gaussianReal_pos_of_lt_half`, `PaperLib.Optimization.quantile_gaussianReal_lt_sqrt_two_log_inv`, `PaperLib.Optimization.gaussianAdaptivityBound`, `PaperLib.Optimization.gaussianAdaptivityBound_def`, `PaperLib.Optimization.distFreeAdaptivityBound`, `PaperLib.Optimization.distFreeAdaptivityBound_def`, `PaperLib.Optimization.gaussianAdaptivityBound_pos`, `PaperLib.Optimization.distFreeAdaptivityBound_pos`, `PaperLib.Optimization.distFreeAdaptivityBound_lt_gaussianAdaptivityBound`, `PaperLib.Optimization.continuousOn_gaussianAdaptivityBound`, `PaperLib.Optimization.continuousOn_distFreeAdaptivityBound`, `PaperLib.Optimization.strictAntiOn_gaussianAdaptivityBound`, `PaperLib.Optimization.strictAntiOn_distFreeAdaptivityBound`, `PaperLib.Optimization.tendsto_gaussianAdaptivityBound_nhdsLT_one`, `PaperLib.Optimization.tendsto_distFreeAdaptivityBound_nhdsLT_one`, `PaperLib.Optimization.tendsto_quantile_one_sub_nhdsGT_zero`, `PaperLib.Optimization.tendsto_sqrt_two_log_inv_nhdsGT_zero`, `PaperLib.Optimization.mulVec_transpose_eq_of_forall_radius`, `PaperLib.Optimization.matrix_eq_zero_iff_forall_eq_zero_of_span_eq_top`, `PaperLib.Optimization.nonneg_and_matrix_eq_zero_of_forall_l2Ball_nonneg`.

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*; [Ben-Tal, Goryashko, Guslitzer & Nemirovski 2004](https://doi.org/10.1007/s10107-003-0454-y), *Adjustable robust solutions of uncertain linear programs*


### Two-Stage Adaptive Robust Scenario Master and Column-and-Constraint Generation

`PaperLib.Optimization.Robust.AdaptiveRobust.ScenarioMaster` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/AdaptiveRobust/ScenarioMaster.lean) · 55 public theorems · 10 definitions · 992 lines

Flags: 1 formalization caveat

Primal Column-and-Constraint Generation (CCG) scenario master decomposition for two-stage adaptive robust optimization over finite scenario sets, together with third-level strong-duality single-level subproblem merger and outer--inner master approximation bounds:

1. **Adaptive robust objectives and CCG master formulations**: partial and full worst-case recourse functions (`PaperLib.Optimization.partialWorstRecourse`, `PaperLib.Optimization.fullWorstRecourse`), partial and full adaptive robust objectives (`PaperLib.Optimization.partialRobustObj`, `PaperLib.Optimization.adaptiveRobustObj`), epigraph CCG master feasible set, objective, and optimal value (`PaperLib.Optimization.ccgEpigraphFeasible`, `PaperLib.Optimization.ccgMasterObj`, `PaperLib.Optimization.ccgMasterOptVal`), and primal-block CCG master feasible set and objective (`PaperLib.Optimization.ccgBlockFeasible`, `PaperLib.Optimization.ccgBlockObj`).
2. **Master equivalence, monotone bounds, exactness, and finite convergence**: equivalence between minimizing the epigraph master objective and minimizing the partial robust objective (`PaperLib.Optimization.isMinOn_ccgMasterObj_iff`, `PaperLib.Optimization.ccgMasterOptVal_eq_sInf_partialRobustObj`), projection and optimal-value equivalence with the primal-block master under attained third-level recourse (`PaperLib.Optimization.image_fst_ccgBlockFeasible_eq`, `PaperLib.Optimization.isMinOn_ccgBlockObj_iff_ccgMasterObj`, `PaperLib.Optimization.exists_ccgBlockFeasible_isMinOn_iff`, `PaperLib.Optimization.sInf_ccgBlockObj_eq_ccgMasterOptVal`), scenario-subset monotonicity and lower/upper bounds (`PaperLib.Optimization.ccgEpigraphFeasible_anti`, `PaperLib.Optimization.partialWorstRecourse_mono`, `PaperLib.Optimization.partialWorstRecourse_le_fullWorstRecourse`, `PaperLib.Optimization.partialRobustObj_mono`, `PaperLib.Optimization.partialRobustObj_le_adaptiveRobustObj`, `PaperLib.Optimization.ccgMasterOptVal_mono`, `PaperLib.Optimization.ccgMasterOptVal_le_sInf_adaptiveRobustObj`, `PaperLib.Optimization.sInf_adaptiveRobustObj_le_of_mem`, `PaperLib.Optimization.sInf_adaptiveRobustObj_le_min_incumbent`), exact global optimality upon scenario repetition (`PaperLib.Optimization.ccg_exact_global_optimal_of_mem`), and finite `|I| - |K₀|`-step scenario repetition and global convergence (`PaperLib.Optimization.exists_scenario_repeat_le_card_sub`, `PaperLib.Optimization.exists_scenario_repeat_le_card`, `PaperLib.Optimization.exists_ccg_global_optimal_le_card_sub`).
3. **Tri-level conic-duality merger and outer--inner master approximation**: joint scenario-dual feasible set (`PaperLib.Optimization.mergedDualSet`), single-level maximizer characterization and attainment under attained third-level strong duality (`PaperLib.Optimization.isGreatest_mergedDual_iff`, `PaperLib.Optimization.isMaxOn_mergedDual_iff`, `PaperLib.Optimization.exists_isGreatest_mergedDual`), supremum equality under unattained zero-gap conic strong duality (`PaperLib.Optimization.sSup_mergedDual_eq_fullWorstRecourse`), outer--inner master sandwiching and `ε`-optimality (`PaperLib.Optimization.partialRobustObj_le_of_forall_le`, `PaperLib.Optimization.sInf_partialRobustObj_sandwich`, `PaperLib.Optimization.eps_optimal_partialRobustObj_of_gap_le`), an explicit two-scenario counterexample showing minimum-over-scenarios fails to upper-bound the multi-scenario master value (`PaperLib.Optimization.exists_min_scenario_lt_sInf_partialRobustObj`), and a continuous-interval strict CCG tightening benchmark (`PaperLib.Optimization.ccg_continuous_interval_strict_tightening`).

**Main declarations**

- **Objectives & master formulations**: `PaperLib.Optimization.partialWorstRecourse`, `PaperLib.Optimization.partialWorstRecourse_def`, `PaperLib.Optimization.partialWorstRecourse_apply`, `PaperLib.Optimization.le_partialWorstRecourse`, `PaperLib.Optimization.partialWorstRecourse_le_iff`, `PaperLib.Optimization.exists_mem_eq_partialWorstRecourse`, `PaperLib.Optimization.fullWorstRecourse`, `PaperLib.Optimization.fullWorstRecourse_def`, `PaperLib.Optimization.fullWorstRecourse_apply`, `PaperLib.Optimization.le_fullWorstRecourse`, `PaperLib.Optimization.fullWorstRecourse_le_iff`, `PaperLib.Optimization.exists_eq_fullWorstRecourse`, `PaperLib.Optimization.partialRobustObj`, `PaperLib.Optimization.partialRobustObj_def`, `PaperLib.Optimization.partialRobustObj_apply`, `PaperLib.Optimization.adaptiveRobustObj`, `PaperLib.Optimization.adaptiveRobustObj_def`, `PaperLib.Optimization.adaptiveRobustObj_apply`, `PaperLib.Optimization.partialRobustObj_univ_eq_adaptiveRobustObj`, `PaperLib.Optimization.ccgEpigraphFeasible`, `PaperLib.Optimization.ccgEpigraphFeasible_def`, `PaperLib.Optimization.mem_ccgEpigraphFeasible_iff`, `PaperLib.Optimization.ccgMasterObj`, `PaperLib.Optimization.ccgMasterObj_def`, `PaperLib.Optimization.ccgMasterObj_apply`, `PaperLib.Optimization.ccgMasterOptVal`, `PaperLib.Optimization.ccgMasterOptVal_def`, `PaperLib.Optimization.ccgBlockFeasible`, `PaperLib.Optimization.ccgBlockFeasible_def`, `PaperLib.Optimization.mem_ccgBlockFeasible_iff`, `PaperLib.Optimization.ccgBlockObj`, `PaperLib.Optimization.ccgBlockObj_def`, `PaperLib.Optimization.ccgBlockObj_apply`.
- **Master equivalence, bounds, exactness & finite convergence**: `PaperLib.Optimization.isMinOn_ccgMasterObj_iff`, `PaperLib.Optimization.ccgMasterOptVal_eq_sInf_partialRobustObj`, `PaperLib.Optimization.image_fst_ccgBlockFeasible_eq`, `PaperLib.Optimization.isMinOn_ccgBlockObj_iff_ccgMasterObj`, `PaperLib.Optimization.exists_ccgBlockFeasible_isMinOn_iff`, `PaperLib.Optimization.sInf_ccgBlockObj_eq_ccgMasterOptVal`, `PaperLib.Optimization.sInf_ccgBlockObj_eq_sInf_partialRobustObj`, `PaperLib.Optimization.ccgEpigraphFeasible_anti`, `PaperLib.Optimization.partialWorstRecourse_mono`, `PaperLib.Optimization.partialWorstRecourse_le_fullWorstRecourse`, `PaperLib.Optimization.partialRobustObj_mono`, `PaperLib.Optimization.partialRobustObj_le_adaptiveRobustObj`, `PaperLib.Optimization.ccgMasterOptVal_mono`, `PaperLib.Optimization.ccgMasterOptVal_le_sInf_adaptiveRobustObj`, `PaperLib.Optimization.sInf_adaptiveRobustObj_le_of_mem`, `PaperLib.Optimization.sInf_adaptiveRobustObj_le_min_incumbent`, `PaperLib.Optimization.ccg_exact_global_optimal_of_mem`, `PaperLib.Optimization.exists_scenario_repeat_le_card_sub`, `PaperLib.Optimization.exists_scenario_repeat_le_card`, `PaperLib.Optimization.exists_ccg_global_optimal_le_card_sub`.
- **Tri-level duality merger, outer--inner bounds & sharpness witnesses**: `PaperLib.Optimization.mergedDualSet`, `PaperLib.Optimization.mergedDualSet_def`, `PaperLib.Optimization.mem_mergedDualSet_iff`, `PaperLib.Optimization.isGreatest_mergedDual_iff`, `PaperLib.Optimization.isMaxOn_mergedDual_iff`, `PaperLib.Optimization.exists_isGreatest_mergedDual`, `PaperLib.Optimization.sSup_mergedDual_eq_fullWorstRecourse`, `PaperLib.Optimization.partialRobustObj_le_of_forall_le`, `PaperLib.Optimization.sInf_partialRobustObj_sandwich`, `PaperLib.Optimization.eps_optimal_partialRobustObj_of_gap_le`, `PaperLib.Optimization.exists_min_scenario_lt_sInf_partialRobustObj`, `PaperLib.Optimization.ccg_continuous_interval_strict_tightening`.

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Zeng & Zhao 2013](https://doi.org/10.1016/j.orl.2013.05.003), *Solving two-stage robust optimization problems using a column-and-constraint generation method*; [Ben-Tal, Goryashko, Guslitzer & Nemirovski 2004](https://doi.org/10.1007/s10107-003-0454-y), *Adjustable robust solutions of uncertain linear programs*


### Robust Assortment Optimization Under Ranking-Based Choice Models

`PaperLib.Optimization.Robust.AssortmentOptimization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/AssortmentOptimization.lean) · 58 public theorems · 12 definitions · 932 lines

Flags: 2 formalization caveats

This module formalizes the mathematical framework of data-driven robust assortment optimization over ranking-based discrete choice models:

1. **Historical error norms (`Optimization.ErrNormKind`, `Optimization.assortmentErrNorm`)**: $\ell_1$ and $\ell_\infty$ residual norms over observed product-assortment pairs `(m, i)` with `i ∈ past m`, establishing nonnegativity, subadditivity, absolute homogeneity, continuity, and zero-norm characterization.
2. **Assortment covers and dominance closure (`Optimization.assortmentCover`, `Optimization.IsRevenueOrdered`, `Optimization.IsDominanceClosedAssortment`, `Optimization.dominanceClosure`)**: historical coverage sets $\mathcal{M}_i$, revenue-ordered assortments, dominance-closed assortments relative to historical offerings, and the closure operator turning any assortment into a dominance-closed superset.
3. **Data-driven ambiguity sets and robust objectives (`Optimization.rankingAmbiguitySet`, `Optimization.worstCaseAssortmentRevenue`, `Optimization.bestCaseAssortmentRevenue`, `Optimization.maxRobustAssortmentValue`, `Optimization.IsStrictlyImprovingAssortment`)**: non-parametric ranking-mixture ambiguity sets within error tolerance $\eta$, convexity, closedness, compactness, attainment of worst-case and best-case expected revenues, and the exact zero-tolerance characterization of strictly improving assortments.
4. **Non-vacuity and separation witnesses on `Fin 2`**: explicit two-assortment instance separating `IsDominanceClosedAssortment` from `IsRevenueOrdered` while inhabiting the zero-tolerance ambiguity set under both norms.

**Main declarations**

- `Optimization.ErrNormKind`, `Optimization.activePastPairs`, `Optimization.assortmentErrNorm`
- `Optimization.assortmentCover`, `Optimization.IsRevenueOrdered`, `Optimization.IsDominanceClosedAssortment`, `Optimization.dominanceClosure`, `Optimization.isDominanceClosedAssortment_dominanceClosure`
- `Optimization.rankingAmbiguitySet`, `Optimization.mem_rankingAmbiguitySet_iff_norm_sub_le`, `Optimization.rankingAmbiguitySet_zero_iff`, `Optimization.convex_rankingAmbiguitySet`, `Optimization.isClosed_rankingAmbiguitySet`, `Optimization.isCompact_rankingAmbiguitySet`
- `Optimization.worstCaseAssortmentRevenue`, `Optimization.bestCaseAssortmentRevenue`, `Optimization.maxRobustAssortmentValue`, `Optimization.IsStrictlyImprovingAssortment`, `Optimization.isStrictlyImprovingAssortment_iff_of_eta_zero`, `Optimization.exists_isStrictlyImprovingAssortment_iff_of_eta_zero`
- `Optimization.assortmentOptimization_fin2_witness`

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*; [Méndez-Díaz, Miranda-Bront, Vulcano & Zabala 2012](https://doi.org/10.1016/j.dam.2012.03.003), *A branch-and-cut algorithm for the latent-class logit assortment problem*; [Agrawal, Avadhanula, Goyal & Zeevi 2019](https://doi.org/10.1287/opre.2018.1832), *MNL-Bandit: A Dynamic Learning Approach to Assortment Selection*; [Bertsimas, Brown & Caramanis 2011](https://doi.org/10.1137/080734510), *Theory and Applications of Robust Optimization*


### Tuple-Indexed Linear Reformulation and Dominance-Closure Structure for Robust Assortment

`PaperLib.Optimization.Robust.AssortmentReformulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/AssortmentReformulation.lean) · 34 public theorems · 4 definitions · 671 lines

This module formalizes the consistent-choice-tuple linear reformulation of worst-case expected revenue under ranking-based choice models (`Optimization.tupleMarginal`, `Optimization.tupleAmbiguitySet`, `Optimization.tupleObjective`, `Optimization.rankingToTupleDist`, `Optimization.worstCaseAssortmentRevenue_eq_sInf_tupleObjective`), together with graphical insertion formulas (`Optimization.nonReachableSet_insert`, `Optimization.minConsistentRevenue_insert_of_mem_nonReachableSet`), dominance-closure exchange and optimal assortment structure (`Optimization.minConsistentRevenue_le_dominanceClosure`, `Optimization.exists_isDominanceClosedAssortment_eq_maxRobust`), and support restriction (`Optimization.maxRobustAssortmentValue_eq_image_inter_biUnion`).

**Public declarations** (extracted from source; the module docstring lists none)

`tupleMarginal`, `tupleMarginal_def`, `tupleMarginal_nonneg`, `tupleAmbiguitySet`, `tupleAmbiguitySet_def`, `mem_tupleAmbiguitySet`, `mem_tupleAmbiguitySet_iff_norm_sub_le`, `tupleAmbiguitySet_zero_iff`, `convex_tupleAmbiguitySet`, `isClosed_tupleAmbiguitySet`, `isCompact_tupleAmbiguitySet`, `tupleObjective`, `tupleObjective_def`, `continuous_tupleObjective`, `rankingToTupleDist`, `rankingToTupleDist_def`, `rankingToTupleDist_apply`, `rankingToTupleDist_mem_tupleAmbiguitySet`, `tupleObjective_rankingToTupleDist_le`, `exists_ranking_mem_ambiguitySet_of_mem_tupleAmbiguitySet`, `tupleAmbiguitySet_nonempty_iff`, `worstCaseAssortmentRevenue_eq_sInf_tupleObjective`, `exists_mem_tupleAmbiguitySet_eq_worstCaseAssortmentRevenue`, `worstCaseAssortmentRevenue_mono_of_minConsistentRevenue_le`, `card_consistentChoiceTuples_le_prod`, `card_consistentChoiceTuples_le_pow`, `nonReachableSet_insert`, `minConsistentRevenue_insert_of_notMem_nonReachableSet`, `minConsistentRevenue_insert_of_mem_nonReachableSet_eq_inf'`, `minConsistentRevenue_insert_of_mem_nonReachableSet`, `minConsistentRevenue_le_insert_of_dominated`, `minConsistentRevenue_le_dominanceClosure`, `worstCaseAssortmentRevenue_le_dominanceClosure`, `exists_isDominanceClosedAssortment_eq_maxRobust`, `maxRobustAssortmentValue_eq_filter_isDominanceClosed`, `nonReachableSet_inter_biUnion`, `minConsistentRevenue_le_inter_biUnion`, `maxRobustAssortmentValue_eq_image_inter_biUnion`

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Méndez-Díaz, Miranda-Bront, Vulcano & Zabala 2012](https://doi.org/10.1016/j.dam.2012.03.003), *A branch-and-cut algorithm for the latent-class logit assortment problem*; [Agrawal, Avadhanula, Goyal & Zeevi 2019](https://doi.org/10.1287/opre.2018.1832), *MNL-Bandit: A Dynamic Learning Approach to Assortment Selection*; [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*


### Budgeted Polytopes and Bertsimas--Sim Uncertainty Sets

`PaperLib.Optimization.Robust.BudgetedUncertainty.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/BudgetedUncertainty/Basic.lean) · 31 public theorems · 6 definitions · 553 lines

Core polyhedral, geometric, topological, and linear programming duality foundations of Bertsimas--Sim budgeted polytopes and budgeted uncertainty sets over arbitrary finite index types `ι`:

1. **Budgeted polytope (`PaperLib.Optimization.budgetPolytope`)**: definition, membership, emptiness, nonemptiness, zero-budget and redundant-budget regimes, monotonicity, convexity, closedness, compactness, boundedness, and explicit $\mathcal{H}$-polyhedron representation via `TauCeti.polyhedron`.
2. **Bertsimas--Sim budgeted uncertainty set (`PaperLib.Optimization.budgetedUncertaintySet`)**: affine parametrization, membership, nonemptiness, zero-budget and full-box regimes, convexity, self-convex-hull identity, compactness, monotonicity in the budget parameter, and scalar covariance.
3. **Extreme-point linear maximization and Bertsimas--Sim LP duality**: extreme-point attainment (`PaperLib.Optimization.exists_mem_extremePoints_budgetPolytope_isGreatest`), dual feasibility (`PaperLib.Optimization.IsBertsimasSimDualFeasible`), weak duality (`PaperLib.Optimization.bertsimasSim_weak_duality`), simultaneous extreme-point / dual attainment (`PaperLib.Optimization.exists_extremePoint_and_bertsimasSimDual_eq`), and `sSup` / `sInf` strong duality (`PaperLib.Optimization.sSup_budgetPolytope_eq_sInf_bertsimasSimDual`, `PaperLib.Optimization.sSup_budgetedUncertaintySet_eq_sInf_bertsimasSimDual`).

**Main definitions**

- `PaperLib.Optimization.budgetPolytope`: the Bertsimas--Sim budgeted polytope `Δ_Γ = {δ : ι → ℝ | (∀ i, 0 ≤ δ i ≤ 1) ∧ ∑ i, δ i ≤ Γ}`.
- `PaperLib.Optimization.budgetedUncertaintySet`: the affine Bertsimas--Sim uncertainty set `U(c_lo, d, Γ) = {c_lo + d ⊙ δ | δ ∈ Δ_Γ}`.
- `PaperLib.Optimization.IsBertsimasSimDualFeasible`: LP dual feasibility predicate for Bertsimas--Sim budgeted maximization.

**Main results**

- **Budgeted polytope**: `PaperLib.Optimization.budgetPolytope_def`, `PaperLib.Optimization.mem_budgetPolytope_iff`, `PaperLib.Optimization.zero_mem_budgetPolytope_iff`, `PaperLib.Optimization.budgetPolytope_eq_empty_of_lt_zero`, `PaperLib.Optimization.budgetPolytope_nonempty_iff`, `PaperLib.Optimization.budgetPolytope_zero`, `PaperLib.Optimization.budgetPolytope_of_card_le`, `PaperLib.Optimization.budgetPolytope_mono`, `PaperLib.Optimization.convex_budgetPolytope`, `PaperLib.Optimization.isClosed_budgetPolytope`, `PaperLib.Optimization.isCompact_budgetPolytope`, `PaperLib.Optimization.isBounded_budgetPolytope`, `PaperLib.Optimization.budgetPolytope_eq_polyhedron`.
- **Bertsimas--Sim budgeted uncertainty set**: `PaperLib.Optimization.budgetedUncertaintySet_def`, `PaperLib.Optimization.mem_budgetedUncertaintySet_iff`, `PaperLib.Optimization.self_mem_budgetedUncertaintySet_of_nonneg`, `PaperLib.Optimization.budgetedUncertaintySet_nonempty_iff`, `PaperLib.Optimization.budgetedUncertaintySet_zero`, `PaperLib.Optimization.budgetedUncertaintySet_of_card_le`, `PaperLib.Optimization.convex_budgetedUncertaintySet`, `PaperLib.Optimization.convexHull_budgetedUncertaintySet_eq_self`, `PaperLib.Optimization.isCompact_budgetedUncertaintySet`, `PaperLib.Optimization.budgetedUncertaintySet_mono_budget`, `PaperLib.Optimization.image_smul_budgetedUncertaintySet`.
- **Linear maximization & Bertsimas--Sim LP duality**: `PaperLib.Optimization.exists_mem_extremePoints_budgetPolytope_isGreatest`, `PaperLib.Optimization.isBertsimasSimDualFeasible_def`, `PaperLib.Optimization.isBertsimasSimDualFeasible_iff`, `PaperLib.Optimization.bertsimasSim_weak_duality`, `PaperLib.Optimization.exists_extremePoint_and_bertsimasSimDual_eq`, `PaperLib.Optimization.sSup_budgetPolytope_eq_sInf_bertsimasSimDual`, `PaperLib.Optimization.sSup_budgetedUncertaintySet_eq_sInf_bertsimasSimDual`.

**Sources**: [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*; [Bertsimas & Sim 2003](https://doi.org/10.1007/s10107-003-0396-4), *Robust discrete optimization and network flows*; [Bertsimas, Brown & Caramanis 2011](https://doi.org/10.1137/080734510), *Theory and Applications of Robust Optimization*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Bachem & Kern 1992](https://doi.org/10.1007/978-3-642-58152-6), *Linear Programming Duality*


### Discrete Budgeted Uncertainty Reduction and Lee--Kwon Index Reduction

`PaperLib.Optimization.Robust.BudgetedUncertainty.DiscreteReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/BudgetedUncertainty/DiscreteReduction.lean) · 35 public theorems · 3 definitions · 912 lines

Discrete combinatorial subset maximization, Bertsimas--Sim threshold reformulation, and Lee--Kwon (2014) Step-2 index reduction for Bertsimas--Sim budgeted uncertainty over finite index types:

1. **Discrete subset maximization (`PaperLib.Optimization.discreteBudgetMax`)**: subset-sum max over `S.card ≤ Γ`, API, and continuous `PaperLib.Optimization.budgetPolytope` equivalence (`PaperLib.Optimization.discreteBudgetMax_eq_sSup_budgetPolytope`).
2. **Bertsimas--Sim discrete threshold identity and minimax reformulation**: `Option ι` threshold identities (`PaperLib.Optimization.discreteBudgetMax_eq_iInf_threshold`, `PaperLib.Optimization.discreteBudgetMax_mul_eq_iInf_threshold`), `EReal` reformulation (`PaperLib.Optimization.iInf_add_discreteBudgetMax_eq_iInf`), and real `sInf` corollary (`PaperLib.Optimization.sInf_add_discreteBudgetMax_eq_iInf`).
3. **Lee--Kwon (2014) Step-2 index reduction and pruning**: `PaperLib.Optimization.leeKwonIndices`, `PaperLib.Optimization.card_leeKwonIndices`, `PaperLib.Optimization.leeKwonSubproblem`, Steps 1--3 dominance, reduction (`PaperLib.Optimization.iInf_leeKwonSubproblem_eq`), and sharp pruning (`PaperLib.Optimization.iInf_leeKwonSubproblem_gt_eq_of_lt`).

**Main definitions**

- `PaperLib.Optimization.discreteBudgetMax`: maximum subset sum over subsets of cardinality at most `Γ`.
- `PaperLib.Optimization.leeKwonIndices`: reduced Lee--Kwon threshold index set.
- `PaperLib.Optimization.leeKwonSubproblem`: `EReal`-valued Lee--Kwon subproblem objective.

**Main results**

- `PaperLib.Optimization.discreteBudgetMax_def`, `PaperLib.Optimization.exists_finset_card_le_eq_discreteBudgetMax`, `PaperLib.Optimization.sum_le_discreteBudgetMax`, `PaperLib.Optimization.discreteBudgetMax_le_iff`, `PaperLib.Optimization.le_discreteBudgetMax_iff`, `PaperLib.Optimization.isGreatest_discreteBudgetMax`, `PaperLib.Optimization.discreteBudgetMax_eq_sSup`, `PaperLib.Optimization.discreteBudgetMax_zero`, `PaperLib.Optimization.discreteBudgetMax_nonneg`, `PaperLib.Optimization.discreteBudgetMax_eq_sum_of_card_le`, `PaperLib.Optimization.discreteBudgetMax_eq_sSup_budgetPolytope`, `PaperLib.Optimization.discreteBudgetMax_le_threshold`, `PaperLib.Optimization.exists_threshold_eq_discreteBudgetMax`, `PaperLib.Optimization.isLeast_threshold_discreteBudgetMax`, `PaperLib.Optimization.discreteBudgetMax_eq_iInf_threshold`, `PaperLib.Optimization.discreteBudgetMax_mul_eq_iInf_threshold`, `PaperLib.Optimization.iInf_add_discreteBudgetMax_eq_iInf`, `PaperLib.Optimization.sInf_add_discreteBudgetMax_eq_iInf`.
- `PaperLib.Optimization.leeKwonIndices_def`, `PaperLib.Optimization.mem_leeKwonIndices_iff`, `PaperLib.Optimization.last_mem_leeKwonIndices`, `PaperLib.Optimization.leeKwonIndices_nonempty`, `PaperLib.Optimization.card_leeKwonIndices`, `PaperLib.Optimization.leeKwonSubproblem_def`, `PaperLib.Optimization.leeKwonSubproblem_eq_iInf`, `PaperLib.Optimization.leeKwonSubproblem_eq_max`, `PaperLib.Optimization.leeKwonSubproblem_succ_le_of_lt_budget`, `PaperLib.Optimization.min_leeKwonSubproblem_pred_succ_le`, `PaperLib.Optimization.coe_mul_le_leeKwonSubproblem`, `PaperLib.Optimization.iInf_leeKwonIndices_eq_iInf`, `PaperLib.Optimization.iInf_fin_leeKwonSubproblem_eq`, `PaperLib.Optimization.iInf_leeKwonSubproblem_eq`, `PaperLib.Optimization.iInf_leeKwonSubproblem_gt_eq_of_lt`.

**Sources**: [Bertsimas & Sim 2003](https://doi.org/10.1007/s10107-003-0396-4), *Robust discrete optimization and network flows*; [Bougeret, Pessoa & Poss 2018](https://doi.org/10.1016/j.dam.2018.07.001), *Robust scheduling with budgeted uncertainty*; [Chassein, Goerigk, Kasperski & Zieliński 2017](https://doi.org/10.1016/j.ejor.2017.08.013), *On recoverable and two-stage robust selection problems with budgeted uncertainty*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*


### Budgeted Polytopes: Extreme Points, Enumeration, and Attainment

`PaperLib.Optimization.Robust.BudgetedUncertainty.ExtremePoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/BudgetedUncertainty/ExtremePoints.lean) · 17 public theorems · 3 definitions · 901 lines

Extreme-point structure, combinatorial enumeration, and extreme-point linear maximization over `PaperLib.Optimization.budgetPolytope` and `PaperLib.Optimization.budgetedUncertaintySet`:

1. **Extreme points, integrality, and disjoint binary decomposition**: `PaperLib.Optimization.mem_extremePoints_budgetPolytope_iff`, `PaperLib.Optimization.mem_extremePoints_budgetPolytope_iff_isBinary_of_int`, `PaperLib.Optimization.mem_extremePoints_budgetPolytope_imp_exists_disjoint_binary`, `PaperLib.Optimization.mem_budgetPolytope_of_disjoint_binary`, finiteness, counting bounds, and Krein--Milman convex-hull representations (`PaperLib.Optimization.convexHull_extremePoints_budgetPolytope`, `PaperLib.Optimization.convexHull_image_extremePoints_budgetPolytope`).
2. **Coordinatewise maximal extreme points and exact enumeration**: `PaperLib.Optimization.maximalBudgetExtremePoints`, exact counting in fractional (`PaperLib.Optimization.ncard_maximalBudgetExtremePoints_of_not_int`) and integer (`PaperLib.Optimization.ncard_maximalBudgetExtremePoints_of_nat`) budget regimes.
3. **Maximal extreme-point linear maximization**: `PaperLib.Optimization.exists_mem_maximalBudgetExtremePoints_isGreatest_of_nonneg`.

**Main definitions**

- `PaperLib.Optimization.maximalBudgetExtremePoints`: coordinatewise maximal extreme points of `PaperLib.Optimization.budgetPolytope`.

**Main results**

- `PaperLib.Optimization.mem_extremePoints_budgetPolytope_iff`, `PaperLib.Optimization.mem_extremePoints_budgetPolytope_iff_isBinary_of_int`, `PaperLib.Optimization.mem_extremePoints_budgetPolytope_imp_exists_disjoint_binary`, `PaperLib.Optimization.mem_budgetPolytope_of_disjoint_binary`, `PaperLib.Optimization.finite_extremePoints_budgetPolytope`, `PaperLib.Optimization.ncard_extremePoints_budgetPolytope_le`, `PaperLib.Optimization.ncard_extremePoints_budgetPolytope_le_of_nat`, `PaperLib.Optimization.convexHull_extremePoints_budgetPolytope`, `PaperLib.Optimization.convexHull_image_extremePoints_budgetPolytope`.
- `PaperLib.Optimization.maximalBudgetExtremePoints_def`, `PaperLib.Optimization.mem_maximalBudgetExtremePoints_iff`, `PaperLib.Optimization.card_mul_choose_pred_eq_succ_mul_choose`, `PaperLib.Optimization.maximalBudgetExtremePoints_eq_sum_eq_of_lt_card`, `PaperLib.Optimization.ncard_maximalBudgetExtremePoints_of_not_int`, `PaperLib.Optimization.maximalBudgetExtremePoints_eq_binary_sum_eq_of_nat`, `PaperLib.Optimization.ncard_maximalBudgetExtremePoints_of_nat`.
- `PaperLib.Optimization.exists_mem_maximalBudgetExtremePoints_isGreatest_of_nonneg`.

**Sources**: [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*; [El Housni & Goyal 2021](https://doi.org/10.1287/moor.2020.1082), *On the Optimality of Affine Policies for Budgeted Uncertainty Sets*; [Bougeret, Pessoa & Poss 2018](https://doi.org/10.1016/j.dam.2018.07.001), *Robust scheduling with budgeted uncertainty*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*


### Lee--Kwon Discrete Maximization Reduction for Budgeted Uncertainty

`PaperLib.Optimization.Robust.BudgetedUncertainty.MaximizationReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/BudgetedUncertainty/MaximizationReduction.lean) · 9 public theorems · 2 definitions · 360 lines

Combinatorial maximization reduction for Lee--Kwon (2014) Step-2 threshold reformulation of discrete budgeted uncertainty problems, proved under standard Lean axioms:

1. **Maximization subproblem objective and value (`PaperLib.Optimization.leeKwonMaxSubprobObj`, `PaperLib.Optimization.leeKwonMaxSubprobVal`)**: threshold-indexed surrogate objective, subtraction identity (`PaperLib.Optimization.leeKwonMaxSubprobObj_eq_sub`), terminal simplification at `k = m` (`PaperLib.Optimization.leeKwonMaxSubprobObj_last`), and set supremum `PaperLib.Optimization.leeKwonMaxSubprobVal`.
2. **Upper bound via Bertsimas--Sim weak duality**: pointwise bound (`PaperLib.Optimization.leeKwonMaxSubprobObj_le_sub_discreteBudgetMax`) and supremum bound (`PaperLib.Optimization.leeKwonMaxSubprobVal_le_sSup`).
3. **Lee--Kwon index-set attainment and exact maximization reduction**: pointwise attainment over `PaperLib.Optimization.leeKwonIndices` (`PaperLib.Optimization.exists_mem_leeKwonIndices_le_leeKwonMaxSubprobObj`) and exact supremum equivalence (`PaperLib.Optimization.sSup_sub_discreteBudgetMax_eq_sup'_leeKwonIndices`).

**Main definitions**

- `PaperLib.Optimization.leeKwonMaxSubprobObj`: threshold-indexed maximization subproblem objective.
- `PaperLib.Optimization.leeKwonMaxSubprobVal`: supremum of `leeKwonMaxSubprobObj` over a feasible set.

**Main results**

- `PaperLib.Optimization.leeKwonMaxSubprobObj_def`, `PaperLib.Optimization.leeKwonMaxSubprobObj_apply`, `PaperLib.Optimization.leeKwonMaxSubprobObj_eq_sub`, `PaperLib.Optimization.leeKwonMaxSubprobObj_last`, `PaperLib.Optimization.leeKwonMaxSubprobVal_def`.
- `PaperLib.Optimization.leeKwonMaxSubprobObj_le_sub_discreteBudgetMax`, `PaperLib.Optimization.leeKwonMaxSubprobVal_le_sSup`, `PaperLib.Optimization.exists_mem_leeKwonIndices_le_leeKwonMaxSubprobObj`, `PaperLib.Optimization.sSup_sub_discreteBudgetMax_eq_sup'_leeKwonIndices`.

**Sources**: [Bertsimas & Sim 2003](https://doi.org/10.1007/s10107-003-0396-4), *Robust discrete optimization and network flows*; [Chassein, Goerigk, Kasperski & Zieliński 2017](https://doi.org/10.1016/j.ejor.2017.08.013), *On recoverable and two-stage robust selection problems with budgeted uncertainty*; [Bougeret, Pessoa & Poss 2018](https://doi.org/10.1016/j.dam.2018.07.001), *Robust scheduling with budgeted uncertainty*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Symmetric Budgeted Polytopes and Robust Counterpart Duality

`PaperLib.Optimization.Robust.BudgetedUncertainty.Symmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/BudgetedUncertainty/Symmetric.lean) · 26 public theorems · 2 definitions · 595 lines

Symmetric Bertsimas--Sim--Pachamanova budgeted uncertainty sets and exact linear programming duality over arbitrary finite index types `ι`:

1. **Symmetric budgeted polytope (`PaperLib.Optimization.symmBudgetPolytope`)**: `{z : ι → ℝ | (∀ i, |z i| ≤ ρ) ∧ ∑ i, |z i| ≤ Γ}`, with membership, emptiness, nonemptiness, zero-radius and zero-budget regimes, monotonicity, convexity, closedness, compactness, and boundedness.
2. **Symmetric budgeted uncertainty set (`PaperLib.Optimization.symmBudgetedUncertaintySet`)**: affine parametrization `{u | ∃ z ∈ symmBudgetPolytope ι ρ Γ, ∀ i, u i = μ i + σ i * z i}`, equivalence with the normalized `|(u i - μ i) / σ i|` formulation when `0 < σ i`, convexity, compactness, and monotonicity.
3. **Symmetric budgeted robust counterpart duality**:
- Weak duality (`PaperLib.Optimization.symmBudget_weak_duality`) and simultaneous primal--dual attainment (`PaperLib.Optimization.exists_symmBudgetPolytope_and_dual_eq`) for maximizing `∑ i, c i * z i` over `symmBudgetPolytope ι ρ Γ` against `ρ * ∑ i, |y i| + Γ * ‖c - y‖`.
- Exact supremum--infimum identity (`PaperLib.Optimization.sSup_symmBudgetPolytope_eq_sInf_dual`).
- Exact robust counterpart equivalence for linear constraints under symmetric budgeted uncertainty (`PaperLib.Optimization.forall_symmBudget_linear_le_iff`, `PaperLib.Optimization.forall_symmBudget_matrix_le_iff`, and the nonnegative-multiplier LP form `PaperLib.Optimization.forall_symmBudget_linear_le_iff_nonneg_dual`).

**Main definitions**

- `PaperLib.Optimization.symmBudgetPolytope`: the symmetric budgeted polytope `B_{ρ, Γ} = {z : ι → ℝ | (∀ i, |z i| ≤ ρ) ∧ ∑ i, |z i| ≤ Γ}`.
- `PaperLib.Optimization.symmBudgetedUncertaintySet`: the affine symmetric budgeted uncertainty set `U_symm(μ, σ, ρ, Γ) = {u | ∃ z ∈ B_{ρ, Γ}, ∀ i, u i = μ i + σ i * z i}`.

**Main results**

- **Symmetric budgeted polytope**: `PaperLib.Optimization.symmBudgetPolytope_def`, `PaperLib.Optimization.mem_symmBudgetPolytope_iff`, `PaperLib.Optimization.zero_mem_symmBudgetPolytope`, `PaperLib.Optimization.zero_mem_symmBudgetPolytope_iff`, `PaperLib.Optimization.symmBudgetPolytope_eq_empty_of_lt_zero`, `PaperLib.Optimization.symmBudgetPolytope_nonempty_iff`, `PaperLib.Optimization.symmBudgetPolytope_zero_budget`, `PaperLib.Optimization.symmBudgetPolytope_zero_radius`, `PaperLib.Optimization.symmBudgetPolytope_mono`, `PaperLib.Optimization.convex_symmBudgetPolytope`, `PaperLib.Optimization.isClosed_symmBudgetPolytope`, `PaperLib.Optimization.isCompact_symmBudgetPolytope`, `PaperLib.Optimization.isBounded_symmBudgetPolytope`.
- **Symmetric budgeted uncertainty set**: `PaperLib.Optimization.symmBudgetedUncertaintySet_def`, `PaperLib.Optimization.mem_symmBudgetedUncertaintySet_iff`, `PaperLib.Optimization.symmBudgetedUncertaintySet_eq_div_of_pos`, `PaperLib.Optimization.self_mem_symmBudgetedUncertaintySet_of_nonneg`, `PaperLib.Optimization.convex_symmBudgetedUncertaintySet`, `PaperLib.Optimization.isCompact_symmBudgetedUncertaintySet`, `PaperLib.Optimization.symmBudgetedUncertaintySet_mono`.
- **Symmetric budgeted robust counterpart duality**: `PaperLib.Optimization.symmBudget_weak_duality`, `PaperLib.Optimization.exists_symmBudgetPolytope_and_dual_eq`, `PaperLib.Optimization.sSup_symmBudgetPolytope_eq_sInf_dual`, `PaperLib.Optimization.forall_symmBudget_linear_le_iff`, `PaperLib.Optimization.forall_symmBudget_matrix_le_iff`, `PaperLib.Optimization.forall_symmBudget_linear_le_iff_nonneg_dual`.

**Sources**: [Bertsimas, Pachamanova & Sim 2004](https://doi.org/10.1016/j.orl.2003.12.007), *Robust linear optimization under general norms*; [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*; [Bertsimas, Brown & Caramanis 2011](https://doi.org/10.1137/080734510), *Theory and Applications of Robust Optimization*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Ben-Tal & Nemirovski 2001](https://doi.org/10.1137/1.9780898718829), *Lectures on Modern Convex Optimization*


### Ben-Tal–den Hertog $f$-Divergence and Wasserstein Distributionally Robust Optimization

`PaperLib.Optimization.Robust.DRO.WassersteinFDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/DRO/WassersteinFDivergence.lean) · 32 public theorems · 3 definitions · 1,482 lines

Flags: 2 formalization caveats

Static robust linear constraint reformulations and distributionally robust optimization (DRO) strong duality under $f$-divergence and Kantorovich–Wasserstein ambiguity sets, proved under standard Lean axioms.

**Main declarations**

- Static constraints: `robustLinearConstraint_dualNorm_equiv`, `robustLinearConstraint_ellipsoid_equiv`, `robustLinearConstraint_polyhedron_equiv`.
- $f$-Divergence DRO: `fDivergenceFinite`, `fDivergenceFinite_nonneg`, `fenchelConjugateReal`, `fDivergenceDRO_weakDuality`, `fDivergenceDRO_strongDuality`.
- KL & CVaR: `fenchelConjugateReal_klGen` (on `InformationTheory.klGen`), `klDRO_logSumExp_duality`, `cvarGenerator`, `fenchelConjugateReal_cvarGenerator_of_le_one`, `cvarDRO_regularized_duality`, `cvarDRO_duality`.
- Wasserstein DRO & $W_1$: `wassersteinDRO_kantorovich_strongDuality`, `integral_le_of_wassersteinEDist_one_le`, `wassersteinOne_lipschitzLoss_regularization_eq`, `wassersteinOne_innerLinearLoss_regularization_eq`.

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Zhu & Fukushima 2009](https://doi.org/10.1287/opre.1080.0684), *Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management*


### Interoperability Bridge: Schrödinger Duality, Gibbs Kernels, Pushforwards, and Sinkhorn

`PaperLib.Optimization.Robust.EntropicGibbsPushforwardInterop.SchrodingerSinkhornBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/EntropicGibbsPushforwardInterop/SchrodingerSinkhornBridge.lean) · 35 public theorems · 2 definitions · 842 lines

Cross-stack interoperability layer unifying measure-theoretic entropic optimal transport (`TauCeti.entropicTransportCost`, `TauCeti.schroedingerValue`, `TauCeti.entropicDualValue`, `TauCeti.entropicGibbsFactor`, `TauCeti.entropicGibbsKernel`, `TauCeti.sinkhornDivergence`), pushforward and Lipschitz invariance (`MeasureTheory.entropicTransportCost_map_le`, `MeasureTheory.entropicTransportCost_map_eq`, `MeasureTheory.sinkhornDivergence_map_eq`), regularization monotonicity and zero-temperature convergence, and discrete matrix Gibbs–Sinkhorn Birkhoff contraction (`Matrix.sinkhornStep`, `Matrix.sinkhornPlan`, `Matrix.relEntropyDual`).

**Main declarations**

- **Gibbs factor gauge invariance & Fenchel–KL duality**:
- `entropicGibbsFactor_shiftInvariance`, `entropicGibbsFactor_add_add_of_add_eq_zero`
- `entropicDualValue_shiftInvariance`, `entropicDualValue_add_add_of_add_eq_zero`, `entropicDualValue_zero_potentials`
- `entropicDualValue_le_entropicTransportCost`, `entropicDualValue_le_toReal_entropicTransportCost_of_lintegral_ne_top`, `entropicDualValue_eq_toReal_entropicTransportCost_of_eq_withDensity`, `sSup_entropicDualValue_eq_toReal_entropicTransportCost`, `exists_ae_eq_add_const_entropicDualValue_maximizers`
- **Regularization monotonicity, optimal-plan entropy/cost, and zero-temperature limit**:
- `entropicCost_monotone_in_regularization`, `entropicTransportCost_le_add_sub_mul_klDiv`, `klDiv_antitone_of_entropicOptimal`, `lintegral_monotone_of_entropicOptimal`, `entropicGibbsKernel_monotone_in_regularization`, `entropicTransportCost_tendsto_zeroTemperature_of_continuous`
- **Schrödinger data processing & pushforward / isometry invariance**:
- `schroedingerValue_dataProcessing_le`, `schroedingerValue_map_measurableEquiv`, `entropicTransportCost_map_measurableEquiv`, `entropicTransportCost_pushforward_isometry_eq`, `sinkhornDivergence_pushforward_isometryInv`, `sinkhornDivergence_dist_sq_pushforward_isometryInv`, `sinkhornDivergence_map_isometryEquiv`
- **Discrete Gibbs–Sinkhorn contraction & Fenchel–KL duality gap bridge**:
- `gibbsKernelMatrix`, `gibbsKernelMatrix_def`, `gibbsKernelMatrix_apply`, `gibbsKernelMatrix_pos`, `gibbsKernelMatrix_projectiveDiameter_le`, `gibbsKernelMatrix_sinkhorn_contraction`, `gibbsKernelMatrix_sinkhorn_dualityGap_le`, `discreteWeightedMeasure`, `discreteWeightedMeasure_def`, `relEntropyDual_eq_entropicDualValue_discreteWeightedMeasure`
- **Non-vacuity witness**:
- `entropicGibbsPushforward_finTwo_witness`

**Sources**: [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling*; [Peyré & Cuturi 2019](https://doi.org/10.1561/2200000073), *Computational Optimal Transport with Applications to Data Sciences*; [Léonard 2014](https://doi.org/10.3934/dcds.2014.34.1533), *A survey of the Schrödinger problem and some of its connections with optimal transport*; [Sinkhorn 1964](https://doi.org/10.1214/aoms/1177703591), *A Relationship Between Arbitrary Positive Matrices and Doubly Stochastic Matrices*


### Finite Kullback–Leibler Balls, Worst-Case Expectation, and Exact Dual Attainment

`PaperLib.Optimization.Robust.KLDuality.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/KLDuality/Basic.lean) · 54 public theorems · 6 definitions · 1,339 lines

Flags: 1 formalization caveat

Foundational theory of finite-alphabet Kullback–Leibler (KL) divergence, KL ambiguity balls, worst-case linear expectations, and exact one-dimensional convex duality:

1. **Finite KL divergence (`PaperLib.Optimization.KLDuality.finKLDiv`)**: bridges real-valued distributions `ProbabilityTheory.IsProbDist` directly to `InformationTheory.klDiv` on `PMF.toMeasure` and `TauCeti.Probability.sanovRate`, establishing finite-sum formulas, Gibbs vanishing iff equality, right and joint convexity via `InformationTheory.klDiv_smul_add_smul_right_le`, continuity of `toReal`, joint lower semicontinuity via `TauCeti.lowerSemicontinuous_klDiv_probabilityMeasure`, and the strict-to-weak sublevel closure inclusion `PaperLib.Optimization.KLDuality.closure_klDiv_gt_subset_ge`.
2. **KL ambiguity balls and worst-case expectations (`PaperLib.Optimization.KLDuality.klBall`, `PaperLib.Optimization.KLDuality.klBallSup`)**: convexity, closedness, compactness, attainment, translation/scaling invariances, radius monotonicity, joint continuity on `{p | IsProbDist p} × (ι → ℝ)` for fixed `0 < r`, and convergence to the simplex supremum.
3. **One-dimensional dual minimization and strong duality (`PaperLib.Optimization.KLDuality.klDualObj`, `PaperLib.Optimization.KLDuality.klDualDeriv`, `PaperLib.Optimization.KLDuality.klDualDeriv2`)**: weak duality, strict dual convexity, unique interior dual root existence `PaperLib.Optimization.KLDuality.existsUnique_klDualOptAlpha`, strong duality, and tilted primal attainment on the sphere `D(p ‖ q⋆) = r`.
4. **Nontrivial binary witnesses**: private `Fin 2` witnesses for KL balls, strict worst-case expectation separation, and boundary singularity `⊤`.

**Main declarations**

- `PaperLib.Optimization.KLDuality.finKLDiv`, `PaperLib.Optimization.KLDuality.finKLDiv_def`, `PaperLib.Optimization.KLDuality.finKLDiv_eq_klDiv`, `PaperLib.Optimization.KLDuality.finKLDiv_eq_sanovRate`, `PaperLib.Optimization.KLDuality.finKLDiv_eq_ofReal_sum_log`, `PaperLib.Optimization.KLDuality.finKLDiv_eq_top_of_pos_zero`, `PaperLib.Optimization.KLDuality.finKLDiv_self`, `PaperLib.Optimization.KLDuality.finKLDiv_eq_zero_iff`, `PaperLib.Optimization.KLDuality.finKLDiv_convex_right`, `PaperLib.Optimization.KLDuality.continuousOn_toReal_finKLDiv_right`, `PaperLib.Optimization.KLDuality.lowerSemicontinuous_finKLDiv`, `PaperLib.Optimization.KLDuality.closure_klDiv_gt_subset_ge`.
- `PaperLib.Optimization.KLDuality.klBall`, `PaperLib.Optimization.KLDuality.klBall_def`, `PaperLib.Optimization.KLDuality.mem_klBall_iff`, `PaperLib.Optimization.KLDuality.mem_klBall_self`, `PaperLib.Optimization.KLDuality.convex_klBall`, `PaperLib.Optimization.KLDuality.isClosed_klBall`, `PaperLib.Optimization.KLDuality.isCompact_klBall`.
- `PaperLib.Optimization.KLDuality.klBallSup`, `PaperLib.Optimization.KLDuality.klBallSup_def`, `PaperLib.Optimization.KLDuality.isGreatest_klBall`, `PaperLib.Optimization.KLDuality.exists_mem_klBall_sum_eq_klBallSup`, `PaperLib.Optimization.KLDuality.sum_mul_le_klBallSup`, `PaperLib.Optimization.KLDuality.le_klBallSup`, `PaperLib.Optimization.KLDuality.klBallSup_const`, `PaperLib.Optimization.KLDuality.klBallSup_add_const`, `PaperLib.Optimization.KLDuality.klBallSup_smul_pos`, `PaperLib.Optimization.KLDuality.klBallSup_mono_radius`, `PaperLib.Optimization.KLDuality.continuous_klBallSup`, `PaperLib.Optimization.KLDuality.iSup_pos_klBallSup_eq_sup_simplex`.
- `PaperLib.Optimization.KLDuality.klDualObj`, `PaperLib.Optimization.KLDuality.klDualDeriv`, `PaperLib.Optimization.KLDuality.klDualDeriv2`, `PaperLib.Optimization.KLDuality.sum_mul_le_klDualObj`, `PaperLib.Optimization.KLDuality.klDualDeriv2_pos`, `PaperLib.Optimization.KLDuality.existsUnique_klDualOptAlpha`, `PaperLib.Optimization.KLDuality.klBallSup_eq_klDualObj`.

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hu & Hong 2012](https://openalex.org/W2562747313), *Kullback-Leibler divergence constrained distributionally robust optimization*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Ahmadi-Javid 2011](https://doi.org/10.1007/s10957-011-9968-2), *Entropic Value-at-Risk: A New Coherent Risk Measure*; [Donsker & Varadhan 1975](https://doi.org/10.1002/cpa.3160280102), *Asymptotic evaluation of certain Markov process expectations for large time, I*


### Implicit-Function Regularity, Derivative Continuity, and Boundary Blowup for KL Duality

`PaperLib.Optimization.Robust.KLDuality.Regularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/KLDuality/Regularity.lean) · 35 public theorems · 7 definitions · 1,381 lines

Flags: 3 formalization caveats

Smoothness, Fréchet differentiability, joint derivative continuity across constant-loss degeneracies, and boundary derivative blowup for the finite-alphabet KL worst-case expectation `PaperLib.Optimization.KLDuality.klBallSup` and optimal dual multiplier `PaperLib.Optimization.KLDuality.klDualOptAlpha`:

1. **Simplex radial normalization, zero-sum tangent space, and optimal dual multiplier**: `PaperLib.Optimization.KLDuality.zeroSumSubspace`, `PaperLib.Optimization.KLDuality.simplexNormalize`, and `PaperLib.Optimization.KLDuality.klDualOptAlpha` with stationarity, uniqueness, exact dual value equivalence, and affine/positive-scaling invariances.
2. **Implicit-function smoothness**: via `TauCeti.Analysis.Calculus.ImplicitFunctionTheorem` and `Mathlib.Analysis.Calculus.Implicit`, both `(p, ℓ) ↦ klDualOptAlpha p ℓ r` and `(p, ℓ) ↦ klBallSup (simplexNormalize p) ℓ r` are `C^∞`, `HasStrictFDerivAt`, and have continuous Fréchet derivatives around every positive `(p₀, ℓ₀)` with `0 < r` and `ℓ₀` nonconstant, yielding also strict differentiability of unmodified `klBallSup` on the zero-sum tangent chart `zeroSumSubspace ι × (ι → ℝ)`.
3. **Envelope differential and joint continuity across constant losses**: explicit formula `PaperLib.Optimization.KLDuality.klBallSupFDeriv`, coincidence with `fderiv` of the radial extension and `HasFDerivWithinAt` on `{p | IsProbDist p}` for all `ℓ` (constant or nonconstant), and joint continuity of `(x, p) ↦ fderiv` on `X × {p | IsProbDist p ∧ ∀ i, 0 < p i}` for any continuous family `ℓ : X → ι → ℝ` via reduction to the compact normalized loss set `PaperLib.Optimization.KLDuality.normalizedLosses`.
4. **Boundary derivative blowup witness**: on `Fin 2`, as `p = (1 - ε, ε) → (1, 0)`, the directional derivative of `p ↦ klBallSup p (fun i ↦ if i = 1 then 1 else 0) r` diverges to `+∞`.

**Main declarations**

- `PaperLib.Optimization.KLDuality.zeroSumSubspace`, `PaperLib.Optimization.KLDuality.simplexNormalize`, `PaperLib.Optimization.KLDuality.klDualOptAlpha`, `PaperLib.Optimization.KLDuality.klDualOptAlpha_spec`, `PaperLib.Optimization.KLDuality.klDualOptAlpha_eq`, `PaperLib.Optimization.KLDuality.klBallSup_eq_klDualObj_optAlpha`.
- `PaperLib.Optimization.KLDuality.exists_isOpen_contDiffOn_klDualOptAlpha`, `PaperLib.Optimization.KLDuality.hasStrictFDerivAt_klDualOptAlpha`, `PaperLib.Optimization.KLDuality.exists_isOpen_contDiffOn_klBallSup`, `PaperLib.Optimization.KLDuality.hasStrictFDerivAt_klBallSup_simplexNormalize`, `PaperLib.Optimization.KLDuality.hasStrictFDerivAt_klBallSup_tangent`.
- `PaperLib.Optimization.KLDuality.klBallSupFDeriv`, `PaperLib.Optimization.KLDuality.normalizedLosses`, `PaperLib.Optimization.KLDuality.hasFDerivAt_klBallSup_simplexNormalize`, `PaperLib.Optimization.KLDuality.fderiv_klBallSup_simplexNormalize_eq`, `PaperLib.Optimization.KLDuality.hasFDerivWithinAt_klBallSup_simplex`, `PaperLib.Optimization.KLDuality.continuousOn_fderiv_klBallSup_simplexNormalize`, `PaperLib.Optimization.KLDuality.continuousOn_fderiv_klBallSup_tangent`.
- `PaperLib.Optimization.KLDuality.hasDerivAt_klBallSup_binaryPrior`, `PaperLib.Optimization.KLDuality.tendsto_klBallSup_binaryPrior_deriv_atTop`.

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hu & Hong 2012](https://openalex.org/W2562747313), *Kullback-Leibler divergence constrained distributionally robust optimization*; [Ben-Tal, den Hertog, De Waegenaere et al. 2012](https://doi.org/10.1287/mnsc.1120.1641), *Robust Solutions of Optimization Problems Affected by Uncertain Probabilities*; [Ahmadi-Javid 2011](https://doi.org/10.1007/s10957-011-9968-2), *Entropic Value-at-Risk: A New Coherent Risk Measure*


### Tuple-Space and Compact Layered-Flow Linear Programs for Robust Nested Assortment Optimization

`PaperLib.Optimization.Robust.NestedAssortmentLP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/NestedAssortmentLP.lean) · 30 public theorems · 8 definitions · 1,340 lines

This module develops exact linear programming reformulations for worst-case and best-case expected revenue evaluation over the data-driven ranking ambiguity set `Optimization.rankingAmbiguitySet`:

1. **Tuple-space linear program (`Optimization.IsTupleLPFeasible`, `Optimization.tupleLPObj`, `Optimization.worstCaseAssortmentRevenue_eq_sInf_tupleLP`)**: exact aggregation of ranking distributions `lam : Equiv.Perm α → ℝ` onto consistent choice tuples `consistentChoiceTuples past`, valid for arbitrary finite families of nonempty historical assortments `past : ι → Finset α`, error norms `ErrNormKind`, and tolerance `eta`.
2. **Compact layered-flow linear program (`Optimization.IsNestedRelaxedFlowFeasible`, `Optimization.IsNestedCompactLPFeasible`, `Optimization.nestedCompactLPObj`, `Optimization.nestedPenalizedLPObj`)**: polynomial-size multi-stage network-flow formulation on the layered revenue-state DAG `(nestedRevenueStateVertices, nestedRevenueStateEdges)` when historical assortments `(past m)_{m : Fin M}` are strictly nested.
3. **Aggregation, path-decomposition bounds, and exact equivalences**:
- Forward aggregation (`Optimization.tupleToCompactVertexFlow`, `Optimization.tupleToCompactEdgeFlow`, `Optimization.tupleToCompact_isNestedCompactLPFeasible_and_obj`).
- Reverse path-decomposition bound (`Optimization.exists_tupleLP_le_penalized_of_relaxedFlow`).
- Exact worst-case, exact-penalty, and best-case equivalences (`Optimization.worstCaseAssortmentRevenue_eq_sInf_nestedCompactLP`, `Optimization.nestedCompactLP_eq_sInf_penalizedLP`, `Optimization.bestCaseAssortmentRevenue_eq_sSup_nestedCompactLP`).
4. **Non-vacuity and separation witnesses on `Fin 3`**: concrete two-stage nested assortment instances verifying compact-LP feasibility, exact worst-case equivalence, and separation of relaxed flows violating blocked vertices from compact-LP feasible flows.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTupleLPFeasible`, `isTupleLPFeasible_def`, `isTupleLPFeasible_iff`, `tupleLPObj`, `tupleLPObj_def`, `exists_isTupleLPFeasible_le_rankingExpectedRevenue`, `exists_mem_rankingAmbiguitySet_eq_tupleLPObj`, `forall_tupleLPObj_ge_worstCaseAssortmentRevenue`, `exists_isTupleLPFeasible_eq_worstCaseAssortmentRevenue`, `worstCaseAssortmentRevenue_eq_sInf_tupleLP`, `nestedCompactLPObj`, `nestedCompactLPObj_def`, `IsNestedRelaxedFlowFeasible`, `isNestedRelaxedFlowFeasible_def`, `isNestedRelaxedFlowFeasible_iff`, `sum_nestedRevenueStateLayer_eq_one_of_isNestedRelaxedFlowFeasible`, `g_le_one_of_isNestedRelaxedFlowFeasible`, `IsNestedCompactLPFeasible`, `isNestedCompactLPFeasible_def`, `isNestedCompactLPFeasible_iff`, `nestedPenalizedLPObj`, `nestedPenalizedLPObj_def`, `tupleToCompactVertexFlow`, `tupleToCompactVertexFlow_def`, `tupleToCompactVertexFlow_apply`, `tupleToCompactEdgeFlow`, `tupleToCompactEdgeFlow_def`, `tupleToCompactEdgeFlow_apply`, `tupleToCompact_isNestedCompactLPFeasible_and_obj`, `exists_tupleLP_le_penalized_of_relaxedFlow`, `exists_isNestedCompactLPFeasible_eq_worstCaseAssortmentRevenue`, `worstCaseAssortmentRevenue_eq_sInf_nestedCompactLP`, `exists_isNestedRelaxedFlowFeasible_penalized_eq_worstCaseAssortmentRevenue`, `nestedCompactLP_eq_sInf_penalizedLP`, `exists_isNestedCompactLPFeasible_eq_bestCaseAssortmentRevenue`, `bestCaseAssortmentRevenue_eq_sSup_nestedCompactLP`, `nestedCompactLP_fin3_positive_witness`, `nestedCompactLP_fin3_negative_witness`

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Bertsimas & Sim 2003](https://doi.org/10.1007/s10107-003-0396-4), *Robust discrete optimization and network flows*; [Méndez-Díaz, Miranda-Bront, Vulcano & Zabala 2012](https://doi.org/10.1016/j.dam.2012.03.003), *A branch-and-cut algorithm for the latent-class logit assortment problem*


### Layered Revenue-State DAG and Path-Tuple Bridge for Nested Assortment Optimization

`PaperLib.Optimization.Robust.NestedAssortmentMILP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/NestedAssortmentMILP.lean) · 27 public theorems · 7 definitions · 1,004 lines

This module develops the recursive revenue decomposition and layered revenue-state directed acyclic graph underlying compact linear and mixed-integer linear programming reformulations for data-driven robust assortment optimization under ranking-based choice models when historical assortments `(past m)_{m : Fin M}` are strictly nested (`IsNestedAssortmentFamily past`):

1. **Recursive minimum consistent revenue (`Optimization.minConsistentRevenue_nested_rec`, `Optimization.minConsistentRevenue_nested_rec_withTop`)**: explicit dynamic-programming recursion for `minConsistentRevenue r past sel (S ∩ past m)` along fresh assortment blocks `freshAssortmentBlock past m` and reachability avoidance `not_transGen_freshAssortmentBlock_of_mem_lt`.
2. **Layered revenue-state DAG (`Optimization.nestedRevenueStateVertices`, `Optimization.nestedRevenueStateEdges`, `Optimization.nestedRevenueBlockedVertices`, `Optimization.nestedRevenueStatePaths`)**: polynomial-size multi-stage state space on `Fin M × α × ℝ` tracking `(stage, chosen product, cumulative minimum revenue)` together with path flow decomposition (`Optimization.exists_nestedRevenueStatePaths_decomposition`) inherited from `Combinatorics.Digraph.exists_stagedPaths_decomposition`.
3. **Tuple-to-path embedding and path-to-tuple projection (`Optimization.tupleToStatePath`, `Optimization.statePathToTuple`)**: unblocked path embedding of consistent choice tuples (`tupleToStatePath_mem_nestedRevenueStatePaths`, `tupleToStatePath_notMem_blocked`) and inductive revenue upper bounds along unblocked paths (`minConsistentRevenue_le_statePath_stage`, `minConsistentRevenue_le_statePath_end`).

**Public declarations** (extracted from source; the module docstring lists none)

`not_transGen_freshAssortmentBlock_of_mem_lt`, `minConsistentRevenue_eq_of_mem_assortment`, `minConsistentRevenue_nested_rec_zero`, `minConsistentRevenue_nested_rec_succ`, `minConsistentRevenue_nested_rec`, `minConsistentRevenue_nested_rec_withTop`, `nestedRevenueStateLayer`, `nestedRevenueStateLayer_def`, `mem_nestedRevenueStateLayer`, `nestedRevenueStateVertices`, `nestedRevenueStateVertices_def`, `mem_nestedRevenueStateVertices`, `nestedRevenueStateEdges`, `nestedRevenueStateEdges_def`, `mem_nestedRevenueStateEdges`, `nestedRevenueBlockedVertices`, `nestedRevenueBlockedVertices_def`, `mem_nestedRevenueBlockedVertices`, `nestedRevenueStatePaths`, `nestedRevenueStatePaths_def`, `mem_nestedRevenueStatePaths`, `exists_nestedRevenueStatePaths_decomposition`, `statePathToTuple`, `statePathToTuple_def`, `statePathToTuple_apply`, `tupleToStatePath`, `tupleToStatePath_def`, `tupleToStatePath_apply`, `statePathToTuple_tupleToStatePath`, `tupleToStatePath_mem_nestedRevenueStatePaths`, `tupleToStatePath_notMem_blocked`, `statePathToTuple_mem_consistentChoiceTuples`, `minConsistentRevenue_le_statePath_stage`, `minConsistentRevenue_le_statePath_end`

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Méndez-Díaz, Miranda-Bront, Vulcano & Zabala 2012](https://doi.org/10.1016/j.dam.2012.03.003), *A branch-and-cut algorithm for the latent-class logit assortment problem*; [Bertsimas & Sim 2003](https://doi.org/10.1007/s10107-003-0396-4), *Robust discrete optimization and network flows*


### Big-M Linearization, Polynomial DAG Bounds, and Dual LP Definitions for Nested Assortment Flows

`PaperLib.Optimization.Robust.NestedAssortmentPenalty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/NestedAssortmentPenalty.lean) · 24 public theorems · 7 definitions · 730 lines

This module provides the big-M indicator penalty, blocked-vertex linearization, polynomial DAG cardinality bounds, and dual linear-programming formulations for compact reformulations of data-driven robust assortment optimization under nested historical assortments:

1. **Big-M indicator penalty and blocked-vertex linearization (`Optimization.assortmentIndicator`, `Optimization.nestedBigMPenalty`, `Optimization.nestedBigMPenalty_nonneg`, `Optimization.nestedBigMPenalty_ge_of_mem_blocked`, `Optimization.nestedBigMPenalty_eq_zero_of_notMem_blocked`, `Optimization.g_eq_zero_on_blocked_iff_linear_bounds`)**: explicit affine-in-`x` big-M penalty vanishing on unblocked state vertices and lower-bounded by `rMax` on blocked vertices, together with the exact linear bound characterization of zero flow on blocked vertices.
2. **Polynomial DAG cardinality bounds (`Optimization.card_nestedRevenueStateLayer_le`, `Optimization.card_nestedRevenueStateLayer_le_fintype`, `Optimization.card_nestedRevenueStateVertices_le`, `Optimization.card_nestedRevenueStateEdges_le`)**: closed-form `O(M |α|²)` vertex and `O(M |α|⁴)` edge bounds for the layered revenue-state DAG.
3. **Penalized layered-flow dual definitions (`Optimization.IsPenalizedFlowDualFeasible`, `Optimization.penalizedFlowDualObj`, `Optimization.IsPenalizedFlowDualZeroFeasible`, `Optimization.penalizedFlowDualZeroObj`)**: dual feasibility predicates and objectives under both general `ℓ₁`/`ℓ∞` error norms and simplified zero-tolerance (`η = 0`) models.
4. **Concrete `Fin 2` witnesses (`Optimization.nestedBigMPenalty_fin2_witness`, `Optimization.isPenalizedFlowDualZeroFeasible_fin2_witness`, `Optimization.isPenalizedFlowDualFeasible_fin2_witness`)**: explicit positive and negative witnesses for `nestedBigMPenalty`, `IsPenalizedFlowDualZeroFeasible`, and `IsPenalizedFlowDualFeasible`.

**Public declarations** (extracted from source; the module docstring lists none)

`assortmentIndicator`, `assortmentIndicator_def`, `assortmentIndicator_apply`, `mem_iff_assortmentIndicator_eq_one`, `notMem_iff_assortmentIndicator_eq_zero`, `nestedBigMPenalty`, `nestedBigMPenalty_def`, `nestedBigMPenalty_nonneg`, `nestedBigMPenalty_ge_of_mem_blocked`, `nestedBigMPenalty_eq_zero_of_notMem_blocked`, `g_eq_zero_on_blocked_iff_linear_bounds`, `card_nestedRevenueStateLayer_le`, `card_nestedRevenueStateLayer_le_fintype`, `card_nestedRevenueStateVertices_le`, `card_nestedRevenueStateEdges_le`, `IsPenalizedFlowDualFeasible`, `isPenalizedFlowDualFeasible_def`, `isPenalizedFlowDualFeasible_iff`, `penalizedFlowDualObj`, `penalizedFlowDualObj_def`, `penalizedFlowDualObj_l1`, `penalizedFlowDualObj_lInf`, `IsPenalizedFlowDualZeroFeasible`, `isPenalizedFlowDualZeroFeasible_def`, `isPenalizedFlowDualZeroFeasible_iff`, `penalizedFlowDualZeroObj`, `penalizedFlowDualZeroObj_def`, `nestedBigMPenalty_fin2_witness`, `isPenalizedFlowDualZeroFeasible_fin2_witness`, `isPenalizedFlowDualFeasible_fin2_witness`

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Bertsimas & Sim 2003](https://doi.org/10.1007/s10107-003-0396-4), *Robust discrete optimization and network flows*; [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*


### Weak and Strong Linear Programming Duality for Penalized Nested Assortment Flows

`PaperLib.Optimization.Robust.NestedFlowDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/NestedFlowDuality.lean) · 8 public theorems · 4 definitions · 791 lines

This module establishes weak and strong LP duality for the penalized layered-flow relaxation on the nested revenue-state DAG `(nestedRevenueStateVertices r past, nestedRevenueStateEdges r past)`, both for general tolerance `0 ≤ eta` (`Optimization.penalizedFlow_weak_duality`, `Optimization.exists_penalizedFlowDual_eq_primal`, `Optimization.sInf_nestedPenalizedLP_eq_sSup_dual`) and for the simplified zero-tolerance (`η = 0`) dual (`Optimization.penalizedFlowZero_weak_duality`, `Optimization.exists_penalizedFlowDualZero_eq_primal`, `Optimization.sInf_nestedPenalizedLP_zero_eq_sSup_dualZero`).

**Main declarations**

- `Optimization.penalizedFlow_weak_duality`: weak duality for `IsNestedRelaxedFlowFeasible` and `IsPenalizedFlowDualFeasible` across both `.l1` and `.lInf` residual norms.
- `Optimization.exists_penalizedFlowDual_eq_primal`: simultaneous primal-dual optimal attainment with zero duality gap for arbitrary `normKind` and `0 ≤ eta`.
- `Optimization.sInf_nestedPenalizedLP_eq_sSup_dual`: `sInf = sSup` strong duality identity.
- `Optimization.sum_last_eq_one_of_isNestedRelaxedFlowFeasible_zero`: at `η = 0`, observed terminal-stage probabilities sum to `1`.
- `Optimization.penalizedFlowZero_weak_duality`: weak duality for the simplified `(αv, β, γ)` dual.
- `Optimization.exists_penalizedFlowDualZero_eq_primal`: simultaneous attainment for the simplified zero-tolerance dual.
- `Optimization.sInf_nestedPenalizedLP_zero_eq_sSup_dualZero`: `sInf = sSup` at `η = 0`.
- `Optimization.penalizedFlowDuality_fin2_witness`: non-degenerate `Fin 2` positive and negative duality witness.

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*; [Bertsimas & Sim 2003](https://doi.org/10.1007/s10107-003-0396-4), *Robust discrete optimization and network flows*


### Standard-Form LP Encoding and Strong Duality Attainment for Penalized Nested Assortment Flows

`PaperLib.Optimization.Robust.NestedFlowForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/NestedFlowForm.lean) · 4 public theorems · 10 definitions · 1,340 lines

This module encodes the penalized layered-flow linear program on the nested revenue-state DAG `(nestedRevenueStateVertices r past, nestedRevenueStateEdges r past)` into standard LP form `min {c ⬝ᵥ y | A *ᵥ y = b, y ≥ 0}` over both `ℓ₁` and `ℓ∞` residual error norms, proving unconditional simultaneous primal-dual attainment (`Optimization.exists_penalizedFlowDual_eq_primal_l1` and `Optimization.exists_penalizedFlowDual_eq_primal_lInf`) from `Optimization.nestedPenalizedLPObj_bddBelow`.

**Main declarations**

- `Optimization.nestedPenalizedLPObj_bddBelow`: uniform lower bound on `nestedPenalizedLPObj` over all `IsNestedRelaxedFlowFeasible` flows.
- `Optimization.exists_penalizedFlowDual_eq_primal_l1`: simultaneous primal and dual optimal attainment with zero duality gap for the `ℓ₁` residual error norm.
- `Optimization.exists_penalizedFlowDual_eq_primal_lInf`: simultaneous primal and dual optimal attainment with zero duality gap for the `ℓ∞` residual error norm and tolerance `0 ≤ eta`.
- `Optimization.nestedFlowForm_fin2_witness`: unconditional `Fin 2` witness jointly instantiating both `.l1` and `.lInf` strong duality attainment at `eta = 1 / 4`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*; [Bertsimas & Sim 2003](https://doi.org/10.1007/s10107-003-0396-4), *Robust discrete optimization and network flows*


### Mixed-Integer Linear Reformulation for Nested Pareto Assortment Experimentation

`PaperLib.Optimization.Robust.NestedParetoMILP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/NestedParetoMILP.lean) · 18 public theorems · 5 definitions · 723 lines

Flags: 1 formalization caveat

This module establishes the mixed-integer linear optimization (MILP) reformulation of the Pareto assortment experimentation problem `(RO-Pareto)`: `max_{S ∈ assortmentsContaining i0} {bestCaseAssortmentRevenue S | theta ≤ worstCase S}` under nested past assortments, for both general tolerance `eta ≥ 0` (`.l1` and `.lInf`) and simplified zero-tolerance (`η = 0`), with feasibility threshold `theta ≤ maxRobustAssortmentValue`.

**Main declarations**

- `Optimization.paretoFeasibleSet`, `Optimization.paretoBestCaseValue`: Pareto feasible assortments `{S ∈ assortments | theta ≤ worstCaseAssortmentRevenue S}` and best-case supremum.
- `Optimization.IsNestedLinearBlockedBounds`, `Optimization.IsNestedParetoMILPFeasible`, `Optimization.IsNestedParetoZeroMILPFeasible`: linearized big-M blocked-vertex bounds and Pareto MILP feasibility predicates for general `eta ≥ 0` and simplified `η = 0`.
- `Optimization.exists_isNestedParetoMILPFeasible_iff`: exact feasibility threshold `theta ≤ maxRobustAssortmentValue`.
- `Optimization.exists_isNestedParetoMILPFeasible_eq_paretoBestCaseValue`, `Optimization.paretoBestCaseValue_eq_sSup_nestedParetoMILP`, `Optimization.exists_isNestedParetoZeroMILPFeasible_eq_paretoBestCaseValue`, `Optimization.paretoBestCaseValue_zero_eq_sSup_nestedParetoZeroMILP`: attainment and `sSup` equivalence for general `eta ≥ 0` and simplified `η = 0`.
- `Optimization.nestedParetoMILP_fin2_witness`: non-degenerate `Fin 2` positive and negative witness.

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Iancu & Trichakis 2014](https://doi.org/10.1287/mnsc.2013.1753), *Pareto Efficiency in Robust Optimization*; [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*


### Polynomial-Size Matrix MILP Formulation for Pareto Experimentation

`PaperLib.Optimization.Robust.NestedParetoMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/NestedParetoMatrix.lean) · 2 public theorems · 13 definitions · 1,476 lines

This module constructs an explicit finite-dimensional `Optimization.MixedBinaryLinearForm` for the Pareto experimentation problem `(RO-Pareto)` under nested past assortments, proving that it uses `n` binary variables, `≤ M * (n + 1)^4 + 3 * M * (n + 1)^2 + 4 * M * (n + 1) + 2` continuous variables, and `≤ 2 * M * (n + 1)^4 + M * (n + 1)^3 + 8 * M * (n + 1)^2 + 10 * M * (n + 1) + 2 * n + 5` linear inequality constraints `A *ᵥ w ≤ b`.

**Main declarations**

- `Optimization.exists_mixedBinaryLinearForm_paretoBestCaseValue`: explicit polynomial-size matrix MILP reformulation for `(RO-Pareto)`.
- `Optimization.nestedParetoMatrix_fin2_witness`: non-degenerate `Fin 2` witness certifying the explicit matrix MILP bounds, feasibility, attainment, and `sSup` identity.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Iancu & Trichakis 2014](https://doi.org/10.1287/mnsc.2013.1753), *Pareto Efficiency in Robust Optimization*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*


### Mixed-Integer Linear Reformulation for Nested Robust Assortment Optimization

`PaperLib.Optimization.Robust.NestedRobustMILP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/NestedRobustMILP.lean) · 22 public theorems · 12 definitions · 1,117 lines

This module establishes the mixed-integer linear optimization (MILP) reformulation of the robust assortment optimization problem `max_{S ∈ assortmentsContaining i0} worstCaseAssortmentRevenue S` under nested past assortments, for both general tolerance `eta ≥ 0` (`.l1` and `.lInf`) and simplified zero-tolerance (`η = 0`), together with an explicit polynomial-size coordinate matrix formulation `Optimization.MixedBinaryLinearForm` with `n` binary variables, `O(poly(n, M))` continuous variables, and `O(poly(n, M))` linear constraints.

**Main declarations**

- `Optimization.assortmentsContaining`, `Optimization.indicatorToAssortment`: valid assortments containing `i0` and bijection between binary indicators and assortments.
- `Optimization.IsNestedRobustMILPFeasible`, `Optimization.IsNestedRobustZeroMILPFeasible`: big-M dual MILP feasibility predicates for general `eta ≥ 0` and simplified `η = 0`.
- `Optimization.exists_isNestedRobustMILPFeasible_eq_maxRobustAssortmentValue`, `Optimization.maxRobustAssortmentValue_eq_sSup_nestedRobustMILP`: attainment and `sSup` equivalence for the general robust MILP.
- `Optimization.exists_isNestedRobustZeroMILPFeasible_eq_maxRobustAssortmentValue`, `Optimization.maxRobustAssortmentValue_zero_eq_sSup_nestedRobustZeroMILP`: attainment and `sSup` equivalence for the simplified zero-tolerance MILP.
- `Optimization.MixedBinaryLinearForm`, `Optimization.exists_mixedBinaryLinearForm_maxRobustAssortmentValue`: explicit finite-dimensional matrix MILP with `n` binary variables, `≤ 2 * M * (n + 1)^2 + 2 * M * (n + 1) + 2` continuous variables, and `≤ M * (n + 1)^4 + M * (n + 1)^2 + 5 * M * (n + 1) + 2 * n + 1` constraints.
- `Optimization.nestedRobustMILP_fin2_witness`: non-degenerate `Fin 2` positive and negative witness.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*; [Méndez-Díaz, Miranda-Bront, Vulcano & Zabala 2012](https://doi.org/10.1016/j.dam.2012.03.003), *A branch-and-cut algorithm for the latent-class logit assortment problem*; [Glover 1975](https://doi.org/10.1287/mnsc.22.4.455), *Improved Linear Integer Programming Formulations of Nonlinear Integer Problems*


### Support Functions and Tractable Robust Linear Counterparts

`PaperLib.Optimization.Robust.RobustCounterpart.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/RobustCounterpart/Basic.lean) · 34 public theorems · 2 definitions · 874 lines

Flags: 1 formalization caveat

Reusable convex-duality infrastructure for reformulating linear robust constraints `∀ ξ ∈ S, a ⬝ᵥ ξ ≤ b` via support functions `δ*(a | S) = sSup ((a ⬝ᵥ ·) '' S)` over:

1. **General sets**: `PaperLib.Optimization.RobustCounterpart.supportFun`, exact equivalence `(∀ ξ ∈ S, a ⬝ᵥ ξ ≤ b) ↔ supportFun S a ≤ b` for nonempty bounded sets, singleton-zero and zero-direction evaluations, monotonicity, subadditivity on intersections, linear-image pullback, and positive scaling.
2. **Linearly transformed `ℓ_p` norm balls** `{ξ : ι → ℝ | ‖WithLp.toLp p (L⁻¹ *ᵥ ξ)‖ ≤ ρ}` for `1 ≤ p` and `p ∈ {1, 2, ∞}`: convexity, compactness, zero-radius singleton collapse, general Hölder upper bound `a ⬝ᵥ ξ ≤ ρ * ‖WithLp.toLp q (Lᵀ *ᵥ a)‖`, and exact support functions for `p = 1`, `p = 2`, and `p = ∞`.
3. **Axis-aligned boxes** `Set.boxSet l h`: compactness, interior characterization, exact support function `δ*(a | boxSet l h) = ∑ j, (max (a j) 0 * h j + min (a j) 0 * l j)` matching `Set.boxConjugate l h a`, and linear programming reformulation via nonnegative split variables `a = u - v`.
4. **Intersections of compact convex sets** `S₁ ∩ S₂`: exact infimal-convolution support-function identity `∃ w, δ*(a | S₁ ∩ S₂) = δ*(w | S₁) + δ*(a - w | S₂)` under Slater / interior intersection qualification (via `TauCeti.exists_fenchelDual_attainment`), its specialization to intersections `transformedLpBall p L ρ ∩ Set.boxSet l h` (including the degenerate `ρ = 0` boundary case), and explicit LP/SOCP corollaries for `p = 1`, `p = 2`, and `p = ∞`.

**Main declarations**

- `PaperLib.Optimization.RobustCounterpart.supportFun`, `PaperLib.Optimization.RobustCounterpart.supportFun_le_iff`, `PaperLib.Optimization.RobustCounterpart.supportFun_singleton_zero`, `PaperLib.Optimization.RobustCounterpart.supportFun_zero_dir`, `PaperLib.Optimization.RobustCounterpart.supportFun_mono`, `PaperLib.Optimization.RobustCounterpart.supportFun_inter_le_add`, `PaperLib.Optimization.RobustCounterpart.supportFun_image_mulVec`, `PaperLib.Optimization.RobustCounterpart.supportFun_image_smul`.
- `PaperLib.Optimization.RobustCounterpart.transformedLpBall`, `PaperLib.Optimization.RobustCounterpart.convex_transformedLpBall`, `PaperLib.Optimization.RobustCounterpart.isCompact_transformedLpBall`, `PaperLib.Optimization.RobustCounterpart.transformedLpBall_zero_eq_singleton`, `PaperLib.Optimization.RobustCounterpart.dotProduct_le_of_mem_transformedLpBall`, `PaperLib.Optimization.RobustCounterpart.supportFun_transformedLpBall_one`, `PaperLib.Optimization.RobustCounterpart.supportFun_transformedLpBall_two`, `PaperLib.Optimization.RobustCounterpart.supportFun_transformedLpBall_top`.
- `PaperLib.Optimization.RobustCounterpart.isCompact_boxSet`, `PaperLib.Optimization.RobustCounterpart.mem_interior_boxSet_iff`, `PaperLib.Optimization.RobustCounterpart.supportFun_boxSet_eq_pos_neg`, `PaperLib.Optimization.RobustCounterpart.supportFun_boxSet_le_iff_exists_lp`.
- `PaperLib.Optimization.RobustCounterpart.exists_supportFun_inter_eq_add`, `PaperLib.Optimization.RobustCounterpart.supportFun_inter_le_iff_exists`, `PaperLib.Optimization.RobustCounterpart.exists_supportFun_inter_transformedLpBall_boxSet_eq_add`, `PaperLib.Optimization.RobustCounterpart.supportFun_inter_transformedLpBall_boxSet_le_iff_exists`, `PaperLib.Optimization.RobustCounterpart.supportFun_inter_transformedLpBall_one_boxSet_le_iff`, `PaperLib.Optimization.RobustCounterpart.supportFun_inter_transformedLpBall_two_boxSet_le_iff`, `PaperLib.Optimization.RobustCounterpart.supportFun_inter_transformedLpBall_top_boxSet_le_iff`.
- `PaperLib.Optimization.RobustCounterpart.exists_supportFun_inter_witness_fin2`.

**Literature-linked results**

- *theorem, close match* — Tractable dual reformulations of robust linear constraints over boxes and intersections of affine l_1, l_2, and l_infinity norm balls with box sets. (7 declarations; Ben-Tal, El Ghaoui & Nemirovski 2009)

**Sources**: [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*; [Ben-Tal & Nemirovski 1998](https://doi.org/10.1287/moor.23.4.769), *Robust Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Hybrid `ℓ₁ + ℓ∞` and Weighted-Sum `ℓ_p` Norm Balls for Robust Counterparts

`PaperLib.Optimization.Robust.RobustCounterpart.HybridNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/RobustCounterpart/HybridNorm.lean) · 17 public theorems · 2 definitions · 720 lines

Tractable Fenchel–Rockafellar dual and linear-programming reformulations for hybrid polyhedral and weighted-sum norm uncertainty sets in `PaperLib.Optimization.RobustCounterpart`:

1. **Linearly transformed `ℓ₁ + ℓ∞` hybrid balls** `transformedL1LInfBall L ρ = {ξ : ι → ℝ | ‖WithLp.toLp 1 (L⁻¹ *ᵥ ξ)‖ + ‖WithLp.toLp ∞ (L⁻¹ *ᵥ ξ)‖ ≤ ρ}`: convexity, nonemptiness, zero-radius singleton collapse, compactness, linear-image pullback, weak duality `dotProduct_le_l1LInf_dual`, exact Fenchel–Rockafellar dual attainment `exists_supportFun_l1LInfUnitBall_eq_max`, and finite linear-programming reformulation `supportFun_transformedL1LInfBall_le_iff_exists`.
2. **Intersections of `ℓ₁ + ℓ∞` balls with axis-aligned boxes** `transformedL1LInfBall L ρ ∩ Set.boxSet l h`: exact infimal-convolution support-function split `exists_supportFun_inter_transformedL1LInfBall_boxSet_eq_add` (for `0 ≤ ρ` and full-dimensional boxes containing `0`), exact split inequality equivalence `supportFun_inter_transformedL1LInfBall_boxSet_le_iff_exists`, and joint finite linear programming reformulation `supportFun_inter_transformedL1LInfBall_boxSet_le_iff_lp`.
3. **General weighted sum of `K` norm balls** `transformedWeightedSumLpBall ω p L ρ = {ξ | ∑ k : Fin K, ω k * ‖WithLp.toLp (p k) (L⁻¹ *ᵥ ξ)‖ ≤ ρ}`: membership characterization, convexity for nonnegative weights `0 ≤ ω k` and exponents `1 ≤ p k`, zero-membership for `0 ≤ ρ`, and specialization `transformedL1LInfBall_eq_weightedSum` at `K = 2`, `ω = ![1, 1]`, `p = ![1, ∞]`.
4. **Nontrivial `Fin 2` witness**: `exists_supportFun_l1LInf_witness_fin2` computing the exact support value `4/3` of `transformedL1LInfBall 1 2` on `Fin 2 → ℝ` in direction `a = ![1, 1]`.

**Main declarations (in `PaperLib.Optimization.RobustCounterpart`)**

- `transformedL1LInfBall`, `mem_transformedL1LInfBall_iff`, `convex_transformedL1LInfBall`, `zero_mem_transformedL1LInfBall`, `transformedL1LInfBall_zero_eq_singleton`, `isCompact_transformedL1LInfBall`, `transformedL1LInfBall_eq_image`, `dotProduct_le_l1LInf_dual`, `exists_supportFun_l1LInfUnitBall_eq_max`, `supportFun_transformedL1LInfBall_le_iff_exists`.
- `exists_supportFun_inter_transformedL1LInfBall_boxSet_eq_add`, `supportFun_inter_transformedL1LInfBall_boxSet_le_iff_exists`, `supportFun_inter_transformedL1LInfBall_boxSet_le_iff_lp`.
- `transformedWeightedSumLpBall`, `mem_transformedWeightedSumLpBall_iff`, `convex_transformedWeightedSumLpBall`, `zero_mem_transformedWeightedSumLpBall`, `transformedL1LInfBall_eq_weightedSum`.
- `exists_supportFun_l1LInf_witness_fin2`.

**Literature-linked results**

- *theorem, close match* — Compactness, convexity, dual norm inequality, and exact LP robust counterparts for intersections of hybrid l_1 + l_infinity balls with box sets. (6 declarations; Ben-Tal, El Ghaoui & Nemirovski 2009)

**Sources**: [Bertsimas & Sim 2004](https://doi.org/10.1287/opre.1030.0065), *The Price of Robustness*; [Ben-Tal, El Ghaoui & Nemirovski 2009](https://doi.org/10.1515/9781400831050), *Robust Optimization*


### Segment Lower Semicontinuity, Effective Domains, and Worst-Case Suprema

`PaperLib.Optimization.Robust.SegmentLscHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/SegmentLscHull.lean) · 50 public theorems · 2 definitions · 1,022 lines

Unifies segment lower semicontinuity, difference-set convexity, and closed-segment lower bounds (`Convex.IsSegmentLowerSemicontinuousOn`, `Convex.sub_self_convex`, and `Convex.IsSegmentLowerSemicontinuousOn.bddBelow_segment`) with extended-real effective domains, conical operations, properness, and epigraphs (`Convex.effectiveDomain`, `Convex.epigraph`, `Convex.IsProper`, `TauCeti.convex_setOf_ne_top`, and `TauCeti.convex_epigraph_coe_mul_iff`) under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.Robust.IsEffectiveSegmentLsc`: extended-real functions never attaining `⊥` with convex real epigraph whose finite restriction is segment lower semicontinuous on `Convex.effectiveDomain`.

**Main results**

- **Effective-domain calculus for conical sums and worst-case suprema**: `PaperLib.Optimization.Robust.effectiveDomain_add_smul`, `PaperLib.Optimization.Robust.effectiveDomain_finset_sum_ne_zero`, `PaperLib.Optimization.Robust.effectiveDomain_add_smul_robustCone_simp`, `PaperLib.Optimization.Robust.effectiveDomain_finset_sum_nonneg_filter`, `PaperLib.Optimization.Robust.isProper_finset_sum_pos_iff`, `PaperLib.Optimization.Robust.effectiveDomain_sup_of_ne_bot`, `PaperLib.Optimization.Robust.effectiveDomain_finset_sup'_of_ne_bot`, `PaperLib.Optimization.Robust.mem_effectiveDomain_iSup_iff_of_ne_bot`, `PaperLib.Optimization.Robust.effectiveDomain_iSup_subset_iInter`, `PaperLib.Optimization.Robust.bddAbove_toReal_range_of_mem_effectiveDomain_iSup`, `PaperLib.Optimization.Robust.toReal_iSup_eq_iSup_toReal_of_mem_effectiveDomain`, `PaperLib.Optimization.Robust.epigraph_iSup`.
- **Difference-set and effective-domain convexity**: `PaperLib.Optimization.Robust.convex_epigraph_add`, `PaperLib.Optimization.Robust.convex_effectiveDomain_of_convex_epigraph`, `PaperLib.Optimization.Robust.convex_sub_self_effectiveDomain`, `PaperLib.Optimization.Robust.convex_effectiveDomain_robustCone`, `PaperLib.Optimization.Robust.convex_sub_self_effectiveDomain_robustCone`, `PaperLib.Optimization.Robust.convex_effectiveDomain_iSup_of_convex_epigraph`, `PaperLib.Optimization.Robust.convex_sub_self_effectiveDomain_iSup`, `PaperLib.Optimization.Robust.convex_sub_self_iInter`.
- **Segment lower semicontinuity algebraic and lattice closure**: `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_const`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_empty`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_mono`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_add`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_const_mul_nonneg`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_const_smul_nonneg`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_finset_sum_nonneg`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_sup`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_inf`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_finset_sup'`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_iSup_of_bddAbove`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_iSup_closed`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_sSup_closed`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_robustConicalHull`, `PaperLib.Optimization.Robust.isSegmentLowerSemicontinuousOn_bddBelow_iSup_segment`, `PaperLib.Optimization.Robust.lowerSemicontinuousOn_isSegmentLowerSemicontinuousOn`.
- **Unified effective-domain segment lower semicontinuity**: `PaperLib.Optimization.Robust.isEffectiveSegmentLsc_iff`, `PaperLib.Optimization.Robust.IsEffectiveSegmentLsc.ne_bot`, `PaperLib.Optimization.Robust.IsEffectiveSegmentLsc.convex_epigraph`, `PaperLib.Optimization.Robust.IsEffectiveSegmentLsc.isSegmentLowerSemicontinuousOn`, `PaperLib.Optimization.Robust.IsEffectiveSegmentLsc.convex_effectiveDomain`, `PaperLib.Optimization.Robust.IsEffectiveSegmentLsc.bddBelow_segment`, `PaperLib.Optimization.Robust.isEffectiveSegmentLsc_const`, `PaperLib.Optimization.Robust.isEffectiveSegmentLsc_coe`, `PaperLib.Optimization.Robust.isEffectiveSegmentLsc_convex_sub_self`, `PaperLib.Optimization.Robust.isEffectiveSegmentLsc_add`, `PaperLib.Optimization.Robust.isEffectiveSegmentLsc_const_smul_pos`, `PaperLib.Optimization.Robust.IsEffectiveSegmentLsc.const_smul_nonneg`, `PaperLib.Optimization.Robust.isEffectiveSegmentLsc_robustCone`, `PaperLib.Optimization.Robust.isEffectiveSegmentLsc_iSup`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Empirical Wasserstein Distributionally Robust Optimization Duality

`PaperLib.Optimization.Robust.WassersteinDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Robust/WassersteinDuality.lean) · 25 public theorems · 3 definitions · 1,042 lines

Flags: 1 formalization caveat

Foundational duality theory for distributionally robust optimization over empirical `m`-Wasserstein ambiguity balls:

1. **Primal, inner-dual, and dual-objective definitions**: `PaperLib.Optimization.empiricalWassersteinPrimalVal`, `PaperLib.Optimization.empiricalWassersteinInnerDual`, and `PaperLib.Optimization.empiricalWassersteinDualObj`, with definitional, monotonicity, evaluation, and non-bottom (`≠ ⊥`) / infinity (`= ⊤`) APIs.
2. **Weak duality without measurability of the loss**: `PaperLib.Optimization.integral_le_empiricalWassersteinDualObj` and `PaperLib.Optimization.empiricalWassersteinPrimalVal_le_iInf_dual` for arbitrary real-valued objectives `h : Ξ → ℝ` (assuming only `Integrable h P` on the primal side, with no global measurability on `h` or the support `S`).
3. **Strong duality for positive radii**: `PaperLib.Optimization.empiricalWassersteinPrimalVal_eq_iInf_dual` for `0 < ρ`, `0 < m`, `0 < N`, and sample points in `S`, proved via two-dimensional Hahn--Banach open-convex separation (`geometric_hahn_banach_open`) and discrete coupling representation (`MeasureTheory.wassersteinEDist_finiteProbMeasure_rpow_le_of_isDiscreteCoupling`).
4. **Complementary slackness discrete primal recovery**: `PaperLib.Optimization.empiricalWasserstein_primal_recovery` showing that pointwise inner-dual maximizers satisfying complementary slackness induce an empirical probability measure attaining both the primal supremum and the dual infimum.
5. **Non-vacuity and zero-radius sharpness witnesses on `ℝ`**: private witnesses showing non-trivial primal attainment and a strict duality gap `(1 : EReal) < ⊤` when `ρ = 0` and `h = Real.exp`.

**Main declarations**

- `PaperLib.Optimization.empiricalWassersteinPrimalVal`, `PaperLib.Optimization.empiricalWassersteinInnerDual`, `PaperLib.Optimization.empiricalWassersteinDualObj`.
- `PaperLib.Optimization.le_empiricalWassersteinPrimalVal`, `PaperLib.Optimization.le_empiricalWassersteinInnerDual`, `PaperLib.Optimization.empiricalWassersteinInnerDual_mono`, `PaperLib.Optimization.empiricalWassersteinDualObj_ne_bot`.
- `PaperLib.Optimization.integral_le_empiricalWassersteinDualObj`, `PaperLib.Optimization.empiricalWassersteinPrimalVal_le_iInf_dual`.
- `PaperLib.Optimization.empiricalWassersteinPrimalVal_eq_iInf_dual`.
- `PaperLib.Optimization.empiricalWasserstein_primal_recovery`.

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mohajerin Esfahani & Kuhn 2015](https://doi.org/10.1007/s10107-017-1172-1), *Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations*; [Gao & Kleywegt 2023](https://doi.org/10.1287/moor.2022.1275), *Distributionally Robust Stochastic Optimization with Wasserstein Distance*; [Blanchet & Murthy 2019](https://doi.org/10.1287/moor.2018.0936), *Quantifying Distributional Model Risk via Optimal Transport*


