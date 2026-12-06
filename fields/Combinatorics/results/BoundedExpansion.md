# Bounded Expansion

Area `PaperLib.Combinatorics.BoundedExpansion` of DeepMind's PaperLib: 11 modules, 219 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundedExpansion` | 0 | Classes of Graphs with Bounded Expansion |
| `Augmentation` | 24 | Converging Directed Paths, $(a, b)$-Augmentations, and Arc-Word Rooted Forests |
| `CenteredColoring` | 30 | Centered and $p$-Centered Vertex Colorings |
| `FraternalAugmentation` | 17 | Polynomial Complexity Bound and Transitive Fraternal Augmentations |
| `FraternalColoring` | 8 | Centered Colorings and Sparse Graph Class Equivalences |
| `FraternalTree` | 15 | Rooted Forest Dichotomy along Transitive Fraternal Augmentations |
| `Grad` | 37 | Connected Ball Families, Ball Quotients, and Greatest Reduced Average Density |
| `GradStability` | 14 | Minor Bounds, Tree-Depth Bounds, and Lexicographic Stability of Grad |
| `KostochkaThomason` | 4 | The Kostochka–Thomason Complete-Minor Density Bound |
| `PolynomialAugmentation` | 19 | Diagonal Polynomial $(r + 1, r)$-Augmentations |
| `Treedepth` | 51 | Rooted Forest Closures and Tree-Depth |

### Classes of Graphs with Bounded Expansion

`PaperLib.Combinatorics.BoundedExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion.lean) · 0 public theorems · 0 definitions · 21 lines

Umbrella module re-exporting the reusable theory of tree-depth, centered and low tree-depth colorings, greatest reduced average density (`grad`), directed `(a, b)`-augmentations, transitive fraternal augmentations, and the sparse graph class equivalences characterizing bounded expansion.


### Converging Directed Paths, $(a, b)$-Augmentations, and Arc-Word Rooted Forests

`PaperLib.Combinatorics.BoundedExpansion.Augmentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion/Augmentation.lean) · 24 public theorems · 6 definitions · 759 lines

This module develops $(a, b)$-converging directed paths, $(a, b)$-augmentations of finite digraphs, separating vertex and arc colorings, bidirectional prefix dichotomy, and monochromatic arc-word rooted forests:

1. **Directed paths, converging pairs, and $(a, b)$-augmentations (`Digraph.IsDirPath`, `Digraph.IsConvergingPair`, `Digraph.IsABReachable`, `Digraph.IsABAugmentation`)**: symmetry and monotonicity of $(a, b)$-reachability and $(a, b)$-augmentations.
2. **Vertex and arc colorings and rooted forests**: vertex colorings separating $(a, b)$-reachable pairs (`Digraph.exists_vertexColoring_of_isABAugmentation`), arc colorings separating converging pairs of lengths at most `(a + 1, b + 1)` (`Digraph.exists_arcColoring_of_isABAugmentation`), and shared-prefix / rooted-forest structure for `Digraph.colorWordDigraph` (`Digraph.IsABAugmentation.exists_arcColoring_prefix_and_isRootedForest`).

**Main declarations**

- `Digraph.IsDirPath`, `Digraph.IsConvergingPair`, `Digraph.IsABReachable`, `Digraph.IsABAugmentation`, `Digraph.colorWordDigraph`, `Digraph.headIndexedArcColoring`
- `Digraph.exists_vertexColoring_of_isABAugmentation`, `Digraph.exists_arcColoring_of_isABAugmentation`, `Digraph.IsABAugmentation.exists_arcColoring_prefix_and_isRootedForest`

**Sources**: [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Nešetřil & Ossona de Mendez 2008](https://doi.org/10.1016/j.ejc.2007.11.019), *Grad and classes with bounded expansion III. Restricted graph homomorphism dualities*; [Dvořák 2013](https://doi.org/10.1016/j.ejc.2012.12.004), *Constant-factor approximation of the domination number in sparse graphs*; [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*


### Centered and $p$-Centered Vertex Colorings

`PaperLib.Combinatorics.BoundedExpansion.CenteredColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion/CenteredColoring.lean) · 30 public theorems · 8 definitions · 871 lines

This module develops centered and $p$-centered vertex colorings, the strict-threshold tree-depth chromatic number $\chi_p(G)$, and low tree-depth / low tree-width graph-class colorings on `SimpleGraph` under standard Lean axioms:

1. **Centered and $p$-centered colorings (`PaperLib.BoundedExpansion.IsCenteredColoring`, `PaperLib.BoundedExpansion.IsPCenteredColoring`, `PaperLib.BoundedExpansion.HasPCenteredColoring`, `PaperLib.BoundedExpansion.treedepthChromatic`)**: equivalence between induced and general connected-subgraph formulations, subgraph color-count lower bounds, and low tree-depth bounds on fewer than `p` color classes.
2. **Low tree-depth and low tree-width class colorings (`PaperLib.BoundedExpansion.HasLowTreewidthColoring`, `PaperLib.BoundedExpansion.HasLowTreedepthColoring`, `PaperLib.BoundedExpansion.HasBoundedTreedepthChromatic`, `PaperLib.BoundedExpansion.HasBoundedPCenteredColoring`)**: equivalence between low tree-depth colorings and bounded $\chi_p$, product-coloring composition across graph classes, and concrete separation on `SimpleGraph.cycleGraph 4`.

**Main declarations**

- `PaperLib.BoundedExpansion.IsCenteredColoring`, `PaperLib.BoundedExpansion.IsPCenteredColoring`, `PaperLib.BoundedExpansion.HasPCenteredColoring`, `PaperLib.BoundedExpansion.treedepthChromatic`, `PaperLib.BoundedExpansion.isPCenteredColoring_iff_forall_subgraph`, `PaperLib.BoundedExpansion.IsPCenteredColoring.treedepth_le_ncard_image_of_iso`, `PaperLib.BoundedExpansion.IsPCenteredColoring.treedepth_induce_le_of_lt`, `PaperLib.BoundedExpansion.treedepthChromatic_le_of_hasPCenteredColoring`
- `PaperLib.BoundedExpansion.HasLowTreewidthColoring`, `PaperLib.BoundedExpansion.HasLowTreedepthColoring`, `PaperLib.BoundedExpansion.HasBoundedTreedepthChromatic`, `PaperLib.BoundedExpansion.HasBoundedPCenteredColoring`, `PaperLib.BoundedExpansion.hasLowTreedepthColoring_iff_hasBoundedTreedepthChromatic`, `PaperLib.BoundedExpansion.exists_hasPCenteredColoring_of_induce_single`, `PaperLib.BoundedExpansion.exists_hasPCenteredColoring_of_induce_class`, `PaperLib.BoundedExpansion.treedepth_cycleGraph_four`, `PaperLib.BoundedExpansion.isPCenteredColoring_cycleGraph_four_two`, `PaperLib.BoundedExpansion.not_isPCenteredColoring_cycleGraph_four_three`

**Sources**: [Nešetřil & Ossona de Mendez 2005](https://doi.org/10.1016/j.ejc.2005.01.010), *Tree-depth, subgraph coloring and homomorphism bounds*; [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Zhu 2008](https://doi.org/10.1016/j.disc.2008.03.024), *Colouring graphs with bounded generalized colouring number*; [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Polynomial Complexity Bound and Transitive Fraternal Augmentations

`PaperLib.Combinatorics.BoundedExpansion.FraternalAugmentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion/FraternalAugmentation.lean) · 17 public theorems · 6 definitions · 1,215 lines

This module establishes the polynomial complexity bound $\nabla_r^c(G) \le P_r(c, \nabla_r(G))$ on `SimpleGraph` and develops `1`-transitive fraternal augmentations and `1`-indexed transitive fraternal augmentation sequences on `Digraph`:

1. **Polynomial complexity bound and lexicographic product stability**: `SimpleGraph.exists_poly_gradWithComplexity_le` proves that for each radius `r : ℕ`, there exists a bivariate polynomial `P : MvPolynomial (Fin 2) ℝ` nonnegative and monotone on `ℝ_{\ge 0}^2` bounding `G.gradWithComplexity r c ≤ P(c, G.grad r)` for every finite graph `G` and every `c : ℕ`; `SimpleGraph.HasBoundedExpansion.classLexComplete` deduces stability of bounded expansion under lexicographic products with `completeGraph (Fin c)`.
2. **Transitive fraternal augmentations (`Digraph.IsOneTransFratAug`, `Digraph.IsTightOneTransFratAug`, `Digraph.IsTransFratAugSeq`)**: stability of `gradWithComplexity` under tight `1`-transitive fraternal augmentations (`Digraph.IsTightOneTransFratAug.gradWithComplexity_le`), polynomial indegree bounds along transitive fraternal augmentation sequences (`Digraph.exists_poly_transFratAugSeq`), and uniform indegree bounds on classes with bounded expansion (`SimpleGraph.HasBoundedExpansion.exists_transFratAugSeq`).

**Main declarations**

- `SimpleGraph.exists_poly_gradWithComplexity_le`, `SimpleGraph.HasBoundedExpansion.classLexComplete`
- `Digraph.IsOneTransFratAug`, `Digraph.IsTightOneTransFratAug`, `Digraph.IsTransFratAugSeq`, `Digraph.IsTightTransFratAugSeq`
- `Digraph.IsTightOneTransFratAug.gradWithComplexity_le`, `Digraph.exists_poly_gradWithComplexity_le_of_isTightOneTransFratAug`, `Digraph.exists_poly_transFratAugSeq`, `SimpleGraph.HasBoundedExpansion.exists_transFratAugSeq`

**Sources**: [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Nešetřil & Ossona de Mendez 2008](https://doi.org/10.1016/j.ejc.2007.11.019), *Grad and classes with bounded expansion III. Restricted graph homomorphism dualities*; [Dvořák 2013](https://doi.org/10.1016/j.ejc.2012.12.004), *Constant-factor approximation of the domination number in sparse graphs*; [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*


### Centered Colorings and Sparse Graph Class Equivalences

`PaperLib.Combinatorics.BoundedExpansion.FraternalColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion/FraternalColoring.lean) · 8 public theorems · 0 definitions · 239 lines

This module derives $p$-centered colorings from `1`-indexed transitive fraternal augmentation sequences (`Digraph.IsTransFratAugSeq`) and proves the fundamental equivalences between bounded expansion, bounded $p$-centered colorings, bounded $\chi_p$, low tree-depth colorings, and low tree-width colorings:

1. **Centered coloring bounds from transitive fraternal augmentations**: `SimpleGraph.hasPCenteredColoring_of_isTransFratAugSeq` and `SimpleGraph.treedepthChromatic_le_of_isTransFratAugSeq` prove `χ_p(G) ≤ 2 * (seq (tfaStepBound p p)).maxInDegree + 1`, yielding `SimpleGraph.hasBoundedPCenteredColoring_of_exists_transFratAugSeq`.
2. **Main sparse graph class equivalences**: `SimpleGraph.hasBoundedExpansion_iff_hasBoundedPCenteredColoring`, `SimpleGraph.hasBoundedPCenteredColoring_of_treewidth_le`, `SimpleGraph.hasLowTreedepthColoring_of_treewidth_le`, `SimpleGraph.hasLowTreewidthColoring_iff_hasLowTreedepthColoring`, and `SimpleGraph.HasLowTreewidthColoring.hasBoundedExpansion`.

**Main declarations**

- `SimpleGraph.hasPCenteredColoring_of_isTransFratAugSeq`, `SimpleGraph.treedepthChromatic_le_of_isTransFratAugSeq`, `SimpleGraph.hasBoundedPCenteredColoring_of_exists_transFratAugSeq`
- `SimpleGraph.hasBoundedExpansion_iff_hasBoundedPCenteredColoring`, `SimpleGraph.hasBoundedPCenteredColoring_of_treewidth_le`, `SimpleGraph.hasLowTreedepthColoring_of_treewidth_le`, `SimpleGraph.hasLowTreewidthColoring_iff_hasLowTreedepthColoring`, `SimpleGraph.HasLowTreewidthColoring.hasBoundedExpansion`

**Sources**: [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Nešetřil & Ossona de Mendez 2005](https://doi.org/10.1016/j.ejc.2005.01.010), *Tree-depth, subgraph coloring and homomorphism bounds*; [Zhu 2008](https://doi.org/10.1016/j.disc.2008.03.024), *Colouring graphs with bounded generalized colouring number*; [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Rooted Forest Dichotomy along Transitive Fraternal Augmentations

`PaperLib.Combinatorics.BoundedExpansion.FraternalTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion/FraternalTree.lean) · 15 public theorems · 2 definitions · 1,320 lines

This module establishes the step-index bound `Digraph.tfaStepBound`, acyclically oriented cliques (`Digraph.HasAcyclicClique`), and the rooted forest / acyclic-clique dichotomy along `1`-indexed transitive fraternal augmentation sequences:

1. **Step bound and acyclic cliques (`Digraph.tfaStepBound`, `Digraph.HasAcyclicClique`)**: monotonicity, induced lifting, and step recurrence `N(p, t + 1) = N(p, t) + 2 + ⌈log₂ p⌉`.
2. **Rooted forest and rooted tree dichotomy (`lem:pt` & `lem:p`)**: at step `N = tfaStepBound p D.toSimpleGraphInclusive.treedepth`, `seq N` either includes an acyclically oriented clique of size `p` or includes the directed closure of a spanning rooted forest `Y` covering `D.toSimpleGraphInclusive` (`Digraph.IsTransFratAugSeq.hasAcyclicClique_or_exists_isRootedForest`, specializing to `Y.IsRootedTree` on nonempty connected graphs via `Digraph.IsRootedForest.isRootedTree_of_connected`), together with the threshold dichotomy at `R(p) = tfaStepBound p p` (`Digraph.IsTransFratAugSeq.hasAcyclicClique_or_treedepth_lt`).

**Main declarations**

- `Digraph.tfaStepBound`, `Digraph.HasAcyclicClique`, `Digraph.IsRootedForest.isRootedTree_of_connected`
- `Digraph.IsTransFratAugSeq.hasAcyclicClique_or_exists_isRootedForest`, `Digraph.IsTransFratAugSeq.hasAcyclicClique_or_exists_isRootedTree`, `Digraph.IsTransFratAugSeq.hasAcyclicClique_or_treedepth_lt`

**Sources**: [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Nešetřil & Ossona de Mendez 2005](https://doi.org/10.1016/j.ejc.2005.01.010), *Tree-depth, subgraph coloring and homomorphism bounds*; [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*


### Connected Ball Families, Ball Quotients, and Greatest Reduced Average Density

`PaperLib.Combinatorics.BoundedExpansion.Grad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion/Grad.lean) · 37 public theorems · 9 definitions · 902 lines

Flags: 3 formalization caveats

This module develops connected ball families, ball quotients, the greatest reduced average density invariants $\nabla_r^c(G)$, $\nabla_r(G)$, and $\nabla(G)$, and rank-`0` orientation and degeneracy characterizations on `SimpleGraph`:

1. **Connected ball families and quotients (`SimpleGraph.IsBallFamily`, `SimpleGraph.IsRCBallFamily`, `SimpleGraph.ballQuotient`)**: radius bounds in `ℕ∞`, vertex multiplicity (complexity) bounds, equivalence between complexity `1` and pairwise disjointness, minor-model structure at complexity `1`, and finite double-counting bounds.
2. **Grad invariants (`SimpleGraph.gradWithComplexity`, `SimpleGraph.grad`, `SimpleGraph.maxGrad`, `SimpleGraph.hadwigerNumber`, `SimpleGraph.HasBoundedExpansion`, `SimpleGraph.classLexComplete`)**: finiteness and exact attainment on finite graphs, monotonicity in rank, complexity, and spanning subgraphs, and graph isomorphism invariance.
3. **Rank-`0` grad, Hakimi orientations, and degeneracy**: rank-`0` characterization via maximum induced edge-to-vertex ratio, Hakimi's indegree orientation equivalence `SimpleGraph.exists_isOrientationOf_maxInDegree_le_iff_grad_zero_le` proved via Hall's marriage theorem, `⌊2 * G.grad 0⌋₊`-subgraph-degeneracy, and `(⌊2 * G.grad 0⌋₊ + 1)`-colorability.

**Main declarations**

- `SimpleGraph.IsBallFamily`, `SimpleGraph.IsRCBallFamily`, `SimpleGraph.ballQuotient`, `SimpleGraph.gradWithComplexity`, `SimpleGraph.grad`, `SimpleGraph.maxGrad`, `SimpleGraph.hadwigerNumber`, `SimpleGraph.HasBoundedExpansion`, `SimpleGraph.classLexComplete`
- `SimpleGraph.exists_isRCBallFamily_eq_gradWithComplexity`, `SimpleGraph.exists_isRCBallFamily_eq_grad`, `SimpleGraph.gradWithComplexity_mono_rank`, `SimpleGraph.gradWithComplexity_mono_complexity`, `SimpleGraph.grad_mono_rank`, `SimpleGraph.Iso.gradWithComplexity_eq`, `SimpleGraph.Iso.grad_eq`, `SimpleGraph.Iso.maxGrad_eq`
- `SimpleGraph.grad_zero_eq_sSup_induce_density`, `SimpleGraph.induce_edgeSet_ncard_le_mul_grad_zero`, `SimpleGraph.exists_isOrientationOf_maxInDegree_le_iff_grad_zero_le`, `SimpleGraph.isSubgraphDegenerate_natFloor_two_mul_grad_zero`, `SimpleGraph.colorable_natFloor_two_mul_grad_zero_add_one`

**Sources**: [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Nešetřil & Ossona de Mendez 2008](https://doi.org/10.1016/j.ejc.2007.11.019), *Grad and classes with bounded expansion III. Restricted graph homomorphism dualities*; [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Minor Bounds, Tree-Depth Bounds, and Lexicographic Stability of Grad

`PaperLib.Combinatorics.BoundedExpansion.GradStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion/GradStability.lean) · 14 public theorems · 0 definitions · 754 lines

This module establishes the minor-theoretic, tree-depth-chromatic, and lexicographic-product stability properties of greatest reduced average density (`SimpleGraph.grad`, `SimpleGraph.gradWithComplexity`, `SimpleGraph.maxGrad`):

1. **Unbounded-rank grad, minors, Hadwiger, and Mader bounds**: vertex-count stabilization `G.grad (Nat.card V) = G.maxGrad`, minor-density equivalence, minor monotonicity, Hadwiger lower bound `((G.hadwigerNumber : ℝ) - 1) / 2 ≤ G.maxGrad`, Mader's standard Lean axioms upper bound `G.maxGrad ≤ 2 ^ t` on $K_t$-minor-free graphs, and standard Lean axioms bounded expansion of all proper minor-closed and bounded-treewidth classes.
2. **Low tree-depth ancestor bound and lexicographic product stability**: the combinatorial strict-ancestor injection bounding `G.grad r` in terms of `PaperLib.BoundedExpansion.treedepthChromatic G (2 * r + 3)`, bounded expansion from low tree-depth colorings, and exact lexicographic blow-up stability `G.gradWithComplexity r c = (G.lexProd (completeGraph (Fin c))).grad r`.

**Main declarations**

- `SimpleGraph.Connected.radius_le_natCard`, `SimpleGraph.grad_eq_grad_natCard_of_le`, `SimpleGraph.grad_natCard_eq_maxGrad`, `SimpleGraph.grad_le_maxGrad`, `SimpleGraph.maxGrad_eq_sSup_minor_density`, `SimpleGraph.IsMinor.maxGrad_le`, `SimpleGraph.hadwigerNumber_sub_one_div_two_le_maxGrad`, `SimpleGraph.maxGrad_le_two_pow_of_not_isMinor_completeGraph`, `SimpleGraph.IsMinorClosed.hasBoundedExpansion_of_ne_univ`, `SimpleGraph.hasBoundedExpansion_of_treewidth_le`
- `SimpleGraph.grad_le_of_treedepthChromatic`, `SimpleGraph.HasLowTreedepthColoring.hasBoundedExpansion`, `SimpleGraph.gradWithComplexity_eq_grad_lexProd_completeGraph`

**Sources**: [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Nešetřil & Ossona de Mendez 2005](https://doi.org/10.1016/j.ejc.2005.01.010), *Tree-depth, subgraph coloring and homomorphism bounds*; [Zhu 2008](https://doi.org/10.1016/j.disc.2008.03.024), *Colouring graphs with bounded generalized colouring number*; [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### The Kostochka–Thomason Complete-Minor Density Bound

`PaperLib.Combinatorics.BoundedExpansion.KostochkaThomason` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion/KostochkaThomason.lean) · 4 public theorems · 3 definitions · 1,068 lines

This module proves the standard Lean axioms Kostochka–Thomason complete-minor extremal theorem and the resulting sharp quasi-linear upper bound relating `SimpleGraph.maxGrad` to the Hadwiger number `SimpleGraph.hadwigerNumber`:

1. **Dense and robustly connected minor reductions**: any finite graph exceeding edge-to-vertex ratio `d` admits a minor on `m ∈ [d + 1, 2d]` vertices of minimum degree at least `d`, which in turn contains an induced minor `H` on `n ≤ 2d` vertices of minimum degree at least `d - ⌊d / 6⌋` remaining connected after deleting any vertex set of size at most `⌊d / 6⌋`.
2. **Short-diameter connected hulls and finite-counting branch-set selection**: in any connected induced subgraph of `H` of minimum degree at least one third of its order, shortest paths have length at most `11`, and double-counting over `s`-tuples (`s = Θ(√(log t))`) produces `t` pairwise disjoint connected branch sets with edges between all pairs, forcing a `K_t` minor.
3. **Grad and Hadwiger bounds (`SimpleGraph.maxGrad_le_mul_sqrt_log_of_not_isMinor_completeGraph`, `SimpleGraph.exists_maxGrad_le_mul_sqrt_log_of_not_isMinor_completeGraph`, `SimpleGraph.maxGrad_le_mul_sqrt_log_hadwigerNumber`, `SimpleGraph.exists_hadwigerNumber_maxGrad_bounds`)**: proves `∇(G) = O(t √(log t))` on `K_t`-minor-free finite graphs (`t ≥ 2`) and `(h(G) - 1) / 2 ≤ ∇(G) ≤ C h(G) √(log h(G))` uniformly across all finite graphs `G`.

**Main declarations**

- `SimpleGraph.maxGrad_le_mul_sqrt_log_of_not_isMinor_completeGraph`, `SimpleGraph.exists_maxGrad_le_mul_sqrt_log_of_not_isMinor_completeGraph`
- `SimpleGraph.maxGrad_le_mul_sqrt_log_hadwigerNumber`, `SimpleGraph.exists_hadwigerNumber_maxGrad_bounds`

**Sources**: [Kostochka 1984](https://doi.org/10.1007/bf02579141), *Lower bound of the hadwiger number of graphs by their average degree*; [Thomason 1984](https://doi.org/10.1017/s0305004100061521), *An extremal function for contractions of graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*


### Diagonal Polynomial $(r + 1, r)$-Augmentations

`PaperLib.Combinatorics.BoundedExpansion.PolynomialAugmentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion/PolynomialAugmentation.lean) · 19 public theorems · 5 definitions · 904 lines

This module proves the polynomial maximum-indegree bounds for extending an $(r, r - 1)$-augmentation to an $(r + 1, r)$-augmentation and constructing $(r + 1, r)$-augmentations from scratch via diagonal induction on `a + b ≤ 2 * r + 1`:

1. **Monotone nonnegative polynomials (`SimpleGraph.MvPolyNonnegMono`, `SimpleGraph.MvPoly3NonnegMono`)**: closure under addition, multiplication, powers, and pair composition on the nonnegative orthant.
2. **Diagonal augmentation step (`Digraph.IsDiagAug`, `Digraph.exists_isDiagAug_succ`)**: extends `IsDiagAug D Λ r k` to `IsDiagAug D Λ' r (k + 1)` by grouping minimal-sum witnesses by start colors and combined arc-color word into pairwise disjoint radius-`r` ball families.
3. **Polynomial $(r + 1, r)$-augmentations (`Digraph.exists_poly_extend_abAugmentation`, `Digraph.exists_poly_abAugmentation`)**: trivariate polynomial extension of any $(r, r - 1)$-augmentation and bivariate polynomial existence from scratch.

**Main declarations**

- `SimpleGraph.MvPolyNonnegMono`, `SimpleGraph.MvPolyNonnegMono.compPair`, `SimpleGraph.MvPoly3NonnegMono`
- `Digraph.IsDiagAug`, `Digraph.exists_isDiagAug_succ`, `Digraph.exists_poly_extend_abAugmentation`, `Digraph.exists_poly_abAugmentation`

**Sources**: [Nešetřil & Ossona de Mendez 2007](https://doi.org/10.1016/j.ejc.2006.07.014), *Grad and classes with bounded expansion II. Algorithmic aspects*; [Dvořák 2013](https://doi.org/10.1016/j.ejc.2012.12.004), *Constant-factor approximation of the domination number in sparse graphs*; [Zhu 2008](https://doi.org/10.1016/j.disc.2008.03.024), *Colouring graphs with bounded generalized colouring number*; [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*


### Rooted Forest Closures and Tree-Depth

`PaperLib.Combinatorics.BoundedExpansion.Treedepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoundedExpansion/Treedepth.lean) · 51 public theorems · 5 definitions · 1,060 lines

Flags: 2 formalization caveats

This module develops the structural theory of rooted forest closures and tree-depth (`SimpleGraph.treedepth`) on canonical `Digraph` and `SimpleGraph` carriers:

1. **Rooted height, forest height, and closures (`Digraph.rootedHeight`, `Digraph.forestHeight`, `Digraph.directedClosure`, `Digraph.forestClosure`)**: equivalence between `IsRootedForest` and `IsOutForest`, ancestor-set cardinality in finite rooted forests, strict monotonicity along directed reachability, comparability and directed transitive closures, chordality of `Digraph.forestClosure`, clique-number bounds, and minimum-height common ancestors on connected subgraphs.
2. **Tree-depth (`SimpleGraph.treedepth`)**: minimum rooted-forest closure height, monotonicity under spanning and induced subgraphs, isomorphism invariance, single-vertex deletion bounds, connected-component maximization, the vertex-deletion recursion on connected graphs, complete graph exact values, and the tree-width inequality `G.treewidth ≤ G.treedepth - 1`.

**Main declarations**

- `Digraph.rootedHeight`, `Digraph.forestHeight`, `Digraph.directedClosure`, `Digraph.forestClosure`, `Digraph.IsRootedForest.isOutForest`, `Digraph.IsOutForest.isRootedForest`, `Digraph.isRootedForest_iff_isOutForest`, `Digraph.IsRootedForest.isChordal_forestClosure`, `Digraph.IsRootedForest.cliqueNum_forestClosure_le`, `Digraph.IsRootedForest.exists_min_ancestor_of_connected`
- `SimpleGraph.treedepth`, `SimpleGraph.treedepth_mono`, `SimpleGraph.treedepth_induce_mono`, `SimpleGraph.Iso.treedepth_eq`, `SimpleGraph.treedepth_le_induce_compl_singleton_add_one`, `SimpleGraph.Connected.treedepth_eq_one_add_sInf`, `SimpleGraph.treedepth_eq_sSup_connectedComponent`, `SimpleGraph.treedepth_recurrence`, `SimpleGraph.treedepth_completeGraph_fin`, `SimpleGraph.treewidth_add_one_le_treedepth_of_nonempty`, `SimpleGraph.treewidth_le_treedepth_sub_one`

**Sources**: [Nešetřil & Ossona de Mendez 2005](https://doi.org/10.1016/j.ejc.2005.01.010), *Tree-depth, subgraph coloring and homomorphism bounds*; [Zhu 2008](https://doi.org/10.1016/j.disc.2008.03.024), *Colouring graphs with bounded generalized colouring number*; [Nešetřil & Ossona de Mendez 2012](https://doi.org/10.1007/978-3-642-27875-4), *Sparsity*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


