# Random Bipartite

Area `PaperLib.Combinatorics.RandomBipartite` of DeepMind's PaperLib: 13 modules, 297 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 50 | Random $k$-Left-Regular Bipartite Graphs |
| `Expansion` | 13 | Bipartite Expansion of Subcritical Random $k$-Left-Regular Graphs |
| `LocalSearchAllocation` | 40 | Unweighted Local Search Allocation on Random Bipartite Graphs |
| `PeelingChebyshev` | 15 | Stopped Peeling Martingale and Chebyshev Concentration |
| `PeelingMartingale` | 40 | Exact Permutation Peeling Coupling for Random $k$-Uniform Multigraphs |
| `SmallSetSprinkling` | 5 | Small-Set Expansion and Conditional Sprinkling for Random $k$-Left-Regular Bipartite Graphs |
| `SubcriticalOrientability` | 4 | Subcritical Orientability and Quantitative Expansion of Random $k$-Left-Regular Graphs |
| `Threshold` | 32 | Cuckoo Hashing and Random Hypergraph Orientation Thresholds |
| `TwoCoreCounting` | 6 | First-Moment Counting Bounds for 2-Core Minimal Hall Violators |
| `TwoCorePeeling` | 7 | Subcritical 2-Core Peeling Concentration for Random Bipartite Graphs |
| `TwoCoreRate` | 29 | Rate Function and Peeling Analysis for Random Bipartite Graph 2-Cores |
| `TwoCoreStructure` | 48 | Structural Theory of the Bipartite 2-Core and Simple-to-Tuple Transfer |
| `TwoCoreSwitching` | 8 | Degree-Bounded Switching and Simple 2-Core Configuration Lower Bounds |

### Random $k$-Left-Regular Bipartite Graphs

`PaperLib.Combinatorics.RandomBipartite.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/Basic.lean) · 50 public theorems · 12 definitions · 806 lines

Foundational combinatorial and probabilistic theory of $k$-left-regular bipartite simple graphs on $m$ left vertices (`Fin m`) and $n$ right vertices (`Fin n`), developed under standard Lean axioms.

**Main declarations**

- **Fixed-size right neighborhoods and configurations**: `SimpleGraph.KSubset`, `SimpleGraph.KSubset.ext`, `SimpleGraph.KSubset.card_coe`, `SimpleGraph.KSubset.le`, `SimpleGraph.instFintypeKSubset`, `SimpleGraph.instDecidableEqKSubset`, `SimpleGraph.instMeasurableSpaceKSubset`, `SimpleGraph.instMeasurableSingletonClassKSubset`, `SimpleGraph.kSubsetIio`, `Fintype.card_kSubset`, `SimpleGraph.nonempty_kSubset_iff`, `SimpleGraph.nontrivial_kSubset_iff`, `SimpleGraph.KLeftRegularConfig`, `Fintype.card_kLeftRegularConfig`, `SimpleGraph.nonempty_kLeftRegularConfig_of_le`, `SimpleGraph.nonempty_kLeftRegularConfig_iff`, `SimpleGraph.nontrivial_kLeftRegularConfig_iff`.
- **Bipartite graph realization (`SimpleGraph.KLeftRegularConfig.toGraph`)**: `SimpleGraph.KLeftRegularConfig.toGraph`, `SimpleGraph.KLeftRegularConfig.toGraph_adj_inl_inr`, `SimpleGraph.KLeftRegularConfig.toGraph_adj_inr_inl`, `SimpleGraph.KLeftRegularConfig.toGraph_not_adj_inl_inl`, `SimpleGraph.KLeftRegularConfig.toGraph_not_adj_inr_inr`, `SimpleGraph.KLeftRegularConfig.instDecidableRelToGraphAdj`, `SimpleGraph.KLeftRegularConfig.toGraph_isBipartiteWith`, `SimpleGraph.KLeftRegularConfig.toGraph_neighborFinset_inl`, `SimpleGraph.KLeftRegularConfig.toGraph_neighborFinset_inr`, `SimpleGraph.KLeftRegularConfig.toGraph_degree_inl`, `SimpleGraph.KLeftRegularConfig.toGraph_degree_inr`, `SimpleGraph.KLeftRegularConfig.sum_degree_inr_eq_mul`, `SimpleGraph.KLeftRegularConfig.toGraph_edgeFinset_card`, `SimpleGraph.KLeftRegularConfig.injective_toGraph`, `SimpleGraph.KLeftRegularConfig.toGraph_inj`.
- **Left-perfect matchings and Hall's condition**: `SimpleGraph.HasLeftPerfectMatching`, `SimpleGraph.hasLeftPerfectMatching_def`, `SimpleGraph.hasLeftPerfectMatching_iff`, `SimpleGraph.hasLeftPerfectMatching_mono`, `SimpleGraph.hasLeftPerfectMatching_iff_exists_injective`, `SimpleGraph.HasLeftPerfectMatching.card_le`, `SimpleGraph.hasLeftPerfectMatching_iff_hall`, `SimpleGraph.hasLeftPerfectMatching_iff_hall_finset`, `SimpleGraph.KLeftRegularConfig.toGraph_hasLeftPerfectMatching_iff_exists_injective`, `SimpleGraph.KLeftRegularConfig.toGraph_hasLeftPerfectMatching_iff_hall`, `SimpleGraph.KLeftRegularConfig.toGraph_not_hasLeftPerfectMatching_of_lt`.
- **Uniform random $k$-left-regular ensemble (`ProbabilityTheory`)**: `ProbabilityTheory.kSubsetUniformPMF`, `ProbabilityTheory.kSubsetUniformPMF_apply`, `ProbabilityTheory.kSubsetUniformPMF_toMeasure_singleton`, `ProbabilityTheory.kLeftRegularMeasure`, `ProbabilityTheory.instIsProbabilityMeasureKLeftRegularMeasure`, `ProbabilityTheory.map_eval_kLeftRegularMeasure`, `ProbabilityTheory.iIndepFun_eval_kLeftRegularMeasure`, `ProbabilityTheory.kLeftRegularMeasure_singleton`, `ProbabilityTheory.kLeftRegularMeasure_apply`, `ProbabilityTheory.kLeftRegularMeasure_real_apply`, `ProbabilityTheory.kLeftRegularMeasure_real_apply_ncard`, `ProbabilityTheory.kLeftRegularGraphMeasure`, `ProbabilityTheory.instIsProbabilityMeasureKLeftRegularGraphMeasure`, `ProbabilityTheory.kLeftRegularGraphMeasure_apply`, `ProbabilityTheory.kLeftRegularGraphMeasure_real_apply`, `ProbabilityTheory.kLeftRegularGraphMeasure_real_apply_ncard`, `ProbabilityTheory.kLeftRegularGraphMeasure_real_hasLeftPerfectMatching_eq_zero_of_lt`.
- **Concrete nontriviality and matching witnesses**: `SimpleGraph.nontrivial_kLeftRegularConfig_two_three_two`, `SimpleGraph.witnessLeftMatchingConfig`, `SimpleGraph.hasLeftPerfectMatching_witnessLeftMatchingConfig`, `SimpleGraph.witnessNoLeftMatchingConfig`, `SimpleGraph.not_hasLeftPerfectMatching_witnessNoLeftMatchingConfig`, `SimpleGraph.nontrivial_kLeftRegularConfig_three_three_two`, `SimpleGraph.witnessUniformNoLeftMatchingConfig`, `SimpleGraph.not_hasLeftPerfectMatching_witnessUniformNoLeftMatchingConfig`.

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Frieze & Melsted 2012](https://doi.org/10.1002/rsa.20427), *Maximum matchings in random bipartite graphs and the space utilization of Cuckoo Hash tables*; [Fountoulakis & Panagiotou 2012](https://doi.org/10.1002/rsa.20426), *Sharp load thresholds for cuckoo hashing*


### Bipartite Expansion of Subcritical Random $k$-Left-Regular Graphs

`PaperLib.Combinatorics.RandomBipartite.Expansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/Expansion.lean) · 13 public theorems · 3 definitions · 1,382 lines

Develops the deterministic theory of vertex expansion in bipartite simple graphs `G : SimpleGraph (U ⊕ V)` and proves asymptotic almost-sure vertex expansion for random $k$-left-regular bipartite graphs (`k ≥ 3`).

**Main declarations**

- **General bipartite expansion (`SimpleGraph`)**: `SimpleGraph.HasBipartiteExpansion`, `SimpleGraph.hasBipartiteExpansion_def`, `SimpleGraph.hasBipartiteExpansion_iff`, `SimpleGraph.hasBipartiteExpansion_iff_finset`, `SimpleGraph.HasBipartiteExpansion.mono`, `SimpleGraph.HasBipartiteExpansion.hasLeftPerfectMatching`, `SimpleGraph.KLeftRegularConfig.toGraph_hasBipartiteExpansion_iff`.
- **Concrete unmarked witnesses**: `SimpleGraph.hasBipartiteExpansion_witnessLeftMatchingConfig`, `SimpleGraph.not_hasBipartiteExpansion_witnessUniformNoLeftMatchingConfig`, `SimpleGraph.nontrivial_kLeftRegularConfig_three_six_three`, `SimpleGraph.witnessThreeExpandingConfig`, `SimpleGraph.witnessThreeExpandingConfig_apply`, `SimpleGraph.hasBipartiteExpansion_witnessThreeExpandingConfig`.
- **Small-set expansion under standard Lean axioms**: `SimpleGraph.KLeftRegularConfig.tendsto_small_set_expansion_prob`.
- **Subcritical `(1 + η)`-expansion corollary**: `SimpleGraph.KLeftRegularConfig.exists_expansion_prob_tendsto`.

**Sources**: [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Frieze & Melsted 2012](https://doi.org/10.1002/rsa.20427), *Maximum matchings in random bipartite graphs and the space utilization of Cuckoo Hash tables*; [Fountoulakis & Panagiotou 2012](https://doi.org/10.1002/rsa.20426), *Sharp load thresholds for cuckoo hashing*


### Unweighted Local Search Allocation on Random Bipartite Graphs

`PaperLib.Combinatorics.RandomBipartite.LocalSearchAllocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/LocalSearchAllocation.lean) · 40 public theorems · 18 definitions · 1,456 lines

Formalizes the deterministic unweighted Local Search Allocation ($\mathrm{LSA}$) matching algorithm of Khosla (2013) and Khosla and Anand (2019) on finite bipartite graphs `G : SimpleGraph (U ⊕ V)`, establishes its deterministic invariants, termination, worst-case and alternating-path move bounds, and sharpness witnesses, and proves the subcritical linear-move theorem (`k ≥ 3`, `α < c*_k`) together with its asymptotic corollaries under standard Lean axioms.

**Main declarations**

- **Algorithm state and transition semantics (`SimpleGraph`)**: `SimpleGraph.leftNeighbors`, `SimpleGraph.mem_leftNeighbors`, `SimpleGraph.KLeftRegularConfig.leftNeighbors_toGraph`, `SimpleGraph.KLeftRegularConfig.leftNeighbors_toGraph_nonempty`, `SimpleGraph.LSAState`, `SimpleGraph.LSAState.init`, `SimpleGraph.minNeighbor`, `SimpleGraph.minNeighbor_mem`, `SimpleGraph.minNeighbor_le`, `SimpleGraph.lsaStep`, `SimpleGraph.lsaDefaultFuel`, `SimpleGraph.lsaRun`, `SimpleGraph.lsaMoves`, `SimpleGraph.lsaDiscarded`, `SimpleGraph.lsaMatching`, `SimpleGraph.mem_lsaMatching_verts_inl`, `SimpleGraph.mem_lsaMatching_verts_inr`, `SimpleGraph.lsaMatching_adj_inl_inr`, `SimpleGraph.lsaMatching_adj_inr_inl`.
- **Deterministic invariants, termination, and sharpness under standard Lean axioms**: `SimpleGraph.lsaRun_pending_eq_nil`, `SimpleGraph.lsaMoves_le_mul_succ`, `SimpleGraph.lsaMatching_isMatching`, `SimpleGraph.lsaMatching_isLeftPerfect_of_discarded_eq_zero`, `SimpleGraph.lsaHasLeftPerfectMatching`, `SimpleGraph.lsaDiscarded_eq_zero_of_exists_injective`, `SimpleGraph.lsaDiscarded_eq_zero_of_hasLeftPerfectMatching`, `SimpleGraph.lsa_exact_linear_of_pairwiseDisjoint`, `SimpleGraph.lsa_not_leftPerfect_of_card_lt`, `SimpleGraph.lsaMoves_ge_succ_of_card_lt`, `SimpleGraph.KLeftRegularConfig.lsa_supercritical_four_three_three`, `SimpleGraph.exists_lsa_bound_tight_zero`, `SimpleGraph.LSATraceStep`, `SimpleGraph.exists_lsa_cap_sharpness_fin_four`.
- **Subcritical random $k$-left-regular theorem and corollaries**: `SimpleGraph.KLeftRegularConfig.exists_lsa_linear_bound`, `SimpleGraph.KLeftRegularConfig.tendsto_lsa_linear_prob`, `SimpleGraph.KLeftRegularConfig.exists_lsa_expected_linear`, `SimpleGraph.KLeftRegularConfig.exists_lsa_whp_and_expected_linear`.

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Dietzfelbinger, Goerdt, Mitzenmacher et al. 2010](https://doi.org/10.1007/978-3-642-14165-2_19), *Tight Thresholds for Cuckoo Hashing via XORSAT*; [Fountoulakis & Panagiotou 2012](https://doi.org/10.1002/rsa.20426), *Sharp load thresholds for cuckoo hashing*


### Stopped Peeling Martingale and Chebyshev Concentration

`PaperLib.Combinatorics.RandomBipartite.PeelingChebyshev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/PeelingChebyshev.lean) · 15 public theorems · 4 definitions · 1,292 lines

Flags: 1 formalization caveat

This module establishes the deterministic normalization product, exact negative-hypergeometric first and second moments on finite permutations, martingale increment orthogonality, and a finite-sample Chebyshev concentration inequality for the stopped peeling pointer process from `PaperLib.Combinatorics.RandomBipartite.PeelingMartingale`, using standard Lean axioms.

**Main Definitions and Results**

- `SimpleGraph.peelNorm`, `SimpleGraph.peelNorm_pos`, `SimpleGraph.peelNorm_le_one`, `SimpleGraph.peelNorm_anti`, `SimpleGraph.peelNorm_ge_div`, `SimpleGraph.abs_peelNorm_sub_rpow_le`: deterministic peeling normalization product and its asymptotic comparison with `((N - k * j) / N) ^ ((k - 1) / k)`.
- `SimpleGraph.card_filter_scanPos_eq`, `SimpleGraph.negHypergeom_sum_succ`, `SimpleGraph.negHypergeom_var_le`: exact fiber counts, mean, and variance bound for the negative-hypergeometric suffix length `M - scanPos π W r` on `Equiv.Perm (Fin M)`.
- `SimpleGraph.peelStoppedMartingale`, `SimpleGraph.peel_martingale_chebyshev_le`: stopped peeling martingale and Chebyshev deviation bound over uniform permutations.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Molloy 2005](https://doi.org/10.1002/rsa.20061), *Cores in random hypergraphs and Boolean formulas*; [Azuma 1967](https://doi.org/10.2748/tmj/1178243286), *Weighted sums of certain dependent random variables*


### Exact Permutation Peeling Coupling for Random $k$-Uniform Multigraphs

`PaperLib.Combinatorics.RandomBipartite.PeelingMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/PeelingMartingale.lean) · 40 public theorems · 24 definitions · 1,417 lines

Flags: 1 formalization caveat

This module develops the finite-permutation peeling coupling for uniform `k`-uniform multigraphs `g : Fin m → Fin k → Fin n` (`k ≥ 3`, `N = k * m` half-edges), using purely finite averages over `Equiv.Perm (Fin (k * m))` and `Fin (k * m) → Fin n` under standard Lean axioms.

**Main Definitions and Results**

- `SimpleGraph.aliveDeg`, `SimpleGraph.lightHalfEdges`, `SimpleGraph.suffixSet`, `SimpleGraph.scanPos`, `SimpleGraph.scanTake`: suffix scanning primitives on permutations.
- `SimpleGraph.peelAlive`, `SimpleGraph.peelPtr`, `SimpleGraph.peelBlock`, `SimpleGraph.peelStopTime`: deterministic peeling run on `(x, π)`.
- `SimpleGraph.heavyDeg_iff_suffixDeg`, `SimpleGraph.heavyDeg_eq_suffixDeg`, `SimpleGraph.suffixHeavyHalfEdges_peelPtr_le`, `SimpleGraph.suffixHeavyHalfEdges_peelPtr_stop`: exact equality of heavy-vertex degrees between the alive half-edge set and the permutation suffix.
- `SimpleGraph.peel_core_prob_eq_tuple_core_prob`: exact law equivalence between the peeled 2-core sizes and the multigraph 2-core sizes `(tupleTwoCoreLeft g).card`, `(tupleTwoCoreRight g).card` from `TwoCoreStructure`.

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Molloy 2005](https://doi.org/10.1002/rsa.20061), *Cores in random hypergraphs and Boolean formulas*; [Dietzfelbinger, Goerdt, Mitzenmacher et al. 2010](https://doi.org/10.1007/978-3-642-14165-2_19), *Tight Thresholds for Cuckoo Hashing via XORSAT*


### Small-Set Expansion and Conditional Sprinkling for Random $k$-Left-Regular Bipartite Graphs

`PaperLib.Combinatorics.RandomBipartite.SmallSetSprinkling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/SmallSetSprinkling.lean) · 5 public theorems · 1 definitions · 785 lines

Quantitative small-set vertex expansion and conditional sprinkling bounds for uniform random $k$-left-regular bipartite configurations `ω : SimpleGraph.KLeftRegularConfig m n k`, developed entirely under standard Lean axioms.

**Main declarations**

- `SimpleGraph.KLeftRegularConfig.small_set_expansion_fail_prob_le`: `5 / n` upper bound on the failure probability of `5 / 4`-expansion for left subsets of size at most `n / 8000`.
- `SimpleGraph.KLeftRegularConfig.small_hall_violator_subset_small_expansion_fail`: inclusion of non-matching configurations with a Hall violator of size at most `n / 8000` into the small-set `5 / 4`-expansion failure event.
- `SimpleGraph.KLeftRegularConfig.noLPM_prob_le_of_le`: monotonicity of the non-matching probability in the number of left vertices.
- `SimpleGraph.KLeftRegularConfig.sprinkling_expansion_fail_prob_le`: conditional sprinkling upper bound on `(1 + η)`-expansion failure at `m` left vertices in terms of `5 / n` and the non-matching probability at `m' = m + d` left vertices.
- `SimpleGraph.KLeftRegularConfig.exists_expansion_fail_prob_le_of_lpm_bound`: asymptotic `O(1 / n)` upgrade from a non-matching probability bound at density `α'` to a `(1 + η)`-expansion failure probability bound at any lower density `α < α'`.

**Sources**: [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Fountoulakis & Panagiotou 2012](https://doi.org/10.1002/rsa.20426), *Sharp load thresholds for cuckoo hashing*; [Frieze & Melsted 2012](https://doi.org/10.1002/rsa.20427), *Maximum matchings in random bipartite graphs and the space utilization of Cuckoo Hash tables*


### Subcritical Orientability and Quantitative Expansion of Random $k$-Left-Regular Graphs

`PaperLib.Combinatorics.RandomBipartite.SubcriticalOrientability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/SubcriticalOrientability.lean) · 4 public theorems · 0 definitions · 310 lines

Combines small-set expansion (`SmallSetSprinkling`), 2-core structural reduction and exact conditional uniformity (`TwoCoreStructure`), first-moment exponential Hall-violator bounds (`TwoCoreCounting`), and peeling trajectory concentration (`TwoCorePeeling`) to prove, under standard Lean axioms:

1. `SimpleGraph.KLeftRegularConfig.exists_subcritical_noLPM_prob_le`: for `k ≥ 3` and `0 ≤ α < c^*_k`, there exists `α₁ ∈ (α, c^*_k)` such that the probability that a random $k$-left-regular bipartite graph on `⌊α₁ n⌋` left vertices and `n` right vertices fails to admit a left-perfect matching is `O(1 / n)`.
2. `SimpleGraph.KLeftRegularConfig.exists_subcritical_expansion_fail_prob_le`: for `k ≥ 3`, `0 ≤ α < c^*_k`, and `m(n) ≤ α n` eventually, there exist `η > 0` and `A > 0` such that the probability of failing `(1 + η)`-bipartite expansion is eventually at most `A / n`.
3. `SimpleGraph.integral_le_of_good_event`: elementary finite-space expectation splitting bound `∫ f ∂μ ≤ c₁ + c₂ * μ.real Eᶜ`.

**Public declarations** (extracted from source; the module docstring lists none)

`KLeftRegularConfig.exists_subcritical_noLPM_prob_le`, `KLeftRegularConfig.exists_subcritical_expansion_fail_prob_le`, `integral_le_of_good_event`, `KLeftRegularConfig.exists_linear_bound_of_subcritical_expansion`

**Sources**: [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Dietzfelbinger, Goerdt, Mitzenmacher et al. 2010](https://doi.org/10.1007/978-3-642-14165-2_19), *Tight Thresholds for Cuckoo Hashing via XORSAT*; [Fountoulakis & Panagiotou 2012](https://doi.org/10.1002/rsa.20426), *Sharp load thresholds for cuckoo hashing*; [Frieze & Melsted 2012](https://doi.org/10.1002/rsa.20427), *Maximum matchings in random bipartite graphs and the space utilization of Cuckoo Hash tables*


### Cuckoo Hashing and Random Hypergraph Orientation Thresholds

`PaperLib.Combinatorics.RandomBipartite.Threshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/Threshold.lean) · 32 public theorems · 4 definitions · 653 lines

Flags: 2 formalization caveats

Defines and analyzes the critical density threshold `c*_k` for `k`-ary cuckoo hashing and random `k`-uniform hypergraph / random bipartite graph orientability (`k ≥ 3`), governed by the unique positive root `ξ*_k ∈ (k - 1, k)` of

**Main declarations**

- `SimpleGraph.cuckooThresholdAux`, `cuckooThresholdAux_def`, `cuckooThresholdAux_zero`, `cuckooThresholdAux_eq_exp_mul`, `continuous_cuckooThresholdAux`, `differentiable_cuckooThresholdAux`, `hasDerivAt_cuckooThresholdAux`: auxiliary root function `f_k`, algebraic factorizations, regularity, and derivative formula.
- `SimpleGraph.cuckooThresholdAux_neg_self`, `existsUnique_cuckooRoot`, `cuckooThresholdAux_pos_of_le_sub_one`: unimodality analysis and unique positive root existence for `k ≥ 3`.
- `SimpleGraph.cuckooRoot`, `cuckooRoot_eq_of_three_le`, `cuckooRoot_eq_zero_of_lt_three`, `cuckooRoot_pos`, `cuckooRoot_gt_sub_one`, `cuckooRoot_lt`, `cuckooThresholdAux_cuckooRoot`, `cuckooRoot_unique`, `cuckooThresholdAux_pos_of_lt_cuckooRoot`, `cuckooThresholdAux_neg_of_cuckooRoot_lt`, `cuckooThresholdAux_pos_iff`, `cuckooThresholdAux_neg_iff`, `cuckooThresholdAux_nonneg_iff`: critical root `ξ*_k` and complete sign characterization of `f_k` on `(0, ∞)`.
- `SimpleGraph.cuckooThreshold`, `cuckooThreshold_eq_of_three_le`, `cuckooThreshold_eq_zero_of_lt_three`, `cuckooThreshold_pos`, `cuckooThreshold_alt_eq`, `cuckooThreshold_eq_alg`, `cuckooThreshold_lt_one`: critical threshold `c*_k`, equivalent ratios, and `0 < c*_k < 1`.
- `SimpleGraph.twenty_one_tenths_lt_cuckooRoot_three`, `cuckooRoot_three_lt_twenty_two_tenths`, `cuckooThreshold_three_eq`, `nine_tenths_lt_cuckooThreshold_three`, `cuckooThreshold_three_lt`: explicit numerical bounds `21 / 10 < ξ*_3 < 22 / 10` and `9 / 10 < c*_3 < 93 / 100` for `k = 3`.

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Dietzfelbinger, Goerdt, Mitzenmacher et al. 2010](https://doi.org/10.1007/978-3-642-14165-2_19), *Tight Thresholds for Cuckoo Hashing via XORSAT*; [Fountoulakis & Panagiotou 2012](https://doi.org/10.1002/rsa.20426), *Sharp load thresholds for cuckoo hashing*; [Frieze & Melsted 2012](https://doi.org/10.1002/rsa.20427), *Maximum matchings in random bipartite graphs and the space utilization of Cuckoo Hash tables*


### First-Moment Counting Bounds for 2-Core Minimal Hall Violators

`PaperLib.Combinatorics.RandomBipartite.TwoCoreCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/TwoCoreCounting.lean) · 6 public theorems · 0 definitions · 940 lines

Establishes the conditional exponential upper bound on the fraction of simple $k$-left-regular bipartite 2-core configurations on `Fin e ⊕ Fin v` ($k \ge 3$) that contain a large minimal Hall violator, proved entirely by elementary combinatorics and the rate-function and switching bounds from `TwoCoreRate` and `TwoCoreSwitching` under standard Lean axioms.

**Main declarations**

- `SimpleGraph.nat_choose_le_exp_binEntropy`, `SimpleGraph.exp_binEntropy_div_le_nat_choose`: elementary upper and lower bounds on binomial coefficients in terms of `Real.binEntropy`.
- `SimpleGraph.card_fun_ge_two_sum_le`, `SimpleGraph.card_fun_ge_two_le`: elementary exponential generating-function upper bounds on maps with minimum fiber size `2` on a designated target part.
- `SimpleGraph.card_twoCore_large_violator_le`: first-moment numerator upper bound on full 2-core configurations admitting a large minimal Hall violator.
- `SimpleGraph.exists_twoCore_large_violator_ratio_le`: main conditional exponential upper bound on the ratio of full 2-core configurations containing a large minimal Hall violator.

**Sources**: [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Fountoulakis & Panagiotou 2012](https://doi.org/10.1002/rsa.20426), *Sharp load thresholds for cuckoo hashing*; [Frieze & Melsted 2012](https://doi.org/10.1002/rsa.20427), *Maximum matchings in random bipartite graphs and the space utilization of Cuckoo Hash tables*; [Molloy 2005](https://doi.org/10.1002/rsa.20061), *Cores in random hypergraphs and Boolean formulas*


### Subcritical 2-Core Peeling Concentration for Random Bipartite Graphs

`PaperLib.Combinatorics.RandomBipartite.TwoCorePeeling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/TwoCorePeeling.lean) · 7 public theorems · 5 definitions · 1,418 lines

Establishes polynomial concentration (`O(1 / n)`) for the typical size and aspect ratio of the 2-core of a uniform `k`-left-regular bipartite graph (`k ≥ 3`) at a subcritical density `α < α₁ < c*_k`, using purely finite Chebyshev bounds and standard Lean axioms.

**Main declarations**

- `SimpleGraph.binsZero`, `SimpleGraph.binsZero_def`, `SimpleGraph.binsOne`, `SimpleGraph.binsOne_def`, `SimpleGraph.binsZero_var_le`, `SimpleGraph.binsOne_var_le`: exact first- and second-moment variance bounds for empty and singleton bins under uniform balls-in-bins allocations `Fin M → Fin n`.
- `SimpleGraph.abs_one_sub_inv_pow_sub_exp_le`: elementary finite-sample Poisson approximation `|(1 - 1 / n)^M - exp (-M / n)| ≤ k / n` for `M ≤ k * n`.
- `SimpleGraph.suffixHeavy_chebyshev_le`: uniform Chebyshev deviation bound for `suffixHeavyVerts` and `suffixHeavyHalfEdges` over `(Fin N → Fin n) × Equiv.Perm (Fin N)`.
- `SimpleGraph.KLeftRegularConfig.exists_subcritical_twoCore_typical_prob_le`: subcritical `O(1 / n)` probability bound for the non-typical 2-core event under `kLeftRegularMeasure`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Molloy 2005](https://doi.org/10.1002/rsa.20061), *Cores in random hypergraphs and Boolean formulas*; [Dietzfelbinger, Goerdt, Mitzenmacher et al. 2010](https://doi.org/10.1007/978-3-642-14165-2_19), *Tight Thresholds for Cuckoo Hashing via XORSAT*


### Rate Function and Peeling Analysis for Random Bipartite Graph 2-Cores

`PaperLib.Combinatorics.RandomBipartite.TwoCoreRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/TwoCoreRate.lean) · 29 public theorems · 9 definitions · 1,479 lines

Flags: 2 formalization caveats

Develops the real-analytic engine for the first-moment orientability rate function and subcritical peeling parameters of random `k`-left-regular bipartite graph 2-cores (`k ≥ 3`), built on `SimpleGraph.cuckooRoot`, `SimpleGraph.cuckooThreshold`, and Mathlib's `Real.binEntropy`. All results hold under standard Lean axioms.

**Main declarations**

- `SimpleGraph.twoCorePsi`, `SimpleGraph.twoCoreMean`, `SimpleGraph.exp_sub_one_sub_pos`, `SimpleGraph.twoCoreMean_eq_add`, `SimpleGraph.two_lt_twoCoreMean`, `SimpleGraph.twoCoreMean_cuckooRoot`, `SimpleGraph.hasDerivAt_twoCorePsi`, `SimpleGraph.hasDerivAt_twoCoreMean`, `SimpleGraph.continuousOn_twoCoreMean`, `SimpleGraph.strictMonoOn_twoCoreMean`, `SimpleGraph.deriv_twoCoreMean_strictMonoOn`, `SimpleGraph.strictConvexOn_twoCoreMean`, `SimpleGraph.tendsto_twoCoreMean_zero`, `SimpleGraph.tendsto_twoCoreMean_atTop`: truncated-Poisson cumulant, mean degree, and limits.
- `SimpleGraph.twoCoreLambda`, `SimpleGraph.twoCoreLambda_pos`, `SimpleGraph.twoCoreMean_twoCoreLambda`, `SimpleGraph.twoCoreLambda_unique`, `SimpleGraph.twoCoreLambda_cuckooRoot`, `SimpleGraph.twoCoreLambda_strictMonoOn`, `SimpleGraph.twoCoreLambda_lt_cuckooRoot`: inverse truncated-Poisson parameter on `(2, ∞)`.
- `SimpleGraph.twoCoreRate`, `SimpleGraph.twoCoreRate_beta_one_nonpos`, `SimpleGraph.exists_z_twoCoreRate_le`: 2-core orientability rate function and bounds.
- `SimpleGraph.cuckooDensityFunc`, `SimpleGraph.cuckooDensityFunc_cuckooRoot`, `SimpleGraph.strictMonoOn_cuckooDensityFunc`, `SimpleGraph.exists_subcritical_twoCore_params`: density monotonicity on `[k - 1, ∞)` and subcritical peeling constants.

**Sources**: [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Fountoulakis & Panagiotou 2012](https://doi.org/10.1002/rsa.20426), *Sharp load thresholds for cuckoo hashing*; [Molloy 2005](https://doi.org/10.1002/rsa.20061), *Cores in random hypergraphs and Boolean formulas*; [Frieze & Melsted 2012](https://doi.org/10.1002/rsa.20427), *Maximum matchings in random bipartite graphs and the space utilization of Cuckoo Hash tables*


### Structural Theory of the Bipartite 2-Core and Simple-to-Tuple Transfer

`PaperLib.Combinatorics.RandomBipartite.TwoCoreStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/TwoCoreStructure.lean) · 48 public theorems · 16 definitions · 1,499 lines

Combinatorial and probabilistic structure of the 2-core of $k$-left-regular bipartite graphs on `Fin m ⊕ Fin n`, developed under standard Lean axioms.

**Main declarations**

- **Simple 2-core**: `IsTwoCorePair`, `isTwoCorePair_iff`, `instDecidableIsTwoCorePair`, `isTwoCorePair_empty`, `IsTwoCorePair.union`, `twoCoreLeft`, `twoCoreRight`, `twoCoreLeft_def`, `twoCoreRight_def`, `isTwoCorePair_twoCore`, `subset_twoCoreLeft`, `subset_twoCoreRight`, `twoCore_eq_of_maximal`, `twoCore_eq_iff`.
- **Peeling reduction and minimal Hall violators**: `hasLeftPerfectMatching_iff_twoCore`, `hasLeftPerfectMatching_of_twoCoreLeft_eq_empty`, `exists_minimal_hall_violator_twoCore`.
- **Relabeling, restriction, and exact conditional uniformity of the 2-core**: `IsFullTwoCore`, `isFullTwoCore_iff`, `instDecidableIsFullTwoCore`, `HasLargeMinHallViolator`, `hasLargeMinHallViolator_iff`, `instDecidableHasLargeMinHallViolator`, `twoCore_eq_of_replace`, `relabelConfig`, `mem_relabelConfig_val`, `relabelConfig_refl`, `relabelConfig_trans`, `isFullTwoCore_relabelConfig_iff`, `IsRelabelingInvariant`, `isRelabelingInvariant_iff`, `restrictConfig`, `mem_restrictConfig_val`, `restrictConfig_change_equiv`, `restrictConfig_iff_exists_of_relabelingInvariant`, `SatisfiesOnTwoCore`, `satisfiesOnTwoCore_iff`, `kLeftRegularMeasure_twoCore_eq_and_event`, `kLeftRegularMeasure_twoCore_eq_and_event_le`, `kLeftRegularMeasure_twoCore_event_sum_le`, `isRelabelingInvariant_hasLargeMinHallViolator`, `kLeftRegularMeasure_twoCore_eq_and_violator`, `kLeftRegularMeasure_twoCore_eq_and_violator_le`, `kLeftRegularMeasure_twoCore_violator_sum_le`.
- **Multigraph 2-core and simple-to-tuple transfer**: `tupleDeg`, `tupleDeg_def`, `IsTupleTwoCorePair`, `isTupleTwoCorePair_iff`, `instDecidableIsTupleTwoCorePair`, `isTupleTwoCorePair_empty`, `IsTupleTwoCorePair.union`, `tupleTwoCoreLeft`, `tupleTwoCoreRight`, `tupleTwoCoreLeft_def`, `tupleTwoCoreRight_def`, `isTupleTwoCorePair_twoCore`, `subset_tupleTwoCoreLeft`, `subset_tupleTwoCoreRight`, `toConfigOfSimple`, `toConfigOfSimple_def`, `mem_toConfigOfSimple_val`, `tupleDeg_of_simple`, `isTupleTwoCorePair_iff_isTwoCorePair_of_simple`, `tupleTwoCoreLeft_eq_twoCoreLeft`, `tupleTwoCoreRight_eq_twoCoreRight`, `kLeftRegularMeasure_le_exp_mul_tuple_prob`.

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Molloy 2005](https://doi.org/10.1002/rsa.20061), *Cores in random hypergraphs and Boolean formulas*; [Frieze & Melsted 2012](https://doi.org/10.1002/rsa.20427), *Maximum matchings in random bipartite graphs and the space utilization of Cuckoo Hash tables*


### Degree-Bounded Switching and Simple 2-Core Configuration Lower Bounds

`PaperLib.Combinatorics.RandomBipartite.TwoCoreSwitching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomBipartite/TwoCoreSwitching.lean) · 8 public theorems · 9 definitions · 1,461 lines

Flags: 1 formalization caveat

Establishes an elementary lower bound on the number of simple `k`-left-regular bipartite configurations on `Fin e ⊕ Fin v` whose right vertices all have degree at least `2` (`k ≥ 3`), matching the truncated-Poisson saddle-point exponent from `SimpleGraph.twoCorePsi` and `SimpleGraph.twoCoreLambda` up to a polynomial factor `C * v ^ (-D)` and arbitrary exponential slack `γ > 0`.

**Main declarations**

- `SimpleGraph.card_simpleConfigs_with_degree_lower_bound`: degree-bounded switching lower bound for simple `k`-left-regular configurations with prescribed right-degree sequence `d`.
- `SimpleGraph.twoCoreTruncPoly`, `SimpleGraph.twoCoreTruncPoly_def`, `SimpleGraph.twoCoreTruncPoly_pos`, `SimpleGraph.twoCoreTruncPoly_le_exp_sub_one_sub`: degree-`D` truncated `≥ 2` Poisson generating polynomial and basic bounds.
- `SimpleGraph.twoCoreTruncMean`, `SimpleGraph.twoCoreTruncMean_def`: mean degree of the `[2, D]`-truncated Poisson distribution.
- `SimpleGraph.twoCorePsi_sub_mul_log_min`: global optimality of `twoCoreLambda r` for `z ↦ twoCorePsi z - r * Real.log z` on `(0, ∞)`.
- `SimpleGraph.exists_trunc_poisson_tilt`: uniform choice of cutoff `D` and positive probability floor `q_min` yielding tilted parameters `λ_D` across `[k * βMin, k * (1 - ε₀)]`.
- `SimpleGraph.exists_simpleTwoCoreConfigs_lower_bound`: main asymptotic lower bound on the number of simple `k`-left-regular 2-core configurations.

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Fountoulakis & Panagiotou 2012](https://doi.org/10.1002/rsa.20426), *Sharp load thresholds for cuckoo hashing*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*; [Frieze & Melsted 2012](https://doi.org/10.1002/rsa.20427), *Maximum matchings in random bipartite graphs and the space utilization of Cuckoo Hash tables*


