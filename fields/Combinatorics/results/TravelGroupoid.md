# Travel Groupoid

Area `PaperLib.Combinatorics.TravelGroupoid` of DeepMind's PaperLib: 3 modules, 175 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 83 | Travel Groupoids, Iterated Walks, and Smoothness Classes |
| `Existence` | 41 | Existence of Travel Groupoids and Geodetic Diameter-Two Graphs |
| `SpanningTree` | 51 | Vertex-Incident Spanning Trees and Travel Groupoid Bijections |

### Travel Groupoids, Iterated Walks, and Smoothness Classes

`PaperLib.Combinatorics.TravelGroupoid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TravelGroupoid/Basic.lean) · 83 public theorems · 28 definitions · 956 lines

This module develops the foundational algebraic and graph-theoretic theory of Nebeský's travel groupoids on canonical `Mul` and `SimpleGraph` carriers:

1. **Travel groupoid mixin and basic identities** (`IsTravelGroupoid`, `IsTravelGroupoid.mul_self`, `IsTravelGroupoid.mul_eq_right_iff`, `IsTravelGroupoid.mul_eq_left_iff`, `IsTravelGroupoid.mul_mul_right_self`, `IsTravelGroupoid.instIdempotentOp`).
2. **Associated simple graph and bundled travel groupoids** (`SimpleGraph.travelGraph`, `SimpleGraph.travelGraph_adj`, `SimpleGraph.travelGraph_adj_mul`, `SimpleGraph.TravelGroupoidOn`, `SimpleGraph.travelGroupoidOnEquiv`, `SimpleGraph.instFintypeTravelGroupoidOn`).
3. **Iterated right multiplication and induced walks/paths** (`travelIter`, `SimpleGraph.travelIterWalk`, `SimpleGraph.isPath_copy_travelIterWalk`, `SimpleGraph.TravelGroupoidOn.iter`, `SimpleGraph.TravelGroupoidOn.iterWalk`).
4. **Confusing pairs and non-confusing, simple, smooth, and semi-smooth classes** (`IsConfusingPair`, `IsNonConfusingTravelGroupoid`, `IsSimpleTravelGroupoid`, `IsSmoothTravelGroupoid`, `IsSemiSmoothTravelGroupoid`), finite path/reachability characterizations, connectedness of finite nonempty non-confusing travel graphs, and unconditional implications `smooth → semi-smooth → non-confusing`.
5. **Nontrivial benchmark witnesses**: `SimpleGraph.TravelGroupoidOn.top` on `⊤` (`Fin 3`) and `SimpleGraph.disjointTrianglesTravelGroupoid` on `K₃ ⊔ K₃` (`Bool × Fin 3`), strictly separating `IsTravelGroupoid` from `IsNonConfusingTravelGroupoid`.

**Main declarations**

- `IsTravelGroupoid`, `IsTravelGroupoid.mul_self`, `IsTravelGroupoid.mul_eq_right_iff`, `IsTravelGroupoid.mul_eq_left_iff`, `IsTravelGroupoid.mul_mul_right_self`.
- `SimpleGraph.travelGraph`, `SimpleGraph.travelGraph_adj`, `SimpleGraph.travelGraph_adj_mul`, `SimpleGraph.TravelGroupoidOn`, `SimpleGraph.travelGroupoidOnEquiv`.
- `travelIter`, `SimpleGraph.travelIterWalk`, `SimpleGraph.isPath_copy_travelIterWalk`, `SimpleGraph.TravelGroupoidOn.iter`, `SimpleGraph.TravelGroupoidOn.iterWalk`.
- `IsConfusingPair`, `IsNonConfusingTravelGroupoid`, `IsSimpleTravelGroupoid`, `IsSmoothTravelGroupoid`, `IsSemiSmoothTravelGroupoid`, `IsSmoothTravelGroupoid.toIsSemiSmoothTravelGroupoid`, `IsSemiSmoothTravelGroupoid.toIsNonConfusingTravelGroupoid`.
- `SimpleGraph.NonConfusingTravelGroupoidOn`, `SimpleGraph.SimpleTravelGroupoidOn`, `SimpleGraph.SimpleNonConfusingTravelGroupoidOn`, `SimpleGraph.SmoothTravelGroupoidOn`, `SimpleGraph.SemiSmoothTravelGroupoidOn`.
- `SimpleGraph.TravelGroupoidOn.top`, `SimpleGraph.disjointTrianglesTravelGroupoid`, `SimpleGraph.exists_isTravelGroupoid_and_not_isNonConfusing_bool_prod_fin3`.

**Literature-linked results**

- *theorem, close match* — Establishes idempotence, finite path reachability, connectedness of non-confusing travel graphs, and subclass hierarchy implications. (83 declarations; Mulder & Nebeský 2008; Stemple 1974; Stemple & Watkins 1968)

**Sources**: [Harris, Hirst & Mossinghoff 2008](https://doi.org/10.1007/978-0-387-79711-3), *Combinatorics and Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Mulder & Nebeský 2008](https://doi.org/10.1016/j.ejc.2008.09.007), *Axiomatic characterization of the interval function of a graph*; [Stemple & Watkins 1968](https://doi.org/10.1016/s0021-9800(68)80035-3), *On planar geodetic graphs*; [Bosák, Kotzig & Znám 1968](https://doi.org/10.1016/s0021-9800(68)80052-3), *Strongly geodetic graphs*; [Stemple 1974](https://doi.org/10.1016/0095-8956(74)90033-1), *Geodetic graphs of diameter two*


### Existence of Travel Groupoids and Geodetic Diameter-Two Graphs

`PaperLib.Combinatorics.TravelGroupoid.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TravelGroupoid/Existence.lean) · 41 public theorems · 10 definitions · 1,153 lines

This module establishes the foundational existence theorems for Nebeský's travel groupoids and their simple, non-confusing, smooth, and proper subclasses on finite and general simple graphs:

1. Complete multipartite and complete bipartite characterizations, including star graphs and the triangle-free complete multipartite criterion.
2. Existence of simple non-confusing travel groupoids on finite connected graphs via binary-perturbed edge weights $2^{M+1} + 2^{k(e)}$.
3. Matsumoto–Mizusawa construction of smooth travel groupoids from arbitrary spanning trees.
4. Nebeský's existence characterization on finite nonempty graphs and its forest and edgeless corollaries.
5. Explicit simple smooth travel groupoids on arbitrary complete bipartite graphs.
6. Geodetic graphs, uniqueness of proper travel groupoids, Nebeský's diameter-two smoothness theorem, and the five-cycle witness `SimpleGraph.cycleGraph 5`.

**Main declarations**

- `SimpleGraph.IsCompleteBipartite.ne_bot`, `SimpleGraph.IsCompleteBipartite.nontrivial`, `SimpleGraph.IsCompleteBipartite.connected`, `SimpleGraph.isCompleteBipartite_starGraph`, `SimpleGraph.isCompleteMultipartite_iff_forall_adj_imp_or`, `SimpleGraph.isCompleteBipartite_iff_isCompleteMultipartite_and_cliqueFree_three`.
- `SimpleGraph.Connected.exists_isSimple_and_isNonConfusing`, `SimpleGraph.Connected.nonempty_simpleNonConfusingTravelGroupoidOn`.
- `SimpleGraph.SpanningTree.smoothTravelGroupoidOn`, `SimpleGraph.SpanningTree.smoothTravelGroupoidOn_eq_iff_of_ne`, `SimpleGraph.SpanningTree.isSmooth_smoothTravelGroupoidOn`, `SimpleGraph.Connected.exists_isSmooth`, `SimpleGraph.Connected.nonempty_smoothTravelGroupoidOn`.
- `SimpleGraph.nonempty_travelGroupoidOn_iff`, `SimpleGraph.nonempty_travelGroupoidOn_of_isAcyclic_iff_connected`, `SimpleGraph.nonempty_travelGroupoidOn_bot_iff`, `SimpleGraph.nonempty_travelGroupoidOn_bot_iff_card_eq_one`.
- `SimpleGraph.IsCompleteBipartite.exists_isSimple_and_isSmooth`, `SimpleGraph.exists_isSimple_and_isSmooth_starGraph`.
- `SimpleGraph.IsGeodetic`, `SimpleGraph.TravelGroupoidOn.IsProper`, `SimpleGraph.IsGeodetic.properTravelGroupoidOn`, `SimpleGraph.IsGeodetic.isProper_properTravelGroupoidOn`, `SimpleGraph.IsGeodetic.isProper_iff_eq_properTravelGroupoidOn`, `SimpleGraph.IsGeodetic.isSimple_properTravelGroupoidOn`, `SimpleGraph.IsGeodetic.isSmooth_properTravelGroupoidOn_of_ediam_le_two`, `SimpleGraph.IsGeodetic.isSmooth_properTravelGroupoidOn_of_diam_le_two`, `SimpleGraph.IsGeodetic.isSmooth_properTravelGroupoidOn_of_diam_eq_two`, `SimpleGraph.isGeodetic_cycleGraph_five`, `SimpleGraph.diam_cycleGraph_five`, `SimpleGraph.isSmooth_properTravelGroupoidOn_cycleGraph_five`.

**Literature-linked results**

- *theorem, close match* — Proves existence of smooth/simple travel groupoids via spanning trees and binary edge perturbations, plus uniqueness and smoothness on geodetic diameter-2 graphs. (41 declarations; Stemple 1974; Bosák, Kotzig & Znám 1968; Mulder & Nebeský 2008)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Stemple 1974](https://doi.org/10.1016/0095-8956(74)90033-1), *Geodetic graphs of diameter two*; [Stemple & Watkins 1968](https://doi.org/10.1016/s0021-9800(68)80035-3), *On planar geodetic graphs*; [Bosák, Kotzig & Znám 1968](https://doi.org/10.1016/s0021-9800(68)80052-3), *Strongly geodetic graphs*; [Mulder & Nebeský 2008](https://doi.org/10.1016/j.ejc.2008.09.007), *Axiomatic characterization of the interval function of a graph*


### Vertex-Incident Spanning Trees and Travel Groupoid Bijections

`PaperLib.Combinatorics.TravelGroupoid.SpanningTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TravelGroupoid/SpanningTree.lean) · 51 public theorems · 16 definitions · 933 lines

This module develops vertex-incident spanning trees ($v$-spanning trees $S_G(v)$) on simple graphs and establishes the Cho--Park--Sano and Matsumoto--Mizusawa bijections:

1. **Vertex-incident spanning trees** (`SimpleGraph.IncidentSpanningTree`, `SimpleGraph.incidentSpanningTreeEquivSubtype`, `SimpleGraph.instFintypeIncidentSpanningTree`, `SimpleGraph.SpanningTree.incidenceSet_subset_edgeSet_iff`, `SimpleGraph.incidentSpanningTreeEquivIncidenceSet`).
2. **Unique first-step operation in trees** (`SimpleGraph.IsTree.firstStep`, `SimpleGraph.IsTree.adj_firstStep`, `SimpleGraph.IsTree.firstStep_eq_of_adj`, `SimpleGraph.IsTree.dist_firstStep_add_one`, `SimpleGraph.IsTree.firstStep_eq_iff`, `SimpleGraph.IsTree.firstStep_eq_iff_dist`): the neighbor $A_T(u, v)$ of $u$ on the unique $u$--$v$ path in a tree $T$ ($A_T(u, u) = u$).
3. **Cho--Park--Sano bijection and enumeration** (`SimpleGraph.TravelGroupoidOn.treeGraph`, `SimpleGraph.TravelGroupoidOn.incidentSpanningTree`, `SimpleGraph.TravelGroupoidOn.ofIncidentSpanningTrees`, `SimpleGraph.nonConfusingTravelGroupoidOnEquiv`, `SimpleGraph.card_nonConfusingTravelGroupoidOn`).
4. **Matsumoto--Mizusawa bijection** (`SimpleGraph.IsSimpleIncidentTreeSystem`, `SimpleGraph.SimpleIncidentTreeSystem`, `SimpleGraph.isSimple_iff_isSimpleIncidentTreeSystem`, `SimpleGraph.simpleNonConfusingTravelGroupoidOnEquiv`, `SimpleGraph.card_simpleNonConfusingTravelGroupoidOn`).
5. **Nontrivial benchmarks**: exact counts on `⊤` (`Fin 3`) and `cycleGraph 4` (`Fin 4`), showing $|S_{C_4}(v)| = 2$, $|\mathcal{N}(C_4)| = 16$, and strict separation of simple systems.

**Main declarations**

- `SimpleGraph.IncidentSpanningTree`, `SimpleGraph.incidentSpanningTreeEquivSubtype`, `SimpleGraph.incidentSpanningTreeEquivIncidenceSet`, `SimpleGraph.instFintypeIncidentSpanningTree`
- `SimpleGraph.IsTree.firstStep`, `SimpleGraph.IsTree.adj_firstStep`, `SimpleGraph.IsTree.firstStep_eq_of_adj`, `SimpleGraph.IsTree.dist_firstStep_add_one`, `SimpleGraph.IsTree.firstStep_eq_iff`, `SimpleGraph.IsTree.firstStep_eq_iff_dist`
- `SimpleGraph.TravelGroupoidOn.treeGraph`, `SimpleGraph.TravelGroupoidOn.incidentSpanningTree`, `SimpleGraph.TravelGroupoidOn.ofIncidentSpanningTrees`, `SimpleGraph.TravelGroupoidOn.isNonConfusing_ofIncidentSpanningTrees`, `SimpleGraph.nonConfusingTravelGroupoidOnEquiv`, `SimpleGraph.card_nonConfusingTravelGroupoidOn`
- `SimpleGraph.IsSimpleIncidentTreeSystem`, `SimpleGraph.SimpleIncidentTreeSystem`, `SimpleGraph.TravelGroupoidOn.isSimple_ofIncidentSpanningTrees_iff`, `SimpleGraph.isSimple_iff_isSimpleIncidentTreeSystem`, `SimpleGraph.simpleNonConfusingTravelGroupoidOnEquiv`, `SimpleGraph.card_simpleNonConfusingTravelGroupoidOn`
- `SimpleGraph.IncidentSpanningTree.top`, `SimpleGraph.card_incidentSpanningTree_cycleGraph_four`, `SimpleGraph.card_nonConfusingTravelGroupoidOn_cycleGraph_four`

**Literature-linked results**

- *theorem, close match* — Establishes structural bijections between vertex-incident spanning tree systems and non-confusing/simple travel groupoids. (51 declarations; Mulder & Nebeský 2008; Graham & Hell 1985; Stemple 1974)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Gross & Yellen 2005](https://doi.org/10.1201/9781420057140), *Graph Theory and Its Applications*; [Graham & Hell 1985](https://doi.org/10.1109/mahc.1985.10011), *On the History of the Minimum Spanning Tree Problem*; [Mulder & Nebeský 2008](https://doi.org/10.1016/j.ejc.2008.09.007), *Axiomatic characterization of the interval function of a graph*; [Stemple 1974](https://doi.org/10.1016/0095-8956(74)90033-1), *Geodetic graphs of diameter two*


