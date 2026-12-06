# Group Testing

Area `PaperLib.Probability.GroupTesting` of DeepMind's PaperLib: 12 modules, 508 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 66 | Binomial Group Testing Model, Expected Cost, and Measure-Theoretic BTA Bridge |
| `CommunityEntropy` | 22 | Shannon Entropy and Infection-Count Concentration for Community Group Testing Priors |
| `EntropyLowerBound` | 15 | Information-Theoretic Entropy and Fano Lower Bounds for Group Testing |
| `GreedyAdaptive` | 72 | Greedy Adaptive Hypergraph Group Testing |
| `GreedyAdaptiveBounds` | 27 | Cost Bounds and Truncated Analysis for Greedy Adaptive Group Testing |
| `Hypergraph` | 110 | Probabilistic Group Testing on Hypergraphs |
| `InstanceLowerBounds` | 41 | Instance-Based and Structural Lower Bounds for Adaptive Group Testing |
| `KraftUpperBound` | 19 | Kraft-Based Adaptive Group Testing Upper Bounds |
| `LowerBound` | 30 | Conditional State Weighted Cost and the Yao--Hwang Inductive Lower Bound |
| `Nested` | 56 | Nested Group Testing Algorithms and the Yao--Hwang Pairwise Testing Algorithm |
| `Optimality` | 19 | Optimality and Uniqueness of the Pairwise Testing Algorithm |
| `RandomHypergraph` | 31 | Random $d$-Uniform Hypergraphs and Phase Transitions for Adaptive Group Testing |

### Binomial Group Testing Model, Expected Cost, and Measure-Theoretic BTA Bridge

`PaperLib.Probability.GroupTesting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/Basic.lean) · 66 public theorems · 9 definitions · 773 lines

This module develops the foundational model of adaptive binomial group testing on finite populations $U$ using `QueryComplexity.DTree`:

1. Perfect pooled oracle `ProbabilityTheory.groupOracle` (BTA3--BTA4), pool containment `ProbabilityTheory.QueriesSubset`, exact defect recovery `ProbabilityTheory.ResolvesOn`, and item relabeling `QueryComplexity.DTree.mapItems`.
2. Configuration weights `ProbabilityTheory.binomCostWeight`, expected query cost `ProbabilityTheory.binomExpectedCost`, test-count law `ProbabilityTheory.binomCostProb`, first-query conditioning decompositions, and the BTA1--BTA2 measure bridge `ProbabilityTheory.measureReal_cost_eq_binomCostProb` and `ProbabilityTheory.integral_cost_eq_binomExpectedCost`.

**Main declarations**

- `QueryComplexity.DTree.mapItems`
- `ProbabilityTheory.groupOracle`, `ProbabilityTheory.QueriesSubset`, `ProbabilityTheory.ResolvesOn`
- `ProbabilityTheory.binomCostWeight`, `ProbabilityTheory.binomExpectedCost`, `ProbabilityTheory.binomCostProb`, `ProbabilityTheory.measureReal_cost_eq_binomCostProb`, `ProbabilityTheory.integral_cost_eq_binomExpectedCost`

**Literature-linked results**

- *theorem, close match* — Monotonicity and equivariance of the pooled group oracle, recursive decomposition of binomial expected query cost across decision-tree nodes, and equivalence with Lebesgue expectation under product Bernoulli measures. (66 declarations; Dorfman 1943; Sobel & Groll 1959; Aldridge, Johnson & Scarlett 2019)

**Sources**: [Dorfman 1943](https://doi.org/10.1214/aoms/1177731363), *The Detection of Defective Members of Large Populations*; [Sobel & Groll 1959](https://doi.org/10.1002/j.1538-7305.1959.tb03914.x), *Group Testing To Eliminate Efficiently All Defectives in a Binomial Sample*; [Aldridge, Johnson & Scarlett 2019](https://doi.org/10.1561/0100000099), *Group Testing: An Information Theory Perspective*; [Du & Hwang 2000](https://doi.org/10.1142/4252), *Combinatorial Group Testing and Its Applications*


### Shannon Entropy and Infection-Count Concentration for Community Group Testing Priors

`PaperLib.Probability.GroupTesting.CommunityEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/CommunityEntropy.lean) · 22 public theorems · 3 definitions · 1,165 lines

This module develops exact base-2 Shannon entropy formulas and second-moment concentration bounds for hyperedge infection priors `𝒟 : PMF (Finset V)` in probabilistic group testing, proved under standard Lean axioms:

1. Exact base-2 Shannon entropy of a single community (`ProbabilityTheory.pmfEntropyBase_singleCommunity`), general multi-community priors `ProbabilityTheory.communityInfectionPMF` (`ProbabilityTheory.pmfEntropyBase_communityInfectionPMF`), and symmetric equal-size community priors (`ProbabilityTheory.pmfEntropyBase_communityInfectionPMF_symmetric`), via the empty-community probability `ProbabilityTheory.communityEmptyProb`.
2. General Markov and Chebyshev upper-tail concentration inequalities for the infection count `|e*|` (`ProbabilityTheory.prob_card_ge_le_markov`, `ProbabilityTheory.prob_card_gt_le_markov`, `ProbabilityTheory.prob_abs_card_sub_ge_le_chebyshev`, `ProbabilityTheory.prob_card_gt_two_mul_le_chebyshev`, `ProbabilityTheory.prob_card_ge_two_mul_le_chebyshev`).
3. Exact infection-count variance and Chebyshev upper-tail concentration for independent priors (`ProbabilityTheory.variance_card_indepInfectionPMF`, `ProbabilityTheory.prob_card_gt_two_mul_indepInfectionPMF`) and community priors (`ProbabilityTheory.variance_card_communityInfectionPMF`, `ProbabilityTheory.variance_card_communityInfectionPMF_symmetric`, `ProbabilityTheory.prob_card_gt_two_mul_communityInfectionPMF_symmetric`).
4. Explicit non-degenerate `Fin 2 × Fin 2` symmetric community witness (`ProbabilityTheory.exists_symmetric_communityInfectionPMF_witness`).

**Main declarations**

- `ProbabilityTheory.communityEmptyProb`, `ProbabilityTheory.communityEmptyProb_def`
- `ProbabilityTheory.pmfEntropyBase_singleCommunity`
- `ProbabilityTheory.pmfEntropyBase_communityInfectionPMF`
- `ProbabilityTheory.pmfEntropyBase_communityInfectionPMF_symmetric`
- `ProbabilityTheory.prob_card_ge_le_markov`, `ProbabilityTheory.prob_card_gt_le_markov`
- `ProbabilityTheory.prob_abs_card_sub_ge_le_chebyshev`
- `ProbabilityTheory.prob_card_gt_two_mul_le_chebyshev`
- `ProbabilityTheory.variance_card_indepInfectionPMF`, `ProbabilityTheory.prob_card_gt_two_mul_indepInfectionPMF`
- `ProbabilityTheory.variance_card_communityInfectionPMF`, `ProbabilityTheory.prob_card_gt_two_mul_communityInfectionPMF_symmetric`
- `ProbabilityTheory.exists_symmetric_communityInfectionPMF_witness`

**Literature-linked results**

- *theorem, close match* — Exact base-2 Shannon entropy formulas and Markov and Chebyshev infection-count concentration bounds for independent and symmetric community hyperedge priors. (22 declarations; Aldridge, Johnson & Scarlett 2019; Atia & Saligrama 2012)

**Sources**: [Aldridge, Johnson & Scarlett 2019](https://doi.org/10.1561/0100000099), *Group Testing: An Information Theory Perspective*; [Atia & Saligrama 2012](https://doi.org/10.1109/tit.2011.2178156), *Boolean Compressed Sensing and Noisy Group Testing*; [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*


### Information-Theoretic Entropy and Fano Lower Bounds for Group Testing

`PaperLib.Probability.GroupTesting.EntropyLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/EntropyLowerBound.lean) · 15 public theorems · 1 definitions · 810 lines

This module establishes information-theoretic lower bounds on the expected number of queries of adaptive, randomized, and non-adaptive group testing algorithms over general correlated hypergraph priors $\mathcal{D}$ on $2^V$, using only standard Lean axioms:

1. Decision-tree query traces (`QueryComplexity.DTree.trace`) and their prefix-free encoding property whenever leaf evaluation is injective on the support of an input family.
2. Zero-error Shannon entropy lower bounds $H_2(\mathcal{D}) \le \mathbb{E}[L]$ for deterministic and randomized adaptive group testing algorithms.
3. Variable-length Fano lower bounds relating the prior entropy $H_2(\mathcal{D})$, the error probability $P_e$, the binary entropy $h_2(P_e)$, and the expected query cost $\mathbb{E}[L]$, including the sharp $|E| - 1$ refinement, the randomized adaptive bound via concavity of `Real.binEntropy`, the non-adaptive fixed-length bound, and the uniform-prior specialization.
4. Sharpness counterexamples refuting the naive linear bound $(1 - P_e) H_2(\mathcal{D}) \le \mathbb{E}[L]$ for general non-uniform priors, both with an explicit $1$-vertex independent Bernoulli prior and with an unbounded gap at any prescribed error rate $\varepsilon \in (0, 1)$.

**Main declarations**

- `QueryComplexity.DTree.trace`, `QueryComplexity.DTree.trace_length`, `QueryComplexity.DTree.trace_prefix_imp_eval_eq`, `QueryComplexity.DTree.trace_isPrefixFreeCode_of_eval_injective`
- `ProbabilityTheory.pmfEntropyBase_le_hypergraphExpectedCost_of_error_zero`
- `ProbabilityTheory.pmfEntropyBase_le_randomized_expectedCost_of_error_zero`
- `ProbabilityTheory.fano_hypergraphExpectedCost_lower_bound`
- `ProbabilityTheory.fano_hypergraphExpectedCost_lower_bound_sub_one`
- `ProbabilityTheory.fano_randomized_expectedCost_lower_bound`
- `ProbabilityTheory.fano_nonAdaptive_lower_bound`
- `ProbabilityTheory.uniform_fano_hypergraphExpectedCost_lower_bound`
- `ProbabilityTheory.exists_counterexample_naive_entropy_lower_bound`
- `ProbabilityTheory.exists_unbounded_gap_naive_entropy_lower_bound`

**Literature-linked results**

- *theorem, close match* — Prefix-free code property of zero-error decision-tree traces, Shannon entropy lower bounds for zero-error adaptive and randomized group testing, Fano lower bounds under bounded error probability, and correlated-prior gap witnesses. (15 declarations; Aldridge, Johnson & Scarlett 2019; Atia & Saligrama 2012)

**Sources**: [Aldridge, Johnson & Scarlett 2019](https://doi.org/10.1561/0100000099), *Group Testing: An Information Theory Perspective*; [Atia & Saligrama 2012](https://doi.org/10.1109/tit.2011.2178156), *Boolean Compressed Sensing and Noisy Group Testing*; [Du & Hwang 2000](https://doi.org/10.1142/4252), *Combinatorial Group Testing and Its Applications*


### Greedy Adaptive Hypergraph Group Testing

`PaperLib.Probability.GroupTesting.GreedyAdaptive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/GreedyAdaptive.lean) · 72 public theorems · 20 definitions · 1,436 lines

Flags: 1 formalization caveat

This module formalizes the two-stage greedy adaptive group testing algorithm for general hyperedge priors $\mathcal{D} : \mathrm{PMF}(\mathrm{Finset}\, V)$ on a finite vertex set $V$, together with its regular-hypergraph variant and exact zero-error and expected-cost guarantees:

1. **Edge removal and Bayes posterior updates**: `ProbabilityTheory.removeEdges`, `ProbabilityTheory.posPosterior`, `ProbabilityTheory.negPosterior`, strict support shrinkage, mass-scaling lower bounds, and the logarithmic informative-test potential bounds.
2. **Greedy subset search**: `ProbabilityTheory.greedySplitSet`, its balanced/stage-2 dichotomy `ProbabilityTheory.greedySplitSet_spec`, the Stage-2 weight bounds `ProbabilityTheory.stage2_weight_properties`, and invariance on deterministic vertices.
3. **Stage-2 testing trees**: `ProbabilityTheory.individualTestTree` and `ProbabilityTheory.regularStage2Tree`.
4. **Algorithm 1 and cost/correctness guarantees**: `ProbabilityTheory.greedyStep`, `ProbabilityTheory.greedyAdaptiveTreeWith`, `ProbabilityTheory.greedyAdaptiveTree`, `ProbabilityTheory.regularGreedyAdaptiveTree`, additive Stage-1/Stage-2 cost decomposition (`ProbabilityTheory.hypergraphCost_greedyAdaptiveTreeWith_eq`, `ProbabilityTheory.greedyStage1Cost`, `ProbabilityTheory.greedyStage2Cost`, `ProbabilityTheory.greedyStage2PosteriorMu`), and zero-error recovery (`ProbabilityTheory.hypergraphErrorProb_greedyAdaptiveTreeWith_eq_zero`, `ProbabilityTheory.hypergraphErrorProb_greedyAdaptiveTree_eq_zero`, `ProbabilityTheory.hypergraphErrorProb_regularGreedyAdaptiveTree_eq_zero`).

**Main declarations**

- `ProbabilityTheory.removeEdges`, `ProbabilityTheory.posPosterior`, `ProbabilityTheory.negPosterior`
- `ProbabilityTheory.informative_tests_le_log`, `ProbabilityTheory.expected_informative_tests_le_entropy`
- `ProbabilityTheory.greedySplitSet`, `ProbabilityTheory.greedySplitSet_subset`, `ProbabilityTheory.greedySplitSet_spec`, `ProbabilityTheory.stage2_weight_properties`
- `ProbabilityTheory.individualTestTree`, `ProbabilityTheory.regularStage2Tree`
- `ProbabilityTheory.greedyStep`, `ProbabilityTheory.greedyAdaptiveTreeWith`, `ProbabilityTheory.greedyAdaptiveTree`, `ProbabilityTheory.regularGreedyAdaptiveTree`
- `ProbabilityTheory.greedyStage1Metrics`, `ProbabilityTheory.greedyStage1Cost`, `ProbabilityTheory.greedyStage2PosteriorMu`, `ProbabilityTheory.greedyStage2SetCard`, `ProbabilityTheory.greedyStage2Cost`
- `ProbabilityTheory.hypergraphCost_greedyAdaptiveTreeWith_eq`, `ProbabilityTheory.hypergraphErrorProb_greedyAdaptiveTreeWith_eq_zero`, `ProbabilityTheory.hypergraphErrorProb_greedyAdaptiveTree_eq_zero`, `ProbabilityTheory.hypergraphErrorProb_regularGreedyAdaptiveTree_eq_zero`

**Literature-linked results**

- *theorem, close match* — Strict posterior support shrinkage on informative pool tests, entropy bounds on informative query counts, greedy split-weight guarantees, and zero-error recovery for two-stage greedy adaptive hypergraph group testing. (72 declarations; Aldridge, Johnson & Scarlett 2019; Sobel & Groll 1959)

**Sources**: [Aldridge, Johnson & Scarlett 2019](https://doi.org/10.1561/0100000099), *Group Testing: An Information Theory Perspective*; [Sobel & Groll 1959](https://doi.org/10.1002/j.1538-7305.1959.tb03914.x), *Group Testing To Eliminate Efficiently All Defectives in a Binomial Sample*; [Du & Hwang 2000](https://doi.org/10.1142/4252), *Combinatorial Group Testing and Its Applications*


### Cost Bounds and Truncated Analysis for Greedy Adaptive Group Testing

`PaperLib.Probability.GroupTesting.GreedyAdaptiveBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/GreedyAdaptiveBounds.lean) · 27 public theorems · 2 definitions · 1,470 lines

Flags: 1 formalization caveat

Quantitative query-complexity upper bounds and query-hygiene guarantees for the greedy adaptive hypergraph group testing trees in `PaperLib.Probability.GroupTesting.GreedyAdaptive`, together with the truncated modified tree for general hyperedge priors:

1. **Query hygiene**: exclusion of vertices with marginal infection probability `0` or `1` from every queried pool of the two-stage greedy adaptive tree.
2. **Stage-1 and Stage-2 bounds**: pointwise and expected Stage-1 logarithmic bounds, Stage-2 individual-testing bounds via posterior expected infection count `μ'`, and the combined expected-cost bound for `greedyAdaptiveTree`.
3. **Bounded-edge-size and regular-hypergraph bounds**: specializations for `f₁ ≤ |e| ≤ f₂` or `|e| = d`, including the sparse-event bound for `regularGreedyAdaptiveTree`.
4. **Truncated modified tree**: `certainVertices`, `truncatedGreedyAdaptiveTree`, exact recovery for `|e| ≤ K + |certainVertices 𝒟|`, pointwise and expected cost bounds for `c ∈ (0, 1/3]`, concentration and Markov-tail corollaries, and a concrete witness on `Fin 4`.

**Public declarations** (extracted from source; the module docstring lists none)

`greedySplitSet_diff_uncertain`, `greedyAdaptiveTree_never_queries_certain_or_zero`, `greedyStage1Cost_le_log`, `expected_greedyStage1Cost_le`, `greedyStage2SetCard_mul_le_posteriorMu`, `greedyStage2Cost_individual_le`, `hypergraphExpectedCost_greedyAdaptiveTree_le`, `greedyStage2PosteriorMu_le_of_card_le`, `hypergraphExpectedCost_greedyAdaptiveTree_of_card_bounds`, `hypergraphExpectedCost_regularGreedyAdaptiveTree_le`, `hypergraphExpectedCost_regularGreedyAdaptiveTree_le_of_subsetEdgeSet_le`, `certainVertices`, `truncatedGreedyAdaptiveTree`, `hypergraphEval_truncatedGreedyAdaptiveTree`, `hypergraphSuccessProb_truncatedGreedyAdaptiveTree_ge`, `hypergraphCost_truncatedGreedyAdaptiveTree_le`, `hypergraphExpectedCost_truncatedGreedyAdaptiveTree_le`, `exists_truncatedGreedy_of_edge_concentration`, `exists_truncatedGreedy_markov`, `exists_truncatedGreedy_markov_optimal`, `exists_greedyAdaptiveBounds_witness`

**Literature-linked results**

- *theorem, close match* — Query-hygiene exclusion of certain and zero-probability items, logarithmic and entropy upper bounds on two-stage greedy adaptive expected query cost, and success-probability and cost guarantees for truncated greedy trees. (27 declarations; Aldridge, Johnson & Scarlett 2019)

**Sources**: [Aldridge, Johnson & Scarlett 2019](https://doi.org/10.1561/0100000099), *Group Testing: An Information Theory Perspective*; [Du & Hwang 2000](https://doi.org/10.1142/4252), *Combinatorial Group Testing and Its Applications*


### Probabilistic Group Testing on Hypergraphs

`PaperLib.Probability.GroupTesting.Hypergraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/Hypergraph.lean) · 110 public theorems · 39 definitions · 1,461 lines

This module develops the general probabilistic group testing framework modeled by a probability mass function $\mathcal{D}$ on the hyperedges of a finite hypergraph over a vertex set $V$:

1. Hypergraph incidence and marginal infection statistics: `ProbabilityTheory.edgeIndicator`, `ProbabilityTheory.finsetHypergraph`, `ProbabilityTheory.nodeInfectionProb`, `ProbabilityTheory.expectedInfections`, `ProbabilityTheory.subsetEdgeSet`, `ProbabilityTheory.subsetWeight`, and Bayes posterior conditioning `ProbabilityTheory.conditionPMF`.
2. Testing models reusing `QueryComplexity.DTree` and `ProbabilityTheory.groupOracle`: deterministic adaptive (`ProbabilityTheory.hypergraphEval`, `ProbabilityTheory.hypergraphCost`, `ProbabilityTheory.hypergraphExpectedCost`, `ProbabilityTheory.hypergraphSuccessProb`, `ProbabilityTheory.hypergraphErrorProb`), randomized adaptive (`ProbabilityTheory.RandomizedGroupTest`), non-adaptive (`ProbabilityTheory.NonAdaptiveGroupTest`), semi-non-adaptive (`ProbabilityTheory.SemiNonAdaptiveGroupTest`), and symmetric noisy adaptive testing (`ProbabilityTheory.noisyOutcomePMF`, `ProbabilityTheory.noisyExpectedCost`, `ProbabilityTheory.noisySuccessProb`).
3. Structured special-case priors: independent Bernoulli infection priors `ProbabilityTheory.indepInfectionPMF` (with exact marginal, mean, and binary Shannon entropy formulas) and community-structured infection priors `ProbabilityTheory.communityInfectionPMF`.

**Main declarations**

- `ProbabilityTheory.edgeIndicator`, `ProbabilityTheory.finsetHypergraph`
- `ProbabilityTheory.nodeInfectionProb`, `ProbabilityTheory.expectedInfections`
- `ProbabilityTheory.subsetEdgeSet`, `ProbabilityTheory.subsetWeight`
- `ProbabilityTheory.conditionPMF`
- `ProbabilityTheory.hypergraphEval`, `ProbabilityTheory.hypergraphCost`, `ProbabilityTheory.hypergraphExpectedCost`, `ProbabilityTheory.hypergraphSuccessProb`, `ProbabilityTheory.hypergraphErrorProb`
- `ProbabilityTheory.RandomizedGroupTest`, `ProbabilityTheory.NonAdaptiveGroupTest`, `ProbabilityTheory.SemiNonAdaptiveGroupTest`
- `ProbabilityTheory.noisyOutcomePMF`, `ProbabilityTheory.noisyExpectedCost`, `ProbabilityTheory.noisySuccessProb`
- `ProbabilityTheory.indepInfectionPMF`, `ProbabilityTheory.communityInfectionPMF`

**Literature-linked results**

- *theorem, close match* — Marginal and subset-weight identities, embeddings of non-adaptive and two-stage schemes into adaptive decision trees, randomized cost and error-probability linearity, and explicit formulas for independent and community priors. (110 declarations; Aldridge, Johnson & Scarlett 2019; Atia & Saligrama 2012; Dorfman 1943)

**Sources**: [Aldridge, Johnson & Scarlett 2019](https://doi.org/10.1561/0100000099), *Group Testing: An Information Theory Perspective*; [Atia & Saligrama 2012](https://doi.org/10.1109/tit.2011.2178156), *Boolean Compressed Sensing and Noisy Group Testing*; [Dorfman 1943](https://doi.org/10.1214/aoms/1177731363), *The Detection of Defective Members of Large Populations*; [Du & Hwang 2000](https://doi.org/10.1142/4252), *Combinatorial Group Testing and Its Applications*


### Instance-Based and Structural Lower Bounds for Adaptive Group Testing

`PaperLib.Probability.GroupTesting.InstanceLowerBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/InstanceLowerBounds.lean) · 41 public theorems · 5 definitions · 1,217 lines

This module develops deterministic and randomized adaptive group testing lower bounds on structured hypergraph instances, along with a nested-prefix binary-search separation example, using only standard Lean axioms:

1. **Missing-block adaptive lower bounds**: `ProbabilityTheory.missingBlock_adaptive_lower_bound_subset_nat`, `ProbabilityTheory.missingBlock_adaptive_lower_bound`, `ProbabilityTheory.missingBlock_adaptive_avg_lower_bound`, `ProbabilityTheory.missingBlock_randomized_lower_bound`, `ProbabilityTheory.missingBlock_randomized_avg_lower_bound`.
2. **Uniform edge priors, disjoint-clique union bounds, and dense double-counting**: `ProbabilityTheory.uniformEdgesPMF`, `ProbabilityTheory.pmfEntropyBase_uniformEdgesPMF`, `ProbabilityTheory.missingBlock_uniform_adaptive_lower_bound`, `ProbabilityTheory.missingBlock_uniform_randomized_lower_bound`, `ProbabilityTheory.disjointCliques_uniform_adaptive_lower_bound`, `ProbabilityTheory.disjointCliques_uniform_randomized_lower_bound`, `ProbabilityTheory.disjointCliques_uniform_adaptive_sq_lower_bound`, `ProbabilityTheory.exists_dense_clique_subset`, `ProbabilityTheory.dense_clique_uniform_adaptive_lower_bound`, `ProbabilityTheory.dense_clique_uniform_randomized_lower_bound`, `ProbabilityTheory.exists_dense_clique_adaptive_lower_bound`.
3. **Downward-closed zero-error lower bounds**: `ProbabilityTheory.card_filter_eval_erase_ne_le_hypergraphCost`, `ProbabilityTheory.card_le_hypergraphCost_of_downward_closed`, `ProbabilityTheory.expectedInfections_le_hypergraphExpectedCost_of_downward_closed`, `ProbabilityTheory.expectedInfections_le_randomized_expectedCost_of_downward_closed`, `ProbabilityTheory.expectedInfections_le_hypergraphExpectedCost_of_full_support`, `ProbabilityTheory.expectedInfections_le_randomized_expectedCost_of_full_support`.
4. **Nested prefix binary-search upper bound and concrete witness**: `ProbabilityTheory.nestedPrefixEdge`, `ProbabilityTheory.nestedPrefixEdges`, `ProbabilityTheory.expectedInfections_nestedPrefixEdges`, `ProbabilityTheory.pmfEntropyBase_nestedPrefixEdges`, `ProbabilityTheory.binarySearchPrefixTree`, `ProbabilityTheory.hypergraphEval_binarySearchPrefixTree`, `ProbabilityTheory.hypergraphErrorProb_binarySearchPrefixTree`, `ProbabilityTheory.hypergraphCost_binarySearchPrefixTree_le`, `ProbabilityTheory.hypergraphExpectedCost_binarySearchPrefixTree_le`, `ProbabilityTheory.exists_instanceLowerBounds_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`missingBlock_adaptive_lower_bound_subset_nat`, `missingBlock_adaptive_lower_bound`, `missingBlock_adaptive_avg_lower_bound`, `missingBlock_randomized_lower_bound`, `missingBlock_randomized_avg_lower_bound`, `uniformEdgesPMF`, `pmfEntropyBase_uniformEdgesPMF`, `missingBlock_uniform_adaptive_lower_bound`, `missingBlock_uniform_randomized_lower_bound`, `disjointCliques_uniform_adaptive_lower_bound`, `disjointCliques_uniform_randomized_lower_bound`, `disjointCliques_uniform_adaptive_sq_lower_bound`, `exists_dense_clique_subset`, `dense_clique_uniform_adaptive_lower_bound`, `dense_clique_uniform_randomized_lower_bound`, `exists_dense_clique_adaptive_lower_bound`, `card_filter_eval_erase_ne_le_hypergraphCost`, `card_le_hypergraphCost_of_downward_closed`, `expectedInfections_le_hypergraphExpectedCost_of_downward_closed`, `expectedInfections_le_randomized_expectedCost_of_downward_closed`, `expectedInfections_le_hypergraphExpectedCost_of_full_support`, `expectedInfections_le_randomized_expectedCost_of_full_support`, `nestedPrefixEdge`, `nestedPrefixEdges`, `expectedInfections_nestedPrefixEdges`, `pmfEntropyBase_nestedPrefixEdges`, `binarySearchPrefixTreeAux`, `binarySearchPrefixTree`, `hypergraphEval_binarySearchPrefixTree`, `hypergraphErrorProb_binarySearchPrefixTree`, `hypergraphCost_binarySearchPrefixTree_le`, `hypergraphExpectedCost_binarySearchPrefixTree_le`, `exists_instanceLowerBounds_witness`

**Literature-linked results**

- *theorem, close match* — Adversarial, randomized, and uniform-prior lower bounds on missing-block, disjoint-clique, dense-clique, and downward-closed hypergraph instances together with logarithmic binary-search upper bounds on nested prefix families. (41 declarations; Aldridge, Johnson & Scarlett 2019)

**Sources**: [Aldridge, Johnson & Scarlett 2019](https://doi.org/10.1561/0100000099), *Group Testing: An Information Theory Perspective*; [Du & Hwang 2000](https://doi.org/10.1142/4252), *Combinatorial Group Testing and Its Applications*


### Kraft-Based Adaptive Group Testing Upper Bounds

`PaperLib.Probability.GroupTesting.KraftUpperBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/KraftUpperBound.lean) · 19 public theorems · 4 definitions · 908 lines

This module develops monadic composition on adaptive decision trees (`QueryComplexity.DTree`), a prefix-free binary-splitting group testing tree (`ProbabilityTheory.kraftGroupTestTree`), and general adaptive zero-error group testing upper bounds for arbitrary hyperedge priors and independent Bernoulli priors:

1. Monadic decision-tree composition and output mapping: `QueryComplexity.DTree.bind`, `QueryComplexity.DTree.mapOutput`, and their evaluation and query-cost laws.
2. Prefix-free binary-splitting pool testing: given any prefix-free binary code `c : V → List Bool` on a pool `A : Finset V`, `ProbabilityTheory.kraftGroupTestTree A c` exactly recovers `e ∩ A` in at most $1 + 2 \sum_{v \in e \cap A} |c(v)|$ group tests.
3. General adaptive zero-error upper bounds: partitioning vertices by marginal infection probabilities, greedily packing low-probability vertices into weight-bounded pools, and applying Kraft's inequality yields a deterministic zero-error adaptive tree of expected cost at most $$2 \sum_{v \in V} \frac{-p_v \ln p_v}{\ln 2} + 4 \mu + 1,$$ and hence at most $2 H_2(\mathcal{D}) + 4 \mu + 1$ for independent Bernoulli priors.

**Main declarations**

- `QueryComplexity.DTree.bind`, `QueryComplexity.DTree.eval_bind`, `QueryComplexity.DTree.cost_bind`
- `QueryComplexity.DTree.mapOutput`, `QueryComplexity.DTree.eval_mapOutput`, `QueryComplexity.DTree.cost_mapOutput`
- `ProbabilityTheory.kraftGroupTestTree`, `ProbabilityTheory.hypergraphEval_kraftGroupTestTree`, `ProbabilityTheory.hypergraphCost_kraftGroupTestTree_le`
- `ProbabilityTheory.exists_adaptive_zero_error_tree_marginal_bound`
- `ProbabilityTheory.exists_adaptive_zero_error_tree_indep_bound`
- `ProbabilityTheory.exists_fin_three_kraftGroupTestTree_witness`
- `ProbabilityTheory.exists_fin_three_quarter_indep_adaptive_tree`

**Literature-linked results**

- *theorem, close match* — Evaluation and additive cost laws for composed decision trees, logarithmic worst-case query bounds for Kraft pool splitting, and adaptive zero-error upper bounds under marginal and independent priors. (19 declarations; Aldridge, Johnson & Scarlett 2019; Sobel & Groll 1959)

**Sources**: [Aldridge, Johnson & Scarlett 2019](https://doi.org/10.1561/0100000099), *Group Testing: An Information Theory Perspective*; [Sobel & Groll 1959](https://doi.org/10.1002/j.1538-7305.1959.tb03914.x), *Group Testing To Eliminate Efficiently All Defectives in a Binomial Sample*; [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*


### Conditional State Weighted Cost and the Yao--Hwang Inductive Lower Bound

`PaperLib.Probability.GroupTesting.LowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/LowerBound.lean) · 30 public theorems · 2 definitions · 1,059 lines

This module develops the quantitative machinery underlying Yao and Hwang's optimality proof for the Pairwise Testing Algorithm (PTA) on top of `PaperLib.Probability.GroupTesting.Nested`:

1. **Exact closed form for PTA expected cost**: `ProbabilityTheory.ptaExpectedCost_diff_eq` and `ProbabilityTheory.ptaExpectedCost_eq_closedForm` for $p \ne 2$.
2. **Conditional state weighted cost**: `ProbabilityTheory.stateWeightedCost`, its empty-set reduction `ProbabilityTheory.stateWeightedCost_empty_right` to `binomExpectedCost`, and exact first-query conditioning recurrences under `IsNestedState` (`ProbabilityTheory.stateWeightedCost_node_empty`, `ProbabilityTheory.stateWeightedCost_node_nonempty`).
3. **Yao--Hwang inductive lower bound**: the division-free lower-bound function `ProbabilityTheory.yaoHwangLowerBound`, interval bounds on $[(2 - \sqrt{2})/2, (3 - \sqrt{5})/2]$, the one-step dynamic programming inequality `ProbabilityTheory.yaoHwangLowerBound_step_le`, and the structural lower bound `ProbabilityTheory.yaoHwangLowerBound_le_stateWeightedCost`.

**Main declarations**

- `ProbabilityTheory.ptaExpectedCost_diff_eq`, `ProbabilityTheory.ptaExpectedCost_one_sub_diff_eq`, `ProbabilityTheory.ptaExpectedCost_eq_closedForm`, `ProbabilityTheory.ptaExpectedCost_diff_le_one`, `ProbabilityTheory.ptaExpectedCost_diff_two`, `ProbabilityTheory.ptaExpectedCost_diff_le_two`, `ProbabilityTheory.ptaExpectedCost_diff_chain_of_mem_Icc`, `ProbabilityTheory.ptaExpectedCost_diff_one_lt_three_of_mem_Ioo`, `ProbabilityTheory.ptaExpectedCost_diff_lt_one_of_pos`
- `ProbabilityTheory.stateWeightedCost`, `ProbabilityTheory.stateWeightedCost_empty_right`, `ProbabilityTheory.stateWeightedCost_card_one_right`, `ProbabilityTheory.stateWeightedCost_node_empty`, `ProbabilityTheory.stateWeightedCost_node_nonempty`
- `ProbabilityTheory.yaoHwangLowerBound`, `ProbabilityTheory.yaoHwangLowerBound_step_le`, `ProbabilityTheory.yaoHwangLowerBound_le_stateWeightedCost`

**Literature-linked results**

- *theorem, close match* — Closed-form and finite-difference identities for the Pairwise Testing Algorithm expected cost and the inductive Yao-Hwang state-weighted lower bound across the optimal prevalence interval. (30 declarations; Yao & Hwang 1990; Sobel & Groll 1959)

**Sources**: [Yao & Hwang 1990](https://doi.org/10.1016/0378-3758(90)90039-w), *On optimal nested group testing algorithms*; [Sobel & Groll 1959](https://doi.org/10.1002/j.1538-7305.1959.tb03914.x), *Group Testing To Eliminate Efficiently All Defectives in a Binomial Sample*; [Du & Hwang 2000](https://doi.org/10.1142/4252), *Combinatorial Group Testing and Its Applications*


### Nested Group Testing Algorithms and the Yao--Hwang Pairwise Testing Algorithm

`PaperLib.Probability.GroupTesting.Nested` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/Nested.lean) · 56 public theorems · 10 definitions · 977 lines

This module develops nested adaptive group testing algorithms and Yao--Hwang's Pairwise Testing Algorithm (PTA) on top of `PaperLib.Probability.GroupTesting.Basic`:

1. Three-set nested state invariant `ProbabilityTheory.IsNestedState`, nested group testing algorithms `ProbabilityTheory.IsNestedAlgorithm`, relabeling invariance `ProbabilityTheory.isNestedAlgorithm_mapItems_iff`, soundness `ProbabilityTheory.IsNestedAlgorithm.resolvesOn`, and individual testing `ProbabilityTheory.indivTree` (`ProbabilityTheory.binomExpectedCost_indivTree`).
2. Yao--Hwang's Pairwise Testing Algorithm specification `ProbabilityTheory.IsPTAAt` and `ProbabilityTheory.IsPTA`, nesting and soundness (`ProbabilityTheory.IsPTAAt.isNestedState`, `ProbabilityTheory.IsPTA.resolvesOn`), canonical tree `ProbabilityTheory.ptaTree`, and exact expected cost recurrence `ProbabilityTheory.ptaExpectedCost` (`ProbabilityTheory.binomExpectedCost_of_isPTAAt`, `ProbabilityTheory.binomExpectedCost_of_isPTA`).
3. Concrete witnesses and separation on `Fin 3` (`ProbabilityTheory.ptaTree_fin_three_isPTA`, `ProbabilityTheory.binomExpectedCost_ptaTree_fin_three_lt_indiv`, `ProbabilityTheory.binomExpectedCost_ptaTree_fin_three_gt_indiv`, `ProbabilityTheory.indivTree_fin_three_not_isPTA`, `ProbabilityTheory.nonNestedFin3`, `ProbabilityTheory.not_isNestedAlgorithm_nonSubset`).

**Main declarations**

- `ProbabilityTheory.IsNestedState`, `ProbabilityTheory.IsNestedAlgorithm`, `ProbabilityTheory.IsNestedAlgorithm.resolvesOn`, `ProbabilityTheory.indivTree`
- `ProbabilityTheory.IsPTAAt`, `ProbabilityTheory.IsPTA`, `ProbabilityTheory.ptaTree`, `ProbabilityTheory.ptaExpectedCost`, `ProbabilityTheory.binomExpectedCost_of_isPTAAt`, `ProbabilityTheory.binomExpectedCost_of_isPTA`
- `ProbabilityTheory.nonNestedFin3`, `ProbabilityTheory.not_isNestedAlgorithm_nonSubset`

**Literature-linked results**

- *theorem, close match* — Exact-resolution and relabeling invariance of nested algorithms, closed-form binomial expected cost of individual testing, recurrence matching for the Pairwise Testing Algorithm, and three-item cost comparisons. (56 declarations; Yao & Hwang 1990; Sobel & Groll 1959)

**Sources**: [Yao & Hwang 1990](https://doi.org/10.1016/0378-3758(90)90039-w), *On optimal nested group testing algorithms*; [Sobel & Groll 1959](https://doi.org/10.1002/j.1538-7305.1959.tb03914.x), *Group Testing To Eliminate Efficiently All Defectives in a Binomial Sample*; [Du & Hwang 2000](https://doi.org/10.1142/4252), *Combinatorial Group Testing and Its Applications*


### Optimality and Uniqueness of the Pairwise Testing Algorithm

`PaperLib.Probability.GroupTesting.Optimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/Optimality.lean) · 19 public theorems · 1 definitions · 679 lines

This module proves Yao and Hwang's optimality and strict uniqueness theorems for the Pairwise Testing Algorithm (PTA) among nested adaptive group testing algorithms under the Binomial Testing Assumptions, on top of `PaperLib.Probability.GroupTesting.LowerBound`:

1. **Closed-interval optimality on $[(2 - \sqrt{2})/2, (3 - \sqrt{5})/2]$**: `ProbabilityTheory.ptaExpectedCost_le_binomExpectedCost_of_isNestedAlgorithm`, `ProbabilityTheory.binomExpectedCost_pta_le_of_isNestedAlgorithm`, and `ProbabilityTheory.binomExpectedCost_ptaTree_le_of_isNestedAlgorithm`.
2. **Strict uniqueness on $((2 - \sqrt{2})/2, (3 - \sqrt{5})/2)$**: `ProbabilityTheory.isPTAAt_of_binomExpectedCost_le` and `ProbabilityTheory.isPTA_of_binomExpectedCost_eq`.
3. **Counterexamples outside the interval and endpoint ties**: `ProbabilityTheory.tripleFin3`, `ProbabilityTheory.tripleFin3_isNestedAlgorithm`, `ProbabilityTheory.tripleFin3_not_isPTA`, `ProbabilityTheory.binomExpectedCost_tripleFin3`, `ProbabilityTheory.indivTree_fin_two_eq_pta_at_right_endpoint`, `ProbabilityTheory.tripleFin3_eq_pta_at_left_endpoint`, `ProbabilityTheory.pta_optimal_iff_mem_Icc`, and `ProbabilityTheory.pta_unique_optimal_iff_mem_Ioo`.
4. **Measure-theoretic BTA optimality and uniqueness lifts**: `ProbabilityTheory.integral_cost_of_isPTA`, `ProbabilityTheory.integral_cost_pta_le_of_isNestedAlgorithm`, `ProbabilityTheory.integral_cost_ptaTree_le_of_isNestedAlgorithm`, `ProbabilityTheory.isPTA_of_integral_cost_eq`, `ProbabilityTheory.integral_cost_pta_optimal_iff_mem_Icc`, and `ProbabilityTheory.integral_cost_pta_unique_optimal_iff_mem_Ioo`.

**Main declarations**

- `ProbabilityTheory.ptaExpectedCost_le_binomExpectedCost_of_isNestedAlgorithm`, `ProbabilityTheory.binomExpectedCost_pta_le_of_isNestedAlgorithm`, `ProbabilityTheory.binomExpectedCost_ptaTree_le_of_isNestedAlgorithm`
- `ProbabilityTheory.isPTAAt_of_binomExpectedCost_le`, `ProbabilityTheory.isPTA_of_binomExpectedCost_eq`
- `ProbabilityTheory.tripleFin3`, `ProbabilityTheory.tripleFin3_isNestedAlgorithm`, `ProbabilityTheory.tripleFin3_not_isPTA`, `ProbabilityTheory.binomExpectedCost_tripleFin3`, `ProbabilityTheory.indivTree_fin_two_eq_pta_at_right_endpoint`, `ProbabilityTheory.tripleFin3_eq_pta_at_left_endpoint`, `ProbabilityTheory.pta_optimal_iff_mem_Icc`, `ProbabilityTheory.pta_unique_optimal_iff_mem_Ioo`
- `ProbabilityTheory.integral_cost_of_isPTA`, `ProbabilityTheory.integral_cost_pta_le_of_isNestedAlgorithm`, `ProbabilityTheory.integral_cost_ptaTree_le_of_isNestedAlgorithm`, `ProbabilityTheory.isPTA_of_integral_cost_eq`, `ProbabilityTheory.integral_cost_pta_optimal_iff_mem_Icc`, `ProbabilityTheory.integral_cost_pta_unique_optimal_iff_mem_Ioo`

**Literature-linked results**

- *theorem, close match* — Yao-Hwang optimality and strict uniqueness of the Pairwise Testing Algorithm among all nested adaptive group-testing algorithms iff the infection prevalence lies in [(3 - sqrt 5)/2, 1/2] (respectively its open interior). (19 declarations; Yao & Hwang 1990)

**Sources**: [Yao & Hwang 1990](https://doi.org/10.1016/0378-3758(90)90039-w), *On optimal nested group testing algorithms*; [Du & Hwang 2000](https://doi.org/10.1142/4252), *Combinatorial Group Testing and Its Applications*


### Random $d$-Uniform Hypergraphs and Phase Transitions for Adaptive Group Testing

`PaperLib.Probability.GroupTesting.RandomHypergraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GroupTesting/RandomHypergraph.lean) · 31 public theorems · 1 definitions · 1,338 lines

This module develops the finite binomial random $d$-uniform hypergraph model $G_r(n, d)$ on `Fin n`, phase transitions for its expected edge count, dense-clique and sparse-regime bounds, and averaged dense lower bounds, using only standard Lean axioms:

1. **Random $d$-uniform hypergraph $G_r(n, d)$**: `ProbabilityTheory.randomUniformHypergraphPMF`, `ProbabilityTheory.expected_card_randomUniformHypergraph`, `ProbabilityTheory.randomUniformHypergraph_disjoint_avoid_prob`, `ProbabilityTheory.randomUniformHypergraph_subset_prob`.
2. **Binomial bounds and expected edge-count phase transition**: `ProbabilityTheory.pow_div_le_choose`, `ProbabilityTheory.choose_le_exp_pow`, `ProbabilityTheory.expected_card_randomUniformHypergraph_ge_of_r_ge`, `ProbabilityTheory.expected_card_randomUniformHypergraph_le_of_r_le`, `ProbabilityTheory.expected_card_randomUniformHypergraph_linear_counterexample`, `ProbabilityTheory.tendsto_expected_card_randomUniformHypergraph_linear_counterexample`, `ProbabilityTheory.expected_card_randomUniformHypergraph_linear_le_of_ratio_le`, `ProbabilityTheory.expected_card_randomUniformHypergraph_linear_le_of_alpha_le`, `ProbabilityTheory.prob_nonempty_randomUniformHypergraph_le_expected_card`, `ProbabilityTheory.tendsto_prob_nonempty_randomUniformHypergraph_linear_zero`.
3. **Dense and sparse regimes of $G_r(n, d)$**: `ProbabilityTheory.dense_randomHypergraph_exists_clique_prob`, `ProbabilityTheory.dense_randomHypergraph_expected_lower_bound`, `ProbabilityTheory.dense_randomHypergraph_randomized_expected_lower_bound`, `ProbabilityTheory.sparse_randomHypergraph_fixed_subset_choose_prob`, `ProbabilityTheory.sparse_randomHypergraph_fixed_subset_prob`, `ProbabilityTheory.exists_subsetEdgeSet_card_le_iff_eq`, `ProbabilityTheory.sparse_randomHypergraph_bad_event_prob`, `ProbabilityTheory.sparse_randomHypergraph_bad_event_prob_of_r_le`, `ProbabilityTheory.sparse_randomHypergraph_mul_bad_event_prob_of_r_le`, `ProbabilityTheory.tendsto_sparse_randomHypergraph_bad_event_bound`, `ProbabilityTheory.tendsto_sparse_randomHypergraph_bad_event_prob_of_ratio_tendsto`, `ProbabilityTheory.exists_randomUniformHypergraph_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`randomUniformHypergraphPMF`, `randomUniformHypergraphPMF_toReal`, `randomUniformHypergraphPMF_support_subset`, `randomUniformHypergraphPMF_support_eq`, `expected_card_randomUniformHypergraph`, `randomUniformHypergraph_disjoint_avoid_prob`, `randomUniformHypergraph_subset_prob`, `pow_div_le_choose`, `choose_le_exp_pow`, `expected_card_randomUniformHypergraph_ge_of_r_ge`, `expected_card_randomUniformHypergraph_le_of_r_le`, `expected_card_randomUniformHypergraph_linear_counterexample`, `tendsto_expected_card_randomUniformHypergraph_linear_counterexample`, `expected_card_randomUniformHypergraph_linear_le_of_ratio_le`, `expected_card_randomUniformHypergraph_linear_le_of_alpha_le`, `prob_nonempty_randomUniformHypergraph_le_expected_card`, `tendsto_prob_nonempty_randomUniformHypergraph_linear_zero`, `dense_randomHypergraph_exists_clique_prob`, `dense_randomHypergraph_expected_lower_bound`, `dense_randomHypergraph_randomized_expected_lower_bound`, `sparse_randomHypergraph_fixed_subset_choose_prob`, `sparse_randomHypergraph_fixed_subset_prob`, `sparse_randomHypergraph_bad_event_prob`, `sparse_randomHypergraph_bad_event_prob_of_r_le`, `sparse_randomHypergraph_mul_bad_event_prob_of_r_le`, `tendsto_sparse_randomHypergraph_bad_event_bound`, `tendsto_sparse_randomHypergraph_bad_event_prob_of_ratio_tendsto`, `exists_randomUniformHypergraph_witness`

**Literature-linked results**

- *theorem, close match* — Expected edge-count phase transitions, dense-regime clique adaptive lower bounds, and sparse-regime degree-concentration tail bounds for random d-uniform hypergraph group testing. (31 declarations; Aldridge, Johnson & Scarlett 2019)

**Sources**: [Aldridge, Johnson & Scarlett 2019](https://doi.org/10.1561/0100000099), *Group Testing: An Information Theory Perspective*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*


