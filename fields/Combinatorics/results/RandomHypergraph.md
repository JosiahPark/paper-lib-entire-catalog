# Random Hypergraph

Area `PaperLib.Combinatorics.RandomHypergraph` of DeepMind's PaperLib: 2 modules, 115 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 74 | Matchings and Degree-Conditioned Uniform Random Hypergraphs |
| `Binomial` | 41 | Binomial (Erdős–Rényi) Random Uniform Hypergraphs and Power-Form Chernoff Bounds |

### Matchings and Degree-Conditioned Uniform Random Hypergraphs

`PaperLib.Combinatorics.RandomHypergraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomHypergraph/Basic.lean) · 74 public theorems · 9 definitions · 1,019 lines

Flags: 2 formalization caveats

Theory (under standard Lean axioms) of matchings, perfect-matching enumeration, and vertex-wise degree-conditioned uniform `m`-edge `r`-uniform random hypergraphs on `TauCeti.UniformHypergraph`.

**Main declarations**

- `TauCeti.UniformHypergraph.IsMatching`, `IsPerfectMatching`, `perfectMatchings`, `perfectMatchingCount`, `isMatching_map_mapEquiv_iff`, `isPerfectMatching_map_mapEquiv_iff`, `perfectMatchingCount_mapEquiv`, `complete_perfectMatchingCount_mul_eq_factorial`
- `TauCeti.UniformHypergraph.mEdgeFinset`, `uniformProb`, `uniformCondProb`, `uniformCondProb_false`, `uniformCondProb_true_of_pos`, `MinDegreeAtLeast`, `minDegreeAtLeast_mapEquiv_iff`, `shamirTargetBound`
- `TauCeti.UniformHypergraph.exists_mem_mEdgeFinset_forall_div_le_degree`, `uniformProb_minDegreeAtLeast_pos`, `uniformProb_minDegreeAtLeast_eq_zero_of_sum_gt`, `uniformCondProb_one_card_perfectMatchingCount_eq_one`, `exists_circulant_two_mem_mEdgeFinset`, `not_conditioned_shamir_bound_without_dvd`

**Literature-linked results**

- *theorem, close match* — Establishes basic cardinality, divisibility, relabeling invariance, and probability inequalities for uniform hypergraph matchings and fixed-edge random hypergraph ensembles. (74 declarations; Johansson, Kahn & Vu 2008; Schmidt & Shamir 1983; Rödl, Ruciński & Szemerédi 2009)

**Sources**: [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Johansson, Kahn & Vu 2008](https://doi.org/10.1002/rsa.20224), *Factors in random graphs*; [Schmidt & Shamir 1983](https://doi.org/10.1016/0012-365x(83)90044-4), *A threshold for perfect matchings in random d-pure hypergraphs*; [Rödl, Ruciński & Szemerédi 2009](https://doi.org/10.1016/j.jcta.2008.10.002), *Perfect matchings in large uniform hypergraphs with large minimum collective degree*


### Binomial (Erdős–Rényi) Random Uniform Hypergraphs and Power-Form Chernoff Bounds

`PaperLib.Combinatorics.RandomHypergraph.Binomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RandomHypergraph/Binomial.lean) · 41 public theorems · 5 definitions · 846 lines

This module constructs the canonical measurable structure on `TauCeti.UniformHypergraph r V`, the binomial (Erdős–Rényi) random `r`-uniform hypergraph probability measure `TauCeti.UniformHypergraph.binomialRandomMeasure r V p` on any finite vertex type `V`, and power-form multiplicative Chernoff inequalities:

1. **Measurable structure and edge-set constructor**: `TauCeti.UniformHypergraph.instMeasurableSpaceUniformHypergraph` (induced by hyperedge membership `e ∈ H.edges`), `TauCeti.UniformHypergraph.instMeasurableSingletonClassUniformHypergraph` on countable vertex types, `TauCeti.UniformHypergraph.ofEdgeSet`, and measurable equivalence relabellings `TauCeti.UniformHypergraph.measurableEquivCongr`.
2. **Binomial random `r`-uniform hypergraph measure**: `TauCeti.UniformHypergraph.binomialRandomMeasure r V p` defined as the pushforward of `ProbabilityTheory.setBernoulli {e : Finset V | e.card = r} p` along `ofEdgeSet r V`, boundary Dirac laws at `p = 0`, `p = 1`, and `Fintype.card V < r`, exact two-sided and one-sided cylinder probabilities, singleton masses, and injective vertex-embedding pullback functoriality along `TauCeti.UniformHypergraph.comapEmbedding`.
3. **Edge-indicator independence, disjoint-block independence, and binomial edge counts**: mutual independence (`ProbabilityTheory.iIndepFun`) of hyperedge indicators `e ∈ H.edges`, disjoint-block independence via `TauCeti.Probability.blockSigma`, exact `Bin(#S, p)` laws and expectations for `#(H.edges ∩ S)` and `#H.edges`, and power-form multiplicative Chernoff bounds `(exp 1 * μ₀ / t) ^ t` for independent `[0, 1]` sums and binomial variables.

**Main declarations**

- `TauCeti.UniformHypergraph.instMeasurableSpaceUniformHypergraph`, `TauCeti.UniformHypergraph.measurable_iff_mem_edges`, `TauCeti.UniformHypergraph.measurable_mem_edges`, `TauCeti.UniformHypergraph.instMeasurableSingletonClassUniformHypergraph`, `TauCeti.UniformHypergraph.ofEdgeSet`, `TauCeti.UniformHypergraph.measurable_ofEdgeSet`, `TauCeti.UniformHypergraph.measurableEquivCongr`: measurable structure on `UniformHypergraph r V`.
- `TauCeti.UniformHypergraph.binomialRandomMeasure`, `TauCeti.UniformHypergraph.binomialRandomMeasure_zero`, `TauCeti.UniformHypergraph.binomialRandomMeasure_one`, `TauCeti.UniformHypergraph.binomialRandomMeasure_of_card_lt`, `TauCeti.UniformHypergraph.binomialRandomMeasure_subset_inter_disjoint`, `TauCeti.UniformHypergraph.binomialRandomMeasure_real_subset_inter_disjoint`, `TauCeti.UniformHypergraph.binomialRandomMeasure_real_subset`, `TauCeti.UniformHypergraph.binomialRandomMeasure_real_disjoint`, `TauCeti.UniformHypergraph.binomialRandomMeasure_real_mem_edge`, `TauCeti.UniformHypergraph.binomialRandomMeasure_real_singleton`, `TauCeti.UniformHypergraph.comapEmbedding`, `TauCeti.UniformHypergraph.mapEmbedding`, `TauCeti.UniformHypergraph.map_comapEmbedding_binomialRandomMeasure`: binomial random hypergraph measure, cylinder laws, and injective pullback functoriality.
- `TauCeti.UniformHypergraph.iIndepFun_mem_edges_binomialRandomMeasure`, `TauCeti.UniformHypergraph.iIndepFun_edges_inter_binomialRandomMeasure`, `TauCeti.UniformHypergraph.iIndepFun_induce_binomialRandomMeasure`, `TauCeti.UniformHypergraph.hasLaw_card_edges_inter_binomialRandomMeasure`, `TauCeti.UniformHypergraph.hasLaw_card_edges_binomialRandomMeasure`, `TauCeti.UniformHypergraph.integral_card_edges_inter_binomialRandomMeasure`, `TauCeti.UniformHypergraph.integral_card_edges_binomialRandomMeasure`: independence and binomial edge-count laws.
- `ProbabilityTheory.iIndepFun.measureReal_sum_ge_le_rpow_of_sum_integral_le`, `ProbabilityTheory.measureReal_ge_le_rpow_of_hasLaw_binomial`, `ProbabilityTheory.measureReal_gt_le_rpow_of_hasLaw_binomial`: power-form multiplicative Chernoff inequalities.

**Literature-linked results**

- *theorem, close match* — Proves measurability, pushforward invariance under vertex equivalences, and conditional slice identities linking binomial random hypergraphs to fixed-edge uniform ensembles. (41 declarations; Johansson, Kahn & Vu 2008; Schmidt & Shamir 1983)

**Sources**: [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Johansson, Kahn & Vu 2008](https://doi.org/10.1002/rsa.20224), *Factors in random graphs*; [Schmidt & Shamir 1983](https://doi.org/10.1016/0012-365x(83)90044-4), *A threshold for perfect matchings in random d-pure hypergraphs*


