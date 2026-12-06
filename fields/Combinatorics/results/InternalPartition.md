# Internal Partition

Area `PaperLib.Combinatorics.InternalPartition` of DeepMind's PaperLib: 3 modules, 104 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 46 | Cohesive Sets, Internal Partitions, Minimum Bisections, and DeVos's Problem |
| `MonochromaticBisection` | 49 | Bridgeless Graphs, Monochromatic Component Bounds, and the Ban–Linial Conjecture |
| `TreePartition` | 9 | Bounded-Degree Tree Partitions and Small Dense Subgraphs |

### Cohesive Sets, Internal Partitions, Minimum Bisections, and DeVos's Problem

`PaperLib.Combinatorics.InternalPartition.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InternalPartition/Basic.lean) · 46 public theorems · 7 definitions · 803 lines

Flags: states conjecture(s)

This module develops the foundational theory of cohesive vertex sets, internal (friendly) partitions, minimum bisections, tight degeneracy edge bounds, and DeVos's open problem on internal partitions of regular graphs on arbitrary simple graphs (`SimpleGraph V`).

**Main declarations**

- `SimpleGraph.IsCohesive`, `SimpleGraph.isCohesive_iff_card_neighborFinset_inter`, `SimpleGraph.isCohesive_iff_induce_minDegree`, `SimpleGraph.IsCohesive.card_ge`, `SimpleGraph.Iso.isCohesive_iff`, `SimpleGraph.isSubgraphDegenerate_iff_not_exists_isCohesive`
- `SimpleGraph.IsDegeneracyOrdering.card_edgeFinset_add_choose_le`, `SimpleGraph.IsDegenerate.card_edgeFinset_add_choose_le`, `SimpleGraph.IsSubgraphDegenerate.card_edgeFinset_add_choose_le`
- `SimpleGraph.IsInternalPartition`, `SimpleGraph.HasInternalPartition`, `SimpleGraph.isInternalPartition_iff_card_neighborFinset_inter`, `SimpleGraph.Iso.isInternalPartition_iff`, `SimpleGraph.Iso.hasInternalPartition_iff`, `SimpleGraph.IsRegularOfDegree.isInternalPartition_iff_isCohesive`
- `SimpleGraph.exists_isInternalPartition_of_disjoint_isCohesive`, `SimpleGraph.hasInternalPartition_of_disjoint_isCohesive`
- `SimpleGraph.IsBisection`, `SimpleGraph.isBisection_iff_abs_sub_le_one`, `SimpleGraph.exists_isBisection`, `SimpleGraph.IsMinBisection`, `SimpleGraph.exists_isMinBisection`, `SimpleGraph.Iso.isMinBisection_iff`
- `SimpleGraph.DeVosInternalPartitionAt`, `SimpleGraph.DeVosInternalPartitionProblem`, `SimpleGraph.deVosInternalPartitionAt_iff_fintype`
- `SimpleGraph.isCohesive_three_completeGraph_fin_four`, `SimpleGraph.not_hasInternalPartition_completeGraph_fin_four`, `SimpleGraph.hasInternalPartition_cycleGraph_four`, `SimpleGraph.not_exists_isCohesive_two_pathGraph_four`, `SimpleGraph.isMinBisection_cycleGraph_four`, `SimpleGraph.not_isMinBisection_cycleGraph_four`

**Literature-linked results**

- *conjecture, exact match* — Fixed-degree DeVos internal-partition problem asserting only finitely many r-regular graphs lack an internal partition. (1 declaration; Ban & Linial 2016; Stiebitz 1996)
- *conjecture, exact match* — Full DeVos internal-partition problem quantified over all vertex regularities r. (1 declaration; Ban & Linial 2016; Stiebitz 1996)
- *theorem, close match* — Minimum-bisection internal-partition properties, tight degeneracy edge bounds, and monotonicity of cohesive sets. (46 declarations; Stiebitz 1996; Ban & Linial 2016; Bollobás & Scott 2002; Aharoni, Milner & Prikry 1990)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1979](https://doi.org/10.1007/978-1-4612-9967-7), *Graph Theory*; [Ban & Linial 2016](https://doi.org/10.1002/jgt.21909), *Internal Partitions of Regular Graphs*; [Stiebitz 1996](https://doi.org/10.1002/(sici)1097-0118(199611)23:3<321::aid-jgt12>3.0.co;2-h), *Decomposing graphs under degree constraints*; [Bollobás & Scott 2002](https://doi.org/10.1002/rsa.10062), *Problems and results on judicious partitions*; [Aharoni, Milner & Prikry 1990](https://doi.org/10.1016/0095-8956(90)90092-e), *Unfriendly partitions of a graph*


### Bridgeless Graphs, Monochromatic Component Bounds, and the Ban–Linial Conjecture

`PaperLib.Combinatorics.InternalPartition.MonochromaticBisection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InternalPartition/MonochromaticBisection.lean) · 49 public theorems · 8 definitions · 734 lines

This module develops bridgeless simple graphs, exact (balanced) vertex bisections, monochromatic connected-component cardinality bounds, $k$-bisections, and bridges to `PaperLib.SimpleGraph.HasTwoBisection` and `PaperLib.SimpleGraph.BanLinialConjecture` under standard Lean axioms (Ban and Linial, *J. Graph Theory* 83(1) (2016), 5–18; Esperet, Mazzuoccolo, and Tarsi, *J. Graph Theory* 86(2) (2017), 149–158).

**Main declarations**

- `SimpleGraph.IsBridgeless`, `SimpleGraph.isBridgeless_iff_forall_adj`, `SimpleGraph.Preconnected.isBridgeless_iff_forall`, `SimpleGraph.Iso.isBridgeless_iff`, `SimpleGraph.IsBridgeless.bot_boxProd`: bridgeless graphs and invariance properties.
- `SimpleGraph.IsExactBisection`, `SimpleGraph.isBisection_iff_isExactBisection_of_even_card`, `SimpleGraph.IsRegularOfDegree.even_card_of_odd_degree`: exact bisections and odd-regular parity.
- `SimpleGraph.HasComponentCardLe`, `SimpleGraph.hasComponentCardLe_two_iff`, `SimpleGraph.IsKBisection`, `SimpleGraph.HasKBisection`, `SimpleGraph.IsBalancedColoring`, `SimpleGraph.IsMonochromaticBounded`, `SimpleGraph.hasKBisection_iff_exists_coloring`, `SimpleGraph.hasKBisection_two_iff_exists_coloring`, `SimpleGraph.hasKBisection_two_iff_hasTwoBisection`: monochromatic component bounds, the finiteness-free degree-$1$ characterization at $k = 2$, the $2$-coloring equivalence, and the bridge to `PaperLib.SimpleGraph.HasTwoBisection`.
- `SimpleGraph.petersenGraph_connected`, `SimpleGraph.isBridgeless_petersenGraph`, `SimpleGraph.card_filter_true_eq_four_or_six_of_petersenGraph`, `SimpleGraph.not_hasKBisection_two_petersenGraph`, `SimpleGraph.banLinialConjecture_iff_fintype`, `SimpleGraph.hasKBisection_two_completeBipartiteGraph_fin_three`, `SimpleGraph.not_hasKBisection_two_bot_boxProd_petersenGraph`: Petersen graph properties, the `IsBridgeless`/`HasKBisection 2` reformulation of `PaperLib.SimpleGraph.BanLinialConjecture`, $K_{3,3}$ witness, and $3$-copy Petersen connectedness sharpness.

**Literature-linked results**

- *theorem, close match* — Equivalences for Ban–Linial 2-bisections of bridgeless cubic graphs, K_{3,3} bisection witness, and 3-Petersen disconnected counterexample. (49 declarations; Ban & Linial 2016; Lee, Loh & Sudakov 2013; Xu & Yu 2014; Alon, Bollobás, Krivelevich & Sudakov 2003)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Ban & Linial 2016](https://doi.org/10.1002/jgt.21909), *Internal Partitions of Regular Graphs*; [Lee, Loh & Sudakov 2013](https://doi.org/10.1016/j.jctb.2013.06.002), *Bisections of graphs*; [Xu & Yu 2014](https://doi.org/10.1016/j.jctb.2014.01.004), *On judicious bisections of graphs*; [Alon, Bollobás, Krivelevich & Sudakov 2003](https://doi.org/10.1016/s0095-8956(03)00036-4), *Maximum cuts and judicious partitions in graphs without short cycles*


### Bounded-Degree Tree Partitions and Small Dense Subgraphs

`PaperLib.Combinatorics.InternalPartition.TreePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InternalPartition/TreePartition.lean) · 9 public theorems · 0 definitions · 738 lines

This module develops finite rooted-tree decomposition tools and derives a general small dense subgraph theorem for bounded-degree finite simple graphs:

1. **Finite rooted-tree helpers (`SimpleGraph.IsTree.exists_degree_le_one`, `SimpleGraph.IsTree.card_childrenFinset_le`, `SimpleGraph.IsTree.isTree_induce_sector`, `SimpleGraph.IsTree.isTree_induce_compl_sector`)**: every finite tree has a vertex of degree at most `1`; rooting a tree of maximum degree at most `d ≥ 2` at such a vertex bounds every vertex's child count by `d - 1`; and both any rooted sector and the complement of any proper rooted sector induce trees.
2. **Bounded-degree tree partition (`SimpleGraph.IsTree.exists_finpartition_connected_card_between`)**: every finite tree on at least `ℓ ≥ 1` vertices with maximum degree at most `d ≥ 2` admits a `Finpartition` of `Finset.univ` into connected induced subgraphs of order between `ℓ` and `d * ℓ`.
3. **Small dense subgraph theorem (`SimpleGraph.exists_finset_card_le_and_lt_card_edgeFinset_induce`, `SimpleGraph.exists_finset_card_le_and_lt_card_edgeFinset_induce_real`)**: if a finite graph `F` on at most `N` vertices with maximum degree at most `d ≥ 2` satisfies `#F.edgeFinset - Fintype.card V > N ^ 2 / ℓ ^ 2` for an integer `ℓ ≥ 2` (formulated both in exact subtraction-free `ℕ` form and over `ℝ`), then there exists a vertex subset `S` with `#S ≤ 2 * d * ℓ` whose induced subgraph has strictly more edges than vertices.
4. **Concrete nontrivial witnesses (`SimpleGraph.exists_finpartition_pathGraph_six`, `SimpleGraph.exists_small_dense_completeGraph_four`)**: non-vacuity witnesses realizing the tree partition theorem on `pathGraph 6` (`d = 2, ℓ = 2`) and the small dense subgraph theorem on `completeGraph (Fin 4)` (`d = 3, ℓ = 3, N = 4`).

**Main declarations**

- `SimpleGraph.IsTree.exists_degree_le_one`
- `SimpleGraph.IsTree.card_childrenFinset_le`
- `SimpleGraph.IsTree.isTree_induce_sector`
- `SimpleGraph.IsTree.isTree_induce_compl_sector`
- `SimpleGraph.IsTree.exists_finpartition_connected_card_between`
- `SimpleGraph.exists_finset_card_le_and_lt_card_edgeFinset_induce`
- `SimpleGraph.exists_finset_card_le_and_lt_card_edgeFinset_induce_real`
- `SimpleGraph.exists_finpartition_pathGraph_six`
- `SimpleGraph.exists_small_dense_completeGraph_four`

**Literature-linked results**

- *theorem, close match* — Rooted-tree sector decomposition of bounded-degree trees and small dense induced-subgraph existence theorems with P₆ and K₄ witnesses. (9 declarations; Stiebitz 1996; Kaneko 1998; Diwan 2000; Bazgan, Tuza & Vanderpooten 2007)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Stiebitz 1996](https://doi.org/10.1002/(sici)1097-0118(199611)23:3<321::aid-jgt12>3.0.co;2-h), *Decomposing graphs under degree constraints*; [Kaneko 1998](https://doi.org/10.1002/(sici)1097-0118(199801)27:1<7::aid-jgt2>3.0.co;2-u), *On decomposition of triangle-free graphs under degree constraints*; [Diwan 2000](https://doi.org/10.1002/(sici)1097-0118(200004)33:4<237::aid-jgt4>3.0.co;2-a), *Decomposing graphs with girth at least five under degree constraints*; [Bazgan, Tuza & Vanderpooten 2007](https://doi.org/10.1016/j.dam.2006.10.005), *Efficient algorithms for decomposing graphs under degree constraints*; [Bollobás & Scott 1999](https://doi.org/10.1007/s004939970002), *Exact Bounds for Judicious Partitions of Graphs*


