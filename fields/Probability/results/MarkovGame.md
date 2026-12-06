# Markov Game

Area `PaperLib.Probability.MarkovGame` of DeepMind's PaperLib: 9 modules, 345 public theorems, 81 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 62 | Discounted Zero-Sum Markov Games, Neumann Resolvents, and Regularized Shapley Duality |
| `Blackwell` | 58 | Blackwell Optimality, Multichain Gain–Bias Potentials, and Best-Response Dynamics |
| `CesaroLimit` | 44 | Cesàro Limiting Matrices, Kemeny–Snell Potentials, and Vanishing-Discount Asymptotics |
| `CirculationFlow` | 27 | Markov Circulation Polytopes, Bellman–Ford Potentials, and Occupation Convergence |
| `DiscountedNash` | 32 | Stationary Mixed Nash Equilibria in Discounted General-Sum Markov Games |
| `FinkEquilibrium` | 22 | Fink's Equilibrium Theorem for Finite $N$-Player Discounted Stochastic Games |
| `Regularized` | 46 | Coupled Regularized Markov Games, Softmax Policies, and Weighted Nikaido–Isoda Gap |
| `Trajectory` | 27 | Single-Controller Stochastic Game Trajectories, Strategies, and Strong Laws |
| `Undiscounted` | 27 | Undiscounted Single-Controller Stochastic Games and Markov Flow Duality |

### Discounted Zero-Sum Markov Games, Neumann Resolvents, and Regularized Shapley Duality

`PaperLib.Probability.MarkovGame.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovGame/Basic.lean) · 62 public theorems · 11 definitions · 1,173 lines

Flags: 1 formalization caveat

This module develops finite-state infinite-horizon discounted two-player zero-sum Markov games and convex-concave policy regularization over canonical transition kernels `P : S → A → B → S → ℝ`, signed costs `c : S → A → B → ℝ`, row-stochastic stationary policies (`ProbabilityTheory.IsStochasticMatrix`), simplex distributions (`ProbabilityTheory.IsProbDist`), and guarded saddle-point values (`IsSaddlePointOn`, `GameTheory.minimaxValue`, `GameTheory.maximinValue`):

1. **Markov game kernels, policies, and `Q`-values**: `IsMarkovGameKernel`, row-simplex bridge `isStochasticMatrix_iff_forall_isProbDist`, induced cost `mgPolicyCost`, transition matrix `mgPolicyTransitionMatrix`, regularizer difference `mgRegTerm`, and continuation matrix `mgQValue` (`norm_mgQValue_sub_le` under `Matrix.Norms.Elementwise`).
2. **Neumann-series resolvent `(1 - γ • M)⁻¹` and visitation distributions**: invertibility, `HasSum`/`Summable`/`tsum` series, sup-norm bound, positivity, monotonicity, constant-vector evaluation, and discounted visitation law `mgVisitationDist`.
3. **Regularized policy evaluation, Performance Difference Lemma, and `τ`-perturbation**: `mgRegPolicyValue`, Bellman identity, resolvent and visitation-distribution Performance Difference Lemmas, asymmetric one-sided `τ`-bounds, and Lipschitz `τ`-stability.
4. **Shapley Bellman contraction, strong duality, and Nash duality gap**: `mgBellmanOp`, `contractingWith_mgBellmanOp`, `mgOptimalValue`, Shapley strong duality `exists_stationary_saddle_of_stage_saddle`, value bounds, `mgDualityGap`, zero-gap saddle characterization, regularization approximation, stage-gap propagation, and witnesses.

**Main declarations**

- `ProbabilityTheory.IsMarkovGameKernel`, `ProbabilityTheory.isStochasticMatrix_iff_forall_isProbDist`, `ProbabilityTheory.mgPolicyCost`, `ProbabilityTheory.mgPolicyTransitionMatrix`, `ProbabilityTheory.mgRegTerm`, `ProbabilityTheory.mgQValue`.
- `ProbabilityTheory.isUnit_one_sub_smul_of_isStochasticMatrix`, `ProbabilityTheory.one_sub_smul_inv_mulVec_eq_tsum`, `ProbabilityTheory.norm_one_sub_smul_inv_mulVec_le`, `ProbabilityTheory.one_sub_smul_inv_mulVec_mono`, `ProbabilityTheory.one_sub_smul_inv_mulVec_const`, `ProbabilityTheory.mgVisitationDist`.
- `ProbabilityTheory.mgRegPolicyValue`, `ProbabilityTheory.mgRegPolicyValue_bellman_eq`, `ProbabilityTheory.mgRegPolicyValue_sub_eq`, `ProbabilityTheory.mgRegPolicyValue_sub_eq_visitation`, `ProbabilityTheory.mgRegPolicyValue_sub_le_of_bounds`, `ProbabilityTheory.norm_mgRegPolicyValue_tau_sub_le`.
- `ProbabilityTheory.mgBellmanOp`, `ProbabilityTheory.contractingWith_mgBellmanOp`, `ProbabilityTheory.mgOptimalValue`, `ProbabilityTheory.exists_stationary_saddle_of_stage_saddle`, `ProbabilityTheory.norm_mgOptimalValue_le`, `ProbabilityTheory.norm_mgOptimalValue_tau_sub_le`, `ProbabilityTheory.mgDualityGap`, `ProbabilityTheory.mgDualityGap_eq_zero_iff`, `ProbabilityTheory.mgDualityGap_zero_le_add`, `ProbabilityTheory.mgDualityGap_le_of_stage_gap`.

**Sources**: [Filar & Vrieze 1996](https://doi.org/10.1007/978-1-4612-4054-9), *Competitive Markov Decision Processes*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Shapley 1953](https://doi.org/10.1073/pnas.39.10.1953), *Stochastic Games*; [Mertikopoulos & Sandholm 2016](https://doi.org/10.1287/moor.2016.0778), *Learning in Games via Reinforcement and Regularization*


### Blackwell Optimality, Multichain Gain–Bias Potentials, and Best-Response Dynamics

`PaperLib.Probability.MarkovGame.Blackwell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovGame/Blackwell.lean) · 58 public theorems · 16 definitions · 1,430 lines

Flags: states conjecture(s)

This module develops Blackwell optimality for finite-state Markov decision processes with state-dependent finite action sets `(A s)_{s ∈ S}`, multichain Howard gain–bias optimality inequalities, modified-bias potentials, and pure Blackwell best-response dynamics in two-player zero-sum Markov games with perfect information:

1. **State-dependent MDP kernels, policies, and discounted values**: `IsStateDepMDPKernel`, `IsStateDepPolicy`, `stateDepPurePolicy`, `stateDepMDPMatrix`, `stateDepMDPReward`, `stateDepDiscountedValue`, Bellman evaluation `stateDepDiscountedValue_bellman_eq`, Abelian limit `tendsto_stateDepDiscountedValue_cesaro`, and fixed-discount pure greedy existence `exists_pure_discountedOptimal_stateDepMDP`.
2. **Blackwell optimality and multichain gain–bias equations**: `IsBlackwellOptimalPolicy`, `IsBlackwellMinOptimalPolicy`, pure existence `exists_pure_isBlackwellOptimalPolicy` and `exists_pure_isBlackwellMinOptimalPolicy`, Cesàro gain optimality `cesaroGain_le_of_isBlackwellOptimalPolicy` and `cesaroGain_ge_of_isBlackwellMinOptimalPolicy`, gain–bias Bellman inequalities `gain_bias_bellman_of_isBlackwellOptimalPolicy` and `gain_bias_bellman_of_isBlackwellMinOptimalPolicy`, modified-bias compression `exists_modified_bias_le_of_gain_bias` and `exists_modified_bias_ge_of_gain_bias`, and the absorbing separation witness `exists_gainOptimal_not_isBlackwellOptimalPolicy`.
3. **Perfect-information zero-sum games and Raghavan–Syed termination**: `IsPerfectInfoPartition`, `IsMutualBlackwellBestResponse`, dual modified-bias potential pairs `exists_modified_bias_pair_of_isMutualBlackwellBestResponse` and `exists_perfectInfo_modified_bias_pair_of_isMutualBlackwellBestResponse`, best-response orbits `IsBlackwellBestResponseOrbit` and `exists_isBlackwellBestResponseOrbit`, finite termination `HasBlackwellBestResponseTermination`, `RaghavanSyedBlackwellTerminationConjecture`, `hasBlackwellBestResponseTermination_of_conjecture`, and single-controller base cases `hasBlackwellBestResponseTermination_of_subsingleton_right` and `hasBlackwellBestResponseTermination_of_subsingleton_left`.

**Main declarations**

- `ProbabilityTheory.IsStateDepMDPKernel`, `ProbabilityTheory.IsStateDepPolicy`, `ProbabilityTheory.stateDepPurePolicy`, `ProbabilityTheory.stateDepMDPMatrix`, `ProbabilityTheory.stateDepMDPReward`, `ProbabilityTheory.stateDepDiscountedValue`, `ProbabilityTheory.stateDepDiscountedValue_bellman_eq`, `ProbabilityTheory.tendsto_stateDepDiscountedValue_cesaro`, `ProbabilityTheory.exists_pure_discountedOptimal_stateDepMDP`.
- `ProbabilityTheory.IsBlackwellOptimalPolicy`, `ProbabilityTheory.IsBlackwellMinOptimalPolicy`, `ProbabilityTheory.exists_pure_isBlackwellOptimalPolicy`, `ProbabilityTheory.exists_pure_isBlackwellMinOptimalPolicy`, `ProbabilityTheory.cesaroGain_le_of_isBlackwellOptimalPolicy`, `ProbabilityTheory.cesaroGain_ge_of_isBlackwellMinOptimalPolicy`, `ProbabilityTheory.gain_bias_bellman_of_isBlackwellOptimalPolicy`, `ProbabilityTheory.gain_bias_bellman_of_isBlackwellMinOptimalPolicy`, `ProbabilityTheory.exists_modified_bias_le_of_gain_bias`, `ProbabilityTheory.exists_modified_bias_ge_of_gain_bias`, `ProbabilityTheory.exists_gainOptimal_not_isBlackwellOptimalPolicy`.
- `ProbabilityTheory.IsPerfectInfoPartition`, `ProbabilityTheory.IsMutualBlackwellBestResponse`, `ProbabilityTheory.exists_modified_bias_pair_of_isMutualBlackwellBestResponse`, `ProbabilityTheory.exists_perfectInfo_modified_bias_pair_of_isMutualBlackwellBestResponse`, `ProbabilityTheory.IsBlackwellBestResponseOrbit`, `ProbabilityTheory.exists_isBlackwellBestResponseOrbit`, `ProbabilityTheory.HasBlackwellBestResponseTermination`, `ProbabilityTheory.RaghavanSyedBlackwellTerminationConjecture`, `ProbabilityTheory.hasBlackwellBestResponseTermination_of_conjecture`, `ProbabilityTheory.hasBlackwellBestResponseTermination_of_subsingleton_right`, `ProbabilityTheory.hasBlackwellBestResponseTermination_of_subsingleton_left`.

**Literature-linked results**

- *conjecture, exact match* — Raghavan-Syed conjecture asserting finite pure Blackwell best-response termination in every finite two-player zero-sum Markov game of perfect information. (1 declaration; Raghavan & Syed 2003)

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Filar & Vrieze 1996](https://doi.org/10.1007/978-1-4612-4054-9), *Competitive Markov Decision Processes*; [Raghavan & Syed 2003](https://doi.org/10.1007/s10107-002-0312-3), *A policy-improvement type algorithm for solving zero-sum two-person stochastic games of perfect information*; [Blackwell 1962](https://doi.org/10.1214/aoms/1177704593), *Discrete Dynamic Programming*; [Veinott 1966](https://doi.org/10.1214/aoms/1177699272), *On Finding Optimal Policies in Discrete Dynamic Programming with No Discounting*


### Cesàro Limiting Matrices, Kemeny–Snell Potentials, and Vanishing-Discount Asymptotics

`PaperLib.Probability.MarkovGame.CesaroLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovGame/CesaroLimit.lean) · 44 public theorems · 5 definitions · 856 lines

Flags: 1 formalization caveat

This module develops the multichain ergodic and vanishing-discount resolvent theory for finite-state row-stochastic matrices `Q : Matrix S S ℝ` (`ProbabilityTheory.IsStochasticMatrix`), without irreducibility or aperiodicity assumptions:

1. **Cesàro matrix averages, direct-sum decomposition, and ergodic convergence**: `(n + 1)`-step Cesàro averages `cesaroAvgMatrix`, entrywise Cesàro limit `cesaroLimitMatrix`, the kernel-image direct-sum decomposition `ℝ^S = ker(1 - Q) ⊕ im(1 - Q)` (`isCompl_ker_range_mulVecLin_one_sub`), entrywise and matrix Cesàro convergence (`tendsto_cesaroAvgMatrix_apply`, `tendsto_cesaroAvgMatrix`), vector Cesàro convergence in `(n + 1)`-step, unshifted `n`-step, and one-step shifted `n`-step forms (`tendsto_cesaroAvgMatrix_mulVec`, `tendsto_inv_nsmul_sum_pow_mulVec`, `tendsto_inv_nsmul_sum_Ico_pow_mulVec`), row-stochasticity, absorbing-projection identities (`Q * Q^* = Q^* * Q = Q^* * Q^* = Q^*`), and uniqueness (`eq_cesaroLimitMatrix_of_tendsto`).
2. **Kemeny–Snell fundamental matrix, deviation operator, and multichain Poisson equation**: invertibility of `1 - Q + Q^*` (`isUnit_one_sub_add_cesaroLimitMatrix`), the Kemeny–Snell fundamental matrix `kemenyFundamentalMatrix`, the Drazin group-inverse deviation matrix `deviationMatrix`, commutation and absorption identities, group-inverse equations (`(1 - Q) * H = H * (1 - Q) = 1 - Q^*`, `Q^* * H = H * Q^* = 0`, `H * (1 - Q) * H = H`), and the multichain vector Poisson equation `one_sub_mulVec_deviationMatrix_add_cesaroLimitMatrix`.
3. **Blackwell vanishing-discount resolvent expansion, `O(1 - γ)` error bound, and Abelian limits**: exact resolvent decomposition `one_sub_smul_inv_mulVec_eq_cesaro_add_deviation`, explicit supremum-norm remainder bound `norm_one_sub_smul_inv_mulVec_sub_cesaro_add_deviation_le`, left-neighborhood `𝓝[<] 1` Abelian limits `tendsto_one_sub_smul_resolvent_mulVec` and `tendsto_resolvent_sub_cesaro_mulVec`, and the periodic two-state flip witness `periodicFlipMatrix`.

**Main declarations**

- `ProbabilityTheory.cesaroAvgMatrix`, `ProbabilityTheory.cesaroLimitMatrix`, `ProbabilityTheory.isCompl_ker_range_mulVecLin_one_sub`, `ProbabilityTheory.tendsto_cesaroAvgMatrix_apply`, `ProbabilityTheory.tendsto_cesaroAvgMatrix`, `ProbabilityTheory.tendsto_cesaroAvgMatrix_mulVec`, `ProbabilityTheory.tendsto_inv_nsmul_sum_pow_mulVec`, `ProbabilityTheory.tendsto_inv_nsmul_sum_Ico_pow_mulVec`, `ProbabilityTheory.isStochasticMatrix_cesaroLimitMatrix`, `ProbabilityTheory.mul_cesaroLimitMatrix`, `ProbabilityTheory.cesaroLimitMatrix_mul`, `ProbabilityTheory.cesaroLimitMatrix_mul_self`, `ProbabilityTheory.cesaroLimitMatrix_mulVec_of_mulVec_eq`, `ProbabilityTheory.mulVec_cesaroLimitMatrix_eq`, `ProbabilityTheory.eq_cesaroLimitMatrix_of_tendsto`.
- `ProbabilityTheory.kemenyFundamentalMatrix`, `ProbabilityTheory.deviationMatrix`, `ProbabilityTheory.isUnit_one_sub_add_cesaroLimitMatrix`, `ProbabilityTheory.mul_kemenyFundamentalMatrix_comm`, `ProbabilityTheory.kemenyFundamentalMatrix_mul_cesaroLimitMatrix`, `ProbabilityTheory.cesaroLimitMatrix_mul_kemenyFundamentalMatrix`, `ProbabilityTheory.one_sub_mul_deviationMatrix`, `ProbabilityTheory.deviationMatrix_mul_one_sub`, `ProbabilityTheory.cesaroLimitMatrix_mul_deviationMatrix`, `ProbabilityTheory.deviationMatrix_mul_cesaroLimitMatrix`, `ProbabilityTheory.deviationMatrix_mul_one_sub_mul_deviationMatrix`, `ProbabilityTheory.cesaroLimitMatrix_mulVec_deviationMatrix`, `ProbabilityTheory.one_sub_mulVec_deviationMatrix_add_cesaroLimitMatrix`.
- `ProbabilityTheory.one_sub_smul_inv_mulVec_eq_cesaro_add_deviation`, `ProbabilityTheory.norm_one_sub_smul_inv_mulVec_sub_cesaro_add_deviation_le`, `ProbabilityTheory.tendsto_one_sub_smul_resolvent_mulVec`, `ProbabilityTheory.tendsto_resolvent_sub_cesaro_mulVec`, `ProbabilityTheory.periodicFlipMatrix`, `ProbabilityTheory.isStochasticMatrix_periodicFlipMatrix`, `ProbabilityTheory.not_exists_tendsto_periodicFlipMatrix_pow`, `ProbabilityTheory.not_exists_tendsto_periodicFlipMatrix_pow_apply`, `ProbabilityTheory.cesaroLimitMatrix_periodicFlipMatrix_apply`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Seneta 1981](https://doi.org/10.1007/0-387-32792-4), *Non-negative Matrices and Markov Chains*; [Meyer 1975](https://doi.org/10.1137/1017044), *The Role of the Group Generalized Inverse in the Theory of Finite Markov Chains*; [Veinott 1969](https://doi.org/10.1214/aoms/1177697379), *Discrete Dynamic Programming with Sensitive Discount Optimality Criteria*; [Blackwell 1962](https://doi.org/10.1214/aoms/1177704593), *Discrete Dynamic Programming*


### Markov Circulation Polytopes, Bellman–Ford Potentials, and Occupation Convergence

`PaperLib.Probability.MarkovGame.CirculationFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovGame/CirculationFlow.lean) · 27 public theorems · 7 definitions · 998 lines

Flags: 1 formalization caveat

This module develops finite-state Markov circulation flows, shortest-walk potential duality, strongly connected circulation component decomposition, and pathwise occupation convergence for the induced Markov transition kernel:

1. **Markov circulation polytope (`IsMarkovFlow`)**: probability distributions $\rho$ on $J \times J$ satisfying flow conservation $\sum_k \rho(k, s) = \sum_j \rho(s, j)$ at every state $s \in J$, pure diagonal circulations (`isMarkovFlow_pure_diag`), uniform cycle flows (`cycleFlow`, `isMarkovFlow_cycle`), convexity (`convex_markovFlowSet`), compactness (`isCompact_markovFlowSet`), nonemptiness (`nonempty_markovFlowSet`), and polyhedral realization (`markovFlowSet_eq_polyhedron` via `TauCeti.polyhedron`).
2. **Bellman–Ford negative-cycle potential lemma**: `exists_potential_le_of_forall_isMarkovFlow_nonneg`, showing that nonnegativity of a matrix cost $c$ against all Markov circulation flows yields a node potential $w : J \to \mathbb{R}$ with $w(k) - w(j) \le c(k, j)$ for all $k, j \in J$.
3. **Strongly connected circulation component decomposition**: `exists_stronglyConnected_isMarkovFlow_le`, decomposing any Markov flow to extract a nonempty strongly connected circulation component $(C, \rho')$ improving the row-supremum objective.
4. **Induced Markov kernel and occupation convergence**: `flowTransitionPMF`, `flowTransitionKernel`, stationarity of the marginal row law (`invariant_flowTransitionKernel`), and almost-sure occupation-frequency convergence (`ae_tendsto_visitCount_div_flowTransitionKernel`) from every initial state $s_0 \in J$.
5. **Non-vacuity and sharpness witnesses**: `exists_nontrivial_isMarkovFlow`, `exists_not_isMarkovFlow`, and `exists_nontrivial_potential_witness`.

**Main declarations**

- `ProbabilityTheory.IsMarkovFlow`, `ProbabilityTheory.isMarkovFlow_def`, `ProbabilityTheory.isMarkovFlow_iff`, `ProbabilityTheory.IsMarkovFlow.nonneg`, `ProbabilityTheory.IsMarkovFlow.sum_eq_one`, `ProbabilityTheory.IsMarkovFlow.flow_eq`, `ProbabilityTheory.IsMarkovFlow.le_one`, `ProbabilityTheory.isMarkovFlow_pure_diag`, `ProbabilityTheory.cycleFlow`, `ProbabilityTheory.cycleFlow_def`, `ProbabilityTheory.cycleFlow_apply`, `ProbabilityTheory.sum_cycleFlow_mul`, `ProbabilityTheory.isMarkovFlow_cycle`, `ProbabilityTheory.convex_markovFlowSet`, `ProbabilityTheory.isCompact_markovFlowSet`, `ProbabilityTheory.nonempty_markovFlowSet`, `ProbabilityTheory.markovFlowSet_eq_polyhedron`, `ProbabilityTheory.exists_potential_le_of_forall_isMarkovFlow_nonneg`, `ProbabilityTheory.exists_stronglyConnected_isMarkovFlow_le`, `ProbabilityTheory.flowTransitionPMF`, `ProbabilityTheory.flowTransitionPMF_apply_of_mem`, `ProbabilityTheory.flowTransitionPMF_apply_of_notMem`, `ProbabilityTheory.flowTransitionKernel`, `ProbabilityTheory.flowTransitionKernel_def`, `ProbabilityTheory.instIsMarkovKernelFlowTransitionKernel`, `ProbabilityTheory.flowTransitionKernel_apply_singleton`, `ProbabilityTheory.isProbabilityMeasure_sum_dirac_of_isMarkovFlow`, `ProbabilityTheory.invariant_flowTransitionKernel`, `ProbabilityTheory.ae_tendsto_visitCount_div_flowTransitionKernel`, `ProbabilityTheory.exists_nontrivial_isMarkovFlow`, `ProbabilityTheory.exists_not_isMarkovFlow`, `ProbabilityTheory.exists_nontrivial_potential_witness`.

**Sources**: [Filar & Vrieze 1996](https://doi.org/10.1007/978-1-4612-4054-9), *Competitive Markov Decision Processes*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Karp 1978](https://doi.org/10.1016/0012-365x(78)90011-0), *A characterization of the minimum cycle mean in a digraph*; [Raghavan & Syed 2002](https://doi.org/10.1287/moor.27.2.384.318), *Computing Stationary Nash Equilibria of Undiscounted Single-Controller Stochastic Games*


### Stationary Mixed Nash Equilibria in Discounted General-Sum Markov Games

`PaperLib.Probability.MarkovGame.DiscountedNash` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovGame/DiscountedNash.lean) · 32 public theorems · 6 definitions · 952 lines

Flags: 1 formalization caveat

This module establishes Fink's (1964) theorem on the existence of stationary mixed Nash equilibria in finite-state, finite-action two-player general-sum discounted Markov games under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Unregularized discounted policy value**: `mgDiscPolicyValue`, its identification with the unregularized limit `τ = 0` of `mgRegPolicyValue`, its Bellman policy-evaluation equation, superharmonic and subharmonic comparison, Bellman uniqueness, Neumann-resolvent policy perturbation bound `mgDiscPolicyValue_sub_le`, and continuity `continuousOn_mgDiscPolicyValue` on the product of row-stochastic policy polytopes.
2. **Single-player best-response MDP Bellman operator**: fixing an opponent policy `y`, the stage action-value `mgBestResponseQOfVal`, Bellman maximization operator `mgBestResponseBellmanOp`, sup-norm contraction `contractingWith_mgBestResponseBellmanOp`, optimal best-response value `mgBestResponseValue`, and joint-continuity proof of `continuousOn_mgBestResponseValue`.
3. **Best-response correspondence and optimality equivalence**: optimal Q-table `mgBestResponseQ`, best-response policy correspondence `mgBestResponseSet`, nonemptiness via statewise argmax selectors, convexity, closed-graph regularity (`hasClosedGraphOn_mgBestResponseSet`) via continuous value functions, global policy dominance (`mgDiscPolicyValue_le_mgBestResponseValue`), and exact value-attainment characterization (`mgDiscPolicyValue_eq_mgBestResponseValue_iff_mem_mgBestResponseSet`).
4. **Fink's equilibrium existence theorem**: `exists_stationary_mixed_nash_discounted_markov_game`, proved by applying Kakutani's fixed-point theorem (`GameTheory.kakutani_fixed_point`) to the product best-response correspondence on row-stochastic policy matrices with possibly distinct discount factors `γ₁, γ₂ ∈ [0, 1)`.
5. **Non-degenerate witnesses**: a two-state two-action general-sum discounted Markov game witness (`exists_nontrivial_discounted_markov_game_nash`) and a discounted Matching Pennies Markov game showing strict necessity of mixed policies (`exists_discounted_markov_game_no_pure_nash`).

**Main declarations**

- `ProbabilityTheory.mgDiscPolicyValue`, `ProbabilityTheory.mgDiscPolicyValue_eq_mgRegPolicyValue`, `ProbabilityTheory.mgDiscPolicyValue_bellman_eq`, `ProbabilityTheory.mgDiscPolicyValue_le_of_bellman_ge`, `ProbabilityTheory.le_mgDiscPolicyValue_of_bellman_le`, `ProbabilityTheory.eq_mgDiscPolicyValue_of_bellman_eq`, `ProbabilityTheory.mgDiscPolicyValue_sub_le`, `ProbabilityTheory.continuousOn_mgDiscPolicyValue`.
- `ProbabilityTheory.mgBestResponseQOfVal`, `ProbabilityTheory.mgBestResponseBellmanOp`, `ProbabilityTheory.contractingWith_mgBestResponseBellmanOp`, `ProbabilityTheory.mgBestResponseValue`, `ProbabilityTheory.mgBestResponseBellmanOp_mgBestResponseValue`, `ProbabilityTheory.eq_mgBestResponseValue_of_fixedPt`, `ProbabilityTheory.continuousOn_mgBestResponseValue`.
- `ProbabilityTheory.mgBestResponseQ`, `ProbabilityTheory.mgBestResponseSet`, `ProbabilityTheory.mgBestResponseSet_subset`, `ProbabilityTheory.nonempty_mgBestResponseSet`, `ProbabilityTheory.convex_mgBestResponseSet`, `ProbabilityTheory.hasClosedGraphOn_mgBestResponseSet`, `ProbabilityTheory.mgDiscPolicyValue_le_mgBestResponseValue`, `ProbabilityTheory.mgDiscPolicyValue_eq_mgBestResponseValue_iff_mem_mgBestResponseSet`.
- `ProbabilityTheory.exists_stationary_mixed_nash_discounted_markov_game`.
- `ProbabilityTheory.exists_nontrivial_discounted_markov_game_nash`, `ProbabilityTheory.exists_discounted_markov_game_no_pure_nash`.

**Sources**: [Filar & Vrieze 1996](https://doi.org/10.1007/978-1-4612-4054-9), *Competitive Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes: Basic Optimality Criteria*; [Fink 1964](https://doi.org/10.32917/hmj/1206139508), *Equilibrium in a stochastic n-person game*; [Shapley 1953](https://doi.org/10.1073/pnas.39.10.1953), *Stochastic Games*; [Takahashi 1964](https://doi.org/10.32917/hmj/1206139509), *Equilibrium points of stochastic non-cooperative n-person games*


### Fink's Equilibrium Theorem for Finite $N$-Player Discounted Stochastic Games

`PaperLib.Probability.MarkovGame.FinkEquilibrium` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovGame/FinkEquilibrium.lean) · 22 public theorems · 6 definitions · 769 lines

This module formalizes finite $N$-player discounted stochastic games and proves **Fink's Theorem** (1964) on the existence of stationary Nash equilibria in mixed strategies under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Stochastic game kernels, induced rewards, and induced transitions**: `ProbabilityTheory.IsStochasticGameKernel`, `ProbabilityTheory.sgPolicyReward`, `ProbabilityTheory.sgPolicyTransition`, and row-stochasticity `ProbabilityTheory.isStochasticMatrix_sgPolicyTransition`.
2. **Discounted policy evaluation, Bellman characterization, and continuity**: `ProbabilityTheory.sgPolicyValue`, the Bellman identity `ProbabilityTheory.sgPolicyValue_bellman_eq`, uniqueness `ProbabilityTheory.eq_sgPolicyValue_of_bellman`, monotone Bellman inequality `ProbabilityTheory.sgPolicyValue_le_of_bellman_le`, and joint continuity `ProbabilityTheory.continuous_sgPolicyValue` on the compact convex strategy simplex.
3. **Stage continuation payoffs and Bellman optimality characterization of Nash equilibria**: `ProbabilityTheory.sgContinuationQ`, self-evaluation `ProbabilityTheory.sgContinuationQ_self_eq`, unilateral deviation evaluation `ProbabilityTheory.sgContinuationQ_update_eq`, `ProbabilityTheory.IsStationaryNashEquilibrium`, and the one-shot deviation characterization `ProbabilityTheory.isStationaryNashEquilibrium_iff_bellman`.
4. **Fink's equilibrium existence theorem and concrete example**: `ProbabilityTheory.exists_stationaryNashEquilibrium` proved by applying Kakutani's fixed-point theorem (`GameTheory.kakutani_fixed_point`) to the product best-response correspondence on the compact convex strategy simplex, together with a concrete two-player two-state two-action example `ProbabilityTheory.exists_nontrivial_stationaryNashEquilibrium`.

**Main declarations**

- `ProbabilityTheory.IsStochasticGameKernel`, `ProbabilityTheory.isStochasticGameKernel_def`, `ProbabilityTheory.isStochasticGameKernel_iff`, `ProbabilityTheory.IsStochasticGameKernel.nonneg`, `ProbabilityTheory.IsStochasticGameKernel.sum_eq_one`, `ProbabilityTheory.sgPolicyReward`, `ProbabilityTheory.sgPolicyReward_def`, `ProbabilityTheory.sgPolicyReward_apply`, `ProbabilityTheory.sgPolicyTransition`, `ProbabilityTheory.sgPolicyTransition_def`, `ProbabilityTheory.sgPolicyTransition_apply`, `ProbabilityTheory.isStochasticMatrix_sgPolicyTransition`.
- `ProbabilityTheory.sgPolicyValue`, `ProbabilityTheory.sgPolicyValue_def`, `ProbabilityTheory.sgPolicyValue_bellman_eq`, `ProbabilityTheory.eq_sgPolicyValue_of_bellman`, `ProbabilityTheory.sgPolicyValue_le_of_bellman_le`, `ProbabilityTheory.continuous_sgPolicyValue`.
- `ProbabilityTheory.sgContinuationQ`, `ProbabilityTheory.sgContinuationQ_def`, `ProbabilityTheory.sgContinuationQ_apply`, `ProbabilityTheory.sgContinuationQ_self_eq`, `ProbabilityTheory.sgContinuationQ_update_eq`, `ProbabilityTheory.IsStationaryNashEquilibrium`, `ProbabilityTheory.isStationaryNashEquilibrium_def`, `ProbabilityTheory.isStationaryNashEquilibrium_iff_bellman`.
- `ProbabilityTheory.exists_stationaryNashEquilibrium`, `ProbabilityTheory.exists_nontrivial_stationaryNashEquilibrium`.

**Sources**: [Filar & Vrieze 1996](https://doi.org/10.1007/978-1-4612-4054-9), *Competitive Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes: Basic Optimality Criteria*; [Fink 1964](https://doi.org/10.32917/hmj/1206139508), *Equilibrium in a stochastic n-person game*; [Takahashi 1964](https://doi.org/10.32917/hmj/1206139509), *Equilibrium points of stochastic non-cooperative n-person games*


### Coupled Regularized Markov Games, Softmax Policies, and Weighted Nikaido–Isoda Gap

`PaperLib.Probability.MarkovGame.Regularized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovGame/Regularized.lean) · 46 public theorems · 17 definitions · 1,039 lines

This module extends the finite-state discounted zero-sum Markov game framework of `PaperLib.Probability.MarkovGame.Basic` with coupled state-dependent regularizers, initial-state weighted value functions and visitation distributions, asymmetric Shannon entropy regularization (built on `InformationTheory.finiteShannonEntropy` from `PaperLib.InformationTheory.Entropy.Tsallis`), tabular softmax policy parameterizations, and the initial-distribution weighted Nikaido–Isoda gap. All results are proved under standard Lean axioms.

**Main declarations**

- Coupled regularizers and Bellman operators: `ProbabilityTheory.mgCoupledRegTerm`, `ProbabilityTheory.mgCoupledRegPolicyValue`, `ProbabilityTheory.mgCoupledRegPolicyValue_eq_mgRegPolicyValue`, `ProbabilityTheory.mgCoupledRegPolicyValue_bellman_eq`, `ProbabilityTheory.mgCoupledRegPolicyValue_eq_tsum`, `ProbabilityTheory.mgCoupledRegPolicyValue_sub_eq`, `ProbabilityTheory.mgPolicyBellmanOp`, `ProbabilityTheory.mgCoupledPolicyBellmanOp`, `ProbabilityTheory.mgCoupledPolicyBellmanOp_eq_add_mulVec`, `ProbabilityTheory.mgCoupledRegPolicyValue_isFixedPt`, `ProbabilityTheory.eq_mgCoupledRegPolicyValue_of_fixedPt`, `ProbabilityTheory.mgBellmanOptOp`, `ProbabilityTheory.mgSoftBellmanOptOp`.
- Initial-distribution weighting and visitation laws: `ProbabilityTheory.mgWeightedValue`, `ProbabilityTheory.mgInitVisitationDist`, `ProbabilityTheory.isProbDist_mgInitVisitationDist`, `ProbabilityTheory.one_sub_mul_le_mgInitVisitationDist`, `ProbabilityTheory.mgInitVisitationDist_pos`, `ProbabilityTheory.mgWeightedValue_mgCoupledRegPolicyValue_eq_visitation`.
- Asymmetric Shannon entropy regularization: `ProbabilityTheory.mgEntropyReg`, `ProbabilityTheory.mgEntropyReg_eq_sum_mul_log`, `ProbabilityTheory.mgCoupledRegPolicyValue_mgEntropyReg_eq_mgRegPolicyValue`.
- Tabular softmax policy matrices: `ProbabilityTheory.softmaxPolicyMatrix`, `ProbabilityTheory.isStochasticMatrix_softmaxPolicyMatrix`, `ProbabilityTheory.softmaxPolicyMatrix_pos`, `ProbabilityTheory.softmaxPolicyMatrix_le_one`, `ProbabilityTheory.log_softmaxPolicyMatrix`, `ProbabilityTheory.softmaxPolicyMatrix_add_stateConst`, `ProbabilityTheory.softmaxPolicyMatrix_eq_iff`, `ProbabilityTheory.softmaxPolicyMatrix_log_of_pos`.
- Weighted best responses and Nikaido–Isoda gap: `ProbabilityTheory.mgBestRespMaxVal`, `ProbabilityTheory.mgBestRespMinVal`, `ProbabilityTheory.mgWeightedNIGap`, `ProbabilityTheory.mgWeightedNIGap_nonneg`, `ProbabilityTheory.mgWeightedNIGap_eq_zero_iff`.
- Non-degenerate witnesses: `ProbabilityTheory.exists_fin2_entropy_saddle_witness`, `ProbabilityTheory.exists_fin2_niGap_pos_and_entropy_strict`.

**Sources**: [Filar & Vrieze 1996](https://doi.org/10.1007/978-1-4612-4054-9), *Competitive Markov Decision Processes*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Shapley 1953](https://doi.org/10.1073/pnas.39.10.1953), *Stochastic Games*; [Mertikopoulos & Sandholm 2016](https://doi.org/10.1287/moor.2016.0778), *Learning in Games via Reinforcement and Regularization*; [Hofbauer & Sandholm 2002](https://doi.org/10.1111/1468-0262.00376), *On the Global Convergence of Stochastic Fictitious Play*


### Single-Controller Stochastic Game Trajectories, Strategies, and Strong Laws

`PaperLib.Probability.MarkovGame.Trajectory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovGame/Trajectory.lean) · 27 public theorems · 9 definitions · 1,158 lines

This module defines strategies, Ionescu–Tulcea path laws, and infinite-horizon undiscounted ($\liminf$) payoffs for discrete-time single-controller stochastic games whose state space $J$ tracks Player 2's previous action with deterministic transitions $q(s, i, j) = \delta_j$:

1. **Pair product PMFs and strategy hierarchy**: `pairPMF` for independent simultaneous stage randomization, `BehavioralStrategy` for arbitrary history-dependent strategies, and embeddings `stationaryToBehavioral`, `staticToStationary`, and `staticToBehavioral`.
2. **Ionescu–Tulcea trajectory measures and undiscounted payoffs**: deterministic state recursion `singleControllerState`, stage transition kernel `singleControllerStepKernel`, trajectory law `singleControllerTrajMeasure`, undiscounted expected $\liminf$ payoff `singleControllerPayoff`, measurability/integrability/boundedness of pathwise $\liminf$ averages, and invariance under finite-prefix payoff modifications (`singleControllerPayoff_eq_of_eventually_eq`).
3. **Orthogonal-increment strong law and stationary chain marginals**: martingale-difference Cesàro averaging under stationary Player 1 or Player 2 policies (`ae_tendsto_zero_P1_stationary`, `ae_tendsto_zero_P2_stationary`), marginal identification `hasLaw_singleControllerState_markovChainLaw` with `TauCeti.Probability.markovChainLaw`, and best-response occupation averaging under static Player 2 policies (`ae_tendsto_upper_of_static_P2`).

**Main declarations**

- `ProbabilityTheory.pairPMF`, `ProbabilityTheory.pairPMF_apply`, `ProbabilityTheory.BehavioralStrategy`, `ProbabilityTheory.stationaryToBehavioral`, `ProbabilityTheory.staticToStationary`, `ProbabilityTheory.staticToBehavioral`.
- `ProbabilityTheory.singleControllerState`, `ProbabilityTheory.singleControllerStepKernel`, `ProbabilityTheory.singleControllerTrajMeasure`, `ProbabilityTheory.singleControllerTrajMeasure_map_zero`, `ProbabilityTheory.singleControllerPayoff`, `ProbabilityTheory.singleControllerPayoff_eq_of_eventually_eq`.
- `ProbabilityTheory.hasLaw_singleControllerState_markovChainLaw`, `ProbabilityTheory.ae_tendsto_zero_P1_stationary`, `ProbabilityTheory.ae_tendsto_zero_P2_stationary`, `ProbabilityTheory.ae_tendsto_upper_of_static_P2`, `ProbabilityTheory.abs_singleControllerPayoff_le`.
- `ProbabilityTheory.exists_nontrivial_singleControllerPayoff_diff`.

**Sources**: [Filar & Vrieze 1996](https://doi.org/10.1007/978-1-4612-4054-9), *Competitive Markov Decision Processes*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Parthasarathy & Raghavan 1981](https://doi.org/10.1007/bf00935250), *An orderfield property for stochastic games when one player controls transition probabilities*; [Filar & Raghavan 1984](https://doi.org/10.1287/moor.9.3.356), *A Matrix Game Solution of the Single-Controller Stochastic Game*


### Undiscounted Single-Controller Stochastic Games and Markov Flow Duality

`PaperLib.Probability.MarkovGame.Undiscounted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovGame/Undiscounted.lean) · 27 public theorems · 4 definitions · 1,176 lines

This module proves existence and initial-state independence of the undiscounted ($\liminf$) value for single-controller two-player zero-sum stochastic games whose state space $J$ tracks Player 2's previous action ($s_{t + 1} = j_t$), identifying it with the variational minimax over Markov circulation flows (`flowMinimaxValue`) and characterizing the minimax value against static Player 2 strategies (`staticMinimaxValue`):

1. **Flow and static minimax objectives**: `flowObjective`, `flowMinimaxValue`, `staticObjective`, `staticMinimaxValue`, continuity and attainment on compact domains (`exists_isMarkovFlow_eq_flowMinimaxValue`, `exists_isProbDist_eq_staticMinimaxValue`), `flowMinimaxValue_le_staticMinimaxValue`, and the Bellman–Ford potential lower-bound certificate `le_flowMinimaxValue_of_potential`.
2. **Stationary optimal strategies and minimax equalities**: Sion saddle-point duality between Markov circulation flows and stationary Player 1 policies, yielding exact initial-state-independent stationary optimal strategies against arbitrary history-dependent behavioral strategies (`exists_stationary_optimal_singleController`), equality of stationary and behavioral maximin/minimax values with `flowMinimaxValue`, and exact identification of the static minimax value (`sSup_singleControllerPayoff_staticToBehavioral_eq`, `singleController_static_minimax_eq`).
3. **Non-vacuity and separation witnesses**: a binary-state game where stationary strategies strictly outperform static strategies, and a repeated Matching Pennies `flowMinimaxValue` computation.

**Main declarations**

- `ProbabilityTheory.flowObjective`, `ProbabilityTheory.flowMinimaxValue`, `ProbabilityTheory.staticObjective`, `ProbabilityTheory.staticMinimaxValue`.
- `ProbabilityTheory.exists_isMarkovFlow_eq_flowMinimaxValue`, `ProbabilityTheory.flowMinimaxValue_le`, `ProbabilityTheory.exists_isProbDist_eq_staticMinimaxValue`, `ProbabilityTheory.staticMinimaxValue_le`, `ProbabilityTheory.flowMinimaxValue_le_staticMinimaxValue`, `ProbabilityTheory.le_flowMinimaxValue_of_potential`.
- `ProbabilityTheory.exists_stationary_optimal_singleController`, `ProbabilityTheory.exists_stationary_saddle_potential`, `ProbabilityTheory.singleController_stationary_minimax_eq`, `ProbabilityTheory.singleController_stationary_maximin_eq`, `ProbabilityTheory.singleController_behavioral_minimax_eq`, `ProbabilityTheory.singleController_behavioral_maximin_eq`, `ProbabilityTheory.sSup_singleControllerPayoff_staticToBehavioral_eq`, `ProbabilityTheory.singleController_static_minimax_eq`.
- `ProbabilityTheory.exists_nontrivial_stationary_lt_static_singleController`, `ProbabilityTheory.exists_nontrivial_flowMinimaxValue_witness`.

**Sources**: [Filar & Vrieze 1996](https://doi.org/10.1007/978-1-4612-4054-9), *Competitive Markov Decision Processes*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Parthasarathy & Raghavan 1981](https://doi.org/10.1007/bf00935250), *An orderfield property for stochastic games when one player controls transition probabilities*; [Raghavan & Syed 2002](https://doi.org/10.1287/moor.27.2.384.318), *Computing Stationary Nash Equilibria of Undiscounted Single-Controller Stochastic Games*; [Filar & Raghavan 1984](https://doi.org/10.1287/moor.9.3.356), *A Matrix Game Solution of the Single-Controller Stochastic Game*


