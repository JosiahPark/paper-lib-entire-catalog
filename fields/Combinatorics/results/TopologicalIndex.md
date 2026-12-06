# Topological Index

Area `PaperLib.Combinatorics.TopologicalIndex` of DeepMind's PaperLib: 47 modules, 2,414 public theorems, 223 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AltGraftSplit` | 5 | Split Decomposition and Graft Recombination for Alternating Greedy Trees |
| `AltGreedyExtremal` | 3 | Alternating Greedy Tree Minimization for Crossing Kernels |
| `AltGreedyTree` | 59 | Vertex-Identification Tree Grafting and Alternating Greedy Trees |
| `AtomBondConnectivity` | 27 | Atom-Bond Connectivity Index |
| `AtomBondStar` | 16 | Double Stars and Clique-Star Graphs for the Atom-Bond Sum-Connectivity Index |
| `AtomBondSum` | 24 | Atom-Bond Sum-Connectivity Index of Finite Simple Graphs |
| `AtomBondTuran` | 9 | Complete Joins and Turán Graphs for the Atom-Bond Sum-Connectivity Index |
| `AugmentedSombor` | 36 | Augmented Sombor Index of Finite Simple Graphs |
| `BondIncidentDegree` | 22 | Bond-Incident-Degree Indices, Single-Edge Insertion, and Extremal Trees |
| `Closeness` | 51 | Generalized Closeness, Closeness, and Tree Distance Invariants |
| `Coindex` | 83 | Degree-Based Topological Coindices and General First Zagreb Index |
| `Complement` | 29 | Complement and Single-Edge Surgery for Zagreb Indices |
| `ComplementaryZagreb` | 39 | Complementary Second Zagreb Index |
| `Connection` | 44 | Second Vertex Degrees and Zagreb Connection Indices |
| `DeCaen` | 19 | De Caen's Upper Bound for the First Zagreb Index |
| `Degree` | 221 | Degree-Based Additive and Multiplicative Topological Indices |
| `DegreePair` | 27 | Edge Degree-Pair Multiplicities and Incidence Identities |
| `DegreePairExt` | 21 | Edge-Degree Multiplicities: Incidence Identities and Tree LP Dual Gap Decomposition |
| `Distance` | 65 | Distance-Based Topological Indices on Finite Simple Graphs |
| `FuzzyGraph` | 54 | Fuzzy Graphs and Fuzzy Topological Indices |
| `FuzzyOperations` | 39 | Fuzzy Graph Operations, Average Degree, and Fuzzy Regularity |
| `GeneralizedZagreb` | 55 | Generalized Zagreb Index and Bridge-Join Splitting |
| `GraftReduction` | 2 | Grafting Reduction Stages for Alternating Greedy Tree Minimization |
| `GreedyExtremal` | 16 | Rooted-Tree Switch Helpers and Greedy Tree Maximization |
| `GreedyTree` | 51 | Breadth-First Greedy Trees and Finite Tree Isomorphism Helpers |
| `HyperZagreb` | 51 | First Hyper-Zagreb and Reduced Second Zagreb Indices |
| `HyperbolicSombor` | 98 | Hyperbolic Sombor, Complementary Diminished Sombor, and Diminished Sombor Indices |
| `Irregularity` | 75 | Graph Irregularity Measures and Degree Variance |
| `KulliBasava` | 42 | Kulli-Basava Topological Indices and Zagreb Bounds |
| `LeafWeighting` | 16 | Leaf Weightings, Antitone Pair Matching, and Star Leaf-Neighbor Counts |
| `Operations` | 27 | Degree-Based Topological Indices Under Join and Corona Graph Operations |
| `Parametric` | 92 | Parametric Degree-Based Topological Indices and the Hansen–Vukičević Ratio |
| `PeripheralWiener` | 86 | Graph Peripheries, Peripheral and Terminal Wiener Indices, and Tree Cut Formulas |
| `PowerIrregularity` | 67 | Total Power $\sigma$-Irregularity of Graphs and Sequences |
| `Randic` | 61 | Component Regularity, Biregular Graphs, and Generalised Randić Indices |
| `Ratio` | 111 | Degree-Ratio Topological Indices and Semiregular Bipartite Graphs |
| `Revan` | 232 | Revan Vertex Degrees and Revan Topological Indices |
| `SecondSombor` | 41 | The Second Sombor Index and Extremal Graph and Tree Bounds |
| `Sigma` | 25 | Sigma-Irregularity Index |
| `SomborVariants` | 64 | Elliptic Sombor and Euler Sombor Topological Indices |
| `SteinerWiener` | 16 | Distance-Based Topological Indices: The Steiner Wiener Index |
| `Szeged` | 28 | Szeged Index of Trees and Graph Substitutions |
| `TreeSwitch` | 93 | Degree Sequences, Crossing Kernels, and Tree-Preserving Edge Switches |
| `VertexFunction` | 59 | Vertex-Degree-Function Topological Indices and Degree Counts |
| `WangExtremal` | 10 | Wang's Extremal Tree Theorem for Crossing Kernels |
| `WienerPolarity` | 33 | Distance-Pair Counts and the Wiener Polarity Index |
| `ZerothOrder` | 70 | Zeroth-Order General Randić Index and Discrete Power Majorization |

### Split Decomposition and Graft Recombination for Alternating Greedy Trees

`PaperLib.Combinatorics.TopologicalIndex.AltGraftSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/AltGraftSplit.lean) · 5 public theorems · 0 definitions · 1,065 lines

Reusable infrastructure (under standard Lean axioms) supporting the recursive grafting step of Hua Wang's (2014) alternating greedy minimization theorem on finite simple trees:

1. **Leaf-weighting transport**: `SimpleGraph.LeafWeighting.comp_iso`.
2. **Split decomposition & invariants**: `SimpleGraph.edgeWeightSum_split_decomp` and `SimpleGraph.splitTree_graft_invariants`, decomposing a graft-reduced tree `T'` along `r ~ u_B` into its branch subtree `B`, top neighbor sum over `K`, and outside-leaf contribution over `L_T`.
3. **Leaf swapping & graft recombination**: `SimpleGraph.leaf_swap_edgeWeightSum_le` and `SimpleGraph.altGreedyStar_graft_edgeWeightSum_eq`, swapping `q` onto the minimum-neighbor-degree leaf `v` of `S` and grafting `altGreedyStar (q - 1) cs` at `v` with exact weighted edge sum.

**Main declarations**

- `SimpleGraph.LeafWeighting.comp_iso`.
- `SimpleGraph.edgeWeightSum_split_decomp`, `SimpleGraph.splitTree_graft_invariants`.
- `SimpleGraph.leaf_swap_edgeWeightSum_le`, `SimpleGraph.altGreedyStar_graft_edgeWeightSum_eq`.

**Literature-linked results**

- *theorem, close match* — Establishes leaf-weighting transport and tree-graft invariants underlying alternating greedy minimization of crossing kernels. (5 declarations; Andriantiana, Wagner & Wang 2013; Wiener 1947)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*


### Alternating Greedy Tree Minimization for Crossing Kernels

`PaperLib.Combinatorics.TopologicalIndex.AltGreedyExtremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/AltGreedyExtremal.lean) · 3 public theorems · 0 definitions · 610 lines

Reusable theory (under standard Lean axioms) proving Hua Wang's (2014) minimization theorem for alternating greedy trees under crossing kernels `SimpleGraph.IsCrossingKernel` on finite simple trees:

1. **Star base minimization (`altGreedy_star_min`)**: transforms any tree realizing `d` with `d.dropLast.length ≤ d.getLast` into a two-level star centered at a minimum-degree internal node and antitone on leaf-neighbor degrees.
2. **Inductive minimization**: combines `edgeWeightSum_split_decomp`, `splitTree_graft_invariants`, `leaf_swap_edgeWeightSum_le`, and `altGreedyStar_graft_edgeWeightSum_eq` to establish `A.edgeDegreeSum f hf.symm ≤ T.edgeDegreeSum f hf.symm` across all alternating greedy trees `A` and trees `T` sharing an internal or full degree sequence.

**Main declarations**

- `SimpleGraph.isAltGreedyTree_edgeDegreeSum_le`
- `SimpleGraph.altGreedyTree_edgeDegreeSum_le`
- `SimpleGraph.isAltGreedyTree_edgeDegreeSum_le_of_sameDegreeSeq`

**Literature-linked results**

- *theorem, close match* — Proves the alternating greedy minimization theorem for tree edge-weight sums under crossing kernels. (3 declarations; Andriantiana, Wagner & Wang 2013; Randić 1975)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Randić 1975](https://doi.org/10.1021/ja00856a001), *Characterization of molecular branching*


### Vertex-Identification Tree Grafting and Alternating Greedy Trees

`PaperLib.Combinatorics.TopologicalIndex.AltGreedyTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/AltGreedyTree.lean) · 59 public theorems · 15 definitions · 1,489 lines

Reusable theory (under standard Lean axioms) of vertex-identification tree grafting, two-level alternating greedy stars, and the recursive class of alternating greedy trees for an internal degree sequence `d : List ℕ` (following Wang's rules `(a1)–(a3)`):

1. **Vertex-identification grafting (`SimpleGraph.graftAtLeaf`)**: identification map `SimpleGraph.graftEmb`, edge-set decomposition `SimpleGraph.graftEdgeEquiv`, tree preservation `SimpleGraph.isTree_graftAtLeaf`, exact vertex degrees and `SimpleGraph.internalDegreeMultiset_graftAtLeaf`, and topological sum decompositions `SimpleGraph.edgeWeightSum_graftAtLeaf` and `SimpleGraph.edgeDegreeSum_graftAtLeaf_of_degree_eq_one`.
2. **Two-level stars (`SimpleGraph.altGreedyStar`)**: finite two-level stars with prescribed root degree `k` and child internal degrees `cs`, tree proof `SimpleGraph.isTree_altGreedyStar`, exact degree formulas, and `SimpleGraph.internalDegreeMultiset_altGreedyStar`.
3. **Alternating greedy trees (`SimpleGraph.IsAltGreedyTree`, `SimpleGraph.altGreedyTree`)**: inductive predicate `SimpleGraph.IsAltGreedyCore` and universe-polymorphic `SimpleGraph.IsAltGreedyTree`, canonical realization `SimpleGraph.altGreedyTree` on `Fin (greedyTreeOrder d)`, isomorphism invariance, internal degree multiset, and index invariance `SimpleGraph.IsAltGreedyTree.edgeDegreeSum_eq` across all non-isomorphic realizations.
4. **Concrete `[Nontrivial]` witnesses**: realizations on `⊤ : SimpleGraph (Fin 2)`, `clawGraph 3`, and `quartetTree`, together with two non-isomorphic alternating greedy trees `SimpleGraph.altWitnessA` and `SimpleGraph.altWitnessB` for `[4, 3, 3, 3, 2, 2]` sharing identical `edgeDegreeSum` and `edgeDegreeCount`.

**Main declarations**

- `SimpleGraph.graftEmb`, `SimpleGraph.graftAtLeaf`, `SimpleGraph.Iso.graftAtLeaf`, `SimpleGraph.graftEdgeEquiv`, `SimpleGraph.isTree_graftAtLeaf`, `SimpleGraph.card_graftAtLeaf`, `SimpleGraph.degree_graftAtLeaf_inl`, `SimpleGraph.degree_graftAtLeaf_inr`, `SimpleGraph.edgeWeightSum_graftAtLeaf`, `SimpleGraph.edgeDegreeSum_graftAtLeaf_of_degree_eq_one`, `SimpleGraph.internalDegreeMultiset_graftAtLeaf`.
- `SimpleGraph.AltGreedyStarVert`, `SimpleGraph.altGreedyStarRoot`, `SimpleGraph.altGreedyStar`, `SimpleGraph.isTree_altGreedyStar`, `SimpleGraph.degree_altGreedyStar_root`, `SimpleGraph.degree_altGreedyStar_inl`, `SimpleGraph.degree_altGreedyStar_inr`, `SimpleGraph.internalDegreeMultiset_altGreedyStar`.
- `SimpleGraph.IsAltGreedyCore`, `SimpleGraph.IsAltGreedyTree`, `SimpleGraph.altGreedyTree`, `SimpleGraph.isAltGreedyTree_altGreedyTree`, `SimpleGraph.isTree_altGreedyTree`, `SimpleGraph.internalDegreeMultiset_altGreedyTree`, `SimpleGraph.IsAltGreedyTree.edgeDegreeSum_eq`, `SimpleGraph.IsAltGreedyTree.edgeDegreeCount_eq`.
- `SimpleGraph.isAltGreedyTree_top_fin_two`, `SimpleGraph.isAltGreedyTree_clawGraph_three`, `SimpleGraph.isAltGreedyTree_quartetTree`, `SimpleGraph.altWitnessA`, `SimpleGraph.altWitnessB`, `SimpleGraph.isEmpty_iso_altWitnessA_altWitnessB`.

**Literature-linked results**

- *theorem, close match* — Establishes existence, isomorphism invariance, and degree-sequence invariants for alternating greedy trees. (59 declarations; Andriantiana, Wagner & Wang 2013; Bender & Canfield 1978)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Todeschini & Consonni 2000](https://doi.org/10.1002/9783527613106), *Handbook of Molecular Descriptors*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Bender & Canfield 1978](https://doi.org/10.1016/0097-3165(78)90059-6), *The asymptotic number of labeled graphs with given degree sequences*


### Atom-Bond Connectivity Index

`PaperLib.Combinatorics.TopologicalIndex.AtomBondConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/AtomBondConnectivity.lean) · 27 public theorems · 5 definitions · 485 lines

Unified (under standard Lean axioms) theory of the **atom-bond connectivity index** ($ABC$ index, Estrada, Torres, Rodríguez, and Gutman 1998) on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Definition and bridges**: `SimpleGraph.abcIndex`, $$ABC(G) = \sum_{\{u, v\} \in E(G)} \sqrt{\frac{d_u + d_v - 2}{d_u d_v}},$$ definitional expansion (`SimpleGraph.abcIndex_def`), unordered edge-finset expansion (`SimpleGraph.abcIndex_eq_sum_edgeFinset`), and bridge to `SimpleGraph.degreeTopologicalIndex` (`SimpleGraph.abcIndex_eq_degreeTopologicalIndex`).
2. **Basic bounds, invariance, and disjoint unions**: vanishing on `⊥` (`SimpleGraph.abcIndex_bot`) and subsingleton vertex types (`SimpleGraph.abcIndex_eq_zero_of_subsingleton`), nonnegativity (`SimpleGraph.abcIndex_nonneg`), strict positivity on nonempty graphs with $d_u + d_v > 2$ on every edge (`SimpleGraph.abcIndex_pos`), edge-count and quadratic vertex-count upper bounds (`SimpleGraph.abcIndex_le_card_edgeFinset`, `SimpleGraph.abcIndex_lt_card_edgeFinset`, `SimpleGraph.abcIndex_le_card_sq`), isomorphism invariance (`SimpleGraph.Iso.abcIndex_eq`), and additivity under disjoint union (`SimpleGraph.abcIndex_sum`).
3. **Regular, complete, cycle, star, and path evaluations**: closed-form formulas for `d`-regular graphs (`SimpleGraph.IsRegularOfDegree.abcIndex_eq`, `SimpleGraph.IsRegularOfDegree.abcIndex_eq_of_pos`, `SimpleGraph.IsRegular.abcIndex_eq_minDegree`), complete graphs `⊤` (`SimpleGraph.abcIndex_top`, `SimpleGraph.abcIndex_top_of_two_le`), cycle graphs (`SimpleGraph.abcIndex_cycleGraph`), star graphs (`SimpleGraph.abcIndex_starGraph`, `SimpleGraph.abcIndex_starGraph_of_two_le`), and path graphs across all cases (`SimpleGraph.abcIndex_pathGraph_zero`, `SimpleGraph.abcIndex_pathGraph_one`, `SimpleGraph.abcIndex_pathGraph_two`, `SimpleGraph.abcIndex_pathGraph`, `SimpleGraph.abcIndex_pathGraph_of_ne_two`), plus concrete `Fin 4` witnesses (`SimpleGraph.abcIndex_starGraph_fin_four`, `SimpleGraph.abcIndex_pathGraph_four`).

**Public declarations** (extracted from source; the module docstring lists none)

`abcIndex`, `abcIndex_def`, `abcIndex_eq_sum_edgeFinset`, `abcIndex_eq_degreeTopologicalIndex`, `abcIndex_eq_zero_of_subsingleton`, `abcIndex_nonneg`, `abcIndex_pos`, `abcIndex_le_card_edgeFinset`, `abcIndex_lt_card_edgeFinset`, `abcIndex_le_card_sq`, `abcIndex_bot`, `Iso.abcIndex_eq`, `abcIndex_sum`, `IsRegularOfDegree.abcIndex_eq`, `IsRegularOfDegree.abcIndex_eq_of_pos`, `IsRegular.abcIndex_eq_minDegree`, `abcIndex_top`, `abcIndex_top_of_two_le`, `abcIndex_cycleGraph`, `abcIndex_starGraph`, `abcIndex_starGraph_of_two_le`, `abcIndex_pathGraph_zero`, `abcIndex_pathGraph_one`, `abcIndex_pathGraph_two`, `abcIndex_pathGraph`, `abcIndex_pathGraph_of_ne_two`, `abcIndex_starGraph_fin_four`, `abcIndex_pathGraph_four`

**Literature-linked results**

- *theorem, close match* — Proves bounds, disjoint-union additivity, regular/complete/star/path/cycle formulas, and ABC index comparisons. (27 declarations; Das 2010; Xing, Zhou & Du 2010; Das & Trinajstić 2010)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Das 2010](https://doi.org/10.1016/j.dam.2010.03.006), *Atom-bond connectivity index of graphs*; [Furtula, Graovac & Vukičević 2010](https://doi.org/10.1007/s10910-010-9677-3), *Augmented Zagreb index*; [Xing, Zhou & Du 2010](https://doi.org/10.1016/j.dam.2010.05.015), *Further results on atom-bond connectivity index of trees*; [Das & Trinajstić 2010](https://doi.org/10.1016/j.cplett.2010.07.097), *Comparison between first geometric-arithmetic index and atom-bond connectivity index*


### Double Stars and Clique-Star Graphs for the Atom-Bond Sum-Connectivity Index

`PaperLib.Combinatorics.TopologicalIndex.AtomBondStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/AtomBondStar.lean) · 16 public theorems · 1 definitions · 591 lines

Reusable (under standard Lean axioms) dart-sum evaluation helpers, ABS formulas on canonical double stars `SimpleGraph.doubleStar`, and standard clique-star graphs `SimpleGraph.cliqueStarGraph` for `AtomBondSum`:

1. **Dart-sum evaluation (`DartSum`)**:
- `SimpleGraph.two_mul_edgeWeightSum` and `SimpleGraph.two_mul_absIndex`: reducing any edge-weighted sum or ABS index to a double sum over `G.neighborFinset`.
2. **Canonical double stars (`DoubleStar`)**:
- Exact ABS evaluation on `SimpleGraph.doubleStar` (`SimpleGraph.absIndex_doubleStar`), specialization to `SimpleGraph.doubleStar 1 k` (`SimpleGraph.absIndex_doubleStar_one_left`), and the $n$-vertex form `SimpleGraph.doubleStar 1 (n - 3)` (`SimpleGraph.absIndex_doubleStar_one_sub`).
3. **Clique-star graphs $K_m^p$ (`CliqueStar`)**:
- `SimpleGraph.cliqueStarGraph` on `Fin m ⊕ Fin p`, `SimpleGraph.cliqueStarGraph_def`, decidability and adjacency lemmas, connectedness (`SimpleGraph.connected_cliqueStarGraph`), vertex degrees (`SimpleGraph.degree_cliqueStarGraph_inl_zero`, `SimpleGraph.degree_cliqueStarGraph_inl_ne`, `SimpleGraph.degree_cliqueStarGraph_inr`), pendant count (`SimpleGraph.card_pendant_cliqueStarGraph`), and exact ABS formula (`SimpleGraph.absIndex_cliqueStarGraph`).

**Main declarations**

- `SimpleGraph.two_mul_edgeWeightSum`, `SimpleGraph.two_mul_absIndex`.
- `SimpleGraph.absIndex_doubleStar`, `SimpleGraph.absIndex_doubleStar_one_left`, `SimpleGraph.absIndex_doubleStar_one_sub`.
- `SimpleGraph.cliqueStarGraph`, `SimpleGraph.cliqueStarGraph_def`, `SimpleGraph.instDecidableRelCliqueStarGraphAdj`, `SimpleGraph.cliqueStarGraph_adj_inl_inl`, `SimpleGraph.cliqueStarGraph_adj_inl_inr`, `SimpleGraph.cliqueStarGraph_adj_inr_inl`, `SimpleGraph.cliqueStarGraph_adj_inr_inr`, `SimpleGraph.connected_cliqueStarGraph`, `SimpleGraph.degree_cliqueStarGraph_inl_zero`, `SimpleGraph.degree_cliqueStarGraph_inl_ne`, `SimpleGraph.degree_cliqueStarGraph_inr`, `SimpleGraph.card_pendant_cliqueStarGraph`, `SimpleGraph.absIndex_cliqueStarGraph`.

**Literature-linked results**

- *theorem, close match* — Proves dart-sum evaluation lemmas and explicit ABS formulas on double stars and clique-star graphs. (16 declarations; Ali, Furtula, Redžepović & Gutman 2022; Ali, Gutman & Redžepović 2022)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Dias 1993](https://doi.org/10.1007/978-3-642-77894-0), *Molecular Orbital Calculations Using Chemical Graph Theory*; [Ali, Furtula, Redžepović & Gutman 2022](https://doi.org/10.1007/s10910-022-01403-1), *Atom-bond sum-connectivity index*; [Ali, Gutman & Redžepović 2022](https://doi.org/10.47443/ejm.2022.039), *Atom-Bond Sum-Connectivity Index of Unicyclic Graphs and Some Applications*


### Atom-Bond Sum-Connectivity Index of Finite Simple Graphs

`PaperLib.Combinatorics.TopologicalIndex.AtomBondSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/AtomBondSum.lean) · 24 public theorems · 3 definitions · 401 lines

Flags: 1 formalization caveat

Reusable (under standard Lean axioms) foundations for the atom-bond sum-connectivity (ABS) degree kernel and topological index $\mathrm{ABS}(G)$ on finite simple graphs:

1. **ABS degree kernel (`ABSKernel`)**:
- `SimpleGraph.absWeight` ($f(x, y) = \sqrt{(x + y - 2)/(x + y)}$).
- Symmetry, nonnegativity, strict positivity for $x + y > 2$, strict upper bound $f(x, y) < 1$, and monotonicity and strict monotonicity of $f$ in $x + y$ on $x + y \ge 2$.
2. **Atom-bond sum-connectivity index (`ABSIndex`)**:
- `SimpleGraph.absIndex` ($\mathrm{ABS}(G)$) defined via `SimpleGraph.edgeDegreeSum`.
- `@[simp, grind =] absIndex_bot`, `absIndex_nonneg`, `Iso.absIndex_eq`, `IsRegularOfDegree.absIndex_eq`, `absIndex_top`, and `absIndex_starGraph`.
- Spanning-subgraph monotonicity (`SimpleGraph.absIndex_mono`) and strict monotonicity under edge addition on connected graphs (`SimpleGraph.absIndex_lt_absIndex_sup_edge`, `SimpleGraph.absIndex_lt_of_lt`).
3. **Concrete `[Nontrivial]` witnesses (`Witnesses`)**:
- Exact evaluations on $K_3$ and $S_3$.

**Main declarations**

- `SimpleGraph.absWeight`, `SimpleGraph.absWeight_def`, `SimpleGraph.absWeight_comm`, `SimpleGraph.absWeight_nonneg`, `SimpleGraph.absWeight_eq_sqrt_one_sub`, `SimpleGraph.absWeight_self`, `SimpleGraph.absWeight_one_left`, `SimpleGraph.absWeight_pos`, `SimpleGraph.absWeight_eq_zero_of_add_eq_two`, `SimpleGraph.absWeight_lt_one`, `SimpleGraph.absWeight_strictMono_of_add_lt`, `SimpleGraph.absWeight_le_of_add_le`.
- `SimpleGraph.absIndex`, `SimpleGraph.absIndex_def`, `SimpleGraph.absIndex_congr_decidable`, `SimpleGraph.absIndex_bot`, `SimpleGraph.absIndex_nonneg`, `SimpleGraph.Iso.absIndex_eq`, `SimpleGraph.IsRegularOfDegree.absIndex_eq`, `SimpleGraph.absIndex_top`, `SimpleGraph.absIndex_starGraph`, `SimpleGraph.absIndex_mono`, `SimpleGraph.absIndex_lt_absIndex_sup_edge`, `SimpleGraph.absIndex_lt_of_lt`.
- `SimpleGraph.absIndex_top_fin_three`, `SimpleGraph.absIndex_starGraph_fin_four`.

**Literature-linked results**

- *theorem, close match* — Proves positivity, monotonicity, edge-addition variation, and regular/complete/star evaluations of the ABS index. (24 declarations; Ali, Furtula, Redžepović & Gutman 2022; Noureen & Ali 2023; Alraqad, Milovanović, Saber et al. 2024)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Ali, Furtula, Redžepović & Gutman 2022](https://doi.org/10.1007/s10910-022-01403-1), *Atom-bond sum-connectivity index*; [Noureen & Ali 2023](https://doi.org/10.47443/dml.2023.016), *Maximum Atom-Bond Sum-Connectivity Index of n-Order Trees With Fixed Number of Leaves*; [Alraqad, Milovanović, Saber et al. 2024](https://doi.org/10.3934/math.2024182), *Minimum atom-bond sum-connectivity index of trees with a fixed order and/or number of pendent vertices*


### Complete Joins and Turán Graphs for the Atom-Bond Sum-Connectivity Index

`PaperLib.Combinatorics.TopologicalIndex.AtomBondTuran` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/AtomBondTuran.lean) · 9 public theorems · 0 definitions · 833 lines

Reusable (under standard Lean axioms) structural invariants and exact ABS evaluations for complete joins $\overline{K}_\alpha \vee K_m$, complete multipartite graphs, and Turán graphs $T_{n, \chi}$:

1. **Complete joins $\overline{K}_\alpha \vee K_{n - \alpha}$ (`JoinClique`)**:
- Connectedness (`SimpleGraph.connected_join_bot_top`), independence number (`SimpleGraph.indepNum_join_bot_top`), and exact ABS evaluation (`SimpleGraph.absIndex_join_bot_top`, `SimpleGraph.absIndex_join_bot_top_of_lt`).
2. **Complete multipartite and Turán graphs $T_{n, \chi}$ (`TuranABS`)**:
- Exact ABS formula for `SimpleGraph.completeMultipartiteGraphFin` (`SimpleGraph.two_mul_absIndex_completeMultipartiteGraphFin`), balanced multipartite-to-Turán isomorphism (`SimpleGraph.completeMultipartiteGraphFin_iso_turanGraph`), connectedness (`SimpleGraph.connected_turanGraph`), chromatic number (`SimpleGraph.chromaticNumber_turanGraph`), and exact 3-term formula for `SimpleGraph.turanGraph` (`SimpleGraph.absIndex_turanGraph`).

**Main declarations**

- `SimpleGraph.connected_join_bot_top`, `SimpleGraph.indepNum_join_bot_top`, `SimpleGraph.absIndex_join_bot_top`, `SimpleGraph.absIndex_join_bot_top_of_lt`.
- `SimpleGraph.two_mul_absIndex_completeMultipartiteGraphFin`, `SimpleGraph.completeMultipartiteGraphFin_iso_turanGraph`, `SimpleGraph.connected_turanGraph`, `SimpleGraph.chromaticNumber_turanGraph`, `SimpleGraph.absIndex_turanGraph`.

**Literature-linked results**

- *theorem, close match* — Establishes connectedness, clique-freeness, and exact ABS index evaluations for complete joins and Turan graphs. (9 declarations; Ali, Furtula, Redžepović & Gutman 2022; Alraqad, Milovanović, Saber et al. 2024; Motzkin & Straus 1965)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Ali, Furtula, Redžepović & Gutman 2022](https://doi.org/10.1007/s10910-022-01403-1), *Atom-bond sum-connectivity index*; [Alraqad, Milovanović, Saber et al. 2024](https://doi.org/10.3934/math.2024182), *Minimum atom-bond sum-connectivity index of trees with a fixed order and/or number of pendent vertices*; [Motzkin & Straus 1965](https://doi.org/10.4153/cjm-1965-053-6), *Maxima for Graphs and a New Proof of a Theorem of Turán*


### Augmented Sombor Index of Finite Simple Graphs

`PaperLib.Combinatorics.TopologicalIndex.AugmentedSombor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/AugmentedSombor.lean) · 36 public theorems · 4 definitions · 412 lines

Flags: 4 formalization caveats

Theory of the **augmented Sombor ratio** $h(x, y) = \frac{x^2 + y^2}{x + y - 2}$, **augmented Sombor weight** $\sqrt{h(x, y)} = \sqrt{\frac{x^2 + y^2}{x + y - 2}}$, **augmented Sombor edge weight**, and **augmented Sombor index** $\mathrm{ASO}(G)$ on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Augmented Sombor ratio**: `SimpleGraph.augmentedSomborRatio` $$h(x, y) = \frac{x^2 + y^2}{x + y - 2},$$ with definitional unfolding, symmetry, nonnegativity and positivity for $x + y > 2$, diagonal evaluation $h(a, a) = a + 1 + \frac{1}{a - 1}$ for $a > 1$, exact value $h(2, 2) = 4$, and bridge to `SimpleGraph.somborWeight`.
2. **Augmented Sombor weight and edge weight**: `SimpleGraph.augmentedSomborWeight` and `SimpleGraph.augmentedSomborEdgeWeight`, with definitional unfolding, symmetry, unconditional nonnegativity, strict positivity on $x + y > 2$ and on adjacent vertices of graphs with no isolated edge (`SimpleGraph.HasNoIsolatedEdge`), squaring identity, exact value `2` at `(2, 2)`, and ratio-monotonicity lemmas.
3. **Augmented Sombor index**: `SimpleGraph.augmentedSomborIndex` via `SimpleGraph.degreeTopologicalIndex`, with bridges to `degreeTopologicalIndex` and `G.edgeFinset` sums, unconditional nonnegativity, strict positivity on nonempty graphs with no isolated edge, vanishing on `⊥` and subsingleton vertex types, `SimpleGraph.Iso` invariance, regular-graph evaluation, closed-form formulas on complete graphs `⊤` ($n \ge 3$) and cycle graphs `cycleGraph n` ($n \ge 3$), and concrete evaluations on `Fin 3`.

**Main declarations**

- **Ratio**: `SimpleGraph.augmentedSomborRatio`, `SimpleGraph.augmentedSomborRatio_def`, `SimpleGraph.augmentedSomborRatio_comm`, `SimpleGraph.augmentedSomborRatio_eq_somborWeight_sq_div`, `SimpleGraph.augmentedSomborRatio_nonneg`, `SimpleGraph.augmentedSomborRatio_pos`, `SimpleGraph.augmentedSomborRatio_pos_of_one_le`, `SimpleGraph.augmentedSomborRatio_self`, `SimpleGraph.augmentedSomborRatio_two_two`.
- **Real weight**: `SimpleGraph.augmentedSomborWeight`, `SimpleGraph.augmentedSomborWeight_def`, `SimpleGraph.augmentedSomborWeight_comm`, `SimpleGraph.augmentedSomborWeight_nonneg`, `SimpleGraph.augmentedSomborWeight_pos`, `SimpleGraph.augmentedSomborWeight_pos_of_one_le`, `SimpleGraph.sq_augmentedSomborWeight`, `SimpleGraph.augmentedSomborWeight_two_two`, `SimpleGraph.augmentedSomborWeight_le_of_ratio_le`, `SimpleGraph.augmentedSomborWeight_lt_of_ratio_lt`.
- **Graph edge weight**: `SimpleGraph.augmentedSomborEdgeWeight`, `SimpleGraph.augmentedSomborEdgeWeight_def`, `SimpleGraph.augmentedSomborEdgeWeight_comm`, `SimpleGraph.augmentedSomborEdgeWeight_nonneg`, `SimpleGraph.augmentedSomborEdgeWeight_pos`.
- **Graph index**: `SimpleGraph.augmentedSomborIndex`, `SimpleGraph.augmentedSomborIndex_def`, `SimpleGraph.augmentedSomborIndex_eq_degreeTopologicalIndex`, `SimpleGraph.augmentedSomborIndex_eq_sum_edgeFinset`, `SimpleGraph.augmentedSomborIndex_congr_decidable`, `SimpleGraph.augmentedSomborIndex_nonneg`, `SimpleGraph.augmentedSomborIndex_pos`, `SimpleGraph.augmentedSomborIndex_bot`, `SimpleGraph.augmentedSomborIndex_eq_zero_of_subsingleton`, `SimpleGraph.Iso.augmentedSomborIndex_eq`, `SimpleGraph.augmentedSomborIndex_of_isRegularOfDegree`, `SimpleGraph.augmentedSomborIndex_top`, `SimpleGraph.augmentedSomborIndex_cycleGraph`, `SimpleGraph.augmentedSomborIndex_top_fin_three`, `SimpleGraph.augmentedSomborIndex_cycleGraph_three`, `SimpleGraph.augmentedSomborIndex_bot_fin_three`.

**Literature-linked results**

- *theorem, close match* — Proves kernel symmetry, positivity off isolated edges, monotonicity bounds, and regular/complete/cycle/path evaluations. (36 declarations; Gutman 2021; Das, Çevik, Cangul & Shang 2021; Cruz, Gutman & Rada 2021)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Gutman 2021](https://doi.org/10.30538/psrp-odam2021.0047), *Some basic properties of Sombor indices*; [Cruz, Gutman & Rada 2021](https://doi.org/10.1016/j.amc.2021.126018), *Sombor index of chemical graphs*; [Das, Çevik, Cangul & Shang 2021](https://doi.org/10.3390/sym13010140), *On Sombor Index*


### Bond-Incident-Degree Indices, Single-Edge Insertion, and Extremal Trees

`PaperLib.Combinatorics.TopologicalIndex.BondIncidentDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/BondIncidentDegree.lean) · 22 public theorems · 1 definitions · 735 lines

Flags: 1 formalization caveat

Theory (under standard Lean axioms) of degree-based bond-incident-degree (BID) indices on finite simple graphs `G : SimpleGraph V`:

1. Single-edge insertion degree and `edgeDegreeSum` variation (`edgeDegreeSum_sup_edge_sub`).
2. Linear BID decomposition and path/cycle bounds (`bidLinearPhi`, Ali et al.).
3. Star characterizations and Deng et al. upper bound (`edgeDegreeSum_le_star_of_deng_condition`).
4. Concrete `Fin 4` witnesses on `pathGraph 4`, `cycleGraph 4`, and `starGraph (0 : Fin 4)`.

**Main declarations**

- **Single-edge insertion**: `SimpleGraph.degree_sup_edge_left`, `SimpleGraph.degree_sup_edge_right`, `SimpleGraph.degree_sup_edge_of_ne`, `SimpleGraph.edgeDegreeSum_sup_edge_sub`.
- **Linear BID inequality**: `SimpleGraph.bidLinearPhi` (`_def`, `_one_two`, `_two_two`), `SimpleGraph.Connected.not_adj_degree_one_of_three_le_card`, `SimpleGraph.Connected.edgeDegreePairCount_one_one_eq_zero`, `SimpleGraph.Connected.edgeDegreeSum_eq_bidLinear_add_sum`, and `SimpleGraph.Connected.edgeDegreeSum_{ge,eq}_of_bidLinearPhi_pos`, `..._neg`.
- **Star & Deng et al.**: `SimpleGraph.Connected.nonempty_iso_starGraph_of_forall_adj_degree_one_max`, `SimpleGraph.nonempty_iso_starGraph_of_forall_adj_degree_one_card_sub_one`, `SimpleGraph.edgeDegreeSum_le_star_of_deng_condition`, `SimpleGraph.edgeDegreeSum_eq_star_of_deng_condition_iff`.

**Literature-linked results**

- *theorem, close match* — Proves single-edge insertion degree-sum identities, linear BID decompositions, and star/path/cycle extremal bounds. (22 declarations; Furtula, Gutman & Dehmer 2013; Ali, Furtula, Redžepović & Gutman 2022; Das, Elumalai & Balachandran 2021)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Furtula, Gutman & Dehmer 2013](https://doi.org/10.1016/j.amc.2013.03.072), *On structure-sensitivity of degree-based topological indices*; [Vukičević & Furtula 2009](https://doi.org/10.1007/s10910-009-9520-x), *Topological index based on the ratios of geometrical and arithmetical means of end-vertex degrees of edges*; [Ali, Furtula, Redžepović & Gutman 2022](https://doi.org/10.1007/s10910-022-01403-1), *Atom-bond sum-connectivity index*; [Das, Elumalai & Balachandran 2021](https://doi.org/10.1016/j.dam.2021.01.018), *Open problems on the exponential vertex-degree-based topological indices of graphs*


### Generalized Closeness, Closeness, and Tree Distance Invariants

`PaperLib.Combinatorics.TopologicalIndex.Closeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Closeness.lean) · 51 public theorems · 9 definitions · 1,321 lines

Theory (proved under standard Lean axioms) of Dangalchev's generalized closeness and closeness centrality indices together with Gutman's pairwise distance invariant on finite simple graphs `G : SimpleGraph V` (`[Fintype V]`):

1. **Vertex and graph generalized closeness and closeness**: `SimpleGraph.vertexGenCloseness`, `SimpleGraph.genCloseness`, `SimpleGraph.vertexCloseness`, and `SimpleGraph.closeness`, defined via extended shortest-path distance `SimpleGraph.edist` without decidability hypotheses on `V` or `G.Adj`, with edgeless and subsingleton vanishing, nonnegativity, connected erase sums, isomorphism invariance, and spanning-subgraph monotonicity for `0 ≤ α ≤ 1`.
2. **Symmetric pairwise distance invariant**: `SimpleGraph.distInvariant` ($\phi_f(G) = \frac{1}{2}\sum_{u \neq v,\, d(u, v) < \infty} f(d_G(u, v))$), connected-graph rewrites over off-diagonal and strictly ordered pairs, and the bridge `SimpleGraph.genCloseness_eq_two_mul_distInvariant_rpow` for `0 < α`.
3. **Closed-form evaluations on complete, star, and path graphs**: exact formulas for `genCloseness` and `closeness` on `⊤`, `starGraph r`, and `pathGraph n` (uniformly for all `n : ℕ` via integer powers on `closeness_pathGraph`).
4. **Gutman's tree distance-invariant lower bound**: `SimpleGraph.IsTree.distInvariant_ge_pathGraph` proving $\phi_f(P_n) \le \phi_f(T)$ for every `n`-vertex tree $T$ and every function $f$ antitone on $[1, n - 1]$, its corollaries `SimpleGraph.IsTree.genCloseness_ge_pathGraph` and `SimpleGraph.IsTree.closeness_ge_pathGraph`, and the strict `Fin 4` benchmark `SimpleGraph.closeness_starGraph_fin_four_gt_pathGraph_four`.

**Main declarations**

- **Closeness and generalized closeness**: `SimpleGraph.vertexGenCloseness`, `SimpleGraph.genCloseness`, `SimpleGraph.vertexCloseness`, `SimpleGraph.closeness`, `SimpleGraph.vertexGenCloseness_def`, `SimpleGraph.genCloseness_def`, `SimpleGraph.vertexCloseness_def`, `SimpleGraph.closeness_def`, `SimpleGraph.vertexCloseness_eq_vertexGenCloseness_half`, `SimpleGraph.closeness_eq_genCloseness_half`, `SimpleGraph.closeness_eq_sum_vertexCloseness`, `SimpleGraph.vertexGenCloseness_bot`, `SimpleGraph.genCloseness_bot`, `SimpleGraph.vertexCloseness_bot`, `SimpleGraph.closeness_bot`, `SimpleGraph.vertexGenCloseness_eq_zero_of_subsingleton`, `SimpleGraph.genCloseness_eq_zero_of_subsingleton`, `SimpleGraph.vertexCloseness_eq_zero_of_subsingleton`, `SimpleGraph.closeness_eq_zero_of_subsingleton`, `SimpleGraph.vertexGenCloseness_nonneg`, `SimpleGraph.genCloseness_nonneg`, `SimpleGraph.vertexCloseness_nonneg`, `SimpleGraph.closeness_nonneg`, `SimpleGraph.Connected.vertexGenCloseness_eq_sum_erase`, `SimpleGraph.Connected.genCloseness_eq_sum_erase`, `SimpleGraph.Connected.vertexCloseness_eq_sum_erase`, `SimpleGraph.Connected.closeness_eq_sum_erase`, `SimpleGraph.Iso.vertexGenCloseness_eq`, `SimpleGraph.Iso.genCloseness_eq`, `SimpleGraph.Iso.vertexCloseness_eq`, `SimpleGraph.Iso.closeness_eq`, `SimpleGraph.vertexGenCloseness_mono`, `SimpleGraph.genCloseness_mono`, `SimpleGraph.closeness_mono`.
- **Pairwise distance invariant**: `SimpleGraph.distInvariant`, `SimpleGraph.distInvariant_def`, `SimpleGraph.distInvariant_bot`, `SimpleGraph.distInvariant_eq_zero_of_subsingleton`, `SimpleGraph.Iso.distInvariant_eq`, `SimpleGraph.Connected.distInvariant_eq_half_sum_erase`, `SimpleGraph.Connected.distInvariant_eq_sum_lt`, `SimpleGraph.genCloseness_eq_two_mul_distInvariant_rpow`.
- **Complete, star, and path evaluations**: `SimpleGraph.genCloseness_top`, `SimpleGraph.closeness_top`, `SimpleGraph.genCloseness_starGraph`, `SimpleGraph.closeness_starGraph`, `SimpleGraph.dist_pathGraph_eq_add_sub`, `SimpleGraph.genCloseness_pathGraph_eq_sum`, `SimpleGraph.genCloseness_pathGraph`, `SimpleGraph.closeness_pathGraph`.
- **Tree lower bounds and benchmark**: `SimpleGraph.IsTree.distInvariant_ge_pathGraph`, `SimpleGraph.IsTree.genCloseness_ge_pathGraph`, `SimpleGraph.IsTree.closeness_ge_pathGraph`, `SimpleGraph.closeness_pathGraph_four`, `SimpleGraph.closeness_starGraph_fin_four`, `SimpleGraph.closeness_starGraph_fin_four_gt_pathGraph_four`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, isomorphism invariance, edge-addition estimates, and star/path/complete closeness formulas. (49 declarations; Dangalchev 2006; Odabaş & Aytaç 2013; Wiener 1947)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Dangalchev 2006](https://doi.org/10.1016/j.physa.2005.12.020), *Residual closeness in networks*; [Gutman 1994](https://doi.org/10.1021/ci00021a009), *Selected properties of the Schultz molecular topological index*; [Odabaş & Aytaç 2013](https://doi.org/10.3233/fi-2013-835), *Residual Closeness in Cycles and Related Networks*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*


### Degree-Based Topological Coindices and General First Zagreb Index

`PaperLib.Combinatorics.TopologicalIndex.Coindex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Coindex.lean) · 83 public theorems · 5 definitions · 764 lines

Theory (Lean with standard axioms) of complement-graph degree/regularity identities, the general first Zagreb index, general degree-based additive topological coindices, and the four classical additive coindices on finite simple graphs `G : SimpleGraph V`, building on `PaperLib.Combinatorics.TopologicalIndex.Complement` and `PaperLib.Combinatorics.TopologicalIndex.VertexFunction`:

1. **Complement edge-count, degree, and regularity identities**: `SimpleGraph.two_mul_card_edgeFinset_compl_real` ($2|E(\overline{G})| = |V|(|V| - 1) - 2|E(G)|$, valid for all finite vertex types including empty), `SimpleGraph.degree_compl_real` ($d_{\overline{G}}(v) = |V| - 1 - d_G(v)$ in `ℝ`), `SimpleGraph.minDegree_compl_eq_card_sub_one_sub_maxDegree`, `SimpleGraph.maxDegree_compl_eq_card_sub_one_sub_minDegree`, and `SimpleGraph.isRegular_compl_iff` (building on `SimpleGraph.IsRegular.compl` and `SimpleGraph.card_edgeFinset_add_card_edgeFinset_compl`).
2. **General first Zagreb index** $M_1^p(G) = \sum_{u \in V} d_u^p$: `SimpleGraph.generalFirstZagrebIndex`, specializations at $p = 0, 1, 2, 3$ ($|V|$, $2|E(G)|$, $M_1(G)$, $F(G)$), bridge `SimpleGraph.generalFirstZagrebIndex_eq_genZerothOrderRandicIndex`, `Iso` invariance, and regular-graph evaluation.
3. **General degree-based additive coindex** $\overline{X}_w(G) = \sum_{uv \in E(\overline{G})} w(d_u, d_v)$: `SimpleGraph.edgeDegreeCoindexSum`, with complete algebraic/order APIs, complement dart-fiber vertex-sum identity (`SimpleGraph.edgeDegreeCoindexSum_add_eq_sum_compl_degree_mul`), `[δ, Δ]` bounds for monotone kernels, `⊤`/`⊥`/subsingleton/regular evaluations, and `Iso` invariance.
4. **Classical additive coindices**: `SimpleGraph.firstZagrebCoindex` ($\overline{M}_1$), `SimpleGraph.secondZagrebCoindex` ($\overline{M}_2$), `SimpleGraph.somborCoindex` ($\overline{SO}$), and edge-coindex bridge `SimpleGraph.forgottenCoindex_eq_edgeDegreeCoindexSum` for `SimpleGraph.forgottenCoindex` ($\overline{F}$), with Ashrafi–Došlić–Hamzeh identities ($\overline{M}_1(G) = 2|E(G)|(|V| - 1) - M_1(G)$ and $\overline{M}_1(\overline{G}) = \overline{M}_1(G)$), De–Nayeem–Pal forgotten coindex identity ($\overline{F}(G) = (|V| - 1) M_1(G) - F(G)$), Sombor–Zagreb coindex comparisons ($\overline{SO}(G) \le \overline{M}_1(G) \le \sqrt{2}\,\overline{SO}(G)$), `[δ, Δ]` bounds, `⊥`/`⊤`/regular evaluations, and `Iso` invariance.
5. **Concrete `[Nontrivial]` witnesses**: vanishing on $K_3$ and $\overline{K}_3$ (`Fin 3`), and the $C_4$ separation $\overline{SO}(C_4) = 4\sqrt{2} \neq 2\sqrt{2} = SO(\overline{C_4})$.

**Main declarations**

- `SimpleGraph.two_mul_card_edgeFinset_compl_real`, `SimpleGraph.degree_compl_real`, `SimpleGraph.minDegree_compl_eq_card_sub_one_sub_maxDegree`, `SimpleGraph.maxDegree_compl_eq_card_sub_one_sub_minDegree`, `SimpleGraph.isRegular_compl_iff`.
- `SimpleGraph.generalFirstZagrebIndex`, `SimpleGraph.generalFirstZagrebIndex_one`, `SimpleGraph.generalFirstZagrebIndex_two`, `SimpleGraph.generalFirstZagrebIndex_three`, `SimpleGraph.generalFirstZagrebIndex_eq_genZerothOrderRandicIndex`, `SimpleGraph.Iso.generalFirstZagrebIndex_eq`, `SimpleGraph.IsRegularOfDegree.generalFirstZagrebIndex_eq`.
- `SimpleGraph.edgeDegreeCoindexSum`, `SimpleGraph.edgeDegreeCoindexSum_add_eq_sum_compl_degree_mul`, `SimpleGraph.card_compl_mul_minDegree_le_edgeDegreeCoindexSum_of_monotone`, `SimpleGraph.edgeDegreeCoindexSum_le_card_compl_mul_maxDegree_of_monotone`, `SimpleGraph.Iso.edgeDegreeCoindexSum_eq`.
- `SimpleGraph.firstZagrebCoindex`, `SimpleGraph.secondZagrebCoindex`, `SimpleGraph.forgottenCoindex_eq_edgeDegreeCoindexSum`, `SimpleGraph.somborCoindex`, `SimpleGraph.firstZagrebCoindex_eq_sum_compl_degree_mul_degree`, `SimpleGraph.firstZagrebCoindex_eq_two_mul_edges_mul_sub_firstZagrebIndex`, `SimpleGraph.firstZagrebCoindex_compl`, `SimpleGraph.forgottenCoindex_eq_sum_compl_degree_mul_degree_sq`, `SimpleGraph.forgottenCoindex_eq_card_sub_one_mul_firstZagrebIndex_sub_forgottenIndex`, `SimpleGraph.somborCoindex_le_firstZagrebCoindex`, `SimpleGraph.firstZagrebCoindex_le_sqrt_two_mul_somborCoindex`.
- `SimpleGraph.coindices_top_fin_three`, `SimpleGraph.coindices_bot_fin_three`, `SimpleGraph.somborCoindex_cycleGraph_four`, `SimpleGraph.somborIndex_compl_cycleGraph_four`, `SimpleGraph.somborCoindex_cycleGraph_four_ne_somborIndex_compl`.

**Literature-linked results**

- *theorem, close match* — Proves Zagreb and Sombor index-coindex complementarity identities across vertex pairs and graph operations. (83 declarations; Ashrafi, Došlić & Hamzeh 2010; Furtula & Gutman 2015; Gutman 2021)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Ashrafi, Došlić & Hamzeh 2010](https://doi.org/10.1016/j.dam.2010.05.017), *The Zagreb coindices of graph operations*; [Khalifeh, Yousefi-Azari & Ashrafi 2008](https://doi.org/10.1016/j.dam.2008.06.015), *The first and second Zagreb indices of some graph operations*; [Furtula & Gutman 2015](https://doi.org/10.1007/s10910-015-0480-z), *A forgotten topological index*; [Gutman 2021](https://doi.org/10.30538/psrp-odam2021.0047), *Some basic properties of Sombor indices*


### Complement and Single-Edge Surgery for Zagreb Indices

`PaperLib.Combinatorics.TopologicalIndex.Complement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Complement.lean) · 29 public theorems · 0 definitions · 834 lines

Theory (under standard Lean axioms) of the Cauchy–Schwarz regularity defect, complement-graph identities, and single-edge deletion/addition formulas for the first and second Zagreb indices on finite simple graphs `G : SimpleGraph V`:

1. **Cauchy–Schwarz regularity characterization for $M_1(G)$**: exact variance-defect identity $\sum_{v \in V} (|V|\,d_v - 2|E|)^2 = |V|\,(|V|\,M_1(G) - 4|E|^2)$, the unconditional inequality $4|E|^2 \le |V|\,M_1(G)$, the equality characterization $|V|\,M_1(G) = 4|E|^2 \iff G.\mathrm{IsRegular}$ on nonempty graphs, and strict inequality $4|E|^2 < |V|\,M_1(G)$ for non-regular graphs.
2. **Complement-graph Zagreb identities (Das–Gutman 2004, Das–Xu–Nam 2015)**: edge-count conservation $|E(G)| + |E(G^c)| = \binom{|V|}{2}$, closed-form formulas for $M_1(G^c)$ and $M_2(G^c)$ in terms of $|V|$, $|E(G)|$, $M_1(G)$, and $M_2(G)$, and the Das–Xu–Nam difference identity $|V|\,M_2(G^c) - |E(G^c)|\,M_1(G^c) = (|V| - 2)\bigl(\tfrac{|V|}{2} M_1(G) - 2|E(G)|^2\bigr) + (|E(G)|\,M_1(G) - |V|\,M_2(G))$.
3. **Single-edge deletion and addition surgery & regular-graph reconstruction**: exact vertex degrees, edge counts, and $M_1$ formulas under `G.deleteEdges {s(u, v)}` and `G ⊔ edge u v`, closed-form $M_1$ and $M_2$ surgery formulas on $d$-regular graphs, complement regularity (`IsRegular.compl`), and isomorphism reconstruction for regular graphs from single-edge deletions (`IsRegularOfDegree.nonempty_iso_of_deleteEdge_iso`).
4. **Concrete `[Nontrivial]` witnesses on `Fin 3` and `Fin 4`**: explicit Zagreb evaluations on `(⊤ : SimpleGraph (Fin 4))ᶜ`, `(⊤ : SimpleGraph (Fin 4)).deleteEdges {s(0, 1)}`, and strict Cauchy–Schwarz gap on `pathGraph 3`.

**Main declarations**

- `SimpleGraph.sum_card_mul_degree_sub_two_mul_edges_sq`, `SimpleGraph.four_mul_card_edgeFinset_sq_le_card_mul_firstZagrebIndex`, `SimpleGraph.card_mul_firstZagrebIndex_eq_four_mul_sq_iff_isRegular`, `SimpleGraph.four_mul_card_edgeFinset_sq_lt_card_mul_firstZagrebIndex_of_not_isRegular`.
- `SimpleGraph.card_edgeFinset_add_card_edgeFinset_compl`, `SimpleGraph.card_edgeFinset_compl`, `SimpleGraph.firstZagrebIndex_compl`, `SimpleGraph.secondZagrebIndex_compl`, `SimpleGraph.card_mul_secondZagrebIndex_compl_sub`.
- `SimpleGraph.degree_deleteEdge_of_adj`, `SimpleGraph.card_edgeFinset_deleteEdge_of_adj`, `SimpleGraph.firstZagrebIndex_deleteEdge`, `SimpleGraph.degree_sup_edge_of_not_adj`, `SimpleGraph.card_edgeFinset_sup_edge_of_not_adj`, `SimpleGraph.firstZagrebIndex_sup_edge`, `SimpleGraph.IsRegularOfDegree.firstZagrebIndex_deleteEdge`, `SimpleGraph.IsRegularOfDegree.secondZagrebIndex_deleteEdge`, `SimpleGraph.IsRegularOfDegree.firstZagrebIndex_sup_edge`, `SimpleGraph.IsRegularOfDegree.secondZagrebIndex_sup_edge`, `SimpleGraph.IsRegularOfDegree.nonempty_iso_of_deleteEdge_iso`, `SimpleGraph.IsRegular.compl`.
- `SimpleGraph.firstZagrebIndex_compl_top_fin_four`, `SimpleGraph.secondZagrebIndex_compl_top_fin_four`, `SimpleGraph.isRegular_compl_top_fin_four`, `SimpleGraph.firstZagrebIndex_top_deleteEdge_fin_four`, `SimpleGraph.secondZagrebIndex_top_deleteEdge_fin_four`, `SimpleGraph.firstZagrebIndex_cycleFour_sup_edge_fin_four`, `SimpleGraph.secondZagrebIndex_cycleFour_sup_edge_fin_four`, `SimpleGraph.four_mul_card_edgeFinset_sq_lt_card_mul_firstZagrebIndex_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Proves complement Zagreb formulas, variance-defect characterizations of regularity, and edge-deletion/insertion identities. (29 declarations; Gutman & Trinajstić 1972; Khalifeh, Yousefi-Azari & Ashrafi 2008; de Caen 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Todeschini & Consonni 2000](https://doi.org/10.1002/9783527613106), *Handbook of Molecular Descriptors*; [Gutman & Trinajstić 1972](https://doi.org/10.1016/0009-2614(72)85099-1), *Graph theory and molecular orbitals. Total pi-electron energy of alternant hydrocarbons*; [Khalifeh, Yousefi-Azari & Ashrafi 2008](https://doi.org/10.1016/j.dam.2008.06.015), *The first and second Zagreb indices of some graph operations*; [de Caen 1998](https://doi.org/10.1016/s0012-365x(97)00213-6), *An upper bound on the sum of squares of degrees in a graph*


### Complementary Second Zagreb Index

`PaperLib.Combinatorics.TopologicalIndex.ComplementaryZagreb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/ComplementaryZagreb.lean) · 39 public theorems · 1 definitions · 531 lines

Unified (under standard Lean axioms) theory of the **complementary second Zagreb index** $cM_2(G) = \sum_{uv \in E(G)} |d_u^2 - d_v^2|$ on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Definition, basic API, and factorizations**: `SimpleGraph.complementarySecondZagrebIndex` via `SimpleGraph.edgeDegreeSum`, definitional unfolding `complementarySecondZagrebIndex_def`, edge-finset expansion `complementarySecondZagrebIndex_eq_sum_edgeFinset`, factored weight representation $cM_2(G) = \sum_{uv \in E(G)} (d_u + d_v)|d_u - d_v|$, bridge to `SimpleGraph.degreeTopologicalIndex`, `DecidableRel` congruence, nonnegativity, and `⊥` vanishing.
2. **Regularity, completeness, and isomorphism laws**: vanishing on regular, complete (`⊤`), and subsingleton graphs, isomorphism invariance `Iso.complementarySecondZagrebIndex_eq`, edgewise zero/positivity characterizations (`complementarySecondZagrebIndex_eq_zero_iff`, `complementarySecondZagrebIndex_pos_iff`), equivalence with Albertson irregularity vanishing, and connected regularity characterization `Connected.complementarySecondZagrebIndex_eq_zero_iff_isRegular`.
3. **Comparison and degree-extremal bounds**: Albertson comparisons ($2\,\mathrm{irr}(G) \le 3\,\mathrm{irr}(G) \le cM_2(G)$, $2\delta(G)\,\mathrm{irr}(G) \le cM_2(G) \le 2\Delta(G)\,\mathrm{irr}(G)$), quadratic irregularity comparison $\sigma(G) \le cM_2(G)$, forgotten-index domination $cM_2(G) + 2|E(G)| \le F(G)$, `[δ, Δ]` edge and pair bounds, and quartic bound $cM_2(G) \le |V|^4$.
4. **Join decompositions, complete-split graphs, and paths**: general and regular join formulas (`complementarySecondZagrebIndex_join`, `IsRegularOfDegree.complementarySecondZagrebIndex_join`), closed form on complete-split graphs `(⊤ : SimpleGraph (Fin m)).join (⊥ : SimpleGraph (Fin k))` (`K_m + \overline{K}_k`), and unconditional path-graph evaluations (`0` for $n \le 2$, `6` for $n \ge 3$).
5. **Concrete `Fin 3` and `Fin 4` witnesses**: explicit evaluations on `⊤ : SimpleGraph (Fin 3)`, `⊥ : SimpleGraph (Fin 3)`, `(⊤ : SimpleGraph (Fin 1)).join (⊥ : SimpleGraph (Fin 2))`, `pathGraph 3`, and the disconnected zero-index non-regular witness `(starGraph (0 : Fin 4))ᶜ`.

**Main declarations**

- `SimpleGraph.complementarySecondZagrebIndex`, `SimpleGraph.complementarySecondZagrebIndex_def`, `SimpleGraph.complementarySecondZagrebIndex_eq_sum_edgeFinset`, `SimpleGraph.complementarySecondZagrebIndex_eq_edgeDegreeSum_add_mul_abs_sub`, `SimpleGraph.complementarySecondZagrebIndex_eq_degreeTopologicalIndex`, `SimpleGraph.complementarySecondZagrebIndex_congr_decidable`, `SimpleGraph.complementarySecondZagrebIndex_nonneg`, `SimpleGraph.complementarySecondZagrebIndex_bot`.
- `SimpleGraph.IsRegularOfDegree.complementarySecondZagrebIndex_eq_zero`, `SimpleGraph.IsRegular.complementarySecondZagrebIndex_eq_zero`, `SimpleGraph.complementarySecondZagrebIndex_top`, `SimpleGraph.complementarySecondZagrebIndex_eq_zero_of_subsingleton`, `SimpleGraph.Iso.complementarySecondZagrebIndex_eq`, `SimpleGraph.complementarySecondZagrebIndex_eq_zero_iff`, `SimpleGraph.complementarySecondZagrebIndex_eq_zero_iff_albertsonIrregularity_eq_zero`, `SimpleGraph.complementarySecondZagrebIndex_pos_iff`, `SimpleGraph.Connected.complementarySecondZagrebIndex_eq_zero_iff_isRegular`, `SimpleGraph.Connected.complementarySecondZagrebIndex_pos_iff_not_isRegular`.
- `SimpleGraph.two_mul_albertsonIrregularity_le_complementarySecondZagrebIndex`, `SimpleGraph.three_mul_albertsonIrregularity_le_complementarySecondZagrebIndex`, `SimpleGraph.two_mul_minDegree_mul_albertsonIrregularity_le_complementarySecondZagrebIndex`, `SimpleGraph.complementarySecondZagrebIndex_le_two_mul_maxDegree_mul_albertsonIrregularity`, `SimpleGraph.sigmaIrregularity_le_complementarySecondZagrebIndex`, `SimpleGraph.complementarySecondZagrebIndex_add_two_mul_card_edgeFinset_le_forgottenIndex`, `SimpleGraph.complementarySecondZagrebIndex_le_forgottenIndex`, `SimpleGraph.complementarySecondZagrebIndex_le_card_mul_maxDegree_sq_sub`, `SimpleGraph.complementarySecondZagrebIndex_le_choose_two_mul_sq_sub`, `SimpleGraph.complementarySecondZagrebIndex_le_card_pow_four`.
- `SimpleGraph.complementarySecondZagrebIndex_join`, `SimpleGraph.IsRegularOfDegree.complementarySecondZagrebIndex_join`, `SimpleGraph.complementarySecondZagrebIndex_top_join_bot`, `SimpleGraph.complementarySecondZagrebIndex_top_join_bot_of_pos`, `SimpleGraph.complementarySecondZagrebIndex_pathGraph_of_le_two`, `SimpleGraph.complementarySecondZagrebIndex_pathGraph_of_three_le`.
- `SimpleGraph.complementarySecondZagrebIndex_top_fin_three`, `SimpleGraph.complementarySecondZagrebIndex_bot_fin_three`, `SimpleGraph.complementarySecondZagrebIndex_top_one_join_bot_two`, `SimpleGraph.complementarySecondZagrebIndex_pathGraph_three`, `SimpleGraph.complementarySecondZagrebIndex_compl_starGraph_fin_four`, `SimpleGraph.exists_disconnected_complementarySecondZagrebIndex_eq_zero_fin_four`.

**Literature-linked results**

- *theorem, close match* — Proves edge-pair reductions, regularity vanishing, cycle/star/path formulas, and comparison inequalities with Zagreb indices. (39 declarations; Khalifeh, Yousefi-Azari & Ashrafi 2008; Miličević, Nikolić & Trinajstić 2004; Abdo, Dimitrov & Gutman 2019)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Gutman & Trinajstić 1972](https://doi.org/10.1016/0009-2614(72)85099-1), *Graph theory and molecular orbitals. Total pi-electron energy of alternant hydrocarbons*; [Furtula & Gutman 2015](https://doi.org/10.1007/s10910-015-0480-z), *A forgotten topological index*; [Khalifeh, Yousefi-Azari & Ashrafi 2008](https://doi.org/10.1016/j.dam.2008.06.015), *The first and second Zagreb indices of some graph operations*; [Miličević, Nikolić & Trinajstić 2004](https://doi.org/10.1023/b:modi.0000047504.14261.2a), *On reformulated Zagreb indices*; [Abdo, Dimitrov & Gutman 2019](https://doi.org/10.1016/j.amc.2019.04.013), *Graph irregularity and its measures*


### Second Vertex Degrees and Zagreb Connection Indices

`PaperLib.Combinatorics.TopologicalIndex.Connection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Connection.lean) · 44 public theorems · 5 definitions · 564 lines

Unified (under standard Lean axioms) theory of the second vertex degree $\tau_G(v)$ (the number of vertices at shortest-path distance `2` from `v`) and the first and second Zagreb connection indices (leap Zagreb indices, Naji–Soner–First 2017) on finite simple graphs `G : SimpleGraph V` (`[Fintype V]`, with `[DecidableRel G.Adj]` where edge sets or adjacency neighborhoods are used):

1. **Second vertex degree**: `SimpleGraph.secondDegree` ($\tau_G(v)$), definitional unfolding `secondDegree_def`, distance-`2` walk characterization `dist_eq_two_iff`, computable two-hop neighborhood difference formula `secondDegree_eq_card_biUnion_sdiff`, vanishing on `⊥` and `⊤` (`secondDegree_bot`, `secondDegree_top`), cardinality bounds `secondDegree_add_degree_add_one_le_card` and `secondDegree_le_card_sub_one`, isolated-vertex and subsingleton vanishing (`secondDegree_eq_zero_of_degree_eq_zero`, `secondDegree_eq_zero_of_subsingleton`), and graph-isomorphism invariance `Iso.secondDegree_eq`.
2. **Zagreb connection indices (natural and real)**: `SimpleGraph.firstZagrebConnectionIndexNat`, `SimpleGraph.firstZagrebConnectionIndex` ($ZC_1(G) = \sum_{v \in V} \tau_G(v)^2$), `SimpleGraph.secondZagrebConnectionIndexNat`, and `SimpleGraph.secondZagrebConnectionIndex` ($ZC_2(G) = \sum_{\{u, v\} \in E(G)} \tau_G(u)\,\tau_G(v)$), with `ℕ → ℝ` cast bridges (`natCast_firstZagrebConnectionIndexNat`, `natCast_secondZagrebConnectionIndexNat`), nonnegativity, `⊥`/`⊤`/subsingleton vanishing, global polynomial upper bounds (`firstZagrebConnectionIndex_le_card_cube`, `secondZagrebConnectionIndex_le_card_pow_four`), and graph-isomorphism invariance (`Iso.firstZagrebConnectionIndexNat_eq`, `Iso.firstZagrebConnectionIndex_eq`, `Iso.secondZagrebConnectionIndexNat_eq`, `Iso.secondZagrebConnectionIndex_eq`).
3. **Concrete non-degenerate witnesses on `Fin 4`**: explicit evaluations on the four-vertex path `pathGraph 4` ($P_4$, where $\tau_{P_4} \equiv 1$, $ZC_1(P_4) = 4$, and $ZC_2(P_4) = 3$) and the four-cycle `cycleGraph 4` ($C_4$, where $\tau_{C_4} \equiv 1$, $ZC_1(C_4) = 4$, and $ZC_2(C_4) = 4$), illustrating separation of $P_4$ and $C_4$ by $ZC_2$ and non-monotonicity of both indices under spanning-subgraph inclusion $P_4 \le C_4 \le K_4$.

**Main declarations**

- `SimpleGraph.secondDegree`, `SimpleGraph.secondDegree_def`, `SimpleGraph.dist_eq_two_iff`, `SimpleGraph.secondDegree_eq_card_biUnion_sdiff`, `SimpleGraph.secondDegree_bot`, `SimpleGraph.secondDegree_top`, `SimpleGraph.secondDegree_add_degree_add_one_le_card`, `SimpleGraph.secondDegree_le_card_sub_one`, `SimpleGraph.secondDegree_eq_zero_of_degree_eq_zero`, `SimpleGraph.secondDegree_eq_zero_of_subsingleton`, `SimpleGraph.Iso.secondDegree_eq`.
- `SimpleGraph.firstZagrebConnectionIndexNat`, `SimpleGraph.firstZagrebConnectionIndexNat_def`, `SimpleGraph.firstZagrebConnectionIndex`, `SimpleGraph.firstZagrebConnectionIndex_def`, `SimpleGraph.natCast_firstZagrebConnectionIndexNat`, `SimpleGraph.firstZagrebConnectionIndex_nonneg`, `SimpleGraph.firstZagrebConnectionIndexNat_bot`, `SimpleGraph.firstZagrebConnectionIndex_bot`, `SimpleGraph.firstZagrebConnectionIndexNat_top`, `SimpleGraph.firstZagrebConnectionIndex_top`, `SimpleGraph.firstZagrebConnectionIndex_eq_zero_of_subsingleton`, `SimpleGraph.firstZagrebConnectionIndex_le_card_cube`, `SimpleGraph.Iso.firstZagrebConnectionIndexNat_eq`, `SimpleGraph.Iso.firstZagrebConnectionIndex_eq`.
- `SimpleGraph.secondZagrebConnectionIndexNat`, `SimpleGraph.secondZagrebConnectionIndexNat_def`, `SimpleGraph.secondZagrebConnectionIndex`, `SimpleGraph.secondZagrebConnectionIndex_def`, `SimpleGraph.natCast_secondZagrebConnectionIndexNat`, `SimpleGraph.secondZagrebConnectionIndex_nonneg`, `SimpleGraph.secondZagrebConnectionIndexNat_bot`, `SimpleGraph.secondZagrebConnectionIndex_bot`, `SimpleGraph.secondZagrebConnectionIndexNat_top`, `SimpleGraph.secondZagrebConnectionIndex_top`, `SimpleGraph.secondZagrebConnectionIndex_eq_zero_of_subsingleton`, `SimpleGraph.secondZagrebConnectionIndex_le_card_pow_four`, `SimpleGraph.Iso.secondZagrebConnectionIndexNat_eq`, `SimpleGraph.Iso.secondZagrebConnectionIndex_eq`.
- `SimpleGraph.secondDegree_pathGraph_four`, `SimpleGraph.firstZagrebConnectionIndexNat_pathGraph_four`, `SimpleGraph.firstZagrebConnectionIndex_pathGraph_four`, `SimpleGraph.secondZagrebConnectionIndexNat_pathGraph_four`, `SimpleGraph.secondZagrebConnectionIndex_pathGraph_four`, `SimpleGraph.secondDegree_cycleGraph_four`, `SimpleGraph.firstZagrebConnectionIndexNat_cycleGraph_four`, `SimpleGraph.firstZagrebConnectionIndex_cycleGraph_four`, `SimpleGraph.secondZagrebConnectionIndexNat_cycleGraph_four`, `SimpleGraph.secondZagrebConnectionIndex_cycleGraph_four`.

**Literature-linked results**

- *theorem, close match* — Establishes bounds and exact evaluations for leap Zagreb indices on regular, complete, bipartite, cycle, and star graphs. (44 declarations; Gutman, Naji & Soner 2017; Gutman & Trinajstić 1972; Khalifeh, Yousefi-Azari & Ashrafi 2008)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Gutman, Naji & Soner 2017](https://doi.org/10.22049/cco.2017.25949.1059), *On leap Zagreb indices of graphs*; [Gutman & Trinajstić 1972](https://doi.org/10.1016/0009-2614(72)85099-1), *Graph theory and molecular orbitals. Total pi-electron energy of alternant hydrocarbons*; [Khalifeh, Yousefi-Azari & Ashrafi 2008](https://doi.org/10.1016/j.dam.2008.06.015), *The first and second Zagreb indices of some graph operations*


### De Caen's Upper Bound for the First Zagreb Index

`PaperLib.Combinatorics.TopologicalIndex.DeCaen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/DeCaen.lean) · 19 public theorems · 1 definitions · 879 lines

Proof under standard Lean axioms of de Caen's upper bound on the first Zagreb index $M_1(G)$ (D. de Caen, *An upper bound on the sum of squares of degrees in a graph*, Discrete Mathematics **185** (1998), 245–248) and its complete equality classification on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **De Caen slack and structural identities**: `SimpleGraph.deCaenSlack`, defined by $2m^2 + m(n - 1)(n - 2) - (n - 1) M_1(G)$, with `deCaenSlack_def`, isomorphism invariance `Iso.deCaenSlack_eq`, exact vanishing on `⊥`, `⊤`, and `SimpleGraph.starGraph`, and complement invariance `deCaenSlack_compl`.
2. **Exact vertex-deletion recursions**: `sum_firstZagrebIndex_induce_compl_singleton` ($\sum_v M_1(G - v) = (n - 3) M_1(G) + 2m$) and `sum_deCaenSlack_induce_compl_singleton` ($\sum_v \Delta_{\mathrm{dC}}(G - v) = (n - 4) \Delta_{\mathrm{dC}}(G)$).
3. **De Caen's inequality and equality classification**: unconditional nonnegativity `deCaenSlack_nonneg`, the denominator-free bound `mul_firstZagrebIndex_le_deCaen`, the guarded upper bound `firstZagrebIndex_le_deCaen` ($M_1(G) \le \frac{2m^2}{n - 1} + mn - 2m$ for $2 \le n$), full equality characterizations `deCaenSlack_eq_zero_iff` and `firstZagrebIndex_eq_deCaen_iff` (equality holds iff $G$ is $\bot$, $\top$, a star, or a star complement), and the connected classification `Connected.firstZagrebIndex_eq_deCaen_iff` (stars and complete graphs only).
4. **Concrete `[Nontrivial]` and sharpness witnesses on `Fin 4`**: exact equality on `starGraph 0` and `⊤`, strict inequality on `pathGraph 4` ($10 < 12$), and a disconnected equality witness `(starGraph (0 : Fin 4))ᶜ` showing sharpness of the connectedness hypothesis.

**Main declarations**

- `SimpleGraph.deCaenSlack`, `SimpleGraph.deCaenSlack_def`, `SimpleGraph.Iso.deCaenSlack_eq`, `SimpleGraph.deCaenSlack_bot`, `SimpleGraph.deCaenSlack_top`, `SimpleGraph.deCaenSlack_starGraph`, `SimpleGraph.deCaenSlack_compl`.
- `SimpleGraph.sum_firstZagrebIndex_induce_compl_singleton`, `SimpleGraph.sum_deCaenSlack_induce_compl_singleton`.
- `SimpleGraph.deCaenSlack_nonneg`, `SimpleGraph.mul_firstZagrebIndex_le_deCaen`, `SimpleGraph.firstZagrebIndex_le_deCaen`, `SimpleGraph.deCaenSlack_eq_zero_iff`, `SimpleGraph.firstZagrebIndex_eq_deCaen_iff`, `SimpleGraph.Connected.firstZagrebIndex_eq_deCaen_iff`.
- `SimpleGraph.firstZagrebIndex_starGraph_fin_four`, `SimpleGraph.firstZagrebIndex_top_fin_four`, `SimpleGraph.firstZagrebIndex_pathGraph_four`, `SimpleGraph.firstZagrebIndex_pathGraph_four_lt_deCaen`, `SimpleGraph.firstZagrebIndex_compl_starGraph_fin_four`.

**Literature-linked results**

- *theorem, exact match* — Proves de Caen's inequality for the first Zagreb index and characterizes equality via complete/edgeless components and bipartite graphs. (19 declarations; de Caen 1998; Gutman & Trinajstić 1972)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [de Caen 1998](https://doi.org/10.1016/s0012-365x(97)00213-6), *An upper bound on the sum of squares of degrees in a graph*; [Gutman & Trinajstić 1972](https://doi.org/10.1016/0009-2614(72)85099-1), *Graph theory and molecular orbitals. Total pi-electron energy of alternant hydrocarbons*


### Degree-Based Additive and Multiplicative Topological Indices

`PaperLib.Combinatorics.TopologicalIndex.Degree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Degree.lean) · 221 public theorems · 13 definitions · 1,426 lines

Unified (under standard Lean axioms) theory of edge-weighted additive and multiplicative topological indices on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Regularity**: `SimpleGraph.IsRegular`, equivalence with `G.minDegree = G.maxDegree`, and `IsRegular.isRegularOfDegree_minDegree`.
2. **General edge-weighted sums and products**: `SimpleGraph.edgeWeightSum`, `SimpleGraph.edgeDegreeSum`, `SimpleGraph.edgeWeightProd`, `SimpleGraph.edgeDegreeProd`, with complete algebraic/order APIs, dart-fiber vertex-sum and vertex-product identities (with no sign restriction), guarded logarithmic and exponential bridges, bridge to `SimpleGraph.degreeTopologicalIndex`, regular/`⊤` formulas, `Iso` invariance, `[δ, Δ]` bounds, and spanning-subgraph monotonicity.
3. **Classical additive indices**: `SimpleGraph.firstZagrebIndex` ($M_1$), `SimpleGraph.secondZagrebIndex` ($M_2$), `SimpleGraph.forgottenIndex` ($F$), and `SimpleGraph.somborIndex` ($SO$), with bridges to `degreeTopologicalIndex`, vertex-moment identities ($M_1 = \sum d_u^2$, $F = \sum d_u^3$), Cauchy–Schwarz lower bound via `SimpleGraph.averageDegree` ($|V|\,\bar{d}^2 \le M_1$), Sombor–Zagreb comparisons ($SO \le M_1 \le \sqrt{2}\,SO$), polynomial bounds ($M_1, SO \le n^3$; $M_2, F \le n^4$), `[δ, Δ]` bounds, regular/`⊤` formulas, `Iso` invariance, and monotonicity.
4. **Multiplicative indices**: `SimpleGraph.mulFirstZagrebIndex` ($\Pi_1^*$), `SimpleGraph.mulSecondZagrebIndex` ($\Pi_2$), `SimpleGraph.mulForgottenIndex` ($F_\Pi$), and `SimpleGraph.mulSomborIndex` ($SO_\Pi$), with unconditional positivity ($1 \le X_\Pi$), $\Pi_2 = \prod d_u^{d_u}$, $SO_\Pi = \sqrt{F_\Pi}$, $SO_\Pi^2 = F_\Pi$, unconditional logarithmic bridges ($\ln \Pi_2 = \sum d_u \ln d_u$, $\ln SO_\Pi = \tfrac{1}{2}\ln F_\Pi$), monotonicity of $X_\Pi$ and $\ln X_\Pi$, `Iso` invariance, regular/`⊤` formulas, and `[δ, Δ]` power and guarded logarithmic bounds.
5. **Concrete `[Nontrivial]` witnesses**: regularity witnesses and explicit evaluations of all eight indices on `⊤ : SimpleGraph (Fin 3)` ($K_3$) and `⊥ : SimpleGraph (Fin 3)`.

**Main declarations**

- `SimpleGraph.IsRegular`, `SimpleGraph.isRegular_iff`, `SimpleGraph.isRegular_iff_minDegree_eq_maxDegree`, `SimpleGraph.Iso.isRegular_iff`.
- `SimpleGraph.edgeWeightSum`, `SimpleGraph.edgeDegreeSum`, `SimpleGraph.edgeWeightProd`, `SimpleGraph.edgeDegreeProd`, `SimpleGraph.edgeWeightSum_add_eq_sum_degree_mul`, `SimpleGraph.edgeWeightProd_mul_eq_prod_pow`, `SimpleGraph.log_edgeWeightProd`, `SimpleGraph.log_edgeDegreeProd`, `SimpleGraph.degreeTopologicalIndex_eq_edgeDegreeSum`, `SimpleGraph.Iso.edgeDegreeSum_eq`, `SimpleGraph.Iso.edgeDegreeProd_eq`, `SimpleGraph.edgeDegreeSum_mono`, `SimpleGraph.edgeDegreeProd_mono`.
- `SimpleGraph.firstZagrebIndex`, `SimpleGraph.secondZagrebIndex`, `SimpleGraph.forgottenIndex`, `SimpleGraph.somborIndex`, `SimpleGraph.firstZagrebIndex_eq_sum_degree_sq`, `SimpleGraph.forgottenIndex_eq_sum_degree_cube`, `SimpleGraph.card_mul_averageDegree_sq_le_firstZagrebIndex`, `SimpleGraph.somborIndex_le_firstZagrebIndex`, `SimpleGraph.firstZagrebIndex_le_sqrt_two_mul_somborIndex`.
- `SimpleGraph.mulFirstZagrebIndex`, `SimpleGraph.mulSecondZagrebIndex`, `SimpleGraph.mulForgottenIndex`, `SimpleGraph.mulSomborIndex`, `SimpleGraph.mulSecondZagrebIndex_eq_prod_degree_pow_degree`, `SimpleGraph.mulSomborIndex_eq_sqrt_mulForgottenIndex`, `SimpleGraph.sq_mulSomborIndex`, `SimpleGraph.log_mulFirstZagrebIndex`, `SimpleGraph.log_mulSecondZagrebIndex`, `SimpleGraph.log_mulSecondZagrebIndex_eq_sum_degree_mul_log`, `SimpleGraph.log_mulForgottenIndex`, `SimpleGraph.log_mulSomborIndex`, `SimpleGraph.log_mulSomborIndex_eq_half_log_mulForgottenIndex`.

**Literature-linked results**

- *theorem, close match* — Establishes algebraic identities, handshaking reductions, isomorphism invariance, and extremal inequalities across classical degree indices. (221 declarations; Gutman & Trinajstić 1972; Furtula & Gutman 2015; Gutman 2021; Liu, Wang, Wang & Wei 2017)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Gutman & Trinajstić 1972](https://doi.org/10.1016/0009-2614(72)85099-1), *Graph theory and molecular orbitals. Total pi-electron energy of alternant hydrocarbons*; [Furtula & Gutman 2015](https://doi.org/10.1007/s10910-015-0480-z), *A forgotten topological index*; [Gutman 2021](https://doi.org/10.30538/psrp-odam2021.0047), *Some basic properties of Sombor indices*; [Liu, Wang, Wang & Wei 2017](https://doi.org/10.1007/s40840-017-0463-2), *Zagreb Indices and Multiplicative Zagreb Indices of Eulerian Graphs*


### Edge Degree-Pair Multiplicities and Incidence Identities

`PaperLib.Combinatorics.TopologicalIndex.DegreePair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/DegreePair.lean) · 27 public theorems · 2 definitions · 648 lines

Unified (under standard Lean axioms) theory of unordered edge degree-pair multiplicities $m_{i, j}(G) = |\{uv \in E(G) : \{d_u, d_v\} = \{i, j\}\}|$ on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Edge degree-pair multiplicities and basic API**: `SimpleGraph.edgeDegreePairCount` with definitional unfolding `edgeDegreePairCount_def`, symmetry `edgeDegreePairCount_comm`, boundary vanishing (`edgeDegreePairCount_bot`, `edgeDegreePairCount_zero_left`, `edgeDegreePairCount_zero_right`, `edgeDegreePairCount_eq_zero_of_maxDegree_lt_left`, `edgeDegreePairCount_eq_zero_of_maxDegree_lt_right`, `edgeDegreePairCount_eq_zero_of_card_le_left`, `edgeDegreePairCount_eq_zero_of_card_le_right`), positivity/vanishing equivalences (`edgeDegreePairCount_pos_iff_exists_adj`, `edgeDegreePairCount_eq_zero_iff`), regular and complete-graph formulas (`IsRegularOfDegree.edgeDegreePairCount_eq`, `edgeDegreePairCount_top`), and isomorphism invariance (`Iso.edgeDegreePairCount_eq`).
2. **Bounded-degree partition and incidence identities**: for any degree upper bound `B` with `G.maxDegree ≤ B`, edge-set partitioning (`sum_edgeDegreePairCount_eq_card_edgeFinset`), the dart-fiber row-sum identity (`sum_edgeDegreePairCount_row_eq_mul_degreeCount`), its split below/diagonal/above form (`sum_edgeDegreePairCount_split_eq_mul_degreeCount`), the reciprocal degree-pair sum identity (`sum_inv_add_inv_mul_edgeDegreePairCount_eq_sum_degreeCount` and connected nontrivial consequence `sum_inv_add_inv_mul_edgeDegreePairCount_eq_card`), and the grouped-degree reduction (`edgeDegreeSum_eq_sum_edgeDegreePairCount`).
3. **Concrete `[Nontrivial]` witnesses**: explicit evaluations and identity checks on `pathGraph 3` ($P_3$), `⊤ : SimpleGraph (Fin 3)` ($K_3$), and `⊥ : SimpleGraph (Fin 3)` ($\overline{K}_3$).

**Main declarations**

- `SimpleGraph.edgeDegreePairCount`, `SimpleGraph.edgeDegreePairCount_def`, `SimpleGraph.edgeDegreePairCount_comm`, `SimpleGraph.edgeDegreePairCount_bot`, `SimpleGraph.edgeDegreePairCount_zero_left`, `SimpleGraph.edgeDegreePairCount_zero_right`, `SimpleGraph.edgeDegreePairCount_eq_zero_of_maxDegree_lt_left`, `SimpleGraph.edgeDegreePairCount_eq_zero_of_maxDegree_lt_right`, `SimpleGraph.edgeDegreePairCount_eq_zero_of_card_le_left`, `SimpleGraph.edgeDegreePairCount_eq_zero_of_card_le_right`, `SimpleGraph.edgeDegreePairCount_le_card_edgeFinset`, `SimpleGraph.edgeDegreePairCount_pos_iff_exists_adj`, `SimpleGraph.edgeDegreePairCount_eq_zero_iff`, `SimpleGraph.IsRegularOfDegree.edgeDegreePairCount_eq`, `SimpleGraph.edgeDegreePairCount_top`, `SimpleGraph.Iso.edgeDegreePairCount_eq`.
- `SimpleGraph.sum_edgeDegreePairCount_eq_card_edgeFinset`, `SimpleGraph.sum_edgeDegreePairCount_row_eq_mul_degreeCount`, `SimpleGraph.sum_edgeDegreePairCount_split_eq_mul_degreeCount`, `SimpleGraph.sum_inv_add_inv_mul_edgeDegreePairCount_eq_sum_degreeCount`, `SimpleGraph.sum_inv_add_inv_mul_edgeDegreePairCount_eq_card`, `SimpleGraph.edgeDegreeSum_eq_sum_edgeDegreePairCount`.
- `SimpleGraph.edgeDegreePairCount_pathGraph_three_one_two`, `SimpleGraph.edgeDegreePairCount_pathGraph_three_diag`, `SimpleGraph.sum_inv_add_inv_mul_edgeDegreePairCount_pathGraph_three`, `SimpleGraph.edgeDegreePairCount_top_fin_three`, `SimpleGraph.edgeDegreePairCount_bot_fin_three`, `SimpleGraph.sum_inv_add_inv_mul_edgeDegreePairCount_bot_fin_three`.

**Literature-linked results**

- *theorem, close match* — Proves edge-count and Zagreb-moment incidence identities and degree-pair summation formulas for edge-degree topological indices. (27 declarations; Gutman & Trinajstić 1972; Furtula, Gutman & Dehmer 2013; Khalifeh, Yousefi-Azari & Ashrafi 2008)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Gutman & Trinajstić 1972](https://doi.org/10.1016/0009-2614(72)85099-1), *Graph theory and molecular orbitals. Total pi-electron energy of alternant hydrocarbons*; [Furtula, Gutman & Dehmer 2013](https://doi.org/10.1016/j.amc.2013.03.072), *On structure-sensitivity of degree-based topological indices*; [Khalifeh, Yousefi-Azari & Ashrafi 2008](https://doi.org/10.1016/j.dam.2008.06.015), *The first and second Zagreb indices of some graph operations*


### Edge-Degree Multiplicities: Incidence Identities and Tree LP Dual Gap Decomposition

`PaperLib.Combinatorics.TopologicalIndex.DegreePairExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/DegreePairExt.lean) · 21 public theorems · 0 definitions · 777 lines

Reusable extensions (under standard Lean axioms) on top of the canonical ordered endpoint degree pairs `PaperLib.SimpleGraph.edgeOrderedDegrees` and edge-degree multiplicities `PaperLib.SimpleGraph.edgeDegreeCount` (from `PaperLib.Combinatorics.SimpleGraph.MPolynomial.EdgeDegree`) and degree counts `SimpleGraph.degreeCount` (from `PaperLib.Combinatorics.TopologicalIndex.VertexFunction`):

1. **Additional `edgeOrderedDegrees` and `edgeDegreeCount` API**: ordered inequality `edgeOrderedDegrees_fst_le_snd`, diagonal characterization `edgeOrderedDegrees_fst_eq_snd_iff`, pair characterizations `edgeOrderedDegrees_eq_pair_iff` / `edgeOrderedDegrees_eq_pair_iff_of_le`, edge-endpoint degree bounds `one_le_edgeOrderedDegrees_of_mem_edgeFinset` and `edgeOrderedDegrees_le_maxDegree`, isomorphism invariance `Iso.edgeOrderedDegrees_eq`, and edge-count bound `edgeDegreeCount_le_card_edgeFinset`.
2. **Degree-pair incidence and reciprocal identities**: `sum_edgeDegreeCount_incidence` (`m_{i,i}` weighted by `2`, off-diagonal `m_{j,i}` and `m_{i,j}` weighted by `1`, summing to `i * G.degreeCount i`), real-valued `sum_edgeDegreeCount_incidence_real`, `sum_reciprocal_edgeDegreeCount_eq_sum_degreeCount`, and `Connected.sum_reciprocal_edgeDegreeCount_eq_card` (`= |V|` when connected and nontrivial).
3. **Tree LP constraints and dual gap decomposition**: for any finite tree `T` on `n ≥ 2` vertices with `T.maxDegree ≤ B`, `IsTree.sum_edgeDegreeCount_eq_card_sub_one` (`= n - 1`), `IsTree.sum_reciprocal_edgeDegreeCount_eq_card` (`= n`), and for any symmetric kernel `w : ℕ → ℕ → ℝ` and dual multipliers `y₁, y₂ : ℝ`, the dual gap decomposition `IsTree.edgeDegreeSum_eq_dual_decomp`, universal LP bound `IsTree.edgeDegreeSum_le_dual_bound`, and strict complementary slackness characterization `IsTree.edgeDegreeSum_eq_dual_bound_iff`.
4. **Concrete `[Nontrivial]` witnesses**: explicit `edgeDegreeCount` evaluations on `pathGraph 3`, `starGraph (none : Option (Fin 3))`, and `pathGraph 4`.

**Main declarations**

- `SimpleGraph.edgeOrderedDegrees_fst_le_snd`, `SimpleGraph.edgeOrderedDegrees_fst_eq_snd_iff`, `SimpleGraph.edgeOrderedDegrees_eq_pair_iff`, `SimpleGraph.edgeOrderedDegrees_eq_pair_iff_of_le`, `SimpleGraph.one_le_edgeOrderedDegrees_of_mem_edgeFinset`, `SimpleGraph.edgeOrderedDegrees_le_maxDegree`, `SimpleGraph.Iso.edgeOrderedDegrees_eq`, `SimpleGraph.edgeDegreeCount_le_card_edgeFinset`.
- `SimpleGraph.sum_edgeDegreeCount_incidence`, `SimpleGraph.sum_edgeDegreeCount_incidence_real`, `SimpleGraph.sum_reciprocal_edgeDegreeCount_eq_sum_degreeCount`, `SimpleGraph.Connected.sum_reciprocal_edgeDegreeCount_eq_card`.
- `SimpleGraph.IsTree.sum_edgeDegreeCount_eq_card_sub_one`, `SimpleGraph.IsTree.sum_edgeDegreeCount_eq_card_sub_one_real`, `SimpleGraph.IsTree.sum_reciprocal_edgeDegreeCount_eq_card`, `SimpleGraph.IsTree.edgeDegreeSum_eq_dual_decomp`, `SimpleGraph.IsTree.edgeDegreeSum_le_dual_bound`, `SimpleGraph.IsTree.edgeDegreeSum_eq_dual_bound_iff`.
- `SimpleGraph.edgeDegreeCount_pathGraph_three`, `SimpleGraph.edgeDegreeCount_starGraph_three`, `SimpleGraph.edgeDegreeCount_pathGraph_four`.

**Literature-linked results**

- *theorem, close match* — Proves tree LP constraints on ordered edge-degree counts, dual gap bounds, and complementary slackness characterizations. (21 declarations; Furtula, Gutman & Dehmer 2013; Das, Çevik, Cangul & Shang 2021; Bender & Canfield 1978)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Furtula, Gutman & Dehmer 2013](https://doi.org/10.1016/j.amc.2013.03.072), *On structure-sensitivity of degree-based topological indices*; [Das, Çevik, Cangul & Shang 2021](https://doi.org/10.3390/sym13010140), *On Sombor Index*; [Bender & Canfield 1978](https://doi.org/10.1016/0097-3165(78)90059-6), *The asymptotic number of labeled graphs with given degree sequences*


### Distance-Based Topological Indices on Finite Simple Graphs

`PaperLib.Combinatorics.TopologicalIndex.Distance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Distance.lean) · 65 public theorems · 8 definitions · 890 lines

Flags: 2 formalization caveats

Theory (under standard Lean axioms) of distance-based and mixed degree-distance topological indices on finite simple graphs `G : SimpleGraph V`:

1. `SimpleGraph.hyperWienerIndex` ($WW(G) = \frac{1}{4}\sum_{u,v} (d(u,v) + d(u,v)^2)$): `Sym2` sum, $\frac{1}{2}W(G) + \frac{1}{4}\sum D(G)_{uv}^2$, `⊥`/`⊤`/subsingleton/`Iso`, and $\mathrm{ediam} \le 2$ formula.
2. `SimpleGraph.hararyIndex` ($H(G) = \frac{1}{2}\sum_{u,v} d(u,v)^{-1}$): `Sym2` and `distanceMatrix` forms, `⊥`/`⊤`/subsingleton/`Iso`, and $\mathrm{ediam} \le 2$ formula.
3. `SimpleGraph.degreeDistanceIndex` ($DD(G) = \frac{1}{2}\sum_{u,v} (d_u + d_v) d(u,v)$): `Sym2` and transmission identities, `⊥`/`⊤`/subsingleton/`Iso`, and $\mathrm{ediam} \le 2$.
4. `SimpleGraph.gutmanIndex` ($\mathrm{Gut}(G) = \frac{1}{2}\sum_{u,v} d_u d_v d(u,v)$): `Sym2` form, `⊥`/`⊤`/subsingleton/`Iso`, and $\mathrm{ediam} \le 2$ formula.
5. `SimpleGraph.harmonicIndex` ($Hm(G) = \sum_{uv \in E(G)} \frac{2}{d_u + d_v}$) via `SimpleGraph.edgeDegreeSum`.
6. `SimpleGraph.balabanIndex` ($J(G) = \frac{m}{m-n+2}\sum_{uv \in E(G)} (\mathrm{Tr}_G(u)\mathrm{Tr}_G(v))^{-1/2}$): `-1/2` rpow, connected nonnegativity, `⊥`/`⊤`.
7. `SimpleGraph.closerVertexCount`, `SimpleGraph.mostarIndex` ($Mo(G)$): finite-distance reduction, real `edgeWeightSum` bridge, and $\mathrm{ediam} \le 2$ Albertson identity.
8. Concrete `[Nontrivial]` witnesses on `Fin 3` (`⊤`, `⊥`, `pathGraph 3`).

**Public declarations** (extracted from source; the module docstring lists none)

`hyperWienerIndex`, `hyperWienerIndex_def`, `hyperWienerIndex_eq_sum_sym2`, `hyperWienerIndex_eq_half_wienerIndex_add_quarter_sum_sq`, `hyperWienerIndex_bot`, `hyperWienerIndex_nonneg`, `hyperWienerIndex_eq_zero_of_subsingleton`, `Iso.hyperWienerIndex_eq`, `hyperWienerIndex_eq_of_ediam_le_two`, `hyperWienerIndex_top`, `hararyIndex`, `hararyIndex_def`, `hararyIndex_eq_sum_sym2`, `hararyIndex_eq_half_sum_inv_distanceMatrix`, `hararyIndex_bot`, `hararyIndex_nonneg`, `hararyIndex_eq_zero_of_subsingleton`, `Iso.hararyIndex_eq`, `hararyIndex_eq_of_ediam_le_two`, `hararyIndex_top`, `degreeDistanceIndex`, `degreeDistanceIndex_def`, `degreeDistanceIndex_eq_sum_sym2`, `degreeDistanceIndex_eq_sum_degree_mul_transmission`, `degreeDistanceIndex_bot`, `degreeDistanceIndex_nonneg`, `degreeDistanceIndex_eq_zero_of_subsingleton`, `degreeDistanceIndex_top`, `Iso.degreeDistanceIndex_eq`, `degreeDistanceIndex_eq_of_ediam_le_two`, `gutmanIndex`, `gutmanIndex_def`, `gutmanIndex_eq_sum_sym2`, `gutmanIndex_bot`, `gutmanIndex_nonneg`, `gutmanIndex_eq_zero_of_subsingleton`, `gutmanIndex_top`, `Iso.gutmanIndex_eq`, `gutmanIndex_eq_of_ediam_le_two`, `harmonicIndex` …

**Literature-linked results**

- *theorem, close match* — Proves Sym2/transmission reductions, diameter &lt;= 2 formulas, isomorphism invariance, and concrete witnesses. (65 declarations; Klein, Lukovits & Gutman 1995; Plavšić, Nikolić, Trinajstić & Mihalić 1993; Gutman 1994; Zhong 2011)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Klein, Lukovits & Gutman 1995](https://doi.org/10.1021/ci00023a007), *On the Definition of the Hyper-Wiener Index for Cycle-Containing Structures*; [Plavšić, Nikolić, Trinajstić & Mihalić 1993](https://doi.org/10.1007/bf01164638), *On the Harary index for the characterization of chemical graphs*; [Dobrynin & Kochetova 1994](https://doi.org/10.1021/ci00021a008), *Degree Distance of a Graph: A Degree Analog of the Wiener Index*; [Balaban 1982](https://doi.org/10.1016/0009-2614(82)80009-2), *Highly discriminating distance-based topological index*; [Došlić, Martinjak, Škrekovski et al. 2018](https://doi.org/10.1007/s10910-018-0928-z), *Mostar index*; [Gutman 1994](https://doi.org/10.1021/ci00021a009), *Selected properties of the Schultz molecular topological index*; [Zhong 2011](https://doi.org/10.1016/j.aml.2011.09.059), *The harmonic index for graphs*


### Fuzzy Graphs and Fuzzy Topological Indices

`PaperLib.Combinatorics.TopologicalIndex.FuzzyGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/FuzzyGraph.lean) · 54 public theorems · 12 definitions · 626 lines

Flags: 1 formalization caveat

Textbook definitions and basic algebraic/order API (under standard Lean axioms) for finite and infinite fuzzy graphs $\Gamma = (V, \nu, \mu)$ in the sense of Rosenfeld (1975) and Sunitha and Vijayakumar (1999), together with the classical fuzzy degree-based topological indices:

1. **Fuzzy graphs and crisp support**: `SimpleGraph.FuzzyGraph`, vertex membership `vertexMem`, symmetric irreflexive edge membership `edgeMem` bounded by $\min\{\nu(u), \nu(v)\}$, the underlying crisp support simple graph `SimpleGraph.FuzzyGraph.support`, the empty fuzzy graph `SimpleGraph.FuzzyGraph.bot`, and uniform fuzzy lift `SimpleGraph.toFuzzyGraph` of a crisp simple graph.
2. **Fuzzy degree and fuzzy size**: `SimpleGraph.FuzzyGraph.fuzzyDegree` ($\mu_u = \sum_{v \in V} \mu(u, v)$), `SimpleGraph.FuzzyGraph.fuzzySize` ($m_\mu = \frac{1}{2} \sum_{u, v \in V} \mu(u, v)$), the fuzzy handshaking identity `SimpleGraph.FuzzyGraph.sum_fuzzyDegree_eq_two_mul_fuzzySize`, and degree/size upper bounds.
3. **Fuzzy degree-based topological indices**:
- `SimpleGraph.FuzzyGraph.fuzzySomborIndex` ($\mathrm{SO}^\mu(\Gamma) = \sum_{uv \in E(\Gamma)} \mu(u, v) \sqrt{\mu_u^2 + \mu_v^2}$),
- `SimpleGraph.FuzzyGraph.generalFuzzySomborIndex` ($\mathrm{SO}^\mu_\alpha(\Gamma) = \sum_{uv \in E(\Gamma)} (\mu(u, v) \sqrt{\mu_u^2 + \mu_v^2})^\alpha$),
- `SimpleGraph.FuzzyGraph.fuzzyFirstZagrebIndex` ($M_1(\Gamma) = \sum_{u \in V} \mu_u^2$),
- `SimpleGraph.FuzzyGraph.fuzzySecondZagrebIndex` ($M_2(\Gamma) = \sum_{uv \in E(\Gamma)} \mu_u \mu_v$),
- `SimpleGraph.FuzzyGraph.fuzzyRandicIndex` ($R(\Gamma) = \sum_{uv \in E(\Gamma)} \mu(u, v) / \sqrt{\mu_u \mu_v}$),
- `SimpleGraph.FuzzyGraph.fuzzyNirmalaIndex` ($N(\Gamma) = \sum_{uv \in E(\Gamma)} (\mu_u + \mu_v) / \sqrt{\mu_u \mu_v}$), together with nonnegativity, empty-graph evaluations, edge-sum bridges via `SimpleGraph.edgeWeightSum`, and exact evaluation on uniformly weighted simple graphs `SimpleGraph.fuzzySomborIndex_toFuzzyGraph`.

**Main declarations**

- `SimpleGraph.FuzzyGraph`, `SimpleGraph.FuzzyGraph.support`, `SimpleGraph.FuzzyGraph.bot`, `SimpleGraph.toFuzzyGraph`.
- `SimpleGraph.FuzzyGraph.fuzzyDegree`, `SimpleGraph.FuzzyGraph.fuzzySize`, `SimpleGraph.FuzzyGraph.sum_fuzzyDegree_eq_two_mul_fuzzySize`, `SimpleGraph.FuzzyGraph.fuzzyDegree_le_pred_card`, `SimpleGraph.FuzzyGraph.fuzzySize_le_card_choose_two`.
- `SimpleGraph.FuzzyGraph.fuzzySomborIndex`, `SimpleGraph.FuzzyGraph.generalFuzzySomborIndex`, `SimpleGraph.FuzzyGraph.fuzzyFirstZagrebIndex`, `SimpleGraph.FuzzyGraph.fuzzySecondZagrebIndex`, `SimpleGraph.FuzzyGraph.fuzzyRandicIndex`, `SimpleGraph.FuzzyGraph.fuzzyNirmalaIndex`.
- `SimpleGraph.fuzzySomborIndex_toFuzzyGraph`, `SimpleGraph.FuzzyGraph.fuzzySomborIndex_eq_edgeWeightSum`.

**Literature-linked results**

- *theorem, close match* — Proves fuzzy handshaking identities, degree/size upper bounds, nonnegativity, and uniform-lift evaluations. (54 declarations; Sunitha & Vijayakumar 1999; Islam & Pal 2021; El-Ghoul 1993)

**Sources**: [Mordeson & Mathew 2018](https://doi.org/10.1007/978-3-030-04215-8), *Advanced Topics in Fuzzy Graph Theory*; [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Sunitha & Vijayakumar 1999](https://doi.org/10.1016/s0020-0255(98)10066-x), *A characterization of fuzzy trees*; [Islam & Pal 2021](https://doi.org/10.3233/jifs-201293), *First Zagreb index on a fuzzy graph and its application*; [Poulik, Ghorai & Xin 2023](https://doi.org/10.1007/s00500-023-09453-6), *Explication of crossroads order based on Randic index of graph with fuzzy information*; [El-Ghoul 1993](https://doi.org/10.1016/0165-0114(93)90509-g), *Folding of fuzzy graphs and fuzzy spheres*


### Fuzzy Graph Operations, Average Degree, and Fuzzy Regularity

`PaperLib.Combinatorics.TopologicalIndex.FuzzyOperations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/FuzzyOperations.lean) · 39 public theorems · 8 definitions · 680 lines

Flags: 1 formalization caveat

Textbook operations and finite degree/regularity APIs (under standard Lean axioms) for `SimpleGraph.FuzzyGraph` in the sense of Rosenfeld (1975), Mordeson–Nair (2000), and Mordeson–Mathew (2024):

1. **Finite degree, average degree, and regularity extensions**: `fuzzyDegree_eq_sum_erase`, `fuzzyDegree_le_fuzzySize` ($d_\Gamma(v) \le m_\mu$), `averageFuzzyDegree` ($\lambda(\Gamma) = 2 m_\mu / |V|$), `averageFuzzyDegree_le_pred_card`, `sum_fuzzyDegree_sub_average`, and `IsFuzzyRegular` with `IsFuzzyRegular.fuzzyDegree_eq_average`.
2. **Standard fuzzy graph operations and degree formulas**:
- Fuzzy complement `SimpleGraph.FuzzyGraph.complement` ($\mu^c(u, v) = \min(\nu(u), \nu(v)) - \mu(u, v)$ for $u \neq v$), with `fuzzyDegree_complement` and `fuzzyDegree_complement_of_vertexMem_eq_one`.
- Disjoint union `SimpleGraph.FuzzyGraph.disjointUnion` on $V_1 \oplus V_2$, with vertex degree and fuzzy size additivity.
- Fuzzy join `SimpleGraph.FuzzyGraph.fuzzyJoin` on $V_1 \oplus V_2$, with vertex degree formulas `fuzzyDegree_fuzzyJoin_inl` and `fuzzyDegree_fuzzyJoin_inr`.
- Fuzzy Cartesian product `SimpleGraph.FuzzyGraph.cartesianProduct` on $V_1 \times V_2$, with general inequality `fuzzyDegree_cartesianProduct_le`, domination equality `fuzzyDegree_cartesianProduct_eq`, unit-weight specialization, and fuzzy size formula `fuzzySize_cartesianProduct_eq`.
- Fuzzy tensor product `SimpleGraph.FuzzyGraph.tensorProduct` on $V_1 \times V_2$, with exact degree sum `fuzzyDegree_tensorProduct` and left-crisp factorization `fuzzyDegree_tensorProduct_of_left_crisp`.
- Fuzzy lexicographic composition `SimpleGraph.FuzzyGraph.composition` on $V_1 \times V_2$, with domination and unit-weight degree formulas `fuzzyDegree_composition` and `fuzzyDegree_composition_of_vertexMem_eq_one`.

**Main declarations**

- `SimpleGraph.FuzzyGraph.fuzzyDegree_eq_sum_erase`, `SimpleGraph.FuzzyGraph.fuzzyDegree_le_fuzzySize`, `SimpleGraph.FuzzyGraph.averageFuzzyDegree`, `SimpleGraph.FuzzyGraph.averageFuzzyDegree_def`, `SimpleGraph.FuzzyGraph.averageFuzzyDegree_eq_sum_div`, `SimpleGraph.FuzzyGraph.averageFuzzyDegree_nonneg`, `SimpleGraph.FuzzyGraph.averageFuzzyDegree_le_pred_card`, `SimpleGraph.FuzzyGraph.sum_fuzzyDegree_sub_average`, `SimpleGraph.FuzzyGraph.IsFuzzyRegular`, `SimpleGraph.FuzzyGraph.isFuzzyRegular_iff`, `SimpleGraph.FuzzyGraph.IsFuzzyRegular.fuzzyDegree_eq_average`.
- `SimpleGraph.FuzzyGraph.complement`, `SimpleGraph.FuzzyGraph.complement_vertexMem`, `SimpleGraph.FuzzyGraph.complement_edgeMem_of_ne`, `SimpleGraph.FuzzyGraph.fuzzyDegree_complement`, `SimpleGraph.FuzzyGraph.fuzzyDegree_complement_of_vertexMem_eq_one`.
- `SimpleGraph.FuzzyGraph.disjointUnion`, `SimpleGraph.FuzzyGraph.fuzzyDegree_disjointUnion_inl`, `SimpleGraph.FuzzyGraph.fuzzyDegree_disjointUnion_inr`, `SimpleGraph.FuzzyGraph.fuzzySize_disjointUnion`.
- `SimpleGraph.FuzzyGraph.fuzzyJoin`, `SimpleGraph.FuzzyGraph.fuzzyDegree_fuzzyJoin_inl`, `SimpleGraph.FuzzyGraph.fuzzyDegree_fuzzyJoin_inr`.
- `SimpleGraph.FuzzyGraph.cartesianProduct`, `SimpleGraph.FuzzyGraph.fuzzyDegree_cartesianProduct_le`, `SimpleGraph.FuzzyGraph.fuzzyDegree_cartesianProduct_eq`, `SimpleGraph.FuzzyGraph.fuzzyDegree_cartesianProduct_of_vertexMem_eq_one`, `SimpleGraph.FuzzyGraph.fuzzySize_cartesianProduct_eq`.
- `SimpleGraph.FuzzyGraph.tensorProduct`, `SimpleGraph.FuzzyGraph.fuzzyDegree_tensorProduct`, `SimpleGraph.FuzzyGraph.fuzzyDegree_tensorProduct_of_left_crisp`.
- `SimpleGraph.FuzzyGraph.composition`, `SimpleGraph.FuzzyGraph.fuzzyDegree_composition`, `SimpleGraph.FuzzyGraph.fuzzyDegree_composition_of_vertexMem_eq_one`.

**Literature-linked results**

- *theorem, close match* — Proves exact vertex fuzzy degree and size formulas across binary fuzzy graph operations and product constructions. (39 declarations; Sunitha & Vijayakumar 1999; El-Ghoul 1993; Poulik, Ghorai & Xin 2023)

**Sources**: [Mordeson & Mathew 2018](https://doi.org/10.1007/978-3-030-04215-8), *Advanced Topics in Fuzzy Graph Theory*; [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Sunitha & Vijayakumar 1999](https://doi.org/10.1016/s0020-0255(98)10066-x), *A characterization of fuzzy trees*; [El-Ghoul 1993](https://doi.org/10.1016/0165-0114(93)90509-g), *Folding of fuzzy graphs and fuzzy spheres*; [Islam & Pal 2021](https://doi.org/10.3233/jifs-201293), *First Zagreb index on a fuzzy graph and its application*; [Poulik, Ghorai & Xin 2023](https://doi.org/10.1007/s00500-023-09453-6), *Explication of crossroads order based on Randic index of graph with fuzzy information*


### Generalized Zagreb Index and Bridge-Join Splitting

`PaperLib.Combinatorics.TopologicalIndex.GeneralizedZagreb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/GeneralizedZagreb.lean) · 55 public theorems · 5 definitions · 795 lines

Theory under standard Lean axioms of the generalized Zagreb index (degree-power moment) $Z_G^{(k)} = \sum_{v \in V} d_G(v)^k$ on finite simple graphs `G : SimpleGraph V`, together with the single-bridge join construction `SimpleGraph.joinRootEdge` and degree-split identities:

1. **Generalized Zagreb index**: `SimpleGraph.generalizedZagrebIndex` with complete API covering order `0` (`Fintype.card V`), edgeless (`⊥`), empty/subsingleton, small orders `1` (`2 * |E|`), `2` (`firstZagrebIndex`), and `3` (`forgottenIndex`), the successor and `1 ≤ k`-guarded edge-degree-sum formulas (`generalizedZagrebIndex_succ_eq_edgeDegreeSum`, `generalizedZagrebIndex_eq_edgeDegreeSum`), nonnegativity, spanning-subgraph monotonicity, graph-isomorphism invariance, regular and complete-graph evaluations, `[δ, Δ]` bounds, and global upper bounds (`≤ |V| * (|V| - 1)^k ≤ |V|^(k + 1)`).
2. **Single-bridge join**: `SimpleGraph.joinRootEdge` on `V₁ ⊕ V₂` joining roots `r₁ : V₁` and `r₂ : V₂` by a single bridge edge, with `DecidableRel` instance, `@[simp]` adjacency characterizations, symmetry and functorial isomorphisms, root-edge bridge certificate, `IsTree.joinRootEdge`, exact vertex degrees (`degree_joinRootEdge_inl`, `degree_joinRootEdge_inr`), and edge count.
3. **Degree-split and bridge-join identities**: `SimpleGraph.generalizedZagrebIndex_eq_of_degree_split` and `SimpleGraph.generalizedZagrebIndex_eq_add_sum_choose_of_degree_split` for arbitrary degree-split equivalences `e : V ≃ V₁ ⊕ V₂`, their specializations to `joinRootEdge`, and exact lower-bound inequalities (`+ 2 ≤` for `1 ≤ k`).
4. **Concrete `[Nontrivial]` witnesses on `Fin 3`**: complete graph `K_3` (`⊤ : SimpleGraph (Fin 3)`), tree/bridge-join evaluation on `pathGraph 3`, and a `k = 0` separation witness showing the `1 ≤ k` guard in `generalizedZagrebIndex_eq_edgeDegreeSum` cannot be dropped on `⊥ : SimpleGraph (Fin 3)`.

**Main declarations**

- `SimpleGraph.generalizedZagrebIndex`, `SimpleGraph.generalizedZagrebIndex_def`, `SimpleGraph.generalizedZagrebIndex_zero`, `SimpleGraph.generalizedZagrebIndex_bot`, `SimpleGraph.generalizedZagrebIndex_bot_succ`, `SimpleGraph.generalizedZagrebIndex_one`, `SimpleGraph.generalizedZagrebIndex_two_eq_firstZagrebIndex`, `SimpleGraph.generalizedZagrebIndex_three_eq_forgottenIndex`, `SimpleGraph.generalizedZagrebIndex_succ_eq_edgeDegreeSum`, `SimpleGraph.generalizedZagrebIndex_eq_edgeDegreeSum`, `SimpleGraph.generalizedZagrebIndex_nonneg`, `SimpleGraph.generalizedZagrebIndex_mono`, `SimpleGraph.Iso.generalizedZagrebIndex_eq`, `SimpleGraph.IsRegularOfDegree.generalizedZagrebIndex_eq`, `SimpleGraph.generalizedZagrebIndex_top`, `SimpleGraph.generalizedZagrebIndex_le_card_pow_succ`.
- `SimpleGraph.joinRootEdge`, `SimpleGraph.joinRootEdge_def`, `SimpleGraph.instDecidableRelJoinRootEdgeAdj`, `SimpleGraph.joinRootEdge_adj_inl_inl`, `SimpleGraph.joinRootEdge_adj_inr_inr`, `SimpleGraph.joinRootEdge_adj_inl_inr`, `SimpleGraph.joinRootEdge_adj_inr_inl`, `SimpleGraph.joinRootEdgeSymmIso`, `SimpleGraph.Iso.joinRootEdge`, `SimpleGraph.isBridge_joinRootEdge_root`, `SimpleGraph.IsTree.joinRootEdge`, `SimpleGraph.degree_joinRootEdge_inl`, `SimpleGraph.degree_joinRootEdge_inr`, `SimpleGraph.card_edgeFinset_joinRootEdge`.
- `SimpleGraph.generalizedZagrebIndex_eq_of_degree_split`, `SimpleGraph.generalizedZagrebIndex_eq_add_sum_choose_of_degree_split`, `SimpleGraph.generalizedZagrebIndex_joinRootEdge`, `SimpleGraph.generalizedZagrebIndex_joinRootEdge_eq_add_sum_choose`, `SimpleGraph.generalizedZagrebIndex_add_le_of_degree_split`, `SimpleGraph.generalizedZagrebIndex_add_two_le_of_degree_split`, `SimpleGraph.generalizedZagrebIndex_add_le_joinRootEdge`, `SimpleGraph.generalizedZagrebIndex_add_two_le_joinRootEdge`.
- `SimpleGraph.generalizedZagrebIndex_top_fin_three`, `SimpleGraph.generalizedZagrebIndex_pathGraph_three`, `SimpleGraph.joinRootEdgePathGraphTwoBotUnitIso`, `SimpleGraph.isTree_joinRootEdge_pathGraph_two_bot_unit`, `SimpleGraph.generalizedZagrebIndex_joinRootEdge_pathGraph_two_bot_unit`, `SimpleGraph.generalizedZagrebIndex_zero_ne_edgeDegreeSum_bot_fin_three`.

**Literature-linked results**

- *theorem, close match* — Proves bridge-join degree-splitting formulas and evaluations for generalized Zagreb moments. (55 declarations; Khalifeh, Yousefi-Azari & Ashrafi 2008; Miličević, Nikolić & Trinajstić 2004; Furtula & Gutman 2015)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Miličević, Nikolić & Trinajstić 2004](https://doi.org/10.1023/b:modi.0000047504.14261.2a), *On reformulated Zagreb indices*; [Das, Yurttaş, Togan et al. 2013](https://doi.org/10.1186/1029-242x-2013-90), *The multiplicative Zagreb indices of graph operations*; [Khalifeh, Yousefi-Azari & Ashrafi 2008](https://doi.org/10.1016/j.dam.2008.06.015), *The first and second Zagreb indices of some graph operations*; [Furtula & Gutman 2015](https://doi.org/10.1007/s10910-015-0480-z), *A forgotten topological index*


### Grafting Reduction Stages for Alternating Greedy Tree Minimization

`PaperLib.Combinatorics.TopologicalIndex.GraftReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/GraftReduction.lean) · 2 public theorems · 0 definitions · 1,248 lines

Reusable theory (under standard Lean axioms) proving the four-stage tree-switch reduction (`SimpleGraph.exists_graft_reduced_tree`) used in Hua Wang's (2014) minimization theorem for alternating greedy trees under crossing kernels `SimpleGraph.IsCrossingKernel`:

1. **Switch-sector and leaf-partition helpers**: `SimpleGraph.leaf_partition_of_graft_struct` and unique-path/sector preservation lemmas under degree-preserving tree switches.
2. **Graft reduction stages (`graft_stage1`–`graft_stage4b`)**:
- Stage 1 isolates internal neighbors around a minimum-degree internal vertex `r` of degree `q = d.getLast`.
- Stage 2 connects `r` to a top-degree `(q - 1)`-subset `K` plus one branch root `u_B`.
- Stage 3 gathers all remaining internal nodes `(internalNodes.erase r) \ K` inside `sector r u_B`.
- Stage 4a separates leaf weights so `w l₁ ≤ w l₂` for `l₁ ∈ L_T` (outside `sector r u_B`) and `l₂ ∈ L_B` (inside `sector r u_B`).
- Stage 4b orders leaf weights antitonically on `L_T` relative to `leafNeighborDeg`.

**Main declarations**

- `SimpleGraph.leaf_partition_of_graft_struct`
- `SimpleGraph.exists_graft_reduced_tree`

**Literature-linked results**

- *theorem, close match* — Proves the graft-reduction existence theorem for finite trees under degree-based crossing kernels. (2 declarations; Andriantiana, Wagner & Wang 2013)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*


### Rooted-Tree Switch Helpers and Greedy Tree Maximization

`PaperLib.Combinatorics.TopologicalIndex.GreedyExtremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/GreedyExtremal.lean) · 16 public theorems · 0 definitions · 777 lines

Reusable theory (under standard Lean axioms) providing rooted-tree sector and tree-switch transfer lemmas together with Hua Wang's (2014) greedy-tree maximization theorem for crossing kernels `SimpleGraph.IsCrossingKernel` on finite simple trees:

1. **Rooted-tree sector and tree-switch helpers**: sector/split-side identification `SimpleGraph.IsTree.sector_eq_splitSide_of_isChild`, unique-path exclusion lemmas (`SimpleGraph.IsTree.notMem_uniquePath_of_isChild`, `SimpleGraph.IsTree.notMem_uniquePath_of_mem_sector`, `SimpleGraph.IsTree.notMem_uniquePath_interior_of_degree_eq_one`), sector leaf and internal-tree leaf lemmas (`SimpleGraph.IsTree.isLeaf_of_max_dist_in_sector`, `SimpleGraph.IsTree.exists_leaf_of_internal_tree`), and path preservation `SimpleGraph.IsTree.treeSwitch_transfer_path_to_sector`.
2. **Greedy-tree maximization**: `SimpleGraph.internalGreedyTree_degree_antitone_all`, `SimpleGraph.edgeDegreeSum_le_internalGreedyTree`, `SimpleGraph.edgeDegreeSum_le_isGreedyTree`, and `SimpleGraph.edgeDegreeSum_le_of_sameDegreeSeq_internalGreedyTree`.

**Main declarations**

- `SimpleGraph.Iso.edgeWeightSum_eq`, `SimpleGraph.IsTree.sector_eq_splitSide_of_isChild`, `SimpleGraph.IsTree.notMem_uniquePath_of_isChild`, `SimpleGraph.IsTree.notMem_uniquePath_of_mem_sector`, `SimpleGraph.IsTree.isChild_of_mem_sector_ne`, `SimpleGraph.IsTree.two_le_degree_of_isChild`, `SimpleGraph.IsTree.exists_child_of_two_le_degree`, `SimpleGraph.IsTree.isLeaf_of_max_dist_in_sector`, `SimpleGraph.IsTree.exists_leaf_of_internal_tree`, `SimpleGraph.IsTree.mem_sector_of_mem_uniquePath_of_mem_sector`, `SimpleGraph.IsTree.notMem_uniquePath_interior_of_degree_eq_one`, `SimpleGraph.IsTree.treeSwitch_transfer_path_to_sector`.
- `SimpleGraph.internalGreedyTree_degree_antitone_all`, `SimpleGraph.edgeDegreeSum_le_internalGreedyTree`, `SimpleGraph.edgeDegreeSum_le_isGreedyTree`, `SimpleGraph.edgeDegreeSum_le_of_sameDegreeSeq_internalGreedyTree`.

**Literature-linked results**

- *theorem, close match* — Proves Hua Wang's greedy-tree maximization theorem for crossing kernels on trees with prescribed internal degree sequences. (16 declarations; Andriantiana, Wagner & Wang 2013; Wiener 1947)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Lovász 1993](https://doi.org/10.1016/c2009-0-09109-0), *Combinatorial Problems and Exercises*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*


### Breadth-First Greedy Trees and Finite Tree Isomorphism Helpers

`PaperLib.Combinatorics.TopologicalIndex.GreedyTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/GreedyTree.lean) · 51 public theorems · 10 definitions · 853 lines

Flags: 1 formalization caveat

Reusable theory (under standard Lean axioms) of tree isomorphism criteria, internal degree multisets, minimum leaf-neighbor degree bounds, and canonical breadth-first greedy trees for prescribed internal degree lists on finite simple graphs:

1. **Tree isomorphism & internal degree multisets**: `SimpleGraph.IsTree.isoOfMapAdj` (any adjacency-preserving bijection between equal-order finite trees is a graph isomorphism), `SimpleGraph.internalDegreeMultiset` (the multiset of vertex degrees `≥ 2`), `SimpleGraph.IsTree.exists_min_leaf_of_two_le_card`, and edge-degree count invariance.
2. **Greedy trees (`SimpleGraph.internalGreedyTree`, `SimpleGraph.IsGreedyTree`)**: canonical level-order realization `SimpleGraph.internalGreedyTree d` on `Fin (SimpleGraph.greedyTreeOrder d)` for any list `d : List ℕ` with `∀ x ∈ d, 2 ≤ x`, exact vertex degrees, internal degree multiset, tree property, degree antitonicity for sorted `d`, and the breadth-first slice characterization `SimpleGraph.isGreedyTree_of_slice_adj`.
3. **Concrete `[Nontrivial]` witnesses**: `SimpleGraph.isGreedyTree_top_fin_two`, `SimpleGraph.isGreedyTree_clawGraph_three`, and `SimpleGraph.isGreedyTree_quartetTree`.

**Main declarations**

- `SimpleGraph.IsTree.isoOfMapAdj`, `SimpleGraph.IsTree.nonempty_iso_top_fin_two`, `SimpleGraph.greedyTreeOrder`, `SimpleGraph.internalDegreeMultiset`, `SimpleGraph.IsTree.card_eq_greedyTreeOrder_of_internalDegreeMultiset`, `SimpleGraph.IsTree.exists_min_leaf_of_two_le_card`, `SimpleGraph.min_leafNeighborDegree_eq_of_edgeDegreeCount_eq`.
- `SimpleGraph.internalGreedyChildCount`, `SimpleGraph.internalGreedyChildStart`, `SimpleGraph.internalGreedyParent`, `SimpleGraph.internalGreedyTree`, `SimpleGraph.isTree_internalGreedyTree`, `SimpleGraph.degree_internalGreedyTree_lt`, `SimpleGraph.degree_internalGreedyTree_ge`, `SimpleGraph.internalDegreeMultiset_internalGreedyTree`, `SimpleGraph.internalGreedyTree_degree_antitone`, `SimpleGraph.IsGreedyTree`, `SimpleGraph.isGreedyTree_of_slice_adj`.
- `SimpleGraph.isGreedyTree_top_fin_two`, `SimpleGraph.isGreedyTree_clawGraph_three`, `SimpleGraph.isGreedyTree_quartetTree`.

**Literature-linked results**

- *theorem, close match* — Establishes tree isomorphism criteria and structural degree properties of canonical greedy trees. (51 declarations; Andriantiana, Wagner & Wang 2013; Bender & Canfield 1978)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Bender & Canfield 1978](https://doi.org/10.1016/0097-3165(78)90059-6), *The asymptotic number of labeled graphs with given degree sequences*


### First Hyper-Zagreb and Reduced Second Zagreb Indices

`PaperLib.Combinatorics.TopologicalIndex.HyperZagreb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/HyperZagreb.lean) · 51 public theorems · 3 definitions · 582 lines

Theory (under standard Lean axioms) of the first hyper-Zagreb index $HM_1(G)$ and the reduced second Zagreb index $RM_2(G)$ on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`), together with closed-form degree and topological-index evaluations on path graphs `pathGraph l` and cycle graphs `cycleGraph m`:

1. **First hyper-Zagreb index** (`SimpleGraph.firstHyperZagrebIndex`, $HM_1(G) = \sum_{\{u, v\} \in E(G)} (d_u + d_v)^2$, Shirdel–Rezapour–Sayadi 2013): nonnegativity, exact expansion $HM_1(G) = F(G) + 2 M_2(G)$, bridge to `SimpleGraph.degreeTopologicalIndex`, edgewise Cauchy–Schwarz inequality $M_1(G)^2 \le |E(G)|\,HM_1(G)$, `[δ, Δ]` sandwich bounds $4|E|\,\delta(G)^2 \le HM_1(G) \le 4|E|\,\Delta(G)^2$, global quartic bound $HM_1(G) \le 4|V|^4$, regular/`⊤`/`⊥` evaluations, spanning-subgraph monotonicity, and graph isomorphism invariance.
2. **Reduced second Zagreb index** (`SimpleGraph.reducedSecondZagrebIndex`, $RM_2(G) = \sum_{\{u, v\} \in E(G)} (d_u - 1)(d_v - 1)$, Furtula–Gutman–Ediz 2014; Abdussakir 2019): unconditional nonnegativity, exact Zagreb expansion $RM_2(G) = M_2(G) - M_1(G) + |E(G)|$, comparison $RM_2(G) \le M_2(G)$, bridge to `SimpleGraph.degreeTopologicalIndex`, guarded `[δ, Δ]` bounds under $1 \le \delta(G)$ and $1 \le \Delta(G)$, global quartic bound $RM_2(G) \le |V|^4$, regular/`⊤`/`⊥` formulas, unconditional star-graph vanishing $RM_2(S(r)) = 0$, spanning-subgraph monotonicity, and graph isomorphism invariance.
3. **Path and cycle evaluations and sharpness witnesses**: `2`-regularity and exact formulas for $M_1, M_2, F, HM_1, RM_2$ on `cycleGraph m` (`3 ≤ m`), exact endpoint and interior vertex degrees on `pathGraph l`, closed-form evaluations of $M_1, F$ (`2 ≤ l`) and $M_2, HM_1, RM_2$ (`3 ≤ l`) on `pathGraph l`, and concrete boundary benchmarks at `l ≤ 1` and `l = 2` (`pathGraph 2`) establishing sharpness of the threshold `3 ≤ l`.

**Main declarations**

- **First hyper-Zagreb index**: `SimpleGraph.firstHyperZagrebIndex`, `SimpleGraph.firstHyperZagrebIndex_def`, `SimpleGraph.firstHyperZagrebIndex_bot`, `SimpleGraph.firstHyperZagrebIndex_nonneg`, `SimpleGraph.firstHyperZagrebIndex_eq_forgottenIndex_add_two_mul_secondZagrebIndex`, `SimpleGraph.firstHyperZagrebIndex_eq_degreeTopologicalIndex`, `SimpleGraph.sq_firstZagrebIndex_le_card_edgeFinset_mul_firstHyperZagrebIndex`, `SimpleGraph.card_mul_four_mul_minDegree_sq_le_firstHyperZagrebIndex`, `SimpleGraph.firstHyperZagrebIndex_le_card_mul_four_mul_maxDegree_sq`, `SimpleGraph.firstHyperZagrebIndex_le_four_mul_card_pow_four`, `SimpleGraph.IsRegularOfDegree.firstHyperZagrebIndex_eq`, `SimpleGraph.IsRegular.firstHyperZagrebIndex_eq_minDegree`, `SimpleGraph.firstHyperZagrebIndex_top`, `SimpleGraph.firstHyperZagrebIndex_mono`, `SimpleGraph.Iso.firstHyperZagrebIndex_eq`.
- **Reduced second Zagreb index**: `SimpleGraph.reducedSecondZagrebIndex`, `SimpleGraph.reducedSecondZagrebIndex_def`, `SimpleGraph.reducedSecondZagrebIndex_bot`, `SimpleGraph.reducedSecondZagrebIndex_nonneg`, `SimpleGraph.reducedSecondZagrebIndex_eq`, `SimpleGraph.reducedSecondZagrebIndex_le_secondZagrebIndex`, `SimpleGraph.reducedSecondZagrebIndex_eq_degreeTopologicalIndex`, `SimpleGraph.card_mul_minDegree_sub_one_sq_le_reducedSecondZagrebIndex`, `SimpleGraph.reducedSecondZagrebIndex_le_card_mul_maxDegree_sub_one_sq`, `SimpleGraph.reducedSecondZagrebIndex_le_card_pow_four`, `SimpleGraph.IsRegularOfDegree.reducedSecondZagrebIndex_eq`, `SimpleGraph.IsRegular.reducedSecondZagrebIndex_eq_minDegree`, `SimpleGraph.reducedSecondZagrebIndex_top`, `SimpleGraph.reducedSecondZagrebIndex_starGraph`, `SimpleGraph.reducedSecondZagrebIndex_mono`, `SimpleGraph.Iso.reducedSecondZagrebIndex_eq`.
- **Cycle and path evaluations**: `SimpleGraph.firstZagrebIndex_cycleGraph`, `SimpleGraph.secondZagrebIndex_cycleGraph`, `SimpleGraph.forgottenIndex_cycleGraph`, `SimpleGraph.firstHyperZagrebIndex_cycleGraph`, `SimpleGraph.reducedSecondZagrebIndex_cycleGraph`, `SimpleGraph.degree_pathGraph_of_le_one`, `SimpleGraph.degree_pathGraph_zero`, `SimpleGraph.degree_pathGraph_last`, `SimpleGraph.degree_pathGraph_of_interior`, `SimpleGraph.firstZagrebIndex_pathGraph`, `SimpleGraph.forgottenIndex_pathGraph`, `SimpleGraph.secondZagrebIndex_pathGraph`, `SimpleGraph.firstHyperZagrebIndex_pathGraph`, `SimpleGraph.reducedSecondZagrebIndex_pathGraph`, `SimpleGraph.firstZagrebIndex_pathGraph_of_le_one`, `SimpleGraph.secondZagrebIndex_pathGraph_of_le_one`, `SimpleGraph.forgottenIndex_pathGraph_of_le_one`, `SimpleGraph.firstHyperZagrebIndex_pathGraph_of_le_one`, `SimpleGraph.reducedSecondZagrebIndex_pathGraph_of_le_one`, `SimpleGraph.secondZagrebIndex_pathGraph_two`, `SimpleGraph.firstHyperZagrebIndex_pathGraph_two`, `SimpleGraph.reducedSecondZagrebIndex_pathGraph_two`.

**Literature-linked results**

- *theorem, close match* — Proves algebraic decompositions with Zagreb/forgotten indices, regular/complete/path/cycle formulas, and bounds. (51 declarations; Shirdel, Rezapour & Sayadi 2013; Ranjini, Lokesha & Cangül 2011; Furtula & Gutman 2015)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Shirdel, Rezapour & Sayadi 2013](https://doi.org/10.22052/ijmc.2013.5294), *The Hyper-Zagreb Index of Graph Operations*; [Gutman & Trinajstić 1972](https://doi.org/10.1016/0009-2614(72)85099-1), *Graph theory and molecular orbitals. Total pi-electron energy of alternant hydrocarbons*; [Ranjini, Lokesha & Cangül 2011](https://doi.org/10.1016/j.amc.2011.03.125), *On the Zagreb indices of the line graphs of the subdivision graphs*; [Furtula & Gutman 2015](https://doi.org/10.1007/s10910-015-0480-z), *A forgotten topological index*


### Hyperbolic Sombor, Complementary Diminished Sombor, and Diminished Sombor Indices

`PaperLib.Combinatorics.TopologicalIndex.HyperbolicSombor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/HyperbolicSombor.lean) · 98 public theorems · 6 definitions · 773 lines

Flags: 3 formalization caveats

Theory (under standard Lean axioms) of the hyperbolic Sombor weight `SimpleGraph.hyperbolicSomborWeight`, the complementary diminished Sombor weight `SimpleGraph.complementaryDiminishedSomborWeight`, the diminished Sombor weight `SimpleGraph.diminishedSomborWeight`, and the corresponding degree-based topological indices `SimpleGraph.hyperbolicSomborIndex` ($HSO$), `SimpleGraph.complementaryDiminishedSomborIndex` ($CDSO$), and `SimpleGraph.diminishedSomborIndex` ($DSO$) on finite simple graphs:

1. **Weights and comparisons**: symmetry, zero/diagonal formulas, positivity, $\sqrt{2}$ extrema with equality iff $x = y$, and the pointwise chain $\phi_{DSO} \le \phi_{CDSO} \le \phi_{HSO}$.
2. **Indices and evaluations**: `edgeDegreeSum` definitions, `degreeTopologicalIndex` bridges, `⊥`/subsingleton vanishing, nonnegativity, positivity, regular/`⊤`/`Iso`/`⊕g` laws, and exact `cycleGraph`, `pathGraph`, and `starGraph` formulas.
3. **Global comparisons, rigidity, and witnesses**: $DSO \le CDSO \le \sqrt{2}|E| \le HSO$, `SimpleGraph.IsComponentRegular` and connected `SimpleGraph.IsRegular` rigidity, and concrete finite witnesses on $K_3$, $P_3$, $\overline{K}_3$, and $K_2 \sqcup K_3$.

**Public declarations** (extracted from source; the module docstring lists none)

`hyperbolicSomborWeight`, `hyperbolicSomborWeight_def`, `hyperbolicSomborWeight_comm`, `hyperbolicSomborWeight_zero_left`, `hyperbolicSomborWeight_zero_right`, `hyperbolicSomborWeight_self`, `hyperbolicSomborWeight_nonneg`, `hyperbolicSomborWeight_pos`, `sqrt_two_le_hyperbolicSomborWeight`, `hyperbolicSomborWeight_eq_sqrt_two_iff`, `complementaryDiminishedSomborWeight`, `complementaryDiminishedSomborWeight_def`, `complementaryDiminishedSomborWeight_comm`, `complementaryDiminishedSomborWeight_zero_self`, `complementaryDiminishedSomborWeight_self`, `complementaryDiminishedSomborWeight_nonneg`, `complementaryDiminishedSomborWeight_pos`, `complementaryDiminishedSomborWeight_le_sqrt_two`, `complementaryDiminishedSomborWeight_eq_sqrt_two_iff`, `diminishedSomborWeight`, `diminishedSomborWeight_def`, `diminishedSomborWeight_comm`, `diminishedSomborWeight_zero_self`, `diminishedSomborWeight_self`, `diminishedSomborWeight_nonneg`, `diminishedSomborWeight_pos`, `complementaryDiminishedSomborWeight_le_hyperbolicSomborWeight`, `complementaryDiminishedSomborWeight_eq_hyperbolicSomborWeight_iff`, `diminishedSomborWeight_le_complementaryDiminishedSomborWeight`, `diminishedSomborWeight_le_hyperbolicSomborWeight`, `hyperbolicSomborIndex`, `hyperbolicSomborIndex_def`, `complementaryDiminishedSomborIndex`, `complementaryDiminishedSomborIndex_def`, `diminishedSomborIndex`, `diminishedSomborIndex_def`, `hyperbolicSomborIndex_eq_degreeTopologicalIndex`, `complementaryDiminishedSomborIndex_eq_degreeTopologicalIndex`, `diminishedSomborIndex_eq_degreeTopologicalIndex`, `hyperbolicSomborIndex_bot` …

**Literature-linked results**

- *theorem, close match* — Proves kernel symmetry, ordering comparisons among Sombor variants, degree bounds, and path/cycle/complete evaluations. (98 declarations; Barman & Das 2025; Gutman 2021; Cruz, Gutman & Rada 2021)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Barman & Das 2025](https://doi.org/10.46793/match95-1.03425), *Geometric Approach to Degree-Based Topological Index: Hyperbolic Sombor Index*; [Gutman 2021](https://doi.org/10.30538/psrp-odam2021.0047), *Some basic properties of Sombor indices*; [Cruz, Gutman & Rada 2021](https://doi.org/10.1016/j.amc.2021.126018), *Sombor index of chemical graphs*


### Graph Irregularity Measures and Degree Variance

`PaperLib.Combinatorics.TopologicalIndex.Irregularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Irregularity.lean) · 75 public theorems · 4 definitions · 951 lines

Flags: 1 formalization caveat

Unified theory of local (edgewise) and global (vertex-pair and variance) degree-dispersion invariants on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Albertson irregularity** (`SimpleGraph.albertsonIrregularity`, $\mathrm{irr}(G) = \sum_{uv \in E(G)} |d_u - d_v|$): nonnegativity, `⊥`/`⊤`/subsingleton/regular vanishing, `Iso` invariance, `DecidableRel` congruence, edgewise zero criterion, and walk-based connected regularity characterization (`Connected.albertsonIrregularity_eq_zero_iff_isRegular`).
2. **$\sigma$-irregularity** (`SimpleGraph.sigmaIrregularity`, $\sigma(G) = \sum_{uv \in E(G)} (d_u - d_v)^2$): nonnegativity, `⊥`/`⊤`/subsingleton/regular vanishing, `Iso` invariance, `DecidableRel` congruence, connected regularity characterization, comparison $\mathrm{irr}(G) \le \sigma(G)$, and strict gap bound $\mathrm{irr}(G) + 2 \le \sigma(G)$ when an edge has $|d_u - d_v| \ge 2$.
3. **Degree variance** (`SimpleGraph.degreeVariance`, $\mathrm{Var}(G) = \frac{1}{|V|} \sum_{u \in V} (d_u - \bar{d}(G))^2$): unconditional regularity characterization $\mathrm{Var}(G) = 0 \iff G.\mathrm{IsRegular}$, mean-square-error shift identity, strict minimization at $c = \bar{d}(G)$ on nonempty graphs, and first-Zagreb variance formula $|V|\,\mathrm{Var}(G) = M_1(G) - |V|\,\bar{d}(G)^2$.
4. **Total $\sigma$-irregularity** (`SimpleGraph.sigmaTotalIrregularity`, $\sigma_t(G) = \sum_{\{u, v\} \in E(\top)} (d_u - d_v)^2$): ordered-pair identity $2\,\sigma_t(G) = \sum_{u, v} (d_u - d_v)^2$, exact unconditional variance bridge $\sigma_t(G) = |V|^2\,\mathrm{Var}(G)$, unconditional regularity characterization, comparison $\sigma(G) \le \sigma_t(G)$, nonadjacent equal-degree equality criterion, and global spread bound $\sigma_t(G) \le \binom{|V|}{2}(\Delta(G) - \delta(G))^2$.
5. **Path graphs, star graphs, trees, and nontrivial separation witnesses**: exact evaluations on `pathGraph n` ($\mathrm{irr}(P_n) = \sigma(P_n) = 2$ and $\sigma_t(P_n) = 2(n - 2)$ for $n \ge 3$; $0$ for $n \le 2$; unconditional $\sigma_t(P_n) = (n - 2)\,\sigma(P_n)$), coincidence $\sigma(\mathrm{star}(c)) = \sigma_t(\mathrm{star}(c))$, the finite tree equality theorem ($\sigma(T) = \sigma_t(T) \iff \exists c,\, T = \mathrm{star}(c)$), and `Fin 4` witnesses ($P_4$ and disconnected $(\mathrm{star}(0))^c \cong K_1 \sqcup K_3$).

**Main declarations**

- `SimpleGraph.albertsonIrregularity`, `SimpleGraph.albertsonIrregularity_eq_zero_iff`, `SimpleGraph.Connected.albertsonIrregularity_eq_zero_iff_isRegular`, `SimpleGraph.Iso.albertsonIrregularity_eq`.
- `SimpleGraph.sigmaIrregularity`, `SimpleGraph.sigmaIrregularity_eq_zero_iff`, `SimpleGraph.Connected.sigmaIrregularity_eq_zero_iff_isRegular`, `SimpleGraph.albertsonIrregularity_le_sigmaIrregularity`, `SimpleGraph.albertsonIrregularity_add_two_le_sigmaIrregularity_of_adj`, `SimpleGraph.Iso.sigmaIrregularity_eq`.
- `SimpleGraph.degreeVariance`, `SimpleGraph.card_mul_degreeVariance`, `SimpleGraph.degreeVariance_eq_zero_iff_isRegular`, `SimpleGraph.sum_degree_sub_sq_eq_add_sq`, `SimpleGraph.sum_degree_sub_averageDegree_sq_lt`, `SimpleGraph.card_mul_degreeVariance_eq_firstZagrebIndex_sub`, `SimpleGraph.Iso.degreeVariance_eq`.
- `SimpleGraph.sigmaTotalIrregularity`, `SimpleGraph.two_mul_sigmaTotalIrregularity_eq_sum_pairs`, `SimpleGraph.sigmaTotalIrregularity_eq_card_sq_mul_degreeVariance`, `SimpleGraph.sigmaTotalIrregularity_eq_zero_iff_isRegular`, `SimpleGraph.sigmaIrregularity_le_sigmaTotalIrregularity`, `SimpleGraph.sigmaIrregularity_eq_sigmaTotalIrregularity_iff`, `SimpleGraph.sigmaTotalIrregularity_le_choose_two_mul_sq`, `SimpleGraph.Iso.sigmaTotalIrregularity_eq`.
- `SimpleGraph.albertsonIrregularity_pathGraph_of_three_le`, `SimpleGraph.sigmaIrregularity_pathGraph_of_three_le`, `SimpleGraph.sigmaTotalIrregularity_pathGraph_of_three_le`, `SimpleGraph.sigmaTotalIrregularity_pathGraph`, `SimpleGraph.sigmaIrregularity_starGraph_eq_sigmaTotalIrregularity`, `SimpleGraph.IsTree.sigmaIrregularity_eq_sigmaTotalIrregularity_iff_exists_starGraph`, `SimpleGraph.sigmaIrregularity_lt_sigmaTotalIrregularity_pathGraph_four`, `SimpleGraph.exists_disconnected_sigmaIrregularity_eq_zero_not_isRegular_fin_four`.

**Literature-linked results**

- *theorem, close match* — Proves regularity-vanishing characterizations, Bell's variance identities, and mutual comparisons among irregularity measures. (75 declarations; Bell 1992; Abdo, Brandt & Dimitrov 2014; Abdo, Dimitrov & Gutman 2019; Hansen & Mélot 2007)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Bell 1992](https://doi.org/10.1016/0024-3795(92)90004-t), *A note on the irregularity of graphs*; [Abdo, Brandt & Dimitrov 2014](https://doi.org/10.46298/dmtcs.1263), *The total irregularity of a graph*; [Abdo, Dimitrov & Gutman 2019](https://doi.org/10.1016/j.amc.2019.04.013), *Graph irregularity and its measures*; [Hansen & Mélot 2007](https://doi.org/10.1090/dimacs/069/13), *Variable neighborhood search for extremal graphs. 9. Bounding the irregularity of a graph*


### Kulli-Basava Topological Indices and Zagreb Bounds

`PaperLib.Combinatorics.TopologicalIndex.KulliBasava` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/KulliBasava.lean) · 42 public theorems · 7 definitions · 894 lines

This module defines the edge neighborhood degree and the Kulli-Basava topological indices of a finite simple graph (Basavanagoud--Jakkannavar 2019; Kulli 2019), proves the fundamental sum identity relating edge neighborhood degrees to the first Zagreb index, and establishes two classical bounds on the first Zagreb index: Zhou's upper bound for triangle- and quadrangle-free graphs (2006) and Filipovski's lower bound in terms of the clique number (2021).

**Main definitions**

- `SimpleGraph.edgeNeighborhoodDegree`: edge neighborhood degree $S_e(v) = \sum_{u \sim v} (d(u) + d(v) - 2)$ of a vertex $v$.
- `SimpleGraph.minEdgeNeighborhoodDegree`, `SimpleGraph.maxEdgeNeighborhoodDegree`: minimum and maximum edge neighborhood degrees over all vertices.
- `SimpleGraph.edgeNeighborhoodDegreeCount`: number $n_i$ of vertices with edge neighborhood degree $i$.
- `SimpleGraph.modifiedFirstKulliBasavaIndex`: modified first Kulli-Basava index $KB_1^*(G) = \sum_{v \in V} S_e(v)^2$.
- `SimpleGraph.generalKulliBasavaIndex`: general Kulli-Basava index $KB^a(G) = \sum_{v \in V} S_e(v)^a$.
- `SimpleGraph.generalMulKulliBasavaIndex`: general multiplicative Kulli-Basava index $KB^a\Pi(G) = \prod_{v \in V} S_e(v)^a$.

**Main theorems**

- `SimpleGraph.sum_edgeNeighborhoodDegree_eq`: $\sum_{v \in V} S_e(v) = 2 M_1(G) - 4 |E(G)|$ (Basavanagoud--Jakkannavar 2019, Lemma 2.2(iii)).
- `SimpleGraph.Connected.one_le_edgeNeighborhoodDegree`: every vertex of a connected graph on at least $3$ vertices has edge neighborhood degree at least $1$.
- `SimpleGraph.firstZagrebIndex_le_of_cliqueFree_three_of_cycleGraph_four_free`: Zhou's bound $M_1(G) \le n(n - 1)$ for triangle- and quadrangle-free graphs.
- `SimpleGraph.filipovski_firstZagrebIndex_ge` and `SimpleGraph.filipovski_firstZagrebIndex_eq_iff`: Filipovski's bound $M_1(G) \ge 4mn + n^3/w^2 - n^3$ and its exact equality characterization.

**Literature-linked results**

- *theorem, close match* — Proves the sum identity linking edge neighborhood degrees to firstZagrebIndex and classical Zagreb upper bounds. (42 declarations; Basavanagoud & Jakkannavar 2019; Gutman & Trinajstić 1972; Khalifeh, Yousefi-Azari & Ashrafi 2008)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Basavanagoud & Jakkannavar 2019](https://doi.org/10.37622/ijaer/14.1.2019.325-342), *Kulli-Basava Indices of Graphs*; [Miličević, Nikolić & Trinajstić 2004](https://doi.org/10.1023/b:modi.0000047504.14261.2a), *On reformulated Zagreb indices*; [Gutman & Trinajstić 1972](https://doi.org/10.1016/0009-2614(72)85099-1), *Graph theory and molecular orbitals. Total pi-electron energy of alternant hydrocarbons*; [Khalifeh, Yousefi-Azari & Ashrafi 2008](https://doi.org/10.1016/j.dam.2008.06.015), *The first and second Zagreb indices of some graph operations*


### Leaf Weightings, Antitone Pair Matching, and Star Leaf-Neighbor Counts

`PaperLib.Combinatorics.TopologicalIndex.LeafWeighting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/LeafWeighting.lean) · 16 public theorems · 4 definitions · 718 lines

Reusable infrastructure (under standard Lean axioms) supporting Wang's (2014) alternating greedy tree minimization on finite simple trees:

1. **Multiset pair-matching and subset selection**: `List.getLast_le_of_pairwise`, `Multiset.pair_eq_of_antitone`, `Finset.exists_subset_map_eq_take`, and `Multiset.eq_take_drop_of_add_eq_of_le`.
2. **Leaf weightings and canonical antitone assignment**: `SimpleGraph.LeafWeighting`, `SimpleGraph.leafNeighborDeg`, `SimpleGraph.leafNeighborDeg_eq_of_adj`, and `SimpleGraph.exists_canonicalLeafWeights`.
3. **Tree-degree and star leaf-neighbor degree helpers**: `SimpleGraph.two_le_degree_of_adj_leaf`, `SimpleGraph.not_adj_internal_of_adj_root`, `SimpleGraph.internalNodes_map_degree`, `SimpleGraph.exists_degree_eq_getLast`, `SimpleGraph.internal_erase_map_degree`, `SimpleGraph.star_edgeWeightSum_decomp`, `SimpleGraph.star_leafNeighborDeg_count`, and `SimpleGraph.leafNeighborDeg_treeSwitch`.

**Main declarations**

- `List.getLast_le_of_pairwise`, `Multiset.pair_eq_of_antitone`, `Finset.exists_subset_map_eq_take`, `Multiset.eq_take_drop_of_add_eq_of_le`.
- `SimpleGraph.LeafWeighting`, `SimpleGraph.leafWeighting_def`, `SimpleGraph.leafNeighborDeg`, `SimpleGraph.leafNeighborDeg_def`, `SimpleGraph.leafNeighborDeg_eq_of_adj`, `SimpleGraph.exists_canonicalLeafWeights`.
- `SimpleGraph.two_le_degree_of_adj_leaf`, `SimpleGraph.not_adj_internal_of_adj_root`, `SimpleGraph.internalNodes_map_degree`, `SimpleGraph.exists_degree_eq_getLast`, `SimpleGraph.internal_erase_map_degree`, `SimpleGraph.star_edgeWeightSum_decomp`, `SimpleGraph.star_leafNeighborDeg_count`, `SimpleGraph.leafNeighborDeg_treeSwitch`.

**Literature-linked results**

- *theorem, close match* — Proves multiset antitone rearrangement and leaf-neighbor counting lemmas for finite trees. (16 declarations; Andriantiana, Wagner & Wang 2013; Wiener 1947)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*


### Degree-Based Topological Indices Under Join and Corona Graph Operations

`PaperLib.Combinatorics.TopologicalIndex.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Operations.lean) · 27 public theorems · 8 definitions · 822 lines

Theory (under standard Lean axioms) of vertex degrees, edge counts, and degree-based additive topological indices under the complete graph join `SimpleGraph.join` and the Frucht–Harary corona product `SimpleGraph.corona` on finite simple graphs `G : SimpleGraph V` and `H : SimpleGraph W`:

1. **Corona degrees, edge counts, and join of complete graphs**: `SimpleGraph.degree_corona_inl` ($d_{G \odot H}(u) = d_G(u) + |W|$), `SimpleGraph.card_edgeFinset_corona` ($|E(G \odot H)| = |E(G)| + |V|(|W| + |E(H)|)$), `SimpleGraph.top_join_top`, and `SimpleGraph.topJoinTopIso` ($K_r + K_s \cong K_{r+s}$).
2. **Edge-weighted and degree-based additive sums under join and corona**: `SimpleGraph.edgeWeightSum_join`, `SimpleGraph.edgeDegreeSum_join`, `SimpleGraph.IsRegularOfDegree.edgeDegreeSum_join`, `SimpleGraph.edgeWeightSum_corona`, `SimpleGraph.edgeDegreeSum_corona`, and `SimpleGraph.IsRegularOfDegree.edgeDegreeSum_corona`.
3. **Elliptic Sombor and Euler Sombor index formulas and path degree sums**: specializations of `ellipticSomborIndex` and `eulerSomborIndex` to arbitrary and regular joins and coronas, plus reusable `pathGraph` vertex-sum and edge-sum decompositions.
4. **Concrete benchmarks**: explicit evaluations of `ellipticSomborIndex` and `eulerSomborIndex` on the small join `(pathGraph 2).join (pathGraph 3)` ($P_2 + P_3$) and the small corona `(⊤ : SimpleGraph (Fin 3)).corona (pathGraph 2)` ($K_3 \odot P_2$).

**Main declarations**

- **Degrees, edge counts, and complete-graph join**: `SimpleGraph.degree_corona_inl`, `SimpleGraph.card_edgeFinset_corona`, `SimpleGraph.top_join_top`, `SimpleGraph.topJoinTopIso`.
- **Join edge-sum decompositions**: `SimpleGraph.edgeWeightSum_join`, `SimpleGraph.edgeDegreeSum_join`, `SimpleGraph.IsRegularOfDegree.edgeDegreeSum_join`, `SimpleGraph.ellipticSomborIndex_join`, `SimpleGraph.eulerSomborIndex_join`, `SimpleGraph.IsRegularOfDegree.ellipticSomborIndex_join`, `SimpleGraph.IsRegularOfDegree.eulerSomborIndex_join`.
- **Corona edge-sum decompositions**: `SimpleGraph.edgeWeightSum_corona`, `SimpleGraph.edgeDegreeSum_corona`, `SimpleGraph.IsRegularOfDegree.edgeDegreeSum_corona`, `SimpleGraph.ellipticSomborIndex_corona`, `SimpleGraph.eulerSomborIndex_corona`, `SimpleGraph.IsRegularOfDegree.ellipticSomborIndex_corona`, `SimpleGraph.IsRegularOfDegree.eulerSomborIndex_corona`.
- **Path degree sums and concrete benchmarks**: `SimpleGraph.sum_pathGraph_degree`, `SimpleGraph.edgeDegreeSum_pathGraph_two`, `SimpleGraph.edgeDegreeSum_pathGraph_of_three_le`, `SimpleGraph.ellipticSomborIndex_pathGraph_two_join_pathGraph_three`, `SimpleGraph.eulerSomborIndex_pathGraph_two_join_pathGraph_three`, `SimpleGraph.ellipticSomborIndex_top_fin_three_corona_pathGraph_two`, `SimpleGraph.eulerSomborIndex_top_fin_three_corona_pathGraph_two`.

**Literature-linked results**

- *theorem, close match* — Proves exact join and corona formulas for vertex degrees and Zagreb, hyper-Zagreb, Sombor, and general topological indices. (27 declarations; Khalifeh, Yousefi-Azari & Ashrafi 2008; Frucht & Harary 1970; Ashrafi, Došlić & Hamzeh 2010)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Frucht & Harary 1970](https://doi.org/10.1007/bf01844162), *On the corona of two graphs*; [Khalifeh, Yousefi-Azari & Ashrafi 2008](https://doi.org/10.1016/j.dam.2008.06.015), *The first and second Zagreb indices of some graph operations*; [Ashrafi, Došlić & Hamzeh 2010](https://doi.org/10.1016/j.dam.2010.05.017), *The Zagreb coindices of graph operations*


### Parametric Degree-Based Topological Indices and the Hansen–Vukičević Ratio

`PaperLib.Combinatorics.TopologicalIndex.Parametric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Parametric.lean) · 92 public theorems · 7 definitions · 872 lines

Flags: 1 formalization caveat

Theory (under standard Lean axioms) of parametric additive degree-based topological indices complementing `PaperLib.Combinatorics.TopologicalIndex.Randic`, classical irrational/rational VDB specializations, Rada's exponential degree-sum index, three-part split vertex-partition decompositions, and the Hansen–Vukičević Zagreb ratio comparison on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Parametric, classical, and exponential VDB indices**: `SimpleGraph.generalSumConnectivityIndex` ($\chi_\alpha$), `SimpleGraph.generalInverseSumIndegIndex` ($S_\alpha$), `SimpleGraph.generalSomborIndex` ($SO_\alpha$), `SimpleGraph.agIndex` ($AG$), `SimpleGraph.isiIndex` ($ISI$), and `SimpleGraph.expDegreeSum` ($e^w$), with `_def`, `@[simp, grind =]` `_bot`, bridges to `degreeTopologicalIndex` and `edgeDegreeSum`, exact `α`-specializations (`α = 0, 1, 1/2, -1/2`), nonnegativity, strict positivity on nonempty edge sets (including `generalRandicIndex_pos` and `randicIndex_pos`), `Iso` invariance, regular/`⊤` formulas, AM–GM bounds, and disjoint-sum additivity.
2. **Three-part split vertex-partition decomposition**: `SimpleGraph.card_edgeFinset_of_splitThreePart`, `SimpleGraph.edgeDegreeSum_eq_of_splitThreePart`, and `SimpleGraph.degreeTopologicalIndex_eq_of_splitThreePart` on a pairwise-disjoint split `A ∪ B ∪ C = Finset.univ` (`A, B` cliques, `C` independent, `A` complete to `B` and `C`, no `B`–`C` edges), with vertex-degree formulas and `SimpleGraph.starGraph` evaluations.
3. **Hansen–Vukičević Zagreb ratio comparison** (Hansen & Vukičević, *Croat. Chem. Acta* **80** (2007), 165–168): `SimpleGraph.IsHansenVukicevic` guarding `0 < Fintype.card V` and `0 < G.edgeFinset.card` for `M_1(G) / |V| ≤ M_2(G) / |E|`, `SimpleGraph.IsRegular.isHansenVukicevic`, `SimpleGraph.isHansenVukicevic_starGraph` (giving connected non-regular witnesses on `Fin 3` and `pathGraph 3`), and the `Fin 3 ⊕ Fin 11` counterexample `SimpleGraph.not_isHansenVukicevic_top_fin_three_sum_starGraph` (`K_3 ⊕g K_{1, 10}`).

**Main declarations**

- `SimpleGraph.generalSumConnectivityIndex`, `SimpleGraph.generalInverseSumIndegIndex`, `SimpleGraph.generalSomborIndex`, `SimpleGraph.agIndex`, `SimpleGraph.isiIndex`, `SimpleGraph.expDegreeSum`.
- `SimpleGraph.generalSumConnectivityIndex_zero`, `SimpleGraph.generalSumConnectivityIndex_one`, `SimpleGraph.generalInverseSumIndegIndex_zero`, `SimpleGraph.generalInverseSumIndegIndex_one`, `SimpleGraph.generalSomborIndex_zero`, `SimpleGraph.generalSomborIndex_one`, `SimpleGraph.generalSomborIndex_one_div_two`, `SimpleGraph.generalRandicIndex_pos`, `SimpleGraph.randicIndex_pos`.
- `SimpleGraph.card_edgeFinset_of_splitThreePart`, `SimpleGraph.edgeDegreeSum_eq_of_splitThreePart`, `SimpleGraph.degreeTopologicalIndex_eq_of_splitThreePart`, `SimpleGraph.card_edgeFinset_starGraph`, `SimpleGraph.edgeDegreeSum_starGraph`.
- `SimpleGraph.IsHansenVukicevic`, `SimpleGraph.isHansenVukicevic_iff_mul_le_mul`, `SimpleGraph.Iso.isHansenVukicevic_iff`, `SimpleGraph.IsRegular.isHansenVukicevic`, `SimpleGraph.isHansenVukicevic_starGraph`, `SimpleGraph.not_isHansenVukicevic_top_fin_three_sum_starGraph`, `SimpleGraph.exists_nonempty_edgeFinset_not_isHansenVukicevic`.

**Literature-linked results**

- *theorem, close match* — Establishes vertex-partition decompositions, extremal tree bounds, and Hansen-Vukicevic monotonicity inequalities. (92 declarations; Sedlar, Stevanović & Vasilyev 2014; Falahati-Nezhad, Azari & Došlić 2016; Pattabiraman 2017; Das, Elumalai & Balachandran 2021)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Sedlar, Stevanović & Vasilyev 2014](https://doi.org/10.1016/j.dam.2014.11.013), *On the inverse sum indeg index*; [Das, Elumalai & Balachandran 2021](https://doi.org/10.1016/j.dam.2021.01.018), *Open problems on the exponential vertex-degree-based topological indices of graphs*; [Vukičević & Furtula 2009](https://doi.org/10.1007/s10910-009-9520-x), *Topological index based on the ratios of geometrical and arithmetical means of end-vertex degrees of edges*; [Falahati-Nezhad, Azari & Došlić 2016](https://doi.org/10.1016/j.dam.2016.09.014), *Sharp bounds on the inverse sum indeg index*; [Pattabiraman 2017](https://doi.org/10.1016/j.akcej.2017.06.001), *Inverse sum indeg index of graphs*


### Graph Peripheries, Peripheral and Terminal Wiener Indices, and Tree Cut Formulas

`PaperLib.Combinatorics.TopologicalIndex.PeripheralWiener` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/PeripheralWiener.lean) · 86 public theorems · 9 definitions · 965 lines

Metric theory of graph peripheries and peripheral graphs, Cartesian box-product distances, eccentricities, and peripheries, the complement diameter bound for graphs of diameter at least `4`, the peripheral and terminal Wiener indices (along with canonical finite-sum bridges to `SimpleGraph.wienerIndex` and `SimpleGraph.leafSet`), the Narayankar–Lokesh bounds and box-product formulas, and tree edge-cut decompositions on simple graphs `G : SimpleGraph V`.

**Main declarations**

- **Periphery & peripheral graphs**: `SimpleGraph.periphery`, `SimpleGraph.peripheryFinset`, `SimpleGraph.IsPeripheralGraph`, `SimpleGraph.periphery_nonempty`, `SimpleGraph.mem_periphery_of_dist_eq_diam`, `SimpleGraph.two_le_ncard_periphery`, `SimpleGraph.dist_le_diam_sub_one_of_notMem_periphery`, `SimpleGraph.periphery_eq_univ_iff_radius_eq_ediam`, `SimpleGraph.isPeripheralGraph_iff_center_eq_univ`, `SimpleGraph.isPeripheralGraph_iff_card_peripheryFinset_eq`.
- **Box-product metrics & complement diameter**: `SimpleGraph.dist_boxProd_of_connected`, `SimpleGraph.eccent_boxProd`, `SimpleGraph.ediam_boxProd`, `SimpleGraph.diam_boxProd`, `SimpleGraph.Connected.diam_boxProd`, `SimpleGraph.periphery_boxProd`, `SimpleGraph.peripheryFinset_boxProd`, `SimpleGraph.card_peripheryFinset_boxProd`, `SimpleGraph.eccent_piBoxProd_eq_sum`, `SimpleGraph.eccent_piBoxProd`, `SimpleGraph.periphery_piBoxProd`, `SimpleGraph.edist_compl_le_two_of_four_le_diam`, `SimpleGraph.connected_compl_of_four_le_diam`, `SimpleGraph.ediam_compl_le_two_of_four_le_diam`, `SimpleGraph.diam_compl_le_two_of_four_le_diam`.
- **Peripheral & terminal Wiener indices and canonical bridges**: `SimpleGraph.peripheralDistanceNumber`, `SimpleGraph.peripheralWienerIndex`, `SimpleGraph.terminalWienerIndex`, `SimpleGraph.wienerIndex_eq_sum_powersetCard_two`, `SimpleGraph.top_wienerIndex`, `SimpleGraph.peripheralWienerIndex_bounds_of_wienerIndex`, `SimpleGraph.wienerIndex_boxProd`, `SimpleGraph.peripheralWienerIndex_boxProd`.
- **Tree edge-cut formulas**: `SimpleGraph.edgeVertexSideProd`, `SimpleGraph.edgePeripheralSideProd`, `SimpleGraph.IsTree.wienerIndex_eq_sum_edgeVertexSideProd`, `SimpleGraph.IsTree.peripheralWienerIndex_eq_finsum_edgeSet`, `SimpleGraph.IsTree.peripheralWienerIndex_eq_sum_edgeFinset`.

**Literature-linked results**

- *theorem, close match* — Proves complement diameter bounds, Cartesian product periphery identities, and tree cut formulas for peripheral and terminal Wiener indices. (87 declarations; Gutman, Furtula & Petrović 2008; Ilić & Ilić 2012; Wiener 1947)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Gutman, Furtula & Petrović 2008](https://doi.org/10.1007/s10910-008-9476-2), *Terminal Wiener index*; [Ilić & Ilić 2012](https://doi.org/10.1007/s00373-012-1215-6), *Generalizations of Wiener Polarity Index and Terminal Wiener Index*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*


### Total Power $\sigma$-Irregularity of Graphs and Sequences

`PaperLib.Combinatorics.TopologicalIndex.PowerIrregularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/PowerIrregularity.lean) · 67 public theorems · 3 definitions · 1,236 lines

Unified (under standard Lean axioms) theory of the total $p$-power pair deviation $D_t^p(f)$ on sequences $f : V \to \mathbb{N}$ and total $p$-power $\sigma$-irregularity $\sigma_t^p(G)$ on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Total $p$-power pair deviation**: `SimpleGraph.pairPowerDeviation` ($D_t^p(f) = \sum_{\{u, v\} \in E(K_V)} |f(u) - f(v)|^p$) with nonnegativity, ordered-pair factorization $2\,D_t^p(f) = \sum_{u, v} |f(u) - f(v)|^p$ (for $p > 0$), bijection invariance `Equiv.pairPowerDeviation_eq`, exponent monotonicity, and constant-shift invariance.
2. **Total $p$-power $\sigma$-irregularity**: `SimpleGraph.sigmaTotalPowerIrregularity` ($\sigma_t^p(G) = D_t^p(\deg_G)$) with `DecidableRel` congruence, `Iso` invariance, quadratic specialization $\sigma_t^2(G) = \sigma_t(G)$, complement invariance $\sigma_t^p(\overline{G}) = \sigma_t^p(G)$ (for $p \ge 0$), vanishing on `⊥`/`⊤`/subsingleton/regular graphs (for $p > 0$), regularity characterization $\sigma_t^p(G) = 0 \iff G.\mathrm{IsRegular}$ (for $p > 0$), and global spread upper bound $\sigma_t^p(G) \le \binom{|V|}{2}(\Delta(G) - \delta(G))^p$ (for $p \ge 0$).
3. **Ordered-pair, value-class partition, and pair-counting bounds**: `Fin`-indexed ordered sums (`pairPowerDeviation_fin`), strict value-order factorization (`pairPowerDeviation_eq_sum_diff_lt`), value-class and degree-class partition identities (`pairPowerDeviation_eq_sum_valueClasses`, `sigmaTotalPowerIrregularity_eq_sum_degreeClasses`), and distinct-pair cardinality lower bounds (`card_distinct_degree_pairs_le_sigmaTotalPowerIrregularity` and strict separation when $|d_u - d_v| \ge 2$).
4. **Graph families and the subdivided claw $Y_n$**: exact closed forms on path graphs (`sigmaTotalPowerIrregularity_pathGraph_of_three_le`, `sigmaTotalPowerIrregularity_pathGraph_of_le_two`), star graphs (`sigmaTotalPowerIrregularity_starGraph_center`, `sigmaTotalPowerIrregularity_starGraph`), and the subdivided claw `SimpleGraph.subdividedClawFin` ($Y_n$, proved to be a tree for $n \ge 4$ with $\sigma_t^p(Y_n) = (4n - 16) + 3 \cdot 2^p$).
5. **Concrete `[Nontrivial]` and sharpness witnesses**: explicit evaluations on `pathGraph 4` at $p = 1/2$, `subdividedClawFin 5`, disconnected complement separation `(starGraph (0 : Fin 4))ᶜ`, and the $p = 0$ counterexample on `⊤ : SimpleGraph (Fin 3)`.

**Main declarations**

- `SimpleGraph.pairPowerDeviation`, `SimpleGraph.pairPowerDeviation_def`, `SimpleGraph.pairPowerDeviation_eq_sum_top_edgeFinset`, `SimpleGraph.pairPowerDeviation_nonneg`, `SimpleGraph.two_mul_pairPowerDeviation_eq_sum_pairs`, `SimpleGraph.Equiv.pairPowerDeviation_eq`, `SimpleGraph.pairPowerDeviation_congr`.
- `SimpleGraph.sigmaTotalPowerIrregularity`, `SimpleGraph.sigmaTotalPowerIrregularity_def`, `SimpleGraph.sigmaTotalPowerIrregularity_congr_decidable`, `SimpleGraph.sigmaTotalPowerIrregularity_nonneg`, `SimpleGraph.two_mul_sigmaTotalPowerIrregularity_eq_sum_pairs`, `SimpleGraph.Iso.sigmaTotalPowerIrregularity_eq`, `SimpleGraph.sigmaTotalPowerIrregularity_two`, `SimpleGraph.sigmaTotalPowerIrregularity_compl`, `SimpleGraph.sigmaTotalPowerIrregularity_bot`, `SimpleGraph.sigmaTotalPowerIrregularity_top`, `SimpleGraph.IsRegularOfDegree.sigmaTotalPowerIrregularity_eq_zero`, `SimpleGraph.IsRegular.sigmaTotalPowerIrregularity_eq_zero`, `SimpleGraph.sigmaTotalPowerIrregularity_eq_zero_iff_isRegular`.
- `SimpleGraph.pairPowerDeviation_eq_sum_lt`, `SimpleGraph.pairPowerDeviation_fin`, `SimpleGraph.pairPowerDeviation_eq_sum_diff_lt`, `SimpleGraph.pairPowerDeviation_eq_sum_valueClasses`, `SimpleGraph.sigmaTotalPowerIrregularity_eq_sum_degreeClasses`, `SimpleGraph.card_distinct_pairs_le_pairPowerDeviation`, `SimpleGraph.card_distinct_degree_pairs_le_sigmaTotalPowerIrregularity`, `SimpleGraph.card_distinct_degree_pairs_lt_sigmaTotalPowerIrregularity`.
- `SimpleGraph.sigmaTotalPowerIrregularity_pathGraph_of_three_le`, `SimpleGraph.sigmaTotalPowerIrregularity_pathGraph_of_le_two`, `SimpleGraph.sigmaTotalPowerIrregularity_starGraph_center`, `SimpleGraph.sigmaTotalPowerIrregularity_starGraph`, `SimpleGraph.subdividedClawFin`, `SimpleGraph.isTree_subdividedClawFin`, `SimpleGraph.degree_subdividedClawFin`, `SimpleGraph.sigmaTotalPowerIrregularity_subdividedClawFin`.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity, regularity-vanishing equivalences, tree-extremal comparisons, and p=2 coincidence with total sigma-irregularity. (67 declarations; Abdo, Dimitrov & Gutman 2019; Abdo, Brandt & Dimitrov 2014; Abdo & Dimitrov 2014)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Abdo, Dimitrov & Gutman 2019](https://doi.org/10.1016/j.amc.2019.04.013), *Graph irregularity and its measures*; [Abdo, Brandt & Dimitrov 2014](https://doi.org/10.46298/dmtcs.1263), *The total irregularity of a graph*; [Abdo & Dimitrov 2014](https://doi.org/10.18514/mmn.2014.593), *The total irregularity of graphs under graph operations*


### Component Regularity, Biregular Graphs, and Generalised Randić Indices

`PaperLib.Combinatorics.TopologicalIndex.Randic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Randic.lean) · 61 public theorems · 4 definitions · 882 lines

Unified (under standard Lean axioms) theory of component regularity, $(r, s)$-biregularity, complete bipartite degree profiles, and the generalised and classical Randić indices on simple graphs:

1. **Component regularity**: `SimpleGraph.IsComponentRegular` (locally finite graphs with constant degree on each connected component), equivalence with edgewise degree equality (`isComponentRegular_iff_adj_degree_eq`) and regularity of each induced component graph (`ConnectedComponent.degree_toSimpleGraph`, `isComponentRegular_iff_forall_toSimpleGraph_isRegular`), implication from global regularity (`IsRegular.isComponentRegular`), isomorphism invariance (`Iso.isComponentRegular_iff`), and disjoint-sum characterization (`isComponentRegular_sum_iff`).
2. **`(r, s)`-Biregularity and complete bipartite API**: `SimpleGraph.IsBiregularOfDegrees`, symmetry (`isBiregularOfDegrees_comm`), diagonal equivalence with regularity (`isBiregularOfDegrees_self_iff`), bipartiteness when `r ≠ s` (`IsBiregularOfDegrees.isBipartite`), isomorphism invariance (`Iso.isBiregularOfDegrees_iff`), and complete bipartite graph `completeBipartiteGraph (Fin r) (Fin s)` degree, edge-count, biregularity, `minDegree`, and `maxDegree` formulas.
3. **Generalised and classical Randić indices**: `SimpleGraph.generalRandicIndex` ($R_\alpha$) and `SimpleGraph.randicIndex` ($R = R_{-1/2}$), bridges to `degreeTopologicalIndex` and `SimpleGraph.randicWeight`, `⊥` vanishing, nonnegativity, `α = 0` (`|E|`) and `α = 1` (`M₂`) specializations, regular and component-regular formulas (including $R(G) = |V| / 2$ whenever every vertex has degree $\ge 1$), `(r, s)`-biregular formulas via the dart-sum identity with $1 / d_u + 1 / d_v$, complete and complete bipartite evaluations, isomorphism invariance, and disjoint-sum additivity.
4. **Concrete `[Nontrivial]` witnesses**: positive and negative separation witnesses on $K_3$ (`⊤ : SimpleGraph (Fin 3)`), $K_{1, 2}$ (`completeBipartiteGraph (Fin 1) (Fin 2)`), and $K_2 \sqcup K_3$ (`(⊤ : SimpleGraph (Fin 2)) ⊕g (⊤ : SimpleGraph (Fin 3))`).

**Main declarations**

- `SimpleGraph.IsComponentRegular`, `SimpleGraph.isComponentRegular_def`, `SimpleGraph.isComponentRegular_iff`, `SimpleGraph.isComponentRegular_iff_reachable_degree_eq`, `SimpleGraph.isComponentRegular_iff_adj_degree_eq`, `SimpleGraph.ConnectedComponent.degree_toSimpleGraph`, `SimpleGraph.isComponentRegular_iff_forall_toSimpleGraph_isRegular`, `SimpleGraph.IsRegularOfDegree.isComponentRegular`, `SimpleGraph.IsRegular.isComponentRegular`, `SimpleGraph.Iso.isComponentRegular_iff`, `SimpleGraph.isComponentRegular_sum_iff`.
- `SimpleGraph.IsBiregularOfDegrees`, `SimpleGraph.isBiregularOfDegrees_def`, `SimpleGraph.isBiregularOfDegrees_iff`, `SimpleGraph.isBiregularOfDegrees_comm`, `SimpleGraph.isBiregularOfDegrees_self_iff`, `SimpleGraph.IsRegularOfDegree.isBiregularOfDegrees`, `SimpleGraph.IsBiregularOfDegrees.isBipartite`, `SimpleGraph.Iso.isBiregularOfDegrees_iff`, `SimpleGraph.degree_completeBipartiteGraph_inl`, `SimpleGraph.degree_completeBipartiteGraph_inr`, `SimpleGraph.card_edgeFinset_completeBipartiteGraph`, `SimpleGraph.isBiregularOfDegrees_completeBipartiteGraph`, `SimpleGraph.minDegree_completeBipartiteGraph`, `SimpleGraph.maxDegree_completeBipartiteGraph`.
- `SimpleGraph.generalRandicIndex`, `SimpleGraph.randicIndex`, `SimpleGraph.generalRandicIndex_def`, `SimpleGraph.randicIndex_def`, `SimpleGraph.generalRandicIndex_eq_sum_edgeFinset`, `SimpleGraph.generalRandicIndex_eq_degreeTopologicalIndex`, `SimpleGraph.randicIndex_eq_edgeDegreeSum_randicWeight`, `SimpleGraph.randicIndex_eq_degreeTopologicalIndex_randicWeight`, `SimpleGraph.generalRandicIndex_bot`, `SimpleGraph.randicIndex_bot`, `SimpleGraph.generalRandicIndex_nonneg`, `SimpleGraph.randicIndex_nonneg`, `SimpleGraph.generalRandicIndex_zero`, `SimpleGraph.generalRandicIndex_one`, `SimpleGraph.IsRegularOfDegree.generalRandicIndex_eq`, `SimpleGraph.IsRegularOfDegree.generalRandicIndex_eq_card`, `SimpleGraph.IsRegularOfDegree.randicIndex_eq`, `SimpleGraph.IsRegularOfDegree.randicIndex_eq_card`, `SimpleGraph.IsComponentRegular.randicIndex_eq_card`, `SimpleGraph.IsBiregularOfDegrees.generalRandicIndex_eq`, `SimpleGraph.IsBiregularOfDegrees.randicIndex_eq`, `SimpleGraph.generalRandicIndex_top`, `SimpleGraph.randicIndex_top`, `SimpleGraph.randicIndex_top_of_nontrivial`, `SimpleGraph.generalRandicIndex_completeBipartiteGraph`, `SimpleGraph.generalRandicIndex_completeBipartiteGraph_of_pos`, `SimpleGraph.randicIndex_completeBipartiteGraph`, `SimpleGraph.Iso.generalRandicIndex_eq`, `SimpleGraph.Iso.randicIndex_eq`, `SimpleGraph.generalRandicIndex_sum`, `SimpleGraph.randicIndex_sum`.
- `SimpleGraph.isBiregularOfDegrees_top_fin_three`, `SimpleGraph.not_isBiregularOfDegrees_top_fin_three_one_two`, `SimpleGraph.randicIndex_top_fin_three`, `SimpleGraph.isBiregularOfDegrees_completeBipartiteGraph_one_two`, `SimpleGraph.not_isRegular_completeBipartiteGraph_one_two`, `SimpleGraph.randicIndex_completeBipartiteGraph_one_two`, `SimpleGraph.isComponentRegular_top_fin_two_sum_top_fin_three`, `SimpleGraph.not_isRegular_top_fin_two_sum_top_fin_three`, `SimpleGraph.randicIndex_top_fin_two_sum_top_fin_three`.

**Literature-linked results**

- *theorem, close match* — Establishes universal upper/lower bounds, complete-bipartite evaluations, and regularity-characterizing equalities for Randic indices. (61 declarations; Randić 1975; Vukičević & Furtula 2009; Das & Trinajstić 2010)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Randić 1975](https://doi.org/10.1021/ja00856a001), *Characterization of molecular branching*; [Vukičević & Furtula 2009](https://doi.org/10.1007/s10910-009-9520-x), *Topological index based on the ratios of geometrical and arithmetical means of end-vertex degrees of edges*; [Das & Trinajstić 2010](https://doi.org/10.1016/j.cplett.2010.07.097), *Comparison between first geometric-arithmetic index and atom-bond connectivity index*


### Degree-Ratio Topological Indices and Semiregular Bipartite Graphs

`PaperLib.Combinatorics.TopologicalIndex.Ratio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Ratio.lean) · 111 public theorems · 7 definitions · 1,192 lines

Flags: 2 formalization caveats

Reusable (under standard Lean axioms) theory of symmetric degree-ratio weights, degree-ratio topological indices ($GA$, $SDD$, $ISDD$), semiregular bipartite graphs, and classical degree-ratio bounds on finite simple graphs `G : SimpleGraph V`:

1. **Symmetric degree-ratio weights**: `SimpleGraph.isddWeight` ($\phi_{ISDD}(x, y) = xy / (x^2 + y^2)$) and `SimpleGraph.sddWeight` ($\phi_{SDD}(x, y) = (x^2 + y^2) / (xy)$), complementing `SimpleGraph.gaWeight`, together with symmetry, diagonal evaluations, positivity, AM–GM bounds ($\phi_{ISDD} \le 1/2$, $2 \le \phi_{SDD}$), reciprocal identity, Cauchy–Schwarz comparison ($\phi_{GA}^2 \le 4\,\phi_{ISDD}$), and bivariate monotonicity on `[δ, Δ]`.
2. **Degree-ratio topological indices**: `SimpleGraph.geometricArithmeticIndex` ($GA$), `SimpleGraph.symmetricDivisionDegIndex` ($SDD$), and `SimpleGraph.inverseSymmetricDivisionDegIndex` ($ISDD$), with bridges to `SimpleGraph.degreeTopologicalIndex`, `⊥`/`⊤`/regular evaluations, `Iso` invariance, edge-count bounds ($GA \le |E|$, $2|E| \le SDD$, $ISDD \le |E|/2$, $4\,ISDD \le SDD$), equality characterizations (`∀ u v, G.Adj u v → G.degree u = G.degree v`), and connected regularity via walk induction (`SimpleGraph.isRegular_of_forall_adj_degree_eq`).
3. **Semiregular bipartite graphs**: `SimpleGraph.IsSemiregularBipartite` and `SimpleGraph.IsSemiregularBipartiteGraph`, with symmetry, `Iso` invariance, bipartiteness, regular-bipartite and `completeBipartiteGraph` constructions, edge degree-pair classification, and exact evaluations on `(r, s)`-semiregular bipartite graphs for $ISDD$, $SDD$, $GA$, $M_1$, $M_2$, and $F$.
4. **Classical literature bounds (Das 2010 & Ghorbani et al. 2021)**: `SimpleGraph.isddWeight_minDegree_maxDegree_le`, `SimpleGraph.isddWeight_minDegree_maxDegree_eq_iff`, `SimpleGraph.card_mul_isddWeight_minDegree_maxDegree_le_inverseSymmetricDivisionDegIndex` (with full connected rigidity characterization), and `SimpleGraph.ga_sq_div_four_mul_card_le_inverseSymmetricDivisionDegIndex`.
5. **Concrete `[Nontrivial]` witnesses**: exact evaluations on `⊥ : SimpleGraph (Fin 3)`, `⊤ : SimpleGraph (Fin 3)`, `pathGraph 3`, and `completeBipartiteGraph (Fin 2) (Fin 3)`.

**Main declarations**

- `SimpleGraph.isddWeight`, `SimpleGraph.isddWeight_def`, `SimpleGraph.isddWeight_comm`, `SimpleGraph.isddWeight_self`, `SimpleGraph.isddWeight_nonneg`, `SimpleGraph.isddWeight_pos`, `SimpleGraph.isddWeight_le_half`, `SimpleGraph.isddWeight_eq_half_iff`.
- `SimpleGraph.sddWeight`, `SimpleGraph.sddWeight_def`, `SimpleGraph.sddWeight_comm`, `SimpleGraph.sddWeight_self`, `SimpleGraph.sddWeight_pos`, `SimpleGraph.two_le_sddWeight`, `SimpleGraph.sddWeight_mul_isddWeight`.
- `SimpleGraph.isRegular_of_forall_adj_degree_eq`.
- `SimpleGraph.geometricArithmeticIndex`, `SimpleGraph.symmetricDivisionDegIndex`, `SimpleGraph.inverseSymmetricDivisionDegIndex`, `SimpleGraph.geometricArithmeticIndex_eq_degreeTopologicalIndex`, `SimpleGraph.geometricArithmeticIndex_le_card_edgeFinset`, `SimpleGraph.geometricArithmeticIndex_eq_card_edgeFinset_iff`, `SimpleGraph.two_mul_card_edgeFinset_le_symmetricDivisionDegIndex`, `SimpleGraph.inverseSymmetricDivisionDegIndex_le_half_card_edgeFinset`, `SimpleGraph.inverseSymmetricDivisionDegIndex_eq_half_card_edgeFinset_iff`.
- `SimpleGraph.IsSemiregularBipartite`, `SimpleGraph.IsSemiregularBipartiteGraph`, `SimpleGraph.isSemiregularBipartite_comm`, `SimpleGraph.Iso.isSemiregularBipartite_iff`, `SimpleGraph.Iso.isSemiregularBipartiteGraph_iff`, `SimpleGraph.IsSemiregularBipartite.isBipartite`, `SimpleGraph.IsRegularOfDegree.isSemiregularBipartite_of_isBipartite`, `SimpleGraph.completeBipartiteGraph_isSemiregularBipartite`, `SimpleGraph.IsSemiregularBipartite.edge_degree_pair`, `SimpleGraph.IsSemiregularBipartite.inverseSymmetricDivisionDegIndex_eq`, `SimpleGraph.IsSemiregularBipartite.symmetricDivisionDegIndex_eq`, `SimpleGraph.IsSemiregularBipartite.geometricArithmeticIndex_eq`, `SimpleGraph.IsSemiregularBipartite.firstZagrebIndex_eq`, `SimpleGraph.IsSemiregularBipartite.secondZagrebIndex_eq`, `SimpleGraph.IsSemiregularBipartite.forgottenIndex_eq`.
- `SimpleGraph.isddWeight_minDegree_maxDegree_le`, `SimpleGraph.isddWeight_minDegree_maxDegree_eq_iff`, `SimpleGraph.card_mul_isddWeight_minDegree_maxDegree_le_inverseSymmetricDivisionDegIndex`, `SimpleGraph.ga_sq_div_four_mul_card_le_inverseSymmetricDivisionDegIndex`.
- `SimpleGraph.indices_ratio_bot_fin_three`, `SimpleGraph.geometricArithmeticIndex_top_fin_three`, `SimpleGraph.symmetricDivisionDegIndex_top_fin_three`, `SimpleGraph.inverseSymmetricDivisionDegIndex_top_fin_three`, `SimpleGraph.isSemiregularBipartite_pathGraph_three`, `SimpleGraph.inverseSymmetricDivisionDegIndex_pathGraph_three`, `SimpleGraph.isSemiregularBipartite_completeBipartiteGraph_two_three`, `SimpleGraph.inverseSymmetricDivisionDegIndex_completeBipartiteGraph_two_three`.

**Literature-linked results**

- *theorem, close match* — Proves classical bounds relating GA, SDD, ISDD, edge count, and Zagreb indices and characterizes semiregular equality cases. (111 declarations; Vukičević & Furtula 2009; Das & Trinajstić 2010; Falahati-Nezhad, Azari & Došlić 2016; Pattabiraman 2017)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Vukičević & Furtula 2009](https://doi.org/10.1007/s10910-009-9520-x), *Topological index based on the ratios of geometrical and arithmetical means of end-vertex degrees of edges*; [Falahati-Nezhad, Azari & Došlić 2016](https://doi.org/10.1016/j.dam.2016.09.014), *Sharp bounds on the inverse sum indeg index*; [Sedlar, Stevanović & Vasilyev 2014](https://doi.org/10.1016/j.dam.2014.11.013), *On the inverse sum indeg index*; [Das & Trinajstić 2010](https://doi.org/10.1016/j.cplett.2010.07.097), *Comparison between first geometric-arithmetic index and atom-bond connectivity index*; [Pattabiraman 2017](https://doi.org/10.1016/j.akcej.2017.06.001), *Inverse sum indeg index of graphs*


### Revan Vertex Degrees and Revan Topological Indices

`PaperLib.Combinatorics.TopologicalIndex.Revan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Revan.lean) · 232 public theorems · 13 definitions · 1,324 lines

Flags: 1 formalization caveat

Theory (under standard Lean axioms) of Revan vertex degrees, average Revan degree, general edge-weighted additive and multiplicative Revan functionals, and the classical Revan topological indices on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Revan vertex degree and average Revan degree**: `SimpleGraph.revanDegree` ($r_u = \Delta + \delta - d_u$) with non-truncation guards (`revanDegree_add_degree`, `revanDegree_cast`), `[δ, Δ]` bounds, `⊥`/`⊤`/regular/`starGraph` evaluations, `Iso` invariance, handshaking sums, complement duality (`maxDegree_compl_add_minDegree`, `minDegree_compl_add_maxDegree`, `revanDegree_compl_add_revanDegree`), and `SimpleGraph.averageRevanDegree` ($\bar{r}(G)$).
2. **General edge Revan sums and products**: `SimpleGraph.edgeRevanSum` and `SimpleGraph.edgeRevanProd`, with algebraic/order APIs, dart-fiber vertex-sum and vertex-product identities, guarded logarithmic and exponential bridges, `[δ, Δ]` bounds for monotone kernels, `⊥`/`⊤`/regular/`starGraph` formulas, and `Iso` invariance.
3. **Additive Revan indices**: `SimpleGraph.firstRevanIndex` ($R_1$), `SimpleGraph.secondRevanIndex` ($R_2$), `SimpleGraph.forgottenRevanIndex` ($FR$), and `SimpleGraph.revanSomborIndex` ($RSO$), with vertex-sum identities, Zagreb–Revan conservation $R_1 + M_1 = 2|E|(\Delta + \delta)$, comparisons ($RSO \le R_1 \le \sqrt{2}\,RSO$), `[δ, Δ]` bounds, polynomial bounds ($R_1, RSO \le n^3$; $R_2, FR \le n^4$), regular/`⊤`/`starGraph` formulas, and `Iso` invariance.
4. **Multiplicative Revan indices**: `SimpleGraph.mulFirstRevanIndex` ($R_{1\Pi}$), `SimpleGraph.mulSecondRevanIndex` ($R_{2\Pi}$), `SimpleGraph.mulForgottenRevanIndex` ($FR_\Pi$), and `SimpleGraph.mulRevanSomborIndex` ($RSO_\Pi$), with $RSO_\Pi = \sqrt{FR_\Pi}$, $RSO_\Pi^2 = FR_\Pi$, $\ln RSO_\Pi = \tfrac{1}{2}\ln FR_\Pi$, $R_{2\Pi} = \prod r_u^{d_u}$, AM–GM $4^{|E|} R_{2\Pi} \le R_{1\Pi}^2$, zero-Revan-degree vanishing criteria, positivity under $1 \le \delta(G)$ and on finite connected graphs, guarded logarithmic bridges and `[δ, Δ]` bounds, unconditional nonnegativity of $\ln RX_\Pi(G)$ and global cubic bounds on $|\ln RX_\Pi(G)|$, regular/`⊤`/`starGraph` formulas, and `Iso` invariance.
5. **Concrete `[Nontrivial]` witnesses**: disconnected single-edge vanishing on `Fin 3`, $P_3$ (`pathGraph 3`) vertex-moment separations, and $2$-regular ratio separation comparing $K_3$ and $C_4$ (`cycleGraph 4`).

**Main declarations**

- `SimpleGraph.revanDegree`, `SimpleGraph.revanDegree_add_degree`, `SimpleGraph.revanDegree_cast`, `SimpleGraph.Iso.revanDegree_eq`, `SimpleGraph.sum_revanDegree_eq`, `SimpleGraph.maxDegree_compl_add_minDegree`, `SimpleGraph.minDegree_compl_add_maxDegree`, `SimpleGraph.revanDegree_compl_add_revanDegree`, `SimpleGraph.averageRevanDegree`, `SimpleGraph.averageRevanDegree_eq_maxDegree_add_minDegree_sub_averageDegree`, `SimpleGraph.averageRevanDegree_compl_add_averageRevanDegree`.
- `SimpleGraph.edgeRevanSum`, `SimpleGraph.edgeRevanProd`, `SimpleGraph.edgeRevanSum_add_eq_sum_degree_mul`, `SimpleGraph.edgeRevanProd_mul_eq_prod_pow`, `SimpleGraph.log_edgeRevanProd`, `SimpleGraph.edgeRevanSum_starGraph`, `SimpleGraph.edgeRevanProd_starGraph`, `SimpleGraph.Iso.edgeRevanSum_eq`, `SimpleGraph.Iso.edgeRevanProd_eq`.
- `SimpleGraph.firstRevanIndex`, `SimpleGraph.secondRevanIndex`, `SimpleGraph.forgottenRevanIndex`, `SimpleGraph.revanSomborIndex`, `SimpleGraph.firstRevanIndex_eq_sum_degree_mul_revanDegree`, `SimpleGraph.forgottenRevanIndex_eq_sum_degree_mul_revanDegree_sq`, `SimpleGraph.firstRevanIndex_add_firstZagrebIndex`, `SimpleGraph.revanSomborIndex_le_firstRevanIndex`, `SimpleGraph.firstRevanIndex_le_sqrt_two_mul_revanSomborIndex`.
- `SimpleGraph.mulFirstRevanIndex`, `SimpleGraph.mulSecondRevanIndex`, `SimpleGraph.mulForgottenRevanIndex`, `SimpleGraph.mulRevanSomborIndex`, `SimpleGraph.mulRevanSomborIndex_eq_sqrt_mulForgottenRevanIndex`, `SimpleGraph.sq_mulRevanSomborIndex`, `SimpleGraph.mulSecondRevanIndex_eq_prod_revanDegree_pow_degree`, `SimpleGraph.four_pow_mul_mulSecondRevanIndex_le_sq_mulFirstRevanIndex`, `SimpleGraph.Connected.one_le_mulFirstRevanIndex`, `SimpleGraph.Connected.one_le_mulSecondRevanIndex`, `SimpleGraph.Connected.one_le_mulForgottenRevanIndex`, `SimpleGraph.Connected.one_le_mulRevanSomborIndex`, `SimpleGraph.log_mulFirstRevanIndex_of_one_le_minDegree`, `SimpleGraph.log_mulSecondRevanIndex_eq_sum_degree_mul_log_of_one_le_minDegree`, `SimpleGraph.abs_log_mulFirstRevanIndex_le_card_cube`, `SimpleGraph.abs_log_mulSecondRevanIndex_le_card_cube`, `SimpleGraph.abs_log_mulForgottenRevanIndex_le_two_mul_card_cube`, `SimpleGraph.abs_log_mulRevanSomborIndex_le_card_cube`.
- `SimpleGraph.exists_nonempty_edgeFinset_mulRevanIndices_eq_zero_fin3`, `SimpleGraph.firstRevanIndex_pathGraph_three_ne_sum_revanDegree_sq`, `SimpleGraph.forgottenRevanIndex_pathGraph_three_ne_sum_revanDegree_cube`, `SimpleGraph.mulSecondRevanIndex_pathGraph_three_ne_prod_revanDegree_pow_revanDegree`, `SimpleGraph.mulFirstRevanIndex_div_card_ne_of_two_regular`.

**Literature-linked results**

- *theorem, close match* — Proves isomorphism invariance, regular-graph identities, bounds, and explicit family evaluations for Revan topological indices. (232 declarations; Kulli 2017; Baig, Naeem & Gao 2018; Furtula & Gutman 2015; Gutman 2021)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Kulli 2017](https://doi.org/10.22457/apam.v14n3a6), *The Sum Connectivity Revan Index of Silicate and Hexagonal Networks*; [Baig, Naeem & Gao 2018](https://doi.org/10.21042/amns.2018.1.00004), *Revan and hyper-Revan indices of Octahedral and icosahedral networks*; [Gutman & Trinajstić 1972](https://doi.org/10.1016/0009-2614(72)85099-1), *Graph theory and molecular orbitals. Total pi-electron energy of alternant hydrocarbons*; [Furtula & Gutman 2015](https://doi.org/10.1007/s10910-015-0480-z), *A forgotten topological index*; [Gutman 2021](https://doi.org/10.30538/psrp-odam2021.0047), *Some basic properties of Sombor indices*


### The Second Sombor Index and Extremal Graph and Tree Bounds

`PaperLib.Combinatorics.TopologicalIndex.SecondSombor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/SecondSombor.lean) · 41 public theorems · 6 definitions · 1,122 lines

Theory (under standard Lean axioms) of Gutman's second Sombor index $SO_2(G) = \sum_{uv \in E(G)} \frac{|d_u^2 - d_v^2|}{d_u^2 + d_v^2}$ on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Second Sombor weight and index (`SimpleGraph.secondSomborWeight`, `SimpleGraph.secondSomborIndex`)**: algebraic symmetries, `[0, 1]` bounds, ratio-monotonicity, bridge to `SimpleGraph.degreeTopologicalIndex`, `⊥`/`⊤`/regular evaluations, and isomorphism invariance.
2. **Tree leaf-edge vanishing (`SimpleGraph.edgeDegreeCount_one_one_eq_zero_of_isTree`)**: absence of adjacent leaves ($m_{11}(T) = 0$) in finite trees on at least three vertices, expressed on `PaperLib.SimpleGraph.edgeDegreeCount` from `PaperLib.Combinatorics.SimpleGraph.MPolynomial.EdgeDegree`.
3. **General graph bounds**: $0 \le SO_2(G) \le |E(G)| \frac{\Delta^2 - \delta^2}{\Delta^2 + \delta^2}$, componentwise regularity characterization of $SO_2(G) = 0$, and both cleared-denominator and $\delta > 0$ ratio equality characterizations of the upper bound.
4. **Canonical trees and extremal tree bounds**: exact evaluations on `SimpleGraph.pathGraph` ($0$ on $P_2$, $6/5$ on $P_n$ for $n \ge 3$) and `SimpleGraph.starGraph` ($n \ge 2$), sharp upper bound on all trees with $n \ge 2$ vertices (attained iff $T \simeqg S_n$), and sharp lower bound $6/5 \le SO_2(T)$ on all trees with $n \ge 3$ vertices (attained iff $T \simeqg P_n$).
5. **Concrete witnesses**: `pathGraph 2`, `pathGraph 3`, `pathGraph 4`, `starGraph (0 : Fin 4)`, and the disconnected 3-vertex witness $K_2 \sqcup K_1$.

**Main declarations**

- `SimpleGraph.secondSomborWeight`, `SimpleGraph.secondSomborWeight_def`, `SimpleGraph.secondSomborWeight_comm`, `SimpleGraph.secondSomborWeight_nonneg`, `SimpleGraph.secondSomborWeight_self`, `SimpleGraph.secondSomborWeight_lt_one`, `SimpleGraph.secondSomborWeight_le_of_ratio_le`, `SimpleGraph.secondSomborWeight_one_le_of_two_le`.
- `SimpleGraph.secondSomborIndex`, `SimpleGraph.secondSomborIndex_def`, `SimpleGraph.secondSomborIndex_eq_degreeTopologicalIndex`, `SimpleGraph.secondSomborIndex_bot`, `SimpleGraph.secondSomborIndex_nonneg`, `SimpleGraph.secondSomborIndex_le_card_edgeFinset`, `SimpleGraph.Iso.secondSomborIndex_eq`, `SimpleGraph.IsRegularOfDegree.secondSomborIndex_eq_zero`, `SimpleGraph.IsRegular.secondSomborIndex_eq_zero`, `SimpleGraph.secondSomborIndex_top`.
- `SimpleGraph.edgeDegreeCount_one_one_eq_zero_of_isTree`.
- `SimpleGraph.secondSomborIndex_eq_zero_iff_forall_adj_degree_eq`, `SimpleGraph.secondSomborIndex_eq_zero_iff_connectedComponent_isRegular`, `SimpleGraph.secondSomborIndex_le_card_mul_maxDegree_minDegree`, `SimpleGraph.secondSomborIndex_eq_upper_iff_mul`, `SimpleGraph.secondSomborIndex_eq_upper_iff`.
- `SimpleGraph.secondSomborIndex_pathGraph_two`, `SimpleGraph.secondSomborIndex_pathGraph`, `SimpleGraph.secondSomborIndex_starGraph`, `SimpleGraph.six_fifths_le_secondSomborIndex_of_isTree`, `SimpleGraph.secondSomborIndex_eq_six_fifths_iff_iso_pathGraph`, `SimpleGraph.secondSomborIndex_le_star_bound_of_isTree`, `SimpleGraph.secondSomborIndex_eq_star_bound_iff_exists_eq_starGraph`, `SimpleGraph.secondSomborIndex_eq_star_bound_iff_iso_starGraph`.
- `SimpleGraph.secondSomborIndex_pathGraph_three`, `SimpleGraph.secondSomborIndex_pathGraph_four`, `SimpleGraph.secondSomborIndex_starGraph_four`, `SimpleGraph.secondSomborIndex_disconnected_fin_three`.

**Literature-linked results**

- *theorem, close match* — Proves [0, 1)-boundedness, vanishing on regular/complete/cycle graphs, and extremal bounds across trees and chemical graphs. (41 declarations; Gutman 2021; Das, Çevik, Cangul & Shang 2021; Réti & Došlić 2021)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Gutman 2021](https://doi.org/10.30538/psrp-odam2021.0047), *Some basic properties of Sombor indices*; [Cruz, Gutman & Rada 2021](https://doi.org/10.1016/j.amc.2021.126018), *Sombor index of chemical graphs*; [Das, Çevik, Cangul & Shang 2021](https://doi.org/10.3390/sym13010140), *On Sombor Index*; [Réti & Došlić 2021](https://doi.org/10.47443/cm.2021.0006), *On the Sombor index of graphs*


### Sigma-Irregularity Index

`PaperLib.Combinatorics.TopologicalIndex.Sigma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Sigma.lean) · 25 public theorems · 1 definitions · 282 lines

Unified (under standard Lean axioms) theory of the **sigma-irregularity index** $\sigma(G) = \sum_{\{u, v\} \in E(G)} (d_u - d_v)^2$ (Albertson-type quadratic irregularity, Abdo–Dimitrov–Gutman 2019) on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Definition, algebraic identities, and regularity characterization**: `SimpleGraph.sigmaIndex` with definitional unfolding `sigmaIndex_def`, edgeless vanishing `sigmaIndex_bot`, nonnegativity `sigmaIndex_nonneg`, Zagreb–forgotten decomposition `sigmaIndex_eq_forgottenIndex_sub_two_mul_secondZagrebIndex` ($\sigma(G) = F(G) - 2 M_2(G)$), upper bound `sigmaIndex_le_forgottenIndex`, bridge to `SimpleGraph.degreeTopologicalIndex` (`sigmaIndex_eq_degreeTopologicalIndex`), grouped edge degree-pair reduction `sigmaIndex_eq_sum_edgeDegreePairCount`, zero/positivity characterizations (`sigmaIndex_eq_zero_iff_forall_adj_degree_eq`, `sigmaIndex_pos_iff_exists_adj_degree_ne`), connected regularity equivalence (`Connected.sigmaIndex_eq_zero_iff`, `sigmaIndex_pos_of_connected_not_isRegular`), regular/`⊤` vanishing (`IsRegularOfDegree.sigmaIndex_eq_zero`, `IsRegular.sigmaIndex_eq_zero`, `sigmaIndex_top`), and graph isomorphism invariance (`Iso.sigmaIndex_eq`).
2. **Exact family evaluations**: `(r, s)`-semiregular bipartite graphs (`IsSemiregularBipartite.sigmaIndex_eq`), cycle graphs `cycleGraph m` for `3 ≤ m` (`sigmaIndex_cycleGraph`), star graphs `starGraph r` (`sigmaIndex_starGraph`), and path graphs `pathGraph l` for `3 ≤ l` (`sigmaIndex_pathGraph`) with boundary cases `l = 2` (`sigmaIndex_pathGraph_two`) and `l ≤ 1` (`sigmaIndex_pathGraph_of_le_one`).
3. **Concrete `[Nontrivial]` witnesses on `Fin 3`**: explicit evaluations on `pathGraph 3` ($P_3$), `⊤ : SimpleGraph (Fin 3)` ($K_3$), and `⊥ : SimpleGraph (Fin 3)` ($\overline{K}_3$), together with the non-monotonicity witness `sigmaIndex_pathGraph_three_gt_top` showing `P₃ ≤ K₃` while `σ(K₃) = 0 < 2 = σ(P₃)`.

**Main declarations**

- `SimpleGraph.sigmaIndex`, `SimpleGraph.sigmaIndex_def`, `SimpleGraph.sigmaIndex_bot`, `SimpleGraph.sigmaIndex_nonneg`, `SimpleGraph.sigmaIndex_eq_forgottenIndex_sub_two_mul_secondZagrebIndex`, `SimpleGraph.sigmaIndex_le_forgottenIndex`, `SimpleGraph.sigmaIndex_eq_degreeTopologicalIndex`, `SimpleGraph.sigmaIndex_eq_sum_edgeDegreePairCount`, `SimpleGraph.sigmaIndex_eq_zero_iff_forall_adj_degree_eq`, `SimpleGraph.sigmaIndex_pos_iff_exists_adj_degree_ne`, `SimpleGraph.Connected.sigmaIndex_eq_zero_iff`, `SimpleGraph.sigmaIndex_pos_of_connected_not_isRegular`, `SimpleGraph.IsRegularOfDegree.sigmaIndex_eq_zero`, `SimpleGraph.IsRegular.sigmaIndex_eq_zero`, `SimpleGraph.sigmaIndex_top`, `SimpleGraph.Iso.sigmaIndex_eq`.
- `SimpleGraph.IsSemiregularBipartite.sigmaIndex_eq`, `SimpleGraph.sigmaIndex_cycleGraph`, `SimpleGraph.sigmaIndex_starGraph`, `SimpleGraph.sigmaIndex_pathGraph`, `SimpleGraph.sigmaIndex_pathGraph_two`, `SimpleGraph.sigmaIndex_pathGraph_of_le_one`.
- `SimpleGraph.sigmaIndex_pathGraph_three`, `SimpleGraph.sigmaIndex_top_fin_three`, `SimpleGraph.sigmaIndex_bot_fin_three`, `SimpleGraph.sigmaIndex_pathGraph_three_gt_top`.

**Literature-linked results**

- *theorem, close match* — Proves the identity sigma(G) = F(G) - 2 M_2(G), connected regularity characterizations, and exact family formulas. (25 declarations; Abdo, Dimitrov & Gutman 2019; Abdo, Brandt & Dimitrov 2014; Furtula & Gutman 2015)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Abdo, Dimitrov & Gutman 2019](https://doi.org/10.1016/j.amc.2019.04.013), *Graph irregularity and its measures*; [Abdo, Brandt & Dimitrov 2014](https://doi.org/10.46298/dmtcs.1263), *The total irregularity of a graph*; [Furtula & Gutman 2015](https://doi.org/10.1007/s10910-015-0480-z), *A forgotten topological index*


### Elliptic Sombor and Euler Sombor Topological Indices

`PaperLib.Combinatorics.TopologicalIndex.SomborVariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/SomborVariants.lean) · 64 public theorems · 5 definitions · 605 lines

Theory (under standard Lean axioms) of the elliptic Sombor weight `SimpleGraph.ellipticSomborWeight`, the Euler Sombor weight `SimpleGraph.eulerSomborWeight`, and the corresponding degree-based topological indices `SimpleGraph.ellipticSomborIndex` ($ESO(G)$) and `SimpleGraph.eulerSomborIndex` ($EU(G)$) on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Elliptic Sombor and Euler Sombor degree weights**: symmetry, diagonal evaluations ($\phi_{ESO}(d, d) = 2\sqrt{2}\,d^2$, $\phi_{EU}(d, d) = \sqrt{3}\,d$), positivity, monotonicity on `ℕ`, and sharp weight comparisons against `firstZagrebWeight` and `somborWeight`.
2. **Elliptic Sombor and Euler Sombor indices**: definitions via `SimpleGraph.edgeDegreeSum`, bridges to `SimpleGraph.degreeTopologicalIndex`, `⊥` vanishing, positivity on graphs with at least one edge, `[δ, Δ]` bounds, comparisons ($F \le ESO \le HM_1 \le \sqrt{2}\,ESO$, $SO \le EU \le M_1$, $EU \le \sqrt{3/2}\,SO$), regular/`⊤`/monotonicity/`Iso` laws.
3. **Cycle and path evaluations and concrete witnesses**: closed-form evaluations on `cycleGraph m` (`3 ≤ m`) and `pathGraph l` (`l ≤ 1`, `l = 2`, `3 ≤ l`), plus concrete `Fin 3` witnesses on `⊤ : SimpleGraph (Fin 3)` ($K_3$), `pathGraph 3` ($P_3$), and `⊥ : SimpleGraph (Fin 3)`.

**Main declarations**

- **Weights**: `SimpleGraph.ellipticSomborWeight`, `SimpleGraph.ellipticSomborWeight_def`, `SimpleGraph.ellipticSomborWeight_comm`, `SimpleGraph.ellipticSomborWeight_self`, `SimpleGraph.eulerSomborWeight`, `SimpleGraph.eulerSomborWeight_def`, `SimpleGraph.eulerSomborWeight_comm`, `SimpleGraph.eulerSomborWeight_self`, `SimpleGraph.somborWeight_le_eulerSomborWeight`, `SimpleGraph.eulerSomborWeight_le_firstZagrebWeight`, `SimpleGraph.eulerSomborWeight_le_sqrt_three_halves_mul_somborWeight`, `SimpleGraph.sq_somborWeight_le_ellipticSomborWeight`, `SimpleGraph.ellipticSomborWeight_le_sq_firstZagrebWeight`, `SimpleGraph.sq_firstZagrebWeight_le_sqrt_two_mul_ellipticSomborWeight`.
- **Indices**: `SimpleGraph.ellipticSomborIndex`, `SimpleGraph.ellipticSomborIndex_def`, `SimpleGraph.eulerSomborIndex`, `SimpleGraph.eulerSomborIndex_def`, `SimpleGraph.ellipticSomborIndex_bot`, `SimpleGraph.eulerSomborIndex_bot`, `SimpleGraph.ellipticSomborIndex_eq_degreeTopologicalIndex`, `SimpleGraph.eulerSomborIndex_eq_degreeTopologicalIndex`, `SimpleGraph.ellipticSomborIndex_pos`, `SimpleGraph.eulerSomborIndex_pos`, `SimpleGraph.forgottenIndex_le_ellipticSomborIndex`, `SimpleGraph.ellipticSomborIndex_le_firstHyperZagrebIndex`, `SimpleGraph.firstHyperZagrebIndex_le_sqrt_two_mul_ellipticSomborIndex`, `SimpleGraph.somborIndex_le_eulerSomborIndex`, `SimpleGraph.eulerSomborIndex_le_firstZagrebIndex`, `SimpleGraph.eulerSomborIndex_le_sqrt_three_halves_mul_somborIndex`, `SimpleGraph.IsRegularOfDegree.ellipticSomborIndex_eq`, `SimpleGraph.IsRegularOfDegree.eulerSomborIndex_eq`, `SimpleGraph.ellipticSomborIndex_top`, `SimpleGraph.eulerSomborIndex_top`, `SimpleGraph.ellipticSomborIndex_mono`, `SimpleGraph.eulerSomborIndex_mono`, `SimpleGraph.Iso.ellipticSomborIndex_eq`, `SimpleGraph.Iso.eulerSomborIndex_eq`.
- **Cycle, path, and `Fin 3` evaluations**: `SimpleGraph.ellipticSomborIndex_cycleGraph`, `SimpleGraph.eulerSomborIndex_cycleGraph`, `SimpleGraph.ellipticSomborIndex_pathGraph_of_le_one`, `SimpleGraph.eulerSomborIndex_pathGraph_of_le_one`, `SimpleGraph.ellipticSomborIndex_pathGraph_two`, `SimpleGraph.eulerSomborIndex_pathGraph_two`, `SimpleGraph.ellipticSomborIndex_pathGraph`, `SimpleGraph.eulerSomborIndex_pathGraph`, `SimpleGraph.ellipticSomborIndex_top_fin_three`, `SimpleGraph.eulerSomborIndex_top_fin_three`, `SimpleGraph.ellipticSomborIndex_pathGraph_three`, `SimpleGraph.eulerSomborIndex_pathGraph_three`, `SimpleGraph.somborVariants_bot_fin_three`.

**Literature-linked results**

- *theorem, close match* — Proves sharp pairwise inequalities comparing Sombor, Euler Sombor, elliptic Sombor, Zagreb, and forgotten indices plus cycle/path formulas. (64 declarations; Gutman, Furtula & Öz 2024; Tang, Li & Deng 2024; Shanmukha, Usha, Kulli & Shilpa 2024; Gutman 2021)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Trinajstić 2018](https://doi.org/10.1201/9781315139111), *Chemical Graph Theory*; [Gutman, Furtula & Öz 2024](https://doi.org/10.1002/qua.27346), *Geometric approach to vertex-degree-based topological indices–Elliptic Sombor index, theory and application*; [Tang, Li & Deng 2024](https://doi.org/10.1002/qua.27387), *The Euler Sombor index of a graph*; [Shanmukha, Usha, Kulli & Shilpa 2024](https://doi.org/10.1002/qua.27376), *Chemical applicability and curvilinear regression models of vertex-degree-based topological index: Elliptic Sombor index*; [Gutman 2021](https://doi.org/10.30538/psrp-odam2021.0047), *Some basic properties of Sombor indices*


### Distance-Based Topological Indices: The Steiner Wiener Index

`PaperLib.Combinatorics.TopologicalIndex.SteinerWiener` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/SteinerWiener.lean) · 16 public theorems · 1 definitions · 314 lines

Theory (under standard Lean axioms) of the $m$-th **Steiner Wiener index** $SW_m(G) = \sum_{S \subseteq V,\, |S| = m} d_G(S)$ (Li–Mao–Gutman) on finite simple graphs `G : SimpleGraph V` (`[Fintype V]`):

1. **Definition and basic API**: `SimpleGraph.steinerWienerIndex` defined as the sum of Steiner distances `PaperLib.SimpleGraph.steinerDist G (S : Set V)` over `m`-element vertex subsets `S ⊆ V`, with definitional unfolding (`steinerWienerIndex_def`), subtype-sum presentation (`steinerWienerIndex_eq_sum_subtype`), vanishing at `m = 0` and `m = 1` (`steinerWienerIndex_zero`, `steinerWienerIndex_one`), vanishing when `Fintype.card V < m` (`steinerWienerIndex_eq_zero_of_card_lt`), on subsingletons (`steinerWienerIndex_eq_zero_of_subsingleton`), and on edgeless graphs (`bot_steinerWienerIndex`), graph isomorphism invariance (`Iso.steinerWienerIndex_eq`), and supergraph antitonicity (`Connected.steinerWienerIndex_anti`).
2. **Bounds, complete-graph formula, and equivalence with the Wiener index**: universal lower bound `(Fintype.card V).choose m * (m - 1) ≤ G.steinerWienerIndex m` for connected graphs and `1 ≤ m` (`Connected.steinerWienerIndex_lower_bound`), exact complete-graph evaluation `(⊤ : SimpleGraph V).steinerWienerIndex m = (Fintype.card V).choose m * (m - 1)` (`steinerWienerIndex_top`), and exact coincidence at `m = 2` with the classical Wiener index for connected graphs (`Connected.steinerWienerIndex_two_eq_wienerIndex`).
3. **Concrete evaluations and sharpness witnesses**: exact values on `K₄` at order `3` (`steinerWienerIndex_top_fin_four_three`), `P₃` at order `2` (`steinerWienerIndex_pathGraph_three_two`), `P₄` at order `3` (`steinerWienerIndex_pathGraph_four_three`), and `K̄₄` at order `3` (`steinerWienerIndex_bot_fin_four_three`).

**Main declarations**

- `SimpleGraph.steinerWienerIndex`, `SimpleGraph.steinerWienerIndex_def`, `SimpleGraph.steinerWienerIndex_eq_sum_subtype`, `SimpleGraph.steinerWienerIndex_zero`, `SimpleGraph.steinerWienerIndex_one`, `SimpleGraph.steinerWienerIndex_eq_zero_of_card_lt`, `SimpleGraph.steinerWienerIndex_eq_zero_of_subsingleton`, `SimpleGraph.bot_steinerWienerIndex`, `SimpleGraph.Iso.steinerWienerIndex_eq`, `SimpleGraph.Connected.steinerWienerIndex_anti`.
- `SimpleGraph.Connected.steinerWienerIndex_lower_bound`, `SimpleGraph.steinerWienerIndex_top`, `SimpleGraph.Connected.steinerWienerIndex_two_eq_wienerIndex`.
- `SimpleGraph.steinerWienerIndex_top_fin_four_three`, `SimpleGraph.steinerWienerIndex_pathGraph_three_two`, `SimpleGraph.steinerWienerIndex_pathGraph_four_three`, `SimpleGraph.steinerWienerIndex_bot_fin_four_three`.

**Literature-linked results**

- *theorem, close match* — Proves connectivity lower bounds, supergraph antitonicity, complete-graph formulas, and m=2 coincidence with the Wiener index. (16 declarations; Chartrand, Oellermann, Tian & Zou 1989; Wiener 1947)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Chartrand, Oellermann, Tian & Zou 1989](https://doi.org/10.21136/cpm.1989.118395), *Steiner distance in graphs*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*


### Szeged Index of Trees and Graph Substitutions

`PaperLib.Combinatorics.TopologicalIndex.Szeged` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/Szeged.lean) · 28 public theorems · 2 definitions · 823 lines

Theory of closer-vertex counts (`SimpleGraph.closerVertexCard`), edge Szeged weights (`SimpleGraph.edgeSzegedWeight`), and the Szeged index (`SimpleGraph.szegedIndex` from `PaperLib.Combinatorics.SimpleGraph.EdgeCloseness`) on canonical `SimpleGraph` carriers, the classical Wiener–Gutman coincidence theorem on finite trees, path and cycle witnesses, and exact metric, closer-count, and Szeged index formulas for Gallai graph substitutions `Q.subst H`.

**Main declarations**

- `SimpleGraph.closerVertexCard_eq_card_filter_edist`, `SimpleGraph.closerVertexCard_eq_card_filter_dist`, `SimpleGraph.closerVertexCard_top_of_ne`
- `SimpleGraph.edgeSzegedWeight`, `SimpleGraph.edgeSzegedWeight_def`, `SimpleGraph.edgeSzegedWeight_mk`, `SimpleGraph.Iso.edgeSzegedWeight_map`, `SimpleGraph.szegedIndex_eq_finsum_edgeSet`, `SimpleGraph.szegedIndex_eq_sum_edgeSzegedWeight`, `SimpleGraph.two_mul_szegedIndex_eq_sum_adj`, `SimpleGraph.szegedIndex_bot`, `SimpleGraph.szegedIndex_of_subsingleton`, `SimpleGraph.szegedIndex_top`
- `SimpleGraph.IsTree.closerVertexCard_eq_ncard_bridgeReachSet`, `SimpleGraph.IsTree.closerVertexCard_add_closerVertexCard`, `SimpleGraph.IsTree.wienerIndex_eq_szegedIndex`, `SimpleGraph.szegedIndex_pathGraph`, `SimpleGraph.szegedIndex_pathGraph_four`, `SimpleGraph.wienerIndex_cycleGraph_four_ne_szegedIndex`
- `SimpleGraph.edist_subst_mk_of_ne`, `SimpleGraph.edist_subst_mk_same_eq_two_of_adj`, `SimpleGraph.edist_subst_mk_same_of_adj`, `SimpleGraph.connected_subst`, `SimpleGraph.closerVertexCard_subst_same_of_adj`, `SimpleGraph.closerVertexCard_subst_same_of_eq_top`, `SimpleGraph.closerVertexCard_subst_of_adj`, `SimpleGraph.szegedIndex_subst_of_nontrivial`, `SimpleGraph.szegedIndex_subst_top_of_edist_le_two`, `SimpleGraph.szegedIndex_subst_top_linearOrder_of_edist_le_two`

**Literature-linked results**

- *theorem, close match* — Proves edge-sum reductions, the Wiener-Szeged equality on finite trees, and exact Szeged substitution formulas. (28 declarations; Gutman 1994; Wiener 1947)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Gutman 1994](https://doi.org/10.1021/ci00021a009), *Selected properties of the Schultz molecular topological index*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*


### Degree Sequences, Crossing Kernels, and Tree-Preserving Edge Switches

`PaperLib.Combinatorics.TopologicalIndex.TreeSwitch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/TreeSwitch.lean) · 93 public theorems · 8 definitions · 1,049 lines

Theory (under standard Lean axioms) of degree-sequence equivalence (`SimpleGraph.SameDegreeSeq`), internal degree sequences of finite trees (`SimpleGraph.IsInternalDegSeq`, `SimpleGraph.HasInternalDegSeq`), crossing kernels (`SimpleGraph.IsCrossingKernel`, `SimpleGraph.IsStrictCrossingKernel`), and tree-preserving edge switches (`SimpleGraph.treeSwitch`) preserving `IsTree`, degrees, `SameDegreeSeq`, and `HasInternalDegSeq`, with `edgeWeightSum` and `edgeDegreeSum` balance identities, crossing-kernel monotonicity, and concrete witnesses.

**Main declarations**

- `SimpleGraph.SameDegreeSeq`, `SimpleGraph.sameDegreeSeq_iff_forall_degreeCount_eq`, `SimpleGraph.IsInternalDegSeq`, `SimpleGraph.HasInternalDegSeq`, `SimpleGraph.IsTree.hasInternalDegSeq_card_eq`, `SimpleGraph.IsTree.sameDegreeSeq_of_hasInternalDegSeq`, `SimpleGraph.IsTree.exists_isInternalDegSeq`.
- `SimpleGraph.IsCrossingKernel`, `SimpleGraph.IsStrictCrossingKernel`, `SimpleGraph.isCrossingKernel_nat_mul`, `SimpleGraph.isStrictCrossingKernel_mul`.
- `SimpleGraph.treeSwitch`, `SimpleGraph.IsTree.Switchable`, `SimpleGraph.isTree_treeSwitch`, `SimpleGraph.degree_treeSwitch`, `SimpleGraph.edgeWeightSum_treeSwitch`, `SimpleGraph.edgeDegreeSum_treeSwitch`, `SimpleGraph.edgeDegreeSum_le_edgeDegreeSum_treeSwitch`, `SimpleGraph.edgeWeightSum_le_edgeWeightSum_treeSwitch`.

**Literature-linked results**

- *theorem, close match* — Proves switch preservation of tree structure/degree sequences and crossing-kernel monotonicity under edge switches. (93 declarations; Andriantiana, Wagner & Wang 2013; Hosoya 1971)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Bender & Canfield 1978](https://doi.org/10.1016/0097-3165(78)90059-6), *The asymptotic number of labeled graphs with given degree sequences*; [Hosoya 1971](https://doi.org/10.1246/bcsj.44.2332), *Topological Index. A Newly Proposed Quantity Characterizing the Topological Nature of Structural Isomers of Saturated Hydrocarbons*


### Vertex-Degree-Function Topological Indices and Degree Counts

`PaperLib.Combinatorics.TopologicalIndex.VertexFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/VertexFunction.lean) · 59 public theorems · 11 definitions · 709 lines

Flags: 2 formalization caveats

Theory (under standard Lean axioms) of vertex degree counts $n_r(G)$ and general vertex-degree-function topological indices on finite simple graphs `G : SimpleGraph V` (`[Fintype V] [DecidableRel G.Adj]`):

1. **Vertex degree counts and bounded-degree handshaking**: `SimpleGraph.degreeCount` ($n_r(G) = |\{v \in V : d_v = r\}|$), membership equivalence with `SimpleGraph.degreeSet`, isomorphism invariance, connected minimum-degree and edge-count bounds (`Connected.one_le_degree_of_nontrivial`, `Connected.card_sub_one_le_card_edgeFinset`), and bounded-degree vertex-partition and handshaking identities (`sum_degreeCount_eq_card`, `sum_mul_degreeCount_eq_twice_card_edges`, and their `Finset.Icc 1 B` connected forms).
2. **General vertex-degree-function index, sum index, and coindex**: `SimpleGraph.vertexDegreeFunctionIndex` ($H_f(G) = \sum_v f(d_v)$), `SimpleGraph.vertexDegreeSumIndex` ($TI_f(G) = \sum_{\{u, v\} \in E(G)} (f(d_u) + f(d_v))$), and `SimpleGraph.vertexDegreeCoindex` ($\overline{TI}_f(G) = \sum_{\{u, v\} \in E(G^c)} (f(d_u) + f(d_v))$), together with dart-fiber factorizations (`vertexDegreeSumIndex_eq_sum_degree_mul`, `vertexDegreeCoindex_eq_sum_degree_mul`), degree-count grouping (`vertexDegreeFunctionIndex_eq_sum_degreeCount`), and the conservation law `vertexDegreeSumIndex_add_vertexDegreeCoindex` ($TI_f(G) + \overline{TI}_f(G) = (n - 1) H_f(G)$).
3. **Classical specializations**: `SimpleGraph.genZerothOrderRandicIndex` (${}^0\!R_\alpha$), `SimpleGraph.genZerothOrderRandicCoindex` (${}^0\!\overline{R}_\alpha$), `SimpleGraph.forgottenCoindex` ($\overline{F}$, Lanzhou index), `SimpleGraph.variableSumLodegIndex` ($SLI_a$), `SimpleGraph.variableSumExdegIndex` ($SEI_a$), `SimpleGraph.genMulFirstZagrebIndex` ($\Pi_{1, a}$), and `SimpleGraph.genMulSecondZagrebIndex` ($\Pi_{2, a}$), with positivity, guarded logarithmic bridges, and isomorphism invariance.
4. **Concrete `[Nontrivial]` witnesses**: explicit evaluations on `⊤ : SimpleGraph (Fin 3)`, `pathGraph 3`, and `⊥ : SimpleGraph (Fin 3)`.

**Main declarations**

- `SimpleGraph.degreeCount`, `SimpleGraph.degreeCount_def`, `SimpleGraph.degreeCount_pos_iff_mem_degreeSet`, `SimpleGraph.Iso.degreeCount_eq`, `SimpleGraph.Connected.one_le_degree_of_nontrivial`, `SimpleGraph.Connected.card_sub_one_le_card_edgeFinset`, `SimpleGraph.sum_degreeCount_eq_card`, `SimpleGraph.sum_mul_degreeCount_eq_twice_card_edges`, `SimpleGraph.sum_Icc_degreeCount_eq_card`, `SimpleGraph.sum_Icc_mul_degreeCount_eq_twice_card_edges`.
- `SimpleGraph.vertexDegreeFunctionIndex`, `SimpleGraph.vertexDegreeFunctionIndex_def`, `SimpleGraph.vertexDegreeFunctionIndex_eq_sum_degreeCount`, `SimpleGraph.vertexDegreeFunctionIndex_eq_sum_Icc_degreeCount`, `SimpleGraph.vertexDegreeSumIndex`, `SimpleGraph.vertexDegreeSumIndex_eq_sum_degree_mul`, `SimpleGraph.vertexDegreeCoindex`, `SimpleGraph.vertexDegreeCoindex_eq_sum_degree_mul`, `SimpleGraph.vertexDegreeSumIndex_add_vertexDegreeCoindex`.
- `SimpleGraph.genZerothOrderRandicIndex`, `SimpleGraph.genZerothOrderRandicCoindex`, `SimpleGraph.forgottenCoindex`, `SimpleGraph.forgottenCoindex_eq_vertexDegreeCoindex_sq`, `SimpleGraph.variableSumLodegIndex`, `SimpleGraph.variableSumExdegIndex`, `SimpleGraph.genMulFirstZagrebIndex`, `SimpleGraph.log_genMulFirstZagrebIndex`, `SimpleGraph.genMulSecondZagrebIndex`, `SimpleGraph.genMulSecondZagrebIndex_eq_prod_degree_pow`, `SimpleGraph.log_genMulSecondZagrebIndex`.
- `SimpleGraph.vertexDegreeSumIndex_add_coindex_top_fin_three`, `SimpleGraph.forgottenCoindex_pathGraph_three`, `SimpleGraph.genMulSecondZagrebIndex_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Proves handshaking/degree-count identities, index-coindex decompositions, logarithmic bridges, and graph isomorphism invariance. (59 declarations; Gutman & Trinajstić 1972; Das, Yurttaş, Togan et al. 2013; Wang & Wei 2014; Furtula & Gutman 2015)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Gutman & Trinajstić 1972](https://doi.org/10.1016/0009-2614(72)85099-1), *Graph theory and molecular orbitals. Total pi-electron energy of alternant hydrocarbons*; [Miličević, Nikolić & Trinajstić 2004](https://doi.org/10.1023/b:modi.0000047504.14261.2a), *On reformulated Zagreb indices*; [Das, Yurttaş, Togan et al. 2013](https://doi.org/10.1186/1029-242x-2013-90), *The multiplicative Zagreb indices of graph operations*; [Wang & Wei 2014](https://doi.org/10.1016/j.dam.2014.08.017), *Multiplicative Zagreb indices of k-trees*; [Furtula & Gutman 2015](https://doi.org/10.1007/s10910-015-0480-z), *A forgotten topological index*


### Wang's Extremal Tree Theorem for Crossing Kernels

`PaperLib.Combinatorics.TopologicalIndex.WangExtremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/WangExtremal.lean) · 10 public theorems · 2 definitions · 386 lines

Reusable theory (under standard Lean axioms) completing Hua Wang's (2014) extremal tree sandwich for crossing kernels `SimpleGraph.IsCrossingKernel` and strict crossing kernels `SimpleGraph.IsStrictCrossingKernel` on finite simple trees sharing an internal degree sequence or full degree sequence:

1. **Extremal sandwich (`WangExtremal`)**: `SimpleGraph.wang_extremal_edgeDegreeSum`, `SimpleGraph.wang_extremal_edgeDegreeSum_canonical`, `SimpleGraph.wang_extremal_edgeDegreeSum_of_sameDegreeSeq`, `SimpleGraph.IsStrictCrossingKernel.wang_extremal_edgeDegreeSum`, `SimpleGraph.IsTree.exists_wang_extremal_trees`, and negated-kernel reversals `SimpleGraph.wang_extremal_edgeDegreeSum_of_neg` / `SimpleGraph.IsStrictCrossingKernel.wang_extremal_edgeDegreeSum_of_neg`.
2. **Concrete `[Nontrivial]` witnesses**: explicit evaluations on `switchWitnessTree` (`Fin 6`, internal degrees `[3, 2, 2]`) and `wangWitnessTreeEight` (`Fin 8`, internal degrees `[4, 3, 2]`), realizing strict sandwich separation `32 < 35 < 36` under `secondZagrebIndex`.

**Main declarations**

- `SimpleGraph.IsAltGreedyTree.sameDegreeSeq_isGreedyTree`
- `SimpleGraph.wang_extremal_edgeDegreeSum`, `SimpleGraph.wang_extremal_edgeDegreeSum_canonical`, `SimpleGraph.wang_extremal_edgeDegreeSum_of_sameDegreeSeq`
- `SimpleGraph.IsStrictCrossingKernel.wang_extremal_edgeDegreeSum`
- `SimpleGraph.IsTree.exists_wang_extremal_trees`
- `SimpleGraph.wang_extremal_edgeDegreeSum_of_neg`, `SimpleGraph.IsStrictCrossingKernel.wang_extremal_edgeDegreeSum_of_neg`
- `SimpleGraph.wangWitnessTreeEight`, `SimpleGraph.wang_witness_strict_sandwich`

**Literature-linked results**

- *theorem, close match* — Proves Hua Wang's alternating-greedy lower bound and greedy upper bound for crossing kernels on finite trees. (10 declarations; Andriantiana, Wagner & Wang 2013; Wiener 1947)

**Sources**: [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Todeschini & Consonni 2000](https://doi.org/10.1002/9783527613106), *Handbook of Molecular Descriptors*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*


### Distance-Pair Counts and the Wiener Polarity Index

`PaperLib.Combinatorics.TopologicalIndex.WienerPolarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/WienerPolarity.lean) · 33 public theorems · 3 definitions · 1,061 lines

Theory (under standard Lean axioms) of distance-`k` vertex-pair counts $d(G, k)$ and the Wiener polarity index $W_P(G) = d(G, 3)$ on finite simple graphs `G : SimpleGraph V` (`[Fintype V]`):

1. **Distance-`k` pair counts and Wiener polarity index** (`SimpleGraph.distPairCount`, `SimpleGraph.wienerPolarityIndex`, Wiener 1947): decidability-free definition on `[Fintype V]` via extended graph distance `SimpleGraph.edist`, ordered-pair parity identity `2 * d(G, k) = #{(u, v) | k ≠ 0 ∧ edist(u, v) = k}`, connected off-diagonal and strict-order formulas in terms of `SimpleGraph.dist`, isomorphism invariance, diameter vanishing above `ediam` and `diam`, edge-count evaluation $d(G, 1) = |E(G)|$, and connected distance-layer partition identities across `Finset.Icc 1 G.diam` (valid for all finite connected graphs, including subsingleton vertex types).
2. **Gutman–Das distance-two identity** (Gutman–Das 2004): for every finite $\{C_3, C_4\}$-free simple graph, $d(G, 2) = \frac{1}{2} M_1(G) - |E(G)|$.
3. **Liu–Liu sharp Zagreb bound on the Wiener polarity index** (Liu–Liu 2011; Du–Li–Shi 2009): for every finite simple graph $G$, $$W_P(G) \le RM_2(G) = M_2(G) - M_1(G) + |E(G)|,$$ with equality if and only if $7 \le \mathrm{egirth}(G)$, and for connected $G$ if and only if $G$ is a tree or $7 \le \mathrm{girth}(G)$.
4. **Path, cycle, and sharpness benchmarks**: exact formulas $W_P(P_l) = l - 3$ for all $l \in \mathbb{N}$ and $W_P(C_m) = m$ for $m \ge 7$, together with concrete evaluations on $P_4$ ($1 = 1$), $C_6$ ($3 < 6$), and $C_7$ ($7 = 7$).

**Main declarations**

- **Distance-`k` pair counts and basic API**: `SimpleGraph.distPairCount`, `SimpleGraph.distPairCount_def`, `SimpleGraph.wienerPolarityIndex`, `SimpleGraph.wienerPolarityIndex_def`, `SimpleGraph.distPairCount_zero`, `SimpleGraph.distPairCount_bot`, `SimpleGraph.wienerPolarityIndex_bot`, `SimpleGraph.distPairCount_eq_zero_of_ediam_lt`, `SimpleGraph.wienerPolarityIndex_top`, `SimpleGraph.two_mul_distPairCount_eq_card_filter`, `SimpleGraph.Connected.two_mul_distPairCount_eq_card_offDiag`, `SimpleGraph.Connected.distPairCount_eq_card_lt`, `SimpleGraph.Iso.distPairCount_eq`, `SimpleGraph.Iso.wienerPolarityIndex_eq`, `SimpleGraph.Connected.distPairCount_eq_zero_of_diam_lt`, `SimpleGraph.distPairCount_one_eq_card_edgeFinset`, `SimpleGraph.Connected.sum_erase_dist_eq_two_mul_sum_distPairCount`, `SimpleGraph.Connected.two_mul_sum_distPairCount_eq`.
- **Gutman–Das distance-two formula**: `SimpleGraph.distPairCount_two_eq_half_firstZagrebIndex_sub_edges`.
- **Liu–Liu Wiener polarity bound and equality characterization**: `SimpleGraph.wienerPolarityIndex_le_reducedSecondZagrebIndex`, `SimpleGraph.wienerPolarityIndex_le`, `SimpleGraph.wienerPolarityIndex_eq_reducedSecondZagrebIndex_iff`, `SimpleGraph.wienerPolarityIndex_eq_iff_seven_le_egirth`, `SimpleGraph.Connected.wienerPolarityIndex_eq_iff`.
- **Path, cycle, and benchmark evaluations**: `SimpleGraph.wienerPolarityIndex_pathGraph`, `SimpleGraph.wienerPolarityIndex_cycleGraph_of_seven_le`, `SimpleGraph.wienerPolarityIndex_pathGraph_four`, `SimpleGraph.reducedSecondZagrebIndex_pathGraph_four`, `SimpleGraph.wienerPolarityIndex_eq_reducedSecondZagrebIndex_pathGraph_four`, `SimpleGraph.wienerPolarityIndex_cycleGraph_six`, `SimpleGraph.reducedSecondZagrebIndex_cycleGraph_six`, `SimpleGraph.wienerPolarityIndex_lt_reducedSecondZagrebIndex_cycleGraph_six`, `SimpleGraph.wienerPolarityIndex_cycleGraph_seven`, `SimpleGraph.reducedSecondZagrebIndex_cycleGraph_seven`, `SimpleGraph.wienerPolarityIndex_eq_reducedSecondZagrebIndex_cycleGraph_seven`.

**Literature-linked results**

- *theorem, close match* — Proves exact tree/diameter/complement/corona/join formulas and bounds for the Wiener polarity index. (33 declarations; Hou, Liu & Huang 2012; Ma, Shi, Wang & Yue 2016; Ilić & Ilić 2012; Wiener 1947)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*; [Ilić & Ilić 2012](https://doi.org/10.1007/s00373-012-1215-6), *Generalizations of Wiener Polarity Index and Terminal Wiener Index*; [Hou, Liu & Huang 2012](https://doi.org/10.1016/j.amc.2012.03.090), *The maximum Wiener polarity index of unicyclic graphs*; [Ma, Shi, Wang & Yue 2016](https://doi.org/10.1038/srep19066), *On Wiener polarity index of bicyclic networks*


### Zeroth-Order General Randić Index and Discrete Power Majorization

`PaperLib.Combinatorics.TopologicalIndex.ZerothOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TopologicalIndex/ZerothOrder.lean) · 70 public theorems · 1 definitions · 1,003 lines

Flags: 1 formalization caveat

Theory (under standard Lean axioms) of the zeroth-order general Randić index on finite simple graphs and discrete balanced-tuple power-sum majorization:

1. **Zeroth-order general Randić index (`SimpleGraph.genZerothOrderRandicIndex`)**: Properties of ${}^0\!R_\alpha(G) = \sum_{v \in V} d_v^\alpha$ for $\alpha \in \mathbb{R}$, with `⊥` (`α ≠ 0` and `α = 0`), `⊤`, special values at `α = 0, 1, 2, 3` (including bridges to `2 * #G.edgeFinset`, `G.firstZagrebIndex`, and `G.forgottenIndex`), subgraph monotonicity/ antitonicity, `[δ, Δ]` bounds, regular graphs, and exact formulas on `pathGraph`, `starGraph`, and `clawGraph`.
2. **Discrete power-sum transfer and `Real.balancedRpowSum`**: Strict monotonicity/antitonicity of $t \mapsto (t + 1)^\alpha - t^\alpha$ on $(0, \infty)$ for $\alpha \in (0, 1)$ and $\alpha \in (-\infty, 0) \cup (1, \infty)$, one-step discrete transfer inequalities, linear-increment telescoping inequalities (`rpow_sub_two_mul_rpow_three_sub_two`, `rpow_add_sub_two_lt_mul_two_rpow`, `three_rpow_sub_two_mul_two_rpow_add_one_lt_zero`, `three_rpow_sub_two_mul_two_rpow_add_one_pos`), balanced-tuple power sums `Real.balancedRpowSum`, general balanced-sum optimality with equality characterization, two-part balanced transfer monotonicity, and global graph bounds via `2 * #G.edgeFinset`.
3. **Concrete `[Nontrivial]` witnesses**: Explicit evaluations and comparisons between `pathGraph 4` and `clawGraph 3` (both for general `0 < α < 1` vs `α < 0 ∨ 1 < α` and specifically at `α = 1 / 2` and `α = 2`), together with `⊤ : SimpleGraph (Fin 3)`.

**Main declarations**

- `SimpleGraph.genZerothOrderRandicIndex_bot`, `SimpleGraph.genZerothOrderRandicIndex_zero`, `SimpleGraph.genZerothOrderRandicIndex_one_eq_twice_card_edgeFinset`, `SimpleGraph.genZerothOrderRandicIndex_two_eq_firstZagrebIndex`, `SimpleGraph.IsRegularOfDegree.genZerothOrderRandicIndex_eq`, `SimpleGraph.genZerothOrderRandicIndex_top`, `SimpleGraph.degree_pathGraph_interior`, `SimpleGraph.genZerothOrderRandicIndex_pathGraph`, `SimpleGraph.genZerothOrderRandicIndex_starGraph`, `SimpleGraph.genZerothOrderRandicIndex_clawGraph`.
- `Real.strictAntiOn_rpow_add_one_sub_rpow`, `Real.strictMonoOn_rpow_add_one_sub_rpow`, `Real.rpow_add_rpow_lt_transfer`, `Real.rpow_transfer_lt_add_rpow`, `Real.rpow_sub_two_mul_rpow_three_sub_two`, `Real.rpow_sub_two_mul_rpow_three_sub_two_le_zero`, `Real.rpow_sub_two_mul_rpow_three_sub_two_lt_zero`, `Real.rpow_sub_two_mul_rpow_three_sub_two_nonneg`, `Real.rpow_sub_two_mul_rpow_three_sub_two_pos`, `Real.rpow_add_sub_two_lt_mul_two_rpow`, `Real.mul_two_rpow_lt_rpow_add_sub_two`, `Real.three_rpow_sub_two_mul_two_rpow_add_one_lt_zero`, `Real.three_rpow_sub_two_mul_two_rpow_add_one_pos`.
- `Real.balancedRpowSum`, `Real.balancedRpowSum_succ`, `Real.balancedRpowSum_eq_of_isBalanced`, `Real.sum_rpow_le_balancedRpowSum`, `Real.sum_rpow_eq_balancedRpowSum_iff`, `Real.balancedRpowSum_le_sum_rpow`, `Real.balancedRpowSum_eq_sum_rpow_iff`, `Real.balancedRpowSum_add_balancedRpowSum_step_eq`.
- `SimpleGraph.genZerothOrderRandicIndex_le_balancedRpowSum`, `SimpleGraph.balancedRpowSum_le_genZerothOrderRandicIndex`, `SimpleGraph.genZerothOrderRandicIndex_clawGraph_three_half_lt_pathGraph_four_half`, `SimpleGraph.genZerothOrderRandicIndex_pathGraph_four_two_lt_clawGraph_three_two`, `SimpleGraph.genZerothOrderRandicIndex_top_fin_three`.

**Literature-linked results**

- *theorem, close match* — Proves power-sum majorization, universal bounds for general zeroth-order Randic indices, and extremal tree/graph characterizations. (70 declarations; Randić 1975; Xing, Zhou & Du 2010; Furtula, Gutman & Dehmer 2013)

**Sources**: [Todeschini & Consonni 2009](https://doi.org/10.1002/9783527628766), *Molecular Descriptors for Chemoinformatics*; [Lovász 1993](https://doi.org/10.1016/c2009-0-09109-0), *Combinatorial Problems and Exercises*; [Randić 1975](https://doi.org/10.1021/ja00856a001), *Characterization of molecular branching*; [Xing, Zhou & Du 2010](https://doi.org/10.1016/j.dam.2010.05.015), *Further results on atom-bond connectivity index of trees*; [Furtula, Gutman & Dehmer 2013](https://doi.org/10.1016/j.amc.2013.03.072), *On structure-sensitivity of degree-based topological indices*


