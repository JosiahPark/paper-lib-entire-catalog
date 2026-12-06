# Control — UnboundedAverageCost – WeightedSupSpace

Area `PaperLib.Probability.Control` of DeepMind's PaperLib: 80 modules, 3,700 public theorems, 867 definitions. This file is part 2 of 2 (3 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `UnboundedAverageCost` | 22 | Countable-State Vanishing-Discount Optimality and Continuous-Time Laplace–Cesàro Bounds |
| `WeightedBellman` | 56 | Weighted Contractive Dynamic Programming: Value, Policy, and Optimistic Policy Iteration |
| `WeightedSupSpace` | 78 | Weighted Supremum-Norm Banach Spaces and Monotone Contractive Operators |

### Countable-State Vanishing-Discount Optimality and Continuous-Time Laplace–Cesàro Bounds

`PaperLib.Probability.Control.UnboundedAverageCost` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Control/UnboundedAverageCost.lean) · 22 public theorems · 7 definitions · 729 lines

Analytical tools for long-run average-cost stochastic control with unbounded costs:

1. **Countable-state vanishing-discount optimality** (Sennott 1989): sequential compactness extracts an average-cost Bellman solution $(g, h)$ with $g \ge 0$, $h(s_0) = 0$, and a stationary minimizer $\pi$ from discounted Bellman fixed points with $P$-integrable relative values.
2. **Continuous-time Laplace–Cesàro Abelian inequality** (Widder 1941): for locally integrable $f \ge 0$ with quadratically bounded $\Gamma(t) = \int_0^t f$, Tonelli's theorem gives Laplace integrability, $\alpha \int_0^\infty e^{-\alpha t} f = \alpha^2 \int_0^\infty e^{-\alpha t} \Gamma$, and $\limsup_{\alpha \to 0^+} \alpha \int_0^\infty e^{-\alpha t} f \le \limsup_{T \to \infty} T^{-1} \int_0^T f$ in $\mathbb{R}_{\ge 0}^\infty$.

**Main declarations**

- `ProbabilityTheory.IsStateDepTransition`, `ProbabilityTheory.stateDepActionVal`, `ProbabilityTheory.stateDepBellmanOp`, `ProbabilityTheory.stateDepAvgBellmanOp`, `ProbabilityTheory.IsStateDepBellmanFixedPt`, `ProbabilityTheory.IsStateDepAvgBellmanSol`.
- `ProbabilityTheory.nonneg_of_isStateDepBellmanFixedPt`, `ProbabilityTheory.exists_subseq_vanishingDiscount_stateDepAvgBellman`, `ProbabilityTheory.exists_stationaryMinimizer_of_isStateDepAvgBellmanSol`.
- `ProbabilityTheory.integrableOn_exp_neg_mul_of_cumulative_quad_bound`, `ProbabilityTheory.mul_laplace_eq_sq_mul_laplace_cumulative`, `ProbabilityTheory.limsup_ofReal_mul_laplace_le_limsup_cesaro`.
- `ProbabilityTheory.exists_unboundedNatMDP_avgBellmanSol`, `ProbabilityTheory.mul_laplace_const_eq`, `ProbabilityTheory.limsup_ofReal_mul_laplace_const`.

**Sources**: [Sennott 1989](https://doi.org/10.1287/opre.37.4.626), *Average Cost Optimal Stationary Policies in Infinite State Markov Decision Processes with Unbounded Costs*; [Sennott 1999](https://zbmath.org/0997.93503), *Stochastic Dynamic Programming and the Control of Queueing Systems*; [Widder 1942](https://doi.org/10.1515/9781400876457), *The Laplace Transform*


### Weighted Contractive Dynamic Programming: Value, Policy, and Optimistic Policy Iteration

`PaperLib.Probability.Control.WeightedBellman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Control/WeightedBellman.lean) · 56 public theorems · 9 definitions · 1,269 lines

Convergence theory for dynamic programming algorithms under weighted supremum norms on `WeightedSupFun X v` (and general normed spaces for value iteration), building on the monotone contraction comparison and scalar recurrence lemmas in `PaperLib.Probability.Control.WeightedSupSpace`:

- Inexact and exact value iteration with finite-step convolution error bounds and vanishing-error convergence on any normed space.
- Approximate and exact policy iteration on arbitrary closed nonnegative-shift-invariant subsets `S ⊆ WeightedSupFun X v`, with extended `[0, ∞]^X` (`ℝ≥0∞`) and real-valued properness preservation on `nonnegSet X v`, monotone policy improvement, comparison against value iteration (pointwise, intermediate iterate norm bound, and geometric norm bound), and vanishing-error convergence.
- Approximate optimistic policy iteration on arbitrary closed nonnegative-shift-invariant subsets `S ⊆ WeightedSupFun X v`, with explicit scalar residual recurrences (`opiDelta`, `opiXi`, `opiZeta`, `opiEta`), extended `[0, ∞]^X` (`ℝ≥0∞`) and real-valued properness preservation on `nonnegSet X v`, subset invariance, and simultaneous convergence of both iterate values `J k` and policy values `Jμ (μ k)` to `J*`.
- Concrete infinite-state examples on `ℝ` with weight `x ↦ 1 + x ^ 2` illustrating inexact value iteration, approximate policy iteration, multi-step optimistic policy iteration on `nonnegSet`, and signed-initial-data optimistic policy iteration on `Set.univ`.

**Main declarations**

- `ProbabilityTheory.norm_sub_iterate_le_of_inexactVI`, `ProbabilityTheory.norm_sub_fixedPoint_le_of_inexactVI`, `ProbabilityTheory.tendsto_norm_sub_fixedPoint_of_inexactVI`, `ProbabilityTheory.tendsto_inexactVI_fixedPoint`, `ProbabilityTheory.norm_sub_fixedPoint_le_of_exactVI`.
- `ProbabilityTheory.proper_of_approxPI_ennreal`, `ProbabilityTheory.proper_of_approxPI`, `ProbabilityTheory.approxPI_monotone_le`, `ProbabilityTheory.approxPI_le_iterate_add`, `ProbabilityTheory.approxPI_norm_sub_fixedPoint_le_iterate`, `ProbabilityTheory.approxPI_norm_sub_fixedPoint_le`, `ProbabilityTheory.tendsto_norm_sub_fixedPoint_of_approxPI`, `ProbabilityTheory.tendsto_approxPI_fixedPoint`, `ProbabilityTheory.exactPI_step_le`, `ProbabilityTheory.exactPI_norm_sub_fixedPoint_le`.
- `ProbabilityTheory.opiDelta`, `ProbabilityTheory.opiXi`, `ProbabilityTheory.opiZeta`, `ProbabilityTheory.opiEta`, `ProbabilityTheory.proper_and_mem_of_approxOPI_ennreal`, `ProbabilityTheory.proper_and_mem_of_approxOPI`, `ProbabilityTheory.approxOPI_mem`, `ProbabilityTheory.approxOPI_bellman_residual`, `ProbabilityTheory.approxOPI_step_upper`, `ProbabilityTheory.approxOPI_le_iterate_add`, `ProbabilityTheory.approxOPI_norm_sub_fixedPoint_le`, `ProbabilityTheory.approxOPI_policy_norm_sub_fixedPoint_le`, `ProbabilityTheory.tendsto_norm_sub_fixedPoint_of_approxOPI`, `ProbabilityTheory.tendsto_approxOPI_fixedPoint`.
- Concrete examples on `ℝ` with weight `x ↦ 1 + x ^ 2`: `ProbabilityTheory.quadWeightBellmanOp`, `ProbabilityTheory.quadWeightPolicyOp`, `ProbabilityTheory.quadWeightPolicyVal`, `ProbabilityTheory.quadWeightOPI`, `ProbabilityTheory.quadWeightSignedOPI`, `ProbabilityTheory.tendsto_inexactVI_quadWeight`, `ProbabilityTheory.tendsto_approxPI_quadWeight`, `ProbabilityTheory.tendsto_approxOPI_quadWeight`, `ProbabilityTheory.tendsto_approxOPI_signed_quadWeight`.

**Sources**: [Wessels 1977](https://doi.org/10.1016/0022-247x(77)90210-4), *Markov programming by successive approximations with respect to weighted supremum norms*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Bertsekas 2013](https://zbmath.org/1312.90086), *Abstract Dynamic Programming*; [Hernández-Lerma & Lasserre 1999](https://doi.org/10.1007/978-1-4612-0561-6), *Further Topics on Discrete-Time Markov Control Processes*


### Weighted Supremum-Norm Banach Spaces and Monotone Contractive Operators

`PaperLib.Probability.Control.WeightedSupSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Control/WeightedSupSpace.lean) · 78 public theorems · 9 definitions · 1,412 lines

Domain-agnostic functional-analytic infrastructure for weighted supremum-norm spaces `B_v(X) = {f : X → ℝ | ∃ C ≥ 0, ∀ x, |f x| ≤ C * v x}` without measurability hypotheses, canonical weight-scaling isometric isomorphism `B_v(X) ≃ₗᵢ[ℝ] ℓ^∞(X)`, closed-subset Banach contraction on complete metric spaces, weight-shift and monotone contraction comparison on closed shift-invariant subsets (Bertsekas's weighted-norm dynamic programming lemma), and quantitative vanishing-error contractive scalar recurrences.

**Main declarations**

- `ProbabilityTheory.WeightedSupFun`: bundled space of real-valued functions `f : X → ℝ` with finite weighted supremum norm `sup_x |f x| / v x`, equipped with `FunLike`, `AddCommGroup`, `Module ℝ`, `PartialOrder`, `NormedAddCommGroup`, `NormedSpace ℝ`, and `CompleteSpace` (under `[MeasureTheory.IsPosWeight v]`), together with `ofFun`, `weightFun`, `norm_def`, `norm_le_iff`, `dist_le_iff`, `abs_apply_le_norm_mul`, `abs_sub_le_dist_mul`, `tendsto_apply_of_tendsto`, `continuous_apply`, the canonical order-preserving isometric isomorphism `WeightedSupFun.toLp` (`WeightedSupFun X v ≃ₗᵢ[ℝ] lp (fun _ : X ↦ ℝ) ⊤`) with `toLp_apply`, `toLp_symm_apply`, `toLp_le_iff`, `toLp_symm_le_iff`, the closed convex shift-invariant cone `nonnegSet` (`convex_nonnegSet`, `add_smul_weightFun_mem_nonnegSet`, `isClosed_nonnegSet`), and pointwise order-limit preservation (`le_of_tendsto_of_tendsto`, `le_of_tendsto_of_tendsto_nat`).
- `ProbabilityTheory.closedContractingFixedPoint`, `ProbabilityTheory.dist_iterate_closedContractingFixedPoint_le`, `ProbabilityTheory.apriori_dist_iterate_closedContractingFixedPoint_le`, `ProbabilityTheory.dist_closedContractingFixedPoint_le`, `ProbabilityTheory.existsUnique_fixedPoint_of_contractingOn_closed`: Banach fixed-point theorem for a `ρ`-contraction (`0 ≤ ρ < 1`) preserving a nonempty closed subset of a complete metric space, with geometric, a priori, and a posteriori error bounds, plus normed helpers `dist_le_of_norm_sub_le` and `norm_iterate_sub_closedContractingFixedPoint_le`.
- `ProbabilityTheory.WeightedSupFun.iterate_mono_on`, `ProbabilityTheory.WeightedSupFun.apply_le_apply_add_smul_weightFun`, `ProbabilityTheory.WeightedSupFun.apply_add_smul_weightFun_le`, `ProbabilityTheory.WeightedSupFun.iterate_le_iterate_add_smul_weightFun`, `ProbabilityTheory.WeightedSupFun.iterate_add_smul_weightFun_le`, `ProbabilityTheory.WeightedSupFun.fixedPoint_le_add_div_one_sub_weight_of_le_add`, `ProbabilityTheory.WeightedSupFun.fixedPoint_le_of_le_self`, `ProbabilityTheory.WeightedSupFun.le_fixedPoint_add_div_one_sub_weight_of_le_apply_add`, `ProbabilityTheory.WeightedSupFun.le_fixedPoint_of_self_le`, `ProbabilityTheory.WeightedSupFun.fixedPoint_le_fixedPoint_of_le`: weight-shift inequalities and monotone contraction comparison on arbitrary nonempty closed shift-invariant subsets `S`.
- `ProbabilityTheory.contractiveErrorSeq`, `ProbabilityTheory.le_pow_mul_add_sum_of_le_mul_add`, `ProbabilityTheory.le_pow_mul_add_tail_split_of_le`, `ProbabilityTheory.le_pow_mul_add_tail_split_sSup`, `ProbabilityTheory.tendsto_zero_of_le_mul_add_vanishing`, `ProbabilityTheory.tendsto_contractiveErrorSeq_zero`, `ProbabilityTheory.tendsto_sum_pow_mul_vanishing`: discrete convolution, quantitative tail-split bounds, and vanishing-limit theorems for scalar contractive recurrences.
- Concrete `[Nontrivial]` witnesses on `ℝ` with weight `x ↦ 1 + x ^ 2`: `ProbabilityTheory.WeightedSupFun.sqWeightedSupFun`, `ProbabilityTheory.WeightedSupFun.norm_sqWeightedSupFun`, `ProbabilityTheory.WeightedSupFun.negOneWeightedSupFun`, `ProbabilityTheory.WeightedSupFun.negOneWeightedSupFun_not_mem_nonnegSet`, and `ProbabilityTheory.WeightedSupFun.not_weightedSupBounded_pow_four`.

**Sources**: [Wessels 1977](https://doi.org/10.1016/0022-247x(77)90210-4), *Markov programming by successive approximations with respect to weighted supremum norms*; [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1999](https://doi.org/10.1007/978-1-4612-0561-6), *Further Topics on Discrete-Time Markov Control Processes*; [Bertsekas 2013](https://zbmath.org/1312.90086), *Abstract Dynamic Programming*


