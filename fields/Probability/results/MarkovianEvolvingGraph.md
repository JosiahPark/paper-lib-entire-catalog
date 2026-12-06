# Markovian Evolving Graph

Area `PaperLib.Probability.MarkovianEvolvingGraph` of DeepMind's PaperLib: 9 modules, 164 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinomialExpansion` | 12 | Binomial External Neighborhood Laws and Two-Regime Vertex Expansion in `G(V, p)` |
| `CellExpansion` | 22 | Cell-Partition Density Concentration and Two-Regime Geometric Node Expansion |
| `EdgeMarkovian` | 5 | Harmonic Sum Estimation and Stationary Edge-Markovian Flooding Time Bounds |
| `EdgeMarkovianKernel` | 18 | Edge-Markovian Evolving Graph Kernels, Detailed Balance, and Binomial Stationarity |
| `FloodingExpansion` | 17 | Parameterized Vertex Expanders and Multi-Scale Flooding Time Bounds |
| `FloodingProcess` | 31 | Synchronous Flooding Dynamics and Deterministic Propagation Lower Bounds |
| `GeometricMarkovian` | 10 | Harmonic Sum Bounds, Metric-Speed Lower Bounds, and Tight Geometric-MEG Flooding |
| `GridWalk` | 34 | Planar Grid Random Walks, Universal Degree Ratios, and Multi-Walker Stationarity |
| `StationaryFlooding` | 15 | Stationary Markovian Evolving Graphs and High-Probability Flooding Bounds |

### Binomial External Neighborhood Laws and Two-Regime Vertex Expansion in `G(V, p)`

`PaperLib.Probability.MarkovianEvolvingGraph.BinomialExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianEvolvingGraph/BinomialExpansion.lean) · 12 public theorems · 2 definitions · 803 lines

This module establishes the exact binomial distribution of external vertex neighborhoods in `G(V, p)` and proves high-probability two-regime node expansion above the connectivity threshold:

1. **Exact binomial law of external neighborhoods (`SimpleGraph.externalNeighborProb`, `SimpleGraph.hasLaw_card_externalNeighborFinset_binomialRandom`)**: for any `I : Finset V`, `G ↦ (G.externalNeighborFinset I).card` under `G(V, p)` has exact distribution `Bin(Fintype.card V - I.card, 1 - (1 - p) ^ I.card)` and expectation `(Fintype.card V - I.card) * (1 - (1 - p) ^ I.card)`.
2. **Two-regime node expansion of `G(V, p)` (`SimpleGraph.edgeExpansionRate`, `SimpleGraph.binomialRandom_real_forall_isNodeExpander_ge`)**: when `2 ≤ |V|` and `256 * log |V| / |V| ≤ p`, `G(V, p)` is simultaneously an `(m, edgeExpansionRate |V| p m)`-node expander for all `1 ≤ m ≤ |V| / 2` with probability at least `1 - 1 / |V| ^ 4`, and its stationary realization along `edgeMarkovianKernel V p q` inherits the same expansion bound at every step `t`.

**Main declarations**

- `SimpleGraph.externalNeighborProb`, `SimpleGraph.binomialRandom_real_disjoint_externalNeighborFinset`, `SimpleGraph.hasLaw_card_externalNeighborFinset_binomialRandom`, `SimpleGraph.integral_card_externalNeighborFinset_binomialRandom`, `SimpleGraph.binomialRandom_real_maxDegree_tail_le`, `SimpleGraph.externalNeighborProb_nontrivial_witness`.
- `SimpleGraph.edgeExpansionRate`, `SimpleGraph.edgeExpansionRate_pos`, `SimpleGraph.edgeExpansionRate_anti`, `SimpleGraph.binomialRandom_real_forall_isNodeExpander_ge`, `SimpleGraph.binomialRandom_real_isNodeExpander_ge`, `SimpleGraph.edgeMarkovian_stationary_forall_isNodeExpander_ge`.

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Erdös & Rényi 2011](https://doi.org/10.1515/9781400841356.38), *On the evolution of random graphs*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Cell-Partition Density Concentration and Two-Regime Geometric Node Expansion

`PaperLib.Probability.MarkovianEvolvingGraph.CellExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianEvolvingGraph/CellExpansion.lean) · 22 public theorems · 9 definitions · 1,219 lines

This module develops the discrete `M × M` cell-partition method on `GridPoint K` and establishes high-probability two-regime vertex expansion for random geometric snapshots under the stationary product walker law `walkersStationary`:

1. **Discrete `M × M` cell partition and cell adjacency (`SimpleGraph.gridCell1D`, `SimpleGraph.gridCell`, `SimpleGraph.cellFinset`, `SimpleGraph.CellAdj`)**: partitions `Fin (K + 1) × Fin (K + 1)` into `M × M` congruent integer cells with uniform cardinality ratio `[(K + 1)^2 / (4 M^2), 4 (K + 1)^2 / M^2]` when `2 * M ≤ K + 1`, and proves that points in `l₁`-adjacent (or identical) cells lie at Euclidean distance at most `R` whenever `3 * ((K + 1) * ε) ≤ M * R`.
2. **Stationary cell occupancy concentration (`SimpleGraph.IsBalancedCellConfig`, `SimpleGraph.walkersStationary_real_isBalancedCellConfig_ge`)**: combines the universal `16`-factor stationary grid uniformity bound with multiplicative Chernoff bounds to prove that every cell simultaneously contains between `|V| / (128 M^2)` and `128 |V| / M^2` walkers with probability at least `1 - 1 / |V| ^ 3`.
3. **Deterministic and stationary two-regime geometric expansion (`SimpleGraph.isNodeExpander_small_of_isBalancedCellConfig`, `SimpleGraph.isNodeExpander_large_of_isBalancedCellConfig`, `SimpleGraph.geomExpansionRate`, `SimpleGraph.walkersStationary_real_forall_isNodeExpander_ge`, `SimpleGraph.walkersStationary_real_unitDensity_isNodeExpander_ge`)**: proves local clique-like `O(1 / m)` expansion for small subsets via same-cell neighbors and `O(1 / √m)` perimeter expansion for large subsets via black/white/gray row-column analysis on `M × M` cells, yielding stationary expansion for arbitrary density `δ > 0` and unit density `δ = 1`.

**Main declarations**

- `SimpleGraph.gridCell1D`, `SimpleGraph.gridCell`, `SimpleGraph.cell1DFinset`, `SimpleGraph.cellFinset`, `SimpleGraph.card_cellFinset_bounds`, `SimpleGraph.CellAdj`, `SimpleGraph.dist_gridEmbed_le_of_cellAdj`, `SimpleGraph.geometricSnapshot_adj_of_cellAdj`.
- `SimpleGraph.cellVertices`, `SimpleGraph.IsBalancedCellConfig`, `SimpleGraph.gridMoveStationary_real_cellFinset_bounds`, `SimpleGraph.walkersStationary_real_isBalancedCellConfig_ge`.
- `SimpleGraph.isNodeExpander_small_of_isBalancedCellConfig`, `SimpleGraph.isNodeExpander_large_of_isBalancedCellConfig`, `SimpleGraph.geomCellCount`, `SimpleGraph.geomCellCount_def`, `SimpleGraph.geomExpansionRate`, `SimpleGraph.geomExpansionRate_pos`, `SimpleGraph.geomExpansionRate_anti`, `SimpleGraph.walkersStationary_real_forall_isNodeExpander_ge`, `SimpleGraph.walkersStationary_real_unitDensity_isNodeExpander_ge`, `SimpleGraph.cellExpansion_nontrivial_witness`.

**Sources**: [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [Gilbert 1961](https://doi.org/10.1137/0109045), *Random Plane Networks*; [Peres, Sinclair, Sousi & Stauffer 2012](https://doi.org/10.1007/s00440-012-0428-1), *Mobile geometric graphs: detection, coverage and percolation*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Harmonic Sum Estimation and Stationary Edge-Markovian Flooding Time Bounds

`PaperLib.Probability.MarkovianEvolvingGraph.EdgeMarkovian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianEvolvingGraph/EdgeMarkovian.lean) · 5 public theorems · 0 definitions · 691 lines

This module proves the three-regime harmonic sum estimate for `SimpleGraph.edgeExpansionRate` and derives high-probability upper, lower, and tight two-sided concentration bounds on synchronous flooding completion time in stationary edge-Markovian evolving graphs:

1. **Three-regime harmonic expansion sum bound (`SimpleGraph.harmonicExpansionSum_edgeExpansionRate_le`)**: splitting `1 ≤ i ≤ n / 2` at `⌊1 / p⌋₊` and `n / 1024` yields `O(log n / log (n * p) + log (log (n * p)))`.
2. **Upper, lower, and tight flooding bounds (`SimpleGraph.exists_edgeMarkovian_floodingTime_upper`, `SimpleGraph.edgeMarkovian_floodingTime_lower`, `SimpleGraph.exists_edgeMarkovian_floodingTime_tight`)**: stationary node expansion yields high-probability upper bounds, maximum-degree concentration yields `Ω(log |V| / log (|V| p̂))` lower bounds, and `p̂ ≤ |V| ^ (1 / log log |V|) / |V|` yields simultaneous two-sided `Θ(log |V| / log (|V| p̂))` concentration with probability at least `1 - 1 / |V|`.

**Main declarations**

- `SimpleGraph.harmonicExpansionSum_edgeExpansionRate_le`, `SimpleGraph.exists_edgeMarkovian_floodingTime_upper`, `SimpleGraph.edgeMarkovian_floodingTime_lower`, `SimpleGraph.exists_edgeMarkovian_floodingTime_tight`.
- `SimpleGraph.edgeMarkovian_flooding_nontrivial_witness`: concrete `[Nontrivial]` witness.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Clementi, Macci, Monti et al. 2008](https://doi.org/10.1145/1400751.1400781), *Flooding time in edge-Markovian dynamic graphs*; [Pittel 1987](https://doi.org/10.1137/0147013), *On Spreading a Rumor*


### Edge-Markovian Evolving Graph Kernels, Detailed Balance, and Binomial Stationarity

`PaperLib.Probability.MarkovianEvolvingGraph.EdgeMarkovianKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianEvolvingGraph/EdgeMarkovianKernel.lean) · 18 public theorems · 11 definitions · 418 lines

This module constructs the edge-Markovian evolving graph Markov kernel on `SimpleGraph V` for any finite vertex type `V`, parameterized by edge birth rate `p : unitInterval` and edge death rate `q : unitInterval`:

1. **Two-state edge birth-death weights and stationary density (`SimpleGraph.edgeStationaryProb`, `SimpleGraph.twoStateEdgeWeight`)**: absent edges appear with probability `p`, present edges disappear with probability `q`, and when `0 < p + q` the unique stationary edge density is `p̂ = p / (p + q)`.
2. **Graph-level Markov kernel (`SimpleGraph.edgeMarkovianKernel`)**: independent product of the two-state birth-death transition weights over all off-diagonal unordered vertex pairs `OffDiagSym2 V`.
3. **Detailed balance, binomial stationarity, and ergodic uniqueness**: `edgeMarkovianKernel V p q` satisfies detailed balance (`Kernel.IsReversible`) and stationarity (`Kernel.Invariant`) with respect to the binomial random graph `G(V, edgeStationaryProb p q)` for all `p, q ∈ [0, 1]`. When `0 < p < 1` and `0 < q < 1`, every graph pair has strictly positive 1-step transition mass, making `edgeMarkovianKernel V p q` irreducible and aperiodic with unique stationary distribution `G(V, edgeStationaryProb p q)`. At `q = σ p`, `edgeMarkovianKernel V p (σ p)` specializes identically to dynamic i.i.d. `G(V, p)` sampling.

**Main declarations**

- `SimpleGraph.OffDiagSym2`, `SimpleGraph.graphBoolEquiv`.
- `SimpleGraph.edgeStationaryProb`, `SimpleGraph.coe_edgeStationaryProb_of_pos`, `SimpleGraph.edgeStationaryProb_symm`.
- `SimpleGraph.twoStateEdgeWeight`, `SimpleGraph.edgeMarkovianWeight`, `SimpleGraph.edgeMarkovianPMF`, `SimpleGraph.edgeMarkovianKernel`.
- `SimpleGraph.isReversible_edgeMarkovianKernel`, `SimpleGraph.invariant_edgeMarkovianKernel`, `SimpleGraph.edgeMarkovianKernel_symm_apply`, `SimpleGraph.isIrreducible_edgeMarkovianKernel`, `SimpleGraph.isAperiodic_edgeMarkovianKernel`, `SimpleGraph.eq_binomialRandom_of_invariant_edgeMarkovianKernel`.
- `SimpleGraph.edgeMarkovianKernel_nontrivial_witness`: concrete `[Nontrivial]` positive witness.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Clementi, Macci, Monti et al. 2008](https://doi.org/10.1145/1400751.1400781), *Flooding time in edge-Markovian dynamic graphs*; [Erdös & Rényi 2011](https://doi.org/10.1515/9781400841356.38), *On the evolution of random graphs*


### Parameterized Vertex Expanders and Multi-Scale Flooding Time Bounds

`PaperLib.Probability.MarkovianEvolvingGraph.FloodingExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianEvolvingGraph/FloodingExpansion.lean) · 17 public theorems · 4 definitions · 924 lines

This module defines parameterized `(h, k)`-vertex expanders on finite simple graphs and proves explicit finite-horizon flooding-time upper bounds via a piecewise-logarithmic forward/backward potential argument:

1. **Parameterized `(h, k)`-node expanders (`SimpleGraph.IsNodeExpander`)**: every vertex subset `I` with `|I| ≤ h` satisfies `|N_G(I)| ≥ k * |I|`.
2. **Multi-scale and harmonic potential sums (`SimpleGraph.expansionTimeSum`, `SimpleGraph.harmonicExpansionSum`)**: forward expansion up to size `|V| / 2` and backward contraction of the uninformed set from step `2 * ⌊Σ⌋₊ + 4` yield universal bounds `floodingTime G ≤ 2 * ⌊Σ⌋₊ + 4` for all nonempty `V`, pure multiplicative `14 * Σ` bounds when `3 ≤ Fintype.card V`, and unit-step harmonic `22 * H` bounds when `2 ≤ Fintype.card V`, inspecting `G t` only for `t < Fintype.card V - 1`.

**Main declarations**

- `SimpleGraph.IsNodeExpander`, `SimpleGraph.expansionTimeSum`, `SimpleGraph.harmonicExpansionSum`.
- `SimpleGraph.isNodeExpander_top`, `SimpleGraph.not_isNodeExpander_bot_of_nontrivial`: concrete positive and negative `[Nontrivial]` witnesses.
- `SimpleGraph.floodingTime_le_card_sub_one_of_isNodeExpander`, `SimpleGraph.floodingTime_le_two_mul_floor_expansionTimeSum_add_four`, `SimpleGraph.one_third_le_expansionTimeSum_of_three_le_card`, `SimpleGraph.exists_floodingTime_le_mul_expansionTimeSum`, `SimpleGraph.exists_floodingTime_le_mul_harmonicExpansionSum`.

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*; [Clementi, Macci, Monti et al. 2008](https://doi.org/10.1145/1400751.1400781), *Flooding time in edge-Markovian dynamic graphs*; [Pittel 1987](https://doi.org/10.1137/0147013), *On Spreading a Rumor*


### Synchronous Flooding Dynamics and Deterministic Propagation Lower Bounds

`PaperLib.Probability.MarkovianEvolvingGraph.FloodingProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianEvolvingGraph/FloodingProcess.lean) · 31 public theorems · 4 definitions · 467 lines

This module defines synchronous information-flooding dynamics on evolving simple graph sequences `G : ℕ → SimpleGraph V` over a finite vertex type `V`, together with completion times in `ℕ∞` and deterministic degree-growth and metric-propagation lower bounds:

1. **Flooding process and `ℕ∞` completion times (`SimpleGraph.floodingInformed`, `SimpleGraph.floodingUninformed`, `SimpleGraph.sourceFloodingTime`, `SimpleGraph.floodingTime`)**: starting from a source vertex `s : V`, step `t` updates the informed set via `I_{t+1} = I_t ∪ (G t).externalNeighborFinset I_t`. Completion times are valued in `ℕ∞` so disconnected graph sequences evaluate to `⊤` rather than defaulting to `0`.
2. **Maximum-degree and metric-propagation lower bounds**: bounded maximum degree `(G t).maxDegree ≤ D` caps `|I_t| ≤ (1 + D)^t`, while bounded vertex displacement `≤ r` and transmission range `≤ R` in a pseudometric space cap `Dist.dist (pos 0 s) (pos t w) ≤ (R + r) * t` for all `w ∈ I_t`.

**Main declarations**

- `SimpleGraph.floodingInformed`, `SimpleGraph.floodingUninformed`, `SimpleGraph.sourceFloodingTime`, `SimpleGraph.floodingTime`.
- `SimpleGraph.floodingTime_bot_of_nontrivial`, `SimpleGraph.floodingTime_top_of_nontrivial`: concrete divergent and unit-time `[Nontrivial]` witnesses.
- `SimpleGraph.card_externalNeighborFinset_le_mul_maxDegree`, `SimpleGraph.card_floodingInformed_le_pow_maxDegree`, `SimpleGraph.lt_floodingTime_of_maxDegree_le`.
- `SimpleGraph.dist_floodingInformed_le`, `SimpleGraph.lt_floodingTime_of_dist_gt`.

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Clementi, Macci, Monti et al. 2008](https://doi.org/10.1145/1400751.1400781), *Flooding time in edge-Markovian dynamic graphs*; [Pittel 1987](https://doi.org/10.1137/0147013), *On Spreading a Rumor*


### Harmonic Sum Bounds, Metric-Speed Lower Bounds, and Tight Geometric-MEG Flooding

`PaperLib.Probability.MarkovianEvolvingGraph.GeometricMarkovian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianEvolvingGraph/GeometricMarkovian.lean) · 10 public theorems · 0 definitions · 1,051 lines

This module combines the two-regime geometric node-expansion theorem on `GridPoint K` with the stationary expansion-sum method and metric-propagation lower bounds to establish tight high-probability bounds on synchronous flooding completion time in stationary geometric Markovian evolving graphs:

1. **Two-regime geometric harmonic sum bound (`SimpleGraph.harmonicExpansionSum_geomExpansionRate_le`)**: splitting `1 ≤ i ≤ n / 2` across the clique-like `O(1 / i)` regime and the perimeter `O(1 / √i)` regime bounds `harmonicExpansionSum (geomExpansionRate δ R) (n / 2)` by `O(√(n / δ) / R + log (log (√δ * R)))`.
2. **Stationary Geometric-MEG flooding upper, lower, and tight concentration bounds (`SimpleGraph.exists_geometricMarkovian_floodingTime_upper`, `SimpleGraph.geometricMarkovian_floodingTime_lower`, `SimpleGraph.exists_geometricMarkovian_floodingTime_tight`)**: proves high-probability upper bounds `O(√(|V| / δ) / R + log (log (√δ * R)))`, metric-speed lower bounds `Ω(√(|V| / δ) / (R + r))`, and simultaneous two-sided `Θ(√(|V| / δ) / R)` concentration when `r = O(R)` and `R * log (log (√δ * R)) = O(√(|V| / δ))`, together with unit-density (`δ = 1`) specializations on `[0, √|V|]^2`.

**Main declarations**

- `SimpleGraph.harmonicExpansionSum_geomExpansionRate_le`, `SimpleGraph.exists_geometricMarkovian_floodingTime_upper`, `SimpleGraph.exists_unitGeometricMarkovian_floodingTime_upper`.
- `SimpleGraph.markovChainLaw_walkersKernel_real_dist_le`, `SimpleGraph.walkersStationary_real_exists_dist_gt`, `SimpleGraph.geometricMarkovian_floodingTime_lower`, `SimpleGraph.unitGeometricMarkovian_floodingTime_lower`.
- `SimpleGraph.exists_geometricMarkovian_floodingTime_tight`, `SimpleGraph.exists_unitGeometricMarkovian_floodingTime_tight`, `SimpleGraph.geometricMarkovian_flooding_nontrivial_witness`.

**Sources**: [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Peres, Sinclair, Sousi & Stauffer 2012](https://doi.org/10.1007/s00440-012-0428-1), *Mobile geometric graphs: detection, coverage and percolation*; [Clementi, Macci, Monti et al. 2008](https://doi.org/10.1145/1400751.1400781), *Flooding time in edge-Markovian dynamic graphs*


### Planar Grid Random Walks, Universal Degree Ratios, and Multi-Walker Stationarity

`PaperLib.Probability.MarkovianEvolvingGraph.GridWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianEvolvingGraph/GridWalk.lean) · 34 public theorems · 18 definitions · 791 lines

Flags: 1 formalization caveat

This module constructs discrete random-walk dynamics on bounded planar grids `GridPoint K = Fin (K + 1) × Fin (K + 1)` embedded in `EuclideanSpace ℝ (Fin 2)` with spacing `ε`, establishes universal `[1 / 16, 16]` degree-ratio and stationary-density bounds across all `K`, `ε`, and `r ≥ 0`, and lifts detailed balance, stationarity, and ergodic uniqueness to `V`-indexed independent walker ensembles:

1. **Grid move neighborhoods and universal 16-ratio (`SimpleGraph.GridPoint`, `SimpleGraph.gridEmbed`, `SimpleGraph.moveBall`, `SimpleGraph.card_moveBall_le_sixteen_mul`)**: 2D half-step coordinate folding proves `|Γ(y)| ≤ 16 |Γ(x)|` unconditionally for all `K : ℕ`, `ε : ℝ`, `r ≥ 0`, and `x, y : GridPoint K`, bounding every stationary atom `π(x)` within factor `16` of the uniform grid law `1 / (K + 1) ^ 2`.
2. **Single- and multi-walker reversible kernels (`SimpleGraph.gridMoveKernel`, `SimpleGraph.gridMoveStationary`, `SimpleGraph.walkersKernel`, `SimpleGraph.walkersStationary`)**: detailed balance (`Kernel.IsReversible`) and stationarity (`Kernel.Invariant`) hold for all `r ≥ 0`; when `0 < ε` and `ε ≤ r`, nearest-neighbor grid connectivity and self-loops yield irreducibility, aperiodicity, and unique stationarity, while for `0 ≤ r < ε` and `1 ≤ K` the move kernel reduces to `Kernel.id` with multiple stationary laws.

**Main declarations**

- `SimpleGraph.GridPoint`, `SimpleGraph.gridEmbed`, `SimpleGraph.sq_dist_gridEmbed`.
- `SimpleGraph.moveBall`, `SimpleGraph.moveNeighbors`, `SimpleGraph.card_moveBall_le_sixteen_mul`.
- `SimpleGraph.gridMoveKernel`, `SimpleGraph.gridMoveStationary`, `SimpleGraph.isReversible_gridMoveKernel`, `SimpleGraph.invariant_gridMoveKernel`, `SimpleGraph.gridMoveStationary_real_singleton_bounds`.
- `SimpleGraph.walkersKernel`, `SimpleGraph.walkersStationary`, `SimpleGraph.isReversible_walkersKernel`, `SimpleGraph.invariant_walkersKernel`, `SimpleGraph.eq_walkersStationary_of_invariant`, `SimpleGraph.exists_ne_walkersStationary_invariant_of_lt`, `SimpleGraph.geometricSnapshot`.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Penrose 2003](https://doi.org/10.1093/acprof:oso/9780198506263.001.0001), *Random Geometric Graphs*; [Peres, Sinclair, Sousi & Stauffer 2012](https://doi.org/10.1007/s00440-012-0428-1), *Mobile geometric graphs: detection, coverage and percolation*; [Gilbert 1961](https://doi.org/10.1137/0109045), *Random Plane Networks*


### Stationary Markovian Evolving Graphs and High-Probability Flooding Bounds

`PaperLib.Probability.MarkovianEvolvingGraph.StationaryFlooding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovianEvolvingGraph/StationaryFlooding.lean) · 15 public theorems · 1 definitions · 556 lines

This module couples homogeneous stationary Markov chains `(ν, κ)` (observed via a measurable graph projection `f : α → SimpleGraph V`, including `id` when `α = SimpleGraph V`) with multi-scale vertex-expansion bounds on synchronous flooding completion time:

1. **Path-space measurability of flooding observables**: on a finite vertex set `V`, cylinder factorization through `Fin T → SimpleGraph V` yields measurability of `SimpleGraph.sourceFloodingTime` and `SimpleGraph.floodingTime` along any measurable projection `f : α → SimpleGraph V`.
2. **Stationary finite-horizon intersection bounds**: if `κ.Invariant ν` holds for a probability measure `ν`, then every time-`t` marginal of `markovChainLaw ν κ` equals `ν`, and any measurable state event `A` holds over all steps `t < m` with probability at least `1 - m * (1 - ν.real A)`.
3. **High-probability flooding upper bounds on stationary Markovian evolving graphs**: combining the `(Fintype.card V - 1)`-horizon deterministic expansion theorems with stationary marginals yields explicit `(2 * ⌊Σ⌋₊ + 4)`, pure multiplicative `14 * Σ` (`3 ≤ Fintype.card V`), and harmonic `22 * H` (`2 ≤ Fintype.card V`) high-probability bounds on `floodingTime` with zero independence assumptions across time steps.

**Main declarations**

- `SimpleGraph.IsExpanderWithProb`: probabilistic `(h, k)`-node expansion predicate on `Measure (SimpleGraph V)`.
- `SimpleGraph.measurable_sourceFloodingTime_comp`, `SimpleGraph.measurable_floodingTime_comp`, `SimpleGraph.measurableSet_isNodeExpander`.
- `TauCeti.Probability.markovChainLaw_map_proj_eval_of_invariant`, `TauCeti.Probability.markovChainLaw_real_forall_lt_mem_ge`, `TauCeti.Probability.measureReal_inter_ge_one_sub_add`, `TauCeti.Probability.eq_of_invariant_of_isIrreducible_of_isAperiodic`.
- `SimpleGraph.markovChainLaw_real_floodingTime_le_floor_ge`, `SimpleGraph.exists_markovChainLaw_real_floodingTime_le_mul_expansionTimeSum`, `SimpleGraph.exists_markovChainLaw_real_floodingTime_le_mul_harmonicExpansionSum`.
- `SimpleGraph.markovChainLaw_real_floodingTime_top_eq_one`, `SimpleGraph.markovChainLaw_real_floodingTime_bot_eq_top`: concrete `[Nontrivial]` stationary Markovian evolving graph witnesses.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [Clementi, Macci, Monti et al. 2008](https://doi.org/10.1145/1400751.1400781), *Flooding time in edge-Markovian dynamic graphs*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


