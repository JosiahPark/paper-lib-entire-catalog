# Ordered Graph

Area `PaperLib.Combinatorics.OrderedGraph` of DeepMind's PaperLib: 13 modules, 674 public theorems, 132 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostPerfectTiling` | 8 | Almost-Perfect Tilings in Ordered Graphs |
| `BaloghLiTreglown` | 1 | Balogh–Li–Treglown Ordered Absorbing Theorem |
| `Basic` | 117 | Foundations of Ordered Simple Graphs |
| `BinaryMatrix` | 88 | Binary Matrices and Ordered Bipartite Graph Equivalence |
| `BipartiteSaturation` | 48 | Bipartite and Binary Matrix Saturation Dichotomy |
| `Bottlegraph` | 20 | Bottlegraphs and Ordered Critical Chromatic Numbers |
| `ExtremalRamsey` | 68 | Ordered Turán Numbers, Bipartite Subadditivity, and Ordered Ramsey Theory |
| `IntervalColoring` | 60 | Interval Colorings, Ordered Multipartite Blow-ups, and Ordered Erdős–Stone–Simonovits |
| `MonotonePath` | 46 | Relative Ordered Extremal Numbers, Subadditivity, and Monotone Paths |
| `NestedMatching` | 41 | Nested Matchings, Matrix Routes, Anti-Diagonal Extremal Theory, and Queue Graphs |
| `Saturation` | 79 | Ordered Graph Saturation and the Bošković–Keszegh Dichotomy |
| `Tiling` | 71 | Graph Tilings, Ordered Tilings, Chains, and the Lo–Markström Absorbing Lemma |
| `TuranDensity` | 27 | Unordered and Ordered Turán Densities, Interval Colorings, and the Pach–Tardos Theorem |

### Almost-Perfect Tilings in Ordered Graphs

`PaperLib.Combinatorics.OrderedGraph.AlmostPerfectTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/AlmostPerfectTiling.lean) · 8 public theorems · 3 definitions · 757 lines

Flags: states conjecture(s)

This module establishes the Balogh–Li–Treglown almost-perfect ordered tiling theorem via simple-bottlegraph transfer, together with the ordered Shokoufandeh–Zhao conjecture and concrete finite witnesses:

1. **Simple-bottlegraph-to-host ordered tiling transfer** (`SimpleGraph.exists_propOrderedTiling_of_isSimpleBottlegraph`): given a simple bottlegraph `B` of `H`, applying `SimpleGraph.komlos_tiling` to a uniform blow-up `B(t)` and iterating `SimpleGraph.exists_ordered_subsets_of_finset_family` inside each copy of `B(t)` yields a `(y - η)`-proportional ordered `H`-tiling whenever `δ(G) ≥ (1 - 1 / χ_cr(B)) * n`.
2. **Balogh–Li–Treglown almost-perfect ordered tiling theorem** (`SimpleGraph.blt_almost_perfect_ordered_tiling`, `SimpleGraph.blt_almost_perfect_ordered_tiling_of_eq_bot`): `δ(G) ≥ (1 - 1 / χ_cr^*(H)) * n` forces a `(1 - η)`-proportional ordered `H`-tiling via a uniform bottlegraph blow-up and an ordered apex-padding construction on `Fin (n + u)`.
3. **Ordered Shokoufandeh–Zhao conjecture** (`SimpleGraph.OrderedShokoufandehZhaoConjecture`): formalizes Conjecture 11.1 of Freschi–Treglown (2022) and proves that it implies `blt_almost_perfect_ordered_tiling` (`OrderedShokoufandehZhaoConjecture.blt_almost_perfect`).

**Main declarations**

- `SimpleGraph.exists_propOrderedTiling_of_isSimpleBottlegraph`
- `SimpleGraph.blt_almost_perfect_ordered_tiling`, `SimpleGraph.blt_almost_perfect_ordered_tiling_of_eq_bot`
- `SimpleGraph.OrderedShokoufandehZhaoConjecture`, `SimpleGraph.orderedShokoufandehZhaoConjecture_def`, `SimpleGraph.OrderedShokoufandehZhaoConjecture.blt_almost_perfect`
- `SimpleGraph.hasPropOrderedTiling_pathGraph_two_top_fin_four`, `SimpleGraph.hasPropOrderedTiling_pathGraph_two_top_fin_five`, `SimpleGraph.not_hasPerfectOrderedTiling_pathGraph_two_top_fin_five`

**Literature-linked results**

- *conjecture, close match* — Ordered Shokoufandeh-Zhao minimum-degree conjecture for almost-perfect ordered graph tilings. (1 declaration; Conlon, Fox, Lee & Sudakov 2016; Pach & Tardos 2006; Messuti, Rödl & Schacht 2016)
- *theorem, close match* — Theorems proved under standard Lean axioms in Almost-Perfect Tilings in Ordered Graphs. (8 declarations; Pach & Tardos 2006; Conlon, Fox, Lee & Sudakov 2016; Messuti, Rödl & Schacht 2016)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Conlon, Fox, Lee & Sudakov 2016](https://doi.org/10.1016/j.jctb.2016.06.007), *Ordered Ramsey numbers*; [Pach & Tardos 2006](https://doi.org/10.1007/bf02773960), *Forbidden paths and cycles in ordered graphs and matrices*; [Messuti, Rödl & Schacht 2016](https://doi.org/10.1016/j.jctb.2016.03.003), *Packing minor-closed families of graphs into complete graphs*


### Balogh–Li–Treglown Ordered Absorbing Theorem

`PaperLib.Combinatorics.OrderedGraph.BaloghLiTreglown` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/BaloghLiTreglown.lean) · 1 public theorems · 1 definitions · 1,482 lines

Proves `SimpleGraph.blt_ordered_absorbing` on canonical `SimpleGraph (Fin n)` carriers: for every ordered graph `H` on `Fin h` (`1 ≤ h`) and `η > 0`, there exist `n₀ : ℕ` and `0 < ν ≤ η` such that every `G` on `Fin n` (`n ≥ n₀`) with `δ(G) ≥ (1 - 1 / χ_<(H) + η) * n` contains an absorbing set `Abs` with `#Abs ≤ ν * n` for every disjoint `W` satisfying `h ∣ #W` and `#W ≤ ν ^ 3 * n`, via multipartite degree regularity (`multipartite_regularity_degree_form`), ordered Key Lemma (`card_completePartite_orderedSets_ge_of_isUniform`), reduced-graph clique walks, chain concatenation (`exists_orderedChains_concat`), and `lo_markstrom_ordered_absorbing`.

**Main declarations**

- `SimpleGraph.blt_ordered_absorbing`: Balogh–Li–Treglown ordered absorbing theorem.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Balogh–Li–Treglown Ordered Absorbing Theorem. (1 declaration; Pach & Tardos 2006; Conlon, Fox, Lee & Sudakov 2016; Komlós 2000)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Pach & Tardos 2006](https://doi.org/10.1007/bf02773960), *Forbidden paths and cycles in ordered graphs and matrices*; [Conlon, Fox, Lee & Sudakov 2016](https://doi.org/10.1016/j.jctb.2016.06.007), *Ordered Ramsey numbers*; [Komlós 2000](https://doi.org/10.1007/s004930070020), *Tiling Turán Theorems*


### Foundations of Ordered Simple Graphs

`PaperLib.Combinatorics.OrderedGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/Basic.lean) · 117 public theorems · 25 definitions · 910 lines

Foundational theory of ordered simple graphs on canonical Mathlib `SimpleGraph` carriers equipped with order structures (`Preorder`, `PartialOrder`, `LinearOrder`, and `Fin n`):

1. **Ordered copies, containment, and avoidance**: `OrderedCopy`, `IsOrderedContained` (`F ⊑ₒ G`), `OrderedFree`, functoriality, forgetful bridges to `Copy`/`⊑`/`Free`, and order-iso invariance.
2. **Order reversal on `Fin n`**: `reverseOrderedGraph`, `reverseOrderedGraphIso`, edge-count preservation, and reversal invariance of ordered containment and avoidance.
3. **Left/right neighborhoods, extremal neighbors, and `Fin` spacing**: `leftNeighborFinset`, `rightNeighborFinset`, `leftDegree`, `rightDegree`, degree-sum identities, `IsLeftmostNeighbor`, `IsRightmostNeighbor`, farthest/closest left/right neighbor predicates, uniqueness, existence, strictness and span bounds, order-reversal duality, and `Fin` strict-monotone spacing.
4. **Ordered properties of `pathGraph`**: monotone-path containment characterization, left/right neighborhoods and degrees, reversal self-duality, and exact edge count `n - 1`.

**Main declarations**

- `SimpleGraph.OrderedCopy`, `OrderedCopy.{mk',ofStrictMono,id,comp,ofLE,induce,mapOrderIso}`, `SimpleGraph.IsOrderedContained`, `SimpleGraph.OrderedFree`, `IsOrderedContained.isContained`, `Free.orderedFree`, `isOrderedContained_map_orderIso_iff`, `orderedFree_bot`
- `SimpleGraph.reverseOrderedGraph`, `reverseOrderedGraphIso`, `OrderedCopy.reverse`, `card_edgeFinset_reverseOrderedGraph`, `isOrderedContained_reverseOrderedGraph_iff`
- `SimpleGraph.leftNeighborFinset`, `rightNeighborFinset`, `leftDegree`, `rightDegree`, `leftDegree_add_rightDegree`, `sum_leftDegree_eq_card_edgeFinset`, `sum_rightDegree_eq_card_edgeFinset`, `IsLeftmostNeighbor`, `IsRightmostNeighbor`, `IsFarthestLeftNeighbor`, `IsClosestLeftNeighbor`, `IsClosestRightNeighbor`, `IsFarthestRightNeighbor`, `isLeftmostNeighbor_lt_isRightmostNeighbor_iff`, `degree_sub_one_le_sub_of_isLeftmostNeighbor_isRightmostNeighbor`, `leftNeighborFinset_reverseOrderedGraph`, `isLeftmostNeighbor_reverseOrderedGraph_iff`, `strictMono_fin_add_sub_le`
- `SimpleGraph.pathGraph_adj_succ`, `pathGraph_isOrderedContained_of_le`, `isOrderedContained_pathGraph_iff`, `reverseOrderedGraph_pathGraph`, `leftDegree_pathGraph`, `rightDegree_pathGraph`, `edgeFinset_pathGraph`, `card_edgeFinset_pathGraph`

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Foundations of Ordered Simple Graphs. (25 declarations; Pach & Tardos 2006; Conlon, Fox, Lee & Sudakov 2016; Milans, Stolee & West 2015)
- *theorem, related* — Theorems proved under standard Lean axioms in Foundations of Ordered Simple Graphs. (25 declarations; Pach & Tardos 2006; Conlon, Fox, Lee & Sudakov 2016; Milans, Stolee & West 2015)
- *theorem, related* — Theorems proved under standard Lean axioms in Foundations of Ordered Simple Graphs. (25 declarations; Pach & Tardos 2006; Conlon, Fox, Lee & Sudakov 2016; Milans, Stolee & West 2015)
- *theorem, related* — Theorems proved under standard Lean axioms in Foundations of Ordered Simple Graphs. (25 declarations; Pach & Tardos 2006; Conlon, Fox, Lee & Sudakov 2016; Milans, Stolee & West 2015)
- *theorem, related* — Theorems proved under standard Lean axioms in Foundations of Ordered Simple Graphs. (17 declarations; Pach & Tardos 2006; Conlon, Fox, Lee & Sudakov 2016; Milans, Stolee & West 2015)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Pach & Tardos 2006](https://doi.org/10.1007/bf02773960), *Forbidden paths and cycles in ordered graphs and matrices*; [Conlon, Fox, Lee & Sudakov 2016](https://doi.org/10.1016/j.jctb.2016.06.007), *Ordered Ramsey numbers*; [Milans, Stolee & West 2015](https://doi.org/10.4310/joc.2015.v6.n4.a3), *Ordered Ramsey theory and track representations of graphs*


### Binary Matrices and Ordered Bipartite Graph Equivalence

`PaperLib.Combinatorics.OrderedGraph.BinaryMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/BinaryMatrix.lean) · 88 public theorems · 27 definitions · 945 lines

Flags: 6 formalization caveats

Binary ($0$–$1$) matrix containment, Hamming weight, single-entry augmentation, saturation predicates, greedy extension, extremal binary matrix saturation functions, and the order-isomorphic and saturation-preserving bridge to ordered bipartite simple graphs on `SimpleGraph.orderedBipartiteCompleteGraph`.

**Main declarations**

- `Matrix.BinaryMatrix.instBooleanAlgebraBool`, `Matrix.BinaryMatrix.bot_apply_bool`, `Matrix.le_iff_bool`: scoped pointwise Boolean lattice structure on `Matrix R C Bool` (`false < true`).
- `Matrix.BinaryMatrixCopy`, `Matrix.HasBinarySubmatrix`, `Matrix.BinaryMatrixFree`: order-preserving row/column submatrix embeddings (`1`-entries preserved), containment, and avoidance, with reflexivity, transitivity, order-isomorphism invariance, and transpose symmetry.
- `Matrix.binaryWeight`, `Matrix.setTrue`: Hamming weight and single-entry `true` augmentation `A[r, c ↦ 1]`.
- `Matrix.IsBinarySaturated`, `Matrix.exists_isBinarySaturated_ge`: binary matrix saturation and greedy extension for finite preordered index types.
- `Matrix.binaryMatrixSatSet`, `Matrix.binaryMatrixSat`, `Matrix.squareBinaryMatrixSat`, `Matrix.balancedBinaryMatrixSat`: binary matrix saturation number `sat₀₁(m, n, P)`, square function `sat₀₁(n, P)`, and balanced bipartite function `sat_bip(n, P)`, with attainment, trivial `m * n` upper bound, zero-pattern criterion, reindexing invariance, and transpose symmetry.
- `SimpleGraph.orderedBipartiteGraph`, `SimpleGraph.orderedBipartiteGraphOrderIso`, `SimpleGraph.OrderedBipartiteCopy`, `SimpleGraph.IsOrderedBipartiteContained`, `SimpleGraph.OrderedBipartiteFree`, `SimpleGraph.IsOrderedBipartiteSaturated`, `SimpleGraph.hasBinarySubmatrix_iff_isOrderedBipartiteContained`, `SimpleGraph.isBinarySaturated_iff_isOrderedBipartiteSaturated`, `SimpleGraph.orderedBipartiteSatSet`, `SimpleGraph.orderedBipartiteSat`, `SimpleGraph.squareOrderedBipartiteSat`, `SimpleGraph.balancedOrderedBipartiteSat`, `SimpleGraph.orderedBipartiteSat_eq_binaryMatrixSat`: order isomorphism between `Matrix (Fin m) (Fin n) Bool` and spanning subgraphs of `orderedBipartiteCompleteGraph m n`, lifting binary matrix containment and saturation identically to ordered bipartite graphs.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Binary Matrices and Ordered Bipartite Graph Equivalence. (25 declarations; Marcus & Tardos 2004; Klazar & Marcus 2006; Bienstock & Györi 1991)
- *theorem, close match* — Theorems proved under standard Lean axioms in Binary Matrices and Ordered Bipartite Graph Equivalence. (25 declarations; Marcus & Tardos 2004; Klazar & Marcus 2006; Bienstock & Györi 1991)
- *theorem, close match* — Theorems proved under standard Lean axioms in Binary Matrices and Ordered Bipartite Graph Equivalence. (25 declarations; Marcus & Tardos 2004; Klazar & Marcus 2006; Bienstock & Györi 1991)
- *theorem, close match* — Theorems proved under standard Lean axioms in Binary Matrices and Ordered Bipartite Graph Equivalence. (13 declarations; Marcus & Tardos 2004; Klazar & Marcus 2006; Bienstock & Györi 1991)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Marcus & Tardos 2004](https://doi.org/10.1016/j.jcta.2004.04.002), *Excluded permutation matrices and the Stanley–Wilf conjecture*; [Klazar & Marcus 2006](https://doi.org/10.1016/j.aam.2006.05.002), *Extensions of the linear bound in the Füredi–Hajnal conjecture*; [Bienstock & Györi 1991](https://doi.org/10.1137/0404002), *An Extremal Problem on Sparse 0-1 Matrices*


### Bipartite and Binary Matrix Saturation Dichotomy

`PaperLib.Combinatorics.OrderedGraph.BipartiteSaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/BipartiteSaturation.lean) · 48 public theorems · 7 definitions · 1,044 lines

Interval duplication, the Fulek–Keszegh `O(1)`-vs-`Θ(n)` saturation dichotomy for binary (`0`–`1`) matrices and ordered bipartite simple graphs, and exact saturation benchmarks on $1 \times 1$ and $1 \times 2$ patterns:

1. **Zero-row and zero-column interval duplication (`HasConsecutiveZeroRows`, `HasConsecutiveZeroCols`, `insertFalseRow`, `insertFalseCol`)**: duplicating a row or column inside an all-`false` interval of length `L ≥ max (max k l) 2` preserves `P`-saturation and Hamming weight (`isBinarySaturated_insertFalseRow`, `isBinarySaturated_insertFalseCol`), while a gap pigeonhole injection (`rows_le_of_not_hasConsecutiveZeroRows`, `cols_le_of_not_hasConsecutiveZeroCols`) forces linear weight `min m n ≤ L * wt(A) + L - 1` whenever either fails.
2. **Fulek–Keszegh dichotomy (`Matrix.fulek_keszegh_dichotomy`, `Matrix.fulek_keszegh_balanced_dichotomy`, `SimpleGraph.fulek_keszegh_orderedBipartite_dichotomy`, `SimpleGraph.fulek_keszegh_orderedBipartite_balanced_dichotomy`)**: lexicographic prefix-matrix threshold extraction proves `sat₀₁(m, n, P) ≤ 2 * (k + l) * (m + n)` whenever `m ≥ 2k`, `n ≥ 2l`, and `P` has a `true` entry (`binaryMatrixSat_le_linear`), establishing the complete $O(1)$-or-$\Theta(n)$ dichotomy for both square `sat₀₁(n, P)` and balanced bipartite `sat_bip(n, P)`, together with regime equivalence `isBigO_one_squareBinaryMatrixSat_iff_balanced`.
3. **Exact benchmarks (`singleTrueMatrix`, `horizontalPairMatrix`)**: `sat₀₁(m, n, [1]) = 0` (`O(1)`) and `sat₀₁(m, n, [1, 1]) = m` for `n ≥ 2` (`sat₀₁(n, [1, 1]) = n` and `sat_bip(n, [1, 1]) = ⌊n / 2⌋`, both `Θ(n)`).

**Main declarations**

- `Matrix.HasConsecutiveZeroRows`, `Matrix.HasConsecutiveZeroCols`, `Matrix.insertFalseRow`, `Matrix.insertFalseCol`, `Matrix.submatrix_succAbove_insertFalseRow`, `Matrix.isBinarySaturated_insertFalseRow`, `Matrix.isBinarySaturated_insertFalseCol`, `Matrix.binaryMatrixSat_le_of_hasConsecutiveZeroRows_Cols`, `Matrix.rows_le_of_not_hasConsecutiveZeroRows`, `Matrix.cols_le_of_not_hasConsecutiveZeroCols`
- `Matrix.prefixMatrix`, `Matrix.binaryMatrixSat_le_linear`, `Matrix.fulek_keszegh_dichotomy`, `Matrix.fulek_keszegh_balanced_dichotomy`, `Matrix.isBigO_one_squareBinaryMatrixSat_iff_balanced`, `Matrix.fulek_keszegh_dichotomy_of_exists_true`
- `Matrix.singleTrueMatrix`, `Matrix.horizontalPairMatrix`, `Matrix.binaryMatrixSat_singleTrue`, `Matrix.squareBinaryMatrixSat_singleTrue`, `Matrix.balancedBinaryMatrixSat_singleTrue`, `Matrix.binaryMatrixSat_horizontalPair`, `Matrix.squareBinaryMatrixSat_horizontalPair`, `Matrix.isTheta_squareBinaryMatrixSat_horizontalPair`, `Matrix.balancedBinaryMatrixSat_horizontalPair`, `Matrix.isTheta_balancedBinaryMatrixSat_horizontalPair`
- `SimpleGraph.fulek_keszegh_orderedBipartite_dichotomy`, `SimpleGraph.fulek_keszegh_orderedBipartite_balanced_dichotomy`, `SimpleGraph.fulek_keszegh_orderedBipartite_dichotomy_of_ne_bot`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Bipartite and Binary Matrix Saturation Dichotomy. (25 declarations; Marcus & Tardos 2004; Klazar 2000; Cibulka 2008)
- *theorem, close match* — Theorems proved under standard Lean axioms in Bipartite and Binary Matrix Saturation Dichotomy. (23 declarations; Marcus & Tardos 2004; Klazar 2000; Cibulka 2008)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Marcus & Tardos 2004](https://doi.org/10.1016/j.jcta.2004.04.002), *Excluded permutation matrices and the Stanley–Wilf conjecture*; [Klazar 2000](https://doi.org/10.1007/978-3-662-04166-6_22), *The Füredi-Hajnal Conjecture Implies the Stanley-Wilf Conjecture*; [Cibulka 2008](https://doi.org/10.1016/j.jcta.2008.06.003), *On constants in the Füredi–Hajnal and the Stanley–Wilf conjecture*


### Bottlegraphs and Ordered Critical Chromatic Numbers

`PaperLib.Combinatorics.OrderedGraph.Bottlegraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/Bottlegraph.lean) · 20 public theorems · 5 definitions · 648 lines

This module develops the bottlegraph theory of ordered graphs (Balogh, Li, and Treglown, 2022) on canonical `SimpleGraph` carriers:

- **Interval labellings and blow-ups**: `IsIntervalLabelling` for a complete `k`-partite unordered graph `completeMultipartiteGraph (fun i : Fin k ↦ Fin (sizes i))` with respect to a part permutation `σ : Equiv.Perm (Fin k)`, with order-isomorphism equivalences `isIntervalLabelling_orderIso` and `orderedBlowup_isIntervalLabelling_orderIso` to `orderedCompleteMultipartite (sizes ∘ σ.symm)` and its `t`-blow-ups.
- **Bottlegraphs and simple bottlegraphs**: `IsBottlegraph` and `IsSimpleBottlegraph`, together with graph-level equivalences via `IsIntervalLabelling` and uniform blow-up extraction (`IsBottlegraph.exists_uniform_blowup`).
- **Ordered critical chromatic number**: `orderedCriticalChromaticNumber` (`χ_cr^*(H)`), basic bounds `χ_<(H) - 1 ≤ χ_cr^*(H) ≤ h`, `IsBottlegraph.intervalChromaticNumber_le`, and invariance under `reverseOrderedGraph`.

**Main declarations**

- `SimpleGraph.IsIntervalLabelling`, `SimpleGraph.isIntervalLabelling_def`, `SimpleGraph.isIntervalLabelling_iff`, `SimpleGraph.isIntervalLabelling_orderIso`, `SimpleGraph.orderedBlowup_isIntervalLabelling_orderIso`.
- `SimpleGraph.IsBottlegraph`, `SimpleGraph.isBottlegraph_def`, `SimpleGraph.isBottlegraph_iff`, `SimpleGraph.isBottlegraph_iff_forall_intervalLabelling`, `SimpleGraph.IsBottlegraph.exists_uniform_blowup`.
- `SimpleGraph.IsSimpleBottlegraph`, `SimpleGraph.isSimpleBottlegraph_def`, `SimpleGraph.isSimpleBottlegraph_iff`, `SimpleGraph.IsSimpleBottlegraph.isBottlegraph`, `SimpleGraph.isSimpleBottlegraph_iff_forall_intervalLabelling`.
- `SimpleGraph.orderedCriticalChromaticNumber`, `SimpleGraph.orderedCriticalChromaticNumber_def`, `SimpleGraph.isSimpleBottlegraph_const_one`, `SimpleGraph.IsBottlegraph.intervalChromaticNumber_le`, `SimpleGraph.orderedCriticalChromaticNumber_le_of_isBottlegraph`, `SimpleGraph.orderedCriticalChromaticNumber_le_card`, `SimpleGraph.intervalChromaticNumber_sub_one_le_orderedCriticalChromaticNumber`, `SimpleGraph.isBottlegraph_reverseOrderedGraph_iff`, `SimpleGraph.orderedCriticalChromaticNumber_reverseOrderedGraph`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Bottlegraphs and Ordered Critical Chromatic Numbers. (20 declarations; Pach & Tardos 2006; Conlon, Fox, Lee & Sudakov 2016; Milans, Stolee & West 2015)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Pach & Tardos 2006](https://doi.org/10.1007/bf02773960), *Forbidden paths and cycles in ordered graphs and matrices*; [Conlon, Fox, Lee & Sudakov 2016](https://doi.org/10.1016/j.jctb.2016.06.007), *Ordered Ramsey numbers*; [Milans, Stolee & West 2015](https://doi.org/10.4310/joc.2015.v6.n4.a3), *Ordered Ramsey theory and track representations of graphs*


### Ordered Turán Numbers, Bipartite Subadditivity, and Ordered Ramsey Theory

`PaperLib.Combinatorics.OrderedGraph.ExtremalRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/ExtremalRamsey.lean) · 68 public theorems · 9 definitions · 869 lines

Flags: 3 formalization caveats

Extremal and two-color Ramsey theory for ordered simple graphs on top of `SimpleGraph.OrderedCopy`, `SimpleGraph.IsOrderedContained` (`⊑ₒ`), `SimpleGraph.OrderedFree`, `SimpleGraph.extremalNumber`, `SimpleGraph.IsEdgeRamsey₂`, `SimpleGraph.edgeRamseyNumber₂`, and `SimpleGraph.cliqueRamsey`.

**Main declarations**

- `SimpleGraph.orderedExtremalNumber`, `SimpleGraph.orderedTuranNumber`: ordered extremal and Turán numbers, threshold equivalences, order-isomorphism and order-reversal invariance, unordered comparison (`extremalNumber_le_orderedTuranNumber`), clique collapse (`isOrderedContained_top_iff_isContained`, `orderedTuranNumber_top_eq_extremalNumber`), pattern and isolate-free host monotonicity, and small-host / isolate sharpness witnesses.
- `SimpleGraph.orderedBipartiteCompleteGraph`, `SimpleGraph.orderedBipartiteTuranNumber`: the interval complete bipartite host `K_{N₁, N₂}^<` (with `N₁ * N₂` edges), ordered bipartite Turán number, order-reversal transposition, and interval vertex-partition subadditivity.
- `SimpleGraph.IsOrderedRamsey₂`, `SimpleGraph.IsOrderedRamsey`, `SimpleGraph.orderedRamseyNumber₂`, `SimpleGraph.orderedRamseyNumber`: two-color ordered Ramsey arrows and numbers, complement characterization, functoriality, order-reversal invariance, existence via `SimpleGraph.cliqueRamsey`, comparison `edgeRamseyNumber₂ ≤ orderedRamseyNumber₂ ≤ cliqueRamsey`, majority-color Turán-to-Ramsey bounds, and nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Ordered Turán Numbers, Bipartite Subadditivity, and Ordered Ramsey Theory. (25 declarations; Conlon, Fox, Lee & Sudakov 2016; Pach & Tardos 2006; Milans, Stolee & West 2015)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ordered Turán Numbers, Bipartite Subadditivity, and Ordered Ramsey Theory. (25 declarations; Conlon, Fox, Lee & Sudakov 2016; Pach & Tardos 2006; Milans, Stolee & West 2015)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ordered Turán Numbers, Bipartite Subadditivity, and Ordered Ramsey Theory. (18 declarations; Conlon, Fox, Lee & Sudakov 2016; Pach & Tardos 2006; Milans, Stolee & West 2015)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Conlon, Fox, Lee & Sudakov 2016](https://doi.org/10.1016/j.jctb.2016.06.007), *Ordered Ramsey numbers*; [Pach & Tardos 2006](https://doi.org/10.1007/bf02773960), *Forbidden paths and cycles in ordered graphs and matrices*; [Milans, Stolee & West 2015](https://doi.org/10.4310/joc.2015.v6.n4.a3), *Ordered Ramsey theory and track representations of graphs*


### Interval Colorings, Ordered Multipartite Blow-ups, and Ordered Erdős–Stone–Simonovits

`PaperLib.Combinatorics.OrderedGraph.IntervalColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/IntervalColoring.lean) · 60 public theorems · 11 definitions · 1,321 lines

This module extends the canonical `SimpleGraph.IntervalColorable` and `SimpleGraph.intervalChromaticNumber` from `PaperLib.Combinatorics.OrderedGraph.TuranDensity` with monotone-function interval colorings, ordered complete multipartite graphs, blow-ups, the Bárány–Valtr / Balogh–Li–Treglown order-separation lemma, and the Pach–Tardos ordered Erdős–Stone–Simonovits theorem on canonical `SimpleGraph` carriers:

1. **Monotone interval colorings and interval chromatic number**: `IsMonotoneIntervalColoring` (extending `SimpleGraph.IntervalColorable` and `SimpleGraph.intervalChromaticNumber`), together with monotone pullback along `OrderedCopy`, order-reversal duality, equivalence with ordered independent interval partitions, characterization of values `1` and `≥ 2`, and nonemptiness of every color class in a minimum interval coloring.
2. **Ordered complete multipartite graphs and blow-ups**: `intervalPrefixSum`, `intervalPart`, `intervalBlock`, `intervalSigmaEquiv`, `orderedCompleteMultipartite`, and the uniform blow-up `orderedBlowup` (related to `PaperLib.SimpleGraph.uniformBlowup`), including graph isomorphism with `completeMultipartiteGraph`, exact interval chromatic number, vertex degrees and minimum degree, embedding of interval-colorable graphs, order-isomorphism characterization of ordered complete multipartite partitions, and blow-up composition and compatibility with `orderedCompleteMultipartite`.
3. **Bárány–Valtr / Balogh–Li–Treglown order trick**: `exists_ordered_subsets_of_finset_family`, extracting pairwise strictly ordered subsets `S i ⊆ A i` of size at least `|A i| / k` from any family of `k ≥ 1` finsets in a linear order.
4. **Pach–Tardos ordered Erdős–Stone–Simonovits theorem**: minimum-degree form `exists_orderedCopy_of_minDegree_ge` and edge-count form `exists_orderedCopy_of_card_edgeFinset_ge`, deduced from the unordered Erdős–Stone theorem and the order-separation lemma, together with concrete witnesses.

**Main declarations**

- **Interval colorings**: `SimpleGraph.IsMonotoneIntervalColoring`, `IsMonotoneIntervalColoring.toColoring`, `IsMonotoneIntervalColoring.isIntervalColoring_toColoring`, `IsMonotoneIntervalColoring.isIndepSet_fiber`, `IsMonotoneIntervalColoring.lt_of_lt_color`, `IsMonotoneIntervalColoring.comp_orderedCopy`, `IsMonotoneIntervalColoring.reverse`, `IsMonotoneIntervalColoring.of_le`, `intervalColorable_iff_exists_isMonotoneIntervalColoring`, `intervalColorable_iff_exists_ordered_partition`, `IntervalColorable.mono`, `IntervalColorable.colorable`, `IntervalColorable.of_isOrderedContained`, `intervalColorable_reverseOrderedGraph_iff`, `le_intervalChromaticNumber_iff`, `intervalChromaticNumber_le_card`, `intervalChromaticNumber_mono_of_isOrderedContained`, `intervalChromaticNumber_congr_orderIso`, `intervalChromaticNumber_reverseOrderedGraph`, `one_le_intervalChromaticNumber`, `intervalChromaticNumber_eq_one_iff`, `two_le_intervalChromaticNumber_iff`, `nonempty_fiber_of_isMonotoneIntervalColoring_intervalChromaticNumber`.
- **Ordered complete multipartite graphs & blow-ups**: `SimpleGraph.intervalPrefixSum`, `SimpleGraph.intervalPart`, `SimpleGraph.intervalBlock`, `SimpleGraph.intervalSigmaEquiv`, `SimpleGraph.orderedCompleteMultipartite`, `orderedCompleteMultipartiteIso`, `intervalChromaticNumber_orderedCompleteMultipartite_of_pos`, `intervalChromaticNumber_orderedCompleteMultipartite`, `degree_orderedCompleteMultipartite`, `minDegree_orderedCompleteMultipartite`, `isOrderedContained_orderedCompleteMultipartite_of_isMonotoneIntervalColoring`, `exists_surjective_orderedCopy_orderedCompleteMultipartite`, `orderedCompleteMultipartite_orderIso_of_partition`, `SimpleGraph.orderedBlowup`, `orderedBlowupIsoUniformBlowup`, `orderedBlowup_orderedCompleteMultipartite_orderIso`, `orderedBlowup_mul_orderIso`.
- **Order separation & Pach–Tardos theorem**: `SimpleGraph.exists_ordered_subsets_of_finset_family`, `SimpleGraph.exists_orderedCopy_of_minDegree_ge`, `SimpleGraph.exists_orderedCopy_of_card_edgeFinset_ge`, and concrete witnesses `intervalChromaticNumber_pathGraph_three`, `intervalChromaticNumber_orderedCompleteMultipartite_121`, `exists_ordered_subsets_finset_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Interval Colorings, Ordered Multipartite Blow-ups, and Ordered Erdős–Stone–Simonovits. (25 declarations; Erdős & Stone 1946; Erdös 1963; Pach & Tardos 2006)
- *theorem, close match* — Theorems proved under standard Lean axioms in Interval Colorings, Ordered Multipartite Blow-ups, and Ordered Erdős–Stone–Simonovits. (25 declarations; Erdős & Stone 1946; Erdös 1963; Pach & Tardos 2006)
- *theorem, close match* — Theorems proved under standard Lean axioms in Interval Colorings, Ordered Multipartite Blow-ups, and Ordered Erdős–Stone–Simonovits. (10 declarations; Erdős & Stone 1946; Erdös 1963; Pach & Tardos 2006)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Erdős & Stone 1946](https://doi.org/10.1090/s0002-9904-1946-08715-7), *On the structure of linear graphs*; [Erdös 1963](https://doi.org/10.1007/bf02759702), *On the structure of linear graphs*; [Pach & Tardos 2006](https://doi.org/10.1007/bf02773960), *Forbidden paths and cycles in ordered graphs and matrices*


### Relative Ordered Extremal Numbers, Subadditivity, and Monotone Paths

`PaperLib.Combinatorics.OrderedGraph.MonotonePath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/MonotonePath.lean) · 46 public theorems · 6 definitions · 921 lines

Flags: 1 formalization caveat

Extremal and Ramsey theory for general ordered host graphs and monotone paths on top of `PaperLib.Combinatorics.OrderedGraph.ExtremalRamsey`:

1. **Relative ordered extremal numbers**: `SimpleGraph.orderedRelativeExtremalNumber` unifying `orderedExtremalNumber`, `orderedTuranNumber`, and `orderedBipartiteTuranNumber`, with host and pattern monotonicity, isolate sharpness, and order-reversal invariance.
2. **Bipartite and multi-block subadditivity**: horizontal and vertical subadditivity of `orderedBipartiteTuranNumber` and general `m`-block interval subadditivity of `orderedTuranNumber`.
3. **Longest monotone paths and exact ordered Turán number of `pathGraph k`**: `longestMonotonePathLen`, `(k - 1)`-colorability of ordered `pathGraph k`-free graphs, consecutive-interval `orderedTuranGraph` isomorphic to Mathlib's `turanGraph`, exact formula `turanEdgeCount`, and `orderedTuranNumber n (pathGraph k) = turanEdgeCount (k - 1) n`.
4. **Erdős–Szekeres exact ordered Ramsey number of monotone paths**: `orderedRamseyNumber₂ (pathGraph s) (pathGraph t) = (s - 1) * (t - 1) + 1`, `orderedRamseyNumber (pathGraph n) = (n - 1) ^ 2 + 1`, and the strict separation `3 < 5 < 6`.

**Main declarations**

- **Relative ordered extremal numbers**: `SimpleGraph.orderedRelativeExtremalNumber`, `orderedRelativeExtremalNumber_le_iff`, `lt_orderedRelativeExtremalNumber_iff`, `card_edgeFinset_le_orderedRelativeExtremalNumber`, `orderedRelativeExtremalNumber_le_card_edgeFinset`, `orderedRelativeExtremalNumber_top`, `orderedRelativeExtremalNumber_top_fin`, `orderedRelativeExtremalNumber_orderedBipartiteCompleteGraph`, `orderedRelativeExtremalNumber_mono_left`, `orderedRelativeExtremalNumber_mono_of_isOrderedContained`, `orderedRelativeExtremalNumber_mono_right`, `orderedRelativeExtremalNumber_reverseOrderedGraph`, `orderedRelativeExtremalNumber_isolate_sharpness_witness`.
- **Subadditivity**: `SimpleGraph.orderedBipartiteTuranNumber_add_left_le`, `orderedBipartiteTuranNumber_add_right_le`, `orderedBipartiteTuranNumber_sum_left_le`, `orderedTuranNumber_sum_le`.
- **Monotone-path Turán**: `SimpleGraph.longestMonotonePathLen`, `one_le_longestMonotonePathLen`, `longestMonotonePathLen_lt_of_adj`, `exists_orderedCopy_pathGraph_longestMonotonePathLen`, `longestMonotonePathLen_lt_of_orderedFree`, `colorable_of_orderedFree_pathGraph`, `turanEdgeCount`, `turanEdgeCount_eq_turanNumber`, `turanEdgeCount_le_real`, `turanBlock`, `orderedTuranGraph`, `nonempty_iso_turanGraph_orderedTuranGraph`, `card_edgeFinset_orderedTuranGraph`, `orderedFree_pathGraph_orderedTuranGraph`, `card_edgeFinset_le_turanEdgeCount_of_colorable`, `orderedTuranNumber_pathGraph_eq_turanEdgeCount`, `orderedTuranNumber_pathGraph_le_real`.
- **Monotone-path Ramsey**: `SimpleGraph.isOrderedRamsey₂_top_pathGraph`, `not_isOrderedRamsey₂_top_pathGraph`, `orderedRamseyNumber₂_pathGraph`, `orderedRamseyNumber_pathGraph`, `edgeRamseyNumber₂_pathGraph_three`, `orderedRamseyNumber_pathGraph_three`, `edgeRamseyNumber₂_pathGraph_three_lt_orderedRamseyNumber_lt_cliqueRamsey`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Relative Ordered Extremal Numbers, Subadditivity, and Monotone Paths. (25 declarations; Pach & Tardos 2006; Conlon, Fox, Lee & Sudakov 2016; Milans, Stolee & West 2015)
- *theorem, close match* — Theorems proved under standard Lean axioms in Relative Ordered Extremal Numbers, Subadditivity, and Monotone Paths. (21 declarations; Pach & Tardos 2006; Conlon, Fox, Lee & Sudakov 2016; Milans, Stolee & West 2015)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Pach & Tardos 2006](https://doi.org/10.1007/bf02773960), *Forbidden paths and cycles in ordered graphs and matrices*; [Conlon, Fox, Lee & Sudakov 2016](https://doi.org/10.1016/j.jctb.2016.06.007), *Ordered Ramsey numbers*; [Milans, Stolee & West 2015](https://doi.org/10.4310/joc.2015.v6.n4.a3), *Ordered Ramsey theory and track representations of graphs*


### Nested Matchings, Matrix Routes, Anti-Diagonal Extremal Theory, and Queue Graphs

`PaperLib.Combinatorics.OrderedGraph.NestedMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/NestedMatching.lean) · 41 public theorems · 8 definitions · 893 lines

Theory of nested matchings (`nestedMatchingGraph n`, also denoted `NM_n^<`), matrix routes and monotone grid covers, Dujmović–Wood's exact ordered Turán number of nested matchings, and queue graphs (`IsQueueGraph k`) with chromatic bounds and exact `1`-queue 3-colorability.

**Main declarations**

- **Nested matching graphs**: `SimpleGraph.nestedMatchingGraph`, `nestedMatchingGraph_def`, `nestedMatchingGraph_adj`, `nestedMatchingGraph_adj_iff_add`, `reverseOrderedGraph_nestedMatchingGraph`, `degree_nestedMatchingGraph`, `card_edgeFinset_nestedMatchingGraph`, `nestedMatchingGraph_zero`, `nestedMatchingGraph_one_eq_top`, `nestedMatchingGraph_isOrderedContained_of_le`, `isOrderedContained_nestedMatchingGraph_iff`.
- **Matrix routes**: `SimpleGraph.IsMonotoneGridSet`, `isMonotoneGridSet_def`, `isMonotoneGridSet_iff`, `SimpleGraph.IsMatrixRoute`, `isMatrixRoute_def`, `isMatrixRoute_iff`, `IsMatrixRoute.isMonotoneGridSet`, `exists_isMatrixRoute`, `orderedFree_nestedMatchingGraph_of_monotoneGridSet_cover`, `orderedFree_nestedMatchingGraph_of_route_cover`.
- **Ordered Turán formula**: `SimpleGraph.boundedSpanGraph`, `boundedSpanGraph_def`, `boundedSpanGraph_adj`, `card_edgeFinset_boundedSpanGraph`, `orderedFree_nestedMatchingGraph_boundedSpanGraph`, `orderedTuranNumber_nestedMatchingGraph`, `orderedTuranNumber_nestedMatchingGraph_of_lt`.
- **Queue graphs**: `SimpleGraph.IsQueueGraph`, `isQueueGraph_def`, `isQueueGraph_iff`, `IsQueueGraph.mono`, `IsQueueGraph.of_le`, `IsQueueGraph.induce`, `isQueueGraph_map_orderIso_iff`, `isQueueGraph_zero_iff`, `IsQueueGraph.colorable_four_mul`, `IsQueueGraph.colorable_three`, `SimpleGraph.maxQueueChromaticNumber`, `maxQueueChromaticNumber_def`, `bddAbove_queueChromaticSet`, `chromaticNumber_le_maxQueueChromaticNumber`, `maxQueueChromaticNumber_le_iff`, `le_maxQueueChromaticNumber_iff`, `maxQueueChromaticNumber_zero`, `maxQueueChromaticNumber_one`, `maxQueueChromaticNumber_bounds`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Nested Matchings, Matrix Routes, Anti-Diagonal Extremal Theory, and Queue Graphs. (25 declarations; Heath & Pemmaraju 1997; Wood 2002; Wood 2005)
- *theorem, close match* — Theorems proved under standard Lean axioms in Nested Matchings, Matrix Routes, Anti-Diagonal Extremal Theory, and Queue Graphs. (16 declarations; Heath & Pemmaraju 1997; Wood 2002; Wood 2005)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Heath & Pemmaraju 1997](https://doi.org/10.1137/s0895480193252380), *Stack and Queue Layouts of Posets*; [Wood 2002](https://doi.org/10.1007/3-540-36206-1_31), *Queue Layouts, Tree-Width, and Three-Dimensional Graph Drawing*; [Wood 2005](https://doi.org/10.46298/dmtcs.352), *Queue Layouts of Graph Products and Powers*


### Ordered Graph Saturation and the Bošković–Keszegh Dichotomy

`PaperLib.Combinatorics.OrderedGraph.Saturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/Saturation.lean) · 79 public theorems · 10 definitions · 1,133 lines

Flags: 1 formalization caveat

Ordered saturation and semisaturation theory for vertex-ordered simple graphs (Bošković–Keszegh):

1. **Predicates, extension, and extremal functions**: `OrderedCreatesNewCopy`, `IsOrderedSemisaturated`, `IsOrderedSaturated`, `exists_isOrderedSaturated_ge`, `orderedSatSet`, `orderedSsatSet`, `orderedSat`, `orderedSsat`, domain criteria, attainment, $\binom{n}{2}$ bounds, and pattern order-isomorphism / `reverseOrderedGraph` invariance.
2. **Consecutive isolated-interval duplication**: pushing an ordered `G`-saturated host on `Fin n₀` with `L ≥ max |U| 2` consecutive isolated vertices along `Fin.succAboveEmb` preserves edge count and ordered `G`-saturation; a gap pigeonhole injection yields `n ≤ 2 * L * #H.edgeFinset + L - 1` when `L` consecutive isolated vertices are absent, characterizing `orderedSat · G = O(1)`.
3. **Bošković–Keszegh linear bound and dichotomy**: prefix-graph threshold extraction and right-degree summation yield `orderedSat n G ≤ 3 * |U| * n` (`G ≠ ⊥`, `n ≥ 2 * |U|`), giving `orderedSat · G = O(n)` and the unconditional dichotomy `O(1)` vs `Θ(n)`.
4. **Benchmarks**: `orderedSat n (pathGraph 2) = 0`, `orderedSsat n (pathGraph 2) = 0`, and `orderedSat n orderedArchGraph = n - 1` (`Θ(n)`), with `orderedArchGraph ≃g K₂ ⊕g K₁`.

**Main declarations**

- `SimpleGraph.OrderedCreatesNewCopy`, `SimpleGraph.IsOrderedSemisaturated`, `SimpleGraph.IsOrderedSaturated`, `SimpleGraph.exists_isOrderedSaturated_ge`, `SimpleGraph.orderedSatSet`, `SimpleGraph.orderedSsatSet`, `SimpleGraph.orderedSat`, `SimpleGraph.orderedSsat`, `SimpleGraph.orderedSatSet_nonempty_iff`, `SimpleGraph.orderedSat_eq_zero_of_eq_bot`, `SimpleGraph.orderedSat_reverseOrderedGraph`
- `SimpleGraph.isOrderedSaturated_map_succAboveEmb_of_consecutive_isolated`, `SimpleGraph.le_two_mul_card_edgeFinset_of_not_consecutive_isolated`, `SimpleGraph.isBigO_one_orderedSat_iff_exists_consecutive_isolated`
- `SimpleGraph.orderedSat_le_three_mul_card_mul`, `SimpleGraph.isBigO_id_orderedSat`, `SimpleGraph.boskovic_keszegh_ordered_dichotomy`, `SimpleGraph.boskovic_keszegh_ordered_dichotomy_of_ne_bot`
- `SimpleGraph.orderedSat_pathGraph_two`, `SimpleGraph.orderedSsat_pathGraph_two`, `SimpleGraph.orderedArchGraph`, `SimpleGraph.orderedSat_orderedArchGraph`, `SimpleGraph.isTheta_id_orderedSat_orderedArchGraph`, `SimpleGraph.orderedArchGraphIsoTopSumBot`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Ordered Graph Saturation and the Bošković–Keszegh Dichotomy. (25 declarations; Marcus & Tardos 2004; Klazar & Marcus 2006; Cibulka 2008)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ordered Graph Saturation and the Bošković–Keszegh Dichotomy. (25 declarations; Marcus & Tardos 2004; Klazar & Marcus 2006; Cibulka 2008)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ordered Graph Saturation and the Bošković–Keszegh Dichotomy. (25 declarations; Marcus & Tardos 2004; Klazar & Marcus 2006; Cibulka 2008)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ordered Graph Saturation and the Bošković–Keszegh Dichotomy. (4 declarations; Marcus & Tardos 2004; Klazar & Marcus 2006; Cibulka 2008)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Marcus & Tardos 2004](https://doi.org/10.1016/j.jcta.2004.04.002), *Excluded permutation matrices and the Stanley–Wilf conjecture*; [Klazar & Marcus 2006](https://doi.org/10.1016/j.aam.2006.05.002), *Extensions of the linear bound in the Füredi–Hajnal conjecture*; [Cibulka 2008](https://doi.org/10.1016/j.jcta.2008.06.003), *On constants in the Füredi–Hajnal and the Stanley–Wilf conjecture*


### Graph Tilings, Ordered Tilings, Chains, and the Lo–Markström Absorbing Lemma

`PaperLib.Combinatorics.OrderedGraph.Tiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/Tiling.lean) · 71 public theorems · 16 definitions · 1,478 lines

General theory of unordered and ordered `H`-tilings (`SpansCopy`, `SpansOrderedCopy`, `IsGraphTiling`, `IsOrderedTiling`, `HasPerfectGraphTilingOn`, `HasPerfectGraphTiling`, `HasPropGraphTiling`, `HasPerfectOrderedTilingOn`, `HasPerfectOrderedTiling`, `HasPropOrderedTiling`, `HasOrderedCover`, `IsOrderedAbsorbingSet`), ordered absorbing chains (`orderedChains`, `exists_orderedChains_concat`), the probabilistic Lo–Markström absorbing lemma (`lo_markstrom_ordered_absorbing`), and concrete finite witnesses.

**Main declarations**

- `SimpleGraph.SpansCopy`, `SimpleGraph.SpansOrderedCopy`, `SimpleGraph.IsGraphTiling`, `SimpleGraph.IsOrderedTiling`, `SimpleGraph.HasPerfectGraphTilingOn`, `SimpleGraph.HasPerfectGraphTiling`, `SimpleGraph.HasPropGraphTiling`, `SimpleGraph.HasPerfectOrderedTilingOn`, `SimpleGraph.HasPerfectOrderedTiling`, `SimpleGraph.HasPropOrderedTiling`, `SimpleGraph.HasOrderedCover`, `SimpleGraph.IsOrderedAbsorbingSet`
- `SimpleGraph.orderedChains`, `SimpleGraph.exists_orderedChains_concat`, `SimpleGraph.lo_markstrom_ordered_absorbing`
- `SimpleGraph.hasPerfectOrderedTiling_pathGraph_two_top_fin_four`, `SimpleGraph.isOrderedAbsorbingSet_top_fin_two_fin_four`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Graph Tilings, Ordered Tilings, Chains, and the Lo–Markström Absorbing Lemma. (25 declarations; Komlós 2000; Messuti, Rödl & Schacht 2016; Pach & Tardos 2006)
- *theorem, close match* — Theorems proved under standard Lean axioms in Graph Tilings, Ordered Tilings, Chains, and the Lo–Markström Absorbing Lemma. (25 declarations; Komlós 2000; Messuti, Rödl & Schacht 2016; Pach & Tardos 2006)
- *theorem, close match* — Theorems proved under standard Lean axioms in Graph Tilings, Ordered Tilings, Chains, and the Lo–Markström Absorbing Lemma. (21 declarations; Komlós 2000; Messuti, Rödl & Schacht 2016; Pach & Tardos 2006)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Komlós 2000](https://doi.org/10.1007/s004930070020), *Tiling Turán Theorems*; [Messuti, Rödl & Schacht 2016](https://doi.org/10.1016/j.jctb.2016.03.003), *Packing minor-closed families of graphs into complete graphs*; [Pach & Tardos 2006](https://doi.org/10.1007/bf02773960), *Forbidden paths and cycles in ordered graphs and matrices*


### Unordered and Ordered Turán Densities, Interval Colorings, and the Pach–Tardos Theorem

`PaperLib.Combinatorics.OrderedGraph.TuranDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderedGraph/TuranDensity.lean) · 27 public theorems · 4 definitions · 738 lines

Flags: 1 formalization caveat

Asymptotic extremal density theory for unordered and ordered simple graphs under standard Lean axioms, establishing the Erdős–Stone–Simonovits formula for `SimpleGraph.turanDensity` and the Pach–Tardos formula for `SimpleGraph.orderedTuranDensity` in terms of the interval chromatic number:

1. **Unordered Erdős–Stone–Simonovits Turán density**: for every finite non-edgeless simple graph `F`, `F.turanDensity = 1 - 1 / (F.chromaticNumber.toNat - 1)`, with path specialization `(pathGraph n).turanDensity = 0` (Erdős–Stone 1946; Erdős–Simonovits 1966).
2. **Ordered Turán density (`orderedTuranDensity`)**: greatest-lower-bound definition over `n ≥ 2`, double-counting antitonicity of `orderedTuranNumber n F / n.choose 2`, convergence as `n → ∞`, bounds `0 ≤ F.orderedTuranDensity ≤ 1`, comparison `F.turanDensity ≤ F.orderedTuranDensity`, and monotonicity under `⊑ₒ`.
3. **Interval colorings and interval chromatic number (`intervalChromaticNumber`)**: proper colorings with order-connected color classes (`IsIntervalColoring`, `IntervalColorable`), equivalence on finite linearly ordered vertex sets with monotone `Fin n`-colorings, attainment, comparison with `chromaticNumber`, ordered-containment monotonicity, and exact evaluations on `pathGraph n` and complete graphs `⊤`.
4. **Pach–Tardos ordered Turán density**: for every finite linearly ordered non-edgeless graph `F`, `F.orderedTuranDensity = 1 - 1 / (F.intervalChromaticNumber - 1)` (Pach–Tardos 2006), together with specializations to monotone paths and cliques.

**Main declarations**

- **Unordered Turán density**: `SimpleGraph.turanDensity_eq_one_sub_inv`, `SimpleGraph.turanDensity_pathGraph`.
- **Ordered Turán density**: `SimpleGraph.orderedTuranDensity`, `SimpleGraph.orderedTuranDensity_def`, `SimpleGraph.antitoneOn_orderedTuranNumber_div_choose_two`, `SimpleGraph.isGLB_orderedTuranDensity`, `SimpleGraph.orderedTuranDensity_le_div_choose_two`, `SimpleGraph.tendsto_orderedTuranDensity`, `SimpleGraph.orderedTuranDensity_nonneg`, `SimpleGraph.orderedTuranDensity_le_one`, `SimpleGraph.turanDensity_le_orderedTuranDensity`, `SimpleGraph.orderedTuranDensity_mono`.
- **Interval chromatic number**: `SimpleGraph.IsIntervalColoring`, `SimpleGraph.isIntervalColoring_def`, `SimpleGraph.isIntervalColoring_iff`, `SimpleGraph.IntervalColorable`, `SimpleGraph.intervalColorable_def`, `SimpleGraph.intervalColorable_iff_exists_monotone_coloring`, `SimpleGraph.intervalChromaticNumber`, `SimpleGraph.intervalChromaticNumber_def`, `SimpleGraph.intervalColorable_card`, `SimpleGraph.intervalChromaticNumber_le_iff`, `SimpleGraph.intervalColorable_intervalChromaticNumber`, `SimpleGraph.two_le_intervalChromaticNumber_of_ne_bot`, `SimpleGraph.chromaticNumber_le_intervalChromaticNumber`, `SimpleGraph.intervalChromaticNumber_mono`, `SimpleGraph.intervalChromaticNumber_pathGraph`, `SimpleGraph.intervalChromaticNumber_top`.
- **Pach–Tardos theorem**: `SimpleGraph.orderedTuranDensity_eq_one_sub_inv`, `SimpleGraph.orderedTuranDensity_pathGraph`, `SimpleGraph.orderedTuranDensity_top`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Unordered and Ordered Turán Densities, Interval Colorings, and the Pach–Tardos Theorem. (25 declarations; Erdős & Stone 1946; Erdös 1963; Pach & Tardos 2006)
- *theorem, close match* — Theorems proved under standard Lean axioms in Unordered and Ordered Turán Densities, Interval Colorings, and the Pach–Tardos Theorem. (2 declarations; Erdős & Stone 1946; Erdös 1963; Pach & Tardos 2006)

**Sources**: [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Erdős & Stone 1946](https://doi.org/10.1090/s0002-9904-1946-08715-7), *On the structure of linear graphs*; [Erdös 1963](https://doi.org/10.1007/bf02759702), *On the structure of linear graphs*; [Pach & Tardos 2006](https://doi.org/10.1007/bf02773960), *Forbidden paths and cycles in ordered graphs and matrices*


