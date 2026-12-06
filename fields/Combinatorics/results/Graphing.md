# Graphing

Area `PaperLib.Combinatorics.Graphing` of DeepMind's PaperLib: 8 modules, 286 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BalancedOrientation` | 24 | Balanced Orientations on Graphs and Borel Graphings |
| `Basic` | 89 | Graphings, Edge Measures, and Subgraphings |
| `Circulation` | 29 | Circulations and Potentials on Graphings |
| `CycleObstruction` | 11 | Cycle Obstruction to Finite-Dimensional $L^2$ Circulations on Graphings |
| `EdgeColoring` | 49 | Proper Edge Colorings and Bipartite Matching Circulations |
| `FreeProductAction` | 20 | Free Product Actions `(ℤ/2ℤ)^(*d)` and Treeing Realizations |
| `MassTransport` | 37 | Mass Transport Principle, Rooted Ball Measurability, and Benjamini–Schramm Local Convergence |
| `Schreier` | 27 | Schreier Decorations and Free-Group Treeings |

### Balanced Orientations on Graphs and Borel Graphings

`PaperLib.Combinatorics.Graphing.BalancedOrientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Graphing/BalancedOrientation.lean) · 24 public theorems · 2 definitions · 440 lines

Balanced orientations on simple graphs and bounded-degree Borel graphings, edge-measure vs. vertex-measure almost-everywhere equivalence, component-invariant saturation of conull vertex sets, $L^2$-circulation embeddings, regularity degree-splitting, finite-graph bridges, and $K_2$/$K_3$ witnesses, following Lovász (*Flows on measurable spaces*, GAFA 2021) and Kun–Tóth.

**Main declarations**

- `SimpleGraph.Graphing.ae_edgeMeasure_iff_ae_forall_adj`, `SimpleGraph.Graphing.ae_forall_neighbor_of_ae_edgeMeasure`, `SimpleGraph.Graphing.ae_edgeMeasure_of_ae_forall_neighbor`, `SimpleGraph.Graphing.saturate_conull_graph_invariant`: edge-measure to vertex-measure a.e. correspondence and component-invariant conull saturation.
- `SimpleGraph.IsBalancedOrientation`, `SimpleGraph.isBalancedOrientation_iff_locallyFinite`: balanced orientations on simple graphs and locally finite characterization.
- `SimpleGraph.Graphing.IsBalancedOrientation`, `SimpleGraph.Graphing.IsBalancedOrientation.toLp_mem_circulationSubspace`, `SimpleGraph.Graphing.IsBalancedOrientation.toLp_norm_sq`, `SimpleGraph.Graphing.IsBalancedOrientation.card_pos_eq`: balanced orientations on Borel graphings, $L^2$ norm-one circulations, and `d`/`d` edge balance on a.e. `(2 * d)`-regular graphings.
- `SimpleGraph.IsBalancedOrientation.ofFiniteGraph`, `SimpleGraph.ofFiniteGraph_isBalancedOrientation_iff`, `SimpleGraph.not_isBalancedOrientation_completeTwo`, `SimpleGraph.isBalancedOrientation_cycleThreeCirc`, `SimpleGraph.isBalancedOrientation_cycleThreeGraphing`: finite-graph bridges and $K_2$ / $K_3$ witnesses.

**Literature-linked results**

- *theorem, related* — Almost-everywhere vertex-vs-edge equivalence, conull invariant saturation, and circulation embeddings from balanced orientations. (4 declarations; Lovász 2021; Benjamini & Schramm 2001)
- *theorem, related* — Almost-everywhere vertex-vs-edge equivalence, conull invariant saturation, and circulation embeddings from balanced orientations. (18 declarations; Lovász 2021; Benjamini & Schramm 2001)
- *theorem, related* — Almost-everywhere vertex-vs-edge equivalence, conull invariant saturation, and circulation embeddings from balanced orientations. (2 declarations; Lovász 2021; Benjamini & Schramm 2001)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász 2021](https://doi.org/10.1007/s00039-021-00561-9), *Flows on measurable spaces*; [Benjamini & Schramm 2001](https://doi.org/10.1214/ejp.v6-96), *Recurrence of Distributional Limits of Finite Planar Graphs*


### Graphings, Edge Measures, and Subgraphings

`PaperLib.Combinatorics.Graphing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Graphing/Basic.lean) · 89 public theorems · 15 definitions · 970 lines

Flags: 1 formalization caveat

Foundational theory of bounded-degree Borel graphings on measurable and standard Borel spaces, following Lovász (*Large Networks and Graph Limits*, AMS, 2012, Chapter 18):

1. **Graphings (`SimpleGraph.Graphing`)**: a bounded-degree Borel simple graph with a vertex probability measure satisfying `∫⁻ x in A, |N(x) ∩ B| dμ = ∫⁻ x in B, |N(x) ∩ A| dμ` for all measurable vertex sets `A, B`.
2. **Degrees and average degree**: restricted degree `Graphing.degIn`, vertex degree `Graphing.deg`, edge-relation out-degree `degEdge`, Lusin–Novikov measurability and integrability on standard Borel spaces, Bochner-integral measure preservation, and `Graphing.averageDegree`.
3. **Edge measures**: finite swap-invariant unnormalized edge measure `Graphing.unnormEdgeMeasure` via `Measure.ofMeasurable` and `Measure.ext_prod`, normalized `Graphing.edgeMeasure`, integral representations, and the unconditional scaling identity `Graphing.averageDegree_mul_edgeMeasure_toReal`.
4. **Symmetric Borel edge sets and subgraphings**: σ-algebra closure of `Graphing.IsBorelEdgeSet`, spanning subgraphs `Graphing.edgeSubgraph`, and Lovász's subgraphing construction `Graphing.subgraphing` with restricted and conditional edge measures.
5. **Finite graphings and witnesses**: uniform finite graphings `Graphing.ofFiniteGraph`, positive witnesses `completeTwoGraphing` (`K₂`) and `pathThreeGraphing` (`P₃`), and a negative witness showing non-uniform probability measure `(1 / 3) • δ₀ + (2 / 3) • δ₁` on `K₂` fails measure preservation.

**Main declarations**

- `SimpleGraph.Graphing`, `SimpleGraph.Graphing.ext`, `SimpleGraph.Graphing.instIsProbabilityMeasure`, `SimpleGraph.Graphing.isLocallyFiniteBorelGraph`, `SimpleGraph.Graphing.finite_neighborSet`.
- `SimpleGraph.degEdge`, `SimpleGraph.Graphing.degIn`, `SimpleGraph.Graphing.deg`, `SimpleGraph.Graphing.measurable_degEdge`, `SimpleGraph.Graphing.integrable_degEdge`, `SimpleGraph.Graphing.measurable_degIn`, `SimpleGraph.Graphing.integrable_degIn`, `SimpleGraph.Graphing.measurable_deg`, `SimpleGraph.Graphing.integrable_deg`, `SimpleGraph.Graphing.measure_preserving_integral`, `SimpleGraph.Graphing.averageDegree`.
- `SimpleGraph.Graphing.unnormEdgeMeasure`, `SimpleGraph.Graphing.unnormEdgeMeasure_map_swap`, `SimpleGraph.Graphing.edgeMeasure`, `SimpleGraph.Graphing.isProbabilityMeasure_edgeMeasure`, `SimpleGraph.Graphing.averageDegree_mul_edgeMeasure_toReal`, `SimpleGraph.Graphing.edgeMeasure_prod_toReal`.
- `SimpleGraph.Graphing.IsBorelEdgeSet`, `SimpleGraph.Graphing.edgeSubgraph`, `SimpleGraph.Graphing.subgraphing`, `SimpleGraph.Graphing.unnormEdgeMeasure_subgraphing`, `SimpleGraph.Graphing.averageDegree_mul_edgeMeasure_subgraphing`, `SimpleGraph.Graphing.edgeMeasure_subgraphing`.
- `SimpleGraph.Graphing.ofFiniteGraph`, `SimpleGraph.completeTwoGraphing`, `SimpleGraph.pathThreeGraphing`, `SimpleGraph.not_measure_preserving_completeTwo_nonUniform`.

**Literature-linked results**

- *theorem, related* — Lusin-Novikov measurability, intrinsic mass-transport measure preservation, and finite-graph graphing realizations. (18 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Newman & Sohler 2013)
- *theorem, related* — Lusin-Novikov measurability, intrinsic mass-transport measure preservation, and finite-graph graphing realizations. (18 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Newman & Sohler 2013)
- *theorem, related* — Lusin-Novikov measurability, intrinsic mass-transport measure preservation, and finite-graph graphing realizations. (18 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Newman & Sohler 2013)
- *theorem, related* — Lusin-Novikov measurability, intrinsic mass-transport measure preservation, and finite-graph graphing realizations. (18 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Newman & Sohler 2013)
- *theorem, related* — Lusin-Novikov measurability, intrinsic mass-transport measure preservation, and finite-graph graphing realizations. (17 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Newman & Sohler 2013)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Benjamini & Schramm 2001](https://doi.org/10.1214/ejp.v6-96), *Recurrence of Distributional Limits of Finite Planar Graphs*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*; [Newman & Sohler 2013](https://doi.org/10.1137/120890946), *Every Property of Hyperfinite Graphs Is Testable*


### Circulations and Potentials on Graphings

`PaperLib.Combinatorics.Graphing.Circulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Graphing/Circulation.lean) · 29 public theorems · 7 definitions · 874 lines

Theory of $d$-regular graphings, essentially acyclic graphings (treeings), $L^1$ and $L^2$ circulations, potential gradients, and Lovász's potential-vs-circulation criterion on standard Borel spaces, following Lovász (*Flows on measurable spaces*, GAFA 2021) and Kun–Tóth.

**Main declarations**

- `SimpleGraph.Graphing.IsRegular`, `SimpleGraph.Graphing.cycleVertexSet`, `SimpleGraph.Graphing.IsTreeing`, `SimpleGraph.Graphing.gradPotential`, `SimpleGraph.Graphing.vertexSum`, `SimpleGraph.Graphing.IsCirculation`, `SimpleGraph.Graphing.circulationSubspace`.
- `SimpleGraph.Graphing.integral_unnormEdgeMeasure_eq_integral_vertexSum`: disintegration of edge integrals along `borelEdgeBijection`.
- `SimpleGraph.Graphing.isCirculation_iff_integral_mul_gradPotential_eq_zero`, `SimpleGraph.Graphing.mem_circulationSubspace_iff_inner_eq_zero`: Lovász's potential-vs-circulation criterion.

**Literature-linked results**

- *theorem, related* — Average degree identities for regular graphings and potential-gradient vs L^2-circulation orthogonality criteria. (18 declarations; Lovász 2021; Aldous & Lyons 2007)
- *theorem, related* — Average degree identities for regular graphings and potential-gradient vs L^2-circulation orthogonality criteria. (3 declarations; Lovász 2021; Aldous & Lyons 2007)
- *theorem, related* — Average degree identities for regular graphings and potential-gradient vs L^2-circulation orthogonality criteria. (8 declarations; Lovász 2021; Aldous & Lyons 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász 2021](https://doi.org/10.1007/s00039-021-00561-9), *Flows on measurable spaces*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*


### Cycle Obstruction to Finite-Dimensional $L^2$ Circulations on Graphings

`PaperLib.Combinatorics.Graphing.CycleObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Graphing/CycleObstruction.lean) · 11 public theorems · 6 definitions · 971 lines

Borel measurability of the cycle vertex set `SimpleGraph.Graphing.cycleVertexSet`, infinite linearly independent families of cycle circulations on non-treeings with atomless vertex measure, and domain-authentic treeing/non-treeing witnesses on finite graphs.

**Main declarations**

- `SimpleGraph.Graphing.measurableSet_cycleVertexSet`: Borel measurability of `cycleVertexSet` on a standard Borel space.
- `SimpleGraph.Graphing.not_finiteDimensional_circulationSubspace_of_not_isTreeing`, `SimpleGraph.Graphing.isTreeing_of_finiteDimensional_circulationSubspace`: a graphing with atomless vertex measure and finite-dimensional $L^2$ circulation space is a treeing.
- `SimpleGraph.Graphing.isTreeing_completeTwoGraphing`, `SimpleGraph.Graphing.circulationSubspace_completeTwoGraphing`, `SimpleGraph.Graphing.finrank_circulationSubspace_completeTwoGraphing`, `SimpleGraph.Graphing.cycleThreeGraphing`, `SimpleGraph.Graphing.isRegular_cycleThreeGraphing`, `SimpleGraph.Graphing.not_isTreeing_cycleThreeGraphing`, `SimpleGraph.Graphing.cycleThreeCirc`, `SimpleGraph.Graphing.isCirculation_cycleThreeCirc`: treeing and non-treeing witnesses.

**Literature-linked results**

- *theorem, related* — Measurability of cycleVertexSet and infinite linear independence of cycle circulations on non-treeings with atomless measures. (11 declarations; Lovász 2021; Aldous & Lyons 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász 2021](https://doi.org/10.1007/s00039-021-00561-9), *Flows on measurable spaces*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*


### Proper Edge Colorings and Bipartite Matching Circulations

`PaperLib.Combinatorics.Graphing.EdgeColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Graphing/EdgeColoring.lean) · 49 public theorems · 9 definitions · 1,086 lines

Flags: 1 formalization caveat

Measurable bipartiteness, Borel perfect matchings, proper measurable $d$-edge-colorings, bipartite matching circulations, $L^2$-span matching uniqueness, and finite-graph witnesses on bounded-degree Borel graphings, following Lovász (*Flows on measurable spaces*, GAFA 2021) and Kun–Tóth.

**Main declarations**

- `SimpleGraph.Graphing.IsBipartite`, `SimpleGraph.Graphing.IsBipartite.ae_mem_union`: measurable vertex bipartitions of Borel graphings and conullity of `B ∪ W` under positive regularity.
- `SimpleGraph.Graphing.IsPerfectMatching`, `SimpleGraph.Graphing.IsPerfectMatching.edgeMeasure_eq`, `SimpleGraph.Graphing.IsPerfectMatching.of_subgraph`: Borel perfect matchings, edge measure `d⁻¹` on `d`-regular graphings, and Mathlib subgraph bridges.
- `SimpleGraph.Graphing.matchingOfColor`, `SimpleGraph.Graphing.IsProperEdgeColoring`, `SimpleGraph.Graphing.isPerfectMatching_matchingOfColor`, `SimpleGraph.Graphing.not_ae_eq_matchingOfColor`: proper measurable `d`-edge-colorings on `SimpleGraph.EdgeLabeling` and their pairwise disjoint color-class perfect matchings.
- `SimpleGraph.Graphing.bipartiteMatchingCirc`, `SimpleGraph.Graphing.isCirculation_bipartiteMatchingCirc`, `SimpleGraph.Graphing.inner_bipartiteMatchingCirc_color_self`, `SimpleGraph.Graphing.inner_bipartiteMatchingCirc_color_of_ne`, `SimpleGraph.Graphing.existsUnique_colorClass_symmDiff_eq_zero_of_isPerfectMatching`: bipartite matching circulations and uniqueness of perfect matchings when color-class circulations span `G.circulationSubspace`.
- `SimpleGraph.Graphing.isBipartite_completeTwoGraphing`, `SimpleGraph.Graphing.isProperEdgeColoring_completeTwoEdgeColoring`, `SimpleGraph.Graphing.not_isBipartite_cycleThreeGraphing`, `SimpleGraph.Graphing.cycleFourGraphing`, `SimpleGraph.Graphing.isProperEdgeColoring_cycleFourEdgeColoring`: finite-graph witnesses on `K₂`, `K₃`, and `K₂,₂`.

**Literature-linked results**

- *theorem, related* — Bipartite matching circulations, L^2-span matching uniqueness, and Borel edge-coloring invariants. (14 declarations; Kechris, Solecki & Todorčević 1999; Csóka, Lippner & Pikhurko 2016; Conley & Miller 2017; Laczkovich 1988)
- *theorem, related* — Bipartite matching circulations, L^2-span matching uniqueness, and Borel edge-coloring invariants. (18 declarations; Kechris, Solecki & Todorčević 1999; Csóka, Lippner & Pikhurko 2016; Conley & Miller 2017; Laczkovich 1988)
- *theorem, related* — Bipartite matching circulations, L^2-span matching uniqueness, and Borel edge-coloring invariants. (17 declarations; Kechris, Solecki & Todorčević 1999; Csóka, Lippner & Pikhurko 2016; Conley & Miller 2017; Laczkovich 1988)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Kechris, Solecki & Todorčević 1999](https://doi.org/10.1006/aima.1998.1771), *Borel Chromatic Numbers*; [Csóka, Lippner & Pikhurko 2016](https://doi.org/10.1017/fms.2016.22), *König's Line Coloring and Vizing's Theorems for Graphings*; [Conley & Miller 2017](https://doi.org/10.1017/jsl.2016.44), *Measurable Perfect Matchings for Acyclic Locally Countable Borel Graphs*; [Laczkovich 1988](https://doi.org/10.1090/s0002-9939-1988-0947676-2), *Closed sets without measurable matching*; [Lovász 2021](https://doi.org/10.1007/s00039-021-00561-9), *Flows on measurable spaces*


### Free Product Actions `(ℤ/2ℤ)^(*d)` and Treeing Realizations

`PaperLib.Combinatorics.Graphing.FreeProductAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Graphing/FreeProductAction.lean) · 20 public theorems · 6 definitions · 934 lines

Free-product actions of $(\mathbb{Z}/2\mathbb{Z})^{*d}$ on bounded-degree Borel graphings and treeings, generator matchings, treeing realization of proper measurable $d$-edge-colorings, and generator-matching uniqueness under $L^2$-circulation span, following Lovász (*Flows on measurable spaces*, GAFA 2021) and Kun–Tóth.

**Main declarations**

- `SimpleGraph.Graphing.CoprodZModTwo`, `SimpleGraph.Graphing.coprodZModTwoGen`, `SimpleGraph.Graphing.GeneratesByCoprodZModTwo`, `SimpleGraph.Graphing.matchingOfGenerator`: the free product $(\mathbb{Z}/2\mathbb{Z})^{*d}$, its canonical order-two generators, generating pmp actions on Borel graphings, and generator matchings.
- `SimpleGraph.Graphing.GeneratesByCoprodZModTwo.isRegular_of_isEssentiallyFree`, `SimpleGraph.Graphing.GeneratesByCoprodZModTwo.isPerfectMatching_matchingOfGenerator`: $d$-regularity and perfect-matching properties induced by an essentially free generating $(\mathbb{Z}/2\mathbb{Z})^{*d}$-action.
- `SimpleGraph.Graphing.exists_essentiallyFree_coprodZModTwoAction_of_isProperEdgeColoring`: treeing realization of a proper measurable $d$-edge-coloring by an essentially free pmp $(\mathbb{Z}/2\mathbb{Z})^{*d}$-action.
- `SimpleGraph.Graphing.existsUnique_generator_symmDiff_eq_zero_of_isPerfectMatching`: uniqueness of measurable perfect matchings when generator matching circulations span `G.circulationSubspace`.

**Literature-linked results**

- *theorem, related* — Measure preservation and treeing realization of proper measurable d-edge-colorings via free-product actions. (7 declarations; Lovász 2021; Csóka, Lippner & Pikhurko 2016; Conley & Miller 2017)
- *theorem, related* — Measure preservation and treeing realization of proper measurable d-edge-colorings via free-product actions. (13 declarations; Lovász 2021; Csóka, Lippner & Pikhurko 2016; Conley & Miller 2017)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász 2021](https://doi.org/10.1007/s00039-021-00561-9), *Flows on measurable spaces*; [Csóka, Lippner & Pikhurko 2016](https://doi.org/10.1017/fms.2016.22), *König's Line Coloring and Vizing's Theorems for Graphings*; [Conley & Miller 2017](https://doi.org/10.1017/jsl.2016.44), *Measurable Perfect Matchings for Acyclic Locally Countable Borel Graphs*


### Mass Transport Principle, Rooted Ball Measurability, and Benjamini–Schramm Local Convergence

`PaperLib.Combinatorics.Graphing.MassTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Graphing/MassTransport.lean) · 37 public theorems · 10 definitions · 966 lines

Flags: 1 formalization caveat

Measure preservation of Borel partial bijections, the Mass Transport Principle for bounded-degree Borel graphings on standard Borel spaces, measurability of rooted `r`-ball isomorphism classes, and Benjamini–Schramm local convergence of finite graphs to graphings, following Lovász (*Large Networks and Graph Limits*, AMS, 2012, Chapter 18):

1. **Measure preservation of Borel partial bijections (Lovász Lemma 18.18)**: `Graphing.measure_image_eq_of_isBorelPartialBijection` and `Graphing.measure_symm_image_eq_of_isBorelPartialBijection`, proved via coordinate-swap invariance `Graphing.unnormEdgeMeasure_preimage_swap` applied to `C.graphOn φ`.
2. **Component-relation decomposition and Mass Transport Principle (Lovász Proposition 18.49)**: countable partition `Graphing.exists_equivRelSet_partition` of `G.graph.equivRelSet` into pairwise disjoint measure-preserving Borel partial bijections generated from finite words in `SimpleGraph.borelEdgeBijection`, yielding `Graphing.measurable_tsum_reachableComponent` and `Graphing.massTransportPrinciple`.
3. **Rooted closed `r`-ball classes and vertex cardinality**: `SimpleGraph.ballClass`, `SimpleGraph.ballClass_eq_iff`, `RootedCountableClass.vertCard`, `SimpleGraph.vertCard_ballClass_eq_encard`, `SimpleGraph.vertCard_ballClass_ne_top`, `SimpleGraph.vertCard_ballClass_pos`, `SimpleGraph.vertCard_ballClass_le_pow`, and the finite bounded-degree ball class family `SimpleGraph.finiteBallClassesOfDegreeLe`.
4. **Measurability of `ballClass` on a graphing**: `Graphing.ballClass` and `Graphing.measurableSet_ballClass_eq` via bounded-section Lusin–Novikov section maps `Descriptive.borelSectionFn` and finite isomorphism-pattern fibers.
5. **Ball distributions and Benjamini–Schramm local convergence**: `Graphing.ballProb`, `Graphing.sum_ballProb_eq_one`, `SimpleGraph.finiteBallProb`, `SimpleGraph.finiteBallProb_eq_ofFiniteGraph_ballProb`, `SimpleGraph.sum_finiteBallProb_eq_one`, `SimpleGraph.LocallyConvergesTo`, `SimpleGraph.locallyConvergesTo_const`, and concrete positive and negative witnesses on `K₂` (`completeTwoGraphing`) and `P₃` (`pathThreeGraphing`).

**Main declarations**

- `SimpleGraph.Graphing.nonempty`, `SimpleGraph.Graphing.measure_image_eq_of_isBorelPartialBijection`, `SimpleGraph.Graphing.measure_symm_image_eq_of_isBorelPartialBijection`.
- `SimpleGraph.Graphing.exists_equivRelSet_partition`, `SimpleGraph.Graphing.measurable_tsum_reachableComponent`, `SimpleGraph.Graphing.massTransportPrinciple`.
- `SimpleGraph.ballClass`, `SimpleGraph.ballClass_eq_iff`, `SimpleGraph.RootedCountableClass.vertCard`, `SimpleGraph.RootedCountableClass.vertCard_mk`, `SimpleGraph.vertCard_ballClass_eq_encard`, `SimpleGraph.vertCard_ballClass_ne_top`, `SimpleGraph.vertCard_ballClass_pos`, `SimpleGraph.vertCard_ballClass_le_pow`, `SimpleGraph.finiteBallClassesOfDegreeLe`, `SimpleGraph.finite_finiteBallClassesOfDegreeLe`, `SimpleGraph.ballClass_mem_finiteBallClassesOfDegreeLe`.
- `SimpleGraph.Graphing.isLocallyFinite`, `SimpleGraph.Graphing.ballClass`, `SimpleGraph.Graphing.measurableSet_ballClass_eq`, `SimpleGraph.Graphing.ballProb`, `SimpleGraph.Graphing.ballProb_nonneg`, `SimpleGraph.Graphing.ballProb_le_one`, `SimpleGraph.Graphing.ballProb_eq_zero_of_notMem`, `SimpleGraph.Graphing.sum_ballProb_eq_one`.
- `SimpleGraph.finiteBallProb`, `SimpleGraph.finiteBallProb_nonneg`, `SimpleGraph.finiteBallProb_le_one`, `SimpleGraph.finiteBallProb_eq_ofFiniteGraph_ballProb`, `SimpleGraph.sum_finiteBallProb_eq_one`, `SimpleGraph.LocallyConvergesTo`, `SimpleGraph.locallyConvergesTo_const`, `SimpleGraph.locallyConvergesTo_completeTwoGraphing`, `SimpleGraph.not_locallyConvergesTo_completeTwo_pathThreeGraphing`.

**Literature-linked results**

- *theorem, related* — Measure preservation under Borel partial bijections, Mass Transport Principle on Borel graphings, and Benjamini-Schramm local convergence. (18 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Backhausz, Szegedy & Virág 2014)
- *theorem, related* — Measure preservation under Borel partial bijections, Mass Transport Principle on Borel graphings, and Benjamini-Schramm local convergence. (18 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Backhausz, Szegedy & Virág 2014)
- *theorem, related* — Measure preservation under Borel partial bijections, Mass Transport Principle on Borel graphings, and Benjamini-Schramm local convergence. (1 declaration; Benjamini & Schramm 2001; Aldous & Lyons 2007; Backhausz, Szegedy & Virág 2014)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Benjamini & Schramm 2001](https://doi.org/10.1214/ejp.v6-96), *Recurrence of Distributional Limits of Finite Planar Graphs*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*; [Backhausz, Szegedy & Virág 2014](https://doi.org/10.1002/rsa.20562), *Ramanujan graphings and correlation decay in local algorithms*


### Schreier Decorations and Free-Group Treeings

`PaperLib.Combinatorics.Graphing.Schreier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Graphing/Schreier.lean) · 27 public theorems · 5 definitions · 1,157 lines

Schreier decorations, free-group graphing actions, $L^2$-circulation obstructions, and treeing realizations on bounded-degree Borel graphings, following Lovász (*Flows on measurable spaces*, GAFA 2021) and Kun–Tóth.

**Main declarations**

- `SimpleGraph.Graphing.IsSchreierDecoration`, `SimpleGraph.Graphing.GeneratesByFreeGroup`, `SimpleGraph.Graphing.schreierGeneratorCirc`: $d$-element Schreier decorations, $F_d$-generated graphings, and canonical generator circulations.
- `SimpleGraph.Graphing.IsSchreierDecoration.toLp_linearIndependent`, `SimpleGraph.Graphing.IsSchreierDecoration.le_finrank_circulationSubspace`, `SimpleGraph.Graphing.not_isSchreierDecoration_of_circulationSubspace_le_span_singleton`, `SimpleGraph.Graphing.not_exists_freeGroupAction_of_circulationSubspace_le_span_singleton`: orthogonal `d⁻¹`-norm classes in `G.circulationSubspace` and $L^2$-dimension obstruction.
- `SimpleGraph.Graphing.exists_essentiallyFree_freeGroupAction_of_isSchreierDecoration`: Kun–Tóth treeing realization by an essentially free pmp `FreeGroup (Fin d)`-action.

**Literature-linked results**

- *theorem, related* — Invariance of free-group Schreier actions, circulation obstructions, and treeing realizations of Schreier decorations. (5 declarations; Lovász 2021; Kechris, Solecki & Todorčević 1999; Csóka, Lippner & Pikhurko 2016)
- *theorem, related* — Invariance of free-group Schreier actions, circulation obstructions, and treeing realizations of Schreier decorations. (18 declarations; Lovász 2021; Kechris, Solecki & Todorčević 1999; Csóka, Lippner & Pikhurko 2016)
- *theorem, related* — Invariance of free-group Schreier actions, circulation obstructions, and treeing realizations of Schreier decorations. (4 declarations; Lovász 2021; Kechris, Solecki & Todorčević 1999; Csóka, Lippner & Pikhurko 2016)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lovász 2021](https://doi.org/10.1007/s00039-021-00561-9), *Flows on measurable spaces*; [Kechris, Solecki & Todorčević 1999](https://doi.org/10.1006/aima.1998.1771), *Borel Chromatic Numbers*; [Csóka, Lippner & Pikhurko 2016](https://doi.org/10.1017/fms.2016.22), *König's Line Coloring and Vizing's Theorems for Graphings*


