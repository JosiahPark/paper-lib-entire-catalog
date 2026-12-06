# Augmented Lagrangian

Area `PaperLib.Optimization.AugmentedLagrangian` of DeepMind's PaperLib: 13 modules, 377 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptiveConsensus` | 12 | Adaptive Convergence of Time-Varying Diagonal-Metric Consensus ADMM |
| `BarrierSchurKKT` | 39 | Barrier Subproblems, Condensed KKT Schur Reduction, and Outer Augmented Lagrangian |
| `ConsensusState` | 44 | Consensus ADMM State Space, Weighted Seminorms, and Saddle Optimality |
| `ConsensusStep` | 17 | Diagonal-Metric Consensus ADMM Step and One-Step Variational Inequalities |
| `LinearAugmentedLagrangian` | 34 | Linearly Constrained Convex Optimization, Augmented Lagrangians, and Tikhonov Regularization |
| `PrimalDualSplitting` | 66 | Fenchel–Moreau Dualization, Augmented Lagrangian Splitting, and Modified ALG2 |
| `RockafellarDual` | 72 | Hestenes–Powell and Rockafellar Augmented Lagrangian Duality |
| `SlackFormulation` | 33 | Slack-Variable Augmented Lagrangian Formulation and $C^1 \setminus C^2$ Elimination |
| `TwoLevelAdmm/Basic` | 24 | Three-Block Augmented Lagrangian, $\varepsilon$-Stationarity, and Inner ADMM $(u, v)$ Descent |
| `TwoLevelAdmm/DualBounds` | 13 | Box Projections, Completion of Squares, and Plateau Counting for Two-Level ADMM |
| `TwoLevelAdmm/InnerComplexity` | 4 | Inner Three-Block ADMM Complexity and Fixed-Penalty Sharpness |
| `TwoLevelAdmm/LicqDescent` | 17 | Lower-Triangular LICQ, Subproblem Gradients, and KKT Quadratic Descent |
| `TwoLevelAdmm/OuterComplexity` | 2 | Outer Complexity of Two-Level Bi-Level ADMM |

### Adaptive Convergence of Time-Varying Diagonal-Metric Consensus ADMM

`PaperLib.Optimization.AugmentedLagrangian.AdaptiveConsensus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/AdaptiveConsensus.lean) · 12 public theorems · 1 definitions · 767 lines

Uniform distance bounds, summability and asymptotic vanishing of successive primal--dual increments, and $\mathcal{O}(1/i)$ ergodic variational-inequality convergence rates for consensus ADMM with time-varying positive diagonal weight matrices satisfying summable multiplicative growth bounds over finite worker and coordinate index types `(J D : Type*)`, together with a constant-metric specialization and an optimality-existence sharpness counterexample.

**Main declarations**

- **Metric growth and adaptive convergence constant**: `Optimization.ConsensusADMM.metricSeminormSq_le_one_add_mul`, `Optimization.ConsensusADMM.prod_range_le_tprod_one_add`, `Optimization.ConsensusADMM.convergenceConst`, `Optimization.ConsensusADMM.convergenceConst_nonneg`, `Optimization.ConsensusADMM.convergenceConst_zero`.
- **Boundedness, vanishing increments, and $\mathcal{O}(1/i)$ ergodic rate**: `Optimization.ConsensusADMM.metricSeminormSq_sub_le_prod`, `Optimization.ConsensusADMM.summable_metricSeminormSq_step_diff`, `Optimization.ConsensusADMM.tendsto_metricSeminormSq_step_diff_zero`, `Optimization.ConsensusADMM.ergodic_vi_rate`, `Optimization.ConsensusADMM.ergodic_vi_rate_const`.
- **Sharpness counterexample**: `Optimization.ConsensusADMM.not_tendsto_metricSeminormSq_step_diff_without_optimal`.

**Sources**: [Bertsekas 1982](https://doi.org/10.1016/c2013-0-10366-2), *Constrained Optimization and Lagrange Multiplier Methods*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Xu, Figueiredo, Yuan et al. 2017](https://doi.org/10.1109/cvpr.2017.765), *Adaptive Relaxed ADMM: Convergence Theory and Practical Implementation*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [He & Yuan 2012](https://doi.org/10.1137/110836936), *On the O(1/n) Convergence Rate of the Douglas–Rachford Alternating Direction Method*


### Barrier Subproblems, Condensed KKT Schur Reduction, and Outer Augmented Lagrangian

`PaperLib.Optimization.AugmentedLagrangian.BarrierSchurKKT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/BarrierSchurKKT.lean) · 39 public theorems · 11 definitions · 931 lines

Interior-point barrier, primal-dual KKT condensation, Schur-complement Cholesky factorization, and outer Augmented Lagrangian updates complementing `PaperLib.Optimization.AugmentedLagrangian.SlackFormulation`:

1. **Box logarithmic barrier and interior KKT**: `boxLogBarrier`, `barrierLowerDual`, `barrierUpperDual`, `hasFDerivAt_add_boxLogBarrier`, `boxLogBarrierHessianEntry_pos`, `IsBoxKKT`, `IsBarrierKKT`, `exists_isBoxKKT_iff`, `exists_isBarrierKKT_iff`, and `tendsto_isBoxKKT_of_isBarrierKKT`.
2. **Primal-dual Newton condensation and `V = W` sharpness**: `sigmaDiag`, `sigmaBox`, `primalDualKKT_iff_condensed`, `primalDualKKT_V_iff_eq_diagonal`, and `exists_counterexample_primalDualKKT_V_ne_diagonal`.
3. **Schur-complement reduction, sign sharpness, `PosDef`, and `TauCeti.cholesky`**: `regularizedKKTMatrix`, `schurKKTMatrix`, `schurKKTMatrix_eq_damping`, `regularizedKKTMatrix_mulVec_iff_schur`, `schurWrongSign_iff_rhs_zero`, `exists_counterexample_schurWrongSign`, `posDef_regularizedKKTMatrix_iff`, `posDef_schurKKTMatrix_of_posDef_primal`, `posDef_regularizedKKTMatrix_of_posDef_primal`, and `existsUnique_cholesky_schurKKTMatrix`.
4. **Projected-gradient residual and outer step**: `projGradResidual`, `projGradResidual_eq_zero_iff`, `outerAugLagStep`, `outerAugLagStep_pos`, and `zeroTolStationary_kkt`.

**Public declarations** (extracted from source; the module docstring lists none)

`boxLogBarrier`, `barrierLowerDual`, `barrierUpperDual`, `barrierLowerDual_pos`, `barrierUpperDual_pos`, `hasFDerivAt_add_boxLogBarrier`, `boxLogBarrierHessianEntry_pos`, `IsBoxKKT`, `IsBarrierKKT`, `exists_isBoxKKT_iff`, `exists_isBarrierKKT_iff`, `tendsto_isBoxKKT_of_isBarrierKKT`, `exists_isBoxKKT_fin2`, `exists_not_isBoxKKT_fin2`, `exists_isBarrierKKT_fin2`, `exists_not_isBarrierKKT_fin2`, `sigmaDiag`, `sigmaDiag_pos`, `sigmaBox`, `sigmaBox_pos`, `primalDualKKT_iff_condensed`, `primalDualKKT_V_iff_eq_diagonal`, `exists_counterexample_primalDualKKT_V_ne_diagonal`, `regularizedKKTMatrix`, `schurKKTMatrix`, `schurKKTMatrix_eq_damping`, `regularizedKKTMatrix_mulVec_iff_schur`, `schurWrongSign_iff_rhs_zero`, `exists_counterexample_schurWrongSign`, `posDef_regularizedKKTMatrix_iff`, `posDef_schurKKTMatrix_of_posDef_primal`, `posDef_regularizedKKTMatrix_of_posDef_primal`, `existsUnique_cholesky_schurKKTMatrix`, `projGradResidual`, `projGradResidual_eq_zero_iff`, `outerAugLagStep`, `outerAugLagStep_pos`, `zeroTolStationary_kkt`

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Birgin & Martínez 2014](https://doi.org/10.1137/1.9781611973365), *Practical Augmented Lagrangian Methods for Constrained Optimization*; [Forsgren, Gill & Wright 2002](https://doi.org/10.1137/s0036144502414942), *Interior Methods for Nonlinear Optimization*; [Conn, Gould & Toint 1991](https://doi.org/10.1137/0728030), *A Globally Convergent Augmented Lagrangian Algorithm for Optimization with General Constraints and Simple Bounds*


### Consensus ADMM State Space, Weighted Seminorms, and Saddle Optimality

`PaperLib.Optimization.AugmentedLagrangian.ConsensusState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/ConsensusState.lean) · 44 public theorems · 11 definitions · 456 lines

Flags: 1 formalization caveat

Universe-polymorphic primal--dual state space, diagonal-weighted quadratic forms, skew-symmetric variational operator, and saddle-point optimality theory for distributed consensus optimization over finite worker and coordinate index types `(J D : Type*)`, proved under standard Lean axioms.

**Main declarations**

- **Consensus state space and ergodic averages**: `Optimization.ConsensusADMM.State`, `Optimization.ConsensusADMM.avgState`.
- **Diagonal-weighted norms and primal--dual metric seminorm**: `Optimization.ConsensusADMM.diagWeightNormSq`, `Optimization.ConsensusADMM.invDiagWeightNormSq`, `Optimization.ConsensusADMM.consensusWeightNormSq`, `Optimization.ConsensusADMM.metricSeminormSq`, `Optimization.ConsensusADMM.diagWeightNormSq_eq_dotProduct_diagonal`, `Optimization.ConsensusADMM.invDiagWeightNormSq_eq_dotProduct_diagonal`, `Optimization.ConsensusADMM.consensusWeightNormSq_eq_dotProduct_diagonal`.
- **Variational operator and skew-symmetry**: `Optimization.ConsensusADMM.totalObj`, `Optimization.ConsensusADMM.viOperator`, `Optimization.ConsensusADMM.stateInner`, `Optimization.ConsensusADMM.stateInner_viOperator_self`, `Optimization.ConsensusADMM.stateInner_sub_viOperator_eq`.
- **Saddle optimality and consensus reformulation**: `Optimization.ConsensusADMM.consensusFeasibleSet`, `Optimization.ConsensusADMM.isMinOn_consensusFeasibleSet_iff`, `Optimization.ConsensusADMM.IsSaddleOptimal`, `Optimization.ConsensusADMM.IsSaddleOptimal.vi_nonneg`, `Optimization.ConsensusADMM.IsSaddleOptimal.isMinOn_consensus`.

**Sources**: [Bertsekas 1982](https://doi.org/10.1016/c2013-0-10366-2), *Constrained Optimization and Lagrange Multiplier Methods*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [He & Yuan 2012](https://doi.org/10.1137/110836936), *On the O(1/n) Convergence Rate of the Douglas–Rachford Alternating Direction Method*; [Xu, Figueiredo, Yuan et al. 2017](https://doi.org/10.1109/cvpr.2017.765), *Adaptive Relaxed ADMM: Convergence Theory and Practical Implementation*


### Diagonal-Metric Consensus ADMM Step and One-Step Variational Inequalities

`PaperLib.Optimization.AugmentedLagrangian.ConsensusStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/ConsensusStep.lean) · 17 public theorems · 6 definitions · 510 lines

Weighted augmented Lagrangian decomposition, diagonal-metric consensus ADMM update equations, first-order subgradient optimality for general (possibly nonsmooth) convex objectives, exact one-step metric variational inequality, cross-term nonpositivity, and Fejér descent over finite worker and coordinate index types `(J D : Type*)`, proved under standard Lean axioms.

**Main declarations**

- **Weighted augmented Lagrangian and subproblem objectives**: `Optimization.ConsensusADMM.weightedAugLag`, `Optimization.ConsensusADMM.weightedAugLag_eq_completed_square`, `Optimization.ConsensusADMM.uSubproblemObj`, `Optimization.ConsensusADMM.vSubproblemObj`, `Optimization.ConsensusADMM.IsConsensusADMMStep`, `Optimization.ConsensusADMM.hatLam`, `Optimization.ConsensusADMM.tildeState`.
- **Subgradient optimality, one-step variational inequality, and Fejér descent**: `Optimization.ConsensusADMM.IsConsensusADMMStep.u_subgrad`, `Optimization.ConsensusADMM.IsConsensusADMMStep.v_subgrad`, `Optimization.ConsensusADMM.IsConsensusADMMStep.one_step_vi`, `Optimization.ConsensusADMM.IsConsensusADMMStep.one_step_vi_le`, `Optimization.ConsensusADMM.IsConsensusADMMStep.cross_term_nonpos`, `Optimization.ConsensusADMM.IsConsensusADMMStep.step_diff_le_metric_sub`.

**Sources**: [Bertsekas 1982](https://doi.org/10.1016/c2013-0-10366-2), *Constrained Optimization and Lagrange Multiplier Methods*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [He & Yuan 2012](https://doi.org/10.1137/110836936), *On the O(1/n) Convergence Rate of the Douglas–Rachford Alternating Direction Method*; [Xu, Figueiredo, Yuan et al. 2017](https://doi.org/10.1109/cvpr.2017.765), *Adaptive Relaxed ADMM: Convergence Theory and Practical Implementation*


### Linearly Constrained Convex Optimization, Augmented Lagrangians, and Tikhonov Regularization

`PaperLib.Optimization.AugmentedLagrangian.LinearAugmentedLagrangian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/LinearAugmentedLagrangian.lean) · 34 public theorems · 6 definitions · 951 lines

Flags: 1 formalization caveat

General Hilbert-space and finite-dimensional theory of linearly constrained convex optimization $\min_{x \in E} f(x)$ subject to $A x = b$ for a continuous linear operator `A : E →L[ℝ] F`, target `b : F`, objective `f : E → ℝ`, and penalty parameter `ρ : ℝ`:

1. **Core definitions & API**: `linearFeasibleSet`, `linearConstrainedMinSet`, `linearLagrangian`, `linearAugLagrangian`, and `IsLinearAugLagSaddle`, with `_def`, `_iff`, and feasibility reduction lemmas.
2. **Saddle-point structure & KKT equivalences**: feasibility, constrained optimality, invariance over `linearConstrainedMinSet` and across dual multipliers with identical `A.adjoint`, subdifferential and differentiable KKT equivalences via `TauCeti.subdifferential (innerₗ E)`, Lagrangian nonnegativity and exact penalty characterization for `0 < ρ`, augmented Lagrangian gradient formula, smooth gradient error bound via `TauCeti.HasLipschitzGrad`, composite subdifferential optimality, and Tikhonov strong convexity.
3. **Minimum-norm solution & Tikhonov regularization**: existence and uniqueness of the minimum-norm solution on `linearConstrainedMinSet`, Hilbert-space existence and uniqueness of the Tikhonov-regularized augmented Lagrangian minimizer `tikhonovAugLagMin` with quadratic growth, and finite-dimensional convergence `tikhonovAugLagMin ... ε → x*` as `ε → 0⁺`.
4. **Finite-dimensional range/kernel splitting & coercivity**: positive coercivity of `A ∘ A.adjoint` on `LinearMap.range A.toLinearMap`, and orthogonal range/kernel multiplier projection `orthogonalProjection_range_add_ker_adjoint`.
5. **Non-vacuity & sharpness witnesses**: positive and negative saddle-point witnesses on `EuclideanSpace ℝ (Fin 2)` plus a `ρ = 0` sharpness witness.

**Main declarations**

- `Optimization.linearFeasibleSet`, `Optimization.linearConstrainedMinSet`, `Optimization.linearLagrangian`, `Optimization.linearAugLagrangian`, `Optimization.IsLinearAugLagSaddle`.
- `Optimization.IsLinearAugLagSaddle.feasible`, `Optimization.IsLinearAugLagSaddle.mem_linearConstrainedMinSet`, `Optimization.IsLinearAugLagSaddle.of_mem_linearConstrainedMinSet`, `Optimization.IsLinearAugLagSaddle.of_adjoint_eq`, `Optimization.isLinearAugLagSaddle_iff_mem_subdifferential`, `Optimization.isLinearAugLagSaddle_iff_grad_eq`, `Optimization.IsLinearAugLagSaddle.linearLagrangian_sub_nonneg`, `Optimization.IsLinearAugLagSaddle.half_rho_norm_sq_le_linearAugLagrangian_sub`, `Optimization.linearAugLagrangian_isMinOn_iff_mem_linearConstrainedMinSet`, `Optimization.hasGradientAt_linearAugLagrangian`, `Optimization.norm_grad_sub_sq_le_two_mul_linearAugLagrangian_sub`, `Optimization.isMinOn_add_iff_neg_grad_mem_subdifferential`, `Optimization.strongConvexOn_linearAugLagrangian_add_tikhonov`.
- `Optimization.existsUnique_minNorm_linearConstrainedMinSet`, `Optimization.existsUnique_isMinOn_tikhonovAugLagrangian`, `Optimization.tikhonovAugLagMin`, `Optimization.tikhonovAugLagMin_spec`, `Optimization.tikhonovAugLagMin_unique`, `Optimization.half_eps_norm_sub_sq_le_tikhonovAugLagrangian_sub`, `Optimization.tendsto_tikhonovAugLagMin_zero`.
- `Optimization.exists_pos_coercive_comp_adjoint_on_range`, `Optimization.orthogonalProjection_range_add_ker_adjoint`.
- `Optimization.exists_isLinearAugLagSaddle_and_not_fin2`, `Optimization.exists_linearAugLagrangian_isMinOn_not_mem_zero_rho_fin2`.

**Sources**: [Bertsekas 1982](https://doi.org/10.1016/c2013-0-10366-2), *Constrained Optimization and Lagrange Multiplier Methods*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar 1976](https://doi.org/10.1287/moor.1.2.97), *Augmented Lagrangians and Applications of the Proximal Point Algorithm in Convex Programming*; [Hestenes 1969](https://doi.org/10.1007/bf00927673), *Multiplier and gradient methods*; [Rockafellar 1973](https://doi.org/10.1007/bf00934777), *The multiplier method of Hestenes and Powell applied to convex programming*


### Fenchel–Moreau Dualization, Augmented Lagrangian Splitting, and Modified ALG2

`PaperLib.Optimization.AugmentedLagrangian.PrimalDualSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/PrimalDualSplitting.lean) · 66 public theorems · 15 definitions · 553 lines

Flags: 1 formalization caveat

**Public declarations** (extracted from source; the module docstring lists none)

`primalLag`, `primalLag_def`, `primalLag_zero`, `dualSplitLag`, `dualSplitLag_def`, `dualSplitLag_apply_map`, `augSplitLag`, `augSplitLag_def`, `augSplitLag_zero`, `augSplitLag_apply_map`, `IsPrimalSaddle`, `isPrimalSaddle_def`, `IsDualSplitSaddle`, `isDualSplitSaddle_def`, `IsAugSplitSaddle`, `isAugSplitSaddle_def`, `primalLag_ne_bot_iff`, `primalLag_ne_top_iff`, `dualSplitLag_ne_bot_iff`, `dualSplitLag_ne_top_iff`, `augSplitLag_ne_bot_iff`, `augSplitLag_ne_top_iff`, `isPrimalSaddle_iff`, `isDualSplitSaddle_iff`, `isAugSplitSaddle_iff`, `primalLag_ne_bot`, `primalLag_ne_top`, `dualSplitLag_ne_bot`, `dualSplitLag_ne_top`, `augSplitLag_ne_bot`, `augSplitLag_ne_top`, `augSplitLag_of_eq_map`, `isPrimalSaddle_iff_kkt`, `isDualSplitSaddle_iff_kkt`, `IsDualSplitSaddle.eq_map`, `isDualSplitSaddle_iff_isAugSplitSaddle`, `IsAugSplitSaddle.eq_map`, `primalLag_eq_neg_iInf_dualSplitLag`, `isPrimalSaddle_and_eq_iff_isDualSplitSaddle`, `isPrimalSaddle_tfae` …

**Sources**: [Glowinski & Le Tallec 1989](https://doi.org/10.1137/1.9781611970838), *Augmented Lagrangian and Operator-Splitting Methods in Nonlinear Mechanics*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Gabay & Mercier 1976](https://doi.org/10.1016/0898-1221(76)90003-1), *A dual algorithm for the solution of nonlinear variational problems via finite element approximation*; [Rockafellar 1976](https://doi.org/10.1287/moor.1.2.97), *Augmented Lagrangians and Applications of the Proximal Point Algorithm in Convex Programming*


### Hestenes–Powell and Rockafellar Augmented Lagrangian Duality

`PaperLib.Optimization.AugmentedLagrangian.RockafellarDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/RockafellarDual.lean) · 72 public theorems · 4 definitions · 1,405 lines

Flags: 3 formalization caveats

Foundational non-differentiable duality theory for the Hestenes–Powell equality augmented Lagrangian and Rockafellar's quadratic-slack inequality augmented Lagrangian over an arbitrary domain `S : Set X` and real-valued objective and constraint maps `f h g : X → ℝ`:

1. **Hestenes–Powell equality augmented Lagrangian and dual**: `Optimization.hestenesAugLag`, `Optimization.hestenesDual`, quadratic penalty equivalence on the feasible set (`Optimization.isMinOn_feasible_iff_isMinOn_quadPenalty`), weak duality (`Optimization.hestenesDual_le_of_feasible`), concavity in `lam` and `rho` and monotonicity in `rho` (`Optimization.concaveOn_hestenesDual_left`, `Optimization.concaveOn_hestenesDual_right`, `Optimization.monotoneOn_hestenesDual_right`), supergradient characterization (`Optimization.isSupergradient_hestenesDual_of_isMinOn`), exact penalization under quadratic or linear-quadratic growth and on finite sets (`Optimization.hestenesDual_eq_of_quadGrowth`, `Optimization.hestenesDual_eq_of_nonneg_linQuadGrowth`, `Optimization.exists_hestenesDual_exact_of_finite`), and nonnegative-constraint dual monotonicity, supremum equality, interior CQ failure, and conditional multiplier sign (`Optimization.monotone_hestenesDual_of_nonneg`, `Optimization.sSup_hestenesDual_Ici_eq_range`, `Optimization.fderiv_eq_zero_of_eventually_nonneg`, `Optimization.nonneg_of_feasible_le_hestenesDual`, `Optimization.pos_of_feasible_le_hestenesDual`).
2. **Rockafellar inequality augmented Lagrangian and dual**: `Optimization.rockafellarAugLag`, `Optimization.rockafellarDual`, closed-form max-square representation (`Optimization.rockafellarAugLag_eq_max`), exact quadratic slack minimization (`Optimization.rockafellarAugLag_le_hestenesAugLag_slack`, `Optimization.hestenesAugLag_slack_eq_rockafellarAugLag_iff`, `Optimization.sInf_hestenesAugLag_slack_eq_rockafellarAugLag`, `Optimization.rockafellarDual_eq_hestenesDual_slack`), weak duality (`Optimization.rockafellarDual_le_of_feasible`), concavity in `lam` and monotonicity in `rho > 0` (`Optimization.concaveOn_rockafellarDual_left`, `Optimization.monotoneOn_rockafellarDual_right`), supergradient and multiplier update identities (`Optimization.isSupergradient_rockafellarDual_of_isMinOn`, `Optimization.rockafellarMultiplierUpdate_eq_max`), and finite-set exact penalization and calmness theorems (`Optimization.exists_rockafellarDual_eq_of_finite`, `Optimization.exists_rockafellarDual_pos_mul_of_finite`, `Optimization.rockafellarDual_eq_of_calmness`).
3. **Unconditional sharpness and counterexample witnesses**: `Optimization.exists_hestenesDual_strict_gap_compact_Icc`, `Optimization.exists_hestenesDual_neg_multiplier_optimal_fin_two`, and `Optimization.exists_rockafellarDual_gap_small_rho_exact_large_rho_fin_three`.

**Main declarations**

- `Optimization.hestenesAugLag`, `Optimization.hestenesDual`, `Optimization.isMinOn_feasible_iff_isMinOn_quadPenalty`, `Optimization.isMinOn_hestenesAugLag_feasible_iff`, `Optimization.isMinOn_feasible_of_isMinOn_hestenesAugLag`, `Optimization.hestenesDual_le_of_feasible`, `Optimization.concaveOn_hestenesDual`, `Optimization.concaveOn_hestenesDual_left`, `Optimization.concaveOn_hestenesDual_right`, `Optimization.monotoneOn_hestenesDual_right`, `Optimization.isSupergradient_hestenesDual_of_isMinOn`, `Optimization.hestenesDual_eq_of_quadGrowth`, `Optimization.hestenesDual_eq_of_nonneg_linQuadGrowth`, `Optimization.exists_quadGrowth_of_finite`, `Optimization.exists_hestenesDual_exact_of_finite`, `Optimization.monotone_hestenesDual_of_nonneg`, `Optimization.sSup_hestenesDual_Ici_eq_range`, `Optimization.fderiv_eq_zero_of_eventually_nonneg`, `Optimization.nonneg_of_feasible_le_hestenesDual`, `Optimization.pos_of_feasible_le_hestenesDual`.
- `Optimization.rockafellarAugLag`, `Optimization.rockafellarAugLag_eq_max`, `Optimization.rockafellarAugLag_le_hestenesAugLag_slack`, `Optimization.hestenesAugLag_slack_eq_rockafellarAugLag_iff`, `Optimization.isMinOn_hestenesAugLag_slack_iff`, `Optimization.hestenesAugLag_slack_sqrt_eq`, `Optimization.sInf_hestenesAugLag_slack_eq_rockafellarAugLag`, `Optimization.rockafellarDual`, `Optimization.rockafellarDual_eq_hestenesDual_slack`, `Optimization.rockafellarDual_le_of_feasible`, `Optimization.concaveOn_rockafellarDual_left`, `Optimization.monotoneOn_rockafellarDual_right`, `Optimization.isSupergradient_rockafellarDual_of_isMinOn`, `Optimization.isSupergradient_rockafellarDual_max_of_isMinOn`, `Optimization.rockafellarMultiplierUpdate_eq_max`, `Optimization.rockafellarMultiplierUpdate_nonneg`, `Optimization.exists_rockafellarDual_eq_of_finite`, `Optimization.exists_rockafellarDual_pos_mul_of_finite`, `Optimization.rockafellarDual_eq_of_quadGrowth`, `Optimization.rockafellarDual_eq_of_calmness`, `Optimization.rockafellarDual_eq_of_nonneg_calmness`, `Optimization.rockafellarDual_eq_of_interior_gap`.
- `Optimization.exists_hestenesDual_strict_gap_compact_Icc`, `Optimization.exists_hestenesDual_neg_multiplier_optimal_fin_two`, `Optimization.exists_rockafellarDual_gap_small_rho_exact_large_rho_fin_three`.

**Sources**: [Bertsekas 1982](https://doi.org/10.1016/c2013-0-10366-2), *Constrained Optimization and Lagrange Multiplier Methods*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Hestenes 1969](https://doi.org/10.1007/bf00927673), *Multiplier and gradient methods*; [Rockafellar 1973](https://doi.org/10.1007/bf00934777), *The multiplier method of Hestenes and Powell applied to convex programming*; [Rockafellar 1974](https://doi.org/10.1137/0312021), *Augmented Lagrange Multiplier Functions and Duality in Nonconvex Programming*; [Rockafellar 1976](https://doi.org/10.1287/moor.1.2.97), *Augmented Lagrangians and Applications of the Proximal Point Algorithm in Convex Programming*


### Slack-Variable Augmented Lagrangian Formulation and $C^1 \setminus C^2$ Elimination

`PaperLib.Optimization.AugmentedLagrangian.SlackFormulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/SlackFormulation.lean) · 33 public theorems · 10 definitions · 920 lines

This module develops the mathematical foundations of slack-variable Augmented Lagrangian formulations for box- and inequality-constrained nonlinear programs on coordinate spaces `ι → ℝ`:

1. **Box clamping projection**: `AugmentedLagrangian.clampBox` onto `Set.Icc l b`, its coordinatewise `clampBox_def` / `clampBox_apply` / `clampBox_mem_Icc` / `clampBox_eq_self` API, Euclidean variational inequality characterization `eq_clampBox_iff`, and minimum squared distance characterization `isMinOn_dotProduct_sub_sq_iff`.
2. **Slack-equality NLP reformulation**: exact feasibility, global optimality (`IsMinOn`), and local optimality (`IsLocalMinOn`) equivalence between two-sided inequality-constrained NLPs `u ∈ Set.Icc uMin uMax ∧ c u ∈ Set.Icc sMin sMax` and slack-equality NLPs `u ∈ Set.Icc uMin uMax ∧ s ∈ Set.Icc sMin sMax ∧ c u - s = 0`, together with the asymmetric upper-bound equivalence under `0 ≤ h u` on `Set.Icc uMin uMax` and a `Fin 2` witness showing strict inclusion when `h` takes negative values.
3. **Augmented Lagrangian and Rockafellar–Bertsekas $C^1 \setminus C^2$ elimination**: `AugmentedLagrangian.augLagObjective`, $C^n$ regularity, unique closed-form slack minimizer `AugmentedLagrangian.optimalSlack`, eliminated objective `AugmentedLagrangian.eliminatedAugLag`, and a concrete `Fin 1 → ℝ` $C^1 \setminus C^2$ sharpness witness.
4. **First- and second-order callbacks and positive diagonal scaling**: exact joint Fréchet derivative of `augLagObjective` in `(u, s)`, exact `2 × 2` block Hessian `AugmentedLagrangian.augLagBlockHessian` and Gauss–Newton approximation `AugmentedLagrangian.gaussNewtonBlockHessian`, symmetry and agreement lemmas, and positive diagonal scaling invariance of feasible sets and minimizers.

**Main declarations**

- `AugmentedLagrangian.clampBox`, `AugmentedLagrangian.clampBox_def`, `AugmentedLagrangian.clampBox_apply`, `AugmentedLagrangian.clampBox_mem_Icc`, `AugmentedLagrangian.clampBox_eq_self`, `AugmentedLagrangian.eq_clampBox_iff`, `AugmentedLagrangian.isMinOn_dotProduct_sub_sq_iff`.
- `AugmentedLagrangian.twoSidedFeasibleSet`, `AugmentedLagrangian.slackFeasibleSet`, `AugmentedLagrangian.image_fst_slackFeasibleSet`, `AugmentedLagrangian.isMinOn_twoSidedFeasibleSet_iff`, `AugmentedLagrangian.isLocalMinOn_twoSidedFeasibleSet_iff`, `AugmentedLagrangian.mem_asymIneq_iff_exists_nonneg_slack`, `AugmentedLagrangian.exists_strict_ssubset_nonneg_slack_fin2`.
- `AugmentedLagrangian.augLagObjective`, `AugmentedLagrangian.augLagObjective_def`, `AugmentedLagrangian.augLagObjective_of_eq`, `AugmentedLagrangian.contDiff_augLagObjective`, `AugmentedLagrangian.optimalSlack`, `AugmentedLagrangian.isMinOn_augLagObjective_iff`, `AugmentedLagrangian.eliminatedAugLag`, `AugmentedLagrangian.exists_contDiff_one_not_differentiableAt_fderiv_eliminatedAugLag`.
- `AugmentedLagrangian.hasFDerivAt_augLagObjective`, `AugmentedLagrangian.augLagBlockHessian`, `AugmentedLagrangian.gaussNewtonBlockHessian`, `AugmentedLagrangian.isSymm_augLagBlockHessian`, `AugmentedLagrangian.augLagBlockHessian_eq_gaussNewtonBlockHessian`, `AugmentedLagrangian.scaledFeasibleSet_eq`, `AugmentedLagrangian.isMinOn_scaled_iff`, `AugmentedLagrangian.isLocalMinOn_scaled_iff`.

**Sources**: [Birgin & Martínez 2014](https://doi.org/10.1137/1.9781611973365), *Practical Augmented Lagrangian Methods for Constrained Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Conn, Gould & Toint 1991](https://doi.org/10.1137/0728030), *A Globally Convergent Augmented Lagrangian Algorithm for Optimization with General Constraints and Simple Bounds*; [Rockafellar 1973](https://doi.org/10.1007/bf00934777), *The multiplier method of Hestenes and Powell applied to convex programming*


### Three-Block Augmented Lagrangian, $\varepsilon$-Stationarity, and Inner ADMM $(u, v)$ Descent

`PaperLib.Optimization.AugmentedLagrangian.TwoLevelAdmm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/TwoLevelAdmm/Basic.lean) · 24 public theorems · 5 definitions · 521 lines

Universe-polymorphic Hilbert-space foundations for the slack three-block Augmented Lagrangian formulation of linearly coupled nonconvex problems $$\min \{ C(x) \mid x \in X,\; y \in Y,\; A x + B y = 0 \}$$ over real normed and Hilbert spaces $E_x$, $E_y$, and $H$, verified under standard Lean axioms:

1. **Three-block Augmented Lagrangian and $\varepsilon$-stationarity**: `AugmentedLagrangian.threeBlockAugLag`, original-problem $\varepsilon$-stationarity `AugmentedLagrangian.IsTwoBlockEpsStationary` via `VariationalAnalysis.innerLimitingNormalCone`, fixed-$(w, \theta)$ slack-subproblem $\varepsilon$-stationarity `AugmentedLagrangian.IsThreeBlockAugLagEpsStationary`, explicit `HasGradientAt` characterizations and tolerance monotonicity, and the bridge lemmas `AugmentedLagrangian.isTwoBlockEpsStationary_of_threeBlock` and `AugmentedLagrangian.isTwoBlockEpsStationary_of_threeBlock_half`.
2. **Closed-form inner ADMM $(u, v)$ updates and net descent**: closed-form slack update `AugmentedLagrangian.uUpdate` and dual multiplier update `AugmentedLagrangian.vUpdate`, first-order optimality `AugmentedLagrangian.uUpdate_stationarity`, exact quadratic expansion `AugmentedLagrangian.threeBlockAugLag_uUpdate_sub_eq` and global optimality `AugmentedLagrangian.isMinOn_threeBlockAugLag_uUpdate`, exact dual invariant `AugmentedLagrangian.add_smul_uUpdate_add_vUpdate`, dual difference identity `AugmentedLagrangian.vUpdate_sub_eq_neg_smul_uUpdate_sub`, and exact net $(u, v)$ descent `AugmentedLagrangian.threeBlockAugLag_uv_descent_eq` and `AugmentedLagrangian.threeBlockAugLag_uv_descent_eq_of_eq_two_mul`.

**Main declarations**

- `AugmentedLagrangian.threeBlockAugLag`, `AugmentedLagrangian.threeBlockAugLag_def`, `AugmentedLagrangian.threeBlockAugLag_apply`, `AugmentedLagrangian.threeBlockAugLag_eq_add_of_eq`.
- `AugmentedLagrangian.IsTwoBlockEpsStationary`, `AugmentedLagrangian.isTwoBlockEpsStationary_def`, `AugmentedLagrangian.isTwoBlockEpsStationary_iff`, `AugmentedLagrangian.isTwoBlockEpsStationary_iff_hasGradientAt`, `AugmentedLagrangian.isTwoBlockEpsStationary_mono`.
- `AugmentedLagrangian.IsThreeBlockAugLagEpsStationary`, `AugmentedLagrangian.isThreeBlockAugLagEpsStationary_def`, `AugmentedLagrangian.isThreeBlockAugLagEpsStationary_iff`, `AugmentedLagrangian.isThreeBlockAugLagEpsStationary_iff_hasGradientAt`, `AugmentedLagrangian.isThreeBlockAugLagEpsStationary_mono`.
- `AugmentedLagrangian.isTwoBlockEpsStationary_of_threeBlock`, `AugmentedLagrangian.isTwoBlockEpsStationary_of_threeBlock_half`.
- `AugmentedLagrangian.uUpdate`, `AugmentedLagrangian.uUpdate_def`, `AugmentedLagrangian.uUpdate_apply`, `AugmentedLagrangian.vUpdate`, `AugmentedLagrangian.vUpdate_def`, `AugmentedLagrangian.vUpdate_apply`.
- `AugmentedLagrangian.uUpdate_stationarity`, `AugmentedLagrangian.threeBlockAugLag_uUpdate_sub_eq`, `AugmentedLagrangian.isMinOn_threeBlockAugLag_uUpdate`, `AugmentedLagrangian.add_smul_uUpdate_add_vUpdate`, `AugmentedLagrangian.vUpdate_sub_eq_neg_smul_uUpdate_sub`, `AugmentedLagrangian.threeBlockAugLag_uv_descent_eq`, `AugmentedLagrangian.threeBlockAugLag_uv_descent_eq_of_eq_two_mul`.

**Sources**: [Birgin & Martínez 2014](https://doi.org/10.1137/1.9781611973365), *Practical Augmented Lagrangian Methods for Constrained Optimization*; [Bertsekas 1982](https://doi.org/10.1016/c2013-0-10366-2), *Constrained Optimization and Lagrange Multiplier Methods*; [Sun & Sun 2021](https://doi.org/10.1109/tpwrs.2021.3073116), *A Two-Level ADMM Algorithm for AC OPF With Global Convergence Guarantees*; [Wang, Yin & Zeng 2018](https://doi.org/10.1007/s10915-018-0757-z), *Global Convergence of ADMM in Nonconvex Nonsmooth Optimization*; [Hong, Luo & Razaviyayn 2016](https://doi.org/10.1137/140990309), *Convergence Analysis of Alternating Direction Method of Multipliers for a Family of Nonconvex Problems*


### Box Projections, Completion of Squares, and Plateau Counting for Two-Level ADMM

`PaperLib.Optimization.AugmentedLagrangian.TwoLevelAdmm.DualBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/TwoLevelAdmm/DualBounds.lean) · 13 public theorems · 1 definitions · 368 lines

Supporting Euclidean and Hilbert-space primitives for two-level ADMM complexity:

1. **Euclidean box projection**: `AugmentedLagrangian.clampBoxLp` on `EuclideanSpace ℝ ι` lifting `AugmentedLagrangian.clampBox`, with `clampBoxLp_def`, `clampBoxLp_apply`, `clampBoxLp_mem_Icc`, `clampBoxLp_eq_self`, `norm_clampBoxLp_le_of_le`, and `norm_clampBoxLp_le_max`.
2. **Completion of squares and uniform dual/energy bounds**: exact quadratic completion `AugmentedLagrangian.threeBlockAugLag_eq_completion_sq`, uniform lower bound `AugmentedLagrangian.threeBlockAugLag_ge_sub_sq_div`, feasible initialization identity `AugmentedLagrangian.threeBlockAugLag_feasible_zero_eq`, $O(1/\sqrt{\theta})$ slack bound `AugmentedLagrangian.norm_u_le_inv_sqrt_of_le`, and $O(1/\theta)$ bounded-unprojected-dual slack bound `AugmentedLagrangian.norm_u_le_of_bounded_unprojected_dual`.
3. **Geometric series and adaptive $\theta$-plateau counting**: `AugmentedLagrangian.tsum_coe_mul_inv_pow` and `AugmentedLagrangian.sum_linear_plateau_mul_pow_le`.

**Main declarations**

- `AugmentedLagrangian.clampBoxLp`, `AugmentedLagrangian.clampBoxLp_def`, `AugmentedLagrangian.clampBoxLp_apply`, `AugmentedLagrangian.clampBoxLp_mem_Icc`, `AugmentedLagrangian.clampBoxLp_eq_self`, `AugmentedLagrangian.norm_clampBoxLp_le_of_le`, `AugmentedLagrangian.norm_clampBoxLp_le_max`.
- `AugmentedLagrangian.threeBlockAugLag_eq_completion_sq`, `AugmentedLagrangian.threeBlockAugLag_ge_sub_sq_div`, `AugmentedLagrangian.threeBlockAugLag_feasible_zero_eq`, `AugmentedLagrangian.norm_u_le_inv_sqrt_of_le`, `AugmentedLagrangian.norm_u_le_of_bounded_unprojected_dual`.
- `AugmentedLagrangian.tsum_coe_mul_inv_pow`, `AugmentedLagrangian.sum_linear_plateau_mul_pow_le`.

**Sources**: [Birgin & Martínez 2014](https://doi.org/10.1137/1.9781611973365), *Practical Augmented Lagrangian Methods for Constrained Optimization*; [Bertsekas 1982](https://doi.org/10.1016/c2013-0-10366-2), *Constrained Optimization and Lagrange Multiplier Methods*; [Sun & Sun 2021](https://doi.org/10.1109/tpwrs.2021.3073116), *A Two-Level ADMM Algorithm for AC OPF With Global Convergence Guarantees*; [Wang, Yin & Zeng 2018](https://doi.org/10.1007/s10915-018-0757-z), *Global Convergence of ADMM in Nonconvex Nonsmooth Optimization*; [Hong, Luo & Razaviyayn 2016](https://doi.org/10.1137/140990309), *Convergence Analysis of Alternating Direction Method of Multipliers for a Family of Nonconvex Problems*


### Inner Three-Block ADMM Complexity and Fixed-Penalty Sharpness

`PaperLib.Optimization.AugmentedLagrangian.TwoLevelAdmm.InnerComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/TwoLevelAdmm/InnerComplexity.lean) · 4 public theorems · 0 definitions · 492 lines

Hilbert-space iteration complexity and fixed-penalty sharpness results for the inner three-block Augmented Lagrangian Alternating Direction Method of Multipliers (ADMM) on linearly coupled nonconvex problems, verified under standard Lean axioms:

1. **One-step inner stationarity certificate**: `AugmentedLagrangian.isThreeBlockAugLagEpsStationary_of_admm_step` upgrades exact $(x, y)$ normal-cone optimality and closed-form $(u, v)$ updates at $\rho = 2\theta > 0$ into `AugmentedLagrangian.IsThreeBlockAugLagEpsStationary` whenever the step displacements satisfy the residual thresholds.
2. **Telescoping inner $O(\rho (L_0 - L_{\min}) / \varepsilon^2)$ complexity and linear-in-$\theta$ uniform bound**: `AugmentedLagrangian.exists_isThreeBlockAugLagEpsStationary_of_admm` proves an $O(\rho (L_0 - L_{\min}) / \varepsilon^2)$ iteration bound, and `AugmentedLagrangian.exists_isThreeBlockAugLagEpsStationary_of_admm_linear` specializes it to a bound linear in $\theta$ uniformly over $\theta \ge \theta_0 > 0$.
3. **Fixed-penalty sharpness counterexample**: `AugmentedLagrangian.exists_fixed_theta_stationary_not_twoBlockEpsStationary` exhibits an exact $0$-stationary point of the fixed-$(w, \theta)$ slack subproblem that fails two-block $\varepsilon$-stationarity for every $\varepsilon < 1 / 2$.

**Main declarations**

- `AugmentedLagrangian.isThreeBlockAugLagEpsStationary_of_admm_step`.
- `AugmentedLagrangian.exists_isThreeBlockAugLagEpsStationary_of_admm`.
- `AugmentedLagrangian.exists_isThreeBlockAugLagEpsStationary_of_admm_linear`.
- `AugmentedLagrangian.exists_fixed_theta_stationary_not_twoBlockEpsStationary`.

**Sources**: [Birgin & Martínez 2014](https://doi.org/10.1137/1.9781611973365), *Practical Augmented Lagrangian Methods for Constrained Optimization*; [Bertsekas 1982](https://doi.org/10.1016/c2013-0-10366-2), *Constrained Optimization and Lagrange Multiplier Methods*; [Sun & Sun 2021](https://doi.org/10.1109/tpwrs.2021.3073116), *A Two-Level ADMM Algorithm for AC OPF With Global Convergence Guarantees*; [Wang, Yin & Zeng 2018](https://doi.org/10.1007/s10915-018-0757-z), *Global Convergence of ADMM in Nonconvex Nonsmooth Optimization*; [Hong, Luo & Razaviyayn 2016](https://doi.org/10.1137/140990309), *Convergence Analysis of Alternating Direction Method of Multipliers for a Family of Nonconvex Problems*


### Lower-Triangular LICQ, Subproblem Gradients, and KKT Quadratic Descent

`PaperLib.Optimization.AugmentedLagrangian.TwoLevelAdmm.LicqDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/TwoLevelAdmm/LicqDescent.lean) · 17 public theorems · 0 definitions · 876 lines

Universe-polymorphic Hilbert-space foundations for constraint qualifications, partial gradients, and smooth Karush–Kuhn–Tucker (KKT) quadratic sufficient descent in three-block Augmented Lagrangian methods, verified under standard Lean axioms:

1. **Lower-triangular linear independence and LICQ**: algebraic criteria for linear independence of lower- and upper-triangular pairings on linear functionals and Hilbert-space vectors, together with sufficient criteria `AugmentedLagrangian.hasLICQ_of_lowerTriangular` and `AugmentedLagrangian.hasLICQ_twoSided_of_lowerTriangular` for `Optimization.NonlinearProgram.HasLICQ`.
2. **Partial gradients of `threeBlockAugLag`**: exact Fréchet/Riesz gradients `AugmentedLagrangian.hasGradientAt_threeBlockAugLag_x`, `AugmentedLagrangian.hasGradientAt_threeBlockAugLag_y`, and `AugmentedLagrangian.hasGradientAt_threeBlockAugLag_u` with respect to the three primal blocks.
3. **KKT quadratic sufficient descent and normal-cone inclusions**: exact quadratic expansion `AugmentedLagrangian.threeBlockAugLag_sub_eq_inner_add_norm_sq` in $y$, variational KKT and `Optimization.NonlinearProgram.IsKKTPoint` sufficient descent `(ρ / 4) * ‖B z - B y'‖ ^ 2`, unconditional inequality KKT inclusion in `VariationalAnalysis.innerLimitingNormalCone`, and both single-block (`WithLp 2 (Tmp × Rmp)`) and block-separable (`WithLp 2 ((PiLp 2 Tmp) × Rmp)`) product-domain quadratic descent and normal-cone theorems.

**Main declarations**

- `AugmentedLagrangian.linearIndependent_of_lowerTriangular`, `AugmentedLagrangian.linearIndependent_of_upperTriangular`, `AugmentedLagrangian.linearIndependent_inner_of_lowerTriangular`.
- `AugmentedLagrangian.hasLICQ_of_lowerTriangular`, `AugmentedLagrangian.hasLICQ_twoSided_of_lowerTriangular`.
- `AugmentedLagrangian.hasGradientAt_threeBlockAugLag_x`, `AugmentedLagrangian.hasGradientAt_threeBlockAugLag_y`, `AugmentedLagrangian.hasGradientAt_threeBlockAugLag_u`.
- `AugmentedLagrangian.threeBlockAugLag_sub_eq_inner_add_norm_sq`, `AugmentedLagrangian.inner_ge_neg_mul_norm_sub_sq_of_variationalKKT`, `AugmentedLagrangian.threeBlockAugLag_y_descent_of_variationalKKT`, `AugmentedLagrangian.threeBlockAugLag_y_descent_of_isKKTPoint`, `AugmentedLagrangian.neg_mem_innerLimitingNormalCone_of_ineq_kkt`.
- `AugmentedLagrangian.threeBlockAugLag_y_descent_prodLp`, `AugmentedLagrangian.neg_mem_innerLimitingNormalCone_prodLp_kkt`.
- `AugmentedLagrangian.threeBlockAugLag_y_descent_blockProdLp`, `AugmentedLagrangian.neg_mem_innerLimitingNormalCone_blockProdLp_kkt`.

**Sources**: [Birgin & Martínez 2014](https://doi.org/10.1137/1.9781611973365), *Practical Augmented Lagrangian Methods for Constrained Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Sun & Sun 2021](https://doi.org/10.1109/tpwrs.2021.3073116), *A Two-Level ADMM Algorithm for AC OPF With Global Convergence Guarantees*; [Wang, Yin & Zeng 2018](https://doi.org/10.1007/s10915-018-0757-z), *Global Convergence of ADMM in Nonconvex Nonsmooth Optimization*; [Hong, Luo & Razaviyayn 2016](https://doi.org/10.1137/140990309), *Convergence Analysis of Alternating Direction Method of Multipliers for a Family of Nonconvex Problems*


### Outer Complexity of Two-Level Bi-Level ADMM

`PaperLib.Optimization.AugmentedLagrangian.TwoLevelAdmm.OuterComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AugmentedLagrangian/TwoLevelAdmm/OuterComplexity.lean) · 2 public theorems · 0 definitions · 1,074 lines

Universe-polymorphic Hilbert-space complexity theorems for the outer loop of two-level Alternating Direction Method of Multipliers (ADMM) with slack variables, verified under standard Lean axioms:

- `AugmentedLagrangian.biLevelAdmm_complexity_projected`: $O(1/\varepsilon^4)$ total inner ADMM steps under safeguarded outer dual multipliers $\|w_k\| \le W$.
- `AugmentedLagrangian.biLevelAdmm_complexity_bounded_duals`: $O(1/\varepsilon^3)$ total inner ADMM steps under bounded unprojected duals $\|w_k + \theta_k u_{\mathrm{out},k+1}\| \le W$.

**Main declarations**

- `AugmentedLagrangian.biLevelAdmm_complexity_projected`, `AugmentedLagrangian.biLevelAdmm_complexity_bounded_duals`.

**Sources**: [Birgin & Martínez 2014](https://doi.org/10.1137/1.9781611973365), *Practical Augmented Lagrangian Methods for Constrained Optimization*; [Bertsekas 1982](https://doi.org/10.1016/c2013-0-10366-2), *Constrained Optimization and Lagrange Multiplier Methods*; [Sun & Sun 2021](https://doi.org/10.1109/tpwrs.2021.3073116), *A Two-Level ADMM Algorithm for AC OPF With Global Convergence Guarantees*; [Wang, Yin & Zeng 2018](https://doi.org/10.1007/s10915-018-0757-z), *Global Convergence of ADMM in Nonconvex Nonsmooth Optimization*


