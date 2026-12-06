# Dynamic Programming

Area `PaperLib.Optimization.DynamicProgramming` of DeepMind's PaperLib: 15 modules, 629 public theorems, 209 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 37 | Finite-Horizon Dynamic Programs, Transition Collapse, and Forward–Backward Equivalence |
| `BellmanPolicyHoward/BellmanPolicyIteration` | 94 | Discounted MDPs: Bellman Contraction, Howard Policy Iteration, Ye Bound, and LP Duality |
| `ContinuousHJB` | 25 | Continuous-Time Infinite-Horizon Optimal Control and HJB Equations |
| `DifferentialDynamicProgramming/AugmentedLagrangian` | 23 | Piecewise-Quadratic Augmented Lagrangian Penalties and Multiplier Updates |
| `DifferentialDynamicProgramming/BackwardSweep` | 57 | Second-Order HJB Expansion and Backward Value Equations for DDP |
| `DifferentialDynamicProgramming/HjbVerification` | 4 | Hamilton–Jacobi–Bellman Verification with Terminal Constraints |
| `DiscreteBellman` | 53 | Discrete-Time Discounted Dynamic Programming and Bellman Contraction |
| `DynamicTimeWarping` | 32 | Dynamic Time Warping and Bellman Optimality |
| `EvolutionaryEikonal` | 19 | Continuous-Time Augmentation and Evolutionary Eikonal PDEs |
| `KruzhkovTransform` | 75 | Kruzhkov Transform and Undiscounted Shortest-Path Dynamic Programming |
| `MinPlus` | 55 | Min-Plus Matrix Algebra, Layered Shortest Paths, and DAG Dynamic Programming |
| `Recourse` | 38 | Scenario-Batched Dynamic Programming Recourse and Bundled `FiniteHorizonDP` API |
| `StateClustering/Convergence` | 42 | State-Space Clustering Error Propagation and Value-Function Convergence |
| `StateClustering/Defs` | 55 | Continuous-Time Piecewise-Autonomous Dynamic Programming and State Clustering |
| `Trajectory` | 20 | Admissible Dynamic Programming Trajectories and Bellman's Principle of Optimality |

### Finite-Horizon Dynamic Programs, Transition Collapse, and Forward–Backward Equivalence

`PaperLib.Optimization.DynamicProgramming.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/Basic.lean) · 37 public theorems · 8 definitions · 550 lines

Flags: 1 formalization caveat

Reusable finite-horizon deterministic-transition dynamic programming over `WithTop α`, action-to- transition Bellman operator collapse into min-plus matrices and layered chains, and forward–backward cut equivalence across arbitrary intermediate stages.

**Main declarations**

- **Point-mass initialization & unbundled DP**: `Optimization.pointInit`, `pointInit_def`, `pointInit_apply`, `pointInit_self`, `pointInit_of_ne`, `inf_pointInit_add`, `Optimization.dpForwardValue`, `dpForwardValue_def`, `dpForwardValue_zero`, `dpForwardValue_succ`, `dpForwardValue_succ_le`, `le_dpForwardValue_succ_iff`, `Optimization.dpTransitionMatrix`, `dpTransitionMatrix_def`, `dpTransitionMatrix_apply`, `dpTransitionMatrix_le`, `le_dpTransitionMatrix_iff`, `Optimization.dpTransitionForwardValue`, `dpTransitionForwardValue_def`, `dpTransitionForwardValue_zero`, `dpTransitionForwardValue_succ`, `Optimization.dpBackwardValueWithTerm`, `dpBackwardValueWithTerm_def`, `dpBackwardValueWithTerm_last`, `dpBackwardValueWithTerm_castSucc`, `Optimization.dpBackwardValue`, `dpBackwardValue_def`, `dpBackwardValue_last`, `dpBackwardValue_castSucc`, `dpBackwardValue_ne_top`.
- **Transition collapse & forward–backward equivalence**: `Optimization.dpForwardValue_eq_dpTransitionForwardValue`, `Optimization.dpTransitionForwardValue_succ_eq_minPlusMulVec`, `Optimization.dpForwardValue_succ_eq_minPlusMulVec`, `Optimization.dpBackwardValue_castSucc_eq_transition`, `Optimization.dpBackwardValue_castSucc_eq_minPlusDot`, `Optimization.dpDim`, `dpDim_def`, `dpDim_eq`, `Optimization.dpChainMatrix`, `dpChainMatrix_def`, `dpChainMatrix_apply`, `Optimization.dpTransitionForwardValue_eq_minPlusChainPropagate`, `Optimization.dpForwardValue_eq_minPlusChainPropagate`, `Optimization.dpForwardBackward_cut_equiv`, `Optimization.dpBackwardValue_eq_inf_forwardValue_last`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.Basic (Finite-Horizon Dynamic Programs, Transition Collapse, and Forward–Backward Equivalence). (15 declarations; White & White 1989; Ye 2011)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.Basic (Finite-Horizon Dynamic Programs, Transition Collapse, and Forward–Backward Equivalence). (15 declarations; White & White 1989; Ye 2011)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.Basic (Finite-Horizon Dynamic Programs, Transition Collapse, and Forward–Backward Equivalence). (7 declarations; White & White 1989; Ye 2011)

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*; [Ye 2011](https://doi.org/10.1287/moor.1110.0516), *The Simplex and Policy-Iteration Methods Are Strongly Polynomial for the Markov Decision Problem with a Fixed Discount Rate*


### Discounted MDPs: Bellman Contraction, Howard Policy Iteration, Ye Bound, and LP Duality

`PaperLib.Optimization.DynamicProgramming.BellmanPolicyHoward.BellmanPolicyIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/BellmanPolicyHoward/BellmanPolicyIteration.lean) · 94 public theorems · 17 definitions · 1,414 lines

Flags: 1 formalization caveat

This module develops finite-state, finite-action discounted Markov decision process (MDP) theory on canonical `Mathlib` carriers under standard Lean axioms.

**Main declarations**

- **Discounted MDP carrier and Bellman operators** (`DiscountedMarkovDecisionProcess`, `bellmanActionValue`, `bellmanPolicyOp`, `bellmanOptOp`), together with equivalence transport (`DiscountedMarkovDecisionProcess.mapEquiv`), monotonicity, and constant-shift equivariance.
- **Banach contraction and Blackwell simultaneous optimality** (`bellmanOperator_gammaContraction_uniqueOpt`): both `bellmanPolicyOp` and `bellmanOptOp` are `γ`-contractions in the supremum norm on `S → ℝ`, yielding unique fixed points `policyValue` and `optValue`, geometric value-iteration convergence, and a stationary deterministic greedy policy simultaneously optimal at every initial state.
- **Discounted resolvent and exact performance-difference identity** (`discountResolventMatrix`, `isUnit_one_sub_discount_mul_policyTransitionMatrix`, `discountResolventMatrix_nonneg`, `one_le_discountResolventMatrix_diag`, `discountResolventMatrix_rowSum`, `policyValue_eq_discountResolventMatrix_mulVec`, `performanceDifference_eq`), establishing entrywise nonnegativity, diagonal dominance, exact row sums `(1 - γ)⁻¹`, and strict monotone policy improvement.
- **Howard's policy iteration, finite exactness, and Ye's strongly polynomial bound** (`howardPolicyIter`, `howardPolicyIteration_monotone_finiteExact`, `howardPolicyIter_ye_stronglyPolynomial`): monotone strict improvement, geometric and exponential decay to `optValue`, finite exact termination in at most `|A|^|S|` steps, and Ye's action-elimination bound `|S| (|A| - 1) m` whenever `γ^m < 1 - γ`.
- **Exact primal-dual linear programming formulation** (`IsPrimalBellmanFeasible`, `IsDualOccupancyFeasible`, `mdp_lp_weakDuality`, `mdp_lp_strongDuality`), characterizing `optValue` as the unique minimal primal-feasible vector and constructing an explicit optimal occupancy measure via the optimal policy resolvent.
- **Concrete non-vacuity witness**: an explicit 2-state, 2-action stochastic discounted MDP computing exact `policyValue`, `optValue`, optimal policy, LP duality, and 2-step Howard policy iteration convergence.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.BellmanPolicyHoward.BellmanPolicyIteration (Discounted MDPs: Bellman Contraction, Howard Policy Iteration, Ye Bound, and LP Duality). (15 declarations; Ye 2011; White & White 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.BellmanPolicyHoward.BellmanPolicyIteration (Discounted MDPs: Bellman Contraction, Howard Policy Iteration, Ye Bound, and LP Duality). (15 declarations; Ye 2011; White & White 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.BellmanPolicyHoward.BellmanPolicyIteration (Discounted MDPs: Bellman Contraction, Howard Policy Iteration, Ye Bound, and LP Duality). (15 declarations; Ye 2011; White & White 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.BellmanPolicyHoward.BellmanPolicyIteration (Discounted MDPs: Bellman Contraction, Howard Policy Iteration, Ye Bound, and LP Duality). (15 declarations; Ye 2011; White & White 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.BellmanPolicyHoward.BellmanPolicyIteration (Discounted MDPs: Bellman Contraction, Howard Policy Iteration, Ye Bound, and LP Duality). (15 declarations; Ye 2011; White & White 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.BellmanPolicyHoward.BellmanPolicyIteration (Discounted MDPs: Bellman Contraction, Howard Policy Iteration, Ye Bound, and LP Duality). (15 declarations; Ye 2011; White & White 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.BellmanPolicyHoward.BellmanPolicyIteration (Discounted MDPs: Bellman Contraction, Howard Policy Iteration, Ye Bound, and LP Duality). (4 declarations; Ye 2011; White & White 1989)

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Ye 2011](https://doi.org/10.1287/moor.1110.0516), *The Simplex and Policy-Iteration Methods Are Strongly Polynomial for the Markov Decision Problem with a Fixed Discount Rate*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*


### Continuous-Time Infinite-Horizon Optimal Control and HJB Equations

`PaperLib.Optimization.DynamicProgramming.ContinuousHJB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/ContinuousHJB.lean) · 25 public theorems · 4 definitions · 1,239 lines

Flags: 1 formalization caveat

Continuous-time infinite-horizon discounted optimal control over real normed spaces `E` (and real Hilbert spaces for the HJB equations and feedback verification) and arbitrary control spaces `U`:

1. **Admissible trajectories, discounted cost, splitting, and DPP** (`Dynamics.IsAdmissibleCtsCtrl`, `Dynamics.ctsCost`, `Dynamics.IsFiniteAdmissibleCtsCtrl`, `Dynamics.ctsValueFun`, `Dynamics.ctsCost_split`, `Dynamics.ctsValueFun_le_split`, `Dynamics.ctsValueFun_dpp`).
2. **Classical $C^1$ HJB equation** (`Dynamics.hjb_sub_of_hasGradientAt_ctsValueFun`, `Dynamics.hjb_sub_sup_of_hasGradientAt_ctsValueFun`, `Dynamics.hjb_sup_of_hasGradientAt_ctsValueFun`, `Dynamics.hjb_of_hasGradientAt_ctsValueFun`).
3. **Viscosity HJB solution** (`Dynamics.isViscosityHJSubsol_ctsValueFun`, `Dynamics.isViscosityHJSupersol_ctsValueFun`) via `TauCeti.PDE.TouchesFromAboveOn` and `TauCeti.PDE.TouchesFromBelowOn`.
4. **Feedback verification** (`Dynamics.isMin_ctsCost_of_hjb_feedback`) via `AbsolutelyContinuousOnInterval`.
5. **Witness** (`Dynamics.quadratic1D_hjb_and_verification_witness`).

**Main declarations**

- `Dynamics.IsAdmissibleCtsCtrl`, `Dynamics.isAdmissibleCtsCtrl_def`, `Dynamics.isAdmissibleCtsCtrl_iff`, `Dynamics.IsAdmissibleCtsCtrl.shift`, `Dynamics.IsAdmissibleCtsCtrl.piecewise`, `Dynamics.ctsCost`, `Dynamics.ctsCost_def`, `Dynamics.ctsCost_apply`, `Dynamics.IsFiniteAdmissibleCtsCtrl`, `Dynamics.isFiniteAdmissibleCtsCtrl_def`, `Dynamics.isFiniteAdmissibleCtsCtrl_iff`, `Dynamics.IsFiniteAdmissibleCtsCtrl.shift`, `Dynamics.IsFiniteAdmissibleCtsCtrl.piecewise`, `Dynamics.ctsValueFun`, `Dynamics.ctsValueFun_def`, `Dynamics.ctsValueFun_apply`, `Dynamics.ctsValueFun_le`, `Dynamics.le_ctsValueFun`, `Dynamics.ctsCost_split`, `Dynamics.ctsValueFun_le_split`, `Dynamics.ctsValueFun_dpp`.
- `Dynamics.hjb_sub_of_hasGradientAt_ctsValueFun`, `Dynamics.hjb_sub_sup_of_hasGradientAt_ctsValueFun`, `Dynamics.hjb_sup_of_hasGradientAt_ctsValueFun`, `Dynamics.hjb_of_hasGradientAt_ctsValueFun`.
- `Dynamics.isViscosityHJSubsol_ctsValueFun`, `Dynamics.isViscosityHJSupersol_ctsValueFun`.
- `Dynamics.isMin_ctsCost_of_hjb_feedback`.
- `Dynamics.quadratic1D_hjb_and_verification_witness`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.ContinuousHJB (Continuous-Time Infinite-Horizon Optimal Control and HJB Equations). (15 declarations; White & White 1989; Rockafellar & Wets 1998)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.ContinuousHJB (Continuous-Time Infinite-Horizon Optimal Control and HJB Equations). (10 declarations; White & White 1989; Rockafellar & Wets 1998)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Piecewise-Quadratic Augmented Lagrangian Penalties and Multiplier Updates

`PaperLib.Optimization.DynamicProgramming.DifferentialDynamicProgramming.AugmentedLagrangian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/DifferentialDynamicProgramming/AugmentedLagrangian.lean) · 23 public theorems · 7 definitions · 450 lines

This module develops the one-sided inequality and equality Augmented Lagrangian penalty terms, stage-wise path Augmented Lagrangian objective, and dual/penalty update rules used in Differential Dynamic Programming (DDP) under standard Lean axioms:

- `PaperLib.Optimization.ineqActiveIndicator`: active-set indicator `1` on `{0 ≤ g ∨ 0 < lam}` and `0` otherwise, with `ineqActiveIndicator_apply`.
- `PaperLib.Optimization.ineqAugTerm`: piecewise-quadratic inequality penalty term `lam * g + ineqActiveIndicator g lam * mu * g ^ 2`, with `ineqAugTerm_apply`, `ineqAugTerm_eq_of_pos_lam`, `ineqAugTerm_eq_of_zero_lam`, and `ineqAugTerm_pos_of_pos`.
- `PaperLib.Optimization.eqAugTerm` and `PaperLib.Optimization.pathAugLag`: equality penalty term `eta * h + kappa * h ^ 2` and finite-sum stage Augmented Lagrangian `L + (∑ i, ineqAugTerm (lam i) (mu i) (g i)) + ∑ j, eqAugTerm (eta j) (kappa j) (h j)`.
- `PaperLib.Optimization.hasDerivAt_ineqAugTerm`, `PaperLib.Optimization.contDiff_one_ineqAugTerm`, `PaperLib.Optimization.hasDerivAt_ineqAugTerm_deriv`, and `PaperLib.Optimization.not_differentiableAt_deriv_ineqAugTerm_zero`: everywhere `C¹` differentiability and first derivative of `g ↦ ineqAugTerm lam mu g` for `0 ≤ lam` (including at `g₀ = 0` when `lam = 0`), second derivative away from `(lam = 0 ∧ g₀ = 0)`, and non-differentiability of the first derivative at `g₀ = 0` when `lam = 0` and `0 < mu`.
- `PaperLib.Optimization.updateIneqMultiplier`, `PaperLib.Optimization.updateEqMultiplier`, and `PaperLib.Optimization.updatePenalty`: projected inequality multiplier update `max 0 (lam + mu * g)`, equality multiplier update `eta + kappa * h`, and geometric penalty update `gamma * mu`, with nonnegativity (`updateIneqMultiplier_nonneg`), strict penalty growth (`updatePenalty_gt`), and KKT complementarity fixed-point characterization (`updateIneqMultiplier_fixed_iff`).

**Main definitions**

- `PaperLib.Optimization.ineqActiveIndicator`: active-set indicator for an inequality constraint.
- `PaperLib.Optimization.ineqAugTerm`: piecewise-quadratic inequality Augmented Lagrangian term.
- `PaperLib.Optimization.eqAugTerm`: quadratic equality Augmented Lagrangian term.
- `PaperLib.Optimization.pathAugLag`: finite-sum stage-wise path Augmented Lagrangian objective.
- `PaperLib.Optimization.updateIneqMultiplier`: projected inequality multiplier update.
- `PaperLib.Optimization.updateEqMultiplier`: equality multiplier update.
- `PaperLib.Optimization.updatePenalty`: geometric penalty parameter update.

**Main results**

- `PaperLib.Optimization.ineqActiveIndicator_apply`, `PaperLib.Optimization.ineqActiveIndicator_of_nonneg`, `PaperLib.Optimization.ineqActiveIndicator_of_pos_lam`, `PaperLib.Optimization.ineqActiveIndicator_of_neg`.
- `PaperLib.Optimization.ineqAugTerm_apply`, `PaperLib.Optimization.ineqAugTerm_zero_right`, `PaperLib.Optimization.ineqAugTerm_eq_of_pos_lam`, `PaperLib.Optimization.ineqAugTerm_eq_of_zero_lam`, `PaperLib.Optimization.ineqAugTerm_pos_of_pos`.
- `PaperLib.Optimization.eqAugTerm_apply`, `PaperLib.Optimization.eqAugTerm_zero_right`, `PaperLib.Optimization.pathAugLag_apply`, `PaperLib.Optimization.pathAugLag_zero_constraints`.
- `PaperLib.Optimization.hasDerivAt_ineqAugTerm`, `PaperLib.Optimization.contDiff_one_ineqAugTerm`, `PaperLib.Optimization.hasDerivAt_ineqAugTerm_deriv`, `PaperLib.Optimization.not_differentiableAt_deriv_ineqAugTerm_zero`.
- `PaperLib.Optimization.updateIneqMultiplier_apply`, `PaperLib.Optimization.updateIneqMultiplier_nonneg`, `PaperLib.Optimization.updateIneqMultiplier_fixed_iff`, `PaperLib.Optimization.updateEqMultiplier_apply`, `PaperLib.Optimization.updatePenalty_apply`, `PaperLib.Optimization.updatePenalty_gt`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DifferentialDynamicProgramming.AugmentedLagrangian (Piecewise-Quadratic Augmented Lagrangian Penalties and Multiplier Updates). (18 declarations; Murray & Yakowitz 1979; Glowinski & Le Tallec 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DifferentialDynamicProgramming.AugmentedLagrangian (Piecewise-Quadratic Augmented Lagrangian Penalties and Multiplier Updates). (5 declarations; Murray & Yakowitz 1979; Glowinski & Le Tallec 1989)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Murray & Yakowitz 1979](https://doi.org/10.1029/wr015i005p01017), *Constrained differential dynamic programming and its application to multireservoir control*; [Glowinski & Le Tallec 1989](https://doi.org/10.1137/1.9781611970838), *Augmented Lagrangian and Operator-Splitting Methods in Nonlinear Mechanics*


### Second-Order HJB Expansion and Backward Value Equations for DDP

`PaperLib.Optimization.DynamicProgramming.DifferentialDynamicProgramming.BackwardSweep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/DifferentialDynamicProgramming/BackwardSweep.lean) · 57 public theorems · 27 definitions · 1,382 lines

Flags: 4 formalization caveats

This module develops the continuous-time differential dynamic programming (DDP) backward sweep with terminal equality constraints and Lagrange multipliers $\nu \in \mathbb{R}^d$ under standard Lean axioms:

1. **Second-order Hamilton--Jacobi--Bellman (HJB) state-action expansion (`Q`-matrices)**: `PaperLib.Optimization.ddpQx`, `PaperLib.Optimization.ddpQu`, `PaperLib.Optimization.ddpQxx`, `PaperLib.Optimization.ddpQxu`, `PaperLib.Optimization.ddpQvx`, `PaperLib.Optimization.ddpQuu`, and `PaperLib.Optimization.ddpQvu`, together with pointwise `*_apply` evaluation lemmas, symmetry preservation `PaperLib.Optimization.isSymm_ddpQxx`, and the one-dimensional specialization `PaperLib.Optimization.ddpQxx_fin1`.
2. **Feedback, feedforward, and multiplier gains**: `PaperLib.Optimization.ddpBetaU`, `PaperLib.Optimization.ddpBetaX`, and `PaperLib.Optimization.ddpBetaV`, together with `*_apply` evaluation lemmas, left-multiplication cancellation identities under `Quu.PosDef` (`PaperLib.Optimization.mulVec_ddpBetaU`, `PaperLib.Optimization.mul_ddpBetaX`, `PaperLib.Optimization.mul_ddpBetaV`), and transpose identities.
3. **Quadratic HJB model and exact backward Riccati/value equations**: `PaperLib.Optimization.ddpQuadModel` and the six backward ODE right-hand sides `PaperLib.Optimization.ddpNegDotV`, `PaperLib.Optimization.ddpNegDotVx`, `PaperLib.Optimization.ddpNegDotVv`, `PaperLib.Optimization.ddpNegDotVxx`, `PaperLib.Optimization.ddpNegDotVxv`, and `PaperLib.Optimization.ddpNegDotVvv`, the exact affine-feedback substitution identity `PaperLib.Optimization.ddpQuadModel_subst_eq` for arbitrary gains `(bu, bx, bv)`, global minimization `PaperLib.Optimization.ddpQuadModel_optimal_le` (and strict optimality `PaperLib.Optimization.ddpQuadModel_optimal_lt`) under `Quu.PosDef`, and the simplified Riccati Schur-complement forms `PaperLib.Optimization.ddpNegDotV_optimal`, `PaperLib.Optimization.ddpNegDotVx_optimal`, `PaperLib.Optimization.ddpNegDotVv_optimal`, `PaperLib.Optimization.ddpNegDotVxx_optimal`, `PaperLib.Optimization.ddpNegDotVxv_optimal`, and `PaperLib.Optimization.ddpNegDotVvv_optimal`.
4. **Newton multiplier step and 1D LQ exactness / counterexample**: `PaperLib.Optimization.ddpQuadNu`, `PaperLib.Optimization.ddpDeltaNu`, `PaperLib.Optimization.isMax_quadNu_ddpDeltaNu`, exact backward-sweep verification `PaperLib.Optimization.ddp_lq1D_backwardSweep_exact`, one-step convergence `PaperLib.Optimization.ddp_lq1D_oneStep_convergence` for 1D linear-quadratic terminal-constrained optimal control, and the counterexample `PaperLib.Optimization.exists_counterexample_ddpNegDotVxv_feedforward` showing that replacing `bxᵀ * Qvuᵀ + bxᵀ * Quu * bv` by `buᵀ * Quu * bv` fails on a genuine 1D LQ terminal-constrained problem.

**Main definitions**

- `PaperLib.Optimization.ddpQx`, `PaperLib.Optimization.ddpQu`, `PaperLib.Optimization.ddpQxx`, `PaperLib.Optimization.ddpQxu`, `PaperLib.Optimization.ddpQvx`, `PaperLib.Optimization.ddpQuu`, `PaperLib.Optimization.ddpQvu`.
- `PaperLib.Optimization.ddpBetaU`, `PaperLib.Optimization.ddpBetaX`, `PaperLib.Optimization.ddpBetaV`.
- `PaperLib.Optimization.ddpQuadModel`, `PaperLib.Optimization.ddpNegDotV`, `PaperLib.Optimization.ddpNegDotVx`, `PaperLib.Optimization.ddpNegDotVv`, `PaperLib.Optimization.ddpNegDotVxx`, `PaperLib.Optimization.ddpNegDotVxv`, `PaperLib.Optimization.ddpNegDotVvv`.
- `PaperLib.Optimization.ddpQuadNu`, `PaperLib.Optimization.ddpDeltaNu`, `PaperLib.Optimization.lq1DVec`, `PaperLib.Optimization.lq1DMat`, `PaperLib.Optimization.lq1DBackwardV`, `PaperLib.Optimization.lq1DBackwardVx`, `PaperLib.Optimization.lq1DBackwardVv`, `PaperLib.Optimization.lq1DBackwardVxx`, `PaperLib.Optimization.lq1DBackwardVxv`, `PaperLib.Optimization.lq1DBackwardVvv`.

**Main results**

- `PaperLib.Optimization.ddpQx_apply`, `PaperLib.Optimization.ddpQu_apply`, `PaperLib.Optimization.ddpQxx_apply`, `PaperLib.Optimization.ddpQxu_apply`, `PaperLib.Optimization.ddpQvx_apply`, `PaperLib.Optimization.ddpQuu_apply`, `PaperLib.Optimization.ddpQvu_apply`, `PaperLib.Optimization.ddpQxx_fin1`, `PaperLib.Optimization.isSymm_ddpQxx`.
- `PaperLib.Optimization.ddpBetaU_apply`, `PaperLib.Optimization.ddpBetaX_apply`, `PaperLib.Optimization.ddpBetaV_apply`, `PaperLib.Optimization.mulVec_ddpBetaU`, `PaperLib.Optimization.mul_ddpBetaX`, `PaperLib.Optimization.mul_ddpBetaV`, `PaperLib.Optimization.transpose_ddpBetaX_mul`, `PaperLib.Optimization.transpose_ddpBetaV_mul`.
- `PaperLib.Optimization.ddpNegDotVx_apply`, `PaperLib.Optimization.ddpNegDotVv_apply`, `PaperLib.Optimization.ddpNegDotVxx_apply`, `PaperLib.Optimization.ddpNegDotVxv_apply`, `PaperLib.Optimization.ddpNegDotVvv_apply`, `PaperLib.Optimization.isSymm_ddpNegDotVxx`, `PaperLib.Optimization.isSymm_ddpNegDotVvv`, `PaperLib.Optimization.ddpQuadModel_subst_eq`, `PaperLib.Optimization.ddpQuadModel_eq_optimal_add`, `PaperLib.Optimization.ddpQuadModel_optimal_le`, `PaperLib.Optimization.ddpQuadModel_optimal_lt`, `PaperLib.Optimization.ddpNegDotV_optimal`, `PaperLib.Optimization.ddpNegDotVx_optimal`, `PaperLib.Optimization.ddpNegDotVv_optimal`, `PaperLib.Optimization.ddpNegDotVxx_optimal`, `PaperLib.Optimization.ddpNegDotVxv_optimal`, `PaperLib.Optimization.ddpNegDotVvv_optimal`, `PaperLib.Optimization.ddpNegDotV_optimal_schur`, `PaperLib.Optimization.ddpNegDotVx_optimal_schur`, `PaperLib.Optimization.ddpNegDotVv_optimal_schur`, `PaperLib.Optimization.ddpNegDotVxx_optimal_schur`, `PaperLib.Optimization.ddpNegDotVxv_optimal_schur`, `PaperLib.Optimization.ddpNegDotVvv_optimal_schur`, `PaperLib.Optimization.ddpQuadModel_optimal_eq`.
- `PaperLib.Optimization.ddpDeltaNu_apply`, `PaperLib.Optimization.mulVec_ddpDeltaNu`, `PaperLib.Optimization.ddpQuadNu_eq_max_sub`, `PaperLib.Optimization.isMax_quadNu_ddpDeltaNu`, `PaperLib.Optimization.ddpQuadNu_lt_ddpDeltaNu`, `PaperLib.Optimization.lq1DVec_apply`, `PaperLib.Optimization.lq1DMat_apply`, `PaperLib.Optimization.posDef_lq1DMat_iff`, `PaperLib.Optimization.lq1DBackwardVx_apply`, `PaperLib.Optimization.lq1DBackwardVv_apply`, `PaperLib.Optimization.lq1DBackwardVxx_apply`, `PaperLib.Optimization.lq1DBackwardVxv_apply`, `PaperLib.Optimization.lq1DBackwardVvv_apply`, `PaperLib.Optimization.ddp_lq1D_backwardSweep_exact`, `PaperLib.Optimization.ddp_lq1D_oneStep_convergence`, `PaperLib.Optimization.exists_counterexample_ddpNegDotVxv_feedforward`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DifferentialDynamicProgramming.BackwardSweep (Second-Order HJB Expansion and Backward Value Equations for DDP). (8 declarations; Murray & Yakowitz 1979; Glowinski & Le Tallec 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DifferentialDynamicProgramming.BackwardSweep (Second-Order HJB Expansion and Backward Value Equations for DDP). (9 declarations; Murray & Yakowitz 1979; Glowinski & Le Tallec 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DifferentialDynamicProgramming.BackwardSweep (Second-Order HJB Expansion and Backward Value Equations for DDP). (11 declarations; Murray & Yakowitz 1979; Glowinski & Le Tallec 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DifferentialDynamicProgramming.BackwardSweep (Second-Order HJB Expansion and Backward Value Equations for DDP). (13 declarations; Murray & Yakowitz 1979; Glowinski & Le Tallec 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DifferentialDynamicProgramming.BackwardSweep (Second-Order HJB Expansion and Backward Value Equations for DDP). (10 declarations; Murray & Yakowitz 1979; Glowinski & Le Tallec 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DifferentialDynamicProgramming.BackwardSweep (Second-Order HJB Expansion and Backward Value Equations for DDP). (6 declarations; Murray & Yakowitz 1979; Glowinski & Le Tallec 1989)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Murray & Yakowitz 1979](https://doi.org/10.1029/wr015i005p01017), *Constrained differential dynamic programming and its application to multireservoir control*; [Glowinski & Le Tallec 1989](https://doi.org/10.1137/1.9781611970838), *Augmented Lagrangian and Operator-Splitting Methods in Nonlinear Mechanics*


### Hamilton–Jacobi–Bellman Verification with Terminal Constraints

`PaperLib.Optimization.DynamicProgramming.DifferentialDynamicProgramming.HjbVerification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/DifferentialDynamicProgramming/HjbVerification.lean) · 4 public theorems · 1 definitions · 372 lines

This module develops continuous-time Hamilton–Jacobi–Bellman (HJB) global verification for Bolza optimal control problems with equality terminal constraints in real Hilbert spaces along piecewise-`C¹` trajectories (`Dynamics.IsPiecewiseAdmissibleProcess`) under standard Lean axioms:

- `PaperLib.Optimization.adjoinedTerminalCost`: terminal cost augmented with Lagrange multipliers `φ x t_f + ν ⬝ᵥ ψ x t_f`, together with `adjoinedTerminalCost_apply` and `adjoinedTerminalCost_eq_of_eq_zero`.
- `PaperLib.Optimization.bolzaCost_eq_value_of_hjb`: exact value-function identity `Dynamics.bolzaCost L (fun y ↦ φ y t_f) t₀ t_f x_star u_star = V x₀ t₀` along an HJB-optimal piecewise admissible control process satisfying the terminal equality constraint `ψ (x_star t_f) t_f = 0`.
- `PaperLib.Optimization.bolzaCost_le_of_hjb`: global HJB verification theorem proving that any piecewise admissible control process `(x_star, u_star)` satisfying the HJB equality off a finite set `F_opt` and `ψ (x_star t_f) t_f = 0` globally minimizes `Dynamics.bolzaCost` among all piecewise admissible processes satisfying `ψ (x t_f) t_f = 0`.

**Main definitions**

- `PaperLib.Optimization.adjoinedTerminalCost`: terminal cost augmented with Lagrange multipliers for terminal equality constraints.

**Main results**

- `PaperLib.Optimization.adjoinedTerminalCost_apply`, `PaperLib.Optimization.adjoinedTerminalCost_eq_of_eq_zero`.
- `PaperLib.Optimization.bolzaCost_eq_value_of_hjb`, `PaperLib.Optimization.bolzaCost_le_of_hjb`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DifferentialDynamicProgramming.HjbVerification (Hamilton–Jacobi–Bellman Verification for Piecewise-C¹ Optimal Control). (4 declarations; Murray & Yakowitz 1979; Glowinski & Le Tallec 1989)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Murray & Yakowitz 1979](https://doi.org/10.1029/wr015i005p01017), *Constrained differential dynamic programming and its application to multireservoir control*; [Glowinski & Le Tallec 1989](https://doi.org/10.1137/1.9781611970838), *Augmented Lagrangian and Operator-Splitting Methods in Nonlinear Mechanics*


### Discrete-Time Discounted Dynamic Programming and Bellman Contraction

`PaperLib.Optimization.DynamicProgramming.DiscreteBellman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/DiscreteBellman.lean) · 53 public theorems · 9 definitions · 869 lines

Flags: 2 formalization caveats

Infinite-horizon discounted optimal control and discrete-time dynamic programming over general state and action types `S, U : Type*`, built directly on `PaperLib.Dynamics.stateRollout` and the Banach space `lp (fun _ : S ↦ ℝ) ⊤` of bounded real-valued functions:

1. **Discounted cost and optimal value (`Dynamics.discountedCost`, `Dynamics.discreteValueFun`)**: infinite-horizon geometric series `∑' n, β ^ n * c (x n) (u n)` along `stateRollout`, absolute summability and `M / (1 - β)` bounds for `0 ≤ β < 1`, one-step tail decomposition, and `sInf` bounds for the optimal value function.
2. **One-step Bellman functional and contraction (`Dynamics.bellmanFun`, `Dynamics.discreteBellmanOp`)**: pointwise infimum operator `sInf { v | ∃ u, v = c x u + β * V (f x u) }`, monotonicity, sup-norm Lipschitz bound `≤ β * C`, lift to `lp (fun _ : S ↦ ℝ) ⊤`, `ContractingWith ⟨β, hβ0⟩` for `0 ≤ β < 1`, unique fixed point, and explicit geometric rate `β ^ m * dist V₀ V_star`.
3. **Bellman fixed-point theorem (`Dynamics.discreteValueFun_eq_bellmanFun`)**: the infinite-horizon value function `discreteValueFun f c β` belongs to `lp (fun _ : S ↦ ℝ) ⊤`, solves the discrete Bellman equation, and coincides with the unique Banach fixed point of `discreteBellmanOp`.
4. **Non-autonomous time augmentation (`Dynamics.augmentedStep`)**: embedding time-varying dynamics and costs `(f, c)` on `S` into autonomous dynamics on `S × ℝ`, recovering the non-autonomous state rollout and value function.
5. **Forward policy rollout optimality (`Dynamics.policyRollout`)**: telescoping verification showing that any bounded function satisfying the policy Bellman equation along the forward rollout of `π` equals the discounted cost generated by `π`.
6. **Non-vacuity and sharpness witnesses**: an explicit scalar damped control problem on `ℝ` with closed-form non-constant value function and optimal policy, plus non-uniqueness at `β = 1`.

**Main declarations**

- `Dynamics.discountedCost`, `Dynamics.discountedCost_def`, `Dynamics.discountedCost_apply`, `Dynamics.summable_discountedCost`, `Dynamics.abs_discountedCost_le`, `Dynamics.discountedCost_eq_add_mul`.
- `Dynamics.discreteValueFun`, `Dynamics.discreteValueFun_def`, `Dynamics.discreteValueFun_apply`, `Dynamics.bddBelow_discountedCost_range`, `Dynamics.nonempty_discountedCost_range`, `Dynamics.discreteValueFun_le`, `Dynamics.le_discreteValueFun`, `Dynamics.abs_discreteValueFun_le`.
- `Dynamics.bellmanFun`, `Dynamics.bellmanFun_def`, `Dynamics.bellmanFun_apply`, `Dynamics.bddBelow_bellmanSet`, `Dynamics.bellmanFun_le`, `Dynamics.le_bellmanFun`, `Dynamics.bellmanFun_mono`, `Dynamics.abs_bellmanFun_sub_le`.
- `Dynamics.memℓp_bellmanFun`, `Dynamics.discreteBellmanOp`, `Dynamics.discreteBellmanOp_def`, `Dynamics.discreteBellmanOp_apply`, `Dynamics.dist_discreteBellmanOp_le`, `Dynamics.lipschitzWith_discreteBellmanOp`, `Dynamics.contractingWith_discreteBellmanOp`, `Dynamics.existsUnique_discreteBellmanOp_fixedPt`, `Dynamics.dist_discreteBellmanOp_iterate_fixedPt_le`, `Dynamics.tendsto_discreteBellmanOp_iterate`.
- `Dynamics.discreteValueFun_eq_bellmanFun`, `Dynamics.discreteValueFun_mem_lp`, `Dynamics.discreteValueFun_eq_fixedPoint`, `Dynamics.eq_discreteValueFun_of_discreteBellmanOp_fixedPt`.
- `Dynamics.augmentedStep`, `Dynamics.augmentedStep_def`, `Dynamics.augmentedStep_apply`, `Dynamics.augmentedCost`, `Dynamics.augmentedCost_def`, `Dynamics.augmentedCost_apply`, `Dynamics.nonautonomousDiscountedCost`, `Dynamics.nonautonomousDiscountedCost_def`, `Dynamics.nonautonomousDiscountedCost_apply`, `Dynamics.nonautonomousDiscreteValueFun`, `Dynamics.nonautonomousDiscreteValueFun_def`, `Dynamics.nonautonomousDiscreteValueFun_apply`, `Dynamics.augmentedRollout_snd`, `Dynamics.augmentedRollout_fst`, `Dynamics.augmentedDiscountedCost_eq`, `Dynamics.augmentedDiscreteValueFun_eq`.
- `Dynamics.policyRollout`, `Dynamics.policyRollout_def`, `Dynamics.policyRollout_zero`, `Dynamics.policyRollout_succ`, `Dynamics.stateRollout_policyRollout`, `Dynamics.discountedCost_policyRollout_eq`, `Dynamics.discountedCost_policyRollout_eq_discreteValueFun`.
- `Dynamics.dampedScalar_bellman_witness`, `Dynamics.not_unique_bellmanFun_fixedPt_beta_one`, `Dynamics.not_unique_discreteBellmanOp_fixedPt_beta_one`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.DiscreteBellman (Discrete-Time Discounted Dynamic Programming and Bellman Contraction). (15 declarations; White & White 1989; Ye 2011)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.DiscreteBellman (Discrete-Time Discounted Dynamic Programming and Bellman Contraction). (15 declarations; White & White 1989; Ye 2011)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.DiscreteBellman (Discrete-Time Discounted Dynamic Programming and Bellman Contraction). (15 declarations; White & White 1989; Ye 2011)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.DiscreteBellman (Discrete-Time Discounted Dynamic Programming and Bellman Contraction). (8 declarations; White & White 1989; Ye 2011)

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*; [Ye 2011](https://doi.org/10.1287/moor.1110.0516), *The Simplex and Policy-Iteration Methods Are Strongly Polynomial for the Markov Decision Problem with a Fixed Discount Rate*


### Dynamic Time Warping and Bellman Optimality

`PaperLib.Optimization.DynamicProgramming.DynamicTimeWarping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/DynamicTimeWarping.lean) · 32 public theorems · 16 definitions · 838 lines

This module develops the discrete mathematical theory of Dynamic Time Warping (DTW) alignment paths, Bellman dynamic-programming recurrences, optimal traceback paths, and multi-sequence DTW barycenter objectives over ordered additive monoids, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.DynamicTimeWarping.IsWarpingStep`: single-step continuity and monotonicity relation `(i', j') ∈ {(i + 1, j + 1), (i + 1, j), (i, j + 1)}` on grid coordinates.
- `PaperLib.DynamicTimeWarping.IsWarpingPathTo`: inductive generation of valid DTW warping paths from `(0, 0)` to `(m, n)`.
- `PaperLib.DynamicTimeWarping.IsWarpingPath`: boundary-and-chain characterization of valid DTW warping paths from `(0, 0)` to `(m, n)`.
- `PaperLib.DynamicTimeWarping.warpingPathCost`: cumulative local dissimilarity along a warping path.
- `PaperLib.DynamicTimeWarping.dtwPrefix`: Bellman dynamic-programming prefix table for DTW alignment cost.
- `PaperLib.DynamicTimeWarping.optWarpingPath`: optimal DTW warping path recovered from the Bellman table.
- `PaperLib.DynamicTimeWarping.dtwFin`: DTW distance between nonempty finite sequences `Fin (m + 1) → α` and `Fin (n + 1) → β`, with finite-index path predicate `IsFinWarpingPath` and cost `finWarpingPathCost`.
- `PaperLib.DynamicTimeWarping.dtwGridDP`, `dtwList`: two-row suffix `GridDP` formulation of DTW on `List α` valued in `WithTop R`.
- `PaperLib.DynamicTimeWarping.dtwBarycenterCost`: multi-sequence DTW barycenter objective summing pairwise DTW costs to a candidate centroid sequence.

**Main results**

- `PaperLib.DynamicTimeWarping.isWarpingPathTo_iff`: equivalence between inductive warping-path construction and the boundary/continuity/monotonicity chain specification.
- `PaperLib.DynamicTimeWarping.length_bounds_of_isWarpingPath`: every valid warping path from `(0, 0)` to `(m, n)` has length between `max m n + 1` and `m + n + 1`.
- `PaperLib.DynamicTimeWarping.isLeast_dtwPrefix`: `dtwPrefix c x y m n` is the least cost over all valid DTW warping paths from `(0, 0)` to `(m, n)`.
- `PaperLib.DynamicTimeWarping.isLeast_dtwFin`: `dtwFin c x y` is the least cost over all valid `Fin (m + 1) × Fin (n + 1)` DTW warping paths.
- `PaperLib.DynamicTimeWarping.dtwList_reverse_ofFn_eq`: exact agreement between the `GridDP` two-row suffix table `dtwList` and `dtwFin`.

**Sources**: [Petitjean, Ketterlin & Gançarski 2010](https://doi.org/10.1016/j.patcog.2010.09.013), *A global averaging method for dynamic time warping, with applications to clustering*; [Sakoe & Chiba 1978](https://doi.org/10.1109/tassp.1978.1163055), *Dynamic programming algorithm optimization for spoken word recognition*


### Continuous-Time Augmentation and Evolutionary Eikonal PDEs

`PaperLib.Optimization.DynamicProgramming.EvolutionaryEikonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/EvolutionaryEikonal.lean) · 19 public theorems · 5 definitions · 479 lines

Flags: 1 formalization caveat

This module develops non-autonomous time augmentation on the `ℓ²`-product Hilbert space `WithLp 2 (E × ℝ)`, together with the evolutionary Hamilton--Jacobi--Bellman (HJB) and Eikonal partial differential equations.

**Main definitions**

- `Dynamics.augmentedCtsField`: time-augmented autonomous vector field `(x, t) ↦ (F t x u, 1)` on `WithLp 2 (E × ℝ)`.
- `Dynamics.augmentedCtsCost`: time-augmented running cost `(x, t) ↦ C t x u` on `WithLp 2 (E × ℝ)`.
- `Dynamics.augmentedCtsCtrlSet`: time-augmented control set `(x, t) ↦ ctrlSet t x` on `WithLp 2 (E × ℝ)`.
- `Dynamics.nonautonomousCtsCost`: discounted cost functional for non-autonomous trajectories.
- `Dynamics.nonautonomousCtsValueFun`: non-autonomous infinite-horizon discounted value function.

**Main results**

- `Dynamics.augmentedCtsTraj_iff`, `Dynamics.augmentedCtsValueFun_eq`: trajectory and value-function equivalence between non-autonomous control on `E` and autonomous control on `WithLp 2 (E × ℝ)`.
- `Dynamics.hasGradientAt_prodL2_fst_snd`, `Dynamics.hasGradientAt_prodL2_of_hasGradientAt_of_hasDerivAt`: extraction and reassembly of spatial gradients and time derivatives on `WithLp 2 (E × ℝ)`.
- `Dynamics.evolutionaryHJB_of_hasGradientAt`, `Dynamics.evolutionaryHJB_of_nonautonomousValue`: algebraic reduction from the augmented autonomous HJB equation and the evolutionary HJB PDE `-∂_t V + sSup_u (-⟪gx, F t₀ x₀ u⟫ - C t₀ x₀ u) + λ V = 0` for `nonautonomousCtsValueFun`.
- `Dynamics.eikonal_hamiltonian_eq_norm_sub_one`, `Dynamics.evolutionaryEikonal_of_hasGradientAt`, `Dynamics.staticEikonal_of_timeIndep`: Eikonal Hamiltonian evaluation `‖gx‖ - 1`, algebraic reduction to `-vt + ‖gx‖ = 1`, and specialization to `‖gx‖ = 1` when `vt = 0`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.EvolutionaryEikonal (Continuous-Time Augmentation and Evolutionary Eikonal PDEs). (15 declarations; White & White 1989; Rockafellar & Wets 1998)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.EvolutionaryEikonal (Continuous-Time Augmentation and Evolutionary Eikonal PDEs). (6 declarations; White & White 1989; Rockafellar & Wets 1998)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Kruzhkov Transform and Undiscounted Shortest-Path Dynamic Programming

`PaperLib.Optimization.DynamicProgramming.KruzhkovTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/KruzhkovTransform.lean) · 75 public theorems · 17 definitions · 1,339 lines

Kruzhkov exponential rescaling between `[0, ∞]` (`ℝ≥0∞`) and `[0, 1]` (`ℝ`), time-dependent discrete reach-avoid shortest-path value functions over arbitrary state and action types `S, U`, the clamped Kruzhkov dynamic programming contraction operator on `lp (fun _ : ℕ × S ↦ ℝ) ⊤`, monotone convergence from target indicator `χ_{ΩT}` to the exact Kruzhkov-transformed reach cost, exact finite-dimensional periodic and static-tail reductions, and non-vacuity and sharpness witnesses:

1. **Kruzhkov transform bijection (`Dynamics.kruzhkovTransform`, `Dynamics.invKruzhkov`)**: antitone inverse pair between `ℝ≥0∞` and `[0, 1] ⊆ ℝ` mapping `⊤ ↦ 0`, `0 ↦ 1`, addition of `ENNReal.ofReal r` to multiplication by `Real.exp (-r)`, and `iInf` to `sSup`.
2. **Time-dependent reach-avoid shortest path (`Dynamics.IsReachInSteps`, `Dynamics.reachCost`)**: minimum-step arrival time `m * ENNReal.ofReal h` along `PaperLib.Dynamics.stateRollout` remaining in `ΩS (k₀ + j)` for `j < m` and hitting `ΩT` at step `m`, plus the `ℝ≥0∞` Bellman equation.
3. **Clamped Kruzhkov DP contraction (`Dynamics.kruzhkovIndexedStep`, `Dynamics.kruzhkovStepFun`, `Dynamics.kruzhkovOp`)**: target clamping to `1` on `ΩT`, exterior clamping to `0` off `ΩT ∪ ΩS k`, `Real.exp (-h)`-contraction on `lp (fun _ : ℕ × S ↦ ℝ) ⊤` for `0 < h`, monotone iteration from `kruzhkovInit`, and uniform geometric error bound `(Real.exp (-h)) ^ m`.
4. **Exact reach-cost equivalence (`Dynamics.kruzhkovIter_eq_kruzhkovTransform_bounded`, `Dynamics.kruzhkovVal_eq_kruzhkovTransform_reachCost`)**: finite-horizon correspondence via `boundedReachCost` and identification of `kruzhkovVal` with `kruzhkovTransform ∘ reachCost`.
5. **Periodic and static-tail reductions (`Dynamics.kruzhkovPeriodicStepOp`, `Dynamics.kruzhkovStaticStepOp`)**: exact `Fin K × S` and `Fin (K + 1) × S` contractions recovering `kruzhkovVal` when `ΩS` is `K`-periodic or constant from `K` onward.
6. **Witnesses (`Dynamics.reachAvoid1D_kruzhkov_witness`, `Dynamics.periodic_and_static_kruzhkov_witness`)**: concrete 1D reach-avoid shortest-path witness on `ℝ` and periodic/static-tail finite-reduction witness on `ℤ`.

**Main declarations**

- `Dynamics.kruzhkovTransform`, `Dynamics.kruzhkovTransform_def`, `Dynamics.kruzhkovTransform_top`, `Dynamics.kruzhkovTransform_zero`, `Dynamics.kruzhkovTransform_of_ne_top`, `Dynamics.kruzhkovTransform_ofReal`, `Dynamics.kruzhkovTransform_nonneg`, `Dynamics.kruzhkovTransform_le_one`, `Dynamics.kruzhkovTransform_mem_Icc`, `Dynamics.kruzhkovTransform_eq_zero_iff`, `Dynamics.kruzhkovTransform_antitone`, `Dynamics.kruzhkovTransform_add_ofReal`, `Dynamics.kruzhkovTransform_iInf`.
- `Dynamics.invKruzhkov`, `Dynamics.invKruzhkov_def`, `Dynamics.invKruzhkov_nonpos`, `Dynamics.invKruzhkov_one`, `Dynamics.invKruzhkov_of_pos`, `Dynamics.invKruzhkov_antitone`, `Dynamics.invKruzhkov_kruzhkovTransform`, `Dynamics.kruzhkovTransform_invKruzhkov`, `Dynamics.invKruzhkov_sSup`.
- `Dynamics.IsReachInSteps`, `Dynamics.isReachInSteps_iff`, `Dynamics.isReachInSteps_zero_iff`, `Dynamics.isReachInSteps_succ_iff`, `Dynamics.reachCost`, `Dynamics.reachCost_def`, `Dynamics.reachCost_le`, `Dynamics.reachCost_of_mem_target`, `Dynamics.reachCost_of_notMem`, `Dynamics.reachCost_of_notMem_target_of_mem_domain`, `Dynamics.reachCost_eq_bellman`.
- `Dynamics.kruzhkovIndexedStep`, `Dynamics.kruzhkovIndexedStep_def`, `Dynamics.memℓp_kruzhkovIndexedStep`, `Dynamics.kruzhkovIndexedOp`, `Dynamics.kruzhkovIndexedOp_apply`, `Dynamics.dist_kruzhkovIndexedOp_le`, `Dynamics.contractingWith_kruzhkovIndexedOp`, `Dynamics.kruzhkovIndexedVal_eq_kruzhkovVal`.
- `Dynamics.kruzhkovStepFun`, `Dynamics.kruzhkovStepFun_def`, `Dynamics.kruzhkovStepFun_of_mem_target`, `Dynamics.kruzhkovStepFun_of_mem_domain`, `Dynamics.kruzhkovStepFun_of_notMem`, `Dynamics.kruzhkovStepFun_mem_Icc`, `Dynamics.kruzhkovStepFun_mono`, `Dynamics.kruzhkovInit`, `Dynamics.kruzhkovInit_def`, `Dynamics.kruzhkovInit_of_mem`, `Dynamics.kruzhkovInit_of_notMem`, `Dynamics.kruzhkovInit_mem_Icc`, `Dynamics.kruzhkovOp`, `Dynamics.kruzhkovOp_def`, `Dynamics.kruzhkovOp_apply`, `Dynamics.dist_kruzhkovOp_le`, `Dynamics.contractingWith_kruzhkovOp`, `Dynamics.kruzhkovVal`, `Dynamics.kruzhkovVal_isFixedPt`, `Dynamics.kruzhkovVal_eq_of_isFixedPt`, `Dynamics.kruzhkovIter`, `Dynamics.kruzhkovIter_def`, `Dynamics.kruzhkovIter_zero`, `Dynamics.kruzhkovIter_succ`, `Dynamics.kruzhkovIter_mem_Icc`, `Dynamics.kruzhkovIter_mono`, `Dynamics.kruzhkovIterLp`, `Dynamics.kruzhkovIterLp_apply`, `Dynamics.kruzhkovVal_mem_Icc`, `Dynamics.dist_kruzhkovIterLp_kruzhkovVal_le`, `Dynamics.kruzhkovIter_le_kruzhkovVal`.
- `Dynamics.boundedReachCost`, `Dynamics.boundedReachCost_def`, `Dynamics.boundedReachCost_le`, `Dynamics.kruzhkovIter_eq_kruzhkovTransform_bounded`, `Dynamics.kruzhkovVal_eq_kruzhkovTransform_reachCost`, `Dynamics.invKruzhkov_kruzhkovVal_eq_reachCost`.
- `Dynamics.kruzhkovPeriodicStepOp`, `Dynamics.kruzhkovPeriodicStepOp_apply`, `Dynamics.contractingWith_kruzhkovPeriodicStepOp`, `Dynamics.kruzhkovPeriodicVal`, `Dynamics.kruzhkovPeriodicVal_isFixedPt`, `Dynamics.kruzhkovPeriodicVal_eq_kruzhkovVal`, `Dynamics.kruzhkovStaticStepOp`, `Dynamics.kruzhkovStaticStepOp_apply`, `Dynamics.contractingWith_kruzhkovStaticStepOp`, `Dynamics.kruzhkovStaticVal`, `Dynamics.kruzhkovStaticVal_isFixedPt`, `Dynamics.kruzhkovStaticVal_eq_kruzhkovVal`.
- `Dynamics.reachAvoid1D_kruzhkov_witness`, `Dynamics.periodic_and_static_kruzhkov_witness`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.KruzhkovTransform (Kruzhkov Transform and Undiscounted Shortest-Path Dynamic Programming). (15 declarations; White & White 1989; Rockafellar & Wets 1998)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.KruzhkovTransform (Kruzhkov Transform and Undiscounted Shortest-Path Dynamic Programming). (15 declarations; White & White 1989; Rockafellar & Wets 1998)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.KruzhkovTransform (Kruzhkov Transform and Undiscounted Shortest-Path Dynamic Programming). (15 declarations; White & White 1989; Rockafellar & Wets 1998)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.KruzhkovTransform (Kruzhkov Transform and Undiscounted Shortest-Path Dynamic Programming). (15 declarations; White & White 1989; Rockafellar & Wets 1998)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.KruzhkovTransform (Kruzhkov Transform and Undiscounted Shortest-Path Dynamic Programming). (15 declarations; White & White 1989; Rockafellar & Wets 1998)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Min-Plus Matrix Algebra, Layered Shortest Paths, and DAG Dynamic Programming

`PaperLib.Optimization.DynamicProgramming.MinPlus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/MinPlus.lean) · 55 public theorems · 10 definitions · 1,291 lines

Reusable min-plus matrix-vector algebra over `WithTop α`, two-level action/route reduction, zero/top-padding invariance, multi-stage layered transition products and shortest paths, strict upper-triangular DAG forward dynamic programming with a bridge to `Quiver.shortestPathDist`, and explicit `WithTop ℝ` witnesses.

**Main declarations**

- `Optimization.minPlusDot`, `Optimization.minPlusDot_def`, `Optimization.minPlusDot_apply`, `Optimization.minPlusDot_comm`.
- `Optimization.minPlusMulVec`, `Optimization.minPlusMulVec_def`, `Optimization.minPlusMulVec_apply`, `Optimization.minPlusMul`, `Optimization.minPlusMul_def`, `Optimization.minPlusMul_apply`, `Optimization.minPlusId`, `Optimization.minPlusId_def`, `Optimization.minPlusId_apply`.
- `Optimization.top_minPlusMulVec`, `Optimization.minPlusMulVec_top`, `Optimization.minPlusMulVec_minPlusId`, `Optimization.minPlusId_minPlusMul`, `Optimization.minPlusMul_minPlusId`, `Optimization.minPlusMul_assoc`, `Optimization.minPlusMulVec_minPlusMul`, `Optimization.const_add_minPlusMulVec`, `Optimization.minPlusMulVec_add_const`, `Optimization.minPlusMulVec_mono`, `Optimization.minPlusMulVec_inf`.
- `Optimization.trop_minPlusMulVec`, `Optimization.trop_minPlusMul`, `Optimization.trop_minPlusId`.
- `Optimization.minPlus_twoLevel_reduction`.
- `Optimization.padMinPlusVec`, `Optimization.padMinPlusVec_def`, `Optimization.padMinPlusVec_apply`, `Optimization.padMinPlusMat`, `Optimization.padMinPlusMat_def`, `Optimization.padMinPlusMat_apply`, `Optimization.minPlusMulVec_padMinPlusMat`, `Optimization.minPlusMul_padMinPlusMat`.
- `Optimization.minPlusChainPropagate`, `Optimization.minPlusChainPropagate_def`, `Optimization.minPlusChainPropagate_zero`, `Optimization.minPlusChainPropagate_succ`, `Optimization.minPlusChainProduct`, `Optimization.minPlusChainProduct_def`, `Optimization.minPlusChainProduct_of_not_le`, `Optimization.minPlusChainProduct_self`, `Optimization.minPlusChainProduct_succ_of_le`, `Optimization.minPlusChainProduct_succ_self`, `Optimization.minPlusChainProduct_trans`, `Optimization.minPlusChainPropagate_eq_minPlusMulVec`, `Optimization.minPlusChainProduct_eq_inf_pathCost`, `Optimization.inf_minPlusChainPropagate_eq_inf_pathCost`.
- `Optimization.dagForwardDP`, `Optimization.dagForwardDP_zero`, `Optimization.dagForwardDP_pos`, `Optimization.dagForwardDP_pos_eq_minPlusMulVec`, `Optimization.dagForwardDP_eq_inf_chainCost`, `Optimization.dagForwardDP_isGLB_chainCost`, `Optimization.dagForwardDP_eq_iInf_chainCost`, `Optimization.dagQuiver`, `Optimization.dagQuiver_def`, `Optimization.dagQuiver_isConservativeWeight`, `Optimization.dagForwardDP_eq_shortestPathDist`, `Optimization.dagForwardDP_coe_eq_shortestPathDist`.
- `Optimization.minPlusMulVec_fin3_fin2_example`, `Optimization.exists_minPlusMulVec_fin3_fin2_witness`, `Optimization.padMinPlus_fin3_fin2_example`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.MinPlus (Min-Plus Matrix Algebra, Layered Shortest Paths, and DAG Dynamic Programming). (15 declarations; White & White 1989; Ye 2011)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.MinPlus (Min-Plus Matrix Algebra, Layered Shortest Paths, and DAG Dynamic Programming). (15 declarations; White & White 1989; Ye 2011)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.MinPlus (Min-Plus Matrix Algebra, Layered Shortest Paths, and DAG Dynamic Programming). (15 declarations; White & White 1989; Ye 2011)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.MinPlus (Min-Plus Matrix Algebra, Layered Shortest Paths, and DAG Dynamic Programming). (10 declarations; White & White 1989; Ye 2011)

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*; [Ye 2011](https://doi.org/10.1287/moor.1110.0516), *The Simplex and Policy-Iteration Methods Are Strongly Polynomial for the Markov Decision Problem with a Fixed Discount Rate*


### Scenario-Batched Dynamic Programming Recourse and Bundled `FiniteHorizonDP` API

`PaperLib.Optimization.DynamicProgramming.Recourse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/Recourse.lean) · 38 public theorems · 18 definitions · 753 lines

This module connects finite-horizon deterministic-transition dynamic programming to two-stage stochastic optimization (`Optimization.recourseObjective`) and sample average approximation (`ProbabilityTheory.saaIndexedObjective`), establishes block-diagonal scenario-batched min-plus value decoupling, Wait-and-See lower bounds, and convexity/concavity preservation for scenario-batched dynamic programming recourse, and provides the bundled `Optimization.FiniteHorizonDP` API together with an explicit two-stage `WithTop ℝ` witness.

**Main definitions**

- `Optimization.scenarioDPRecourse`: scenario-weighted expected dynamic programming recourse objective across finite scenario space `Ω`.
- `Optimization.dpBatchedTransitionMatrix`, `Optimization.dpBatchedBackwardValue`: block-diagonal scenario-batched transition matrix and backward min-plus value recursion on `Ω × S t`.
- `Optimization.FiniteHorizonDP`: bundled finite-horizon dynamic program packaging state/action cardinalities, initial state, deterministic transition map, and stage costs, together with `FiniteHorizonDP.State`, `FiniteHorizonDP.Action`, `FiniteHorizonDP.transitionMatrix`, `FiniteHorizonDP.forwardValue`, `FiniteHorizonDP.transitionForwardValue`, `FiniteHorizonDP.backwardValue`, `FiniteHorizonDP.Trajectory`, `FiniteHorizonDP.trajectoryCost`, and `FiniteHorizonDP.chainMatrix`.
- `Optimization.twoStageWitnessDP`: explicit two-stage `FiniteHorizonDP 2 ℝ` instance built from `witnessStateCard`, `witnessActCard`, `witnessNextState`, and `witnessStageCost`.

**Main results**

- `Optimization.scenarioDPRecourse_eq_recourseObjective`, `Optimization.scenarioDPRecourse_eq_recourseObjective_of_nonempty`, `Optimization.scenarioDPRecourse_uniformWeights_eq_saaIndexedObjective`: exact bridges from scenario-batched dynamic programming recourse to two-stage stochastic recourse and SAA.
- `Optimization.dpBatchedBackwardValue_eq`: block-diagonal decoupling of batched backward dynamic programming across scenarios.
- `Optimization.waitAndSeeVal_le_scenarioDPRecourse`: Wait-and-See perfect-information lower bound for scenario-batched dynamic programming recourse.
- `Optimization.convexOn_scenarioDPRecourse`, `Optimization.concaveOn_scenarioDPRecourse`: fixed-policy convexity preservation and general finite-action concavity preservation.
- `FiniteHorizonDP.forwardValue_eq_transitionForwardValue`, `FiniteHorizonDP.forwardValue_succ_eq_minPlusMulVec`, `FiniteHorizonDP.transitionForwardValue_eq_minPlusChainPropagate`, `FiniteHorizonDP.forwardValue_eq_inf_trajectoryCost`, `FiniteHorizonDP.backwardValue_eq_inf_forwardValue_last`: bundled min-plus transition collapse and forward–backward optimality theorems.
- `Optimization.twoStageWitnessDP_summary`: joint verification of forward, backward, and min-plus transition values on `twoStageWitnessDP`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.Recourse (Scenario-Batched Dynamic Programming Recourse and Bundled FiniteHorizonDP API). (15 declarations; White & White 1989; Carøe & Schultz 1999)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.Recourse (Scenario-Batched Dynamic Programming Recourse and Bundled FiniteHorizonDP API). (15 declarations; White & White 1989; Carøe & Schultz 1999)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.Recourse (Scenario-Batched Dynamic Programming Recourse and Bundled FiniteHorizonDP API). (8 declarations; White & White 1989; Carøe & Schultz 1999)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*; [Carøe & Schultz 1999](https://doi.org/10.1016/s0167-6377(98)00050-9), *Dual decomposition in stochastic integer programming*


### State-Space Clustering Error Propagation and Value-Function Convergence

`PaperLib.Optimization.DynamicProgramming.StateClustering.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/StateClustering/Convergence.lean) · 42 public theorems · 17 definitions · 1,488 lines

Flags: 2 formalization caveats

Convergence analysis and quantitative error bounds for $\ell_\infty$ state-space clustering in continuous-time piecewise-autonomous dynamic programming (`PaperLib.StateClusteringDP`):

1. **Cluster bounding-box diameter and centroid approximation**: `PaperLib.StateClusteringDP.ClusterInvariant`, diameter bound `PaperLib.StateClusteringDP.clusterStateList_diameter_le` ($\|\overline{N} - \underline{N}\|_\infty \le \varepsilon$), centroid approximation guarantee `PaperLib.StateClusteringDP.exists_cluster_dist_centroid_le` ($\|x - \mu_c\|_\infty \le \varepsilon$), and nearest-centroid projection `PaperLib.StateClusteringDP.nearestCentroid`.
2. **Grönwall / Lipschitz flow stability and reachable-set error propagation**: time-horizon flow stability `PaperLib.StateClusteringDP.flowOfLipschitz_dist_le`, running-cost integral perturbation bound `PaperLib.StateClusteringDP.runningCost_integral_sub_le`, reachable-set error propagation for both cluster-then-propagate (`PaperLib.StateClusteringDP.clusteredReachableStates_approx_error`) and propagate-then-cluster (`PaperLib.StateClusteringDP.forwardClusteredStates_approx_error`, matching the exact exponential-sum error recursion).
3. **Clustered Bellman value iteration and $\mathcal{O}(\varepsilon)$ suboptimality bounds**: `PaperLib.StateClusteringDP.clusteredBellmanValue`, `PaperLib.StateClusteringDP.clusteredBellmanPolicy`, `PaperLib.StateClusteringDP.clusteredBellmanRollout`, global value error bound `PaperLib.StateClusteringDP.clusteredBellmanValue_suboptimality_bound`, rollout policy suboptimality bound `PaperLib.StateClusteringDP.clusteredBellmanRollout_suboptimality_bound`, exactness at $\varepsilon = 0$, and $\varepsilon \to 0^+$ convergence (`PaperLib.StateClusteringDP.tendsto_clusteredBellmanValue_zero`, `PaperLib.StateClusteringDP.tendsto_pricingPlanObjective_clusteredBellmanRollout`).

**Main declarations**

- `PaperLib.StateClusteringDP.ClusterInvariant`, `PaperLib.StateClusteringDP.clusterStateList_diameter_le`, `PaperLib.StateClusteringDP.exists_cluster_dist_centroid_le`, `PaperLib.StateClusteringDP.nearestCluster`, `PaperLib.StateClusteringDP.nearestCentroid`, `PaperLib.StateClusteringDP.dist_nearestCentroid_le`.
- `PaperLib.StateClusteringDP.flowOfLipschitz_dist_le`, `PaperLib.StateClusteringDP.runningCost_integral_sub_le`, `PaperLib.StateClusteringDP.clusteredStateErrorBound`, `PaperLib.StateClusteringDP.clusteredReachableStates_approx_error`, `PaperLib.StateClusteringDP.forwardClusteredStates`, `PaperLib.StateClusteringDP.forwardStateErrorBound`, `PaperLib.StateClusteringDP.forwardClusteredStates_approx_error`.
- `PaperLib.StateClusteringDP.clusteredBellmanValue`, `PaperLib.StateClusteringDP.clusteredBellmanPolicy`, `PaperLib.StateClusteringDP.clusteredBellmanRollout`, `PaperLib.StateClusteringDP.clusteredBellmanValue_suboptimality_bound`, `PaperLib.StateClusteringDP.clusteredBellmanRollout_suboptimality_bound`, `PaperLib.StateClusteringDP.tendsto_clusteredBellmanValue_zero`, `PaperLib.StateClusteringDP.tendsto_pricingPlanObjective_clusteredBellmanRollout`.

**Literature-linked results**

- *theorem, close match* — Sup-norm cluster diameter bounds, Lipschitz ODE flow stability, reachable-set Hausdorff approximation bounds, and O(epsilon) value-function and closed-loop rollout error guarantees. (42 declarations; Capuzzo-Dolcetta 1983; Bellman & Dreyfus 1959)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Capuzzo-Dolcetta 1983](https://doi.org/10.1007/bf01448394), *On a discrete approximation of the Hamilton-Jacobi equation of dynamic programming*; [Bellman & Dreyfus 1959](https://doi.org/10.1090/s0025-5718-1959-0107376-8), *Functional approximations and dynamic programming*


### Continuous-Time Piecewise-Autonomous Dynamic Programming and State Clustering

`PaperLib.Optimization.DynamicProgramming.StateClustering.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/StateClustering/Defs.lean) · 55 public theorems · 34 definitions · 1,488 lines

Flags: 2 formalization caveats

Foundational definitions, trajectory semigroup and uniqueness theorems, exact backward Bellman optimality, and online $\ell_\infty$ state-space clustering for finite-horizon continuous-time controlled dynamical systems with discrete epoch decisions:

1. **$\ell_\infty$ state space and epoch time grids**: `PaperLib.StateClusteringDP.StateVec` as the Banach space `PiLp ⊤ (fun _ : Fin r ↦ ℝ)` equipped with the supremum norm, and `PaperLib.StateClusteringDP.EpochGrid` for monotone decision-epoch partitions $\tau_0 \le \tau_1 \le \dots \le \tau_S$.
2. **Piecewise-autonomous controlled ODE trajectories**: `PaperLib.StateClusteringDP.IsEpochTrajectory`, canonical flow state sequence `PaperLib.StateClusteringDP.epochFlowState`, canonical continuous-time flow trajectory `PaperLib.StateClusteringDP.epochFlowTrajectory`, existence (`isEpochTrajectory_epochFlowTrajectory`), uniqueness on $[\tau_0, \tau_S]$ via `TauCeti.eq_flowOfLipschitz_of_isIntegralCurveOn` (`eq_epochFlowTrajectory_of_isEpochTrajectory`), and the Markov semigroup transition identity (`epochFlowTrajectory_semigroup`).
3. **Exact pricing dynamic program and Bellman optimality**: `PaperLib.StateClusteringDP.PricingProgram`, trajectory and plan objectives (`trajectoryObjective`, `pricingPlanObjective`), backward Bellman value iteration (`bellmanValue`), optimal feedback policy (`bellmanPolicy`) and rollout (`bellmanRollout`), and exact dynamic programming optimality (`bellmanRollout_isOptimal`, `bellmanValue_zero_eq_min`, `bellmanValue_zero_eq_sInf`).
4. **Online $\ell_\infty$ state clustering and reachable state sets**: `PaperLib.StateClusteringDP.StateCluster` with centroid `StateCluster.centroid`, online bounding-box assignment `assignStateCluster`, sequential clustering `clusterStateList`, exact reachable state sets `exactReachableStates` ($\mathcal{N}_s^*$), and clustered reachable state lists `clusteredReachableStates` ($\mathcal{N}_s$).

**Main declarations**

- `PaperLib.StateClusteringDP.StateVec`, `PaperLib.StateClusteringDP.EpochGrid`, `PaperLib.StateClusteringDP.IsEpochTrajectory`, `PaperLib.StateClusteringDP.epochFlowState`, `PaperLib.StateClusteringDP.epochFlowTrajectory`, `PaperLib.StateClusteringDP.isEpochTrajectory_epochFlowTrajectory`, `PaperLib.StateClusteringDP.eq_epochFlowTrajectory_of_isEpochTrajectory`, `PaperLib.StateClusteringDP.epochFlowTrajectory_semigroup`.
- `PaperLib.StateClusteringDP.PricingProgram`, `PaperLib.StateClusteringDP.trajectoryObjective`, `PaperLib.StateClusteringDP.pricingPlanObjective`, `PaperLib.StateClusteringDP.bellmanStepValue`, `PaperLib.StateClusteringDP.bellmanValue`, `PaperLib.StateClusteringDP.bellmanPolicy`, `PaperLib.StateClusteringDP.bellmanRollout`, `PaperLib.StateClusteringDP.bellmanRollout_isOptimal`, `PaperLib.StateClusteringDP.bellmanValue_zero_eq_min`, `PaperLib.StateClusteringDP.bellmanValue_zero_eq_sInf`.
- `PaperLib.StateClusteringDP.StateCluster`, `PaperLib.StateClusteringDP.StateCluster.centroid`, `PaperLib.StateClusteringDP.clusterMargin`, `PaperLib.StateClusteringDP.singletonStateCluster`, `PaperLib.StateClusteringDP.updateStateCluster`, `PaperLib.StateClusteringDP.assignStateCluster`, `PaperLib.StateClusteringDP.clusterStateList`, `PaperLib.StateClusteringDP.exactReachableStates`, `PaperLib.StateClusteringDP.clusteredReachableStates`.

**Literature-linked results**

- *theorem, close match* — Existence, uniqueness, and semigroup property of piecewise-autonomous Lipschitz ODE trajectories and exact backward Bellman optimality over finite epoch grids. (55 declarations; Capuzzo-Dolcetta 1983; Bellman & Dreyfus 1959)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Capuzzo-Dolcetta 1983](https://doi.org/10.1007/bf01448394), *On a discrete approximation of the Hamilton-Jacobi equation of dynamic programming*; [Bellman & Dreyfus 1959](https://doi.org/10.1090/s0025-5718-1959-0107376-8), *Functional approximations and dynamic programming*


### Admissible Dynamic Programming Trajectories and Bellman's Principle of Optimality

`PaperLib.Optimization.DynamicProgramming.Trajectory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicProgramming/Trajectory.lean) · 20 public theorems · 19 definitions · 764 lines

Admissible state-action prefix trajectories `Optimization.DPTrajectory` and suffix trajectories `Optimization.DPTailTrajectory` for finite-horizon deterministic-transition dynamic programs, cumulative trajectory costs, forward and backward value-to-trajectory minimum identities, stepwise Bellman optimality characterization, and existence of optimal trajectories.

**Main declarations**

- **Prefix trajectories**: `Optimization.DPTrajectory`, `DPTrajectory.ext`, `DPTrajectory.initState`, `DPTrajectory.lastState`, `DPTrajectory.nil`, `DPTrajectory.nil_initState`, `DPTrajectory.nil_lastState`, `Optimization.dpSnocState`, `dpSnocState_of_le`, `dpSnocState_last`, `Optimization.dpSnocAction`, `DPTrajectory.snoc`, `DPTrajectory.snoc_initState`, `DPTrajectory.snoc_lastState`, `Optimization.dpTrajectoryZeroEquiv`, `Optimization.dpTrajectorySuccEquiv`, `Optimization.instFintypeDPTrajectory`, `Optimization.dpTrajectoryCost`, `dpTrajectoryCost_def`, `dpTrajectoryCost_apply`, `dpTrajectoryCost_nil`, `dpTrajectoryCost_snoc`.
- **Suffix (tail) trajectories**: `Optimization.dpTailBundle`, `Optimization.DPTailTrajectory`, `DPTailTrajectory.initState`, `Optimization.dpTailLastEquiv`, `Optimization.dpTailCastEquiv`, `Optimization.instFintypeDPTailTrajectory`, `Optimization.dpTailCost`, `dpTailCost_def`, `dpTailCost_last`, `dpTailCost_apply`.
- **Trajectory optimality theorems**: `Optimization.dpForwardValue_eq_inf_trajectoryCost`, `Optimization.dpBackwardValue_eq_inf_tailCost`, `Optimization.dpBackwardValue_zero_eq_inf_trajectoryCost`, `Optimization.dpBackwardValue_zero_eq_inf_pointInit`, `Optimization.dpTrajectoryCost_eq_dpBackwardValue_iff`, `Optimization.exists_optimal_dpTrajectory`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.Trajectory (Admissible Dynamic Programming Trajectories and Bellman's Principle of Optimality). (15 declarations; White & White 1989; Ye 2011)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicProgramming.Trajectory (Admissible Dynamic Programming Trajectories and Bellman's Principle of Optimality). (5 declarations; White & White 1989; Ye 2011)

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [White & White 1989](https://doi.org/10.1016/0377-2217(89)90348-2), *Markov decision processes*; [Ye 2011](https://doi.org/10.1287/moor.1110.0516), *The Simplex and Policy-Iteration Methods Are Strongly Polynomial for the Markov Decision Problem with a Fixed Discount Rate*


