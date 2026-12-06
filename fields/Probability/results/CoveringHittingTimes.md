# Covering Hitting Times

Area `PaperLib.Probability.CoveringHittingTimes` of DeepMind's PaperLib: 17 modules, 545 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CouponCollector` | 17 | Coupon Collector Cover Time and Logarithmic Asymptotics |
| `CouponCollectorTails` | 32 | Finite-Horizon Coupon Collector Tail Bounds and Asymptotics |
| `CoverTime` | 47 | Hitting-Cover Lattice Duality and Pathwise Covering Times |
| `CycleCover` | 16 | Hitting, Commute, and Cover Times of the Deterministic Directed Cycle |
| `CyclicTriangle` | 3 | Cyclic Triangle Identity for Reversible Markov Chains |
| `GroupCouponCollector` | 15 | Group-Drawing Coupon Collector Distribution and Entropic Subset-Coverage Bounds |
| `GroupCouponMeasure` | 39 | Group-Drawing Product Measure, Exact Mass Function, and Bridge to Stadje's Distribution |
| `Matthews` | 15 | Matthews' Upper and Lower Cover-Time Bounds |
| `MeanHitting` | 36 | Mean Hitting Times, First-Step Harmonicity, and the Commute Metric |
| `MonotoneFamily` | 21 | Hitting Times of Monotone Set Families under Uniform I.I.D. Sampling |
| `MultipleWalks` | 76 | Multiple Independent Random Walks: Hitting and Covering Times |
| `PartialCouponCollector` | 29 | Partial Coupon Collector Stopping Times and Tail Bounds |
| `RecurrentReturn` | 86 | Return Times, Last Passage Times, and Recurrent Sampling Cover-Time Bounds |
| `RegularCoverTime` | 5 | Spanning Walk Cover Bounds, Regular Cover Times, and $\gamma_2(\sqrt{R_{\mathrm{eff}}})$ |
| `TailBounds` | 45 | Submultiplicative Survival Tails and Finite-State Hitting Moments |
| `TorusBallCover` | 41 | Flat-Torus Geodesic Distance, Cubes, and Brownian Ball Cover Times |
| `WalkCover` | 22 | Mean Cover Times and Sequential Walk Cover Bounds |

### Coupon Collector Cover Time and Logarithmic Asymptotics

`PaperLib.Probability.CoveringHittingTimes.CouponCollector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/CouponCollector.lean) · 17 public theorems · 0 definitions · 338 lines

For a finite nonempty measurable state space `S` with measurable singletons, the state-independent uniform Markov kernel `Kernel.const S (ProbabilityTheory.uniformOn (Set.univ : Set S))` models independent uniform sampling with replacement (the classical coupon-collector chain).

**Main declarations**

- `ProbabilityTheory.Kernel.const_uniformOn_meanHittingTime_of_ne`: for `x ≠ y`, the uniform kernel has mean hitting time `(Fintype.card S : ℝ≥0∞)`.
- `ProbabilityTheory.Kernel.const_uniformOn_commuteTime_of_ne`: for `x ≠ y`, the uniform kernel has commute time `2 * (Fintype.card S : ℝ≥0∞)`.
- `ProbabilityTheory.Kernel.const_uniformOn_meanReturnTime`: every state `x : S` has mean return time `(Fintype.card S : ℝ≥0∞)`.
- `ProbabilityTheory.Kernel.const_uniformOn_meanCoverAfter_of_mem`, `ProbabilityTheory.Kernel.const_uniformOn_meanCoverTime`: exact subset and global cover-time formulas `(Fintype.card S : ℝ≥0∞) * ENNReal.ofReal (harmonic (Fintype.card S - 1) : ℝ)`.
- `ProbabilityTheory.Kernel.const_uniformOn_meanCoverTime_lt_top`, `ProbabilityTheory.Kernel.const_uniformOn_meanCoverTime_ne_top`: finiteness of the coupon collector mean cover time.
- `ProbabilityTheory.Kernel.one_add_const_uniformOn_meanCoverTime`, `ProbabilityTheory.Kernel.toReal_const_uniformOn_meanCoverTime`, `ProbabilityTheory.Kernel.one_add_toReal_const_uniformOn_meanCoverTime`: exact `n * harmonic n` identities for `1 + meanCoverTime` in `ℝ≥0∞` and `ℝ`.
- `ProbabilityTheory.Kernel.ennreal_mul_log_add_one_le_one_add_const_uniformOn_meanCoverTime`, `ProbabilityTheory.Kernel.one_add_const_uniformOn_meanCoverTime_le_mul_one_add_log`, `ProbabilityTheory.Kernel.mul_log_add_one_le_one_add_toReal_const_uniformOn_meanCoverTime`, `ProbabilityTheory.Kernel.one_add_toReal_const_uniformOn_meanCoverTime_le_mul_one_add_log`: logarithmic lower and upper bounds `n log(n + 1) ≤ 1 + c(x) ≤ n (1 + log n)` in `ℝ≥0∞` and `ℝ`.
- `ProbabilityTheory.Kernel.const_uniformOn_meanCoverTime_pos_iff`, `ProbabilityTheory.Kernel.const_uniformOn_meanCoverTime_pos`, `ProbabilityTheory.Kernel.exists_pos_lt_top_const_uniformOn_meanCoverTime`: nontriviality characterization and `[Nontrivial S]` strict-positivity / finiteness witnesses.

**Literature-linked results**

- *theorem, exact match* — Computes exact state-to-state hitting, commute, return, and harmonic cover times for the uniform sampling Markov kernel on finite spaces, showing simultaneous attainment of Matthews bounds and sharp logarithmic bounds. (17 declarations; Matthews 1988; Flajolet, Gardy & Thimonier 1992)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Matthews 1988](https://doi.org/10.1214/aop/1176991686), *Covering Problems for Markov Chains*; [Flajolet, Gardy & Thimonier 1992](https://doi.org/10.1016/0166-218x(92)90177-c), *Birthday paradox, coupon collectors, caching algorithms and self-organizing search*


### Finite-Horizon Coupon Collector Tail Bounds and Asymptotics

`PaperLib.Probability.CoveringHittingTimes.CouponCollectorTails` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/CouponCollectorTails.lean) · 32 public theorems · 3 definitions · 886 lines

For a finite nonempty measurable state space `α` with measurable singletons, the infinite product measure `ProbabilityTheory.couponCollectorMeasure α := Measure.infinitePi fun _ : ℕ ↦ uniformOn (Set.univ : Set α)` models an infinite sequence of independent uniform draws with replacement from `α` (the coupon-collector trajectory space).

**Main declarations**

- `ProbabilityTheory.couponCollectorMeasure`: infinite product measure of independent uniform draws on a finite nonempty measurable state space `α` with measurable singletons, with `couponCollectorMeasure_def` and `instIsProbabilityMeasureCouponCollectorMeasure`.
- `ProbabilityTheory.measurePreserving_eval_couponCollectorMeasure`, `ProbabilityTheory.couponCollectorMeasure_map_eval`, `ProbabilityTheory.iIndepFun_eval_couponCollectorMeasure`, `ProbabilityTheory.couponCollectorMeasure_map_fin`, `ProbabilityTheory.couponCollectorMeasure_eval_mem`, `ProbabilityTheory.couponCollectorMeasure_eval_eq`, `ProbabilityTheory.couponCollectorMeasure_prefix_not_injective_le`: coordinate marginals, mutual independence, finite-prefix uniform law, and collision bound.
- `ProbabilityTheory.couponCollectorMeasure_forall_lt_not_mem`, `ProbabilityTheory.couponCollectorMeasure_forall_lt_not_mem_real`, `ProbabilityTheory.couponCollectorMeasure_forall_lt_ne_real`: exact joint avoidance probabilities `(1 - S.card / Fintype.card α) ^ T` over the first `T` draws.
- `ProbabilityTheory.couponCollectorMeasure_exists_not_mem_le`, `ProbabilityTheory.couponCollectorMeasure_exists_not_mem_le_exp`, `ProbabilityTheory.couponCollectorMeasure_coverTime_gt_le`, `ProbabilityTheory.couponCollectorMeasure_coverTime_gt_le_exp`: union-bound polynomial and exponential upper tail bounds for incomplete collection and `MeasureTheory.coverTime`.
- `ProbabilityTheory.unvisitedCount`, `ProbabilityTheory.integral_unvisitedCount`, `ProbabilityTheory.variance_unvisitedCount_le`, `ProbabilityTheory.couponCollectorMeasure_forall_mem_le`, `ProbabilityTheory.couponCollectorMeasure_forall_mem_le_exp`, `ProbabilityTheory.couponCollectorMeasure_coverTime_le_le`, `ProbabilityTheory.couponCollectorMeasure_coverTime_le_le_exp`: negative-correlation variance bound and Chebyshev lower-tail bounds on complete collection and `MeasureTheory.coverTime`.
- `ProbabilityTheory.tendsto_couponCollectorMeasure_cover_one`, `ProbabilityTheory.tendsto_couponCollectorMeasure_cover_zero`: asymptotic `0`-`1` threshold laws around `n * Real.log n` on `Fin (n + 1)`.
- `ProbabilityTheory.witness_couponCollectorMeasure_fin2_miss`, `ProbabilityTheory.witness_couponCollectorMeasure_fin2_cover`, `ProbabilityTheory.witness_couponCollectorMeasure_fin2_coverTime`: exact non-vacuity witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Proves mutual coordinate independence, collision and joint avoidance probabilities, union-bound exponential upper-tail estimates, second-moment Chebyshev lower-tail concentration for unvisited counts, and sharp threshold limits around n log n. (32 declarations; Flajolet, Gardy & Thimonier 1992; Matthews 1988)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Flajolet, Gardy & Thimonier 1992](https://doi.org/10.1016/0166-218x(92)90177-c), *Birthday paradox, coupon collectors, caching algorithms and self-organizing search*; [Matthews 1988](https://doi.org/10.1214/aop/1176991686), *Covering Problems for Markov Chains*


### Hitting-Cover Lattice Duality and Pathwise Covering Times

`PaperLib.Probability.CoveringHittingTimes.CoverTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/CoverTime.lean) · 47 public theorems · 2 definitions · 761 lines

Given a process `u : ι → Ω → β` indexed by a conditionally complete linear order with bottom `ι`, the subset hitting time `MeasureTheory.hittingAfter u s n ω` records the earliest time `≥ n` at which `u` enters `s`. Dualizing over singletons yields the subset covering time `MeasureTheory.coverAfter u s n ω`, defined as `(n : WithTop ι) ⊔ sSup ((fun y ↦ hittingAfter u {y} n ω) '' s)`, and the global state-space covering time `MeasureTheory.coverTime u ω := coverAfter u Set.univ ⊥ ω`.

**Main declarations**

- `MeasureTheory.hittingAfter_union`, `MeasureTheory.hittingAfter_iUnion`, `MeasureTheory.hittingAfter_sUnion`, `MeasureTheory.hittingAfter_biUnion_eq_sInf_image`, `MeasureTheory.hittingAfter_biUnion_finset`, `MeasureTheory.hittingAfter_eq_sInf_image`, `MeasureTheory.hittingAfter_singleton_ne_of_ne`: infimum duality of `hittingAfter` over binary, arbitrary, and finite unions and singletons, and distinctness of finite singleton hitting times.
- `MeasureTheory.coverAfter`, `MeasureTheory.coverTime`: subset covering time after time `n` and global covering time from `⊥`, together with empty, singleton, union, `Finset.biUnion`, monotonicity, and sample-space composition laws.
- `MeasureTheory.coverAfter_le_coe_iff`, `MeasureTheory.coverTime_le_coe_iff`, `MeasureTheory.coverAfter_eq_top_iff`, `MeasureTheory.existsUnique_mem_hittingAfter_eq_coverAfter`, `MeasureTheory.stoppedValue_coverAfter_mem`: sublevel characterizations, discrete-time finiteness, and unique attainment by a last-hit target element.
- `MeasureTheory.hittingAfter_coord_ge_add_iff`, `MeasureTheory.coverAfter_coord_ge_of_ge_add`, `MeasureTheory.hittingAfter_coord_zero_eq_one_add_shift`, `MeasureTheory.hittingAfter_coord_one_eq_one_add_shift`: coordinate-path shift-survival and one-step hitting-time decompositions under `TauCeti.Probability.shift`.
- `MeasureTheory.Adapted.isStoppingTime_coverAfter`, `MeasureTheory.Adapted.isStoppingTime_coverTime`, `MeasureTheory.measurableSet_coverAfter_coord_ne_top`, `MeasureTheory.exists_coord_pos_lt_top_coverAfter`, `MeasureTheory.exists_coord_hittingAfter_zero_and_coverAfter_eq_top`: stopping-time measurability and nontrivial coordinate-path witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes union-to-infimum hitting identities, union-to-supremum covering lattice duality, last-hit attainment on finite subsets, Markov shift identities, and stopping-time measurability of subset and global cover times. (47 declarations; Matthews 1988)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Matthews 1988](https://doi.org/10.1214/aop/1176991686), *Covering Problems for Markov Chains*


### Hitting, Commute, and Cover Times of the Deterministic Directed Cycle

`PaperLib.Probability.CoveringHittingTimes.CycleCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/CycleCover.lean) · 16 public theorems · 0 definitions · 406 lines

For a positive integer `n` (`[NeZero n]`), `TauCeti.Probability.cycleKernel n` is the deterministic shift Markov kernel on `Fin n` advancing `x` to `x + 1` modulo `n`. Unlike the uniform coupon-collector chain (whose constant off-diagonal hitting times achieve simultaneous equality in Matthews' lower and upper cover-time bounds), the directed cycle has maximally asymmetric pairwise hitting times ranging from `1` to `n - 1` and strictly separates both Matthews bounds whenever `3 ≤ n`.

**Main declarations**

- `TauCeti.Probability.cycleKernel_markovChainLaw_ae_eq`: under `markovChainLaw (Measure.dirac x) (cycleKernel n)`, almost every path satisfies `∀ k : ℕ, ω k = x + (k : Fin n)`.
- `TauCeti.Probability.cycleKernel_meanHittingTime`, `TauCeti.Probability.cycleKernel_commuteTime_of_ne`, `TauCeti.Probability.cycleKernel_meanReturnTime_cycle_cover`, `TauCeti.Probability.cycleKernel_meanCoverTime`: exact hitting, commute, return, and global cover times of `cycleKernel n`.
- `TauCeti.Probability.cycleKernel_sInf_meanHittingTime_of_two_le`, `TauCeti.Probability.cycleKernel_sSup_meanHittingTime`: exact off-diagonal infimum (`= 1`) and global supremum (`= n - 1`) of pairwise mean hitting times of `cycleKernel n`.
- `TauCeti.Probability.cycleKernel_matthews_lower_lt_meanCoverTime`, `TauCeti.Probability.cycleKernel_meanCoverTime_lt_matthews_upper`, `TauCeti.Probability.cycleKernel_matthews_lower_lt_meanCoverTime_iff`, `TauCeti.Probability.cycleKernel_meanCoverTime_lt_matthews_upper_iff`: strict two-sided separation of Matthews' bounds on `cycleKernel n` for `3 ≤ n` and sharp `↔ 3 ≤ n` characterizations.
- `TauCeti.Probability.cycleKernel_three_matthews_lower_eq`, `TauCeti.Probability.cycleKernel_three_meanCoverTime`, `TauCeti.Probability.cycleKernel_three_matthews_upper_eq`, `TauCeti.Probability.cycleKernel_three_matthews_lower_lt_meanCoverTime`, `TauCeti.Probability.cycleKernel_three_meanCoverTime_lt_matthews_upper`: explicit `n = 3` evaluations (`3 / 2`, `2`, `3`) and strict inequalities `3 / 2 < (cycleKernel 3).meanCoverTime x` and `(cycleKernel 3).meanCoverTime x < 3`.

**Literature-linked results**

- *theorem, close match* — Computes exact hitting, commute, return, and cover times of the deterministic directed cycle on Fin n and proves strict separation from both lower and upper Matthews bounds for all n ≥ 3. (16 declarations; Matthews 1988)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Matthews 1988](https://doi.org/10.1214/aop/1176991686), *Covering Problems for Markov Chains*


### Cyclic Triangle Identity for Reversible Markov Chains

`PaperLib.Probability.CoveringHittingTimes.CyclicTriangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/CyclicTriangle.lean) · 3 public theorems · 2 definitions · 287 lines

This module establishes the Coppersmith--Tetali--Winkler cyclic hitting-time triangle identity for finite reversible Markov chains and symmetric conductance networks: for any three states `x, y, z`, `H(x, y) + H(y, z) + H(z, x) = H(x, z) + H(z, y) + H(y, x)`, where `H(u, v)` denotes the expected first hitting time from `u` to `v`.

**Main declarations**

- `ProbabilityTheory.Kernel.meanHittingTime_sub_symm_eq`: potential decomposition `H(y, z) - H(z, y) = ∑ x, π(x) * H(x, z) - ∑ x, π(x) * H(x, y)` for finite irreducible reversible Markov kernels.
- `ProbabilityTheory.Kernel.meanHittingTime_cyclic_add`: cyclic hitting-time identity `H(x, y) + H(y, z) + H(z, x) = H(x, z) + H(z, y) + H(y, x)` for finite irreducible reversible Markov kernels.
- `SimpleGraph.meanHittingTime_randomWalkKernel_cyclic_add`: specialization of the cyclic hitting-time identity to the simple random walk on a connected finite nontrivial graph.

**Literature-linked results**

- *theorem, exact match* — Proves the Coppersmith-Tetali-Winkler cyclic hitting-time triangle identity equating opposite orientations of three-state hitting-time cycles in finite reversible Markov chains and simple-graph random walks. (3 declarations; Coppersmith, Tetali & Winkler 1993)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Coppersmith, Tetali & Winkler 1993](https://doi.org/10.1137/0406029), *Collisions Among Random Walks on a Graph*


### Group-Drawing Coupon Collector Distribution and Entropic Subset-Coverage Bounds

`PaperLib.Probability.CoveringHittingTimes.GroupCouponCollector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/GroupCouponCollector.lean) · 15 public theorems · 2 definitions · 764 lines

When subsets of fixed cardinality $m$ are drawn independently and uniformly without replacement from a finite universe $S$ of size $s$, the number of distinct elements covered after $T$ draws within a prescribed $l$-element target subset $A \subseteq S$ follows Stadje's group-drawing coupon collector distribution.

**Main declarations**

- `ProbabilityTheory.choose_mul_prob_pow_le_one`, `ProbabilityTheory.choose_le_exp_mul_binEntropy`: binomial term bound and binary-entropy upper bound $\binom{N}{m} \le \exp(N \cdot h(m / N))$.
- `ProbabilityTheory.stadjeGroupProb`, `ProbabilityTheory.stadjeGroupProb_def`, `ProbabilityTheory.stadjeGroupProb_eq_div`: Stadje's alternating binomial formula and common-denominator representation.
- `ProbabilityTheory.sum_negOnePow_choose_mul_choose_eq_one`, `ProbabilityTheory.sum_negOnePow_choose_card_inter_eq_ite`: alternating binomial identity and subset-inclusion indicator expansion.
- `ProbabilityTheory.stadjeGroupProb_eq_prob`, `ProbabilityTheory.stadjeGroupProb_nonneg`, `ProbabilityTheory.stadjeGroupProb_le_one`, `ProbabilityTheory.stadjeGroupProb_eq_zero_of_lt`, `ProbabilityTheory.stadjeGroupProb_mono_left`: exact group-drawing coupon collector law and analytic properties.
- `ProbabilityTheory.prob_exists_subset_card_biUnion_le_choose`, `ProbabilityTheory.prob_exists_subset_card_biUnion_le`: binomial and entropic union bounds for $T$-subset coverage failure.
- `ProbabilityTheory.stadjeGroupProb_four_two_two_one_witness`, `ProbabilityTheory.groupCouponCollector_benchmark_witness`: concrete rational and entropic benchmark witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves binary-entropy binomial upper bounds, binomial-inversion identities, exact probability-range and monotonicity properties of Stadje group-drawing distribution, and union-bound subset-coverage tail estimates. (15 declarations; Stadje 1990)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Stadje 1990](https://doi.org/10.1017/s000186780002317x), *The collector's problem with group drawings*


### Group-Drawing Product Measure, Exact Mass Function, and Bridge to Stadje's Distribution

`PaperLib.Probability.CoveringHittingTimes.GroupCouponMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/GroupCouponMeasure.lean) · 39 public theorems · 4 definitions · 898 lines

This module develops the product-measure framework for uniform fixed-size group drawings from a finite population, following Wolfgang Stadje, *"The Collector's Problem with Group Drawings"*, Advances in Applied Probability 22(4):866–882, 1990, and bridges directly to `PaperLib.Probability.CoveringHittingTimes.GroupCouponCollector`:

1. **Sample finset, product measure, and uniform/PMF bridges**: `ProbabilityTheory.groupCouponDraws V y z` enumerates `y`-tuples of `z`-element subsets of `V` (`(V.card.choose z) ^ y` total), and `ProbabilityTheory.groupCouponMeasure V y z` coincides both unconditionally with `MeasureTheory.Measure.uniformOfFinset (groupCouponDraws V y z)` and, when `z ≤ V.card`, with the `PMF.pi` pushforward measure.
2. **Collected union, subset-occupancy count, and containment events**: `ProbabilityTheory.groupCouponUnion y ω` and `ProbabilityTheory.groupCouponCount W y ω` give closed-form union containment, single-draw containment, and disjointness probabilities.
3. **Expectation, exact PMF, and strict CDF via `stadjeGroupProb`**: `ProbabilityTheory.integral_groupCouponCount`, `ProbabilityTheory.groupCouponMeasure_real_count_eq`, `ProbabilityTheory.groupCouponMeasure_real_count_lt` (derived directly from `ProbabilityTheory.stadjeGroupProb_eq_prob`), and `ProbabilityTheory.groupCouponMeasure_real_count_lt_eq_sum`.
4. **Four-element benchmark**: `ProbabilityTheory.groupCoupon_fin4_benchmark`.

**Main declarations**

- `ProbabilityTheory.groupCouponDraws`, `ProbabilityTheory.groupCouponMeasure`, `ProbabilityTheory.groupCouponMeasure_eq_uniformOfFinset`, `ProbabilityTheory.groupCouponMeasure_eq_pmfToMeasure`, `ProbabilityTheory.isProbabilityMeasure_groupCouponMeasure`, `ProbabilityTheory.iIndepFun_groupCouponMeasure`, `ProbabilityTheory.hasLaw_eval_groupCouponMeasure`, `ProbabilityTheory.groupCouponMeasure_real_apply_of_measurableSet`, `ProbabilityTheory.groupCouponMeasure_real_apply`.
- `ProbabilityTheory.groupCouponUnion`, `ProbabilityTheory.groupCouponCount`, `ProbabilityTheory.measurable_groupCouponCount`, `ProbabilityTheory.groupCouponMeasure_real_union_subset`, `ProbabilityTheory.groupCouponMeasure_real_exists_subset`, `ProbabilityTheory.groupCouponMeasure_real_union_disjoint`, `ProbabilityTheory.groupCouponMeasure_real_exists_disjoint`, `ProbabilityTheory.integral_groupCouponCount`, `ProbabilityTheory.groupCouponMeasure_real_count_eq`, `ProbabilityTheory.groupCouponMeasure_real_count_eq_zero_of_gt`, `ProbabilityTheory.groupCouponMeasure_real_subset_union`, `ProbabilityTheory.groupCouponMeasure_real_union_eq_self`, `ProbabilityTheory.stadjeGroupProb_pred_eq_sum`, `ProbabilityTheory.groupCouponMeasure_real_count_lt`, `ProbabilityTheory.groupCouponMeasure_real_count_lt_eq_sum`, `ProbabilityTheory.groupCouponMeasure_real_count_lt_of_gt`, `ProbabilityTheory.groupCouponMeasure_real_le_count`, `ProbabilityTheory.groupCoupon_fin4_benchmark`.

**Literature-linked results**

- *theorem, exact match* — Proves uniform-finset and PMF equivalences, mutual draw independence, exact inclusion-exclusion mass formulas for covered target counts, and the measure-theoretic bridge identifying cumulative coverage probabilities with Stadje distribution. (39 declarations; Stadje 1990)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Stadje 1990](https://doi.org/10.1017/s000186780002317x), *The collector's problem with group drawings*


### Matthews' Upper and Lower Cover-Time Bounds

`PaperLib.Probability.CoveringHittingTimes.Matthews` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/Matthews.lean) · 15 public theorems · 4 definitions · 937 lines

For a homogeneous discrete-time Markov kernel `κ : Kernel S S` on a measurable state space `S` with measurable singletons, symmetrizing prefix-covering stopping times over all `m!` permutations of an `m`-element target set and pairing last-hit indicators across transpositions reduces expected subset and global covering times to harmonic-number multiples of extremal pairwise hitting times.

**Main declarations**

- `ProbabilityTheory.Kernel.ennreal_harmonic_eq_sum`, `ProbabilityTheory.Kernel.ennreal_harmonic_sub_one_eq_sum`: `ℝ≥0∞` reciprocal-sum formulas for `harmonic m` and `harmonic m - 1`.
- `ProbabilityTheory.Kernel.meanCoverAfter_finset_le_avg_add_sSup_mul_harmonic_sub_one`, `ProbabilityTheory.Kernel.meanCoverAfter_le_avg_add_sSup_mul_harmonic_sub_one`, `ProbabilityTheory.Kernel.meanCoverAfter_le_sSup_insert_mul_harmonic`, `ProbabilityTheory.Kernel.meanCoverAfter_le_sSup_mul_harmonic_pred`, `ProbabilityTheory.Kernel.sInf_mul_harmonic_pred_le_meanCoverAfter`: Matthews' upper and lower cover-time bounds.
- `ProbabilityTheory.Kernel.sInf_mul_harmonic_pred_le_iSup_meanCoverTime`, `ProbabilityTheory.Kernel.meanCoverAfter_eq_mul_harmonic_pred_of_const`, `ProbabilityTheory.Kernel.meanCoverTime_eq_mul_harmonic_pred_of_const`, `ProbabilityTheory.Kernel.iSup_meanCoverTime_lt_top_of_isIrreducible`, `ProbabilityTheory.Kernel.meanCoverTime_ne_top_of_isIrreducible`, `ProbabilityTheory.Kernel.exists_meanCoverAfter_pair_eq_one`: global subset lower bound, constant-hitting exact formulas, finite irreducible cover-time finiteness, and `[Nontrivial S]` sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Proves Matthews refined and worst-case harmonic upper bounds and subset-minimum harmonic lower bounds on expected Markov chain subset and global cover times, with exact equality under constant off-diagonal hitting times. (15 declarations; Matthews 1988)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Matthews 1988](https://doi.org/10.1214/aop/1176991686), *Covering Problems for Markov Chains*


### Mean Hitting Times, First-Step Harmonicity, and the Commute Metric

`PaperLib.Probability.CoveringHittingTimes.MeanHitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/MeanHitting.lean) · 36 public theorems · 4 definitions · 971 lines

This file develops the extended-real expectation theory of first entrance times, state-to-state hitting times, and commute times for discrete-time homogeneous Markov kernels on general measurable state spaces.

**Main declarations**

- `MeasureTheory.enat_toENNReal_eq_encard_Iio`, `MeasureTheory.lintegral_toENNReal_eq_tsum_measure_gt`, `MeasureTheory.lintegral_toENNReal_eq_tsum_measure_ge_succ`, `MeasureTheory.lintegral_toENNReal_le_mul_tsum_measure_ge_mul`: tail-sum expectation identities and block tail inequality for `WithTop ℕ`-valued random variables.
- `ProbabilityTheory.Kernel.meanSetHittingTime`: expected entrance time `𝔼_x[H_A]` into `A : Set S`.
- `ProbabilityTheory.Kernel.meanHittingTime`: expected hitting time `𝔼_x[H_{y}]` from `x` to `y`.
- `ProbabilityTheory.Kernel.commuteTime`: symmetrized commute time `κ.meanHittingTime x y + κ.meanHittingTime y x`.
- `ProbabilityTheory.Kernel.lintegral_hittingAfter_markovChainLaw_eq`, `ProbabilityTheory.HasLaw.lintegral_hittingAfter_eq`: mixture disintegration of expected entrance times under `markovChainLaw ν κ` and arbitrary `HasLaw` realizations.
- `ProbabilityTheory.Kernel.hittingAfter_one_eq_one_add_shift`, `ProbabilityTheory.Kernel.ae_eval_zero_mem_of_mem`, `ProbabilityTheory.Kernel.ae_eval_zero_eq_self`: one-step hitting-time shift identity and Dirac initial-coordinate almost-sure membership laws.
- `ProbabilityTheory.Kernel.meanSetHittingTime_eq_zero_of_mem`, `ProbabilityTheory.Kernel.meanSetHittingTime_eq_one_add_lintegral`, `ProbabilityTheory.Kernel.meanReturnTime_eq_one_add_lintegral_meanHittingTime`: first-step Poisson equations and return-time identity.
- `ProbabilityTheory.Kernel.meanSetHittingTime_le_of_superharmonic`, `ProbabilityTheory.Kernel.eq_meanSetHittingTime_of_bounded`, `ProbabilityTheory.Kernel.eq_meanSetHittingTime_of_finite`, `ProbabilityTheory.Kernel.exists_unbounded_poisson_solution_gt_meanSetHittingTime`: minimal nonnegative superharmonic characterization, uniqueness of bounded / finite-state Poisson solutions, and unbounded infinite-state non-uniqueness counterexample.
- `ProbabilityTheory.Kernel.meanHittingTime_triangle`, `ProbabilityTheory.Kernel.commuteTime_triangle`, `ProbabilityTheory.Kernel.two_le_commuteTime_of_ne`, `ProbabilityTheory.Kernel.exists_meanHittingTime_one_and_commuteTime_top`, `ProbabilityTheory.Kernel.exists_commuteTime_eq_two`: triangle inequalities, extended-metric laws, and `[Nontrivial S]` sharpness witnesses for `meanHittingTime` and `commuteTime`.

**Literature-linked results**

- *theorem, close match* — Establishes integer tail-sum layer-cake expectations, first-step Poisson harmonicity and minimal nonnegative superharmonic characterization of mean hitting times, and triangle-inequality metric properties of commute times. (36 declarations; Coppersmith, Tetali & Winkler 1993; Chandra, Raghavan, Ruzzo et al. 1996)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Coppersmith, Tetali & Winkler 1993](https://doi.org/10.1137/0406029), *Collisions Among Random Walks on a Graph*; [Chandra, Raghavan, Ruzzo et al. 1996](https://doi.org/10.1007/bf01270385), *The electrical resistance of a graph captures its commute and cover times*


### Hitting Times of Monotone Set Families under Uniform I.I.D. Sampling

`PaperLib.Probability.CoveringHittingTimes.MonotoneFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/MonotoneFamily.lean) · 21 public theorems · 3 definitions · 827 lines

This module develops the exact distribution and expectation theory of the first hitting time of an upward-closed family of finite subsets under independent uniform sampling with replacement on a finite nonempty state space.

**Main declarations**

- `MeasureTheory.prefixFinset`, `MeasureTheory.prefixFinset_def`, `MeasureTheory.prefixFinset_zero`, `MeasureTheory.prefixFinset_mono`, `MeasureTheory.prefixFinset_subset_univ`, `MeasureTheory.measurable_prefixFinset`: prefix collected set of the first `m` coordinates and its basic and measurability properties.
- `MeasureTheory.familyHittingTime`, `MeasureTheory.familyHittingTime_def`, `MeasureTheory.coe_succ_le_familyHittingTime_iff`, `MeasureTheory.familyHittingTime_eq_zero_of_empty_mem`, `MeasureTheory.measurable_familyHittingTime`: first hitting time of a family `ℱ : Set (Finset α)`, upward-closed tail characterization, zero-time boundary law when `∅ ∈ ℱ`, and measurability.
- `MeasureTheory.iidUniformMeasure`, `MeasureTheory.iidUniformMeasure_def`, `MeasureTheory.isProbabilityMeasure_iidUniformMeasure`, `MeasureTheory.iidUniformMeasure_prefixFinset_subset`, `MeasureTheory.iidUniformMeasureReal_prefixFinset_eq`, `MeasureTheory.tsum_iidUniformMeasureReal_prefixFinset_eq`: i.i.d. uniform product measure on `ℕ → α`, prefix-subset power law, inclusion–exclusion formula for exact prefix sets, and reciprocal-binomial geometric series identity.
- `MeasureTheory.lintegral_familyHittingTime_ne_top`, `MeasureTheory.toReal_lintegral_familyHittingTime_eq_sum_filter`, `MeasureTheory.toReal_lintegral_familyHittingTime_eq_sum_nonRecovery`, `MeasureTheory.toReal_lintegral_familyHittingTime_eq_one_add_sum_nonRecovery`, `MeasureTheory.toReal_lintegral_familyHittingTime_eq_harmonic_sub_sum_recovery`: finiteness and exact real expectation identities for hitting times of upward-closed families containing `Finset.univ`.
- `MeasureTheory.toReal_lintegral_familyHittingTime_fin_two_mem_zero`, `MeasureTheory.toReal_lintegral_familyHittingTime_fin_two_singleton_univ`, `MeasureTheory.lintegral_familyHittingTime_univ_eq_zero`: concrete non-vacuity and `∅ ∈ ℱ` boundary witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves inclusion-exclusion prefix-occupancy mass formulas and exact finite-sum non-recovery and harmonic-deficit expectation identities for hitting times of upward-closed set families under uniform sampling. (21 declarations; Flajolet, Gardy & Thimonier 1992; Stadje 1990)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Flajolet, Gardy & Thimonier 1992](https://doi.org/10.1016/0166-218x(92)90177-c), *Birthday paradox, coupon collectors, caching algorithms and self-organizing search*; [Stadje 1990](https://doi.org/10.1017/s000186780002317x), *The collector's problem with group drawings*


### Multiple Independent Random Walks: Hitting and Covering Times

`PaperLib.Probability.CoveringHittingTimes.MultipleWalks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/MultipleWalks.lean) · 76 public theorems · 12 definitions · 1,117 lines

Given a homogeneous discrete-time Markov kernel `κ : Kernel S S` on a measurable state space `S` and a number of walks `k : ℕ`, we model `k` independent trajectories on the product path space `Fin k → ℕ → S` equipped with the product path law `ProbabilityTheory.multipleMarkovChainLaw ν κ := Measure.pi (fun i ↦ markovChainLaw (ν i) κ)`, with its i.i.d. specialization `ProbabilityTheory.iidMarkovChainLaw k μ κ` and deterministic starting-configuration specialization `ProbabilityTheory.pointMarkovChainLaw u κ`.

**Main declarations**

- `MeasureTheory.multiHittingTime`, `MeasureTheory.multiCoverTime`, `MeasureTheory.multiFullCoverTime`: multi-walk pathwise hitting, subset covering, and global covering times, with sublevel characterizations, monotonicity, and measurability.
- `ProbabilityTheory.multipleMarkovChainLaw`, `ProbabilityTheory.iidMarkovChainLaw`, `ProbabilityTheory.pointMarkovChainLaw`: product Markov chain path laws, measurability, disintegration (`multipleMarkovChainLaw_eq_bind`), tail factorizations, and union bounds.
- `ProbabilityTheory.Kernel.meanMultiSetCoverTime`, `ProbabilityTheory.Kernel.meanMultiCoverTimeFrom`, `ProbabilityTheory.Kernel.meanMultiCoverTimeDist`, `ProbabilityTheory.Kernel.worstMultiCoverTime`, `ProbabilityTheory.Kernel.meanMultiHittingTimeFrom`, `ProbabilityTheory.Kernel.worstMultiHittingTime`: expected multi-walk cover and hitting times, tail-sum formulas, Tonelli disintegration, `k = 1` reductions, antitonicity in `k`, and the `cycleKernel 2` speedup witness.

**Literature-linked results**

- *theorem, close match* — Establishes pathwise lattice and walk-count monotonicity, product-measure survival factorization for multi-walk hitting and cover tails, disintegration of i.i.d. multi-walk expectations, and antitone speedup in the number of independent walks. (76 declarations; Alon, Avin, Koucký et al. 2011)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Alon, Avin, Koucký et al. 2011](https://doi.org/10.1017/s0963548311000125), *Many Random Walks Are Faster Than One*


### Partial Coupon Collector Stopping Times and Tail Bounds

`PaperLib.Probability.CoveringHittingTimes.PartialCouponCollector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/PartialCouponCollector.lean) · 29 public theorems · 5 definitions · 1,368 lines

For a finite nonempty measurable state space `S` with measurable singletons, let `w := Fintype.card S`. This module models `r` independent uniform draws with replacement on `S` via `ProbabilityTheory.uniformOnSampleMeasure r S` on `Fin r → S`, and infinite independent uniform draw sequences via `ProbabilityTheory.uniformOnSeqMeasure S` on `ℕ → S`.

**Main declarations**

- `ProbabilityTheory.uniformOnSampleMeasure`, `ProbabilityTheory.uniformOnSampleMeasure_def`, `ProbabilityTheory.instIsProbabilityMeasureUniformOnSampleMeasure`, `ProbabilityTheory.uniformOnSampleMeasure_eq_uniformOn_univ`: uniform measure on `Fin r → S` and its probability-measure instance.
- `ProbabilityTheory.uniformOnSeqMeasure`, `ProbabilityTheory.uniformOnSeqMeasure_def`, `ProbabilityTheory.instIsProbabilityMeasureUniformOnSeqMeasure`, `ProbabilityTheory.measurePreserving_prefix_uniformOnSeqMeasure`: infinite i.i.d. uniform sequence measure on `ℕ → S` and prefix projection invariance.
- `ProbabilityTheory.partialCoverDraws`, `ProbabilityTheory.partialCoverDraws_def`, `ProbabilityTheory.partialCoverDraws_zero`, `ProbabilityTheory.partialCoverDraws_one`, `ProbabilityTheory.lt_partialCoverDraws_iff_ncard`, `ProbabilityTheory.lt_partialCoverDraws_iff`, `ProbabilityTheory.measurable_partialCoverDraws`, `ProbabilityTheory.uniformOnSeqMeasure_coe_lt_partialCoverDraws`: partial coupon-collection draw count, measurability, and finite-prefix tail equivalence.
- `ProbabilityTheory.lintegral_partialCoverDraws`, `ProbabilityTheory.toReal_lintegral_partialCoverDraws`, `ProbabilityTheory.integral_toReal_partialCoverDraws`, `ProbabilityTheory.mul_log_add_eulerMascheroni_sub_harmonic_lt`, `ProbabilityTheory.mul_harmonic_sub_lt_mul_log_add_one_add_eulerMascheroni`: exact harmonic expectation formulas and strict Euler--Mascheroni logarithmic bounds.
- `ProbabilityTheory.uniformOnSampleMeasure_disjoint_range`, `ProbabilityTheory.uniformOnSampleMeasure_card_image_lt_le_choose_mul_prod`, `ProbabilityTheory.uniformOnSampleMeasure_card_image_lt_le_exp_harmonic`, `ProbabilityTheory.uniformOnSampleMeasure_card_image_lt_le_exp_div`, `ProbabilityTheory.uniformOnSampleMeasure_card_image_lt_le_rpow`, `ProbabilityTheory.uniformOnSeqMeasure_partialCoverDraws_gt_ceil_le`, `ProbabilityTheory.uniformOnSeqMeasure_partialCoverDraws_gt_add_one_le`: subset avoidance formula and union-bound, harmonic-exponential, and power-law upper tail inequalities.
- `ProbabilityTheory.integral_missedCoupons_eq`, `ProbabilityTheory.variance_missedCoupons_le`, `ProbabilityTheory.chebyshev_card_image_lt_ge`, `ProbabilityTheory.uniformOnSampleMeasure_fin2_card_image_lt_two`, `ProbabilityTheory.exists_partialCouponCollector_nontrivial_witness`, `ProbabilityTheory.exists_partialCouponCollector_floor_tail_gap`: missed-coupon mean/variance bounds, Chebyshev lower tail bound, exact `Fin 2` formula, and `Fin 2` witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the exact harmonic-difference expectation formula, Euler-Mascheroni logarithmic sandwich bounds, combinatorial exponential upper-tail bounds, and missed-coupon Chebyshev lower-tail estimates for partial coupon collection. (29 declarations; Flajolet, Gardy & Thimonier 1992; Stadje 1990)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Flajolet, Gardy & Thimonier 1992](https://doi.org/10.1016/0166-218x(92)90177-c), *Birthday paradox, coupon collectors, caching algorithms and self-organizing search*; [Stadje 1990](https://doi.org/10.1017/s000186780002317x), *The collector's problem with group drawings*


### Return Times, Last Passage Times, and Recurrent Sampling Cover-Time Bounds

`PaperLib.Probability.CoveringHittingTimes.RecurrentReturn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/RecurrentReturn.lean) · 86 public theorems · 13 definitions · 1,455 lines

Flags: 1 formalization caveat

Develops forward return times (`returnTime`), backward last passage times (`lastPassageTime`), maximum residual times (`maxResidTime`), forward cover return times (`coverReturnTime`), recurrent sampling (`IsRecurrentSampling`), conditional return/cover parameters (`tHit`, `tTarget`, `tCov`), exponential and polynomial moment bounds, the logarithmic cover-time bound (`tCov_le_mul_logb`), summed and uniform residual bounds, and periodic/transient witness processes.

**Public declarations** (extracted from source; the module docstring lists none)

`returnTime`, `returnTime_def`, `coe_add_returnTime_eq_hittingAfter`, `returnTime_add_coe_eq_hittingAfter`, `one_le_returnTime`, `pos_of_returnTime_eq_coe`, `returnTime_le_coe_iff`, `returnTime_lt_coe_iff`, `coe_le_returnTime_iff`, `returnTime_eq_top_iff`, `coe_le_returnTime_add_mul_of_le`, `measurable_returnTime`, `Adapted.measurable_returnTime`, `Adapted.measurableSet_coe_le_returnTime`, `Adapted.measurableSet_coe_le_returnTime_add_mul`, `lastPassageTime`, `lastPassageTime_def`, `lastPassageTime_zero`, `one_le_lastPassageTime`, `lastPassageTime_le`, `lastPassageTime_one`, `lastPassageTime_eq_self`, `lastPassageTime_eq_pred`, `lastPassageTime_le_iff`, `lastPassageTime_le_iff_le_returnTime`, `lastPassageTime_eq_of_lt_returnTime`, `Adapted.measurable_lastPassageTime`, `sum_Icc_mul_sum_Icc_lastPassageTime_eq`, `sum_Icc_mul_sum_Icc_lastPassageTime_le`, `sum_Icc_mul_sum_Icc_lastPassageTime_quad_eq`, `sum_Icc_mul_sum_Icc_lastPassageTime_quad_le`, `sum_Icc_one_nat_add_eq`, `sum_Ico_filter_le_returnTime_le`, `sum_Icc_mul_sum_Icc_lastPassageTime_quad_le_returnTime`, `maxResidTime`, `maxResidTime_def`, `maxResidTime_zero`, `maxResidTime_le_sub_one`, `maxResidTime_lt`, `le_maxResidTime_iff` …

**Literature-linked results**

- *theorem, close match* — Proves dual window-sum identities linking backward last passage times to forward return times, geometric exponential and polynomial conditional return moments, logarithmic bounds on conditional cover times, and uniform residual-time moment bounds. (86 declarations; Broder & Karlin 1989; Matthews 1988; Alon, Avin, Koucký et al. 2011)

**Sources**: [Meyn, Tweedie & Glynn 2009](https://doi.org/10.1017/cbo9780511626630), *Markov Chains and Stochastic Stability*; [Broder & Karlin 1989](https://doi.org/10.1007/bf01048273), *Bounds on the cover time*; [Matthews 1988](https://doi.org/10.1214/aop/1176991686), *Covering Problems for Markov Chains*; [Alon, Avin, Koucký et al. 2011](https://doi.org/10.1017/s0963548311000125), *Many Random Walks Are Faster Than One*


### Spanning Walk Cover Bounds, Regular Cover Times, and $\gamma_2(\sqrt{R_{\mathrm{eff}}})$

`PaperLib.Probability.CoveringHittingTimes.RegularCoverTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/RegularCoverTime.lean) · 5 public theorems · 1 definitions · 710 lines

This module develops deterministic spanning-walk bounds for random-walk cover times and generic chaining complexity under the effective-resistance square-root metric on connected finite simple graphs `G : SimpleGraph V`:

1. **Short spanning closed walks**: every connected finite graph on `n` vertices admits a closed walk based at any `v₀ : V` visiting every vertex of `V` with length at most `2 * (n - 1)` (`SimpleGraph.exists_closed_walk_covering_univ`).
2. **Graph and regular-degree cover-time upper bounds**: combining the spanning closed walk with the sequential walk commute bound (`meanCoverAfter_le_sum_commuteTime`), the electrical commute-time identity (`commuteTime_randomWalkKernel_toReal`), and unit-flow resistance estimates along single edges (`G.effectiveResistance 1 u v ≤ 1`) yields `SimpleGraph.meanCoverTime_randomWalkKernel_le`: `(G.randomWalkKernel.meanCoverTime x).toReal ≤ 4 * |E| * (n - 1)`, and for `d`-regular connected graphs (`2 * |E| = d * n`), `SimpleGraph.meanCoverTime_randomWalkKernel_le_of_isRegularOfDegree`: `(G.randomWalkKernel.meanCoverTime x).toReal ≤ 2 * d * n ^ 2`.
3. **$\gamma_2(\sqrt{R_{\mathrm{eff}}})$ bound**: ordering vertices along a spanning closed walk of length `L ≤ 2 * (n - 1)` embeds `V` into the walk index set `{0, …, L}` with `R_eff(1; u, v) ≤ |τ(u) - τ(v)|`. Quantizing `[0, L]` into `N_k = admissibleCard k` dyadic intervals constructs an admissible nested partition sequence whose level-`k` cells have `√R_eff`-diameter at most `√(2 * n) / 2 ^ k`, yielding `SimpleGraph.gamma2_sqrt_effectiveResistance_le`: `ProbabilityTheory.gamma2 Set.univ (fun u v ↦ Real.sqrt (G.effectiveResistance 1 u v)) ≤ 12 * Real.sqrt n`.

**Main declarations**

- `SimpleGraph.exists_closed_walk_covering_univ`: spanning closed walk of length at most `2 * (Fintype.card V - 1)`.
- `SimpleGraph.meanCoverTime_randomWalkKernel_ne_top`: finiteness of `G.randomWalkKernel.meanCoverTime` on connected finite simple graphs.
- `SimpleGraph.meanCoverTime_randomWalkKernel_le`: `4 * |E| * (n - 1)` expected cover-time upper bound on connected finite simple graphs.
- `SimpleGraph.meanCoverTime_randomWalkKernel_le_of_isRegularOfDegree`: `2 * d * n ^ 2` expected cover-time upper bound for connected `d`-regular finite simple graphs.
- `SimpleGraph.gamma2_sqrt_effectiveResistance_le`: `12 * √n` upper bound on `ProbabilityTheory.gamma2 Set.univ (fun u v ↦ Real.sqrt (G.effectiveResistance 1 u v))`.

**Literature-linked results**

- *theorem, exact match* — Proves existence of short closed spanning walks on connected finite simple graphs and derives the 2|E|(n - 1) general random-walk cover-time bound and d n(n - 1) regular-graph cover-time bound. (6 declarations; Chandra, Raghavan, Ruzzo et al. 1996; Broder & Karlin 1989; Feige 1995)
- *theorem, close match* — Establishes generic chaining γ₂ complexity upper bounds under the square-root effective-resistance metric on connected finite simple graphs. (2 declarations; Ding, Lee & Peres 2012; Talagrand 2014)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Chandra, Raghavan, Ruzzo et al. 1996](https://doi.org/10.1007/bf01270385), *The electrical resistance of a graph captures its commute and cover times*; [Broder & Karlin 1989](https://doi.org/10.1007/bf01048273), *Bounds on the cover time*; [Feige 1995](https://doi.org/10.1002/rsa.3240060106), *A tight upper bound on the cover time for random walks on graphs*; [Ding, Lee & Peres 2012](https://doi.org/10.4007/annals.2012.175.3.8), *Cover times, blanket times, and majorizing measures*; [Talagrand 2014](https://doi.org/10.1007/978-3-642-54075-2), *Upper and Lower Bounds for Stochastic Processes*


### Submultiplicative Survival Tails and Finite-State Hitting Moments

`PaperLib.Probability.CoveringHittingTimes.TailBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/TailBounds.lean) · 45 public theorems · 2 definitions · 831 lines

For a discrete-time homogeneous Markov kernel `κ : Kernel S S` on a measurable state space `S`, if the coordinate trajectory avoids (or fails to cover) a target set `A ⊆ S` up to time `m + n`, the Markov property at deterministic horizon `m` decouples survival over the final `n` steps from the history up to time `m`. Bounding the post-`m` conditional survival probability uniformly over the time-`m` state yields submultiplicativity of worst-case survival tails and geometric upper bounds on mean hitting and covering times whenever some positive block horizon `m` achieves uniform survival probability strictly below `1`.

**Main declarations**

- `ProbabilityTheory.Kernel.maxHittingTail`, `ProbabilityTheory.Kernel.maxCoverTail`: worst-case hitting and covering survival probabilities at horizon `n : ℕ` across all starting states `x : S`.
- `ProbabilityTheory.Kernel.markovChainLaw_hittingAfter_ge_add_le`, `ProbabilityTheory.Kernel.maxHittingTail_add_le`, `ProbabilityTheory.Kernel.maxHittingTail_mul_le`: submultiplicativity and geometric block decay of hitting survival tails for arbitrary initial measures `ν : Measure S`.
- `ProbabilityTheory.Kernel.markovChainLaw_coverAfter_ge_add_le`, `ProbabilityTheory.Kernel.maxCoverTail_add_le`, `ProbabilityTheory.Kernel.maxCoverTail_mul_le`: submultiplicativity and geometric block decay of covering survival tails over finite target sets with measurable singletons.
- `ProbabilityTheory.Kernel.mul_maxHittingTail_le_iSup_meanSetHittingTime`, `ProbabilityTheory.Kernel.mul_maxCoverTail_le_iSup_lintegral_coverAfter`: Markov lower bounds on worst-case expected hitting and covering times.
- `ProbabilityTheory.Kernel.meanSetHittingTime_le_of_maxHittingTail_lt_one`, `ProbabilityTheory.Kernel.iSup_meanSetHittingTime_le_of_maxHittingTail_lt_one`, `ProbabilityTheory.Kernel.iSup_meanSetHittingTime_lt_top_of_maxHittingTail_lt_one`, `ProbabilityTheory.Kernel.lintegral_coverAfter_le_of_maxCoverTail_lt_one`, `ProbabilityTheory.Kernel.iSup_lintegral_coverAfter_le_of_maxCoverTail_lt_one`, `ProbabilityTheory.Kernel.iSup_lintegral_coverAfter_lt_top_of_maxCoverTail_lt_one`: geometric expectation upper bounds from single-block survival contraction.
- `ProbabilityTheory.Kernel.exists_maxHittingTail_lt_one_of_finite`, `ProbabilityTheory.Kernel.iSup_meanSetHittingTime_lt_top_of_finite`, `ProbabilityTheory.Kernel.iSup_meanHittingTime_lt_top_of_isIrreducible`, `ProbabilityTheory.Kernel.iSup_commuteTime_lt_top_of_isIrreducible`: finite-state uniform block contraction and finiteness of worst-case hitting and commute expectations.
- `ProbabilityTheory.Kernel.exists_maxHittingTail_one_and_two_eq_zero`, `ProbabilityTheory.Kernel.exists_forall_maxHittingTail_eq_one`, `ProbabilityTheory.Kernel.exists_pair_maxCoverTail_three_eq_zero`: `[Nontrivial S]` witnesses exhibiting both strict multi-step contraction and persistent non-contraction.

**Literature-linked results**

- *theorem, close match* — Proves Markov submultiplicativity of worst-case hitting and finite-target covering survival tails, geometric expectation bounds from sub-unit block survival tails, and finiteness of worst-case hitting and commute times on finite irreducible chains. (45 declarations; Matthews 1988; Broder & Karlin 1989; Feige 1995)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Matthews 1988](https://doi.org/10.1214/aop/1176991686), *Covering Problems for Markov Chains*; [Broder & Karlin 1989](https://doi.org/10.1007/bf01048273), *Bounds on the cover time*; [Feige 1995](https://doi.org/10.1002/rsa.3240060406), *A tight lower bound on the cover time for random walks on graphs*


### Flat-Torus Geodesic Distance, Cubes, and Brownian Ball Cover Times

`PaperLib.Probability.CoveringHittingTimes.TorusBallCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/TorusBallCover.lean) · 41 public theorems · 6 definitions · 1,193 lines

On the `d`-dimensional unit flat torus `UnitAddTorus (Fin d) = Fin d → AddCircle (1 : ℝ)`, the default product metric `dist` is the `L^∞` box distance rather than the Riemannian Euclidean distance induced by `UnitAddTorus.flatMetric d`. This module introduces the canonical `L^2` geodesic distance `PaperLib.UnitAddTorus.torusDist`, proves its exact compatibility with embedded Euclidean balls `UnitAddTorus.torusBall` at all radii, defines closed `L^∞` torus cubes `PaperLib.UnitAddTorus.torusCube` with their Haar volume formula, and develops the pathwise and stochastic theory of Brownian ball cover times on `UnitAddTorus (Fin d)`, all under standard Lean axioms:

1. **Flat-torus `L^2` distance and `L^∞` cubes**: `PaperLib.UnitAddTorus.torusDist` (`dist` in `WithLp 2`), symmetry, triangle inequality, translation invariance, exact ball identity `{z | torusDist x₀ z < r} = UnitAddTorus.torusBall x₀ r` for all `r : ℝ`, diameter bound `torusDist x y ≤ Real.sqrt d / 2`, and closed `L^∞` cubes `PaperLib.UnitAddTorus.torusCube` with Haar volume `ENNReal.ofReal (side ^ d)` for `0 ≤ side ≤ 1`.
2. **Torus Brownian motion and ball cover times**: `PaperLib.ProbabilityTheory.torusBrownianProcess`, `PaperLib.ProbabilityTheory.torusPointCoverTime`, `PaperLib.ProbabilityTheory.torusSubsetCoverTime`, and `PaperLib.ProbabilityTheory.torusCoverTime`, with monotonicity in sets, antotonicity in radii, union identities, vanishing above the torus covering radius `Real.sqrt d / 2`, and pointwise invariance of `torusCoverTime` under arbitrary random initial positions `X₀ : Ω → UnitAddTorus (Fin d)`.
3. **Measurability on compact target sets**: Borel measurability (`Measurable` and `AEMeasurable`) of `torusSubsetCoverTime` and `torusCoverTime` for compact target sets `K` along sample-path continuous processes via finite `(1 / (m + 1))`-nets and rational times.
4. **Almost-sure finiteness for torus Brownian motion**: for every `d : ℕ`, `0 < ε`, arbitrary initial state `X₀ : Ω → UnitAddTorus (Fin d)`, and `IsIndepBrownian W P`, `∀ᵐ ω ∂P, torusCoverTime (torusBrownianProcess X₀ W) ε ω < ⊤`, proved via independent unit-time Gaussian increments hitting finite torus nets.

**Main declarations**

- `PaperLib.UnitAddTorus.torusDist`, `PaperLib.UnitAddTorus.setOf_torusDist_lt_eq_torusBall`, `PaperLib.UnitAddTorus.torusDist_le_sqrt_div_two`: flat-torus `L^2` distance, compatibility with `UnitAddTorus.torusBall`, and global diameter bound.
- `PaperLib.UnitAddTorus.torusCube`, `PaperLib.UnitAddTorus.volume_torusCube`: closed `L^∞` torus cubes and Haar volume `side ^ d`.
- `PaperLib.ProbabilityTheory.torusBrownianProcess`, `PaperLib.ProbabilityTheory.torusPointCoverTime`, `PaperLib.ProbabilityTheory.torusSubsetCoverTime`, `PaperLib.ProbabilityTheory.torusCoverTime`: torus Brownian process and ball cover times.
- `PaperLib.ProbabilityTheory.torusCoverTime_torusBrownianProcess_eq_zero_start`: pointwise invariance of full-torus cover times under arbitrary initial positions.
- `PaperLib.ProbabilityTheory.measurable_torusSubsetCoverTime`, `PaperLib.ProbabilityTheory.measurable_torusCoverTime`, `PaperLib.ProbabilityTheory.aemeasurable_torusSubsetCoverTime_torusBrownianProcess`, `PaperLib.ProbabilityTheory.aemeasurable_torusCoverTime_torusBrownianProcess`: measurability on compact target sets.
- `PaperLib.ProbabilityTheory.torusCoverTime_torusBrownianProcess_ae_lt_top`: almost-sure finiteness of torus Brownian cover times.

**Literature-linked results**

- *theorem, close match* — Proves geodesic metric compatibility with embedded Euclidean balls, Haar cube volume formulas, translation invariance and measurability of torus Brownian ε-ball cover times, and almost-sure finiteness of positive-radius Brownian torus cover times. (41 declarations; Dembo, Peres, Rosen & Zeitouni 2004; Belius 2013)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Dembo, Peres, Rosen & Zeitouni 2004](https://doi.org/10.4007/annals.2004.160.433), *Cover times for Brownian motion and random walks in two dimensions*; [Belius 2013](https://doi.org/10.1007/s00440-012-0467-7), *Gumbel fluctuations for cover times in the discrete torus*


### Mean Cover Times and Sequential Walk Cover Bounds

`PaperLib.Probability.CoveringHittingTimes.WalkCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CoveringHittingTimes/WalkCover.lean) · 22 public theorems · 3 definitions · 502 lines

For a homogeneous discrete-time Markov kernel `κ : Kernel S S` on a measurable state space `S`, `ProbabilityTheory.Kernel.meanCoverAfter κ A x` and `ProbabilityTheory.Kernel.meanCoverTime κ x` measure the `ℝ≥0∞`-valued expected pathwise subset and global covering times started from `x : S`.

**Main declarations**

- `ProbabilityTheory.Kernel.meanCoverAfter`, `ProbabilityTheory.Kernel.meanCoverTime`: expected subset and global covering times, monotonicity, infinite-set behavior, starting-state reduction, measurability, and `markovChainLaw` / `HasLaw` disintegrations.
- `ProbabilityTheory.Kernel.meanHittingTime_le_sum_chain`, `ProbabilityTheory.Kernel.meanCoverAfter_le_sum_meanHittingTime`, `ProbabilityTheory.Kernel.meanCoverAfter_le_sum_commuteTime`: directed hitting chain inequality and sequential walk hitting and commute upper bounds on subset cover times.
- `ProbabilityTheory.Kernel.exists_walk_meanCoverAfter_eq_one`, `ProbabilityTheory.Kernel.exists_meanCoverAfter_pair_eq_top`: `[Nontrivial S]` sharpness and finite-vs-infinite cover-time witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes infinite-target divergence, starting-state insertion/removal invariance, measurability in the initial state, sequential walk hitting-chain inequalities, and sum-of-hitting and sum-of-commute upper bounds on mean cover times. (22 declarations; Matthews 1988; Chandra, Raghavan, Ruzzo et al. 1996)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Matthews 1988](https://doi.org/10.1214/aop/1176991686), *Covering Problems for Markov Chains*; [Chandra, Raghavan, Ruzzo et al. 1996](https://doi.org/10.1007/bf01270385), *The electrical resistance of a graph captures its commute and cover times*


