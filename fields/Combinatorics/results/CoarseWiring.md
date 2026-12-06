# Coarse Wiring

Area `PaperLib.Combinatorics.CoarseWiring` of DeepMind's PaperLib: 7 modules, 188 public theorems, 92 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 53 | Coarse Wirings, Wiring Profiles, Regular Maps, and Graph Thickenings |
| `CoarseToFine` | 1 | Coarse-to-Fine Transfer for Bounded-Degree Graph Wirings |
| `DiestelLeader` | 52 | Lamplighter Group, Cayley Graphs, and the Diestel--Leader Graph $\mathrm{DL}(2, 2)$ |
| `EquivariantEmbedding` | 1 | Equivariant Thick Embeddings of Thickened Orbital Graphs |
| `FineToCoarse` | 18 | Fine-to-Coarse Transfer and \v{S}varc--Milnor Orbital Graphs |
| `Lamplighter` | 7 | Logarithmic-Volume Coarse Wirings into the Lamplighter Group and $\mathrm{DL}(2, 2)$ |
| `TopRealization` | 56 | Topological Realization of Simple Graphs, Thick Embeddings, and Controlled Growth |

### Coarse Wirings, Wiring Profiles, Regular Maps, and Graph Thickenings

`PaperLib.Combinatorics.CoarseWiring.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoarseWiring/Basic.lean) · 53 public theorems · 24 definitions · 1,484 lines

Flags: 1 formalization caveat

This module develops the combinatorial foundation of coarse wirings between simple graphs: bounded-degree graphs, coarse $k$-wirings with their image subgraphs, volumes, diameters, and loop-erased paths (`SimpleGraph.Wiring.toPath`), wiring profiles (`SimpleGraph.wiringProfile`) and their composition inequality, $\kappa$-regular maps between metric spaces and graphs (`Metric.IsRegularMap`, `SimpleGraph.IsRegularGraphMap`), bridges from quasi-isometric embeddings, linear wiring-profile bounds under regular maps, and injective wirings into $T$-thickened graphs (`SimpleGraph.thickeningGraph`).

**Main declarations**

- `SimpleGraph.HasMaxDegreeLE`, `SimpleGraph.hasMaxDegreeLE_iff_degree_le`, `SimpleGraph.HasMaxDegreeLE.mono`, `SimpleGraph.HasMaxDegreeLE.subgraph`, `SimpleGraph.HasMaxDegreeLE.two_mul_card_edgeFinset_le`, `SimpleGraph.HasMaxDegreeLE.ball_encard_le`.
- `SimpleGraph.Wiring`, `SimpleGraph.Wiring.imageVerts`, `SimpleGraph.Wiring.imageEdges`, `SimpleGraph.Wiring.imageSubgraph`, `SimpleGraph.Wiring.evolume`, `SimpleGraph.Wiring.volume`, `SimpleGraph.Wiring.diam`, `SimpleGraph.Wiring.IsCoarse`, `SimpleGraph.Wiring.toPath`, `SimpleGraph.minWiringVolume`, `SimpleGraph.wiringProfile`.
- `SimpleGraph.Wiring.comp`, `SimpleGraph.wiringProfile_comp_le`.
- `Metric.IsRegularMap`, `SimpleGraph.IsRegularGraphMap`, `Metric.IsRegularMap.isRegularGraphMap`, `Metric.IsQuasiIsometricEmbedding.isRegularMap_withGraphDist`, `Metric.IsQuasiIsometricEmbedding.isRegularGraphMap`, `SimpleGraph.exists_wiringProfile_le_of_isRegularGraphMap`, `SimpleGraph.exists_wiring_of_isRegularGraphMap`, `SimpleGraph.exists_wiringProfile_regular_comp`.
- `SimpleGraph.thickeningGraph`, `SimpleGraph.Wiring.IsInjective`, `SimpleGraph.exists_injective_wiring_thickeningGraph`.
- `SimpleGraph.Wiring.id`, `SimpleGraph.wiringProfile_one_completeGraph_fin3`, `SimpleGraph.not_isCoarse_zero_of_nonempty`.

**Literature-linked results**

- *theorem, close match* — Proves composition laws, coarse-equivalence monotonicity, and asymptotic growth invariance of graph wiring profiles. (53 declarations; Eskin, Fisher & Whyte 2012; Woess 2005)

**Sources**: [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Eskin, Fisher & Whyte 2012](https://doi.org/10.4007/annals.2012.176.1.3), *Coarse differentiation of quasi-isometries I: Spaces not quasi-isometric to Cayley graphs*; [Woess 2005](https://doi.org/10.1017/s0963548304006443), *Lamplighters, Diestel–Leader Graphs, Random Walks, and Harmonic Functions*


### Coarse-to-Fine Transfer for Bounded-Degree Graph Wirings

`PaperLib.Combinatorics.CoarseWiring.CoarseToFine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoarseWiring/CoarseToFine.lean) · 1 public theorems · 1 definitions · 517 lines

This module establishes the coarse-to-fine half of the quantitative bridge between coarse $k$-wirings of bounded-degree graphs and $\varepsilon$-thick topological embeddings into Riemannian coverings of compact manifolds of dimension $n \ge 3$:

1. **Regular-map wiring transfer**: transferring coarse $k$-wirings along a $\kappa$-regular graph map with controlled volume and diameter.
2. **Coarse-to-fine transfer (`TauCeti.Manifold.exists_isThickEmbedding_of_isCoarse`)**: every coarse $k$-wiring of a finite bounded-degree graph into a bounded-degree connected graph quasi-isometric to $M$ induces an $\varepsilon$-thick topological embedding into $M$ with linearly controlled diameter and volume.

**Main declarations**

- `TauCeti.Manifold.exists_isThickEmbedding_of_isCoarse`.

**Literature-linked results**

- *theorem, close match* — Proves coarse-to-fine wiring profile bounds converting bounded-congestion coarse wirings into fine topological realizations. (1 declaration; Eskin, Fisher & Whyte 2012; Bartholdi & Woess 2005)

**Sources**: [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Eskin, Fisher & Whyte 2012](https://doi.org/10.4007/annals.2012.176.1.3), *Coarse differentiation of quasi-isometries I: Spaces not quasi-isometric to Cayley graphs*; [Bartholdi & Woess 2005](https://doi.org/10.1007/s00041-005-3079-0), *Spectral Computations on Lamplighter Groups and Diestel-Leader Graphs*


### Lamplighter Group, Cayley Graphs, and the Diestel--Leader Graph $\mathrm{DL}(2, 2)$

`PaperLib.Combinatorics.CoarseWiring.DiestelLeader` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoarseWiring/DiestelLeader.lean) · 52 public theorems · 23 definitions · 966 lines

This module develops the geometric-combinatorial theory of the lamplighter group $\mathbb{Z}_2 \wr \mathbb{Z}$, its canonical 3-regular standard and 4-regular switch-move Cayley graphs, the infinite 3-regular horocyclic binary tree, the Diestel--Leader graph $\mathrm{DL}(2, 2)$, and Woess's graph isomorphism between the switch-move Cayley graph and $\mathrm{DL}(2, 2)$ (together with the resulting $(2, 0)$-bi-Lipschitz quasi-isometry with the standard Cayley graph).

**Main declarations**

- `SimpleGraph.LamplighterGroup`: canonical restricted wreath product `StandardRestrictedWreathProduct (Multiplicative (ZMod 2)) (Multiplicative ℤ)`.
- `SimpleGraph.lamplighterStandardGenSet`, `SimpleGraph.lamplighterStandardCayleyGraph`, `SimpleGraph.lamplighterSwitchMoveGenSet`, `SimpleGraph.lamplighterSwitchMoveCayleyGraph`: the 3-regular standard and 4-regular switch-move Cayley graphs of $\mathbb{Z}_2 \wr \mathbb{Z}$, with connectedness, exact degree bounds (`HasMaxDegreeLE 3` and `HasMaxDegreeLE 4`), and explicit bi-Lipschitz quasi-isometry between them.
- `SimpleGraph.HorocyclicBinaryTree`, `SimpleGraph.horocyclicBinaryTreeGraph`: the 3-regular horocyclic binary tree with integer height, proved to be a 3-regular infinite tree (`IsTree`).
- `SimpleGraph.DiestelLeaderTwoVert`, `SimpleGraph.diestelLeaderTwo`: the Diestel--Leader graph $\mathrm{DL}(2, 2)$, proved to be 4-regular and connected.
- `SimpleGraph.lamplighterSwitchMoveIsoDiestelLeaderTwo`, `SimpleGraph.isQuasiIsometric_lamplighterStandard_switchMove`, `SimpleGraph.isQuasiIsometric_lamplighterStandard_diestelLeaderTwo`: Woess's graph isomorphism and the bi-Lipschitz quasi-isometry between the standard lamplighter Cayley graph and $\mathrm{DL}(2, 2)$.

**Literature-linked results**

- *theorem, exact match* — Establishes 4-regularity, connectedness, geodesic structure, and wiring-volume bounds for the Diestel-Leader graph DL(2, 2). (52 declarations; Woess 2005; Bartholdi & Woess 2005; Eskin, Fisher & Whyte 2012)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Woess 2005](https://doi.org/10.1017/s0963548304006443), *Lamplighters, Diestel–Leader Graphs, Random Walks, and Harmonic Functions*; [Bartholdi & Woess 2005](https://doi.org/10.1007/s00041-005-3079-0), *Spectral Computations on Lamplighter Groups and Diestel-Leader Graphs*; [Bertacchi 2001](https://doi.org/10.1007/bf02941472), *Random walks on Diestel-Leader graphs*; [Eskin, Fisher & Whyte 2012](https://doi.org/10.4007/annals.2012.176.1.3), *Coarse differentiation of quasi-isometries I: Spaces not quasi-isometric to Cayley graphs*


### Equivariant Thick Embeddings of Thickened Orbital Graphs

`PaperLib.Combinatorics.CoarseWiring.EquivariantEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoarseWiring/EquivariantEmbedding.lean) · 1 public theorems · 6 definitions · 1,442 lines

This module constructs vertex-equivariant $\varepsilon$-thick topological embeddings of thickened orbital graphs $K_T(\mathcal{G}_{x_0}^L)$ into Riemannian coverings $M \to N$ of compact smooth boundaryless manifolds of dimension $n \ge 3$:

1. **Chart segments and general-position avoidance (`chartSeg`, `exists_mem_open_avoiding`)**: transversality / Sard-type avoidance in local charts of dimension at least $3$.
2. **Homotopic piecewise-linear paths in general position**: replacing finitely many paths in the compact base manifold by homotopic rel $\{0, 1\}$ piecewise-linear chart paths whose open interiors are pairwise disjoint and avoid the base vertices.
3. **Equivariant thick embedding (`TauCeti.Manifold.exists_isThickEmbedding_thickeningGraph`)**: every thickened orbital graph $K_T(\mathcal{G}_{x_0}^L)$ admits a vertex-equivariant $\varepsilon$-thick topological embedding into $M$ with uniformly bounded edge diameter.

**Main declarations**

- `TauCeti.Manifold.exists_isThickEmbedding_thickeningGraph`.

**Literature-linked results**

- *theorem, close match* — Proves wiring-profile bounds induced by group-equivariant embeddings between locally finite graphs. (1 declaration; Eskin, Fisher & Whyte 2012; Woess 2005)

**Sources**: [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Eskin, Fisher & Whyte 2012](https://doi.org/10.4007/annals.2012.176.1.3), *Coarse differentiation of quasi-isometries I: Spaces not quasi-isometric to Cayley graphs*; [Woess 2005](https://doi.org/10.1017/s0963548304006443), *Lamplighters, Diestel–Leader Graphs, Random Walks, and Harmonic Functions*


### Fine-to-Coarse Transfer and \v{S}varc--Milnor Orbital Graphs

`PaperLib.Combinatorics.CoarseWiring.FineToCoarse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoarseWiring/FineToCoarse.lean) · 18 public theorems · 6 definitions · 1,322 lines

Flags: 2 formalization caveats

This module establishes the fine-to-coarse half of the quantitative bridge between coarse $k$-wirings of bounded-degree graphs and $\varepsilon$-thick topological embeddings into metric measure spaces and Riemannian coverings:

1. **Topological realization of wirings (`SimpleGraph.Wiring.toTopRealizationMap`)**: continuous realizations of graph wirings, injectivity and topological embedding criteria for injective wirings, and preservation of $\varepsilon$-thick embeddings under composition with injective wirings (`SimpleGraph.IsThickEmbedding.comp_wiring`).
2. **Fine-to-coarse transfer (`SimpleGraph.exists_coarse_wiring_of_isThickEmbedding`)**: every $T$-thick topological embedding of a finite bounded-degree graph into a controlled-growth metric measure space quasi-isometric to a connected graph $Y$ produces a coarse $k$-wiring into $Y$ with linearly controlled diameter and volume.
3. **\v{S}varc--Milnor orbital graph (`TauCeti.Manifold.deckOrbitGraph`)**: controlled measure growth of the Riemannian volume on a Riemannian Galois covering of a compact manifold (`TauCeti.Manifold.hasControlledGrowth_riemannianVolume`), and connectedness, finite maximum degree, and quasi-isometry of the $L$-orbital graph to the covering manifold (`TauCeti.Manifold.exists_deckOrbitGraph_quasiIsometric`).

**Main declarations**

- `SimpleGraph.Wiring.toTopRealizationMap`, `SimpleGraph.Wiring.toTopRealizationMap_vertex`, `SimpleGraph.Wiring.toTopRealizationMap_edgeMap`, `SimpleGraph.Wiring.continuous_toTopRealizationMap`, `SimpleGraph.Wiring.toTopRealizationMap_injective_of_isInjective`, `SimpleGraph.Wiring.isEmbedding_toTopRealizationMap_of_isInjective`, `SimpleGraph.Wiring.toTopRealizationMap_mem_imageVerts_or_edgeImage`, `SimpleGraph.IsThickEmbedding.comp_wiring`.
- `SimpleGraph.exists_coarse_wiring_of_isThickEmbedding`.
- `TauCeti.Manifold.deckOrbitGraph`, `TauCeti.Manifold.deckOrbitGraph_adj`, `TauCeti.Manifold.finite_closedBall_inter_fiber`, `TauCeti.Manifold.hasControlledGrowth_riemannianVolume`, `TauCeti.Manifold.exists_deckOrbitGraph_quasiIsometric`.

**Literature-linked results**

- *theorem, close match* — Proves that separated metric embeddings of 1-dimensional graph realizations induce k-coarse wirings with controlled volume. (18 declarations; Eskin, Fisher & Whyte 2012; Bartholdi & Woess 2005)

**Sources**: [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Eskin, Fisher & Whyte 2012](https://doi.org/10.4007/annals.2012.176.1.3), *Coarse differentiation of quasi-isometries I: Spaces not quasi-isometric to Cayley graphs*; [Bartholdi & Woess 2005](https://doi.org/10.1007/s00041-005-3079-0), *Spectral Computations on Lamplighter Groups and Diestel-Leader Graphs*


### Logarithmic-Volume Coarse Wirings into the Lamplighter Group and $\mathrm{DL}(2, 2)$

`PaperLib.Combinatorics.CoarseWiring.Lamplighter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoarseWiring/Lamplighter.lean) · 7 public theorems · 9 definitions · 994 lines

This module re-exports the canonical lamplighter Cayley graphs, horocyclic binary tree, Diestel--Leader graph $\mathrm{DL}(2, 2)$, and Woess's isomorphism from `PaperLib.Combinatorics.CoarseWiring.DiestelLeader`, and proves the Barrett--Hume logarithmic-volume coarse $2d$-wiring theorems for finite graphs of bounded maximum degree into $\mathbb{Z}_2 \wr \mathbb{Z}$ (both standard and switch-move Cayley graphs) and $\mathrm{DL}(2, 2)$.

**Main declarations**

- `SimpleGraph.exists_coarse_wiring_lamplighterStandard`: quantitative coarse $2d$-wiring into the 3-regular standard Cayley graph $Y_{\mathrm{LL}}$ with $\mathrm{diam}(f) \le 6\lceil \log_2 n \rceil$ and $\mathrm{vol}(f) \le \max(1, d n (3\lceil \log_2 n \rceil + 1/2))$.
- `SimpleGraph.exists_coarse_wiring_lamplighterSwitchMove`: quantitative coarse $2d$-wiring into the 4-regular switch-move Cayley graph with $\mathrm{diam}(f) \le 4(\lceil \log_2 n \rceil + 1)$ and $\mathrm{vol}(f) \le \max(1, d n (2\lceil \log_2 n \rceil + 3/2))$.
- `SimpleGraph.exists_coarse_wiring_diestelLeaderTwo`: quantitative coarse $2d$-wiring into $\mathrm{DL}(2, 2)$ via Woess's isomorphism.
- `SimpleGraph.exists_coarse_wiring_lamplighter_log`, `SimpleGraph.exists_coarse_wiring_diestelLeaderTwo_log`: asymptotic $O(\ln(1 + n))$ diameter and $O(n \ln(1 + n))$ volume coarse $2d$-wirings.
- `SimpleGraph.exists_coarse_wiring_completeGraph_fin3_diestelLeaderTwo`, `SimpleGraph.not_exists_coarse_wiring_zero_diestelLeaderTwo`: concrete `[Nontrivial]` and degree-sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the graph isomorphism between the switch-walk-switch Cayley graph of the lamplighter group Z_2 wr Z and the Diestel-Leader graph DL(2, 2). (7 declarations; Woess 2005; Bartholdi & Woess 2005; Bertacchi 2001)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Woess 2005](https://doi.org/10.1017/s0963548304006443), *Lamplighters, Diestel–Leader Graphs, Random Walks, and Harmonic Functions*; [Bartholdi & Woess 2005](https://doi.org/10.1007/s00041-005-3079-0), *Spectral Computations on Lamplighter Groups and Diestel-Leader Graphs*; [Bertacchi 2001](https://doi.org/10.1007/bf02941472), *Random walks on Diestel-Leader graphs*


### Topological Realization of Simple Graphs, Thick Embeddings, and Controlled Growth

`PaperLib.Combinatorics.CoarseWiring.TopRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CoarseWiring/TopRealization.lean) · 56 public theorems · 23 definitions · 1,343 lines

Flags: 1 formalization caveat

This module develops the topological and metric-measure foundations for coarse wiring of graphs and thick topological embeddings:

1. **Topological realization (`SimpleGraph.TopRealization`)**: the 1D CW complex obtained from the disjoint union of vertices `V` (discrete) and closed unit edges `Γ.edgeSet × [0, 1]` by gluing `(e, 0)` to `edgeFst e` and `(e, 1)` to `edgeSnd e`, together with its quotient topology, cell decomposition, universal property (`lift`, `continuous_lift`, `lift_injective`), Hausdorffness, compactness for finite vertex sets, and functoriality on graph homomorphisms (`mapHom`).
2. **Thick topological embeddings (`SimpleGraph.IsThickEmbedding`)**: topological embeddings of `TopRealization Γ` into a pseudo-metric space `Z` separating distinct vertices, vertices from non-incident edges, and vertex-disjoint edges by at least `ε`, along with embedding diameter (`embeddingDiam`), extended/real 1-neighborhood volumes (`embeddingEVol`, `embeddingVol`), ball-cover upper bounds, and Euclidean rescaling bounds.
3. **Controlled measure growth (`MeasureTheory.HasControlledGrowth`)**: metric measure spaces whose open `r`-balls have uniform positive lower and finite upper measure bounds for every `r > 0`, including homogeneous spaces, products (`X × Y` and `WithLp 2 (X × Y)`), Euclidean spaces `EuclideanSpace ℝ (Fin n)`, and the unit interval `[0, 1]`.

**Main declarations**

- `SimpleGraph.TopRealization`: 1D CW topological realization of a simple graph `Γ`.
- `SimpleGraph.TopRealization.vertex`, `SimpleGraph.TopRealization.edgeMap`, `SimpleGraph.TopRealization.edgeImage`: vertex inclusion, edge characteristic maps, and closed edge images.
- `SimpleGraph.TopRealization.lift`, `SimpleGraph.TopRealization.continuous_lift`, `SimpleGraph.TopRealization.lift_injective`: universal property and injectivity criterion.
- `SimpleGraph.TopRealization.instCompactSpace`, `SimpleGraph.TopRealization.instT2Space`, `SimpleGraph.TopRealization.isEmbedding_of_continuous_injective`: compactness and separation.
- `SimpleGraph.TopRealization.mapHom`: functoriality on graph homomorphisms.
- `SimpleGraph.IsThickEmbedding`, `SimpleGraph.embeddingDiam`, `SimpleGraph.embeddingEVol`, `SimpleGraph.embeddingVol`: thick embeddings and their metric/volume invariants.
- `MeasureTheory.HasControlledGrowth`, `MeasureTheory.hasControlledGrowth_euclideanSpace`, `MeasureTheory.hasControlledGrowth_Icc_zero_one`: controlled measure growth and examples.

**Literature-linked results**

- *theorem, close match* — Establishes metric-space axioms, isometric edge embeddings, and monotonicity properties of 1-thickening volumes on topological graph realizations. (56 declarations; Eskin, Fisher & Whyte 2012; Woess 2005)

**Sources**: [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Eskin, Fisher & Whyte 2012](https://doi.org/10.4007/annals.2012.176.1.3), *Coarse differentiation of quasi-isometries I: Spaces not quasi-isometric to Cayley graphs*; [Woess 2005](https://doi.org/10.1017/s0963548304006443), *Lamplighters, Diestel–Leader Graphs, Random Walks, and Harmonic Functions*


