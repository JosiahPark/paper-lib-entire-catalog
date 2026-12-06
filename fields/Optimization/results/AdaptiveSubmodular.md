# Adaptive Submodular

Area `PaperLib.Optimization.AdaptiveSubmodular` of DeepMind's PaperLib: 10 modules, 271 public theorems, 104 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 71 | Partial Realizations, Conditional Marginal Utilities, and Adaptive Submodularity |
| `CardinalityGreedy` | 18 | Cardinality-Constrained and Partition-Matroid Adaptive Greedy Policies |
| `CoinCharging` | 19 | Coin-Tested Execution Trace and Deferred-Decision Identities for Hereditary Greedy |
| `Greedy` | 17 | Deferred-Coin Charging, Rejected-Item Bounds, and Dominance for Hereditary Greedy |
| `GreedyCore` | 19 | Canonical IIA Argmax and Weighted Hereditary Adaptive Greedy Policies |
| `IndepFamily` | 30 | Hereditary Independence Families, $k$-Boundedness, and Prefix Charging |
| `Partition` | 8 | The Calinescu–Chekuri–Pál–Vondrák Partition Theorem and Partition Matroids |
| `Policy` | 51 | Adaptive Policies, Concatenation, Bernoulli Subsampling, and Convex Mixtures |
| `Telescoping` | 6 | Adaptive Submodular Telescoping and Disjoint-Range Submodular Differences |
| `Truncation` | 32 | Policy Truncation and Adaptive-Monotonicity Concatenation Laws |

### Partial Realizations, Conditional Marginal Utilities, and Adaptive Submodularity

`PaperLib.Optimization.AdaptiveSubmodular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AdaptiveSubmodular/Basic.lean) · 71 public theorems · 20 definitions · 1,099 lines

Flags: 1 formalization caveat

This module develops the foundational framework of adaptive submodular optimization over finite ground sets with stochastic item outcomes:

- **Partial realizations (`AdaptiveSubmodular.PartialRealization`)**: observed domain-value pairs `(dom, val)` with their sigma-type equivalence `PartialRealization.equivSigma`, finite-type instance, consistency relation `PartialRealization.ConsistentWith` against full realizations `φ : E → O`, sub-realization `PartialOrder` and `OrderBot`, restriction constructor `PartialRealization.ofRestrict`, single-item observation extension `PartialRealization.extend`, and union join `PartialRealization.joinConsistent` of mutually consistent sub-realizations.
- **Consistency probabilities and conditional expected marginal utilities**: prior consistency mass `AdaptiveSubmodular.probConsistent`, total-law identity `AdaptiveSubmodular.sum_probConsistent_extend`, prior singleton and empty-set expectations `AdaptiveSubmodular.singletonExpected` and `AdaptiveSubmodular.emptyExpected`, conditional expected marginal utility `AdaptiveSubmodular.condMarginal`, unconditional division-free identity `AdaptiveSubmodular.probConsistent_mul_condMarginal`, and evaluations at observed items, `⊥`, and Dirac point-mass priors `PMF.pure`.
- **Adaptive versus pointwise monotonicity and submodularity**: `AdaptiveSubmodular.IsAdaptiveSubmodular`, `AdaptiveSubmodular.IsAdaptiveMonotone`, `AdaptiveSubmodular.IsPointwiseMonotone`, `AdaptiveSubmodular.IsPointwiseSubmodular`, pointwise-to-adaptive monotonicity (`IsPointwiseMonotone.isAdaptiveMonotone`, `isAdaptiveMonotone_of_forall_monotone`), deterministic equivalences under `PMF.pure` (`isAdaptiveMonotone_pure_iff`, `isAdaptiveSubmodular_pure_iff`), singleton prior upper bounds (`IsAdaptiveSubmodular.condMarginal_le_singletonExpected`, `IsAdaptiveSubmodular.condMarginal_le_singletonExpected_of_isAdaptiveMonotone`), and explicit two-way separation witnesses on `Fin 2` with `Bool` outcomes (`exists_monotone_modular_not_isAdaptiveSubmodular`, `exists_uniform_monotone_isAdaptiveSubmodular_not_isPointwiseSubmodular`).

**Main declarations**

- `AdaptiveSubmodular.PartialRealization`, `AdaptiveSubmodular.PartialRealization.equivSigma`, `AdaptiveSubmodular.PartialRealization.ConsistentWith`, `AdaptiveSubmodular.PartialRealization.ofRestrict`, `AdaptiveSubmodular.PartialRealization.extend`, `AdaptiveSubmodular.PartialRealization.joinConsistent`: partial realizations, sub-realization order, restrictions, single-step extensions, and consistent joins.
- `AdaptiveSubmodular.probConsistent`, `AdaptiveSubmodular.sum_probConsistent_extend`, `AdaptiveSubmodular.singletonExpected`, `AdaptiveSubmodular.emptyExpected`, `AdaptiveSubmodular.condMarginal`, `AdaptiveSubmodular.probConsistent_mul_condMarginal`: consistency probabilities and conditional expected marginal utilities.
- `AdaptiveSubmodular.IsAdaptiveSubmodular`, `AdaptiveSubmodular.IsAdaptiveMonotone`, `AdaptiveSubmodular.IsPointwiseMonotone`, `AdaptiveSubmodular.IsPointwiseSubmodular`, `AdaptiveSubmodular.IsPointwiseMonotone.isAdaptiveMonotone`, `AdaptiveSubmodular.isAdaptiveMonotone_of_forall_monotone`, `AdaptiveSubmodular.isAdaptiveMonotone_pure_iff`, `AdaptiveSubmodular.isAdaptiveSubmodular_pure_iff`, `AdaptiveSubmodular.IsAdaptiveSubmodular.condMarginal_le_singletonExpected`, `AdaptiveSubmodular.IsAdaptiveSubmodular.condMarginal_le_singletonExpected_of_isAdaptiveMonotone`, `AdaptiveSubmodular.exists_monotone_modular_not_isAdaptiveSubmodular`, `AdaptiveSubmodular.exists_uniform_monotone_isAdaptiveSubmodular_not_isPointwiseSubmodular`, `AdaptiveSubmodular.exists_isAdaptiveSubmodular_not_isPointwiseSubmodular`, `AdaptiveSubmodular.exists_isPointwiseSubmodular_not_isAdaptiveSubmodular`: adaptive and pointwise monotonicity and submodularity, deterministic collapse under `PMF.pure`, singleton upper bounds, and two-way separation witnesses.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Golovin & Krause 2010](https://arxiv.org/abs/1003.3967), *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Cardinality-Constrained and Partition-Matroid Adaptive Greedy Policies

`PaperLib.Optimization.AdaptiveSubmodular.CardinalityGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AdaptiveSubmodular/CardinalityGreedy.lean) · 18 public theorems · 15 definitions · 1,466 lines

This module formalizes the $l$-step cardinality-constrained average-case adaptive greedy policy (`AdaptiveSubmodular.cardGreedyDet`) and the blockwise meta-round adaptive greedy policy over partition matroids (`AdaptiveSubmodular.blockGreedyDet`), establishing the $(1 - e^{-l/k})$ and $(1 + \alpha)^{-1}$ adaptive submodular approximation guarantees of Golovin and Krause (2011) under standard Lean axioms:

- **$l$-step adaptive greedy policy (`cardGreedyTree`, `cardGreedyDet`)**: reduced deterministic decision trees selecting at each step an unobserved item maximizing `condMarginal f p x ψ` via `argmaxScore`, with `card_selectedSet_cardGreedyDet_le` and `isFeasiblePolicy_cardGreedyDet`.
- **Golovin–Krause Theorem 5.2 (`expectedUtility_sub_le_mul_cardGreedyDet_step`, `mul_expectedUtility_le_cardGreedyDet`, `mul_expectedUtility_le_cardGreedyDet_of_nonneg`, `one_sub_inv_exp_mul_le_cardGreedyDet`)**: the one-step marginal recurrence, $(1 - e^{-l/k})$ bound for `1 ≤ k`, its `k`-unconditional nonnegative version, and the $(1 - e^{-1})$ `l = k` specialization.
- **Blockwise meta-round adaptive greedy (`blockStepTree`, `blockGreedyTree`, `blockGreedyDet`)**: sequential meta-round adaptive greedy over disjoint blocks `part : Fin b → Finset E` retaining all prior observations across blocks, with `selectedSet_blockGreedyDet_subset`, `card_selectedSet_inter_blockGreedyDet_le`, `expectedUtility_sub_le_mul_blockGreedyDet`, and `expectedUtility_le_one_add_mul_blockGreedyDet`.
- **Non-degenerate two-item witness (`finTwo_cardinality_block_benchmark`)**: explicit stochastic submodular benchmark on `Fin 2` verifying both policies.

**Main declarations**

- `AdaptiveSubmodular.cardGreedyTree`, `AdaptiveSubmodular.cardGreedyTree_zero`, `AdaptiveSubmodular.isReduced_cardGreedyTree`, `AdaptiveSubmodular.cardGreedyDet`, `AdaptiveSubmodular.cardGreedyDet_def`, `AdaptiveSubmodular.cardGreedyDet_zero`, `AdaptiveSubmodular.card_selectedSet_cardGreedyDet_le`, `AdaptiveSubmodular.isFeasiblePolicy_cardGreedyDet`.
- `AdaptiveSubmodular.expectedUtility_sub_le_mul_cardGreedyDet_step`, `AdaptiveSubmodular.mul_expectedUtility_le_cardGreedyDet`, `AdaptiveSubmodular.mul_expectedUtility_le_cardGreedyDet_of_nonneg`, `AdaptiveSubmodular.one_sub_inv_exp_mul_le_cardGreedyDet`.
- `AdaptiveSubmodular.blockStepTree`, `AdaptiveSubmodular.blockGreedyTree`, `AdaptiveSubmodular.isReduced_blockGreedyTree`, `AdaptiveSubmodular.blockGreedyDet`, `AdaptiveSubmodular.blockGreedyDet_def`, `AdaptiveSubmodular.blockGreedyDet_zero`, `AdaptiveSubmodular.selectedSet_blockGreedyDet_subset`, `AdaptiveSubmodular.card_selectedSet_inter_blockGreedyDet_le`, `AdaptiveSubmodular.expectedUtility_sub_le_mul_blockGreedyDet`, `AdaptiveSubmodular.expectedUtility_le_one_add_mul_blockGreedyDet`.
- `AdaptiveSubmodular.finTwo_cardinality_block_benchmark`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Golovin & Krause 2010](https://arxiv.org/abs/1003.3967), *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Coin-Tested Execution Trace and Deferred-Decision Identities for Hereditary Greedy

`PaperLib.Optimization.AdaptiveSubmodular.CoinCharging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AdaptiveSubmodular/CoinCharging.lean) · 19 public theorems · 9 definitions · 980 lines

This module develops the coin-tested candidate set and pre-test observation map for the Bernoulli-subsampled weighted hereditary adaptive greedy policy `hereditaryGreedySampled`, proving the two exact deferred-decision charging identities and the unfiltered rejected-item terminal marginal bounds:

- **Coin-tested trace (`deferredTestedSet`, `deferredTestedObs`)**: all candidate items tested by the independent `Bernoulli(σ)` coins (`selectedSet ⊔ deferredRejectedSet`) together with the partial realization `ψ_e` observed right before each candidate `e` is coin-tested, its sub-realization bound `deferredTestedObs_le_finalObs`, positivity `condMarginal_deferredTestedObs_pos`, and agreement `deferredTestedObs_deferredStepItem` with `deferredStepObs` along `deferredSelectedList`.
- **Exact deferred-decision identities**: `expectedUtility_hereditaryGreedySampled_sub_eq_mul_tested` and `one_sub_mul_expectedUtility_hereditaryGreedySampled_sub_eq_mul_rejected`, holding for arbitrary objectives `(f, p)`, constraint families `ℱ`, weights `w`, and `0 ≤ σ ≤ 1`.
- **Unfiltered rejected-item terminal marginal bounds**: `mul_unfiltered_rejected_le_one_sub_mul_gain` and `mul_unfiltered_rejected_le_gain` under `IsAdaptiveSubmodular f p`.

**Main declarations**

- `AdaptiveSubmodular.deferredTestedSet`, `AdaptiveSubmodular.deferredTestedObs`, `AdaptiveSubmodular.deferredTestedObs_le_finalObs`, `AdaptiveSubmodular.condMarginal_deferredTestedObs_pos`, `AdaptiveSubmodular.notMem_dom_finalObs_of_mem_deferredRejectedSet`, `AdaptiveSubmodular.condMarginal_finalObs_le_deferredTestedObs`, `AdaptiveSubmodular.deferredTestedObs_deferredStepItem`, `AdaptiveSubmodular.sum_selectedSet_condMarginal_deferredTestedObs`.
- `AdaptiveSubmodular.expectedUtility_hereditaryGreedySampled_sub_eq_mul_tested`, `AdaptiveSubmodular.one_sub_mul_expectedUtility_hereditaryGreedySampled_sub_eq_mul_rejected`.
- `AdaptiveSubmodular.mul_unfiltered_rejected_le_one_sub_mul_gain`, `AdaptiveSubmodular.mul_unfiltered_rejected_le_gain`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Golovin & Krause 2010](https://arxiv.org/abs/1003.3967), *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*; [Tang 2020](https://doi.org/10.1016/j.tcs.2020.11.007), *Beyond pointwise submodularity: Non-monotone adaptive submodular maximization in linear time*; [Lee, Sviridenko & Vondrák 2010](https://doi.org/10.1287/moor.1100.0463), *Submodular Maximization over Multiple Matroids via Generalized Exchange Properties*


### Deferred-Coin Charging, Rejected-Item Bounds, and Dominance for Hereditary Greedy

`PaperLib.Optimization.AdaptiveSubmodular.Greedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AdaptiveSubmodular/Greedy.lean) · 17 public theorems · 12 definitions · 1,435 lines

This module develops the deferred-coin execution trace for `hereditaryGreedyDet` and `hereditaryGreedySampled`, together with the sharp `(1 - σ)` rejected-item terminal marginal bound, unconsidered-item prefix dominance, step-score antitonicity, and the master concatenation inequality:

- **Deferred-coin execution and gain telescoping**: `deferredSelectedList`, `deferredRejectedSet`, `deferredPrefixFinset`, `deferredStepItem`, `deferredStepObs`, pathwise equivalence with `hereditaryGreedyDet`, and exact gain telescoping (`expectedUtility_hereditaryGreedySampled_sub_emptyExpected`).
- **Sharp `(1 - σ)` rejected-item bound**: `mul_rejected_le_one_sub_mul_gain` and `mul_rejected_le_gain`.
- **Unconsidered-item dominance, step antitonicity, and master concatenation bound**: `insert_notMem_of_notMem_selected_union_rejected`, `div_le_step_div_of_notMem_selected_union_rejected`, `antitone_step_score`, and `expectedUtility_concat_hereditaryGreedySampled_sub_le`.

**Main declarations**

- `AdaptiveSubmodular.deferredSelectedList`, `AdaptiveSubmodular.deferredRejectedSet`, `AdaptiveSubmodular.deferredPrefixFinset`, `AdaptiveSubmodular.deferredStepItem`, `AdaptiveSubmodular.deferredStepObs`.
- `AdaptiveSubmodular.expectedUtility_hereditaryGreedyDet_sub_emptyExpected`, `AdaptiveSubmodular.expectedUtility_hereditaryGreedySampled_sub_emptyExpected`, `AdaptiveSubmodular.emptyExpected_le_expectedUtility_hereditaryGreedySampled`.
- `AdaptiveSubmodular.mul_rejected_le_one_sub_mul_gain`, `AdaptiveSubmodular.mul_rejected_le_gain`.
- `AdaptiveSubmodular.insert_notMem_of_notMem_selected_union_rejected`, `AdaptiveSubmodular.div_le_step_div_of_notMem_selected_union_rejected`, `AdaptiveSubmodular.antitone_step_score`, `AdaptiveSubmodular.expectedUtility_concat_hereditaryGreedySampled_sub_le`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Golovin & Krause 2010](https://arxiv.org/abs/1003.3967), *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*; [Tang 2020](https://doi.org/10.1016/j.tcs.2020.11.007), *Beyond pointwise submodularity: Non-monotone adaptive submodular maximization in linear time*


### Canonical IIA Argmax and Weighted Hereditary Adaptive Greedy Policies

`PaperLib.Optimization.AdaptiveSubmodular.GreedyCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AdaptiveSubmodular/GreedyCore.lean) · 19 public theorems · 7 definitions · 368 lines

This module develops canonical Independence-of-Irrelevant-Alternatives (IIA) score maximization and weighted hereditary adaptive greedy decision-tree policies over finite ground sets:

- **Canonical IIA tie-breaking (`argmaxScore`)**: score maximization on nonempty finite subsets `F : Finset E` breaking ties via `WellOrderingRel` on `E` alone, guaranteeing subset IIA consistency `argmaxScore_eq_of_subset` without `[DecidableEq E]`.
- **Weighted hereditary adaptive greedy (`hereditaryGreedyDet`, `hereditaryGreedySampled`)**: density-greedy adaptive decision trees maximizing `condMarginal f p x ψ / w x` over feasible positive-marginal candidates `greedyCandidates`, together with subset, hereditary feasibility, and `policyRange` bounds.

**Main declarations**

- `AdaptiveSubmodular.argmaxScore`, `AdaptiveSubmodular.argmaxScore_mem`, `AdaptiveSubmodular.score_le_argmaxScore`, `AdaptiveSubmodular.argmaxScore_eq_of_subset`, `AdaptiveSubmodular.argmaxScore_congr`.
- `AdaptiveSubmodular.greedyCandidates`, `AdaptiveSubmodular.hereditaryGreedyTree`, `AdaptiveSubmodular.hereditaryGreedyDet`, `AdaptiveSubmodular.hereditaryGreedySampled`, `AdaptiveSubmodular.selectedSet_hereditaryGreedyDet_subset`, `AdaptiveSubmodular.selectedSet_hereditaryGreedyDet_mem`, `AdaptiveSubmodular.isFeasiblePolicy_hereditaryGreedySampled`, `AdaptiveSubmodular.policyRange_hereditaryGreedyDet_subset`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Golovin & Krause 2010](https://arxiv.org/abs/1003.3967), *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*


### Hereditary Independence Families, $k$-Boundedness, and Prefix Charging

`PaperLib.Optimization.AdaptiveSubmodular.IndepFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AdaptiveSubmodular/IndepFamily.lean) · 30 public theorems · 5 definitions · 551 lines

This module develops the combinatorial theory of hereditary independence families on finite subsets of an arbitrary ground type `E`, inclusion-maximal bases inside finite restrictions, $k$-bounded independence families ($k$-systems), canonical instantiations from cardinality constraints, matroids, and matroid intersections, sharpness on `Fin 3`, and Jenkyns' deterministic prefix-chain charging inequality:

1. **Hereditary families and bases (`IsHereditaryFamily`, `IsBaseOf`)**: empty-set membership and downward closure, single-element non-extendability characterization (`IsBaseOf.insert_notMem`, `IsHereditaryFamily.isBaseOf_of_forall_insert_notMem`, `IsHereditaryFamily.isBaseOf_iff_forall_insert_notMem`), and base extension `IsHereditaryFamily.exists_isBaseOf_superset`.
2. **$k$-Bounded independence families (`IsKIndepFamily`)**: base-cardinality ratio bound `B₁.card ≤ k * B₂.card`, parameter monotonicity `IsKIndepFamily.mono`, and real-ratio characterization `isKIndepFamily_iff_div_le`.
3. **Canonical families and sharpness**: uniform cardinality caps (`isKIndepFamily_cardLe`), matroids (`isKIndepFamily_matroid`), $k$-matroid intersections (`isKIndepFamily_iInter_matroid`), and the star-complement witness `starTwoFamilyFinThree` on `Fin 3` separating $k = 2$ from $k = 1$.
4. **Jenkyns' prefix-chain charging (`IsKIndepFamily.sum_le_mul_sum_of_prefix_chain`)**: charging weights of an independent set `Q` blocked by `V (Fin.last m)` against an antitone nonnegative threshold profile `α : Fin m → ℝ` along a prefix chain `V : Fin (m + 1) → Finset E` with `(V t).card ≤ t.val`.

**Main declarations**

- `AdaptiveSubmodular.IsHereditaryFamily`, `AdaptiveSubmodular.IsBaseOf`, `AdaptiveSubmodular.IsBaseOf.insert_notMem`, `AdaptiveSubmodular.IsHereditaryFamily.isBaseOf_of_forall_insert_notMem`, `AdaptiveSubmodular.IsHereditaryFamily.isBaseOf_iff_forall_insert_notMem`, `AdaptiveSubmodular.IsHereditaryFamily.exists_isBaseOf_superset`, `AdaptiveSubmodular.IsHereditaryFamily.exists_isBaseOf`.
- `AdaptiveSubmodular.IsKIndepFamily`, `AdaptiveSubmodular.IsKIndepFamily.mono`, `AdaptiveSubmodular.isKIndepFamily_iff_div_le`.
- `AdaptiveSubmodular.isKIndepFamily_cardLe`, `AdaptiveSubmodular.isKIndepFamily_matroid`, `AdaptiveSubmodular.isKIndepFamily_iInter_matroid`.
- `AdaptiveSubmodular.starTwoFamilyFinThree`, `AdaptiveSubmodular.isKIndepFamily_two_starTwoFamilyFinThree`, `AdaptiveSubmodular.not_isKIndepFamily_one_starTwoFamilyFinThree`.
- `AdaptiveSubmodular.IsKIndepFamily.sum_le_mul_sum_of_prefix_chain`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*; [Lee, Sviridenko & Vondrák 2010](https://doi.org/10.1287/moor.1100.0463), *Submodular Maximization over Multiple Matroids via Generalized Exchange Properties*; [Golovin & Krause 2010](https://arxiv.org/abs/1003.3967), *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*


### The Calinescu–Chekuri–Pál–Vondrák Partition Theorem and Partition Matroids

`PaperLib.Optimization.AdaptiveSubmodular.Partition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AdaptiveSubmodular/Partition.lean) · 8 public theorems · 0 definitions · 376 lines

This module establishes the Calinescu–Chekuri–Pál–Vondrák (2007) Partition Theorem for $k$-bounded independence families (`AdaptiveSubmodular.IsKIndepFamily`), its cardinality bound and insertion-chain, empty-chain, and list-prefix specializations, and the canonical `1`-boundedness of partition matroids (`Matroid.partitionMatroid` and finite `Finset` partitions) under standard Lean axioms:

1. **Partition Theorem (`exists_partition_of_isKIndepFamily`)**: along any independent chain `∅ = S 0 ⊆ S 1 ⊆ ⋯ ⊆ S b ∈ ℐ` growing by at most one element at each step, any independent set `Sstar ∈ ℐ` against which `S b` is locally maximal admits a partition `(M t)_{t : Fin b}` into at most `b` blocks of cardinality at most `k` such that `insert x (S t.val) ∈ ℐ` for every `t : Fin b` and `x ∈ M t`. The proof applies Hall's Marriage Theorem (`Finset.all_card_le_biUnion_card_iff_existsInjective'`) to `T x ×ˢ Finset.univ` and invokes the $k$-boundedness ratio bound at the earliest incompatible prefix `S j`.
2. **Specializations (`card_le_mul_of_isKIndepFamily`, `exists_partition_of_isKIndepFamily_insert`, `eq_empty_of_isHereditaryFamily_forall_insert_notMem`, `exists_partition_of_isKIndepFamily_zero`, `exists_partition_of_list`)**: the global cardinality bound `Sstar.card ≤ b * k`, single-element insertion chains `S (t + 1) = insert e (S t)`, the `b = 0` empty-chain case (requiring only `IsHereditaryFamily ℐ`), and prefixes `(L.take t.val).toFinset` of an independent list `L`.
3. **Partition matroids (`isKIndepFamily_partitionMatroid`, `isKIndepFamily_finsetPartition`)**: every `Matroid.partitionMatroid E' P d hP` and every finite `Finset`-partition capacity family forms a `1`-bounded independence family.

**Main declarations**

- `AdaptiveSubmodular.exists_partition_of_isKIndepFamily`: the Calinescu–Chekuri–Pál–Vondrák Partition Theorem for `IsKIndepFamily k ℐ`.
- `AdaptiveSubmodular.card_le_mul_of_isKIndepFamily`: cardinality corollary `Sstar.card ≤ b * k`.
- `AdaptiveSubmodular.exists_partition_of_isKIndepFamily_insert`: single-element insertion-chain specialization.
- `AdaptiveSubmodular.eq_empty_of_isHereditaryFamily_forall_insert_notMem`, `AdaptiveSubmodular.exists_partition_of_isKIndepFamily_zero`: empty-chain (`b = 0`) specializations.
- `AdaptiveSubmodular.exists_partition_of_list`: list-prefix specialization along `(L.take t.val).toFinset`.
- `AdaptiveSubmodular.isKIndepFamily_partitionMatroid`: `1`-boundedness of `Matroid.partitionMatroid E' P d hP`.
- `AdaptiveSubmodular.isKIndepFamily_finsetPartition`: `1`-boundedness of finite pairwise-disjoint `Finset` partition capacity families, bridged to `Matroid.partitionMatroid`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*; [Lee, Sviridenko & Vondrák 2010](https://doi.org/10.1287/moor.1100.0463), *Submodular Maximization over Multiple Matroids via Generalized Exchange Properties*


### Adaptive Policies, Concatenation, Bernoulli Subsampling, and Convex Mixtures

`PaperLib.Optimization.AdaptiveSubmodular.Policy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AdaptiveSubmodular/Policy.lean) · 51 public theorems · 25 definitions · 1,067 lines

Flags: 1 formalization caveat

This module formalizes deterministic and randomized adaptive policies over finite ground sets with stochastic item observations, policy concatenation, Bernoulli subset sampling, and convex policy mixtures:

- **Deterministic trees and reduced policies (`DetTree`, `DetPolicy`)**: pathwise selected sets `DetTree.selectedSet`, concatenation `DetTree.concat`, non-redundancy `DetTree.IsReduced`, tree pruning `DetTree.prune`, `Fintype (DetPolicy E O)`, final observation `DetPolicy.finalObs`, and leaf-consistency equivalence `DetPolicy.finalObs_eq_iff_consistentWith`.
- **Randomized policies (`AdaptivePolicy`), mixtures, and Bernoulli sampling**: expected utility `AdaptivePolicy.expectedUtility`, active range `AdaptivePolicy.policyRange`, feasibility `AdaptivePolicy.IsFeasiblePolicy`, optimal policies `AdaptivePolicy.exists_isOptimalPolicy`, product Bernoulli distribution `bernoulliSubsetPMF`, `AdaptivePolicy.bernoulliSample`, and convex mixtures `AdaptivePolicy.mix` and `AdaptivePolicy.mix3`.

**Main declarations**

- `AdaptiveSubmodular.DetTree`, `AdaptiveSubmodular.DetTree.selectedSet`, `AdaptiveSubmodular.DetTree.concat`, `AdaptiveSubmodular.DetTree.IsReduced`, `AdaptiveSubmodular.DetTree.prune`, `AdaptiveSubmodular.DetPolicy`, `AdaptiveSubmodular.DetPolicy.selectedSet`, `AdaptiveSubmodular.DetPolicy.finalObs`, `AdaptiveSubmodular.DetPolicy.concat`, `AdaptiveSubmodular.DetPolicy.finalObs_eq_iff_consistentWith`.
- `AdaptiveSubmodular.AdaptivePolicy`, `AdaptiveSubmodular.AdaptivePolicy.expectedUtility`, `AdaptiveSubmodular.AdaptivePolicy.policyRange`, `AdaptiveSubmodular.AdaptivePolicy.IsFeasiblePolicy`, `AdaptiveSubmodular.AdaptivePolicy.IsOptimalPolicy`, `AdaptiveSubmodular.AdaptivePolicy.exists_isOptimalPolicy`, `AdaptiveSubmodular.bernoulliSubsetPMF`, `AdaptiveSubmodular.AdaptivePolicy.bernoulliSample`, `AdaptiveSubmodular.AdaptivePolicy.mix`, `AdaptiveSubmodular.AdaptivePolicy.mix3`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Golovin & Krause 2010](https://arxiv.org/abs/1003.3967), *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*; [Tang 2020](https://doi.org/10.1016/j.tcs.2020.11.007), *Beyond pointwise submodularity: Non-monotone adaptive submodular maximization in linear time*


### Adaptive Submodular Telescoping and Disjoint-Range Submodular Differences

`PaperLib.Optimization.AdaptiveSubmodular.Telescoping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AdaptiveSubmodular/Telescoping.lean) · 6 public theorems · 1 definitions · 517 lines

This module establishes the conditional telescoping inequalities and three-policy disjoint-range submodular difference inequality for adaptive submodular objectives over finite ground sets:

- **Conditional adaptive submodular telescoping**: unfiltered deterministic policy telescoping `IsAdaptiveSubmodular.sum_consistentWith_det_sub_le`, positive-marginal filtered deterministic telescoping `IsAdaptiveSubmodular.sum_consistentWith_concat_sub_le` (applicable without adaptive monotonicity), randomized policy conditional telescoping in both unconditional division-free form `IsAdaptiveSubmodular.sum_consistentWith_policy_sub_le` and normalized conditional-expectation form `IsAdaptiveSubmodular.condExpected_concat_sub_le`, and the adaptive-monotone `policyRange` bound `IsAdaptiveSubmodular.condExpected_concat_sub_le_policyRange`.
- **Three-policy disjoint-range submodular difference inequality**: `IsAdaptiveSubmodular.expectedUtility_concat_three_sub_le`, bounding the marginal utility of appending `πc` after `πa.concat πb` by that of appending `πc` directly after `πa` whenever `Disjoint (πb.policyRange p) (πc.policyRange p)`.

**Main declarations**

- `AdaptiveSubmodular.IsAdaptiveSubmodular.sum_consistentWith_det_sub_le`, `AdaptiveSubmodular.IsAdaptiveSubmodular.sum_consistentWith_concat_sub_le`, `AdaptiveSubmodular.IsAdaptiveSubmodular.sum_consistentWith_policy_sub_le`, `AdaptiveSubmodular.IsAdaptiveSubmodular.condExpected_concat_sub_le`, `AdaptiveSubmodular.IsAdaptiveSubmodular.condExpected_concat_sub_le_policyRange`.
- `AdaptiveSubmodular.IsAdaptiveSubmodular.expectedUtility_concat_three_sub_le`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Golovin & Krause 2010](https://arxiv.org/abs/1003.3967), *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Policy Truncation and Adaptive-Monotonicity Concatenation Laws

`PaperLib.Optimization.AdaptiveSubmodular.Truncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AdaptiveSubmodular/Truncation.lean) · 32 public theorems · 10 definitions · 720 lines

This module develops level-`t` truncation for deterministic decision trees (`DetTree`), reduced deterministic policies (`DetPolicy`), and randomized adaptive policies (`AdaptivePolicy`), together with concatenation commutativity and adaptive-monotonicity comparison laws (Golovin and Krause 2011, *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*, JAIR 42, 427–486) under standard Lean axioms:

- **Deterministic tree and policy truncation (`DetTree.truncate`, `DetPolicy.truncate`)**: depth-`t` truncation preserving `DetTree.IsReduced`, subset inclusion and horizon monotonicity, cardinality bound `≤ t`, and sub-realization monotonicity of `DetPolicy.finalObs`.
- **Randomized truncation and concatenation symmetry (`AdaptivePolicy.truncate`, `AdaptivePolicy.expectedUtility_concat_comm`)**: pushforward truncation, Dirac compatibility, expected utility expansion, cardinality and hereditary feasibility, and symmetry `(π₁.concat π₂).expectedUtility f p = (π₂.concat π₁).expectedUtility f p`.
- **Adaptive monotonicity laws**: `IsAdaptiveMonotone.expectedUtility_le_concat_left`, `IsAdaptiveMonotone.expectedUtility_le_concat_right`, `IsAdaptiveMonotone.expectedUtility_truncate_mono`, and `IsAdaptiveMonotone.expectedUtility_truncate_le`, plus a `Fin 2` strict-increase benchmark `exists_expectedUtility_truncate_strict_lt`.

**Main declarations**

- `AdaptiveSubmodular.DetTree.truncate`, `AdaptiveSubmodular.DetTree.IsReduced.truncate`, `AdaptiveSubmodular.DetTree.IsReduced.truncate_eq_self`, `AdaptiveSubmodular.DetTree.selectedSet_truncate_subset`, `AdaptiveSubmodular.DetTree.selectedSet_truncate_mono`, `AdaptiveSubmodular.DetTree.card_selectedSet_truncate_le`.
- `AdaptiveSubmodular.DetPolicy.truncate`, `AdaptiveSubmodular.DetPolicy.truncate_def`, `AdaptiveSubmodular.DetPolicy.truncate_eq_self`, `AdaptiveSubmodular.DetPolicy.selectedSet_truncate_subset`, `AdaptiveSubmodular.DetPolicy.selectedSet_truncate_mono`, `AdaptiveSubmodular.DetPolicy.card_selectedSet_truncate_le`, `AdaptiveSubmodular.DetPolicy.le_finalObs_of_le`, `AdaptiveSubmodular.DetPolicy.finalObs_truncate_le`.
- `AdaptiveSubmodular.AdaptivePolicy.truncate`, `AdaptiveSubmodular.AdaptivePolicy.truncate_def`, `AdaptiveSubmodular.AdaptivePolicy.truncate_eq_self`, `AdaptiveSubmodular.AdaptivePolicy.expectedUtility_truncate`, `AdaptiveSubmodular.AdaptivePolicy.isFeasiblePolicy_truncate_cardLe`, `AdaptiveSubmodular.AdaptivePolicy.isFeasiblePolicy_truncate_of_hereditary`, `AdaptiveSubmodular.AdaptivePolicy.expectedUtility_concat_comm`.
- `AdaptiveSubmodular.IsAdaptiveMonotone.expectedUtility_le_concat_left`, `AdaptiveSubmodular.IsAdaptiveMonotone.expectedUtility_le_concat_right`, `AdaptiveSubmodular.IsAdaptiveMonotone.expectedUtility_truncate_mono`, `AdaptiveSubmodular.IsAdaptiveMonotone.expectedUtility_truncate_le`, `AdaptiveSubmodular.exists_expectedUtility_truncate_strict_lt`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Golovin & Krause 2010](https://arxiv.org/abs/1003.3967), *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


