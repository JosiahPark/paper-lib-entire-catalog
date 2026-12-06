# Infinite Matching

Area `PaperLib.Combinatorics.InfiniteMatching` of DeepMind's PaperLib: 7 modules, 159 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AharoniKonig` | 6 | Aharoni's Infinite König Duality Theorem |
| `CantorBernstein` | 45 | Bipartite Matchings and the Bipartite Cantor–Bernstein Theorem |
| `KonigDuality` | 23 | König's Min-Max Duality for Finite and Infinite Bipartite Graphs |
| `MendelsohnDulmage` | 13 | The Mendelsohn–Dulmage Theorem for Arbitrary Bipartite Graphs |
| `SingleStep` | 11 | Half-Split Gluing, Single-Vertex Step, and the Countable-$S$ Matching Theorem |
| `TransfiniteString` | 55 | Transfinite Strings, Wojciechowski's Margin $\mu$, and Unconditional Soundness |
| `Wojciechowski` | 6 | Wojciechowski's Bipartite Matching Criterion and Uncountable-Degree Sharpness |

### Aharoni's Infinite König Duality Theorem

`PaperLib.Combinatorics.InfiniteMatching.AharoniKonig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatching/AharoniKonig.lean) · 6 public theorems · 0 definitions · 409 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems

This module states Ron Aharoni's infinite König duality theorem (*J. London Math. Soc.* (2) **29** (1984), no. 1, 1–12, Theorem 1) as a canonical `megatheorem` on `SimpleGraph`, derives its `@[megatheorem_corollary]` consequences for singleton-intersection edge covers, extended vertex-cover numbers, and `2`-uniform graph hypergraphs (`SimpleGraph.toHypergraph`), and proves in standard Lean axioms both an infinite complete-bipartite base case and the `K₃` hypothesis-sharpness counterexample:

1. **Canonical Aharoni–König pillar (`\label{thm:im-aharoni-konig}`)**: `SimpleGraph.IsBipartite.exists_isMatching_isVertexCover` asserts that in every bipartite simple graph `G` (of arbitrary cardinality), there exist a matching `M : G.Subgraph` and a vertex cover `C : Set V` of `G` with `C ⊆ M.verts` such that `C` contains precisely one endpoint of every edge of `M`.
2. **Graph and hypergraph König duality corollaries (`\label{thm:im-aharoni-konig}`, `\label{cor:im-aharoni-konig-hypergraph}`)**:
- `SimpleGraph.IsBipartite.exists_isMatching_isVertexCover_singleton_inter`: reformulates the complementary-slackness endpoint selection as `((e : Set V) ∩ C).encard = 1` for every `e ∈ M.edgeSet`.
- `SimpleGraph.IsBipartite.exists_isMatching_vertexCoverNum_eq`: establishes strong cardinal duality `C.encard = M.edgeSet.encard` and `G.vertexCoverNum = M.edgeSet.encard` in `ℕ∞`.
- `SimpleGraph.IsBipartite.exists_toHypergraph_isMatching_isVertexCover` and `SimpleGraph.IsBipartite.toHypergraph_vertexCoverNum_eq_matchingNum`: transport Aharoni's duality to the `2`-uniform hypergraph `G.toHypergraph`.
3. **Companions under standard Lean axioms (`\label{subsec:im-konig-duality}`)**:
- `SimpleGraph.exists_isMatching_isVertexCover_completeBipartiteGraph_of_equiv`: constructs an explicit perfect matching and Aharoni–König vertex cover on `completeBipartiteGraph α β` for any equivalence `φ : α ≃ β` (including infinite types).
- `SimpleGraph.not_exists_isMatching_isVertexCover_selection_completeGraph_fin3`: proves that dropping `G.IsBipartite` fails on `completeGraph (Fin 3)` (`K₃`).

**Megatheorems (literature results taken as axioms)**

- `IsBipartite.exists_isMatching_isVertexCover` — Aharoni's infinite König duality theorem (1984) [Aharoni 1984; Aharoni 1991]

**Main declarations**

- `SimpleGraph.IsBipartite.exists_isMatching_isVertexCover`
- `SimpleGraph.IsBipartite.exists_isMatching_isVertexCover_singleton_inter`
- `SimpleGraph.IsBipartite.exists_isMatching_vertexCoverNum_eq`
- `SimpleGraph.IsBipartite.exists_toHypergraph_isMatching_isVertexCover`
- `SimpleGraph.IsBipartite.toHypergraph_vertexCoverNum_eq_matchingNum`
- `SimpleGraph.exists_isMatching_isVertexCover_completeBipartiteGraph_of_equiv`
- `SimpleGraph.not_exists_isMatching_isVertexCover_selection_completeGraph_fin3`

**Literature-linked results**

- *theorem, exact match* — Aharoni's infinite König duality theorem (1984): every bipartite graph admits a matching and vertex cover sharing at least one endpoint of every matching edge. (1 declaration; Aharoni 1984; Aharoni 1991)
- *theorem, close match* — Four megatheorem_corollary consequences: singleton-intersection cover, extended vertex-cover number equality, and 2-uniform graph hypergraph formulations. (4 declarations; Aharoni 1984; Aharoni, Magidor & Shore 1992)
- *theorem, close match* — Infinite complete-bipartite base case under equivalence and sharpness counterexample on K₃. (2 declarations; Aharoni 1984; Aharoni 1991)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Aharoni 1984](https://doi.org/10.1112/jlms/s2-29.1.1), *König's Duality Theorem for Infinite Bipartite Graphs*; [Aharoni 1991](https://doi.org/10.1016/0012-365x(91)90327-x), *Infinite matching theory*; [Aharoni, Magidor & Shore 1992](https://doi.org/10.1016/0095-8956(92)90057-5), *On the strength of König's duality theorem for infinite bipartite graphs*


### Bipartite Matchings and the Bipartite Cantor–Bernstein Theorem

`PaperLib.Combinatorics.InfiniteMatching.CantorBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatching/CantorBernstein.lean) · 45 public theorems · 8 definitions · 426 lines

Foundational theory of matchings, one-sided and two-sided vertex covering, and perfect matchings in bipartite graphs $G = (S, T, \mathcal{E})$ with distinguished top part $S$ and bottom part $T$ (`BipartiteGraph S T`), together with functional equivalences via injective/bijective neighbor selections and the bipartite Cantor–Bernstein theorem carving a perfect matching $M \subseteq M_1 \cup M_2$ out of a top-covering matching $M_1$ and a bottom-covering matching $M_2$.

**Main declarations**

- `BipartiteGraph.IsMatching`, `BipartiteGraph.CoversSet`, `BipartiteGraph.CoversTop`, `BipartiteGraph.CoversBot`, `BipartiteGraph.IsPerfectMatching`: matchings and vertex covering.
- `BipartiteGraph.exists_isMatching_coversTop_univ_iff`, `BipartiteGraph.exists_isMatching_coversBot_univ_iff`, `BipartiteGraph.exists_isPerfectMatching_iff_exists_bijective`, `BipartiteGraph.exists_isPerfectMatching_iff_exists_bijective_bot`, `BipartiteGraph.exists_isPerfectMatching_iff_nonempty_equiv`: functional characterizations via injective/bijective neighbor selections.
- `BipartiteGraph.exists_isPerfectMatching_of_coversTop_coversBot`, `BipartiteGraph.exists_isPerfectMatching_of_covers`, `BipartiteGraph.exists_bijective_adj_of_injective`: bipartite Cantor–Bernstein theorem and bijective corollary, with infinite shift witness `BipartiteGraph.natShiftBipartiteGraph`.

**Literature-linked results**

- *theorem, close match* — Functional neighbor-selection characterizations and bipartite Cantor–Bernstein theorem combining top-covering and bottom-covering matchings. (45 declarations; Dulmage & Mendelsohn 1958; Aharoni 1984; Aharoni 1991)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*; [Aharoni 1984](https://doi.org/10.1112/jlms/s2-29.1.1), *König's Duality Theorem for Infinite Bipartite Graphs*; [Aharoni 1991](https://doi.org/10.1016/0012-365x(91)90327-x), *Infinite matching theory*


### König's Min-Max Duality for Finite and Infinite Bipartite Graphs

`PaperLib.Combinatorics.InfiniteMatching.KonigDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatching/KonigDuality.lean) · 23 public theorems · 3 definitions · 745 lines

This module develops König's matching–vertex-cover duality on undirected simple graphs `SimpleGraph V` under standard Lean axioms, connecting orthogonal König pairs `(M, C)` to infinite matroid intersection between left and right vertex-star partition matroids on `Sym2 V`:

1. **Weak matching–cover duality and orthogonal König pairs**: for any matching `M : G.Subgraph` and vertex cover `C : Set V` of an arbitrary simple graph `G`, `#M.edgeSet ≤ #C`, `M.edgeSet.encard ≤ C.encard`, and `M.edgeSet.encard ≤ G.vertexCoverNum`. Whenever `C ⊆ M.verts` selects precisely one endpoint of every edge of `M` (`∀ ⦃u v⦄, M.Adj u v → (u ∈ C ↔ v ∉ C)`), incident-edge assignment yields an equivalence `↥C ≃ ↥M.edgeSet` and certifies `G.vertexCoverNum = M.edgeSet.encard`.
2. **Vertex-star partition matroids**: given a proper `Bool`-coloring `c : G.Coloring Bool` and a color `b : Bool`, `SimpleGraph.Coloring.vertexStarMatroid c b` is the finitary partition matroid on `G.edgeSet` in which a set of edges is independent iff at most one edge is incident to each `b`-colored vertex. When every `b`-colored vertex has finite neighborhood in `G`, every cocircuit equals a finite incident edge star, making `c.vertexStarMatroid b` cofinitary; moreover, `Matroid.HasIntersectionProperty` for `(c.vertexStarMatroid false, c.vertexStarMatroid true)` produces an orthogonal König pair `(M, C)`.
3. **Countable, finite, and one-sided locally finite bipartite König theorems**: combining vertex-star partition matroids with Joó's countable finitary matroid intersection theorem yields the Podewski–Steffens countable bipartite König theorem (`G.edgeSet.Countable` or `[Countable V]`) and König's 1931 finite bipartite min–max theorem (`[Finite V]`), while mixed finitary–cofinitary matroid intersection yields infinite bipartite König duality on arbitrary vertex sets whenever one color class is locally finite.
4. **Non-bipartite sharpness counterexamples**: neither the finite triangle `⊤ : SimpleGraph (Fin 3)` (where every matching has size `≤ 1 < 2 = vertexCoverNum`) nor the countably infinite complete graph `⊤ : SimpleGraph ℕ` (which admits a perfect matching of size `ℵ₀` attaining `vertexCoverNum = ⊤`) admits an orthogonal König pair `(M, C)`.

**Main declarations**

- `SimpleGraph.Subgraph.IsMatching.card_edgeSet_le_of_isVertexCover`, `SimpleGraph.Subgraph.IsMatching.encard_edgeSet_le_of_isVertexCover`, `SimpleGraph.Subgraph.IsMatching.encard_edgeSet_le_vertexCoverNum`, `SimpleGraph.Subgraph.IsMatching.nonempty_equiv_of_subset_verts_of_xor`, `SimpleGraph.Subgraph.IsMatching.card_eq_of_subset_verts_of_xor`, `SimpleGraph.Subgraph.IsMatching.encard_eq_of_subset_verts_of_xor`, `SimpleGraph.Subgraph.IsMatching.vertexCoverNum_eq_of_isVertexCover`: weak matching–cover duality and optimality of orthogonal König pairs.
- `SimpleGraph.Coloring.vertexStarMatroid`, `SimpleGraph.Coloring.instFinitaryVertexStarMatroid`, `SimpleGraph.Coloring.cofinitary_vertexStarMatroid_of_locallyFinite`, `SimpleGraph.Coloring.exists_isMatching_isVertexCover_of_hasIntersectionProperty`: vertex-star partition matroids and reduction of orthogonal König pairs to matroid intersection.
- `SimpleGraph.IsBipartite.exists_isMatching_isVertexCover_of_countable_edgeSet`, `SimpleGraph.IsBipartite.exists_isMatching_isVertexCover_of_countable`, `SimpleGraph.IsBipartite.exists_isMatching_isVertexCover_of_finite`, `SimpleGraph.IsBipartite.exists_maximum_isMatching_vertexCoverNum`, `SimpleGraph.Coloring.exists_isMatching_isVertexCover_of_locallyFinite_right`, `SimpleGraph.IsBipartite.exists_isMatching_isVertexCover_of_locallyFinite`: bipartite König duality in the countable, finite, and one-sided / two-sided locally finite regimes.
- `SimpleGraph.not_exists_konig_pair_top_fin_three`, `SimpleGraph.encard_edgeSet_le_one_of_isMatching_top_fin_three`, `SimpleGraph.vertexCoverNum_top_fin_three`, `SimpleGraph.not_exists_konig_pair_top_nat`, `SimpleGraph.exists_isPerfectMatching_top_nat`: non-bipartite sharpness witnesses on `K₃` and `K_ω`.

**Literature-linked results**

- *theorem, close match* — Weak matching–cover cardinality duality, orthogonal König pairs, and equivalence with infinite partition-matroid intersection. (23 declarations; Aharoni 1984; Aharoni, Magidor & Shore 1992; Aharoni 1991)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Aharoni 1984](https://doi.org/10.1112/jlms/s2-29.1.1), *König's Duality Theorem for Infinite Bipartite Graphs*; [Aharoni, Magidor & Shore 1992](https://doi.org/10.1016/0095-8956(92)90057-5), *On the strength of König's duality theorem for infinite bipartite graphs*; [Aharoni 1991](https://doi.org/10.1016/0012-365x(91)90327-x), *Infinite matching theory*


### The Mendelsohn–Dulmage Theorem for Arbitrary Bipartite Graphs

`PaperLib.Combinatorics.InfiniteMatching.MendelsohnDulmage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatching/MendelsohnDulmage.lean) · 13 public theorems · 1 definitions · 315 lines

Formalization of the Mendelsohn–Dulmage subset-matching theorem (Mendelsohn and Dulmage, 1958) for arbitrary (possibly infinite) bipartite graphs $G = (S, T, \mathcal{E})$: whenever a matching $M_1$ covers a prescribed top subset $S' \subseteq S$ and a matching $M_2$ covers a prescribed bottom subset $T' \subseteq T$, there exists a matching $M \subseteq M_1 \cup M_2$ simultaneously covering $S'$ on the top and $T'$ on the bottom.

**Main declarations**

- `BipartiteGraph.coversSet_image_inl_iff`, `BipartiteGraph.coversSet_image_inr_iff`, `BipartiteGraph.coversSet_union_iff`, `BipartiteGraph.coversSet_image_inl_union_image_inr_iff`: subset covering equivalences on $S \oplus T$.
- `BipartiteGraph.exists_isMatching_coversTop_iff`, `BipartiteGraph.exists_isMatching_coversBot_iff`: functional characterizations of subset covering via injective neighbor selections on $S'$ and $T'$.
- `BipartiteGraph.exists_isMatching_coversTop_coversBot`, `BipartiteGraph.exists_isMatching_coversSet_union`, `BipartiteGraph.exists_isMatching_coversTop_coversBot_iff`, `BipartiteGraph.exists_isMatching_coversTop_coversBot_of_injective`, `BipartiteGraph.exists_isMatching_coversTop_coversBot_iff_exists_injective`: the Mendelsohn–Dulmage theorem in `CoversTop`/`CoversBot`, `CoversSet`, equivalence, and functional neighbor-selection forms.
- `BipartiteGraph.exists_isMatching_coversTop_coversBot_natShift_singleton_zero`, `BipartiteGraph.exists_isMatching_coversTop_coversBot_natShift_even`: proper-subset non-vacuity witnesses on `BipartiteGraph.natShiftBipartiteGraph`.

**Literature-linked results**

- *theorem, exact match* — Mendelsohn–Dulmage theorem: existence of a single matching simultaneously covering both prescribed matched subsets S' ⊆ S and T' ⊆ T. (13 declarations; Dulmage & Mendelsohn 1958; Aharoni 1991)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*; [Aharoni 1991](https://doi.org/10.1016/0012-365x(91)90327-x), *Infinite matching theory*


### Half-Split Gluing, Single-Vertex Step, and the Countable-$S$ Matching Theorem

`PaperLib.Combinatorics.InfiniteMatching.SingleStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatching/SingleStep.lean) · 11 public theorems · 11 definitions · 1,210 lines

This file establishes the structural closure properties of Wojciechowski's $\mu$-admissibility criterion (`BipartiteGraph.IsMuAdmissible`), the half-split gluing lemma across partitions of top and bottom parts, the Zorn-lemma single-vertex matching step preserving $\mu$-admissibility of the residual graph, and the unconditional countable-$S$ bipartite matching theorem with zero degree restrictions on either part.

**Main declarations**

- `BipartiteGraph.Iso.isSaturated_comp_iff`, `BipartiteGraph.Iso.isMuAdmissible_iff`: invariance of saturation and $\mu$-admissibility under part-preserving bipartite graph isomorphisms.
- `BipartiteGraph.IsMuAdmissible.induce_of_topNeighborSet_subset`, `BipartiteGraph.IsMuAdmissible.induce_univ`: closed-neighborhood induced-subgraph preservation.
- `BipartiteGraph.IsMuAdmissible.of_compl`, `BipartiteGraph.IsMuAdmissible.of_partition`, `BipartiteGraph.isMuAdmissible_iff_of_compl_closed`: half-split and block-partition gluing for $\mu$-admissibility.
- `BipartiteGraph.IsMuAdmissible.exists_adj_induce_compl_singleton`, `BipartiteGraph.IsMuAdmissible.exists_adj_induce_diff_singleton`: single-vertex matching step preserving $\mu$-admissibility on the residual induced subgraph.
- `BipartiteGraph.exists_injective_adj_iff_isMuAdmissible_of_countable`, `BipartiteGraph.exists_isMatching_coversTop_univ_iff_isMuAdmissible_of_countable`: countable-$S$ bipartite matching theorem.

**Literature-linked results**

- *theorem, close match* — Structural closure of μ-admissibility under half-split gluing, single-vertex Zorn extension, and countable-S matching theorem. (11 declarations; Wojciechowski 2005; Aharoni 1991; Rado 1967)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Wojciechowski 2005](https://doi.org/10.1112/s0024610705006320), *Infinite Matroidal Version of Hall's Matching Theorem*; [Aharoni 1991](https://doi.org/10.1016/0012-365x(91)90327-x), *Infinite matching theory*; [Rado 1967](https://doi.org/10.1112/jlms/s1-42.1.321), *Note on the Transfinite Case of Hall's Theorem on Representatives*


### Transfinite Strings, Wojciechowski's Margin $\mu$, and Unconditional Soundness

`PaperLib.Combinatorics.InfiniteMatching.TransfiniteString` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatching/TransfiniteString.lean) · 55 public theorems · 9 definitions · 734 lines

Foundational Layer 3 formalization of ordinal-indexed transfinite strings in $S \oplus T$, $G$-saturated strings, Wojciechowski's transfinite margin $\mu(f) \in \overline{\mathbb{Z}}$ (`EInt`), invariance under part maps and order isomorphisms across universes, the exact finite cardinal difference formula below $\omega$, $+\infty$ absorption, limit attainment, minimal negative prefixes, and unconditional soundness of $\mu$-admissibility (`IsMuAdmissible`).

**Main declarations**

- `BipartiteGraph.restrictLe`, `BipartiteGraph.topRange`, `BipartiteGraph.botRange`: prefix restrictions and part ranges of ordinal-indexed sequences in $S \oplus T$.
- `BipartiteGraph.IsSaturated`: $G$-saturated ordinal sequences with successor, limit, and induced-subgraph APIs (`IsSaturated.map_induce`, `isSaturated_induce_of_isSaturated`).
- `BipartiteGraph.mu`: Wojciechowski's transfinite margin in `EInt`, with recursion, invariance, finite-ordinal formula, $+\infty$ absorption, limit attainment, and minimal negative prefix APIs.
- `BipartiteGraph.eintCard`, `BipartiteGraph.eintCard_botRange_diff_le_mu`, `BipartiteGraph.IsMuAdmissible`, `BipartiteGraph.IsMuAdmissible.mu_nonneg`, `BipartiteGraph.isMuAdmissible_of_exists_isMatching_coversTop_univ`: unconditional soundness.

**Literature-linked results**

- *theorem, close match* — Order-isomorphism invariance of μ, limit absorption properties, minimal negative prefix extraction, and unconditional necessity of μ-admissibility. (55 declarations; Wojciechowski 2005; Aharoni 1991; Rado 1967)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Wojciechowski 2005](https://doi.org/10.1112/s0024610705006320), *Infinite Matroidal Version of Hall's Matching Theorem*; [Aharoni 1991](https://doi.org/10.1016/0012-365x(91)90327-x), *Infinite matching theory*; [Rado 1967](https://doi.org/10.1112/jlms/s1-42.1.321), *Note on the Transfinite Case of Hall's Theorem on Representatives*


### Wojciechowski's Bipartite Matching Criterion and Uncountable-Degree Sharpness

`PaperLib.Combinatorics.InfiniteMatching.Wojciechowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/InfiniteMatching/Wojciechowski.lean) · 6 public theorems · 10 definitions · 584 lines

Layer 3 formalization of Wojciechowski's transfinite matching criterion for bipartite graphs $G = (S, T, \mathcal{E})$ whose bottom vertices $t \in T$ have countable degree $|N_G(t)| \le \aleph_0$ (with zero cardinality or degree restrictions on the top part $S$), together with functional, explicit-margin, and part-swapped dual formulations and the sharpness counterexample on $K_{S, T}$ for uncountable $S$ and countably infinite $T$.

**Main declarations**

- `BipartiteGraph.exists_isMatching_coversTop_univ_iff_isMuAdmissible`: Wojciechowski's criterion characterizing the existence of a top-covering matching by `G.IsMuAdmissible` when every bottom vertex has countable degree.
- `BipartiteGraph.exists_injective_adj_iff_isMuAdmissible`: functional neighbor-selection form of Wojciechowski's criterion.
- `BipartiteGraph.exists_isMatching_coversTop_univ_iff_forall_mu_nonneg`: direct quantified transfinite-string margin form of Wojciechowski's criterion.
- `BipartiteGraph.exists_isMatching_coversBot_univ_iff_swap_isMuAdmissible`: part-swapped dual criterion for bottom-covering matchings under countable top degree.
- `BipartiteGraph.completeGraph_isMuAdmissible_not_coversTop_of_not_countable`, `BipartiteGraph.completeGraph_set_nat_nat_sharpness`: sharpness of the countable bottom-degree hypothesis on $K_{S, T}$ (and concretely $K_{\mathcal{P}(\mathbb{N}), \mathbb{N}}$).

**Literature-linked results**

- *theorem, exact match* — Sufficiency and necessity of μ-admissibility for top-covering matchings under |N(t)| ≤ ℵ₀, swapped dual criterion, and P(ℕ) vs. ℕ sharpness. (6 declarations; Wojciechowski 2005; Aharoni 1991; Rado 1967)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Wojciechowski 2005](https://doi.org/10.1112/s0024610705006320), *Infinite Matroidal Version of Hall's Matching Theorem*; [Aharoni 1991](https://doi.org/10.1016/0012-365x(91)90327-x), *Infinite matching theory*; [Rado 1967](https://doi.org/10.1112/jlms/s1-42.1.321), *Note on the Transfinite Case of Hall's Theorem on Representatives*


