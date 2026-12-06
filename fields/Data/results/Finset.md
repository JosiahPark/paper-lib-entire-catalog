# Finset

Area `PaperLib.Data.Finset` of DeepMind's PaperLib: 15 modules, 615 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Colex` | 24 | Colexicographic Well-Orders and Common-Element Invariance |
| `ColoredKnapsack/Basic` | 71 | Colored Knapsack Problem: Core Definitions and Combinatorial Foundations |
| `CountingToolbox/FilterIntervals` | 66 | Finset Counting Toolbox: Ordered Pairs, Monotone Maps, Compositions, and Double Counting |
| `DisjointSet/Basic` | 97 | Disjoint-Set Forests, Fast-Growing Hierarchy, and Exponential Subtree Invariant |
| `DisjointSet/Potential` | 29 | Tarjan--van Leeuwen Potential Function and Amortized Union-Find Bound |
| `ExteriorCoord` | 35 | Coordinate Exterior Multiplication, Interior Contraction, and Canonical Anticommutation |
| `InitialSegmentOrder` | 21 | Initial-Segment Well-Orders |
| `KoszulSign` | 45 | Strictly Increasing Multi-Indices and Koszul Signs |
| `LexRanking` | 24 | Fast Iterative Binomial Evaluation, Symmetric-Difference Order, and Kernel Unranking |
| `MultiIndex` | 69 | Multi-Indices, Factorials, Monomials, and the Vector Binomial Formula |
| `MultiIndexOrder` | 44 | Multi-Index Multinomial Identities, Lexicographic and Graded-Lexicographic Orders |
| `MultiIndexTaylor` | 22 | Multivariate Taylor Polynomial Basis Vectors |
| `OrderedMatching/Basic` | 46 | Ordered Hypergraph Matchings, $r$-Patterns, and $P$-Cliques |
| `PairCounting` | 4 | Finite-Set Difference Bounds, Bounded-Fiber Sums, and Pair Avoidance |
| `SymmDiffFold` | 18 | Iterated Symmetric Difference and Alternating Inclusion–Exclusion |

### Colexicographic Well-Orders and Common-Element Invariance

`PaperLib.Data.Finset.Colex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/Colex.lean) · 24 public theorems · 0 definitions · 373 lines

This module establishes that the colexicographic order `Colex` on finite subsets of a well-ordered type is a well-order, proves maximum monotonicity, the three-way recursive maximum characterization of strict colexicographic inequality, initial-segment lifting to finite subsets, and common-element insertion, removal, and dominance laws in `Colex`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Finset.Colex.instWellFoundedLT`, `Finset.Colex.acc_insert_of_forall_lt`, `Finset.Colex.acc_of_forall_le`, `Finset.Colex.acc_of_forall_lt`: well-foundedness (`WellFoundedLT`) of `Colex (Finset α)` whenever `α` is well-ordered (`LinearOrder α` and `WellFoundedLT α`).
- `Finset.Colex.max'_le_max'_of_toColex_le`, `Finset.Colex.toColex_lt_of_max'_lt`, `Finset.Colex.toColex_lt_iff_erase_max'_lt_of_max'_eq`, `Finset.Colex.toColex_lt_toColex_iff_cases`, `Finset.Colex.toColex_lt_toColex_iff_of_ne`, `Finset.Colex.toColex_erase_max'_lt_singleton`: maximum monotonicity, three-way recursive characterization, and erased-maximum singleton bound.
- `Finset.Colex.subset_of_toColex_le_of_isLowerSet`, `Finset.Colex.isLowerSet_setOf_coe_subset`, `Finset.Colex.isLowerSet_setOf_coe_subset_iff`, `Finset.Colex.toColex_lt_toColex_of_isLowerSet`, `Finset.Colex.toColex_lt_toColex_of_subset_of_not_subset`: lifting lower sets (initial segments) from `α` to `Colex (Finset α)`.
- `Finset.Colex.toColex_lt_toColex_of_exists_mem_sdiff_forall_lt`, `Finset.Colex.toColex_lt_toColex_iff_exists_mem_sdiff_forall_lt`, `Finset.Colex.toColex_insert_lt_toColex_insert_iff_of_notMem`, `Finset.Colex.toColex_insert_lt_toColex_insert_of_notMem_sdiff`, `Finset.Colex.toColex_insert_lt_toColex_insert_of_mem_inter`, `Finset.Colex.toColex_lt_toColex_of_sdiff_singleton_lt`, `Finset.Colex.toColex_erase_lt_toColex_erase_iff_of_mem`: symmetric-difference dominance and common-element insertion and removal laws in `Colex`.
- `Finset.Colex.not_forall_toColex_insert_lt_toColex_insert`, `Finset.Colex.not_forall_toColex_lt_of_sdiff_singleton_lt`, `Finset.Colex.exists_toColex_lt_of_nontrivial`: sharpness counterexamples and nontrivial strict comparison witness.

**Sources**: [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Colored Knapsack Problem: Core Definitions and Combinatorial Foundations

`PaperLib.Data.Finset.ColoredKnapsack.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/ColoredKnapsack/Basic.lean) · 71 public theorems · 17 definitions · 943 lines

This module defines instances, feasibility, alternating-color orderings, critical colors, and optimal solutions for the Colored Knapsack Problem ($\mathrm{ColKP}$) under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.ColoredKnapsack`: an instance of the Colored Knapsack Problem with $n$ items, $m$ colors, positive integer capacity $b$, positive integer weights $w_i$, integer profits $p_i$, and item colors $\kappa_i$.
- `PaperLib.Optimization.ColoredKnapsack.withProfit`, `PaperLib.Optimization.ColoredKnapsack.totalWeight`, `PaperLib.Optimization.ColoredKnapsack.totalProfit`: profit substitution and additive subset weight and profit functionals.
- `PaperLib.Optimization.ColoredKnapsack.colorClass`, `PaperLib.Optimization.ColoredKnapsack.colorCount`, `PaperLib.Optimization.ColoredKnapsack.maxColorCount`, `PaperLib.Optimization.ColoredKnapsack.IsDominantColor`: color classes, color multiplicities, maximum color multiplicity, and dominant colors.
- `PaperLib.Optimization.ColoredKnapsack.IsColorFeasible`, `PaperLib.Optimization.ColoredKnapsack.IsAlternatingList`, `PaperLib.Optimization.ColoredKnapsack.IsFeasible`, `PaperLib.Optimization.ColoredKnapsack.IsCriticalColor`: color-feasibility, alternating orderings, full feasibility, and critical colors.
- `PaperLib.Optimization.ColoredKnapsack.feasibleSubsets`, `PaperLib.Optimization.ColoredKnapsack.opt`, `PaperLib.Optimization.ColoredKnapsack.IsOptimal`, `PaperLib.Optimization.ColoredKnapsack.pMax`: finite feasible family, optimal objective value, optimal subsets, and maximum item profit.

**Main results**

- `PaperLib.Optimization.ColoredKnapsack.isColorFeasible_iff_forall_colorCount`, `PaperLib.Optimization.ColoredKnapsack.isColorFeasible_iff_exists_alternating_list`: equivalence between $2 d(S) \le |S| + 1$, per-color balance $k_c(S) \le |S \setminus \mathcal{I}_c| + 1$, and existence of a duplicate-free alternating-color ordering of $S$.
- `PaperLib.Optimization.ColoredKnapsack.IsCriticalColor.two_mul_colorCount_eq`, `PaperLib.Optimization.ColoredKnapsack.IsCriticalColor.unique`: tight count identity and uniqueness of critical colors.
- `PaperLib.Optimization.ColoredKnapsack.totalProfit_le_opt`, `PaperLib.Optimization.ColoredKnapsack.exists_isOptimal`, `PaperLib.Optimization.ColoredKnapsack.profit_le_pMax`, `PaperLib.Optimization.ColoredKnapsack.exists_profit_eq_pMax`: existence and attainment of optimal subsets and maximum item profits.
- `PaperLib.Optimization.ColoredKnapsack.exists_isOptimal_with_isCriticalColor`, `PaperLib.Optimization.ColoredKnapsack.exists_not_isColorFeasible_of_totalWeight_le`: non-vacuity of optimal solutions with critical colors and separation from classical capacity feasibility.

**Sources**: [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial theory*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*


### Finset Counting Toolbox: Ordered Pairs, Monotone Maps, Compositions, and Double Counting

`PaperLib.Data.Finset.CountingToolbox.FilterIntervals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/CountingToolbox/FilterIntervals.lean) · 66 public theorems · 9 definitions · 1,114 lines

Flags: 1 formalization caveat

This module collects core enumerative and extremal finite-set counting identities, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ordered pairs**: strict, weak, and distinct ordered pairs on linearly ordered `Finset α` and `Fin n`, together with the canonical bijection between strict pairs and $2$-element subsets.
2. **Monotone maps**: cardinalities and canonical bijections for strictly increasing maps `Fin k ↪o Fin n` and weakly increasing maps `Fin k →o Fin n`.
3. **Compositions**: stars-and-bars enumeration of weak compositions `weakCompositions k n` and positive compositions `posCompositions k n` via the prefix-sum bijection with monotone maps.
4. **Surjections**: enumeration of surjective maps `Fin n → Fin k` (and general `α → β`) via Stirling numbers of the second kind and the alternating inclusion–exclusion sum.
5. **Generalized pigeonhole**: bounds giving both the ceiling-maximum fiber and floor-minimum fiber.
6. **Extended binomial convexity and double counting**: the extended real binomial coefficient `chooseReal`, its monotonicity and convexity on $\mathbb{R}$, Jensen's lower bound on sums of binomial coefficients, bipartite $r$-star double counting, the Kővári–Sós–Turán convexity bound, and the quadratic $r = 2$ cherry bound.

**Main definitions**

- `Finset.CountingToolbox.strictPairs`, `Finset.CountingToolbox.weakPairs`: finsets of strictly and weakly increasing ordered pairs in a linearly ordered finset `s`.
- `Finset.CountingToolbox.strictPairsEquivPowersetCardTwo`: canonical equivalence between `strictPairs s` and `s.powersetCard 2`.
- `Finset.CountingToolbox.strictMonoFinEquivPowersetCard`, `Finset.CountingToolbox.monotoneFinEquivStrictMono`: canonical equivalences for strictly and weakly increasing maps between finite ordinals.
- `Finset.CountingToolbox.weakCompositions`, `Finset.CountingToolbox.posCompositions`, `Finset.CountingToolbox.weakCompositionsEquivMonotone`: finsets of weak and positive compositions and the prefix-sum equivalence with `Fin k →o Fin (n + 1)`.
- `Finset.CountingToolbox.chooseReal`: extended real binomial coefficient on $\mathbb{R} \times \mathbb{N}$, equal to $0$ on $(-\infty, r - 1]$ for $r \ge 1$.

**Main results**

- `Finset.CountingToolbox.card_strictPairs_finset`, `Finset.CountingToolbox.card_weakPairs_finset`, `Finset.CountingToolbox.card_distinctPairs_finset`: ordered pair counts on finite sets and intervals.
- `Finset.CountingToolbox.card_strictMono_fin_to_fin`, `Finset.CountingToolbox.card_monotone_fin_to_fin`: counts of strictly and weakly monotone maps between finite ordinals.
- `Finset.CountingToolbox.card_stars_and_bars`, `Finset.CountingToolbox.card_posCompositions`: stars-and-bars composition counts.
- `Finset.CountingToolbox.card_surjective_fin`, `Finset.CountingToolbox.card_surjective_fin_eq_alternating_sum`, `Finset.CountingToolbox.card_surjective_eq_alternating_sum`: surjection enumeration via Stirling numbers and inclusion–exclusion.
- `Finset.CountingToolbox.exists_fiber_ge_ceil_div`, `Finset.CountingToolbox.exists_fiber_le_floor_div`, `Finset.CountingToolbox.generalized_pigeonhole_exists`, `Finset.CountingToolbox.generalized_pigeonhole_fintype`: two-sided generalized pigeonhole principle.
- `Finset.CountingToolbox.monotone_chooseReal`, `Finset.CountingToolbox.convexOn_chooseReal`, `Finset.CountingToolbox.sum_choose_ge_mul_chooseReal_avg`, `Finset.CountingToolbox.sum_choose_bipartite_eq_sum_powersetCard`, `Finset.CountingToolbox.cauchy_schwarz_double_count`, `Finset.CountingToolbox.kovari_sos_turan_double_count`, `Finset.CountingToolbox.sq_sum_le_card_mul_sum_sq`, `Finset.CountingToolbox.cauchy_schwarz_cherry_two`: extended binomial convexity and Kővári–Sós–Turán / Cauchy–Schwarz bipartite double-counting bounds.

**Literature-linked results**

- *theorem, close match* — Bipartite r-star double counting and Jensen convexity lower bound on sums of extended binomial coefficients underlying the Kővári–Sós–Turán theorem. (5 declarations; Kővári, Sós & Turán 1954)

**Sources**: [Kővári, Sós & Turán 1954](https://doi.org/10.4064/cm-3-1-50-57), *On a problem of K. Zarankiewicz*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*


### Disjoint-Set Forests, Fast-Growing Hierarchy, and Exponential Subtree Invariant

`PaperLib.Data.Finset.DisjointSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/DisjointSet/Basic.lean) · 97 public theorems · 17 definitions · 1,073 lines

This module formalizes the density-parameterized fast-growing hierarchy $A_k(d, j)$, Tarjan's inverse Ackermann function $\alpha(m, n)$, disjoint-set forests (`PaperLib.DisjointSet.Forest`) supporting union by rank and path compression, exact equivalence-relation and connected-component correctness, and the exponential subtree-size invariant yielding the logarithmic rank bound $\mathrm{rank}(x) \le \lfloor \log_2 n \rfloor$.

**Main definitions**

- `PaperLib.DisjointSet.fastGrow`, `PaperLib.DisjointSet.invAckermann`: density-parameterized fast-growing hierarchy $A_k(d, j)$ and inverse Ackermann function $\alpha(m, n)$.
- `PaperLib.DisjointSet.Forest`, `PaperLib.DisjointSet.Forest.init`, `PaperLib.DisjointSet.Forest.IsRoot`, `PaperLib.DisjointSet.Forest.maxRank`, `PaperLib.DisjointSet.Forest.root`, `PaperLib.DisjointSet.Forest.findSteps`, `PaperLib.DisjointSet.Forest.pathNodes`, `PaperLib.DisjointSet.Forest.findCompress`, `PaperLib.DisjointSet.Forest.link`, `PaperLib.DisjointSet.Forest.union`: forest carrier and union-by-rank / path compression.
- `PaperLib.DisjointSet.Forest.equivRel`, `PaperLib.DisjointSet.Forest.Op`, `PaperLib.DisjointSet.Forest.runOps`, `PaperLib.DisjointSet.Forest.componentsOfEdges`: equivalence-relation and connected-component semantics.
- `PaperLib.DisjointSet.Forest.HasExpSubtree`: exponential subtree-size invariant.

**Main results**

- `PaperLib.DisjointSet.invAckermann_le_two`, `PaperLib.DisjointSet.invAckermann_le_three`, `PaperLib.DisjointSet.invAckermann_le_four`, `PaperLib.DisjointSet.invAckermann_sixteen_le_two`, `PaperLib.DisjointSet.invAckermann_two_pow_65536_le_four`: monotonicity, Ackermann comparisons, and numerical upper bounds for $\alpha(m, n)$.
- `PaperLib.DisjointSet.Forest.equivRel_componentsOfEdges`: exact connected-component correctness.
- `PaperLib.DisjointSet.Forest.hasExpSubtree_init`, `PaperLib.DisjointSet.Forest.hasExpSubtree_findCompress`, `PaperLib.DisjointSet.Forest.hasExpSubtree_link`, `PaperLib.DisjointSet.Forest.hasExpSubtree_union`, `PaperLib.DisjointSet.Forest.rank_le_log`: preservation of the exponential subtree-size invariant and logarithmic rank bound.

**Sources**: [Tarjan 1975](https://doi.org/10.1145/321879.321884), *Efficiency of a Good But Not Linear Set Union Algorithm*; Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*


### Tarjan--van Leeuwen Potential Function and Amortized Union-Find Bound

`PaperLib.Data.Finset.DisjointSet.Potential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/DisjointSet/Potential.lean) · 29 public theorems · 7 definitions · 890 lines

This module defines the Tarjan--van Leeuwen node level `PaperLib.DisjointSet.level`, iteration index `PaperLib.DisjointSet.iter`, node potential `PaperLib.DisjointSet.nodePot`, and total forest potential `PaperLib.DisjointSet.potential` on `PaperLib.DisjointSet.Forest`, establishes potential bounds for initialization, `PaperLib.DisjointSet.Forest.link`, `PaperLib.DisjointSet.Forest.findCompress`, and `PaperLib.DisjointSet.Forest.union`, proves Tarjan's $O((m + n)\,\alpha(m, n))$ amortized step bound for operation sequences (`PaperLib.DisjointSet.runOps_steps_le_invAckermann`) and connected-component construction (`PaperLib.DisjointSet.componentsOfEdges_steps_le`), and supplies a concrete nontrivial witness on `Fin 5` (`PaperLib.DisjointSet.exampleComponents`). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.DisjointSet.level`, `PaperLib.DisjointSet.iter`, `PaperLib.DisjointSet.nodePot`, `PaperLib.DisjointSet.potential`: Tarjan--van Leeuwen node level, iteration index, node potential, and forest potential.
- `PaperLib.DisjointSet.exampleComponents`: concrete connected-component forest on `Fin 5`.

**Main results**

- `PaperLib.DisjointSet.potential_init`, `PaperLib.DisjointSet.potential_link_le`, `PaperLib.DisjointSet.findCompress_amortized`, `PaperLib.DisjointSet.union_amortized`: potential accounting for initialization, union by rank, path compression, and full union.
- `PaperLib.DisjointSet.runOps_steps_le_invAckermann`, `PaperLib.DisjointSet.componentsOfEdges_steps_le`: Tarjan's $12(m + n)\,\alpha(m, n)$ step bound for arbitrary find/union operation lists and edge lists.
- `PaperLib.DisjointSet.exampleComponents_equiv_zero_two`, `PaperLib.DisjointSet.exampleComponents_equiv_three_four`, `PaperLib.DisjointSet.exampleComponents_not_equiv_zero_three`: concrete connected-component verification on `Fin 5`.

**Sources**: [Tarjan 1975](https://doi.org/10.1145/321879.321884), *Efficiency of a Good But Not Linear Set Union Algorithm*; Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*


### Coordinate Exterior Multiplication, Interior Contraction, and Canonical Anticommutation

`PaperLib.Data.Finset.ExteriorCoord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/ExteriorCoord.lean) · 35 public theorems · 4 definitions · 604 lines

This module formalizes coordinate left exterior multiplication (`OrderEmbedding.wedgeCoord`) and interior contraction (`OrderEmbedding.contractCoord`) on strictly increasing multi-index coefficient tables `(Fin k ↪o α) → R` over an arbitrary ring `R`:

- **Left `R`-linearity (`OrderEmbedding.wedgeCoordLinearMap`, `OrderEmbedding.contractCoordLinearMap`)**: additive and left `R`-linear structure of coordinate exterior multiplication and interior contraction over any ring `R` (not assumed commutative).
- **Single-term evaluation, nilpotency, and graded anticommutativity**: exact Koszul-sign evaluation and vanishing lemmas, exterior and interior nilpotency (`ε_a ∘ ε_a = 0`, `ι_a ∘ ι_a = 0`), and graded anticommutativity (`ε_a ∘ ε_b + ε_b ∘ ε_a = 0`, `ι_a ∘ ι_b + ι_b ∘ ι_a = 0`).
- **Euler degree/co-degree identities and Canonical Anticommutation Relations (CAR)**: `∑_a ε_a (ι_a c) σ = (k + 1) c σ`, `∑_a ι_a (ε_a c) τ = (|α| - k) c τ`, and `ι_a (ε_b c) τ + ε_b (ι_a c) τ = δ_{a, b} c τ`, together with non-vanishing operator witnesses on nonempty finite linear orders over nontrivial rings.

**Main declarations**

- `OrderEmbedding.wedgeCoord`, `OrderEmbedding.wedgeCoordLinearMap`, `OrderEmbedding.contractCoord`, `OrderEmbedding.contractCoordLinearMap`: coordinate exterior multiplication and interior contraction operators and their bundled left `R`-linear maps.
- `OrderEmbedding.wedgeCoord_wedgeCoord_self`, `OrderEmbedding.wedgeCoord_wedgeCoord_add_comm`, `OrderEmbedding.contractCoord_contractCoord_self`, `OrderEmbedding.contractCoord_contractCoord_add_comm`: exterior and interior nilpotency and anticommutativity.
- `OrderEmbedding.sum_wedgeCoord_contractCoord`, `OrderEmbedding.sum_contractCoord_wedgeCoord`, `OrderEmbedding.contractCoord_wedgeCoord_add_wedgeCoord_contractCoord`, `OrderEmbedding.exists_wedgeCoord_ne_zero_and_contractCoord_ne_zero`: Euler degree and co-degree identities, canonical anticommutation relation (CAR), and non-zero operator witnesses.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Initial-Segment Well-Orders

`PaperLib.Data.Finset.InitialSegmentOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/InitialSegmentOrder.lean) · 21 public theorems · 4 definitions · 252 lines

This module constructs well-orders on an arbitrary type $\alpha$ in which a prescribed subset $A \subseteq \alpha$ forms a lower set (initial segment), both as an explicit `LinearOrder` witness on $\alpha$ and via the dedicated type wrapper `WithInitialSegment`.

**Main declarations**

- `Set.initialSegmentKey`, `Set.initialSegmentWellOrder`, `Set.initialSegmentWellOrder_wellFoundedLT`, `Set.initialSegmentWellOrder_lt_of_mem_of_notMem`, `Set.initialSegmentWellOrder_isLowerSet`, `Set.exists_wellFoundedLT_initialSegment`: well-ordering any type with a prescribed initial segment $A \subseteq \alpha$.
- `Set.isLowerSet_iff_forall_mem_notMem_lt`: characterization of lower sets in linear orders via strict precedence of members over non-members.
- `WithInitialSegment`, `toWithInitialSegment`, `WithInitialSegment.instLinearOrder`, `WithInitialSegment.instWellFoundedLT`, `toWithInitialSegment_lt_of_mem_of_notMem`, `isLowerSet_setOf_val_mem`: wrapper type carrying global `LinearOrder` and `WellFoundedLT` instances with $A$ as a lower set.
- `toWithInitialSegment_one_lt_zero`, `not_toWithInitialSegment_zero_lt_one`, `exists_toWithInitialSegment_lt_of_nontrivial`: concrete and polymorphic `[Nontrivial]` separation witnesses.

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Strictly Increasing Multi-Indices and Koszul Signs

`PaperLib.Data.Finset.KoszulSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/KoszulSign.lean) · 45 public theorems · 4 definitions · 466 lines

This module develops the combinatorics of strictly increasing multi-indices (`β ↪o α` and `Fin k ↪o α`) and Koszul insertion and deletion signs on finite subsets of linear orders:

1. **Strictly increasing multi-indices (`OrderEmbedding`)**: decidable equality on `β ↪o α` for finite `β`, the image finset `OrderEmbedding.rangeFinset`, bridges to `Set.powersetCard.ofFinEmbEquiv` and `Finset.powersetCard`, binomial cardinality formulas `Nat.card (Fin k ↪o α) = (Nat.card α).choose k` and `Fintype.card (Fin k ↪o α) = (Fintype.card α).choose k`, and index omission `OrderEmbedding.omitIndex` with unique-extension (`∃!`) and rank-count identities.
2. **Koszul signs (`Finset.koszulSign`)**: multiplicative sign `(-1) ^ #{x ∈ s | x < i}` valued in any `[Monoid R] [HasDistribNeg R]`, insertion and deletion laws, orientation-separation witnesses, and the three ring-valued Koszul anticommutation identities for insertion-deletion, double insertion, and double deletion.

**Main declarations**

- `OrderEmbedding.instDecidableEqOfFintype`, `OrderEmbedding.rangeFinset`, `OrderEmbedding.orderEmbPowersetCardEquiv`, `OrderEmbedding.natCard_orderEmb_fin`, `OrderEmbedding.card_orderEmb_fin`, `OrderEmbedding.omitIndex`, `OrderEmbedding.existsUnique_omitIndex_eq_of_notMem`: finite-image finsets, fixed-cardinality subset equivalences, binomial cardinalities, and entry omission with unique extension.
- `Finset.koszulSign`, `Finset.koszulSign_eq_neg_one_pow_of_omitIndex_eq`, `Finset.koszulSign_singleton_ne_of_lt`, `Finset.koszulSign_anticomm`, `Finset.koszulSign_insert_insert_anticomm`, `Finset.koszulSign_erase_erase_anticomm`: Koszul signs, orientation separation, and the three anticommutation identities.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1-3*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Fast Iterative Binomial Evaluation, Symmetric-Difference Order, and Kernel Unranking

`PaperLib.Data.Finset.LexRanking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/LexRanking.lean) · 24 public theorems · 5 definitions · 450 lines

This module provides $O(k)$ iterative binomial evaluation (`PaperLib.Nat.fastChoose`), the symmetric-difference criterion for sorted-list lexicographic order on equal-cardinality finite subsets, and a fast kernel-reducible unranker (`PaperLib.Finset.fastLexUnrankList`, `PaperLib.Finset.fastLexUnrankFinset`) proved equivalent to `PaperLib.Finset.lexUnrank` under standard Lean axioms.

**Main definitions**

- `PaperLib.Nat.fastChoose.go`, `PaperLib.Nat.fastChoose`: tail-recursive multiplicative evaluation of $\binom{n}{k}$ in $O(k)$ exact arithmetic operations.
- `PaperLib.Finset.fastLexUnrankList.go`, `PaperLib.Finset.fastLexUnrankList`, `PaperLib.Finset.fastLexUnrankFinset`: linear-scan kernel-reducible lexicographic unranker driven by `PaperLib.Nat.fastChoose`.

**Main results**

- `PaperLib.Nat.fastChoose_eq_choose`, `PaperLib.Nat.fastChoose_zero_right`, `PaperLib.Nat.fastChoose_self`, `PaperLib.Nat.fastChoose_eq_zero_of_lt`, `PaperLib.Nat.fastChoose_succ_right_eq`, `PaperLib.Nat.fastChoose_48_24`: exact agreement of `PaperLib.Nat.fastChoose` with `Nat.choose`, boundary and step identities, and kernel `rfl` evaluation of $\binom{48}{24}$.
- `PaperLib.Finset.exists_sdiff_lt_iff_lexLt`, `PaperLib.Finset.exists_sdiff_lt_iff_min'_symmDiff_mem`, `PaperLib.Finset.sort_lex_iff_exists_sdiff_lt`, `PaperLib.Finset.sort_lex_iff_lexLt`, `PaperLib.Finset.sort_lex_iff_min'_symmDiff_mem`: equivalence on equal-cardinality finite subsets between sorted-list lexicographic order, set-difference dominance, and `PaperLib.Finset.lexLt`.
- `PaperLib.Finset.pairwise_lt_fastLexUnrankList`, `PaperLib.Finset.nodup_fastLexUnrankList`, `PaperLib.Finset.mem_fastLexUnrankList_lt`, `PaperLib.Finset.forall_mem_fastLexUnrankList_lt`, `PaperLib.Finset.fastLexUnrankList_eq_map_val_sort`, `PaperLib.Finset.length_fastLexUnrankList`, `PaperLib.Finset.fastLexUnrankFinset_eq_lexUnrank`, `PaperLib.Finset.card_fastLexUnrankFinset`, `PaperLib.Finset.lexRank_fastLexUnrankFinset`, `PaperLib.Finset.fastLexUnrankList_four_two`: strict monotonicity and upper-bound invariants, exact agreement with `PaperLib.Finset.lexUnrank` for $r < \binom{n}{k}$, round-trip inverse identity with `PaperLib.Finset.lexRank`, and the complete $n = 4, k = 2$ table.

**Sources**: Knuth 1997, *The Art of Computer Programming. Vol. 1: Fundamental Algorithms*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*


### Multi-Indices, Factorials, Monomials, and the Vector Binomial Formula

`PaperLib.Data.Finset.MultiIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/MultiIndex.lean) · 69 public theorems · 8 definitions · 600 lines

This module develops domain-agnostic multi-index combinatorics and smoothness results on finite coordinate and Euclidean spaces:

- $d$-dimensional multi-indices (`MultiIndex`, $\mathbb{N}_0^d = \mathrm{Fin}\, d \to \mathbb{N}$), total degree `MultiIndex.degree` ($|\alpha|$), multi-index factorial `MultiIndex.factorial` ($\alpha!$), coordinate monomial evaluation `MultiIndex.monomial` ($x^\alpha$) over arbitrary commutative monoids, compatibility with `Finsupp.equivFunOnFinite`, and $C^n$-smoothness of coordinate and shifted monomials over any nontrivially normed field on both product coordinate spaces and Euclidean spaces.
- Multi-index binomial coefficients `MultiIndex.choose` ($\binom{\sigma}{\rho}$), coordinatewise order intervals `MultiIndex.iicFinset` of cardinality $\prod_i (\sigma_i + 1)$ and complement involution `MultiIndex.subIicFinsetEquiv`, factorial product and quotient identities, the vector binomial formula `MultiIndex.monomial_add` over arbitrary commutative semirings, and the total binomial sum identity `MultiIndex.sum_iicFinset_choose`.

**Main declarations**

- `MultiIndex`, `MultiIndex.equivFinsupp`, `MultiIndex.degree`, `MultiIndex.factorial`, `MultiIndex.monomial`, `MultiIndex.degree_equivFunOnFinite`, `MultiIndex.factorial_equivFunOnFinite`, `MultiIndex.monomial_equivFunOnFinite`
- `MultiIndex.contDiff_monomial`, `MultiIndex.contDiff_shiftedMonomial`, `MultiIndex.contDiff_monomial_euclideanSpace`, `MultiIndex.contDiff_shiftedMonomial_euclideanSpace`
- `MultiIndex.choose`, `MultiIndex.iicFinset`, `MultiIndex.card_iicFinset`, `MultiIndex.subIicFinsetEquiv`, `MultiIndex.choose_mul_factorial_mul_factorial`, `MultiIndex.choose_eq_factorial_div`, `MultiIndex.cast_choose_eq_div`, `MultiIndex.monomial_add`, `MultiIndex.sum_iicFinset_choose`

**Sources**: [H\"ormander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The analysis of linear partial differential operators. I: Distribution theory and Fourier analysis*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*


### Multi-Index Multinomial Identities, Lexicographic and Graded-Lexicographic Orders

`PaperLib.Data.Finset.MultiIndexOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/MultiIndexOrder.lean) · 44 public theorems · 9 definitions · 532 lines

This module develops bounded-degree multi-index combinatorics, lexicographic (`lexLt`) and graded-lexicographic (`grlexLt`) orderings, and canonical order-preserving bijections on `MultiIndex.degreeLeFinset d p`:

- `MultiIndex.degreeEqFinset`, `MultiIndex.degreeLeFinset_eq_biUnion`, `MultiIndex.card_degreeLeFinset`, `MultiIndex.factorial_dvd_degree_factorial`, `MultiIndex.sum_pow_eq_sum_multiIndex`, `MultiIndex.sum_pow_div_factorial_eq_sum`, `MultiIndex.sum_inv_factorial_degreeEq`, `MultiIndex.sum_inv_factorial_degreeLe_le_exp`, `MultiIndex.sum_monomial_div_factorial_degreeLe_le_exp`: exact-degree multi-index finite sets, multinomial identities, and exponential factorial bounds.
- `MultiIndex.lexLt`, `MultiIndex.grlexLt`, `MultiIndex.equivLexDegreeLe`, `MultiIndex.lexIndexOf`, `MultiIndex.equivGrlexDegreeLe`, `MultiIndex.grlexIndexOf`, `MultiIndex.choose_add_le_choose_add`, `MultiIndex.equivGrlexDegreeLe_degree_le_iff`, `MultiIndex.equivGrlexDegreeLe_castLE`: strict lexicographic and graded-lexicographic orders on `MultiIndex d` and canonical prefix-compatible enumerations of `MultiIndex.degreeLeFinset d p`.

**Public declarations** (extracted from source; the module docstring lists none)

`degreeEqFinset`, `degreeEqFinset_def`, `mem_degreeEqFinset_iff`, `degreeEqFinset_zero`, `card_degreeEqFinset_zero`, `degreeEqFinset_subset_degreeLeFinset`, `pairwiseDisjoint_degreeEqFinset`, `degreeLeFinset_eq_biUnion`, `card_degreeLeFinset`, `factorial_dvd_degree_factorial`, `sum_pow_eq_sum_multiIndex`, `sum_pow_div_factorial_eq_sum`, `sum_inv_factorial_degreeEq`, `sum_inv_factorial_degreeLe_le_exp`, `sum_monomial_div_factorial_degreeLe_le_exp`, `lexLt`, `lexLt_def`, `lexLt_iff_toLex_lt`, `lexLt_irrefl`, `lexLt_asymm`, `lexLt_trans`, `lexLt_trichotomous`, `lexLt_zero_of_ne_zero`, `grlexLt`, `grlexLt_def`, `grlexLt_irrefl`, `grlexLt_asymm`, `grlexLt_trans`, `grlexLt_trichotomous`, `grlexLt_zero_of_ne_zero`, `equivLexDegreeLe`, `equivLexDegreeLe_def`, `equivLexDegreeLe_strictMono`, `equivLexDegreeLe_zero`, `lexIndexOf`, `lexIndexOf_def`, `equivLexDegreeLe_lexIndexOf`, `lexIndexOf_equivLexDegreeLe`, `equivLexDegreeLe_symm_zero`, `equivGrlexDegreeLe` …

**Sources**: [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*; [H\"ormander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The analysis of linear partial differential operators. I: Distribution theory and Fourier analysis*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Multivariate Taylor Polynomial Basis Vectors

`PaperLib.Data.Finset.MultiIndexTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/MultiIndexTaylor.lean) · 22 public theorems · 2 definitions · 377 lines

This module constructs normalized finite-dimensional multivariate Taylor polynomial basis maps `MultiIndex.taylorBasis` (lexicographically ordered) and `MultiIndex.taylorBasisExt` (graded-lexicographically ordered) on `EuclideanSpace ℝ (Fin d)`, together with their values at the origin, global $C^n$-smoothness, Borel measurability, exponential $\ell_1$ and $\ell_2$ norm bounds on $\ell_q$-balls, prefix consistency across degrees, and a concrete unit-sphere example. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `MultiIndex.taylorBasis`: lexicographically ordered normalized Taylor monomial basis map $Q_p(\nu)_m = \nu^{\alpha(m)} / \alpha(m)!$ on `EuclideanSpace ℝ (Fin d)`.
- `MultiIndex.taylorBasisExt`: graded-lexicographically ordered normalized Taylor monomial basis map $Q^{\mathrm{ext}}_m(\nu)_i = \nu^{\alpha(i)} / \alpha(i)!$ on `EuclideanSpace ℝ (Fin d)`.

**Main results**

- `MultiIndex.taylorBasis_def`, `MultiIndex.taylorBasis_apply`, `MultiIndex.taylorBasis_zero_eq_single_zero`, `MultiIndex.taylorBasis_apply_zero`, `MultiIndex.contDiff_taylorBasis`, `MultiIndex.continuous_taylorBasis`, `MultiIndex.measurable_taylorBasis`: defining formula, origin values, global smoothness, continuity, and Borel measurability of `MultiIndex.taylorBasis`.
- `MultiIndex.taylorBasis_l1_le_of_le`, `MultiIndex.taylorBasis_l1_le`, `MultiIndex.taylorBasis_l2_sq_le`: exponential $\ell_1$ and squared $\ell_2$ norm bounds on $\ell_q$-balls for `MultiIndex.taylorBasis`.
- `MultiIndex.taylorBasisExt_def`, `MultiIndex.taylorBasisExt_apply`, `MultiIndex.taylorBasisExt_zero_eq_single_zero`, `MultiIndex.taylorBasisExt_apply_zero`, `MultiIndex.contDiff_taylorBasisExt`, `MultiIndex.continuous_taylorBasisExt`, `MultiIndex.measurable_taylorBasisExt`, `MultiIndex.taylorBasisExt_l1_le_of_le`, `MultiIndex.taylorBasisExt_l1_le`, `MultiIndex.taylorBasisExt_l2_sq_le`, `MultiIndex.taylorBasisExt_prefix_eq`: analogous regularity, norm bounds, and degree-prefix compatibility for `MultiIndex.taylorBasisExt`.
- `MultiIndex.taylorBasis_unit_sphere_two_witness`: unit $\ell_2$-sphere evaluation example on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*; [H\"ormander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The analysis of linear partial differential operators. I: Distribution theory and Fourier analysis*


### Ordered Hypergraph Matchings, $r$-Patterns, and $P$-Cliques

`PaperLib.Data.Finset.OrderedMatching.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/OrderedMatching/Basic.lean) · 46 public theorems · 12 definitions · 925 lines

Combinatorial theory of ordered $r$-uniform hypergraph matchings on linearly ordered vertex sets, normalized $r$-patterns, pairwise relative edge patterns, homogeneous $P$-cliques, and Ramsey matching numbers:

1. **Ordered $r$-uniform hypergraph matchings (`PaperLib.Finset.OrderedMatching`)**: a finite collection of pairwise disjoint $r$-element subsets of a linearly ordered type `V`, extending `TauCeti.UniformHypergraph r V`, equipped with size (`size`), edge-subset restriction (`submatching`), vertex union (`vertexSet`), order-embedding pushforwards (`map`), and integer realization (`exists_int_realization`).
2. **$r$-patterns (`PaperLib.Finset.OrderedMatching.Pattern`)**: binary words `Fin (2 * r) → Bool` (`true` for `A`, `false` for `B`) starting with `A` whenever `0 < r` and containing exactly `r` occurrences of `A` and `r` occurrences of `B`.
3. **Relative edge-pair patterns (`edgePairPattern`) and $P$-cliques (`IsPatternClique`, `maxCliqueSize`, `maxAnyCliqueSize`, `ramseyMatchingNumber`)**: for two disjoint $r$-element subsets `e, f` of a linear order `V`, the canonical $r$-pattern obtained by sorting `e ∪ f` and recording membership in the edge containing `min (e ∪ f)`, together with symmetry, strictly monotone invariance, maximum $P$-clique size $L_P(\mathcal{H})$, maximum homogeneous clique size $L(\mathcal{H})$, and the Ramsey matching function $L_r(n)$.

**Main definitions**

- `PaperLib.Finset.OrderedMatching`: ordered $r$-uniform hypergraph matching extending `TauCeti.UniformHypergraph r V` with pairwise disjoint edges.
- `PaperLib.Finset.OrderedMatching.size`, `PaperLib.Finset.OrderedMatching.submatching`, `PaperLib.Finset.OrderedMatching.vertexSet`, `PaperLib.Finset.OrderedMatching.map`: cardinality, edge-subset restriction, vertex union, and order-embedding pushforward of an ordered matching.
- `PaperLib.Finset.OrderedMatching.Pattern`: normalized $r$-patterns of length `2 * r` over `{A, B}`.
- `PaperLib.Finset.OrderedMatching.firstEdge`, `PaperLib.Finset.OrderedMatching.edgePairPattern`: edge containing the minimum vertex of `e ∪ f` and the induced relative $r$-pattern.
- `PaperLib.Finset.OrderedMatching.IsPatternClique`, `PaperLib.Finset.OrderedMatching.maxCliqueSize`, `PaperLib.Finset.OrderedMatching.maxAnyCliqueSize`, `PaperLib.Finset.OrderedMatching.ramseyMatchingNumber`: homogeneous $P$-cliques, maximum clique sizes $L_P(\mathcal{H})$ and $L(\mathcal{H})$, and the Ramsey matching number $L_r(n)$.

**Main results**

- `PaperLib.Finset.OrderedMatching.ext`, `PaperLib.Finset.OrderedMatching.card_eq`, `PaperLib.Finset.OrderedMatching.disjoint_of_ne`, `PaperLib.Finset.OrderedMatching.size_map`, `PaperLib.Finset.OrderedMatching.exists_size_eq`: extensionality, uniformity, disjointness, pushforward size invariance, and explicit block realization on `ℤ`.
- `PaperLib.Finset.OrderedMatching.Pattern.count_B`, `PaperLib.Finset.OrderedMatching.edgePairPattern_symm`, `PaperLib.Finset.OrderedMatching.edgePairPattern_image`, `PaperLib.Finset.OrderedMatching.edgePairPattern_map`: balanced letter counts, symmetry, and strictly monotone invariance of relative edge-pair patterns.
- `PaperLib.Finset.OrderedMatching.maxCliqueSize_le_iff`, `PaperLib.Finset.OrderedMatching.maxCliqueSize_le_one_iff`, `PaperLib.Finset.OrderedMatching.maxCliqueSize_map`, `PaperLib.Finset.OrderedMatching.maxAnyCliqueSize_le_iff`, `PaperLib.Finset.OrderedMatching.maxAnyCliqueSize_map`, `PaperLib.Finset.OrderedMatching.exists_int_realization`: characterizations and order-embedding invariance of maximum clique sizes, together with integer realization.
- `PaperLib.Finset.OrderedMatching.ramseyMatchingNumber_le_maxAnyCliqueSize`, `PaperLib.Finset.OrderedMatching.exists_orderedMatching_attains_ramseyMatchingNumber`, `PaperLib.Finset.OrderedMatching.le_ramseyMatchingNumber_iff`: universality, attainment, and lower-bound characterization of $L_r(n)$.

**Sources**: [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Finite-Set Difference Bounds, Bounded-Fiber Sums, and Pair Avoidance

`PaperLib.Data.Finset.PairCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/PairCounting.lean) · 4 public theorems · 0 definitions · 174 lines

This module provides elementary finite-set cardinality bounds for set differences, sums of cardinalities of bounded fibers, and a bipartite pair-avoidance counting lemma, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.Finset.card_sdiff_ge_of_le`: lower bound on `(S \ T).card` from `k ≤ S.card` and `T.card ≤ r`.
- `PaperLib.Finset.sum_card_le_card_of_le_one`: upper bound `(∑ x ∈ U, (F x).card) ≤ U.card` when every fiber `F x` (`x ∈ U`) has cardinality at most `1`.
- `PaperLib.Finset.sum_card_le_of_eq_empty_outside`: upper bound `(∑ x ∈ U, (F x).card) ≤ E.card` when every fiber `F x` (`x ∈ U`) has cardinality at most `1` and vanishes outside `E`.
- `PaperLib.Finset.exists_pair_not_mem_bad`: bipartite pair-avoidance counting lemma yielding distinct `γ ∈ V₀` and `δ ∈ U₀` with `γ ∉ F₀ δ` and `δ ∉ F₁ γ` whenever `min V₀.card U₀.card + (∑ δ ∈ U₀, (F₀ δ).card) + (∑ γ ∈ V₀, (F₁ γ).card) < V₀.card * U₀.card`.

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics: With Applications in Computer Science*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Iterated Symmetric Difference and Alternating Inclusion–Exclusion

`PaperLib.Data.Finset.SymmDiffFold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Finset/SymmDiffFold.lean) · 18 public theorems · 2 definitions · 428 lines

This module develops the iterated symmetric difference `Finset.symmDiffFold` of an indexed family of finite sets, together with its parity characterization, set-algebraic identities, and alternating inclusion–exclusion cardinality formula.

**Main declarations**

- `Finset.symmDiffFold`, `Finset.symmDiffFold_def`, `Finset.symmDiffFold_empty`, `Finset.symmDiffFold_insert`, `Finset.symmDiffFold_singleton`, `Finset.symmDiffFold_erase`, `Finset.symmDiffFold_image`, `Finset.symmDiffFold_congr`: definition and basic recursion, reindexing, and congruence laws.
- `Finset.symmDiff_eq_union_of_disjoint`, `Finset.symmDiff_eq_sdiff_of_subset`: simplifications of binary symmetric difference under disjointness and inclusion.
- `Finset.mem_symmDiffFold_iff_odd`, `Finset.symmDiffFold_subset_biUnion`, `Finset.symmDiffFold_eq_biUnion_of_pairwiseDisjoint`, `Finset.inter_symmDiffFold`: parity membership, union containment, pairwise-disjoint collapse, and intersection distributivity.
- `Finset.card_symmDiffFold_eq`, `Finset.card_symmDiffFold_eq_inf'`, `Finset.card_symmDiffFold_fin_eq`: alternating inclusion–exclusion cardinality formulas.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; Enderton 1977, *Elements of Set Theory*


