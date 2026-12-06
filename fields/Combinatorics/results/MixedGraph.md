# Mixed Graph

Area `PaperLib.Combinatorics.MixedGraph` of DeepMind's PaperLib: 10 modules, 737 public theorems, 123 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 135 | Mixed Graphs, Loopless Digraph Duality, and Edge-Arc Decomposition |
| `Blowup` | 63 | Mixed-Graph Blowups, Canonical Extremal Families, and Bipartite Colorability |
| `Defs` | 160 | Mixed Graphs: Carriers, Converse Involution, Underlying Simple Graphs, and Degrees |
| `DegreeBound` | 38 | Maximum-Degree Eigenvalue Bounds, Equality Characterization, and Triangle Witnesses |
| `Girth` | 55 | Mixed Cycles and Mixed Girth of Mixed Graphs |
| `HermitianSpectrum` | 95 | Multiplicative Walk Cohomology, Hermitian Adjacency Matrices, and Monostore Spectra |
| `MixedCage` | 44 | Mixed Regular Graphs, Mixed Cages, and the AHM Girth-Five Bound |
| `MooreBound` | 8 | Girth-Five Mixed Moore Bounds and Sharpness Witnesses |
| `Morphisms` | 111 | Mixed-Graph Morphisms, Subgraph Containment, Isomorphisms, and Orientation Forgetting |
| `PartialOrientation` | 28 | Partial Orientations and Directed Distances of Mixed Graphs |

### Mixed Graphs, Loopless Digraph Duality, and Edge-Arc Decomposition

`PaperLib.Combinatorics.MixedGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedGraph/Basic.lean) · 135 public theorems · 30 definitions · 1,086 lines

This module develops the foundational combinatorics of mixed graphs on arbitrary and finite vertex types. A mixed graph `MixedGraph V` on a vertex type `V` consists of an undirected simple graph `digon : SimpleGraph V` of unoriented edges (digons) together with an asymmetric binary relation `arc : V → V → Prop` of oriented edges (arcs) that is disjoint from `digon.Adj`:

1. **Core structure, reversal, embeddings, underlying graph, and isomorphisms**: irreflexivity and mutual exclusivity of digons and opposing arcs (`MixedGraph.arc_irrefl`, `MixedGraph.ne_of_arc`, `MixedGraph.not_digon_of_arc`, `MixedGraph.disjoint_digon_arc_symm`); the empty mixed graph `⊥`; the arc-reversing involution `MixedGraph.reverse` and self-equivalence `MixedGraph.reverseEquiv`, fixed-point characterization `MixedGraph.reverse_eq_self_iff`; canonical embeddings `MixedGraph.ofSimpleGraph` and `MixedGraph.ofOrientedDigraph` with injectivity and trivial intersection `MixedGraph.ofSimpleGraph_eq_ofOrientedDigraph_iff`; the underlying simple graph `MixedGraph.underlyingGraph` with decidability propagation; induced mixed subgraphs `MixedGraph.induce`; and mixed-graph isomorphisms `MixedGraph.Iso` with functorial projections `MixedGraph.Iso.reverse` and `MixedGraph.Iso.toUnderlyingGraphIso`.
2. **Duality with loopless digraphs**: the associated digraph `MixedGraph.toDigraph` sending digons to symmetric arc pairs and arcs to one-way directed edges, its looplessness `MixedGraph.isLoopless_toDigraph`, recovery of `digon` and `underlyingGraph` via `Digraph.toSimpleGraphStrict` and `Digraph.toSimpleGraphInclusive`, inverse construction `MixedGraph.ofLooplessDigraph`, and the canonical equivalence `MixedGraph.equivLooplessDigraph` between `MixedGraph V` and `{D : Digraph V // D.IsLoopless}`.
3. **Edge-arc decomposition, finite counts, degrees, and degree-sum identities**: the canonical bijection `MixedGraph.edgeSumEquiv` partitioning the edges of `X.underlyingGraph` into unoriented digons and oriented arcs on arbitrary vertex types; finite edge sets and counts `MixedGraph.digonFinset`, `MixedGraph.arcFinset`, `MixedGraph.digonCount`, `MixedGraph.arcCount`, and `MixedGraph.edgeCount` satisfying `MixedGraph.digonCount_add_arcCount_eq_edgeCount` and `MixedGraph.arcCount_toDigraph`; digon, out-arc, and in-arc degrees `MixedGraph.digonDegree`, `MixedGraph.outArcDegree`, and `MixedGraph.inArcDegree` partitioning `MixedGraph.degree` (`MixedGraph.degree_eq_digonDegree_add_outArcDegree_add_inArcDegree`) with handshaking identities `MixedGraph.sum_digonDegree_eq_two_mul_digonCount`, `MixedGraph.sum_outArcDegree_eq_arcCount`, `MixedGraph.sum_inArcDegree_eq_arcCount`, and `MixedGraph.sum_degree_eq_two_mul_edgeCount`; edge degree sums `MixedGraph.edgeDegreeSum` satisfying `MixedGraph.sum_edgeDegreeSum_eq_sum_degree_sq`; and concrete non-isomorphic benchmark witnesses `MixedGraph.directedTriangle` and `MixedGraph.mixedTriangle` on `Fin 3`.

**Main declarations**

- `MixedGraph`, `MixedGraph.reverse`, `MixedGraph.reverse_eq_self_iff`, `MixedGraph.reverseEquiv`, `MixedGraph.ofSimpleGraph`, `MixedGraph.ofOrientedDigraph`, `MixedGraph.ofOrientedDigraph_injective`, `MixedGraph.ofSimpleGraph_eq_ofOrientedDigraph_iff`, `MixedGraph.underlyingGraph`, `MixedGraph.induce`, `MixedGraph.Iso`, `MixedGraph.Iso.reverse`, `MixedGraph.Iso.toUnderlyingGraphIso`
- `MixedGraph.toDigraph`, `MixedGraph.isLoopless_toDigraph`, `MixedGraph.toSimpleGraphStrict_toDigraph`, `MixedGraph.toSimpleGraphInclusive_toDigraph`, `MixedGraph.ofLooplessDigraph`, `MixedGraph.equivLooplessDigraph`
- `MixedGraph.edgeSumEquiv`, `MixedGraph.digonFinset`, `MixedGraph.arcFinset`, `MixedGraph.digonCount`, `MixedGraph.arcCount`, `MixedGraph.edgeCount`, `MixedGraph.digonCount_add_arcCount_eq_edgeCount`, `MixedGraph.arcCount_toDigraph`
- `MixedGraph.degree`, `MixedGraph.digonDegree`, `MixedGraph.outArcDegree`, `MixedGraph.inArcDegree`, `MixedGraph.degree_eq_digonDegree_add_outArcDegree_add_inArcDegree`, `MixedGraph.sum_digonDegree_eq_two_mul_digonCount`, `MixedGraph.sum_outArcDegree_eq_arcCount`, `MixedGraph.sum_inArcDegree_eq_arcCount`, `MixedGraph.sum_degree_eq_two_mul_edgeCount`, `MixedGraph.edgeDegreeSum`, `MixedGraph.sum_edgeDegreeSum_eq_sum_degree_sq`
- `MixedGraph.directedTriangle`, `MixedGraph.mixedTriangle`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for mixed graphs, loopless digraph duality, and undirected-edge / directed-arc decompositions. (135 declarations; Hansen, Kuplinsky & de Werra 1997; Guo & Mohar 2016)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Hansen, Kuplinsky & de Werra 1997](https://doi.org/10.1007/bf01194253), *Mixed graph colorings*; [Guo & Mohar 2016](https://doi.org/10.1002/jgt.22057), *Hermitian Adjacency Matrix of Digraphs and Mixed Graphs*


### Mixed-Graph Blowups, Canonical Extremal Families, and Bipartite Colorability

`PaperLib.Combinatorics.MixedGraph.Blowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedGraph/Blowup.lean) · 63 public theorems · 8 definitions · 604 lines

This module develops balanced vertex blowups, weak-homomorphism lifting, canonical extremal mixed graphs, and the monochromatic-head `2`-coloring characterization of bipartite directed containment for *mixed graphs* (`MixedGraph V`), building on `PaperLib.Combinatorics.MixedGraph.Morphisms`:

1. **Balanced blowups and weak-homomorphism lifting**: balanced `t`-blowups `MixedGraph.blowup` with functoriality (`MixedGraph.isContained_blowup_self`, `MixedGraph.blowup_isContained_blowup_of_le`, `MixedGraph.IsContained.blowup`, `MixedGraph.Iso.blowup`), degree and quadratic edge-count scaling (`MixedGraph.undirDegree_blowup`, `MixedGraph.outDegree_blowup`, `MixedGraph.inDegree_blowup`, `MixedGraph.dirDegree_blowup`, `MixedGraph.undirEdgeCount_blowup`, `MixedGraph.dirEdgeCount_blowup`, `MixedGraph.edgeCount_blowup`), and the bridge between containment in a balanced blowup and weak homomorphisms (`MixedGraph.IsWeakHom.isContained_blowup`, `MixedGraph.exists_isWeakHom_of_isContained_blowup`, `MixedGraph.exists_isContained_blowup_iff_exists_isWeakHom`).
2. **Canonical extremal mixed graphs**: the directed complete bipartite mixed graph `MixedGraph.dirCompleteBipartite` ($K_{\overrightarrow{a, b}}$) with blowup isomorphism `MixedGraph.blowupDirCompleteBipartiteOneOneIso` and the single-arc complete mixed graph `MixedGraph.singleArcClique` ($\overrightarrow{K_r}$), together with their underlying simple graphs, chromatic numbers, and exact undirected/directed edge counts.
3. **Bipartite monochromatic-head `2`-coloring criterion and `Fin 3` witnesses**: equivalence between `∃ t ≥ 1, F ⊑ₘ dirCompleteBipartite t t` and proper `2`-colorings of `F.underlying` in which all head vertices of `F` share a color (`MixedGraph.exists_isContained_dirCompleteBipartite_iff_coloring_eq_one`, `MixedGraph.exists_isContained_dirCompleteBipartite_iff_coloring`), together with concrete positive and negative `Fin 3` witnesses (`MixedGraph.mixedStarFinThree`, `MixedGraph.dirPathTwoFinThree`).

**Main declarations**

- `Combinatorics.MixedGraph.blowup`, `Combinatorics.MixedGraph.IsWeakHom.isContained_blowup`, `Combinatorics.MixedGraph.exists_isWeakHom_of_isContained_blowup`, `Combinatorics.MixedGraph.exists_isContained_blowup_iff_exists_isWeakHom`
- `Combinatorics.MixedGraph.undirEdgeCount_blowup`, `Combinatorics.MixedGraph.dirEdgeCount_blowup`, `Combinatorics.MixedGraph.edgeCount_blowup`
- `Combinatorics.MixedGraph.dirCompleteBipartite`, `Combinatorics.MixedGraph.blowupDirCompleteBipartiteOneOneIso`, `Combinatorics.MixedGraph.singleArcClique`
- `Combinatorics.MixedGraph.exists_isContained_dirCompleteBipartite_iff_coloring_eq_one`, `Combinatorics.MixedGraph.exists_isContained_dirCompleteBipartite_iff_coloring`, `Combinatorics.MixedGraph.coloring_ne_of_forall_isHead_eq`, `Combinatorics.MixedGraph.coloring_eq_zero_of_forall_isHead_eq_one`
- `Combinatorics.MixedGraph.ofSimpleGraph_top_isContained_singleArcClique`, `Combinatorics.MixedGraph.not_singleArcClique_isContained_ofSimpleGraph_top`, `Combinatorics.MixedGraph.ofSimpleGraph_top_isContained_singleArcClique_three`, `Combinatorics.MixedGraph.not_singleArcClique_three_isContained_ofSimpleGraph_top`, `Combinatorics.MixedGraph.mixedStarFinThree`, `Combinatorics.MixedGraph.dirPathTwoFinThree`, `Combinatorics.MixedGraph.not_isContained_dirCompleteBipartite_dirPathTwoFinThree`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for balanced vertex blow-ups, weak-homomorphism lifting, and monochromatic-head 2-colorability of mixed graphs. (61 declarations; Hansen, Kuplinsky & de Werra 1997; Guo & Mohar 2016)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Hansen, Kuplinsky & de Werra 1997](https://doi.org/10.1007/bf01194253), *Mixed graph colorings*; [Guo & Mohar 2016](https://doi.org/10.1002/jgt.22057), *Hermitian Adjacency Matrix of Digraphs and Mixed Graphs*


### Mixed Graphs: Carriers, Converse Involution, Underlying Simple Graphs, and Degrees

`PaperLib.Combinatorics.MixedGraph.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedGraph/Defs.lean) · 160 public theorems · 18 definitions · 1,045 lines

This module develops the foundational carrier, algebraic operations, induced restrictions, and finite degree and edge-count identities for *mixed graphs* (`MixedGraph V`) on arbitrary and finite vertex types `V`. A mixed graph `G : MixedGraph V` simultaneously records a symmetric irreflexive undirected adjacency relation (`G.undir : SimpleGraph V`) and an asymmetric irreflexive directed arc relation (`G.dir : Digraph V`, satisfying `G.dir.IsOriented`) subject to the exclusivity law that no unordered pair of vertices carries both an undirected edge and a directed arc:

1. **Carrier, exclusivity, and canonical embeddings**: the structure `MixedGraph V` with extensionality (`MixedGraph.ext`, `MixedGraph.ext_adj`), irreflexivity and pairwise mutual exclusivity of `G.undir.Adj u v`, `G.dir.Adj u v`, and `G.dir.Adj v u` (`MixedGraph.adj_trichotomy_exclusive`), edge-disjointness of `G.undir` and `G.dir.toSimpleGraphInclusive` (`MixedGraph.disjoint_undir_toSimpleGraphInclusive`), and canonical embeddings `MixedGraph.empty`, `MixedGraph.ofSimpleGraph`, and `MixedGraph.ofDigraph`.
2. **Converse involution, underlying simple graph, coloring, induced subgraphs, and heads/tails**: arc reversal `MixedGraph.reverse`, orientation-forgetting underlying simple graph `MixedGraph.underlying` and symmetric adjacency `MixedGraph.Adj`, chromatic number `MixedGraph.chromaticNumber`, vertex-subset restriction `MixedGraph.induce` commuting with both `MixedGraph.reverse` and `MixedGraph.underlying`, and head/tail vertex predicates `MixedGraph.IsHead` and `MixedGraph.IsTail`.
3. **Boundary regimes and non-vacuity**: uniqueness `Unique (MixedGraph V)` on subsingleton vertex types (`MixedGraph.eq_empty_of_subsingleton`), `Nontrivial (MixedGraph V)` on nontrivial vertex types, and explicit pairwise-distinct witnesses (`MixedGraph.exists_three_pairwise_ne`, `MixedGraph.exists_fin_two_witnesses`).
4. **Finite edge counts, vertex degrees, and mixed handshaking**: decidability-free `[Fintype V]` invariants `MixedGraph.undirEdgeCount`, `MixedGraph.dirEdgeCount`, `MixedGraph.edgeCount`, `MixedGraph.undirDegree`, `MixedGraph.outDegree`, `MixedGraph.inDegree`, and `MixedGraph.dirDegree`; underlying edge and degree decompositions (`MixedGraph.card_edgeFinset_underlying`, `MixedGraph.edgeCount_le_choose_two`, `MixedGraph.degree_underlying`); undirected, directed, and total handshaking identities (`MixedGraph.sum_undirDegree`, `MixedGraph.sum_outDegree`, `MixedGraph.sum_inDegree`, `MixedGraph.sum_dirDegree`, `MixedGraph.sum_undirDegree_add_dirDegree`); and converse invariance/duality laws.

**Main declarations**

- `Combinatorics.MixedGraph`, `Combinatorics.MixedGraph.ext_adj`, `Combinatorics.MixedGraph.adj_trichotomy_exclusive`, `Combinatorics.MixedGraph.disjoint_undir_toSimpleGraphInclusive`, `Combinatorics.MixedGraph.isOrientationOf_dir`
- `Combinatorics.MixedGraph.empty`, `Combinatorics.MixedGraph.ofSimpleGraph`, `Combinatorics.MixedGraph.ofDigraph`
- `Combinatorics.MixedGraph.reverse`, `Combinatorics.MixedGraph.underlying`, `Combinatorics.MixedGraph.Adj`, `Combinatorics.MixedGraph.chromaticNumber`, `Combinatorics.MixedGraph.induce`, `Combinatorics.MixedGraph.IsHead`, `Combinatorics.MixedGraph.IsTail`
- `Combinatorics.MixedGraph.eq_empty_of_subsingleton`, `Combinatorics.MixedGraph.exists_three_pairwise_ne`, `Combinatorics.MixedGraph.exists_fin_two_witnesses`
- `Combinatorics.MixedGraph.undirEdgeCount`, `Combinatorics.MixedGraph.dirEdgeCount`, `Combinatorics.MixedGraph.edgeCount`, `Combinatorics.MixedGraph.undirDegree`, `Combinatorics.MixedGraph.outDegree`, `Combinatorics.MixedGraph.inDegree`, `Combinatorics.MixedGraph.dirDegree`
- `Combinatorics.MixedGraph.card_edgeFinset_underlying`, `Combinatorics.MixedGraph.edgeCount_le_choose_two`, `Combinatorics.MixedGraph.degree_underlying`, `Combinatorics.MixedGraph.sum_undirDegree`, `Combinatorics.MixedGraph.sum_outDegree`, `Combinatorics.MixedGraph.sum_inDegree`, `Combinatorics.MixedGraph.sum_dirDegree`, `Combinatorics.MixedGraph.sum_undirDegree_add_dirDegree`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for mixed-graph carriers, converse involution, underlying simple graphs, and degree identities. (160 declarations; Hansen, Kuplinsky & de Werra 1997; Liu & Li 2014)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Hansen, Kuplinsky & de Werra 1997](https://doi.org/10.1007/bf01194253), *Mixed graph colorings*; [Liu & Li 2014](https://doi.org/10.1016/j.laa.2014.10.028), *Hermitian-adjacency matrices and Hermitian energies of mixed graphs*


### Maximum-Degree Eigenvalue Bounds, Equality Characterization, and Triangle Witnesses

`PaperLib.Combinatorics.MixedGraph.DegreeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedGraph/DegreeBound.lean) · 38 public theorems · 1 definitions · 779 lines

This module establishes the general and unimodular maximum-degree bounds on the eigenvalues of the $\alpha$-Hermitian adjacency matrix $H_\alpha(X)$ of a finite nonempty mixed graph, characterizes equality for the largest eigenvalue on connected mixed graphs, and evaluates the characteristic polynomials, sorted eigenvalues, and $\alpha$-spectra on concrete $2$- and $3$-vertex benchmark mixed graphs:

1. **General-$\alpha$ and unit-modulus maximum-degree bounds**: `MixedGraph.abs_hermitianEigenvalues_le_max_one_norm_mul_maxDegree`, `MixedGraph.abs_hermitianEigenvalues₀_le_max_one_norm_mul_maxDegree`, `MixedGraph.abs_hermitianEigenvalues_le_maxDegree`, and `MixedGraph.abs_hermitianEigenvalues₀_le_maxDegree`, together with sharpness of `‖α‖ = 1` on `MixedGraph.singleArcFinTwo`.
2. **Three-vertex monostore and non-monostore witnesses (`Fin 3`)**: explicit characteristic polynomials, diagonal gauge matrices, sorted eigenvalue tuples, and $\alpha$-spectra on `MixedGraph.directedTriangle` (at `exp (2 * π * I / 3)` and `Complex.I`) and `MixedGraph.mixedTriangle` (at `-1` and `Complex.I`).
3. **Connected equality characterization for the largest eigenvalue**: `MixedGraph.hermitianEigenvalues₀_zero_eq_maxDegree_iff` proving that for a connected finite nonempty mixed graph `X` and `‖α‖ = 1`, the largest eigenvalue of `X.hermitianAdjMatrix α` equals `Δ = max_u X.degree u` if and only if `X.underlyingGraph` is `Δ`-regular and `X` is $\alpha$-monostore, contrasted with `MixedGraph.mixedTriangle` at `Complex.I` where the minimum eigenvalue equals `-Δ = -2` without $\alpha$-monostoricity.

**Main declarations**

- `MixedGraph.abs_hermitianEigenvalues_le_max_one_norm_mul_maxDegree`, `MixedGraph.abs_hermitianEigenvalues₀_le_max_one_norm_mul_maxDegree`, `MixedGraph.abs_hermitianEigenvalues_le_maxDegree`, `MixedGraph.abs_hermitianEigenvalues₀_le_maxDegree`, `MixedGraph.abs_mem_alphaSpectrum_le_maxDegree`
- `MixedGraph.singleArcFinTwo`, `MixedGraph.charpoly_hermitianAdjMatrix_singleArcFinTwo`, `MixedGraph.hermitianEigenvalues₀_singleArcFinTwo`, `MixedGraph.norm_mem_alphaSpectrum_singleArcFinTwo`
- `MixedGraph.charpoly_hermitianAdjMatrix_directedTriangle`, `MixedGraph.directedTriangle_isMonostore_exp_two_pi_I_div_three`, `MixedGraph.hermitianEigenvalues₀_directedTriangle_exp_two_pi_I_div_three`, `MixedGraph.directedTriangle_alphaSpectrum_exp_two_pi_I_div_three`, `MixedGraph.hermitianEigenvalues₀_directedTriangle_I`, `MixedGraph.not_isMonostore_directedTriangle_I`, `MixedGraph.directedTriangle_alphaSpectrum_I_ne`
- `MixedGraph.charpoly_hermitianAdjMatrix_mixedTriangle`, `MixedGraph.mixedTriangle_isMonostore_neg_one`, `MixedGraph.hermitianEigenvalues₀_mixedTriangle_neg_one`, `MixedGraph.mixedTriangle_alphaSpectrum_neg_one`, `MixedGraph.hermitianEigenvalues₀_mixedTriangle_I`, `MixedGraph.not_isMonostore_mixedTriangle_I`, `MixedGraph.mixedTriangle_alphaSpectrum_I_ne`
- `MixedGraph.hermitianEigenvalues₀_zero_eq_maxDegree_iff`, `MixedGraph.hermitianEigenvalues₀_mixedTriangle_I_two`, `MixedGraph.mixedTriangle_min_eigenvalue_eq_neg_maxDegree_not_isMonostore`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for maximum-degree eigenvalue bounds and equality characterizations for Hermitian adjacency matrices of mixed graphs. (38 declarations; Guo & Mohar 2016; Liu & Li 2014; Mohar 2015)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Guo & Mohar 2016](https://doi.org/10.1002/jgt.22057), *Hermitian Adjacency Matrix of Digraphs and Mixed Graphs*; [Liu & Li 2014](https://doi.org/10.1016/j.laa.2014.10.028), *Hermitian-adjacency matrices and Hermitian energies of mixed graphs*; [Mohar 2015](https://doi.org/10.1016/j.laa.2015.10.018), *Hermitian adjacency spectrum and switching equivalence of mixed graphs*


### Mixed Cycles and Mixed Girth of Mixed Graphs

`PaperLib.Combinatorics.MixedGraph.Girth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedGraph/Girth.lean) · 55 public theorems · 8 definitions · 792 lines

This module develops mixed cycles, acyclicity, extended mixed girth (`ℕ∞`), and mixed girth (`ℕ`) for a mixed graph `X : MixedGraph V` on an arbitrary vertex type `V : Type*`:

1. **Mixed cycles (`MixedGraph.IsMixedCycle`)**: closed directed walks `c : TauCeti.ArrowWalk X.toDigraph.AdjHom v v` of positive length with nodup tail vertices (`c.IsCycle`) and no repeated underlying edge or arc (`(c.arrows.map fun a ↦ s(a.1, a.2.1)).Nodup`), characterized equivalently as `c.IsCycle ∧ 3 ≤ c.length` (`MixedGraph.isMixedCycle_iff_isCycle_and_three_le_length`), together with transport along mixed-graph isomorphisms, arc reversal, digon cycles, and underlying simple-graph cycles.
2. **Mixed girth and acyclicity (`MixedGraph.mixedEgirth`, `MixedGraph.mixedGirth`)**: infimum definitions over all mixed cycles (`⊤` / `0` when mixed-acyclic), lower-bound and existence characterizations, universal lower bound `3 ≤ X.mixedEgirth`, invariance under `MixedGraph.reverse` and `MixedGraph.Iso`, monotonicity, comparison inequalities `X.underlyingGraph.egirth ≤ X.mixedEgirth ≤ X.digon.egirth`, exact identifications on `MixedGraph.ofSimpleGraph` and `MixedGraph.ofOrientedDigraph`, and concrete finite benchmarks on `Fin 2` and `Fin 3`.

**Main declarations**

- `MixedGraph.IsMixedCycle`, `MixedGraph.isMixedCycle_def`, `MixedGraph.isMixedCycle_iff`, `MixedGraph.IsMixedCycle.three_le_length`, `MixedGraph.isMixedCycle_iff_isCycle_and_three_le_length`, `MixedGraph.Iso.mapMixedWalk`, `MixedGraph.Iso.isMixedCycle_map_iff`
- `MixedGraph.IsMixedAcyclic`, `MixedGraph.mixedEgirth`, `MixedGraph.mixedGirth`, `MixedGraph.le_mixedEgirth_iff`, `MixedGraph.three_le_mixedEgirth`, `MixedGraph.mixedEgirth_eq_top_iff_isMixedAcyclic`, `MixedGraph.mixedGirth_eq_zero_iff_isMixedAcyclic`, `MixedGraph.mixedEgirth_reverse`, `MixedGraph.Iso.mixedEgirth_eq`, `MixedGraph.underlyingGraph_egirth_le_mixedEgirth`, `MixedGraph.mixedEgirth_le_digon_egirth`, `MixedGraph.mixedEgirth_ofSimpleGraph`, `MixedGraph.mixedEgirth_ofOrientedDigraph`
- `MixedGraph.mixedEgirth_directedTriangle`, `MixedGraph.mixedEgirth_mixedTriangle`, `MixedGraph.isMixedAcyclic_singleArcPair`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for mixed cycles, acyclicity, extended mixed girth, and finite mixed girth of mixed graphs. (55 declarations; Araujo-Pardo, Hernández-Cruz & Montellano-Ballesteros 2019; Buset, El Amiri, Erskine et al. 2016)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Araujo-Pardo, Hernández-Cruz & Montellano-Ballesteros 2019](https://doi.org/10.1007/s00373-019-02050-1), *Mixed Cages*; [Buset, El Amiri, Erskine et al. 2016](https://doi.org/10.1016/j.disc.2016.03.005), *A revised Moore bound for mixed graphs*


### Multiplicative Walk Cohomology, Hermitian Adjacency Matrices, and Monostore Spectra

`PaperLib.Combinatorics.MixedGraph.HermitianSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedGraph/HermitianSpectrum.lean) · 95 public theorems · 7 definitions · 1,001 lines

This module develops multiplicative walk cohomology on simple graphs and the complex spectral theory of mixed graphs via $\alpha$-Hermitian adjacency matrices $H_\alpha(X)$ ($\alpha \in \mathbb{C}$):

1. **Multiplicative walk cohomology (`SimpleGraph`)**: `SimpleGraph.walkProd`, reversal laws, cycle reduction, rooted/componentwise potentials, and unit-potential coboundary converse.
2. **Unitary diagonal gauge conjugation (`Matrix`, `SimpleGraph`)**: unitarity of unimodular `Matrix.diagonal s` and invariance of `charpoly`, `spectrum ℂ`, `IsHermitian`, eigenvalues, and closed-walk entry products.
3. **$\alpha$-Hermitian adjacency matrices, moments, and symmetries (`MixedGraph`)**: `MixedGraph.hermitianAdjMatrix`, `MixedGraph.hermitianEigenvalues₀`, algebraic-multiplicity spectrum `MixedGraph.alphaSpectrum`, trace moments, symmetries, `MixedGraph.walkWeight`, and `MixedGraph.IsMonostore`.
4. **Abudayah–Alomari–Sander monostore cospectrality**: closed-walk characterization, unitary diagonal gauge cospectrality, global gauge characterization, and mixed-forest spectra.

**Main declarations**

- `SimpleGraph.walkProd`, `SimpleGraph.forall_walk_walkProd_eq_one_iff_forall_isCycle`, `SimpleGraph.Connected.exists_walkProd_potential`, `SimpleGraph.exists_walkProd_potential_of_forall_isCycle`, `SimpleGraph.walkProd_eq_one_of_unit_potential`, `SimpleGraph.walkProd_conjTranspose_diagonal_mul_mul_diagonal_closed`
- `Matrix.conjTranspose_diagonal_mul_diagonal`, `Matrix.diagonal_mul_conjTranspose_diagonal`, `Matrix.conjTranspose_diagonal_mul_mul_diagonal_apply`, `Matrix.charpoly_conjTranspose_diagonal_mul_mul_diagonal`, `Matrix.spectrum_conjTranspose_diagonal_mul_mul_diagonal`, `Matrix.IsHermitian.conjTranspose_diagonal_mul_mul_diagonal`, `Matrix.IsHermitian.eigenvalues₀_conjTranspose_diagonal_mul_mul_diagonal`, `Matrix.IsHermitian.eigenvalues_conjTranspose_diagonal_mul_mul_diagonal`
- `MixedGraph.hermitianAdjMatrix`, `MixedGraph.isHermitian_hermitianAdjMatrix`, `MixedGraph.hermitianEigenvalues₀`, `MixedGraph.alphaSpectrum`, `MixedGraph.card_alphaSpectrum`, `MixedGraph.roots_charpoly_hermitianAdjMatrix_eq_map_alphaSpectrum`, `MixedGraph.mem_alphaSpectrum_iff_mem_spectrum`, `MixedGraph.sum_hermitianEigenvalues₀`, `MixedGraph.trace_sq_hermitianAdjMatrix`, `MixedGraph.sum_sq_hermitianEigenvalues₀_of_norm_eq_one`, `MixedGraph.trace_cube_hermitianAdjMatrix`, `MixedGraph.sum_cube_hermitianEigenvalues₀`, `MixedGraph.Iso.charpoly_hermitianAdjMatrix_eq`, `MixedGraph.Iso.hermitianEigenvalues₀_eq`, `MixedGraph.Iso.alphaSpectrum_eq`, `MixedGraph.walkWeight`, `MixedGraph.IsMonostore`, `MixedGraph.IsMonostore.exists_unitary_diagonal_conj_adjMatrix`, `MixedGraph.IsMonostore.hermitianEigenvalues₀_eq`, `MixedGraph.IsMonostore.alphaSpectrum_eq`, `MixedGraph.IsMonostore.alphaSpectrum_eq_ofSimpleGraph`, `MixedGraph.isMonostore_iff_exists_unitary_diagonal_conj_adjMatrix`, `MixedGraph.hermitianEigenvalues₀_of_isAcyclic`, `MixedGraph.alphaSpectrum_of_isAcyclic`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for multiplicative walk cohomology, alpha-Hermitian adjacency matrices, switching equivalence, and spectra of mixed graphs. (95 declarations; Guo & Mohar 2016; Liu & Li 2014; Mohar 2015; Mohar 2019)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Guo & Mohar 2016](https://doi.org/10.1002/jgt.22057), *Hermitian Adjacency Matrix of Digraphs and Mixed Graphs*; [Liu & Li 2014](https://doi.org/10.1016/j.laa.2014.10.028), *Hermitian-adjacency matrices and Hermitian energies of mixed graphs*; [Mohar 2015](https://doi.org/10.1016/j.laa.2015.10.018), *Hermitian adjacency spectrum and switching equivalence of mixed graphs*; [Mohar 2019](https://doi.org/10.1016/j.laa.2019.09.024), *A new kind of Hermitian matrices for digraphs*


### Mixed Regular Graphs, Mixed Cages, and the AHM Girth-Five Bound

`PaperLib.Combinatorics.MixedGraph.MixedCage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedGraph/MixedCage.lean) · 44 public theorems · 9 definitions · 754 lines

Flags: 1 formalization caveat

This module develops the extremal combinatorics of mixed regular graphs, $[z, r; g]$-mixed graphs, and $[z, r; g]$-mixed cages on finite vertex types, following Araujo-Pardo, Hernández-Cruz, and Montellano-Ballesteros (*Graphs and Combinatorics* **35** (2019), 989--999):

1. **Mixed regular graphs (`MixedGraph.IsMixedRegular`)**: characterization of finite mixed graphs in which every vertex has incoming arc degree $z$, outgoing arc degree $z$, and unoriented digon degree $r$, total underlying degree $r + 2z$, arc-count and digon-count handshaking identities, reversal and isomorphism invariance, compatibility with `MixedGraph.ofSimpleGraph`, and the universal trivial lower bound `r + 2 * z + 1 ≤ Fintype.card V`.
2. **Prescribed-girth $[z, r; g]$-mixed graphs (`MixedGraph.IsMixedRegularOfGirth`)**: characterization `X.IsMixedRegular z r ∧ X.mixedGirth = g`, equivalence between `X.mixedGirth = g` and `X.mixedEgirth = g` for `g ≠ 0`, reversal and isomorphism invariance, existence of pure-arc directed cycles when `0 < z` on nonempty finite vertex types, and the resulting non-acyclicity and `3 ≤ g` lower bound.
3. **Order existence predicates, $[z, r; g]$-mixed cages, and `MixedGraph.mixedCageOrder`**: `MixedGraph.ExistsMixedRegularGirthOfOrder`, universe-polymorphic finite-type transfer, `MixedGraph.IsMixedCage`, the minimum order `MixedGraph.mixedCageOrder z r g` ($n[z, r; g]$), well-ordered attainment, cage-order characterization, and exact benchmark evaluations on `Fin 3` (`MixedGraph.directedTriangle` vs. `MixedGraph.mixedTriangle`).
4. **Araujo-Pardo--Hernández-Cruz--Montellano-Ballesteros girth-five lower bound**: for every nonempty finite $[z, r]$-mixed regular graph with `0 < z` and `5 ≤ X.mixedEgirth`, decomposing neighborhoods along a five-vertex pure-arc path yields `r ^ 2 + r + 5 ≤ Fintype.card V`, giving `r ^ 2 + r + 5 ≤ mixedCageOrder z r 5` whenever a $[z, r; 5]$-mixed graph exists (in particular the AHM bound `r ^ 2 + r + 5 ≤ mixedCageOrder 1 r 5` at `z = 1`).

**Main declarations**

- `MixedGraph.IsMixedRegular`, `MixedGraph.isMixedRegular_iff`, `MixedGraph.IsMixedRegular.degree_eq`, `MixedGraph.IsMixedRegular.card_ge_add_two_mul_add_one`, `MixedGraph.IsMixedRegular.two_mul_digonCount_eq`, `MixedGraph.IsMixedRegular.arcCount_eq`, `MixedGraph.IsMixedRegular.reverse`, `MixedGraph.Iso.isMixedRegular_iff`, `MixedGraph.isMixedRegular_ofSimpleGraph_iff`
- `MixedGraph.IsMixedRegularOfGirth`, `MixedGraph.isMixedRegularOfGirth_iff`, `MixedGraph.mixedGirth_eq_iff_mixedEgirth_eq`, `MixedGraph.IsMixedRegular.not_isMixedAcyclic_of_pos_arc`, `MixedGraph.IsMixedRegularOfGirth.three_le_girth_of_pos_arc`, `MixedGraph.Iso.isMixedRegularOfGirth_iff`
- `MixedGraph.ExistsMixedRegularGirthOfOrder`, `MixedGraph.ExistsMixedRegularGirthOfOrder.of_fintype`, `MixedGraph.existsMixedRegularGirthOfOrder_iff_fintype`, `MixedGraph.IsMixedCage`, `MixedGraph.mixedCageOrder`, `MixedGraph.mixedCageOrder_le`, `MixedGraph.mixedCageOrder_le_card`, `MixedGraph.existsMixedRegularGirthOfOrder_mixedCageOrder`, `MixedGraph.isMixedCage_iff_card_eq_mixedCageOrder`, `MixedGraph.isMixedCage_directedTriangle`, `MixedGraph.mixedCageOrder_one_zero_three`, `MixedGraph.not_isMixedRegular_mixedTriangle`
- `MixedGraph.IsMixedRegular.card_ge_sq_add_add_five_of_five_le_mixedEgirth`, `MixedGraph.IsMixedRegularOfGirth.card_ge_ahmBound`, `MixedGraph.ahmBound_le_mixedCageOrder`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for mixed regular graphs, [z, r; g]-mixed cages, and the Araujo-Pardo-Hernandez-Cruz-Montellano-Ballesteros girth-five bound. (44 declarations; Araujo-Pardo, Hernández-Cruz & Montellano-Ballesteros 2019; Buset, El Amiri, Erskine et al. 2016)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Araujo-Pardo, Hernández-Cruz & Montellano-Ballesteros 2019](https://doi.org/10.1007/s00373-019-02050-1), *Mixed Cages*; [Buset, El Amiri, Erskine et al. 2016](https://doi.org/10.1016/j.disc.2016.03.005), *A revised Moore bound for mixed graphs*


### Girth-Five Mixed Moore Bounds and Sharpness Witnesses

`PaperLib.Combinatorics.MixedGraph.MooreBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedGraph/MooreBound.lean) · 8 public theorems · 4 definitions · 577 lines

This module establishes refined lower bounds on the vertex order of $[z, r; 5]$-mixed graphs and $[z, r; 5]$-mixed cages when `0 < z`, together with a sharpness witness on $C_5 \boxtimes K_2$ showing that the naive mixed Moore bound $r^2 + r + 4z + 1$ requires the regime hypothesis $4z \le r + 2$:

1. **Universal girth-five lower bound `r ^ 2 + 2 * r + 3`**: by decomposing around a base vertex $v$ into $\{v\}$, its digon neighborhood $S_1$, its distance-$2$ digon neighborhood $S_2$, its out-arc neighborhood $A^+$, its in-arc neighborhood $A^-$, and the sets $F^+ = N_E(w^+) \setminus A^+$ and $F^- = N_E(w^-) \setminus A^-$ for chosen $w^+ \in A^+$ and $w^- \in A^-$, every nonempty finite $(z, r)$-mixed regular graph with `0 < z` and `5 ≤ X.mixedEgirth` has at least `r ^ 2 + 2 * r + 3` vertices.
2. **Conditional mixed Moore bound `r ^ 2 + r + 4 * z + 1` for `4 * z ≤ r + 2`**: whenever `4 * z ≤ r + 2`, the inequality `r ^ 2 + r + 4 * z + 1 ≤ r ^ 2 + 2 * r + 3` yields `r ^ 2 + r + 4 * z + 1 ≤ Fintype.card V` and `r ^ 2 + r + 4 * z + 1 ≤ mixedCageOrder z r 5`.
3. **Boundary witness at `[2, 1; 5]`**: the mixed graph on `Fin 5 × Fin 2` whose digons form disjoint edges within each fiber `{i} × Fin 2` and whose arcs connect `(i, a)` to `(i + 1, b)` is a `[2, 1; 5]`-mixed graph of order `10`, proving `ExistsMixedRegularGirthOfOrder 2 1 5 10` and `mixedCageOrder 2 1 5 ≤ 10 < 1 ^ 2 + 1 + 4 * 2 + 1`.

**Main declarations**

- `MixedGraph.IsMixedRegular.card_ge_sq_add_two_mul_add_three_of_five_le_mixedEgirth`
- `MixedGraph.IsMixedRegularOfGirth.card_ge_sq_add_two_mul_add_three`
- `MixedGraph.sq_add_two_mul_add_three_le_mixedCageOrder`
- `MixedGraph.IsMixedRegular.card_ge_sq_add_add_four_mul_add_one_of_five_le_mixedEgirth`
- `MixedGraph.IsMixedRegularOfGirth.card_ge_sq_add_add_four_mul_add_one`
- `MixedGraph.sq_add_add_four_mul_add_one_le_mixedCageOrder`
- `MixedGraph.exists_mixedRegularOfGirth_two_one_five_ten`
- `MixedGraph.mixedCageOrder_two_one_five_le_ten`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for refined girth-five mixed Moore lower bounds and sharpness witnesses via sequence mixed graphs. (8 declarations; Buset, El Amiri, Erskine et al. 2016; Dalfó, Fiol & López 2016; Araujo-Pardo, Hernández-Cruz & Montellano-Ballesteros 2019)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Buset, El Amiri, Erskine et al. 2016](https://doi.org/10.1016/j.disc.2016.03.005), *A revised Moore bound for mixed graphs*; [Dalfó, Fiol & López 2016](https://doi.org/10.1016/j.dam.2016.10.030), *Sequence mixed graphs*; [Araujo-Pardo, Hernández-Cruz & Montellano-Ballesteros 2019](https://doi.org/10.1007/s00373-019-02050-1), *Mixed Cages*


### Mixed-Graph Morphisms, Subgraph Containment, Isomorphisms, and Orientation Forgetting

`PaperLib.Combinatorics.MixedGraph.Morphisms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedGraph/Morphisms.lean) · 111 public theorems · 30 definitions · 748 lines

This module develops the morphism hierarchy, weak subgraph containment preorder, mixed-graph isomorphisms, finite-carrier instances, and orientation-forgetting characterizations for *mixed graphs* (`MixedGraph V`) on arbitrary and finite vertex types, building on `PaperLib.Combinatorics.MixedGraph.Defs` and `Mathlib.Combinatorics.SimpleGraph.Copy`:

1. **Morphisms, subgraph containment, freeness, isomorphisms, and finite carriers**: weak homomorphisms (`MixedGraph.IsWeakHom`, `MixedGraph.WeakHom`), injective subgraph embeddings (`MixedGraph.Copy`), subgraph containment `F ⊑ₘ G` (`MixedGraph.IsContained`) and `F`-freeness (`MixedGraph.Free`), mixed-graph isomorphisms `F ≃ₘ G` (`MixedGraph.Iso`), and finite-carrier instances `Finite (MixedGraph V)` and `Fintype (MixedGraph V)` via `MixedGraph.toProdEmbedding`.
2. **Functoriality and deletion / orientation-forgetting equivalence**: projection to `SimpleGraph.Copy` on underlying simple graphs (`MixedGraph.IsContained.underlying`), chromatic monotonicity (`MixedGraph.IsContained.chromaticNumber_le`), undirected containment bridges (`MixedGraph.ofSimpleGraph_underlying_isContained`, `MixedGraph.ofSimpleGraph_isContained_iff_underlying`, `MixedGraph.ofSimpleGraph_isContained_iff`), exact decomposition via induced restriction, edge deletion, and orientation forgetting (`MixedGraph.isWeakHom_id_iff_exists_decomposition`, `MixedGraph.isContained_iff_exists_iso_induce_delete_forget`), reversal invariance, and nontriviality witnesses (`MixedGraph.exists_nontrivial_isContained_and_free`).

**Main declarations**

- `Combinatorics.MixedGraph.IsWeakHom`, `Combinatorics.MixedGraph.WeakHom`, `Combinatorics.MixedGraph.Copy`, `Combinatorics.MixedGraph.IsContained`, `Combinatorics.MixedGraph.Free`, `Combinatorics.MixedGraph.Iso`, `Combinatorics.MixedGraph.toProdEmbedding`
- `Combinatorics.MixedGraph.IsContained.underlying`, `Combinatorics.MixedGraph.IsContained.chromaticNumber_le`, `Combinatorics.MixedGraph.ofSimpleGraph_underlying_isContained`, `Combinatorics.MixedGraph.ofSimpleGraph_isContained_iff_underlying`, `Combinatorics.MixedGraph.isWeakHom_id_iff_exists_decomposition`, `Combinatorics.MixedGraph.isContained_iff_exists_iso_induce_delete_forget`, `Combinatorics.MixedGraph.isContained_reverse_iff`, `Combinatorics.MixedGraph.free_reverse_iff`, `Combinatorics.MixedGraph.exists_nontrivial_isContained_and_free`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for mixed-graph morphisms, weak subgraph containment, isomorphisms, and orientation-forgetting characterizations. (111 declarations; Hansen, Kuplinsky & de Werra 1997; Guo & Mohar 2016)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Hansen, Kuplinsky & de Werra 1997](https://doi.org/10.1007/bf01194253), *Mixed graph colorings*; [Guo & Mohar 2016](https://doi.org/10.1002/jgt.22057), *Hermitian Adjacency Matrix of Digraphs and Mixed Graphs*


### Partial Orientations and Directed Distances of Mixed Graphs

`PaperLib.Combinatorics.MixedGraph.PartialOrientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedGraph/PartialOrientation.lean) · 28 public theorems · 8 definitions · 580 lines

This module develops partial orientations of mixed graphs (`MixedGraph.IsPartialOrientationOf`), directed distances `MixedGraph.dist`, and geodesic distance monotonicity along partial-orientation chains on trees:

1. **Partial orientations of mixed graphs (`MixedGraph.IsPartialOrientationOf`)**: a mixed graph `Y` is a partial orientation of `X` when `Y.underlyingGraph = X.underlyingGraph`, every digon of `Y` is a digon of `X` (`Y.digon ≤ X.digon`), and every oriented arc of `X` remains an oriented arc of `Y` (equivalently, `Y` is obtained from `X` by orienting a subset of its unoriented digons). Establishes reflexivity, transitivity, antisymmetry, reversal invariance, spanning subdigraph monotonicity `Y.toDigraph ≤ X.toDigraph`, and exact characterizations on `ofSimpleGraph G`, `ofOrientedDigraph D hD`, and `⊥`.
2. **Directed distance (`MixedGraph.dist`)**: directed distance `X.dist u v = X.toDigraph.dist u v` (taking `0` when `v` is unreachable from `u`), converse symmetry `X.reverse.dist u v = X.dist v u`, mixed-graph isomorphism invariance, and agreement with `SimpleGraph.dist` on `ofSimpleGraph G` and `Digraph.dist` on `ofOrientedDigraph D hD`.
3. **Geodesic agreement and distance monotonicity on trees**: in any partial orientation `X` of `ofSimpleGraph T` on a tree `T`, every reachable pair `(u, v)` satisfies `X.dist u v = T.dist u v` (`MixedGraph.IsTree.dist_eq_tree_dist_of_isPartialOrientationOf_of_reflTransGen`), so along any chain `D₂.IsPartialOrientationOf D₁` and `D₁.IsPartialOrientationOf (ofSimpleGraph T)` on a tree `T`, directed distances decrease monotonically (`D₂.dist u v ≤ D₁.dist u v ≤ T.dist u v`).
4. **Concrete witnesses on `Fin 4` and `Fin 3`**: explicit strict chain `orientedPathFinFour < partialPathFinFour < ofSimpleGraph (pathGraph 4)` on `Fin 4` witnessing both preserved geodesic distances and reachability drops to `0`, together with a triangle (`Fin 3`) counterexample showing why `T.IsTree` cannot be omitted in distance monotonicity.

**Main declarations**

- `MixedGraph.IsPartialOrientationOf`, `MixedGraph.isPartialOrientationOf_def`, `MixedGraph.isPartialOrientationOf_iff`, `MixedGraph.IsPartialOrientationOf.refl`, `MixedGraph.IsPartialOrientationOf.trans`, `MixedGraph.IsPartialOrientationOf.antisymm`, `MixedGraph.isPartialOrientationOf_reverse_iff`, `MixedGraph.IsPartialOrientationOf.toDigraph_le`, `MixedGraph.isPartialOrientationOf_ofSimpleGraph_iff`, `MixedGraph.ofOrientedDigraph_isPartialOrientationOf_ofSimpleGraph`, `MixedGraph.eq_of_isPartialOrientationOf_ofOrientedDigraph`, `MixedGraph.isPartialOrientationOf_bot_iff`
- `MixedGraph.dist`, `MixedGraph.dist_def`, `MixedGraph.dist_self`, `MixedGraph.dist_reverse`, `MixedGraph.Iso.toDigraphIso`, `MixedGraph.Iso.dist_eq`, `MixedGraph.dist_eq_zero_of_not_reflTransGen`, `MixedGraph.dist_ofSimpleGraph`, `MixedGraph.dist_ofOrientedDigraph`
- `MixedGraph.IsTree.dist_eq_tree_dist_of_isPartialOrientationOf_of_reflTransGen`, `MixedGraph.IsTree.dist_le_of_isPartialOrientationOf`
- `MixedGraph.partialPathFinFour`, `MixedGraph.orientedPathFinFour`, `MixedGraph.pathGraph_four_partialOrientation_dist_witness`, `MixedGraph.exists_fin_three_cycle_partialOrientation_dist_gt`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for partial orientations of mixed graphs, directed distances, and geodesic monotonicity along orientation chains. (28 declarations; Hansen, Kuplinsky & de Werra 1997; Buset, El Amiri, Erskine et al. 2016)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Hansen, Kuplinsky & de Werra 1997](https://doi.org/10.1007/bf01194253), *Mixed graph colorings*; [Buset, El Amiri, Erskine et al. 2016](https://doi.org/10.1016/j.disc.2016.03.005), *A revised Moore bound for mixed graphs*


